# How much independent information is in three vibration columns?

With three amplitude columns per frequency, a detector might treat agreement across X, Y and Z as three votes. A check on two mixing spectra reveals a much tighter numerical constraint. Every row is compatible with at least one of two linear relations to within 10⁻¹⁴ g RMS.

## Start with a simple background model

Use the zero-frequency row in FFT_2200rpm. Dividing Y and Z by X gives 0.9 and 0.8 to display precision. For each row form two residuals, u = Y − 0.9X and v = Z − 0.8X. Set aside rows where both absolute residuals fall below 10⁻¹² g RMS. This avoids dividing tiny floating point differences by one another.

For the remaining rows, round v/u to the nearest integer. Two values emerge. Freeze those values and the background ratios and test the 2700 rpm table.

| Rows per spectrum | 2200 rpm | 2700 rpm |
|---|---:|---:|
| Both residuals negligible | 915 | 915 |
| Ratio rounds to 4 | 64 | 64 |
| Ratio rounds to 7 | 21 | 21 |

Rounding could hide considerable scatter. As a second check, go back to all 1,000 original rows per file. For each one take the smaller of the absolute errors in v = 4u and v = 7u. Even the largest such error is below 7 × 10⁻¹⁶ g RMS across both files.

## How to use the constraint

A single plane is insufficient. On the second sheet a fixed factor of four misses by as much as 0.12 g RMS. A fixed factor of seven still misses by 0.0225. Choosing the better relation uses the observed Z, so the small two-plane error is a consistency check, not a blind prediction of a missing channel.

When comparing detectors on this export, use the two residuals to check imports. Evaluate any claim of independent corroboration using separately characterized recordings. Algebraic compatibility does not establish whether a sensor, a processing step or a data-generation convention produced the pattern.

---

### Source and scope

Independent analysis of Sara Drvarič Talian, Martin Petit, Fabrizio Bernini, Thorben Sieling, Nicole Fleck and Robert Mitchell’s [BatCAT experimental characterization release](https://doi.org/10.5281/zenodo.21040207) (2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use the LIB use-case folder, Mixing process recording. The vibration sheets report frequency in Hz and amplitudes in g RMS. The W,T,P workbook reports seconds, W, °C and atm. Results describe the released numbers only. The files alone do not establish how the signals were generated.
