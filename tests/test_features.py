import numpy as np
import pandas as pd

from bkl import features


def sample_df():
    cycles = np.arange(0, 50)
    capacity = 3.2 - 0.002 * cycles
    df = pd.DataFrame(
        {
            "dataset": "demo",
            "cell_id": "A1",
            "cycle_index": cycles,
            "capacity_ah": capacity,
            "nominal_voltage_v": 3.7,
        }
    )
    return df


def test_add_rates_enhancements():
    df = sample_df()
    enriched = features.add_rates(df)
    assert "capacity_norm" in enriched.columns
    assert "energy_throughput_cum_wh" in enriched.columns
    assert enriched["capacity_norm"].iloc[0] == 1.0


def test_compute_group_kpis():
    df = sample_df()
    enriched = features.add_rates(df)
    enriched["knee_cycle_consensus"] = 25
    enriched["knee_confidence"] = 0.8
    kpis = features.compute_group_kpis(enriched)
    assert not kpis.empty
    record = kpis.iloc[0]
    assert record["knee_cycle_consensus"] == 25
    assert 0 <= record["capacity_retention_pct"] <= 100
