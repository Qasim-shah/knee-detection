# A single offset cannot reconcile these two surface probes

On 699 of 700 paired cycles the middle-to-edge temperature difference is smaller at the end of discharge than at the end of charge. The contrast between phases also grows over the record. A single correction from one sensor location to the other would discard both patterns.

## Extract comparable observations

Use LIC_aging_data.csv in aging.zip. The two probes are on the same large face. One is near the center and one near the top edge. For each sample classify currents above +10 A as positive, below −10 A as negative and the rest as in-band. Group consecutive identical classes.

Retain active runs spanning more than 1,800 seconds whose absolute peak exceeds 250 A. This gives 1,400 strictly alternating runs, starting positive. Pair a positive run with the following negative run. Tightening the thresholds to 2,400 seconds and 270 A keeps all 1,400.

At the last recorded sample of each run, subtract edge temperature from middle temperature. For each cycle subtract the charge-end gap from the discharge-end gap. Average in nonoverlapping groups of 100 pairs.

| Cycles | Charge gap °C | Discharge gap °C | Paired difference °C |
|---|---:|---:|---:|
| 1–100 | 1.479 | 1.033 | −0.446 |
| 101–200 | 1.149 | 0.626 | −0.523 |
| 201–300 | 1.034 | 0.481 | −0.553 |
| 301–400 | 0.969 | 0.310 | −0.658 |
| 401–500 | 0.968 | 0.243 | −0.724 |
| 501–600 | 1.028 | 0.255 | −0.774 |
| 601–700 | 1.000 | 0.151 | −0.849 |

The overall mean gaps are 1.089 °C and 0.443 °C. Their difference agrees with the mean of the paired differences before rounding. The sole reversal is about +0.100 °C. The direction also survives aggregation into fourteen 50-cycle blocks, although the block series has local reversals.

Keep both probe locations, the phase and the observation time in thermal comparisons. These are last active samples, not peak temperatures. Protocol timing, surrounding conditions and sensor drift could all contribute. The data do not isolate the cause of the changing contrast.

---

### Source and scope

Robert Gray and Christopher Vagg, University of Bath, [280 Ah prismatic LFP cell, characterisation and aging data](https://doi.org/10.5281/zenodo.20813753), Zenodo v2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This secondary analysis uses the TEMPEST LIC cell record. The calculations and tables here are new. The source contains a single cell, so repeat observations cannot establish between-cell variability.
