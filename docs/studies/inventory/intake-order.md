# How much does file order matter when auditing 36 cells?

Taking 36 consecutive rows from the CERBEA table gives a root mean squared error of **288.13 mAh** when estimating the full inventory mean. Taking every tenth row from a randomly chosen starting offset gives **57.29 mAh**. Both designs recover the true mean when averaged over every possible start.

## Identify the structure in the file

Retain all 360 measured capacities, including rows with no rating. Their mean is 1,882.414 mAh. Of the 359 consecutive pairs, 276 have identical brand and model labels, counting repeated placeholder labels as labels. Under a uniformly random ordering the expected number is 24.14. To check that expectation, sum n times (n − 1) over brand–model groups of size n and divide by 360.

## Enumerate three sampling designs

For a sample of k cells, compare the following estimates in the original row order.

- Take k consecutive rows, wrapping at the end of the file. Evaluate all 360 starting positions.
- Set the stride to 360/k rows. Take one row per stride, using each possible starting offset once.
- For a simple random sample without replacement, use the exact standard error. Multiply the sample standard deviation of all 360 values, calculated with divisor 359, by the square root of (1 − k/360) / k.

For each enumerated design, average squared differences from the true inventory mean over possible starts and take the square root.

| Sample size | Consecutive mAh | Systematic mAh | Simple random mAh |
|---|---:|---:|---:|
| 18 | 319.03 | 115.23 | 118.32 |
| 36 | 288.13 | 57.29 | 81.43 |
| 60 | 259.62 | 35.67 | 60.70 |

At size 36 the consecutive estimates range from 1,433.50 to 2,531.31 mAh. The systematic range is 1,786.50 to 1,988.92 mAh. Averaging every possible estimate from either design reproduces the full mean, an independent check on the start and wrap rules.

The precision advantage belongs to this ordering. Regularly recurring record types could instead align with the sampling interval. Recheck the order before transferring a systematic design to another archive.

---

### Data and scope

Secondary analysis of Daniel Hernández de la Iglesia, Carlos Chinchilla Corbacho, Jorge Zakour Dib, Vidal Alonso Secades and Alfonso José López-Rivero, [CERBEA 18650 cell characterization data](https://doi.org/10.5281/zenodo.14878726), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use Data_cells.csv, parsed as quoted CSV with decimal commas. The calculations and tables are original. These are cross-sectional measurements of recycled cells. The analysis concerns reporting and model evaluation only. It provides no assessment of whether any cell can be used safely.
