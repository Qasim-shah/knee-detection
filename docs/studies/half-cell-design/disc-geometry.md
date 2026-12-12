# A 0.01% disc-area check flags all 70 custom electrodes

The metadata give a diameter of 14 mm for every electrode. An importer that demands close agreement between the resulting circular area and the ratio of active mass to loading flags 70 records. The disagreements cluster tightly around a single rounded area.

## Derive the area two ways

Convert the diameter to a radius of 0.7 cm. The geometric area is π × 0.7², or about 1.5393804 cm². For each of the 95 rows divide the active mass in mg by 1,000 and then by the electrode loading in g/cm². That yields an implied area in cm².

Calculate relative error as the implied area divided by the geometric area, minus one. As a cross-check, back-calculate a diameter from the implied area. Its ratio to the stated diameter must equal the square root of one plus the relative error.

| Theoretical capacity field | Files | Implied area range in cm² | Outside ±0.01% | Outside ±0.05% |
|---|---:|---:|---:|---:|
| Present | 70 | 1.539999–1.540001 | 70 | 0 |
| Blank | 25 | 1.539330–1.539343 | 0 | 0 |

The first group is consistent with using 1.54 cm². Its relative error runs from +0.04018% to +0.04029%. A change in the comparison tolerance alone selects a completely different set of rows for review.

## Check the quantity used downstream

In the 70 rows with theoretical capacity, multiply loading in g/cm² by theoretical capacity in mAh/g. Every product agrees with nominal areal capacity to within 0.000002 mAh/cm². In the other 25 rows the archive describes manufacturer-supplied nominal capacities. Dividing those values by loading produces ratios between 148.96 and 151.96 mAh/g. Filling the missing theoretical values with these ratios would make a later validation circular.

Keep the original quantities and report the numerical residual alongside the flag. The two tolerances illustrate sensitivity in this file. Neither establishes measurement precision or reveals the authors’ calculation sequence.

---

### Data and reproducibility

Original analysis of [metadata.csv, version 3](https://doi.org/10.5281/zenodo.20086298) by Eibar Flores, Sridevi Krishnamurthi, Killian Stokes-Rodriguez, Julie Cathrine Guldahl, Charifa Hakim, Simon Clark, Nils Peter Wagner, Sergi Obrador Rey and Andrés Bernabeu-Santisteban. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [data dictionary and issue log](https://zenodo.org/records/20086298) define the electrode batches and four programmes. Use Public Labels for batches and Cycling Programme name for programmes. Each row describes a separate measurement file. No waveform values are used here.
