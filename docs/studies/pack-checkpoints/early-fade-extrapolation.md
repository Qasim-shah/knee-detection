# Extending the first 500 cycles overstates final loss in all six packs

A straight line through baseline and cycle 500 projects substantially more capacity loss than recorded at cycle 2,000. Extending the line to cycle 1,000 before forecasting helps, but the choice of starting point matters even when the last observation is fixed.

## Freeze the forecast before the endpoint

Use column two of closs01C in Pack_Capacity_Loss_Data.mat. Define L(t) as 100 times one minus the ratio of capacity at t to initial capacity. The baseline-anchored projection at cycle 2,000 is 2,000 × L(t)/t. Calculate it at t = 500 and 1,000. For a third projection use only the slope from 500 to 1,000, giving 3L(1,000) − 2L(500).

Subtract observed L(2,000) from each prediction. Positive errors indicate too much projected loss. Errors are in percentage points.

| Pack | Observed loss | Baseline to 500 | Baseline to 1,000 | 500 to 1,000 |
|---|---:|---:|---:|---:|
| 1 | 5.785% | +5.534 | +1.989 | +0.216 |
| 2 | 11.250% | +8.010 | +3.715 | +1.568 |
| 3 | 8.466% | +7.163 | +3.041 | +0.980 |
| 4 | 6.917% | +4.551 | +1.724 | +0.310 |
| 5 | 8.032% | +7.254 | +2.751 | +0.500 |
| 6 | 7.222% | +6.103 | +2.201 | +0.249 |

## Why the change helps here

Pack 2 loses 4.815 points in the first 500 cycles, followed by increments of 2.668, 1.892 and 1.876. Starting later reduces the influence of that unusually steep opening interval. In pack 5 the final 500-cycle increment is larger than the preceding one, so continued slowing is not guaranteed.

The comparison uses one endpoint shared by all forecast rules. It shows the effect of the fitted interval in these records. Choosing a window for future packs would require a fresh evaluation.

---

### Source and scope

Independent analysis of Max Naylor Marlow and Billy Wu’s [parallel pack degradation data](https://doi.org/10.5281/zenodo.10207731) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use Cycling_Characterisation.zip, Data folder, packs 1–6 in numerical order. The calculations use the released numeric matrices directly, without assigning temperatures from pack numbers. Results concern six recorded assemblies and do not establish causes.
