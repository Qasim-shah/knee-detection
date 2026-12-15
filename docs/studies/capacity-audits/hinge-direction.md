# A strong hinge fit can point toward slower loss

A knee finder seeks a turn toward faster decline. An unrestricted hinge can also win by flattening a steep initial fall. In experiment 5 the median improvement over a straight line exceeds 94%, yet all eight selected changes point upward.

## Inspect the sign of the fitted bend

Fit retention against set number t, using the entire history per cell. At each integer knot k from 2 to the last set minus two, add one predictor h = max(t − k, 0) to a line with intercept. Its coefficient is the change in slope in percentage points per set. A negative coefficient is required for a turn toward faster loss.

A short calculation avoids a three-column solver. Subtract each variable’s own fitted straight line from retention and h, leaving vectors d and z. Divide their dot product by the squared length of z to get the coefficient b. Select the largest reduction in squared error, b² times the squared length of z. Express the gain as a percentage of the original straight-line error.

| Experiment | Cells | Positive changes | Median gain % | Median slope change | No negative candidate |
|---|---:|---:|---:|---:|---:|
| 1 | 9 | 4 | 94.85693 | -0.65574 | 4 |
| 2 | 6 | 6 | 82.18059 | 0.86809 | 6 |
| 3 | 9 | 7 | 41.36084 | 1.06778 | 5 |
| 4 | 8 | 6 | 88.17332 | 2.33495 | 6 |
| 5 | 8 | 8 | 94.49196 | 2.38563 | 8 |

Check the arithmetic by summing squared values of d − bz and subtracting from the original error. The reduction matches the score at every candidate. The remaining h residuals must also sum to zero and have zero dot product with t.

Across all 40 histories, 31 winning coefficients are positive. For 29 histories even searching the entire candidate set yields no negative estimate. Experiment 3 illustrates the distinction between those two counts. Seven winners are positive, but only five histories lack a negative alternative.

Store the signed change with the fit score. When no admissible bend exists, leave the acceleration label empty. This retrospective diagnostic uses all visits. It neither validates a physical onset date nor provides an out-of-sample confidence level.

---

### Data and scope

Niall Kirkaldy, Mohammad Amin Samieian, Gregory Offer, Monica Marinescu and Yatish Patel’s [21700 cycling data, v1](https://doi.org/10.5281/zenodo.10637534). Use Summary Data → Performance Summary in experiments 1–5, keeping cell letters local to each experiment. At each reference test use 100 × C/10 Capacity divided by that cell’s initial C/10 Capacity. Index by Ageing Sets starting at zero. A set has different exposure across experiments. Original secondary analysis and new tables. Source data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
