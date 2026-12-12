# A twenty-interval plot reverses the ordering of two voltage gaps

Across the full slow-sweep files, the mean voltage separation of charge and reversed discharge is 36.046 mV for NMC532 and 31.150 mV for graphite. Reading both curves at five-percent intervals makes graphite appear slightly higher. The first one percent of the NMC532 curve accounts for over fourteen percent of its integrated gap.

## Use every bend in both curves

Read the fCharge and fDischarge CSV files separately for each electrode. Divide each specific capacity by the final value in its file. Retain the last reading at zero, the only duplicated capacity coordinate in each file. For discharge replace the normalized coordinate with one minus itself and sort in ascending order.

Combine both coordinate lists, dropping duplicate coordinates. Linearly interpolate the two voltages at every point of the combined list. Subtract discharge from charge and integrate these differences by trapezoids over the unit interval. All differences are positive here. Check the result by integrating each original voltage against its unscaled capacity and subtracting the two integrals after division by their respective capacity spans.

| Integration grid | Graphite in mV | NMC532 in mV |
|---|---:|---:|
| All breakpoints | 31.150 | 36.046 |
| 10 uniform intervals | 32.808 | 32.155 |
| 20 uniform intervals | 31.334 | 31.184 |
| 100 uniform intervals | 30.595 | 33.577 |
| 1,000 uniform intervals | 31.084 | 35.885 |

## Locate the missed area

Insert interpolated points at 0.01 and 0.99 into the combined grid. For NMC532 the first and last percent contribute 14.09% and 0.63% of the area. For graphite those shares are 1.11% and 4.82%. The NMC532 error actually grows from ten to twenty intervals.

Keep the original breakpoints for integration even when the display uses fewer points. Normalizing each sweep separately matches fractional progress. It does not establish matched stoichiometry or make this voltage separation a direct measurement of full-cell energy loss.

---

### Data and reproduction

Original secondary analysis of Robinson Medina, Alessio Alberto Lodge, Feye Hoekstra, Steven Wilkins, Damian Cupid, Akzhan Bekzhanov, Dominik Dvorak, Hansjörg Kapeller, Joze Moskon, Igor Mele and Tomaž Katrašnik, [Characterization, ageing and post-mortem dataset of commercial 58Ah prismatic NMC cells](https://doi.org/10.5281/zenodo.25019208), v2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [record](https://zenodo.org/records/25019208) and README_half_cell_OCP.md in 2_HalfCell.7z. The graphite and NMC532 half cells use electrodes from a single pristine cell.
