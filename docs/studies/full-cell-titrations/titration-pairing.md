# Reversing the charge sequence cuts a 371 mAh alignment error to 0.79 mAh

Two branches of a titration can contain the same number of steps while their exceptional step occurs at opposite ends. In the NEXTBMS records the discharge sequence ends with an amount specific to the cell. The charge sequence begins with almost the same amount.

## Select the branch boundaries

In each file use the active runs between low-current runs 3 and 53. There are 25 negative runs followed by 25 positive runs. Stop before the additional small positive-current step following low-current run 53.

For each active run take the magnitude of the sum of current times the recorded intervals divided by 3,600. The first 24 negative runs and last 24 positive runs are each within 0.001 Ah of 58 divided by 24. Compare the two remaining amounts separately.

| Cell | Last discharge Ah | First charge Ah | Largest cumulative gap in file order | Largest gap after reversal |
|---|---:|---:|---:|---:|
| 4 | 2.04526 | 2.04557 | 371.080 mAh | 0.793 mAh |
| 6 | 2.49500 | 2.49534 | 79.023 mAh | 0.814 mAh |
| 15 | 2.24926 | 2.24951 | 167.414 mAh | 1.052 mAh |

## Test the alignment at every boundary

Start both cumulative sums at zero and compare them after every step. For the final column reverse the 25 charge amounts before summation so both lists begin at the same nominal end. As a cross-check, subtract each matched pair of amounts first and then accumulate the differences. The largest absolute differences agree.

Every individual reversed pair differs by less than 1 mAh. That does not guarantee a cumulative error below 1 mAh, as cell 15 demonstrates. When comparing voltages, reverse the associated positions consistently and retain the actual cumulative coordinates. The close agreement of charge amounts alone cannot show that relaxation, temperature or electrode states match across branches.

---

### Data and reproduction

Original secondary analysis of Robinson Medina, Alessio Alberto Lodge, Feye Hoekstra, Steven Wilkins, Damian Cupid, Akzhan Bekzhanov, Dominik Dvorak, Hansjörg Kapeller, Joze Moskon, Igor Mele and Tomaž Katrašnik, [Characterization, ageing and post-mortem dataset of commercial 58Ah prismatic NMC cells](https://doi.org/10.5281/zenodo.25019208), v2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use 3_Characterization.7z and its README_characterization.md. The [record overview](https://zenodo.org/records/25019208) describes three pristine cells, 4, 6 and 15. These calculations describe the released tables and do not generalize to other cells. For the five-column CSV files take the first data row as the time origin. Each subsequent time entry is an increment in seconds. Positive current denotes charge. Group consecutive readings by current above +0.1 A, below −0.1 A or inside that band. Assign each elapsed interval to the reading at its right endpoint, with zero duration for the first row. Use the 2-GITT files and number the 54 low-current runs starting at one, including the initial low-current run.
