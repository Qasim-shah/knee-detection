# Mean and peak temperatures reverse the phase ordering on 75,660 rows

A cycle can have a higher average temperature during discharge but a higher maximum during charge. This occurs on 72,319 complete cycle rows. The opposite reversal occurs on 3,341. Most reversals disappear when both comparisons must exceed half a degree.

## Compare two statistics on the same row

Use every cycle-summary row with all sixteen fields present. Subtract average charge temperature from average discharge temperature. Separately subtract maximum charge temperature from maximum discharge temperature. Count strictly opposite signs, excluding ties. Check that each phase mean lies within its reported minimum and maximum to 0.0001 °C.

| Experiment | Complete rows | Discharge mean higher, peak lower | Charge mean higher, peak lower | Either reversal with both margins above 0.5 °C |
|---|---:|---:|---:|---:|
| 1 | 28,114 | 22,326 | 22 | 144 |
| 2 | 37,195 | 17,233 | 27 | 1,695 |
| 3 | 50,391 | 26,797 | 2 | 1,703 |
| 4 | 5,568 | 157 | 3,290 | 42 |
| 5 | 9,369 | 5,806 | 0 | 245 |

For an arithmetic check, take each phase’s maximum minus its mean. Add the discharge excess to the original mean difference and subtract the charge excess. This reproduces the peak difference on every included row.

## Check whether aggregation removes the effect

Average each of the two differences separately inside each cell. The signs still disagree in 21 of the 40 cells, including all nine in experiment 1. There the median of cell-average differences is +3.132 °C for the mean statistic and −0.130 °C for the peak statistic.

The stricter half-degree margin leaves 3,829 row reversals. It is a sensitivity setting, with no claim that it represents probe accuracy. These counts weight longer records more heavily and include unusual exported extrema. Use the mean and maximum for separate reporting questions. The summaries cannot tell how long the signal remained near either extreme.

---

### Data and reproducibility

This is an independent secondary analysis of the [Imperial College 21700 cycling dataset](https://doi.org/10.5281/zenodo.10637534) by Niall Kirkaldy, Mohammad Amin Samieian, Gregory Offer, Monica Marinescu and Yatish Patel, version 1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [experiment descriptions](https://zenodo.org/records/10637534) and [original paper](https://doi.org/10.1016/j.jpowsour.2024.234185). Calculations and tables here are new. Cell letters are local to an experiment. Use the per-cell cycle summary tables. For comparisons with performance summaries, match the experiment and cell letter. Preserve original order and retain empty fields as missing.
