# Three long gaps coincide with the only discharge counts below 100 mAh

File 10 contains three isolated cycle maxima near 20 to 30 mAh, surrounded by values close to 3,000 mAh. The time column provides a way to locate all three without first inspecting capacity. The gaps are also visible as large differences between voltages recorded at zero current.

## Screen the clock before the response

For each cycle calculate the maximum adjacent difference in time/s, keeping both rows in the same cycle. Flag a cycle if the gap exceeds 300 seconds. Independently mark cycles with a maximum Q discharge/mA.h below 100. Across 629 cycles the two sets match exactly. Increasing the time cutoff to 1,800 seconds leaves the same three flags.

| File 10 cycle | Longest gap, s | Voltage before → after, V | Discharge maximum, mAh |
|---|---:|---|---:|
| 51 | 7,663.25 | 4.1623 → 3.0381 | 19.89 |
| 102 | 6,864.70 | 4.1611 → 3.0568 | 24.06 |
| 153 | 6,764.45 | 4.1596 → 3.0906 | 29.04 |

The measured current reads zero at both ends of each gap. A linear interpolation between those current readings would add no discharge during the gap. It cannot recover the missing history.

## Assess sensitivity without replacing observations

The largest other within-cycle gap across the four files is below 121 seconds. The smallest other discharge maximum exceeds 2,878 mAh. The cycles immediately before and after 102 reach 3,012.74 and 3,011.50 mAh.

The file 10 mean is 2,975.44 mAh with every recorded maximum and 3,019.71 mAh over the 200 unflagged cycles. Keep both figures and the flag. These checks establish a discontinuity in the available data. They cannot distinguish a separate diagnostic procedure from an interruption in recording.

---

### Source and method boundary

Independent analysis of Jiangong Zhu and colleagues’ [voltage-relaxation data](https://doi.org/10.5281/zenodo.6405084), version 2 ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). See the [associated study](https://www.nature.com/articles/s41467-022-29837-w). Use Dataset_2_NCM_battery, CY25-05_1 files #1, #2, #10 and #14. The four files were selected for contrasting lengths and low download cost. Cycles within each file are repeated observations. The results do not evaluate the authors’ model.
