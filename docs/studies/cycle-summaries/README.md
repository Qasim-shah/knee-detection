# Auditing cycle-level battery summaries

Four independent checks on Imperial College’s 21700 archive. Recover the cumulative counter from partial observations, check the influence of ratio weights, compare two temperature summaries or test whether a normalized cycle amount can represent a state-of-charge interval. Each guide specifies the observations and the limits of the calculation.

- [A blank cumulative counter can still contribute to the next total](partial-counter.md)
- [A single 17-microampere-hour denominator drives a mean ratio above 22](small-denominators.md)
- [Mean and peak temperatures reverse the phase ordering on 75,660 rows](temperature-reversals.md)
- [A nominal 30% window grows to 36% on a moving capacity scale](moving-capacity.md)

[Battery Knee Lab data dictionary](../../data_dictionary.md) · [Synthetic validation cases](../../validation/README.md)
