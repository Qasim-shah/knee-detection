# Where does the curve bend?

A battery can start losing capacity faster long before it reaches a chosen retention threshold. Even with perfect measurements, the sampling interval affects what you can say about the timing.

These four exercises use **invented data**. You can work them with a calculator. Each answer states its assumptions so you can change one and check what happens. The examples illustrate interpretation, without predicting the output of any particular detector.

For the project’s field definitions, see the [data dictionary](data_dictionary.md). For the detection methods, see [Knee Finder in Plain Words](knee_algorithm_explained.md).

## 1. Find a bend between observations

A cell starts at 10 Ah. Divide each capacity by 10 Ah to obtain the retained fraction. The observations have no noise, and we assume two straight segments that meet at a single point.

| Cycle | Capacity (Ah) | Retained fraction |
|---:|---:|---:|
| 0 | 10.00 | 1.000 |
| 50 | 9.90 | 0.990 |
| 100 | 9.80 | 0.980 |
| 150 | 9.70 | 0.970 |
| 200 | 9.60 | 0.960 |
| 250 | 9.50 | 0.950 |
| 300 | 9.25 | 0.925 |
| 350 | 8.85 | 0.885 |
| 400 | 8.45 | 0.845 |
| 450 | 8.05 | 0.805 |
| 500 | 7.65 | 0.765 |
| 550 | 7.25 | 0.725 |
| 600 | 6.85 | 0.685 |

**Which cycle changed the slope?** First cover the answer and compare the drops over three intervals. Use 200–250, 250–300 and 300–350.

<details>
<summary>Check the arithmetic</summary>

The three drops are 0.10, 0.25 and 0.40 Ah. The middle interval includes both rates.

- Through cycle 250 the loss is 0.002 Ah per cycle. Extending this line gives 10 − 0.002 × cycle.
- From cycle 300 onward the loss is 0.008 Ah per cycle. Extending this line backward gives 11.65 − 0.008 × cycle. The intercept is an extrapolation.
- The lines meet when 0.006 × cycle = 1.65, giving **cycle 275** at **9.45 Ah**.

A method restricted to sampled cycles cannot return 275 here. Even the nearest sampled cycles are 25 cycles away. A useful report gives both the **250–300 observation interval** and the **275 model estimate**. Nothing was measured at cycle 275.

**Try changing the sampling.** Add the observation (275, 9.45 Ah). The nearest-sample error can now be zero. If both segments have the same slope, the intersection gives no unique bend. With noisy data, check how the answer moves when you change the fit windows or remove an observation.

</details>

## 2. Decide when a threshold crossing is confirmed

For a separate cell, use a 10 Ah reference and an exercise threshold of 80%. Require two consecutive observations at or below the threshold, no missing reading between them and at most ten cycles between tests.

| Cycle | 0 | 10 | 20 | 30 | 40 | 50 |
|---|---:|---:|---:|---:|---:|---:|
| Capacity (Ah) | 10.0 | 7.9 | 8.4 | 8.0 | 7.9 | 7.7 |

**Which cycle should go in the report?** Keep the first low measurement, the start of the qualifying run and the confirmation date separate.

<details>
<summary>Check the decision</summary>

The threshold is 8.0 Ah. The dip at cycle 10 recovers by cycle 20. The qualifying run starts at 30 and is confirmed at 40. Its onset is bracketed after 20 and at or before 30 under this sampling rule.

Stop the record at 30 and the run is still unconfirmed. Delete the reading at 40 and the 20-cycle gap to 50 is too long to join those readings. Neither case supports a confirmed crossing. The threshold and confirmation rule are choices for this example, independent of the slope change in exercise 1.

</details>

## 3. Check whether the mix of tests changed

Two collections contain different numbers of cold and warm tests. Each result is a percentage of its own reference capacity. Within each row, every test in a collection has the indicated retention.

| Test condition | A count | A retention | B count | B retention |
|---|---:|---:|---:|---:|
| Cold | 3 | 70% | 1 | 68% |
| Warm | 1 | 90% | 3 | 88% |

**Does B retain more capacity?** Calculate the two raw means first. Then give each condition half the weight in each collection.

<details>
<summary>Check the comparison</summary>

A averages (3 × 70 + 90) / 4 = 75%. B averages (68 + 3 × 88) / 4 = 83%. The raw difference favors B by **8 percentage points**.

At equal weights, A averages 80% and B averages 78%. Within both conditions B trails A by **2 percentage points**. The mix of tests reverses the comparison. Report the condition counts alongside the average. A condition observed in only one collection has no direct counterpart in the other.

</details>

## 4. Keep energy estimates on the right time scale

The data dictionary describes per-cycle energy throughput using capacity and nominal voltage. For example, 10 Ah at a nominal 100 V gives 1,000 Wh. A separate question asks how much signed energy a logger observed during a short segment.

Use a constant 100 V, positive current for discharge and a two-second maximum interval. Connect measured endpoint powers linearly. Exclude both intervals touching a missing sample.

| Elapsed second | 0 | 2 | 3 | 4 | 6 | 16 | 17 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Current (A) | 36 | 36 | missing | 36 | −36 | 18 | 18 |

**How much energy can you account for?** Report time coverage as well as the net result.

<details>
<summary>Check the energy balance</summary>

From 0 to 2 seconds, 3,600 W contributes 2 Wh. From 4 to 6 seconds, the current crosses zero halfway through. The two triangles contribute +0.5 and −0.5 Wh. The final second adds 0.5 Wh.

The observed segments give **3 Wh out, 0.5 Wh in and 2.5 Wh net over 5 of 17 seconds**. The missing reading excludes two seconds, and the long interval excludes ten more. The full 17-second total remains unknown.

Tighten the interval limit to one second. Only the last second qualifies, leaving 0.5 Wh. The measurements stayed the same. The rule for including intervals changed.

</details>

## A reporting checklist

For a curve comparison, record the capacity reference, test conditions, observation spacing, fitting window and missing-data rule. Label inferred locations separately from observed cycles. When reporting a threshold, include the confirmation rule and the last available observation. These details let another reader reproduce the calculation and see where the evidence ends.
