# Aligning the other end of a voltage curve reverses a comparison

Two half-cell trace pairs show different average separations between charge and discharge voltage. Aligning the lower ends of the recorded charge coordinates gives the LiGr pair the larger gap. Aligning the upper ends gives the LiLNMO pair the larger gap. Both calculations use the same measurements.

## Construct three alignments

Take program lines 6 and 8 in each DLR Basytec POCV file. Identify direction from the Command field. Use U in volts and signed Ah-Step multiplied by 1,000. Reverse discharge row order so the signed coordinate increases. Subtract the first coordinate within each oriented trace. The charge and discharge spans are 6.288 and 6.174 mAh in LiLNMO, and 6.316 and 6.411 mAh in LiGr.

1. **Fractional.** Divide each coordinate by its own span, matching both endpoints.
2. **Lower end.** Keep the coordinates in mAh, matching the first endpoints.
3. **Upper end.** Subtract each span from its coordinates, matching the last endpoints at zero.

For each alignment, keep only common support. Linearly interpolate voltages on the union of the two coordinate grids. Subtract discharge voltage from charge voltage, integrate the signed difference by trapezoids and divide by the common width.

| Mean difference in mV | Fractional | Lower end | Upper end |
|---|---:|---:|---:|
| LiLNMO | 18.21 | 13.45 | 31.12 |
| LiGr | 25.45 | 33.11 | 23.93 |

## Check the integral

With fractional alignment, integrating each trace separately on its original coordinate and dividing by its own span gives the same two mean differences after subtraction. A separate calculation with 20,000 equal midpoint bins agrees within 0.02 mV for all six results.

Report the alignment and the two individual spans with any mean voltage separation. The endpoints of these recorded sweeps are numerical anchors. Neither matching them nor normalizing the span guarantees a common physical state. The comparison demonstrates sensitivity of a summary statistic and cannot establish a material ranking.

---

### Data and attribution

Original secondary analysis of Simon Clark, Julian Tolchard, Dennis Kopljar, Christina Schmitt and Elias Barbers, [Battery Datasets for Testing Data Pipelines and Workflow Automation](https://doi.org/10.5281/zenodo.18986774), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The authors intentionally included some problematic exports. The calculations here measure consequences for specific files. They do not characterize other instruments or software versions.
