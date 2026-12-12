# Interpolating resistance through its reciprocal

A missing temperature row in a cell model can be filled by averaging the resistances above and below it. In this pulse-test table, that rule overestimates **all 30** held-out values. Averaging the reciprocals before converting back reduces the mean absolute error from **10.606 to 3.907 µΩ**.

## Make the grid predict itself

Read the R0 column in LIC_hppc_analysis.csv from capacity_hppc_entropy.zip. Convert ohms to microohms by multiplying by one million. The table crosses five temperatures with ten charge levels from 5% to 95%.

Hold out one entire interior temperature at a time. At each charge level, call the resistances at the two adjacent temperatures a and b. They are equally spaced around the hidden temperature. Compare three rules without estimating any free parameters.

- Arithmetic midpoint of resistance, (a + b) / 2.
- Midpoint of reciprocal resistance converted back, 2ab / (a + b).
- Geometric midpoint, the square root of ab.

For example, the 45% charge row has 493.194 µΩ at 20 °C and 375.582 µΩ at 30 °C. The arithmetic answer is 434.388 µΩ. The reciprocal answer is 426.427 µΩ. The held-out 25 °C value is 428.743 µΩ.

## Errors on held-out rows

Each entry is a mean absolute difference in µΩ across ten charge levels.

| Hidden °C | Arithmetic | Reciprocal | Geometric |
|---|---:|---:|---:|
| 20 | 14.413 | 2.891 | 8.618 |
| 25 | 6.012 | 1.169 | 2.426 |
| 30 | 11.394 | 7.660 | 9.522 |
| All | 10.606 | 3.907 | 6.855 |

The reciprocal rule wins 28 individual comparisons and the geometric rule wins two. Even the best average rule shows structure in its residuals. At 30 °C it overestimates every entry. At 25 °C its signed mean error is −1.130 µΩ.

For this grid, use reciprocal interpolation as a benchmark and inspect the residuals by temperature. These are comparisons to fitted table entries. Adjacent folds reuse measurements, and no fold tests extrapolation beyond the observed temperatures.

---

### Source and scope

Robert Gray and Christopher Vagg, University of Bath, [280 Ah prismatic LFP cell, characterisation and aging data](https://doi.org/10.5281/zenodo.20813753), Zenodo v2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This secondary analysis uses the TEMPEST LIC cell record. The calculations and tables here are new. The source contains a single cell, so repeat observations cannot establish between-cell variability.
