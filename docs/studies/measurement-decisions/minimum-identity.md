# Which channel supplies the minimum voltage?

Channel 2 carries 99.47% of the minimum-voltage credit at currents below −2 A in the first six OPzS sessions. Above +2 A its share falls to 56.71%. The other striking change is how often several readings are close enough to share that credit.

## Let a minute contribute one vote

Match the First through Sixth files across all six channels. Keep only session minutes occurring once in every channel and verify that the reported current is common. Use the volt columns. Group minutes by signed current and reserve a separate group for absolute current no greater than 0.1 A. Omit intermediate currents.

At each included minute find the lowest voltage. Include every channel within 1 mV of that value, including equality. Divide one vote evenly among those channels. Repeating the arithmetic with 60 integer units per minute gives the same shares since every possible tie size divides 60.

| Current group | Minutes | Shared minima | Channel 2 alone | Channel 2 share |
|---|---:|---:|---:|---:|
| Below −2 A | 5,073 | 12 | 5,042 | 99.47% |
| Above +2 A | 50,475 | 15,489 | 23,427 | 56.71% |
| Within ±0.1 A | 13 | 0 | 13 | 100% |

For positive current, giving no credit for shared minima would leave channel 2 alone on only 46.41% of all minutes. The distinction between being near the minimum and being uniquely lowest changes a majority statement.

## Check whether one long session dominates

Recompute the shares separately by session and average the six results equally. Channel 2 receives 99.42% at negative current and 58.63% at positive current. It leads all six negative-current sessions and five of the positive-current sessions. The near-zero group has just 13 minutes across two sessions, so its perfect share is weak evidence of persistence.

This is an analysis of recorded rank with an illustrative tie tolerance. Correlated consecutive minutes, channel offsets and the selection of matchable timestamps all limit interpretation. A low measured voltage alone does not diagnose a cell condition.

---

### Data and interpretation

Original secondary analysis of F. J. Rocha-Henríquez, R. Aguasca Colomo and M. Méndez, [experimental 1,200 Ah OPzS battery bank](https://doi.org/10.5281/zenodo.17252822), Zenodo v1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Parse the six cell archives as semicolon-delimited data with decimal commas and day-first timestamps. Use the nominal session words in the filenames. These are stationary lead-acid bank records, used here to study data handling. They do not validate a lithium-ion ageing model.
