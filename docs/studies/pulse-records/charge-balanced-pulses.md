# Nearly balanced pulse charge leaves a measurable energy difference

Each pair of opposite pulses in the LIC records transfers almost equal amounts of charge in the two directions. Their signed energy sum stays positive in all 50 pairs. This distinction matters if a summary discards the voltage trace after checking that charge balances.

## Integrate only the two recorded pulse segments

For each of the 1,000 samples in a pulse, use 0.01 seconds per reading. Sum signed current times this interval for charge in coulombs. For energy in joules include the corresponding voltage in each product. Add the two signed integrals within each pair, excluding the intervening low-current rows.

As a check on pairing, the magnitudes of the positive and negative charge totals agree within 0.1% in every pair. Across the ten pairs in each file compare the largest absolute residual charge with the energy distribution.

| °C | Largest residual magnitude, C | Minimum energy, J | Median, J | Maximum, J |
|---|---:|---:|---:|---:|
| 15 | 0.00722 | 273.87 | 314.45 | 358.90 |
| 20 | 0.00786 | 231.32 | 260.70 | 293.89 |
| 25 | 0.00770 | 205.92 | 229.58 | 256.60 |
| 30 | 0.00762 | 182.66 | 200.61 | 218.10 |
| 35 | 0.00767 | 168.91 | 183.50 | 196.49 |

## What a charge-only test misses

If two pulses had equal and opposite charge Q and the same charge-weighted voltage, the energy terms would cancel. With different charge-weighted voltages their sum instead depends on Q times the voltage difference. Multiplying net charge by one common voltage discards that term.

This is signed electrical energy over selected pulses, with the file’s current convention. Changes in stored energy and subsequent recovery are outside the comparison. The values cannot be equated directly with heat or full-cycle losses.

---

### Data and scope

Independent analysis of Robert Gray and Christopher Vagg’s [280 Ah prismatic LFP cell data](https://doi.org/10.5281/zenodo.20813753) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use capacity_hppc_entropy.zip for the TEMPEST LIC cell. Omit only separator rows with all four fields empty in the raw files. Temperature labels identify tests. The five temperatures do not represent five independent cells. In each XXC_hppc CSV classify readings above 1 A, below −1 A and between the two. Group consecutive equal classes. The 1,000-row runs are the twenty pulses, ordered as ten negative and positive pairs. Use the measured signs.
