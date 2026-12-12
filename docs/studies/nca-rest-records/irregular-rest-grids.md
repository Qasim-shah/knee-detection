# The fourteenth sample arrives up to seven minutes early

Of 1,812 rest periods in five NCA files, 1,807 contain fourteen observations. The others contain seventeen or eighteen. A fixed-width importer that takes the first fourteen observations still returns a perfectly rectangular table, but its fourteenth voltage can correspond to 1238 seconds instead of the intended 1680.

## Compare positions with timestamps

Within each cycle locate the zero-control rest after charge and the one after discharge. Measure seconds since the final controlled row preceding each rest. The usual grid runs from 120 to 1680 s in two-minute increments. For the five longer rests, compare the fourteenth value and the final value to linear interpolation at 1680 s. Take observed minus interpolated, then show the magnitude for row 14 and retain the sign for the final row.

| File, cycle | After | Time of row 14, s | Absolute row-14 difference, mV | Final-row difference, mV |
|---|---|---:|---:|---:|
| 1, 139 | discharge | 1277.06 | 14.541 | +2.427 |
| 2, 140 | charge | 1237.74 | 3.070 | −0.198 |
| 3, 139 | charge | 1268.51 | 2.847 | −0.540 |
| 4, 145 | discharge | 1321.30 | 8.632 | +0.030 |
| 5, 139 | discharge | 1283.08 | 10.460 | +1.745 |

## Preserve the time axis

The final reading is closer to the timed estimate in all five cases. It still misses by more than 2 mV in the first. There the bracketing voltages are 3.2760894 V at 1637.063 s and 3.2798691 V at 1757.065 s. Placing the target about 36% of the way across that interval gives roughly 3.27744 V.

All five time sequences are strictly increasing at full precision, yet each contains a gap near two milliseconds. Rounding to whole seconds before identifying neighbors can collapse distinct observations. Keep the original clock and mark interpolated features separately. The calculation quantifies disagreement between extraction rules. It cannot supply the actual unrecorded voltage at 1680 s.

---

### Source and method boundary

Independent analysis of Jiangong Zhu and colleagues’ [voltage-relaxation data](https://doi.org/10.5281/zenodo.6405084), version 2 ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). See the [associated study](https://www.nature.com/articles/s41467-022-29837-w). Use Dataset_1_NCA_battery, files CY25-05_1-#1 through #5 in numeric order. These are five selected records, with repeated cycles within each. The results do not evaluate the authors’ model.
