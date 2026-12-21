# Build next week's PT treatment schedule

[All jobs](../../../README.md) › [Health support](../../README.md) › [Physical Therapist Aides](../README.md) › everyday assignment for O\*NET task 15251

> **O\*NET task:** Schedule patient appointments with physical therapists and coordinate therapists' schedules.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a five-day physical therapy schedule for a nursing and rehab center, matching patients to available therapists around appointments, nursing care and visits only a PT can do. |
|:---|:---|
| Employer (invented) | Cottonwood Trace Health Services (112 communities in 14 states), Cottonwood Trace Bridgeport, Bridgeport, NE |
| To hand over | Excel workbook with five daily schedule pages and a By Room page |
| Time a person needs from scratch | **5.5 hours** (three estimates: 5, 5.5, 6) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; GPT-6.1 Terra: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 35 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Direct message: Alice Foster, Matthew Hill, Leilani West**  
> Friday, August 14, 2026
>
> **Alice Foster** 10:52  
> Leilani, I'm between meetings so this is quick. I need next week's PT schedule built, Mon 8/17 to Fri 8/21. Usually I rough it in for you but that's not happening today
>
> **Alice Foster** 10:54  
> It's a messy week. Dwight's off Monday, Matthew's at his course Thurs/Fri, Julia is coming over from Alliance on Thursday only. It's all in the availability sheet
>
> **Alice Foster** 10:57  
> Use the blank form (PT_Schedule_BLANK). Five day pages plus the By Room page, every patient on the caseload and the new ones, with time, who's seeing them and the visit code. Block out meetings and time off too, and put yourself down for the two-person assists
>
> **Alice Foster** 10:58  
> Day pages go on the gym door. By Room goes to both nurses' stations, and the front desk calls the outpatients off it
>
> **Alice Foster** 11:01  
> Patrick's OT/ST times are set, work around them. Nursing stuff is in Elizabeth's email, appts are on the front office list. RS-114 is in there if you need to look up a rule
>
> **Matthew Hill** 11:06  
> Can I get all the progress reports that come due next week, plus the 209B recert, on my Mon-Wed? I don't want to leave those for whoever's here Thurs/Fri
>
> **Alice Foster** 11:08  
> Yes please do that. And only use me if you're stuck, I'm buried
>
> **Alice Foster** 11:09  
> Send it back here as one Excel file, PT_Schedule_2026-08-17.xlsx, by end of day. I'll go over it tonight and sign it before anything gets posted. Going into a call now, thank you!!

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Nursing\_items\_wk0817.eml](inputs/Nursing_items_wk0817.eml) · email, 2 KB
- [OT\_ST\_Schedule\_Aug17-21.xlsx](inputs/OT_ST_Schedule_Aug17-21.xlsx) · Excel workbook, 8 KB
- [PT\_Caseload\_2026-08-14.xlsx](inputs/PT_Caseload_2026-08-14.xlsx) · Excel workbook, 9 KB
- [PT\_Schedule\_BLANK\_wk0817.xlsx](inputs/PT_Schedule_BLANK_wk0817.xlsx) · Excel workbook, 15 KB
- [RS-114\_Scheduling\_PT.docx](inputs/RS-114_Scheduling_PT.docx) · Word document, 38 KB
- [Rehab\_Availability\_Aug17-21.xlsx](inputs/Rehab_Availability_Aug17-21.xlsx) · Excel workbook, 6 KB
- [Resident\_Appointments\_Aug17-21.pdf](inputs/Resident_Appointments_Aug17-21.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PT\_Schedule\_2026-08-17.xlsx](output/PT_Schedule_2026-08-17.xlsx) · Excel workbook, 20 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Alice, next week's schedule is ready for your review: the five day pages plus By Room. I fit every ordered visit in at full minutes, and I didn't need to use you for any treatments. I checked it against OT/ST, Elizabeth's list, the appointments, everyone's hours and treatment minutes, and RS-114, and found no conflicts.
>
> **Matthew's PRs and the recert (all Mon-Wed)**
> - **Mon:** 103B, 107A, 110B, OP-41
> - **Tue:** 204A, and the 209B recert (cert ends Wed). He also has the 105A and OP-44 evals.
> - **Wed:** 102A (13:45 visit), 104A, 118, 201B
>
> **Please look at these before you sign**
> 1. **109A:** Mon-Wed uses the last 3 authorized visits. Thu 12:30 and Fri 8:15 are marked HOLD, so nobody treats unless Elizabeth confirms. The HOLD time is counted in Ruben's minutes.
> 2. **201B:** Wednesday's PR falls right on the 10th treatment day. If she misses it, Friday's visit has to be the PR, and you're the only PT here that day.
> 3. **106B:** On Mon/Wed/Fri the only open slot is 9:00-9:45, and he's due at the front door at 9:45. I kept myself free then to walk him over.
> 4. **Julia, Thu:** She has the 113B discharge visit at 10:00, 112A at 11:00, and the 108B eval at 13:00. She's done treating at 14:00.
> 5. **Friday is full:** Ruben and Dwight are both at their treatment-minute limit, so there's no room for add-ons or make-ups. Dwight is also at his limit Thursday.
>
> **Other notes**
> - **117B** is listed on By Room as "No PT this week."
> - **Matthew:** 118 is your last patient Wednesday and ends at 15:30, right when you leave. 112A isn't due next week, but Monday 8/24 will be the 10th treatment day. You have him Wednesday at 14:15 if you'd rather do that PR early.
> - **Wall copies** show only room or case number, initials, time, clinician and code. Time away just says OFF, OUT or AT ALLIANCE.
>
> Nothing gets posted until you've signed. The By Room page has no signature line, so your sign-off goes on the day pages.
>
> The file is `output/PT_Schedule_2026-08-17.xlsx`.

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

- **Nothing**. Every patient is booked for the right days and minutes, with no clashes with other therapy, showers or appointments. Reports due fall on Matthew's days, staff limits hold, and the room page matches. It is ready for Alice's review and signature.
- **Nothing** (counts). Every patient is booked at the right length with an allowed clinician. I found no clashes with therapy, nursing or appointments. Progress reports and the recertification fall on Matthew's days, and the room page matches the day pages.
- **Nothing**. Every patient is booked for the right visits with the right staff. I found no clashes with other therapy, showers or appointments. Matthew's reports fall on Monday to Wednesday, and both views agree. It only needs Alice's planned review and signature.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The schedule is ready for the supervisor's review. All 89 visits avoid clashes with other therapy, showers, appointments and medication times, every report falls on Matthew Hill's days, and the room list matches the day pages. No mistakes were found.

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
| What it does best | Every ordered visit is placed without a clash against medication windows, showers, OT/ST, appointments, staff limits and progress report deadlines, and Alice is never used. | It fits every ordered visit around meds, showers, dialysis, therapy and staff absences, with all due progress reports on Matthew's Monday to Wednesday. | Every visit fits around therapy, showers, medication windows, appointments and staff limits, with all progress reports on Matthew's Monday to Wednesday. |
| What holds it back | No short note tells Alice about tight spots, such as the 109A holds or full clinician days, before she signs. | It comes with no short note telling Alice about tight spots, such as full treatment days or the visits on hold for authorization. | It gives Alice no short note on tight spots or judgment calls, such as the held visits or the full Thursday and Friday loads. |
| Why this grade | This is a dense puzzle where most people would slip on at least one rule. I checked the visits against the source files and found no conflicts, so Alice could review, sign and post it tonight. | A week like this has dozens of clashing rules, and most people would break one or two. This schedule breaks none that matter, leaves the busy director unbooked, and is ready to sign and post. | This is a hard puzzle with dozens of clashing rules, and most people would slip on one or two. This schedule has no mistake that matters, never uses Alice, and is ready to sign and post. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every ordered visit is booked at full length with the right staff. I found no clashes with other therapy, showers, medication times or appointments. Reports fall on Matthew's days, and the pages are ready for Alice's planned review and signature.
- **Nothing** (counts). Every ordered visit is booked at full length with the right kind of therapist. I found no clashes with other therapy, showers, appointments or staff hours, and due reports fall Monday to Wednesday. Only her planned review and signature remain.
- **Nothing**. Every ordered visit is booked at full length with the right staff. I found no clashes with other therapy, showers, medication times or appointments. Both views agree, and the manager only needs her planned review and signature.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The schedule books every ordered visit at full length, with no clashes against therapy, nursing, appointments or staff hours. All reports due fall on Matthew's days, the room page matches the day pages, and the message flags the tight spots. Nothing is wrong with it.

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
| What it does best | Every ordered visit is placed at full length, with no clashes against therapy, showers, medication windows, appointments, staff hours or manual rules. | Every ordered visit is placed at full minutes with no conflicts, and all progress reports and the recert land on Matthew's Monday to Wednesday. | Fits every ordered visit around therapy, nursing, appointment and staffing limits with no conflicts, and puts Matthew's due reports on his Monday to Wednesday. |
| What holds it back | Friday and parts of Thursday are filled to the treatment limit, leaving no slack, though the message says so openly. | The covering message is fairly dense for a busy manager, and the schedule leaves no slack on Friday. | The covering message is somewhat dense for a manager who said she was buried, though everything in it is useful. |
| Why this grade | This is a hard scheduling puzzle with many traps, and I found no conflicts. The supervisor can sign and post it, and the message flags the few risks she needs to know. Most people would miss something. | This was a hard scheduling puzzle with many clashing rules. Every visit fits, the due reports are with the right therapist, the form is used properly, and the real risks are flagged. Most people would miss at least one rule. | Dozens of interlocking rules had to be met at once, and my checks found none broken. Most people would slip on one or two. It also warns the manager about the tight spots before she signs. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Visit counts, minutes and frequency for every caseload and new patient, against the caseload sheet: all match, including the 102A split, 113B's 4 visits, 209B's 45-minute RC and the evals
- Clinician double-booking, merged block lengths against printed times, and the Tx min row: no overlaps, blocks match times, totals recalculate, all at or under each cap
- OT/ST overlap run in code on all 5 days: none. 107A has at least 30 minutes between PT and OT every day
- Showers, med windows (103B, 115A), appointments, dialysis, dental, VA telehealth, podiatry and discharge pickup: no clashes
- The 106B 9:00-9:45 slot on dialysis days is the only one possible, and the message says so
- 10th-treatment-day count for each patient: every PR is on or before its due day with a PT. 209B's RC is before cert end, and all PRs due plus the RC are on Matthew's Mon-Wed
- PT-only codes (EV, PR, RC, DC, FT) are all with PTs. No patient sees more than 3 PT clinicians, and primaries have most visits where possible
- Aide is booked for the full length of every 104A and 212B visit, with no clash with set-up, dining escort, lift competency or cleaning
- Parallel bars (104A, 110B, 204A): no overlaps. 118 is the last patient of the day for each treating clinician
- 109A has 3 authorized visits Mon-Wed and HOLD on Thu and Fri. Outpatient time limits are met
- By Room compared with the day pages: every time, name and code agrees. 117B shows no PT
- Staff hours, time off and meetings against the availability sheet: correct
- All six page images viewed: legible, nothing cut off, and no health information added beyond the form's own legend
- Message claims on PR days, 201B, 112A due 8/24, staff at their limits and Julia's times: all check out

Inspector 2:

- Parsed every merged block on the five day pages: printed times match the grid rows; no mismatches
- Checked all PT visits by code against OT/ST, showers, appointments, resident lunch and the 8:15-16:00 limits: no overlaps
- Compared visit counts, minutes and initials with the caseload and new-patient tab: all ordered visits are there at full minutes, 102A is split, 113B has 4 visits, 117B has none
- Worked out which progress reports come due: 102A, 103B, 104A, 107A, 110B, 118, 201B, 204A and OP-41, plus the 209B recert. All are on Hill Mon-Wed, on or before the 10th treatment day
- Added up treatment minutes per clinician per day: every total matches the Tx min row and is within the availability limit
- Checked clinician hours, meetings and time off against the availability sheet: all blocked out correctly
- Checked the aide column for 104A and 212B: every visit is covered for its full length, with no clash with escort, lift competency or cleaning
- Checked the special rules: 103B and 115A med windows, 107A rest gap, 118 last for each clinician, no parallel-bar overlap, 109A HOLD on Thu and Fri, OP-38/41/44 time limits, 215A mornings, 201B after 9:30. All met
- Checked 3x and 2x spacing, primary-clinician share and the three-clinician maximum: all met
- Compared By Room with the day pages by code: no differences
- Viewed all six page images: readable, one page each, no health information beyond the allowed fields and HOLD
- Checked the message's claims (106B slot, 201B fallback, 112A due 8/24, Kelly's times, Friday and Thursday limits): all are supported by the files

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. The schedule is complete and internally consistent: every ordered visit is placed at full minutes, and staff time off, meetings, OT/ST, appointments, meals, precautions and equipment limits are respected. It is ready for Alice to sign and post.
- **GPT-6.1 Terra (OpenAI): nothing**. The schedule is ready for Alice’s requested review and sign-off before posting.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Volume: 23 patients (20 on the active list, with 117B left off because it is on hold, plus 105A, 108B and OP-44), 84 patient-days and 89 bookings (102A is split, two 30-minute bookings a day), 3,735 treatment minutes against 4,890 available. Everything fits. A full schedule was solved that meets every rule with no minutes booked to Foster.
   - The work **agrees**
2. Progress reports due in the week, from 10 minus the tx-day count: 107A and 204A on the first visit (107A Mon); 103B by Tue; 110B by Wed; 102A by Thu; 104A and 118 by Fri; 201B and OP-41 by the second visit. All nine can be booked early with Hill on Mon-Wed, as he asked. OP-41 must then be Mon or Wed at 14:30 or later. No others reach the 10th treatment day.
   - The work **agrees**
3. 209B recert: 45 minutes with Hill on or before Wed 8/19 (cert end date), replacing one of three visits. The other two are 30 minutes.
   - The work **agrees**
4. PT-only evals and discharge: 105A eval Tue 8/18, 60 min, then 45 min Wed-Fri; 108B eval Thu 8/20, 60 min, with Kelly (or Foster), then 45 min Fri; OP-44 eval Tue or Thu, done by 11:00. 113B family training with Hill Wed 13:00-13:45 and a 60-minute DC visit by Kelly or Foster Thu between 9:00 and 11:45.
   - The work **agrees**
5. 106B has only one possible slot on Mon, Wed and Fri: 9:00-9:45, between OT (ends 9:00) and the front door time for dialysis (9:45).
   - The work **agrees**
6. 109A: visits Mon, Tue and Wed use authorized visits 10-12 and the auth ends 8/19, so Thu 8/20 and Fri 8/21 are kept on the schedule and marked HOLD.
   - The work **agrees**
7. 118 (contact precautions) is treated every day as the last patient of whichever clinician sees him. 104A (5 x 60) and 212B (3 x 45) also appear in West's column, never overlapping each other or her own blocks (8:00-8:30, 11:30-12:45, Wed 13:30-14:15, Fri 14:00-15:00). 104A, 110B and 204A never overlap on the parallel bars.
   - The work **agrees**
8. Medication windows: 103B falls wholly within 8:45-10:00 or 13:45-15:00. 115A falls within 9:45-11:45 or 13:45-15:30, and since OT is 11:00-11:45 daily and VA telehealth is Fri 10:00-11:00, his Friday visit must be 13:45-15:30.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
