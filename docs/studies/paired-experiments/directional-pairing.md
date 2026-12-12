# Matching temperature and rate still leaves the wrong resistance pair

Each of 24 ageing conditions contains two cells. If the charge-direction resistance indicator from one cell is paired with the discharge indicator from its neighbor, every condition average survives. The root mean square difference between the two directions more than doubles, from **1.193 to 2.641** in the workbook’s numerical units.

## Establish the direction of the contrast

For each row compute dR_ch minus dR_dch. At every temperature average all eight differences, covering four rates with two cells each. As an independent check, subtract the two column means within that temperature. The answers agree.

| Temperature °C | Positive differences out of 8 | Mean difference | Minimum | Maximum |
|---:|---:|---:|---:|---:|
| 0 | 8 | +1.614 | +0.612 | +2.369 |
| 10 | 6 | +1.421 | −0.831 | +3.301 |
| 25 | 5 | +0.294 | −0.474 | +1.450 |
| 30 | 1 | −0.430 | −0.904 | +0.288 |
| 45 | 3 | −0.089 | −0.695 | +0.358 |
| 55 | 0 | −0.725 | −0.969 | −0.261 |

The direction of the difference changes across the table even though the two individual metrics have opposite signs on only one row.

## Break only the pairing

Within each temperature and rate, exchange the two dR_ch entries. Leave dR_dch untouched. Squared discrepancies increase in 23 of the 24 groups. The sum of the two differences in each group remains unchanged.

To verify the calculation, call the original charge values a and b and the corresponding discharge values c and d. The swapped sum of squared differences minus the original sum equals 2(a − b)(c − d). Summing this expression over all groups reproduces the observed change.

Retain the cell identifier through reshaping and test paired errors alongside group means. The swap is an intentionally corrupted comparison. The result describes correspondence of two derived columns and cannot by itself explain a physical temperature effect.

---

### Data and scope

Original secondary analysis of Fridolin Röder, Christian Plank, Michael A. Danzer and Srivatsan Ramasubramanian, [Degradation path indicators for lithium-ion batteries](https://doi.org/10.5281/zenodo.15755725), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use the 48 cell rows in extracted_degradation_metrics.xlsx. The authors describe 70 ageing cycles. Metric values retain the numerical scales of the published columns. The analysis concerns these derived summaries and does not refit the raw electrochemical measurements.
