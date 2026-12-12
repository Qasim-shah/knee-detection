# A flat final checkup conflicts with all four raw discharges for cell 19

The checkup workbook reports 183.7511 Ah for cell 19 at both 1000 and 1500. In the separate raw 1500-cycle checkup, even the largest of four complete discharges is 5.93 Ah below that value. Treating the two summary entries as independent evidence of a plateau would be difficult to justify.

## Audit the whole table first

In Capacities in checkups, find columns by header because the first sheet starts farther left. Match the twelve cells by lab identifier. Compare the stored values of all six fields covering constant-current, constant-voltage and combined capacity in both directions. Adjacent checkups from 0 through 1000 have zero exact matches out of 72 per comparison. The jump from 1000 to 1500 has **72 out of 72**.

## Reconstruct one lab record independently

Use Checkup_1500/Capacity, file CA-181103-19_3777_Checkup_1500cycles.txt. Exclude the preliminary partial discharge. For each successive pair of lines 9 and 10, negate the sum of the two final Ah-Step readings. Check by subtracting the cumulative Ah after line 10 from its value after the preceding line 8. Both methods agree within 10⁻⁸ Ah.

| Complete discharge | Capacity, Ah | Workbook minus reconstructed, Ah |
|---|---:|---:|
| 1 | 177.331 | 6.420 |
| 2 | 177.659 | 6.093 |
| 3 | 177.776 | 5.975 |
| 4 | 177.817 | 5.935 |

## A separate trend check

In Analysis individual cycles, compare median combined discharge at cycles 976–1000 and 1471–1495. These windows fit all four cycling records. The medians fall by 5.83, 8.11, 10.37 and 6.33 Ah for cells 19, 22, 28 and 42 respectively.

Routine cycles can differ from checkups. The raw reconstruction covers only cell 19 and leaves the intended aggregation rule unresolved. Flag the final summary for review, retain its original values and avoid using it as an independent endpoint until reconciled.

---

### Sources and reproduction

M. C. Yagci, O. Richter, R. Behmann and W. G. Bessler, [Degradation modes of large-format stationary-storage LFP-based lithium-ion cells during calendaric and cyclic aging](https://doi.org/10.1016/j.est.2025.116774), Journal of Energy Storage 124, 116774 (2025), and their [research data](https://doi.org/10.5281/zenodo.22010995). Independent calculations use Data.zip from [version 1.1](https://doi.org/10.5281/zenodo.22939281), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Numbers below 100 in cell labels refer to the laboratory suffix, unless marked as paper IDs.
