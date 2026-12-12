# How many points does a spectrum preview need?

A display copy of the eleven impedance workbooks can use **2,774 of 12,887 distinct frequency points** and still approximate all measured points within a chosen geometric tolerance. Keeping the same number of points at regularly spaced row positions misses that tolerance in every spectrum.

## Define what the preview must preserve

Average the measured complex impedance at repeated frequencies within each sheet. Sort the distinct frequencies from low to high. Use log frequency as the interpolation coordinate. Measure the distance between reconstructed and measured points in the complex plane, dividing by the largest measured impedance magnitude in that sheet.

Set a display budget of 1% for the **largest** such relative distance anywhere in the sheet. The denominator is constant within a sheet. This is different from allowing an error of 1% of each individual point.

## Construct the shorter path

1. Retain just the first and last points. Interpolate the real and imaginary components separately.
2. Locate the observed point with the largest distance from the interpolation. Prefer the higher frequency in an exact tie.
3. If its error exceeds the budget, retain that point and repeat with the new segments. Otherwise stop.
4. Independently traverse every segment and reconstruct every covered sample as a weighted sum of its two endpoints. Reject the preview if any point breaches the limit.

| Family | Unique input points | Retained points | Retained per sheet, min / median / max |
|---|---:|---:|---:|
| NCA | 6,273 | 981 | 7 / 13 / 16 |
| NCM | 4,414 | 803 | 13 / 16 / 18 |
| NCM+NCA | 2,200 | 990 | 13 / 16 / 18 |

For a control, space the same number of selected indices evenly between each sheet’s endpoints and round to the nearest integer, ties to even. The median worst errors are 2.772%, 6.029% and 2.993%, respectively. All 191 controls exceed 1%.

The adaptive selection sees all the points before thinning them. It can support a compact preview of previously measured data. It cannot justify acquiring fewer frequencies, guarantee accuracy between samples or prove that the chosen subset is the smallest possible. Keep the original measurements for fitting.

---

### Source and sample

Jiangong Zhu and coauthors, [open voltage-relaxation and impedance data](https://doi.org/10.5281/zenodo.6405084), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [original study](https://www.nature.com/articles/s41467-022-29837-w). The calculations here use the impedance ZIP and its eleven condition workbooks. Treat only rows with six numeric entries in columns A–F as measurements and check that measured and fitted frequencies coincide. Two sheets begin with data instead of headings. The resulting 191 spectra come from representative cells and provide repeated observations, not 191 independent cells. Tables and calculations are new.
