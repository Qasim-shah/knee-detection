# What can you recover from a minute average?

A training table retains one mean temperature per minute. Later, an analyst asks for the maximum and standard deviation of the original observations. Test whether the compressed table can answer either question.

## Build two indistinguishable exports

All observations are in degrees Celsius. The first minute contains four measurements and the second has one. Treat each original observation as one equally weighted sample.

| Record | Minute 1 | Minute 2 | Exported means |
|---|---|---|---|
| Variable | 20, 20, 20, 28 | 26 | 22, 26 |
| Flat within minute | 22, 22, 22, 22 | 26 | 22, 26 |

The exported means give **24 °C** if each observed minute gets equal weight. The five original samples average **22.8 °C** in both records. The raw maxima are 28 and 26 °C. Identical exported values cannot identify which maximum was present.

## Preserve the missing information

For each minute retain count, sum, sum of squares and maximum. The Variable record contributes the following.

| Minute | Count | Sum | Sum of squares | Maximum |
|---|---:|---:|---:|---:|
| 1 | 4 | 88 | 1984 | 28 |
| 2 | 1 | 26 | 676 | 26 |

Combine counts and sums by addition. Combine maxima by taking the larger one. For a sample variance, subtract the squared total divided by the count from the total sum of squares, then divide by count minus one.

The Variable record gives (2660 − 114²/5) / 4 = **15.2 °C²**. The flat record gives **3.2 °C²**. Counts restore the sample mean but cannot recover this variance difference without information about within-minute spread.

## Choose what survives resampling

Use separate labels for the mean of minute averages and the mean of observations. Leave sample variance undefined with fewer than two samples. This compact summary supports the requested raw-sample statistics. A duration-weighted temperature would additionally require interval timing or explicit exposure totals.

---

Battery Knee Lab · Synthetic reference case for [\_resample\_telematics](https://github.com/Qasim-shah/knee-detection/blob/20598a581599a73e2ccd20c78ca507eb16a91477/src/bkl/training_pipeline.py#L136). All values are invented for this check.
