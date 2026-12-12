# Fixed increments or fixed fractions for a 100-cycle forecast?

In four rapidly declining series, a two-point forecast based on proportional loss has a mean absolute error of 3.61 percentage points when the second observation is at index 20. Extending the same loss in percentage points gives 28.09 points of error. Preventing negative forecasts closes much of the gap, though the choice still matters.

## Hold the target fixed

Take all four cycling-folder summaries in 1C group 05. Divide discharge by discharge at index 0, then reserve the value at index 100 for scoring. For each earlier index j in the table, let r be the ratio observed at j. Use only the starting value and that ratio to make each forecast.

* Persistence keeps r unchanged.
* Fixed increments give 1 + (r − 1) × 100 / j.
* The bounded version replaces any negative fixed-increment forecast with zero.
* Fixed fractions give r raised to the power 100 / j.

| Last input index | Persistence | Fixed increments | Bounded | Fixed fractions |
|---|---:|---:|---:|---:|
| 20 | 42.61 | 28.09 | 12.72 | 3.61 |
| 40 | 28.64 | 18.82 | 10.32 | 3.57 |
| 60 | 17.18 | 11.56 | 8.81 | 1.90 |

Entries are mean absolute errors in percentage points with equal weight per series. Verify the fourth rule independently by taking a logarithm, scaling by 100 / j and exponentiating.

## A failure on each side

Series 05–01 has 67.706% remaining at index 20. The straight extension predicts −61.469% where the held-out measurement is 16.408%. The fractional rule gives 14.228%. For series 05–04 with inputs through 60, the linear forecast of 52.136% is closer to the actual 53.186% than the fractional forecast of 56.880%.

The three horizons share the same four targets. They give a sensitivity check with four series, not twelve independent validations. Group 05 was chosen for pronounced decline. The comparison says little about nearly flat curves, later transitions or absolute service life.

---

### Data and scope

Independent analysis of Pirmin Stüble and colleagues’ [From Powder to Pouch Cell research archive](https://doi.org/10.5281/zenodo.12165686) (2024, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). The two numbers in a series label identify the group and file number after summary_1C_ in the CSV name. Indices start at zero. Capacity comparisons use within-file ratios or the original numeric scale because the summary headers omit physical units.
