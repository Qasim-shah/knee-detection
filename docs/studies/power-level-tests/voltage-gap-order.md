# Six median voltage gaps line up, but four charge states break the order

Across six power labels the median difference between charge and discharge voltage increases from 0.427 V to 1.993 V. A fit constrained to that order at every state of charge would suppress a localized reversal between the first two levels. It appears in four adjacent bins and survives a change in the within-bin summary.

## Align the displayed state

The common integer state-of-charge range is 21 through 90 inclusive. Do not align groups by row. Within each direction and level take the median measured DC voltage at each state. Subtract discharge from charge at the same label and state. Each level now has seventy differences, weighted equally in the table.

| Source level | Minimum gap, V | Median gap, V | Maximum gap, V |
|---|---:|---:|---:|
| 330 | 0.159 | 0.427 | 0.635 |
| 660 | 0.315 | 0.550 | 0.620 |
| 1000 | 0.492 | 0.725 | 0.827 |
| 1650 | 0.708 | 0.954 | 1.036 |
| 2700 | 1.163 | 1.588 | 1.785 |
| 3300 | 1.790 | 1.993 | 2.175 |

## Locate the counterexamples

For each adjacent pair subtract the lower level’s gap from the higher level’s. Only four of 350 comparisons are negative. All occur between 330 and 660, at displayed states 59, 60, 61 and 62. The differences are −39.35, −64.67, −54.90 and −2.70 mV. At every state the gap at 1000 exceeds the gap at 660 by at least 80 mV.

Using means instead of medians within each direction preserves all four reversals and adds state 58. Report both the robust interior of that interval and the sensitivity of its boundary.

These comparisons condition on rounded state labels. Different temperature histories, currents and states within a bin remain possible. The local exception cannot establish a causal effect of power. It does give four concrete points to inspect before imposing a monotonic constraint.

---

### Data

Independent calculations from Ana Catarina Foles, [lithium-ion tests at constant levels of power](https://doi.org/10.5281/zenodo.5196334), version 1.0, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Read the semicolon-separated table in five-column groups. C and D in the group label denote charge and discharge. Numeric suffixes identify the source power levels. The supplied CSV has no explicit time column. Observations are weighted by row or by the displayed state of charge as specified.
