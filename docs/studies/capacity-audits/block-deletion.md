# How sensitive is a forecast error bar to deleting a run of ten rows?

One hundred forecast errors measured along the same history can appear to provide a precise average. A simple check is to recompute that average after removing consecutive groups of errors. Here the estimated scale increases in every one of the 55 files when deletions operate on ten origins at once.

## Hold the score fixed and vary the resampling unit

At each row i from 1 through 100, predict capacity twenty positions later with the current capacity. Use absolute error in mAh. For a row-based scale divide the sample standard deviation of the 100 errors by ten. Then partition origins into ten disjoint blocks of ten, starting at row one. Divide the sample standard deviation of the ten block means by √10.

Both use the same grand mean error. The table gives medians of the two scales within groups. Compute the ratio separately within each file before taking its median.

| Group | Files | Row scale | Block scale | Median ratio | Larger block scale |
|---|---:|---:|---:|---:|---:|
| 2C | 8 | 0.93001 | 2.86156 | 3.11563 | 8 |
| 3C | 15 | 1.22944 | 3.40041 | 3.06065 | 15 |
| R2.5 | 8 | 1.31029 | 4.01072 | 3.00966 | 8 |
| R3 | 8 | 1.21718 | 3.83211 | 3.16436 | 8 |
| RW | 8 | 1.07976 | 3.37222 | 3.11081 | 8 |
| Sim_satellite | 8 | 1.43207 | 4.49219 | 3.17316 | 8 |

To reproduce the second scale by deletion, omit each entire block in turn and record the mean of the other 90 errors. Square the deviations of those ten estimates from their own average, sum, multiply by 9/10 and take the square root. This gives the block scale because a deleted mean departs from the grand mean by minus one ninth of the omitted block’s departure.

The median ratio exceeds three in all six groups. For RW, the two median scales are 1.08 and 3.37 mAh. A report quoting only the first would conceal substantial sensitivity to which run was observed.

Neither scale guarantees interval coverage. The blocks may themselves share information or span different trends. The exercise is a diagnostic for dependence and drift within a history. It does not estimate uncertainty across new cells.

---

### Data and scope

Fujin Wang’s [XJTU data](https://doi.org/10.5281/zenodo.10963339) and the authors’ [pinned feature export](https://github.com/wang-fujin/PINN4SOH/tree/cc3cc5053caf38f04e0665f7f88cb109144d035e/data/XJTU%20data). Use the capacity column of all 55 CSVs, treating each file as a separate history and its prefix as the group. Number data rows from one. Row distances describe the export, which lacks a physical cycle index. Capacity is read in Ah. Original secondary analysis and new tables. Source data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
