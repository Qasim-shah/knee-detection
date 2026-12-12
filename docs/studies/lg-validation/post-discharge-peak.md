# The highest recorded surface temperature often comes after discharge

For eleven of twelve complete LG M50 discharge events, the highest sampled cell-surface temperature occurs after the last active discharge reading. Subtracting the chamber temperature changes the count to ten. A data export that stops at a current transition can miss both maxima.

## Include the following rest

Take the D runs for Cycle C 2 through 5 in each of three validation files. Append the immediately following rest step, including any SBr record inside that step. Each rest reaches approximately 7,200 seconds. Keep the original test times.

Find the earliest maximum of the cell temperature and the earliest maximum of cell minus chamber temperature separately. For timing, subtract the test time of the final D reading. For magnitude, compare the full maximum difference with the highest difference observed during discharge alone.

| Cycle C | Surface peak after cutoff, of 3 | Difference peak after cutoff, of 3 | Largest missed difference, °C |
|---|---:|---:|---:|
| 2 | 2 | 1 | 0.0169 |
| 3 | 3 | 3 | 0.1956 |
| 4 | 3 | 3 | 0.2878 |
| 5 | 3 | 3 | 0.3273 |

Check each temperature difference independently by taking the starting cell-to-chamber difference, adding the cell rise and subtracting the chamber rise at that same timestamp.

## Distinguish two cutoffs

For cell 03 at cycle 5 the maximum difference arrives 14.38 seconds after the final discharge row. It exceeds that final row’s difference by 0.1741 °C, but exceeds the maximum of the entire discharge by only 0.1262 °C. The last reading and the highest active reading answer different questions.

Cell 03 at cycle 2 gives a counterexample. Both maxima occur 43.09 seconds before discharge ends. Retain timestamps and the phase containing each maximum when summarizing these records. Sampling cadence limits timing precision. These observed differences cannot identify an internal temperature peak or separate sensor response from thermal dynamics.

---

### Data and scope

Original secondary analysis of Chang-Hui Chen, Ferran Brosa Planella, Kieran O’Regan, Dominika Gastol, W. Dhammika Widanage and Emma Kendrick, [LG M50 validation experiments](https://doi.org/10.5281/zenodo.4032561), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [associated paper](https://doi.org/10.1149/1945-7111/ab9050). Use cells 02–04 and the recorded order in each file. All three files follow the same rate sequence. These observations cannot isolate a causal rate effect from test history.
