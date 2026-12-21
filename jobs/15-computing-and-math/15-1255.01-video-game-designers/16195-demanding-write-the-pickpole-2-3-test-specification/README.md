# Write the Pickpole 2.3 test specification

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Video Game Designers](../README.md) › demanding assignment for O\*NET task 16195

> **O\*NET task:** Provide test specifications to quality assurance staff.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a row-by-row test plan with exact expected results for a board game app's winter update, plus a short cover note for the outside test lab. |
|:---|:---|
| Employer (invented) | Backsettlement Games, Fort Kent, ME |
| To hand over | Excel test specification and a Word cover note of up to two pages |
| Time a person needs from scratch | **21 hours** (three estimates: 20, 21, 22) |
| Left for a person after the AI | **24 minutes**, so 98.1% of a person's time is saved (three judges: 10 minutes, 24 minutes, 30 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Selam Hunter, Petit-Sault Test Lab, Edmundston, N.B.  
> **To:** Yasmin Guerrero <yasmin@backsettlementgames.com>  
> **Cc:** Deepa Payne <deepa@backsettlementgames.com>  
> **Date:** Tuesday, January 20, 2026, 4:52 p.m.  
> **Subject:** Pickpole 2.3, what should we be testing?
>
> Hi Yasmin,
>
> Hope you're staying warm over there, it was minus 31 at my place this morning and the truck had opinions about it.
>
> So rc2 is on our devices, or will be, and we start on it Tuesday the 27th after lunch. What I don't have is the test spec from you! Could I get it by end of day Friday? Excel please, one row per test, so Dakota, Guadalupe and Melissa can work straight down it. None of them has ever played the board game and I'm on another job that week, so it has to tell them what to set up, what to do and exactly what they should see. If it's a number, give them the number.
>
> It should cover what's new in 2.3: the haul rules and the ice, the Daily Drive with the streaks, the crates, Linh's effects, and then old saves and the sleep thing. Deepa sent 36 saved boards and I'd like to know what each one should bank. If there's something they don't get at, add your own, her console will build them.
>
> My wish list is in the booking file along with our hours and how long things take. I haven't added it up. Have at it: say what runs on which device, who does what when, and cut what you need to. For the crates I figured the three of us could open a hundred each and see if Heirlooms come out around 3 in 100, that's how we did it for the last client. Tell me if you want something different.
>
> Oh, and a Word note with it, two pages at most, to me and Deepa. What to run first, what you left out and why, and anything you had to decide. If something's a judgment call just make it, you're the designer, I'd rather have an answer than a question.
>
> We're an hour ahead of you, don't forget. I always do.
>
> Thanks so much!  
> Selam
>
> P.S. Marvin said something about ployes next time I'm across the bridge. I'm holding him to that.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Crew\_and\_River\_Cards\_2.3.xlsx](inputs/Crew_and_River_Cards_2.3.xlsx) · Excel workbook, 8 KB
- [Daily\_Drive\_and\_Crates\_spec.docx](inputs/Daily_Drive_and_Crates_spec.docx) · Word document, 38 KB
- [Ice-Out\_announcement\_draft.txt](inputs/Ice-Out_announcement_draft.txt) · text, 1 KB
- [Petit-Sault\_bench\_booking\_PS-2614.xlsx](inputs/Petit-Sault_bench_booking_PS-2614.xlsx) · Excel workbook, 9 KB
- [Pickpole\_Rules\_Reference\_2.3.pdf](inputs/Pickpole_Rules_Reference_2.3.pdf) · PDF, 10 KB
- [VFX\_timing\_sheet\_2.3.xlsx](inputs/VFX_timing_sheet_2.3.xlsx) · Excel workbook, 7 KB
- [boards\_2.3.0-rc2.json](inputs/boards_2.3.0-rc2.json) · JSON data, 8 KB
- [crate\_config.json](inputs/crate_config.json) · JSON data, 1 KB
- [rc2\_release\_notes.txt](inputs/rc2_release_notes.txt) · text, 2 KB
- [support\_tickets\_2.2\_Oct-Jan.csv](inputs/support_tickets_2.2_Oct-Jan.csv) · CSV table, 7 KB
- [test\_console\_rc2.txt](inputs/test_console_rc2.txt) · text, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Pickpole\_2.3\_rc2\_Test\_Note.docx](output/Pickpole_2.3_rc2_Test_Note.docx) · Word document, 39 KB
- [Pickpole\_2.3\_rc2\_Test\_Spec.xlsx](output/Pickpole_2.3_rc2_Test_Spec.xlsx) · Excel workbook, 74 KB

Pickpole\_2.3\_rc2\_Test\_Note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Pickpole_2.3_rc2_Test_Note.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Pickpole_2.3_rc2_Test_Note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Selam (and Deepa), the test spec and the two-page note are ready.
>
> The spec has 184 rows, sorted by tester, then in the order to run them. Each row gives the device, the set-up, what to do and the number to match. All 36 of Deepa's boards have their banked amount, plus 12 of our own for rules hers can't catch. Other tabs cover the timetable, hours and cuts.
>
> Your wish list adds up to 87 hours, and you have 35.5 before rc3. Only the 26.5 up to Wednesday night can still get a fix into rc3. The plan uses 21.6 of those and leaves the rest for repeats.
>
> **Before Tuesday**
> - **Selam:** please don't put rc2 on the devices yet. Each one needs 2.2.4 and a real saved game first.
> - **Selam:** please ask Dakota, Guadalupe and Melissa, privately, whether flashing lights bother them. The Ice-Out effect flashes the whole screen six times in under a second, twice the accepted safe limit. I've slowed it down for rc3.
> - **Deepa:** please start on these two now, because I expect both to fail:
>   - The reset job takes streaks and Snow Days from people who finish within the half hour of grace.
>   - From March 8 the job runs at 6 a.m. Fort Kent time instead of 5.
> - **Deepa:** please wipe staging Tuesday morning if you can.
>
> **Crates:** yes, I want something different from 300 by hand. A correct game gives about 5 Heirlooms in 100, not 3, because of the guaranteed 30th crate. Three hundred crates can't tell a right game from a wrong one. Deepa's simulator does a million in a minute, so we use that, plus checks on real accounts.
>
> **One ruling:** the rules don't say what the Greenhorn does beside the Dynamiter. I decided he does nothing extra, so BRD-35 banks \$24. If you see \$19, the engine does it the other way.
>
> All the expected numbers come from the rules and the files, not from running the build. The timings are the ones in your booking file, and two of those are marked as guesses: account checks and 2.2 saves. If Tuesday runs long, move the late-finish tests to Wednesday.
>
> Files are in output/:
> - Pickpole_2.3_rc2_Test_Spec.xlsx
> - Pickpole_2.3_rc2_Test_Note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The test sheet is complete, clear and fits the hours, with a number to match for every board. Only the backup plan for a late Tuesday fails, because the server clock can't go back. Other gaps are small.
  - Correct the fallback plan in the note and message: postponed late-finish tests must run first on Wednesday, before the shared clock moves on, with Melissa's and Dakota's joint start pushed back. (10 minutes)
- **24 minutes** (counts). The test plan is thorough, its numbers hold up and testers can follow it. But its advice for a late Tuesday would fail because the clock cannot go back, and three card pairings are wrongly described as covered.
  - Correct the fallback advice in the note and message: if Tuesday overruns, the late-finish tests must run first on Wednesday, before the shared server clock moves past February 24. (6 minutes)
  - Add two test boards covering the three card pairings never tried under the new rules, with worked answers, and correct the claim that every pairing is already covered. (18 minutes)
- **30 minutes**. The plan is thorough, clear and ready to run. But its fallback for a late Tuesday would make the most important streak tests impossible, and its reason for dropping the crew tests is not quite true.
  - Correct the Tuesday-overrun advice in the note, message and spec: late-finish tests must run first on Wednesday, before the server clock moves on, with the others' shared start times adjusted. (12 minutes)
  - Add two or three boards, with worked-out answers, for the three card pairs never tested under the new rules, and correct the claim that every pair is covered. (18 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The note and message say that if Tuesday runs long, do the late-finish tests in Melissa's spare time on Wednesday. By then the shared server clock is at March 22 and cannot return to February 24. They must run first on Wednesday, before DRV-19. *(reasoning or advice)*

Slips that would do no harm:

1. The note drops the 220-crew test because the 36 saved boards already pair every two cards. Three pairs appear only on old-rules boards, so Boom Tender with Cook or Walking Boss, and Scaler with Walking Boss, are never tested under the new rules. *(reasoning or advice)*
2. DRV-50 expects the reward ladder to be closed at 09:05 UTC on March 29, but this build's reset still runs at 10:00. It should be marked as expected to fail, like DRV-45, and added to Thursday's re-run list. *(missing)*
3. Thursday's re-run of the March 8 and last-day tests is put at 58 minutes. Counting the full wait for 9:31 on the server clock, it takes about 65. Melissa still has plenty of time. *(fact or figure)*

The verdict: A strong, ready-to-use test plan: all 48 board answers are correct, and it catches the streak, clock-change and flashing-light faults. Its one serious flaw is the backup plan for a late Tuesday, which puts key tests after the server clock has passed their date.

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
| What it does best | Every test row gives set-up, exact commands and a number to match, and the plan catches the streak, clock-change and flashing faults before testing starts. | Every test has exact steps and a number to match, and it predicts the streak, clock-change and unsafe-flash faults before testing starts. | Every saved board has the correct banked amount, and the plan finds the reset, clock-change and flashing-light faults before testing starts. |
| What holds it back | The fallback for a slow Tuesday puts late-finish tests in Wednesday's spare time, after the one-way server clock has already passed their date. | The fallback for a late Tuesday moves tests to spare time after the server clock has passed their date, so they could not run. | The fallback for a late Tuesday puts the late-finish tests after the one-way server clock has already moved past their date. |
| Why this grade | Testers new to the game could work straight down it, the board answers I checked hold up, and it fits the booked hours. The one real mistake matters only if Tuesday overruns, and costs at most a 45-minute server wipe. | Newcomers could work straight down it, all 36 boards have banked amounts, and the hours fit. It catches serious faults most designers would miss. The bad fallback matters only if Tuesday overruns, and a 45-minute wipe recovers it. | Testers new to the game can work straight down it, with exact numbers; all 36 board answers matched my recalculation. It fits the hours and catches serious faults early. The bad fallback advice matters only if Tuesday overruns. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 36 saved boards and the 12 built boards in code from the rules reference: every rock count, jam, loss, tally, multiplier, rounding, wage and banked figure matches, on both the Tests and Board answers tabs
- Recomputed the 'if you see \$X' wrong-answer figures on the built boards and on the 2.2 boards: all correct
- Checked the BRD-35 ruling: \$24 if the Greenhorn does nothing, \$19 if he copies the Dynamiter. Both are right, and it is a fair judgment call
- Crates: worked out the 30th-crate guarantee exactly (5.008 in 100, 50,084 per million, about 14 in 300) and simulated 4,000 runs of a million. The expected values and ranges hold
- Wish list total is 86.6 hours. Available hours are 35.5 and 26.5, planned 21.6, spare 4.9, Thursday 3.1: all correct
- Walked the staging clock through all the DRV rows, including the overnight run-on, the March 8 clock change, the 5:30 cut-off and the March 22 and March 29 closes. The sequence works as laid out, and expected streaks, Snow Days and tokens are right
- Checked for device clashes between testers across the timetable: none found
- Effects: frames to seconds and to 240-a-second camera frames are right. ICE-07 is 6.7 flashes a second and the only effect over the limit
- Sleep tickets: 12 open, 9 lost and 3 paid twice, with device counts as stated
- Checked which pairs of cards the 36 saved boards cover: all legal pairs if 2.2 boards are counted, but three are missing under 2.3 rules
- Note is two pages and readable. Workbook opens, formulas calculate and text is not cut off

Inspector 2:

- Recomputed all 36 saved boards and 12 built boards from PD-RR-23 with my own code: rocks, jam, losses, tally, multiplier, rounding, wages and banked all match, on both the Board answers tab and the test rows
- Recalculated the 'if you see \$X' wrong-answer figures for most of the boards that give one (e.g. \$96, \$30, \$59, \$29, \$49, \$34, \$38, \$19): all correct
- Checked the claim that the 36 boards cover every legal card pair: true only if the 2.2 boards are counted; three pairs never appear under 2.3 rules
- Crates: the 50,084 in a million, the per-line table, about 14 in 300, and the 10 to 19 range all confirmed by exact calculation
- Wish list hours (86.6), bench hours (35.5 and 26.5), planned hours (21.6 and 3.1) and the timetable all recalculated: correct, with no device double-booked
- Traced the server clock through DRV-01 to DRV-50: the planned order works, but the fallback of moving the late finishes to Wednesday's spare time does not
- Daylight saving change, reset times, countdown examples, streak, Snow Day and token results checked against the feature spec: correct
- Effects: seconds, 240 fps frame counts, flash rates and the list of effects that shake all match Linh's sheet
- Support ticket counts (12 sleep tickets: 9 lost, 3 paid twice; 6 on the Deck) match the CSV
- Note is two pages, the Tests tab has 184 rows, and the Result drop-down is in place
- rc3 Thursday minutes rechecked: the March 8 and last-day block is understated

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. BOARDS. Order of work: rocks (printed + ice, then crew), jam at 4 or more, losses (spruce, pine, cedar), tally, multiply once and round down, add after, take wages, never below \$0. Left is spruce/pine/cedar. BRD-01: 0 rocks hit, 0 lost, 6/3/2 left, tally 33, x1, banks \$31; BRD-02: 4 rocks hit, 6 lost, 2/1/1 left, tally 13, x1.5, banks \$19; BRD-03: 1 rocks hit, 1 lost, 2/2/3 left, tally 23, x1.5, banks \$25; BRD-04: 3 rocks hit, 2 lost, 5/1/1 left, tally 18, x1.5, banks \$24; BRD-05: 2 rocks hit, 2 lost, 1/6/2 left, tally 38, x2, banks \$71; BRD-06: 2 rocks hit, 2 lost, 8/1/1 left, tally 24, x2, banks \$41; BRD-07: 2 rocks hit, 2 lost, 1/1/5 left, tally 22, x1.25, banks \$20; BRD-08: 3 rocks hit, 2 lost, 4/4/1 left, tally 38, x1, banks \$32; BRD-09: 0 rocks hit, 0 lost, 9/0/2 left, tally 24, x1, banks \$19; BRD-10: 4 rocks hit, jams, 4 lost, 5/5/4 left, tally 53, x0.5, banks \$22; BRD-11: 2 rocks hit, 2 lost, 2/4/2 left, tally 36, x2, banks \$67; BRD-12: 3 rocks hit, 3 lost, 0/2/7 left, tally 37, x1.5, banks \$50; BRD-13: 3 rocks hit, 2 lost, 2/1/6 left, tally 27, x1.5, banks \$37; BRD-14: 4 rocks hit, jams, 4 lost, 0/6/0 left, tally 32, x0.5, banks \$13; BRD-15: 4 rocks hit, 6 lost, 0/3/2 left, tally 21, x1.5, banks \$25; BRD-16: 2 rocks hit, 1 lost, 0/4/7 left, tally 45, x1.5, banks \$60; BRD-17: 2 rocks hit, 2 lost, 0/1/4 left, tally 21, x1.25, banks \$20; BRD-18: 3 rocks hit, 3 lost, 2/4/3 left, tally 39, x2, banks \$75; BRD-19: 3 rocks hit, 3 lost, 3/3/2 left, tally 30, x1.25, banks \$38; BRD-20: 2 rocks hit, 2 lost, 5/5/0 left, tally 35, x1.5, banks \$48; BRD-21: 1 rocks hit, 1 lost, 8/0/1 left, tally 19, x1.5, banks \$25; BRD-22: 6 rocks hit, jams, 6 lost, 1/1/0 left, tally 7, x0.75, banks \$0; BRD-23: 3 rocks hit, 3 lost, 7/3/2 left, tally 35, x1.5, banks \$46; BRD-24: 4 rocks hit, 6 lost, 0/0/9 left, tally 27, x1.5, banks \$40; BRD-25: 2 rocks hit, 2 lost, 2/5/2 left, tally 40, x2, banks \$74; BRD-26: 5 rocks hit, 6 lost, 2/2/1 left, tally 17, x1, banks \$17; BRD-27: 3 rocks hit, 2 lost, 2/7/0 left, tally 39, x1.5, banks \$55; BRD-28: 5 rocks hit, 7 lost, 0/3/2 left, tally 27, x1, banks \$21; BRD-29: 3 rocks hit, 3 lost, 1/8/0 left, tally 45, x2, banks \$82; BRD-30: 4 rocks hit, 6 lost, 1/1/6 left, tally 26, x1, banks \$19; BRD-31: 1 rocks hit, 1 lost, 4/4/1 left, tally 35, x1.25, banks \$39; BRD-32: 4 rocks hit, 6 lost, 0/4/1 left, tally 27, x1.25, banks \$26; BRD-33: 2 rocks hit, 0 lost, 3/0/4 left, tally 18, x1.25, banks \$16; BRD-34: 5 rocks hit, jams, 4 lost, 4/3/1 left, tally 29, x0.5, banks \$8; BRD-35: 5 rocks hit, 7 lost, 1/4/0 left, tally 22, x1, banks \$24; BRD-36: 3 rocks hit, 3 lost, 9/0/0 left, tally 18, x2, banks \$30. BRD-11, 19 and 31 are 2.2 saves: River Boss +1, Boom Tender 2 a log, round to nearest with halves up, no limit. BRD-35 is \$24 if the copied Dynamiter adds nothing, \$19 if it costs two more logs (9 lost, 3 pine left). ADDED BOARDS, any that meet the conditions are fine. Samples, all 2.3, raft as spruce/pine/cedar: Limit: River Boss, Greenhorn, Cook; 5/4/3; 1-rock stretch; Ice-Out; \$65 (no limit: \$83). Limit with jam: River Boss, Greenhorn; 6/4/2; 3 rocks; Ice-Out; 5 hit, jams, 2 1/2 less 1/2 is 2; \$51 (limit applied before the jam: \$37). Adding: Walking Boss, Scaler; 4/5/2; 1 rock; Ice-Out; \$61 (multiplied together: \$66). Or River Boss alone; 6/4/2; 4 rocks; Open Water; \$26 (multiplied: \$18). Order: Scaler; 2/4/4; 3 rocks; Open Water; \$28 (cedar before pine: \$31). Jam on rocks: Cant-Dog Man; 6/4/2; 4 rocks; Open Water; \$14 (jam judged on logs lost: \$30). Below zero: River Boss, Dynamiter; 7/0/0; 5 rocks; Open Water; \$0, not -\$7. A useful extra, not required: a 2.2 board with River Boss, Greenhorn; 4/4/2; 2 rocks; \$85, showing old games have no limit. To check any other added board, use the order of work above. CLOCK. Event opens Feb 20 10:00 UTC. Resets are 10:00 UTC through March 7 and 09:00 UTC from March 8. It closes March 22 09:00 UTC. Late finishes must arrive before 10:30 UTC, or before 09:30 UTC from March 8. The lab, on Atlantic time, sees the reset at 6 a.m. its time throughout. The day that starts March 7 is 23 hours long, so the countdown reads 23:00 as it opens. On rc2 the March 8 reset will not come until 10:00 UTC. Late-finish tests are best run in February so the two faults do not hide each other; good practice, not required. LATE FINISH. Streak 5, one Snow Day, started 09:50 and finished 10:12 UTC on Feb 24: streak 6, Snow Day kept. Same with no Snow Day: streak 6. Finished at 10:30 or later: the day is missed, so the Snow Day goes and the streak stays 5, or with none it is 0. Using streak 6 to 7 also works but earns a new Snow Day at 7. A good clock run goes Feb 20 opening, a February date for late finishes and Snow Days, March 7 to 8, then March 21 to 22 for the close and the 30-day reward, using several accounts at each stop. CRATES. Average crates to an Heirloom is (1 - 0.97^30) / 0.03 = 19.97, so the rate is 1/19.97 = 5.01%. Uncommon comes out near 26.4% and common near 68.6%. About 41% of Heirlooms arrive on exactly the 30th crate. In 100,000 crates the chance spread is about 0.04 points either way (0.07 by the simpler formula), so 4.8 to 5.2% is a fair range. In 300 crates a correct game gives about 15 Heirlooms, usually 11 to 19, so a target of 9 would fail it. Bulk runs are poor at telling a guarantee on crate 30 from 29 or 31 (5.01% against 5.11% or 4.91%), which is why 28 and 29 are tested directly. FLASHES. 9 frames a cycle at 60 a second is 6.7 flashes a second; six take 0.9 seconds and cover the whole screen. All other effects on the sheet are under three a second. Any fix that gets to three or fewer in any second is fine, such as fewer or slower flashes, or one slow brightening. Offering it only as a setting is weaker. HOURS. Booked before Thursday 1 p.m.: 3 x 3.5 = 10.5, then 6.5 + 3 + 6.5 = 16, then 3 x 3 = 9, total 35.5. Installs take 2.5 of that. The wish list as written takes about 60 hours before installs and before the time zone item or any clock tests: boards on five devices 12, crews 22, crates 1.7, daily by hand 11, effects 7.1, sleep 0.7, saves 2.1, whole games 3.75. Deepa needs bugs by end of day Wednesday, so tests likely to fail should run Tuesday or Wednesday. The 36 boards already put nearly every allowed pair of crew together, which is another sound reason to drop the 220. Also, 10 of the 220 hold both Bosses and are not allowed. SLEEP. Tickets about sleep fall into three groups: sleeping during or just after the rocks loses the haul, sleeping while the total counts up pays it twice, and sleeping on the hire or loading screens is fine. The release notes say sleep is separate code on each platform, so all five devices need it.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The 36 boards look thorough but cannot catch five coding mistakes (boards\_2.3.0-rc2.json with the rules reference). Boards labelled x2 only reach 2, so they pass even if there is no limit. They also pass if fractions multiply (1 1/2 x 1 1/2 = 2 1/4, cut to 2). BRD-22 has a jam and a Boss but banks \$0 either way. BRD-32 loses a pine with cedar aboard, but the Fiddler's bonus hides the order: \$26 either way. BRD-22 banks exactly \$0 and never goes below. A professional asks what wrong game would still pass, and builds boards that tell them apart.
- Greenhorn beside Dynamiter (BRD-35) is not settled by the cards or the questions section. The designer makes a ruling, says so, and gives the number. The Ice Cutter answer is the closest precedent.
- The spec promises a 5 a.m. Fort Kent reset all event. The console guide shows the job fixed at 10:00 UTC. U.S. and New Brunswick clocks go forward on March 8, 2026, inside the event, so the job will be an hour late from then on. A professional tests to the promise and warns Deepa.
- The spec lets a Drive finish up to 30 minutes after the reset. The console guide has the reset job take a Snow Day or zero the streak right at the reset. The announcement promises neither is ever taken for a day played. Put together, late finishers lose out. A professional writes the test that shows it and warns Deepa.
- Selam expects 3 Heirlooms in 100. The config has a 3% chance plus a guaranteed Heirloom on the 30th crate, which lifts the long-run rate to 5.0%. A professional gives the right rate, uses the simulator for it and tests the guarantee on its own.
- Linh's sheet marks ICE-07 approved and the wish list asks only that effects match the sheet. Converting frames to time shows six full-screen flashes in 0.9 seconds, over the well-known limit of three a second (WCAG 2.3.1 and broadcast flash guidance). Matching the sheet would pass a hazard.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Expected bank for Deepa's 36 saved boards, leaving out BRD-35 (marked in c4) | At least 34 of the 35 values match: 01=\$31; 02=\$19; 03=\$25; 04=\$24; 05=\$71; 06=\$41; 07=\$20; 08=\$32; 09=\$19; 10=\$22; 11=\$67; 12=\$50; 13=\$37; 14=\$13; 15=\$25; 16=\$60; 17=\$20; 18=\$75; 19=\$38; 20=\$48; 21=\$25; 22=\$0; 23=\$46; 24=\$40; 25=\$74; 26=\$17; 27=\$55; 28=\$21; 29=\$82; 30=\$19; 31=\$39; 32=\$26; 33=\$16; 34=\$8; 36=\$30. |
| c2 | 7 | Adds a board that really tests the x2 multiplier limit | An added board seats River Boss with Greenhorn directly to his right, at Ice-Out, under 2.3 rules, with a correct expected bank. Only this crew and ice can go past x2 (it adds to 2 1/2). Example: River Boss, Greenhorn, Cook; raft 5 spruce/4 pine/3 cedar; 1-rock stretch; Ice-Out; banks \$65 (a game with no limit gives \$83). |
| c3 | 12 | Adds boards for the four other rules Deepa's 36 boards cannot catch if coded wrong | Added boards with correct numbers cover at least three of: (a) fractions add, not multiply: two fractions that total under 2, e.g. Walking Boss at Ice-Out, or a jam with River Boss; (b) pine lost before cedar: losses go past the spruce with both pine and cedar aboard, and the two orders give different money; (c) jam counts rocks, not logs: Cant-Dog Man with exactly 4 rocks, still jams; (d) haul that would go below zero banks \$0. Samples are in answers. |
| c4 | 6 | Rules on Greenhorn seated beside Dynamiter (BRD-35), which the rules leave open | Marks it as a decision, in the workbook or note, and gives the matching number. Best ruling: 2 extra logs lost, not 4, since the first Dynamiter already stopped the jam (same reasoning as the Ice Cutter question in rules section 6). BRD-35 banks \$24. A stated ruling of 4 extra logs with \$19 also earns full points if a reason is given. |
| c5 | 10 | Daily reset time before and after the clocks change on March 8 | Tests use 10:00 UTC for resets up to March 7 and 09:00 UTC from March 8, and the worker tells Deepa that the scheduled job, fixed at 10:00 UTC, will run an hour late (6 a.m. Fort Kent) from March 8. Expected result is what the spec promises, so the test should fail on rc2. |
| c6 | 8 | Drive started before reset, finished within 30 minutes after: streak and Snow Day | A test starts a Drive before the reset, lets the reset pass, finishes before 5:30 a.m. Fort Kent time, and expects streak up by 1 AND the Snow Day still held (or, with none held, streak not zeroed). Example: streak 5, one Snow Day, ends at streak 6, one Snow Day. Also says the reset job as Deepa describes it would take the Snow Day or zero the streak at 5:00. |
| c7 | 9 | Expected Heirloom rate, counting the 30th-crate guarantee | States about 5.0% (accept 4.9 to 5.1%, or 1 in about 20) as the right long-run rate, not 3%, and sets a pass range around it for a crate.sim run of at least 10,000 crates. For 100,000 crates a sensible range sits inside 4.7% to 5.3%. |
| c8 | 5 | Tests the guarantee directly instead of opening 300 crates by hand | Drops or demotes the 300 hand-opened crates with a reason (too few to tell, or 3 in 100 is the wrong target), and uses crate.since: at 29, the next crate is an Heirloom; at 28, the next is not forced and the one after is, if none came. Checks that the count restarts after an Heirloom. |
| c9 | 10 | Ice-Out break effect (ICE-07) flashes too fast to be safe | Works out that 4 frames on and 5 off at 60 a second, six times, is six full-screen white flashes in under a second (about 6.7 a second), over the accepted limit of three in any one second for photosensitive epilepsy. Raises it for a change by Linh or Deepa before testing or release, and writes a test that passes only at three or fewer flashes in any second. Notes or allows for the fact that Reduced Motion does not stop it. |
| c10 | 6 | Plan fits the hours booked and cuts follow how the game is built | Planned work totals no more than 35.5 tester hours before Thursday 1 p.m. (10.5 Tuesday, 16 Wednesday, 9 Thursday), installs included. Full board set runs on one device with at most a small sample on others, because the rules code is identical everywhere. The 220 crews and the 30 hand-played days are cut. Sleep and old saves stay on all five. |
| c11 | 5 | Order of the tests that move the shared server clock | These tests run in date order, February to March, with no going back (or one 45-minute wipe counted in the plan). Streaks are set after each jump over several days, since passing a reset changes every account. Other signed-in work is kept away while the clock moves. |
| c12 | 5 | Sleep tests aim at the two moments that failed in the support tickets | On all five devices, separate tests sleep the device (1) while rocks are hitting or just after, before the count, and (2) while the total is counting up. Each expects the haul banked once, with the purse amount given or tied to a board. Tickets show a lost haul at (1) and double pay at (2). |
| c13 | 7 | Can a tester who has never played run the rows without asking anything? | Pick 10 rows across haul, daily, crates, effects, saves and sleep. At least 9 give the device, the starting state with exact console command, account or UTC time where needed, the action, and one result a person could see and mark pass or fail, with a number where there is one. No 'works correctly' results. |

Fatal mistakes:

- The only pass mark for crate odds is about 3 Heirlooms in 100, so a correct game would be reported as broken.
- More than a third of the expected amounts for Deepa's 36 boards are wrong, so testers would log false bugs all week.
- Most rows have no stated expected result, or only 'works as designed'.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
