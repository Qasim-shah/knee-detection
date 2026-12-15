# Which twenty-row slope points the wrong way less often?

A dashboard has twenty observations available and must display a trend arrow. Should the arrow follow the endpoints or a line through all twenty readings? I checked both against the direction of the next block. The benefit of fitting a line is concentrated in two groups.

## Score an arrow before looking ahead

Take disjoint blocks of 40 rows from the beginning of each file and drop any short remainder. In the first half compare row 20 minus row 1 with the least-squares slope against position. Equivalently, weight reading i by 2i − 21 for i from 1 through 20 and sum. The sign gives the line’s direction because the omitted divisor is positive.

For the target subtract the median of rows 21–25 from the median of rows 36–40. Call a miss only when estimate and target have opposite signs. A zero on either side yields no directional contradiction. Opposite estimates counts disagreements in sign between the two arrows. Three endpoint arrows abstain, two in 2C and one in R2.5. No fitted slope is zero.

| Group | Blocks | Opposite estimates | Endpoint misses | Line misses | Flat targets |
|---|---:|---:|---:|---:|---:|
| 2C | 73 | 0 | 5 | 6 | 4 |
| 3C | 79 | 1 | 1 | 2 | 0 |
| R2.5 | 108 | 16 | 30 | 14 | 2 |
| R3 | 111 | 3 | 16 | 17 | 0 |
| RW | 35 | 0 | 4 | 4 | 0 |
| Sim_satellite | 149 | 8 | 35 | 29 | 0 |

In R2.5, the fitted line cuts contradictory arrows from 30 to 14 in 108 blocks. The two estimates themselves oppose each other 16 times. A single endpoint has much more influence on the first rule than on the weighted sum. In 2C, 3C and R3 the fitted rule instead adds one miss apiece.

For an implementation test, feed a level sequence through both rules and demand a neutral arrow within numerical tolerance. For scoring, display abstentions separately. A permanently neutral rule would score zero contradictions while conveying no direction.

This comparison pools blocks within each group. A longer file contributes more opportunities. The counts do not measure the chance of success for a newly sampled cell.

---

### Data and scope

Fujin Wang’s [XJTU data](https://doi.org/10.5281/zenodo.10963339) and the authors’ [pinned feature export](https://github.com/wang-fujin/PINN4SOH/tree/cc3cc5053caf38f04e0665f7f88cb109144d035e/data/XJTU%20data). Use the capacity column of all 55 CSVs, treating each file as a separate history and its prefix as the group. Number data rows from one. Row distances describe the export, which lacks a physical cycle index. Capacity is read in Ah. Original secondary analysis and new tables. Source data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
