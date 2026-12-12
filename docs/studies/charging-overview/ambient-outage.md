# A complete minute grid hides a five-day temperature gap

Every consecutive pair of unique timestamps in the KIT temperature file is exactly 60 seconds apart. One charging date still has no ambient measurements at all. The distinction matters for joins that mark a session as covered whenever its date occurs in the weather table.

## Reconcile the rows first

There are 54,722 rows, including 7,289 blanks in the temperature column. At midnight UTC on November 10 and November 24, 2025 a blank is followed by a populated reading at the identical timestamp. Require at most one populated value per timestamp and retain it when present. This leaves 54,720 minutes, 47,433 readings and 7,287 missing values.

Group consecutive missing values by timestamp. Ten runs are isolated minutes. The other run lasts **7,277 minutes**, from November 26 at 10:25 through December 1 at 11:41 local time, inclusive. Its bounding readings are 4.6 and 7.3 °C. Interpolating between them would supply the entire November 28 profile without one observation that day.

## Check the date join in both directions

Build a 1,440-minute grid for each of the 18 dates in the charging overview. Count populated readings. Then convert each blank timestamp to a local date and count those falling on the same list. The two counts sum to 25,920 as required.

| Local date | Minutes observed | Coverage | Observed if UTC days used |
|---|---:|---:|---:|
| November 26 | 624 | 43.33% | 564 |
| November 28 | 0 | 0% | 0 |
| December 1 | 738 | 51.25% | 798 |

Of the other dates, eleven have all minutes and four lack one each. Both time conventions give 22,958 observed minutes across the 18 dates. Agreement on the grand total conceals the redistribution of an hour at each edge.

Store the count and longest missing run alongside any daily aggregate. The overview identifies dates only. Even on partially covered days the availability of measurements during charging depends on the electrical timestamps, which this audit does not use.

---

### Data and reproducibility

Independent calculations using the [KIT charging archive, version 1.0.0](https://doi.org/10.5281/zenodo.17866847) by Sebastian Beichter, Marius Dettki, Maximilian Beichter, Johannes Galenzowski, Jan Martin Reckel, Janik Pinter, Alexander Stein, David Abel, Richard Jumar, Friedrich Wiegel, Simon Waczowicz, Ralf Mikut and Veit Hagenmeyer. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [measurement definitions](https://zenodo.org/records/17866847). Interpret dates in charging.csv as local at the German measurement site. In temperature.csv read time as Unix seconds, keep the nonblank temperature at duplicate timestamps and convert to Europe/Berlin. These are nearby ambient readings.
