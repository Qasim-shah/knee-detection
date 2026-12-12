# The first 49 cycles can contain two thirds of a test’s energy

An equal-count split of a flow-battery series can allocate very different quantities of discharge energy to the early and late windows. In AQDS BQDS test 6 the first 49 of 99 cycles deliver 66.03% of the recorded discharge energy. Another series in the same workbook has the opposite imbalance.

## Define the clocks

Select tests with at least 50 cycle rows and one numeric current block. Exclude MV TEMPOL test 13 because charge capacity and the stated current disagree. Eleven tests remain. Work in the original row order and take the integer part of half the cycle count as the first window.

Sum AD for delivered energy. Sum J and L for active time, omitting any downtime outside those two durations. For each quantity find the first row where its cumulative total reaches half the full-test sum. Check that the previous row is still below half. The table shows all five qualifying AQDS BQDS tests.

| Test | Cycles | First window’s energy share | Half-energy row | Half-time row |
|---|---:|---:|---:|---:|
| 5 | 56 | 54.03% | 26 | 27 |
| 6 | 99 | 66.03% | 35 | 39 |
| 7 | 100 | 63.63% | 37 | 40 |
| 8 | 100 | 48.59% | 52 | 54 |
| 9 | 65 | 54.50% | 30 | 31 |

## Choose the split for the intended comparison

Test 6 contains 6.2653 Wh and 175.34 active hours. Cutting after 35 cycles first reaches half the energy. Moving to row 39 first reaches half the active time. In contrast, both qualifying VFB tests reach half of both quantities on the same row, 23 for test 5 and 22 for test 15.

Ten of the eleven early windows exceed 50% of the energy. A count split therefore often gives the later window less electrical exposure. For a forecasting evaluation specify the cutoff before examining future outcomes. The retrospective half-energy row uses the full record and should serve as a balance diagnostic only.

---

### Data and notation

Independent analysis of Daniel Gerlach, Rabin Siva Dev, Ganzorig Davaasuren, Katharina Bischof, Chloe Le Boulch and Jens Noack’s [SONAR laboratory flow-battery data](https://doi.org/10.5281/zenodo.10926884), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use the three 2024.02.20 workbooks and accompanying column guide. A test here starts whenever column B returns to 1, numbered within each workbook in sheet order. A current block starts at a numeric entry in I. Tests need not be independent devices.
