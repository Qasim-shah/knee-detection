# One missing current reading hides an eight-watt-hour range

A synthetic 16-second record reports zero net energy on the usable intervals. With an explicit bound on the missing current, the complete record could show anything from 4 Wh absorbed to 4 Wh exported. The absolute energy passing through the system has a different range.

## Keep missing time visible

Voltage is 100 V throughout. At seconds 0, 4, 8, 12 and 16 the currents in amperes are 36, 18, missing, −18 and −36. Positive means export. Interpolate power linearly only across consecutive available endpoints with separation at most four seconds. Do not skip over an absent reading.

The first interval exports 100 × 27 × 4 / 3,600 = 3 Wh. The last absorbs 3 Wh. Report 8 of 16 seconds covered. If the gap threshold were three seconds, no interval would qualify and even the observed net would be undefined.

## Bound possible completions

For a sensitivity calculation only, assume the missing value x can be any current from −36 to +36 A and restore the two adjacent linear segments. Adding their signed trapezoid areas gives x/9 Wh. Every value between −4 and +4 Wh is attainable.

For absolute energy, split the segment that changes sign into triangles at its zero. With u = |x|, the full absolute energy in Wh is

**6 + (18 + u)/18 + (18² + u²)/(18 × (18 + u)).**

This simplifies to 8 + u²/[9 × (18 + u)], which increases with u for u ≥ 0.

| Missing A | Export Wh | Absorption Wh | Absolute Wh |
|---:|---:|---:|---:|
| −36 | 3.333 | 7.333 | 10.667 |
| 0 | 4 | 4 | 8 |
| +36 | 7.333 | 3.333 | 10.667 |

An independent integration over all 73 integer completions reproduces the formulas. The continuous bounds depend on the stated current range and interpolation assumption. Keep the eight observed seconds separate from every completed scenario, including the zero-current case.

---

### Reproduction note

Original synthetic benchmark for [Battery Knee Lab](../../data_dictionary.md). Every input and assumption needed for the calculation appears above. The numbers are constructed test cases, with no measurements from a vehicle or laboratory and no operating recommendation.
