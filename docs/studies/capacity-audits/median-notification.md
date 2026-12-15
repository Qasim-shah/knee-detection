# When a five-reading median never reports the crossing

A retrospective plot can put a dot at the first low capacity. A running display can wait for a trailing median to reach the same level. To reconcile the two records, retain both notification times and an explicit field for a notification that never arrived.

## Separate delay from missing reports

Freeze a threshold at 90% of the mean of rows 1–10 for each file. Beginning at row 11 find the first capacity at or below the threshold. Independently, beginning at the same row, find the first trailing five-row median at or below it. Include the current reading. For this second search the first eligible window is rows 7–11.

Verify the second index by counting low readings in each window. With five entries the median qualifies exactly when at least three qualify. Subtract the raw index from the median index only where both exist. All delays below are in rows.

| Group | Files | Raw hits | Median hits | Min lag | Median lag | Max lag |
|---|---:|---:|---:|---:|---:|---:|
| 2C | 8 | 8 | 8 | 2 | 2 | 6 |
| 3C | 15 | 15 | 14 | 2 | 2 | 2 |
| R2.5 | 8 | 8 | 8 | 4 | 8.5 | 9 |
| R3 | 8 | 8 | 8 | 2 | 2 | 2 |
| RW | 8 | 6 | 6 | 2 | 2 | 2 |
| Sim_satellite | 8 | 8 | 8 | 2 | 2 | 2 |

The 3C group is the trap. All 14 observed delays equal two, yet raw detection succeeds on 15 files. Adding two to every raw timestamp would create a notification unsupported by one record. In R2.5 the median delay is 8.5 and the longest is nine, well beyond the two extra readings needed for a sustained step.

As a check on the rule, consider one low value followed by four high values. That low value can leave the window before any confirmation. For a sustained low run after an entirely high history, the third low triggers the report.

The threshold is an illustrative reporting convention. It does not locate a physical knee. The historical readings available at the start of monitoring can also matter, so preserve that starting row when comparing software.

---

### Data and scope

Fujin Wang’s [XJTU data](https://doi.org/10.5281/zenodo.10963339) and the authors’ [pinned feature export](https://github.com/wang-fujin/PINN4SOH/tree/cc3cc5053caf38f04e0665f7f88cb109144d035e/data/XJTU%20data). Use the capacity column of all 55 CSVs, treating each file as a separate history and its prefix as the group. Number data rows from one. Row distances describe the export, which lacks a physical cycle index. Capacity is read in Ah. Original secondary analysis and new tables. Source data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
