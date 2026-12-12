# Which real impedance readings separate four temperature groups?

At 992.851 Hz every cell and state-of-charge combination shows decreasing real impedance across the four temperature labels. Yet one comparison between the 0 and 5 °C groups reverses when the two observations can come from different cells or charge levels. The distinction changes the number of qualifying frequencies from 56 to 45.

## Require a margin in milliohms

Consider each frequency separately. In order of increasing temperature compare 0 with 5, 5 with 25 and 25 with 45 °C. For each pair subtract the warmer real impedance from the colder one.

For a paired test take the minimum difference across the nine matching cell and charge labels. For an unrestricted test subtract the warm group’s maximum from the cold group’s minimum. This agrees with evaluating all 81 combinations of observations for that temperature pair.

Use the smallest of the three margins at each frequency. A strictly positive margin means the ordering holds throughout.

| Frequency in Hz | Paired margin in mΩ | Unrestricted margin in mΩ |
|---|---:|---:|
| 992.851 | 0.04098 | −0.03440 |
| 98.8533 | 0.09570 | 0.01146 |
| 9.84407 | 0.35844 | 0.16615 |
| 0.980361 | 0.39435 | 0.34894 |
| 0.012245 | 0.42016 | 0.36772 |

## Where is the largest separation?

The unrestricted test passes at 45 successive grid points from 248.756 down to 0.00972284 Hz. At its largest minimum margin, 0.012245 Hz, the three gaps are 0.73190, 1.61506 and 0.36772 mΩ. The 25 versus 45 °C pair limits the overall separation there.

The paired test passes at 56 points, including a short high-frequency interval separated from the longer run. Choosing a feature after inspecting the entire grid makes this an in-sample description. The margins cover three cells, three charge labels and four nominal temperatures. They do not establish thermometer accuracy, a continuous frequency bound or generalization to another cell.

---

### Data and reproduction

Original secondary analysis of Robinson Medina, Alessio Alberto Lodge, Feye Hoekstra, Steven Wilkins, Damian Cupid, Akzhan Bekzhanov, Dominik Dvorak, Hansjörg Kapeller, Joze Moskon, Igor Mele and Tomaž Katrašnik, [Characterization, ageing and post-mortem dataset of commercial 58Ah prismatic NMC cells](https://doi.org/10.5281/zenodo.25019208), v2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use 3_Characterization.7z and its README_characterization.md. The [record overview](https://zenodo.org/records/25019208) describes three pristine cells, 4, 6 and 15. These calculations describe the released tables and do not generalize to other cells. Use only the twelve impedanceData CSVs inside EIS. Each contains three spectra, labelled 10%, 50% and 90% state of charge. Multiply real and imaginary components by 1,000 to convert Ω to mΩ. All 36 frequency lists match in file order. Use the first 71 rows of each spectrum, which have distinct frequency labels. Exclude the ten repeated rows at 0.00873428 Hz.
