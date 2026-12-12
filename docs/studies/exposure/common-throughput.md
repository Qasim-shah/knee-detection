# A drive-cycle advantage that depends on the checkpoint

At 3,000 Ah of recorded ageing throughput the drive-cycle group retains more C/10 capacity on average than the standard group at each of three base temperatures. At 6,000 Ah the 10 °C comparison changes sign and becomes highly sensitive to how capacity is estimated between tests.

## Match on the horizontal axis first

Use only experiments 4 and 5, both covering the full charge range. Each contains three cells at 10 °C, two at 25 °C and three at 40 °C. For each cell, express C/10 capacity as a percentage of its set-zero result. Use cumulative charge throughput in Ah, which includes both charge and discharge during ageing. The target exposures lie inside every record. Neither a common cycle number nor extrapolation is needed.

Locate the two performance checks surrounding the chosen exposure. Weight their retentions in proportion to proximity along the throughput axis. For example, a target one quarter of the way to the later check receives a quarter of its retention and three quarters of the earlier value. Average the estimates separately for each protocol and temperature.

| Base °C | Ah | Drive retention % | Standard retention % | Drive minus standard, points |
|---|---:|---:|---:|---:|
| 10 | 3,000 | 92.049 | 84.896 | +7.153 |
| 10 | 6,000 | 77.577 | 78.475 | −0.898 |
| 25 | 3,000 | 91.475 | 88.896 | +2.579 |
| 25 | 6,000 | 87.997 | 85.543 | +2.453 |
| 40 | 3,000 | 89.710 | 89.173 | +0.537 |
| 40 | 6,000 | 84.522 | 84.148 | +0.374 |

## Challenge the apparent reversal

At 10 °C and 6,000 Ah, carrying forward the preceding check gives a drive advantage of 4.325 points. Taking the next check instead gives a deficit of 0.679 point. Across all nine possible drive-minus-standard cell pairs the interpolated differences range from −10.706 to +14.056 points. Their average reproduces the group contrast. They share cells and cannot be treated as nine independent replicates.

At 25 °C and 6,000 Ah all four paired differences remain positive, between 2.171 and 2.736 points. This contrast is more stable within these records. Neither comparison isolates a causal effect. Throughput matching does not equate time, surface temperature or the detailed current history.

---

### Data and reproducibility

This is an independent secondary analysis of the [Imperial College 21700 cycling dataset](https://doi.org/10.5281/zenodo.10637534) by Niall Kirkaldy, Mohammad Amin Samieian, Gregory Offer, Monica Marinescu and Yatish Patel, version 1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [experiment descriptions](https://zenodo.org/records/10637534) and [original paper](https://doi.org/10.1016/j.jpowsour.2024.234185). Calculations and tables here are new. Cell letters are local to an experiment. Unless specified, the input is the per-cell CSV under Summary Data → Performance Summary in each experiment archive. The observations are laboratory measurements or published derived quantities, with no synthetic cells added.
