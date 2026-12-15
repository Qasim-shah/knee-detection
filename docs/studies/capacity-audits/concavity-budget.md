# How far must the data move to support continuously accelerating loss?

A shape constraint can force every later slope to be as steeply negative as the last, or steeper. Before accepting such a fit, compute the smallest uniform adjustment that makes nonincreasing slopes possible. In these histories only one of 40 can satisfy that restriction within half a percentage point.

## Construct a certificate from chords

For each set k, draw every line segment joining two observed retentions on opposite sides of k. Evaluate the segments at k by linear interpolation. Define U(k) as the largest of those values and the reading itself. Keep the original endpoints. U is the upper concave envelope on this grid. Check that successive differences of U never increase.

Calculate half the largest vertical gap between U and the readings. The table summarizes this quantity in percentage points.

| Experiment | Cells | Minimum | Median | Maximum | Above 0.5 |
|---|---:|---:|---:|---:|---:|
| 1 | 9 | 0.4584 | 4.16601 | 4.82101 | 8 |
| 2 | 6 | 0.74597 | 1.07738 | 1.28514 | 6 |
| 3 | 9 | 0.53112 | 1.28789 | 4.2039 | 9 |
| 4 | 8 | 0.87236 | 1.76616 | 1.94595 | 8 |
| 5 | 8 | 2.23307 | 2.89686 | 3.86368 | 8 |

Why half? If each reading may move by at most e, the two endpoints defining any chord can lower that chord by at most e. The intervening observation can rise by at most e. A gap greater than 2e therefore makes the restriction impossible.

For the other direction, shift the entire envelope downward by the proposed half-gap. The slopes stay ordered. The shifted values lie within the proposed tolerance at every set, giving an explicit feasible curve. This construction also checks the bound without optimizing a second model.

In experiment 5 even the smallest required adjustment exceeds 2.23 points. A fit advertised as staying within one point while imposing this shape would fail a direct feasibility check.

All values, including the normalized initial value, may move in this calculation. Fixing the baseline exactly would be a different problem. The slope ordering alone allows a positive initial slope and assumes no independent instrument precision.

---

### Data and scope

Niall Kirkaldy, Mohammad Amin Samieian, Gregory Offer, Monica Marinescu and Yatish Patel’s [21700 cycling data, v1](https://doi.org/10.5281/zenodo.10637534). Use Summary Data → Performance Summary in experiments 1–5, keeping cell letters local to each experiment. At each reference test use 100 × C/10 Capacity divided by that cell’s initial C/10 Capacity. Index by Ageing Sets starting at zero. A set has different exposure across experiments. Original secondary analysis and new tables. Source data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
