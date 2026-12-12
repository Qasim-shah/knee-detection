# The fleet that improved when two cells disappeared

A summary claims the fleet retains 90% of its initial capacity at cycle 200. Only three of five enrolled cells made it into that calculation. How much can the available records establish about the original five?

## Reconcile three populations

All five cells began at 2.00 Ah. Entries are percentages of that baseline. A dash marks an unavailable measurement. Neither withdrawal has an assigned cause.

| Cell | Cycle 100 | Cycle 150 | Cycle 200 |
|---|---:|---:|---:|
| A | 97 | 94 | 92 |
| B | 96 | 93 | 90 |
| C | 95 | 91 | 88 |
| D | 86 | 80 | — |
| E | 82 | — | — |

The three observed endpoints average **90%**. The mean of the last available readings for all five is **86.4%**. The latter mixes cycles 100, 150 and 200. A per-cell latest-value export can support that calculation, but a common-horizon claim requires a separate check.

At cycle 100, the future completers averaged 96% and the future withdrawals averaged 84%. That gap is already visible before anyone disappears. It gives a reason to investigate the follow-up process without assigning a cause to either withdrawal.

## Ask a question the missing values can answer

Could the original cohort average at least 85% at cycle 200? The required sum is 425 percentage points. Known cells contribute 270. D and E therefore need a combined 155, or **77.5% each on average**.

For a sensitivity exercise only, allow each missing endpoint to range from zero to its last recorded value. This assumes no recovery above that value. The cohort mean is then between **54% and 86.4%**. A pair of 75% readings gives 84%. A pair of 78% readings gives 85.2%. Both fit the assumed limits and land on opposite sides of the target.

Report the observed 90% alongside **3/5 coverage**, the withdrawal cycles and the sensitivity interval. The 85% cohort decision is unresolved. If recoveries are allowed, revisit the upper limits before using the interval again.

---

Battery Knee Lab · Synthetic reference case for [compute\_group\_kpis](https://github.com/Qasim-shah/knee-detection/blob/20598a581599a73e2ccd20c78ca507eb16a91477/src/bkl/features.py#L60). All values are invented for this check.
