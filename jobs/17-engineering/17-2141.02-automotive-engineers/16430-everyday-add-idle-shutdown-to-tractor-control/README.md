# Add idle shutdown to tractor control requirements

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Automotive Engineers](../README.md) › everyday assignment for O\*NET task 16430

> **O\*NET task:** Develop or integrate control feature requirements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Integrate a new automatic idle shutdown feature into a terminal tractor's vehicle controller requirements workbook, revising every existing requirement, signal and parameter it affects. |
|:---|:---|
| Employer (invented) | Harborcreek Truck Works, Inc., Erie, PA |
| To hand over | Excel requirements workbook (Rev G) |
| Time a person needs from scratch | **24 hours** (three estimates: 22, 24, 24) |
| Left for a person after the AI | **55 minutes**, so 96.2% of a person's time is saved (three judges: 50 minutes, 55 minutes, 70 minutes) |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#ht4-controls**, Wednesday, October 14, 2026
>
> **Laura Luna** 9:12 AM  
> morning James! ok so idle shutdown is a go 🎉 Heather's kickoff notes are in the folder and Selam + Caleb both got back to us yesterday, so I think you have everything now
>
> **Laura Luna** 9:13 AM  
> can you fold it into the HT4 VCM requirements, so Rev F becomes Rev G? Same workbook, same tabs, our usual conventions. I need the whole thing: the ISD rows plus the signals, parameters (all three cal sets), power mode, alerts, DTCs, interactions, change log, cover
>
> **Laura Luna** 9:15 AM  
> oh and please walk the existing rows too, not just add a block at the bottom. Caleb's mule truck lit up like a christmas tree when he pulled the run relay lol. Whatever in Rev F has to change so the features get along, change it
>
> **Nathan Jordan** 9:21 AM  
> customer spec section is in there too, TS-114. They're going to go through 7.4 line by line, so make sure each one traces to something 🙏
>
> **Selam Wong** 9:26 AM  
> my two start coding Tuesday straight from the workbook. If a number or a timer reset isn't in there they'll make one up 😬
>
> **Laura Luna** 9:28 AM  
> what Selam said. Where the notes leave a number open, just pick one and put why in the rationale. New and changed rows go out as Proposed, Selam and Caleb review Monday afternoon
>
> **Laura Luna** 9:29 AM  
> so, one Excel file, HTW-CR-0417 Rev G, in my hands by Monday noon. the Tamarack bulletin is in the folder too, it has the engine side. thank you!! ☕

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HTW-CR-0417\_HT4\_VCM\_Requirements\_RevF.xlsx](inputs/HTW-CR-0417_HT4_VCM_Requirements_RevF.xlsx) · Excel workbook, 31 KB
- [ISD\_kickoff\_notes\_2026-10-08.docx](inputs/ISD_kickoff_notes_2026-10-08.docx) · Word document, 38 KB
- [KLD\_TS-114\_Rev3\_Section7.pdf](inputs/KLD_TS-114_Rev3_Section7.pdf) · PDF, 5 KB
- [RE\_ISD\_VCM\_IO\_and\_message\_space.eml](inputs/RE_ISD_VCM_IO_and_message_space.eml) · email, 3 KB
- [Tamarack\_AB-2217\_RevC\_Engine\_Stop.pdf](inputs/Tamarack_AB-2217_RevC_Engine_Stop.pdf) · PDF, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HTW-CR-0417\_HT4\_VCM\_Requirements\_RevG.xlsx](output/HTW-CR-0417_HT4_VCM_Requirements_RevG.xlsx) · Excel workbook, 64 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Laura, HTW-CR-0417 Rev G is ready: same workbook, same tabs. The cover shows 2026-10-19, status Proposed, with approvals pending. I ran the timer logic through a quick script for the main park, seat, regen, boom and air cases and it behaved as written; nothing has run on HIL or a truck.
>
> **What's in it**
> - **New rows:** 51 ISD rows, plus 8 supporting rows in power mode, engine speed, lighting and alerts. There are 28 new parameters for all three cal sets, 4 alerts, 6 DTCs and 22 interaction lines.
> - **Rev F rows:** I walked all of them and changed 14. Those changes stop Caleb's false oil alert, stall event and missing-message codes. The low air warning still works with the key on. The change log has old and new wording, plus why the other rows stay as they are.
> - **For Selam:** every timer's start, pause and reset is in the Note column of the Signals tab. Where I picked a number, the rationale starts with "Picked:". Most parameter min, max and step values are also my picks, so please have her and Caleb check them.
>
> **Nathan: each 7.4 clause is traced at the bottom of the Cover. Four need Keystone's agreement:**
> - **7.4.1 and 7.4.2 (3 and 2 minutes):**
>   - After a filter regen the engine runs 4 minutes, because Tamarack requires it.
>   - Cold engine and air building can each hold it for up to 20 minutes, and battery charging for up to 15.
>   - Input faults and a dealer service hold also keep it running.
> - **7.4.6 (temperature):** if the outside temperature reading is lost, the engine can shut off in extreme weather (decision D6).
> - **7.4.8 (lamps for 60 minutes):** the beacon, markers and tails go off sooner if the battery stays below 12.0 V for 60 s.
>
> The 7.4.3 warning is in the cab only, so a driver on the ground may miss it. Setting the brake again restarts the 3 minutes, but it doesn't give back the extension.
>
> **Please look at these on Monday**
> 1. **DSP-005, the FMVSS 121 low air row:** during a shutdown countdown, a new alert replaces alert 1. It keeps the LOW AIR PRESSURE text and continuous buzzer and adds the countdown. Compliance should see this before release.
> 2. **Cluster lost:** I keep the engine on, because the driver couldn't be warned.
> 3. **A/C idle-up speed:** I lowered the maximum setting from 900 to 850 rpm so it stays clear of the 900 rpm cool-down limit. All three sets still use 800.
> 4. **Older trucks:** any truck built before the January break that gets this software also needs Billy's ECM file. Otherwise two idle timers run at once.
>
> The file is `output/HTW-CR-0417_HT4_VCM_Requirements_RevG.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 55 minutes | 4 | 1 |
| Without it | 50 minutes | 4 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **50 minutes**. The workbook is complete, careful and close to ready for review. But it can hide a stop-engine alert from the driver, misses one fault the team agreed to log, and gives the customer a limit that isn't true.
  - Keep the low oil pressure and engine hot alerts visible during the shutdown countdown, and correct the alert rule, interactions line and change log to match. (20 minutes)
  - Log a fault and keep the engine on when the neutral wire and the gearbox's reported gear disagree in either direction, as the kickoff meeting decided. (15 minutes)
  - Correct the customer table's claim that battery charging adds 15 minutes at most, or add a real limit, because charging runs can repeat without end. (15 minutes)
- **50 minutes** (counts). The workbook is complete, consistent and detailed enough to code from. But it lets a countdown hide critical engine alerts, misses one fault the team decided must be logged, and tells the customer something untrue about charging time.
  - Change the alert order so "low oil pressure, stop engine" and "engine hot" stay visible during the shutdown countdown, and update the matching interaction, customer table and change log entries. (20 minutes)
  - Make a broken neutral wire, where the gearbox reports neutral but the wire does not, log a fault and show as "park conditions not known", as the kickoff meeting decided. (15 minutes)
  - Correct the customer table's claim that battery charging adds 15 minutes at most, since charging can restart repeatedly, or add a limit per stop that makes it true. (15 minutes)
- **50 minutes**. The workbook is complete, careful and traceable, and programmers could work from it. But it can hide critical engine warnings, misses one agreed fault check, and tells the customer something untrue. These are short, local corrections.
  - Change the alert order so "low oil pressure, stop engine" and "engine hot" are never hidden behind the idle shutdown countdown, and update the linked rows and change log. (25 minutes)
  - Add a logged fault, with the engine kept on, for when the neutral wire disagrees with a gearbox reporting neutral, as the kickoff meeting decided. (15 minutes)
  - Correct the customer table's claim that battery-charging idle adds 15 minutes at most, since charging runs can repeat, and fix the matching notes. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The idle shutdown countdown is shown ahead of the critical "low oil pressure, stop engine" and "engine hot" alerts. If the driver keeps revving, the engine runs on indefinitely with those alerts hidden. Critical engine alerts should stay visible. *(reasoning or advice)*
2. The customer table says battery-charging high idle adds 15 minutes at most. A charging run that ends normally has no lockout, can restart after 30 seconds of low voltage and resets the idle clock each time, so the extra idling has no limit. *(fact or figure)*
3. If the neutral wire breaks while the gearbox reports neutral, idle shutdown silently stops working and no fault is logged. The kickoff decision was to keep the engine on and log a fault whenever parked status cannot be confirmed. *(missing)*
4. After a controller reset during an idle shutdown, the lamp timer restarts, so lamps already cut to save the battery come back on, which another row says must not happen. The rows also don't say whether the shutdown is counted twice. *(reasoning or advice)*

Slips that would do no harm:

1. In the last half second before the engine stops, the listed ways to cancel leave out someone sitting back down. The warning clears but the engine still shuts off, although idle time remains. *(missing)*

The verdict: A thorough, well-traced update: limits, thresholds, message layout and changes to existing rows are nearly all right. Before coding, fix the countdown hiding critical engine alerts, an untrue idling maximum promised to the customer, and gaps in fault and reset handling.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It reworks the existing rows as well as adding new ones, with every timer, number, reason and customer clause written down and traceable. | It walks every existing row, fixes the ones the new shutdown mode breaks, and defines every timer, parameter and fault so programmers need not guess. | It reworks every affected existing row and defines every timer, number and hold, so programmers can code without guessing. |
| What holds it back | The idle shutdown countdown is ranked above the critical low oil pressure and engine hot alerts, so a driver could miss them. | It puts the shutdown countdown ahead of the low oil pressure and engine hot alerts, which can hide them while the driver keeps revving. | The shutdown countdown is ranked above the low oil pressure and engine hot alerts, hiding critical warnings while the engine still runs. |
| Why this grade | Programmers could start from this workbook, and the customer can trace each clause. The alert ranking and a few fault cases need fixing, but Monday's review can correct them in a few rows. Most engineers would leave more gaps. | It is more complete and better traced than most engineers would manage in the time. The alert ordering, broken neutral wire and reset gaps are real, but each is a small row fix suited to Monday's review. | It updates every tab, traces each customer clause honestly and settles most feature conflicts. The alert ranking and a few fault cases need fixing, but Monday's review can correct those rows; most engineers would leave more gaps. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **50 minutes**. The workbook is complete, traceable and detailed enough to code from. But it lets an idle message hide a "stop engine" alarm while the engine runs, and gives the customer a limit that isn't true.
  - Keep the low oil pressure and engine hot alarms visible during the shutdown countdown, as was done for low air, and update the alert, interaction and change log rows. (35 minutes)
  - Correct the customer-facing statement that battery charging holds the engine on for 15 minutes at most, since charging runs can repeat during one stop. (15 minutes)
- **55 minutes** (counts). The workbook is complete, carefully traced and nearly ready for programmers. But it hides critical engine alarms during the countdown, omits an agreed fault log, and gives the customer one wrong limit. These are short, local fixes.
  - Change the alert rules so low oil pressure and engine hot alarms stay visible and sounding during the shutdown countdown, and update the linked alert, interaction and change log entries. (25 minutes)
  - Add a logged fault for when the parking brake or neutral signal wrongly reads 'not set', as the kickoff meeting decided, with its code and log entries. (20 minutes)
  - State plainly that the two-minute empty-seat timer starts from zero when a hold ends and the seat is already empty. (5 minutes)
  - Correct the customer table on the cover: battery charging can hold the engine on for 15 minutes per run, not 15 minutes per stop. (5 minutes)
- **70 minutes**. The workbook is complete, traceable and nearly ready to code from. But the countdown can hide stop-engine alarms, one agreed fault check is missing, one timer start is unclear, and the customer is told a wrong limit.
  - Keep the low oil pressure and engine hot alarms visible during the shutdown countdown, changing the alert rule, its rationale, the interactions line and the change log. (25 minutes)
  - Log a fault when the parking brake or neutral signal wrongly reads 'not set', as the kickoff meeting decided, and update the fault code and change log entries. (25 minutes)
  - State that the two-minute empty-seat timer also starts when the seat is already empty as a hold ends or the truck becomes parked. (10 minutes)
  - Correct the cover and message wording that battery charging holds the engine on for 15 minutes at most, because charging runs can repeat during one stop. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. During the shutdown countdown, the idle message replaces the critical LOW OIL PRESSURE / STOP ENGINE and ENGINE HOT alarms while the engine still runs, without limit if the driver keeps revving. Critical alarms should stay visible, as was done for low air. *(reasoning or advice)*
2. The cover and message tell the customer that battery charging holds the engine on for 15 minutes at most. That limits one run only; runs can repeat without a lockout, each resetting the idle clock, so there is no limit per stop. *(fact or figure)*
3. If the parking brake switch or neutral signal fails to 'not set', idle shutdown silently never starts and no fault is logged. The kickoff decision was to keep the engine on and log a fault when parking cannot be confirmed. *(missing)*
4. The out-of-seat timer is defined as starting when the seat switch opens. The rows do not say what happens if the seat is already empty when a hold, such as air building, ends, so coders could miss the 2-minute limit. *(wording)*

Slips that would do no harm:

1. The idle shutdown count and event are recorded as soon as a stop is commanded, so a failed stop where the engine keeps running is still counted. It should count only once the engine has stopped. *(reasoning or advice)*

The verdict: A thorough, traceable revision with correct limits, conversions and changes to existing rows. Before coding starts, it must stop hiding critical engine alarms during the countdown, correct the 15-minute charging claim to the customer, and close gaps in parking-fault detection and the seat timer.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | about the same | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | about the same |
| Finish | better | better | better |
| What it does best | It walks every existing row, fixes the false alarms seen on the test truck, and defines each timer's start, pause and reset for the coders. | It updates every tab consistently, defines every timer's start, pause and reset, and fixes the old rows that caused the mule truck's false alarms. | It walks every existing requirement, fixes the false alarms, and defines each timer's start, pause and reset so programmers need not guess. |
| What holds it back | The idle countdown can hide the low oil pressure and engine hot alarms while the engine is still running. | The shutdown countdown hides the critical low oil pressure and engine hot alarms while the engine is still running. | The idle countdown can hide critical low oil pressure and engine hot alarms while the engine is still running, and the message never flags this. |
| Why this grade | It delivers the whole revision, traced to the customer's clauses and ready for Monday's review. The hidden oil alarm and the overstated battery charging limit need fixing, but each is a small edit. Most engineers would leave more gaps. | Programmers could start from this workbook, and each customer clause is traced honestly. The hidden engine alarms, overstated charging limit and unlogged switch faults need fixing at Monday's review, but most professionals would leave more gaps. | A complete, carefully cross-checked specification that programmers could mostly work from, with honest customer tracing. Hidden critical alarms, an overstated charging limit and an undetected brake switch fault need fixing at Monday's review, but each is a small edit. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Converted customer and supplier limits myself: 20 °F, 85 °F, 90 psi, 5 mph and 5 % pedal. The parameter values sit on valid signal steps on the correct side of each limit.
- Checked all 28 new parameters: values are inside min/max and on step, the STD/KLD/PRT values match D1, D8 and D9, and the Used-in lists match the rows.
- Checked the PGN 65300 layout: nibbles stay within byte 2, the counters start on bytes 3 and 5, and rollover is at 64255. This matches Selam's rules.
- Compared Rev F and Rev G by script: 14 existing rows changed, all logged with old and new wording. The counts in the message (51 ISD rows, 8 supporting rows, 4 alerts, 6 DTCs, 22 interactions) are right.
- Recalculated the AUTO\_STOP battery load: 12.3 A with permitted loads and about 41 A with everything on. Both are correct.
- Checked new alert texts against 2 x 20 characters and buzzer patterns B1 to B3: all pass.
- Traced D1 to D15, TS-114 7.4.1 to 7.4.11 and AB-2217 sections 2 to 6 to rows. All are covered except the D7 gap reported below.
- Walked the timers through park, empty seat, air hold, regen, boom, extension, restart, VCM reset and welded relay cases. The problems found are listed below.
- Rendered the workbook and looked at sample pages of the Cover, Requirements and Signals tabs: no clipped or overlapping text.

Inspector 2:

- Compared every Requirements, Signals, Parameters, Alerts, DTC and Power Modes row in Rev F and Rev G by script: every change and addition is on the Change Log with old and new wording
- Counts in the message: 51 ISD rows, 8 supporting rows, 14 changed Rev F rows, 28 parameters, 4 alerts, 6 DTCs and 22 interactions all correct
- Cross-references: one 'shall' per row, every bracketed parameter exists and matches its 'Used in' column, all values are inside min/max and on step, alert text is within 20 characters
- Unit conversions and signal steps (20 °F, 85 °F, 90 psi, 5 mph, 5 % pedal): correct
- Tamarack limits (120 s, 240 s, 900 rpm, 200 ms TSC1 lead, 2 s ignition off, 60 °C): correctly carried over
- PGN 65300 layout against Selam's rules (inside a byte, counters on bytes 3 and 5, rollover at 64255): correct
- Battery draw sums of 12.3 A and about 41 A: correct
- Kickoff decisions D1 to D15 and TS-114 clauses 7.4.1 to 7.4.11 each traced to rows: all present
- Simulated hold 3 with HID-002, HID-003 and HID-004 for a truck whose voltage sags at low idle and recovers at high idle: no shutdown in 4 hours
- Rendered the workbook and looked at the Cover, Conventions, part of the ISD requirement rows, the Signals pages and the first Parameters page: readable, no cut-off text

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Idle limits by calibration set: STD 300 s, KLD 180 s, PRT 300 s, range 180 to 900 s (D1, TS-114 7.4.1). Out-of-seat limit 120 s in all sets (7.4.2, D8), which also may not go below the 120 s cool-down in AB-2217 section 4. Warning 30 s. Enable parameter on in all sets. All ISD parameters Engineering access only (D1, 7.4.10).
   - The work **agrees**
2. A separate post-regeneration hold of at least 240 s at or below 900 rpm is needed. AB-2217 section 4 asks for 240 s after SPN 3700 leaves 01b; restarting the clock at zero alone gives only 180 s on KLD and 120 s out of seat on every set. SPN 3700 = 10b does not hold the engine on.
   - The work **agrees**
3. Converted thresholds: 20 degF = -6.67 degC and 85 degF = 29.44 degC, so about -6.5 and 29.0 to 29.5 degC with 2 degC hysteresis, applied only with the seat occupied (7.4.6). 90 psi = 620.5 kPa, which is not on the 8 kPa step of SPN 1087/1088, so 624 kPa (616 is the step below). Coolant 60 degC. Coolant and air holds each capped at 1200 s per stop. 5 mph = 8 km/h for a new extension. Accelerator 5 %, on a 0.4 % step.
   - The work **agrees**
4. New power mode AUTO\_STOP on a spare VCM\_PwrMode value (4 to 6, normally 4): run relay off, accessory relay off, starter off, beacon, hazards, markers and tails by switch, headlamps, work lamps and blower off, cluster on. Left only by key OFF; no automatic restart; at least 2 s ignition off before reapplying, and no crank until the ECM reports engine speed (AB-2217 6.1, 6.3, 6.4). Losing TRN\_NEUTRAL or ECM messages must not end the mode.
   - The work **agrees**
5. Existing rows that must change: PWR-002 (relay on whenever KEY\_IGN active), PWR-007 (AUTO\_STOP not covered), LTG-001 (beacon RUN only), LTG-004 (markers ACC or RUN only), DSP-003 (low oil pressure alert), DGN-001 (missing message DTC), DGN-002 (stall event). DSP-005, low air warning, must stay active with the key on (FMVSS 121). LTG-003, LTG-005 and HVC-001 already give the right result. All changes are Proposed, Last rev G, with old and new text on the Change Log.
   - The work **agrees**
6. Lamp time needs its own parameter at 3600 s or a little more: the existing ACC timeout is 1800 s and TS-114 7.4.8 asks for at least 60 minutes. Cutoff stays at 12.0 V and hazards are never cut. Measured draw is 2.6+3.8+4.2+0.9+0.5+0.3 = 12.3 A, about 12.3 Ah in an hour, or 6 % of 200 Ah. 'At least' times (30 s warning, 60 min lamps, 120 s and 240 s cool-down) need a no-less-than tolerance, because the default +/-2 % or +/-0.5 s would allow them to fall short.
   - The work **agrees**
7. Input loss: parked status (park brake, neutral, vehicle speed) or SPN 3700 lost leaves the engine on with a new DTC from 520207 up (D7); ambient lost means no temperature hold (D6); seat reading empty while driving is taken as occupied until key cycle with a DTC (Selam item 1). SEAT\_SW returns on DIN 14, and EngCoolantTemp and AccelPedal become used signals.
   - The work **differs, and the work is wrong**: Brake switch or neutral input failing to 'not set' logs no fault; the other input losses agree.
8. PGN 65300 layout fits exactly in bytes 2 to 6: state and hold reason in byte 2, idle shutdown count in bytes 3-4, extension count in bytes 5-6 (16-bit counters must start on byte 3 or 5, rollover 64255). TSC1 override goes to 00b at least 200 ms before the run relay opens, which matters when A/C idle-up is active. ECM parameter 6-01 is recorded as Disabled. Each of TS-114 7.4.1 to 7.4.11 traces to at least one row.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
