# How an average gains thirteen points while every continuing series declines

Between indices 150 and 170 the mean retention across available records rises from 81.15% to 94.25%. Each of the six individual histories still reporting at 170 declines. The apparent recovery comes from two histories dropping out.

## Rebuild the mean in two steps

Take the sixteen cycling-folder summaries in 1C groups 02–05. Normalize each discharge to its own index-zero value. At each checkpoint include files with a finite discharge and at least one subsequent row, so the final row of a file is always reserved. Give every included file equal weight.

For each interval calculate the earlier mean again using only the files still present at the later date. Subtract the original earlier mean to isolate the membership change. The later mean minus the recalculated earlier mean is the paired movement. These contributions add to the change a reader sees on an available-records chart.

| Indices | File count | Membership effect | Paired movement | Visible change |
|---|---:|---:|---:|---:|
| 60 to 100 | 16 → 13 | −2.15 | −6.63 | −8.79 |
| 100 to 130 | 13 → 11 | +9.78 | −2.77 | +7.01 |
| 130 to 150 | 11 → 8 | −2.63 | −1.99 | −4.61 |
| 150 to 170 | 8 → 6 | +13.84 | −0.74 | +13.11 |

Entries are percentage points, rounded separately. The sign of the membership effect changes repeatedly. A blanket correction in one direction would fail.

## Identify the disappearing records

Series 05–03 and 05–04 are present at 150 and absent at 170. Without them the earlier mean is already 94.99%. Even the smallest decline among the remaining six is about half a point. An independent calculation averaging six individual changes gives the same −0.74 points.

Publish counts beside the changing mean and show paired differences for named intervals. Restricting the entire chart to the final six also changes the population. Nothing here identifies why observation ended or what the missing trajectories would have done.

---

### Data and scope

Independent analysis of Pirmin Stüble and colleagues’ [From Powder to Pouch Cell research archive](https://doi.org/10.5281/zenodo.12165686) (2024, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). The two numbers in a series label identify the group and file number after summary_1C_ in the CSV name. Indices start at zero. Capacity comparisons use within-file ratios or the original numeric scale because the summary headers omit physical units.
