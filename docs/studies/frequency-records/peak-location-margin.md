# How little perturbation can move a spectral peak?

Every one of six impedance records has two strict interior peaks in the column −Im(Z). A method that reports just their frequencies leaves out how easily a neighboring frequency could win. In one record, rounding to two decimals removes a peak through a tie.

## Derive a local margin

Keep the descending frequency order. A peak must exceed both immediate neighbors. Let h be its height and b the larger neighboring height, in ohms. If each value can change independently by at most ε, the smallest possible lead is h − b − 2ε. The exact radius for a guaranteed strict peak is therefore (h − b)/2, with equality already permitting a tie.

| File | Higher-frequency peak Hz | Radius, mΩ | Lower-frequency peak Hz | Radius, mΩ |
|---|---:|---:|---:|---:|
| 1564_1 | 3982 | 16.225 | 158.53 | 1.528 |
| 1640_1 | 3982 | 1.290 | 6.31 | 11.860 |
| 1640_2 | 3982 | 18.864 | 6.31 | 3.968 |
| 1568_1 | 2513 | 19.414 | 19.96 | 30.778 |
| 1637_1 | 1584 | 21.506 | 39.80 | 7.594 |
| 1637_2 | 1996 | 19.174 | 39.80 | 4.065 |

## Verify the boundary

For each peak lower its value and raise the stronger neighbor by 99% of the radius. The lead survives in all twelve tests. Repeat at 101% and each lead reverses. In 1640_1 the highest-frequency peak is about 3.72846 Ω. Rounded to hundredths, its neighborhood becomes 3.62, 3.73 and 3.73 Ω, losing strictness.

Archive the original precision with each peak label. The radius measures sensitivity to independent numeric perturbations of adjacent bins. It supplies no uncertainty model for the instrument and no guarantee that a continuous peak lies at the sampled frequency.

---

### Source and scope

Independent analysis of Sara Drvarič Talian, Martin Petit, Fabrizio Bernini, Thorben Sieling, Nicole Fleck and Robert Mitchell’s [BatCAT experimental characterization release](https://doi.org/10.5281/zenodo.21040207) (2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use LIB use-case, Full cell characterization, Full_Cells_IFPEN. In order, the six CSVs are MA-26-1564_1, 1640_1, 1640_2, 1568_1, 1637_1 and 1637_2 with the same prefix. Select rows with freq/Hz strictly positive in file order. These six spectra come from only two cell labels.
