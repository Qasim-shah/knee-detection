# Which capacity rankings return to their starting order after a reversal?

A pair of cells can appear in the same order in the first and last columns of a report even after trading places many times. To decide whether a two-column ranking is adequate, count the passages through a tie and check the margins on both sides.

## Make ties explicit

Within each file group take every unordered pair of histories. Over the first 120 rows subtract the second capacity from the first. Remove exact zero differences from the sign sequence, preserving the remaining order. Count changes between successive signs. A tie between two positive gaps adds no flip. A tie between a positive and a negative gap adds one.

Odd counts imply different first and last nonzero signs. A positive even count means at least one reversal was invisible to that endpoint comparison. Independently, count pairs whose gap is strictly above +10 mAh somewhere and strictly below −10 mAh somewhere.

| Group | Pairs | Odd flips | Positive even flips | Most flips | Both margins |
|---|---:|---:|---:|---:|---:|
| 2C | 28 | 12 | 12 | 18 | 7 |
| 3C | 105 | 24 | 16 | 12 | 18 |
| R2.5 | 28 | 5 | 22 | 48 | 27 |
| R3 | 28 | 11 | 4 | 13 | 7 |
| RW | 28 | 11 | 6 | 4 | 7 |
| Sim_satellite | 28 | 4 | 14 | 14 | 2 |

R2.5 has 22 pairs with hidden reversals among 28 comparisons. Its maximum is 48 changes, and 27 pairs reach both margins. The two tests measure different properties. In Sim_satellite, 14 pairs have hidden reversals but only two of the 28 pairs ever establish both margins.

Use parity as an implementation check on every pair. Each flip negates the current sign, so an odd count must agree with a disagreement between the boundary signs. A trace tied throughout would need its own status. None occurred in these comparisons.

For a stable display, annotate the full-precision ordering with the margin test rather than treating every tick as a consequential change. The 10 mAh distance illustrates a display tolerance. It is unrelated to any stated measurement uncertainty. Pairs share histories, so these counts are descriptive.

---

### Data and scope

Fujin Wang’s [XJTU data](https://doi.org/10.5281/zenodo.10963339) and the authors’ [pinned feature export](https://github.com/wang-fujin/PINN4SOH/tree/cc3cc5053caf38f04e0665f7f88cb109144d035e/data/XJTU%20data). Use the capacity column of all 55 CSVs, treating each file as a separate history and its prefix as the group. Number data rows from one. Row distances describe the export, which lacks a physical cycle index. Capacity is read in Ah. Original secondary analysis and new tables. Source data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
