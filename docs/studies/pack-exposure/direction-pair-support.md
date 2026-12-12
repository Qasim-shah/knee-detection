# Three middle resistance fields agree in direction on every comparable entry

A typical difference near 5% appears in four of the resistance fields in HPPC_Cell.mat. One of them contains 33 exceptions to the ordering seen in the other three. Comparing medians alone would miss that distinction.

## Require the same observations in every comparison

For each pack and each of B1 and B2, pair r_c_1 with r_d_1 at the same matrix row and column. For a given Rdc field keep pairs where both entries are finite. All retained values are positive. Verify exact equality of the sets of pack, branch, row and column keys across the six fields. Each retains 1,797 of 1,836 potential positions.

Write c and d for the paired values. Calculate 200 × (d − c)/(d + c), a signed percentage relative to their mean. This measure changes sign when the two inputs are exchanged.

| Field suffix | d above c | Median difference | Smallest difference |
|---|---:|---:|---:|
| 0_05 | 1,266 | 0.28% | −2.78% |
| 0_1 | 1,578 | 1.33% | −3.27% |
| 2 | 1,797 | 4.96% | +2.23% |
| 5 | 1,797 | 4.94% | +2.03% |
| 10 | 1,797 | 4.94% | +0.88% |
| 18 | 1,764 | 5.11% | −190.04% |

## Keep the extremes visible

For Rdc_18 the largest positive difference also reaches 176.01%. Taking the median within each branch first and then the median across all twelve branches yields 5.12%, close to the pooled result. That agreement gives little warning of the extremes.

The three middle fields have a consistent sign on the retained observations. This conclusion is confined to the available pairs. It does not resolve the omitted positions, explain the extreme values or establish that repeated matrix entries are independent samples.

---

### Source and scope

Independent analysis of Max Naylor Marlow and Billy Wu’s [parallel pack degradation data](https://doi.org/10.5281/zenodo.10207731) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use Cycling_Characterisation.zip, Data folder, packs 1–6 in numerical order. The calculations use the released numeric matrices directly, without assigning temperatures from pack numbers. Results concern six recorded assemblies and do not establish causes.
