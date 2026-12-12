# Three efficiency values in 26,133 rows

A row mean of Efficiency/% in MA-26-1563 gives about 0.0127%. Even keeping only nonzero entries loses one of the three cycle labels. Comparing the field with independent counters shows why an importer needs a separate cycle table.

## Treat a reported ratio as an event

Group each file by cycle number. Take the maximum Q charge/mA.h and maximum Q discharge/mA.h within each group. Calculate 100 times the latter divided by the former. Both counters are positive at their respective peaks. Locate every nonzero value of Efficiency/% and record the corresponding step and current.

| File | Cycle number | Counter ratio, % | Nonzero reports |
|---|---:|---:|---:|
| 1563 | 0 | 82.8802 | 1 |
| 1563 | 1 | 97.6028 | 1 |
| 1563 | 2 | 98.3616 | 0 |
| 1567 | 0 | 81.2393 | 1 |
| 1567 | 1 | 96.5402 | 0 |
| 1567 | 2 | 97.7504 | 0 |

All three reports occur at zero current in Ns step 4. Each agrees with the corresponding ratio to within 0.00001 percentage point. Discarding rest rows first would destroy the entire independent check.

## What to preserve in an export

Averaging the three cycle ratios with equal weight gives 92.9482% for 1563 and 91.8433% for 1567. In the second file averaging the raw field instead returns 0.00682%, while averaging its nonzero entries returns only the first cycle’s 81.2393%.

Store a flag for whether a matching instrument value was found. Keep a reconstructed ratio labeled as such, especially for the final cycle. The two counters can be paired here because the cycle structure is short and explicit. A maximum can include an earlier segment in a different protocol, and this test cannot establish why the other reports are absent.

---

### Source and scope

Independent analysis of Sara Drvarič Talian, Martin Petit, Fabrizio Bernini, Thorben Sieling, Nicole Fleck and Robert Mitchell’s [BatCAT experimental characterization release](https://doi.org/10.5281/zenodo.21040207) (2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use LIB use-case → Full cell characterization → Full_Cells_IFPEN, CSV analysis files. Short numbers in the text identify MA-26 files ending in _1.csv unless otherwise specified. Cell and step labels follow the export. The results concern these records, without extrapolation to a population.
