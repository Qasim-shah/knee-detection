# A low-frequency run of eight dominant readings grows to seventeen

In two nonlinear response files the first of nine reported harmonic values is the largest at each of the eight lowest frequencies before ageing. At the end of the experiment its uninterrupted run extends to seventeen frequencies in both cells. Requiring a margin above the file’s noise value changes how far the two cells agree.

## Reconstruct the comparison

In each nfra file take the 36 rows marked data: normalized in the THD block. Match to the numbered frequency table by position. The rounded frequency labels agree to within 0.5%. Retain the 25 entries below 1,000 Hz. These occur once apiece in descending order. Use the printed harmonic-block labels for the results.

Start at 0.01 Hz and move upward until the first listed harmonic value fails to exceed all eight others. Count a tie as failure. Report the highest frequency reached without interruption. Repeat with an extra requirement that the leading value exceed the printed noise value, then twice that value, at every included frequency.

| Cell and stage | Largest alone | Also above noise | Also above twice noise |
|---|---:|---:|---:|
| F0001 beginning | 0.251 Hz | 0.158 Hz | 0.0398 Hz |
| F0014 beginning | 0.251 Hz | 0.158 Hz | 0.0251 Hz |
| F0001 end | 15.8 Hz | 15.8 Hz | 1.00 Hz |
| F0014 end | 15.8 Hz | 15.8 Hz | 3.98 Hz |

At the initial 0.251 Hz boundary the largest values are only 0.764 and 0.903 times the corresponding noise entries. The second slot leads at 0.398 Hz. At the final 15.8 Hz boundary the first values exceed noise by factors of 24.42 and 36.74, with the second slot leading again at 25.1 Hz.

The calculation uses column position to avoid assigning an undocumented harmonic order. Noise multiples are sensitivity checks, with no statistical detection claim. The edge is a sampled frequency and can move when a single point fails the rule. Testing more cells would be necessary before treating this as a general indicator of age.

---

### Data and scope

Original secondary analysis of Fridolin Röder, Christian Plank, Michael A. Danzer and Srivatsan Ramasubramanian, [Degradation path indicators for lithium-ion batteries](https://doi.org/10.5281/zenodo.15755725), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use the two cells listed at 25 °C and 1.5C in extracted_degradation_metrics.xlsx, F0001 and F0014. In each ZIP use the text files whose stem matches the cell name and stage, bol for beginning and eol for end, with the additional nfra suffix for nonlinear frequency response. Results concern two individual cells.
