# What counts as one frequency in an impedance fit?

In the NCM workbooks, weighting every recorded row equally gives a median **13.76% smaller** mean complex error than weighting every frequency equally. A file reader can change a reported fit score without changing any predicted impedance.

## Inspect the repeated keys

Use each worksheet as a separate spectrum. Within that sheet, group rows by exact numeric frequency, preserving the original precision. For each repeated frequency, compare the pair of measured components and the pair of fitted components separately.

| Family | Spectra | Numeric rows | Distinct sheet–frequency keys | Repeated groups |
|---|---:|---:|---:|---:|
| NCA | 76 | 7,945 | 6,273 | 760 |
| NCM | 52 | 5,558 | 4,414 | 520 |
| NCM+NCA | 63 | 2,263 | 2,200 | 63 |

All 1,343 repeated groups have the same fitted pair within the group. None have identical measured pairs throughout. Keeping the first row for each key would remove genuine variation. Each NCA or NCM spectrum has 22 more rows than distinct frequencies. Each mixed-family spectrum has one extra.

## Recompute the score two ways

For each row take the square root of the sum of squared real and imaginary residuals. First average these distances directly within a spectrum. Then average the distances at each frequency and give each distinct frequency equal weight. Calculate 100 times the first mean divided by the second, minus 100. A negative result favors the row-weighted score.

| Family | Minimum shift | Median shift | Maximum shift |
|---|---:|---:|---:|
| NCA | −18.104% | −12.563% | +15.751% |
| NCM | −18.343% | −13.758% | −11.431% |
| NCM+NCA | −1.582% | +0.959% | +7.472% |

The direction is consistent only in the NCM group. To reproduce the equal-frequency mean without collapsing rows, weight each distance by the reciprocal of its frequency count and divide the sum by the number of distinct keys.

Keep the row-weighted result for a question about a typical recorded observation. For the mean error at a sampled frequency, report the alternative explicitly. Neither rule guarantees uniform coverage of the continuous frequency range, and averaging the measured components before taking a distance can cancel opposite errors.

---

### Source and sample

Jiangong Zhu and coauthors, [open voltage-relaxation and impedance data](https://doi.org/10.5281/zenodo.6405084), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [original study](https://www.nature.com/articles/s41467-022-29837-w). The calculations here use the impedance ZIP and its eleven condition workbooks. Treat only rows with six numeric entries in columns A–F as measurements and check that measured and fitted frequencies coincide. Two sheets begin with data instead of headings. The resulting 191 spectra come from representative cells and provide repeated observations, not 191 independent cells. Tables and calculations are new.
