# Reconcile two retention percentages calculated from the same cells

A spreadsheet averages individual percentages while a dashboard first sums the capacities. They can cover exactly the same records and still disagree. Here is a way to attribute the entire gap to the weights and spot a discrepancy that must have another cause.

## Rebuild both denominators

Keep one row per cell with values on days 0 and 120. Within each chemistry, let x be starting discharge capacity and r be discharge retention in percent. Average r for the equal-cell result. For the pooled result divide the sum of final capacities by the sum of starting capacities and multiply by 100.

The last column gives the largest individual share of the initial total. The gap is pooled minus equal-cell in basis points, with 100 basis points per percentage point.

| Chemistry | Cells | Equal-cell % | Pooled % | Gap in basis points | Largest weight % |
|---|---:|---:|---:|---:|---:|
| LCO | 15 | 91.12807 | 91.13936 | 1.1297 | 6.77562 |
| LFP | 15 | 92.35973 | 92.26851 | -9.12186 | 6.91782 |
| LMO | 15 | 99.20806 | 99.16565 | -4.24061 | 6.84648 |
| LTO | 7 | 84.89113 | 84.84591 | -4.52239 | 14.38896 |
| NCA | 13 | 92.92476 | 92.92574 | 0.09708 | 7.7216 |
| NMC | 10 | 98.00387 | 97.99788 | -0.59893 | 10.10837 |

For LFP, two sound calculations give 92.35973% and 92.26851%, a gap of −9.12 basis points. In NCA the difference is less than a tenth of a basis point. The sign can go either way depending on which cells have higher retention.

Verify the explanation without summing the final capacities. Multiply each deviation of x from its mean by the corresponding deviation of r from its mean. Average those products using the number of cells as divisor and divide by the mean x. The result is the gap in percentage points, obtained by expanding the product and cancelling the cross terms.

If that identity fails before rounding, inspect missing denominators and duplicated rows. Choose equal weights for the mean cell experience and baseline weights for retention of the measured starting total. Neither summary includes cells missing the last visit.

---

### Data and scope

Christian Geisbauer, Hans-Georg Schweiger and Yash Kotak’s [calendar ageing tables, v3](https://doi.org/10.5281/zenodo.6685365). Use the six CSV files, keeping chemistry, state-of-charge label, temperature label and cell number together as the key. Days Passed is the time axis. Unless specified, use the 60 °C group and report discharge retention as 100 times Discharge Capacity divided by its own day-zero value. Original secondary analysis and new tables. Source data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
