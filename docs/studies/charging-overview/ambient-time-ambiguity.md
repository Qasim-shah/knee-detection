# When does the unknown start time change which date was warmer?

The two MG 4 Luxury entries have different daily mean ambient temperatures. On November 13, 2025 the mean is 8.33 °C. On November 24 it is 4.82 °C. A comparison over two hours can preserve that ordering at every common start time, yet reverse it if the starts differ.

## Enumerate possible intervals

Use the 15 charging dates with all 600 minute readings from 08:00 through 17:59 local time. Consider a hypothetical two-hour interval beginning at any whole minute from 08:00 through 16:00 inclusive. Compute 481 averages per date. For each new interval subtract the outgoing minute from the previous sum, add the incoming minute and divide by 120. Direct summation of the selected minutes gives the same answers.

For every pair of dates perform two tests.

- If the start minute can differ, the lower bound for one date must exceed the upper bound for the other to establish a strict ordering.
- If both starts are synchronized, subtract the averages at each common start minute and require every difference to have the same strict sign.

Of 105 date pairs, **36** have an invariant ordering under independent starts. With a common start, the number rises to **62**.

## A comparison that changes category

| Start | November 13 mean °C | November 24 mean °C |
|---|---:|---:|
| 08:00 | 5.37 | 4.34 |
| 10:00 | 13.20 | 5.15 |
| 12:00 | 16.46 | 6.09 |
| 14:00 | 16.67 | 6.92 |
| 16:00 | 12.57 | 5.88 |

November 13 is warmer at all 481 common starts. Compare its 08:00 window with November 24 at 14:00 and the difference becomes −1.55 °C.

These windows test the sensitivity of a date-based comparison. They are hypothetical and overlap extensively. The counts describe logical possibilities within the chosen hours and duration. To characterize a particular charging session, recover its start and end from the electrical record before attaching ambient conditions.

---

### Data and reproducibility

Independent calculations using the [KIT charging archive, version 1.0.0](https://doi.org/10.5281/zenodo.17866847) by Sebastian Beichter, Marius Dettki, Maximilian Beichter, Johannes Galenzowski, Jan Martin Reckel, Janik Pinter, Alexander Stein, David Abel, Richard Jumar, Friedrich Wiegel, Simon Waczowicz, Ralf Mikut and Veit Hagenmeyer. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [measurement definitions](https://zenodo.org/records/17866847). Interpret dates in charging.csv as local at the German measurement site. In temperature.csv read time as Unix seconds, keep the nonblank temperature at duplicate timestamps and convert to Europe/Berlin. These are nearby ambient readings.
