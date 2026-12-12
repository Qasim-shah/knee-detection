# Six cell files produce more than 275,000 rows in a single time join

The first session in the OPzS bank archive has 12,662 distinct minute labels shared by all six files. A six-way equality join would produce **275,533 rows**. Clock labels alone do not guarantee a unique observation, even when the channels agree in file order.

## Count the join without building it

Use nine ordinal session labels that identify one CSV in each archive. Omit the photovoltaic sessions with split or combined labels. Normalize day-first date and hour-minute strings to the same minute key. Keep each session separate.

Count how many times each key occurs in each file. For each shared minute multiply the six counts. Summing those products gives the size of the unrestricted join. In a second pass, keep only minutes that appear exactly once in every file. Compare the six numerical current values at those times.

| Session | Common minutes | Unique in all six | Unrestricted rows | Unique minutes with current disagreement |
|---|---:|---:|---:|---:|
| First | 12,662 | 12,300 | 275,533 | 0 |
| Second | 9,901 | 9,897 | 10,153 | 0 |
| Third | 8,493 | 8,493 | 8,493 | 0 |
| Fourth | 9,878 | 9,878 | 9,878 | 0 |
| Fifth | 9,388 | 9,388 | 9,388 | 0 |
| Sixth | 10,097 | 10,041 | 13,625 | 0 |
| Eleventh | 8,162 | 8,144 | 8,180 | 797 |
| Thirteenth | 2,815 | 2,814 | 2,878 | 507 |
| Fourteenth | 4,579 | 4,579 | 4,579 | 42 |

All 13,385 corresponding row positions in the first session have matching clock labels. That would pass a positional alignment test while missing the many-to-many expansion. The fourteenth session presents the opposite challenge. It has no multiplicity on shared keys, yet 42 common minutes disagree on current.

For a conservative bank comparison, retain the 75,534 unique session-minute keys and flag the 1,346 current disagreements separately. Preserve the excluded rows with their original ordering. This test detects ambiguity in exported timestamps. It cannot recover sub-minute timing or identify which current value is authoritative.

---

### Data and interpretation

Original secondary analysis of F. J. Rocha-Henríquez, R. Aguasca Colomo and M. Méndez, [experimental 1,200 Ah OPzS battery bank](https://doi.org/10.5281/zenodo.17252822), Zenodo v1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Parse the six cell archives as semicolon-delimited data with decimal commas and day-first timestamps. Use the nominal session words in the filenames. These are stationary lead-acid bank records, used here to study data handling. They do not validate a lithium-ion ageing model.
