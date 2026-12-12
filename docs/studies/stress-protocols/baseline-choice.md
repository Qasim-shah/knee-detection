# A higher baseline can advance a 90% crossing by 1,478 EC

B5 and B7 first fall below 90% of their initial capacities in the same observed interval, 7,680–8,320 equivalent cycles. Measure from each curve’s highest value instead and their intervals separate. B5 now crosses in 5,760–6,400 EC. B7 stays in its original interval.

## Rebuild three labels from each curve

Read the relative capacity column in B1–B8 using the published EC counts. The source already normalizes capacity to the beginning of life, so use 1 as the initial reference. Compare that with the maximum recorded ratio over the full file and with the maximum available through 1,500 EC. The last option fixes a reference before every crossing considered here.

Find the first reading strictly below 0.9 times the chosen reference. If its preceding and current values are u and v, move the fraction (u − 0.9 × reference)/(u − v) through that EC interval. Substitution into the original segment returns the selected threshold in all 24 cases.

| File | EC at maximum | Initial crossing | Full peak crossing | Early peak crossing |
|---|---:|---:|---:|---:|
| B1 | 2,400 | 8,428 | 7,546 | 7,670 |
| B2 | 1,200 | 7,507 | 6,545 | 6,545 |
| B3 | 1,950 | 6,648 | 6,147 | 6,250 |
| B4 | 600 | 5,701 | 5,176 | 5,176 |
| B5 | 1,920 | 7,741 | 6,263 | 6,291 |
| B6 | 2,560 | 11,223 | 10,852 | 10,942 |
| B7 | 1,280 | 7,791 | 7,706 | 7,706 |
| B8 | 1,280 | 5,762 | 5,576 | 5,576 |

B5’s maximum is 1.04371. Measuring a 10% loss from there effectively raises the target to about 0.93934 of its initial capacity. B7’s smaller peak and steep late decline move its estimate by only 85 EC.

The full peak uses information a prospective analyst lacks at 1,500 EC in four files. Publish the reference window beside each target and retain the bounding observations. The apparent precision of the interpolated times comes from the line connecting two checks. The experiment only supplies the endpoints.

---

### Data and interpretation

Original calculations from Natascia Andrenacci and Vincenzo Sglavo, [capacity measurements under different stress conditions](https://doi.org/10.5281/zenodo.20730558), Zenodo, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The archive describes 20 Ah NMC–graphite cells and 0.5 C capacity checks. An equivalent cycle (EC) in this record represents a 20 percentage point charge window. Capacity ratios are relative to the initial measurement. Each protocol has one file, so these comparisons cannot separate protocol effects from individual cell differences.
