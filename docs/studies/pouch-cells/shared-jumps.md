# The largest capacity jumps keep landing on the same cycle numbers

In pack P492, 17 cells produce 205 pairwise coincidences among their five largest capacity changes. Rotating one cell’s change locations relative to the other gives a mean of 8.72. Even removing the busiest coordinate leaves 160 coincidences.

## Count shared locations

For each of the 44 cells compute the absolute capacity change from cycle j − 1 to j at j = 11 through 400. This excludes the first ten cycles and gives 390 candidate locations per cell. Keep the five largest changes per cell. No cell has a tie between fifth and sixth place.

Within each pack compare every unordered cell pair. Count how many of their five locations coincide and sum over pairs. Independently, for each location selected by m cells, add m(m − 1)/2. The two methods agree.

| Pack | Cell pairs | Observed coincidences | Mean after rotation | Busiest cycle | Cells selecting it |
|---|---:|---:|---:|---:|---:|
| P462 | 15 | 16 | 0.96 | 53 | 3 |
| P492 | 136 | 205 | 8.72 | 351 | 10 |
| P531 | 45 | 132 | 2.88 | 226 | 8 |
| P533 | 3 | 12 | 0.19 | 76 | 3 |
| P540 | 28 | 38 | 1.79 | 76 | 6 |

For each pair, rotate the second set through all 390 offsets with wraparound. Each of the 25 cross-set location pairs aligns once. The exact mean is therefore 25/390 per cell pair. Choose the earliest busiest cycle in case of ties.

## Check the direction before interpreting a coincidence

At cycle 76 all three selected P533 changes are decreases, while all six selected P540 changes are increases. A common coordinate alone does not specify a common effect. The rotation comparison also removes any shared ageing trend or scheduled test timing. It is a descriptive benchmark without a probability claim.

When inspecting a sudden loss in one cell, check neighboring records from the same pack at that cycle before assigning an individual change point. Retain the original observations until protocol timing is understood.

---

### Data and interpretation

Original calculations using Bor-Rong (Hypo) Chen, Cody M. Walker, Sangwook Kim, M. Ross Kunz, Tanvir R. Tanim and Eric J. Dufek, [Battery-aging-modes-across-NMC](https://doi.org/10.5281/zenodo.7250553), Zenodo, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use the pouch summary workbook and the CSVs in Battery raw data.zip. Identify each of 44 cells by pack folder and cell number together. Use the numbered Cycle or CycleReorder field for observations. These are independent analyses of the published tables.
