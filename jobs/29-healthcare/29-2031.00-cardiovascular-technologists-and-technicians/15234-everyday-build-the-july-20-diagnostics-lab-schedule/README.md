# Build the July 20 diagnostics lab schedule

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Cardiovascular Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 15234

> **O\*NET task:** Perform general administrative tasks, such as scheduling appointments or ordering supplies or equipment.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Schedule a week of heart, vascular and lung tests from 55 waiting orders, with a patient call list and a list of orders that cannot be booked yet. |
|:---|:---|
| Employer (invented) | Six Corners Medical Group, Chicago, IL |
| To hand over | Excel workbook with daily schedules, patient call list and not-booked list |
| Time a person needs from scratch | **7 hours** (three estimates: 6.5, 7, 8) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Andrea Knight, Manager, Cardiopulmonary Diagnostics <aknight@sixcornersmedgroup.com>  
> **To:** Lead Technologist, Cardiopulmonary Diagnostics  
> **Date:** Wednesday, July 15, 2026, 2:31 PM  
> **Subject:** FW: Order pool for week of July 20
>
> Please build the book for July 20-24 from Jennifer's pool. She starts calling patients at 8:00 tomorrow and needs it before then.
>
> Send back one Excel workbook with:
>
> 1. **The schedule.** One sheet per day, Monday to Friday, each printing on one landscape page. Rooms across, times down. Show who is doing each test, MRN and initials, recorder unit numbers, lunches and holds. Include what is already booked, and don't move any of it.
> 2. **The call list.** New bookings only, one row per patient visit, in date and time order. Arrival time, phone, tests, and the prep for that patient in words Jennifer can read out over the phone.
> 3. **Not booked.** Every order you left off, why, and who needs to do what next.
>
> Everything that is clear to book should fit that week. If an urgent or dated order won't go, tell me in your reply.
>
> Coverage and the scheduling guide are attached with her files.
>
> Andrea
>
> ---
>
> **From:** Jennifer Sims, Scheduling and Authorizations <jsims@sixcornersmedgroup.com>  
> **To:** Andrea Knight  
> **Date:** Wednesday, July 15, 2026, 2:08 PM  
> **Subject:** Order pool for week of July 20
>
> Hi Andrea,
>
> Pool is attached, 55 orders, auths current as of this afternoon. What's already on the book for that week is in the CSV. I'm still chasing the ones marked "left message," so leave those to me.
>
> Contact notes are from when I took the orders, so please go by those for days and times.
>
> Jennifer
>
> **Attachments:** order_pool_2026-07-15.xlsx, booked_week_of_2026-07-20.csv, coverage_week_of_2026-07-20.xlsx, Scheduling_and_Prep_Guide_Rev9.pdf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Scheduling\_and\_Prep\_Guide\_Rev9.pdf](inputs/Scheduling_and_Prep_Guide_Rev9.pdf) · PDF, 97 KB
- [booked\_week\_of\_2026-07-20.csv](inputs/booked_week_of_2026-07-20.csv) · CSV table, 2 KB
- [coverage\_week\_of\_2026-07-20.xlsx](inputs/coverage_week_of_2026-07-20.xlsx) · Excel workbook, 8 KB
- [order\_pool\_2026-07-15.xlsx](inputs/order_pool_2026-07-15.xlsx) · Excel workbook, 14 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Schedule\_week\_of\_2026-07-20.xlsx](output/Schedule_week_of_2026-07-20.xlsx) · Excel workbook, 34 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Andrea,
>
> The book for July 20-24 is in the attached workbook. All urgent and dated orders fit. Of the 55 orders, 48 are booked as 38 patient visits, and 7 are not booked. Nothing already on the book moved, and the add-on holds are still open.
>
> **For Thursday morning**
> 1. **N.J. (442035, methacholine, Friday 8:45): Jennifer needs to call him first.** His 7-day Spiriva hold only works if she reaches him Thursday. He is row 36, highlighted, because the list is in date order.
> 2. **B.O. (413398): Internal Medicine should hear about this first thing.** They ordered a plain treadmill, but his ECG shows LBBB, so the treadmill can't be read for ischemia. He has chest tightness and no prior ECG to compare. I did not book it.
> 3. **C.A. (420483, renal duplex, Thursday 9:00):** Jennifer needs the morning insulin dose from Dr. Esposito's clinic before she calls. I left a blank for it in the prep.
> 4. **H.B. (411277, aorta duplex, Tuesday 9:00):** the order has the screening code, 76706. Internal Medicine needs to send a corrected order with 93978 before Tuesday.
>
> **Not booked**
>
> | Patient | Test | Why |
> |---|---|---|
> | B.O. | Treadmill | Wrong test, back to the clinic |
> | K.D. | Echo | Duplicate; the approved Cardiology order is booked |
> | G.H. | Echo | Auth denied; peer-to-peer open to 7/28 |
> | J.N. | Renal duplex | Auth pending |
> | N.C. | Stress echo | Auth pending |
> | Q.S. | PFT | Gallbladder surgery 7/8; 8/5 or later |
> | P.B. | Carotid | Covered 8/19 or later |
>
> **What I assumed**
> - **J.D. (417630, reflux):** I read "Off Monday and Tuesday only" as her days off work and booked Monday 10:30. Jennifer should confirm. If she meant she can't come those days, it has to move.
> - **N.J.:** I read "Off all that week" the same way, as off work and available.
> - **Echo 2, Wednesday:** I read "scanner PM" as maintenance, so the room is in use again from noon.
> - **Physician time:** I gave Dr. Ellis and Dr. Esposito one test at a time.
>
> **Tight spots**
> - **Dobutamine:** E.G. is Tuesday at 8:00 and A.M. is Thursday at 9:00. A.M. has no later day before his 7/24 date.
> - **Recorders:** H-03, H-04 and BP-2 are still out with patients and are booked again from Wednesday. A late return would affect L.T., K.L. or T.M.
>
> Files are in /work/output:
> - Schedule_week_of_2026-07-20.xlsx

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

- **Nothing**. All 55 orders are accounted for. Bookings fit the staff, rooms, doctors, recorders and deadlines, and existing appointments stay put. The phone instructions are clear and correct, and orders left off have sound reasons and next steps.
- **Nothing** (counts). All 48 bookable orders fit the week without clashes in the staff, room or equipment times I checked. Urgent and dated tests meet their deadlines, phone instructions follow the guide, and the seven unbooked orders have reasons and next steps.
- **Nothing**. Every order ready to book has a workable time, existing appointments are untouched, and urgent patients make their deadlines. The call instructions are clear, and the seven orders left off each have a sound reason and next step.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook is ready to use. All 48 bookable orders fit around existing appointments without clashes, each patient's preparation times and medicine holds are right, and the seven orders left off each have a correct reason and next step. No mistakes were found.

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
| What it does best | It fits all 48 bookable orders around fixed appointments without a staff, room, recorder or authorization clash, with exact prep cut-off times for each patient. | All 48 bookable orders fit without staff, room, recorder or authorization conflicts, and each patient's prep is worked out to exact clock times. | Fits all 48 bookable orders around staff, rooms, recorders and deadlines without a clash, and gives each patient exact prep cut-off times. |
| What holds it back | The call list is dense with small print, and no covering note tells Andrea that every urgent and dated order fit. | Printed text is small and dense, and no cover reply confirms that every urgent and dated order was placed. | Call list and day sheets print small and dense, and some judgement calls sit in notes with no cover message to the manager. |
| Why this grade | The schedule works as built, catches the hidden problems (wrong test, duplicate, too soon after surgery, seven-day inhaler hold) and gives Jennifer usable phone scripts. Most experienced leads would miss at least one of these. | The schedule works as it stands, leaves existing bookings alone and catches the hidden traps, such as a wrong test, a duplicate and a seven-day medicine hold. Most professionals would miss at least one. | Every order is correctly booked or held back with a reason and next step. It catches the traps, such as the seven-day inhaler hold, wrong test and recorder returns, and Jennifer can start calling straight away. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every bookable order fits that week without clashes, existing appointments stay put, and preparation instructions match the guide. The unbooked orders are explained, and the few matters needing a call are clearly flagged.
- **Nothing** (counts). Every bookable order fits without clashes in rooms, staff or equipment, and existing bookings are unmoved. Phone instructions match the guide. The few open questions are clearly flagged for the scheduler's normal calls.
- **Nothing**. All 55 orders are accounted for. Bookings fit staff, rooms, equipment and insurance dates, existing appointments stayed put, and the phone instructions follow the guide. The open questions are normal follow-up calls, clearly flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The schedule books all 48 eligible orders without clashes, leaves existing bookings alone and correctly holds back seven. Preparation instructions are specific and correctly timed, and uncertain points are flagged for confirmation. No mistakes were found.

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
| What it does best | Fits all 48 bookable orders around staff, rooms, physicians, recorders and drug holds without a conflict, and catches every order that should not be booked. | Fits all 48 bookable orders without breaking staffing, room, recorder or prep rules, and turns each prep into exact clock times Jennifer can read aloud. | Fits all 48 bookable orders without clashes in rooms, staff, physicians or recorders, with exact clock times for each patient's prep and medicine holds. |
| What holds it back | The must-call-first patient sits at row 36 of a dense, small-print call list, so Jennifer relies on the header note and message to spot him. | The call list is dense with small print, and the one patient who must be called first sits at row 36. | The printed call list is dense with small type, and the patient who must be called first sits at row 36. |
| Why this grade | Every booking I checked obeys the guide, and nothing already booked moved. Phone prep gives exact clock times for each patient. The message flags the few urgent calls. Most experienced leads would slip on at least one of these. | Every clear order is booked correctly, and the hidden traps are caught: wrong test, duplicate, recent surgery, coverage dates and the seven-day inhaler hold. Most experienced leads, working one afternoon, would miss at least one. | Every bookable test fits, nothing already booked moved, and the seven left off are correctly explained. It catches the wrong test, the insulin question and the urgent first call, which many experienced schedulers would partly miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- All 55 orders accounted for: 48 on the call list in 38 visits, 7 not booked, no duplicates. MRN, initials, phone and test code match the order pool on every row.
- Grid blocks: printed times match the cells they span on all five days, and slot lengths match the guide, including contrast/bubble 75 min and +15 min for interpreter visits.
- Staff, room, physician and RN: each block is covered by the named person's column, inside coverage hours, with no double booking. Crash cart check, calibration, huddle, lunches and add-on holds are all kept.
- Existing book: all 20 appointments in the CSV appear at the same time, room and staff.
- Urgent and perform-by orders: all on or before their dates. Urgent orders G.P. and W.C. are on Monday.
- Auth windows (W.J. from 7/23, V.S. to 7/22, P.H., C.A., E.G., M.D., K.D.): all test dates fall inside.
- Patient limits (dialysis days, No Thursdays, Not Mondays, Tue/Wed only, Thu/Fri only, 12:30 or later, 2:30, paratransit after 9:00, couple same morning): all met. J.D.'s ambiguous note is flagged for confirmation.
- Recorders: each unit is free when reused, and return dates are right, including Monday 7/27 for K.L., T.M. and D.S.
- Prep times recalculated (caffeine, fasting, beta-blocker 24/48 h, Stiolto/Trelegy 48 h, Symbicort 24 h, albuterol 6 h, Spiriva 7 days): all correct.
- Arrival times: 15 min before start, or 30 min for the four IV visits. All correct.
- Not-booked reasons and dates (LBBB, duplicate, denied, two pending, 8/5, 8/19): all supported by the pool and the guide.
- Print setup and rendered pages: each day is one landscape page, and no text is clipped on the schedule, call list or not-booked sheet.
- Message claims (counts, row 36 highlighted, recorder risks, A.M. having no later day, corrected code for H.B.): all match the files.

Inspector 2:

- Order reconciliation by code: all 55 pool orders appear once (48 on the call list in 38 visits, 7 not booked). Every MRN, initials and phone matches the pool.
- Existing book: all 20 pre-booked appointments sit at their original time, room and staff. None moved.
- Room, staff, physician and RN conflicts: checked every block on all five days against the coverage sheet. No overlaps, nothing outside shifts, and holds, calibration, cart checks, huddle and lunches are all kept.
- Slot lengths: match the guide, including 75 min for contrast, 75+15 for bubble plus interpreter, and 60+15 for the Spanish interpreter visit.
- Perform-by dates, urgent Monday/Tuesday rule and auth windows (V.S. ends 7/22, W.J. starts 7/23): all met.
- Patient limits: dialysis days, no Thursdays, Tuesday/Wednesday only, after 12:30, Pace after 9:00, the couple on the same morning, and GLS on Echo 1 are all met. The ambiguous J.D. and N.J. notes are flagged in the message.
- Recorders: H-01 to H-04, BP-1 and BP-2 turnaround traced. No unit goes out before it is available, and the return dates given to patients are right.
- Prep times: recalculated caffeine, food, fasting, beta-blocker and inhaler hold cut-offs for every call-list row. All agree with the guide, including the 7-day Spiriva count from 7/17.
- Arrival times: 15 min before the start, or 30 min for IV visits. All correct.
- Not-booked reasons: LBBB treadmill, duplicate echo, denied and pending auths, 4 weeks after surgery = 8/5, and carotid anniversary 8/19 are all correct.
- Print check: each day fits one landscape page. No clipped or unreadable text on any of the 9 pages.
- Message claims: counts, booking times, tight spots and assumptions agree with the workbook.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 48 of the 55 orders are clear to book, making 38 patient visits; all 48 fit around the 20 existing bookings, blocks, holds and lunches (confirmed with a solver). Placement is not unique; any schedule that meets the guide and coverage is right.
   - The work **agrees**
2. Seven orders stay off: 4402 carotid (last study 8/19/2025, book on or after 8/19/2026); 4409 treadmill ECG (LBBB makes plain ETT non-diagnostic, back to Internal Medicine to consider imaging stress); 4411 TTE (duplicate of approved 4472, cancel); 4422 PFT (lap chole 7/8, wait 4 weeks, on or after 8/5); 4448 renal duplex and 4459 stress echo (auth pending); 4460 TTE (auth denied, Family Medicine peer-to-peer by 7/28).
   - The work **agrees**
3. Two TTE orders need 75-minute RN slots because of the order comments: 4455 (contrast, BMI 46) and 4490 (bubble study, 90 minutes with the Polish interpreter allowance). With the dobutamine orders 4474 and 4476 they can only go Tue 7/21 or Thu 7/23, 8:00-12:30; dobutamine must also end by 12:00 when the physician leaves.
   - The work **agrees**
4. Fixed days: methacholine 4477 only Fri 7/24, 8:30-11:00 (7-day Spiriva hold counted from 7/17, physician and Eric both present); treadmill 4465 Fri morning; urgent 4493, 4494 and 4495 Mon or Tue; pre-op 4485 with 4489 Mon, or Tue by 12:00; CDL driver 4484 Mon afternoon or Tue morning; reflux 4425 Mon or Tue; PFT 4441 Thu or Fri (1 week after 7/15 eye surgery, Eric off Wed).
   - The work **agrees**
5. Auth windows: stress echo 4419 must be done by Wed 7/22 (auth ends 7/22); stress echo 4418 Thu 7/23 or Fri 7/24 (auth starts 7/23).
   - The work **agrees**
6. Recorders: H-01 is taken and H-05 is in repair. H-02 is free Mon, H-03 from Mon 1:00 PM, H-04 from Tue 1:00 PM. A 48 h unit hooked up Mon is free again Thu 1:00 PM. BP-1 is free Mon, BP-2 from Wed 1:00 PM. Two patients never share a unit, and monitors go on after the echo or treadmill in the same visit (4494 then 4495; 4449 then 4452; 4490 and 4491 then 4492).
   - The work **agrees**
7. Patient-specific prep: 4445 hold metoprolol 24 h; 4418 stay on carvedilol; 4474 hold atenolol 48 h; 4476 hold metoprolol 48 h; 4446 Trelegy and 4485 Stiolto 48 h; 4469 Symbicort 24 h; albuterol 6 h; 4433 fasting on insulin, start by 9:00 AM, dose instruction from the ordering clinic first; 4454 no swimming for 14 days. BP cuff on the left arm for 4478 (right mastectomy) and the right arm for 4474 (left AVF).
   - The work **agrees**
8. Strain echo 4480 goes on Echo 1 by 7/22, same scanner as 4/21/26. Couple MRN 411276 and 411277 come the same morning, with the husband's AAA started by 10:00 AM and its CPT corrected to 93978.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
