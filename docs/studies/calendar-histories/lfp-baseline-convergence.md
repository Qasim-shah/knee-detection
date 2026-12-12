# A five-point LFP separation nearly disappears by the first follow-up

Within each of the three LFP storage groups the two lowest-numbered cells start with higher discharge capacities than all three others. By day 39 the group means differ by less than one percent. Day-zero normalization carries that early separation into a comparison of apparent loss four months later.

## Inspect levels before ratios

Use the LFP table at temperature label 60. Sort cell numbers separately within each state-of-charge group. Compare the first two with the remaining three. The first pair is 7 and 8 for group 20, 25 and 26 for group 50, and 43 and 44 for group 100. This is an exploratory partition based on recorded IDs. It has no assigned manufacturing or experimental meaning.

At each visit compute 100 × (mean discharge of the pair / mean discharge of the other three − 1). Equivalently, express the difference in means as a percentage of the latter mean.

| Group | Day 0 | Day 39 | Day 59 | Day 84 | Day 120 |
|---|---:|---:|---:|---:|---:|
| 20 | +5.89% | +0.23% | −0.09% | −0.24% | −0.34% |
| 50 | +6.32% | +0.95% | +0.55% | +0.34% | −0.03% |
| 100 | +4.74% | −0.40% | −0.55% | −0.87% | −1.36% |

## Change the question explicitly

Now calculate each cell’s percentage loss to day 120 and compare the two subgroup means of those losses. Starting at day zero, the pair loses an extra 5.91, 5.84 and 4.98 points in group order. Starting at day 39, the differences shrink to 0.55, 0.92 and 0.84 points.

The same identifiers do not give a universal pattern. In LCO group 100 the pair starts 0.77% lower. The LFP comparison suggests showing the first interval separately when displaying normalized curves. A later reference excludes genuine early change as well as any baseline discrepancy. These data cannot distinguish those explanations.

---

### Source and scope

Independent calculations using Christian Geisbauer, Hans-Georg Schweiger and Yash Kotak’s [Experimental Calendar Ageing Data for Lithium-Ion Battery Chemistries](https://doi.org/10.5281/zenodo.6685365), version 3 ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use the six CSV tables. Temperature and state-of-charge labels follow the supplied columns. Ratios compare like capacity fields within a cell and require no assumption about the omitted capacity unit.
