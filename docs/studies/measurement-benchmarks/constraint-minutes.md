# A signed energy gap and a shortfall total agree by accident

In a synthetic 15-minute charging log, subtracting delivered energy from the reported power envelope gives 0.40 kWh over the complete intervals. Adding up only the flagged shortfalls also gives 0.40 kWh. The agreement vanishes once two offsetting discrepancies are inspected.

## Classify each interval

Take the minimum of request, battery limit and station limit as the reported envelope. Subtract actual power. A gap above 0.5 kW is a shortfall, and one below −0.5 kW is above the envelope. Otherwise list every limit within 0.5 kW of the minimum. With a missing field, hold the entire interval out.

| Seconds | Request | Battery | Station | Actual | Classification |
|---:|---:|---:|---:|---:|---|
| 180 | 80 | 60 | 68 | 60 | Battery |
| 120 | 80 | 60 | 65 | 60 | Battery |
| 60 | 65 | 55 | 55.5 | 55 | Battery and station |
| 240 | 65 | 55 | 50 | 49.5 | Station |
| 60 | 65 | 55 | 50 | 38 | Shortfall |
| 120 | 65 | 55 | 50 | 44 | Shortfall |
| 60 | 60 | 40 | 50 | 42 | Above envelope |
| 60 | 45 | Missing | 40 | 38 | Unknown |

All powers are in kW. The eight rows merge into six consecutive episodes, with 180 seconds of flagged shortfall and 60 seconds unknown.

## Audit the energy definition

The two flagged intervals contribute (60 × 12 + 120 × 6)/3,600 = **0.40 kWh**. Counting only the portion beyond tolerance gives 0.375 kWh. Counting every positive gap, even one exactly at tolerance, gives 0.4333 kWh.

The 240-second interval adds 120 kW·s to the signed gap and the above-envelope interval removes exactly 120 kW·s. That cancellation explains the matching totals. At zero tolerance flagged time rises to 420 seconds and the tie disappears.

Report the tolerance, covered duration and energy definition together. The listed limits are assumed simultaneous. The classification records consistency with the reported numbers and cannot diagnose why delivery differed.

---

### Reproduction note

Original synthetic benchmark for [Battery Knee Lab](../../data_dictionary.md). Every input and assumption needed for the calculation appears above. The numbers are constructed test cases, with no measurements from a vehicle or laboratory and no operating recommendation.
