# A voltage filter keeps 78% of pulse pairs and almost none of the edges

Consider a pipeline that keeps a pulse pair only when both final voltages fall between 1.5 and 3.9 V inclusive. The interval comes from the voltage limits described in the source record. Applying it to five-second endpoints is a hypothetical cleaning rule. Its overall acceptance rate of 77.9% gives little warning that the resulting sample barely covers the ends of the schedule.

## Construct the coverage table

Use bat1 and bat3 at the −5 °C label and all four batteries at 25 °C. Count sweeps from one at each step 14. Pair negative steps 14, 19, …, 69 with the positive step two numbers later within that sweep. Require both durations within 0.01 s of five seconds and the expected current signs. The final partial cold bat1 sweep has eight complete pairs. Never fill in an absent partner.

| Position or magnitude | Accepted | Available | Acceptance |
|---|---:|---:|---:|
| Sweeps 1 and 11 | 5 | 140 | 3.6% |
| Sweeps 2 through 10 | 609 | 648 | 94.0% |
| Lowest magnitude only | 59 | 66 | 89.4% |
| Highest magnitude only | 47 | 65 | 72.3% |

The last two rows are a separate view by magnitude. Each pair is counted once in the first two rows together. As an independent tally, 76 negative-pulse endpoints fall below the interval and 98 positive-pulse endpoints exceed it. Their sum exactly accounts for the 174 rejected pairs. Seventeen of the low readings are negative voltages.

## Report exclusions alongside the fit

In the two warm 10 Ah files every one of the 216 middle pairs survives. Only two of their 48 edge pairs survive. A small residual on a filtered test set could therefore say very little about the most extreme positions.

Keep original readings and flag suspect endpoints for source review. This audit measures loss of coverage under a rule. It does not determine whether individual excursions reflect acquisition issues, transient behavior or some other cause.

---

### Source and scope

Independent analysis of Shuquan Wang, Feng Gao, Hao Tian, Yusen Zhang and Wenjia Pan’s [sodium-ion pulse data](https://doi.org/10.5281/zenodo.13836819) (2024, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)), associated with their [state-of-charge study](https://doi.org/10.1016/j.est.2024.112571). File labels identify the source exports. These checks concern the data and do not evaluate the published model.
