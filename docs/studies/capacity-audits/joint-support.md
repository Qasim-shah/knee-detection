# Two in-range charge times can form an unfamiliar pair

Before evaluating a predictor on a new group, check whether its feature combinations are represented in training. Testing one column at a time accepts five pairs across these folds that cannot be formed by any weighted average of the training pairs with nonnegative weights summing to one.

## Map two early features

For each file, take separate means of CC charge time and CV charge time over rows 1–20. Keep the native time scales. Hold out each file group in turn. The box accepts a point when each coordinate lies between that training coordinate’s minimum and maximum, including boundaries.

For a stricter test form the training points’ convex hull. Sort the pairs lexicographically. Scan forward for the lower boundary and backward for the upper. Before adding a point, remove the last boundary point while the last two points and the candidate make a clockwise or straight turn. Join the two boundaries without repeating endpoints.

| Withheld | Training | Vertices | Test | In box | In hull | Box only |
|---|---:|---:|---:|---:|---:|---:|
| 2C | 47 | 7 | 8 | 8 | 7 | 1 |
| 3C | 40 | 7 | 15 | 7 | 5 | 2 |
| R2.5 | 47 | 8 | 8 | 8 | 8 | 0 |
| R3 | 47 | 8 | 8 | 8 | 8 | 0 |
| RW | 47 | 8 | 8 | 7 | 7 | 0 |
| Sim_satellite | 47 | 7 | 8 | 8 | 6 | 2 |

For each directed hull edge A to B, compute (Bx − Ax)(Py − Ay) − (By − Ay)(Px − Ax) at candidate P. Accept when every result is at least −0.00000001 in the original coordinate product units. Cross-check by testing membership in the union of triangles formed by triples of hull vertices. All training points must pass.

In 3C, eight files fall outside the box and two more pass the box but miss the hull. In Sim_satellite the box accepts all eight, masking two unsupported combinations.

Store both indicators with prediction errors. A hull failure identifies extrapolation in this feature plane. A pass can still hide large empty regions inside the boundary or a mismatch in any omitted variable.

---

### Data and scope

Fujin Wang’s [XJTU data](https://doi.org/10.5281/zenodo.10963339) and the authors’ [pinned feature export](https://github.com/wang-fujin/PINN4SOH/tree/cc3cc5053caf38f04e0665f7f88cb109144d035e/data/XJTU%20data). Use the CC charge time and CV charge time columns of all 55 CSVs, treating each file as a separate history and its prefix as the group. Number data rows from one. Row distances describe the export, which lacks a physical cycle index. Original secondary analysis and new tables. Source data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
