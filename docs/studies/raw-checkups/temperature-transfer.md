# A current multiplier predicts discharge temperature change but misses every charge sign

A linear rescaling from the 50 A checkup to the 18 A record estimates four discharge temperature changes with a mean absolute error of 0.063 °C. Applying exactly the same operation during charge gives the wrong sign for all four cells. The contrast is easy to lose in a combined summary of temperature errors.

## Compare like phase boundaries

Use the second full pair of each file. For discharge subtract the last T1 reading of the preceding pause from T1 at the end of line 10. For charge do the analogous subtraction across lines 6–7, using the final reading before line 6. Use the ratio of measured median currents in the constant-current portions for the same cell and direction.

Multiply the 50 A change by that ratio, or by its square. Compare each estimate with the 18 A change. The following values are discharge changes in °C.

| Cell | Observed at 50 A | Linear estimate | Squared estimate | Observed at 18 A |
|---|---:|---:|---:|---:|
| 19 | 0.896 | 0.323 | 0.116 | 0.293 |
| 22 | 1.521 | 0.548 | 0.197 | 0.594 |
| 28 | 1.643 | 0.591 | 0.213 | 0.701 |
| 42 | 1.178 | 0.424 | 0.153 | 0.489 |

The squared rule has 0.350 °C mean absolute discharge error. Repeat the test during charge. The 50 A changes are positive, from +0.220 to +0.689 °C. Every 18 A change is negative, from −0.199 to −0.098 °C. Both multipliers preserve sign, so neither can reproduce those observations.

## Limit the interpretation

The 50 A discharge lasts only 36–37% as long as the 18 A discharge. The observed quantity is a net change at one sensor across different time spans. It includes the starting thermal state and exchange with the surroundings. These simple calculations compare features of recorded files and do not predict internal temperature, heat generation or operating limits.

---

### Sources and reproduction

M. C. Yagci, O. Richter, R. Behmann and W. G. Bessler, [Degradation modes of large-format stationary-storage LFP-based lithium-ion cells during calendaric and cyclic aging](https://doi.org/10.1016/j.est.2025.116774), Journal of Energy Storage 124, 116774 (2025), and their [research data](https://doi.org/10.5281/zenodo.22010995). Independent calculations use Data.zip from [version 1.1](https://doi.org/10.5281/zenodo.22939281), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Numbers below 100 in cell labels refer to the laboratory suffix, unless marked as paper IDs. Use the two Checkup_1500/Capacity files per cycling cell ending in 19, 22, 28 and 42. The full pairs of lines 6–7 and 9–10 define charge and discharge. Exclude preliminary lines 3–4. The 50 A and 18 A labels refer to the approximate constant-current magnitudes of separate recorded checkups.
