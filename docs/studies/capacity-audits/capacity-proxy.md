# Can ordinary cycle readings replace slow reference tests in a retention plot?

A capacity trend built from routine cycles is much denser than the separate reference series. To check whether it can fill in for that series, give both curves the same starting percentage and compare only dates with adequate local support.

## Require eight nearby readings

From Cycle_Capacity.mat take the mean of the two cyc_cap columns following the cycle index. For each checkpoint t at multiples of 125 take the median of the available means at indices t − 9 through t. Require at least eight distinct readings in each pack. The local columns below use the scale of the source capacity table. Checkpoint 2,000 fails, with only two observations in pack 2 and six in pack 4. Keep 125 through 1,875.

Compare with the magnitude of column two in closs01C from Pack_Capacity_Loss_Data.mat. Its repeated third column agrees and contributes no extra observations. Normalize each series to 100 at 125 using its own baseline.

| Pack | Local 125 | Local 1875 | Local % | Reference % | Lower visits | Max gap |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 7.68272 | 5.51038 | 71.72439 | 95.25073 | 14 | 23.52635 |
| 2 | 8.67943 | 7.50133 | 86.42652 | 90.53237 | 14 | 4.41507 |
| 3 | 8.15871 | 6.46328 | 79.21939 | 93.18853 | 14 | 13.96913 |
| 4 | 8.44218 | 7.2164 | 85.48031 | 94.48189 | 14 | 9.00157 |
| 5 | 8.09131 | 6.4677 | 79.9339 | 94.00183 | 14 | 14.06793 |
| 6 | 8.31003 | 6.89578 | 82.98137 | 94.72043 | 14 | 11.73906 |

The two percentage columns show retention at 1,875. Lower visits counts how often the local curve is below the reference at the 14 checkpoints after baseline. The maximum gap is the largest absolute difference in percentage points.

The local result is lower in all 84 comparisons. In pack 1 the endpoint values are 71.72% and 95.25%. Even pack 2, with the smallest maximum gap, exceeds four points. Recheck the calculation by confirming zero baseline discrepancy and 15 aligned checkpoints per pack before counting the signs.

The two summaries come from different measurement contexts. Normalization removes an initial scale difference but cannot guarantee identical subsequent behavior. Plot these as separate series with their observation counts and retain the unsupported final window as missing.

---

### Data and scope

Max Naylor Marlow and Billy Wu’s [parallel pack study data](https://doi.org/10.5281/zenodo.10207731). Select the six packs in Cycling_Characterisation.zip → Data. Keep pack numbers separate and use only finite paired entries at the stated indices. The results are descriptive. No temperature assignment or operational recommendation follows from the pack number. Original secondary analysis and new tables. Source data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
