# Does a second fitted line improve a later capacity estimate?

Across 40 trajectories, a two-segment fit reduces mean absolute error at the eighth ageing set from **3.310 to 1.203 percentage points** compared with one line. In one experiment it performs slightly worse on average, even though every segmented fit reduces training error.

## Hide the later capacities

For each file take sets 0 through 6 as the training sample. Use cumulative throughput in thousands of Ah as the horizontal coordinate and C/10 capacity relative to set zero in percent as the response. Reserve the capacities at sets 7 and 8. Evaluate only set 8, supplying its observed throughput as the requested coordinate.

Fit three alternatives within each cell.

1. Estimate one least-squares line with an intercept across all seven training points.
2. Split after three or four observations. Fit independent lines on both sides, with at least three observations per segment. Choose the lower sum of squared training residuals across both sides, favoring the earlier split in a tie. Extend the right line to the target.
3. Carry the capacity percentage at set 6 forward unchanged.

## Check the withheld value

The earlier split wins in 29 cells and the later split in 11. The median proportional reduction in squared training error is 83.4%. The table gives the mean absolute error on set 8, in percentage points, and counts how often segmentation beats the single line there.

| Experiment | One line | Two lines | Carry forward | Wins |
|---|---:|---:|---:|---:|
| 1 | 5.270 | 0.901 | 2.245 | 7/9 |
| 2,2 | 1.082 | 0.324 | 1.377 | 5/6 |
| 3 | 1.581 | 1.594 | 3.496 | 4/9 |
| 4 | 4.521 | 2.264 | 4.983 | 8/8 |
| 5 | 3.512 | 0.701 | 1.868 | 8/8 |

The median absolute errors across cells are 2.302, 0.591 and 2.010 points respectively. The result is visible in both average and median errors, but the exception in experiment 3 matters when transferring the rule.

This is a conditional extrapolation benchmark. It assumes the requested throughput is known. No algorithm predicts when the cell will reach it. The lines can jump at their join and the chosen split need not be a physical knee.

---

### Data and reproducibility

This is an independent secondary analysis of the [Imperial College 21700 cycling dataset](https://doi.org/10.5281/zenodo.10637534) by Niall Kirkaldy, Mohammad Amin Samieian, Gregory Offer, Monica Marinescu and Yatish Patel, version 1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [experiment descriptions](https://zenodo.org/records/10637534) and [original paper](https://doi.org/10.1016/j.jpowsour.2024.234185). Calculations and tables here are new. Cell letters are local to an experiment. Unless specified, the input is the per-cell CSV under Summary Data → Performance Summary in each experiment archive. The observations are laboratory measurements or published derived quantities, with no synthetic cells added.
