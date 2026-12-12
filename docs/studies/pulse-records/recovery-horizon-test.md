# A good one-minute recovery prediction can miss the longer tail

After each recorded pulse the LIC files include 1,200 seconds of low-current data. Three early voltage observations are enough to define an exponential prediction. The median error at four minutes stays below 0.15 mV in each file. By twenty minutes the same model has a median error over 1 mV everywhere.

## Freeze a model after three observations

Use each 12,000-row interval immediately after a pulse. Measure voltage at 60, 120 and 180 seconds from the last pulse timestamp. Let a be the change from 60 to 120 seconds and b the change from 120 to 180. For a single exponential with a constant offset, successive changes at equal spacings have a common ratio r = b/a.

All 100 records have 0 < r < 1 and absolute a greater than 10 µV. Predict the next change as br. For 1,200 seconds use the 120-second voltage plus b × (1 − r¹⁸)/(1 − r). Directly summing the projected changes gives the same result within 10⁻¹⁰ V.

| °C | Median absolute error at 240 s, mV | At 1,200 s, mV | Holding 180 s value until 1,200 s |
|---|---:|---:|---:|
| 15 | 0.149 | 1.919 | 2.051 |
| 20 | 0.138 | 1.727 | 1.846 |
| 25 | 0.126 | 1.661 | 1.777 |
| 30 | 0.109 | 1.382 | 1.572 |
| 35 | 0.104 | 1.169 | 1.689 |

## Separate the scoring horizons

The fitted curve improves the long-horizon median over holding the last reading in all five files. Its largest long-horizon error at 15 °C still reaches 5.396 mV. A short validation interval would conceal that limitation.

The target is a later observation, without assuming the cell has reached equilibrium. Drift, multiple relaxation components or the resolution of small differences could all influence the residual.

---

### Data and scope

Independent analysis of Robert Gray and Christopher Vagg’s [280 Ah prismatic LFP cell data](https://doi.org/10.5281/zenodo.20813753) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use capacity_hppc_entropy.zip for the TEMPEST LIC cell. Omit only separator rows with all four fields empty in the raw files. Temperature labels identify tests. The five temperatures do not represent five independent cells. In each XXC_hppc CSV classify readings above 1 A, below −1 A and between the two. Group consecutive equal classes. The 1,000-row runs are the twenty pulses, ordered as ten negative and positive pairs. Use the measured signs.
