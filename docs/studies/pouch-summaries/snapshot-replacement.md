# Removing exact duplicate rows still leaves four conflicting endpoints

The 1C group 03 archive has four cycling summaries in a formation folder and four longer files with identical basenames in a cycling folder. Concatenating the tables yields 990 rows. Removing exact repeats leaves 662. A coherent set of the four longer histories has 658. The four-row difference is where a severe loss of capacity can enter a curve by mistake.

## A reproducible match

Pair the summary CSVs containing Cycling in 1c_03_formation-data/files and 1c_03_cycling-data/files by complete basename. Compare the index, charge, discharge and efficiency together. In each pair the shorter table agrees exactly through its penultimate row. A second check by set intersection finds the same 328 shared tuples.

| Series | Short rows | Long rows | First conflict at index | Short discharge | Long discharge |
|---|---:|---:|---:|---:|---:|
| 03–01 | 38 | 70 | 37 | blank | 71.589 |
| 03–02 | 96 | 190 | 95 | blank | 85.600 |
| 03–03 | 98 | 195 | 97 | blank | 87.308 |
| 03–04 | 100 | 203 | 99 | 7.015 | 83.026 |

Series 03–04 makes a blank-value filter insufficient. Both versions have charge 83.181 at index 99. The shorter file implies 7.70% retention against the first discharge. The longer one gives 91.10% and continues for another 103 rows. Retaining the first nonempty row encountered would make folder order decide the result.

## Keep history and provenance separate

For an analysis of the longest available series, select one intact longer table per pair. Store the alternative terminal rows separately with the original paths. For a historical reconstruction using only early exports, the longer table would supply information beyond the contemplated observation window.

These comparisons establish numerical overlap. They do not reconstruct acquisition timestamps or explain how the boundary changed. Series 03–01 still has a low value in the longer history, so choosing that history does not amount to smoothing away excursions.

---

### Data and scope

Independent analysis of Pirmin Stüble and colleagues’ [From Powder to Pouch Cell research archive](https://doi.org/10.5281/zenodo.12165686) (2024, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). The two numbers in a series label identify the group and file number after summary_1C_ in the CSV name. Indices start at zero. Capacity comparisons use within-file ratios or the original numeric scale because the summary headers omit physical units.
