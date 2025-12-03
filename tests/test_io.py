import pandas as pd

from bkl import io


def test_load_generic_csv(tmp_path):
    csv = tmp_path / "sample.csv"
    csv.write_text("dataset,cell_id,cycle_index,capacity_ah\ndemo,A1,0,3.0\n", encoding="utf-8")
    df = io.load_generic_csv(str(csv), dataset_name="demo")
    assert set(["dataset", "cell_id", "cycle_index", "capacity_ah"]).issubset(df.columns)
    assert df.loc[0, "dataset"] == "demo"
    assert df.loc[0, "cycle_index"] == 0


def test_load_dataset_from_config(tmp_path):
    # reuse generic entry via config
    csv = tmp_path / "generic.csv"
    csv.write_text("cell_id,cycle_index,capacity_ah\nA1,0,3.0\n", encoding="utf-8")
    df = io.load_dataset("generic_csv", str(tmp_path))
    assert not df.empty
    assert df["cell_id"].iloc[0] == "A1"
