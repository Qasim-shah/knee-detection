# A drifting zero passes both charge totals

A one-hour synthetic record delivers exactly zero net ampere-hours and 2 Ah of absolute throughput. Both totals are correct even before correcting a current offset. At the first checkpoint the accumulated charge is still wrong by 20.83 mAh. A test that checks only the end of the record accepts the error.

## Recover the reference

Assume three independently verified zero-current checks between recording segments. Each check supplies three readings.

| Time, s | Readings, A | Median, A |
|---:|---|---:|
| 0 | 0.19, 0.20, 0.21 | +0.20 |
| 1,200 | −0.11, −0.10, −0.09 | −0.10 |
| 3,600 | 0.04, 0.05, 0.06 | +0.05 |

Accept a check when the spread is at most 0.02 A. Interpolate linearly between medians. The underlying current is constant within each interval below and the assumed drift is linear, so the offset at its midpoint is also the mean offset.

| Interval, s | Reported mean A | Offset A | Corrected A | Cumulative raw minus corrected, mAh |
|---|---:|---:|---:|---:|
| 0–600 | 2.125 | +0.125 | 2 | +20.83 |
| 600–1,200 | −2.025 | −0.025 | −2 | +16.67 |
| 1,200–2,400 | 1.9375 | −0.0625 | 2 | −4.17 |
| 2,400–3,600 | −1.9875 | +0.0125 | −2 | 0 |

Multiply each mean by duration and divide by 3,600 for Ah. The offset areas cancel independently within the two positive intervals and within the two negative intervals. This explains why both signed and absolute totals agree. Subtracting the initial offset throughout would introduce a −0.20 Ah net error.

For a failure test, change the last reading at 1,200 seconds to +0.21 A. The median stays fixed but the spread becomes 0.32 A. Reject the reference. A sample at 3,900 seconds would also lack a bracketing check. Without independently known zero periods, the calculation cannot distinguish a sensor offset from a real low current.

---

### Reproduction note

Original synthetic benchmark for [Battery Knee Lab](../../data_dictionary.md). Every input and assumption needed for the calculation appears above. The numbers are constructed test cases, with no measurements from a vehicle or laboratory and no operating recommendation.
