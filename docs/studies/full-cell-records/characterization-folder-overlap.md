# A directory split exposes all 30 full-cell CSV signatures in training

A tempting test of transfer is to hold out the Full cell characterization directory and train on electrode characterization. In the BatCAT release every held-out CSV has two matching entries in the other view. Even a perfectly separated list of paths can leak the measurement being scored.

## Inventory the ZIP before extracting examples

List all CSV entries in D1.3_Repository.zip. For each entry form a key from its final filename, uncompressed byte count and ZIP CRC-32. Retain the parent folders separately. There are 321 paths but only 261 keys. Of these, 231 appear once and 30 occur three times. The check 231 + 3 × 30 = 321 accounts for every path.

Take the 30 signatures under Full cell characterization. Each also occurs under Graph_IFPEN. Fifteen occur a third time under NMC_IFPEN and the other fifteen under LFP_IFPEN. The full-cell copies alone total 691,300,094 bytes uncompressed.

## A direct check on the first triple

Read all three MA-26-1563_1.csv entries for CEL-26-399. Each has 6,453,645 bytes. Direct byte comparisons succeed. Their shared SHA-256 is

    8f9a7af0a9ae02af5d5e7e8ddee0188fb3269106025e289ee87ced2728b1d7b3

This confirms one exact overlap. CRC and length are screening evidence for the others. They cannot establish byte identity by themselves, and distinct keys can still contain related runs or differently formatted copies.

## Keep provenance without counting it as replication

Build a table mapping each candidate signature to all of its paths. Keep matches on the same side of a split pending full hash checks. Group related tests by cell when the objective is transfer to unseen cells. Directory views remain valuable for finding associated metadata, but their names alone cannot supply an independent evaluation here.

---

### Source and scope

Independent analysis of Sara Drvarič Talian, Martin Petit, Fabrizio Bernini, Thorben Sieling, Nicole Fleck and Robert Mitchell’s [BatCAT experimental characterization release](https://doi.org/10.5281/zenodo.21040207) (2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Use LIB use-case → Full cell characterization → Full_Cells_IFPEN, CSV analysis files. Short numbers in the text identify MA-26 files ending in _1.csv unless otherwise specified. Cell and step labels follow the export. The results concern these records, without extrapolation to a population.
