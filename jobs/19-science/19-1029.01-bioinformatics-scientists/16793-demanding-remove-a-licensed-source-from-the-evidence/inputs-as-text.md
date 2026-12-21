# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## evidence\_db\_2026-11-06.sqlite

[Open the file](inputs/evidence_db_2026-11-06.sqlite) · SQLite database, 484 KB

**Table: study** (89 rows)

| study\_key | source\_db | accession | title | condition | tissue | platform | contrast | n\_case | n\_control | etl\_job | loaded\_on | derived\_from |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ST0001 | Praxaline | PX-20334 | Psoriasis lesional skin profiling | PSO | lesional skin | Agilent 4x44K v2 | lesional - normal | 23 | 32 | 4103 | 2019-02-03 |   |
| ST0002 | Praxaline | PX-23176 | Synovial tissue expression in rheumatoid arthritis | RA | synovial tissue | Affymetrix HuGene 1.0 ST | RA vs normal | 36 | 20 | 4113 | 2019-03-09 |   |
| ST0003 | Praxaline | PX-21479 | Ulcerative colitis colonic mucosa profiling | UC | colonic mucosa | Illumina NovaSeq 6000 | inflamed vs non-IBD | 38 | 14 | 4119 | 2019-04-13 |   |
| ST0004 | ArrayExpress | E-MTAB-15414 | Molecular signature of psoriasis in lesional skin | PSO | lesional skin | Illumina HumanHT-12 v4 | lesional - normal | 40 | 12 | 4132 | 2019-04-19 |   |
| ST0005 | Praxaline | PX-23575 | Rheumatoid arthritis synovial tissue profiling | RA | synovial tissue | Illumina HiSeq 2500 | RA vs normal | 29 | 17 | 4141 | 2019-06-05 |   |
| ST0006 | GEO | GSE911069 | Rheumatoid arthritis synovial tissue profiling | RA | synovial tissue | Affymetrix HuGene 1.0 ST | RA vs normal | 20 | 16 | 4146 | 2019-06-07 |   |
| ST0007 | Praxaline | PX-21778 | Molecular signature of Crohn's disease in ileal mucosa | CD | ileal mucosa | Agilent 4x44K v2 | CD ileum vs non-IBD | 56 | 23 | 4158 | 2019-06-18 |   |
| ST0008 | ArrayExpress | E-MTAB-16624 | Molecular signature of atopic dermatitis in lesional skin | AD | lesional skin | Affymetrix HuGene 1.0 ST | LS vs HC | 48 | 12 | 4166 | 2019-07-01 |   |
| ST0009 | Praxaline | PX-23055 | Molecular signature of rheumatoid arthritis in synovial tissue | RA | synovial tissue | Agilent 4x44K v2 | RA vs OA/normal | 50 | 14 | 4170 | 2019-08-06 |   |
| ST0010 | Praxaline | PX-20846 | Lesional skin expression in atopic dermatitis | AD | lesional skin | Illumina HiSeq 2500 | LS vs HC | 60 | 18 | 4181 | 2019-08-08 |   |
| ST0011 | GEO | GSE904290 | Molecular signature of psoriasis in lesional skin | PSO | lesional skin | Affymetrix HG-U133 Plus 2.0 | lesional - normal | 14 | 19 | 4188 | 2019-09-12 |   |
| ST0012 | Praxaline | PX-22207 | Ileal mucosa expression in Crohn's disease | CD | ileal mucosa | Illumina HiSeq 2500 | CD vs control | 25 | 25 | 4191 | 2019-10-23 |   |
| ST0013 | Praxaline | PX-23248 | Ulcerative colitis colonic mucosa profiling | UC | colonic mucosa | Illumina NovaSeq 6000 | inflamed vs non-IBD | 30 | 22 | 4201 | 2020-03-08 |   |
| ST0014 | GEO | GSE906512 | Molecular signature of ulcerative colitis in colonic mucosa | UC | colonic mucosa | Affymetrix HuGene 1.0 ST | UC vs control | 51 | 15 | 4207 | 2020-03-20 |   |
| ST0015 | GEO | GSE904622 | Lesional skin expression in psoriasis | PSO | lesional skin | Illumina HiSeq 2500 | lesional - normal | 51 | 21 | 4220 | 2020-04-23 |   |

… (74 more rows in the original file)

**Table: etl\_job** (90 rows)

| job\_id | script | source\_uri | run\_on |
|---|---|---|---|
| 4103 | prax\_sync.py | s3://nbcr-ingest/praxaline/2019Q1/PX-20334.parquet | 2019-02-03 |
| 4113 | prax\_sync.py | s3://nbcr-ingest/praxaline/2019Q1/PX-23176.parquet | 2019-03-09 |
| 4119 | prax\_sync.py | s3://nbcr-ingest/praxaline/2019Q2/PX-21479.parquet | 2019-04-13 |
| 4132 | nbcr\_rna\_pipeline v4.0 | ftp://ftp.ebi.ac.uk/biostudies/E-MTAB-15414/ | 2019-04-19 |
| 4141 | prax\_sync.py | s3://nbcr-ingest/praxaline/2019Q2/PX-23575.parquet | 2019-06-05 |
| 4146 | nbcr\_rna\_pipeline v3.4 | ftp://ftp.ncbi.nlm.nih.gov/geo/series/GSE911069/ | 2019-06-07 |
| 4158 | prax\_sync.py | s3://nbcr-ingest/praxaline/2019Q2/PX-21778.parquet | 2019-06-18 |
| 4166 | nbcr\_rna\_pipeline v4.0 | ftp://ftp.ebi.ac.uk/biostudies/E-MTAB-16624/ | 2019-07-01 |
| 4170 | prax\_sync.py | s3://nbcr-ingest/praxaline/2019Q3/PX-23055.parquet | 2019-08-06 |
| 4181 | prax\_sync.py | s3://nbcr-ingest/praxaline/2019Q3/PX-20846.parquet | 2019-08-08 |
| 4188 | nbcr\_rna\_pipeline v3.2 | ftp://ftp.ncbi.nlm.nih.gov/geo/series/GSE904290/ | 2019-09-12 |
| 4191 | prax\_sync.py | s3://nbcr-ingest/praxaline/2019Q4/PX-22207.parquet | 2019-10-23 |
| 4201 | prax\_sync.py | s3://nbcr-ingest/praxaline/2020Q1/PX-23248.parquet | 2020-03-08 |
| 4207 | nbcr\_rna\_pipeline v3.4 | ftp://ftp.ncbi.nlm.nih.gov/geo/series/GSE906512/ | 2020-03-20 |
| 4220 | nbcr\_rna\_pipeline v3.4 | ftp://ftp.ncbi.nlm.nih.gov/geo/series/GSE904622/ | 2020-04-23 |

… (75 more rows in the original file)

**Table: sample** (5,442 rows)

| study\_key | source\_sample\_id | biosample | subject\_id | arm |
|---|---|---|---|---|
| ST0001 | PXS-20334-001 |   |   | case |
| ST0001 | PXS-20334-002 |   |   | case |
| ST0001 | PXS-20334-003 |   |   | case |
| ST0001 | PXS-20334-004 |   |   | case |
| ST0001 | PXS-20334-005 |   |   | case |
| ST0001 | PXS-20334-006 |   |   | case |
| ST0001 | PXS-20334-007 |   |   | case |
| ST0001 | PXS-20334-008 |   |   | case |
| ST0001 | PXS-20334-009 |   |   | case |
| ST0001 | PXS-20334-010 |   |   | case |
| ST0001 | PXS-20334-011 |   |   | case |
| ST0001 | PXS-20334-012 |   |   | case |
| ST0001 | PXS-20334-013 |   |   | case |
| ST0001 | PXS-20334-014 |   |   | case |
| ST0001 | PXS-20334-015 |   |   | case |

… (5,427 more rows in the original file)

**Table: evidence** (1,867 rows)

| evidence\_id | study\_key | gene\_id | symbol\_loaded | log2fc | se | pvalue | fdr | direction | etl\_job |
|---|---|---|---|---|---|---|---|---|---|
| EV700001 | ST0081 | 4014 | LORICRIN | -1.493 | 0.241 | 0 | 0 | DOWN | 4757 |
| EV700002 | ST0067 | 4283 | CXCL9 | 1.644 | 0.18 | 0 | 0 | UP | 4631 |
| EV700003 | ST0038 | 6278 | S100A7 | 2.658 | 0.256 | 0 | 0 | UP | 4405 |
| EV700004 | ST0014 | 10630 | PDPN | 1.82 | 0.194 | 0 | 0 | UP | 4207 |
| EV700005 | ST0013 | 7130 | TNFAIP6 | 1.202 | 0.253 | 0 | 0 | UP | 4201 |
| EV700006 | ST0073 | 29851 | ICOS | 2.157 | 0.092 | 0 | 0 | UP | 4686 |
| EV700007 | ST0019 | 6317 | SERPINB3 | 1.851 | 0.196 | 0 | 0 | UP | 4254 |
| EV700008 | ST0027 | 3576 | CXCL8 | 2.842 | 0.159 | 0 | 0 | UP | 4317 |
| EV700009 | ST0016 | 6367 | CCL22 | 0.802 | 0.203 | 0.0001 | 0.0004 | UP | 4229 |
| EV700010 | ST0006 | 7130 | TNFAIP6 | 2.036 | 0.249 | 0 | 0 | UP | 4146 |
| EV700011 | ST0014 | 6279 | S100A8 | 0.796 | 0.176 | 0 | 0 | UP | 4207 |
| EV700012 | ST0069 | 4843 | NOS2 | 1.485 | 0.237 | 0 | 0 | UP | 4647 |
| EV700013 | ST0048 | 3627 | CXCL10 | -1.431 | 0.161 | 0 | 0 | DOWN | 4484 |
| EV700014 | ST0080 | 1116 | CHI3L1 | 1.956 | 0.262 | 0 | 0 | UP | 4748 |
| EV700015 | ST0073 | 4283 | CXCL9 | 1.51 | 0.089 | 0 | 0 | UP | 4686 |

… (1,852 more rows in the original file)

**Table: biomarker\_call** (252 rows)

| call\_id | gene\_id | symbol | condition | tissue | direction | status | n\_support | last\_review |
|---|---|---|---|---|---|---|---|---|
| BC-1001 | 9370 | ADIPOQ | PSO | lesional skin | DOWN | Supported | 11 | 2022-07-16 |
| BC-1002 | 596 | BCL2 | PSO | lesional skin | DOWN | Supported | 6 | 2020-06-24 |
| BC-1003 | 685 | BTC | PSO | lesional skin | DOWN | Supported | 9 | 2022-09-27 |
| BC-1004 | 6364 | CCL20 | PSO | lesional skin | UP | Supported | 6 | 2020-02-06 |
| BC-1005 | 10850 | CCL27 | PSO | lesional skin | DOWN | Supported | 7 | 2023-05-25 |
| BC-1006 | 916 | CD3E | PSO | lesional skin | UP | Supported | 7 | 2026-02-25 |
| BC-1007 | 1493 | CTLA4 | PSO | lesional skin | UP | Supported | 6 | 2024-08-22 |
| BC-1008 | 2919 | CXCL1 | PSO | lesional skin | UP | Supported | 8 | 2022-07-07 |
| BC-1009 | 3627 | CXCL10 | PSO | lesional skin | UP | Supported | 10 | 2023-04-03 |
| BC-1010 | 6373 | CXCL11 | PSO | lesional skin | UP | Supported | 6 | 2025-05-13 |
| BC-1011 | 3576 | CXCL8 | PSO | lesional skin | UP | Supported | 10 | 2025-05-13 |
| BC-1012 | 4283 | CXCL9 | PSO | lesional skin | UP | Supported | 10 | 2023-03-25 |
| BC-1013 | 1673 | DEFB4A | PSO | lesional skin | UP | Supported | 7 | 2025-01-09 |
| BC-1014 | 2312 | FLG | PSO | lesional skin | DOWN | Supported | 6 | 2025-02-25 |
| BC-1015 | 3002 | GZMB | PSO | lesional skin | UP | Supported | 8 | 2021-02-08 |

… (237 more rows in the original file)

**Table: project** (7 rows)

| project\_id | client | status | indications | due |
|---|---|---|---|---|
| P-2207 | Aldermoor Therapeutics | Live | PSO;AD | 2027-02-12 |
| P-2214 | Corvina Bio | Live | UC;CD | 2027-01-22 |
| P-2231 | Linden &amp; Marsh Pharma | Live | SLE | 2027-03-05 |
| P-2240 | Osterley Biologics | Live | RA | 2027-01-29 |
| P-2243 | Tamsin Immunology | Live | UC;AD | 2027-04-16 |
| P-2118 | Corvina Bio | Closed | UC;CD;RA | 2025-11-07 |
| P-2095 | Haverbrook Pharma | Closed | PSO;SLE | 2025-05-30 |

**Table: call\_use** (311 rows)

| call\_id | project\_id | role |
|---|---|---|
| BC-1001 | P-2095 | secondary |
| BC-1002 | P-2207 | secondary |
| BC-1002 | P-2095 | secondary |
| BC-1004 | P-2207 | secondary |
| BC-1005 | P-2207 | secondary |
| BC-1006 | P-2095 | primary |
| BC-1007 | P-2207 | secondary |
| BC-1008 | P-2207 | primary |
| BC-1008 | P-2095 | secondary |
| BC-1009 | P-2207 | secondary |
| BC-1009 | P-2095 | secondary |
| BC-1010 | P-2095 | secondary |
| BC-1011 | P-2207 | secondary |
| BC-1011 | P-2095 | secondary |
| BC-1012 | P-2207 | secondary |

… (296 more rows in the original file)

## evidence\_rules\_TI-SOP-031.docx

[Open the file](inputs/evidence_rules_TI-SOP-031.docx) · Word document, 37 KB

#### Biomarker evidence rules

TI-SOP-031, version 5. Translational Informatics, Northbend Clinical Research. Owner: Silvia Franklin. Effective 2 March 2026.

##### What a call is

A biomarker call says that one gene is up or down in one condition, in the tissue we track for that condition, compared with people who do not have the condition. Project teams cite calls by call ID in proposals and protocols.

##### When a call is Supported

- At least two independent primary studies show the gene significant in the direction of the call.

- Significant means FDR of 0.05 or less and an absolute log2 fold change of 0.58 or more, case over control.

- Two studies are independent when no subject appears in both, as a case or as a control.

- Pooled and summary analyses are kept for reference. They are not primary studies.

##### Other statuses

- Conflicted: at least one primary study shows the gene significant in the direction opposite to the call, whatever the support.

- Retired: not Conflicted, and fewer than two independent primary studies support it. Retired calls stay in the table and cannot be cited in new work.

- Pending: a Retired call that a scheduled reprocessing run is expected to restore. It cannot be cited until the run has loaded and the call has been rechecked.

##### Corrections to loaded evidence

Evidence rows are never overwritten. A correction is recorded with the study key, what was wrong, what was done and why. If a row cannot be tied to one gene with certainty, leave it out of the count.

##### Ranking work when time is short

Score each call by its most important use in a live project: 5 if it is a primary marker in any live project, 2 if it is only secondary, 0 if no live project uses it. The best plan is the one that restores the highest total score in the time available.

##### Columns in the evidence database

| Column                          | Meaning                                                                                |
|---------------------------------|----------------------------------------------------------------------------------------|
| study.contrast                  | Free text as entered at load.                                                          |
| study.etl_job, evidence.etl_job | The load that wrote the row. See etl_job for script and source.                        |
| study.derived_from              | Study keys pooled in a summary analysis, separated by semicolons.                      |
| evidence.gene_id                | NCBI Gene ID. Blank where the source file gave symbols only.                           |
| evidence.log2fc, se             | Log2 fold change, case over control, and its standard error.                           |
| biomarker_call.n_support        | Count of significant evidence rows at last review. Not a count of independent studies. |
| sample.source_sample_id         | Identifier used by the source.                                                         |
| sample.subject_id               | Filled for Northbend studies only.                                                     |

## gene\_symbols\_hgnc.tsv

[Open the file](inputs/gene_symbols_hgnc.tsv) · table, 2 KB

| approved\_symbol | ncbi\_gene\_id | previous\_symbols | alias\_symbols |
|---|---|---|---|
| ABCB1 | 5243 | PGY1, MDR1 | P-gp, CD243 |
| ADIPOQ | 9370 | ACDC | Acrp30 |
| AQP8 | 343 |   |   |
| BCL2 | 596 |   |   |
| BTC | 685 |   |   |
| CCL17 | 6361 | SCYA17 | TARC |
| CCL18 | 6362 | SCYA18 | PARC |
| CCL2 | 6347 | SCYA2 | MCP1 |
| CCL20 | 6364 | SCYA20 | LARC |
| CCL22 | 6367 | SCYA22 | MDC |
| CCL26 | 10344 | SCYA26 | eotaxin-3 |
| CCL27 | 10850 | SCYA27 | CTACK |
| CD19 | 930 |   |   |
| CD38 | 952 |   |   |
| CD3E | 916 |   |   |
| CD4 | 920 |   |   |
| CD8A | 925 |   |   |
| CHI3L1 | 1116 |   | YKL40, GP39 |
| CLDN8 | 9073 |   |   |
| COL1A1 | 1277 |   |   |
| COL3A1 | 1281 |   |   |
| CTLA4 | 1493 |   |   |
| CXCL1 | 2919 | GRO1 | MGSA |
| CXCL10 | 3627 | INP10 | IP-10 |
| CXCL11 | 6373 | SCYB11 | I-TAC |
| CXCL13 | 10563 | SCYB13 | BLC |
| CXCL5 | 6374 | SCYB5 | ENA-78 |
| CXCL8 | 3576 | IL8 | SCYB8 |
| CXCL9 | 4283 | MIG | Mig |
| DEFB4A | 1673 | DEFB2, DEFB4 | HBD-2 |
| DUOX2 | 50506 |   |   |
| DUOXA2 | 405753 |   |   |
| FKBP5 | 2289 |   |   |
| FLG | 2312 |   |   |
| FOXP3 | 50943 |   |   |
| GZMB | 3002 |   |   |
| HMGCS2 | 3158 |   |   |
| ICOS | 29851 |   |   |
| IFI44L | 10964 | C1orf29 | GS3686 |
| IFIT1 | 3434 |   |   |
| IFIT3 | 3437 |   |   |
| IFNG | 3458 |   |   |
| IL11 | 3589 |   |   |
| IL13 | 3596 |   |   |
| IL17A | 3605 |   |   |
| IL1B | 3553 |   |   |
| IL1RN | 3557 |   |   |
| IL22 | 50616 |   |   |
| IL23A | 51561 |   | SGRF, p19 |
| IL36A | 27179 | IL1F6 |   |
| IL36G | 56300 | IL1F9 |   |
| IL36RN | 26525 | IL1F5 |   |
| IL4R | 3566 |   |   |
| IL6 | 3569 |   |   |
| ISG15 | 9636 | G1P2 | IFI15 |
| KRT16 | 3868 |   |   |
| KRT17 | 3872 |   |   |
| KRT6A | 3853 |   |   |
| LCN2 | 3934 |   |   |

… (41 more rows in the original file)

## praxaline\_licence\_termination\_terms.pdf

[Open the file](inputs/praxaline_licence_termination_terms.pdf) · PDF, 4 KB

```
--- page 1 of 2 ---
PDI-MSA-2019-0447 / Schedule C and Termination Terms (Second Amendment)
Page 1
PRAXALINE DATA, INC.
Enterprise Content Licence: Schedule C and Termination Terms
Agreement PDI-MSA-2019-0447, Second Amendment, effective January 1, 2024
Licensee: Northbend Clinical Research, Inc., Cincinnati, Ohio ("Licensee"). Term ends December 31, 2026.
Notice of non-renewal received from Licensee on September 30, 2026.
1. Definitions
1.1 "Licensed Content" means all records delivered through the Praxaline feed, API or bulk files, including
normalised expression values, differential statistics, curated sample annotation and Praxaline identifiers,
whether the underlying experiment was performed by Praxaline or first published by a third party.
1.2 "Derived Data" means any dataset, score, statistic or summary computed in whole or in part from
Licensed Content.
1.3 "Customer Data" means data generated by or for Licensee and uploaded to the Praxaline platform for
hosting or processing. Customer Data includes the differential statistics the platform returns for that data.
1.4 "Public Source Data" means data Licensee obtains directly from a public repository without use of
Licensed Content.
2. Use during the Term
2.1 Licensee may use Licensed Content for internal research and to prepare client proposals and reports until
the end of the Term.
2.2 Licensee may not redistribute Licensed Content in bulk or use it to build a competing database.
7. Effect of expiry or termination
7.1 By the last day of the Term Licensee shall delete all Licensed Content and all Derived Data from its
production, development and archive systems, except as stated in 7.2 to 7.4.
7.2 Reports delivered to Licensee's clients before the end of the Term may be kept and need not be recalled
or amended.
7.3 Customer Data remains the property of Licensee. Praxaline claims no right in it and Licensee may keep
it.
7.4 Licensee may keep a list of deleted record identifiers as proof of deletion. The list shall not contain
values, statistics or annotation taken from Licensed Content.
7.5 Nothing in this Agreement limits Licensee's use of Public Source Data, including results Licensee
computes itself from experiments that Praxaline has also curated.
7.6 An officer of Licensee shall certify deletion in writing within thirty (30) days after the end of the Term.
Praxaline may audit the certification once, on fifteen (15) business days' notice.
7.7 Licensee shall pay liquidated damages of $2,500 for each study record found to be retained in breach of
7.1, up to $400,000.

--- page 2 of 2 ---
PDI-MSA-2019-0447 / Schedule C and Termination Terms (Second Amendment)
Page 2
9. Notices
Notices to Praxaline: Contracts, 1180 Wharfside Avenue, Suite 600, Baltimore, MD. Notices to Licensee:
Office of General Counsel, Attn. Lawrence Garrett.
```

## praxaline\_study\_crosswalk.csv

[Open the file](inputs/praxaline_study_crosswalk.csv) · CSV table, 2 KB

| praxaline\_id | origin\_type | origin\_accession | n\_samples | curated\_on |
|---|---|---|---|---|
| PX-20315 | Public re-curation | GSE904290 | 33 | 2026-09-08 |
| PX-20334 | Public re-curation | GSE904404 | 55 | 2019-01-03 |
| PX-20460 | Praxaline-generated |   | 32 | 2021-07-12 |
| PX-20486 | Praxaline-generated |   | 63 | 2023-12-24 |
| PX-20574 | Public re-curation | GSE904823 | 49 | 2022-06-13 |
| PX-20666 | Public re-curation | GSE904976 | 52 | 2023-03-27 |
| PX-20674 | Public re-curation | GSE905086 | 46 | 2022-02-10 |
| PX-20732 | Public re-curation | GSE905495 | 66 | 2020-03-26 |
| PX-20846 | Public re-curation | GSE905719 | 78 | 2019-07-08 |
| PX-20961 | Praxaline-generated |   | 39 | 2023-05-05 |
| PX-21010 | Praxaline-generated |   | 78 | 2022-08-03 |
| PX-21147 | Public re-curation | GSE905907 | 58 | 2025-09-16 |
| PX-21226 | Public re-curation | GSE906216 | 62 | 2024-06-03 |
| PX-21282 | Public re-curation | GSE906416 | 39 | 2024-12-04 |
| PX-21315 | Public re-curation | GSE906481 | 52 | 2020-05-12 |
| PX-21321 | Praxaline-generated |   | 42 | 2022-02-22 |
| PX-21395 | Praxaline-generated |   | 66 | 2022-02-09 |
| PX-21479 | Public re-curation | GSE906623 | 52 | 2019-03-13 |
| PX-21616 | Public re-curation | GSE906832 | 57 | 2025-07-20 |
| PX-21647 | Public re-curation | GSE906854 | 47 | 2021-02-22 |
| PX-21724 | Public re-curation | GSE907281 | 67 | 2023-12-22 |
| PX-21778 | Public re-curation | GSE907547 | 79 | 2019-05-18 |
| PX-21862 | Praxaline-generated |   | 73 | 2025-05-11 |
| PX-21909 | Praxaline-generated |   | 34 | 2026-07-17 |
| PX-22030 | Public re-curation | GSE907679 | 48 | 2021-12-17 |
| PX-22162 | Public re-curation | GSE907988 | 88 | 2025-03-20 |
| PX-22207 | Public re-curation | GSE908272 | 50 | 2019-09-23 |
| PX-22284 | Public re-curation | GSE908540 | 83 | 2021-06-20 |
| PX-22392 | Public re-curation | GSE908656 | 53 | 2024-02-24 |
| PX-22452 | Praxaline-generated |   | 77 | 2023-09-05 |
| PX-22519 | Praxaline-generated |   | 66 | 2020-09-26 |
| PX-22629 | Public re-curation | GSE908957 | 74 | 2022-04-28 |
| PX-22674 | Public re-curation | GSE909057 | 61 | 2024-03-26 |
| PX-22800 | Public re-curation | GSE909260 | 59 | 2020-09-12 |
| PX-22902 | Public re-curation | GSE909383 | 46 | 2021-07-27 |
| PX-22951 | Praxaline-generated |   | 53 | 2022-08-04 |
| PX-23055 | Praxaline-generated |   | 64 | 2019-07-06 |
| PX-23096 | Public re-curation | GSE909438 | 46 | 2024-12-28 |
| PX-23176 | Public re-curation | GSE909663 | 56 | 2019-02-09 |
| PX-23205 | Public re-curation | GSE909918 | 39 | 2020-09-13 |
| PX-23248 | Customer upload | NB-418 | 52 | 2020-02-08 |
| PX-23266 | Customer upload | NB-144 | 44 | 2022-05-27 |
| PX-23352 | Public re-curation | phs003714.v1.p1 | 236 | 2025-03-20 |
| PX-23463 | Public re-curation | phs003938.v1.p1 | 310 | 2023-12-07 |
| PX-23471 | Public re-curation | GSE911362 | 61 | 2024-03-18 |
| PX-23575 | Public re-curation | E-GEOD-909438 | 46 | 2019-05-05 |

## public\_sample\_index.csv

[Open the file](inputs/public_sample_index.csv) · CSV table, 142 KB

| accession | sample\_or\_run | biosample | arm |
|---|---|---|---|
| E-GEOD-906416 | GSM9415407 1 |   | case |
| E-GEOD-906416 | GSM9415408 1 |   | case |
| E-GEOD-906416 | GSM9415409 1 |   | case |
| E-GEOD-906416 | GSM9415410 1 |   | case |
| E-GEOD-906416 | GSM9415411 1 |   | case |
| E-GEOD-906416 | GSM9415412 1 |   | case |
| E-GEOD-906416 | GSM9415413 1 |   | case |
| E-GEOD-906416 | GSM9415414 1 |   | case |
| E-GEOD-906416 | GSM9415415 1 |   | case |
| E-GEOD-906416 | GSM9415416 1 |   | case |
| E-GEOD-906416 | GSM9415417 1 |   | case |
| E-GEOD-906416 | GSM9415418 1 |   | case |
| E-GEOD-906416 | GSM9415419 1 |   | case |
| E-GEOD-906416 | GSM9415420 1 |   | case |
| E-GEOD-906416 | GSM9415421 1 |   | case |
| E-GEOD-906416 | GSM9415422 1 |   | case |
| E-GEOD-906416 | GSM9415423 1 |   | control |
| E-GEOD-906416 | GSM9415424 1 |   | control |
| E-GEOD-906416 | GSM9415425 1 |   | control |
| E-GEOD-906416 | GSM9415426 1 |   | control |
| E-GEOD-906416 | GSM9415427 1 |   | control |
| E-GEOD-906416 | GSM9415428 1 |   | control |
| E-GEOD-906416 | GSM9415429 1 |   | control |
| E-GEOD-906416 | GSM9415430 1 |   | control |
| E-GEOD-906416 | GSM9415431 1 |   | control |
| E-GEOD-906416 | GSM9415432 1 |   | control |
| E-GEOD-906416 | GSM9415433 1 |   | control |
| E-GEOD-906416 | GSM9415434 1 |   | control |
| E-GEOD-906416 | GSM9415435 1 |   | control |
| E-GEOD-906416 | GSM9415436 1 |   | control |
| E-GEOD-906416 | GSM9415437 1 |   | control |
| E-GEOD-906416 | GSM9415438 1 |   | control |
| E-GEOD-906416 | GSM9415439 1 |   | control |
| E-GEOD-906416 | GSM9415440 1 |   | control |
| E-GEOD-906416 | GSM9415441 1 |   | control |
| E-GEOD-906416 | GSM9415442 1 |   | control |
| E-GEOD-906416 | GSM9415443 1 |   | control |
| E-GEOD-906416 | GSM9415444 1 |   | control |
| E-GEOD-906416 | GSM9415445 1 |   | control |
| E-GEOD-909438 | GSM9425075 1 |   | case |
| E-GEOD-909438 | GSM9425076 1 |   | case |
| E-GEOD-909438 | GSM9425077 1 |   | case |
| E-GEOD-909438 | GSM9425078 1 |   | case |
| E-GEOD-909438 | GSM9425079 1 |   | case |
| E-GEOD-909438 | GSM9425080 1 |   | case |
| E-GEOD-909438 | GSM9425081 1 |   | case |
| E-GEOD-909438 | GSM9425082 1 |   | case |
| E-GEOD-909438 | GSM9425083 1 |   | case |
| E-GEOD-909438 | GSM9425084 1 |   | case |
| E-GEOD-909438 | GSM9425085 1 |   | case |
| E-GEOD-909438 | GSM9425086 1 |   | case |
| E-GEOD-909438 | GSM9425087 1 |   | case |
| E-GEOD-909438 | GSM9425088 1 |   | case |
| E-GEOD-909438 | GSM9425089 1 |   | case |
| E-GEOD-909438 | GSM9425090 1 |   | case |
| E-GEOD-909438 | GSM9425091 1 |   | case |
| E-GEOD-909438 | GSM9425092 1 |   | case |
| E-GEOD-909438 | GSM9425093 1 |   | case |
| E-GEOD-909438 | GSM9425094 1 |   | case |

… (3,588 more rows in the original file)

## reprocessing\_queue.xlsx

[Open the file](inputs/reprocessing_queue.xlsx) · Excel workbook, 6 KB

**Sheet: Queue**

| Reprocessing queue - public studies we could rerun ourselves |   |   |   |   |   |
|---|---|---|---|---|---|
| E. Thomas, 10 Nov 2026. Hours are hands-on plus QC, one analyst, start to evidence rows loaded. |   |   |   |   |   |
| Accession | Condition | Raw files | Samples | Est. hours | Note |
| GSE908328 | Crohn's disease | CEL | 73 | 9 | Chip definition files already on the server |
| GSE907679 | Crohn's disease | IDAT | 48 | 20 |   |
| GSE906394 | atopic dermatitis | FASTQ | 38 | 9 |   |
| GSE906854 | ulcerative colitis | CEL | 47 | 24 | Chip definition files already on the server |
| GSE905353 | psoriasis | CEL | 52 | 18 |   |
| phs003938.v1.p1 | systemic lupus erythematosus | FASTQ (dbGaP) | 310 | 18 |   |
| GSE907155 | ulcerative colitis | FASTQ | 75 | 21 |   |
| GSE909182 | systemic lupus erythematosus | FASTQ | 76 | 17 | Large download, run overnight |
| GSE905907 | atopic dermatitis | CEL | 58 | 27 |   |
| GSE909663 | rheumatoid arthritis | CEL | 56 | 18 | Chip definition files already on the server |
| GSE908957 | systemic lupus erythematosus | FASTQ | 74 | 27 | Large download, run overnight |
| GSE907988 | Crohn's disease | FASTQ | 88 | 18 | Large download, run overnight |
| GSE905086 | psoriasis | FASTQ | 46 | 15 |   |
| GSE911362 | psoriasis | CEL | 61 | 8 |   |
| E-GEOD-909438 | rheumatoid arthritis | FASTQ | 46 | 24 |   |
| GSE904976 | psoriasis | FASTQ | 52 | 13 |   |
| GSE908272 | Crohn's disease | IDAT | 50 | 17 |   |
| GSE906623 | ulcerative colitis | FASTQ | 52 | 21 |   |
| GSE904823 | psoriasis | FASTQ | 49 | 11 |   |
| GSE906832 | ulcerative colitis | CEL | 57 | 14 |   |
| GSE909057 | systemic lupus erythematosus | CEL | 61 | 20 |   |
| GSE906216 | atopic dermatitis | CEL | 62 | 9 | Chip definition files already on the server |
| GSE909438 | rheumatoid arthritis | FASTQ | 46 | 24 |   |
| phs003714.v1.p1 | Crohn's disease | FASTQ (dbGaP) | 236 | 18 |   |
| GSE910217 | rheumatoid arthritis | FASTQ | 74 | 9 |   |
| GSE909918 | rheumatoid arthritis | IDAT | 39 | 21 |   |
