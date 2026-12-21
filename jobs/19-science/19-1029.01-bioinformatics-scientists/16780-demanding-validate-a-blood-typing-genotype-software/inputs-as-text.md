# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RedType\_4.1.0\_release\_notes.pdf

[Open the file](inputs/RedType_4.1.0_release_notes.pdf) · PDF, 10 KB

```
--- page 1 of 4 ---
RT-RN-4.1.0   RedType 4.1.0 release notes   For laboratory use by licensed customers
1
RedType 4.1.0
Release notes and configuration reference
Corvane Informatics, Inc., Emeryville, CA. Document RT-RN-4.1.0, 3 December 2025
Customer contact: Leticia Riley, Applications Support, support@corvaneinformatics.com
1. Summary
RedType 4.1.0 is the first general release of the 4.x engine. It replaces the 3.8 line for prediction of red cell
antigens from targeted sequencing. The engine has been rewritten, RHD structural typing is new, and the output
file carries allele names for every gene. Run time is about 45% shorter than 3.8.2 on the same hardware.
Area
3.8.2
4.1.0
RHD
Presence or absence, weak D
variants
Adds 37-bp duplication, RHD-RHCE
hybrids and copy number
Call rate, 14 antigens (internal set, n =
1,512)
97.6%
99.9%
Allele database
2021.1 to 2023.2
2023.1 to 2025.1
Output
Schema 3
Schema 4
Support ends
30 June 2026
Not before June 2029
2. New in the 4.x engine
2.1 Small variants
Genotypes are assigned by a reference-confidence model. Positions with little evidence for a variant are
reported with the reference genotype, which raises the call rate on libraries of uneven depth. Local reassembly
detects insertions up to 120 bp, including the 37-bp duplication in RHD exon 4 (RHD*08N.01) and the 109-bp
insertion in RHCE intron 2 used for C.
2.2 RHD structure
RHD presence, copy number and hybrid alleles are called from the depth of 20 RHD and RHCE segments by a
neural network, model rhd-cnn-2025b. The model was retrained for this release on 1,204 samples. Of these,
1,108 came from public and partner cohorts and 96 were serotyped repository samples from a customer blood
center (series FR23). In ten-fold cross-validation the model identified 98.6% of hybrid alleles. Read-depth limits
do not apply to RHD sites, because absence of reads is informative there.
2.3 Allele pairs
The genotype string gives two named alleles per gene. Variants in amplicons more than one read apart are not
phased. If more than one pair of database alleles explains the observed variants equally well, the engine reports
the pair that contains the most recently curated allele and lists the remaining pairs in alt_pairs. The order
does not depend on allele frequency.
2.4 GYPB
S and s are read from c.143. The splice variant c.270+5G>T is tested in the same amplicon pool. Whole-gene
deletion of GYPB is not modelled in this release; U is reported from the presence of either GYPB allele.

--- page 2 of 4 ---
RT-RN-4.1.0   RedType 4.1.0 release notes   For laboratory use by licensed customers
2
2.5 Speed and resources
Memory per sample has fallen from 6.1 to 3.4 GB. Jobs scale to 32 threads. Results do not change with thread
count.
3. Allele database 2025.1
The 2025.1 database has 1,887 alleles in eight genes, 41 more than 2023.2. Allele names follow the published
ISBT tables at the date of curation. Databases can be changed without changing the engine; every combination
of engine 4.1 with databases 2023.1 to 2025.1 is supported.
Gene
Added
Examples
RHD
17
RHD*01EL.01 (c.1227G>A), RHD*01EL.08, five weak D alleles
RHCE
9
Rare RHCE*ce variants
ACKR1 (FY)
3
FY*01N.01 (c.-67T>C, c.125G), two weak FY*02 alleles
GYPB
4
GYPB*03N.04 (c.143T, c.270+5G>T)
SLC14A1 (JK)
5
Null alleles
KEL
3
Null alleles
ABO, GYPA
0
No change. These genes are not reported by panel FBS-RBC-16
4. Output schema 4
Column
Content
filter
PASS when the library meets run-level quality limits (total reads, on-target rate)
*_gt
Named allele pair for each gene
K, k, Jka ...
Predicted phenotype: POS, NEG or NC
alt_pairs
Other allele pairs that fit, or a period
notes
Comments from the interpretation rules, or a period
5. Installation and upgrade
4.1.0 installs beside 3.8 and reads the same aligned BAM files. Existing redtype.yaml files load without
editing. Parameters not set in the file take the default in section 6. The values in use are written to the log at the
start of each run.
To go back to 3.8.2, point the scheduler at the earlier binary. Schema 3 and schema 4 files have different
column order and different result codes, so interfaces need separate maps.

--- page 3 of 4 ---
RT-RN-4.1.0   RedType 4.1.0 release notes   For laboratory use by licensed customers
3
6. Configuration reference
Parameter
Name in 3.x
Default
Description
call.min_site_depth
min_depth
0
Sites with fewer reads are reported NC
call.min_alt_reads
min_alt_reads
4
Fewest reads that support a variant
call.het_min_fraction
het_min_fraction
0.20
Lowest variant fraction for a heterozygote
call.hom_min_fraction
hom_min_fraction
0.80
Lowest variant fraction for a homozygote
call.min_mapq
min_mapq
20
Mapping quality limit
call.min_baseq
min_baseq
20
Base quality limit
cnv.model
none
rhd-cnn-2025b
RHD structure model
cnv.min_segments
none
2
Adjacent segments needed for a hybrid
call
pair.max_alternatives
none
5
Most pairs listed in alt_pairs
report.context
none
patient
patient or donor. Chooses the rule set that
turns a genotype into a reported phenotype
report.schema
none
4
3 or 4
runtime.threads
threads
8
Threads
runtime.seed
none
1180
Seed for the RHD model
7. Issues fixed since 4.0 beta
ID
Description
RT-2207
Log file was not closed if the scheduler stopped the job
RT-2231
JK*02N.01 reported twice in genotype string
RT-2256
Crash when the input list had a blank last line
RT-2290
Hybrid allele names shortened in schema 3 export
RT-2304
Wrong plate order when wells were zero-padded
8. Known issues
ID
Description
Workaround
RT-2318
Progress bar shows 101% on some terminals
None needed
RT-2322
Schema 3 export leaves out alt_pairs
Use schema 4
RT-2335
Memory use rises above 32 threads
Set runtime.threads to 32 or fewer
RT-2341
Some RHCE*ce variants that affect e are named but not given a
weak or partial flag
Review RHCE_gt

--- page 4 of 4 ---
RT-RN-4.1.0   RedType 4.1.0 release notes   For laboratory use by licensed customers
4
9. Reporting a defect
Send the software and database versions, the run date, the parameter block from the log, sample-level input
and output for at least one affected case, the result expected and the evidence for it. Corvane classes a defect
as Critical if a wrong phenotype can be released without a warning, Major if a function fails but the failure is
visible, and Minor otherwise. Critical defects are acknowledged within two business days and corrected or given
a workaround within 30 calendar days.
```

## SOP-IRL-042\_rev6\_donor\_genotype\_results.pdf

[Open the file](inputs/SOP-IRL-042_rev6_donor_genotype_results.pdf) · PDF, 41 KB

```
--- page 1 of 2 ---
Farallon Blood Services  |  IRL
SOP-IRL-042  Rev 6  Effective 3 Nov 2025
Use of Donor Genotype Results
Owner: Monique Lynch, IRL Manager.   Approved: Jerry Harvey, MD; Mary Petrov, QA.
1. Scope
This procedure applies to donor antigen predictions received from the genotyping software through the 
interface to the blood establishment computer system (BECS). It does not cover patient testing.
2. ABO and D
2.1  The ABO group and D type on a component label come from serology performed on that donation, including 
the weak D test when immediate spin is negative. A genotype never sets or changes the label.
2.2  BECS compares the genotype-predicted D type with the donor’s serologic D type. A mismatch places all in-
date components from the donor on hold and opens a discrepancy record. IRL resolves it within two working 
days.
3. Other antigens
BECS acts on each predicted result as shown.
Antigen
Action when predicted negative
Serology before use as antigen-negative
C, c, E, e, K, k
Donation flagged for confirmation at the next 
donation
Yes. Released as antigen-negative only after 
licensed antisera agree
Fya, Fyb, Jka, Jkb
Posted to the antigen-negative inventory at 
interface
No. Tie tag reads “predicted by genotype”
S, s
Posted to the antigen-negative inventory at 
interface
No. Tie tag reads “predicted by genotype”
U
Queued for anti-U and, if confirmed, rare 
donor enrollment
Yes
Hospitals may repeat the typing on receipt. A survey of 38 customers in 2025 found that 11 do so routinely.
4. No-call results
4.1  An NC result is never posted to inventory. The donor is added to the weekly reflex list and typed by serology 
for the affected antigens.
4.2  NC for S, s and U together is tested with anti-S, anti-s and anti-U on the same day. Two to four U-negative 
donors a year are found by this route.
4.3  IRL reflex capacity is 240 antigen typings a week. Typings beyond capacity wait for the following week.
5. Corrections
5.1  If a posted antigen-negative result is found to be wrong, remove the donor’s units from the antigen-negative 
inventory at once, identify units already shipped, and notify the Medical Director and Quality Assurance the 
same day.
Controlled document. Printed copies are for reference only.    Page 1

--- page 2 of 2 ---
Farallon Blood Services  |  IRL
SOP-IRL-042  Rev 6  Effective 3 Nov 2025
5.2  The Medical Director decides on consignee notification and look-back.
6. Records
Genotype files, interface logs and discrepancy records are kept for ten years after the last donation.
Rev
Effective
Change
5
12 May 2025
Fya, Fyb, Jka, Jkb, S, s moved to direct posting
6
3 Nov 2025
Section 4.2 made same-day; reflex capacity updated
Controlled document. Printed copies are for reference only.    Page 2
```

## VP-2026-011\_validation\_plan.docx

[Open the file](inputs/VP-2026-011_validation_plan.docx) · Word document, 40 KB

**Software Validation Plan**

RedType 4.1.0 red cell antigen genotyping software: comparison with RedType 3.8.2

| **Item**          | **Detail**                                                  |
|-------------------|-------------------------------------------------------------|
| Plan number       | VP-2026-011, revision 1                                     |
| Change request    | CC-2026-0044                                                |
| System owner      | Immunohematology Reference Laboratory (IRL), San Francisco  |
| Prepared by       | Adam Alvarado, Director of Bioinformatics, 14 January 2026  |
| Laboratory review | Monique Lynch, IRL Manager, 19 January 2026                 |
| Quality approval  | Mary Petrov, Director of Quality Assurance, 22 January 2026 |
| Medical approval  | Jerry Harvey, MD, Medical Director, 22 January 2026         |

#### 1. Purpose

RedType predicts red cell antigen phenotype from targeted sequencing of donor DNA. Version 3.8.2 has been in routine use at Farallon since September 2024. This plan describes how version 4.1.0 and allele database 2025.1 will be evaluated before a decision on routine use.

#### 2. Intended use

Prediction of D, C, c, E, e, K, k, Fya, Fyb, Jka, Jkb, S, s and U on whole blood and apheresis donors, in support of the antigen-negative inventory, the Sickle Cell Donor Program and rare donor enrollment. Use of results after they leave the software is governed by SOP-IRL-042. RedType is not used at Farallon for patient or prenatal testing.

#### 3. Panel

The panel is 620 donor samples and 24 replicate libraries (644 alignments). It combines archived samples from repository series FR21, FR23 and FR24 with prospective donors collected between November 2025 and February 2026. Archived samples were chosen to add uncommon RHD and GYPB types, so frequencies of those types are higher than in routine donors. All libraries were sequenced on the FBS-RBC-16 amplicon panel. The same 644 alignment files are used in every run.

#### 4. Runs

| **Run** | **Software** | **Allele database** | **Purpose**               |
|---------|--------------|---------------------|---------------------------|
| A       | 3.8.2        | 2023.2              | Current production state  |
| B       | 4.1.0        | 2023.2              | Software change only      |
| C       | 4.1.0        | 2025.1              | Proposed production state |

Runs are performed by the bioinformatics systems engineer on irl-hpc-03 using the production configuration file under change control CC-2024-0317.

#### 5. Reference method

The reference is licensed serology performed by IRL on the same donor. Reactions are recorded as 0, w+, 1+, 2+, 3+ or 4+. Any graded reaction, including w+, is antigen-positive; 0 is antigen-negative. NT is not tested. D is tested at immediate spin (IS); samples negative or weaker than 3+ at IS are tested by the indirect antiglobulin test (IAT). A donor reactive in either phase is D-positive. Anti-U is in short supply and was used on selected donors only.

#### 6. Definitions

| **Term**        | **Definition**                                                                                                      |
|-----------------|---------------------------------------------------------------------------------------------------------------------|
| Comparable pair | One donor and one antigen with a valid result from both the software and serology. NC and NT are not valid results. |
| Concordance     | Concordant comparable pairs divided by all comparable pairs.                                                        |
| Call rate       | Donors with a result other than NC divided by 620, for each antigen.                                                |
| NC              | No call. The software declines to report the antigen.                                                               |
| Replicate       | Libraries ending -R2 and -R3. Replicates are used for criterion A4 only.                                            |

#### 7. Acceptance criteria

| **No.** | **Criterion**                            | **Limit**                                   |
|---------|------------------------------------------|---------------------------------------------|
| A1      | Overall concordance, all antigens pooled | 99.0% or higher                             |
| A2      | Call rate, each antigen                  | 98.0% or higher                             |
| A3      | Concordance, each antigen                | 97.0% or higher                             |
| A4      | Replicate agreement, all antigens        | 100%                                        |
| A5      | Discordant results                       | Every one investigated and a cause assigned |

A1 to A4 are calculated first on the results as they were produced. The calculation is then repeated after investigation and both sets are reported. A sample whose identity cannot be assured is removed from the second calculation and listed.

#### 8. Data handling

Original run output is not edited. Results are identified by sample number only. Donor names, addresses and donation numbers are not to appear in the report or in anything sent outside Farallon.

#### 9. Report

The validation report goes to the Change Control Board. It gives results against section 7 for all three runs, the investigation of discordant results, limitations, and one of the following dispositions for the proposed production state: release; release with conditions; do not release. Where an acceptance criterion is not met and release is still advised, the report must give the grounds for a deviation, which Quality Assurance and the Medical Director approve or refuse.

#### 10. Revision history

| **Rev** | **Date**    | **Change**                                                           |
|---------|-------------|----------------------------------------------------------------------|
| 0       | 14 Jan 2026 | Draft for review                                                     |
| 1       | 22 Jan 2026 | Anti-U note added to section 5; panel size corrected from 618 to 620 |

## production\_Q1\_2026.xlsx

[Open the file](inputs/production_Q1_2026.xlsx) · Excel workbook, 12 KB

**Sheet: Donors genotyped**

| Donor genotyping volume, first quarter 2026 (RedType 3.8.2, database 2023.2) |   |   |   |   |
|---|---|---|---|---|
| Source: BECS extract 6 Apr 2026, M. Lynch. One row per self-reported ancestry. Repeat donors are genotyped once. |   |   |   |   |
| Self-reported ancestry | January | February | March | Quarter |
| European | 842 | 861 | 907 | 2610 |
| African American / Black | 361 | 422 | 389 | 1172 |
| Hispanic / Latino | 352 | 365 | 377 | 1094 |
| East or Southeast Asian | 338 | 327 | 356 | 1021 |
| South Asian | 58 | 63 | 66 | 187 |
| Not stated | 37 | 44 | 39 | 120 |
| Total | 1988 | 2082 | 2134 | 6204 |

**Sheet: Site depth**

| Donor libraries with fewer than 20 reads at a called site, first quarter 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| RHD sites are left out because RHD is called from copy number. |   |   |   |   |   |
| Site | Libraries, lot PL-2511 | Under 20 reads, PL-2511 | Libraries, lot PL-2602 | Under 20 reads, PL-2602 | Under 20 reads, both lots |
| RHCE\_Cc | 3702 | 81 | 2502 | 64 | 145 |
| RHCE\_676 | 3702 | 52 | 2502 | 37 | 89 |
| KEL\_578 | 3702 | 41 | 2502 | 30 | 71 |
| ACKR1\_-67 | 3702 | 26 | 2502 | 20 | 46 |
| ACKR1\_125 | 3702 | 66 | 2502 | 47 | 113 |
| ACKR1\_265 | 3702 | 3 | 2502 | 1 | 4 |
| SLC14A1\_838 | 3702 | 85 | 2502 | 61 | 146 |
| GYPB\_143 | 3702 | 126 | 2502 | 148 | 274 |
| GYPB\_IVS5+5 | 3702 | 5 | 2502 | 4 | 9 |
| GYPB\_143 drop-out rose with lot PL-2602; supplier complaint SC-26-019 open. |   |   |   |   |   |

**Sheet: Antigen-negative orders**

| Units shipped from antigen-negative inventory, first quarter 2026, by ordering program |   |   |   |
|---|---|---|---|
| Antigen specification | Sickle cell programs | Other hospital orders | Total |
| K- | 1184 | 912 | 2096 |
| C-, E-, K- | 1032 | 141 | 1173 |
| Fy(a-) | 618 | 176 | 794 |
| Fy(b-) | 71 | 64 | 135 |
| Jk(a-) | 66 | 83 | 149 |
| Jk(b-) | 402 | 158 | 560 |
| S- | 287 | 121 | 408 |
| s- | 19 | 23 | 42 |
| U- | 5 | 2 | 7 |
| A unit can meet more than one specification; it is counted once, under the specification ordered. |   |   |   |

**Sheet: Reflex serology**

| Reflex antigen typings done after a no-call, first quarter 2026 (SOP-IRL-042 section 4) |   |   |
|---|---|---|
| Week starting | Donors | Antigen typings |
| 2025-12-29 | 65 | 148 |
| 2026-01-05 | 66 | 151 |
| 2026-01-12 | 71 | 162 |
| 2026-01-19 | 61 | 139 |
| 2026-01-26 | 68 | 155 |
| 2026-02-02 | 65 | 149 |
| 2026-02-09 | 69 | 158 |
| 2026-02-16 | 75 | 170 |
| 2026-02-23 | 71 | 161 |
| 2026-03-02 | 73 | 166 |
| 2026-03-09 | 70 | 159 |
| 2026-03-16 | 75 | 171 |
| 2026-03-23 | 64 | 147 |
| Total | 893 | 2036 |

## redtype.yaml

[Open the file](inputs/redtype.yaml) · YAML, 1 KB

```
# RedType production configuration - IRL genotyping
# owner: O. Richards       change control: CC-2024-0317
# last edited 2024-09-17
reference: /srv/ref/GRCh38/GRCh38.fa
panel: /srv/redtype/panels/FBS-RBC-16_v3.json

calling:
  min_depth: 20            # below this, site is NC
  min_alt_reads: 4
  het_min_fraction: 0.20
  hom_min_fraction: 0.80
  min_mapq: 20
  min_baseq: 20

runtime:
  threads: 16
  tmpdir: /scratch/redtype

report:
  antigens: [D, C, c, E, e, K, k, Fya, Fyb, Jka, Jkb, S, s, U]
  destination: /srv/interfaces/bis/inbox
```

## redtype\_runs.log

[Open the file](inputs/redtype_runs.log) · log, 129 KB

```
===== run A =====
2026-04-02 08:12:07 INFO  RedType 3.8.2 starting; host irl-hpc-03; user orichards; threads 16
2026-04-02 08:12:08 INFO  config /srv/redtype/redtype.yaml sha256 9a7cd3429fc24f6435e81a17f004b1ae25dca6b028f5345cafa3b9f462953e7e loaded
2026-04-02 08:12:08 INFO  allele database 2023.2 loaded (1,846 alleles, 8 genes)
2026-04-02 08:12:08 INFO  reference GRCh38; panel manifest FBS-RBC-16 v3
2026-04-02 08:12:08 INFO  input list vp2026-011.bamlist: 644 alignments, md5 list verified
2026-04-02 08:12:08 INFO    param min_depth = 20
2026-04-02 08:12:08 INFO    param min_alt_reads = 4
2026-04-02 08:12:08 INFO    param het_min_fraction = 0.20
2026-04-02 08:12:08 INFO    param hom_min_fraction = 0.80
2026-04-02 08:12:08 INFO    param min_mapq = 20
2026-04-02 08:12:08 INFO    param min_baseq = 20
2026-04-02 08:12:35 INFO  FBS-26-0001 done 14/14 antigens called
2026-04-02 08:13:14 INFO  FBS-26-0002 done 14/14 antigens called
2026-04-02 08:13:43 INFO  FBS-26-0003 done 14/14 antigens called
2026-04-02 08:14:16 INFO  FBS-26-0004 done 14/14 antigens called
2026-04-02 08:14:44 INFO  FBS-26-0005 done 14/14 antigens called
2026-04-02 08:15:12 INFO  FBS-26-0006 done 14/14 antigens called
2026-04-02 08:15:44 INFO  FBS-26-0007 done 14/14 antigens called
2026-04-02 08:16:19 INFO  FBS-26-0008 done 14/14 antigens called
2026-04-02 08:16:45 INFO  FBS-26-0009 done 14/14 antigens called
2026-04-02 08:17:13 INFO  FBS-26-0010 done 12/14 antigens called; NC site SLC14A1_838
2026-04-02 08:17:40 INFO  FBS-26-0011 done 12/14 antigens called; NC site SLC14A1_838
2026-04-02 08:18:13 INFO  FBS-26-0012 done 14/14 antigens called
2026-04-02 08:18:47 INFO  FBS-26-0013 done 14/14 antigens called
2026-04-02 08:19:16 INFO  FBS-26-0014 done 14/14 antigens called
2026-04-02 08:19:50 INFO  FBS-26-0015 done 14/14 antigens called
2026-04-02 08:20:27 INFO  FBS-26-0016 done 14/14 antigens called
2026-04-02 08:21:03 INFO  FBS-26-0017 done 14/14 antigens called
2026-04-02 08:21:41 INFO  FBS-26-0018 done 14/14 antigens called
2026-04-02 08:22:09 INFO  FBS-26-0019 done 14/14 antigens called
2026-04-02 08:22:44 INFO  FBS-26-0020 done 14/14 antigens called
2026-04-02 08:23:20 INFO  FBS-26-0021 done 14/14 antigens called
2026-04-02 08:23:48 INFO  FBS-26-0022 done 14/14 antigens called
2026-04-02 08:24:26 INFO  FBS-26-0023 done 11/14 antigens called; NC site GYPB_143
2026-04-02 08:24:54 INFO  FBS-26-0024 done 14/14 antigens called
2026-04-02 08:25:21 INFO  FBS-26-0025 done 14/14 antigens called
2026-04-02 08:25:49 INFO  FBS-26-0026 done 12/14 antigens called; NC site KEL_578
2026-04-02 08:26:24 INFO  FBS-26-0027 done 14/14 antigens called
2026-04-02 08:26:58 INFO  FBS-26-0028 done 14/14 antigens called
2026-04-02 08:27:37 INFO  FBS-26-0029 done 14/14 antigens called
2026-04-02 08:28:11 INFO  FBS-26-0030 done 12/14 antigens called; NC site RHCE_Cc
2026-04-02 08:28:50 INFO  FBS-26-0031 done 14/14 antigens called
2026-04-02 08:29:16 INFO  FBS-26-0032 done 14/14 antigens called
2026-04-02 08:29:50 INFO  FBS-26-0033 done 14/14 antigens called
2026-04-02 08:30:28 INFO  FBS-26-0034 done 14/14 antigens called
2026-04-02 08:30:53 INFO  FBS-26-0035 done 14/14 antigens called
2026-04-02 08:31:22 INFO  FBS-26-0036 done 14/14 antigens called
2026-04-02 08:31:57 INFO  FBS-26-0037 done 14/14 antigens called
2026-04-02 08:32:25 INFO  FBS-26-0038 done 14/14 antigens called
2026-04-02 08:32:59 INFO  FBS-26-0039 done 14/14 antigens called
2026-04-02 08:33:38 INFO  FBS-26-0040 done 14/14 antigens called
2026-04-02 08:34:16 INFO  FBS-26-0041 done 14/14 antigens called
2026-04-02 08:34:48 INFO  FBS-26-0042 done 14/14 antigens called
2026-04-02 08:35:18 INFO  FBS-26-0043 done 12/14 antigens called; NC site ACKR1_125
2026-04-02 08:35:56 INFO  FBS-26-0044 done 14/14 antigens called
2026-04-02 08:36:25 INFO  FBS-26-0045 done 12/14 antigens called; NC site RHCE_676
2026-04-02 08:36:53 INFO  FBS-26-0046 done 14/14 antigens called
2026-04-02 08:37:21 INFO  FBS-26-0047 done 14/14 antigens called
2026-04-02 08:37:56 INFO  FBS-26-0048 done 14/14 antigens called
2026-04-02 08:38:27 INFO  FBS-26-0048-R2 done 14/14 antigens called
2026-04-02 08:39:04 INFO  FBS-26-0048-R3 done 14/14 antigens called
2026-04-02 08:39:36 INFO  FBS-26-0049 done 14/14 antigens called
2026-04-02 08:40:13 INFO  FBS-26-0050 done 14/14 antigens called
2026-04-02 08:40:38 INFO  FBS-26-0051 done 14/14 antigens called
2026-04-02 08:41:10 INFO  FBS-26-0052 done 14/14 antigens called
2026-04-02 08:41:37 INFO  FBS-26-0053 done 14/14 antigens called
2026-04-02 08:42:07 INFO  FBS-26-0054 done 14/14 antigens called
2026-04-02 08:42:36 INFO  FBS-26-0055 done 14/14 antigens called
2026-04-02 08:43:10 INFO  FBS-26-0056 done 14/14 antigens called
2026-04-02 08:43:38 INFO  FBS-26-0057 done 14/14 antigens called
2026-04-02 08:44:06 INFO  FBS-26-0058 done 14/14 antigens called
2026-04-02 08:44:41 INFO  FBS-26-0059 done 12/14 antigens called; NC site ACKR1_125
2026-04-02 08:45:20 INFO  FBS-26-0060 done 14/14 antigens called
2026-04-02 08:45:54 INFO  FBS-26-0061 done 14/14 antigens called
2026-04-02 08:46:20 INFO  FBS-26-0062 done 14/14 antigens called
2026-04-02 08:46:59 INFO  FBS-26-0063 done 11/14 antigens called; NC site GYPB_143
2026-04-02 08:47:34 INFO  FBS-26-0064 done 14/14 antigens called
2026-04-02 08:48:00 INFO  FBS-26-0065 done 12/14 antigens called; NC site ACKR1_125
2026-04-02 08:48:25 INFO  FBS-26-0066 done 14/14 antigens called
2026-04-02 08:49:03 INFO  FBS-26-0067 done 14/14 antigens called
2026-04-02 08:49:32 INFO  FBS-26-0068 done 14/14 antigens called
2026-04-02 08:50:10 INFO  FBS-26-0069 done 12/14 antigens called; NC site ACKR1_125
2026-04-02 08:50:39 INFO  FBS-26-0070 done 14/14 antigens called
2026-04-02 08:51:17 INFO  FBS-26-0071 done 14/14 antigens called
2026-04-02 08:51:53 INFO  FBS-26-0072 done 14/14 antigens called
2026-04-02 08:52:28 INFO  FBS-26-0073 done 14/14 antigens called
2026-04-02 08:53:01 INFO  FBS-26-0074 done 14/14 antigens called
2026-04-02 08:53:35 INFO  FBS-26-0075 done 14/14 antigens called
2026-04-02 08:54:06 INFO  FBS-26-0076 done 14/14 antigens called
2026-04-02 08:54:44 INFO  FBS-26-0077 done 14/14 antigens called
2026-04-02 08:55:14 INFO  FBS-26-0078 done 12/14 antigens called; NC site ACKR1_-67
2026-04-02 08:55:40 INFO  FBS-26-0079 done 14/14 antigens called
2026-04-02 08:56:06 INFO  FBS-26-0080 done 14/14 antigens called
2026-04-02 08:56:31 INFO  FBS-26-0081 done 14/14 antigens called
2026-04-02 08:57:02 INFO  FBS-26-0082 done 14/14 antigens called
2026-04-02 08:57:28 INFO  FBS-26-0083 done 14/14 antigens called
2026-04-02 08:58:03 INFO  FBS-26-0084 done 14/14 antigens called
2026-04-02 08:58:40 INFO  FBS-26-0085 done 14/14 antigens called
2026-04-02 08:59:17 INFO  FBS-26-0086 done 14/14 antigens called
2026-04-02 08:59:53 INFO  FBS-26-0086-R2 done 14/14 antigens called
2026-04-02 09:00:29 INFO  FBS-26-0086-R3 done 14/14 antigens called
2026-04-02 09:01:04 INFO  FBS-26-0087 done 14/14 antigens called
2026-04-02 09:01:30 INFO  FBS-26-0088 done 14/14 antigens called
2026-04-02 09:02:00 INFO  FBS-26-0089 done 12/14 antigens called; NC site SLC14A1_838
2026-04-02 09:02:34 INFO  FBS-26-0090 done 14/14 antigens called
2026-04-02 09:03:00 INFO  FBS-26-0091 done 14/14 antigens called
2026-04-02 09:03:33 INFO  FBS-26-0092 done 14/14 antigens called
2026-04-02 09:04:04 INFO  FBS-26-0093 done 14/14 antigens called
2026-04-02 09:04:34 INFO  FBS-26-0094 done 14/14 antigens called
2026-04-02 09:05:05 INFO  FBS-26-0095 done 14/14 antigens called
2026-04-02 09:05:35 INFO  FBS-26-0096 done 14/14 antigens called
2026-04-02 09:06:02 INFO  FBS-26-0097 done 14/14 antigens called
2026-04-02 09:06:41 INFO  FBS-26-0097-R2 done 14/14 antigens called
2026-04-02 09:07:06 INFO  FBS-26-0097-R3 done 14/14 antigens called
2026-04-02 09:07:36 INFO  FBS-26-0098 done 14/14 antigens called
2026-04-02 09:08:14 INFO  FBS-26-0099 done 14/14 antigens called
2026-04-02 09:08:44 INFO  FBS-26-0100 done 14/14 antigens called
2026-04-02 09:09:22 INFO  FBS-26-0101 done 14/14 antigens called
2026-04-02 09:09:50 INFO  FBS-26-0102 done 14/14 antigens called
2026-04-02 09:10:29 INFO  FBS-26-0103 done 14/14 antigens called
2026-04-02 09:10:54 INFO  FBS-26-0104 done 14/14 antigens called
2026-04-02 09:11:33 INFO  FBS-26-0105 done 14/14 antigens called
2026-04-02 09:12:02 INFO  FBS-26-0106 done 11/14 antigens called; NC site GYPB_143
2026-04-02 09:12:32 INFO  FBS-26-0107 done 14/14 antigens called
2026-04-02 09:13:09 INFO  FBS-26-0108 done 14/14 antigens called
2026-04-02 09:13:39 INFO  FBS-26-0109 done 14/14 antigens called
2026-04-02 09:14:11 INFO  FBS-26-0110 done 14/14 antigens called
2026-04-02 09:14:41 INFO  FBS-26-0111 done 14/14 antigens called
2026-04-02 09:15:06 INFO  FBS-26-0112 done 14/14 antigens called
2026-04-02 09:15:42 INFO  FBS-26-0113 done 14/14 antigens called
2026-04-02 09:16:17 INFO  FBS-26-0114 done 12/14 antigens called; NC site ACKR1_125
2026-04-02 09:16:56 INFO  FBS-26-0115 done 14/14 antigens called
2026-04-02 09:17:25 INFO  FBS-26-0116 done 12/14 antigens called; NC site RHCE_Cc
2026-04-02 09:17:56 INFO  FBS-26-0117 done 11/14 antigens called; NC site GYPB_143,GYPB_IVS5+5
2026-04-02 09:18:34 INFO  FBS-26-0118 done 12/14 antigens called; NC site SLC14A1_838
2026-04-02 09:19:11 INFO  FBS-26-0119 done 14/14 antigens called
2026-04-02 09:19:48 INFO  FBS-26-0120 done 14/14 antigens called
2026-04-02 09:20:23 INFO  FBS-26-0121 done 14/14 antigens called
2026-04-02 09:20:59 INFO  FBS-26-0122 done 14/14 antigens called
2026-04-02 09:21:24 INFO  FBS-26-0123 done 14/14 antigens called
2026-04-02 09:21:59 INFO  FBS-26-0124 done 14/14 antigens called
2026-04-02 09:22:37 INFO  FBS-26-0125 done 14/14 antigens called
2026-04-02 09:23:07 INFO  FBS-26-0126 done 14/14 antigens called
2026-04-02 09:23:41 INFO  FBS-26-0127 done 14/14 antigens called
2026-04-02 09:24:08 INFO  FBS-26-0128 done 14/14 antigens called
2026-04-02 09:24:33 INFO  FBS-26-0129 done 14/14 antigens called
2026-04-02 09:25:09 INFO  FBS-26-0130 done 14/14 antigens called
2026-04-02 09:25:43 INFO  FBS-26-0131 done 14/14 antigens called
2026-04-02 09:26:11 INFO  FBS-26-0132 done 14/14 antigens called
2026-04-02 09:26:48 INFO  FBS-26-0133 done 14/14 antigens called
2026-04-02 09:27:14 INFO  FBS-26-0134 done 14/14 antigens called
2026-04-02 09:27:48 INFO  FBS-26-0135 done 14/14 antigens called
2026-04-02 09:28:26 INFO  FBS-26-0136 done 12/14 antigens called; NC site ACKR1_125
2026-04-02 09:29:04 INFO  FBS-26-0137 done 14/14 antigens called
2026-04-02 09:29:40 INFO  FBS-26-0138 done 14/14 antigens called
2026-04-02 09:30:12 INFO  FBS-26-0139 done 9/14 antigens called; NC site KEL_578,GYPB_143
2026-04-02 09:30:47 INFO  FBS-26-0140 done 12/14 antigens called; NC site ACKR1_-67
2026-04-02 09:31:20 INFO  FBS-26-0141 done 14/14 antigens called
2026-04-02 09:31:55 INFO  FBS-26-0142 done 14/14 antigens called
2026-04-02 09:32:24 INFO  FBS-26-0143 done 14/14 antigens called
2026-04-02 09:33:00 INFO  FBS-26-0144 done 14/14 antigens called
2026-04-02 09:33:31 INFO  FBS-26-0145 done 14/14 antigens called
2026-04-02 09:34:04 INFO  FBS-26-0146 done 14/14 antigens called
2026-04-02 09:34:40 INFO  FBS-26-0147 done 14/14 antigens called
2026-04-02 09:35:09 INFO  FBS-26-0148 done 14/14 antigens called
2026-04-02 09:35:42 INFO  FBS-26-0149 done 14/14 antigens called
2026-04-02 09:36:12 INFO  FBS-26-0150 done 14/14 antigens called
2026-04-02 09:36:47 INFO  FBS-26-0151 done 14/14 antigens called
2026-04-02 09:36:47 WARN  slow read on /srv/bam (retry 1 ok)
2026-04-02 09:37:12 INFO  FBS-26-0152 done 11/14 antigens called; NC site GYPB_143
2026-04-02 09:37:42 INFO  FBS-26-0153 done 14/14 antigens called
2026-04-02 09:38:20 INFO  FBS-26-0154 done 14/14 antigens called
2026-04-02 09:38:48 INFO  FBS-26-0155 done 14/14 antigens called
2026-04-02 09:39:19 INFO  FBS-26-0156 done 14/14 antigens called
2026-04-02 09:39:55 INFO  FBS-26-0157 done 11/14 antigens called; NC site GYPB_143
2026-04-02 09:40:34 INFO  FBS-26-0158 done 14/14 antigens called

… (the rest is in the original file)
```

## run\_A\_RedType3.8.2\_db2023.2.tsv

[Open the file](inputs/run_A_RedType3.8.2_db2023.2.tsv) · table, 74 KB

| ## RedType 3.8.2  database 2023.2  run A  2026-04-02 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sample | D | C | c | E | e | K | k | Fya | Fyb | Jka | Jkb | S | s | U | RHD |
| FBS-26-0001 | + | + | 0 | 0 | + | 0 | + | 0 | + | + | 0 | + | + | + | RHD\*01/RHD\*01 |
| FBS-26-0002 | + | + | 0 | 0 | + | 0 | + | + | 0 | 0 | + | 0 | + | + | RHD\*01/RHD\*01 |
| FBS-26-0003 | + | + | + | 0 | + | 0 | + | + | 0 | + | + | 0 | + | + | RHD\*01/RHD\*01N.01 |
| FBS-26-0004 | + | + | 0 | 0 | + | 0 | + | + | 0 | 0 | + | 0 | + | + | RHD\*01/RHD\*01 |
| FBS-26-0005 | + | + | 0 | 0 | + | 0 | + | 0 | + | 0 | + | + | + | + | RHD\*01/RHD\*01 |
| FBS-26-0006 | + | 0 | + | + | 0 | 0 | + | + | + | + | + | + | + | + | RHD\*01/RHD\*01 |
| FBS-26-0007 | + | + | + | 0 | + | 0 | + | + | + | + | + | 0 | + | + | RHD\*01/RHD\*01N.01 |
| FBS-26-0008 | + | 0 | + | 0 | + | 0 | + | 0 | 0 | + | 0 | 0 | + | + | RHD\*01/RHD\*01N.01 |
| FBS-26-0009 | + | + | + | + | + | 0 | + | + | + | + | 0 | + | 0 | + | RHD\*01/RHD\*01 |
| FBS-26-0010 | + | + | + | + | + | 0 | + | + | 0 | NC | NC | + | + | + | RHD\*01/RHD\*01 |
| FBS-26-0011 | + | + | + | 0 | + | 0 | + | 0 | + | NC | NC | + | + | + | RHD\*01/RHD\*01 |
| FBS-26-0012 | 0 | 0 | + | 0 | + | 0 | + | + | 0 | + | + | + | + | + | RHD\*01N.01/RHD\*01N.01 |
| FBS-26-0013 | + | 0 | + | + | + | 0 | + | 0 | 0 | + | 0 | + | + | + | RHD\*01/RHD\*01 |
| FBS-26-0014 | + | + | 0 | 0 | + | 0 | + | + | 0 | 0 | + | 0 | + | + | RHD\*01/RHD\*01 |
| FBS-26-0015 | + | 0 | + | + | + | 0 | + | + | 0 | + | 0 | 0 | + | + | RHD\*01/RHD\*01N.01 |
| FBS-26-0016 | + | + | 0 | 0 | + | 0 | + | + | 0 | + | 0 | 0 | + | + | RHD\*01/RHD\*01 |
| FBS-26-0017 | + | 0 | + | 0 | + | 0 | + | 0 | + | + | + | + | + | + | RHD\*01/RHD\*01N.01 |
| FBS-26-0018 | + | + | + | 0 | + | 0 | + | + | + | + | + | 0 | + | + | RHD\*01/RHD\*01N.01 |
| FBS-26-0019 | + | + | 0 | 0 | + | 0 | + | + | + | + | + | + | + | + | RHD\*01/RHD\*01 |
| FBS-26-0020 | + | + | + | 0 | + | 0 | + | + | 0 | + | 0 | + | + | + | RHD\*01/RHD\*01 |
| FBS-26-0021 | + | + | + | 0 | + | 0 | + | 0 | + | + | + | 0 | + | + | RHD\*01/RHD\*01N.01 |
| FBS-26-0022 | + | + | + | 0 | + | 0 | + | + | 0 | + | 0 | 0 | + | + | RHD\*01/RHD\*01N.01 |
| FBS-26-0023 | 0 | + | + | 0 | + | + | + | 0 | + | + | + | NC | NC | NC | RHD\*01N.01/RHD\*01N.01 |
| FBS-26-0024 | + | + | + | 0 | + | 0 | + | + | + | 0 | + | 0 | + | + | RHD\*01N.01/RHD\*01W.3 |
| FBS-26-0025 | + | + | + | + | + | 0 | + | 0 | + | 0 | + | 0 | + | + | RHD\*01/RHD\*01 |
| FBS-26-0026 | + | 0 | + | 0 | + | NC | NC | 0 | 0 | 0 | + | + | 0 | + | RHD\*01/RHD\*01N.01 |
| FBS-26-0027 | + | + | 0 | 0 | + | 0 | + | + | 0 | + | 0 | + | + | + | RHD\*01/RHD\*01 |
| FBS-26-0028 | + | + | + | 0 | + | 0 | + | + | + | + | 0 | 0 | + | + | RHD\*01/RHD\*01N.01 |
| FBS-26-0029 | + | + | + | 0 | + | 0 | + | + | + | + | + | + | + | + | RHD\*01N.01/RHD\*01W.3 |
| FBS-26-0030 | + | NC | NC | + | + | 0 | + | 0 | + | + | 0 | 0 | + | + | RHD\*01/RHD\*01N.01 |
| FBS-26-0031 | + | 0 | + | + | + | 0 | + | + | 0 | + | 0 | + | + | + | RHD\*01/RHD\*01N.01 |
| FBS-26-0032 | + | + | + | + | + | 0 | + | + | 0 | + | + | 0 | + | + | RHD\*01/RHD\*01 |
| FBS-26-0033 | + | + | + | + | + | 0 | + | + | 0 | 0 | + | 0 | + | + | RHD\*01/RHD\*01 |
| FBS-26-0034 | + | + | 0 | 0 | + | 0 | + | + | + | + | + | 0 | + | + | RHD\*01/RHD\*01N.01 |
| FBS-26-0035 | + | + | + | 0 | + | 0 | + | + | + | + | + | + | + | + | RHD\*01/RHD\*01N.01 |
| FBS-26-0036 | 0 | 0 | + | 0 | + | 0 | + | + | 0 | + | + | 0 | + | + | RHD\*01N.01/RHD\*01N.01 |
| FBS-26-0037 | + | + | 0 | 0 | + | 0 | + | + | 0 | 0 | + | 0 | + | + | RHD\*01/RHD\*01 |
| FBS-26-0038 | 0 | + | + | 0 | + | 0 | + | 0 | + | + | 0 | 0 | + | + | RHD\*01N.01/RHD\*01N.01 |
| FBS-26-0039 | 0 | 0 | + | 0 | + | 0 | + | + | + | + | + | + | + | + | RHD\*01N.01/RHD\*01N.01 |
| FBS-26-0040 | + | + | 0 | 0 | + | 0 | + | + | + | + | + | 0 | + | + | RHD\*01/RHD\*01 |
| FBS-26-0041 | + | + | + | + | + | 0 | + | + | 0 | 0 | + | 0 | + | + | RHD\*01/RHD\*01 |
| FBS-26-0042 | + | + | + | 0 | + | 0 | + | + | + | + | + | 0 | + | + | RHD\*01/RHD\*01N.01 |
| FBS-26-0043 | + | + | + | 0 | + | 0 | + | NC | NC | + | 0 | 0 | + | + | RHD\*01/RHD\*01N.01 |
| FBS-26-0044 | + | + | + | 0 | + | 0 | + | + | 0 | + | 0 | 0 | + | + | RHD\*01/RHD\*01N.01 |
| FBS-26-0045 | + | + | + | NC | NC | 0 | + | + | + | 0 | + | + | + | + | RHD\*01/RHD\*01 |
| FBS-26-0046 | + | 0 | + | 0 | + | 0 | + | 0 | + | + | + | + | + | + | RHD\*01/RHD\*01 |
| FBS-26-0047 | + | + | 0 | 0 | + | 0 | + | + | 0 | + | 0 | 0 | + | + | RHD\*01/RHD\*01 |
| FBS-26-0048 | 0 | 0 | + | 0 | + | 0 | + | 0 | 0 | + | + | 0 | + | + | RHD\*01N.01/RHD\*01N.01 |
| FBS-26-0048-R2 | 0 | 0 | + | 0 | + | 0 | + | 0 | 0 | + | + | 0 | + | + | RHD\*01N.01/RHD\*01N.01 |
| FBS-26-0048-R3 | 0 | 0 | + | 0 | + | 0 | + | 0 | 0 | + | + | 0 | + | + | RHD\*01N.01/RHD\*01N.01 |
| FBS-26-0049 | + | + | 0 | 0 | + | 0 | + | 0 | + | 0 | + | 0 | + | + | RHD\*01/RHD\*01 |
| FBS-26-0050 | + | 0 | + | 0 | + | 0 | + | 0 | 0 | + | 0 | + | + | + | RHD\*01/RHD\*01 |
| FBS-26-0051 | + | + | 0 | 0 | + | 0 | + | + | 0 | + | + | 0 | + | + | RHD\*01/RHD\*01 |
| FBS-26-0052 | + | 0 | + | + | 0 | 0 | + | + | 0 | + | + | 0 | + | + | RHD\*01/RHD\*01 |
| FBS-26-0053 | + | + | 0 | 0 | + | 0 | + | + | + | + | + | 0 | + | + | RHD\*01/RHD\*01 |
| FBS-26-0054 | + | + | + | 0 | + | + | + | + | + | + | 0 | + | + | + | RHD\*01/RHD\*01N.01 |
| FBS-26-0055 | + | + | 0 | 0 | + | 0 | + | + | 0 | + | + | 0 | + | + | RHD\*01/RHD\*01N.01 |
| FBS-26-0056 | + | + | 0 | 0 | + | 0 | + | 0 | + | + | + | + | + | + | RHD\*01/RHD\*01 |

… (586 more rows and more columns in the original file)

## run\_B\_RedType4.1.0\_db2023.2.tsv

[Open the file](inputs/run_B_RedType4.1.0_db2023.2.tsv) · table, 105 KB

| #RedType version=4.1.0 db=2023.2 schema=4 run=B date=2026-04-03 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| plate | well | sample\_id | filter | KEL\_gt | JK\_gt | FY\_gt | GYPB\_gt | RHD\_gt | RHCE\_gt | K | k | Jka | Jkb | Fya | Fyb |
| RT26-01 | A01 | FBS-26-0001 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*01 | FY\*02/FY\*02 | GYPB\*03/GYPB\*04 | RHD\*01/RHD\*01 | CCee | NEG | POS | POS | NEG | NEG | POS |
| RT26-01 | B01 | FBS-26-0002 | PASS | KEL\*02/KEL\*02 | JK\*02/JK\*02 | FY\*01/FY\*01 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01 | CCee | NEG | POS | NEG | POS | POS | NEG |
| RT26-01 | C01 | FBS-26-0003 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*01/FY\*01 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01N.01 | Ccee | NEG | POS | POS | POS | POS | NEG |
| RT26-01 | D01 | FBS-26-0004 | PASS | KEL\*02/KEL\*02 | JK\*02/JK\*02 | FY\*01/FY\*01 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01 | CCee | NEG | POS | NEG | POS | POS | NEG |
| RT26-01 | E01 | FBS-26-0005 | PASS | KEL\*02/KEL\*02 | JK\*02/JK\*02 | FY\*02/FY\*02 | GYPB\*03/GYPB\*04 | RHD\*01/RHD\*01 | CCee | NEG | POS | NEG | POS | NEG | POS |
| RT26-01 | F01 | FBS-26-0006 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*01/FY\*02 | GYPB\*03/GYPB\*04 | RHD\*01/RHD\*01 | ccEE | NEG | POS | POS | POS | POS | POS |
| RT26-01 | G01 | FBS-26-0007 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*01/FY\*02 | GYPB\*04/GYPB\*04 | RHD\*01N.01/RHD-CE(2-9)-D | Ccee | NEG | POS | POS | POS | POS | POS |
| RT26-01 | H01 | FBS-26-0008 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*01 | FY\*02N.01/FY\*02N.01 | GYPB\*04/GYPB\*04 | RHD\*01N.01/RHD\*08N.01 | ccee | NEG | POS | POS | NEG | NEG | NEG |
| RT26-01 | A02 | FBS-26-0009 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*01 | FY\*01/FY\*02 | GYPB\*03/GYPB\*03 | RHD\*01/RHD\*01 | CcEe | NEG | POS | POS | NEG | POS | POS |
| RT26-01 | B02 | FBS-26-0010 | PASS | KEL\*02/KEL\*02 | JK\*02/JK\*02 | FY\*01/FY\*01 | GYPB\*03/GYPB\*04 | RHD\*01/RHD\*01 | CcEe | NEG | POS | NEG | POS | POS | NEG |
| RT26-01 | C02 | FBS-26-0011 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*01 | FY\*02/FY\*02N.01 | GYPB\*03/GYPB\*04 | RHD\*01/RHD\*01 | Ccee | NEG | POS | POS | NEG | NEG | POS |
| RT26-01 | D02 | FBS-26-0012 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*01/FY\*01 | GYPB\*03/GYPB\*04 | RHD\*01N.01/RHD\*01N.01 | ccee | NEG | POS | POS | POS | POS | NEG |
| RT26-01 | E02 | FBS-26-0013 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*01 | FY\*02N.01/FY\*02N.01 | GYPB\*03/GYPB\*04 | RHD\*01/RHD\*01 | ccEe | NEG | POS | POS | NEG | NEG | NEG |
| RT26-01 | F02 | FBS-26-0014 | PASS | KEL\*02/KEL\*02 | JK\*02/JK\*02 | FY\*01/FY\*01 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01 | CCee | NEG | POS | NEG | POS | POS | NEG |
| RT26-01 | G02 | FBS-26-0015 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*01 | FY\*01/FY\*01 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01N.01 | ccEe | NEG | POS | POS | NEG | POS | NEG |
| RT26-01 | H02 | FBS-26-0016 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*01 | FY\*01/FY\*01 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01 | CCee | NEG | POS | POS | NEG | POS | NEG |
| RT26-01 | A03 | FBS-26-0017 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*02/FY\*02N.01 | GYPB\*03/GYPB\*04 | RHD\*01/RHD\*01N.01 | ccee | NEG | POS | POS | POS | NEG | POS |
| RT26-01 | B03 | FBS-26-0018 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*01/FY\*02W.01 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01N.01 | Ccee | NEG | POS | POS | POS | POS | POS |
| RT26-01 | C03 | FBS-26-0019 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*01/FY\*02 | GYPB\*03/GYPB\*04 | RHD\*01/RHD\*01 | CCee | NEG | POS | POS | POS | POS | POS |
| RT26-01 | D03 | FBS-26-0020 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*01 | FY\*01/FY\*01 | GYPB\*03/GYPB\*04 | RHD\*01/RHD\*01 | Ccee | NEG | POS | POS | NEG | POS | NEG |
| RT26-01 | E03 | FBS-26-0021 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*02/FY\*02 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01N.01 | Ccee | NEG | POS | POS | POS | NEG | POS |
| RT26-01 | F03 | FBS-26-0022 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*01 | FY\*01/FY\*01 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01N.01 | Ccee | NEG | POS | POS | NEG | POS | NEG |
| RT26-01 | G03 | FBS-26-0023 | PASS | KEL\*01/KEL\*02 | JK\*01/JK\*02 | FY\*02/FY\*02 | GYPB\*03/GYPB\*04 | RHD\*01N.01/RHD\*01N.01 | Ccee | POS | POS | POS | POS | NEG | POS |
| RT26-01 | H03 | FBS-26-0024 | PASS | KEL\*02/KEL\*02 | JK\*02/JK\*02 | FY\*01/FY\*02 | GYPB\*04/GYPB\*04 | RHD\*01N.01/RHD\*01W.3 | Ccee | NEG | POS | NEG | POS | POS | POS |
| RT26-01 | A04 | FBS-26-0025 | PASS | KEL\*02/KEL\*02 | JK\*02/JK\*02 | FY\*02/FY\*02 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01 | CcEe | NEG | POS | NEG | POS | NEG | POS |
| RT26-01 | B04 | FBS-26-0026 | PASS | KEL\*02/KEL\*02 | JK\*02/JK\*02 | FY\*02N.01/FY\*02N.01 | GYPB\*03/GYPB\*03 | RHD\*01/RHD\*01N.01 | ccee | NEG | POS | NEG | POS | NEG | NEG |
| RT26-01 | C04 | FBS-26-0027 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*01 | FY\*01/FY\*01 | GYPB\*03/GYPB\*04 | RHD\*01/RHD\*01 | CCee | NEG | POS | POS | NEG | POS | NEG |
| RT26-01 | D04 | FBS-26-0028 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*01 | FY\*01/FY\*02 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01N.01 | Ccee | NEG | POS | POS | NEG | POS | POS |
| RT26-01 | E04 | FBS-26-0029 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*01/FY\*02 | GYPB\*03/GYPB\*04 | RHD\*01N.01/RHD\*01W.3 | Ccee | NEG | POS | POS | POS | POS | POS |
| RT26-01 | F04 | FBS-26-0030 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*01 | FY\*02/FY\*02 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01N.01 | CCEe | NEG | POS | POS | NEG | NEG | POS |
| RT26-01 | G04 | FBS-26-0031 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*01 | FY\*01/FY\*01 | GYPB\*03/GYPB\*04 | RHD\*01/RHD\*01N.01 | ccEe | NEG | POS | POS | NEG | POS | NEG |
| RT26-01 | H04 | FBS-26-0032 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*01/FY\*01 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01 | CcEe | NEG | POS | POS | POS | POS | NEG |
| RT26-01 | A05 | FBS-26-0033 | PASS | KEL\*02/KEL\*02 | JK\*02/JK\*02 | FY\*01/FY\*01 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01 | CcEe | NEG | POS | NEG | POS | POS | NEG |
| RT26-01 | B05 | FBS-26-0034 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*01/FY\*02 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01N.01 | CCee | NEG | POS | POS | POS | POS | POS |
| RT26-01 | C05 | FBS-26-0035 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*01/FY\*02 | GYPB\*03/GYPB\*04 | RHD\*01/RHD\*01N.01 | Ccee | NEG | POS | POS | POS | POS | POS |
| RT26-01 | D05 | FBS-26-0036 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*01/FY\*01 | GYPB\*04/GYPB\*04 | RHD\*01N.01/RHD\*01N.01 | ccee | NEG | POS | POS | POS | POS | NEG |
| RT26-01 | E05 | FBS-26-0037 | PASS | KEL\*02/KEL\*02 | JK\*02/JK\*02 | FY\*01/FY\*01 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01 | CCee | NEG | POS | NEG | POS | POS | NEG |
| RT26-01 | F05 | FBS-26-0038 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*01 | FY\*02/FY\*02 | GYPB\*04/GYPB\*04 | RHD\*01N.01/RHD\*01N.01 | Ccee | NEG | POS | POS | NEG | NEG | POS |
| RT26-01 | G05 | FBS-26-0039 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*01/FY\*02 | GYPB\*03/GYPB\*04 | RHD\*01N.01/RHD\*01N.01 | ccee | NEG | POS | POS | POS | POS | POS |
| RT26-01 | H05 | FBS-26-0040 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*01/FY\*02 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01 | CCee | NEG | POS | POS | POS | POS | POS |
| RT26-01 | A06 | FBS-26-0041 | PASS | KEL\*02/KEL\*02 | JK\*02/JK\*02 | FY\*01/FY\*01 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01 | CcEe | NEG | POS | NEG | POS | POS | NEG |
| RT26-01 | B06 | FBS-26-0042 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*01/FY\*02 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01N.01 | Ccee | NEG | POS | POS | POS | POS | POS |
| RT26-01 | C06 | FBS-26-0043 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*01 | FY\*01/FY\*01 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01N.01 | Ccee | NEG | POS | POS | NEG | POS | NEG |
| RT26-01 | D06 | FBS-26-0044 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*01 | FY\*01/FY\*01 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01N.01 | Ccee | NEG | POS | POS | NEG | POS | NEG |
| RT26-01 | E06 | FBS-26-0045 | PASS | KEL\*02/KEL\*02 | JK\*02/JK\*02 | FY\*01/FY\*02 | GYPB\*03/GYPB\*04 | RHD\*01/RHD\*01 | CcEe | NEG | POS | NEG | POS | POS | POS |
| RT26-01 | F06 | FBS-26-0046 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*02/FY\*02N.01 | GYPB\*03/GYPB\*04 | RHD\*01/RHD\*01 | ccee | NEG | POS | POS | POS | NEG | POS |
| RT26-01 | G06 | FBS-26-0047 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*01 | FY\*01/FY\*01 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01 | CCee | NEG | POS | POS | NEG | POS | NEG |
| RT26-01 | H06 | FBS-26-0048 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*02N.01/FY\*02N.01 | GYPB\*04/GYPB\*04 | RHD\*01N.01/RHD\*01N.01 | ccee | NEG | POS | POS | POS | NEG | NEG |
| RT26-01 | A07 | FBS-26-0049 | PASS | KEL\*02/KEL\*02 | JK\*02/JK\*02 | FY\*02/FY\*02 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01 | CCee | NEG | POS | NEG | POS | NEG | POS |
| RT26-01 | B07 | FBS-26-0050 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*01 | FY\*02N.01/FY\*02N.01 | GYPB\*03/GYPB\*04 | RHD\*01/RHD\*01 | ccee | NEG | POS | POS | NEG | NEG | NEG |
| RT26-01 | C07 | FBS-26-0051 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*01/FY\*01 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01 | CCee | NEG | POS | POS | POS | POS | NEG |
| RT26-01 | D07 | FBS-26-0052 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*01/FY\*01 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01 | ccEE | NEG | POS | POS | POS | POS | NEG |
| RT26-01 | E07 | FBS-26-0053 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*01/FY\*02 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01 | CCee | NEG | POS | POS | POS | POS | POS |
| RT26-01 | F07 | FBS-26-0054 | PASS | KEL\*01/KEL\*02 | JK\*01/JK\*01 | FY\*01/FY\*02 | GYPB\*03/GYPB\*04 | RHD\*01/RHD\*01N.01 | Ccee | POS | POS | POS | NEG | POS | POS |
| RT26-01 | G07 | FBS-26-0055 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*01/FY\*01 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01N.01 | CCee | NEG | POS | POS | POS | POS | NEG |
| RT26-01 | H07 | FBS-26-0056 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*02/FY\*02N.01 | GYPB\*03/GYPB\*04 | RHD\*01/RHD\*01 | CCee | NEG | POS | POS | POS | NEG | POS |
| RT26-01 | A08 | FBS-26-0057 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*01/FY\*01 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01 | CcEe | NEG | POS | POS | POS | POS | NEG |
| RT26-01 | B08 | FBS-26-0058 | PASS | KEL\*02/KEL\*02 | JK\*02/JK\*02 | FY\*02/FY\*02 | GYPB\*03/GYPB\*04 | RHD\*01/RHD\*01 | CCee | NEG | POS | NEG | POS | NEG | POS |

… (586 more rows and more columns in the original file)

## run\_C\_RedType4.1.0\_db2025.1.tsv

[Open the file](inputs/run_C_RedType4.1.0_db2025.1.tsv) · table, 105 KB

| #RedType version=4.1.0 db=2025.1 schema=4 run=C date=2026-04-07 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| plate | well | sample\_id | filter | KEL\_gt | JK\_gt | FY\_gt | GYPB\_gt | RHD\_gt | RHCE\_gt | K | k | Jka | Jkb | Fya | Fyb |
| RT26-01 | A01 | FBS-26-0001 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*01 | FY\*02/FY\*02 | GYPB\*03/GYPB\*04 | RHD\*01/RHD\*01 | CCee | NEG | POS | POS | NEG | NEG | POS |
| RT26-01 | B01 | FBS-26-0002 | PASS | KEL\*02/KEL\*02 | JK\*02/JK\*02 | FY\*01/FY\*01 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01 | CCee | NEG | POS | NEG | POS | POS | NEG |
| RT26-01 | C01 | FBS-26-0003 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*01/FY\*01 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01N.01 | Ccee | NEG | POS | POS | POS | POS | NEG |
| RT26-01 | D01 | FBS-26-0004 | PASS | KEL\*02/KEL\*02 | JK\*02/JK\*02 | FY\*01/FY\*01 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01 | CCee | NEG | POS | NEG | POS | POS | NEG |
| RT26-01 | E01 | FBS-26-0005 | PASS | KEL\*02/KEL\*02 | JK\*02/JK\*02 | FY\*02/FY\*02 | GYPB\*03/GYPB\*04 | RHD\*01/RHD\*01 | CCee | NEG | POS | NEG | POS | NEG | POS |
| RT26-01 | F01 | FBS-26-0006 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*01/FY\*02 | GYPB\*03/GYPB\*04 | RHD\*01/RHD\*01 | ccEE | NEG | POS | POS | POS | POS | POS |
| RT26-01 | G01 | FBS-26-0007 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*01/FY\*02 | GYPB\*04/GYPB\*04 | RHD\*01N.01/RHD-CE(2-9)-D | Ccee | NEG | POS | POS | POS | POS | POS |
| RT26-01 | H01 | FBS-26-0008 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*01 | FY\*02N.01/FY\*02N.01 | GYPB\*04/GYPB\*04 | RHD\*01N.01/RHD\*08N.01 | ccee | NEG | POS | POS | NEG | NEG | NEG |
| RT26-01 | A02 | FBS-26-0009 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*01 | FY\*01/FY\*02 | GYPB\*03/GYPB\*03 | RHD\*01/RHD\*01 | CcEe | NEG | POS | POS | NEG | POS | POS |
| RT26-01 | B02 | FBS-26-0010 | PASS | KEL\*02/KEL\*02 | JK\*02/JK\*02 | FY\*01/FY\*01 | GYPB\*03/GYPB\*04 | RHD\*01/RHD\*01 | CcEe | NEG | POS | NEG | POS | POS | NEG |
| RT26-01 | C02 | FBS-26-0011 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*01 | FY\*02/FY\*02N.01 | GYPB\*03/GYPB\*04 | RHD\*01/RHD\*01 | Ccee | NEG | POS | POS | NEG | NEG | POS |
| RT26-01 | D02 | FBS-26-0012 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*01/FY\*01 | GYPB\*03/GYPB\*04 | RHD\*01N.01/RHD\*01N.01 | ccee | NEG | POS | POS | POS | POS | NEG |
| RT26-01 | E02 | FBS-26-0013 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*01 | FY\*02N.01/FY\*02N.01 | GYPB\*03/GYPB\*04 | RHD\*01/RHD\*01 | ccEe | NEG | POS | POS | NEG | NEG | NEG |
| RT26-01 | F02 | FBS-26-0014 | PASS | KEL\*02/KEL\*02 | JK\*02/JK\*02 | FY\*01/FY\*01 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01 | CCee | NEG | POS | NEG | POS | POS | NEG |
| RT26-01 | G02 | FBS-26-0015 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*01 | FY\*01/FY\*01 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01N.01 | ccEe | NEG | POS | POS | NEG | POS | NEG |
| RT26-01 | H02 | FBS-26-0016 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*01 | FY\*01/FY\*01 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01 | CCee | NEG | POS | POS | NEG | POS | NEG |
| RT26-01 | A03 | FBS-26-0017 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*02/FY\*02N.01 | GYPB\*03/GYPB\*04 | RHD\*01/RHD\*01N.01 | ccee | NEG | POS | POS | POS | NEG | POS |
| RT26-01 | B03 | FBS-26-0018 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*01/FY\*02W.01 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01N.01 | Ccee | NEG | POS | POS | POS | POS | POS |
| RT26-01 | C03 | FBS-26-0019 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*01/FY\*02 | GYPB\*03/GYPB\*04 | RHD\*01/RHD\*01 | CCee | NEG | POS | POS | POS | POS | POS |
| RT26-01 | D03 | FBS-26-0020 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*01 | FY\*01/FY\*01 | GYPB\*03/GYPB\*04 | RHD\*01/RHD\*01 | Ccee | NEG | POS | POS | NEG | POS | NEG |
| RT26-01 | E03 | FBS-26-0021 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*02/FY\*02 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01N.01 | Ccee | NEG | POS | POS | POS | NEG | POS |
| RT26-01 | F03 | FBS-26-0022 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*01 | FY\*01/FY\*01 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01N.01 | Ccee | NEG | POS | POS | NEG | POS | NEG |
| RT26-01 | G03 | FBS-26-0023 | PASS | KEL\*01/KEL\*02 | JK\*01/JK\*02 | FY\*02/FY\*02 | GYPB\*03/GYPB\*04 | RHD\*01N.01/RHD\*01N.01 | Ccee | POS | POS | POS | POS | NEG | POS |
| RT26-01 | H03 | FBS-26-0024 | PASS | KEL\*02/KEL\*02 | JK\*02/JK\*02 | FY\*01/FY\*02 | GYPB\*04/GYPB\*04 | RHD\*01N.01/RHD\*01W.3 | Ccee | NEG | POS | NEG | POS | POS | POS |
| RT26-01 | A04 | FBS-26-0025 | PASS | KEL\*02/KEL\*02 | JK\*02/JK\*02 | FY\*02/FY\*02 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01 | CcEe | NEG | POS | NEG | POS | NEG | POS |
| RT26-01 | B04 | FBS-26-0026 | PASS | KEL\*02/KEL\*02 | JK\*02/JK\*02 | FY\*02N.01/FY\*02N.01 | GYPB\*03/GYPB\*03 | RHD\*01/RHD\*01N.01 | ccee | NEG | POS | NEG | POS | NEG | NEG |
| RT26-01 | C04 | FBS-26-0027 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*01 | FY\*01/FY\*01 | GYPB\*03/GYPB\*04 | RHD\*01/RHD\*01 | CCee | NEG | POS | POS | NEG | POS | NEG |
| RT26-01 | D04 | FBS-26-0028 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*01 | FY\*01/FY\*02 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01N.01 | Ccee | NEG | POS | POS | NEG | POS | POS |
| RT26-01 | E04 | FBS-26-0029 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*01/FY\*02 | GYPB\*03/GYPB\*04 | RHD\*01N.01/RHD\*01W.3 | Ccee | NEG | POS | POS | POS | POS | POS |
| RT26-01 | F04 | FBS-26-0030 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*01 | FY\*02/FY\*02 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01N.01 | CCEe | NEG | POS | POS | NEG | NEG | POS |
| RT26-01 | G04 | FBS-26-0031 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*01 | FY\*01/FY\*01 | GYPB\*03/GYPB\*04 | RHD\*01/RHD\*01N.01 | ccEe | NEG | POS | POS | NEG | POS | NEG |
| RT26-01 | H04 | FBS-26-0032 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*01/FY\*01 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01 | CcEe | NEG | POS | POS | POS | POS | NEG |
| RT26-01 | A05 | FBS-26-0033 | PASS | KEL\*02/KEL\*02 | JK\*02/JK\*02 | FY\*01/FY\*01 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01 | CcEe | NEG | POS | NEG | POS | POS | NEG |
| RT26-01 | B05 | FBS-26-0034 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*01/FY\*02 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01N.01 | CCee | NEG | POS | POS | POS | POS | POS |
| RT26-01 | C05 | FBS-26-0035 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*01/FY\*02 | GYPB\*03/GYPB\*04 | RHD\*01/RHD\*01N.01 | Ccee | NEG | POS | POS | POS | POS | POS |
| RT26-01 | D05 | FBS-26-0036 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*01/FY\*01 | GYPB\*04/GYPB\*04 | RHD\*01N.01/RHD\*01N.01 | ccee | NEG | POS | POS | POS | POS | NEG |
| RT26-01 | E05 | FBS-26-0037 | PASS | KEL\*02/KEL\*02 | JK\*02/JK\*02 | FY\*01/FY\*01 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01 | CCee | NEG | POS | NEG | POS | POS | NEG |
| RT26-01 | F05 | FBS-26-0038 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*01 | FY\*02/FY\*02 | GYPB\*04/GYPB\*04 | RHD\*01N.01/RHD\*01N.01 | Ccee | NEG | POS | POS | NEG | NEG | POS |
| RT26-01 | G05 | FBS-26-0039 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*01/FY\*02 | GYPB\*03/GYPB\*04 | RHD\*01N.01/RHD\*01N.01 | ccee | NEG | POS | POS | POS | POS | POS |
| RT26-01 | H05 | FBS-26-0040 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*01/FY\*02 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01 | CCee | NEG | POS | POS | POS | POS | POS |
| RT26-01 | A06 | FBS-26-0041 | PASS | KEL\*02/KEL\*02 | JK\*02/JK\*02 | FY\*01/FY\*01 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01 | CcEe | NEG | POS | NEG | POS | POS | NEG |
| RT26-01 | B06 | FBS-26-0042 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*01/FY\*02 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01N.01 | Ccee | NEG | POS | POS | POS | POS | POS |
| RT26-01 | C06 | FBS-26-0043 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*01 | FY\*01/FY\*01 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01N.01 | Ccee | NEG | POS | POS | NEG | POS | NEG |
| RT26-01 | D06 | FBS-26-0044 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*01 | FY\*01/FY\*01 | GYPB\*04/GYPB\*04 | RHD\*01EL.01/RHD\*01N.01 | Ccee | NEG | POS | POS | NEG | POS | NEG |
| RT26-01 | E06 | FBS-26-0045 | PASS | KEL\*02/KEL\*02 | JK\*02/JK\*02 | FY\*01/FY\*02 | GYPB\*03/GYPB\*04 | RHD\*01/RHD\*01 | CcEe | NEG | POS | NEG | POS | POS | POS |
| RT26-01 | F06 | FBS-26-0046 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*02/FY\*02N.01 | GYPB\*03N.04/GYPB\*04 | RHD\*01/RHD\*01 | ccee | NEG | POS | POS | POS | NEG | POS |
| RT26-01 | G06 | FBS-26-0047 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*01 | FY\*01/FY\*01 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01 | CCee | NEG | POS | POS | NEG | POS | NEG |
| RT26-01 | H06 | FBS-26-0048 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*02N.01/FY\*02N.01 | GYPB\*04/GYPB\*04 | RHD\*01N.01/RHD\*01N.01 | ccee | NEG | POS | POS | POS | NEG | NEG |
| RT26-01 | A07 | FBS-26-0049 | PASS | KEL\*02/KEL\*02 | JK\*02/JK\*02 | FY\*02/FY\*02 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01 | CCee | NEG | POS | NEG | POS | NEG | POS |
| RT26-01 | B07 | FBS-26-0050 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*01 | FY\*02N.01/FY\*02N.01 | GYPB\*03/GYPB\*04 | RHD\*01/RHD\*01 | ccee | NEG | POS | POS | NEG | NEG | NEG |
| RT26-01 | C07 | FBS-26-0051 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*01/FY\*01 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01 | CCee | NEG | POS | POS | POS | POS | NEG |
| RT26-01 | D07 | FBS-26-0052 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*01/FY\*01 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01 | ccEE | NEG | POS | POS | POS | POS | NEG |
| RT26-01 | E07 | FBS-26-0053 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*01/FY\*02 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01 | CCee | NEG | POS | POS | POS | POS | POS |
| RT26-01 | F07 | FBS-26-0054 | PASS | KEL\*01/KEL\*02 | JK\*01/JK\*01 | FY\*01/FY\*02 | GYPB\*03/GYPB\*04 | RHD\*01/RHD\*01N.01 | Ccee | POS | POS | POS | NEG | POS | POS |
| RT26-01 | G07 | FBS-26-0055 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*01/FY\*01 | GYPB\*04/GYPB\*04 | RHD\*01EL.01/RHD\*01N.01 | CCee | NEG | POS | POS | POS | POS | NEG |
| RT26-01 | H07 | FBS-26-0056 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*02/FY\*02N.01 | GYPB\*03/GYPB\*04 | RHD\*01/RHD\*01 | CCee | NEG | POS | POS | POS | NEG | POS |
| RT26-01 | A08 | FBS-26-0057 | PASS | KEL\*02/KEL\*02 | JK\*01/JK\*02 | FY\*01/FY\*01 | GYPB\*04/GYPB\*04 | RHD\*01/RHD\*01 | CcEe | NEG | POS | POS | POS | POS | NEG |
| RT26-01 | B08 | FBS-26-0058 | PASS | KEL\*02/KEL\*02 | JK\*02/JK\*02 | FY\*02/FY\*02 | GYPB\*03/GYPB\*04 | RHD\*01/RHD\*01 | CCee | NEG | POS | NEG | POS | NEG | POS |

… (586 more rows and more columns in the original file)

## sample\_manifest.xlsx

[Open the file](inputs/sample_manifest.xlsx) · Excel workbook, 41 KB

**Sheet: Panel**

| Farallon Blood Services – Immunohematology Reference Laboratory |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| VP-2026-011 validation panel, sample manifest. Frozen 27 Feb 2026 (M. Lynch) |   |   |   |   |   |   |   |   |   |   |   |   |
| sample\_id | donor\_sample | use | replicate | repository\_id | collection\_date | collection\_site | self\_reported\_ancestry | abo | prior\_molecular\_result | panel\_lot | library\_plate | well |
| FBS-26-0001 | FBS-26-0001 | accuracy | 1 |   | 2025-12-25 | Fremont | European | A |   | PL-2511 | RT26-01 | A01 |
| FBS-26-0002 | FBS-26-0002 | accuracy | 1 |   | 2025-11-25 | Mobile unit 7 | East or Southeast Asian | O |   | PL-2511 | RT26-01 | B01 |
| FBS-26-0003 | FBS-26-0003 | accuracy | 1 |   | 2025-12-03 | Fremont | Hispanic / Latino | A |   | PL-2511 | RT26-01 | C01 |
| FBS-26-0004 | FBS-26-0004 | accuracy | 1 | FR23-038 | 2023-08-19 | Sacramento | Hispanic / Latino | A |   | PL-2511 | RT26-01 | D01 |
| FBS-26-0005 | FBS-26-0005 | accuracy | 1 |   | 2025-11-03 | Oakland | European | O |   | PL-2511 | RT26-01 | E01 |
| FBS-26-0006 | FBS-26-0006 | accuracy | 1 | FR21-119 | 2021-04-22 | Sacramento | European | O |   | PL-2511 | RT26-01 | F01 |
| FBS-26-0007 | FBS-26-0007 | accuracy | 1 | FR23-053 | 2023-09-05 | Oakland | European | A | RHD-CE(2-9)-D hybrid, MLPA | PL-2511 | RT26-01 | G01 |
| FBS-26-0008 | FBS-26-0008 | accuracy | 1 | FR23-057 | 2023-04-18 | San Jose | African American / Black | A | RHD pseudogene (37-bp dup), Sanger | PL-2511 | RT26-01 | H01 |
| FBS-26-0009 | FBS-26-0009 | accuracy | 1 | FR23-074 | 2023-01-17 | Sacramento | South Asian | O |   | PL-2511 | RT26-01 | A02 |
| FBS-26-0010 | FBS-26-0010 | accuracy | 1 |   | 2025-12-27 | Oakland | European | O |   | PL-2511 | RT26-01 | B02 |
| FBS-26-0011 | FBS-26-0011 | accuracy | 1 |   | 2026-02-02 | Sacramento | African American / Black | O |   | PL-2511 | RT26-01 | C02 |
| FBS-26-0012 | FBS-26-0012 | accuracy | 1 |   | 2025-12-14 | San Francisco – Masonic | European | B |   | PL-2511 | RT26-01 | D02 |
| FBS-26-0013 | FBS-26-0013 | accuracy | 1 |   | 2025-12-18 | San Francisco – Masonic | African American / Black | O |   | PL-2511 | RT26-01 | E02 |
| FBS-26-0014 | FBS-26-0014 | accuracy | 1 | FR21-044 | 2021-09-11 | San Francisco – Masonic | South Asian | O |   | PL-2511 | RT26-01 | F02 |
| FBS-26-0015 | FBS-26-0015 | accuracy | 1 |   | 2025-11-04 | Mobile unit 4 | South Asian | O |   | PL-2511 | RT26-01 | G02 |
| FBS-26-0016 | FBS-26-0016 | accuracy | 1 | FR23-049 | 2023-05-22 | Fremont | East or Southeast Asian | A |   | PL-2511 | RT26-01 | H02 |
| FBS-26-0017 | FBS-26-0017 | accuracy | 1 |   | 2025-12-28 | Sacramento | African American / Black | O |   | PL-2511 | RT26-01 | A03 |
| FBS-26-0018 | FBS-26-0018 | accuracy | 1 |   | 2025-12-29 | Sacramento | European | O |   | PL-2511 | RT26-01 | B03 |
| FBS-26-0019 | FBS-26-0019 | accuracy | 1 |   | 2026-01-03 | Mobile unit 4 | European | A |   | PL-2511 | RT26-01 | C03 |
| FBS-26-0020 | FBS-26-0020 | accuracy | 1 |   | 2026-02-19 | Oakland | European | O |   | PL-2511 | RT26-01 | D03 |
| FBS-26-0021 | FBS-26-0021 | accuracy | 1 |   | 2025-11-19 | Oakland | European | O |   | PL-2511 | RT26-01 | E03 |
| FBS-26-0022 | FBS-26-0022 | accuracy | 1 | FR23-068 | 2023-10-08 | Mobile unit 7 | European | A |   | PL-2511 | RT26-01 | F03 |
| FBS-26-0023 | FBS-26-0023 | accuracy | 1 |   | 2025-12-10 | San Mateo | European | A |   | PL-2511 | RT26-01 | G03 |
| FBS-26-0024 | FBS-26-0024 | accuracy | 1 |   | 2025-11-11 | Fremont | European | O |   | PL-2511 | RT26-01 | H03 |
| FBS-26-0025 | FBS-26-0025 | accuracy | 1 |   | 2026-01-11 | Fremont | European | AB |   | PL-2511 | RT26-01 | A04 |
| FBS-26-0026 | FBS-26-0026 | accuracy | 1 | FR21-086 | 2021-01-16 | San Mateo | African American / Black | O |   | PL-2511 | RT26-01 | B04 |
| FBS-26-0027 | FBS-26-0027 | accuracy | 1 |   | 2025-11-12 | Mobile unit 4 | East or Southeast Asian | O |   | PL-2511 | RT26-01 | C04 |
| FBS-26-0028 | FBS-26-0028 | accuracy | 1 |   | 2026-02-03 | Mobile unit 4 | European | AB |   | PL-2511 | RT26-01 | D04 |
| FBS-26-0029 | FBS-26-0029 | accuracy | 1 |   | 2025-12-19 | San Francisco – Masonic | European | O |   | PL-2511 | RT26-01 | E04 |
| FBS-26-0030 | FBS-26-0030 | accuracy | 1 |   | 2026-02-03 | Sacramento | European | AB |   | PL-2511 | RT26-01 | F04 |
| FBS-26-0031 | FBS-26-0031 | accuracy | 1 | FR23-073 | 2023-11-12 | San Francisco – Masonic | European | O |   | PL-2511 | RT26-01 | G04 |
| FBS-26-0032 | FBS-26-0032 | accuracy | 1 |   | 2025-11-23 | Mobile unit 4 | East or Southeast Asian | AB |   | PL-2511 | RT26-01 | H04 |
| FBS-26-0033 | FBS-26-0033 | accuracy | 1 | FR23-036 | 2023-04-11 | Oakland | East or Southeast Asian | O |   | PL-2511 | RT26-01 | A05 |
| FBS-26-0034 | FBS-26-0034 | accuracy | 1 | FR23-048 | 2023-09-08 | San Mateo | East or Southeast Asian | O |   | PL-2511 | RT26-01 | B05 |
| FBS-26-0035 | FBS-26-0035 | accuracy | 1 |   | 2026-01-16 | Sacramento | European | O |   | PL-2511 | RT26-01 | C05 |
| FBS-26-0036 | FBS-26-0036 | accuracy | 1 |   | 2026-01-12 | San Jose | European | B |   | PL-2511 | RT26-01 | D05 |
| FBS-26-0037 | FBS-26-0037 | accuracy | 1 |   | 2025-12-26 | Mobile unit 4 | East or Southeast Asian | O |   | PL-2511 | RT26-01 | E05 |
| FBS-26-0038 | FBS-26-0038 | accuracy | 1 |   | 2025-12-20 | Oakland | European | O |   | PL-2511 | RT26-01 | F05 |
| FBS-26-0039 | FBS-26-0039 | accuracy | 1 |   | 2026-01-01 | Fremont | European | O |   | PL-2511 | RT26-01 | G05 |
| FBS-26-0040 | FBS-26-0040 | accuracy | 1 | FR24-075 | 2024-06-27 | San Jose | Hispanic / Latino | O |   | PL-2511 | RT26-01 | H05 |
| FBS-26-0041 | FBS-26-0041 | accuracy | 1 |   | 2025-11-10 | Mobile unit 7 | East or Southeast Asian | O |   | PL-2511 | RT26-01 | A06 |
| FBS-26-0042 | FBS-26-0042 | accuracy | 1 |   | 2025-12-06 | Mobile unit 7 | Hispanic / Latino | B |   | PL-2511 | RT26-01 | B06 |
| FBS-26-0043 | FBS-26-0043 | accuracy | 1 |   | 2025-12-26 | San Mateo | European | B |   | PL-2511 | RT26-01 | C06 |
| FBS-26-0044 | FBS-26-0044 | accuracy | 1 |   | 2026-02-09 | San Mateo | East or Southeast Asian | A |   | PL-2511 | RT26-01 | D06 |
| FBS-26-0045 | FBS-26-0045 | accuracy | 1 |   | 2026-01-03 | Sacramento | Hispanic / Latino | B |   | PL-2511 | RT26-01 | E06 |
| FBS-26-0046 | FBS-26-0046 | accuracy | 1 | FR23-019 | 2023-05-30 | Fremont | African American / Black | A | GYPB\*P2 (S silenced), Sanger | PL-2511 | RT26-01 | F06 |
| FBS-26-0047 | FBS-26-0047 | accuracy | 1 |   | 2026-01-25 | San Mateo | East or Southeast Asian | A |   | PL-2511 | RT26-01 | G06 |
| FBS-26-0048 | FBS-26-0048 | accuracy + precision | 1 | FR24-040 | 2024-10-09 | Fremont | Hispanic / Latino | A |   | PL-2511 | RT26-01 | H06 |
| FBS-26-0049 | FBS-26-0049 | accuracy | 1 | FR23-011 | 2023-09-30 | Mobile unit 4 | European | B |   | PL-2511 | RT26-01 | A07 |
| FBS-26-0050 | FBS-26-0050 | accuracy | 1 | FR24-024 | 2024-03-01 | Oakland | African American / Black | O |   | PL-2511 | RT26-01 | B07 |
| FBS-26-0051 | FBS-26-0051 | accuracy | 1 | FR24-018 | 2024-08-10 | Oakland | East or Southeast Asian | O |   | PL-2511 | RT26-01 | C07 |
| FBS-26-0052 | FBS-26-0052 | accuracy | 1 |   | 2025-12-22 | Sacramento | Hispanic / Latino | O |   | PL-2511 | RT26-01 | D07 |
| FBS-26-0053 | FBS-26-0053 | accuracy | 1 | FR21-050 | 2021-11-08 | Mobile unit 4 | European | O |   | PL-2511 | RT26-01 | E07 |
| FBS-26-0054 | FBS-26-0054 | accuracy | 1 | FR23-086 | 2023-04-23 | Mobile unit 7 | European | O |   | PL-2511 | RT26-01 | F07 |
| FBS-26-0055 | FBS-26-0055 | accuracy | 1 |   | 2026-01-17 | San Mateo | East or Southeast Asian | B |   | PL-2511 | RT26-01 | G07 |
| FBS-26-0056 | FBS-26-0056 | accuracy | 1 | FR23-041 | 2023-09-25 | Oakland | Hispanic / Latino | O |   | PL-2511 | RT26-01 | H07 |
| FBS-26-0057 | FBS-26-0057 | accuracy | 1 | FR21-127 | 2021-07-03 | Mobile unit 7 | East or Southeast Asian | A |   | PL-2511 | RT26-01 | A08 |

… (587 more rows in the original file)

**Sheet: Field notes**

| Field | Meaning |
|---|---|
| use | accuracy = compared with serology; precision = replicate library, not compared with serology |
| repository\_id | Archive number where the sample came from a frozen repository series (FR21, FR23, FR24). Blank = prospective donor, Nov 2025 – Feb 2026 |
| self\_reported\_ancestry | As given on the donor questionnaire |
| prior\_molecular\_result | Earlier result on file, where the repository sample had been characterised by a second molecular method |
| panel\_lot | Amplicon panel lot |

## serology\_reference.csv

[Open the file](inputs/serology_reference.csv) · CSV table, 41 KB

| sample\_id | test\_date | tech | D\_IS | D\_IAT | C | c | E | e | K | k | Fya | Fyb | Jka | Jkb | S |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FBS-26-0001 | 2026-01-01 | JB | 4+ | NT | 4+ | 0 | 0 | 3+ | 0 | 3+ | 0 | 4+ | 3+ | 0 | 4+ |
| FBS-26-0002 | 2025-11-28 | JB | 4+ | NT | 4+ | 0 | 0 | 3+ | 0 | 4+ | 4+ | 0 | 0 | 4+ | 0 |
| FBS-26-0003 | 2025-12-10 | JB | 4+ | NT | 3+ | 4+ | 0 | 4+ | 0 | 4+ | 4+ | 0 | 4+ | 3+ | 0 |
| FBS-26-0004 | 2023-08-24 | DS | 4+ | NT | 4+ | 0 | 0 | 3+ | 0 | 3+ | 4+ | 0 | 0 | 3+ | 0 |
| FBS-26-0005 | 2025-11-05 | TM | 4+ | NT | 4+ | 0 | 0 | 4+ | 0 | 4+ | 0 | 4+ | 0 | 4+ | 3+ |
| FBS-26-0006 | 2021-04-24 | TM | 4+ | NT | 0 | 4+ | 4+ | 0 | 0 | 4+ | 4+ | 4+ | 3+ | 4+ | 4+ |
| FBS-26-0007 | 2023-09-06 | RQ | 0 | 0 | 4+ | 4+ | 0 | 4+ | 0 | 3+ | 4+ | 4+ | 4+ | 3+ | 0 |
| FBS-26-0008 | 2023-04-19 | RQ | 0 | 0 | 0 | 4+ | 0 | 4+ | 0 | 4+ | 0 | 0 | 4+ | 0 | 0 |
| FBS-26-0009 | 2023-01-23 | HV | 4+ | NT | 4+ | 4+ | 3+ | 3+ | 0 | 4+ | 3+ | 4+ | 4+ | 0 | 4+ |
| FBS-26-0010 | 2025-12-30 | DS | 4+ | NT | 4+ | 4+ | 3+ | 4+ | 0 | 4+ | 4+ | 0 | 0 | 4+ | 3+ |
| FBS-26-0011 | 2026-02-05 | RQ | 4+ | NT | 4+ | 4+ | 0 | 4+ | 0 | 3+ | 0 | 4+ | 3+ | 0 | 4+ |
| FBS-26-0012 | 2025-12-19 | JB | 0 | 0 | 0 | 4+ | 0 | 3+ | 0 | 4+ | 4+ | 0 | 3+ | 4+ | 4+ |
| FBS-26-0013 | 2025-12-26 | RQ | 4+ | NT | 0 | 4+ | 3+ | 4+ | 0 | 4+ | 0 | 0 | 4+ | 0 | 4+ |
| FBS-26-0014 | 2021-09-12 | TM | 4+ | NT | 4+ | 0 | 0 | 4+ | 0 | 3+ | 4+ | 0 | 0 | 4+ | 0 |
| FBS-26-0015 | 2025-11-11 | DS | 4+ | NT | 0 | 4+ | 4+ | 4+ | 0 | 4+ | 4+ | 0 | 3+ | 0 | 0 |
| FBS-26-0016 | 2023-05-26 | JB | 4+ | NT | 4+ | 0 | 0 | 4+ | 0 | 4+ | 4+ | 0 | 3+ | 0 | 0 |
| FBS-26-0017 | 2026-01-01 | RQ | 4+ | NT | 0 | 3+ | 0 | 3+ | 0 | 3+ | 0 | 4+ | 4+ | 4+ | 3+ |
| FBS-26-0018 | 2025-12-30 | JB | 4+ | NT | 4+ | 4+ | 0 | 3+ | 0 | 4+ | 4+ | 0 | 3+ | 4+ | 0 |
| FBS-26-0019 | 2026-01-07 | TM | 4+ | NT | 4+ | 0 | 0 | 4+ | 0 | 4+ | 4+ | 4+ | 4+ | 3+ | 3+ |
| FBS-26-0020 | 2026-02-27 | JB | 4+ | NT | 4+ | 4+ | 0 | 4+ | 0 | 3+ | 4+ | 0 | 4+ | 0 | 4+ |
| FBS-26-0021 | 2025-11-26 | RQ | 4+ | NT | 3+ | 3+ | 0 | 3+ | 0 | 4+ | 0 | 4+ | 3+ | 3+ | 0 |
| FBS-26-0022 | 2023-10-09 | HV | 4+ | NT | 4+ | 3+ | 0 | 4+ | 0 | 4+ | 4+ | 0 | 3+ | 0 | 0 |
| FBS-26-0023 | 2025-12-18 | RQ | 0 | 0 | 4+ | 4+ | 0 | 4+ | 4+ | 4+ | 0 | 4+ | 3+ | 3+ | 4+ |
| FBS-26-0024 | 2025-11-13 | HV | w+ | 3+ | 4+ | 4+ | 0 | 3+ | 0 | 3+ | 4+ | 4+ | 0 | 4+ | 0 |
| FBS-26-0025 | 2026-01-19 | HV | 4+ | NT | 4+ | 3+ | 4+ | 4+ | 0 | 4+ | 0 | 3+ | 0 | 4+ | 0 |
| FBS-26-0026 | 2021-01-22 | RQ | 4+ | NT | 0 | 4+ | 0 | 4+ | 0 | 4+ | 0 | 0 | 0 | 3+ | 3+ |
| FBS-26-0027 | 2025-11-14 | HV | 4+ | NT | 4+ | 0 | 0 | 4+ | 0 | 4+ | 4+ | 0 | 3+ | 0 | 4+ |
| FBS-26-0028 | 2026-02-09 | HV | 4+ | NT | 4+ | 4+ | 0 | 4+ | 0 | 3+ | 3+ | 4+ | 4+ | 0 | 0 |
| FBS-26-0029 | 2025-12-22 | JB | 1+ | 3+ | 4+ | 4+ | 0 | 4+ | 0 | 4+ | 4+ | 3+ | 4+ | 4+ | 4+ |
| FBS-26-0030 | 2026-02-07 | JB | 4+ | NT | 4+ | 3+ | 4+ | 4+ | 0 | 4+ | 0 | 4+ | 4+ | 0 | 0 |
| FBS-26-0031 | 2023-11-19 | HV | 4+ | NT | 0 | 3+ | 3+ | 4+ | 0 | 3+ | 4+ | 0 | 4+ | 0 | 4+ |
| FBS-26-0032 | 2025-11-29 | JB | 4+ | NT | 3+ | 3+ | 4+ | 4+ | 0 | 4+ | 4+ | 0 | 3+ | 4+ | 0 |
| FBS-26-0033 | 2023-04-16 | TM | 4+ | NT | 3+ | 4+ | 4+ | 3+ | 0 | 4+ | 4+ | 0 | 0 | 4+ | 0 |
| FBS-26-0034 | 2023-09-11 | TM | 4+ | NT | 3+ | 0 | 0 | 3+ | 0 | 4+ | 4+ | 4+ | 3+ | 4+ | 0 |
| FBS-26-0035 | 2026-01-18 | HV | 4+ | NT | 4+ | 4+ | 0 | 4+ | 0 | 3+ | 4+ | 4+ | 4+ | 4+ | 3+ |
| FBS-26-0036 | 2026-01-16 | TM | 0 | 0 | 0 | 4+ | 0 | 4+ | 0 | 4+ | 3+ | 0 | 3+ | 4+ | 0 |
| FBS-26-0037 | 2025-12-28 | HV | 4+ | NT | 4+ | 0 | 0 | 4+ | 0 | 4+ | 4+ | 0 | 0 | 4+ | 0 |
| FBS-26-0038 | 2025-12-28 | TM | 0 | 0 | 4+ | 4+ | 0 | 4+ | 0 | 4+ | 0 | 4+ | 4+ | 0 | 0 |
| FBS-26-0039 | 2026-01-02 | JB | 0 | 0 | 0 | 3+ | 0 | 3+ | 0 | 3+ | 4+ | 3+ | 3+ | 4+ | 4+ |
| FBS-26-0040 | 2024-07-04 | TM | 4+ | NT | 4+ | 0 | 0 | 4+ | 0 | 4+ | 4+ | 3+ | 4+ | 4+ | 0 |
| FBS-26-0041 | 2025-11-13 | DS | 4+ | NT | 4+ | 4+ | 4+ | 4+ | 0 | 4+ | 4+ | 0 | 0 | 3+ | 0 |
| FBS-26-0042 | 2025-12-07 | RQ | 4+ | NT | 4+ | 4+ | 0 | 4+ | 0 | 4+ | 4+ | NT | 4+ | 3+ | 0 |
| FBS-26-0043 | 2026-01-03 | JB | 4+ | NT | 4+ | 4+ | 0 | 3+ | 0 | 3+ | 0 | 4+ | 4+ | 0 | 0 |
| FBS-26-0044 | 2026-02-12 | HV | 0 | 0 | 4+ | 4+ | 0 | 4+ | 0 | 3+ | 4+ | 0 | 4+ | 0 | 0 |
| FBS-26-0045 | 2026-01-08 | TM | 4+ | NT | 4+ | 4+ | 3+ | 4+ | 0 | 4+ | 3+ | 3+ | 0 | 4+ | 3+ |
| FBS-26-0046 | 2023-06-04 | HV | 4+ | NT | 0 | 4+ | 0 | 4+ | 0 | 3+ | 0 | 4+ | 4+ | 3+ | 0 |
| FBS-26-0047 | 2026-02-02 | DS | 4+ | NT | 3+ | 0 | 0 | 4+ | 0 | 4+ | 4+ | 0 | 3+ | 4+ | 0 |
| FBS-26-0048 | 2024-10-11 | JB | 0 | 0 | 0 | 4+ | 0 | 4+ | 0 | 4+ | 0 | 0 | 4+ | 4+ | 0 |
| FBS-26-0049 | 2023-10-04 | DS | 4+ | NT | 4+ | 0 | 0 | 4+ | 0 | 4+ | 0 | 4+ | 0 | 4+ | 0 |
| FBS-26-0050 | 2024-03-08 | JB | 4+ | NT | 0 | 4+ | 0 | 4+ | 0 | 3+ | 0 | 0 | 4+ | 0 | 4+ |
| FBS-26-0051 | 2024-08-11 | RQ | 4+ | NT | 4+ | 0 | 0 | 3+ | 0 | 4+ | 4+ | 0 | 4+ | 4+ | 0 |
| FBS-26-0052 | 2025-12-30 | HV | 4+ | NT | 0 | 4+ | 4+ | 0 | 0 | 4+ | 3+ | 0 | 4+ | 4+ | 0 |
| FBS-26-0053 | 2021-11-10 | RQ | 4+ | NT | 3+ | 0 | 0 | 4+ | 0 | 3+ | 4+ | 4+ | 4+ | 3+ | 0 |
| FBS-26-0054 | 2023-05-01 | JB | 4+ | NT | 4+ | 3+ | 0 | 3+ | 3+ | 3+ | 3+ | 3+ | 4+ | 0 | 4+ |
| FBS-26-0055 | 2026-01-19 | RQ | 0 | 0 | 4+ | 0 | 0 | 3+ | 0 | 4+ | 3+ | 0 | 3+ | 3+ | 0 |
| FBS-26-0056 | 2023-10-01 | HV | 4+ | NT | 4+ | 0 | 0 | 3+ | 0 | 4+ | 0 | 4+ | 4+ | 4+ | 4+ |
| FBS-26-0057 | 2021-07-06 | JB | 4+ | NT | 4+ | 3+ | 4+ | 4+ | 0 | 4+ | 4+ | 0 | 3+ | 3+ | 0 |
| FBS-26-0058 | 2025-12-25 | RQ | 4+ | NT | 4+ | 0 | 0 | 3+ | 0 | 4+ | 0 | 4+ | 0 | 4+ | 3+ |
| FBS-26-0059 | 2026-01-31 | HV | 4+ | NT | 3+ | 0 | 0 | 4+ | 0 | 3+ | 4+ | 0 | 4+ | 3+ | 0 |

… (561 more rows and more columns in the original file)

## site\_evidence.csv

[Open the file](inputs/site_evidence.csv) · CSV table, 537 KB

| sample\_id | site | change | depth | ref\_reads | alt\_reads | gt\_run\_A | gt\_run\_B | gt\_run\_C |
|---|---|---|---|---|---|---|---|---|
| FBS-26-0001 | RHD\_8 | c.8C&gt;G | 155 | 155 | 0 | 0/0 | 0/0 | 0/0 |
| FBS-26-0001 | RHD\_602 | c.602C&gt;G | 155 | 155 | 0 | 0/0 | 0/0 | 0/0 |
| FBS-26-0001 | RHD\_809 | c.809T&gt;G | 301 | 301 | 0 | 0/0 | 0/0 | 0/0 |
| FBS-26-0001 | RHD\_1025 | c.1025T&gt;C | 171 | 171 | 0 | 0/0 | 0/0 | 0/0 |
| FBS-26-0001 | RHD\_1154 | c.1154G&gt;C | 162 | 162 | 0 | 0/0 | 0/0 | 0/0 |
| FBS-26-0001 | RHD\_1227 | c.1227G&gt;A | 144 | 144 | 0 | 0/0 | 0/0 | 0/0 |
| FBS-26-0001 | RHD\_ins37 | exon 4 37-bp dup | 146 | 146 | 0 | . | 0/0 | 0/0 |
| FBS-26-0001 | RHCE\_Cc | c / C (intron 2 109-bp ins) | 233 | 0 | 233 | 1/1 | 1/1 | 1/1 |
| FBS-26-0001 | RHCE\_676 | c.676G&gt;C | 153 | 153 | 0 | 0/0 | 0/0 | 0/0 |
| FBS-26-0001 | KEL\_578 | c.578C&gt;T | 222 | 221 | 1 | 0/0 | 0/0 | 0/0 |
| FBS-26-0001 | ACKR1\_-67 | c.-67T&gt;C | 219 | 219 | 0 | 0/0 | 0/0 | 0/0 |
| FBS-26-0001 | ACKR1\_125 | c.125G&gt;A | 206 | 0 | 206 | 1/1 | 1/1 | 1/1 |
| FBS-26-0001 | ACKR1\_265 | c.265C&gt;T | 163 | 163 | 0 | 0/0 | 0/0 | 0/0 |
| FBS-26-0001 | SLC14A1\_838 | c.838G&gt;A | 188 | 188 | 0 | 0/0 | 0/0 | 0/0 |
| FBS-26-0001 | GYPB\_143 | c.143C&gt;T | 147 | 78 | 69 | 0/1 | 0/1 | 0/1 |
| FBS-26-0001 | GYPB\_IVS5+5 | c.270+5G&gt;T | 156 | 155 | 1 | 0/0 | 0/0 | 0/0 |
| FBS-26-0002 | RHD\_8 | c.8C&gt;G | 193 | 193 | 0 | 0/0 | 0/0 | 0/0 |
| FBS-26-0002 | RHD\_602 | c.602C&gt;G | 163 | 163 | 0 | 0/0 | 0/0 | 0/0 |
| FBS-26-0002 | RHD\_809 | c.809T&gt;G | 225 | 225 | 0 | 0/0 | 0/0 | 0/0 |
| FBS-26-0002 | RHD\_1025 | c.1025T&gt;C | 172 | 172 | 0 | 0/0 | 0/0 | 0/0 |
| FBS-26-0002 | RHD\_1154 | c.1154G&gt;C | 156 | 156 | 0 | 0/0 | 0/0 | 0/0 |
| FBS-26-0002 | RHD\_1227 | c.1227G&gt;A | 162 | 162 | 0 | 0/0 | 0/0 | 0/0 |
| FBS-26-0002 | RHD\_ins37 | exon 4 37-bp dup | 258 | 258 | 0 | . | 0/0 | 0/0 |
| FBS-26-0002 | RHCE\_Cc | c / C (intron 2 109-bp ins) | 117 | 0 | 117 | 1/1 | 1/1 | 1/1 |
| FBS-26-0002 | RHCE\_676 | c.676G&gt;C | 101 | 101 | 0 | 0/0 | 0/0 | 0/0 |
| FBS-26-0002 | KEL\_578 | c.578C&gt;T | 188 | 188 | 0 | 0/0 | 0/0 | 0/0 |
| FBS-26-0002 | ACKR1\_-67 | c.-67T&gt;C | 238 | 238 | 0 | 0/0 | 0/0 | 0/0 |
| FBS-26-0002 | ACKR1\_125 | c.125G&gt;A | 105 | 105 | 0 | 0/0 | 0/0 | 0/0 |
| FBS-26-0002 | ACKR1\_265 | c.265C&gt;T | 177 | 177 | 0 | 0/0 | 0/0 | 0/0 |
| FBS-26-0002 | SLC14A1\_838 | c.838G&gt;A | 117 | 1 | 116 | 1/1 | 1/1 | 1/1 |
| FBS-26-0002 | GYPB\_143 | c.143C&gt;T | 111 | 111 | 0 | 0/0 | 0/0 | 0/0 |
| FBS-26-0002 | GYPB\_IVS5+5 | c.270+5G&gt;T | 149 | 149 | 0 | 0/0 | 0/0 | 0/0 |
| FBS-26-0003 | RHD\_8 | c.8C&gt;G | 156 | 156 | 0 | 0/0 | 0/0 | 0/0 |
| FBS-26-0003 | RHD\_602 | c.602C&gt;G | 30 | 30 | 0 | 0/0 | 0/0 | 0/0 |
| FBS-26-0003 | RHD\_809 | c.809T&gt;G | 76 | 76 | 0 | 0/0 | 0/0 | 0/0 |
| FBS-26-0003 | RHD\_1025 | c.1025T&gt;C | 85 | 85 | 0 | 0/0 | 0/0 | 0/0 |
| FBS-26-0003 | RHD\_1154 | c.1154G&gt;C | 78 | 78 | 0 | 0/0 | 0/0 | 0/0 |
| FBS-26-0003 | RHD\_1227 | c.1227G&gt;A | 92 | 92 | 0 | 0/0 | 0/0 | 0/0 |
| FBS-26-0003 | RHD\_ins37 | exon 4 37-bp dup | 71 | 71 | 0 | . | 0/0 | 0/0 |
| FBS-26-0003 | RHCE\_Cc | c / C (intron 2 109-bp ins) | 261 | 136 | 125 | 0/1 | 0/1 | 0/1 |
| FBS-26-0003 | RHCE\_676 | c.676G&gt;C | 187 | 187 | 0 | 0/0 | 0/0 | 0/0 |
| FBS-26-0003 | KEL\_578 | c.578C&gt;T | 148 | 148 | 0 | 0/0 | 0/0 | 0/0 |
| FBS-26-0003 | ACKR1\_-67 | c.-67T&gt;C | 217 | 215 | 2 | 0/0 | 0/0 | 0/0 |
| FBS-26-0003 | ACKR1\_125 | c.125G&gt;A | 122 | 122 | 0 | 0/0 | 0/0 | 0/0 |
| FBS-26-0003 | ACKR1\_265 | c.265C&gt;T | 180 | 180 | 0 | 0/0 | 0/0 | 0/0 |
| FBS-26-0003 | SLC14A1\_838 | c.838G&gt;A | 175 | 85 | 90 | 0/1 | 0/1 | 0/1 |
| FBS-26-0003 | GYPB\_143 | c.143C&gt;T | 63 | 63 | 0 | 0/0 | 0/0 | 0/0 |
| FBS-26-0003 | GYPB\_IVS5+5 | c.270+5G&gt;T | 130 | 130 | 0 | 0/0 | 0/0 | 0/0 |
| FBS-26-0004 | RHD\_8 | c.8C&gt;G | 245 | 245 | 0 | 0/0 | 0/0 | 0/0 |
| FBS-26-0004 | RHD\_602 | c.602C&gt;G | 161 | 161 | 0 | 0/0 | 0/0 | 0/0 |
| FBS-26-0004 | RHD\_809 | c.809T&gt;G | 212 | 212 | 0 | 0/0 | 0/0 | 0/0 |
| FBS-26-0004 | RHD\_1025 | c.1025T&gt;C | 131 | 131 | 0 | 0/0 | 0/0 | 0/0 |
| FBS-26-0004 | RHD\_1154 | c.1154G&gt;C | 86 | 86 | 0 | 0/0 | 0/0 | 0/0 |
| FBS-26-0004 | RHD\_1227 | c.1227G&gt;A | 28 | 28 | 0 | 0/0 | 0/0 | 0/0 |
| FBS-26-0004 | RHD\_ins37 | exon 4 37-bp dup | 202 | 202 | 0 | . | 0/0 | 0/0 |
| FBS-26-0004 | RHCE\_Cc | c / C (intron 2 109-bp ins) | 202 | 0 | 202 | 1/1 | 1/1 | 1/1 |
| FBS-26-0004 | RHCE\_676 | c.676G&gt;C | 184 | 182 | 2 | 0/0 | 0/0 | 0/0 |
| FBS-26-0004 | KEL\_578 | c.578C&gt;T | 132 | 131 | 1 | 0/0 | 0/0 | 0/0 |
| FBS-26-0004 | ACKR1\_-67 | c.-67T&gt;C | 211 | 210 | 1 | 0/0 | 0/0 | 0/0 |

… (10,245 more rows in the original file)
