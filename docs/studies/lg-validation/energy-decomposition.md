# Most of the energy difference appears in mean voltage

Across three LG M50 validation files, the final high-rate discharge delivers about 1.6 Wh less than the first complete low-rate discharge. The difference in delivered charge is only 70 to 75 mAh. An exact two-term calculation assigns roughly 84% of the energy difference to the change in charge-weighted voltage.

## Use two counters from the same event

Select the final D row of Cycle C 2 and 5 in each file, corresponding to approximately 0.5 A and 7.5 A. Use the final Capacity in Ah and Energy in Wh. Divide energy by capacity to obtain an effective voltage for each discharge. For cell 02 the resulting values are 3.65688 and 3.37689 V.

Let Q and V denote delivered charge and effective voltage. Compute earlier minus later for all differences.

* The charge term is the difference in Q multiplied by the average of the two V values.
* The voltage term is the difference in V multiplied by the average of the two Q values.

Expanding the two products cancels the cross terms. Their sum exactly equals the original difference in Wh.

| Cell | Charge term, Wh | Voltage term, Wh | Total difference, Wh | Voltage share |
|---|---:|---:|---:|---:|
| 02 | 0.2643 | 1.3888 | 1.6531 | 84.01% |
| 03 | 0.2464 | 1.3402 | 1.5866 | 84.47% |
| 04 | 0.2477 | 1.3251 | 1.5728 | 84.25% |

## Check a case where the terms disagree

Repeat the calculation for cycles 3 and 4. Delivered charge actually increases by 5.77, 10.90 and 3.23 mAh for cells 02, 03 and 04. Delivered energy decreases in all three. The voltage term therefore exceeds the net decrease, reaching 108.60% of it in cell 03.

This is a decomposition of reported products. The effective voltage is derived from the same counters. Assigning an accounting share does not identify the physical processes responsible for a change.

---

### Data and scope

Original secondary analysis of Chang-Hui Chen, Ferran Brosa Planella, Kieran O’Regan, Dominika Gastol, W. Dhammika Widanage and Emma Kendrick, [LG M50 validation experiments](https://doi.org/10.5281/zenodo.4032561), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [associated paper](https://doi.org/10.1149/1945-7111/ab9050). Use cells 02–04 and the recorded order in each file. All three files follow the same rate sequence. These observations cannot isolate a causal rate effect from test history.
