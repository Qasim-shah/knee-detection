# Removing repeat warnings cuts event recall from eighteen cells to six

A resistance alarm seems to anticipate every observed 80% capacity event within two assessment visits. Collapse consecutive alarms into a single notification and it catches just one third. A continuing signal can begin too early to count as a timely first warning.

## Rebuild the alarm stream

Use even ageing sets, starting at zero, where both C/10 capacity and 0.1-second resistance are reported. Treat each as one visit. Define the event as the first visit at or below 80% of that cell’s starting C/10 capacity. Stop at that visit or at the end of the even-set sequence. Generate alarms strictly before an event, or through the last visit of an event-free file, whenever resistance reaches at least 110% of its first value.

Compare all alarms with the first alarm in each consecutive run. Credit the earliest retained alarm one or two visits before an event. Each event can earn only one hit. Count additional timely alarms as repeats. Count a miss by an alarm as false only with two complete subsequent visits and no matching event. Leave unmatched end-of-record alarms with shorter follow-up unresolved.

| Score | All qualifying visits | First in each run |
|---|---:|---:|
| Alarms | 97 | 33 |
| Events warned out of 18 | 18 | 6 |
| Extra timely warnings | 15 | 0 |
| False alarms | 38 | 23 |
| Unresolved tails | 26 | 4 |
| False alarms per 100 complete windows | 22.75 | 13.77 |

Each column’s four alarm categories sum to its first row. There are 167 possible starting visits with two later visits, found by subtracting two from each of the 40 truncated record lengths and adding. Median lead among hits is two visits in both policies.

A target defined over visits can span different physical exposure across protocols. These are descriptive choices applied to one archive, with no forward validation. Before comparing alert systems, specify whether the score measures a persistent signal or the first notification someone would actually receive.

---

### Data and reproducibility

This is an independent secondary analysis of the [Imperial College 21700 cycling dataset](https://doi.org/10.5281/zenodo.10637534) by Niall Kirkaldy, Mohammad Amin Samieian, Gregory Offer, Monica Marinescu and Yatish Patel, version 1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [experiment descriptions](https://zenodo.org/records/10637534) and [original paper](https://doi.org/10.1016/j.jpowsour.2024.234185). Calculations and tables here are new. Cell letters are local to an experiment. Unless specified, the input is the per-cell CSV under Summary Data → Performance Summary in each experiment archive. The observations are laboratory measurements or published derived quantities, with no synthetic cells added.
