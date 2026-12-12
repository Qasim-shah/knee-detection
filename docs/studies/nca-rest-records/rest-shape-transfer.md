# The best early relaxation fit changes with direction and cycle number

A straight line in log time gives the smallest endpoint error on all 904 regular post-charge rests in five NCA files. On early post-discharge rests, an inverse square-root time axis usually wins instead. Pooling all cycles conceals how strongly the preference changes with age.

## Withhold the same landmark

Use each cycle’s two runs of zero current and zero voltage control. Measure time from the last preceding controlled sample. Retain the fourteen-reading rests whose timestamps lie within one second of 120, 240, …, 1680 s. This leaves 904 post-charge and 903 post-discharge rests. Five irregular records are outside the comparison.

For each rest separately fit voltage as intercept plus slope times a transformed time. Use equal-weight least squares on the first six readings only. Try seconds, natural log of seconds and reciprocal square root of seconds. Predict the fourteenth reading at its actual timestamp. A fourth baseline repeats the sixth reading.

| Direction | Linear time | Log time | Inverse square root | Repeat sixth |
|---|---:|---:|---:|---:|
| After charge | 19.59 | 1.01 | 6.21 | 8.84 |
| After discharge | 104.87 | 11.39 | 12.92 | 30.04 |

Entries are mean absolute errors in mV. The log fit has the smaller overall error in both rows.

## Split the second row by cycle

After discharge the log fit beats the inverse square-root fit in 34 of 250 rests at cycles 1–50. That rises to 131 of 250 at 51–100, 200 of 243 at 101–150 and all 160 later rests. At the aggregate level the two fits also err in opposite directions. Their median predicted-minus-observed differences are +11.16 and −14.13 mV respectively.

The records have different final cycle numbers. Later bins therefore contain a different mix of files. Treat the split as a diagnostic for model choice, without inferring a universal transition cycle. The target is a measured timed voltage, not an estimate of equilibrium.

---

### Source and method boundary

Independent analysis of Jiangong Zhu and colleagues’ [voltage-relaxation data](https://doi.org/10.5281/zenodo.6405084), version 2 ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). See the [associated study](https://www.nature.com/articles/s41467-022-29837-w). Use Dataset_1_NCA_battery, files CY25-05_1-#1 through #5 in numeric order. These are five selected records, with repeated cycles within each. The results do not evaluate the authors’ model.
