# The fast-discharge gap widens even when the slower reference moves

In the sodium half-cell example the fast discharge at cycle 213 falls 25.66 mAh/g below a linearly interpolated slow-discharge reference. At cycle 5 the corresponding gap is 10.01 mAh/g. What remains if the trajectory between slow observations is unknown?

## Choose observed anchors

Use the C/20 cycle headings in Figures 9a and 10a and C/5 headings in Figures 9b and 10b. Match discharge amounts to Figure 8 by cycle number, using the half cell and the NaPF6 full cell with EC:PC:DMC + FEC respectively. Check that the first coordinate in the final discharge pair agrees with the capacity table for every selected curve.

The C/5 observation lies three cycles after one C/20 reference and 49 before the next. Weight the earlier capacity by 49/52 and the later one by 3/52. Subtract the observed C/5 capacity from this interpolated estimate. The table gives gaps in mAh/g.

| Fast cycle | Half cell | Full cell |
|---|---:|---:|
| 5 | 10.01 | 6.47 |
| 57 | 14.47 | 7.72 |
| 109 | 18.83 | 8.29 |
| 161 | 22.53 | 8.43 |
| 213 | 25.66 | 8.83 |

## Relax the interpolation assumption

Suppose only that the unobserved slow capacity lies between its two measured anchors. At cycle 5 the half-cell gap could then range from −8.12 to +11.12 mAh/g. At cycle 213 it must lie between +17.35 and +26.17. The later interval lies entirely above the earlier one. For the full cell those intervals overlap, spanning 0.08–6.86 and 3.96–9.13 mAh/g respectively.

Both fast files also show cycle 265. Neither companion slow-curve file contains the next required anchor at 314. Keep that observation outside this comparison. These differences depend on protocol history and the bracketing assumption. They do not isolate the effect of rate from other changes between recordings.

---

### Data and reproducibility

Independent analysis of Sebastian Büchele’s [sodium manganese hexacyanoferrate dataset](https://doi.org/10.5281/zenodo.14359482), Zenodo v1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [record](https://zenodo.org/records/14359482) identifies the associated work by Büchele and colleagues. Use the semicolon-delimited tables named by figure, preserving empty fields and the printed cycle numbers. Capacities are in mAh/g. These are individual published series without a population uncertainty estimate.
