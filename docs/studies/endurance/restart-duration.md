# The fourteen longest charges occur exactly fifty cycles apart

A screen for long charge times selects the first cycle in every 50-cycle block of this 700-cycle record. The effect is visible without using a capacity label. Discharge duration in those same pairs shows a very different pattern.

## Identify restarts from the clock

For each selected charge after the first, subtract the timestamp of the previous selected discharge endpoint from its start. The median separation is 910 seconds. Thirteen separations exceed one hour. They range from 214,960 to 256,168 seconds and precede cycles 51, 101 and so on through 651. The separation can contain other tests.

Compute duration within each selected run as the final timestamp minus the first. This also equals ten times the number of sample intervals in seconds. Sorting all charge durations gives the thirteen restarts plus cycle 1 at the top, without a tie across the cutoff.

## Compare with immediate neighbours

For each of the thirteen restarts subtract the median of the following five cycles. Compare like phases. Temperature refers to the first midT reading in each run.

| Restart minus local median | Minimum | Median | Maximum |
|---|---:|---:|---:|
| Charge duration in s | 220 | 240 | 260 |
| Discharge duration in s | −10 | 0 | 0 |
| Charge starting temperature in °C | −7.97 | −6.10 | −5.70 |
| Discharge starting temperature in °C | −0.77 | −0.65 | −0.44 |

Changing the baseline to all 49 subsequent cycles in each block leaves the median charge excess at 240 seconds and the discharge difference at zero. The cool start is most pronounced on the charge side.

Mark the first charge after a long separation before fitting a model of charge duration against age. The discharge comparison limits how far to generalize the effect. The observation does not separate the contributions of temperature, prior diagnostic procedures and starting charge state. All thirteen comparisons come from one cell.

---

### Source and scope

Robert Gray and Christopher Vagg, University of Bath, [280 Ah prismatic LFP cell, characterisation and aging data](https://doi.org/10.5281/zenodo.20813753), Zenodo v2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This secondary analysis uses the TEMPEST LIC cell record. The calculations and tables here are new. The source contains a single cell, so repeat observations cannot establish between-cell variability. Use LIC_aging_data.csv in aging.zip. Group consecutive samples by current above +10 A, below −10 A or between those thresholds. Select active runs spanning over 1,800 seconds with peak absolute current above 250 A. They alternate positive then negative 700 times. Number these pairs from one in file order.
