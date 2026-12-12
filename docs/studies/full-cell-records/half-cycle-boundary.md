# A half-cycle maximum hides a 15.8% decrease at the end of a current sequence

For MA-26-1639, a charge counter read at the end of half-cycle 12 is slightly larger than the counter at the first positive test step. Read it at the end of the high-current segment within that half-cycle and the comparison changes sign. MA-26-1636 shows the same boundary problem.

## Separate the recorded segments

Use Q charge/mA.h on the last row of each Ns step. Compare steps 4, 9, 14, 19, 24 and 29. In 1639 the values are 1.984904, 1.972195, 1.951107, 1.894278, 1.809206 and 1.671170 mAh. The first and last of these are the endpoints of the comparison, with the first used as denominator.

Steps 29, 31 and 32 all have half-cycle label 12. Step 30 has zero recorded current. In 1639 the median current falls from 4.560 mA in step 29 to 0.228 mA in step 31. The cumulative charge continues to grow.

| File | Charge at 29, mAh | Charge at 32, mAh | Change from step 4 at 29 | Change from step 4 at 32 |
|---|---:|---:|---:|---:|
| 1639 | 1.671170 | 1.991776 | −15.81% | +0.35% |
| 1636 | 1.456103 | 1.725333 | −16.52% | −1.08% |

## Check the extra amount independently

Sum dq/mA.h over steps 31 and 32. The increments total 0.320586 and 0.269211 mAh, respectively. Both agree with the change in cumulative counters within 0.001 mAh.

Use the segment endpoint for an analysis restricted to that current, and the longer window for the combined amount. Save the step label with the value. Neither percentage is a degradation estimate. Current, preceding history and endpoint definitions change along the sequence.

---

### Source and scope

Independent analysis of Sara Drvarič Talian, Martin Petit, Fabrizio Bernini, Thorben Sieling, Nicole Fleck and Robert Mitchell’s [BatCAT experimental characterization release](https://doi.org/10.5281/zenodo.21040207) (2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use LIB use-case → Full cell characterization → Full_Cells_IFPEN, CSV analysis files. Short numbers in the text identify MA-26 files ending in _1.csv unless otherwise specified. Cell and step labels follow the export. The results concern these records, without extrapolation to a population.
