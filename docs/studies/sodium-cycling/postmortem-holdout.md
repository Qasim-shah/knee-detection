# Three post-mortem records break away from their fitted trends at cycle 53

In the five full-cell-labelled columns of Figure 15a, a straight-line trend fitted through cycle 42 underestimates every observation from 43 through 52. The errors over those ten cycles stay below 1.67 mAh/g. On the next cycle all three available observations exceed their fitted lines by more than 10 mAh/g.

## Freeze the trend before evaluating the tail

Number capacity columns from one, excluding the cycle number. Column 1 has just five observations. Omit it from trend estimation. Columns 2 and 3 end at cycle 52. Columns 4 through 6 reach cycle 53.

In each eligible column fit cycles 3–42, leaving out the opening two readings. Use the median of all 780 slopes between distinct pairs of the forty training points. With that slope fixed, take the median of capacity minus slope times cycle number as the intercept.

Subtract the resulting prediction from each later observation. The table reports signed residuals in mAh/g and fitted slopes in mAh/g per cycle.

| Column | Slope | Residual range at 43–52 | Residual at 53 |
|---|---:|---:|---:|
| 2 | −0.1656 | 0.55–1.20 | Missing |
| 3 | −0.1449 | 0.26–0.69 | Missing |
| 4 | −0.1959 | 0.47–0.94 | 13.07 |
| 5 | −0.2305 | 0.76–1.66 | 10.54 |
| 6 | −0.2161 | 0.45–1.04 | 12.02 |

## Separate model bias from the observed jump

The positive residuals before cycle 53 already indicate a systematic prediction error. Yet the last step itself increases by 12.18%, 8.75% and 9.69% in columns 4, 5 and 6. Adding that step in absolute units to the cycle 52 residual and subtracting the fitted slope reproduces the final residual.

For comparisons across all five columns stop at the common cycle 52 and report the later readings separately. The table does not explain the change in conditions or support filling either missing endpoint. A high final value alone cannot establish recovery.

---

### Data and reproducibility

Independent analysis of Sebastian Büchele’s [sodium manganese hexacyanoferrate dataset](https://doi.org/10.5281/zenodo.14359482), Zenodo v1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [record](https://zenodo.org/records/14359482) identifies the associated work by Büchele and colleagues. Use the semicolon-delimited tables named by figure, preserving empty fields and the printed cycle numbers. Capacities are in mAh/g. These are individual published series without a population uncertainty estimate.
