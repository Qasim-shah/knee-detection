# Twelve internally consistent time series conceal an hour at a file boundary

Every elapsed time in twelve BatCAT exports agrees with a difference of timestamps within its own file. At the boundary between the second and third exports of each cell, two ways of placing the records on a common clock disagree by 3,600 seconds.

## Compare independent origins

Use the following sequences under Full cell characterization. Read the final test in each sequence as two files, suffix 1 followed by suffix 2.

- CEL-26-399 uses 1563, 1564, 1638, 1639 and 1640.
- CEL-26-401 uses 1567, 1568, 1635, 1636 and 1637.

In each CSV parse the offset-aware _time field. Subtract the first timestamp of that file and express the difference in seconds. Every result agrees with time/s at the exported precision and time/s strictly increases.

Now subtract the first timestamp of the entire cell sequence from each file’s first timestamp. Compare that elapsed span to the **first** step time/s in that file. The residual is zero to within two microseconds for the first two files and 3,600 seconds to the same tolerance for the remaining four, for both cells.

## Locate the discontinuity

For CEL-26-399, the timestamp gap from 1563 to 1564 is 0.012 s. From 1564 to 1638 it is 3,600.012 s. From 1638 to 1639 it returns to 0.012 s. The second cell has the same three gaps. By contrast, the much longer gap between the two parts of 1640 is 625,250.441423 s without another change in residual.

Retain each file’s elapsed axis and store the two candidate origins before combining histories. Step time decreases within files, so its first value is only a diagnostic for this export. An hour-sized discrepancy alone cannot distinguish a clock adjustment, a logging convention or a real interruption. Automatically subtracting an hour would settle a question that these columns leave open.

---

### Source and scope

Independent analysis of Sara Drvarič Talian, Martin Petit, Fabrizio Bernini, Thorben Sieling, Nicole Fleck and Robert Mitchell’s [BatCAT experimental characterization release](https://doi.org/10.5281/zenodo.21040207) (2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use LIB use-case → Full cell characterization → Full_Cells_IFPEN, CSV analysis files. Short numbers in the text identify MA-26 files ending in _1.csv unless otherwise specified. Cell and step labels follow the export. The results concern these records, without extrapolation to a population.
