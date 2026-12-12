# Twenty observations can cover forty cycles

Two exports follow the same synthetic cell through cycle 40. One records every cycle and one records only even cycles. A dashboard compares their latest 20-step slopes. Should they agree?

## Reproduce the curve

Begin at 2,000 mAh at cycle 0. Subtract 1 mAh per cycle through cycle 20 and 5 mAh per cycle thereafter. Use this series directly as smoothed capacity. Convert to Ah if needed at the feature boundary.

| Cycle | 0 | 18 | 19 | 20 | 38 | 39 | 40 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Capacity, mAh | 2000 | 1982 | 1981 | 1980 | 1890 | 1885 | 1880 |

For each row with enough history, go back 20 **rows**. Divide the capacity difference by the actual cycle difference. Finally take the median of up to three latest valid results. Reconstruct both the raw ratio and the displayed value.

## Account for the discrepancy

For dense logging, the last three ratios are −92/20, −96/20 and −100/20. The final raw slope is −5 and the reported median is **−4.8 mAh/cycle**.

For even-only logging there are 21 observations. Only the final row has a partner 20 rows earlier. Its ratio is −120/40, so both the raw and displayed values equal **−3 mAh/cycle**. Correct units alone cannot guarantee a common window.

## A comparable alternative

For a question about the last 20 physical cycles, use cycles 20 and 40 in both exports. Both give **−5 mAh/cycle** before any median filter. Remove cycle 20 from the sparse export. The exact comparison is now unavailable. An interpolated value at 20 would bridge a change of slope and should carry its own label.

As a control, give every cycle a uniform 2 mAh loss. Both logging schedules now yield −2 throughout their valid windows. A test suite with only straight lines would miss this discrepancy. Save the start cycle, end cycle and number of valid ratios behind each displayed median.

---

Battery Knee Lab · Synthetic reference case for [add\_rates](https://github.com/Qasim-shah/knee-detection/blob/20598a581599a73e2ccd20c78ca507eb16a91477/src/bkl/features.py#L14). All values are invented for this check.
