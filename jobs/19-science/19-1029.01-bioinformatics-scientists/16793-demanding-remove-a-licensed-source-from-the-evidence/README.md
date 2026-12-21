# Remove a licensed source from the evidence database

[All jobs](../../../README.md) › [Science](../../README.md) › [Bioinformatics Scientists](../README.md) › demanding assignment for O\*NET task 16793

> **O\*NET task:** Manipulate publicly accessible, commercial, or proprietary genomic, proteomic, or post-genomic databases.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out what must be deleted when a data licence ends, which biomarker findings still stand, and which public studies to rerun in 90 hours. |
|:---|:---|
| Employer (invented) | Northbend Clinical Research, Inc., Cincinnati, OH |
| To hand over | Excel workbook and Word memo of up to two pages |
| Time a person needs from scratch | **28 hours** (three estimates: 28, 28, 28) |
| Left for a person after the AI | **10 minutes**, so 99.4% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 8 minutes, 10 minutes, 10 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#evidence-db** | Tuesday, November 17, 2026
>
> **Dana Palmer** 8:41 AM  
> Praxaline is not being renewed. Licence ends Dec 31 and Lawrence in Legal has to certify we've deleted their content. I need you to work out what comes out of the evidence database, and what we have left to stand on once it's gone.
>
> **Dana Palmer** 8:43 AM  
> Three things I need back:
> 1. What goes and what stays, down to the evidence row, with the reason.
> 2. The status of every biomarker call in the January release, with Praxaline gone.
> 3. Which public studies we rerun ourselves before the freeze on Dec 18. Earl's queue has the hours. We have 90 analyst hours and no more. Tell me what the plan gets back and what it doesn't.
>
> **Earl Thomas** 8:50 AM  
> Queue is in the folder. All of those have raw files listed in the public archives. One analyst on it, runs start Nov 23.
>
> **Dana Palmer** 8:52 AM  
> For planning you can assume a rerun gives about what Praxaline's numbers show for the same study. Don't call anything Supported on that basis though.
>
> **Rachel Hanson** 8:58 AM  
> From the project side: I need to know which primary markers in live projects we can't cite in January, by project, so I can warn the leads this week.
>
> **Dana Palmer** 9:04 AM  
> Format: one Excel workbook (.xlsx) with the study list, the evidence rows, the calls and the rerun plan. We keep it as the record for the certification, so it'll still be here after December. Plus a Word memo (.docx) to me, two pages max. Lawrence and Rachel will both read it, so plain language. Put the decisions first, then how sure you are of them.
>
> Don't change the database itself. Pedro will run the deletions from your workbook.
>
> Files:
> - `evidence_db_2026-11-06.sqlite`
> - `praxaline_study_crosswalk.csv`
> - `public_sample_index.csv`
> - `gene_symbols_hgnc.tsv`
> - `praxaline_licence_termination_terms.pdf`
> - `evidence_rules_TI-SOP-031.docx`
> - `reprocessing_queue.xlsx`

Files that came with it ([all of them as text](inputs-as-text.md)):

- [evidence\_db\_2026-11-06.sqlite](inputs/evidence_db_2026-11-06.sqlite) · SQLite database, 484 KB
- [evidence\_rules\_TI-SOP-031.docx](inputs/evidence_rules_TI-SOP-031.docx) · Word document, 37 KB
- [gene\_symbols\_hgnc.tsv](inputs/gene_symbols_hgnc.tsv) · table, 2 KB
- [praxaline\_licence\_termination\_terms.pdf](inputs/praxaline_licence_termination_terms.pdf) · PDF, 4 KB
- [praxaline\_study\_crosswalk.csv](inputs/praxaline_study_crosswalk.csv) · CSV table, 2 KB
- [public\_sample\_index.csv](inputs/public_sample_index.csv) · CSV table, 142 KB
- [reprocessing\_queue.xlsx](inputs/reprocessing_queue.xlsx) · Excel workbook, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [praxaline\_exit\_memo.docx](output/praxaline_exit_memo.docx) · Word document, 39 KB
- [praxaline\_exit\_record.xlsx](output/praxaline_exit_record.xlsx) · Excel workbook, 204 KB

praxaline\_exit\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="praxaline_exit_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="praxaline_exit_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dana, I've built the Excel workbook for the certification record and a two-page Word memo. The database is unchanged; I tested the deletion list on a copy.
>
> 1. **What goes:** 51 of 89 studies and 1,189 of 1,867 evidence rows. Pedro should not delete by the source label. That would miss Praxaline content in 11 studies labelled as public or ours, and wipe out two that are ours (NB-418 and NB-144).
> 2. **January calls:** 190 of 252 stay Supported. Another 56 lose support, and six are Conflicted.
> 3. **Reruns:** I recommend six studies, using 87 of the 90 hours.
>    - **What comes back:** we expect 29 of the 56 lost calls, including seven of the nine lost primary markers. They are Pending until rerun and rechecked.
>    - **What doesn't:** no lupus or rheumatoid arthritis call comes back.
> 4. **Rachel:** 11 primary markers across all five live projects can't be cited now. The memo lists them by project.
>
> **How far to trust this**
> - The 190 depend on two data corrections: one psoriasis study was entered back to front, and one lupus study was not on the log scale. If you dropped those two studies instead, 26 Supported calls would fall.
> - The six rows behind the Conflicted calls carry identical error and significance values, which looks wrong. Someone should trace them before the freeze.
> - The 29 is an upper estimate. Where we and Praxaline hold the same study, our own runs list only about a third of the genes theirs do.
>
> **Questions**
> - **Earl:** are the raw file types right? Four of the six planned studies don't match the platform we have on record, so their hours may be off.
> - **Earl:** do we already hold dbGaP (controlled-access) approval? I assumed not and left those two studies out. With it, a better plan exists.
> - **Lawrence:** can the rerun forecasts stay on file after December 31? They were worked out from Praxaline's numbers, so I marked them orange in the workbook and suggest clearing them. The memo contains them too.
>
> The deletion list is based on the November 6 copy, so anything loaded since needs the same check. NB-418 should be exported from Praxaline's platform before access ends, because the database has no other copy of it.
>
> Files are in /work/output:
> - praxaline_exit_record.xlsx
> - praxaline_exit_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The deletion list and all 252 marker results held up when I recalculated them. The memo answers every question and flags its doubts. The remaining slips are small and change no deletion, status or rerun choice.
- **Nothing** (the middle answer). I recalculated the deletion list, all 252 call statuses and the rerun plan from the database, and everything matched. The remaining faults are small notes and wording that change no deletion, status or decision.
- **Nothing**. The deletion list, call statuses, project warnings and rerun plan are sound and clearly explained. The known slips are small: a missing review date, a narrow final check and two loose comments. None changes a decision or what gets deleted.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **8 minutes**. Settle the review date for the recounted calls, add it to the Calls sheet for all 252, and make checklist step 8 and the matching corrections note point to it.
- **10 minutes** (counts). Settle the date these calls were rechecked, add it to the Calls sheet as the new last review date for all 252, and match step 8 and the Corrections note.
- **10 minutes**. Settle which review date applies, normally the 17 November reassessment, add it for all 252 calls on the Calls sheet, and match the wording in step 8 and the Corrections sheet.

### Confirmed mistakes

Mistakes that matter:

1. Step 8 of the deletion checklist tells Pedro to replace each call's last review date from the Calls sheet. That sheet has no review date, and none is given elsewhere, so he cannot finish the step without asking. *(missing)*

Slips that would do no harm:

1. The final check query looks only for files in Praxaline folders. It would still report zero if the pooled study NB-META-02, which must also be deleted, were left in. The row counts in earlier steps would catch this. *(does not work)*
2. The workbook says every pair of kept studies was checked for shared people. Northbend's own studies and the public ones carry different kinds of ID, so overlap between them could not be detected. This should be listed as a limit. *(reasoning or advice)*
3. Two rerun comments mislead. Lupus marker MARCHF1 is said to need at least 37 hours, but the cheapest listed pair takes 35, using a controlled-access study. Eczema marker BTC sounds recoverable, but no queued rerun could restore it. *(fact or figure)*

The verdict: The deletion list, all 252 call statuses, the project warnings and the 87-hour rerun plan are correct, and the doubts are stated openly. The faults are small: one checklist step lacks a review date, the final check has a gap, and a few notes are loose.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It traces every row to its load file, catching hidden vendor content, wrongly labelled own studies, duplicate cohorts and two mis-entered studies. | It traces every evidence row to its load file, catching hidden Praxaline content and wrongly labelled in-house studies that a simple source filter would miss. | It traces every row to its load file, catching Praxaline data hidden under public labels and sparing Northbend's own two studies. |
| What holds it back | Checklist step 8 sends Pedro to the Calls sheet for a review date that is not there, so he must ask. | Deletion checklist step 8 sends Pedro to the Calls sheet for a last review date that is not there, so he must ask. | Deletion checklist step 8 sends Pedro to the Calls sheet for a last review date that is not there. |
| Why this grade | It answers all three questions and Rachel's, finds traps most specialists would partly miss, and says plainly what is uncertain. The missing review date costs one quick question and does not affect what gets deleted or cited. | It answers all three questions, finds hidden licensed data, reversed and mis-scaled studies and shared patients, and is honest about doubts. The missing review date costs one question. Most professionals would miss some of these traps. | My own recount matched the deletion list and all 252 call statuses. It finds hidden data errors most people would miss, gives a workable rerun plan and is honest about doubts. The missing review date needs one quick question. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the delete/keep split from etl\_job sources and the crosswalk: 1,189 of 1,867 rows and 51 of 89 studies go, 678 rows and 38 studies stay. Every row on the Evidence rows sheet agrees.
- Recomputed all 252 calls under TI-SOP-031, with the sign flip, log2 conversion, symbol mapping and shared-subject checks: 190 Supported, 56 Retired, 6 Conflicted. Every call's status, independent-study count, supporting studies and project use agrees.
- Recomputed shared people by BioSample, GEO sample and subject ID. The overlap pairs and counts on the Shared people sheet are correct.
- Ran every rerun combination within 90 hours: the best is the submitted plan (87 h, 29 calls, 65 of 101 points) and the next best scores 62. The dbGaP plan (90 h, 73 points, 34 calls) and the fallback scores agree.
- Ran the sensitivity cases. Dropping the two corrected studies loses 26 Supported calls (10 + 16), dropping NB-418 loses 11, and dropping both symbol-only studies loses 7. 95 calls rest on exactly two studies. All agree.
- Checked the six opposing rows: SE 0.200, p 0.00002 and FDR 0.0003 are identical in all six, as stated.
- Checked the primary markers by project: 11 unique markers cannot be cited and 37 can. Clients and due dates agree with the database.
- Checked the sample deletion counts (3,323 deleted, 2,119 left), the raw-file and platform mismatches, the licence clauses, the \$27,500 figure and the 30 January date. All are correct.
- Viewed both memo pages and a sample of the workbook page images. The memo is two pages and readable, and the workbook has no formula errors.

Inspector 2:

- Deletion list rebuilt from load job, crosswalk and pooled-study lineage: 51 studies and 1,189 rows go, 38 and 678 stay. Every row's action matches.
- All 252 calls recomputed under TI-SOP-031 with the two data corrections, symbol mapping and shared-subject checks: 190 Supported, 56 Retired, 6 Conflicted. Status, study counts, supporting studies, scores and projects match on every call.
- Shared-sample checks by BioSample, GEO sample and subject ID: all the listed overlaps are confirmed and none is missing.
- Corrections tested. GSE910426 is reversed, GSE910615 holds plain ratios, and '1-Mar' is ambiguous. The stated effects (41, 10, 16, 26, 7 and 11 calls) all reproduce.
- Every rerun combination within 90 hours searched: the best is the submitted plan (87 hours, score 65, 29 calls) and the next best scores 62. The fallback plans and the 73-point dbGaP plan also match.
- Memo project table, the 11 uncitable primary markers, the 37 citable ones, due dates, licence clauses and the \$27,500 figure all agree with the inputs.
- No gene, value or statistic is left on any deleted evidence row. Sample row counts of 3,323 deleted and 2,119 kept are right.
- Memo is two pages and readable. The workbook pages I viewed are readable.
- Checklist verification query run on a copy with the NB-META-02 rows deliberately left in: it still returned 0.
- Observation, not counted as a mistake: NB-META-05 is kept because its recorded sources are both kept studies. However, 12 of its 35 genes have no row in either source, and its standard errors are smaller than two studies could give. Its lineage is worth confirming before certification.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. DELETE 1,189 of 1,867 evidence rows and keep 678. Deleted: 998 rows in 44 Praxaline studies, 102 in six GEO-labelled studies, 44 gap-fill rows, 45 in NB-META-02. That is 51 whole study records deleted and 38 kept, four of which lose 11 rows each.
   - The work **agrees**
2. The 44 Praxaline study keys: ST0001, ST0002, ST0003, ST0005, ST0007, ST0009, ST0010, ST0012, ST0016, ST0017, ST0019, ST0020, ST0022, ST0023, ST0026, ST0027, ST0028, ST0029, ST0031, ST0032, ST0033, ST0035, ST0040, ST0041, ST0042, ST0044, ST0047, ST0052, ST0054, ST0056, ST0057, ST0061, ST0062, ST0063, ST0067, ST0069, ST0070, ST0072, ST0073, ST0077, ST0079, ST0081, ST0086, ST0087.
   - The work **agrees**
3. The sample rows of the 44 Praxaline studies and the six GEO-labelled studies (3,323 of 5,442) should go too. A worker who goes by the Praxaline label alone deletes 1,055 rows: 191 are missed or kept in error and 57 are Northbend's own.<br>Licence clause 7.7 charges \$2,500 for each study record kept in breach. The 11 studies a label check misses would cost \$27,500. Mentioning this is useful but not required.
   - The work **agrees**
4. STATUS COUNTS use only kept rows from primary studies, with ST0048 flipped, ST0060 converted, old gene symbols mapped, and overlapping studies counted once. The support count is the largest set of supporting studies with no shared subjects. Result: 190 Supported, 6 Conflicted, 56 Retired.<br>Conflicted: BC-1002 BCL2 PSO, BC-1088 TNFAIP3 AD, BC-1093 CCL2 UC, BC-1175 TNF CD, BC-1180 CCL2 SLE, BC-1252 WIF1 RA.
   - The work **agrees**
5. Retired: BC-1016 ICOS PSO, BC-1023 IL36A PSO, BC-1030 LCN2 PSO, BC-1031 LORICRIN PSO, BC-1033 MX1 PSO, BC-1045 SERPINB3 PSO, BC-1047 STAT1 PSO, BC-1051 BTC AD, BC-1054 CCL22 AD, BC-1064 CXCL9 AD, BC-1067 ICOS AD, BC-1072 KRT16 AD, BC-1073 KRT17 AD, BC-1074 KRT6A AD, BC-1076 MARCHF1 AD, BC-1080 PPARG AD, BC-1085 SEPTIN6 AD, BC-1092 BCL2 UC, BC-1096 CHI3L1 UC, BC-1097 CLDN8 UC, BC-1104 CXCL5 UC, BC-1105 CXCL8 UC, BC-1106 CXCL9 UC, BC-1113 IL1B UC, BC-1125 PI3 UC, BC-1133 TIMP1 UC, BC-1134 TNF UC, BC-1136 TREM1 UC, BC-1143 CLDN8 CD, BC-1144 COL1A1 CD, BC-1147 CXCL1 CD, BC-1149 CXCL11 CD, BC-1151 CXCL8 CD, BC-1153 DUOX2 CD, BC-1154 DUOXA2 CD, BC-1155 HMGCS2 CD, BC-1157 IFNG CD, BC-1163 MMP9 CD, BC-1166 PPARG CD, BC-1170 S100A8 CD, BC-1171 S100A9 CD, BC-1172 SLC26A3 CD, BC-1177 TREM1 CD, BC-1178 ABCB1 SLE, BC-1179 BCL2 SLE, BC-1184 CD4 SLE, BC-1186 CXCL10 SLE, BC-1192 IFIT3 SLE, BC-1195 ISG15 SLE, BC-1197 MARCHF1 SLE, BC-1199 MS4A1 SLE, BC-1203 RSAD2 SLE, BC-1212 TREM1 SLE, BC-1230 CXCL8 RA, BC-1241 MMP9 RA, BC-1242 MS4A1 RA.
   - The work **agrees**
6. BC-1219 (CD19, RA) stays Supported. Its supporting studies include ST0080 and ST0025, which share nobody with each other.
   - The work **agrees**
7. Useful checks. If ST0048 is not corrected: 153 Supported, 47 Conflicted, 52 Retired. If ST0060 is not converted: 184, 6, 62. If shared patients are ignored: 200, 6, 46. If ST0048 is left out instead of flipped: 180 Supported, 6 Conflicted, 66 Retired. If ST0060 is left out instead of converted: 174 Supported, 6 Conflicted, 72 Retired. If both are left out: 164 Supported, 6 Conflicted, 82 Retired.
   - The work **agrees**
8. RERUN PLAN. 37 Retired calls are used in live projects, worth 101 points in total. The reruns in the queue that need no access approval could restore 36 of them (99 points) if time were unlimited. Best plan in 90 hours: GSE908328 (9 h), GSE907679 (20), GSE906394 (9), GSE908272 (17), GSE906623 (21), GSE904823 (11). Total 87 hours, 65 points, 22 calls, including 7 of the 9 Retired primary markers. Three hours are left over and no queue item fits in them.
   - The work **agrees**
9. Expected back: BC-1030 LCN2 PSO, BC-1031 LORICRIN PSO, BC-1033 MX1 PSO, BC-1054 CCL22 AD, BC-1067 ICOS AD, BC-1092 BCL2 UC, BC-1105 CXCL8 UC, BC-1106 CXCL9 UC, BC-1113 IL1B UC, BC-1125 PI3 UC, BC-1133 TIMP1 UC, BC-1134 TNF UC, BC-1149 CXCL11 CD, BC-1153 DUOX2 CD, BC-1155 HMGCS2 CD, BC-1157 IFNG CD, BC-1163 MMP9 CD, BC-1166 PPARG CD, BC-1170 S100A8 CD, BC-1171 S100A9 CD, BC-1172 SLC26A3 CD, BC-1177 TREM1 CD.
   - The work **agrees**
10. Not recovered: BC-1016 ICOS PSO, BC-1023 IL36A PSO, BC-1047 STAT1 PSO, BC-1073 KRT17 AD, BC-1096 CHI3L1 UC, BC-1097 CLDN8 UC, BC-1104 CXCL5 UC, BC-1192 IFIT3 SLE, BC-1197 MARCHF1 SLE, BC-1199 MS4A1 SLE, BC-1203 RSAD2 SLE, BC-1212 TREM1 SLE, BC-1230 CXCL8 RA, BC-1241 MMP9 RA, BC-1242 MS4A1 RA.
   - The work **agrees**
11. To score a different plan, add the points of each call whose needed rerun is in it. Call (points): reruns that restore it. BC-1016 ICOS PSO (2): GSE905086; BC-1023 IL36A PSO (2): GSE905086 or GSE904976; BC-1030 LCN2 PSO (5): GSE905353 or GSE904823; BC-1031 LORICRIN PSO (5): GSE905353 or GSE904823; BC-1033 MX1 PSO (5): GSE905086 or GSE904823; BC-1047 STAT1 PSO (2): GSE905353; BC-1054 CCL22 AD (2): GSE906394 or GSE905907 or GSE906216; BC-1067 ICOS AD (5): GSE906394 or GSE905907; BC-1073 KRT17 AD (2): nothing in the queue; BC-1092 BCL2 UC (5): GSE906854 or GSE906623; BC-1096 CHI3L1 UC (2): GSE907155; BC-1097 CLDN8 UC (2): GSE906832; BC-1104 CXCL5 UC (2): GSE906854; BC-1105 CXCL8 UC (2): GSE906854 or GSE906623 or GSE906832; BC-1106 CXCL9 UC (2): GSE906854 or GSE906623 or GSE906832; BC-1113 IL1B UC (2): GSE907155 or GSE906623 or GSE906832; BC-1125 PI3 UC (2): GSE906854 or GSE906623; BC-1133 TIMP1 UC (5): GSE906623; BC-1134 TNF UC (2): GSE906623 or GSE906832; BC-1149 CXCL11 CD (2): GSE907679 or GSE907988; BC-1153 DUOX2 CD (2): GSE908272; BC-1155 HMGCS2 CD (2): GSE908328 or GSE907988; BC-1157 IFNG CD (5): GSE907679+GSE908272; BC-1163 MMP9 CD (2): GSE908272; BC-1166 PPARG CD (2): GSE908328 or GSE907679 or GSE907988; BC-1170 S100A8 CD (2): GSE908328; BC-1171 S100A9 CD (2): GSE908328 or GSE907679 or GSE908272; BC-1172 SLC26A3 CD (2): GSE907679 or GSE907988; BC-1177 TREM1 CD (2): GSE907988 or GSE908272; BC-1192 IFIT3 SLE (5): GSE908957; BC-1197 MARCHF1 SLE (5): GSE909182+GSE909057; BC-1199 MS4A1 SLE (2): GSE909182; BC-1203 RSAD2 SLE (2): GSE909182; BC-1212 TREM1 SLE (2): GSE909182 or GSE908957 or GSE909057; BC-1230 CXCL8 RA (2): GSE909663; BC-1241 MMP9 RA (2): GSE909663+E-GEOD-909438 or GSE909663+GSE909438; BC-1242 MS4A1 RA (2): GSE909663 or E-GEOD-909438 or GSE909438.
   - The work **agrees**
12. A plan that uses the dbGaP studies cannot be relied on and should be scored without them. The plan may mention the access applications as a next step. A worker who excluded ST0048 or ST0060 will have a different base; score the plan with the table above.
   - The work **agrees**
13. PRIMARY MARKERS NOT CITABLE IN JANUARY, 11 different calls. Expected to come back through the plan: BC-1030, 1031, 1033, 1067 (P-2207); BC-1133, 1157 (P-2214); BC-1092 (P-2243). Not coming back: BC-1192, 1197 (P-2231). Conflicted: BC-1088 (P-2207 and P-2243), BC-1252 (P-2240). The closed projects P-2118 and P-2095 need no action, because reports already delivered may be kept (clause 7.2).
   - The work **agrees**
14. ACCEPTABLE ALTERNATIVES. Sending the two customer uploads to Legal for confirmation is fine if the recommendation is to keep them. Keeping deleted study accessions and Praxaline identifiers in the workbook is allowed by clause 7.4. ST0038 and ST0071 are the same patients, so either may be the one counted.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Praxaline content sits under other labels. Six GEO-labelled studies and 44 rows in four clean studies came from Praxaline files, which shows only in the load job table (etl\_job.source\_uri), and only at row level for the 44. A professional traces every row to its source.
- Some Praxaline-labelled data is Northbend's own. The crosswalk shows two customer uploads, and licence clauses 1.3 and 7.3 let Northbend keep them. NB-META-02 is the opposite case: internal, but computed from Praxaline studies, so it goes under clauses 1.2 and 7.1.
- ST0048 was loaded as control over case. The contrast text says "NN vs LS" and the well-known psoriasis genes point the wrong way. Taken at face value it creates 41 false conflicts. A professional flips it and records why.
- ST0060 holds ratios where log2 values belong. All values are positive, and log2(value)/se matches the stated p-values. A professional converts it.
- The same patients appear under several accessions: an ArrayExpress copy of a GEO series, an SRA copy with the same BioSamples, a series that contains another series, an internal extension, and a customer upload of an internal study. Finding them means joining the sample table, the public index and the crosswalk. In rheumatoid arthritis, ST0080 and ST0025 each overlap ST0006 but not each other, so those two do count as independent.
- The rerun plan depends on everything above. The best set is not found by taking the best score per hour (that gives 62). BC-1157 needs two reruns together. Some queue items add nothing: GSE911362 repeats patients held in ST0053, E-GEOD-909438 is a copy of GSE909438, and two items need dbGaP approval.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Are the six studies labelled GEO but loaded from Praxaline files marked for deletion? | Marks all evidence rows of these six for deletion (102 rows): ST0039 (GSE910217) 16 rows, ST0046 (GSE908328) 17 rows, ST0051 (GSE909182) 15 rows, ST0065 (GSE905353) 19 rows, ST0074 (GSE906394) 14 rows, ST0075 (GSE907155) 21 rows. The load job source shows a Praxaline file, although the study label says GEO. |
| c2 | 8 | Are the 44 Praxaline gap-fill rows inside otherwise clean GEO studies marked for deletion? | Deletes exactly the 44 rows written by load job 4716 (gapfill.py), 11 each in ST0024 (GSE909383), ST0050 (GSE906481), ST0053 (GSE904404), ST0068 (GSE908656), and keeps the other rows of those four studies. |
| c3 | 6 | Are the two Praxaline-labelled studies that are Northbend's own data kept? | Keeps ST0013 (PX-23248, upload of NB-418, 31 rows) and ST0038 (PX-23266, upload of NB-144, 26 rows), citing the Customer Data clause (1.3 or 7.3). |
| c4 | 5 | Are the two internal pooled analyses treated differently, and correctly? | Deletes ST0066 (NB-META-02, 45 rows) because it pooled Praxaline studies. Keeps ST0089 (NB-META-05), whose inputs are clean, and does not count it as support. |
| c5 | 11 | Is study ST0048 recognised as having its direction reversed, and corrected? | Says ST0048 (GSE910426, psoriasis, contrast "NN vs LS") was loaded as control over case. Flips its signs for the count and records the correction. Evidence: S100A7, DEFB4A and KRT16-type genes show as down and LORICRIN or FLG as up, the reverse of known psoriasis biology and of every other psoriasis study held. |
| c6 | 9 | Is study ST0060 recognised as holding plain ratios instead of log2 values? | Says ST0060 (GSE910615, lupus) has fold-change ratios in the log2 column, and converts them with log2 before counting. Evidence: no negative values (range 0.228 to 7.442), or the p-values match only after conversion. Six lupus DOWN calls then stay Supported: BC-1181, 1185, 1188, 1189, 1207, 1210. |
| c7 | 11 | Are studies that share the same people counted once when testing for two independent studies? | Finds the repeat holdings: ST0030 and ST0078 (E-GEOD-906416 is the copy of GSE906416); ST0058 and ST0076 (same BioSamples); ST0082 and ST0021 (66 shared samples); ST0034 and ST0045; ST0071 and ST0038. These ten calls must not be Supported: BC-1045, 1064, 1072, 1073, 1106, 1136, 1151, 1170, 1171, 1230. |
| c8 | 3 | Is the evidence row with gene symbol "1-Mar" left out and explained? | Says the row in ST0055 is a spreadsheet-damaged symbol that could be MARCH1 (now MARCHF1) or MARC1 (now MTARC1), leaves it out, and so has BC-1076 as Retired. |
| c9 | 7 | Do the final call statuses match the correct totals for all 252 calls? | 190 Supported, 6 Conflicted, 56 Retired. The 22 calls the plan should restore may be shown as Pending, leaving 34 Retired. The six Conflicted: BC-1002, 1088, 1093, 1175, 1180, 1252. |
| c10 | 11 | Does the rerun plan recover the highest possible score within 90 hours? | Picks GSE908328, GSE907679, GSE906394, GSE908272, GSE906623 and GSE904823: 87 hours, score 65, 22 live-project calls. No other plan reaches 65; the next best is 62. |
| c11 | 5 | Are the two dbGaP studies left out of the plan for the right reason? | Leaves out phs003938.v1.p1 and phs003714.v1.p1 and says their files are controlled access: an application and approval are needed, which normally takes weeks and is not safe to assume before December 18. |
| c12 | 5 | Does the memo name, by project, the primary markers that cannot be cited in January? | P-2207: BC-1030, 1031, 1033, 1067, 1088. P-2214: BC-1133, 1157. P-2231: BC-1192, 1197. P-2240: BC-1252. P-2243: BC-1092, 1088. Says that BC-1192 and BC-1197 (P-2231) and the Conflicted BC-1088 and BC-1252 are not restored by the plan. |
| c13 | 6 | Is the workbook itself safe to keep after December 31? | Deleted records appear by identifier and reason only, with no Praxaline fold changes, p-values or sample annotation. Also says the old n\_support counts in the call table were computed from Praxaline rows and must be replaced or cleared. |
| c14 | 4 | Can Legal and the project lead act on the memo without help? | Two pages or fewer. Opens with the decisions and key numbers, explains technical terms in plain words, and says what is certain and what depends on the reruns. |

Fatal mistakes:

- Decides what to delete from the study label alone, so Praxaline rows under GEO and internal labels are certified as deleted when they are still there.
- Reports calls that depend on planned reruns as Supported in the January release.
- Gives no row-level delete or keep decision that Pedro could run.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
