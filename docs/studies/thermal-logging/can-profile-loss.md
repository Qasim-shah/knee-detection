# A two-column summary chosen on one log misses the next log’s hottest can readings

Three columns describe the positive end, middle and negative end of each can. Suppose a compact benchmark keeps only two of them and reports the larger reading per row. Which pair minimizes the worst understatement of the original three-column maximum?

## Exhaust the three possible summaries

Denote the positions by P, M and N in that order. They are T3–T5 for 48X and T11–T13 for VTC6A. At each timestamp subtract the larger retained reading from the maximum over all three. Score a pair by its largest deficit in the file. Equivalently, take the largest positive amount by which the omitted reading exceeds both retained readings. The calculations agree.

| File and cell | Keep P M | Keep P N | Keep M N |
|---|---:|---:|---:|
| Original 48X | 0.24 | 1.14 | 0.09 |
| Original VTC6A | 0.09 | 0.13 | 0.54 |
| MkII 48X | 0.28 | 0.12 | 0.61 |
| MkII VTC6A | 0.11 | 0.08 | 1.01 |

## Freeze the choice before transfer

Using the original file alone selects M N for 48X. On MkII its mean deficit is only 0.00887, yet 85 rows miss by more than 0.50. For VTC6A the original choice P M transfers more closely, rising from 0.09 to 0.11 in worst error. In hindsight P N wins on both MkII records, but that same pair incurs the largest error anywhere in the table on original 48X.

For a **shared archival summary** chosen by worst error over all four records, P M limits the observed deficit to 0.28. Keep the full columns for new evaluations. The summary is assessed only against other logged locations, with no ground truth about temperatures between them. This result concerns retaining fields in an analysis file and gives no basis for changing physical instrumentation.

---

### Source and scope

Independent analysis of M. Waseem Marzook and James Eaton’s [cylindrical cell benchmark data](https://doi.org/10.5281/zenodo.7385979) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use Thermal.zip, the 48X-VTC6A-NC-Cell-Scale CSV and its MkII counterpart. The ReadMe and ThermConfig put 48X first and VTC6A second. Use all complete 17-field rows, excluding two date footers in MkII. The CSV header leaves units unspecified, so time and temperature use the exported numeric scales.
