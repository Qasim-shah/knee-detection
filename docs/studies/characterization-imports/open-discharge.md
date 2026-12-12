# One discharge already in progress reverses a comparison of two rates

Across three constant-current files the mean observed discharge amount at 58 A exceeds the mean at 5.8 A by 0.901 Ah. Restrict the analysis to the two cells with a visible transition into every selected discharge and the difference is −2.304 Ah.

## Rebuild the comparison from current

Use the 3-CC_cycles files. Select negative-current runs longer than 2,000 seconds with peak absolute current within 0.2 A of 5.8, 11.6, 29 or 58 A. Each cell contributes one run at each level. Chamber readings stay between 24 and 26 °C for these runs.

Negate the sum of current times the recorded interval and divide by 3,600. Report the observed amount in Ah. Verify the difference of the two outer column means against the mean of the paired differences.

| Cell | 5.8 A | 11.6 A | 29 A | 58 A |
|---|---:|---:|---:|---:|
| 4 | 50.706 | 59.996 | 58.706 | 58.018 |
| 6 | 60.788 | 60.418 | 59.118 | 58.381 |
| 15 | 60.579 | 60.243 | 59.033 | 58.377 |

## Check what the first row represents

Cell 4 starts on December 5, 2023, already discharging at about 5.8 A. Its first voltage is 4.1021 V. Cells 6 and 15 start on November 23 and include more than a million earlier observations before their selected 5.8 A runs. The corresponding first voltages are 4.3210 and 4.3199 V. All three selected discharges end at 2.75 V.

The common ending voltage cannot establish a common starting state. Label the cell 4 amount as observed from the file boundary. For a paired sensitivity analysis remove that cell at both rates. The sign reversal demonstrates dependence on the selection rule. It cannot determine the unrecorded charge, show how cell 4 would compare from a matched start or isolate a causal effect of current.

---

### Data and reproduction

Original secondary analysis of Robinson Medina, Alessio Alberto Lodge, Feye Hoekstra, Steven Wilkins, Damian Cupid, Akzhan Bekzhanov, Dominik Dvorak, Hansjörg Kapeller, Joze Moskon, Igor Mele and Tomaž Katrašnik, [Characterization, ageing and post-mortem dataset of commercial 58Ah prismatic NMC cells](https://doi.org/10.5281/zenodo.25019208), v2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use 3_Characterization.7z and its README_characterization.md. The [record overview](https://zenodo.org/records/25019208) describes three pristine cells, 4, 6 and 15. These calculations describe the released tables and do not generalize to other cells. For the five-column CSV files take the first data row as the time origin. Each subsequent time entry is an increment in seconds. Positive current denotes charge. Group consecutive readings by current above +0.1 A, below −0.1 A or inside that band. Assign each elapsed interval to the reading at its right endpoint, with zero duration for the first row.
