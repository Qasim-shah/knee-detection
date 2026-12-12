# A one-second row clock ends early in formation and late in pulse testing

In the three NEXTBMS formation records, indexing the rows at exactly one second each makes the experiment appear about 32 hours shorter. In the pulse records the same shortcut makes the experiment appear more than two hours longer. The time column contains both unusually long gaps and subsecond intervals.

## Calculate the clock error directly

Use the four numbered files for formation, GITT, constant-current cycles and HPPC in each cell folder. Exclude the time origin from the count. Sum the remaining time entries as decimal seconds and subtract their count. Positive values in the table mean the recorded clock runs longer than the one-second estimate.

| Phase | Cell 4 in seconds | Cell 6 in seconds | Cell 15 in seconds |
|---|---:|---:|---:|
| Formation | +115,975.244 | +116,014.625 | +116,024.635 |
| GITT | −534.510 | −511.498 | −533.229 |
| Constant-current cycles | −5,527.044 | −7,494.450 | −7,383.240 |
| HPPC | −8,944.755 | −8,772.010 | −8,773.925 |

For an independent reconciliation, sum the amount above one second for long intervals and subtract the total shortfall for intervals under one second. The same errors emerge in all twelve files.

## Where does the difference come from?

Cell 4 formation contains one interval of 117,636.234 seconds. Its excess of 117,635.234 seconds is offset by 1,659.990 seconds across 3,152 short intervals. In the same cell’s HPPC file, 12,742 intervals are shorter than a second and none are longer. The shortest is effectively zero at millisecond resolution.

Preserve the recorded clock and a separate measure of observed time coverage. Report gaps before aligning auxiliary signals or integrating a trace. A large interval contributes to elapsed time without demonstrating what the current did between the bounding observations. The audit excludes dynamic cycles and the differently formatted EIS files.

---

### Data and reproduction

Original secondary analysis of Robinson Medina, Alessio Alberto Lodge, Feye Hoekstra, Steven Wilkins, Damian Cupid, Akzhan Bekzhanov, Dominik Dvorak, Hansjörg Kapeller, Joze Moskon, Igor Mele and Tomaž Katrašnik, [Characterization, ageing and post-mortem dataset of commercial 58Ah prismatic NMC cells](https://doi.org/10.5281/zenodo.25019208), v2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use 3_Characterization.7z and its README_characterization.md. The [record overview](https://zenodo.org/records/25019208) describes three pristine cells, 4, 6 and 15. These calculations describe the released tables and do not generalize to other cells. For the five-column CSV files take the first data row as the time origin. Each subsequent time entry is an increment in seconds. Positive current denotes charge.
