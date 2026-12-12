# Restoring 75 discharge densities changes a workbook mean by 0.054 Wh/L

The MV TEMPOL workbook contains 560 cycle rows. In three consecutive tests every discharge energy density in column AF carries a broken reference. A spreadsheet import that turns those errors into blanks will remove all fifteen current blocks of those tests from an average of AF.

## Recover an auditable value

Column H records total electrolyte volume in litres at the start of each test. Carry this value forward only until the next reset in B. Divide the discharge energy AD in Wh by that volume. Verify the rule first on all 485 numeric entries in AF. The maximum absolute discrepancy is below 10⁻¹⁰ Wh/L.

As an additional check, multiply the current from I by the discharge voltage-time integral M and divide by the same volume. This agrees with AD/H across all 560 cycle rows to the same tolerance. The two paths share source quantities. They verify arithmetic and column choice without certifying the measurements.

| Test | Volume, L | Rows with reference error | Reconstructed mean, Wh/L | Mean at 0.1 A | Mean at 1.5 A |
|---|---:|---:|---:|---:|---:|
| 8 | 0.12 | 25 | 1.3183 | 1.5762 | 1.0576 |
| 9 | 0.16 | 25 | 1.9841 | 2.5778 | 1.5698 |
| 10 | 0.16 | 25 | 2.5086 | 3.4210 | 1.9774 |

The last two columns also use Wh/L. Each is the mean of five cycles in that test.

## What changes in a report?

Giving every cycle equal weight, the 485 intact observations average 1.53482 Wh/L. The 75 reconstructed ones average 1.93699. Combining them gives 1.58868 Wh/L. Assigning zero to the errors would move the result in the opposite direction.

Keep AF untouched. Save a separate derived value, the volume used and a flag distinguishing reference errors from measured zeros. The mean describes a collection of tests with different currents, volumes and repeat counts. It is sensitive to that mix and does not estimate a device specification.

---

### Data and notation

Independent analysis of Daniel Gerlach, Rabin Siva Dev, Ganzorig Davaasuren, Katharina Bischof, Chloe Le Boulch and Jens Noack’s [SONAR laboratory flow-battery data](https://doi.org/10.5281/zenodo.10926884), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use the three 2024.02.20 workbooks and accompanying column guide. A test here starts whenever column B returns to 1, numbered within each workbook in sheet order. A current block starts at a numeric entry in I. Tests need not be independent devices.
