# No single monotone conversion matches all five temperature labels

The numerical column headed Temp (C) in five self-discharge tables ranges from about 381 to 565. A unit conversion might explain the scale. The **order** of the five files presents a separate problem. Even an arbitrary monotone conversion must miss at least one nominal label by 10 °C or more.

## Find an unavoidable error

Select the CSVs labelled 15, 20, 25, 30 and 40 Celsius. Calculate the minimum, median and maximum of the field across each complete table. Sort by the median, leaving the field in its supplied numerical units.

| Nominal °C | Rows | Minimum | Median | Maximum |
|---:|---:|---:|---:|---:|
| 25 | 5,760 | 380.791 | 380.932 | 381.089 |
| 30 | 5,760 | 381.359 | 381.714 | 381.950 |
| 20 | 5,760 | 439.704 | 440.660 | 441.283 |
| 40 | 6,480 | 451.224 | 452.869 | 454.353 |
| 15 | 6,480 | 563.815 | 564.194 | 564.571 |

The ranges are disjoint. Replacing the median by the last hour’s median, or by any single reading from each file, leaves the order unchanged.

An increasing conversion would have to put 40 at or below 15 in the last two rows. Equalizing the estimates at 27.5 still incurs 12.5 °C error on each. A decreasing conversion has to reverse 20 and 40, giving a lower bound of 10 °C.

Both bounds can be attained. In table order, an increasing fit can return 12.5, 17.5, 17.5, 27.5 and 27.5. A decreasing fit can return 35, 35, 30, 30 and 25. These illustrative fits permit ties and minimize maximum error.

Use the filenames as categorical labels when comparing exports. Keep the numerical field separate until its conversion and channel mapping are known. The bounds measure agreement with nominal labels only. They say nothing about actual chamber accuracy or the physical quantity the column encodes.

---

### Data and interpretation

Original secondary analysis of Nawfal Al-Zubaidi R-Smith and Ferry Kienberger’s [self-discharge archive](https://doi.org/10.5281/zenodo.7868367), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [associated study](https://doi.org/10.1016/j.egyr.2023.10.031) for experimental context. Read only the numerical CSV tables in Zenodo.zip. The file labels identify nominal conditions and the channel numbers identify columns. No physical cell identity, thermal calibration or replication of the authors’ fitted parameters is assumed.
