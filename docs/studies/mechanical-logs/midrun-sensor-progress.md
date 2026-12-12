# Halfway through a run, a sensor can already be past its final value

A straight line between two endpoint readings places half the net movement at half the elapsed time. In cell 02 the median fraction during the first scan is about 5% in one direction and 102% in the other. Two individual runs have already passed their endpoint at the midpoint, even after averaging locally with a median.

## Compare the traces at matched elapsed fractions

Take the midpoint between the electrical start and stop times. Choose the nearest sensor 1 reading M in the matched segment. Let A and B be the sensor readings nearest the two boundaries. Compute 100 × (M − A) / (B − A) without clipping. Separate runs by whether the electrical voltage rises or falls.

| Cell | First scan, rising | First scan, falling | Last scan, rising | Last scan, falling |
|---|---:|---:|---:|---:|
| 01 | 39.99% | 55.71% | 55.88% | 56.85% |
| 02 | 5.14% | 101.51% | 45.93% | 86.34% |
| 03 | 25.39% | 78.62% | 62.89% | 70.67% |
| 04 | 32.75% | 75.41% | 68.99% | 72.66% |

Each entry is a median of three runs. In all four rising-voltage series the middle scan lies between the two displayed medians. No single midpoint fraction reproduces even the order of magnitude of the smallest and largest values.

## Check the overshoots

Across all 72 segments, two falling-voltage runs in cell 02 reach 103.00% and 101.51% at the midpoint. Replacing the nearest sample with the median within 30 seconds gives 103.01% and 101.51%. The maximum normalized readings anywhere in those runs are 105.23% and 104.66%.

These percentages measure displacement relative to the observed final change. They are not states of charge. Movement beyond the endpoint is possible when the sensor later reverses. Retain values outside the unit interval in a shape comparison and report their underlying trace before deciding whether to exclude them.

---

### Source and measurement scope

Independent calculations on Jun Yin’s [experimental data for battery swelling prediction](https://doi.org/10.5281/zenodo.18315429), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cells 01–04 correspond in order to preload labels 0, 1.5, 5 and 15 kN. Match each electrical log to its three SP files by displayed local date and time. Treat each uninterrupted device run with current above 0.2 A and more than 500 rows as active. Require both endpoints inside one SP file and use nearest samples. Sensor readings are in µm. Only one cell represents each preload.
