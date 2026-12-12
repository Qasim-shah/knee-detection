# How much capacity information survives in a discharge sample count?

In one 700-cycle record, knowing the number of readings in a fast discharge and the first four reference comparisons gives a same-cycle capacity estimate within 0.778 Ah at nine of ten later checkpoints. The exception is cycle 500.

## Make a coarse predictor

Each selected discharge has an average current within 0.01 A of −280 A. Its elapsed seconds equal ten times the number of samples minus ten. Assign ten seconds to every recorded sample, multiply the count by 280 × 10 and divide by 3,600. One extra sample changes this proxy by 0.77778 Ah. Replacing nominal current with the sum of the measured magnitudes under the same convention changes any discharge estimate by less than 0.00066 Ah.

Match every fiftieth discharge to the corresponding capacity in LIC_aging_analysed.csv. Omit cycle zero, which has no preceding selected discharge. Average the reference minus the proxy at cycles 50, 100, 150 and 200. Add this fixed 2.03979 Ah correction to each subsequent proxy.

| Estimate at cycles 250 through 700 | Mean absolute error in Ah |
|---|---:|
| Unadjusted sample count | 1.610 |
| Most recent previous reference | 1.328 |
| Count with early correction | 0.455 |

## Inspect the largest error

At cycle 500 the count gives 282.333 Ah. The adjusted value is 284.373 Ah and the reference is 283.300 Ah. Between cycles 500 and 550 the reference falls by only 0.187 Ah, while the proxy loses one whole count. Replacing the final count in each block with the median of its last five counts changes none of the fourteen comparisons.

The error reduction uses a completed discharge at the target cycle. This is a contemporaneous estimate and cannot predict that cycle before it occurs. Its fixed correction absorbs both sampling convention and differences between the regular and reference procedures. Neither the offset nor the observed accuracy has been tested on another cell.

---

### Source and scope

Robert Gray and Christopher Vagg, University of Bath, [280 Ah prismatic LFP cell, characterisation and aging data](https://doi.org/10.5281/zenodo.20813753), Zenodo v2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This secondary analysis uses the TEMPEST LIC cell record. The calculations and tables here are new. The source contains a single cell, so repeat observations cannot establish between-cell variability. Use LIC_aging_data.csv in aging.zip. Group consecutive samples by current above +10 A, below −10 A or between those thresholds. Select active runs spanning over 1,800 seconds with peak absolute current above 250 A. They alternate positive then negative 700 times. Number these pairs from one in file order.
