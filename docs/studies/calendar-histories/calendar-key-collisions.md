# Seventy-five day-120 readings produce 302 apparent retention ratios

A cell number looks like a natural join key. In the six Ingolstadt CSVs, the number 7 labels six separate histories. Five begin under labels 20 and 60 for state of charge and temperature. The LMO record instead begins at 100 and 50. Even checking those two conditions would leave five ambiguous histories.

## Reproduce the failure

Keep the chemistry prefix from each filename. Concatenate the tables once, omitting the parallel spreadsheet and tab-delimited exports. Extract 108 day-zero rows and 75 day-120 rows. For each later row, pair every baseline with the same Cell Identity Number. Calculate 100 times later discharge capacity divided by baseline discharge capacity.

| Pair type | Ratios | Lowest | Highest |
|---|---:|---:|---:|
| Same file and number | 75 | 72.52% | 107.14% |
| Same number across different files | 227 | 36.98% | 190.92% |

The extreme values are easy to question. More troublesome are 83 mismatched ratios that fall **inside** the entire unrounded range of the correctly paired results. A range filter would preserve those false matches even if its endpoints came from the correct analysis.

## Make two assertions before measuring fade

1. Use filename chemistry and cell number as a history key. The six files give 108 such histories from 47 distinct numeric identifiers. Each has exactly one day-zero observation. Each day-120 row now has a single baseline.
2. Add Days Passed to the history key. All 478 observations have unique keys. Number plus day alone produces only 364 keys, 45 of them repeated.

The CSV and tab-delimited tables also agree field by field. Treating those formats as separate observations would recreate duplicates even with the stronger key. Keep the source version with the analysis. Uniqueness has been checked inside this release and offers no guarantee about identity across different experiments.

---

### Source and scope

Independent calculations using Christian Geisbauer, Hans-Georg Schweiger and Yash Kotak’s [Experimental Calendar Ageing Data for Lithium-Ion Battery Chemistries](https://doi.org/10.5281/zenodo.6685365), version 3 ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use the six CSV tables. Temperature and state-of-charge labels follow the supplied columns. Ratios compare like capacity fields within a cell and require no assumption about the omitted capacity unit.
