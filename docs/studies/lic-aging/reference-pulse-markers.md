# Four pulse markers recover the resistance minimum but miss its level

The aging summary reports its smallest ohmic resistance at cycle 100. Three straightforward estimates from the beginning of the reference discharge pulse and its loaded endpoint put the minimum there as well. Their numerical agreement with the reported level varies by more than an order of magnitude.

## Align the large reference pulses

Locate the fifteen negative-current runs below −250 A with 999 rows and 0.01 s spacing. Each is immediately preceded by a single row between −250 and −50 A. Include that transition as the first sample of the pulse. Use the last low-current reading before it as the baseline.

Divide the voltage change from baseline by the corresponding measured current change and multiply by one million for µΩ. Test the first, second and last loaded readings separately. A fourth estimate uses the change from the last loaded reading to the next row instead. Compare to Ohmic_res_Ohm converted to µΩ in chronological order.

| Marker | Mean absolute error, µΩ | Signed error range, µΩ |
|---|---:|---:|
| First sample, 0.01 s | 15.94 | −37.51 to −10.09 |
| Second sample, 0.02 s | 4.35 | −6.18 to −2.65 |
| Last loaded sample | 137.72 | +126.14 to +180.44 |
| First transition off load | 3.97 | −5.86 to −1.99 |

## A check on the minimum

At cycle 100 the reported value is 264 µΩ. In table order the four estimates are 246.23, 259.56, 407.58 and 260.05 µΩ. Even the closest average method remains below the reported value throughout the fifteen checks.

Save the precise sample convention beside any resistance feature. The data support the location of the minimum more consistently than a particular absolute estimate. The calculations test discrete sample choices only. They do not recover any averaging, fitting or timing correction used outside the released columns.

---

### Data and scope

Independent analysis of Robert Gray and Christopher Vagg’s [280 Ah prismatic LFP cell data](https://doi.org/10.5281/zenodo.20813753) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use LIC_aging_data.csv and LIC_aging_analysed.csv in aging.zip. Follow the archive ReadMe for units. Time is in seconds, voltage in V, current in A and the two surface temperatures in °C. The record contains 14 blocks of 50 aging cycles on one cell. All associations are descriptive.
