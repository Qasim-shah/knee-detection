# Two loggers disagree about the charge rate

Two instruments recorded the same synthetic run. A feature export ranks one run as a slower charge. Before comparing cells, reconcile which direction each instrument calls positive and which capacity it uses to form a C-rate.

## Use an independent direction marker

The protocol log identifies the first two intervals as charging. Each interval lasts 15 minutes and has constant current. The cell has a measured initial capacity of 2.00 Ah and a nominal rating of 2.50 Ah.

| Interval | Protocol | Logger A, A | Logger B, mA |
|---|---|---:|---:|
| 1 | charge | 1 | −1000 |
| 2 | charge | 3 | −3000 |
| 3 | rest | 0 | 0 |
| 4 | discharge | −1 | 1000 |

The feature calculation separates positive and negative currents and divides magnitudes by initial capacity. Under a positive-for-charge convention, logger A gives a mean charge current of 2 A and a discharge magnitude of 1 A. The resulting rates are **1.00 C** and **0.50 C**. Rest belongs to neither group.

Divide B by 1,000 but leave its polarity untouched. Its positive group contains only interval 4, producing **0.50 C** for charge and **1.00 C** for discharge. The units look right while the directions are reversed.

## Reconcile the run two ways

Use the protocol marker to reverse B’s sign after unit conversion. The two streams now agree sample for sample. As an independent check, sum current times elapsed hours. The corrected record gives +0.75 Ah for the run. Unit conversion alone gives −0.75 Ah.

Now divide the corrected means by rated capacity instead. The charge and discharge rates become **0.80 C** and **0.40 C**. This remaining difference comes entirely from the denominator. Label the capacity basis beside each rate.

Keep the raw polarity convention, unit multiplier and independent direction evidence in the import specification. If the direction marker is unavailable, a positive mean alone cannot establish which way the source measures current.

---

Battery Knee Lab · Synthetic reference case for [engineer\_features](https://github.com/Qasim-shah/knee-detection/blob/20598a581599a73e2ccd20c78ca507eb16a91477/src/bkl/training_pipeline.py#L423). All values are invented for this check.
