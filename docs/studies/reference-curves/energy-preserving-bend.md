# Preserving discharge energy can create a false upward turn

A line drawing can preserve every block’s measured energy and still suggest that voltage rose at the end of a block. This happened in the first block of all three later discharges when I used one bend at each block’s midpoint. Allowing the bend to move horizontally fixes the problem without changing the energy target.

## Solve for the missing point

In each discharge with N observations use zero-based row boundaries nearest to k(N − 1)/10 for k from 0 through 10, rounding ties to even. For each block take the increasing counter in mAh as x. Integrate voltage by summing each adjacent voltage average times its counter increment. Divide this energy in mWh by the block width in mAh to get its mean voltage M.

Keep the endpoint voltages P and T. Place one bend at half the counter width and join the points by straight lines. Its height H must be 2M − (P + T)/2, since the two trapezoids average to (P + 2H + T)/4. In all initial discharges, every bend stays between its endpoints. Here are the first blocks at RPT15.

| Cell | P, V | H, V | T, V | Excess energy if H is raised to T, mWh |
|---|---:|---:|---:|---:|
| A | 4.146722 | 4.033735 | 4.033932 | 0.035 |
| D | 4.155691 | 4.043351 | 4.049118 | 1.136 |
| F | 4.142368 | 3.995473 | 4.012754 | 3.209 |

## Move the bend

Set its height to T and place it at fraction (2M − 2T)/(P − T) of the width from the left. This makes the area above T a triangle of exactly the required size. The fractions are 0.49825, 0.44589 and 0.36667 for A, D and F. Reintegration with unrounded values gives errors below 0.00000001 mWh per corrected block.

Finer plotting alone does not guarantee the desired shape. With 50 blocks instead of ten, F still needs the adjustment in its first block, now at fraction 0.27329. Verify that P exceeds T and the proposed fraction lies inside the block before using this construction.

The horizontal segment is a drawing convention. It carries the correct area while sacrificing local detail. Use the actual samples to examine small voltage reversals or estimate slopes.

---

### Data and reproducibility

This is an independent secondary analysis of the [Imperial College 21700 cycling dataset](https://doi.org/10.5281/zenodo.10637534) by Niall Kirkaldy, Mohammad Amin Samieian, Gregory Offer, Monica Marinescu and Yatish Patel, version 1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [experiment descriptions](https://zenodo.org/records/10637534) and [original paper](https://doi.org/10.1016/j.jpowsour.2024.234185). Calculations and tables here are new. Cell letters are local to an experiment. Use Experiment 5, Processed Timeseries Data → 0.1C Voltage Curves for A, D and F at reference tests RPT0 and RPT15. These are the first lettered cells at the 10, 25 and 40 °C ageing labels respectively in experiment_metadata.xlsx. Each label here has one selected cell.
