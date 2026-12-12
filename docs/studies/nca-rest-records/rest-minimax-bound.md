# How much ambiguity survives a fourteen-point voltage trace?

Suppose each measured voltage can move independently by up to 0.25 mV in either direction. Could an estimator using only the post-charge rest guarantee a capacity error below 30 mAh? Even with all fourteen voltage readings, a counterexample exists in each of five files. This tolerance is a hypothetical stress test. It is not an instrument specification.

## Construct the same input twice

Within a file take the fourteen-reading zero-control rests following voltage-controlled charge. Pair each with the final discharge counter of the same cycle in mAh. Compare every pair of distinct cycles. Retain a pair if its voltages differ by at most 0.50 mV at every selected coordinate.

Take the midpoint of each coordinate. Both records can reach that input within the allowed perturbation. A deterministic prediction at this common input must miss at least one of the two capacities by at least **half their separation**. Maximize this half-gap over compatible pairs, then repeat for three choices of input.

| File | Last voltage only | First and last | All fourteen | Witness cycles for all fourteen |
|---|---:|---:|---:|---|
| 1 | 318.90 | 38.68 | 36.46 | 22 and 44 |
| 2 | 290.84 | 39.45 | 38.91 | 78 and 101 |
| 3 | 210.53 | 55.72 | 50.59 | 73 and 121 |
| 4 | 220.33 | 45.91 | 38.75 | 73 and 121 |
| 5 | 202.34 | 46.61 | 43.86 | 35 and 57 |

Entries are worst-case error lower bounds in mAh. In file 3 the largest coordinate difference for the full-trace witness is just 0.4721 mV. The midpoint therefore lies within about 0.2361 mV of each trajectory on every coordinate.

Adding the first observation removes a large source of ambiguity. The twelve interior observations shrink the bound further but cannot remove the witness pairs. These bounds do not predict mean error. Supplying prior cycles, timing details or temperature adds information outside the assumed input, and a shared offset model would require a different compatibility test.

---

### Source and method boundary

Independent analysis of Jiangong Zhu and colleagues’ [voltage-relaxation data](https://doi.org/10.5281/zenodo.6405084), version 2 ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). See the [associated study](https://www.nature.com/articles/s41467-022-29837-w). Use Dataset_1_NCA_battery, files CY25-05_1-#1 through #5 in numeric order. These are five selected records, with repeated cycles within each. The results do not evaluate the authors’ model.
