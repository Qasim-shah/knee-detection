# A cycle 250 discrepancy survives two ways of locating the capacity test

Fourteen of the fifteen reported reference capacities in the LIC aging record can be recovered from a simple sum of one-second discharge samples. At cycle 250 the raw sum falls 4.43336 Ah below the summary. An additional long discharge in the same part of the file makes it particularly important to specify the selection rule.

## Recover the test sequence

Group consecutive readings with current from −50 A inclusive to below −1 A. Keep runs longer than 30,000 rows. There are sixteen candidates. Require a low-current run of 900 samples on each side, using absolute current at most 1 A. This leaves fifteen, ordered by time. Sum the negative of current in each one-second record and divide by 3,600 for Ah. Pair the results with the chronological reference rows.

| Completed cycles | Raw sum, Ah | Reported, Ah |
|---|---:|---:|
| 200 | 293.53533 | 293.53533 |
| 250 | 287.30529 | 291.73865 |
| 300 | 287.88085 | 287.88085 |
| 700 | 280.25857 | 280.25857 |

Every other discrepancy is below 0.000001 Ah. The rejected 36,000-row candidate starts at 3,477,395 s and gives 280.00190 Ah. Selecting that earlier run instead does not recover the reported value either. The retained run starts at 3,691,154 s.

## Why the distinction matters

The reported series declines from 250 to 300 cycles. The reconstructed series rises by about 0.576 Ah over the same interval. In the summary itself, dividing capacity by the initial reported capacity reproduces every SoH entry within 10⁻⁹, including cycle 250. That column cannot resolve the disagreement independently.

Keep the published and reconstructed values side by side. The discrepancy may reflect processing or test selection outside these fields. This comparison provides a reproducible question for the data record and no basis for silently overwriting it.

---

### Data and scope

Independent analysis of Robert Gray and Christopher Vagg’s [280 Ah prismatic LFP cell data](https://doi.org/10.5281/zenodo.20813753) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use LIC_aging_data.csv and LIC_aging_analysed.csv in aging.zip. Follow the archive ReadMe for units. Time is in seconds, voltage in V, current in A and the two surface temperatures in °C. The record contains 14 blocks of 50 aging cycles on one cell. All associations are descriptive.
