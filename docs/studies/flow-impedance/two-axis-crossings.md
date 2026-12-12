# Reversing a frequency scan can select a different real-axis crossing

The 85 mL/min sheet in Flow-rates.xlsx contains two sign changes in the negative-imaginary column. A routine returning the first crossing would report about 30.64 mΩ when scanning down in frequency and 42.02 mΩ when scanning up. A single value without its frequency bracket is ambiguous.

## Enumerate before selecting

Read the rows in descending frequency order and inspect every adjacent pair. If their B values have strictly opposite signs, set the interpolation fraction to the first B divided by the first B minus the second B, with the entire difference in the denominator. Interpolate A at that fraction. Check that the weighted sum of the two B values is zero.

| Frequency bracket, Hz | Interpolated real part | Linear frequency | Log-frequency interpolation |
|---|---:|---:|---:|
| 34160.16 to 23261.72 | 30.644 mΩ | 24699.18 Hz | 24471.03 Hz |
| 0.0340661 to 0.0232146 | 42.023 mΩ | 0.02633 Hz | 0.02591 Hz |

The second frequency estimate interpolates the logarithms, then exponentiates. Both rules use the same fraction in the impedance plane. The large difference in real part arises from selecting a different crossing.

## Stress-test the extra crossing

All three flow sheets and both membrane sheets have the higher-frequency sign change. Only the 85 mL/min sheet has the additional crossing. Dropping the last point leaves a single sign change in every sheet.

The final pair in that sheet has B values of +0.2834 and −0.1140 mΩ. Independent perturbations bounded by 0.100 mΩ preserve both signs. At 0.114 mΩ the final reading can reach zero, so a strict sign change is no longer guaranteed. This is a sensitivity boundary derived from the numbers, without an assumed instrument error.

Return a list of brackets and the selection criterion. The extra crossing rests on one endpoint and these calculations cannot establish a physical explanation for it.

---

### Source and scope

Independent analysis of Sara Drvarič Talian, Martin Petit, Fabrizio Bernini, Thorben Sieling, Nicole Fleck and Robert Mitchell’s [BatCAT experimental characterization release](https://doi.org/10.5281/zenodo.21040207) (2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use the RFB use case, EIS characterization folder. In these workbooks A is real impedance in ohms, B is **minus** imaginary impedance, C is frequency in Hz, D is magnitude in ohms and E is phase in degrees. Sheet names identify recorded conditions.
