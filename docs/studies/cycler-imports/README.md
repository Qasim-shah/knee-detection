# Checking battery cycler imports

A paired export can pass every row check and change integrated throughput by 13%. These analyses of public validation fixtures test elapsed time, charge balance, numerical precision, mass scaling and voltage-curve alignment. The source authors explicitly identify some files as containing known problems.

- [A thousandfold time correction leaves fourteen seconds unexplained](duration-scale.md)
- [Nineteen resets and one missing stretch of wall time](reset-repair.md)
- [Rounding a current column adds 13% to calculated throughput](paired-precision.md)
- [Two similar charge totals hide a 2.58-fold difference in normalization mass](mass-denominator.md)
- [Aligning the other end of a voltage curve reverses a comparison](curve-registration.md)

[Battery Knee Lab data dictionary](../../data_dictionary.md) · [Synthetic validation cases](../../validation/README.md)
