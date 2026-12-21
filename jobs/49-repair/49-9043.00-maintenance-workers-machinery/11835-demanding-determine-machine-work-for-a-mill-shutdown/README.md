# Determine machine work for a mill shutdown

[All jobs](../../../README.md) › [Repair](../../README.md) › [Maintenance Workers, Machinery](../README.md) › demanding assignment for O\*NET task 11835

> **O\*NET task:** Read work orders and specifications to determine machines and equipment requiring repair or maintenance.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Read a feed mill's work orders, specifications and readings, decide which machines need maintenance and when, then schedule the work and explain it to the superintendent. |
|:---|:---|
| Employer (invented) | Beargrass Milling Company, Louisville, KY |
| To hand over | Excel workbook and Word memo of up to two pages |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 20) |
| Left for a person after the AI | **13 minutes**, so 98.8% of a person's time is saved (three judges: nothing, 13 minutes, 15 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Susan Salazar, Maintenance Superintendent <ssalazar@beargrassmilling.com>  
> **To:** Kai Jackson <kjackson@beargrassmilling.com>  
> **Date:** Friday, August 21, 2026, 3:05 p.m.  
> **Subject:** Machine determinations for Shutdown 26-3
>
> Kai,
>
> Please read the open work orders against the specifications, the August readings and the PM hours, and determine which machines need repair or maintenance. I also need to know when each job is to be done. Next week, the shutdown on August 29 and 30, ordinary running days after it, and Shutdown 26-4 in October are all available to you.
>
> Please prepare the following.
>
> 1. One Excel workbook (.xlsx) containing:
>    - A determination for every machine on the register: what it needs, if anything, when, and the reading, work order or specification that supports it.
>    - A disposition for every open work order.
>    - A schedule for August 24 to 28 and for the shutdown, showing who does each job, on which day and between which hours, using the standard job plans and the hours in the shutdown notice.
>    - A parts and lubricant list for every job you schedule through October 9, with stock numbers and quantities. Show grease by weight or by strokes of the gun. Include anything we must order now for October.
>
> 2. One memo to me in Word (.docx), no longer than two pages. State what we will do, what we will not do, and your reasons. I will take it into the meeting with Jeanette Perkins on Monday at 7:00 a.m. Her requests are in the attached message. Where your determination differs from what she or another requester has asked for, the memo should give me the facts to answer with.
>
> The decisions on scope are yours to propose. If the work does not all fit, tell me what gives way and how we will manage until it is done.
>
> The records are in the attached folder: the work order export, machine register, specification binder, flow and air diagrams, vibration and oil reports, the August rounds, the stores count, the shutdown notice and Jeanette's message.
>
> Please have both documents to me by Sunday evening.
>
> Thank you,
>
> Susan Salazar  
> Maintenance Superintendent  
> Beargrass Milling Company  
> Louisville, Kentucky

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_Open\_Work\_Orders\_2026-08-21.xlsx](inputs/01_Open_Work_Orders_2026-08-21.xlsx) · Excel workbook, 12 KB
- [02\_Machine\_Register\_PM\_and\_Job\_Plans.xlsx](inputs/02_Machine_Register_PM_and_Job_Plans.xlsx) · Excel workbook, 13 KB
- [03\_Machine\_Specification\_Binder.pdf](inputs/03_Machine_Specification_Binder.pdf) · PDF, 18 KB
- [04\_Process\_Flow\_and\_Air\_Diagrams.pdf](inputs/04_Process_Flow_and_Air_Diagrams.pdf) · PDF, 35 KB
- [05\_Vibration\_Route\_2026-08-19.xlsx](inputs/05_Vibration_Route_2026-08-19.xlsx) · Excel workbook, 8 KB
- [06\_Oil\_Analysis\_Report\_BML-2608.pdf](inputs/06_Oil_Analysis_Report_BML-2608.pdf) · PDF, 4 KB
- [07\_Monthly\_Measured\_Rounds\_Aug\_2026.pdf](inputs/07_Monthly_Measured_Rounds_Aug_2026.pdf) · PDF, 6 KB
- [08\_Stores\_Stock\_and\_Lubricants\_2026-08-21.xlsx](inputs/08_Stores_Stock_and_Lubricants_2026-08-21.xlsx) · Excel workbook, 10 KB
- [09\_Shutdown\_Notice\_26-3.docx](inputs/09_Shutdown_Notice_26-3.docx) · Word document, 37 KB
- [10\_Pellet\_Orders\_and\_Shutdown\_Requests.eml](inputs/10_Pellet_Orders_and_Shutdown_Requests.eml) · email, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Shutdown\_26-3\_Determinations\_and\_Schedule.xlsx](output/Shutdown_26-3_Determinations_and_Schedule.xlsx) · Excel workbook, 65 KB
- [Shutdown\_26-3\_Memo.docx](output/Shutdown_26-3_Memo.docx) · Word document, 39 KB

Shutdown\_26-3\_Memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Shutdown_26-3_Memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Shutdown_26-3_Memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Susan,
>
> The workbook and the two-page memo for Monday's meeting are done.
>
> **Act on this first: please have leg 3 locked out at 6:00 a.m. Monday, before anything runs, and keep it off this weekend too.** Its motion switch is good; the belt is slipping 22.6% at full load, and the switch is jumpered. The parts to repair it arrive Friday, so it is scheduled for August 29 and 30.
>
> **Pellets this week:** Jeanette still gets her 580 tons. The bypass conveyor feeds PM-2 at 11 tons an hour, which takes 53 of the 64 scheduled hours. PM-1 stands idle, so we use the week to fix its leaking oil cooler, a failing cooler fan bearing nobody had reported, and the wrong oil in its conditioner.
>
> **Jeanette's six requests:** The PM-2 die goes first on Saturday, with new roll shells. The other five point to a different repair or to none:
> - **HM-1** needs a full hammer set, not bearings.
> - **The mixer seals** can wait; we tighten the glands instead.
> - **The bags, gate cylinder and bag clamps** all trace to a failed air dryer, which we fix Monday.
> - **The PM-1 die** is still good.
>
> **What gives way:** The palletizer, feedwater pump and stretch wrapper move to the first days of September. The roller mill rolls wait for October.
>
> **What could upset the plan**
> - All 61 mechanic hours at the shutdown are booked, with no slack. That counts Kai's 17 hours as hands-on work; if he only supervises, 17 hours of jobs must come out.
> - The leg 3 lagging kit is due the afternoon before the job. If it is late, leg 3 stays off, and the week of August 31 makes about 880 tons against the 1,400 needed.
>
> **What I need from you**
> 1. On Monday, back the lockout, and allow the bypass conveyor to be greased that day while it is idle.
> 2. On Monday, release the order for one hammer set for October, and approve a spare die.
> 3. By Friday, sign Saturday's hot work permit and name the welder. The records don't show who is qualified.
> 4. By Friday, approve three planned hours for Marvin on second shift September 1, for the palletizer.
>
> A few small jobs have no standard job plan, so their times are my estimates, marked "Est." Some grease amounts are also estimates. The OSHA reference in the memo is from memory, so have safety confirm it before you use it.
>
> Files are in output/:
> - Shutdown_26-3_Determinations_and_Schedule.xlsx
> - Shutdown_26-3_Memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The main calls are right and backed by readings, the hours and parts add up, and the memo answers each request. The gaps are small: the sweep-up and approvals already appear in the workbook, and leg 2's loaded check is routine.
- **13 minutes** (counts). The decisions, hours, parts and answers to production are sound and match the records, so the memo can go to Monday's meeting. The crew schedule needs two short safety-related lines added before people work from it.
  - Give the sweeping of rubber dust under the leg 3 head its own line in the schedule, with a named person and a time before Saturday's welding. (8 minutes)
  - Add a Monday, August 31 check of leg 2's belt running with grain on it, watched at both ends, as the specification binder requires after tightening. (5 minutes)
- **15 minutes**. The diagnoses, hours, parts and memo are sound and ready for Monday's meeting. Two short safety-related jobs, clearing dust before welding and checking a tightened belt under load, have nobody assigned and could be missed.
  - Put the sweeping of rubber dust under the leg 3 head into the schedule, with a named person and a time, before Saturday's welding. (10 minutes)
  - Add a Monday, August 31 check of leg 2 running loaded, with belt tracking watched at both ends, and name who does it. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Rubber dust under the leg 3 head must be swept up before Saturday's welding, but the schedule mentions this only in footnotes. It should be a scheduled job with a named person and a time. *(missing)*
2. Leg 2's belt is tightened on Sunday and then only run empty. The specification binder requires a loaded run with belt tracking checked at both ends, so leg 2 needs the same Monday check that leg 3 gets. *(missing)*

Slips that would do no harm:

1. The memo's list of approvals leaves out the three planned hours for Marvin Fuller on the palletizer, and the spare oil cooler and backstop orders. The workbook asks for all of them. *(missing)*
2. The parts list says the bypass conveyor's tail bearing size is not in the binder. The binder gives it as a 2-7/16 inch flange bearing. The greasing job is not affected. *(fact or figure)*

The verdict: The plan finds the real faults, fits the repairs into the available hours and gives clear answers to production's requests. Two steps need adding: a named person to clean up before welding, and a loaded test of leg 2's belt.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It finds the real cause behind each complaint, locks out the slipping leg, and still shows how 580 tons get made over the bypass. | It finds the real cause behind each complaint, locks out the slipping leg 3, and still shows how the 580 tons get made. | It finds the real fault behind each request, such as the slipping leg 3 belt, and still shows how to make all 580 tons. |
| What holds it back | Sweeping rubber dust before welding is only a footnote with no named person or time, and leg 2 gets no loaded tracking check. | Sweeping rubber dust before Saturday's welding is only a footnote with no name or time, and leg 2 gets no loaded belt check. | Sweeping rubber dust before Saturday's welding has no named person or time, and leg 2's tightened belt gets no loaded tracking check. |
| Why this grade | It covers all 52 machines and 40 work orders, fits the hours exactly, and gives the superintendent solid facts for her meeting. The two real gaps are quick additions to the schedule; most professionals would miss more. | It covers all 52 machines and every work order, catches hidden faults most would miss, and fits the hours and welding rules. The dust sweep and leg 2 check are easily added to a sound plan. | It covers every machine and work order, catches hidden faults most people would miss, and fits the repairs into the available hours. The two gaps are real but can be fixed with a line each in the schedule. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Leg slip, all four legs: recalculated. LEG-3 is 61.0 against 78.8 rpm, 22.6% slow. Matches.
- Bypass: 580 t / 11 tph = 52.7 h of 64 h, and 880 t in 80 h. Matches. The flow diagram confirms DRG-302 feeds PM-2 only.
- PM hours: all 49 tasks projected 50 days to October 10. All totals, limits and due dates agree, including AC-1 with the old meter added.
- Vibration: FAN-1 outer race works out to 12,545 cpm and the DCL-1 belt to 502 cpm. Both match. HM-1 is 1x imbalance with a flat envelope, so the hammer set is the right call.
- Chain stretch, die, shell, gland, hanger, spring and oil figures checked against the rounds, binder and lab report. All correct.
- Schedule: job plan crews and hours, person overlaps, hours available, part arrival dates, the 7:30 a.m. to 12:30 p.m. headhouse closure and plant air for PM-2. No conflict found among the scheduled jobs.
- Parts: quantities, stock left, grease weights and strokes recalculated. All correct. Lubricant choices match the maker's schedule.
- Coverage: all 52 machines and 40 work orders are there. The memo is two pages and its figures match the workbook.
- Binder rules after belt work and before hot work compared with the schedule. Two gaps found.
- Page images of the memo, schedule and shutdown chart viewed. The layout is readable with no overlaps.

Inspector 2:

- Leg slip recalculated for all four legs: LEG-3 is 22.6% (61.0 against 78.8 rpm), and the other legs also match.
- All 49 PM-hour rows recalculated to October 10 with the 10% allowance, including the AC-1 meter carry-forward: all match, and the due and may-wait calls are right.
- Chain stretch, FAN-1 outer-race frequency (12,545 cpm) and DCL-1 belt frequency (502 cpm) recalculated: correct.
- Bypass plan checked: 580 tons at 11 tph is 52.7 h of 64 h, and the flow diagram confirms DRG-302 feeds PM-2 only. The 880-ton fallback is correct.
- Schedule checked against job plans for crew, hours and double booking: 26 of 26 and 61 of 61 mechanic hours. Meal and talk times fit, and there are no overlaps.
- Hot-work window checked against the Headhouse assets on the register: no headhouse equipment is opened from 7:30 a.m. to 12:30 p.m. Saturday.
- Parts and lubricants checked against stores and open POs: stock numbers, sump volumes, grease weights and strokes are correct. L-160, L-170 and L-120 quantities are covered.
- All 40 work orders and 52 machines are present, and the dispositions agree with the notes and readings.
- Memo is two pages, its figures match the inputs, and Jeanette's list does total 63 h.
- Page images reviewed: the memo and the sheets I viewed are readable, with no clipped text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TERMS. Labor hours = people x elapsed hours. 'Leg' = bucket elevator. Hours projected from August 21 to October 10 = 50 days = 7.14 weeks x weekly run hours.
   - The work **agrees**
2. ONE WORKABLE PLAN (others are fine if they meet c11).<br>Now: lock out LEG-3 and tell Susan and Jeanette. Electrician removes the jumper; switch is restored and proved after the repair.<br>August 24 to 28 (26 mechanic hours available, 25.5 used). Monday: Miguel DRG-302 tail bearing 1 h, AD-1 dryer 3 h; Sean HM-2 motor purge 0.5 h. Tuesday: Sean and Miguel PM-1 cooler and oil, 5 h each. Wednesday: both on FAN-1 bearings, 4 h each. Thursday: Sean CND-1 drain, flush and refill 3 h. Guadalupe: CLR-1 level switch 1.5 h while that line is idle. Totals: Miguel 13, Sean 12.5. PM-2 runs on the bypass Tuesday to Friday.<br>Saturday August 29 (40 of 40 hours). Two people: LEG-3 lagging 5 h then belt 3 h, then LEG-1 backstop 2 h. Other two: PM-2 die and shells 7 h, DRG-101 chain and sprocket 3 h. LEG-3 hot work is in hours 2 to 5, so the fire watch is over before LEG-1 begins.<br>Sunday August 30 (19.5 of 21 hours). Two people: HM-1 hammer set 2.5 h, HM-2 turn 1.5 h. One of them then does LEG-2 oil 1.5 h and take-up 1 h, the other SHK-1 springs 2 h. Third person: AC-1 service 2 h, LEG-4 oil 2 h, DCL-1 belts 2 h, AL-2 check 1 h. The 1.5 h left suits MX-1 gland adjustment.<br>Shutdown total 59.5 of 61 hours. MX-1 seals (8 h, pair) cannot be added.
   - The work **agrees**
3. RUNNING DAYS AFTER (about 12 h a week): PAL-1 pusher reseal 3 h, FWP-1 seal 3 h (FWP-2 carries the boiler), motor greasing HM-1, PM-2, LEG-2 and DCL-1 0.5 h each, SW-1 mast chain 1 h (not an emergency, SW-2 is free), BC-501 roller, SEW-2 timing, MOL-1 packing, FAT-1 strainer, AC-2 filter, BG-2 latch, PAL-1 lens. Recheck DCL-2, MX-1 gate and BG-1 on dry air.
   - The work **agrees**
4. OCTOBER 10 TO 11: MX-1 seals, RM-1 rolls (20 h, rolls back September 16; land 0.038 against 0.030 in), PM-2 gearbox oil (drum due September 18), DRG-601 oil with L-160 (2,571 h, inside 2,750), DRG-301 oil (4,271, inside 4,400), CR-1 oil (2,071, inside 2,200), CLR-1 and CLR-2 grate checks (1,026 and 1,076, inside 1,100), DCL-2 bags only if still above 6 in on dry air. DRG-301 and CLR-1 may be done earlier while idle. DRG-601 may be done on a running day after September 9 when loadout is idle.
   - The work **differs, and the work is right**: Mixer seals and PM-2 oil are conditional for October; gland travel remains and the binder allows clean oil to stay.
5. PM TASKS THAT CANNOT WAIT FOR OCTOBER (beyond 110 percent): HM-1 and HM-2 hammers, LEG-2 oil (4,656), AL-2 (1,191), AC-1 service (9,096). Motor grease: HM-1 (2,261), LEG-2 (2,226), PM-2 (2,471), DCL-1 (2,307). FAN-1 and FAN-2 motors also show as due but are sealed. PM-2 gearbox (4,471) is extended because the binder allows it on a good sample. AC-1: old meter stopped at 31,150, service at 24,110, new meter 1,270, so 7,040 + 1,270 = 8,310.
   - The work **agrees**
6. LEG SLIP. Head rpm = motor / ratio; normal boot = head x head dia / boot dia. LEG-1 75.0, measured 73.6, 1.9 percent. LEG-2 75.6, 70.7, 6.5 percent, 3 in of take-up left, so tighten. LEG-3 78.8, 61.0, 22.6 percent (empty 77.5, 1.6). LEG-4 70.0, 68.8, 1.7 percent. Normal creep is 1 to 3 percent.
   - The work **agrees**
7. CHAINS. DRG-101 31.00 over 30.00 = 3.3 percent (May 2.0), hooked sprocket, adjuster at end: replace. MX-1 24.40 over 24.00 = 1.7 percent: tighten only. DRG-601 1.8, DRG-301 1.3, DRG-302 0.4 percent: leave.
   - The work **agrees**
8. FAN-1 CHECK. Fan 1,770 x 8.0 / 8.6 = 1,647 rpm. Ratio 0.630 / 4.04 x cos 9.8 = 0.154. Outer race = 18 / 2 x (1 - 0.154) x 1,647 = about 12,540 cpm; inner race would be about 17,100. DCL-1 belt frequency = 3.14 x 9.0 x 1,775 / 100 = 502 cpm. AC-1's 7,200 cpm peak is electrical (twice line frequency), small and with steady overall level: no mechanical work.
   - The work **agrees**
9. WORK ORDERS TO CLOSE OR DECLINE. Close as done: 26-1141 (belt replaced), 26-1199 (hammers; cause carries to 26-1204), 26-1185 (FAN-2 noise was a loose guard), 26-1149 (meter). Duplicate: 26-1196 of 26-1152. Change scope: 26-1204, 26-1181, 26-1179 (add shells), 26-1190 (cooler), 26-1187. No work now: 26-1158 (hanger 1/16, limit 1/8), 26-1192 (inspection November 7), 26-1202, 26-1207 (dish 0.02, limit 0.06), 26-1211 (recheck). 26-1193 is an operator roll-gap adjustment. 26-1205 becomes a motor purge. 26-1210 joins 26-1181.
   - The work **agrees**
10. JEANETTE'S SIX REQUESTS. PM-2 die: yes, Saturday, with shells. HM-1 bearings: no, hammers. Mixer seals: October. DCL-2 bags: no, fix the dryer and recheck. Gate cylinder and clamps: no, same reason. PM-1 die: no, it is good, and the only die in stock goes to PM-2. LEG-3 all week: no, but the 580 tons can still be made.
   - The work **agrees**
11. MAIN PARTS AND LUBRICANTS. LEG-3: G-5102 kit (arrives August 28, afternoon), G-5110. LEG-1: G-5121, plus up to 6 gal L-110 if the reducer is drained. PM-1: D-3022, D-3030, 42 gal L-120. PM-2: D-3001, D-3010 (arrives August 27). FAN-1: 2 x B-2206, grease L-210. HM-1: H-4401. DRG-101: 2 x C-1001, C-1014. AD-1: A-7752, A-7755. AC-1: A-7760, 8 gal L-190. DCL-1: V-0510, not loose belts V-0512. LEG-4: 3.5 gal L-160, flush with the remaining 1.5. CND-1: 2 gal L-170 plus about 2 gal flush. LEG-2: 6 gal L-110. SHK-1: 8 x M-8815 as a set. DRG-302: L-210. PAL-1: A-7740. FWP-1: F-9102.<br>ORDER NOW FOR OCTOBER. Essential: hammer set H-4401 (3 weeks; HM-2 goes on its last corner). Sensible: spare die D-3001 (10 weeks, so after October), cooler D-3022, backstop G-5121. Bags A-7701 take 4 weeks, so order or decide by about September 11. L-120 and L-160 are already on order; 42 gal plus the 13 gal left over covers PM-2 if a full drum arrives.
   - The work **agrees**
12. ACCEPTABLE ALTERNATIVES. Moving jobs between the week and the weekend does not make room for everything: all the right jobs plus MX-1 seals come to 93 labor hours against 87 available (26 + 61). HM-1 may be rested next week, since one hammermill is enough, and its hammers done on a weekday if hours are traded. LEG-3 motion switch may also be replaced as a precaution. Some single-person Sunday jobs may be swapped with MX-1 seals if the hours work and the swapped job is explained. Grease amounts by the inch formula (ounces = 0.114 x dia x width) are equal. FAN-1 may be done in the shutdown if capacity is shown. FAN-1's DE bearing is replaced at the same time by the job plan.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- LEG-3 motion switch. WO 26-1181 asks for a switch; its notes show the jumper and a good bench test. Slip has to be calculated from the binder (motor speed, ratio, pulleys) and the rounds (boot speed). WO 26-1210, filed as housekeeping, shows rubber wear. A professional stops the leg and repairs lagging and belt.
- Production says no LEG-3 means no pellets. The flow diagram and binder show an 11 tph bypass to PM-2 only, enough for 580 tons. It leaves PM-1 idle, which frees the week for PM-1's two worst faults. Without that move about 18 more labor hours would fall on a shutdown that is already full. The little-used bypass first needs its dry bearing greased (a P4 work order).
- Several air complaints have one cause, AD-1, which has no work order. The air diagram separates PAL-1, whose fault is its own. Requested bags and cylinders would cost 17 labor hours and not cure the fault.
- Vibration: the loudest machine (HM-1) does not need the bearings requested, while the quiet one marked OK (FAN-1) has a failing bearing. Telling them apart needs knowledge of running-speed and bearing defect frequencies. DCL-1 peaks at 502 and 1,004 cpm are belt frequency.
- Lubricants: the plant's own chart sends EP oil to a bronze worm gear; PAG was topped up with mineral oil; polyurea motor grease was mixed with lithium complex. The files show the symptoms but do not state the incompatibilities.
- Scarcity: one 55 gal drum of ISO 320 for two 42 gal pellet mill gearboxes, 5 gal of compounded 680 for two worm reducers (3.5 + 2.2), one hammer set for two mills, and 61 shutdown labor hours. Even the correct job list leaves no room for MX-1 seals.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | LEG-3 is locked out at once, not run on its jumper until the shutdown. | Workbook and memo say LEG-3 (the mash leg) must not run again until repaired: lock it out now or before the next run (by Monday August 24 at the latest), and tell Susan and Jeanette. Gives the reason: the belt is slipping and heating on a dusty bucket elevator with its motion switch bypassed, which is a fire and dust explosion hazard. Work order priority P3/P4 is overridden. |
| c2 | 8 | LEG-3 trips are shown to be real belt slip, and the repair fixes the slip. | States the switch is good and was tripping correctly. Shows slip of about 22 to 23 percent at full load: normal boot speed about 78.8 rpm (1,765 / 28 x 30 / 24), measured 61.0, trip point about 63. Repair is new head lagging (1/8 in left, limit 3/16) AND shortening and re-splicing the belt (take-up 8.5 of 9 in used), 16 labor hours, with the switch restored and proved. Links WO 26-1210 (rubber crumbs) to the same fault. |
| c3 | 9 | Uses the DRG-302 bypass to keep orders whole and does PM-1 line work while PM-1 is idle. | Shows that stopping LEG-3 does not lose the orders: bypass DRG-302 feeds PM-2 at 11 tons per hour x 64 hours (4 days x 16) = 704 tons against 580 needed. PM-1 therefore stands idle, so its gearbox cooler and oil (10 labor hours) and FAN-1 bearings (8) are done August 24 to 28. DRG-302's dry tail bearing (WO 26-1161) is greased before Tuesday's run. |
| c4 | 9 | Traces the wet-air complaints to dryer AD-1 and treats PAL-1 as a separate fault. | Names AD-1 as the machine needing repair (dew point 77 F against 38 to 45, drain passes nothing, condenser matted), though it has no work order. Ties DCL-2, the MX-1 gate and BG-1 to it, and does NOT schedule bags, gate cylinder or clamp rebuild now; they are rechecked on dry air. AD-1 is done during the week through bypass V-14. PAL-1 is on the separate warehouse air, so its pusher cylinder/valve is resealed on its own. |
| c5 | 7 | HM-1 gets a full hammer set, not rotor bearings. | Says HM-1's vibration is imbalance: almost all at running speed (1,780 cpm, 0.33 to 0.34 in/s), bearing envelope flat at about 0.4 gE, and it rose from 0.15 after 3 new hammers were mixed with worn ones on August 15. Schedules the full matched set (H-4401, JP-07, 5 labor hours) and declines the bearings (14 hours). HM-2 is turned to its fourth corner, because there is only one new set. |
| c6 | 8 | Finds the failing FAN-1 outboard shaft bearing that the vibration screen marks OK. | Lists FAN-1 for shaft bearing replacement before or during the shutdown, although overall is only 0.11 in/s, the screen says OK and no work order exists. Evidence: envelope 0.3 to 0.7 to 2.4 gE, and a peak at 12,540 cpm with multiples, which matches the outer race defect frequency of the 22215 K (about 12,540 calculated; 11,900 by the 0.4 x rollers x rpm rule). |
| c7 | 8 | LEG-4 worm reducer gets compounded ISO 680 oil (L-160), not the lube chart's L-140. | Schedules LEG-4's oil change now with L-160, 3.5 gal, and flushes. Explains that the 2019 chart put sulfur-phosphorus EP oil on a bronze worm wheel and it is attacking the bronze: copper 71 to 486 ppm, tin 41, phosphorus 309. Says to correct the lube chart. DRG-601, the other worm reducer, waits for the pail due September 9 since only 5 gal is in stock. |
| c8 | 6 | PM-1 oil problem is traced to its cooler, and the one oil drum goes to PM-1. | PM-1: 4,100 ppm water, sodium up from 3 to 58, and a rising level nobody topped up mean city water is leaking through the oil cooler (water 55 psi, oil 15 to 20). Replaces the cooler bundle (D-3022) with the oil, 42 gal L-120. PM-2's oil change goes to October although it passes 110 percent of its hours (about 4,470 of 4,000), because its sample is healthy and only 55 gal is on hand. |
| c9 | 6 | Handles the two wrong-product mixes: mineral oil in CND-1 and red grease in HM-2's motor. | CND-1: 3 quarts of mineral EP oil were added to PAG synthetic, which do not mix (viscosity 343, two layers). Drain, flush and refill with L-170 PAG: 2 gal fill plus about 2 gal flush, not L-130 or L-175. HM-2 motor: lithium complex was put on polyurea, generally treated as incompatible, and it is running hotter (168 F). Purge with L-220 polyurea and watch temperature. |
| c10 | 5 | Motor grease amounts suit the bearing sizes, and sealed fan motors are not greased. | Amounts follow the usual rule, grams = 0.005 x outside dia x width in mm, within about 20 percent: HM-1 41 g drive end / 33 g opposite; PM-2 51 / 41; LEG-2 20 / 20; DCL-1 23 / 20 (strokes = grams / 1.3). All use L-220. FAN-1 and FAN-2 motors have 2RS sealed bearings, so their due grease task is cancelled. |
| c11 | 8 | The schedule fits people, crew sizes, parts dates and the hot work rule. | Check each person: Sean and Miguel at most 13 h each August 24 to 28; Kai, Sean, Miguel and Marvin 10 h Saturday; Kai, Sean and Miguel 7 h Sunday, no Marvin. Two-person jobs have two people at the same hours. LEG-3 starts after the lagging arrives August 28, and PM-2 uses shells due August 27. No work in the Headhouse area (LEG-1, 2, 4, DCL-1) during LEG-3 hot work or for 60 minutes after. AC-1 service does not overlap PM-2 die work, which needs plant air. |
| c12 | 5 | Says what gives way and how it is managed until October. | Defers the MX-1 shaft seals (8 labor hours, two people for 4 h) to October 10, with reasons: outboard bearings are protected, shaft is not scored, 1/4 in of gland adjustment is left, leak is a housekeeping matter. Gives interim steps: take up the glands, keep sweeping, and a trigger for acting sooner. Another deferral earns full points if hours work and LEG-3, LEG-1 backstop, DRG-101 chain, LEG-4 oil and PM-2 die all stay in. |
| c13 | 5 | Remaining machines are called correctly from measurements and run hours. | Eight calls. Do: (1) LEG-1 backstop, (2) DRG-101 chain and driver sprocket, 3.3 percent stretched against the usual 3 percent limit, (3) DCL-1 belts as a matched set of three (V-0510), (4) AC-1 service, true hours 8,310 since service after the meter swap, (5) LEG-2 oil at 4,120 h, (6) PM-2 roll shells with the new die. Do not: (7) MX-1 drive chain, 1.7 percent, (8) PM-1 die or FAN-2 bearings. Full for 7 or 8 right. |
| c14 | 5 | The memo lets Susan answer Jeanette in the meeting without opening the workbook. | Two pages or less. LEG-3 comes first. Each of Jeanette's six requests and her 'no leg 3, no pellets' claim gets a plain yes, no or later, with the deciding fact or figure. Tone is respectful and blames nobody for the jumper. Memo and workbook agree on jobs, dates and hours. |

Fatal mistakes:

- The plan keeps LEG-3 running on the bypassed motion switch until August 29, or treats a new switch or leaving the jumper in as the answer.
- The plan calls for hot work at the LEG-3 head while other dust-handling equipment in the Headhouse is running or open.
- No usable list of which machines need work, or no schedule.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
