# An 86.61 Ah shift into the upper voltage band accompanies a 4.71 Ah total change

The total discharge capacity rises only modestly between the 15 and 35 °C LIC files. The amount recorded at or above 3.3 V changes much more. A banded accounting shows where the apparent discrepancy goes.

## Partition each discharge without fitting a curve

Select rows where Current_A is less than −1 in each capacity file. Assign each one-second reading to a band using its recorded Voltage_V. Include lower boundaries and exclude upper boundaries. Add the absolute current divided by 3,600 for each row to obtain Ah. Verify that all bands together reproduce the unpartitioned sum within 10⁻⁷ Ah.

| Test °C | Below 3.0 V | 3.0–3.2 V | 3.2–3.3 V | At least 3.3 V |
|---|---:|---:|---:|---:|
| 15 | 9.72 | 56.44 | 231.59 | 1.28 |
| 20 | 9.05 | 51.09 | 239.02 | 1.85 |
| 25 | 8.93 | 48.64 | 199.28 | 45.45 |
| 30 | 8.57 | 46.57 | 174.10 | 74.22 |
| 35 | 8.53 | 45.13 | 162.19 | 87.88 |

Using unrounded sums, the three lower bands lose 1.190, 11.309 and 69.402 Ah from the first file to the last. These reductions offset most of the 86.606 Ah increase in the upper band.

## Move one boundary

Counting all observations at or above 3.20 V yields a difference of 17.20 Ah between the two files. Move the boundary to 3.19 V and the difference becomes 16.28 Ah. At 3.21 V it is 20.80 Ah. Small changes in a reporting boundary can materially change the comparison.

The bands describe the measured voltage during discharge. A shift into a band does not identify extra stored charge, energy conversion efficiency or a change in equilibrium voltage. State the boundary with the statistic and report the full sum alongside it.

---

### Data and scope

Independent analysis of Robert Gray and Christopher Vagg’s [280 Ah prismatic LFP cell data](https://doi.org/10.5281/zenodo.20813753) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use capacity_hppc_entropy.zip for the TEMPEST LIC cell. Omit only separator rows with all four fields empty in the raw files. Temperature labels identify tests. The five temperatures do not represent five independent cells.
