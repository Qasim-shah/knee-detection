# Peak temperature above ambient depends on which row you keep

A summary table with the maximum mid-can reading and maximum ambient reading discards the timing of each peak. Their difference is a lower bound on the maximum concurrent excess. In four complete cell traces the bound misses by 0.20 to 0.32 on the reported temperature scale.

## Three summaries of the same columns

Within each log use T4 and T8 for 48X, T12 and T16 for VTC6A. Let x be mid-can temperature and y the corresponding ambient reading. Find the first row s attaining the largest x. Compare the difference of separate maxima, the excess at s, and the maximum of x minus y formed on every row.

| File and cell | Separate maxima | At mid-can peak | Largest concurrent excess |
|---|---:|---:|---:|
| Original 48X | 17.33 | 17.53 | 17.63 |
| Original VTC6A | 17.75 | 18.07 | 18.07 |
| MkII 48X | 12.89 | 13.07 | 13.09 |
| MkII VTC6A | 20.12 | 20.34 | 20.34 |

The order is guaranteed for complete paired data. Replacing y at s with the largest y can only reduce the difference or leave it unchanged. Searching all rows for the greatest excess cannot do worse than choosing s.

## Recover the event itself

In the original 48X log the first maximum mid-can reading is 57.96 at time 195504.400. The first largest excess occurs much earlier at 187176.096, when the readings are 57.87 and 40.24. A dashboard that retains just the hottest row loses that earlier event. For original VTC6A the largest excess and the mid-can maximum coincide, so the shortcut sometimes works.

Keep both channel values and the timestamp of the paired maximum. The bound assumes a shared set of valid rows and a meaningful ambient reference. It cannot correct for sensor lag, sampling gaps or differences between the local and surrounding air.

---

### Source and scope

Independent analysis of M. Waseem Marzook and James Eaton’s [cylindrical cell benchmark data](https://doi.org/10.5281/zenodo.7385979) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use Thermal.zip, the 48X-VTC6A-NC-Cell-Scale CSV and its MkII counterpart. The ReadMe and ThermConfig put 48X first and VTC6A second. Use all complete 17-field rows, excluding two date footers in MkII. The CSV header leaves units unspecified, so time and temperature use the exported numeric scales.
