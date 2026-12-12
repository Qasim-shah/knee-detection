# A first crossing can pair thermal events thousands of timestamps apart

In the original VTC6A trace the mid-can and water block maxima occur 87.765 time units apart. Estimate the delay by comparing first passages through 99% of each signal’s range and the apparent gap grows to 9,595.737. The landmarks pick out different parts of a long record.

## Reproduce the pairing failure

Use T4 with T7 for 48X and T12 with T15 for VTC6A. Subtract the first time of the mid-can maximum from the first time of the water block maximum. Sum the actual intervening sample intervals as a check. For a second estimator locate the first reading at or above the minimum plus 0.99 times the range of each channel. Subtract the corresponding timestamps in the same order.

Now center a window on the mid-can maximum. Include rows within 500 time units on either side. Recompute both channels’ extrema and first 99% crossings inside it.

| Cell and file | Peak gap | Global 99% gap | Local 99% gap |
|---|---:|---:|---:|
| 48X original | 75.462 | 61.598 | 53.898 |
| VTC6A original | 87.765 | 9,595.737 | 67.752 |
| 48X MkII | 264.714 | 164.613 | 218.464 |
| VTC6A MkII | 83.861 | 34.511 | 53.850 |

The anomalous global pair uses times 194398.935 and 203994.672. Centering on the peak excludes the earlier crossing. Doubling the window radius changes that local estimate to 61.595, still far from the global result.

## What survives the choice of landmark

Every peak gap is positive. Even its sign fails to transfer to some other definitions. At 50% of the full range, original VTC6A reaches the water block landmark 27.154 time units earlier than the mid-can landmark. Inspect the event window and identify the intended excursion before aligning logs. None of these differences alone estimates a thermal time constant.

---

### Source and scope

Independent analysis of M. Waseem Marzook and James Eaton’s [cylindrical cell benchmark data](https://doi.org/10.5281/zenodo.7385979) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use Thermal.zip, the 48X-VTC6A-NC-Cell-Scale CSV and its MkII counterpart. The ReadMe and ThermConfig put 48X first and VTC6A second. Use all complete 17-field rows, excluding two date footers in MkII. The CSV header leaves units unspecified, so time and temperature use the exported numeric scales.
