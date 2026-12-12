# Scaling by starting capacity changes a 38 Ah transfer error to 0.10 Ah

In the NMC haul simulations, the first half of large case 4 gives a fitted loss of 0.2160 Ah per nanometer of simulated SEI growth. Transferring that number directly to small case 8 misses the later capacity loss by as much as 38.30 Ah. Scaling by the ratio of starting capacities reduces the largest miss to 0.096 Ah.

## Freeze an early relationship

Within each case intersect the exact timestamps in capacity-time and seithickness-time. Subtract the first thickness from each thickness to get growth x in nm. Subtract each capacity from its initial value to get loss y in Ah.

Remove the baseline and fit a line through zero on the first half of the remaining points, rounding the count down. The slope is the sum of xy divided by the sum of x². Check that the sum of x times the fitted residual is zero to numerical precision. Keep the later points for testing.

Match each large case with the small case four positions later. Test the large-case slope unchanged and multiplied by initial small Ah divided by initial large Ah. Score the largest absolute error on the later small-case observations.

| Large to small | LFP unchanged, Ah | LFP scaled, Ah | NMC unchanged, Ah | NMC scaled, Ah |
|---|---:|---:|---:|---:|
| 1 to 5 | 21.274 | 0.161 | 12.322 | 0.063 |
| 2 to 6 | 22.290 | 1.503 | 17.239 | 0.075 |
| 3 to 7 | 35.323 | 0.344 | 30.745 | 0.093 |
| 4 to 8 | 35.025 | 0.958 | 38.301 | 0.096 |

The scaling helps every transfer. It still misses by up to 1.503 Ah in LFP case 6, where fitting on that case’s own first half reduces the maximum to 0.932 Ah.

This is a consistency test between two outputs of a simulation. It requires the later thickness trajectory as input. The agreement cannot establish a mechanism from independent observations or forecast a field battery’s capacity from time alone.

---

### Simulation source and limits

Independent calculations on Aaron Swift, Jason M. Porter and Alexandra M. Newman’s [heavy-duty vehicle battery simulations](https://doi.org/10.5281/zenodo.15106607), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cases 1–4 are large and 5–8 small. Within each size the cases follow 20 °C at 2 C and C/3, then 40 °C at 2 C and C/3. Workbook columns X and Y carry the coordinate and reported quantity. These are model outputs. They do not establish field performance or operating limits.
