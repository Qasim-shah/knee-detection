# Six hours of temperature recover three cell labels. A seventh hour breaks the match

Can the shape of a discharge temperature record identify the same cell at a later checkup? I hid the cell letters on three later traces and tried every one-to-one pairing with the initial traces. Two transformations recover all three matches after six hours. Both fail after seven hours under the same scoring rule.

## Turn the question into six competing assignments

Start the clock at the first row of each discharge. Average the temperature readings in consecutive 900-second windows including the left edge and excluding the right. Use only complete windows. All six records extend past seven hours.

Compare a later profile with an initial one using the root mean square difference in °C. Repeat after centering each profile on its own mean over the comparison period, then separately using consecutive changes in the original window means. For the centered comparison, the population standard deviation of the pairwise differences gives the same distance.

Sum the three distances in each permutation. Read the letters in order of later cells A, D and F. For example, AFD assigns later D to initial F and later F to initial D. The filenames establish ADF as correct.

| Seven-hour comparison | Lowest sum, °C | Winning order | Correct order’s sum, °C | Correct rank of six |
|---|---:|---|---:|---:|
| Original readings averaged by window | 2.04183 | AFD | 2.80628 | 3 |
| Centered profiles | 0.91855 | FDA | 0.92305 | 4 |
| Consecutive changes | 0.22431 | AFD | 0.22500 | 2 |

## Check the apparent success

Repeat for every whole-hour duration from two through six. The original levels always favor AFD. Both transformations favor ADF every time. These nested prefixes share readings and cannot be treated as five independent validations.

In the seven-hour change comparison, the winning margin is only 0.00069 °C in the sum. Summing **squared** distances instead restores the correct match. That sensitivity makes the best score a weak basis for repairing missing identifiers.

These three cells provide a counterexample to assuming that a longer recording improves identification. Conditions shared across tests and temperature drift may contribute. The comparison cannot separate either effect from changes in the cells. Keep the original identifiers with each trace during export.

---

### Data and reproducibility

This is an independent secondary analysis of the [Imperial College 21700 cycling dataset](https://doi.org/10.5281/zenodo.10637534) by Niall Kirkaldy, Mohammad Amin Samieian, Gregory Offer, Monica Marinescu and Yatish Patel, version 1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [experiment descriptions](https://zenodo.org/records/10637534) and [original paper](https://doi.org/10.1016/j.jpowsour.2024.234185). Calculations and tables here are new. Cell letters are local to an experiment. Use Experiment 5, Processed Timeseries Data → 0.1C Voltage Curves for A, D and F at reference tests RPT0 and RPT15. These are the first lettered cells at the 10, 25 and 40 °C ageing labels respectively in experiment_metadata.xlsx. Each label here has one selected cell.
