# Who was observable at cycle 50?

A model is advertised as making a prediction at cycle 50. The source archives begin at different points in each cell’s life. A window described as “the first 50 cycles” could give one cell information from cycle 90. Construct a forecast cohort before computing features.

## Three enrollment histories

Each listed range contains one observation per integer cycle, including both ends. All cells follow the same deliberately simple capacity law, 2,000 minus the cycle number in mAh. No cell has reached its target event by cycle 50.

| Cell | Observed cycles | First observation plus 50 | Rows available by cycle 50 |
|---|---|---:|---:|
| A | 0–100 | 50 | 51 |
| B | 40–100 | 90 | 11 |
| C | 60–100 | 110 | 0 |

The relative window uses every available cycle up to and including the first observed cycle plus 50. The resulting means are **1,975, 1,935 and 1,920 mAh**. Cell C even receives a feature despite having no observations at prediction time.

## Write the admission rule

Fix the prediction time at the end of cycle 50. For this exercise, require a reading at 50 and at least ten distinct observations by then. Cut the input at 50 before computing any feature, including extrema and record length.

A qualifies with a mean of 1,975 mAh. B qualifies with **1,955 mAh**, the mean over cycles 40 to 50. C is ineligible. If a comparable full 0–50 history is essential, only A qualifies. That stricter rule changes the study population and should appear in the counts.

## Test the boundary

Delete B’s cycle 50 row. Its ten remaining observations satisfy the count rule, but it fails the landmark rule. Separately, add a cycle 51 measurement to a prefix. No cycle 50 feature or admission decision should move.

A model intended for 50 cycles *after enrollment* can use a relative clock. In that case, specify how incomplete windows such as C’s are handled and express the prediction target on that same clock.

---

Battery Knee Lab · Synthetic reference case for [engineer\_features](https://github.com/Qasim-shah/knee-detection/blob/20598a581599a73e2ccd20c78ca507eb16a91477/src/bkl/training_pipeline.py#L423). All values are invented for this check.
