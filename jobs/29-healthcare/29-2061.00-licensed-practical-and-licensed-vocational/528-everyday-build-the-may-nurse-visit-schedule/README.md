# Build the May nurse visit schedule

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Licensed Practical and Licensed Vocational Nurses](../README.md) › everyday assignment for O\*NET task 528

> **O\*NET task:** Make appointments, keep records, or perform other clerical duties in doctors' offices or clinics.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Book a urology clinic's May nurse visits from its recall list, orders, messages and authorizations, then update the recall list and drug order. |
|:---|:---|
| Employer (invented) | Elysian Urology Medical Group, Los Angeles, CA |
| To hand over | Two Excel workbooks: filled May schedule and updated recall list |
| Time a person needs from scratch | **7.5 hours** (three estimates: 7, 7.5, 8) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; GPT-6.1 Terra: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Regina Valdez <rvaldez@elysianurologymg.com>  
> **To:** Emily Aguilar <eaguilar@elysianurologymg.com>  
> **Cc:** Opal Ortiz; Ann Mitchell  
> **Date:** Thursday, April 23, 2026, 9:42 AM  
> **Subject:** May nurse visit book
>
> Hi Emily,
>
> Happy Thursday! It's that time again, can you put together the May nurse visit schedule for Wilshire? All of it please: injections, catheters, PTNS, Nicole's BCG patients, plus the new orders the docs have sent over (second tab on the recall list, almost forgot to mention those).
>
> Everything's attached. Recall list is from this morning. Opal pulled the phone messages since the 13th, and a few of those change things. Ann's auth list is as of yesterday. The blank schedule has the post-op and culture visits Opal already booked, so please leave those where they are. I have NOT blocked out the days the doctors are gone or Kwame's vacation, so go by the provider calendar for that. It's AUA month, so the middle gets weird. The scheduling guide is in there too, same one as always.
>
> What I need back, both in Excel:
>
> 1. The May schedule, filled in on the template, including the Not booked and Drug order tabs. Opal keys the visits in and calls patients straight from your grid. Ann orders the drugs and chases the auths from the other two tabs.
> 2. The recall list with the May appointment and next due columns filled in, both tabs, so we're set for June.
>
> MRN and initials only, as usual.
>
> Monday end of day would be great. Opal wants to start calling Tuesday, and we have people due that first Friday.
>
> Oh, and thank you for covering Room 2 last week, you saved us!
>
> Regina
>
> Regina Valdez, RN  
> Clinic Nurse Manager  
> Elysian Urology Medical Group, Wilshire office
>
> Attached:
> - Nurse_Visit_Recall_List.xlsx
> - May_2026_Nurse_Schedule_TEMPLATE.xlsx
> - Nurse_Visit_Scheduling_Guide.docx
> - May_2026_Provider_Calendar.pdf
> - Auth_Status_2026-04-22.csv
> - Front_Desk_Messages_Apr_13-23.pdf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Auth\_Status\_2026-04-22.csv](inputs/Auth_Status_2026-04-22.csv) · CSV table, 5 KB
- [Front\_Desk\_Messages\_Apr\_13-23.pdf](inputs/Front_Desk_Messages_Apr_13-23.pdf) · PDF, 4 KB
- [May\_2026\_Nurse\_Schedule\_TEMPLATE.xlsx](inputs/May_2026_Nurse_Schedule_TEMPLATE.xlsx) · Excel workbook, 18 KB
- [May\_2026\_Provider\_Calendar.pdf](inputs/May_2026_Provider_Calendar.pdf) · PDF, 3 KB
- [Nurse\_Visit\_Recall\_List.xlsx](inputs/Nurse_Visit_Recall_List.xlsx) · Excel workbook, 14 KB
- [Nurse\_Visit\_Scheduling\_Guide.docx](inputs/Nurse_Visit_Scheduling_Guide.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [May\_2026\_Nurse\_Schedule.xlsx](output/May_2026_Nurse_Schedule.xlsx) · Excel workbook, 23 KB
- [Nurse\_Visit\_Recall\_List\_May\_filled.xlsx](output/Nurse_Visit_Recall_List_May_filled.xlsx) · Excel workbook, 16 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Hi Regina,
>
> The May book is done: 96 nurse visits for 65 patients, plus the 11 visits Opal already booked, which I didn't move. Both tabs of the recall list are filled in.
>
> **Needs a doctor**
> - **196240 GN, Dr. Wang:** His Eligard is due 5/12, but he flies the night of 5/7 and is back 6/5. We can't give it early, and 6/5 is past the window. I need Dr. Wang's decision before he leaves, and I'll call him with it.
> - **209974 RM, Dr. Hall:** No Xgeva doses are left on the auth. It needs a new order before Ann can request more. Due 5/13.
> - **211027 LV, Dr. Richardson:** Prolia was denied. The peer-to-peer closes 5/8, and the dose is due 5/20.
> - **220467 MO, Dr. Richardson:** The 5/7 testosterone is booked, but the auth ends before the 5/21 dose. The renewal needs a T level and H/H, so please ask him for the lab order now.
>
> **Ann**
> - Lupron 22.5 runs short first. We have one on hand and need the second by 5/7. I added a column to the Drug order tab with the date each item has to be in.
> - 211760 DK's Eligard renewal is still pending, so I'm not holding a slot. If it's approved, he has to come in 5/13-5/20.
> - 220902 TB uses the last covered PTNS session on 5/22. Monthly maintenance, due 6/19, needs a new auth.
>
> **Opal**
> - Green is new to key in and call, blue is already booked, and gray is closed.
> - Please start with the three on Friday 5/1: WG, AN and TB. WG is overdue and said he has no ride until May 1, so please confirm he can make 8:30 that day.
> - Five patients need a calcium lab slip: SK 5/7, AS 5/11, TC 5/18, GT 5/19 and HV 5/26.
> - These visits are off the patient's usual day or time because of closures:
>   - AN: Thu 5/14
>   - TB: Thu 5/14
>   - SL: Mon 5/18 p.m. and Tue 5/26
>   - EG: Tue 5/26
> - LT has to keep Tue 5/26. It's the last day of his window.
>
> **Also not booked**
> - WN's BCG is on hold for the infection.
> - JT is going to a skilled nursing facility.
> - BV (hospice), ZD (now on Orgovyx) and CL (self-injecting) are marked off list.
>
> **Good to know**
> - I counted on all the remaining April visits happening. If one is missed, that patient's May dates need to be redone.
> - 216735 MH's recall note still says Wed a.m. I booked by the phone message instead: Mondays and Fridays, done by 11:00.
>
> Files are in output/:
> - May_2026_Nurse_Schedule.xlsx
> - Nurse_Visit_Recall_List_May_filled.xlsx
>
> Emily

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | 4 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **3 minutes**. The bookings, unbooked patients, drug counts and next due dates hold up against the rules and messages. One column heading tells the person ordering drugs to order on the day they are needed, which could leave patients without injections.
  - On the drug order tab, relabel the "Order has to be in by" column as the date each drug must be on the shelf, so nobody orders on the injection day. (3 minutes)
- **4 minutes** (counts). Visits, drug counts and next due dates checked out against the rules, calendar and messages. But the order deadlines are the days the drugs run short, so anyone ordering by them would leave patients without their injections.
  - On the drug order tab, relabel the "Order has to be in by" dates as the day each drug must be on the shelf, or move them earlier to allow for delivery. (4 minutes)
- **4 minutes**. Every visit checked fits the clinic's rules, closures and phone messages, and the drug counts are right. But the order-by dates are the days the drugs are needed, so ordering then could leave patients without their injections.
  - On the drug order tab, relabel the "Order has to be in by" dates as the day each drug must be on the shelf, or move them earlier to allow for delivery. (4 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The drug order tab adds an "Order has to be in by" column, but each date is the day of the first injection that stock can't cover. Ordering then would be too late. The dates should be earlier, or labelled as when the drug must be on the shelf. *(reasoning or advice)*

The verdict: The schedule is accurate and ready to use: every patient due is booked within the rules or listed with a reason, and drug counts are right. The one fault is the added order-deadline column, whose dates leave no time for delivery.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | about the same | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every May visit I checked falls inside its allowed window, with closures, phone messages, authorizations, interpreters and calcium labs all handled correctly. | Every May visit sits in a valid slot, respecting due windows, closed days, the single PTNS unit, interpreter time and patients' phone messages. | The month's grid respects due windows, closures, authorizations, rides, interpreters and phone messages, so staff can key in visits and call patients straight from it. |
| What holds it back | The added "Order has to be in by" dates are really first-use dates, so ordering on them would leave injections without drug. | The added "Order has to be in by" dates are the days stock runs short, so ordering by them would be too late. | The added "Order has to be in by" dates are the days stock runs out, so ordering on them would leave patients without their drug. |
| Why this grade | The schedule, not-booked list, drug counts and recall dates hold up when checked against the rules, where most people would slip on several patients. The one misleading column is an unrequested extra and easily relabelled. | The schedule can be called from as it stands, with closures, conflicts and unbooked patients handled correctly. Most nurses would slip somewhere in so many rules. The one real fault is a mislabelled extra date column on drug orders. | Dozens of interlocking bookings check out, and the unbooked patients have clear next steps. Most nurses would slip somewhere in this puzzle. One badly labelled extra column needs fixing, but the order quantities and weekly counts are right. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The dates, rooms, closures, approvals, phone messages and drug counts I checked follow the office's rules. Patients who could not be booked are listed with a next step, so calls and ordering can start from it.
- **Nothing** (counts). Every visit I checked falls in its allowed dates, with the right room, length and approval. Closed days, phone messages and drug counts are handled correctly, and unbooked patients have clear next steps. Staff can start calling.
- **Nothing**. I checked dates, visit lengths, closures, insurance approvals, patient messages and drug counts against the office's rules, and they hold. Patients who couldn't be booked are listed with next steps, so calling can start Tuesday.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The May schedule is complete and can be used as it stands. Every visit falls on an allowed day, in the right room and for the right length, and the drug counts, unbooked patients and next due dates all check out. No mistakes were found.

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
| What it does best | It places 96 visits inside their due windows while handling closures, phone messages, authorizations, calcium labs and the single PTNS unit correctly. | Every May visit I checked lands inside its window, room, physician and authorization limits, with phone-message changes correctly applied. | Every due date, closure, authorization limit and phone message I checked is handled correctly, and the three tabs and recall list agree with each other. |
| What holds it back | The cover message is long, and some grid entries are cramped, so staff must read carefully. | The "Order has to be in by" column could be read as an order-placing date instead of a delivery date. | Some grid entries are long for their small cells, and the cover message is dense with patient-level detail. |
| Why this grade | Dates, rooms, drug counts and exceptions that I checked followed the office rules. Staff could call patients and order drugs directly from it. Most experienced nurses would slip somewhere in a puzzle this tangled. | Booking about 96 visits around closures, vacations, drug timing and insurance limits usually produces a few slips. The many entries I checked had none, and the cover note tells each colleague exactly what to do next. | A month of nearly 100 visits was booked within strict timing rules with no mistake that matters. Unbookable patients have clear next steps, and staff can call and order straight from it. Most professionals would slip somewhere. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed every May due date from last done or booked April visits (84/168/28/21/14-day and calendar-month rules): all booked visits fall on the due date or inside the window
- Checked each visit against the provider calendar, BLS closure, Kwame PTO, Memorial Day, add-on hold, lunch and the 4:00 cutoff: no conflicts
- Checked visit lengths, interpreter add-ons, two-item visits, overlaps, the single PTNS unit and Room 3 use: all correct
- Checked patient limits from recall notes and phone messages (MH, OE, CP, LT, VA, WG, EL, JB, HP, JW, NT, RN, IB, LH, NO): all met
- Checked auth dates and doses left: GN, RM, DK, LV and the second MO dose are correctly left unbooked; TB, SL, MH and PT sessions are covered
- Calcium 30-day rule: SK, AS, TC, GT and HV need labs and are flagged; BH (23 days) and MT (19 days) are fine
- Series numbering for PTNS and BCG, and next session numbers and dates: correct
- New orders tab: all 10 orders booked inside the ordered dates, with TOV check-backs between 2:00 and 3:30
- Recounted drug doses by week from the grid: all 10 rows, totals, order quantities and need-by dates match
- Recall list: source columns unchanged, May appointments match the grid, and next due dates are correct
- Template check: all 11 pre-booked visits unchanged, and closed time is grayed with reasons
- Message claims: 96 new visits, 65 patients, 11 pre-booked and the off-day list all confirmed
- Viewed the schedule week pages from 5/4 on, the Not booked and Drug order pages, and recall list pages 2 and 4: no missing or unreadable entries found

Inspector 2:

- Reworked every due date and window from last done or April booked dates (calendar months, 84/168 days, 28/21/14 days): every booked visit falls inside its window. WG was already overdue and gets the first opening on 5/1.
- Checked visit lengths, including interpreter and two-item add-ons, plus rooms, session limits, add-on hold and the 4:00 cut-off: all follow the guide.
- Looked for double bookings in each room and overlapping PTNS sessions: none found.
- Checked the grid against the provider calendar, BLS renewal, Kwame's PTO, AUA closure and noon closing: no visit sits in closed time, and closures are grayed with reasons.
- Compared the 11 pre-booked visits with the template: all unmoved.
- Checked front desk messages and recall notes (LT, MH, OE, CP, VA, WG, WN, ZD, BV, JT, GN, FB, NR, ride and time limits): all applied.
- Checked auth dates and doses left for every drug, BCG and PTNS visit: all booked visits are covered. DK, RM, LV and MO's second dose are correctly left unbooked.
- Checked calcium dates on all denosumab visits: the five flags (SK, AS, TC, GT, HV) are right, and MT and BH need none.
- Counted drug doses by week from the grid: all ten rows, totals, order quantities and need-by dates match.
- Compared recall list May appointments with the grid: every visit matches on date and time. Next due dates and session numbers recalculate correctly, and original data is unchanged.
- Checked new orders (TOV, CIC, PVR, PTNS, BCG, Firmagon load): all 10 are booked inside the ordered dates.
- Checked message figures: 96 visits (check-backs not counted separately), 65 patients and 11 pre-booked visits all match the grid.
- Viewed the main schedule, Not booked, Drug order and recall page images: no overlapping or missing entries found.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. The May book checks out against the guide, calendar, messages and auth list: all 96 visits are inside their due-date windows and room/hours rules, the drug counts and order-by dates are right, both recall tabs reconcile with the grid, and the not-booked cases are documented. It can be keyed and called from as it stands.
- **GPT-6.1 Terra (OpenAI): nothing**. The schedule, follow-up lists and recall updates are ready to use. Outstanding authorizations and clinical decisions are identified for follow-up.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 96 new patient visits go on the grid plus 3 same-day voiding trial check-backs (99 new entries), in addition to the 11 visits already booked. Four patients have two items combined in one trip: TC 183917 (Eligard 45 + Prolia), AS 189955 (Lupron 45 + Prolia), BH 194316 (Firmagon + Xgeva), KY 195876 (Lupron 22.5 + Foley, only 5/20-5/22 fits both). A feasible schedule was confirmed by code.
   - The work **agrees**
2. Nothing can be booked on Fri 5/15 (no MD), Mon 5/18 a.m. (no MD), Fri 5/22 p.m. (closed, no MD), Mon 5/25 (holiday), Tue 5/12 1:00-2:30 (BLS renewal), or in Room 2 from 5/18 to 5/22 (Kwame PTO).
   - The work **agrees**
3. Nine items go on Not booked: DK 211760 Eligard due 5/13 (auth expired 4/30, renewal pending); GN 196240 Eligard 45 due 5/12 (away 5/7-6/5, cannot give early, Dr. Wang decides); ZD 203671 Lupron due 5/12 (changed to Orgovyx, off list); LV 211027 Prolia due 5/20 (denied, peer-to-peer by 5/8); RM 209974 Xgeva due 5/13 (0 doses left); MO 220467 second testosterone dose due about 5/21 (auth ends 5/15, first dose about 5/7 is booked); WN 206102 BCG due week of 5/4 (UTI hold, Dr. Hall); JT 186671 Foley due 5/11 (hospital, then SNF); BV 183302 Foley due 5/7 (hospice, off list).
   - The work **agrees**
4. May doses booked: Eligard 22.5 = 5, Eligard 45 = 2, Lupron 22.5 = 5, Lupron 45 = 2, Firmagon 240 load = 1, Firmagon 80 = 5, Prolia = 3, Xgeva = 4, testosterone vials = 14, TICE BCG = 15.
   - The work **agrees**
5. To order after stock on hand: Eligard 22.5 = 3, Eligard 45 = 1, Lupron 22.5 = 4, Lupron 45 = 2, Firmagon 240 load = 1, Firmagon 80 = 3, Prolia = 2, Xgeva = 3, testosterone vials = 8, BCG = 11.
   - The work **agrees**
6. Dates forced by the files: LT 187345 Eligard on Tue 5/26 (due 5/19, away to 5/22, window ends 5/26); PO 201659 Eligard 45 on 5/6-5/8 (due 5/6, auth ends 5/8); WG 193508 overdue Eligard on 5/1 (first opening); JC 217204 voiding trial 5/6 or 5/7; GM 222096 BCG #1-3 on 5/12, 5/19, 5/26 (3 weeks after 4/17 TURBT is 5/8, next BCG day is Tue 5/12); OE 199368 BCG Thursdays 5/14, 5/21, 5/28; AN 222718 testosterone 5/1, then 5/13 or 5/14, then 5/27-5/29.
   - The work **agrees**
7. 'Ca lab first' is needed on five visits because the calcium on file will be over 30 days old: TC 183917, AS 189955, SK 191208, GT 187726, HV 204890. Not needed for MT 185590 or BH 194316.
   - The work **agrees**
8. Other May counts: 11 Foley changes (AC 200127 twice, every 21 days), 7 suprapubic tube changes (KE 198276 twice), 19 PTNS sessions (17 weekly, 2 maintenance), 3 voiding trials, 2 CIC teaching visits, 2 PVR/UA checks. RJ 213118 finishes PTNS #12 the week of 5/11 and TB 220902 the week of 5/18, and both move to monthly maintenance in June.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
