# The nameplate denominator puts five pulse sequences on the wrong charge axis

The LIC cell is described as 280 Ah. Dividing the extracted charge by 280 Ah places the last negative pulse below zero remaining percent in every temperature file. Using the measured capacity at the corresponding temperature instead recovers a regular series from 95% down to 5%.

## Reconstruct the axis

In each HPPC file find the end of the long positive-current run containing more than 30,000 rows. Treat this instant as the full reference for the calculation. Starting with the next sample, accumulate minus current times the **actual** interval from the preceding timestamp divided by 3,600. Retain intervening rests and both signs of current.

Immediately before the first sample of each negative pulse, save the running Ah total Q. Calculate 100 × (1 − Q/C) twice, with C set to 280 Ah and to the matching row of LIC_capacity_analysis.csv. Compare against the ten descending charge coordinates in the HPPC table.

| °C | Q before last negative pulse, Ah | Last using 280 Ah | Last using measured capacity | Worst measured-axis error, percentage points |
|---|---:|---:|---:|---:|
| 15 | 284.031 | −1.440% | 5.015% | 0.0147 |
| 20 | 285.954 | −2.126% | 5.004% | 0.0043 |
| 25 | 287.211 | −2.575% | 4.994% | 0.0058 |
| 30 | 288.247 | −2.945% | 5.013% | 0.0132 |
| 35 | 288.544 | −3.051% | 5.001% | 0.0012 |

The largest error with the nominal denominator reaches 8.051 percentage points. Clipping negative values to zero would hide the failed reconstruction.

Store the reference instant and capacity with the normalized axis. The result establishes consistency with the tabulated coordinates, conditional on a full initial reference and signed integration. It does not independently measure the electrochemical state.

---

### Data and scope

Independent analysis of Robert Gray and Christopher Vagg’s [280 Ah prismatic LFP cell data](https://doi.org/10.5281/zenodo.20813753) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use capacity_hppc_entropy.zip for the TEMPEST LIC cell. Omit only separator rows with all four fields empty in the raw files. Temperature labels identify tests. The five temperatures do not represent five independent cells. In each XXC_hppc CSV classify readings above 1 A, below −1 A and between the two. Group consecutive equal classes. The 1,000-row runs are the twenty pulses, ordered as ten negative and positive pairs. Use the measured signs.
