# Baseline subtraction improves spectral agreement in only one of two cells

The standard impedance sweep and the sweep in the nonlinear frequency response file each report real and imaginary components in ohms. Can they give interchangeable estimates of change? One cell shows substantial cancellation of the difference between files. Its matched companion shows a larger median difference after subtraction.

## Match the downward sweeps

Take the numbered impedance table from each file, stopping before harmonic data. Begin at the highest recorded frequency and follow the strictly decreasing sequence. Keep the 31 common frequency values from 10,000 to 0.01 Hz inclusive. Each has one observation per sweep in this selection. Use the printed frequency values without interpolation.

Multiply both components by 1,000 to express them in milliohms. At each frequency measure the Euclidean distance between the two component pairs. Do this first at the beginning, then at the end. Finally subtract the beginning components from the ending components separately within each method and measure the distance between those changes.

| Cell | Beginning median | Ending median | Change median | Largest change disagreement |
|---|---:|---:|---:|---:|
| F0001 | 6.114 | 6.765 | 1.006 | 6.530 at 0.015849 Hz |
| F0014 | 4.676 | 3.707 | 6.454 | 17.579 at 0.01 Hz |

All distances are in mΩ. As an arithmetic check, subtract the two methods first and difference those vectors across time. The resulting distance is identical. Subtracting the two scalar lengths would lose the direction of the discrepancy.

## A component that hides the difference

At 0.01 Hz in F0014 the real components change by −39.38 and −38.37 mΩ. The imaginary changes are +20.44 and +2.89 mΩ. The real parts alone make this frequency look unusually consistent.

Using 5 mΩ as a descriptive margin, the change distances fall below it at 27 of 31 frequencies for F0001 and 13 for F0014. This margin describes sensitivity and has no calibration meaning. The files represent different acquisitions. The comparisons cannot isolate excitation effects from timing, drift or other procedural differences.

---

### Data and scope

Original secondary analysis of Fridolin Röder, Christian Plank, Michael A. Danzer and Srivatsan Ramasubramanian, [Degradation path indicators for lithium-ion batteries](https://doi.org/10.5281/zenodo.15755725), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use the two cells listed at 25 °C and 1.5C in extracted_degradation_metrics.xlsx, F0001 and F0014. In each ZIP use the text files whose stem matches the cell name and stage, bol for beginning and eol for end, with the additional nfra suffix for nonlinear frequency response. Results concern two individual cells.
