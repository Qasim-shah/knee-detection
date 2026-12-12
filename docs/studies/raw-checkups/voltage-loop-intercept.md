# A proportional voltage-gap model leaves 31 to 39 mV at the midpoint

If the voltage difference between charge and discharge scaled directly with current magnitude, reducing the label from 50 A to 18 A would leave 36% of the gap. At the midpoint of four measured loops the observed gap is consistently larger than that prediction.

## Put both traces on a common orientation

For the second full pair, compute each direction’s own total capacity including the tail. For each integer percent from 1 through 99 take the first sample where the absolute counter change reaches that fraction of its total. Subtract discharge voltage at the complementary fraction from charge voltage. For example, charge at 10% pairs with discharge after 90% has been delivered.

Call the gaps G50 and G18 in mV. Calculate G18 − 0.36 × G50. For comparison, a line passing through both observations has intercept (50 × G18 − 18 × G50) / 32.

| Cell | Midpoint G50 | Midpoint G18 | Residual against proportional rule | Fitted intercept |
|---|---:|---:|---:|---:|
| 19 | 114.43 | 78.30 | 37.11 | 57.98 |
| 22 | 162.01 | 93.55 | 35.22 | 55.04 |
| 28 | 173.63 | 101.15 | 38.65 | 60.39 |
| 42 | 116.69 | 73.20 | 31.20 | 48.74 |

## Check beyond the midpoint

All 396 second-pair intercepts are positive, with the smallest about 28.2 mV. Repeating the calculation on the first pair gives one negative result, −2.32 mV at 2% in cell 22. The other first-pair positions remain positive.

The intercept is a diagnostic of a constraint on two observed traces. It is an extrapolation outside both current labels. It cannot identify equilibrium hysteresis. The two checkups differ in time and temperature, and alignment by each direction’s own capacity does not guarantee the same internal state.

---

### Sources and reproduction

M. C. Yagci, O. Richter, R. Behmann and W. G. Bessler, [Degradation modes of large-format stationary-storage LFP-based lithium-ion cells during calendaric and cyclic aging](https://doi.org/10.1016/j.est.2025.116774), Journal of Energy Storage 124, 116774 (2025), and their [research data](https://doi.org/10.5281/zenodo.22010995). Independent calculations use Data.zip from [version 1.1](https://doi.org/10.5281/zenodo.22939281), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Numbers below 100 in cell labels refer to the laboratory suffix, unless marked as paper IDs. Use the two Checkup_1500/Capacity files per cycling cell ending in 19, 22, 28 and 42. The full pairs of lines 6–7 and 9–10 define charge and discharge. Exclude preliminary lines 3–4. The 50 A and 18 A labels refer to the approximate constant-current magnitudes of separate recorded checkups.
