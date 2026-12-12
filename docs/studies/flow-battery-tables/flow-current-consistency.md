# Five reconstructions of current flag 99 rows in three flow-battery sheets

A current field in a merged spreadsheet block can be checked without relying on a single neighboring column. In the SONAR workbooks five paths agree with the indicated current in 1,405 of 1,504 cycle rows to within 0.000001 A. The remaining rows cluster in two patterns, including a repeated vanadium sequence.

## Reproduce the check

Keep rows with numeric cycle numbers in B. Carry the latest numeric current in I forward within each test. Divide charge and discharge capacities by their durations, N/J and P/L. Divide the two energies by their voltage-time integrals, Z/K and AD/M. Finally multiply discharge power density AL in mW/cm² by the reported 40 cm² area and divide by 1000 and by mean discharge voltage V.

| Workbook | Rows | Any discrepancy | Location |
|---|---:|---:|---|
| VFB | 424 | 40 | Tests 7 and 10, cycles 6–25 |
| AQDS BQDS | 520 | 0 | None observed |
| MV TEMPOL | 560 | 59 | Test 13, cycles 2–60 |

## Investigate the disagreements separately

In the two VFB tests, power density follows the stated sequence up to 3 A while both capacity and energy paths imply 1 A throughout. All 25 rows of J, K, L and M agree exactly between these tests. Treat them as overlapping evidence. In either test summing AD gives 14.770 Wh. Applying the indicated currents to the M integrals gives 20.619 Wh. This identifies the scale of the discrepancy without choosing which column to replace.

In MV TEMPOL test 13, N stays at 1.046939 Ah to six decimals. By cycle 60 the duration J is 0.595326 h. Their ratio gives 1.759 A while the discharge and power paths give 0.5 A. The disagreement here is specific to charge.

The workbook fields share calculations. Agreement is a consistency test, and disagreement calls for original records before correction. Retain the five residuals so a reviewer can distinguish common scaling from one-direction discrepancies.

---

### Data and notation

Independent analysis of Daniel Gerlach, Rabin Siva Dev, Ganzorig Davaasuren, Katharina Bischof, Chloe Le Boulch and Jens Noack’s [SONAR laboratory flow-battery data](https://doi.org/10.5281/zenodo.10926884), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use the three 2024.02.20 workbooks and accompanying column guide. A test here starts whenever column B returns to 1, numbered within each workbook in sheet order. A current block starts at a numeric entry in I. Tests need not be independent devices.
