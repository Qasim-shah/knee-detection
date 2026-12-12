# Eleven initial capacity averages reproduce within a microampere-hour

The first-checkup workbook lists one average capacity per cell. The checkup series supplies six capacity columns. Choosing just the discharge total introduces a discrepancy as large as 3.017 Ah. Averaging the charge and discharge totals recovers eleven of the twelve reported averages within 0.000001 Ah. One mismatch remains measurable at a much smaller scale.

## Put the identifiers in order

Use Cell labels paper vs. raw data to match paper numbers and laboratory suffixes. Check both columns against Papernumbers and Datalabels in Capacities and resistances at first checkup. Find each matching Cell in the zero sheet of Capacities in checkups. The first workbook orders rows by paper number and the second by laboratory suffix. A positional comparison reproduces only one average within the same tolerance and misses by up to 1.172 Ah.

Take half the sum of max_CCCV_DIS and max_CCCV_CHA, then subtract Cap_averageAh. As a separate check, reconstruct each combined capacity by adding the CC and CV fields of the same direction. All 24 component sums agree with the individual totals within 0.000001 mAh.

## Follow the remaining residual

For lab cell 35, paper number 10, the discharge total is 201.3982631 Ah and charge is 199.7863180 Ah. The midpoint is 200.5922905 Ah. Against the reported 200.5862093 Ah this leaves **+6.0812 mAh**. In the other eleven rows the largest absolute discrepancy is below 0.00005 mAh.

The residual is about 0.003% of the cell’s reported average. Its significance depends on the required precision. Preserve the original average and keep the reconstruction and residual in separate columns. A mismatch at this scale is evidence of a difference between the exported quantities. It cannot identify a transcription error, a different source reading or the averaging policy used upstream.

---

### Sources and reproduction

M. C. Yagci, O. Richter, R. Behmann and W. G. Bessler, [Degradation modes of large-format stationary-storage LFP-based lithium-ion cells during calendaric and cyclic aging](https://doi.org/10.1016/j.est.2025.116774), Journal of Energy Storage 124, 116774 (2025), and their [research data](https://doi.org/10.5281/zenodo.22010995). Independent calculations use Data.zip from [version 1.1](https://doi.org/10.5281/zenodo.22939281), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Numbers below 100 in cell labels refer to the laboratory suffix, unless marked as paper IDs.
