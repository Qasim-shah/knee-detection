from __future__ import annotations

import asyncio
import logging
import math
import os
import tarfile
import zipfile
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple

import numpy as np
import pandas as pd
import requests
from sklearn.base import clone
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.impute import SimpleImputer
from sklearn.metrics import f1_score, mean_absolute_error, mean_squared_error
from sklearn.model_selection import GroupKFold, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from .features import add_rates
from .knee import detect_knees_for_group
from .logutils import log_event

logger = logging.getLogger(__name__)

try:  # pragma: no cover - optional dependency
    from xgboost import XGBRegressor
except ImportError:  # pragma: no cover - optional dependency
    XGBRegressor = None


@dataclass
class DatasetSource:
    """Definition for a remote dataset used in the knee training pipeline."""

    key: str
    download_url: str
    description: str
    archive_type: Optional[str] = None  # "zip", "tar", or None
    requires_auth: bool = False
    file_patterns: Sequence[str] = field(default_factory=lambda: ("*.csv",))
    loader: Optional[Callable[[Path], pd.DataFrame]] = None
    notes: str = ""
    auth_env_var: Optional[str] = None
    manual_subdir: str = "manual"

    def download(
        self,
        target_dir: Path,
        session: Optional[requests.Session] = None,
        headers: Optional[Dict[str, str]] = None,
    ) -> List[Path]:
        """Download the dataset archive or file to disk.

        Returns a list of extracted file paths. For datasets that require authentication or manual
        handling, the caller can provide headers, set environment variables referenced by
        ``auth_env_var``, or place extracted files under ``<target_dir>/<manual_subdir>/<key>/``.
        """
        target_dir.mkdir(parents=True, exist_ok=True)

        effective_headers: Dict[str, str] = dict(headers or {})
        if self.auth_env_var and "Authorization" not in effective_headers:
            token = os.getenv(self.auth_env_var)
            if token:
                effective_headers["Authorization"] = f"Bearer {token}"

        manual_dir = target_dir / self.manual_subdir / self.key
        if self.requires_auth and not effective_headers:
            if manual_dir.exists():
                logger.info(
                    "using manual dataset cache",
                    extra={"dataset": self.key, "path": str(manual_dir)},
                )
                return [p for p in manual_dir.rglob("*") if p.is_file()]
            raise RuntimeError(
                f"Dataset {self.key} requires authentication or manual download. "
                f"Place extracted files under {manual_dir} or set {self.auth_env_var or 'an auth header'}."
            )

        session = session or requests.Session()
        with session.get(self.download_url, headers=effective_headers, timeout=120, stream=True) as response:
            response.raise_for_status()
            suffix = {
                "zip": ".zip",
                "tar": ".tar.gz",
            }.get(self.archive_type, Path(self.download_url).suffix or ".bin")
            archive_path = target_dir / f"{self.key}{suffix}"
            with archive_path.open("wb") as fh:
                for chunk in response.iter_content(chunk_size=1_048_576):
                    if chunk:
                        fh.write(chunk)
        logger.info("downloaded dataset", extra={"dataset": self.key, "path": str(archive_path)})

        if self.archive_type == "zip":
            return _extract_zip(archive_path, target_dir / self.key)
        if self.archive_type == "tar":
            return _extract_tar(archive_path, target_dir / self.key)
        return [archive_path]


def _extract_zip(path: Path, dest: Path) -> List[Path]:
    dest.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(path, "r") as zf:
        zf.extractall(dest)
    return [p for p in dest.rglob("*") if p.is_file()]


def _extract_tar(path: Path, dest: Path) -> List[Path]:
    dest.mkdir(parents=True, exist_ok=True)
    mode = "r:gz" if path.suffixes and path.suffixes[-1] == ".gz" else "r:"
    with tarfile.open(path, mode) as tf:
        tf.extractall(dest)
    return [p for p in dest.rglob("*") if p.is_file()]


def _default_loader(file_paths: Sequence[Path]) -> pd.DataFrame:
    frames: List[pd.DataFrame] = []
    for fp in file_paths:
        if fp.suffix.lower() in {".csv", ".txt"}:
            frames.append(pd.read_csv(fp))
        elif fp.suffix.lower() in {".parquet"}:
            frames.append(pd.read_parquet(fp))
    if not frames:
        raise ValueError("No supported files found in downloaded dataset")
    return pd.concat(frames, ignore_index=True)


TELEMATICS_DATASETS = {"smartcar_telematics", "dlp_telematics"}


def _resample_telematics(df: pd.DataFrame, freq: str = "1min") -> pd.DataFrame:
    """Resample telematics feeds to a consistent cadence."""
    if "timestamp" not in df.columns or df["timestamp"].isna().all():
        return df

    frames: List[pd.DataFrame] = []
    for cell_id, group in df.groupby("cell_id"):
        ts_group = group.dropna(subset=["timestamp"]).sort_values("timestamp").copy()
        if ts_group.empty:
            continue
        ts_group.set_index("timestamp", inplace=True)

        numeric_cols = ts_group.select_dtypes(include=[np.number]).columns.tolist()
        if "cycle_index" in numeric_cols:
            numeric_cols.remove("cycle_index")

        resampled = ts_group.resample(freq).mean()[numeric_cols] if numeric_cols else pd.DataFrame()
        target_index = ts_group.resample(freq).asfreq().index
        if resampled.empty:
            resampled = pd.DataFrame(index=target_index)
        else:
            resampled = resampled.reindex(target_index)

        for col in ts_group.columns:
            if col in numeric_cols or col == "dataset":
                continue
            resampled[col] = ts_group[col].resample(freq).ffill()

        resampled["cell_id"] = cell_id
        dataset_name = ts_group["dataset"].iat[0] if "dataset" in ts_group.columns else "telematics"
        resampled["dataset"] = dataset_name
        if "cycle_index" in ts_group.columns and ts_group["cycle_index"].notna().any():
            resampled["cycle_index"] = ts_group["cycle_index"].resample(freq).ffill().astype(float)
        else:
            resampled["cycle_index"] = np.arange(len(resampled))

        resampled.reset_index(inplace=True)
        frames.append(resampled)

    if not frames:
        return df
    return pd.concat(frames, ignore_index=True)


def normalize_common_schema(df: pd.DataFrame, dataset_key: str) -> pd.DataFrame:
    """Map dataset-specific columns into the unified schema required for model training."""
    if df.attrs.get("bkl_normalized"):
        return df

    column_aliases: Dict[str, Dict[str, str]] = {
        "livewire_courier": {
            "pack_id": "cell_id",
            "test_cycle": "cycle_index",
            "capacity_ah": "capacity_ah",
            "voltage_v": "voltage",
            "current_a": "current",
            "temperature_c": "temperature_c",
            "timestamp": "timestamp",
        },
        "pattern_ev": {
            "cell": "cell_id",
            "cycle": "cycle_index",
            "cap": "capacity_ah",
            "volt": "voltage",
            "curr": "current",
            "temp": "temperature_c",
        },
        "mendeley_fixed_random": {
            "Cell_ID": "cell_id",
            "Cycle_Index": "cycle_index",
            "Capacity (Ah)": "capacity_ah",
            "Voltage (V)": "voltage",
            "Current (A)": "current",
            "Temperature (C)": "temperature_c",
        },
        "two_type_cccv": {
            "Cell": "cell_id",
            "Cycle": "cycle_index",
            "Discharge_Capacity_Ah": "capacity_ah",
            "Voltage_V": "voltage",
            "Current_A": "current",
            "Temp_C": "temperature_c",
        },
        "forklift_realistic": {
            "cell": "cell_id",
            "cycle_index": "cycle_index",
            "capacity": "capacity_ah",
            "voltage": "voltage",
            "current": "current",
            "temperature": "temperature_c",
        },
        "mit_stanford_fastcharge": {
            "cell_id": "cell_id",
            "cycle_number": "cycle_index",
            "discharge_capacity_ah": "capacity_ah",
            "voltage_v": "voltage",
            "current_a": "current",
            "surface_temp_c": "temperature_c",
        },
        "oxford_pouch": {
            "CellID": "cell_id",
            "Cycle": "cycle_index",
            "Capacity_Ah": "capacity_ah",
            "Voltage_V": "voltage",
            "Current_A": "current",
            "Temp_C": "temperature_c",
        },
        "snl_archive": {
            "cell_name": "cell_id",
            "cycle_index": "cycle_index",
            "discharge_capacity_ah": "capacity_ah",
            "voltage_v": "voltage",
            "current_a": "current",
            "temperature_c": "temperature_c",
        },
        "nasa_randomized": {
            "cell": "cell_id",
            "cycle": "cycle_index",
            "capacity": "capacity_ah",
            "voltage": "voltage",
            "current": "current",
            "temp": "temperature_c",
            "time": "timestamp",
        },
        "smartcar_telematics": {
            "vehicle_id": "cell_id",
            "odometer": "odometer_km",
            "stateOfCharge": "state_of_charge",
            "chargingStatus": "charging_status",
        },
        "dlp_telematics": {
            "vehicle_id": "cell_id",
            "soc": "state_of_charge",
            "voltage": "voltage",
            "current": "current",
            "temperature": "temperature_c",
            "timestamp": "timestamp",
        },
    }

    rename_map = column_aliases.get(dataset_key, {})
    if rename_map:
        intersecting = {src: tgt for src, tgt in rename_map.items() if src in df.columns}
        df = df.rename(columns=intersecting)
    df["dataset"] = dataset_key

    for col in ["cycle_index", "capacity_ah", "voltage", "current", "temperature_c", "state_of_charge"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")
    if "timestamp" in df.columns:
        df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")

    if "temperature_c" in df.columns and df["temperature_c"].notna().any():
        median_temp = df["temperature_c"].median(skipna=True)
        if median_temp is not None and median_temp > 150:
            df["temperature_c"] = df["temperature_c"] - 273.15
    if "state_of_charge" in df.columns and df["state_of_charge"].notna().any():
        soc_max = df["state_of_charge"].max(skipna=True)
        if soc_max is not None and soc_max <= 1.0:
            df["state_of_charge"] = df["state_of_charge"] * 100.0

    if dataset_key in TELEMATICS_DATASETS:
        df = _resample_telematics(df)

    df.attrs["bkl_normalized"] = True
    return df


def derive_knee_labels(df: pd.DataFrame, group_cols: Sequence[str] = ("dataset", "cell_id")) -> pd.Series:
    """Estimate the cycle index where capacity degradation accelerates.

    The primary heuristic marks the knee once the rolling slope of the capacity trace drops
    below 50% of the early-cycle slope. If the heuristic cannot be applied, the function
    falls back to the project-wide consensus detectors in ``bkl.knee``.
    """
    knees: List[Tuple[int, Any]] = []
    for key, group in df.groupby(list(group_cols)):
        sorted_group = group.sort_values("cycle_index")
        if sorted_group["capacity_ah"].notna().sum() < 20:
            knees.append((key, np.nan))
            continue
        slopes = sorted_group["capacity_ah"].rolling(10, min_periods=5).apply(_finite_slope, raw=True)
        if slopes.isna().all():
            knees.append((key, np.nan))
            continue
        start_slope = slopes.iloc[5]
        threshold = start_slope * 0.5 if start_slope is not None else None
        knee_idx = None
        if threshold is not None:
            degraded = slopes[slopes < threshold]
            if not degraded.empty:
                knee_idx = sorted_group.iloc[degraded.index[0]]["cycle_index"]
        if knee_idx is None:
            # Fallback to consensus approach using existing knee detectors
            res = detect_knees_for_group(sorted_group)
            knee_idx = res.get("knee_cycle_consensus")
        knees.append((key, knee_idx))

    knee_map: Dict[Any, Any] = {key: knee for key, knee in knees}
    return df.apply(lambda row: knee_map.get(tuple(row[col] for col in group_cols)), axis=1)


def _finite_slope(window: np.ndarray) -> float:
    valid = window[np.isfinite(window)]
    if len(valid) < 2:
        return np.nan
    x = np.arange(len(valid))
    slope = np.polyfit(x, valid, 1)[0]
    return slope


def _compute_telematics_features(group: pd.DataFrame) -> Dict[str, float]:
    """Derive usage metrics from high-resolution telematics streams."""
    if "timestamp" not in group.columns or group["timestamp"].isna().all():
        return {}

    ts_group = group.dropna(subset=["timestamp"]).sort_values("timestamp").copy()
    if ts_group.empty:
        return {}

    deltas = ts_group["timestamp"].diff().dt.total_seconds().fillna(0)
    total_seconds = float(deltas.sum())
    metrics: Dict[str, float] = {}

    if total_seconds > 0 and "state_of_charge" in ts_group.columns:
        soc = ts_group["state_of_charge"].astype(float)
        high_soc_mask = soc >= 80
        low_soc_mask = soc <= 20
        metrics["telematics_high_soc_fraction"] = float(deltas[high_soc_mask].sum() / total_seconds)
        metrics["telematics_low_soc_fraction"] = float(deltas[low_soc_mask].sum() / total_seconds)
        soc_diff = soc.diff().abs().fillna(0)
        equivalent_half_cycles = float(soc_diff.sum() / 200.0)  # Assumes discharge/charge pair consumes ~200% SoC travel
        metrics["telematics_cycle_equivalents"] = equivalent_half_cycles
        duration_days = max((ts_group["timestamp"].iloc[-1] - ts_group["timestamp"].iloc[0]).total_seconds() / 86400.0, 1e-6)
        metrics["telematics_cycles_per_day"] = float(equivalent_half_cycles / duration_days)
        metrics["telematics_soc_window"] = float(soc.max() - soc.min())

    if "charging_status" in ts_group.columns:
        status_series = ts_group["charging_status"].astype(str).str.lower()
        is_charging = status_series.str.contains("charge") | status_series.isin({"charging", "plugged_in", "plugged"})
        charge_durations = []
        session_seconds = 0.0
        for delta, active in zip(deltas, is_charging):
            if active:
                session_seconds += float(delta)
            elif session_seconds > 0:
                charge_durations.append(session_seconds)
                session_seconds = 0.0
        if session_seconds > 0:
            charge_durations.append(session_seconds)
        if charge_durations:
            metrics["telematics_charge_events"] = float(len(charge_durations))
            metrics["telematics_charge_duration_mean_min"] = float(np.mean(charge_durations) / 60.0)
            metrics["telematics_charge_duration_std_min"] = float(np.std(charge_durations) / 60.0)
            metrics["telematics_time_charging_fraction"] = float(sum(charge_durations) / total_seconds) if total_seconds else np.nan
        else:
            metrics["telematics_charge_events"] = 0.0
            metrics["telematics_time_charging_fraction"] = 0.0

    if "current" in ts_group.columns and ts_group["current"].notna().any():
        charge_currents = ts_group.loc[ts_group["current"] > 0, "current"]
        discharge_currents = ts_group.loc[ts_group["current"] < 0, "current"]
        metrics["telematics_charge_current_mean"] = float(charge_currents.mean()) if not charge_currents.empty else np.nan
        metrics["telematics_discharge_current_mean"] = float(discharge_currents.mean()) if not discharge_currents.empty else np.nan

    if "temperature_c" in ts_group.columns and ts_group["temperature_c"].notna().any():
        metrics["telematics_temperature_max"] = float(ts_group["temperature_c"].max())
        metrics["telematics_temperature_std"] = float(ts_group["temperature_c"].std())

    return metrics


def summarize_telematics(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate telematics-derived metrics to a single record per vehicle."""
    records: List[Dict[str, float | str]] = []
    if df.empty:
        return pd.DataFrame()
    for cell_id, group in df.groupby("cell_id"):
        metrics = _compute_telematics_features(group)
        if not metrics:
            continue
        metrics["cell_id"] = cell_id
        metrics["telematics_dataset_sources"] = ",".join(sorted(group["dataset"].dropna().unique()))
        records.append(metrics)
    return pd.DataFrame(records)


def engineer_features(df: pd.DataFrame, early_cycle_window: int = 50) -> pd.DataFrame:
    """Generate dataset-agnostic features for knee prediction.

    Features include:
    - Early cycle summary statistics across voltage, temperature, and capacity.
    - Lifetime degradation trends (delta, rolling degradation rate, slope windows).
    - Charging behaviour metrics (C-rate estimates, charge session durations, SoC windows).
    - Thermal exposure metrics and usage cadence derived from timestamps.
    """
    df = df.copy()
    df = add_rates(df)

    feature_frames = []
    for (dataset, cell_id), group in df.groupby(["dataset", "cell_id"]):
        group = group.sort_values("cycle_index")
        early_group = group[group["cycle_index"] <= group["cycle_index"].min() + early_cycle_window]
        # Summary stats
        capacity_series = group["capacity_ah"].dropna()
        capacity_initial = capacity_series.iloc[0] if not capacity_series.empty else np.nan
        capacity_final = capacity_series.iloc[-1] if not capacity_series.empty else np.nan
        cycle_span = group["cycle_index"].max() - group["cycle_index"].min()
        features = {
            "dataset": dataset,
            "cell_id": cell_id,
            "cycle_count": group["cycle_index"].max(),
            "cycle_span": cycle_span,
            "capacity_initial": capacity_initial,
            "capacity_final": capacity_final,
            "capacity_delta": capacity_initial - capacity_final,
            "voltage_mean": group["voltage"].mean() if "voltage" in group else np.nan,
            "voltage_std": group["voltage"].std() if "voltage" in group else np.nan,
            "voltage_min": group["voltage"].min() if "voltage" in group else np.nan,
            "voltage_max": group["voltage"].max() if "voltage" in group else np.nan,
            "current_mean": group["current"].mean() if "current" in group else np.nan,
            "current_std": group["current"].std() if "current" in group else np.nan,
            "current_max": group["current"].max() if "current" in group else np.nan,
            "temperature_mean": group["temperature_c"].mean() if "temperature_c" in group else np.nan,
            "temperature_max": group["temperature_c"].max() if "temperature_c" in group else np.nan,
            "deg_rate_mean": group["deg_rate"].mean() if "deg_rate" in group else np.nan,
            "deg_rate_roll_mean": group["deg_rate_roll"].mean() if "deg_rate_roll" in group else np.nan,
        }
        if "state_of_charge" in group:
            features.update(
                {
                    "soc_mean": group["state_of_charge"].mean(),
                    "soc_std": group["state_of_charge"].std(),
                    "soc_min": group["state_of_charge"].min(),
                    "soc_max": group["state_of_charge"].max(),
                }
            )
        if "charge_c" in group:
            features["charge_c_mean"] = group["charge_c"].mean()
        if "current" in group and pd.notna(capacity_initial) and capacity_initial != 0:
            charge_currents = group.loc[group["current"] > 0, "current"]
            discharge_currents = group.loc[group["current"] < 0, "current"]
            if not charge_currents.empty:
                features["charge_c_rate_mean"] = (charge_currents / capacity_initial).mean()
                features["charge_c_rate_std"] = (charge_currents / capacity_initial).std()
            if not discharge_currents.empty:
                features["discharge_c_rate_mean"] = (discharge_currents.abs() / capacity_initial).mean()
        if "timestamp" in group and group["timestamp"].notna().any():
            duration_days = (group["timestamp"].max() - group["timestamp"].min()).total_seconds() / 86400.0
            features["record_duration_days"] = duration_days
        if "cycle_index" in early_group:
            features.update(
                {
                    "early_capacity_mean": early_group["capacity_ah"].mean(),
                    "early_capacity_std": early_group["capacity_ah"].std(),
                    "early_voltage_mean": early_group["voltage"].mean() if "voltage" in early_group else np.nan,
                    "early_temperature_mean": early_group["temperature_c"].mean() if "temperature_c" in early_group else np.nan,
                }
            )
        telematics_metrics = _compute_telematics_features(group)
        features.update(telematics_metrics)
        feature_frames.append(features)
    return pd.DataFrame(feature_frames)


def train_gradient_model(
    feature_table: pd.DataFrame,
    target: pd.Series,
    group_labels: pd.Series,
    categorical_features: Optional[Sequence[str]] = None,
) -> Tuple[Any, Dict[str, float]]:
    """Train a gradient boosting regressor (XGBoost if available, else sklearn)."""
    categorical_features = list(categorical_features or [])
    auto_categorical = [col for col in feature_table.columns if feature_table[col].dtype == "object"]
    for col in auto_categorical:
        if col not in categorical_features:
            categorical_features.append(col)
    numeric_features = [col for col in feature_table.columns if col not in categorical_features]

    numeric_pipeline = Pipeline(
        steps=[
            ("impute", SimpleImputer(strategy="median")),
            ("scale", StandardScaler()),
        ]
    )
    categorical_pipeline = Pipeline(
        steps=[
            ("impute", SimpleImputer(strategy="most_frequent")),
            ("onehot", OneHotEncoder(handle_unknown="ignore")),
        ]
    )

    preprocessor = ColumnTransformer(
        transformers=[
            ("num", numeric_pipeline, numeric_features),
            ("cat", categorical_pipeline, categorical_features),
        ]
    )

    if XGBRegressor is not None:
        model = XGBRegressor(
            n_estimators=600,
            learning_rate=0.05,
            max_depth=8,
            subsample=0.8,
            colsample_bytree=0.8,
            tree_method="hist",
            objective="reg:squarederror",
        )
    else:
        model = GradientBoostingRegressor(n_estimators=600, learning_rate=0.05, max_depth=5)

    base_pipeline = Pipeline(steps=[("pre", preprocessor), ("model", model)])

    metrics: Dict[str, float] = {}
    X = feature_table
    y = target

    unique_groups = np.unique(group_labels)
    if len(unique_groups) < 2:
        final_model = clone(base_pipeline)
        final_model.fit(X, y)
        metrics["cv_rmse_mean"] = float('nan')
        metrics["cv_rmse_std"] = float('nan')
        return final_model, metrics

    n_splits = max(2, min(5, len(unique_groups)))
    gkf = GroupKFold(n_splits=n_splits)
    fold_rmse: List[float] = []
    for fold, (train_idx, val_idx) in enumerate(gkf.split(X, y, group_labels)):
        X_train, X_val = X.iloc[train_idx], X.iloc[val_idx]
        y_train, y_val = y.iloc[train_idx], y.iloc[val_idx]
        pipeline = clone(base_pipeline)
        pipeline.fit(X_train, y_train)
        preds = pipeline.predict(X_val)
        rmse = math.sqrt(mean_squared_error(y_val, preds))
        fold_rmse.append(rmse)
        logger.info("fold complete", extra={"fold": fold, "rmse": rmse})
    metrics["cv_rmse_mean"] = float(np.mean(fold_rmse))
    metrics["cv_rmse_std"] = float(np.std(fold_rmse))

    final_model = clone(base_pipeline)
    final_model.fit(X, y)
    return final_model, metrics


def evaluate_predictions(y_true: pd.Series, y_pred: np.ndarray, horizon: int = 100) -> Dict[str, float]:
    rmse = math.sqrt(mean_squared_error(y_true, y_pred))
    mae = mean_absolute_error(y_true, y_pred)
    cls_true = (y_true <= horizon).astype(int)
    cls_pred = (y_pred <= horizon).astype(int)
    f1 = f1_score(cls_true, cls_pred, zero_division=0)
    return {"rmse": rmse, "mae": mae, "f1_within_horizon": f1}


class SmartcarClient:
    """Minimal Smartcar API wrapper for SoC and charging telemetry."""

    def __init__(self, base_url: str = "https://api.smartcar.com/v2.0"):
        self.base_url = base_url

    def fetch_vehicle_states(
        self,
        access_token: str,
        vehicle_ids: Sequence[str],
        start: Optional[pd.Timestamp] = None,
        end: Optional[pd.Timestamp] = None,
    ) -> pd.DataFrame:
        headers = {"Authorization": f"Bearer {access_token}", "Accept": "application/json"}
        params: Dict[str, Any] = {}
        if start:
            params["start_time"] = start.isoformat()
        if end:
            params["end_time"] = end.isoformat()
        frames: List[pd.DataFrame] = []
        for vehicle_id in vehicle_ids:
            url = f"{self.base_url}/vehicles/{vehicle_id}/charge"
            response = requests.get(url, headers=headers, params=params or None, timeout=30)
            if response.status_code != 200:
                logger.warning("smartcar request failed", extra={"vehicle_id": vehicle_id, "status": response.status_code})
                continue
            data = response.json()
            frames.append(pd.json_normalize(data).assign(vehicle_id=vehicle_id))
        if not frames:
            return pd.DataFrame()
        df = pd.concat(frames, ignore_index=True)
        df.rename(columns={"vehicle_id": "cell_id"}, inplace=True)
        if "timestamp" in df.columns:
            df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
        return normalize_common_schema(df, "smartcar_telematics")


def _fetch_dlp_telematics_sync(api_key: str, vehicle_id: str) -> Optional[pd.DataFrame]:
    headers = {"Authorization": f"Bearer {api_key}", "Accept": "application/json"}
    url = "https://api.dlplabs.com/v1/telematics"
    payload = {"vehicle_id": vehicle_id}
    try:
        response = requests.get(url, headers=headers, params=payload, timeout=30)
    except requests.RequestException as exc:
        logger.warning("dlp request exception", extra={"vehicle_id": vehicle_id, "error": str(exc)})
        return None
    if response.status_code != 200:
        logger.warning("dlp request failed", extra={"vehicle_id": vehicle_id, "status": response.status_code})
        return None
    data = response.json()
    return pd.json_normalize(data).assign(vehicle_id=vehicle_id)


async def fetch_dlp_telematics(api_key: str, vehicle_ids: Sequence[str]) -> pd.DataFrame:
    """Fetch DLP Labs telematics records concurrently."""
    tasks = [asyncio.to_thread(_fetch_dlp_telematics_sync, api_key, vehicle_id) for vehicle_id in vehicle_ids]
    results = await asyncio.gather(*tasks, return_exceptions=False)
    frames = [result for result in results if isinstance(result, pd.DataFrame) and not result.empty]
    if not frames:
        return pd.DataFrame()
    df = pd.concat(frames, ignore_index=True)
    return normalize_common_schema(df, "dlp_telematics")


def assemble_training_table(datasets: Dict[str, pd.DataFrame]) -> pd.DataFrame:
    frames = []
    for key, df in datasets.items():
        if df is None or df.empty:
            continue
        frames.append(normalize_common_schema(df, key))
    if not frames:
        raise ValueError("No datasets available for training")
    return pd.concat(frames, ignore_index=True)


def run_training_pipeline(
    storage_dir: Path,
    dataset_sources: Sequence[DatasetSource],
    smartcar_token: Optional[str] = None,
    smartcar_vehicle_ids: Optional[Sequence[str]] = None,
    dlp_api_key: Optional[str] = None,
    dlp_vehicle_ids: Optional[Sequence[str]] = None,
    model_output: Optional[Path] = None,
) -> Dict[str, Any]:
    """Orchestrate downloading, normalising, featurising and training the knee prediction model."""
    storage_dir = Path(storage_dir)
    storage_dir.mkdir(parents=True, exist_ok=True)

    datasets: Dict[str, pd.DataFrame] = {}
    for source in dataset_sources:
        try:
            file_paths = source.download(storage_dir / "downloads")
        except RuntimeError as exc:
            logger.warning("Skipping dataset due to requirement", extra={"dataset": source.key, "reason": str(exc)})
            continue
        loader = source.loader or (lambda path_list: _default_loader(path_list))
        df = loader([Path(p) for p in file_paths])
        datasets[source.key] = df
        log_event(logger, "dataset.loaded", dataset=source.key, rows=len(df))

    if smartcar_token and smartcar_vehicle_ids:
        smartcar_df = SmartcarClient().fetch_vehicle_states(smartcar_token, smartcar_vehicle_ids)
        datasets["smartcar_telematics"] = smartcar_df
    if dlp_api_key and dlp_vehicle_ids:
        try:
            dlp_df = asyncio.run(fetch_dlp_telematics(dlp_api_key, dlp_vehicle_ids))
        except RuntimeError:
            loop = asyncio.get_event_loop()
            dlp_df = loop.run_until_complete(fetch_dlp_telematics(dlp_api_key, dlp_vehicle_ids))
        datasets["dlp_telematics"] = dlp_df

    master = assemble_training_table(datasets)
    master = master.sort_values(["dataset", "cell_id", "cycle_index"])

    telematics_mask = master["dataset"].isin(TELEMATICS_DATASETS)
    telematics_df = master[telematics_mask].copy()
    training_master = master[~telematics_mask].copy()

    training_master.dropna(subset=["cell_id", "capacity_ah", "cycle_index"], inplace=True)

    if training_master.empty:
        raise ValueError("No laboratory datasets with capacity/cycle information available for training.")

    feature_table = engineer_features(training_master)

    telematics_features = summarize_telematics(telematics_df)
    if not telematics_features.empty:
        feature_table = feature_table.merge(telematics_features, on="cell_id", how="left")

    knee_mapping: Dict[Tuple[str, str], float] = {}
    for (dataset, cell_id), group in training_master.groupby(["dataset", "cell_id"]):
        label_series = derive_knee_labels(group)
        knee_mapping[(dataset, cell_id)] = label_series.iloc[0]

    feature_table["knee_cycle"] = feature_table.apply(
        lambda row: knee_mapping.get((row["dataset"], row["cell_id"])), axis=1
    )
    feature_table = feature_table.dropna(subset=["knee_cycle"])

    if feature_table.empty:
        raise ValueError("No feature rows available after knee labelling; check dataset inputs.")

    target = feature_table.pop("knee_cycle")
    group_labels = feature_table.apply(lambda row: f"{row['dataset']}::{row['cell_id']}", axis=1)

    categorical_features = [col for col in feature_table.columns if feature_table[col].dtype == "object" and col not in {"dataset", "cell_id"}]
    if "dataset" in feature_table.columns:
        categorical_features.append("dataset")

    features_for_model = feature_table.drop(columns=["cell_id"]) if "cell_id" in feature_table.columns else feature_table

    model, cv_metrics = train_gradient_model(
        features_for_model,
        target,
        group_labels,
        categorical_features=categorical_features,
    )

    X_train, X_test, y_train, y_test = train_test_split(
        features_for_model,
        target,
        test_size=0.2,
        random_state=42,
    )
    holdout_model = clone(model)
    holdout_model.fit(X_train, y_train)
    preds = holdout_model.predict(X_test)
    eval_metrics = evaluate_predictions(y_test, preds)

    if model_output:
        model_output = Path(model_output)
        model_output.parent.mkdir(parents=True, exist_ok=True)
        if hasattr(model.named_steps["model"], "save_model"):
            model.named_steps["model"].save_model(model_output.with_suffix(".json"))
        else:
            import joblib

            joblib.dump(model, model_output.with_suffix(".joblib"))

    return {
        "cv_metrics": cv_metrics,
        "evaluation": eval_metrics,
        "rows": int(feature_table.shape[0]),
        "features": list(features_for_model.columns),
    }


# Registry of supported datasets with placeholder URLs (replace with real endpoints).
DATASET_SOURCES: Dict[str, DatasetSource] = {
    "livewire_courier": DatasetSource(
        key="livewire_courier",
        download_url="https://livewire.energy.gov/datasets/courier_packs.zip",
        description="High-mileage courier fleet battery pack dataset",
        archive_type="zip",
        requires_auth=True,
        auth_env_var="LIVEWIRE_TOKEN",
        notes="Requires DOE Livewire portal access; set LIVEWIRE_TOKEN or drop files under artifacts/downloads/manual/livewire_courier/.",
    ),
    "pattern_ev": DatasetSource(
        key="pattern_ev",
        download_url="https://chemrxiv.org/ev_pattern_dataset.zip",
        description="Pattern-based EV cycling dataset",
        archive_type="zip",
        notes="Check ChemRxiv license before downloading.",
    ),
    "mendeley_fixed_random": DatasetSource(
        key="mendeley_fixed_random",
        download_url="https://data.mendeley.com/datasets/fixed_random.zip",
        description="Fixed and arbitrary current profile dataset",
        archive_type="zip",
        requires_auth=True,
        auth_env_var="MENDELEY_TOKEN",
        notes="Mendeley datasets often require token-based access; download manually if needed.",
    ),
    "two_type_cccv": DatasetSource(
        key="two_type_cccv",
        download_url="https://data.mendeley.com/datasets/twotype_cccv.zip",
        description="Two-type Li-ion CC/CV dataset",
        archive_type="zip",
        requires_auth=True,
        auth_env_var="MENDELEY_TOKEN",
    ),
    "forklift_realistic": DatasetSource(
        key="forklift_realistic",
        download_url="https://data.mendeley.com/datasets/forklift_realistic.zip",
        description="Forklift duty cycle dataset",
        archive_type="zip",
        requires_auth=True,
        auth_env_var="MENDELEY_TOKEN",
    ),
    "mit_stanford_fastcharge": DatasetSource(
        key="mit_stanford_fastcharge",
        download_url="https://storage.googleapis.com/kaggle-data/mit_stanford_fastcharge.zip",
        description="MIT-Stanford fast-charging LFP dataset",
        archive_type="zip",
    ),
    "oxford_pouch": DatasetSource(
        key="oxford_pouch",
        download_url="https://ora.ox.ac.uk/objects/uuid/kokam_pouch_dataset.zip",
        description="Oxford pouch cell dataset",
        archive_type="zip",
        requires_auth=True,
        auth_env_var="OXFORD_TOKEN",
        notes="Requires Oxford ORA login.",
    ),
    "snl_archive": DatasetSource(
        key="snl_archive",
        download_url="https://batteryarchive.org/download/snl_archive.zip",
        description="Sandia National Labs battery archive",
        archive_type="zip",
    ),
    "nasa_randomized": DatasetSource(
        key="nasa_randomized",
        download_url="https://data.nasa.gov/api/3/battery_randomized.tar.gz",
        description="NASA randomized battery usage dataset",
        archive_type="tar",
    ),
}


__all__ = [
    "DatasetSource",
    "DATASET_SOURCES",
    "SmartcarClient",
    "run_training_pipeline",
    "engineer_features",
    "derive_knee_labels",
]
