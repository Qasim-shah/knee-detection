# Architecture Overview

```text
+------------------+      +----------------------+      +-------------------+
| Raw data (CSV,   | ---> | bkl.io.load_dataset  | ---> | Pandera validation |
| Parquet, cloud)  |      |  • Config-driven     |      |  • enforce schema  |
+------------------+      |  • fsspec aware      |      +-------------------+
                               |
                               v
                        +--------------------+
                        | Cleaning pipeline  |
                        |  • Dedupe          |
                        |  • Outlier clip    |
                        |  • Smoothing       |
                        +--------------------+
                               |
                               v
                        +--------------------+
                        | Feature engineering|
                        |  • Degradation     |
                        |  • Resistance      |
                        |  • Energy metrics  |
                        +--------------------+
                               |
                               v
                        +--------------------+
                        | Knee detection     |
                        |  • Piecewise LS    |
                        |  • Kneedle         |
                        |  • ruptures        |
                        |  → Consensus + CI  |
                        +--------------------+
                               |
                               v
                        +--------------------+
                        | Reporting layer    |
                        |  • CSV outputs     |
                        |  • KPI summaries   |
                        |  • Plotly dashboards|
                        +--------------------+
```

## Key Modules
- `bkl.config`: Reads `configs/datasets.yaml`, exposes dataset metadata and loader descriptions
- `bkl.io`: Handles file discovery (local/cloud), column mapping, unit scaling, and Pandera validation
- `bkl.cleaning`: Deduplication, null handling, IQR clipping, smoothing with JSON logging instrumentation
- `bkl.features`: Adds degradation metrics, resistance/energy features, and exports KPI rollups
- `bkl.knee`: Three knee detectors + consensus voting and confidence scoring
- `bkl.visualize`: Static Matplotlib plots and Plotly HTML dashboards
- `bkl.cli`: Orchestrates full pipeline; configurable through CLI flags for dataset, config, logging, and limits

## Extensibility
- Add new datasets by updating `configs/datasets.yaml` and optionally custom helper functions in `bkl.io`
- Register additional feature builders or knee detectors by extending `features.add_rates` / `knee.detect_knees_for_group`
- Integrate with workflow managers by invoking the CLI or importing modules within Prefect/Airflow tasks

## Deployment Footprint
- Python 3.9+
- Dependencies: pandas, numpy, pyarrow/polars (optional acceleration), plotly, ruptures, pandera, prefect (optional)
- Container builds: copy repository, `pip install .`, run CLI with environment-provided cloud credentials

## Data Flow in Production
1. Scheduler triggers CLI with dataset key and path (local folder or cloud prefix)
2. Loader reads files in chunks, applies schema normalization + unit scaling
3. Cleaning stage logs QA stats; anomalies surface via log aggregation
4. Features and knee detectors produce enriched DataFrame
5. CLI exports per-cell and fleet CSVs, PNGs, HTML dashboards, and writes JSON logs
6. Prefect/Airflow marks run success; downstream analytics consume outputs or load into warehouses
