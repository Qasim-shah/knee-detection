# Five indoor–outdoor comparisons reverse when the final cycle is matched

Taking the final continuous number from each scenario makes the indoor series appear higher in six of twelve matched pairs. Evaluate the two series at the last cycle they actually share and the indoor series is higher in eleven pairs. The difference arises from the timing of the comparison.

## Match the support

On each worksheet pair consecutive cases starting with odd case numbers. The odd case is indoor and the following even case is outdoor. Each pair shares the depth and rate labels. Read each series from cycle zero until its first blank.

For each pair compute indoor minus outdoor twice. First use each series’ own last continuous row. Then stop both series at the earlier of the two endpoints. These five pairs switch sign.

| Sheet and case pair | Common last cycle | Own endpoints | Same cycle |
|---|---:|---:|---:|
| BAT-1, 7–8 | 6,000 | −0.281 | +0.321 |
| BAT-2, 1–2 | 2,000 | −0.690 | +2.999 |
| BAT-2, 3–4 | 4,000 | −0.614 | +2.022 |
| BAT-2, 7–8 | 2,700 | −0.493 | +1.095 |
| BAT-2, 11–12 | 1,600 | −1.039 | +2.790 |

## Check more than the last reading

Form the signed difference at each shared cycle. Integrate it by trapezoids and divide by the common cycle span. As a check, split sign-changing segments at zero and subtract the negative area magnitude from the positive area. The average difference agrees in sign with the common endpoint in all twelve pairs.

BAT-1 cases 1 and 2 are the exception to a positive indoor contrast. The mean is −0.521 points and the common endpoint difference is −0.865 points at cycle 7,000. The indoor value is below the outdoor value at 60 shared checks.

A common endpoint removes one source of timing mismatch. The chosen horizon still varies across pairs, and the published environment labels alone do not establish a causal effect.

---

### Data and scope

Original secondary analysis of Ali Eltamaly, [degradation results under different operating conditions](https://doi.org/10.5281/zenodo.20349271), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use both Riyadh sheets in data repository.xlsx. The worksheet’s Cycles column supplies the horizontal coordinate. The reported series begin at 100. Treat them as published scenario curves. The record does not establish independent physical replicates or provide enough detail to validate how the values were generated.
