# A row-wise match loses 223 simulated trips in one haul case

In LFP case 8, matching capacity and trip count by row number pairs the final capacity reading with 257 trips. The trip series actually reports 480 trips before that capacity record ends. At the last shared timestamp the simulated capacity is 325.696 Ah, about 4.30 Ah higher than its final value.

## Audit the two time grids

Use the capacity-time and tripcount-time workbooks for both chemistries. Pair sheets by their case number. Compare every X value in seconds after removing the header, ignoring the row counter in column A. Fourteen of the sixteen pairs have identical time vectors. The other two fail in different ways.

| LFP case | Capacity rows | Trip rows | Exact shared times | Last common second |
|---|---:|---:|---:|---:|
| 6 | 1,359 | 847 | 847 | 22,177,382 |
| 8 | 774 | 1,451 | 726 | 9,502,720 |

Case 6 has a shared prefix. At 1,115 trips the aligned capacity is 357.960 Ah. Its own series continues to 333.189 Ah at second 35,599,156. Pairing the two terminal values would attach that later capacity to the earlier trip count.

Case 8 also has a different cadence. Row 774 in the capacity table represents second 10,131,866. The same numbered trip row represents second 5,065,933. The difference is 58.63 days. Truncating both tables to the shorter length preserves this offset.

## Test the alignment rule

Intersect the two time columns and take the largest common coordinate. Independently take the earlier of the two final times and bracket it in both series. For these two files the latter method lands exactly on a shared observation and returns the same values. No extrapolation is needed.

Use an explicit time key and preserve records outside common support. The difference of 223 trips compares two ways of reading the export. It cannot tell us how many trips occurred beyond the last trip record.

---

### Simulation source and limits

Independent calculations on Aaron Swift, Jason M. Porter and Alexandra M. Newman’s [heavy-duty vehicle battery simulations](https://doi.org/10.5281/zenodo.15106607), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cases 1–4 are large and 5–8 small. Within each size the cases follow 20 °C at 2 C and C/3, then 40 °C at 2 C and C/3. Workbook columns X and Y carry the coordinate and reported quantity. These are model outputs. They do not establish field performance or operating limits.
