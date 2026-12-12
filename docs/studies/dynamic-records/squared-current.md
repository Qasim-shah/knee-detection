# Minute averages lose half the squared-current exposure in 21 traces

Replacing current by its time-weighted mean in each minute preserves the integral of current. It can still substantially reduce the integral of squared current. In the 57 long dynamic segments examined here, the median reduction is 28.42%. Twenty-one lose more than half.

## Keep three totals per block

For each block accumulate duration T in seconds, charge Q in ampere-seconds and the sum J of squared current times its interval in A²s. A constant current with the same charge must equal Q divided by T. Its squared-current integral is therefore Q² divided by T.

Compare the sum of these reconstructed integrals with the original sum of J. As a check, add the individual differences J minus Q² divided by T. This equals the total reduction before normalization and represents within-block variation removed by averaging.

| Segment | Cell 4 reduction | Cell 6 | Cell 15 |
|---|---:|---:|---:|
| 4 | 50.57% | 50.66% | 50.79% |
| 23 | 50.58% | 50.63% | 50.76% |
| 28 | 28.21% | 28.24% | 28.32% |
| 47 | 7.59% | 7.60% | 7.63% |
| 53 | 2.10% | 2.10% | 2.10% |
| 63 | 0.01% | 0.01% | 0.01% |

## Check the limit of the approximation

The largest reduction, 50.98%, occurs in segment 14 of cell 4. The root mean square current falls from 20.22 to 14.16 A. Segment 63 is a counterexample to a blanket correction. The same averaging procedure barely changes its integral.

Store J alongside Q and T when compressing recorded current. With a fixed resistance, the fractional reduction would carry through to a calculation of resistive energy. These observations do not measure heat generation or establish that resistance stays constant throughout a dynamic cycle.

---

### Data and reproduction

Original secondary analysis of Robinson Medina, Alessio Alberto Lodge, Feye Hoekstra, Steven Wilkins, Damian Cupid, Akzhan Bekzhanov, Dominik Dvorak, Hansjörg Kapeller, Joze Moskon, Igor Mele and Tomaž Katrašnik, [Characterization, ageing and post-mortem dataset of commercial 58Ah prismatic NMC cells](https://doi.org/10.5281/zenodo.25019208), v2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use 3_Characterization.7z and its README_characterization.md. The [record overview](https://zenodo.org/records/25019208) describes three pristine cells, 4, 6 and 15. These calculations describe the released tables and do not generalize to other cells. For the five-column CSV files take the first data row as the time origin. Each subsequent time entry is an increment in seconds. Positive current denotes charge. Use 4-DynamicCycles. Mark readings with current magnitude above 0.1 A. Begin a new segment when at least 300 consecutive unmarked rows separate marked readings. Include both marked endpoints and all rows between. Number all 64 segments per cell from one in file order. The 19 segments longer than 30,000 rows have the same indices in each file. Assign each recorded time increment to its ending sample. For block summaries start the clock at zero just before the first assigned interval. Close each block at the first sample reaching the next multiple of 60 seconds, allowing 0.0000001 seconds for rounding. Keep any partial final block.
