# Ingestion Playbook

1. **Profile the raw payload**
   - Inspect sample files (local or remote) for column names, units, and per-cycle semantics
   - Identify nominal capacity/voltage, timestamp origin, and any dataset-specific flags (fast charge, profile type)

2. **Extend `configs/datasets.yaml`**
   - Add a new dataset key with `file_pattern`, `column_map`, `unit_scaling`, and constants
   - Supported unit transforms: `seconds_to_datetime`, `a_to_c_rate` (uses `nominal_capacity_ah`), `kwh_to_ah` (requires `nominal_voltage_v`), `bool_from_int`
   - Optional `dtype_overrides` ensures correct parsing for sparse integer/float fields

3. **Validate locally**
   - `PYTHONPATH=src python -m bkl.cli --dataset new_dataset --path data/raw/new_dataset --out outputs/new_dataset --limit 1000 --log-level DEBUG`
   - Review JSON logs for duplicates removed, outliers clipped, smoothing mode
   - Inspect `processed_with_features.csv` to confirm column coercion and derived features

4. **Schema tightening**
   - Update `docs/data_dictionary.md` with dataset notes and optional fields
   - Add dataset-specific assertions or custom transforms if values need re-scaling

5. **Automated coverage**
   - Create fixture snippets under `tests/fixtures/` (if needed) and add a pytest covering the new loader/path
   - Ensure `pytest -k new_dataset` passes and update CI workflows

6. **Fleet integration**
   - For cloud buckets, pass `--path s3://bucket/prefix` (requires credentials via environment)
   - Schedule ingestion via Prefect/Airflow (see `docs/operations.md`), persisting outputs + logs per run

7. **Operational sign-off**
   - Share KPI summaries and dashboards with analysts for verification
   - Document lineage and retention policies in the data catalog / governance tooling
