# The largest pulse starts 84 minutes after the smallest

An amplitude comparison inside the same nominal temperature and charge group also compares two different times. For the matched central groups in the NEXTBMS pulse experiment, the 87 A pulse always follows the 5.8 A pulse by approximately 84 minutes. The cell temperature at the first sample is higher in 51 of 54 comparisons.

## Hold the recorded conditions fixed

Use nominal positions 60%, 40% and 20%. Cross the three cells, three chamber settings and two pulse directions. Each of the 54 sequences has five magnitudes with assigned durations within 0.1 seconds of thirty. Their first active samples occur in ascending order of magnitude.

Within each sequence subtract the time at the first sample of the 5.8 A run from that of the 87 A run. Repeat for both temperature channels, using their first samples rather than the maximum or the end. The time separations span 5,039.856 to 5,040.001 seconds. Every matched difference in the chamber channel is zero.

| Chamber setting | Mean cell difference in °C | Negative current only | Positive current only | Cells warmer at larger pulse, by pair |
|---|---:|---:|---:|---:|
| 5 °C | +0.372 | +0.278 | +0.467 | 18 of 18 |
| 25 °C | +0.194 | +0.144 | +0.244 | 18 of 18 |
| 45 °C | +0.128 | +0.078 | +0.178 | 15 of 18 |

The three exceptions all occur at 45 °C. Two recorded differences are −0.1 °C and one is zero. The small changes should be read in light of the reported temperature precision.

## What a paired model cannot remove

Matching the cell, direction and nominal state eliminates several sources of variation but leaves amplitude and order aligned. A higher initial value could reflect preceding pulses or other changes over time. These observations cannot distinguish those explanations. Include the observed initial temperature and elapsed time when reporting an amplitude comparison. An independent order effect would require additional variation in the sequence.

---

### Data and reproduction

Original secondary analysis of Robinson Medina, Alessio Alberto Lodge, Feye Hoekstra, Steven Wilkins, Damian Cupid, Akzhan Bekzhanov, Dominik Dvorak, Hansjörg Kapeller, Joze Moskon, Igor Mele and Tomaž Katrašnik, [Characterization, ageing and post-mortem dataset of commercial 58Ah prismatic NMC cells](https://doi.org/10.5281/zenodo.25019208), v2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use 3_Characterization.7z and its README_characterization.md. The [record overview](https://zenodo.org/records/25019208) describes three pristine cells, 4, 6 and 15. These calculations describe the released tables and do not generalize to other cells. For the five-column CSV files take the first data row as the time origin. Each subsequent time entry is an increment in seconds. Positive current denotes charge. Group consecutive readings by current above +0.1 A, below −0.1 A or inside that band. Assign each elapsed interval to the reading at its right endpoint, with zero duration for the first row. Use 5-HPPC. Assign short active runs under 35 s to nominal 100, 80, 60, 40, 20 and 0% groups in order, advancing after each discharge over 3,100 s. Match starting chamber temperature to the nearest of 25, 5 and 45 °C and peak absolute current to 5.8, 11.6, 29, 58 or 87 A. The labels describe sequence position only.
