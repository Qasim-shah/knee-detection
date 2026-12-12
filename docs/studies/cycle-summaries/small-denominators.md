# A single 17-microampere-hour denominator drives a mean ratio above 22

In experiment 5 the arithmetic mean of the field labelled Charge Efficiency is 22.942. The ratio of total recorded discharge to total recorded charge over exactly the same complete rows is 1.00023. The difference follows from one small denominator and two different weighting choices.

## Verify the row calculation

Pool complete cycle rows within each experiment. Require all sixteen fields. For every included row, multiply the reported efficiency by charge capacity in Ah. It reproduces discharge capacity within 0.0000001 Ah. All included charge values are positive.

Compute the equally weighted mean of the reported ratios. Separately divide summed discharge by summed charge. As a check, the second result also equals the mean of the row ratios weighted by their respective charge capacities.

| Experiment | Complete rows | Equal-row mean | Ratio of sums |
|---|---:|---:|---:|
| 1 | 28,114 | 0.99585 | 0.99451 |
| 2 | 37,195 | 1.00194 | 0.99874 |
| 3 | 50,391 | 1.00451 | 0.99543 |
| 4 | 5,568 | 1.31977 | 1.31661 |
| 5 | 9,369 | 22.94221 | 1.00023 |

## Remove one row as a sensitivity check

In cell 5A at cycle 290 the recorded discharge is 3.572849 Ah and the charge is about 0.0000174053 Ah. Their ratio is 205,273.70. Leaving out that one row changes the equal-row mean to 1.03244 and the ratio of sums to 1.00013. The effect on the two summaries differs by orders of magnitude.

Experiment 4 is a useful counterexample. Its ratio of sums remains above 1.31 even after omitting its largest individual ratio. Changing weights alone cannot reconcile a difference in the two totals.

Choose a summary based on whether each row or each recorded Ah should have equal influence. Archive the extreme row for review. The exports alone do not justify deleting it, interpreting a protocol segment as a closed cycle or treating these ratios as physical conversion efficiencies.

---

### Data and reproducibility

This is an independent secondary analysis of the [Imperial College 21700 cycling dataset](https://doi.org/10.5281/zenodo.10637534) by Niall Kirkaldy, Mohammad Amin Samieian, Gregory Offer, Monica Marinescu and Yatish Patel, version 1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [experiment descriptions](https://zenodo.org/records/10637534) and [original paper](https://doi.org/10.1016/j.jpowsour.2024.234185). Calculations and tables here are new. Cell letters are local to an experiment. Use the per-cell cycle summary tables. For comparisons with performance summaries, match the experiment and cell letter. Preserve original order and retain empty fields as missing.
