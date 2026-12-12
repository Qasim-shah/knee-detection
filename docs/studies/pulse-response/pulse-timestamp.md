# Which pulse timestamp comes closest to the tabulated resistance?

At each of 50 temperature and charge combinations, the 50 millisecond measurement comes closest to the published R0 entry among ten candidate delays. That result holds separately for both current directions. Using a one-second reading instead raises the mean absolute difference on discharge from **1.475 to 65.987 µΩ**.

## Align the raw files with the lookup table

Use the five temperature-specific HPPC CSVs and LIC_hppc_analysis.csv in capacity_hppc_entropy.zip. Select consecutive samples with absolute current above 100 A. Every file yields 20 active runs, each 1,000 samples long with a 0.01-second spacing. Each discharge is followed by a charge pulse. Match successive pairs to the descending charge grid, 95% through 5% in steps of ten percentage points. The tests step down through the charge range between pairs.

Take the last sample before each active run as the voltage and current reference. At each delay divide the change in voltage by the signed change in current. Convert ohms to microohms and take the absolute difference from the R0 value at the matched grid point.

| Delay from reference | Discharge mean error, µΩ | Charge mean error, µΩ |
|---|---:|---:|
| 10 ms | 62.435 | 61.257 |
| 20 ms | 22.577 | 19.707 |
| 50 ms | 1.475 | 5.529 |
| 100 ms | 11.864 | 17.482 |
| 500 ms | 43.696 | 51.640 |
| 1 s | 65.987 | 75.948 |
| 10 s | 226.591 | 256.634 |

The additional candidates at 200 ms, 2 s and 5 s never win. Neither does any alternative shown here.

## Challenge the match

Select the best delay using four temperatures, then score the fifth. Every fold selects 50 ms. The largest held-out charge error occurs at 15 °C, averaging 13.973 µΩ. Reverse the charge-grid ordering as a negative control. At 50 ms the discharge error rises to 16.168 µΩ.

The match identifies a useful reproduction convention among the tested candidates. It cannot establish the authors’ exact estimator, the instrument’s switching instant or a universal definition of resistance.

---

### Source and scope

Robert Gray and Christopher Vagg, University of Bath, [280 Ah prismatic LFP cell, characterisation and aging data](https://doi.org/10.5281/zenodo.20813753), Zenodo v2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This secondary analysis uses the TEMPEST LIC cell record. The calculations and tables here are new. The source contains a single cell, so repeat observations cannot establish between-cell variability.
