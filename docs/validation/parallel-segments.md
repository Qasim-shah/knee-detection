# A perfect two-line fit with parallel slopes

A fit reports zero squared error and a split at cycle 4. A collaborator calls this a sharp acceleration. Inspect the fitted lines before interpreting the residual score.

## Fit the calibration challenge

Use cycles 0 through 7. All capacities are in mAh. The first record contains a deliberate offset change. The second contains a change of slope.

| Cycle | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Offset | 2000 | 1990 | 1980 | 1970 | 1860 | 1850 | 1840 | 1830 |
| Slope | 2000 | 1990 | 1980 | 1970 | 1960 | 1930 | 1900 | 1870 |

Use independent least-squares lines. A split at k puts cycle k on the right. Compare k = 3 and 4, the candidates in the linked search with eight rows and a minimum segment length of three.

For the offset record, splitting at 3 gives a right-hand slope of −30 and residuals of 40, −40, −20, 0 and 20 mAh. Their squares sum to **4,000 mAh²**. Splitting at 4 fits both sides exactly. The slope record also achieves zero error at 4.

## Compare the lines at a common coordinate

Evaluate each fitted line at cycle 4, extending the left line by one step.

| Record | Left prediction | Right prediction | Right minus left slope |
|---|---:|---:|---:|
| Offset | 1960 mAh | 1860 mAh | 0 mAh/cycle |
| Slope | 1960 mAh | 1960 mAh | −20 mAh/cycle |

The first record has a **100 mAh discontinuity** and unchanged slopes. A continuous hinge cannot reproduce those parallel segments exactly. The second has a continuous join and a threefold increase in loss per cycle.

For a real candidate, retain both slopes and the fitted jump beside the score. Investigate calibration or protocol changes when the jump dominates. These two idealized signatures distinguish geometries. They cannot establish the physical cause of an observed offset.

---

Battery Knee Lab · Synthetic reference case for [piecewise\_knee](https://github.com/Qasim-shah/knee-detection/blob/20598a581599a73e2ccd20c78ca507eb16a91477/src/bkl/knee.py#L14). All values are invented for this check.
