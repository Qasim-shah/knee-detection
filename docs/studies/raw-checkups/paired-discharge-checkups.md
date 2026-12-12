# A positive capacity difference disappears during the discharge tail

For each of four large-format cells the second full discharge at 18 A delivers more ampere-hours during its constant-current portion than the corresponding 50 A discharge. Including the following voltage-controlled tail reverses the difference for two cells. In watt-hours, all four differences stay positive.

## Match the same repeat

Use the second complete discharge in each file. The 18 A files have two full discharges and their companions have four. Compare repeat two with repeat two before asking what the last available repeats show. Negate the terminal Ah-Step entries of lines 9 and 10 separately. Verify their sum against the decrease in cumulative Ah from the preceding pause to the end of line 10. For delivered energy use the decrease in the cumulative Wh counter over the same interval.

| Cell | Constant-current difference, Ah | Tail difference, Ah | Combined difference, Ah | Energy difference, Wh |
|---|---:|---:|---:|---:|
| 19 | +1.243 | −0.402 | +0.840 | +6.66 |
| 22 | +2.239 | −2.302 | −0.062 | +7.40 |
| 28 | +2.433 | −2.527 | −0.094 | +7.71 |
| 42 | +1.300 | −0.414 | +0.886 | +7.39 |

Differences use 18 A minus 50 A. Rounded components can differ slightly from the combined result.

## Test the repeat choice

Using the first complete pair instead gives +0.121 Ah and +0.036 Ah for cells 22 and 28. Comparing the last available repeats gives −0.087 and −0.099 Ah. The ranges of measured capacities at the two currents overlap within each of these cells. In cells 19 and 42 even the smallest 18 A value exceeds the largest 50 A value.

A useful comparison therefore specifies phase, repeat and quantity. The near-zero differences in the middle rows are sensitive to those choices. These are separate checkups with changing history and unequal repeat counts, so the table cannot isolate a causal current effect.

---

### Sources and reproduction

M. C. Yagci, O. Richter, R. Behmann and W. G. Bessler, [Degradation modes of large-format stationary-storage LFP-based lithium-ion cells during calendaric and cyclic aging](https://doi.org/10.1016/j.est.2025.116774), Journal of Energy Storage 124, 116774 (2025), and their [research data](https://doi.org/10.5281/zenodo.22010995). Independent calculations use Data.zip from [version 1.1](https://doi.org/10.5281/zenodo.22939281), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Numbers below 100 in cell labels refer to the laboratory suffix, unless marked as paper IDs. Use the two Checkup_1500/Capacity files per cycling cell ending in 19, 22, 28 and 42. The full pairs of lines 6–7 and 9–10 define charge and discharge. Exclude preliminary lines 3–4. The 50 A and 18 A labels refer to the approximate constant-current magnitudes of separate recorded checkups.
