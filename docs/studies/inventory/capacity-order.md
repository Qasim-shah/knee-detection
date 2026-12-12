# A high remaining fraction and a large capacity give different rankings

A list of the fifty largest measured capacities shares only **33 cells** with a list of the fifty highest remaining percentages. The two rankings start from exactly the same measurements. Their disagreement depends on the spread of original ratings.

## Compare every pair

Of 360 records, 324 have a rated capacity and a measured capacity in mAh. For each, compute the remaining fraction as measured divided by rated, without clipping values above one. This is relative to a nameplate rating. The original capacity of each individual at first use is unknown.

For every unordered pair, compare the sign of the difference in measured mAh with the sign of the difference in ratios. Classify a pair as tied if either measure ties. Ratios can be compared exactly by multiplying each measured capacity by the other cell’s rating.

| Rating relationship | Same order | Reversed order | Tied on either measure |
|---|---:|---:|---:|
| Equal | 9,011 | 0 | 12 |
| Different | 33,964 | 9,312 | 27 |

The counts cover all 52,326 pairs. Equal positive denominators guarantee the same order. Among different ratings, 9,312 of the 43,276 strictly ordered pairs reverse. These comparisons share records and describe this table only.

## How sensitive is a short list?

Sort by descending measured capacity, then separately by descending unrounded fraction. Break ties by ascending original identifier. None of the cutoffs below splits a tie.

| List length | Shared entries | Capacity cutoff, mAh | Fraction cutoff |
|---|---:|---:|---:|
| 20 | 15 | 2,683 | 101.50% |
| 50 | 33 | 2,364 | 93.12% |
| 100 | 70 | 2,086 | 88.48% |

The first cutoff above 100% is a useful warning about terminology. A measured value can exceed a nominal rating without establishing a gain since manufacture. Keep both axes on an inventory report. One answers a question about the size of a recorded quantity and the other describes that quantity relative to its own rating.

---

### Data and scope

Secondary analysis of Daniel Hernández de la Iglesia, Carlos Chinchilla Corbacho, Jorge Zakour Dib, Vidal Alonso Secades and Alfonso José López-Rivero, [CERBEA 18650 cell characterization data](https://doi.org/10.5281/zenodo.14878726), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use Data_cells.csv, parsed as quoted CSV with decimal commas. The calculations and tables are original. These are cross-sectional measurements of recycled cells. The analysis concerns reporting and model evaluation only. It provides no assessment of whether any cell can be used safely.
