# Find a common visit date before joining measurements by day

A multi-chemistry report needs three follow-ups. Calling the first, second and third recorded visits equivalent hides the spread of actual dates. Use the following search to find a nominal date and the smallest symmetric tolerance needed to cover all eligible cells.

## Optimize the visit join

Exclude baseline and day 120 from matching. For each integer day in the specified inclusive range, calculate the absolute distance to each cell’s nearest remaining visit. Take the largest distance across cells. Choose the day minimizing that maximum, favoring the earlier day on a tie. Repeat with only records containing day 120.

The last column counts cells within five days of the selected day, including exact boundary matches. This search uses dates alone. It makes no assumption about the shape of a capacity curve.

| Day range | Cohort | Cells | Target day | Required tolerance | Within five days |
|---|---:|---:|---:|---:|---:|
| 20–40 | all | 84 | 33 | 6 | 69 |
| 20–40 | complete | 75 | 33 | 6 | 60 |
| 45–70 | all | 84 | 60 | 4 | 84 |
| 45–70 | complete | 75 | 60 | 4 | 75 |
| 75–95 | all | 84 | 75 | 18 | 25 |
| 75–95 | complete | 75 | 81 | 3 | 75 |

Day 60 works well. All 84 histories contribute a reading within four days. The first range requires six days, even after restricting to eventual completers. Those results can be checked directly from the extreme first visits at days 28 and 39. The earliest integer midpoint achieving a radius of six is 33.

The later join is more revealing. On complete histories day 81 needs only a three-day allowance. Across all histories the best target hits the lower limit of 75 and requires 18 days. A cell ending at day 57 already forces that minimum distance from any date in the range.

Save the actual visit day and signed offset with every matched value. If a match must precede a forecast, repeat the search with future visits excluded. The symmetric rule here is intended for retrospective comparisons.

---

### Data and scope

Christian Geisbauer, Hans-Georg Schweiger and Yash Kotak’s [calendar ageing tables, v3](https://doi.org/10.5281/zenodo.6685365). Use the six CSV files, keeping chemistry, state-of-charge label, temperature label and cell number together as the key. Days Passed is the time axis. Unless specified, use the 60 °C group and report discharge retention as 100 times Discharge Capacity divided by its own day-zero value. Original secondary analysis and new tables. Source data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
