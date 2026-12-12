# Extending the rest window reverses which end of the test moves earlier

Looking only at the first five minutes, the post-discharge voltage change at the initial checkup is weighted earlier than the post-charge change in all three cells. Extend the window to 590 seconds and all three comparisons reverse. At the later checkup the post-charge change is weighted earlier under both windows.

## Pair the two rests by clock time

The charge file includes a leading zero-current section starting less than 0.1 seconds after the discharge file ends. It also contains a trailing zero-current section after the positive-current run. Start a fresh clock at the first zero-current observation in each section. Take the rows at nominal ten-second intervals through either 300 or 590 seconds. Each timestamp is within 0.01 seconds of its nominal offset. This keeps both windows inside both records.

Within each rest, divide the change from its first voltage by the signed change through the chosen endpoint. This gives a progress curve from zero to one even when voltage falls. Subtract post-charge progress from post-discharge progress and integrate by trapezoids on the nominal clock. A positive area means the post-discharge change was weighted earlier.

| Cell | RPT0, 300 s | RPT0, 590 s | RPT15, 300 s | RPT15, 590 s |
|---|---:|---:|---:|---:|
| A | +5.41 | −6.59 | −28.02 | −57.32 |
| D | +3.28 | −9.06 | −31.64 | −61.87 |
| F | +2.12 | −10.33 | −56.48 | −99.55 |

## Read the differences in seconds

For an independent check, multiply each ten-second interval’s signed progress increment by its midpoint time and sum within each rest. The post-charge sum minus the post-discharge sum reproduces every area in the table. Small backward steps retain their signs.

A single crossing can disagree with the area. In A at RPT0, over 590 seconds, linear interpolation places halfway progress at 77.80 seconds after discharge and 81.00 seconds after charge. Discharge reaches halfway first despite its later weighted timing.

The longer window also changes the denominator. In that same pair, the discharge-side rise increases from 124.53 to 155.51 mV and the charge-side drop from 20.91 to 25.24 mV. These scores describe movement within a recorded interval. Neither endpoint establishes full relaxation.

---

### Data and reproducibility

This is an independent secondary analysis of the [Imperial College 21700 cycling dataset](https://doi.org/10.5281/zenodo.10637534) by Niall Kirkaldy, Mohammad Amin Samieian, Gregory Offer, Monica Marinescu and Yatish Patel, version 1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [experiment descriptions](https://zenodo.org/records/10637534) and [original paper](https://doi.org/10.1016/j.jpowsour.2024.234185). Calculations and tables here are new. Cell letters are local to an experiment. Use Experiment 5, Processed Timeseries Data → 0.1C Voltage Curves for A, D and F at reference tests RPT0 and RPT15. These are the first lettered cells at the 10, 25 and 40 °C ageing labels respectively in experiment_metadata.xlsx. Each label here has one selected cell.
