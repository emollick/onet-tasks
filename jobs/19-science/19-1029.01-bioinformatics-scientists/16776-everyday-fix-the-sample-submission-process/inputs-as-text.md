# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Corwith\_LIMS\_import\_field\_list\_v4.xlsx

[Open the file](inputs/Corwith_LIMS_import_field_list_v4.xlsx) · Excel workbook, 9 KB

**Sheet: Import fields**

| LIMS sample import, field list |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Version 4, March 2026. Import takes a CSV (UTF-8), one row per tube, header row with the names below, columns in this order. A file with any failing row is refused as a whole. |   |   |   |   |   |   |
| Order | Field name | Type | Required | Max length | Accepted values or format | Notes |
| 1 | project\_code | text | Y | 5 | ILS24 | Same on every row |
| 2 | site\_no | text | Y | 2 | 01, 02, 03, 04 | Keep the leading zero |
| 3 | sample\_id | text | Y | 24 | ILS-SS-NNNN-Xn-Yn | Project ID format. Capital letters, digits, hyphens only. Must be unique across the whole project, not just the file |
| 4 | subject\_id | text | Y | 12 | ILS-SS-NNNN | Must equal the first 11 characters of sample\_id |
| 5 | specimen\_type | list | Y |   | TUMOR\_PRIMARY, TUMOR\_METASTASIS, NORMAL\_BLOOD, NORMAL\_TISSUE | Must agree with T, M or N in sample\_id |
| 6 | preservation | list | Y |   | FROZEN, FFPE, BLOOD\_EDTA |   |
| 7 | analyte | list | Y |   | DNA, RNA, LIBRARY | LIBRARY = library already made by the site. Must agree with D, R or L in sample\_id |
| 8 | assay | list | Y |   | WES, RNASEQ | WES takes DNA. RNASEQ takes RNA or LIBRARY |
| 9 | collection\_date | date | Y | 10 | YYYY-MM-DD | Not later than the import date |
| 10 | reported\_sex | list | Y |   | F, M, U |   |
| 11 | tumor\_content\_pct | integer | If tumor |   | 1 to 100 | Required for TUMOR\_PRIMARY and TUMOR\_METASTASIS, blank for normals |
| 12 | matched\_normal\_id | text | If WES tumor | 24 | a sample\_id | Normal from the same subject. Must be a normal DNA row in the same file, or already in LIMS with prior\_submission\_no filled in |
| 13 | prior\_submission\_no | text | If normal sent earlier | 12 | CLS-YY-NNNN | Submission the matched normal came in. Blank if the normal is in this file |
| 14 | concentration | decimal | Y |   | number only | No units in the cell |
| 15 | conc\_unit | list | Y |   | NG\_UL, NM | NG\_UL for DNA and RNA, NM for LIBRARY |
| 16 | volume\_ul | decimal | Y |   | number only |   |
| 17 | quant\_method | list | Y |   | QUBIT, TAPESTATION, QPCR | NanoDrop readings are not accepted |
| 18 | rna\_qc\_metric | list | If RNA |   | RIN, DV200 | RIN for FROZEN, DV200 for FFPE |
| 19 | rna\_qc\_value | decimal | If RNA |   | RIN 1 to 10, DV200 0 to 100 |   |
| 20 | index\_id | list | If LIBRARY |   | UDI-A01 to UDI-A24 | See sheet UDI set A. No index may repeat inside a pool |
| 21 | i7\_seq | text | If LIBRARY | 10 | A, C, G, T | As listed for the index\_id |
| 22 | i5\_seq | text | If LIBRARY | 10 | A, C, G, T | Forward strand, as listed for the index\_id. We convert for the instrument |
| 23 | pool\_id | text | If LIBRARY | 12 | letters, digits, hyphens | Libraries to be sequenced together |
| 24 | box\_position | text | Y | 3 | A01 to H12 | No repeats inside a file |
| 25 | tube\_barcode | text | N | 10 | 10 digits | Only if pre-barcoded tubes are used (Submission Guide, section 7) |

**Sheet: UDI set A**

| UDI set A, 24 index pairs, 10 bp |   |   |   |
|---|---|---|---|
| Put the forward-strand i5 on the manifest. The reverse complement is printed here only because it is in the kit sheet. |   |   |   |
| Index ID | i7 | i5 forward strand | i5 reverse complement |
| UDI-A01 | AGATCCTCGG | GTCATATACG | CGTATATGAC |
| UDI-A02 | GTAGATCCTT | GAGGTCGGAT | ATCCGACCTC |
| UDI-A03 | TATTACCGCA | TAGTAGGAGA | TCTCCTACTA |
| UDI-A04 | GTGAGACCGA | ACCTAGTTCT | AGAACTAGGT |
| UDI-A05 | CATAGGCAGT | CGGAGAGAAC | GTTCTCTCCG |
| UDI-A06 | CCGTATATCC | TGGCACCATG | CATGGTGCCA |
| UDI-A07 | TGTACGCACC | TCGGATGAAG | CTTCATCCGA |
| UDI-A08 | CTCGGCAGTT | TAGCGTGTTA | TAACACGCTA |
| UDI-A09 | ACGTCACGGA | ACCTACAGCG | CGCTGTAGGT |
| UDI-A10 | GCATCAATTC | ACAACACTGG | CCAGTGTTGT |
| UDI-A11 | TCAGAGGCTC | TAACTGGAGG | CCTCCAGTTA |
| UDI-A12 | TAACGCCGTC | GGTCTAGCTT | AAGCTAGACC |
| UDI-A13 | CGAAGGATTC | ATCTTAGAGC | GCTCTAAGAT |
| UDI-A14 | GACTGTGTAT | TAAGGTTACG | CGTAACCTTA |
| UDI-A15 | AGGATACCAA | GTCAACCGTG | CACGGTTGAC |
| UDI-A16 | TGAGGTTGGA | GCGTTCCATT | AATGGAACGC |
| UDI-A17 | TTATCCGTTG | GGTGTACGCT | AGCGTACACC |
| UDI-A18 | GCCGGATATG | GAAGGCCATA | TATGGCCTTC |
| UDI-A19 | GCACAGTCGA | GACCTGTGCT | AGCACAGGTC |
| UDI-A20 | TCTGCAGTAG | TAGGCAGGCA | TGCCTGCCTA |
| UDI-A21 | CTTGCTGCGT | AATAGGCTGT | ACAGCCTATT |
| UDI-A22 | CTGAAGTCCT | TACACCATGC | GCATGGTGTA |
| UDI-A23 | ATCACCAGCT | AGGAAGAGTT | AACTCTTCCT |
| UDI-A24 | ACTCATACCA | GTTAGGCAGC | GCTGCCTAAC |

## Corwith\_Sample\_Submission\_Guide\_rev3.2.pdf

[Open the file](inputs/Corwith_Sample_Submission_Guide_rev3.2.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
Corwith Laboratories, Genomics Services   GS-02 rev 3.2
Page 1
Sample Submission Guide
Corwith Laboratories, Genomics Services, Chicago, IL
GS-02 rev 3.2, effective 1 October 2025
1. How a submission works
1. The site fills in the sample manifest (form GS-14), emails it to genomics.intake@corwithlabs.com on the day
of shipment and puts a printed copy in the box.
2. The box arrives. The intake desk gives it a submission number (CLS-YY-NNNN) and freezes it.
3. Intake retypes or pastes the manifest into the LIMS import file and runs the import. The LIMS refuses the
whole file if any row fails.
4. Accession: tubes are checked by eye against the manifest, label by label and position by position.
5. Library prep runs in weekly batches and starts with our own quantification of every tube. Sequencing,
demultiplexing, alignment and data QC follow.
6. Data QC checks reported sex against the data and tumor against normal by genotype. Data is delivered one
box at a time, when all of it has passed.
2. What to send
Material
Assay
Min.
concentration
Min. total
Min. volume
Quality
DNA, frozen tissue or blood
WES
10 ng/uL
250 ng
20 uL
none
DNA, FFPE
WES
10 ng/uL
500 ng
20 uL
none
RNA, frozen tissue
RNA-seq
20 ng/uL
500 ng
15 uL
RIN 7.0 or more
RNA, FFPE
RNA-seq
20 ng/uL
500 ng
15 uL
DV200 30% or more
Libraries made by the site
RNA-seq
2 nM
none
20 uL
UDI set A only
Quantify DNA and RNA by fluorescence (Qubit or TapeStation) and libraries by qPCR. Tumor content should
be 20% or more. Every WES tumor needs a matched normal from the same subject, in the same box or already
sent to us.
3. The manifest
One line per tube. Form GS-14 rev C is a plain spreadsheet, and projects may use their own layout as long as
everything in the LIMS import field list is there. Files that already match the field list go straight into the import.
Site-made libraries in one pool must all have different indexes. Give the i5 in the forward-strand orientation.
Personal identifiers are never accepted. A file that contains any is quarantined and deleted, and we ask for a
clean one.
4. Holds
If something on the manifest or in the box does not add up, the person who finds it opens a hold ticket and
intake emails the project contact. The whole submission stops until the ticket is closed, at whatever stage it has
reached. Tickets close when the answer is in, replacement material has passed QC or the re-run has finished.

--- page 2 of 2 ---
Corwith Laboratories, Genomics Services   GS-02 rev 3.2
Page 2
5. Turnaround
Our target is 28 calendar days from receipt of the box to delivery of the data. Days on hold are not counted. The
monthly performance report uses this net figure.
6. Charges when something has to be redone
Item
Charge
Manifest correction and re-import
$85 per ticket
Relabeling after a label mismatch
$12 per tube
QC of replacement material
$38 per sample
Repeat demultiplexing
$240 per pool
Rebuild and re-sequence a pool
$1,850 per pool
Repeat WES prep and sequencing
$410 per sample
7. Optional services
Open to every project. Ask client services to switch them on. Allow two weeks.
Service
What it does
Price
Check-only import
Send the import CSV before shipping. We run it against the LIMS without
saving anything and return a line-by-line list of failures the next business
day. Also checks IDs against everything the project has sent before.
No charge
Named site contacts
Hold emails go straight to a contact for each site, with the project contact on
copy. Up to eight contacts per project.
No charge
Split release
When only some samples are affected, the rest of the box goes on and is
delivered without waiting. A tumor and its normal stay together, and so do all
libraries in one pool. Held samples join a later weekly batch.
$95 per box split
Pre-barcoded tubes
Screw-cap tubes with a 10-digit 2D barcode, shipped to the site. The
barcode goes on the manifest. Intake scans the rack and the LIMS
compares every position.
$0.85 per tube
Identity panel at
accession
48-SNP panel with a sex marker, run on DNA or RNA tubes on arrival.
Confirms tumor and normal are from the same person and flags a sex
mismatch. Result in 2 business days, alongside normal accession. Not for
libraries.
$14 per sample
8. Contacts
For
Contact
Intake and accession
Curtis Simmons, intake supervisor, genomics.intake@corwithlabs.com
Accounts, optional services, reports
Gary Tesfaye, client services, gary.tesfaye@corwithlabs.com
Manifest, data and analysis questions
Samir Valdez, bioinformatics scientist, samir.valdez@corwithlabs.com
```

## ILS24\_submissions\_and\_holds\_Jan-May\_2026.xlsx

[Open the file](inputs/ILS24_submissions_and_holds_Jan-May_2026.xlsx) · Excel workbook, 18 KB

**Sheet: Submissions**

| Submission | Site no. | Site | Manifest received | Box received | Samples | WES (DNA) | RNA-seq (RNA) | RNA-seq (site-made libraries) | Status | Data delivered | Net turnaround (days) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| CLS-26-1017 | 01 | Halsted Memorial Medical Center | 2026-01-08 | 2026-01-07 | 16 | 10 | 6 | 0 | Delivered | 2026-02-06 | 23 |
| CLS-26-1022 | 03 | Fox Valley Cancer Institute | 2026-01-12 | 2026-01-08 | 12 | 10 | 2 | 0 | Delivered | 2026-02-10 | 24 |
| CLS-26-1029 | 02 | Marquette Shore University Hospital | 2026-01-08 | 2026-01-09 | 16 | 10 | 0 | 6 | Delivered | 2026-02-13 | 25 |
| CLS-26-1047 | 04 | St. Brendan Regional Medical Center | 2026-01-12 | 2026-01-12 | 12 | 10 | 2 | 0 | Delivered | 2026-02-19 | 29 |
| CLS-26-1067 | 02 | Marquette Shore University Hospital | 2026-01-16 | 2026-01-15 | 8 | 8 | 0 | 0 | Delivered | 2026-02-06 | 22 |
| CLS-26-1075 | 01 | Halsted Memorial Medical Center | 2026-01-15 | 2026-01-16 | 14 | 14 | 0 | 0 | Delivered | 2026-02-11 | 26 |
| CLS-26-1076 | 03 | Fox Valley Cancer Institute | 2026-01-16 | 2026-01-16 | 14 | 10 | 4 | 0 | Delivered | 2026-02-17 | 21 |
| CLS-26-1098 | 04 | St. Brendan Regional Medical Center | 2026-01-20 | 2026-01-20 | 16 | 10 | 6 | 0 | Delivered | 2026-02-12 | 23 |
| CLS-26-1113 | 03 | Fox Valley Cancer Institute | 2026-01-23 | 2026-01-23 | 12 | 12 | 0 | 0 | Delivered | 2026-02-19 | 27 |
| CLS-26-1132 | 01 | Halsted Memorial Medical Center | 2026-01-27 | 2026-01-26 | 15 | 10 | 5 | 0 | Delivered | 2026-03-04 | 24 |
| CLS-26-1134 | 02 | Marquette Shore University Hospital | 2026-01-26 | 2026-01-26 | 14 | 10 | 0 | 4 | Delivered | 2026-03-02 | 28 |
| CLS-26-1135 | 04 | St. Brendan Regional Medical Center | 2026-01-26 | 2026-01-26 | 16 | 12 | 4 | 0 | Delivered | 2026-02-25 | 23 |
| CLS-26-1159 | 01 | Halsted Memorial Medical Center | 2026-01-30 | 2026-01-30 | 19 | 14 | 5 | 0 | Delivered | 2026-03-06 | 24 |
| CLS-26-1178 | 03 | Fox Valley Cancer Institute | 2026-02-03 | 2026-02-02 | 16 | 16 | 0 | 0 | Delivered | 2026-03-16 | 28 |
| CLS-26-1179 | 04 | St. Brendan Regional Medical Center | 2026-02-02 | 2026-02-02 | 12 | 10 | 2 | 0 | Delivered | 2026-03-05 | 21 |
| CLS-26-1180 | 02 | Marquette Shore University Hospital | 2026-02-02 | 2026-02-03 | 14 | 14 | 0 | 0 | Delivered | 2026-02-25 | 22 |
| CLS-26-1217 | 01 | Halsted Memorial Medical Center | 2026-02-10 | 2026-02-09 | 14 | 10 | 4 | 0 | Delivered | 2026-03-10 | 29 |
| CLS-26-1221 | 03 | Fox Valley Cancer Institute | 2026-02-09 | 2026-02-09 | 16 | 14 | 2 | 0 | Delivered | 2026-03-02 | 21 |
| CLS-26-1224 | 02 | Marquette Shore University Hospital | 2026-02-10 | 2026-02-10 | 14 | 8 | 0 | 6 | Delivered | 2026-03-27 | 23 |
| CLS-26-1230 | 04 | St. Brendan Regional Medical Center | 2026-02-12 | 2026-02-11 | 16 | 10 | 6 | 0 | Delivered | 2026-03-05 | 22 |
| CLS-26-1266 | 01 | Halsted Memorial Medical Center | 2026-02-16 | 2026-02-17 | 12 | 12 | 0 | 0 | Delivered | 2026-03-24 | 21 |
| CLS-26-1267 | 03 | Fox Valley Cancer Institute | 2026-02-17 | 2026-02-17 | 9 | 6 | 3 | 0 | Delivered | 2026-03-26 | 29 |
| CLS-26-1268 | 04 | St. Brendan Regional Medical Center | 2026-02-17 | 2026-02-17 | 8 | 8 | 0 | 0 | Delivered | 2026-03-30 | 27 |
| CLS-26-1288 | 02 | Marquette Shore University Hospital | 2026-02-23 | 2026-02-20 | 12 | 12 | 0 | 0 | Delivered | 2026-03-18 | 26 |
| CLS-26-1306 | 01 | Halsted Memorial Medical Center | 2026-02-24 | 2026-02-23 | 12 | 10 | 2 | 0 | Delivered | 2026-03-23 | 21 |
| CLS-26-1307 | 03 | Fox Valley Cancer Institute | 2026-02-23 | 2026-02-23 | 11 | 8 | 3 | 0 | Delivered | 2026-03-17 | 22 |
| CLS-26-1325 | 04 | St. Brendan Regional Medical Center | 2026-02-26 | 2026-02-26 | 15 | 12 | 3 | 0 | Delivered | 2026-03-20 | 22 |
| CLS-26-1346 | 02 | Marquette Shore University Hospital | 2026-03-02 | 2026-03-02 | 10 | 6 | 0 | 4 | Delivered | 2026-04-06 | 29 |
| CLS-26-1348 | 03 | Fox Valley Cancer Institute | 2026-03-02 | 2026-03-02 | 6 | 6 | 0 | 0 | Delivered | 2026-04-03 | 22 |
| CLS-26-1358 | 01 | Halsted Memorial Medical Center | 2026-03-06 | 2026-03-04 | 14 | 14 | 0 | 0 | Delivered | 2026-03-30 | 26 |
| CLS-26-1364 | 04 | St. Brendan Regional Medical Center | 2026-03-05 | 2026-03-05 | 22 | 16 | 6 | 0 | Delivered | 2026-04-03 | 22 |
| CLS-26-1370 | 02 | Marquette Shore University Hospital | 2026-03-09 | 2026-03-06 | 10 | 10 | 0 | 0 | Delivered | 2026-04-10 | 25 |
| CLS-26-1392 | 03 | Fox Valley Cancer Institute | 2026-03-11 | 2026-03-09 | 16 | 12 | 4 | 0 | Delivered | 2026-04-13 | 22 |
| CLS-26-1407 | 01 | Halsted Memorial Medical Center | 2026-03-11 | 2026-03-12 | 18 | 14 | 4 | 0 | Delivered | 2026-04-16 | 29 |
| CLS-26-1409 | 04 | St. Brendan Regional Medical Center | 2026-03-13 | 2026-03-12 | 11 | 8 | 3 | 0 | Delivered | 2026-04-23 | 21 |
| CLS-26-1435 | 02 | Marquette Shore University Hospital | 2026-03-16 | 2026-03-16 | 20 | 12 | 0 | 8 | Delivered | 2026-04-20 | 24 |
| CLS-26-1439 | 03 | Fox Valley Cancer Institute | 2026-03-16 | 2026-03-17 | 19 | 16 | 3 | 0 | Delivered | 2026-04-09 | 23 |
| CLS-26-1452 | 01 | Halsted Memorial Medical Center | 2026-03-19 | 2026-03-19 | 14 | 14 | 0 | 0 | Delivered | 2026-04-13 | 25 |
| CLS-26-1458 | 04 | St. Brendan Regional Medical Center | 2026-03-20 | 2026-03-20 | 15 | 12 | 3 | 0 | Delivered | 2026-04-13 | 24 |
| CLS-26-1482 | 02 | Marquette Shore University Hospital | 2026-03-24 | 2026-03-24 | 16 | 16 | 0 | 0 | Delivered | 2026-04-20 | 27 |
| CLS-26-1483 | 03 | Fox Valley Cancer Institute | 2026-03-23 | 2026-03-24 | 14 | 12 | 2 | 0 | Delivered | 2026-04-23 | 25 |
| CLS-26-1500 | 01 | Halsted Memorial Medical Center | 2026-03-27 | 2026-03-27 | 12 | 10 | 2 | 0 | Delivered | 2026-04-29 | 22 |
| CLS-26-1520 | 04 | St. Brendan Regional Medical Center | 2026-03-30 | 2026-03-30 | 12 | 8 | 4 | 0 | Delivered | 2026-05-04 | 23 |
| CLS-26-1526 | 03 | Fox Valley Cancer Institute | 2026-03-30 | 2026-03-31 | 14 | 12 | 2 | 0 | Delivered | 2026-04-23 | 23 |
| CLS-26-1535 | 02 | Marquette Shore University Hospital | 2026-04-02 | 2026-04-02 | 22 | 16 | 0 | 6 | Delivered | 2026-05-20 | 23 |
| CLS-26-1563 | 01 | Halsted Memorial Medical Center | 2026-04-08 | 2026-04-06 | 15 | 10 | 5 | 0 | Delivered | 2026-05-18 | 28 |
| CLS-26-1564 | 03 | Fox Valley Cancer Institute | 2026-04-06 | 2026-04-06 | 8 | 6 | 2 | 0 | Delivered | 2026-05-18 | 28 |
| CLS-26-1565 | 04 | St. Brendan Regional Medical Center | 2026-04-07 | 2026-04-06 | 21 | 16 | 5 | 0 | Delivered | 2026-05-06 | 23 |
| CLS-26-1579 | 02 | Marquette Shore University Hospital | 2026-04-08 | 2026-04-09 | 14 | 14 | 0 | 0 | Delivered | 2026-05-04 | 25 |
| CLS-26-1602 | 01 | Halsted Memorial Medical Center | 2026-04-13 | 2026-04-13 | 6 | 6 | 0 | 0 | Delivered | 2026-05-06 | 23 |
| CLS-26-1603 | 03 | Fox Valley Cancer Institute | 2026-04-13 | 2026-04-13 | 9 | 6 | 3 | 0 | Delivered | 2026-05-06 | 23 |
| CLS-26-1604 | 04 | St. Brendan Regional Medical Center | 2026-04-13 | 2026-04-13 | 17 | 12 | 5 | 0 | Delivered | 2026-05-04 | 21 |
| CLS-26-1644 | 01 | Halsted Memorial Medical Center | 2026-04-20 | 2026-04-20 | 6 | 6 | 0 | 0 | Delivered | 2026-06-04 | 24 |
| CLS-26-1646 | 02 | Marquette Shore University Hospital | 2026-04-20 | 2026-04-20 | 16 | 10 | 0 | 6 | In progress |   |   |
| CLS-26-1647 | 04 | St. Brendan Regional Medical Center | 2026-04-20 | 2026-04-20 | 18 | 14 | 4 | 0 | Delivered | 2026-05-26 | 27 |
| CLS-26-1659 | 03 | Fox Valley Cancer Institute | 2026-04-21 | 2026-04-22 | 12 | 8 | 4 | 0 | Delivered | 2026-05-29 | 24 |
| CLS-26-1690 | 01 | Halsted Memorial Medical Center | 2026-04-27 | 2026-04-27 | 16 | 16 | 0 | 0 | Delivered | 2026-06-01 | 26 |
| CLS-26-1691 | 02 | Marquette Shore University Hospital | 2026-04-27 | 2026-04-27 | 16 | 12 | 0 | 4 | Delivered | 2026-05-22 | 25 |
| CLS-26-1697 | 03 | Fox Valley Cancer Institute | 2026-04-28 | 2026-04-28 | 14 | 10 | 4 | 0 | Delivered | 2026-05-27 | 29 |

… (13 more rows in the original file)

**Sheet: Hold tickets**

| Ticket | Submission | Site no. | Opened | Opened by | Stage found | Reason code | Samples affected | Client emailed | Site answer received | Closed | Charge (USD) | Details |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H-4113 | CLS-26-1017 | 01 | 2026-01-08 | Intake desk | Intake | META | 2 | 2026-01-09 | 2026-01-14 | 2026-01-15 | 85 | Vol. column empty for ILS-01-0171-T1-D1 and ILS-01-0171-N1-D1. Cannot work out total ng, import rejects blank volume. Site to supply. |
| H-4128 | CLS-26-1022 | 03 | 2026-01-12 | Intake desk | Intake | META | 12 | 2026-01-13 | 2026-01-20 | 2026-01-21 | 85 | Dates typed as 03/12/25, 11/12/25 and so on, can't tell day/month on 12 rows. Please confirm order. |
| H-4130 | CLS-26-1047 | 04 | 2026-01-12 | C. Simmons | Intake | META | 12 | 2026-01-13 | 2026-01-20 | 2026-01-21 | 85 | IDs without the leading zeros (ILS-4-41-T1-D1 ...), all 12 rows. Import rejects. Corrected file received. |
| H-4141 | CLS-26-1076 | 03 | 2026-01-16 | C. Simmons | Intake | META | 14 | 2026-01-20 | 2026-01-26 | 2026-01-27 | 85 | IDs come with underscores and no analyte on the end (ILS-03-0091\_T1, ILS-03-0091\_N1 etc), 14 rows. Not the agreed format, import rejects. Site sent corrected file. |
| H-4158 | CLS-26-1029 | 02 | 2026-01-26 | Sequencing ops | Demux | SEQ | 6 | 2026-01-27 | 2026-02-02 | 2026-02-05 | 240 | Pool gave 71% undetermined, nothing assigned to the 6 site-made libraries. i5 on the manifest is reverse complement of what we ask for. Site confirmed, flipped i5 and demuxed again. Data fine. |
| H-4167 | CLS-26-1134 | 02 | 2026-01-26 | Intake desk | Intake | META | 2 | 2026-01-27 | 2026-02-02 | 2026-02-02 | 85 | Sample type blank for ILS-02-0135-T1-D1 and ILS-02-0136-T1-D1. Frozen or FFPE? Different prep. |
| H-4170 | CLS-26-1135 | 04 | 2026-01-27 | C. Simmons | Intake | META | 1 | 2026-01-28 | 2026-02-03 | 2026-02-03 | 85 | Assay not filled in for ILS-04-0048-T1-R1. |
| H-4175 | CLS-26-1132 | 01 | 2026-01-28 | C. Simmons | Accession | SAMPLE | 2 | 2026-01-30 | 2026-02-09 | 2026-02-10 | 24 | Manifest has ILS-01-0178-T1-D1 and ILS-01-0179-T1-D1, tubes in those positions are handwritten ILS-01-0179 and ILS-01-0178. IDs fine on paper, labels and positions don't agree. Asked site which is right. Site confirmed labels, 2 tubes relabeled. |
| H-4185 | CLS-26-1159 | 01 | 2026-01-30 | C. Simmons | Intake | META | 1 | 2026-02-02 | 2026-02-09 | 2026-02-10 | 85 | ILS-01-0182-T1-D1 for WES, matched normal column says 'yes'. Two N1 tubes in box not paired to anything. Need the normal's ID. |
| H-4193 | CLS-26-1179 | 04 | 2026-02-02 | Intake desk | Intake | META | 2 | 2026-02-03 | 2026-02-11 | 2026-02-12 | 85 | Two tumors with matched normal 'TBD'. Both normals are in the box as far as we can see, need it confirmed. |
| H-4197 | CLS-26-1178 | 03 | 2026-02-03 | C. Simmons | Intake | META | 2 | 2026-02-04 | 2026-02-13 | 2026-02-17 | 85 | ILS-03-0096-T1-D1 and ILS-03-0097-T1-D1: matched normal left blank on both, though N1 tubes for both are in the box. Site to confirm the pairs. |
| H-4201 | CLS-26-1179 | 04 | 2026-02-03 | Intake desk | Intake | META | 6 | 2026-02-05 | 2026-02-09 | 2026-02-10 | 85 | Spaces in IDs and letter O for zero in 6 of them (ILS-O4-...). Import rejects. |
| H-4214 | CLS-26-1178 | 03 | 2026-02-04 | C. Simmons | Accession | OTHER | 1 | 2026-02-06 | 2026-02-11 | 2026-02-12 | 85 | ILS-03-0095-T1-D1 was already received in CLS-26-1113. Same ID again, new tube. Repeat or mistake? Site: second aliquot, more material. Renamed D2. |
| H-4226 | CLS-26-1268 | 04 | 2026-02-17 | Intake desk | Intake | OTHER | 1 | 2026-02-18 | 2026-03-02 | 2026-03-03 | 85 | Hospital MRN typed in front of the sample ID on one row. File quarantined and deleted per privacy procedure. Clean manifest requested. |
| H-4235 | CLS-26-1267 | 03 | 2026-02-18 | Intake desk | Accession | SAMPLE | 3 | 2026-02-19 | 2026-02-25 | 2026-02-26 | 36 | 3 tubes labeled with site freezer numbers only (FV-2207, FV-2208, FV-2211), manifest has proper IDs. No way to match. Site sent the key, relabeled. |
| H-4241 | CLS-26-1266 | 01 | 2026-02-23 | Library prep | Library prep | SAMPLE | 2 | 2026-02-24 | 2026-03-05 | 2026-03-09 | 76 | ILS-01-0188-T1-D1 and ILS-01-0190-T1-D1 requant at 3.1 and 4.4 ng/uL on our Qubit, manifest says 28 and 31. Not enough to go on. Replacement aliquots requested, received and passed QC. |
| H-4251 | CLS-26-1306 | 01 | 2026-02-24 | Intake desk | Intake | META | 3 | 2026-02-25 | 2026-03-03 | 2026-03-03 | 85 | Sex not filled in for 3 subjects (ILS-01-0191, ILS-01-0192, ILS-01-0193). Needed for the sex check at data QC. |
| H-4254 | CLS-26-1224 | 02 | 2026-02-26 | Sequencing ops | Demux | SEQ | 2 | 2026-03-02 | 2026-03-09 | 2026-03-20 | 1850 | ILS-02-0142-T1-L1 and ILS-02-0143-T1-L1 share an index pair (both UDI-A11) in one pool. Reads can't be separated. Site re-indexed one library and sent it back, pool rebuilt and re-run. |
| H-4269 | CLS-26-1346 | 02 | 2026-03-04 | Intake desk | Accession | OTHER | 10 | 2026-03-04 | 2026-03-09 | 2026-03-10 | 0 | Box arrived with no dry ice left, logger shows 9 h above 0 C. Waiting on site to say go or no-go. Site says go. We checked 4 tubes, all fine. |
| H-4281 | CLS-26-1364 | 04 | 2026-03-05 | Intake desk | Intake | META | 8 | 2026-03-06 | 2026-03-11 | 2026-03-12 | 85 | Zeros missing again, 8 IDs (ILS-4-xx). Excel may be doing it when they fill down? Corrected file received. |
| H-4290 | CLS-26-1348 | 03 | 2026-03-09 | Library prep | Library prep | SAMPLE | 1 | 2026-03-10 | 2026-03-16 | 2026-03-19 | 38 | ILS-03-0108-T1-D1 went on the manifest at 4.0 ng/uL x 20 uL = 80 ng. Minimum is 10 ng/uL and 250 ng. Site sent a new aliquot, QC ok. |
| H-4297 | CLS-26-1370 | 02 | 2026-03-09 | Intake desk | Intake | META | 1 | 2026-03-10 | 2026-03-18 | 2026-03-19 | 85 | ILS-02-0132-M1-D1 has no normal in box or on manifest. Site says normal was sent before. Found it in CLS-26-1067, linked by hand. |
| H-4303 | CLS-26-1392 | 03 | 2026-03-11 | Intake desk | Intake | OTHER | 2 | 2026-03-12 | 2026-03-20 | 2026-03-23 | 85 | Patient surname typed in the Notes column on 2 rows. File quarantined and deleted per privacy procedure, site asked to send a clean manifest. |
| H-4308 | CLS-26-1392 | 03 | 2026-03-11 | Intake desk | Intake | META | 2 | 2026-03-12 | 2026-03-19 | 2026-03-20 | 85 | While at it, 2 RNA rows have no RIN or DV200 (ILS-03-0110-T1-R1, ILS-03-0111-T1-R1). |
| H-4323 | CLS-26-1392 | 03 | 2026-03-11 | Intake desk | Intake | META | 4 | 2026-03-13 | 2026-03-23 | 2026-03-24 | 85 | Four normals on the manifest as ILS-03-0110-BL, ILS-03-0111-BL and so on instead of N1-D1. Not in our format, import rejects. |
| H-4339 | CLS-26-1407 | 01 | 2026-03-13 | C. Simmons | Accession | SAMPLE | 1 | 2026-03-13 | 2026-03-18 | 2026-03-19 | 38 | Tube F04 cracked in transit, ILS-01-0199-N1-D1 lost. Rest of box fine and frozen. Site sent second aliquot, QC ok. |
| H-4344 | CLS-26-1483 | 03 | 2026-03-26 | C. Simmons | Accession | OTHER | 14 | 2026-03-26 | 2026-03-31 | 2026-03-31 | 0 | No shipper's declaration with the box, held at receiving dock freezer till the site emailed a copy. |
| H-4350 | CLS-26-1500 | 01 | 2026-03-27 | Intake desk | Intake | META | 2 | 2026-03-30 | 2026-04-06 | 2026-04-07 | 85 | ILS-01-0205-T1-D1 and ILS-01-0205-M1-D1 both list normal ILS-01-0207-N1-D1, which is another patient. Typo? Site confirms should be ILS-01-0205-N1-D1 (in box). |
| H-4361 | CLS-26-1435 | 02 | 2026-03-30 | Sequencing ops | Demux | SEQ | 8 | 2026-03-31 | 2026-04-08 | 2026-04-10 | 240 | Same as January, i5 given in the other orientation for all 8 libraries, 68% undetermined. New tech at site used the other column in the kit sheet. Flipped and demuxed again. |
| H-4367 | CLS-26-1409 | 04 | 2026-03-31 | Data QC | Data QC | SEQ | 1 | 2026-04-02 | 2026-04-10 | 2026-04-21 | 410 | ILS-04-0063-N1-D1 reported M, data XX, tumor from same subject is XY. Normal is from another patient. Box and labels agree with manifest. New blood DNA sent, re-prepped and re-run. |
| H-4377 | CLS-26-1520 | 04 | 2026-04-01 | Intake desk | Accession | SAMPLE | 2 | 2026-04-03 | 2026-04-10 | 2026-04-13 | 24 | Manifest IDs fine. Tubes at B01 and B02 both labeled ILS-04-0069-N1-D1, B02 should be ILS-04-0070-N1-D1. Site asked which is which. Relabeled after they checked volumes. |
| H-4389 | CLS-26-1564 | 03 | 2026-04-06 | Intake desk | Intake | META | 1 | 2026-04-07 | 2026-04-17 | 2026-04-20 | 85 | ILS-03-0121-T1-D1 lists ILS-03-0121-N2-D1 as its normal. No N2 in box, on manifest or in LIMS. Site: should read N1. |
| H-4395 | CLS-26-1565 | 04 | 2026-04-07 | C. Simmons | Intake | META | 5 | 2026-04-08 | 2026-04-13 | 2026-04-14 | 85 | 5 RNA rows have no analyte/aliquot on the end (ILS-04-0071-T1 only). Clashes with the DNA rows, import rejects. |
| H-4410 | CLS-26-1565 | 04 | 2026-04-07 | Intake desk | Intake | META | 5 | 2026-04-08 | 2026-04-13 | 2026-04-14 | 85 | Same 5 RNA rows, % tumor says 'see path report'. Need the figure. |
| H-4416 | CLS-26-1563 | 01 | 2026-04-13 | Library prep | Library prep | OTHER | 2 | 2026-04-14 | 2026-04-22 | 2026-04-27 | 76 | ILS-01-0209-T1-R1 and ILS-01-0210-T1-R1 listed on the manifest with RIN 4.8 and 5.1, frozen. Below our minimum of 7, should not have shipped. Site re-extracted and sent replacements, QC ok. |
| H-4430 | CLS-26-1646 | 02 | 2026-04-20 | Intake desk | Intake | META | 4 | 2026-04-21 | 2026-04-27 | 2026-04-28 | 85 | Collection date missing on 4 rows (ILS-02-0170 and ILS-02-0171, T1 and N1). |
| H-4440 | CLS-26-1647 | 04 | 2026-04-20 | C. Simmons | Intake | META | 1 | 2026-04-21 | 2026-04-28 | 2026-04-29 | 85 | ILS-04-0078-T1-D1 matched normal column has the subject number, not a sample ID. Two normals for that subject (N1, N2) in the box. Which one? |
| H-4455 | CLS-26-1535 | 02 | 2026-04-23 | Data QC | Data QC | SEQ | 1 | 2026-04-27 | 2026-05-05 | 2026-05-18 | 410 | ILS-02-0164-T1-D1 reported F, data says XY. Normal for same subject is XX. Tumor tube is someone else's. Box and labels agree with manifest. Fresh aliquot sent, re-prepped and re-run. |
| H-4464 | CLS-26-1690 | 01 | 2026-04-27 | C. Simmons | Intake | META | 1 | 2026-04-28 | 2026-05-05 | 2026-05-06 | 85 | ILS-01-0196-T1-D1 already in LIMS from CLS-26-1358. Site says this is a top-up aliquot of same specimen. Needs a new aliquot number. |
| H-4468 | CLS-26-1659 | 03 | 2026-04-28 | Library prep | Library prep | SAMPLE | 2 | 2026-04-30 | 2026-05-07 | 2026-05-11 | 76 | RNA from ILS-03-0127 and ILS-03-0129 came out at RIN 3.2 and 2.9 here, manifest has 8.1 and 7.9. Degraded on the way or before. Site re-extracted, QC ok. |
| H-4478 | CLS-26-1729 | 01 | 2026-05-06 | Intake desk | Accession | OTHER | 1 | 2026-05-08 | 2026-05-18 | 2026-05-19 | 12 | Position C02 should be ILS-01-0223-N1-D1 per manifest. Tube label reads ILS-01-0223-T1-D1, and so does C01. One of them is wrong. Site checked freezer log, C02 is the normal. Relabeled. |
| H-4493 | CLS-26-1740 | 04 | 2026-05-06 | Intake desk | Intake | META | 2 | 2026-05-07 | 2026-05-13 | 2026-05-14 | 85 | ILS-04-0064-T1-D1 and ILS-04-0064-N1-D1 were both in CLS-26-1409. Site: re-send requested after low coverage, should be D2 on both. |
| H-4499 | CLS-26-1746 | 03 | 2026-05-06 | Intake desk | Intake | META | 1 | 2026-05-07 | 2026-05-11 | 2026-05-12 | 85 | Conc. for ILS-03-0132-N1-D1 typed as 'high'. Need a number. |
| H-4503 | CLS-26-1746 | 03 | 2026-05-08 | C. Simmons | Accession | SAMPLE | 2 | 2026-05-11 | 2026-05-18 | 2026-05-19 | 24 | Labels smeared on ILS-03-0133-T1-D1 and ILS-03-0134-T1-D1, manifest clear but can't tell which tube is which. Site ID'd them by cap color, relabeled. |
| H-4514 | CLS-26-1644 | 01 | 2026-05-11 | Data QC | Data QC | SEQ | 2 | 2026-05-13 | 2026-05-19 | 2026-06-01 | 820 | ILS-01-0215-T1-D1 and ILS-01-0215-N1-D1 genotypes do not match (concordance 0.52). Looks like a swap before it got to us, box and labels agree with manifest. Site traced to extraction batch, fresh aliquots sent, both re-prepped and re-run. |
| H-4522 | CLS-26-1733 | 02 | 2026-05-11 | Library prep | Library prep | SAMPLE | 1 | 2026-05-12 | 2026-05-20 | 2026-05-26 | 38 | ILS-02-0178-N1-D1 manifest says 44 ng/uL, we read 5.2. Very little in tube. Replacement sent, QC ok. |
| H-4528 | CLS-26-1646 | 02 | 2026-05-14 | Sequencing ops | Demux | SEQ | 2 | 2026-05-18 | 2026-05-26 | 2026-06-08 | 1850 | Index clash, ILS-02-0170-T1-L1 and ILS-02-0172-T1-L1 both UDI-A03, same pool. One re-indexed by site, pool rebuilt and re-run. |
| H-4531 | CLS-26-1822 | 01 | 2026-05-20 | Intake desk | Intake | META | 1 | 2026-05-21 | 2026-05-29 | 2026-06-01 | 85 | ILS-01-0234-T1-D1 is WES, matched normal blank, no N1 for 0234 anywhere on the manifest or in the box. Site: blood was drawn, left out of the box. Coming with the next one. |
| H-4544 | CLS-26-1822 | 01 | 2026-05-20 | C. Simmons | Intake | META | 1 | 2026-05-21 | 2026-05-27 | 2026-05-28 | 85 | % tumor blank for ILS-01-0235-T1-D1. |
| H-4557 | CLS-26-1833 | 03 | 2026-05-22 | Intake desk | Intake | META | 2 | 2026-05-26 | 2026-06-02 | 2026-06-03 | 85 | ILS-03-0144-T1-D1 is on the manifest twice, positions A07 and A08, two tubes. Site: second is another aliquot, should be D2. |
| H-4572 | CLS-26-1833 | 03 | 2026-05-22 | C. Simmons | Intake | SAMPLE | 1 | 2026-05-26 | 2026-06-01 | 2026-06-03 | 38 | Seen on the manifest this time: ILS-03-0147-T1-D1 at 6.2 ng/uL, minimum is 10. Site concentrated a second aliquot and sent it, QC ok. |
| H-4575 | CLS-26-1828 | 02 | 2026-05-27 | Library prep | Library prep | SEQ | 2 | 2026-05-28 | 2026-06-04 | 2026-06-08 | 85 | Spotted at pooling this time: ILS-02-0190-T1-L1 and ILS-02-0185-T1-L1 have the same i7 and i5. Can't go in one pool. Site re-indexed 0185 and sent it over. |
| H-4581 | CLS-26-1871 | 04 | 2026-05-28 | Intake desk | Intake | META | 10 | 2026-05-29 | 2026-06-03 | 2026-06-04 | 85 | IDs without leading zeros again, all 10 rows (ILS-4-91-T1-D1 ...). Import rejects. Corrected file received. |
| H-4597 | CLS-26-1871 | 04 | 2026-05-28 | C. Simmons | Intake | META | 1 | 2026-05-29 | 2026-06-03 | 2026-06-04 | 85 | No collection date for 4-95 N1. |

**Sheet: About this export**

| Project | ILS24, Inland Lakes Sarcoma Consortium |
|---|---|
| Pulled by | Gary Tesfaye, Client Services |
| Pulled on | 2026-06-09 |
| Submissions | All boxes received 2026-01-05 to 2026-05-29 |
| Hold tickets | All tickets opened on those boxes. All were closed as of the export date. |
| Net turnaround | Calendar days from box received to data delivered, less days on hold. Days with more than one open ticket are counted once. |
| Reason codes | META = manifest or metadata, SAMPLE = tube or material, SEQ = found in sequencing or data, OTHER = anything else. Picked by whoever opens the ticket. |
| Client emailed | Date the hold email went to the project contact (one contact on file: Delia Nelson). |
| Charge | Billed to the project under the rates in the Submission Guide, section 6. |

## ILSC\_specimen\_ID\_convention\_v1.1.docx

[Open the file](inputs/ILSC_specimen_ID_convention_v1.1.docx) · Word document, 37 KB

#### Subject and specimen ID convention

Inland Lakes Sarcoma Consortium (ILSC), protocol ILS24  
Version 1.1, in force from 16 September 2024  
Owner: Delia Nelson, program manager. Approved by Opal Jacobs, MD, steering group chair.

##### 1. Format

Every tube that leaves a site carries one ID in this form, and the same ID goes on the manifest:

**ILS-SS-NNNN-Xn-Yn for example ILS-02-0147-T1-D1**

| Part | Meaning              | Rules                                                                                                                                                        |
|------|----------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|
| ILS  | Study                | Always ILS                                                                                                                                                   |
| SS   | Site number          | Two digits, 01 to 04                                                                                                                                         |
| NNNN | Subject number       | Four digits with leading zeros, given in order of consent at the site. Never reused.                                                                         |
| Xn   | Specimen             | T = primary tumor, M = metastasis, N = normal, then 1, 2, 3 for each separate specimen                                                                       |
| Yn   | Material and aliquot | D = DNA, R = RNA, L = library made by the site, then the aliquot number. Every extra tube or re-send of the same material takes the next number: D1, D2, D3. |

The first three parts (ILS-02-0147) are the subject ID.

##### 2. Examples

| ID                | What it is                                             |
|-------------------|--------------------------------------------------------|
| ILS-01-0012-T1-D1 | Site 01, subject 12, primary tumor, DNA, first aliquot |
| ILS-01-0012-N1-D1 | The matched normal (blood) for the same subject        |
| ILS-01-0012-T1-D2 | Second aliquot of the same tumor DNA                   |
| ILS-03-0045-M1-R1 | Site 03, subject 45, first metastasis, RNA             |

##### 3. Privacy

No names, initials, medical record numbers, dates of birth or hospital accession numbers on tubes, boxes, manifests or emails to the lab. The link between subject ID and patient stays at the site. Collection date and reported sex may be shared, as covered by the consent form.

##### 4. Sites and coordinators

| Site | Hospital                                           | Coordinator    | Sends                            |
|------|----------------------------------------------------|----------------|----------------------------------|
| 01   | Halsted Memorial Medical Center, Chicago, IL       | Keisha Freeman | DNA, RNA                         |
| 02   | Marquette Shore University Hospital, Milwaukee, WI | Jason Lopez    | DNA, site-made RNA-seq libraries |
| 03   | Fox Valley Cancer Institute, Aurora, IL            | Ama Grant      | DNA, RNA                         |
| 04   | St. Brendan Regional Medical Center, Rockford, IL  | Reggie Butler  | DNA, RNA                         |

##### 5. Who does what

- Site coordinators assign subject numbers, label tubes and fill in the manifest. One coordinator per site, with a lab tech covering for leave.

- The program manager is the contact for the sequencing lab, gets the hold emails and passes them to the sites.

- Changes to this document go through the steering group, which meets every second month.

## manifest\_site01\_Halsted\_May2026.xlsx

[Open the file](inputs/manifest_site01_Halsted_May2026.xlsx) · Excel workbook, 7 KB

**Sheet: Manifest**

| CORWITH GENOMICS SERVICES   SAMPLE MANIFEST |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Form GS-14 rev C. One line per tube. Email on day of shipment and put a printed copy in the box. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Project |   |   | ILS24 |   |   |   |   |   |   |   |   |   |   |   |
| Site |   |   | Halsted Memorial Medical Center |   |   |   |   |   |   |   |   |   |   |   |
| Sent by |   |   | Keisha Freeman |   |   |   |   |   |   |   |   |   |   |   |
| Date shipped |   |   | 2026-05-18 |   |   |   |   |   |   |   |   |   |   |   |
| No. of samples |   |   | 12 |   |   |   |   |   |   |   |   |   |   |   |
| Quantified by |   |   | Qubit |   |   |   |   |   |   |   |   |   |   |   |
| Corwith submission no. (lab use) |   |   | CLS-26-1822 |   |   |   |   |   |   |   |   |   |   |   |
| Sample ID | Patient | T / N | Sample type | DNA/RNA | Test | Conc (ng/uL) | Vol (uL) | Collected | % tumor | Sex | RIN or DV200 | Matched normal | Box pos | Notes |
| ILS-01-0231-T1-D1 | ILS-01-0231 | T | Frozen | DNA | WES | 48.2 | 40 | 2026-04-28 | 65 | F |   | ILS-01-0231-N1-D1 | A01 |   |
| ILS-01-0231-N1-D1 | ILS-01-0231 | N | Blood | DNA | WES | 61 | 50 | 2026-04-28 |   | F |   |   | A02 |   |
| ILS-01-0232-T1-D1 | ILS-01-0232 | T | Frozen | DNA | WES | 33.7 | 40 | 2026-04-30 | 50 | M |   | ILS-01-0232-N1-D1 | A03 |   |
| ILS-01-0232-N1-D1 | ILS-01-0232 | N | Blood | DNA | WES | 57.4 | 50 | 2026-04-30 |   | M |   |   | A04 |   |
| ILS-01-0234-T1-D1 | ILS-01-0234 | T | Frozen | DNA | WES | 29.5 | 40 | 2026-05-05 | 70 | F |   |   | A05 |   |
| ILS-01-0235-T1-D1 | ILS-01-0235 | T | FFPE | DNA | WES | 22.8 | 45 | 2026-05-06 |   | M |   | ILS-01-0235-N1-D1 | A06 |   |
| ILS-01-0235-N1-D1 | ILS-01-0235 | N | Blood | DNA | WES | 49.9 | 50 | 2026-05-07 |   | M |   |   | A07 |   |
| ILS-01-0237-T1-D1 | ILS-01-0237 | T | Frozen | DNA | WES | 41.3 | 40 | 2026-05-12 | 80 | F |   | ILS-01-0237-N1-D1 | A08 |   |
| ILS-01-0237-N1-D1 | ILS-01-0237 | N | Blood | DNA | WES | 66.2 | 50 | 2026-05-12 |   | F |   |   | A09 |   |
| ILS-01-0231-T1-R1 | ILS-01-0231 | T | Frozen | RNA | RNA-seq | 84 | 25 | 2026-04-28 | 65 | F | 8.4 |   | B01 |   |
| ILS-01-0232-T1-R1 | ILS-01-0232 | T | Frozen | RNA | RNA-seq | 71.5 | 25 | 2026-04-30 | 50 | M | 7.9 |   | B02 |   |
| ILS-01-0237-T1-R1 | ILS-01-0237 | T | Frozen | RNA | RNA-seq | 95.1 | 25 | 2026-05-12 | 80 | F | 8.8 |   | B03 |   |

## manifest\_site02\_MarquetteShore\_May2026.xlsx

[Open the file](inputs/manifest_site02_MarquetteShore_May2026.xlsx) · Excel workbook, 8 KB

**Sheet: Manifest**

| CORWITH GENOMICS SERVICES   SAMPLE MANIFEST |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Form GS-14 rev C. One line per tube. Email on day of shipment and put a printed copy in the box. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Project |   |   | ILS24 |   |   |   |   |   |   |   |   |   |   |   |
| Site |   |   | Marquette Shore University Hospital |   |   |   |   |   |   |   |   |   |   |   |
| Sent by |   |   | Jason Lopez |   |   |   |   |   |   |   |   |   |   |   |
| Date shipped |   |   | 2026-05-19 |   |   |   |   |   |   |   |   |   |   |   |
| No. of samples |   |   | 13 |   |   |   |   |   |   |   |   |   |   |   |
| Quantified by |   |   | Qubit |   |   |   |   |   |   |   |   |   |   |   |
| Corwith submission no. (lab use) |   |   | CLS-26-1828 |   |   |   |   |   |   |   |   |   |   |   |
| Sample ID | Patient | T / N | Sample type | DNA/RNA | Test | Conc (ng/uL) | Vol (uL) | Collected | % tumor | Sex | RIN or DV200 | Matched normal | Box pos | Notes |
| ILS-02-0188-T1-D1 | ILS-02-0188 | Tumor | Frozen | DNA | WES | 38.6 | 50 | 2026-04-27 | 60 | M |   | ILS-02-0188-N1-D1 | A01 |   |
| ILS-02-0188-N1-D1 | ILS-02-0188 | Normal | Blood | DNA | WES | 52.3 | 60 | 2026-04-27 |   | M |   |   | A02 |   |
| ILS-02-0190-T1-D1 | ILS-02-0190 | Tumor | Frozen | DNA | WES | 44.1 | 50 | 2026-05-01 | 75 | F |   | ILS-02-0190-N1-D1 | A03 |   |
| ILS-02-0190-N1-D1 | ILS-02-0190 | Normal | Blood | DNA | WES | 70.8 | 60 | 2026-05-01 |   | F |   |   | A04 |   |
| ILS-02-0191-T1-D1 | ILS-02-0191 | Tumor | FFPE | DNA | WES | 19.6 | 60 | 2026-05-04 | 40 | F |   | ILS-02-0191-N1-D1 | A05 |   |
| ILS-02-0191-N1-D1 | ILS-02-0191 | Normal | Blood | DNA | WES | 47.5 | 60 | 2026-05-06 |   | F |   |   | A06 |   |
| ILS-02-0162-M1-D1 | ILS-02-0162 | Met | Frozen | DNA | WES | 35.2 | 50 | 2026-05-08 | 55 | M |   | ILS-02-0162-N1-D1 | A07 | lung met, normal sent in CLS-26-1482 |
| ILS-02-0188-T1-L1 | ILS-02-0188 | Tumor | Frozen | library | RNA-seq | see Libraries | see Libraries | 2026-04-27 | 60 | M |   |   | B01 |   |
| ILS-02-0190-T1-L1 | ILS-02-0190 | Tumor | Frozen | library | RNA-seq | see Libraries | see Libraries | 2026-05-01 | 75 | F |   |   | B02 |   |
| ILS-02-0191-T1-L1 | ILS-02-0191 | Tumor | FFPE | library | RNA-seq | see Libraries | see Libraries | 2026-05-04 | 40 | F |   |   | B03 |   |
| ILS-02-0162-M1-L1 | ILS-02-0162 | Met | Frozen | library | RNA-seq | see Libraries | see Libraries | 2026-05-08 | 55 | M |   |   | B04 |   |
| ILS-02-0185-T1-L1 | ILS-02-0185 | Tumor | Frozen | library | RNA-seq | see Libraries | see Libraries | 2026-04-20 | 70 | F |   |   | B05 |   |
| ILS-02-0186-T1-L1 | ILS-02-0186 | Tumor | Frozen | library | RNA-seq | see Libraries | see Libraries | 2026-04-22 | 45 | M |   |   | B06 |   |

**Sheet: Libraries**

| Site-made RNA-seq libraries |   |   |   |   |   |
|---|---|---|---|---|---|
| Library | Pool | Conc (nM) | Vol (uL) | i7 | i5 |
| ILS-02-0188-T1-L1 | MSU-P14 | 4.1 | 25 | GTGAGACCGA | ACCTAGTTCT |
| ILS-02-0190-T1-L1 | MSU-P14 | 3.8 | 25 | TGTACGCACC | TCGGATGAAG |
| ILS-02-0191-T1-L1 | MSU-P14 | 2.9 | 25 | ACGTCACGGA | ACCTACAGCG |
| ILS-02-0162-M1-L1 | MSU-P14 | 4.4 | 25 | TAACGCCGTC | GGTCTAGCTT |
| ILS-02-0185-T1-L1 | MSU-P14 | 5 | 25 | TGTACGCACC | TCGGATGAAG |
| ILS-02-0186-T1-L1 | MSU-P14 | 3.6 | 25 | AGGATACCAA | GTCAACCGTG |
| Index kit: UDI set A. Quantified by qPCR. |   |   |   |   |   |

## manifest\_site03\_FoxValley\_May2026.xlsx

[Open the file](inputs/manifest_site03_FoxValley_May2026.xlsx) · Excel workbook, 7 KB

**Sheet: Manifest**

| CORWITH GENOMICS SERVICES   SAMPLE MANIFEST |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Form GS-14 rev C. One line per tube. Email on day of shipment and put a printed copy in the box. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Project |   |   | ILS24 |   |   |   |   |   |   |   |   |   |   |   |
| Site |   |   | Fox Valley Cancer Institute |   |   |   |   |   |   |   |   |   |   |   |
| Sent by |   |   | Ama Grant |   |   |   |   |   |   |   |   |   |   |   |
| Date shipped |   |   | 2026-05-20 |   |   |   |   |   |   |   |   |   |   |   |
| No. of samples |   |   | 14 |   |   |   |   |   |   |   |   |   |   |   |
| Quantified by |   |   | Qubit |   |   |   |   |   |   |   |   |   |   |   |
| Corwith submission no. (lab use) |   |   | CLS-26-1833 |   |   |   |   |   |   |   |   |   |   |   |
| Sample ID | Patient | T / N | Sample type | DNA/RNA | Test | Conc (ng/uL) | Vol (uL) | Collected | % tumor | Sex | RIN or DV200 | Matched normal | Box pos | Notes |
| ILS-03-0141-T1-D1 | ILS-03-0141 | tumor | frozen | DNA | Exome | 36 ng/ul | 50 ul | Apr 29 2026 | 60% | Female |   | ILS-03-0141-N1-D1 | A01 |   |
| ILS-03-0141-N1-D1 | ILS-03-0141 | normal | blood | DNA | Exome | 58 ng/ul | 50 ul | Apr 29 2026 |   | Female |   |   | A02 |   |
| ILS-03-0143-T1-D1 | ILS-03-0143 | tumor | frozen | DNA | Exome | 42 ng/ul | 50 ul | May 4 2026 | 70% | Male |   | ILS-03-0143-N1-D1 | A03 |   |
| ILS-03-0143-N1-D1 | ILS-03-0143 | normal | blood | DNA | Exome | 63 ng/ul | 50 ul | May 4 2026 |   | Male |   |   | A04 |   |
| ILS-03-0146-T1-D1 | ILS-03-0146 | tumor | FFPE | DNA | Exome | 24 ng/ul | 50 ul | May 8 2026 | 35% | Female |   | ILS-03-0146-N1-D1 | A05 |   |
| ILS-03-0146-N1-D1 | ILS-03-0146 | normal | blood | DNA | Exome | 55 ng/ul | 50 ul | May 11 2026 |   | Female |   |   | A06 |   |
| ILS-03-0144-T1-D1 | ILS-03-0144 | tumor | frozen | DNA | Exome | 31 ng/ul | 50 ul | May 6 2026 | 80% | Male |   | ILS-03-0144-N1-D1 | A07 |   |
| ILS-03-0144-T1-D1 | ILS-03-0144 | tumor | frozen | DNA | Exome | 29 ng/ul | 50 ul | May 6 2026 | 80% | Male |   | ILS-03-0144-N1-D1 | A08 |   |
| ILS-03-0144-N1-D1 | ILS-03-0144 | normal | blood | DNA | Exome | 67 ng/ul | 50 ul | May 6 2026 |   | Male |   |   | A09 |   |
| ILS-03-0147-T1-D1 | ILS-03-0147 | tumor | frozen | DNA | Exome | 6.2 ng/ul | 50 ul | May 12 2026 | 50% | Female |   | ILS-03-0147-N1-D1 | A10 |   |
| ILS-03-0147-N1-D1 | ILS-03-0147 | normal | blood | DNA | Exome | 51 ng/ul | 50 ul | May 12 2026 |   | Female |   |   | A11 |   |
| ILS-03-0141-T1-R1 | ILS-03-0141 | tumor | frozen | RNA | RNA-seq | 88 ng/ul | 20 ul | Apr 29 2026 | 60% | Female | RIN 8.1 |   | A12 |   |
| ILS-03-0143-T1-R1 | ILS-03-0143 | tumor | frozen | RNA | RNA-seq | 76 ng/ul | 20 ul | May 4 2026 | 70% | Male | RIN 7.6 |   | B01 |   |
| ILS-03-0146-T1-R1 | ILS-03-0146 | tumor | FFPE | RNA | RNA-seq | 65 ng/ul | 25 ul | May 8 2026 | 35% | Female | DV200 52% |   | B02 |   |

## manifest\_site04\_StBrendan\_May2026.xlsx

[Open the file](inputs/manifest_site04_StBrendan_May2026.xlsx) · Excel workbook, 6 KB

**Sheet: Manifest**

| CORWITH GENOMICS SERVICES   SAMPLE MANIFEST |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Form GS-14 rev C. One line per tube. Email on day of shipment and put a printed copy in the box. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Project |   |   | ILS24 |   |   |   |   |   |   |   |   |   |   |   |
| Site |   |   | St. Brendan Regional Medical Center |   |   |   |   |   |   |   |   |   |   |   |
| Sent by |   |   | Reggie Butler |   |   |   |   |   |   |   |   |   |   |   |
| Date shipped |   |   | 2026-05-26 |   |   |   |   |   |   |   |   |   |   |   |
| No. of samples |   |   | 10 |   |   |   |   |   |   |   |   |   |   |   |
| Quantified by |   |   | Qubit |   |   |   |   |   |   |   |   |   |   |   |
| Corwith submission no. (lab use) |   |   | CLS-26-1871 |   |   |   |   |   |   |   |   |   |   |   |
| Sample ID | Patient | T / N | Sample type | DNA/RNA | Test | Conc (ng/uL) | Vol (uL) | Collected | % tumor | Sex | RIN or DV200 | Matched normal | Box pos | Notes |
| ILS-4-91-T1-D1 | ILS-4-91 | T | Frozen | DNA | WES | 27.9 | 50 | 2026-05-11 | 55 | M |   | ILS-4-91-N1-D1 | A01 |   |
| ILS-4-91-N1-D1 | ILS-4-91 | N | Blood EDTA | DNA | WES | 45 | 50 | 2026-05-11 |   | M |   |   | A02 |   |
| ILS-4-92-T1-D1 | ILS-4-92 | T | FFPE | DNA | WES | 18.4 | 60 | 2026-05-12 | 40 | F |   | ILS-4-92-N1-D1 | A03 |   |
| ILS-4-92-N1-D1 | ILS-4-92 | N | Blood EDTA | DNA | WES | 53.6 | 50 | 2026-05-14 |   | F |   |   | A04 |   |
| ILS-4-95-T1-D1 | ILS-4-95 | T | Frozen | DNA | WES | 39.2 | 50 | 2026-05-18 | 65 | F |   | ILS-4-95-N1-D1 | A05 |   |
| ILS-4-95-N1-D1 | ILS-4-95 | N | Blood EDTA | DNA | WES | 48.7 | 50 |   |   | F |   |   | A06 |   |
| ILS-4-96-T1-D1 | ILS-4-96 | T | Frozen | DNA | WES | 34.4 | 50 | 2026-05-20 | 75 | M |   | ILS-4-96-N1-D1 | A07 |   |
| ILS-4-96-N1-D1 | ILS-4-96 | N | Blood EDTA | DNA | WES | 60.1 | 50 | 2026-05-20 |   | M |   |   | A08 |   |
| ILS-4-91-T1-R1 | ILS-4-91 | T | Frozen | RNA | RNA | 68 | 25 | 2026-05-11 | 55 | M | 7.4 |   | A09 | RIN |
| ILS-4-95-T1-R1 | ILS-4-95 | T | Frozen | RNA | RNA | 79.3 | 25 | 2026-05-18 | 65 | F | 8 |   | A10 | RIN |
