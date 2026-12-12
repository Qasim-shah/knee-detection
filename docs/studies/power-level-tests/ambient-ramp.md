# A 1,682-step arithmetic sequence dominates an ambient mean

In the discharge group labeled 330, the ambient field ends at 1695.753 °C. Its last 1,682 changes are all exactly one degree to the precision of the file. Searching for unusually large individual jumps misses the structure. A larger one-step change occurs thousands of rows earlier.

## Find the beginning without a temperature cutoff

Number the 13,561 populated observations from one. Compute each successive difference in Ta_D_330. Mark values within 10⁻⁸ °C of +1. Scan backward from the last row until that condition fails. Row 11,878 reads 13.728 and row 11,879 reads 13.753. Starting at the latter value, adding the row offset reproduces every remaining value within 10⁻¹² °C.

The same difference test finds no qualifying increment in the other eleven groups’ fifth fields. Within the affected series the largest isolated absolute step is 1.165 °C at row 5,849. A detector looking only for the largest jump would point to the wrong region.

## Compare summaries with a visible exclusion rule

| Rows included | Mean ambient reading |
|---|---:|
| All 13,561 | 123.679 °C |
| Through 11,879, retaining the anchor | 20.093 °C |
| Through 11,878, excluding the anchor | 20.093 °C |

The full-series median is 21.846 °C. A cutoff above 100 °C would flag only 1,596 values and leave 86 increments of the sequence in the accepted data. Checking differences catches the pattern earlier without using an absolute temperature limit.

Keep the ambient field flagged from the first unit increment. The state-of-charge column is already at 30 there and later reaches 20. Deleting entire rows would remove electrical evidence near the end of discharge. The arithmetic match cannot establish how the sequence arose or recover the missing ambient measurements.

---

### Data

Independent calculations from Ana Catarina Foles, [lithium-ion tests at constant levels of power](https://doi.org/10.5281/zenodo.5196334), version 1.0, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Read the semicolon-separated table in five-column groups. C and D in the group label denote charge and discharge. Numeric suffixes identify the source power levels. The supplied CSV has no explicit time column. Observations are weighted by row or by the displayed state of charge as specified.
