# Can a charge reading stand in for missing discharge retention?

An archive can report both charge and discharge capacity. A tempting way to fill a missing endpoint is to use the other direction plus a single chemistry-specific correction. The following calculation puts a lower bound on how well that strategy could reproduce the observed records, even with the answers available.

## Give a fixed correction every advantage

Keep cells measured at days 0 and 120. Normalize each direction to its own baseline. Subtract 100 from each percentage to get signed change. Count cases where the two changes have opposite signs. Define the gap as discharge change minus charge change.

Try to predict discharge change by adding a constant to charge change. The smallest achievable maximum absolute error equals half the gap range. To attain it, add the midpoint of the minimum and maximum gaps. All corrections and errors are in percentage points.

| Chemistry | Cells | Opposite signs | Median gap | Correction | Raw worst | Corrected worst |
|---|---:|---:|---:|---:|---:|---:|
| LCO | 15 | 0 | 3.11624 | 4.53695 | 10.02273 | 5.48578 |
| LFP | 15 | 0 | -0.24138 | -0.20822 | 0.59332 | 0.38511 |
| LMO | 15 | 4 | 4.01092 | 2.30993 | 6.40073 | 4.0908 |
| LTO | 7 | 1 | 2.9264 | 3.5942 | 6.99625 | 3.40205 |
| NCA | 13 | 0 | 3.4756 | 7.46574 | 12.7768 | 5.31106 |
| NMC | 10 | 2 | 3.02548 | 0.20042 | 4.50145 | 4.30103 |

For NCA, even a correction of 7.47 points leaves a 5.31-point worst error. LFP is quite different. Its uncorrected maximum is 0.59 and the best fixed adjustment brings that below 0.39. LMO has four sign disagreements before adjustment.

To verify the bound, call the extreme gaps L and H. A constant within e of both requires H − L ≤ 2e. Substituting their midpoint produces two equal extreme errors, so the bound is attainable on these records. A median correction targets a different loss function.

Keep a flag indicating which direction supplied a result. These are best-case discrepancies on complete records. Missing discharge measurements may arise in a different subset, and the calculation provides no guarantee for those unobserved endpoints.

---

### Data and scope

Christian Geisbauer, Hans-Georg Schweiger and Yash Kotak’s [calendar ageing tables, v3](https://doi.org/10.5281/zenodo.6685365). Use the six CSV files, keeping chemistry, state-of-charge label, temperature label and cell number together as the key. Days Passed is the time axis. Unless specified, use the 60 °C group and report discharge retention as 100 times Discharge Capacity divided by its own day-zero value. Original secondary analysis and new tables. Source data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
