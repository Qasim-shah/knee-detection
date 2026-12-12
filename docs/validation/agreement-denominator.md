# Four votes, two abstentions and a misleading tie

A dashboard gives two cells the same agreement score. On one cell every available method agrees. On the other, half the methods point to entirely different parts of the curve. Recover the evidence behind each score.

## Count the votes by hand

The four columns represent the fixed detector slots. A dash is an abstention. Take the median of available cycle numbers, truncate any fractional part, and count votes within five cycles of that integer, including the boundary. Divide the count by four.

| Case | Lines | Diagonal | Change point | Drop |
|---|---:|---:|---:|---:|
| Short | 100 | — | — | 104 |
| Split | 70 | 100 | 104 | 160 |
| Polarized | 40 | 42 | 158 | 160 |
| Edge | 100 | 111 | — | — |
| Empty | — | — | — | — |

Short and Split both yield cycle **102** with a score of **0.50**. In Short, availability is 2/4 and agreement among respondents is 2/2. In Split those fractions are 4/4 and 2/4. Multiplying availability by conditional agreement reconstructs the displayed score whenever anyone votes.

Polarized produces cycle **100** with a score of **zero**. The nearest vote is 58 cycles away. Empty also scores zero but has no candidate at all. Keep those states distinct.

## Audit the rounding boundary

Edge has a mathematical median of 105.5. At exactly that center, both votes are 5.5 cycles away. Truncation to 105 gives distances of five and six. One vote now counts, producing **0.25**. Raising the tolerance to six doubles that score without introducing any new observation.

## Improve a review table

Show the candidate list, integer center, nearest distance, number available and number within tolerance. Route unsupported centers to manual curve review. For an empty set, leave conditional agreement undefined. A fraction of agreeing algorithms measures agreement under a rule. Estimating the probability of a correct knee would require independent reference labels and an explicit definition of correctness.

---

Battery Knee Lab · Synthetic reference case for [\_consensus\_cycle](https://github.com/Qasim-shah/knee-detection/blob/20598a581599a73e2ccd20c78ca507eb16a91477/src/bkl/knee.py#L107). All values are invented for this check.
