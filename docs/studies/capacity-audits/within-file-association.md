# A positive pooled correlation can disagree with every individual history

An analyst selecting a capacity feature sees a positive association with CV charge time. Does a longer time within a single recorded history also tend to accompany higher capacity? In R3 every file gives a negative correlation even though the pooled result is positive.

## Separate level differences from movement

Use rows 1–120 of every file. Pair CV charge time with capacity at the same position. Within each file group calculate three Pearson correlations. Pool all pairs for the first. For the second, replace each file by its two means. For the third, subtract each file’s own means from its two columns and then pool the residual pairs.

Compute each correlation as the sum of centered cross-products divided by the square root of the product of the two centered sums of squares. Count files separately where the correlation calculated entirely inside that file is positive.

| Group | Pooled | Between files | Centered | Positive files | Total files |
|---|---:|---:|---:|---:|---:|
| 2C | -0.47525 | -0.00194 | -0.66097 | 1 | 8 |
| 3C | -0.77759 | -0.92459 | -0.43396 | 0 | 15 |
| R2.5 | -0.48166 | -0.81169 | -0.62502 | 0 | 8 |
| R3 | 0.09744 | 0.64574 | -0.70532 | 0 | 8 |
| RW | -0.57295 | -0.90032 | -0.48453 | 0 | 8 |
| Sim_satellite | 0.05039 | 0.73627 | -0.17645 | 0 | 8 |

R3 moves from +0.097 pooled to −0.705 after centering. The correlation among its eight file means is +0.646. Sim_satellite also has no positive individual files but a positive pooled coefficient. In 3C both the between-file and centered correlations are negative.

Check the decomposition on covariances. With equal row counts, the population covariance of the pooled columns equals the covariance among file means plus the covariance of the file-centered columns. Expanding each reading into its file mean and a residual makes the cross terms vanish. Correlations themselves cannot be added because the denominators differ.

If a model is intended to track changes within one history, evaluate that use directly. The paired readings here are contemporaneous. Their association says nothing about whether future capacity can be predicted from earlier charge times.

---

### Data and scope

Fujin Wang’s [XJTU data](https://doi.org/10.5281/zenodo.10963339) and the authors’ [pinned feature export](https://github.com/wang-fujin/PINN4SOH/tree/cc3cc5053caf38f04e0665f7f88cb109144d035e/data/XJTU%20data). Use the capacity and CV charge time columns of all 55 CSVs, treating each file as a separate history and its prefix as the group. Number data rows from one. Row distances describe the export, which lacks a physical cycle index. Capacity is read in Ah. Original secondary analysis and new tables. Source data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
