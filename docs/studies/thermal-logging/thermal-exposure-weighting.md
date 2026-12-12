# Row fractions understate warm intervals in two thermal logs

In the first natural convection file, 11.82% of mid-can readings for 48X exceed 40. Weight the same indicators by the time each represents and that share rises to 13.02%. A similar gap appears in the second file, even though the proportion above 40 is much smaller. The cut is a numerical example for testing a summary, without a physical limit attached to it.

## Recover a duration from irregular sampling

Verify that the Time column strictly increases. Give each interval half its width at either end. Each interior reading then has a weight equal to half the distance between the following and preceding timestamps. Divide the weighted sum of T4 > 40 by the total elapsed span.

| File | Complete rows | Time step range | Row share | Duration share |
|---|---:|---:|---:|---:|
| Original | 242,565 | 0.819–2.969 | 11.818% | 13.023% |
| MkII | 336,689 | 0.820–2.976 | 1.614% | 1.863% |

Assigning the full interval to the left reading produces the same percentages to three decimals here. This checks sensitivity to the handling of boundary crossings. Neither convention observes the path between samples.

## A ranking changes even without a cutoff

Apply those weights to raw readings. As an independent check, sum interval widths times adjacent averages for T4. The result divided by elapsed time agrees with the weighted mean to within 10⁻⁸.

Compare every pair of the 16 channel means under both definitions. Just one pair reverses in each log. Originally T14 averages 28.1811 and T16 averages 28.1861 by row. Their time means are 28.2935 and 28.2501. In MkII the reversing pair is T9 and T14.

These small differences are useful as regression checks on an importer. They give little basis for ranking physical temperatures without calibration information. Report the sample fraction separately whenever the actual target is time spent above a reference.

---

### Source and scope

Independent analysis of M. Waseem Marzook and James Eaton’s [cylindrical cell benchmark data](https://doi.org/10.5281/zenodo.7385979) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use Thermal.zip, the 48X-VTC6A-NC-Cell-Scale CSV and its MkII counterpart. The ReadMe and ThermConfig put 48X first and VTC6A second. Use all complete 17-field rows, excluding two date footers in MkII. The CSV header leaves units unspecified, so time and temperature use the exported numeric scales.
