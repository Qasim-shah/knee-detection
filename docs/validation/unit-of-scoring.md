# Which vehicle gets six votes?

Three vehicles have been assigned to the held-out set. A rolling forecast experiment creates six eligible windows for one vehicle and one each for the others. Even with perfect separation between training and evaluation, the scoring unit can decide the winner.

## Construct the scorecard

Every window for a given vehicle has the listed absolute knee-cycle error. All windows have known outcomes. The two forecast systems are evaluated on the same rows.

| Vehicle | Windows | Model A error | Model B error |
|---|---:|---:|---:|
| Long route | 6 | 1 | 4 |
| East route | 1 | 9 | 4 |
| West route | 1 | 9 | 4 |

Pool all eight errors. Model A has (6 + 9 + 9) / 8 = **3 cycles** of mean absolute error. Model B has **4**. If a future scored case is sampled like a window in this table, A performs better here.

Average within each vehicle, then average the three vehicle means. Model A now scores **6.33 cycles** and B still scores **4**. If each vehicle has equal importance, B performs better.

## Find the weight that changes the decision

Let the long route receive weight w and share the remaining weight between the two other routes. Model A scores 9 − 8w. It ties B at **w = 5/8**. The pooled windows give the long route 75% of the weight. Equal vehicles give it one third.

To implement equal vehicle weighting in a row-based score, give each long-route row weight 1/18 and each short-route row weight 1/3. Those weights sum to one. Double the number of long-route observations with the same error. The row average for A falls to **30/14 cycles** while the equal-vehicle score stays fixed.

## Review standard

Name the future unit being sampled, keep the per-vehicle window counts and state the intended weighting before evaluation. Group separation controls who enters the test set. It leaves the influence of each test vehicle for the scoring rule to decide.

---

Battery Knee Lab · Synthetic reference case for [evaluate\_predictions](https://github.com/Qasim-shah/knee-detection/blob/20598a581599a73e2ccd20c78ca507eb16a91477/src/bkl/training_pipeline.py#L582). All values are invented for this check.
