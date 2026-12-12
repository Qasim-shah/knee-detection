# One impedance sheet matches two different membrane records

The 49.5% sheet in SoC.xlsx appears to give the same spectrum in rectangular and polar coordinates. Across all 45 frequencies its real and negative-imaginary entries match membrane2 in Membranes.xlsx. Its magnitude and phase entries instead match membrane1. The choice of columns therefore changes which recorded trajectory an analysis would reproduce.

## Test the identities before choosing a representation

For each row recompute magnitude as the square root of A² + B². Compute phase as the two-argument arctangent of −B and A, converting radians to degrees. Count absolute discrepancies below 0.000001 Ω and 0.001° respectively.

| Source | Rows | Magnitude matches | Phase matches | Largest magnitude difference |
|---|---:|---:|---:|---:|
| Flow-rates.xlsx | 135 | 135 | 135 | below 0.000005 mΩ |
| Membranes.xlsx | 90 | 90 | 90 | below 0.000005 mΩ |
| SoC 1.7% | 32 | 0 | 0 | 10.539 mΩ |
| SoC 49.5% | 45 | 0 | 0 | 6.743 mΩ |
| SoC 94.0% | 32 | 0 | 0 | 8.753 mΩ |

Using B directly as the imaginary component gives zero phase matches even in the 225 internally consistent rows. Changing that convention cannot fix a magnitude disagreement because squaring removes the sign.

## Match content, not just the grid

Compare each column of the middle SoC sheet to the two membrane sheets in stored order. The frequency lists agree exactly. For membrane1 the numbers of identical entries in A, B, D and E are 0, 0, 45 and 45. For membrane2 the counts reverse. The three flow sheets also share the grid but match none of those four columns row for row.

Keep both representations intact and flag the state-of-charge workbook for reconciliation. These equalities identify numerical overlap. They do not establish which labeling is intended or whether a column was copied. Do not use the middle sheet as an independent replicate of either membrane.

---

### Source and scope

Independent analysis of Sara Drvarič Talian, Martin Petit, Fabrizio Bernini, Thorben Sieling, Nicole Fleck and Robert Mitchell’s [BatCAT experimental characterization release](https://doi.org/10.5281/zenodo.21040207) (2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use the RFB use case, EIS characterization folder. In these workbooks A is real impedance in ohms, B is **minus** imaginary impedance, C is frequency in Hz, D is magnitude in ohms and E is phase in degrees. Sheet names identify recorded conditions.
