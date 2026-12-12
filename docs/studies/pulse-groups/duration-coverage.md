# Thirty readings admit sixteen pulses outside the thirty-second window

Of 530 observed pulses, 519 contain at least thirty readings. Only 503 have an assigned duration within 0.1 seconds of the nominal thirty. Every extra admission from the row-count rule fails the elapsed-time criterion.

## Build the comparison grid

Cross three cells with six nominal charge positions, three chamber temperatures, five current magnitudes and two directions. This gives 540 possible comparisons at the individual pulse level. Use the peak absolute current to identify magnitude within 0.25 A and starting chamber temperature within one degree. No two selected runs occupy the same position.

Count a pulse as duration-matched when the sum of recorded intervals assigned to it is between 29.9 and 30.1 seconds. A matched pair needs both directions in the same cell, position, temperature and magnitude.

| Position | Absent | Present outside window | Duration-matched | Matched pairs of 45 |
|---|---:|---:|---:|---:|
| 100% | 10 | 15 | 65 | 20 |
| 80% | 0 | 3 | 87 | 42 |
| 60% | 0 | 0 | 90 | 45 |
| 40% | 0 | 0 | 90 | 45 |
| 20% | 0 | 0 | 90 | 45 |
| 0% | 0 | 9 | 81 | 36 |

All ten absent combinations are positive pulses in the first position. The duration exceptions include eight runs shorter than 0.05 seconds and one longer than thirty seconds. Changing the tolerance to 0.05 or 0.5 seconds leaves the matched count at 503.

## Implications for a pooled estimate

Only 77 of the 90 position, temperature and magnitude combinations have both directions matched in all three cells. Summarizing all available pulses gives the central positions greater representation than the endpoints. Keep presence and duration flags separate to make that selection visible.

The full grid is a comparison design. An absent combination need not represent a recording failure or an intended test. The elapsed-time rule cannot establish why a pulse ended or validate the exact switching instant.

---

### Data and reproduction

Original secondary analysis of Robinson Medina, Alessio Alberto Lodge, Feye Hoekstra, Steven Wilkins, Damian Cupid, Akzhan Bekzhanov, Dominik Dvorak, Hansjörg Kapeller, Joze Moskon, Igor Mele and Tomaž Katrašnik, [Characterization, ageing and post-mortem dataset of commercial 58Ah prismatic NMC cells](https://doi.org/10.5281/zenodo.25019208), v2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use 3_Characterization.7z and its README_characterization.md. The [record overview](https://zenodo.org/records/25019208) describes three pristine cells, 4, 6 and 15. These calculations describe the released tables and do not generalize to other cells. For the five-column CSV files take the first data row as the time origin. Each subsequent time entry is an increment in seconds. Positive current denotes charge. Group consecutive readings by current above +0.1 A, below −0.1 A or inside that band. Assign each elapsed interval to the reading at its right endpoint, with zero duration for the first row. Use 5-HPPC. Assign short active runs under 35 s to nominal 100, 80, 60, 40, 20 and 0% groups in order, advancing after each discharge over 3,100 s. Match starting chamber temperature to the nearest of 25, 5 and 45 °C and peak absolute current to 5.8, 11.6, 29, 58 or 87 A. The labels describe sequence position only.
