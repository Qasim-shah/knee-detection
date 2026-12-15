# When the average capacity deficit has the opposite sign from the final loss

A report may summarize 120 days with the final capacity loss and assume the deficit accumulated steadily from zero. For LMO this shortcut even changes the sign of the estimated average deficit over time. The distinction matters when comparing histories that recover or cross their initial values.

## Weight the intervals by days

For each cell reaching day 120, set deficit to 100 minus discharge retention at each visit. Keep signed values. A negative deficit means capacity above the measured baseline.

For every adjacent pair, multiply the mean of the two deficits by the number of days between them. Sum the resulting percentage-point days and divide by 120. Compare that time mean with half the final deficit, the result for one straight segment connecting the two endpoints. The first two estimates are averages across cells. Differences are time mean minus endpoint estimate in percentage points.

| Chemistry | Cells | Time mean | Endpoint estimate | Larger time mean | Min difference | Max difference |
|---|---:|---:|---:|---:|---:|---:|
| LCO | 15 | 4.25069 | 4.43597 | 6 | -1.27747 | 0.38208 |
| LFP | 15 | 2.30226 | 3.82013 | 1 | -2.8785 | 0.0885 |
| LMO | 15 | -0.60842 | 0.39597 | 0 | -2.29291 | -0.16305 |
| LTO | 7 | 7.57109 | 7.55443 | 1 | -0.93733 | 2.19645 |
| NCA | 13 | 4.67917 | 3.53762 | 13 | 0.33427 | 3.06878 |
| NMC | 10 | 1.18462 | 0.99806 | 7 | -0.07775 | 0.50351 |

LMO averages −0.61 points under the recorded segments and +0.40 with the endpoint shortcut. The segment result is lower for all 15 cells. In NCA all 13 differences point the other way. The close LTO group means also hide an individual difference exceeding two points.

An independent calculation is to read the straight-line interpolant at half past each integer day, from 0.5 through 119.5. Its arithmetic mean must agree. Each one-day interval is linear because the recorded visit dates are integers.

The integral describes the interpolation assumption. An unrecorded excursion could change it. Do not read these percentage-point days as delivered energy, which would require a load history and appropriate electrical measurements.

---

### Data and scope

Christian Geisbauer, Hans-Georg Schweiger and Yash Kotak’s [calendar ageing tables, v3](https://doi.org/10.5281/zenodo.6685365). Use the six CSV files, keeping chemistry, state-of-charge label, temperature label and cell number together as the key. Days Passed is the time axis. Unless specified, use the 60 °C group and report discharge retention as 100 times Discharge Capacity divided by its own day-zero value. Original secondary analysis and new tables. Source data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
