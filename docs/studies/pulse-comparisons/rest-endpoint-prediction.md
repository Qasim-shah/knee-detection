# Estimating a five-minute rest voltage with two earlier readings

A log cut off two minutes into a five-minute rest leaves the next baseline unknown. Carrying the last value forward misses the measured endpoint by more than 20 mV in 163 of 429 rests. Adding the voltage gained during the previous minute brings all 429 errors inside that illustrative tolerance.

## A test using withheld endpoints

For every full three-second Step ID 2 discharge take the following Step ID 3 rest in the record sheet. Read voltages relative to the start of that rest. Hold out the value at 300 s and check it against the step sheet’s final voltage. Compare two estimates available at 120 s.

* Carry forward the reading at 120 s.
* Add the observed gain from 60 to 120 s once more, giving twice the 120 s voltage minus the 60 s voltage.

| Source group | Rests | Median absolute error carrying forward | Median absolute error using gain | Signed error range using gain |
|---|---:|---:|---:|---:|
| Sodium 16 V | 169 | 7.5 mV | 3.8 mV | −14.9 to +3.8 mV |
| Sodium 14.4 V | 105 | 7.5 mV | 3.7 mV | −18.7 to +3.8 mV |
| Lead-acid | 155 | 33.5 mV | 3.7 mV | −14.9 to +11.3 mV |

Signed error is measured minus estimated. Of the 163 large carry-forward errors, 154 occur in the lead-acid group. Even waiting until 240 s and using that value directly leaves one lead-acid error above 20 mV.

## Interpret the shortcut narrowly

The second estimator credits one extra minute of recent change despite three minutes remaining. That discounts the later rate of recovery. Its slight tendency to overshoot in the sodium records is visible in a median signed error of −3.7 mV for each group.

This is a retrospective comparison on complete rests. The formula was examined on the same archive used to report the results. There is no independent validation across devices or naturally interrupted sequences. A reconstructed value should carry an estimate flag and a record of its two inputs. The target is a timed reading, with no assumption of equilibrium.

---

### Source and scope

Independent calculations on Tomáš Finsterle, Jan Kasper, Šárka Paušová and Karel Bouzek’s [pulse-discharge records](https://doi.org/10.5281/zenodo.17459188) (2025, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). File numbers refer to the integer after D_000 in the version 1 export. Temperatures are the source labels unless specifically identified as readings. These results describe the archived sequences only.
