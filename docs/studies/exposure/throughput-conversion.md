# A voltage factor that balances the archive and misses individual protocols

At the eighth ageing set, a single conversion factor of **3.72863 Wh per Ah** reproduces the combined energy of the 40-cell archive to rounding. Applied to individual experiments it overestimates the low-charge-window total by nearly 9% and underestimates the highest-window total by about 6.5%.

## Calibrate against cumulative counters

Use the reported charge and energy throughputs at set 8. All cells have a measurement there. Both totals cover ageing operations in both directions. Divide cumulative Wh by cumulative Ah for each cell. This ratio has units of volts and summarizes the recorded throughput. It does not measure open-circuit voltage.

For the pooled factor, divide summed energy by summed charge across all cells, allowing larger throughputs to carry more weight. Within each experiment multiply the pooled factor by that group’s summed charge. Divide by its reported energy, subtract one and express the result as a percentage.

| Experiment | Median cell Wh/Ah | Pooled error | Error with experiment held out |
|---|---:|---:|---:|
| 1 | 3.4293 | +8.974% | +11.727% |
| 2,2 | 3.8889 | −4.162% | −4.918% |
| 3 | 4.0048 | −6.544% | −8.500% |
| 4 | 3.7179 | +0.247% | +0.313% |
| 5 | 3.6652 | +1.752% | +2.113% |

## Remove the apparent guarantee

For each row in the final column, estimate a fresh factor using only the other four experiments. Holding out experiment 1 raises the factor to 3.8228 Wh/Ah. Its entire range of individual ratios is just 3.3920 to 3.4377 Wh/Ah. No cell in that group reaches the held-out estimate.

As a separate accounting check, difference each counter between consecutive sets and divide incremental energy by incremental charge. Weight those ratios by the corresponding increments in charge. The sum recovers the set-8 energy for every cell.

Use the measured energy counter when available. If conversion is unavoidable, preserve the protocol and report an error check on a withheld group. These differences concern the reported bidirectional totals. They cannot quantify energy delivered to a load or diagnose changes in conversion efficiency.

---

### Data and reproducibility

This is an independent secondary analysis of the [Imperial College 21700 cycling dataset](https://doi.org/10.5281/zenodo.10637534) by Niall Kirkaldy, Mohammad Amin Samieian, Gregory Offer, Monica Marinescu and Yatish Patel, version 1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [experiment descriptions](https://zenodo.org/records/10637534) and [original paper](https://doi.org/10.1016/j.jpowsour.2024.234185). Calculations and tables here are new. Cell letters are local to an experiment. Unless specified, the input is the per-cell CSV under Summary Data → Performance Summary in each experiment archive. The observations are laboratory measurements or published derived quantities, with no synthetic cells added.
