# Forward filling adds 18 kJ to one side of a power comparison

A wide spreadsheet can make every column look as if it covers the same run. In power_T_P.xlsx the last recorded power at 2200 rpm is zero. At 2700 rpm it is 75 W. This difference matters when software carries a last observation through the full temperature record.

## Count elapsed intervals before integrating

Read the separate time columns B and F. Both start at second 1 and increment by one. Power ends at second 80 and temperature at second 320. The shared span is 79 of 319 seconds, or 24.76%. No interval from zero to the first timestamp is supplied.

For each adjacent pair of measured powers multiply their average by one second. Add the resulting joules. As a check on the convention, separately sum just the left readings and just the right readings over those same 79 intervals.

| Power trace | Left, J | Trapezoids, J | Right, J |
|---|---:|---:|---:|
| 2200 rpm | 17,282 | 17,265.5 | 17,249 |
| 2700 rpm | 23,190 | 23,173.5 | 23,157 |
| Paired difference | 5,908 | 5,908 | 5,908 |

The agreement in the last row has a specific cause. The paired difference starts and ends at 75 W. Its intermediate values actually range from 61 to 85 W. Summing those differences directly gives the same result.

## A missing tail is a separate assumption

Hold the two final readings for the remaining 240 seconds and repeat. The integral at the lower speed is unchanged. The higher one grows to 41,173.5 J. The apparent gap is now 23,908 J, over four times the measured-window estimate.

Mark power unavailable after second 80. For example, the 2700 rpm temperature rises by 3.26 °C during the shared span and 37.76 °C across its entire record. The second rise has no matching full power integral here. Neither the terminal zero nor the apparent agreement between sums establishes what happened outside the recorded window.

---

### Source and scope

Independent analysis of Sara Drvarič Talian, Martin Petit, Fabrizio Bernini, Thorben Sieling, Nicole Fleck and Robert Mitchell’s [BatCAT experimental characterization release](https://doi.org/10.5281/zenodo.21040207) (2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use the LIB use-case folder, Mixing process recording. The vibration sheets report frequency in Hz and amplitudes in g RMS. The W,T,P workbook reports seconds, W, °C and atm. Results describe the released numbers only. The files alone do not establish how the signals were generated.
