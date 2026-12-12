# The highest heat output misses the temperature maximum in three simulations

If the task is to select a small set of rows for reviewing peak internal temperature, ranking by simulated heat dissipation looks promising. In thirteen of sixteen cases the earliest maximum of both columns occurs on the same row. The other three show why the size of a miss and its rank are different questions.

## Compare the two time series

For each chemistry and case, check that the X columns of heat-time and temperature-time agree exactly. Find the earliest maximum of each reported Y series. Rank the heat value at the temperature peak by counting strictly larger heat values and adding one.

Now keep the largest 5% of heat readings, rounding the count up and retaining all ties at the boundary. Measure the full temperature maximum minus the maximum among the selected rows. For a second selection with the same number of rows, use equally spaced row indices including the first and last. Round to the nearest integer, resolving half ties to even.

| Case with different peak rows | Heat rank at hottest row | Single highest heat miss, °C | Top 5% miss, °C | Even spacing miss, °C |
|---|---:|---:|---:|---:|
| LFP 3 | 93 of 835 | 0.6530 | 0.4071 | 0.0998 |
| NMC 1 | 332 of 780 | 0.0392 | 0.0376 | 0.0012 |
| NMC 3 | 2 of 766 | 0.0020 | 0 | 0.0492 |

NMC case 1 places the hottest row much further down the heat ranking than LFP case 3, yet its single-row temperature error is far smaller. Selecting the top heat rows recovers the maximum in fourteen cases. The largest miss with even spacing is 0.5014 °C in LFP case 6, where heat ranking preserves the peak.

Keep each variable’s own extrema when constructing a reduced export. The reference here is the largest value in a sampled simulation table. No method tested here can recover a transient absent from the source rows.

---

### Simulation source and limits

Independent calculations on Aaron Swift, Jason M. Porter and Alexandra M. Newman’s [heavy-duty vehicle battery simulations](https://doi.org/10.5281/zenodo.15106607), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cases 1–4 are large and 5–8 small. Within each size the cases follow 20 °C at 2 C and C/3, then 40 °C at 2 C and C/3. Workbook columns X and Y carry the coordinate and reported quantity. These are model outputs. They do not establish field performance or operating limits.
