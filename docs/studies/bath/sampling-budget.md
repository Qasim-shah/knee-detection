# Where do thirteen million readings go?

Most of the Bath ageing file consists of records separated by 10 milliseconds. Those intervals cover just **1.106% of the recorded duration**. A sample-based profile of this archive would give enormous influence to the brief stretches that were logged fastest.

## Check both totals

Stream LIC_aging_data.csv from aging.zip in its original order. Subtract adjacent times in seconds and round each difference to five decimal places to remove floating-point noise. Begin counting at the second row. Group by time difference and multiply each count by its interval length.

| Interval, s | Count | Seconds represented | Share of intervals | Share of time |
|---:|---:|---:|---:|---:|
| 0.01 | 10,890,000 | 108,900 | 82.259% | 1.106% |
| 1 | 1,774,642 | 1,774,642 | 13.405% | 18.018% |
| 10 | 529,464 | 5,294,640 | 3.999% | 53.756% |
| 60 | 44,520 | 2,671,200 | 0.336% | 27.121% |

The interval count sums to 13,238,626, exactly one less than the number of records. The represented seconds sum to 9,849,382, equal to the last timestamp minus the first. No negative or repeated timestamp interval appears at this precision.

## Separate pulses from their surroundings

Classify continuous runs by current above 10 A, below −10 A or inside that band. Among the in-band runs, 90 contain 120,000 samples spanning 1,199.99 seconds from first reading to last. These runs alone account for **10.8 million rows**. A pipeline looking for brief current changes should expect extensive low-current context in the high-frequency data.

As a storage thought experiment, replacing each hundred 0.01-second intervals with one second and leaving all other intervals alone would reduce the interval count to 2,457,526. This arithmetic ignores bin alignment and retains no detail about the transitions. It is a budget estimate only.

Preserve native windows around steps when estimating pulse response. For long-run summaries, record elapsed coverage alongside row counts. The timestamp check establishes the recorded cadence. It cannot detect an event that occurred entirely between observations.

---

### Source and scope

Robert Gray and Christopher Vagg, University of Bath, [280 Ah prismatic LFP cell, characterisation and aging data](https://doi.org/10.5281/zenodo.20813753), Zenodo v2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This secondary analysis uses the TEMPEST LIC cell record. The calculations and tables here are new. The source contains a single cell, so repeat observations cannot establish between-cell variability.
