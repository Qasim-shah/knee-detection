# Can two temperature groups stand in for the middle one?

An experiment designer has data at base settings of 10 and 40 °C. Would their midpoint predict capacity loss at 25 °C? In the drive-cycle experiment it overestimates that loss by **6.98 percentage points**. Under the low-window protocol the direction reverses.

## A missing-condition experiment

Use the first and ninth performance records, corresponding to ageing sets 0 and 8. For each cell calculate 100 times one minus its later C/10 capacity divided by its baseline C/10 capacity. Average the resulting percentage losses separately within each experiment and temperature group.

Temporarily hide the entire 25 °C group. Average the means at 10 and 40 °C with equal weights. Reveal the middle group and subtract the estimate from its observed mean. A negative difference means less loss than the two endpoints would suggest.

| Experiment | 10 °C loss | 25 °C loss | 40 °C loss | Endpoint estimate | Observed minus estimate |
|---|---:|---:|---:|---:|---:|
| 1 | 13.17 | 19.98 | 20.92 | 17.04 | +2.93 |
| 2,2 | 8.51 | 7.23 | 8.78 | 8.65 | −1.42 |
| 3 | 18.48 | 13.69 | 11.08 | 14.78 | −1.09 |
| 4 | 22.69 | 12.35 | 15.99 | 19.34 | −6.98 |
| 5 | 18.66 | 13.59 | 14.84 | 16.75 | −3.16 |

## Replace the means with single-cell choices

Enumerate one cell at each temperature in every possible combination within a protocol. Compute the same difference for each triple. Their average must recover the grouped comparison.

All 27 choices in experiment 1 give a positive difference. Every choice in experiments 2,2, 4 and 5 gives a negative one. Experiment 3 is sensitive to cell selection, with 15 negative differences among 27 choices and a range from −7.51 to +3.63 points. These combinations reuse the same cells.

A middle test group provides information that a straight connection between endpoint means would miss. The comparison fixes ageing set number. It does not fix elapsed duration, actual surface temperature or accumulated throughput. Three settings alone cannot locate an optimum or establish a thermal response law.

---

### Data and reproducibility

This is an independent secondary analysis of the [Imperial College 21700 cycling dataset](https://doi.org/10.5281/zenodo.10637534) by Niall Kirkaldy, Mohammad Amin Samieian, Gregory Offer, Monica Marinescu and Yatish Patel, version 1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [experiment descriptions](https://zenodo.org/records/10637534) and [original paper](https://doi.org/10.1016/j.jpowsour.2024.234185). Calculations and tables here are new. Cell letters are local to an experiment. Unless specified, the input is the per-cell CSV under Summary Data → Performance Summary in each experiment archive. The observations are laboratory measurements or published derived quantities, with no synthetic cells added.
