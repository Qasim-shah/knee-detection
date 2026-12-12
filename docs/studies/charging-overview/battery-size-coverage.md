# Which average battery size does a charging archive support?

The eleven charging sessions with a reported battery size average 54.27 kWh. Counting each distinct brand and model combination once reduces the average to 50.67 kWh. The two repeated model labels both have reported sizes, while seven single-session labels have none.

## Change the unit of analysis

Join charging.csv to the measurement-count table by date. For a session average give every row weight one. For a model average divide that weight by the number of sessions with the same brand and model. Check the size labels agree within each repeated combination. For measurement averages weight each session by its dated count in the relevant frequency column. Sum the dated counts directly.

For each set of weights compute the share with a size label and the weighted mean within that share. Then assign all missing sizes the smallest observed size, 16 kWh. Repeat with the largest, 77 kWh.

| Unit | Labelled share | Mean where known | Low scenario | High scenario |
|---|---:|---:|---:|---:|
| Session | 61.11% | 54.27 | 39.39 | 63.11 |
| Brand and model | 56.25% | 50.67 | 35.50 | 62.19 |
| Low-frequency measurement | 68.95% | 56.65 | 44.03 | 62.97 |
| High-frequency measurement | 71.51% | 56.58 | 45.02 | 62.40 |

All three numerical size columns are in kWh. For the model calculation nine known labels contribute 456 kWh in total. If the unknown seven averaged 49.14 kWh, the combined mean would be about 50 kWh. For the session calculation the corresponding break-even value is 43.29 kWh.

## What can be claimed?

A row-weighted report makes size coverage look higher because more measurements come from sessions with known sizes. It answers a different sampling question from an inventory of represented models. The two extreme scenarios are conditional on an assumed range for missing labels. They are neither confidence limits nor evidence about actual missing values. A repeated model name also need not identify the same physical vehicle.

---

### Data and reproducibility

Independent calculations using the [KIT charging archive, version 1.0.0](https://doi.org/10.5281/zenodo.17866847) by Sebastian Beichter, Marius Dettki, Maximilian Beichter, Johannes Galenzowski, Jan Martin Reckel, Janik Pinter, Alexander Stein, David Abel, Richard Jumar, Friedrich Wiegel, Simon Waczowicz, Ralf Mikut and Veit Hagenmeyer. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [measurement definitions](https://zenodo.org/records/17866847). Use the dated rows in the record’s charging overview table. The results concern the published counts. No waveform files are required.
