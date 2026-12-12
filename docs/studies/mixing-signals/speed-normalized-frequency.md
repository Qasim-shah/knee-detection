# A fixed frequency loses more than 99% of the main vibration peak

A feature extractor trained on the 2200 rpm workbook could store the strongest X-axis peak at 36.637 Hz. Apply that frequency to the 2700 rpm workbook and the returned amplitude is just 0.36% of the actual main peak there. The two workbooks provide a small test for transferring features between operating labels.

## Freeze locations before measuring the second signal

In each FFT sheet use all 1,000 rows in frequency order. Keep interior bins strictly above both neighbors and above 0.009 g RMS on the axis under test. The cutoff separates three conspicuous peaks from the low background here. Use the first file to define the features. Test two mappings to the second file, snapping each prediction to the nearest available frequency.

One mapping preserves Hz. The other preserves the number of oscillations per nominal revolution, calculated as 60 times frequency divided by rpm. That multiplies the source frequencies by 2700/2200. Independently find the local maxima in the second file to score the mapping.

| Source Hz | Target peak Hz | Predicted minus target Hz before snapping, scaled | X amplitude recovered at fixed Hz |
|---:|---:|---:|---:|
| 36.637 | 45 | −0.0364 | 0.36% |
| 73.273 | 90 | −0.0740 | 2.08% |
| 109.910 | 135 | −0.1105 | 7.29% |

All three scaled predictions land within half a target bin (0.15 Hz). Snapping recovers every peak on X, Y and Z. Even the strongest relative recovery for the fixed mapping, Z at the third peak, reaches only 13.49%.

## A transfer check for the feature table

Keep the original Hz alongside the normalized coordinate. Inspect the residual in Hz before snapping. An error just smaller than half a bin will disappear from a peak match count, and here the error grows with peak order. This comparison tests two nominal labels and a selected set of isolated maxima. It cannot establish speed stability or predict whether an unrelated background feature follows the same scaling.

---

### Source and scope

Independent analysis of Sara Drvarič Talian, Martin Petit, Fabrizio Bernini, Thorben Sieling, Nicole Fleck and Robert Mitchell’s [BatCAT experimental characterization release](https://doi.org/10.5281/zenodo.21040207) (2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use the LIB use-case folder, Mixing process recording. The vibration sheets report frequency in Hz and amplitudes in g RMS. The W,T,P workbook reports seconds, W, °C and atm. Results describe the released numbers only. The files alone do not establish how the signals were generated.
