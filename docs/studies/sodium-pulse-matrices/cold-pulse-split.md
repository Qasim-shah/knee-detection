# A battery-number split leaks two complete cold-test files

Suppose a train/test split assigns batteries 1 and 3 to training and batteries 2 and 4 to evaluation. At the −5 °C label that split copies every evaluated pulse record into training. The battery numbers differ, but the extracted CSV bytes within each size class are identical.

## Verify the actual members

Use both ZIP archives. In their enhanced pulse folders, select filenames beginning with Pulse_data_temp-5_ and repeat for temp25 as a control. Compare uncompressed members including the header and line endings. The digests below give the first 16 hexadecimal characters of SHA-256 for quick identification. The equality test uses the entire byte arrays.

| Label | Battery numbers | Data rows per file | Digests in battery order |
|---|---|---|---|
| −5 °C | 1, 2 | 123214 each | 9c88a07d9c2e01c0 twice |
| −5 °C | 3, 4 | 127274 each | 7af5df8a335aad85 twice |
| 25 °C | 1, 2 | 131664 and 131965 | 97968feaed448ed3 and 5bdf85ea50fb8535 |
| 25 °C | 3, 4 | 131884 and 131224 | fe0f6fc9dd9318d6 and 02f998bb21cfe4c8 |

The eight files contain 1,027,713 data lines after subtracting headers. Counting each distinct file once leaves 777,225. In both archives the ZIP directory also gives eleven distinct size-and-CRC pairs across twelve pulse files. That preliminary screen alone would be insufficient to prove equality.

## Preserve the unit of evaluation

Build a table of original paths, full digests and proposed fold assignments before windowing the signals. Reject a split if a digest appears in more than one fold. Keep both aliases in the inventory. A comparison requiring two independent cold replicates of either size cannot be supported with these exports alone.

Byte equality cannot identify which battery supplied the trace. Conversely, the four different warm files establish distinct contents without proving physical independence. The example tests a hypothetical split and makes no claim about the authors’ training procedure.

---

### Source and scope

Independent analysis of Shuquan Wang, Feng Gao, Hao Tian, Yusen Zhang and Wenjia Pan’s [sodium-ion pulse data](https://doi.org/10.5281/zenodo.13836819) (2024, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)), associated with their [state-of-charge study](https://doi.org/10.1016/j.est.2024.112571). File labels identify the source exports. These checks concern the data and do not evaluate the published model.
