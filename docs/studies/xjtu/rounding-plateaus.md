# Capacity plateaus that appear during export

Rounding the XJTU capacity column to two decimals turns **17,221 of 23,242** adjacent comparisons into ties. At twelve decimals, only 1,202 are ties. An analyst who reconstructs a curve from a formatted table could mistake a reporting convention for prolonged stability.

## Audit each file at its own precision

Keep every capacity entry, including records with an unavailable feature elsewhere. Within each file compare consecutive rows, never crossing a file boundary. Classify a pair as increasing, decreasing or unchanged. Repeat at twelve, three and two decimal places, always rounding the capacity values before taking the difference.

For reproducibility, read each value as a double, convert to its shortest round-trip decimal representation and round to the stated number of places with ties to even. The twelve-place version is a numerical reference for this comparison.

| Filename group | Adjacent pairs | Ties at 12 places | Ties at 3 | Ties at 2 |
|---|---:|---:|---:|---:|
| 2C | 3,112 | 588 | 588 | 2,650 |
| 3C | 3,472 | 556 | 556 | 2,839 |
| R2.5 | 4,426 | 58 | 58 | 809 |
| R3 | 4,567 | 0 | 1,943 | 4,171 |
| RW | 1,527 | 0 | 324 | 1,243 |
| Sim_satellite | 6,138 | 0 | 2,467 | 5,509 |

## Verify the source of the difference

Multiply each original capacity by 1,000 and check whether it lies within one ten-millionth of an integer. Every value in the first three groups passes. None in the last three does. The three-place export consequently leaves the first three groups’ counts unchanged while creating 4,734 ties in the other groups.

R2.5 supplies a useful counterexample to a uniform rounding effect. Even at two places, 1,809 pairs rise and 1,808 fall. In R3 only 77 rises and 319 falls remain visible. Differences in the size of adjacent changes matter too.

Keep an unformatted numerical field for derivative calculations and a separate display value. This test identifies the precision of these exports. It cannot recover instrument resolution or prove that any exact tie represents a physically unchanged cell.

---

### Data provenance

Independent analysis of Fujin Wang’s [XJTU dataset](https://doi.org/10.5281/zenodo.10963339), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), using the authors’ [55 processed CSV files pinned to cc3cc50](https://github.com/wang-fujin/PINN4SOH/tree/cc3cc5053caf38f04e0665f7f88cb109144d035e/data/XJTU%20data). See [Wang and colleagues’ methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC11109204/). The calculations and tables here are new. Treat each file as a separate trajectory and number the data rows from one, excluding the header. The tables have no explicit physical cycle index. Row positions describe the released export.
