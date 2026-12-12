# Why 95 half-cell files leave two gaps in a 96-run design

A design with twelve electrode batches, four programmes and two replicates per combination calls for 96 measurements. The archive has 95. Ordering a single replacement would still leave one combination short of its target, even if every existing file were usable.

## Count slots within each combination

Make a grid of the 48 batch–programme combinations including zero counts. In every position count the available files, cap the number at two and sum the occupied slots. Subtract that sum from 96. Independently, sum each positive shortfall from two.

The full archive has 45 pairs, two singletons and one triple. Gr-AQ-1 has one GITT hold file. SiGr-AQ-2 has one GITT file. A third NMC111-NMP-1 GITT hold measurement raises the total file count without filling either gap.

## Separate two reasons to exclude a file

Repeat the calculation after excluding any Known Issues entry containing “fail” or “stop”, ignoring case. Then run a stricter sensitivity analysis excluding every nonempty issue entry.

| Eligible files | Empty positions | Singletons | Missing slots | Batches with two in every programme |
|---|---:|---:|---:|---:|
| All 95 | 0 | 2 | 2 | 10 |
| 89 after failure or stop screen | 2 | 3 | 7 | 8 |
| 84 with no listed issue | 3 | 6 | 12 | 5 |

Only the pulse programmes lose files. Under the strict screen GITT retains two replicates in six batches and GITT hold in nine. Both pseudo-OCV programmes retain two in all twelve. The empty positions are GITT for LNMO-NMP-1 and NMC111-NMP-1, and GITT hold for LNMO-NMP-2.

For a comparison requiring duplicate estimates in all four programmes, declare the eligibility rule before pooling. The strict screen would change the set of electrodes represented in the result. A flagged recording may still contain usable early cycles, and absence of a flag cannot establish five complete cycles. This inventory locates the files requiring waveform review.

---

### Data and reproducibility

Original analysis of [metadata.csv, version 3](https://doi.org/10.5281/zenodo.20086298) by Eibar Flores, Sridevi Krishnamurthi, Killian Stokes-Rodriguez, Julie Cathrine Guldahl, Charifa Hakim, Simon Clark, Nils Peter Wagner, Sergi Obrador Rey and Andrés Bernabeu-Santisteban. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [data dictionary and issue log](https://zenodo.org/records/20086298) define the electrode batches and four programmes. Use Public Labels for batches and Cycling Programme name for programmes. Each row describes a separate measurement file. No waveform values are used here.
