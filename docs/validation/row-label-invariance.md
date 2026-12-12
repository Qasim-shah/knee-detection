# A knee that moves when the table is renumbered

A research group concatenates two cell exports. Capacity, cycle number and ordering within each cell stay unchanged. A previously reproducible training label now fails. Use this test to separate table bookkeeping from battery behavior.

## The invariant

Create a group of 20 observations. Give them cycle numbers 300 through 319 in order. For this lookup test, take the detector decision as fixed. Its first qualifying window ends at the **fifth observation**, so the only correct cycle is 304. Leave the detector itself out of the experiment.

Assign each copy of the group a different set of row labels. In every copy, the first qualifying window still belongs to position 4 when positions start at zero.

| Copy | Row labels in cycle order | Label at the hit | Correct cycle |
|---|---|---:|---:|
| Fresh | 0 through 19 | 4 | 304 |
| Offset | 20 through 39 | 24 | 304 |
| Rotated | 5 through 19, then 0 through 4 | 9 | 304 |

## Reproduce two failure modes

The linked label routine takes the index label of a qualifying slope and uses it as a positional selector. In Fresh, position 4 happens to select 304. In Offset, position 24 exceeds the last position of 19. In Rotated, position 9 exists and selects **309**. A guard that catches only out-of-range lookups misses the silent five-cycle error.

## Design a durable check

Carry the cycle number together with the qualifying window, or establish a fresh contiguous position index inside each sorted group before deriving any slopes. Merely sorting the rows does not guarantee consecutive row labels.

For a stronger test, rotate the labels through all twenty offsets while holding the measurements and window mask fixed. A positional interpretation of the *label* succeeds only once. A lookup by the location of the first true mask entry gives 304 twenty times. Test the no-hit mask separately and leave it for the documented fallback. This test addresses row identity only. It says nothing about whether the chosen slope threshold is a good one.

---

Battery Knee Lab · Synthetic reference case for [derive\_knee\_labels](https://github.com/Qasim-shah/knee-detection/blob/20598a581599a73e2ccd20c78ca507eb16a91477/src/bkl/training_pipeline.py#L304). All values are invented for this check.
