# An early correction improves the second half and worsens the last hour

Can a fixed offset map the current table labelled raw to the one labelled calibrated final? Fitting one offset per channel reduces the second-half RMS discrepancy by 36%. In the final hour alone it raises the discrepancy by 24%. The evaluation window changes which transformation a data importer would choose.

## Compare tables at equal elapsed time

Use the two 18-hour CSVs with these labels. Both run from 10 through 64,800 seconds in 10-second increments and contain the same 15 current channel numbers. Align by channel label and time since the start of each recording. Multiply amperes by one million. Form the calibrated-file value minus the raw-file value in µA at each paired location.

Estimate a pooled offset over the first 3,240 times and all 15 channels. Separately fit the mean difference for each channel in the same window. Freeze both rules. For each evaluation window, take the square root of the mean squared error over every channel and time.

| Adjustment to raw table | Second nine hours, µA | Last hour, µA |
|---|---:|---:|
| None | 1.609 | 1.175 |
| Add 2.099 µA throughout | 1.197 | 1.552 |
| Add the channel’s first-half mean difference | 1.027 | 1.458 |

As a check, calculate the population variance of the differences within each channel and add its squared mean residual. Averaging those quantities across channels reproduces each squared error. The last hour is a subset of the second half.

## Why the last hour matters

The pooled difference shrinks from 2.099 µA in the first half to 0.805 µA in the final hour. Channel 16 moves from 2.981 to 0.603 µA. Channel 18 moves the other way, from 2.856 to 3.076 µA. One global adjustment cannot explain these trajectories.

Evaluate a proposed conversion on the time window that will supply the reported endpoint. Aligned elapsed times do not establish that these are the same physical samples before and after processing. The test measures numerical transfer between two exports and cannot estimate instrument bias or reconstruct the authors’ calibration.

---

### Data and interpretation

Original secondary analysis of Nawfal Al-Zubaidi R-Smith and Ferry Kienberger’s [self-discharge archive](https://doi.org/10.5281/zenodo.7868367), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [associated study](https://doi.org/10.1016/j.egyr.2023.10.031) for experimental context. Read only the numerical CSV tables in Zenodo.zip. The file labels identify nominal conditions and the channel numbers identify columns. No physical cell identity, thermal calibration or replication of the authors’ fitted parameters is assumed.
