# Half of a negative slope points the wrong way

A training label is supposed to mark faster capacity loss. Its rule compares a rolling slope with half the starting slope, using a strict less-than test. Try a cell that fades at exactly the same rate throughout.

## A null experiment with enough rows

Number the rows and cycles identically from 0 to 19. Begin at 2,000 mAh and subtract 2 mAh after each cycle. There are no missing observations. Use a trailing least-squares slope against row position with up to ten readings and at least five.

The first defined slope ends at cycle 4. The reference at position 5 is **−2 mAh per row**, as is every other defined slope. Half the reference is −1. Every one of the 16 defined slopes satisfies −2 < −1. Searching the entire record therefore identifies **cycle 4**, earlier than the reference itself.

Restricting the search to cycles after 5 merely moves that first hit to cycle 6. It leaves the sign problem intact.

## State the intended change in words

Suppose the desired event is a loss rate *more than 50% larger in magnitude* than a negative reference. Here that means a slope below −3. A slope of −3 is exactly on the boundary and fails the strict test. A slope of −4 passes. On the uniform record there is no hit.

Now keep the original line through cycle 9, then lose 6 mAh per cycle. The new row at 10 reads 1,976 mAh. With ten-point windows, slopes at cycles 11, 12 and 13 are approximately −2.606, −3.115 and −3.697 mAh per row. The revised test first passes at **cycle 12**. This detection delay comes from the fitting window.

## Before training

Separate the reference interval from the search interval, state how flat or positive references are handled and preserve a no-event outcome. This check isolates the slope rule, bypassing fallback detectors. It assumes contiguous row labels and unit-spaced cycles. Compare the resulting labels with independently reviewed curves before treating them as targets.

---

Battery Knee Lab · Synthetic reference case for [derive\_knee\_labels](https://github.com/Qasim-shah/knee-detection/blob/20598a581599a73e2ccd20c78ca507eb16a91477/src/bkl/training_pipeline.py#L304). All values are invented for this check.
