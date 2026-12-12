# Keeping the lowest 24 fit errors removes a whole temperature group

The workbook contains 48 rows and a reported RMSE for each. Suppose there is time to inspect 24 records. Taking the smallest errors globally omits every row at the 10 °C label. Selecting the lower error from each matched pair keeps all 24 conditions, at a cost of about 0.000199 in average reported RMSE.

## Measure what survives the cut

Sort the rows by increasing RMSE. All values are distinct. For each prefix count the temperature and rate combinations represented at least once, those with both replicates and the mean CF over the retained rows.

| Rows kept | Conditions represented | Complete pairs | Mean CF |
|---:|---:|---:|---:|
| 24 | 16 | 8 | 2.610 |
| 36 | 21 | 15 | 3.069 |
| 42 | 23 | 19 | 3.392 |
| 48 | 24 | 24 | 3.733 |

The first 24 rows contain 1, 0, 6, 3, 6 and 8 observations at 0, 10, 25, 30, 45 and 55 °C respectively. The first global prefix covering every condition contains 44 rows. Even using both original replicates in just the 16 represented conditions gives a mean CF of 2.533. Much of the difference is visible from which conditions survive.

## Optimize with coverage required

At a budget of 24, covering every condition requires exactly one row from each. Selecting the smaller RMSE in each pair minimizes total reported error subject to that constraint. The mean RMSE rises from 0.005029 to 0.005228. Mean CF rises to 3.704.

For a check, subtract the other cell’s CF from the selected cell’s CF within each pair. Half the average difference equals the selected mean minus the full mean, about −0.029.

Choose the coverage requirement before screening. If high error makes a particular estimate unsuitable, mark the missing condition explicitly. The example budgets describe review selection only. The workbook’s RMSE is a fitted summary and cannot establish the reliability of every metric on that row.

---

### Data and scope

Original secondary analysis of Fridolin Röder, Christian Plank, Michael A. Danzer and Srivatsan Ramasubramanian, [Degradation path indicators for lithium-ion batteries](https://doi.org/10.5281/zenodo.15755725), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use the 48 cell rows in extracted_degradation_metrics.xlsx. The authors describe 70 ageing cycles. Metric values retain the numerical scales of the published columns. The analysis concerns these derived summaries and does not refit the raw electrochemical measurements.
