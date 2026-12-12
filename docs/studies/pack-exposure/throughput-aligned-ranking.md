# The lowest capacity loss changes hands at equal throughput

At cycle 2,000 pack 1 has the smallest percentage loss in the 2C capacity table. It also has the lowest cumulative throughput. Compare at 25,000 on the common Ah axis and pack 4 has the smallest estimated loss. Every record spans this comparison point.

## Map one coordinate onto the other

Join Ah_Break.mat to closs2C in Pack_Capacity_Loss_Data.mat by pack and checkpoint. Confirm that the fourth column in Ah_Break equals the sum of the two branch totals within 10⁻⁷. Use the magnitude of the second capacity column and normalize by its initial magnitude.

Find the adjacent checkpoints whose throughputs a and b bracket 25,000. Set w = (25,000 − a)/(b − a). Move that fraction of the way from the earlier to later checkpoint in both cycle count and capacity. Report 100 times one minus the interpolated capacity fraction.

| Pack | Final throughput | Equivalent cycle | Loss at 25,000 | Loss at cycle 2,000 |
|---|---:|---:|---:|---:|
| 1 | 25,978 | 1,908 | 8.40% | 8.76% |
| 2 | 30,871 | 1,590 | 10.45% | 12.27% |
| 3 | 28,845 | 1,703 | 8.99% | 10.29% |
| 4 | 30,823 | 1,590 | 7.63% | 9.28% |
| 5 | 28,490 | 1,728 | 8.98% | 10.14% |
| 6 | 29,150 | 1,688 | 8.20% | 9.55% |

## Interpretation

Pack 1 reaches the reference in the final interval from 1,875 to 2,000. Pack 4 reaches it between 1,500 and 1,625. The two comparisons therefore include different amounts of cycling. Packs 3 and 5 are separated by less than 0.01 percentage point at matched throughput. Interpolation alone makes that small ordering fragile.

A common Ah coordinate controls one aspect of exposure. It leaves time, temperature and the distribution of load between the two branches unconstrained.

---

### Source and scope

Independent analysis of Max Naylor Marlow and Billy Wu’s [parallel pack degradation data](https://doi.org/10.5281/zenodo.10207731) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use Cycling_Characterisation.zip, Data folder, packs 1–6 in numerical order. The calculations use the released numeric matrices directly, without assigning temperatures from pack numbers. Results concern six recorded assemblies and do not establish causes.
