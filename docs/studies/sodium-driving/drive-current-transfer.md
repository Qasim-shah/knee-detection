# A single current multiplier fails on two of three driving blocks

The two driving CSVs have matching row counts at corresponding steps. Their current traces look compatible with a simple scale change. A scale of 0.32, suggested by the ratio of the initial currents near 1.6 and 5 A in step 2, works particularly well in the middle block. Its performance changes sharply elsewhere.

## Fit on the first repetition and test on the seventh

For each block let x be current in A from bat6 and y the corresponding value from bat5. In the first step fit y = gx without an intercept. Calculate g as the sum of xy divided by the sum of x². Freeze the multiplier and evaluate the square root of the mean squared current error at the final step.

| Steps used for fit → test | Fitted g | Test error, A | Test error with 0.32, A |
|---|---:|---:|---:|
| 9 → 15 | 0.374957 | 0.00367 | 0.24738 |
| 20 → 26 | 0.319932 | 0.00339 | 0.00339 |
| 31 → 37 | 0.333283 | 0.00249 | 0.04938 |

As a separate diagnostic, divide the sum of bat5 currents by the sum of bat6 currents on the test step. This gives 0.375085, 0.319958 and 0.333383. The close agreement supports the change in scale even under a different weighting of the samples.

## Where a fitted scale falls short

In step 20 the largest absolute residual is 0.1053 A despite a root mean square error below 0.004 A. A good average fit cannot establish sample-level equivalence. In step 26 the fixed factor even edges out the fitted one before rounding.

Keep block labels when comparing responses. A single rescaling would introduce substantial input error for A and C. These are empirical waveform ratios on selected repetitions. They carry no inference about rated capacities or allowable currents.

---

### Source and scope

Independent analysis of Shuquan Wang, Feng Gao, Hao Tian, Yusen Zhang and Wenjia Pan’s [sodium-ion driving records](https://doi.org/10.5281/zenodo.13836819) (2024, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)), associated with their [state-of-charge study](https://doi.org/10.1016/j.est.2024.112571). Use the two Driving_cycle_data_temp25 CSVs for bat6 and bat5. The three blocks A, B and C denote Step Index 9–15, 20–26 and 31–37. Match by step and within-step row unless specified. These checks concern the data and do not evaluate the published model.
