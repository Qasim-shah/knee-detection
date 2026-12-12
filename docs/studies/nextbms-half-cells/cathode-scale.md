# A 0.05 mg difference between the cathode sweep instructions and the GITT scale

The half-cell readme gives 35.53 mg of active material for converting the cathode slow sweeps from mAh/g to mAh. The paired capacity columns in the cathode titration file imply 35.58 mg. Using a single conversion across the two sources would hide a small but systematic difference.

## Check the conversion at a known endpoint

In the NMC532 GITT table take the final row of the initial step 2. Absolute_Step_Capacity gives 0.006042427 Ah and Absolute_Gravimetric_Step_Capacity gives 169.826504 mAh/g. The latter times 0.03553 g is 6.033936 mAh. Multiplying by 0.03558 g gives 6.042427 mAh, matching the absolute column.

Repeat on both electrodes. Retain rows with both quantities present and nonzero, with the specific value above 1 mAh/g. Divide the absolute value in mAh by the specific value to obtain grams.

| Electrode | Rows | Readme mass in mg | Implied mass in mg |
|---|---:|---:|---:|
| Graphite | 78,459 | 16.68 | 16.68 |
| NMC532 | 27,317 | 35.53 | 35.58 |

Within each table the spread of implied masses is below 0.000001 mg. Restricting to the 5,766 and 5,638 qualifying nonzero-current rows respectively gives the same result, so repeated values during rests cannot explain the pattern.

## Keep the two uses separate

The final specific capacities in the two cathode slow sweeps are 173.96661 and 173.07193 mAh/g for charge and discharge. Switching the conversion to the GITT scale would add 0.008698 and 0.008654 mAh respectively. These are sensitivity calculations.

For reproducing a slow-sweep figure, retain the stated conversion. For checking the GITT arithmetic, retain the exported absolute column. The numerical discrepancy does not establish which mass was weighed, whether separate samples were used or whether a correction to either file is warranted.

---

### Data and reproduction

Original secondary analysis of Robinson Medina, Alessio Alberto Lodge, Feye Hoekstra, Steven Wilkins, Damian Cupid, Akzhan Bekzhanov, Dominik Dvorak, Hansjörg Kapeller, Joze Moskon, Igor Mele and Tomaž Katrašnik, [Characterization, ageing and post-mortem dataset of commercial 58Ah prismatic NMC cells](https://doi.org/10.5281/zenodo.25019208), v2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [record](https://zenodo.org/records/25019208) and README_half_cell_OCP.md in 2_HalfCell.7z. The graphite and NMC532 half cells use electrodes from a single pristine cell. Preserve the original order of rows with numeric Data Point in each GITT table.
