# Three observations are enough to reverse the last slope of a voltage table

In charge group 1650 the final displayed state of charge, 91, contains only three rows. The last of them has the largest adjacent voltage change anywhere in the twelve groups. A lookup using mean voltage falls from state 90 to 91. A median lookup rises. Both calculations use the same rows.

## Locate the boundary event

Within each group calculate absolute voltage changes between consecutive populated rows. Never bridge two columns or groups. Among 67,618 changes the maximum is 0.539164 V, ending at observation 3,034 of C, 1650. The runner-up is 0.044336 V in a different trace, about one twelfth as large.

The three terminal readings are 56.988695, 56.991140 and 56.451976 V. State 90 has 47 readings. Compute a separate summary for each state and subtract the value at 90 from the value at 91. Repeat while temporarily holding out only the final row of state 91.

| Within-state summary | Full difference | Last row withheld |
|---|---:|---:|
| Arithmetic mean | −101.915 mV | +77.399 mV |
| Median | +76.021 mV | +77.244 mV |
| Final reading | −532.679 mV | +6.485 mV |

## Keep evidence of the edge

With the original rows the voltage range at 91 overlaps the ranges at states 87 through 90. With the last row withheld there is no overlap. The median table remains strictly increasing in both cases. The accompanying absolute current also changes, from about 25.899 to 26.306 A. A check of current times voltage shows the magnitude of DC power rises from 1476 to 1485 W.

These observations identify a sensitive endpoint. Without an explicit clock or an event log they cannot establish whether the change represents a transition or an error. Retain the raw endpoint and publish support counts beside the lookup. The held-out calculation shows sensitivity without silently editing the measurement.

---

### Data

Independent calculations from Ana Catarina Foles, [lithium-ion tests at constant levels of power](https://doi.org/10.5281/zenodo.5196334), version 1.0, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Read the semicolon-separated table in five-column groups. C and D in the group label denote charge and discharge. Numeric suffixes identify the source power levels. The supplied CSV has no explicit time column. Observations are weighted by row or by the displayed state of charge as specified.
