# Three clocks for one drive-cycle experiment

**A cycle number taken literally from the performance summaries would stretch the drive-cycle experiment by a factor of 6.63 relative to its stated schedule.** In all eight cells of experiment 4, the final performance check sits at 4,653 on the exported ageing-cycle axis. Nine sets of the stated 78 cycles would put it at 702. An independent count of records in the cycle files is much closer to the latter.

## A check that does not require a knee estimate

Join the per-cell performance files to Summary Data → Ageing Sets Summary → Summary per Cycle by experiment and cell letter. Use experiment 2,2 as the second group. There are 40 matched cells, 511 performance rows and 131,301 rows in the cycle summaries, excluding headers.

Take first differences of the performance cycle column, retaining the baseline row. Confirm that every increment within an experiment is identical. Then divide the number of rows in each cycle file by that cell’s final ageing set number. Repeat after dropping rows without a cycle identifier. The two ranges below are minima and maxima across cells, rounded to two decimals.

| Experiment | Cells | Scheduled cycles per set | Exported increment | All rows per set | Numbered rows per set |
|---|---:|---:|---:|---:|---:|
| 1 | 9 | 257 | 257 | 258.43–259.40 | 258.30–258.60 |
| 2,2 | 6 | 515 | 517 | 517.67–519.00 | 516.58–517.58 |
| 3 | 9 | 515 | 517 | 514.80–517.25 | 509.25–516.33 |
| 4 | 8 | 78 | 517 | 78.22–79.22 | 77.00–78.11 |
| 5 | 8 | 78 | 78 | 78.33–79.93 | 77.40–79.00 |

Experiment 5 provides a useful control. Its schedule also calls for 78 cycles and its row counts resemble experiment 4, yet its performance increment is 78. The smaller two-cycle differences in experiments 2,2 and 3 warrant separate reconciliation.

## Consequence for a fitted curve

For a fixed capacity change across one drive-cycle set, dividing by 517 gives about 15.1% of the slope magnitude obtained by dividing by 78. A model can therefore show a much gentler decline solely through the choice of horizontal coordinate. Affine scaling would preserve the order of observations while changing a knee expressed in cycles.

Keep the published coordinate intact for traceability. For comparisons, label the check number explicitly or use measured cumulative throughput after checking its definition. A CSV row can represent a partial or repeated cycle. Neither row count establishes exactly how many physical cycles were completed, and this comparison cannot identify the origin of the discrepancy.

---

### Data and reproducibility

This is an independent secondary analysis of the [Imperial College 21700 cycling dataset](https://doi.org/10.5281/zenodo.10637534) by Niall Kirkaldy, Mohammad Amin Samieian, Gregory Offer, Monica Marinescu and Yatish Patel, version 1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [experiment descriptions](https://zenodo.org/records/10637534) and [original paper](https://doi.org/10.1016/j.jpowsour.2024.234185). Calculations and tables here are new. Cell letters are local to an experiment. Unless specified, the input is the per-cell CSV under Summary Data → Performance Summary in each experiment archive. The observations are laboratory measurements or published derived quantities, with no synthetic cells added.
