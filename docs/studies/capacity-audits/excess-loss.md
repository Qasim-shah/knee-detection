# Distinguish a single large loss from a sustained excess

A quality reviewer wants to know whether a warning depends on one extreme interval. Compare two alerts using the same early estimate of typical loss. One looks only at the latest interval. The other accumulates smaller deviations and forgets an earlier advantage when its balance would fall below zero.

## Run both rules forward

Call the retention at set i the value R(i). Calculate the allowance A as the mean of the first three losses, each previous retention minus the current one. Start a balance at zero after set 3. From set 4 onward update it to the larger of zero and the previous balance plus R(i−1) − R(i) − A.

Record the first balance of at least one percentage point. For comparison record the first individual loss exceeding its allowance by at least one point. Count leads only where both alerts occur. The last column is measured in sets, with a dash for no shared alerts.

| Experiment | Cells | Cumulative alerts | Single alerts | Earlier cumulative | Longest lead |
|---|---:|---:|---:|---:|---:|
| 1 | 9 | 5 | 4 | 1 | 1 |
| 2 | 6 | 0 | 0 | 0 | — |
| 3 | 9 | 6 | 5 | 0 | 0 |
| 4 | 8 | 2 | 2 | 0 | 0 |
| 5 | 8 | 0 | 0 | 0 | — |

Thirteen histories trigger the cumulative rule. Eleven trigger the single-interval rule. Two histories, one each from experiments 1 and 3, therefore require accumulation to flag at all. Among histories flagged by both, only one gains an earlier alert.

For a direct implementation check, at each set i try every starting set j from 3 through i. Compute R(j) − R(i) − (i − j)A. Its maximum must equal the running balance. Allowing j = i supplies zero. Choosing j = i − 1 shows why the cumulative alert cannot arrive later than an individual alert.

Use the recorded start of the maximizing interval to explain an alert to a reviewer. The one-point budget is illustrative. A steep initial decline raises A and can mask later losses. Silence under either rule gives no physical assurance about a cell.

---

### Data and scope

Niall Kirkaldy, Mohammad Amin Samieian, Gregory Offer, Monica Marinescu and Yatish Patel’s [21700 cycling data, v1](https://doi.org/10.5281/zenodo.10637534). Use Summary Data → Performance Summary in experiments 1–5, keeping cell letters local to each experiment. At each reference test use 100 × C/10 Capacity divided by that cell’s initial C/10 Capacity. Index by Ageing Sets starting at zero. A set has different exposure across experiments. Original secondary analysis and new tables. Source data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
