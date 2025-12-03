from __future__ import annotations

import logging
from typing import Dict, List

import numpy as np
import pandas as pd

try:  # pragma: no cover - optional dependency
    from scipy.signal import savgol_filter
except ImportError:  # pragma: no cover - optional dependency
    savgol_filter = None

from .logutils import log_event

logger = logging.getLogger(__name__)


def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    before = len(df)
    df = df.drop_duplicates(subset=["dataset", "cell_id", "cycle_index"])
    log_event(logger, "clean.remove_duplicates", before=int(before), after=int(len(df)), removed=int(before - len(df)))
    return df


def enforce_monotonic_cycles(df: pd.DataFrame) -> pd.DataFrame:
    df = df.sort_values(["dataset", "cell_id", "cycle_index"])
    before = len(df)
    df = df.dropna(subset=["cycle_index", "capacity_ah"])
    log_event(logger, "clean.enforce_monotonic", before=int(before), after=int(len(df)))
    return df


def iqr_outlier_clip(df: pd.DataFrame, group_cols=("dataset", "cell_id")) -> pd.DataFrame:
    stats: List[Dict[str, int]] = []

    def clip_grp(g: pd.DataFrame) -> pd.DataFrame:
        q1, q3 = g["capacity_ah"].quantile([0.25, 0.75])
        iqr = q3 - q1
        lo, hi = q1 - 1.5 * iqr, q3 + 1.5 * iqr
        mask = (g["capacity_ah"] < lo) | (g["capacity_ah"] > hi)
        stats.append({"clipped": int(mask.sum())})
        g = g.copy()
        g["capacity_ah"] = g["capacity_ah"].clip(lo, hi)
        return g

    result = df.groupby(list(group_cols), group_keys=False).apply(clip_grp)
    total_clipped = sum(s["clipped"] for s in stats)
    log_event(logger, "clean.iqr_outlier_clip", groups=len(stats), total_clipped=int(total_clipped))
    return result


def smooth_capacity(
    df: pd.DataFrame, window: int = 11, poly: int = 2, group_cols=("dataset", "cell_id")
) -> pd.DataFrame:
    method = "savgol" if savgol_filter is not None else "rolling_mean"

    def smooth_grp(g: pd.DataFrame) -> pd.DataFrame:
        g = g.sort_values("cycle_index").copy()
        if len(g) >= window and savgol_filter is not None:
            sm = savgol_filter(g["capacity_ah"].to_numpy(), window_length=window, polyorder=poly)
            g["capacity_smooth"] = sm
        else:
            g["capacity_smooth"] = g["capacity_ah"].rolling(window=min(window, len(g)), min_periods=1).mean()
        return g

    result = df.groupby(list(group_cols), group_keys=False).apply(smooth_grp)
    log_event(logger, "clean.smooth_capacity", method=method, groups=result[list(group_cols)].drop_duplicates().shape[0])
    return result


def clean_pipeline(df: pd.DataFrame) -> pd.DataFrame:
    log_event(logger, "clean.pipeline_start", rows=len(df))
    df = remove_duplicates(df)
    df = enforce_monotonic_cycles(df)
    df = iqr_outlier_clip(df)
    df = smooth_capacity(df)
    log_event(logger, "clean.pipeline_complete", rows=len(df))
    return df


__all__ = [
    "clean_pipeline",
    "remove_duplicates",
    "enforce_monotonic_cycles",
    "iqr_outlier_clip",
    "smooth_capacity",
]
