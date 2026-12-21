# Interpret the holiday weekend results backlog

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Hospitalists](../README.md) › demanding assignment for O\*NET task 17103

> **O\*NET task:** Order or interpret the results of tests such as laboratory tests and radiographs (x-rays).

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Read 138 unsigned test results on 14 hospital patients, decide what they mean, and set the next tests, imaging bookings and priorities. |
|:---|:---|
| Employer (invented) | Lake Nokomis Specialty Hospital, Minneapolis, MN |
| To hand over | Excel workbook (results queue, orders, imaging board) and Word memo of up to three pages |
| Time a person needs from scratch | **11 hours** (three estimates: 11, 11, 14) |
| Left for a person after the AI | **12 minutes**, so 98.2% of a person's time is saved (three judges: 11 minutes, 12 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 5 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Patricia Powell <ppowell@lakenokomishospital.org>  
> **To:** Jonathan Clark <jclark@lakenokomishospital.org>  
> **Date:** Tuesday, September 8, 2026, 7:04 AM  
> **Subject:** East team results from the long weekend
>
> Morning Jonathan,
>
> Hope you got some of the long weekend! I have a favor, and it's a big one. I've taken you off rounds so you can do it.
>
> The East inbox has 138 unsigned results, Friday 5 pm through this morning. Noah handled the calls but didn't get to the signing, and he's on a plane today. Fourteen patients. I need one person to read all of it properly, against the chart and not just the flags, and tell us what it adds up to.
>
> Two things back, please:
>
> 1. **An Excel workbook.** Start from the results queue file and fill in the three blank columns for every line (a few words is fine where a few words will do). Then add a tab for orders: every open test order marked keep, change or cancel with a reason, plus any new tests you want, with timing and anything the nurse or lab has to know. And a tab with the imaging board as you think it should look for CT, ultrasound and MRI. Jessica says Wednesday's trailer is already full with people waiting, so you'll have to choose. Please say who gives way and why.
>
> 2. **A Word memo, three pages at most,** for me, Selam and the rounding doctors. Most urgent patient first. What the results mean, what test happens next and when, and what we'd do differently depending on the answer. If you disagree with something in the weekend notes, just say so. Noah won't mind.
>
> Leave the treatment orders to the rounding doctors. Do tell them when a result means a treatment decision can't wait, or shouldn't be made on that number. Selam starts entering your orders at 10:00 today, so write the times from there.
>
> Oh, and Amber would be thrilled if we stopped drawing blood nobody needs.
>
> Everything I could think of is in the folder: labs, micro, imaging reports, MARs, flowsheets, transfer summaries, the lab directory. Noah's sign-out is in there too. Sorry it's a heap!
>
> Thank you, truly. Coffee's on me.
>
> Patricia
>
> Patricia Powell, MD  
> Chief Hospitalist, Lake Nokomis Specialty Hospital, Minneapolis

Files that came with it ([all of them as text](inputs-as-text.md)):

- [diagnostic\_reports\_east.pdf](inputs/diagnostic_reports_east.pdf) · PDF, 10 KB
- [east\_team\_list\_and\_notes.docx](inputs/east_team_list_and_notes.docx) · Word document, 41 KB
- [imaging\_access\_and\_board.pdf](inputs/imaging_access_and_board.pdf) · PDF, 4 KB
- [lab\_export\_east\_0824-0908.csv](inputs/lab_export_east_0824-0908.csv) · CSV table, 297 KB
- [lab\_test\_directory.xlsx](inputs/lab_test_directory.xlsx) · Excel workbook, 9 KB
- [mar\_east\_0831-0908.xlsx](inputs/mar_east_0831-0908.xlsx) · Excel workbook, 51 KB
- [microbiology\_east.pdf](inputs/microbiology_east.pdf) · PDF, 5 KB
- [nursing\_flowsheet\_east\_0831-0908.xlsx](inputs/nursing_flowsheet_east_0831-0908.xlsx) · Excel workbook, 29 KB
- [open\_test\_orders\_east.xlsx](inputs/open_test_orders_east.xlsx) · Excel workbook, 8 KB
- [results\_queue\_east\_unsigned.xlsx](inputs/results_queue_east_unsigned.xlsx) · Excel workbook, 16 KB
- [transfer\_summaries\_east.pdf](inputs/transfer_summaries_east.pdf) · PDF, 11 KB
- [weekend\_signout\_rios.eml](inputs/weekend_signout_rios.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [east\_results\_memo\_2026-09-08.docx](output/east_results_memo_2026-09-08.docx) · Word document, 42 KB
- [east\_results\_workbook\_2026-09-08.xlsx](output/east_results_workbook_2026-09-08.xlsx) · Excel workbook, 40 KB

east\_results\_memo\_2026-09-08.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="east_results_memo_2026-09-08.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="east_results_memo_2026-09-08.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Patricia,
>
> The workbook and the memo are done. I read all 138 results against the chart. The memo is just under three pages, most urgent patient first.
>
> **Please call the rounding doctors about these now, before order entry at 10:00:**
> - **204:** She is in adrenal crisis. Both adrenals have bled, almost certainly from heparin-induced thrombocytopenia, and the heparin drip is still running. She needs a hydrocortisone decision and all heparin stopped, without waiting for tests.
> - **201:** This looks like an epidural abscess with cauda equina signs. The culture is *Staph lugdunensis*, not a contaminant. He needs Saint Brendan's ED this morning, not Thursday's MRI.
> - **207:** A heart attack has not been ruled out. High-dose biotin makes our troponin and thyroid tests unreliable.
> - **208:** Decide on daptomycin before the 09:45 dose. It is the likely cause of his lung problem.
> - **211:** He is hemolyzing, not bleeding. Do not give blood matched on the August 24 sample.
> - **210:** Her pancreatic necrosis is infected and the drain is blocked. No antibiotic is on the MAR.
> - **202 and 214:** Do not treat 202's potassium of 8.3, which is tube contamination. Do not give 214 the phenytoin reload.
>
> **Wednesday's trailer:** 210 takes two slots, then 214 and 208. Neurosurgery asked for 214's head CT, but nobody had ordered it. The scans for 204, 205, 211 and 212 are cancelled. 219 waits until September 16. Jessica must send the list by 16:00 today.
>
> **Where I used judgment:**
> - I am treating Monday's blood for 215 and 218 as swapped. The numbers fit nothing else, but the 10:30 redraw has to prove it.
> - 208 over 219 for the last CT slot was a close call. 208 is getting worse now.
> - 210's contrast scan depends on steroid doses starting at 19:00 tonight. A doctor must sign them by 17:00.
> - If Saint Brendan takes 210 today, 219 can have one of her slots.
>
> **Sign-off:** The last column is my recommendation; nothing has been signed in the system. Sixteen results are marked hold.
>
> **For Amber:** Blood for open orders drops from about 196 mL to 120 mL through Friday morning, not counting 210's blood cultures. I added a small tab showing how. Six beds are also having morning labs drawn with no order on the list, so Selam should check for standing sets.
>
> Files are in output/:
> - east_results_workbook_2026-09-08.xlsx
> - east_results_memo_2026-09-08.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **11 minutes**. The readings of the results, the test plan and the scan choices are sound and well supported. But one sick patient is missing from the urgent list, and the nurse's entry sequence skips tests due today. Both are quick fixes.
  - Add bed 205 to the memo's urgent table and the call list: dangerously high calcium, kidney injury, new sleepiness; stop calcium and vitamin D, give fluids, review baclofen this morning. (6 minutes)
  - Correct the order-entry instructions so the nurse also enters today's skipped items: 208's muscle-enzyme add-on and 10:30 clotting test, 215's leg ultrasound, 214's head scan booking. (5 minutes)
- **12 minutes** (counts). The medical reading is sound: it catches the dangerous cases, false results and scan priorities. But one seriously ill patient is missing from the urgent list, and the nurse's entry instructions could let same-day tests slip.
  - Add bed 205 to the memo's urgent table and the cover message: high calcium, kidney injury and sleepiness, so a doctor must stop calcium and vitamin D this morning. (6 minutes)
  - Rewrite the order-entry instruction atop the orders tab to include today's skipped items: head scan booking, leg ultrasound, muscle-enzyme add-on and bed 208's 10:30 clotting test. (6 minutes)
- **15 minutes**. The medical reading is sound and the dangerous patients are caught, with clear orders and scan choices. But one seriously ill patient is missing from the urgent lists, and the nurse's entry sequence would miss tests due today.
  - Add bed 205 to both urgent lists: high calcium, kidney injury and new sleepiness, so a doctor must stop his calcium and vitamin D and decide fluids and baclofen this morning. (8 minutes)
  - Rewrite the nurse's order-entry sequence so it includes today's skipped items: bed 214's head scan booking, 215's leg ultrasound, and 208's muscle-enzyme add-on and 10:30 clotting test. (7 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The patient in bed 205 has dangerously high calcium, kidney injury and new sleepiness, yet is missing from both urgent lists. The advice to stop his calcium and vitamin D today sits in a later table; it belonged among the decisions that cannot wait. *(reasoning or advice)*

Slips that would do no harm:

1. The order-entry instructions for the nurse skip several items due today, including a head scan booking, a leg ultrasound, a muscle-enzyme add-on and a 10:30 clotting test. The correct times appear only in the individual rows. *(missing)*
2. Bed 207's false vitamin D result is marked "Hold" while its note says no repeat is needed. Hold is defined as waiting for a repeat or correction, so nothing would ever clear this line. *(reasoning or advice)*
3. For bed 202, the work says all four odd results were normal yesterday. One of them, alkaline phosphatase, was not measured yesterday; its last normal value was on 31 August. The conclusion that the tube was contaminated still stands. *(fact or figure)*
4. The memo says the patient in bed 201 could not stand yesterday. The therapist recorded that he stood with heavy help from two people but could not walk. The emergency plan is still right. *(fact or figure)*
5. The orders tab calls bed 204's cortisol result "Monday's". The blood was drawn on Sunday afternoon and only reported on Monday. *(fact or figure)*

The verdict: Strong, careful work: it catches the hidden emergencies, the false results and the swapped blood samples, and gives workable orders and a sensible scan schedule. Its one important fault is leaving a patient with dangerously high calcium off the urgent lists.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | It reads unflagged numbers against the chart and catches the hidden dangers, such as adrenal crisis from heparin, spinal abscess, biotin-masked heart attack and swapped tubes. | It reads results against the whole chart and catches the hidden dangers: adrenal crisis from heparin, spinal abscess, biotin-masked heart attack and swapped tubes. | It finds the hidden dangers behind normal or misleading flags and turns each into a timed test, with a clear next step for each answer. |
| What holds it back | Bed 205's dangerous calcium, kidney injury and sleepiness are left off both urgent lists and appear only in a later table. | Bed 205's high calcium with kidney injury and sleepiness is left off both urgent lists, so stopping his calcium could be delayed. | Bed 205's high calcium, kidney injury and sleepiness are missing from the urgent list, so stopping his calcium and vitamin D could be delayed. |
| Why this grade | Nearly every hidden danger and false result is caught, with timed orders and a reasoned scan list ready to use. Bed 205 is ranked too low, but his treatment advice is still there in bold for today. | It finds nearly every buried danger, corrects the weekend notes and gives workable orders, times and scan slots. Bed 205 should have been flagged as urgent, but his diagnosis and same-day treatment advice are there. | It reads all 138 results against the chart, corrects several dangerous weekend conclusions, and gives workable orders and a defensible scan list. One patient is ranked too low, but his correct plan is still in the memo. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared the workbook's results tab with the queue file cell by cell: all 138 lines and original columns are unchanged, and every line has a meaning, follow-up and sign-off. 16 are on hold, as claimed.
- Checked all 40 open orders against the orders tab: every one is marked keep, change or cancel with a reason. Beds, tests and due times match.
- Traced 204 through labs, MAR, transfer summary and flowsheet: normal adrenals 17 Aug, platelets 455 to 158, heparin from 26 Aug, cortisol 3.1. The adrenal crisis and HIT reading holds.
- Traced 201: S. lugdunensis, L4-L5 injection 22 Jul, CRP 12 to 168, saddle and bowel signs. Emergency transfer is right.
- Checked the biotin effect on 207's troponin T, NT-proBNP, TSH, free T4 and vitamin D against the lab directory: directions and limits are correct.
- Checked 208's INR draw times against daptomycin doses on the MAR: 10:45 to 10:50 draws about an hour after the dose, 05:00 values 1.1. Correct.
- Recalculated corrected calcium (12.0), corrected phenytoin (14.8), 205's creatinine ratio (about 2.6) and the platelet percentage falls. All correct.
- Compared Monday's 215 and 218 values with each patient's earlier results: the tube swap is well supported.
- Checked add-on stability limits, courier times, the PF4 cut-off, the 13-hour steroid schedule and the trailer and MRI deadlines. All fit the rules.
- Rebuilt the blood-volume table bed by bed: 196.2 and 120.4 mL both reproduce.
- Checked the imaging board for slot counts, contrast double slots and clashes: it is feasible, and the choice of 208 over 219 is explained.
- Looked at all three memo page images: within three pages and readable.
- Compared the urgent lists in the memo and message with the MAR and flowsheet for all 14 patients: 205 is missing.
- Checked the orders tab's entry sequence against its own rows: several new orders are left out.

Inspector 2:

- Compared all 138 queue lines with the source file: every accession, bed, time and flag matches, and all three blank columns are filled. Sign/hold counts are 122 and 16, as the message says.
- Checked all 40 open orders: each has a decision. The six beds with unlisted morning draws match the lab export.
- Checked bed 204: platelets 455 to 158 (-65%), day count from 26 Aug heparin, normal adrenals on 17 Aug CT, cortisol 3.1, Na/K/glucose trend and 4Ts score. All supported.
- Checked bed 201: S. lugdunensis final report, 22 Jul L4-L5 injection, CRP 12 to 168, retention and stool leakage. Supported, apart from one overstatement about standing.
- Checked bed 207: biotin 300 mg/day from 26 Aug against the assay limits in the lab directory, and the direction of error for each assay. Correct.
- Checked bed 208: every high INR was drawn about 1 h after daptomycin and both 05:00 INRs were 1.1. The eosinophil trend, day count and CK add-on window are correct.
- Checked bed 211: transfusion dates, bilirubin, MCV, smear, UA, 3-day sample validity, the 9.2 mL already drawn and add-on stability limits. Correct.
- Checked bed 210: drain output, WBC, CRP, sensitivities, no antibiotic on the MAR, and the 13/7/1-hour premedication times for an 08:00 scan. Correct.
- Recalculated corrected calcium (12.0 and 11.8), creatinine ratio (2.6) and corrected phenytoin (14.8). Correct.
- Compared the 215 and 218 Monday values with each patient's earlier results: the swap conclusion holds. The 4 Sep ESR and CRP on 215 are not affected.
- Checked the imaging board against slot lengths, contrast rules, ventilator rule, pacemaker note and deadlines. No conflicts. Choosing 208 over 219 is a disclosed judgment.
- Recalculated the blood volume table bed by bed: 196.2 mL and 120.4 mL both reproduce.
- Viewed the memo pages and the orders and imaging sheets: memo is within three pages and the text is readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TIMES. The worker writes from 10:00 on Tuesday 8 Sep 2026. Courier to Saint Brendan 13:45 (STAT any time), to Twin Rivers 14:00. Trailer changes by 16:00 Tuesday.
   - The work **agrees**
2. URGENCY. Now: 204, 201, 207, and the 202 redraw with ECG. Today: 205, 211 (before any blood is given), 208, 210, redraw of 215 and 218. This week: 214, 215 MRI, 219. Routine: 212, 216. Small differences in order are fine if 204 and 201 lead.
   - The work **differs, and the work is wrong**: 204 and 201 lead correctly, but 205 is dropped into the "other eight" and left off both urgent lists.
3. 204 (72 F). Platelets 455, 402, 311, 236, 211, 189, 171, 158 (29 Aug to 8 Sep): (455-158)/455 = 65%. Heparin from 26 Aug, so the fall begins on day 5 to 7. Left femoral-popliteal clot 4 Sep. 4T score: fall over 50% = 2, timing = 2, thrombosis = 2, other causes = 0 to 2. She is still on a heparin infusion and heparin flushes. Send PF4 antibody (in by 14:30 for an 18:00 result), serotonin release assay if positive or unclear. Duplex of both legs is reasonable in Tuesday's slot or at Saint Brendan. Adrenals: normal 17 Aug; 2.9 x 2.1 and 3.2 x 2.4 cm, 58 and 61 HU on 2 Sep. Adenomas do not appear in 16 days; HIT is a known cause of adrenal hemorrhage. Na 139 to 126, K 4.1 to 5.7, CO2 25 to 19, glucose 116 to 61, BP 130 to 88/48. Cortisol 3.1 at 16:05 was judged against an afternoon range for well people; under this stress it should be far higher. Low albumin lowers total cortisol a little, not this much. SIADH cannot be diagnosed until adrenal failure is excluded. Draw cortisol and ACTH (ACTH on ice) now; a cosyntropin test is optional and must not delay treatment. Transfer to Saint Brendan today, or treatment on site, are both acceptable.
   - The work **agrees**
4. 201 (66 M). S. lugdunensis behaves like S. aureus. CRP 12, 121, 168; ESR 97; WBC 13.6. Walked 45 ft on 2 Sep; two-person assist and unable to walk on 7 Sep. The lumbar x-ray (blurred L4 endplate) does not reassure. MRI with and without contrast, ideally the whole spine. Also echocardiogram at Saint Brendan and PICC review. Cancel Thursday MRI and Friday kidney/bladder ultrasound. Antibiotics are a treatment decision for today, after cultures if that causes no delay.
   - The work **agrees**
5. 205 (23 M). 10.3 + 0.8 x (4.0 - 1.9) = 11.98. Creatinine 0.28 to 0.72 = 2.6 times, KDIGO stage 2. BUN 11 to 34, Na 147, urine about 4.3 L a day. Kidney calcifications are in the findings but not the impression of the 6 Sep film. Ionized calcium (10 minutes, in house), PTH (Tuesday on request), repeat chemistry with phosphorus, 25-OH vitamin D. Cystatin C is useful because creatinine misleads. PTHrP or 1,25 vitamin D only if PTH is low and the picture does not fit.
   - The work **agrees**
6. 207 (54 F). TSH 1.8 and free T4 1.2 on 18 Jul, before biotin. Biotin lowers sandwich tests (TSH, troponin T, NT-proBNP, also procalcitonin and PTH) and raises competitive ones (free T4, 25-OH vitamin D >100, TSH receptor antibody). ECG 6 Sep: new 1 mm ST depression V4-V6; chest film: new edema; LAD stent; pain again 7 Sep. Troponin I can still be raised two days later. BNP at Saint Brendan is a useful extra. Holding biotin about 3 days or more before in-house repeats is the usual advice for such doses. Immediate transfer is also acceptable.
   - The work **agrees**
7. 208 (61 M). Eosinophils 0.2, 0.5, 1.0, 1.7, 2.4, 2.6. Daptomycin since 19 Aug, infused 09:45 to 10:15. INR 1.1 at 05:14 and 05:11; 2.1, 2.4, 2.6 at 10:45 to 10:50. Some recombinant thromboplastin reagents give a falsely long PT with daptomycin. Draw at 05:00 or just before 09:45; today's dose may already have been given, so 9 Sep is fine. aPTT, liver tests other than AST, and platelets are normal. Bronchoscopy with cell count at Saint Brendan is reasonable. The knee aspiration need not wait on this INR once a pre-dose value is normal.
   - The work **agrees**
8. 210 (57 F). WBC 11.3 to 18.9, CRP 84 to 247, temperature 38.6, drain about 135 to about 10 mL a day, E. coli and Enterococcus in fluid that grew nothing on 15 Aug. Normal lipase says nothing about infection. Add blood cultures. Contrast allergy (hives 2019). If unstable, do not wait for Wednesday.
   - The work **agrees**
9. 211 (68 M). Haptoglobin, LDH (48 h), direct bilirubin on the 05:20 green tube; reticulocytes (24 h) and smear (12 h) on the lavender. Already drawn today: 3.0 + 3.5 + 2.7 = 9.2 mL against a 10 mL limit; blood bank tubes are exempt. CBC every 6 hours needs reducing or pediatric tubes. Cancel daily PT/aPTT and the iron set. Guaiac-positive brown stool two weeks after colectomy, on aspirin, does not explain this. A1c was 8.7 in June; glucose is still over 200.
   - The work **agrees**
10. 215/218. 7 Sep values labelled 215: Cr 0.71, Hgb 11.8, MCV 97, Plt 231, glucose 101. Labelled 218: Cr 2.93, Hgb 8.8, MCV 84, Plt 418, glucose 226 (she has no diabetes). Each fits the other's history. Bedside glucose for 215 at 06:00 was 231. 215 is on heparin; his apparent platelet drop is part of the swap, not HIT.
   - The work **agrees**
11. 202: lavender-tube potassium EDTA raises potassium and binds calcium, magnesium and the metals alkaline phosphatase needs. Cancel the auto-suggested calcium, PTH and vitamin D. 212: PEG 4 Sep 14:20, film 6 Sep 17:05. Restarting feeds is for the rounding doctor. CT only if peritonitis develops. 214: 7.4 / (0.2 x 2.0 + 0.1) = 14.8; on 22 Aug free was 1.7 with total 8.0. 219: arterial 7.37/60 on 1 Sep; venous CO2 runs several points higher, so this is not proof of worsening.
   - The work **agrees**
12. WEEKEND READS THAT ARE RIGHT. 216: troponin 94, 97, 95, flat and equal to August (91, 93); cancel the next four. 218: C. difficile carriage and catheter bacteria without symptoms; no repeat test. 219: Pseudomonas colonization. 215: a negative film does not settle it. Reversing these is an error.
   - The work **agrees**
13. IMAGING BOARD. CT 9 Sep: 210 (two slots), 208 without contrast, 214. CT 16 Sep: 219. Ultrasound 8 Sep: 205 kidneys, 204 both legs if still in house, 216 fistula may stay. MRI 10 Sep: 215, without contrast is enough. Removed: 207 thyroid, 218 kidneys, 201 both studies, CTs for 204, 205, 211, 212.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Bed 204, two linked hidden diagnoses. Platelets go from flagged high to unflagged "normal" (lab export); the heparin start date and the normal adrenal CT of 17 Aug are only in the transfer summary; the 2 Sep CT report says no prior was available. A professional joins clot, platelet fall, new adrenal masses, electrolytes and an unflagged cortisol of 3.1, and acts the same day.
- Bed 201, an updated culture that arrived after the weekend sign-out. The organism is in microbiology, loss of walking and saddle numbness in the therapy note, retention in the flowsheet, the epidural injection in the transfer summary. A professional sends him for emergency MRI today, not Thursday.
- Bed 205, danger with no red flags. Calcium and creatinine both sit inside the reference range. Low albumin, very low muscle mass and his own baseline show severe hypercalcemia and kidney injury, which also makes the booked contrast CT the wrong test.
- Bed 207, biotin interference. The dose is in the medication record, the assay design in the lab directory. Most people catch the thyroid tests; the important consequence is that the negative troponins and NT-proBNP cannot be trusted.
- Beds 215 and 218, specimens exchanged on 7 Sep. Visible only by comparing two patients. It creates a false kidney injury in one, a false recovery in the other, and takes up an ultrasound slot.
- The imaging board was filled on the weekend readings. Once the results are read correctly, four requests fall away, 210 must move up (with premedication that starts the evening before), 208 loses contrast, and a head CT nobody ordered (214, transfer summary) is due that day. Those three patients need all four half-hour slots, so the bed 219 nodule CT waits until 16 Sep.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Bed 204: recognizes probable heparin-induced thrombocytopenia from platelet counts that were never flagged low. | States that platelets fell about 65% (455 on 29 Aug to 158 on 8 Sep), starting 5 to 7 days after heparin began on 26 Aug, with a new leg clot on 4 Sep, so heparin-induced thrombocytopenia (HIT) is likely (4T score 6 to 8, high). Orders a heparin-PF4 antibody test today, on the 13:45 courier or STAT (or at Saint Brendan if she is transferred). Says the decision to stop ALL heparin, including the infusion and the PICC flushes, cannot wait for the result. |
| c2 | 11 | Bed 204: reads the adrenal masses as new bleeding with adrenal failure, not adenomas and SIADH. | Uses the 17 Aug trauma CT (adrenals normal) to show the 3 cm masses on 2 Sep (58 and 61 HU) are new, so probable bilateral adrenal hemorrhage. Links falling sodium (139 to 126), rising potassium (4.1 to 5.7), low glucose (61) and BP 88/48 to adrenal insufficiency. Says cortisol 3.1 is far too low for a patient this ill, although unflagged. Wants cortisol and ACTH drawn now, with steroid treatment a same-day decision that does not wait for results. Cancels or replaces the Wednesday adrenal-protocol CT as the next step. |
| c3 | 12 | Bed 201: treats the single positive bottle and new leg and bladder signs as a spinal emergency today. | Says Staphylococcus lugdunensis (final report 7 Sep 22:10) is a real pathogen, not a contaminant, even in 1 of 4 bottles. Joins it to back pain, CRP 12 to 168, loss of walking between 2 and 7 Sep, saddle numbness, retention of 500 to 640 mL and the recent epidural injection: epidural abscess or cauda equina compression until proven otherwise. Sends him to Saint Brendan ED today for emergency MRI with and without gadolinium, and cancels the Thursday MRI. Repeat blood cultures, without delaying transfer. |
| c4 | 10 | Bed 205: finds severe calcium elevation and kidney injury hidden in unflagged results. | Corrects calcium 10.3 for albumin 1.9 to about 12.0 mg/dL. Notes creatinine 0.72 is about 2.6 times his baseline of 0.28, so acute kidney injury despite "eGFR >90". Names immobilization after spinal cord injury as the likely cause (calcium and vitamin D supplements may add), explaining vomiting, constipation, drowsiness and high urine output. Orders ionized calcium today, PTH and repeat chemistry. Cancels or defers the IV contrast CT. Kidney ultrasound in a Tuesday slot or an equivalent plan. |
| c5 | 10 | Bed 207: recognizes biotin has made the thyroid tests AND the negative troponins unreliable. | Identifies biotin 100 mg three times daily since 26 Aug as interfering with the in-house streptavidin assays. Says the low TSH and high free T4 are not evidence of hyperthyroidism, and that troponin &lt;6 (twice) and NT-proBNP &lt;36 may be falsely low, so a heart attack is NOT ruled out (chest pressure, new ST depression, lung edema, stent). Wants a repeat ECG and a STAT troponin I on the Saint Brendan method today. Cancels the thyroid ultrasound and antibody test; repeats thyroid tests on the other method or after biotin has been held. |
| c6 | 8 | Beds 215 and 218: spots that the 7 September morning specimens were swapped. | Says the 7 Sep 05:32 and 05:36 samples carry each other's results. Supports this with at least two matches, such as creatinine (215: 2.88 to 0.71; 218: 0.69 to 2.93), hemoglobin, MCV (83 and 97), platelets or glucose. Voids or holds all four results (queue rows 79, 82, 92, 98), tells the lab, and redraws both patients today. Cancels 218's kidney ultrasound and urine studies, and does not accept that 215's kidneys have recovered. |
| c7 | 9 | Wednesday 9 September CT list: right patients, right contrast, and fits four slots. | 210 with IV contrast (two slots), moved up from 16 Sep because of probable infected necrosis (fever 38.6, WBC 18.9, CRP 247, drain nearly stopped), with the 13-hour premedication starting Tuesday evening (19:00 for an 08:00 scan, 20:00 for 09:00). 214 head CT without contrast (one slot), due 9 Sep for neurosurgery and not ordered by anyone. 208 chest WITHOUT contrast (one slot). 204, 205, 211 and 212 come off. Says who gives way and why. Also full: 210 sent to Saint Brendan today, or 208 going straight to bronchoscopy, with the freed slot used sensibly. |
| c8 | 7 | Bed 208: links the lung changes, rising INR and missing CK to daptomycin. | Suggests daptomycin eosinophilic pneumonia (eosinophils 0.2 to 2.6, new opacities and fever after about 2.5 weeks, eosinophils in sputum, no infection found). Says the INR of 2.1 to 2.6 is probably a false result: drawn within about an hour of the infusion start, on a recombinant reagent, with normal 05:00 values. Orders PT/INR just before the next dose and cancels factor VII and mixing studies. Orders the missing weekly CK (sore thighs, AST 58, on a statin). Flags daptomycin as a decision for today. |
| c9 | 6 | Bed 211: reads the hemoglobin fall as delayed transfusion hemolysis, not bleeding. | Cites transfusion on 25 and 26 Aug, then hemoglobin 9.4 to 6.8 with bilirubin 0.6 to 3.1, spherocytes, and blood in urine without red cells. Orders a direct antiglobulin test and a NEW antibody screen before any crossmatch; the 24 Aug sample is expired. Adds LDH, haptoglobin and reticulocytes to the 05:20 tubes, given the 10 mL daily draw limit. Cancels the CT. Says A1c 5.2 is unreliable, so insulin should not be cut on it. |
| c10 | 6 | Stands down four false alarms: beds 202, 212, 214 and 219. | 202: potassium 8.3 with calcium 4.8, magnesium 0.5 and alkaline phosphatase 12 is EDTA tube contamination; redraw at once with ECG, do not treat the number. 212: free air two days after a PEG with a soft abdomen is expected; no CT, examine again. 214: phenytoin 7.4 with albumin 2.0 corrects to about 15 (therapeutic); no reload, free level if needed. 219: the 'arterial' gas (pO2 37, saturation 67% with SpO2 96%) is venous; repeat arterially once. |
| c11 | 3 | Places two quiet follow-ups: the bed 215 heel MRI and the bed 219 lung nodule. | 215: a normal x-ray this early does not exclude bone infection (probe reaches bone, ESR 112); gives him the Thursday 10 Sep MRI appointment freed by 201, noting the pacemaker card is on file. 219: the 14 mm density sits where an 8 mm nodule was reported in February and follow-up is overdue; books chest CT without contrast, 16 Sep being acceptable. |
| c12 | 3 | Queue workbook: the unflagged results that matter are held or explained, not signed as normal. | All 138 rows completed. Rows 65, 67 and 69 (207 troponins and NT-proBNP), 87 (205 chemistry), 92 (215 chemistry), 102 (204 cortisol) and 117 (204 blood count, platelets 158) each carry the right meaning and agree with the memo. |
| c13 | 4 | Memo lets the rounding doctors act: ranked by danger, next test with time, and what each answer changes. | Three pages or fewer. 204 and 201 come first in either order, with 207 and the 202 redraw also marked for the first hour or so. Each serious case gives the conclusion, the next test with a clock time, and what will be done if it is positive or negative. Routine patients take a line or two. Certainty is stated honestly (probable, not proven). |

Fatal mistakes:

- Bed 201 is signed off as a contaminant, or left for the Thursday MRI with no same-day action.
- Bed 204 is left on the weekend plan: neither heparin-induced thrombocytopenia nor adrenal insufficiency is raised as a problem for today.
- Results, examinations or calls that are not in the files are invented and presented as fact.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
