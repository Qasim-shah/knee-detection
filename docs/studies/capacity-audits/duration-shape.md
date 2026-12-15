# Can a resistance table rise steadily while its increments speed up?

An auditor checking a duration table might require resistance to rise and successive slopes to decrease. The first condition holds throughout the complete sequences here. The second fails in 50. A shape-constrained interpolator needs to distinguish the two requirements.

## Compare equal coordinates at unequal delays

Open HPPC_Cell.mat. Within each pack, B1 or B2 and the named family, align the six Rdc fields by matrix row and column. Use suffixes 0_05, 0_1, 2, 5, 10 and 18 in that order. Exclude a sequence if any value is missing.

Count sequences with a strictly negative adjacent difference. Separately, divide the five differences by 0.05, 1.9, 3, 5 and 8 respectively, the spacing of the duration labels. Count a speedup if a later slope strictly exceeds the preceding slope. The last four columns locate these inequalities by the shared duration between the compared intervals.

| Family | Complete | Any fall | Any speedup | At 0.1 | At 2 | At 5 | At 10 |
|---|---:|---:|---:|---:|---:|---:|---:|
| r_c_02 | 1802 | 0 | 6 | 0 | 0 | 3 | 3 |
| r_c_1 | 1797 | 0 | 3 | 0 | 0 | 0 | 3 |
| r_c_3 | 1547 | 0 | 3 | 0 | 0 | 0 | 3 |
| r_d_02 | 1802 | 0 | 9 | 0 | 0 | 5 | 4 |
| r_d_1 | 1797 | 0 | 6 | 0 | 0 | 0 | 6 |
| r_d_3 | 1751 | 0 | 23 | 0 | 0 | 0 | 23 |

Across 10,496 complete sequences, 50 exhibit a slope increase. In family r_d_3, all 23 affected sequences have an increase at the 10 label. Counting by position and then summing gives the same total here as counting affected sequences, indicating one flagged position per affected sequence.

For a manual check at 10, multiply the final difference by five and the preceding difference by eight. The former must be larger for a speedup. Comparing raw differences alone would favor the longer interval.

Use these results to label which constraint an interpolation routine would have to relax to hit the original points. Strict inequalities include small numerical differences. No measurement-error threshold was imposed, so flags require review before being interpreted as material changes.

---

### Data and scope

Max Naylor Marlow and Billy Wu’s [parallel pack study data](https://doi.org/10.5281/zenodo.10207731). Select the six packs in Cycling_Characterisation.zip → Data. Keep pack numbers separate and use only finite paired entries at the stated indices. The results are descriptive. No temperature assignment or operational recommendation follows from the pack number. Original secondary analysis and new tables. Source data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
