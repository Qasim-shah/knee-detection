# When does steady current minimize loss at fixed throughput?

Two half-hour segments carry a total of 4 Ah in absolute charge. At constant resistance, a steady 4 A has the smallest possible resistive loss. If the two segments have different resistances with the same arithmetic mean, another profile can beat that reference by 25%.

## Calculate the energy twice

Use two synthetic resistance descriptions. The first assigns 20 mΩ throughout. The second assigns 10 mΩ during the first half and 30 mΩ during the second. For each segment multiply 1,800 seconds by resistance in ohms and the square of current in amperes. Sum the two results in joules.

| First A | Second A | Signed Ah | Absolute Ah | Constant resistance J | Changing resistance J |
|---:|---:|---:|---:|---:|---:|
| 4 | 4 | 4 | 4 | 1,152 | 1,152 |
| 6 | 2 | 4 | 4 | 1,440 | 864 |
| 2 | 6 | 4 | 4 | 1,440 | 2,016 |
| 6 | −2 | 2 | 4 | 1,440 | 864 |

The two positive unequal profiles have identical RMS current. Reversing their order changes the second loss by 1,152 J. The final row also shows why comparing absolute throughput alone can mix different signed charge changes.

## Establish the minimum without trial and error

Write x for the magnitude in the first half. The second magnitude must be 8 − x for the required throughput, with x between zero and eight.

* At constant resistance, 36 times the sum of the two squared magnitudes simplifies to 1,152 + 72(x − 4)².
* With changing resistance, 18x² + 54(8 − x)² simplifies to 864 + 72(x − 6)².

Both squared terms are nonnegative. Enumerating all 801 choices in 0.01 A steps independently recovers the second minimum at 6 A.

The calculation assumes prescribed resistance independent of current and history. It is a reference test for energy accounting. It omits thermal dynamics, voltage limits and nonresistive losses and gives no prediction of temperature rise.

---

### Reproduction note

Original synthetic benchmark for [Battery Knee Lab](../../data_dictionary.md). Every input and assumption needed for the calculation appears above. The numbers are constructed test cases, with no measurements from a vehicle or laboratory and no operating recommendation.
