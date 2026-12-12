# Four low readings fail confirmation for two different reasons

At least one C/10 capacity measurement reaches 85% or less of the first reading in 28 of 40 cell histories. Requiring two adjacent low measurements leaves **24 confirmed histories**. All four changes occur in experiment 3, where the distinction between an observed rebound and an unfinished run matters.

## Define the decision before scanning

Use each complete performance summary in order of ageing set. Confirm that the first set is zero and set numbers advance by one. Let the threshold be 0.85 times the first C/10 reading in that file. Keep the unrounded values.

For a two-check rule, count a run only if two successive sets are at or below the threshold. A missing value or skipped set would break the run. Record the first low set as the upper endpoint of the possible transition interval and its predecessor as the open lower endpoint. The second low set is the first time the decision can be made. An independent search over adjacent Boolean pairs gives the same decisions and brackets as a running counter.

| Experiment | Never low | Low at end only | Low then above | Confirmed |
|---|---:|---:|---:|---:|
| 1 | 1 | 0 | 0 | 8 |
| 2 | 6 | 0 | 0 | 0 |
| 3 | 2 | 2 | 2 | 3 |
| 4 | 3 | 0 | 0 | 5 |
| 5 | 0 | 0 | 0 | 8 |

## Check the exceptions

Cell 3D moves from 85.435% to 83.536% and back to 85.579%. Cell 3I also returns above the threshold. A one-check decision for either would survive in the label after the observed recovery.

Cells 3C and 3G first reach the threshold at their final checks, sets 10 and 11 respectively. Their next values are unknown. A negative label would assume information that the files do not contain.

Store the last observed set, confirmation status and bracket separately. The two-check definition is an analytical choice. It can miss real short excursions, and set numbers do not imply a common calendar duration across experiments.

---

### Data and reproducibility

This is an independent secondary analysis of the [Imperial College 21700 cycling dataset](https://doi.org/10.5281/zenodo.10637534) by Niall Kirkaldy, Mohammad Amin Samieian, Gregory Offer, Monica Marinescu and Yatish Patel, version 1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [experiment descriptions](https://zenodo.org/records/10637534) and [original paper](https://doi.org/10.1016/j.jpowsour.2024.234185). Calculations and tables here are new. Cell letters are local to an experiment. Unless specified, the input is the per-cell CSV under Summary Data → Performance Summary in each experiment archive. The observations are laboratory measurements or published derived quantities, with no synthetic cells added.
