# Does the most representative cell stay representative?

Multiplying one cell’s voltage by six gives a simple surrogate for the sum of six recorded channels. The best channel in the first three OPzS sessions is cell 6. In the following three sessions it ranks fifth out of six, with a mean absolute discrepancy of **63.32 mV**.

## Freeze the selection before evaluating it

Use the First through Sixth CSVs in each archive. Within each session retain minutes present exactly once on all six channels. Require equal reported current across channels and agreement between the millivolt field and 1,000 times the volt field within 0.02 mV. The selected records pass both checks.

At each minute sum all six voltage readings. Subtract this sum from six times one channel and convert the difference to mV. The six signed discrepancies sum to zero by construction, which provides a row-level calculation check. Average the absolute discrepancies over the first three sessions combined and freeze the best channel before inspecting the last three.

| Channel | Earlier 30,690 minutes, mV | Later 29,307 minutes, mV |
|---|---:|---:|
| 1 | 77.855 | 47.756 |
| 2 | 97.955 | 77.737 |
| 3 | 100.538 | 60.744 |
| 4 | 69.723 | 42.729 |
| 5 | 47.652 | 42.240 |
| 6 | 44.666 | 63.318 |

Channel 5 would have been closest in the later period. As a descriptive benchmark, six times the simultaneous channel median gives 25.31 mV later. It requires all the readings and therefore offers no reduction in channel count.

## Challenge the reference itself

Four early records have a discrepancy above one volt for at least one channel. In one, cell 3 reads 20.44761 V while each other recorded voltage is near 2 V. The paired unit columns still agree. Removing the four records as a sensitivity check reduces the early error for cell 6 to 42.28 mV and leaves it first. No later record meets that exclusion.

The sum is computed from the same channels and includes their anomalies. It is not an independently calibrated terminal voltage. This benchmark evaluates numerical representation only and cannot establish which sensor readings are correct.

---

### Data and interpretation

Original secondary analysis of F. J. Rocha-Henríquez, R. Aguasca Colomo and M. Méndez, [experimental 1,200 Ah OPzS battery bank](https://doi.org/10.5281/zenodo.17252822), Zenodo v1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Parse the six cell archives as semicolon-delimited data with decimal commas and day-first timestamps. Use the nominal session words in the filenames. These are stationary lead-acid bank records, used here to study data handling. They do not validate a lithium-ion ageing model.
