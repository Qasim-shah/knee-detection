# Nineteen resets and one missing stretch of wall time

Sorting a Neware rate-test export by its Total Time field moves 13,004 of its 13,086 records. Only 19 rows need a revised program time. The wall clock presents a separate problem at one of those rows, with a gap of more than ten hours.

## Use step structure before sorting

Take the SINTEF Neware CSV identified as Time_Bug. Confirm that DataPoint increases by one throughout the supplied order. Convert the two duration columns to integer milliseconds. Mark each decrease in Total Time. There are 19 decreases and all occur on the first row of a new step, with both durations reset to zero.

Estimate each boundary two ways. Take the next row’s Total Time minus its within-step Time, requiring the next row to belong to the same step. Separately take the preceding row’s Total Time. The two estimates agree to the millisecond at all 19 boundaries.

| New step | Raw total, s | Reconstructed total, s |
|---|---:|---:|
| 2 | 0 | 7,200.000 |
| 3 | 0 | 13,955.630 |
| 19 | 0 | 111,422.720 |
| 21 | 0 | 125,192.650 |

Replace only the flagged values in a derived column. Total time then never decreases and every within-step increment agrees with the step timer. Preserve equal-time boundary rows in their original order. The sorting counterexample uses a stable ascending sort on the original total.

## Check the independent calendar

At 18 step boundaries the adjacent Date entries agree to the displayed second. At the transition from step 17 to step 19 the calendar advances by 36,543 seconds, while reconstructed program time advances by zero. Step 18 has no rows in this table.

The final program duration is 125,628.170 seconds. The wall clock spans 162,167 seconds. Keep both clocks and mark the transition explicitly when reporting durations. The program reconstruction restores internally consistent step accounting. It cannot determine what occurred during the unrecorded calendar interval or justify integrating across it.

---

### Data and attribution

Original secondary analysis of Simon Clark, Julian Tolchard, Dennis Kopljar, Christina Schmitt and Elias Barbers, [Battery Datasets for Testing Data Pipelines and Workflow Automation](https://doi.org/10.5281/zenodo.18986774), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The authors intentionally included some problematic exports. The calculations here measure consequences for specific files. They do not characterize other instruments or software versions.
