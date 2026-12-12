# Does the ranking by nominal areal capacity survive a thickness correction?

Two LNMO batches illustrate a problem with sorting an electrode table by capacity alone. LNMO-NMP-2 has more nominal capacity per square centimetre at the median. It is also 26 micrometres thicker. Dividing by dry thickness puts LNMO-NMP-1 ahead.

## Recalculate on a common volume scale

Use the nominal areal capacity and the reported dry thickness of each of the 95 electrodes. Divide mAh/cm² by thickness in micrometres and multiply by 10,000 to obtain mAh/cm³. As a unit check, multiply the result by the volume of a 14 mm disc of the reported thickness. This must reproduce the areal figure times the face area.

Summarize both measures by their separate medians within each of twelve batches. Thickness is constant within each batch. Selected comparisons are below.

| Batch | mAh/cm² | Dry thickness in µm | Nominal mAh/cm³ | Range in mAh/cm³ |
|---|---:|---:|---:|---:|
| LNMO-NMP-1 | 1.238 | 64 | 193.4 | 182.5–196.4 |
| LNMO-NMP-2 | 1.327 | 90 | 147.4 | 139.2–155.4 |
| NMC532-NMP-1 | 3.100 | 96 | 322.9 | 322.9–322.9 |
| SiGr-AQ-1 | 2.441 | 74 | 329.9 | 313.4–343.9 |
| SiGr-AQ-2 | 2.189 | 51 | 429.3 | 408.9–478.9 |

## How often is the reversal unambiguous?

Across 66 unordered batch pairs one has equal areal medians and nine have strictly opposite orderings. Require the lowest observation in the higher group to exceed the highest observation in the other group on each respective scale. Only three reversals survive. They pair NMC532-NMP-1 with Si-AQ-1, SiGr-AQ-2 or SiGr-AQ-3. Even the two LNMO batches overlap on the areal scale.

These results describe how a catalog changes when sorted. Commercial nominal values and calculated custom values have different origins. Opposite electrodes serve different roles, and this calculation includes neither voltage nor the volume of a complete cell. It cannot rank usable energy or recommend a material.

---

### Data and reproducibility

Original analysis of [metadata.csv, version 3](https://doi.org/10.5281/zenodo.20086298) by Eibar Flores, Sridevi Krishnamurthi, Killian Stokes-Rodriguez, Julie Cathrine Guldahl, Charifa Hakim, Simon Clark, Nils Peter Wagner, Sergi Obrador Rey and Andrés Bernabeu-Santisteban. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [data dictionary and issue log](https://zenodo.org/records/20086298) define the electrode batches and four programmes. Use Public Labels for batches and Cycling Programme name for programmes. Each row describes a separate measurement file. No waveform values are used here.
