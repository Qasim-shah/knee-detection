# A charging signature hidden in two feature columns

Dividing accumulated charge by elapsed time reconstructs a narrow current signature in the processed XJTU records. Most values cluster near 4 or 6. Ten consecutive rows near 2 occur together at the beginning of a single file. A per-file median hides that transition.

## Make the units explicit

Use the columns CC Q and CC charge time from all 55 files. Interpret the first as Ah and the second as seconds for this dimensional check. Multiply the first by 3,600 and divide by the second. Every duration is positive. The resulting quantity is an implied average current in amperes under these unit assumptions.

Compute a median separately for each file. For a second view, assign each row to its nearest integer ampere. File groups below use the original filename prefixes.

| Group | Range of file medians | Rows near 2 | Rows near 4 | Rows near 6 |
|---|---:|---:|---:|---:|
| 2C | 4.0000–4.0008 | 0 | 3,120 | 0 |
| 3C | 5.9984–6.0014 | 0 | 0 | 3,487 |
| R2.5 | 4.0000–4.0004 | 0 | 4,434 | 0 |
| R3 | 4.0000–4.0000 | 0 | 4,575 | 0 |
| RW | 5.9986–6.0014 | 10 | 0 | 1,525 |
| Sim_satellite | 4.0000–4.0008 | 0 | 6,146 | 0 |

## Inspect the exceptions before assigning a protocol

Rows 1–10 in RW_battery-1 give 1.9963 to 2.0039. The other RW records round to 6. A separate distance check finds only one row in the entire export more than 0.1 from its nearest integer. It is Sim_satellite_battery-2, position 729, with 3.8428. The ten-row segment therefore looks internally consistent by this criterion even though it differs from its surrounding group.

Preserve the ratio and consecutive run lengths as provenance checks. The two columns can jointly encode protocol information, so a model using both may distinguish groups without learning age. This calculation neither proves a mislabeled protocol nor measures instantaneous current. Only a raw-channel comparison could resolve whether window selection or a genuine operating change produced the exceptions.

---

### Data provenance

Independent analysis of Fujin Wang’s [XJTU dataset](https://doi.org/10.5281/zenodo.10963339), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), using the authors’ [55 processed CSV files pinned to cc3cc50](https://github.com/wang-fujin/PINN4SOH/tree/cc3cc5053caf38f04e0665f7f88cb109144d035e/data/XJTU%20data). See [Wang and colleagues’ methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC11109204/). The calculations and tables here are new. Treat each file as a separate trajectory and number the data rows from one, excluding the header. The tables have no explicit physical cycle index. Row positions describe the released export.
