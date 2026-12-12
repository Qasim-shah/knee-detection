# A thousandfold time correction leaves fourteen seconds unexplained

The source catalog flags the duration unit in the FZJ Digatron HPPC export. Its program counter advances by 47,811,368 units between the first and last rows. Interpreting those units as milliseconds brings the span close to the timestamp difference, yet the two clocks still differ by **14.242 seconds**. Does that difference affect integrated charge?

## Test the clocks separately

Use all 47,927 data rows in file order. Difference the UTC timestamps and the Program Duration column separately. Work with differences to remove the initial 640 counter units. Both time sequences have one zero increment and no negative increments.

| Adjacent intervals, one-based | Timestamp span, s | Program span after scaling, s |
|---|---:|---:|
| 1–12,000 | 11,994.260 | 11,994.007 |
| 12,001–24,000 | 11,973.720 | 11,970.004 |
| 24,001–36,000 | 11,959.880 | 11,953.999 |
| 36,001–47,926 | 11,897.750 | 11,893.358 |

The total timestamp span is 47,825.610 seconds. The median absolute disagreement between paired interval lengths is only 0.003 seconds, with a maximum of 0.605. A small typical discrepancy can accumulate across many intervals.

## Check against an ampere-hour field

Average adjacent signed Current readings, multiply by the interval seconds, sum and divide by 3,600. Taking the program heading literally produces −2,116.752 Ah. Scaling the program increments by 1/1,000 produces −2.116752 Ah. Using timestamps instead gives −2.117145 Ah.

The change in AhAccu is −2.116593 Ah. The scaled program result differs by −0.159 mAh, compared with about −0.552 mAh for timestamps. The charge comparison supports the scale independently of the elapsed-time ratio.

Preserve both clocks when importing this fixture. The accumulated-charge field may use the same internal clock as the program counter. Agreement with that field tests accounting consistency and does not establish which clock better represents physical elapsed time.

---

### Data and attribution

Original secondary analysis of Simon Clark, Julian Tolchard, Dennis Kopljar, Christina Schmitt and Elias Barbers, [Battery Datasets for Testing Data Pipelines and Workflow Automation](https://doi.org/10.5281/zenodo.18986774), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The authors intentionally included some problematic exports. The calculations here measure consequences for specific files. They do not characterize other instruments or software versions.
