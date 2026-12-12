# Two similar charge totals hide a 2.58-fold difference in normalization mass

On program line 6, two Basytec half-cell files report charge magnitudes of 6.288 and 6.411 mAh. The corresponding specific magnitudes are 133.49 and 351.45 Ah/kg. The ratio of the latter values reflects both the electrical measurements and two very different normalization factors.

## Recover the divisor without reading a settings file

Use the DLR POCV text tables dated November 25, 2022 and January 31, 2023. Treat the unqualified Ah-Step and Ah-Set columns as ampere-hours. Divide each nonzero Ah-Step by its paired value in Ah-Step[Ah/kg]. The signs cancel. Multiply by one million to express the implied denominator in milligrams.

Take the median within each file, then freeze that value. Test it on the other column pair by multiplying Ah-Set by one million and dividing by the estimated milligrams. Compare the prediction with Ah-Set[Ah/kg] on every row, including zeros.

| File | Nonzero step ratios | Implied mg | Nonzero set ratios | Largest error after swapping masses, Ah/kg |
|---|---:|---:|---:|---:|
| LiLNMO | 16,118 | 47.104 | 17,848 | 211.24 |
| LiGr | 37,899 | 18.240 | 39,168 | 215.36 |

The correct file-specific factors reproduce the set column to within 0.000000000001 Ah/kg. Exchanging them yields the large discrepancies in the last column. The implied mass ratio is 47.104/18.240, approximately 2.58.

## Apply the check during import

Carry the denominator with the measurement when combining tables. At the end of line 6 in LiGr, for example, multiplying 351.45454 Ah/kg by 18.240 mg and dividing by 1,000 returns 6.41053 mAh in magnitude. The two files run line 6 in opposite directions, so a signed comparison would answer a different question.

This reconstruction identifies a numerical scaling convention. The step and set columns may share the same underlying configuration. Their agreement does not independently verify a weighed mass, material composition or the intended physical interpretation of the divisor.

---

### Data and attribution

Original secondary analysis of Simon Clark, Julian Tolchard, Dennis Kopljar, Christina Schmitt and Elias Barbers, [Battery Datasets for Testing Data Pipelines and Workflow Automation](https://doi.org/10.5281/zenodo.18986774), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The authors intentionally included some problematic exports. The calculations here measure consequences for specific files. They do not characterize other instruments or software versions.
