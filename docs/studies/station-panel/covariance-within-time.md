# The voltage–temperature association changes sign within a timestamp

Across the station panel, voltage and temperature have negative covariance in every directory. At a fixed row, the average spatial covariance has the opposite sign in all three. A pooled scatterplot mixes two comparisons that answer different questions.

## Separate common motion from within-row differences

Pair each position’s voltage and temperature by index. Use population covariance throughout, the mean product minus the product of means. Give every position and every row equal weight within its directory.

First calculate covariance over all pairs. Then at each row average voltage across the 240 positions and do the same for temperature. Take the covariance over time of those two mean signals. Subtract this common term from the pooled value to recover the average within-row covariance.

| Directory | Pooled | Common time term | Within rows |
|---|---:|---:|---:|
| A | −0.0616943 | −0.0618245 | +0.0001302 |
| B | −0.0616008 | −0.0617297 | +0.0001289 |
| C | −0.0085031 | −0.0090278 | +0.0005247 |

## Verify the small residual

The result involves subtracting two similar numbers. As a separate calculation, start with the covariance over time for each position, average those covariances and add the covariance across positions of their time means. That sum reproduces the direct pooled calculation to within 10⁻⁹. The identity follows by adding and subtracting the mean product of the group means.

The positive residual in A is only about 0.21% of the magnitude of its common term. Even in C the negative common motion dominates. A model trained on pooled pairs could therefore learn a direction that fails to describe differences among positions observed together.

The positive averages do not require a positive association at each instant. These are descriptive covariances on the published scales. They do not isolate a temperature effect from load, location, instrument offsets or other shared variation.

---

### Data and reconstruction

Original analysis of Slam Idea’s [energy storage monitoring dataset](https://doi.org/10.5281/zenodo.18471156) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). In BatteryData.zip take the three directories in lexical order as A, B and C. Within each, concatenate each of the 30 groups by increasing sample range in the filenames, verifying contiguous indices starting at zero. Map local columns 1–8 to the eight global positions named in each file. Keep the published scales and row indices. Headers specify neither units nor a clock interval.
