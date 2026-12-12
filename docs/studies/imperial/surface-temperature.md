# How close is the base temperature to the recorded cell surface?

Using the nominal base temperature as a proxy for the later surface average gives a mean absolute error of **3.993 °C** across 40 cells. A correction estimated from other protocols at the same setpoint reduces this to **0.971 °C**. An earlier observation from the same cell is more informative still.

## Separate the locations and time periods

The source experiment controls temperature at the base. Its performance table summarizes temperature measured partway along the cell. Compare the nominal value in each filename with the recorded set averages. This difference describes two locations and can include heat generated during cycling. Calling it sensor error would assume an unwarranted common temperature.

For each cell, take the simple mean of the set averages for sets 1–4 and separately for sets 5–8. Subtract the named base setpoint from each. There are no missing temperatures in these windows. Give each set equal weight regardless of duration. The second window is the prediction target.

| Base °C | Cells | Later surface minus base, range °C | Median difference °C |
|---|---:|---:|---:|
| 10 | 14 | 4.897 to 7.814 | 6.540 |
| 25 | 12 | 1.729 to 5.695 | 3.650 |
| 40 | 14 | 0.685 to 2.790 | 1.597 |

## Test two ways of filling an unavailable later average

For a cell without earlier telemetry, exclude its entire experiment. Use the median early difference of cells in other experiments at the same setpoint. Add that to its nominal temperature. For a cell with its own early telemetry, use its early surface mean directly. Compare absolute errors against the actual later window, averaging over cells.

| Base °C | Base alone | Other experiments | Same cell earlier |
|---|---:|---:|---:|
| 10 | 6.508 | 0.970 | 0.294 |
| 25 | 3.829 | 1.074 | 0.537 |
| 40 | 1.618 | 0.883 | 0.479 |
| All | 3.993 | 0.971 | 0.431 |

Both alternatives improve on the unadjusted proxy on average. Each makes one individual estimate worse. Keep observed surface temperature and base control in separate fields, and mark any filled value with its method.

These offsets come from this rig and set range. The analysis has no duration weighting, internal cell temperature or validation on a different cooling design. It cannot justify applying a universal correction to other experiments.

---

### Data and reproducibility

This is an independent secondary analysis of the [Imperial College 21700 cycling dataset](https://doi.org/10.5281/zenodo.10637534) by Niall Kirkaldy, Mohammad Amin Samieian, Gregory Offer, Monica Marinescu and Yatish Patel, version 1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [experiment descriptions](https://zenodo.org/records/10637534) and [original paper](https://doi.org/10.1016/j.jpowsour.2024.234185). Calculations and tables here are new. Cell letters are local to an experiment. Unless specified, the input is the per-cell CSV under Summary Data → Performance Summary in each experiment archive. The observations are laboratory measurements or published derived quantities, with no synthetic cells added.
