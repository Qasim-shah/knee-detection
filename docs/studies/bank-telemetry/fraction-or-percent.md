# A change of scale inside one charge column

Rows 607 and 608 in the Fourteenth session of cell 1 show a jump from 0.14 to 13.89 in the column headed % SoC. Over the same step, the charge counter expressed as a percentage of nominal capacity moves from 13.874 to 13.895. A file-wide percent conversion cannot explain both readings.

## A second column as a scale check

Use the First through Sixth, Eleventh, Thirteenth and Fourteenth files from the cell 1 archive. Count nonempty data rows in file order, starting at one. Divide the Ah field by 12 to express it as a percentage of the stated 1,200 Ah. Keep a separate flag for a literal percent sign in the last field. Compare displayed numbers with the ratio, allowing half the last effective display unit.

| Display group | Rows | Comparison that fits all rows | Maximum absolute discrepancy |
|---|---:|---|---:|
| With % sign | 69,408 | Percentage points | 0.50 points |
| Thirteenth | 2,819 | Percentage points | 0.005 points |
| Fourteenth, rows 1–607 | 607 | Fraction of nominal | 0.004992 in fraction units, rounded |
| Fourteenth, rows 608–5,931 | 5,324 | Percentage points | 0.005 points or less |

The first 607 values in the last file are exactly the rows that miss the percentage-point check by more than 0.005 points. Testing the raw numbers against Ah divided by 1,200 instead brings every one inside a half-hundredth. Multiplying these numbers by 100 would also multiply their rounding uncertainty by 100.

## What a range check loses

Across all 78,158 records, 38,984 displayed values exceed 100. The Sixth session reaches 201. Clipping the signed-percent group at 100 breaks the half-point agreement on 38,983 rows. The arithmetic tracks a counter that can exceed nominal capacity.

Preserve the source field, scale flag and estimated precision beside any normalized value. Withhold the field from use as a bounded physical target until its reference and resets are documented. The comparison establishes numerical consistency with the charge column. Two derived fields can agree even if both drift from the physical state.

---

### Data and interpretation

Original secondary analysis of F. J. Rocha-Henríquez, R. Aguasca Colomo and M. Méndez, [experimental 1,200 Ah OPzS battery bank](https://doi.org/10.5281/zenodo.17252822), Zenodo v1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Parse the six cell archives as semicolon-delimited data with decimal commas and day-first timestamps. Use the nominal session words in the filenames. These are stationary lead-acid bank records, used here to study data handling. They do not validate a lithium-ion ageing model.
