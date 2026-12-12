# How large must one miss be to change the winner?

Two knee predictors are evaluated on the same four cells. One predictor is consistently early. The other is almost exact except for a late prediction on the last cell. Derive the range where two common error summaries recommend different models.

## Keep the residual signs

Subtract the observed cycle from each prediction. A negative residual means early. All numbers are in cycles.

| Cell | Observed | Steady | Occasional miss |
|---|---:|---:|---:|
| A | 100 | 94 | 100 |
| B | 140 | 134 | 140 |
| C | 180 | 174 | 180 |
| D | 220 | 214 | 236 |

Steady has mean absolute error and root mean squared error of **6 cycles**. Occasional miss has errors 0, 0, 0 and +16. Its mean absolute error is **4**, while the square root of 256/4 gives **8**. The rankings disagree. Signed mean errors of −6 and +4 also tell you which side each model tends to miss on this set.

## Solve the crossover

Replace the last miss with a nonnegative value x. Mean absolute error is x/4 and root mean squared error is x/2. The first ties Steady at **24 cycles** and the second at **12 cycles**. Every value strictly between 12 and 24 leads to disagreement. Outside that interval one model wins both criteria, excluding ties.

Now remove each cell once. Omitting D makes Occasional miss perfect. Omitting any other cell leaves an absolute mean of 16/3, about 5.33, and a root mean square of 16/√3, about 9.24. The squared-error preference depends on a single observation.

## Use the result in a comparison

Specify the primary loss before reviewing predictions. Preserve both signs and magnitudes, and report how often the ranking changes when a cell is removed. Investigate the influential observation with the same quality checks used for the other cells. Disagreement between scores alone is no reason to discard it.

---

Battery Knee Lab · Synthetic reference case for [evaluate\_predictions](https://github.com/Qasim-shah/knee-detection/blob/20598a581599a73e2ccd20c78ca507eb16a91477/src/bkl/training_pipeline.py#L582). All values are invented for this check.
