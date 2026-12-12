# Which way does a diagonal detector look?

Two cells lose the same 50 mAh over ten intervals. Both change rate at cycle 5. Only one gives a positive interior peak after normalizing the loss and subtracting a diagonal. Guess which one before computing the score.

## Draw the mirror pair

Start both at 2,000 mAh. Trace A loses 2 mAh per cycle for five intervals and then 8 for five. Trace B loses 8 first and then 2. At cycle i, divide the cumulative loss by 50 and subtract i / 10. This is the normalized diagonal gap for these monotone examples, ignoring negligible denominator guards.

| Cycle | A, mAh | B, mAh | A gap | B gap |
|---|---:|---:|---:|---:|
| 0 | 2000 | 2000 | 0 | 0 |
| 2 | 1996 | 1984 | −0.12 | 0.12 |
| 5 | 1990 | 1960 | −0.30 | 0.30 |
| 8 | 1966 | 1954 | −0.12 | 0.12 |
| 10 | 1950 | 1950 | 0 | 0 |

The accelerating trace A has a trough. The decelerating trace B has a peak. Identical absolute deviations encode opposite changes.

## Reproduce the peak search

Average the current and previous six gaps, using the available prefix near the start. Compare each interior value with both neighbors and with the series mean plus 0.8 population standard deviations.

For B, the smoothed gaps at cycles 7, 8 and 9 are **0.18857, 0.19714 and 0.18857**. The cutoff is about 0.17493. The peak lands at **8**, three cycles after the physical change in this constructed curve. A has the negative of every score and no strict interior maximum.

## Decide what to draw

When faster decline is the target, mark the direction of change on the plot before interpreting a peak. Reverse the sign of A’s gap as a control. The peak reappears at 8. That repair addresses direction only. The reported position still reflects the trailing window. Retain raw gaps, filtered gaps and peak coordinates separately when comparing filters.

---

Battery Knee Lab · Synthetic reference case for [kneedle\_knee](https://github.com/Qasim-shah/knee-detection/blob/20598a581599a73e2ccd20c78ca507eb16a91477/src/bkl/knee.py#L40). All values are invented for this check.
