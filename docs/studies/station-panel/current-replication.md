# Why 2,229,030 current entries reduce to 74,301 indexed observations

A collection of 600 CSVs can look like a large panel of independently varying inputs. In the station archive, every group in a given directory reports precisely the same current sequence. A split by group puts that same input history on both sides.

## Check both the alignment and the values

Read the final column, cur, from each group. The last file in each sequence is shorter than the others. Confirm that each inclusive index range has exactly the stated number of rows. Compare every parsed current sequence with group one, then independently check that the minimum and maximum across groups coincide at every index.

| Directory | Rows per group | Last segment | All current entries | Distinct current sequences |
|---|---:|---:|---:|---:|
| A | 31,960 | 3,960 | 958,800 | 1 |
| B | 32,561 | 561 | 976,830 | 1 |
| C | 9,780 | 1,780 | 293,400 | 1 |

As a negative control, all 240 complete voltage sequences in each directory are distinct. Deduplicating entire rows by current value would destroy legitimate variation and also merge separate times when the current returns to an earlier level.

## A misleading precision gain

Take the usual sample standard deviation divided by the square root of the count as a deliberately naive precision calculation. Copying every observation 30 times leaves the mean unchanged. The squared deviations sum grows thirtyfold and the sample variance denominator becomes 30n − 1. The apparent precision improves by the square root of (30n − 1)/(n − 1), or 5.477 times for n = 74,301.

No extra time history was observed. Even the reduced count includes serial dependence and potentially overlapping periods. Use directory and sample index as the current key. Hold out entire time blocks to test unseen loads. Reserving groups can still test transfer between positions under a shared input, a different question.

---

### Data and reconstruction

Original analysis of Slam Idea’s [energy storage monitoring dataset](https://doi.org/10.5281/zenodo.18471156) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). In BatteryData.zip take the three directories in lexical order as A, B and C. Within each, concatenate each of the 30 groups by increasing sample range in the filenames, verifying contiguous indices starting at zero. Map local columns 1–8 to the eight global positions named in each file. Keep the published scales and row indices. Headers specify neither units nor a clock interval.
