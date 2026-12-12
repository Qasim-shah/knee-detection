# The largest branch resistance misses the slowest modeled response

At 25 °C the largest R1 in the LIC table occurs at state of charge 0.05. Its product with C1 is about 43.85 seconds. At 0.65 the resistance is smaller, but the corresponding product reaches 108.35 seconds. Looking up just the largest resistance gives a poor estimate of the longest memory in this model.

## A conditional calculation on the published parameters

Use R1_Ohm and C1_F from LIC_hppc_analysis.csv. Assume a first-order response whose normalized remainder at elapsed time t is exp(−t/τ), with τ = R1 × C1 in seconds. This is an explicit model for the comparison. No measured voltage is used to fit it here.

For each temperature calculate all ten products. Take their median and largest value, and use the latter to compute the largest residual fraction at 60 seconds.

| °C | Median τ, s | Maximum τ, s | Largest fraction after 60 s |
|---|---:|---:|---:|
| 15 | 50.79 | 91.39 | 0.519 |
| 20 | 48.11 | 102.39 | 0.557 |
| 25 | 46.70 | 108.35 | 0.575 |
| 30 | 49.86 | 116.36 | 0.597 |
| 35 | 54.58 | 118.02 | 0.601 |

## Check the ranking another way

A remainder above one half at 60 seconds requires a time constant above 60/ln(2), about 86.56 seconds. Exactly one entry per temperature qualifies, always at 0.65. At 120 seconds none qualifies. The largest R1 alone occurs at 0.05 at all five temperatures.

The result is a property of the paired parameter estimates. It supplies a check on a model import that might have sorted the two columns separately. It does not show that a particular physical transient decays with one exponential or quantify uncertainty in the fitted parameters.

---

### Data and scope

Independent analysis of Robert Gray and Christopher Vagg’s [280 Ah prismatic LFP cell data](https://doi.org/10.5281/zenodo.20813753) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use capacity_hppc_entropy.zip for the TEMPEST LIC cell. Omit only separator rows with all four fields empty in the raw files. Temperature labels identify tests. The five temperatures do not represent five independent cells.
