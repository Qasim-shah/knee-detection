# The same sensor column reverses direction across four files

The first sensor in cell 01 falls during every rising-voltage run and rises during every falling-voltage run. In the other three cells the pattern is reversed. The second channel also changes its role. In two cells it accounts for less than a quarter of one percent of the median combined absolute movement.

## Orient each run by its electrical trace

Subtract each sensor’s starting reading from its final reading in the 18 matched runs per cell. Keep that difference if final voltage exceeds initial voltage and negate it otherwise. A positive result means that sensor and voltage move in the same direction across the run.

For each run also divide the magnitude of the sensor 2 change by the sum of the magnitudes of the first two changes. Compute this fraction before taking the median. This avoids cancellation when channels have opposite signs.

| Cell | Median oriented sensor 1, µm | Median oriented sensor 2, µm | Positive sensor 1 results | Median sensor 2 share |
|---|---:|---:|---:|---:|
| 01 | −363.269 | −469.538 | 0/18 | 55.88% |
| 02 | +61.767 | +176.139 | 18/18 | 73.82% |
| 03 | +91.406 | +0.010 | 18/18 | 0.089% |
| 04 | +15.991 | +0.037 | 18/18 | 0.201% |

## Check whether a common transformation is justified

In cell 03 the second sensor’s oriented change ranges from −0.142 to +0.306 µm, with nine positive signs out of eighteen. In cell 02 even its smallest oriented change exceeds 166 µm. The third sensor has only one distinct reading throughout each cell’s three files, including the intervening rest samples.

Preserve the channels separately with a record of sign conventions. Treating all three as equivalent moving probes would average a constant with two signals whose relative roles change sharply. These are recorded distances. The files alone do not establish a common geometric transformation to thickness, and the cell and preload labels cannot be separated experimentally here.

---

### Source and measurement scope

Independent calculations on Jun Yin’s [experimental data for battery swelling prediction](https://doi.org/10.5281/zenodo.18315429), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cells 01–04 correspond in order to preload labels 0, 1.5, 5 and 15 kN. Match each electrical log to its three SP files by displayed local date and time. Treat each uninterrupted device run with current above 0.2 A and more than 500 rows as active. Require both endpoints inside one SP file and use nearest samples. Sensor readings are in µm. Only one cell represents each preload.
