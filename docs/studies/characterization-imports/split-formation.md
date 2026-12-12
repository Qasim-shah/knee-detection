# A second charge after an hour of rest closes most of a 1.53 Ah gap

A simple formation parser that keeps the long charge and the next discharge reports a median of 1.528 Ah more output than input. Each long charge is followed by another positive-current run. Adding that second contribution reduces the median residual to 0.020 Ah.

## Pair by sequence

Use the 1-Formation files for cells 4, 6 and 15. Set low-current runs aside while preserving their location. The remaining pattern in each file is one initial discharge followed by five repetitions of two positive runs and one negative run. Each pair of positive runs has a low-current separation within one second of an hour.

Skip the initial discharge because there is no matching charge. Exclude any triple whose discharge has more than 20,000 seconds of assigned intervals. This excludes the last triple in each file, where a long timestamp gap would otherwise be counted as discharge time. The other twelve triples are the analysis set.

For each run sum current times its assigned interval, divide by 3,600 and take the magnitude in Ah. Subtract the first charge from the discharge, then repeat after adding the second charge to the input.

| Cell | Mean second charge | Mean original residual | Mean revised residual |
|---|---:|---:|---:|
| 4 | 1.534 Ah | 1.550 Ah | 0.016 Ah |
| 6 | 1.482 Ah | 1.512 Ah | 0.030 Ah |
| 15 | 1.553 Ah | 1.577 Ah | 0.023 Ah |

## Check how much is still unexplained

The two residuals differ by exactly the second charge in every triple before rounding. Every revised residual remains positive, ranging from 0.0136 to 0.0442 Ah. The median discharge-to-input ratio moves from 102.687% to 100.034%.

Retain separate run identifiers and an additional grouping key for the overall charge. The arithmetic identifies the principal omitted term. It cannot explain the remaining positive balance, validate sensor offsets or show that the compared phases begin and end at identical electrochemical states.

---

### Data and reproduction

Original secondary analysis of Robinson Medina, Alessio Alberto Lodge, Feye Hoekstra, Steven Wilkins, Damian Cupid, Akzhan Bekzhanov, Dominik Dvorak, Hansjörg Kapeller, Joze Moskon, Igor Mele and Tomaž Katrašnik, [Characterization, ageing and post-mortem dataset of commercial 58Ah prismatic NMC cells](https://doi.org/10.5281/zenodo.25019208), v2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use 3_Characterization.7z and its README_characterization.md. The [record overview](https://zenodo.org/records/25019208) describes three pristine cells, 4, 6 and 15. These calculations describe the released tables and do not generalize to other cells. For the five-column CSV files take the first data row as the time origin. Each subsequent time entry is an increment in seconds. Positive current denotes charge. Group consecutive readings by current above +0.1 A, below −0.1 A or inside that band. Assign each elapsed interval to the reading at its right endpoint, with zero duration for the first row.
