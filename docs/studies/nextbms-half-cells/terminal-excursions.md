# Two pulses contribute 76% of the cathode’s total endpoint difference

In the NMC532 titration, the average absolute difference between a pulse’s last voltage and the following rest’s last voltage is about 126 mV. Two terminal excursions account for most of the sum. They can be located independently using the voltage ranges in the archive documentation.

## Screen whole pulses

Compare every pulse reading with the titration ranges in the half-cell readme, 0.01–1.5 V for graphite and 2.8–4.4 V for NMC532. Keep endpoints equal to either bound. Mark any pulse with an observation outside the interval. Out of 80 graphite and 39 cathode pulses, three are marked.

| Electrode and pulse | Outside / recorded | Final pulse V | Final rest V | Absolute change in mV |
|---|---:|---:|---:|---:|
| Graphite 40 | 11 / 76 | 1.773107 | 1.055579 | 717.528 |
| NMC532 38 | 55 / 150 | 1.736917 | 3.623425 | 1886.508 |
| NMC532 39 | 124 / 151 | 1.692131 | 3.551034 | 1858.903 |

In each case the outlying readings form an uninterrupted tail of the pulse. Every final rest value lies inside the corresponding interval. An audit restricted to the relaxation endpoints would miss all three runs.

## Test the influence without altering the data

Weight every pulse equally. With all observations, the NMC532 mean is 125.95 mV and the median is 31.40 mV. In a separate calculation omitting the two marked pulses they become 31.53 and 31.25 mV. The marked pair contributes 76.25% of the original sum. For graphite the corresponding means are 26.60 and 17.85 mV, with one pulse contributing 33.72%.

Screening for an absolute change above 100 mV finds the same three pulses in these files. This second rule is a descriptive check. The recorded intervals alone cannot distinguish an acquisition issue from a real excursion or a difference in procedure. Preserve both summaries and the underlying rows for interpretation.

---

### Data and reproduction

Original secondary analysis of Robinson Medina, Alessio Alberto Lodge, Feye Hoekstra, Steven Wilkins, Damian Cupid, Akzhan Bekzhanov, Dominik Dvorak, Hansjörg Kapeller, Joze Moskon, Igor Mele and Tomaž Katrašnik, [Characterization, ageing and post-mortem dataset of commercial 58Ah prismatic NMC cells](https://doi.org/10.5281/zenodo.25019208), v2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [record](https://zenodo.org/records/25019208) and README_half_cell_OCP.md in 2_HalfCell.7z. The graphite and NMC532 half cells use electrodes from a single pristine cell. Preserve the original order of rows with numeric Data Point in each GITT table. After the two initial conditioning sweeps, group consecutive rows by Cycle Index and Step Index. Select multirow steps ending at nonzero current followed by a zero-current step lasting at least 17,999 seconds. Number these pulses from one per electrode.
