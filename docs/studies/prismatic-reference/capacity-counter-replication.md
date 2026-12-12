# Which one-second convention recovers the published capacity?

The LIC capacity summary gives five discharge capacities to seven decimal places. A direct sum of the negative-current rows reproduces all five within 0.00000011 Ah. Integrating only between the first and last qualifying timestamps misses almost exactly the same amount in every file.

## Reconstruct the measured sum

In each temperature’s capacity CSV verify that Time_s starts at 1 and increases by one throughout. Select Current_A below −1. This separates a single continuous discharge run from the much smaller currents around it. Sum the magnitudes, multiply by one second and divide by 3,600. Compare against LIC_capacity_analysis.csv.

| Test °C | Rows | Sum, Ah | Published, Ah |
|---|---:|---:|---:|
| 15 | 38,446 | 299.02647917 | 299.0264792 |
| 20 | 38,702 | 301.01760384 | 301.0176039 |
| 25 | 38,868 | 302.30872375 | 302.3087238 |
| 30 | 39,016 | 303.45984270 | 303.4598428 |
| 35 | 39,051 | 303.73206678 | 303.7320668 |

## Resolve a nearly constant discrepancy

Try trapezoids over the selected rows only. This counts one fewer interval, subtracting half the first and last sample contributions. At 25 °C the deficit is 7.7768 mAh. Across all five tests the deficit stays between 7.7767 and 7.7769 mAh. One second at 28 A accounts for about 7.7778 mAh.

There is a second possible shortcut. Multiply the row count by exactly 28 A and divide by 3,600. That falls short by 2.035 to 2.067 mAh, despite agreeing closely with the measured current at ordinary display precision.

Keep the convention with the exported statistic. Reproducing the source table establishes numerical compatibility with one reading per second. It does not resolve what happened at subsecond transitions or establish the accuracy of the current calibration.

---

### Data and scope

Independent analysis of Robert Gray and Christopher Vagg’s [280 Ah prismatic LFP cell data](https://doi.org/10.5281/zenodo.20813753) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use capacity_hppc_entropy.zip for the TEMPEST LIC cell. Omit only separator rows with all four fields empty in the raw files. Temperature labels identify tests. The five temperatures do not represent five independent cells.
