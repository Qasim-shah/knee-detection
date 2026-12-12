# A correct net energy total conceals most of the return flow

In segment 57 of cell 4, integrating the positive power readings gives 2.413 Wh into the cell. Retaining only blocks with positive net energy yields 0.488 Wh. Both calculations agree on the net discharge to within 0.00001 Wh.

## Move the sign decision across the sum

Compute signed energy at each reading as voltage times current times elapsed seconds divided by 3,600. Add positive amounts to the incoming total. Add the magnitude of negative amounts to the outgoing total. Separately sum the signed values within each block before applying the same sign rule.

For each long segment compare the two totals in each direction. Retain segments where both original totals exceed 1 Wh to avoid interpreting tiny sign changes as substantial flows. The same four segment numbers qualify in each cell.

| Segment of cell 4 | Incoming Wh | Outgoing Wh | Incoming from signed blocks | Outgoing from signed blocks |
|---|---:|---:|---:|---:|
| 53 | 169.011 | 47.832 | 167.881 | 46.703 |
| 57 | 2.413 | 87.642 | 0.488 | 85.717 |
| 60 | 1.012 | 78.630 | 0.384 | 78.002 |
| 63 | 446.767 | 544.695 | 446.743 | 544.670 |

## Why does the net still agree?

If a block has both incoming and outgoing energy, taking its net cancels the smaller amount in both directions. The incoming shortfall must equal the outgoing shortfall. This holds to within 0.00001 Wh on all 57 long segments before the size screen.

Across cells, segment 57 loses 74.55% to 79.79% of the smaller flow. Segment 63 has much larger transfers in both directions but loses less than 0.006% of the smaller total. The placement of reversals inside the blocks matters more than gross magnitude alone.

Retain separate directional integrals before summarizing the signal. The calculation describes terminal electrical energy. It cannot establish the origin of incoming power, chemical energy stored or round-trip efficiency.

---

### Data and reproduction

Original secondary analysis of Robinson Medina, Alessio Alberto Lodge, Feye Hoekstra, Steven Wilkins, Damian Cupid, Akzhan Bekzhanov, Dominik Dvorak, Hansjörg Kapeller, Joze Moskon, Igor Mele and Tomaž Katrašnik, [Characterization, ageing and post-mortem dataset of commercial 58Ah prismatic NMC cells](https://doi.org/10.5281/zenodo.25019208), v2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use 3_Characterization.7z and its README_characterization.md. The [record overview](https://zenodo.org/records/25019208) describes three pristine cells, 4, 6 and 15. These calculations describe the released tables and do not generalize to other cells. For the five-column CSV files take the first data row as the time origin. Each subsequent time entry is an increment in seconds. Positive current denotes charge. Use 4-DynamicCycles. Mark readings with current magnitude above 0.1 A. Begin a new segment when at least 300 consecutive unmarked rows separate marked readings. Include both marked endpoints and all rows between. Number all 64 segments per cell from one in file order. The 19 segments longer than 30,000 rows have the same indices in each file. Assign each recorded time increment to its ending sample. For block summaries start the clock at zero just before the first assigned interval. Close each block at the first sample reaching the next multiple of 60 seconds, allowing 0.0000001 seconds for rounding. Keep any partial final block.
