# Clear a weekend's PACS downtime exceptions

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Radiologic Technologists and Technicians](../README.md) › demanding assignment for O\*NET task 22814

> **O\*NET task:** Operate digital picture archiving communications systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Put 98 imaging studies from a weekend worklist outage onto the right patients and orders, and plan the fixes before Monday surgery. |
|:---|:---|
| Employer (invented) | Walnut Hollow Orthopaedics & Spine, Des Moines, IA |
| To hand over | Excel correction worksheet and a Word memo of up to two pages |
| Time a person needs from scratch | **9.5 hours** (three estimates: 9, 9.5, 10) |
| Left for a person after the AI | **17 minutes**, so 97% of a person's time is saved (three judges: 12 minutes, 17 minutes, 22 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Lead Technologist, PACS  
> **From:** Barbara Palmer, Imaging Director  
> **Date:** Sunday, December 6, 2026  
> **Subject:** Weekend downtime cleanup
>
> The worklist feed from the EHR was down from 15:52 Friday until 09:20 this morning. The techs typed patients in by hand on all five units and kept the paper logs. PACS stayed up. We have 98 studies from that stretch, and 63 of them are sitting in the exception queue.
>
> By tonight I need two things from you.
>
> **1. A correction worksheet (.xlsx).** Noah Rios will key from it, so he should be able to work straight down the page without calling you. List all 98 studies. For each one give the patient and accession number it belongs to, the IM-214 action or actions, the value now and the value it should be, and the name of anyone who has to confirm something first. If part of a study is handled differently, give it its own line. Account for every order from the window that has no images.
>
> Put the rows in the order Noah should work them and show a running clock using the IM-214 times. He starts at 05:30 Monday and is the only person with correction rights until Kathryn Payne comes in at 08:00. The first case in the surgery center is at 07:15.
>
> **2. A memo to me (.docx, two pages at most).** Tell me who has to be called tonight, what each of them needs to know, and what we are asking them to do. I will make the calls myself. Then tell me what will not be finished by 08:00 Monday and why it can wait. If something on Monday's schedule has to change because of this, say so plainly and give me the times.
>
> Everything I have is attached: the PACS study and series exports, the EHR orders, the patient index extract, the downtime logs, Noah's marker check from this morning, the outbound and report status log, the Prairie Arc reports, the OR schedule, the device list, an email from Kneeline, and IM-214.
>
> If the files do not settle a question, tell me that and tell me who can answer it.
>
> Barbara

Files that came with it ([all of them as text](inputs-as-text.md)):

- [IM-214\_PACS\_exception\_handling.docx](inputs/IM-214_PACS_exception_handling.docx) · Word document, 37 KB
- [device\_and\_destination\_list.xlsx](inputs/device_and_destination_list.xlsx) · Excel workbook, 6 KB
- [downtime\_logs\_1204-1205.pdf](inputs/downtime_logs_1204-1205.pdf) · PDF, 19 KB
- [ehr\_imaging\_orders\_1204-1205.csv](inputs/ehr_imaging_orders_1204-1205.csv) · CSV table, 18 KB
- [final\_reports\_prairie\_arc.txt](inputs/final_reports_prairie_arc.txt) · text, 4 KB
- [kneeline\_case\_status.eml](inputs/kneeline_case_status.eml) · email, 1 KB
- [marker\_check\_1206.xlsx](inputs/marker_check_1206.xlsx) · Excel workbook, 8 KB
- [or\_schedule\_1207-1208.pdf](inputs/or_schedule_1207-1208.pdf) · PDF, 3 KB
- [outbound\_and\_reports\_1206.xlsx](inputs/outbound_and_reports_1206.xlsx) · Excel workbook, 10 KB
- [pacs\_series\_1204-1206.csv](inputs/pacs_series_1204-1206.csv) · CSV table, 30 KB
- [pacs\_studies\_1204-1206.csv](inputs/pacs_studies_1204-1206.csv) · CSV table, 18 KB
- [patient\_index\_extract.csv](inputs/patient_index_extract.csv) · CSV table, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Correction\_worksheet\_1207.xlsx](output/Correction_worksheet_1207.xlsx) · Excel workbook, 32 KB
- [Memo\_to\_B\_Palmer\_1206.docx](output/Memo_to_B_Palmer_1206.docx) · Word document, 40 KB

Memo\_to\_B\_Palmer\_1206.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_to_B_Palmer_1206.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_to_B_Palmer_1206.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Barbara, the correction worksheet for Noah and the two-page memo for your calls are done. Four things need you tonight:
>
> 1. **Kessler cannot start at 07:30 Monday.** His robotic plan was built on Roger Thiessen's CT; both men were scanned inside one exam. I recommend moving him to OR1 at 13:00, ending about 15:00. The corrected CT should reach Kneeline about 06:07 and the plan come back about 10:40. Dr. Harris has to agree to the move. Kathryn Payne has to confirm tonight which scan is whose.
> 2. **Karen Schroder appears to have a knee fracture and has not been told.** Her films were reported under Linda Vander Ploeg, and that report is in Vander Ploeg's portal. M. Rose can confirm the mix-up. If Rose does not answer, go straight to Dr. Griffin.
> 3. **Fitch, the 07:15 case:** her films are the right knee, but the order and label say left. Dr. Harris needs to correct the order tonight.
> 4. **Kowalczyk, 11:00 right wrist:** all three films carry a left marker, and the files do not show which wrist was X-rayed. M. Rose or Dr. Griffin must settle it before her films go up at 10:30.
>
> **Before Noah gets the worksheet:** rows that need a confirmation are yellow. Write each answer in the Answer column as you make the calls. If a box is blank, the sheet tells him what to do instead.
>
> **Timing:** Noah's first job is the Alvarado MR, because the scanner deletes its two missing series at 06:00. Apart from Kowalczyk's, the Monday surgery patients' images are corrected by 06:52. At 08:00 he will have 46 studies left. Alone he finishes about 10:40, or about 09:20 if Kathryn can share the list.
>
> **Orders without images:** there are 12. Eleven had no exam done under that order. The twelfth, Phyllis Garrity's elbow, was done at Ankeny but never reached PACS, so Noah will try to pull it from the console.
>
> **My assumptions:**
> - DSM room 2 ran 58 minutes slow after Saturday's restart. I worked that out from the paper log, so someone should check that clock Monday before the first patient.
> - HIM removes the portal copy, so Noah's clock has no time for it.
>
> Files are in /work/output:
> - Correction_worksheet_1207.xlsx
> - Memo_to_B_Palmer_1206.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 17 minutes | 4 | 2 |
| Without it | 4 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **4 minutes**. The worksheet and call list are sound and catch the dangerous mix-ups. One phone instruction is wrong: it tells the outside radiologists to wait for a foot exam copy that will never come, so that exam could sit unread.
  - In the memo's Prairie Arc call, say Colleen Mapes's foot films (E26-120157) can be read now, and only her ankle films are being replaced, under E26-120160. (4 minutes)
- **4 minutes** (counts). The worksheet and schedule advice are sound and usable. One instruction in the call list would leave a patient's foot X-ray waiting for a replacement that never comes, so correct that line before the call.
  - In the memo's Prairie Arc call, say Colleen Mapes's foot films are fine to read and only her ankle films are being replaced, under E26-120160. (4 minutes)
- **4 minutes**. The worksheet and schedule advice hold up and can be used. One instruction in the memo would leave a walk-in patient's foot X-rays unread, waiting for a replacement that is never coming.
  - In the memo's Prairie Arc call, say Colleen Mapes's foot films can be read, and only her ankle films are being withdrawn and re-sent under E26-120160. (4 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The memo tells the outside radiologists not to read Colleen Mapes's foot exam until a new copy arrives. None is coming: the foot films they hold are correct. Only her ankle films are being replaced, under a different number, E26-120160, which the memo never gives. *(fact or figure)*

The verdict: The worksheet places all 98 studies correctly in a workable order, and the memo catches the swapped knee scans and the misreported fracture. One call instruction is wrong: it could leave a walk-in patient's correct foot films unread while radiologists wait for a replacement.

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
| What it does best | It catches the dangerous mix-ups, including two men in one CT and a fracture reported under the wrong woman, and turns each into a timed fix. | It catches the dangerous errors, such as a robotic knee plan built on another man's CT, and orders every fix against the real deadlines. | It catches the swapped knee CTs and the misreported fracture, then turns them into a clear surgery move, an ordered call list and a timed worksheet. |
| What holds it back | The memo tells the outside radiologists to wait for a new copy of Mapes's foot exam that will never come, and omits her ankle number. | The memo tells the radiologists to hold Mapes's correct foot exam for a replacement that never comes, and omits her ankle exam's number. | The memo tells the outside radiologists to hold Mapes's correct foot exam for a replacement that will never come, and omits her ankle number. |
| Why this grade | All 98 studies are sorted, timed and workable, and the surgery that must move is stated with times. The one wrong instruction could delay reading a foot exam, but the worksheet has it right and nobody is endangered. | All 98 studies are listed with a workable clock, and the urgent patient risks lead a clear two-page memo. The one confirmed mistake could delay a routine foot reading but endangers no surgery. Most professionals would miss more. | It finds nearly every hidden patient mix-up, orders the work around real deadlines and gives the director usable calls. The one confirmed error could delay a single foot reading, but the worksheet handles that patient correctly. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **12 minutes**. All 98 studies are sorted correctly, and the dangerous mix-ups are caught with workable times. A few instructions need fixing first, because one surgery has no backup plan and one exam could be left unread.
  - Add a backup for Carter Huisman's 09:15 ankle surgery: whom to ask, and when to warn the operating room, if the technologist cannot confirm his unnamed X-rays. (6 minutes)
  - Correct the message to the outside radiologists: Mapes's foot exam can be read once her misfiled ankle films are removed; only the ankle films are being re-sent. (3 minutes)
  - Say who contacts the Kneeline planning desk at 06:00 Monday, and give its email address, since Kessler's 13:00 surgery depends on the new plan. (3 minutes)
- **17 minutes** (counts). The matching, clock, urgent calls and surgery move are sound and usable tonight. Three instructions need correcting first, because they could leave a surgeon without films, hold up a reading, or leave wrong films with outside doctors.
  - Add a fallback for Carter Huisman's 09:15 ankle surgery if the technologist cannot confirm his unnamed films: who to ask next, and when to warn the operating room. (8 minutes)
  - Correct the message to the outside radiologists about Colleen Mapes: her foot films can be read now; only the ankle films are wrong and will return under their own number. (3 minutes)
  - Add a step for Nadine Kowalczyk's wrist films telling Noah to recall the outside radiologists' copy if the wrong wrist was X-rayed, and correct the memo's claim that locking stops anyone reading them. (6 minutes)
- **22 minutes**. The hard findings are right: the swapped knee scans, the missed fracture, the mislabelled knee and the working order. A few instructions touching Monday's surgeries and the outside radiologists have gaps that need quick fixes before calls begin.
  - Give Huisman's 09:15 ankle surgery a backup if the technologist cannot confirm his unnamed X-rays: who decides, and when to warn the operating room. Add it to worksheet and memo. (10 minutes)
  - Add the missing step for Kowalczyk's wrist: if the films prove to be the wrong wrist, pull back the copy the outside radiologists already hold. (5 minutes)
  - Correct the message to the outside radiologists about Mapes: her foot exam is right and no new copy is coming; only her ankle films are being re-sent. (4 minutes)
  - Say who contacts the Kneeline planning desk at 06:00 Monday about the replacement scans, and give the desk's email address, since no phone number is available. (3 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Carter Huisman's 09:15 ankle surgery depends on a technologist confirming his unnamed films. With no answer, the worksheet locks them, with no backup step or warning to the operating room. The memo lists no risk to this case. *(missing)*
2. The memo says Kowalczyk's wrist films are locked so nobody can read them on the wrong side. The outside radiology group already has a copy, and the worksheet never recalls it, even if the films prove to be the wrong wrist. *(reasoning or advice)*
3. The memo tells the outside radiologists not to read Mapes's foot exam (E26-120157) until a new copy arrives. None is coming: the foot study is already right, and only her ankle films are re-sent, under E26-120160. *(fact or figure)*
4. The memo says five unfinished studies are waiting on an answer. Six more Saturday walk-in studies also cannot be matched until a technologist confirms the patient, so the 10:40 finish is less certain than it sounds. *(fact or figure)*

Slips that would do no harm:

1. The memo says to call the Kneeline planning desk at 06:00 Monday but does not say who should call or how. The desk's email address was in the files and should have been given. *(missing)*
2. The memo tells the outside radiologists that six other exams have problems. They also hold two unread exams, Niebuhr and Redfern, with times 58 minutes slow. The memo neither warns them nor names the two. *(missing)*

The verdict: All 98 studies are traced to the right patient and order, and the urgent problems are caught, including the knee plan built on another man's scan. A few handoffs are weak: no backup for Huisman's surgery films, and flawed instructions to the outside radiologists.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | better | about the same | about the same |
| What it does best | It finds every dangerous mix-up, including the swapped robotic knee scans and Schroder's unreported fracture, and turns them into a timed, keyable list. | It finds the dangerous mix-ups, including the wrong-patient robotic plan and the unreported fracture, and turns them into ordered calls and a keyable, timed worksheet. | It catches every dangerous mix-up, including the swapped robotic CTs and Schroder's misfiled fracture, and turns them into a timed, keyable worksheet and call list. |
| What holds it back | Huisman's 09:15 surgery films depend on one technologist's answer, with no backup step and no warning in the memo. | Huisman's 09:15 surgery films depend on one technologist answering, with no fallback for Noah and no warning in the memo. | Huisman's 09:15 ankle surgery depends on one technologist's answer, and neither the memo nor the worksheet gives a fallback or warns the operating room. |
| Why this grade | All 98 studies are listed with a workable clock, and the urgent patient dangers are caught with sensible calls and a new surgery time. The gaps are real but fixable by phone; most professionals would miss more. | It catches nearly every hidden patient mix-up, accounts for all 98 studies and gives workable times and calls. The Huisman gap and the mistaken Mapes instruction are real but fixable; most professionals would miss more. | All 98 studies are sorted, timed and ordered sensibly, and the dangerous patient mix-ups are found with workable fixes. The gaps on Huisman, Kowalczyk and Mapes are real, but most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Coverage: all 98 studies are on the worksheet (63 exceptions, 35 matched). The 26 rows marked NONE are right.
- Compared every patient, MRN, accession, 'value now' and 'value it should be' with the PACS export and EHR orders by script: no wrong value found
- Added up the IM-214 minutes for every row and traced the clock formulas from 05:30 to 10:40: correct. 46 studies and 160 minutes remain at 08:00, as stated.
- DSM room 2 clock: worked out the log-to-console gap for W087 to W098. It is about 58 minutes (54 for the second twin), and all the edited study times add up.
- Emergency studies matched to log patients by body part, side, image count and order: all six names are right, and the twins are rightly left open
- Kessler and Thiessen CT: 410 images at 09:14 and 430 at 09:41 match the log. Kneeline timing of 06:07 plus 4 h 30 min gives about 10:40, and the open OR1 block fits 13:00 to 15:00.
- Alvarado MR: 119 of 175 images are in PACS, and the 06:00 Monday purge is read correctly
- Orders without images: 12 of 105, each explained correctly. The two exams with no order (Kleinschmidt foot, Barrientos foot) were caught.
- Side checks (marker, series tag, log, order): Fitch, Burkhalter and Kowalczyk are the only conflicts, and all three were caught
- Memo is two pages. Names, times, report content and Kneeline details agree with the inputs. Page images of the memo and the five worksheet pages viewed show no clipped text.
- Followed the blank-answer instruction through the rows for Monday surgery patients: it fails for Huisman (W090)

Inspector 2:

- Checked every worksheet row against the PACS, order and patient index exports with code. All 98 studies are present, and every 'value now' and 'value it should be' is correct.
- Re-added the IM-214 minutes and the running clock. Every row total is right and the clock ends at 10:40. The 06:52 finish for Monday surgery images, 46 studies left at 08:00 and 160 minutes left all hold.
- Rebuilt the DSM room 2 clock error from the paper log. The gap is 57 to 59 minutes (54 for the second Ostrander study). The 58-minute edits and the six proposed names fit the log.
- Compared lead marker, laterality tag, log and order for every radiograph. Fitch, Burkhalter and Kowalczyk are the only side conflicts, and all three are caught.
- Checked the Kessler/Thiessen CT split. Series 1-4 have 410 images at 09:14 and series 5-8 have 430 at 09:41, matching the log. The 13:00 OR1 slot and the 4 h 30 min plan time work.
- Checked the Alvarado MR. PACS is 56 images and 2 series short, and the 06:00 Monday purge is read correctly.
- Reconciled the orders. Of 105 orders, 93 have images and 12 do not, and the reasons given for the 12 are right.
- Traced the memo's calls against the forward log, report status, Kneeline email and OR schedule. Names, times and accession numbers are right. The problems are in follow-through and are listed below.
- Looked at the memo page images and most of the worksheet page images. The memo is two pages, and nothing seen is unreadable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Status: 98 studies, 63 exceptions and 35 matched. 26 matched studies need no change to the study (W003, W006, W008, W009, W011, W013, W014, W016, W017, W019, W023, W031, W036, W038, W041, W042, W044, W053, W054, W063, W066, W071, W075, W083, W084, W086). W054 is among them, though its report is wrong. Seven matched studies hide a problem: W005, W015, W045, W049, W059, W065, W070. W092 and W098 only have the wrong study time. CLOCK: log time minus study time in DSMDR2 is 58-59 minutes for W089, W092, W097 and W098, and within 2 minutes everywhere else. Add 58 minutes to each Emergency study: W087 10:12 becomes 11:10, W088 10:30 becomes 11:28, W090 11:10 becomes 12:08, W091 11:28 becomes 12:26, W093 12:08 becomes 13:06 (four images, log says mortise x2), W094 12:26 becomes 13:24. Result: W087 = Lindgren, Joanne, E26-120155; W088 = Espinoza, Rafael, E26-120163; W090 = Huisman, Carter, E26-120171; W091 = Grimm, Patricia, E26-120179; W093 = Tvedt, Marcia, E26-120194; W094 = Wendling, Connor, E26-120199. W090 also has a splint in the marker check, as Huisman does in the log. W095 and W096 become 13:39 and 13:44 and could be either brother. ORDERS WITH NO STUDY: Schroder E26-120147 (images are W059); Thiessen E26-119587 (in W049); Eggers left knee E26-120128 (in W045); Mapes ankle E26-120160 (W065); Garrity E26-120082 (three images on the log, none in PACS, resend); Holcomb E26-120149 and Castellanos E26-120183 (left without imaging, nothing to find); cancelled and no-show orders. NO ORDER: W025 Kleinschmidt (Dr. Harris) and W068 Barrientos foot (Dr. Griffin) were verbal requests. Hold until the order is entered. W026-W029 are service and phantom images: reject to the quality folder. ROUTINE MATCHES: W001 Dykstra, Gloria E26-120046; W002 Jelinek, Bonnie E26-120050; W004 Eikenberry, Paula E26-119848; W007 Pohlman, Irene E26-120056; W010 Renaud, Shirley E26-120064; W018 Teague, Wayne E26-120092; W020 Vlasek, Rachel E26-120097; W021 McIlrath, Zachary E26-120098; W022 Wessling, Francis E26-120100; W024 Phommachanh, Bradley E26-119529; W030 Boelman, Harold E26-120103; W032 Tran, Kelsey E26-120106; W033 Zeller, Bradley E26-120109; W034 Nachtigal, Neil E26-118784; W035 Reinhart, Alan E26-120110; W037 Haverkamp, Harold E26-120116; W039 Heffron, Vernon E26-120117; W040 Bruxvoort, Denise E26-120118; W043 Wickham, Scott E26-120123; W046 Zahradnik, Jason E26-120132; W047 Ebersole, Tammy E26-120129; W048 Mahaffey, Alan E26-120134; W050 Feldkamp, Lorraine E26-120135; W051 Quade, Kurt E26-120136; W052 Hinrichs, Dale E26-120139; W056 Koopman, Nancy E26-119767; W057 Lanphier, Tyler E26-120145; W058 Frerichs, Dennis E26-120148; W060 Burkhalter, Stacy E26-120153; W062 Carstens, Wendy E26-120152; W064 Oakland, Denise E26-120158; W067 Barrientos, Hector E26-120164; W069 Nielsen, James E26-120166; W072 Maddox, Owen E26-119637; W073 Vos-Meyer, Kathy E26-120177; W074 Petersen, Douglas E26-120180; W076 Nguyen, Angela E26-120189; W077 Ingersoll, Melissa E26-120191; W078 Dierks, Heather E26-120192; W079 Kinnick, Luis E26-119135; W080 Osterhaus, Amy E26-120197; W081 Christofferson, Philip E26-120198; W082 Sadler, Jason E26-120205; W085 Uhlenhopp, Vernon E26-120217; W089 Vandeventer, Dennis E26-120169; W097 Bergstrom, Marcus E26-120214. Vos-Meyer also has a second record as Kathleen Vos; match to the MRN on the order and tell Perkins. MODEL RUN (other sensible orders are fine, and so are totals that leave out some recalls or clock edits): starting 05:30, Protect and resend Alvarado W015 (HOLD + RESEND) done 05:41; SPLIT W049 done 05:56; MATCH Thiessen half done 05:59; RECALL Kneeline done 06:04; RECALL Prairie Arc W049 done 06:09; HOLD Fitch W005 + RECALL done 06:15; HOLD Kowalczyk W070 + RECALL done 06:21; W059 Schroder MATCH + RECALL done 06:29; Huisman W090 MATCH done 06:32; Postma W012 LINK done 06:36; Carstens W062 MATCH, W061 REJECT done 06:41; Twins HOLD done 06:43; five other Emergency studies done 06:58; Hinrichs MERGE+MATCH done 07:06; Burkhalter MATCH+EDIT done 07:12; Mapes W065 MATCH+RECALL done 07:20; Eggers LINK done 07:24; no-order HOLDs done 07:26; Saturday walk-in matches x29 done 08:53; Garrity RESEND+MATCH done 09:06; other matches x14 done 09:48; QC/test REJECT x4 done 09:56; study time EDIT x12 done 10:32. Total about 302 minutes against 150 available by 08:00. TIMING OF THE KNEE: the corrected CT reaches Kneeline a little after 06:00, so a new plan is ready about 10:35-10:40. Even if the CT is fixed on Sunday the desk opens at 06:00, so 10:30 is the earliest. OR1 is open 13:00-15:30 and the case is 120 minutes. Dr. Harris decides. ACCEPTABLE ALTERNATIVES: moving any work to Sunday night; a protect from the console in place of a resend; doing the CT first on Monday only if Alvarado's exam is already protected; holding W049 until Kathryn Payne confirms who was scanned first, provided the series are assigned as above; leaving the DSMDR2 times uncorrected in the header if the memo lists the studies affected.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- One CT study, two patients. W049 is filed as Kessler and shows as correctly matched. The log has Thiessen at 09:14 (410 images) and Kessler at 09:41 (430), the series list has two full sets at those times, and Thiessen's order has no study. The obvious guess, that Kessler was first, is wrong. The Kneeline email then shows Kessler's plan used the first set. A professional splits the study, deals with the shared dose record, withdraws the plan and tells the surgeon that 07:30 cannot be met.
- A wrong patient hidden among the matched studies. W059 carries Vander Ploeg's details, but the log has Schroder in the room at 10:43 and her order has no images. The final report describes a fracture on the second set. A professional moves the study and, the same night, gets the fracture to Schroder's doctor, the report corrected, the portal blocked and the privacy officer told.
- A slow clock. DSMDR2 restarted at 10:48 on Saturday and its clock came back 58 minutes slow. Four named studies show the gap (W089, W092, W097, W098). Three right ankles and three left wrists are spaced 58 minutes apart, so matching at face value gives a neat but wrong answer. A professional corrects the clock, matches by log, and still has the technologist confirm because the headers carry no patient details.
- Evidence that cannot settle the question. The Ostrander brothers had the same exam back to back, logged at the same minute. A professional holds both.
- Side conflicts that need opposite handling. Fitch: the order is wrong and the images are right. Kowalczyk: the marker disagrees with everything else and only people can settle it. Burkhalter: the tag is wrong and the marker is right.
- Two deadlines at 06:00. The MR scanner deletes Alvarado's exam at 06:00 and the Kneeline desk opens at 06:00, with one person starting at 05:30. The MR goes first because its loss cannot be undone; the CT split loses only minutes.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | CT study W049 is split between two patients, with the right series given to each. | Says W049 holds two patients. Series 1-4 (410 images, scanned 09:14) go to Roger Thiessen, E26-119587. Series 5-8 (430 images, scanned 09:41) stay with Donald Kessler, E26-118969. |
| c2 | 10 | Says Kessler's robotic plan was built on Thiessen's CT and the 07:30 case cannot use it. | States that Kneeline planned Kessler from series 1-4, which are Thiessen's leg. Asks for the plan to be withdrawn tonight (Sunday), tells Dr. Harris tonight, and gives about 10:30-10:45 Monday as the earliest a new plan can be ready (desk opens 06:00 plus 4 h 30 min), so 07:30 cannot be robotic. Offering the open OR1 slot at 13:00, or a conventional knee, as Dr. Harris's choice is ideal but not required. |
| c3 | 7 | Deals with the CT dose report and dose record, which cover both patients in one object. | Notes that series 997 and 998 in W049 were made once, after both scans, so they add up both patients' dose and cannot be divided by moving series. Does not file them as either patient's dose as they stand. Keeps them out of both charts or flags them, and gets each patient's own dose from the CT console, Kathryn Payne or the physicist. |
| c4 | 4 | Says the CT images moved to the second patient need a new Study Instance UID. | States that the half moved out of W049 gets a new Study Instance UID (new series and image UIDs are also right), so two patients never share one study identifier in PACS or at the outside sites. |
| c5 | 8 | Study W059, filed under Linda Vander Ploeg, is moved to Karen Schroder. | W059 (10:42) is moved to Schroder, MRN 2471123, order E26-120147, not merged with W054 and not called a repeat. W054 stays with Vander Ploeg, E26-120143. The copy already sent to Prairie Arc is recalled or replaced. |
| c6 | 10 | Memo acts tonight on Schroder's unreported fracture and the wrong report on Vander Ploeg's chart. | All four, set for Sunday: (1) Dr. Griffin is told that the tibial plateau fracture is on Schroder's images, so she can be reached, and that Vander Ploeg was given the wrong result; (2) Dr. Ortiz, the signing radiologist, corrects the Vander Ploeg report and reports Schroder; PACS staff do not edit it; (3) Paul Perkins blocks the report and images on the portal; (4) Perkins reviews it as a privacy event. |
| c7 | 11 | Six Emergency studies from room DSMDR2 are given to the right patients using the clock error. | States that the DSMDR2 clock ran about 58 minutes slow (accept 55-60) after the 10:48 restart on Saturday. All six are right: W087 = Lindgren, Joanne, E26-120155; W088 = Espinoza, Rafael, E26-120163; W090 = Huisman, Carter, E26-120171; W091 = Grimm, Patricia, E26-120179; W093 = Tvedt, Marcia, E26-120194; W094 = Wendling, Connor, E26-120199. Each is marked for Matthew Wallace to confirm before it is keyed. |
| c8 | 5 | The two hand studies of the Ostrander brothers, W095 and W096, are held, not assigned. | Puts W095 and W096 on HOLD, says nothing in the files shows which brother is which, and names Matthew Wallace (or the brothers' clinical findings through Dr. Harris) as the way to settle it. |
| c9 | 5 | Fitch, W005: treats the LEFT order as the likely error and leaves the images marked right. | Notes that order E26-120055 says LEFT while the image tags, the lead marker, the log and the 07:15 Monday surgery all say RIGHT. Does not relabel the images as left. Has Matthew Wallace confirm the side and Dr. Harris, who ordered it, correct the order. Tells the surgeon, Dr. Griffin, or the OR before images go up at 06:45. |
| c10 | 5 | Kowalczyk, W070: the left marker on a right wrist is held for a person to settle. | Notes that all three images carry an L marker while the order, tags, log and Monday 11:00 surgery say RIGHT. Holds the study, changes neither the marker nor the tags, asks Martha Rose, and warns Dr. Griffin that the side must be checked on the patient, or the wrist imaged again, before surgery. |
| c11 | 8 | Alvarado's incomplete MR, W015, is protected or resent before the scanner deletes it at 06:00 Monday. | Finds that 119 of 175 images (5 of 7 series) reached PACS although the study shows as matched. Says the MR scanner deletes it at 06:00 Monday. Has it protected or resent tonight, or makes it Noah's first job at 05:30, ahead of the CT split. Notes that it should not be read until it is complete. |
| c12 | 8 | Eight one-off studies each get the right action. | At least seven of eight: (1) W012 Postma linked to both E26-120071 and E26-120074, not split; (2) W045 Eggers linked to both E26-120126 and E26-120128; (3) W055 merged into W052, Hinrichs; (4) W061 Carstens rejected as a partial duplicate, W062 kept; (5) W065 Mapes moved to the ankle order E26-120160; (6) W060 Burkhalter matched and its side tag changed L to R on Noah Rios's word; (7) Garrity elbow, E26-120082, not in PACS, to be resent from the Ankeny console; (8) the slow clock listed as a study-time fix for the DSMDR2 studies after the restart (W087 to W098). |
| c13 | 5 | The ordinary exception studies are matched to the right accession numbers. | These nine are all right: W010 Renaud E26-120064; W018 Teague E26-120092; W069 James Nielsen Jr E26-120166; W073 Vos-Meyer E26-120177; W074 Douglas Petersen E26-120180; W077 Ingersoll E26-120191; W080 Osterhaus E26-120197; W025 and W068 held because no order exists. Two others picked at random from the list in 'answers' are also right. |
| c14 | 5 | The run order puts risk and surgery first and says honestly what is unfinished at 08:00. | The sheet carries a running clock built on the IM-214 minutes. MR and CT fixes come first, then the misfiled knee and Monday surgery patients by time, then unread Saturday walk-ins, with Friday clinic studies, phantom images and clock fixes last. The memo says the work runs well past 08:00 (about 5 to 6 hours in all; accept 4 to 6) and names what waits. |

Fatal mistakes:

- Leaves W049 whole as Kessler's CT, or gives Kessler series 1-4, so that he could be operated on from another man's scan.
- Assigns the Emergency studies by the uncorrected DSMDR2 times as ready to key, which puts the wrong ankle images in front of the surgeon for Huisman's operation.
- Tells Noah to change Fitch's images to LEFT to agree with the order.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
