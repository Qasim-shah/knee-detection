# A geometric midpoint improves all 30 resistance estimates but leaves a bias

The LIC pulse summary reports R0 at five temperatures and ten states of charge. Each interior temperature can be hidden and predicted from its two immediate neighbors. The geometric midpoint reduces the error in every comparison, yet even its smallest residual has the same sign as the largest.

## Hold the charge coordinate fixed

Read R0_Ohm from LIC_hppc_analysis.csv and multiply by one million to obtain µΩ. For each state of charge from 0.05 through 0.95 at increments of 0.10, hide one of the 20, 25 or 30 °C entries at a time. Take the arithmetic mean of the values five degrees cooler and warmer. Separately use the square root of their product, equivalent to interpolating the logarithm.

Subtract the held-out value from each prediction and average the absolute residuals for each temperature.

| Hidden temperature | Arithmetic MAE, µΩ | Geometric MAE, µΩ |
|---|---:|---:|
| 20 °C | 14.413 | 8.618 |
| 25 °C | 6.012 | 2.426 |
| 30 °C | 11.394 | 9.522 |
| All 30 cases | 10.606 | 6.855 |

## Why a win can coexist with systematic error

Both predictions are above the observation in all 30 cases. The geometric mean of two distinct positive values is smaller than their arithmetic mean. Here that reduction always moves toward the observed value without crossing it. The largest error for both methods occurs at 20 °C and state of charge 0.55. It falls from 17.093 to 10.766 µΩ.

Averages alone would conceal how consistently the interpolants overestimate the table. Report the signed residuals with any reconstructed entries. The comparison uses overlapping neighbors and one fitted parameter per condition on a single cell. It does not test extrapolation to the ends of the temperature range or prediction on another cell.

---

### Data and scope

Independent analysis of Robert Gray and Christopher Vagg’s [280 Ah prismatic LFP cell data](https://doi.org/10.5281/zenodo.20813753) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use capacity_hppc_entropy.zip for the TEMPEST LIC cell. Omit only separator rows with all four fields empty in the raw files. Temperature labels identify tests. The five temperatures do not represent five independent cells.
