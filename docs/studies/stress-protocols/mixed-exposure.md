# A mixed protocol has two incompatible exposure scales

In the B9 file the last measurement is labelled 29,760 equivalent cycles. Applying the source record’s window definition to the listed sequence gives **6,240 EC**. The ratio is the same at every nonzero checkpoint. Using one column across all nine files would give B9 an apparent duration advantage that the written schedule does not explain.

## Check the rule on simpler cases

The source assigns 2, 3 and 4 EC to 40, 60 and 80 percentage point windows. Multiply the first column by the appropriate factor for each of B1 through B8. All 137 nonzero checkpoints match the second column exactly.

The B9 schedule lists eight cycles at 80% depth followed by ten at 40%. Treat one count in column one as one such cycle. A complete block contributes 8 × 4 + 10 × 2 = 52 EC. Every listed count is divisible by 18. Summing individual contributions over the schedule gives the same totals as counting complete blocks.

| B9 count | Published column | Schedule reconstruction |
|---:|---:|---:|
| 90 | 1,240 | 260 |
| 1,440 | 19,840 | 4,160 |
| 1,980 | 27,280 | 5,720 |
| 2,070 | 28,520 | 5,980 |
| 2,160 | 29,760 | 6,240 |

Even a full 100 percentage point window on every individual cycle gives only 10,800 EC at count 2,160. The discrepancy survives that upper-bound check under the same interpretation of the first column.

## Preserve the ambiguity

The last observed change from above 80% to below it spans 27,280–28,520 on the supplied axis and 5,720–5,980 on the reconstructed one. Report the raw bracket of 1,980–2,070 alongside either result. Four earlier capacity strings contain multiple decimal points and were left missing. The axis calculation needs neither those values nor a guess about the two skipped check intervals.

An undocumented block count or different exposure definition could change this reconciliation. Keep both columns and withhold a pooled lifetime ranking until the counting convention is clarified.

---

### Data and interpretation

Original calculations from Natascia Andrenacci and Vincenzo Sglavo, [capacity measurements under different stress conditions](https://doi.org/10.5281/zenodo.20730558), Zenodo, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The archive describes 20 Ah NMC–graphite cells and 0.5 C capacity checks. An equivalent cycle (EC) in this record represents a 20 percentage point charge window. Capacity ratios are relative to the initial measurement. Each protocol has one file, so these comparisons cannot separate protocol effects from individual cell differences.
