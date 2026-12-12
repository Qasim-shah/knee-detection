# The additional temperature contrast under cycling depends on the checkup

At checkup 1000 the difference in capacity loss between 50 °C and 35 °C is 17.14 Ah in the cycling groups. For calendar storage the two corresponding differences average 8.73 Ah. The additional contrast of 8.40 Ah is positive for every matched choice of individual cells. Earlier visits give a less consistent result.

## Compute a difference of differences

Use paper IDs from the cell-label map. At 35 °C take pairs 1–2 for cycling, 3–4 for storage at 100% and 5–6 for storage at 75%. Add six to each ID for the corresponding 50 °C group. At each checkup take the midpoint of combined charge and discharge capacity. Subtract it from the same cell’s midpoint at zero, using the checkup sheets throughout.

Within each protocol calculate mean loss at 50 °C minus mean loss at 35 °C. Subtract the average of the two storage contrasts from the cycling contrast. All entries below are Ah.

| Checkup | Cycling | Storage 100% | Storage 75% | Additional contrast |
|---|---:|---:|---:|---:|
| 100 | 7.31 | 3.60 | 4.19 | 3.42 |
| 500 | 12.01 | 9.29 | 10.21 | 2.26 |
| 1000 | 17.14 | 8.32 | 9.14 | 8.40 |

## Challenge the sign

Choose one cycling cell at each temperature, then one storage label and one cell at each temperature under that label. This gives 32 combinations. Their mean reproduces the aggregate contrast. Positive differences occur in 31, 28 and 32 combinations respectively. At 1000 the range is 4.51 to 13.12 Ah.

Using charge alone gives −0.48 Ah at 500, while discharge alone gives +4.99 Ah. Both are positive at 1000. This comparison ends at 1000 because the next summary repeats it. The combinations reuse only twelve cells and the checkup labels do not equate elapsed time with cycling exposure. Interpret the differences as descriptive protocol contrasts.

---

### Sources and reproduction

M. C. Yagci, O. Richter, R. Behmann and W. G. Bessler, [Degradation modes of large-format stationary-storage LFP-based lithium-ion cells during calendaric and cyclic aging](https://doi.org/10.1016/j.est.2025.116774), Journal of Energy Storage 124, 116774 (2025), and their [research data](https://doi.org/10.5281/zenodo.22010995). Independent calculations use Data.zip from [version 1.1](https://doi.org/10.5281/zenodo.22939281), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Numbers below 100 in cell labels refer to the laboratory suffix, unless marked as paper IDs.
