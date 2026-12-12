# How often does a shared ambient reference change which cell appears warmer?

At MkII time 444921.089 the 48X mid-can reading is 30.44 and the VTC6A reading is 29.30. After subtracting the same room reference from both, the first leads by 1.14 whatever that reference is. Subtract the two local ambient readings, 28.76 and 26.48, and the first trails by exactly 1.14.

## Count decisions that change sign

Use each complete paired row once. For a shared reference the difference reduces to A = T4 − T12. For local references use B = (T4 − T8) − (T12 − T16). Recalculate B independently as A minus the difference between ambient channels. These agree within 10⁻⁹ on both logs.

Set a margin m. Require both absolute differences to exceed m after rounding their magnitudes to four decimals. Count opposite signs among the surviving rows. The same margin is applied to both rules, so neither gets credit for winning a near tie that the other would discard.

| Margin | Original reversals / eligible | MkII reversals / eligible |
|---:|---:|---:|
| 0 | 7,291 / 241,559 | 40,449 / 334,210 |
| 0.1 | 1,742 / 211,976 | 18,772 / 272,450 |
| 0.5 | 270 / 127,481 | 2,145 / 175,777 |
| 1.0 | 0 / 77,855 | 13 / 118,414 |

All 2,145 MkII reversals at margin 0.5 favor 48X under the shared reference and VTC6A under local subtraction. The effect is directional even after removing small differences.

Report the actual temperatures and the chosen reference with any paired ranking. A shared baseline answers a question about absolute ordering. Local subtraction compares excess above two different surroundings. These are row counts in correlated time series. They carry no guarantee of matched electrical demand or equal exposure duration.

---

### Source and scope

Independent analysis of M. Waseem Marzook and James Eaton’s [cylindrical cell benchmark data](https://doi.org/10.5281/zenodo.7385979) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use Thermal.zip, the 48X-VTC6A-NC-Cell-Scale CSV and its MkII counterpart. The ReadMe and ThermConfig put 48X first and VTC6A second. Use all complete 17-field rows, excluding two date footers in MkII. The CSV header leaves units unspecified, so time and temperature use the exported numeric scales.
