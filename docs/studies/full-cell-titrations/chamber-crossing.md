# The chamber reaches 40 °C about 52 minutes before the cell channel

During 30 recorded temperature sweeps the median cell reading is still 23.5 °C below 40 °C when the sampled chamber channel first reaches that threshold on warming. Matching two measurements by the chamber temperature alone can therefore join very different parts of a transient.

## Follow the same crossing in two channels

For cooling, start at the beginning of the selected low-current interval. Find the first retained sample at or below the specified temperature separately for the chamber and the cell. For warming start the search after the first time the cell reaches −10 °C on cooling. Find the first sample at or above the target for each channel.

Subtract the chamber crossing time from the cell crossing time, using minutes. At the chamber crossing also record the cell reading minus the target. The table summarizes all thirty sweeps.

| Direction and target | Median lag in minutes | Observed lag range | Median cell minus target in °C |
|---|---:|---:|---:|
| Cooling to 5 °C | 33.97 | 29.97–36.97 | +17.25 |
| Cooling to −10 °C | 22.97 | 19.47–23.48 | +8.20 |
| Warming to 10 °C | 22.50 | 20.50–24.00 | −17.50 |
| Warming to 25 °C | 25.22 | 22.97–26.98 | −21.30 |
| Warming to 40 °C | 51.72 | 43.47–54.97 | −23.50 |

## Check the effect of sample spacing

Bracket each crossing by its preceding and qualifying sample. For the smallest possible lag subtract the qualifying chamber time from the preceding cell time. Reverse those boundary choices for the largest. At 40 °C the combined envelope across runs spans 42.97–55.47 minutes. Even the most favourable bracket leaves a substantial delay.

These bounds refer to the local transition between the selected observations and assume no hidden earlier crossing. They characterize the recorded channels during these ramps. They cannot isolate probe response from thermal dynamics or establish the temperature inside a cell.

---

### Data and reproduction

Original secondary analysis of Robinson Medina, Alessio Alberto Lodge, Feye Hoekstra, Steven Wilkins, Damian Cupid, Akzhan Bekzhanov, Dominik Dvorak, Hansjörg Kapeller, Joze Moskon, Igor Mele and Tomaž Katrašnik, [Characterization, ageing and post-mortem dataset of commercial 58Ah prismatic NMC cells](https://doi.org/10.5281/zenodo.25019208), v2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use 3_Characterization.7z and its README_characterization.md. The [record overview](https://zenodo.org/records/25019208) describes three pristine cells, 4, 6 and 15. These calculations describe the released tables and do not generalize to other cells. For the five-column CSV files take the first data row as the time origin. Each subsequent time entry is an increment in seconds. Positive current denotes charge. Group consecutive readings by current above +0.1 A, below −0.1 A or inside that band. Assign each elapsed interval to the reading at its right endpoint, with zero duration for the first row. Use the 2-GITT files and number the 54 low-current runs starting at one, including the initial low-current run. Keep the ten runs per cell whose chamber range exceeds 50 °C. Retain the first and last observations and every thirtieth row counting from one within each run. Use actual cumulative times at these retained rows.
