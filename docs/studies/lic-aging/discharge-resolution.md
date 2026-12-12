# A 700-cycle discharge proxy takes just 24 distinct sample counts

A simple current sum across the long negative-current segments of the LIC archive produces a staircase. In 665 of 699 adjacent comparisons the sum is unchanged. The spacing of its smallest nonzero steps follows directly from the ten-second observation grid.

## Construct the proxy independently of the reference table

Keep runs below −250 A with every internal gap equal to ten seconds. These are 700 long segments. Exclude the high-frequency reference pulses. For each selected run count its rows n and compute the sum of absolute current times ten seconds divided by 3,600. This assigns a full sample width to each reading.

Compare that total with n × 280 × 10/3,600 Ah, a count-only approximation based on a nominal magnitude of 280 A. Across all runs the measured sum exceeds the approximation by just 0.000605 to 0.000658 Ah. There are 24 distinct counts between 358 and 384.

## What constitutes a visible step?

| Comparison with preceding run | Count |
|---|---:|
| Same row count | 665 |
| Fewer rows | 27 |
| More rows | 7 |

Equal counts give exactly equal integrated proxies in these files. Among unequal counts the smallest absolute change is 0.777780 Ah. One more sample at 280 A contributes 0.777778 Ah, explaining that scale without requiring a sudden physical change in the cell.

The first proxy is 297.8895 Ah over 383 samples. The last is 278.4450 Ah over 358 samples. Connecting them with a smooth curve can hide how little information the adjacent differences contain.

This calculation isolates just the high-current run. It omits partial boundary intervals and other parts of the cycle. Use the finer reference measurements when investigating changes below this sample increment. The plateaus alone cannot establish a period of unchanged physical capacity.

---

### Data and scope

Independent analysis of Robert Gray and Christopher Vagg’s [280 Ah prismatic LFP cell data](https://doi.org/10.5281/zenodo.20813753) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use LIC_aging_data.csv and LIC_aging_analysed.csv in aging.zip. Follow the archive ReadMe for units. Time is in seconds, voltage in V, current in A and the two surface temperatures in °C. The record contains 14 blocks of 50 aging cycles on one cell. All associations are descriptive.
