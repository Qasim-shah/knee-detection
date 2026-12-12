# Nine zero-current rows explain billion-scale resistance features

The largest Internal_Resistance in MCU6 is 3,453,249,000 on the supplied scale. A simple algebraic check reproduces even the extreme values in both files. The decisive detail is how the current denominator is handled near zero.

## Test two candidate calculations

Let R denote the exported feature, U the voltage column and I the measured current column. Test a uniform offset by computing the absolute error in R × (I + 10⁻⁹) − U. Multiplying back avoids comparing two very large quotients directly. The maximum error is below 5 × 10⁻¹⁶ in each file.

As an alternative, replace only exactly zero currents with 10⁻⁹ and leave other currents unchanged. The maximum error rises above 0.0037 in each report. Only 19,976 rows in MCU6 and 19,975 rows in MCU4 agree within 10⁻⁹ under this alternative.

| Report | I exactly zero | R negative | Absolute R above 1,000 |
|---|---:|---:|---:|
| MCU6 | 5 | 61,617 | 48,604 |
| MCU4 | 4 | 55,007 | 37,242 |

## Separate target from observed current

Use Itarget to split the table into zero, positive and negative target segments. Every reading above 1,000 in absolute magnitude falls in the zero-target group. In MCU6, the median R values in the positive and negative target groups are approximately 0.968 and −0.669. The sign follows the signed denominator.

Treat the feature as a regularized ratio of two instantaneous levels when analyzing this export. Retain a separate indicator for the small-denominator regime. The numerical fit does not establish a physical resistance measured from a change in voltage divided by a change in current, nor does it reveal why that offset was chosen.

---

### Source and scope

Original analysis of Sahar Qaadan, Alexander Popp, Utz Spaeth, Myrel Tiemann and Benedikt Schmuelling’s [engineered HPPC data](https://doi.org/10.5281/zenodo.13730404) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Select Batch33, the Samsung INR21700-50E CSVs labeled MCU6 at 09.50.59 and MCU4 at 09.50.57 on 22 March 2024. Preserve file order. The tests describe these two processed files only, using the original numeric scales.
