# A shared 75-point charge range breaks into two 36-point windows

Three vehicle models have catalog entries for both charging and discharging at 5 and 10 kW. Taking the outermost endpoint in each group suggests a common range from 20% to 95%. One group contains a break. The longest continuous comparison available from single listings is only 36 percentage points.

## Intersect coverage instead of extremes

Keep DC measurements with type charging or discharging and labeled power 5 or 10 kW. Restrict to the models represented in discharging. The 20 rows cover twelve combinations of three models, two powers and two directions.

For each listing use the lower and upper of its two recorded percentages as interval endpoints. Represent that interval by the one-point segments it spans. Take the union of segments within each combination. Then intersect those unions across all twelve.

| Model | Common support across its four combinations |
|---|---|
| Honda e | 16–56 and 59–95 |
| Mitsubishi EC | 20–98 |
| Nissan Leaf | 9–100 |
| All three | 20–56 and 59–95 |

The Honda 5 kW discharge listings run from 95 to 59 and from 56 to 15. Combining only the minimum and maximum would silently fill three unrepresented percentage points.

## Require a single listing per comparison

As a separate test, enumerate every integer pair of endpoints from 0 through 100 with the lower strictly below the upper. For each proposed interval require at least one individual listing in every combination that spans the whole interval. Of the 5,050 candidate windows, exactly two tie for the largest width. They are 20–56 and 59–95, each 36 points wide.

Five of the twelve combinations have only one listing. Removing any of those entries eliminates full coverage of the design. Inspect the corresponding time series before committing to either window. Endpoint coverage is a necessary screen for this analysis. It cannot establish uninterrupted measurements, uniform sampling or constant delivered power inside the listed interval.

---

### Source and scope

Original analysis of the measurement catalog in Marcel Esser, Alfio Spina and Christian Rehtanz, [Bidirectional and Unidirectional Charging Profiles of Electric Vehicles](https://doi.org/10.5281/zenodo.14065331), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use the semicolon-delimited measurements.csv. One row is one laboratory measurement listing, with no assumption of independent vehicles or real-world usage frequencies. These calculations use catalog fields only.
