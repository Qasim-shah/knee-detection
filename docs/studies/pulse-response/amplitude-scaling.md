# Smaller pulses overpredict the largest voltage excursion

A proportional model calibrated to the two smaller pulses in each Bath ageing check overpredicts the largest excursion in **all 30 direction-specific comparisons**. The median excess is 5.52 mV on discharge and 2.97 mV on charge. The size of that mismatch changes considerably between the first and last checks.

## Recover the measurement sequences

In LIC_aging_data.csv from aging.zip, classify samples by current above +10 A, below −10 A or inside that band. Keep active runs of 1,000 readings spanning 9.99 seconds from first to last. Confirm each run follows an in-band interval. The 90 selected runs form 15 groups of six. Within each direction the absolute mean currents are within 1 A of 56, 140 and 280 A, in that order.

Use the final active voltage minus the last recorded voltage before each pulse. Convert the resulting change to an absolute magnitude in mV. Use the measured mean current magnitude for each run. Keep the largest pulse in each direction out of calibration.

## Test three proportional estimates

For one smaller observation, multiply its excursion by the ratio of large to small current. For two observations, fit a line through zero. Its slope is the sum of current times excursion divided by the sum of squared currents. Multiply that slope by the largest current. Subtract the observed large excursion in each case.

| Calibration pulses | Median excess, discharge mV | Median excess, charge mV |
|---|---:|---:|
| About 56 A | 8.090 | 2.994 |
| About 140 A | 5.108 | 2.960 |
| Both | 5.520 | 2.965 |

The two-observation prediction also equals a weighted average of the individual predictions with squared-current weights. It puts more weight on the larger calibration pulse. In the first check its excess is 12.706 mV on discharge and 12.022 mV on charge. In the last, the respective values are 4.516 and 1.437 mV.

These are retrospective comparisons of fixed-order recorded tests. The excursion includes changes over the whole pulse. Starting voltage, rest history and order can contribute. The result cannot isolate current dependence as the cause or predict behavior outside these records.

---

### Source and scope

Robert Gray and Christopher Vagg, University of Bath, [280 Ah prismatic LFP cell, characterisation and aging data](https://doi.org/10.5281/zenodo.20813753), Zenodo v2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This secondary analysis uses the TEMPEST LIC cell record. The calculations and tables here are new. The source contains a single cell, so repeat observations cannot establish between-cell variability.
