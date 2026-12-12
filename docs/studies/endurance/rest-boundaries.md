# A current threshold misses a 509 mV step during a rest

Fifteen minutes after every selected discharge in this 700-cycle record there is a low-current voltage measurement. Using the last low-current sample instead gives the same result on 686 cycles. The largest difference on the remaining fourteen reaches 539.5 mV.

## Inspect the time step inside each rest

Take the uninterrupted low-current run immediately following each selected discharge. Every observed current magnitude there is below 0.01 A. Within each run examine the absolute voltage change between consecutive records and keep the elapsed time and both readings.

Among 10,760 adjacent pairs, two voltage changes exceed a descriptive 100 mV screen. Both occur from sample 75 to 76 where a one-minute cadence changes to one second. The next largest change across all other pairs is 58.89 mV.

| Cycle | Earlier V | Next V | Change in mV | Seconds |
|---|---:|---:|---:|---:|
| 250 | 2.820411 | 3.329082 | 508.67 | 1 |
| 500 | 2.821211 | 3.006876 | 185.66 | 1 |

At cycle 250 the reported current stays at about −4.8 mA across the step. A polarity or amplitude change detector would have no reason to split the record there.

## Compare endpoints on a fixed clock

For each run verify that the fifteenth sample occurs 900 seconds after the last selected discharge sample. Subtract this voltage from the final low-current voltage. All 686 runs of length 15 give zero. The twelve runs of length 75 give a median difference of 31.09 mV. The two runs of length 135 give differences of 539.49 and 216.93 mV.

Retain the fixed-time value for comparisons at fifteen minutes and keep a separate flag for later discontinuities. The screen isolates abrupt changes at the archive’s sampling boundaries. It cannot determine whether a procedure changed, the recorder joined separate intervals or the physical state changed between readings.

---

### Source and scope

Robert Gray and Christopher Vagg, University of Bath, [280 Ah prismatic LFP cell, characterisation and aging data](https://doi.org/10.5281/zenodo.20813753), Zenodo v2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This secondary analysis uses the TEMPEST LIC cell record. The calculations and tables here are new. The source contains a single cell, so repeat observations cannot establish between-cell variability. Use LIC_aging_data.csv in aging.zip. Group consecutive samples by current above +10 A, below −10 A or between those thresholds. Select active runs spanning over 1,800 seconds with peak absolute current above 250 A. They alternate positive then negative 700 times. Number these pairs from one in file order.
