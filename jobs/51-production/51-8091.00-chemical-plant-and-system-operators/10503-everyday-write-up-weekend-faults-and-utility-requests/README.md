# Write up weekend faults and utility requests

[All jobs](../../../README.md) › [Production](../../README.md) › [Chemical Plant and System Operators](../README.md) › everyday assignment for O\*NET task 10503

> **O\*NET task:** Notify maintenance, stationary engineering, or other auxiliary personnel to correct equipment malfunctions or to adjust power, steam, water, or air supplies.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a resin unit's weekend logs, rounds and alarms into maintenance notifications for the crafts and a weekly utility request to the powerhouse. |
|:---|:---|
| Employer (invented) | Harbeson Rolfe Inks & Resins, Spring Grove Works, Cincinnati, OH |
| To hand over | Completed notification workbook (.xlsx) and completed powerhouse utility request form (.docx) |
| Time a person needs from scratch | **6 hours** (three estimates: 5.5, 6, 6) |
| Left for a person after the AI | **9 minutes**, so 97.5% of a person's time is saved (three judges: 9 minutes, 9 minutes, 10 minutes) |
| Judges from other companies say | DeepSeek V4.1 Flash: 3 minutes; Muse Ember: 5 minutes |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Beatriz Contreras <beatriz.contreras@harbesonrolfe.com>  
> **To:** Jesse Richards <jesse.richards@harbesonrolfe.com>  
> **Cc:** Jin Lee <jin.lee@harbesonrolfe.com>  
> **Date:** Monday, April 20, 2026, 6:55 AM  
> **Subject:** B14 weekend write-ups, due 12:30 today
>
> Jesse,
>
> Jin has the board this morning. I need you to write up the weekend for maintenance and for the powerhouse.
>
> Go through the shift log, the rounds and the alarm journal from Friday 18:00 to this morning 06:00, and send me two files:
>
> 1. The notification sheet (MNT-004-F2, .xlsx), filled in with everything that needs a craft. Sophia Sanders loads it as it stands at the 13:00 planning meeting, and the crafts work from it. Miguel Willis takes the E&I rows straight from it.
> 2. The PH-7 (.docx) to Daniel Daniels at the powerhouse. It covers the supplies that were out of range over the weekend and what B14 needs from now through Sunday night, April 26.
>
> Follow WI-MNT-004 to the letter. Last week Sophia sent four of ours back: two were already on the open list, one had a priority nobody could justify, and one said "valve acting up." I don't want any back this week.
>
> Every fault gets its readings, with times. A fitter who was not here this weekend should be able to read the row and know what to bring, when he can have the equipment and what is hot. The week 17 schedule is firm, so fit the work into it. Don't ask for a kettle we are running.
>
> Use today's date on both. Put your own name as preparer and B14 board, ext. 4140, as the contact. I will read both at 12:30 and send them on myself.
>
> Attached: shift log, rounds, alarm journal, open notifications, week 17 schedule, WI-MNT-004, and the two blank forms.
>
> Beatriz
>
> Beatriz Contreras  
> Production Supervisor, B14 Alkyd Unit  
> Harbeson Rolfe Inks & Resins, Spring Grove Works, Cincinnati

Files that came with it ([all of them as text](inputs-as-text.md)):

- [B14\_Alarm\_Journal\_17-20Apr2026.csv](inputs/B14_Alarm_Journal_17-20Apr2026.csv) · CSV table, 17 KB
- [B14\_Open\_Notifications\_20Apr2026.xlsx](inputs/B14_Open_Notifications_20Apr2026.xlsx) · Excel workbook, 7 KB
- [B14\_Rounds\_17-20Apr2026.xlsx](inputs/B14_Rounds_17-20Apr2026.xlsx) · Excel workbook, 14 KB
- [B14\_Schedule\_Wk17.xlsx](inputs/B14_Schedule_Wk17.xlsx) · Excel workbook, 9 KB
- [B14\_Shift\_Log\_17-20Apr2026.pdf](inputs/B14_Shift_Log_17-20Apr2026.pdf) · PDF, 11 KB
- [MNT-004-F2\_Notification\_Sheet.xlsx](inputs/MNT-004-F2_Notification_Sheet.xlsx) · Excel workbook, 12 KB
- [PH-7\_Utility\_Supply\_Request.docx](inputs/PH-7_Utility_Supply_Request.docx) · Word document, 37 KB
- [WI-MNT-004\_Raising\_Notifications.pdf](inputs/WI-MNT-004_Raising_Notifications.pdf) · PDF, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MNT-004-F2\_B14\_20Apr2026.xlsx](output/MNT-004-F2_B14_20Apr2026.xlsx) · Excel workbook, 18 KB
- [PH-7\_B14\_20Apr2026.docx](output/PH-7_B14_20Apr2026.docx) · Word document, 39 KB

PH-7\_B14\_20Apr2026.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PH-7_B14_20Apr2026.docx, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="PH-7_B14_20Apr2026.docx, page 2" width="420"></a>

Covering note. The graders had it too.

> Beatriz,
>
> Both files are ready: the notification sheet with 10 rows (9 new, 1 change) and the PH-7 for Daniel Daniels.
>
> **Needs you before 13:00**
> - **BL-1452 (fume fan) has to be done tonight.** Both kettles are empty from 16:00 today to 06:00 tomorrow. Drive-end vibration was 0.34 at 04:00. At its present rate it reaches the 0.50 stop limit about noon Tuesday, with A14-0615 in kettle 1. The next opening is only 6 hours, Wednesday 16:00 to 22:00. We don't have the bearing size, so ME-ROT needs to start on that now.
> - **Update the PH-7 before you send it.** My readings stop at 06:00. Tower water was 87.3 degF and air dew point was -12 and rising; both were still out of range.
>
> **Rows on the sheet**
>
> | Priority | Equipment | When the craft can have it |
> |---|---|---|
> | 2 | BL-1452 | Mon 16:00 to Tue 06:00 |
> | 2 | TE-1401B, ST-14-07 | Mon 13:00 to Tue 06:00 |
> | 2 | TV-1402 | Mon 16:00 to Tue 18:00 |
> | 2 | SS-1403, P-1421B | Mon 13:00 to Wed 13:00 |
> | 3 | LT-1412 | Tue 05:00 to Wed 10:00 |
> | 3 | ST-14-03, LF-1427 | Mon 13:00 to 4 May |
> | 4 | PI-1433 | Mon 13:00 to Tue 02:00 |
>
> - **P-1421B** is a change to 10048213, raised from priority 3 to 2. Its planned start of 4 May is too late.
> - **TV-1402** shares its opening with the R-1402 manway gasket job, planned Tuesday 08:00.
>
> **PH-7:** The header fell to 125 psig on Saturday's boil-out, at about 7,500 lb/h by our load table. This week peaks at 9,400 lb/h on Thursday, 08:00 to 12:00, and 8,300 lb/h on Saturday, 08:00 to 10:00. The first big step is Thursday 06:00, so the powerhouse needs this by Wednesday 06:00 for its 24 hours.
>
> **Judgment calls to check**
> - **LF-1427** is priority 3 because the crew is working around it with hand lamps. The stair light already on the list is a 4.
> - **"Now"** is 13:00 today, when Sophia loads the sheet, and the 2, 14 and 60 days run from then.
> - **LT-1412 and PI-1433** are needed by 4 May and 19 June, later than their windows, because we can run without them.
> - **Causes** are marked suspected. The "Bring" lists are my suggestions, and the TE-1401B element length still has to be looked up.
>
> **Left off**
> - AG-1402: E&I already has it on 10048402.
> - P-1470A packing: already on the open list, unchanged and in normal range.
> - Filter bags and the scrubber strainer: the crew did these, and they worked.
> - Condenser high-temperature alarms: these came in with the warm tower water, so they are on the PH-7.
>
> Jesse

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 9 minutes | 1 | 2 |
| Without it | 3 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **3 minutes**. The readings, priorities and powerhouse figures I checked match the records, and crews could work from them. But planning loads the sheet unchanged, and one wrong deadline could leave a tank filling without its level alarm.
  - On the frozen tank level gauge row (LT-1412), change the needed-by date from 4 May to Wednesday 22 April 10:00, when the tank is next used. (3 minutes)
- **3 minutes** (counts). Faults, readings, priorities and powerhouse loads match the records. But planners load the sheet unchanged, and one wrong deadline could let a tank keep filling without a working level alarm. It is a quick fix.
  - Change the needed-by time for the frozen tank level gauge (LT-1412) from 4 May to Wednesday 22 April, 10:00, when the tank is next used. (3 minutes)
- **4 minutes**. Both forms are accurate, specific and fit the schedule. One date planners will load directly is about twelve days too late, so the tank could be filled again without a working level alarm. Correcting it is quick.
  - On the frozen tank level gauge row (LT-1412), change the needed-by date from 4 May to Wednesday 22 April, 10:00, when the tank is next needed. (4 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The row for the frozen tank level gauge (LT-1412) says work is needed by 4 May. The site rule takes the earlier time the tank is next needed, Wednesday 22 April 10:00, so planners could miss the opening while the tank fills without a working level alarm. *(fact or figure)*

Slips that would do no harm:

1. The stuck filter pressure gauge (PI-1433) has the same date slip: needed by 19 June, though the filter is next used Tuesday 21 April 02:00. The gauge affects neither production nor safety, and the row lists the openings, so little harm follows. *(fact or figure)*

The verdict: Strong, accurate work: the right ten faults are raised with timed readings, hazards and workable windows, and the powerhouse loads are correct. The main error is the tank level gauge's needed-by date, set about 12 days too late.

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
| What it does best | Every real fault has its own row with timed readings, parts to bring, hazards and a window that fits the firm schedule. | It raises all ten real faults with timed readings, justified priorities, workable openings and hazards, and the powerhouse load figures match the schedule. | Every real fault is caught once, with timed readings, a justified priority, a workable schedule window, and the hazards a fitter needs. |
| What holds it back | The frozen tank level gauge row says needed by 4 May, when the site rule makes it Wednesday 22 April 10:00. | The frozen tank level gauge row gives needed by 4 May instead of Wednesday 22 April 10:00, so planners could miss the opening. | The frozen tank level gauge is marked needed by 4 May, when the site rule makes it Wednesday 22 April 10:00. |
| Why this grade | It catches all ten faults, avoids duplicates, justifies priorities and gets every steam and water load right. Two needed-by dates are wrong, but those rows still show the correct equipment windows. Most experienced operators would slip more often. | It avoids duplicates, updates the existing pump notification and gets the steam loads right. Two needed-by dates are wrong, but those rows still show the correct openings. Most experienced operators would slip more often. | All ten faults are sorted correctly, nothing is duplicated, and the powerhouse load figures match the schedule. One important date is wrong, but that row still shows the right window, so it is a quick fix. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **9 minutes**. The faults, readings, priorities and powerhouse loads are sound and complete. But planning loads the sheet exactly as written, and three date entries would let jobs be scheduled when the equipment is already needed back.
  - Change the steam trap row (ST-14-07) so the repair window ends, and the latest start falls, early enough for heating steam to be back on by Tuesday 04:00. (4 minutes)
  - Correct the latest start dates for the tank level transmitter (Wednesday 22 April, 10:00) and the stuck pressure gauge (Tuesday 21 April, 02:00), following the site rule. (5 minutes)
- **9 minutes** (counts). The faults, readings, priorities and powerhouse figures hold up against the records. But planning loads the dates exactly as written, and three rows carry dates that could put a job after the equipment is needed back.
  - Correct the latest start dates for the tank level transmitter and the stuck pressure gauge to when the unit next needs each one: Wednesday 10:00 and Tuesday 02:00. (5 minutes)
  - On the failed steam trap row, end the working window at Tuesday 04:00 and set the latest start about two hours earlier, so heating steam is back in time. (4 minutes)
- **10 minutes**. The powerhouse form is sound and the fault rows are thorough. But planning loads the sheet unchanged, and three rows carry dates that could put repairs at the wrong time. These are quick corrections.
  - Change the latest start dates for the tank level transmitter and the stuck pressure gauge to when the unit next needs each one, not 4 May and 19 June. (6 minutes)
  - Bring forward the steam trap job's window end and latest start, so the two-hour job finishes and heating steam is back on by 04:00 Tuesday. (4 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The latest start for the frozen tank level transmitter (LT-1412) is 4 May, though the tank is needed back Wednesday 22 April at 10:00. The site rule takes the earlier date. The stuck pressure gauge (PI-1433) has the same error. *(fact or figure)*

Slips that would do no harm:

1. The steam trap row (ST-14-07) gives Tuesday 06:00 as both window end and latest start. Its own note says heating steam must be back on by 04:00, so the job has to start and finish earlier. *(fact or figure)*
2. The leaking steam trap (ST-14-03) is dated as found on Sunday 19 April, when it was measured. The crew had heard the same noise the weekend before, and the site rule asks for when it was first noticed. *(fact or figure)*

The verdict: The work catches every fault, gives accurate readings and sound priorities, and gets the powerhouse loads and times right. A few dates on the maintenance sheet need correcting, chiefly latest starts for two instruments set weeks after the equipment is next needed.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It catches every real fault, avoids duplicates, and gives fitters timed readings, workable equipment openings, isolations and hot hazards they can act on. | Every real fault is caught, with timed readings, hazards, parts and schedule windows, and the urgent fan repair is put first. | It catches every real fault, avoids duplicates, and gives fitters timed readings, hazards, parts and workable openings, with a correct powerhouse load forecast. |
| What holds it back | Two lower-priority rows give a latest start well after the unit needs the equipment back, which breaks the site rule she said to follow exactly. | Two instrument rows carry late "needed by" dates that break the site rule, so planning could miss the tank level transmitter's opening. | Latest-start dates for the tank level transmitter and pressure gauge ignore the site rule, and the steam trap deadline contradicts its own note. |
| Why this grade | All ten jobs are right, with sound priorities and evidence, and the powerhouse loads match the schedule. Two late deadlines need correcting, but the correct access windows sit beside them and the message mentions the choice. | It finds all ten jobs, avoids duplicates and gets the steam and water loads right. Two deadlines break the site rule, but the correct windows are shown and the choice is flagged, so fixing them takes minutes. | Both forms are complete and usable, with sound priorities and a correct utility forecast. A few deadline dates break the site rule, but the right work windows sit beside them and are quickly corrected. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built my own fault list from the log, rounds, trap check and alarm journal: the same 10 rows (9 NEW, 1 CHG to 10048213). AG-1402, P-1470A, the filter bags and the strainer are correctly left off.
- Recomputed hourly steam and tower water loads from the week 17 schedule: every PH-7 section 3 peak and its hours match.
- Recomputed steam steps of 1,500 lb/h or more: the same six steps, with correct totals before and after.
- Checked PH-7 section 1 worst readings, start times and current values against the board readings and journal: all match.
- Checked the readings and times in all 10 long texts against the log, rounds and alarm journal: no wrong reading found.
- Checked priorities against the WI-MNT-004 grid: all 10 follow from the consequence and timing given.
- Checked availability windows against the kettle, transfer and precharge times: no running kettle is asked for. The BL-1452 window, Mon 16:00 to Tue 06:00, is right.
- Compared Needed by and Available to with the WI rule and with each row's own state-left text: ST-14-07 and LT-1412 do not agree.
- Checked short text lengths (34 to 40 characters), dropdown codes, work centres, and the Equipment and Codes tabs: all valid and unchanged.
- Looked at both PH-7 page images and the first two sheet page images: nothing missing or overlapping.

Inspector 2:

- Rebuilt the hourly steam and tower water loads from the week 17 schedule and load table: all seven daily peaks and hours in PH-7 section 3 match
- Recomputed every steam step of 1,500 lb/h or more: the six steps, with totals before and after, match section 4
- Checked PH-7 sections 1 and 2 (steam 125 psig, tower water 91.4 degF, dew point -12 degF, start times, current values) against board readings, log and alarm journal: all match
- Checked the Saturday load of 7,500 lb/h and the 3,800 lb/h held on Sunday 18:00 to 22:00 against the load table: correct
- Looked for craft faults in the log, rounds, trap check and alarm journal: the same 10 found, none missing; AG-1402, P-1470A, strainer and filter bags rightly left off
- Checked against the open list: only P-1421B is a worsened existing fault, and CHG with 10048213 is correct
- Read every consequence, timing and priority against the WI grid: all priorities follow from the codes entered
- Checked availability windows against the schedule (BL-1452 14 h gap, TE-1401B, TV-1402, LT-1412, PI-1433): all fall in real openings
- Checked readings and times in all 10 long texts against the source files: they match
- Extrapolated the BL-1452 vibration: 0.02 a round from 0.34 gives 0.50 about Tue 12:00, as stated
- Short texts are all 40 characters or fewer; damage codes and work centres are valid; Equipment and Codes tabs are unchanged; no text is cut off in the rendered sheet
- Compared the Found field with the WI rule on when the crew first saw the fault: ST-14-03 does not follow it

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): 3 minutes**. Only the LT-1412 date matters: as written, planning would book the level-gauge repair after the tank's 22 April fill, leaving it without indication or a high alarm. The PI-1433 slip has no operational effect and can stand.
  - Change the LT-1412 Needed by from 4 May to 22 April 10:00, when the tank is next filled, so the level transmitter is fixed before then. (3 minutes)
- **Muse Ember (Meta): 5 minutes**. Work is otherwise complete and usable, but that one date could let planners miss the tank opening, so that single cell must be fixed first.
  - Change the Needed by date on the LT-1412 row from 4 May to 22 April 10:00, the tank's next use. (5 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Ten rows on the notification sheet: nine NEW (TE-1401B, TV-1402, LT-1412, ST-14-07, ST-14-03, BL-1452, SS-1403, PI-1433, LF-1427) and one CHG (P-1421B against existing 10048213). ST-14-03 appears only in the trap check sheet (inlet 352, outlet 291 degF, steady hiss, 5 psig return) and is blowing through.
   - The work **agrees**
2. Not raised: AG-1402 drive trip (already open as 10048402, no recurrence), P-1470A packing (10047902, still 6 to 7 drops/min, in range), P-1451A strainer and F-1431 bags (operator work, cured), ST-14-10/11/12 cold because shut off, LAH-1412 (same LT-1412 fault), E-1401/E-1402 high outlet temps (caused by warm tower water). Steam, tower water and instrument air go on the PH-7 only.
   - The work **agrees**
3. Priorities from the WI grid: P2 for TE-1401B (SCE, three false trips Sat 02:14, Sun 17:22, Sun 21:48), TV-1402 (B2, in manual), ST-14-07 (B2, bleeder cracked), BL-1452 (likely within 7 days, no spare, permit fan, 0.13 to 0.34 in/s, bearing 126 to 166 degF), SS-1403 (SCE) and P-1421B (A2, raised from 3; 8 to 62 drops/min, smoking, now blocked in). P3 for LT-1412 (C2, frozen at 31.4% against 83% on the tape) and ST-14-03 (C). P4 for PI-1433 and LF-1427. LT-1412 at P2 is arguable if justified.
   - The work **differs, and the work is right**: Only LF-1427 differs. Hand lamps are a workaround, so C2 gives priority 3 on the grid; the message explains it.
4. Work centres: EI-INS for TE-1401B, TV-1402, LT-1412, SS-1403 alarm and PI-1433; ME-PIP for ST-14-07 and ST-14-03; ME-ROT for BL-1452 and P-1421B; EI-ELE for LF-1427.
   - The work **agrees**
5. Windows from the schedule: TE-1401B from now to Tue 21-Apr 06:00 (R-1401 empty). TV-1402 Mon 16:00 to Tue 18:00 (R-1402 empty). BL-1452 Mon 16:00 to Tue 06:00, the only time within two days when both kettles are empty. LT-1412 Tue 05:00 to Wed 22-Apr 10:00 (T-1412 down to heel, before the next solvent precharge). ST-14-07 from now and before the Tue 06:00 PA charge, with the tracer off no more than 2 h (PA freezes at 268 degF). P-1421B from now, start by Wed 22-Apr, seal kit in bin 22-C, not yet locked out or drained.
   - The work **agrees**
6. Latest starts by priority from 20-Apr-2026: P2 by 22-Apr, P3 by 4-May, P4 by 19-Jun, or the earlier time the unit needs the equipment.
   - The work **differs, and the work is wrong**: LT-1412 and PI-1433 carry the plain 14 and 60 day limits, not the earlier time the unit needs them.
7. PH-7 section 1: steam at PI-1460 fell to about 125 psig Sat 15:20 (needs 145 to 155), low from about 14:00 to 22:00 with the boil-out, at a B14 load of 7,500 lb/h, now 150. Tower water at TI-1466 reached about 91.4 degF Sun 16:00 to 18:00 (needs 85 or lower), still 87.3 Mon 06:00, pressure normal, No. 2 cell fan down. Instrument air dew point rose from -42 to -12 degF (needs -30 or lower), above limit since about Sun 06:00 to 08:00 and still rising, pressure normal. Nitrogen and power normal.
   - The work **agrees**
8. PH-7 sections 3 and 4. Steam peaks, lb/h: Mon 2,700 (06:00-11:00), Tue 4,400 (08:00-10:00), Wed 3,500 (22:00-24:00), Thu 9,400 (08:00-12:00), Fri 3,800 (06:00-10:00), Sat 8,300 (08:00-10:00), Sun 3,500 (06:00-10:00). Tower water peaks, gpm: Mon 770 (13:00-16:00), Tue 620 (23:00-24:00), Wed 1,190 (01:00-04:00), Thu 770 (17:00-20:00), Fri 1,190 (13:00-16:00), Sat 770 (01:00-04:00), Sun 770 (01:00-04:00). Steam steps: Thu 06:00 +4,800 (2,700 to 7,500), 08:00 +1,900 (to 9,400), 12:00 -1,900 (to 7,500), 14:00 -4,800 (to 2,700); Sat 08:00 +4,800 (3,500 to 8,300), 16:00 -4,800 (7,500 to 2,700). Thursday and Saturday both exceed the 7,500 lb/h at which one boiler failed to hold pressure, and the powerhouse needs 24 h notice.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
