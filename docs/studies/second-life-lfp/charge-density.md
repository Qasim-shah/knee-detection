# Moving a voltage grid by 2.5 mV moves one charge peak by 17.5 mV

A histogram of delivered charge by voltage can produce a peak even where adjacent voltage differences vanish. Its location can also depend on the choice of bin origin. Three of 23 charging records move by more than a full 5 mV bin when the grid shifts by half a bin.

## Form a charge measure

Take all rows before the first current below 5.9 A. Within that prefix keep consecutive pairs with positive elapsed time. Of 59,363 intervals, voltage rises on 58,351, falls on 946 and stays unchanged on 66. Dividing each charge increment by its voltage increment would fail at those 66 flat intervals.

Assign each pair’s trapezoidal charge in Ah to its mean voltage. Sum the assigned charge in half-open 5 mV bins, then divide by 0.005 V. Report the center of the fullest bin. Start bin boundaries at integer multiples of 5 mV, then repeat with every boundary moved up 2.5 mV. In a tie use the first bin encountered. Both grids preserve total charge.

| Filename capacity | Original center, mV | Shifted center, mV | Absolute shift, mV |
|---|---:|---:|---:|
| 4.954 Ah | 3,457.5 | 3,475.0 | 17.5 |
| 5.019 Ah | 3,472.5 | 3,460.0 | 12.5 |
| 4.520 Ah | 3,487.5 | 3,475.0 | 12.5 |

## Check the height without a fixed origin

Sort the assigned voltages. Starting at each observed voltage v, sum weights at voltages from v inclusive to v + 5 mV exclusive. This finds the largest possible window total because a window can slide right to its first occupied point without losing any positive weight.

The original grid’s peak height falls a median 1.67% below this maximum. The largest deficit is 5.44% in the 3.81 Ah file. Report the origin with any peak location. The weighted histogram measures charge occupancy and does not estimate a signed local derivative when the voltage reverses.

---

### Data and scope

Original secondary analysis of Minghui Ji, Hong Yue, Yan Shao and Qunzhi Zhu, [Second-life LFP battery dataset](https://doi.org/10.5281/zenodo.18630889), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use the 23 charging workbooks in SLBs_LFP_charging_data.zip in recorded row order. The authors describe the Ah value in each filename as the average of three capacity tests. Prior service histories are unknown. Results apply to this archive only.
