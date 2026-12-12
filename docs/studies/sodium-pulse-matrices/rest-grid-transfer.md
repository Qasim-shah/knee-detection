# Can one battery’s voltage table locate a point in another test?

Using a second file of the same nominal size, a simple voltage lookup recovers the position along a pulse schedule with 0.082 percentage points of mean absolute error. Borrowing the table from the other size class gives 3.024 points. The calculation is deliberately about locating an observation along a schedule. It has no independent measurement of true state of charge.

## Build four tables

Use the four 25 °C enhanced pulse CSVs. Batteries 1 and 2 carry the 3.2 Ah label and 3 and 4 the 10 Ah label. In each file take the final voltage of each occurrence of step 18, the first extended rest of a sweep. Assign positions 0, 10, …, 100 in acquisition order. The eleven voltages in each table decline strictly, so every in-range query has one inverse.

For each file in turn use its voltages as queries against the other three tables. Find the adjacent reference voltages bracketing a query and linearly interpolate **position**. Verify by interpolating voltage back at that position. Leave outside queries unanswered. Measure the absolute difference between recovered and assigned positions.

| Reference relative to query | In range / attempted | Mean error, points | Largest error, points |
|---|---:|---:|---:|
| Same size, other battery | 40/44 | 0.082 | 0.350 |
| Other size | 80/88 | 3.024 | 6.341 |

## Preserve the direction of transfer

Battery 2 read against battery 3 gives eleven estimates and the largest error, at position 60. Reading battery 3 against battery 2 yields only nine estimates and a maximum error of 4.297 points at position 50. Averaging only one direction would conceal the different coverage.

The two rows have the same proportion of unanswered queries. Neither summary charges an error for abstaining. The twelve directed comparisons reuse just four tables, and size is confounded with battery type. Use a separate coverage field when testing a lookup and report the original rest timing along with its voltage grid.

---

### Source and scope

Independent analysis of Shuquan Wang, Feng Gao, Hao Tian, Yusen Zhang and Wenjia Pan’s [sodium-ion pulse data](https://doi.org/10.5281/zenodo.13836819) (2024, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)), associated with their [state-of-charge study](https://doi.org/10.1016/j.est.2024.112571). File labels identify the source exports. These checks concern the data and do not evaluate the published model.
