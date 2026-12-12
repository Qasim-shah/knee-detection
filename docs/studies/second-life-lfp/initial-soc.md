# The first SOC value alone recovers the capacity label within 4 mAh on average

A predictor using only the first value in the fourth column of each charging workbook reaches **3.64 mAh mean absolute error** against the filename capacities. It reads no voltage curve, current history or elapsed time. The result makes this field an important availability check before training a model.

## Hold out one workbook at a time

Treat the fourth column as a fraction. Every file ends at 1. For each file calculate the unfilled fraction x = 1 − first value. In the other 22 files divide each capacity label in Ah by its own x and take the median ratio. Multiply that scale by the held-out x. Never use the held-out capacity in estimating the scale.

Compare this calculation with the median of the other capacity labels and a fixed reference of 6 Ah times x. The latter is a rounded diagnostic choice informed by this archive. For the 3.45 Ah workbook, x is 0.574428 and the fixed calculation gives 3.44657 Ah.

| Inputs retained | Median-label error, mAh | Fitted-scale error, mAh | Fixed-scale error, mAh |
|---|---:|---:|---:|
| All 23 files | 468.61 | 3.64 | 4.45 |
| Only 21 headed SOC | 564.69 | 3.14 | 3.89 |

Two fourth-column headers read SOC_fake. The second row excludes those files and refits every fold. Across all 23 folds the fitted scale ranges from 5.99593 to 5.99639 Ah. The single-field ranking reverses only one of 253 capacity pairs.

## Decide what the prediction is allowed to know

The source describes SOC as calculated using nominal capacity. The numerical relationship alone cannot reveal when the starting value became available or which measurements entered it. A system that must predict from raw voltage and current should exclude derived SOC and capacity-bearing filenames from its input. If initial SOC is legitimately available at prediction time, publish this simple benchmark alongside any curve-based result.

---

### Data and scope

Original secondary analysis of Minghui Ji, Hong Yue, Yan Shao and Qunzhi Zhu, [Second-life LFP battery dataset](https://doi.org/10.5281/zenodo.18630889), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use the 23 charging workbooks in SLBs_LFP_charging_data.zip in recorded row order. The authors describe the Ah value in each filename as the average of three capacity tests. Prior service histories are unknown. Results apply to this archive only.
