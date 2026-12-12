# Battery research guides

Use these studies to check a calculation, interpret a laboratory record or test how a conclusion depends on the comparison. Each report links to its inputs or supplies a small synthetic example. Results from a single cell, a simulation and an inventory answer different questions. Check the unit of observation before transferring a result.

## Start with a problem

| Question | First calculation to try |
|---|---|
| Do the counters reconcile? | [Rebuild a running sum with missing fields](cycle-summaries/partial-counter.md) |
| Are the samples paired? | [Count how many measurements a date join reuses](half-cell-design/start-date-matching.md) |
| Can a feature reveal the answer? | [Recover a capacity label from a later charge](paired-raw-records/half-charge-label.md) |
| Why does a curve change after plotting? | [Integrate at all original breakpoints](nextbms-half-cells/sweep-quadrature.md) |
| Does a temperature reading describe the session? | [Bound the effect of unknown start times](charging-overview/ambient-time-ambiguity.md) |
| Does a rest end at the same time each cycle? | [Compare fixed-time and last-sample voltages](endurance/rest-boundaries.md) |

## Worked examples with synthetic inputs

Start with [calculator checks](calculator-checks/README.md) for short hand calculations. Use [time, current and energy benchmarks](measurement-benchmarks/README.md) for implementation tests.

See also the [validation cases](../validation/README.md), [capacity curve exercises](../capacity_curve_exercises.md) and [fleet holdout exercise](../fleet_holdout_exercise.md).

## Public measurement archives

### Clocks, counters and import rules

- [Cycler formats and conversions](cycler-imports/README.md)
- [Six-channel bank telemetry](bank-telemetry/README.md)
- [Cycle summaries and temperature statistics](cycle-summaries/README.md)
- [XJTU feature tables](xjtu/README.md)
- [Self-discharge and low-current measurement](self-discharge/README.md)

### Ageing and reference measurements

- [Decision rules with repeated measurements](measurement-decisions/README.md)
- [Imperial College 21700 comparisons](imperial/README.md)
- [Exposure and checkpoint selection](exposure/README.md)
- [Matched stress protocols](stress-protocols/README.md)
- [Replicates at the same rate and temperature](paired-experiments/README.md)
- [Pouch-cell histories](pouch-cells/README.md)
- [Second-life LFP records](second-life-lfp/README.md)
- [A mixed inventory of 18650 cells](inventory/README.md)
- [Long-duration LFP cycling](endurance/README.md)

### Electrodes, pulses and spectra

- [Half-cell experimental design and geometry](half-cell-design/README.md)
- [NEXTBMS electrode measurements](nextbms-half-cells/README.md)
- [Measured impedance spectra](impedance/README.md)
- [A paired experiment from raw records to harmonics](paired-raw-records/README.md)
- [Bath voltage holds and log structure](bath/README.md)
- [Pulse response and model inputs](pulse-response/README.md)
- [LG M50 validation traces](lg-validation/README.md)

### Vehicle charging

- [Vehicle and equipment coverage](vehicle-catalog/README.md)
- [Charging sessions and ambient records](charging-overview/README.md)

## Models and scenario tables

Keep simulated trajectories and tabulated scenarios separate from laboratory observations. The [heavy-duty haul simulations](haul-simulations/README.md) compare model outputs. The [Riyadh workbook checks](scenario-curves/README.md) describe the supplied curves and the measurements needed to interpret them.

## Reproduction

For a measured record, follow the article’s data reference and use the stated version, units, grouping and exclusions. Keep missing values distinct from zero. Compute at full precision before comparing with rounded tables. For a synthetic problem, the numbers in the article are the test inputs. See the [data dictionary](../data_dictionary.md) for the repository’s own field conventions.
