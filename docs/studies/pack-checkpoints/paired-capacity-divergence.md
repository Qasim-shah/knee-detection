# Two packs near 8% mean cell loss hide opposite branch histories

Packs 3 and 5 finish with average cell losses of about 8%. In pack 3 the second cell entry has lost more than twice as much as the first. In pack 5 the larger loss is on the other side. Averaging across the two columns hides both the magnitude and the direction of the separation.

## Normalize each column independently

Use closs01C in Cell_Capacity_Loss_Data.mat. At each of the 17 checkpoints take 100 times one minus the current value divided by that same column’s initial value. The original discharge values are signed, so the ratio is positive. Preserve the original column order. Compute the absolute difference of the two percentages and find the first recorded difference greater than two percentage points.

| Pack | Loss 1 at 2,000 | Loss 2 at 2,000 | Absolute gap, points | First gap above two |
|---|---:|---:|---:|---:|
| 1 | 5.43% | 5.07% | 0.36 | None |
| 2 | 11.55% | 10.94% | 0.61 | None |
| 3 | 5.24% | 10.78% | 5.55 | 500 |
| 4 | 7.03% | 6.62% | 0.41 | None |
| 5 | 11.46% | 4.69% | 6.76 | 250 |
| 6 | 8.65% | 5.52% | 3.13 | 1,000 |

## A check against confusing divergence with severity

Pack 2 has the largest mean final loss yet its two columns never separate by even one percentage point. For each pack the largest observed absolute difference is at the final checkpoint. This does not require monotonic growth. Pack 1’s gap falls from 0.32 at 250 to 0.19 at 500 before growing again.

Report the pair of losses or the signed gap alongside any average. The two-point cutoff describes this comparison only. Checkpoints 125 apart cannot resolve the exact time of onset.

---

### Source and scope

Independent analysis of Max Naylor Marlow and Billy Wu’s [parallel pack degradation data](https://doi.org/10.5281/zenodo.10207731) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use Cycling_Characterisation.zip, Data folder, packs 1–6 in numerical order. The calculations use the released numeric matrices directly, without assigning temperatures from pack numbers. Results concern six recorded assemblies and do not establish causes.
