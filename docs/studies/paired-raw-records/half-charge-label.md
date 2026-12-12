# The capacity-fade label appears again in a one-hour charge

Removing the discharge used to define a capacity label can leave almost the entire answer in a later feature. In two checkup pairs a one-hour charge reproduces the workbook’s CF value to within 0.00004 percentage points. A second full discharge misses by more than 0.15 points.

## Locate the reference

In each initial and final checkup take the magnitude of the last Ah-Step value on line 17, a discharge. Multiply by 1,000 for mAh. Compute 100 times one minus the ratio of final to initial capacity. The results agree with CF to within 0.0000000001 on its published scale.

| Cell | Initial mAh | Final mAh | CF | Decline from line 38 | Decline from line 29 |
|---|---:|---:|---:|---:|---:|
| F0001 | 119.73048 | 116.40479 | 2.777651 | 2.777611 | 2.998884 |
| F0014 | 120.22428 | 117.64448 | 2.145823 | 2.145836 | 2.297766 |

The last two columns apply the same percentage formula to the final step amounts of a charge and a different discharge respectively. Use the unrounded amounts for division.

## Why does the shorter step work?

Read the last t-Step value on line 38. It is within 0.0001 hours of one hour in all four files. Doubling its delivered charge gives the earlier line 17 capacity with a discrepancy of only 0.00044 to 0.00051 mAh. A common factor of two cancels when computing percentage decline. This explains the apparent accuracy without using the cell’s voltage response.

For a benchmark intended to predict CF before the final capacity test, cut off all later records. If estimating CF during a checkup, compare a fitted model against this simple ratio and disclose the timing. The numerical dependence does not identify the cycler’s control logic or establish that any published model used this shortcut.

---

### Data and scope

Original secondary analysis of Fridolin Röder, Christian Plank, Michael A. Danzer and Srivatsan Ramasubramanian, [Degradation path indicators for lithium-ion batteries](https://doi.org/10.5281/zenodo.15755725), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use the two cells listed at 25 °C and 1.5C in extracted_degradation_metrics.xlsx, F0001 and F0014. In their ZIP archives, M0001 and M0003 are the initial and final checkups and M0002 is the ageing record. Read the table from the Time[h] header and keep source order. A run is a consecutive block with one Line and Command. Results describe this pair only.
