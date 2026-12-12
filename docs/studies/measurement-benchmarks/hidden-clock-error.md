# A logger passes every synchronization check and misses a pulse by 120 ms

A pulse starts at device time 450 seconds. The reference clock must locate it within 50 milliseconds. Three calibration markers and two independent checks all agree exactly with a linear conversion. Can the converted pulse still miss the target?

## Fit the clock

Use the following synthetic markers. Fit reference time as a straight line in device time using only the three calibration rows. Keep the two test markers separate.

| Device seconds | Reference seconds | Role |
|---:|---:|---|
| 0 | 1.800 | Fit |
| 300 | 301.725 | Check |
| 600 | 601.650 | Fit |
| 900 | 901.575 | Check |
| 1,200 | 1,201.500 | Fit |

The conversion is 1.8 + 0.99975 times device time, a slope difference of −250 parts per million. All five residuals are zero. The converted pulse time is 451.6875 seconds. Leave a separate event at device time 1,250 unmapped because it lies beyond the fit interval.

## Construct another clock that fits

Add a temporary error starting at zero at device second 300. Increase it by 0.0008 seconds per second through second 450, then decrease it at the same rate through second 600. Use zero elsewhere. Even on the decreasing segment, the new clock advances by 0.99895 seconds per device second.

Every supplied marker is unchanged. The pulse now occurs at 451.8075 seconds. A new check placed at 450 exposes the 120 ms residual and fails the conversion.

## Design a spacing check

Suppose a separate specification actually guarantees an absolute residual slope no greater than 0.0008 seconds per second, with exact agreement at markers. Between two markers separated by D seconds, every location is within D/2 of one marker. The largest possible error is therefore 0.0008 × D/2. Keeping it within 0.05 seconds requires spacing no greater than **125 seconds** for a worst-case guarantee.

The triangular construction attains the bound. Without an independent slope limit, adding a few check markers alone cannot certify all intermediate times.

---

### Reproduction note

Original synthetic benchmark for [Battery Knee Lab](../../data_dictionary.md). Every input and assumption needed for the calculation appears above. The numbers are constructed test cases, with no measurements from a vehicle or laboratory and no operating recommendation.
