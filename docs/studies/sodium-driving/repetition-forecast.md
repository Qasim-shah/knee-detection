# A second voltage interval cuts forecast error in six driving sequences

Seven consecutive steps in each block give a small forecasting test. If a straight line through the first two step means is extended to the end, the error can exceed 100 mV on average. Waiting one more step improves the forecast in all six sequences.

## Freeze the inputs at the third step

Average all reported voltage samples within each step. Number the seven resulting means from 1 to 7. Score only steps 4 through 7. Use three predictors that have no access to the scoring rows.

- Start at mean 1 and add the difference between means 2 and 1 for each step advanced.
- Start at mean 1 and add half the difference between means 3 and 1 per step.
- Repeat mean 3 unchanged.

Average the four absolute prediction errors per sequence and convert volts to millivolts.

| Sequence | First interval | First two intervals | Repeat third |
|---|---:|---:|---:|
| bat6 A | 50.97 | 6.83 | 297.41 |
| bat6 B | 36.17 | 16.00 | 356.52 |
| bat6 C | 75.61 | 21.71 | 258.93 |
| bat5 A | 60.78 | 13.43 | 399.04 |
| bat5 B | 73.10 | 10.00 | 396.38 |
| bat5 C | 120.54 | 28.68 | 306.70 |

## Check the direction of the remaining error

Every sequence has strictly decreasing step means. The second rule still overshoots the final voltage of bat6 B by 36.27 mV and undershoots that of bat5 C by 31.88 mV. A universal additive correction would worsen at least one of those forecasts.

These are forecasts of row-averaged terminal voltage under the recorded repetitions. The inputs come from the same run as the targets, which is appropriate for within-run extrapolation. They do not test generalization to a new cell, a different loading sequence or long-term capacity decline.

---

### Source and scope

Independent analysis of Shuquan Wang, Feng Gao, Hao Tian, Yusen Zhang and Wenjia Pan’s [sodium-ion driving records](https://doi.org/10.5281/zenodo.13836819) (2024, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)), associated with their [state-of-charge study](https://doi.org/10.1016/j.est.2024.112571). Use the two Driving_cycle_data_temp25 CSVs for bat6 and bat5. The three blocks A, B and C denote Step Index 9–15, 20–26 and 31–37. Match by step and within-step row unless specified. These checks concern the data and do not evaluate the published model.
