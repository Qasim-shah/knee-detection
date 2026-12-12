# Two pressure columns carry unexpected information about other fields

Before using the pressure readings to explain temperature, try reconstructing them from the other fields of power_T_P.xlsx. Two very different predictors work at the same numerical scale. One is time. The other is the temperature column labeled with a different mixing speed.

## A restricted search

For each reported pressure, divide by each candidate predictor and take the median ratio in seconds 1–60. The predictors are elapsed time J, 2200 rpm temperature G and 2700 rpm temperature H. Use the original scales as printed, with no fitted intercept. Freeze each multiplier and count absolute errors below 10⁻⁸ atm in seconds 61–319. Second 320 is reserved for the one-row shift control.

| Pressure | Predictor | Multiplier | Matches out of 259 | Predictor one row earlier / later |
|---|---|---:|---:|---:|
| K, 2200 rpm | J | 0.047 | 247 | 0 / 0 |
| L, 2700 rpm | G | 0.047 | 221 | 35 / 37 |

The ratios have different units. Their shared numerical value is only a clue to the spreadsheet’s structure. Across all 320 rows, none of the four remaining predictor and target pairs produces even one match under its own fitted multiplier.

## Keep the exceptions visible

For K, the equality fails at 202, 214, 215 and 275–283 seconds. At second 283 the rule gives 13.301 atm and the sheet reads 2.46. The L relation breaks at 38 rows, with a maximum discrepancy of 0.3419 atm at second 233. These are too large to erase by modest changes in floating point tolerance.

A model could score well by reading back the time coordinate or the other speed’s temperature. Hold these pressure fields out of an independent validation set pending clarification of the workbook construction. The check identifies a numerical dependency. It neither diagnoses the instrument nor identifies replacement readings.

---

### Source and scope

Independent analysis of Sara Drvarič Talian, Martin Petit, Fabrizio Bernini, Thorben Sieling, Nicole Fleck and Robert Mitchell’s [BatCAT experimental characterization release](https://doi.org/10.5281/zenodo.21040207) (2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use the LIB use-case folder, Mixing process recording. The vibration sheets report frequency in Hz and amplitudes in g RMS. The W,T,P workbook reports seconds, W, °C and atm. Results describe the released numbers only. The files alone do not establish how the signals were generated.
