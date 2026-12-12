# Can one fixed multiplier translate haul trips into equivalent cycles?

Even if each simulation receives its own conversion factor, none of the sixteen trip series can reproduce the recorded equivalent full cycles to within one cycle at every shared observation. Allowing the trip coordinate itself to move by up to one in either direction still leaves at least 1.15 cycles of unavoidable maximum error.

## Recover the paired coordinates

For each chemistry and case, compare the entire capacity sequence in capacity-cycle with the one in capacity-time. The ordered Y columns agree exactly in all sixteen cases. Transfer the integer equivalent-cycle coordinate to the corresponding time row. Join to tripcount-time by exact seconds and keep positive trip counts.

Let n be trips, y be cycles and m the proposed cycles per trip. To keep absolute error within e, each row requires m between (y − e)/n and (y + e)/n. Intersect these bounds across all rows. Bisect e between 0 and 100 for 48 steps to find the smallest feasible error.

| Cases | Best slopes across cases | Minimum achievable maximum error, cycles |
|---|---:|---:|
| LFP large | 0.4700–0.4811 | 2.35–6.75 |
| LFP small | 0.6481–0.6532 | 2.20–3.98 |
| NMC large | 0.4522–0.4569 | 1.61–3.71 |
| NMC small | 0.6467–0.6564 | 2.39–5.62 |

## Prove one failure with two records

LFP case 3 includes 954 cycles at 1,991 trips and 381 at 815 trips. Equalize their opposite residuals by setting m = (954 + 381)/(1,991 + 815). That gives a 6.75-cycle maximum error. Moving m either way makes one residual larger. The full series attains this two-point lower bound.

To allow a trip uncertainty of one, replace the lower-bound denominator by n + 1 and the upper by n − 1, omitting an upper bound at n = 1. The smallest resulting error across all cases is 1.152 cycles in NMC case 1.

Keep both counters for analyses requiring single-cycle resolution. This tests a constant through-origin conversion. It cannot determine the source of the changing relationship.

---

### Simulation source and limits

Independent calculations on Aaron Swift, Jason M. Porter and Alexandra M. Newman’s [heavy-duty vehicle battery simulations](https://doi.org/10.5281/zenodo.15106607), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cases 1–4 are large and 5–8 small. Within each size the cases follow 20 °C at 2 C and C/3, then 40 °C at 2 C and C/3. Workbook columns X and Y carry the coordinate and reported quantity. These are model outputs. They do not establish field performance or operating limits.
