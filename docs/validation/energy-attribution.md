# Which cycles paid for the post-knee energy total?

A report labels 0.0332 kWh as energy after a knee at cycle 2. The run has only five recorded discharges. Use a second accounting method to decide whether the label fits.

## Keep two ledgers

Assume a fixed nominal voltage of 4 V. Treat each smoothed capacity as one complete discharge. The resulting energy is a nominal estimate. No time-resolved power measurements are available.

| Cycle | Capacity, Ah | Estimate, Wh | Running total, Wh |
|---|---:|---:|---:|
| 0 | 2.0 | 8.0 | 8.0 |
| 1 | 1.9 | 7.6 | 15.6 |
| 2 | 1.8 | 7.2 | 22.8 |
| 3 | 1.5 | 6.0 | 28.8 |
| 4 | 1.1 | 4.4 | 33.2 |

Cover the last column. Add the rows at or beyond cycle 2. Now cover the row energies and obtain the same answer by subtracting cumulative values.

The direct sum is **17.6 Wh**. Subtracting the last total strictly before the knee gives 33.2 − 15.6 = 17.6 Wh, or **0.0176 kWh**. Excluding the knee discharge gives a third answer, 33.2 − 22.8 = **10.4 Wh**.

## Locate the accounting error

Selecting rows 2 through 4 shortens the table but leaves its last running total unchanged. The linked KPI calculation takes the final cumulative value on the selected rows. For this input that retrieves the full **33.2 Wh**, including 15.6 Wh earned before the boundary.

A useful regression test moves the knee through all observed cycles. Inclusive totals must read 33.2, 25.2, 17.6, 10.4 and 4.4 Wh. Each adjacent difference returns precisely the discharge just excluded. A test with the knee fixed at the first row would pass even with the lifetime total.

## Reporting rule

Keep lifetime energy and energy from the knee in separate fields. Specify whether the boundary discharge counts. With no known knee, leave the conditional amount unavailable. With missing discharges, label the sum as observed coverage and report the gaps.

---

Battery Knee Lab · Synthetic reference case for [compute\_group\_kpis](https://github.com/Qasim-shah/knee-detection/blob/20598a581599a73e2ccd20c78ca507eb16a91477/src/bkl/features.py#L60). All values are invented for this check.
