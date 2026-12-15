# Which pack leads for every weighting of two capacity tests?

A dashboard lets the reader slide between two reference tests. The highest-scoring pack might change even though no measurements change. This calculation identifies every potential ranking switch, including crossings too narrow to show on a coarse slider.

## Solve where scores tie

Use Pack_Capacity_Loss_Data.mat at the five listed checkpoints. For each pack take A and B as magnitudes of the second-column closs01C and closs2C readings respectively. For a weight w between zero and one score the pack as A + w(B − A). Higher capacity gets the higher rank.

For two packs with endpoints (A,B) and (C,D), divide C − A by (B − A) − (D − C). Skip parallel lines and keep only roots strictly inside the interval. Combine the distinct roots with zero and one. Rank all packs at the midpoint of each successive interval. Credit that interval’s width to the leader. In the final column each pack number is followed by its total width.

| Checkpoint | Interior switches | Leader at 0 | Leader at 1 | Pack number and leading width |
|---|---:|---:|---:|---:|
| 0 | 2 | 1 | 5 | 1 0.328, 5 0.672 |
| 500 | 0 | 1 | 1 | 1 1.000 |
| 1000 | 1 | 1 | 1 | 1 1.000 |
| 1500 | 2 | 1 | 1 | 1 1.000 |
| 2000 | 2 | 1 | 1 | 1 1.000 |

At baseline there are two distinct interior crossing weights. Pack 1 leads for about 32.8% of the weight range and pack 5 for the remaining 67.2%. At 2,000 there are also two crossings, but both leave the leading position unchanged.

A line pair cannot exchange order inside a root-free interval. As checks, rank the packs again one quarter of the way into each interval and verify that all credited widths add to one. Here the checkpoint 500 ordering is invariant throughout. Isolated ties at boundaries receive no width.

The leading width describes a range of preferences, without assuming how users actually choose a weight. This is a score made from two reported capacities. It makes no prediction about a physical test performed at an intermediate rate.

---

### Data and scope

Max Naylor Marlow and Billy Wu’s [parallel pack study data](https://doi.org/10.5281/zenodo.10207731). Select the six packs in Cycling_Characterisation.zip → Data. Keep pack numbers separate and use only finite paired entries at the stated indices. The results are descriptive. No temperature assignment or operational recommendation follows from the pack number. Original secondary analysis and new tables. Source data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
