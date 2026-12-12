# A zero energy balance can leave four percentage points of charge

A synthetic log contains two intervals at 6 kW in magnitude. Both last 12 minutes. If one interval sends energy out and the other returns exactly as much, must a current-based charge estimate finish where it began?

## Make the units observable

Use a 50 Ah reference and count discharge current as positive. Treat each segment as an independent constant reading. Read the following table as three available test segments. Construct one record from A followed by B and a second from A followed by C.

| Segment | V | A | kW | kWh | Signed Ah | Charge change, points |
|---|---:|---:|---:|---:|---:|---:|
| A | 300 | 20 | 6 | 1.2 | 4 | −8 |
| B | 200 | 30 | 6 | 1.2 | 6 | −12 |
| C | 200 | −30 | −6 | −1.2 | −6 | +12 |

Multiply volts by amperes and divide by 1,000 to get kW. Multiply by 12/60 hours for kWh. The charge change in percentage points is −100 times current times 12/60 divided by 50.

As an independent check, 720 seconds at 20 A moves 14,400 coulombs. Multiply by 300 V for 4,320,000 joules, then divide by 3,600,000 for 1.2 kWh. Dividing the charge by 180,000 coulombs of reference capacity gives 0.08, or eight percentage points in magnitude.

## Challenge two shortcuts

A followed by B exports 2.4 kWh and removes 10 Ah. Dividing 2,400 Wh by the arithmetic mean voltage of 250 V gives only 9.6 Ah. Equal-energy segments instead give an effective voltage of 240 V, the harmonic mean of 300 and 200.

A followed by C exports zero net energy while the signed charge sum is −2 Ah. The charge estimate rises four points. No single finite nonzero voltage converts that zero energy into the correct charge.

These are deliberately independent electrical records for testing a calculator. They do not specify a realizable closed cycle, efficiency or the internal energy of a cell.

---

### Reproduction note

Original synthetic benchmark for [Battery Knee Lab](../../data_dictionary.md). Every input and assumption needed for the calculation appears above. The numbers are constructed test cases, with no measurements from a vehicle or laboratory and no operating recommendation.
