# Two independent ways to recover capacity give different axes of a pulse matrix

A pulse matrix has a current axis and a sequence of charge positions. In these records the largest scheduled current tracks the nameplate capacity, while the discharges between groups track an earlier measurement. Using a single capacity for both redefines at least one coordinate. At the upper current level the measured-capacity scale spans 2.825 to 3.246 per hour across six files.

## Reconstruct each axis separately

Use the enhanced pulse files at the indicated temperatures. For the two identical cold pairs retain the lower-numbered filenames only. Treat each contiguous Step Index as one run. In each complete block from steps 14 through 73, take the magnitude of median current in step 69. Take the median over blocks, then divide by three to infer the capacity behind the nominal 3C level.

For an independent estimate, add the ten final discharge-capacity readings at step 75. Each is a separate interval. Compare the total with the discharge capacity at the end of step 5. Divide the median step 69 magnitude by that earlier capacity to obtain the last column.

| File label | From current, Ah | Sum at 75, Ah | Earlier discharge, Ah | Rate on earlier discharge, h⁻¹ |
|---|---:|---:|---:|---:|
| −5, bat1 | 3.1999 | 2.9578 | 2.9578 | 3.246 |
| −5, bat3 | 10.0003 | 9.5001 | 9.5001 | 3.158 |
| 25, bat1 | 3.1997 | 3.2328 | 3.2328 | 2.969 |
| 25, bat2 | 3.1997 | 3.2507 | 3.2507 | 2.953 |
| 25, bat3 | 10.0003 | 10.6202 | 10.6202 | 2.825 |
| 25, bat4 | 9.9997 | 10.5383 | 10.5383 | 2.847 |

As a counter check, summing median absolute step currents times step duration divided by 3600 reproduces the interval totals within 0.07 mAh. The agreement describes the schedule in this archive. It does not establish the true state of charge at a pulse. Retain measured amperes, nominal capacity and the file-specific reference separately so later comparisons can choose their scale explicitly.

---

### Source and scope

Independent analysis of Shuquan Wang, Feng Gao, Hao Tian, Yusen Zhang and Wenjia Pan’s [sodium-ion pulse data](https://doi.org/10.5281/zenodo.13836819) (2024, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)), associated with their [state-of-charge study](https://doi.org/10.1016/j.est.2024.112571). File labels identify the source exports. These checks concern the data and do not evaluate the published model.
