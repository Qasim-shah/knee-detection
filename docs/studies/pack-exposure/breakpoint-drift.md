# The middle resistance column drifts as far as 40.96% state of charge

The nine-column pulse matrices have a natural-looking center. Reading column five as 50% state of charge throughout yields a larger increase in the resistance feature than interpolating to 50% for each test. The discrepancy reaches 12.86 percentage points of growth.

## Match each row to its own coordinates

In HPPC_Cell.mat take B1 and B2 separately for each pack. Read soc_breakpoints and r_d_1 → Rdc_10 in the first and last rows. Compute 100 times the last value divided by the first, minus 100, using column five.

For a second estimate locate the two neighboring breakpoints straddling 50 in each row. Interpolate the resistance linearly in that coordinate, separately for the first and last rows. Compute the same percentage increase using these interpolated values.

| Pack | Last B1 midpoint coordinate | B1 fixed-column growth | B1 matched growth | B2 fixed minus matched, points |
|---|---:|---:|---:|---:|
| 1 | 45.62 | 123.68% | 117.31% | 5.36 |
| 2 | 40.96 | 85.90% | 73.04% | 10.18 |
| 3 | 45.70 | 91.97% | 87.54% | 10.02 |
| 4 | 44.17 | 92.26% | 85.71% | 4.85 |
| 5 | 41.93 | 83.50% | 71.75% | 4.26 |
| 6 | 43.10 | 88.74% | 80.53% | 5.64 |

## Check the scope of the difference

All twelve fixed-column estimates exceed their matched counterparts. The median excess is 6.46 percentage points. The initial middle coordinates already range from about 48.58 to 49.53, so correcting only the last row would leave unequal starting points.

Retain the breakpoint matrix whenever comparing exported pulse features. The matched calculation assumes linear behavior between adjacent entries and cannot recover the actual response at an unmeasured intermediate point.

---

### Source and scope

Independent analysis of Max Naylor Marlow and Billy Wu’s [parallel pack degradation data](https://doi.org/10.5281/zenodo.10207731) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use Cycling_Characterisation.zip, Data folder, packs 1–6 in numerical order. The calculations use the released numeric matrices directly, without assigning temperatures from pack numbers. Results concern six recorded assemblies and do not establish causes.
