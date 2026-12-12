# Selecting a calendar forecast on five chemistries loses to both fixed trends

A forecasting rule can win on average yet be a poor choice for a chemistry left out of the comparison. Here, letting five chemistries select the rule for the sixth gives larger mean error than always using either of two simple trends. The largest disagreement is visible in NCA, where the rule selected elsewhere loses on every discharge history.

## Score the selection procedure

Use the 75 cells at temperature label 60 with day-zero and day-120 observations. For each capacity field separately calculate percentage loss relative to its own day zero. Let L be loss at the penultimate visit, on day d between 79 and 84. Compare forecasts of day-120 loss using L alone, L × 120/d and L × √(120/d). Keep increases as negative losses.

For each chemistry omit all its cells. Select the rule with the smallest mean absolute day-120 error on the other five chemistries, weighting each available cell equally. Use the selected rule on the omitted cells only. Repeat six times and pool the held-out errors.

| Decision | Discharge error, points | Charge error, points |
|---|---:|---:|
| Always carry forward | 2.279 | 2.831 |
| Always linear in days | 1.381 | 2.175 |
| Always square root of days | 1.440 | 1.817 |
| Select on other chemistries | 1.701 | 2.300 |

## Which folds cause the loss?

For discharge, omitting LCO or LFP makes the square-root rule win on the remaining cells. Both omitted groups favor the linear rule. Omitting NCA selects linear, yet the square-root forecast wins for all thirteen NCA cells, with 0.253 points of mean error against 1.755 for linear. For charge, NCA is the only fold assigned linear, and that decision also increases its error.

Changing to equal chemistry weights for the fixed discharge rules still favors linear by a small margin, 1.358 versus 1.393. This small archive cannot establish transport to other cell types. Report the error of the selection procedure separately from the error of a rule chosen after reviewing all results.

---

### Source and scope

Independent calculations using Christian Geisbauer, Hans-Georg Schweiger and Yash Kotak’s [Experimental Calendar Ageing Data for Lithium-Ion Battery Chemistries](https://doi.org/10.5281/zenodo.6685365), version 3 ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use the six CSV tables. Temperature and state-of-charge labels follow the supplied columns. Ratios compare like capacity fields within a cell and require no assumption about the omitted capacity unit.
