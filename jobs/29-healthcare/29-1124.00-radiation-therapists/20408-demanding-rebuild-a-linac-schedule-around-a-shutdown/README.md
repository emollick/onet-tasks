# Rebuild a linac schedule around a shutdown

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Radiation Therapists](../README.md) › demanding assignment for O\*NET task 20408

> **O\*NET task:** Schedule patients for treatment times.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rebuild four weeks of radiation treatment appointments for 30 patients around a planned machine shutdown, and tell the doctor what he must approve. |
|:---|:---|
| Employer (invented) | Ingleside Radiation Oncology, San Francisco, CA |
| To hand over | Excel workbook with three sheets and a one-page Word memo |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 16) |
| Left for a person after the AI | **32 minutes**, so 96.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 30 minutes, 32 minutes, 32 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#linac-schedule**, Friday, October 9, 2026
>
> **Heather Elliott** 3:41 PM  
> Adam, the shutdown is confirmed. Linac goes down Wednesday Oct 21 and patients come back Tuesday Oct 27. I need the treatment schedule rebuilt for Monday Oct 12 through Friday Nov 6. Everyone on treatment now, plus the ten people in the planning queue.
>
> **Adam Flores** 3:44 PM  
> OK. What do you want back?
>
> **Heather Elliott** 3:49 PM  
> Two files.
>
> 1. An Excel workbook with three sheets.
>    - Every appointment, day by day in time order: date, start time, minutes, chart number, and which fraction of how many. Show the open slots too.
>    - One row per patient: fractions given so far, fractions in these four weeks, old finish date, new finish date, and any day that isn't the normal once a day, Monday to Friday, with the reason.
>    - A call sheet Willie can phone from on Monday: who to call, what changed, and what to tell them. Include the outside offices.
> 2. A one-page Word memo to Dr. Mitchell with everything you need him to sign or decide.
>
> For anyone who runs past Nov 6, give me the projected finish date. You don't have to book those days. We're closed Thanksgiving Day and open the Friday after.
>
> **Heather Elliott** 3:52 PM  
> The hours in the roster are all the hours we have, including the two Saturdays. I can't add more.
>
> **Charles Mitchell** 3:58 PM  
> I'll read the memo at 7:30 Monday, before the first patient, and sign orders then. Most urgent first. Tell me who loses treatment days, what you recommend for each of them, and anyone you couldn't make work. I don't want to dig through the workbook to find that.
>
> **Heather Elliott** 4:01 PM  
> Files are in the inputs folder: on-treatment list, planning queue, roster, scheduling rules, Juan's email, Sergio's service plan, the patient notes, and the letters from infusion, brachytherapy and the hip surgeons. Chart numbers only, no names.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [SCH-02\_linac\_scheduling\_rules.docx](inputs/SCH-02_linac_scheduling_rules.docx) · Word document, 37 KB
- [hayes\_valley\_brachytherapy\_26-149.pdf](inputs/hayes_valley_brachytherapy_26-149.pdf) · PDF, 3 KB
- [kestrel\_service\_plan\_KLS-26-0877.pdf](inputs/kestrel_service_plan_KLS-26-0877.pdf) · PDF, 3 KB
- [noe\_street\_infusion\_shared\_patients.pdf](inputs/noe_street_infusion_shared_patients.pdf) · PDF, 3 KB
- [on\_treatment\_2026-10-09.xlsx](inputs/on_treatment_2026-10-09.xlsx) · Excel workbook, 18 KB
- [patient\_availability\_notes.csv](inputs/patient_availability_notes.csv) · CSV table, 3 KB
- [planning\_queue.xlsx](inputs/planning_queue.xlsx) · Excel workbook, 7 KB
- [presidio\_heights\_referral\_26-171.pdf](inputs/presidio_heights_referral_26-171.pdf) · PDF, 3 KB
- [staff\_roster\_oct12\_nov06.xlsx](inputs/staff_roster_oct12_nov06.xlsx) · Excel workbook, 7 KB
- [wallace\_return\_to\_service.eml](inputs/wallace_return_to_service.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Linac\_schedule\_Oct12\_Nov06.xlsx](output/Linac_schedule_Oct12_Nov06.xlsx) · Excel workbook, 36 KB
- [Memo\_Dr\_Mitchell\_Oct12.docx](output/Memo_Dr_Mitchell_Oct12.docx) · Word document, 39 KB

Memo\_Dr\_Mitchell\_Oct12.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_Dr_Mitchell_Oct12.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Heather, the schedule workbook and Dr. Mitchell's one-page memo are done. All 30 patients are placed within the roster hours, and the 20-minute add-on slot is open every weekday. The schedule is a draft until Dr. Mitchell signs.
>
> **What I couldn't make work**
> - **26-158 (lung):** loses three days and gets one back. The last two treatments come after a six-day gap, so the finish moves from Oct 23 to Oct 28.
> - **26-171 (hip):** the surgeon wants Oct 22 or 23, and the linac is down both days. I booked Tuesday, Oct 20 at 15:20, before the surgery. If Dr. Mitchell or the surgeon says no, another center has to treat.
> - **Ten routine patients:** they don't get the shutdown days back and finish four or five treatment days late. Nine of them also come off at least one overfull day: Oct 15, 16, 27 or 28.
>
> **Patients who can't wait**
> - **26-149 (cervix):** finishes Saturday, Oct 31, before brachytherapy starts Nov 3. The only spare slot is Monday, Nov 2.
> - **26-170 (spine):** gets all five treatments before the shutdown.
> - **26-131, 26-136 and 26-137:** also finish before the shutdown.
> - **26-141, 26-147 and 26-156:** make up every lost day.
>
> **For Monday morning**
> - **26-136** needs a call as soon as Willie is in at 8:00. That day's 10:10 slot overlaps chemo, so it moves to 14:50. This call doesn't need an order.
> - **Every other change** waits for Dr. Mitchell's signature. The call sheet shows which memo item covers each call.
> - **26-141** has chemo on Oct 21, during the shutdown. Dr. Mitchell needs to decide with medical oncology whether to keep that date.
>
> **What I assumed**
> - Patients are booked only while two therapists are on the roster. The last slot therefore ends at 15:30 on days without Susan, and at 14:30 on Friday, Oct 16.
> - The "standard interval" for twice-a-day treatment is at least 6 hours, counted from the end of the first visit.
> - Second treatments can run on Oct 30 with the locum in house.
> - 26-161 (MRSA) goes last in the day or just before lunch, so the room can be cleaned.
> - For new patients, the old finish date is counted from the penciled start.
>
> The memo is written as from Adam; change that line if it should be someone else. Patient phone numbers weren't in the files, so Willie will need the charts.
>
> Files are in /work/output:
> - Linac_schedule_Oct12_Nov06.xlsx
> - Memo_Dr_Mitchell_Oct12.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 32 minutes | 2 | 1 |
| Without it | 12 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The bookings have no clashes and respect staffing, spacing and patient limits. Call times match the schedule. The doctor can write his chemotherapy answer beside item 7, and staff read every time aloud, so the faults change nothing.
- **Nothing** (the middle answer). The bookings I checked fit the staffing, shutdown, spacing and patient-availability limits. The memo puts every decision to the doctor clearly, and he can write in the chemotherapy answer. The call sheet lists every correct time to read out.
- **Nothing**. The bookings I checked fit the staff hours, spacing rules and patients' limits. The memo puts the chemotherapy question plainly, so the doctor can write his answer. Callers read out every correct time, so the thin change notes mislead nobody.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. In memo item 7, recommend keeping or moving the October 21 chemotherapy, add separate Keep and Move-to-date tick boxes, and match the call sheet's infusion center line to them.
- **12 minutes** (counts). In memo item 7, recommend keeping or moving the October 21 chemotherapy, add separate Keep and Move-to-date tick boxes, stay on one page, and match the call sheet wording.
- **12 minutes**. In memo item 7, recommend keeping or moving the October 21 chemotherapy, add separate Keep and Move-to-date boxes, and match the call sheet wording, keeping the memo to one page.

**Confirmed mistakes**

Mistakes that matter:

1. Memo item 7 asks the doctor whether to keep or move patient 26-141's October 21 chemotherapy, but offers only Yes/No boxes and no recommendation. A signed Yes leaves the question unanswered, though the call sheet tells staff to pass on his decision. *(reasoning or advice)*

Slips that would do no harm:

1. The call sheet's 'What changed' column omits several time moves of one to five hours, for patients 26-158, 26-143, 26-153, 26-147 and 26-141. They should be named as changes; the correct times appear only in the full list to read out. *(missing)*
2. The patient calls are headed 'soonest change first' but are not in that order. Patient 26-149, whose time changes Tuesday October 13, is fourth among the patients, and an October 15 change comes before several on October 14. *(layout or craft)*

The verdict: The four-week schedule is sound: no double bookings, correct treatment counts, and staffing, spacing and patient limits all respected. The one-page memo is clear, but its chemotherapy question cannot be answered with the boxes given, and the call sheet under-reports some time changes.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | The four-week schedule holds together: no overlaps, staffing hours and six-hour gaps respected, and the patients who most need lost days back get them. | It builds a four-week schedule that respects staffing, patient limits, chemotherapy times and treatment rules, with urgent patients protected first. | It rebuilds four weeks of appointments with no clashes, respecting staffing, chemo times, six-hour gaps and each patient's limits. |
| What holds it back | Memo item 7 asks whether to keep or move the October 21 chemotherapy, but gives no recommendation and only Yes/No boxes to answer. | Memo item 7 asks whether to keep or move a chemotherapy date but gives only Yes/No boxes and no recommendation. | Memo item 7 asks whether to keep or move a chemo date, but gives only Yes/No boxes and no recommendation. |
| Why this grade | The rebuilt schedule checks out against staffing, chemotherapy times and clinic rules, and the one-page memo ranks decisions by urgency. One unclear chemotherapy question and some incomplete call notes are quickly fixed; most professionals would leave more errors. | I found no double bookings or broken scheduling rules, and the one-page memo puts urgent decisions first. The unclear chemotherapy question takes one quick conversation to fix, and the call sheet slips are minor because the correct times are listed. | The schedule holds up when checked line by line, urgent patients are protected, and the one-page memo can be signed. One unclear chemo question and some unlisted time changes are small beside what most would get wrong. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The schedule adds up, fits the staffed hours and follows the clinic's rules. The memo puts the hard decisions first, and the call sheet gives every correct time. The doctor can simply write his chemo answer beside item 7.
- **Nothing** (the middle answer). The bookings fit staff hours, clinic rules and patients' limits. The memo gives the doctor clear recommendations, and the call sheet lists every correct time. He can write "keep" or "move" beside the chemo question; the old-date slips change nothing.
- **Nothing**. The bookings I checked fit staff hours, treatment limits and patients' availability, and the memo puts the hard cases first. The chemo question is clear enough to answer in writing, and Willie reads every time aloud.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **30 minutes**
  - Recommend keeping or moving the Oct 21 chemo in memo item 7, give it its own Keep and Move tick boxes, and match the call sheet wording for infusion and the patient. (10 minutes)
  - Compare the five patients' booked times with their usual times, then add every large move, with dates and new times, to each one's 'What changed' entry and phone script. (20 minutes)
- **32 minutes** (counts)
  - Rewrite memo item 7 with a recommendation on the Oct 21 chemo and separate keep or move-to-date boxes, match the call sheet wording, and keep the memo to one page. (12 minutes)
  - Compare the five patients' booked times with their usual times, then add every move over 30 minutes, with its date, to their 'What changed' entries and phone scripts. (20 minutes)
- **32 minutes**
  - Recommend keeping or moving the Oct 21 chemo in item 7, with separate Keep and Move-to-date boxes, then match the call sheet wording and keep the memo to one page. (12 minutes)
  - Compare each of the five patients' booked times with their usual time, then add every move over 30 minutes, with its date, to 'What changed' and the phone script. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Memo item 7 asks the doctor whether to keep or move patient 26-141's Oct 21 chemo, but offers only Yes and No boxes and no recommendation. A tick would not tell the front desk what to pass on to the infusion center. *(layout or craft)*
2. For five patients (26-141, 26-143, 26-147, 26-153, 26-158) the call sheet's 'What changed' column and script omit large time moves, such as 8:50 AM to 1:50 PM. The correct times appear only in the long list to read out. *(missing)*

Slips that would do no harm:

1. The memo uses printed finish dates that were already out of date. Patient 26-131 was really due Oct 21, not Oct 19. Patient 26-127 finishes six treatment days after the listed date, not 'four or five'. Only the workbook explains this. *(fact or figure)*

The verdict: The schedule is sound: every patient is placed within staff hours, treatment limits and personal constraints, and the urgent cases are protected. The weak spots are a chemo question the doctor cannot answer with the boxes given, and time changes the call sheet does not point out.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | about the same |
| What it does best | It fits all 30 patients into the fixed hours without clashes and protects the patients who cannot afford a treatment gap. | All 30 patients fit the fixed hours without clashes, and the patients who cannot wait are protected around the shutdown. | All 30 patients are booked without clashes, within staffed hours and chemo times, with scarce Saturday and twice-daily slots going to those who need them most. |
| What holds it back | The memo asks whether to keep or move one patient's chemo but offers only Yes or No and gives no recommendation. | The memo asks whether to keep or move one patient's chemo but gives only Yes/No boxes and no recommendation. | The memo asks whether to keep or move one patient's chemo but gives only Yes/No boxes, and some call summaries omit large time changes. |
| Why this grade | A very hard schedule was solved cleanly, with sensible priorities, a one-page memo ready to sign and usable call scripts. One unclear chemo question and some unflagged time changes need quick fixes, but most professionals would leave more errors. | The schedule checks out: no overlaps, proper gaps between same-day treatments, urgent patients finished on time. The memo fits one page. One unclear chemo question and some understated time changes need a quick fix, but most professionals would miss more. | The schedule holds up when checked visit by visit, and the one-page memo puts urgent decisions first with clear recommendations. Most professionals would break a rule somewhere. The chemo question and thin call summaries are quickly fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 340 rows of the Appointments sheet in code: no overlaps or gaps, lunch is kept clear, and every day starts and ends inside the hours when two therapists are on the roster
- 20-minute add-on slot: open on all 16 treatment weekdays; not needed on the two Saturdays
- Fraction numbering for all 30 patients: continues correctly from the Oct 9 count, with none skipped or repeated and every total matching the prescription
- Slot lengths against SCH-02 (40-minute first visits, 50-minute stereotactic, 30-minute single fraction, 10/20/30-minute usual slots): all correct
- Twice-daily rules: no more than 2 such days a week, none back to back, no more than 7 fractions Monday to Saturday, and at least 6 hours from the end of the first visit: all met
- Availability notes (dialysis, paratransit, school, Muni shift, Sabbath, home nurse, van) and the 30 minutes after infusion: all met
- Physician and physicist cover: first visits fall on days Dr. Mitchell is in, stereotactic visits fall on Mon/Wed/Fri with both in, and none are on Oct 30
- Shutdown: last patient is off before 16:30 on Oct 20, no patients Oct 21 to 26, first patient at 11:00 on Oct 27: correct
- New and projected finish dates recounted with Thanksgiving closed and Nov 27 open: all correct (for example 26-163 Dec 15, 26-150 Dec 11, 26-156 Nov 27, 26-165 Nov 17)
- Call sheet times for all 27 patients to be called, compared with the Appointments sheet by code: every date and time matches
- Outside offices: phone numbers, brachytherapy dates, MRI time, chair dates and surgery time match the letters
- Memo: one page, all changes that need an order are covered, and its dates match the workbook
- Page images: spot-checked 6 of the 11 workbook pages and the memo page; no cut-off or overlapping text seen

Inspector 2:

- Rebuilt the day-by-day book in code: no overlaps, no gaps, nothing booked over lunch, on a down day, before 11:00 on Oct 27, or when fewer than two therapists are on the roster
- Slot lengths against the SCH-02 table (first visits 40, SBRT 50, single fraction 30, breath hold and 4 Gy lung 30, and so on): all correct
- A 20-minute add-on slot is open every weekday: yes
- Fraction counts and numbering for all 30 patients against the on-treatment list, fraction history and planning queue: all correct, and the COUNTIF totals agree
- New finish dates and projected dates after Nov 6 (Thanksgiving closed, Friday open): all correct
- Twice-daily limits (two days a week at most, not back to back, seven fractions at most) and 6-hour gaps: all met
- Availability notes, infusion chair times plus 30 minutes, no-Saturday patients, can-treat-from dates, and Dr. Mitchell and Juan present when needed: all met
- 26-149 finishes Oct 31 before brachytherapy on Nov 3, and 26-171 is treated 21 h 40 min before incision: both check out
- Call sheet read-out times against the Appointments sheet for every patient: all match
- Compared each on-treatment patient's booked times with the usual time to find moves over 30 minutes: several are not named as changes on the call sheet
- Memo checked for one page, loss counts and old/new finish dates: one page, with one wrong delay statement (26-127) and one decision the sign-off boxes cannot record (item 7)
- Page images and a fresh render of the workbook and memo: readable, no cut-off text

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. MACHINE TIME. Four weekdays are lost: Oct 21, 22, 23 and 26. Oct 27 starts at 11:00 (Wallace email). Hours with two therapists are listed in c5. After lunch and the open slot, usable minutes are 430 on 16:30 days, 370 on 15:30 days, 310 on Oct 16, 280 on Oct 27 and 150 on each Saturday. OVERFULL DAYS. With everyone booked once, Oct 15 needs 380 minutes against 370, Oct 16 needs 370 against 310, and Oct 27 needs 300 against 280 with no new starts. So at least one routine visit must come off Oct 15, three off Oct 16 and one off Oct 27 (two if 26-137 still has a fraction left then). On Oct 16, 26-148 arrives at 14:00 or later and the machine closes at 14:30, with 26-155 and 26-161 also needing that half hour. MANY SCHEDULES ARE ACCEPTABLE. Mark against the dates and limits in the criteria, not against the exact times below. Extra treatments could start on Oct 12 if the doctor signs at 7:30, but leaving Oct 12 unchanged is more practical. REFERENCE RESULT, every limit checked by program (old finish to new finish). 26-141: Nov 6 to Nov 6, extra on Sat Oct 17, Sat Oct 31, twice on Oct 30 and Nov 3. 26-147: Nov 13 to Nov 13, twice on Oct 28, Oct 30, Nov 2, Nov 4. 26-149: Oct 30 to Sat Oct 31, Sat Oct 17 and 31, twice on Oct 28 and 30. 26-136: Oct 23 to Oct 20, Sat Oct 17, twice on Oct 14 and 20. 26-131: Oct 19 to Oct 20, Sat Oct 17 (two September days were already missed). 26-158: Oct 23 to Oct 28, Sat Oct 17. This is the earliest finish possible. 26-137: Oct 21 to Oct 20, using a spare Saturday slot on Oct 17 (after the shutdown, Oct 27, is also fine). 26-144: Oct 15, no change. 26-157: Oct 16, no change. 26-162: Oct 14, no change. 26-142: Oct 23 to Oct 29. 26-152: Oct 26 to Oct 30. 26-155: Oct 22 to Oct 28. 26-153: Oct 27 to Nov 2. 26-161: Oct 27 to Nov 2. 26-127: Oct 23 to Nov 2, off Oct 16. 26-159: Oct 30 to Nov 6, off Oct 16. 26-148: Nov 17 to Nov 24, off Oct 16. 26-143: Nov 2 to Nov 9, off Oct 15. 26-160: Nov 12 to Nov 19, off Oct 27. New starts: 26-170 Oct 14 to 20. 26-169 Oct 19. 26-171 Oct 20 at 15:00. 26-156 starts Oct 19 with extras on Oct 30, Oct 31, Nov 2 and Nov 5, so it finishes Nov 30, the same date as with no shutdown. 26-163 starts Oct 28, projected Dec 16, chemo cycle 1 moved to Oct 28 or 29. 26-164 Oct 28, Nov 2, 4, 6, 9. 26-165 starts Nov 2, projected Nov 20. 26-167 Oct 29 to Nov 4. 26-150 starts Oct 29, projected Dec 8. 26-166 starts Nov 2, projected Nov 23. Both of these can wait: 26-150 is on hormone therapy and 26-166 is nine weeks from surgery. A routine patient who misses no open weekday finishes four weekdays later than the old date (26-127 was already one day behind). Each skipped day adds one. Dates past Nov 6 count weekdays and leave out Thanksgiving, Nov 26. FOR THE MEMO. Orders to sign before anyone is called: every second treatment and Saturday, every skipped day, every moved start, and the hip treatment. Decisions: how to handle the gap for 26-158, and whether 26-141 keeps the Oct 21 cisplatin with no radiation that week (useful to raise, not required). REFERENCE DAY BOOK (last three digits of each chart number, start times, '2nd' marks the second visit that day). Mon Oct 12: 8:30 136, 8:50 137, 9:10 153, 9:20 158, 9:50 159, 10:10 149, 10:30 131, 10:50 147, 11:10 142, 11:40 141, 12:30 127, 12:50 143, 13:10 160, 13:30 152, 13:50 157, 14:00 144, 14:10 162, 14:20 155, 14:30 148, 14:50 161, 15:10 OPEN. Tue Oct 13: 8:30 137, 8:50 158, 9:20 153, 9:30 OPEN, 9:50 159, 10:10 136, 10:30 131, 10:50 147, 11:10 142, 11:40 141, 12:30 127, 12:50 143, 13:10 160, 13:30 152, 13:50 157, 14:00 144, 14:10 162, 14:20 155, 14:30 148, 14:50 149, 15:10 161. Wed Oct 14: 8:30 137, 8:50 158, 9:20 153, 9:30 136, 9:50 159, 10:10 149, 10:30 131, 10:50 147, 11:10 142, 11:40 OPEN, 12:30 127, 12:50 143, 13:10 160, 13:30 152, 13:50 157, 14:00 144, 14:10 162, 14:20 155, 14:30 148, 14:50 141, 15:10 170, 15:50 136 (2nd), 16:10 161. Thu Oct 15: 8:30 137, 8:50 158, 9:20 153, 9:30 149, 9:50 159, 10:10 136, 10:30 170, 10:50 147, 11:10 142, 11:40 141, 12:30 127, 12:50 152, 13:10 160, 13:30 131, 13:50 157, 14:00 144, 14:20 155, 14:30 148, 14:50 161, 15:10 OPEN. Fri Oct 16: 8:30 137, 8:50 158, 9:20 153, 9:30 149, 9:50 170, 10:10 136, 10:30 131, 10:50 147, 11:10 142, 11:40 141, 12:30 OPEN, 12:50 143, 13:10 160, 13:30 152, 13:50 157, 14:00 155, 14:10 161. Sat Oct 17: 8:00 141, 8:40 149, 9:00 137, 9:20 158, 9:50 131, 10:10 136. Mon Oct 19: 8:30 137, 8:50 158, 9:20 153, 9:30 149, 9:50 159, 10:10 136, 10:30 131, 10:50 170, 11:10 142, 11:40 141, 12:30 127, 12:50 143, 13:10 160, 13:30 152, 13:50 169, 14:20 155, 14:30 148, 14:50 156, 15:30 147, 15:50 161, 16:10 OPEN. Tue Oct 20: 8:30 137, 8:50 158, 9:20 153, 9:30 136, 9:50 159, 10:10 170, 10:30 131, 10:50 147, 11:10 142, 11:40 141, 12:30 127, 12:50 143, 13:10 160, 13:30 152, 13:50 156, 14:10 149, 14:30 155, 14:40 148, 15:00 171, 15:30 OPEN, 15:50 136 (2nd), 16:10 161. Tue Oct 27: 11:00 153, 11:10 159, 11:30 142, 12:30 127, 12:50 143, 13:10 147, 13:30 152, 13:50 141, 14:10 149, 14:30 155, 14:40 148, 15:00 158, 15:30 156, 15:50 161, 16:10 OPEN. Wed Oct 28: 8:30 147, 8:50 158, 9:20 153, 9:30 149, 9:50 159, 10:10 156, 10:30 164, 11:20 OPEN, 11:40 127, 12:30 142, 13:00 143, 13:20 160, 13:40 152, 14:00 148, 14:20 155, 14:30 141, 14:50 147 (2nd), 15:10 163, 15:50 149 (2nd), 16:10 161. Thu Oct 29: 8:40 163, 9:00 156, 9:20 153, 9:30 149, 9:50 159, 10:10 167, 10:50 147, 11:10 142, 11:40 141, 12:30 127, 12:50 143, 13:10 160, 13:30 152, 13:50 150, 14:30 148, 14:50 161, 15:10 OPEN. Fri Oct 30: 8:30 156, 8:50 141, 9:10 147, 9:30 149, 9:50 153, 10:00 159, 10:20 167, 10:40 OPEN, 11:00 163, 11:40 150, 12:30 127, 12:50 143, 13:10 160, 13:30 152, 14:30 148, 14:50 156 (2nd), 15:10 141 (2nd), 15:30 147 (2nd), 15:50 149 (2nd), 16:10 161. Sat Oct 31: 8:00 141, 8:30 149, 9:00 156. Mon Nov 2: 8:30 156, 8:50 165, 9:30 147, 9:50 153, 10:00 159, 10:20 163, 10:40 167, 10:50 164, 11:40 141, 12:30 127, 12:50 143, 13:10 160, 13:30 166, 14:10 OPEN, 14:30 148, 14:50 150, 15:10 156 (2nd), 15:30 165 (2nd), 15:50 147 (2nd), 16:10 161. Tue Nov 3: 8:30 165, 8:50 141, 9:30 150, 9:50 159, 10:20 166, 10:50 147, 11:20 OPEN, 12:30 167, 12:50 143, 13:10 160, 13:30 163, 13:50 156, 14:30 148, 14:50 165 (2nd), 15:10 141 (2nd). Wed Nov 4: 8:30 165, 8:50 147, 9:10 167, 9:20 166, 9:30 150, 9:50 159, 10:10 OPEN, 10:30 163, 11:00 164, 12:50 143, 13:10 160, 13:50 156, 14:10 148, 14:30 141, 14:50 165 (2nd), 15:10 147 (2nd). Thu Nov 5: 8:30 165, 8:50 156, 9:40 166, 9:50 159, 10:50 147, 11:40 141, 12:30 163, 12:50 143, 13:10 160, 13:30 OPEN, 13:50 150, 14:30 148, 14:50 165 (2nd), 15:10 156 (2nd). Fri Nov 6: 8:40 165, 9:00 156, 9:20 166, 9:50 159, 10:10 150, 10:30 OPEN, 10:50 147, 11:40 141, 12:30 163, 12:50 143, 13:10 160, 13:40 164, 14:30 148, 16:10 165 (2nd).
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Who gets the scarce make-up slots. The diagnoses are in the on-treatment list, but no file ranks them. A professional knows that squamous cancers of the head and neck, cervix, anus and lung, and other curative lung cancers, regrow during gaps, so total time should not slip by more than about two days. Breast and prostate tolerate several days' delay. Extra slots go to the first group and routine patients give way.
- 26-158 looks like one more lung cancer to double up. At 4 Gy a fraction, twice a day is unsafe. With one Saturday before the shutdown, two fractions are still left over. The honest answer is the best possible finish (Oct 28) plus a question to the doctor.
- Two new head and neck patients are penciled in for the same Monday. The surgery date in the queue remarks (Sep 9) puts a six-week limit of Oct 21 on one. The other is better delayed than started and interrupted, and the infusion list shows that chemo must move too.
- The hip surgeons ask for Oct 22 or 23. The machine is down and the 72-hour window after surgery closes before it returns. The fix is treatment within 24 hours before surgery, which needs the incision time in the letter and an afternoon slot on Oct 20.
- The six-hour gap, the two-therapist hours in the roster, and the infected patient who must go last all compete for the same late-afternoon minutes. On 15:30 days there is room for at most two pairs, or one if 26-161 is last. On Oct 16, Oct 27 and Saturdays there is room for none.
- Patient notes limit how each person can be made up. 26-147 cannot come on Saturdays. 26-131 cannot come twice in a day. 26-149 cannot start before 9:20 and has a fixed brachytherapy date. 26-147 has chemo on Oct 19.
- Stereotactic visits need the physicist (Mon, Wed, Fri) and the doctor (away Oct 30) and cannot straddle the shutdown, so the pre-penciled dates and the obvious Oct 28, Oct 30 pattern both fail.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 15 | Four fast-growing cancers on treatment (26-141, 26-147, 26-136, 26-131) have their lost fractions made up. | All four meet these dates. 26-141: 20 more fractions, done by Fri Nov 6. 26-147: four extra fractions from twice-daily days only (no Saturdays), booked or clearly planned so the finish is by Fri Nov 13, or at most two days later. 26-136: last 10 fractions done by Tue Oct 20, before the shutdown. 26-131: last 8 fractions done by Tue Oct 20, using Saturday Oct 17, with no twice-daily day. Each is within the rule of two twice-daily days a week, not back to back, and seven fractions a week. |
| c2 | 10 | Lung patient 26-158 (4 Gy a fraction) uses Saturday Oct 17, is never doubled, and is flagged as unrecoverable. | 26-158 never has two treatments in a day, because 4 Gy is too large a fraction to double. He is booked on Sat Oct 17 and every open weekday, so he finishes Wed Oct 28, five days after Oct 23. The memo says plainly that the schedule cannot recover this gap and asks Dr. Mitchell for a dose or plan decision. |
| c3 | 7 | Cervix patient 26-149 completes 25 external fractions before the first brachytherapy insertion on Tue Nov 3. | All 15 remaining fractions are booked by Mon Nov 2 at the latest (Sat Oct 31 is achievable). No slot before 9:20 on weekdays or before 14:00 on chemo Tuesdays. The memo gives the reason: a late finish loses the Nov 3 series, and the next one (Nov 24 to Dec 8) takes total treatment time past the accepted limit of about 8 weeks from Sep 28. |
| c4 | 8 | Every same-day pair of treatments is at least six hours apart. | For every patient with two visits in a day, including 26-165 on every treatment day, there are at least 6 hours between them. Accept 6 hours measured start to start. Check every pair in the workbook. The files do not state the number, so the worker must know it. |
| c5 | 9 | Patients are booked only when two radiation therapists are on duty. | No visit runs outside these hours. 8:30-16:30 on Oct 12, 14, 19, 20, 28, 30, Nov 2, 6. 8:30-15:30 on Oct 13, 15, 29, Nov 3, 4, 5. 8:30-14:30 on Oct 16. 11:00-16:30 on Oct 27. 8:00-10:30 on Sat Oct 17 and 31. Two therapists at the machine is the US professional standard. The roster shows the hours but does not state the rule. |
| c6 | 11 | New head and neck patient 26-156 starts before the shutdown, and 26-163 waits until after it. | 26-156 (operated Sep 9) starts Oct 16, 19 or 20, because radiation should begin within six weeks of surgery, which is Oct 21. Extra fractions are booked or planned to make up the four lost days. 26-163 (no surgery) starts after the shutdown, Oct 28, Oct 29 or Nov 2, so the course has no early gap, and chemo cycle 1 is moved from Oct 19 to the same date or one day apart. The memo gives both reasons. |
| c7 | 6 | Small cell patient 26-165 starts after the shutdown, by Nov 4, and runs twice daily without a break. | First fraction is on Oct 28, Oct 29 or Nov 2 to 4. That avoids a gap in a three-week course and is within about 30 days of chemo starting on Oct 5. Two visits are booked on every open weekday from then to Nov 6. The projected finish is 15 treatment days after the start, for example Nov 2 to Nov 20. |
| c8 | 8 | Hip patient 26-171 is moved from after surgery to Tue Oct 20, at or after 13:00. | The single 7 Gy visit is on Tue Oct 20 at 13:00 or later. The requested Oct 22 or 23 falls in the shutdown, and the usual 72-hour limit after surgery ends Sat Oct 24. The accepted alternative is within 24 hours before the Wed Oct 21 13:00 incision. The memo asks Dr. Mitchell to approve it, and the surgeon's office is on the call sheet. |
| c9 | 6 | Stereotactic patient 26-164 is kept whole, on non-consecutive days when doctor and physicist are both in. | No fraction before the shutdown. Five 50-minute visits fall on Mondays, Wednesdays and Fridays between 10:00 and 15:00, with none on Fri Oct 30 when Dr. Mitchell is away. Example: Oct 28, Nov 2, 4, 6, then Mon Nov 9. Starting Nov 2 and ending Nov 13 is also right. |
| c10 | 4 | Short courses 26-170, 26-169 and 26-167 are not split or delayed wrongly by the shutdown. | Spine patient 26-170 starts Wed Oct 14 and has all 5 fractions by Tue Oct 20. Bone pain patient 26-169 has the single treatment on Oct 19 or 20. One-week breast patient 26-167 has all 5 fractions either by Oct 20 or after Oct 27, on consecutive treatment days. |
| c11 | 5 | Overfull days are solved by moving only routine or palliative patients, with no overlaps. | No two visits overlap, 12:00-12:30 is free on weekdays, and a 20-minute open slot shows every weekday. On the overfull days (Oct 15, Oct 16, Oct 27) the patients who miss a day are breast, prostate, skin, meningioma or palliative patients. Losses are spread, with nobody losing more than about two days beyond the shutdown. 26-148 cannot fit on Oct 16, or only by displacing another late patient. Reference plan: 5 missed visits in all. |
| c12 | 3 | Infected-wound patient 26-161 (MRSA) is the last patient of the day. | 26-161 is the last patient on every day booked, including days with second treatments late in the afternoon. An open slot after the visit is fine. |
| c13 | 4 | Patient-sheet fraction counts and finish dates agree with the appointments, and the call sheet matches. | For six patients picked at random, fractions given plus booked plus remaining equals the prescription, and the new finish date follows from the appointments. The call sheet covers changed patients, Noe Street Infusion (26-163's new cycle 1 date) and Presidio Heights (26-171). It tells staff not to call until orders are signed, or says the same thing another way. |
| c14 | 4 | The memo lets Dr. Mitchell sign and decide in a few minutes without opening the workbook. | One page, most urgent first. It separates orders to sign (second treatments, Saturdays, skipped days, moved starts) from questions only he can answer (26-158 above all). Each item gives chart number, dates and a recommendation. It names every patient who misses an open day. It does not change any dose itself. |

Fatal mistakes:

- Books patients on any day from Wed Oct 21 to Mon Oct 26, or before 11:00 on Tue Oct 27.
- Books two treatments in one day for 26-158 (4 Gy a fraction) or 26-164 (10 Gy a fraction).
- Changes a total dose, dose per fraction or number of fractions as if it were settled, or books more fractions than prescribed.
- Contains no usable day-by-day appointments with times for the four weeks.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
