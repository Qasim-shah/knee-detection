# The full-record efficiency ranking runs opposite to the final hundred cycles

Both 50 °C cycling records have higher mean energy efficiency than either 35 °C record across the first 1,495 cycles. In the final hundred cycles of that same window the order is reversed in every pairing. A trailing comparison locates the transition without using the future to smooth the past.

## Follow four paired differences

Use the cell-label map to identify lab cells 22 and 28 at 50 °C and 19 and 42 at 35 °C. In Analysis individual cycles use the longest common prefix, cycles 1–1495. At each cycle subtract the second cell’s Energy_Eff from the first cell’s and multiply by 100. This gives a difference in percentage points. Calculate the median of each trailing window of 25 complete differences. Timestamp the median at the end of the window.

| Pair | Mean difference across all cycles | Mean over final 100 | First negative trailing median |
|---|---:|---:|---:|
| 22 minus 19 | +0.114 | −1.182 | 1038 |
| 22 minus 42 | +0.145 | −1.028 | 1060 |
| 28 minus 19 | +0.171 | −1.227 | 1040 |
| 28 minus 42 | +0.202 | −1.073 | 1048 |

Every 25-cycle median stays negative after its first negative value in the common window. Subtracting the separate full-window means reproduces each mean paired difference.

## How precise is the transition?

With individual cycles, 28 first falls below 19 at cycle 999 but does not remain below until 1032. With nine-cycle medians the four persistent switches lie from 1030 to 1052. With 51 cycles they move to 1051–1073. Some apparent delay comes from requiring more recent evidence.

These comparisons average cycle ratios equally. A ratio of total energies would weight the cycles differently. The four pairings reuse four cells, and observed persistence ends at the common cutoff. The exercise identifies a change in order without assigning a physical cause.

---

### Sources and reproduction

M. C. Yagci, O. Richter, R. Behmann and W. G. Bessler, [Degradation modes of large-format stationary-storage LFP-based lithium-ion cells during calendaric and cyclic aging](https://doi.org/10.1016/j.est.2025.116774), Journal of Energy Storage 124, 116774 (2025), and their [research data](https://doi.org/10.5281/zenodo.22010995). Independent calculations use Data.zip from [version 1.1](https://doi.org/10.5281/zenodo.22939281), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Numbers below 100 in cell labels refer to the laboratory suffix, unless marked as paper IDs.
