# Reproducing data in "Chromosome-level genome assembly of Cornus officinalis reveals the evolution of loganin biosynthesis" with a random number generator

**Summary**

- The sheet "Data s12" of the paper's `Supplementary Data.xlsx` (340 rows, S001–S340, 339 columns) is reproduced cell by cell by one program seeded once with 42 (legacy NumPy `RandomState`): 114,919 of 114,919 published cells that can be compared, the 336 numeric columns and the two label columns (tissue `H`, `Phenotypic traits`), at their printed precision.
- The recipe is a standard-normal column of 340 values plus 4 (`loganin (concentration)(µM)`), a uniform 10–90 column (`methylation level(%)`), two `choice` columns (five tissue labels, three trait labels) and 334 standard-normal `Feature_NNN` columns, drawn one after the other in column order from a single stream.
- The article never mentions this sheet: its text cites Data S1–S6 only. Its only nearby sentence is "The multiomics analysis detailed process is described in Methods S5–S12.", and the supplementary methods (checked in the local copy) do not describe a 340-sample table. The study describes sequencing of one tree.
- The screen itself matched 46 blocks (15,334 values) of this sheet; extending the same stream covers all 334 Feature columns (113,560 values) and both label columns.

## Paper

Xiang Zhang, Jiangbo Xie, Jiadong Wu, Haoyu Zhang, Zhelun Jin, Qing Liu, Deqiang Zhang. "Chromosome-level genome assembly of Cornus officinalis reveals the evolution of loganin biosynthesis". *Horticulture Research* 13(1), uhaf259 (2026). DOI: [10.1093/hr/uhaf259](https://doi.org/10.1093/hr/uhaf259). Europe PMC: [PMC12860560](https://europepmc.org/article/PMC/PMC12860560).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

`Supplementary Data.xlsx` is the file `Supplementary Data.xlsx` of the paper's web material (`web_material_uhaf259.zip`). Its sheets are Data S1–S6 (cell A1 of the workbook sheet Data S6, not the article, reads "Syntenic Analysis  of the loganin biosynthesis cluster across plant genomes"), Data S7–S11 (small tables of 9 rows, e.g. "CO2 assimilation (%)" for genotypes WT and OE-2) and "Data s12". The last has the header

`SampleID | H | loganin (concentration)(µM) | Phenotypic traits | methylation level(%) | Feature_001 … Feature_334`

with 340 rows. `SampleID` runs S001–S340; `H` takes the values leaf, root, stem, seed, fruit (the S001 cell is blank); `Phenotypic traits` takes low, middle, high; the rest are numbers. The CSV in this repository is a transcription of the whole sheet with the paper's column names.

What the paper says:

- The article text cites Data S1–S6 and never Data S12 (`checks.py`, item 6). The sheet has a header row and no title or note.
- Materials and methods, "Genome sequencing": "The multiomics analysis detailed process is described in Methods S5–S12." In the supplementary methods, Method S5–S12 cover gene prediction, phylogeny, expression, WGD, TPS/P450 trees, transcription factors, intron/exon quantification and WGBS; none mentions loganin concentrations, tissue/trait labels or "Feature" columns.
- Materials and methods, "Plant materials": the study used "a healthy female C. officinalis tree"; RNA-seq and methylation sequencing were done on five tissues "all harvested from the same individual".
- Data availability: "The gene sequence data and raw sequence data generated in this study have been deposited in the Genome Sequence Archive at the National Genomics Data Center as a BioProject number PRJCA041456."

The article text does not say whether the sheet holds measurements, simulated or example data.

## Finding

```python
import numpy as np
np.random.seed(42)
H        = np.random.choice(['leaf', 'root', 'stem', 'seed', 'fruit'], 340)
_        = np.random.randn(340)                      # 340 normals that are not a column of the sheet
loganin  = np.round(4 + np.random.randn(340), 3)     # loganin (concentration)(µM)
traits   = np.random.choice(['high', 'middle', 'low'], 340)   # Phenotypic traits
methyl   = np.round(np.random.uniform(10, 90, 340), 2)        # methylation level(%)
features = np.round(np.stack([np.random.randn(340) for _ in range(334)], axis=1), 3)  # Feature_001..334
```

- `loganin (concentration)(µM)` is `4 + z` with z standard normal (mean 3.948, sd 1.024 in the sheet); `methylation level(%)` is `10 + 80u` with u uniform (range 10.40–89.95); all 334 `Feature_NNN` columns are standard normal (pooled mean 0.0005, sd 1.0011).
- Values are printed to 3 decimals (loganin, Features) and 2 decimals (methylation); trailing zeros are dropped in the sheet. Every printed value equals `round(generated, d)`; `compare.csv` shows the exact generated values.
- Both label columns are the same stream: `choice` draws integers and indexes the list in the order shown. The labels are unrelated to the loganin value (`checks.py`, item 4).
- Blocks follow each other in the order of the sheet's columns, with no gaps except one block of 340 normals (see "Not explained"). Derived columns: none; every column is a direct draw.
- The paper does not say these values were simulated.

Run `python replay.py`. Its last line is:

`114919 of 114919 claimed cells reproduced at the printed precision (336 numeric columns, 2 label columns).`

## Published vs generated values

First five and last three rows of 7 of the 339 columns; all columns and rows are in `compare.csv` (triplets `<column>_published`, `_generated` (exact), `_diff`). Numbers are shown with fixed decimals.

<table>
<tr><th rowspan="2">SampleID</th><th colspan="2">H</th><th colspan="2">loganin (concentration)(µM)</th><th colspan="2">Phenotypic traits</th><th colspan="2">methylation level(%)</th><th colspan="2">Feature_001</th><th colspan="2">Feature_002</th><th colspan="2">Feature_334</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>S001</td><td>(blank)</td><td>seed</td><td>4.543</td><td>4.543</td><td>middle</td><td>middle</td><td>14.57</td><td>14.57</td><td>-0.994</td><td>-0.994</td><td>0.372</td><td>0.372</td><td>-0.308</td><td>-0.308</td></tr>
<tr><td>S002</td><td>fruit</td><td>fruit</td><td>5.035</td><td>5.035</td><td>high</td><td>high</td><td>52.49</td><td>52.49</td><td>-0.031</td><td>-0.031</td><td>-0.790</td><td>-0.790</td><td>1.670</td><td>1.670</td></tr>
<tr><td>S003</td><td>stem</td><td>stem</td><td>1.792</td><td>1.792</td><td>middle</td><td>middle</td><td>84.93</td><td>84.93</td><td>-1.960</td><td>-1.960</td><td>1.195</td><td>1.195</td><td>0.587</td><td>0.587</td></tr>
<tr><td>S004</td><td>fruit</td><td>fruit</td><td>4.361</td><td>4.361</td><td>low</td><td>low</td><td>13.15</td><td>13.15</td><td>2.061</td><td>2.061</td><td>-1.121</td><td>-1.121</td><td>0.694</td><td>0.694</td></tr>
<tr><td>S005</td><td>fruit</td><td>fruit</td><td>3.730</td><td>3.730</td><td>low</td><td>low</td><td>19.77</td><td>19.77</td><td>-1.193</td><td>-1.193</td><td>-0.402</td><td>-0.402</td><td>-0.728</td><td>-0.728</td></tr>
<tr><td>S338</td><td>seed</td><td>seed</td><td>4.214</td><td>4.214</td><td>high</td><td>high</td><td>52.82</td><td>52.82</td><td>1.225</td><td>1.225</td><td>-0.028</td><td>-0.028</td><td>0.879</td><td>0.879</td></tr>
<tr><td>S339</td><td>fruit</td><td>fruit</td><td>4.267</td><td>4.267</td><td>middle</td><td>middle</td><td>27.22</td><td>27.22</td><td>0.038</td><td>0.038</td><td>0.335</td><td>0.335</td><td>0.922</td><td>0.922</td></tr>
<tr><td>S340</td><td>seed</td><td>seed</td><td>3.599</td><td>3.599</td><td>middle</td><td>middle</td><td>10.97</td><td>10.97</td><td>0.136</td><td>0.136</td><td>-0.947</td><td>-0.947</td><td>0.690</td><td>0.690</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. The sheet has 340 rows, 339 columns and one blank cell (`H` of S001); `SampleID` runs S001–S340 in order.
2. Printed precision: loganin has 3 decimals (292 cells; the other 48 have fewer because trailing zeros are dropped), methylation 2 (308 cells), Features 3 (102,183 of 113,560 cells), consistent with a fixed-decimal rounding of continuous values.
3. The 113,560 Feature values have skewness -0.014 and excess kurtosis -0.002; every column mean lies within 0.2 of zero and every sd between 0.903 and 1.100.
4. The 55,611 Feature pairs have a maximum |r| of 0.218, and no Feature correlates with loganin (max |r| 0.181) or methylation (max |r| 0.155). The three `Phenotypic traits` groups have fully overlapping loganin ranges (low 1.922–6.644, middle 1.341–6.539, high 0.519–6.357), so the label is not derived from the concentration.
5. Methylation values are spread evenly over 10–90 (counts per eighth of the range 48, 41, 34, 45, 48, 43, 40, 41).
6. The article text cites Data S1–S6 and not Data S12.

## Not explained

- **`H` of S001** is blank in the sheet; the stream gives `seed`. It is not counted among the claimed cells. It may be an intentionally inserted missing value; the paper does not say.
- **A block of 340 standard normals** is drawn between the tissue labels and loganin (`python replay.py --layout`). It is not a column of this sheet and no other sheet matched. It might have been a column dropped before export; this is not verified.
- **What the table is.** Whether the sheet is a placeholder, an example for a machine-learning workflow or a real data table, and why it carries the name "Data s12", is not stated anywhere I could read.
- Data S1–S11 were screened by the original run and no other sheet matched (`screen/run_meta.json`: one finding, 2,350 sequences tested in this workbook, 46 matched blocks all in Data s12).

## Open checks

- The supplementary methods and figures were read as text (`sources/`); the published PDF figures were not examined for a plot of this sheet.
- No earlier version (thesis, preprint) of this work by the authors was searched for.
- The paper's statistics were not recomputed: it reports none that use the 340 samples.

## Technical notes

- Legacy NumPy `RandomState(42)`. `choice(list, 340)` is `randint(0, k, 340)` on 32-bit words with masked rejection: the tissue labels use words 0–553 (214 rejected), the trait labels words 2358–2825 (128 rejected). `randn` uses the polar method on pairs of doubles (two words each).
- Normals begin at double 277 (the 340 unused ones: doubles 277–730), loganin is doubles 731–1178, the trait labels follow at word 2358 (= double 1179), methylation is doubles 1413–1752, and the Feature normals follow from double 1753 (the first two attempts are rejected by the polar method). The screen's stream positions (552 for loganin, 1346 for Feature_001, 340 apart) are positions in the odd-aligned normal stream of seed 42.
- The automatically generated kit in `rngdetect_replay_kit/` (section "Generator details") lists 40 of the screen's 46 blocks (13,600 values, one column per block, each reseeded); `replay.py` here is the single-program version covering the whole sheet.
- `python replay.py --layout` recomputes these offsets from the raw words and checks the labels against them.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-17).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.

This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | /media/dan/24tb/corpora/pmc_oa_extra/archives/PMC12860560.1/web_material_uhaf259.zip.contents/Supplementary Da | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(4, 1, 892)` | — | 552–891 | 340 of 340 |
| F1B2 | /media/dan/24tb/corpora/pmc_oa_extra/archives/PMC12860560.1/web_material_uhaf259.zip.contents/Supplementary Da | `np.random.seed(42)`, then `10 + 80 * np.random.random_sample(1753)` | `rng(42)`, then `10 + 80 * rand(1753, 1)` | 1413–1752 | 340 of 340 |
| F1B3 | /media/dan/24tb/corpora/pmc_oa_extra/archives/PMC12860560.1/web_material_uhaf259.zip.contents/Supplementary Da | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(0, 1, 1686)` | — | 1346–1685 | 340 of 340 |
| F1B4 | /media/dan/24tb/corpora/pmc_oa_extra/archives/PMC12860560.1/web_material_uhaf259.zip.contents/Supplementary Da | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(0, 1, 2026)` | — | 1686–2025 | 340 of 340 |
| F1B5 | /media/dan/24tb/corpora/pmc_oa_extra/archives/PMC12860560.1/web_material_uhaf259.zip.contents/Supplementary Da | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(0, 1, 2366)` | — | 2026–2365 | 340 of 340 |
| F1B6 | /media/dan/24tb/corpora/pmc_oa_extra/archives/PMC12860560.1/web_material_uhaf259.zip.contents/Supplementary Da | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(0, 1, 2706)` | — | 2366–2705 | 340 of 340 |
| F1B7 | /media/dan/24tb/corpora/pmc_oa_extra/archives/PMC12860560.1/web_material_uhaf259.zip.contents/Supplementary Da | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(0, 1, 3046)` | — | 2706–3045 | 340 of 340 |
| F1B8 | /media/dan/24tb/corpora/pmc_oa_extra/archives/PMC12860560.1/web_material_uhaf259.zip.contents/Supplementary Da | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(0, 1, 3386)` | — | 3046–3385 | 340 of 340 |
| F1B9 | /media/dan/24tb/corpora/pmc_oa_extra/archives/PMC12860560.1/web_material_uhaf259.zip.contents/Supplementary Da | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(0, 1, 3726)` | — | 3386–3725 | 340 of 340 |
| F1B10 | /media/dan/24tb/corpora/pmc_oa_extra/archives/PMC12860560.1/web_material_uhaf259.zip.contents/Supplementary Da | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(0, 1, 4066)` | — | 3726–4065 | 340 of 340 |
| F1B11 | /media/dan/24tb/corpora/pmc_oa_extra/archives/PMC12860560.1/web_material_uhaf259.zip.contents/Supplementary Da | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(0, 1, 4406)` | — | 4066–4405 | 340 of 340 |
| F1B12 | /media/dan/24tb/corpora/pmc_oa_extra/archives/PMC12860560.1/web_material_uhaf259.zip.contents/Supplementary Da | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(0, 1, 4746)` | — | 4406–4745 | 340 of 340 |
| F1B13 | /media/dan/24tb/corpora/pmc_oa_extra/archives/PMC12860560.1/web_material_uhaf259.zip.contents/Supplementary Da | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(0, 1, 5086)` | — | 4746–5085 | 340 of 340 |
| F1B14 | /media/dan/24tb/corpora/pmc_oa_extra/archives/PMC12860560.1/web_material_uhaf259.zip.contents/Supplementary Da | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(0, 1, 5426)` | — | 5086–5425 | 340 of 340 |
| F1B15 | /media/dan/24tb/corpora/pmc_oa_extra/archives/PMC12860560.1/web_material_uhaf259.zip.contents/Supplementary Da | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(0, 1, 5766)` | — | 5426–5765 | 340 of 340 |
| F1B16 | /media/dan/24tb/corpora/pmc_oa_extra/archives/PMC12860560.1/web_material_uhaf259.zip.contents/Supplementary Da | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(0, 1, 6106)` | — | 5766–6105 | 340 of 340 |
| F1B17 | /media/dan/24tb/corpora/pmc_oa_extra/archives/PMC12860560.1/web_material_uhaf259.zip.contents/Supplementary Da | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(0, 1, 6446)` | — | 6106–6445 | 340 of 340 |
| F1B18 | /media/dan/24tb/corpora/pmc_oa_extra/archives/PMC12860560.1/web_material_uhaf259.zip.contents/Supplementary Da | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(0, 1, 6786)` | — | 6446–6785 | 340 of 340 |
| F1B19 | /media/dan/24tb/corpora/pmc_oa_extra/archives/PMC12860560.1/web_material_uhaf259.zip.contents/Supplementary Da | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(0, 1, 7126)` | — | 6786–7125 | 340 of 340 |
| F1B20 | /media/dan/24tb/corpora/pmc_oa_extra/archives/PMC12860560.1/web_material_uhaf259.zip.contents/Supplementary Da | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(0, 1, 7466)` | — | 7126–7465 | 340 of 340 |
| F1B21 | /media/dan/24tb/corpora/pmc_oa_extra/archives/PMC12860560.1/web_material_uhaf259.zip.contents/Supplementary Da | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(0, 1, 7806)` | — | 7466–7805 | 340 of 340 |
| F1B22 | /media/dan/24tb/corpora/pmc_oa_extra/archives/PMC12860560.1/web_material_uhaf259.zip.contents/Supplementary Da | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(0, 1, 8146)` | — | 7806–8145 | 340 of 340 |
| F1B23 | /media/dan/24tb/corpora/pmc_oa_extra/archives/PMC12860560.1/web_material_uhaf259.zip.contents/Supplementary Da | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(0, 1, 8486)` | — | 8146–8485 | 340 of 340 |
| F1B24 | /media/dan/24tb/corpora/pmc_oa_extra/archives/PMC12860560.1/web_material_uhaf259.zip.contents/Supplementary Da | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(0, 1, 8826)` | — | 8486–8825 | 340 of 340 |
| F1B25 | /media/dan/24tb/corpora/pmc_oa_extra/archives/PMC12860560.1/web_material_uhaf259.zip.contents/Supplementary Da | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(0, 1, 9166)` | — | 8826–9165 | 340 of 340 |
| F1B26 | /media/dan/24tb/corpora/pmc_oa_extra/archives/PMC12860560.1/web_material_uhaf259.zip.contents/Supplementary Da | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(0, 1, 9506)` | — | 9166–9505 | 340 of 340 |
| F1B27 | /media/dan/24tb/corpora/pmc_oa_extra/archives/PMC12860560.1/web_material_uhaf259.zip.contents/Supplementary Da | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(0, 1, 9846)` | — | 9506–9845 | 340 of 340 |
| F1B28 | /media/dan/24tb/corpora/pmc_oa_extra/archives/PMC12860560.1/web_material_uhaf259.zip.contents/Supplementary Da | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(0, 1, 10186)` | — | 9846–10185 | 340 of 340 |
| F1B29 | /media/dan/24tb/corpora/pmc_oa_extra/archives/PMC12860560.1/web_material_uhaf259.zip.contents/Supplementary Da | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(0, 1, 10526)` | — | 10186–10525 | 340 of 340 |
| F1B30 | /media/dan/24tb/corpora/pmc_oa_extra/archives/PMC12860560.1/web_material_uhaf259.zip.contents/Supplementary Da | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(0, 1, 10866)` | — | 10526–10865 | 340 of 340 |
| F1B31 | /media/dan/24tb/corpora/pmc_oa_extra/archives/PMC12860560.1/web_material_uhaf259.zip.contents/Supplementary Da | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(0, 1, 11206)` | — | 10866–11205 | 340 of 340 |
| F1B32 | /media/dan/24tb/corpora/pmc_oa_extra/archives/PMC12860560.1/web_material_uhaf259.zip.contents/Supplementary Da | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(0, 1, 11546)` | — | 11206–11545 | 340 of 340 |
| F1B33 | /media/dan/24tb/corpora/pmc_oa_extra/archives/PMC12860560.1/web_material_uhaf259.zip.contents/Supplementary Da | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(0, 1, 11886)` | — | 11546–11885 | 340 of 340 |
| F1B34 | /media/dan/24tb/corpora/pmc_oa_extra/archives/PMC12860560.1/web_material_uhaf259.zip.contents/Supplementary Da | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(0, 1, 12226)` | — | 11886–12225 | 340 of 340 |
| F1B35 | /media/dan/24tb/corpora/pmc_oa_extra/archives/PMC12860560.1/web_material_uhaf259.zip.contents/Supplementary Da | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(0, 1, 12566)` | — | 12226–12565 | 340 of 340 |
| F1B36 | /media/dan/24tb/corpora/pmc_oa_extra/archives/PMC12860560.1/web_material_uhaf259.zip.contents/Supplementary Da | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(0, 1, 12906)` | — | 12566–12905 | 340 of 340 |
| F1B37 | /media/dan/24tb/corpora/pmc_oa_extra/archives/PMC12860560.1/web_material_uhaf259.zip.contents/Supplementary Da | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(0, 1, 13246)` | — | 12906–13245 | 340 of 340 |
| F1B38 | /media/dan/24tb/corpora/pmc_oa_extra/archives/PMC12860560.1/web_material_uhaf259.zip.contents/Supplementary Da | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(0, 1, 13586)` | — | 13246–13585 | 340 of 340 |
| F1B39 | /media/dan/24tb/corpora/pmc_oa_extra/archives/PMC12860560.1/web_material_uhaf259.zip.contents/Supplementary Da | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(0, 1, 13926)` | — | 13586–13925 | 340 of 340 |
| F1B40 | /media/dan/24tb/corpora/pmc_oa_extra/archives/PMC12860560.1/web_material_uhaf259.zip.contents/Supplementary Da | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(0, 1, 14266)` | — | 13926–14265 | 340 of 340 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `Horticulture-Research-2026-PMC12860560-10.1093--hr--uhaf259-cornus-genome-loganin-sheet.csv` | transcription of the whole sheet "Data s12", paper's column names, one blank cell kept blank |
| `replay.py` | regenerates every cell with NumPy only, writes `compare.csv`, exits non-zero on any mismatch; `--layout` prints the stream bookkeeping |
| `checks.py` | consistency checks that need no generator |
| `compare.csv` | published, exact generated value and difference for every column |
| `screen/run_meta.json` | the original screen's run record (inputs, number of findings) |
| `requirements.txt` | `numpy` |
| `sources/` | local copies of the supplementary workbook, the three supplementary Word files and the article XML; not committed |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python replay.py --layout
python checks.py
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

(The stream is NumPy's, so there is no MATLAB/Octave or R replay.)

**Funding stated** (Acknowledgments). "This work was supported by the Project of the National Natural Science Foundation of China (nos. 32170370, and 32370396) and the 111 Project (no. B20050)."
