# A logarithmic current estimate wins at 20 and 30 °C but misses at 25 °C

When a nominal temperature file is missing, interpolation on a log scale may seem like an obvious choice for a positive current. In this archive it reduces the average absolute error at two of three interior labels. At 25 °C it increases the error more than threefold.

## Hide each interior file

Read the 15, 20, 25, 30 and 40 °C tables. For each current column take the mean of the final 360 readings in µA. These are the last hour of each file. All 100 means are positive. Use the nominal labels as coordinates and match the twenty channels by column number.

Hide one interior label at a time. Use only the immediately adjacent files. For a lower label a, upper label b and target t, calculate the distance fraction w = (t − a)/(b − a). Compare three estimates.

1. Interpolate mean current directly with weight w on the upper value.
2. Interpolate the logarithms with weight w and exponentiate.
3. Repeat the log calculation with each coordinate T replaced by 1/(T + 273.15). Check this estimate independently with the weighted geometric product of the two currents.

| Hidden label | Neighbors | Direct MAE, µA | Log MAE, µA | Log with reciprocal coordinate MAE, µA |
|---|---|---:|---:|---:|
| 20 | 15 and 25 | 3.845 | 0.857 | 0.948 |
| 25 | 20 and 30 | 1.269 | 4.427 | 4.238 |
| 30 | 25 and 40 | 8.685 | 1.426 | 1.843 |

The reciprocal-coordinate estimate beats direct interpolation on 19, 3 and 20 channels respectively. At 25 °C its signed error averages −4.117 µA, so the poor result is predominantly underestimation. One observed mean there also lies outside its neighbors’ range.

Keep errors by omitted label alongside any pooled score. The files run for different durations, and the final hour may include drift. This test predicts a recorded summary using nominal conditions. It supplies no evidence that any particular kinetic law holds or that a channel number tracks a particular specimen across files.

---

### Data and interpretation

Original secondary analysis of Nawfal Al-Zubaidi R-Smith and Ferry Kienberger’s [self-discharge archive](https://doi.org/10.5281/zenodo.7868367), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [associated study](https://doi.org/10.1016/j.egyr.2023.10.031) for experimental context. Read only the numerical CSV tables in Zenodo.zip. The file labels identify nominal conditions and the channel numbers identify columns. No physical cell identity, thermal calibration or replication of the authors’ fitted parameters is assumed.
