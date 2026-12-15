# Which four visits should a compact capacity chart keep?

Keep the first and last points of a ten-visit report and choose two intermediate visits. The choice that gives the smallest worst error for the observed cells can transfer poorly to another cell. For experiment 4, six of eight withheld cells fare worse than under even spacing.

## Design one shared chart per experiment

Restrict all cells to sets 0 through 9. Keep 0 and 9 and try every pair among sets 1 through 8, giving 28 layouts. Between retained visits use straight lines against set number. Score each layout by the largest absolute discrepancy at any original visit of any cell in that experiment. Select the smallest score, preferring the lexicographically earliest pair on a tie.

The even reference keeps 0, 3, 6 and 9. Errors below are percentage points. For the last two columns remove each cell in turn, select a layout on the others and subtract the withheld cell’s even-layout error from its selected-layout error. Count increases above one billionth of a point.

| Experiment | Interior sets | Best error | Even error | Held-out losses | Worst change |
|---|---:|---:|---:|---:|---:|
| 1 | 1 & 2 | 2.19018 | 2.58776 | 5 | 0.79515 |
| 2 | 1 & 4 | 0.46223 | 1.13255 | 0 | -0.44856 |
| 3 | 1 & 6 | 2.68993 | 2.68993 | 3 | 1.50968 |
| 4 | 4 & 7 | 3.05544 | 3.38519 | 6 | 0.5344 |
| 5 | 1 & 4 | 0.88947 | 1.79694 | 0 | -0.27822 |

A common implementation error is choosing an independent layout for each history before taking a maximum. If a single chart template must serve everyone, take the maximum first. The optimized full-group score can never exceed the even score because the 28 options include that reference.

Experiment 2 selects 1 and 4. Even its least favorable withheld change is an improvement of about 0.45 points. Experiment 3 ties the even layout on the complete group, yet its worst withheld change adds 1.51 points. The withheld calculation repeats selection from scratch.

This is retrospective display compression over ten recorded tests. Measurements between those visits remain unknown. An efficient chart layout alone cannot justify reducing data collection.

---

### Data and scope

Niall Kirkaldy, Mohammad Amin Samieian, Gregory Offer, Monica Marinescu and Yatish Patel’s [21700 cycling data, v1](https://doi.org/10.5281/zenodo.10637534). Use Summary Data → Performance Summary in experiments 1–5, keeping cell letters local to each experiment. At each reference test use 100 × C/10 Capacity divided by that cell’s initial C/10 Capacity. Index by Ageing Sets starting at zero. A set has different exposure across experiments. Original secondary analysis and new tables. Source data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
