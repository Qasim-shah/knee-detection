# A per-cycle lead at 119 takes until cycle 276 to repay the early deficit

In one pair of sodium-ion capacity records the narrower voltage window first delivers more discharge capacity at cycle 119. By then it has accumulated a deficit of almost 589 mAh/g. Another pair in the same release never shows a positive difference on any common cycle.

## Track the balance without normalizing

Use Figures 11a-1 and 11a-2 separately. In each table subtract the wider-window column from the narrower-window column at the same cycle number. Keep every cycle where both observations exist, including the periodic high-capacity observations. Accumulate the signed differences beginning at cycle one.

The table below reports the running balance in mAh/g, using each figure’s stated mass normalization. Positive means the cumulative sum is larger in the narrower window.

| Through cycle | NaPF6 in EC:DEC | NaPF6 in EC:PC:DMC + FEC |
|---|---:|---:|
| 52 | −387.57 | −597.03 |
| 104 | −579.79 | −1279.65 |
| 156 | −564.06 | −2041.13 |
| 208 | −376.29 | −2824.86 |
| 260 | −88.64 | −3603.50 |
| 313 | +213.03 | −4390.95 |

## Check three different crossing rules

For EC:DEC the cumulative minimum is −588.658 mAh/g at cycle 118. The next observation is positive on a per-cycle basis, but cycles 157 and 158 favour the wider window again. From cycle 159 onward every available per-cycle comparison favours the narrower window. The cumulative balance finally moves from −1.566 at 275 to +4.428 at 276.

As a check, separately total each capacity column through every prefix and subtract the two sums. This reproduces the entire running balance. The second pair has 313 populated comparisons and no crossover.

The answer depends on the observation horizon and the specific pair. A cumulative capacity sum gives each recorded cycle one entry irrespective of its duration or voltage. It cannot be interpreted as energy delivered or as a recommendation for an operating window.

---

### Data and reproducibility

Independent analysis of Sebastian Büchele’s [sodium manganese hexacyanoferrate dataset](https://doi.org/10.5281/zenodo.14359482), Zenodo v1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [record](https://zenodo.org/records/14359482) identifies the associated work by Büchele and colleagues. Use the semicolon-delimited tables named by figure, preserving empty fields and the printed cycle numbers. Capacities are in mAh/g. These are individual published series without a population uncertainty estimate.
