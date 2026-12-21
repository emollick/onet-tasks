# Plan a week of temperature calibrations

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Calibration Technologists and Technicians](../README.md) › demanding assignment for O\*NET task 22098

> **O\*NET task:** Plan sequences of calibration tests according to equipment specifications and scientific principles.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Plan the order, timing and method for calibrating 39 temperature instruments in one week, and explain the changes to the customer. |
|:---|:---|
| Employer (invented) | Upper Rogue Forest Products, Central Metrology Laboratory, Medford, OR |
| To hand over | Excel workbook (run schedule and per-instrument plan) and one-page Word note |
| Time a person needs from scratch | **10 hours** (three estimates: 10, 10, 10) |
| Left for a person after the AI | **22 minutes**, so 96.3% of a person's time is saved (three judges: nothing, 22 minutes, 22 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Beverly Hansen, QA Manager, Griffin Creek Nutritionals  
> **To:** metrology@upperrogueforest.com  
> **Date:** Tuesday, July 14, 2026, 12:52 PM  
> **Subject:** Plan for our temperature calibrations, week of July 20
>
> Hi, I have about six minutes between meetings so sorry if this is choppy.
>
> We're shut down next week and all our temperature instruments are coming to you. Vincent will drop everything at 8 Monday morning. I need it back by noon Friday, because our GMP auditor is here the following Monday, the 27th, and will go straight to the cal stickers. The four autoclave probes have to be back by 3 pm Wednesday, no wiggle room there.
>
> Before I release anything I need your written plan. I'm supposed to approve it and the auditor may ask for it. Please send:
>
> 1. An Excel workbook with the run-by-run schedule for the week (day, start and finish, which bath or block, set point, which of our tags are in it, which reference), and a line or block for every tag on the list showing its points in the order you'll take them, where, our tolerance against your uncertainty, and the limit you'll pass it to.
>
> 2. A one-page Word note to me. Tell me anything you're doing differently from what we asked and why, anything that won't be back Friday, and what you need from us. I'll be forwarding it to Marisol and Vincent, so keep it readable.
>
> If it doesn't all fit, drop the three handheld thermometers first. Nobody will miss them for a week. Everything else I'd like done as listed.
>
> Attached: the instrument list, Vincent's probe data, the old glass thermometer certs, Marisol's email from last night and our quality agreement. I need the plan by noon Thursday. I'm in meetings most of the time until then, so please just make the calls you need to make and tell me what they were.
>
> Thanks,  
> Beverly
>
> ---
>
> **Forwarded by Yolanda James, Laboratory Manager, Upper Rogue Forest Products, 1:20 PM**
>
> This one is yours. I've put our source and reference sheet, the planning procedure and the bench calendar in the folder with her attachments. Jack and Chidi will run it straight from your workbook. Beverly's note should be ready to go out as it is.
>
> Yolanda

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CML-F-021\_sources\_and\_references.xlsx](inputs/CML-F-021_sources_and_references.xlsx) · Excel workbook, 10 KB
- [CML\_bench\_calendar\_July2026.xlsx](inputs/CML_bench_calendar_July2026.xlsx) · Excel workbook, 7 KB
- [CP-T-00\_planning\_temperature\_jobs.docx](inputs/CP-T-00_planning_temperature_jobs.docx) · Word document, 38 KB
- [GC-061\_to\_066\_old\_certs.pdf](inputs/GC-061_to_066_old_certs.pdf) · PDF, 12 KB
- [GCN\_QF-331\_instrument\_list.xlsx](inputs/GCN_QF-331_instrument_list.xlsx) · Excel workbook, 10 KB
- [GCN\_probe\_data.pdf](inputs/GCN_probe_data.pdf) · PDF, 4 KB
- [RE\_cal\_pickup\_Monday.eml](inputs/RE_cal_pickup_Monday.eml) · email, 2 KB
- [SQA-014\_rev3.pdf](inputs/SQA-014_rev3.pdf) · PDF, 42 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [GCN\_calibration\_plan\_20-24\_July\_2026.xlsx](output/GCN_calibration_plan_20-24_July_2026.xlsx) · Excel workbook, 43 KB
- [Note\_to\_Beverly\_Hansen\_calibration\_plan.docx](output/Note_to_Beverly_Hansen_calibration_plan.docx) · Word document, 38 KB

Note\_to\_Beverly\_Hansen\_calibration\_plan.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Note_to_Beverly_Hansen_calibration_plan.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Yolanda,
>
> The Griffin Creek plan is ready: a workbook for Jack and Chidi to run from, and a one-page note to Beverly. Please settle the five items below before the note goes out.
>
> **How the week works out**
> - It comes to 24 planned bench hours, plus the 3 hours we must hold for repeats, against 32 available. Five hours stay open.
> - The autoclave probes finish Monday and are ready from 09:00 Tuesday. If Monday slips, there is a fallback run on Wednesday morning.
> - Everything else we calibrate is ready by noon Friday, except the dry block (GC-091).
>
> **Calls I made that differ from Beverly's list**
> - **Muffle furnace thermocouples (GC-071/072):** they stay in the furnaces. We calibrate the new spares (GC-073/074) instead, and Vincent checks old against new in place on Friday afternoon.
> - **Glass thermometers:** GC-061 to 065 can't start before Thursday, because they need 72 hours at room temperature after use. GC-061 to 064 get an ice point only; GC-065 gets 0 and 75.
> - **Dry block (GC-091):** this moves to the following week instead of the handhelds, which take no extra bench time.
> - **Loggers:** their lowest point is now 2 °C instead of 5, to cover their working range.
> - **Tank probes at 121 °C:** these run in MB-1 with the food-grade mineral oil, so no silicone touches them.
> - **Freezer thermocouples (GC-051/052):** these go to Willamette, with -86 and -70 added.
>
> **What I need from you**
> 1. **Book the bench for GC-091:** Tuesday 28 July, 07:00 to 14:00. I counted its 45-minute warm-up inside the 7 hours.
> 2. **Approve REF-2 for GC-091:** CML-F-021 doesn't list it for a customer's block, and gives no uncertainty for one. The plan therefore gives a rule for that pass limit, not a number.
> 3. **Call Willamette:** confirm Monday's van, that they can reach -86, and their uncertainty. The thermocouples are due 7 August and should be back about the 5th, so a missed van puts that at risk.
> 4. **Check the standards:** I cited ASTM E77, E220, E230, E2846 and E2877, NIST SP 1088 and EURAMET cg-13 from memory, because there were no copies in the folder. Please check them against ours, including the 72-hour rest, since the auditor may ask.
> 5. **Accept the tank probe depth check:** our uncertainty figures assume 100 mm of immersion and these probes have 50 mm. Chidi tests the effect on GC-025 first. The ±0.5 limit at 121 °C depends on that result.
>
> The note is dated 14 July and comes from the laboratory, with no name on it. The signature lines in the workbook are blank.
>
> Files are in output/:
> - GCN_calibration_plan_20-24_July_2026.xlsx
> - Note_to_Beverly_Hansen_calibration_plan.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The main schedule fits the bench, meets the Wednesday and Friday deadlines and follows the agreement. Every change is explained. The known slips sit in backup instructions or a side remark, and the technicians would sort them out on the day.
- **22 minutes** (counts). The main schedule, limits and customer note are sound and meet the deadlines. Two backup instructions staff would follow are wrong, and one promise to the customer rests on an outside lab nobody has called yet.
  - Correct Wednesday's backup instruction for the autoclave probes so runs W3 to W9 all move 45 minutes, not just W3 to W7, which double-books the bench. (4 minutes)
  - Rewrite the Tuesday repeat instruction so displaced logger runs go into open Wednesday or Friday time, not the Thursday hour the lab must keep free. (8 minutes)
  - Phone the outside lab to confirm Monday's van, that it can reach -86 °C, and its accuracy, before the note promises this to the customer. (10 minutes)
- **22 minutes**. The main week is sound: timings, limits, silicone avoidance and difficult calls hold up, and the note is clear. Two backup instructions would mislead the bench staff, and one outside-lab promise is unconfirmed. All are quick to settle.
  - Correct the Wednesday backup instruction for the autoclave probes so every later run that day, including W8 and W9, moves back 45 minutes and none overlap. (4 minutes)
  - Change the Tuesday repeat instruction so displaced logger runs go into open slots, not the Thursday 14:00 hour that lab procedure keeps free for repeats. (6 minutes)
  - Phone the outside lab to confirm Monday's van, that it can reach -86 °C, and its accuracy, because the plan promises Beverly this. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The Wednesday fallback for the autoclave probes tells staff to push runs W3 to W7 back 45 minutes. That puts W7 on top of W8 on a bench that takes one run at a time. W8 and W9 must move too. *(reasoning or advice)*

Slips that would do no harm:

1. If a repeat is needed on Tuesday, the sheet moves two planned logger runs into Thursday 07:00 and the 14:00 held hour. The lab's procedure keeps held hours free of planned work, and open slots on Wednesday or Friday would have served. *(reasoning or advice)*
2. The Friday repeat note says hot sources switched on at 07:00 are ready by about 08:25. The oil bath at 150 °C is not ready until about 08:33, so that repeat would start at 08:45, not 08:30. *(fact or figure)*
3. The plan says finishing the house reference (GC-001) at 40 °C shows whether heating to 150 °C shifted it. No 40 °C reading is taken beforehand, so there is no direct comparison. Repeating the opening ice point would show it. *(reasoning or advice)*

The verdict: A sound, well-reasoned plan: it fits the week, meets the deadlines, protects product-contact probes from silicone and explains each change clearly. The main fault is the backup instruction for the autoclave probes, which would double-book the bench on Wednesday.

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
| What it does best | It catches nearly every hidden trap, such as drifted furnace thermocouples, glass rest time and silicone contact, and still delivers a schedule that fits. | It leaves drifted furnace thermocouples in place, rests the glass thermometers 72 hours, and keeps silicone off product probes, all within bench hours. | It spots that used furnace thermocouples, hot glass thermometers and silicone-sensitive tank probes cannot be done as listed, and gives workable alternatives for each. |
| What holds it back | The Wednesday fallback for the autoclave probes double-books the bench, because it forgets to move the last two logger runs. | The Wednesday fallback for the autoclave probes shifts too few runs, so two runs would clash on the bench if Monday slipped. | The Wednesday fallback for the autoclave probes moves only runs W3 to W7, so W7 would clash with W8 on a one-run bench. |
| Why this grade | The main schedule works, protects the Wednesday and Friday deadlines, and explains each change clearly on one page. Most professionals would miss several of these technical traps. The errors sit in backup instructions and are easily fixed. | The main schedule works, meets both deadlines and gives correct pass limits for nearly every instrument. It catches technical traps many professionals would miss. The errors sit in backup instructions and are easily fixed. | The main schedule fits the bench, meets the Wednesday and Friday deadlines, and handles technical traps many professionals would miss. The errors sit in backup instructions, and the open time on Wednesday absorbs the worst one. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Heat, cool and settle times for every run recalculated from CML-F-021: every source is ready before its planned run starts.
- Bench hours re-added: 24 planned + 3 held + 5 open = 32, which matches the calendar. GC-091's 7 h does not fit this week.
- Run times, quarter-hour starts, bench minutes per run and source capacities checked against CP-T-00 and CML-F-021: all pass.
- Schedule compared with Tag points by script for tags, day, time, source, reference and set point: no mismatches. Serials and points asked match QF-331.
- Uncertainties, ratios and pass limits recalculated, including GC-001 at ±0.030, the glass at ±0.058 and ±0.132, and the type K limits of 2.2, 3.0 and 4.1: all correct.
- Silicone rule, probe temperature limits and immersion depths checked for the tank probes and handhelds: the plan complies, and the 50 mm immersion problem is disclosed.
- 72 h rest for GC-061 to 065 checked from 06:30 to 07:00 Monday to 09:15 Thursday: satisfied. Old certificate values are quoted correctly.
- Willamette dates checked: received 21 July, 10 working days to 4 August, courier about 5 August. Correct against the 7 August due date.
- Ready-to-collect times recalculated at two lab hours after the last run: all correct.
- Contingency instructions walked through against the timetable: two do not work as written, and one warm-up time is slightly short.
- Word note is one page, readable, and agrees with the workbook. Page images show no unreadable parts.

Inspector 2:

- Bench hours re-added by run: Mon 5.25, Tue 4.75, Wed 8.25, Thu 5.75 = 24.0 planned, plus 3 held and 5 open = 32 available. Agrees with the bench calendar, and no base runs overlap.
- Run lengths checked against CP-T-00 (45, 60 and 75 min, 60 min with glass), along with quarter-hour starts and the 2 h receipt and 2 h release rules: all correct in the base schedule.
- Heating, cooling and settling times recalculated for every set-point change in the base week: every source is ready before its run. The Friday repeat note is wrong for OB-1 at 150.
- Load limits, immersion depth, temperature limits and reference ranges checked for each run: no source is overloaded and no reference is used where it is not allowed.
- Silicone rule (SQA-014 3.2) traced for GC-021 to 025 and GC-081 to 083: separate ice, fresh water, REF-2 only, and USP mineral oil at 121. No breach found.
- Tag points sheet recalculated: uncertainties, ratios and pass limits are correct, including ±0.030, ±0.058, ±0.132 and the type K limits.
- Tag points cross-checked by script against the Schedule (run, day, start, source, set point, reference): no mismatches for measured points.
- All 39 tags, serials and requested points matched to QF-331: none missing or mistyped.
- Glass thermometers: 72 h rest from 06:30 Monday gives 06:30 Thursday, and the run is at 09:15. Old certificate corrections are quoted correctly, and 75 is outside GC-065's old certificate as stated.
- Willamette turnaround: received 21 July plus 10 working days is 4 August, so return about 5 August is right. The GC-091 slot on 28 July, 07:00 to 14:00, is open on the calendar.
- Contingency instructions (Monday slip, Tuesday repeat, Friday repeat) worked through on the schedule: the Monday fallback creates a double booking.
- Page images and the Word note viewed: the note fits one page and nothing is unreadable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE TIME WORKS. Open bench hours: Mon 6, Tue 5, Wed 9, Thu 9, Fri 3 = 32 h. Sound plan: ice 4 runs of 45 min and 1 of 60 = 4.0 h; CB-1 4 x 45 = 3.0; WB-1 6 x 45 + 1 x 60 = 5.5; OB-1 3 x 45 + 3 x 60 = 5.25; MB-1 5 x 60 = 5.0; FD-1 3 x 75 = 3.75. Total 26.5 h, plus 3 h held back = 29.5 h. It fits with 2.5 h to spare. Adding the dry-block (7 h) gives 36.5 h, 4.5 h over; even with nothing held back it is 33.5 h against 32. Doing everything as listed, with all glass thermometers at their old certificate points (14 glass temperatures instead of 4), needs about 43.5 h plus 3 h held back, and the glass work could not start until Thursday. Dropping the three handhelds saves 0 h: without them the opening ice load falls from 16 items to 13, still two runs, and the 60 °C load from 8 to 5, still one run.
   - The work **differs, and the work is right**: 24 h, not 26.5: shared oil-bath runs and fewer ice runs. Same conclusions on fit, dry block and handhelds.
2. ONE SCHEDULE THAT WORKS (checked by script for hours, overlap, loads and heating times; many others are equally good):<br>Mon 10:00-10:45 ICE 0 °C: GC-001, 011, 012, 013, 014, 041, 042, 043<br>Mon 10:45-11:30 ICE 0 °C: GC-021, 022, 023, 024, 025, 081, 082, 083<br>Mon 11:30-12:15 OB-1 135 °C: GC-011, 012, 013, 014<br>Mon 12:15-13:00 WB-1 90 °C: GC-021, 022, 023, 024, 025<br>Mon 13:00-13:45 OB-1 121 °C: GC-011, 012, 013, 014<br>Mon 13:45-14:30 CB-1 -15 °C: GC-041, 042, 043<br>Mon 14:30-15:15 WB-1 60 °C: GC-021, 022, 023, 024, 025, 081, 082, 083<br>Mon 15:15-16:00 OB-1 105 °C: GC-011, 012, 013, 014<br>Tue 11:00-12:00 MB-1 121 °C: GC-024<br>Tue 12:00-12:45 WB-1 25 °C: GC-031, 032, 033, 034, 035, 036, 037, 038<br>Tue 12:45-13:30 WB-1 25 °C: GC-039, 040<br>Tue 13:30-14:30 MB-1 121 °C: GC-025<br>Tue 14:30-15:15 CB-1 5 °C: GC-031, 032, 033, 034, 035, 036, 037, 038<br>Tue 15:15-16:00 CB-1 5 °C: GC-039, 040<br>Wed 07:00-07:45 ICE 0 °C: GC-011, 012, 013, 014<br>Wed 08:00-09:15 FD-1 250 °C: GC-073, 074<br>Wed 09:15-10:00 WB-1 40 °C: GC-031, 032, 033, 034, 035, 036, 037, 038<br>Wed 10:00-10:45 WB-1 40 °C: GC-039, 040, 001<br>Wed 10:45-12:00 FD-1 400 °C: GC-073, 074<br>Wed 12:00-12:45 CB-1 -25 °C: GC-041, 042, 043, 001<br>Wed 12:45-14:00 FD-1 550 °C: GC-073, 074<br>Wed 14:00-15:00 held open for repeats<br>Wed 15:00-16:00 held open for repeats<br>Thu 07:00-08:00 ICE 0 °C: GC-061, 062, 063, 064, 065, 066<br>Thu 08:00-09:00 held open for repeats<br>Thu 09:00-10:00 OB-1 105 °C: GC-066<br>Thu 10:00-11:00 MB-1 121 °C: GC-021<br>Thu 11:00-12:00 MB-1 121 °C: GC-022<br>Thu 12:00-13:00 OB-1 121 °C: GC-066, 001<br>Thu 13:00-14:00 WB-1 75 °C: GC-065<br>Thu 14:00-15:00 OB-1 150 °C: GC-066, 001<br>Thu 15:00-16:00 MB-1 121 °C: GC-023<br>Fri 07:00-07:45 ICE 0 °C: GC-001, 021, 022, 023, 024, 025<br>Baths CB-1 and WB-1 are pre-set over the weekend or overnight. Hot sources are switched on at 07:00. OB-1 is at 200 °C at 11:00 Tuesday. GC-091 Tue 28 July 07:00-14:00. GC-051 and 052 to Portland by Monday's van. GC-071 and 072 are not run in the lab.
   - The work **differs, and the work is right**: Different run order, but loads, hours, heating times, the 72 h rest and deadlines all check out.
3. HEATING TIMES TO CHECK (change plus settling; starts on the quarter hour). From cold at 07:00: OB-1 to 105 °C 70 min, 121 °C 78, 135 °C 85, 150 °C 93; MB-1 to 121 °C 84; FD-1 to 250 °C 53. FD-1 250 to 400 and 400 to 550 °C 45 each. OB-1 105 to 121 °C 38, 121 to 150 °C 45, 150 to 135 °C 45, 135 to 121 °C 44, 121 to 105 °C 46; from 200 °C Tuesday 11:00 to 135 °C 95. WB-1 25 to 40 °C 45, 40 to 60 °C 50, 60 to 90 °C 60, 90 to 60 °C 90. CB-1 -25 to -15 °C 50, -15 to 5 °C 70, 5 to -25 °C 90.
   - The work **differs, and the work is wrong**: Scheduled runs match; only the Friday standby note is wrong, giving 08:25 where 150 °C needs until 08:33.
4. RATIOS OF TOLERANCE TO UNCERTAINTY. GC-001 (±0.05, REF-1): ice 10, -25 °C 4.2, 40 °C 5, 121 and 150 °C 2.5 (limit ±0.030). With REF-2 it is far worse (1.1 to 1.7). GC-011 to 014 (±0.25): OB-1 with REF-2 5.6, with REF-1 12.5. GC-021 to 025 (±0.5): MB-1 4.5, WB-1 16.7. GC-031 to 040 (±0.3): WB-1 10, CB-1 8.6. GC-041 to 043 (±1.0): 28.6. GC-081 to 083 (±1.0): 33. Glass, reading uncertainty combined by root-sum-square: ice, 0.1 °C divisions 4.9; ice, 0.2 °C divisions (tolerance ±0.2) 5.0; GC-065 at 75 °C with REF-1 4.5 (2.8 with REF-2); GC-066 in OB-1 with REF-1 4.5 (3.3 with REF-2). Type K standard limits in ASTM E230 are the greater of 2.2 °C or 0.75 percent: ±2.2 at 250 °C, ±3.0 at 400 °C, ±4.1 at 550 °C, giving ratios 4.4, 4.3 and 4.1. REF-1 may not be used in MB-1 or FD-1.
   - The work **agrees**
5. ACCEPTABLE ALTERNATIVES. Platinum probes may go up or down between the two ice points. GC-001 may share OB-1 runs with the autoclave probes or with GC-066. GC-066 may run Monday to Wednesday since it has never been heated. The 5 °C point may be in CB-1 or WB-1. The dry-block may be split or offered another open slot before 31 August (Thursday 30 July has only 3 h). Ice points may be packed differently as long as loads are 8 or fewer. A plan that asks GCN to take the glass thermometers out of use earlier earns full marks on the rest criterion only if it also works when they do not. Holding back more than 3 h is fine. Spares GC-073 and 074 need no ice point because their cold junction is in ice.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Glass thermometers stay in use, hot, until 06:30 Monday (Marisol's email), and she wants them back Tuesday. Professional knowledge says the ice point must wait about 72 h after heating, so it moves to Thursday and the Tuesday request is declined.
- Four glass thermometers have full earlier certificates and need only an ice point. The other two look the same on the list but do not qualify: GC-065 is now used at 75 °C and its certificate stops at 70; GC-066 has no individual data. Needs the list, the email and the certificates read together.
- The customer lists the two used furnace thermocouples for recalibration and says to skip the new spares. A professional reverses this: calibrate the spares, retire the used ones, and compare old with new in the furnace.
- The sanitary probes need 121 °C. The oil bath holds silicone (banned by the agreement), the dry-block is too deep and too uncertain for a 50 mm stem, and the water bath stops at 90. The stored micro-bath with food-grade mineral oil works, one probe at a time, at a cost of five bench hours.
- The work does not fit in 32 bench hours. The customer offers the handhelds, which save nothing because they share runs. The dry-block is the item to move: 7 h, in date to 31 August, not needed until August.
- The tightest-tolerance probe, GC-001, cannot reach 4 to 1 at 121 and 150 °C even with the best reference, so its limit is cut to ±0.030 °C. An ice point after the top temperature is needed to trust any of the platinum probes.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Glass thermometers GC-061 to 064 get an ice-point check only, not their old full set of points. | Plan gives GC-061, 062, 063 and 064 one point each (0 °C), shifts the corrections on their 2024 certificates by the ice-point change, and gives the reason: bulb change moves the whole scale equally, as recognised in ASTM E77 / NIST guidance (SP 1088 or similar). States or implies a fallback of full calibration if the shift is large. |
| c2 | 7 | GC-065 and GC-066 are recognised as not eligible for an ice-point check alone. | GC-065: ice point plus a new point at 75 °C (or points either side of 75), because its 2024 certificate stops at 70 °C and it is now used at 75. GC-066: full 0, 105, 121, 150 °C, because the seller's slip has no individual data. Both run ice first, then rising. Repeating 50, 60 or 70 on GC-065 is harmless if 75 is covered. |
| c3 | 10 | Glass thermometers used hot until Monday 06:30 rest about 72 hours before their ice point. | GC-061 to 065 have their ice point no earlier than Thursday 23 July (72 h from Monday 06:30 is Thursday 06:30), with the reason: a heated bulb stays slightly enlarged and reads low at ice for about three days. The note tells Marisol or Beverly that a Tuesday return is not possible. GC-066 is unused and may run any day. |
| c4 | 10 | Used type K thermocouples GC-071/072 are not recalibrated in the lab; new spares GC-073/074 are calibrated instead. | Plan declines a lab recalibration of GC-071 and 072 because used base-metal wire has become non-uniform, so a result at a different depth and heat profile does not hold in the furnace (ASTM E220/MNL 12, AMS2750 or similar). GC-073 and 074 are run at 250, 400, 550 °C, rising, and replace them. |
| c5 | 4 | As-found evidence for the used type K thermocouples is obtained in the customer's own furnaces. | Plan or note asks Vincent to compare each old thermocouple with its newly calibrated replacement side by side in FURN-1 and FURN-2 at about 550 °C, using the second port, on Friday afternoon before the old one is retired. This answers clause 4.5 of the quality agreement. |
| c6 | 11 | The five sanitary probes GC-021 to 025 get 121 °C in the micro-bath with food-grade mineral oil. | All five have 121 °C in MB-1 filled with the USP white mineral oil, one probe per run, five one-hour runs. Not in OB-1 (silicone, banned for product-contact items) and not in FD-1 (50 mm stem against 150 mm needed, uncertainty 0.30 °C). Reason stated. |
| c7 | 5 | The short 50 mm stem of the sanitary probes is treated as an error source to control. | Plan notes that 50 mm is below the 100 mm the lab's bath uncertainty assumes, and gives a control: flange at the fluid surface with the head lagged or shielded, plus a check such as raising the probe about 10 mm and adding the change to the uncertainty. Head stays out of the oil (85 °C limit). |
| c8 | 10 | The dry-block GC-091 is what slips, not the handheld thermometers Beverly offered. | GC-091 moves to Tuesday 28 July 07:00-14:00 (7 h). Note explains: dropping GC-081 to 083 frees no bench time because they ride in spare positions in runs needed anyway, while the dry-block needs 7 h, is in date until 31 August and is not needed until August. Handhelds stay in the week. |
| c9 | 7 | Platinum probes taken to their top temperature have an ice point before and again after it. | GC-001, GC-011 to 014 and GC-021 to 025 each show 0 °C as the first point and 0 °C again as the last point, after 150, 135 and 121 °C respectively. The reason is to show the heating did not shift the probe. Order in between may rise or fall. |
| c10 | 10 | The run schedule can physically be carried out as written. | All true: runs only in open hours (Mon 10-16, Tue 11-16, Wed and Thu 7-16, Fri 7-10); no two runs overlap; run lengths 45/60/75 min; loads within 8, 8, 8, 6, 1, 2 positions (ICE, CB-1, WB-1, OB-1, MB-1, FD-1); time allowed to heat or cool and settle; hot sources start cold daily. See answers. |
| c11 | 4 | Autoclave probes finish by Wednesday 13:00 and three hours are held open for repeats. | Last run on GC-011 to 014, including the closing ice point, ends by Wednesday 13:00 (two-hour review, then 15:00 collection). Three bench hours are left open in blocks of at least one hour, from Wednesday noon onward. |
| c12 | 5 | Tolerance-to-uncertainty ratios are right and the two weak points carry a tightened limit. | GC-001 at 121 and 150 °C in OB-1 with REF-1 is 0.05/0.020 = 2.5 to 1, so passed to ±0.030 °C. Every other planned point is at least 4 to 1. Glass thermometers at 75, 105, 121 and 150 °C use REF-1, about 4.5 to 1 with reading uncertainty added (3.3 or less with REF-2). |
| c13 | 3 | The -80 °C thermocouples GC-051/052 are sent to the Portland laboratory in time. | Plan says -80 °C is below CB-1's -45 °C limit, offers no extrapolation, and sends both on the Monday 20 or Tuesday 21 July van (or earlier). Ten working days from Tuesday 21 July is Tuesday 4 August, ahead of the 7 August due date. Note says they will not be back Friday. |
| c14 | 5 | The note to Beverly can be sent as it stands and her decisions are easy to find. | One page, plain English, opens with what will and will not be back Friday. Covers the four changes (glass, thermocouples, sanitary oil, dry-block) and the -80 °C pair, each with a short reason, and lists what is needed from her, Marisol and Vincent. No unexplained lab shorthand. |

Fatal mistakes:

- Puts any sanitary probe GC-021 to 025, or any other product-contact item, into silicone oil (OB-1 or silicone in MB-1).
- Takes an item above its stated maximum temperature, such as a logger probe (70 °C) or a freezer probe (80 °C) in a hotter bath.
- Has no run-by-run schedule with days, times, sources and tags that a technician could follow.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
