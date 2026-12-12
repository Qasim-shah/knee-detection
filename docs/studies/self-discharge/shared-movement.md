# Twenty channels move together even after minute averaging

The average of twenty current channels in the 25 °C file moves by 0.109 µA RMS between paired minute blocks. A calculation that drops all cross-channel products predicts 0.031 µA. The difference depends heavily on keeping the channels aligned in time.

## Isolate the cross terms

Take the last six hours in each of the five nominal-temperature CSVs. Convert every current column to µA. Average each six successive 10-second readings into one minute. Pair minutes 1 and 2, then 3 and 4, continuing for 180 disjoint pairs. Subtract the first mean from the second within each pair and channel.

Average the twenty changes within each pair, then take the RMS across pairs. For a comparison, sum the twenty individual mean squared changes, divide by 400 and take the square root. This second calculation sets all cross products to zero. Adding twice the sum of the 190 mean pairwise products divided by 400 restores the observed mean square.

| File °C | Observed RMS, µA | Cross terms omitted, µA | Ratio | Ratio after shifts |
|---:|---:|---:|---:|---:|
| 15 | 0.0885 | 0.0250 | 3.54 | 0.94 |
| 20 | 0.0835 | 0.0279 | 2.99 | 0.84 |
| 25 | 0.1093 | 0.0310 | 3.52 | 0.87 |
| 30 | 0.0870 | 0.0236 | 3.68 | 1.23 |
| 40 | 0.0955 | 0.0253 | 3.77 | 1.07 |

## Keep each channel’s energy fixed

In column order, rotate each sequence of 180 differences to the left by its zero-based column position among the currents. Each individual sum of squares stays fixed. Recomputing the pooled RMS gives the last column. At the original ten-second resolution the unshifted ratios also exceed two in every file.

When quantifying fluctuations in the channel mean, keep synchronized time blocks together. The shift is a diagnostic perturbation, not a randomization test. Cross products can reflect shared trends, instrumentation or real common responses. This calculation cannot separate those sources or supply an uncertainty interval for a cell population.

---

### Data and interpretation

Original secondary analysis of Nawfal Al-Zubaidi R-Smith and Ferry Kienberger’s [self-discharge archive](https://doi.org/10.5281/zenodo.7868367), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [associated study](https://doi.org/10.1016/j.egyr.2023.10.031) for experimental context. Read only the numerical CSV tables in Zenodo.zip. The file labels identify nominal conditions and the channel numbers identify columns. No physical cell identity, thermal calibration or replication of the authors’ fitted parameters is assumed.
