# The first sensor reverses after rising voltage and continues after falling voltage

One hour after each of 36 rising-voltage runs the first sensor has moved back toward its starting reading. After all 36 falling-voltage runs it has continued in the same direction as during the run. Taking a ten-minute reading instead preserves all 72 classifications.

## Remove dependence on sensor orientation

Let A and B be sensor 1 at the beginning and end of an active run. For H use the median reading within five seconds of one hour after the electrical endpoint. Check that no new above-threshold run begins before that window ends. Calculate 100 × (B − H) / (B − A).

A positive value denotes a return toward the start. A negative value denotes further movement in the original direction. Reversing the sign of a probe reverses both differences and leaves the ratio unchanged. Classify the electrical run by the sign of the final minus initial voltage.

| Cell | First scan, rising | First scan, falling | Third scan, rising | Third scan, falling |
|---|---:|---:|---:|---:|
| 01 | +1.70% | −8.53% | +8.40% | −31.64% |
| 02 | +3.30% | −2.77% | +2.47% | −4.88% |
| 03 | +3.23% | −1.38% | +2.42% | −3.29% |
| 04 | +5.10% | −8.05% | +5.11% | −22.89% |

Each entry is the median of three runs at one hour. The first and third scans have peak current readings near 37.5 and 112.5 A respectively. The middle scan is included in the count of signs. Repeat the extraction at 600 seconds with the same tolerance to verify the shorter comparison.

A post-run measurement can therefore change an apparent excursion in opposite ways depending on the preceding voltage direction. Keep the elapsed time and direction with any reported amplitude. The ratio depends on the active-run denominator. A larger fraction need not mean a larger absolute movement, and no mechanical cause is identified here.

---

### Source and measurement scope

Independent calculations on Jun Yin’s [experimental data for battery swelling prediction](https://doi.org/10.5281/zenodo.18315429), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cells 01–04 correspond in order to preload labels 0, 1.5, 5 and 15 kN. Match each electrical log to its three SP files by displayed local date and time. Treat each uninterrupted device run with current above 0.2 A and more than 500 rows as active. Require both endpoints inside one SP file and use nearest samples. Sensor readings are in µm. Only one cell represents each preload.
