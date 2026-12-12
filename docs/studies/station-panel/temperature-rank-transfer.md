# A temperature ranking transfers almost perfectly once and then loses its entire top decile

A list of positions with high average temperature appears stable between the first two station directories. Testing the third directory changes the conclusion even with the same column mapping and summary statistic. This makes a useful check on whether a benchmark depends on which pair of files was chosen.

## Use position as the comparison key

Within each directory average each temperature sequence over all its rows. Rank the 240 means from lowest to highest. All means are distinct within a directory. Compare corresponding positions by Spearman correlation, calculated both as the correlation of ranks and as one minus six times the sum of squared rank shifts divided by 240 × (240² − 1).

Also intersect the two sets of highest-ranked positions at three different list lengths.

| Pair | Rank correlation | Top 5 shared | Top 24 shared | Top 60 shared |
|---|---:|---:|---:|---:|
| A and B | 0.9967 | 5 | 22 | 57 |
| A and C | 0.1179 | 0 | 0 | 14 |
| B and C | 0.1010 | 0 | 0 | 12 |

For perspective, two uniformly and independently drawn lists of length k from 240 positions would share k²/240 entries on average. At 24 positions that reference is 2.4 and at 60 it is 15. This is a scale comparison only. Neighboring temperature channels need not be independent.

## Limits on using a frozen list

The largest absolute rank movement from A to B is 25 places. From A to C it is 215. The A leader remains first in B but falls to 72nd from the top in C. A ranking that looks stable at several cutoffs in A and B offers little coverage of C’s upper tail.

These are numbered positions. Continuity of physical identities across directories is unverified. Different record lengths, overlapping periods or a changed mapping could all affect the result. Revalidate the mapping and the list in each intended evaluation set before interpreting a persistent spatial pattern.

---

### Data and reconstruction

Original analysis of Slam Idea’s [energy storage monitoring dataset](https://doi.org/10.5281/zenodo.18471156) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). In BatteryData.zip take the three directories in lexical order as A, B and C. Within each, concatenate each of the 30 groups by increasing sample range in the filenames, verifying contiguous indices starting at zero. Map local columns 1–8 to the eight global positions named in each file. Keep the published scales and row indices. Headers specify neither units nor a clock interval.
