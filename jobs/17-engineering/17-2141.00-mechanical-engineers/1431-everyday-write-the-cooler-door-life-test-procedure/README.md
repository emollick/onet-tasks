# Write the cooler door life test procedure

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechanical Engineers](../README.md) › everyday assignment for O\*NET task 1431

> **O\*NET task:** Design test control apparatus or equipment or develop procedures for testing products.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the test procedure and data sheet workbook for proving that a glass cooler door survives ten years of supermarket openings on a lab cycling rig. |
|:---|:---|
| Employer (invented) | Lindqvist-Barton Refrigeration Group, Austin, TX |
| To hand over | Word test procedure and Excel data sheet workbook |
| Time a person needs from scratch | **30 hours** (three estimates: 26, 30, 32) |
| Left for a person after the AI | **1 hour 35 minutes**, so 94.7% of a person's time is saved (three judges: 1 hour 35 minutes, 1 hour 35 minutes, 1 hour 45 minutes) |
| Mistakes that matter | **5**, and 3 harmless slips |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Agnieszka Lawson, Manager, Product Validation  
> **To:** Beatriz Vargas, Mechanical Engineer, Product Validation  
> **Date:** Monday, August 17, 2026  
> **Subject:** CL-30 door life test: procedure TP-1187
>
> Dear Beatriz,
>
> Please prepare the test procedure for the life test of the CL-30 reach-in door. The number assigned is TP-1187, Rev A. The test will run on the DC-06 rig from September 8, and Ethan Sims will carry it out from your document.
>
> I should like two files from you:
>
> 1. The procedure, as a Word document on our form F-702-1, complete through the appendices and ready for signature. It should cover the test from receiving the doors to taking them down. Please give the target cycle count, the inspection points, the planned dates, every rig setting, and the instruments by asset number, with the calculations in Appendix A.
> 2. The data sheets, DS-1187, as one Excel workbook. Ethan will enter his readings there for all six doors at each inspection, along with the daily checks and any stops or failures. Pass or fail should be worked out by the sheet from the readings.
>
> The requirements are in PRD-4410 Part 4. Igor's email of August 14 records the sample plan, the door serial numbers and Homer's rig dates. I have also attached the door drawing, the rig data sheet, the current instrument list and the blank form.
>
> Homer Collins, Igor Peterson and Sanjay Nguyen will each review the procedure before they sign it, so please make the reasoning behind the settings easy to check.
>
> I should be grateful to have both files by Friday, August 21.
>
> Regards,
>
> Agnieszka Lawson  
> Manager, Product Validation  
> Lindqvist-Barton Refrigeration Group, Austin

Files that came with it ([all of them as text](inputs-as-text.md)):

- [30-71842\_CL-30\_Door\_Assy\_RevD.pdf](inputs/30-71842_CL-30_Door_Assy_RevD.pdf) · PDF, 47 KB
- [F-702-1\_Test\_Procedure\_Template\_Rev5.docx](inputs/F-702-1_Test_Procedure_Template_Rev5.docx) · Word document, 39 KB
- [Lab\_Instrument\_List\_2026-08-14.xlsx](inputs/Lab_Instrument_List_2026-08-14.xlsx) · Excel workbook, 8 KB
- [PRD-4410\_Part4\_Door\_Durability\_RevC.pdf](inputs/PRD-4410_Part4_Door_Durability_RevC.pdf) · PDF, 45 KB
- [RDS-DC06\_Door\_Cycling\_Rig\_Rev4.pdf](inputs/RDS-DC06_Door_Cycling_Rig_Rev4.pdf) · PDF, 64 KB
- [RE\_CL-30\_door\_life\_test\_sample\_plan.eml](inputs/RE_CL-30_door_life_test_sample_plan.eml) · email, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DS-1187\_RevA\_CL-30\_Door\_Life\_Data\_Sheets.xlsx](output/DS-1187_RevA_CL-30_Door_Life_Data_Sheets.xlsx) · Excel workbook, 136 KB
- [TP-1187\_RevA\_CL-30\_Door\_Life\_Test.docx](output/TP-1187_RevA_CL-30_Door_Life_Test.docx) · Word document, 499 KB

TP-1187\_RevA\_CL-30\_Door\_Life\_Test.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TP-1187_RevA_CL-30_Door_Life_Test.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TP-1187_RevA_CL-30_Door_Life_Test.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Agnieszka,
>
> I've prepared the two files: TP-1187 Rev A, the procedure on form F-702-1 (18 pages), and DS-1187 Rev A, the data sheets in one workbook. The signature blocks are blank. I dated the procedure August 21 and named Beatriz Vargas as author. I tested the pass/fail formulas with trial readings at and just outside each limit; the workbook you have is blank.
>
> **The plan**
> - **Target:** 575,000 cycles on each of the six doors, with no failures allowed (calculated 572,551, rounded up).
> - **Inspections:** 0; 30,000; 150,000; 300,000; 400,000; 500,000; and 575,000 cycles.
> - **Dates:** cycling starts Friday, September 11. At Homer's 85% the target is reached on Sunday, November 15, with the final inspection on Monday, November 16 and the doors off by November 18. November 25 still holds if the rig cycles at least 76% of the time.
> - **Strap pull:** 45 psi, which gives 15.3 lbf. The closed door sets this, because the strap pulls 35° off square there.
>
> **For the reviewers to confirm**
> 1. **Igor:** I put in two inspections past 300,000 cycles where the PRD asks for one. Both fall on rig service stops, so they add no extra stop.
> 2. **Igor:** the rig stops at the first missed close, because one could be a door failure. A false stop on a weekend waits until Monday.
> 3. **Homer:** a sound ground strap may read below the range our lab rule allows for the milliohmmeter, VL-0406. No other listed instrument suits, so his signature accepts the exception.
> 4. **Homer:** please check these points, which the rig data sheet and instrument list do not settle:
>    - VL-0114 and the load cell have peak hold (if not, Ethan films the display).
>    - The strap can be pulled by hand control from the panel.
>    - The case frames have a flat face to measure sag from (if not, we need six small steel blocks).
> 5. **Sanjay:** the EHS-031 guard check must be signed before the rig first runs unattended. I did not have EHS-014 or EHS-031, so please check section 7 against them.
>
> **Two points to know**
> - A good door should close in about 1.4 to 2 seconds, close to the 1.2-second minimum. Ethan films any closing within 0.2 seconds of a limit.
> - Only the left-hand door is tested. Applying the result to the right-hand door is a separate decision.
>
> Files are in output/:
> - TP-1187_RevA_CL-30_Door_Life_Test.docx
> - DS-1187_RevA_CL-30_Door_Life_Data_Sheets.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 1 hour 35 minutes | 5 | 3 |
| Without it | 80 minutes | 5 | 6 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **75 minutes**. The test plan, calculations, rig settings and instruments are sound. But some setup steps conflict with the lockout rules or cannot be done with power off, and the workbook can show a pass when setup checks have failed.
  - Rewrite the setup order so nobody seats gaskets or closes doors inside the fence after air is restored; do it under lockout, or lock out again first. (10 minutes)
  - Add a controlled power-on step, agreed with the rig supervisor, so the door sensors, bumper and controller settings can be set when the procedure calls for them. (20 minutes)
  - Make the workbook count every setup check, and the heater voltage check before restart, in the hold-point status and final result, then test it with failed entries. (35 minutes)
  - Add a cool-down wait or temperature check before heater resistance is measured at inspections, so a warm heater is not wrongly judged. (10 minutes)
- **80 minutes** (counts). The test plan, calculations and rig settings are sound. But some setup steps conflict with the lockout rule or cannot be done without power, and the workbook can show a pass when setup checks have failed.
  - Reorder the setup steps so hands-on door work happens under lockout, and add a controlled power-on step for setting sensors, the bumper and the controller. (30 minutes)
  - Make the workbook count every setup check, such as serial number, ground strap, screws and strap slack, in the sign-off status and final result. (30 minutes)
  - Add a cool-down wait or temperature check before heater resistance is measured, so a warm heater is not wrongly judged. (10 minutes)
  - Make an out-of-range heater supply voltage stop the restart sign-off from showing PASS on the inspection sheets. (10 minutes)
- **80 minutes**. The test plan, cycle count, rig settings and calculations are sound. But some setup steps put hands on doors with air on or cannot be done with power off, and the workbook can show a pass despite failed setup checks.
  - Reorder the setup steps so sensors and controller are set with power safely on, and all hands-on door work, including seating gaskets, happens with the rig locked out. (30 minutes)
  - Make the workbook count every setup check, such as serial number, ground strap, screws and strap slack, plus heater voltage before restart, in its hold-point status and final result. (40 minutes)
  - Add a cooling wait and a room-temperature check before heater resistance is measured at inspections, so a warm heater is not judged wrongly. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The workbook ignores many setup checks, such as wrong serial number, missing ground strap, loose screws or bad strap slack. With these failed, it still shows PASS at the hold points and "CLAIM MET". They should count in the result. *(does not work)*
2. After the lockout is cleared and air is restored, the technician is sent back to the doors to seat gaskets and close them. The procedure's own safety section requires the rig to be locked out for such work. *(reasoning or advice)*
3. Door sensors and the bumper are to be set, and later the controller settings typed in, while power is still locked off. These steps cannot be done as written; a controlled power-on step is needed first. *(does not work)*
4. Heater resistance is judged pass or fail soon after the heaters are switched off at inspections. The product requirement says to measure at room temperature, but no cool-down time or temperature check is given. *(missing)*
5. An out-of-range heater supply voltage on an inspection sheet shows CHECK, but the restart hold point still reads PASS. The check should feed the hold-point status. *(does not work)*

Slips that would do no harm:

1. The final inspection is planned for Monday 16 November, but the last 75,000 cycles take over seven days after the 9 November inspection. On those dates it falls on 17 November at the earliest; the 25 November deadline still holds. *(fact or figure)*
2. The spare dial gauge for door sag ends at 0.500 in., exactly where the procedure sets the starting reading. It could not show a door dropping unless a different starting setting were given. *(reasoning or advice)*
3. The heater lead is checked for clearance only from closed to 90°. The drawing requires clearance at every opening angle, and the door opens to 105°. *(missing)*
4. The Limits sheet says every formula reads its limits from there, but several limits are typed directly into formulas. Changing the sheet would not change those checks. *(fact or figure)*
5. The Limits sheet gives Appendix A6 as the source of the heater current limits. The calculation is in Appendix A5. *(fact or figure)*
6. The workbook rounds the hold-open angle before judging it, so 93.005° passes a 93° limit. The procedure says values are compared before rounding. *(does not work)*

The verdict: The test length, rig settings, inspection points and main instrument choices are correct and well explained. But some steps conflict with the power and air lockout, and the workbook can declare success with failed setup checks, so both need correcting before signature.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every target, rig setting and instrument choice is correct and traced to its source, with short calculations that reviewers can check line by line. | Correct cycle target, strap pressure, instrument choices and failure rules, each traced to its source with calculations reviewers can check line by line. | Target count, strap pull, pressure, dates and instrument choices are all correct, sourced and worked out so the three reviewers can check them by hand. |
| What holds it back | Some setup steps conflict with the lockout rules, and the workbook can show PASS even when yes/no installation checks have failed. | Some setup steps conflict with the lockout rules or cannot be done with power off, and the workbook ignores several failed setup checks. | Some setup steps conflict with the lockout rules, and the workbook's hold points can show PASS when recorded setup checks have failed. |
| Why this grade | The hard parts are right: cycle count, strap pressure, dates, instruments and pass/fail limits. The lockout order and the ignored setup checks need fixing before signature, but these are short edits to unusually thorough work. | The central engineering is right, complete and easy to check, with a working data workbook. The lockout sequence and setup-check gaps need fixing before signature, but the reviewers can correct them quickly. Most professionals would deliver less. | The hard engineering is right and unusually complete, and the technician could largely work from it. Several lockout steps need reordering and the workbook misses failed setup checks, but reviewers could fix these quickly before signing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 35 minutes**. The test plan, calculations and settings are sound and thorough. But the technician follows the steps literally, and a few are unsafe or impossible as ordered, while the workbook can show a pass despite failed setup checks.
  - Add a second lockout after the air pressure is set, before the technician goes back inside the fence to seat the gaskets and close the doors. (10 minutes)
  - Reorder the door sensor and bumper setup so those checks happen with power and air safely on, with people clear whenever anything can move. (25 minutes)
  - Add the missing instruction to remove the bar blocking each door after the strap check at every rig service, before the rig restarts. (5 minutes)
  - State that heater resistance is measured at room temperature, and add a cooling wait or check that fits the inspection sequence. (15 minutes)
  - Make the workbook's sign-off status and final result count every setup check, so a "No", blank or out-of-limit entry cannot show as a pass; then retest. (40 minutes)
- **1 hour 35 minutes** (counts). The test plan, calculations, dates and door pass/fail sheets are sound. But the technician follows the steps literally, and a few are unsafe or cannot be done as ordered, while the workbook can approve a bad setup.
  - Add a step locking out air and power again after the pressure is set, before the technician goes inside the fence to seat the door gaskets. (5 minutes)
  - Add the missing instruction, in every rig service, to remove the bar blocking each door before the rig is restarted. (5 minutes)
  - Rework the sensor and bumper setup steps so they are checked with power and air safely available, instead of while everything is locked off. (30 minutes)
  - Make the workbook's setup sign-offs and final result respond to every setup check, so a "No" or out-of-limit entry no longer shows as a pass. (45 minutes)
  - State that heater resistance is measured at room temperature, and add a cooling time or move that reading later in each inspection. (10 minutes)
- **1 hour 45 minutes**. The test plan, calculations, dates and door pass/fail checks are sound. But followed as written, some steps put the technician at risk or cannot be done, and the workbook can approve a faulty setup.
  - Add a second lockout step after the air pressure is set, before the technician goes back inside the fence to seat the door gaskets. (10 minutes)
  - Spell out in the rig service steps that the bar blocking each door shut is removed, under lockout, before the rig restarts. (10 minutes)
  - Reorder the sensor and bumper setup so checks needing power or air happen when those are safely on, agreeing the method with the lab supervisor. (30 minutes)
  - Make the workbook's setup sign-offs and final result count every setup check, including damage, screws, ground strap, strap slack and setup cycles, then retest it. (45 minutes)
  - State that heater resistance is measured at room temperature, and add a cooling wait before that reading at each later inspection. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. After the air and panel power are switched back on to set pressure, no step locks them out again before the technician handles every door to seat its gasket. This breaks the procedure's own safety rule; a second lockout step is needed. *(missing)*
2. The rig service steps have the technician block each door shut with a padded bar but never say to remove it before restarting. Followed as written, the rig would pull on blocked doors. The removal step (9.2.8) should be included. *(missing)*
3. The workbook ignores many setup checks, including shipping damage, screws tightened, ground strap, strap slack and setup cycles. Answering "No" or entering an out-of-limit value still shows PASS at the sign-off points and can still show the test claim as met. *(does not work)*
4. The door position sensors and air-driven bumper are to be set and checked while the rig's power and air are still locked off. The sensors cannot respond and the bumper cannot move, so these steps cannot be done in the order written. *(does not work)*
5. The product requirement says heater resistance is measured at room temperature. The procedure never says so and gives no cooling time, although the heater has been running until shortly before each later inspection, so readings may be taken warm. *(missing)*

Slips that would do no harm:

1. The Limits sheet says every formula reads its limits from there. Many limits, such as strap pull, pressure, supply voltage and closer torque, are typed directly into formulas, so changing the Limits sheet would not change those checks. *(fact or figure)*
2. The Limits sheet gives Appendix A6 as the source of the heater current limits. The calculation is in Appendix A5; A6 is about the door closer. *(fact or figure)*
3. The procedure says calculated values are compared with limits before rounding. The workbook rounds first, so a hold-open angle of 93.004° passes a 93° limit. The practical effect is negligible. *(fact or figure)*

The verdict: The test plan is sound: cycle target, dates, rig settings and instruments all check out, with clear working. But several steps are unsafe or cannot be done as written, and the workbook can show PASS when setup checks have failed. Fix these before signing.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every target, rig setting, date and instrument is correctly worked out and traced to its source, so the reviewers can check the reasoning quickly. | Every rig setting, date and instrument choice is correct and traced to a short calculation that the three reviewers can check quickly. | The target count, strap pull, dates and rig settings are right, and each is traced to a calculation the reviewers can check. |
| What holds it back | A few setup and service steps are out of order or missing, including a second lockout before the technician handles the doors. | Some setup and service steps are out of order or missing, including a second lockout and removing the bar that blocks each door. | Some setup and service steps are out of order or missing, including a second lockout and removing the bar that blocks the door. |
| Why this grade | The central engineering is right and the procedure and workbook are unusually complete. The missed lockout, step-order slips and ignored setup checks need fixing, but they are short edits that the planned reviews should catch before signing. | The cycle target, schedule, force settings and instruments are right and well explained, and the workbook judges door readings. A few lockout and sequence gaps and ignored setup checks need correcting in review before the technician starts. | The engineering is sound, complete and easy to check, beyond what most would hand in. But a few hands-on steps skip a lockout or cannot be done in the order written, so reviewers must correct them before signing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Target count reworked: ln(0.1)/ln(0.9)=21.85, /6, square root ×300,000 = 572,551, rounded to 575,000. It is under the 2.5× limit. Correct.
- Cycle time (8.0 s, 11.5 s, 8.35 s average), 1,333.7 h and 65.4 days at 85% reworked. All Table 5-2 dates match, including the clock change on 1 Nov. Correct.
- The 1,503 h step-through and the 76% minimum running share were simulated and agree within about 1 h.
- Strap pull reworked: 10/cos35 = 12.21 lbf, ×1.25 = 15.26 lbf, giving 45 psi. The 90° and 93° cases, cylinder stroke and 20 lbf limit also check. Correct.
- Closing time with no friction integrated from inertia and closer torque: 1.41 s. Heater current range and the 0.75 A trip were reworked. Correct.
- Every instrument in Tables 6-1 and 6-2 checked against the lab list for asset number, range, accuracy and calibration date, and against the F-702-1 rules. Correct, with the D-09 exception declared.
- Table 8-1 settings checked against PRD 4.3 and the RDS-DC06 ranges. All settings are present and in range.
- Serials, stations, part, lot, limits D-01 to D-10 and named people checked against the inputs. Correct.
- Workbook filled with passing readings for all six doors at all seven inspections and recalculated: pass/fail, OFF TEST, the daily forecast and the failed-door logic work.
- Workbook filled with the setup Yes/No checks answered No, slack 3 in. and 400 setup cycles: H1 and H2 still show PASS and the Summary shows CLAIM MET.
- Procedure steps walked through in order for lockout state, the padded bar and the load cell. Sequence faults found in 8.4 and in 9.3.16 to 9.3.18.
- Word file rendered: 18 pages as stated. All three figures are legible and agree with the text.

Inspector 2:

- Target count recalculated: ln(0.1)/ln(0.9) = 21.85; L = 1.9085; 572,551 rounds up to 575,000. Agrees, and is under the 2.5-life cap.
- Cycle time 8.0 / 11.5 / 8.35 s, 1,333.7 h, 65.38 days at 85%, all Table 5-2 dates (including the 1 Nov clock change) and the 76% break-even: all agree within rounding to the hour.
- Appendix A3 step-through of the weekday-only plan re-run by hand: 1,503 h, 89%. Agrees.
- Strap pull: 12.21, 3.26, 10.46 and 11.32 lbf; x1.25 = 15.26 lbf; 45 psi. Agrees with the rig data sheet fit and measured table.
- Heater current 0.80 to 1.01 A, closer window 1.56 to 1.84 lbf, cylinder stroke and closing time (integrated to 1.41 s and 1.37 s): all agree.
- Instrument ranges, accuracies and calibration dates checked against the 14 AUG list and the F-702-1 rules: correct. The D-09 low-range exception is openly declared.
- Serials, stations, limits D-01 to D-10, duty profile and controller settings checked against the PRD, e-mail and rig data sheet: correct.
- Workbook filled with trial data and recalculated in LibreOffice: D-01, D-02, D-03, D-06, D-08 and D-09 judged correctly at and just outside the limits tried.
- Simulated a door failure logged mid-test: the door goes OFF TEST, the other doors continue, and the summary reads CLAIM NOT MET. Correct.
- Filled sheet 1 Setup with failing entries (No answers, strap slack 3 in., 400 setup cycles): holds H1 and H2 still read PASS and the summary reads CLAIM MET. Defect.
- Looked at the three procedure figures and all the supplied page images: legible and consistent with the text. The procedure is 18 pages, as the message says.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Target cycles 575,000 per door: n x m^2 = ln(0.10)/ln(0.90) = 21.85 door-lives; m = sqrt(21.85/6) = 1.909 times life with Weibull shape 2.0; 1.909 x 300,000 = 572,551, rounded up to the next 5,000. This is 1.92 lives, under Igor's 2.5 limit. 517,500 shopping and 57,500 stocking cycles.
   - The work **agrees**
2. Cycle time: shopping 1.5+1.0+4.0+1.5 = 8.0 s, stocking 2.0+3.0+5.0+1.5 = 11.5 s, average 8.35 s (about 7.19 cycles/min, 10,347/day at 100% running).
   - The work **agrees**
3. Duration: 575,000 x 8.35 s = 1,334 h = 55.6 days running, 65.4 calendar days at 85%. Started September 11, cycling ends about November 15, 2026, with final inspection about November 16-17, ahead of the November 25 rig date and December 3 review.
   - The work **agrees**
4. Strap pull and regulator: breakaway at closed governs, 10.0/cos 35 = 12.2 lbf (entering hold-open needs 6.0/cos 55 = 10.5 lbf). Times 1.25 = 15.3 lbf, so regulator 45 psi. Strap force stays under the 20 lbf handle limit if the regulator stop is at about 57 psi or lower.
   - The work **agrees**
5. Full inspections at 0, 30,000, 150,000, 300,000 and 575,000 cycles plus at least one between 300,000 and the end (for example 450,000). At 85% running these fall about September 14, September 28, October 15 and November 1 before the end. Rig service every 100,000 cycles.
   - The work **agrees**
6. Closing torque limit of 35 in-lbf at 5 degrees open is 35/27.5 = 1.27 lbf minimum at the handle (nominal as set 46.75 in-lbf, 1.70 lbf).
   - The work **agrees**
7. Force gauges in date and range through mid-November: VL-0118 (25 lbf) for opening force; VL-0114 (10 lbf) for hold-open release and closing torque (VL-0112, 5 lbf, also fits closing torque). VL-0113 falls due October 6, VL-0119 is on loan, and the 100 lbf gauge is too coarse for closing torque. Torque wrench VL-0207 falls due September 23, so it is good for installation only.
   - The work **agrees**
8. Heater: accept 121.6 to 134.4 ohm. Normal current is about 0.90 A (0.82 A at worst-case low voltage and high resistance), so the low-current trip sits below 0.82 A and clearly above zero, for example 0.7 A, with a 0.1 s delay.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
