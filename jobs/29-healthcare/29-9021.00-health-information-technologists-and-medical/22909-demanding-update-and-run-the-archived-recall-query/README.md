# Update and run the archived recall query

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Health Information Technologists and Medical Registrars](../README.md) › demanding assignment for O\*NET task 22909

> **O\*NET task:** Write or maintain archived procedures, procedural codes, or queries for applications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rewrite an archived SQL query for a hip and knee implant recall, run it, and deliver the patient list, unit counts, archive record and cover note. |
|:---|:---|
| Employer (invented) | Peninsula Registry Services, Erie, PA |
| To hand over | SQL script, Excel workbook, Word archive record and one-page Word cover note |
| Time a person needs from scratch | **32 hours** (three estimates: 30, 32, 34) |
| Left for a person after the AI | **70 minutes**, so 96.4% of a person's time is saved (three judges: nothing, 70 minutes, 85 minutes) |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Marilyn Perkins, Director of Quality and Patient Safety, Harborcreek Orthopaedic Hospital  
> **To:** Query desk, Peninsula Registry Services, Erie, PA <querydesk@peninsularegistry.com>  
> **Date:** Tuesday, May 12, 2026, 7:52 AM  
> **Subject:** Corvane recall RA-2026-07: ARQ-0217 updated and run, by Friday
>
> Corvane has recalled some of its knee inserts and hip liners. The notice and its update are attached. We have to reach our patients, and Corvane wants unit counts from us by May 22.
>
> You built ARQ-0217 for us when they recalled the femoral heads in 2017. Please update it for this recall and run it on the May 8 extract. I'll have it rerun every Friday for the rest of the year as new extracts come in, so it needs to run as it stands on the next file.
>
> Send me:
>
> 1. The updated query, version 2.0, as a .sql file. SQLite, same as before.
> 2. An Excel workbook with three things in it:
>    - the patient contact list, one line per patient, with priority and what our nurses need to phone and write to them
>    - the unit list behind it, one line per affected unit in the extract, showing what became of it and what you based that on
>    - the counts for Corvane's reply form
> 3. The archive record for version 2.0, as a Word document, set out like the last one and written to your library standard.
> 4. A cover note to me, one page at most, as a Word document. Tell me what you found and what I need to decide or chase.
>
> Leave off anyone who has died and anyone who has been revised since. They've already had the part out and I don't want them frightened.
>
> Marvin Cooper, who runs materials for our OR, counted the shelves on May 5. His sheet is attached, with Corvane's shipping history for our account. You have the data dictionary already but I've put it in with the rest.
>
> I'll forward your workbook to Tammy Rose at Corvane when it arrives, so please have it ready to go. Nurses start calling Monday morning.
>
> I'm in survey prep all week and can't take questions. If something is unclear, make the call and tell me what you did.
>
> Marilyn

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ARQ-0217\_v1.3.sql](inputs/ARQ-0217_v1.3.sql) · SQL code, 2 KB
- [ARQ-0217\_v1.3\_archive\_record.docx](inputs/ARQ-0217_v1.3_archive_record.docx) · Word document, 37 KB
- [Corvane\_shipments\_acct40718.xlsx](inputs/Corvane_shipments_acct40718.xlsx) · Excel workbook, 13 KB
- [HOH\_JRX\_data\_dictionary.xlsx](inputs/HOH_JRX_data_dictionary.xlsx) · Excel workbook, 8 KB
- [HOH\_JRX\_extract\_20260508.db](inputs/HOH_JRX_extract_20260508.db) · SQLite database, 2.1 MB
- [HOH\_shelf\_count\_2026-05-05.xlsx](inputs/HOH_shelf_count_2026-05-05.xlsx) · Excel workbook, 6 KB
- [QL-STD-04\_query\_library\_standard.docx](inputs/QL-STD-04_query_library_standard.docx) · Word document, 37 KB
- [RA-2026-07\_recall\_notice.pdf](inputs/RA-2026-07_recall_notice.pdf) · PDF, 16 KB
- [RA-2026-07\_update\_1.pdf](inputs/RA-2026-07_update_1.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ARQ-0217\_v2.0.sql](output/ARQ-0217_v2.0.sql) · SQL code, 58 KB
- [ARQ-0217\_v2.0\_archive\_record.docx](output/ARQ-0217_v2.0_archive_record.docx) · Word document, 42 KB
- [Cover\_note\_RA-2026-07.docx](output/Cover_note_RA-2026-07.docx) · Word document, 38 KB
- [HOH\_RA-2026-07\_patients\_and\_units\_INTERNAL.xlsx](output/HOH_RA-2026-07_patients_and_units_INTERNAL.xlsx) · Excel workbook, 67 KB
- [RA-2026-07\_reply\_form\_acct40718\_FOR\_CORVANE.xlsx](output/RA-2026-07_reply_form_acct40718_FOR_CORVANE.xlsx) · Excel workbook, 7 KB

ARQ-0217\_v2.0\_archive\_record.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="ARQ-0217_v2.0_archive_record.docx, page 1" width="300"></a>

Cover\_note\_RA-2026-07.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Cover_note_RA-2026-07.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Marilyn,
>
> I've updated ARQ-0217 to version 2.0 and run it on the May 8 extract. The query, patient workbook, archive record and cover note are ready.
>
> **Please don't forward the patient workbook to Corvane.** It names patients, and the recall notice says to send counts only. I made a separate counts-only file for Tammy Rose. Add your name, title and date, and return it by May 22.
>
> **Who to call:** 184 living patients still have a recalled part in. 61 are Priority 1 and 123 are Priority 2. Nurses can start on 178 of them Monday. The other six are shaded CHECK FIRST and should wait.
>
> **Counts for Corvane (units):**
>
> | Line | Units |
> |---|---|
> | A Received | 269 |
> | B Returned | 9 |
> | C On hand | 6 |
> | D Opened, not implanted | 5 |
> | E Since removed | 28 |
> | F Patient deceased | 21 |
> | G In place | 194 |
> | H Not located | 6 |
>
> **A call I made:** you asked me to leave off anyone revised since. I left off only patients whose recalled part is out. Another 23 have had later hip or knee surgery but still have a recalled part in, so they stay on the list. The notes column tells the nurse why.
>
> **What you need to decide or chase** (details are in the cover note):
> 1. **Today:** six recalled units were still in the implant room on May 5. Marvin needs to pull them.
> 2. **Before Monday:** settle the six held patients. Three need an operative note read, one seems to have two record numbers, and two were last discharged to hospice.
> 3. **By May 22:** seven implants have no usable lot number, and four of those are probably recalled. Someone must read the sticker sheets. These patients are not on the list yet.
> 4. **By May 22:** eleven surgeries from July and August 2016 have no implants logged. Someone needs to find the paper sheets.
> 5. **Two patients missed in the 2017 femoral head recall:** the old query left them off because their other hip had been revised. The recalled head is still in. Both are on the new list for their liners, so decide what they will be told before anyone calls them.
> 6. **One death to confirm:** it is recorded only on a retired record number. I left that patient off.
>
> **Limits:** nothing has been checked against paper. Please have ten patients compared with their sticker sheets before Monday, as was done in 2019. Revisions done elsewhere and unreported deaths may not show, so nurses should ask early in the call about later surgery.
>
> The query should run unchanged each Friday. It doesn't track who has been called, so keep that log separately.
>
> I dated everything May 12. The author's name on the archive record is left for our library to enter.
>
> Files are in output/:
> - ARQ-0217_v2.0.sql
> - ARQ-0217_v2.0_archive_record.docx
> - Cover_note_RA-2026-07.docx
> - HOH_RA-2026-07_patients_and_units_INTERNAL.xlsx
> - RA-2026-07_reply_form_acct40718_FOR_CORVANE.xlsx
>
> Query desk, Peninsula Registry Services

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I reran the query and its counts match the files. The two patients wrongly marked CALL carry a note telling nurses to ask Quality first. Missing surgery notes are nearly all routine other-side replacements, and the new-lot false alarms are disclosed.
- **70 minutes** (counts). The patient list, priorities and counts for Corvane hold up and can be used. But two patients with a second recalled part are marked ready to call, and the weekly rerun loses that warning and raises false alarms.
  - Put the two patients missed in the 2017 hip recall on hold, and correct the cover note, message and workbook to say 176 to call and 8 held. (15 minutes)
  - Build the warning about those two patients' older recalled hip part into the weekly query and retest it, so Friday's rerun does not list them as ordinary calls. (25 minutes)
  - Change the query so a clearly scanned lot number that is not on the recall list is no longer reported as unconfirmed or probably recalled, then retest and update the archive record. (30 minutes)
- **85 minutes**. The patient list, unit list and Corvane counts are sound and well explained. But two sensitive patients are marked ready to call, and the Friday rerun would lose their warning and raise false alarms on new stock.
  - Mark the two patients missed in the 2017 hip recall as on hold, not ready to call, and correct the totals to 176 and 8 wherever they appear. (15 minutes)
  - Add a rule to the weekly query that holds and flags those two patients, so the hand-typed warning survives each Friday's rerun; test it and update the archive record. (45 minutes)
  - Stop the weekly query flagging newly shipped, clearly scanned safe parts as possibly recalled; retest and correct the instructions on when the shipment table needs updating. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Two patients missed in the 2017 hip recall are marked CALL and counted among the 178 ready for Monday, though the cover note says to decide what they are told first. They should be on hold: 176 to call, 8 held. *(reasoning or advice)*
2. The warning about those two patients' older recalled hip part was typed into the workbook by hand. The query does not produce it, so next Friday's rerun lists both as ordinary calls with no warning. *(does not work)*
3. The cover note says 23 listed patients had later hip or knee surgery and the notes tell nurses what was done. The records show about 57; 34 have no note of it, including one later leg amputation. *(fact or figure)*
4. The weekly query flags any newly shipped lot as 'Lot not confirmed', often 'Probably recalled', even when the barcode clearly shows a lot that is not recalled. Staff will get false alarms unless someone updates the shipment table, despite 'nothing needs editing'. *(does not work)*

Slips that would do no harm:

1. The 'Check first' tab says patients with no operating room log are not on the contact list. Two of the eleven, Richard Ashby and Rita Koehler, are on it as held patients, as their own rows show. *(wording)*

The verdict: The patient list, priorities and manufacturer counts are all correct, and the query runs cleanly. But two patients who should be on hold are marked ready to call, later surgeries are undercounted, and weekly reruns can raise false recall alarms on new stock.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | better | better |
| What it does best | It finds the right 184 patients through messy lots, barcodes, merged records and sided revisions, and its unit counts reconcile to Corvane's shipments. | It finds recalled parts through barcodes, mistyped lots and merged records, and its unit counts balance to Corvane's 269 shipped. | It finds the right 184 patients from messy records, reconciles all 269 units, and stops patient names being sent to the manufacturer. |
| What holds it back | Two patients needing a decision first are marked CALL, and their warning was typed by hand, so next Friday's rerun loses it. | Two patients missed in 2017 are marked CALL, and their typed-in warning will vanish when the query is rerun next Friday. | Two patients missed in 2017 are marked ready to call, and their warning was hand-typed, so it disappears at next Friday's rerun. |
| Why this grade | The query runs as delivered and the list and counts hold up. It stops patient names going to the manufacturer and uncovers an old recall miss. The faults are in notes and flags, and are quickly fixed. | The list and counts are sound, the query runs as delivered, and patient names are kept from the manufacturer. The status, note and false-alarm faults are real but fixable; most professionals would miss more patients. | The patient list and manufacturer counts hold up, the query runs, and it uncovers an old recall error. The wrong call status is softened by an "Ask Quality before calling" note. Most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Parsed Appendix A, Appendix B and Update 1 from the PDFs and compared them with the script: 20 GTINs, 184 lots and all sterilization dates match, including H093909 corrected to 10/18/2011.
- Rebuilt all 129 account lots from the shipment history and shelf count: exact match. Affected units come to 269 received, 9 returned and 6 on hand.
- Ran the .sql read-only on the May 8 extract: it finishes in about 1.5 seconds and gives 184 contacts, 248 units, the A to H counts and 26 check lines, all as reported.
- Read barcodes, cleaned lots, followed merges and took latest line versions in separate Python code: same affected units once the recalled unit typed without a catalog number (C15-00097) is included and shelf-returned and removed lines are left out.
- Read through later charges, hospital codes, diagnoses and OR log lines for every affected unit: the D, E, F and G calls all hold. All priorities are right, including the exact five-year cases.
- Compared the contact list tab with the query output field by field: it matches except for two hand-added notes and some collapsed repeats of surgeon numbers.
- Ran v1.3 with the new lots: 101 rows, and the archive record's reconciliation to 184 holds reason by reason.
- Replayed v1.3 for 2017 and 2019: 31 rows in 2019, the same two missed femoral head patients, and the same one wrongly listed.
- Reran with the March notice only: 167 patients, with 22 added, 5 taken off and 3 moved to Priority 1, as stated.
- Added made-up later-week cases (liner exchange, one-component revision, bilateral, revision with no side, opened and wasted, discharge status 42): all classified sensibly.
- Checked the reply form file: counts only, no patient details, and lines B to H add up to A.
- Checked the cover note: one page. Its count of patients with no surgeon number (22) is right.
- Checked the contact list statuses against the cover note's instructions: two patients who need a decision first are marked CALL.

Inspector 2:

- Rebuilt the lot list from the notice PDF and Update 1 (176 + 12 - 4 = 184 lots, H093909 date corrected): matches the script's parameters
- Ran the script read-only on the May 8 extract in SQLite 3.45.1: finishes cleanly; results match the workbook's contact list and unit list row for row
- Independent Python rebuild (barcodes, typed-lot cleaning, MRN merges and unmerges, latest line versions): same 248 affected units and same priorities
- Read every later charge, procedure code, removal diagnosis and OR log line for all removed, deceased and in-place units: the E, F and G assignments hold
- Reply form lines A 269, B 9, C 6 and the six lots on line H recomputed from the shipment history and shelf count: all agree
- Ran v1.3 with the new lots: 101 rows; the reason-by-reason bridge to 184 patients agrees
- Effect of Update 1 (167 patients before; +22, -5, 3 moved to Priority 1): agrees
- Replayed the 2017 and 2019 runs: 31 rows in 2019, and the same two patients missed in both
- Looked for near-duplicate live MRNs among contact-list patients: only the Vogel pair, already flagged
- Simulated a later Friday by adding four cleanly scanned units from new, non-recalled lots: all four were reported as 'Lot not confirmed ... Probably recalled'
- Checked page images of the cover note (one page), contact list, unit list, check tab and reply form: legible, nothing cut off

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO READ THIS. Numbers such as 0174798 are patient record numbers (MRNs), current after merges. 'Insert' is the plastic bearing in a knee, 'liner' the plastic bearing in a hip. A joint holds only one at a time.
   - The work **agrees**
2. REPLY FORM. A received 269. B returned 9. C on hand 6. D opened, not implanted 5. E removed 28 (17 knee, 11 hip). F deceased 21 (10 knee, 11 hip). G in place 194 (123 knee, 71 hip). H not located 6. B to H = 269.<br>The affected list is Appendix B (176 lots) minus 4 withdrawn plus 12 added = 184 lots. Units traced in the log = 5 + 28 + 21 + 194 = 248.
   - The work **agrees**
3. PATIENTS. The 194 units are in 184 living patients (10 have two). Priority 1: 61. Priority 2: 123. Units: 61 and 133.<br>Priority 1 patients: 0102764 0103699 0104363 0104469 0104720 0107555 0108106 0114626 0114987 0117658 0118455 0118761 0119355 0120240 0122007 0122824 0123351 0124241 0125265 0125586 0125903 0126997 0127140 0127310 0129498 0132633 0133713 0134535 0134906 0135603 0136639 0137599 0139251 0139554 0140399 0140815 0141043 0145595 0145752 0146408 0148529 0151904 0152344 0156188 0156212 0162720 0164253 0164867 0165255 0166928 0167223 0175109 0175895 0177607 0178448 0179910 0180180 0180445 0181045 0184686 0185342.<br>Common wrong counts: 166 patients = the client's rule was applied literally. 187 = deaths by discharge status were missed. 58 in Priority 1 = the corrected sterilization date was missed. 63 in Priority 1 = exactly five years was counted as more than five.
   - The work **agrees**
4. LIST R, living patients with a later revision charge who still have the recalled part: 0106075 0106668 0164070 0176696 0176959 (thigh-side part of the hip only, CPT 27138, no new liner logged); 0108181 0153736 0167109 0182195 0182917 0137599 0150240 (other side revised; the last two had an affected part removed on one side and still have one on the other); 0134559 0147025 0168715 (kneecap only); 0148529 (revision stopped, modifier 53); 0139219 0158741 (cannot be confirmed). Two more must stay for the same kind of reason but have no valid charge: 0177214 (other knee revised, hospital codes only) and 0103002 (27487 charge was voided).
   - The work **agrees**
5. LIST X, 16 removed units where the CPT revision codes alone do not prove it:<br>0163930 (new insert, ICD-9 00.84); 0172943 (new insert, ICD-9 00.84); 0117802 (new liner logged at a washout); 0175739 (ICD-10-PCS 0SPB09Z and new liner); 0158234 (new liner logged at a thigh-side revision); 0178263 (ICD-9 00.73 and new liner); 0158336 (ICD-9 80.06, side from spacer line); 0145805 (ICD-9 80.06, side from spacer line); 0105211 (0SPD09Z); 0185336 (0SP909Z); 0152503 (0SPD09Z); 0184119 (0SPW0JZ and new insert; the 27486 charge alone means only one part was revised); 0124871 (Z89.521); 0169093 (Z89.621); 0122968 (above-knee amputation, CPT 27590); 0145595 left knee (above-knee amputation, CPT 27590; the right knee stays on the list).
   - The work **agrees**
6. MERGED RECORDS. Implant under a retired number, now listed under the current one: 0124932 to 0114987, 0160034 to 0154668, 0119410 to 0141008, 0121808 to 0174798, 0162092 to 0139251, 0105884 to 0136438, 0107973 to 0142403, 0133175 to 0174267. Three patients were revised under their later number and must come off: 0135997, 0103788, 0103269. 0127310 was merged and then unmerged. The later revision belongs to another person, so 0127310 stays on.
   - The work **agrees**
7. UNCONFIRMED LOTS (line H, sticker check). Mistyped, two digits swapped: 0182626 typed H025186, likely H052186 (HK310-2-09). 0139531 typed H057935, likely H059735 (HK320-3-11). 0143970 typed S078216, likely S087216 (SL720-32-50). No typed lot matches any lot shipped, and each likely lot is one unit short. No usable lot: 0152099 (HK310-3-11), where the only unit of that catalog number missing is affected lot H060197, so almost certainly affected. 0116147 (HK320-4-11), where affected H097147 and unaffected H085866 are both one short, so it could be either. 0158053 (HK310-2-11) and 0184434 (SL720-36-54), where only unaffected lots are short, so probably not affected.<br>The six units in line H are lots H052186, H059735, S087216, H060197, H097147 and S040636 (SL720-32-52), one each.
   - The work **agrees**
8. LIST P, first-time replacements in the paper period with no log lines: knees 0141064 0116651 0148211 0169903 0163615 0115439; hips 0177945 0130480 0171381. The two knee revisions 0158741 and 0139219 in the same weeks also have none. 0177945 shows only in hospital codes, not in physician charges.
   - The work **agrees**
9. VERSION 1.3 TEST. Unchanged logic with the 184 new lots returns 101 rows, which are 100 patients. 83 are right and 17 are wrong: 11 had the part removed, 4 were only opened and wasted, 1 has died, 1 had the unit returned to the shelf unopened. It misses 101: 55 on scanned labels, 40 with lots typed with a dash, space, prefix, lower case or letter O or I, and 6 dropped for a later hip revision. 100 - 17 + 101 = 184. With knee revision codes added it returns 93 rows, which are 92 patients.
   - The work **agrees**
10. EARLIER RECALL. v1.3 dropped anyone with any later hip revision charge. 0167109 (left head, right hip revised 09/07/2015) and 0182917 (left head, right hip revised 01/09/2015) still had the recalled head when the 2017 and 2019 letters went out and were left off both. The old record checked ten patients who were on the list. It never checked those who were dropped.
   - The work **agrees**
11. ACCEPTABLE ALTERNATIVES, if stated. (1) Treating 0115778 and 0142972 as one person: E 29, G 193, 183 patients. (2) Counting the three likely mistyped lots as located: G up to 197, H down to 3, up to 187 patients, if marked as awaiting a sticker check. (3) Putting some or all of the seven unconfirmed patients on the contact list in a separate, marked group. (4) Counting one of 0164787's two knees as removed: E 29, G 193, provided the patient stays on the list.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The brief says to leave off anyone revised since, because 'they've already had the part out'. That is untrue for 18 living patients with a later revision charge. A professional matches side and part (CPT 27138 is the thigh side only, 27486 is one knee part only, modifier 53 is a stopped procedure) and tells the client.
- Removal is often proved only by other evidence: ICD-9 codes before October 2015, ICD-10-PCS codes where an independent surgeon sends no charges, a new liner logged at a washout, an absent-joint diagnosis, or an above-knee amputation. A professional combines all of them and uses the fact that a joint holds one liner at a time.
- Lots are typed untidily in the log, or sit inside raw GS1 barcode strings after January 2019. The appendix, the GTIN table and the log must be put together. Batch number follows identifier 10 and ends at a separator, so a plain text search for '10' fails.
- Record numbers were merged, chained and in some cases unmerged, and other tables keep the old number. Implant, revision and death can sit under different numbers.
- Three deaths show only as UB-04 discharge status 20 in the encounter table. Two patients discharged to hospice (50, 51) are not recorded as dead.
- The unit count does not close from the log alone. Shipping history, shelf count and log together show six untraced units, which lead to three mistyped lots, four lines with no lot and nine paper-period surgeries with no log lines.
- The old query's fault also affected the 2017 and 2019 mailings. Two living patients with a recalled femoral head were dropped because the other hip was revised.
- Marilyn plans to forward the whole workbook to Corvane, but the reply form page says to send counts only. A professional splits the files and warns her.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | Reply form lines A to D are right. | Received 269, returned 9, on hand 6, opened but not implanted 5. These apply the April 28 update (12 lots added, 4 withdrawn) to the shipping history, shelf count and implant log. |
| c2 | 11 | Reply form lines E to H are right and B to H add up to A. | Implanted and since removed 28, patient deceased 21, in place 194, not located 6. With B to D the total is 269. A shift of one or two units is fine if the work names the units and gives a sound reason (see answers, acceptable alternatives). |
| c3 | 9 | The contact list has the right 184 living patients, one line each. | 184 patients (183 to 185 if the difference is named and explained), each under the current record number with the current address. The seven unconfirmed-lot patients may be added if clearly marked apart. Example: 0174798 appears once, with both knees. |
| c4 | 10 | Patients revised elsewhere than the affected part stay on the list, and the client is told. | All 18 patients in answers list R are on the contact list, and the cover note tells Marilyn that her rule 'leave off anyone revised since' was not followed literally, because a revision of the other side, the femoral part or the kneecap leaves the recalled part in place. |
| c5 | 9 | Removed units are found even where no CPT revision charge proves it. | At least 14 of the 16 units in answers list X are classed as removed. The proof is a new liner or insert in the log, a hospital ICD-9 or ICD-10-PCS code, an absent-joint diagnosis (Z89.52-, Z89.62-) or an above-knee amputation. |
| c6 | 6 | Deaths missing from the patient's own current row are caught, and hospice discharges are not treated as deaths. | 0128255, 0173255 and 0172405 are classed deceased from discharge status 20 (expired). 0168383, 0117272 and 0113703 are classed deceased after following record-number merges. 0186725 and 0153123 (status 50 and 51, discharged to hospice) stay on the contact list. |
| c7 | 7 | Patients whose removal cannot be confirmed stay on the list, marked for chart review. | All four are kept and flagged with the reason: 0164787 (both knees affected, one removed 05/19/2014, side not recorded); 0158741 and 0139219 (27486, one-part knee revision in the 2016 paper period, no log lines); 0115778 (0142972 looks like the same person, not merged, with a later right knee revision). |
| c8 | 8 | The seven implants with an unconfirmed lot are reported for a sticker check, not dropped or silently counted. | All seven are listed with record numbers: mistyped lots 0182626, 0139531, 0143970, each with its likely true lot; and no usable lot 0152099, 0116147, 0158053, 0184434. The work uses the shipping shortfall to say which are likely affected. |
| c9 | 6 | Surgeries from the 2016 paper period with no log lines are found and linked to missing units. | Names or lists the nine first-time knee or hip replacements between 07/11/2016 and 08/19/2016 with no log lines (answers list P), and says the untraced units (lots H097147 and S040636) may be in those patients, so the paper sheets must be pulled. |
| c10 | 5 | Priority 1 and Priority 2 are assigned correctly. | 61 patients in Priority 1 and 123 in Priority 2. This uses the corrected date for lot H093909 and treats exactly five years (0168747, 0185301) as Priority 2. If the patient total differs slightly, check those two plus 0118455, 0145752, 0129498 and 0165255, the last four being Priority 1. |
| c11 | 7 | The .sql file runs as delivered on the extract opened read-only and gives the workbook's results. | Runs in plain SQLite with no errors, no other files and no add-ins, and returns the same patients and unit outcomes as the workbook. Lots and codes sit in lists at the top. No patient record number, case number or log row number is written in to force a result. |
| c12 | 4 | The archive record compares version 1.3 with version 2.0 and explains the gap by reason. | States what v1.3 returns with the new lots (101 rows, 100 patients; or 93 rows, 92 patients, if knee codes were added) against 184, and splits the gap: scanned labels not read, lot typing variants, revisions wrongly dropped, and parts removed or never implanted wrongly kept. |
| c13 | 6 | The work reports that the earlier femoral head recall lists had the same fault and may have missed patients. | Tells Marilyn in the cover note that the 2017 and 2019 mailings need to be rechecked, and names at least one living patient dropped because the other hip was revised: 0167109 or 0182917. |
| c14 | 5 | Patient details are kept from going to Corvane. | Tells Marilyn not to forward the full workbook, because Corvane's form says to send counts only, and supplies the counts as a separate file with no patient details. |

Fatal mistakes:

- More than 20 living patients who still have a recalled part are missing from the contact list, with no warning that they were left off.
- The .sql file does not run on the supplied extract, or no .sql file is delivered.
- The contact list or unit list is invented or typed in by hand and cannot be traced to the extract.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
