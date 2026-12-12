# The same state of charge reads 0.8% and 80%

An archive is processed once as a single table and once in daily partitions. A reviewer notices an extra high-charge observation after partitioning. Every timestamp matches. Trace the discrepancy back to the unit decision.

## A split that changes the scale

The synthetic instrument explicitly exports **percent**. All four values describe a single channel. Assess unit conversion before any time aggregation.

| Reading | Partition | Number in the file | Correct percent |
|---|---|---:|---:|
| 1 | A | 0.4 | 0.4 |
| 2 | A | 0.8 | 0.8 |
| 3 | B | 1.2 | 1.2 |
| 4 | B | 2.0 | 2.0 |

The normalization rule multiplies by 100 if the maximum of the supplied column is at most 1. The entire file has maximum 2.0. The four numbers pass through unchanged and their mean is **1.1%**.

Read the two halves separately. A becomes 40 and 80. B stays at 1.2 and 2.0. The concatenated mean becomes **30.8%**. A count of values at or above 80% moves from zero to one. Every converted value is still between zero and 100, so a range check alone misses the mistake.

## Prove that the values cannot settle it

Give partition A to a second instrument whose documented unit is a fraction of full scale. The same numbers should now yield **40% and 80%**. No function of those two numbers alone can always satisfy both instruments.

## A practical import contract

Attach the source unit to the channel before splitting. Convert once to a declared output unit, preserve the original values and verify that every possible partition boundary yields the same normalized series. Here the three single cuts all reproduce the original four percentages under the declared percent contract.

If the unit is missing and both interpretations are possible, quarantine the channel for metadata review. A plausible maximum is useful for finding inconsistencies. It cannot supply the missing contract.

---

Battery Knee Lab · Synthetic reference case for [normalize\_common\_schema](https://github.com/Qasim-shah/knee-detection/blob/20598a581599a73e2ccd20c78ca507eb16a91477/src/bkl/training_pipeline.py#L180). All values are invented for this check.
