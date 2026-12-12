# How much of a discharge energy difference comes from lower mean voltage?

In MA-26-1638 the energy counter falls 15.03% between the first and last discharge segments in a six-step sequence. The corresponding charge decline is only 12.23%. A second record, MA-26-1635, shows an even larger discrepancy. An exact decomposition identifies the part that a charge-only comparison misses.

## Work in mWh and mAh

For Ns steps 3, 8, 13, 18, 23 and 28 use the final Energy discharge/W.h times 1,000 as E and Q discharge/mA.h as Q. The effective voltage V = E/Q is in volts. The median discharge current magnitude rises from approximately 0.114 to 4.559 mA in 1638 and from 0.104 to 4.157 mA in 1635.

Using subscripts a and b for steps 3 and 28, split the decline in E into two terms.

- Charge contribution = (Qa − Qb) × (Va + Vb)/2.
- Voltage contribution = (Va − Vb) × (Qa + Qb)/2.

This symmetric form averages the two possible orders of changing Q and V. Expanding the products cancels the cross terms.

| File | E at a → b, mWh | Charge contribution | Voltage contribution | Total decline |
|---|---:|---:|---:|---:|
| 1638 | 7.32019 → 6.21982 | 0.88073 | 0.21964 | 1.10037 |
| 1635 | 5.49149 → 4.05083 | 1.12225 | 0.31841 | 1.44066 |

## A useful counterexample inside the sequence

Energy decreases at every transition in both files. Voltage need not do so. From step 3 to 8 in 1638 the effective voltage actually rises from 3.66444 to 3.67559 V while charge falls enough to outweigh it.

The two contributions reconcile to the energy difference within 10⁻⁷ mWh using unrounded data. They describe counter arithmetic. The sequence changes current and history, so the partition cannot independently identify a physical cause.

---

### Source and scope

Independent analysis of Sara Drvarič Talian, Martin Petit, Fabrizio Bernini, Thorben Sieling, Nicole Fleck and Robert Mitchell’s [BatCAT experimental characterization release](https://doi.org/10.5281/zenodo.21040207) (2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use LIB use-case → Full cell characterization → Full_Cells_IFPEN, CSV analysis files. Short numbers in the text identify MA-26 files ending in _1.csv unless otherwise specified. Cell and step labels follow the export. The results concern these records, without extrapolation to a population.
