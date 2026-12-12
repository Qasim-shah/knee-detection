# What capacity anchors the ten pulse locations?

In the 35 °C characterization file, the tenth discharge pulse begins after about **288.54 Ah** of net withdrawal. That exceeds the 280 Ah nameplate, even though the lookup table places the last pair at 5% charge. The apparent contradiction disappears when the denominator comes from the measured test at the same temperature.

## Recover the locations independently

Use each of the five HPPC files in capacity_hppc_entropy.zip. Find the first pulse with current magnitude above 100 A. Looking backward, use the final sample above +10 A before that pulse as the full reference. In all five files the reference voltage exceeds 3.6 V.

Starting immediately after that reference, accumulate current times the elapsed seconds since the preceding sample, divided by 3,600. Ignore current magnitudes at or below 10 A. Use the current at the right endpoint and preserve both signs. Immediately **before** each negative pulse above 100 A in magnitude, record minus the signed sum. Retain the positive pulses between checkpoints in the running total.

## Competing denominators

For pulse numbers one through ten, compare the withdrawn fraction against 5%, 15%, …, 95%. Use either the measured capacity from LIC_capacity_analysis.csv at the same temperature or the nominal 280 Ah. The last columns give the largest absolute mismatch in percentage points across ten pulses.

| °C | First withdrawal, Ah | Last withdrawal, Ah | Measured basis | Nominal basis |
|---|---:|---:|---:|---:|
| 15 | 14.949 | 284.031 | 0.0148 | 6.440 |
| 20 | 15.050 | 285.952 | 0.0049 | 7.126 |
| 25 | 15.120 | 287.212 | 0.0062 | 7.576 |
| 30 | 15.175 | 288.246 | 0.0133 | 7.945 |
| 35 | 15.190 | 288.542 | 0.0012 | 8.051 |

Across each whole file the combined signed contribution of the high-current pulses is under 0.02 mAh in magnitude. Their opposing contributions almost cancel. Summing magnitudes instead would accumulate movement that does not correspond to net withdrawal.

The measured basis provides a close numerical alignment across all five files. This is a reconstruction of the grid labels under a chosen integration convention. It does not establish an absolute state of charge or a capacity that applies to another cell.

---

### Source and scope

Robert Gray and Christopher Vagg, University of Bath, [280 Ah prismatic LFP cell, characterisation and aging data](https://doi.org/10.5281/zenodo.20813753), Zenodo v2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This secondary analysis uses the TEMPEST LIC cell record. The calculations and tables here are new. The source contains a single cell, so repeat observations cannot establish between-cell variability.
