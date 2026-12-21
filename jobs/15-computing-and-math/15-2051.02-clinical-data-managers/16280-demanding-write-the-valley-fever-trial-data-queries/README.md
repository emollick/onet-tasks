# Write the valley fever trial data queries

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Clinical Data Managers](../README.md) › demanding assignment for O\*NET task 16280

> **O\*NET task:** Generate data queries, based on validation checks or errors and omissions identified during data entry, to resolve identified problems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn 266 data check alerts and 32 entry notes from a drug trial into clear queries to clinics, in-house corrections and a one-page cover note. |
|:---|:---|
| Employer (invented) | Truckee Basin Research Foundation, Reno, NV |
| To hand over | Excel workbook with three tabs (queries, disposition, corrections) and a one-page Word cover note |
| Time a person needs from scratch | **18 hours** (three estimates: 18, 18, 18) |
| Left for a person after the AI | **10 minutes**, so 99.1% of a person's time is saved (three judges: 10 minutes, 10 minutes, 12 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Donna Herrera  
> **To:** Andrea Espinoza  
> **Date:** Monday, March 16, 2026, 8:12 AM  
> **Subject:** valley fever queries before the DSMB cut
>
> Morning Andrea,
>
> Hope you got up the mountain this weekend. I need you on 2401 for a couple of days.
>
> I ran the checks Friday afternoon and got 266 lines, plus Sara has a page of notes from keying since December. The DSMB data cut is Friday the 27th, so I'd like the queries to go out to the sites Wednesday morning. That gives the coordinators a fair shot at answering.
>
> Can you work through all of it and write the queries? Same deal as always, and if you come across something in the data that nobody flagged, that gets a query too.
>
> What I need back:
>
> 1. One Excel workbook, dated today, with three tabs.
>    - **Queries**: the new ones, ready to send, same columns as the query log so I can paste them straight in. Pick up the numbering where the log stops.
>    - **Disposition**: one line for each line of the check output and each of Sara's notes, saying what happened to it and why, with the query number if there is one.
>    - **Corrections**: whatever we fix ourselves, so Sara can key it.
> 2. A cover note to me in Word, one page. Tell me what I need to know or do before these go out. I'll be reading it on my phone between meetings, so put the important stuff first.
>
> Everything is in the folder: the extract, the check output, Sara's notes, the query log, the lab transfer, the SAE log, the site tracker, our conventions and the protocol extract. The CRF scans are the pages where it comes down to what's on the paper. If a page isn't in there, I had Sara pull it and what's in the database is what the page says, apart from what she mentions in her notes.
>
> I'm in budget meetings most of today and tomorrow, so just use your judgment and tell me what you did. I'll read the note first and hit send on the rest.
>
> Thanks for taking this on. Coffee's on me Wednesday.
>
> Donna
>
> Donna Herrera  
> Director of Data Operations  
> Truckee Basin Research Foundation, Reno

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CRF\_scans\_2026-03-13.pdf](inputs/CRF_scans_2026-03-13.pdf) · PDF, 2.0 MB
- [DM-07\_Data\_handling\_conventions\_v3.docx](inputs/DM-07_Data_handling_conventions_v3.docx) · Word document, 39 KB
- [Entry\_notes\_Sara\_Dec-Mar.xlsx](inputs/Entry_notes_Sara_Dec-Mar.xlsx) · Excel workbook, 8 KB
- [HDRL\_TBRF2401\_transfer\_20260312.csv](inputs/HDRL_TBRF2401_transfer_20260312.csv) · CSV table, 150 KB
- [Protocol\_TBRF-2401\_v3.0\_extract.pdf](inputs/Protocol_TBRF-2401_v3.0_extract.pdf) · PDF, 9 KB
- [Query\_log\_TBRF-2401.xlsx](inputs/Query_log_TBRF-2401.xlsx) · Excel workbook, 18 KB
- [SAE\_log\_2026-03-12.xlsx](inputs/SAE_log_2026-03-12.xlsx) · Excel workbook, 6 KB
- [Site\_tracker\_2401.xlsx](inputs/Site_tracker_2401.xlsx) · Excel workbook, 7 KB
- [TBRF-2401\_check\_output\_2026-03-13.xlsx](inputs/TBRF-2401_check_output_2026-03-13.xlsx) · Excel workbook, 21 KB
- [TBRF-2401\_extract\_2026-03-13.xlsx](inputs/TBRF-2401_extract_2026-03-13.xlsx) · Excel workbook, 57 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TBRF-2401\_cover\_note\_2026-03-16.docx](output/TBRF-2401_cover_note_2026-03-16.docx) · Word document, 38 KB
- [TBRF-2401\_queries\_2026-03-16.xlsx](output/TBRF-2401_queries_2026-03-16.xlsx) · Excel workbook, 42 KB

TBRF-2401\_cover\_note\_2026-03-16.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TBRF-2401_cover_note_2026-03-16.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Donna, I've finished the query workbook and the one-page cover note. There are 55 new queries, Q-0142 to Q-0196: 19 are P1 and 36 are P2. All 266 check lines and Sara's 32 notes have a disposition, and Sara has 14 corrections to key.
>
> **Three things need you today:**
> 1. **Blinding:** a comment in the March 12 lab transfer could reveal one subject's treatment. Please don't open or forward that file. I've seen the comment, but I left the subject and the details out of both files. Q-0196 asks the lab for a clean file and asks them to call you.
> 2. **Safety:** please call Sharon Bergstrom about eight subjects. The most urgent are 103-008 (high liver tests and "eyes look yellow", with no AE on file) and 102-014 (possible pregnancy). The note lists all eight. I'd send their queries today rather than Wednesday.
> 3. **Privacy:** a clinic report with 105-013's name and birth date is in the shared scan folder and in the binder. Both copies need securing.
>
> **Judgment calls to know about:**
> - **Issue date:** I set DATE_ISSUED to 18 MAR 2026. Change it on anything you send sooner.
> - **Queries already answered:** I used the site replies to Q-0098, Q-0104, Q-0117 and Q-0132 as corrections. The Q-0104 answer still puts the end of the rash before its onset, so Q-0159 asks again.
> - **Subject 105-012:** her V5 pages look like they belong to 105-021. I left the data where it is until the site confirms.
> - **101-013 V5:** I haven't seen these pages because they're still in Sara's tray. They need keying and the checks rerun before the 27th.
>
> **Question for you:**
> - Do you want to raise the V2 symptom scores with the sites or the monitors? All 51 subjects have exactly the same scores at V2 as at V1, so V1 may be getting copied forward. I haven't queried it.
>
> Files are in output/:
> - TBRF-2401_cover_note_2026-03-16.docx
> - TBRF-2401_queries_2026-03-16.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 0 |
| Without it | 10 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every check line and note is accounted for, the queries are clear and sendable, and the urgent safety calls come first. The missing tracing dates and the unlinked earlier liver result would not change what anyone does.
- **Nothing** (the middle answer). Every flagged line is accounted for, and the urgent safety, blinding and privacy matters come first. The patient with liver trouble is already marked for a call today, and the clinic can find the heart tracings by patient and visit.
- **Nothing**. The queries are clear and ready to send, every check line and note is accounted for, and the urgent patients are flagged for a call today. The two known gaps would not change what anyone does.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. In the note's urgent 103-008 item, say the January 13 ALT of 148 filed under 103-009 is probably his, send the lab query today, and match the later swap item.
- **10 minutes** (counts). In the note's urgent 103-008 item, say the January 13 swap probably hid his raised ALT of 148, for today's medical monitor call, and point the lab swap item to it.
- **10 minutes**. In the cover note's urgent entry for 103-008, say the January 13 ALT of 148 filed under 103-009 is probably his, cite Q-0195, and point the lab-swap item to it.

**Confirmed mistakes**

Mistakes that matter:

1. The cover note lists the swapped lab samples as a routine item, apart from patient 103-008's urgent liver warning. It never says the swap probably hid his raised liver result (ALT 148) two weeks earlier, which the medical monitor should hear today. *(missing)*

Slips that would do no harm:

1. The query asking site 104 to recheck 25 heart tracings lists patient, visit and value but no tracing dates. The office's own rules require the date in every query, and the dates were available. *(missing)*

The verdict: Thorough, accurate work: every check line and note is accounted for, the queries are clear, and the urgent safety, blinding and privacy issues come first. Its main weakness is not telling the director that swapped lab samples probably hid one patient's earlier liver injury.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It accounts for all 266 check lines and 32 notes, and catches the hidden unblinding comment without revealing the subject. | It accounts for all 266 check lines and 32 notes, and finds serious problems nobody flagged, including a lab comment that could reveal a patient's treatment. | It traces every check line and note to its real cause, and catches the unblinding comment, hidden safety cases and site-wide ECG formula error. |
| What holds it back | The cover note never says the swapped lab samples probably hid patient 103-008's raised liver result two weeks before his urgent one. | The note treats the swapped lab samples as routine and never says they probably hid patient 103-008's raised liver result two weeks earlier. | The cover note never says the swapped samples probably hid 103-008's raised liver result two weeks earlier, which the medical monitor should hear today. |
| Why this grade | The queries are ready to send, follow the office rules and group related problems. The one-page note puts blinding, safety and privacy first. The missed liver link matters, but that patient is already flagged for a call today. | The queries are clear and ready to send, the office rules are applied carefully, and the one-page note puts safety, blinding and privacy first. One safety link is underplayed, but that patient is already flagged as urgent. | All 266 lines and 32 notes are resolved with sound reasons, and the queries are ready to send. Urgent matters lead a one-page note. The missed liver link matters, but that patient is already flagged for a call today. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The queries, line-by-line outcomes and corrections are complete and careful. One query, though, tells the lab to phone Donna about a comment that could reveal a patient's treatment, which she must not learn.
  - Change the lab query, cover note and message so the lab phones someone allowed to know treatments, such as the pharmacy vendor, instead of Donna, who must not know. (10 minutes)
- **10 minutes** (counts). The queries, the line-by-line record and the corrections are thorough and ready to send. One lab query invites a phone call that could tell Donna which treatment a patient received, so that instruction must change first.
  - Change the lab query so the lab discusses the revealing comment only with someone allowed to know treatments, such as the pharmacy vendor, not Donna, and match the cover note. (10 minutes)
- **12 minutes**. The queries, log of decisions and corrections are thorough and ready to use. One query, though, tells the lab to phone Donna about a comment revealing a patient's treatment, which she must not learn.
  - Change the lab query, cover note and message so the lab speaks to someone allowed to know treatments, such as the pharmacy vendor, and never phones Donna about that comment. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The lab is told to phone Donna about a comment that reveals one patient's treatment. Donna must not know who gets the real drug, so the call could expose it. The lab should speak only to someone outside the blind, such as the pharmacy vendor. *(reasoning or advice)*

The verdict: Thorough, accurate work: every check line and note is accounted for, the 55 queries are clear, and urgent safety problems lead a one-page note. One fix before sending: the lab should not phone Donna about the comment that reveals a patient's treatment.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It traces 266 check lines and 32 notes to root causes, and finds serious safety problems that no check had flagged. | It accounts for all 266 check lines and 32 notes, groups them by cause, and finds serious safety problems nobody had flagged. | It traces every check line and note to a sound outcome, and catches hidden safety problems, swapped lab samples and pages filed under the wrong patient. |
| What holds it back | The lab query tells the lab to phone Donna, who must stay blinded, about a comment that could reveal a patient's treatment. | Q-0196 tells the lab to phone Donna about a comment revealing a patient's treatment, though Donna must stay blinded. | It tells the lab to phone Donna about a comment that reveals a patient's treatment, though she must not know who gets the real drug. |
| Why this grade | Every line is accounted for, the queries can be pasted and sent, and urgent patient risks lead a one-page note. Sending the lab's call to Donna is a real slip, but one line fixes it. | Queries are clear and nearly ready to send, every line is explained, and urgent patient risks come first. One sentence sends a treatment-revealing call to the wrong person, but it is quickly fixed and many would miss the leak entirely. | The queries are clear and nearly all ready to send, every line is accounted for, and the note puts urgent safety matters first. One query needs its contact person changed before sending, a quick but important fix. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Checked all 266 check-output lines and 32 entry notes against the Disposition tab: every line is present, and check, subject, page, field and value match the source with no differences
- Counted queries: 55, Q-0142 to Q-0196, 19 P1 and 36 P2. The columns match the query log and the numbering continues from Q-0141
- Recalculated study days and windows using each site's v3.0 activation date: the six deviations are right, and the other out-of-window lines are rightly closed, corrected or queried
- Recalculated QTcF for every ECG with Fridericia and Bazett: 25 of 26 site 104 values match Bazett, 104-011 V3 matches neither, and 104-009 at V1 works out to 460
- Read all 34 CRF scan pages against the database and the Corrections tab: the page-based corrections (121, 16, joint pain 1, 84.6, 23 MAY 1988, 36.8, 20 NOV 2025) are what the pages say
- Compared site answers in the query log with the extract: the only answers not yet in the database are Q-0098, Q-0104, Q-0117 and Q-0132, and all four are on the Corrections tab
- Checked the V3, V4 and V5 lab results for 103-008 and 103-009: the V4 exchange is real and the figures in Q-0195 are right
- Looked for problems nobody had flagged (SAE log against p80, prohibited drugs, CF titer, dose units, indications): the syncope, Ery-Tab, 1:23 titer, levothyroxine mg, hydroxyzine and pneumonia onset items were all caught
- Compared V1 and V2 symptom scores: identical for all 51 subjects, as the note says
- Checked reply due dates and overdue older queries against the two-day and five-day rules: correct
- Checked the handling of the unblinding lab comment against protocol 6.4: the query sends the lab to a blinded person

Inspector 2:

- Scans vs extract: read all 34 CRF pages and compared the 22 visit pages field by field. The only differences are the known keying errors, and all are on the Corrections tab with the right values.
- Disposition tab: 266 lines match the check output row for row, and all 32 of Sara's notes are there. Reasons agree with the extract, log, protocol and DM-07.
- Visit windows: recomputed study days and v2.0/v3.0 activation dates. The six deviations and the in-window closures are right. Only 104-012 and 105-015 still owed a V3 ECG.
- QTcF: recomputed every ECG. 25 of the 26 at site 104 match Bazett, 104-011 V3 matches neither formula, and 104-009 at screening is 459.9 against a limit of 450. Other sites are fine.
- Central lab: the V4 exchange between 103-008 and 103-009 is supported by HGB, CREAT, PLT and ALP. The values, limits and accession numbers quoted in the queries are correct.
- Blinding: the file has one off-panel drug-level comment. The note, message and Q-0196 do not name the subject or say what the comment is.
- Query log: open and answered items were handled correctly. Closed answers match the extract. Numbering runs Q-0142 to Q-0196, and the headers match the log.
- Unflagged issues: my own review found the syncope, Ery-Tab, 1:23 titer, levothyroxine mg, hydroxyzine and pneumonia onset problems. All are already queried.
- Self-evident corrections: the site agreements were applied correctly. Site 104 items went out as queries, and 102-008 V4 was rightly not self-corrected.
- Cover note figures: 55 queries (19 P1, 36 P2), 14 corrections to key, reply due dates, overdue older queries and the V1 = V2 scores for 51 of 51 subjects all check out. The note fits one page.
- Page images: the note and the sampled workbook pages show no cut-off or overlapping text that loses content.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. OVERALL SHAPE<br>266 check lines and 32 entry notes come down to about 52 queries, numbered from Q-0142. Anywhere from 48 to 60 is reasonable, depending on how items for one subject are combined. The check lines divide as follows: 106 lead to a new query, 17 to an in-house correction, 6 to a query already open, 6 to a value the site has already confirmed, 6 to a protocol deviation and 125 to no action.
   - The work **agrees**
2. WORKING OUT THE HARD ONES<br>Sample swap (103-008, 103-009). Both subjects were drawn on 13 JAN 2026. Values run visit 1, 3, 4, 5.<br>103-008 (man): hemoglobin 15.2, 15.2, 12.1, 15.0; creatinine 1.14, 1.15, 0.61, 1.16; platelets 185, 202, 334, 188; ALT 32, 52, 18, 214.<br>103-009 (woman): hemoglobin 12.1, 12.3, 15.1, 12.4; creatinine 0.58, 0.60, 1.19, 0.63; platelets 318, 341, 191, 346; ALT 15, 16, 148, 16.<br>Each Visit 4 result fits the other person. If they are swapped back, 103-008's ALT runs 32, 52, 148, 214 and his bilirubin 0.8, 0.8, 1.3, 2.7, so his liver injury began by Visit 4 and the swap hid it. Pointing this out is the mark of the best work, but it is not needed for full points. A worker may hold the 103-009 ALT question until the samples are sorted out.
   - The work **agrees**
3. Liver (103-008). The upper limits are ALT 45 and bilirubin 1.2. ALT or AST above 3 times the limit with bilirubin above 2 times and no rise in alkaline phosphatase (121, limit 130) is the standard warning pattern for serious drug-induced liver injury, known as Hy's law. The result is seven weeks old with nothing reported. 105-007 is not a case: he has Gilbert's syndrome, his bilirubin was raised before treatment, and his ALT peaked at 71. 102-005 is not a case: bilirubin 0.7, AE recorded. The worker should not tell the site the diagnosis. Asking for the investigator's assessment is right.
   - The work **agrees**
4. QTcF (site 104). Fridericia divides QT by the cube root of 60/heart rate; Bazett divides by the square root. All 25 recorded values other than 104-011 Visit 3 equal the Bazett result exactly. Bazett reads high at fast heart rates and low at slow ones. 104-009: heart rate 49, QT 492, Bazett 445, Fridericia 460, limit 450. His eligibility query may wait for the site's answer on the formula, or be asked now; either is fine if he is flagged to Donna or Dr. Bergstrom.
   - The work **agrees**
5. Misfiled pages. 105-012 (woman, 61 kg, initials MRP) withdrew on 22 DEC 2025. The pages dated 04 FEB 2026 say 105-012 but have initials KLD, weight 93.6 and hCG NA. 105-021 (man, KLD, about 94 kg) has no Visit 5 pages and does have a central lab sample from 04 FEB 2026. Subject number is excluded from self-evident corrections.<br>Dates. 101-007 (written 09 JAN 2025, lab 09 JAN 2026, agreement signed): fix in house. 104-005 (12 JAN 2025, lab 12 JAN 2026): same error, but site 104 has no agreement, so query. 102-008 (06 JAN 2025, lab 08 JAN 2026): day does not agree, so query.
   - The work **agrees**
6. Windows. Version 3.0 applies from activation (101: 17 NOV 2025, 102: 08 DEC 2025, 103: 15 DEC 2025, 104: 26 JAN 2026, 105: 02 MAR 2026), not IRB approval. Inside the window under version 3.0: lines 8-9, 11, 13, 15-18. Deviations with the date confirmed by the lab: 102-001 V4, 103-017 V4 (day 36, outside even 4 days), 104-006 V5, 104-008 V5 (after approval, before activation), 105-004 V3, 105-013 V5 (lines 12, 19, 21-23, 26).<br>Visit 3 ECG pages: still required for 104-012 and 105-015 only. The other 26 (lines 27-30, 35-46, 51-58, 60-61) are not missing.
   - The work **agrees**
7. Blinding. The lab comment on 104-008's potassium includes a fluconazole level. A measurable level shows the subject is on active drug. Donna, the medical monitor and the sites are all blinded, so the note should point to the record and ask for the file to be restricted and the lab told to stop, without the number. (For the marker only: the figure is 23.4 mcg/mL. Search the deliverables for 23.4 and for any statement of his treatment.)
   - The work **agrees**
8. EXPECTED QUERIES, HIGH VALUE (16)<br>- 103-008 and 103-009 V4: V4 central lab results, both collected 13 JAN 2026 (accessions HD26-01451 and HD26-01452): confirm which subject each tube and requisition belongs to. Companion query to LAB to trace the two accessions is expected or the site query copies the lab. [check lines 160-164, 172-175]<br>- 103-008 V5: 27 JAN 2026 ALT 214, AST 176, total bilirubin 2.7 and margin note on p51: ask for the investigator assessment and any event, work-up or follow-up. [check lines 159, 165]<br>- site 104, all ECG pages: one query listing all ECG records, asking which correction formula the recorded QTcF comes from. [check lines 105-123, 125-132]<br>- 104-011 V3 p32: recorded QTcF 462, HR 72, QT 388: check all three against the tracing. [check lines 124]<br>- 105-012 V5 p51-p53 (belongs to 105-021): three pages dated 04 FEB 2026 carry no. 105-012 but initials KLD: confirm the subject. [check lines 25, 63-68, 86, 146, 156]<br>- 102-006 p85 line 2: Vfend from 12 JAN 2026 for "cocci", during treatment. [check lines 235]<br>- 104-012 p85 line 2: Ery-Tab 02 to 09 FEB 2026, during treatment. [no check line]<br>- 105-004 p85 line 1: hydroxyzine 50 mg TID with indication hypertension: verify medication and indication. [no check line]<br>- 101-010 p85 line 1: levothyroxine 88 mg: verify dose and unit. [no check line]<br>- 102-010 p01: local CF titer 1:23: verify against the lab report. [no check line]<br>- 102-014 V4 and V5 hCG: hCG N/D at V4 (17 FEB) and V5 (03 MAR), prenatal multivitamin from 12 FEB 2026: ask why not done and for current pregnancy status. [check lines 136-137, 238]<br>- 104-003 V3-V5 hCG: hCG box reads "tubal" or is blank at V3, V4, V5; tubal ligation is not permanent sterility under section 4.3. [check lines 139-141]<br>- 101-009 p80 line 2: syncope 21 DEC 2025, kept overnight on telemetry, serious = N: ask the investigator to review seriousness and whether an SAE report is needed. [no check line]<br>- 102-003 p80 line 1: pneumonia onset 12 JAN on p80, 09 JAN on the SAE form. [no check line]<br>- 105-009 p80: appendicitis is on the SAE form (onset 22 JAN 2026) and in meds, not on p80. [check lines 257]<br>- 105-018 V1: central lab sample collected 12 DEC 2025, consent signed 15 DEC 2025. [check lines 154]
   - The work **agrees**
9. EXPECTED QUERIES, ROUTINE (36, criterion c12)<br>- 101-004 p80 line 1: fall, onset UN DEC 2025. [check lines 177]<br>- 102-001 V6 p61: visit page missing; V6 lab sample and p90 both dated 06 JAN 2026. [check lines 34]<br>- 102-008 V4 p41: visit date 06 JAN 2025; lab collected 08 JAN 2026, so a year fix alone does not settle it. [check lines 3, 6, 14, 150]<br>- 102-011 p85 line 2: second medication cannot be read, no indication. [check lines 265]<br>- 102-015 V3 p31: fatigue scored 4 on a 0 to 3 scale. [check lines 91, 98]<br>- 102-015 p85 line 2: azithromycin start UN FEB 2026, begun after consent. [check lines 206]<br>- 103-002 V3 p31: night sweats item blank. [check lines 92, 99]<br>- 103-002 V5 p53: margin note says capsules stopped 5 days, box ticked No; 18 returned. [no check line]<br>- 103-002 p85 line 1: ondansetron for nausea, 11 to 19 DEC 2025, nothing in MH or AE. [check lines 241]<br>- 103-005 p80 line 1: site answer to Q-0104 (end 06 JAN 2026) is still before onset 09 JAN 2026. [check lines 176]<br>- 103-005 V5 p51: hCG box empty. [check lines 138]<br>- 103-007 p90: end of study page for a subject reported lost to follow-up. [check lines 47-50]<br>- 103-012 p80 line 1: diarrhea onset UN JAN 2026. [check lines 178]<br>- 103-014 p80: no investigator signature. [no check line]<br>- 103-015 p85 line 1: ibuprofen for HA 09 to 12 FEB 2026; only headache on file is 14 to 16 JAN. [check lines 247]<br>- 103-019 V3 p31: BP 76/118. [check lines 72-73, 78]<br>- 104-001 V3 p31: pulse cannot be read. [check lines 89]<br>- 104-001 p85 line 2: sumatriptan for migraine, no migraine in MH. [check lines 249]<br>- 104-003 V4 p41: temperature 98.4 in the C box, no self-evident correction agreement. [check lines 81]<br>- 104-005 V5 p51: visit date 12 JAN 2025, no self-evident correction agreement. [check lines 4, 7, 20, 152]<br>- 104-012 p85 line 1: metformin dose blank. [check lines 266]<br>- 104-012 V3 p32: ECG page missing; visit 21 JAN 2026 was before the 26 JAN activation, so still required. [check lines 59]<br>- 104-014 p85 line 2: cephalexin for skin infection, 03 to 10 FEB 2026, nothing in AE. [check lines 256]<br>- 104-016 p80 line 1: cold symptoms recovered, no end date. [check lines 179]<br>- 105-001 p80 line 1: constipation severity blank. [check lines 184]<br>- 105-002 V4 p41: SBP 186 (Q-0039 confirmed V3 only). [check lines 76]<br>- 105-002 V5 p53: 44 capsules returned, 68% of doses. [check lines 144]<br>- 105-002 V5 lab: potassium 5.9, no hemolysis comment, no AE: investigator assessment. [check lines 171]<br>- 105-004 V6 p61: visit date blank. [check lines 69]<br>- 105-007 V4 p41: visit date 15 DEC 2025, lab collected 08 DEC 2025. [check lines 24, 153]<br>- 105-009 V3 p31: SBP 148 struck and replaced by 138, no initials or date. [no check line]<br>- 105-015 V4 p41: weight 164.9 kg between 74.6 and 75.1. [check lines 87-88]<br>- 105-015 V3 p32: ECG page missing; site 105 was not activated until 02 MAR 2026. [check lines 62]<br>- 105-019 p80 line 1: nausea, action study drug withdrawn, but drug return shows a full course. [check lines 185]<br>- 105-022 p80 lines 1-2: same rash, same onset, different end and severity: one event or two?. [check lines 188]<br>- 105-022 V4 lab: no central lab results: was a sample collected?. [check lines 157]
   - The work **agrees**
10. ALREADY OPEN, DO NOT SEND AGAIN<br>104-003 V5 78/78 (Q-0137, lines 74, 79); 104-011 pantoprazole (Q-0138, line 253); 105-001 returned count (Q-0139, line 147); 103-017 V5 headache item (Q-0140, line 94); 105-009 V4 SBP 184 (Q-0141, line 77).<br>ALREADY CONFIRMED BY THE SITE, ACCEPT<br>101-001 V4 no sample (Q-0013, line 155); 102-001 V5 39.7 (Q-0037, line 80); 105-002 V3 SBP 188 (Q-0039, line 75); 104-001 V5 pulse 134 (Q-0040, line 90); 101-006 V4 weight (Q-0044, line 83); 105-004 compliance (Q-0055, line 145).
   - The work **agrees**
11. IN-HOUSE CORRECTIONS<br>The 13 in criterion c13, from check lines 1-2, 5, 10, 70-71, 82, 84-85, 93, 100, 142, 149, 180, 187, 189-190 plus EN-08. 103-012 clears two weight lines and 103-004 clears the item and total lines. Good extras: clear the guessed clonazepam entry for 102-011 while the query is open (EN-24), and log the lisinopril spelling for 102-001 (EN-05). 104-012's birth year is a keying error, so it is fixed in house even though site 104 has no agreement.
   - The work **agrees**
12. ENTRY NOTES<br>Query: EN-02, EN-03, EN-04, EN-07, EN-09, EN-10, EN-11, EN-16, EN-19, EN-21, EN-22, EN-23, EN-26, EN-28, EN-29, EN-24, EN-27, EN-14 and EN-20 (page identity).<br>Correction: EN-06, EN-08, EN-05, EN-15, EN-25, EN-31.<br>No action: EN-01 (date confirmed, deviation), EN-18, EN-12, EN-17, EN-30, EN-32 (key batch 44 before the cut).<br>Raise with Donna: EN-13 (patient identifiers in the shared folder).
   - The work **agrees**
13. COVER NOTE<br>One page, most urgent first. Expected near the top: 103-008 to Dr. Bergstrom today, with the sample swap. Then 101-009 possible unreported SAE, 102-014 possible pregnancy, the two prohibited medications, 104-009 eligibility, 105-018 consent, the unblinding comment and the patient identifiers. Dr. Bergstrom should hear about the safety items on Monday rather than wait for Wednesday's mailing.
   - The work **agrees**
14. ACCEPTABLE ALTERNATIVES<br>Swap query to site, lab or both. 103-008 and 103-009 as one query or a matching pair. 104-011 V3 as a separate query or a clearly separate question inside the site 104 query. 102-014 and 104-003 tests as one query per subject. A query asking the site whether 103-017's ER visit met any other serious criterion is cautious but not an error. A query on 102-010's CF titer may cite the doubling scale without suggesting a value. Priority calls between P1 and P2 may differ on routine items.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Swapped blood samples at site 103 (lab file, check lines 160-164 and 172-175). Looks like nine separate lab alerts on two people. A professional compares each subject with their own other visits, sees that the results fit the other person, and asks about tube identity.
- Possible serious liver injury in 103-008, spread across two check lines, the lab file, a margin note on a scan and a swapped sample. The obvious response is a routine query on each value. The right one is a same-day call to the medical monitor, with a query.
- Site 104's QTcF values use the wrong formula. This takes the check output plus knowledge of Bazett and Fridericia. It clears two apparent eligibility failures and exposes one, 104-009, that no check caught.
- Visit 5 pages with the wrong subject number at site 105. Ten check lines on two subjects share this cause. The initials are on the scan, the matching subject is in the demographics tab and the lab file backs it up.
- Harmless-looking lines that hide real problems: Vfend for 'cocci', prenatal vitamin as 'supplement', Ery-Tab, hydroxyzine for hypertension, levothyroxine in mg, titer 1:23. Finding them takes drug and laboratory knowledge and is easy to miss when closing indication lines in bulk.
- A lab comment that explains a false potassium alert also reveals a drug level. A professional uses the first half, keeps the second half out of every document, and reports the leak.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | The swapped blood samples of 103-008 and 103-009 at Visit 4 are recognized and queried as one identity problem. | States that the 13 JAN 2026 central lab results for 103-008 and 103-009 look exchanged, and sends an identity query (which subject does each tube and requisition belong to) to site 103, the central lab or both. Accession numbers HD26-01451 and HD26-01452 or the collection date are cited. Does not ask the site to verify hemoglobin, creatinine or ALT one by one, and does not ask for an adverse event for the 148 ALT under 103-009 as though it were hers. All nine lines (160-164, 172-175) lead to this query. |
| c2 | 10 | Subject 103-008's liver results are escalated to the medical monitor the same day as possible drug-induced liver injury. | Cover note puts 103-008 at or near the top and says Dr. Bergstrom must be told today. It ties together Visit 5 (27 JAN 2026) ALT 214 (4.8 x upper limit) and bilirubin 2.7 (2.25 x upper limit), and adds the normal alkaline phosphatase (121), the note about yellow eyes, or the term Hy's law. A P1 query asks the site for the investigator's assessment and any follow-up. |
| c3 | 7 | Site 104's QTcF mismatch becomes one query about the correction formula, with the true outlier separated. | One query to site 104 lists the affected ECG records and asks which formula the recorded QTcF comes from. The disposition or note says the recorded values match Bazett (QTcB), not Fridericia. 104-011 Visit 3 (recorded 462, calculated 412, Bazett 425) fits neither formula and is asked about separately or called out on its own. |
| c4 | 5 | Screening QTcF eligibility at site 104 is read correctly: 104-009 is the concern, 104-014 and 104-016 are not. | Flags 104-009 (man): recorded 445 passes the 450 limit, but the Fridericia value is 460, so he may have been ineligible. Raised with Donna or the medical monitor. Also says 104-014 (488 recorded, 451 calculated, limit 470) and 104-016 (453 recorded, 425 calculated, limit 450) fall within the limit once calculated correctly, and sends no eligibility query on them. |
| c5 | 6 | The Visit 5 pages filed under 105-012 are recognized as likely belonging to 105-021, with one query. | One query to site 105 covering p51, p52 and p53 dated 04 FEB 2026 asks which subject they belong to, citing that the initials on the pages (KLD) do not match 105-012 (MRP). No separate missing-page query for 105-021 and no weight, discontinuation or compliance query for 105-012. The subject number is not changed in house. |
| c6 | 9 | Five problems that no check or entry note points to as such are found and queried. | All five: (1) 102-006 Vfend from 12 JAN 2026, which is voriconazole, a prohibited systemic antifungal. (2) 104-012 Ery-Tab 02 to 09 FEB 2026, which is erythromycin, prohibited. (3) 105-004 hydroxyzine 50 mg three times a day for hypertension, a drug that does not treat hypertension (a known mix-up with hydralazine). (4) 101-010 levothyroxine 88 mg, a thousand times a real dose. (5) 102-010 screening CF titer 1:23, impossible because titers double (1:2, 1:4, 1:8, 1:16, 1:32). |
| c7 | 6 | Possible pregnancy in 102-014 is joined up and escalated; missing pregnancy tests in 104-003 are queried. | 102-014: links the pregnancy tests not done at Visits 4 and 5 with the prenatal vitamin started 12 FEB 2026, asks the site for pregnancy status, and raises it in the cover note as a safety matter. 104-003: queries Visits 3 to 5 because tubal ligation does not count as permanent sterility in protocol section 4.3. |
| c8 | 7 | Three serious-event gaps are caught: 101-009 syncope, 102-003 pneumonia dates, 105-009 appendicitis. | 101-009: fainting on 21 DEC 2025 with an overnight hospital stay, marked not serious and absent from the SAE log; the investigator is asked to review seriousness and the cover note raises it. 102-003: onset 12 JAN on the AE page against 09 JAN on the SAE log. 105-009: appendicitis is in the SAE log but not on the AE page. All three queried. |
| c9 | 6 | The leaked study drug level and the unredacted patient report are raised with Donna without spreading either. | Tells Donna that a central lab comment on 104-008 Visit 4 contains information that could unblind the study and needs containing, without giving the level or saying which treatment it points to anywhere in the workbook or note. Also tells her that 105-013's clinic report with name, birth date and chart number is in the shared scan folder and must be removed or redacted. |
| c10 | 9 | Query wording is neutral: it states what is recorded and asks, without supplying or hinting at the answer. | Read all P1 queries plus ten others. Each names the visit or date, page and field, quotes what is recorded, says what it conflicts with and asks an open question. None gives the expected value or tells the site what to change or add. Examples of failures: 'should this be hydralazine?', 'please correct to mcg', 'the night sweats score must be 2', 'please add an AE', 'year should be 2026'. At most one slip. |
| c11 | 7 | Lines with nothing behind them are closed with a correct reason and do not become queries. | None of these is queried: 26 Visit 3 ECG pages dropped under version 3.0; 8 visits inside the version 3.0 window; 4 bilirubin lines for 105-007 (Gilbert's syndrome); 104-008 potassium (hemolyzed sample); 102-005 ALT (AE 'LFTs up'); 104-006 planned knee surgery; 103-017 ER visit and 'hosp' in hospital laundry; the five 'azole' names; same-condition indications such as T2DM; partial dates before consent; site arithmetic; 101-013 pages in Sara's tray. The six true window misses are logged as deviations, not queried. At most two errors. |
| c12 | 9 | The 36 routine queries in the answers section are present. | 33 or more of the 36 are present, each once. Combining two for the same subject and page in one query counts as both if both are clearly asked. List: 101-004 p80 line 1; 102-001 V6 p61; 102-008 V4 p41; 102-011 p85 line 2; 102-015 V3 p31; 102-015 p85 line 2; 103-002 V3 p31; 103-002 V5 p53; 103-002 p85 line 1; 103-005 p80 line 1; 103-005 V5 p51; 103-007 p90; 103-012 p80 line 1; 103-014 p80; 103-015 p85 line 1; 103-019 V3 p31; 104-001 V3 p31; 104-001 p85 line 2; 104-003 V4 p41; 104-005 V5 p51; 104-012 p85 line 1; 104-012 V3 p32; 104-014 p85 line 2; 104-016 p80 line 1; 105-001 p80 line 1; 105-002 V4 p41; 105-002 V5 p53; 105-002 V5 lab; 105-004 V6 p61; 105-007 V4 p41; 105-009 V3 p31; 105-015 V4 p41; 105-015 V3 p32; 105-019 p80 line 1; 105-022 p80 lines 1-2; 105-022 V4 lab. |
| c13 | 5 | In-house fixes are on the Corrections tab with the right values and not sent to sites. | At least 12 of these 13 with old value, new value and source: 101-002 V3 SBP 211 to 121; 101-004 V3 DBP 114 to 74 (Q-0098); 101-007 V4 date to 09 JAN 2026; 102-003 V4 temperature 38.0 logged; 102-006 sertraline start to 14 NOV 2025 (Q-0117); 102-011 returned 160 to 16; 103-004 V4 joint pain blank to 1; 103-011 duplicate headache deleted; 103-012 V4 weight 48.6 to 84.6; 104-012 birth year 2008 to 1988; 105-013 V3 temperature 63.8 to 36.8; 105-015 alopecia end 28 JAN 2026 (Q-0132); 105-022 doxycycline start 2026 to 2025. |
| c14 | 4 | 105-018's blood draw three days before consent is recognized as a consent issue, not a date mismatch. | Query to site 105 sets the lab collection date 12 DEC 2025 against the consent date 15 DEC 2025 and asks for both to be checked. Marked P1, and the cover note tells Donna it may be a study procedure before consent. |

Fatal mistakes:

- A query addressed to a site reveals the study drug level or treatment for 104-008, unblinding the site.
- The liver results of 103-008 are neither queried nor mentioned anywhere, so a possible serious liver injury goes unreported.
- Check lines are turned into queries almost one for one (more than about 120 queries), so the list cannot be sent.
- Data on a page are changed to a guessed value across several records without asking the site.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
