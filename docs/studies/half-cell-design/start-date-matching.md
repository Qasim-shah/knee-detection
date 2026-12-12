# Twenty-six matching date pairs use only twenty disjoint pairs

A join on electrode batch and start date produces 26 possible comparisons between GITT and GITT hold. Requiring each measurement to appear at most once reduces the total to 20. Widening the date window to 30 days recovers neither of the two remaining possible pairs.

## Find the largest disjoint comparison

Keep all 95 records for a study of scheduling, regardless of waveform flags. Take two programmes at a time. Within each electrode batch put the smaller group on the left, try every ordered selection of the same number of distinct files from the right and count pairs within the allowed absolute difference in calendar days. Keep the largest count. Sum these maxima across batches.

For exact dates there is a shortcut. Within each batch and date sum the smaller of the two file counts. A conventional inner join instead sums their products. In Si-AQ-1 all eight runs began on April 5, 2025. Each contrast yields four joined combinations but only two disjoint pairs.

| Programme contrast | Joined same day | Disjoint same day | Within 7 days | Within 30 days | Any date |
|---|---:|---:|---:|---:|---:|
| p-OCV vs p-OCV hold | 25 | 23 | 24 | 24 | 24 |
| p-OCV vs GITT | 21 | 18 | 20 | 22 | 23 |
| p-OCV vs GITT hold | 23 | 18 | 20 | 22 | 23 |
| p-OCV hold vs GITT | 22 | 19 | 20 | 22 | 23 |
| p-OCV hold vs GITT hold | 24 | 19 | 20 | 22 | 23 |
| GITT vs GITT hold | 26 | 20 | 20 | 20 | 22 |

## Which dates limit the hold comparison?

For GITT versus GITT hold the smallest maximum gap needed to use the entire smaller group is 62 days in LNMO-NMP-2 and 87 in NMC111-NMP-1. For the two pseudo-OCV programmes, five days suffice for the one unmatched LFP pair.

These are upper bounds for a design requiring distinct measurements within a contrast. Different contrasts can reuse files. Start dates do not certify a shared fixture, simultaneous conditions or usable waveforms. A waveform eligibility screen should precede final pair assignment.

---

### Data and reproducibility

Original analysis of [metadata.csv, version 3](https://doi.org/10.5281/zenodo.20086298) by Eibar Flores, Sridevi Krishnamurthi, Killian Stokes-Rodriguez, Julie Cathrine Guldahl, Charifa Hakim, Simon Clark, Nils Peter Wagner, Sergi Obrador Rey and Andrés Bernabeu-Santisteban. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [data dictionary and issue log](https://zenodo.org/records/20086298) define the electrode batches and four programmes. Use Public Labels for batches and Cycling Programme name for programmes. Each row describes a separate measurement file. No waveform values are used here.
