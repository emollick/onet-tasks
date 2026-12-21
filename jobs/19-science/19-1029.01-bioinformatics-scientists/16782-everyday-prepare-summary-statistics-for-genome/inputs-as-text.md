# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CICR-SOP-014\_release\_statistics\_rev3.docx

[Open the file](inputs/CICR-SOP-014_release_statistics_rev3.docx) · Word document, 40 KB

#### Release summary statistics for human genome data

| Document   | CICR-SOP-014, revision 3                            |
|------------|-----------------------------------------------------|
| Owner      | Jonathan Mendoza, data operations                   |
| Approved   | Svetlana Lindqvist, scientific director, 2025-10-06 |
| Applies to | Every cumulative genome release (R number)          |

##### 1. Purpose

Each release goes out with a workbook of summary statistics. Investigators use it to judge whether the release suits their study before they apply for individual-level data. This SOP fixes the definitions so that releases can be compared.

##### 2. Source files

| File                       | Content                                                              | Covers                        |
|----------------------------|----------------------------------------------------------------------|-------------------------------|
| registry_export.xlsx       | Samples, findings, codes                                             | All samples sequenced to date |
| alignment_qc.tsv           | Coverage, duplicates, contamination, sex check                       | All samples sequenced to date |
| kinship.kin0               | KING-robust kinship from PLINK 2; pairs below 0.0442 are not written | All samples sequenced to date |
| release.bcftools_stats.txt | Callset and per-sample counts, autosomes                             | Released genomes              |
| vep_counts.tsv             | Coding consequences per genome, autosomes                            | Released genomes              |
| unrelated_sfs.tsv          | Site counts by alternate allele count, autosomes                     | Unrelated set                 |

##### 3. Exclusions

Apply in this order. A sample is counted once, under the first reason that applies.

1.  Consent withdrawn on or before the data freeze.

2.  Coverage: mean autosomal coverage below 30x, or fewer than 90% of autosomal bases at 20x or more.

3.  Contamination: FREEMIX above 0.03.

4.  Sex discordance: inferred sex chromosomes do not match reported sex. A sex chromosome aneuploidy confirmed by clinical karyotype is not a discordance. The sample is released and tabulated under reported sex.

5.  Replicate: where a participant still has more than one sample, keep the one with the highest mean autosomal coverage.

All remaining samples are the released genomes, one per participant.

##### 4. Unrelated set

Link every pair of released genomes with kinship of 0.0884 or more (second degree or closer). Samples joined through a chain of links form one group. Keep one participant from each group, and keep every participant who has no link. Within a group, choose in this order:

- the proband (if there are two or more, the one with the highest mean autosomal coverage);

- if no proband was released, the affected relative with the highest mean autosomal coverage;

- otherwise the relative with the highest mean autosomal coverage.

##### 5. Ancestry groups

Report each genetic ancestry group that has at least 10 participants in the unrelated set. Combine the rest as Other and name them in the column heading. Reassess at every release, and use the same columns in Tables 2, 4 and 7.

##### 6. Tables

| Table              | Set                           | Content                                                                                                                                                                      |
|--------------------|-------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1 Accounting       | All sequenced samples         | Sequenced, excluded by reason, released, families, unrelated. Previous release, this release, change. Take the previous release from its issued workbook.                    |
| 2 Participants     | Released                      | Sex, relation, diagnosis, age at diagnosis (affected participants only), site; by ancestry group                                                                             |
| 3 Sequencing       | Released                      | Part A overall, part B by library batch. SD with n - 1                                                                                                                       |
| 4 Per genome       | Unrelated                     | Median, Q1 and Q3 by ancestry group. SNVs = het + hom alt. Form ratios per genome first, then summarize. Quartiles as Excel QUARTILE.INC. Singletons as reported by bcftools |
| 5 Callset          | Released (A), unrelated (B)   | Record counts, Ti/Tv and singletons; then site counts by alternate allele frequency, AC / AN                                                                                 |
| 6 P/LP by gene     | Probands in the unrelated set | Number of probands with at least one pathogenic or likely pathogenic variant in the gene, by diagnosis; overall yield; VUS only; no reported variant                         |
| 7 Allele frequency | Unrelated                     | Each P/LP variant seen in two or more unrelated participants, affected or not. AC, AN, AF, Wilson 95% interval, homozygotes; AC, AN and AF by ancestry group                 |

Findings (Tables 6 and 7). Findings belong to the participant, whichever library was released. Use the classification current at the data freeze. TTN truncating variants count in Table 6 but are left out of Table 7, because each is private to one family. A participant without a listed finding is taken as homozygous reference at every Table 7 site.

X-linked genes (Table 7). AN is two for each XX and one for each XY participant. A hemizygous male adds one to AC. Leave XXY participants out of both AC and AN.

Layout. Use the sheet order, headings and number formats of the previous release. Keep full precision in the cells and round by number format. Do not put participant or sample IDs in Tables 1 to 7.

##### 7. Notes sheet

State the scope and the sets used, what changed since the previous release, and anything in the data that a reader needs to know to interpret the tables.

##### 8. Sample disposition file

Alongside the workbook, file one CSV for internal use: one row for every sequenced sample, in sample ID order, with the columns sample_id, participant_id, family_id, status (Released or Excluded), exclusion_reason (blank if released), unrelated_set (Y or N).

##### Revision history

| Rev | Date       | Change                                                                        |
|-----|------------|-------------------------------------------------------------------------------|
| 1   | 2024-03-18 | First issue                                                                   |
| 2   | 2024-11-04 | Table 7 added; Wilson interval adopted                                        |
| 3   | 2025-10-06 | Ancestry column rule set at 10 unrelated participants; disposition file added |

## CICR\_R6\_summary\_statistics.xlsx

[Open the file](inputs/CICR_R6_summary_statistics.xlsx) · Excel workbook, 20 KB

**Sheet: Notes**

- CICR Genome Release R6: summary statistics
- CICR Genome Release R6  \|  data freeze 2025-11-21
- Scope
- 172 genomes from 120 families, sequenced in batches B01 to B07. Reference GRCh38. PCR-free libraries, 2 x 150 bp. Unrelated set: 125 participants.
- Definitions and thresholds follow CICR-SOP-014 (rev 3).
- Sets used
- Tables 1 to 3 and 5A: all released genomes (Table 1 starts from all sequenced samples). Tables 4, 5B and 7: unrelated set. Table 6: probands in the unrelated set.
- Changes since R5
- Batches B06 and B07 added 51 samples. B07 also includes one re-extraction of a sample that was excluded for coverage in R5.
- One participant withdrew consent after R5. That sample had been excluded for contamination in R5 and is now counted under consent withdrawn, so no released genome was lost.
- AMR, EAS and SAS each have fewer than 10 unrelated participants and are shown together as Other.
- Reading these tables
- Batch B04 libraries had shorter inserts and more duplicates than the other batches. Coverage was not affected.
- Het:hom ratio, SNV count and singleton count differ by ancestry and by group size. Compare within a column, not across groups.
- Contact
- Jonathan Mendoza, data operations, jmendoza@cumberlandicr.org

**Sheet: T1 Accounting**

| Table 1. Sample accounting |   |   |   |
|---|---|---|---|
| CICR Genome Release R6  \|  data freeze 2025-11-21 |   |   |   |
|   | R5 | R6 | Change |
| Samples sequenced to date | 130 | 181 | 51 |
| Excluded: consent withdrawn | 1 | 2 | 1 |
| Excluded: coverage | 2 | 3 | 1 |
| Excluded: contamination | 3 | 2 | -1 |
| Excluded: sex discordance | 0 | 0 | 0 |
| Excluded: replicate of a released sample | 2 | 2 | 0 |
| Genomes released | 122 | 172 | 50 |
| Families represented | 85 | 120 | 35 |
| Unrelated set | 90 | 125 | 35 |
| Each excluded sample is counted once, under the first reason that applies (SOP-014 section 3). |   |   |   |

**Sheet: T2 Participants**

| Table 2. Released participants by genetic ancestry group |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| CICR Genome Release R6  \|  data freeze 2025-11-21 |   |   |   |   |   |   |   |   |
|   | All n | % | EUR n | % | AFR n | % | Other (AMR, EAS, SAS) n | % |
| Participants | 172 | 1 | 100 | 1 | 51 | 1 | 21 | 1 |
| In unrelated set | 125 | 0.7267 | 75 | 0.75 | 33 | 0.6471 | 17 | 0.8095 |
| Reported sex |   |   |   |   |   |   |   |   |
| Female | 84 | 0.4884 | 46 | 0.46 | 26 | 0.5098 | 12 | 0.5714 |
| Male | 88 | 0.5116 | 54 | 0.54 | 25 | 0.4902 | 9 | 0.4286 |
| Relation to proband |   |   |   |   |   |   |   |   |
| Proband | 120 | 0.6977 | 72 | 0.72 | 33 | 0.6471 | 15 | 0.7143 |
| Parent | 19 | 0.1105 | 11 | 0.11 | 8 | 0.1569 | 0 | 0 |
| Sibling | 12 | 0.0698 | 7 | 0.07 | 3 | 0.0588 | 2 | 0.0952 |
| Child | 11 | 0.064 | 6 | 0.06 | 4 | 0.0784 | 1 | 0.0476 |
| Aunt/uncle or cousin | 6 | 0.0349 | 3 | 0.03 | 1 | 0.0196 | 2 | 0.0952 |
| Spouse | 4 | 0.0233 | 1 | 0.01 | 2 | 0.0392 | 1 | 0.0476 |
| Diagnosis |   |   |   |   |   |   |   |   |
| HCM | 77 | 0.4477 | 43 | 0.43 | 23 | 0.451 | 11 | 0.5238 |
| DCM | 50 | 0.2907 | 34 | 0.34 | 13 | 0.2549 | 3 | 0.1429 |
| ARVC | 10 | 0.0581 | 4 | 0.04 | 3 | 0.0588 | 3 | 0.1429 |
| LVNC or RCM | 3 | 0.0174 | 2 | 0.02 | 1 | 0.0196 | 0 | 0 |
| Unaffected | 32 | 0.186 | 17 | 0.17 | 11 | 0.2157 | 4 | 0.1905 |
| Age at diagnosis, years (affected) |   |   |   |   |   |   |   |   |
| Median | 45.5 |   | 44 |   | 46 |   | 48 |   |
| 25th percentile | 36 |   | 34.5 |   | 37 |   | 38 |   |
| 75th percentile | 54.25 |   | 53 |   | 55.25 |   | 53 |   |
| Not recorded, n | 4 |   | 4 |   | 0 |   | 0 |   |
| Enrolling site |   |   |   |   |   |   |   |   |
| HVH | 72 | 0.4186 | 39 | 0.39 | 23 | 0.451 | 10 | 0.4762 |
| SRC | 54 | 0.314 | 33 | 0.33 | 17 | 0.3333 | 4 | 0.1905 |
| CFM | 23 | 0.1337 | 13 | 0.13 | 6 | 0.1176 | 4 | 0.1905 |
| PRH | 23 | 0.1337 | 15 | 0.15 | 5 | 0.098 | 3 | 0.1429 |
| Percentages are of released participants in the column. Site codes: see registry export, Codes sheet. |   |   |   |   |   |   |   |   |

**Sheet: T3 Sequencing**

| Table 3. Sequencing quality of released genomes |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| CICR Genome Release R6  \|  data freeze 2025-11-21 |   |   |   |   |   |   |   |
| A. All released genomes | Mean | SD | Median | Minimum | Maximum |   |   |
| Mean autosomal coverage (x) | 36.4236 | 2.935 | 36.205 | 30.47 | 46.86 |   |   |
| Autosomal bases at 10x or more (%) | 98.6032 | 0.1252 | 98.59 | 98.24 | 98.92 |   |   |
| Autosomal bases at 20x or more (%) | 96.5809 | 1.0734 | 96.65 | 93.89 | 98.4 |   |   |
| Autosomal bases at 30x or more (%) | 83.823 | 8.5732 | 86.33 | 55.77 | 94.05 |   |   |
| Duplicate reads (%) | 8.3603 | 1.3922 | 8.245 | 3.93 | 12.82 |   |   |
| Mapped reads (%) | 99.0503 | 1.6079 | 99.69 | 91.86 | 99.9 |   |   |
| Median insert size (bp) | 428.738 | 14.1853 | 430 | 387 | 459 |   |   |
| FREEMIX | 0.0017 | 0.0014 | 0.0013 | 0 | 0.0071 |   |   |
| B. By library batch | Genomes | Coverage, mean (x) | Coverage, SD (x) | 20x or more, mean (%) | Duplicates, mean (%) | Insert size, mean (bp) | FREEMIX, mean |
| B01 | 24 | 35.0408 | 2.3861 | 96.1129 | 8.3058 | 434.25 | 0.0015 |
| B02 | 25 | 35.4452 | 2.4028 | 96.2132 | 7.9488 | 432.12 | 0.0017 |
| B03 | 26 | 37.0358 | 2.3014 | 96.8792 | 8.0415 | 428.308 | 0.0014 |
| B04 | 23 | 34.9891 | 2.1538 | 96.1183 | 10.18 | 406.826 | 0.0014 |
| B05 | 24 | 37.4179 | 2.918 | 96.9271 | 8.1412 | 435.167 | 0.0015 |
| B06 | 24 | 38.3917 | 3.7092 | 97.1338 | 7.9204 | 430.083 | 0.0021 |
| B07 | 26 | 36.5631 | 2.9166 | 96.6473 | 8.1238 | 433.038 | 0.0024 |
| SD is the sample standard deviation (n - 1). |   |   |   |   |   |   |   |

**Sheet: T4 Per genome**

| Table 4. Autosomal variants per genome, unrelated set |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CICR Genome Release R6  \|  data freeze 2025-11-21 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | All median | Q1 | Q3 | EUR median | Q1 | Q3 | AFR median | Q1 | Q3 | Other (AMR, EAS, SAS) median | Q1 | Q3 |
| Genomes (n) | 125 |   |   | 75 |   |   | 33 |   |   | 17 |   |   |
| SNVs | 3600301 | 3580629 | 4045940 | 3582165 | 3,574,907.50 | 3593548 | 4133879 | 4111115 | 4149879 | 3648283 | 3614605 | 3673972 |
| Heterozygous SNVs | 2182342 | 2160954 | 2649800 | 2169553 | 2,156,849.50 | 2182096 | 2732763 | 2706673 | 2753490 | 2191308 | 2176043 | 2215170 |
| Homozygous alternate SNVs | 1413372 | 1403992 | 1423412 | 1416671 | 1410353 | 1422218 | 1399901 | 1394001 | 1404864 | 1461574 | 1435758 | 1479778 |
| Het:hom ratio | 1.5385 | 1.5227 | 1.8883 | 1.5322 | 1.5196 | 1.5425 | 1.9511 | 1.9316 | 1.9719 | 1.5095 | 1.4705 | 1.5365 |
| Ti/Tv | 2.0615 | 2.0589 | 2.0633 | 2.0608 | 2.0587 | 2.0626 | 2.0621 | 2.0593 | 2.0633 | 2.0635 | 2.0603 | 2.0649 |
| Indels | 878531 | 870630 | 979533 | 871895 | 867962 | 877644 | 1005534 | 995901 | 1010381 | 891904 | 887220 | 895784 |
| Singletons (SNVs and indels) | 28553 | 23137 | 45823 | 25477 | 20036.5 | 28835.5 | 49719 | 29466 | 57697 | 56594 | 45823 | 93232 |
| Synonymous | 10506 | 10374 | 11776 | 10402 | 10320.5 | 10487.5 | 12032 | 11907 | 12181 | 10585 | 10559 | 10674 |
| Missense | 9497 | 9411 | 10564 | 9428 | 9366 | 9489 | 10842 | 10748 | 10933 | 9637 | 9561 | 9687 |
| Missense, gnomAD AF &lt; 0.1% | 104 | 93 | 131 | 96 | 89 | 101.5 | 135 | 129 | 144 | 155 | 122 | 181 |
| In-frame indels | 186 | 177 | 198 | 182 | 175 | 186 | 207 | 202 | 212 | 185 | 182 | 193 |
| pLoF, high confidence | 117 | 108 | 131 | 114 | 103 | 118 | 135 | 131 | 140 | 117 | 112 | 122 |
| pLoF, high confidence, gnomAD AF &lt; 0.1% | 10 | 8 | 13 | 9 | 8 | 11 | 12 | 10 | 15 | 11 | 8 | 16 |
| Ratios are computed for each genome and then summarized. Q1 and Q3 use linear interpolation (QUARTILE.INC). |   |   |   |   |   |   |   |   |   |   |   |   |
| Singletons are alleles seen once among all released genomes; participants with a released relative therefore carry fewer. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: T5 Callset**

| Table 5. Autosomal callset |   |   |   |   |   |
|---|---|---|---|---|---|
| CICR Genome Release R6  \|  data freeze 2025-11-21 |   |   |   |   |   |
| A. All released genomes | R6 |   |   |   |   |
| Genomes | 172 |   |   |   |   |
| Variant records | 23045283 |   |   |   |   |
| SNVs | 18976428 |   |   |   |   |
| Indels | 4068855 |   |   |   |   |
| SNV Ti/Tv | 2.0801 |   |   |   |   |
| Singleton SNVs | 4690587 |   |   |   |   |
| Singleton indels | 631160 |   |   |   |   |
| Singletons as % of records | 0.2309 |   |   |   |   |
| B. Unrelated set, by allele frequency | SNVs | % of SNVs | SNV Ti/Tv | Indels | % of indels |
| Singleton (AC = 1) | 4494488 | 0.265 | 2.1134 | 602034 | 0.1666 |
| Doubleton (AC = 2) | 1678264 | 0.099 | 2.119 | 388753 | 0.1076 |
| AC of 3 or more, AF &lt; 5% | 3993431 | 0.2355 | 2.0757 | 957273 | 0.2649 |
| AF 5% to &lt; 50% | 4995310 | 0.2946 | 2.0479 | 1226369 | 0.3394 |
| AF 50% or more | 1797556 | 0.106 | 2.0462 | 438651 | 0.1214 |
| Total | 16959049 | 1 | 2.0784 | 3613080 | 1 |
| Part B covers sites with no missing genotype in the unrelated set, so its totals are lower than those in part A. AF is the alternate allele frequency. |   |   |   |   |   |

**Sheet: T6 PLP by gene**

| Table 6. Probands with a pathogenic or likely pathogenic (P/LP) variant, by gene |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| CICR Genome Release R6  \|  data freeze 2025-11-21 |   |   |   |   |   |   |
|   | HCM | DCM | ARVC | LVNC or RCM | All probands | % of all probands |
| Probands in unrelated set | 65 | 43 | 9 | 3 | 120 | 1 |
| P/LP variant in |   |   |   |   |   |   |
| ACTC1 | 1 | 0 | 0 | 0 | 1 | 0.0083 |
| DSP | 0 | 0 | 1 | 0 | 1 | 0.0083 |
| GLA | 2 | 0 | 0 | 0 | 2 | 0.0167 |
| LMNA | 0 | 1 | 0 | 0 | 1 | 0.0083 |
| MYBPC3 | 11 | 0 | 0 | 0 | 11 | 0.0917 |
| MYH7 | 8 | 0 | 0 | 0 | 8 | 0.0667 |
| MYL2 | 1 | 0 | 0 | 0 | 1 | 0.0083 |
| PKP2 | 0 | 0 | 4 | 0 | 4 | 0.0333 |
| PLN | 0 | 1 | 0 | 0 | 1 | 0.0083 |
| RBM20 | 0 | 2 | 0 | 0 | 2 | 0.0167 |
| TPM1 | 1 | 0 | 0 | 0 | 1 | 0.0083 |
| TTN | 0 | 8 | 0 | 1 | 9 | 0.075 |
| TTR | 6 | 0 | 0 | 0 | 6 | 0.05 |
| Overall |   |   |   |   |   |   |
| Any P/LP variant | 29 | 12 | 5 | 1 | 47 | 0.3917 |
| Two or more P/LP variants | 1 | 0 | 0 | 0 | 1 | 0.0083 |
| VUS only | 3 | 0 | 1 | 0 | 4 | 0.0333 |
| No reported variant | 33 | 31 | 3 | 2 | 69 | 0.575 |
| Diagnostic yield (% with any P/LP) | 0.4462 | 0.2791 | 0.5556 | 0.3333 | 0.3917 |   |
| A proband with variants in two genes appears in both gene rows and once under "Any P/LP variant". |   |   |   |   |   |   |

**Sheet: T7 Allele frequency**

| Table 7. P/LP variants seen in two or more unrelated participants |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CICR Genome Release R6  \|  data freeze 2025-11-21 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gene | Variant | Protein | AC | AN | AF | 95% CI low | 95% CI high | Hom (n) | EUR AC | AN | AF | AFR AC | AN | AF | Other (AMR, EAS, SAS) AC |
| GLA | c.644A&gt;G | p.Asn215Ser | 2 | 177 | 0.0113 | 0.0031 | 0.0403 | 0 | 2 | 104 | 0.0192 | 0 | 47 | 0 | 0 |
| MYBPC3 | c.1504C&gt;T | p.Arg502Trp | 7 | 250 | 0.028 | 0.0136 | 0.0567 | 0 | 7 | 150 | 0.0467 | 0 | 66 | 0 | 0 |
| MYBPC3 | c.772G&gt;A | p.Glu258Lys | 2 | 250 | 0.008 | 0.0022 | 0.0287 | 0 | 1 | 150 | 0.0067 | 1 | 66 | 0.0152 | 0 |
| MYH7 | c.1988G&gt;A | p.Arg663His | 2 | 250 | 0.008 | 0.0022 | 0.0287 | 0 | 1 | 150 | 0.0067 | 0 | 66 | 0 | 1 |
| MYH7 | c.2389G&gt;A | p.Ala797Thr | 2 | 250 | 0.008 | 0.0022 | 0.0287 | 0 | 1 | 150 | 0.0067 | 1 | 66 | 0.0152 | 0 |
| PKP2 | c.235C&gt;T | p.Arg79Ter | 2 | 250 | 0.008 | 0.0022 | 0.0287 | 0 | 1 | 150 | 0.0067 | 0 | 66 | 0 | 1 |
| TTR | c.424G&gt;A | p.Val142Ile | 7 | 250 | 0.028 | 0.0136 | 0.0567 | 1 | 0 | 150 | 0 | 7 | 66 | 0.1061 | 0 |
| 95% CI: Wilson score interval. GLA is X-linked: AN counts two alleles for XX and one for XY participants; XXY participants are left out of both AC and AN. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The registry enrolls families with cardiomyopathy. These are frequencies in that cohort, not population allele frequencies. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

## CICR\_R7\_alignment\_qc.tsv

[Open the file](inputs/CICR_R7_alignment_qc.tsv) · table, 20 KB

| sample\_id | library\_batch | total\_reads | pct\_mapped | pct\_duplicate | mean\_autosomal\_cov | median\_autosomal\_cov | pct\_bases\_10x | pct\_bases\_20x | pct\_bases\_30x | median\_insert\_size | FREEMIX | chrX\_cov\_ratio | chrY\_cov\_ratio | inferred\_sex\_chr |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CICR-1001-01 | B01 | 805366224 | 99.59 | 8.68 | 36.20 | 37 | 98.54 | 97.01 | 86.46 | 423 | 0.00147 | 0.981 | 0.476 | XXY |
| CICR-1002-01 | B01 | 693277962 | 98.04 | 8.25 | 31.28 | 31 | 98.38 | 94.44 | 60.73 | 411 | 0.00059 | 0.504 | 0.483 | XY |
| CICR-1003-01 | B01 | 737783435 | 99.58 | 6.81 | 34.28 | 35 | 98.66 | 96.16 | 79.47 | 438 | 0.00167 | 0.498 | 0.471 | XY |
| CICR-1004-01 | B01 | 867008303 | 99.81 | 6.94 | 40.66 | 41 | 98.50 | 97.49 | 92.97 | 443 | 0.00092 | 0.488 | 0.487 | XY |
| CICR-1005-01 | B01 | 712393064 | 99.68 | 8.23 | 32.98 | 33 | 98.74 | 95.13 | 72.01 | 441 | 0.00056 | 0.982 | 0.004 | XX |
| CICR-1006-01 | B01 | 774025934 | 99.57 | 7.87 | 35.69 | 36 | 98.65 | 96.65 | 84.38 | 429 | 0.00134 | 0.492 | 0.470 | XY |
| CICR-1007-01 | B01 | 784060786 | 99.67 | 7.05 | 36.19 | 36 | 98.70 | 96.65 | 85.76 | 448 | 0.00259 | 0.980 | 0.004 | XX |
| CICR-1008-01 | B01 | 756817196 | 99.58 | 8.31 | 34.57 | 35 | 98.60 | 96.01 | 81.79 | 426 | 0.00027 | 0.481 | 0.485 | XY |
| CICR-1009-01 | B01 | 762918033 | 99.83 | 7.83 | 34.91 | 35 | 98.65 | 96.29 | 82.09 | 441 | 0.00166 | 0.490 | 0.485 | XY |
| CICR-1010-01 | B01 | 750423192 | 99.81 | 9.30 | 33.66 | 34 | 98.39 | 95.44 | 75.63 | 417 | 0.00160 | 0.991 | 0.003 | XX |
| CICR-1011-01 | B01 | 708720453 | 99.74 | 6.03 | 33.10 | 34 | 98.64 | 95.37 | 73.99 | 420 | 0.00161 | 0.498 | 0.500 | XY |
| CICR-1011-02 | B03 | 794849475 | 99.68 | 7.72 | 36.40 | 37 | 98.55 | 96.26 | 86.36 | 448 | 0.00104 | 0.498 | 0.495 | XY |
| CICR-1012-01 | B01 | 720961328 | 99.89 | 9.07 | 32.71 | 33 | 98.73 | 95.03 | 71.42 | 443 | 0.00208 | 0.487 | 0.489 | XY |
| CICR-1013-01 | B01 | 877248480 | 99.64 | 9.16 | 39.80 | 41 | 98.58 | 98.01 | 91.55 | 422 | 0.00160 | 0.995 | 0.005 | XX |
| CICR-1014-01 | B01 | 813421620 | 99.82 | 7.31 | 37.75 | 38 | 98.62 | 97.39 | 88.74 | 437 | 0.00029 | 0.497 | 0.504 | XY |
| CICR-1015-01 | B01 | 770895245 | 99.69 | 8.24 | 35.09 | 36 | 98.53 | 96.32 | 81.97 | 438 | 0.00007 | 0.499 | 0.508 | XY |
| CICR-1016-01 | B01 | 869421097 | 94.01 | 7.04 | 37.91 | 39 | 98.47 | 97.43 | 91.24 | 429 | 0.00243 | 0.978 | 0.003 | XX |
| CICR-1017-01 | B01 | 763886739 | 99.66 | 6.01 | 35.43 | 36 | 98.63 | 96.11 | 84.03 | 436 | 0.00121 | 0.978 | 0.004 | XX |
| CICR-1018-01 | B01 | 716449473 | 99.66 | 9.71 | 32.36 | 33 | 98.58 | 94.94 | 68.06 | 435 | 0.00044 | 0.498 | 0.483 | XY |
| CICR-1019-01 | B01 | 805820549 | 99.78 | 11.08 | 35.87 | 36 | 98.87 | 96.44 | 86.77 | 447 | 0.00226 | 0.977 | 0.004 | XX |
| CICR-1020-01 | B01 | 745243471 | 95.85 | 9.56 | 32.02 | 32 | 98.65 | 94.29 | 65.34 | 439 | 0.00423 | 0.496 | 0.482 | XY |
| CICR-1021-01 | B01 | 706539487 | 99.74 | 6.57 | 32.92 | 33 | 98.53 | 95.50 | 72.10 | 441 | 0.00180 | 0.496 | 0.494 | XY |
| CICR-1022-01 | B01 | 737401193 | 99.62 | 7.05 | 34.31 | 35 | 98.64 | 96.03 | 78.14 | 435 | 0.03510 | 0.991 | 0.005 | XX |
| CICR-1023-01 | B01 | 824390010 | 96.39 | 7.69 | 36.53 | 37 | 98.70 | 97.02 | 87.54 | 436 | 0.00327 | 0.994 | 0.006 | XX |
| CICR-1024-01 | B01 | 769348977 | 99.66 | 10.02 | 34.07 | 34 | 98.56 | 95.87 | 78.93 | 433 | 0.00154 | 0.490 | 0.490 | XY |
| CICR-1025-01 | B01 | 799396201 | 99.80 | 10.38 | 35.59 | 36 | 98.58 | 96.15 | 83.56 | 428 | 0.00079 | 0.492 | 0.486 | XY |
| CICR-1026-01 | B01 | 714812276 | 99.75 | 8.23 | 32.51 | 33 | 98.65 | 94.94 | 69.17 | 441 | 0.00119 | 0.500 | 0.483 | XY |
| CICR-1027-01 | B02 | 743892822 | 99.57 | 9.18 | 33.72 | 34 | 98.63 | 95.20 | 76.80 | 423 | 0.00614 | 0.989 | 0.002 | XX |
| CICR-1028-01 | B02 | 690787317 | 99.82 | 9.20 | 31.23 | 32 | 98.56 | 94.09 | 60.69 | 447 | 0.00127 | 0.990 | 0.003 | XX |
| CICR-1029-01 | B02 | 825269985 | 99.81 | 10.17 | 37.27 | 38 | 98.83 | 97.21 | 88.78 | 432 | 0.00090 | 0.984 | 0.004 | XX |
| CICR-1030-01 | B02 | 797898387 | 99.82 | 7.75 | 36.43 | 37 | 98.71 | 96.68 | 85.98 | 427 | 0.00221 | 0.493 | 0.498 | XY |
| CICR-1031-01 | B02 | 840663196 | 99.80 | 11.34 | 37.22 | 38 | 98.61 | 96.93 | 89.87 | 425 | 0.00228 | 0.497 | 0.498 | XY |
| CICR-1032-01 | B02 | 685598451 | 99.64 | 8.63 | 31.25 | 32 | 98.79 | 94.19 | 61.06 | 432 | 0.00586 | 0.487 | 0.484 | XY |
| CICR-1033-01 | B02 | 820978599 | 97.64 | 7.67 | 37.20 | 38 | 98.42 | 96.54 | 90.21 | 418 | 0.00113 | 0.499 | 0.493 | XY |
| CICR-1033-02 | B05 | 758202563 | 99.84 | 10.82 | 34.00 | 34 | 98.66 | 95.88 | 78.84 | 425 | 0.00032 | 0.489 | 0.494 | XY |
| CICR-1034-01 | B02 | 850657355 | 99.72 | 8.69 | 38.55 | 39 | 98.77 | 97.32 | 91.47 | 437 | 0.00007 | 0.490 | 0.489 | XY |
| CICR-1035-01 | B02 | 670300718 | 99.68 | 7.03 | 31.23 | 32 | 98.56 | 94.05 | 62.34 | 437 | 0.00222 | 0.982 | 0.004 | XX |
| CICR-1036-01 | B02 | 696177518 | 99.83 | 4.90 | 33.15 | 33 | 98.61 | 95.47 | 75.34 | 423 | 0.00112 | 0.977 | 0.004 | XX |
| CICR-1037-01 | B02 | 738916021 | 99.88 | 6.73 | 34.37 | 35 | 98.49 | 96.18 | 79.09 | 432 | 0.00062 | 0.492 | 0.491 | XY |
| CICR-1038-01 | B02 | 743106575 | 99.71 | 8.59 | 33.95 | 34 | 98.46 | 95.81 | 77.77 | 446 | 0.00093 | 0.987 | 0.003 | XX |
| CICR-1039-01 | B02 | 774303794 | 99.79 | 6.84 | 35.98 | 37 | 98.50 | 96.72 | 85.07 | 442 | 0.00039 | 0.988 | 0.002 | XX |
| CICR-1040-01 | B02 | 752083612 | 99.62 | 7.79 | 34.71 | 35 | 98.66 | 95.79 | 82.31 | 417 | 0.00235 | 0.985 | 0.006 | XX |
| CICR-1041-01 | B02 | 833168646 | 99.82 | 3.93 | 40.15 | 41 | 98.24 | 97.87 | 92.24 | 418 | 0.00111 | 0.986 | 0.005 | XX |
| CICR-1042-01 | B02 | 783394246 | 99.69 | 9.20 | 35.95 | 36 | 98.67 | 96.75 | 85.84 | 432 | 0.00334 | 0.500 | 0.481 | XY |
| CICR-1043-01 | B02 | 750920389 | 99.74 | 8.27 | 34.33 | 35 | 98.67 | 95.58 | 79.83 | 435 | 0.00076 | 0.498 | 0.495 | XY |
| CICR-1044-01 | B02 | 847654537 | 99.86 | 5.13 | 40.19 | 41 | 98.70 | 98.02 | 92.42 | 447 | 0.00181 | 0.989 | 0.005 | XX |
| CICR-1045-01 | B02 | 765151412 | 99.71 | 9.15 | 35.04 | 35 | 98.57 | 96.04 | 80.68 | 446 | 0.00046 | 0.490 | 0.510 | XY |
| CICR-1046-01 | B02 | 814213729 | 97.97 | 8.86 | 36.32 | 37 | 98.70 | 96.96 | 85.68 | 439 | 0.00130 | 0.490 | 0.492 | XY |
| CICR-1047-01 | B02 | 789918986 | 99.64 | 8.22 | 36.22 | 36 | 98.65 | 96.59 | 84.58 | 424 | 0.00044 | 0.976 | 0.004 | XX |
| CICR-1048-01 | B02 | 714497990 | 99.64 | 4.66 | 34.24 | 35 | 98.59 | 96.06 | 78.39 | 429 | 0.00164 | 0.980 | 0.004 | XX |
| CICR-1049-01 | B02 | 791956779 | 99.57 | 8.84 | 36.21 | 37 | 98.52 | 96.11 | 87.12 | 425 | 0.00040 | 0.975 | 0.004 | XX |
| CICR-1050-01 | B02 | 756499467 | 99.77 | 8.92 | 34.38 | 35 | 98.75 | 96.05 | 80.18 | 433 | 0.00034 | 0.983 | 0.005 | XX |
| CICR-1051-01 | B02 | 485593322 | 96.68 | 8.21 | 21.70 | 22 | 96.01 | 64.70 | 7.12 | 425 | 0.00403 | 0.993 | 0.005 | XX |
| CICR-1051-02 | B04 | 783248723 | 99.70 | 10.41 | 35.20 | 36 | 98.56 | 96.36 | 82.89 | 405 | 0.00057 | 0.981 | 0.004 | XX |
| CICR-1052-01 | B02 | 814560384 | 99.63 | 9.03 | 36.84 | 37 | 98.83 | 97.12 | 88.44 | 437 | 0.00448 | 0.980 | 0.004 | XX |
| CICR-1053-01 | B03 | 784923394 | 99.55 | 9.01 | 35.58 | 36 | 98.68 | 96.30 | 84.12 | 424 | 0.00121 | 0.499 | 0.472 | XY |
| CICR-1054-01 | B03 | 820092639 | 99.69 | 7.22 | 37.91 | 39 | 98.79 | 97.32 | 91.57 | 433 | 0.00042 | 0.994 | 0.004 | XX |
| CICR-1055-01 | B03 | 824745610 | 99.66 | 8.60 | 37.43 | 38 | 98.51 | 96.93 | 89.19 | 434 | 0.00137 | 0.488 | 0.497 | XY |
| CICR-1056-01 | B03 | 873486246 | 99.85 | 7.93 | 39.97 | 41 | 98.45 | 98.40 | 91.53 | 422 | 0.00040 | 0.497 | 0.489 | XY |

… (159 more rows in the original file)

## CICR\_R7\_kinship.kin0

[Open the file](inputs/CICR_R7_kinship.kin0) · KIN0 file, 5 KB

```
#IID1	IID2	NSNP	HETHET	IBS0	KINSHIP
CICR-1005-01	CICR-1006-01	143154	0.101077	0.031266	0.058138
CICR-1009-01	CICR-1010-01	142283	0.152668	0.000141	0.251163
CICR-1011-01	CICR-1011-02	142414	0.232257	0.000005	0.499503
CICR-1015-01	CICR-1016-01	142541	0.150416	0.018112	0.270111
CICR-1017-01	CICR-1018-01	142866	0.119650	0.028870	0.114989
CICR-1020-01	CICR-1021-01	142327	0.154832	0.000221	0.251851
CICR-1026-01	CICR-1027-01	142428	0.149842	0.000374	0.247720
CICR-1028-01	CICR-1029-01	142317	0.145399	0.000397	0.245394
CICR-1028-01	CICR-1030-01	142934	0.155144	0.000145	0.244722
CICR-1033-01	CICR-1033-02	142661	0.239244	0.000007	0.499900
CICR-1039-01	CICR-1040-01	142560	0.150740	0.008704	0.258041
CICR-1039-01	CICR-1041-01	142850	0.157313	0.000178	0.250615
CICR-1040-01	CICR-1041-01	142898	0.150176	0.000252	0.253044
CICR-1042-01	CICR-1184-01	142730	0.115119	0.023433	0.116300
CICR-1043-01	CICR-1044-01	142624	0.153502	0.013930	0.254368
CICR-1046-01	CICR-1047-01	143016	0.156296	0.014555	0.253367
CICR-1051-01	CICR-1051-02	142741	0.231063	0.000017	0.499595
CICR-1053-01	CICR-1054-01	142707	0.150773	0.011659	0.234273
CICR-1057-01	CICR-1058-01	142948	0.103647	0.033798	0.054318
CICR-1057-01	CICR-1058-02	142804	0.100014	0.033940	0.066190
CICR-1058-01	CICR-1058-02	142018	0.231190	0.000003	0.499128
CICR-1061-01	CICR-1062-01	142711	0.149890	0.010452	0.254850
CICR-1063-01	CICR-1064-01	142558	0.154768	0.013556	0.246652
CICR-1063-01	CICR-1065-01	142258	0.152801	0.000216	0.253068
CICR-1064-01	CICR-1065-01	142879	0.120769	0.025475	0.134990
CICR-1067-01	CICR-1068-01	143216	0.119334	0.027789	0.112473
CICR-1071-01	CICR-1072-01	143367	0.150201	0.000386	0.250899
CICR-1074-01	CICR-1075-01	142084	0.148583	0.012358	0.227237
CICR-1074-01	CICR-1076-01	142883	0.155705	0.000343	0.254905
CICR-1075-01	CICR-1076-01	142507	0.117848	0.026888	0.123329
CICR-1081-01	CICR-1082-01	142498	0.153219	0.013013	0.228509
CICR-1081-01	CICR-1083-01	142723	0.152037	0.000373	0.250518
CICR-1082-01	CICR-1083-01	141894	0.156643	0.000381	0.247126
CICR-1093-01	CICR-1094-01	142605	0.153953	0.000281	0.246136
CICR-1096-01	CICR-1097-01	142672	0.151130	0.010388	0.266172
CICR-1100-01	CICR-1101-01	142193	0.147029	0.000163	0.251927
CICR-1100-01	CICR-1102-01	142938	0.148039	0.000216	0.247081
CICR-1103-01	CICR-1103-02	142502	0.232400	0.000015	0.498971
CICR-1103-01	CICR-1104-01	143183	0.154886	0.000311	0.249356
CICR-1103-02	CICR-1104-01	142858	0.155902	0.000301	0.249803
CICR-1105-01	CICR-1162-01	142834	0.101492	0.032680	0.062000
CICR-1106-01	CICR-1106-02	142697	0.239038	0.000003	0.499900
CICR-1107-01	CICR-1108-01	142505	0.149844	0.000148	0.254468
CICR-1107-01	CICR-1109-01	142897	0.152865	0.000257	0.246533
CICR-1112-01	CICR-1113-01	142853	0.155726	0.000392	0.255812
CICR-1114-01	CICR-1115-01	142608	0.150355	0.000136	0.244778
CICR-1114-01	CICR-1116-01	142133	0.157515	0.000180	0.246382
CICR-1121-01	CICR-1122-01	142386	0.100490	0.032467	0.068988
CICR-1125-01	CICR-1126-01	142671	0.152493	0.000157	0.254367
CICR-1131-01	CICR-1132-01	142829	0.153381	0.000112	0.250550
CICR-1134-01	CICR-1135-01	142502	0.117945	0.027702	0.113294
CICR-1141-01	CICR-1142-01	142747	0.149096	0.000110	0.252735
CICR-1143-01	CICR-1144-01	143050	0.155976	0.000157	0.249197
CICR-1144-01	CICR-1145-01	142994	0.152136	0.000299	0.252340
CICR-1148-01	CICR-1149-01	142758	0.150861	0.013869	0.238360
CICR-1154-01	CICR-1155-01	142183	0.154513	0.008869	0.254941
CICR-1154-01	CICR-1156-01	143047	0.148995	0.000345	0.251099
CICR-1155-01	CICR-1156-01	142450	0.148946	0.000258	0.253410
CICR-1157-01	CICR-1158-01	142934	0.150454	0.000165	0.251414
CICR-1160-01	CICR-1161-01	142539	0.147559	0.000249	0.244925
CICR-1163-01	CICR-1164-01	142622	0.151556	0.000346	0.254105
CICR-1165-01	CICR-1166-01	142675	0.149275	0.000275	0.248425
CICR-1168-01	CICR-1169-01	142783	0.151550	0.000204	0.247981
CICR-1169-01	CICR-1170-01	142561	0.151138	0.000282	0.251959
CICR-1174-01	CICR-1175-01	142848	0.151517	0.000103	0.256580
CICR-1174-01	CICR-1176-01	142621	0.148612	0.000246	0.251558
CICR-1180-01	CICR-1181-01	142715	0.156752	0.013667	0.248276
CICR-1189-01	CICR-1190-01	142440	0.156923	0.000393	0.247736
CICR-1189-01	CICR-1191-01	143043	0.122496	0.024254	0.131769
CICR-1189-01	CICR-1192-01	142597	0.102541	0.034101	0.064934
CICR-1190-01	CICR-1191-01	142463	0.155510	0.000273	0.254196
CICR-1190-01	CICR-1192-01	142489	0.121789	0.027638	0.130824
CICR-1191-01	CICR-1192-01	142519	0.147747	0.000343	0.253046
CICR-1193-01	CICR-1194-01	142202	0.155303	0.013312	0.262382
CICR-1195-01	CICR-1196-01	142533	0.152446	0.000291	0.249938
CICR-1195-01	CICR-1197-01	142542	0.148847	0.000278	0.256512
CICR-1199-01	CICR-1200-01	143110	0.151550	0.000350	0.246284
CICR-1201-01	CICR-1202-01	142485	0.152661	0.012963	0.230830
CICR-1201-01	CICR-1203-01	142903	0.150180	0.000347	0.250601
CICR-1202-01	CICR-1203-01	142889	0.153982	0.000103	0.249481
CICR-1209-01	CICR-1210-01	142980	0.149390	0.000221	0.251211
```

## CICR\_R7\_registry\_export.xlsx

[Open the file](inputs/CICR_R7_registry_export.xlsx) · Excel workbook, 26 KB

**Sheet: Samples**

| sample\_id | participant\_id | family\_id | relation\_to\_proband | reported\_sex | ancestry\_group | diagnosis | age\_at\_diagnosis | age\_at\_enrollment | site | specimen | library\_batch | run\_date | first\_release | consent\_status | consent\_status\_date |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CICR-1001-01 | CICR-1001 | F001 | Proband | M | EUR | HCM | 45 | 50 | HVH | Blood | B01 | 2023-10-17 | R1 | Active |   |
| CICR-1002-01 | CICR-1002 | F002 | Proband | M | EUR | HCM |   | 74 | HVH | Saliva | B01 | 2023-10-17 | R1 | Active |   |
| CICR-1003-01 | CICR-1003 | F003 | Proband | M | EUR | DCM | 58 | 60 | SRC | Blood | B01 | 2023-10-17 | R1 | Active |   |
| CICR-1004-01 | CICR-1004 | F004 | Proband | M | EUR | DCM | 36 | 41 | SRC | Blood | B01 | 2023-10-17 | R1 | Active |   |
| CICR-1005-01 | CICR-1005 | F005 | Proband | F | SAS | HCM | 50 | 50 | HVH | Blood | B01 | 2023-10-17 | R1 | Active |   |
| CICR-1006-01 | CICR-1006 | F005 | Cousin | M | SAS | HCM | 53 | 60 | HVH | Blood | B01 | 2023-10-17 | R1 | Active |   |
| CICR-1007-01 | CICR-1007 | F006 | Proband | F | EUR | HCM | 36 | 38 | SRC | Blood | B01 | 2023-10-17 | R1 | Active |   |
| CICR-1008-01 | CICR-1008 | F007 | Proband | M | AFR | HCM | 40 | 44 | CFM | Blood | B01 | 2023-10-17 | R1 | Active |   |
| CICR-1009-01 | CICR-1009 | F008 | Proband | M | EUR | DCM | 35 | 37 | SRC | Blood | B01 | 2023-10-17 | R1 | Active |   |
| CICR-1010-01 | CICR-1010 | F008 | Mother | F | EUR | Unaffected |   | 65 | SRC | Blood | B01 | 2023-10-17 | R1 | Active |   |
| CICR-1011-01 | CICR-1011 | F009 | Proband | M | AFR | HCM | 58 | 62 | HVH | Blood | B01 | 2023-10-17 | R1 | Active |   |
| CICR-1011-02 | CICR-1011 | F009 | Proband | M | AFR | HCM | 58 | 62 | HVH | Blood | B03 | 2024-06-11 | R3 | Active |   |
| CICR-1012-01 | CICR-1012 | F010 | Proband | M | EUR | DCM | 17 | 22 | HVH | Blood | B01 | 2023-10-17 | R1 | Active |   |
| CICR-1013-01 | CICR-1013 | F011 | Proband | F | EUR | DCM | 14 | 14 | SRC | Blood | B01 | 2023-10-17 | R1 | Active |   |
| CICR-1014-01 | CICR-1014 | F012 | Proband | M | EUR | HCM | 33 | 34 | SRC | Blood | B01 | 2023-10-17 | R1 | Active |   |
| CICR-1015-01 | CICR-1015 | F013 | Proband | M | AFR | HCM | 59 | 60 | HVH | Blood | B01 | 2023-10-17 | R1 | Active |   |
| CICR-1016-01 | CICR-1016 | F013 | Sibling | F | AFR | Unaffected |   | 55 | HVH | Saliva | B01 | 2023-10-17 | R1 | Active |   |
| CICR-1017-01 | CICR-1017 | F014 | Proband | F | EUR | HCM | 54 | 59 | HVH | Blood | B01 | 2023-10-17 | R1 | Active |   |
| CICR-1018-01 | CICR-1018 | F014 | Aunt/Uncle | M | EUR | HCM | 66 | 82 | HVH | Blood | B01 | 2023-10-17 | R1 | Active |   |
| CICR-1019-01 | CICR-1019 | F015 | Proband | F | EUR | DCM | 42 | 45 | CFM | Blood | B01 | 2023-10-17 | R1 | Active |   |
| CICR-1020-01 | CICR-1020 | F016 | Proband | M | AFR | HCM | 70 | 74 | CFM | Saliva | B01 | 2023-10-17 | R1 | Active |   |
| CICR-1021-01 | CICR-1021 | F016 | Child | M | AFR | HCM | 36 | 49 | CFM | Blood | B01 | 2023-10-17 | R1 | Active |   |
| CICR-1022-01 | CICR-1022 | F017 | Proband | F | AFR | DCM | 50 | 55 | PRH | Blood | B01 | 2023-10-17 | R1 | Withdrawn | 2025-08-19 |
| CICR-1023-01 | CICR-1023 | F018 | Proband | F | AFR | DCM | 46 | 46 | HVH | Saliva | B01 | 2023-10-17 | R1 | Active |   |
| CICR-1024-01 | CICR-1024 | F019 | Proband | M | AFR | DCM | 37 | 41 | SRC | Blood | B01 | 2023-10-17 | R1 | Active |   |
| CICR-1025-01 | CICR-1025 | F020 | Proband | M | EUR | DCM | 20 | 26 | CFM | Blood | B01 | 2023-10-17 | R1 | Active |   |
| CICR-1026-01 | CICR-1026 | F021 | Proband | M | EUR | DCM | 32 | 37 | HVH | Blood | B01 | 2023-10-17 | R1 | Active |   |
| CICR-1027-01 | CICR-1027 | F021 | Child | F | EUR | Unaffected |   | 10 | HVH | Blood | B02 | 2024-02-13 | R2 | Active |   |
| CICR-1028-01 | CICR-1028 | F022 | Proband | F | EUR | HCM | 51 | 56 | HVH | Blood | B02 | 2024-02-13 | R2 | Active |   |
| CICR-1029-01 | CICR-1029 | F022 | Mother | F | EUR | Unaffected |   | 82 | HVH | Blood | B02 | 2024-02-13 | R2 | Active |   |
| CICR-1030-01 | CICR-1030 | F022 | Father | M | EUR | Unaffected |   | 85 | HVH | Blood | B02 | 2024-02-13 | R2 | Active |   |
| CICR-1031-01 | CICR-1031 | F023 | Proband | M | EUR | HCM | 70 | 71 | HVH | Blood | B02 | 2024-02-13 | R2 | Active |   |
| CICR-1032-01 | CICR-1032 | F024 | Proband | M | EAS | HCM | 57 | 58 | HVH | Blood | B02 | 2024-02-13 | R2 | Active |   |
| CICR-1033-01 | CICR-1033 | F025 | Proband | M | EUR | DCM | 50 | 55 | PRH | Saliva | B02 | 2024-02-13 | R2 | Active |   |
| CICR-1033-02 | CICR-1033 | F025 | Proband | M | EUR | DCM | 50 | 55 | PRH | Blood | B05 | 2025-02-04 | R5 | Active |   |
| CICR-1034-01 | CICR-1034 | F026 | Proband | M | EUR | DCM | 61 | 65 | HVH | Blood | B02 | 2024-02-13 | R2 | Active |   |
| CICR-1035-01 | CICR-1035 | F026 | Spouse | F | EUR | Unaffected |   | 68 | HVH | Blood | B02 | 2024-02-13 | R2 | Active |   |
| CICR-1036-01 | CICR-1036 | F027 | Proband | F | AMR | ARVC | 42 | 46 | HVH | Blood | B02 | 2024-02-13 | R2 | Active |   |
| CICR-1037-01 | CICR-1037 | F028 | Proband | M | AFR | HCM | 47 | 51 | SRC | Blood | B02 | 2024-02-13 | R2 | Active |   |
| CICR-1038-01 | CICR-1038 | F029 | Proband | F | SAS | HCM | 32 | 35 | CFM | Blood | B02 | 2024-02-13 | R2 | Active |   |
| CICR-1039-01 | CICR-1039 | F030 | Proband | F | AFR | HCM | 35 | 38 | SRC | Blood | B02 | 2024-02-13 | R2 | Active |   |
| CICR-1040-01 | CICR-1040 | F030 | Sibling | F | AFR | Unaffected |   | 43 | SRC | Blood | B02 | 2024-02-13 | R2 | Active |   |
| CICR-1041-01 | CICR-1041 | F030 | Mother | F | AFR | Unaffected |   | 62 | SRC | Blood | B02 | 2024-02-13 | R2 | Active |   |
| CICR-1042-01 | CICR-1042 | F031 | Proband | M | EUR | HCM | 47 | 47 | SRC | Blood | B02 | 2024-02-13 | R2 | Active |   |
| CICR-1043-01 | CICR-1043 | F032 | Proband | M | EUR | HCM | 40 | 45 | SRC | Blood | B02 | 2024-02-13 | R2 | Active |   |
| CICR-1044-01 | CICR-1044 | F032 | Sibling | F | EUR | Unaffected |   | 48 | SRC | Blood | B02 | 2024-02-13 | R2 | Active |   |
| CICR-1045-01 | CICR-1045 | F033 | Proband | M | AFR | HCM | 39 | 41 | HVH | Blood | B02 | 2024-02-13 | R2 | Active |   |
| CICR-1046-01 | CICR-1046 | F034 | Proband | M | EUR | DCM |   | 59 | HVH | Saliva | B02 | 2024-02-13 | R2 | Active |   |
| CICR-1047-01 | CICR-1047 | F034 | Sibling | F | EUR | Unaffected |   | 57 | HVH | Blood | B02 | 2024-02-13 | R2 | Active |   |
| CICR-1048-01 | CICR-1048 | F035 | Proband | F | AFR | HCM | 47 | 53 | HVH | Blood | B02 | 2024-02-13 | R2 | Active |   |
| CICR-1049-01 | CICR-1049 | F036 | Proband | F | EUR | DCM | 21 | 27 | CFM | Blood | B02 | 2024-02-13 | R2 | Active |   |
| CICR-1050-01 | CICR-1050 | F037 | Proband | F | EUR | DCM | 47 | 53 | HVH | Blood | B02 | 2024-02-13 | R2 | Active |   |
| CICR-1051-01 | CICR-1051 | F038 | Proband | F | AFR | DCM | 29 | 30 | HVH | Saliva | B02 | 2024-02-13 | R2 | Active |   |
| CICR-1051-02 | CICR-1051 | F038 | Proband | F | AFR | DCM | 29 | 30 | HVH | Blood | B04 | 2024-10-08 | R4 | Active |   |
| CICR-1052-01 | CICR-1052 | F039 | Proband | F | EUR | HCM | 56 | 56 | CFM | Blood | B02 | 2024-02-13 | R2 | Active |   |
| CICR-1053-01 | CICR-1053 | F040 | Proband | M | EUR | HCM | 36 | 36 | SRC | Blood | B03 | 2024-06-11 | R3 | Active |   |
| CICR-1054-01 | CICR-1054 | F040 | Sibling | F | EUR | HCM | 26 | 34 | SRC | Blood | B03 | 2024-06-11 | R3 | Active |   |
| CICR-1055-01 | CICR-1055 | F041 | Proband | M | EUR | HCM | 42 | 43 | HVH | Blood | B03 | 2024-06-11 | R3 | Active |   |
| CICR-1056-01 | CICR-1056 | F042 | Proband | M | EUR | HCM | 40 | 42 | CFM | Blood | B03 | 2024-06-11 | R3 | Active |   |

… (159 more rows and more columns in the original file)

**Sheet: Findings**

| finding\_id | participant\_id | gene | transcript | variant | protein | consequence | zygosity | classification | classified\_on | prior\_classification |
|---|---|---|---|---|---|---|---|---|---|---|
| FND-0201 | CICR-1013 | TTN | NM\_001267550.2 | TTNtv (A-band) |   | frameshift | het | Likely pathogenic | 2023-11-14 |   |
| FND-0202 | CICR-1020 | TTR | NM\_000371.4 | c.424G&gt;A | p.Val142Ile | missense | het | Pathogenic | 2023-11-15 |   |
| FND-0203 | CICR-1003 | TTN | NM\_001267550.2 | TTNtv (A-band) |   | frameshift | het | Likely pathogenic | 2023-11-22 |   |
| FND-0204 | CICR-1009 | LMNA | NM\_170707.4 | c.1130G&gt;A | p.Arg377His | missense | het | Pathogenic | 2023-11-28 |   |
| FND-0205 | CICR-1010 | LMNA | NM\_170707.4 | c.1130G&gt;A | p.Arg377His | missense | het | Pathogenic | 2023-11-29 |   |
| FND-0206 | CICR-1011 | TTR | NM\_000371.4 | c.424G&gt;A | p.Val142Ile | missense | hom | Pathogenic | 2023-11-30 |   |
| FND-0207 | CICR-1017 | MYBPC3 | NM\_000256.3 | c.1504C&gt;T | p.Arg502Trp | missense | het | Pathogenic | 2023-12-02 |   |
| FND-0208 | CICR-1018 | MYBPC3 | NM\_000256.3 | c.1504C&gt;T | p.Arg502Trp | missense | het | Pathogenic | 2023-12-03 |   |
| FND-0209 | CICR-1002 | MYBPC3 | NM\_000256.3 | c.1504C&gt;T | p.Arg502Trp | missense | het | Pathogenic | 2023-12-07 |   |
| FND-0210 | CICR-1021 | TTR | NM\_000371.4 | c.424G&gt;A | p.Val142Ile | missense | het | Pathogenic | 2023-12-10 |   |
| FND-0211 | CICR-1015 | TPM1 | NM\_001018005.2 | c.523G&gt;A | p.Asp175Asn | missense | het | Pathogenic | 2023-12-11 |   |
| FND-0212 | CICR-1023 | TTN | NM\_001267550.2 | TTNtv (A-band) |   | frameshift | het | Likely pathogenic | 2023-12-12 |   |
| FND-0213 | CICR-1001 | MYBPC3 | NM\_000256.3 | c.772G&gt;A | p.Glu258Lys | missense | het | Pathogenic | 2023-12-14 |   |
| FND-0214 | CICR-1008 | TTR | NM\_000371.4 | c.424G&gt;A | p.Val142Ile | missense | het | Pathogenic | 2023-12-14 |   |
| FND-0215 | CICR-1034 | RBM20 | NM\_001134363.3 | c.1907G&gt;A | p.Arg636His | missense | het | Pathogenic | 2024-03-14 |   |
| FND-0216 | CICR-1033 | TTN | NM\_001267550.2 | TTNtv (A-band) |   | frameshift | het | Likely pathogenic | 2024-03-21 |   |
| FND-0217 | CICR-1036 | DSP | NM\_004415.4 | c.478C&gt;T | p.Arg160Ter | nonsense | het | Pathogenic | 2024-03-31 |   |
| FND-0218 | CICR-1038 | MYH7 | NM\_000257.4 | c.1988G&gt;A | p.Arg663His | missense | het | Pathogenic | 2024-04-06 |   |
| FND-0219 | CICR-1028 | MYL2 | NM\_000432.4 | c.173G&gt;A | p.Arg58Gln | missense | het | Pathogenic | 2024-04-09 |   |
| FND-0220 | CICR-1048 | TNNI3 | NM\_000363.5 | c.235C&gt;T | p.Arg79Cys | missense | het | Uncertain significance | 2024-04-10 |   |
| FND-0221 | CICR-1059 | PKP2 | NM\_004572.4 | c.235C&gt;T | p.Arg79Ter | nonsense | het | Pathogenic | 2024-07-10 |   |
| FND-0222 | CICR-1064 | PKP2 | NM\_004572.4 | c.2146-1G&gt;C |   | splice | het | Pathogenic | 2024-07-11 |   |
| FND-0223 | CICR-1074 | TTN | NM\_001267550.2 | TTNtv (A-band) |   | nonsense | het | Likely pathogenic | 2024-07-12 |   |
| FND-0224 | CICR-1076 | TTN | NM\_001267550.2 | TTNtv (A-band) |   | nonsense | het | Likely pathogenic | 2024-07-13 |   |
| FND-0225 | CICR-1054 | GLA | NM\_000169.3 | c.644A&gt;G | p.Asn215Ser | missense | het | Pathogenic | 2024-07-15 |   |
| FND-0226 | CICR-1055 | MYBPC3 | NM\_000256.3 | c.1504C&gt;T | p.Arg502Trp | missense | het | Pathogenic | 2024-07-16 |   |
| FND-0227 | CICR-1061 | MYH7 | NM\_000257.4 | c.2389G&gt;A | p.Ala797Thr | missense | het | Pathogenic | 2024-07-21 |   |
| FND-0228 | CICR-1053 | GLA | NM\_000169.3 | c.644A&gt;G | p.Asn215Ser | missense | hemi | Pathogenic | 2024-07-22 |   |
| FND-0229 | CICR-1065 | PKP2 | NM\_004572.4 | c.2146-1G&gt;C |   | splice | het | Pathogenic | 2024-07-24 |   |
| FND-0230 | CICR-1072 | DSG2 | NM\_001943.5 | c.166G&gt;A | p.Val56Met | missense | het | Uncertain significance | 2024-07-24 |   |
| FND-0231 | CICR-1071 | DSG2 | NM\_001943.5 | c.166G&gt;A | p.Val56Met | missense | het | Uncertain significance | 2024-07-29 |   |
| FND-0232 | CICR-1056 | MYH7 | NM\_000257.4 | c.5135G&gt;A | p.Arg1712Gln | missense | het | Likely pathogenic | 2024-08-02 |   |
| FND-0233 | CICR-1062 | MYH7 | NM\_000257.4 | c.2389G&gt;A | p.Ala797Thr | missense | het | Pathogenic | 2024-08-07 |   |
| FND-0234 | CICR-1063 | PKP2 | NM\_004572.4 | c.2146-1G&gt;C |   | splice | het | Pathogenic | 2024-08-09 |   |
| FND-0235 | CICR-1075 | TTN | NM\_001267550.2 | TTNtv (A-band) |   | nonsense | het | Likely pathogenic | 2024-08-11 |   |
| FND-0236 | CICR-1085 | TTR | NM\_000371.4 | c.424G&gt;A | p.Val142Ile | missense | het | Pathogenic | 2024-11-07 |   |
| FND-0237 | CICR-1098 | TTN | NM\_001267550.2 | TTNtv (A-band) |   | nonsense | het | Likely pathogenic | 2024-11-11 |   |
| FND-0238 | CICR-1093 | RBM20 | NM\_001134363.3 | c.1901G&gt;A | p.Arg634Gln | missense | het | Pathogenic | 2024-11-13 |   |
| FND-0239 | CICR-1081 | MYBPC3 | NM\_000256.3 | c.1504C&gt;T | p.Arg502Trp | missense | het | Pathogenic | 2024-11-15 |   |
| FND-0240 | CICR-1080 | MYBPC3 | NM\_000256.3 | c.3330+2T&gt;G |   | splice | het | Pathogenic | 2024-11-16 |   |
| FND-0241 | CICR-1094 | RBM20 | NM\_001134363.3 | c.1901G&gt;A | p.Arg634Gln | missense | het | Pathogenic | 2024-11-18 |   |
| FND-0242 | CICR-1082 | MYBPC3 | NM\_000256.3 | c.1504C&gt;T | p.Arg502Trp | missense | het | Pathogenic | 2024-11-20 |   |
| FND-0243 | CICR-1095 | LMNA | NM\_170707.4 | c.1930C&gt;T | p.Arg644Cys | missense | het | Uncertain significance | 2024-11-23 |   |
| FND-0244 | CICR-1087 | PKP2 | NM\_004572.4 | c.235C&gt;T | p.Arg79Ter | nonsense | het | Pathogenic | 2024-12-06 |   |
| FND-0245 | CICR-1109 | TTR | NM\_000371.4 | c.424G&gt;A | p.Val142Ile | missense | het | Pathogenic | 2025-03-06 |   |
| FND-0246 | CICR-1107 | TTR | NM\_000371.4 | c.424G&gt;A | p.Val142Ile | missense | het | Pathogenic | 2025-03-07 |   |
| FND-0247 | CICR-1106 | TTN | NM\_001267550.2 | TTNtv (A-band) |   | nonsense | het | Likely pathogenic | 2025-03-11 |   |
| FND-0248 | CICR-1112 | PKP2 | NM\_004572.4 | c.1237C&gt;T | p.Arg413Ter | nonsense | het | Pathogenic | 2025-03-13 |   |
| FND-0249 | CICR-1118 | MYBPC3 | NM\_000256.3 | c.1504C&gt;T | p.Arg502Trp | missense | het | Pathogenic | 2025-03-15 |   |
| FND-0250 | CICR-1121 | MYBPC3 | NM\_000256.3 | c.1504C&gt;T | p.Arg502Trp | missense | het | Pathogenic | 2025-03-17 |   |
| FND-0251 | CICR-1103 | MYBPC3 | NM\_000256.3 | c.2373dup | p.Trp792ValfsTer41 | frameshift | het | Pathogenic | 2025-03-20 |   |
| FND-0252 | CICR-1124 | TTR | NM\_000371.4 | c.424G&gt;A | p.Val142Ile | missense | het | Pathogenic | 2025-04-03 |   |
| FND-0253 | CICR-1122 | MYBPC3 | NM\_000256.3 | c.1504C&gt;T | p.Arg502Trp | missense | het | Pathogenic | 2025-04-05 |   |
| FND-0254 | CICR-1127 | MYH7 | NM\_000257.4 | c.2155C&gt;T | p.Arg719Trp | missense | het | Pathogenic | 2025-04-06 |   |
| FND-0255 | CICR-1129 | GLA | NM\_000169.3 | c.644A&gt;G | p.Asn215Ser | missense | het | Pathogenic | 2025-07-10 |   |
| FND-0256 | CICR-1140 | MYH7 | NM\_000257.4 | c.1988G&gt;A | p.Arg663His | missense | het | Pathogenic | 2025-07-10 |   |
| FND-0257 | CICR-1141 | PLN | NM\_002667.5 | c.40\_42del | p.Arg14del | inframe deletion | het | Pathogenic | 2025-07-10 |   |
| FND-0258 | CICR-1139 | MYH7 | NM\_000257.4 | c.1208G&gt;A | p.Arg403Gln | missense | het | Pathogenic | 2025-07-17 |   |
| FND-0259 | CICR-1147 | MYBPC3 | NM\_000256.3 | c.772G&gt;A | p.Glu258Lys | missense | het | Pathogenic | 2025-07-19 |   |

… (22 more rows in the original file)

**Sheet: Codes**

| field | code | meaning |
|---|---|---|
| site | HVH | Harpeth Valley Heart Clinic, Franklin |
| site | SRC | Stones River Cardiology, Murfreesboro |
| site | CFM | Caney Fork Medical Group, Smithville |
| site | PRH | Plateau Regional Heart Center, Cookeville |
| diagnosis | HCM | Hypertrophic cardiomyopathy |
| diagnosis | DCM | Dilated cardiomyopathy |
| diagnosis | ARVC | Arrhythmogenic right ventricular cardiomyopathy |
| diagnosis | LVNC | Left ventricular non-compaction |
| diagnosis | RCM | Restrictive cardiomyopathy |
| diagnosis | Unaffected | No cardiomyopathy on most recent echo or CMR |
| ancestry\_group | AFR | African / African American, assigned by PCA against 1000 Genomes and HGDP |
| ancestry\_group | AMR | Admixed American, assigned as above |
| ancestry\_group | EAS | East Asian, assigned as above |
| ancestry\_group | EUR | European, assigned as above |
| ancestry\_group | SAS | South Asian, assigned as above |
| sample\_id | -01, -02 | Library number within participant |
| zygosity | het / hom / hemi | Heterozygous / homozygous / hemizygous |
| variant | TTNtv (A-band) | TTN truncating variant in the A-band. Each is private to one family; the HGVS name is held in the curation database |
| age\_at\_diagnosis | (blank) | Unaffected, or affected with age not recorded |
| export | 2026-02-27 17:05 | Registry export at R7 data freeze, M. Brown |

## CICR\_R7\_release.bcftools\_stats.txt

[Open the file](inputs/CICR_R7_release.bcftools_stats.txt) · text, 31 KB

```
# This file was produced by bcftools stats (1.21+htslib-1.21).
# The command line was:	bcftools stats -f PASS -s - CICR_R7_release.autosomes.split.bcf
# Sections AF, QUAL, IDD, DP and HWE removed before filing (JM 2026-03-04)
#
# Definition of sets:
# ID	[2]id	[3]tab-separated file names
ID	0	CICR_R7_release.autosomes.split.bcf
# SN, Summary numbers:
# SN	[2]id	[3]key	[4]value
SN	0	number of samples:	201
SN	0	number of records:	23812130
SN	0	number of no-ALTs:	0
SN	0	number of SNPs:	19617170
SN	0	number of MNPs:	0
SN	0	number of indels:	4194960
SN	0	number of others:	0
SN	0	number of multiallelic sites:	0
SN	0	number of multiallelic SNP sites:	0
# TSTV, transitions/transversions:
# TSTV	[2]id	[3]ts	[4]tv	[5]ts/tv	[6]ts (1st ALT)	[7]tv (1st ALT)	[8]ts/tv (1st ALT)
TSTV	0	13248679	6368491	2.08	13248679	6368491	2.08
# SiS, Singleton stats:
# SiS	[2]id	[3]allele count	[4]number of SNPs	[5]number of transitions	[6]number of transversions	[7]number of indels	[8]repeat-consistent	[9]repeat-inconsistent	[10]not applicable
SiS	0	1	4952858	3362000	1590858	666450	0	0	666450
# ST, Substitution types:
# ST	[2]id	[3]type	[4]count
ST	0	A>C	722823
ST	0	A>G	3044546
ST	0	A>T	689070
ST	0	C>A	892862
ST	0	C>G	878214
ST	0	C>T	3585092
ST	0	G>A	3578468
ST	0	G>C	879488
ST	0	G>T	894136
ST	0	T>A	689707
ST	0	T>C	3040573
ST	0	T>G	722191
# PSC, Per-sample counts. Note that the ref/het/hom counts include only SNPs, for indels see PSI. The rest include both SNPs and indels.
# PSC	[2]id	[3]sample	[4]nRefHom	[5]nNonRefHom	[6]nHets	[7]nTransitions	[8]nTransversions	[9]nIndels	[10]average depth	[11]nSingletons	[12]nHapRef	[13]nHapAlt	[14]nMissing
PSC	0	CICR-1001-01	16025054	1417992	2162065	2410014	1170043	875914	35.2	20845	0	0	16749
PSC	0	CICR-1002-01	16009383	1406707	2176374	2411907	1171174	868050	30.4	27626	0	0	34315
PSC	0	CICR-1003-01	16019105	1421314	2162012	2412088	1171238	875646	33.4	23889	0	0	20471
PSC	0	CICR-1004-01	16010276	1419683	2166043	2414893	1170833	867815	39.4	24407	0	0	29401
PSC	0	CICR-1005-01	15945748	1480597	2177129	2463409	1194317	894121	32.1	63360	0	0	19023
PSC	0	CICR-1006-01	15924066	1468329	2216201	2483022	1201508	892174	34.6	83141	0	0	11909
PSC	0	CICR-1007-01	16024126	1416801	2163383	2411240	1168944	869037	35.1	23653	0	0	17862
PSC	0	CICR-1008-01	15371014	1401513	2823531	2845480	1379564	1026264	33.5	50689	0	0	29323
PSC	0	CICR-1009-01	16003724	1404354	2189326	2418201	1175479	878290	33.8	12767	0	0	27453
PSC	0	CICR-1010-01	16011180	1419087	2169917	2416524	1172480	876766	32.7	12140	0	0	23592
PSC	0	CICR-1011-02	15470933	1391378	2744976	2784769	1351585	1004873	35.4	51980	0	0	13727
PSC	0	CICR-1012-01	16003200	1422579	2173703	2421064	1175218	879023	31.8	28309	0	0	24568
PSC	0	CICR-1013-01	16049257	1400612	2158366	2395379	1163599	865868	38.7	22953	0	0	12411
PSC	0	CICR-1014-01	16011924	1418463	2176920	2419609	1175774	879123	36.8	22151	0	0	13699
PSC	0	CICR-1015-01	15467533	1399899	2741827	2792397	1349329	1010709	34.0	23756	0	0	10988
PSC	0	CICR-1016-01	15525663	1404522	2672191	2746434	1330279	1005919	36.6	23315	0	0	20548
PSC	0	CICR-1017-01	16021255	1404160	2176299	2410908	1169551	870197	34.5	19519	0	0	21467
PSC	0	CICR-1018-01	16001120	1417947	2185053	2425849	1177151	876009	31.3	19375	0	0	18126
PSC	0	CICR-1019-01	16008621	1407198	2186781	2420088	1173891	878501	35.0	26599	0	0	20237
PSC	0	CICR-1020-01	15481054	1404416	2706974	2769012	1342378	996536	31.2	21314	0	0	34342
PSC	0	CICR-1021-01	15449915	1399613	2742122	2787060	1354675	1002187	31.9	28816	0	0	35445
PSC	0	CICR-1023-01	15477677	1392342	2731767	2775662	1348447	996698	35.5	52961	0	0	21367
PSC	0	CICR-1024-01	15461580	1389782	2746508	2788620	1347670	999156	33.2	51073	0	0	26806
PSC	0	CICR-1025-01	16001872	1420505	2180167	2422213	1178459	874040	34.6	29213	0	0	20314
PSC	0	CICR-1026-01	16046275	1411071	2139226	2390602	1159695	872378	31.7	12931	0	0	28609
PSC	0	CICR-1027-01	16048934	1403041	2153719	2393925	1162835	883003	32.6	15727	0	0	15939
PSC	0	CICR-1028-01	16024692	1423191	2139845	2397132	1165904	866597	30.3	1034	0	0	40893
PSC	0	CICR-1029-01	16033734	1407205	2166217	2407221	1166201	872735	36.1	14453	0	0	13909
PSC	0	CICR-1030-01	15995021	1410005	2202208	2431497	1180716	876550	35.3	13546	0	0	13800
PSC	0	CICR-1031-01	15987424	1424981	2191191	2433743	1182429	884439	36.1	27790	0	0	18854
PSC	0	CICR-1032-01	15985511	1580648	2029874	2431958	1178564	887829	30.3	102425	0	0	29357
PSC	0	CICR-1033-01	15997044	1410728	2199822	2429373	1181177	877698	36.1	25033	0	0	13301
PSC	0	CICR-1034-01	16031652	1419018	2153978	2405184	1167812	868452	37.4	24358	0	0	17392
PSC	0	CICR-1035-01	16025097	1414164	2159670	2408543	1165291	878048	30.3	22831	0	0	25333
PSC	0	CICR-1036-01	15980246	1433749	2182982	2432932	1183799	894880	32.2	41282	0	0	28047
PSC	0	CICR-1037-01	15390555	1389876	2804794	2824981	1369689	1025303	33.3	55866	0	0	44369
PSC	0	CICR-1038-01	15935712	1466526	2183702	2459191	1191037	896336	32.9	83993	0	0	43376
PSC	0	CICR-1039-01	15497384	1394617	2703392	2758983	1339026	1006460	34.9	12443	0	0	30247
PSC	0	CICR-1040-01	15493368	1386520	2723323	2769482	1340361	1004626	33.7	14634	0	0	19388
PSC	0	CICR-1041-01	15552307	1418458	2628030	2724506	1321982	984042	39.1	11164	0	0	25521
PSC	0	CICR-1042-01	16003347	1418709	2166123	2415560	1169272	877929	35.0	17735	0	0	40266
PSC	0	CICR-1043-01	16005682	1415724	2179717	2419630	1175811	864256	33.3	13241	0	0	22288
PSC	0	CICR-1044-01	16019309	1409673	2175239	2413067	1171845	878589	39.0	13384	0	0	17986
PSC	0	CICR-1045-01	15470779	1394512	2734436	2776719	1352229	1003337	34.1	55234	0	0	24227
PSC	0	CICR-1046-01	15977134	1429757	2189160	2436089	1182828	882441	35.4	12444	0	0	29333
PSC	0	CICR-1047-01	16010544	1401427	2177029	2411632	1166824	871881	35.2	11482	0	0	39126
PSC	0	CICR-1048-01	15468915	1400541	2725098	2778338	1347301	994126	33.2	53509	0	0	31412
PSC	0	CICR-1049-01	16021833	1413587	2160994	2405919	1168662	860043	35.4	25873	0	0	28829
PSC	0	CICR-1050-01	16005287	1423197	2170835	2420262	1173770	876226	33.6	28084	0	0	24794
PSC	0	CICR-1051-02	15424910	1404667	2763512	2805700	1362479	1011923	34.4	49279	0	0	33446
PSC	0	CICR-1052-01	16042987	1413458	2145062	2396837	1161683	871352	35.8	18281	0	0	21755
PSC	0	CICR-1053-01	16009325	1411410	2182535	2418078	1175867	872491	34.5	14335	0	0	19306
PSC	0	CICR-1054-01	16009685	1406920	2187160	2419392	1174688	870112	36.8	14578	0	0	18619
PSC	0	CICR-1055-01	16014974	1412448	2178935	2418041	1173342	870234	36.5	27289	0	0	15019
PSC	0	CICR-1056-01	15986927	1424585	2189507	2431667	1182425	873829	38.7	25879	0	0	22433
PSC	0	CICR-1057-01	16031881	1436695	2131507	2401672	1166530	864236	34.7	17716	0	0	23732
PSC	0	CICR-1058-02	16043671	1408433	2158191	2401181	1165443	872952	39.3	23024	0	0	9549
PSC	0	CICR-1059-01	16044991	1428265	2130133	2396128	1162270	854960	32.0	20769	0	0	19141
PSC	0	CICR-1060-01	16007068	1415298	2188151	2430340	1173109	878997	34.0	27579	0	0	9241
PSC	0	CICR-1062-01	15998609	1416860	2185658	2425266	1177252	878413	39.1	25325	0	0	22282
PSC	0	CICR-1063-01	16022284	1423250	2155812	2407320	1171742	868494	35.3	6403	0	0	21979
PSC	0	CICR-1064-01	16053120	1424122	2128088	2392640	1159570	872553	37.6	8226	0	0	16445
PSC	0	CICR-1065-01	16033032	1407190	2166073	2405861	1167402	874317	35.8	10000	0	0	15105
PSC	0	CICR-1066-01	15536915	1406208	2655428	2733139	1328497	994155	35.4	44792	0	0	25860
PSC	0	CICR-1067-01	15949896	1462285	2192461	2460509	1194237	890435	34.1	73601	0	0	17400
PSC	0	CICR-1068-01	15909722	1469658	2207211	2477371	1199498	895332	33.9	64855	0	0	42472
PSC	0	CICR-1069-01	15560364	1397032	2651277	2725986	1322323	987154	40.0	40925	0	0	11802
PSC	0	CICR-1070-01	15953405	1441921	2215324	2461875	1195370	898960	36.7	40032	0	0	9056
PSC	0	CICR-1071-01	15488687	1395668	2708446	2763455	1340659	1008193	34.6	25548	0	0	33846
PSC	0	CICR-1072-01	15519379	1403720	2676749	2743793	1336676	995420	38.5	27306	0	0	24059
PSC	0	CICR-1073-01	15416865	1404309	2774831	2814608	1364532	1016344	40.4	46497	0	0	29397
PSC	0	CICR-1074-01	16012000	1414062	2174852	2415278	1173636	868053	36.9	6640	0	0	22579
PSC	0	CICR-1075-01	16021580	1411105	2169642	2408890	1171857	882958	36.0	10099	0	0	20616
PSC	0	CICR-1076-01	15987943	1412927	2201582	2434711	1179798	875162	36.2	11682	0	0	20443
PSC	0	CICR-1077-01	16019165	1423613	2152701	2407062	1169252	871363	37.0	24346	0	0	30127
PSC	0	CICR-1078-01	15974603	1427680	2188319	2435027	1180972	882707	33.0	26078	0	0	36901
PSC	0	CICR-1079-01	15944088	1462906	2186260	2457831	1191335	883025	33.0	94862	0	0	33218
PSC	0	CICR-1081-01	15967487	1426041	2198148	2440343	1183846	879905	33.0	6591	0	0	35409
PSC	0	CICR-1082-01	15998855	1406291	2196948	2424981	1178258	881584	34.1	7714	0	0	20940
PSC	0	CICR-1083-01	16043692	1407591	2150186	2396698	1161079	863833	38.3	6432	0	0	21808
PSC	0	CICR-1084-01	16012601	1440034	2146594	2416782	1169846	858204	32.9	20460	0	0	24919
PSC	0	CICR-1085-01	15457040	1410420	2723438	2782419	1351439	1008768	34.0	54362	0	0	36489
PSC	0	CICR-1087-01	16020805	1557303	2022508	2412924	1166887	889459	33.7	106005	0	0	22993
PSC	0	CICR-1088-01	16013501	1550546	2029207	2411449	1168304	897396	32.0	135118	0	0	33217
PSC	0	CICR-1089-01	15998760	1427128	2180830	2430204	1177754	883326	32.1	27559	0	0	14517
PSC	0	CICR-1090-01	15950247	1436678	2213918	2456058	1194538	886197	32.9	47422	0	0	22677
PSC	0	CICR-1091-01	15475782	1405891	2715381	2775917	1345355	997055	33.1	50760	0	0	27939
PSC	0	CICR-1092-01	15999324	1429933	2153395	2412925	1170403	875923	29.6	24089	0	0	47942
PSC	0	CICR-1093-01	15967842	1417294	2216809	2445634	1188469	881032	35.8	11970	0	0	21146
PSC	0	CICR-1094-01	16011143	1405945	2182096	2414892	1173149	887348	36.3	14672	0	0	24981
PSC	0	CICR-1096-01	15992835	1564280	2050005	2432072	1182213	892372	31.8	49297	0	0	13959
PSC	0	CICR-1097-01	15966029	1565445	2066748	2446305	1185888	888741	36.5	54067	0	0	26317
PSC	0	CICR-1098-01	16032325	1430090	2137074	2402064	1165100	863848	37.8	20640	0	0	24557
PSC	0	CICR-1099-01	16013666	1410633	2172734	2412343	1171024	871754	32.1	29435	0	0	27969
PSC	0	CICR-1100-01	15981802	1425632	2193765	2437342	1182055	868551	34.2	1104	0	0	22183
PSC	0	CICR-1101-01	16012359	1420866	2160597	2411169	1170294	872861	35.7	11817	0	0	32428
PSC	0	CICR-1102-01	16028733	1393310	2179407	2405313	1167404	874925	36.0	14137	0	0	21834
PSC	0	CICR-1103-01	16005068	1418079	2177489	2421228	1174340	869633	37.8	13017	0	0	22964
PSC	0	CICR-1104-01	16051683	1418557	2134260	2393694	1159123	869835	40.0	12276	0	0	17598
PSC	0	CICR-1105-01	16027873	1400017	2181278	2411549	1169746	876021	41.8	22758	0	0	11114
PSC	0	CICR-1106-02	16010768	1433049	2162183	2420405	1174827	867652	35.9	20476	0	0	15514
PSC	0	CICR-1107-01	15367768	1391216	2840974	2848605	1383585	1033413	38.2	2632	0	0	23906
PSC	0	CICR-1108-01	15472025	1404182	2722769	2780483	1346468	1006241	39.3	24971	0	0	25270
PSC	0	CICR-1109-01	15454026	1403181	2742265	2792085	1353361	1018487	33.1	25989	0	0	24581
PSC	0	CICR-1110-01	15995624	1402555	2201662	2428894	1175323	869153	36.5	29324	0	0	24069
PSC	0	CICR-1111-01	15919901	1434764	2241647	2476873	1199538	903808	35.9	50986	0	0	28970
PSC	0	CICR-1112-01	15914325	1428942	2262270	2485376	1205836	898174	33.4	25015	0	0	16157
PSC	0	CICR-1113-01	15943503	1426718	2235118	2465941	1195895	884131	36.5	17951	0	0	16432
PSC	0	CICR-1114-01	15449735	1397020	2755363	2799962	1352421	998660	39.5	2355	0	0	20906
PSC	0	CICR-1115-01	15388274	1418720	2783086	2829889	1371917	1013230	36.9	24099	0	0	37625
PSC	0	CICR-1116-01	15489642	1393282	2716738	2767144	1342876	1006952	36.4	22807	0	0	24317
PSC	0	CICR-1117-01	15998338	1401912	2202206	2427267	1176851	881347	37.2	30251	0	0	20437
PSC	0	CICR-1118-01	15998484	1420492	2185098	2428763	1176827	870208	34.1	24204	0	0	18189
PSC	0	CICR-1119-01	16016782	1407212	2174974	2414532	1167654	880900	32.9	24618	0	0	25281
PSC	0	CICR-1120-01	16015964	1412267	2178440	2419143	1171564	872306	34.3	26629	0	0	14582
PSC	0	CICR-1121-01	16017321	1419196	2161042	2410950	1169288	868872	32.2	23428	0	0	27238
PSC	0	CICR-1122-01	16022553	1417628	2159501	2408278	1168851	872635	41.4	21937	0	0	24289
PSC	0	CICR-1123-01	16017765	1446235	2140289	2414347	1172177	864854	37.3	21638	0	0	17891
PSC	0	CICR-1124-01	15458332	1395069	2747476	2789620	1352925	1007923	32.0	58731	0	0	22630
PSC	0	CICR-1125-01	16017413	1420856	2163256	2414751	1169361	863891	36.8	13241	0	0	21730
PSC	0	CICR-1126-01	16035453	1409958	2159090	2404468	1164580	871278	33.3	8863	0	0	17597
PSC	0	CICR-1127-01	16035114	1417572	2150524	2401586	1166510	868109	35.1	23199	0	0	19389
PSC	0	CICR-1128-01	15491178	1405668	2707652	2768628	1344692	993940	42.3	42020	0	0	17600
PSC	0	CICR-1129-01	16041573	1422834	2139198	2401997	1160035	865028	34.1	17901	0	0	18841
PSC	0	CICR-1130-01	16026589	1432917	2146477	2409453	1169941	871084	40.5	22202	0	0	15538
PSC	0	CICR-1131-01	16017907	1409352	2186707	2419254	1176805	879261	45.6	26658	0	0	4450
PSC	0	CICR-1133-01	15982726	1417755	2184843	2426416	1176182	871631	31.1	25724	0	0	44231
PSC	0	CICR-1134-01	15475572	1401308	2726559	2779888	1347979	1012926	38.2	37763	0	0	19071
PSC	0	CICR-1135-01	15458465	1407589	2741095	2793544	1355140	1004197	40.1	38618	0	0	13919
PSC	0	CICR-1136-01	16016658	1405310	2175999	2412143	1169166	875501	33.6	29670	0	0	26672
PSC	0	CICR-1137-01	15976182	1432572	2195874	2444499	1183947	879341	37.2	37160	0	0	17420
PSC	0	CICR-1138-01	15912651	1443286	2239706	2482882	1200110	894882	39.5	49738	0	0	29899
PSC	0	CICR-1139-01	16005386	1423227	2165578	2416455	1172350	874129	33.7	25819	0	0	31916
PSC	0	CICR-1140-01	16024826	1409157	2174704	2410821	1173040	882587	40.5	26540	0	0	11782
PSC	0	CICR-1141-01	15991845	1405033	2210428	2434161	1181300	878419	39.6	12954	0	0	13701
PSC	0	CICR-1142-01	16031147	1421578	2149481	2406549	1164510	869059	38.6	10262	0	0	20784
PSC	0	CICR-1143-01	15451816	1392340	2759303	2795198	1356445	1002701	35.8	54991	0	0	19044
PSC	0	CICR-1145-01	15508354	1410245	2676427	2750529	1336143	987720	35.1	43859	0	0	30756
PSC	0	CICR-1146-01	16046847	1419367	2139566	2394983	1163950	871688	39.3	23353	0	0	15820
PSC	0	CICR-1147-01	15450063	1403506	2738232	2791080	1350658	1011121	32.5	46722	0	0	35236
PSC	0	CICR-1148-01	15920906	1453868	2225024	2478945	1199947	878487	31.3	20527	0	0	24129
PSC	0	CICR-1149-01	15916696	1439136	2242012	2479312	1201836	907098	40.2	27365	0	0	26843
PSC	0	CICR-1150-01	15412509	1397821	2786470	2817812	1366479	1005893	38.1	58769	0	0	28292
PSC	0	CICR-1151-01	15463996	1407907	2735114	2790837	1352184	993576	34.7	40886	0	0	14102
PSC	0	CICR-1152-01	15432034	1406027	2764797	2808985	1361839	1010999	38.7	45494	0	0	19878
PSC	0	CICR-1153-01	15521429	1411826	2661259	2739930	1333155	972111	31.0	52341	0	0	31467
PSC	0	CICR-1154-01	15548478	1384609	2663594	2726022	1322181	986814	30.8	14751	0	0	28458
PSC	0	CICR-1155-01	15444236	1401056	2754749	2800628	1355177	1005012	35.8	10760	0	0	23791
PSC	0	CICR-1156-01	15457874	1387683	2754693	2786507	1355869	1017496	39.2	13070	0	0	23500
PSC	0	CICR-1157-01	16011117	1413171	2170784	2412819	1171136	875815	32.9	11664	0	0	30693
PSC	0	CICR-1158-01	16030066	1415017	2154532	2403150	1166399	875122	38.4	12095	0	0	24383
PSC	0	CICR-1159-01	16026538	1421571	2156310	2410901	1166980	854742	35.3	21634	0	0	17710
PSC	0	CICR-1160-01	15439262	1409377	2747687	2797033	1360031	1012460	30.5	29104	0	0	28951
PSC	0	CICR-1161-01	15600779	1405111	2592508	2693928	1303691	965679	33.8	22717	0	0	26073
PSC	0	CICR-1162-01	16018725	1402603	2184100	2413227	1173476	880802	37.8	27514	0	0	16309
PSC	0	CICR-1163-01	15451177	1406494	2732545	2788270	1350769	1010440	35.9	26546	0	0	37437
PSC	0	CICR-1164-01	15419802	1406898	2772427	2816307	1363018	1007068	39.6	22942	0	0	25060
PSC	0	CICR-1165-01	16013585	1416638	2166430	2411752	1171316	884998	32.3	14626	0	0	28496
PSC	0	CICR-1166-01	15996769	1418666	2178163	2422249	1174580	877417	38.1	10579	0	0	32739
PSC	0	CICR-1167-01	16014740	1414037	2170564	2413723	1170878	890050	34.7	28973	0	0	24763
PSC	0	CICR-1168-01	15543478	1402188	2650713	2730137	1322764	980151	39.1	25618	0	0	28877
PSC	0	CICR-1169-01	15512545	1413362	2672827	2750044	1336145	995917	36.5	2058	0	0	25606
PSC	0	CICR-1170-01	15501645	1404081	2698328	2760828	1341581	1007907	33.0	24817	0	0	18218
PSC	0	CICR-1171-01	15470458	1397928	2734073	2783434	1348567	1008318	35.4	44350	0	0	20433
PSC	0	CICR-1172-01	16022561	1419839	2156054	2408458	1167435	864473	36.3	22883	0	0	25995
PSC	0	CICR-1173-01	16008945	1414103	2173101	2415273	1171931	869253	37.7	21659	0	0	29197
PSC	0	CICR-1174-01	16024922	1415344	2159125	2408271	1166198	869610	37.2	1304	0	0	24694
PSC	0	CICR-1175-01	16035137	1429148	2137377	2402170	1164355	863526	40.4	10825	0	0	21539
PSC	0	CICR-1176-01	16064132	1407354	2124600	2378191	1153763	873836	34.6	10095	0	0	29284
PSC	0	CICR-1177-01	16000640	1410970	2191323	2426996	1175297	870716	31.8	22741	0	0	19774
PSC	0	CICR-1178-01	16043413	1428645	2140497	2403460	1165682	860597	35.7	23954	0	0	6410
PSC	0	CICR-1179-01	15478416	1396271	2728816	2776117	1348970	998144	37.0	49887	0	0	18983
PSC	0	CICR-1180-01	15896384	1457267	2251726	2497684	1211309	880412	34.2	22044	0	0	16380
PSC	0	CICR-1181-01	15935516	1432141	2241125	2475083	1198183	902641	41.2	21509	0	0	11651
PSC	0	CICR-1182-01	16019824	1421896	2167425	2419373	1169948	862471	37.8	22086	0	0	11147
PSC	0	CICR-1183-01	15492500	1406907	2689743	2759907	1336743	1000940	36.0	44988	0	0	38917
PSC	0	CICR-1184-01	16002882	1425938	2178569	2428415	1176092	870166	39.0	19823	0	0	13585
PSC	0	CICR-1188-01	15425121	1416427	2758517	2809603	1365341	1002058	34.9	43887	0	0	23757
PSC	0	CICR-1189-01	16025678	1423814	2158124	2411694	1170244	871957	37.8	6204	0	0	13270
PSC	0	CICR-1190-01	16043469	1419918	2140977	2399829	1161066	881959	41.2	3943	0	0	17787
PSC	0	CICR-1191-01	16023326	1410556	2169145	2411509	1168192	876891	44.4	5081	0	0	19644
PSC	0	CICR-1192-01	15995680	1422097	2189026	2430571	1180552	862970	39.7	7318	0	0	14399
PSC	0	CICR-1193-01	15402299	1400624	2800075	2829708	1370991	1022303	37.4	29028	0	0	19684
PSC	0	CICR-1194-01	15480429	1399746	2715805	2770842	1344709	1001158	34.5	25500	0	0	29431
PSC	0	CICR-1195-01	16006302	1410082	2187911	2422305	1175688	878186	36.6	1278	0	0	17882
PSC	0	CICR-1196-01	15979979	1418609	2191600	2428728	1181481	884265	32.0	12191	0	0	37476
PSC	0	CICR-1197-01	16023711	1424869	2156682	2411333	1170218	864898	39.6	13974	0	0	16540
PSC	0	CICR-1198-01	16010934	1402235	2176298	2409977	1168556	888747	34.9	27431	0	0	38477
PSC	0	CICR-1199-01	16027008	1415489	2162805	2408119	1170175	871666	41.3	11712	0	0	16484
PSC	0	CICR-1200-01	16013249	1416209	2177766	2423319	1170656	865838	41.8	11766	0	0	13814
PSC	0	CICR-1201-01	15926498	1420770	2257976	2476806	1201940	907368	35.3	13619	0	0	16564
PSC	0	CICR-1202-01	15927597	1442408	2229451	2473194	1198665	904566	36.3	12167	0	0	24604
PSC	0	CICR-1203-01	15926765	1431252	2246589	2474534	1203307	895426	35.5	11837	0	0	17451
PSC	0	CICR-1204-01	15402964	1407782	2794097	2829401	1372478	1009735	38.5	55111	0	0	17121
PSC	0	CICR-1205-01	15926741	1440701	2231842	2475020	1197523	893512	42.5	40133	0	0	24843
PSC	0	CICR-1206-01	15935054	1432586	2239218	2471151	1200653	884601	39.1	51181	0	0	14323
PSC	0	CICR-1208-01	15383068	1398699	2814642	2837117	1376224	1006404	34.1	55798	0	0	28835
PSC	0	CICR-1209-01	16014138	1413306	2172921	2414229	1171998	865788	37.1	10341	0	0	23341
PSC	0	CICR-1210-01	16003072	1435310	2162931	2420971	1177270	875562	35.0	10902	0	0	22024
PSC	0	CICR-1211-01	15974471	1420440	2211305	2448275	1183470	882799	36.4	24052	0	0	15215
PSC	0	CICR-1212-01	15947079	1461090	2192213	2458946	1194357	898585	35.1	94563	0	0	23317
# PSI, Per-Sample Indels. Note that alt-het genotypes with both ins and del allele are counted twice, in both nInsHets and nDelHets.
# PSI	[2]id	[3]sample	[4]in-frame	[5]out-frame	[6]not applicable	[7]out/(in+out) ratio	[8]nInsHets	[9]nDelHets	[10]nInsAltHoms	[11]nDelAltHoms
PSI	0	CICR-1001-01	0	0	0	0.00	250081	293431	178248	154154
PSI	0	CICR-1002-01	0	0	0	0.00	246538	290796	176648	154068
PSI	0	CICR-1003-01	0	0	0	0.00	248101	293341	178193	156011
PSI	0	CICR-1004-01	0	0	0	0.00	243967	290718	176600	156530
PSI	0	CICR-1005-01	0	0	0	0.00	253868	299530	181953	158770
PSI	0	CICR-1006-01	0	0	0	0.00	255348	298878	181557	156391

… (the rest is in the original file)
```

## CICR\_R7\_unrelated\_sfs.tsv

[Open the file](inputs/CICR_R7_unrelated_sfs.tsv) · table, 9 KB

| # CICR R7 unrelated set, n\_samples=145. Autosomes, PASS, split to biallelic, sites with no missing genotype. |   |   |   |   |   |
|---|---|---|---|---|---|
| # AC = alternate allele count. Ti and Tv are SNVs only. Rows with AC = AN are sites where every genome is homozygous alternate. |   |   |   |   |   |
| AC | AN | n\_snv | n\_ts | n\_tv | n\_indel |
| 1 | 290 | 4755387 | 3230454 | 1524933 | 632160 |
| 2 | 290 | 1697594 | 1154731 | 542863 | 390222 |
| 3 | 290 | 983073 | 667756 | 315317 | 230173 |
| 4 | 290 | 666174 | 450687 | 215487 | 158594 |
| 5 | 290 | 498390 | 336792 | 161598 | 119659 |
| 6 | 290 | 395872 | 266818 | 129054 | 95770 |
| 7 | 290 | 330377 | 222743 | 107634 | 80077 |
| 8 | 290 | 284687 | 192203 | 92484 | 68821 |
| 9 | 290 | 248251 | 167503 | 80748 | 60545 |
| 10 | 290 | 221504 | 149309 | 72195 | 54175 |
| 11 | 290 | 201097 | 135709 | 65388 | 49289 |
| 12 | 290 | 183640 | 123492 | 60148 | 44908 |
| 13 | 290 | 169006 | 113759 | 55247 | 41293 |
| 14 | 290 | 156154 | 105225 | 50929 | 38231 |
| 15 | 290 | 146080 | 98386 | 47694 | 35651 |
| 16 | 290 | 137222 | 92479 | 44743 | 33670 |
| 17 | 290 | 128187 | 86269 | 41918 | 31559 |
| 18 | 290 | 121416 | 81595 | 39821 | 29755 |
| 19 | 290 | 114427 | 76978 | 37449 | 28145 |
| 20 | 290 | 108931 | 73092 | 35839 | 26664 |
| 21 | 290 | 103536 | 69384 | 34152 | 25486 |
| 22 | 290 | 99386 | 66861 | 32525 | 24407 |
| 23 | 290 | 94719 | 63643 | 31076 | 23243 |
| 24 | 290 | 91262 | 61355 | 29907 | 22287 |
| 25 | 290 | 87576 | 58662 | 28914 | 21396 |
| 26 | 290 | 84106 | 56468 | 27638 | 20596 |
| 27 | 290 | 80329 | 53906 | 26423 | 19715 |
| 28 | 290 | 78001 | 52317 | 25684 | 19102 |
| 29 | 290 | 75441 | 50472 | 24969 | 18403 |
| 30 | 290 | 72968 | 48983 | 23985 | 17899 |
| 31 | 290 | 70208 | 47233 | 22975 | 17221 |
| 32 | 290 | 68266 | 45882 | 22384 | 16762 |
| 33 | 290 | 66081 | 44335 | 21746 | 16308 |
| 34 | 290 | 64175 | 43100 | 21075 | 15727 |
| 35 | 290 | 62751 | 42201 | 20550 | 15262 |
| 36 | 290 | 60610 | 40505 | 20105 | 14879 |
| 37 | 290 | 59133 | 39704 | 19429 | 14467 |
| 38 | 290 | 57761 | 38828 | 18933 | 14038 |
| 39 | 290 | 55992 | 37648 | 18344 | 13748 |
| 40 | 290 | 54683 | 36834 | 17849 | 13477 |
| 41 | 290 | 53390 | 35927 | 17463 | 13044 |
| 42 | 290 | 52111 | 35014 | 17097 | 12736 |
| 43 | 290 | 50669 | 34045 | 16624 | 12403 |
| 44 | 290 | 49744 | 33452 | 16292 | 12179 |
| 45 | 290 | 48857 | 32777 | 16080 | 11844 |
| 46 | 290 | 47311 | 31768 | 15543 | 11592 |
| 47 | 290 | 46697 | 31409 | 15288 | 11440 |
| 48 | 290 | 45606 | 30733 | 14873 | 11117 |
| 49 | 290 | 44556 | 29912 | 14644 | 10966 |
| 50 | 290 | 44070 | 29591 | 14479 | 10763 |
| 51 | 290 | 43020 | 28899 | 14121 | 10506 |
| 52 | 290 | 41903 | 28206 | 13697 | 10314 |
| 53 | 290 | 41297 | 27730 | 13567 | 10169 |
| 54 | 290 | 40603 | 27337 | 13266 | 9906 |
| 55 | 290 | 39759 | 26652 | 13107 | 9713 |
| 56 | 290 | 39168 | 26293 | 12875 | 9514 |
| 57 | 290 | 38380 | 25763 | 12617 | 9393 |

… (233 more rows in the original file)

## CICR\_R7\_vep\_counts.tsv

[Open the file](inputs/CICR_R7_vep_counts.tsv) · table, 8 KB

| # CICR R7 release callset, autosomes, PASS. Variants carried (het or hom alt) per genome. |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| # VEP 113, MANE Select transcript (canonical where none), most severe consequence. pLoF\_HC = LOFTEE high confidence. gnomAD v4.1 genomes. |   |   |   |   |   |   |
| sample\_id | synonymous | missense | missense\_gnomad\_lt\_0.001 | inframe\_indel | pLoF\_HC | pLoF\_HC\_gnomad\_lt\_0.001 |
| CICR-1001-01 | 10517 | 9380 | 97 | 189 | 132 | 8 |
| CICR-1002-01 | 10402 | 9411 | 86 | 181 | 95 | 14 |
| CICR-1003-01 | 10407 | 9367 | 100 | 172 | 93 | 15 |
| CICR-1004-01 | 10277 | 9496 | 85 | 182 | 108 | 8 |
| CICR-1005-01 | 10544 | 9375 | 176 | 185 | 122 | 14 |
| CICR-1006-01 | 10773 | 9687 | 173 | 193 | 115 | 22 |
| CICR-1007-01 | 10418 | 9423 | 112 | 177 | 108 | 11 |
| CICR-1008-01 | 12374 | 10933 | 122 | 196 | 140 | 16 |
| CICR-1009-01 | 10366 | 9428 | 106 | 166 | 100 | 8 |
| CICR-1010-01 | 10365 | 9365 | 124 | 190 | 96 | 11 |
| CICR-1011-02 | 12097 | 10637 | 147 | 201 | 155 | 10 |
| CICR-1012-01 | 10556 | 9582 | 107 | 186 | 140 | 13 |
| CICR-1013-01 | 10215 | 9280 | 91 | 206 | 120 | 7 |
| CICR-1014-01 | 10390 | 9259 | 93 | 186 | 110 | 15 |
| CICR-1015-01 | 12119 | 10796 | 136 | 198 | 140 | 15 |
| CICR-1016-01 | 12075 | 10705 | 127 | 212 | 127 | 7 |
| CICR-1017-01 | 10403 | 9358 | 97 | 186 | 117 | 11 |
| CICR-1018-01 | 10466 | 9388 | 99 | 177 | 117 | 11 |
| CICR-1019-01 | 10372 | 9382 | 88 | 187 | 129 | 5 |
| CICR-1020-01 | 11902 | 10615 | 155 | 220 | 137 | 11 |
| CICR-1021-01 | 12195 | 11011 | 133 | 202 | 136 | 11 |
| CICR-1023-01 | 12002 | 10943 | 128 | 216 | 141 | 11 |
| CICR-1024-01 | 12010 | 10842 | 142 | 209 | 139 | 16 |
| CICR-1025-01 | 10540 | 9506 | 107 | 176 | 116 | 17 |
| CICR-1026-01 | 10384 | 9318 | 100 | 187 | 100 | 9 |
| CICR-1027-01 | 10489 | 9492 | 94 | 181 | 112 | 16 |
| CICR-1028-01 | 10465 | 9405 | 95 | 171 | 114 | 10 |
| CICR-1029-01 | 10473 | 9433 | 93 | 174 | 123 | 17 |
| CICR-1030-01 | 10483 | 9477 | 87 | 182 | 126 | 7 |
| CICR-1031-01 | 10571 | 9533 | 88 | 177 | 117 | 15 |
| CICR-1032-01 | 10443 | 9553 | 173 | 177 | 121 | 17 |
| CICR-1033-01 | 10523 | 9325 | 84 | 168 | 115 | 12 |
| CICR-1034-01 | 10233 | 9455 | 91 | 172 | 124 | 9 |
| CICR-1035-01 | 10432 | 9468 | 104 | 176 | 141 | 7 |
| CICR-1036-01 | 10641 | 9637 | 123 | 182 | 117 | 7 |
| CICR-1037-01 | 12280 | 11108 | 153 | 205 | 136 | 21 |
| CICR-1038-01 | 10559 | 9643 | 155 | 191 | 119 | 21 |
| CICR-1039-01 | 12199 | 10798 | 132 | 212 | 129 | 11 |
| CICR-1040-01 | 12125 | 10820 | 129 | 203 | 143 | 10 |
| CICR-1041-01 | 11801 | 10453 | 140 | 202 | 130 | 13 |
| CICR-1042-01 | 10367 | 9400 | 103 | 180 | 112 | 7 |
| CICR-1043-01 | 10192 | 9496 | 97 | 176 | 111 | 5 |
| CICR-1044-01 | 10319 | 9498 | 86 | 180 | 115 | 8 |
| CICR-1045-01 | 12081 | 10736 | 124 | 205 | 124 | 11 |
| CICR-1046-01 | 10456 | 9414 | 84 | 187 | 102 | 10 |
| CICR-1047-01 | 10414 | 9470 | 101 | 179 | 119 | 10 |
| CICR-1048-01 | 11888 | 10781 | 133 | 210 | 140 | 12 |
| CICR-1049-01 | 10352 | 9429 | 96 | 177 | 136 | 9 |
| CICR-1050-01 | 10496 | 9430 | 87 | 197 | 135 | 12 |
| CICR-1051-02 | 11965 | 10832 | 147 | 220 | 132 | 12 |
| CICR-1052-01 | 10447 | 9568 | 91 | 177 | 114 | 13 |
| CICR-1053-01 | 10425 | 9401 | 100 | 175 | 111 | 9 |
| CICR-1054-01 | 10330 | 9444 | 92 | 171 | 101 | 9 |
| CICR-1055-01 | 10401 | 9491 | 97 | 169 | 122 | 9 |
| CICR-1056-01 | 10562 | 9402 | 95 | 173 | 103 | 9 |
| CICR-1057-01 | 10107 | 9285 | 109 | 182 | 117 | 9 |
| CICR-1058-02 | 10487 | 9495 | 98 | 177 | 122 | 8 |

… (144 more rows in the original file)
