# Can tomorrow’s measurement change yesterday’s feature?

A stored feature at cycle 5 will be used to simulate forecasts made at that cycle. The measurement archive later acquired five more rows. Test whether rebuilding the archive changes a value that should have been frozen.

## Build twin histories

Take cycles 0 through 10 at unit spacing. Both histories read 2.00 Ah at every cycle except for one substitution. In history B, replace cycle 6 with 1.77 Ah. History A stays constant. Pass these values directly to the smoother to isolate it from any earlier clipping.

For an 11-point quadratic least-squares smoother, the fitted value at the central cycle uses the following weights. Divide all coefficients by 429.

| Offset from cycle 5 | −5 | −4 | −3 | −2 | −1 | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Coefficient | −36 | 9 | 44 | 69 | 84 | 89 | 84 | 69 | 44 | 9 | −36 |

Check that the coefficients sum to 429. Symmetry cancels a linear trend around the center. Multiplying each coefficient by its squared offset and adding gives zero, preserving a quadratic at the center too.

## Predict the difference

At cycle 5 the full-history fits give 2.00000 Ah for A and **1.95497 Ah** for B. Only one term changed, by −0.23 × 84 / 429 Ah. The effect precedes the altered observation. As a sharper test, move the substitution from cycle 6 to cycle 10. The edge coefficient is negative. The center now *rises* to **2.01930 Ah**.

With only cycles 0 through 5 available, the short-history trailing mean yields 2.00 Ah for every variant. A trailing mean over the long record likewise leaves that earlier value unchanged.

## Use the result

Record the effective filter and available sample range with every exported feature. A retrospective plot can use both sides of a point. For a forecasting experiment, rebuild each prefix before applying any transformations and require identical features for identical prefixes. This center-point calculation checks one window. Boundary fits and whole-record preprocessing deserve their own prefix comparisons.

---

Battery Knee Lab · Synthetic reference case for [smooth\_capacity](https://github.com/Qasim-shah/knee-detection/blob/20598a581599a73e2ccd20c78ca507eb16a91477/src/bkl/cleaning.py#L53). All values are invented for this check.
