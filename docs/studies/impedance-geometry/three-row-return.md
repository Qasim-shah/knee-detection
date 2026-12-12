# At the lowest frequency, readings three rows apart are often closer than neighbours

Each of the 36 spectra ends with ten entries at 0.00873428 Hz. In 31 spectra a three-row separation gives smaller mean distances than either a one-row or two-row separation. All five exceptions come from cell 15.

## Compare equal numbers of pairs

Keep the ten rows in file order. Represent each reading by its real and imaginary coordinates in mΩ. For each of the first seven readings calculate the Euclidean distance to the reading one, two and three positions later. Average the seven distances separately for each lag. This uses exactly the same starting rows for every comparison.

As an order-free reference, calculate the mean distance across all 45 distinct pairs of the ten observations. Enumerating the same pairs by all nine possible positive lags gives the same average when weighted by the number of pairs per lag.

| Temperature | One row | Two rows | Three rows | All pairs | Three rows smallest |
|---|---:|---:|---:|---:|---:|
| 0 °C | 0.367 | 0.401 | 0.075 | 0.301 | 9 of 9 |
| 5 °C | 0.269 | 0.296 | 0.098 | 0.235 | 7 of 9 |
| 25 °C | 0.170 | 0.183 | 0.034 | 0.139 | 8 of 9 |
| 45 °C | 0.113 | 0.118 | 0.028 | 0.092 | 7 of 9 |

The distance columns are separate medians over cells and charge labels at each temperature. Allowing all nine adjacent pairs and all eight two-step pairs leaves the same number of three-row minima at each temperature.

## A counterexample and a practical consequence

At 5 °C and 50% in cell 15 the three distances are 0.219, 0.092 and 0.247 mΩ. A three-row rule would select the largest distance there.

The adjacent mean exceeds the all-pairs mean in every spectrum. A repeatability estimate from consecutive differences therefore answers a different question from the spread across arbitrary pairs. Preserve row order. The shared frequency and the geometry alone cannot establish the elapsed spacing, cause of the pattern or independence of these measurements.

---

### Data and reproduction

Original secondary analysis of Robinson Medina, Alessio Alberto Lodge, Feye Hoekstra, Steven Wilkins, Damian Cupid, Akzhan Bekzhanov, Dominik Dvorak, Hansjörg Kapeller, Joze Moskon, Igor Mele and Tomaž Katrašnik, [Characterization, ageing and post-mortem dataset of commercial 58Ah prismatic NMC cells](https://doi.org/10.5281/zenodo.25019208), v2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use 3_Characterization.7z and its README_characterization.md. The [record overview](https://zenodo.org/records/25019208) describes three pristine cells, 4, 6 and 15. These calculations describe the released tables and do not generalize to other cells. Use only the twelve impedanceData CSVs inside EIS. Each contains three spectra, labelled 10%, 50% and 90% state of charge. Multiply real and imaginary components by 1,000 to convert Ω to mΩ. All 36 frequency lists match in file order.
