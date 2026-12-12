# The first ten edges account for at least 93% of the spectral path

A plot that allocates space by distance along the complex impedance trace would give most of its resolution to a small high-frequency region. Across 36 traces even the smallest contribution from the first ten edges is 93.03% of the full path length.

## Measure the plotted distance

Keep the 71 distinct-frequency observations in descending frequency order. Between each neighbouring pair take the square root of the sum of squared changes in real and imaginary components. Add these 70 lengths. This is the distance traced in a plot with equal scales on both axes.

Use the first point below 10 kHz, at 9,975.82 Hz, as the shared boundary. The path from 100,062 Hz to this point has ten edges. The remainder has sixty. Divide the first length by the full length within each trace before taking group medians.

| Temperature | Median full length in mΩ | Median remaining length in mΩ | Median share of first ten |
|---|---:|---:|---:|
| 0 °C | 224.57 | 7.78 | 96.64% |
| 5 °C | 277.93 | 5.67 | 97.99% |
| 25 °C | 513.52 | 3.82 | 99.20% |
| 45 °C | 311.15 | 3.29 | 98.94% |

## Check the source of the leverage

In all 36 traces the largest edge falls within the first five. The high-frequency region contains 105 negative real entries, with at least one in every trace. All real entries from the boundary onward are nonnegative. The smallest leading share occurs in cell 6 at 0 °C and 90% charge.

The full-length medians rise between 0 and 25 °C, while the corresponding remaining lengths fall. A distance-based feature or plot simplifier should therefore record its frequency range. Preserve the complete trace and inspect an additional view of the lower-frequency region. The 10 kHz split is descriptive. Neither a negative real entry nor a long edge alone establishes an instrument fault or a reason to discard a measurement.

---

### Data and reproduction

Original secondary analysis of Robinson Medina, Alessio Alberto Lodge, Feye Hoekstra, Steven Wilkins, Damian Cupid, Akzhan Bekzhanov, Dominik Dvorak, Hansjörg Kapeller, Joze Moskon, Igor Mele and Tomaž Katrašnik, [Characterization, ageing and post-mortem dataset of commercial 58Ah prismatic NMC cells](https://doi.org/10.5281/zenodo.25019208), v2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use 3_Characterization.7z and its README_characterization.md. The [record overview](https://zenodo.org/records/25019208) describes three pristine cells, 4, 6 and 15. These calculations describe the released tables and do not generalize to other cells. Use only the twelve impedanceData CSVs inside EIS. Each contains three spectra, labelled 10%, 50% and 90% state of charge. Multiply real and imaginary components by 1,000 to convert Ω to mΩ. All 36 frequency lists match in file order. Use the first 71 rows of each spectrum, which have distinct frequency labels. Exclude the ten repeated rows at 0.00873428 Hz.
