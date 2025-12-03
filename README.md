# Battery Knee Lab (bkl)

Enterprise-ready analytics toolkit to load, clean, engineer, and visualize lithium-ion battery lifecycle data. Works across public lab datasets and real-world EV fleets with configurable ingesters, knee detection ensembles, KPI reporting, and interactive dashboards.

## Highlights
- Config-driven ingestion (`configs/datasets.yaml`) with Pandera validation, fsspec cloud paths, and optional PyArrow/Polars acceleration
- Robust cleaning pipeline with JSON logging, Savitzky–Golay or rolling smoothing, and outlier clipping transparency
- Feature engineering captures degradation rates, resistance deltas, energy throughput, and consensus knees (piecewise/Kneedle/ruptures)
- Automated KPI outputs for each cell plus fleet rollups, and Plotly dashboards for capacity and health metrics
- Generic CSV loader now guesses common column names (cycle, capacity, cell id, time) so you can point it at almost any file
- Ready for production orchestration via Prefect/Airflow, container packaging, and automated pytest coverage

## Quick Start
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Dataset discovery and schema overview
PYTHONPATH=src python -m bkl.cli --list-datasets

# Run synthetic demo (saves CSVs, static PNGs, Plotly dashboards)
PYTHONPATH=src python -m bkl.cli --demo --out outputs/demo

# Real data (local folder or cloud prefix)
PYTHONPATH=src python -m bkl.cli --dataset stanford_osf --path data/raw/stanford --out outputs/stanford --log-level INFO
```

Outputs include:
- `processed_with_features.csv` – cleaned + feature-engineered cycles
- `knee_summary.csv` – knee predictions per cell (all algorithms + consensus)
- `kpi_summary.csv` – degradation KPIs and energy metrics per cell
- `fleet_summary.csv` – dataset-level aggregates (P95 cycles, retention, confidence)
- `figures/` – static Matplotlib PNGs (capacity traces + knees)
- `dashboards/` – Plotly HTML dashboards with derived metrics overlays

## Configurable Ingestion
- Edit `configs/datasets.yaml` to map raw column names, units, and constants (nominal capacity, voltage, etc.)
- Each dataset entry supports `file_pattern`, optional cloud prefixes, and unit transforms (`seconds_to_datetime`, `a_to_c_rate`, `kwh_to_ah`, `bool_from_int`)
- CLI options: `--config` for custom YAML, `--limit` for sampling, `--dataset-label` for custom dataset names on generic CSVs
- Validation errors (pandera) report missing IDs, invalid capacities, and dtype coercion issues before proceeding

See `docs/data_dictionary.md` for the unified schema and dataset notes; `docs/ingestion_playbook.md` walks through onboarding a new dataset.

## Analytics & Dashboards
- Feature set: normalized capacity, degradation slopes, resistance deltas, energy throughput roll-ups, rolling degradation rates
- Knee ensemble: piecewise least squares, Kneedle, ruptures binary segmentation, with consensus voting + confidence scoring
- KPI exports quantify retention, post-knee degradation, energy throughput, and resistance drift per cell
- `dashboards/` HTML files show capacity, smoothed traces, knee annotations, rolling metrics, and can be shared with stakeholders without notebooks

## Knee Model Training
- Use the CLI wrapper: `PYTHONPATH=src python -m bkl.train_knee_model --datasets livewire_courier pattern_ev ...`
- The training pipeline downloads laboratory datasets (see `DATASET_SOURCES` in `bkl/training_pipeline.py`) and merges Smartcar/DLP telematics when credentials are supplied.
- Configure API tokens via env vars (`SMARTCAR_TOKEN`, `SMARTCAR_VEHICLES`, `DLP_API_KEY`, `DLP_VEHICLES`) or CLI flags.
- Outputs include cross-validation metrics, hold-out evaluation, and a persisted model under `outputs/models/`.
- Knee labels derive from degradation slope heuristics with changepoint fallback; adjust thresholds in `derive_knee_labels` if your definition differs.

Refer to `docs/knee_training.md` for detailed configuration and extension guidance.

## Reliability & Operations
- JSON logging via `bkl.logutils` streams pipeline events and data-quality stats (duplicates removed, outliers clipped, smoothing method)
- `pytest` suite covers loaders, features, cleaning fallbacks, and knee consensus logic (`pytest` extra dependencies in `pyproject.toml`)
- Run tests: `PYTHONPATH=src pytest`
- Production orchestration: integrate `bkl.cli` in Prefect/Airflow flows (see `docs/operations.md`), capture outputs per run, archive logs
- Containerization guidance and architecture overview live in `docs/architecture.md`

## Contributing
- Follow coding standards in `docs/contributing.md` (naming, typing, docs, tests)
- Update unit tests for any new loaders/features; keep configs synchronized with `docs/data_dictionary.md`
- Use `log_event` for pipeline steps so operations can audit changes at scale
