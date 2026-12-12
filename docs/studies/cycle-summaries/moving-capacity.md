# A nominal 30% window grows to 36% on a moving capacity scale

An unchanged cycle discharge can look like a deeper excursion over time. In experiment 1 the median cell retained 99.99% of its early cycle discharge in Ah but only 76.97% of its initial C/10 reference. Dividing by the later reference changes the apparent size of the window.

## Build a paired comparison

Match the 40 cycle tables to their performance tables by experiment and cell. Within each cell take the first 100 and last 100 cycle rows with all sixteen fields present. These sets do not overlap. Compute a median discharge capacity in Ah in each set. Divide those values by the first and last performance-table C/10 capacities respectively, converting mAh to Ah.

| Experiment and scheduled range | Early normalized discharge | Late normalized discharge | Cycle Ah retained | Reference Ah retained |
|---|---:|---:|---:|---:|
| 1 · 0–30% | 30.01% | 36.02% | 99.99% | 76.97% |
| 2 · 70–85% | 15.09% | 16.72% | 100.01% | 90.30% |
| 3 · 85–100% | 14.98% | 17.51% | 100.00% | 85.13% |
| 4 · full drive cycle | 124.98% | 131.08% | 86.41% | 82.82% |
| 5 · full constant current | 92.18% | 91.87% | 75.09% | 77.42% |

Each column is a separate median of cell results. For each individual cell the late-to-early ratio of normalized values equals the cycle retention divided by reference retention. Applying that identity to column medians can give a different result.

## An important failure of the interpretation

In experiment 4 all eight late discharge ratios exceed 100%. Repeating the calculation with charge capacity gives a median of 100.13%, well below the discharge figure of 131.08%. These ratios cannot be treated as changes in a bounded state of charge. Experiment 5 also shows that the ratio need not rise with age.

Keep the absolute cycle amount, reference capacity and protocol label with each estimate. The reference observations bracket different portions of the experiment and are not synchronized to every selected cycle. This comparison quantifies a change in scale. It cannot reconstruct electrode states or certify the actual endpoints of any cycle.

---

### Data and reproducibility

This is an independent secondary analysis of the [Imperial College 21700 cycling dataset](https://doi.org/10.5281/zenodo.10637534) by Niall Kirkaldy, Mohammad Amin Samieian, Gregory Offer, Monica Marinescu and Yatish Patel, version 1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [experiment descriptions](https://zenodo.org/records/10637534) and [original paper](https://doi.org/10.1016/j.jpowsour.2024.234185). Calculations and tables here are new. Cell letters are local to an experiment. Use the per-cell cycle summary tables. For comparisons with performance summaries, match the experiment and cell letter. Preserve original order and retain empty fields as missing.
