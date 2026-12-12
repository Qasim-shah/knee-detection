# The best constant membrane gain still leaves a 1.989% error

A single multiplier can make the two membrane magnitude curves look similar. It cannot keep the largest relative error below 1% on their shared grid. Two measured ratios are enough to prove the limit, and the phase comparison shows a further discrepancy that a positive multiplier cannot change.

## Solve for the smallest possible maximum

Use the 45 matching frequencies in Membranes.xlsx. Form the ratio r of column D in membrane1 to column D in membrane2 at each frequency. Multiplying the second series by g and taking the first as the target gives relative error g/r − 1.

The smallest ratio is 1.133830 at 500097.7 Hz. The largest is 1.179851 at 45.50971 Hz. Call them b and c. As g increases, the overestimate at b grows and the underestimate at c shrinks. Balancing those two errors gives g = 2bc/(b + c), or **1.156383**. Every intermediate ratio gives a smaller or equal absolute error. The resulting worst relative error is (c − b)/(c + b), or 1.98908%.

Checking all 45 rows reproduces that bound. Changing the gain by 0.01% in either direction increases the worst discrepancy.

## Inspect a quantity unaffected by gain

Take column E in membrane1 minus column E in membrane2 in degrees. The signs change between 107.3473 and 73.24219 Hz. In the fifteen highest-frequency observations the median difference is −0.505°. In the fifteen lowest it is +0.301°. The real parts also differ in absolute terms, with median differences of 3.842 and 6.399 mΩ in those same bands.

If the goal is a compact magnitude comparison, report the target direction, fitted gain and error bound together. If phase matters, a single positive gain leaves the phase differences untouched. The result applies only at measured frequencies and says nothing about whether the discrepancies exceed experimental uncertainty.

---

### Source and scope

Independent analysis of Sara Drvarič Talian, Martin Petit, Fabrizio Bernini, Thorben Sieling, Nicole Fleck and Robert Mitchell’s [BatCAT experimental characterization release](https://doi.org/10.5281/zenodo.21040207) (2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use the RFB use case, EIS characterization folder. In these workbooks A is real impedance in ohms, B is **minus** imaginary impedance, C is frequency in Hz, D is magnitude in ohms and E is phase in degrees. Sheet names identify recorded conditions.
