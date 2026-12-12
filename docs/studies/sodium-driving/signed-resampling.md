# A one-second mean can erase a small part of the positive charge

A ten-sample average preserves the signed sum on a regular grid. It does not necessarily preserve the sum of the positive parts. In six sodium-ion driving steps, that distinction costs between 0.027% and 0.605% of a positive-charge estimate.

## Compare two ways to compress the same samples

Use the first 13,200 readings of steps 9, 20 and 31. Their first-to-last spans are all within 0.001 s of 1,319.9 s. For this resampling experiment assign 0.1 s per reading and discard the final unmatched row of each step. Split into 1,320 groups of ten.

Within each group first average the positive parts of current, taking negative values as zero. In the alternative calculation average the signed values and then take the positive part. Sum each series of group estimates and divide by 3,600 to obtain Ah on this nominal grid.

| File and step | Separate signs first, Ah | Average first, Ah | Reduction |
|---|---:|---:|---:|
| bat6 9 | 0.176384 | 0.176336 | 0.027% |
| bat6 20 | 0.079521 | 0.079496 | 0.032% |
| bat6 31 | 0.075127 | 0.075047 | 0.107% |
| bat5 9 | 0.066271 | 0.066174 | 0.146% |
| bat5 20 | 0.025557 | 0.025496 | 0.237% |
| bat5 31 | 0.025251 | 0.025098 | 0.605% |

## A check against selecting one sample per group

Take each possible fixed offset from zero to nine and sum positive current at that offset across groups. Averaging the ten estimates reproduces the separate-sign result by rearrangement. In bat5 step 31 individual offsets differ from that reference by less than 0.09%, yet averaging signed readings first loses over 0.60%.

The loss comes from cancellation within groups. Keep both directional sums when both totals matter. This tests numerical compression under nominal spacing. Timestamp integration and the instrument’s counters can differ at boundaries.

---

### Source and scope

Independent analysis of Shuquan Wang, Feng Gao, Hao Tian, Yusen Zhang and Wenjia Pan’s [sodium-ion driving records](https://doi.org/10.5281/zenodo.13836819) (2024, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)), associated with their [state-of-charge study](https://doi.org/10.1016/j.est.2024.112571). Use the two Driving_cycle_data_temp25 CSVs for bat6 and bat5. The three blocks A, B and C denote Step Index 9–15, 20–26 and 31–37. Match by step and within-step row unless specified. These checks concern the data and do not evaluate the published model.
