# Reconstructing a negative-electrode loss from two fitted components

A simple average of graphite and silicon loss rates overstates the reported total negative-electrode loss by a median **5.557 percentage points** at ageing set 8. The error changes sign in some cells. Both effects can be reproduced from the capacities that define the denominators.

## Test the accounting identity first

Use the fitted negative-electrode capacity and its graphite and silicon components, in mAh. Across all 511 performance records, the largest absolute difference between the total and the sum of components is less than 0.000001 mAh. That is evidence of numerical consistency in the fit outputs. It offers no independent measurement of either component.

For each of 40 cells at set 8, subtract the later graphite capacity from its baseline value. Divide by the **total baseline negative-electrode capacity** and multiply by 100. Repeat for silicon. These two percentage-point contributions should sum to the combined fractional loss expressed as a percentage.

As an independent comparison, compute each component’s loss relative to its own initial capacity and average the two percentages with equal weights. Subtract the actual combined loss. This shortcut implicitly assigns equal baseline shares.

## Where equal weighting matters

Each row averages the cell-level results within an experiment. Rounding can change the last digit of a sum.

| Experiment | Cells | Combined loss % | Graphite points | Silicon points | Equal-weight error, points |
|---|---:|---:|---:|---:|---:|
| 1 | 9 | 18.375 | 8.489 | 9.887 | +19.003 |
| 2,2 | 6 | 6.630 | 4.806 | 1.825 | +2.180 |
| 3 | 9 | 10.113 | 8.829 | 1.284 | −0.702 |
| 4 | 8 | 20.673 | 13.757 | 6.916 | +10.379 |
| 5 | 8 | 18.678 | 13.893 | 4.784 | +5.256 |

Across individuals the shortcut error ranges from −7.030 to +25.235 points. The correctly weighted calculation agrees with the supplied aggregate loss fraction multiplied by 100 within 0.000001 point. One fitted silicon component in experiment 3 increases relative to baseline. Retain its signed contribution during reconciliation. Clipping it to zero would break the identity.

Use the starting shares of each cell when rebuilding the total. A fitted component change can reflect the underlying optimization and its uncertainties. This accounting exercise does not identify a degradation mechanism or measure active material directly.

---

### Data and reproducibility

This is an independent secondary analysis of the [Imperial College 21700 cycling dataset](https://doi.org/10.5281/zenodo.10637534) by Niall Kirkaldy, Mohammad Amin Samieian, Gregory Offer, Monica Marinescu and Yatish Patel, version 1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [experiment descriptions](https://zenodo.org/records/10637534) and [original paper](https://doi.org/10.1016/j.jpowsour.2024.234185). Calculations and tables here are new. Cell letters are local to an experiment. Unless specified, the input is the per-cell CSV under Summary Data → Performance Summary in each experiment archive. The observations are laboratory measurements or published derived quantities, with no synthetic cells added.
