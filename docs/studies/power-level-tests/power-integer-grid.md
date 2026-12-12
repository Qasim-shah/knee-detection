# A 0.95 multiplier uncovers an integer grid in 1,942 power readings

The DC current and voltage in charge group 2700 have a striking numerical relationship. Multiply their magnitudes and divide by 0.95. Every one of the 1,942 results lies within 0.00000031 of an integer. Most of those integers match the magnitude of the apparent-power field on the same row. Some do not.

## Find the factor without fitting the whole series

In the first 971 rows take the median of absolute DC current times voltage divided by the magnitude of P_AC. The factor rounds to 0.9500000000. Apply this factor to the remaining 971 apparent-power magnitudes and compare with absolute DC power in watts.

Of those held-out rows, 880 agree within 0.00001 W. The median absolute discrepancy is about 0.00000016 W, yet the largest is 4.75 W. For comparison, performing the same median-ratio fit within charge groups 3300 and 1000 gives zero held-out matches at that tolerance in either group.

## Test a possible alignment error

Fix the factor at 0.95 and divide each absolute DC power value by it. Compare with the absolute apparent-power column shifted by whole rows. Discard three observations from each end for every comparison so all shifts use the same 1,936 positions.

| Offset of comparison row | −3 | −2 | −1 | 0 | +1 | +2 | +3 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Matches within 0.00001 | 211 | 228 | 296 | 1753 | 299 | 230 | 216 |

A global one-row correction would discard far more matches than it recovers. For example, at populated row 31 the transformed product is approximately 2699 while that row’s P_AC magnitude is 2697.

This is a numerical dependence check. The pattern could arise during measurement, processing or export. It cannot determine which quantity was calculated first. The factor should not be interpreted as a measured efficiency. When predicting one of these columns, report whether the other two are supplied as inputs.

---

### Data

Independent calculations from Ana Catarina Foles, [lithium-ion tests at constant levels of power](https://doi.org/10.5281/zenodo.5196334), version 1.0, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Read the semicolon-separated table in five-column groups. C and D in the group label denote charge and discharge. Numeric suffixes identify the source power levels. The supplied CSV has no explicit time column. Observations are weighted by row or by the displayed state of charge as specified.
