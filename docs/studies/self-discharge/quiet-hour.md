# A quiet hour rarely predicts the recorded endpoint

Suppose an analyst shortens a current trace when two successive hourly averages differ by at most 0.5 µA. Among 100 channel traces this rule stops early 66 times. In **57 of those 66** the selected average is more than 0.5 µA away from the final hour’s average.

## Evaluate without seeing the endpoint

Use every current channel in the five temperature-labelled files. Multiply by one million to obtain µA. Starting with the first reading, average nonoverlapping groups of 360 samples. Each group covers one hour at the recorded cadence. The 15 and 40 °C tables have 18 groups and the others have 16.

Reserve the last group for evaluation. Starting with the second hour, select the first completed hour whose mean differs from its predecessor by no more than the tolerance. A stricter rule requires two successive qualifying changes and selects the later hour. If the condition never occurs before the reserved hour, record no selection.

| Label | One change, selections | Misses | Two changes, selections | Misses |
|---|---:|---:|---:|---:|
| 15 °C | 20 | 18 | 20 | 17 |
| 20 °C | 20 | 19 | 20 | 17 |
| 25 °C | 16 | 11 | 11 | 6 |
| 30 °C | 5 | 5 | 5 | 5 |
| 40 °C | 5 | 4 | 4 | 4 |

Misses count absolute endpoint discrepancies above 0.5 µA. Summing all subsequent signed hour-to-hour changes reproduces each discrepancy in magnitude. A small individual step places little restriction on that sum.

Requiring two changes still gives 49 misses among 60 selections. Increasing both the one-change tolerance and the evaluation margin to 1 µA yields 77 misses among 89 selections. Report coverage alongside accuracy whenever a rule can decline to choose a time.

The tolerances are diagnostic examples. The final hour is a reproducible reference window and may itself be drifting. This comparison does not establish the equilibrium current or a physical settling time.

---

### Data and interpretation

Original secondary analysis of Nawfal Al-Zubaidi R-Smith and Ferry Kienberger’s [self-discharge archive](https://doi.org/10.5281/zenodo.7868367), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [associated study](https://doi.org/10.1016/j.egyr.2023.10.031) for experimental context. Read only the numerical CSV tables in Zenodo.zip. The file labels identify nominal conditions and the channel numbers identify columns. No physical cell identity, thermal calibration or replication of the authors’ fitted parameters is assumed.
