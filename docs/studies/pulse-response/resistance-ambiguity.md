# One resistance reading can point to two parts of a cell’s life

The Bath ageing summary has 15 distinct resistance values. Even so, the recorded resistance falls from 299 to 264 µΩ over the first 100 cycles before rising to 401 µΩ at cycle 700. Capacity decreases at every checkpoint. A lookup that interpolates between resistance measurements must confront two branches.

## Begin with the measured pairs

Read LIC_aging_analysed.csv in aging.zip. Convert the reported resistance from ohms to integer microohms and preserve the capacity in Ah. Form the 105 unordered pairs of checkpoints. For each tolerance, retain pairs whose absolute resistance difference is at most that tolerance. Find the largest capacity gap among them.

| Tolerance, µΩ | Pairs | Largest capacity difference, Ah | Cycle pair |
|---:|---:|---:|---|
| 0 | 0 | — | — |
| 2 | 2 | 14.630 | 0 and 350 |
| 5 | 4 | 15.929 | 0 and 400 |
| 10 | 17 | 15.929 | 0 and 400 |

The tolerance settings are sensitivity tests. They are not claims about instrument precision. Across all 105 pairs, 12 have lower resistance at the later checkpoint despite lower capacity. Restrict the comparison to cycles 100 onward and none do. At a tolerance of 5 µΩ that shorter record has only one eligible pair, separated by 2.014 Ah.

## Now add an explicit interpolation assumption

Join consecutive observations by straight segments in the resistance–capacity plane, keeping chronological order. At 295 µΩ the falling branch intersects at approximately 300.380 Ah. The rising branch intersects at 287.214 Ah. Neither value is a direct observation at 295 µΩ. Both follow from the same interpolation rule.

At 280 µΩ the two estimates are 298.475 and 292.936 Ah. The ambiguity therefore changes across the shared resistance range. Simply sorting the points by resistance before interpolation would connect observations far apart in time.

Preserve cycle history or branch membership for this record. The turnaround is specific to the measured sequence. The analysis neither explains its origin nor establishes the performance of a predictor on other cells.

---

### Source and scope

Robert Gray and Christopher Vagg, University of Bath, [280 Ah prismatic LFP cell, characterisation and aging data](https://doi.org/10.5281/zenodo.20813753), Zenodo v2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This secondary analysis uses the TEMPEST LIC cell record. The calculations and tables here are new. The source contains a single cell, so repeat observations cannot establish between-cell variability.
