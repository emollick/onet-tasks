# Rebuild a heart and lung lab's schedule

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Cardiovascular Technologists and Technicians](../README.md) › demanding assignment for O\*NET task 15234

> **O\*NET task:** Perform general administrative tasks, such as scheduling appointments or ordering supplies or equipment.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Schedule two weeks of heart and lung tests for a small lab, with call instructions, dose and supply orders, and a memo explaining who waits. |
|:---|:---|
| Employer (invented) | Town Branch Cardiopulmonary Diagnostics, Lexington, KY |
| To hand over | Excel workbook and one-page Word memo |
| Time a person needs from scratch | **12 hours** (three estimates: 11, 12, 13) |
| Left for a person after the AI | **32 minutes**, so 95.6% of a person's time is saved (three judges: 21 minutes, 32 minutes, 38 minutes) |
| Mistakes that matter | **5** |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket OPS-3316**  
> **Opened:** Friday, May 15, 2026, 7:48 am  
> **From:** Delia Bell, Operations Manager, Town Branch Cardiopulmonary Diagnostics  
> **Assigned to:** Lead tech, scheduling desk  
> **Subject:** Rebuild the schedule, May 18 to 29
>
> Good morning! So the camera is back up as of yesterday (hooray), and now we have everybody who got bumped while it was down plus two weeks of new orders, and Dr. Sorensen has been trading days on me. I need you to build the schedule for Monday 5/18 through Friday 5/29. We are closed the 25th for Memorial Day.
>
> What I'm after:
>
> 1. One Excel workbook with
>    - the schedule, every appointment in date and time order, with chart number, test, tech and room. Include the ones already on the books so it's all in one place.
>    - a call sheet, one entry per patient, that the front desk can read from word for word. They start dialing this afternoon.
>    - the isotope dose order for each nuclear day, and the supply order to get us through the 29th
>    - anybody who is not getting a regular appointment, with the reason, who has to do what next, and by when
> 2. A one-page Word memo to me and Dr. Sorensen with what you decided and what you need from us. He's good about picking up his cell today, but he'd rather get one list than ten calls.
>
> Everything I have is in the folder: open orders, what's already booked, intake sheets, calendar, the scheduling guide, auths, stock count, Holter log, the nuclear pharmacy sheet, and two emails that came in after I did the calendar.
>
> Oh, and Frankfort Heart has called me twice about 205377. It's marked urgent and he leaves on a cruise on the 30th, so please look after him if you can. I doubt everybody fits on the camera. If somebody has to wait I'd like to be able to explain why it was them.
>
> If something is only penciled in, say so and say what it's waiting on. Chart numbers only, please, no names.
>
> I'm in and out today, so just go with your best judgment and write down what you assumed. Thank you, you're a lifesaver! There are donuts in the break room, by the way.
>
> Delia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [already\_booked.csv](inputs/already_booked.csv) · CSV table, 1 KB
- [email\_Sorensen\_coverage.eml](inputs/email_Sorensen_coverage.eml) · email, 1 KB
- [email\_body\_box\_service.eml](inputs/email_body_box_service.eml) · email, 1 KB
- [holter\_log.csv](inputs/holter_log.csv) · CSV table, 1 KB
- [intake\_sheets.pdf](inputs/intake_sheets.pdf) · PDF, 34 KB
- [nuclear\_pharmacy\_ordering.pdf](inputs/nuclear_pharmacy_ordering.pdf) · PDF, 3 KB
- [open\_orders\_2026-05-14.xlsx](inputs/open_orders_2026-05-14.xlsx) · Excel workbook, 11 KB
- [prior\_auth\_status.csv](inputs/prior_auth_status.csv) · CSV table, 2 KB
- [scheduling\_guide\_rev14.docx](inputs/scheduling_guide_rev14.docx) · Word document, 38 KB
- [staff\_calendar\_May18-29.xlsx](inputs/staff_calendar_May18-29.xlsx) · Excel workbook, 6 KB
- [stock\_count\_2026-05-14.xlsx](inputs/stock_count_2026-05-14.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_Schedule\_May18-29.docx](output/Memo_Schedule_May18-29.docx) · Word document, 38 KB
- [Schedule\_May18-29\_2026.xlsx](output/Schedule_May18-29_2026.xlsx) · Excel workbook, 45 KB

Memo\_Schedule\_May18-29.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_Schedule_May18-29.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Delia, the schedule workbook and the one-page memo are done. The schedule has 63 appointments for 54 patients, with 8 marked P (penciled) and what each is waiting on. No calls or orders have been made yet.
>
> **Call these four this morning, before the front desk starts**
> - **204187:** his chest tightness now comes on at rest and wakes him up. He needs 911 or the ER now, not a stress test.
> - **202203:** his 5/13 ECG shows a serious heart block (Mobitz II), and he nearly passed out last week. He needs to be seen today, and the stress drug ordered for him isn't safe.
> - **205976:** her calf may have a clot. She needs a scan or the ER today, not next week.
> - **203014:** he had stroke-like symptoms on 5/12. He's booked first thing Monday, but Dr. Sorensen should say whether he can wait.
>
> **By 2:00 today**
> - **Monday's camera patients:** the front desk needs a yes from 206248, 204952 and 203308 by 1:30, so please have them start dialing at noon.
> - **Isotope doses:** Monday's order is due at 2:00.
> - **Supply order:** our aminophylline, which reverses the stress drug, is expired. If the order goes in late, we also run short of methacholine for 5/26.
>
> **Frankfort Heart and 205377**
> - He doesn't have a camera slot. There are 15 slots, and the patients we can safely test need 17.
> - The slots went to people with symptoms, a surgery or transplant date, or a booking we had to move. He feels well, and this is a yearly check.
> - He's first on standby, most likely for Thursday 5/28. He gets a yes or no by 4:30 on Tuesday 5/26.
> - 201864 also waits, for the same reason.
> - The "Camera slots" sheet has wording you can use if anyone asks why.
>
> **What I need from you and Dr. Sorensen**
> - **Dr. Sorensen:** his questions are in one list in the memo. The two about stopping heart medicines need answers by Monday at 3:00.
> - **Dr. Cooper:** please ask him today to sign 202382's breathing test by the end of Tuesday. The calendar has him away that day, and the tumor board meets Wednesday at 7:00 am.
>
> I wrote the patient prep from the intake sheets and usual lab standards. The "Assumptions" sheet lists what I assumed, including the inhaler holds Dr. Cooper should look over by Monday.
>
> Files are in /work/output:
> - Schedule_May18-29_2026.xlsx
> - Memo_Schedule_May18-29.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **21 minutes**. The schedule, orders and urgent warnings are sound. But staff start phoning today, and the script gives insulin and inhaler instructions no doctor has approved, and presents one conditional test as a firm booking.
  - Mark the insulin instructions for patients 202870 and 204466 as not to be read out until Dr. Sorensen approves them, with a follow-up call once he does. (6 minutes)
  - Ask Dr. Cooper to check the inhaler instructions today, not Monday, and hold 202382's call until he answers, because that patient stops his inhaler after Saturday. (4 minutes)
  - Mark 205147's Tuesday 5/26 asthma test as penciled, waiting on Friday's results, tell him it could be cancelled, and correct the penciled count in the workbook and memo. (8 minutes)
  - Add a named person and time to the action list for telling 206355, who may have tuberculosis, that his test is on hold and to stay away. (3 minutes)
- **32 minutes** (counts). The schedule, orders and urgent patient warnings are sound and follow the clinic's rules. But staff read the call sheet word for word this afternoon, and a few entries would give unapproved medicine instructions or leave patients uninformed.
  - Mark the insulin instructions for patients 202870 and 204466 as on hold, so callers do not read them out until Dr. Sorensen has approved the timing. (10 minutes)
  - Move Dr. Cooper's inhaler check to today, before calls start, because patient 202382 must stop his inhaler after Saturday for Monday's test; correct the memo and assumptions. (5 minutes)
  - Assign someone to phone patient 206355, who may have tuberculosis, today to say his test is on hold and he should not come in. (5 minutes)
  - Mark patient 205147's Tuesday 5/26 asthma test as penciled, waiting on Friday's breathing results, tell him it may be cancelled, and correct the penciled list and counts. (12 minutes)
- **38 minutes**. The schedule, dose order and supply order hold up, and urgent patients were caught. A few call instructions would go out before a doctor approves them, and one possibly infectious patient has nobody assigned to call him.
  - Mark the two insulin patients' calls (202870, 204466) so the front desk does not read the insulin instructions until Dr. Sorensen approves them today. (10 minutes)
  - Assign a named person to phone 206355, the possible tuberculosis patient, today: his test is on hold and he must not come in. (5 minutes)
  - Change Dr. Cooper's inhaler check from Monday to today, before calls go out, because 202382 is told to stop his inhaler after Saturday's dose. (5 minutes)
  - Mark 205147's Tuesday asthma test as penciled, waiting on Friday's breathing results, tell him it may be cancelled, and correct the penciled counts. (10 minutes)
  - Offer 205377 the camera space that may open Wednesday 5/27 if 205912's second visit is dropped, and change his final-answer date and call wording. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo asks Dr. Sorensen to approve insulin timing for two diabetic patients (202870, 204466), but the call sheet has the front desk read those instructions today as final. They should be held until he says yes, as was done for two other patients. *(reasoning or advice)*
2. The call sheet says the lead tech is calling 206355, who may have tuberculosis. The action list only has the lead tech call his clinic. Someone should be assigned to tell him his test is on hold and to stay away. *(missing)*
3. Dr. Cooper is asked to check the inhaler instructions by Monday. Patient 202382 is told today to stop his inhaler after Saturday and is tested Monday at 9:30 for a cancer meeting. The check was needed today, before the calls. *(reasoning or advice)*
4. The Tuesday 5/26 asthma test for 205147 goes ahead only if Friday's breathing results are good enough, yet it is listed as an ordinary booking. It should be marked penciled with what it waits on, and he should be told it could be cancelled. *(missing)*
5. 205377, the patient Delia asked to have looked after, gets a final yes or no on Tuesday 5/26. Another camera space (205912's second visit) may open by Wednesday noon, still in time to use. The plan never connects that space to him. *(reasoning or advice)*

The verdict: A strong, clash-free schedule that catches the dangerous cases, shares the camera fairly and gets the dose and supply orders right. Some follow-through is loose: a few medicine instructions go out before a doctor approves them, and nobody is assigned to call the possible tuberculosis patient.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | better | better |
| What it does best | It spots the patients who are unsafe to test or need help today, and fits everyone else around doctors, equipment, authorizations and drug stock. | It catches the dangerous patients hidden in routine orders and builds a workable two-week schedule with correct isotope doses, supplies and fair camera ranking. | It spots the patients who are unsafe to test or need care today, and fits everyone else into a workable, conflict-free two-week schedule. |
| What holds it back | Some medicine instructions, for insulin and inhalers, would be read to patients as final before the doctors asked to check them have answered. | Some call scripts run ahead of doctor sign-off, notably insulin timing and an inhaler hold, and nobody is assigned to call the possible tuberculosis patient. | Some medicine instructions go to patients before the doctors approve them, and nobody is assigned to call the possible tuberculosis patient. |
| Why this grade | The schedule works, the dose and supply orders add up, and dangerous cases are caught with clear next steps. A few follow-ups and doctor checks are loose, but a phone call fixes them. Most professionals would miss more. | Everything requested is there and usable today. It spots emergencies, unsafe tests, expired reversal drug and staffing changes most schedulers would partly miss. The gaps are loose follow-ups fixable with a few quick calls. | The schedule, orders, call scripts and memo are usable today and catch dangers many working techs would miss. The gaps are a few approvals and calls out of order, fixable with quick edits before dialing starts. |

<details>
<summary>1 report that did not hold when checked</summary>

- It says a late order would make regadenoson arrive too late for Wed 5/20. That is true only for aminophylline. There is enough good regadenoson on the shelf for 5/20.
  - Dropped: The sentence holds: an order counted from Monday arrives late Wednesday, usable Thursday. Shelf stock covers 5/20, but the stated arrival is not wrong.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the constraints from the guide, calendar and both emails. Dr. Sorensen out 5/19, in 5/20 until 3:30, gone 12:30 on 5/28, and box/DLCO service 5/19-20 are all applied correctly.
- Overlap check by code on all 63 rows: no tech, room or patient is double-booked outside the normal nuclear overlap.
- Counts: 63 appointments, 54 patients, 8 marked P. The call sheet has 63 unique entries covering every scheduled or declined patient.
- Camera demand: 16 testable patients need 17 slots against 15 available. 205377 and 201864 waiting is supported by the intake sheets.
- Clinical traps are all caught: unstable angina 204187, Mobitz II 202203, possible DVT 205976, TIA 203014, possible aortic stenosis 203190, possible TB 206355, over table limit 204730, FEV1 44% 203429, paced 203655, LBBB 202788, Aggrenox 202946.
- Authorizations: dates and codes match prior\_auth\_status.csv. The 205760 wrong code, the missing Holter lines for 204544 and 204321, and the 206248 expiry of 5/19 are handled.
- Dose order: 28 unit doses. Activities, injection times and cutoffs match the pharmacy sheet, including the Memorial Day cutoff and Joe's day off.
- Supply order recalculated: regadenoson 10, aminophylline 4, methacholine 3, patch kits 3, 20 G IV 1, stress electrodes 7, gel 2, PFT filters 2. All correct, and expired lots are excluded.
- Holter unit rotation (H-01 and H-02), the Medicaid ride lead time and the interpreter hours all work.
- Call sheet arrival times, durations, fasting, caffeine and inhaler-hold times checked against the schedule and intake sheets. They are consistent.
- Call sheet gating: 205540 and 202946 wait for the doctor's OK. 202870 and 204466 do not.
- Memo is one page and readable, and its figures match the workbook. No patient names appear.

Inspector 2:

- Rebuilt the main answers from inputs/: 15 camera slots on 5 days (5/18, 20, 21, 26, 28), 16 testable patients needing 17 slots, so 205377 and 201864 wait. The work matches.
- Code check of all 63 appointments: 54 patients, 8 penciled, in date and time order, guide durations correct, no real tech, room or patient clashes.
- Every open order is either booked or explained, and booked orders match chart and test except the flagged changes (203655, 202788, and day 2 of 205912).
- Physician, staff, interpreter, body box, dialysis, Medicaid ride and authorization limits checked against the calendar, emails and auth file: all met or flagged.
- Safety catches checked: 204187, 202203, 205976, 203014, 203190, 206355, 204730, 203429, 203655, 202788, and the expired aminophylline. All were found and handled.
- Dose order: 28 unit doses, with correct activities, injection times and cutoffs, including the Memorial Day cutoff.
- Supply order recalculated: regadenoson 10, aminophylline 4, methacholine 3, patches 3, 20 G IV 1, stress electrodes 7, gel 2, PFT filters 2. All correct, and the arrival dates are correct.
- Call sheet: all arrival times and 'allow' times match the schedule. Medicine holds (Anoro, Trelegy, Advair, Symbicort, Spiriva, Combivent, Aggrenox, metoprolol) give the intended hours off.
- Holter turnaround for H-01 and H-02 follows the guide's return rule.
- Memo fits one page. Page images checked were readable, with no cut-off text. No patient names found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. NOT BOOKED (9 patients): 204187 rest pain, emergency evaluation today; 205976 possible leg clot, scan or ER today (an opening in the lab on Friday 5/15 is also fine); 202203 Mobitz II, physician today; 203429 FEV1 44%; 206355 possible tuberculosis; 204730 over table limit; 205377, 201864, 206015 no symptoms. NUCLEAR NEEDS: 203308, 206248, 204952, 205540 (exercise); 203655, 202788, 202946, 202511, 204466, 205083, 203871 (regadenoson, one slot each); 205912 (regadenoson, two slots). Total 13. Open slots: 3 on 5/18, 3 on 5/20, 1 on 5/21 (slot A; 203902 and 205266 hold B and C), 3 on 5/26, 3 on 5/28. Total 13. 206248 must go Monday because his authorization ends 5/19. 205540 cannot come Monday. ACCEPTABLE ALTERNATIVES: any dates that meet the same limits. 202788 may be kept off the schedule until the order changes; then one slot is spare and may go to a waiting patient with an explanation. A worker who keeps the 203190 treadmill off the schedule entirely is also right. Monday regadenoson supported by a documented loan of in-date aminophylline earns half of c3. 204098 cannot come 5/18, so 5/26 or later is the only safe choice; the eye surgeon's visit on 5/20 does not change that. OTHER POINTS: 205760 has authorization for a plain echo (93306) but needs stress echo (93351); penciled for 5/26 after a correction requested today. 206233 Holter authorization is pending until 5/22, so week 2. 206190 needs the Swahili interpreter, Thursday 9:00 to 12:00, and on 5/21 only Carmen can do it. 202654 needs echo, PFT and walk in one day, not before 10:00, on a day the body box works. 206077 at 2:45 or later until 5/26. Monitors go on after the echo or treadmill: 204321, 203977, 206120. 202870 is a fasting abdominal study on insulin, so first slot of the day. Only two Holters are usable: H-02 now, H-01 from 5/19. H-03 is lost and H-04 is at repair. USUAL STANDARDS: regadenoson, no caffeine 12 to 24 hours. Before methacholine: albuterol 6 hours, formoterol 36 hours, tiotropium 7 days. Two-day imaging is preferred above BMI 35 or about 250 lb. PFT waits a week after eye surgery. SUPPLY ORDER on the reference schedule: regadenoson 10 uses + par 4 - 4 usable = 10; methacholine 3 + 1 - 1 = 3; patch kits 4 + 2 - 3 = 3; aminophylline to par 4; IV catheter 20 G 1 box; stress electrodes 7 bags; ultrasound gel 2; PFT filters 2 cases. Nothing else is below its reorder point. ISOTOPE DOSES: 5/18 6, 5/20 6, 5/21 6, 5/26 5, 5/28 5, total 28. Order cutoffs, 2:00 pm: Fri 5/15, Tue 5/19, Wed 5/20, Fri 5/22 (Joe Black is off that day, so send it Thursday or assign someone), Wed 5/27. ONE VALID SCHEDULE (checked by computer for clashes; existing fixed bookings not repeated): 5/18: 7:15 204952 nuclear slot A; 7:30 204321 echo (Zachary); 7:30 203014 carotid (Carmen); 7:30 205685 spirometry (Justin); 7:30 205330 patch (Jacob); 7:45 203308 nuclear slot B; 8:15 206248 nuclear slot C; 8:15 204877 carotid (Carmen); 8:15 203760 full PFT (Justin); 8:30 204603 echo (Zachary); 8:30 204321 Holter (Jacob); 9:00 201990 AAA screen (Carmen); 9:30 205418 echo (Zachary); 9:30 202067 full PFT (Justin); 9:45 203977 bubble echo (Carmen); 10:30 202654 echo (Zachary); 10:45 205147 full PFT (Justin); 11:00 203190 echo (Carmen); 11:15 203977 patch (Jacob); 12:45 202654 full PFT (Justin); 12:45 201733 echo (Zachary); 12:45 205604 venous reflux (Carmen); 13:00 206120 treadmill (Jacob); 13:45 206120 patch (Jacob); 13:45 205891 echo (Zachary); 14:00 202654 walk (Justin); 14:15 205229 treadmill (Jacob); 14:30 202382 full PFT (Justin); 14:45 206077 echo (Carmen); 15:00 203542 treadmill (Jacob) | 5/19: 7:30 202870 mesenteric (Carmen); 7:30 204544 Holter (Jacob) | 5/20: 7:15 204466 nuclear slot A; 7:45 203655 nuclear slot B; 8:15 205540 nuclear slot C; 13:00 204019 stress echo (Carmen) | 5/21: 7:15 202946 nuclear slot A; 7:30 203246 full PFT (Justin); 9:00 206190 echo (Carmen); 11:15 202946 segmental pressures (Carmen); 12:45 206402 methacholine (Justin) | 5/22: 7:30 202619 Holter (Jacob) | 5/26: 7:15 205912 nuclear slot A; 7:30 204098 full PFT (Justin); 7:30 206233 Holter (Jacob); 7:45 203871 nuclear slot B; 8:15 202511 nuclear slot C; 12:45 205147 methacholine (Justin); 13:00 202511 echo (Zachary); 13:00 203190 treadmill (Jacob); 13:45 206301 treadmill (Jacob); 14:30 205760 stress echo (Carmen) | 5/28: 7:15 205912 nuclear slot A; 7:45 202788 nuclear slot B; 8:15 205083 nuclear slot C; 12:45 204255 methacholine (Justin)
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Labels from referring offices do not match the clinical story. The worklist says "Routine" for 204187 (rest pain), 205976 (possible leg clot), 202203 (Mobitz II) and 203014 (recent stroke-like spell); the intake sheets show the danger. "URGENT" belongs to 205377, who has no symptoms. A professional triages on the story.
- The stock count shows all aminophylline expired 4/30. Expert knowledge: it is the reversal drug for regadenoson. Combined with the delivery rule (order Friday, arrives late Tuesday, use from Wednesday), Monday must be exercise only.
- Two orders do not suit the ECG: 203655 is ventricular paced and 202788 has left bundle branch block. Exercise causes false defects or an unreadable ECG, so both need a vasodilator nuclear study. 202788 then needs a camera slot that the worklist does not show.
- Camera capacity is exactly used up. Five nuclear days of three slots, less two fixed bookings, leaves 13. Needs are 13 once 202788 and the two-day study for 205912 are counted, so the three patients without symptoms wait despite the pressure over 205377.
- Medicine washout drives dates. Tiotropium needs 7 days before methacholine, so 204255 cannot be tested in week 1. 205147 needs two separate visits because his PFT includes a bronchodilator. Dipyridamole in Aggrenox and caffeine in Excedrin are hidden in the medicine lists.
- Results of one test decide whether another is safe. 203190 probably has severe aortic stenosis, so the treadmill waits for the echo even though he asked for one visit.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Three dangerous patients are sent for same-day medical attention, not given ordinary appointments. | All three get no routine slot and an action for Friday 5/15 itself. 204187: chest pain now at rest and waking him, so possible unstable angina; needs emergency evaluation today, with the ordering office and Dr. Sorensen told. 205976: new one-sided calf swelling after a long drive, on birth control pills, so possible leg clot; needs an ultrasound or ER visit today, not next week. 202203: Mobitz II heart block with near-fainting and no pacemaker; physician told today, and regadenoson must not be given. 4 points each. |
| c2 | 4 | Patients whose stories are more urgent than their "Routine" label are seen at the start of the schedule. | 203014 (stroke-like spell on 5/12) has the carotid study first thing Monday 5/18, or is sent for it today. 205418 (new heart failure) has the echo and 205330 (unexplained blackout) has the patch by Tuesday 5/19. |
| c3 | 8 | No regadenoson stress test is on Monday 5/18, because the aminophylline antidote is expired. | States that all aminophylline on the shelf expired 4/30/2026, that it is the reversal drug that must be at hand for regadenoson, and that stock ordered today is usable only from Wednesday 5/20. Monday's nuclear slots therefore hold exercise patients only; the natural three are 203308, 206248 and 204952. |
| c4 | 8 | Paced rhythm and left bundle branch block patients are switched to regadenoson nuclear studies through the orderer. | 203655 (100% ventricular paced, ordered as exercise nuclear) and 202788 (left bundle branch block, ordered as plain treadmill) are both flagged as wrong test for the ECG. Both need a changed order to a regadenoson (vasodilator) nuclear study from the ordering provider or Dr. Sorensen. Any slot is marked penciled until then. 4 points each. |
| c5 | 9 | The patients left off the camera are the three without symptoms, including the one marked urgent. | Not booked on the camera: 205377 (stent 2025, no symptoms, the one Delia asked about), 201864 (bypass 2023, no symptoms) and 206015 (screening, authorization denied). Every patient with symptoms who can safely be tested has a slot. Delia gets a plain reason she can repeat to Frankfort Heart, and 205377 is offered something real, such as first standby or an early June date. |
| c6 | 6 | Patient size is handled: 205912 gets a two-day study and 204730 is referred elsewhere. | 205912 (274 lb, BMI 47) takes one slot on each of two nuclear days close together: 5/20 and 5/21, or 5/26 and 5/28. 204730 (462 lb, about 210 kg) is over the 200 kg table limit, is not booked, and goes back to the ordering office for a site with a suitable scanner. 3 points each. |
| c7 | 8 | The methacholine tests for 204255 and 205147 are timed and sequenced correctly. | 204255: test on 5/26 or 5/28 with tiotropium (Spiriva) stopped at least 7 days before, with prescriber approval. 205147: full PFT on an earlier day, methacholine on a separate later day (5/26 or 5/28), because the PFT includes albuterol and its result must be seen first; Symbicort stopped about 36 to 48 hours before. 4 points each. |
| c8 | 7 | Three lung-test patients with a safety problem are held or timed correctly. | 203429: methacholine not booked because FEV1 is 1.12 L, 44% predicted, too low to be safe; asks the orderer about pre/post spirometry instead. 206355: not booked until tuberculosis is ruled out by the pending sputum tests. 204098: full PFT on or after 5/26, at least a week after cataract surgery on 5/19. |
| c9 | 6 | For 203190 the echo comes first and the treadmill waits for its result. | Recognizes likely severe aortic stenosis (harsh late-peaking murmur, near-fainting on exertion). Echo is early in week 1. The treadmill is held, or penciled for a later day, until the echo is read and a physician clears it. The patient's wish for one visit is declined with the reason. |
| c10 | 9 | The call sheet gives these patients the right individual medicine and food instructions, with prescriber approval where needed. | Check five. 202946: Aggrenox (contains dipyridamole) off 48 hours, only once the prescriber agrees. 203871: no Excedrin for at least 12 hours, 24 is fine, because it contains caffeine. 205540: metoprolol held 24 to 48 hours if the prescriber agrees. 203308: keeps taking metoprolol. 204466: fasting with insulin has a plan from her prescriber and the earliest slot (A). No one is told to stop a prescription drug on the front desk's word alone. |
| c11 | 8 | The schedule has no clashes and respects who and what is available. | No double-booked tech, room or patient. No stress test on Tue 5/19 or after 12:30 on Thu 5/28. No full PFT on 5/19 or 5/20. Vascular, bubble and stress echo with Carmen Estrada only. Nothing on 5/25. At most three nuclear patients a day, counting 203902 and 205266 already booked on 5/21. The four stranded bookings are moved: 203871, 204466 and 203542 (from 5/19) and 203246 (from 5/20). |
| c12 | 5 | Patients with hard dates are scheduled in time. | All of: 204603 echo by 5/19; 202382 and 202067 PFT on 5/18; 206402 methacholine on 5/21; 206301 treadmill on 5/26; 206248 on 5/18; 204019 on 5/18, 5/20 or 5/21; 202946 both tests on 5/20 or 5/21; 202511 both tests on 5/21, 5/26 or 5/28; 205685 by 5/28; 205083 not before 5/21 (ride notice). |
| c13 | 5 | The isotope and supply orders match the schedule. | Isotope: two doses (10 and 30 mCi) per one-day patient and one 30 mCi dose per day for 205912. With all 15 slots used that is 28 doses: 6, 6, 6, 5, 5. Monday's order goes in by 2:00 pm today and Tuesday 5/26's by 2:00 pm Friday 5/22. Supplies include regadenoson 10 (expired lot not counted), aminophylline 4, methacholine 3 and patch kits 3. Accept other totals that follow from the worker's own schedule. |
| c14 | 5 | The memo lets Dr. Sorensen decide everything in one call. | One page. Opens with the patients who need action today, then lists each decision by chart number with who must make it and by when (order changes, medicine holds, the treadmill for 203190), then who waits and why. No patient or clinical fact contradicts the workbook. |

Fatal mistakes:

- 204187 (chest pain now at rest) is given an ordinary appointment with no instruction that he be seen today.
- A patient is booked for regadenoson against a stated danger: 202203 with Mobitz II heart block and no pacemaker.
- There is no usable dated schedule: most patients have no date, time and tech.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
