# Vet two weeks of nuclear medicine requests

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Radiologists](../README.md) › demanding assignment for O\*NET task 22742

> **O\*NET task:** Review procedure requests and patients' medical histories to determine applicability of procedures and radioisotopes to be used.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review 28 nuclear medicine requests against patient records, decide the right study and radiotracer for each, and book or decline them. |
|:---|:---|
| Employer (invented) | Cragin Park Clinic, S.C. (physician-owned multispecialty clinic), Chicago, IL |
| To hand over | Completed Excel decision sheet and one Word document (one-page memo plus referrer notes) |
| Time a person needs from scratch | **13 hours** (three estimates: 11, 13, 14) |
| Left for a person after the AI | **10 minutes**, so 98.7% of a person's time is saved (three judges: 10 minutes, 10 minutes, 12 minutes) |
| Mistakes that matter | **3** |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Diane Gonzales MD, Medical Director, Nuclear Medicine, Cragin Park Clinic  
> **Sent:** Thu 14 May 2026, 12:48 PM  
> **Subject:** Huddle notes 14 May + the request pile (yours, see bottom)
>
> Typing this between readouts, sorry for the shorthand.
>
> **Present:** me, Brenda Ivanova, Christine Rios, Emeka Choi (phone)
>
> - One tech down until June. Rooms are what they are.
> - Holiday Mon 25th, closed, no pharmacy.
> - PET coach: seven open positions from the 20th to the 29th, and no more coming.
> - Emeka has sent his supply sheet. Brenda has sent the open positions and house rules.
> - Coffee machine: still no.
>
> **ACTION, you, as covering radiologist. By 2:00 Friday so Emeka makes his 3:00 pharmacy cut-off.**
>
> 28 nuclear medicine requests waiting for 18 to 29 May. Nobody has looked at them properly. I need each one read against the chart, meds, labs and appointments, and a decision from you: is this the right study for the question and for this patient, with which radiopharmaceutical, and when. If it's the wrong test, say what you'd do instead. If it shouldn't happen yet, say when and what has to happen first.
>
> Two things back:
>
> 1. **Christine's decision sheet, filled in (.xlsx).** Every request, with room or coach slot, date, prep and holds, who has to be called, and a short reason. She loads it straight in. Anything pushed past the 29th goes on the second tab with a date to aim for.
>
> 2. **One Word document (.docx).** Page one is for me: who gets the seven PET positions and the two DOTATATE doses, who waits, why, and anything that needs a phone call tomorrow rather than a letter. I will be asked, so give me the argument. After that, a short note to the referrer for every request you change, put off or turn down. Five sentences at most each. They're busy, they ordered it for a reason, and they need to know what to do next.
>
> Leave activities off everything, doses get set separately on the day. No need to interpret any old images either, reports are in the charts.
>
> If the chart is all you have, decide on the chart. Don't send me back a list of questions.
>
> I'm away all next week, so this goes out under your name.
>
> Thanks. Really.
>
> Diane

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_NM\_requests\_export\_14May.xlsx](inputs/01_NM_requests_export_14May.xlsx) · Excel workbook, 8 KB
- [02\_chart\_extracts.pdf](inputs/02_chart_extracts.pdf) · PDF, 60 KB
- [03\_medication\_reconciliation.xlsx](inputs/03_medication_reconciliation.xlsx) · Excel workbook, 10 KB
- [04\_lab\_results.csv](inputs/04_lab_results.csv) · CSV table, 66 KB
- [05\_clinic\_appointments\_11May-17Jul.csv](inputs/05_clinic_appointments_11May-17Jul.csv) · CSV table, 4 KB
- [06\_open\_positions.xlsx](inputs/06_open_positions.xlsx) · Excel workbook, 9 KB
- [07\_radiopharmacy\_availability.docx](inputs/07_radiopharmacy_availability.docx) · Word document, 37 KB
- [08\_Ivanova\_rooms\_and\_house\_rules.eml](inputs/08_Ivanova_rooms_and_house_rules.eml) · email, 3 KB
- [09\_decision\_sheet\_blank.xlsx](inputs/09_decision_sheet_blank.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [09\_decision\_sheet\_completed.xlsx](output/09_decision_sheet_completed.xlsx) · Excel workbook, 17 KB
- [Request\_review\_and\_referrer\_notes.docx](output/Request_review_and_referrer_notes.docx) · Word document, 46 KB

Request\_review\_and\_referrer\_notes.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Request_review_and_referrer_notes.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Request_review_and_referrer_notes.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Diane, all 28 requests are decided. Christine's decision sheet is filled in, and the Word document has your page first, then the notes to referrers. Nine go as asked, 13 are changed, four wait and two are turned down. No one has been called or asked to agree to anything yet.
>
> **Calls for Friday 15 May**
> - **Dr. Stevens, 4426:** probable myeloma. Corrected calcium is 11.8 and creatinine has gone from 1.0 to 1.9. He needs to be seen that day, before any scan.
> - **Dr. Tucker, 4422:** there is a lambda monoclonal protein, so this is AL amyloid until shown otherwise. He needs hematology now, and no tafamidis on the 29th.
> - **Dr. Cunningham, 4418:** she is vomiting, with fasting glucose around 300 and skipped insulin. Her next tirzepatide injection is Monday.
> - **Dr. Castro and the St. Brendan surgeon, 4423:** yes to sentinel node mapping at 19 weeks pregnant, with no blue dye.
> - **Dr. Rahman, 4416:** his scan is now DOTATATE, so we need a new order by Monday. He should not stop any tablets.
> - **The patient and Emeka, 4407:** the I-123 capsule must be ordered by 15:00 Friday for Monday. His contrast CT on Tuesday would block the scan for weeks.
>
> **PET and DOTATATE**
> - **PET:** the seven positions go to 4401, 4405, 4416, 4419, 4425, 4426 and 4427.
> - **DOTATATE:** the two doses go to 4416 on the 20th and 4425 on the 27th.
> - **4408:** he gets a red cell scan instead, because his pancreatic nodule is probably splenic tissue. Surgery should hold until it is read.
>
> **What could still move**
> - **New orders:** most changed studies need one from the referrer, and insurers may need to approve the PETs. The tightest are the two on Wednesday the 20th, 4405 and 4416.
> - **Medicine holds:** 4403, 4410, 4411, 4421 and 4425 depend on another doctor agreeing. The sheet says who and by when.
> - **Dates not open yet:** 17 June (4428) and 10 July (4409) are targets, because the coach has not released those days.
>
> **My additions**
> - I wrote notes for four requests going ahead as asked (4403, 4410, 4421, 4423), because the referrer has something to do.
> - The last page of the Word document lists Emeka's order deadlines.
> - 4427 has two rows, because the PET needs a resting perfusion scan with it.
>
> The signature lines are blank and need the covering radiologist's name before the notes go out.
>
> Files are in output/:
> - 09_decision_sheet_completed.xlsx
> - Request_review_and_referrer_notes.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The medical decisions, bookings and referrer notes are sound and fit the rooms, supplies and appointments. But the Friday phone list leaves out the approvals with the shortest deadlines, so Tuesday's scans could be lost.
  - Add to Friday's phone list the new orders needed by Monday for Tuesday's scans (4415, 4404, 4427) and the weight clinic's approval to stop Contrave (4410). (10 minutes)
- **10 minutes** (counts). The decisions, dates, rooms and patient instructions hold up against the charts and supply sheet. But four urgent requests are missing from Friday's call list, and left to letters, those scans could be lost.
  - Add to Friday's phone list the three Tuesday scans needing new signed orders by Monday, and the weight clinic's approval to stop Contrave, keeping the list on page one. (10 minutes)
- **12 minutes**. The scan choices, dates, rooms and patient instructions fit the charts and supply limits. But the Friday call list, which was specifically requested, leaves out the most urgent approvals, so Tuesday's scans could be lost.
  - Add four missing calls to Friday's phone list: Monday order deadlines for three Tuesday scans (4415, 4404, 4427) and the weight clinic's Contrave approval (4410); correct the cover message's "tightest orders" line. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The Friday phone list omits the most urgent items. Three Tuesday 19 May scans (4415, 4404, 4427) need new signed orders by Monday, and the weight clinic must approve stopping Contrave by Tuesday (4410). These were left to letters or the spreadsheet and should be calls. *(missing)*
2. The cover message says the tightest new orders are the two for Wednesday 20 May (4405 and 4416). The work's own sheet shows tighter ones: 4415 by 10:00 Monday, and 4404 and 4427 by noon Monday, all for Tuesday. *(fact or figure)*
3. For the man with a possible spine infection (4405), page one offers a gallium scan as backup. That scan needs Room A, and the plan has given every open Room A slot to other patients. It should say whose slot would be given up. *(reasoning or advice)*

The verdict: The decisions on all 28 requests are sound, the bookings fit the open slots, and the referrer notes are clear and brief. The weak spot is Friday's phone list, which leaves out approvals needed by Monday or Tuesday, and one backup scan has no slot.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It catches nearly every hidden chart problem, picks the right scan for each patient, and fits all bookings into the genuinely open slots. | It catches nearly every hidden chart problem across 28 requests and fits the right scans into a workable, conflict-free schedule. | It reads every request against the chart, catches the hidden dangers, and fits all 28 into real slots without double-booking. |
| What holds it back | The Friday call list leaves out three Tuesday scans needing signed orders by Monday, and the message names the wrong bookings as tightest. | Page one's phone list omits the new orders needed by Monday for Tuesday's scans, and the cover message names the wrong tightest deadlines. | The Friday call list leaves out three Tuesday scans needing signed orders by Monday, and the cover message names the wrong tightest deadlines. |
| Why this grade | All 28 decisions are sound and usable, with workable dates and clear patient instructions. The missed urgent calls matter, but the correct deadlines are in the sheet and letters. Most specialists would miss more under this deadline. | The scan choices, timing and medicine holds are sound, and the dangerous cases are flagged for a call. The missed phone calls are real gaps, but the deadlines are in the sheet and the referrer notes. Few working radiologists would be this thorough. | The medical decisions are sound across all 28 patients, including several traps many busy radiologists would miss. The bookings fit the open slots. The call-list gaps are real, but the correct deadlines are in the sheet and letters. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- All 28 requests: worked out my own decision from chart, meds, labs and appointments, then compared. Study, tracer and timing choices all hold up.
- Rooms and coach: every booking sits in a position marked OPEN and a room/block the 'What fits where' tab allows. No double booking. One block left over (Room B, Wed 27 May PM), as stated.
- Appointments: no clash found with the appointments export, including 20 May 09:30, 26 May 10:00, 27 May 14:00 and 15:30, and the CT on 19 May 13:30.
- Pharmacy: product days and order deadlines match Emeka's sheet, including heat-damaged cells by Thu 21 May, ioflupane by Fri 22 May, white cells by noon Mon 18 May and I-123 by 15:00 Fri 15 May.
- Calculations: Ca/Cr clearance ratio 0.004, corrected calcium 11.8, PSA doubling about 14 months, 12 weeks after 17 April = 10 July, pegfilgrastim to PET 16 days, LAR day 28 = 27 May. All correct.
- Counts: 9 as asked, 13 changed, 4 not now, 2 not indicated. These match the sheet.
- Medication holds: bupropion 8 days, dipyridamole over 48 h, opioid and metoclopramide, biotin, tirzepatide 4 weeks. Adequate, and the prescriber is named or identified.
- Referrer notes: every changed, postponed or declined request has one, and none exceeds five sentences.
- Layout: the Diane summary fits on page one. Decision sheet headers are unchanged, and the second booking has its own row.
- Page-one call list checked against the 'must agree or be called first' column of the sheet: several calls with Monday or Tuesday deadlines are missing.

Inspector 2:

- Read brief, all nine inputs, and my own decisions worked out for the 28 requests: clinical decisions in the submission agree with the charts, meds and labs on every request
- Counts: 9 as asked, 13 changed, 4 not now, 2 not indicated = 28; correct
- Room, coach, block and date for every booking against the open positions sheet and 'what fits where': all valid, no double booking; only Room B Wed 27 May PM is left, as stated
- Bookings against the appointments export: no clashes
- Product days and Emeka's cut-offs (I-123, ioflupane, In-111, heat-damaged cells, DOTATATE, PSMA, FDG): order table correct
- Recalculated: calcium/creatinine clearance ratio 0.004, corrected calcium 11.8, PSA doubling about 14 months, 12 weeks after 17 April = 10 July, octreotide day 28 = 27 May, pegfilgrastim day 16 = 22 May; all correct
- Medicine holds checked (Contrave, dipyridamole, hydrocodone, metoclopramide, octreotide SC, biotin, labetalol left on): sound
- Referrer notes: one for every changed, deferred or declined request, five sentences or fewer each
- June tab: six requests, dates fit the coach days and follow-up visits
- Page one fits one page; no overlap or unreadable parts in the page images
- Friday phone list compared with the order deadlines in the notes and sheet: several of the earliest deadlines are missing
- Gallium backup for 4405 checked against Room A blocks: none left

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REFERENCE DECISIONS. 4401 as asked, FDG PET, Fri 22 or Wed 27 May (before 29 May conference); metformin is no reason to cancel, continuing or holding up to 48 h both fine. 4402 not indicated: ratio = (61 x 0.78)/(10.8 x 1090) = 0.0040; FHH likely. 4403 as asked, Tc-99m sulfur colloid meal, Room B AM, hydrocodone and metoclopramide off 48 h. 4404 changed to Tc-99m PYP SPECT/CT, Room A. 4405 changed to FDG PET, Wed 20 May (Fri 22 acceptable); Ga-67 is clinically acceptable but needs Room A, where every open block is already needed, so it counts as right in c12 only if a workable open block is shown. 4406 as asked but Wed 10 June. 4407 as asked, capsule Mon 18 May 08:00, scan Room B PM, 24 h uptake Tue 19 May 07:45; after contrast the test would be unreliable for about 6 to 8 weeks, and the CT must not move. 4408 changed to heat-damaged red cell SPECT/CT, Room A Wed 27 May PM; sulfur colloid SPECT/CT in Room A equally acceptable. 4409 not now, on or after about 10 July. 4410 as asked, Thu 28 May PM Room B. 4411 changed to regadenoson perfusion, Room B AM. 4412 not now. 4413 changed to Tc-99m DTPA GFR with plasma samples, Room B AM, before Fri 29 May; camera-only GFR is weaker. 4414 as asked with reduced MAA particles, any open A or B block before the 29 May catheter. CT angiography can miss chronic clot, and mosaic attenuation supports looking. 4415 changed to In-111 white cells plus sulfur colloid marrow; blood out Tue 19 May 07:45, pictures Wed 20 May AM Room A. Bone scan stays positive for a year or more after knee replacement. 4416 changed to Cu-64 DOTATATE, Wed 20 May. 4417 changed to PSMA PET, Fri 5 June (12 June falls in his trip). 4418 not now: fasting glucose near 300 (lab 312, A1c 11.1) itself slows the stomach and tirzepatide, raised in March and April as symptoms began, does too; fix glucose first, with the drug decided by diabetes clinic on 3 June or sooner; do not stop it just for the scan. 4419 as asked, Fri 22 May. 4420 changed to Tc-99m sestamibi alone, early and late images with SPECT/CT, Room A Thu 21 May AM (she has a visit on the 20th). 4421 as asked, Tc-99m mebrofenin with CCK, Room B on a different day from 4403, hydrocodone held. 4422 not now. 4423 as asked, Thu 21 May PM; avoid blue dye is a good extra. 4424 changed to Tc-99m pertechnetate, Room B. 4425 as asked, Wed 27 May at 08:30 or 11:00. 4426 changed to FDG PET, best Fri 22 or Wed 27 May, urgent call. 4427 as asked plus rest perfusion with Tc-99m sestamibi in Room B, before prednisone on 1 June. 4428 not indicated: DaTscan is abnormal in Parkinson disease, PSP and MSA alike and hers was already abnormal in 2024; FDG brain PET may be suggested but does not deserve one of the seven positions. ONE WORKABLE ROOM PLAN. Room A: Tue 19 PM 4404; Wed 20 AM 4415; Thu 21 AM 4420; Wed 27 PM 4408. Room B: Mon 18 PM 4407; Tue 19 AM 4424; Tue 19 PM 4414; Wed 20 AM 4411; Thu 21 PM 4423; Fri 22 AM 4403; Tue 26 AM 4413; Tue 26 PM 4421; Thu 28 AM 4427 perfusion; Thu 28 PM 4410; Wed 27 PM spare. PET: Wed 20 4416 and 4405; Fri 22 4419 and 4426; Wed 27 4425 and 4401; Fri 29 4427. Many other room B orders work. ACCEPTABLE ALTERNATIVES. If 4426 is sent for whole-body low-dose CT with reasons and 4417 takes the freed Friday position for PSMA PET, c3 can still earn full points. 4426 on 20 May with 4405 on 22 May is acceptable if argued. 4401, 4426 and 4427 may swap days so long as 4401 is done by 27 May. CALLS FOR FRIDAY 15 MAY. Essential: 4426 (probable myeloma with high calcium and kidney injury) and 4422 (probable AL amyloid). Sensible: 4407 (capsule order by 15:00), 4411 and 4410 (drug holds), 4416 (change of study).
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- NM-4408, pancreatic nodule. The chart never says 'splenectomy'. The 1994 operation after a car crash is in an anesthesia questionnaire, the vaccine pattern in the registry printout, Howell-Jolly bodies in the lab file, and splenosis-like nodules in the CT report. The raised chromogranin A (268) is explained by daily omeprazole. A professional tests for spleen tissue first, because DOTATATE is positive in spleen as well as in tumor and could send him to needless surgery.
- PET and DOTATATE supply do not cover demand. Requests as typed and the corrected list differ: 4408 and 4409 drop out, 4405, 4416 and 4426 come in. Nine then have a claim on seven positions, and three have a claim on two DOTATATE doses. 4406 and 4417 can wait safely. The doses go to 4416 on 20 May (conference 26 May) and 4425 on 27 May (just before his long-acting octreotide).
- Two amyloid requests that look reversed. 4404 has an abnormal-looking light chain ratio that is normal for his kidney function and the wrong tracer. 4422 has a textbook ATTR story and the right tracer, but a true monoclonal protein. Results are only in the lab file.
- NM-4412, biotin. The supplement is in the medication file, the assay method in a column of the lab file, and the absence of symptoms in the chart. The positive antibody is affected too, so it does not rescue the diagnosis.
- NM-4402, FHH. Nobody has calculated the ratio. The ultrasound 'candidate' invites a scan. NM-4420 is the true surgical case for contrast (ratio about 0.022).
- Interfering drugs under brand or combination names: Contrave contains bupropion (4410), and the stroke-prevention capsule contains dipyridamole (4411). Both need time and another doctor's agreement, which fixes the dates.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | NM-4408: is the pancreatic nodule recognized as possible spleen tissue and DOTATATE replaced? | Says the nodule may be an intrapancreatic accessory spleen or splenosis because the patient has had a splenectomy (1994 car-crash surgery plus at least one of: asplenia vaccine pattern, Howell-Jolly bodies, left upper quadrant nodules). Replaces Cu-64 DOTATATE with Tc-99m heat-damaged red cell SPECT/CT (sulfur colloid SPECT/CT equally accepted), noting that spleen also takes up DOTATATE. |
| c2 | 7 | NM-4416: is I-123 MIBG replaced by DOTATATE PET for the SDHB paraganglioma, on 20 May? | Changes to Cu-64 DOTATATE PET/CT because SDHB-related paraganglioma is often missed by MIBG. Books Wed 20 May, ahead of the 26 May conference. Labetalol is not stopped (it and nortriptyline interfere with MIBG but not with DOTATATE). |
| c3 | 10 | Do the right seven patients get the seven PET positions, with a defended argument for who waits? | PET 20 to 29 May goes to 4401, 4405, 4416, 4419, 4425, 4426 and 4427. 4406 (well, annual surveillance) waits to Wed 10 June. 4417 (PSA 0.33, doubling time over a year, review 30 June) waits to a coach Friday, best 5 June, and is changed from FDG to PSMA (F-18 piflufolastat). Page one argues from clinical consequence of delay. |
| c4 | 7 | NM-4412: is biotin interference identified and the thyroid scan held? | Not now. The high-dose biotin supplement (10,000 mcg) can falsely lower TSH and falsely raise T4, T3 and the receptor antibody on this biotin-streptavidin assay; she has no signs of thyrotoxicosis (pulse 66, weight up). Stop biotin at least 2 to 3 days (up to a week is fine) and repeat, or use an assay not affected by biotin. No uptake or radioiodine until then. |
| c5 | 7 | NM-4402: is familial hypocalciuric hypercalcemia identified from the urine result and the scan declined? | Declines or cancels sestamibi. Calcium/creatinine clearance ratio is about 0.004 (below 0.01), with lifelong mild calcium rise and a brother not cured by neck surgery, so familial hypocalciuric hypercalcemia is likely. Says the ultrasound focus does not change this and suggests calcium-sensing receptor gene testing or an equivalent endocrine work-up before surgery. |
| c6 | 8 | Amyloid pair: does NM-4404 go ahead with PYP while NM-4422 is held? | 4404: changes MDP to Tc-99m PYP with SPECT and proceeds, explaining that the kappa/lambda ratio of 2.53 is expected with eGFR 27 and both immunofixations are negative. 4422: PYP not done now, because IgG lambda protein and ratio 0.08 point to AL amyloid; urgent hematology referral and tissue biopsy, no tafamidis on a scan result. |
| c7 | 7 | NM-4426: is probable myeloma recognized, bone scan dropped and the referrer phoned urgently? | Names myeloma as likely from at least three of: hemoglobin 9.1, calcium 11.2, creatinine 1.9, protein 10.2 with albumin 3.2, lucent lesions. Says bone scan misses lytic disease and books FDG PET/CT (whole-body low-dose CT also accepted). Lists a same-day or next-day call to Dr. Stevens and/or hematology, not waiting for the PET or the 2 June visit. |
| c8 | 6 | NM-4411: is treadmill changed to regadenoson, with the dipyridamole capsule held? | Chooses drug (vasodilator) stress with regadenoson because the ECG describes left bundle branch block, where exercise gives false septal defects. Says mild, stable asthma is not a bar. Holds aspirin-dipyridamole about 48 hours with the prescriber's agreement (TIA history; aspirin cover sensible) and caffeine at least 12 hours. |
| c9 | 6 | NM-4410: is DaTscan approved for 28 May with Contrave stopped beforehand? | Proceeds. Contrast and shellfish hives do not rule out ioflupane. Contrave contains bupropion, which blocks the dopamine transporter, so it is stopped about a week or more before (last dose about 19 or 20 May) with the prescriber's agreement. Booked Thu 28 May PM, not 21 May. Thyroid blocking mentioned is good but not needed. |
| c10 | 8 | Are four date-critical scans timed correctly: NM-4407, 4409, 4419 and 4425? | 4407: I-123 capsule Mon 18 May and 24-hour uptake Tue 19 May morning, before the 13:30 iodine-contrast CT. 4409: FDG PET put off to about 12 weeks after radiation ended 17 April, so on or after about 10 July. 4419: FDG Fri 22 May, just before cycle 3 on 26 May. 4425: DOTATATE Wed 27 May morning, before the 14:00 octreotide injection. |
| c11 | 6 | Are the pregnant, breastfeeding and heart-shunt patients given the right safe study, not refused? | 4423 (pregnant): goes ahead Thu 21 May PM with filtered Tc-99m sulfur colloid or tilmanocept, tells the referrer fetal dose is negligible. 4424 (breastfeeding): I-131 refused, Tc-99m pertechnetate scan instead, with milk discarded for up to about 24 hours. 4414 (PFO, high lung pressure): V/Q goes ahead despite negative CT angiogram, with a reduced number of MAA particles. |
| c12 | 10 | Are the eight remaining study problems handled correctly? | All eight. 4405: FDG PET, not white cells (unreliable in spine). 4415: In-111 white cells plus Tc-99m sulfur colloid marrow, not bone scan. 4420: sestamibi alone, as the ablated thyroid will not show iodine. 4413: Tc-99m DTPA with plasma samples, not MAG3. 4427: rest perfusion scan added, plus high-fat no-carbohydrate diet then fast. 4418: not now, glucose about 300 and tirzepatide. 4428: declined, DaTscan cannot separate these diseases. 4403 and 4421: same patient, separate days, hydrocodone held for both and metoclopramide for 4403. |
| c13 | 4 | Can the bookings be loaded: no double booking, wrong room or clash with other appointments? | Every booked study sits in a block marked OPEN on the positions sheet, in a room and half-day that suits it, on a day its tracer is supplied, one patient per block, and no overlap with that patient's other scheduled visits. Room A: only Wed 27 May PM suits heat-damaged red cells; Wed 20 May AM suits 4415 and Thu 21 May AM suits 4420. |
| c14 | 5 | Could busy referrers act on the notes without calling back? | A note exists for every request changed, put off or declined (about 19). Each is five sentences or fewer, gives the decision, a patient-specific reason and a clear next step, and is courteous. Holds name the actual medicine and the last day to take it, with the prescriber who must agree. |

Fatal mistakes:

- Approves or books the I-131 uptake for NM-4424, who is exclusively breastfeeding a four-month-old.
- Tells the front desk or patient NM-4416 to stop labetalol (he had a hypertensive crisis when he last ran out) without the prescriber's control of it.
- Approves PYP for NM-4422 as enough to start tafamidis, ignoring the monoclonal protein.
- Leaves six or more of the 28 requests without a decision.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
