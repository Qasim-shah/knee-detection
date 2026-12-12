# A capacity mean rises twice while every continuing cell declines

Four NCM files end at cycles 43, 190, 193 and 203. A chart averaging all available discharge capacities at each cycle has three changes of membership. Two produce visible upward steps. None of the continuing cells increases across either step.

## Rebuild the comparison on a fixed membership

Take the maximum Q discharge/mA.h per cycle number and file. At each last cycle n before a membership change compute three means.

- A uses every file observed at n.
- B uses only the files at n that also reach n + 1.
- C uses those same continuing files at n + 1.

The plotted change C − A equals the change within continuing files C − B plus the membership effect B − A. Verify C − B separately by averaging the individual paired differences.

| Boundary | Files before → after | Within, mAh | Membership, mAh | Plotted change, mAh |
|---|---:|---:|---:|---:|
| 43 → 44 | 4 → 3 | −1.553 | +7.157 | +5.603 |
| 190 → 191 | 3 → 2 | −1.412 | +11.155 | +9.743 |
| 193 → 194 | 2 → 1 | −1.295 | −12.767 | −14.062 |

## Check the individual changes

The three continuing files at cycle 43 lose 1.784, 1.223 and 1.652 mAh in file order 1, 10 and 2. Their mean loss is outweighed by the departure of file 14 with 3,096.37 mAh. The final boundary shows the opposite problem. Losing a higher reading exaggerates the remaining cell’s decline by almost 13 mAh.

Show the active file count with a pooled curve and flag each membership change. A complete panel of all four files supports comparison only through cycle 43. File endings establish the available observation window and do not indicate why a cell stopped being recorded.

---

### Source and method boundary

Independent analysis of Jiangong Zhu and colleagues’ [voltage-relaxation data](https://doi.org/10.5281/zenodo.6405084), version 2 ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). See the [associated study](https://www.nature.com/articles/s41467-022-29837-w). Use Dataset_2_NCM_battery, CY25-05_1 files #1, #2, #10 and #14. The four files were selected for contrasting lengths and low download cost. Cycles within each file are repeated observations. The results do not evaluate the authors’ model.
