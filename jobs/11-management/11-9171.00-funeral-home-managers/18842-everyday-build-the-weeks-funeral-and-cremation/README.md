# Build the week's funeral and cremation schedule

[All jobs](../../../README.md) › [Management](../../README.md) › [Funeral Home Managers](../README.md) › everyday assignment for O\*NET task 18842

> **O\*NET task:** Schedule funerals, burials, or cremations.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Fit twelve new funerals, burials and cremations around confirmed bookings for one week, and issue the board, crematory run, vehicle schedule and call list. |
|:---|:---|
| Employer (invented) | Northland Harbor Cooperative, Memorial Services Division, Green Bay, WI |
| To hand over | Excel workbook (board, cases, crematory, vehicles, calls) and one-page PDF of the weekly board |
| Time a person needs from scratch | **5.5 hours** (three estimates: 5, 5.5, 6) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; Muse Ember: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order MS-118426**  
> **Queue:** Memorial Services / Green Bay group / Group Manager  
> **Opened by:** Kathryn Bergstrom, Director of Funeral Operations, Northland Harbor Cooperative  
> **Opened:** Fri 11/13/2026, 12:40 pm  
> **Due:** Fri 11/13/2026, 5:00 pm  
> **Subject:** Service and cremation schedule, Mon 11/16 to Sat 11/21
>
> Build next week's board for Preble, Howard, De Pere and the Care Center. Twelve open cases need dates and times. They go around what is already confirmed. Confirmed bookings do not move.
>
> Send two files:
>
> 1. **Excel workbook** with these sheets:
>    - **Board.** The week by day, confirmed bookings and new cases together, in time order.
>    - **Cases.** One line for each of the twelve. Room or church, doors, service start and end, departure, cemetery arrival, committal end. For cremations, the slot and when the urn is ready. If the family is not getting its first choice, say what they asked for and why it can't be done.
>    - **Crematory.** Every slot, Monday to Friday, filled or open.
>    - **Vehicles.** Hearses, limousine and Van 1, with out and back times for every trip.
>    - **Calls.** For Teresa Patterson. Which outside holds to confirm, which to release, and which families to call back with a changed time.
> 2. **PDF of the board**, one landscape page, for posting at all four buildings.
>
> Follow FS-GB-07. I want exact clock times, not "morning" or "TBD". Where a permit or release has not come in yet, schedule on the date we were given and mark the line as waiting on it.
>
> Case numbers and initials only, in both files.
>
> Teresa starts calling at 5:00, and the outside holds lapse at 9:00 Monday. The times in the two files must match.
>
> Attached:
> - open_cases_2026-11-13.xlsx
> - board_bookings_wk47.csv
> - outside_availability_log.docx
> - email_fleet_wk47.eml
> - email_crematory_wk47.eml
> - scheduling_standards_FS-GB-07.pdf
>
> K. Bergstrom

Files that came with it ([all of them as text](inputs-as-text.md)):

- [board\_bookings\_wk47.csv](inputs/board_bookings_wk47.csv) · CSV table, 1 KB
- [email\_crematory\_wk47.eml](inputs/email_crematory_wk47.eml) · email, 1 KB
- [email\_fleet\_wk47.eml](inputs/email_fleet_wk47.eml) · email, 1 KB
- [open\_cases\_2026-11-13.xlsx](inputs/open_cases_2026-11-13.xlsx) · Excel workbook, 10 KB
- [outside\_availability\_log.docx](inputs/outside_availability_log.docx) · Word document, 38 KB
- [scheduling\_standards\_FS-GB-07.pdf](inputs/scheduling_standards_FS-GB-07.pdf) · PDF, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Green\_Bay\_board\_wk47.pdf](output/Green_Bay_board_wk47.pdf) · PDF, 38 KB
- [Green\_Bay\_schedule\_wk47.xlsx](output/Green_Bay_schedule_wk47.xlsx) · Excel workbook, 23 KB

Green\_Bay\_board\_wk47.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Green_Bay_board_wk47.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Kathryn,
>
> The workbook and the one-page board PDF are ready. All twelve cases have dates and clock times, no confirmed booking moved, and the times in the two files match. I found no overlaps in rooms, hearses, limousine, Van 1 or crematory slots.
>
> **Five families do not get their first choice**
>
> | Case | Asked for | Gets | Why |
> |---|---|---|---|
> | 0608 C.W. | Thu 6:00 pm | **Tue 11/17, 6:00 pm** | PRE Main is taken Thursday and Wednesday evenings. A Thursday service would also miss the daughter's Friday 5:00 pm urn deadline. |
> | 0607 L.S. | Tue 11:00 am | **Wed 11/18, 11:00 am** | Only one hearse is running Tuesday, and 0604 has no other day. |
> | 0606 R.K. | Thu 11:00 am | **Thu 11/19, 12:00 pm** | The honor guard's earliest time at the grave is 1:30 pm. |
> | 0614 P.F. | Fri 2:00 pm | **Fri 11/20, 1:00 pm** | PRE Main is needed from 3:00 pm for 0605's visitation, which has already been announced. |
> | 0605 T.D. | Sat 11:00 am | **Sat 11/21, 10:00 am** | Preble Hill's gate rule is 12:00 noon on Saturdays. |
>
> **For tonight**
> - **Preble Hill comes first.** 0613's grave is for Monday 11:00 am and the hearse is due at 10:45, so this call can't wait for the 9:00 am Monday lapse.
> - **The rabbi may be out of reach at 5:00.** The Sabbath starts at sundown, about 4:27 pm. If you read this before then, have someone call him and the 0613 family now. Otherwise Teresa should call after 6:00 pm Saturday.
> - **Call 0608 first among the families.** Their service is now two days sooner.
> - **Hold off posting the PDF** until the five families have been told. Florists and newspapers take their times from it.
>
> **Waiting on paperwork**
> - 0614: permit due Mon 4:30 pm
> - 0609: permit due Tue 11:00 am
> - 0611: release and permit due Wed 12:00 pm
>
> Fallback slots are on the Crematory and Calls sheets.
>
> **What I assumed**
> - The state cremation waiting period is 48 hours. FS-GB-07 doesn't give the number.
> - 0610 goes from the airport to the Care Center on Tuesday, then to DEP on Thursday. That keeps the DEP chapel free until Thursday.
> - Lead-car urn runs and the Van 2 pickup take 60 minutes, since the standards give no figure.
> - PRE Main is held for 0605 until 8:30 am Saturday, when the casket is due at the church.
>
> **Still open:** 0611's file doesn't say where the family wants to collect the urn. It's on Teresa's list to ask.
>
> Files are in /work/output:
> - Green_Bay_schedule_wk47.xlsx
> - Green_Bay_board_wk47.pdf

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

- **Nothing**. All twelve cases have exact times that fit the confirmed bookings, outside holds, vehicles and house rules. The two files agree, lines waiting on paperwork are marked, and the call list is ready for Teresa to use at 5:00.
- **Nothing** (counts). All twelve cases have exact times that fit the confirmed bookings, vehicles, cemeteries and cremation rules. Changed times are explained, the call list is ready to use, and the posted board matches the workbook.
- **Nothing**. All twelve cases have workable exact times that fit the confirmed bookings, cemetery limits, vehicles and cremation rules. The two files match, late paperwork is marked, and the call list is ready to use tonight.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The schedule places all twelve cases at exact times without clashing with confirmed bookings, and follows the house rules on rooms, hearses and cremations. The workbook and one-page board match, and the call list is complete. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | about the same | better |
| What it does best | Every one of the twelve cases lands on a workable time that respects room, hearse, cemetery, permit and crematory limits, with the reasons shown. | All twelve cases are placed without clashes, and each changed time is justified by the exact room, hearse, cemetery or permit limit. | Every room, hearse, cemetery and cremation conflict is resolved correctly under the house rules, with the arithmetic shown for each changed family time. |
| What holds it back | The Cases sheet is very wide with dense reason and notes cells, so it is slow to scan and tiny when printed. | The posted board and the Cases sheet are dense with small text, so staff must look closely to find their line. | The Cases sheet is very wide with dense reason and note columns, so it is slow to read or print. |
| Why this grade | All the tricky conflicts are solved correctly and both files agree. The call list tells Teresa who to ring first, what to release and what to say. Most managers would slip somewhere in one afternoon. | Every hard conflict is solved correctly under the house rules, and the two files match. The call list is ready to use at 5:00, with fallback plans for late permits. Most managers would slip somewhere in four hours. | All twelve cases get workable exact times with no clashes, and both files match. The call list is ready to use and adds fallback plans for late permits. Most managers would slip somewhere in an afternoon. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All twelve cases have exact times that follow the standards and fit the outside holds. I found no clashes or moved bookings. The two files agree, and Teresa can call straight from her list.
- **Nothing** (counts). All twelve cases have exact, workable times that follow the standards. No confirmed booking moved, nothing overlaps, and the two files agree. Teresa's call list is ready to use, and missing permits are clearly marked.
- **Nothing**. All twelve cases have exact times that follow the house rules and fit around confirmed bookings. Rooms, vehicles and cremation slots do not clash, the two files match, and the call list is ready for tonight.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All twelve cases get exact, workable times that follow the standards and leave confirmed bookings alone. The workbook and one-page board match, and the call list shows what to confirm, release and explain. Nothing wrong was found; it can be used as it stands.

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
| What it does best | Every case has rule-compliant clock times with no clashes, and each changed family gets a clear, worked reason. | Every one of the twelve cases is placed correctly around fixed bookings, with clear arithmetic showing why each refused first choice could not work. | Every one of the twelve cases gets a conflict-free, rule-compliant clock time, with changed times justified by worked arithmetic. |
| What holds it back | The Cases sheet is very wide with dense notes, so it is hard to read when printed. | The board and Cases sheet are dense, with small type and long explanatory cells that take effort to read or print. | The Cases sheet is very wide and wordy, so it is hard to read when printed or scanned quickly. |
| Why this grade | All twelve cases are scheduled correctly around fixed bookings, and both files match. The call list is ready to use and spots practical issues, such as reaching the rabbi before the Sabbath, that many busy managers would miss. | The schedule works with no clashes, follows the house rules, and matches across both files. The call list is ready to use and spots practical issues, such as the rabbi's Sabbath, that many managers would miss. | All twelve funerals and cremations fit around fixed bookings without clashes. The call list is ready to use, paperwork delays have fallback slots, and urgent calls are flagged. Most managers working one afternoon would miss something. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Placed all twelve cases myself from the case list, availability log, the two emails and FS-GB-07, then compared. Every date and time agrees.
- 0605: 11:00 reaches the Preble Hill gate at 12:45 and 10:30 at 12:15. 10:00 arrives 11:45, the nearest start that meets the noon rule. Correct.
- 0606: 12:00 service arrives 1:25 for the 1:30 honor guard. The stated waits of 65 and 35 minutes for 11:00 and 11:30 are correct.
- 0607 and 0604 on Tuesday: Hearse 2 is in the shop and 0604 has no other workable day, so 0607 on Wednesday is correct. The 10 minutes added for 30 cars is correct.
- 0608: PRE Main is unavailable Wed and Thu evenings and HOW seats only 130. Tue service, Thu slot 1 with slot 2 left empty, urn Fri noon all meet the standards and the daughter's deadline.
- 0614: the 1:00 pm service clears PRE Main at 2:45, before the 0605 hold at 3:00. A 1:30 service would overlap. Correct.
- Crematory: permit times, 48-hour wait, Wednesday closure, first qualifying slot, urn-ready times and the 7/4/1/3 slot count all check out.
- Vehicles: hearse, limousine and Van 1 holds recalculated under section 3. A scripted check found no overlaps, and confirmed bookings are unchanged.
- Rooms: the 60-minute holds before and after and the overnight holds at PRE and DEP are right, with no overlaps.
- Calls sheet: 12 confirms and 5 releases match the availability log. All five changed families and the affected officiants are listed.
- Scripted comparison of the workbook Board text with the PDF found no differences. The clock times shown in the page images also match.
- PDF is one landscape letter page with nothing cut off or overlapping. Both files use case numbers and initials only.
- Message claims checked against the files, including the five changes, the assumptions and Friday sundown of about 4:27 pm. All hold.

Inspector 2:

- Built the week independently from FS-GB-07, the bookings, the emails and the availability log before comparing: all twelve dates, start times and cremation slots agree with the submission.
- Room holds (60 min before doors, 60 min after the last event) recalculated for PRE Main, HOW and DEP: no overlaps. 0614 at 1:00 pm is the latest start that clears 0605's 3:00 pm hold.
- Hearse and limousine holds recalculated for every burial: all correct, no double booking. Tuesday has one hearse, so 0607 moving to Wednesday is right.
- Procession times, including +10 minutes for 0605 (60 cars) and 0607 (30 cars): arrivals at 11:45 am and 12:20 pm are right, and 0604, 0606 and 0610 are also right.
- 0605 Saturday gate rule: 11:00 arrives 12:45 pm, 10:30 arrives 12:15 pm, 10:00 arrives 11:45 am, as stated.
- 0606 honor guard wait: 11:00 gives 65 minutes, 11:30 gives 35, 12:00 gives 5, as stated.
- Crematory: 48-hour wait, permits, pacemaker, Wednesday closure, the over-300 lb rule and next-business-day urns all hold. The count of 7 filled, 4 open, 1 kept empty and 3 closed is right.
- Van 1: eight trips checked for overlap, the 30-minutes-before-doors rule, the cargo desk hours and the confirmed 0598 trip. All work.
- Calls sheet checked line by line against the availability log: 12 to confirm, 5 to release and 5 changed families are complete and correct.
- Confirmed bookings on the board match the CSV, and cancelled 0602 is correctly left off.
- PDF compared with the Board sheet row by row: times, vehicles, room holds and statuses match. It is one landscape page with nothing cut off or overlapping.
- Privacy: decedents appear only by case number and initials in both files.
- Message claims checked, including sundown (calculated at about 4:28 pm on 11/13 against 'about 4:27') and the reasons for the five changes. All hold.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. All twelve cases are scheduled with exact times that recompute correctly from FS-GB-07, no confirmed booking moved, no room/vehicle/crematory overlap, the five departures from first choice are each genuinely forced, and the board PDF matches the workbook line for line. Only cosmetic nits remain.
- **Muse Ember (Meta): nothing**. Work follows FS-GB-07, no confirmed booking moved, no room/vehicle/crematory overlaps, times match between files, waiting permits flagged, and changed-time families explained. Small disclosed assumptions do not change use.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Tue 11/17 church conflict: 0604 keeps Tue (St. Brendan has no Wed opening and no priest Thu/Fri). 0607 moves to its second choice, Wed 11/18 at 11:00, because Hearse 2 is in the shop Tue and only one hearse is free. 0604: church vis 9:30, Mass 11:00-12:00, depart 12:15, arrive 12:20, committal ends 12:40, Hearse 1 held 8:00-1:40. 0607: vis 9-11, service 11:00-11:45, depart 12:00, arrive Duck Creek 12:20 (10 min plus 10 for 30 cars), ends 12:40, hearse held 7:30-1:40.
   - The work **agrees**
2. 0608 (340 lb) cannot have Thu evening (PRE Main held for the Service of Remembrance; a Fri cremation would also give the urn Mon, too late). Wed evening is taken by 0601. So Tue 11/17 PRE Main, vis 3-6, service 6:00-6:45 pm. Cremation Thu 11/19 slot 1 (7:30) with slot 2 empty, since Wed is closed. Urn ready Fri 11/20 noon, before the Fri 5 pm deadline.
   - The work **agrees**
3. 0606 Thu 11/19 at HOW Chapel moves from 11:00 to 12:00: vis 10-12, service 12:00-12:45, depart 1:00, arrive Bayshore 1:25, honors 1:30-2:00, hearse held 12:00-3:00. An 11:00 start would arrive 12:25 and wait 65 min. Confirm the 1:30 honor guard hold and release 2:30.
   - The work **agrees**
4. 0614 memorial Fri 11/20 PRE Main moves from 2:00 to 1:00 pm: gathering 12-1, service 1:00-1:45, room hold 11:00-2:45. A 2:00 start would hold the room to 3:45 and a 1:30 start to 3:15, both overlapping the 0605 hold that starts at 3:00 for the fixed 4-7 pm visitation. HOW is held by 0598 and DEP is too small and in use.
   - The work **agrees**
5. 0605 Sat 11/21 at Bayview Covenant moves from 11:00 to 10:00: vis 9-10, service 10:00-11:00, depart 11:15, arrive Preble Hill 11:45 (20 min plus 10 for 60 cars), before the noon gate cutoff. 10:30 would arrive 12:15. Fire honors end 12:15, hearse and limousine held 7:30-1:15.
   - The work **agrees**
6. Crematory: Mon slot 1 0599, slot 2 0612 (urn Tue noon), slot 3 open. Tue slot 1 T-118, slot 2 0614 (permit due Mon 4:30 pm, urn Wed noon), slot 3 0609 (permit due Tue 11:00 am, urn Wed noon). Wed closed. Thu slot 1 0608, slot 2 left empty, slot 3 0611 (ME release Wed noon, urn Fri noon). Fri all open. 0609, 0611 and 0614 are marked as waiting on permit or release.
   - The work **agrees**
7. First choices met: 0613 graveside Mon 11/16 at 11:00, ends 11:30, Hearse 2 held 9:45-12:30 (Hearse 1 is on 0603; release the 1:30 hold as the rabbi leaves at 1:00). 0561 urn burial Thu 11/19 at 10:00 (release Wed 2:00). 0610 DEP vis Thu 4-7 pm, service Fri 11:00-11:45, depart 12:00, arrive 12:25, ends 12:45, hearse and limousine 11:00-1:45.
   - The work **agrees**
8. Five families need a call about a changed time: 0605, 0606, 0607, 0608, 0614. Van 1: 0608 into PRE by 2:30 pm Tue, then the GRB pickup of 0610 from 3:30 pm Tue, 0608 back to the Care Center Tue evening; 0606 into HOW by 9:30 am Thu; 0610 into DEP before the confirmed 3-4 pm Thu transfer of 0598; 0605 into PRE by 3:30 pm Fri and not before 0614 clears at 2:45. 0614's private goodbye is Mon 3:00 pm.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
