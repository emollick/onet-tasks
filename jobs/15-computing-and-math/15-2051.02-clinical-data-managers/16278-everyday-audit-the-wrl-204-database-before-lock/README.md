# Audit the WRL-204 database before lock

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Clinical Data Managers](../README.md) › everyday assignment for O\*NET task 16278

> **O\*NET task:** Perform quality control audits to ensure accuracy, completeness, or proper usage of clinical systems and data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Compare eight subjects' scanned paper case report forms with the study database, log every error, calculate error rates and report whether the database is ready to lock. |
|:---|:---|
| Employer (invented) | White Rock Lymphatic Devices, Inc., Dallas, TX |
| To hand over | Findings log (Excel workbook) and QC audit report (Word document) |
| Time a person needs from scratch | **10 hours** (three estimates: 9.5, 10, 10) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket CLN-0418: WRL-204 pre-lock database QC audit**
>
> | | |
> |---|---|
> | Opened by | Monique Kelley, Director of Clinical Operations (mkelley@whiterocklymphatic.com) |
> | Opened | Wednesday, August 12, 2026 |
> | Assigned to | Clinical Data Manager |
> | Due | Tuesday, August 18, 2026 |
> | Copied | Nancy Ray, Wayne Long, Willie Kaplan |
>
> Good morning!
>
> The last WRL-204 page is in the database, which is a happy milestone for a team our size. Thank you for everything you did to get us here. Now we need the QC audit before we lock. You're the right person for it, since Maria Sanders and Vernon Sullivan did all the data entry.
>
> Nancy has drawn the sample of eight subjects and scanned their CRFs. Please audit those subjects against the August 10 export, following the QC plan. The DCF log and our data entry guidelines are attached too.
>
> Please send back the two records the plan calls for:
>
> 1. the findings log, with the error rates by form (Excel)
> 2. the QC audit report, ready for you, me and Wayne to sign (Word, two to three pages)
>
> We have lock penciled in for Friday, August 21, and Willie is waiting to start the primary endpoint analysis. If the audit says we aren't ready, that's fine. Just tell us plainly in the report, and tell us how much checking is left, so we can plan around it. Please don't change anything in the database yet. Maria and Vernon will make the corrections from your log.
>
> Thank you so much. I really appreciate the care you put into these.
>
> Monique
>
> **Attachments**
>
> - WRL-204_Database_QC_Plan_v1.0.pdf
> - WRL-204_CRF_QC_sample_scans.pdf (71 pages, bookmarked by subject)
> - WRL-204_database_export_10AUG2026.xlsx
> - WRL-204_DCF_log_10AUG2026.xlsx
> - DM-WI-07_Data_Entry_Guidelines_v1.1.docx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DM-WI-07\_Data\_Entry\_Guidelines\_v1.1.docx](inputs/DM-WI-07_Data_Entry_Guidelines_v1.1.docx) · Word document, 38 KB
- [WRL-204\_CRF\_QC\_sample\_scans.pdf](inputs/WRL-204_CRF_QC_sample_scans.pdf) · PDF, 1.0 MB
- [WRL-204\_DCF\_log\_10AUG2026.xlsx](inputs/WRL-204_DCF_log_10AUG2026.xlsx) · Excel workbook, 8 KB
- [WRL-204\_Database\_QC\_Plan\_v1.0.pdf](inputs/WRL-204_Database_QC_Plan_v1.0.pdf) · PDF, 65 KB
- [WRL-204\_database\_export\_10AUG2026.xlsx](inputs/WRL-204_database_export_10AUG2026.xlsx) · Excel workbook, 60 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WRL-204\_QC\_Audit\_Report.docx](output/WRL-204_QC_Audit_Report.docx) · Word document, 43 KB
- [WRL-204\_QC\_Findings\_Log.xlsx](output/WRL-204_QC_Findings_Log.xlsx) · Excel workbook, 64 KB

WRL-204\_QC\_Audit\_Report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="WRL-204_QC_Audit_Report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="WRL-204_QC_Audit_Report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Monique,
>
> The findings log and the QC audit report are done. **The database is not ready for lock, and I recommend dropping the August 21 date.**
>
> | Field class | Fields audited | Errors | Error rate | Plan allows | Result |
> |---|---|---|---|---|---|
> | Critical | 302 | 5 | 1.66% | No errors | Not met |
> | Non-critical | 836 | 6 | 0.72% | 1.00% or less | Met |
>
> **The five critical errors**
> - **Arm circumferences (01-009 baseline, 02-011 Week 12):** Two values were entered with digits transposed. Both make the device look less effective than the CRFs show. For 01-009, the change in excess arm volume reads -1.4 points instead of -8.3. Please ask Willie not to use this export for the endpoint analysis.
> - **Adverse events (03-008, 02-003):** A moderate, possibly device-related cellulitis for 03-008 was never entered. For 02-003, the DCF log says the device relationship was updated on May 21, but the database never changed. Wayne should confirm the cellulitis was assessed in the safety records.
> - **Consent date (03-002):** It was entered as January 27; the CRF says January 21.
>
> **Checking left before lock**
> 1. Maria and Vernon correct the 11 errors, and a second person checks each one.
> 2. Those three field groups are checked against the CRFs for the other 38 subjects: 187 pages, 1,328 fields.
> 3. Nancy draws a new sample of eight from those 38, and every page is audited. That is about 71 pages.
>
> **Questions for you and Wayne**
> 1. Who will do the 187-page check? I recommend someone other than Maria or Vernon. A new lock date can be set once this is staffed.
> 2. Will Wayne accept the signed report and its findings log as the authority for the corrections? Our entry guidelines allow changes only from a closed DCF, but these are our own entry errors and need no site query.
>
> Three DCFs are still open (029, 030 and 033), none on a critical field. They are listed in the report.
>
> I added a third sheet to the findings log showing all 1,138 comparisons. The auditor's name, signatures and dates are blank for signing. Nothing in the database was changed.
>
> Files are in output/:
> - WRL-204_QC_Findings_Log.xlsx
> - WRL-204_QC_Audit_Report.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Both records the plan calls for are complete. The figures match the database, the scanned pages I checked support the errors listed, and the report says plainly that the database is not ready and how much checking remains.
- **Nothing** (counts). The errors, counts and rates match the scanned forms and database wherever checked. The report plainly says not to lock, states how much checking remains, and is ready to sign.
- **Nothing**. The errors, counts and rates I checked match the scanned forms and database. The report plainly says the database isn't ready, how much checking remains and what to correct. It only needs the planned signatures.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The audit finds all 11 data entry errors, calculates the error rates correctly, and says plainly that the database is not ready to lock. It also sets out exactly how much checking remains. Checks against the source files found nothing wrong.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds all 11 discrepancies, counts them by the plan's rules, and states plainly that the database cannot lock and what checking remains. | It finds the missed adverse event and unapplied correction form, applies the plan's counting rules exactly, and sizes the remaining checking at 187 pages. | It catches all eleven errors, including the unapplied clarification and missing adverse event, and turns them into a plain no-lock decision with remaining checking counted. |
| What holds it back | It gives remaining work in pages and fields but no estimate of hours or a possible new lock date. | It gives no estimate of hours or a possible new lock date, so Monique must still work out the schedule herself. | It gives page and field counts for the remaining checking but no estimate of hours or a possible new lock date. |
| Why this grade | The errors and rates hold up, the no-lock decision is plain, and remaining checks are counted exactly. It also shows the effect on the main study result and includes a full comparison record, which most professionals would omit. | It plainly says the database cannot be locked, backs that with correct error counts and a full comparison record, shows the effect on the main result, and states exactly how much checking remains. | The counts and error rates follow the plan and no significant mistake was found. It says plainly the database cannot be locked, sizes the remaining work, and shows how errors distort the main study result. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The errors checked match the scanned forms, the rates follow the plan's counting rules, and the report plainly says not to lock and how much checking remains. Both records are ready to sign and act on.
- **Nothing** (counts). The errors I checked match the scanned forms, the counts follow the audit plan, and the report says plainly that the database is not ready, with the remaining checking measured. It can be signed and acted on.
- **Nothing**. The errors I checked against the scanned forms are real, the rates follow the audit plan, and the report plainly says the database is not ready, with the remaining checking counted. It can be signed and acted on.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The audit finds all 11 data errors, calculates the error rates correctly, and says plainly that the database cannot be locked on August 21. It also sets out exactly how much checking remains. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It finds the hidden errors, applies the plan's counting rules exactly, and tells the director plainly how many pages remain to check before lock. | It finds the hidden errors, including a missing adverse event and an unapplied correction, and sizes the remaining checks at 187 pages and 1,328 fields. | It catches every error, including the missing adverse event and unapplied clarification, and works out exactly how much checking remains before lock. |
| What holds it back | It gives the remaining checking in pages and fields but offers no working time or tentative new lock date to plan around. | It says to drop August 21 but gives no estimate of hours or a possible new lock date to plan around. | The report is dense, and it gives remaining work in pages and fields without estimating staff time or a possible new lock date. |
| Why this grade | No error that matters was found in the audit. It clearly says the database cannot be locked, shows how errors distort the main result, sizes the remaining checks, and includes a full comparison record most auditors would omit. | The errors I checked against the scans are real, the counts follow the plan's rules, and the report plainly says not to lock. It also shows how the errors distort the main result and exactly what checking remains. | Error counts and rates follow the plan, the "not ready" verdict is plain, and the remaining checks are counted. It also shows how two errors distort the main study result, which many professionals would leave out. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read all 71 CRF scan pages and compared them with the 10-AUG export myself, applying closed DCFs and DM-WI-07: found the same 11 errors (5 critical, 6 non-critical) and no others.
- Recomputed fields audited from the dictionary and CRF records: 87 records, 1,138 fields, 302 critical and 836 non-critical. Every form-level count and rate matches.
- Traced the Error rates sheet formulas: counts, rates, MET/NOT MET flags and critical group table are all correct.
- Matched all 1,138 rows of the Comparison record to the export by script: no missing or duplicate rows, no wrong database values, agree flags correct, scan page numbers consistent.
- Recalculated arm volumes: 01-009 baseline 8.9% to 15.8%, change -1.4 to -8.3; 02-011 Week 12 12.9% to 8.3%, change -5.2 to -9.9. All match, as do expected VOLA 2638 and 2356.
- Checked all 31 closed DCFs against the export: only DCF-024 (02-003 AEREL) is not applied, as stated. The three open DCFs are listed correctly.
- Recomputed the remaining work for the other 38 subjects: 38 + 111 + 38 = 187 pages and 38 + 1,110 + 180 = 1,328 fields. Matches.
- Checked the pattern figures: MSANDERS 723 fields with 6 errors, VSULLIVAN 406 fields with 4 errors, four transpositions, five device-related events. All correct.
- Confirmed every ENTBY and MODBY in the export is MSANDERS, VSULLIVAN or blank, as the report says.
- Confirmed 02-008 is lost to follow-up with a blank reason and no DCF, as the report notes.
- Checked the report against QC Plan section 8: all required sections and three signature lines are present, in three pages. Viewed all three report pages and the first two log pages: readable, nothing overlapping.

Inspector 2:

- Read all 71 scanned CRF pages and compared them with the export for the 8 subjects, applying closed DCFs and DM-WI-07: found the same 11 errors (5 critical, 6 non-critical), with none missed and none false
- Rebuilt the denominators from the dictionary and CRF record counts: 302 critical, 836 non-critical, 1,138 total. Rates of 1.66%, 0.72% and 0.97% and all by-form rates match
- Checked the pass/fail results and follow-up against QC Plan sections 5 to 7: correct, including the missing AE counted once against AETERM
- Recalculated arm volumes: 01-009 baseline 8.9% becomes 15.8% (change -1.4 becomes -8.3); 02-011 Week 12 12.9% becomes 8.3% (change -5.2 becomes -9.9). Expected VOLA 2638 and 2356 are correct
- Compared all 31 closed DCFs with the export: only DCF-024 was not applied, and 25 belong to the other 38 subjects, as stated. Open DCFs 029, 030 and 033 are correctly listed
- Recounted the remaining work for the 38 subjects: 38 + 111 + 38 = 187 pages, and 38 + 1,110 + 180 = 1,328 fields. Correct
- Checked error attribution: MSANDERS 723 fields with 6 errors, VSULLIVAN 406 fields with 4 errors. Correct
- Checked all 1,138 comparison rows against the export: database values match, and the only disagreements are the 11 logged findings
- Traced the formulas on the Error rates sheet: ranges and results are correct
- Checked the 02-008 observation (lost to follow-up, no reason, no DCF): true
- Checked required contents and layout: the report is 3 pages with all plan sections and signature lines, and the log has all required columns. The report pages and the first two log sheets are readable

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Fields audited: 1,138 in 87 CRF records for 8 subjects: 302 critical and 836 non-critical. This is the ON\_CRF = Y fields on each form times the CRF records: F01 8, F02 8, F03 8, F04 8, F05 15 (01-017 withdrew before Week 12), F06 24, F07 8 (including the one missing from the database), F08 8.
   - The work **agrees**
2. Critical: 5 errors in 302 fields = 1.66%. The criterion is no errors, so it is NOT met. (1) 03-002 consent date: CRF 21-JAN-2026, database 27-JAN-2026. (2) 01-009 baseline affected arm 20 cm: CRF 28.4, database 24.8. (3) 02-011 Week 12 affected arm 10 cm: CRF 22.5, database 25.2. (4) 02-003 AE line 1 relationship: closed DCF-024 changed it to 2 Possibly related, the log says the database was updated 21-MAY-2026, but the database still has 1 Not related. (5) 03-008 AE line 2, cellulitis of left forearm, 04-MAY to 14-MAY-2026, moderate, possibly related: whole record missing from the database, counted once against AETERM.
   - The work **agrees**
3. Non-critical: 6 errors in 836 fields = 0.72%. The criterion is 1.00% or less, so it is met. (1) 01-004 letrozole dose: CRF 2.5, database 25. (2) 02-014 metformin frequency: CRF BID, database QD. (3) 01-017 controller serial: CRF TW2-04187, database TW2-04178. (4) 03-002 Week 4 heart rate: CRF 76, database 67. (5) 01-009 nodes removed: CRF 14, database 4. (6) 02-011 Week 4 sessions completed: CRF 51, database blank. Both classes together: 11 of 1,138 = 0.97%.
   - The work **agrees**
4. Differences that are not errors: 02-003 height 136.0 to 163.0 (DCF-004); 03-008 Week 4 unaffected 30 cm 34.0 to 30.4 (DCF-022); 01-009 AE stop date, ongoing and outcome (DCF-025); 01-017 weight 171 lb entered as 77.6 kg; partial dates entered as UN / UNK; spelled-out abbreviations, frequency codes and the corrected spelling of lisinopril; four initialed cross-outs entered at the corrected value; 03-008 Week 12 L-Dex blank on both.
   - The work **agrees**
5. Error rates by form, critical / non-critical: F01 1/16 = 6.25%, 0/136; F02 0/8, 1/112 = 0.89%; F03 1/80 = 1.25%, 0/64; F04 no critical fields, 1/56 = 1.79%; F05 1/150 = 0.67%, 2/180 = 1.11%; F06 no critical fields, 2/216 = 0.93%; F07 2/40 = 5.00%, 0/32; F08 0/8, 0/40.
   - The work **agrees**
6. Conclusion: the database is not ready for lock. Under section 7 of the plan, three critical field groups (consent date, arm circumferences, adverse events) must be checked 100% for the 38 subjects not in the sample: 38 consent dates, 1,110 circumference values (38 baseline, 38 Week 4 and 35 Week 12 visits x 10) and the Form 07 logs of all 38 subjects (36 AE records in the database). A new sample of 8 from those 38 is then audited. The August 21 lock is at risk.
   - The work **agrees**
7. Effect on the primary endpoint: with the CRF value, 01-009 baseline excess arm volume is 15.8%, not the 8.9% in the database, which is below the 10% inclusion criterion. With the CRF value, 02-011 Week 12 excess volume is 8.3%, not 12.9%. Both use the volume formula in the dictionary.
   - The work **agrees**
8. Open DCFs: DCF-029 (03-008, Week 12 L-Dex, in the sample), DCF-030 (02-013, investigator signature date) and DCF-033 (03-011, medication indication). Pattern: four of the eleven errors are swapped digits (two circumferences, heart rate, serial number), which fits single entry checked only by the same person.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
