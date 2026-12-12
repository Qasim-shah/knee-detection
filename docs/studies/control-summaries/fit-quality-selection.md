# A 10 mV fit screen raises one final health mean by almost seven points

Filtering on open-circuit voltage fit quality can change the apparent health of the retained cells. At the final drive-cycle check a 10 mV screen removes half the cells and raises the mean reported state of health from 79.07% to 85.99%. Applied to the standard control, it removes an entire temperature group.

## Evaluate the same rule at different checkpoints

Convert RMSE of OCV-fitting from V to mV. Keep a row only when its error is strictly below the selected cutoff. Average 100 × SoH over the retained cells at that checkpoint. Do not require that a cell has passed at earlier times. Each unrestricted checkpoint contains eight cells.

| Control and set | All, % | Under 10 mV, % | Retained |
|---|---:|---:|---:|
| Drive-cycle 4 | 90.709 | 90.709 | 8 |
| Drive-cycle 8 | 82.408 | 82.237 | 4 |
| Drive-cycle 9 | 79.074 | 85.992 | 4 |
| Standard 8 | 84.040 | 84.040 | 8 |
| Standard 15 | 77.656 | 77.980 | 5 |

The same retained count at drive-cycle sets 8 and 9 conceals very different selection effects. At set 9 the two lowest health values, 62.61% and 60.74%, both fall outside the screen.

## Check group coverage and cutoff sensitivity

At standard set 15 the omitted cells are F, G and H, the three 40 °C labels. Their errors range from 13.26 to 13.90 mV. A small change in the overall mean therefore gives little assurance that every condition is represented.

Tightening the screen to 9 mV leaves zero standard observations at set 15. Relaxing it to 12 mV restores all eight drive-cycle observations at set 9. These are sensitivity cutoffs without a specified physical tolerance. Keep the unfiltered summary and report the membership of each screened estimate.

---

### Data and reproducibility

This is an independent secondary analysis of the [Imperial College 21700 cycling dataset](https://doi.org/10.5281/zenodo.10637534) by Niall Kirkaldy, Mohammad Amin Samieian, Gregory Offer, Monica Marinescu and Yatish Patel, version 1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [experiment descriptions](https://zenodo.org/records/10637534) and [original paper](https://doi.org/10.1016/j.jpowsour.2024.234185). Calculations and tables here are new. Cell letters are local to an experiment. Use experiments 4 and 5, the drive-cycle and standard controls. Read the per-cell Performance Summary files and, where indicated, Ageing Sets Summary → Summary per Set. The two controls have different schedules and separate cells.
