# Can separate rate and depth effects reproduce the eight protocols?

At 5,120 equivalent cycles an additive fit misses the eight capacity ratios by just **0.17 percentage points RMS**. At 6,000 EC even the best such fit misses by **3.07 points RMS**. The experimental layout shows exactly where that loss of fit comes from.

## Two checks for a partially filled grid

Use B1–B8. For each EC target, linearly interpolate capacity against the second column within each file and multiply by 100. Give each protocol one vote. Allow every discharge rate its own offset and every window width its own offset, refitting at each target.

If the two offsets add, changing the rate should have the same effect at two different widths. Two independent differences of differences can be checked with the available protocols.

* **P** compares the 5 C minus 1 C contrast at width 40 against that at width 60. Compute (B7 − B6) − (B4 − B1).
* **Q** compares 3 C minus 1 C at width 80 against width 60. Compute (B8 − B5) − (B3 − B1).

| EC | P, points | Q, points | Minimum RMS error, points |
|---:|---:|---:|---:|
| 1,280 | −1.45 | −2.95 | 0.54 |
| 2,560 | −0.15 | −4.66 | 0.85 |
| 3,840 | +1.58 | −2.18 | 0.55 |
| 5,120 | +0.49 | +0.90 | 0.17 |
| 5,760 | +7.26 | −2.00 | 1.46 |
| 6,000 | +14.21 | −6.09 | 3.07 |

## Reproduce the minimum

Write the two signed coefficient lists above as vectors a and b. Each has squared length four and they share B1 with the same sign, so their inner product is one. The least-squares residual is a times (4P − Q)/15 plus b times (4Q − P)/15. Square its eight entries, average and take the square root. As a check, subtracting this residual gives values exactly reconstructed from the four width-60 readings and two width offsets measured at 1 C. Residuals sum to zero within every rate and width.

The 2 C reading has zero residual by construction. It occurs at just one width. A second width at that rate would add a genuinely new check. The late discrepancy also depends on interpolation near steep declines and cannot establish an interaction mechanism.

---

### Data and interpretation

Original calculations from Natascia Andrenacci and Vincenzo Sglavo, [capacity measurements under different stress conditions](https://doi.org/10.5281/zenodo.20730558), Zenodo, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The archive describes 20 Ah NMC–graphite cells and 0.5 C capacity checks. An equivalent cycle (EC) in this record represents a 20 percentage point charge window. Capacity ratios are relative to the initial measurement. Each protocol has one file, so these comparisons cannot separate protocol effects from individual cell differences.
