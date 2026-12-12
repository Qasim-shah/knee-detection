# Seventy intervals, seventy-one discharges and one unmatched charge

The public description specifies 70 ageing cycles. Both 25 °C, 1.5C records have a final repeated discharge labelled 70. Yet summing all repeated discharges yields a different exposure from either contiguous selection of seventy. The first label is zero.

## Reconcile the two counters

Within M0002 keep the repeated charge on line 27 and discharge on line 29. Read Cyc-Count and cycle_count separately at the end of each run. For every line 29 discharge the first equals the second plus one. The 71 discharges have cycle_count values from 0 through 70 and each spans more than half an hour.

Line 27 also contains label 71. Its run has only four records in each file and an absolute ending Ah-Step below 0.000001 Ah. There is no matching line 29 discharge. Counting the largest Cyc-Count on line 27 would give 72.

## Quantify the difference

Use the absolute final Ah-Step of each line 29 run. For each selection report their sum and the percentage decline from the first to last selected amount, using the first as denominator.

| Cell and labels | Discharge sum in Ah | Decline |
|---|---:|---:|
| F0001 · 0–70 | 7.74862 | 3.119% |
| F0001 · 0–69 | 7.64086 | 3.062% |
| F0001 · 1–70 | 7.63739 | 2.645% |
| F0014 · 0–70 | 7.83550 | 2.502% |
| F0014 · 0–69 | 7.72606 | 2.488% |
| F0014 · 1–70 | 7.72326 | 2.031% |

Subtracting the two seventy-run sums cancels all shared runs. The remaining difference equals the first discharge minus the last, only 3.469 mAh for F0001. Its two decline estimates nevertheless differ by about 0.42 percentage points.

Keep both labels and name the included endpoints when comparing throughput. The 71 observations span 70 successive differences. This arithmetic cannot establish whether the first run was intended as a baseline or which window belongs in a particular ageing model. These are loaded discharge amounts, separate from checkup capacities.

---

### Data and scope

Original secondary analysis of Fridolin Röder, Christian Plank, Michael A. Danzer and Srivatsan Ramasubramanian, [Degradation path indicators for lithium-ion batteries](https://doi.org/10.5281/zenodo.15755725), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use the two cells listed at 25 °C and 1.5C in extracted_degradation_metrics.xlsx, F0001 and F0014. In their ZIP archives, M0001 and M0003 are the initial and final checkups and M0002 is the ageing record. Read the table from the Time[h] header and keep source order. A run is a consecutive block with one Line and Command. Results describe this pair only.
