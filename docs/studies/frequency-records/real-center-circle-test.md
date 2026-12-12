# Three frequencies rule out a single circle centered on the real axis

A smooth impedance arc can invite interpolation with a semicircle. For a circle whose center must lie on the real axis, two points already determine the center if their real coordinates differ. A third point is a test of that assumption. Here the middle point falls well inside the circle drawn through the other two in every record.

## Solve the constraint twice

Use positive-frequency rows 1, 11 and 21, at 10001, 1001.9983 and 101.97982 Hz. Write x for Re(Z) and y for −Im(Z), both in Ω. For each point calculate S = x² + y². Equating squared distances to (c, 0) gives the center for any two points as

    c = (S₂ − S₁) / (2 × (x₂ − x₁))

Estimate the center from the first and middle points, then from the middle and last. As a separate check, use the first and last to define a circle and subtract the middle point’s distance from its radius.

| File | First center, Ω | Second center, Ω | Middle shortfall, Ω |
|---|---:|---:|---:|
| 1564_1 | 7.497 | 12.259 | 2.558 |
| 1640_1 | 6.929 | 10.815 | 1.898 |
| 1640_2 | 7.151 | 11.161 | 1.913 |
| 1568_1 | 11.749 | 20.736 | 4.651 |
| 1637_1 | 11.286 | 18.106 | 3.580 |
| 1637_2 | 9.510 | 15.548 | 3.155 |

## Implication for a fitted preview

The two endpoint radii agree within 10⁻⁹ Ω by construction. At the held-out point the smallest shortfall exceeds 1.89 Ω. A preview forced through the endpoints could visually conceal this disagreement if the actual middle sample were omitted.

The calculation excludes an exact real-centered circle through those three points. Other centers, narrower windows or approximate fits with a specified tolerance pose different questions. No physical mechanism is identified by this geometric check.

---

### Source and scope

Independent analysis of Sara Drvarič Talian, Martin Petit, Fabrizio Bernini, Thorben Sieling, Nicole Fleck and Robert Mitchell’s [BatCAT experimental characterization release](https://doi.org/10.5281/zenodo.21040207) (2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use LIB use-case, Full cell characterization, Full_Cells_IFPEN. In order, the six CSVs are MA-26-1564_1, 1640_1, 1640_2, 1568_1, 1637_1 and 1637_2 with the same prefix. Select rows with freq/Hz strictly positive in file order. These six spectra come from only two cell labels.
