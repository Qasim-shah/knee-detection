# How long did the decline from 95% to 90% actually take?

Two inspections spaced two sets apart report the first values at or below 95% and 90%. Reporting a two-set transition ignores when the levels were crossed between inspections. For experiment 5 this distinction changes the count from seven apparently long transitions to zero guaranteed long transitions.

## Put bounds on elapsed sets

Find the first observed sets a and b meeting the two respective thresholds. Retain rows with both hits. Assume the relevant crossings occurred after the preceding above-threshold observation and by the reported visit, in descending order. This excludes an earlier unobserved excursion followed by a recovery.

The crossing times therefore lie in (a − 1, a] and (b − 1, b]. For d = b − a the elapsed time has lower bound max(0, d − 1) and strict upper bound d + 1. Treat the lower bound as a limit, which need not be attained. With the same visit for both reports, allow a duration approaching zero.

| Experiment | Cells | Both hits | Same visit | Index gap ≥2 | Guaranteed ≥2 | Possibly ≥2 |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 9 | 9 | 4 | 3 | 2 | 3 |
| 2 | 6 | 3 | 0 | 3 | 3 | 3 |
| 3 | 9 | 9 | 0 | 9 | 6 | 9 |
| 4 | 8 | 8 | 0 | 8 | 8 | 8 |
| 5 | 8 | 8 | 0 | 7 | 0 | 7 |

For a gap of two, the elapsed time can be just over one or nearly three. For a gap of one, even the upper limit of two cannot be reached. Thus a duration of at least two sets is possible when d ≥ 2 and guaranteed when d ≥ 3.

Experiment 1 includes four same-visit reports. Experiment 2 contributes just three complete pairs from six cells. Excluding its three incomplete cases from the elapsed-time table avoids manufacturing an observation at the end of follow-up.

Keep the index gap for reproducibility, but display the time bracket alongside it. The possible count equals the index-based count here by the strict upper bound. A set is a scheduling unit. The brackets cannot be converted to days by applying one common multiplier.

---

### Data and scope

Niall Kirkaldy, Mohammad Amin Samieian, Gregory Offer, Monica Marinescu and Yatish Patel’s [21700 cycling data, v1](https://doi.org/10.5281/zenodo.10637534). Use Summary Data → Performance Summary in experiments 1–5, keeping cell letters local to each experiment. At each reference test use 100 × C/10 Capacity divided by that cell’s initial C/10 Capacity. Index by Ageing Sets starting at zero. A set has different exposure across experiments. Original secondary analysis and new tables. Source data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
