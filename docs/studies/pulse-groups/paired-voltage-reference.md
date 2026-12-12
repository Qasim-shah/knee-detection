# Reusing the discharge baseline reverses 43 pulse comparisons

In 43 of 135 matched pairs the larger voltage excursion switches direction when both pulses are measured from one shared baseline. Even after requiring both comparisons to have a margin greater than 1 mV, 23 reversals remain.

## Define the two references

Use the 60%, 40% and 20% positions. Match negative and positive pulses by cell, position, chamber temperature and nominal magnitude. Each pulse lasts within 0.1 seconds of thirty. The negative pulse comes first in each pair.

Measure the discharge drop from the last low-current voltage before discharge to the final discharge sample. Measure the charge rise from the last low-current voltage before charge to the final charge sample. Subtract the drop from the rise. Repeat using the earlier discharge baseline for both. Compare signs in decimal arithmetic, treating zero as a tie.

| Magnitude | Median separate result in mV | Median shared result in mV | Reversals out of 27 |
|---|---:|---:|---:|
| 5.8 A | −0.1 | −1.2 | 10 |
| 11.6 A | −0.1 | −2.7 | 7 |
| 29 A | −0.7 | −6.1 | 8 |
| 58 A | −2.7 | −11.3 | 9 |
| 87 A | −5.2 | −16.4 | 9 |

## A case that survives rounding

At 60% and 5 °C, cell 6 discharges from 3.7808 to 3.4438 V in the 87 A comparison. Its charge rises from 3.7566 to 4.1049 V. The separate excursions are 337.0 and 348.3 mV, a difference of +11.3 mV. The shared reference gives −12.9 mV.

The change of −24.2 mV equals the second starting voltage minus the first. This identity holds across all 135 pairs. Preserve both pre-pulse observations. The shared comparison includes the voltage change between starts, while the separate calculation measures excursions from local conditions. Neither calculation alone establishes an intrinsic difference in resistance between directions.

---

### Data and reproduction

Original secondary analysis of Robinson Medina, Alessio Alberto Lodge, Feye Hoekstra, Steven Wilkins, Damian Cupid, Akzhan Bekzhanov, Dominik Dvorak, Hansjörg Kapeller, Joze Moskon, Igor Mele and Tomaž Katrašnik, [Characterization, ageing and post-mortem dataset of commercial 58Ah prismatic NMC cells](https://doi.org/10.5281/zenodo.25019208), v2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use 3_Characterization.7z and its README_characterization.md. The [record overview](https://zenodo.org/records/25019208) describes three pristine cells, 4, 6 and 15. These calculations describe the released tables and do not generalize to other cells. For the five-column CSV files take the first data row as the time origin. Each subsequent time entry is an increment in seconds. Positive current denotes charge. Group consecutive readings by current above +0.1 A, below −0.1 A or inside that band. Assign each elapsed interval to the reading at its right endpoint, with zero duration for the first row. Use 5-HPPC. Assign short active runs under 35 s to nominal 100, 80, 60, 40, 20 and 0% groups in order, advancing after each discharge over 3,100 s. Match starting chamber temperature to the nearest of 25, 5 and 45 °C and peak absolute current to 5.8, 11.6, 29, 58 or 87 A. The labels describe sequence position only.
