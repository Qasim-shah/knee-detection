# What would nine missing endpoints have to show to change a comparison?

Of 84 histories at temperature label 60, nine lack the day-120 discharge. They cluster in three groups. A single completeness percentage conceals the difference between a contrast that would require substantial recovery to reverse and another with no observed upper-group endpoint at all.

## Solve for the unknown average

Calculate each observed loss as 100 × (1 − day-120 discharge / initial discharge). For the incomplete group let S be the sum of observed losses, N its original number of cells and m its number of missing endpoints. Let A be the mean loss of a fully observed comparison group of the same chemistry.

The unknown mean loss among missing cells that produces a tie is (N × A − S) / m. Larger missing losses put the incomplete group above the comparator. Substitution of each unrounded answer into (S + m × answer) / N recovers A.

| Chemistry and incomplete group | Observed / original | Comparison group | Comparison loss | Missing mean for a tie |
|---|---:|---:|---:|---:|
| LTO 50 | 1/3 | 100 | 24.776% | 25.066% |
| NCA 100 | 3/5 | 50 | 6.288% | −4.478% |
| NMC 100 | 0/5 | 50 | 2.792% | 2.792% |

## Interpret each boundary

For NCA the three observed losses sum to 40.395 points. Even assigning zero loss to both missing cells would give 8.079% across five. A tie requires an average gain of 4.478% from day zero in the missing pair.

LTO is more sensitive. At their last recorded visit on day 81, the two missing cells showed 24.578% and 22.708% loss. Neither value settles which side of 25.066% their later average would fall on. For NMC every upper-group history ends on day 57. The tie calculation there simply returns the comparator because no upper-group endpoint enters the numerator.

These thresholds describe sensitivity. They supply no evidence about why measurements end or how much loss occurred after the final visit.

---

### Source and scope

Independent calculations using Christian Geisbauer, Hans-Georg Schweiger and Yash Kotak’s [Experimental Calendar Ageing Data for Lithium-Ion Battery Chemistries](https://doi.org/10.5281/zenodo.6685365), version 3 ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use the six CSV tables. Temperature and state-of-charge labels follow the supplied columns. Ratios compare like capacity fields within a cell and require no assumption about the omitted capacity unit.
