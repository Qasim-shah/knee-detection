# A mid-taper sampling change hides 296 mAh in a row average

Cycle 25 of file 5 has 123 rows in the voltage-controlled part of charge. Those rows occupy just under an hour. Averaging their current readings and multiplying by elapsed time gives 347.49 mAh. The exported charge counter increases by 643.72 mAh. The error is much larger than in either neighboring recording regime.

## Look inside the interval

Select the contiguous rows with control/V above 4 in each cycle. Measure elapsed time from the last preceding current-controlled row to the final selected row. Within the 123 selected rows, the 122 timestamp differences include twenty near 120 s, one hundred near 10 s, one near 47.57 s and one near 5.56 s. A simple row average disproportionately weights periods with denser logging.

For each cycle subtract the charge-counter increase from each of three estimates. The first uses row-mean current times duration. The second integrates adjacent currents by trapezoids, including the previous row as the left boundary. The third multiplies each recorded mean current by the seconds since the previous timestamp. Divide mA seconds by 3600 for mAh.

| Voltage-controlled row count | Cycles | Median row-average error | Median trapezoid error |
|---|---:|---:|---:|
| Below 100 | 123 | −7.505 mAh | +26.027 mAh |
| 100–199 | 1 | −296.228 mAh | +23.179 mAh |
| At least 200 | 782 | −0.657 mAh | +2.182 mAh |

The interval-weighted third estimate agrees with the counter to within 10⁻⁷ mAh in all 906 cases. Both the means and counters come from the same export, so this tests interpretation of a column rather than absolute accuracy.

## A practical diagnostic

Keep a histogram of timestamp gaps **inside** each phase. A single median interval for file 5 cycle 25 would suggest roughly ten seconds and hide the longer intervals. Flag mixed schedules before comparing row-average features across cycles.

---

### Source and method boundary

Independent analysis of Jiangong Zhu and colleagues’ [voltage-relaxation data](https://doi.org/10.5281/zenodo.6405084), version 2 ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). See the [associated study](https://www.nature.com/articles/s41467-022-29837-w). Use Dataset_1_NCA_battery, files CY25-05_1-#1 through #5 in numeric order. These are five selected records, with repeated cycles within each. The results do not evaluate the authors’ model.
