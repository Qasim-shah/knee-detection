# A midpoint voltage correction misses the late discharge by more than 83 mV

For each of three LG M50 cells, take the difference between the lowest-rate and highest-rate discharge voltages halfway through their respective delivered capacities. Subtract that constant from the lower-rate trace. The resulting curve has a mean absolute discrepancy near 14 mV, but the error at 95% delivered exceeds 83 mV in every cell.

## Align on delivered fraction

Use the D runs in Cycle C 2 through 5. For each run divide every Capacity reading by its own last Capacity. Interpolate voltage linearly against this fraction at 5% steps from 5% through 95%. For each cell use cycle 2 as the reference.

Calculate the reference voltage minus the comparison voltage at 50% delivered. Hold that adjustment fixed and evaluate the other eighteen fractions. The table compares cycles 2 and 5 in millivolts.

| Cell | Midpoint adjustment | Actual gap at 95% | Mean absolute error | Best constant error |
|---|---:|---:|---:|---:|
| 02 | 291.71 | 205.93 | 14.05 | 13.91 |
| 03 | 280.94 | 197.63 | 13.49 | 13.45 |
| 04 | 278.77 | 195.13 | 13.83 | 13.68 |

The final column gives the smallest possible mean absolute error for a constant adjustment on those eighteen evaluation points. Take their median voltage gap. Trying each observed gap as a candidate independently reproduces the minimum. This is an in-sample lower bound on error, calculated after seeing the evaluation points.

## Check another rate

With cycle 3 as the comparison instead, the midpoint adjustments range from 90.17 to 93.44 mV. The largest absolute errors are between 26.05 and 29.46 mV. One global error average obscures where the correction fails.

An adjustment can be close to the best constant on average while missing a specific region badly. Report the gap by delivered fraction. This normalization requires the complete discharge total and cannot locate the same fraction prospectively without an additional capacity estimate.

---

### Data and scope

Original secondary analysis of Chang-Hui Chen, Ferran Brosa Planella, Kieran O’Regan, Dominika Gastol, W. Dhammika Widanage and Emma Kendrick, [LG M50 validation experiments](https://doi.org/10.5281/zenodo.4032561), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [associated paper](https://doi.org/10.1149/1945-7111/ab9050). Use cells 02–04 and the recorded order in each file. All three files follow the same rate sequence. These observations cannot isolate a causal rate effect from test history.
