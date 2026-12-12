# A 605-point preview meets two error limits across 66,319 readings

A fixed sampling interval can work well for a large movement and poorly for a small one. In these 72 active-run traces a five-minute sampling rule produces its largest absolute error in cell 01 and its largest relative error in cell 04. Choosing points by reconstruction error instead meets both criteria using fewer readings.

## Define two tolerances

Work separately on sensor 1 for each matched run, including the samples nearest its start and stop. Require maximum error no greater than 2 µm **and** no greater than 2% of that run’s absolute endpoint change. These are illustrative preview tolerances. They do not describe sensor accuracy.

Keep the endpoints. Draw a straight line between them using actual timestamps. At each interior sample compute the absolute vertical residual in µm. If the largest exceeds the smaller tolerance, retain that sample and repeat on both sides. Break exact ties in favor of the later sample. Stop when all segments pass.

## Verify against every original time

Independently interpolate a value at every recorded time using the neighboring retained samples. Compare with fixed-spacing previews that start at the first sample, keep the next sample at least the stated interval after the last retained one and always include the endpoint.

| Method | Points kept | Runs above 2 µm | Runs above 2% |
|---|---:|---:|---:|
| 30 seconds | 11143 | 0 | 0 |
| 120 seconds | 2869 | 6 | 0 |
| 300 seconds | 1209 | 18 | 21 |
| Split at largest error | 605 | 0 | 0 |

For the five-minute rule cell 01 reaches 10.059 µm absolute error. Cell 04 stays below 1 µm yet reaches 4.60% relative error. With adaptive splitting, the largest absolute error across the collection is 1.988 µm. The largest relative error is 1.996%.

This is offline compression using the full trace. It cannot choose future acquisition times in advance. The check covers sensor 1 at recorded times only. Keep the source files for any analysis of derivatives, fine timing or other channels.

---

### Source and measurement scope

Independent calculations on Jun Yin’s [experimental data for battery swelling prediction](https://doi.org/10.5281/zenodo.18315429), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cells 01–04 correspond in order to preload labels 0, 1.5, 5 and 15 kN. Match each electrical log to its three SP files by displayed local date and time. Treat each uninterrupted device run with current above 0.2 A and more than 500 rows as active. Require both endpoints inside one SP file and use nearest samples. Sensor readings are in µm. Only one cell represents each preload.
