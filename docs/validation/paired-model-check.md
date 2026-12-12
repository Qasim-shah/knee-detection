# Four paired results, or only two independent comparisons?

A candidate predictor reduces average absolute knee error by 1.25 cycles on four cells. The cells came from two test benches. Before describing the reduction as repeatable, examine how much evidence the four pairs provide under two explicit swapping rules.

## Keep predictions paired

All entries are absolute errors in cycles for the same observed knees. Subtract the candidate error from the incumbent error within each row. Positive values favor the candidate.

| Bench | Cell | Incumbent | Candidate | Difference |
|---|---|---:|---:|---:|
| North | A | 7 | 4 | +3 |
| North | B | 5 | 3 | +2 |
| South | C | 4 | 3 | +1 |
| South | D | 3 | 4 | −1 |

The two error totals are 19 and 14. The observed improvement is five cycles summed over four cells. Keep the same four cells throughout the exercise.

## Swap the model names within cells

Suppose the two model names are interchangeable independently within each pair under the comparison hypothesis. Each swap reverses one difference. There are 16 equally weighted sign assignments to the magnitudes 3, 2, 1 and 1.

The largest possible sum is seven. To reach at least five, the total magnitude assigned a negative sign can be at most one. Only three assignments qualify, all positive or either one of the two unit differences negative. By symmetry, three more give a sum at most −5. Thus **6 of 16** assignments produce an absolute sum at least as large as the observed one.

## Swap only whole benches

If the experiment supports exchanging labels only within a bench as a block, aggregate first. North contributes +5 and South contributes zero. The four joint swaps produce totals of +5, +5, −5 and −5. **All four** reach the observed absolute magnitude. Keep the repeated totals because they represent distinct assignments.

The numerical gain is unchanged. The reference comparison changes radically. Document what could be exchanged in the experiment before choosing a swap rule. Neither calculation establishes interchangeability from the data, and two benches provide very little information about performance on a third.

---

Battery Knee Lab · Synthetic reference case for [evaluate\_predictions](https://github.com/Qasim-shah/knee-detection/blob/20598a581599a73e2ccd20c78ca507eb16a91477/src/bkl/training_pipeline.py#L582). All values are invented for this check.
