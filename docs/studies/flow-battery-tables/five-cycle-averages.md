# Which cycles went into a five-cycle efficiency average?

A five-row block offers 31 nonempty subsets. Searching all of them recovers one unique arithmetic match for every energy-efficiency summary examined here. Only 35 of 81 matches use the entire block. Even when a subset explains efficiency, using it to reconstruct other averages often fails.

## Recover the compatible subset

Keep current blocks with exactly five numeric cycles. Exclude VFB tests 7 and 10 because they repeat the same time and integral entries and have current inconsistencies. MV TEMPOL test 13 is also outside the sample. Treat the five positions within each block as 1 through 5.

Compute the unweighted mean of AH, the energy-efficiency column in percent, on each subset. Match it to the first row’s AI with absolute tolerance 0.0000001 percentage point. Then check whether the same positions reproduce the reported averages of discharge capacity, coulombic efficiency and discharge energy, using P/Q, R/S and AD/AE.

| Workbook | Blocks | All five match | Middle three by efficiency match | Other | Same subset fits all four fields |
|---|---:|---:|---:|---:|---:|
| VFB | 26 | 19 | 5 | 2 | 19 |
| AQDS BQDS | 20 | 0 | 16 | 4 | 4 |
| MV TEMPOL | 35 | 16 | 16 | 3 | 19 |

The middle-three check removes the highest and lowest efficiency values regardless of time order. Seventeen matching subsets have gaps in their cycle positions. A contiguous-window search would miss them.

## A counterexample to uniform trimming

In the first block of AQDS BQDS test 4, including all five cycles gives 68.3944%. The summary shows 78.6200%, reproduced by positions 2–5. Here four readings remain, so removing both extremes cannot explain the result.

A numerical match does not reveal why a value was omitted. Preserve the published summaries with a field-specific reproducibility note. If an analysis needs the same cycles for several quantities, compute each quantity on an explicitly shared subset.

---

### Data and notation

Independent analysis of Daniel Gerlach, Rabin Siva Dev, Ganzorig Davaasuren, Katharina Bischof, Chloe Le Boulch and Jens Noack’s [SONAR laboratory flow-battery data](https://doi.org/10.5281/zenodo.10926884), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use the three 2024.02.20 workbooks and accompanying column guide. A test here starts whenever column B returns to 1, numbered within each workbook in sheet order. A current block starts at a numeric entry in I. Tests need not be independent devices.
