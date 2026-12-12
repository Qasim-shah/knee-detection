# The two 25 °C discharges belong to different load families

At 25 °C each of three characterization files contains two long discharges with similar current peaks. The first hour of their minute-scale currents differs by about 15.3 A root mean square. By comparison, every other selected discharge is within 0.010 A of one of the two references in its own cell.

## Identify the reference profiles

Among the long segments numbered below 40 retain those whose signed integral of current is negative. This yields eight discharges per cell. Round the initial chamber temperature to the nearest degree. Segments 23 and 28 both begin at 25 °C.

Calculate each block’s current as the signed charge in ampere-seconds divided by its duration. Use the first sixty blocks. For every discharge outside the reference pair, subtract the corresponding sixty values of each reference in turn. Take the square root of the mean squared difference and assign the smaller distance.

| Nearest reference | Matching segments | Starting temperatures in order |
|---|---|---|
| 23 | 4, 13, 23, 38 | −5, 5, 25, 45 °C |
| 28 | 7, 18, 28, 33 | 0, 15, 25, 35 °C |

All three cells yield the same assignments. The eighteen comparisons outside the two reference positions have closer distances from 0.0011 to 0.0092 A. Distances to the other profile range from 15.298 to 15.306 A.

## Test a longer prefix

Repeat using 180 blocks per discharge. All assignments survive. The largest distance to the closer reference is 0.0086 A while the smallest distance to the alternative exceeds 15.17 A. The calculations compare equal-length prefixes without stretching a profile to its final duration.

Match the profile as well as the temperature before comparing voltage or delivered energy. Only 25 °C occurs in both groups here. Outside that condition, combining all eight traces into one temperature curve would also change the load pattern. Agreement of the initial blocks cannot certify identical termination conditions.

---

### Data and reproduction

Original secondary analysis of Robinson Medina, Alessio Alberto Lodge, Feye Hoekstra, Steven Wilkins, Damian Cupid, Akzhan Bekzhanov, Dominik Dvorak, Hansjörg Kapeller, Joze Moskon, Igor Mele and Tomaž Katrašnik, [Characterization, ageing and post-mortem dataset of commercial 58Ah prismatic NMC cells](https://doi.org/10.5281/zenodo.25019208), v2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use 3_Characterization.7z and its README_characterization.md. The [record overview](https://zenodo.org/records/25019208) describes three pristine cells, 4, 6 and 15. These calculations describe the released tables and do not generalize to other cells. For the five-column CSV files take the first data row as the time origin. Each subsequent time entry is an increment in seconds. Positive current denotes charge. Use 4-DynamicCycles. Mark readings with current magnitude above 0.1 A. Begin a new segment when at least 300 consecutive unmarked rows separate marked readings. Include both marked endpoints and all rows between. Number all 64 segments per cell from one in file order. The 19 segments longer than 30,000 rows have the same indices in each file. Assign each recorded time increment to its ending sample. For block summaries start the clock at zero just before the first assigned interval. Close each block at the first sample reaching the next multiple of 60 seconds, allowing 0.0000001 seconds for rounding. Keep any partial final block.
