# Which active-material loss rankings survive a one-spread perturbation?

The largest experimental positive-electrode loss in the pouch summary remains first when every numerical value can vary by one reported standard deviation. The next two entries tie at 23.8%. Either can rank as low as sixth. Reporting a fixed top three hides that distinction.

## Compare all eligible pairs

Use the 23 rows with experimental %LAM_PE and its standard deviation. For a sensitivity multiplier w, give each entry a range from its stated value minus w times its spread to the value plus that amount. Allow entries to vary independently inside these ranges. Count a pair as ordered only when the ranges are strictly disjoint.

For a second calculation compare the absolute difference of the two central values with w times the sum of their spreads. It must be strictly larger. Both calculations give the same counts.

| Multiplier | Ordered within one pack, of 61 | Ordered across packs, of 192 |
|---:|---:|---:|
| 0 | 60 | 192 |
| 1 | 44 | 169 |
| 2 | 30 | 141 |

At one spread, 213 of 253 comparisons retain a strict order. That pooled fraction weights comparisons between different packs more than three times as heavily as comparisons within a pack.

## Bound an individual rank

For the best possible position, place an entry at its upper endpoint and count other entries whose lower endpoints still exceed it. Add one. For the worst position, place it at its lower endpoint and count how many others can reach or exceed that value.

P492 cell 26 has a lower endpoint of 26.21%, above every other upper endpoint. P492 cells 31 and 33 each range from 22.27% to 25.33%, giving positions two through six. P492 cell 36 can occupy positions two through eight.

One reported spread, for P492 cell 42, is zero. It stays fixed in this arithmetic exercise. A zero in the worksheet does not certify exact knowledge. These perturbations use published spreads as sensitivity scales, without interpreting them as confidence intervals or assuming a distribution for the physical losses.

---

### Data and interpretation

Original calculations using Bor-Rong (Hypo) Chen, Cody M. Walker, Sangwook Kim, M. Ross Kunz, Tanvir R. Tanim and Eric J. Dufek, [Battery-aging-modes-across-NMC](https://doi.org/10.5281/zenodo.7250553), Zenodo, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use the pouch summary workbook and the CSVs in Battery raw data.zip. Identify each of 44 cells by pack folder and cell number together. Use the numbered Cycle or CycleReorder field for observations. These are independent analyses of the published tables.
