# Maximum minus minimum gives a different ranking from average voltage range

The set summary offers three fields that look interchangeable at first glance. Subtracting minimum voltage from maximum voltage consistently gives a wider window than the reported average voltage range. Even after setting aside two conspicuous extrema, sorting by the two summaries produces different orders.

## Compare the quantities on the same rows

In Summary per Set, form X = Max. Voltage − Min. Voltage and let Y be Av. Voltage Range. Compute 1,000 × (X − Y) in mV. Include all sets from all eight cells within each experiment. All 192 differences are positive.

| Control | Rows | Smallest gap, mV | Median gap, mV | Largest gap, mV |
|---|---:|---:|---:|---:|
| Drive-cycle | 72 | 4.486 | 14.644 | 30.785 |
| Standard | 120 | 0.090 | 0.205 | 7,088.057 |

In standard cell A at set 3 the exported maximum is 9.990083 V and the minimum is −0.161261 V. Their difference is 10.151344 V while the reported average range is 3.063287 V. Set 4 repeats the same minimum. Keep these readings marked for source review.

## Test whether two unusual rows explain the disagreement

Enumerate all unordered row pairs within a control. Count a reversal if the difference between the two X values and the difference between the two Y values have opposite signs. A tie contributes no reversal. Drive-cycle gives 1,099 reversals in 2,556 pairs. Standard gives 899 in 7,140 pairs.

For a sensitivity check restrict X to at most 2 V. Only those two standard rows drop out. The remaining 118 rows still yield 781 reversals in 6,903 pairs. Small gaps can change the order when ranges are tightly clustered.

Identify the actual range statistic when comparing sets. Extrema can occur in different cycles. The set-level files alone cannot reconstruct the averaging weights or explain an unusual reading.

---

### Data and reproducibility

This is an independent secondary analysis of the [Imperial College 21700 cycling dataset](https://doi.org/10.5281/zenodo.10637534) by Niall Kirkaldy, Mohammad Amin Samieian, Gregory Offer, Monica Marinescu and Yatish Patel, version 1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [experiment descriptions](https://zenodo.org/records/10637534) and [original paper](https://doi.org/10.1016/j.jpowsour.2024.234185). Calculations and tables here are new. Cell letters are local to an experiment. Use experiments 4 and 5, the drive-cycle and standard controls. Read the per-cell Performance Summary files and, where indicated, Ageing Sets Summary → Summary per Set. The two controls have different schedules and separate cells.
