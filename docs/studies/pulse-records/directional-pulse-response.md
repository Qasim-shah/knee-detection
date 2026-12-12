# A direction difference shared by 50 pulse pairs reverses in ten of them

At 0.1 seconds, the negative pulse gives a smaller voltage-to-current change ratio than the following positive pulse in every pair of the LIC archive. At ten seconds the ordering holds in just 40 of the 50 pairs. The typical difference grows even as the exceptions appear.

## Define an observation horizon

For each recorded pulse take the voltage and current in the immediately preceding row as the baseline. At elapsed time t subtract those baselines from the recorded values. Divide the signed change in voltage by the signed change in current and multiply by one million for µΩ. Use samples 10, 100 and 1,000 within the pulse. Check the actual timestamps against 0.1, 1 and 10 seconds.

Subtract the positive-pulse ratio from the negative-pulse ratio within each pair. Take the median of the ten differences per file.

| °C | 0.1 s, µΩ | 1 s, µΩ | 10 s, µΩ | Positive differences at 10 s |
|---|---:|---:|---:|---:|
| 15 | −13.18 | −22.81 | −82.88 | 2 |
| 20 | −7.05 | −13.39 | −63.41 | 2 |
| 25 | −4.19 | −8.86 | −49.32 | 2 |
| 30 | −2.30 | −5.58 | −37.61 | 2 |
| 35 | −1.33 | −3.83 | −28.74 | 2 |

## Retain the exceptions

At one second there is one positive difference in each of the 25, 30 and 35 °C files. By ten seconds the 15 °C differences span roughly −102 to +163 µΩ. A median alone would suggest a uniform direction effect at every horizon.

The ratio includes changes accumulated up to the selected time and the two baselines occur at different points in the record. It cannot isolate a purely instantaneous resistance or disentangle direction from the fixed order of the measurements.

---

### Data and scope

Independent analysis of Robert Gray and Christopher Vagg’s [280 Ah prismatic LFP cell data](https://doi.org/10.5281/zenodo.20813753) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use capacity_hppc_entropy.zip for the TEMPEST LIC cell. Omit only separator rows with all four fields empty in the raw files. Temperature labels identify tests. The five temperatures do not represent five independent cells. In each XXC_hppc CSV classify readings above 1 A, below −1 A and between the two. Group consecutive equal classes. The 1,000-row runs are the twenty pulses, ordered as ten negative and positive pairs. Use the measured signs.
