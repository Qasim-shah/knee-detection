# A recharge inside one workbook reverses the pulse-count ranking

Which 25 °C record has the most complete pulses from its starting condition? Sorting by the number of discharge rows gives file 10 a large lead. Reading the event sequence puts it last. The difference survives a change from counting pulses to summing measured energy.

| File and source label | All discharge rows | Before recharge | Full 3 s pulses before recharge | Energy in full pulses, Wh |
|---|---:|---:|---:|---:|
| 5 · sodium 16.0 V | 54 | 54 | 53 | 96.7013 |
| 10 · sodium 14.4 V | 90 | 40 | 36 | 61.3750 |
| 15 · lead-acid 14.4 V | 60 | 60 | 48 | 78.6272 |

## Reconstruct one observation

In the step sheet, walk down the rows in acquisition order and close the first sequence before the first CC Chg or CCCV Chg. Within this interval count CC DChg rows whose Step Time equals 00:00:03.000. Sum column I only for those rows. Independently select discharge rows with Step ID 2 and stop at the first short discharge. Across all fifteen workbooks the two selections agree on 429 full pulses.

The break in file 10 is consequential. Following 40 attempts, the log includes a charge, rest and another charge ending at 16.0007 V, before another 50 discharges with Step ID 10. Simply summing discharge energy throughout that file gives 157.0263 Wh. Restricting the sum to its first sequence gives 63.7264 Wh including the four short attempts. Dropping just the short rows would still leave a second starting condition in the analysis.

## Choose the quantity before sorting

File 15 shows a separate problem with a row count. Twelve short attempts follow its 48 complete ones. Combined duration in the first sequence divided by three gives 52.957 pulse equivalents. That is useful for comparing exposure time, but none of the fragments makes another uninterrupted three-second observation.

For an endurance table retain the run boundary, completion count and short tail separately. The numerical ordering here describes one file per label. It cannot distinguish differences in initial state, protocol and hardware, or establish performance in a vehicle.

---

### Source and scope

Independent calculations on Tomáš Finsterle, Jan Kasper, Šárka Paušová and Karel Bouzek’s [pulse-discharge records](https://doi.org/10.5281/zenodo.17459188) (2025, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). File numbers refer to the integer after D_000 in the version 1 export. Temperatures are the source labels unless specifically identified as readings. These results describe the archived sequences only.
