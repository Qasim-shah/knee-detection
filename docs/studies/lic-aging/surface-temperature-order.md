# Average and peak temperature pick different surface positions in 1,143 segments

The LIC record includes a point near the middle of the cell face and another near the edge. During many high-current segments the middle has the lower average reading but the higher maximum. A single summary cannot answer both questions about the warmer location.

## Separate signs and preserve the two sensors

Find contiguous runs above 250 A or below −250 A. Keep runs with uniform ten-second spacing, giving 700 positive and 700 negative segments. Use the original midT and edgeT columns. Within each segment compute the difference of the two means and the difference of the two separate maxima, middle minus edge.

Also calculate the minimum and maximum of the simultaneous difference. Verify that the mean difference falls between those bounds in all 1,400 segments.

| Segment | Median mean difference, °C | Median peak difference, °C | Middle mean lower and maximum higher |
|---|---:|---:|---:|
| Positive | −0.108 | +0.186 | 553 of 700 |
| Negative | −0.160 | +0.319 | 590 of 700 |

## Check whether the ordering changes in real time

In every segment the simultaneous difference takes both positive and negative values. For the positive segments its observed range across all samples extends from −1.323 to +1.541 °C. The median first-row difference is +1.107 °C while the median last-row difference is +0.264 °C. Checking only the endpoints would obscure the negative differences inside.

Use the paired difference series to describe when a location is warmer. Use individual maxima for the separate question of what each sensor reached. The maxima can occur at different times, and two surface points cannot establish an internal temperature distribution. All segment counts refer to repeated observations of the same cell.

---

### Data and scope

Independent analysis of Robert Gray and Christopher Vagg’s [280 Ah prismatic LFP cell data](https://doi.org/10.5281/zenodo.20813753) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use LIC_aging_data.csv and LIC_aging_analysed.csv in aging.zip. Follow the archive ReadMe for units. Time is in seconds, voltage in V, current in A and the two surface temperatures in °C. The record contains 14 blocks of 50 aging cycles on one cell. All associations are descriptive.
