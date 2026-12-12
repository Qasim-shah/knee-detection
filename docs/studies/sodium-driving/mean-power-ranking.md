# Two ways of reporting mean power pick different driving blocks

In bat5 the first step of block B has a larger magnitude of mean power than the first step of A. Multiply the separate means of current and voltage and A appears larger. The reversal persists at the last repetition of both blocks.

## Recover the term lost by averaging first

For the first and last steps of each block check Power (W) against Current (A) times Voltage (V) on every row. The largest absolute disagreement stays below 0.000001 W. Then compute three row-weighted summaries per step.

Take the mean P of the recorded powers, the product M of mean current and mean voltage, and the mean product of deviations from those two means. Expanding the last expression gives P − M, the population covariance in watts. The directly centered calculation agrees within 10⁻⁷ W.

| bat5 step | P, W | M, W | Covariance, W |
|---|---:|---:|---:|
| 9 | −2.83043 | −2.89173 | +0.06130 |
| 20 | −2.85160 | −2.87242 | +0.02082 |
| 15 | −2.08955 | −2.16448 | +0.07493 |
| 26 | −2.12279 | −2.14915 | +0.02636 |

At the first comparison B leads by about 0.021 W in magnitude using P. Using M gives A a lead of 0.019 W. The between-block difference in the omitted term is larger than either margin.

## A case where the ordering survives

For bat6 steps 9 and 20, mean power magnitudes are 7.786 and 9.064 W. The separate means give 7.844 and 9.089 W. The approximation still changes both values but leaves the much wider gap in the same direction.

Retain the mean product when exporting step summaries. This calculation weights rows equally and preserves the logged sign. It measures neither time-integrated energy nor the mean absolute instantaneous power.

---

### Source and scope

Independent analysis of Shuquan Wang, Feng Gao, Hao Tian, Yusen Zhang and Wenjia Pan’s [sodium-ion driving records](https://doi.org/10.5281/zenodo.13836819) (2024, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)), associated with their [state-of-charge study](https://doi.org/10.1016/j.est.2024.112571). Use the two Driving_cycle_data_temp25 CSVs for bat6 and bat5. The three blocks A, B and C denote Step Index 9–15, 20–26 and 31–37. Match by step and within-step row unless specified. These checks concern the data and do not evaluate the published model.
