# A matched pulse shows a 12% increase. Is its sign resolved?

A baseline voltage change of −25 mV accompanies a +12.5 A step. A second export reports −0.028 V and +12,500 mA. The two responses appear to differ by 12%. Whether an increase is supported depends on how current errors are shared.

## Check the comparison first

Both synthetic tests specify 55% charge, 25 °C, a 60-second preceding rest and the voltage change at 100 milliseconds. Take positive current steps to mean increasing discharge. Convert both voltages to mV and currents to A. Divide the magnitude of the change in mV by the magnitude of the current step in A.

The estimates are 2.00 and 2.24 mΩ. Their difference is 0.24 mΩ. Hold the comparison if the second response instead comes from 1,000 milliseconds, even with identical numbers. A positive voltage change at the same positive step also calls for a polarity review before taking magnitudes.

## Resolve the direction under two error models

Give each voltage magnitude a ±1 mV bound. Give each current magnitude a ±0.5 A bound. Use the ratio of trial to baseline resistance and subtract one to obtain relative change.

| Assumption about current | Smallest change | Largest change |
|---|---:|---:|
| Independent errors | −4.14% | +30.90% |
| Same true current for both tests | +3.85% | +20.83% |

For independent errors the smallest ratio is (27/13)/(26/12) and the largest is (29/12)/(24/13). All quantities are positive, so each extreme occurs at a corner. Enumerating all sixteen corners gives those same endpoints.

With one common true step, current cancels. The bounds become 27/26 and 29/24 before subtracting one. Here the sign survives the full allowed voltage uncertainty.

Equal displayed steps alone cannot establish a common true current. Keep the test conditions, direction convention and error model alongside the percentage. The bounds are deterministic consequences of the supplied limits and carry no probability interpretation.

---

### Reproduction note

Original synthetic benchmark for [Battery Knee Lab](../../data_dictionary.md). Every input and assumption needed for the calculation appears above. The numbers are constructed test cases, with no measurements from a vehicle or laboratory and no operating recommendation.
