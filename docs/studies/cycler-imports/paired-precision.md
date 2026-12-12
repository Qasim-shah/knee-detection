# Rounding a current column adds 13% to calculated throughput

Two exports of the same Landt experiment have matching row numbers, cycle and step identifiers, elapsed times and zero-current counts. Yet one gives **12.1921 mAh** of absolute current throughput and the other **10.7891 mAh** under exactly the same calculation. Rounding the more detailed current column reproduces the entire difference.

## Establish the pairing

Use the two SINTEF LiGrR2032 Landt files dated April 30, 2024. Start the CSV at its channel_index header and the tab-delimited text at Rec#. Compare the first three fields in source order. The CSV field named channel_index agrees row for row with the text record number. All 25,162 elapsed times also agree numerically.

The two tables classify the same 15,864 discharge, 6,417 charge and 2,881 rest rows. Pair current_A with Amps. Rounding the latter to four decimal places in amperes gives the former on every row. The largest difference is just 23.145 µA.

## Integrate on a shared time grid

For each adjacent pair multiply the average of the two absolute currents in amperes by the elapsed seconds. Sum and divide by 3.6 to obtain mAh. Repeat with signed currents. For a separate check, weight each absolute sample by half the sum of its two neighboring time gaps, using zero for a missing outer gap.

| Export | Distinct currents | Zero readings | Absolute mAh | Signed mAh |
|---|---:|---:|---:|---:|
| Text | 280 | 2,881 | 10.7891 | −4.4826 |
| CSV | 3 | 2,881 | 12.1921 | −5.0654 |

The CSV preserves only −0.0002, zero and +0.0002 A. Taking magnitudes prevents the opposite signs from cancelling the effect of rounding. Dividing the two absolute totals gives a 13.003% increase.

For this fixture, retain the detailed current column and record the chosen precision before aggregating. The comparison isolates the effect of representation under a specified numerical rule. Extra decimal places alone do not establish calibration accuracy, and both integrations approximate what happened between samples.

---

### Data and attribution

Original secondary analysis of Simon Clark, Julian Tolchard, Dennis Kopljar, Christina Schmitt and Elias Barbers, [Battery Datasets for Testing Data Pipelines and Workflow Automation](https://doi.org/10.5281/zenodo.18986774), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The authors intentionally included some problematic exports. The calculations here measure consequences for specific files. They do not characterize other instruments or software versions.
