import pandas as pd

from bkl import cleaning


def test_clean_pipeline_outputs_capacity_smooth(monkeypatch):
    df = pd.DataFrame(
        {
            "dataset": ["demo"] * 10,
            "cell_id": ["A1"] * 10,
            "cycle_index": list(range(10)),
            "capacity_ah": [3.0 - 0.01 * i for i in range(10)],
        }
    )
    monkeypatch.setattr(cleaning, "savgol_filter", None)
    cleaned = cleaning.clean_pipeline(df)
    assert "capacity_smooth" in cleaned.columns
    assert len(cleaned) == len(df)
