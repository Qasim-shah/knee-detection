# The last five intervals take 62% of a frequency sweep

Each of these six impedance tables contains 61 positive-frequency rows. A plot indexed by row makes the last five steps appear to occupy one twelfth of the record. On the exported clock they account for most of the time between its first and last frequency readings.

## Count the intervals that are actually observed

Keep file order and take differences of consecutive time/s values. Sum the last five differences and divide by the sum of all 60. Verify the numerator separately by subtracting the sixth timestamp from the end from the final timestamp.

| File | Full span, s | Last five intervals, s | Share |
|---|---:|---:|---:|
| 1564_1 | 1669.75 | 1032.05 | 61.81% |
| 1640_1 | 1672.05 | 1032.05 | 61.72% |
| 1640_2 | 1671.44 | 1032.03 | 61.74% |
| 1568_1 | 1664.39 | 1032.05 | 62.01% |
| 1637_1 | 1664.49 | 1032.06 | 62.00% |
| 1637_2 | 1666.51 | 1032.06 | 61.93% |

## Where a simple timing model works

For each interval use the frequency f of the arriving row. Test a duration estimate of three periods, 3/f seconds. Divide the absolute prediction error by the observed interval. Across the last eight intervals of each file the worst error is below 7.8%. For example, the last interval in 1564_1 is 310.916 seconds and contains the equivalent of 2.896 periods at 0.00931323 Hz.

At the first eight intervals the relative error exceeds 99% throughout. Extrapolating the tail rule to the whole sweep fails even though all files share the same pattern. Keep an elapsed-time axis alongside the frequency grid when comparing event timing. Timestamp differences include any unreported delays and exclude time preceding the first recorded point. They do not establish a hardware integration setting.

---

### Source and scope

Independent analysis of Sara Drvarič Talian, Martin Petit, Fabrizio Bernini, Thorben Sieling, Nicole Fleck and Robert Mitchell’s [BatCAT experimental characterization release](https://doi.org/10.5281/zenodo.21040207) (2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use LIB use-case, Full cell characterization, Full_Cells_IFPEN. In order, the six CSVs are MA-26-1564_1, 1640_1, 1640_2, 1568_1, 1637_1 and 1637_2 with the same prefix. Select rows with freq/Hz strictly positive in file order. These six spectra come from only two cell labels.
