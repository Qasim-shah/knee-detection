# A standard-control temperature comparison changes sign in three of nine omissions

At the last standard-control check the mean reported state of health of the 10 °C group trails the 40 °C group by 1.36 percentage points. Their medians put the 10 °C group slightly ahead. With only three cells per group it is possible to inspect every omission of one cell from each side.

## Use the final check separately within each experiment

Take 100 × SoH at set 9 for the drive-cycle control and set 15 for the standard control. Within each experiment use A, B and C at 10 °C, D and E at 25 °C, and F, G and H at 40 °C. Compute the first named group’s mean minus the second. Repeat after removing each possible pair of one observation per group.

| Comparison | Full difference | Smallest after omissions | Largest after omissions | Positive cases |
|---|---:|---:|---:|---:|
| Drive-cycle 10 minus 40 | −12.16 | −21.15 | −7.15 | 0 of 9 |
| Standard 10 minus 40 | −1.36 | −2.54 | +0.64 | 3 of 9 |
| Drive-cycle 25 minus 40 | +3.88 | +3.62 | +4.11 | 6 of 6 |
| Standard 25 minus 40 | +4.20 | +3.75 | +4.73 | 6 of 6 |

## Which observations drive the sign?

At standard set 15 the 10 °C readings are 72.23%, 77.25% and 77.78%. Removing the lowest leaves a mean of about 77.52%, higher than any of the three possible two-cell means at 40 °C. The full median difference is +0.29 point. The drive-cycle comparison keeps its negative sign even in its most favorable omission.

The omission cases share observations and are not independent experiments. Their range describes sensitivity to membership. The two protocols reach different final sets, so these within-control contrasts cannot establish an effect of temperature across equal exposure.

---

### Data and reproducibility

This is an independent secondary analysis of the [Imperial College 21700 cycling dataset](https://doi.org/10.5281/zenodo.10637534) by Niall Kirkaldy, Mohammad Amin Samieian, Gregory Offer, Monica Marinescu and Yatish Patel, version 1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [experiment descriptions](https://zenodo.org/records/10637534) and [original paper](https://doi.org/10.1016/j.jpowsour.2024.234185). Calculations and tables here are new. Cell letters are local to an experiment. Use experiments 4 and 5, the drive-cycle and standard controls. Read the per-cell Performance Summary files and, where indicated, Ageing Sets Summary → Summary per Set. The two controls have different schedules and separate cells.
