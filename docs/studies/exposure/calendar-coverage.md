# How many study days fall between ageing sets?

For each of the forty cells, the final reported duration equals the calendar span from the first ageing set’s start to the last set’s end. That interval contains substantial time between sets. In experiment 1 the median share between sets is **one third of the overall span**.

## Reconstruct both clocks from dates

Omit the baseline row. Read hyphenated dates in year-month-day order and slash dates in day/month/year order. Treat each set as starting on its start date and ending just before its recorded end date. This half-open convention measures date differences without counting two endpoints as two full days.

Sum the individual set lengths. Then add the days between the end of each set and the next start. Check that their sum equals both the first-to-last date difference and the final reported days of degradation. Independently enumerate the calendar dates inside each set and confirm that none are counted twice.

| Experiment | Cells | Between-set days, range | Median days | Median share of elapsed span |
|---|---:|---:|---:|---:|
| 1 | 9 | 66–121 | 94 | 33.33% |
| 2,2 | 6 | 68–79 | 79 | 30.62% |
| 3 | 9 | 63–96 | 84 | 24.76% |
| 4 | 8 | 58–82 | 74 | 21.61% |
| 5 | 8 | 85–107 | 95.5 | 28.43% |

Calculate each percentage within a cell before taking the median. Dividing the same total throughput by summed set spans instead of overall days raises the median relative rate by 50.0% in experiment 1 and 27.6% in experiment 4.

## How much depends on counting the end date?

Count both endpoints of each set and both endpoints of the overall record. This reduces the gap by one day for each transition. The five median gaps become 82, 68, 74, 66 and 81.5 days in table order. None vanishes.

Use the overall span for elapsed study time and the summed spans for a set-calendar metric. Neither gives the exact hours of applied current. Performance checks, preparation and interruptions can occupy part of the interval between sets. The files provide no basis for labeling all of it idle time.

---

### Data and reproducibility

This is an independent secondary analysis of the [Imperial College 21700 cycling dataset](https://doi.org/10.5281/zenodo.10637534) by Niall Kirkaldy, Mohammad Amin Samieian, Gregory Offer, Monica Marinescu and Yatish Patel, version 1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [experiment descriptions](https://zenodo.org/records/10637534) and [original paper](https://doi.org/10.1016/j.jpowsour.2024.234185). Calculations and tables here are new. Cell letters are local to an experiment. Unless specified, the input is the per-cell CSV under Summary Data → Performance Summary in each experiment archive. The observations are laboratory measurements or published derived quantities, with no synthetic cells added.
