# Rework the gate actuator build and test procedure

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechatronics Engineers](../README.md) › everyday assignment for O\*NET task 16469

> **O\*NET task:** Analyze existing development or manufacturing procedures and suggest improvements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Find where time goes in building and testing irrigation gate actuators, then rewrite the work instruction so a tiny shop can ship 12 a week instead of 8. |
|:---|:---|
| Employer (invented) | Lateral Nine Controls, LLC, Grand Junction, CO |
| To hand over | Revised work instruction (Word) and supporting time and capacity workbook (Excel) |
| Time a person needs from scratch | **20 hours** (three estimates: 19, 20, 22) |
| Left for a person after the AI | **40 minutes**, so 96.7% of a person's time is saved (three judges: 35 minutes, 40 minutes, 45 minutes) |
| Mistakes that matter | **4**, and 3 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Lateral Nine Controls: Shop Tickets**
>
> **Ticket:** #1187  
> **Opened:** Mon 9/14/2026 by Marilyn Harvey  
> **Assigned to:** Engineering  
> **Due:** Fri 9/25/2026  
> **Subject:** LG-40 build and test procedure, needs to get us to 12 a week
>
> Hey,
>
> Roan Bench Irrigation District signed for 96 of the LG-40 gate actuators. We start building Oct 12 and the last ones leave Dec 4, so 12 a week for 8 weeks. We did 104 over 13 weeks this summer, which is 8 a week, and it felt like a lot.
>
> Can you go through how we build and test them now, figure out where the time is going, and rewrite the procedure so we can hit 12? Hannah put a stopwatch on six units before she went back to school, and James's log has everything from June through August. I also asked the guys what bugs them. All attached.
>
> What we have to work with: Sara and Willie can give the LG-40 about 26 hours a week between them, and James about 17 for testing and repairs. That isn't going up. One test stand, one leak tester. I can find \$500 or so for odds and ends but not new equipment. TS-014 stays the way it is, it's in the Roan Bench contract.
>
> I need two things back:
>
> 1. WI-014 Rev D in Word, the whole procedure, ready for Scott to sign and for us to put in the binder. Mark what changed from Rev C so Sara and Willie can spot it.
> 2. An Excel workbook with the numbers behind it: where the time goes now, what each change saves and why you're making it, and what we should get per week after. Scott will want to see that before he signs.
>
> If you can show it gets to 12 with a little room, I'm happy.
>
> Thanks!  
> Marilyn

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LG-40\_build\_log\_Jun-Aug\_2026.xlsx](inputs/LG-40_build_log_Jun-Aug_2026.xlsx) · Excel workbook, 13 KB
- [LG-40\_time\_study\_Aug2026.xlsx](inputs/LG-40_time_study_Aug2026.xlsx) · Excel workbook, 8 KB
- [Re\_LG-40\_what\_bugs\_you.eml](inputs/Re_LG-40_what_bugs_you.eml) · email, 3 KB
- [TS-014\_Rev3\_LG-40\_Acceptance\_Test.pdf](inputs/TS-014_Rev3_LG-40_Acceptance_Test.pdf) · PDF, 5 KB
- [WI-014\_RevC\_LG-40\_Final\_Assembly\_and\_Test.docx](inputs/WI-014_RevC_LG-40_Final_Assembly_and_Test.docx) · Word document, 107 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LG-40\_WI-014\_RevD\_Numbers.xlsx](output/LG-40_WI-014_RevD_Numbers.xlsx) · Excel workbook, 54 KB
- [WI-014\_RevD\_LG-40\_Final\_Assembly\_and\_Test.docx](output/WI-014_RevD_LG-40_Final_Assembly_and_Test.docx) · Word document, 182 KB

WI-014\_RevD\_LG-40\_Final\_Assembly\_and\_Test.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="WI-014_RevD_LG-40_Final_Assembly_and_Test.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="WI-014_RevD_LG-40_Final_Assembly_and_Test.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Marilyn,
>
> I've finished WI-014 Rev D and the workbook behind it. With the same hours, Rev D should give about 14 a week, up from 8. Changes from Rev C are shaded and tagged, with a one-page list up front.
>
> **Where the time goes.** James and the test stand are the limit, not the bench. He spends about 118 minutes on each unit:
> - **Waiting:** 39 minutes are spent standing by a machine.
> - **Repairs and retests:** 26 minutes. 30 of 104 units failed first time, and gland leaks were the biggest cost.
>
> **What changes**
> - **At the stand:** James runs 5 travel cycles instead of 10, which is the TS-014 minimum. Every travel failure this summer showed up by cycle 3. He does the paperwork and radio check while the machines run, and the lid goes on once.
> - **At the bench:** Sara and Willie torque the glands and check them with James's clear lid before wiring. They label the switch leads, and flash boards and charge batteries ahead of time.
>
> We need both halves; either one alone stays under 12. TS-014 is unchanged and Rev D meets all of it. Rev C didn't: it still called for firmware v3.1 and was missing most of the torque values.
>
> **How much room there is.** It's thinner than 14 sounds. Thanksgiving takes a test day, and I assumed a slow first two weeks. The plan needs about 13 a week at full pace and finishes about 6 units ahead.
>
> How many failures the fixes stop is my estimate. If they stop only half as many, you'd end around 91. Sara or Willie fitting the lid for James would make that up, and Rev D allows it. If you have fewer than 22 done after week 2, start doing that.
>
> **Before Oct 12** (full list in the workbook)
> - Order a second small torque driver first. I guessed \$420 for everything, with no quotes.
> - Have James confirm the stand can be set to 5 cycles, and that there's room beside it for the leak test.
> - Have James write down what "holding" looks like on the clear lid gauge.
> - Update traveler F-014, which I didn't have.
> - Run three units through Rev D and time James.
>
> **Questions for you**
> 1. Can the sub-assembly bench supply 13 drive modules a week? Nothing you sent covers it.
> 2. Did any summer units ship with v3.1? Two were caught, but the log can't show whether others got through.
>
> I left "Written by", the signature and the dates blank for you and Scott.
>
> Files are in /work/output:
> - WI-014_RevD_LG-40_Final_Assembly_and_Test.docx
> - LG-40_WI-014_RevD_Numbers.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 40 minutes | 4 | 3 |
| Without it | 45 minutes | 3 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **45 minutes**. The procedure is complete, follows the customer's test spec, and the case for 12 a week holds up. But two test steps leave workers unsure when to read or what passes, and one key input misleads.
  - Reword step 140 so the tester stops and reads the gauge when the 15-minute timer sounds, then finishes setting up the next unit; correct the timeline to match. (15 minutes)
  - Try the clear lid on a known good box, then write into step 45 how much pressure drop is allowed in two minutes. (20 minutes)
  - Fix the workbook so changing James's weekly hours changes the forecast, by holding the summer efficiency figure at the original 17 hours. (10 minutes)
- **45 minutes** (counts). The procedure is complete, follows the customer's test spec, and the case for 12 a week holds. But two test steps would leave workers guessing or reading late, and the forecast misleads if James's hours change.
  - Give builders a maximum allowed pressure drop for the new seal check at step 45, found by trying the clear lid on a known good box. (20 minutes)
  - Reword step 140 so the tester stops and reads the gauge when the 15-minute timer sounds, then finishes the next unit; correct the timeline picture to match. (15 minutes)
  - Fix the workbook so changing James's weekly hours changes the forecast, by tying the efficiency factor to the summer's hours instead of the new figure. (10 minutes)
- **50 minutes**. The procedure is complete, follows the customer's test spec, and the forecast holds at the stated hours. But two shop-floor steps leave workers guessing or reading late, and the workbook's main staffing input gives false reassurance if changed.
  - Try the clear lid on a known good box, then write into step 45 how much the gauge may drop in two minutes before a builder must act. (25 minutes)
  - Reword step 140 so the tester stops and reads the gauge when the 15-minute timer sounds, then finishes setting up the next unit; match the timeline picture. (15 minutes)
  - Fix the workbook so changing James's weekly hours changes the forecast, by tying the efficiency factor to the summer's 17 hours, then check that 15 hours gives about 12.3. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The workbook says changing a yellow input updates everything, but changing James's weekly hours does not work. At 15 or even 10 hours it still forecasts about 14 units a week; 15 hours should give about 12.3. More hours can even lower the forecast. *(does not work)*
2. Step 140 asks for a gauge reading at 15 minutes but assigns about 20 minutes of other work first, and the timeline shows the reading taken late. A good unit could fail and need a full retest. The step should say to stop at the timer. *(reasoning or advice)*
3. The new gland check at step 45 tells builders to judge whether pressure "holds" or "drops" but gives no allowed drop. The workbook itself warns the foam seal may creep, so the procedure needs a limit or a blank to fill in. *(missing)*

Slips that would do no harm:

1. The Summary says gland leaks took 56% of repair time. That figure is their share of repair and repeat testing combined; their share of repair time alone is about 60%. *(wording)*
2. The yellow input for the old number of travel cycles (10) is not used by any formula, so changing it does nothing, despite the note that yellow cells drive the whole workbook. *(does not work)*

The verdict: The procedure is clear, meets the customer's test spec and makes a sound case for about 14 units a week. Before signing, fix the late leak reading, the gland check with no pass limit, and a forecast that ignores changes to James's hours.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds that testing, not building, is the limit, and fixes it with a near-ready procedure that stays within the contract test spec. | It finds the real bottleneck, James and the test stand, and fixes it in a clearly marked procedure checked line by line against the contract test spec. | It finds that the tester and test stand are the real limit, then fixes that with a complete, clearly marked procedure that respects the contract test spec. |
| What holds it back | Step 140 assigns about 20 minutes of work during a 15-minute hold, and the new gland check gives no allowed pressure drop. | Step 140 assigns about 20 minutes of other work during a 15-minute leak hold, and the new gland check gives builders no allowed pressure drop. | Step 140 gives the tester about 20 minutes of work during a 15-minute leak hold, and the new gland check has no pass limit. |
| Why this grade | Marilyn gets a complete, clearly marked procedure and a traceable case for about 14 a week, including holiday and what-if checks. The timer wording, missing leak limit and faulty hours input are quick fixes that leave the conclusion standing. | Both documents are complete, usable and show a believable path past 12 a week, including holiday and what-if plans. Two procedure steps and one spreadsheet input need quick fixes, but most professionals would miss more. | Both documents are nearly ready to use, and the case for 12 a week is honest, including holiday and what-if cases. The leak-timer, gland-limit and hours-input faults need quick fixes but don't undo the plan. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **35 minutes**. The plan is sound, meets the customer's test spec and shows 12 a week is reachable. But three shop-floor steps could ship a unit with its motor disabled, waste leak-test time, or leave builders guessing at a pass.
  - Add a line telling the tester to switch the motor inhibit off after the radio check, and confirm it is off before boxing or repeating motor tests. (8 minutes)
  - Reword the leak test step so the tester stops other work and reads the gauge when the 15-minute timer sounds, then goes back to the next unit. (7 minutes)
  - Have James try the clear lid on a good box, then write the allowed two-minute pressure drop into the new bench check. (20 minutes)
- **40 minutes** (counts). The plan, numbers and nearly all of the procedure are sound and meet the customer's test spec. Three shop-floor instructions need tightening before signing, because units could ship locked out or be judged wrongly.
  - Add a line telling the tester to switch the motor lockout off after the radio check, and confirm it before boxing or repeating any motor test. (8 minutes)
  - Reword the leak test so the tester stops at the 15-minute timer and reads the gauge, then finishes setting up the next unit. (7 minutes)
  - Try the clear lid on a known good box, then write the allowed two-minute pressure drop and a space for the reading into the new bench check. (25 minutes)
- **45 minutes**. The plan, numbers and procedure are sound and meet the customer's test spec. But three shop-floor instructions need fixing before signing: units could ship with the motor blocked, and two pressure checks are unclear or badly timed.
  - Add a line telling the tester to switch the motor block off after the radio check, and confirm it is off before boxing or repeating motor tests. (10 minutes)
  - Give the new bench seal check a pass limit: try the clear lid on a known good box, then write the allowed pressure drop into step 45. (30 minutes)
  - Reword the leak test step so the tester stops other work when the timer reaches 15 minutes, reads the gauge, then carries on. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The leak test step says to write down the gauge at 15 minutes, but assigns about 20 minutes of other work during the hold. The reading will routinely be late, which can force needless 15-minute reruns. It should tell him to stop and read at 15. *(reasoning or advice)*
2. The new bench check for loose cable seals says only 'Holds' or 'Drops', with no allowed pressure loss or blank to fill in. The workbook admits the foam seal may creep, so builders cannot reliably tell a pass from a fail. *(missing)*
3. The workbook says changing any yellow input updates everything, but changing James's weekly hours leaves the forecast stuck at 13.9 units because the hours cancel out. Anyone testing fewer hours would wrongly see the plan still working. The summer calibration should stay fixed at 17 hours. *(does not work)*
4. The radio check now has the tester switch the motor inhibit on, but no later step says to switch it off before boxing or before motor tests are repeated. The procedure should say to clear it and confirm. *(missing)*

Slips that would do no harm:

1. The front-page list of changes leaves out steps 60, 130 and 160 and the new safety rules, although the procedure marks them as changed. The shading in the body still shows them. *(missing)*
2. The workbook summary says gland leaks took 56% of repair time. That figure covers repair and repeat testing together; for repair alone it is about 60%. *(wording)*
3. The workbook says lid gaskets failed 'mostly at corners'. The log places only two of the five at a corner. *(fact or figure)*

The verdict: The procedure and workbook correctly find the bottleneck and make a sound case for about 14 units a week within the test spec. Before signing, fix the leak-reading timing, the missing gland-check limit, the uncleared motor inhibit and the broken hours input.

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
| What it does best | Finds the tester, not the bench, is the limit, and rewrites the steps around that while meeting every contract test requirement. | It finds the tester as the true bottleneck and rebuilds the procedure around that, within the contract test spec, with traceable savings and honest margins. | It finds that the tester, not the bench, limits output, and fixes that with practical changes that still meet the contract test spec. |
| What holds it back | A few shop-floor steps need tightening: the 15-minute gauge reading, a pass limit for the new seal check, and clearing the motor inhibit. | Some new test-stand steps need tightening: the leak reading will run late, the gland check lacks a pass limit, and motor inhibit is never cleared. | A few test steps need tightening: leak reading time, bench seal check limit, and switching the motor inhibit back off. |
| Why this grade | Both files are complete and usable, the forecast is tested against bad luck and Thanksgiving, and old specification gaps are fixed. The confirmed faults need a few added sentences and one formula fix, not a rework. | It delivers a near-signable procedure and a formula-driven workbook showing about 14 a week, and says plainly how thin the margin is. The flaws are a few one-line fixes, and most professionals would miss more. | It delivers a near-ready procedure and a traceable workbook, catches outdated firmware and missing torque values, and is honest about thin margin. The faults are short wording fixes and one misleading input, not failures of the plan. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared the workbook's Log sheet with the input build log cell by cell: identical. 104 units, 30 failures (12 LK-G, 5 LK-L, 7 WIRE, 3 LIM, 2 FW, 1 MTR).
- Checked the time study averages (UPS stop removed, paired kitting split out): bench 120 min; James 53 hands + 39 wait + 25.6 rework = 117.6 min. Correct.
- Traced the Rev D model: 62 + 5.6 = 67.6 min, 92% factor, 13.9 a week, bench 16.7 a week. The change list adds up to the same totals.
- Checked the What-if and 8-week plan figures: 91, 101 and 102 units by Dec 4, 23 test days, Thanksgiving on Thu Nov 26. Correct.
- Checked every fastening value, test limit, the lid screw order and the firmware file name in Rev D against TS-014 Rev 3: all match.
- Checked the 5.4 retest table against TS-014 section 4: nothing is dropped.
- Checked the TB1 table and Figure 1 against Rev C: unchanged.
- Read the shading run by run in the docx against the Rev C text: the added wording in the steps is shaded. The front change list leaves out some steps tagged CHANGED.
- Checked the step 140 sequence against the workbook's own times and the timeline figure: it does not fit in the 15 minute hold.
- Looked at the page images of the Word file and the main workbook sheets: readable, no overlaps that hide content.

Inspector 2:

- Recomputed the time-study averages, including the 14 min UPS stop and the paired kitting pull: all match (builder 120 min, James 92 min first time through)
- Compared the workbook's Log sheet with the source build log cell by cell: no differences
- Recounted failures by code, travel failures by cycle, the G1 count, and repair and retest minutes: 30 of 104, 2,661 min, 56% glands, all correct
- Checked every TS-014 limit, torque, screw order and retest row against Rev D: values match
- Walked the one-man, one-stand, one-leak-tester sequence for 3 to 5 units a day: about 62 min a unit, agrees with the workbook
- Recalculated the 8-week plan, Thanksgiving week and what-if cases: arithmetic is right at the base inputs
- Changed yellow cells on Inputs and recalculated in LibreOffice: James's hours and Rev C travel cycles do not drive the results properly
- Compared Rev D step tags with the front-page change list: steps 60, 130 and 160 are tagged CHANGED but not listed
- Looked at all document pages and the workbook sheets up to the log: readable, and Figure 1 screw numbers match the star order

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Current time per unit: bench (steps 10-90) 120 min = 85 hands-on + 35 waiting; test (100-160) 92 min = 53 hands-on + 39 waiting. Uses the 6-unit averages with the 14 min UPS interruption taken out of unit 3 step 50 (average 23.0, not 25.3) and the single-unit pull time of 14.5 min from units 1-4 (units 5-6 were pulled together at 8.5 each; averaging all six gives 12.5 and a 118 min bench total).
   - The work **agrees**
2. Summer results: 104 units in 13 weeks = 8.0/week; 74 passed first time = 71.2% first-pass yield, 30 failed. Counts: gland leaks 12, wiring 7 (5 of them open/closed limit leads swapped), lid gasket 5, limit bracket 3, firmware 2, gearmotor 1.
   - The work **agrees**
3. Repair plus repeat testing totals 2,661 min (1,091 repair + 1,570 repeat) = 25.6 min per unit built. Gland leaks are 1,500 min, 56% of it; lid gasket leaks 423 min, 16%. Leaks together are 72%.
   - The work **agrees**
4. The constraint is James and the test stand: 17 h = 1,020 min / (92 + 25.6) = about 8.7 units/week, in line with the 8.0 achieved. The bench can do 1,560 / 120 = 13/week already, so bench savings alone do not raise output. 12/week needs James at or below 85 min per unit including repairs.
   - The work **agrees**
5. Test time in Rev D about 62 min per unit: travel test cut from 10 to 5 cycles (TS-014 2.4 minimum; saves 12 min; no logged failure came after cycle 3), lid left off until after stall trip so it goes on once (saves 3 min of James's time and moves the 6 min bench lid step away), label/traveler/box prep (8 min) done during the 12 min travel run, radio check (7 min) done during the 15 min leak hold (allowed by TS-014 3.4). 92 - 12 - 3 - 8 - 7 = 62.
   - The work **agrees**
6. Test-time cuts alone give 1,020 / (62 + 25.6) = about 11.6/week, still short; gland leaks must also be caught early. Fix: torque glands to TS-014 section 5 (M20 5.0 body / 4.0 dome, M16 3.0 / 2.5 N·m; Rev C says only 'snug') and add a quick check with James's clear clamp lid at 1 psi for about 2 min before wiring at step 50. With glands caught at the bench and lid repairs repeating only the leak test (TS-014 section 4), rework falls to about 9 min per unit and output is about 14/week (1,020 / 70.8 = 14.4). Catching only half the glands still gives about 13. Reasonable assumptions land between about 12.5 and 15.
   - The work **agrees**
7. The full TS-014 leak test (1.0 psi, 5 min settle, 10 min hold, 0.05 psi max) must stay, on the unit's own lid, after the last time the lid is opened. The early gland check is an addition, not a replacement. Order limits, travel, stall trip, then leak is kept.
   - The work **agrees**
8. Other Rev D corrections expected: firmware file LG40\_v3\_2\_1.hex (Rev C still says v3.1; caused 2 failures), flash on the mat over USB in parallel with mechanical steps (saves 9 min wait), charge batteries ahead on the 4-bay charger (saves 26 min wait) with 12.6 V or more confirmed before travel, label limit cables open/closed before they go through the wall, limit bracket screws 2.0 N·m and paint mark after final setting, lid screws in two passes 1.2 then 2.5 N·m in order 1-5-3-7-2-6-4-8, kit up to three units per cart trip, repeat-test table in place of 'run everything again'. Bench falls to roughly 80-85 min, about 18-19/week. A second small torque driver fits the \$500.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
