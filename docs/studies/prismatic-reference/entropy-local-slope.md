# A nearly zero temperature coefficient conceals a reversal

At a state of charge of 0.7 the LIC entropy table lists a voltage coefficient of 0.975 µV/K. The four adjacent temperature intervals instead give slopes ranging from −27.32 to +23.44 µV/K. A single small coefficient can arise when substantial local changes cancel.

## Reconstruct the fitted coefficient

In LIC_entropy_analysis.csv arrange the five reported end-of-hold voltages in temperature order from 5 to 45 °C. Convert volts to microvolts. Subtract 25 from each temperature, multiply each centered temperature by its voltage and sum. Divide by 1,000, the sum of squared temperature deviations. This gives the least-squares slope with an intercept.

| State of charge | Reported µV/K | Reconstructed | Two endpoints only |
|---|---:|---:|---:|
| 0.1 | −97.9 | −97.854 | −99.611 |
| 0.3 | −27.3 | −27.342 | −27.341 |
| 0.5 | 154 | 153.906 | 152.344 |
| 0.7 | 0.975 | 0.975 | 0.489 |
| 0.9 | 20.1 | 20.120 | 20.021 |

## Where cancellation occurs

Compute each adjacent voltage change divided by 10 K. Their weighted mean with weights 2, 3, 3 and 2 reproduces the fitted coefficient in every row. For 0.7 these slopes in ascending temperature order are +23.44, +9.75, −3.91 and −27.32 µV/K. The 25 °C reading sits about 156 µV above the fitted line at its center.

At 0.9 even the close agreement between the endpoint and fitted estimates misses a sign reversal in the final interval. Include the individual finite differences when interpreting local behavior. The five end-of-hold readings per charge level provide no replication for separating curvature from drift or measurement noise.

---

### Data and scope

Independent analysis of Robert Gray and Christopher Vagg’s [280 Ah prismatic LFP cell data](https://doi.org/10.5281/zenodo.20813753) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use capacity_hppc_entropy.zip for the TEMPEST LIC cell. Omit only separator rows with all four fields empty in the raw files. Temperature labels identify tests. The five temperatures do not represent five independent cells.
