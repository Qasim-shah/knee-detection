# Does “within 100 cycles” describe an event or an error?

A model card describes a score as “F1 within 100 cycles.” A reader assumes a prediction earns credit whenever it misses the true knee by at most 100 cycles. Test that interpretation with four fully observed cells. All forecasts and labels use the same cycle origin.

## Make two score sheets

On the first sheet, mark an event positive if its cycle is at or before 100. Apply that rule separately to actual and predicted cycles. On the second sheet, record the absolute error.

| Cell | Actual cycle | Forecast | Binary outcome | Absolute error |
|---|---:|---:|---|---:|
| A | 80 | 130 | missed positive | 50 |
| B | 100 | 100 | true positive | 0 |
| C | 101 | 101 | true negative | 0 |
| D | 140 | 140 | true negative | 0 |

Precision is 1/1 and recall is 1/2. Twice the number of true positives divided by twice that count plus false positives and misses gives **F1 = 2/3**. Yet **4/4** forecasts have errors within 100 cycles. Even a five-cycle error tolerance admits three of four.

## Stress the boundary

Change only C’s forecast from 101 to 100. Its error increases by one cycle. The new false positive moves F1 to **1/2**. The proportion within five cycles stays at 3/4. A small timing change can materially affect the decision metric.

Restore C and use a strict “before 100” definition on both columns. B now becomes a true negative. There are no predicted positives and one missed positive, so F1 is zero. A single equality convention changed the test.

## Label the result

Report the forecast origin, inclusive event deadline and confusion counts with F1. Give timing tolerance its own denominator and units. If a record ends before the deadline without a known outcome, mark it unresolved for this calculation. Counting it as a confirmed negative would silently introduce additional information.

---

Battery Knee Lab · Synthetic reference case for [evaluate\_predictions](https://github.com/Qasim-shah/knee-detection/blob/20598a581599a73e2ccd20c78ca507eb16a91477/src/bkl/training_pipeline.py#L582). All values are invented for this check.
