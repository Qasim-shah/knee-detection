# Two review slots and three tied forecasts

A lab has time to inspect two capacity traces this afternoon. It wants the two cells with the earliest eventual knees. A model provides cycle estimates, but the second position is tied. How should the benchmark score the resulting queue?

## Lock the order before revealing outcomes

All five forecasts were made at the same point in each cell’s life. Lower means earlier. Cover the observed column until the selection policy is fixed.

| Cell | Predicted cycle | Observed cycle |
|---|---:|---:|
| A | 82 | 86 |
| B | 90 | 140 |
| C | 90 | 92 |
| D | 90 | 155 |
| E | 130 | 120 |

A always occupies the first slot. B, C and D compete for the second. Use alphabetical order as the deterministic secondary key in this example. The resulting review list is **A and B**. The earliest observed pair is **A and C**. One of two review slots reaches the intended set.

## Bound what the tie can change

Enumerate every admissible second selection. Choosing B or D gives **1/2** overlap. Choosing C gives **2/2**. A uniform random choice among the tied cells has expected overlap fraction (1/2 + 1 + 1/2) / 3 = **2/3**. Breaking the tie using observed outcomes would report a perfect result unavailable to the reviewer.

A second measure keeps track of the size of the mistake. The earliest observed pair has a total of 178 cycles. The alphabetical pair totals 226. Its excess is **48 cycles**, or 24 per slot. Choosing D instead would yield 63 excess cycles with the same overlap score.

## Evaluate the policy as used

Specify the number of slots, secondary key, eligibility cutoff and how ties in observed outcomes will be handled. Report the selected IDs with the overlap and excess cycle totals. If the first three ranked cells are inspected under the alphabetical rule, the list becomes A, B and C. It includes the two earliest cells, while E is the third earliest. A larger queue changes the comparison set too.

---

Battery Knee Lab · Synthetic reference case for [evaluate\_predictions](https://github.com/Qasim-shah/knee-detection/blob/20598a581599a73e2ccd20c78ca507eb16a91477/src/bkl/training_pipeline.py#L582). All values are invented for this check.
