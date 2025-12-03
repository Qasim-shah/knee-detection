# Knee Prediction Training Workflow

This document describes how the `bkl.train_knee_model` CLI orchestrates downloading, normalising, featurising and training a model to predict degradation knees across laboratory and telematics datasets.

## Prerequisites
- Python 3.9+ with the dependencies from `pyproject.toml` (notably `scikit-learn`, `xgboost`, `requests`).
- Access credentials for gated datasets (Mendeley, Oxford ORA, Livewire DOE, etc.). The repository includes placeholder URLs; replace them with validated download links or drop pre-downloaded files into `artifacts/downloads/<dataset_key>/`.
- Smartcar OAuth token and vehicle IDs if telematics integration is desired (`SMARTCAR_TOKEN`, `SMARTCAR_VEHICLES`).
- DLP Labs API key and vehicle IDs for high-frequency telematics (`DLP_API_KEY`, `DLP_VEHICLES`).

## Datasets & Connectors
Each dataset is represented by a `DatasetSource` entry in `bkl.training_pipeline.DATASET_SOURCES`. The pipeline streams downloads to `artifacts/downloads/` and extracts CSV/Parquet files while respecting dataset-specific archive types. Sources that require credentials set `requires_auth=True` and read bearer tokens from environment variables such as `LIVEWIRE_TOKEN`, `MENDELEY_TOKEN`, or `OXFORD_TOKEN`. If tokens are unavailable, drop extracted files under `artifacts/downloads/manual/<dataset_key>/` and the loader will ingest them directly.

Normalisation maps source columns to the unified schema (`cell_id`, `cycle_index`, `capacity_ah`, `voltage`, `current`, `temperature_c`, `state_of_charge`, `timestamp`). Telemetry feeds (`smartcar_telematics`, `dlp_telematics`) are resampled to one-minute cadence during normalisation so laboratory and fleet records align temporally. Update `normalize_common_schema` when adding new datasets or adjusting field names.

## Feature Engineering
`engineer_features` computes per-cell aggregates:
- Early-cycle statistics (capacity, voltage, temperature) within the first 50 cycles.
- Mean/variance and extrema of voltage, current, temperature, and degradation rates over the full record.
- C-rate estimates for charge/discharge legs based on observed current and the measured initial capacity.
- Usage cadence metrics once timestamps are available (record duration, cycle span).
- Telematics-derived metrics (SoC window, time-at-high-SoC, charging session counts/durations, current split) are merged via `summarize_telematics` when Smartcar or DLP data is present.

Rolling degradation rates (`add_rates`) come from the existing cleaning/feature pipeline reused across the project.

## Knee Labelling
`derive_knee_labels` applies a slope-drop heuristic (50% reduction relative to early cycles) and falls back to the consensus knee detector (`bkl.knee.detect_knees_for_group`). Adjust thresholds or replace the heuristic for alternative business definitions.

## Model Training
- Gradient boosted trees via XGBoost (preferred) or `GradientBoostingRegressor` (fallback) handle heterogeneous numerical/categorical inputs.
- Data is split by cell/vehicle group using `GroupKFold` to avoid leakage.
- A hold-out `train_test_split` evaluates RMSE/MAE and an F1 score for predicting whether the knee occurs within a configurable horizon (default 100 cycles).
- The trained pipeline is serialised to `outputs/models/` (XGBoost JSON or scikit-learn Joblib) for downstream deployment.

## Running the CLI
```bash
PYTHONPATH=src python -m bkl.train_knee_model \
  --datasets livewire_courier pattern_ev mit_stanford_fastcharge \ 
  --storage-dir artifacts \
  --model-output outputs/models/knee_gradient_model \
  --smartcar-token $SMARTCAR_TOKEN --smartcar-vehicles VEHICLE_ID1 VEHICLE_ID2
```

The CLI prints JSON metrics and emits structured logs (`training.start`, `training.complete`).

## Extending
1. Add a new `DatasetSource` entry with download URL, archive type, and loader.
2. Update `normalize_common_schema` with field mappings.
3. Create feature augmentations within `engineer_features` (ensure deterministic joins).
4. Adjust or extend model training (e.g., add LSTM/TCN models) and log metrics for governance.

## Deployment Notes
- Wrap the trained pipeline in a FastAPI/Flask service to accept telematics payloads and return predicted knee cycles.
- Schedule CLI runs via Prefect/Airflow as described in `docs/operations.md` to refresh the model with new data.
- Archive datasets used for training to comply with reproducibility and licensing requirements.
