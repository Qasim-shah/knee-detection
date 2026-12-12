# A charge and its next discharge have different cycle labels

In the first LG M50 validation record, matching charge and discharge totals by equal Cycle C labels gives an initial ratio of 2.31%. Following the actual event order gives 99.10%. The equal-label join silently uses an earlier short discharge and omits the final full one.

## Reconstruct the event order

Use the state field Md. Collect consecutive C rows into one charge, including both charging steps. Use the final Capacity value in Ah for that event. Apply the same rule to D runs. Ignore intervening other states when pairing events, while preserving their order.

Every file starts with a discharge and then alternates four charges and four more discharges. Charge j is recorded after the discharge labelled j and before the discharge labelled j + 1. The charge label runs from 1 through 4. The discharge labels run from 1 through 5.

For each charge, divide the next discharge’s final Ah by that charge’s final Ah and multiply by 100. A separate pass matching Cycle C labels with an offset of one gives identical results.

| Cell | First equal-label ratio | First chronological ratio | Second | Third | Fourth |
|---|---:|---:|---:|---:|---:|
| 02 | 2.31% | 99.10% | 98.22% | 99.90% | 99.68% |
| 03 | 2.28% | 99.08% | 98.14% | 100.05% | 99.83% |
| 04 | 2.43% | 99.10% | 98.32% | 99.84% | 99.65% |

For cell 02 the first charge ends at 5.04322 Ah. The earlier short discharge contains only 0.116286 Ah. The following one contains 4.99776 Ah.

## Keep the unmatched event

Retain the opening discharge as a separate event with no observed preceding charge. A value slightly above 100% in the third chronological column for cell 03 remains visible for review. These ratios compare recorded step totals across different test conditions. They do not establish intrinsic Coulombic efficiency or the origin of a small mismatch.

---

### Data and scope

Original secondary analysis of Chang-Hui Chen, Ferran Brosa Planella, Kieran O’Regan, Dominika Gastol, W. Dhammika Widanage and Emma Kendrick, [LG M50 validation experiments](https://doi.org/10.5281/zenodo.4032561), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [associated paper](https://doi.org/10.1149/1945-7111/ab9050). Use cells 02–04 and the recorded order in each file. All three files follow the same rate sequence. These observations cannot isolate a causal rate effect from test history.
