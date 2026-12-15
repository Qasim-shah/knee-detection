# Compare two temperature groups when neither visits on day 90

Only LMO and LTO in this archive offer both 50 and 60 °C labels. The dates straddling day 90 differ by temperature. Would moving each interpolated loss anywhere between its two recorded neighbors reverse the estimated contrast?

## Retain the timing uncertainty

Group by chemistry, temperature and state-of-charge label. Include histories that bracket day 90. For each, calculate loss in percentage points as 100 minus discharge retention. Estimate the day-90 loss on the straight segment connecting the nearest earlier and later observations. Average within each group.

For a lower bound on the 60-minus-50 difference, average the smaller of each warmer history’s two losses and subtract the average of the larger values from the cooler group. For an upper bound reverse those choices. These bounds allow different positions for different cells.

| Chemistry | SOC label | n at 50 | n at 60 | Loss at 50 | Loss at 60 | Low gap | High gap |
|---|---:|---:|---:|---:|---:|---:|---:|
| LMO | 20 | 5 | 5 | -0.0011 | -2.44943 | -3.30659 | -1.86732 |
| LMO | 50 | 5 | 5 | 0.71394 | -3.37425 | -4.21023 | -3.08472 |
| LMO | 100 | 5 | 5 | 2.40573 | 5.74316 | 2.32958 | 8.34604 |
| LTO | 20 | 3 | 3 | 0.31835 | 1.50003 | 0.8763 | 2.41186 |
| LTO | 50 | 3 | 1 | 3.12653 | 18.63145 | 12.97254 | 24.74748 |
| LTO | 100 | 3 | 3 | 3.31639 | 19.9026 | 14.79246 | 24.7763 |

At the LMO 50 label, the straight-line estimates give a contrast near −4.09 points. Even the upper bound stays below −3.08. At the 100 label the entire interval is positive. Combining those two strata would obscure a change of direction across labels.

A numerical check is to subtract every cooler interpolated value from every warmer one in its stratum. Each warmer value occurs once per cooler cell and vice versa, so the average pair difference recovers the group difference and must lie inside the envelope.

The bounds assume no excursion beyond the two adjacent observations. They do not cover between-cell sampling uncertainty. In particular, only one warmer LTO history at the 50 label reaches day 90. Treat its contrast as a description of the available record.

---

### Data and scope

Christian Geisbauer, Hans-Georg Schweiger and Yash Kotak’s [calendar ageing tables, v3](https://doi.org/10.5281/zenodo.6685365). Use the six CSV files, keeping chemistry, state-of-charge label, temperature label and cell number together as the key. Days Passed is the time axis. Unless specified, use the 60 °C group and report discharge retention as 100 times Discharge Capacity divided by its own day-zero value. Original secondary analysis and new tables. Source data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
