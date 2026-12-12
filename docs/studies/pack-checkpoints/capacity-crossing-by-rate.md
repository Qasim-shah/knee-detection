# A 95% capacity crossing moves by more than 600 cycles in one pack

The first pack reaches 95% of its own initial capacity at widely different checkpoints in three rate series. The second pack appears to reach the threshold at the same checkpoint in all three. Interpolating within the brackets shows a smaller spread in the opposite direction for the second pack.

## Calculate a separate baseline per series

Use Pack_Capacity_Loss_Data.mat. In each pack take the magnitude in column two and divide by its value at cycle zero, independently for each rate. Verify that checkpoints advance in steps of 125. Find adjacent readings a above 0.95 and b at or below it. There is exactly one such downward crossing in each of the 18 series.

Add 125 × (a − 0.95)/(a − b) to the earlier cycle number. The table gives the resulting linear estimates rounded to the nearest cycle.

| Pack | closs01C | closs1C | closs2C |
|---|---:|---:|---:|
| 1 | 1,672 | 1,212 | 1,059 |
| 2 | 525 | 563 | 583 |
| 3 | 739 | 778 | 756 |
| 4 | 1,246 | 1,033 | 949 |
| 5 | 919 | 835 | 794 |
| 6 | 1,126 | 979 | 911 |

## What the data establish without interpolation

For pack 1 the first observed values at or below 95% occur at 1,750, 1,250 and 1,125 respectively. The first and last brackets are disjoint. The interpolated separation of about 612 cycles is consequently consistent with a change visible even at checkpoint resolution.

For pack 2 all three first observations occur at 625. The estimated 58-cycle spread lies inside a single shared interval. Ranking those three crossing times would depend on the straight-line assumption. Report the brackets as well as point estimates. The threshold is a comparison device and does not define a physical end of life.

---

### Source and scope

Independent analysis of Max Naylor Marlow and Billy Wu’s [parallel pack degradation data](https://doi.org/10.5281/zenodo.10207731) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use Cycling_Characterisation.zip, Data folder, packs 1–6 in numerical order. The calculations use the released numeric matrices directly, without assigning temperatures from pack numbers. Results concern six recorded assemblies and do not establish causes.
