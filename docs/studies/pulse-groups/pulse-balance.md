# The first group of test pulses removes about three ampere-hours

The first long discharge between pulse groups removes almost exactly 11.6 Ah in each cell. That is one fifth of the nominal 58 Ah capacity. A calculation using only this step lands at 80%. Including all the short current runs places the same point between 74.70% and 74.88% on that nominal scale.

## Maintain two running totals

Set both totals to 58 Ah immediately before the first test pulse. In the first calculation add only the signed Ah from each long intergroup discharge. In the second include every test pulse, even if its assigned duration is shorter than thirty seconds. Compute each contribution by multiplying current by elapsed seconds and dividing the sum by 3,600. Ignore the low-current runs, whose total signed contribution across each file is less than 0.00001 Ah in magnitude.

| Cell | First group discharge Ah | First group charge Ah | Net Ah | Next position on nominal scale |
|---|---:|---:|---:|---:|
| 4 | −4.787 | +1.745 | −3.041 | 74.76% |
| 6 | −4.786 | +1.813 | −2.972 | 74.88% |
| 15 | −4.783 | +1.712 | −3.071 | 74.70% |

Values are rounded separately. For cell 4 the full calculation gives 43.3587 Ah at the next group. Through the middle groups the short pulses nearly cancel, so the initial offset persists. At the nominal 20% position the same calculation gives 14.52% for cell 4.

## Test the boundary

Immediately before the last pulse group the second total is negative for every cell, ranging from −2.202 to −1.753 Ah. Repeating the calculation as one continuous sum of all active runs from the first pulse reproduces the final totals after the last group.

A negative balance exposes the limits of the assumed starting amount and scale. It is not a measured negative state of charge. Store protocol position and signed charge throughput separately. Recovering an actual state would require a justified initial condition, usable capacity and a model for charge accounting.

---

### Data and reproduction

Original secondary analysis of Robinson Medina, Alessio Alberto Lodge, Feye Hoekstra, Steven Wilkins, Damian Cupid, Akzhan Bekzhanov, Dominik Dvorak, Hansjörg Kapeller, Joze Moskon, Igor Mele and Tomaž Katrašnik, [Characterization, ageing and post-mortem dataset of commercial 58Ah prismatic NMC cells](https://doi.org/10.5281/zenodo.25019208), v2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use 3_Characterization.7z and its README_characterization.md. The [record overview](https://zenodo.org/records/25019208) describes three pristine cells, 4, 6 and 15. These calculations describe the released tables and do not generalize to other cells. For the five-column CSV files take the first data row as the time origin. Each subsequent time entry is an increment in seconds. Positive current denotes charge. Group consecutive readings by current above +0.1 A, below −0.1 A or inside that band. Assign each elapsed interval to the reading at its right endpoint, with zero duration for the first row. Use 5-HPPC. Assign short active runs under 35 s to nominal 100, 80, 60, 40, 20 and 0% groups in order, advancing after each discharge over 3,100 s. Match starting chamber temperature to the nearest of 25, 5 and 45 °C and peak absolute current to 5.8, 11.6, 29, 58 or 87 A. The labels describe sequence position only.
