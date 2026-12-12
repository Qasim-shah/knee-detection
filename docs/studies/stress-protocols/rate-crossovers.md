# How much of a common cycling window has the opposite rate order?

Consider a model that requires relative capacity to decrease as discharge rate rises, at every fixed cycle count. In the four 80–20% protocols, the 2 C trace is **above** the 1 C trace for about 1,942 of the first 2,000 cycles under linear interpolation. Yet only 313 cycles separate them by more than one percentage point in that direction.

## Compare spans instead of counting rows

Take physical cycle counts in B1–B4. Stop at 2,000 cycles, the shortest endpoint. All four files share only three exact observation times, at 0, 200 and 400. Use the union of their checkpoint locations through 2,000, giving 36 knots. Interpolate each ratio linearly between its own observations.

For every adjacent pair of knots form the faster minus slower capacity difference in percentage points. If its endpoints straddle the selected margin, solve for the crossing by linear interpolation and count just the length above the margin. Sum the lengths. An independent check at the centers of 20,000 equal subintervals agrees within one tenth of a cycle per positive span.

| Slower vs faster | Cycles above zero | Cycles above one point | Difference at 2,000, points |
|---|---:|---:|---:|
| 1 vs 2 C | 1,941.8 | 313.3 | +0.31 |
| 1 vs 3 C | 447.1 | 0 | −3.42 |
| 1 vs 5 C | 527.0 | 294.0 | −17.14 |
| 2 vs 3 C | 80.2 | 0 | −3.73 |
| 2 vs 5 C | 338.8 | 222.7 | −17.45 |
| 3 vs 5 C | 696.6 | 274.2 | −13.72 |

The 5 C trace exceeds 3 C through about cycle 528 and again from 1,475 to 1,644. Only the earlier interval contributes to the one-point result.

Use this check before imposing an ordering constraint on an entire trajectory. The one-point margin is a sensitivity choice. The spans describe fitted lines between sparse checks and measure neither the frequency of actual reversals nor the uncertainty of the measurements.

---

### Data and interpretation

Original calculations from Natascia Andrenacci and Vincenzo Sglavo, [capacity measurements under different stress conditions](https://doi.org/10.5281/zenodo.20730558), Zenodo, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The archive describes 20 Ah NMC–graphite cells and 0.5 C capacity checks. An equivalent cycle (EC) in this record represents a 20 percentage point charge window. Capacity ratios are relative to the initial measurement. Each protocol has one file, so these comparisons cannot separate protocol effects from individual cell differences.
