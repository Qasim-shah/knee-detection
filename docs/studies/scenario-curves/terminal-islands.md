# Only five of twenty-four scenario curves document an uninterrupted crossing of 80

The workbook describes trajectories toward a level of 80. A search for any numerical entry at or below that value flags seven curves. Requiring continuous 100-cycle spacing from the beginning leaves **five**. Four isolated worksheet entries explain the difference.

## Find the actual series

On each sheet locate the row whose Cycles field first equals zero. The previous row gives case identifiers 1 through 12 in columns B through M. The source description mentions C through M, which would leave out case 1. Locate by identifier because the two header blocks also have different heights.

For every case, read from cycle zero and stop the continuous series at the first missing expected value. Retain any subsequent numerical entries separately. The first sheet contains the following exceptions.

| BAT-1 case | Last continuous cycle | Last continuous value | Later cycles with value 1 |
|---|---:|---:|---|
| 5 | 4,200 | 80.877 | 7,100 |
| 6 | 4,100 | 79.785 | 4,400 and 4,500 |
| 9 | 2,900 | 80.681 | 3,400 |

Checking the worksheet XML directly confirms numeric ones at F84, G57, G58 and J47. These are actual stored values. The archive provides insufficient context to decide whether they represent observations or other annotations.

## Test the impact on labels

The continuous histories that reach 80 or lower are BAT-1 cases 6 and 12 and BAT-2 cases 3, 11 and 12. Case 6 has already qualified before its gap. Cases 5 and 9 would newly qualify only by accepting the disconnected entries. At thresholds of 85 and 90, all 24 curves qualify before any gap.

Retain the original entries for review and avoid silently interpolating across the breaks. For the remaining 19 curves the final continuous observation is a follow-up limit. Treating it as an observed crossing would substitute the recording endpoint for the event of interest.

---

### Data and scope

Original secondary analysis of Ali Eltamaly, [degradation results under different operating conditions](https://doi.org/10.5281/zenodo.20349271), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use both Riyadh sheets in data repository.xlsx. The worksheet’s Cycles column supplies the horizontal coordinate. The reported series begin at 100. Treat them as published scenario curves. The record does not establish independent physical replicates or provide enough detail to validate how the values were generated.
