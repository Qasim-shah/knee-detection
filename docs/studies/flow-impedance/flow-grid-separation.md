# The two strongest individual frequencies make a weaker pair

Among 45 frequencies in Flow-rates.xlsx, 0.0232146 and 0.0734258 Hz give the two largest minimum separations when inspected individually. Taking those two together yields a minimum distance of 1.280 mΩ. A search across every pair raises the distance to 1.431 mΩ by replacing the second frequency.

## Define the objective

At one frequency represent each of the 19, 47 and 85 mL/min records by its A and B values in milliohms. Compute the Euclidean distance between each pair of records. Score the frequency by the smallest of those three distances. A high score requires all three records to be distinct.

For two frequencies concatenate the two coordinates from each, giving four coordinates per record. Equivalently, square each pairwise distance from the first frequency, add the square of the corresponding distance from the second and take a square root. Then take the minimum. Evaluate all 990 distinct frequency pairs.

| Selection, Hz | Minimum distance, mΩ |
|---|---:|
| 0.0232146 alone | 0.949 |
| 0.0734258 alone | 0.858 |
| Both individually strongest | 1.280 |
| 0.0232146 and 0.1583615 | 1.431 |

In the best pair the distances for 19 versus 47, 19 versus 85 and 47 versus 85 are 2.632, 3.675 and 1.431 mΩ. The last comparison sets the score. Optimizing the two frequencies jointly lets the second contribute where separation is most needed.

## Restrict the available grid

If the final frequency is omitted, 0.0734258 Hz becomes the strongest single choice. Restricting the search to the thirty highest frequencies gives a best single distance of just 0.098 mΩ at 45.50971 Hz. Using only the imaginary coordinate instead changes the best pair back to the two individually strongest frequencies listed above.

This objective rewards raw distance on three observed traces. It ignores frequency-dependent noise, acquisition time and repeatability. The selection has no held-out classification guarantee.

---

### Source and scope

Independent analysis of Sara Drvarič Talian, Martin Petit, Fabrizio Bernini, Thorben Sieling, Nicole Fleck and Robert Mitchell’s [BatCAT experimental characterization release](https://doi.org/10.5281/zenodo.21040207) (2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use the RFB use case, EIS characterization folder. In these workbooks A is real impedance in ohms, B is **minus** imaginary impedance, C is frequency in Hz, D is magnitude in ohms and E is phase in degrees. Sheet names identify recorded conditions.
