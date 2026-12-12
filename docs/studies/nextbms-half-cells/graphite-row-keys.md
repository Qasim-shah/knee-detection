# Treating Data Point as a key drops 37,730 graphite readings

The two half-cell tables use the same column label for a record number. On the NMC532 side it identifies every observation. On the graphite side a first-occurrence filter erases the entire second part of the recording.

## Reproduce the collision

Read the consolidated charge and discharge GITT files. Count Data Point values without sorting. The cathode has 27,359 observations with 27,359 different labels. The anode has 78,504 observations and only 40,774 labels. Of those, 3,045 occur once, 37,728 occur twice and one occurs three times. The weighted sum recovers the full row count.

At the transition after graphite row 40,774 the label falls from 40,774 to 1,973. Test Time advances by 60.0328 seconds. The later part never exceeds the first part’s largest label. Even though the number of retained records is the same under two common duplicate rules, the current mix changes.

| Graphite import | Positive current | Negative current | Zero current |
|---|---:|---:|---:|
| All rows | 2,915 | 2,893 | 72,696 |
| First per label | 2,914 | 1,206 | 36,654 |
| Last per label | 1,203 | 2,444 | 37,127 |

## Why a segment number still falls short

Increase a segment counter whenever the label decreases. Combining the counter with Data Point gives 78,503 distinct keys. After row 67,139 the number 28,337 repeats within the same segment. Test Time goes backward by 0.0654 seconds while voltage rises by 8.3389 mV. Collapsing these records would silently discard one of two values.

Use a source-file identifier and row ordinal as the primary key. Retain the original label, the segment and the clock for analysis. Test Time happens to be unique in both tables, but the reversal rules out treating the whole time column as strictly increasing. A duration calculation spanning that pair needs an explicit treatment of the reversal.

---

### Data and reproduction

Original secondary analysis of Robinson Medina, Alessio Alberto Lodge, Feye Hoekstra, Steven Wilkins, Damian Cupid, Akzhan Bekzhanov, Dominik Dvorak, Hansjörg Kapeller, Joze Moskon, Igor Mele and Tomaž Katrašnik, [Characterization, ageing and post-mortem dataset of commercial 58Ah prismatic NMC cells](https://doi.org/10.5281/zenodo.25019208), v2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [record](https://zenodo.org/records/25019208) and README_half_cell_OCP.md in 2_HalfCell.7z. The graphite and NMC532 half cells use electrodes from a single pristine cell. Preserve the original order of rows with numeric Data Point in each GITT table.
