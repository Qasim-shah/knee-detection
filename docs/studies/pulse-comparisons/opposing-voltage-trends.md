# Four pulse sequences improve while the resting voltage falls

A declining pre-pulse voltage can coexist with a rising end-of-pulse reading. In four sodium-ion records, the fifth pulse ended higher than the first even though the voltage immediately before it was lower. A decomposition at 0.1 s shows where the two trajectories diverge.

## An identity with three measurable terms

For each three-second pulse take R as the preceding rest’s final voltage. Define A as R minus the reading 0.1 s into discharge, and B as the 0.1 s reading minus the reading at three seconds. The endpoint is R − A − B. In the table every entry is pulse five minus pulse one in volts. A negative change in A therefore contributes positively to the endpoint.

| File · label | Change in R | Change in A | Change in B | Endpoint change |
|---|---:|---:|---:|---:|
| 2 · sodium 16 V, −5 °C | −0.5544 | −0.8297 | −0.0186 | +0.2939 |
| 3 · sodium 16 V, 5 °C | −0.5432 | −0.5618 | −0.0186 | +0.0372 |
| 7 · sodium 14.4 V, −5 °C | −0.3051 | −0.4725 | +0.0372 | +0.1302 |
| 8 · sodium 14.4 V, 5 °C | −0.2976 | −0.4799 | +0.0149 | +0.1674 |
| 5 · sodium 16 V, 25 °C | −0.5431 | −0.1301 | −0.0261 | −0.3869 |

Compare files 3 and 5. Their pre-pulse changes agree to within 0.2 mV, yet the changes in the early drop differ by more than 0.43 V. The warmer record illustrates why subtracting only the baseline trend misses the split.

## Guard against picking the peak

Use Step ID 2, joining steps to records by cycle. Include all twelve sequences at −5, 5, 15 and 25 °C across the three source groups. Each has at least six complete pulses. The other eight show decreases. Replacing the two single measurements with mean endpoints for pulses 4–6 versus 1–3 preserves all twelve signs, though the gain in file 3 shrinks to 3.7 mV.

The initial rest is shorter than subsequent rests. A includes the current transition and the first recorded tenth of a second. This arithmetic cannot isolate resistance or attribute a gain to warming. Test a monotone fit against the separate terms before interpreting the first few residuals.

---

### Source and scope

Independent calculations on Tomáš Finsterle, Jan Kasper, Šárka Paušová and Karel Bouzek’s [pulse-discharge records](https://doi.org/10.5281/zenodo.17459188) (2025, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). File numbers refer to the integer after D_000 in the version 1 export. Temperatures are the source labels unless specifically identified as readings. These results describe the archived sequences only.
