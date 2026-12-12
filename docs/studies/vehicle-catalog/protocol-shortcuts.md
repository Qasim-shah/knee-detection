# Equipment labels alone separate 97 of 103 profile listings

A classifier distinguishing the two arbitrary-profile types could appear highly accurate without reading a single electrical measurement. A lookup using station, AC or DC, connector and vehicle model can reproduce 97 of 103 labels in the catalog. This is an in-sample ceiling for that exact input representation.

## Count indistinguishable profiles

Keep the 69 rows marked ts_unidir_arbitrary_1 and the 34 marked ts_bidir_arbitrary_1. Remove spaces from plug_type so Type 2 and Type2 agree. Define equipment as charging_station, charger and the normalized connector.

Group rows by the available inputs. A deterministic lookup must return the same label for every row with identical inputs. Give each group its more frequent label and sum the larger counts. As a check, try both possible labels in each group and sum the smaller error counts. The two sums add to 103.

| Inputs | Groups | Correct at best | Groups containing both labels |
|---|---:|---:|---:|
| No inputs | 1 | 69 | 1 |
| Vehicle model | 8 | 79 | 3 |
| Equipment | 4 | 92 | 2 |
| Equipment and model | 19 | 97 | 3 |
| Equipment, model and starting percentage | 80 | 99 | 4 |

The three mixed equipment-and-model groups contain 40 rows. Their bidirectional counts are 7 of 9, 13 of 16 and 14 of 15. These groups account for all six unavoidable errors. Adding starting percentage creates 63 singleton groups, which can be memorized without learning anything transferable.

## Test a second shortcut

Predict bidirectional whenever the ending percentage is lower than the starting percentage. This gets 32 of 34 bidirectional and 68 of 69 unidirectional rows right. The endpoint is unavailable for a prediction made at the start and a net decrease cannot identify the path taken.

Report a metadata baseline and evaluate held-out equipment combinations before attributing a score to waveform recognition. The lookup ceilings were calculated with the labels visible. They do not estimate future accuracy.

---

### Source and scope

Original analysis of the measurement catalog in Marcel Esser, Alfio Spina and Christian Rehtanz, [Bidirectional and Unidirectional Charging Profiles of Electric Vehicles](https://doi.org/10.5281/zenodo.14065331), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use the semicolon-delimited measurements.csv. One row is one laboratory measurement listing, with no assumption of independent vehicles or real-world usage frequencies. These calculations use catalog fields only.
