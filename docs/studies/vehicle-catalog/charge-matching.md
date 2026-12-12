# Forty-nine charging profiles yield only three exact AC–DC matches

The EVTEC station has 25 AC and 24 DC listings for the unidirectional arbitrary profile. Matching by vehicle model and identical starting percentage, with no reuse, gives just three pairs across two models. A tolerance of five percentage points gives 18 pairs across seven models.

## Define the pairing objective

Select measurement type ts_unidir_arbitrary_1 at EVTEC. Group by car_name. Within each group, a pair uses one AC and one DC listing. Give a pair cost equal to the absolute difference in start_soc_percent. Set a maximum admissible cost, maximize the number of pairs, then minimize the total cost among maximum-size solutions.

Sort the two lists of starting percentages separately. For each pair of prefixes compare three possibilities. Drop the last AC entry, drop the last DC entry, or match them if admissible and add their cost to the result on the two shorter prefixes. Empty prefixes give zero matches. Keep the result with more matches and use lower cost to break ties.

| Maximum difference, points | Pairs | Models | Minimum summed difference, points |
|---:|---:|---:|---:|
| 0 | 3 | 2 | 0 |
| 2 | 9 | 5 | 8 |
| 5 | 18 | 7 | 42 |
| 10 | 19 | 7 | 51 |
| 100 | 23 | 8 | 192 |

As a separate check, enumerate assignments that allow each AC entry to remain unused or take any unused admissible DC partner, without enforcing order. This produces the same counts and costs in all eight groups at every tolerance.

## Decide what the extra pairs buy

Relaxing five points to ten adds just one pair and no new model. Removing the constraint entirely includes the eighth model but increases total mismatch almost fourfold relative to ten points.

A starting percentage is only one condition. Partner choices need further review for timing and protocol details before comparing charging outcomes. The result bounds how many nonreused pairs this catalog can supply under a stated rule.

---

### Source and scope

Original analysis of the measurement catalog in Marcel Esser, Alfio Spina and Christian Rehtanz, [Bidirectional and Unidirectional Charging Profiles of Electric Vehicles](https://doi.org/10.5281/zenodo.14065331), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use the semicolon-delimited measurements.csv. One row is one laboratory measurement listing, with no assumption of independent vehicles or real-world usage frequencies. These calculations use catalog fields only.
