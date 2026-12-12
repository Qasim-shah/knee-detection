# A cell gains capacity only on the report

A ranking puts cell A first, even though it delivers less charge at the comparison cycle. The lab wants to compare retention relative to a common qualification test. One qualification result is missing. How far can the ranking be trusted?

## Rebuild the two reports

Use the following capacities in Ah as the input to the feature calculation, with smoothing already complete. Both cells have a nominal rating of 2.00 Ah. A dash indicates an unavailable observation.

| Cell | Qualification, cycle 0 | Cycle 1 | Cycle 2 | Cycle 100 |
|---|---:|---:|---:|---:|
| A | — | 1.60 | 1.98 | 1.76 |
| B | 2.00 | 1.99 | 1.98 | 1.80 |

Divide the final capacity by the first valid observation for each cell. For A, 1.76 / 1.60 gives **110%** retention, a **+10%** change. For B the corresponding figures are **90%** and **−10%**. The reported gain is relative to a low first observation. It makes no statement about what happened between qualification and cycle 1.

Using the shared rating yields 88% for A and 90% for B. The ranking flips. Label these as fractions of rated capacity. The rating cannot fill a missing measurement.

## Solve for the missing value

Call A’s unknown qualification capacity q. To tie B on measured qualification retention, A needs 1.76 / q = 0.90. The tie occurs at **1.95556 Ah**. A smaller positive q favors A.

Suppose an independent audit can bound q between 1.94 and 2.02 Ah. The ratio decreases as q increases. A could lie anywhere from **87.13% to 90.72%**, so the order remains unresolved. Tightening the lower bound to 1.98 Ah caps A at **88.89%**. B then wins throughout the interval.

## Resolve the report

Export each baseline value, its cycle and its origin alongside retention. Keep missing qualification retention blank unless a defensible interval can be supplied. A zero denominator also requires a missing result. If a report changes denominator, recompute the entire comparison under the new definition and preserve the original figures.

---

Battery Knee Lab · Synthetic reference case for [add\_rates](https://github.com/Qasim-shah/knee-detection/blob/20598a581599a73e2ccd20c78ca507eb16a91477/src/bkl/features.py#L14). All values are invented for this check.
