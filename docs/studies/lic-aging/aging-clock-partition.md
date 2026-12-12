# Thirteen intervals contain nearly a third of the cycling clock

The first and last aging cycle starts in the LIC log are separated by 9,395,150 seconds. Multiplying the median start spacing by 699 would give just 6,514,680 seconds. The difference is concentrated between blocks of repeated cycling.

## Recover starts without using cycle labels

Find consecutive runs with current above 250 A. Keep runs whose internal sample spacing reaches ten seconds, separating the long charging segments from short reference pulses. This selects 700 starts. Take the first timestamp of each, from 219,513 through 9,614,663 s, then difference adjacent starts.

Use 86,400 seconds as a separator. The thirteen intervals above that value follow cycles 50, 100 and every subsequent multiple of 50 through 650. The source ReadMe independently describes a block length of 50 cycles. No adjustment of the cutoff is needed to recover those boundaries.

| Start interval | Count | Minimum, s | Median, s | Maximum, s | Total, s |
|---|---:|---:|---:|---:|---:|
| Inside blocks | 686 | 9,170 | 9,320 | 9,850 | 6,423,820 |
| Between blocks | 13 | 223,240 | 225,014 | 264,668 | 2,971,330 |

## Choose the clock for the question

Adding the two totals recovers the full span. The between-block intervals are only 1.86% of the 699 differences yet account for 31.63% of elapsed time. A trend drawn against cycle number gives these intervals the same width as an ordinary cycle transition.

Keep cycle number for repeated-load comparisons and actual timestamps for elapsed-time comparisons. The longer intervals include parts of the adjoining cycling record, rests and reference measurements. Treating their entire duration as inactive storage would overstate rest time. This accounting also omits the period before the first aging start and everything after the last start.

---

### Data and scope

Independent analysis of Robert Gray and Christopher Vagg’s [280 Ah prismatic LFP cell data](https://doi.org/10.5281/zenodo.20813753) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use LIC_aging_data.csv and LIC_aging_analysed.csv in aging.zip. Follow the archive ReadMe for units. Time is in seconds, voltage in V, current in A and the two surface temperatures in °C. The record contains 14 blocks of 50 aging cycles on one cell. All associations are descriptive.
