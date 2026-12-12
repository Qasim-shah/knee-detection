# A blank cumulative counter can still contribute to the next total

Of 131,301 cycle-summary rows, 664 have no reported charge throughput. Discarding those rows throws away recorded capacity increments. For cell 3I the difference reaches **132.093 Ah**. The remaining cumulative values reveal how those partial records enter the arithmetic.

## Rebuild the running sum

Within each cell start at zero. Add every available discharge capacity and every available charge capacity in Ah in file order. When only one is present, include that one. Leave the unobserved component unknown. At every row with a reported cumulative charge throughput compare it with this running sum.

All 130,637 available checkpoints agree within 0.000001 Ah. As a separate check, subtract the sum over complete rows from the sum over all rows. This equals the sum of the available components on incomplete rows in every file.

| Experiment | Blank counter rows | Median recorded Ah lost by dropping them | Largest Ah loss |
|---|---:|---:|---:|
| 1 | 98 | 16.437 | 19.455 |
| 2 | 99 | 10.946 | 12.406 |
| 3 | 262 | 7.279 | 132.093 |
| 4 | 105 | 67.236 | 80.367 |
| 5 | 100 | 44.434 | 50.308 |

The medians and maxima are over cells within the experiment. Cell 3I includes a run of 170 consecutive blank counters. Forward-filling those entries would hide accumulated increments until the next reported value.

## Where reconciliation stops

Compare the final reconstructed total with the last Charge Throughput in the separate performance summary. The performance value is larger in all 40 cells, by 10.620 to 158.404 Ah. Recovering partial cycle records does not close that second discrepancy.

Retain separate columns for the published counter, reconstructed observed sum and available components. This procedure reproduces the cycle table’s accounting. It cannot estimate a missing physical charge movement or establish whether the two files cover identical test phases.

---

### Data and reproducibility

This is an independent secondary analysis of the [Imperial College 21700 cycling dataset](https://doi.org/10.5281/zenodo.10637534) by Niall Kirkaldy, Mohammad Amin Samieian, Gregory Offer, Monica Marinescu and Yatish Patel, version 1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [experiment descriptions](https://zenodo.org/records/10637534) and [original paper](https://doi.org/10.1016/j.jpowsour.2024.234185). Calculations and tables here are new. Cell letters are local to an experiment. Use the per-cell cycle summary tables. For comparisons with performance summaries, match the experiment and cell letter. Preserve original order and retain empty fields as missing.
