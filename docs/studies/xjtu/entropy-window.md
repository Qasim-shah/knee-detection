# Missing entropy readings can create 719 artificial windows

The XJTU feature tables contain **151 nonfinite values** among 23,297 data rows. Every one is negative infinity in the voltage entropy column of a 2C file. Deleting those rows and sliding a 25-row window across the shortened sequences produces 719 windows with an internal break in the original record.

## Audit before transforming the table

Check every numeric field for a finite value. An empty-cell check alone misses an explicit infinity. All eight 2C files contain affected records, between positions 250 and 356 inclusive across the group. Every other column remains finite in those rows. The five other filename groups have no nonfinite values.

Focus on the 3,120 original 2C rows. Generate overlapping windows with stride one, separately within each cell. A complete window must have all fields finite at every original position. Compare this with discarding the affected rows first and then forming windows of the same size.

| Window length | Original candidates | Complete and contiguous | After deletion | Newly bridged |
|---|---:|---:|---:|---:|
| 1 | 3,120 | 2,969 | 2,969 | 0 |
| 2 | 3,112 | 2,848 | 2,961 | 113 |
| 10 | 3,048 | 2,388 | 2,897 | 509 |
| 25 | 2,928 | 2,058 | 2,777 | 719 |

## Verify the discrepancy without a rolling filter

Keep the original row positions beside every surviving record. For a window of length 25, subtract its first original position from its last. A span of 24 is necessary and sufficient for contiguity because positions are distinct increasing integers. This gives the same 2,058 complete windows as a direct scan of all original candidates.

If a study uses capacity alone, all 2,928 original length-25 windows can remain eligible under the finite-value rule. If it needs every feature, filter on the original grid or carry a gap mask into the analysis. Report counts by file group because the missingness is concentrated.

This check establishes adjacency in the processed files only. It cannot establish physical sampling continuity, explain why entropy is nonfinite or determine how the original authors treated these records.

---

### Data provenance

Independent analysis of Fujin Wang’s [XJTU dataset](https://doi.org/10.5281/zenodo.10963339), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), using the authors’ [55 processed CSV files pinned to cc3cc50](https://github.com/wang-fujin/PINN4SOH/tree/cc3cc5053caf38f04e0665f7f88cb109144d035e/data/XJTU%20data). See [Wang and colleagues’ methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC11109204/). The calculations and tables here are new. Treat each file as a separate trajectory and number the data rows from one, excluding the header. The tables have no explicit physical cycle index. Row positions describe the released export.
