# The ends of a normalized discharge profile move in opposite directions

At 5% of discharged capacity, voltage is lower in cycle 43 than in cycle 1 for all four selected cells. At 95% the sign reverses in every file. A vertical shift alone cannot align both ends of any of these curves.

## Compare on a fractional capacity grid

Within a cycle retain rows with control/mA below zero. Verify that Q discharge/mA.h is nondecreasing on those rows. Define the fractional coordinate as the discharge count divided by that cycle’s maximum. Locate the first count at or above each target fraction and interpolate Ecell/V linearly between it and the preceding point.

Use targets every five percentage points from 5% through 95%. For each target subtract cycle 1 voltage from cycle 43 voltage and multiply by 1,000. Selected differences are in mV.

| File | 5% | 25% | 50% | 75% | 95% |
|---|---:|---:|---:|---:|---:|
| 1 | −3.03 | +4.75 | +7.39 | +3.87 | +20.78 |
| 2 | −8.10 | −0.43 | +2.81 | +0.77 | +19.20 |
| 10 | −2.38 | +6.04 | +9.15 | +6.34 | +33.03 |
| 14 | −2.59 | +4.78 | +7.00 | +2.94 | +28.12 |

## A bound on alignment error

In file 10 the two end differences are 35.41 mV apart. A constant offset must leave an absolute mismatch of at least half that distance, about 17.7 mV, at one end. A midpoint-only check misses this constraint.

Repeating the comparison at the last recorded cycle of file 2 gives −33.60 and +26.48 mV at the ends, while the midpoint has changed sign to −5.58 mV. The coordinates are normalized separately by cycle. Equal fractions do not imply equal absolute charge removed or equal equilibrium state.

---

### Source and method boundary

Independent analysis of Jiangong Zhu and colleagues’ [voltage-relaxation data](https://doi.org/10.5281/zenodo.6405084), version 2 ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). See the [associated study](https://www.nature.com/articles/s41467-022-29837-w). Use Dataset_2_NCM_battery, CY25-05_1 files #1, #2, #10 and #14. The four files were selected for contrasting lengths and low download cost. Cycles within each file are repeated observations. The results do not evaluate the authors’ model.
