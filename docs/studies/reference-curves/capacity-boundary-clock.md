# The difference between capacity columns follows a two-millisecond grid

The C/10 Capacity and Cell Capacity columns agree almost exactly for the first three reference tests in all eight standard-control histories. From RPT3 onward the difference becomes small but systematic. Its size follows a timing pattern that can be checked in the separate charge and discharge records.

## Find the boundary in the summaries

Subtract Cell Capacity from C/10 Capacity in mAh. Multiply by 7,200 to express the difference as equivalent milliseconds at 500 mA. Across RPT0 through RPT2, all 24 differences have magnitude below 0.004 ms. Across RPT3 through RPT15 the 104 differences range from 45.996 to 75.996 ms. Each lies within 0.071 ms of an even integer.

## Compare with recorded timestamps

For a selected discharge let Q be its last counter in mAh and I the magnitude of its final current in mA. Calculate (C/10 Capacity − Q) × 3,600,000 / I. Compare this duration with the time from that last observation to the first zero-current row of the corresponding charge file.

| Cell and test | Timestamp gap, ms | Equivalent excess over Q, ms |
|---|---:|---:|
| A, RPT0 | 68 | 0.001 |
| D, RPT0 | 68 | −0.002 |
| F, RPT0 | 72 | −0.003 |
| A, RPT15 | 52 | 49.997 |
| D, RPT15 | 50 | 48.001 |
| F, RPT15 | 52 | 50.003 |
| B, RPT2 | 44 | 0.001 |
| B, RPT3 | 74 | 71.999 |

The additional pair for B checks the transition directly. The early excess is effectively zero even with a 44 ms gap. The later excess equals the gap less 2 ms to within 0.005 ms. Cell Capacity itself matches Q within that same time tolerance throughout these eight pairs.

## Cross-check the two milliseconds

In each charge file, divide the counter increase from the last positive-current row to the first trailing zero-current row by the last positive current. Convert hours to milliseconds and subtract from the observed time interval. All eight remainders are within 0.001 ms of 2 ms.

This supports a boundary-accounting explanation. The files alone cannot identify the instrument or processing decision responsible. Keep both published fields, specify the intended endpoint and avoid interpreting these sub-0.011 mAh differences as additional ageing.

---

### Data and reproducibility

This is an independent secondary analysis of the [Imperial College 21700 cycling dataset](https://doi.org/10.5281/zenodo.10637534) by Niall Kirkaldy, Mohammad Amin Samieian, Gregory Offer, Monica Marinescu and Yatish Patel, version 1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [experiment descriptions](https://zenodo.org/records/10637534) and [original paper](https://doi.org/10.1016/j.jpowsour.2024.234185). Calculations and tables here are new. Cell letters are local to an experiment. Use Experiment 5, Summary Data → Performance Summary for cells A through H. Under Processed Timeseries Data → 0.1C Voltage Curves use both charge and discharge for A, D and F at RPT0 and RPT15, plus B at RPT2 and RPT3.
