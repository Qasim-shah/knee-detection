# Will a correction learned from peer histories improve a capacity forecast?

A simple benchmark predicts the average capacity at rows 111–120 using the average of rows 1–10. Suppose historical peers from the same file group are available. Subtracting their average forecast error may remove a common bias, but in two groups it increases root mean square error.

## Keep the target file out of the correction

For each file take the early mean minus the late mean and convert to mAh. A negative error is an underprediction. Within each group compute the mean and population standard deviation of these errors. For each target subtract the mean error of all other group members from its own error. Report the square root of the mean squared errors in each version and count strict improvements in absolute error.

| Group | Files | Mean error | Spread | Original RMS | Corrected RMS | Improved |
|---|---:|---:|---:|---:|---:|---:|
| 2C | 8 | -28.35 | 14.36872 | 31.78337 | 16.42139 | 7 |
| 3C | 15 | 18.2 | 53.62925 | 56.63335 | 57.45991 | 5 |
| R2.5 | 8 | -37.3625 | 17.47584 | 41.24756 | 19.97238 | 6 |
| R3 | 8 | -37.21437 | 8.48298 | 38.16897 | 9.69483 | 8 |
| RW | 8 | 19.31551 | 59.52486 | 62.58033 | 68.02841 | 6 |
| Sim_satellite | 8 | -58.36368 | 5.16835 | 58.59207 | 5.90669 | 8 |

There is an exact cross-check. For n files with overall mean error m, the corrected error of a file with error e is n(e − m)/(n − 1). Its group RMS therefore equals the population spread times n/(n − 1). The original RMS squared equals the spread squared plus m².

Sim_satellite has a large common bias and little scatter. Its error falls from 58.59 to 5.91 mAh and every file improves. In RW six of eight absolute errors improve, yet RMS rises from 62.58 to 68.03 mAh. The average gain in squared error depends on whether bias removal pays for the inflation of the spread.

Require completed reference histories before attempting this correction. The evaluation withholds the target file but does not establish calendar order among peers. It cannot show that peer outcomes were available when an actual forecast would have been issued.

---

### Data and scope

Fujin Wang’s [XJTU data](https://doi.org/10.5281/zenodo.10963339) and the authors’ [pinned feature export](https://github.com/wang-fujin/PINN4SOH/tree/cc3cc5053caf38f04e0665f7f88cb109144d035e/data/XJTU%20data). Use the capacity column of all 55 CSVs, treating each file as a separate history and its prefix as the group. Number data rows from one. Row distances describe the export, which lacks a physical cycle index. Capacity is read in Ah. Original secondary analysis and new tables. Source data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
