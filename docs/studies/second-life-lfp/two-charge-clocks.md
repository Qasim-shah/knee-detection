# Early voltage predicts the taper much better than the end of the recording

Ten minutes into a charge, one voltage feature reduces mean absolute error for the time remaining to a current transition from 319 to 68 seconds. The same approach increases the error for time remaining to the last recorded sample from 190 to 209 seconds.

## Run a test by recording date

Group the 23 files by the calendar date in their first data row. There are five groups. Hold out one complete date at a time. Exclude file capacity labels, channel names and the derived SOC column from the predictor.

Measure time from the first timestamp. Use the median voltage after second 540 through second 600 inclusive at the upper end. Every file still has current at least 5.9 A through that window. Define two targets separately, each measured from second 600.

* Time to the first reading below 5.9 A.
* Time to the last timestamp in the file.

For each target fit a straight line with intercept on the other dates. Compute the slope as the sum of centered voltage times centered target divided by the sum of squared centered voltage. Predict with the training mean target plus slope times the voltage departure from its training mean. Compare with predicting the training median for every file.

| Target and weighting | Median baseline MAE, s | Voltage model MAE, s |
|---|---:|---:|
| Transition, equal files | 318.8 | 68.3 |
| Transition, equal dates | 243.8 | 72.1 |
| Last sample, equal files | 189.9 | 208.6 |
| Last sample, equal dates | 201.1 | 224.1 |

The voltage estimate wins on four dates for the transition and only one date for the last sample. The single-file date gives a counterexample for the transition, with 95 seconds of error against 13 for the median.

The last timestamp includes a variable low-current tail. A useful transition estimate cannot automatically stand in for the entire recorded duration. These five folds check different dates in one archive. They do not constitute a prospective test on new hardware or a real-time promise of completion.

---

### Data and scope

Original secondary analysis of Minghui Ji, Hong Yue, Yan Shao and Qunzhi Zhu, [Second-life LFP battery dataset](https://doi.org/10.5281/zenodo.18630889), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use the 23 charging workbooks in SLBs_LFP_charging_data.zip in recorded row order. The authors describe the Ah value in each filename as the average of three capacity tests. Prior service histories are unknown. Results apply to this archive only.
