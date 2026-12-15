# Two imbalance columns agree in direction but send different records to review

Two summaries can agree on the direction of branch imbalance in every comparison where both are nonzero and still disagree about which records cross a review threshold. The distinction is particularly large in pack 2, where 1,246 readings qualify under just one of the two definitions.

## Match the two summaries

Read X from column two of Ah_Diff_Mean.mat. From Ah_Median.mat take Y as column two minus column three. Join within a pack on the first column, the cycle index. Require a unique match for each X. Keep the original numerical scale of the Ah tables.

Count opposite signs using X times Y below zero. Summarize X − Y by its median and largest absolute value. Larger X counts cases with strictly greater absolute X than absolute Y. As a stress test flag absolute magnitudes greater than 0.2. Y only counts flags under Y where X does not qualify.

| Pack | Pairs | Opposite | Median gap | Larger X | Max distance | Y only |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 1976 | 0 | -0.0245 | 1 | 0.06723 | 162 |
| 2 | 1957 | 0 | -0.08819 | 0 | 0.12207 | 1246 |
| 3 | 1929 | 0 | 0.15477 | 0 | 0.19122 | 0 |
| 4 | 1910 | 0 | -0.06225 | 0 | 0.11315 | 682 |
| 5 | 1951 | 0 | -0.25318 | 0 | 0.29783 | 0 |
| 6 | 1939 | 0 | -0.163 | 0 | 0.19372 | 0 |

There are no opposite signs among 11,662 matched pairs. In five packs Y is always at least as large in magnitude. Pack 1 has a single exception. Pack 5 has the largest maximum distance, about 0.298, yet no Y-only flags. Distance from the threshold matters as well as distance between definitions.

For a join check, compute the mean signed gap two ways. Subtract the matched Y mean from the matched X mean and compare with the average of row differences. Using all median rows in the former calculation can silently change the denominator.

Preserve the summary field names and the subtraction order when exporting flags. The comparison does not reconstruct the underlying sample distributions. The 0.2 threshold is an illustrative audit filter, with no engineering decision attached.

---

### Data and scope

Max Naylor Marlow and Billy Wu’s [parallel pack study data](https://doi.org/10.5281/zenodo.10207731). Select the six packs in Cycling_Characterisation.zip → Data. Keep pack numbers separate and use only finite paired entries at the stated indices. The results are descriptive. No temperature assignment or operational recommendation follows from the pack number. Original secondary analysis and new tables. Source data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
