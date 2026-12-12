# What one extra observation buys when downsampling a pulse

The archive describes one-second logging. A closer look at the discharge records reveals 31 timestamps over each complete three-second pulse. Collapsing that grid to four integer seconds makes the reconstructed energy exceed the tester’s total on every one of 429 comparisons. Retaining the sample at 0.1 s cuts the mean absolute percentage discrepancy by almost a factor of ten.

| Samples and rule | Median signed difference | Mean absolute difference | Signed extremes |
|---|---:|---:|---:|
| Every 0.1 s, trapezoids | +0.016% | 0.018% | −0.047 to +0.068% |
| Integer seconds, trapezoids | +1.806% | 1.990% | +0.618 to +5.631% |
| Integer seconds plus 0.1 s, trapezoids | +0.095% | 0.204% | +0.019 to +0.820% |
| Integer seconds, right rectangles | −0.644% | 0.730% | −1.890 to −0.409% |

## Reproduction

Select the full three-second CC DChg rows of Step ID 2 across files 1–15. Join each to record by file, Cycle ID and Step ID. Check that the final energy in record equals the step value in Wh. For each adjacent pair of retained times average the two values of minus voltage times signed current, multiply by elapsed seconds and divide by 3600. The rectangle check uses just the later power in each one-second interval. Evaluate 100 × (reconstruction / exported Wh − 1) per pulse, then pool pulses equally.

## Why the sign changes

The initial power exceeds the reading 0.1 s later by a median 214.69 W. Drawing a straight line from time zero to one second spreads much of that transition across an interval ten times as long. The rectangle alternative discards the high edge altogether and undershoots throughout. Preserving the first interval explicitly addresses the largest abrupt change without retaining all the intermediate samples.

The export provides an internal consistency target. The readings and accumulated energy share a tester and may share errors. The sampling experiment gives no information about variation within the first tenth of a second, and long sequences contribute more observations. For compressed files, identify the active step before thinning rows and retain the measured timestamps.

---

### Source and scope

Independent calculations on Tomáš Finsterle, Jan Kasper, Šárka Paušová and Karel Bouzek’s [pulse-discharge records](https://doi.org/10.5281/zenodo.17459188) (2025, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). File numbers refer to the integer after D_000 in the version 1 export. Temperatures are the source labels unless specifically identified as readings. These results describe the archived sequences only.
