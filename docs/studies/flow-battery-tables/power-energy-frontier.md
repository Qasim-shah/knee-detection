# Two flow-battery sweeps lose both energy and power at the highest current

In fourteen of sixteen comparable sweeps, every measured current offers some tradeoff between discharge energy and power density. In two AQDS BQDS tests the final current block has both lower mean discharge energy and lower mean power density than the preceding block. The evidence for that joint decline differs sharply between the two.

## Construct the comparison

Require 25 cycle rows arranged as five current blocks of five rows. Exclude VFB tests 7 and 10 because of repeated entries and inconsistent current arithmetic. This leaves five VFB, four AQDS BQDS and seven MV TEMPOL sweeps.

For each block average AD in Wh and AL in mW/cm² over all five rows. Mark a block as dominated if another in the same sweep has at least as much of both quantities and strictly more of one. Independently, at each observed power level find the highest energy among blocks reaching that power. Both methods keep the same 78 of 80 blocks.

| AQDS BQDS test | Current, A | Mean energy, Wh | Mean power, mW/cm² |
|---|---:|---:|---:|
| 1 | 1.0 | 0.0123 | 4.3073 |
| 1 | 1.5 | 0.0010 | 1.9251 |
| 4 | 0.4 | 0.0624 | 2.9677 |
| 4 | 0.5 | 0.0302 | 2.6768 |

## Replace means with individual observations

Compare every cycle in the penultimate block with every cycle in the last. In test 1 the earlier block wins on both metrics in all 25 comparisons. In test 4 it does so in just 12. Dropping the first cycle of each block leaves both mean orderings intact, including the narrower test 4 power comparison of 2.902 versus 2.799 mW/cm².

Current changes with test order. Differences can include changes in the device during the sweep. The 25 comparisons reuse ten observations and cannot support a probability estimate. This frontier describes the reported electrical quantities and excludes auxiliary power.

---

### Data and notation

Independent analysis of Daniel Gerlach, Rabin Siva Dev, Ganzorig Davaasuren, Katharina Bischof, Chloe Le Boulch and Jens Noack’s [SONAR laboratory flow-battery data](https://doi.org/10.5281/zenodo.10926884), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use the three 2024.02.20 workbooks and accompanying column guide. A test here starts whenever column B returns to 1, numbered within each workbook in sheet order. A current block starts at a numeric entry in I. Tests need not be independent devices.
