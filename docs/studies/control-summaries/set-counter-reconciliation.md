# The same cell acquires two cumulative charge coordinates

At the final check of drive-cycle cell A the performance file reports 7,115.35 Ah. Summing the nine aging sets gives 7,091.36 Ah. The 23.99 Ah difference arises across several sets. In the standard control the differences are smaller and often traceable to a single transition.

## Join on the set number before using throughput

For each cell accumulate Charge Throughput in the set file starting from zero. Verify against its own Cumulative Charge Throughput column. All set totals agree within 10⁻⁸ Ah. Match the resulting values to the performance rows by experiment, cell and set, skipping the performance baseline.

Subtract the reconstructed set total from the performance charge coordinate at each match. Use an absolute discrepancy greater than 0.01 Ah as a reporting screen. The table gives final differences in Ah.

| Cell | Drive-cycle set 9 | Standard set 15 |
|---|---:|---:|
| A | 23.994 | 0.000 |
| B | 13.439 | 0.000 |
| C | 18.512 | 0.000 |
| D | 14.475 | 0.000 |
| E | 14.592 | 0.511 |
| F | 17.103 | 2.250 |
| G | 14.514 | 1.677 |
| H | 14.629 | 1.598 |

## Locate the changes in the discrepancy

In the drive-cycle series 58 of 72 matches exceed the screen. For A the difference changes by more than 0.01 Ah at set 1 and at every set from 3 through 9. One constant offset cannot align the curves.

In the standard series 23 of 120 matches exceed the screen. Differencing successive discrepancies places the large changes at set 10 for E, F and H and set 11 for G. A persistent discrepancy can thus generate several flagged matches from one change.

Retain both coordinates with their source table names. The comparison establishes where they disagree. It cannot determine which operations were included when the two summaries were built.

---

### Data and reproducibility

This is an independent secondary analysis of the [Imperial College 21700 cycling dataset](https://doi.org/10.5281/zenodo.10637534) by Niall Kirkaldy, Mohammad Amin Samieian, Gregory Offer, Monica Marinescu and Yatish Patel, version 1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [experiment descriptions](https://zenodo.org/records/10637534) and [original paper](https://doi.org/10.1016/j.jpowsour.2024.234185). Calculations and tables here are new. Cell letters are local to an experiment. Use experiments 4 and 5, the drive-cycle and standard controls. Read the per-cell Performance Summary files and, where indicated, Ageing Sets Summary → Summary per Set. The two controls have different schedules and separate cells.
