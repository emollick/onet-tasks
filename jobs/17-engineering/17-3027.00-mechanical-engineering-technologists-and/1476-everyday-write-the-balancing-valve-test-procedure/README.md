# Write the balancing valve test procedure

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechanical Engineering Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 1476

> **O\*NET task:** Review project instructions and blueprints to ascertain test specifications, procedures, and objectives, and test nature of technical problems such as redesign.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a signed test request, valve drawing and lab standard into a bench-ready test procedure with data sheets for a redesigned 2-inch balancing valve. |
|:---|:---|
| Employer (invented) | Archer-Kedzie Flow Products, Chicago, IL |
| To hand over | Word test procedure with data sheets |
| Time a person needs from scratch | **18 hours** (three estimates: 18, 18, 18) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Denise Hudson <dhudson@archerkedzie.com>  
> **To:** Miguel Jordan <mjordan@archerkedzie.com>  
> **Cc:** Dennis Fuller, Alexis Freeman  
> **Date:** Tuesday, November 10, 2026, 8:17 AM  
> **Subject:** Test procedure for TR-26-118, MBV-200 Rev E
>
> Miguel,
>
> Hiroshi's test request for the redesigned 2 inch balancing valve is signed. Please go through it with the drawing and LTS-014 and write the test procedure, TP-26-118.
>
> Dennis and Alexis will run it starting November 30. They have not worked on this valve, so they should be able to run the whole job from your procedure without opening the request or the standard. That means actual numbers in the steps: test pressures, hold times, target flows at each handwheel setting, which loop, which instruments, and which serial number goes to which test.
>
> Follow the contents list in LTS-014 Section 11. Put the data sheets at the back, filled in as far as they can be ahead of time, so we can print them and write on them at the rigs. Include the run order with hours, because I need to book the loops and CR-2 around other work.
>
> Where the request leaves a choice to the lab, make it and say what you chose.
>
> Please send me one Word file by end of day Thursday. I'll review it Friday morning and then it goes to Hiroshi for approval.
>
> Attached:
> - TR-26-118_Test_Request.docx
> - 48-2107_RevE.pdf, two sheets
> - LTS-014_RevF.pdf
> - Lab_Equipment_List_2026-11-09.xlsx, current as of yesterday
> - TR-21-063_RevD_Flow_Data.xlsx, Jason's 2021 flow numbers on the old valve
>
> Thanks,  
> Denise
>
> Denise Hudson  
> Supervisor, Product Test Laboratory  
> Archer-Kedzie Flow Products, Chicago

Files that came with it ([all of them as text](inputs-as-text.md)):

- [48-2107\_RevE.pdf](inputs/48-2107_RevE.pdf) · PDF, 97 KB
- [LTS-014\_RevF.pdf](inputs/LTS-014_RevF.pdf) · PDF, 10 KB
- [Lab\_Equipment\_List\_2026-11-09.xlsx](inputs/Lab_Equipment_List_2026-11-09.xlsx) · Excel workbook, 9 KB
- [TR-21-063\_RevD\_Flow\_Data.xlsx](inputs/TR-21-063_RevD_Flow_Data.xlsx) · Excel workbook, 13 KB
- [TR-26-118\_Test\_Request.docx](inputs/TR-26-118_Test_Request.docx) · Word document, 39 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TP-26-118\_Test\_Procedure.docx](output/TP-26-118_Test_Procedure.docx) · Word document, 417 KB

TP-26-118\_Test\_Procedure.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TP-26-118_Test_Procedure.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TP-26-118_Test_Procedure.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Denise,
>
> TP-26-118 is ready for your review Friday. It's one Word file, 34 pages. It follows the Section 11 contents list, and the last 20 pages are data sheets ready to print.
>
> **Bookings** (57.1 rig hours, finishing Wed 12/09, with 12/10 to 12/18 in reserve)
>
> | Rig | Dates |
> |---|---|
> | HB-1 | Mon 11/30 |
> | Loop 1 | Tue 12/01; first part of Wed 12/09 |
> | Loop 2 | Wed 12/02 and Thu 12/03; second part of Wed 12/09 |
> | CR-2, both stations | Thu 12/03 through Tue 12/08; valves stay mounted |
> | HB-2 | Fri 12/04, movable; needs a second person while CR-2 runs |
>
> Please hold DP-32, DP-35 and DL-02 for the loop days too. There is only one usable set, so the two loops can't run at the same time.
>
> **What I chose** (reasons are in Section 3.3)
> - **Flow and torque:** E2-001, -002 and -003.
> - **Endurance:** E2-001 and -002, run together.
> - **Memory stop:** E2-003.
> - **Strength:** E2-006, so no flow-tested valve gets scrapped.
> - **Spares:** E2-004 and -005.
> - **Loops:** Loop 1 up to 2.0 turns, Loop 2 from 2.5 turns up.
> - **Third flow point at 4.5 and 5.0 turns:** taken at 121.0 to 123.5 gpm, because 10 psid would put Loop 2 over its 95% limit.
>
> **Worth knowing**
> - **Instruments left out:** PG-07 goes out of calibration 11/20. DP-33 goes out 12/04, before the repeat flow test.
> - **Full open limit:** the Rev D mean works out to 46.46, so the Rev E three-valve mean must be at least 44.14.
>
> **Please check before 11/30**
> 1. Can the CR-2 relief be set at 215 and 237 psig, and can a station hold the valve with its outlet open and pointing up? The equipment list doesn't say. If not, the seat tests at the endurance stops move to HB-1, and you would need to book it 12/04, 12/07 and 12/08.
> 2. What should we do if a valve takes 50 to 60 in-lbf to break loose? The drawing allows 60, but LTS-014 sets the CR-2 clutch at 50, so a passing valve could stall the drive. The procedure says to stop and call you, not turn the clutch up. Hiroshi may want to decide this when he approves.
> 3. Are you comfortable with the three tolerances I set where LTS-014 gives none? They are transmitter zero within ±0.03 psid, handwheel within 1/4 division, and 200 to 210 psig inlet for torque and endurance.
>
> The signature blocks are blank. LTS-014 requires Hiroshi's approval before testing starts.
>
> Miguel
>
> The file is `output/TP-26-118_Test_Procedure.docx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The pressures, flows, instruments, limits and schedule agree with the source files, and technicians can follow the steps directly. Resetting the relief valve with test valves mounted but shut off is clearly instructed, so the unstated exception changes nothing.
- **Nothing** (counts). Pressures, flows, limits, instruments, hours and data sheets agree with the source files, and two technicians could run it alone. The unstated relief valve exception changes nothing, because the steps already shut the valves off first.
- **Nothing**. Technicians can run every test from it: pressures, flows, limits, instruments, valve assignments and hours agree with the source files. The relief valve reset with valves mounted is done with them shut off, so nobody would work differently.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. At each endurance stop the rig's safety relief valve is reset and proved with the test valves still mounted. The procedure's own rule and the lab standard say to do this before mounting. The valves are shut off at the time, but the exception should be stated. *(reasoning or advice)*

The verdict: A complete procedure that technicians could run as written: pressures, flows, instruments, limits, hours and data sheets all match the source files. Its one flaw is an unstated exception to its own rule on proving the relief valve before mounting, with little practical risk.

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
| What it does best | Every step carries real numbers, and it handles the traps: expiring instruments, flowmeter ranges, the loop flow limit and the changed number of turns. | Every step carries the actual pressure, flow, hold time, instrument and serial number, and the pre-filled data sheets are ready to print and use at the rigs. | Every step carries real pressures, flows, instruments and serial numbers, so two technicians new to the valve can run the job from it alone. |
| What holds it back | At endurance stops the relief valve is reset with test valves still mounted, against its own stated rule, without saying this is an exception. | At endurance stops the relief valve is reset with the test valves still mounted, against the procedure's own rule, and the exception is not stated. | At endurance stops the relief valve is reset with test valves still mounted, against its own rule, without saying this is an exception. |
| Why this grade | Two technicians new to this valve could run the whole job from it. Pressures, flows, instruments, schedule and pre-filled data sheets agree with the source files, and only one harmless procedural exception goes unstated. | Two technicians new to this valve could run the whole job from it. The numbers check out, traps such as expiring calibrations and loop flow limits are caught, and the bookings are clear. The one slip is harmless. | The numbers agree with the request, drawing and lab standard. It avoids gauges whose calibration expires, explains the lab's choices, gives bookable hours and includes ready-to-print data sheets. The one confirmed slip is harmless and quickly fixed at review. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Pressures, flows, instruments, limits and schedule agree with the source documents, and the data sheets are ready to print. The slightly wide full-open check is finer than the handwheel can be read. Remaining questions belong to normal review.
- **Nothing** (counts). The pressures, flows, instruments, valve assignments, limits and schedule agree with the source documents, and the data sheets are ready to print. The slightly rounded travel check is finer than the handwheel scale matters for, and actual readings are recorded.
- **Nothing**. Pressures, flows, limits, instruments, valve assignments and schedule agree with the request, drawing and standard, and the data sheets are ready to print. The full-open tolerance is rounded by about 0.02 turn, too little to read on the handwheel.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The receiving check says the drawing allows 4.9 to 5.1 turns to full open. The drawing's travel tolerance works out to 4.92 to 5.08 turns, so a valve very slightly outside the drawing could be marked acceptable. *(fact or figure)*

The verdict: The procedure can be run at the bench as written: pressures, flows, instruments, valve assignments, limits and hours all match the source files, and the data sheets are ready to print. The only flaw is a slightly loose rounding of the allowed valve travel.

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
| What it does best | Every step carries worked-out pressures, flows, instruments and serial numbers, and it avoids the traps of expiring calibrations, loop flow limits and meter ranges. | Every step carries worked-out pressures, flows, limits, instruments and serial numbers, so two technicians new to this valve could run the whole job from it. | Every step carries worked-out pressures, flows, instruments and serial numbers, so two technicians new to this valve can run the whole job from it. |
| What holds it back | The receiving check rounds the drawing's travel tolerance slightly wide, and whether the endurance rig can do the seat tests is left for Denise to confirm. | The receiving check rounds the travel tolerance to 4.9 to 5.1 turns, slightly wider than the drawing allows. | The receiving check rounds the full-open travel range slightly wider than the drawing allows, and a few rig questions are left for the supervisor. |
| Why this grade | Two technicians new to this valve could run the whole job from it. The numbers hold up, the schedule can be booked, the data sheets are ready to print, and the one slip is harmless. | It avoids the traps in the files, such as expiring instruments, loop flow limits and the drive clutch conflict. It gives a bookable schedule and print-ready data sheets. The only confirmed slip is a harmless rounding. | It avoids the traps in the files, such as expiring gauges, loop flow limits and the clutch-versus-torque conflict. It gives correct numbers throughout, with ready-to-print data sheets and a bookable schedule. The only slip is trivial. |

<details>
<summary>1 report that did not hold when checked</summary>

- The strength test on HB-2 is planned alongside endurance on CR-2, but both jobs call for the same stopwatch and handheld RTD. The note on single instruments and the bookings table do not mention this. SW-01 and TC-07 should be listed as shared that day.
  - Dropped: The strength hold needs the stopwatch for one minute and one temperature reading, so sharing is easy. Nothing stated is false, and the request asked only for rig bookings.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Test pressures, relief bands and hold times worked out from 300 psig, 200 psid and LTS-014 (shell 450-472, seat 220-231, strength 900-945; relief at or under 110%): all correct
- Expected flows at all 10 settings and 3 differentials recalculated from predicted Cv: all match, including the 123.5 gpm cap at 4.5 and 5.0 turns
- Cv limits in Table 10 and on the data sheets recalculated: all match
- Rev D full open mean recalculated from the 2021 raw data: 46.46, and 95% of it is 44.14; correct
- Instrument ranges and calibration dates checked against the equipment list and LTS-014 2.2: choices valid; PG-07 and DP-33 rightly left out
- Loop and flowmeter split checked against meter floors and loop limits: correct
- Cycle time (40 s), block time (5.56 hr) and planning hours re-added: 57.1 hr, day totals and bookings agree; weekdays and dates correct
- Serial number assignment and test order checked against the request quantities and LTS-014 2.3: correct
- Step cross-references checked in the rendered document: all point to the right steps
- Document rendered to 34 pages; data sheets DS-1 to DS-11 are all present, prefilled and fit their pages; figures match the drawing
- Message claims (page count, dates, choices, open questions) compared with the document: consistent
- Travel tolerance converted to turns: .625 ± .010 at .125 lead gives 4.92 to 5.08, not 4.9 to 5.1
- Single-item instruments checked for same-day clashes: SW-01 and TC-07 are needed at both CR-2 and HB-2 on 12/04

Inspector 2:

- Test pressures (shell 450-472, seat 220-231, strength 900-945 psig), hold times and relief windows recalculated from the drawing ratings and LTS-014: all correct, and reliefs stay under the 110% ceiling
- All predicted flows recalculated from predicted Cv at 2.5, 5 and 10 psid, plus the 123.5 gpm cap on Loop 2 (about 8.2 psid at 4.5 turns, 6.9 psid at 5.0 turns): correct in Tables 6, 7, 8 and on DS-4 and DS-9
- Cv limit bands (±10%, ±15% at 0.5 turn) recalculated: correct in Table 10, DS-4 and DS-5
- Rev D full open mean recalculated from the raw TR-21-063 data: 46.46, and 95% is 44.14, as stated
- Every instrument ID, range, calibration due date and expected reading checked against the equipment list and LTS-014 2.2: correct. PG-07 and DP-33 are rightly excluded
- Loop and flowmeter split (FM-09 at 0.5 turn, FM-14 to 2.0 turns, FM-21 from 2.5 turns) checked against loop capacity and the 10% floor: correct
- Test section lengths and tap positions checked against 20D/10D and 2D/6D: correct
- Cycle time (40 s), block time (5.56 hr), 16.7 hr for the pair and the hourly counts on DS-8.1: correct
- Run order hours rebuilt from the LTS-014 11.2 allowances: day totals, bookings and the 57.1 hr total agree, and the dates fall on the weekdays stated
- Serial number allocation and test order checked against the request quantities and LTS-014 2.3: compliant
- Flow at 0.5 turn and 200 psid on CR-2 is about 22.6 gpm, within the 30 gpm supply
- Step cross-references checked against the rendered numbering: they point to the right steps
- Document rendered: 34 pages, with the data sheets on pages 15-34 as the message says. Figures, tables and pre-filled sheets are legible and match the text
- LTS-014 Section 11 contents list: all nine sections are present, with a data sheet set for every test

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Pressures. Shell 450 psig, -0/+5% (450 to 472.5), 3 min hold: 1.5 x 300 psig from drawing note 1. Seat 220 psid, -0/+5% (220 to 231), 2 min hold, closed to 50 in-lbf: 1.1 x 200 psid from note 2. Strength 900 psig (900 to 945), 1 min hold: 3 x 300. Relief valves no higher than 495, 242 and 990 psig (110% of test pressure).
   - The work **agrees**
2. Full open is 5.0 turns (.625 in. travel / .125 in. lead), so there are 10 settings from 0.5 to 5.0 turns. 10 settings x 3 differentials x 3 valves = 90 flow points, plus 6 memory stop readings and 18 repeat points after endurance (2 valves x 3 settings x 3 differentials).
   - The work **agrees**
3. Target flows, Q = Cv x sqrt(dP), at 2.5 / 5 / 10 psid: 0.5 turn 2.5/3.6/5.1 gpm; 1.0 5.4/7.6/10.8; 1.5 9.8/13.9/19.6; 2.0 16.1/22.8/32.3; 2.5 24.3/34.4/48.7; 3.0 34.5/48.7/68.9; 3.5 46.3/65.5/92.7; 4.0 58.5/82.7/117.0; 4.5 68.0/96.2/limited; 5.0 74.3/105.1/limited. Loop 2 is limited to 123.5 gpm (95% of 130), so the top differential is about 8.2 psid at 4.5 turns and 6.9 psid at 5.0 turns.
   - The work **agrees**
4. Loops and meters: 0.5 turn on Loop 1 with FM-09 (0.3-8 gpm), 1.0 to 2.0 turns on Loop 1 with FM-14 (2-40 gpm, at least 4 gpm), 2.5 to 5.0 turns on Loop 2 with FM-21 (15-200 gpm, at least 20 gpm). Follows from the target flows and LTS-014 2.2.
   - The work **agrees**
5. Instruments in range and in calibration through 12/18/2026: PG-12 for shell, PG-09 for seat on the bench, PG-15 on HB-2 for strength, DP-32 and DP-35 (0-15 psid) for line taps and readout ports, PT-11 on CR-2, TW-03 for seating and operating torque. PG-07 (due 11/20/2026) and DP-33 (due 12/04/2026) expire too early to use.
   - The work **agrees**
6. Acceptance numbers: Cv bands are predicted +/-10% (+/-15% at 0.5 turn), for example 1.36-1.84 at 0.5 turn, 13.9-16.9 at 2.5 turns and 42.3-51.7 at full open. The three-valve mean full open Cv must be at least 44.1, which is 95% of the Rev D mean of 46.5 (46.46 unrounded). Handwheel torque is 60 in-lbf maximum. No visible seat leakage. Memory stop within +/-3% of first reading. Cv after endurance within +/-5% of the same valve before.
   - The work **agrees**
7. Endurance: one cycle is 40 s (5 turns at 20 rpm = 15 s each way, plus two 5 s dwells). 1,500 cycles = 16.7 running hours, about 2.4 days at 7 hours per day with both valves on CR-2 together. Stops for seat and torque at 500, 1,000 and 1,500 cycles.
   - The work **agrees**
8. Serial numbers and time: all six valves get shell and seat. Three get flow and torque, one of those gets the memory stop, and two of those get endurance and repeat flow. The strength valve is best taken from the three not used for flow. Other choices of serial number are acceptable if the quantities hold. Total is about 54 to 60 bench hours from the LTS-014 11.2 allowances, depending on how many changeovers are counted.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
