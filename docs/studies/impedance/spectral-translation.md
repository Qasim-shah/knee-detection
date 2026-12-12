# Can a horizontal shift explain an ageing spectrum?

A real-axis shift is a useful first model for comparing two impedance curves. In two of eleven condition records it accounts for more than 90% of the squared change between the earliest and latest available spectra. In the other nine it accounts for less than half.

## Fit just one number per workbook

Take the first and last worksheet by numerical prefix within each workbook. Average measured impedance at repeated frequencies within a sheet. Join the sheets on exact measured frequency, using only frequencies present at both endpoints.

For each matched frequency, subtract the earlier complex observation from the later one. Let h be the average of the real components of those differences. Translate every earlier point by h along the real axis, leaving its imaginary coordinate unchanged. This minimizes the sum of squared distances for any constant horizontal shift.

Compute the percentage reduction in summed squared distance relative to leaving the two spectra unaligned. As a check, the reduction in the sum before conversion to a percentage equals the matched count times h squared.

| Family | Workbook stem | Last sheet prefix | Matched | Reduction |
|---|---|---:|---:|---:|
| NCA | CY25_0.25_1 | 15 | 80 | 41.47% |
| NCA | CY25_0.5_1 | 8 | 64 | 90.94% |
| NCA | CY25_1_1 | 4 | 79 | 92.92% |
| NCA | CY35_0.5_1 | 24 | 83 | 38.50% |
| NCA | CY45_0.5_1 | 25 | 83 | 31.81% |
| NCM | CY25_0.5_1 | 9 | 85 | 44.02% |
| NCM | CY35_0.5_1 | 28 | 82 | 23.31% |
| NCM | CY45_0.5_1 | 15 | 85 | 30.17% |
| NCM+NCA | CY25_0.5_1 | 21 | 32 | 26.72% |
| NCM+NCA | CY25_0.5_2 | 21 | 35 | 23.68% |
| NCM+NCA | CY25_0.5_4 | 21 | 33 | 30.89% |

## Read the residual plot

A translation can remove a common real displacement. Frequency-dependent changes and imaginary movement remain visible. Retain both the aligned residuals and the original offset so that alignment cannot hide a shift of interest.

The two high scores occur in relatively short NCA records. Endpoints span unequal observation periods and the matched frequency ranges differ. The table cannot rank chemistries or attribute a displacement to a particular physical process.

---

### Source and sample

Jiangong Zhu and coauthors, [open voltage-relaxation and impedance data](https://doi.org/10.5281/zenodo.6405084), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [original study](https://www.nature.com/articles/s41467-022-29837-w). The calculations here use the impedance ZIP and its eleven condition workbooks. Treat only rows with six numeric entries in columns A–F as measurements and check that measured and fitted frequencies coincide. Two sheets begin with data instead of headings. The resulting 191 spectra come from representative cells and provide repeated observations, not 191 independent cells. Tables and calculations are new.
