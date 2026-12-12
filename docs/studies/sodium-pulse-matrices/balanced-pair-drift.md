# Near-zero net charge leaves a moving voltage reference

Across 65 complete current sweeps, the difference between incoming and outgoing charge is always below 0.16% of their sum over the comparison interval. Yet in five final sweeps the voltage at the end of the last long rest exceeds the first long-rest endpoint by more than 23 mV. Matching the charge balance alone does not make the rest voltages interchangeable.

## Compare like endpoints

Use the four 25 °C pulse files and one copy of each −5 °C file pair, retaining bat1 and bat3. Split a file at each new Step Index 14. Require the complete sequence 14 through 73. This excludes the partial eleventh sweep of cold bat1. Take the last sample of step 18 and the last sample of step 73, each at the end of a two-minute break following a pulse pair and a shorter rest.

Subtract the first endpoint from the second for both capacity counters. Sum the two increases for gross throughput. Take their absolute difference for net imbalance. Multiply the corresponding voltage difference by 1000 for the signed drift in mV.

| Label | Positive drifts / complete sweeps | Sweep 1 | Sweep 11 |
|---|---:|---:|---:|
| −5, bat1 | 6/10 | −0.2 | unavailable |
| −5, bat3 | 10/11 | −7.5 | +36.8 |
| 25, bat1 | 10/11 | −3.7 | +28.1 |
| 25, bat2 | 10/11 | −3.8 | +28.5 |
| 25, bat3 | 10/11 | −2.1 | +23.6 |
| 25, bat4 | 10/11 | −2.1 | +23.7 |

The gross movement ranges from 171.16 to 171.46 mAh in the smaller class and 534.89 to 536.29 mAh in the larger. The largest measured imbalance is 0.820 mAh rounded upward.

## What a shared reference would hide

All six first sweeps move downward. In the four warm records each later sweep moves upward. A single signed offset across the entire file would miss this change of direction. Save the local rest endpoint with each pair. The current magnitude rises with order, and the summary cannot separate effects of order, temperature and relaxation or establish equilibrium.

---

### Source and scope

Independent analysis of Shuquan Wang, Feng Gao, Hao Tian, Yusen Zhang and Wenjia Pan’s [sodium-ion pulse data](https://doi.org/10.5281/zenodo.13836819) (2024, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)), associated with their [state-of-charge study](https://doi.org/10.1016/j.est.2024.112571). File labels identify the source exports. These checks concern the data and do not evaluate the published model.
