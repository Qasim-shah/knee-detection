# One row separates the control marker from a large measured current

In the first 43 cycles of each file, the first negative control/mA row has a measured current magnitude below 0.06 mA. The next row already shows roughly 3,500 mA in magnitude. Moving the event marker one row changes the estimated voltage drop by about 5 mV. A much larger time interval precedes both markers.

## Define two events and a common reference

Let A be the first row with negative control/mA. Let B be the first row from A onward with measured current below −3,000 mA. Keep the row immediately before A as the common reference. On all 172 cycles B follows A directly. The elapsed time between them ranges from approximately 8 to 26 milliseconds.

Subtract each marker’s voltage from the reference voltage and convert to mV. For each file compute the median changes and the median of the paired difference.

| File | Reference to A | Reference to B | Additional drop from A to B |
|---|---:|---:|---:|
| 1 | 124.34 | 129.46 | 5.237 |
| 2 | 131.43 | 136.90 | 5.237 |
| 10 | 124.95 | 130.26 | 5.314 |
| 14 | 126.43 | 131.78 | 5.434 |

## Check the timing before interpreting the change

In file 1 the median interval from the reference to A is 120.096 seconds. Even the shortest such interval in these four files exceeds 120 seconds. The apparent drop to A therefore spans a much longer gap than the adjacent change from A to B. The control entry and measured current cannot be treated as simultaneous evidence of the same transition.

Keep both markers in a synchronized export. The median of paired changes can differ from the difference of the separate medians. The records do not establish the exact physical onset within the unsampled interval, so neither drop alone is an instantaneous resistance measurement.

---

### Source and method boundary

Independent analysis of Jiangong Zhu and colleagues’ [voltage-relaxation data](https://doi.org/10.5281/zenodo.6405084), version 2 ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). See the [associated study](https://www.nature.com/articles/s41467-022-29837-w). Use Dataset_2_NCM_battery, CY25-05_1 files #1, #2, #10 and #14. The four files were selected for contrasting lengths and low download cost. Cycles within each file are repeated observations. The results do not evaluate the authors’ model.
