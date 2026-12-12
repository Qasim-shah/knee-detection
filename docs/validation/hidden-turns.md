# The round trip that vanished from a daily total

A vehicle starts and ends a two-hour observation at 40% charge. A compressed export says there was no movement. The original recorder saw several changes of direction. How much of the usage estimate can be reconstructed from each export?

## Account for the path

Use the convention that 200 percentage points of absolute state-of-charge travel equal one cycle equivalent. Each reading is an instantaneous percentage. These are invented traces for testing a calculation, with no assumption about actual charge delivered.

| Minute | 0 | 30 | 60 | 90 | 120 |
|---|---:|---:|---:|---:|---:|
| Full record, % | 40 | 90 | 50 | 80 | 40 |

Write the signed differences first. They are +50, −40, +30 and −40 points, summing to zero. Taking magnitudes first gives 160 points, or **0.8 cycle equivalents**. The peak-to-trough range is just 50 points. Each number describes a different property.

Keep only hourly samples. The path becomes 40 → 50 → 40 and contributes **0.1 equivalents**. Keeping only the endpoints gives zero. The elapsed time never changes.

## Find a lossless compression for this metric

A point on a monotone leg can be dropped because the neighboring changes have the same sign. Insert a reading of 65% halfway along the first leg. The two new magnitudes add to 50 and the original total survives. Dropping the 90% turn instead replaces 50 + 40 with 10, erasing **80 points**. Retain the endpoints and local reversals when preserving this metric matters.

## Separate observation from projection

Dividing the full result by 2/24 of a day gives a rate of **9.6 equivalents per day**. The hourly record gives 1.2. Neither constitutes a measured 24-hour total. Include observation length and sampling policy with the rate.

Dropping points cannot increase absolute travel along a fixed recorded path. Sensor jitter can still add small reversals to that path. Compare raw and compressed travel before interpreting any difference as physical use.

---

Battery Knee Lab · Synthetic reference case for [\_compute\_telematics\_features](https://github.com/Qasim-shah/knee-detection/blob/20598a581599a73e2ccd20c78ca507eb16a91477/src/bkl/training_pipeline.py#L347). All values are invented for this check.
