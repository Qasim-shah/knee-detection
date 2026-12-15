# Does averaging five readings reduce the movement between updates?

Suppose an analyst wants adjacent dashboard updates to vary as little as possible. Averaging more observations might suppress independent noise. It also moves consecutive updates farther apart on a changing curve. This diagnostic measures the combined result in the recorded units.

## Compare successive block averages

Use rows 1–120. For each width in 1, 2, 3, 4, 5, 6, 10 and 20, divide that prefix into complete nonoverlapping blocks. Average each block, square each successive difference between means, average those squares and take the square root after dividing by two. Convert Ah to mAh. At width one this reduces to the square root of the sum of 119 squared increments divided by 238, with the same unit conversion.

Take the median across files at each width. Best means the smallest median among the eight choices. The last column divides the width-five median by the width-one median divided by √5.

| Group | One | Five | Twenty | Best width | Ratio to noise benchmark |
|---|---:|---:|---:|---:|---:|
| 2C | 1.33312 | 3.43273 | 8.05639 | 1 | 5.75777 |
| 3C | 1.52569 | 5.22361 | 11.25448 | 1 | 7.65578 |
| R2.5 | 14.64235 | 3.88644 | 10.25175 | 5 | 0.59351 |
| R3 | 1.22601 | 4.10326 | 9.16614 | 1 | 7.48375 |
| RW | 1.38739 | 5.02598 | 12.93291 | 1 | 8.10043 |
| Sim_satellite | 2.56353 | 4.03143 | 11.29375 | 1 | 3.51647 |

The benchmark comes from a constant signal plus independent errors of equal variance. A five-point average then has one fifth the variance, and subtracting two independent averages doubles it. The last column uses this scaling as a reference for the observed summaries.

Only R2.5 has a five-row movement below its benchmark. It falls from 14.64 to 3.89 mAh before rising to 10.25 at width twenty. In RW even the five-row result is about eight times the benchmark.

Do not substitute this statistic for sensor precision. Trends, repeated operating patterns and measurement error can all move adjacent averages. If selecting an update cadence, record the width alongside this movement score and check the cost of added latency separately.

---

### Data and scope

Fujin Wang’s [XJTU data](https://doi.org/10.5281/zenodo.10963339) and the authors’ [pinned feature export](https://github.com/wang-fujin/PINN4SOH/tree/cc3cc5053caf38f04e0665f7f88cb109144d035e/data/XJTU%20data). Use the capacity column of all 55 CSVs, treating each file as a separate history and its prefix as the group. Number data rows from one. Row distances describe the export, which lacks a physical cycle index. Capacity is read in Ah. Original secondary analysis and new tables. Source data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
