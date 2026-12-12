# Equal frequency grids can leave zero voltage-matched pairs

All six spectra have 61 positive frequencies. For one cell label, pairing them by exact frequency gives three complete comparisons. Add a requirement that the accompanying Ecell values differ by less than 20 mV and all three comparisons lose every row.

## Match before summarizing

Use the first three files for CEL-26-399 and the final three for CEL-26-401. Restrict comparisons to the same label. Verify the ordered frequency vectors are identical for each pair of files. At each frequency compute 1,000 times the absolute difference in Ecell/V. Count values strictly below each threshold, using the unrounded numbers.

| File pair | Median gap, mV | Under 5 | Under 10 | Under 20 | Under 50 |
|---|---:|---:|---:|---:|---:|
| 1564_1 and 1640_1 | 17.61 | 2 | 5 | 50 | 61 |
| 1564_1 and 1640_2 | 19.85 | 8 | 14 | 32 | 61 |
| 1640_1 and 1640_2 | 9.41 | 18 | 32 | 57 | 61 |
| 1568_1 and 1637_1 | 34.66 | 0 | 0 | 0 | 58 |
| 1568_1 and 1637_2 | 431.87 | 0 | 0 | 0 | 0 |
| 1637_1 and 1637_2 | 467.00 | 0 | 0 | 0 | 0 |

## Why comparing ranges can be optimistic

For 1568_1 and 1637_1 the nearest endpoints of the two overall voltage ranges are separated by only 11.068 mV. That bound could suggest some 20 mV pairs. The smallest difference at the **same frequency** is 22.450 mV. The endpoints giving the smaller gap cannot be paired under the frequency constraint.

Specify the acceptable deviation before looking at impedance differences and report coverage beside the estimate. These thresholds are illustrative. Similar voltage alone cannot establish matching charge state, temperature or preceding history.

---

### Source and scope

Independent analysis of Sara Drvarič Talian, Martin Petit, Fabrizio Bernini, Thorben Sieling, Nicole Fleck and Robert Mitchell’s [BatCAT experimental characterization release](https://doi.org/10.5281/zenodo.21040207) (2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use LIB use-case, Full cell characterization, Full_Cells_IFPEN. In order, the six CSVs are MA-26-1564_1, 1640_1, 1640_2, 1568_1, 1637_1 and 1637_2 with the same prefix. Select rows with freq/Hz strictly positive in file order. These six spectra come from only two cell labels.
