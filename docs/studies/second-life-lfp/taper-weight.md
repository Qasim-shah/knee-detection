# A third of the recording can carry less than six percent of the charge

Across 23 second-life charging traces the median tail occupies 30.76% of elapsed time and carries 5.75% of integrated charge. In every file the tail’s share of time exceeds its share of charge. Sampling uniformly in time will therefore give this region more weight than sampling uniformly in delivered ampere-hours.

## Define a reproducible boundary

Use the first recorded current below 5.9 A as the start of the tail. In these files no later reading returns to or above the threshold. The boundary voltages range from approximately 3.64968 to 3.65007 V. This is a numerical marker and does not require a controller state label.

Measure tail duration from that timestamp through the last one. For every adjacent pair average the two currents in amperes, multiply by elapsed seconds and divide by 3,600. A repeated displayed second has zero duration. Include a segment in the tail when its left endpoint is the boundary row or later. Subtracting the preceding segments from the complete integral recovers the same tail charge.

| Tail starts below | Median seconds | Median time share | Median charge share | Median tail Ah |
|---|---:|---:|---:|---:|
| 5.9 A | 1,136 | 30.76% | 5.75% | 0.252 |
| 5.5 A | 1,126 | 30.49% | 5.40% | 0.240 |
| 5.0 A | 1,111 | 30.08% | 4.92% | 0.219 |
| 3.0 A | 1,038 | 27.24% | 2.64% | 0.124 |

Compute every share within a trace before taking the median. At 5.9 A the 3.81 Ah file contributes 0.483 Ah after the boundary, while the 5.12 Ah file contributes 0.168 Ah. A fixed correction for dropping the tail would affect those two estimates differently.

Choose the weighting to match the question. Duration describes recording time. Integrated current describes charge measured within the trace. Neither quantity recovers the unobserved service history, and the thresholds are analytical choices for these files only.

---

### Data and scope

Original secondary analysis of Minghui Ji, Hong Yue, Yan Shao and Qunzhi Zhu, [Second-life LFP battery dataset](https://doi.org/10.5281/zenodo.18630889), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use the 23 charging workbooks in SLBs_LFP_charging_data.zip in recorded row order. The authors describe the Ah value in each filename as the average of three capacity tests. Prior service histories are unknown. Results apply to this archive only.
