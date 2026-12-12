# All 44 cells are marked for training. Only 22 have both targets.

A training recommendation in the pouch summary workbook looks like a natural filter for a joint study of ageing mode and positive-electrode active material loss. Every cell carries the recommendation. Exactly half have both an explicit mode and an experimental %LAM_PE value.

## Build a target inventory

Read columns G, H and I on each pack sheet. Count a target only if the cell’s own row supplies it. Leave empty cells empty. Check that the four measurement files for each pack and cell contain a complete cycle sequence through the end count in column E. All 44 histories pass that test.

| Worksheet | Mode present | Experimental value present | Both |
|---|---:|---:|---:|
| P462 | 6 | 0 | 0 |
| P492 | 7 | 8 | 7 |
| P531 | 6 | 6 | 6 |
| P533 | 3 | 3 | 3 |
| P540 | 6 | 6 | 6 |
| Total | 28 | 23 | 22 |

There are six mode-only rows, one experimental-only row and fifteen with neither target. Requiring both removes P462 completely. A comparison between a single-target and a joint model on their respective training subsets would also compare different pack compositions.

## Test a tempting fill rule

Cell numbers alone yield only 33 distinct identities. Five numbers appear twice and three appear three times. For each number, collect the nonblank experimental values across packs. If the collection has a unique value, consider assigning it to every blank row with that number. This would create six apparently complete numerical labels borrowed from other cells.

Cell 4 demonstrates another failure. P462 has no numerical target. P531 and P540 have 5.17 and 1.21 respectively, and their mode labels differ. Picking the first nonblank match would depend on sheet order.

Keep separate inclusion masks for each target. For a paired model comparison, report performance on the shared 22 and describe the other cases separately. Missing fields in this worksheet do not establish that the original experiments lacked any other source of annotation.

---

### Data and interpretation

Original calculations using Bor-Rong (Hypo) Chen, Cody M. Walker, Sangwook Kim, M. Ross Kunz, Tanvir R. Tanim and Eric J. Dufek, [Battery-aging-modes-across-NMC](https://doi.org/10.5281/zenodo.7250553), Zenodo, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use the pouch summary workbook and the CSVs in Battery raw data.zip. Identify each of 44 cells by pack folder and cell number together. Use the numbered Cycle or CycleReorder field for observations. These are independent analyses of the published tables.
