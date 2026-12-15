# Can early losses explain which records end before day 120?

Five NMC histories stop before the final visit. Each shows a larger early loss than every completing history. That looks like a strong signal until the comparison is restricted to cells with the same state-of-charge label. Then no NMC comparisons remain.

## Look backward from follow-up status

Within each chemistry that has incomplete records, divide histories into complete and short using presence of day 120. Work only at positive days actually recorded for every history in that chemistry. Calculate loss as 100 minus discharge retention. The loss columns are unweighted group means in percentage points.

Compare every short history with every complete history on that day. Count a win when the short record has strictly greater loss. Repeat after requiring equal state-of-charge labels. The word win denotes the direction of the comparison only.

| Chemistry | Day | Complete | Short | Complete loss | Short loss | Wins | Pairs | Matched wins | Matched pairs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| LTO | 31 | 7 | 2 | 3.21958 | 9.33798 | 13 | 14 | 1 | 2 |
| LTO | 64 | 7 | 2 | 8.28123 | 19.13345 | 13 | 14 | 1 | 2 |
| LTO | 81 | 7 | 2 | 10.85179 | 23.64284 | 14 | 14 | 2 | 2 |
| NCA | 28 | 13 | 2 | 3.70885 | 8.54901 | 25 | 26 | 5 | 6 |
| NCA | 56 | 13 | 2 | 4.86614 | 9.89449 | 22 | 26 | 2 | 6 |
| NCA | 81 | 13 | 2 | 5.96039 | 11.70954 | 24 | 26 | 4 | 6 |
| NMC | 37 | 10 | 5 | 0.80649 | 7.30936 | 50 | 50 | 0 | 0 |
| NMC | 57 | 10 | 5 | 1.25358 | 13.82702 | 50 | 50 | 0 | 0 |

At day 57 the NMC means are 13.83 and 1.25 points. All 5 × 10 comparisons put the short record higher. The matched count of zero out of zero is undefined as a fraction. Reporting it as 0% would incorrectly imply contrary observations.

NCA supplies a different warning. On day 56, short records show greater loss in 22 of 26 unrestricted comparisons but only two of six matched comparisons. LTO retains only two matched comparisons per date. Counts reuse the same cells, so they provide little independent replication.

Record both the number of available comparisons and the matching variables in an attrition audit. Follow-up status is known only retrospectively. This exercise cannot establish why a record ended, and the group labels alone should never be used to infer a failure date.

---

### Data and scope

Christian Geisbauer, Hans-Georg Schweiger and Yash Kotak’s [calendar ageing tables, v3](https://doi.org/10.5281/zenodo.6685365). Use the six CSV files, keeping chemistry, state-of-charge label, temperature label and cell number together as the key. Days Passed is the time axis. Unless specified, use the 60 °C group and report discharge retention as 100 times Discharge Capacity divided by its own day-zero value. Original secondary analysis and new tables. Source data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
