# What happens when every positive case belongs to the withheld group?

Consider a binary benchmark asking whether the mean capacity of rows 111–120 is strictly below 1.8 Ah. A forecaster that only knows the overall training frequency can return an exact zero on the one group that actually contains events. The problem is easy to miss in a single pooled accuracy figure.

## Build one probability per withheld group

Set each file’s outcome to one for the event and zero otherwise. Remove an entire file group, estimate probability p as the fraction of events in the remaining files and assign that probability to every withheld file. Call the withheld fraction q. Average the squared differences between p and the individual outcomes.

Split the mean score into squared rate error (p − q)² and the within-group term q(1 − q). Expanding each squared difference around q gives this identity because the deviations from q sum to zero.

| Withheld | Tests | Events | Forecast | Observed | Mean score | Rate error | Within-group term |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2C | 8 | 0 | 0.08511 | 0 | 0.00724 | 0.00724 | 0 |
| 3C | 15 | 4 | 0 | 0.26667 | 0.26667 | 0.07111 | 0.19556 |
| R2.5 | 8 | 0 | 0.08511 | 0 | 0.00724 | 0.00724 | 0 |
| R3 | 8 | 0 | 0.08511 | 0 | 0.00724 | 0.00724 | 0 |
| RW | 8 | 0 | 0.08511 | 0 | 0.00724 | 0.00724 | 0 |
| Sim_satellite | 8 | 0 | 0.08511 | 0 | 0.00724 | 0.00724 | 0 |

All four events belong to 3C. With that group withheld, the training estimate is zero from 40 files. Each of the four events contributes exactly one unit of squared error and the other eleven contribute zero. The mean is 4/15. Most of it lies in the within-group term, the part a single common probability cannot distinguish even if given the true rate.

In every other fold the training frequency is 4/47, while all eight test outcomes are zero. Thresholding the forecasts at one half would yield 51 correct answers from 55 and miss all four events.

Report the event count on both sides of every group split. An exact zero in a small training set provides weak grounds for ruling out an event elsewhere. The chosen cutoff illustrates a classification task and carries no operational meaning.

---

### Data and scope

Fujin Wang’s [XJTU data](https://doi.org/10.5281/zenodo.10963339) and the authors’ [pinned feature export](https://github.com/wang-fujin/PINN4SOH/tree/cc3cc5053caf38f04e0665f7f88cb109144d035e/data/XJTU%20data). Use the capacity column of all 55 CSVs, treating each file as a separate history and its prefix as the group. Number data rows from one. Row distances describe the export, which lacks a physical cycle index. Capacity is read in Ah. Original secondary analysis and new tables. Source data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
