# A sign rule would move an entire charge trace into discharge

If positive values in P_AC are read as discharge and negative values as charge, 64,596 of 67,630 observations agree with the group labels. Every disagreement falls in a single trace. The error rate therefore looks modest in aggregate while eliminating the charge half of one power-level comparison.

## Check three signals separately

Stack each populated five-column group independently. Preserve its charge or discharge label from the column name. Compare the sign of P_AC to the sign of measured DC current multiplied by DC voltage. Verify direction independently against the current column alone. Finally inspect the state-of-charge sequence in the discordant group.

| Group | Rows | Median P_AC, source scale | Median signed DC power, W | Opposite signs |
|---|---:|---:|---:|---:|
| C, 2700 | 1942 | −2698 | −2563.10 | 0 |
| C, 1650 | 3034 | +1647 | −1476.00 | 3034 |
| C, 1000 | 4446 | −1095 | −927.16 | 0 |
| D, 1650 | 2434 | +1690 | +1740.69 | 0 |

The current is negative in every labeled charge observation and positive in every discharge observation. In C, 1650 the displayed state of charge rises from 20 to 91 without a downward step. P_AC stays between +1638 and +1656. A sign-only classifier on that column misassigns 7.80% of all charge rows.

## Preserve the distinction in the import

Keep the group label, original value and an explicit sign-consistency flag. For a direction column use the supplied label verified against DC current. At level 1650 the two groups of observations would otherwise be pooled into 5,468 discharge rows and no charge rows.

The legend describes P_AC as apparent measured power. The comparison tests the exported sign convention only. DC current times voltage is a different quantity. These medians cannot establish conversion efficiency, the cause of the sign pattern or a correction to the original meter.

---

### Data

Independent calculations from Ana Catarina Foles, [lithium-ion tests at constant levels of power](https://doi.org/10.5281/zenodo.5196334), version 1.0, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Read the semicolon-separated table in five-column groups. C and D in the group label denote charge and discharge. Numeric suffixes identify the source power levels. The supplied CSV has no explicit time column. Observations are weighted by row or by the displayed state of charge as specified.
