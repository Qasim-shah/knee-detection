# How much of the net change occurs across gaps in cycle numbering?

A plot connects consecutive rows even when consecutive cycle numbers are missing. Before interpreting its slope, separate the net change carried by the connecting segments. In pack 4 a single such segment changes the sign of the subtotal.

## Partition the plotted differences

Use cyc_cap from Cycle_Capacity.mat in file order. Take column one as the index and the arithmetic mean of columns two and three as a descriptive ordinate. Preserve zeros. For each adjacent pair subtract the next ordinate from the previous one so a decrease is positive.

Classify an edge as a bridge if its index advances by more than one and as a unit edge if it advances by one. Sum changes by class in the table’s capacity units. The two subtotals must add to the first ordinate minus the last. Divide the bridge subtotal by that endpoint change for the signed share.

| Pack | Edges | Bridges | Bridge loss | Unit loss | Share % | Largest ends | Without largest |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1982 | 15 | 0.24311 | 2.18897 | 9.99613 | 1751 | 0.13191 |
| 2 | 1975 | 15 | -1.40743 | 2.76194 | -103.90608 | 744 | 0.2134 |
| 3 | 1983 | 15 | 0.08927 | 1.79404 | 4.73998 | 1752 | 0.03306 |
| 4 | 1979 | 15 | -3.76044 | 5.18142 | -264.63653 | 1373 | 0.87265 |
| 5 | 1983 | 15 | 0.53392 | 1.30228 | 29.07743 | 377 | 0.44893 |
| 6 | 1982 | 15 | 0.85873 | 0.72884 | 54.09093 | 377 | 0.7358 |

All six records have 15 bridges. Their effects differ sharply. Pack 6 assigns 54.09% of its net change to bridges. In pack 4 the bridge sum is −3.76 against +5.18 on unit steps. This is why the signed share can be negative and its magnitude can exceed 100%.

For a sensitivity check, locate the bridge with the greatest absolute change. The final columns give its ending index and the bridge subtotal with that one contribution omitted. The pack 4 segment ending at 1373 takes the subtotal from +0.873 to −3.760 when included. Pack 2 also changes sign.

These are sums of observed differences. The data do not reveal the path through an unrecorded cycle. Keep the gap markers visible, inspect the values on both sides, and avoid interpreting a large bridge as a measured one-cycle jump.

---

### Data and scope

Max Naylor Marlow and Billy Wu’s [parallel pack study data](https://doi.org/10.5281/zenodo.10207731). Select the six packs in Cycling_Characterisation.zip → Data. Keep pack numbers separate and use only finite paired entries at the stated indices. The results are descriptive. No temperature assignment or operational recommendation follows from the pack number. Original secondary analysis and new tables. Source data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
