# Thirty-nine discharge endpoints identify a reversed pair of headers

The sodium-ion voltage-curve files print Voltage first and capacity second in each pair of columns. Read that order literally and the first discharge in Figure 10a ends at a supposed capacity of 1.49972 mAh/g. The other coordinate is 139.36017, exactly the corresponding discharge capacity in Figure 8.

## Test both possible assignments

Read each four-column group as a pair for charge and a pair for discharge. Preserve the cycle identifier from the first header row. Within the discharge pair take the last row with both entries present. Compare each candidate capacity with the same cycle in the capacity tables, using one complete series for all cycles within a file.

| Curves | Discharge endpoints | Independent location of matching numbers |
|---|---:|---|
| Figures 9a and 9b | 13 | Figure 8 half cell |
| Figures 10a and 10b | 13 | Figure 8 full cell with NaPF6 in EC:PC:DMC + FEC |
| Figure 11b | 7 | Figure 11a-1 narrower window |
| Figure 15b | 6 | Figure 15a first row in matching column order |

All 39 first coordinates agree exactly at the printed precision. Using the second coordinate as capacity misses by at least 65.80 mAh/g. As a second check, the first coordinate is nondecreasing in all 78 charge and discharge traces.

## Record a file-specific mapping

For these six CSVs, import each pair as capacity then voltage and retain the printed headers in the audit log. This correction applies to these numerical exports. It makes no assertion about the axes in the associated paper.

The capacity tables also overlap. Figure 11a-1’s wider-window series reproduces 314 entries from Figure 8. Figure 11a-2 reproduces another 313. Equality at all 627 populated cycle keys means these copies cannot independently validate a model trained on the Figure 8 trajectories. The cross-check above establishes consistency between representations of the same measurements.

---

### Data and reproducibility

Independent analysis of Sebastian Büchele’s [sodium manganese hexacyanoferrate dataset](https://doi.org/10.5281/zenodo.14359482), Zenodo v1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [record](https://zenodo.org/records/14359482) identifies the associated work by Büchele and colleagues. Use the semicolon-delimited tables named by figure, preserving empty fields and the printed cycle numbers. Capacities are in mAh/g. These are individual published series without a population uncertainty estimate.
