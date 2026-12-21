# Build the January dialysis floor schedule

[All jobs](../../../README.md) › [Management](../../README.md) › [Medical and Health Services Managers](../README.md) › everyday assignment for O\*NET task 52

> **O\*NET task:** Establish work schedules and assignments for staff, according to workload, space, and equipment availability.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a four-week staff schedule and daily station assignments for a small dialysis unit, working around time off, machine maintenance and a new patient. |
|:---|:---|
| Employer (invented) | Chequest Creek Dialysis Center, Bloomfield, IA |
| To hand over | Excel workbook with posting grid, daily assignments, time off answers and maintenance picks |
| Time a person needs from scratch | **10 hours** (three estimates: 9, 10, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Floor scheduling** (group chat, Chequest Creek Dialysis Center)  
> Friday, December 11, 2026
>
> **Diana Hall** 8:12 AM  
> Morning. I need the next floor schedule, Sunday Jan 3 through Saturday Jan 30. Please get it to me by Wednesday 12/16. I'll post it Friday 12/18.
>
> **Diana Hall** 8:15 AM  
> One Excel workbook with:
> 1. The four-week grid for the break room board. All eight floor staff, every day, shift codes, hours per week. It has to print on one landscape page.
> 2. Daily assignments for the charge nurse binder, for every day we're open. Who's in charge, second nurse if there is one, who opens, and which stations each caregiver has on each turn. If a patient has to sit somewhere different that day, show it there.
> 3. A yes or no on each time off request, with the reason if it's a no.
>
> **Diana Hall** 8:19 AM  
> Everything is in the folder: roster, time off export, chair schedule as of today, staffing policy, floor map, and the letter from Hawkeye about the machine PMs. They want us to pick two of their dates and say which three machines go on each. Build that into the schedule and put the picks in the workbook so I can send them back.
>
> **Diana Hall** 8:22 AM  
> New patient starts Tuesday 1/12 on TTS, chart 2265. He's at the bottom of the TTS tab with no station. Give him one he can keep. Chart 2240 is away 1/18 to 1/30. Hold that chair.
>
> **Kwame Duncan** 8:31 AM  
> Backup machine is still at Hawkeye, probably February. So we have the 12 on the floor plus the one in isolation.
>
> **Diana Hall** 8:34 AM  
> Thanks Kwame. Last thing on the schedule: only the eight people on the roster go on it. No managers filling in and no agency. They can cover it without overtime. Where time off requests collide, go by the policy.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [OPS-204\_floor\_staffing\_policy.docx](inputs/OPS-204_floor_staffing_policy.docx) · Word document, 38 KB
- [PM\_visit\_letter\_WO-26-4471.pdf](inputs/PM_visit_letter_WO-26-4471.pdf) · PDF, 3 KB
- [floor\_map.pdf](inputs/floor_map.pdf) · PDF, 2 KB
- [floor\_staff\_roster.xlsx](inputs/floor_staff_roster.xlsx) · Excel workbook, 6 KB
- [patient\_chair\_schedule\_2026-12-11.xlsx](inputs/patient_chair_schedule_2026-12-11.xlsx) · Excel workbook, 9 KB
- [time\_off\_requests\_jan2027.csv](inputs/time_off_requests_jan2027.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Floor\_Schedule\_2027-01-03\_to\_01-30.xlsx](output/Floor_Schedule_2027-01-03_to_01-30.xlsx) · Excel workbook, 35 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Diana, the January 3 to 30 schedule workbook is ready. All 24 open days are covered by the eight people on the roster. Nobody goes over 40 hours in a week, and everyone is within 3 hours of budget each pay period. I checked every day against the staffing policy and the 12/11 chair schedule.
>
> **Time off:** six yes, one no. The no is Jonathan Elliott for Saturday 1/23. Kwame and Anna asked for that day first, and the limit is two. Jonathan is scheduled to open that day.
>
> **Hawkeye visits:**
>
> | Date | Machines | Patient moves that day |
> |---|---|---|
> | Tue 1/12 | Stations 10, 11, 13 | None |
> | Thu 1/21 | Stations 1, 6, 7 | 2126 to Station 12, 2151 to Station 10, 2238 to Station 11 |
>
> - **Why these dates:** on Wednesday 1/13 and Friday 1/22 there aren't enough open chairs to free three machines.
> - **Deadline:** Hawkeye is holding the dates until December 23.
>
> **Chairs**
> - **Chart 2265:** Station 9, permanently. It stays clear of both service visits. The chair schedule file still says TBD, so someone needs to update it.
> - **Chart 2240:** Station 6 is held on Turn 1 from 1/18 through 1/29, and the patient is back Monday 2/1.
>
> **Before you print or send**
> - **Break room:** post only the first tab. Approved days off show as "REQ" with no reason given.
> - **Hawkeye:** send only the "Hawkeye PM Picks" tab, not the whole workbook. Other tabs have patient information.
> - **Binder:** the four "Daily" tabs print one page per day.
> - **Changes:** if you change a shift on the grid, the hours update but the daily pages don't. Change those by hand.
>
> **Things to know**
> - **Tue/Thu/Sat staffing:** chart 2265 makes nine patients, so those days need three caregivers from 1/12 on. It also brings them to three catheters, so one more would require a second nurse.
> - **Keoni Carlson:** Keoni isn't immune to hepatitis B yet, so I kept Keoni off Station 13. Keep that in mind if you swap shifts on a Monday, Wednesday or Friday.
>
> I also added two tabs you didn't ask for: one listing the chair changes and one checking hours and coverage.
>
> Files are in output/:
> - Floor_Schedule_2027-01-03_to_01-30.xlsx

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

- **Nothing**. The schedule covers every open day with the eight staff, stays within the hours and safety rules, answers each time off request correctly, and fits the machine service in. It prints cleanly and can be posted.
- **Nothing** (counts). The posted grid matches every daily sheet. Staffing, hours, time off, machine service dates and patient moves all follow the clinic's policy. It prints as asked, so it can be posted, filed and sent.
- **Nothing**. The staff grid, daily sheets, time off answers and machine service picks agree with each other and follow the staffing policy. Hours, station moves and the new patient's chair all check out, and the grid prints on one page.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The schedule is ready to use. Every day is staffed to policy without overtime, the daily sheets match the one-page grid, and the time off answers, machine service dates and patient moves all hold up. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every shift, station and machine-service choice satisfies all the staffing, hepatitis B, lift and hours rules at once, with matching daily sheets. | Every shift, station, machine date and time off answer fits the staffing policy together, with no overtime and no unsafe patient placement. | Every staffing, isolation, hours and time off rule is met across all 24 open days, and the daily sheets match the posted grid exactly. |
| What holds it back | Daily sheets are typed text, so any later change to the grid must be copied onto them by hand. | The daily sheets are typed in by hand, so a later shift change on the grid will not carry through to them. | Daily sheets are typed by hand rather than linked to the grid, and they do not split nurse coverage on Turn 1. |
| Why this grade | The schedule can be posted as it stands. My checks of hours, days off, nurse cover and patient moves found no broken rule, where most managers juggling this many limits by hand would miss one or two. | Many rules collide here: hours limits, isolation-room immunity, lift patients, machine service and leave. This schedule meets them all, prints ready to post, and adds a check sheet. Most managers would miss at least one. | The manager could post and file this as is. It picks workable machine service dates, seats the new patient permanently, answers time off correctly and breaks no policy rule, where most hand-built schedules would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every open day is properly staffed within the clinic's rules, the daily sheets match the posted grid, time off follows policy, and the machine service dates and patient moves work. It prints cleanly and is ready to post.
- **Nothing** (counts). Every open day is properly staffed within the policy's limits, daily pages match the posted grid, time off follows the rules, and the machine service dates and patient moves work. It can be posted and sent.
- **Nothing**. Every open day is properly staffed within the policy's limits, the daily pages match the grid, time off answers follow the rules, and the machine service dates work. It can be posted, filed and sent as it stands.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook is ready to use. All 24 open days are staffed within policy, the daily sheets match the posted grid, and the time off answers, machine service dates and patient moves are right. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every day meets the staffing, hepatitis B, hours and time-off rules, and the daily sheets match the posted grid exactly. | It satisfies every staffing, hepatitis B, time-off and machine-service rule at once, with ready-to-print daily pages that match the posted grid. | Every open day is correctly staffed within all the policy limits, and the grid, daily sheets and machine service dates agree with each other. |
| What holds it back | Daily sheets are typed in by hand, so any shift swap on the grid must be re-entered there. | Daily pages do not update when a shift changes on the grid, so any later swap must be corrected by hand. | The daily assignment sheets do not update when someone changes a shift on the grid, so later swaps must be corrected by hand. |
| Why this grade | The schedule can be posted as it stands. It handles all the conflicting rules correctly, picks workable repair dates, gives the new patient a lasting chair, and warns what must not be shared. Most managers would slip somewhere. | Many interlocking rules had to hold across 24 days, and I found none broken. The manager can post, file and send each part as is. Most experienced schedulers would miss at least one rule. | The schedule satisfies many interlocking staffing, safety and time-off rules with no error found. It picks the workable service dates, places the new patient sensibly, and is ready to post, file and send. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared the grid with the daily sheets by script for all 24 open days: same people and same opener every day, no mismatches.
- Hours: recalculated weekly totals match. Highest week is 39.5, and the largest pay-period variance is +3.0 against a limit of 6.
- Policy limits: no one works more than four days in a row or more than two Saturdays.
- Roles: charge is always a charge-qualified RN, openers are all signed off for the water room, and every Mon/Wed/Fri has a second nurse.
- Caregiver loads: no one has more than four patients in a turn. Tue/Thu/Sat goes from 8 to 9 patients and from two to three caregivers on 1/12.
- Station 13: every caregiver and second nurse is hepatitis B immune, Keoni Carlson is never assigned there, and the patients at Stations 10 and 11 on that turn are immune.
- Availability: Stone has no Tue or Thu shifts from 1/12, and Elliott has no Mondays.
- Time off: applied the two-person limit in order of submission. Six yes and one no (Elliott, 1/23) is correct, and no one granted time off is scheduled on those days.
- Hawkeye picks: worked out independently. Station 13 must be serviced on a Tue or Thu, and 1/13 and 1/22 lack open chairs. The six stations, serial numbers and due dates match the letter.
- Patient moves on 1/21: the Hoyer patient 2126 goes to wide bay 12, and 2151 and 2238 go to open Stations 10 and 11. No moves are needed on 1/12.
- Chart 2265 at Station 9 is free on Tue/Thu/Sat and clear of both service visits. Chart 2240's Station 6 is held on Turn 1 from 1/18 to 1/29.
- Catheter locations and patient counts on the daily sheets match the 12/11 chair schedule.
- Printing: the grid fits one landscape page with no patient information, and the daily tabs print 24 pages, one per day. No clipped or overlapping text on the pages viewed.
- The statements in the message were checked against the workbook and inputs, and they hold.

Inspector 2:

- Compared the posted grid with all 24 daily sheets by script: same people and same opener every day, with exactly the charge nurse, second nurse and caregivers required and no extras.
- Rebuilt the patients for every day and turn from the 12/11 chair schedule, including 2265 from 1/12, 2240 away and the 1/21 moves. Stations covered, patient counts and catheter stations all match, and no caregiver has more than 4 patients.
- Charge nurses are all charge-qualified RNs, openers are all water-room signed off, and a nurse is second on every Mon/Wed/Fri. Tue/Thu/Sat has at most 3 catheters, so no second nurse is needed.
- Station 13: Keoni Carlson (titer &lt;5) is never the caregiver. Every caregiver and nurse assigned there is immune, and the shared patients at Stations 10 and 11 are immune (326 and 58).
- Hours: weekly totals are right, with a highest week of 39.5. Pay-period variances run from -1.0 to +3.0 after PTO and sick hours, no one works more than 4 days in a row, and no one works more than 2 Saturdays.
- Availability: Stone is off Tue/Thu from 1/12, Elliott is off Mondays, and all approved time off is kept clear on the grid.
- Time off: six yes and one no (Elliott, 1/23) follows submission order and the two-person limit. Dates, hours and timestamps match the export.
- Hawkeye picks: the six machines due 1/31, their serial numbers and both offered dates match the letter. The stations are free on 1/12 and 1/21 with the moves shown, and 1/13 and 1/22 do not have enough open chairs.
- Chair moves: the Hoyer patient 2126 goes to the other wide bay (12). Station 9 for 2265 is open on TTS and clear of both visits. Station 6 is held on Turn 1 from 1/18 to 1/29.
- Printing: rendered to PDF, the grid fits one landscape page, each of the 24 days prints on its own page, and nothing is cut off. The posted tab has no patient information.
- Cover message: its counts, dates, moves and warnings agree with the workbook and the input files.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Every Mon/Wed/Fri needs 5 people on D shifts: 1 charge RN, 1 second nurse and 3 caregivers. Turn 1 has 12 patients (11 from 1/18 while chart 2240 is away) and turn 2 has 11, so 3 caregivers at no more than 4 each. The second nurse is required by the 4 catheter patients on turn 1 and by Station 13 being in use on turn 2.
   - The work **agrees**
2. Tue/Thu/Sat needs 3 people on S shifts on 1/5, 1/7 and 1/9 (charge RN plus 2 caregivers for 8 patients) and 4 from 1/12 on (charge RN plus 3 caregivers for 9 patients). The new patient brings catheters to 3, which is not more than 3, so no second nurse is needed.
   - The work **agrees**
3. Whole schedule: 12 MWF days x 5 = 60 D shifts, and 3 x 3 + 9 x 4 = 45 S shifts, 105 in all. Paid hours are 60 x 10.5 + 45 x 7 + 24 openers x 0.5 = 957. A solver found a schedule that meets every policy limit (40 hours a week, within 6 hours of budget per pay period, two Saturdays each, four days in a row), so no overtime is needed. Many different grids are valid.
   - The work **agrees**
4. Time off: six requests are yes (Wagner 1/11-1/16, Kelley drill 1/9-1/10, Duncan 1/22-1/23, Espinoza 1/23, Gutierrez 1/27, Carlson 1/7-1/8). Elliott's TO-1209 for 1/23 is no, because Duncan (11/16) and Espinoza (11/30) asked first and policy 6.1 allows two people off per day.
   - The work **agrees**
5. PM visits are Tue 1/12 and Thu 1/21. Wed 1/13 and Fri 1/22 do not work: MWF turn 1 fills all 12 floor stations on 1/13 and leaves only one free on 1/22, and Station 13 is used every MWF. The six machines due are Stations 1, 6, 7, 10, 11 and 13, three per visit.
   - The work **agrees**
6. New patient 2265 goes in Station 9. Of the open TTS stations (9 to 12), 10 and 11 are due for PM, and 12 is the only other wide bay, needed for lift patient 2126 when Station 1 is serviced. Station 9 never has to move.
   - The work **agrees**
7. Patient moves with the natural split (1, 6, 7 on one date and 10, 11, 13 on the other): on the first, 2126 goes from Station 1 to 12 (Hoyer lift), and 2151 and 2238 go from 6 and 7 to 10 and 11. On the second nobody moves. Other splits are valid if 2126 goes to Station 12 and nobody is put in Station 13.
   - The work **agrees**
8. On MWF turn 2 the Station 13 caregiver can also have only immune patients. The workable grouping is 1-4, 5-8 and 10-11-13, since charts 2133 (titer 326) and 2209 (titer 58) are immune. Carlson (titer under 5) cannot be that caregiver. Stone is unavailable Tue/Thu from 1/12 and Elliott is unavailable Mondays.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
