# The taper offsets almost a quarter of early constant-current capacity loss

In all five files, the charge accumulated before voltage control declines faster than the total charge. Comparing cycles 1–10 with 91–100, the subsequent taper adds enough extra capacity to offset 22.49% to 24.56% of that initial-phase decline. By cycles 137–146 the compensation is smaller in every file.

## Separate two parts of the same counter

Within each cycle take Q charge at the last row with control/mA equal to 1750. Call that the initial contribution. Subtract it from Q charge at the last voltage-controlled row to obtain the taper contribution. Take means over ten consecutive cycles, then subtract the early mean from each later mean.

Divide the increase in taper contribution by the loss of initial contribution. The table uses the first ten cycles as the common reference. Signed changes are in mAh.

| File | Initial change by 100 | Taper change by 100 | Total change by 100 | Offset by 100 | Offset by 146 |
|---|---:|---:|---:|---:|---:|
| 1 | −354.32 | +79.67 | −274.65 | 22.49% | 11.56% |
| 2 | −307.13 | +70.89 | −236.25 | 23.08% | 14.40% |
| 3 | −354.77 | +87.13 | −267.65 | 24.56% | 18.92% |
| 4 | −421.98 | +97.58 | −324.40 | 23.13% | 18.63% |
| 5 | −420.97 | +98.32 | −322.65 | 23.36% | 18.72% |

## Check against a separate counter

In the first comparison the changes in mean discharge capacity agree with changes in total charge within 2.4 mAh for each file. In file 4, for example, discharge falls 322.08 mAh while the early phase alone loses 421.98 mAh.

The later comparison stops at 146 because that is the last cycle of the shortest history. These windows separate phase allocation from total change on a common schedule. They cannot identify the mechanism of fade. A feature extracted only before the taper needs calibration against the intended full-cycle target.

---

### Source and method boundary

Independent analysis of Jiangong Zhu and colleagues’ [voltage-relaxation data](https://doi.org/10.5281/zenodo.6405084), version 2 ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). See the [associated study](https://www.nature.com/articles/s41467-022-29837-w). Use Dataset_1_NCA_battery, files CY25-05_1-#1 through #5 in numeric order. These are five selected records, with repeated cycles within each. The results do not evaluate the authors’ model.
