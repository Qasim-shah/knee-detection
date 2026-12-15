# Choose one real trace to represent a group under a worst-case error budget

A demonstration needs a single recorded history. Choosing the file closest to the group average sounds natural, but a viewer may care most about the largest departure from any other file. Those criteria select different 3C examples.

## Compare every candidate

Keep the first 120 capacities per file. Define the distance between two traces as the largest absolute same-row difference in mAh. The radius of a candidate is its largest distance to any file in the group.

Compute the pointwise mean trace. First choose the recorded file nearest to that mean under the stated distance. Then search all recorded candidates for the smallest radius. For ties take the first filename in lexicographic order. IDs below are the numbers after the hyphen in each filename. Each radius and bound is in mAh.

| Group | Near mean ID | Radius | Best ID | Best radius | Lower bound |
|---|---:|---:|---:|---:|---:|
| 2C | 2 | 46 | 1 | 42 | 38.5 |
| 3C | 9 | 224 | 15 | 168 | 146.5 |
| R2.5 | 7 | 78 | 7 | 78 | 48 |
| R3 | 2 | 22.05244 | 2 | 22.05244 | 16.748 |
| RW | 6 | 218.41344 | 6 | 218.41344 | 126.37727 |
| Sim_satellite | 4 | 47.2006 | 3 | 40.28179 | 40.25128 |

The 3C file closest to the mean is 9. Its 224 mAh radius falls to 168 if the demonstration uses file 15 instead. A 180 mAh illustration budget would admit the second choice only.

To check the optimum, find the two most distant traces and halve their distance. Any representative has to reach both extremes. The triangle inequality makes this half-distance a lower bound even when synthetic curves are allowed. In Sim_satellite the best recorded file comes within 0.031 mAh of the bound. In RW the gap is over 92 mAh.

A wide gap has a practical interpretation. A pointwise midpoint of the upper and lower envelopes reaches the bound mathematically, but it may splice together behavior that no cell exhibits. Label such a plot as an envelope summary. This search retains real examples and makes the price of that restriction visible.

---

### Data and scope

Fujin Wang’s [XJTU data](https://doi.org/10.5281/zenodo.10963339) and the authors’ [pinned feature export](https://github.com/wang-fujin/PINN4SOH/tree/cc3cc5053caf38f04e0665f7f88cb109144d035e/data/XJTU%20data). Use the capacity column of all 55 CSVs, treating each file as a separate history and its prefix as the group. Number data rows from one. Row distances describe the export, which lacks a physical cycle index. Capacity is read in Ah. Original secondary analysis and new tables. Source data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
