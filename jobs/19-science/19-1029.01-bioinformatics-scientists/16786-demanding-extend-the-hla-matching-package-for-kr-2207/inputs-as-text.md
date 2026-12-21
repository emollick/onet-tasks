# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## KR-2207\_data\_dictionary.xlsx

[Open the file](inputs/KR-2207_data_dictionary.xlsx) · Excel workbook, 8 KB

**Sheet: pair\_match**

| Column | Type | Allowed values | Definition |
|---|---|---|---|
| PAIR\_ID | text | KR22-nnnn | One row per pair in pairs.csv, in the same order |
| PATIENT\_ID | text |   |   |
| DONOR\_ID | text |   |   |
| M\_A | text | 0, 1, 2 or a range such as 1-2 | Positions matched at HLA-A: lowest and highest possible. Blank for HOLD. |
| M\_B | text | as M\_A | HLA-B |
| M\_C | text | as M\_A | HLA-C |
| M\_DRB1 | text | as M\_A | HLA-DRB1 |
| M\_DQB1 | text | as M\_A | HLA-DQB1 |
| MATCH10\_LO | integer | 0 to 10 | Lowest possible count out of ten. Blank for HOLD. |
| MATCH10\_HI | integer | 0 to 10 | Highest possible count out of ten. Blank for HOLD. |
| MM\_LOCUS | text | A, B, C, DRB1, DQB1 | Mismatched locus. M9 pairs only, otherwise blank. |
| MM\_DIR | text | GVH, HVG, BOTH | Direction of the mismatch. M9 pairs only, otherwise blank. |
| DPB1\_CLASS | text | MATCHED, PERMISSIVE, NONPERM\_GVH, NONPERM\_HVG, INDETERMINATE | INDETERMINATE when more than one class is possible or DPB1 was not typed. Filled for every pair except HOLD. |
| GROUP | text | M10\_DPM, M10\_DPP, M10\_DPN\_GVH, M10\_DPN\_HVG, M9, EXCL, PENDING, HOLD | Protocol section 6 |
| REPORTS | text | report numbers joined by ; | Reports that supplied the typings of record, patient then donor. For HOLD, the conflicting reports. |

**Sheet: retype\_list**

| Column | Type | Allowed values | Definition |
|---|---|---|---|
| LINE | integer | 1 to 32 |   |
| SAMPLE\_ID | text | BX-nnnnn | From dna\_inventory.csv |
| SUBJECT\_ID | text |   |   |
| PAIRS | text | pair numbers joined by ; | Pairs this sample helps to settle |
| REASON | text | free text, 80 characters or fewer | What is unresolved |

**Sheet: inputs**

| File | Column | Definition |
|---|---|---|
| typing\_reports.csv | report\_id | Laboratory report number. One row per locus reported. |
| typing\_reports.csv | subject\_id | KP = patient, KD = donor |
| typing\_reports.csv | lab | PVL, TDL, RCH, SEV. See LL-31. |
| typing\_reports.csv | stage | REG = registration; CT = confirmatory typing; RET = retrospective typing; FU = follow-up |
| typing\_reports.csv | specimen | As written on the report |
| typing\_reports.csv | collected | Date the specimen was taken |
| typing\_reports.csv | reported | Date the report was signed |
| typing\_reports.csv | locus | As written by the laboratory |
| typing\_reports.csv | typing | As written by the laboratory |
| pairs.csv | pair\_id | Numbers are not continuous. Pairs that did not meet the entry criteria were withdrawn. |
| pairs.csv | transplant\_date | Day 0 |
| pairs.csv | graft | PBSC = peripheral blood stem cells; BM = marrow |
| pairs.csv | disease | AML, ALL, MDS, CML, NHL, SAA |
| dna\_inventory.csv | sample\_id | Biorepository number |
| dna\_inventory.csv | material | DNA and its source |
| dna\_inventory.csv | collected | Date the source specimen was taken |
| dna\_inventory.csv | aliquots | Aliquots left at the count of 30 September 2026 |
| dna\_inventory.csv | freezer | Location |
| hla\_p\_groups.txt |   | P group extract issued with the protocol |
| dpb1\_tce\_groups.csv | tce\_group | 1, 2 or 3, three-group model |

## KR-2207\_protocol\_v2.1\_extract.docx

[Open the file](inputs/KR-2207_protocol_v2.1_extract.docx) · Word document, 39 KB

#### Protocol KR-2207: HLA mismatch, DPB1 and outcome after unrelated donor transplant

Extract: sections 1, 4, 5, 6, 7 and 8. The full protocol is held by the Protocol Office (Beverly Freeman, ext. 4417).

##### 1. Purpose

KR-2207 is a retrospective study of first allogeneic transplants from unrelated adult donors facilitated by the Registry between June 2006 and June 2023. It asks whether acute graft-versus-host disease, relapse and graft failure differ between fully matched pairs and pairs with a single HLA mismatch, and, among fully matched pairs, between classes of DPB1 mismatch. Results will be used in donor selection advice to transplant centers, so a pair placed in the wrong group is a worse outcome for the study than a pair left out.

##### 4. Data

4.1 HLA reports come from four laboratories over twenty-three years. They were exported from the Registry database as received, and no typing has been rewritten. All of a subject's reports are included: at recruitment, before transplant, from later retrospective typing, and at follow-up. Outcomes are held by Biostatistics and are not released to anyone assigning match groups.

4.2 A donor may have given to more than one patient. Each patient appears once.

4.3 Reporting conventions differ by laboratory and are set out in the laboratory liaison's note, revision 4.

##### 5. HLA matching

5.1 Matching is assessed at HLA-A, -B, -C, -DRB1 and -DQB1, giving a count out of ten. HLA-DPB1 is assessed separately. DRB3, DRB4 and DRB5 are not used.

5.2 Alleles are compared at the antigen recognition domain (ARD). Two alleles are the same for this study if they encode the same ARD protein sequence. The reference is the P group extract issued with this protocol.

5.3 At each locus the patient and donor each have two positions. The count is the largest number of patient positions (0, 1 or 2) that can be paired one to one with a donor position. A homozygous person has the same product at both positions.

5.4 For a pair matched at nine of ten, the direction of the mismatch is recorded: graft-versus-host, host-versus-graft, or both.

5.5 HLA-DPB1 is recorded as matched when both positions match. Any other result is classed as permissive or non-permissive by the three-group T-cell epitope (TCE) model, using the table issued with this protocol. Non-permissive mismatches are separated by direction, graft-versus-host or host-versus-graft.

5.6 For each subject and locus, the typing of record is the most recent valid report, by date reported. Earlier valid reports are not used for matching, but they must be compatible with the typing of record at the level of 5.2. If valid reports for one subject cannot both be true, every pair that includes the subject is held.

5.7 A typing that is not fully resolved is never replaced by its most likely reading, and neither allele frequencies nor haplotypes are to be used to fill gaps. Every genotype that the report allows is considered, and the result is given as a range when the readings differ.

5.8 Matters not covered in this section follow usual registry and histocompatibility practice. The release note should state how they were handled.

##### 6. Analysis groups

6.1 Each pair is placed in exactly one group.

| Group       | Definition                                                           |
|-------------|----------------------------------------------------------------------|
| M10_DPM     | 10/10, DPB1 matched                                                  |
| M10_DPP     | 10/10, DPB1 mismatch, permissive                                     |
| M10_DPN_GVH | 10/10, DPB1 mismatch, non-permissive, graft-versus-host direction    |
| M10_DPN_HVG | 10/10, DPB1 mismatch, non-permissive, host-versus-graft direction    |
| M9          | 9/10, whatever the DPB1 result                                       |
| EXCL        | 8/10 or lower, whatever the DPB1 result. Not analysed.               |
| PENDING     | More than one of the groups above remains possible on present typing |
| HOLD        | Reports for the patient or the donor conflict (5.6)                  |

6.2 A pair is PENDING only if its group is uncertain. A pair that is certain to be 8/10 or lower is EXCL even if its exact count is not known.

##### 7. Repeat typing

7.1 Rock Creek Histocompatibility has one run reserved for the study in November 2026. It holds 32 samples. Each sample is typed at high resolution at all six loci. There is no funding for a second run.

7.2 Samples are chosen to bring as many PENDING and HOLD pairs as possible to a certain group. A pair counts only if its group will be certain whatever the new typings turn out to show, within what the present reports allow. For a subject whose reports conflict, the new typing replaces all earlier ones.

7.3 A sample needs at least one aliquot in the DNA inventory. One aliquot is enough. Samples are identified to the biorepository (Lars Ramos) by sample number.

##### 8. Software and outputs

8.1 Match assignment is to be done by the Registry's own matching package, under version control, with no manual changes to its output. Two files are produced, pair_match.csv and retype_list.csv, laid out as in the data dictionary kept by Biostatistics. Running the released package on the issued inputs must reproduce both.

8.2 The package is also in operational use by Cord Blood Search Services. Changes to what that service receives are made only under a change request approved by the head of the service and the Medical Director.

## LL-31\_lab\_reporting\_conventions\_rev4.pdf

[Open the file](inputs/LL-31_lab_reporting_conventions_rev4.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
LL-31 rev. 4
Page 1
HLA reporting conventions of contributing laboratories
Laboratory liaison note LL-31, revision 4, 21 August 2026. Jonathan Thibodeaux, Kalorama Marrow & Cord
Blood Registry.
Covers every laboratory whose reports appear in the KR-2207 export. The export holds typings exactly as the
laboratory sent them.
1. Laboratories
Code
Laboratory
Reports dated
Style of typing
PVL
Patuxent Valley Tissue Typing
(closed 2010)
2003 to March 2010
Names in use before April 2010, without colons. HLA-C is
written Cw. Alleles separated by a comma.
TDL
Tenleytown Diagnostic
Laboratory
April 2010 onward
Current names, two fields. Registry allele codes where a
position is not resolved. Alleles separated by a comma.
RCH
Rock Creek Histocompatibility
2015 onward
GL strings with the HLA- prefix. G codes where the group
has one, otherwise three fields.
SEV
Severn Genomics
2016 onward
Full-length sequencing. GL strings without the prefix,
three or four fields.
2. Conventions by laboratory
PVL. A*0201,X means that one allele was found and the laboratory concluded the subject is homozygous.
Longer names carry on in pairs of digits, so A*24020102L is A*24:02:01:02L. Most names convert by placing
the colons. When the A*02 and B*15 families ran out of two-digit numbers, however, new alleles were given
other first fields, and these were renamed in April 2010:
PVL name
Current name
PVL name
Current name
A*9201
A*02:101
B*9502
B*15:102
A*9202
A*02:102
B*9503
B*15:103
B*9501
B*15:101
B*9504
B*15:104
TDL. A homozygous subject is reported with the allele written twice. A question mark in the second position, as
in DRB1*01:01,?, means the assay did not give a result for the second allele. It does not mean homozygous.
Registry codes are three letters beginning with K, and their meanings are in the matching package
(allele_codes.txt). XX is not in that table. It means that only the first field is known, so any allele in the family is
possible.
RCH. GL strings as published. HLA-DRB1 is reported with the DRB3, DRB4 or DRB5 allele carried on the same
chromosome. Homozygous subjects have the allele written on both sides of the plus sign.
SEV. GL strings as published. A single allele with no plus sign means homozygous, confirmed by sequencing
depth.
3. Null alleles
All four laboratories test for the null alleles that belong to a reported group. A null allele that is present is always
written out by its full name. If it could not be excluded, it is listed next to the expressed allele, either directly or
through a registry code. A G code or a two-field name reported alone means that the null alleles in the group
were excluded.

--- page 2 of 2 ---
LL-31 rev. 4
Page 2
4. Dates
collected is the date the specimen was taken from the subject and reported the date the report was
signed. Retrospective typing (RET) was done on DNA stored at the Registry, so the two can be many years
apart.
5. Changes since revision 3
Section 3 added at the request of the Protocol Office. SEV homozygous convention confirmed in writing, 4
August 2026. PVL conventions checked against archived reports by Dakota Payne.
```

## dna\_inventory.csv

[Open the file](inputs/dna_inventory.csv) · CSV table, 44 KB

| sample\_id | subject\_id | material | collected | aliquots | freezer |
|---|---|---|---|---|---|
| BX-03109 | KP37794 | DNA, whole blood | 2006-03-10 | 1 | C4-12 |
| BX-03113 | KP47364 | DNA, whole blood | 2006-03-22 | 2 | C3-23 |
| BX-03120 | KP25926 | DNA, whole blood | 2006-03-25 | 2 | C3-18 |
| BX-03126 | KD75104 | DNA, whole blood | 2006-03-29 | 6 | C4-37 |
| BX-03134 | KD61288 | DNA, whole blood | 2006-04-02 | 1 | B3-23 |
| BX-03136 | KD95194 | DNA, whole blood | 2006-04-04 | 0 | C2-08 |
| BX-03142 | KP28825 | DNA, whole blood | 2006-04-16 | 2 | D4-09 |
| BX-03148 | KP36178 | DNA, whole blood | 2006-04-29 | 1 | A1-02 |
| BX-03152 | KD75242 | DNA, whole blood | 2006-05-01 | 2 | D3-27 |
| BX-03161 | KD87025 | DNA, whole blood | 2006-05-18 | 4 | D1-21 |
| BX-03168 | KD66045 | DNA, whole blood | 2006-05-22 | 6 | A1-19 |
| BX-03172 | KP10170 | DNA, whole blood | 2006-05-23 | 4 | B4-12 |
| BX-03178 | KP30792 | DNA, whole blood | 2006-06-06 | 6 | B1-36 |
| BX-03184 | KD89985 | DNA, whole blood | 2006-06-10 | 4 | C4-17 |
| BX-03191 | KP39506 | DNA, whole blood | 2006-06-13 | 2 | C2-06 |
| BX-03193 | KD68789 | DNA, whole blood | 2006-06-14 | 3 | D3-28 |
| BX-03202 | KP40314 | DNA, whole blood | 2006-07-21 | 3 | B1-30 |
| BX-03206 | KP24863 | DNA, whole blood | 2006-08-03 | 1 | D2-07 |
| BX-03214 | KD74080 | DNA, whole blood | 2006-08-04 | 1 | B2-12 |
| BX-03216 | KP17032 | DNA, whole blood | 2006-08-04 | 6 | A1-09 |
| BX-03223 | KD76036 | DNA, whole blood | 2006-08-06 | 1 | A3-35 |
| BX-03228 | KD54501 | DNA, whole blood | 2006-08-11 | 0 | D1-09 |
| BX-03232 | KD70950 | DNA, whole blood | 2006-08-11 | 1 | C3-24 |
| BX-03241 | KP18853 | DNA, whole blood | 2006-08-24 | 6 | C4-01 |
| BX-03245 | KP15513 | DNA, whole blood | 2006-08-26 | 1 | C4-28 |
| BX-03254 | KD94852 | DNA, whole blood | 2006-09-04 | 2 | D2-36 |
| BX-03262 | KD93288 | DNA, whole blood | 2006-09-14 | 4 | B3-12 |
| BX-03268 | KP45767 | DNA, whole blood | 2006-09-27 | 2 | A1-05 |
| BX-03272 | KD95836 | DNA, whole blood | 2006-12-14 | 2 | C3-28 |
| BX-03280 | KP34891 | DNA, whole blood | 2006-12-22 | 0 | C2-33 |
| BX-03289 | KD58752 | DNA, whole blood | 2007-01-18 | 0 | A1-26 |
| BX-03294 | KP11419 | DNA, whole blood | 2007-01-30 | 4 | C4-06 |
| BX-03298 | KP11476 | DNA, whole blood | 2007-02-24 | 0 | B1-34 |
| BX-03303 | KD90742 | DNA, whole blood | 2007-03-29 | 6 | D2-24 |
| BX-03304 | KD67900 | DNA, whole blood | 2007-04-03 | 0 | D1-04 |
| BX-03308 | KP25109 | DNA, whole blood | 2007-04-04 | 6 | D3-22 |
| BX-03317 | KP27739 | DNA, whole blood | 2007-04-05 | 0 | A1-17 |
| BX-03326 | KP10984 | DNA, whole blood | 2007-04-18 | 1 | B1-28 |
| BX-03331 | KD83400 | DNA, whole blood | 2007-05-01 | 4 | B2-22 |
| BX-03333 | KP11325 | DNA, whole blood | 2007-05-21 | 6 | C3-15 |
| BX-03339 | KD61097 | DNA, whole blood | 2007-05-26 | 3 | D2-09 |
| BX-03344 | KP44940 | DNA, whole blood | 2007-06-10 | 4 | D3-30 |
| BX-03347 | KP22106 | DNA, whole blood | 2007-06-16 | 2 | B1-29 |
| BX-03353 | KP25860 | DNA, whole blood | 2007-06-25 | 4 | B1-22 |
| BX-03359 | KP39506 | DNA, whole blood | 2007-06-25 | 1 | D2-02 |
| BX-03368 | KD90387 | DNA, whole blood | 2007-06-30 | 3 | D2-17 |
| BX-03375 | KD76616 | DNA, whole blood | 2007-07-04 | 4 | D4-23 |
| BX-03377 | KD75284 | DNA, whole blood | 2007-07-20 | 4 | D4-19 |
| BX-03378 | KP45979 | DNA, whole blood | 2007-07-20 | 0 | A2-05 |
| BX-03386 | KP23429 | DNA, whole blood | 2007-07-23 | 2 | B1-32 |
| BX-03395 | KD79572 | DNA, whole blood | 2007-07-24 | 0 | C4-15 |
| BX-03402 | KP21738 | DNA, whole blood | 2007-08-18 | 2 | B4-30 |
| BX-03404 | KD86755 | DNA, whole blood | 2007-08-25 | 4 | D3-23 |
| BX-03405 | KD58423 | DNA, whole blood | 2007-09-18 | 0 | D4-26 |
| BX-03408 | KD83404 | DNA, whole blood | 2007-09-26 | 0 | C2-21 |
| BX-03415 | KP13048 | DNA, whole blood | 2007-09-26 | 3 | B1-07 |
| BX-03424 | KP43435 | DNA, whole blood | 2007-10-03 | 1 | B1-13 |
| BX-03426 | KP10696 | DNA, whole blood | 2007-10-11 | 1 | C2-36 |
| BX-03432 | KP16319 | DNA, whole blood | 2007-11-07 | 0 | B4-31 |

… (738 more rows in the original file)

## dpb1\_tce\_groups.csv

[Open the file](inputs/dpb1_tce_groups.csv) · CSV table, 1 KB

| allele | tce\_group | source |
|---|---|---|
| DPB1\*01:01 | 3 | three-group model |
| DPB1\*02:01 | 3 | three-group model |
| DPB1\*02:02 | 3 | three-group model |
| DPB1\*03:01 | 2 | three-group model |
| DPB1\*04:01 | 3 | three-group model |
| DPB1\*04:02 | 3 | three-group model |
| DPB1\*05:01 | 3 | three-group model |
| DPB1\*06:01 | 3 | three-group model |
| DPB1\*09:01 | 1 | three-group model |
| DPB1\*104:01 | 2 | three-group model |
| DPB1\*105:01 | 3 | three-group model |
| DPB1\*107:01 | 3 | three-group model |
| DPB1\*10:01 | 1 | three-group model |
| DPB1\*11:01 | 3 | three-group model |
| DPB1\*126:01 | 3 | three-group model |
| DPB1\*135:01 | 3 | three-group model |
| DPB1\*13:01 | 3 | three-group model |
| DPB1\*14:01 | 2 | three-group model |
| DPB1\*15:01 | 3 | three-group model |
| DPB1\*16:01 | 3 | three-group model |
| DPB1\*17:01 | 1 | three-group model |
| DPB1\*19:01 | 3 | three-group model |
| DPB1\*45:01 | 2 | three-group model |

## hla\_p\_groups.txt

[Open the file](inputs/hla_p_groups.txt) · text, 3 KB

```
# file: hla_p_groups.txt
# P groups, registry extract prepared for KR-2207 (names seen in registry reports only; not a full release)
# based on IPD-IMGT/HLA hla_nom_p.txt; format  locus*;members;P code  (no code = allele alone in its group)
# D. Payne 2026-09-28
A*;01:01:01:01/01:32/01:37;01:01P
A*;01:02:01;
A*;02:01:01:01/02:01:01:02L/02:01:01:03/02:09/02:66/02:75/02:89;02:01P
A*;02:02:01;
A*;02:03:01;
A*;02:05:01;
A*;02:06:01;
A*;02:07:01;
A*;02:11:01;
A*;02:101;
A*;03:01:01:01/03:01:01:03/03:20/03:26;03:01P
A*;03:02:01;
A*;11:01:01:01;
A*;11:02:01;
A*;23:01:01/23:17/23:18;23:01P
A*;24:02:01:01/24:02:01:02L/24:76;24:02P
A*;24:03:01;
A*;24:07:01;
A*;25:01:01;
A*;26:01:01/26:24/26:26;26:01P
A*;29:02:01;
A*;30:01:01;
A*;30:02:01;
A*;31:01:02;
A*;32:01:01;
A*;33:01:01;
A*;33:03:01;
A*;36:01;
A*;66:01:01;
A*;68:01:01/68:01:02;68:01P
A*;68:02:01;
A*;74:01:01;
B*;07:02:01/07:44/07:58/07:59/07:61;07:02P
B*;07:05:01;
B*;08:01:01;
B*;13:02:01;
B*;14:01:01;
B*;14:02:01;
B*;15:01:01:01/15:102/15:104;15:01P
B*;15:02:01;
B*;15:03:01/15:103;15:03P
B*;15:10:01;
B*;15:17:01;
B*;15:101;
B*;18:01:01;
B*;27:05:02/27:13;27:05P
B*;27:02:01;
B*;35:01:01/35:42/35:57;35:01P
B*;35:02:01;
B*;35:03:01/35:70;35:03P
B*;35:08:01;
B*;37:01:01;
B*;38:01:01;
B*;39:01:01/39:46;39:01P
B*;39:06:02;
B*;40:01:01/40:55;40:01P
B*;40:02:01/40:56;40:02P
B*;42:01:01;
B*;44:02:01:01/44:02:01:02S/44:27;44:02P
B*;44:03:01/44:03:02;44:03P
B*;44:05:01;
B*;46:01:01;
B*;49:01:01;
B*;50:01:01;
B*;51:01:01/51:30/51:32;51:01P
B*;52:01:01;
B*;53:01:01;
B*;55:01:01;
B*;57:01:01;
B*;57:03:01;
B*;58:01:01;
B*;58:02;
C*;01:02:01/01:25;01:02P
C*;02:02:02/02:29;02:02P
C*;03:02:01;
C*;03:03:01;
C*;03:04:01/03:100;03:04P
C*;04:01:01/04:28/04:30/04:41;04:01P
C*;05:01:01/05:03;05:01P
C*;06:02:01;
C*;07:01:01/07:06/07:18/07:52;07:01P
C*;07:02:01/07:50/07:66;07:02P
C*;07:04:01/07:11;07:04P
C*;08:01:01/08:22;08:01P
C*;08:02:01;
C*;12:02:02;
C*;12:03:01/12:23;12:03P
C*;14:02:01;
C*;15:02:01/15:13;15:02P
C*;15:05:01/15:05:02;15:05P
C*;16:01:01;
C*;17:01:01/17:02/17:03;17:01P
C*;18:01/18:02;18:01P
DRB1*;01:01:01;
DRB1*;01:02:01;
DRB1*;03:01:01;
DRB1*;03:02:01;
DRB1*;04:01:01;
DRB1*;04:02:01;
DRB1*;04:03:01;
DRB1*;04:04:01;
DRB1*;04:05:01;
DRB1*;04:07:01;
DRB1*;07:01:01;
DRB1*;08:01:01;
DRB1*;08:03:02;
DRB1*;09:01:02;
DRB1*;10:01:01;
DRB1*;11:01:01;
DRB1*;11:04:01;
DRB1*;12:02:01;
DRB1*;13:01:01;
DRB1*;13:02:01;
DRB1*;13:03:01;
DRB1*;15:01:01;
DRB1*;15:02:01;
DRB1*;15:03:01;
DRB1*;16:01:01;
DRB1*;16:02:01;
DRB1*;14:04;
DRB1*;12:01:01/12:06/12:10/12:17;12:01P
DRB1*;14:01:01/14:54;14:01P
DQB1*;02:01:01/02:02:01/02:04;02:01P
DQB1*;03:01:01/03:09/03:19;03:01P
DQB1*;03:02:01;
DQB1*;03:03:02;
DQB1*;04:02:01;
DQB1*;05:01:01;
DQB1*;05:02:01;
DQB1*;05:03:01;
DQB1*;06:01:01;
DQB1*;06:09:01;
DQB1*;06:02:01/06:47;06:02P
DQB1*;06:03:01/06:41;06:03P
DQB1*;06:04:01/06:39;06:04P
DPB1*;01:01:01;
DPB1*;02:01:02;
DPB1*;02:02;
DPB1*;06:01;
DPB1*;09:01:01;
DPB1*;10:01:01;
DPB1*;11:01:01;
DPB1*;14:01:01;
DPB1*;15:01:01;
DPB1*;16:01:01;
DPB1*;17:01:01;
DPB1*;19:01;
DPB1*;45:01;
DPB1*;03:01:01/104:01;03:01P
DPB1*;04:01:01:01/126:01;04:01P
DPB1*;04:02:01/105:01;04:02P
DPB1*;05:01:01/135:01;05:01P
DPB1*;13:01:01/107:01;13:01P
```

## hlamatch-1.6.2.zip

[Open the file](inputs/hlamatch-1.6.2.zip) · ZIP archive, 24 KB

```
hlamatch-1.6.2/CHANGELOG.md  (771 bytes)
hlamatch-1.6.2/README.md  (1,474 bytes)
hlamatch-1.6.2/pyproject.toml  (441 bytes)
hlamatch-1.6.2/src/hlamatch/__init__.py  (86 bytes)
hlamatch-1.6.2/src/hlamatch/__main__.py  (52 bytes)
hlamatch-1.6.2/src/hlamatch/cli.py  (1,036 bytes)
hlamatch-1.6.2/src/hlamatch/cord.py  (2,231 bytes)
hlamatch-1.6.2/src/hlamatch/parser.py  (1,881 bytes)
hlamatch-1.6.2/src/hlamatch/reference.py  (1,845 bytes)
hlamatch-1.6.2/src/hlamatch/data/allele_codes.txt  (668 bytes)
hlamatch-1.6.2/src/hlamatch/data/hla_g_groups.txt  (3,513 bytes)
hlamatch-1.6.2/tests/test_cord_regression.py  (617 bytes)
hlamatch-1.6.2/tests/test_parser.py  (1,298 bytes)
hlamatch-1.6.2/tests/regression/cord_expected.csv  (35,318 bytes)
hlamatch-1.6.2/tests/regression/cord_patients.csv  (3,128 bytes)
hlamatch-1.6.2/tests/regression/cord_units.csv  (41,676 bytes)
```

## pairs.csv

[Open the file](inputs/pairs.csv) · CSV table, 25 KB

| pair\_id | patient\_id | donor\_id | transplant\_date | graft | disease | center |
|---|---|---|---|---|---|---|
| KR22-0001 | KP37794 | KD75104 | 2006-06-07 | PBSC | SAA | Catoctin Cancer Center |
| KR22-0002 | KP36178 | KD95194 | 2006-06-09 | PBSC | AML | Shenandoah BMT Unit |
| KR22-0005 | KP47364 | KD66045 | 2006-06-30 | PBSC | SAA | Foggy Bottom University Hospital |
| KR22-0006 | KP25926 | KD61288 | 2006-07-02 | PBSC | MDS | Tidewater Transplant Center |
| KR22-0007 | KP30792 | KD75242 | 2006-07-18 | PBSC | CML | Shenandoah BMT Unit |
| KR22-0008 | KP28825 | KD68789 | 2006-07-24 | PBSC | ALL | Brandywine Regional |
| KR22-0011 | KP39506 | KD87025 | 2006-08-11 | PBSC | SAA | Patapsco Children's |
| KR22-0012 | KP10170 | KD89985 | 2006-08-13 | PBSC | MDS | Patapsco Children's |
| KR22-0013 | KP24863 | KD70950 | 2006-09-24 | PBSC | CML | Georgetown Pike BMT |
| KR22-0014 | KP40314 | KD94852 | 2006-10-17 | PBSC | SAA | Patapsco Children's |
| KR22-0015 | KP18853 | KD54501 | 2006-10-24 | PBSC | AML | Brandywine Regional |
| KR22-0016 | KP15513 | KD76036 | 2006-10-30 | PBSC | ALL | Brandywine Regional |
| KR22-0017 | KP17032 | KD74080 | 2006-11-02 | BM | AML | Shenandoah BMT Unit |
| KR22-0018 | KP45767 | KD93288 | 2006-12-08 | BM | SAA | Tidewater Transplant Center |
| KR22-0019 | KP34891 | KD95836 | 2007-02-17 | PBSC | AML | Brandywine Regional |
| KR22-0020 | KP11419 | KD58752 | 2007-03-18 | PBSC | AML | Catoctin Cancer Center |
| KR22-0021 | KP25109 | KD90742 | 2007-05-19 | PBSC | AML | Shenandoah BMT Unit |
| KR22-0024 | KP27739 | KD81911 | 2007-05-20 | PBSC | MDS | Tidewater Transplant Center |
| KR22-0027 | KP11476 | KD67900 | 2007-05-28 | PBSC | MDS | Brandywine Regional |
| KR22-0028 | KP10984 | KD83400 | 2007-06-14 | BM | MDS | Patapsco Children's |
| KR22-0029 | KP22106 | KD61097 | 2007-07-29 | PBSC | SAA | Patapsco Children's |
| KR22-0032 | KP44940 | KD76616 | 2007-08-12 | PBSC | MDS | Brandywine Regional |
| KR22-0033 | KP11325 | KD90387 | 2007-08-16 | PBSC | AML | Georgetown Pike BMT |
| KR22-0034 | KP25860 | KD96971 | 2007-08-20 | BM | ALL | Brandywine Regional |
| KR22-0037 | KP45979 | KD75284 | 2007-09-19 | PBSC | MDS | Tidewater Transplant Center |
| KR22-0039 | KP23429 | KD79572 | 2007-09-20 | PBSC | ALL | Georgetown Pike BMT |
| KR22-0040 | KP21738 | KD67675 | 2007-09-30 | PBSC | AML | Brandywine Regional |
| KR22-0041 | KP42966 | KD71300 | 2007-10-26 | PBSC | NHL | Tidewater Transplant Center |
| KR22-0042 | KP13048 | KD83404 | 2007-11-06 | BM | ALL | Brandywine Regional |
| KR22-0043 | KP43435 | KD58423 | 2007-11-13 | PBSC | ALL | Shenandoah BMT Unit |
| KR22-0044 | KP10696 | KD86755 | 2007-11-22 | PBSC | ALL | Tidewater Transplant Center |
| KR22-0045 | KP16319 | KD88543 | 2008-01-17 | PBSC | CML | Georgetown Pike BMT |
| KR22-0046 | KP43542 | KD52141 | 2008-01-20 | PBSC | AML | Foggy Bottom University Hospital |
| KR22-0047 | KP18911 | KD71908 | 2008-03-03 | BM | MDS | Patapsco Children's |
| KR22-0048 | KP15522 | KD97996 | 2008-03-13 | PBSC | ALL | Foggy Bottom University Hospital |
| KR22-0049 | KP26259 | KD52881 | 2008-03-18 | PBSC | AML | Tidewater Transplant Center |
| KR22-0050 | KP31284 | KD53080 | 2008-04-20 | BM | NHL | Brandywine Regional |
| KR22-0051 | KP13338 | KD62221 | 2008-04-23 | PBSC | AML | Tidewater Transplant Center |
| KR22-0052 | KP29268 | KD92872 | 2008-05-11 | PBSC | NHL | Foggy Bottom University Hospital |
| KR22-0054 | KP15751 | KD57042 | 2008-07-02 | PBSC | AML | Catoctin Cancer Center |
| KR22-0057 | KP17325 | KD86766 | 2008-07-02 | PBSC | NHL | Shenandoah BMT Unit |
| KR22-0060 | KP32306 | KD69595 | 2008-07-07 | PBSC | NHL | Catoctin Cancer Center |
| KR22-0062 | KP23241 | KD90372 | 2008-07-31 | PBSC | NHL | Patapsco Children's |
| KR22-0063 | KP46150 | KD58882 | 2008-09-18 | PBSC | AML | Foggy Bottom University Hospital |
| KR22-0065 | KP22792 | KD76104 | 2008-11-09 | PBSC | ALL | Patapsco Children's |
| KR22-0066 | KP24564 | KD73878 | 2008-11-23 | BM | MDS | Patapsco Children's |
| KR22-0067 | KP36976 | KD82330 | 2008-12-05 | BM | ALL | Patapsco Children's |
| KR22-0068 | KP29447 | KD74384 | 2008-12-12 | BM | MDS | Catoctin Cancer Center |
| KR22-0071 | KP40322 | KD96234 | 2008-12-14 | BM | AML | Georgetown Pike BMT |
| KR22-0073 | KP11547 | KD56887 | 2008-12-28 | BM | CML | Foggy Bottom University Hospital |
| KR22-0074 | KP25133 | KD63367 | 2009-01-14 | PBSC | ALL | Tidewater Transplant Center |
| KR22-0075 | KP48139 | KD83858 | 2009-01-15 | BM | CML | Shenandoah BMT Unit |
| KR22-0076 | KP35969 | KD91186 | 2009-01-18 | PBSC | AML | Foggy Bottom University Hospital |
| KR22-0077 | KP35334 | KD97223 | 2009-02-04 | PBSC | MDS | Foggy Bottom University Hospital |
| KR22-0078 | KP26526 | KD54292 | 2009-02-10 | BM | AML | Catoctin Cancer Center |
| KR22-0079 | KP23303 | KD64179 | 2009-02-20 | BM | ALL | Brandywine Regional |
| KR22-0080 | KP19410 | KD80619 | 2009-03-01 | BM | ALL | Shenandoah BMT Unit |
| KR22-0083 | KP31545 | KD70887 | 2009-04-26 | PBSC | MDS | Tidewater Transplant Center |
| KR22-0084 | KP35097 | KD55872 | 2009-05-04 | PBSC | SAA | Shenandoah BMT Unit |

… (302 more rows in the original file)

## typing\_reports.csv

[Open the file](inputs/typing_reports.csv) · CSV table, 783 KB

| report\_id | subject\_id | lab | stage | specimen | collected | reported | locus | typing |
|---|---|---|---|---|---|---|---|---|
| PVL-03-22508 | KD75104 | PVL | REG | Whole blood | 2003-02-03 | 2003-02-14 | A | A\*2402,A\*3001 |
| PVL-03-22508 | KD75104 | PVL | REG | Whole blood | 2003-02-03 | 2003-02-14 | B | B\*5101,B\*4201 |
| PVL-03-22508 | KD75104 | PVL | REG | Whole blood | 2003-02-03 | 2003-02-14 | DRB1 | DRB1\*0302,DRB1\*1104 |
| PVL-03-29679 | KD88543 | PVL | REG | Buccal swab | 2003-02-18 | 2003-02-24 | A | A\*0206,A\*2301 |
| PVL-03-29679 | KD88543 | PVL | REG | Buccal swab | 2003-02-18 | 2003-02-24 | B | B\*4403,B\*5101 |
| PVL-03-29679 | KD88543 | PVL | REG | Buccal swab | 2003-02-18 | 2003-02-24 | DRB1 | DRB1\*0701,DRB1\*0404 |
| PVL-03-30756 | KD83858 | PVL | REG | Buccal swab | 2003-02-23 | 2003-03-02 | A | A\*0101,A\*0201 |
| PVL-03-30756 | KD83858 | PVL | REG | Buccal swab | 2003-02-23 | 2003-03-02 | B | B\*3701,B\*3801 |
| PVL-03-30756 | KD83858 | PVL | REG | Buccal swab | 2003-02-23 | 2003-03-02 | DRB1 | DRB1\*1001,DRB1\*1501 |
| PVL-03-28343 | KD75284 | PVL | REG | Whole blood | 2003-03-23 | 2003-03-30 | A | A\*0205,A\*0201 |
| PVL-03-28343 | KD75284 | PVL | REG | Whole blood | 2003-03-23 | 2003-03-30 | B | B\*4001,B\*5001 |
| PVL-03-28343 | KD75284 | PVL | REG | Whole blood | 2003-03-23 | 2003-03-30 | DRB1 | DRB1\*0701,DRB1\*1302 |
| PVL-03-25103 | KD53080 | PVL | REG | Whole blood | 2003-03-29 | 2003-04-06 | A | A\*0201,A\*0101 |
| PVL-03-25103 | KD53080 | PVL | REG | Whole blood | 2003-03-29 | 2003-04-06 | B | B\*0801,B\*4402 |
| PVL-03-25103 | KD53080 | PVL | REG | Whole blood | 2003-03-29 | 2003-04-06 | DRB1 | DRB1\*0301,DRB1\*0401 |
| PVL-03-23526 | KD74384 | PVL | REG | Buccal swab | 2003-03-30 | 2003-04-07 | A | A\*0201,A\*3001 |
| PVL-03-23526 | KD74384 | PVL | REG | Buccal swab | 2003-03-30 | 2003-04-07 | B | B\*4201,B\*4001 |
| PVL-03-23526 | KD74384 | PVL | REG | Buccal swab | 2003-03-30 | 2003-04-07 | DRB1 | DRB1\*0302,DRB1\*1302 |
| PVL-03-30247 | KD76616 | PVL | REG | Buccal swab | 2003-04-07 | 2003-04-16 | A | A\*0101,A\*2501 |
| PVL-03-30247 | KD76616 | PVL | REG | Buccal swab | 2003-04-07 | 2003-04-16 | B | B\*1801,B\*1501 |
| PVL-03-30247 | KD76616 | PVL | REG | Buccal swab | 2003-04-07 | 2003-04-16 | DRB1 | DRB1\*0701,DRB1\*1501 |
| PVL-03-30366 | KD83400 | PVL | REG | Buccal swab | 2003-04-07 | 2003-04-16 | A | A\*0201,X |
| PVL-03-30366 | KD83400 | PVL | REG | Buccal swab | 2003-04-07 | 2003-04-16 | B | B\*4402,B\*1501 |
| PVL-03-30366 | KD83400 | PVL | REG | Buccal swab | 2003-04-07 | 2003-04-16 | DRB1 | DRB1\*0701,DRB1\*0401 |
| PVL-03-26492 | KD89985 | PVL | REG | Buccal swab | 2003-04-15 | 2003-04-21 | A | A\*0201,A\*0206 |
| PVL-03-26492 | KD89985 | PVL | REG | Buccal swab | 2003-04-15 | 2003-04-21 | B | B\*5101,B\*4402 |
| PVL-03-26492 | KD89985 | PVL | REG | Buccal swab | 2003-04-15 | 2003-04-21 | DRB1 | DRB1\*0404,DRB1\*1601 |
| PVL-03-29888 | KD81911 | PVL | REG | Whole blood | 2003-04-23 | 2003-04-29 | A | A\*0201,X |
| PVL-03-29888 | KD81911 | PVL | REG | Whole blood | 2003-04-23 | 2003-04-29 | B | B\*1501,B\*0702 |
| PVL-03-29888 | KD81911 | PVL | REG | Whole blood | 2003-04-23 | 2003-04-29 | DRB1 | DRB1\*1501,DRB1\*0401 |
| PVL-03-26363 | KD54501 | PVL | REG | Whole blood | 2003-04-29 | 2003-05-06 | A | A\*0201,A\*3303 |
| PVL-03-26363 | KD54501 | PVL | REG | Whole blood | 2003-04-29 | 2003-05-06 | B | B\*4901,B\*5801 |
| PVL-03-26363 | KD54501 | PVL | REG | Whole blood | 2003-04-29 | 2003-05-06 | DRB1 | DRB1\*1301,DRB1\*0301 |
| PVL-03-21795 | KD67675 | PVL | REG | Buccal swab | 2003-05-04 | 2003-05-15 | A | A\*1101,A\*0201 |
| PVL-03-21795 | KD67675 | PVL | REG | Buccal swab | 2003-05-04 | 2003-05-15 | B | B\*1502,B\*4402 |
| PVL-03-21795 | KD67675 | PVL | REG | Buccal swab | 2003-05-04 | 2003-05-15 | DRB1 | DRB1\*0401,DRB1\*1202 |
| PVL-03-28670 | KD91186 | PVL | REG | Buccal swab | 2003-05-23 | 2003-05-30 | A | A\*3101,A\*0301 |
| PVL-03-28670 | KD91186 | PVL | REG | Buccal swab | 2003-05-23 | 2003-05-30 | B | B\*3906,X |
| PVL-03-28670 | KD91186 | PVL | REG | Buccal swab | 2003-05-23 | 2003-05-30 | DRB1 | DRB1\*1501,DRB1\*0801 |
| PVL-03-30899 | KD70950 | PVL | REG | Whole blood | 2003-05-19 | 2003-05-30 | A | A\*0301,A\*2301 |
| PVL-03-30899 | KD70950 | PVL | REG | Whole blood | 2003-05-19 | 2003-05-30 | B | B\*3501,B\*4403 |
| PVL-03-30899 | KD70950 | PVL | REG | Whole blood | 2003-05-19 | 2003-05-30 | DRB1 | DRB1\*0101,DRB1\*0402 |
| PVL-03-28560 | KD75242 | PVL | REG | Buccal swab | 2003-06-03 | 2003-06-10 | A | A\*0301,A\*2902 |
| PVL-03-28560 | KD75242 | PVL | REG | Buccal swab | 2003-06-03 | 2003-06-10 | B | B\*4201,B\*4403 |
| PVL-03-28560 | KD75242 | PVL | REG | Buccal swab | 2003-06-03 | 2003-06-10 | DRB1 | DRB1\*0701,DRB1\*1501 |
| PVL-03-23876 | KD83404 | PVL | REG | Buccal swab | 2003-06-05 | 2003-06-16 | A | A\*0101,A\*0201 |
| PVL-03-23876 | KD83404 | PVL | REG | Buccal swab | 2003-06-05 | 2003-06-16 | B | B\*0801,B\*0702 |
| PVL-03-23876 | KD83404 | PVL | REG | Buccal swab | 2003-06-05 | 2003-06-16 | DRB1 | DRB1\*0301,DRB1\*1501 |
| PVL-03-22814 | KD95194 | PVL | REG | Whole blood | 2003-06-15 | 2003-06-23 | A | A\*2501,A\*3201 |
| PVL-03-22814 | KD95194 | PVL | REG | Whole blood | 2003-06-15 | 2003-06-23 | B | B\*1801,B\*4002 |
| PVL-03-22814 | KD95194 | PVL | REG | Whole blood | 2003-06-15 | 2003-06-23 | DRB1 | DRB1\*1601,DRB1\*1501 |
| PVL-03-25968 | KD66045 | PVL | REG | Whole blood | 2003-06-25 | 2003-07-05 | A | A\*2601,A\*0201 |
| PVL-03-25968 | KD66045 | PVL | REG | Whole blood | 2003-06-25 | 2003-07-05 | B | B\*0702,B\*3801 |
| PVL-03-25968 | KD66045 | PVL | REG | Whole blood | 2003-06-25 | 2003-07-05 | DRB1 | DRB1\*0402,DRB1\*1501 |
| PVL-03-28520 | KD58752 | PVL | REG | Buccal swab | 2003-07-04 | 2003-07-12 | A | A\*0301,A\*3001 |
| PVL-03-28520 | KD58752 | PVL | REG | Buccal swab | 2003-07-04 | 2003-07-12 | B | B\*1302,B\*0702 |
| PVL-03-28520 | KD58752 | PVL | REG | Buccal swab | 2003-07-04 | 2003-07-12 | DRB1 | DRB1\*1601,DRB1\*1501 |
| PVL-03-32448 | KD52881 | PVL | REG | Buccal swab | 2003-07-07 | 2003-07-17 | A | A\*0101,A\*0201 |
| PVL-03-32448 | KD52881 | PVL | REG | Buccal swab | 2003-07-07 | 2003-07-17 | B | B\*0801,B\*1501 |

… (8,636 more rows in the original file)
