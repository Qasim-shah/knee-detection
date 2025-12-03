from __future__ import annotations

import os
import posixpath
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional

import fsspec
from fsspec.utils import infer_storage_options
import pandas as pd
from pandas.api.types import is_numeric_dtype

try:  # pragma: no cover - optional dependency
    import polars as pl
except ImportError:  # pragma: no cover - optional dependency
    pl = None

try:  # pragma: no cover - optional dependency
    import pyarrow.csv as pacsv
except ImportError:  # pragma: no cover - optional dependency
    pacsv = None

try:  # pragma: no cover - optional dependency
    import pyarrow.parquet as pq
except ImportError:  # pragma: no cover - optional dependency
    pq = None

from .config import load_datasets_config
from .schemas import STANDARD_COLUMNS, ensure_standard_columns, validate_raw_dataframe


UNIT_SCALERS = {
    "seconds_to_datetime": lambda series, meta: pd.to_datetime(
        series, unit="s", origin=meta.get("timestamp_origin", "unix"), errors="coerce"
    ),
    "a_to_c_rate": lambda series, meta: _safe_div(series, meta.get("nominal_capacity_ah")),
    "bool_from_int": lambda series, meta: series.map(_coerce_boolish),
    "kwh_to_ah": lambda series, meta: _kwh_to_ah(series, meta.get("nominal_voltage_v")),
}


CYCLE_NAME_HINTS = ["cycle", "cycleindex", "cyclenumber", "cyclecount", "session", "chargecycle"]
CAPACITY_NAME_HINTS = ["capacity", "discharge", "chargecap", "amp", "ah", "q"]
CAPACITY_EXCLUDE_HINTS = ["retention", "norm", "delta", "rate", "std", "error", "pct", "percent"]
CELL_NAME_HINTS = ["cell", "battery", "vehicle", "serial", "device", "asset", "module", "pack"]
TIME_NAME_HINTS = ["timestamp", "time", "date", "datetime", "record"]


def _normalize_colname(name: str) -> str:
    return "".join(ch for ch in name.lower() if ch.isalnum())


def _find_first_matching_column(df: pd.DataFrame, hints: Iterable[str], *, numeric: bool = False) -> Optional[str]:
    for col in df.columns:
        norm = _normalize_colname(col)
        if any(h in norm for h in hints):
            if not numeric or is_numeric_dtype(df[col]):
                return col
    return None


def _auto_detect_column_map(df: pd.DataFrame) -> Dict[str, str]:
    """Guess standard column names when a generic file uses different headers."""
    mapping: Dict[str, str] = {}

    if "cycle_index" not in df.columns:
        cycle_col = _find_first_matching_column(df, CYCLE_NAME_HINTS, numeric=True)
        if cycle_col:
            mapping[cycle_col] = "cycle_index"

    if "capacity_ah" not in df.columns:
        capacity_col = None
        for col in df.columns:
            norm = _normalize_colname(col)
            if any(h in norm for h in CAPACITY_NAME_HINTS) and not any(bad in norm for bad in CAPACITY_EXCLUDE_HINTS):
                if is_numeric_dtype(df[col]):
                    capacity_col = col
                    break
        if capacity_col:
            mapping[capacity_col] = "capacity_ah"

    if "cell_id" not in df.columns:
        cell_col = _find_first_matching_column(df, CELL_NAME_HINTS, numeric=False)
        if cell_col:
            mapping[cell_col] = "cell_id"

    if "timestamp" not in df.columns:
        time_col = _find_first_matching_column(df, TIME_NAME_HINTS, numeric=False)
        if time_col:
            mapping[time_col] = "timestamp"

    return mapping


def _ensure_identifiers_and_cycles(df: pd.DataFrame, dataset_name: str) -> pd.DataFrame:
    """Fill dataset, cell_id, and cycle_index when they are missing."""
    df = df.copy()
    df["dataset"] = df.get("dataset", dataset_name)
    df["dataset"] = df["dataset"].fillna(dataset_name)

    if "cell_id" not in df.columns:
        df["cell_id"] = "cell_1"
    else:
        df["cell_id"] = df["cell_id"].fillna(method="ffill").fillna(method="bfill").fillna("cell_1").astype(str)

    if "cycle_index" not in df.columns:
        df["cycle_index"] = df.groupby(["dataset", "cell_id"]).cumcount()
    else:
        missing = df["cycle_index"].isna()
        if missing.any():
            df.loc[missing, "cycle_index"] = df.groupby(["dataset", "cell_id"]).cumcount()[missing]

    return df


def _coerce_boolish(val):
    if pd.isna(val):
        return None
    if isinstance(val, bool):
        return val
    if isinstance(val, (int, float)):
        return bool(int(val))
    val_str = str(val).strip().lower()
    if val_str in {"true", "t", "yes", "y", "1"}:
        return True
    if val_str in {"false", "f", "no", "n", "0"}:
        return False
    return None


def _safe_div(series: pd.Series, denominator: Optional[float]) -> pd.Series:
    if not denominator or denominator == 0:
        return pd.to_numeric(series, errors="coerce")
    return pd.to_numeric(series, errors="coerce") / float(denominator)


def _kwh_to_ah(series: pd.Series, voltage: Optional[float]) -> pd.Series:
    if not voltage or voltage == 0:
        return pd.to_numeric(series, errors="coerce")
    return (pd.to_numeric(series, errors="coerce") * 1000.0) / float(voltage)


def load_dataset(dataset: str, path: str, config_path: str | None = None, limit: Optional[int] = None) -> pd.DataFrame:
    configs = load_datasets_config(config_path)
    if dataset not in configs:
        raise ValueError(f"Unknown dataset key: {dataset}. Available: {list(configs.keys())}")

    cfg = configs[dataset]
    base_path = path or cfg.get("default_path")
    if not base_path:
        raise ValueError(f"No path provided for dataset {dataset}")

    file_pattern = cfg.get("file_pattern", "*.csv")
    paths = _expand_paths(base_path, file_pattern)
    if not paths:
        return pd.DataFrame(columns=STANDARD_COLUMNS)

    frames: List[pd.DataFrame] = []
    count = 0
    for file_path in paths:
        frame = _read_single_file(file_path, cfg)
        if frame.empty:
            continue
        frames.append(frame)
        count += len(frame)
        if limit and count >= limit:
            break

    if not frames:
        return pd.DataFrame(columns=STANDARD_COLUMNS)

    df = pd.concat(frames, ignore_index=True)
    df = _postprocess(df, cfg)
    if limit:
        df = df.head(limit)
    df = _ensure_identifiers_and_cycles(df, cfg.get("constants", {}).get("dataset", dataset))
    df = ensure_standard_columns(df)
    df = validate_raw_dataframe(df)
    remaining_cols = [c for c in df.columns if c not in STANDARD_COLUMNS]
    return df[STANDARD_COLUMNS + remaining_cols]


def load_generic_csv(path: str, dataset_name: str = "generic", config_path: str | None = None) -> pd.DataFrame:
    constants = {"dataset": dataset_name, "nominal_capacity_ah": 1.0}
    cfg = {
        "file_pattern": os.path.basename(path) if os.path.isfile(path) else "*.csv",
        "column_map": {},
        "unit_scaling": {},
        "constants": constants,
    }
    files = [path] if _path_is_file(path) else _expand_paths(path, cfg["file_pattern"])
    frames = [_read_single_file(f, cfg) for f in files]
    frames = [f for f in frames if not f.empty]
    if not frames:
        return pd.DataFrame(columns=STANDARD_COLUMNS)
    df = pd.concat(frames, ignore_index=True)
    df = _postprocess(df, cfg)
    df = _ensure_identifiers_and_cycles(df, dataset_name)
    df = ensure_standard_columns(df)
    df = validate_raw_dataframe(df)
    remaining_cols = [c for c in df.columns if c not in STANDARD_COLUMNS]
    return df[STANDARD_COLUMNS + remaining_cols]


def _postprocess(df: pd.DataFrame, cfg: Dict[str, Any]) -> pd.DataFrame:
    colmap = cfg.get("column_map", {})
    if colmap:
        df = df.rename(columns=colmap)
    auto_map = _auto_detect_column_map(df)
    if auto_map:
        df = df.rename(columns=auto_map)
    df = _apply_unit_scaling(df, cfg.get("unit_scaling", {}), cfg.get("constants", {}))
    for key, value in (cfg.get("constants") or {}).items():
        df[key] = value
    return df


def _apply_unit_scaling(df: pd.DataFrame, scalers: Dict[str, str], constants: Dict[str, Any]) -> pd.DataFrame:
    for col, scaler_name in scalers.items():
        if col not in df.columns:
            continue
        scaler = UNIT_SCALERS.get(scaler_name)
        if scaler is None:
            continue
        df[col] = scaler(df[col], constants)
    return df


def _expand_paths(base_path: str, pattern: str) -> List[str]:
    if _path_is_file(base_path):
        return [base_path]
    joined = _join_path(base_path, pattern)
    try:
        files = fsspec.open_files(joined)
    except FileNotFoundError:
        return []
    return sorted({fo.path for fo in files})


def _join_path(base_path: str, pattern: str) -> str:
    if "://" in base_path:
        return posixpath.join(base_path.rstrip("/"), pattern)
    return os.path.join(base_path, pattern)


def _path_is_file(path: str) -> bool:
    options = infer_storage_options(path)
    protocol = options.get("protocol") or "file"
    if protocol == "file":
        return os.path.isfile(path)
    fs, _, _ = fsspec.get_fs_token_paths(path)
    return fs.exists(path) and not fs.isdir(path)


def _read_single_file(path: str, cfg: Dict[str, Any]) -> pd.DataFrame:
    fmt = cfg.get("format") or _infer_format(path)
    if fmt == "parquet":
        return _read_parquet(path)
    return _read_csv(path, cfg.get("dtype_overrides"))


def _infer_format(path: str) -> str:
    suffix = Path(path).suffix.lower()
    if suffix == ".parquet":
        return "parquet"
    return "csv"


def _read_csv(path: str, dtype_overrides: Optional[Dict[str, Any]]) -> pd.DataFrame:
    fs, _, _ = fsspec.get_fs_token_paths(path)
    protocol = getattr(fs, "protocol", "file")
    if protocol in ("file", ""):
        return _read_csv_from_local(path, dtype_overrides)
    with fs.open(path, "rb") as fh:
        return _read_csv_from_buffer(fh, dtype_overrides)


def _read_csv_from_local(path: str, dtype_overrides: Optional[Dict[str, Any]]) -> pd.DataFrame:
    if pl is not None:
        df = pl.read_csv(path, try_parse_dates=True, dtypes=dtype_overrides)
        return df.to_pandas(use_pyarrow_extension_array=True)
    if pacsv is not None:
        table = pacsv.read_csv(path, read_options=pacsv.ReadOptions(autogenerate_column_names=False))
        return table.to_pandas()
    return pd.read_csv(path, dtype=dtype_overrides)


def _read_csv_from_buffer(handle, dtype_overrides: Optional[Dict[str, Any]]) -> pd.DataFrame:
    if pl is not None:
        df = pl.read_csv(handle, try_parse_dates=True, dtypes=dtype_overrides)
        return df.to_pandas(use_pyarrow_extension_array=True)
    if pacsv is not None:
        handle.seek(0)
        table = pacsv.read_csv(handle, read_options=pacsv.ReadOptions(autogenerate_column_names=False))
        return table.to_pandas()
    handle.seek(0)
    return pd.read_csv(handle, dtype=dtype_overrides)


def _read_parquet(path: str) -> pd.DataFrame:
    fs, _, _ = fsspec.get_fs_token_paths(path)
    protocol = getattr(fs, "protocol", "file")
    if protocol in ("file", ""):
        if pl is not None:
            return pl.read_parquet(path).to_pandas(use_pyarrow_extension_array=True)
        if pq is not None:
            return pq.read_table(path).to_pandas()
        return pd.read_parquet(path)
    with fs.open(path, "rb") as fh:
        if pl is not None:
            return pl.read_parquet(fh).to_pandas(use_pyarrow_extension_array=True)
        if pq is not None:
            fh.seek(0)
            return pq.read_table(fh).to_pandas()
        fh.seek(0)
        return pd.read_parquet(fh)


LOADERS = {
    "generic_csv": load_generic_csv,
}
