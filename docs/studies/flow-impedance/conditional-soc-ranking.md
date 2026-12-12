# Twelve frequency points preserve the same leading magnitude under eight readings of the table

In SoC.xlsx the supplied magnitude does not agree with the one computed from the real and imaginary components. A narrower question can still be answered. Where does the sheet labeled 1.7% have a larger magnitude than both alternatives regardless of which representation is read from each sheet?

## Require a common grid and allow disagreement

Use the 32 frequencies present in all three sheets. The 49.5% sheet extends to lower frequencies, which are excluded. For each sheet and frequency take two candidates in mΩ, 1000 times D and 1000 times the square root of A² + B². Keep the smaller and larger as bounds on the two possible readings.

Subtract the larger of the two other sheets’ upper bounds from the lower bound for 1.7%. A positive margin means the ordering holds even when each sheet uses a different representation. As a separate test, enumerate all eight combinations of one candidate per sheet. The two procedures agree at all 32 points.

| Frequency | Worst margin for 1.7% over the other two |
|---|---:|
| 341.7969 Hz | −3.099 mΩ |
| 232.0545 Hz | +0.305 mΩ |
| 3.40414 Hz | +32.999 mΩ |

The twelve lowest common frequencies, from 232.0545 through 3.40414 Hz in descending order, all have positive margins. None of the higher points does.

## Why a single-column ranking overstates agreement

Reading only the computed rectangular magnitudes puts 1.7% first at 20 of 32 frequencies. Reading only D puts it first at 16. At 1582.031 Hz the rectangular values put 1.7% above 94.0% by about 1.876 mΩ, while D puts it below by about 0.006 mΩ.

These are conditional comparisons of labeled sheets. The bounds reflect two supplied representations and carry no probability interpretation. They cannot verify that either candidate is correctly attributed to a physical state. Keep the ranking separate from any physical inference until the source labels are resolved.

---

### Source and scope

Independent analysis of Sara Drvarič Talian, Martin Petit, Fabrizio Bernini, Thorben Sieling, Nicole Fleck and Robert Mitchell’s [BatCAT experimental characterization release](https://doi.org/10.5281/zenodo.21040207) (2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use the RFB use case, EIS characterization folder. In these workbooks A is real impedance in ohms, B is **minus** imaginary impedance, C is frequency in Hz, D is magnitude in ohms and E is phase in degrees. Sheet names identify recorded conditions.
