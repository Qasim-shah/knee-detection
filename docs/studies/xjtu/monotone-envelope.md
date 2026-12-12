# How far must the data move to make capacity nonincreasing?

A monotone fit can require large changes near the beginning of a trajectory. Across eight R2.5 files, the median smallest possible worst adjustment is **57.75 thousandths of the capacity unit**. Removing the first 50 observations as a sensitivity check reduces that median to 22.25.

## An exact bound with a constructive check

Allow every observed capacity to move up or down by at most a common tolerance. Require each fitted value to be no larger than its predecessor. Consider any earlier reading and any higher later reading. Even after raising the earlier point and lowering the later one, the gap cannot close unless the tolerance reaches half their difference.

Find the largest such rise in a single scan. At each point subtract the smallest reading seen up to and including that point. Take the maximum difference and halve it. This lower bound is attainable. Add that tolerance to the running minimum at every position. The constructed sequence never increases. No observation lies more than the allowed distance from it, because every rise above the running minimum is at most twice the tolerance.

## Apply the bound to the full files

Use only the exported capacity column. Compute one bound per trajectory, multiply by 1,000 and compare within filename groups. The last column repeats the calculation from position 51 with a fresh running minimum.

| Group | Files | Full median | Full maximum | Median from row 51 |
|---|---:|---:|---:|---:|
| 2C | 8 | 32.500 | 52.000 | 4.750 |
| 3C | 15 | 34.000 | 52.000 | 2.500 |
| R2.5 | 8 | 57.750 | 78.000 | 22.250 |
| R3 | 8 | 39.223 | 41.079 | 2.583 |
| RW | 8 | 28.375 | 138.421 | 0.000 |
| Sim_satellite | 8 | 35.921 | 42.659 | 5.899 |

The largest full-record case is RW_battery-1, from position 1 to 35. A zero group median in the shorter RW analysis does not guarantee every file is monotone.

The bound measures the cost of the shape assumption. It neither identifies which observations to edit nor justifies discarding the early segment. Keep the original trajectory alongside any monotone version, especially when early behavior is the research target.

---

### Data provenance

Independent analysis of Fujin Wang’s [XJTU dataset](https://doi.org/10.5281/zenodo.10963339), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), using the authors’ [55 processed CSV files pinned to cc3cc50](https://github.com/wang-fujin/PINN4SOH/tree/cc3cc5053caf38f04e0665f7f88cb109144d035e/data/XJTU%20data). See [Wang and colleagues’ methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC11109204/). The calculations and tables here are new. Treat each file as a separate trajectory and number the data rows from one, excluding the header. The tables have no explicit physical cycle index. Row positions describe the released export.
