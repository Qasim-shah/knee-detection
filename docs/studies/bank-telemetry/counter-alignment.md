# Which end of the minute does the charge counter use?

To reconstruct the OPzS archive’s charge column from current, use the current on the **later row**. This convention agrees within 0.01 Ah on all 78,125 eligible one-minute intervals in the selected cell 1 files. Looking at steady periods alone would make the convention hard to identify.

## Test the measurement alignment

Take the First through Sixth, Eleventh, Thirteenth and Fourteenth sessions of cell 1. Preserve file order. Compare adjacent rows when the displayed time advances by exactly one minute, without linking different files. For each interval subtract the earlier Ah value from the later one. Compare this increment with current divided by 60, using the earlier reading, the mean of both readings or the later reading.

Use 0.01 Ah as the absolute discrepancy threshold, since the difference of two independently rounded hundredths can differ from the original difference by that much. Recheck with integer hundredths. Multiply the difference of the counter integers by 120 and compare with twice the chosen current in hundredths of an ampere. The tolerance on this scale is 120. Both calculations flag the same intervals.

| Session group | Intervals | Earlier fails | Mean fails | Later fails |
|---|---:|---:|---:|---:|
| First through Sixth | 61,195 | 43 | 28 | 0 |
| Eleventh | 8,193 | 44 | 20 | 0 |
| Thirteenth | 2,807 | 221 | 175 | 0 |
| Fourteenth | 5,930 | 99 | 98 | 0 |
| All nine | 78,125 | 407 | 321 | 0 |

## Where the test has power

Restrict the comparison to the 256 pairs where current changes by more than 2 A. The mean and earlier choices both fail on every pair. The later reading still passes all 256. An aggregate pass rate above 99% for each method conceals this difference.

The test concerns the arithmetic of the archived counter. It cannot tell us the actual current waveform inside the minute. Use the result to check a file import. Preserve gaps and repeated minutes as separate cases, and avoid treating agreement with the counter as independent calibration of the current sensor.

---

### Data and interpretation

Original secondary analysis of F. J. Rocha-Henríquez, R. Aguasca Colomo and M. Méndez, [experimental 1,200 Ah OPzS battery bank](https://doi.org/10.5281/zenodo.17252822), Zenodo v1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Parse the six cell archives as semicolon-delimited data with decimal commas and day-first timestamps. Use the nominal session words in the filenames. These are stationary lead-acid bank records, used here to study data handling. They do not validate a lithium-ion ageing model.
