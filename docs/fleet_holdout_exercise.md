# Would this fleet holdout survive a pack swap?

Suppose you want to evaluate a model on **later observations from vehicles and packs it has never seen**. A vehicle identifier alone can miss a connection between two records. A pack can move from one vehicle to another.

This exercise builds a split by hand from seven invented windows. It extends the discussion of grouped evaluation in the [training guide](knee_training.md). The exercise defines its own split rules and makes no claims about a trained model or a particular implementation.

## Decide the rules before reading the scores

Use a single reference clock. All times below are hours since an arbitrary start.

1. Reserve vehicle C. Follow every recorded vehicle–pack connection in either direction. Reserve the entire connected group.
2. Put the time boundary at hour 100 and leave a five-hour buffer on either side. A training label must be available **by hour 95**. A test window must **begin at or after hour 105**.
3. Every input feature must have been available by the prediction time. Discard a window that fails this check even if its raw sensor readings were recorded earlier.
4. Train only on unreserved groups. Test only on reserved groups. Keep a separate list of excluded rows and the reason for each.

These rules answer one particular question about new entities in a later period. A study of future behavior in the same vehicles would need a different design.

## Sort the windows

The last column is the latest time at which any feature used in that row became available. The label is the later outcome you want to predict.

| Window | Vehicle | Pack | Start | Predict | Label ready | Last feature available |
|---|---|---|---:|---:|---:|---:|
| 1 | A | P1 | 0 | 6 | 11 | 6 |
| 2 | B | P1 | 20 | 30 | 40 | 30 |
| 3 | B | P2 | 44 | 50 | 55 | 50 |
| 4 | C | P2 | 105 | 110 | 116 | 110 |
| 5 | D | P4 | 0 | 20 | 25 | 19 |
| 6 | D | P4 | 40 | 60 | 99 | 60 |
| 7 | A | P3 | 107 | 111 | 115 | 112 |

**Try it.** Write down the training, test and excluded IDs. For every exclusion, identify the first fact that disqualifies the window.

<details>
<summary>Reveal the split and its counterexamples</summary>

C shares P2 with B. B shares P1 with A. A also connects P3. The reserved vehicles are A, B and C, and the reserved packs are P1, P2 and P3.

| Destination | Windows | Reason |
|---|---|---|
| Train | 5 | D and P4 are independent. The outcome is available by hour 95. |
| Test | 4 | C belongs to the reserved group. Its window starts exactly at 105 and its final feature is available exactly at prediction time. |
| Exclude | 1, 2, 3 | Each belongs to the reserved group but occurs too early for the test period. |
| Exclude | 6 | Prediction occurs early, but the outcome arrives at 99, inside the buffer. |
| Exclude | 7 | The last feature arrives at 112. At prediction time 111, the model could not have used it. |

**Change one value at a time.** Move window 6’s label to hour 95 and it can join training. Move window 7’s last feature to 111 and it can join testing. Move window 4’s start to 104 instead and the original test split becomes empty. Stop there rather than relaxing the rule after seeing the data.

A single example per side is enough to check the bookkeeping. It cannot support a performance claim.

</details>

## Check the clock behind the split

A logger reports seconds from its own origin. At device seconds 0, 100 and 200, the reference clock reads 2, 102.1 and 202.2 seconds. Fit a straight line using only those three pairs. Keep a fourth marker at device second 150 out of the fit.

**What should the fourth marker read?** The rate is (202.2 − 2) / 200 = 1.001. The offset is 2 seconds. The prediction is **152.15 seconds**. A reading of 152.35 misses by 0.20 seconds. With a prespecified 0.01-second tolerance, this segment fails the check. Investigate the time base before assigning windows to either side of a cutoff.

A feature can also arrive late on a perfectly aligned clock. Keep its availability time separate from its measurement time.

## If the model emits warnings, score episodes

For an optional second exercise, imagine a warning system assessed on two complete recordings. Collapse consecutive alerts separated by at most one hour into a burst and use its first timestamp. A warning is timely if it leads an event by one to six hours, inclusive. Assign each burst to at most one event and each event to at most one burst, matching the earliest eligible event first.

| Vehicle | Recording hours | Alerts | Events |
|---|---|---|---|
| A | 0 to 48 | 5, 5.5, 25, 47 | 10 |
| B | 0 to 24 | 13 | 15 |

**Count the hits.** A’s first two alerts form a single warning at hour 5, five hours before the event. B gives two hours of warning. Both events have a complete preceding six-hour window. Recall is 2/2 and median lead time is 3.5 hours.

**Count the opportunities for a false alert.** An unmatched burst needs six hours of follow-up. A’s hour-47 alert has only one hour left, so keep it separate. The hour-25 burst is unmatched with full follow-up. The eligible exposure is (48 − 6) + (24 − 6) = 60 vehicle-hours. One false burst in 60 hours is **0.4 per vehicle-day**.

Now add an event at hour 11 for A. The first burst has already been assigned to the hour-10 event. It cannot cover both. Recall across both vehicles falls to 2/3.

## What to retain with the experiment

Keep the grouping rule, pack-change history, clock checks, feature availability cutoffs, label horizons, excluded IDs and reasons with the split. Fit transformations on the training portion only. If you report warnings, include the matching policy, exposure denominator and censored alerts so another reader can reconstruct the counts.
