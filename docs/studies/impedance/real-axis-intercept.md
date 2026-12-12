# How well does the sample nearest 1 kHz locate the real-axis intercept?

Across 191 measured spectra, using the real component nearest 1 kHz differs from a local real-axis interpolation by more than 1% in **174 cases**. Selecting the closer of the two points bracketing the axis reduces the count to **eight**. The remaining large differences all occur in the mixed-family workbooks.

## Construct a geometric reference

Use measured impedance only. Average the real and imaginary components separately at each repeated frequency, then sort by increasing frequency. In every sheet there is exactly one adjacent pair where the imaginary component moves from strictly negative to nonnegative.

Call the two complex points A and B. Start at A and move a fraction equal to minus the imaginary part of A divided by the imaginary change from A to B. The resulting point has zero imaginary part. Retain its real component as the local reference. Use the same fraction along the logarithm of frequency for a descriptive crossing location.

| Family | Minimum crossing Hz | Median Hz | Maximum Hz |
|---|---:|---:|---:|
| NCA | 310 | 560 | 1,341 |
| NCM | 212 | 407 | 711 |
| NCM+NCA | 573 | 1,190 | 1,919 |

## Compare shortcuts on exactly the same sheets

For the first shortcut, take the bracket endpoint with smaller absolute imaginary component. For the second, select the observed frequency closest to 1,000 Hz in log distance. Use only the real part for both. Divide each absolute discrepancy by the interpolated real value.

| Family | Median bracket error | Median fixed-target error | Fixed-target cases over 1% |
|---|---:|---:|---:|
| NCA | 0.102% | 1.994% | 70/76 |
| NCM | 0.091% | 2.575% | 52/52 |
| NCM+NCA | 0.555% | 2.052% | 52/63 |

The nearest available frequencies range from 891 to 998 Hz. They need not land near the crossing. Store the bracket and its two frequencies alongside a derived intercept. When a spectrum lacks a unique crossing, this construction needs an explicit selection or abstention rule.

Interpolation supplies a comparison geometry. It does not independently measure an equivalent-circuit parameter. The bracket shortcut also requires enough of the spectrum to locate the sign change.

---

### Source and sample

Jiangong Zhu and coauthors, [open voltage-relaxation and impedance data](https://doi.org/10.5281/zenodo.6405084), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [original study](https://www.nature.com/articles/s41467-022-29837-w). The calculations here use the impedance ZIP and its eleven condition workbooks. Treat only rows with six numeric entries in columns A–F as measurements and check that measured and fitted frequencies coincide. Two sheets begin with data instead of headings. The resulting 191 spectra come from representative cells and provide repeated observations, not 191 independent cells. Tables and calculations are new.
