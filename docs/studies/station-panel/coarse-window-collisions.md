# Rounding creates 15,149 matching current windows where exact comparison finds none

A duplicate detector can give opposite advice depending on when it rounds the station records. In the second directory, almost half the 32-reading current windows can be found in the first after coarse binning. No sequence of even six consecutive values matches at full parsed precision.

## Search across directories

Use the cur column of the first group in each directory. Include all overlapping windows, even those spanning consecutive file segments. Put all length-m tuples from the reference directory into a set. Count each starting position in the query directory once if its tuple occurs anywhere in that set. There is no tolerance on the original parsed numbers.

Repeat after dividing each current by a bin width and rounding to the nearest integer, with exact ties going to the even integer. Keep the same start positions.

| Reference → query | Available 32-point windows | Exact | Width 1 | Width 10 | Width 100 |
|---|---:|---:|---:|---:|---:|
| A → B | 32,530 | 0 | 0 | 15,149 | 28,670 |
| A → C | 9,749 | 0 | 0 | 56 | 9,267 |
| B → C | 9,749 | 0 | 0 | 170 | 9,310 |

## Check that the search can find genuine equalities

At length four the exact match counts are 100, 2 and 1 in table order. At length five they fall to 2, 0 and 0. At length six every count is zero. Any longer identical sequence would contain an identical six-point prefix, so the zero count extends to every longer window.

Use a binned hit to nominate a pair for closer inspection. Retain the full precision trace to decide exact duplication. Coarse overlap may reflect common loading patterns and low variation within bins. Conversely, exact inequality cannot exclude recordings of related events with timing or measurement differences. Overlapping hits do not count independent episodes.

---

### Data and reconstruction

Original analysis of Slam Idea’s [energy storage monitoring dataset](https://doi.org/10.5281/zenodo.18471156) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). In BatteryData.zip take the three directories in lexical order as A, B and C. Within each, concatenate each of the 30 groups by increasing sample range in the filenames, verifying contiguous indices starting at zero. Map local columns 1–8 to the eight global positions named in each file. Keep the published scales and row indices. Headers specify neither units nor a clock interval.
