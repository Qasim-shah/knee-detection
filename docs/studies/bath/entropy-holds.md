# One entropy coefficient changes sign when a temperature hold is removed

A coefficient in a lookup table can be numerically reproducible yet fragile. At 70% state of charge, a straight line through five open-circuit voltages gives **+0.975 µV/K**. Two of the five fits made after removing one observation give a negative slope. The other four charge levels retain their respective signs throughout.

## Reconstruct the slope

Use LIC_entropy_analysis.csv in capacity_hppc_entropy.zip. Each row contains voltages at 45, 35, 25, 15 and 5 °C after the temperature holds. Use the nominal hold temperatures and voltages in volts, fitting a separate intercept and slope at each state of charge. Temperature differences in degrees Celsius have the same size as kelvin differences.

Subtract 25 from each hold temperature. The resulting values are 20, 10, 0, −10 and −20. Multiply each by its corresponding voltage, sum the products and divide by the sum of squared offsets, 1,000. Multiply the resulting V/K by one million for the table. For the four-point fits, recalculate the temperature mean and denominator after each omission.

| State of charge | Published µV/K | Reconstructed µV/K | Range after one omission, µV/K |
|---|---:|---:|---:|
| 10% | −97.9 | −97.854 | −106.838 to −85.356 |
| 30% | −27.3 | −27.342 | −27.735 to −26.951 |
| 50% | 154 | 153.906 | 149.219 to 161.719 |
| 70% | 0.975 | 0.975 | −6.836 to 9.759 |
| 90% | 20.1 | 20.120 | 9.768 to 30.670 |

## Why two endpoints do not settle the question

At 70%, using just the 45 and 5 °C readings gives +0.489 µV/K, roughly half the five-point estimate. The 25 °C reading exceeds both endpoint voltages. A line spanning the entire range compresses that interior structure into a very small slope.

For a model that depends on sign, preserve the measured voltage curve alongside the coefficient and flag the 70% entry for sensitivity analysis. The omission range describes dependence on the available holds. It is not a confidence interval. Without repeated holds or independent error estimates, this exercise cannot distinguish curvature, relaxation and instrument variation.

---

### Source and scope

Robert Gray and Christopher Vagg, University of Bath, [280 Ah prismatic LFP cell, characterisation and aging data](https://doi.org/10.5281/zenodo.20813753), Zenodo v2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This secondary analysis uses the TEMPEST LIC cell record. The calculations and tables here are new. The source contains a single cell, so repeat observations cannot establish between-cell variability.
