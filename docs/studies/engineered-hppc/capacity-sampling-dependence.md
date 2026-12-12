# An effective capacity feature can grow by 405,803 while its input barely moves

Between zero-based rows 38,000 and 49,000 of MCU6 the target current remains zero. Qpos increases by just 0.01880 on its printed scale. Effective_Capacity increases from 845,252.52 to 1,251,055.99. A sample-count test explains the difference in scale.

## Difference the reported feature

Let E be Effective_Capacity. Compare each first difference of E with Qpos at the arriving row. In both reports the largest absolute residual is below 0.000014. Using the preceding row instead raises the worst discrepancy above 0.0043. The field behaves numerically like a running sum of Qpos levels.

Within the selected interval sum Qpos on rows 38,001 through 49,000 inclusive. Compare it with the endpoint difference of E.

| Report | Change in Qpos | Change in E | Change in E minus sum of levels |
|---|---:|---:|---:|
| MCU6 | 0.01880 | 405,803.46 | +0.00172 |
| MCU4 | 0.01666 | 404,883.39 | −0.00172 |

## Change the sampling while keeping the endpoints

Use every second Qpos reading beginning at 38,001 for the sum, leaving the original endpoint comparison unchanged. The selected sum is within 0.00001 percentage point of half the complete sum in both records. The same result holds over rows 83,001 through 100,000.

The column named Cumulative_Cycles also tracks sampling. It equals the zero-based row number plus ten at every observation. Treating either feature as a count of independent physical cycles would entangle file length with the quantity being compared.

These are checks on the exported features. A zero target does not guarantee zero measured current. The calculation recovers a strong numerical relationship without establishing the unit of Qpos or an independent estimate of usable capacity.

---

### Source and scope

Original analysis of Sahar Qaadan, Alexander Popp, Utz Spaeth, Myrel Tiemann and Benedikt Schmuelling’s [engineered HPPC data](https://doi.org/10.5281/zenodo.13730404) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Select Batch33, the Samsung INR21700-50E CSVs labeled MCU6 at 09.50.59 and MCU4 at 09.50.57 on 22 March 2024. Preserve file order. The tests describe these two processed files only, using the original numeric scales.
