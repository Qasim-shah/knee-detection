# In one test group, the closest capacity lies five rows away

For the eight R2.5 trajectories, moving five rows forward gives a smaller typical capacity difference than moving just one. In two later windows the advantage holds in **all eight files**. Five other groups favor the adjacent observation when the same search is applied to the beginning of the record.

## Look for a repeated pattern

Within each file use positions 1–100 as starting points. At each lag from 1 through 20, compare each starting capacity with the value that many rows ahead. Average the 100 absolute differences and multiply by 1,000 for a more readable scale. Take the median of those file means within each filename group. The shortest file has 121 rows, so the same starts and the full set of lags are available everywhere.

| Group | Best lag | Lag 1 | Lag 4 | Lag 5 | Lag 6 | Lag 10 |
|---|---:|---:|---:|---:|---:|---:|
| 2C | 1 | 1.36 | 3.72 | 4.20 | 4.60 | 5.54 |
| 3C | 1 | 1.55 | 4.45 | 5.06 | 5.70 | 8.26 |
| R2.5 | 5 | 17.81 | 17.34 | 4.29 | 18.42 | 6.47 |
| R3 | 1 | 1.04 | 3.34 | 3.91 | 4.39 | 5.78 |
| RW | 1 | 1.09 | 4.13 | 5.08 | 6.00 | 9.27 |
| Sim_satellite | 1 | 1.52 | 4.27 | 4.95 | 5.47 | 7.26 |

All distances are in thousandths of the exported capacity unit. The trough at five is flanked by much larger differences at four and six. Multiples ten, fifteen and twenty in R2.5 give 6.47, 8.27 and 9.76.

## Freeze the lag and move forward

For R2.5, repeat the one-versus-five comparison using starts 151–250 and then 301–400. The respective medians are 13.765 versus 2.835 and 14.535 versus 2.865. Separating rows into five interleaved sequences and pooling their adjacent differences reproduces the five-step result.

Inspect those five paths before fitting a trend to this group. The pattern is observable in the export. A causal explanation needs the raw protocol timing and a review of how the feature files were constructed.

---

### Data provenance

Independent analysis of Fujin Wang’s [XJTU dataset](https://doi.org/10.5281/zenodo.10963339), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), using the authors’ [55 processed CSV files pinned to cc3cc50](https://github.com/wang-fujin/PINN4SOH/tree/cc3cc5053caf38f04e0665f7f88cb109144d035e/data/XJTU%20data). See [Wang and colleagues’ methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC11109204/). The calculations and tables here are new. Treat each file as a separate trajectory and number the data rows from one, excluding the header. The tables have no explicit physical cycle index. Row positions describe the released export.
