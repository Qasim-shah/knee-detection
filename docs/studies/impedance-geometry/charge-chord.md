# Can any mixture of the 10% and 90% spectra recover the middle reading?

At 0 °C, 90 of 183 comparisons place the nearest point on the straight line through two charge-state measurements outside the segment connecting them. Even choosing the weight with knowledge of the measured 50% value would put the best allowed estimate at an endpoint in these cases.

## Give the interpolation its best possible weight

At each cell and temperature use the 61 frequencies from 9,975.82 down to 0.00972284 Hz. Treat the real and imaginary coordinates at 10%, 50% and 90% as vectors A, B and C. Define D as C minus A.

Compute the dot product of B minus A with D and divide by the squared length of D. This gives the nearest position along the infinite line in units of the endpoint separation. Clamp it to the interval from zero to one. Measure the distance from B to A plus this weight times D. Compare with the distance obtained at weight one half.

| Temperature | Projection outside segment | Median best error in mΩ | Median midpoint error in mΩ |
|---|---:|---:|---:|
| 0 °C | 90 / 183 | 0.08093 | 0.09328 |
| 5 °C | 75 / 183 | 0.06030 | 0.06989 |
| 25 °C | 84 / 183 | 0.02602 | 0.03457 |
| 45 °C | 17 / 183 | 0.00457 | 0.01310 |

## Work through a boundary case

At 0.980361 Hz in cell 4 at 0 °C, the real coordinates are 4.01743, 3.74814 and 4.21304 mΩ. The imaginary coordinates are −0.560152, −0.424103 and −0.870057 mΩ. The projection weight is −0.706. The closest permitted choice is the 10% reading. Its error is 0.302 mΩ, versus 0.468 mΩ for the midpoint.

The best errors are lower bounds within a restricted model family. The weights depend on the target and vary independently by frequency. They cannot be used as blind predictions. A single common weight across a spectrum would impose an additional constraint.

---

### Data and reproduction

Original secondary analysis of Robinson Medina, Alessio Alberto Lodge, Feye Hoekstra, Steven Wilkins, Damian Cupid, Akzhan Bekzhanov, Dominik Dvorak, Hansjörg Kapeller, Joze Moskon, Igor Mele and Tomaž Katrašnik, [Characterization, ageing and post-mortem dataset of commercial 58Ah prismatic NMC cells](https://doi.org/10.5281/zenodo.25019208), v2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use 3_Characterization.7z and its README_characterization.md. The [record overview](https://zenodo.org/records/25019208) describes three pristine cells, 4, 6 and 15. These calculations describe the released tables and do not generalize to other cells. Use only the twelve impedanceData CSVs inside EIS. Each contains three spectra, labelled 10%, 50% and 90% state of charge. Multiply real and imaginary components by 1,000 to convert Ω to mΩ. All 36 frequency lists match in file order. Use the first 71 rows of each spectrum, which have distinct frequency labels. Exclude the ten repeated rows at 0.00873428 Hz.
