# A voltage band loses more capacity than the whole discharge

In Figure 10a the full discharge loses 31.062 mAh/g between cycles 2 and 262. Capacity delivered from 3.0 to 3.5 V falls by 33.830 mAh/g. The apparent excess is possible because the portion below 3.0 V increases.

## Integrate by capacity increment

Use the C/20 discharge pairs in Figures 10a and 11b. Read the first coordinate as cumulative capacity and the second as voltage. Confirm that the first coordinate at the end of each curve matches the corresponding cycle in Figure 8 or 11a-1. These files cover different full-cell conditions, so calculate changes separately.

For each adjacent pair of points take the increase in capacity. Above a threshold, credit all the increase if both voltages meet it and none if neither does. For an interval crossing the threshold, credit the fraction given by the higher voltage minus the threshold divided by the absolute voltage difference. This assumes a straight line between samples.

Subtract the amount above 3.5 V from that above 3.0 V to obtain the middle band. Report cycle 2 minus cycle 262, so a negative entry indicates an increase in delivered capacity.

| Voltage region | Figure 10a loss in mAh/g | Figure 11b loss in mAh/g |
|---|---:|---:|
| At least 3.5 V | 0.852 | 0.105 |
| 3.0 to below 3.5 V | 33.830 | 27.083 |
| Below 3.0 V | −3.619 | −1.292 |
| Whole discharge | 31.062 | 25.895 |

## How much depends on interpolation?

Assigning all or none of each crossing interval to the upper side changes the range of each threshold estimate by less than 0.149 mAh/g per curve. Even allowing this full ambiguity at both cycles cannot remove the increase below 3 V. The three regions sum to the observed total change before rounding.

A shift between voltage regions may reflect a change in the voltage curve itself. These are partitions of delivered capacity. The analysis does not identify a lost material fraction or attribute the difference between files to a single test factor.

---

### Data and reproducibility

Independent analysis of Sebastian Büchele’s [sodium manganese hexacyanoferrate dataset](https://doi.org/10.5281/zenodo.14359482), Zenodo v1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [record](https://zenodo.org/records/14359482) identifies the associated work by Büchele and colleagues. Use the semicolon-delimited tables named by figure, preserving empty fields and the printed cycle numbers. Capacities are in mAh/g. These are individual published series without a population uncertainty estimate.
