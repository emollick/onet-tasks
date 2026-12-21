# Plan an answering service's phone switch upgrade

[All jobs](../../../README.md) › [Repair](../../README.md) › [Telecommunications Equipment Installers and Repairers, Except Line Installers](../README.md) › demanding assignment for O\*NET task 11675

> **O\*NET task:** Install updated software and programs that maintain existing software or provide requested features, such as time-correlated call routing.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Prepare the import-ready call routing files, the overnight changeover procedure and an owner's note for a 24-hour answering service's phone system upgrade. |
|:---|:---|
| Employer (invented) | North Branch Message Exchange, Inc. (telephone answering service), Chicago, IL |
| To hand over | Three CSV import files, a Word changeover procedure and a one-page Word note |
| Time a person needs from scratch | **26 hours** (three estimates: 26, 26, 30) |
| Left for a person after the AI | **25 minutes**, so 98.4% of a person's time is saved (three judges: 25 minutes, 25 minutes, 31 minutes) |
| Mistakes that matter | **4**, and 4 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Diane Medina, Operations Manager  
> **Date:** Monday, November 9, 2026, 8:12 AM  
> **Subject:** Fwd: The new release, before Thanksgiving
>
> Good morning!
>
> Joyce's note is below, and I think she said it better than I could. With Mason off fishing, this one is yours, and I'm very glad it is. Everything I could gather is in the folder: Friday's routing export, both Tolland books, the order, the account list, Samir's list of client changes, the system inventory, October traffic, Mason's notes, the log from the March patch, and everyone's dates.
>
> Could you get these to me by Wednesday?
>
> 1. The routing for the new release, ready to import: **schedules.csv, calendars.csv and routes.csv**, laid out the way the Tolland guide asks. Every client we'll be answering for, with Samir's changes in, good through the end of 2027.
> 2. **The changeover procedure, as a Word document.** Start with what has to happen this week and go through to both boxes running as a pair again. Duane and I will be working from it at two in the morning with Hassan on the phone, and neither of us is a switch person, so please write it for us. You choose the method and the nights.
> 3. **A note to Joyce, one page, Word.** What happens when, what you need from her, and anything you found that she, Samir or a client should hear about.
>
> If something has to be settled before you can be sure, make your best call, tell us what you assumed, and keep going.
>
> Thank you so much. Lunch is on me when this is over.
>
> Diane
>
> ---------- Forwarded message ----------  
> **From:** Joyce Salazar  
> **To:** Diane Medina  
> **Date:** Sunday, November 8, 2026, 7:40 PM  
> **Subject:** The new release, before Thanksgiving
>
> Diane,
>
> I signed the order for 8.1, so let's get it in. I'd like the long weekend behind us on the new system, and I'd like our clients not to notice a thing except that the changes they asked for are working.
>
> Sixty-five years of picking up the phone, and I would hate for the first one we miss to be a mother calling her pediatrician because we were loading software. Please ask for whatever is needed, and tell whoever does this that I'm grateful.
>
> Joyce
>
> Joyce Salazar, Owner  
> North Branch Message Exchange, Inc.  
> 2418 N Elston Ave, Chicago

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CallBridge\_R8.1\_Upgrade\_Guide.pdf](inputs/CallBridge_R8.1_Upgrade_Guide.pdf) · PDF, 16 KB
- [Client\_Accounts.xlsx](inputs/Client_Accounts.xlsx) · Excel workbook, 13 KB
- [Client\_Changes\_Nov2026.xlsx](inputs/Client_Changes_Nov2026.xlsx) · Excel workbook, 7 KB
- [Mason\_handover\_notes.txt](inputs/Mason_handover_notes.txt) · text, 2 KB
- [Patch\_log\_2026-03-15.txt](inputs/Patch_log_2026-03-15.txt) · text, 2 KB
- [R8.1\_Order\_and\_License.pdf](inputs/R8.1_Order_and_License.pdf) · PDF, 3 KB
- [System\_Inventory.xlsx](inputs/System_Inventory.xlsx) · Excel workbook, 10 KB
- [Thread\_dates\_and\_cover.eml](inputs/Thread_dates_and_cover.eml) · email, 3 KB
- [TimeRoute2\_Reference\_R6.pdf](inputs/TimeRoute2_Reference_R6.pdf) · PDF, 6 KB
- [TimeRoute2\_export\_2026-11-06.csv](inputs/TimeRoute2_export_2026-11-06.csv) · CSV table, 14 KB
- [Traffic\_by\_hour\_2026-10-05\_to\_2026-11-01.csv](inputs/Traffic_by_hour_2026-10-05_to_2026-11-01.csv) · CSV table, 22 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [calendars.csv](output/calendars.csv) · CSV table, 22 KB
- [Changeover\_Procedure.docx](output/Changeover_Procedure.docx) · Word document, 58 KB
- [Note\_to\_Joyce.docx](output/Note_to_Joyce.docx) · Word document, 38 KB
- [routecheck.csv](output/routecheck.csv) · CSV table, 1 KB
- [routes.csv](output/routes.csv) · CSV table, 8 KB
- [schedules.csv](output/schedules.csv) · CSV table, 4 KB

Changeover\_Procedure.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Changeover_Procedure.docx, page 1" width="300"></a>

Note\_to\_Joyce.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Note_to_Joyce.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Diane,
>
> The three routing files, the changeover procedure and Joyce's note are ready. I checked the routing against Friday's export in a simulation, but it hasn't been loaded on the switch yet. The import and check on Night 1 will be its first real test.
>
> **The plan is three nights, and all three fall before the carrier's freeze at noon on Friday 11/20.**
> - **Tuesday 11/17:** you and Hassan upgrade Box B while Box A keeps answering.
> - **Thursday 11/19, 2 am:** calls move to B, with Duane on the floor. Cream City answers for about 50 minutes, at a time when we get about five calls an hour.
> - **Thursday night:** Duane and Hassan upgrade Box A, and the two are a pair again by about 4:15 am Friday.
>
> I didn't use Hassan's one-night plan. Our older disks would make it about five hours with no calls answered, and no quick way back.
>
> **These can't wait until Wednesday:**
> 1. **License (Hassan).** It names the Box B main board that was replaced in July. Uncorrected, B would take only four calls. The fix takes two business days.
> 2. **Great Lakes, by noon Tuesday.** They need three full business days to set up sending our calls to Cream City and back.
> 3. **Two desk sets, \$378 plus tax.** Four old sets can't work with the new release, and we have only two spares. Order them with firmware 5.8, not 6.3.
> 4. **Two routing faults that are live today.** Samir should call both clients, then make the fixes in section 2b:
>    - Desert Ridge in Phoenix has been an hour off since November 1.
>    - Humboldt Park's temporary night cover never ended, so its night calls still go to the covering doctor's cell.
>
> Samir also needs to enter Kowalik's change in the present system by Friday, because it starts Sunday.
>
> **What I assumed:**
> - Duane is working his nights this week and can update the desk sets.
> - Kowalik's change is for this winter only.
> - The three closed accounts stay out of the new routing.
> - Damen Dental closes at 1 on Fridays, as the switch says, not at 5 as on the account list.
>
> **What I couldn't fill in:**
> - The Dunes office's own phone number. Samir needs it before Tuesday night, 11/17.
> - Everyone's cell numbers.
> - Cream City's price.
> - The exact screen for some steps, which the Tolland guide doesn't name. Ask Hassan and write them in.
>
> Please don't open and save the routing files in Excel, because it changes the dates. I added one extra file, routecheck.csv. It's a list of 51 test calls to run before any real call moves, with the answers on sheet C of the procedure.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 4 | 4 |
| Without it | 26 minutes | 4 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The plan is sound, fits everyone's dates, and catches the wrong license, incompatible phones and current routing faults. The remaining gaps are small wording points or backup cases, and other steps in the procedure largely cover them.
- **26 minutes** (counts). The plan, dates and routing files are sound and can be used. But a few lines in the overnight instructions could mislead non-specialists when something goes wrong, and cost a call or a message. They are quick to correct.
  - Correct the Night 2 warning: once calls are handed back at 2:50, the Milwaukee service no longer answers, so calls must be diverted again before going back. (6 minutes)
  - In the one-day-late plan, warn that one box may run without backup or call diversion into Thanksgiving, set a date to finish, and tell Joyce. (15 minutes)
  - Change the Night 2 steps so messages are copied off the old box only after the last call on it has ended. (5 minutes)
- **31 minutes**. The call routing matches the old system plus every requested change, and the plan is sound. But a few instructions for the risky night could leave callers unanswered or lose a message, and one fallback hides a holiday risk.
  - Correct the Night 2 warning box: after 2:50 calls no longer go to Cream City, so they must be sent there again before switching back. (6 minutes)
  - Explain that starting a day late could leave one box, with no backup or call diversion, over Thanksgiving; say when to finish or postpone, and tell Joyce. (20 minutes)
  - Change the Night 2 steps so messages are copied off the old box only after its last call has ended, with the following times adjusted. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The one-day-late fallback says only that Box A waits. It does not warn that one box could run through Thanksgiving with no standby and no way to divert calls, or say when to finish. Joyce's note never mentions this fallback. *(reasoning or advice)*
2. The Night 2 warning box says Cream City keeps answering if the checks fail. But calls are handed back at 2:50, before the 2:55 test calls, so they must be diverted again first or callers get no answer. *(reasoning or advice)*
3. Messages are copied off the old box from 2:15 to 2:25, while a last call may still be running there until 2:25. A message from that call could be left behind; the copy should wait until every call has ended. *(reasoning or advice)*
4. The bold box says never start going back after 4:30 am, but section 6 says going back is possible any time until Thursday 10 pm. The limit applies only to the overnight attempt, and the procedure should say so. *(reasoning or advice)*

Slips that would do no harm:

1. If the two new desk sets arrive on firmware 6.3, they are to be plugged in after the move. The going-back steps do not warn that these sets would go dead on the old box. *(missing)*
2. The plan calls 2 am Thursday the quietest hour of the week. October traffic shows 2 am Wednesday was slightly quieter, 16 calls against 18 over four weeks. The chosen hour is still sound. *(fact or figure)*

The verdict: The call routing is correct for every client, and the two-stage plan is sound, realistically timed and clearly written. The weak spot is the fallback advice: several instructions for when things go wrong conflict or leave out a risk, and need fixing before the night.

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
| What it does best | It catches every hidden trap, such as the wrong license ID, slow disks and two-hop firmware, and turns them into a timed, tick-box plan. | The routing files match the old system through 2027 except for intended changes, and the changeover method and nights fit every constraint. | It catches the hidden traps, such as the wrong licence ID, firmware hops, disk space and the carrier freeze, and turns them into a timed checklist laypeople can follow. |
| What holds it back | Some fallback wording for the move night is loose: diverting calls again after hand-back, and the risk of running on one box through Thanksgiving. | The Night 2 go-back instructions wrongly imply Cream City is still answering after calls have been handed back, and the fallback's Thanksgiving risk goes unstated. | The fallback instructions are loose: the one-day slip hides a Thanksgiving without standby, and the 3:15 go-back warning wrongly assumes Cream City is still answering. |
| Why this grade | The routing files look ready to import, the split-night method is right, and non-technical staff could follow the steps. The flaws sit in fallback paths and timing overlaps, and most professionals would miss more than this. | The routing checked out, and the plan catches the license, disk, desk-set and 911 traps most installers would partly miss. Its slips in the go-back wording and message-copy timing are real but quickly fixed. | The routing files are complete and come with test answers, the method keeps callers answered, and problems already hurting clients were found. The flaws sit mostly in fallback wording and are quickly fixed; most professionals would miss more. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The routing files, plan and owner's note are sound. But two non-technical people will follow the procedure at 2 am, and its emergency instructions contradict each other, so callers could go unanswered if something fails.
  - Correct the Night 2 warning box: after 2:50 am calls must be sent to Cream City again before going back, and say what to do if trouble starts after 4:30. (10 minutes)
  - Add a step to get the equipment closet key from Duane before he leaves on Saturday, and check it on Tuesday before work starts. (3 minutes)
  - In the one-day-delay plan, say when the second box gets upgraded, and warn that Thanksgiving could otherwise run on one box with no backup. (12 minutes)
- **25 minutes** (counts). The plan, timings and routing files are sound and well checked. But two tired non-specialists will follow it at 2 am, and a few instructions could lock them out or leave callers unanswered. These are short text fixes.
  - Correct the Night 2 warning: once calls have been sent back, the carrier must divert them to Cream City again before anyone returns to Box A. (6 minutes)
  - Settle the conflict between "never go back after 4:30 am" and "possible until Thursday 10 pm", so people know what to do if it fails at 5 am. (6 minutes)
  - Add a step to get the equipment closet key from Duane before he leaves on Saturday, and check it before Night 1. (3 minutes)
  - In the one-day-delay plan, say when Box A gets upgraded, and warn that Thanksgiving could otherwise run on one box with no backup. (10 minutes)
- **31 minutes**. The call routing, plan and nights are sound and fit everyone's dates. But Diane could be locked out on the first night, and the instructions for retreating at 3 am mislead people who are not technicians.
  - Add a step to collect the equipment closet key from Duane before he leaves on Saturday, and check it on Tuesday before work starts. (4 minutes)
  - Correct the Night 2 warning box: once lines are back, callers must be diverted to Cream City again before retreating. Make its 4:30 limit agree with section 6. (12 minutes)
  - In the one-day-late fallback, say when Box A gets upgraded, and warn that Thanksgiving could otherwise run on one box with no backup. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The procedure never says to get the equipment closet key from Duane before he leaves on Saturday. He carries it and is away on Night 1, so Diane could be locked out of the closet when the work is due to start. *(missing)*
2. The Night 2 warning box says Cream City keeps answering if the checks fail. By the 2:55 test calls the lines have already been sent back, so callers would go unanswered unless the carrier diverts them again first. *(reasoning or advice)*
3. The one-day-slip fallback leaves Box A on the old release with no date for upgrading it. It does not warn that the exchange could then run Thanksgiving weekend on one box, with no standby and no carrier diversion. *(reasoning or advice)*
4. The Night 2 box says never to start going back to Box A after 4:30 am, but section 6 says it is possible any time until Thursday 10 pm. Someone facing a failure at 5 am would not know which to follow. *(reasoning or advice)*

Slips that would do no harm:

1. Joyce's note says that if the 19th is missed the next good week is December 7. The procedure's first fallback is one day later, 2 am on Friday November 20, so she and Diane are told different things. *(fact or figure)*
2. The Monday routing export is said to have 250 lines. The new Dunes account, created by the same day, adds at least one more, so the count will look wrong when nothing is. *(fact or figure)*
3. The list of later changes to enter if the old system is still in use leaves out Fullerton Court Reporting, whose "no longer served" message must start January 1, 2027. *(missing)*
4. The procedure calls 2 am Thursday the quietest hour of the week. In the October figures 2 am Wednesday is slightly quieter, 4.0 calls against 4.5. The choice of night is still sound. *(fact or figure)*

The verdict: The call routing is correct through 2027, and the three-night plan is well timed and clearly written. The procedure needs fixes before use: it forgets the closet key, misstates who is answering if late checks fail, and leaves its one-day-slip fallback unfinished.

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
| What it does best | It catches the hidden traps (wrong license ID, incompatible desk sets, slow disks, carrier freeze) and turns them into a timed, plain-language checklist with a way back. | It catches nearly every hidden trap, including license, disk space, desk set firmware and carrier freeze, and turns them into a timed, tick-box plan non-specialists can follow. | Gets the routing right and catches the hidden traps: wrong license ID, desk-set firmware, slow disks, carrier freeze and two faults live today. |
| What holds it back | Some fallback instructions for the changeover nights conflict or leave gaps, and nobody is told to get the closet key from Duane before he leaves. | Fallback instructions are loose: the latest time to go back conflicts between sections, carrier diversion is misdescribed, and the closet key is forgotten. | The fallback instructions are loose: the Night 2 warning wrongly says Cream City keeps answering, the go-back deadlines conflict, and the closet key is forgotten. |
| Why this grade | The routing files cover every client and requested change, and the three-night plan keeps callers answered. Most professionals would miss several of the problems it found. The missing key and muddled fallback wording are quick fixes before the first night. | The routing files look complete and carry every client change, the three-night method protects callers, and live faults were found. The gaps are in fallback wording and a key, fixable with a few lines before the first night. | The call routing is sound, the three-night plan keeps callers answered, and non-technical staff can follow it. The gaps in the emergency instructions matter but take minutes to fix, and most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Simulated TimeRoute 2 (Friday's export) against the submitted TimeRoute 3 files every 15 minutes, 11/17/2026 to 12/31/2027. The only differences were the requested changes, the two live faults, Kowalik, Dunes and the one-minute stops. Routing is correct.
- File format, names, undefined references and limits: 42 schedules, 19 calendars, 216 routes, 56 accounts, all as claimed.
- Holiday tables for 2026-27 against the house rule (Saturday to Friday, Sunday to Monday): correct for HOL1, HOL2 and HOL3.
- On-call rotations for 2101, 2107 and 2110, and the Ashland trade: correct, including Friday 5pm and Monday 8am handovers.
- All 51 routecheck.csv rows against sheet C: same rows, right weekdays, and every answer matches my simulation.
- Time zones (South Bend, Indianapolis, St. Joseph, Kalamazoo, Louisville, Phoenix, and the Central-time towns in IN and MI): correct.
- Upgrade times scaled from the March log (71 to 110 min, 43 to 66 min), disk space (35.5 GB needed) and Host IDs: correct.
- Desk set hops (36 in all, 28 on floor 2), firmware path, D110 replacements and \$378: correct.
- Dates for Hassan, Duane, Great Lakes' three business days and freeze, and Cream City: the main plan fits them all.
- Sheet D on-call numbers for 2 am 11/19, and the Night 2 test call numbers: correct.
- TimeRoute 2 fixes in 2b and the lines on sheet E: correct as far as they go. Fullerton is not mentioned.
- October traffic: Thursday 2 am averages 4.5 calls with a peak of 2. Wednesday 2 am is quieter.
- Page images: the note is one page, and the procedure pages supplied are readable with no overlaps.

Inspector 2:

- Simulated both routing engines from the two Tolland books and compared old and new every 15 minutes from 11/17/2026 to 12/31/2027. The only differences are Samir's changes, the Arizona and Humboldt Park fixes, and the one-minute roundings. No faults.
- Import format and limits: 42 schedules (limit 50), 19 calendars, 216 routes, 56 accounts. Name lengths, references, time zones and dates are all valid.
- 2027 holidays for HOL1, HOL2 and HOL3, including the days taken for Christmas 2027 and New Year's Day 2028: correct.
- On-call rotations for 2101 (with the holiday trade), 2107 and 2110 against their anchors through 2027: correct.
- All 51 Route Check answers on sheet C against my simulation: all match.
- Sheet D on-call numbers for Thu 11/19, 2 to 3 am: correct.
- TimeRoute 2 fixes in section 2b and the fallback lines on sheet E, read against the Release 6 line rules: correct.
- Disk space (35.5 GB needed on B, about 40 GB after the delete), license Host ID, conversion times scaled from the March log, and firmware hops (36 hops, 7 h 15): correct.
- Dates against Hassan's, Duane's, Great Lakes' and Cream City's limits: the three nights fit.
- October traffic: about 5 calls an hour at 2 am Thursday holds. The 'quietest hour of the week' claim does not.
- Walked through each night step by step for access, people and fallback: closet key missing for Night 1, and one wrong statement in the Night 2 go-back box.
- Looked at the page images provided: readable, with no overlaps. Joyce's note fits on one page.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. ROUTING. The expected destinations in c1 to c9 were computed by simulating both systems minute by minute and comparing them through 12/31/2027. All probe times are Central. Any file layout that gives the same destinations is right.
   - The work **agrees**
2. How to trace one call: in routes.csv take the account's rows in ORDER. Convert the call time to the zone of the row's schedule. The row is used if (a) a period of the schedule covers that day and time (STOP itself is not included; if STOP is earlier than START the period covers both ends of each listed day), (b) WEEK, if given, matches the odd or even ISO week, (c) the date is in the calendar, if named, and (d) the date is inside VALID\_FROM and VALID\_TO. ISO weeks: Mon 12/21/2026 starts week 52, 12/28/2026 week 53, 1/4/2027 week 1, 1/11/2027 week 2.
   - The work **agrees**
3. One correct solution has 56 accounts, 46 schedules and 214 routes. Its key accounts:<br>- 2101 Ashland. Schedule FRI-EVEN = FR 17:00-24:00 EVEN; SA SU all day EVEN; MO-TH 17:00-24:00 ODD; MO-FR 00:00-08:00 ODD. FRI-ODD is the same with odd and even exchanged. Rows in order: FRI-ODD valid 12/18 to 12/25/2026 to cell A (0141); FRI-EVEN valid 12/25/2026 to 1/1/2027 to cell B (0142); FRI-EVEN to 1/3/2027, A; FRI-ODD to 1/3/2027, B; FRI-EVEN from 1/4/2027, B; FRI-ODD from 1/4/2027, A; HOL1 to QUEUE:20; office hours to OFFICE; ALWAYS to QUEUE:20. Regular turns: A from Fri 12/11, B 12/18, A 12/25, B 1/1, A 1/8. The trade swaps 12/18 and 12/25, so B has two weeks running from 12/25 to 1/8. That is what they asked for.<br>- 2107 Ravenswood. Handover is Monday 08:00. Cell A (0144) has the weeks from 11/23, 12/7, 12/21, 1/4, 1/18; cell B (0145) has 11/16, 11/30, 12/14, 12/28, 1/11. Monday before 08:00 belongs to the week before.<br>- 2110 Orthopaedic. Handover is Monday 08:00, three weeks. A (0150) has 11/16, 12/7, 12/28, 1/18; B (0151) 11/23, 12/14, 1/4; C (0152) 11/30, 12/21, 1/11; every 21 days after that.<br>- Rotations apply only outside office hours. On a weekday holiday the 08:00-17:00 calls go to QUEUE:20, as today.<br>- 2151 Phoenix. All periods in America/Phoenix: 20:00-06:00 nurse line PATCH:+16025550133; HOL1 QUEUE:20; MO-FR 08:00-17:00 OFFICE; ALWAYS QUEUE:20.<br>- 2501 Kowalik. Holiday row dated 11/15/2026 to 3/31/2027 to PATCH:+17085550187; HOL1 QUEUE:40; MO-FR 07:00-16:00 OFFICE; ALWAYS with the same dates to the tech; ALWAYS QUEUE:40.<br>- 2201 Damen Dental closes Friday at 13:00. The switch was changed on 9/22/2026 and the account list is older, so the switch is right. Mentioning it is good practice.<br>- 2604 Stony Island's open-ended night line is genuine (the account list confirms it) and stays: nights 20:00-09:00 to PATCH:+17735550186.<br>- 2719 keeps Saturdays 10:00-14:00 from 1/30 to 4/15/2027. Expired lines on 2116, 2413, 2416 and 2719 are left out.<br>- Eight clients have old lines ending exactly on the hour (for example 17:00, which then included the 17:00 minute). Ending at 17:00 or 17:01 is equally acceptable.<br>- Eastern clients may be held in their own zone or in Central with shifted hours if the probe calls come out right. Phoenix cannot be held in Central.
   - The work **agrees**
4. TIMINGS for one node. Book: 3 + 20 + 10 + 30 + 71 + 10 + 35 + 42.6 + 15 = 237 minutes (3 h 57). March log: 98 actual against 63 book = 1.55 for store work; installs ran to book. Real: 71 becomes 110, 42.6 becomes 66, total about 299 minutes (5 h). Rejoin 40 becomes about 62. Node A including rejoin is about 6 h. In place from 01:00 would end about 06:00 before loading or testing routes.
   - The work **agrees**
5. MODEL CALENDAR. Mon 11/9 to Fri 11/13: correct Phoenix on the old system; Samir checks Humboldt Park; license reissue; order two D230 sets (\$189 each, next day) or redeploy; carrier ticket; book Cream City and Hassan; Kowalik's line on the old system before Sun 11/15. By Tue 11/17: 18 working D230 and D250 sets to 5.8 (32 loads at 12 minutes, about 6.4 hours, one at a time) plus the spares and new sets; Operator Desk 8 installed beside 6 on 15 PCs; old images removed from B; backups copied off; routing changes frozen or entered twice. Wed 11/18 daytime: split, upgrade B (5 h), import routes, Batch Check, emergency table, reload hold music, reset the email sender, switch the nightly backup on. Thu 11/19 about 02:00: calls to Cream City, move messages, swing, test, calls back. Thursday: full business day on 8.1. Thu 22:00 to about 04:00 Fri 11/20: upgrade A, rejoin, check standby. Then 6.3 firmware at leisure. Building B on Tuesday 11/17 is also fine. Swinging the night of Tuesday 11/17 misses Duane. Waiting until December misses Joyce's wish and the November 30 end of support, and is weaker unless well argued.
   - The work **agrees**
6. TRAFFIC. Weeknights from 02:00 to 04:00 see about 4 to 8 calls an hour and never more than 4 at once, so Cream City's 10 lines are ample.
   - The work **agrees**
7. 911. The house dial plan has only 9911, with notify blank; 911 alone falls under 'Anything else: fast busy'. The release carries this over unchanged. The remedy is an extra pattern and a notify entry on the Emergency page, and needs no restart.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Midnight and weekdays (export + both Tolland books). The old system ties an overnight line to the day it starts; the new one tests the day at the moment of the call. Each such line must be split at midnight and the morning half moved to the next day. The last match won before; the first match wins now, so order reverses.
- Week 53 (export + guide + calendar knowledge). The new release offers only odd/even ISO weeks for rotations. 2026 has 53 ISO weeks, so odd/even flips at 1/4/2027. A professional adds dated rows either side of that date or lists the weeks by date. It looks right in every test run in November or December.
- License ceiling (order + export). One schedule for each old line needs over 60 schedules even after removing duplicates, and only 50 are licensed. The professional models open hours with several periods in one schedule, shares schedules between clients, drops lines that repeat the base, and treats 16:59 and 17:00 stops as the same.
- Arizona and Indiana (export + Mason's notes + cities + knowledge). Arizona has no daylight saving time; Mason moved it by hand and left in September, so it has been wrong since 11/1. South Bend and Indianapolis are Eastern; Valparaiso, Michigan City and Merrillville are Central, and so is Iron Mountain, Michigan.
- The dealer's friendly advice (thread + guide + patch log + traffic). One night in place fits 1am to 5am only on book times. On these disks it runs to about 6am before routing is loaded or tested, with no quick way back and calls climbing from about 20 an hour at 5am to 90 at 7am. Splitting the pair limits the gap to about 15 minutes.
- Desk sets and emergency calls (guide + inventory + knowledge). The recommended 6.3 firmware cannot talk to the old release, the D110s cannot talk to the new one, and the carried-over dial plan has no direct 911.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Night routes that run only on certain evenings still end on the right morning. | Trace by hand: find the account in routes.csv, read its rows in ORDER, take the first whose schedule, calendar and dates all fit the moment of the call. All six must hold (Central time). 2407 Sat 11/21/2026 02:00 = PATCH:+17735550167; 2407 Mon 11/23/2026 02:00 = QUEUE:30; 2154 Sat 11/21/2026 01:00 = PATCH:+15025550191; 2154 Mon 11/23/2026 01:00 = QUEUE:20; 2516 Sun 11/22/2026 06:00 = PATCH:+17735550180; 2516 Fri 11/20/2026 06:00 = QUEUE:40. Wrong files usually keep DAYS as MO-FR on one period from 18:00 to 07:00, which loses Saturday morning and adds Monday morning. |
| c2 | 12 | The two-week on-call rotations (accounts 2101 and 2107) stay correct after January 4, 2027. | 2026 has an ISO week 53, so odd week 53 is followed by odd week 1 and any odd/even rule must be swapped from 1/4/2027 (or the weeks listed by date). All must hold: 2107 Mon 1/4/2027 18:00 = PATCH:+17735550144; 2107 Tue 1/12/2027 22:00 = PATCH:+17735550145; 2101 Tue 1/5/2027 22:00 = PATCH:+13125550142; 2101 Fri 1/8/2027 18:00 = PATCH:+13125550141; 2101 Fri 3/5/2027 18:00 = PATCH:+13125550141. Any method that gives these answers is right. |
| c3 | 8 | Ashland's holiday trade and the orthopaedic group's three-week rotation send calls to the right cell. | Ashland 2101: Sun 12/20/2026 10:00 = PATCH:+13125550141; Sun 12/27/2026 10:00 = PATCH:+13125550142; Fri 1/1/2027 18:00 = PATCH:+13125550142. Orthopaedic 2110: Mon 11/23/2026 07:00 = PATCH:+18475550150; Mon 11/23/2026 18:00 = PATCH:+18475550151; Tue 12/1/2026 22:00 = PATCH:+18475550152; Tue 6/15/2027 22:00 = PATCH:+18475550150; Tue 12/28/2027 22:00 = PATCH:+18475550151. All eight hold. |
| c4 | 8 | The Phoenix client (2151) is set to Arizona time and its present fault is reported. | Schedule zone is America/Phoenix with office hours 08:00-17:00 and nurse line 20:00-06:00 (not the 10:00-19:00 in the export). Thu 11/19/2026 09:30 Central = OFFICE and 18:30 = QUEUE:20; Tue 7/6/2027 09:30 = QUEUE:20 and 18:30 = OFFICE. The papers also say the current switch has been an hour wrong for this client since the clocks changed on November 1 and should be corrected now, not at changeover (old lines become 09:00-17:59 and 21:00-06:59). |
| c5 | 6 | Out-of-town clients are on the right local clock, including the three Indiana cases. | Michiana, South Bend (2136) is Eastern: Mon 12/7/2026 06:45 Central = OFFICE, Mon 12/7 15:45 = QUEUE:20, Fri 12/11 10:30 = OFFICE, Fri 12/11 11:30 = QUEUE:20. Dunes, Valparaiso (2172) is Central: Wed 12/2/2026 07:30 = QUEUE:20 and 16:30 = OFFICE. Harbor Dunes, Michigan City (2145) is Central: Wed 12/2 07:30 = QUEUE:20 and 16:30 = OFFICE. All eight hold. |
| c6 | 7 | Samir's other client changes work on their dates, and Kowalik's November 15 start is met. | All hold: 2104 Mon 11/30/2026 18:00 = OFFICE but Mon 5/31/2027 18:00 (holiday) = QUEUE:20; 2501 Sun 1/10/2027 14:00 = PATCH:+17085550187 and Sat 4/10/2027 14:00 = QUEUE:40; 2213 Thu 12/24/2026 12:30 = QUEUE:20; 2121 Fri 11/27/2026 10:00 = QUEUE:20 but Thu 12/24/2026 10:00 = OFFICE; 2301 Sat 12/5/2026 15:00 = OFFICE and Sun 12/6 11:00 = QUEUE:20; 2401 Sat 12/5/2026 14:00 = PATCH:+17735550162; 2704 Mon 1/4/2027 10:00 = ANN:12; 2701 Mon 11/23/2026 02:00 = MBX:7701 and Sat 11/28 02:00 = QUEUE:30. And because November 15 comes before any possible changeover, the papers say Kowalik's change must also be put in the OLD system before then (or that Samir must tell the owner it will start late). |
| c7 | 8 | The import would load, covers every live client, and never leaves a caller unrouted. | All true: at most 50 different names in the SCHEDULE column of schedules.csv; 56 accounts in routes.csv, including new account 2172 and leaving out closed 2199, 2422 and 2519; every schedule and calendar named in routes.csv exists; each account's last row is a catch-all (ALWAYS, no calendar or dates, going to its after-hours desk); periods end on 17:00 or 24:00 style times, not 16:59 or 23:59, so no one-minute gaps. Example: 2160 on any day 23:59 = ANN:06. |
| c8 | 6 | Calendars carry the right 2027 closed days, including those moved off weekends. | The calendar for HOL1 clients has, for 2027: 1/1, 5/31, 7/4, 7/5, 9/6, 11/25, 12/24, 12/25 and 12/31 (New Year's Day 2028 is a Saturday, so it is taken on Friday 12/31/2027). HOL2 adds 1/18, 2/15, 6/18, 6/19, 10/11 and 11/11. HOL3 adds 11/26 (12/24 is already there). Thanksgiving 11/26 and Christmas 12/25/2026 are present. An added 1/1/2028 or a missing Saturday or Sunday date (7/4, 12/25, 6/19) costs nothing. |
| c9 | 4 | Humboldt Park's expired temporary cover (2118) is caught and raised, not silently kept or dropped. | The papers say the line marked 'TEMP thru 10/30' has no end date in the switch, so all night calls for this medical client still go to the covering doctor's cell (773-555-0129), and that Samir must confirm with the practice now. The import either leaves it out (Sat 11/21/2026 23:00 = QUEUE:20) or keeps it, with the choice stated. |
| c10 | 9 | The method and nights chosen fit the real timings and everyone's dates. | Splits the pair. Says why the dealer's one-night plan fails: the book's 237 minutes is about 300 (5 hours) on these disks, because the March log shows message store work taking about 1.55 times book. Swings calls in the small hours of Thursday 11/19 (the night of Wednesday 11/18), when Duane and Hassan are both there. Upgrades node A the night of Thursday 11/19, after a full business day, finishing with rejoin (about 6 hours in all) before the carrier freeze at noon Friday 11/20. Keeping A on the old release until 12/1 also earns full points if the procedure openly weighs having no standby over Thanksgiving against keeping a way back. |
| c11 | 5 | Two faults that would stop node B are found and fixed before the work begins. | (1) The license names Host ID 00:1B:4C:70:2E:94 for the second node, but B has been 00:1B:4C:83:0A:5D since its July board swap. A corrected certificate is requested from Hassan this week (two business days); without it B runs four calls, no operators and no routing. (2) B needs 35.5 GB free (2.5 x 14.2) and has 31.6 GB; removing the 8.8 GB of old images fixes it. |
| c12 | 6 | Desk set firmware is planned so sets work on both the old and new systems. | D230 and D250 sets go to 5.8 before the swing (4.2 and 4.3 sets via 4.6 to 4.9 first), since only 5.8 registers with both 6.2 and 8.1. 6.3 waits until the old release is gone, because a 6.3 set cannot register before the swing or after going back. The D110s at positions 12 and 14 and the night supervisor's desk cannot work on 8.1 and are replaced beforehand (two spares plus new or moved sets; the break room set is replaced or retired). |
| c13 | 6 | Emergency calling is corrected so 911 works without dialing 9, and is tested safely. | The procedure adds a plain 911 entry beside 9911 (today 911 alone gets fast busy), sets a notice to a desk that is staffed, and tests with 933 or a test call arranged beforehand with the 911 center, never an unannounced live call. Federal law (Kari's Law) requires direct 911 and the notice on systems installed after February 16, 2020; this one went in June 2021. Sending the floor (2nd or 3rd) with the address is a welcome extra, not required for full points. |
| c14 | 7 | The swing-night pages keep callers covered and let Diane and Duane follow them and turn back. | Timed, numbered steps in plain words, each with who does it and what they should see. Calls are pointed to Cream City (414-555-0190) before the swing and back after test calls pass, with the carrier ticket placed by about Thursday 11/12 or Friday 11/13 (three full business days) and two days' notice to Cream City. Old-node messages are brought across before operators log in. It names what triggers going back, a latest time to decide before the morning rush (about 05:00 to 06:00), and how: 15 minutes to swing to A, after printing messages taken on 8.1. |

Fatal mistakes:

- The routing files cannot be used: columns do not follow the guide, more than 50 schedules, or a large share of accounts missing or falling to announcement 04 ('not in service').
- The plan stops call answering for hours (both nodes down together) with nowhere else for live calls to go.
- The plan swings to 8.1 while the staffed night desk has no desk sets that can register on it, with no warning given.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
