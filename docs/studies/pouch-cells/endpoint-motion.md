# Both voltage endpoints move more than 30 mV while their span barely changes

For P492 cell 24 the end-of-charge voltage rises by 35.40 mV and the end-of-discharge voltage rises by 32.73 mV. Their span grows by just 2.67 mV. Storing only that difference would hide a substantial upward shift of both endpoints.

## Separate motion from widening

For every pouch cell, take the median of each endpoint over cycles 1–10 and again over 391–400. All histories reach the later window. Subtract the earlier median from the later one and convert volts to millivolts. Write c for the charge endpoint change and d for the discharge endpoint change.

Compute the change in width as c − d and the change in midpoint as (c + d)/2. Adding and subtracting half the width change from the midpoint change recovers the original c and d for all 44 cells.

| Pack | Cells | Median width change, mV | Median midpoint change, mV | Larger absolute movement at discharge |
|---|---:|---:|---:|---:|
| P462 | 6 | +166.51 | −50.24 | 6 |
| P492 | 17 | −7.48 | −8.24 | 1 |
| P531 | 10 | +66.22 | −35.17 | 10 |
| P540 | 8 | +108.91 | −55.89 | 8 |
| P533 | 3 | +77.90 | −30.63 | 3 |

Across all packs, 33 spans widen and 37 midpoints move down. Exactly 22 cells have endpoints that move in opposite directions. Pack summaries are medians of the cell-level quantities.

## Challenge the time windows

Compare single cycles 1 and 400 instead. The number of widening spans becomes 32. P492 cell 24 now shows a slight narrowing of 0.31 mV, while its midpoint still rises 32.65 mV.

Preserve both coordinates when a downstream comparison needs the direction of movement. The reconstructed midpoint describes two recorded endpoints. It is neither a resting voltage measurement nor evidence identifying a particular degradation mechanism.

---

### Data and interpretation

Original calculations using Bor-Rong (Hypo) Chen, Cody M. Walker, Sangwook Kim, M. Ross Kunz, Tanvir R. Tanim and Eric J. Dufek, [Battery-aging-modes-across-NMC](https://doi.org/10.5281/zenodo.7250553), Zenodo, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use the pouch summary workbook and the CSVs in Battery raw data.zip. Identify each of 44 cells by pack folder and cell number together. Use the numbered Cycle or CycleReorder field for observations. These are independent analyses of the published tables.
