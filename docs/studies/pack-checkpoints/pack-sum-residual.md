# The sum of two cell checks overstates every available 2C pack result

Does a pair of individually measured capacities reproduce the pack measurement at the same checkpoint? The sign of the error depends on which capacity series is used. In the slowest series even the direction of disagreement changes across checkpoints.

## Join on pack and checkpoint

Read Pack_Capacity_Loss_Data.mat and Cell_Capacity_Loss_Data.mat. Use closs01C, closs1C and closs2C separately. The first column indexes the checkpoint from 0 through 2,000. In each pack matrix the two remaining columns agree exactly. Keep one. In the corresponding cell matrix retain both.

Subtract the sum of the two individual magnitudes from the single pack magnitude, in the exported capacity scale. Exclude a comparison if either cell value is missing. Check that the checkpoint labels agree before subtracting.

| Rate field | Complete pairs | Positive differences | Mean at 0 | Mean at 2,000 |
|---|---:|---:|---:|---:|
| closs01C | 102 | 61 | +0.05336 | +0.02937 |
| closs1C | 99 | 0 | −0.07897 | −0.09653 |
| closs2C | 102 | 0 | −0.19464 | −0.31042 |

## Check the range before applying a correction

At 2C the differences range from −0.37892 to −0.15089. In the slowest series, pack 1 alone supplies both extremes, +0.09202 at checkpoint zero and −0.14013 at 375. By checkpoint 2,000 all six slow-series differences are positive.

An adjustment calibrated to the mean 2C difference would therefore transfer poorly to the slow series. Retain the measurement level, rate field and checkpoint in any combined capacity table. The comparison cannot assign the discrepancy to wiring, cell balance or a particular endpoint convention. The individual and pack tests are separate measurements.

---

### Source and scope

Independent analysis of Max Naylor Marlow and Billy Wu’s [parallel pack degradation data](https://doi.org/10.5281/zenodo.10207731) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use Cycling_Characterisation.zip, Data folder, packs 1–6 in numerical order. The calculations use the released numeric matrices directly, without assigning temperatures from pack numbers. Results concern six recorded assemblies and do not establish causes.
