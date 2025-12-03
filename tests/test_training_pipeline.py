import numpy as np
import pandas as pd

from bkl.training_pipeline import derive_knee_labels, engineer_features, train_gradient_model


def _synthetic_dataset(cell_id: str = "C1", dataset: str = "demo") -> pd.DataFrame:
    cycles = np.arange(0, 120)
    capacity = np.where(cycles < 70, 3.2 - 0.001 * cycles, 3.2 - 0.001 * 70 - 0.004 * (cycles - 70))
    df = pd.DataFrame(
        {
            "dataset": dataset,
            "cell_id": cell_id,
            "cycle_index": cycles,
            "capacity_ah": capacity,
            "voltage": 3.6 + 0.01 * np.sin(cycles / 10.0),
            "current": 1.0 + 0.1 * np.cos(cycles / 5.0),
            "temperature_c": 25 + 0.05 * cycles,
        }
    )
    return df


def test_derive_knee_labels_identifies_change():
    df = _synthetic_dataset()
    labels = derive_knee_labels(df)
    assert not labels.isna().all()
    knee_cycle = labels.iloc[0]
    assert 60 <= knee_cycle <= 90


def test_train_gradient_model_on_synthetic_features():
    df = _synthetic_dataset()
    feature_table = engineer_features(df)
    knee_cycle = derive_knee_labels(df).iloc[0]
    feature_table["knee_cycle"] = knee_cycle

    target = feature_table.pop("knee_cycle")
    groups = feature_table["cell_id"].astype(str)
    features_for_model = feature_table.drop(columns=["cell_id"]) if "cell_id" in feature_table.columns else feature_table

    model, metrics = train_gradient_model(features_for_model, target, groups)
    preds = model.predict(features_for_model)

    assert preds.shape[0] == len(target)
    assert "cv_rmse_mean" in metrics
