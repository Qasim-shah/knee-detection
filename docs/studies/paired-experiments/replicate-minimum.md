# A clear minimum in the averages becomes a tie across replicate choices

At the 1.5 C label, the mean CF value is 2.3416 for the 30 °C group and 2.4617 for 25 °C. If an export retained just one cell per temperature, either group could supply the lowest CF. Across every possible selection, the two temperatures win equally often.

## Rebuild the table without averaging

The workbook contains two cell rows at each combination of six temperatures and four rates. For each rate separately, collect the two CF values at 0, 10, 25, 30, 45 and 55 °C. Compute the mean of each pair first. Then choose one entry from each pair in all 2⁶ = 64 ways and record which temperature has the smallest selected value.

| C-rate | Mean at 25 °C | Mean at 30 °C | Selections won by 25 °C | Selections won by 30 °C |
|---:|---:|---:|---:|---:|
| 0.50 | 1.4145 | 1.7545 | 64 | 0 |
| 0.75 | 1.5700 | 1.6795 | 48 | 16 |
| 1.00 | 1.7059 | 1.4257 | 16 | 48 |
| 1.50 | 2.4617 | 2.3416 | 32 | 32 |

No other temperature wins and no single selection produces an exact tie. At 1.5 C the tie is between the numbers of wins.

## Check without enumerating the grid

Take one candidate CF value. In each of the other five temperature groups count the observations strictly above that candidate. Multiply those five counts to get the number of selections in which the candidate wins. Add the results for the two candidates at each temperature. The totals agree with enumeration for every rate.

Only the lowest rate gives the same minimum in every reduction of this table. Preserve both cell rows when comparing nearby sample means. The counts describe sensitivity to discarding a replicate. They provide no population probabilities or recommended operating temperature.

---

### Data and scope

Original secondary analysis of Fridolin Röder, Christian Plank, Michael A. Danzer and Srivatsan Ramasubramanian, [Degradation path indicators for lithium-ion batteries](https://doi.org/10.5281/zenodo.15755725), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use the 48 cell rows in extracted_degradation_metrics.xlsx. The authors describe 70 ageing cycles. Metric values retain the numerical scales of the published columns. The analysis concerns these derived summaries and does not refit the raw electrochemical measurements.
