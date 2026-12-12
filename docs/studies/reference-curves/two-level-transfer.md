# Three initial voltage profiles choose the same split, then all three move

Suppose a compact lookup table has room for two numbers to describe the gap between charge and discharge. Where should the second number take over? On an integer percentage grid, all three initial profiles put the boundary after 14%. Each later profile chooses a different boundary. Keeping the original table still beats carrying over a single number.

## Build the lookup table

Keep charge rows above 10 mA and the full discharge, whose current is below −10 mA throughout. Within each direction subtract the first charge-counter reading from every reading and divide by the resulting span. For each integer p from 10 to 90, interpolate charge voltage at p% and discharge voltage at (100 − p)% using adjacent counter readings. Take charge minus discharge in mV.

For each possible last percentage in the lower region, 10 through 89, take the midpoint of the minimum and maximum gap within each region. This minimizes the largest absolute error there. Any alternative moves farther from at least one extreme. Pick the split with the smallest worst error across both regions, taking the first in a tie.

## Freeze both the boundary and the two entries

Use RPT0 to set the lookup values, then score all 81 RPT15 locations with no adjustment. For comparison, carry forward the single midpoint of the entire initial gap range. The final two columns describe what is possible when fitting directly on the later data.

| Cell | Initial entries, mV | Frozen single error, mV | Frozen pair error, mV | Later split after | Refit pair error, mV |
|---|---:|---:|---:|---:|---:|
| A | 187.10 / 94.79 | 89.02 | 75.33 | 15% | 31.14 |
| D | 186.24 / 94.31 | 63.24 | 52.84 | 13% | 26.80 |
| F | 184.48 / 93.45 | 87.30 | 77.18 | 16% | 31.61 |

Cell F illustrates the cost of reuse. Its initial two-entry error is 41.27 mV. A budget of 50 mV would accept that fit and reject its later use. Moving the split alone has no guarantee of restoring accuracy because the two entries were fitted too.

These are maximum errors on a specified grid. The endpoints outside that grid are untested. Equal fractions of separate counter spans need not describe equal physical states. This is a test of representation across two measured curves, without an equilibrium interpretation.

---

### Data and reproducibility

This is an independent secondary analysis of the [Imperial College 21700 cycling dataset](https://doi.org/10.5281/zenodo.10637534) by Niall Kirkaldy, Mohammad Amin Samieian, Gregory Offer, Monica Marinescu and Yatish Patel, version 1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [experiment descriptions](https://zenodo.org/records/10637534) and [original paper](https://doi.org/10.1016/j.jpowsour.2024.234185). Calculations and tables here are new. Cell letters are local to an experiment. Use Experiment 5, Processed Timeseries Data → 0.1C Voltage Curves for A, D and F at reference tests RPT0 and RPT15. These are the first lettered cells at the 10, 25 and 40 °C ageing labels respectively in experiment_metadata.xlsx. Each label here has one selected cell.
