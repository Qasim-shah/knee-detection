# When temperature returns, voltage can still be nine millivolts away

For each of thirty temperature excursions the initial and final five-minute windows have mean cell temperatures within 0.25 °C of each other. In 23 of them the corresponding voltage difference exceeds 1 mV in magnitude. The direction of the difference depends on where the temperature sweep falls in the titration.

## Compare two windows within a rest

Identify the first retained observation with a chamber reading below 23 °C. Use the immediately preceding retained observation as the end of the initial window. Use the final observation of the same low-current run as the end of the return window. Each window includes its last observation and every retained sample strictly less than 300 seconds earlier.

Compute simple sample means for voltage, chamber temperature and cell temperature. Subtract the initial mean from the return mean. Across all comparisons the largest absolute change is 0.20 °C for the chamber and 0.2464 °C for the cell channel.

| Low-current run number | Median return difference in mV across the three cells |
|---|---:|
| 3 | −8.649 |
| 9 | +0.391 |
| 15 | +1.058 |
| 21 | +2.300 |
| 27 | +1.200 |
| 29 | −1.330 |
| 35 | −0.909 |
| 41 | −1.882 |
| 47 | −2.900 |
| 53 | −6.199 |

## Look beyond the largest difference

Within each numbered run the three cells agree on the sign. Run 9 has a small positive difference in every cell, while the largest individual negative change occurs in run 3 at −8.973 mV. Using just the two window-ending samples leaves the signs unchanged for every comparison and changes the differences by at most 0.151 mV.

For a temperature fit, retain a return observation as a check on baseline stability. These differences can include time-dependent relaxation and imperfect temperature matching as well as the history of the excursion. The calculation cannot distinguish the individual causes or identify a reversible voltage coefficient.

---

### Data and reproduction

Original secondary analysis of Robinson Medina, Alessio Alberto Lodge, Feye Hoekstra, Steven Wilkins, Damian Cupid, Akzhan Bekzhanov, Dominik Dvorak, Hansjörg Kapeller, Joze Moskon, Igor Mele and Tomaž Katrašnik, [Characterization, ageing and post-mortem dataset of commercial 58Ah prismatic NMC cells](https://doi.org/10.5281/zenodo.25019208), v2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use 3_Characterization.7z and its README_characterization.md. The [record overview](https://zenodo.org/records/25019208) describes three pristine cells, 4, 6 and 15. These calculations describe the released tables and do not generalize to other cells. For the five-column CSV files take the first data row as the time origin. Each subsequent time entry is an increment in seconds. Positive current denotes charge. Group consecutive readings by current above +0.1 A, below −0.1 A or inside that band. Assign each elapsed interval to the reading at its right endpoint, with zero duration for the first row. Use the 2-GITT files and number the 54 low-current runs starting at one, including the initial low-current run. Keep the ten runs per cell whose chamber range exceeds 50 °C. Retain the first and last observations and every thirtieth row counting from one within each run. Use actual cumulative times at these retained rows.
