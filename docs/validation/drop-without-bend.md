# A perfectly straight line can pass the drop test

A short trace is too small to support an elaborate curve fit. A fallback detector finds a large loss and returns a cycle. How much evidence has it found for a change in the rate of fade?

## Set up three controls

Take the following values in mAh directly at the detector input. Use exact integers for this test so a tie stays a tie. All cycles are equally spaced.

| Trace | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Uniform | 2000 | 1980 | 1960 | 1940 | 1920 |
| Faster tail | 2000 | 1995 | 1990 | 1960 | 1930 |
| Single step | 2000 | 1995 | 1990 | 1940 | 1935 |

Identify the most negative adjacent change, keeping the first in a tie. Require a loss of at least 1% of the starting value. Report the cycle at the right edge of that step.

The gate is **20 mAh**. The uniform trace meets it exactly and returns cycle 1. Both other traces return cycle 3, with losses of 30 and 50 mAh. The single step gets the largest magnitude even though the following interval immediately returns to its old rate.

## Challenge each interpretation

For a second, independent question, compare the first two interval losses with the last two. Require *both* late losses to exceed twice the early mean. This is a deliberately simple persistence test for these controls.

- Uniform has an early mean of 20 and two late losses of 20. It fails.
- Faster tail starts at 5 and ends with 30 and 30. It passes.
- Single step starts at 5 and ends with 50 and 5. It fails.

As a boundary check, replace the uniform loss with 19 mAh. The fallback must now abstain. The result depends on a magnitude threshold even though the shape stays straight.

Keep a detected step and evidence for acceleration in separate report fields. The persistence rule here assumes a fixed midpoint and unit spacing. On an unknown curve, specify support on both sides before examining the candidate.

---

Battery Knee Lab · Synthetic reference case for [\_largest\_drop\_knee](https://github.com/Qasim-shah/knee-detection/blob/20598a581599a73e2ccd20c78ca507eb16a91477/src/bkl/knee.py#L86). All values are invented for this check.
