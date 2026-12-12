# A midpoint estimate works on one battery sheet and misses by 812 cycles on the other

The three rate labels in the workbook are 0.5, 1 and 2 C. On a logarithmic scale 1 C sits halfway between the others. On the original scale it sits one third of the way across. The choice matters when estimating how many cycles a scenario takes to reach a given level.

## Hide the middle rate

For each battery sheet, depth and environment, use the first recorded transition to 85 or lower in the continuous portion of each series. Locate the transition by a straight line between its bracketing observations. Repeat for level 90 as a sensitivity check. Both levels are reached in all 24 series.

Let a and c be the interpolated cycle coordinates at 0.5 and 2 C. Hide the 1 C coordinate and compare four estimates.

* Rate-linear interpolation gives (a + 2c)/3.
* Linear time against log rate gives the arithmetic midpoint (a + c)/2.
* Linear log time against log rate gives the geometric mean √(ac).
* Linear reciprocal time against log rate gives the harmonic mean 2ac/(a + c).

## Compare absolute errors in cycles

Average over the four depth and environment combinations on each sheet. The geometric estimate also agrees with exponentiating the mean of the endpoint log times.

| Sheet and level | Rate-linear | Arithmetic | Geometric | Harmonic |
|---|---:|---:|---:|---:|
| BAT-1 at 90 | 113.4 | 402.5 | 96.7 | 268.7 |
| BAT-1 at 85 | 205.5 | 811.7 | 313.3 | 245.5 |
| BAT-2 at 90 | 142.7 | 47.3 | 100.2 | 198.9 |
| BAT-2 at 85 | 222.2 | 33.8 | 145.1 | 295.9 |

At level 85 the arithmetic midpoint overshoots all four BAT-1 values. Its largest miss is 1,273 cycles for the indoor 50% depth case. On BAT-2 the same method misses by at most 65 cycles.

A convenient coordinate transform needs checking against the particular curves it will fill. The small errors on BAT-2 are relative to linearly interpolated targets on a 100-cycle grid. They do not establish accuracy finer than the original checkpoints.

---

### Data and scope

Original secondary analysis of Ali Eltamaly, [degradation results under different operating conditions](https://doi.org/10.5281/zenodo.20349271), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use both Riyadh sheets in data repository.xlsx. The worksheet’s Cycles column supplies the horizontal coordinate. The reported series begin at 100. Treat them as published scenario curves. The record does not establish independent physical replicates or provide enough detail to validate how the values were generated.
