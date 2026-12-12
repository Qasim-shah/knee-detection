# How wide was the interval that covered every knee?

A benchmark reports the fraction of observed knees inside a prediction band. A wide band can make this number impressive while providing little timing information. Reconstruct an interval from a separate calibration set and compare it with a deliberately generous alternative.

## Choose the radius first

Use absolute errors, in cycles, from nine synthetic calibration cells. The model is already frozen. The errors in arrival order are **7, 2, 12, 4, 3, 1, 9, 3, 5**.

For this exercise, use the eighth smallest error as the radius. Sorted errors are 1, 2, 3, 3, 4, 5, 7, **9**, 12. The rule therefore gives a symmetric interval from the forecast minus nine to the forecast plus nine. Include both boundaries. Measure width by subtraction, so this band is 18 cycles wide.

## Open the separate test set

| Forecast | Observed | Lower | Upper | Result |
|---:|---:|---:|---:|---|
| 100 | 91 | 91 | 109 | boundary hit |
| 150 | 154 | 141 | 159 | hit |
| 180 | 191 | 171 | 189 | above by 2 |
| 220 | 212 | 211 | 229 | hit |
| 260 | 274 | 251 | 269 | above by 5 |

The band covers **3/5**, with two misses on the late side. The sum of distances outside the band is seven cycles. A strict interior check would wrongly lose the first hit.

## Compare against a generous band

A prespecified radius of 20 cycles covers all five, with width **40 cycles** instead of 18. A radius of zero covers none. These controls show why a coverage fraction needs a width and an endpoint rule alongside it.

Record the calibration sample size, rank convention and both miss directions. Do not tune the radius on these five outcomes and reuse them as a fresh evaluation. The achieved 60% describes this tiny test set only. No population guarantee follows from this exercise.

---

Battery Knee Lab · Synthetic reference case for [evaluate\_predictions](https://github.com/Qasim-shah/knee-detection/blob/20598a581599a73e2ccd20c78ca507eb16a91477/src/bkl/training_pipeline.py#L582). All values are invented for this check.
