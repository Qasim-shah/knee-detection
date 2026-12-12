# One rest receives over 31% of the weight in a 51-point voltage summary

Three full-cell titration records each have a low-current stretch lasting more than five days. Assigning endpoint voltages a weight proportional to the duration of their rest lowers the resulting mean by 141 to 150 mV relative to an equally weighted summary.

## Fix the set of endpoints

Use low-current runs 3 through 53 inclusive. This starts at the temperature sweep following the initial charge sequence and ends at the last large temperature sweep. For each run take the final voltage and sum the assigned time intervals. The longest run is number 27 in all three files, the 25th in this selection.

Calculate one mean giving each endpoint equal weight. For the other multiply each final voltage by its duration, sum and divide by the total duration. Equivalently, normalize the durations to sum to one and take their dot product with the voltage list.

| Cell | Longest rest in hours | Its weight | Equal mean V | Duration mean V |
|---|---:|---:|---:|---:|
| 4 | 122.59 | 31.15% | 3.78669 | 3.63695 |
| 6 | 123.09 | 31.30% | 3.79178 | 3.65109 |
| 15 | 122.59 | 31.16% | 3.78905 | 3.64325 |

## Check leverage directly

Remove that one endpoint and renormalize the other duration weights. The three means rise to 3.77169, 3.77409 and 3.77167 V respectively. Adding the excluded endpoint back with its original weight reproduces each full result.

As a measure of concentration, take the reciprocal of the sum of squared normalized weights. It ranges from 7.84 to 7.92, compared with 51 for equal weighting. This describes the distribution of weights without assuming independent observations.

Choose the calculation to match the question. Equal weighting describes the selected endpoints. Duration weighting assigns the last reading to the preceding rest. It does not recover the actual mean voltage during those hours. A time average of the measured signal would require integrating the individual readings.

---

### Data and reproduction

Original secondary analysis of Robinson Medina, Alessio Alberto Lodge, Feye Hoekstra, Steven Wilkins, Damian Cupid, Akzhan Bekzhanov, Dominik Dvorak, Hansjörg Kapeller, Joze Moskon, Igor Mele and Tomaž Katrašnik, [Characterization, ageing and post-mortem dataset of commercial 58Ah prismatic NMC cells](https://doi.org/10.5281/zenodo.25019208), v2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use 3_Characterization.7z and its README_characterization.md. The [record overview](https://zenodo.org/records/25019208) describes three pristine cells, 4, 6 and 15. These calculations describe the released tables and do not generalize to other cells. For the five-column CSV files take the first data row as the time origin. Each subsequent time entry is an increment in seconds. Positive current denotes charge. Group consecutive readings by current above +0.1 A, below −0.1 A or inside that band. Assign each elapsed interval to the reading at its right endpoint, with zero duration for the first row. Use the 2-GITT files and number the 54 low-current runs starting at one, including the initial low-current run.
