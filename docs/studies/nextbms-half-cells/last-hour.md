# Seven consecutive cathode rests move more than a millivolt in their final hour

Four hours into a five-hour NMC532 rest, 21 of 28 recorded voltages are within 1 mV of the final sample. The other seven form one continuous group, spanning the change of current direction. Treating those misses as scattered measurement errors would lose that structure.

## Use each rest as its own reference

For each titration pulse, round the final Step Time of its rest to the nearest hour. Use the last voltage in that rest as a reference. Select the readings nearest one hour, four hours and one hour before the rounded end, using elapsed Step Time in seconds. Every match occurs within 61 seconds of its target.

Count a match when the absolute difference from the reference is at most 0.001 V. Include all 119 rests. The columns below count successful matches, except the final column, which gives median absolute error at one hour.

| Electrode and rest | Total | Hour 1 | Hour 4 | One hour before end | Median at hour 1 in mV |
|---|---:|---:|---:|---:|---:|
| Graphite 10 h | 39 | 17 | 37 | 39 | 1.031 |
| Graphite 20 h | 41 | 17 | 30 | 40 | 1.472 |
| NMC532 5 h | 28 | 5 | 21 | 21 | 1.869 |
| NMC532 20 h | 11 | 1 | 4 | 10 | 2.533 |

## Inspect the failures

The seven short cathode rests that miss at hour four follow pulses 15 through 21 inclusive. Pulse 19 has the largest discrepancy in this group at 2.334 mV. Outside the five-hour group there are two further misses in the last hour, graphite pulse 40 and cathode pulse 39.

Replace the reference with the mean of readings strictly within the final 600 seconds including the last sample. The one-hour match count changes from 40 to 41 across the archive. This small difference gives little support for treating the one-hour voltage as a general substitute at this tolerance.

The tolerance is illustrative. The last recorded sample does not establish equilibrium. Rest duration varies with the portion of the experiment, so these group differences cannot identify a causal effect of waiting longer.

---

### Data and reproduction

Original secondary analysis of Robinson Medina, Alessio Alberto Lodge, Feye Hoekstra, Steven Wilkins, Damian Cupid, Akzhan Bekzhanov, Dominik Dvorak, Hansjörg Kapeller, Joze Moskon, Igor Mele and Tomaž Katrašnik, [Characterization, ageing and post-mortem dataset of commercial 58Ah prismatic NMC cells](https://doi.org/10.5281/zenodo.25019208), v2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [record](https://zenodo.org/records/25019208) and README_half_cell_OCP.md in 2_HalfCell.7z. The graphite and NMC532 half cells use electrodes from a single pristine cell. Preserve the original order of rows with numeric Data Point in each GITT table. After the two initial conditioning sweeps, group consecutive rows by Cycle Index and Step Index. Select multirow steps ending at nonzero current followed by a zero-current step lasting at least 17,999 seconds. Number these pulses from one per electrode.
