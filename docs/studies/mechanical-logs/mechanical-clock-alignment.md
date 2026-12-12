# Five electrical runs extend beyond the mechanical record

The electrical log for cell 01 contains 23 long active runs. Its three sensor files cover only 18 of them. Carrying forward the final mechanical reading would assign a constant value to five more runs whose combined current-time exposure is about 149 Ah.

## Establish coverage before resampling

Use the time printed on each data row. Convert both formats to elapsed seconds from the first electrical reading of that cell. Divide the log at a device change or a change in whether current exceeds 0.2 A. For runs above that threshold with more than 500 readings, require that both endpoints fall inside a single mechanical file. Choose the closest recorded time to each electrical boundary.

| Cell | Long electrical runs | Paired | Largest boundary offset, s | Largest endpoint error using a five-second clock, s |
|---|---:|---:|---:|---:|
| 01 | 23 | 18 | 2.48 | 159.35 |
| 02 | 18 | 18 | 2.42 | 155.83 |
| 03 | 18 | 18 | 2.47 | 142.98 |
| 04 | 18 | 18 | 2.43 | 141.25 |

The last column keeps the selected final sensor row but replaces its time with the first observed time of that SP file plus five seconds per row advanced. Across the twelve files this clock understates the full recorded span by 111 to 175 seconds. Small spacing differences accumulate.

## Verify the excluded tail

Each accepted start time occurs once, and all five rejected runs begin after the final SP timestamp. For each rejected run multiply each current by seconds to the next sample within that run and sum, dividing by 3600. The result is 148.85 Ah of unsigned exposure. It is neither a net capacity estimate nor a measurement of mechanical motion.

Keep missing sensor coverage explicit. The small offsets in the third column measure timestamp proximity only. Without a shared calibration event this analysis cannot verify synchronization of the physical clocks.

---

### Source and measurement scope

Independent calculations on Jun Yin’s [experimental data for battery swelling prediction](https://doi.org/10.5281/zenodo.18315429), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cells 01–04 correspond in order to preload labels 0, 1.5, 5 and 15 kN. Match each electrical log to its three SP files by displayed local date and time. Treat each uninterrupted device run with current above 0.2 A and more than 500 rows as active. Require both endpoints inside one SP file and use nearest samples. Sensor readings are in µm. Only one cell represents each preload.
