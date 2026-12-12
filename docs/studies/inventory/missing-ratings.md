# Can the inventory support a majority claim?

Exactly 161 of the 324 rated records in CERBEA reach 80% of nameplate capacity. That is 49.69%. Across the entire 360-record inventory, even a restriction to ratings found elsewhere in the table permits either a majority or a minority.

## Locate the missing denominator

Treat the dash marker in the rating column as unavailable. All 36 affected cells have measured mAh and lack a remaining percentage. Thirty appear among 49 records labeled Generic, five under Unknown and one under Sony. Removing the Generic group would discard 19 available ratings and still leave six missing ones.

For the 324 known ratings, recompute percentages using measured mAh divided by rated mAh. The largest discrepancy from the published percentage is 0.005 percentage point. Use the unrounded ratio for comparisons, counting equality as meeting the threshold.

## Bound the missing classifications

Without further assumptions, add either zero or all 36 missing cases to the confirmed count for the two extremes. As a separate sensitivity model, allow each missing rating to take any value observed among the known ratings. In this table the smallest is 1,500 mAh and the largest 3,200 mAh.

| Fraction of rating | Known above or equal | Unrestricted count, all 360 | Observed-rating model, all 360 |
|---|---:|---:|---:|
| 70% | 238 | 238–274 | 246–273 |
| 80% | 161 | 161–197 | 163–195 |
| 90% | 80 | 80–116 | 81–111 |

To reproduce the tighter range, test each missing case against 3,200 mAh for a guaranteed match and 1,500 mAh for a possible match. Enumerating every distinct observed rating gives the same bounds because the fraction falls as the denominator grows.

At the 80% line, a majority needs 181 matches. Even under the restricted model the bounds straddle that value. At 70% a majority is established by the known cases alone. At 90% even the unrestricted upper count is too small.

The recorded range is a scenario assumption, not a verified specification for the missing cells. Retain the unknown category and report which conclusions survive without that assumption.

---

### Data and scope

Secondary analysis of Daniel Hernández de la Iglesia, Carlos Chinchilla Corbacho, Jorge Zakour Dib, Vidal Alonso Secades and Alfonso José López-Rivero, [CERBEA 18650 cell characterization data](https://doi.org/10.5281/zenodo.14878726), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use Data_cells.csv, parsed as quoted CSV with decimal commas. The calculations and tables are original. These are cross-sectional measurements of recycled cells. The analysis concerns reporting and model evaluation only. It provides no assessment of whether any cell can be used safely.
