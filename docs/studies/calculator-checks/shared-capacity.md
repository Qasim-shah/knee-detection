# A capacity error cannot take two values in the same trace

A synthetic charge estimate starts at 60%. Current is +20 A for 15 minutes, then −10 A for 30 minutes. The nominal charges cancel. An interval calculation done one leg at a time gives a final range more than three times as wide as the range consistent with a single shared capacity.

## State what stays fixed

Positive current means discharge. Let the true current equal the displayed current plus an unknown constant offset e between −1 and +1 A. Use one unknown capacity Q between 40 and 60 Ah throughout, with nominal value 50 Ah. Ignore efficiency losses. A segment of duration h hours changes the estimate by −100 × current × h / Q percentage points.

The first leg moves (20 + e)/4 Ah and the second moves (−10 + e)/2 Ah. Their sum is 0.75e Ah, giving the final estimate

**60 − 75e/Q percent.**

The lowest endpoint uses e = +1 and Q = 40. The highest uses e = −1 and Q = 40. Both are achievable, giving **58.125% to 61.875%**. Checking all 441 combinations of integer capacities and offsets in tenths of an ampere reproduces the bounds.

## Where interval addition loses information

Calculate the extremes separately for each leg with all four offset and capacity corners.

| Contribution | Lowest change, points | Highest change, points |
|---|---:|---:|
| First 15 minutes | −13.125 | −7.917 |
| Next 30 minutes | +7.500 | +13.750 |

Adding separate extremes to 60 gives 54.375% to 65.833%. The low endpoint combines a first-leg capacity of 40 Ah with a second-leg capacity of 60 Ah. The high endpoint makes the reverse switch. Neither describes the stipulated trace.

When multiple readings share a capacity estimate, carry that same value through the calculation before taking extremes. The narrower range is conditional on the stated model. A changed reference capacity, varying bias or uncertain initial charge would require its own analysis.

---

### Reproduction note

Original synthetic benchmark for [Battery Knee Lab](../../data_dictionary.md). Every input and assumption needed for the calculation appears above. The numbers are constructed test cases, with no measurements from a vehicle or laboratory and no operating recommendation.
