# How old is the resistance beside the final capacity?

A cell report shows 84% retention and a resistance increase of 3 mΩ on the same line. An analyst plans to plot the two as a final-cycle pair. Check whether the observations support that pairing.

## Recreate the report

The table uses smoothed discharge capacities and separate resistance measurements. All available resistance tests share a protocol. The first capacity test precedes the first resistance test.

| Cycle | Capacity, Ah | Resistance, mΩ |
|---|---:|---:|
| 0 | 2.00 | — |
| 10 | 1.98 | 40 |
| 40 | 1.92 | 42 |
| 70 | 1.84 | 43 |
| 95 | 1.72 | — |
| 100 | 1.68 | — |

The latest capacity divided by the first gives 84%. Subtracting the first valid resistance from the last gives 43 − 40 = **3 mΩ**, a change over cycles 10 to 70. The endpoint is **30 cycles old** at the capacity cutoff. The two baselines also have different dates.

## Choose the pairing before looking at the trend

For this exercise, require a resistance measurement on or before the requested cycle and no more than 10 cycles old. At cycle 100, the pair fails. A latest-known value can still appear in the report with its measurement cycle and age.

If the scientific question requires a common interval, restrict both channels to cycles 10 and 70. Resistance rises by **7.5%**. Capacity retention over that same interval becomes 1.84 / 1.98 = **92.93%**. Neither percentage describes the last 30 cycles.

## Test both edges

Supply an extra 46 mΩ reading at cycle 90. The age is exactly 10, so the pair now qualifies and the change from the original resistance baseline is 6 mΩ. Move that reading to cycle 101 instead. An unrestricted nearest-neighbor search would select it, leaking a future measurement into cycle 100. A backward-only search returns cycle 70 and fails the age test again.

Expose the two source cycles and the allowed age in every matched export. An empty pair should remain distinguishable from a measured change of zero.

---

Battery Knee Lab · Synthetic reference case for [compute\_group\_kpis](https://github.com/Qasim-shah/knee-detection/blob/20598a581599a73e2ccd20c78ca507eb16a91477/src/bkl/features.py#L60). All values are invented for this check.
