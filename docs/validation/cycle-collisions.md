# When two exports disagree about a cycle

A rerun of a capacity report changes the final point by 0.30 Ah. The lab files are identical. Only the order in which the files were read has changed. Can a reviewer recover a defensible curve without selecting a favorite export?

## Reconstruct the import

Use the following synthetic register. Each row describes one discharge. The listed fields are all the measurement fields in this small exercise. The row letter identifies provenance only.

| Row | Dataset | Cell | Cycle | Ah |
|---|---|---|---:|---:|
| A | north | 07 | 10 | 2.00 |
| B | north | 07 | 10 | 2.00 |
| C | north | 07 | 11 | 1.98 |
| D | north | 07 | 12 | 1.96 |
| E | north | 07 | 12 | 1.66 |
| F | south | 07 | 12 | 2.05 |

Start with the three fields used to identify a cycle in the cleaning stage. Keep the first occurrence of each key. Repeat with the register upside down. Count rows and compute the final north capacity as a percentage of its cycle 10 value.

## Why the row count passes twice

Four keys survive in either order. North finishes at **98%** in forward order and **83%** in reverse. A count of two discarded rows conceals two different events.

- A and B are an exact replay. Preserve both origin references behind one observation.
- D and E conflict. The mean of 1.81 Ah would introduce a reading neither export contains. Hold the entire key aside until a revision record or measurement log resolves it.
- F belongs to a separate dataset. Dropping the dataset field would bring a third, unrelated measurement into the dispute.

A conflict-aware export has **three released keys**, one disputed key with two source rows and one replay absorbed. Its north curve ends at cycle 11 with 1.98 Ah. Mark cycle 12 unresolved in the coverage report. A 99% result at cycle 11 cannot stand in for a cycle 12 result.

## Acceptance test for a replacement importer

Permute the rows. Demand exactly the same released measurements, replay lineage and conflict set on every run. Then change E to 1.96 Ah. Four keys should now be available with no conflicts. If a real feed contains timestamps, flags or protocol identifiers, compare those fields too before declaring any replay.

---

Battery Knee Lab · Synthetic reference case for [remove\_duplicates](https://github.com/Qasim-shah/knee-detection/blob/20598a581599a73e2ccd20c78ca507eb16a91477/src/bkl/cleaning.py#L19). All values are invented for this check.
