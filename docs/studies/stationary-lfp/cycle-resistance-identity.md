# Four cycle means reproduce two apparent response variables

A table of cycle features can appear to contain several independent indicators of degradation. In all 6,009 rows examined here the reported overpotential and resistance are recoverable from the same voltage and current means. A model supplied with those means can reconstruct its target even with a perfect split by cell.

## Two identities to check

Use the four sheets of Analysis individual cycles. Locate fields by header. Subtract U_mean_DIS from U_mean_CHA to obtain the voltage difference. Half that difference reproduces Overpotential with absolute error below 10⁻¹² V. Divide the full difference by I_mean_CHA minus I_mean_DIS to reproduce Ri, with discrepancy below 10⁻⁸ microohms. Retain the negative sign of the discharge current.

A tempting simplification is to divide the voltage difference by a fixed 100 A, as if the two mean currents were always +50 and −50 A. The table reports absolute differences from the exported Ri under that shortcut, converted to microohms.

| Lab cell | Rows | Median difference | Maximum | Cycle at maximum |
|---|---:|---:|---:|---:|
| 19 | 1509 | 2.496 | 4.191 | 1 |
| 22 | 1495 | 1.838 | 20.022 | 1494 |
| 28 | 1505 | 1.892 | 39.700 | 1392 |
| 42 | 1500 | 2.389 | 25.971 | 57 |

For cell 28 at cycle 1392 the current difference is about 97.4464 A. Dividing 0.15150 V by that value gives roughly 1.555 mΩ. The fixed denominator gives 1.515 mΩ. Rounding of the displayed inputs explains small differences from a full-precision calculation.

## Use the identities as import checks

If the objective is to predict Ri before a cycle completes, withhold its same-cycle means and check their availability timestamps. For reconstruction, retain them as audit fields. These residuals quantify arithmetic agreement within the workbook. They do not validate the inferred quantity against an independent resistance measurement.

---

### Sources and reproduction

M. C. Yagci, O. Richter, R. Behmann and W. G. Bessler, [Degradation modes of large-format stationary-storage LFP-based lithium-ion cells during calendaric and cyclic aging](https://doi.org/10.1016/j.est.2025.116774), Journal of Energy Storage 124, 116774 (2025), and their [research data](https://doi.org/10.5281/zenodo.22010995). Independent calculations use Data.zip from [version 1.1](https://doi.org/10.5281/zenodo.22939281), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Numbers below 100 in cell labels refer to the laboratory suffix, unless marked as paper IDs.
