# Estimate a threshold time without dropping histories that end early

An analyst wants the row at which half a group has first reached 1.65 Ah or less. Some files end without a hit. Discarding those files changes the set of histories represented in the middle of the distribution.

## Track who is still observed

For each file record the first qualifying row or, in its absence, the last observed row and an exit flag. For the hits-only middle take the lower median of observed hit rows. For a second estimate start with fraction one and all files at risk.

Visit distinct recorded times in order. If n histories remain just before the row and d have a hit there, multiply the fraction by (n − d)/n. Recompute with exact fractions to avoid rounding near one half. Remove both hits and exits at that time after the multiplication. The risk-set middle is the first row with fraction at most one half. Count as early exits those exits with another history still followed beyond that row.

| Group | Files | Hits | Early exits | Hits-only middle | Risk-set middle | Final fraction |
|---|---:|---:|---:|---:|---:|---:|
| 2C | 8 | 8 | 0 | 368 | 368 | 0 |
| 3C | 15 | 11 | 4 | 261 | 262 | 0 |
| R2.5 | 8 | 8 | 0 | 504 | 504 | 0 |
| R3 | 8 | 8 | 0 | 569 | 569 | 0 |
| RW | 8 | 6 | 2 | 159 | 164 | 0 |
| Sim_satellite | 8 | 7 | 0 | 677 | 677 | 0.125 |

In RW the lower median among six observed hits is 159. Keeping all eight histories in the risk calculation moves it to 164. For Sim_satellite one record exits at the end, leaving a final estimated fraction of 0.125 and no change in the reported middle.

A check on the implementation is to count directly how many recorded times are at least the current row. That count must equal the maintained risk set. Where no histories exit before the last hit, the product up to each hit telescopes to the fraction of the original group still without a hit.

The final fraction is an estimate for remaining above the threshold without a prior hit. It can reach zero despite earlier exits. A population interpretation requires assumptions about whether stopping depends on future outcomes. This table describes the available trajectories and makes no such guarantee.

---

### Data and scope

Fujin Wang’s [XJTU data](https://doi.org/10.5281/zenodo.10963339) and the authors’ [pinned feature export](https://github.com/wang-fujin/PINN4SOH/tree/cc3cc5053caf38f04e0665f7f88cb109144d035e/data/XJTU%20data). Use the capacity column of all 55 CSVs, treating each file as a separate history and its prefix as the group. Number data rows from one. Row distances describe the export, which lacks a physical cycle index. Capacity is read in Ah. Original secondary analysis and new tables. Source data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
