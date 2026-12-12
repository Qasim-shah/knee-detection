# The early and late parts of a voltage recovery tell different stories

A single exponential based on the published R1 and C1 values leaves too much normalized recovery at 30 seconds in the median trace for every temperature. By 300 seconds the median discrepancy changes sign. A comparison made near 120 seconds would make the approximation look considerably closer.

## Specify the model before comparing it

Use the five HPPC files in capacity_hppc_entropy.zip. Identify 10-second runs above 100 A in magnitude, alternating discharge and charge. Group them in pairs at descending nominal charge levels from 95% to 5%. Each run has 12,000 subsequent rest samples at 0.1-second spacing. Use both directions, giving 20 recoveries per temperature.

Take the last 30 seconds of each rest and average the voltage. Call that value L. At elapsed time t after the pulse, subtract L from the observed voltage and divide by the same difference at 0.1 seconds. This normalizes the first rest observation to one and preserves later overshoot if it occurs.

For a comparison curve, multiply the matching R1 in ohms by C1 in farads from LIC_hppc_analysis.csv to obtain a time constant τ in seconds. Set the predicted fraction to exp(−(t − 0.1)/τ). This is a deliberately specified single-exponential benchmark. It treats L as a practical long-time reference.

## Median observed minus predicted fraction

| °C | Median τ, seconds | 30 s | 60 s | 120 s | 300 s |
|---|---:|---:|---:|---:|---:|
| 15 | 50.79 | −0.347 | −0.194 | −0.041 | +0.029 |
| 20 | 48.11 | −0.307 | −0.164 | −0.021 | +0.029 |
| 25 | 46.70 | −0.290 | −0.148 | −0.016 | +0.029 |
| 30 | 49.86 | −0.299 | −0.157 | −0.019 | +0.035 |
| 35 | 54.58 | −0.320 | −0.187 | −0.025 | +0.041 |

At 120 seconds, 41 of 100 differences are positive. Replacing the late average with the final reading preserves that count and moves the overall median from −0.024248 to −0.024236.

The late voltage is a finite-rest proxy. The comparison tests the normalized curve shape and leaves amplitude aside. It cannot establish equilibrium or identify which additional physical process would account for the discrepancy.

---

### Source and scope

Robert Gray and Christopher Vagg, University of Bath, [280 Ah prismatic LFP cell, characterisation and aging data](https://doi.org/10.5281/zenodo.20813753), Zenodo v2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This secondary analysis uses the TEMPEST LIC cell record. The calculations and tables here are new. The source contains a single cell, so repeat observations cannot establish between-cell variability.
