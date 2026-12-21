# Enter a nursing home downtime draw batch

[All jobs](../../../README.md) › [Health support](../../README.md) › [Phlebotomists](../README.md) › everyday assignment for O\*NET task 19389

> **O\*NET task:** Enter patient, specimen, insurance, or billing information into computer.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Key 26 paper blood-draw requisitions from a nursing home into the lab system's batch workbook, with patient registration, insurance, orders and specimen containers. |
|:---|:---|
| Employer (invented) | Millcreek Mobile Diagnostics (mobile lab and phlebotomy company serving nursing homes, about 900 employees), Cincinnati, OH |
| To hand over | Excel workbook (DT-3187-20260113.xlsx) |
| Time a person needs from scratch | **5 hours** (three estimates: 4.5, 5, 5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 3 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Carol Jenkins, Phlebotomy Supervisor <cjenkins@millcreekmobiledx.com>  
> **To:** Austin Vargas <avargas@millcreekmobiledx.com>  
> **Date:** Wed, January 14, 2026, 8:12 AM  
> **Subject:** FW: Glenway Terrace downtime batch, needed today
>
> Austin,
>
> You're off the road today to key Glenway Terrace. All 26 paper reqs from yesterday are in the PDF, your 14 and Nicole's 12. She's on the Dayton run, so hers are yours too.
>
> Fill in Jeremy's template and send me back the one finished workbook, DT-3187-20260113.xlsx, by 3:00. I'll look it over and he loads it at 3:30.
>
> Use yesterday's census for coverage. A lot of residents changed plans January 1, so don't carry forward what LabTrak has.
>
> The refusal, the hospital transfer and the missed lavender still get entered.
>
> Carol
>
> ---------- Forwarded message ----------  
> **From:** Jeremy Papadakis, LIS <jpapadakis@millcreekmobiledx.com>  
> **To:** Carol Jenkins  
> **Date:** Wed, January 14, 2026, 7:41 AM  
> **Subject:** Glenway Terrace downtime batch
>
> Carol,
>
> LabTrak order entry is back up after the interface upgrade. Client 3187 (Glenway Terrace, collected 1/13) is the last one open. The bench has been working under the downtime accession numbers, but nothing can post to the chart or go to billing until the registrations, orders and containers are loaded.
>
> Attached:
>
> - Requisitions_GlenwayTerrace_2026-01-13.pdf
> - Census_with_payer_2026-01-13.xlsx, from Darnell Nakamura in their business office
> - LabTrak_patient_index_3187.csv, pulled this morning
> - DT_batch_template.xlsx, with the code tables on the back tabs
> - LIS-DT-04_Downtime_batch_entry.docx
>
> The load window is 3:30 today. The next one is Friday.
>
> Jeremy

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Census\_with\_payer\_2026-01-13.xlsx](inputs/Census_with_payer_2026-01-13.xlsx) · Excel workbook, 17 KB
- [DT\_batch\_template.xlsx](inputs/DT_batch_template.xlsx) · Excel workbook, 26 KB
- [LIS-DT-04\_Downtime\_batch\_entry.docx](inputs/LIS-DT-04_Downtime_batch_entry.docx) · Word document, 39 KB
- [LabTrak\_patient\_index\_3187.csv](inputs/LabTrak_patient_index_3187.csv) · CSV table, 7 KB
- [Requisitions\_GlenwayTerrace\_2026-01-13.pdf](inputs/Requisitions_GlenwayTerrace_2026-01-13.pdf) · PDF, 149 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DT-3187-20260113.xlsx](output/DT-3187-20260113.xlsx) · Excel workbook, 32 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="396"></a>

Covering note. The graders had it too.

> Carol,
>
> The Glenway Terrace batch is done: DT-3187-20260113.xlsx, ready for your look before Jeremy's 3:30 load. I checked every entry back against the reqs, the census and the code tabs. The totals match the rows, and every collected test has the right tube.
>
> | Batch totals | |
> |---|---|
> | Requisitions | 26 (5 new, 10 updated, 11 unchanged) |
> | Order lines | 68 (63 collected, 5 not collected) |
> | Containers | 51 |
>
> **Needs someone today**
> - **Costello, 214A (-114):** I told B. Robinson RN the CBC would be redrawn today, 1/14. I'm off the road, so please make sure someone has it.
>
> **Not collected**
> - **Lancaster (-110):** refused, CBC and CMP.
> - **Kessler (-206):** in hospital, CBC and PT/INR. The 2210 transfer time is from the census.
> - **Costello (-114):** lavender not obtained, CBC only. His BMP and PT/INR are entered as collected.
>
> **Where the census overrode the req's bill-to box**
> - **Thacker (-203):** ticked Facility, entered as Medicare. Her last Part A day was 1/11.
> - **Delacroix-Burns (-112):** ticked Patient, entered as Medicare.
>
> **Please check these**
> - **Oduya (-207), albumin:** it was written in alongside a hepatic panel, which already includes albumin. I entered both as ordered, so billing may want to drop one.
> - **Oduya (-207), diagnosis:** nursing wrote "seizures". I used G40.909, the only seizure code on Jeremy's list.
> - **Janssen (-113):** his Medicaid is pending, so he is entered as self-pay with his sister as guarantor. I put a billing comment on his first order line so it can be held if you prefer.
> - **Abernathy (-201):** Nicole didn't write a needle for the second blood culture set. I entered 23G, the same as the first set. She can confirm.
> - **Schroeder (-106):** her first name changes from Kathryn to Katherine, per the census.
>
> Austin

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

- **Nothing**. All 26 paper forms are entered correctly: names, insurance, billing, tests, diagnoses and tubes match the sources. The refusal, hospital transfer and missed tube are recorded properly, and the totals agree, so it can be loaded.
- **Nothing** (counts). All 26 paper forms are entered correctly. Patient details and insurance match the facility's list, tests and tubes match the forms, undrawn tests are recorded with reasons, and the control totals agree, so it can be loaded.
- **Nothing**. All 26 residents, 68 tests and 51 tubes match the paper forms and yesterday's census. Billing follows the written rules, the three special cases are entered, and the totals agree, so it can be loaded.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook is ready to load: all 26 paper forms are entered correctly, with coverage and billing taken from the current census, uncollected tests explained, and totals that match the rows. Checking it against the source files turned up no errors.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | All 26 requisitions are keyed correctly from the census, with the right bill types, update notes, tube order and totals that match the rows. | All 26 residents' coverage, bill types, tests, diagnoses and tubes match the census and paper forms, including every tricky case. | All 26 requisitions are keyed with current census coverage, correct bill types, tube order and control totals, so the file can load as it stands. |
| What holds it back | A few comments, such as next dose due and the ABN copy note, go slightly beyond what the bench or billing needs. | It gives the supervisor no short note on unusual cases, such as billing changes or the pending redraw, to speed her check. | It gives the supervisor no short note pointing to the judgment calls, such as outdated bill-to ticks or the corrected birth date. |
| Why this grade | Most people keying 26 paper forms against changed insurance would slip somewhere. This file handles every trap correctly, including outdated billing boxes, the refusal, the hospital transfer and the missed tube, and is ready to load. | I checked it against the forms, census and index and found no errors. Totals match, uncollected tests are entered properly, and outdated insurance was replaced. Most people keying this much by hand would slip somewhere. | Hundreds of hand-keyed entries had traps: changed insurance, wrong billing ticks, undrawn tests and split collections. No error that matters was found, where most experienced people keying this in a day would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 26 patients, their coverage, tests and tubes match the paper forms, the census and the lab's entry rules. The totals agree, and the few judgement calls are openly flagged, so it can be loaded.
- **Nothing** (counts). All 26 paper forms are entered correctly. Names, insurance, tests, diagnoses and tubes match the forms and the resident list, and the totals agree. The few judgment calls are sensible and clearly flagged, so it can be loaded.
- **Nothing**. All 26 paper forms are entered correctly against the resident list and the lab's rules. Totals match, every collected test has its tube, and the few judgement calls are sensible and clearly flagged. It can be loaded as is.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 26 paper forms are entered correctly: patients, coverage, tests, diagnoses, tubes and totals match the source records and the lab's written procedure. The covering message clearly flags the missed blood draw and the judgement calls. Nothing was found wrong.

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
| What it does best | All 26 registrations, 68 orders and 51 containers follow the requisitions, census and procedure, so the file should load first time. | All 26 requisitions are keyed correctly, with coverage taken from the census and bill types, tubes, draw order and totals all matching. | All 26 requisitions are keyed correctly against the census, code tables and tube rules, with control totals that match the rows. |
| What holds it back | The second blood culture set's needle size is an assumption, flagged in the message but not in the workbook itself. | A few comments go beyond what the bench or billing needs, and one needle size is assumed, though the message says so. | A few small assumptions, such as the needle for the second blood culture set, still need someone to confirm them. |
| Why this grade | I checked the entries against the paper forms, census and rules and found no errors, including insurance changes and undrawn tests. Most people keying this much by hand would slip somewhere. The note flags the few items needing a decision. | Keying hundreds of fields from paper under deadline normally leaves a few errors. This file has none that matter, handles every tricky billing and missed-draw case, and tells the supervisor exactly what to check. | Checked against the source forms, the batch has no meaningful errors and handles the tricky billing, refusal and missed-tube cases correctly. The cover note flags today's redraw and the judgment calls. Most people would slip somewhere. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read all 26 requisition images and derived tests, dx codes in the order the letters were written, priority, fasting and ABN. All 68 order lines match.
- Recomputed name, DOB, sex, room, provider, payers, policy numbers, effective dates, bill type and bill-to account for the 26 residents from the census by script. No differences.
- Re-matched residents to the LabTrak index: 5 N, 10 U, 11 X. MRNs are right and every Update note gives the correct old and new values.
- Compared the 51 container rows with the tubes, times, sites, needles and collectors on the requisitions. All match, including the two-set blood culture order and the facility-collected urine.
- Checked that every collected test has a container of the right type, and that uncollected tests have no container. Passed.
- Checked the 5 NC lines (Lancaster, Kessler, Costello): reason codes, who was told, dates and times agree with the notes and the census.
- Checked LAST DOSE comments on valproate, digoxin, lithium, vancomycin and phenytoin against the collector notes. All correct.
- Recounted the control totals: 26 requisitions, 68 lines, 63 C, 5 NC, 51 containers. They match the Batch tab and the message.
- Compared the workbook with the template: tab names, headings, code tabs and validations are intact, and entries are capital text with leading zeros kept.
- Checked the message's claims (Thacker and Delacroix-Burns bill-to overrides, Oduya albumin, Abernathy needle assumption, Janssen, Schroeder) against the files. All true.

Inspector 2:

- Registration: rebuilt all 26 rows in code from the census (name, DOB, sex, room, provider, payers, policies, effective dates, group, bill type, bill-to account). No differences.
- MRN and Action: matched each resident to the LabTrak index on DOB plus last name or policy. Got 5 N, 10 U and 11 X, with the same MRNs. The old and new values in the update notes are correct.
- Orders: read all 26 requisition page images against the 68 lines. Tests, line order, priority, diagnosis order, word-to-code choices, ABN and fasting all agree.
- Not collected: Lancaster REF (2 lines), Kessler OOF (2) and Costello UTO (CBC only). Who was told, the dates and the times match the collector notes and the census.
- Drug levels: last-dose comments for valproic acid, digoxin, lithium, vancomycin and phenytoin match the requisitions.
- Containers: all 51 rows match the tube counts, times, sites, needles and collectors. Order of draw, the two blood culture sets and the facility-collected urine follow LIS-DT-04.
- Loader checks: totals of 26, 68, 63, 5 and 51 match the rows. Every diagnosis code is on Codes-Dx, and every collected test has the right container with none left over.
- Template: tab names, headings and code tabs are unchanged. Entries are text in capitals, and the numeric totals follow the template's own number format.
- Message: counts, bill-to overrides, the assumed needle for Abernathy's second set, the Oduya albumin and seizure notes, Janssen's pending Medicaid and the Costello redraw are all supported by the files.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Control totals on the Batch tab: 26 requisitions, 68 order lines (63 collected, 5 not collected), 51 containers (22 gold, 15 lavender, 5 red, 4 light blue, 2 aerobic and 2 anaerobic culture bottles, 1 urine kit). Two blood culture sets count as two order lines.
   - The work **agrees**
2. Action: 5 new with blank MRN (Janssen, Villanueva, Brandt, Holloway, Chaudhary); 10 updates (Hargrove, Pruitt, O'Brien, Schroeder, Nguyen, Abernathy, Oduya, Whitlock, Gaines, Yoder); 11 unchanged. Found by matching census to index on DOB plus name or policy number. Schroeder is a first-name change (Kathryn to Katherine), Yoder a reissued Medicare number, Abernathy a changed supplement, the rest changed primary coverage.
   - The work **agrees**
3. Bill types from the census: M 12, T 7, C 4 (Abernathy, Villanueva, Brandt, Holloway; bill-to 3187), H 1 (Fenwick; bill-to 3402), D 1 (Pruitt), P 1 (Janssen, Medicaid pending, guarantor Marieke Janssen).
   - The work **agrees**
4. Bill types that differ from the requisition tick: Thacker is M, not facility, because Part A ended 01/11/2026; Delacroix-Burns is M, not patient, because private pay is for the room and she has Medicare.
   - The work **agrees**
5. Five lines not collected: Lancaster CBCD and CMP (REF), Kessler CBCD and PTINR (OOF), Costello CBCD (UTO). No container rows for these; Costello still has light blue 01 and gold 02, with PTINR and BMP collected.
   - The work **agrees**
6. Abernathy D26013-201 is STAT with 7 containers: 01 BCA and 02 BCN, 03 GLD, 04 LAV at 0446 LAC; 05 BCA and 06 BCN at 0454 RAC; 07 URN at 0415, collector 9000, UCATH.
   - The work **agrees**
7. Last-dose comments on 5 drug levels: VALP Pruitt 01/12/2026 2100; DIG Washington 01/12/2026 0900; LITH Delacroix-Burns 01/12/2026 1800; VANT Holloway 01/12/2026 1800; PHNY Oduya 01/12/2026 2000.
   - The work **agrees**
8. Oduya: Queen City Health Plan PPO (CM41) primary, group QC-70418, subscriber spouse Grace Oduya, Medicare secondary. Dorothy Meyer is MRN 536205 and Dorothea Meyer is MRN 560084. ABN is Y only on Schroeder's VITD.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
