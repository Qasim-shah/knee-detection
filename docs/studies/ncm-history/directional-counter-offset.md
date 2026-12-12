# Four current-counter histories disagree on the direction of the imbalance

In two files the maximum discharge count exceeds the maximum charge count in all of the first 43 cycles. In the other two the direction is reversed every time. This rules out a single constant scaling factor that would balance each file over the shared window.

## Fit a diagnostic scale per file

In each cycle take the maximum of Q discharge/mA.h as D and the maximum of Q charge/mA.h as C. Keep cycle labels 1 through 43 in all four records. Sum D minus C for a cumulative difference. Then calculate g = sum(D)/sum(C), the multiplier on C that forces the total difference to zero.

| File | Total D − C, mAh | Balancing g | Median deviation of D/C from one, per thousand |
|---|---:|---:|---:|
| 1 | +347.67 | 1.002553 | +2.522 |
| 2 | +412.15 | 1.003005 | +3.014 |
| 10 | −378.41 | 0.997203 | −2.840 |
| 14 | −963.92 | 0.992914 | −7.152 |

## Test the constant-factor explanation

Because C is positive, g must lie between the smallest and largest per-cycle ratios. Check that bound and verify that the residuals D − gC sum to zero within 10⁻⁷ mAh. Even after fitting separate factors the largest absolute residual in file 14 reaches 5.11 mAh.

The whole ratio range for file 1 lies above one, from about 1.00096 to 1.00399. File 14 stays below one, from 0.99265 to 0.99451. A common correction that balances both totals is impossible.

These fitted scales are diagnostics. Applying them to the source would impose equality by construction. The paired maxima alone cannot separate meter behavior, charge carried across cycle boundaries or physical changes in stored charge. Preserve both counters and the original cycle labels.

---

### Source and method boundary

Independent analysis of Jiangong Zhu and colleagues’ [voltage-relaxation data](https://doi.org/10.5281/zenodo.6405084), version 2 ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). See the [associated study](https://www.nature.com/articles/s41467-022-29837-w). Use Dataset_2_NCM_battery, CY25-05_1 files #1, #2, #10 and #14. The four files were selected for contrasting lengths and low download cost. Cycles within each file are repeated observations. The results do not evaluate the authors’ model.
