# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Freeze2\_release\_note\_2024-02.pdf

[Open the file](inputs/Freeze2_release_note_2024-02.pdf) · PDF, 3 KB

```
Coyote Creek Community Biobank | Freeze 2 release note
Page 1
Freeze 2: summary statistics
Coyote Creek Community Biobank, San Jose, California. Release date 29 February 2024.
What is in this release
Freeze 2 holds 141 whole genomes from adults who joined the Biobank in 2022 and 2023. Blood DNA was
sequenced at a service laboratory on the NovaSeq 6000 to a target of 30x and aligned to GRCh38. All
genomes were called together. Participants described themselves as Vietnamese, European, Mexican or
Black or African American. Numbers by group will be given once every group is large enough to report.
A typical genome
Per genome
Median
Interquartile range
Mean coverage
33.5
31.7 to 34.9
SNVs
3,552,000
3,538,000 to 3,597,000
Indels
610,000
607,000 to 616,000
Het:hom ratio
1.58
1.36 to 1.61
Ti/Tv
2.06
2.06 to 2.07
Singletons
51,000
45,000 to 56,000
Table 1. Whole-genome statistics for the 141 genomes in Freeze 2. SNV: single nucleotide variant. Indel:
small insertion or deletion. Singleton: a variant with one copy among the genomes of this freeze.
How the figures were made
Variants were called with GATK HaplotypeCaller and joint genotyping, filtered with VQSR, and counted at
PASS sites. Genomes below 25x mean coverage, above 2% contamination or below 97% call rate were left
out.
Who this describes
These are volunteers. The figures describe the people in this release and should not be read as estimates for
San Jose, for California or for any community.
Access
Researchers may apply for individual-level data through the access committee:
access@coyotecreekbiobank.org.
```

## GOV-007\_public\_disclosure\_policy.pdf

[Open the file](inputs/GOV-007_public_disclosure_policy.pdf) · PDF, 3 KB

```
Coyote Creek Community Biobank | GOV-007 Public disclosure of participant data
Page 1
GOV-007 Public disclosure of participant data
Version 1.3, adopted 2025-06-11. Owner: Peggy Burke, Participant Governance.
1. Scope
This policy covers anything the Biobank publishes without an access agreement: release notes, statistics
workbooks, web pages, talks and posters. Files shared under an access agreement are covered by
GOV-005.
2. Consent
A participant may withdraw at any time, by any route, without giving a reason. A withdrawal covers
everything that person has given us. It applies to every release dated after we receive it. Figures already
published are not recalled.
3. Numbers of people
A count of people from 1 to 10 is not published. Any other statistic describing a group is published only if it
rests on at least 20 people. Small groups may be combined under a plain label. A group that has been
combined should be thanked by name in the text, without a number.
4. Individuals
No public document carries a sample number, a participant number or a plate position. No public document
describes a finding in one person's genome, whether or not the person is named. Internal documents may
use sample and participant numbers and must be marked Internal.
5. Findings about participants
Statistics staff do not contact participants. Anything in a genome that may matter to the person goes to
Participant Governance, who decide what happens next.
6. Describing groups
Groups are self-described at enrolment from a list with a free-text option. They are not genetic categories.
The collection is made of volunteers from Santa Clara County and nearby and is not a sample of any
population. Publications say so.
7. Review
Public documents go to the owner of this policy before release. Allow two working days.
```

## README\_freeze3\_handoff.txt

[Open the file](inputs/README_freeze3_handoff.txt) · text, 2 KB

```
Freeze 3 hand-off
Arjun Salazar, 2026-04-10

freeze3_manifest.csv
  One row per tube, 384 tubes, 8 plates of 48. Export from the LIMS. Group, sex
  and birth year are what the participant gave at enrolment. Wells run down the
  columns: A01, B01 ... H01, A02 ...
  first_freeze = the freeze the tube was sequenced for.

freeze3_sample_metrics.tsv
  Whole genome, GRCh38, PASS sites, one row per tube, order is whatever the
  scheduler gave me. All 384 were called together, Freeze 2 tubes included
  (re-called from the original CRAMs with the same pipeline version).
  n_singleton = variants with one copy among the 384 tubes, carried by this one.
  chrX_ploidy / chrY_ploidy = depth on the chromosome relative to autosomes, x2.
  inferred_sex = female if chrX_ploidy > 1.5, else male if chrY_ploidy > 0.7,
  else undetermined. I have not gone through these against the manifest.

freeze3_king.kin0
  KING --kinship, autosomes, pairs with kinship above 0.0442. Everything not
  listed is below that.

declared_relatives.csv
  What participants told us at enrolment, by participant number.

freeze3_preview_windows.vcf.gz
  Joint calls for the two open-download windows, all 384 tubes, GRCh38:
    chr20:35,400,001-35,800,000
    chrX:2,600,001-3,100,000
  As it came out of the joint caller and VQSR. INFO/AC and INFO/AN are for all
  384. Multi-allelic sites are not split.

freeze3_callable.bed
  Callable regions inside the windows. BED, so 0-based start.

consent_log_to_2026-04-10.csv
  From Peggy's tracker, everything since the first enrolment that touched a
  participant record.

bcftools is not on the stats machine. Python is.
```

## SSP-014\_summary\_statistics\_v2.1.docx

[Open the file](inputs/SSP-014_summary_statistics_v2.1.docx) · Word document, 38 KB

Coyote Creek Community Biobank, San Jose, CA  
Version 2.1, effective 2026-02-16. Owner: Walter Henry, Data Standards. Replaces v2.0 (preview windows added).

#### 1. Purpose

Every data freeze goes out with a set of summary statistics describing the genomes in it. They are read by participants, by researchers deciding whether to apply for access, and by reviewers. This document fixes the definitions so that one freeze can be read beside the next.

#### 2. Which genomes are in the release

- Mean coverage at least 25x, contamination estimate (freemix) no more than 0.02, call rate at least 0.97. A genome must meet all three.

- Consent in force on the release date. See GOV-007.

- A genome is released only if we know whose it is. Where the record and the genome disagree and the files do not settle the matter, the genome is withheld.

- Each person is counted once.

#### 3. Two sample sets

Released set: every genome that meets section 2. Used for Tables 1, 2 and 5.

Unrelated set: the largest subset of the released set in which no two people are related at second degree or closer, judged from the kinship estimates and not from declared relationships. Where there is a choice between sets of the same size, keep the one with the higher total mean coverage. Used for Tables 3 and 4.

#### 4. Definitions

| **Term**          | **Definition**                                                                                                                                                                           |
|-------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Variant           | An alternate allele, seen at least once in the sample set being described. A site with two alternate alleles counts as two variants. The spanning-deletion symbol (\*) is not a variant. |
| SNV, indel        | SNV: one base replaced by another. Indel: everything else in these files.                                                                                                                |
| Eligible position | FILTER is PASS and the position falls inside the callable regions file.                                                                                                                  |
| Allele frequency  | Alternate allele count divided by the number of alleles called in the sample set. Missing genotypes are not reference genotypes.                                                         |
| Singleton         | A variant with one copy in the sample set.                                                                                                                                               |
| Frequency class   | Singleton; two or more copies and below 1%; 1% to below 5%; 5% and above.                                                                                                                |
| Ti/Tv             | Transitions divided by transversions, SNVs only.                                                                                                                                         |
| Het:hom ratio     | Heterozygous SNV genotypes divided by homozygous alternate SNV genotypes, per genome.                                                                                                    |
| Known variant     | The record carries an rs number.                                                                                                                                                         |
| Per-kilobase rate | Per 1,000 callable bases in the window.                                                                                                                                                  |

#### 5. Tables

| **Table**               | **Contents**                                                                                                                                                                              |
|-------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1 Participants          | Released genomes by self-described group and reported sex.                                                                                                                                |
| 2 Per-genome statistics | For each group and overall: genomes, then median and interquartile range of mean coverage, SNVs, indels, het:hom ratio, Ti/Tv and singletons. Whole genome, from the sample metrics file. |
| 3 Preview windows       | For the chr20 window and the chrX window: callable bases, SNVs, indels, Ti/Tv for all SNVs and for singleton SNVs, number of variants in each frequency class, share of variants known.   |
| 4 Group comparison      | Variation within each group in the chr20 window, SNVs only, set out so that a reader can see which groups are more diverse and which less.                                                |
| 5 Freeze to freeze      | The main whole-genome figures beside those of the previous freeze, with an explanation of any difference over 2%.                                                                         |

#### 6. Style

Counts per genome to the nearest thousand, ratios to two decimals, percentages to one decimal. Groups are named as participants named them. Every table states its sample set and the number of genomes. Each table must be readable without the text.

## consent\_log\_to\_2026-04-10.csv

[Open the file](inputs/consent_log_to_2026-04-10.csv) · CSV table, 4 KB

| date | participant\_id | event | note |
|---|---|---|---|
| 2022-08-02 | CCP-1028 | enrolment note | Enrolled at library event |
| 2022-12-18 | CCP-1821 | contact update | Prefers e-mail |
| 2023-01-05 | CCP-1883 | contact update | New postal address, same ZIP3 |
| 2023-01-15 | CCP-1484 | enrolment note | Enrolled at library event |
| 2023-03-08 | CCP-1807 | enrolment note | Second draw needed, first tube clotted |
| 2023-03-18 | CCP-1776 | contact update | Married name recorded |
| 2023-04-19 | CCP-1080 | contact update | Prefers contact in Spanish |
| 2023-04-27 | CCP-1938 | contact update | Prefers e-mail |
| 2023-05-08 | CCP-1088 | contact update | Prefers contact in Vietnamese |
| 2023-08-28 | CCP-1715 | contact update | Prefers e-mail |
| 2023-09-19 | CCP-1840 | contact update | Married name recorded |
| 2024-01-28 | CCP-1301 | contact update | Prefers contact in Spanish |
| 2024-06-30 | CCP-1645 | contact update | Prefers contact in Spanish |
| 2024-10-17 | CCP-1924 | enrolment note | Second draw needed, first tube clotted |
| 2024-11-22 | CCP-1252 | enrolment note | Interpreter present |
| 2024-11-30 | CCP-1793 | contact update | Married name recorded |
| 2024-12-25 | CCP-1478 | contact update | Prefers contact in Vietnamese |
| 2025-01-05 | CCP-1504 | enrolment note | Enrolled at library event |
| 2025-01-10 | CCP-1786 | contact update | Prefers e-mail |
| 2025-01-12 | CCP-1457 | enrolment note | Fasting declined, not required |
| 2025-01-18 | CCP-1128 | re-consent | Consent form v4 signed, all tiers |
| 2025-01-20 | CCP-1516 | re-consent | Consent form v4 signed, all tiers |
| 2025-01-24 | CCP-1434 | re-consent | Consent form v4 signed, all tiers |
| 2025-01-25 | CCP-1480 | re-consent | Consent form v4 signed, all tiers |
| 2025-01-26 | CCP-1061 | re-consent | Consent form v4 signed, all tiers |
| 2025-01-27 | CCP-1421 | contact update | Prefers e-mail |
| 2025-02-08 | CCP-1380 | re-consent | Consent form v4 signed, all tiers |
| 2025-02-12 | CCP-1714 | re-consent | Consent form v4 signed, all tiers |
| 2025-02-15 | CCP-1662 | re-consent | Consent form v4 signed, all tiers |
| 2025-02-16 | CCP-2003 | re-consent | Consent form v4 signed, all tiers |
| 2025-02-17 | CCP-1461 | enrolment note | Interpreter present |
| 2025-02-21 | CCP-2183 | re-consent | Consent form v4 signed, all tiers |
| 2025-02-22 | CCP-1315 | re-consent | Consent form v4 signed, all tiers |
| 2025-02-23 | CCP-1049 | re-consent | Consent form v4 signed, all tiers |
| 2025-02-25 | CCP-1162 | re-consent | Consent form v4 signed, all tiers |
| 2025-03-05 | CCP-2108 | re-consent | Consent form v4 signed, all tiers |
| 2025-03-17 | CCP-1643 | re-consent | Consent form v4 signed, all tiers |
| 2025-03-18 | CCP-1050 | re-consent | Consent form v4 signed, all tiers |
| 2025-03-25 | CCP-1367 | enrolment note | Enrolled at Story Road health fair. Thinks he gave a sample "at the library a while back", no card with him. New ID issued. |
| 2025-04-10 | CCP-1990 | contact update | Prefers e-mail |
| 2025-04-11 | CCP-1328 | contact update | New mobile number |
| 2025-04-16 | CCP-2031 | contact update | Prefers e-mail |
| 2025-05-08 | CCP-1129 | contact update | Prefers contact in Spanish |
| 2025-05-11 | CCP-1237 | enrolment note | Second draw needed, first tube clotted |
| 2025-05-21 | CCP-1185 | contact update | New postal address, same ZIP3 |
| 2025-07-10 | CCP-1436 | contact update | Married name recorded |
| 2025-07-27 | CCP-1552 | contact update | Prefers contact in Spanish |
| 2025-08-05 | CCP-1125 | contact update | New postal address, same ZIP3 |
| 2025-10-02 | CCP-2236 | withdrawal | Full withdrawal before sequencing. |
| 2025-12-11 | CCP-2099 | withdrawal | Full withdrawal by e-mail. |
| 2026-01-08 | CCP-2099 | withdrawal rescinded | Called back after talking to family, signed form v4 again. |
| 2026-02-03 | CCP-1856 | withdrawal | Full withdrawal, signed form received. |
| 2026-03-19 | CCP-1484 | withdrawal | Full withdrawal by phone. Wants nothing of theirs in any future release. Letter sent 03-20. |
| 2026-04-06 | CCP-1201 | withdrawal | Full withdrawal, signed form received. |

## declared\_relatives.csv

[Open the file](inputs/declared_relatives.csv) · CSV table, 1 KB

| participant\_id | relationship | relative\_participant\_id |
|---|---|---|
| CCP-1011 | mother of | CCP-1962 |
| CCP-1025 | sibling of | CCP-1240 |
| CCP-1097 | sibling of | CCP-2119 |
| CCP-1109 | father of | CCP-1953 |
| CCP-1127 | aunt of | CCP-1072 |
| CCP-1198 | sibling of | CCP-1978 |
| CCP-1222 | cousin of | CCP-1339 |
| CCP-1233 | mother of | CCP-1953 |
| CCP-1244 | cousin of | CCP-1646 |
| CCP-1264 | mother of | CCP-2132 |
| CCP-1389 | mother of | CCP-2170 |
| CCP-1406 | cousin of | CCP-1790 |
| CCP-1467 | aunt of | CCP-1792 |
| CCP-1657 | sibling of | CCP-1601 |
| CCP-1704 | father of | CCP-1139 |
| CCP-1834 | father of | CCP-1814 |
| CCP-1888 | mother of | CCP-1308 |
| CCP-2019 | father of | CCP-2170 |
| CCP-2049 | identical twin of | CCP-1120 |
| CCP-2050 | uncle of | CCP-1792 |
| CCP-2083 | sibling of | CCP-1038 |
| CCP-2096 | sibling of | CCP-2173 |
| CCP-2115 | uncle of | CCP-1072 |
| CCP-2122 | father of | CCP-1962 |
| CCP-2136 | sibling of | CCP-1697 |
| CCP-2186 | mother of | CCP-1859 |

## freeze3\_callable.bed

[Open the file](inputs/freeze3_callable.bed) · BED file, 2 KB

```
chr20	35400000	35410490
chr20	35410840	35412686
chr20	35413905	35427286
chr20	35427435	35433040
chr20	35433802	35437476
chr20	35438754	35452012
chr20	35453829	35464639
chr20	35465132	35482493
chr20	35484718	35492601
chr20	35494281	35506017
chr20	35507479	35509034
chr20	35509782	35514854
chr20	35518637	35525015
chr20	35526182	35535913
chr20	35537004	35559891
chr20	35560132	35571588
chr20	35576404	35594544
chr20	35596126	35607304
chr20	35608926	35615545
chr20	35615948	35620897
chr20	35626663	35631015
chr20	35634144	35638550
chr20	35639615	35650739
chr20	35653169	35661008
chr20	35661698	35668786
chr20	35669797	35681218
chr20	35681642	35687233
chr20	35689487	35691616
chr20	35693243	35695562
chr20	35696423	35708558
chr20	35710071	35716375
chr20	35717482	35720500
chr20	35721124	35729211
chr20	35729588	35735338
chr20	35736997	35747945
chr20	35748007	35752663
chr20	35755771	35766044
chr20	35767230	35773156
chr20	35775104	35782391
chr20	35782824	35800000
chrX	2600000	2611590
chrX	2612430	2621083
chrX	2621494	2629378
chrX	2630099	2634717
chrX	2638522	2646001
chrX	2646896	2650853
chrX	2651294	2654159
chrX	2656405	2675510
chrX	2675767	2681870
chrX	2682134	2698548
chrX	2699900	2705952
chrX	2707097	2712607
chrX	2712747	2718244
chrX	2719706	2722680
chrX	2724776	2737079
chrX	2741347	2750802
chrX	2751261	2766213
chrX	2766668	2769526
chrX	2770742	2772997
chrX	2773064	2775683
chrX	2776654	2788743
chrX	2788868	2791455
chrX	2794005	2808530
chrX	2810106	2817985
chrX	2818544	2829066
chrX	2829397	2842100
chrX	2843390	2844854
chrX	2847371	2849404
chrX	2850446	2866327
chrX	2866429	2871109
chrX	2871309	2889568
chrX	2891812	2906191
chrX	2906340	2907886
chrX	2908591	2918472
chrX	2920154	2934769
chrX	2937027	2939029
chrX	2940010	2950400
chrX	2951132	2962238
chrX	2963035	2970702
chrX	2971672	2988318
chrX	2988424	2993786
chrX	2994654	2998368
chrX	2998397	3005601
chrX	3005945	3013667
chrX	3014440	3020399
chrX	3024683	3033917
chrX	3036727	3042882
chrX	3044179	3054854
chrX	3059633	3072358
chrX	3072933	3074667
chrX	3076567	3087921
chrX	3088491	3100000
```

## freeze3\_king.kin0

[Open the file](inputs/freeze3_king.kin0) · KIN0 file, 2 KB

```
FID1	ID1	FID2	ID2	N_SNP	HetHet	IBS0	Kinship
CC3-20163	CC3-20163	CC3-20226	CC3-20226	1783630	0.1944	0.0002	0.2481
CC3-20163	CC3-20163	CC3-22839	CC3-22839	1785239	0.1771	0.0002	0.2527
CC3-20224	CC3-20224	CC3-25173	CC3-25173	1888990	0.1317	0.0355	0.0615
CC3-20409	CC3-20409	CC3-21459	CC3-21459	1886716	0.191	0.0002	0.251
CC3-20847	CC3-20847	CC3-22886	CC3-22886	1880287	0.1576	0.0301	0.127
CC3-20847	CC3-20847	CC3-22947	CC3-22947	1878966	0.1577	0.0236	0.1293
CC3-20966	CC3-20966	CC3-25397	CC3-25397	1891457	0.1364	0.044	0.0457
CC3-20970	CC3-20970	CC3-24836	CC3-24836	1882364	0.1525	0.0258	0.1236
CC3-21078	CC3-21078	CC3-22826	CC3-22826	1892597	0.1841	0.0002	0.2465
CC3-21440	CC3-21440	CC3-26272	CC3-26272	1890321	0.1823	0.0123	0.2467
CC3-21639	CC3-21639	CC3-23688	CC3-23688	1893545	0.1458	0.0412	0.0625
CC3-21724	CC3-21724	CC3-26137	CC3-26137	1891269	0.1316	0.044	0.046
CC3-21959	CC3-21959	CC3-22364	CC3-22364	1892596	0.1819	0.0107	0.2389
CC3-22025	CC3-22025	CC3-27306	CC3-27306	1879909	0.2654	0.0001	0.4977
CC3-22193	CC3-22193	CC3-27608	CC3-27608	1886528	0.1714	0.0123	0.2546
CC3-22259	CC3-22259	CC3-25137	CC3-25137	1889185	0.1362	0.044	0.0482
CC3-22276	CC3-22276	CC3-23881	CC3-23881	1893924	0.1728	0.0116	0.25
CC3-23026	CC3-23026	CC3-24497	CC3-24497	1893542	0.1771	0.0002	0.2552
CC3-23171	CC3-23171	CC3-23592	CC3-23592	1885577	0.1768	0.0125	0.2456
CC3-23540	CC3-23540	CC3-25362	CC3-25362	1890700	0.134	0.044	0.0474
CC3-23896	CC3-23896	CC3-25795	CC3-25795	1882922	0.1317	0.044	0.0445
CC3-23922	CC3-23922	CC3-29184	CC3-29184	1887663	0.2642	0.0001	0.497
CC3-24421	CC3-24421	CC3-27961	CC3-27961	1889564	0.1851	0.0104	0.2427
CC3-24497	CC3-24497	CC3-28170	CC3-28170	1882146	0.1846	0.0002	0.2437
CC3-24836	CC3-24836	CC3-25174	CC3-25174	1892216	0.1599	0.0262	0.1125
CC3-24840	CC3-24840	CC3-25963	CC3-25963	1880858	0.1801	0.0117	0.2544
CC3-24861	CC3-24861	CC3-27396	CC3-27396	1888042	0.1865	0.0002	0.2473
CC3-24942	CC3-24942	CC3-27336	CC3-27336	1889374	0.1885	0.0002	0.2625
CC3-24953	CC3-24953	CC3-25805	CC3-25805	1888233	0.178	0.0129	0.2536
CC3-26204	CC3-26204	CC3-26310	CC3-26310	1888616	0.1361	0.0348	0.0614
CC3-26328	CC3-26328	CC3-29219	CC3-29219	1891838	0.1761	0.0002	0.2486
CC3-28278	CC3-28278	CC3-28674	CC3-28674	1873841	0.171	0.0002	0.252
CC3-28412	CC3-28412	CC3-29339	CC3-29339	1888418	0.1846	0.0002	0.2527
CC3-28622	CC3-28622	CC3-28674	CC3-28674	1876848	0.1824	0.0002	0.248
```

## freeze3\_manifest.csv

[Open the file](inputs/freeze3_manifest.csv) · CSV table, 42 KB

| sample\_id | participant\_id | enrolment\_date | self\_described\_group | reported\_sex | birth\_year | zip3 | plate | well | library\_kit | shear\_input\_ng | library\_date | instrument | first\_freeze |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CC3-20163 | CCP-1953 | 2022-11-30 | Vietnamese | F | 1994 | 951 | P01 | A01 | TruSeq Nano DNA | 95 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-20224 | CCP-1790 | 2022-07-23 | European | F | 1977 | 951 | P01 | B01 | TruSeq Nano DNA | 103 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-20226 | CCP-1233 | 2022-07-03 | Vietnamese | F | 1969 | 940 | P01 | C01 | TruSeq Nano DNA | 101 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-20227 | CCP-1872 | 2023-02-04 | Vietnamese | M | 1960 | 951 | P01 | D01 | TruSeq Nano DNA | 101 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-20243 | CCP-2018 | 2023-04-12 | Vietnamese | F | 1963 | 951 | P01 | E01 | TruSeq Nano DNA | 103 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-20255 | CCP-1258 | 2022-08-29 | Vietnamese | M | 1949 | 951 | P01 | F01 | TruSeq Nano DNA | 97 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-20295 | CCP-1444 | 2022-06-30 | Mexican | F | 2002 | 951 | P01 | G01 | TruSeq Nano DNA | 104 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-20362 | CCP-1426 | 2022-12-29 | Vietnamese | M | 1974 | 951 | P01 | H01 | TruSeq Nano DNA | 98 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-20409 | CCP-1704 | 2023-02-27 | Vietnamese | M | 1963 | 951 | P01 | A02 | TruSeq Nano DNA | 105 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-20490 | CCP-1688 | 2022-08-08 | Vietnamese | F | 1985 | 950 | P01 | B02 | TruSeq Nano DNA | 98 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-20508 | CCP-1306 | 2022-11-20 | European | M | 1941 | 950 | P01 | C02 | TruSeq Nano DNA | 98 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-20517 | CCP-1965 | 2022-08-08 | Vietnamese | F | 1981 | 940 | P01 | D02 | TruSeq Nano DNA | 99 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-20559 | CCP-1865 | 2022-11-12 | Mexican | M | 1944 | 951 | P01 | E02 | TruSeq Nano DNA | 98 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-20627 | CCP-1795 | 2022-07-31 | Vietnamese | F | 1992 | 951 | P01 | F02 | TruSeq Nano DNA | 103 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-20630 | CCP-1083 | 2022-08-02 | Vietnamese | F | 1988 | 951 | P01 | G02 | TruSeq Nano DNA | 97 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-20632 | CCP-1147 | 2022-12-16 | Vietnamese | F | 1963 | 951 | P01 | H02 | TruSeq Nano DNA | 95 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-20636 | CCP-1049 | 2023-03-22 | Vietnamese | F | 1951 | 951 | P01 | A03 | TruSeq Nano DNA | 105 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-20644 | CCP-1174 | 2022-07-25 | European | M | 1980 | 951 | P01 | B03 | TruSeq Nano DNA | 99 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-20831 | CCP-1555 | 2022-08-30 | Vietnamese | M | 1954 | 945 | P01 | C03 | TruSeq Nano DNA | 97 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-20846 | CCP-1516 | 2022-07-10 | European | F | 1963 | 951 | P01 | D03 | TruSeq Nano DNA | 103 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-20847 | CCP-1072 | 2023-02-28 | European | F | 1999 | 950 | P01 | E03 | TruSeq Nano DNA | 103 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-20856 | CCP-2169 | 2022-11-09 | Vietnamese | M | 1968 | 951 | P01 | F03 | TruSeq Nano DNA | 103 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-20861 | CCP-2066 | 2022-10-20 | European | F | 1966 | 945 | P01 | G03 | TruSeq Nano DNA | 103 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-20902 | CCP-1751 | 2023-03-18 | European | M | 1946 | 951 | P01 | H03 | TruSeq Nano DNA | 101 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-20907 | CCP-1981 | 2022-10-04 | Vietnamese | F | 1952 | 951 | P01 | A04 | TruSeq Nano DNA | 105 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-20914 | CCP-1505 | 2022-08-12 | Mexican | M | 1950 | 951 | P01 | B04 | TruSeq Nano DNA | 96 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-20931 | CCP-1433 | 2023-03-02 | Vietnamese | F | 1997 | 945 | P01 | C04 | TruSeq Nano DNA | 103 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-20966 | CCP-1938 | 2022-10-14 | Mexican | M | 2003 | 940 | P01 | D04 | TruSeq Nano DNA | 98 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-20970 | CCP-2050 | 2023-01-09 | Mexican | M | 1965 | 951 | P01 | E04 | TruSeq Nano DNA | 102 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-20987 | CCP-1607 | 2023-01-12 | Vietnamese | F | 1950 | 951 | P01 | F04 | TruSeq Nano DNA | 104 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-21034 | CCP-1663 | 2022-07-23 | Vietnamese | M | 1986 | 951 | P01 | G04 | TruSeq Nano DNA | 99 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-21075 | CCP-1288 | 2023-03-13 | Mexican | M | 1990 | 951 | P01 | H04 | TruSeq Nano DNA | 105 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-21078 | CCP-1264 | 2022-11-13 | European | F | 1962 | 951 | P01 | A05 | TruSeq Nano DNA | 97 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-21126 | CCP-1715 | 2023-03-13 | European | F | 1989 | 951 | P01 | B05 | TruSeq Nano DNA | 102 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-21128 | CCP-1699 | 2022-07-05 | Vietnamese | M | 1966 | 951 | P01 | C05 | TruSeq Nano DNA | 96 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-21134 | CCP-1172 | 2022-12-26 | Vietnamese | F | 1949 | 940 | P01 | D05 | TruSeq Nano DNA | 96 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-21179 | CCP-1322 | 2022-07-20 | Vietnamese | F | 1992 | 951 | P01 | E05 | TruSeq Nano DNA | 95 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-21272 | CCP-1117 | 2023-04-03 | Vietnamese | F | 1990 | 951 | P01 | F05 | TruSeq Nano DNA | 104 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-21298 | CCP-1173 | 2023-03-25 | European | M | 1996 | 940 | P01 | G05 | TruSeq Nano DNA | 97 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-21338 | CCP-1382 | 2022-08-03 | European | F | 1983 | 945 | P01 | H05 | TruSeq Nano DNA | 96 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-21374 | CCP-1204 | 2022-06-30 | Black or African American | M | 2000 | 951 | P01 | A06 | TruSeq Nano DNA | 100 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-21382 | CCP-1672 | 2023-03-17 | Vietnamese | F | 1944 | 951 | P01 | B06 | TruSeq Nano DNA | 98 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-21416 | CCP-2062 | 2022-08-09 | European | M | 1983 | 951 | P01 | C06 | TruSeq Nano DNA | 97 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-21440 | CCP-2083 | 2022-11-16 | Mexican | F | 1956 | 951 | P01 | D06 | TruSeq Nano DNA | 98 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-21459 | CCP-1139 | 2022-11-07 | Vietnamese | F | 1989 | 951 | P01 | E06 | TruSeq Nano DNA | 98 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-21527 | CCP-1905 | 2022-08-31 | Mexican | M | 1962 | 951 | P01 | F06 | TruSeq Nano DNA | 99 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-21528 | CCP-1821 | 2022-08-31 | Black or African American | M | 1980 | 951 | P01 | G06 | TruSeq Nano DNA | 102 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-21559 | CCP-1028 | 2022-08-02 | Vietnamese | F | 1963 | 951 | P01 | H06 | TruSeq Nano DNA | 96 | 2023-05-16 | NovaSeq 6000 | F2 |
| CC3-21562 | CCP-1763 | 2023-04-07 | Black or African American | F | 1946 | 951 | P02 | A01 | TruSeq Nano DNA | 101 | 2023-08-22 | NovaSeq 6000 | F2 |
| CC3-21617 | CCP-1776 | 2022-10-08 | Mexican | F | 1947 | 951 | P02 | B01 | TruSeq Nano DNA | 97 | 2023-08-22 | NovaSeq 6000 | F2 |
| CC3-21626 | CCP-1856 | 2023-01-04 | European | M | 1983 | 951 | P02 | C01 | TruSeq Nano DNA | 101 | 2023-08-22 | NovaSeq 6000 | F2 |
| CC3-21638 | CCP-1027 | 2023-01-27 | European | M | 1951 | 950 | P02 | D01 | TruSeq Nano DNA | 103 | 2023-08-22 | NovaSeq 6000 | F2 |
| CC3-21639 | CCP-1339 | 2023-06-30 | Vietnamese | F | 1971 | 950 | P02 | E01 | TruSeq Nano DNA | 98 | 2023-08-22 | NovaSeq 6000 | F2 |
| CC3-21655 | CCP-1807 | 2023-03-08 | Mexican | F | 1982 | 951 | P02 | F01 | TruSeq Nano DNA | 95 | 2023-08-22 | NovaSeq 6000 | F2 |
| CC3-21675 | CCP-2146 | 2023-01-16 | Vietnamese | F | 1992 | 951 | P02 | G01 | TruSeq Nano DNA | 105 | 2023-08-22 | NovaSeq 6000 | F2 |
| CC3-21687 | CCP-1102 | 2023-05-27 | European | F | 1979 | 951 | P02 | H01 | TruSeq Nano DNA | 99 | 2023-08-22 | NovaSeq 6000 | F2 |
| CC3-21696 | CCP-1735 | 2023-01-29 | Black or African American | M | 1979 | 940 | P02 | A02 | TruSeq Nano DNA | 100 | 2023-08-22 | NovaSeq 6000 | F2 |
| CC3-21700 | CCP-1586 | 2023-02-27 | European | F | 1950 | 950 | P02 | B02 | TruSeq Nano DNA | 95 | 2023-08-22 | NovaSeq 6000 | F2 |
| CC3-21724 | CCP-1088 | 2022-12-14 | Vietnamese | F | 1998 | 951 | P02 | C02 | TruSeq Nano DNA | 105 | 2023-08-22 | NovaSeq 6000 | F2 |

… (325 more rows in the original file)

## freeze3\_preview\_windows.vcf.gz

[Open the file](inputs/freeze3_preview_windows.vcf.gz) · GZ file, 646 KB

GZ file (646 KB).

## freeze3\_sample\_metrics.tsv

[Open the file](inputs/freeze3_sample_metrics.tsv) · table, 43 KB

| sample\_id | mean\_coverage | pct\_bases\_20x | freemix | call\_rate | n\_snv | n\_snv\_het | n\_snv\_homalt | n\_ti | n\_tv | titv | n\_indel | n\_singleton | chrX\_ploidy | chrY\_ploidy | inferred\_sex |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CC3-28907 | 37.75 | 97.92 | 0.00097 | 0.9965 | 4147655 | 2734374 | 1413281 | 2792012 | 1355643 | 2.06 | 623208 | 88152 | 1.002 | 0.999 | male |
| CC3-20636 | 38.07 | 98.58 | 0.00403 | 0.9967 | 3539523 | 2047431 | 1492092 | 2385090 | 1154433 | 2.066 | 607944 | 27528 | 1.968 | 0.001 | female |
| CC3-28002 | 31.36 | 96.04 | 0.0022 | 0.9985 | 3626453 | 2198136 | 1428317 | 2413858 | 1212595 | 1.991 | 554458 | 94645 | 2.003 | 0.006 | female |
| CC3-29239 | 33.42 | 96.4 | 0.00152 | 0.9971 | 4272323 | 2838338 | 1433985 | 2876584 | 1395739 | 2.061 | 645675 | 86029 | 1.986 | 0.002 | female |
| CC3-25062 | 37.45 | 97.99 | 0.00142 | 0.9975 | 3566823 | 2043320 | 1523503 | 2406071 | 1160752 | 2.073 | 549552 | 28481 | 1.978 | 0.001 | female |
| CC3-27961 | 35.15 | 97.02 | 0.00122 | 0.9973 | 3680517 | 2251992 | 1428525 | 2450884 | 1229633 | 1.993 | 552796 | 59302 | 1.985 | 0.004 | female |
| CC3-27163 | 34.55 | 97.05 | 0.00238 | 0.998 | 4231246 | 2799762 | 1431484 | 2848710 | 1382536 | 2.06 | 626503 | 73755 | 1.988 | 0.001 | female |
| CC3-28412 | 40.81 | 99.0 | 0.00196 | 0.9992 | 3661824 | 2232555 | 1429269 | 2444723 | 1217101 | 2.009 | 557515 | 67368 | 1.988 | 0.003 | female |
| CC3-27086 | 36.57 | 97.76 | 0.00072 | 0.997 | 3642248 | 2245606 | 1396642 | 2455141 | 1187107 | 2.068 | 557255 | 29143 | 1.981 | 0.005 | female |
| CC3-25362 | 35.41 | 97.07 | 0.00667 | 0.9984 | 3620424 | 2245367 | 1375057 | 2438064 | 1182360 | 2.062 | 557216 | 27407 | 1.996 | 0.003 | female |
| CC3-22193 | 31.87 | 96.26 | 0.00137 | 0.9947 | 3552715 | 2051620 | 1501095 | 2388381 | 1164334 | 2.051 | 607239 | 14034 | 2.006 | 0.002 | female |
| CC3-25600 | 38.55 | 98.17 | 0.00225 | 0.9985 | 3523346 | 2175649 | 1347697 | 2372684 | 1150662 | 2.062 | 542954 | 27832 | 0.989 | 1.013 | male |
| CC3-26938 | 35.59 | 97.54 | 0.00811 | 0.9991 | 3544996 | 2047588 | 1497408 | 2387230 | 1157766 | 2.062 | 546996 | 25473 | 0.977 | 0.988 | male |
| CC3-24879 | 33.73 | 96.6 | 0.00163 | 0.9975 | 3556520 | 2207523 | 1348997 | 2396513 | 1160007 | 2.066 | 549037 | 27514 | 0.983 | 0.987 | male |
| CC3-26093 | 36.0 | 97.86 | 0.00354 | 0.9981 | 3526912 | 2022502 | 1504410 | 2376193 | 1150719 | 2.065 | 546085 | 29312 | 1.986 | 0.007 | female |
| CC3-26204 | 35.19 | 97.08 | 0.00168 | 0.9964 | 3608911 | 2217687 | 1391224 | 2429024 | 1179887 | 2.059 | 555036 | 24381 | 1.974 | 0.006 | female |
| CC3-21272 | 33.26 | 96.79 | 0.00111 | 0.9986 | 3548990 | 2067479 | 1481511 | 2384704 | 1164286 | 2.048 | 602472 | 25874 | 1.986 | 0.003 | female |
| CC3-21687 | 29.41 | 95.28 | 0.00221 | 0.9975 | 3537106 | 2174446 | 1362660 | 2381510 | 1155596 | 2.061 | 607736 | 31022 | 1.977 | 0.004 | female |
| CC3-29476 | 31.18 | 95.82 | 0.00169 | 0.9997 | 3548191 | 2018994 | 1529197 | 2389049 | 1159142 | 2.061 | 550249 | 23949 | 0.995 | 0.987 | male |
| CC3-26803 | 34.52 | 96.94 | 0.0271 | 0.9983 | 3778981 | 2402105 | 1376876 | 2540779 | 1238202 | 2.052 | 553043 | 36984 | 2.007 | 0.01 | female |
| CC3-21696 | 31.56 | 95.99 | 0.00101 | 0.9959 | 4229384 | 2804120 | 1425264 | 2846689 | 1382695 | 2.059 | 710532 | 77850 | 1.006 | 1.0 | male |
| CC3-23225 | 31.5 | 95.93 | 0.00329 | 0.9957 | 3606836 | 2218095 | 1388741 | 2429131 | 1177705 | 2.063 | 625884 | 31217 | 0.995 | 0.981 | male |
| CC3-20632 | 31.85 | 96.39 | 0.00096 | 0.9975 | 3572691 | 2044101 | 1528590 | 2403448 | 1169243 | 2.056 | 612088 | 27868 | 1.988 | 0.002 | female |
| CC3-21374 | 33.68 | 97.06 | 0.00233 | 0.9933 | 4193248 | 2766101 | 1427147 | 2822365 | 1370883 | 2.059 | 698695 | 78332 | 0.994 | 0.969 | male |
| CC3-24864 | 31.79 | 96.38 | 0.00085 | 0.9942 | 3561469 | 2057852 | 1503617 | 2399286 | 1162183 | 2.064 | 551217 | 27177 | 1.0 | 0.986 | male |
| CC3-25326 | 35.84 | 97.66 | 0.00046 | 0.9971 | 3618044 | 2243385 | 1374659 | 2437520 | 1180524 | 2.065 | 557457 | 31504 | 0.989 | 0.995 | male |
| CC3-28533 | 38.39 | 98.73 | 0.0021 | 0.997 | 3587735 | 2250940 | 1336795 | 2382840 | 1204895 | 1.978 | 541358 | 74590 | 1.965 | 0.002 | female |
| CC3-22946 | 34.08 | 96.97 | 0.0027 | 0.9967 | 3621057 | 2245993 | 1375064 | 2436294 | 1184763 | 2.056 | 617391 | 23680 | 1.979 | 0.013 | female |
| CC3-27869 | 36.48 | 97.51 | 0.00252 | 0.9977 | 3635304 | 2208519 | 1426785 | 2413494 | 1221810 | 1.975 | 546140 | 108502 | 1.985 | 0.005 | female |
| CC3-20907 | 31.57 | 95.73 | 0.00072 | 0.9966 | 3532862 | 2042949 | 1489913 | 2379962 | 1152900 | 2.064 | 604796 | 22292 | 1.989 | 0.001 | female |
| CC3-25110 | 41.61 | 99.0 | 0.00214 | 0.9961 | 3622912 | 2240209 | 1382703 | 2440600 | 1182312 | 2.064 | 557653 | 31872 | 1.979 | 0.003 | female |
| CC3-25792 | 36.38 | 97.85 | 0.00072 | 0.9983 | 3620397 | 2237646 | 1382751 | 2440584 | 1179813 | 2.069 | 554858 | 30800 | 1.993 | 0.001 | female |
| CC3-28948 | 37.72 | 98.1 | 0.00346 | 0.9965 | 3613946 | 2212301 | 1401645 | 2435256 | 1178690 | 2.066 | 555592 | 26345 | 1.996 | 0.003 | female |
| CC3-28358 | 35.16 | 97.23 | 0.00106 | 0.9987 | 3645430 | 2236089 | 1409341 | 2421613 | 1223817 | 1.979 | 549755 | 102063 | 2.001 | 0.005 | female |
| CC3-22511 | 31.03 | 95.93 | 0.00072 | 0.9911 | 3532613 | 2178230 | 1354383 | 2379610 | 1153003 | 2.064 | 602500 | 34186 | 0.985 | 0.998 | male |
| CC3-28879 | 27.32 | 94.36 | 0.00168 | 0.9952 | 3569922 | 2194849 | 1375073 | 2402031 | 1167891 | 2.057 | 548534 | 36021 | 2.008 | 0.003 | female |
| CC3-28489 | 31.84 | 96.23 | 0.00165 | 0.9975 | 3630531 | 2196557 | 1433974 | 2422797 | 1207734 | 2.006 | 551143 | 95613 | 0.997 | 0.972 | male |
| CC3-25205 | 32.26 | 96.13 | 0.00054 | 0.9975 | 3554559 | 2044841 | 1509718 | 2396620 | 1157939 | 2.07 | 546285 | 28947 | 0.996 | 0.98 | male |
| CC3-23659 | 33.02 | 96.54 | 0.00073 | 0.9969 | 3617582 | 2235859 | 1381723 | 2434587 | 1182995 | 2.058 | 619065 | 31529 | 0.98 | 0.996 | male |
| CC3-27889 | 39.35 | 98.64 | 0.00191 | 0.9968 | 3622537 | 2201347 | 1421190 | 2403760 | 1218777 | 1.972 | 545207 | 114817 | 1.981 | 0.009 | female |
| CC3-21075 | 32.63 | 96.3 | 0.0038 | 0.9973 | 3606857 | 2226883 | 1379974 | 2426277 | 1180580 | 2.055 | 620225 | 25223 | 1.0 | 1.007 | male |
| CC3-22565 | 33.62 | 96.86 | 0.00157 | 0.9929 | 3624053 | 2213578 | 1410475 | 2436784 | 1187269 | 2.052 | 613565 | 29643 | 1.976 | 0.004 | female |
| CC3-23877 | 44.85 | 99.0 | 0.00219 | 0.9987 | 3614688 | 2239405 | 1375283 | 2433781 | 1180907 | 2.061 | 551715 | 30053 | 1.975 | 0.0 | female |
| CC3-23883 | 24.37 | 85.66 | 0.00335 | 0.9731 | 3553040 | 2155958 | 1397082 | 2392028 | 1161012 | 2.06 | 531611 | 27822 | 1.993 | 0.009 | female |
| CC3-26689 | 39.35 | 98.85 | 0.00051 | 0.9989 | 3546798 | 2194622 | 1352176 | 2390020 | 1156778 | 2.066 | 545518 | 31825 | 0.988 | 1.003 | male |
| CC3-21959 | 34.59 | 96.95 | 0.00299 | 0.9984 | 3540496 | 2171648 | 1368848 | 2388093 | 1152403 | 2.072 | 601925 | 14974 | 0.965 | 0.977 | male |
| CC3-23842 | 34.64 | 97.16 | 0.00108 | 0.9956 | 3562107 | 2046673 | 1515434 | 2397927 | 1164180 | 2.06 | 618167 | 24808 | 1.976 | 0.008 | female |
| CC3-21870 | 30.68 | 95.76 | 0.00104 | 0.9937 | 3529797 | 2162920 | 1366877 | 2375923 | 1153874 | 2.059 | 604923 | 30633 | 1.969 | 0.007 | female |
| CC3-26222 | 37.4 | 98.32 | 0.00216 | 0.9976 | 4244851 | 2817855 | 1426996 | 2860436 | 1384415 | 2.066 | 630371 | 77053 | 0.968 | 1.01 | male |
| CC3-22873 | 36.49 | 97.85 | 0.00053 | 0.996 | 3548183 | 2041960 | 1506223 | 2385965 | 1162218 | 2.053 | 607791 | 22037 | 1.004 | 0.988 | male |
| CC3-28184 | 38.6 | 98.77 | 0.00287 | 0.9988 | 3607384 | 2093299 | 1514085 | 2391118 | 1216266 | 1.966 | 542083 | 83819 | 0.988 | 0.968 | male |
| CC3-23540 | 34.87 | 97.36 | 0.00053 | 0.9967 | 3596541 | 2209245 | 1387296 | 2419638 | 1176903 | 2.056 | 618844 | 25660 | 1.986 | 0.009 | female |
| CC3-23068 | 30.5 | 95.68 | 0.0014 | 0.9968 | 3631378 | 2237180 | 1394198 | 2450702 | 1180676 | 2.076 | 621278 | 30125 | 1.977 | 0.005 | female |
| CC3-20966 | 31.81 | 96.36 | 0.0042 | 0.9966 | 3628463 | 2255320 | 1373143 | 2445099 | 1183364 | 2.066 | 624967 | 26183 | 0.991 | 0.986 | male |
| CC3-27994 | 35.64 | 97.54 | 0.00057 | 0.9975 | 3631637 | 2221044 | 1410593 | 2419119 | 1212518 | 1.995 | 551223 | 105596 | 1.995 | 0.011 | female |
| CC3-22978 | 34.19 | 97.32 | 0.0028 | 0.9943 | 3598582 | 2217809 | 1380773 | 2421154 | 1177428 | 2.056 | 618232 | 30685 | 0.99 | 0.98 | male |
| CC3-29060 | 39.36 | 98.59 | 0.00185 | 0.9921 | 3603312 | 2180663 | 1422649 | 2427896 | 1175416 | 2.066 | 555158 | 54437 | 1.986 | 0.01 | female |
| CC3-23214 | 30.81 | 95.82 | 0.00417 | 0.9978 | 3538920 | 2014913 | 1524007 | 2385737 | 1153183 | 2.069 | 614595 | 29133 | 0.976 | 0.99 | male |
| CC3-25129 | 34.21 | 97.03 | 0.001 | 0.9953 | 3560749 | 2041576 | 1519173 | 2398293 | 1162456 | 2.063 | 547120 | 31677 | 1.985 | 0.004 | female |

… (325 more rows in the original file)

## landing\_page\_copy\_draft2.docx

[Open the file](inputs/landing_page_copy_draft2.docx) · Word document, 36 KB

Stephen Gonzales, Communications. Draft 2, 9 April 2026. Numbers are from Arjun's quick counts over all 384 tubes. For the "What we found" panel, five lines, one per tile.

1.  A typical participant's genome differs from the reference genome at about 3.6 million single-letter positions.

2.  Our Vietnamese participants carry about 9% more small insertions and deletions per genome than our Mexican participants (607,000 against 558,000).

3.  Our Mexican participants are the most genetically diverse group in the collection, with 2,666 variants in the chromosome 20 window, more than any other group.

4.  Freeze 3 genomes carry far fewer one-of-a-kind variants than Freeze 2 genomes (29,000 per person, down from 51,000). Our data have become much cleaner.

5.  44% of the variants in our preview windows have never been seen before, anywhere.

Tiles hold about 30 words each. Happy to swap a line out if there is something better to say, but I need five or fewer, final, before the page is built.
