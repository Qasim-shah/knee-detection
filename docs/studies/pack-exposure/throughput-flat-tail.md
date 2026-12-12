# Eight unsupported differences shrink a final throughput mean by 80%

A table with 2,000 cumulative values per pack appears to provide a common observation window. In pack 2 only 1,992 corresponding per-cycle entries exist. Differencing the cumulative series and taking its final ten rows brings eight essentially zero changes into the average.

## Reconcile the two tables

In Ah_Throughput.mat take column four of throughput_tot and throughput_tot_cumsum. Verify that both first columns start at one and count upward without gaps. Prepend a zero to the cumulative totals and difference adjacent values. Compare differences with the per-cycle table only where both have a row.

Across all six packs the maximum absolute mismatch on this shared interval is below 6 × 10⁻¹². Mark any difference smaller than 10⁻⁸ in magnitude as numerically flat. All such differences occur beyond the corresponding per-cycle series.

| Pack | Per-cycle rows | Extra flat differences | Final ten from cumulative | Final ten with direct support |
|---|---:|---:|---:|---:|
| 1 | 1,999 | 1 | 9.553 | 10.617 |
| 2 | 1,992 | 8 | 2.874 | 14.375 |
| 3 | 2,000 | 0 | 12.706 | 12.706 |
| 4 | 1,996 | 4 | 8.458 | 14.095 |
| 5 | 2,000 | 0 | 12.633 | 12.633 |
| 6 | 1,999 | 1 | 11.822 | 13.136 |

## Preserve the support boundary

The last supported ten rows place pack 2 highest. Using the common cumulative endpoint places it lowest. Packs 3 and 5 give useful controls because their two windows coincide.

Record the final supported cycle alongside each cumulative total. Use a common earlier cutoff when comparisons require the same cycle indices. A repeated cumulative value can preserve a final total without documenting an additional cycle of zero activity. Nothing in this comparison determines why the series end at different indices.

---

### Source and scope

Independent analysis of Max Naylor Marlow and Billy Wu’s [parallel pack degradation data](https://doi.org/10.5281/zenodo.10207731) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use Cycling_Characterisation.zip, Data folder, packs 1–6 in numerical order. The calculations use the released numeric matrices directly, without assigning temperatures from pack numbers. Results concern six recorded assemblies and do not establish causes.
