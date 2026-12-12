# Four missing entries change the interpretation of checkpoint 750

In Cell_Capacity_Loss_Data.mat the closs1C matrix has twelve potential cell observations at each checkpoint. Only eight are present at 750. Their mean magnitude is 4.67520. A simple sensitivity analysis puts the completed mean at 4.69714, with a useful warning about the accuracy of individual reconstructions.

## Locate the gap and keep estimates separate

Use both cell columns from each of six packs. Take absolute values and preserve nonfinite values as missing. The missing entries are both columns in pack 4 and the second cell in packs 5 and 6. Average the magnitudes at checkpoints 625 and 875 within the same pack and cell.

| Missing position | At 625 | At 875 | Midpoint estimate |
|---|---:|---:|---:|
| Pack 4, first | 4.71037 | 4.66667 | 4.68852 |
| Pack 4, second | 4.74685 | 4.70689 | 4.72687 |
| Pack 5, second | 4.82115 | 4.78883 | 4.80499 |
| Pack 6, second | 4.76157 | 4.72579 | 4.74368 |

The mean rises by about 0.02194 on the reported capacity scale because all four estimates exceed the available-case mean.

## Backtest before relying on the midpoint

For every interior observation with both neighbors intact, hide the middle value and repeat the calculation. Across 168 such cases the mean absolute error is 0.00362. Carrying the previous value gives 0.02766, while using the following value gives 0.02510.

The largest midpoint miss, 0.03055, occurs in the first cell of pack 6 at the same checkpoint as the missing second cell. Carrying the previous value happens to miss by only 0.00469 there. Good average performance therefore offers limited assurance about the missing entries themselves. Preserve both means, label the four values as estimates and keep them out of independent validation.

---

### Source and scope

Independent analysis of Max Naylor Marlow and Billy Wu’s [parallel pack degradation data](https://doi.org/10.5281/zenodo.10207731) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use Cycling_Characterisation.zip, Data folder, packs 1–6 in numerical order. The calculations use the released numeric matrices directly, without assigning temperatures from pack numbers. Results concern six recorded assemblies and do not establish causes.
