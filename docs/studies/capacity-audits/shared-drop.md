# Does matching temperature explain a shared largest drop?

Two histories can put their biggest drop at the same visit simply because almost everyone does. Before treating coincident events as evidence of a group effect, calculate how much agreement the observed concentration of dates already implies.

## Preserve the observed event counts

Use the first ten reference tests, sets 0 through 9, in each experiment. Assign the largest one-set decrease to its ending set, taking the earliest in an exact tie. Group cells by the ageing temperature in the performance filename. Compare every unordered pair within an experiment.

Matched pairs share a temperature. A hit means the pair selects the same set. Other hits are coincidences between different temperatures. Under a uniform shuffle of the observed event assignments among cells, each matched pair has the same chance of a hit as a random pair from the whole experiment.

| Experiment | Cells | Matched pairs | Matched hits | Other hits | Expected matched | Distinct slots |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 9 | 9 | 7 | 9 | 4 | 3 |
| 2 | 6 | 3 | 3 | 12 | 3 | 1 |
| 3 | 9 | 9 | 4 | 2 | 1.5 | 5 |
| 4 | 8 | 7 | 4 | 11 | 3.75 | 3 |
| 5 | 8 | 7 | 7 | 21 | 7 | 1 |

Compute that chance by dividing total hits by n(n − 1)/2 for n cells, then multiply by the number of matched pairs. As a check, a slot with m assignments contributes m(m − 1)/2 hits. Summing over slots must give matched plus other hits.

In experiment 5 the seven matched pairs agree perfectly, but all 21 remaining pairs agree too. The expected matched count is already seven. In experiment 3 the four matched hits compare with an expectation of only 1.5, because the selected visits occupy five different slots.

A reviewer can use this calculation to decide where a timing comparison carries information. The reference shuffle gives a descriptive expectation. Shared histories make pair counts dependent, and this exercise supplies neither a significance test nor a causal temperature estimate.

---

### Data and scope

Niall Kirkaldy, Mohammad Amin Samieian, Gregory Offer, Monica Marinescu and Yatish Patel’s [21700 cycling data, v1](https://doi.org/10.5281/zenodo.10637534). Use Summary Data → Performance Summary in experiments 1–5, keeping cell letters local to each experiment. At each reference test use 100 × C/10 Capacity divided by that cell’s initial C/10 Capacity. Index by Ageing Sets starting at zero. A set has different exposure across experiments. Original secondary analysis and new tables. Source data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
