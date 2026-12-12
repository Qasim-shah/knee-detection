# One early charge changes the apparent energy gap by up to eleven percent

In each of eight checkup files the energy supplied during the first full charge exceeds that supplied during the second. The first discharge, by contrast, can deliver either more or less than the second. A mean input-minus-output gap consequently depends on how many repeats follow that first charge.

## Calculate each energy balance locally

Read the cumulative Wh immediately before line 6, after line 7, after the pause on line 8 and after line 10. The increase over lines 6–7 is input. The decrease over lines 9–10 is delivered energy. Subtract delivered energy from input for each complete pair. The gap includes any change in stored energy across the pair, so it cannot be interpreted directly as dissipated heat.

For each file compare the mean gap across all pairs to the mean after excluding the first. Express their ratio minus one as a percentage. The 50 A files have four pairs each. The 18 A files have two.

| Cell | First gap minus second, 50 A | Change in mean from including first | First gap minus second, 18 A | Change in mean from including first |
|---|---:|---:|---:|---:|
| 19 | 4.51 Wh | +4.81% | 3.47 Wh | +10.09% |
| 22 | 5.93 Wh | +4.77% | 4.71 Wh | +10.98% |
| 28 | 5.35 Wh | +4.29% | 4.43 Wh | +10.89% |
| 42 | 4.90 Wh | +5.04% | 3.44 Wh | +10.45% |

## Trace one difference to its components

At 18 A in cell 22, input falls by 4.956 Wh on the second pair. Output falls by 0.243 Wh. Their difference explains a gap reduction of 4.713 Wh. In the 50 A record of the same cell, output instead rises by 0.634 Wh and amplifies the reduction.

With two pairs the first observation receives half the total weight. With four it receives one quarter. Report repeat-level values alongside any pooled mean. The remaining single observation at 18 A cannot establish a stable long-run average.

---

### Sources and reproduction

M. C. Yagci, O. Richter, R. Behmann and W. G. Bessler, [Degradation modes of large-format stationary-storage LFP-based lithium-ion cells during calendaric and cyclic aging](https://doi.org/10.1016/j.est.2025.116774), Journal of Energy Storage 124, 116774 (2025), and their [research data](https://doi.org/10.5281/zenodo.22010995). Independent calculations use Data.zip from [version 1.1](https://doi.org/10.5281/zenodo.22939281), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Numbers below 100 in cell labels refer to the laboratory suffix, unless marked as paper IDs. Use the two Checkup_1500/Capacity files per cycling cell ending in 19, 22, 28 and 42. The full pairs of lines 6–7 and 9–10 define charge and discharge. Exclude preliminary lines 3–4. The 50 A and 18 A labels refer to the approximate constant-current magnitudes of separate recorded checkups.
