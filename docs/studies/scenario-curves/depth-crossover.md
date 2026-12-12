# Twelve longer cycle counts yield only three clear exposure advantages

At a reported level of 85, all twelve comparisons favor the 50% depth scenario over its 90% counterpart on cycle count. On depth-weighted cycles, seven favor the 90% scenario, three favor 50% and two depend on where the transition sits between recorded checks.

## Compute the break-even ratio

Compare cases 1 and 3, 2 and 4, 5 and 7, 6 and 8, 9 and 11, and 10 and 12 on each sheet. These pairs hold rate and environment labels fixed. Use continuous records from cycle zero through the first value at or below 85. Every series reaches this level before any gap.

Let x be the cycle coordinate for the 90% case and y the coordinate for 50%. The nominal exposures are 0.9x and 0.5y. The shallower scenario needs **y/x greater than 1.8** to have the higher exposure. Estimate each coordinate by linearly interpolating the bracketing values. The table gives y/x.

| Rate | BAT-1 indoor | BAT-1 outdoor | BAT-2 indoor | BAT-2 outdoor |
|---|---:|---:|---:|---:|
| 0.5 C | 1.536 | 1.244 | 1.805 | 2.082 |
| 1 C | 1.464 | 1.496 | 1.728 | 2.083 |
| 2 C | 1.610 | 1.590 | 1.816 | 1.956 |

## Remove the interpolation assumption

For each first qualifying check at cycle A, consider a transition anywhere in the preceding 100-cycle interval. Use the earliest possible y and latest possible x for a lower bound on 0.5y − 0.9x. Reverse them for the upper bound.

The two near-break-even BAT-2 indoor comparisons span −60 to +80 weighted cycles at 0.5 C and −70 to +70 at 2 C. All other signs survive. Every raw cycle-count advantage also survives.

These bounds describe the recorded transition brackets. Unobserved earlier dips remain possible. Depth-weighted cycles are a nominal exposure index and do not incorporate changing capacity, voltage or measured energy delivery.

---

### Data and scope

Original secondary analysis of Ali Eltamaly, [degradation results under different operating conditions](https://doi.org/10.5281/zenodo.20349271), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use both Riyadh sheets in data repository.xlsx. The worksheet’s Cycles column supplies the horizontal coordinate. The reported series begin at 100. Treat them as published scenario curves. The record does not establish independent physical replicates or provide enough detail to validate how the values were generated.
