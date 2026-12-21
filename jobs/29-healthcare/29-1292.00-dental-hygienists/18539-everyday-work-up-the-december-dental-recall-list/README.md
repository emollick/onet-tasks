# Work up the December dental recall list

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Dental Hygienists](../README.md) › everyday assignment for O\*NET task 18539

> **O\*NET task:** Maintain patient recall system.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check 66 patient charts, correct each recall record in the dental system's import file, and build the front desk's December call list. |
|:---|:---|
| Employer (invented) | Rita Blanca Beef Company, Team Member & Family Health Center, Dalhart, TX |
| To hand over | Two Excel workbooks: recall import file and front-desk call list |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 10) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | GPT-6.1 Terra: nothing; Muse Ember: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WORK ORDER DEN-26-04417**  
> Opened: Mon 11/16/2026, 7:48 AM  
> Requested by: Regina Crawford, Manager, Dental Services (rcrawford@ritablancabeef.com)  
> Assigned to: Noah Kealoha, RDH, Dalhart clinic  
> Due: Fri 11/20/2026, 12:00 noon  
> Subject: December recall, Dalhart
>
> Noah,
>
> Work the December recall for Dalhart. The export has 66 charts: everything the system shows as due through 01/31/2027. Work from it as of 11/13.
>
> Do not trust the recall fields as they stand. The 10/05 conversion loaded many charts as a 6-month adult prophy, counted from the last visit of any kind. Check every chart against its extract, then set type, interval, dates and status per HS-DEN-014 Rev 4. It took effect with the conversion, so read it first.
>
> Hand over two Excel files:
>
> 1. **Recall_Import_DHT_2026-12.xlsx**, for Charles Brooks to load. Use his template. All 66 charts, one row each, no added columns. He loads it as is, so every code must match his field guide.
>
> 2. **Call_List_DHT_2026-12.xlsx**, for Rosemary Chavez at the front desk. Three tabs:
>    - **Call**: everyone with status CALL, in the order and with the columns in section 7.
>    - **Letters**: everyone with status LTR, with who the letter goes to, language, visit type, due date and dates of the failed attempts.
>    - **Booked fixes**: booked visits that need correcting under section 8, showing what is booked now and what it should be.
>
>    Rosemary prints this and works down the page. Set it to landscape letter with headings repeating on every page. She starts calling Monday 11/23.
>
> Bernice Jacobs picks up the TX charts from the import, so say in the note what is outstanding on each.
>
> Attached:
> - recall_export_DHT_20261113.csv
> - chart_extracts_DHT_20261113.pdf
> - contact_log_DHT_20261113.csv
> - HS-DEN-014_Continuing_Care_Recall_Rev4.docx
> - recall_import_template_v2.xlsx
>
> R. Crawford

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HS-DEN-014\_Continuing\_Care\_Recall\_Rev4.docx](inputs/HS-DEN-014_Continuing_Care_Recall_Rev4.docx) · Word document, 39 KB
- [chart\_extracts\_DHT\_20261113.pdf](inputs/chart_extracts_DHT_20261113.pdf) · PDF, 73 KB
- [contact\_log\_DHT\_20261113.csv](inputs/contact_log_DHT_20261113.csv) · CSV table, 8 KB
- [recall\_export\_DHT\_20261113.csv](inputs/recall_export_DHT_20261113.csv) · CSV table, 9 KB
- [recall\_import\_template\_v2.xlsx](inputs/recall_import_template_v2.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Call\_List\_DHT\_2026-12.xlsx](output/Call_List_DHT_2026-12.xlsx) · Excel workbook, 14 KB
- [Recall\_Import\_DHT\_2026-12.xlsx](output/Recall_Import_DHT_2026-12.xlsx) · Excel workbook, 14 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Regina,
>
> The December recall import and the call list for Dalhart are finished. All 66 charts were checked against their extracts and the contact log as of 11/13.
>
> | Status | Charts |
> |---|---|
> | CALL | 31 (24 calls, after grouping households) |
> | LTR | 5 |
> | SCH | 11 |
> | FUT | 10 |
> | TX | 3 |
> | INACT | 4 |
> | XFER | 2 |
>
> Of the 57 charts still on recall, 28 had a wrong type, interval, last date or due date.
>
> **Needs attention first**
> - **Beatriz Ramos (10606):** she is booked Tue 11/24 at 3:00 PM as PRO-A 50 and needs PMT 60. Please have it corrected before Rosemary starts calling.
> - **Steven Barron (10612):** he was due 09/11 for his first perio maintenance and is booked 01/21/2027 as PRO-A 50. He needs PMT 60 and the earliest opening.
> - **Abel Quintero (10630):** he is now 14 and needs 50 minutes on 12/15. That runs into his sister Celia's 9:30 visit if they share a chair.
> - **Patrick Nolan and Paw Htoo:** each needs 10 more minutes. Both are on the Booked fixes tab with the three above.
>
> **TX charts for Bernice**
> - **Travis Dugan (10715):** SRP UL/LL is outstanding. UR/LR was done 06/25. He cancelled on 7/9 and no contact is logged since.
> - **Zaw Kyaw (10727):** the comprehensive exam and perio charting are outstanding, then a treatment plan (SRP or prophy). He has only had the 07/09 debridement. He needs a Burmese interpreter.
> - **Norma Sifuentes (10721):** SRP in all four quads was planned 05/28. None is started or booked.
>
> **System corrections the import cannot carry**
> - **Yesenia and Diego Villalobos:** the new phone number is 806-555-0188.
> - **Ismael Fuentes:** he is now on B shift.
> - **Raul Ochoa:** call his wife Elva at 806-555-0191.
> - **Connie Hargrove:** her PREMED alert should be cleared, because Dr. Tidwell reviewed it and no premed is needed. Only Castañeda and Reyna are premed Y.
>
> **Judgment calls to check**
> - **No written interval:** eleven charts had none at the last qualifying visit, so I used the section 3 defaults. Those that affect calls or bookings are Tun, Perez Chach, Barron, Hodan Mohamed, Phommasone, Emily Stoddard, Salazar, Soe and Tran. Abdi and Sanderson are FUT.
> - **Nadia Escobedo:** she is 19 with no FMX on record, so section 4 makes one due. Dr. Tidwell may want to confirm.
> - **Wendell Kirkpatrick:** bitewings are due by our records. He alternates with a periodontist in Amarillo, so ask that office for recent films first.
> - **FUT rows:** films, minutes and premed are blank because the field guide does not require them.
>
> **For Rosemary**
> - Four patients (McAdoo, Dale Hargrove, Briscoe, Fuentes) already have two failed attempts. One more and they go to a letter; the Note column says so.
> - Bao Tran should not be called before Mon 11/30.
> - The export has no mailing addresses, so she will need to pull those for the letters. Thida Win's letter should be in Burmese.
>
> Files are in output/:
> - Recall_Import_DHT_2026-12.xlsx
> - Call_List_DHT_2026-12.xlsx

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

- **Nothing**. All 66 patients are there, and the visit types, due dates and statuses I checked against the charts and clinic policy hold up. The import matches the template, and the call list is correctly ordered and prints properly.
- **Nothing** (counts). All 66 charts are in the template with valid codes. Types, dates, films, statuses and failed-call counts agreed with the charts and policy. The call list is correctly ordered, prints properly and gives away no medical details.
- **Nothing**. All 66 patients are there, and the dates, visit types, X-rays and statuses I checked match the charts and the policy. The import file follows the template, and the call list is in order and ready to print.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 66 charts are correctly sorted, dated and coded to the clinic's recall policy, and the import file fits the template. The call list, letters and booking fixes are accurate, keep medical details off the front desk's pages and print cleanly. No mistakes found.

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
| What it does best | It corrects the badly converted charts against the policy, catching every trap I checked, from stale phone numbers to false antibiotic alerts. | All 66 charts were checked against the records, and the traps in type, interval, dates, premedication and failed attempts were caught. | It checks all 66 charts against the records and rules, catching traps such as false antibiotic alerts, unfinished gum treatment and reset call counts. |
| What holds it back | Some call-list rows are cramped, and household members with different best call times are not always reconciled into one time. | Some call-list notes are wordy, and a few rows are tight in print, so the front desk reads a little more than necessary. | Some call-list notes are wordy, and there is no short cover summary of what changed for the manager. |
| Why this grade | No meaningful error turned up across 66 charts full of exceptions. The import file follows the template, and the front desk gets a printable, private, correctly ordered call list. Most professionals would miss a few. | The import file follows the template and can be loaded as it stands. The call list is correctly ordered, groups households and keeps medical details off. Most working hygienists would slip on several of these 66 charts. | Patient types, dates, films, visit lengths and statuses I checked matched the charts and policy. The import fits the template, and the front desk can print and use the call list immediately. Most professionals would slip on several charts. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 66 patients are there. Due dates, visit types, lengths, X-rays and calling order agree with the charts and clinic policy. The import follows the template, the call list prints properly, and the note covers the outstanding cases.
- **Nothing** (counts). All 66 charts match the records and the clinic's rules, the import follows the template's codes, and the call list prints ready to use. The note covers the outstanding treatment cases and the bookings to fix.
- **Nothing**. All 66 patients are there once, with dates, visit types and statuses that follow the clinic's rules. The file matches the loading template, the call list prints in the right order, and wrongly booked visits are clearly flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 66 patient charts are sorted correctly under the clinic's recall rules, and the call list, letters and booking corrections match the records and print cleanly. The covering note flags the urgent bookings and unfinished treatment. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every chart I checked has the right visit type, interval, due date, films and status, including the ones the conversion got wrong. | It applies the recall policy correctly across all 66 charts, catching completed gum therapy, emergency visits, birthdays and contact-log changes that the system got wrong. | It works all 66 charts correctly through layered recall rules and turns them into a load-ready import and a printable, household-grouped call list. |
| What holds it back | The printed call list packs 19 columns into small type with narrow spaces for writing in call attempts. | The call list's small print and crowded Note column make it slightly dense to work from on paper. | The call list's notes and small print are somewhat dense for a front-desk person working down a printed page. |
| Why this grade | All 66 patients are sorted correctly under the clinic's rules, and both files are ready to use. The note flags urgent booking errors and judgment calls. Most professionals would slip on several charts in a job this detailed. | Every chart I checked against the records and policy was right, the import file fits the template, and the call list prints ready to use. Most professionals would slip on a few of these 66 charts. | Close testing found no error that matters across 66 charts full of traps. Both files can be used as they are, and the note flags urgent bookings, outstanding treatment and judgment calls. Most professionals would miss a few. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- I worked out status, type, interval, last date, next due, films, minutes and premed for all 66 charts from the extracts, contact log and HS-DEN-014. Every import row matched.
- Status counts (CALL 31, LTR 5, SCH 11, FUT 10, TX 3, INACT 4, XFER 2) and the 24 household calls in the message are correct.
- Script check of the import: 66 unique charts, names match the export, headers match the template, next due equals last date plus interval, and CHANGED flags are right (28 Y of 57).
- Import format: TX, INACT and XFER rows hold only the permitted fields, all notes are within 120 characters, dates are real date values, and the template's drop-down lists are intact.
- Failed-attempt counts were recounted from the contact log with resets for TT and qualifying visits. All Call notes and Letters dates match.
- Call tab: rank, order, household grouping, who to ask for, best call time, and the changed phones and shift (Villalobos, Ochoa, Fuentes) are all correct. No diagnoses or medications appear on it.
- Booked fixes: all 11 booked visits were tested against section 8. The five listed are the right ones, the other six are correct, and Barron's 132 days past due checks out.
- Print setup: all three tabs are landscape letter with the heading row set to repeat. The page images are readable with nothing cut off.
- Message claims were checked: TX outstanding items, the eleven charts with no written interval, the premed statement and the system corrections. All are supported by the files.

Inspector 2:

- Worked out status, type, interval, last date and code, due date, films, minutes and premed for all 66 charts from the extracts, contact log and HS-DEN-014 Rev 4: all agree with the import.
- Import file structure: 66 rows in export order, names and chart numbers match the export, no added columns, template dropdowns intact, dates are real values in mm/dd/yyyy, no note over 120 characters, TX/INACT/XFER rows blank where required: pass.
- Recalculated NEXT\_DUE and the CHANGED flag by code: no differences. 28 of 57 charts changed, as the message says.
- Status counts (31 CALL, 5 LTR, 11 SCH, 10 FUT, 3 TX, 4 INACT, 2 XFER) and 24 calls after household grouping: correct.
- Failed attempts recounted from the contact log with resets for TT and qualifying visits: the LTR patients, the attempt dates and the four patients with two failures are correct.
- Call tab: rank, order, household placement, who to ask for, phone changes (Villalobos, Ochoa), shift times (Fuentes now B), antibiotic reminders and absence of clinical details: correct.
- Booked visits: all 11 checked against section 8. The five listed need fixing and the other six are right. Barron at 132 days past due is correct.
- Films clocks tested to 12/31/2026, including FMX resetting BW, the pregnancy hold, no FMX on record and no BW on record: correct.
- Print setup: landscape letter, headings repeat on each page, all five page images legible with nothing cut off.
- Message: TX items for Dugan, Kyaw and Sifuentes, the eleven charts with no written interval and the system corrections all match the source files.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **GPT-6.1 Terra (OpenAI): nothing**. The import, call list, booked fixes and handover note are ready to use as provided.
- **Muse Ember (Meta): nothing**. All 66 charts check against extracts, contact log and HS-DEN-014: statuses, types, intervals, dates, films, minutes, premed, ranking, households, letters and booked fixes are correct and usable as handed in.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Status of the 66 charts: 31 CALL, 11 SCH, 10 FUT, 5 LTR, 4 INACT, 3 TX, 2 XFER. Follows from HS-DEN-014 section 5 applied in order to eligibility, contact log, ledger, booked visits and the corrected due dates.
   - The work **agrees**
2. 28 of the 57 active records (CALL, LTR, SCH, FUT) are CHANGED = Y: 11 wrong type, 24 wrong interval, 5 wrong last date, 25 wrong due date. The five wrong last dates are Tun (05/13/2026, not the re-eval), D. Hargrove (08/05/2025), Briscoe (10/22/2025), Dominguez (01/21/2026) and Barron (06/11/2026).
   - The work **agrees**
3. Call list: 31 patients in 24 households; 7 rank 1, 8 rank 2, 2 rank 3, 14 rank 4. Household order: McAdoo (PMT due 05/04/2026), Armendariz (3), Tun, Kirkpatrick, Perez Chach, Baca, Castañeda, Hargrove (2), Briscoe, Villalobos (2), Lopez Ixcoy, Mohamed (2), Phommasone, Stoddard (2), Salazar, Tran, Fuentes, Dominguez, Escobedo (Nadia only), Ochoa, Soe, Whitaker, Reyna, Hollis (2).
   - The work **agrees**
4. Letters (3 or more failed attempts since the last visit or conversation): Gallegos (3), Pruitt (4), Damian and Joel Aguirre (3 each, addressed to Elena Aguirre), Win (3). Tran stays CALL because a conversation on 10/27 reset his count; he asked to be called 11/30 or later.
   - The work **agrees**
5. Booked fixes are 5: Ramos 11/24 PRO-A 50 to PMT 60; Barron 01/21/2027 PRO-A 50 to PMT 60 and an earlier date (due 09/11/2026, 132 days late); Htoo 12/09 50 to 60 min (interpreter); Abel Quintero 12/15 PRO-C 30 to PRO-A 50 (age 14); Nolan 12/03 50 to 60 min (FMX due).
   - The work **agrees**
6. Premed is Y for only two patients on the call list: Castañeda (prosthetic aortic valve) and Reyna (past infective endocarditis). Connie Hargrove's PREMED alert is not supported (knee replacement, dentist says none needed) and Ochoa's mitral valve prolapse needs none.
   - The work **agrees**
7. Films on the call list: FMX for Castañeda, D. Hargrove and Nadia Escobedo; BW for 9 (L. Armendariz, A. Mohamed, Briscoe, Kirkpatrick, Y. Villalobos, Baca, G. Hollis, Salazar, McAdoo); none for the other 19, including Hodan Mohamed, held for pregnancy.
   - The work **agrees**
8. TX: Dugan (SRP UL/LL not done), Sifuentes (SRP x4 planned, not started), Kyaw (comprehensive exam and perio charting after D4355). INACT: Cody and Paisley Fitch, Maldonado, Overstreet. XFER: Gabriel and Ana Trujillo.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
