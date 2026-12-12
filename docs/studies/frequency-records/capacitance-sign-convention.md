# The printed imaginary capacitance needs a sign check

One spectrum, MA-26-1640_1, supplies real and imaginary capacitance in nF together with capacitance phase. Constructing a complex number with the two printed signs gives a large discrepancy against the value implied by admittance. A change of sign on the imaginary component reconciles both magnitude and phase with the other columns.

## Establish the convention from the reciprocal

Let j² = −1. Form Z from Re(Z) minus j times the column labeled −Im(Z), and Y from Re(Y) plus j times Im(Y). In every positive-frequency row of all six files measure the absolute complex residual of ZY − 1. Across 366 rows the largest residual is below 1.4 × 10⁻⁷. Reversing the imaginary sign of Z makes even the smallest residual greater than 0.08.

This reciprocal check fixes the relative sign between the two supplied quantities. Use the printed admittance convention for the next calculation.

## Derive the complex capacitance

At frequency f in Hz compute C = 10⁹Y/(j 2πf) in nF. For 1640_1 test two candidates D formed from the exported capacitance columns. Compare the magnitude of D/C − 1 on all 61 rows.

| Candidate | Observed discrepancy |
|---|---:|
| Re(C) + j Im(C) as printed | 1.6017 to 1.9961 |
| Re(C) − j Im(C) | Below 1.8 × 10⁻⁷ throughout |

The angle of the second candidate, computed with both signed components and converted to degrees, also matches Phase(C) within 0.000002 degree. A magnitude-only check could never choose between the two because conjugation leaves magnitude unchanged.

Preserve the source field and document the conversion in a derived column. This audit establishes consistency under a specified convention. It does not establish which physical model should be fitted or that an export using another phase convention is faulty.

---

### Source and scope

Independent analysis of Sara Drvarič Talian, Martin Petit, Fabrizio Bernini, Thorben Sieling, Nicole Fleck and Robert Mitchell’s [BatCAT experimental characterization release](https://doi.org/10.5281/zenodo.21040207) (2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use LIB use-case, Full cell characterization, Full_Cells_IFPEN. In order, the six CSVs are MA-26-1564_1, 1640_1, 1640_2, 1568_1, 1637_1 and 1637_2 with the same prefix. Select rows with freq/Hz strictly positive in file order. These six spectra come from only two cell labels.
