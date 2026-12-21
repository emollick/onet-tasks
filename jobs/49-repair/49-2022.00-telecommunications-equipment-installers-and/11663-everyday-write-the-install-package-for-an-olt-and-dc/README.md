# Write the install package for an OLT and DC plant

[All jobs](../../../README.md) › [Repair](../../README.md) › [Telecommunications Equipment Installers and Repairers, Except Line Installers](../README.md) › everyday assignment for O\*NET task 11663

> **O\*NET task:** Review manufacturer's instructions, manuals, technical specifications, building permits, and ordinances to determine communication equipment requirements and procedures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Read the permit, drawing, manuals and survey for an apartment telecom room, then write the crew's installation procedure and the warehouse pull sheet. |
|:---|:---|
| Employer (invented) | Blackland Cable & Broadband, LLC, Dallas, TX |
| To hand over | Word method of procedure and Excel material pull sheet |
| Time a person needs from scratch | **16 hours** (three estimates: 15, 16, 18) |
| Left for a person after the AI | **22 minutes**, so 97.7% of a person's time is saved (three judges: nothing, 22 minutes, 30 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Brittany Weber <bweber@blacklandbroadband.com>  
> **To:** Roger Henry <rhenry@blacklandbroadband.com>  
> **Cc:** James Gonzales, Otis Parker  
> **Date:** Monday, October 12, 2026, 8:14 AM  
> **Subject:** Sable Creek OLT and DC plant: install package by Wednesday
>
> Roger,
>
> The permit came through for Sable Creek, job BB-26-118. James and Lucas start Monday, October 26 and need to pass final by noon on Friday the 30th. The first building migrates Tuesday, November 3.
>
> I need the install package by end of day Wednesday. Two files:
>
> 1. **The MOP, in Word.** This is what James and Lucas will work from. Go through the permit, the approved sheet, the three manuals and the survey, settle what the job needs, and write it up in our standard format. That covers power, battery, breakers, cable, grounding, rack positions, port and alarm maps, controller settings and the steps by day.
> 2. **The pull sheet, in Excel.** This is for Otis. He starts staging Thursday, so use our part numbers and real quantities.
>
> What's already fixed:
>
> - Equipment is the Norvane OX-308 with two control cards and two XP-8 line cards. They're in the job cage. PON optics are N1, from stock.
> - DC plant is the Corwell CS48-3 with Ironmark batteries. You pick the battery size and the rectifier count.
> - Matt Clark's crew from Pecan Branch Electric does the AC circuit, the fan control and the firestop on Monday the 26th. They start at 8:00 and will be done by 2:00. Put what he needs to know in the MOP.
> - Batteries come out on our truck whenever you call for them.
> - Maria Rice has the network desk covered for the uplinks at midnight going into Friday the 30th. She'll have the config ready.
>
> Attached: permit, sheet T-101, the Norvane, Corwell and Ironmark manuals, Lucas's site survey, our installation standard and Otis's stock list.
>
> Brittany

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BB-OPS-014\_Installation\_Standard\_Rev6.docx](inputs/BB-OPS-014_Installation_Standard_Rev6.docx) · Word document, 40 KB
- [Corwell\_CS48-3\_Installation\_Manual.pdf](inputs/Corwell_CS48-3_Installation_Manual.pdf) · PDF, 12 KB
- [Ironmark\_FT12\_Battery\_Manual.pdf](inputs/Ironmark_FT12_Battery_Manual.pdf) · PDF, 8 KB
- [Norvane\_OX-308\_Hardware\_Installation\_Guide.pdf](inputs/Norvane_OX-308_Hardware_Installation_Guide.pdf) · PDF, 16 KB
- [Permit\_2609141062\_Sable\_Creek.pdf](inputs/Permit_2609141062_Sable_Creek.pdf) · PDF, 7 KB · marked "simulated" for this repository
- [Site\_Survey\_BB-26-118.xlsx](inputs/Site_Survey_BB-26-118.xlsx) · Excel workbook, 14 KB
- [T-101\_Telecom\_Room\_Plan.pdf](inputs/T-101_Telecom_Room_Plan.pdf) · PDF, 6 KB
- [Warehouse\_Stock\_2026-10-09.xlsx](inputs/Warehouse_Stock_2026-10-09.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MOP\_BB-26-118\_Sable\_Creek.docx](output/MOP_BB-26-118_Sable_Creek.docx) · Word document, 410 KB
- [Pull\_Sheet\_BB-26-118\_Sable\_Creek.xlsx](output/Pull_Sheet_BB-26-118_Sable_Creek.xlsx) · Excel workbook, 14 KB

MOP\_BB-26-118\_Sable\_Creek.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="MOP_BB-26-118_Sable_Creek.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="MOP_BB-26-118_Sable_Creek.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Brittany,
>
> The Sable Creek package is ready: the MOP (20 pages, our nine-part format) and Otis's pull sheet (34 lines). The final is reachable by noon on Friday the 30th, but the week has no spare day.
>
> **What I settled**
> - **Battery:** one string of four FT12-155. The FT12-105 falls short of 8 hours once the aging factor is added.
> - **Rectifiers:** two, on 240 V.
> - **Feeds:** A and B on 20 A breakers with 8 AWG. 10 AWG fails our voltage drop limit.
> - **DC return ground:** 4 AWG. The permit is stricter than the Corwell manual here.
> - **Rack positions:** OLT at RU 24-26 in RR-01, and the DC shelf at RU 20-21 in RR-02.
> - **Clubhouse feeder F12:** needs a 5 dB attenuator. No other feeder needs one.
>
> **Why the week is tight**
> - Inspection 1 has to pass Tuesday and inspection 2 Wednesday. The battery then charges for 24 hours with the OLT off.
> - If either inspection slips a day, the final moves to Monday, November 2. The first building can still migrate on the 3rd.
> - The 10-hour rest rule splits the crew. Lucas does the midnight uplinks alone with Maria on the phone. James does Thursday's power-up and Friday's final.
> - The batteries can't come Monday. They are set for Tuesday at 12:30 p.m., after inspection 1 passes and with the fan already running.
>
> **What I need from you**
> 1. **Two items are short.** The battery tray is on PO 4471, due 10/19. Two SR optics are on PO 4468, due 10/20. If either is late, the MOP has a fallback from stock, but it needs your approval by Thursday the 22nd.
> 2. **Are you OK with one person on site Thursday and one for the midnight window?** I assumed yes. If not, we need a third person.
>
> **To close before Monday the 26th**
> - James texts Lorraine by Thursday the 22nd. The wording is in the MOP. He also asks for a second side door key and access to C-105.
> - James finds out how to call in inspections, because the permit doesn't say.
> - Ironmark gives no torque for the tray ground. I used Corwell's 50 in-lb for the same size connection, and the MOP marks it.
> - Lucas brings the airflow meter from the survey. It isn't truck stock.
>
> Matt's instructions are on one page, section 5.5, so you can send it to him by itself. The "prepared by" and "approved by" lines are blank for signature.
>
> Files are in output/:
> - MOP_BB-26-118_Sable_Creek.docx
> - Pull_Sheet_BB-26-118_Sable_Creek.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 22 minutes | 1 | 2 |
| Without it | 20 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Equipment sizes, wiring, steps and parts list agree with the permit, manuals and stock. The one weak spot is notice for a spare night, which matters only if the week slips, and a call to the property manager could settle it.
- **Nothing** (the middle answer). Sizing, wiring, settings, parts and daily steps agree with the permit, manuals and survey. The one weak spot, short notice for a repeat night visit, matters only if something slips, and a call to the property manager could settle it.
- **10 minutes**. The sizing, wiring, parts and daily steps agree with the permit, manuals and survey. Only the backup plan fails: its retry nights cannot meet the property's three-business-day notice rule unless they are announced beforehand.
  - Add spare nights before November 3 to the notice text for the property manager, or get her waiver beforehand, and correct the fallback tables to match. (10 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Add the spare nights before November 3 to the October 22 text asking the property manager for a resident notice, then match the call list, retry instructions and schedule-slip table.
- **20 minutes** (counts). Name the spare midnight windows through November 3 in the property manager's original notice, then match the call list, retry instructions and schedule-slip table to those nights.
- **20 minutes**. Name the spare nights before November 3 in the October 22 text to the property manager, then match the call list, network desk cover, back-out and schedule-slip tables.

**Confirmed mistakes**

Mistakes that matter:

1. The fallback plan retries the router connection before November 3, or early Saturday after a failed Wednesday inspection. The property needs three business days' notice, which no longer fits. Spare nights should be in the original notice, or a waiver agreed beforehand. *(reasoning or advice)*

The verdict: The equipment sizing, wiring maps, controller settings, daily steps and parts quantities all check out against the source documents and are ready to work from. The one real flaw is the fallback plan, whose retry nights cannot meet the property's three-business-day notice rule.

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
| What it does best | Sizing, parts, torque values, alarm wiring and a timed step plan all agree with the permit and manuals, so the crew can work straight from it. | Settles every size, setting and connection correctly from the permit, manuals and survey, then turns them into timed steps with torque values and hold points. | It settles every sizing, grounding, alarm and controller choice correctly from the manuals and permit, then turns them into an hour-by-hour plan crews can follow. |
| What holds it back | The fallback router nights ignore the property's three-business-day notice, so a slipped inspection or failed midnight window has no workable retry before November 3. | The fallback retries the router work on nights that no longer allow the property's three-business-day resident notice, and it offers no waiver or pre-booked spare night. | The fallback plan relies on extra after-hours nights that the property's three-business-day notice rule would not allow unless they were requested beforehand. |
| Why this grade | The equipment choices, quantities and daily steps check out against the source documents, and the traps are caught. The one real flaw affects only the backup schedule, and adding spare nights to the notice fixes it. | The crew and warehouse could work from this as it stands. Sizing, parts, inspections and crew hours all check out against the source documents. The one real flaw affects only the backup plan, and a phone call fixes it. | The equipment choices, quantities, inspections and 24-hour charge all fit together, and the warehouse sheet is ready to pull from. The one real gap affects only the backup schedule and is fixed by changing one text message. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Equipment sizes, wiring, settings, parts and daily steps agree with the permit, manuals and stock list. The crew and warehouse can work from both files. The known gaps affect only a fallback night, one extra check and a summary table.
- **22 minutes** (counts). The sizing, parts, wiring and daily steps agree with the permit, manuals and stock list, so staging can start. Two short corrections are needed before the crew relies on the backup nights and the grounding check.
  - Add the possible backup nights before November 3 to the property manager's notice, and match the back-out and schedule-slip tables to it. (12 minutes)
  - Add a repeat of the single-ground check after the battery and equipment return cables are connected on Tuesday, with a matching line in the tests and record sheet. (10 minutes)
- **30 minutes**. The sizing, parts, wiring and daily steps are sound, and the warehouse can stage from the pull sheet now. Two short corrections are needed: the backup nights lack valid resident notice, and a safety check happens too early.
  - Add the possible backup nights to the property manager's notice text, and correct the two fallback tables that assume a new notice can be given in time. (15 minutes)
  - Add a repeat of the single-ground check after the battery and equipment return cables are connected on Tuesday, and add it to the test list and record sheet. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The backup plans move the router connection to a later night before November 3, but residents need three business days' notice, which no longer fits after a Wednesday failure or Friday back-out. Backup nights belonged in the original notice to the property manager. *(reasoning or advice)*

Slips that would do no harm:

1. The check that the DC return is grounded at only one point is done before the battery and OLT return cables are connected, and is never repeated. A second ground through those cables would go unnoticed; it should be repeated after they are connected. *(reasoning or advice)*
2. The requirements table omits several governing rules the company standard says it must list with sources, including the dedicated 30 A AC circuit, cable colors, two-hole ground lugs, labeling and alarm wiring. Most appear elsewhere in the document. *(missing)*

The verdict: The package is thorough and ready to work from: sizing, wiring, settings, daily steps and parts quantities all check out against the source documents. Its main weakness is the fallback plan, which relies on backup nights that cannot get the required resident notice.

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
| What it does best | It settles every sizing, wiring and controller value correctly from conflicting documents, then turns them into timed steps with hold points the crew can follow. | It settles every sizing, grounding and alarm-wiring choice correctly, then turns them into a timed, inspection-gated procedure the crew can follow step by step. | It settles every sizing and wiring choice correctly and turns them into a timed, hold-pointed week the crew can follow step by step. |
| What holds it back | The fallback uplink nights before November 3 ignore the three-business-day resident notice, so a backed-out uplink could not legitimately be retried in time. | The backup nights for the router work leave no time for the three-business-day resident notice, so a slipped schedule could stall. | The backup nights for the router connection cannot meet the three-business-day resident notice, so a slipped week would leave the crew stuck. |
| Why this grade | Battery, breakers, cable, grounding, alarm wiring and parts counts all check out against the manuals, permit and stock list. The flaw sits only in the backup schedule and is fixed by widening one text message. | The main plan is correct, complete and ready to use, with real part numbers, clear stop points and shortages flagged. The notice gap only matters if the week slips, and one added line fixes it. | Battery, breakers, cable, grounding, alarms and part quantities all check out against the manuals and permit. The schedule fits inspections, charging and rest rules. The notice gap only bites if the week slips, and is easily fixed beforehand. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Sizing reworked: 564 W, 14.1 A, 20 A feed breakers, 8 AWG drop 0.455 V (10 AWG 0.72 V fails), 29.4 W per cell so FT12-155, 2 rectifiers, 60 A battery breaker with 4 AWG. All match.
- Room heat reworked: 6,653 BTU/h normal and about 6,840 BTU/h on recharge; ventilation 126 CFM needed against 142 measured. All match.
- Controller settings checked against the Corwell and Ironmark manuals: all 11 are right.
- PON map and losses recalculated for all 12 feeders: two-feeder buildings are split across cards, the cards are balanced, and 5 dB on F12 is the right attenuator.
- Alarm wiring checked: fail-safe relays use C and NC, and the ALM pins and T568B colors are right.
- Rack positions, clearances, lugs and torques checked against the survey, T-101 and the manuals: all match.
- Pull sheet recalculated: cable with 10 % rounded up to 5 ft, lug, optic and jumper spares, stock on hand and both shorts are right. Formulas trace correctly.
- Main schedule checked against inspection call times, the 24 h charge, and the 12 h work and 10 h rest rules: it works.
- Tray and optics fallbacks checked against stock, tray rating and rectifier output: both work.
- Schedule-slip and back-out plans checked against the survey's notice rule: one fault found.
- All three MOP figures checked against the tables: they agree. The MOP renders at 20 pages, as the message says.

Inspector 2:

- Design load, feed current, feed breaker and voltage drop recalculated: 564 W, 14.1 A, 20 A, 0.72 V on 10 AWG and 0.46 V on 8 AWG. All match.
- Battery sizing: 29.4 W per cell against Ironmark table 2 gives FT12-155, one string. FT12-105 fails. Correct. The FT12-190 / TK-23H fallback figures also check.
- Rectifiers: (10.4 + 7.4) A / 22.2 A gives N = 1, so 2 with redundancy. AC load, battery breaker, battery cable and 4 AWG return ground are correct against Corwell and permit 7.
- All 11 controller settings checked against the Corwell and Ironmark tables. Correct.
- Alarm map: fail-safe form C relays to closed = alarm inputs needs C and NC. TB2 terminals, RJ-45 pins and T568B colors are correct.
- PON map: 12 losses, card balance, split of two-feeder buildings, and 5 dB attenuator on F12 are all correct.
- Rack positions against the survey, T-101 note 3 and maker clearances: correct. Figures 1 to 3 match the tables.
- Torque values and lug types checked for every termination against Norvane, Corwell, Ironmark and the standard: correct.
- Pull sheet: formulas traced, cable +10 % rounded to 5 ft, lug and optic spares, stock, shorts and PO dates all correct. Truck stock is left out.
- Schedule: inspection lead times, noise hours, 24 h boost, 12 h day, 10 h rest and midnight window hold for the main plan. The slip and retry plans were checked against Lorraine's notice rule and fail it.
- Page images checked: 20 MOP pages and the pull sheet are readable, with no overlaps. The 20-page and 34-line counts in the message are true.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Design load and feeds: 64 + 2x58 + 4x96 = 564 W (fully equipped chassis). 564/40 V = 14.1 A; x1.25 = 17.6 A, so one 20 A breaker (BB-20) each on bus A and bus B. Loop 48 ft: 10 AWG drops 0.72 V (fails 0.5 V), 8 AWG drops 0.46 V, so 8 AWG, single-hole #10 lugs at the OLT and two-hole 1/4 in. lugs at the shelf.
   - The work **agrees**
2. Battery: 564 x 1.25 / 24 cells = 29.4 W/cell for 8 h to 1.75 V/cell. FT12-105 gives 25.0, FT12-155 gives 36.9, so one string of four FT12-155 in a TK-23 tray (8 RU, 23 in. rack), BB-60 breaker, 4 AWG cable.
   - The work **agrees**
3. Rectifiers: 564/54 = 10.4 A plus recharge 1.15 x 155/24 = 7.4 A = 17.9 A. One R1200 gives 22.2 A on 240 V, so N=1 and two are fitted with one RB-1 blank. AC is a dedicated 2P-30 A, 240 V circuit, 10 AWG, L6-30R, LP-1 spaces 21/23.
   - The work **agrees**
4. Controller: float 54.0 V, compensation -72 mV/°C, boost 56.4 V for 24 h with loads off, charge limit 15.5 A, LVD open 42.0 V, capacity 155 Ah, 1 string; LVD close 51.0 V and alarms (57.5 V, 50.0 V) stay at factory values.
   - The work **agrees**
5. Grounding and room: DC return to PBB at one point in 4 AWG copper (permit condition 7 overrides the manual's 6 AWG); frames, tray and rack in 6 AWG. Ventilation 14 x 9 = 126 CFM continuous; EF-1 measures 142 CFM but must come off its thermostat before batteries enter. Heat is about 1,950 W, 6,650 BTU/h, against 12,000 BTU/h cooling. Anchors 3/8 x 3 in., holes 2-1/4 in. (2-1/2 in. max), after the slab scan.
   - The work **agrees**
6. Layout and maps: the OLT (3 RU plus 1 RU clear above and below) fits only in RR-01 RU 22-29, occupying RU 23-28 at most. Tray at RR-02 RU 1-8, shelf bottom RU 11-24. Twelve feeders, six per card, with the two feeders of buildings 3, 4 and 6 on different cards. Feeder F12 is 10.2 + 0.5 = 10.7 dB, below the 14 dB minimum, so a 5 dB attenuator is needed (15.7 dB; 3 dB is not enough). Alarms use C and NC contacts: TB2-2/3, 5/6, 8/9, 11/12 to RJ-45 pins 1/2, 3/6, 4/5, 7/8. Uplinks are 1/X1 and 2/X1 to the two free ER-1 ports.
   - The work **agrees**
7. Sequence: Mon 10/26 scan, anchor, AC, fan, firestop, request inspection 1 by 3 pm; Tue inspection 1, batteries and DC terminations with one link out, request inspection 2 by 3 pm; Wed inspection 2, then energize and start the 24 h charge by about noon to 1 pm; Thu charge ends, loads on, tests, request final by 3 pm; Fri 12:00-5:00 am uplinks, final inspection 8 to noon. Crew hours are staggered to keep 12 h maximum and 10 h rest. Lorraine Whitfield gets notice by Mon 10/26.
   - The work **agrees**
8. Pull quantities: 8 AWG blue 55 ft, black 55 ft; 4 AWG blue 10, black 10, green 15 ft; 6 AWG green 30 ft (27 + 10%); Cat 6 riser 30 ft. Lugs with two spares: LG-08R10 6, LG-08T14 6, LG-04T14 6, LG-04S14 4, LG-06T14 10. PON N1 optics 13, SC/APC-SC/UPC 3 m jumpers 13, 10G SR optics 5 (3 on hand, short 2, PO 4468 due 10/20), OM4 3 m jumpers 3, FA-A05 1, BT-0155 4, BT-1023 1 (0 on hand, short 1, PO 4471 due 10/19), DC-1200 2, DC-1201 1, DC-2020 2, DC-2060 1, AN-0383 4, plus one each of RK-2344, RK-3023, RK-3101, DC-0483, OL-0308, and two each OL-0320 and OL-0330.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
