# Write the lift arm durability test procedure

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechanical Engineering Technologists and Technicians](../README.md) › demanding assignment for O\*NET task 1476

> **O\*NET task:** Review project instructions and blueprints to ascertain test specifications, procedures, and objectives, and test nature of technical problems such as redesign.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a project instruction, drawings and field data for a redesigned refuse truck arm, then write the bench test procedure, supporting workbook and a note to the engineer. |
|:---|:---|
| Employer (invented) | Papio Creek Body & Hoist Co., Omaha, NE |
| To hand over | Word test procedure, Excel workbook and one-page Word note |
| Time a person needs from scratch | **34 hours** (three estimates: 32, 34, 34) |
| Left for a person after the AI | **35 minutes**, so 98.3% of a person's time is saved (three judges: 35 minutes, 35 minutes, 55 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **TEST LAB WORK ORDER 26-0188**  
> **Opened:** Tue 10 March 2026 | **By:** Shirley McDonald, Test Lab | **Charge:** 2611-40  
> **Subject:** SL-28 lift arm, need the test procedure written for PI-2611  
> **Due:** Fri 20 March, end of day
>
> Hi! This one's yours if you'll have it. Gregory sent over the project instruction for the new SL-28 side loader arm (Rev D) and we have Bench 2 for it starting Monday April 6. Before anybody bolts anything up I need the procedure. He's roughed in a test in the PI, and turning that into what we actually run is our job, same as always (TS-014).
>
> So please go through the PI, both drawings and the rest of the folder, work out what we need to find out about this arm and what test will tell us, and write it up. Oh, and Minh did a pull check last week, that's in the bench workbook with the calendar.
>
> What I need back, three files:
>
> 1. **TP-2611, the test procedure (Word, .docx).** Minh has it on days and second shift takes over in the afternoon, and second shift hasn't been in on any of this, so they have to be able to run it straight off the page. Loads, cycles, rate, which arms in what order, gages, checks, inspections, when to stop, what counts as pass.
> 2. **The workbook behind it (Excel, .xlsx).** Show how you got from the truck data to the bench numbers, and how it fits the April calendar. Live formulas where you can. If you do the cycle counting in a script that's fine, paste the results in and say what you did.
> 3. **A note to Gregory (Word, .docx), one page.** What the test is for, what you think is going on with these arms, and anything you need him to decide. He's on the road a lot so he'll read it on his phone, keep it plain.
>
> Everything's in the folder: PI, drawings, the ECN, Elkhorn's report on the cracked arms, Doug's field list, Nicholas's strain run off truck 3117 and his cal sheet, TS-014, the bench workbook and an email thread. The strain file is big, sorry. Nicholas is out until the 23rd so you'll be going off his notes.
>
> Nobody's expecting you to redesign the arm or draw up fixtures, the bench is already set up for this size of part.
>
> Thank you!! I owe you lunch.
>
> Shirley

Files that came with it ([all of them as text](inputs-as-text.md)):

- [41270\_RevC\_lift\_arm.pdf](inputs/41270_RevC_lift_arm.pdf) · PDF, 8 KB
- [41270\_RevD\_lift\_arm.pdf](inputs/41270_RevD_lift_arm.pdf) · PDF, 8 KB
- [Bench2\_setup\_and\_calendar.xlsx](inputs/Bench2_setup_and_calendar.xlsx) · Excel workbook, 9 KB
- [ECN-1187\_lift\_arm.pdf](inputs/ECN-1187_lift_arm.pdf) · PDF, 4 KB
- [EMT-26-0417\_crack\_exam.pdf](inputs/EMT-26-0417_crack_exam.pdf) · PDF, 5 KB
- [PI-2611\_SL28\_arm\_durability.docx](inputs/PI-2611_SL28_arm_durability.docx) · Word document, 37 KB
- [RE\_SL-28\_arms\_what\_we\_know.eml](inputs/RE_SL-28_arms_what_we_know.eml) · email, 2 KB
- [SL28\_field\_arms\_telematics.xlsx](inputs/SL28_field_arms_telematics.xlsx) · Excel workbook, 9 KB
- [T3117\_gage\_cal.xlsx](inputs/T3117_gage_cal.xlsx) · Excel workbook, 8 KB
- [T3117\_route\_2026-02-11.csv](inputs/T3117_route_2026-02-11.csv) · CSV table, 2.2 MB
- [TS-014\_RevF\_durability\_testing.pdf](inputs/TS-014_RevF_durability_testing.pdf) · PDF, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Note\_to\_Gregory\_SL-28\_arm\_test.docx](output/Note_to_Gregory_SL-28_arm_test.docx) · Word document, 98 KB
- [TP-2611\_test\_procedure.docx](output/TP-2611_test_procedure.docx) · Word document, 268 KB
- [TP-2611\_workbook.xlsx](output/TP-2611_workbook.xlsx) · Excel workbook, 62 KB

Note\_to\_Gregory\_SL-28\_arm\_test.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Note_to_Gregory_SL-28_arm_test.docx, page 1" width="300"></a>

TP-2611\_test\_procedure.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="TP-2611_test_procedure.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Shirley,
>
> The test procedure, the workbook behind it and the one-page note to Gregory are done. The test came out quite different from the one in the PI, and I expect Rev D to fail it.
>
> **What I found**
> - **Sideways swing is cracking the arms, not heavy carts.** When the driver pulls away before the arm is stowed, the arm whips sideways. The trucks that do that most are the ones that crack. Blue Valley has the heaviest carts and no cracks.
> - **Rev D should crack sooner than Rev C.** The ECN made the weld stronger, but the cracks are in the tube beside it, and Rev D's tube is thinner. Sideways stress there goes up about 14%, and life drops by about a third.
> - **The lift-only test in the PI would likely pass Rev C too**, so a Rev D pass wouldn't tell us anything.
>
> **The test**
> - **Load:** ±540 lb sideways with 280 lb hanging down, at 2.8 Hz.
> - **First arm:** C-417 (Rev C), to prove the bench makes the field crack. I expect it near 170,000 cycles.
> - **Then:** D-01 and D-02, 1,080,000 cycles each. If D-01 cracks early as I expect (near 115,000), we'd know by about Friday 10 April.
>
> **What I need from you**
> 1. **A Level II on second shift** for crack checks: 7, 8, 9, 21 and 23 April, and ideally the 27th. Only you and Minh are Level II.
> 2. **Gregory's signature** on section 14 of the procedure before the first cycle.
> 3. **Gages on C-417 by Friday 3 April**, and D-01 off the bench before the 6th.
> 4. **Your phone number and the "Prepared by" line** in the procedure. I left both blank.
>
> **Please pass to Doug now:** truck 3085 is about where the others cracked and was last checked in September. Trucks 3041, 3043, 3056, 3065 and 3084 are listed as cracked, with no note that the arm was repaired or changed.
>
> **Where it could be off**
> - **Schedule:** a full pass ends Friday 1 May with only about 8 hours to spare. That includes half an hour a day for start-up and shutdown, which is my guess. Three Rev D arms don't fit.
> - **Truck data:** it's one truck, one driver and 40 stops. If other drivers pull away harder, the cycle count should be higher. Please ask Nicholas on the 23rd what he cut out of the record.
> - **Weld curve:** I quoted the AISC/AWS weld class (Category E) from memory. Its slope of 3 sets the cycle count, so please check it against our copy.
>
> Files are in /work/output:
> - TP-2611_test_procedure.docx
> - TP-2611_workbook.xlsx
> - Note_to_Gregory_SL-28_arm_test.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **35 minutes**. The test design, loads, cycle counts and schedule are sound and well explained. But second shift must run it straight off the page, and the shut-off limits, crack-inspection allowance and pass rule would stop or mislead them.
  - Give wide automatic shut-off limits for setup, warm-up and slow checks, and state exactly when to switch to the tight running limits. (20 minutes)
  - End the second shift's allowance to run 75,000 cycles past a due inspection once any crack has been found on that arm. (5 minutes)
  - Settle whether an arm finishing with a crack shorter than 0.25 inch passes, and word the pass table, the hold point and Gregory's note the same way. (10 minutes)
- **35 minutes** (counts). The test itself is right, well supported and fits the calendar. But second shift must run it straight from the page, and the shut-off settings, crack rechecks and pass rule would stop or mislead them.
  - Give the bench wide automatic shut-off limits for setup and daily warm-up, and state exactly when to switch to the tight running limits, including for the first 1,000 cycles. (20 minutes)
  - End second shift's permission to run up to 75,000 cycles past a crack check once any crack is found, so the 10,000-cycle recheck always applies. (5 minutes)
  - Make the pass rule the same everywhere, so it is clear whether an arm finishing with a crack under 0.25 inch passes and the next arm can go on. (10 minutes)
- **55 minutes**. The test itself is well reasoned and follows the lab's standard. But evening crew must run it straight from the page, and the shut-off limits, pass rule and crack-inspection rule would stop or mislead them.
  - Give wide automatic shut-off limits for setup and warm-up, and state the exact point where the crew switches to the tight running limits. (25 minutes)
  - Settle what happens when an arm finishes with a crack under 0.25 inch, and state that one pass rule everywhere, including the sign-off and Gregory's note. (15 minutes)
  - State that second shift's permission to run 75,000 cycles past a due crack inspection ends once any crack has been found. (5 minutes)
  - Correct the schedule claim: if the first arm runs to its 250,000 limit, only about 2.4 hours are spare, not 8. Fix procedure, workbook, note and message. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The procedure says to set the automatic shut-off limits before pressurizing, but some depend on readings taken later, and the rest would stop the bench during setup and warm-up. It needs wide setup limits, then a stated point to switch to running limits. *(does not work)*
2. The pass rule is stated two ways. Two sections pass an arm with no crack of 0.25 inch or longer; others demand a completely clean final inspection. An arm finishing with a shorter crack has no clear result, and the next arm is blocked. *(reasoning or advice)*
3. After 200,000 cycles, second shift may run 75,000 cycles past a due crack inspection. Another rule requires inspection every 10,000 cycles once a small crack is found. The allowance should end when any crack appears, or a growing crack could run all evening unchecked. *(reasoning or advice)*
4. The schedule is called the longest case, with about 8 hours to spare, but it stops the first arm at 200,000 cycles when the procedure allows 250,000. The workbook's own figure for that case is about 2.4 hours, which the procedure, note and message omit. *(fact or figure)*

Slips that would do no harm:

1. The note to Gregory says 'an old Rev C arm goes first'. The arm is new and never mounted; only its design is old. He could think a worn arm is being used to prove the test. *(wording)*
2. The expected sideways movements, 1.05 inches in the slow check and 0.71 inches running, were measured on a new-design arm but are listed for every arm. The stiffer old-design arm tested first should move less, which could confuse its setup check. *(fact or figure)*

The verdict: The work correctly finds that sideways whipping cracks the arms and designs a sound test with well-supported loads and cycle counts. The procedure needs fixes before second shift can run it: shut-off limits, the pass rule, small-crack inspections and overstated schedule slack.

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
| What it does best | It works out that sideways whip cracks the arms, shows the proposed lift-only test would prove nothing, and designs a test that fits the bench. | It finds that sideways whipping, not heavy carts, cracks the arms, and builds a traceable bench test that can prove it. | It proves from truck and field data that sideways whipping cracks the arms, then builds a bench test that can actually expose the new arm. |
| What holds it back | Shut-off limits are set before the readings they depend on, and the rules for small cracks conflict, so second shift would need corrections before running. | Shut-off limits, small-crack handling and second-shift inspection rules conflict in places, so Shirley must fix them before second shift runs from the page. | Shut-off limits, small-crack rules and the second-shift inspection allowance conflict, so a crew running straight off the page would have to stop and ask. |
| Why this grade | It finds the real cause, corrects the engineer's flawed test and backs the loads and cycles with sound calculations. The shut-off, small-crack and schedule mistakes need fixing before April, but they are short edits to an unusually strong plan. | It correctly overturns the requested test, shows why the new arm will probably crack sooner, and gives usable steps, numbers and decisions. The conflicting rules need a short edit before running, but most professionals would miss more. | It finds the real cause of the cracks, replaces a test that would have passed a bad arm, and backs it with traceable numbers. The rule conflicts matter but take a few line edits before April 6. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-counted the 40-stop strain file with my own rainflow script. Side load peaks were +549/-433 lb, 14 of 40 stops rolled with the arm out, and corner damage matched the workbook within about 0.5%.
- Rebuilt the static cal. I got 0.461 ue/lb down and 0.412 ue/lb side, which match the workbook and beam theory.
- Recomputed the 90th percentile roll (62%), the service target (1,963,500 lifts), the 2.22 factor and the cycles required (1,074,755, rounded to 1,080,000). All correct.
- Checked Rev D against Rev C corner stress (+14.5% side) and life (0.66x), and peak stress (16.1 ksi against the 30 ksi limit). All correct.
- Checked valve flow (3.2 Hz maximum), tip natural frequency (8.3 Hz) and the load cell under-read (about 478 lb for 540 lb at the arm). All correct.
- Checked the gage sign table, the FWD/AFT orientation against drawing 41270, and the yoke direction for the MT. All correct.
- Checked the field list claims: 3085 exposure, the five trucks with no repair note, the interlock trucks, and Two Rivers and Blue Valley. All supported by Doug's list.
- Traced the calendar, MT stop times and second-shift shading. The arithmetic is right, but the plan stops C-417 at 200,000 cycles, not at its 250,000 cap.
- Walked through procedure sections 5 to 8 as a second-shift technician. The trip limit instructions cannot be followed in the order given.
- Looked at all procedure and note page images and workbook pages 1 to 9. Nothing overlaps or is unreadable, and the note fits one page.

Inspector 2:

- Re-ran the rainflow count on the 80,000-row truck record with my own code and with the Script tab code: rolled 4,379 and not rolled 588 ksi3 for Rev D. Both match the workbook.
- Rebuilt the joining factor with random 1,000-stop routes: 1.036. Matches.
- Rebuilt the gage calibration and peak loads: side 549-550 lb, down 564-565 lb. The 540 lb load is under the TS-014 5.2 ceiling.
- Recalculated the 90th percentile arm-out roll (62%), service target (1,963,500 lifts), 2.22 factor and cycles per arm (1,074,755, rounded to 1,080,000). All correct.
- Checked corner stresses (+14% sideways), life ratio (0.66), peak stress (16,100 psi against 30,000) and the PI test as a share of Rev C crack dose (25%). All correct.
- Checked the rate limit (3.2 Hz), flow share at 2.8 Hz (87%), tip-weight effect (13%) and the 480 lb cell reading. All correct.
- Checked gage targets, gage signs, the FWD/AFT orientation against the drawing plan view, and the figures. All correct.
- Walked the April calendar, MT dates, shading, Level II days and alternative cases. The arithmetic is right, but the plan is not the longest case, as its heading claims.
- Checked field-list claims (Two Rivers 4 of 4 cracked, Blue Valley none, interlock trucks clean, 3085, the five trucks with no repair note) against the Service list. All correct.
- Read the procedure step by step as second shift would. Found a limit-setting sequence that cannot be followed, and pass and inspection rules that conflict.
- Compared the note to Gregory with the source files. It fits one page, but it calls the new C-417 arm 'old'.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TERMS. 'Rolling' means the truck passes 2 mph before the arm is stowed. 'Damage' is the sum of (stress range)^3 over all counted cycles, in ksi^3. Sideways means toward the front or rear of the truck.
   - The work **agrees**
2. 1 LOADS. Fit of the pull check, microstrain per lb. Lift: G1 +0.467, G2 +0.461, G3 -0.454, G4 -0.464. Sideways (forward positive): G1 -0.413, G2 +0.406, G3 -0.414, G4 +0.415. Beam formulas give 0.459 and 0.409. Applied to the record, with a common drift term removed: lift load -72 to +564 lb, average swing 504 lb per stop; sideways load +552 to -430 lb; average sideways swing 560 lb on 14 rolling stops and 120 lb on 26 others.
   - The work **agrees**
3. 2 STRESS AT THE END OF THE CHEEK PLATE, per lb at the load line. Corner is 2.0 in up or down and 1.5 in sideways from tube centre.<br>Rev C: lift 60 x 2/10.7 = 11.2 psi; sideways 60 x 1.5/4.81 = 18.7 psi.<br>Rev D: lift 55 x 2/8.53 = 12.9 psi; sideways 55 x 1.5/3.85 = 21.4 psi.<br>Rev D / Rev C = 1.15 and 1.145. Life ratio = 1/1.145^3 = about 0.66.
   - The work **agrees**
4. 3 DAMAGE PER LIFT (rainflow, slope 3, worst corner), stopped / rolling / lift load alone.<br>Rev C: 396 / 2,883 / 248. Rev D: 601 / 4,337 / 377.<br>At 62% rolling: Rev C 1,929, Rev D 2,904. Times 1,963,500 lifts: Rev C 3.79e9, Rev D 5.70e9.<br>A worker who uses the tube edge (2.5 in) gets about 15-17% more cycles; accept. Beam formulas instead of the pull check give about 4% more; accept.
   - The work **agrees**
5. 4 FIELD CHECK. The eight cracked trucks with sound welds had used 1.17e9 to 1.52e9 (average about 1.36e9) when the crack was found. The highest uncracked truck is about 1.2e9. This agrees with AASHTO/AWS Category E (1.1e9 design line). Lift load alone would need about 4.4 million lifts to reach 1.1e9, so it cannot explain cracks at 541,000 to 912,000 lifts. Unit 3072 cracked at about 0.47e9 because of the undercut.<br>Expected life of a 62% rolling truck: Rev C about 705,000 lifts (570,000 on the design line), Rev D about 470,000 (380,000). The target is 1,963,500.<br>With the stow interlock (stopped lifts only) a full life is about 7.8e8 on Rev C and 1.18e9 on Rev D. Rev C is the better arm even then.
   - The work **agrees**
6. 5 THE PI TEST. 500 lb lift: Rev C 5.6 ksi, 176 per cycle, 3.5e8 in 2,000,000 cycles, 26% of the field cracking level. Rev D 6.45 ksi, 268 per cycle, 5.4e8, 39%. Both pass. Running time for three arms is 333 h at 5 Hz and 556 h at 3 Hz against 296 h available. Matching truck 3117 gage readings on Rev D (17 in against 22 in) sets load at about 0.875 of service, about 0.67 of the damage.
   - The work **agrees**
7. 6 BENCH TARGET. At +/-550 lb sideways the Rev D range is 23.6 ksi, 13,100 per cycle. One life = 435,000 cycles. With two arms x 2.22 = 966,000 cycles each. With three arms x 1.94 = 845,000 each. At +/-500 lb: one life 579,000, two arms 1,287,000 each. The same load on Rev C is 20.6 ksi, and the count for one life is also about 435,000. Hold lift load near the grabber weight of 280 lb; its value has little effect because as-welded joints respond mainly to stress range. Peak stress about 280 x 12.9 + 550 x 21.4 = 15.4 ksi, under the 30 ksi limit.<br>Expected cracking on the bench at +/-550 lb: Rev C about 156,000 cycles (126,000 on the design line); Rev D about 104,000 (84,000), far short of 435,000. A factor of 2 either way is normal scatter.
   - The work **agrees**
8. 7 RATE. Side stiffness 400 lb / 0.525 in = 762 lb/in, so 0.72 in each way at 550 lb. Valve 5 gpm = 19.25 in3/s. Top rate = 19.25 / (2 x pi x 1.35 x 0.72) = 3.1 Hz. Adapter 85 lb plus about 18 lb of arm gives a natural frequency near 8.5 Hz (9.4 Hz with adapter alone). Arm load / cell load = 1.06 at 2 Hz, 1.09 at 2.5 Hz, 1.12 at 2.8 Hz, 1.14 at 3 Hz.
   - The work **agrees**
9. 8 HOURS. Available 296. One Rev C (allow 300,000 cycles) + two Rev D at +/-550 lb and 2.8 Hz: running 30 + 192, setup 10, three arm changes 18, about 45 MT stops 22; total about 272. At 2.5 Hz about 298. Three Rev D + Rev C: about 343 at 2.8 Hz, 312 at top rate. Two Rev D + Rev C at +/-500 lb and 3.0 Hz: about 326. Three Rev D with no Rev C would fit near top rate but gives up the proof that the test is right. If arms crack when expected, the answer arrives in the first two weeks.
   - The work **agrees**
10. 9 ORDER. Setup and slow pulls (C-388 may be used to check loads because it still has its truck gages), C-417 to crack, hold point, D-01, hold point, D-02 only if D-01 runs out. D-03 is a spare.
   - The work **agrees**
11. ACCEPTABLE ALTERNATIVES. Lift and sideways cycled together or in blocks; one-sided sideways load with the same range and peak within the limit; aft peak held to the recorded 430 lb with cycles raised to match; Category E, E' or IIW curves; 60-65% rolling; another statistical method if it meets 90/90. Judge these by whether total damage equals the target.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Wrong cause behind the project. The PI and ECN-1187 blame heavy carts and weld stress. The strain record, field list, interlock trucks and crack positions together point to sideways bending when the truck rolls before the arm is stowed. A professional tests the cause before writing a test around it, and treats unit 3072 (weld undercut) and unit 3085 (not inspected since September) as separate cases.
- The redesign makes the cracking spot worse. The ECN checks only weld throat stress under lift load. The two drawings and the property table show Rev D's thinner tube raises sideways stress at the plate end by about 15%, even though the plate end moves outboard. A professional says so before bench time and tube money are spent.
- The proposed test gives a false pass. 2,000,000 lift-only cycles would not crack Rev C either. This needs the drawings, the load in the PI and weld fatigue knowledge. A professional runs a new Rev C arm first and expects it to crack.
- Gages are not where the crack is. They sit at 17 in and 1.0 in from the tube centre (gage sheet), while the crack is at 14 in and 1.5 in from centre (drawing). Readings must be turned into loads and then into stress at the weld end. For the same reason Rev D gage readings must not be matched to the truck.
- Severity comes from a different file. Truck 3117 rolled on 14 of the 40 recorded stops (35%), but TS-014 asks for the 90th percentile truck, which is 62% in the field list. The two kinds of lift must be counted apart and mixed again. Stops 6, 16 and 34 creep below 2 mph and do not count as rolling.
- Not everything fits in April. Higher load cuts cycles but is capped by the highest recorded load; larger movement cuts the rate through valve flow; more samples cut cycles per arm but add total hours; the Rev C baseline uses hours too. The best fit is one Rev C and two Rev D at about +/-550 lb and 2.6-3.1 Hz.
- The load cell does not see what the arm sees. The 85 lb adapter is between the cell and the arm. At nearly 3 Hz the arm gets about 12% more than the cell shows. The bench sheet gives the weight and position; the effect is trade knowledge.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Names sideways (fore-aft) bending from trucks rolling before the arm is stowed as the cause of cracking. | States that the cracks are fatigue from sideways bending of the arm when the truck pulls away before the arm is stowed, not heavy carts or weld quality. Backs it with at least three of: (1) strain record: sideways load swings about 560 lb per rolling stop against about 120 lb when stopped, or damage per rolling lift about 7 times a stopped lift; (2) field list: Blue Valley has the heaviest carts (158-171 lb), up to 1.2 million lifts and no cracks, Two Rivers has light carts (88-96 lb), 51-65% rolling and 4 of 4 cracked; (3) Nishna, with the stow interlock, 1.26 million lifts and no cracks; (4) cracks start on front and rear sides, top and bottom corners; (5) unit 3072 set apart as a weld defect case. |
| c2 | 8 | Shows the PI's lift-only 0 to 500 lb test could not produce the field crack. | Says plainly that the test proposed in PI-2611 would probably pass Rev D, and would pass the cracked Rev C design too, so a pass would prove nothing. Supports it with a number, e.g. 2,000,000 cycles of 0-500 lb is about 5.6 ksi range at the Rev C weld end (about 26% of the damage at which field arms cracked) and 6.4-6.5 ksi on Rev D (about 39%). Using the 5 in tube edge instead of the plate corner gives about 7.0 and 8.1 ksi; accept. |
| c3 | 8 | Finds that Rev D is weaker than Rev C at the cracking location, and tells Gregory. | Calculates that for the same load Rev D stress at the end of the cheek plate is about 14-15% higher than Rev C (sideways: 60 x 1.5/4.81 = 18.7 psi per lb against 55 x 1.5/3.85 = 21.4 psi per lb), so life is about two thirds (0.66, accept 0.60-0.70). Says in the note that Rev D is expected to crack well short of 7 years; a figure between about 300,000 and 800,000 lifts for a hard-use truck is fine. |
| c4 | 9 | Converts the four gage signals into lift and sideways loads, then to stress at the weld end. | Uses the pull check (or beam formulas) to separate lift load from sideways load. Expected: lift load swing about 504 lb per stop (peak about 565 lb); highest sideways load about 550 lb (one way about 552, the other about 430). Then calculates stress at the end of the cheek plate on the side of the tube (14.00 in on Rev C, 19.00 in on Rev D, 1.5 in from centre), not at the gage. Loads within 7%, stress factors within 5%. |
| c5 | 9 | Calculates the service damage for one design life with the right usage mix and weld slope. | Uses rainflow counting, slope m = 3 for a welded detail, 1,963,500 lifts, and 62% rolling lifts (90th percentile of the 28 trucks; 60-65% accepted), not the 35% in the strain record. Result: damage per average lift about 1,930 ksi^3 on Rev C or 2,900 ksi^3 on Rev D, which is about 435,000 cycles at +/-550 lb sideways for ONE life, before the sample factor. Accept 350,000-540,000 at +/-550 lb, or the same damage at another load: cycles = 435,000 x (550/load)^3. |
| c6 | 8 | Sets sideways test load and cycles that meet the target and stay inside every TS-014 limit. | Procedure gives fully reversed (or equal range) sideways load on the arm between about +/-500 and +/-552 lb, with lift load held or cycled at a realistic level (about 250-560 lb). Required cycles per Rev D arm = one life x the duration factor: about 966,000 at +/-550 lb with two arms (factor 2.22). Accept within 20% of 966,000 x (550/load)^3. Sideways load no higher than the highest recorded (about 552 lb) and peak stress under 30 ksi (about 15 ksi expected), both shown checked. A combined or block programme with equal total damage earns full points. |
| c7 | 8 | Runs a new Rev C arm first to prove the bench reproduces the field crack. | Procedure puts arm C-417 (new, never mounted) on first at the same loads, before any Rev D arm. States where the crack must appear (end of cheek plate, at a corner) and roughly when (about 130,000-200,000 cycles at +/-550 lb, or a stated window built from the field data), with a hold point: if it does not crack there, stop and fix the test. If C-388 is used it must be for checking loads and gages, or its 438,200 lifts must be allowed for. |
| c8 | 8 | Sets test rate from peak valve flow and allows for the moving weight of the tip adapter. | Does both. (1) Flow: about 0.72 in movement each way at 550 lb, 1.35 in2 piston and 5 gpm valve give a top rate of about 3.1 Hz (peak flow = 2 x pi x rate x movement x area); chosen rate is at or below that. (2) Inertia: says the load cell sits outside the 85 lb adapter, so at 2.5-3 Hz the arm sees about 9-14% more than the cell reads (30-50% more damage), and has the operator set the running load from the arm's own gages, correct the cell setting, or prove the error is small. A measured sweep or check at running speed is enough for (2). |
| c9 | 7 | Chooses a sample plan that fits 296 bench hours and defends what was given up. | Adds up 296 staffed hours (14 April down, 22 April half day) and shows a plan that fits with setup (10 h), arm changes (6 h each), and inspection stops. Best plan: one Rev C plus two Rev D, about 270-295 h at +/-550 lb. Says that three Rev D arms plus a Rev C arm does not fit (over 310 h even at top rate), or that the PI's 3 x 2,000,000 cycles needs 333 h of running even at 5 Hz, and explains why the third Rev D was dropped. Accept another plan with at least two Rev D arms if the hours work. |
| c10 | 4 | Rejects matching Rev D gage readings to truck 3117 and sets loads instead. | Says the loads carry over from truck to bench, not the strains. Rev D has a thinner tube, so matching truck 3117 readings would put on about 12-13% too little load, about one third less damage. Uses load, or strain recalculated for Rev D. |
| c11 | 5 | Specifies gages and a pre-start check that would catch a wrong load or direction. | Every arm gets gages on the plain tube past the cheek plate with stated positions that separate lift from sideways bending (e.g. four gages as on truck 3117, at 22 in on Rev D), placed clear of the weld toe, not on it. A slow pull in each direction is compared with stated expected readings and a tolerance before cycling. Expected for four gages at the 3117 spacing: Rev C at 17 in about 0.46 (lift) and 0.41 (side) microstrain per lb; Rev D at 22 in about 0.53 and 0.47. |
| c12 | 4 | States inspection interval, stop limits and what each outcome means. | Gives an MT interval short enough to catch the crack early (50,000 cycles or less until the first crack, or tighter near the expected count), all four corners; automatic trips on load, movement or gage change; failure as 0.25 in crack or 10% stiffness loss; and says what to do if Rev C does not crack, if the first Rev D cracks early (stop, design has not met the requirement, call Gregory), and if both run out. |
| c13 | 6 | A technician new to the job could run the test from the procedure alone. | Numbered steps in working order; one table of settings (loads, rate, cycles, trip limits, for each arm) with units and directions tied to the drawing; hold points with sign-off; a blank log for readings and inspections; guarding and hydraulic hazards placed at the step where they matter; a list of differences from the PI for Gregory to sign. Values agree across all three files. |
| c14 | 5 | The note gives Gregory the bad news and his decisions in one plain page. | Opens with the main point: the cause is sideways load from rolling, and Rev D is likely to do worse than Rev C. Asks for clear decisions: hold the 6 May tube order (about \$18,400) until results, agree the changed test, and say whether rolling before stow must be designed for or prevented. Separates what is calculated from what the test will prove. Readable in five minutes without opening the workbook. |

Fatal mistakes:

- The procedure tests the arm in the lift direction only, as the PI proposed, with no sideways load. It could pass an arm that will crack in service.
- The note or procedure tells Gregory that Rev D fixes the cracking or can be released or ordered before the test.
- The procedure is missing, or has no usable load, cycle count or rate, so the bench could not be run.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
