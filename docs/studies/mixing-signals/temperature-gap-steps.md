# Fifteen offset steps explain a moving temperature gap

At second 184 the 2700 rpm temperature jumps by 1.4 °C, larger than any single step on the 2200 rpm trace. Does the gap between the two traces grow continuously? A paired rate calculation reveals how little of the record drives that impression.

## Look at the gap before smoothing

At every integer second from 1 through 320 subtract G from H in power_T_P.xlsx. Round the difference to six decimals to suppress floating point noise. Group consecutive equal values. The gap has 16 constant runs. It starts at 0.54 °C for 51 seconds, reaches 7.3 °C at second 235 and drops to 7.2 °C for the last 60 readings.

Calculate each series’ one-second increments separately. They agree on 304 of 319 intervals. Subtracting these increments gives exactly the same sequence as differencing the rounded gap. At the prominent jump from second 183 to 184, G moves up 0.3 °C while H moves up 1.4 °C. The excess is a single 1.1 °C change of offset.

## What a longer slope estimator shows

For each available starting second take the gap at the end of a window minus its starting value and divide by elapsed seconds. Count nonzero slopes and record the largest positive one.

| Window | Nonzero | Largest excess rate, °C/s |
|---|---:|---:|
| 1 s | 15 of 319 | 1.1000 |
| 3 s | 45 of 317 | 0.3667 |
| 10 s | 149 of 310 | 0.1100 |
| 30 s | 239 of 290 | 0.0867 |

With 30-second windows a majority now show a difference. Overlapping windows reuse the same edges. They cannot supply 239 independent observations of divergent rates. Keep the transition times beside any smoothed chart, especially when estimating how long a feature persists. The numbers resolve the arithmetic of these logged columns, without establishing whether the steps reflect processing or the underlying thermal history.

---

### Source and scope

Independent analysis of Sara Drvarič Talian, Martin Petit, Fabrizio Bernini, Thorben Sieling, Nicole Fleck and Robert Mitchell’s [BatCAT experimental characterization release](https://doi.org/10.5281/zenodo.21040207) (2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use the LIB use-case folder, Mixing process recording. The vibration sheets report frequency in Hz and amplitudes in g RMS. The W,T,P workbook reports seconds, W, °C and atm. Results describe the released numbers only. The files alone do not establish how the signals were generated.
