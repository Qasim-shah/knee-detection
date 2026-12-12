# How long did the trace stay above 80%?

Four state-of-charge readings cover twelve minutes. Two readings meet the high-charge threshold. Reporting half the time as high sounds reasonable until you draw the intervals.

## Mark the time axis

Use an inclusive threshold of 80%. The values are already on a percent scale. Work directly with these irregular observations before any resampling.

| Elapsed minutes | 0 | 8 | 10 | 12 |
|---|---:|---:|---:|---:|
| State of charge, % | 70 | 90 | 70 | 80 |

Allocate each interval to its ending observation, as in the linked elapsed-time calculation. The first eight minutes and the last two minutes count. The result is **10/12, or 83.33%**. A start-of-interval hold counts only the stretch from minute 8 to minute 10, giving **16.67%**.

Now assume straight motion between samples. The rising segment crosses 80% at minute 4. The falling segment crosses back at minute 9. The final sample just touches the threshold at minute 12 and contributes no positive duration there. Total time at or above 80% is **5 minutes, or 41.67%**.

## Insert a redundant point

Insert a reading of 75% at minute 2. It lies on the first straight segment. The interpolated answer must stay at five minutes. The end-based answer falls to **eight minutes**, because the first two minutes now end at a below-threshold reading. The device could change the reported statistic simply by sending an extra sample.

As a boundary control, replace every value with 80%. All three duration rules now assign the entire twelve minutes to the high state. A strict greater-than comparison would assign none.

## What to report

Record whether the device supplies instantaneous measurements or interval summaries. Choose the allocation model from that meaning and label it. Preserve elapsed duration beside the fraction. With only instantaneous endpoints, even the interpolated five minutes remains an assumption. A pair of samples cannot rule out an excursion between them.

---

Battery Knee Lab · Synthetic reference case for [\_compute\_telematics\_features](https://github.com/Qasim-shah/knee-detection/blob/20598a581599a73e2ccd20c78ca507eb16a91477/src/bkl/training_pipeline.py#L347). All values are invented for this check.
