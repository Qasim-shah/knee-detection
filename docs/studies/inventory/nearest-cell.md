# Does the nearest resistance give a useful capacity estimate?

A cell with nearly the same measured resistance can be a poor reference when its model differs. Among 254 labeled records, the mean absolute error of a nearest-resistance estimate rises from **8.00 to 28.06 percentage points** when references must come from other product groups.

## Construct the two reference libraries

Start from rows with both capacities. Remove the Generic and Unknown brands and blank model markers. Define a product group by exact brand, model and rated capacity, retaining groups with at least five records. This leaves 19 groups. Calculate the target as measured mAh divided by rated mAh, multiplied by 100.

Hide the target of one cell at a time. In the first experiment use only the remaining cells from its own group. In the second use all eligible cells outside the group. Exclude the query identifier in both cases.

Compare three simple estimates. Use the median target in the allowed library, the target of the nearest resistance in mΩ or the target of the nearest voltage in V. If several records tie for the nearest distance, take the median of their targets. Use no fitted parameters.

## Evaluate the withheld percentages

| Allowed references | Averaging unit | Median baseline | Resistance neighbor | Voltage neighbor |
|---|---|---:|---:|---:|
| Same group | Cell | 7.36 | 8.00 | 7.98 |
| Same group | Product group | 8.58 | 8.33 | 9.53 |
| Other groups | Cell | 14.87 | 28.06 | 14.27 |
| Other groups | Product group | 16.75 | 28.28 | 16.14 |

All figures are mean absolute errors in percentage points. Equal group weighting first averages errors within products. It slightly favors the resistance neighbor in the same-group experiment even though that rule improves on the baseline in just six of nineteen groups.

Outside the query group, the resistance rule beats the median in only three groups. The voltage rule does so in eleven. Neither measurement provides a uniformly reliable substitute for direct labels.

These are retrospective prediction errors on eligible records. The excluded unrated cases need not resemble this evaluation cohort. The test does not isolate measurement temperature, charge state, history or model effects, and it evaluates no commercial diagnostic instrument.

---

### Data and scope

Secondary analysis of Daniel Hernández de la Iglesia, Carlos Chinchilla Corbacho, Jorge Zakour Dib, Vidal Alonso Secades and Alfonso José López-Rivero, [CERBEA 18650 cell characterization data](https://doi.org/10.5281/zenodo.14878726), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use Data_cells.csv, parsed as quoted CSV with decimal commas. The calculations and tables are original. These are cross-sectional measurements of recycled cells. The analysis concerns reporting and model evaluation only. It provides no assessment of whether any cell can be used safely.
