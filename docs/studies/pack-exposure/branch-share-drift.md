# A whole-run share conceals opposite changes in branch loading

Pack 1 and pack 4 show almost the same aggregate throughput imbalance, around 1.8%. Near the end of their records one pair is almost evenly divided while the other retains a difference above 1.4%. Two further packs diverge much more sharply, in opposite directions.

## Calculate an imbalance from the two branch totals

Read throughput_tot from Ah_Throughput.mat. Use only its own rows. For each interval sum columns two and three separately to obtain A and B. Compute 100 × (A − B)/(A + B). A positive sign means the first branch accounts for more of the recorded throughput. Check that column four equals the sum of columns two and three within 10⁻⁸ on every row.

| Pack | First 100 | Entire series | Last 100 |
|---|---:|---:|---:|
| 1 | +2.82% | +1.79% | +0.27% |
| 2 | −1.23% | −1.21% | −1.19% |
| 3 | −6.52% | −11.43% | −16.31% |
| 4 | +2.11% | +1.87% | +1.43% |
| 5 | +10.98% | +15.44% | +20.15% |
| 6 | +3.34% | +6.04% | +8.98% |

## Check the path between the endpoints

Split packs 3 and 5 into twenty nonoverlapping groups of 100 records. The absolute imbalance increases at every transition in each pack. In pack 3 the first branch is smaller on every individual row. In pack 5 it is larger on every row. Pack 1 shows why a smaller final difference alone cannot establish steady convergence. Its value rises from about 1.18% to 1.24% and then 1.35% in three successive middle blocks.

The ratio weights intervals by throughput and preserves the file’s column ordering. The last windows are relative to each series’ end. They need not represent identical cycles or durations. The table cannot attribute a changing share to a particular degradation mechanism.

---

### Source and scope

Independent analysis of Max Naylor Marlow and Billy Wu’s [parallel pack degradation data](https://doi.org/10.5281/zenodo.10207731) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use Cycling_Characterisation.zip, Data folder, packs 1–6 in numerical order. The calculations use the released numeric matrices directly, without assigning temperatures from pack numbers. Results concern six recorded assemblies and do not establish causes.
