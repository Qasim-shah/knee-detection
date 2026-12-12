# Deduplicating a millisecond clock drops 2,035 measurements

In the MCU6 file, sorting by timestamp and keeping one row per millisecond appears to clean up duplicate readings. But 2,033 of the tied pairs disagree on current. A neighboring recording with virtually the same number of samples has no clock ties at all.

## Inspect the clock independently of the signals

Subtract the first Time from each timestamp and convert to integer milliseconds by rounding. Difference adjacent values in file order. The two reports have similar total spans and very different interval histograms.

| Report | Rows | 0 ms gaps | 1 ms gaps | 2 ms gaps | Span, ms |
|---|---:|---:|---:|---:|---:|
| MCU6 | 109,995 | 2,035 | 105,923 | 2,036 | 109,995 |
| MCU4 | 109,994 | 0 | 109,993 | 0 | 109,993 |

The gap counts sum to one less than the row count. Multiplying the counts by their respective widths recovers each final timestamp. Even in MCU6 the elapsed millisecond index differs from the zero-based row number by at most one. The overall rate alone would conceal the collisions.

## Compare the observations inside a tie

No timestamp occurs more than twice. MCU6 has 107,960 distinct millisecond values. Of the tied pairs, 2,009 differ in U. The largest absolute difference in that column is 0.005933. Keeping either first or last therefore changes the retained voltage series. Only two tied pairs have identical I values.

Use file, timestamp and an occurrence number within each timestamp as the observation key. Preserve file order for row-based features and flag zero-width intervals for any finite difference divided by elapsed time. Replacing the clock with row number would impose uniform timing by assumption. The exported precision alone cannot recover sub-millisecond separation or establish the cause of a tie.

---

### Source and scope

Original analysis of Sahar Qaadan, Alexander Popp, Utz Spaeth, Myrel Tiemann and Benedikt Schmuelling’s [engineered HPPC data](https://doi.org/10.5281/zenodo.13730404) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Select Batch33, the Samsung INR21700-50E CSVs labeled MCU6 at 09.50.59 and MCU4 at 09.50.57 on 22 March 2024. Preserve file order. The tests describe these two processed files only, using the original numeric scales.
