from __future__ import annotations

import numpy as np
import pandas as pd


def _first_valid(series: pd.Series) -> float | None:
    cleaned = series.dropna()
    if cleaned.empty:
        return None
    return float(cleaned.iloc[0])


def add_rates(df: pd.DataFrame) -> pd.DataFrame:
    def fx(g: pd.DataFrame) -> pd.DataFrame:
        g = g.sort_values("cycle_index").copy()
        g["capacity_smooth"] = g.get("capacity_smooth", g["capacity_ah"]).astype(float)
        g["d_capacity"] = g["capacity_smooth"].diff()
        g["d_cycle"] = g["cycle_index"].diff()
        g["deg_rate"] = g["d_capacity"] / g["d_cycle"]
        g["deg_rate_roll"] = g["deg_rate"].rolling(5, min_periods=1).median()

        baseline = _first_valid(g["capacity_smooth"])
        if baseline is None or baseline == 0:
            baseline = _first_valid(g["capacity_ah"])

        if baseline and baseline != 0:
            g["capacity_norm"] = g["capacity_smooth"] / baseline
            g["capacity_delta_pct"] = (g["capacity_smooth"] - baseline) / baseline * 100
            g["deg_rate_pct"] = g["deg_rate"] / baseline * 100
            g["deg_rate_roll_pct"] = g["deg_rate_roll"] / baseline * 100
        else:
            g["capacity_norm"] = np.nan
            g["capacity_delta_pct"] = np.nan
            g["deg_rate_pct"] = np.nan
            g["deg_rate_roll_pct"] = np.nan

        window = 20
        denom = g["cycle_index"] - g["cycle_index"].shift(window)
        g["slope_window_20"] = (g["capacity_smooth"] - g["capacity_smooth"].shift(window)) / denom
        g["slope_window_20"] = g["slope_window_20"].rolling(3, min_periods=1).median()

        if "internal_resistance_mohm" in g.columns and g["internal_resistance_mohm"].notna().any():
            baseline_res = _first_valid(g["internal_resistance_mohm"])
            if baseline_res is not None:
                g["resistance_delta_mohm"] = g["internal_resistance_mohm"] - baseline_res
                g["resistance_delta_roll_mohm"] = g["resistance_delta_mohm"].rolling(10, min_periods=1).median()

        if "nominal_voltage_v" in g.columns and g["nominal_voltage_v"].notna().any():
            voltage = g["nominal_voltage_v"].astype(float).ffill().bfill()
            g["energy_throughput_wh"] = g["capacity_smooth"] * voltage
            g["energy_throughput_cum_wh"] = g["energy_throughput_wh"].cumsum()
            g["energy_throughput_roll_wh"] = g["energy_throughput_wh"].rolling(50, min_periods=1).sum()

        return g

    return df.groupby(["dataset", "cell_id"], group_keys=False).apply(fx)


def compute_group_kpis(df: pd.DataFrame) -> pd.DataFrame:
    records: list[dict[str, float | int | str | None]] = []
    for (ds, cid), g in df.groupby(["dataset", "cell_id"]):
        g = g.sort_values("cycle_index")
        baseline = _first_valid(g.get("capacity_smooth", pd.Series(dtype=float)))
        if (baseline is None or baseline == 0) and "capacity_ah" in g:
            baseline = _first_valid(g["capacity_ah"])

        latest_series = g.get("capacity_smooth", pd.Series(dtype=float)).dropna()
        if latest_series.empty and "capacity_ah" in g:
            latest_series = g["capacity_ah"].dropna()
        latest = float(latest_series.iloc[-1]) if not latest_series.empty else np.nan

        knee_consensus = g.get("knee_cycle_consensus")
        knee_cycle = int(knee_consensus.dropna().iloc[0]) if knee_consensus is not None and knee_consensus.notna().any() else None

        post_knee = g if knee_cycle is None else g[g["cycle_index"] >= knee_cycle]
        deg_rate_post = post_knee["deg_rate_roll"].median() if "deg_rate_roll" in post_knee.columns else np.nan

        energy_total_kwh = np.nan
        if "energy_throughput_cum_wh" in post_knee.columns and post_knee["energy_throughput_cum_wh"].notna().any():
            energy_total_kwh = post_knee["energy_throughput_cum_wh"].iloc[-1] / 1000.0

        capacity_retention = np.nan
        if baseline and baseline != 0 and not np.isnan(baseline):
            capacity_retention = float(latest / baseline * 100)

        confidence = np.nan
        if "knee_confidence" in g.columns and g["knee_confidence"].notna().any():
            confidence = float(g["knee_confidence"].dropna().iloc[0])

        record: dict[str, float | int | str | None] = {
            "dataset": ds,
            "cell_id": cid,
            "cycles_recorded": int(g["cycle_index"].max()) if not g.empty else 0,
            "capacity_retention_pct": capacity_retention,
            "median_deg_rate_post_knee": deg_rate_post,
            "knee_cycle_consensus": knee_cycle,
            "knee_confidence": confidence,
            "energy_throughput_post_knee_kwh": energy_total_kwh,
        }
        if "resistance_delta_mohm" in g.columns and g["resistance_delta_mohm"].notna().any():
            record["resistance_delta_mohm_end"] = float(g["resistance_delta_mohm"].dropna().iloc[-1])
        records.append(record)
    return pd.DataFrame(records)


__all__ = ["add_rates", "compute_group_kpis"]
