# Operations Guide

## Logging & Monitoring
- The CLI configures logging through `bkl.logutils.configure_logging`; logs are JSON lines (`event`, `rows`, `total_clipped`, etc.)
- Set `BKL_LOG_LEVEL=DEBUG` (or `--log-level DEBUG`) for verbose pipeline diagnostics
- Stream logs to your observability stack (CloudWatch, Stackdriver, ELK) by redirecting stdout/stderr
- Key events:
  - `clean.pipeline_start` / `clean.pipeline_complete`: row counts entering/exiting cleaning
  - `clean.iqr_outlier_clip`: per-run outlier counts (monitor spikes)
  - `cli.start` / `cli.complete`: dataset identifiers, row counts, output directories

## Scheduling with Prefect
```python
from prefect import flow, task
from prefect_shell import ShellOperation

@task
def run_bkl(dataset: str, path: str, out: str):
    cmd = f"PYTHONPATH=src python -m bkl.cli --dataset {dataset} --path {path} --out {out}"
    ShellOperation(commands=[cmd]).run()

@flow(log_prints=True)
def nightly_ingestion():
    run_bkl("evbattery_field", "s3://fleet-data/daily/", "s3://analytics/bkl/2024-05-01/")

if __name__ == "__main__":
    nightly_ingestion()
```
- Configure retries/backoff in Prefect for transient cloud read issues
- Persist CLI stdout to artifacts for audit; ship CSV outputs to durable storage (S3/GCS/Azure Blob)

## Airflow DAG Skeleton
```python
from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

def bkl_task(dataset, path, out):
    return BashOperator(
        task_id=f"bkl_{dataset}",
        bash_command=f"cd /opt/bkl && PYTHONPATH=src python -m bkl.cli --dataset {dataset} --path {path} --out {out} --log-level INFO",
    )

with DAG("bkl_nightly", start_date=datetime(2024, 1, 1), schedule_interval="0 2 * * *", catchup=False) as dag:
    run_field = bkl_task("evbattery_field", "s3://fleet-data/daily/{{ ds }}", "/data/processed/{{ ds }}/")
```
- Use task-level `retries` and `retry_delay`
- Archive outputs + dashboards with execution date suffixes

## Data Quality Controls
- Inspect Pandera validation failures for missing IDs or invalid capacities; pipeline aborts early by design
- Track KPI deltas run-over-run; unexpected swings in `capacity_retention_pct` or `knee_confidence` can signal upstream issues
- Extend `tests/` with reproduction cases whenever data corrections are introduced

## Deployment & Packaging
- Build image with a slim Python base, copy repo, install `.[tests]` if running CI
- Export environment variables for cloud auth (AWS/GCP/Azure) before executing CLI
- For air-gapped deployments, pre-download wheels for `pandas`, `pyarrow`, `polars`, `ruptures`, `pandera`

## Support Runbooks
- **Late/failed ingestion**: re-run CLI with `--limit 5000 --log-level DEBUG` to reproduce against subset
- **Schema drift**: edit dataset entry in YAML, re-generate docs/tests, re-run `pytest`
- **Visualization issues**: regenerate dashboards by deleting `outputs/*/dashboards` and re-running CLI; Plotly HTMLs are static for sharing
