# Four fitted endpoints encode both cell capacity and electrode offset

The performance summary contains separate fitted electrode capacities, high and low endpoint coordinates, cell capacity and an offset. Several of these columns can be reconstructed from the others almost exactly. Using all of them as independent checks of a fit would count the same constraints repeatedly.

## Reconstruct the accessible span two ways

Write P and N for PE Capacity and NE Capacity in mAh. Within each row calculate P × (PE_hi − PE_lo) and N × (NE_hi − NE_lo). Compare each with Cell Capacity. Then compare P × PE_lo − N × NE_lo with Electrode Offset. Repeat the subtraction with the two high endpoints.

Across the 80 drive-cycle rows both span errors stay below 2 × 10⁻¹² mAh. Across the 128 standard rows the largest discrepancy stays below 0.000001 mAh. Both offset reconstructions agree with the supplied offset to within 0.000002 mAh over all 208 rows.

## Worked baseline for drive-cycle cell A

| Quantity | Positive side | Negative side |
|---|---:|---:|
| Capacity, mAh | 5688.12412 | 5425.09837 |
| Low coordinate | 0.10079237 | 0.00765111 |
| High coordinate | 0.96327458 | 0.91194916 |

With unrounded inputs both spans are 4,905.90590 mAh and the offset is 531.81149 mAh. The equality of offsets follows directly by subtracting the two equal spans. Adding the low-end contributions instead of subtracting them gives errors as large as 97.55 mAh in the standard control.

## A field that deserves separate treatment

Comparing the same reconstructed spans with C/10 Capacity gives larger discrepancies, up to 0.01056 mAh. Preserve that field separately when testing numerical consistency. The identities establish algebraic coupling in exported results. They cannot verify that the fitted endpoint coordinates are physically unique.

---

### Data and reproducibility

This is an independent secondary analysis of the [Imperial College 21700 cycling dataset](https://doi.org/10.5281/zenodo.10637534) by Niall Kirkaldy, Mohammad Amin Samieian, Gregory Offer, Monica Marinescu and Yatish Patel, version 1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [experiment descriptions](https://zenodo.org/records/10637534) and [original paper](https://doi.org/10.1016/j.jpowsour.2024.234185). Calculations and tables here are new. Cell letters are local to an experiment. Use experiments 4 and 5, the drive-cycle and standard controls. Read the per-cell Performance Summary files and, where indicated, Ageing Sets Summary → Summary per Set. The two controls have different schedules and separate cells.
