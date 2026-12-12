# The LAMpe slope changes sign inside matched conditions

Across 48 rows, regressing CF on LAMpe gives a slope of −1.330. Compare two cells at the same temperature and rate instead and the fitted slope is +0.384. The difference matters when the intended task is to estimate how far apart two similar test cells will be.

## Separate the two questions

Fit a line with an intercept over all cells for each indicator separately. Then fit the same relationship using the 24 condition means. Finally take the two cells within each condition in a consistent order and subtract their corresponding values. Regress the CF differences on indicator differences through zero. The last slope equals the sum of paired products divided by the sum of squared indicator differences.

| Indicator | All rows | Condition means | Within conditions |
|---|---:|---:|---:|
| LLI | +1.571 | +1.586 | +1.199 |
| LAMpe | −1.330 | −1.565 | +0.384 |
| LAMne | +1.043 | +1.275 | +0.148 |

As a calculation check, the centered cross-product sum for all rows equals twice the centered sum for the means plus half the uncentered sum of paired difference products.

## Test a missing pair

Hold out one condition completely. Fit each slope on the remaining 46 rows or 23 differences. Multiply by the held-out indicator difference and measure absolute error against the held-out CF difference. Repeat for every condition. Predicting zero difference always gives a mean absolute error of 0.579.

| Indicator | Error from pooled slope | Error from within-condition slope |
|---|---:|---:|
| LLI | 0.339 | 0.289 |
| LAMpe | 0.993 | 0.577 |
| LAMne | 0.931 | 0.560 |

The within-condition LAMpe slope stays positive in all 24 refits, ranging from 0.165 to 0.535. Its held-out error is nevertheless close to the zero-difference benchmark. A stable sign alone offers little evidence of useful prediction.

The held-out indicator values are supplied to each calculation. The test describes relationships among simultaneous extracted metrics and cannot establish a forward forecast or causal mechanism.

---

### Data and scope

Original secondary analysis of Fridolin Röder, Christian Plank, Michael A. Danzer and Srivatsan Ramasubramanian, [Degradation path indicators for lithium-ion batteries](https://doi.org/10.5281/zenodo.15755725), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use the 48 cell rows in extracted_degradation_metrics.xlsx. The authors describe 70 ageing cycles. Metric values retain the numerical scales of the published columns. The analysis concerns these derived summaries and does not refit the raw electrochemical measurements.
