# A separation between 20 and 100 does not settle the middle group

At temperature label 60, every observed cell in state-of-charge group 100 loses more of its initial discharge capacity by day 120 than every cell in group 20 of the same chemistry. That statement holds in the five chemistries with all three groups represented. Asking whether the intermediate group 50 always falls between the extremes gives a different answer.

## Enumerate observed comparisons

For each chemistry and cell number with both measurements compute 100 × (1 − discharge at 120 days / discharge at day zero). Negative loss means an increase. Within chemistry choose one observed loss from each of groups 20, 50 and 100, with all combinations included exactly once. Count triples whose losses are strictly increasing in that order.

| Chemistry | Cell counts, 20 / 50 / 100 | Median losses in that order, % | Ordered triples |
|---|---|---|---:|
| LCO | 5 / 5 / 5 | 3.31, 3.89, 20.31 | 115/125 |
| LFP | 5 / 5 / 5 | −0.24, 2.80, 15.48 | 95/125 |
| LMO | 5 / 5 / 5 | −1.51, −3.27, 8.18 | 55/125 |
| LTO | 3 / 1 / 3 | 3.63, 24.20, 25.16 | 6/9 |
| NCA | 5 / 5 / 3 | 4.05, 6.34, 13.43 | 75/75 |

## Check the extremes separately

Subtract the largest loss in group 20 from the smallest in group 100. Even the narrowest separation, for LFP, is 6.36 points. The LMO middle median lies below the low-group median. In LTO, a single observed middle cell exceeds at least one upper cell despite the ordered medians.

Every combination reuses cells. The counts summarize sensitivity to cell selection and cannot serve as independent sample sizes or population probabilities. The NMC upper group has no day-120 measurements. Missing endpoints also limit LTO and NCA. Keep observed counts visible before interpreting the ordering as a property of a chemistry.

---

### Source and scope

Independent calculations using Christian Geisbauer, Hans-Georg Schweiger and Yash Kotak’s [Experimental Calendar Ageing Data for Lithium-Ion Battery Chemistries](https://doi.org/10.5281/zenodo.6685365), version 3 ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use the six CSV tables. Temperature and state-of-charge labels follow the supplied columns. Ratios compare like capacity fields within a cell and require no assumption about the omitted capacity unit.
