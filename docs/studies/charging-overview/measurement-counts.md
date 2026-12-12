# Two measurement totals disagree with the dated rows

Before allocating a table for the KIT charging experiments, sum the measurement counts by date. The 18 dated rows yield 24,477,891 low-frequency measurements and 2,503,032,280 high-frequency measurements. Both exceed the totals printed below them.

| Measurement series | Printed total | Sum of dated rows | Excess in dated rows |
|---|---:|---:|---:|
| Low frequency | 24,474,687 | 24,477,891 | 3,204 |
| High frequency | 2,502,695,871 | 2,503,032,280 | 336,409 |

Read the first table in the record description and remove the thousands separators before adding. I checked the table independently against the rendered record and the record API. Both sources gave the same 19 pairs of counts including the total. All 18 dates match the charging overview CSV.

## Can the two frequencies be reconciled by a single multiplier?

Divide the high-frequency count by its low-frequency counterpart for each date. Twelve ratios fall within 0.01 of 105. The October 28 ratio is only 26.106, while November 20 reaches 117.170. Even the ratio of the two discrepancies above is about 104.997. Its proximity to 105 cannot identify an omitted interval.

As a stress test use the ratio of the two dated sums, about 102.25686, to predict each high-frequency count from its low-frequency count. Sum the signed errors using the unrounded ratio. They cancel by construction. Sum their absolute values instead and the mismatch reaches **209.34 million measurements**.

## Implication for a loader

Keep the two counts per date and compare each with the corresponding file partition before joining on time. A nearly correct global multiplier can conceal offsetting errors in the individual partitions. The table does not establish simultaneous coverage or a uniform sampling relationship. Only an independent scan of the source waveforms can determine which counts reflect stored observations or explain the difference in the published overview.

---

### Data and reproducibility

Independent calculations using the [KIT charging archive, version 1.0.0](https://doi.org/10.5281/zenodo.17866847) by Sebastian Beichter, Marius Dettki, Maximilian Beichter, Johannes Galenzowski, Jan Martin Reckel, Janik Pinter, Alexander Stein, David Abel, Richard Jumar, Friedrich Wiegel, Simon Waczowicz, Ralf Mikut and Veit Hagenmeyer. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [measurement definitions](https://zenodo.org/records/17866847). Use the dated rows in the record’s charging overview table. The results concern the published counts. No waveform files are required.
