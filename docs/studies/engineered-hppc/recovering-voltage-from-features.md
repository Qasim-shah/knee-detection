# Two consecutive averages reveal the present voltage

Hiding the U column from a prediction model leaves a nearly exact copy of the target available in the Batch33 feature table. The recovery needs only adjacent values of Avg_Voltage and Cumulative_Cycles. Even a chronological train and test split would leave this information in every test row after the first.

## Invert the expanding average

Write m for Avg_Voltage and c for Cumulative_Cycles. Form a candidate running sum at each row as (c − 1) × m. Subtract the preceding candidate sum to estimate U on the current row. Compare directly with the withheld voltage column.

| File | Recoverable rows | Largest absolute error | Largest error using c × m |
|---|---:|---:|---:|
| MCU6 | 109,994 | 7.99 × 10⁻¹¹ | 2.93 × 10⁻⁵ |
| MCU4 | 109,993 | 8.21 × 10⁻¹¹ | 1.83 × 10⁻⁵ |

The alternative without the offset is also close on many rows. In MCU6 only 1,132 rows pass an error tolerance of 10⁻⁸ with that alternative, compared with all 109,994 under the shifted rule. The first visible row has no preceding record for this inversion.

## A second leakage path

Check Rolling_Avg_Voltage against trailing means of U including the current reading. Use only complete windows of each tested width. At width five the maximum discrepancy stays below 10⁻¹⁵ in both files. At widths four and six it exceeds 0.01 in both. Given the previous four voltages, five times that rolling mean minus their sum also reveals the present reading.

Define the forecast origin explicitly. Features computed through the current row are appropriate for a retrospective summary but can give a misleading score for a forecast made one sample earlier. Compute features from rows available at the intended origin and test reconstruction again after shifting.

---

### Source and scope

Original analysis of Sahar Qaadan, Alexander Popp, Utz Spaeth, Myrel Tiemann and Benedikt Schmuelling’s [engineered HPPC data](https://doi.org/10.5281/zenodo.13730404) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Select Batch33, the Samsung INR21700-50E CSVs labeled MCU6 at 09.50.59 and MCU4 at 09.50.57 on 22 March 2024. Preserve file order. The tests describe these two processed files only, using the original numeric scales.
