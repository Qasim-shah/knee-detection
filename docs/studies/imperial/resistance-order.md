# Does an early rise in pulse resistance identify the cell that will fade faster?

If two cells share an ageing protocol and base temperature, can the larger early resistance rise identify the larger subsequent capacity loss? In **21 of 35 matched pairs** the ordering is correct. An early capacity-loss comparison gets 23 right. These records offer little reason to replace that simpler ranking with the pulse measurement alone.

## A prospective ordering test on archived data

Use all 40 performance summaries. Define an early score as 100 times the fractional increase in the reported 0.1-second resistance between sets 0 and 2. Define a second score as the percentage loss of C/10 capacity from set 0 to 2. For both, the target is the percentage loss of C/10 capacity from set 2 to set 8, relative to set 2. The early values are available at the boundary and the target concerns the following six sets.

Construct every unordered pair within each combination of experiment and nominal test temperature. A hit requires the cell with the higher score to have a greater subsequent loss. Compare unrounded values. There are no tied comparisons here.

| Experiment | Pairs | Resistance hits | Early capacity hits |
|---|---:|---:|---:|
| 1 | 9 | 4 | 4 |
| 2,2 | 3 | 2 | 2 |
| 3 | 9 | 5 | 7 |
| 4 | 7 | 5 | 5 |
| 5 | 7 | 5 | 5 |
| Total | 35 | 21 | 23 |

The difference in hit totals comes entirely from experiment 3. Giving each of the 15 test conditions equal weight instead of each pair yields 60.0% for resistance and 64.4% for early capacity loss.

## A counterexample and a check on pooling

In experiment 1 at 10 °C, cell B’s resistance increased by 2.798% versus 0.818% for A. Yet B lost 11.108% of its set-2 capacity in the next six sets and A lost 12.436%. The early capacity ranking also misses this pair.

Pooling all 780 possible pairs reverses the numerical preference. Resistance gets 501 right and early capacity gets 479. Most comparisons now cross experimental conditions. That exercise evaluates a different use case from prioritizing cells on the same test.

Pairs reuse cells, so the hit counts cannot be read as independent trials. The capacity score and target share a boundary measurement and can share its error. There was no model fitting or independent replication. This comparison cannot rule out incremental value for resistance in a joint predictor.

---

### Data and reproducibility

This is an independent secondary analysis of the [Imperial College 21700 cycling dataset](https://doi.org/10.5281/zenodo.10637534) by Niall Kirkaldy, Mohammad Amin Samieian, Gregory Offer, Monica Marinescu and Yatish Patel, version 1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [experiment descriptions](https://zenodo.org/records/10637534) and [original paper](https://doi.org/10.1016/j.jpowsour.2024.234185). Calculations and tables here are new. Cell letters are local to an experiment. Unless specified, the input is the per-cell CSV under Summary Data → Performance Summary in each experiment archive. The observations are laboratory measurements or published derived quantities, with no synthetic cells added.
