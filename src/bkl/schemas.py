from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

import pandas as pd

try:
    import pandera as pa
    from pandera import Check, Column
except ImportError:  # pragma: no cover - optional dependency at runtime
    pa = None
    Column = Check = None


@dataclass
class BatteryRecord:
    dataset: str
    cell_id: str
    cycle_index: int
    capacity_ah: float
    timestamp: Optional[str] = None
    temperature_c: Optional[float] = None
    charge_c: Optional[float] = None
    discharge_c: Optional[float] = None
    internal_resistance_mohm: Optional[float] = None
    soh: Optional[float] = None
    ev_profile: Optional[bool] = None
    fast_charge: Optional[bool] = None


STANDARD_COLUMNS = [
    "dataset",
    "cell_id",
    "cycle_index",
    "capacity_ah",
    "timestamp",
    "temperature_c",
    "charge_c",
    "discharge_c",
    "internal_resistance_mohm",
    "soh",
    "ev_profile",
    "fast_charge",
]


OPTIONAL_DERIVED_COLUMNS = [
    "capacity_smooth",
    "d_capacity",
    "d_cycle",
    "deg_rate",
    "deg_rate_roll",
    "energy_throughput_wh",
    "energy_throughput_roll_wh",
    "resistance_delta_mohm",
    "resistance_delta_roll_mohm",
    "coulombic_efficiency",
]


def ensure_standard_columns(df: pd.DataFrame) -> pd.DataFrame:
    for col in STANDARD_COLUMNS:
        if col not in df.columns:
            df[col] = None
    df["cycle_index"] = pd.to_numeric(df["cycle_index"], errors="coerce").astype("Int64")
    df["capacity_ah"] = pd.to_numeric(df["capacity_ah"], errors="coerce")
    if "timestamp" in df.columns:
        df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
    boolish_cols = ["ev_profile", "fast_charge"]
    for col in boolish_cols:
        if col in df.columns:
            df[col] = df[col].map(_coerce_bool)
    return df


def _coerce_bool(val):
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


if pa is not None:
    RAW_DATA_SCHEMA = pa.DataFrameSchema(
        {
            "dataset": Column(pa.String, nullable=False, coerce=True),
            "cell_id": Column(pa.String, nullable=False, coerce=True),
            "cycle_index": Column(pa.Int64, nullable=False, coerce=True, checks=Check.ge(0)),
            "capacity_ah": Column(pa.Float64, nullable=False, coerce=True, checks=Check.gt(0)),
            "timestamp": Column(pa.DateTime, nullable=True, coerce=True),
            "temperature_c": Column(pa.Float64, nullable=True, coerce=True),
            "charge_c": Column(pa.Float64, nullable=True, coerce=True),
            "discharge_c": Column(pa.Float64, nullable=True, coerce=True),
            "internal_resistance_mohm": Column(pa.Float64, nullable=True, coerce=True, checks=Check.ge(0)),
            "soh": Column(pa.Float64, nullable=True, coerce=True, checks=[Check.ge(0), Check.le(1)]),
            "ev_profile": Column(pa.Bool, nullable=True, coerce=True),
            "fast_charge": Column(pa.Bool, nullable=True, coerce=True),
        },
        coerce=True,
        strict=False,
        name="bkl_raw_data",
    )
else:  # pragma: no cover - only triggered when pandera missing
    RAW_DATA_SCHEMA = None


def validate_raw_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    if RAW_DATA_SCHEMA is None:
        return df
    return RAW_DATA_SCHEMA.validate(df, lazy=True)


__all__ = [
    "BatteryRecord",
    "STANDARD_COLUMNS",
    "OPTIONAL_DERIVED_COLUMNS",
    "ensure_standard_columns",
    "validate_raw_dataframe",
]
