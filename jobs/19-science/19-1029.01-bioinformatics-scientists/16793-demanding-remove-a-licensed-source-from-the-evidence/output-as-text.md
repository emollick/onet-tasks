# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## praxaline\_exit\_memo.docx

[Open the file](output/praxaline_exit_memo.docx) · Word document, 39 KB

**To:** Dana Palmer **Copy:** Lawrence Garrett, Rachel Hanson **Date:** 17 November 2026

#### Decisions

1.  **Delete 51 of 89 studies and 1,189 of 1,867 evidence rows by 31 December.** 38 studies and 678 rows stay. Do not delete by the source label alone. That would miss Praxaline content in 11 studies labelled as public or our own (up to \$27,500 in damages at \$2,500 a study), and it would delete two studies that are ours, NB-418 and NB-144.

2.  **Release 190 of the 252 calls as Supported in January.** 56 lose their support, which our rules call Retired. Another six are Conflicted: one study we processed ourselves points the opposite way. None of those 62 can be cited.

3.  **Approve six reruns, 87 of the 90 hours.** We expect them to bring back 29 of the 56 lost calls. Until each rerun has loaded and its calls are rechecked, those 29 are Pending, which also means not citable.

4.  **Warn five project leads this week.** Eleven primary markers in live projects cannot be cited now.

#### Primary markers that cannot be cited (Rachel)

| **Project** | **Client, due date**           | **May return by the 18 December freeze**                  | **Will not return under the plan**       |
|-------------|--------------------------------|-----------------------------------------------------------|------------------------------------------|
| P-2214      | Corvina Bio, 22 Jan            | TIMP1 (ulcerative colitis), IFNG (Crohn's)                | None                                     |
| P-2240      | Osterley Biologics, 29 Jan     | None                                                      | WIF1 (rheumatoid arthritis): conflicting |
| P-2207      | Aldermoor Therapeutics, 12 Feb | LCN2, LORICRIN, MX1 (psoriasis), ICOS (atopic dermatitis) | TNFAIP3 (atopic dermatitis): conflicting |
| P-2231      | Linden & Marsh Pharma, 5 Mar   | None                                                      | IFIT3, MARCHF1 (lupus)                   |
| P-2243      | Tamsin Immunology, 16 Apr      | BCL2 (ulcerative colitis)                                 | TNFAIP3 (atopic dermatitis): conflicting |

The other 37 primary markers in live projects can be cited. Reports delivered to clients before 31 December need no change. Work delivered after that date must rest on the new list. Secondary markers are on the Calls sheet of the workbook.

#### The rerun plan

| **Order** | **Study**                                        | **Hours**   | **Calls back** | **Primary markers among them**     |
|-----------|--------------------------------------------------|-------------|----------------|------------------------------------|
| 1         | GSE904823, psoriasis                             | 11          | 4              | LCN2, LORICRIN, MX1                |
| 2         | GSE906623, ulcerative colitis                    | 21          | 7              | TIMP1, BCL2                        |
| 3         | GSE906394, atopic dermatitis                     | 9           | 3              | ICOS                               |
| 4 to 6    | GSE908272, GSE907679, GSE908328, Crohn's disease | 17 + 20 + 9 | 15 together    | IFNG (needs both of the first two) |

**What it gets back:** 7 of the 9 lost primary markers, 15 secondary ones and 7 that no live project uses. On the priority scale in our evidence rules that is 65 of 101 points. I tested every combination of the usable studies within 90 hours, and the next best scores 62.

**What it does not:** 27 calls stay Retired, including IFIT3 and MARCHF1. No lupus or rheumatoid arthritis call comes back. Reruns cannot clear the six conflicts, because the opposing rows are in data we keep.

**Left out on purpose:** the two dbGaP studies need approved access, and I found no approval in the folder. GSE911362 is the cheapest at 8 hours, but 55 of its 61 samples are a study we already hold. GSE909438 and E-GEOD-909438 are the same study listed twice.

#### How sure I am

- **Very sure: what goes and what stays.** I traced every row to the file it was loaded from and tested the deletion on a copy. The list reflects the 6 November database. Anything loaded since needs the same check.

- **Sure, if you accept two corrections: the 190.** One psoriasis study (GSE910426) was entered back to front and one lupus study (GSE910615) was not on the log scale. The data show both errors clearly. Without those two studies, 26 Supported calls would fall.

- **Thin in places.** 95 of the 190 rest on exactly two studies. 11 depend on NB-418, whose only copy here came back through Praxaline. For NB-418 and the six E-MTAB studies there are no IDs to check for shared people.

- **Doubtful: the six conflicts.** The six opposing rows carry identical error and significance values, which six unrelated results should not. The rule still makes the calls Conflicted. If the rows prove wrong, TNFAIP3 and WIF1 would be Supported again.

- **Least sure: the 29.** Treat this as an upper estimate. Where we and Praxaline hold the same study, our own runs list only about a third of the genes theirs do. 22 of the 29 depend on a single rerun, and only three hours are spare.

#### What I need from you

| **Who**  | **What**                                                                                                                                                                                                                                                                                                              | **By** |
|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------|
| Dana     | Approve the six reruns. Name someone to trace the six opposing rows before the freeze.                                                                                                                                                                                                                                | 20 Nov |
| Earl     | Confirm the raw files. For four of the six (all but GSE906623 and GSE908328) the file type does not fit the platform on record, so the hours may be off. Say whether we already hold dbGaP approval: if so, a better plan exists (73 points).                                                                         | 20 Nov |
| Earl     | Check whether the genes filled in from Praxaline in May 2025 can be taken from our own runs. That could return six more calls without a full rerun.                                                                                                                                                                   | 27 Nov |
| Lawrence | Decide whether the rerun forecasts (orange in the workbook, and in this memo) may be kept. They were worked out from Praxaline's numbers, so I suggest clearing them by 31 December. Confirm that we relabel NB-418 and NB-144, which still carry Praxaline IDs. Your signed certification is due by 30 January 2027. | 11 Dec |
| Pedro    | Stop the Praxaline feed. Export NB-418 and NB-144 from the Praxaline platform. Then follow the checklist in the workbook, including backups and source files.                                                                                                                                                         | 31 Dec |

## praxaline\_exit\_record.xlsx

[Open the file](output/praxaline_exit_record.xlsx) · Excel workbook, 204 KB

**Sheet: Summary**

| Praxaline exit: evidence database record |   |   |   |   |
|---|---|---|---|---|
| Built from evidence\_db\_2026-11-06.sqlite. Rules: TI-SOP-031 v5. Licence: PDI-MSA-2019-0447, term ends 31 December 2026. Counts below are live formulas. |   |   |   |   |
| 1. What goes and what stays | Studies | Evidence rows |   |   |
| Delete: Praxaline's versions of public studies (D1) | 32 | 700 |   |   |
| Delete: Studies Praxaline generated (D2) | 12 | 298 |   |   |
| Delete: Labelled GEO, loaded from Praxaline (D3) | 6 | 102 |   |   |
| Delete: Pooled analysis that used Praxaline studies (D5) | 1 | 45 |   |   |
| Delete: Gap-fill rows inside four studies we keep (D4) | 0 | 44 |   |   |
| Total to delete | 51 | 1189 |   |   |
| Keep: Public studies we processed ourselves (K1) | 28 | 480 |   |   |
| Keep: Northbend's own studies (K2) | 7 | 106 |   |   |
| Keep: Northbend studies uploaded to Praxaline (K3) | 2 | 57 |   |   |
| Keep: Pooled analysis of studies we keep (K4) | 1 | 35 |   |   |
| Total to keep | 38 | 678 |   |   |
| All records | 89 | 1867 |   |   |
| 2. January calls on our own evidence | All calls | Primary in a live project | Secondary only | No live project |
| Supported (can be cited) | 190 | 37 | 83 | 70 |
| Conflicted (cannot be cited) | 6 | 2 | 2 | 2 |
| Retired (cannot be cited) | 56 | 9 | 28 | 19 |
| Total | 252 | 48 | 113 | 91 |
| of Retired: expected back under the rerun plan (Pending) | 29 | 7 | 15 | 7 |
| of Retired: not coming back under the plan | 27 | 2 | 13 | 12 |
| 3. Rerun plan | Value |   |   |   |
| Studies to rerun | 6 |   |   |   |
| Hours used, of 90 | 87 |   |   |   |
| Priority score expected back | 65 |   |   |   |
| Priority score of all 56 lost calls | 101 |   |   |   |
| 4. Where to find things |   |   |   |   |
| Studies | 89 studies: action, reason, licence clause |   |   |   |
| Evidence rows | 1,867 rows: action and reason; values for kept rows only |   |   |   |
| Calls | 252 calls: status, why, studies behind each |   |   |   |
| Projects | Primary markers in live projects, those we cannot cite first |   |   |   |
| Rerun plan | 26 queue entries, the six chosen, fallbacks (planning) |   |   |   |
| What comes back | 56 calls that lose support and what the plan does for each (planning) |   |   |   |
| Corrections | Data errors found and how each was handled |   |   |   |
| Shared people | Studies that cannot count as two |   |   |   |
| Deletion checklist | Steps, test query and sign-off columns |   |   |   |
| 5. Read this before filing |   |   |   |   |
| Orange cells and tabs are planning content worked out from Praxaline's numbers. Clear or replace them by 31 December unless Legal agrees they can stay. |   |   |   |   |
| For deleted records the workbook holds identifiers and reasons only (clause 7.4). It can be filed once the orange content is dealt with. |   |   |   |   |
| Priority score: 5 if primary in any live project, 2 if only secondary, 0 if unused. Live projects: P-2207, P-2214, P-2231, P-2240, P-2243. |   |   |   |   |
| Nothing has been changed in the database. Statuses here are what the rule gives; the release itself still has to be updated. |   |   |   |   |

**Sheet: Studies**

| Every study in the database: what goes and what stays |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Clause numbers refer to the Praxaline termination terms (PDI-MSA-2019-0447). Reason codes are the same on the Evidence rows sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| For deleted studies only the record identifiers are kept (clause 7.4). Condition, study size, title, platform and public-study match are left out on purpose. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Study key | Accession in database | Source label in database | Action | Reason code | Reason | Licence clause | Evidence rows | Rows to delete | Rows kept | Condition | Cases | Controls | Counts as a primary study? | Shares people with | Correction |
| ST0001 | PX-20334 | Praxaline | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 | 29 | 29 | 0 |   |   |   |   |   |   |
| ST0002 | PX-23176 | Praxaline | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 | 19 | 19 | 0 |   |   |   |   |   |   |
| ST0003 | PX-21479 | Praxaline | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 | 22 | 22 | 0 |   |   |   |   |   |   |
| ST0005 | PX-23575 | Praxaline | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 | 16 | 16 | 0 |   |   |   |   |   |   |
| ST0007 | PX-21778 | Praxaline | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 | 22 | 22 | 0 |   |   |   |   |   |   |
| ST0009 | PX-23055 | Praxaline | Delete | D2 | Study generated by Praxaline. | 1.1, 7.1 | 27 | 27 | 0 |   |   |   |   |   |   |
| ST0010 | PX-20846 | Praxaline | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 | 23 | 23 | 0 |   |   |   |   |   |   |
| ST0012 | PX-22207 | Praxaline | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 | 17 | 17 | 0 |   |   |   |   |   |   |
| ST0016 | PX-20732 | Praxaline | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 | 25 | 25 | 0 |   |   |   |   |   |   |
| ST0017 | PX-21315 | Praxaline | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 | 32 | 32 | 0 |   |   |   |   |   |   |
| ST0019 | PX-22800 | Praxaline | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 | 18 | 18 | 0 |   |   |   |   |   |   |
| ST0020 | PX-23205 | Praxaline | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 | 13 | 13 | 0 |   |   |   |   |   |   |
| ST0022 | PX-22519 | Praxaline | Delete | D2 | Study generated by Praxaline. | 1.1, 7.1 | 19 | 19 | 0 |   |   |   |   |   |   |
| ST0023 | PX-21647 | Praxaline | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 | 25 | 25 | 0 |   |   |   |   |   |   |
| ST0026 | PX-22284 | Praxaline | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 | 28 | 28 | 0 |   |   |   |   |   |   |
| ST0027 | PX-20460 | Praxaline | Delete | D2 | Study generated by Praxaline. | 1.1, 7.1 | 29 | 29 | 0 |   |   |   |   |   |   |
| ST0028 | PX-22902 | Praxaline | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 | 22 | 22 | 0 |   |   |   |   |   |   |
| ST0029 | PX-22030 | Praxaline | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 | 18 | 18 | 0 |   |   |   |   |   |   |
| ST0031 | PX-21395 | Praxaline | Delete | D2 | Study generated by Praxaline. | 1.1, 7.1 | 25 | 25 | 0 |   |   |   |   |   |   |
| ST0032 | PX-20674 | Praxaline | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 | 23 | 23 | 0 |   |   |   |   |   |   |
| ST0033 | PX-21321 | Praxaline | Delete | D2 | Study generated by Praxaline. | 1.1, 7.1 | 29 | 29 | 0 |   |   |   |   |   |   |
| ST0035 | PX-22629 | Praxaline | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 | 16 | 16 | 0 |   |   |   |   |   |   |
| ST0039 | GSE910217 | GEO | Delete | D3 | Labelled GEO in the database, but the values were loaded from a Praxaline bulk file. | 1.1, 7.1 | 16 | 16 | 0 |   |   |   |   |   | C7 |
| ST0040 | PX-20574 | Praxaline | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 | 22 | 22 | 0 |   |   |   |   |   |   |
| ST0041 | PX-21010 | Praxaline | Delete | D2 | Study generated by Praxaline. | 1.1, 7.1 | 24 | 24 | 0 |   |   |   |   |   |   |
| ST0042 | PX-22951 | Praxaline | Delete | D2 | Study generated by Praxaline. | 1.1, 7.1 | 25 | 25 | 0 |   |   |   |   |   |   |
| ST0044 | PX-20666 | Praxaline | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 | 17 | 17 | 0 |   |   |   |   |   |   |
| ST0046 | GSE908328 | GEO | Delete | D3 | Labelled GEO in the database, but the values were loaded from a Praxaline bulk file. | 1.1, 7.1 | 17 | 17 | 0 |   |   |   |   |   | C7 |
| ST0047 | PX-20961 | Praxaline | Delete | D2 | Study generated by Praxaline. | 1.1, 7.1 | 28 | 28 | 0 |   |   |   |   |   |   |
| ST0051 | GSE909182 | GEO | Delete | D3 | Labelled GEO in the database, but the values were loaded from a Praxaline bulk file. | 1.1, 7.1 | 15 | 15 | 0 |   |   |   |   |   | C7 |
| ST0052 | PX-22452 | Praxaline | Delete | D2 | Study generated by Praxaline. | 1.1, 7.1 | 17 | 17 | 0 |   |   |   |   |   |   |
| ST0054 | PX-23463 | Praxaline | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 | 31 | 31 | 0 |   |   |   |   |   |   |
| ST0056 | PX-21724 | Praxaline | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 | 17 | 17 | 0 |   |   |   |   |   |   |
| ST0057 | PX-20486 | Praxaline | Delete | D2 | Study generated by Praxaline. | 1.1, 7.1 | 31 | 31 | 0 |   |   |   |   |   |   |
| ST0061 | PX-22392 | Praxaline | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 | 24 | 24 | 0 |   |   |   |   |   |   |
| ST0062 | PX-23471 | Praxaline | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 | 14 | 14 | 0 |   |   |   |   |   |   |
| ST0063 | PX-22674 | Praxaline | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 | 17 | 17 | 0 |   |   |   |   |   |   |
| ST0065 | GSE905353 | GEO | Delete | D3 | Labelled GEO in the database, but the values were loaded from a Praxaline bulk file. | 1.1, 7.1 | 19 | 19 | 0 |   |   |   |   |   | C7 |
| ST0066 | NB-META-02 | Internal | Delete | D5 | Pooled analysis that used two Praxaline studies (ST0031, ST0033), so it is Derived Data. | 1.2, 7.1 | 45 | 45 | 0 |   |   |   |   |   |   |
| ST0067 | PX-21226 | Praxaline | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 | 19 | 19 | 0 |   |   |   |   |   |   |
| ST0069 | PX-21282 | Praxaline | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 | 32 | 32 | 0 |   |   |   |   |   |   |
| ST0070 | PX-23096 | Praxaline | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 | 16 | 16 | 0 |   |   |   |   |   |   |
| ST0072 | PX-22162 | Praxaline | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 | 21 | 21 | 0 |   |   |   |   |   |   |
| ST0073 | PX-23352 | Praxaline | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 | 38 | 38 | 0 |   |   |   |   |   |   |
| ST0074 | GSE906394 | GEO | Delete | D3 | Labelled GEO in the database, but the values were loaded from a Praxaline bulk file. | 1.1, 7.1 | 14 | 14 | 0 |   |   |   |   |   | C7 |
| ST0075 | GSE907155 | GEO | Delete | D3 | Labelled GEO in the database, but the values were loaded from a Praxaline bulk file. | 1.1, 7.1 | 21 | 21 | 0 |   |   |   |   |   | C7 |
| ST0077 | PX-21862 | Praxaline | Delete | D2 | Study generated by Praxaline. | 1.1, 7.1 | 19 | 19 | 0 |   |   |   |   |   |   |
| ST0079 | PX-21616 | Praxaline | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 | 17 | 17 | 0 |   |   |   |   |   |   |
| ST0081 | PX-21147 | Praxaline | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 | 17 | 17 | 0 |   |   |   |   |   |   |
| ST0086 | PX-21909 | Praxaline | Delete | D2 | Study generated by Praxaline. | 1.1, 7.1 | 25 | 25 | 0 |   |   |   |   |   |   |
| ST0087 | PX-20315 | Praxaline | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 | 30 | 30 | 0 |   |   |   |   |   |   |
| ST0024 | GSE909383 | GEO | Keep study, delete some rows | K1 + D4 | Public study we processed ourselves. 11 rows added later from a Praxaline gap-fill file (load 4716) must go. | 1.4, 7.5; rows: 1.1, 7.1 | 22 | 11 | 11 | rheumatoid arthritis | 14 | 32 | Yes |   | C5 |
| ST0050 | GSE906481 | GEO | Keep study, delete some rows | K1 + D4 | Public study we processed ourselves. 11 rows added later from a Praxaline gap-fill file (load 4716) must go. | 1.4, 7.5; rows: 1.1, 7.1 | 23 | 11 | 12 | ulcerative colitis | 29 | 23 | Yes |   | C5 |
| ST0053 | GSE904404 | GEO | Keep study, delete some rows | K1 + D4 | Public study we processed ourselves. 11 rows added later from a Praxaline gap-fill file (load 4716) must go. | 1.4, 7.5; rows: 1.1, 7.1 | 25 | 11 | 14 | psoriasis | 23 | 32 | Yes |   | C5 |
| ST0068 | GSE908656 | GEO | Keep study, delete some rows | K1 + D4 | Public study we processed ourselves. 11 rows added later from a Praxaline gap-fill file (load 4716) must go. | 1.4, 7.5; rows: 1.1, 7.1 | 20 | 11 | 9 | lupus (SLE) | 35 | 18 | Yes |   | C5 |
| ST0004 | E-MTAB-15414 | ArrayExpress | Keep | K1 | Public study we downloaded and processed ourselves. | 1.4, 7.5 | 17 | 0 | 17 | psoriasis | 40 | 12 | Yes |   |   |

… (33 more rows and more columns in the original file)

**Sheet: Evidence rows**

| Every evidence row: delete or keep, with the reason |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Filter Action = Delete to get the deletion list. For deleted rows the sheet holds identifiers and the reason only: no gene, value or statistic (clause 7.4). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Kept rows show the value as loaded and the value used in the recount after corrections. The database itself has not been changed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Evidence ID | Study key | Accession in database | Action | Reason code | Reason | Licence clause | Gene | Gene ID | Log2 fold change as loaded | Log2 fold change used | FDR | Significant? | Direction used | Part in the recount | Call ID |
| EV700001 | ST0081 | PX-21147 | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 |   |   |   |   |   |   |   |   |   |
| EV700002 | ST0067 | PX-21226 | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 |   |   |   |   |   |   |   |   |   |
| EV700003 | ST0038 | PX-23266 | Keep | K3 | Northbend data uploaded to Praxaline for processing. Customer Data, so ours to keep. | 1.3, 7.3 | S100A7 | 6278 | 2.658 | 2.658 | 0 | Yes | UP | Supports | BC-1082 |
| EV700004 | ST0014 | GSE906512 | Keep | K1 | Public study we downloaded and processed ourselves. | 1.4, 7.5 | PDPN | 10630 | 1.82 | 1.82 | 0 | Yes | UP | Supports | BC-1124 |
| EV700005 | ST0013 | PX-23248 | Keep | K3 | Northbend data uploaded to Praxaline for processing. Customer Data, so ours to keep. | 1.3, 7.3 | TNFAIP6 | 7130 | 1.202 | 1.202 | 0 | Yes | UP | Supports | BC-1135 |
| EV700006 | ST0073 | PX-23352 | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 |   |   |   |   |   |   |   |   |   |
| EV700007 | ST0019 | PX-22800 | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 |   |   |   |   |   |   |   |   |   |
| EV700008 | ST0027 | PX-20460 | Delete | D2 | Study generated by Praxaline. | 1.1, 7.1 |   |   |   |   |   |   |   |   |   |
| EV700009 | ST0016 | PX-20732 | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 |   |   |   |   |   |   |   |   |   |
| EV700010 | ST0006 | GSE911069 | Keep | K1 | Public study we downloaded and processed ourselves. | 1.4, 7.5 | TNFAIP6 | 7130 | 2.036 | 2.036 | 0 | Yes | UP | Supports | BC-1251 |
| EV700011 | ST0014 | GSE906512 | Keep | K1 | Public study we downloaded and processed ourselves. | 1.4, 7.5 | S100A8 | 6279 | 0.796 | 0.796 | 0 | Yes | UP | Supports | BC-1130 |
| EV700012 | ST0069 | PX-21282 | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 |   |   |   |   |   |   |   |   |   |
| EV700013 | ST0048 | GSE910426 | Keep | K1 | Public study we downloaded and processed ourselves. | 1.4, 7.5 | CXCL10 | 3627 | -1.431 | 1.431 | 0 | Yes | UP | Supports | BC-1009 |
| EV700014 | ST0080 | GSE910761 | Keep | K1 | Public study we downloaded and processed ourselves. | 1.4, 7.5 | CHI3L1 | 1116 | 1.956 | 1.956 | 0 | Yes | UP | Supports | BC-1223 |
| EV700015 | ST0073 | PX-23352 | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 |   |   |   |   |   |   |   |   |   |
| EV700016 | ST0032 | PX-20674 | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 |   |   |   |   |   |   |   |   |   |
| EV700017 | ST0049 | NB-342 | Keep | K2 | Northbend's own study, processed in-house. No Praxaline content. | Not Licensed Content | S100A12 | 6283 | 2.391 | 2.391 | 0 | Yes | UP | Supports | BC-1169 |
| EV700018 | ST0030 | GSE906416 | Keep | K1 | Public study we downloaded and processed ourselves. | 1.4, 7.5 | DUOX2 | 50506 | 2.162 | 2.162 | 0 | Yes | UP | Supports | BC-1107 |
| EV700019 | ST0056 | PX-21724 | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 |   |   |   |   |   |   |   |   |   |
| EV700020 | ST0031 | PX-21395 | Delete | D2 | Study generated by Praxaline. | 1.1, 7.1 |   |   |   |   |   |   |   |   |   |
| EV700021 | ST0018 | E-MTAB-15939 | Keep | K1 | Public study we downloaded and processed ourselves. | 1.4, 7.5 | COL3A1 | 1281 | 1.042 | 1.042 | 0 | Yes | UP | Supports | BC-1099 |
| EV700022 | ST0054 | PX-23463 | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 |   |   |   |   |   |   |   |   |   |
| EV700023 | ST0002 | PX-23176 | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 |   |   |   |   |   |   |   |   |   |
| EV700024 | ST0013 | PX-23248 | Keep | K3 | Northbend data uploaded to Praxaline for processing. Customer Data, so ours to keep. | 1.3, 7.3 | COL1A1 | 1277 | 2.832 | 2.832 | 0 | Yes | UP | Supports | BC-1098 |
| EV700025 | ST0085 | NB-348 | Keep | K2 | Northbend's own study, processed in-house. No Praxaline content. | Not Licensed Content | CXCL9 | 4283 | 1.448 | 1.448 | 0 | Yes | UP | Supports | BC-1231 |
| EV700026 | ST0057 | PX-20486 | Delete | D2 | Study generated by Praxaline. | 1.1, 7.1 |   |   |   |   |   |   |   |   |   |
| EV700027 | ST0065 | GSE905353 | Delete | D3 | Labelled GEO in the database, but the values were loaded from a Praxaline bulk file. | 1.1, 7.1 |   |   |   |   |   |   |   |   |   |
| EV700028 | ST0080 | GSE910761 | Keep | K1 | Public study we downloaded and processed ourselves. | 1.4, 7.5 | CCL18 | 6362 | 0.796 | 0.796 | 0.0678 | No | UP | Not significant | BC-1216 |
| EV700029 | ST0056 | PX-21724 | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 |   |   |   |   |   |   |   |   |   |
| EV700030 | ST0040 | PX-20574 | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 |   |   |   |   |   |   |   |   |   |
| EV700031 | ST0076 | SRP612186 | Keep | K1 | Public study we downloaded and processed ourselves. | 1.4, 7.5 | NOS2 | 4843 | 0.884 | 0.884 | 0.0001 | Yes | UP | Supports | BC-1164 |
| EV700032 | ST0048 | GSE910426 | Keep | K1 | Public study we downloaded and processed ourselves. | 1.4, 7.5 | PI3 | 5266 | -2.224 | 2.224 | 0 | Yes | UP | Supports | BC-1037 |
| EV700033 | ST0002 | PX-23176 | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 |   |   |   |   |   |   |   |   |   |
| EV700034 | ST0068 | GSE908656 | Delete | D4 | Row added by load 4716 from a Praxaline gap-fill file. The rest of the study is ours. | 1.1, 7.1 |   |   |   |   |   |   |   |   |   |
| EV700035 | ST0037 | GSE907547 | Keep | K1 | Public study we downloaded and processed ourselves. | 1.4, 7.5 | REG1A | 5967 | 2.592 | 2.592 | 0 | Yes | UP | Supports | BC-1167 |
| EV700036 | ST0068 | GSE908656 | Keep | K1 | Public study we downloaded and processed ourselves. | 1.4, 7.5 | VNN1 | 8876 | 2.895 | 2.895 | 0 | Yes | UP | Supports | BC-1213 |
| EV700037 | ST0016 | PX-20732 | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 |   |   |   |   |   |   |   |   |   |
| EV700038 | ST0016 | PX-20732 | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 |   |   |   |   |   |   |   |   |   |
| EV700039 | ST0057 | PX-20486 | Delete | D2 | Study generated by Praxaline. | 1.1, 7.1 |   |   |   |   |   |   |   |   |   |
| EV700040 | ST0007 | PX-21778 | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 |   |   |   |   |   |   |   |   |   |
| EV700041 | ST0019 | PX-22800 | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 |   |   |   |   |   |   |   |   |   |
| EV700042 | ST0059 | NB-129 | Keep | K2 | Northbend's own study, processed in-house. No Praxaline content. | Not Licensed Content | SLC26A3 | 1811 | -2.132 | -2.132 | 0 | Yes | DOWN | Supports | BC-1132 |
| EV700043 | ST0017 | PX-21315 | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 |   |   |   |   |   |   |   |   |   |
| EV700044 | ST0051 | GSE909182 | Delete | D3 | Labelled GEO in the database, but the values were loaded from a Praxaline bulk file. | 1.1, 7.1 |   |   |   |   |   |   |   |   |   |
| EV700045 | ST0027 | PX-20460 | Delete | D2 | Study generated by Praxaline. | 1.1, 7.1 |   |   |   |   |   |   |   |   |   |
| EV700046 | ST0024 | GSE909383 | Keep | K1 | Public study we downloaded and processed ourselves. | 1.4, 7.5 | GZMB | 3002 | 2.027 | 2.027 | 0 | Yes | UP | Supports | BC-1233 |
| EV700047 | ST0059 | NB-129 | Keep | K2 | Northbend's own study, processed in-house. No Praxaline content. | Not Licensed Content | ABCB1 | 5243 | -1.144 | -1.144 | 0 | Yes | DOWN | Supports | BC-1090 |
| EV700048 | ST0030 | GSE906416 | Keep | K1 | Public study we downloaded and processed ourselves. | 1.4, 7.5 | MMP3 | 4314 | 2.046 | 2.046 | 0 | Yes | UP | Supports | BC-1119 |
| EV700049 | ST0005 | PX-23575 | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 |   |   |   |   |   |   |   |   |   |
| EV700050 | ST0076 | SRP612186 | Keep | K1 | Public study we downloaded and processed ourselves. | 1.4, 7.5 | TNF | 7124 | 1.644 | 1.644 | 0 | Yes | UP | Supports | BC-1175 |
| EV700051 | ST0033 | PX-21321 | Delete | D2 | Study generated by Praxaline. | 1.1, 7.1 |   |   |   |   |   |   |   |   |   |
| EV700052 | ST0049 | NB-342 | Keep | K2 | Northbend's own study, processed in-house. No Praxaline content. | Not Licensed Content | TNFAIP6 | 7130 | 1.247 | 1.247 | 0 | Yes | UP | Supports | BC-1176 |
| EV700053 | ST0007 | PX-21778 | Delete | D1 | Praxaline's version of a public study. Licensed whoever published the study first. | 1.1, 7.1 |   |   |   |   |   |   |   |   |   |
| EV700054 | ST0075 | GSE907155 | Delete | D3 | Labelled GEO in the database, but the values were loaded from a Praxaline bulk file. | 1.1, 7.1 |   |   |   |   |   |   |   |   |   |
| EV700055 | ST0013 | PX-23248 | Keep | K3 | Northbend data uploaded to Praxaline for processing. Customer Data, so ours to keep. | 1.3, 7.3 | PPARG | 5468 | -2.064 | -2.064 | 0 | Yes | DOWN | Supports | BC-1126 |
| EV700056 | ST0006 | GSE911069 | Keep | K1 | Public study we downloaded and processed ourselves. | 1.4, 7.5 | CXCL8 | 3576 | 2.666 | 2.666 | 0 | Yes | UP | Supports | BC-1230 |

… (1,811 more rows and more columns in the original file)

**Sheet: Calls**

| Every biomarker call in the January release, without Praxaline |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Status follows TI-SOP-031 v5, using kept evidence only. All 252 calls are marked Supported in the database today. Only Supported calls can be cited. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| "Significant rows kept" is the new n\_support: rows from primary studies, in the direction of the call. The old n\_support counted Praxaline rows, so it must be replaced, not kept. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PLANNING CONTENT (orange). Worked out from Praxaline's numbers. Clear it, or replace it with real rerun results, by 31 December 2026 unless Legal agrees it can stay. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Call ID | Gene | Condition | Direction of call | Status in database now | Status on our own evidence | Why | Independent studies | Significant rows kept | Supporting studies | Opposing studies | Priority score | Primary marker in live project | Secondary marker in live project | Status if the rerun plan is approved | Planned reruns that should carry it |
| BC-1088 | TNFAIP3 | atopic dermatitis | UP | Supported | Conflicted | ST0082 (GSE905495), a study we keep, shows the opposite direction. One such study is enough. | 3 | 4 | ST0038 (NB-144, via Praxaline), ST0021 (GSE910703), ST0071 (NB-144), ST0055 (GSE905719) | ST0082 (GSE905495) | 5 | P-2207, P-2243 |   | Conflicted |   |
| BC-1252 | WIF1 | rheumatoid arthritis | DOWN | Supported | Conflicted | ST0084 (GSE909260), a study we keep, shows the opposite direction. One such study is enough. | 2 | 2 | ST0006 (GSE911069), ST0088 (E-MTAB-15209) | ST0084 (GSE909260) | 5 | P-2240 |   | Conflicted |   |
| BC-1002 | BCL2 | psoriasis | DOWN | Supported | Conflicted | ST0011 (GSE904290), a study we keep, shows the opposite direction. One such study is enough. | 2 | 2 | ST0045 (NB-226X), ST0048 (GSE910426) | ST0011 (GSE904290) | 2 |   | P-2207 | Conflicted |   |
| BC-1180 | CCL2 | lupus (SLE) | UP | Supported | Conflicted | ST0083 (GSE908540), a study we keep, shows the opposite direction. One such study is enough. | 0 | 0 |   | ST0083 (GSE908540) | 2 |   | P-2231 | Conflicted |   |
| BC-1093 | CCL2 | ulcerative colitis | UP | Supported | Conflicted | ST0030 (GSE906416), a study we keep, shows the opposite direction. One such study is enough. | 0 | 0 |   | ST0030 (GSE906416) | 0 |   |   | Conflicted |   |
| BC-1175 | TNF | Crohn's disease | UP | Supported | Conflicted | ST0058 (GSE907281), a study we keep, shows the opposite direction. One such study is enough. | 2 | 2 | ST0076 (SRP612186), ST0037 (GSE907547) | ST0058 (GSE907281) | 0 |   |   | Conflicted |   |
| BC-1030 | LCN2 | psoriasis | UP | Supported | Retired | Only one study left: ST0048 (GSE910426). | 1 | 1 | ST0048 (GSE910426) |   | 5 | P-2207 |   | Pending | GSE904823 |
| BC-1031 | LORICRIN | psoriasis | DOWN | Supported | Retired | Only one study left: ST0048 (GSE910426). | 1 | 1 | ST0048 (GSE910426) |   | 5 | P-2207 |   | Pending | GSE904823 |
| BC-1033 | MX1 | psoriasis | UP | Supported | Retired | Only one study left: ST0004 (E-MTAB-15414). | 1 | 1 | ST0004 (E-MTAB-15414) |   | 5 | P-2207 |   | Pending | GSE904823 |
| BC-1067 | ICOS | atopic dermatitis | UP | Supported | Retired | Only one study left: ST0038 (NB-144, via Praxaline). | 1 | 1 | ST0038 (NB-144, via Praxaline) |   | 5 | P-2207 |   | Pending | GSE906394 |
| BC-1092 | BCL2 | ulcerative colitis | DOWN | Supported | Retired | Only one study left: ST0078 (E-GEOD-906416). | 1 | 1 | ST0078 (E-GEOD-906416) |   | 5 | P-2243 | P-2214 | Pending | GSE906623 |
| BC-1133 | TIMP1 | ulcerative colitis | UP | Supported | Retired | Only one study left: ST0059 (NB-129). | 1 | 1 | ST0059 (NB-129) |   | 5 | P-2214 |   | Pending | GSE906623 |
| BC-1157 | IFNG | Crohn's disease | UP | Supported | Retired | No study left that shows it. | 0 | 0 |   |   | 5 | P-2214 |   | Pending | GSE908272, GSE907679 |
| BC-1192 | IFIT3 | lupus (SLE) | UP | Supported | Retired | Only one study left: ST0060 (GSE910615). | 1 | 1 | ST0060 (GSE910615) |   | 5 | P-2231 |   | Retired |   |
| BC-1197 | MARCHF1 | lupus (SLE) | UP | Supported | Retired | No study left that shows it. | 0 | 0 |   |   | 5 | P-2231 |   | Retired |   |
| BC-1016 | ICOS | psoriasis | UP | Supported | Retired | Only one study left: ST0034 (NB-226). | 1 | 1 | ST0034 (NB-226) |   | 2 |   | P-2207 | Retired |   |
| BC-1023 | IL36A | psoriasis | UP | Supported | Retired | Only one study left: ST0048 (GSE910426). | 1 | 1 | ST0048 (GSE910426) |   | 2 |   | P-2207 | Retired |   |
| BC-1047 | STAT1 | psoriasis | UP | Supported | Retired | Only one study left: ST0048 (GSE910426). | 1 | 1 | ST0048 (GSE910426) |   | 2 |   | P-2207 | Retired |   |
| BC-1054 | CCL22 | atopic dermatitis | UP | Supported | Retired | Only one study left: ST0038 (NB-144, via Praxaline). | 1 | 1 | ST0038 (NB-144, via Praxaline) |   | 2 |   | P-2243 | Pending | GSE906394 |
| BC-1073 | KRT17 | atopic dermatitis | UP | Supported | Retired | 2 studies left, but they share people, so they count as one. | 1 | 2 | ST0021 (GSE910703), ST0082 (GSE905495) |   | 2 |   | P-2207 | Retired |   |
| BC-1096 | CHI3L1 | ulcerative colitis | UP | Supported | Retired | Only one study left: ST0078 (E-GEOD-906416). | 1 | 1 | ST0078 (E-GEOD-906416) |   | 2 |   | P-2214, P-2243 | Retired |   |
| BC-1097 | CLDN8 | ulcerative colitis | DOWN | Supported | Retired | Only one study left: ST0013 (NB-418). | 1 | 1 | ST0013 (NB-418) |   | 2 |   | P-2243 | Retired |   |
| BC-1104 | CXCL5 | ulcerative colitis | UP | Supported | Retired | Only one study left: ST0078 (E-GEOD-906416). | 1 | 1 | ST0078 (E-GEOD-906416) |   | 2 |   | P-2243 | Retired |   |
| BC-1105 | CXCL8 | ulcerative colitis | UP | Supported | Retired | Only one study left: ST0013 (NB-418). | 1 | 1 | ST0013 (NB-418) |   | 2 |   | P-2243 | Pending | GSE906623 |
| BC-1106 | CXCL9 | ulcerative colitis | UP | Supported | Retired | 2 studies left, but they share people, so they count as one. | 1 | 2 | ST0078 (E-GEOD-906416), ST0030 (GSE906416) |   | 2 |   | P-2214, P-2243 | Pending | GSE906623 |
| BC-1113 | IL1B | ulcerative colitis | UP | Supported | Retired | Only one study left: ST0059 (NB-129). | 1 | 1 | ST0059 (NB-129) |   | 2 |   | P-2214 | Pending | GSE906623 |
| BC-1125 | PI3 | ulcerative colitis | UP | Supported | Retired | Only one study left: ST0078 (E-GEOD-906416). | 1 | 1 | ST0078 (E-GEOD-906416) |   | 2 |   | P-2214, P-2243 | Pending | GSE906623 |
| BC-1134 | TNF | ulcerative colitis | UP | Supported | Retired | Only one study left: ST0078 (E-GEOD-906416). | 1 | 1 | ST0078 (E-GEOD-906416) |   | 2 |   | P-2214 | Pending | GSE906623 |
| BC-1149 | CXCL11 | Crohn's disease | UP | Supported | Retired | Only one study left: ST0076 (SRP612186). | 1 | 1 | ST0076 (SRP612186) |   | 2 |   | P-2214 | Pending | GSE907679 |
| BC-1153 | DUOX2 | Crohn's disease | UP | Supported | Retired | Only one study left: ST0076 (SRP612186). | 1 | 1 | ST0076 (SRP612186) |   | 2 |   | P-2214 | Pending | GSE908272 |
| BC-1155 | HMGCS2 | Crohn's disease | DOWN | Supported | Retired | Only one study left: ST0076 (SRP612186). | 1 | 1 | ST0076 (SRP612186) |   | 2 |   | P-2214 | Pending | GSE908328 |
| BC-1163 | MMP9 | Crohn's disease | UP | Supported | Retired | Only one study left: ST0049 (NB-342). | 1 | 1 | ST0049 (NB-342) |   | 2 |   | P-2214 | Pending | GSE908272 |
| BC-1166 | PPARG | Crohn's disease | DOWN | Supported | Retired | Only one study left: ST0049 (NB-342). | 1 | 1 | ST0049 (NB-342) |   | 2 |   | P-2214 | Pending | GSE907679, GSE908328 |
| BC-1170 | S100A8 | Crohn's disease | UP | Supported | Retired | 2 studies left, but they share people, so they count as one. | 1 | 2 | ST0058 (GSE907281), ST0076 (SRP612186) |   | 2 |   | P-2214 | Pending | GSE908328 |
| BC-1171 | S100A9 | Crohn's disease | UP | Supported | Retired | 2 studies left, but they share people, so they count as one. | 1 | 2 | ST0076 (SRP612186), ST0058 (GSE907281) |   | 2 |   | P-2214 | Pending | GSE908272, GSE907679, GSE908328 |
| BC-1172 | SLC26A3 | Crohn's disease | DOWN | Supported | Retired | Only one study left: ST0076 (SRP612186). | 1 | 1 | ST0076 (SRP612186) |   | 2 |   | P-2214 | Pending | GSE907679 |
| BC-1177 | TREM1 | Crohn's disease | UP | Supported | Retired | Only one study left: ST0076 (SRP612186). | 1 | 1 | ST0076 (SRP612186) |   | 2 |   | P-2214 | Pending | GSE908272 |
| BC-1199 | MS4A1 | lupus (SLE) | DOWN | Supported | Retired | Only one study left: ST0060 (GSE910615). | 1 | 1 | ST0060 (GSE910615) |   | 2 |   | P-2231 | Retired |   |
| BC-1203 | RSAD2 | lupus (SLE) | UP | Supported | Retired | Only one study left: ST0060 (GSE910615). | 1 | 1 | ST0060 (GSE910615) |   | 2 |   | P-2231 | Retired |   |
| BC-1212 | TREM1 | lupus (SLE) | UP | Supported | Retired | Only one study left: ST0060 (GSE910615). | 1 | 1 | ST0060 (GSE910615) |   | 2 |   | P-2231 | Retired |   |
| BC-1230 | CXCL8 | rheumatoid arthritis | UP | Supported | Retired | 2 studies left, but they share people, so they count as one. | 1 | 2 | ST0006 (GSE911069), ST0080 (GSE910761) |   | 2 |   | P-2240 | Retired |   |
| BC-1241 | MMP9 | rheumatoid arthritis | UP | Supported | Retired | No study left that shows it. | 0 | 0 |   |   | 2 |   | P-2240 | Retired |   |
| BC-1242 | MS4A1 | rheumatoid arthritis | UP | Supported | Retired | Only one study left: ST0006 (GSE911069). | 1 | 1 | ST0006 (GSE911069) |   | 2 |   | P-2240 | Retired |   |
| BC-1045 | SERPINB3 | psoriasis | UP | Supported | Retired | 2 studies left, but they share people, so they count as one. | 1 | 2 | ST0045 (NB-226X), ST0034 (NB-226) |   | 0 |   |   | Pending | GSE904823 |
| BC-1051 | BTC | atopic dermatitis | DOWN | Supported | Retired | No study left that shows it. | 0 | 0 |   |   | 0 |   |   | Retired |   |
| BC-1064 | CXCL9 | atopic dermatitis | UP | Supported | Retired | 2 studies left, but they share people, so they count as one. | 1 | 2 | ST0071 (NB-144), ST0038 (NB-144, via Praxaline) |   | 0 |   |   | Retired |   |
| BC-1072 | KRT16 | atopic dermatitis | UP | Supported | Retired | 2 studies left, but they share people, so they count as one. | 1 | 2 | ST0021 (GSE910703), ST0082 (GSE905495) |   | 0 |   |   | Retired |   |
| BC-1074 | KRT6A | atopic dermatitis | UP | Supported | Retired | Only one study left: ST0071 (NB-144). | 1 | 1 | ST0071 (NB-144) |   | 0 |   |   | Retired |   |
| BC-1076 | MARCHF1 | atopic dermatitis | UP | Supported | Retired | Only one study left: ST0021 (GSE910703). | 1 | 1 | ST0021 (GSE910703) |   | 0 |   |   | Pending | GSE906394 |
| BC-1080 | PPARG | atopic dermatitis | DOWN | Supported | Retired | Only one study left: ST0038 (NB-144, via Praxaline). | 1 | 1 | ST0038 (NB-144, via Praxaline) |   | 0 |   |   | Retired |   |
| BC-1085 | SEPTIN6 | atopic dermatitis | UP | Supported | Retired | Only one study left: ST0038 (NB-144, via Praxaline). | 1 | 1 | ST0038 (NB-144, via Praxaline) |   | 0 |   |   | Retired |   |
| BC-1136 | TREM1 | ulcerative colitis | UP | Supported | Retired | 2 studies left, but they share people, so they count as one. | 1 | 2 | ST0030 (GSE906416), ST0078 (E-GEOD-906416) |   | 0 |   |   | Retired |   |
| BC-1143 | CLDN8 | Crohn's disease | DOWN | Supported | Retired | Only one study left: ST0049 (NB-342). | 1 | 1 | ST0049 (NB-342) |   | 0 |   |   | Pending | GSE908272, GSE907679, GSE908328 |
| BC-1144 | COL1A1 | Crohn's disease | UP | Supported | Retired | Only one study left: ST0037 (GSE907547). | 1 | 1 | ST0037 (GSE907547) |   | 0 |   |   | Pending | GSE908272, GSE907679, GSE908328 |
| BC-1147 | CXCL1 | Crohn's disease | UP | Supported | Retired | Only one study left: ST0076 (SRP612186). | 1 | 1 | ST0076 (SRP612186) |   | 0 |   |   | Pending | GSE908272, GSE907679 |

… (197 more rows in the original file)

**Sheet: Projects**

| Primary markers in live projects: can they be cited in January? |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Markers that cannot be cited are at the top. One row per marker per project; TNFAIP3 (BC-1088) is primary in two projects. |   |   |   |   |   |   |   |   |   |   |   |
| Closed projects are left out: reports delivered before the end of the term need no change (clause 7.2). |   |   |   |   |   |   |   |   |   |   |   |
| PLANNING CONTENT (orange). Worked out from Praxaline's numbers. Clear it, or replace it with real rerun results, by 31 December 2026 unless Legal agrees it can stay. |   |   |   |   |   |   |   |   |   |   |   |
| Project | Client | Due | Call ID | Gene | Condition | Direction | Can cite now? | Status on our own evidence | Why | Status if the rerun plan is approved | Could it come back by the freeze? |
| P-2207 | Aldermoor Therapeutics | 2027-02-12 | BC-1088 | TNFAIP3 | atopic dermatitis | UP | No | Conflicted | ST0082 (GSE905495), a study we keep, shows the opposite direction. One such study is enough. | Conflicted | No. The opposing row is in data we keep; a rerun cannot clear it. |
| P-2207 | Aldermoor Therapeutics | 2027-02-12 | BC-1030 | LCN2 | psoriasis | UP | No | Retired | Only one study left: ST0048 (GSE910426). | Pending | May return if its reruns load and the call passes the recheck |
| P-2207 | Aldermoor Therapeutics | 2027-02-12 | BC-1031 | LORICRIN | psoriasis | DOWN | No | Retired | Only one study left: ST0048 (GSE910426). | Pending | May return if its reruns load and the call passes the recheck |
| P-2207 | Aldermoor Therapeutics | 2027-02-12 | BC-1033 | MX1 | psoriasis | UP | No | Retired | Only one study left: ST0004 (E-MTAB-15414). | Pending | May return if its reruns load and the call passes the recheck |
| P-2207 | Aldermoor Therapeutics | 2027-02-12 | BC-1067 | ICOS | atopic dermatitis | UP | No | Retired | Only one study left: ST0038 (NB-144, via Praxaline). | Pending | May return if its reruns load and the call passes the recheck |
| P-2214 | Corvina Bio | 2027-01-22 | BC-1133 | TIMP1 | ulcerative colitis | UP | No | Retired | Only one study left: ST0059 (NB-129). | Pending | May return if its reruns load and the call passes the recheck |
| P-2214 | Corvina Bio | 2027-01-22 | BC-1157 | IFNG | Crohn's disease | UP | No | Retired | No study left that shows it. | Pending | May return if its reruns load and the call passes the recheck |
| P-2231 | Linden &amp; Marsh Pharma | 2027-03-05 | BC-1192 | IFIT3 | lupus (SLE) | UP | No | Retired | Only one study left: ST0060 (GSE910615). | Retired | No. Not covered by the plan. |
| P-2231 | Linden &amp; Marsh Pharma | 2027-03-05 | BC-1197 | MARCHF1 | lupus (SLE) | UP | No | Retired | No study left that shows it. | Retired | No. Not covered by the plan. |
| P-2240 | Osterley Biologics | 2027-01-29 | BC-1252 | WIF1 | rheumatoid arthritis | DOWN | No | Conflicted | ST0084 (GSE909260), a study we keep, shows the opposite direction. One such study is enough. | Conflicted | No. The opposing row is in data we keep; a rerun cannot clear it. |
| P-2243 | Tamsin Immunology | 2027-04-16 | BC-1088 | TNFAIP3 | atopic dermatitis | UP | No | Conflicted | ST0082 (GSE905495), a study we keep, shows the opposite direction. One such study is enough. | Conflicted | No. The opposing row is in data we keep; a rerun cannot clear it. |
| P-2243 | Tamsin Immunology | 2027-04-16 | BC-1092 | BCL2 | ulcerative colitis | DOWN | No | Retired | Only one study left: ST0078 (E-GEOD-906416). | Pending | May return if its reruns load and the call passes the recheck |
| P-2207 | Aldermoor Therapeutics | 2027-02-12 | BC-1008 | CXCL1 | psoriasis | UP | Yes | Supported | 2 independent studies remain. | Supported |   |
| P-2207 | Aldermoor Therapeutics | 2027-02-12 | BC-1019 | IL17A | psoriasis | UP | Yes | Supported | 2 independent studies remain. | Supported |   |
| P-2207 | Aldermoor Therapeutics | 2027-02-12 | BC-1022 | IL23A | psoriasis | UP | Yes | Supported | 4 independent studies remain. | Supported |   |
| P-2207 | Aldermoor Therapeutics | 2027-02-12 | BC-1026 | ISG15 | psoriasis | UP | Yes | Supported | 4 independent studies remain. | Supported |   |
| P-2207 | Aldermoor Therapeutics | 2027-02-12 | BC-1034 | NOS2 | psoriasis | UP | Yes | Supported | 3 independent studies remain. | Supported |   |
| P-2207 | Aldermoor Therapeutics | 2027-02-12 | BC-1038 | PPARG | psoriasis | DOWN | Yes | Supported | 3 independent studies remain. | Supported |   |
| P-2207 | Aldermoor Therapeutics | 2027-02-12 | BC-1057 | CD3E | atopic dermatitis | UP | Yes | Supported | 3 independent studies remain. | Supported |   |
| P-2207 | Aldermoor Therapeutics | 2027-02-12 | BC-1075 | LORICRIN | atopic dermatitis | DOWN | Yes | Supported | 2 independent studies remain. | Supported |   |
| P-2207 | Aldermoor Therapeutics | 2027-02-12 | BC-1081 | S100A12 | atopic dermatitis | UP | Yes | Supported | 3 independent studies remain. | Supported |   |
| P-2214 | Corvina Bio | 2027-01-22 | BC-1091 | AQP8 | ulcerative colitis | DOWN | Yes | Supported | 4 independent studies remain. | Supported |   |
| P-2214 | Corvina Bio | 2027-01-22 | BC-1098 | COL1A1 | ulcerative colitis | UP | Yes | Supported | 2 independent studies remain. | Supported |   |
| P-2214 | Corvina Bio | 2027-01-22 | BC-1100 | CTLA4 | ulcerative colitis | UP | Yes | Supported | 3 independent studies remain. | Supported |   |
| P-2214 | Corvina Bio | 2027-01-22 | BC-1123 | OSMR | ulcerative colitis | UP | Yes | Supported | 2 independent studies remain. | Supported |   |
| P-2214 | Corvina Bio | 2027-01-22 | BC-1129 | S100A12 | ulcerative colitis | UP | Yes | Supported | 4 independent studies remain. | Supported |   |
| P-2214 | Corvina Bio | 2027-01-22 | BC-1139 | AQP8 | Crohn's disease | DOWN | Yes | Supported | 2 independent studies remain. | Supported |   |
| P-2214 | Corvina Bio | 2027-01-22 | BC-1152 | CXCL9 | Crohn's disease | UP | Yes | Supported | 2 independent studies remain. | Supported |   |
| P-2214 | Corvina Bio | 2027-01-22 | BC-1162 | MMP3 | Crohn's disease | UP | Yes | Supported | 3 independent studies remain. | Supported |   |
| P-2214 | Corvina Bio | 2027-01-22 | BC-1164 | NOS2 | Crohn's disease | UP | Yes | Supported | 2 independent studies remain. | Supported |   |
| P-2214 | Corvina Bio | 2027-01-22 | BC-1168 | REG1B | Crohn's disease | UP | Yes | Supported | 3 independent studies remain. | Supported |   |
| P-2214 | Corvina Bio | 2027-01-22 | BC-1173 | STAT1 | Crohn's disease | UP | Yes | Supported | 2 independent studies remain. | Supported |   |
| P-2214 | Corvina Bio | 2027-01-22 | BC-1174 | TIMP1 | Crohn's disease | UP | Yes | Supported | 3 independent studies remain. | Supported |   |
| P-2231 | Linden &amp; Marsh Pharma | 2027-03-05 | BC-1185 | CD8A | lupus (SLE) | DOWN | Yes | Supported | 2 independent studies remain. | Supported |   |
| P-2231 | Linden &amp; Marsh Pharma | 2027-03-05 | BC-1189 | ICOS | lupus (SLE) | DOWN | Yes | Supported | 2 independent studies remain. | Supported |   |
| P-2231 | Linden &amp; Marsh Pharma | 2027-03-05 | BC-1200 | MX1 | lupus (SLE) | UP | Yes | Supported | 3 independent studies remain. | Supported |   |
| P-2231 | Linden &amp; Marsh Pharma | 2027-03-05 | BC-1202 | OAS3 | lupus (SLE) | UP | Yes | Supported | 2 independent studies remain. | Supported |   |
| P-2231 | Linden &amp; Marsh Pharma | 2027-03-05 | BC-1204 | S100A12 | lupus (SLE) | UP | Yes | Supported | 2 independent studies remain. | Supported |   |
| P-2231 | Linden &amp; Marsh Pharma | 2027-03-05 | BC-1206 | S100A9 | lupus (SLE) | UP | Yes | Supported | 2 independent studies remain. | Supported |   |
| P-2231 | Linden &amp; Marsh Pharma | 2027-03-05 | BC-1207 | SEPTIN6 | lupus (SLE) | DOWN | Yes | Supported | 2 independent studies remain. | Supported |   |
| P-2240 | Osterley Biologics | 2027-01-29 | BC-1231 | CXCL9 | rheumatoid arthritis | UP | Yes | Supported | 5 independent studies remain. | Supported |   |
| P-2240 | Osterley Biologics | 2027-01-29 | BC-1234 | HMGCS2 | rheumatoid arthritis | DOWN | Yes | Supported | 3 independent studies remain. | Supported |   |
| P-2240 | Osterley Biologics | 2027-01-29 | BC-1245 | S100A8 | rheumatoid arthritis | UP | Yes | Supported | 3 independent studies remain. | Supported |   |
| P-2240 | Osterley Biologics | 2027-01-29 | BC-1250 | TNF | rheumatoid arthritis | UP | Yes | Supported | 3 independent studies remain. | Supported |   |
| P-2243 | Tamsin Immunology | 2027-04-16 | BC-1061 | CXCL10 | atopic dermatitis | UP | Yes | Supported | 2 independent studies remain. | Supported |   |
| P-2243 | Tamsin Immunology | 2027-04-16 | BC-1063 | CXCL8 | atopic dermatitis | UP | Yes | Supported | 4 independent studies remain. | Supported |   |
| P-2243 | Tamsin Immunology | 2027-04-16 | BC-1091 | AQP8 | ulcerative colitis | DOWN | Yes | Supported | 4 independent studies remain. | Supported |   |
| P-2243 | Tamsin Immunology | 2027-04-16 | BC-1101 | CXCL1 | ulcerative colitis | UP | Yes | Supported | 2 independent studies remain. | Supported |   |
| P-2243 | Tamsin Immunology | 2027-04-16 | BC-1120 | MMP9 | ulcerative colitis | UP | Yes | Supported | 3 independent studies remain. | Supported |   |
| P-2243 | Tamsin Immunology | 2027-04-16 | BC-1124 | PDPN | ulcerative colitis | UP | Yes | Supported | 3 independent studies remain. | Supported |   |

**Sheet: Rerun plan**

| Which public studies to rerun: 90 analyst hours, runs start 23 November, freeze 18 December |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PLANNING CONTENT (orange). Worked out from Praxaline's numbers. Clear it, or replace it with real rerun results, by 31 December 2026 unless Legal agrees it can stay. |   |   |   |   |   |   |   |   |   |   |   |   |
| Score: 5 for a call that is primary in a live project, 2 if only secondary, 0 if unused (TI-SOP-031). Every combination of the 23 usable studies within 90 hours was tested; this one scores highest. |   |   |   |   |   |   |   |   |   |   |   |   |
| Accession | Condition | Raw files | Samples | Hours | In plan? | Run order | Running hours | Score if run alone | Score per hour alone | Calls back if run alone | Score lost if dropped from plan | Comment |
| GSE904823 | psoriasis | FASTQ | 49 | 11 | Yes | 1 | 11 | 15 | 1.3636 | 4 | 15 | Without it the plan scores 50, not 65. |
| GSE906623 | ulcerative colitis | FASTQ | 52 | 21 | Yes | 2 | 32 | 20 | 0.9524 | 7 | 20 | Without it the plan scores 45, not 65. |
| GSE906394 | atopic dermatitis | FASTQ | 38 | 9 | Yes | 3 | 41 | 7 | 0.7778 | 3 | 7 | Without it the plan scores 58, not 65. |
| GSE908272 | Crohn's disease | IDAT | 50 | 17 | Yes | 4 | 58 | 8 | 0.4706 | 8 | 11 | Without it the plan scores 54, not 65. |
| GSE907679 | Crohn's disease | IDAT | 48 | 20 | Yes | 5 | 78 | 8 | 0.4 | 8 | 9 | Without it the plan scores 56, not 65. |
| GSE908328 | Crohn's disease | CEL | 73 | 9 | Yes | 6 | 87 | 8 | 0.8889 | 7 | 4 | Without it the plan scores 61, not 65. |
| phs003714.v1.p1 | Crohn's disease | FASTQ (dbGaP) | 236 | 18 | No |   |   | 18 | 1 | 13 |   | Controlled access (dbGaP). Needs an approved access request; none is in the folder. See the note below. |
| GSE906854 | ulcerative colitis | CEL | 47 | 24 | No |   |   | 13 | 0.5417 | 6 |   | Usable, but the best plan that includes it scores 58, not 65. |
| GSE905353 | psoriasis | CEL | 52 | 18 | No |   |   | 12 | 0.6667 | 3 |   | Usable, but the best plan that includes it scores 62, not 65. |
| phs003938.v1.p1 | systemic lupus erythematosus | FASTQ (dbGaP) | 310 | 18 | No |   |   | 11 | 0.6111 | 6 |   | Controlled access (dbGaP). Needs an approved access request; none is in the folder. See the note below. |
| GSE907988 | Crohn's disease | FASTQ | 88 | 18 | No |   |   | 10 | 0.5556 | 6 |   | Usable, but the best plan that includes it scores 62, not 65. |
| GSE906832 | ulcerative colitis | CEL | 57 | 14 | No |   |   | 10 | 0.7143 | 5 |   | Usable, but the best plan that includes it scores 60, not 65. |
| GSE905086 | psoriasis | FASTQ | 46 | 15 | No |   |   | 9 | 0.6 | 4 |   | Usable, but the best plan that includes it scores 62, not 65. |
| GSE905907 | atopic dermatitis | CEL | 58 | 27 | No |   |   | 7 | 0.2593 | 5 |   | Usable, but the best plan that includes it scores 56, not 65. |
| GSE908957 | systemic lupus erythematosus | FASTQ | 74 | 27 | No |   |   | 7 | 0.2593 | 3 |   | Usable, but the best plan that includes it scores 59, not 65. |
| GSE909182 | systemic lupus erythematosus | FASTQ | 76 | 17 | No |   |   | 6 | 0.3529 | 5 |   | Usable, but the best plan that includes it scores 62, not 65. |
| GSE907155 | ulcerative colitis | FASTQ | 75 | 21 | No |   |   | 4 | 0.1905 | 3 |   | Usable, but the best plan that includes it scores 58, not 65. |
| GSE909663 | rheumatoid arthritis | CEL | 56 | 18 | No |   |   | 4 | 0.2222 | 2 |   | Usable, but the best plan that includes it scores 60, not 65. |
| E-GEOD-909438 | rheumatoid arthritis | FASTQ | 46 | 24 | No |   |   | 2 | 0.0833 | 1 |   | Same 46 samples as GSE909438. Listed twice; only one could ever count. |
| GSE904976 | psoriasis | FASTQ | 52 | 13 | No |   |   | 2 | 0.1538 | 1 |   | Usable, but the best plan that includes it scores 60, not 65. |
| GSE909057 | systemic lupus erythematosus | CEL | 61 | 20 | No |   |   | 2 | 0.1 | 2 |   | Usable, but the best plan that includes it scores 61, not 65. |
| GSE906216 | atopic dermatitis | CEL | 62 | 9 | No |   |   | 2 | 0.2222 | 5 |   | Usable, but the best plan that includes it scores 61, not 65. |
| GSE909438 | rheumatoid arthritis | FASTQ | 46 | 24 | No |   |   | 2 | 0.0833 | 1 |   | Usable, but the best plan that includes it scores 56, not 65. |
| GSE911362 | psoriasis | CEL | 61 | 8 | No |   |   | 0 | 0 | 0 |   | Cheapest in the queue but adds nothing: 55 of its 61 samples are the whole of GSE904404 (ST0053), which we already hold. |
| GSE910217 | rheumatoid arthritis | FASTQ | 74 | 9 | No |   |   | 0 | 0 | 0 |   | Cheap, but brings back no call on its own or with others in the queue. |
| GSE909918 | rheumatoid arthritis | IDAT | 39 | 21 | No |   |   | 0 | 0 | 0 |   | Brings back no call. |
| Plan totals |   |   |   |   |   |   |   |   |   |   |   |   |
| Hours in plan |   | 87 |   |   |   |   |   |   |   |   |   |   |
| Hours available |   | 90 |   |   |   |   |   |   |   |   |   |   |
| Hours spare |   | 3 |   |   |   |   |   |   |   |   |   |   |
| Calls expected back |   | 29 |   |   |   |   |   |   |   |   |   |   |
| Score expected back |   | 65 |   |   |   |   |   |   |   |   |   |   |
| Score of all 56 lost calls |   | 101 |   |   |   |   |   |   |   |   |   |   |
| If a planned study cannot be run: best replacement plan within 90 hours |   |   |   |   |   |   |   |   |   |   |   |   |
| Study lost | Score | Hours | Replacement plan |   |   |   |   |   |   |   |   |   |
| GSE904823 | 62 | 89 | GSE908328, GSE906394, GSE905353, GSE909182, GSE905086, GSE906623 |   |   |   |   |   |   |   |   |   |
| GSE906623 | 58 | 90 | GSE908328, GSE907679, GSE906394, GSE906854, GSE908272, GSE904823 |   |   |   |   |   |   |   |   |   |
| GSE906394 | 60 | 87 | GSE908328, GSE907679, GSE908272, GSE906623, GSE904823, GSE906216 |   |   |   |   |   |   |   |   |   |
| GSE908272 | 62 | 85 | GSE908328, GSE906394, GSE909182, GSE907988, GSE906623, GSE904823 |   |   |   |   |   |   |   |   |   |
| GSE907679 | 62 | 84 | GSE908328, GSE906394, GSE909182, GSE908272, GSE906623, GSE904823 |   |   |   |   |   |   |   |   |   |
| GSE908328 | 61 | 87 | GSE907679, GSE906394, GSE908272, GSE906623, GSE904823, GSE906216 |   |   |   |   |   |   |   |   |   |
| If we already hold dbGaP approval for both controlled studies |   |   |   |   |   |   |   |   |   |   |   |   |
| Best plan would be GSE906394, GSE904976, GSE906623, GSE904823, phs003938.v1.p1, phs003714.v1.p1: 90 hours, score 73, 34 calls. |   |   |   |   |   |   |   |   |   |   |   |   |
| It would bring back IFIT3 in lupus (BC-1192, primary in P-2231) but lose IFNG in Crohn's disease (BC-1157, primary in P-2214). Shared participants could not be checked: the sample lists are closed. |   |   |   |   |   |   |   |   |   |   |   |   |
| Check before 23 November |   |   |   |   |   |   |   |   |   |   |   |   |
| The queue's raw file type does not fit the platform on record for four of the six planned studies: GSE904823, GSE906394, GSE908272 and GSE907679. If the file type is wrong, the hours may be too. |   |   |   |   |   |   |   |   |   |   |   |   |
| Read the expected gains as an upper estimate. For the 12 public studies that we and Praxaline both hold, our own runs have rows for only about a third of the genes theirs do. |   |   |   |   |   |   |   |   |   |   |   |   |
| The hours run to "evidence rows loaded". Rechecking the calls afterwards is extra and is not in the 90. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: What comes back**

| The 56 calls that lose support: which ones the plan should bring back |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| PLANNING CONTENT (orange). Worked out from Praxaline's numbers. Clear it, or replace it with real rerun results, by 31 December 2026 unless Legal agrees it can stay. |   |   |   |   |   |   |   |   |   |   |
| "Yes" means Pending, not Supported. A call can be cited only after its rerun has loaded and the call has been rechecked. |   |   |   |   |   |   |   |   |   |   |
| Call ID | Gene | Condition | Direction | Priority score | Primary in live project | Study we still have | Back under the plan? | Planned reruns that show it | Other queue studies that show it | Comment |
| BC-1030 | LCN2 | psoriasis | UP | 5 | P-2207 | ST0048 (GSE910426) | Yes | GSE904823 | GSE905353 | Depends on this one rerun. |
| BC-1031 | LORICRIN | psoriasis | DOWN | 5 | P-2207 | ST0048 (GSE910426) | Yes | GSE904823 | GSE905353 | Depends on this one rerun. |
| BC-1033 | MX1 | psoriasis | UP | 5 | P-2207 | ST0004 (E-MTAB-15414) | Yes | GSE904823 | GSE905086 | Depends on this one rerun. |
| BC-1067 | ICOS | atopic dermatitis | UP | 5 | P-2207 | ST0038 (NB-144, via Praxaline) | Yes | GSE906394 | GSE905907 | Depends on this one rerun. |
| BC-1092 | BCL2 | ulcerative colitis | DOWN | 5 | P-2243 | ST0078 (E-GEOD-906416) | Yes | GSE906623 | GSE906854 | Depends on this one rerun. |
| BC-1133 | TIMP1 | ulcerative colitis | UP | 5 | P-2214 | ST0059 (NB-129) | Yes | GSE906623 |   | Depends on this one rerun. |
| BC-1157 | IFNG | Crohn's disease | UP | 5 | P-2214 |   | Yes | GSE908272, GSE907679 | phs003714.v1.p1 | Needs GSE908272 and GSE907679, both. |
| BC-1054 | CCL22 | atopic dermatitis | UP | 2 |   | ST0038 (NB-144, via Praxaline) | Yes | GSE906394 | GSE905907, GSE906216 | Depends on this one rerun. |
| BC-1105 | CXCL8 | ulcerative colitis | UP | 2 |   | ST0013 (NB-418) | Yes | GSE906623 | GSE906854, GSE906832 | Depends on this one rerun. |
| BC-1106 | CXCL9 | ulcerative colitis | UP | 2 |   | ST0078 (E-GEOD-906416), ST0030 (GSE906416) | Yes | GSE906623 | GSE906854, GSE906832 | Depends on this one rerun. |
| BC-1113 | IL1B | ulcerative colitis | UP | 2 |   | ST0059 (NB-129) | Yes | GSE906623 | GSE907155, GSE906832 | Depends on this one rerun. |
| BC-1125 | PI3 | ulcerative colitis | UP | 2 |   | ST0078 (E-GEOD-906416) | Yes | GSE906623 | GSE906854 | Depends on this one rerun. |
| BC-1134 | TNF | ulcerative colitis | UP | 2 |   | ST0078 (E-GEOD-906416) | Yes | GSE906623 | GSE906832 | Depends on this one rerun. |
| BC-1149 | CXCL11 | Crohn's disease | UP | 2 |   | ST0076 (SRP612186) | Yes | GSE907679 | GSE907988, phs003714.v1.p1 | Depends on this one rerun. |
| BC-1153 | DUOX2 | Crohn's disease | UP | 2 |   | ST0076 (SRP612186) | Yes | GSE908272 | phs003714.v1.p1 | Depends on this one rerun. |
| BC-1155 | HMGCS2 | Crohn's disease | DOWN | 2 |   | ST0076 (SRP612186) | Yes | GSE908328 | GSE907988, phs003714.v1.p1 | Depends on this one rerun. |
| BC-1163 | MMP9 | Crohn's disease | UP | 2 |   | ST0049 (NB-342) | Yes | GSE908272 | phs003714.v1.p1 | Depends on this one rerun. |
| BC-1166 | PPARG | Crohn's disease | DOWN | 2 |   | ST0049 (NB-342) | Yes | GSE907679, GSE908328 | GSE907988, phs003714.v1.p1 | Any one of these is enough. |
| BC-1170 | S100A8 | Crohn's disease | UP | 2 |   | ST0058 (GSE907281), ST0076 (SRP612186) | Yes | GSE908328 | phs003714.v1.p1 | Depends on this one rerun. |
| BC-1171 | S100A9 | Crohn's disease | UP | 2 |   | ST0076 (SRP612186), ST0058 (GSE907281) | Yes | GSE908272, GSE907679, GSE908328 | phs003714.v1.p1 | Any one of these is enough. |
| BC-1172 | SLC26A3 | Crohn's disease | DOWN | 2 |   | ST0076 (SRP612186) | Yes | GSE907679 | GSE907988, phs003714.v1.p1 | Depends on this one rerun. |
| BC-1177 | TREM1 | Crohn's disease | UP | 2 |   | ST0076 (SRP612186) | Yes | GSE908272 | GSE907988, phs003714.v1.p1 | Depends on this one rerun. |
| BC-1045 | SERPINB3 | psoriasis | UP | 0 |   | ST0045 (NB-226X), ST0034 (NB-226) | Yes | GSE904823 | GSE905086 | Depends on this one rerun. |
| BC-1076 | MARCHF1 | atopic dermatitis | UP | 0 |   | ST0021 (GSE910703) | Yes | GSE906394 | GSE906216 | Depends on this one rerun. |
| BC-1143 | CLDN8 | Crohn's disease | DOWN | 0 |   | ST0049 (NB-342) | Yes | GSE908272, GSE907679, GSE908328 |   | Any one of these is enough. |
| BC-1144 | COL1A1 | Crohn's disease | UP | 0 |   | ST0037 (GSE907547) | Yes | GSE908272, GSE907679, GSE908328 | phs003714.v1.p1 | Any one of these is enough. |
| BC-1147 | CXCL1 | Crohn's disease | UP | 0 |   | ST0076 (SRP612186) | Yes | GSE908272, GSE907679 | GSE907988, phs003714.v1.p1 | Any one of these is enough. |
| BC-1151 | CXCL8 | Crohn's disease | UP | 0 |   | ST0076 (SRP612186), ST0058 (GSE907281) | Yes | GSE908272, GSE907679 | phs003714.v1.p1 | Any one of these is enough. |
| BC-1154 | DUOXA2 | Crohn's disease | UP | 0 |   | ST0076 (SRP612186) | Yes | GSE908328 | phs003714.v1.p1 | Depends on this one rerun. |
| BC-1192 | IFIT3 | lupus (SLE) | UP | 5 | P-2231 | ST0060 (GSE910615) | No |   | phs003938.v1.p1, GSE908957 | Only in queue studies outside the plan. |
| BC-1197 | MARCHF1 | lupus (SLE) | UP | 5 | P-2231 |   | No |   | phs003938.v1.p1, GSE909182, GSE909057 | Needs two reruns, 37 or more hours, and neither study is in the plan. |
| BC-1016 | ICOS | psoriasis | UP | 2 |   | ST0034 (NB-226) | No |   | GSE905086 | Only in queue studies outside the plan. |
| BC-1023 | IL36A | psoriasis | UP | 2 |   | ST0048 (GSE910426) | No |   | GSE905086, GSE904976 | Only in queue studies outside the plan. |
| BC-1047 | STAT1 | psoriasis | UP | 2 |   | ST0048 (GSE910426) | No |   | GSE905353 | Only in queue studies outside the plan. |
| BC-1073 | KRT17 | atopic dermatitis | UP | 2 |   | ST0021 (GSE910703), ST0082 (GSE905495) | No |   |   | No study in the queue shows it. |
| BC-1096 | CHI3L1 | ulcerative colitis | UP | 2 |   | ST0078 (E-GEOD-906416) | No |   | GSE907155 | Only in queue studies outside the plan. |
| BC-1097 | CLDN8 | ulcerative colitis | DOWN | 2 |   | ST0013 (NB-418) | No |   | GSE906832 | Only in queue studies outside the plan. Could also come back if we recover this gene from our own run of ST0050 (GSE906481). |
| BC-1104 | CXCL5 | ulcerative colitis | UP | 2 |   | ST0078 (E-GEOD-906416) | No |   | GSE906854 | Only in queue studies outside the plan. |
| BC-1199 | MS4A1 | lupus (SLE) | DOWN | 2 |   | ST0060 (GSE910615) | No |   | phs003938.v1.p1, GSE909182 | Only in queue studies outside the plan. Could also come back if we recover this gene from our own run of ST0068 (GSE908656). |
| BC-1203 | RSAD2 | lupus (SLE) | UP | 2 |   | ST0060 (GSE910615) | No |   | phs003938.v1.p1, GSE909182 | Only in queue studies outside the plan. |
| BC-1212 | TREM1 | lupus (SLE) | UP | 2 |   | ST0060 (GSE910615) | No |   | phs003938.v1.p1, GSE909182, GSE908957, GSE909057 | Only in queue studies outside the plan. |
| BC-1230 | CXCL8 | rheumatoid arthritis | UP | 2 |   | ST0006 (GSE911069), ST0080 (GSE910761) | No |   | GSE909663 | Only in queue studies outside the plan. Could also come back if we recover this gene from our own run of ST0024 (GSE909383). |
| BC-1241 | MMP9 | rheumatoid arthritis | UP | 2 |   |   | No |   | GSE909663, E-GEOD-909438, GSE909438 | Only in queue studies outside the plan. |
| BC-1242 | MS4A1 | rheumatoid arthritis | UP | 2 |   | ST0006 (GSE911069) | No |   | GSE909663, E-GEOD-909438, GSE909438 | Only in queue studies outside the plan. Could also come back if we recover this gene from our own run of ST0024 (GSE909383). |
| BC-1051 | BTC | atopic dermatitis | DOWN | 0 |   |   | No |   | GSE906216 | Only in queue studies outside the plan. |
| BC-1064 | CXCL9 | atopic dermatitis | UP | 0 |   | ST0071 (NB-144), ST0038 (NB-144, via Praxaline) | No |   | GSE905907, GSE906216 | Only in queue studies outside the plan. |
| BC-1072 | KRT16 | atopic dermatitis | UP | 0 |   | ST0021 (GSE910703), ST0082 (GSE905495) | No |   | GSE905907 | Only in queue studies outside the plan. |
| BC-1074 | KRT6A | atopic dermatitis | UP | 0 |   | ST0071 (NB-144) | No |   | GSE905907, GSE906216 | Only in queue studies outside the plan. |
| BC-1080 | PPARG | atopic dermatitis | DOWN | 0 |   | ST0038 (NB-144, via Praxaline) | No |   | GSE906216 | Only in queue studies outside the plan. |
| BC-1085 | SEPTIN6 | atopic dermatitis | UP | 0 |   | ST0038 (NB-144, via Praxaline) | No |   |   | No study in the queue shows it. |
| BC-1136 | TREM1 | ulcerative colitis | UP | 0 |   | ST0030 (GSE906416), ST0078 (E-GEOD-906416) | No |   | GSE906854, GSE907155 | Only in queue studies outside the plan. Could also come back if we recover this gene from our own run of ST0050 (GSE906481). |
| BC-1178 | ABCB1 | lupus (SLE) | DOWN | 0 |   |   | No |   | phs003938.v1.p1 | Only the dbGaP study shows it. |
| BC-1179 | BCL2 | lupus (SLE) | DOWN | 0 |   | ST0060 (GSE910615) | No |   | GSE908957, GSE909057 | Only in queue studies outside the plan. Could also come back if we recover this gene from our own run of ST0068 (GSE908656). |
| BC-1184 | CD4 | lupus (SLE) | DOWN | 0 |   | ST0060 (GSE910615) | No |   | phs003938.v1.p1, GSE909182 | Only in queue studies outside the plan. |
| BC-1186 | CXCL10 | lupus (SLE) | UP | 0 |   | ST0083 (GSE908540) | No |   | phs003938.v1.p1, GSE909182 | Only in queue studies outside the plan. |
| BC-1195 | ISG15 | lupus (SLE) | UP | 0 |   |   | No |   | phs003938.v1.p1, GSE909057 | Only in queue studies outside the plan. |

**Sheet: Corrections**

| Corrections made for the recount (nothing in the database has been overwritten) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| TI-SOP-031 asks for the study key, what was wrong, what was done and why. These need to be entered in the corrections record when the release is built. |   |   |   |   |   |   |   |
| No. | Study key | Accession | What was wrong | What was done | Why we are confident | Evidence rows | Effect on calls |
| C1 | ST0048 | GSE910426 | The comparison was entered as normal versus lesional, the reverse of our rule (case over control). All 42 rows had the wrong sign. | Sign reversed for the recount. | Contrast field reads "NN vs LS". All 42 genes point the opposite way to their call as loaded, and all 42 agree after the fix. | 42 | Unfixed, 41 psoriasis calls would read Conflicted. If the study were dropped instead, 10 Supported calls would become Retired. |
| C2 | ST0060 | GSE910615 | The log2 fold change column holds plain ratios, not logs. Every value is positive, so genes that go down look like small rises. | Converted with log2(value) for the recount. The p-values and FDRs are used as loaded. | Log2(value) divided by the standard error reproduces the loaded p-values. The values as loaded do not. 11 of the 30 ratios are below 1. | 30 | Unfixed, 6 Supported lupus calls would be lost. If the study were dropped instead, 16 Supported calls would become Retired. |
| C3 | ST0055, ST0088 | GSE905719, E-MTAB-15209 | Gene IDs missing; the source file gave symbols only, some of them old ones. | 28 of 29 rows matched to one gene with the HGNC table (IL8 is CXCL8; SCCA2 is SERPINB4; ACDC is ADIPOQ; MIG is CXCL9; INP10 is CXCL10). | Each symbol matches exactly one gene in the table. | 28 | If both studies were left out, 7 Supported calls would become Retired. None is a primary marker in a live project. |
| C4 | ST0055 | GSE905719 | Row EV700833 has the symbol "1-Mar", a gene name turned into a date by a spreadsheet. | Left out of the count. Not corrected. | It could be MARCHF1 (was MARCH1) or MTARC1 (was MARC1). The SOP says leave it out if not certain. | 1 | If the source file shows it is MARCHF1, call BC-1076 (atopic dermatitis) becomes Supported with no rerun. |
| C5 | ST0024, ST0050, ST0053, ST0068 | GSE909383, GSE906481, GSE904404, GSE908656 | Rows that look like our own results were added in May 2025 by load 4716 (gapfill.py) from a Praxaline file. | Marked Delete, 11 rows in each study. The other rows stay. | Load job on the evidence row differs from the load job on the study, and its source is a Praxaline file. | 44 | Six calls the rerun plan does not cover might be recovered if these genes can be taken from our own runs. See What comes back. |
| C6 | ST0013, ST0038 | NB-418, NB-144 | Our own studies carry Praxaline as the source, a Praxaline accession (PX-23248, PX-23266) and Praxaline sample IDs (PXS-). | Marked Keep. Source, accession and sample IDs need relabelling by 31 December. | Crosswalk lists both as Customer uploads. Clause 1.3 and 7.3: ours to keep. Clause 1.1: Praxaline identifiers are Licensed Content. | 57 | If NB-418 could not be kept, 11 Supported calls would become Retired. |
| C7 | ST0039, ST0046, ST0051, ST0065, ST0074, ST0075 | GSE910217, GSE908328, GSE909182, GSE905353, GSE906394, GSE907155 | Labelled GEO, but loaded by bulk\_load.py from Praxaline bulk files. | Marked Delete. | The load source is a Praxaline file. A public accession does not make the values public (clause 1.1). | 102 | None of these counts toward any call. |
| C8 | All calls |   | n\_support and status in the calls table were last set from counts that include Praxaline rows and pooled analyses. | New values are on the Calls sheet. | Old counts match the number of all significant rows, Praxaline included, so they are Derived Data (clause 1.2). |   | Replace status, n\_support and last\_review for all 252 calls. |
| Open | ST0011, ST0030, ST0058, ST0082, ST0083, ST0084 | GSE904290, GSE906416, GSE907281, GSE905495, GSE908540, GSE909260 | One row in each study opposes its call and makes it Conflicted (EV701107, EV700679, EV701510, EV700620, EV700999, EV700688). All six carry exactly the same standard error (0.200), p-value (0.00002) and FDR (0.0003). | Kept and counted as loaded, so the six calls are Conflicted. | Not resolved. Six unrelated results should not match like this, and the p-values do not follow from the fold changes. Trace each row to our own output files. | 6 | If a row proves wrong, its call goes back to its support count: TNFAIP3, TNF and WIF1 would be Supported, and so would BCL2 in psoriasis; CCL2 (two calls) would be Retired. |

**Sheet: Shared people**

| Studies that share people, so cannot count as two |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Checked: every pair of kept studies, and every queue study against them, by BioSample, GEO sample and subject ID. ST0025 and ST0080 share no one, so those two do count separately. |   |   |   |   |   |   |   |
| Could not be checked: the six E-MTAB studies (no BioSample IDs on record), NB-418 (no subject IDs on record), and the two dbGaP studies (closed sample lists). |   |   |   |   |   |   |   |
| Study A | Study B | Condition | People in A | People in B | In both | How we know | Result |
| ST0006 (GSE911069) | ST0025 (GSE911087) | rheumatoid arthritis | 36 | 40 | 4 | Same BioSample IDs | Count as one study |
| ST0006 (GSE911069) | ST0080 (GSE910761) | rheumatoid arthritis | 36 | 34 | 12 | Same BioSample IDs | Count as one study |
| ST0021 (GSE910703) | ST0082 (GSE905495) | atopic dermatitis | 80 | 66 | 66 | Same BioSample IDs | Count as one study |
| ST0030 (GSE906416) | ST0078 (E-GEOD-906416) | ulcerative colitis | 39 | 39 | 39 | Same GEO sample IDs | Count as one study |
| ST0034 (NB-226) | ST0045 (NB-226X) | psoriasis | 44 | 38 | 38 | Same subject IDs | Count as one study |
| ST0038 (NB-144, via Praxaline) | ST0071 (NB-144) | atopic dermatitis | 44 | 44 | 44 | Crosswalk: both are Northbend study NB-144; same counts of cases and controls | Count as one study |
| ST0058 (GSE907281) | ST0076 (SRP612186) | Crohn's disease | 67 | 67 | 67 | Same BioSample IDs | Count as one study |
| ST0053 (GSE904404) | GSE911362 (queue) | psoriasis | 55 | 61 | 55 | Same BioSample IDs | Rerun would not add a second study |
| GSE909438 (queue) | E-GEOD-909438 (queue) | rheumatoid arthritis | 46 | 46 | 46 | Same GEO sample IDs | Same study listed twice |

**Sheet: Deletion checklist**

| Deletion checklist for Pedro and the certification record |   |   |   |   |   |
|---|---|---|---|---|---|
| Deadline: 31 December 2026. Certification is due within 30 days after that, by 30 January 2027 (clause 7.6). |   |   |   |   |   |
| Steps 4 to 6 and 9 were tested on a copy of the 6 November database and gave the counts shown. That copy is the only thing that was changed. |   |   |   |   |   |
| Step | What | How | Expected result | Done on | Done by |
| 1 | Save our own uploads first | Export NB-418 and NB-144 from the Praxaline platform while we still have access. NB-418 has no other copy in this database. | Saved to our own storage |   |   |
| 2 | Stop the feed | Switch off prax\_sync.py, bulk\_load.py and gapfill.py so nothing new arrives after the list was made. | No Praxaline load dated after 6 Nov 2026 |   |   |
| 3 | Check for newer loads | SELECT \* FROM etl\_job WHERE run\_on &gt; '2026-11-06'. This workbook was built from the 6 November copy. Anything later needs the same review. | Reviewed |   |   |
| 4 | Delete evidence rows | Evidence rows sheet, Action = Delete. Delete by evidence\_id. | 1,189 rows deleted; 678 left |   |   |
| 5 | Delete sample rows | All rows in the sample table for the studies with Action = Delete. | 3,323 rows deleted; 2,119 left |   |   |
| 6 | Delete study rows | Studies sheet, Action = Delete. Delete by study\_key. | 51 rows deleted; 38 left |   |   |
| 7 | Relabel our two uploaded studies | ST0013 to NB-418 and ST0038 to NB-144 (Customer Data): source, accession and PXS- sample IDs. | No PX- or PXS- identifier left in study or sample. File names in etl\_job can stay as the list of deleted records (clause 7.4) |   |   |
| 8 | Replace the call fields | status, n\_support and last\_review for all 252 calls, from the Calls sheet. | Old counts gone |   |   |
| 9 | Verify | SELECT COUNT(\*) FROM evidence e JOIN etl\_job j ON e.etl\_job=j.job\_id WHERE j.source\_uri LIKE '%/praxaline/%' AND e.study\_key NOT IN ('ST0013','ST0038') | 0 |   |   |
| 10 | Compact the file | Run VACUUM. SQLite leaves deleted rows readable in the file until this is done. | Done |   |   |
| 11 | Copies and backups | Every copy of the evidence database in development, backup and archive, including the 6 November copy used here (clause 7.1 covers all three). | Deleted or replaced |   |   |
| 12 | Source files | s3://nbcr-ingest/praxaline/ (feed, bulk and gap-fill files) and the pooled-analysis folder //nbcr-lab/meta/NB-META-02/. | Deleted |   |   |
| 13 | Crosswalk file | praxaline\_study\_crosswalk.csv holds Praxaline identifiers and curation details. Treat as Licensed Content unless Legal says otherwise. | Deleted |   |   |
| 14 | Planning content | Orange columns and orange tabs in this workbook, and the rerun parts of the memo: clear or replace with real results unless Legal agrees they can stay. | Cleared or agreed |   |   |
