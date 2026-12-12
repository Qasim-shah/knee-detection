# Multiplying cycle efficiencies misses retention by thirteen points at cycle 400

Treating each reported Coulombic efficiency as the fraction of capacity retained through that cycle gives a simple cumulative estimate. In 44 pouch cells the median absolute discrepancy reaches **13.34 percentage points** by cycle 400. Capping individual efficiencies at 100% improves the median error but makes the estimate worse for 29 cells.

## Test the proposed shortcut

For each cell divide capacity at the target cycle by capacity at cycle 1 and multiply by 100. Separately start with 100 and multiply by every CE value divided by 100 from cycle 2 through the target, inclusive. Recompute the product by summing logarithms and exponentiating. A second version caps each factor at one before multiplication.

| Target | Median measured ratio, % | Median product, % | Median absolute error, points | Median absolute error with cap, points |
|---|---:|---:|---:|---:|
| Cycle 100 | 99.77 | 97.86 | 3.29 | 1.85 |
| Cycle 400 | 95.34 | 91.37 | 13.34 | 8.14 |

At cycle 400, eleven products exceed 100%, while none of the observed ratios do. The cap acts on 5,636 of the 17,556 individual factors. It improves 15 estimates and worsens 29. Comparing only median errors would hide this split.

## Inspect the largest error

P492 cell 32 has a measured capacity ratio of 91.00% at cycle 400. Its uncapped product is 38.10%. The cycle 235 efficiency is 36.937%. Omitting just this one factor as a sensitivity check changes the estimate to 103.15%, crossing the measured value in the opposite direction.

A product can be dominated by a single observation. The calculation gives no grounds to delete it. The tested rule assumes efficiency directly multiplies the preceding capacity, a relationship the two recorded fields need not satisfy. Retain the measured capacity series as its own target and investigate influential observations against protocol records before changing them.

---

### Data and interpretation

Original calculations using Bor-Rong (Hypo) Chen, Cody M. Walker, Sangwook Kim, M. Ross Kunz, Tanvir R. Tanim and Eric J. Dufek, [Battery-aging-modes-across-NMC](https://doi.org/10.5281/zenodo.7250553), Zenodo, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use the pouch summary workbook and the CSVs in Battery raw data.zip. Identify each of 44 cells by pack folder and cell number together. Use the numbered Cycle or CycleReorder field for observations. These are independent analyses of the published tables.
