# Only three of 603,587 readings labelled voltage fit the formation range

All twelve EIS time-series files in the characterization archive label the two numerical channels Voltage [V] and Current [A], in that order. The numerical ranges suggest checking that order before using either channel. The separate impedance spectra are outside this audit.

## Establish a reference from another file

For each cell read its formation file, where voltage and current are followed by two temperatures. Group consecutive current samples above +0.1 A, below −0.1 A or between the two thresholds. Collect the first and last voltage of each run. Their minimum and maximum are 2.75 and 4.35 V for cell 4 and 2.75 and 4.3501 V for cells 6 and 15.

In the same cell’s EIS folder pool the timeseriesData files at 0, 5, 25 and 45 °C. Include the numerical readings on the initial timestamp row. Count how many values from each channel fall inside the formation interval, including its endpoints.

| Cell | Rows | Inside from Voltage | Inside from Current | Range of Current as printed |
|---|---:|---:|---:|---:|
| 4 | 201,117 | 1 | 201,115 | 3.51682 to 4.35004 |
| 6 | 201,336 | 1 | 201,336 | 3.51598 to 4.35001 |
| 15 | 201,134 | 1 | 201,134 | 3.51266 to 4.35005 |

Widen both limits by 0.01 V. The first channel still has only three matches. The second now has every reading inside. As a separate check, the first channel has 87,652 values within 0.05 of zero for each cell. The second has none.

## Keep the discrepancy visible

The first channel ranges from −16.7307 to +16.6267 across the files. Its repeated near-zero intervals and sign changes, together with the second channel’s range, suggest transposed labels. Preserve source headers and flag this file family before assigning units. An internal range comparison cannot verify the instrument wiring or establish a corrected schema. Confirmation requires the acquisition mapping or an authoritative corrected export.

---

### Data and reproduction

Original secondary analysis of Robinson Medina, Alessio Alberto Lodge, Feye Hoekstra, Steven Wilkins, Damian Cupid, Akzhan Bekzhanov, Dominik Dvorak, Hansjörg Kapeller, Joze Moskon, Igor Mele and Tomaž Katrašnik, [Characterization, ageing and post-mortem dataset of commercial 58Ah prismatic NMC cells](https://doi.org/10.5281/zenodo.25019208), v2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use 3_Characterization.7z and its README_characterization.md. The [record overview](https://zenodo.org/records/25019208) describes three pristine cells, 4, 6 and 15. These calculations describe the released tables and do not generalize to other cells.
