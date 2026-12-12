# Eight evenly spaced voltage positions retain about 55% of the full spread

When a large station file is reduced for a preview, how much simultaneous variation survives? Sampling positions across the full index range improves average coverage over taking the first group. The method that wins on average can also produce the largest single understatement.

## Fix the selection before examining the rows

At every sample compute the largest minus the smallest voltage across all 240 positions. Repeat for three subsets of eight. Use positions 1 through 8, positions 1 + 30k, or positions 1 + round(239k/7), where k runs from zero through seven. Only the last design includes both endpoints of the index range.

Divide the sum of subset spreads by the sum of full spreads within each directory. This gives more influence to rows with large spreads than averaging row-level fractions.

| Directory | Full mean spread | First group | Stride 30 | Both endpoints |
|---|---:|---:|---:|---:|
| A | 0.01147 | 33.63% | 53.86% | 55.21% |
| B | 0.01169 | 35.49% | 50.77% | 54.55% |
| C | 0.01526 | 16.27% | 50.65% | 55.26% |

A subset range can never exceed the full range. The calculation checks this on every row. The first group never equals the full spread within 10⁻¹⁰ in any directory.

## A different loss function gives a different answer

In B, the worst single shortfall is 0.0420 for the first group, 0.1810 at stride 30 and 0.1990 for the endpoint design. Despite leading on average, that last design can miss almost the entire largest spread in the file, 0.2080.

For an overview, label the displayed range as a subset statistic and compute any full-panel extremes before reducing the file. Index spacing need not correspond to physical spacing. These comparisons assess a data preview and cannot establish which locations matter in another installation.

---

### Data and reconstruction

Original analysis of Slam Idea’s [energy storage monitoring dataset](https://doi.org/10.5281/zenodo.18471156) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). In BatteryData.zip take the three directories in lexical order as A, B and C. Within each, concatenate each of the 30 groups by increasing sample range in the filenames, verifying contiguous indices starting at zero. Map local columns 1–8 to the eight global positions named in each file. Keep the published scales and row indices. Headers specify neither units nor a clock interval.
