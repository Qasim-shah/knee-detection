# Where the squared impedance error accumulates

The final three rows of an NCM spectrum account for a median **71.13%** of the squared distance between measured and fitted impedance. For the mixed NCM+NCA workbooks that fraction is **3.78%**. The discrepancy suggests different places to inspect when a single fit statistic looks acceptable.

## Follow the error through the sweep

Keep the measured and fitted real and imaginary components paired at each observed frequency. Order the rows from low frequency to high, preserving repeated readings. Square the difference in each component and add the two squares. Sum those values across each sheet. For each endpoint statistic first take a fraction within the sheet and only then calculate the median across sheets.

| Family | Largest error at last row | Median share of last row | Median share of last three |
|---|---:|---:|---:|
| NCA | 72 of 76 | 32.62% | 63.65% |
| NCM | 47 of 52 | 35.22% | 71.13% |
| NCM+NCA | 1 of 63 | 3.06% | 3.78% |

The largest individual residual need not account for most of the total. Only two sheets, both NCM, put more than half their squared error in the last row alone. At the final row the median fraction coming from the real component is 93.86% in NCA and 97.15% in NCM.

## Test the frequency limit

The upper endpoint varies. In NCA alone it runs from approximately 891 to 9,998 Hz. Repeat the calculation using just rows from 1 through 800 Hz in every sheet. Each retained band has at least ten observations.

The last retained point now has the largest squared error in 67 of 76 NCA sheets and all 52 NCM sheets. Its median share drops to 10.87% and 12.74% respectively. In the mixed workbooks it never has the largest error and its median share is 1.93%.

The pattern therefore persists below the original endpoint, even as its concentration changes. Inspect the high-frequency real component alongside the full residual trace. This comparison uses the supplied predictions without refitting them. It cannot establish whether instrumentation, the chosen model or the fitting weights caused the pattern.

---

### Source and sample

Jiangong Zhu and coauthors, [open voltage-relaxation and impedance data](https://doi.org/10.5281/zenodo.6405084), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [original study](https://www.nature.com/articles/s41467-022-29837-w). The calculations here use the impedance ZIP and its eleven condition workbooks. Treat only rows with six numeric entries in columns A–F as measurements and check that measured and fitted frequencies coincide. Two sheets begin with data instead of headings. The resulting 191 spectra come from representative cells and provide repeated observations, not 191 independent cells. Tables and calculations are new.
