# One clock can miss a pair of short events even when each is detectable

Can a minute-spaced preview retain at least one reading in **both** discharge tails of a file? For two 18 A records the answer is no for every starting offset. Separate calculations for each tail assign each a positive chance of detection. The contradiction disappears when both share one clock.

## Reconstruct the observation windows

Use only the four 18 A files. Locate the two runs of line 10 in each. For each window take the last time on the preceding line 9 up to the final line 10 timestamp, converting hours to seconds. Treat the intervals as left-closed and right-open. The endpoint convention has zero weight under a continuous uniform offset.

For a hypothetical sampling period P, reduce each interval boundary modulo P. Sort those boundaries together with zero and P. Within every resulting segment choose its midpoint as the clock offset, then check which windows contain a sample at that offset plus an integer multiple of P. Weight by segment length divided by P.

| Cell | Durations, seconds | Both at 60 s | Neither at 60 s | Both at 30 s |
|---|---|---:|---:|---:|
| 19 | 15.63, 15.56 | 0% | 48.02% | 50.33% |
| 22 | 36.19, 34.03 | 30.83% | 13.81% | 100% |
| 28 | 48.35, 48.26 | 61.01% | 0% | 100% |
| 42 | 13.66, 13.59 | 0% | 54.58% | 38.10% |

## Test an independence assumption

For cell 19 the product of the two durations divided by 60² gives 6.75%. That would apply to separately randomized clocks. The actual offset ranges for a shared minute clock are disjoint. At thirty seconds they overlap heavily.

A second calculation with 4,000 equally spaced midpoint offsets agrees with every probability within 0.11 percentage points. This concerns an ideal preview clock against measured step boundaries. It does not reconstruct unlogged samples. A phase-aware preview can preserve a representative row from each labeled interval separately.

---

### Sources and reproduction

M. C. Yagci, O. Richter, R. Behmann and W. G. Bessler, [Degradation modes of large-format stationary-storage LFP-based lithium-ion cells during calendaric and cyclic aging](https://doi.org/10.1016/j.est.2025.116774), Journal of Energy Storage 124, 116774 (2025), and their [research data](https://doi.org/10.5281/zenodo.22010995). Independent calculations use Data.zip from [version 1.1](https://doi.org/10.5281/zenodo.22939281), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Numbers below 100 in cell labels refer to the laboratory suffix, unless marked as paper IDs. Use the two Checkup_1500/Capacity files per cycling cell ending in 19, 22, 28 and 42. The full pairs of lines 6–7 and 9–10 define charge and discharge. Exclude preliminary lines 3–4. The 50 A and 18 A labels refer to the approximate constant-current magnitudes of separate recorded checkups.
