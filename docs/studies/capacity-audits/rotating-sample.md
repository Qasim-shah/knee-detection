# How to retain 24 readings without always sampling the same phase

A summary export keeps one reading per five-row block. The aim is to preserve the mean capacity of the first 120 rows with a budget of 24 values. The choice of position matters even if every block receives exactly the same weight.

## Exhaust all five starting positions

Number blocks j from 0 through 23. For each starting offset i from 0 through 4, take row 5j + 1 + i. For a second schedule replace i by the remainder of i + j on division by five. Thus starting at zero gives rows 1, 7, 13, 19, 25, 26 and so on.

Calculate each schedule’s mean and compare it with the full 120-row mean. Keep the largest absolute error over the five starts for each file. Report group medians and the maximum rotating error in mAh. Improved means strictly smaller worst error.

| Group | Files | Fixed median | Rotating median | Files improved | Rotating maximum |
|---|---:|---:|---:|---:|---:|
| 2C | 8 | 0.91667 | 0.46667 | 7 | 1.425 |
| 3C | 15 | 0.9 | 0.75 | 7 | 1.78333 |
| R2.5 | 8 | 21.6 | 1.4125 | 8 | 4.4 |
| R3 | 8 | 1.26122 | 0.62023 | 8 | 0.87859 |
| RW | 8 | 0.68788 | 0.52262 | 4 | 1.43696 |
| Sim_satellite | 8 | 0.73326 | 1.29137 | 2 | 1.93936 |

In R2.5 the median worst error falls from 21.6 to 1.4125 mAh. Every file improves. In Sim_satellite the median instead rises from 0.73326 to 1.29137 mAh. Rotating the chosen offset can introduce another pattern of its own.

There is an exact checksum. Across five starts either rule uses every row once. Averaging the five sample means must recover the full mean. A failure points to indexing, truncation or unequal weighting. A pass alone cannot guarantee that the single start used in production was representative.

Use the five-start envelope to qualify a proposed export with complete historical data. These errors concern the mean alone. They give no bound for the largest drop or the position of a bend.

---

### Data and scope

Fujin Wang’s [XJTU data](https://doi.org/10.5281/zenodo.10963339) and the authors’ [pinned feature export](https://github.com/wang-fujin/PINN4SOH/tree/cc3cc5053caf38f04e0665f7f88cb109144d035e/data/XJTU%20data). Use the capacity column of all 55 CSVs, treating each file as a separate history and its prefix as the group. Number data rows from one. Row distances describe the export, which lacks a physical cycle index. Capacity is read in Ah. Original secondary analysis and new tables. Source data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
