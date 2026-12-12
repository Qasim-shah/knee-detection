# How much of the last decline survives clipping?

A reviewer sees a smooth finish to a capacity plot, yet the instrument export ends with two large losses. Before blaming the plot, put a number on what changed at the clipping step. This exercise isolates that step. Leave smoothing off.

## A nine-cycle audit

Use one cell and equally spaced cycles. Its capacities, in order, are **2.04, 2.03, 2.02, 2.01, 2.00, 1.99, 1.98, 1.80, 1.60 Ah**. The protocol and units are unchanged. No independent evidence tells us which readings, if any, are erroneous.

Sort a copy. Use positions three and seven counting from one for the quartiles of these nine values. Extend the quartiles by 1.5 times their difference in each direction. Limit each reading to the nearer boundary if it falls outside.

| Quantity | Before | After |
|---|---:|---:|
| Third from last, Ah | 1.98 | 1.98 |
| Penultimate, Ah | 1.80 | 1.92 |
| Final, Ah | 1.60 | 1.92 |
| Loss over last two intervals, Ah | 0.38 | 0.06 |

The lower quartile is 1.98 Ah and the upper one is 2.02 Ah. The resulting range is **1.92 to 2.08 Ah**. Two values move, and the final interval becomes flat. The operation removes 0.32 / 0.38, or **84.2%**, of the loss over the last two intervals. Summing the two upward corrections gives 0.44 Ah across observations. That sum answers a different question from the change in endpoint loss.

## Try to break the diagnostic

Replace the final two measurements with 1.97 and 1.96 Ah. The same quartiles now admit every value. Next use eight 2.00 Ah readings and one 1.99 Ah reading. A zero interquartile range forces even that tiny change back to 2.00 Ah.

For each curve, keep the affected cycle numbers, original values, fences and endpoint differences beside the cleaned series. If a bend disappears only after clipping, seek independent instrument or repeat-test evidence before interpreting the cleaned tail. A fence alone cannot decide whether the decline was real.

---

Battery Knee Lab · Synthetic reference case for [iqr\_outlier\_clip](https://github.com/Qasim-shah/knee-detection/blob/20598a581599a73e2ccd20c78ca507eb16a91477/src/bkl/cleaning.py#L34). All values are invented for this check.
