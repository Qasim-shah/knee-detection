# A five-hour schedule drifts by more than 38 minutes

In two ageing records the durations of charge, short pause, discharge and long pause sum to almost exactly five hours. Predicting the next charge start by adding five hours nevertheless moves the last predicted start more than half an hour early.

## Find the compensating interval

Use lines 27 through 30 of M0002. For each complete sequence take the last t-Step[h] on each line and convert to seconds. Pair the four durations by the repeated cycle_count label, 0 through 70. Measure the range of each duration separately and then the range of the sum computed within each sequence.

| Quantity in seconds | F0001 | F0014 |
|---|---:|---:|
| Charge | 4516.4–5107.3 | 4447.5–4936.4 |
| Short pause | about 600 | about 600 |
| Discharge | 2085.6–2152.8 | 2118.1–2172.5 |
| Long pause | 10139.3–10793.9 | 10290.5–10828.5 |
| Sum | 17999.336–17999.350 | 17999.333–17999.350 |

The long pause absorbs changes in the other three durations. For F0001 it grows by 577.97 seconds from the first sequence to the last. Across all 142 sequences the four-line total stays between 0.64 and 0.67 seconds short of five hours.

## Check the starts directly

On the first recorded sample of each line 27 subtract t-Step[h] from Time[h]. The brief final charge is sufficient to identify a start. This gives 71 successive spacings per cell. They span 18,031.25–18,033.45 seconds in F0001 and 18,032.65–18,034.11 in F0014.

Sum each spacing minus 18,000 seconds. The accumulated excess is 2,304.43 and 2,354.55 seconds respectively, confirmed by differencing the outermost starts. Additional temperature-setting steps appear between the four-line blocks.

Use the recorded starts to align independent time series. The near-constant four-step total describes one part of a longer sequence. It cannot establish the timing of other equipment or explain every fraction of a second outside those four steps.

---

### Data and scope

Original secondary analysis of Fridolin Röder, Christian Plank, Michael A. Danzer and Srivatsan Ramasubramanian, [Degradation path indicators for lithium-ion batteries](https://doi.org/10.5281/zenodo.15755725), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use the two cells listed at 25 °C and 1.5C in extracted_degradation_metrics.xlsx, F0001 and F0014. In their ZIP archives, M0001 and M0003 are the initial and final checkups and M0002 is the ageing record. Read the table from the Time[h] header and keep source order. A run is a consecutive block with one Line and Command. Results describe this pair only.
