# How much of the voltage-group gap survives hardware matching?

In the CERBEA inventory, cells at or above the median recorded voltage have an average measured-to-rated capacity ratio **15.32 percentage points higher** than cells below it. When the comparison uses the same mix of identifiable hardware on each side, the gap is 7.41 points. Two changes in the comparison account for the difference.

## Recreate the two groups

Keep rows with a rating, exclude brands Generic and Unknown and drop models marked with three dashes. Among these 305 cells, the median voltage is 4.12 V. Place readings equal to the median in the upper group. Recalculate the capacity percentage as 100 times measured capacity divided by rated capacity, retaining full precision.

Define hardware by the exact combination of brand, model and rated capacity. Of 39 combinations, only 16 appear on both sides of the voltage split. Keep all cells in these shared combinations for an intermediate comparison.

| Comparison | Below | At or above | Upper minus lower, points |
|---|---:|---:|---:|
| All identifiable rows | 152 | 153 | 15.32 |
| Shared hardware only | 92 | 106 | 13.59 |
| Common weights on shared hardware | 92 | 106 | 7.41 |

For the last row, subtract the lower group mean from the upper group mean within each combination. Weight that contrast by the smaller of its two cell counts. Sum the weighted contrasts and divide by 56, the sum of these weights. No individual pairs need to be selected. The row counts still describe the cells contributing to the means.

## Challenge the weighting decision

Twelve of the 16 contrasts are positive. Giving every combination equal weight instead produces 11.43 points. Removing one shared combination at a time and recomputing the smaller-count estimate gives a range of 6.35 to 10.49 points.

The positive difference survives these checks, while its size depends on which hardware is represented. A voltage recorded in the table can reflect multiple prior conditions. Neither the split nor this matching procedure identifies what would happen to the same cell if its voltage changed.

---

### Data and scope

Secondary analysis of Daniel Hernández de la Iglesia, Carlos Chinchilla Corbacho, Jorge Zakour Dib, Vidal Alonso Secades and Alfonso José López-Rivero, [CERBEA 18650 cell characterization data](https://doi.org/10.5281/zenodo.14878726), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use Data_cells.csv, parsed as quoted CSV with decimal commas. The calculations and tables are original. These are cross-sectional measurements of recycled cells. The analysis concerns reporting and model evaluation only. It provides no assessment of whether any cell can be used safely.
