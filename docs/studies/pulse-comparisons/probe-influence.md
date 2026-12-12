# One temperature column changes its role across eight runs

The fourth of six temperature columns shows the smallest increase in seven sodium-ion sequences. Removing it from every file would introduce a bias in the opposite direction in the eighth. A simple influence table makes the exception visible before any sensor is excluded.

## Compare equal exposure

Take the first fourteen complete Step ID 2 discharges in each sodium record that has that many. Fourteen is the shortest available complete run among the eight retained records. At the start of pulse 14 subtract the start of pulse 1 separately in step columns L through Q. Label those six positions 1–6. No calibration across sensors is applied.

| File | Change in position 4, °C | Median change of other five, °C | Effect of omitting 4 on mean change, °C |
|---|---:|---:|---:|
| 2 | 0.6 | 10.3 | +1.64 |
| 3 | 0.5 | 8.6 | +1.37 |
| 4 | 0.2 | 6.4 | +1.01 |
| 5 | 0.5 | 5.1 | +0.74 |
| 7 | 0.0 | 6.6 | +1.12 |
| 8 | 0.4 | 8.9 | +1.39 |
| 9 | 0.4 | 7.4 | +1.16 |
| 10 | 6.3 | 5.9 | −0.08 |

The last column uses the five-column **mean** minus the original six-column mean. The middle statistic deliberately uses a median to describe a typical comparison channel. In file 10 the range of all six changes is just 1.3 °C. It reaches 10.6 °C in file 2.

## Does the exception persist?

Extend each window to the start of that run’s last full pulse. Position 4 now changes by 8.7 °C in file 10, the largest of its six changes. Elsewhere its increase stays between 0 and 0.9 °C. The unequal endpoints serve as a sensitivity check only.

Retain column order and publish the six changes alongside any mean. The export alone does not establish whether a channel measures a different location, reflects a changed setup or has a measurement problem. These are repeated readings within a pack. Treating them as six independent pack trials would overstate the evidence.

---

### Source and scope

Independent calculations on Tomáš Finsterle, Jan Kasper, Šárka Paušová and Karel Bouzek’s [pulse-discharge records](https://doi.org/10.5281/zenodo.17459188) (2025, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). File numbers refer to the integer after D_000 in the version 1 export. Temperatures are the source labels unless specifically identified as readings. These results describe the archived sequences only.
