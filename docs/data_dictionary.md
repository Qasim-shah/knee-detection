# Unified Battery Dataset Schema

| Column | Type | Description |
| --- | --- | --- |
| `dataset` | string | Dataset key/label for the record (matches `configs/datasets.yaml`) |
| `cell_id` | string | Unique cell or pack identifier inside the dataset |
| `cycle_index` | integer | Incremental cycle counter (0-based) |
| `capacity_ah` | float | Discharge capacity in ampere-hours |
| `timestamp` | datetime | Optional timestamp for the cycle (converted from seconds when provided) |
| `temperature_c` | float | Mean cell temperature during cycle (°C) |
| `charge_c` | float | Charge rate in C (amps normalized by nominal capacity) |
| `discharge_c` | float | Discharge rate in C |
| `internal_resistance_mohm` | float | Internal resistance (milliohms) |
| `soh` | float | State-of-health (0–1) if available |
| `ev_profile` | bool | Flag for EV profile cycles |
| `fast_charge` | bool | Flag for fast-charge events |
| `nominal_capacity_ah` | float | (Derived) Nominal capacity supplied via dataset constants |
| `nominal_voltage_v` | float | (Derived) Nominal voltage for energy throughput calculations |
| `capacity_smooth` | float | Smoothed capacity used for feature & knee calculations |
| `deg_rate` / `deg_rate_roll` | float | Per-cycle degradation slope and rolling median |
| `capacity_norm` | float | Capacity normalized to first valid cycle |
| `capacity_delta_pct` | float | Percent change in capacity vs. first valid cycle |
| `slope_window_20` | float | Approximate slope over trailing 20 cycles |
| `resistance_delta_mohm` | float | Change in internal resistance relative to first valid measurement |
| `energy_throughput_wh` | float | Per-cycle energy (Ah × nominal voltage) |
| `energy_throughput_cum_wh` | float | Cumulative energy throughput (Wh) |
| `knee_cycle_pw` / `knee_cycle_kn` / `knee_cycle_rp` | integer | Knee location estimates by piecewise/Kneedle/ruptures |
| `knee_cycle_consensus` | integer | Consensus knee cycle selected by voting |
| `knee_confidence` | float | Fraction of algorithms agreeing within ±5 cycles |

## Dataset Notes

### generic_csv
- Use for already-clean CSVs; override dataset label via CLI `--dataset-label`
- Constants: `nominal_capacity_ah=1.0`

### stanford_osf
- Maps `Cell`, `Cycle_Index`, `Test_Time (s)` to standard columns
- `seconds_to_datetime` converts test time to UTC timestamps (origin can be tuned per site)
- `a_to_c_rate` divides current by `nominal_capacity_ah=3.3`

### mendeley_fixed_vs_arbitrary
- Converts `current_a` to C-rate with `nominal_capacity_ah=2.6`
- Temperature and fast-charge flags carried into schema when present

### lfp_124_fastcharge
- Fast-charge flag coerced to boolean; resistance tracked in milliohms
- Ideal for monitoring `resistance_delta_mohm` trends post knee

### evbattery_field
- Accepts Parquet sessions, converts estimated capacity (kWh) to Ah using `nominal_voltage_v=360`
- Works with `fsspec` remote URLs (`s3://`, `gs://`) for fleet-scale ingestion

### nasa
- Laboratory cycles with second-based timestamps converted to datetime
- Baseline capacity defaults to 2.0 Ah constant for rate normalization

Update `configs/datasets.yaml` alongside this document whenever columns or constants change.
