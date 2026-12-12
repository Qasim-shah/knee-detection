# A throughput column falls on more than half its intervals

The Energy_Throughput feature in MCU6 reaches 130.47 and ends near −30.41. A cumulative measure of absolute exchange could never decrease. Reconstructing each increment shows what the field actually preserves and how to recover a different summary from the same samples.

## Test the sign and timestamp together

For every adjacent pair of rows compute the change in Energy_Throughput. Compare it with P from the arriving row multiplied by the difference in Time expressed in seconds. Across both files the maximum absolute discrepancy is below 10⁻⁹. This uses a right-endpoint sum and excludes any interval before the first row.

Calculate two totals. Sum the increments with their signs to recover the endpoint difference. Then sum their magnitudes and compare with the sum of absolute power times elapsed seconds.

| Report | Intervals with a decrease | Signed change | Absolute exchange |
|---|---:|---:|---:|
| MCU6 | 60,526 of 109,994 | −30.40897 | 292.78002 |
| MCU4 | 55,006 of 109,993 | −31.50655 | 293.58004 |

Taking the absolute value of the final balance would preserve only about a tenth of the accumulated movement. The numbers are in exported power units times seconds. A conversion to Wh would require confirming the power unit first.

## Why a similar final sum can hide a poor reconstruction

Assume every row is exactly one millisecond after its predecessor. For MCU6 the resulting signed change is −30.40789, close to the timestamp result. But multiplying each actual feature increment by 1,000 and comparing with P gives a worst discrepancy of 16.18815. MCU4, with uniform milliseconds, has a worst discrepancy below 2 × 10⁻¹¹ on that check.

Keep both signed and absolute summaries with an explicit time rule. Neither one measures efficiency by itself, and the absolute exchange between sampled endpoints may miss reversals inside an interval.

---

### Source and scope

Original analysis of Sahar Qaadan, Alexander Popp, Utz Spaeth, Myrel Tiemann and Benedikt Schmuelling’s [engineered HPPC data](https://doi.org/10.5281/zenodo.13730404) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Select Batch33, the Samsung INR21700-50E CSVs labeled MCU6 at 09.50.59 and MCU4 at 09.50.57 on 22 March 2024. Preserve file order. The tests describe these two processed files only, using the original numeric scales.
