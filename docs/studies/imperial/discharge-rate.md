# When a faster reference discharge changes the retention verdict

At the eighth ageing set, **eight of forty cells** fall below 80% retention on the C/10 discharge. Using each cell’s C/2 history instead puts **fourteen** below the same line. Six classifications change even after giving each rate its own beginning-of-life denominator.

## Compare like with like

Use the same 40 cells at sets 0, 2, 4, 6 and 8. Every cell has both capacity tests at those checks. The intervening odd sets have no C/2 result and contribute no paired observations. Use the ageing set index to define the comparison, without assuming equal physical exposure across protocols.

For each rate, divide a cell’s discharge capacity by that cell’s set-zero capacity at that rate and multiply by 100. Subtract C/10 retention from C/2 retention. A negative difference means that the faster test shows a larger fractional loss.

| Ageing set | Negative differences | Median difference, percentage points | Smallest | Largest |
|---|---:|---:|---:|---:|
| 2 | 25 | −0.325 | −2.613 | +0.628 |
| 4 | 24 | −0.276 | −7.018 | +0.564 |
| 6 | 31 | −0.512 | −11.614 | +0.659 |
| 8 | 35 | −1.120 | −26.297 | +0.510 |

The largest separation at set 8 is experiment 3, cell B. It retains 73.94% at C/10 and 47.65% at C/2. Removing that one cell shifts the median difference to −1.081 points. The direction survives. The magnitude for that individual should prompt inspection of its underlying test records before interpretation.

## Decision sensitivity

Count only strictly lower values as below the line. Compare full-precision capacities before rounding.

| Retention line | Neither below | Only C/10 below | Only C/2 below | Both below |
|---|---:|---:|---:|---:|
| 80% | 26 | 0 | 6 | 8 |
| 85% | 15 | 0 | 7 | 18 |
| 90% | 6 | 0 | 0 | 34 |

The 90% rule yields identical classifications despite sizable differences in some measurements. Agreement at one threshold cannot validate interchangeability. A useful export retains the discharge rate and its corresponding baseline alongside the retention estimate.

This is a paired comparison of observed summaries. It does not separate instrument variation, protocol sequence or physical mechanisms. The threshold lines are analytic choices for comparing reports.

---

### Data and reproducibility

This is an independent secondary analysis of the [Imperial College 21700 cycling dataset](https://doi.org/10.5281/zenodo.10637534) by Niall Kirkaldy, Mohammad Amin Samieian, Gregory Offer, Monica Marinescu and Yatish Patel, version 1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [experiment descriptions](https://zenodo.org/records/10637534) and [original paper](https://doi.org/10.1016/j.jpowsour.2024.234185). Calculations and tables here are new. Cell letters are local to an experiment. Unless specified, the input is the per-cell CSV under Summary Data → Performance Summary in each experiment archive. The observations are laboratory measurements or published derived quantities, with no synthetic cells added.
