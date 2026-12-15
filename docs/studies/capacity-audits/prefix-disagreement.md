# Locate the interval of greatest accumulated disagreement between two columns

Comparing two exported capacity columns by their grand totals can hide a localized mismatch. In pack 2 the net difference is about −0.255 in summed capacity units, but a run from index 742 through 747 accumulates a discrepancy with magnitude 3.264.

## Find the interval without scanning every pair

In Cycle_Capacity.mat read cyc_cap in row order. At each row take column three minus column two. Form the running sum of those differences, starting with an explicit zero before the first row. Take the maximum running sum minus the minimum. The interval begins immediately after the earlier extreme and ends at the later one. Use the first occurrence of each extreme.

The table reports actual first-column indices. Contiguous refers to observed rows, so an interval can include gaps in cycle numbering. Net is the final running sum. The maximum span is unsigned.

| Pack | Rows | Net | Max span | First index | Last index | Excluded | Screened span |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1983 | -2.0784 | 2.77976 | 624 | 1994 | 1 | 2.77976 |
| 2 | 1976 | -0.25457 | 3.26423 | 742 | 747 | 1 | 2.99659 |
| 3 | 1984 | -2.3505 | 2.3505 | 2 | 2000 | 0 | 2.3505 |
| 4 | 1980 | -1.83191 | 5.818 | 1369 | 1379 | 2 | 3.44071 |
| 5 | 1984 | 7.61803 | 7.61803 | 2 | 2000 | 2 | 7.61772 |
| 6 | 1983 | 13.77553 | 13.77553 | 2 | 1999 | 1 | 10.43671 |

Every interval sum is the difference of two running sums. Its magnitude cannot exceed their full range. Taking both extremes achieves the bound, regardless of their order. As a check, directly summing the differences between the two selected boundaries recovers the reported magnitude.

Recompute after temporarily excluding rows with absolute column differences above 0.1. The last columns give the exclusion count and the new maximum span over retained rows. In pack 4 removing two rows reduces the maximum from 5.818 to 3.441. In pack 3 the unscreened maximum already covers the full record.

This identifies where a reviewer can begin comparing the columns. The filter illustrates sensitivity to large mismatches and may join previously separated runs. The sum has no implied physical interpretation as energy or a measured loss mechanism.

---

### Data and scope

Max Naylor Marlow and Billy Wu’s [parallel pack study data](https://doi.org/10.5281/zenodo.10207731). Select the six packs in Cycling_Characterisation.zip → Data. Keep pack numbers separate and use only finite paired entries at the stated indices. The results are descriptive. No temperature assignment or operational recommendation follows from the pack number. Original secondary analysis and new tables. Source data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
