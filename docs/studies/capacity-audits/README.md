# Auditing battery capacity data

A collection of worked investigations for readers of Battery Knee Lab. Each study names the input, gives a reproducible calculation and records a check that could change how the result is used. These are independent analyses of published measurements. They do not describe changes to the software.

**Start with the decision you need to make.** If a detector found a sharp bend, [check the direction](hinge-direction.md). If two reports disagree, [reconcile their weights](retention-weights.md). If a validation score looks unusually good, [count the events left in training](unseen-events.md).

Keep the clocks distinct. An exported row, an ageing set, a calendar day and a physical cycle have different meanings. Each article defines the time axis that its result supports. All illustrative review thresholds are analytical choices.

## Reading trends in exported histories

For engineers designing a capacity chart or a reduced export. The worked examples use the XJTU feature tables.

- [Which twenty-row slope points the wrong way less often?](trend-sign.md)
- [When a five-reading median never reports the crossing](median-notification.md)
- [How to retain 24 readings without always sampling the same phase](rotating-sample.md)
- [Does averaging five readings reduce the movement between updates?](adjacent-scale.md)
- [Choose one real trace to represent a group under a worst-case error budget](representative-trace.md)
- [Which capacity rankings return to their starting order after a reversal?](rank-path.md)

## Checking an apparent knee

For analysts labeling changes in the Imperial College ageing tests. The time axis here counts sets between reference tests.

- [A strong hinge fit can point toward slower loss](hinge-direction.md)
- [How far must the data move to support continuously accelerating loss?](concavity-budget.md)
- [Distinguish a single large loss from a sustained excess](excess-loss.md)
- [Which four visits should a compact capacity chart keep?](four-checkpoints.md)
- [How long did the decline from 95% to 90% actually take?](inspection-brackets.md)
- [Does matching temperature explain a shared largest drop?](shared-drop.md)

## Comparing calendar records

For data curators reconciling calendar-ageing histories with different visit dates, endpoints and observation lengths.

- [Can a charge reading stand in for missing discharge retention?](charge-substitution.md)
- [Find a common visit date before joining measurements by day](calendar-coverage.md)
- [When the average capacity deficit has the opposite sign from the final loss](integrated-deficit.md)
- [Reconcile two retention percentages calculated from the same cells](retention-weights.md)
- [Can early losses explain which records end before day 120?](attrition-overlap.md)
- [Compare two temperature groups when neither visits on day 90](day-ninety.md)

## Reconciling parallel pack measurements

For analysts joining condition checks, branch summaries and per-cycle measurements from six packs.

- [Two imbalance columns agree in direction but send different records to review](imbalance-definition.md)
- [How much of the net change occurs across gaps in cycle numbering?](gap-decomposition.md)
- [Locate the interval of greatest accumulated disagreement between two columns](prefix-disagreement.md)
- [Which pack leads for every weighting of two capacity tests?](two-rate-weight.md)
- [Can a resistance table rise steadily while its increments speed up?](duration-shape.md)
- [Can ordinary cycle readings replace slow reference tests in a retention plot?](capacity-proxy.md)

## Evaluating a forecast before relying on it

For model reviewers testing what can be inferred from the XJTU histories. Each comparison defines its own test target.

- [Will a correction learned from peer histories improve a capacity forecast?](peer-correction.md)
- [What happens when every positive case belongs to the withheld group?](unseen-events.md)
- [Two in-range charge times can form an unfamiliar pair](joint-support.md)
- [How sensitive is a forecast error bar to deleting a run of ten rows?](block-deletion.md)
- [Estimate a threshold time without dropping histories that end early](incomplete-histories.md)
- [A positive pooled correlation can disagree with every individual history](within-file-association.md)

[Battery Knee Lab data dictionary](../../data_dictionary.md) · [Knee methods](../../knee_algorithm_explained.md) · [Worked validation cases](../../validation/README.md)
