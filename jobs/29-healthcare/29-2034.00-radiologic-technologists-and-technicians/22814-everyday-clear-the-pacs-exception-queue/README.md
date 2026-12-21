# Clear the PACS exception queue

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Radiologic Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 22814

> **O\*NET task:** Operate digital picture archiving communications systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Match 35 x-ray and ultrasound studies stuck in a reading group's PACS to the right orders and complete the form that corrects them. |
|:---|:---|
| Employer (invented) | Alum Creek Mobile X-Ray, LLC, Columbus, OH |
| To hand over | Completed study correction form (Excel workbook) |
| Time a person needs from scratch | **4 hours** (three estimates: 4, 4, 4.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; Muse Ember: nothing; GPT-6.2 Sol: 2 minutes |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Lorraine Ruiz, PACS Coordinator, Flint Ridge Radiology Associates  
> **To:** Pedro Henderson, Alum Creek Mobile X-Ray <phenderson@alumcreekmobilexray.com>  
> **Date:** Monday, March 16, 2026, 9:12 AM  
> **Subject:** 35 ACM studies in our exception queue, service dates 3/9 to 3/15
>
> Hi Pedro,
>
> We have 35 of your studies from last week that didn't match an order when they came into our PACS. It's a bigger pile than usual. None of them can go to a radiologist for a final report until the headers are fixed. The STATs got verbal reads at the time, but they still need signed reports like the rest.
>
> Please fill in the attached correction form so every study on the export is dealt with: what to do with it, which order it belongs to, and the correct patient and exam details. We key our changes straight from your form, so it has to be complete and exact. The guide covers the action codes and how we need each column filled in.
>
> Attached from me:
>
> - FRRA_exception_queue_ACM_20260316.csv (the queue export, one row per series)
> - FRRA_study_correction_form.xlsx (blank form)
> - FRRA_correction_form_guide.pdf
>
> Crystal in your office said she has put these in the same folder for you:
>
> - ACM_orders_20260309-20260315.xlsx (your order export, run this morning)
> - ACM_run_sheets_20260309-20260315.pdf (the techs' run sheets for the week)
>
> Send me back the one completed form as an Excel file, named ACM_corrections_20260309-20260315.xlsx, by noon tomorrow, Tuesday the 17th. I'll apply everything that afternoon and the radiologists will start on the STATs first.
>
> Thanks,
>
> Lorraine Ruiz  
> PACS Coordinator  
> Flint Ridge Radiology Associates

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ACM\_orders\_20260309-20260315.xlsx](inputs/ACM_orders_20260309-20260315.xlsx) · Excel workbook, 34 KB
- [ACM\_run\_sheets\_20260309-20260315.pdf](inputs/ACM_run_sheets_20260309-20260315.pdf) · PDF, 55 KB
- [FRRA\_correction\_form\_guide.pdf](inputs/FRRA_correction_form_guide.pdf) · PDF, 4 KB
- [FRRA\_exception\_queue\_ACM\_20260316.csv](inputs/FRRA_exception_queue_ACM_20260316.csv) · CSV table, 14 KB
- [FRRA\_study\_correction\_form.xlsx](inputs/FRRA_study_correction_form.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ACM\_corrections\_20260309-20260315.xlsx](output/ACM_corrections_20260309-20260315.xlsx) · Excel workbook, 13 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Lorraine,
>
> The completed form is attached, with all 35 studies and 106 images accounted for on 39 lines. The corrected studies cover all 34 of our orders from last week that still show a pending report. "Prepared by" and "Date prepared" are blank for Pedro to fill in before you apply it.
>
> | Action | Queue studies | Lines |
> |---|---|---|
> | UPDATE | 23 | 23 |
> | SPLIT | 4 | 8 |
> | MERGE | 4 (two pairs) | 4 |
> | HOLD | 1 | 1 |
> | DELETE | 3 | 3 |
>
> **STATs.** These are lines 1 to 7: EX4420 (two orders), EX4423, EX4447, EX4449 and EX4450 (two orders). EX4423 came in as STAT^STAT and is Clifford Vanhoose.
>
> **Wrong patient (Y), for your radiologists to check**
> - **EX4428 and EX4430:** the headers are swapped. The right foot is Lucille Corcoran and the chest is Bernice Whitacre.
> - **EX4437:** the header says Robert L. Miller, but this is Robert E. Miller at Groveport. Robert L.'s own chest was read on 3/10.
> - **EX4440, series 2:** this is Josephine Purcell, shot in Maxine Delaney's exam. Series 1 is Delaney's.
>
> **Please note**
> - **EX4439, Fenstermaker left ankle (HOLD):** the lateral didn't arrive. The run sheet says it was taken, so it still has to be resent from our DR1 unit.
> - **EX4433, Sturgill chest (DELETE):** this is a second copy of ACM2601930, which is already final. The first send hung on wifi, so please check that the copy you read has both the AP and the lateral before you delete this one.
> - **EX4445, Rinehart shoulder:** the side changes from right to left. The order and run sheet both say left, and the tech noted an L marker on the films. I haven't seen the images, so please have the radiologist confirm the marker.
>
> **How I filled in some columns**
> - Study Date and Time are filled in on four studies only. EX4421 and EX4423 came from DR3, whose clock ran an hour slow on 3/9 and 3/10. EX4427 and EX4429 came from DR2 after its clock reset to 2020. The times are from the run sheets.
> - On the DELETE lines I left Priority blank, along with the patient, accession and exam columns.
>
> The file is `/work/output/ACM_corrections_20260309-20260315.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 35 studies and 106 images are dealt with, and patient and exam details match the orders and the technicians' run sheets. The blank name and date boxes change nothing the records office will enter.
- **Nothing** (counts). All 35 studies and 106 images are dealt with, and the patient and exam details match the orders and run sheets. The blank name and date boxes change nothing, since the sender is known from the email.
- **Nothing**. All 35 studies and 106 images are dealt with, and every patient and exam detail matches the orders and run sheets. The blank name and date boxes at the top change nothing the recipient does.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The "Prepared by" and "Date prepared" boxes at the top of the form are blank. The request was for a complete form, so they should carry the sender's name and the date. No patient correction is affected. *(missing)*

The verdict: All 35 studies and 106 images are matched to the right order, patient and exam, including the swapped, split and wrong-clock cases, so the corrections can be keyed as written. The only gap is the blank preparer name and date at the top.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | better | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | All 35 studies and 106 images are matched to the right order, with every patient and exam detail agreeing exactly with the order export. | Every one of the 35 studies is matched to the right order, including swapped patients, slow clocks, split exams and the missing ankle view. | All 35 studies and 106 images are matched to the right order, including swapped headers, wrong patients, slow clocks and split exams. |
| What holds it back | The "Prepared by" and "Date prepared" boxes at the top of the form were left blank. | The "Prepared by" and "Date prepared" boxes at the top of the form were left blank. | The "Prepared by" and "Date prepared" boxes at the top of the form were left blank. |
| Why this grade | The coordinator can key straight from this form. It catches the swapped patients, slow clocks, wrong Robert Miller and missing ankle view, where most people would slip at least once. Only the name and date boxes are blank. | I checked all 39 lines against the orders, run sheets and guide and found no wrong patient, exam, side or time. Most people would slip somewhere in this pile. Only the name and date boxes are empty. | Every correction can be keyed straight in, the guide's rules are followed, and the hard cases are caught with short, checkable reasons. Most technologists would slip on at least one line. Only two header boxes are blank. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 35 studies and 106 images are dealt with, and patient and exam details match the orders and run sheets. The form follows the guide and flags wrong-patient cases. Only Pedro's name and date are blank.
- **Nothing** (counts). All 35 studies and 106 images are dealt with, and the patient, order and exam details match the order export and run sheets. Only the preparer's name and date are blank, which Pedro fills in when sending.
- **Nothing**. All 35 studies and 106 images are covered, and every patient and exam detail matches the orders and run sheets. The name and date boxes are left for the sender to sign, which takes seconds.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The form deals correctly with all 35 studies and 106 images, matching each patient exam to the right order and catching the swapped patients, clock errors and missing view. Nothing in it is wrong; only the preparer's name and date are left to fill in.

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
| What it does best | Every one of the 35 studies is matched to the right order, with patient details, images and exam names agreeing exactly with the source files. | Every one of the 35 studies gets the right action, order and patient details, including the swapped headers, mixed-up patients and wrong clocks. | Every one of the 35 studies is matched to the right order, with patient and exam details exactly as the order export shows them. |
| What holds it back | "Prepared by" and the date are left blank, and some Basis notes run longer than the few words the guide asks for. | The "Prepared by" and "Date prepared" boxes are left blank, so Pedro must finish them before the form is complete. | "Prepared by" and the date are left blank, so Pedro must complete them before the form is final. |
| Why this grade | All 39 lines checked out against the orders, run sheets and queue, including swapped patients, wrong clocks and a missing view. Most professionals would slip on at least one. The message flags what needs a second look. | The form can be keyed straight in: patients, orders, times and totals match the records and follow the guide. Most working professionals would slip on at least one of the many traps. Only the sign-off boxes are unfilled. | I checked every line against the orders, run sheets and guide and found no errors. It catches swapped patients, wrong clocks and a missing view, and the totals balance. Most people would slip somewhere across 39 lines. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Export rebuilt from the CSV: 35 studies, 65 series, 106 images. The form's four totals match (35/35, 106/106).
- Every series on the export appears on exactly one form line, and the image count on each of the 39 lines matches the export.
- Accession, patient ID, name, DOB, sex, exam description and priority on all 36 non-DELETE lines were compared by code with the order export: no differences.
- The accessions used are exactly the 34 orders still showing a pending report, as the message claims.
- The Lat column agrees with the side in the order description on every sided exam and is blank elsewhere.
- Study date and time: only EX4421, EX4423, EX4427 and EX4429 have a wrong date or are more than 15 minutes off. All four are filled in with the run sheet times; the rest are correctly blank.
- Run sheet notes traced for the split, merge, hold, swap and delete studies (Stambaugh, Hildebrand, Oyler, Delaney/Purcell, Dillinger, Brandt, Fenstermaker, Corcoran/Whitacre, Sturgill, QC, wifi test): all actions are supported.
- Wrong Patient is Y on EX4428, EX4430, EX4437 and EX4440 series 2 only. These are the only headers naming a different real patient. The mistyped IDs 231487 and 2033673 match no one in the order export.
- Merge Into: the study taken first stays, EX4425 points to EX4424 and EX4436 points to EX4435. Correct.
- Line order: STAT first, then routine oldest to newest, splits and merges kept together, DELETE last. Follows the guide.
- DELETE lines leave the patient, accession and exam columns blank, and EX4433 gives the already-read accession ACM2601930 (final 3/11 1137) in Basis. Correct.
- The message's action counts (23 UPDATE, 4 SPLIT on 8 lines, 4 MERGE, 1 HOLD, 3 DELETE) match the form. The blank Prepared by and Date prepared fields are disclosed.
- The form's template headings and dropdowns are intact, the file name is as requested, and IDs, dates and times are stored as text so no digits are lost.

Inspector 2:

- Queue coverage: all 35 studies and 106 images on the export are on the form; every series is on exactly one line and the image count on every line matches
- Accession, patient ID, name, DOB, sex, exam description, priority and side on all 36 non-DELETE lines match the order export exactly
- The accessions used are exactly the 34 orders with report status Pending; only the two merged pairs repeat an accession
- Matching traced to the run sheets: swapped headers (EX4428/4430, EX4451/4452), Robert E. vs Robert L. Miller, Delaney/Purcell, Hostetler wrist vs hand, Pennington follow-up, and the STAT and TEMP placeholders all hold up
- Actions checked against the guide: UPDATE 23, SPLIT 4 studies on 8 lines, MERGE 4, HOLD 1, DELETE 3; Merge Into points to the study taken first in both pairs
- Study Date/Time: only EX4421, EX4423, EX4427 and EX4429 have a wrong date or a time more than 15 minutes off; the values entered match the run sheets
- Wrong Patient: Y only on EX4428, EX4430, EX4437 and EX4440 series 2, as the guide's rule requires
- Line order: STAT first, then routine from oldest to newest, splits and merges together, DELETE lines last; correct
- EX4433: ACM2601930 is final 3/11 11:37, and that accession is given in Basis; patient, accession and exam columns are blank on all DELETE lines
- File name, form layout, dropdowns and the four totals are intact; the counts and statements in the message agree with the form and the source files, and the blank Prepared by and Date fields are disclosed

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

One of them had the list of confirmed mistakes from the first grading and did not see the covering note:

- **GPT-6.2 Sol (OpenAI): 2 minutes**. All 35 studies and 106 images are accounted for, and no correction rows need changing. The sender’s name and preparation date are needed to complete the record before it is sent to PACS.
  - Enter Pedro Henderson and the actual preparation date in the two blank boxes at the top of the form. (2 minutes)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. All 35 studies and 106 images are covered; patients, orders, exams, sides, actions, split/merge series and totals all match the queue, orders and run sheets, and the four corrected dates and times are right. Nothing needs changing.
- **Muse Ember (Meta): nothing**. All 35 queue studies, 106 images and 34 pending orders are correctly accounted for with exact order details, actions, dates and ordering. The blank Prepared by/Date is flagged in the message and does not affect applying the corrections.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Totals: 35 queue studies and 106 images on the export, all addressed on 39 lines: 23 UPDATE, 8 SPLIT lines (4 studies), 4 MERGE lines (2 orders), 1 HOLD, 3 DELETE. The corrected lines use 34 different accessions, exactly the 34 orders whose Report Status is Pending.
   - The work **agrees**
2. SPLIT: EX4420 Stambaugh series 1 to ACM2601872 (chest), 2,3 to ACM2601873 (hip with pelvis). EX4440 series 1 to Delaney ACM2601961, series 2 to roommate Purcell ACM2601944. EX4446 Oyler series 1-3 to ACM2601976 (right knee, 3 images), 4-6 to ACM2601977 (left knee, 4 images). EX4450 Hildebrand series 1,2 to ACM2602025 (hip), 3,4 to ACM2602026 (femur).
   - The work **agrees**
3. MERGE: EX4424 and EX4425 (Dillinger, ribs plus chest are one exam) to ACM2601882, EX4425 into EX4424. EX4435 and EX4436 (Brandt, lumbar AP and lateral after reboot) to ACM2601955, EX4436 into EX4435. Not split: EX4443 Nussbaum acute abdominal series with chest is one order, ACM2601992; EX4447 Schaffer pelvis plus hip lateral is one hip order, ACM2602019.
   - The work **agrees**
4. DELETE: EX4418 (weekly detector QC, 3 images), EX4434 (wifi test shot, 1 image), EX4433 (second copy of Sturgill chest, already read as ACM2601930). HOLD: EX4439 Fenstermaker left ankle ACM2601956, lateral missing: run sheet shows 3 images, 2 received.
   - The work **agrees**
5. Wrong Patient = Y on exactly four lines: EX4428 foot images are Corcoran ACM2601915 (header says Whitacre); EX4430 chest is Whitacre ACM2601931 (header says Corcoran); EX4437 is Robert E Miller, ID 236844, ACM2601950 (header says Robert L Miller); EX4440 series 2 is Purcell (header says Delaney).
   - The work **agrees**
6. Study date and time corrected on exactly four studies: EX4421 Ruckman 20260309 0953 and EX4423 Vanhoose 20260310 0928 (unit DR3 clock one hour slow Monday and Tuesday); EX4427 Applegate 20260311 0925 and EX4429 Lindquist 20260311 0938 (unit DR2 clock reset to 2020-01-01).
   - The work **agrees**
7. Placeholder and reused headers: EX4423 STAT^STAT is Vanhoose ACM2601907 (clock plus one hour, only STAT chest on DR3 that day); EX4448 TEMP^1 is Tennant ACM2602016; EX4432 Pennington moves from Monday's already reported accession ACM2601838 to ACM2601921; EX4438 Hostetler wrist is the late-entered order ACM2602011; EX4451 and EX4452 McCandlish have crossed accessions: chest is ACM2602021, abdomen is ACM2602022.
   - The work **agrees**
8. Line order: seven STAT lines first (EX4420 two lines, EX4423, EX4447, EX4449, EX4450 two lines), then routine from oldest exam to newest, with the three DELETE lines last.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
