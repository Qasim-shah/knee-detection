# The missing second in a 300 Ah discharge

The five published capacity values can be recovered to within **0.0000002 Ah** by treating each selected current reading as one second of discharge. Integrating only the line segments between those same samples produces a systematic shortfall of about **7.777 mAh**. A single endpoint convention explains almost the entire difference.

## Reconstruction from raw data

Open the five temperature-specific capacity CSVs in capacity_hppc_entropy.zip. Discard completely empty separator records. Require a one-second difference between every consecutive pair of retained timestamps. For each file, select current below −5 A. The selected rows form a single contiguous block. Negate the current for positive discharge magnitudes.

Test two accounts of time. First, sum all selected magnitudes and divide by 3,600. Second, average each adjacent pair and sum those averages, again dividing by 3,600. Compare both with LIC_capacity_analysis.csv.

| °C | Selected readings | Published Ah | One second per reading, Ah | Interior trapezoids, Ah |
|---|---:|---:|---:|---:|
| 15 | 38,446 | 299.026479 | 299.026479 | 299.018702 |
| 20 | 38,702 | 301.017604 | 301.017604 | 301.009827 |
| 25 | 38,868 | 302.308724 | 302.308724 | 302.300947 |
| 30 | 39,016 | 303.459843 | 303.459843 | 303.452066 |
| 35 | 39,051 | 303.732067 | 303.732067 | 303.724290 |

## Distinguish the clock from the current

For n readings, the second calculation sums n − 1 intervals. Its difference from the first equals half the first magnitude plus half the last, divided by 3,600. Evaluating that expression independently gives 0.0077768 Ah to seven decimals in every file.

A third approximation replaces every magnitude with the nominal 28 A while keeping n seconds. It falls short by 2.035 to 2.067 mAh. Using the intended rate alone therefore cannot reproduce the published precision.

This establishes a reproducible convention for matching this summary. It cannot reveal the exact acquisition instant of each sample or reconstruct current outside the chosen block. For other recorders verify timing before assigning a full interval to an endpoint.

---

### Source and scope

Robert Gray and Christopher Vagg, University of Bath, [280 Ah prismatic LFP cell, characterisation and aging data](https://doi.org/10.5281/zenodo.20813753), Zenodo v2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This secondary analysis uses the TEMPEST LIC cell record. The calculations and tables here are new. The source contains a single cell, so repeat observations cannot establish between-cell variability.
