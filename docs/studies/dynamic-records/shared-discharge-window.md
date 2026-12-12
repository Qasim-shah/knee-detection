# The largest energy difference emerges after the shortest record ends

Among eight matched dynamic discharges, segment 13 has the largest spread in net energy across three cells. The gap is 6.647 Wh over the complete observations. Across the first 281 minutes it is only 0.887 Wh. The cell with the highest complete total has the lowest early total.

## Separate the common window from the tail

Take the long segments below number 40 with negative net charge. Within each segment number, find the shortest duration among the three files. Round that duration down to whole minutes. Sum the signed electrical energy of those first minute blocks in each file, multiplying voltage by current and elapsed seconds and dividing by −3,600 to report positive net output in Wh.

Separately sum the remaining blocks. The two pieces recover the sample-level full energy within 0.00001 Wh for every trace. The common block boundary is within one second of the selected elapsed minute.

| Segment 13 | First 281 minutes | Later observations | Full net output |
|---|---:|---:|---:|
| Cell 4 | 198.771 Wh | 0.409 Wh | 199.180 Wh |
| Cell 6 | 199.087 Wh | 6.642 Wh | 205.729 Wh |
| Cell 15 | 198.200 Wh | 7.627 Wh | 205.827 Wh |

These records start with a chamber reading of 5 °C. Cell 15 trails cell 4 by about 0.571 Wh in the shared window. It then contributes 7.218 Wh more than cell 4 in the remaining observations.

## Does matching always shrink the spread?

No. In segment 7 the range grows from 0.638 Wh to 0.752 Wh using 235 minutes. In segment 23 the complete and 335-minute ranges both round to 1.007 Wh. The comparison depends on which portion of the trajectory is shared.

Report both quantities when the stopping point matters. A common prefix describes delivered energy before any record ends. The full total includes access to later parts of the load. The decomposition cannot establish whether a shorter recording reflects a voltage limit, the test schedule or another cause.

---

### Data and reproduction

Original secondary analysis of Robinson Medina, Alessio Alberto Lodge, Feye Hoekstra, Steven Wilkins, Damian Cupid, Akzhan Bekzhanov, Dominik Dvorak, Hansjörg Kapeller, Joze Moskon, Igor Mele and Tomaž Katrašnik, [Characterization, ageing and post-mortem dataset of commercial 58Ah prismatic NMC cells](https://doi.org/10.5281/zenodo.25019208), v2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use 3_Characterization.7z and its README_characterization.md. The [record overview](https://zenodo.org/records/25019208) describes three pristine cells, 4, 6 and 15. These calculations describe the released tables and do not generalize to other cells. For the five-column CSV files take the first data row as the time origin. Each subsequent time entry is an increment in seconds. Positive current denotes charge. Use 4-DynamicCycles. Mark readings with current magnitude above 0.1 A. Begin a new segment when at least 300 consecutive unmarked rows separate marked readings. Include both marked endpoints and all rows between. Number all 64 segments per cell from one in file order. The 19 segments longer than 30,000 rows have the same indices in each file. Assign each recorded time increment to its ending sample. For block summaries start the clock at zero just before the first assigned interval. Close each block at the first sample reaching the next multiple of 60 seconds, allowing 0.0000001 seconds for rounding. Keep any partial final block.
