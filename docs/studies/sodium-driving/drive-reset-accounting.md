# Three singleton rows reset four cumulative counters

The discharge energy counter in bat6 ends at about 18.27 Wh. The increases across the complete file total 94.33 Wh after accounting for resets. A filter that removes steps containing just one sample can erase the evidence needed to reconstruct that total.

## Find the resets in the original sequence

Keep the entire CSV from its first data record, including preparation steps. Steps 8, 19 and 30 contain one row each. Charge capacity, discharge capacity, charge energy and discharge energy simultaneously read zero at each of them. In bat6, the discharge energy readings immediately before those rows are 31.21213, 22.31549 and 22.53648 Wh.

For each counter take the last minus the first reading and add the three pre-reset values. This measures the observed accumulation since the first row. Independently sum signed first differences except the transitions from a nonzero value to zero.

| Counter | bat6 corrected | bat5 corrected |
|---|---:|---:|
| Charge, Ah | 34.768113 | 8.807591 |
| Discharge, Ah | 29.091968 | 9.625436 |
| Charge, Wh | 112.839593 | 29.222150 |
| Discharge, Wh | 94.329350 | 30.215432 |

Both calculations agree within 10⁻⁸ in the printed units. The bat5 discharge energy change without the correction is only 5.855268 Wh.

## Why a negative change alone is insufficient

In bat5 the charge capacity also decreases by 0.0000002 Ah at data row 17,805 with the header excluded. The other counters do not reset there. Clipping every negative change increases the computed accumulation by that small amount. Treating every decline as a complete restart risks a much larger error.

Use the joint zero events for this export and retain other signed changes for review. The totals include the initial preparation and later recovery periods. They cannot be read as the energy demand of the driving blocks alone.

---

### Source and scope

Independent analysis of Shuquan Wang, Feng Gao, Hao Tian, Yusen Zhang and Wenjia Pan’s [sodium-ion driving records](https://doi.org/10.5281/zenodo.13836819) (2024, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)), associated with their [state-of-charge study](https://doi.org/10.1016/j.est.2024.112571). Use the two Driving_cycle_data_temp25 CSVs for bat6 and bat5. The three blocks A, B and C denote Step Index 9–15, 20–26 and 31–37. Match by step and within-step row unless specified. These checks concern the data and do not evaluate the published model.
