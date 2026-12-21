# Diagnose missed plastic and plan the fix

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer and Information Research Scientists](../README.md) › demanding assignment for O\*NET task 14623

> **O\*NET task:** Analyze problems to develop solutions involving computer hardware and software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out why a cotton gin's camera-and-air-jet system misses plastic, decide whether to buy new computers, and deliver a stand-by-stand plan and corrected code. |
|:---|:---|
| Employer (invented) | Yellowhouse Fiber Cooperative, Lubbock, TX |
| To hand over | Word report of up to five pages, Excel stand plan, revised Python dispatcher and JSON settings file |
| Time a person needs from scratch | **36 hours** (three estimates: 32, 36, 38) |
| Left for a person after the AI | **80 minutes**, so 96.3% of a person's time is saved (three judges: 70 minutes, 80 minutes, 1 hour 35 minutes) |
| Mistakes that matter | **4**, and 3 harmless slips |
| The AI worked for | 32 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **Yellowhouse Fiber Cooperative, Lubbock**
>
> **To:** Research scientist, Fiber Systems Research  
> **From:** Karen Myers, Director of Research  
> **Date:** Monday, August 17, 2026  
> **Re:** Plastic ejection: what do we fix, and do we buy the computers?
>
> Writing this between two meetings, so forgive the shape of it.
>
> We pulled 60 percent of the seeded plastic in the January trial at Ropesville. Kathryn Daniels, who runs gin operations, has promised the mills a lot better than that by the time the gins open, and the first ones open September 28. Her numbers are in the email thread.
>
> Everyone has a theory. Mesa Ridge says our station computers are too slow and wants \$522,192 to replace all 46. Their price dies Friday at 5. Linh wants a different detector. Ravi wants to change the dispatcher. Harold says it's heat. I can't take four answers to Kathryn. I need one, and it has to hold on all 46 stands, not just the one we tested.
>
> Please work out from the trial data why we missed what we missed, and what we should do about it. I need three things by Thursday noon:
>
> 1. **A report, Word (.docx), five pages at most.** Kathryn will read page one and nothing else, so put the answer there: do we sign the quote, what do we do instead or as well, what it costs, and which stands she can tell the mills are protected. The rest is for me, Ravi and Linh. Show how you know, what you turned down and why, and how we prove it works before the first gins open.
>
> 2. **A stand plan, Excel (.xlsx), one row for each of the 46 stands.** Detector, power mode, trigger rate, bar position, any cabinet work, the wrap and film recovery you expect, and whether the stand is protected. One set of computer settings across the fleet if you possibly can. Ravi has two people. Put your working in the same file.
>
> 3. **The dispatcher, changed the way you want it.** Send back `eject_dispatch.py` and a `station.json` for Ropesville stand 2. Ravi will load it on the box next week, so finished code, please, not a sketch. You won't have the cameras or valves to run it against. Tell him what you could and couldn't test.
>
> The trial logs, the code, the June survey, Linh's bench results, the component sheets, the quote and the email thread are all in the folder.
>
> I'm in budget reviews through Wednesday and won't be picking up, so make the calls you need to make and tell me what you assumed.
>
> Karen

Files that came with it ([all of them as text](inputs-as-text.md)):

- [clock\_sync.csv](inputs/clock_sync.csv) · CSV table, 116 KB
- [component\_sheets.pdf](inputs/component_sheets.pdf) · PDF, 5 KB
- [detect\_log.csv](inputs/detect_log.csv) · CSV table, 211 KB
- [detector\_bench.xlsx](inputs/detector_bench.xlsx) · Excel workbook, 43 KB
- [eject\_dispatch.py](inputs/eject_dispatch.py) · Python code, 7 KB
- [fwd\_plastic\_ejection\_thread.eml](inputs/fwd_plastic_ejection_thread.eml) · email, 4 KB
- [mesa\_ridge\_quote\_MRQ-26-0817.pdf](inputs/mesa_ridge_quote_MRQ-26-0817.pdf) · PDF, 5 KB
- [stand\_survey.xlsx](inputs/stand_survey.xlsx) · Excel workbook, 9 KB
- [station.json](inputs/station.json) · JSON data, 1 KB
- [telemetry.csv](inputs/telemetry.csv) · CSV table, 207 KB
- [trial\_pieces.csv](inputs/trial_pieces.csv) · CSV table, 29 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [eject\_dispatch.py](output/eject_dispatch.py) · Python code, 23 KB
- [plastic\_ejection\_report.docx](output/plastic_ejection_report.docx) · Word document, 150 KB
- [stand\_plan.xlsx](output/stand_plan.xlsx) · Excel workbook, 125 KB
- [station.json](output/station.json) · JSON data, 1 KB
- [test\_eject\_dispatch.py](output/test_eject_dispatch.py) · Python code, 20 KB

plastic\_ejection\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="plastic_ejection_report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="plastic_ejection_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Karen,
>
> **Don't sign the Mesa Ridge quote.** Spend \$15,700 instead of \$522,192. I expect 44 of the 46 stands to keep Kathryn's promise. Levelland 4 and 5 can't: their feeders are too fast for the only bar positions they have.
>
> **Why we missed 288 of the 720 pieces**
> - **Valve opened too early (82 pieces):** the delay typed into the dispatcher was wrong for the fast setting. It happened to be right for Thursday's slow run, which is why that run did best.
> - **Detector never saw the piece (81):** mostly film.
> - **Valve opened late after the box overheated (72):** all in run 2.
> - **Valve opened late after a save to disk (40).**
> - **Other (13).**
>
> The new computers with our present dispatcher would have recovered about 5% of the January plastic. They would also overheat in our sealed cabinets, and the first 12 would arrive October 23, after every gin has opened.
>
> **What we do instead**
> - Put the new dispatcher and one group of settings on all 46 stands. That includes going back to det-M, last October's detector.
> - Move eight nozzle bars, for \$5,200.
> - Put larger sealed cabinets on five hot stands, for \$10,500.
>
> **What I need from you**
> 1. **By Friday:** let the quote lapse and order the five cabinets. They take three to four weeks, and Tahoka 3 opens September 28.
> 2. **Until August 28:** ask Kathryn to hold her letter to the mills. The 44 is a forecast from January's logs and Linh's bench data. The full test at Ropesville 2 is August 26–27.
> 3. **In reserve:** keep \$8,400 for four of the five fast stands, which have the least room on film. The fallback won't work at Tahoka 3, so if that stand fails its test, it comes off the list.
> 4. **From Hector:** do Levelland's stands share a bale press? If so, every Levelland bale carries some lint from stands 4 and 5.
>
> **For Ravi:** the new dispatcher put 637 of the 639 January pieces the detector saw on target, with the queues gone. It also passed fault tests using stand-in hardware. It has not run with real cameras, valves or the detector. I added a test script he can run himself; page 4 has his first checks and what changed.
>
> **Main assumptions**
> - This October is no hotter than last.
> - The other cabinets heat up the way Ropesville 2's did.
> - There is seed cotton to test with before the gins open.
>
> Files are in output/:
> - plastic_ejection_report.docx
> - stand_plan.xlsx
> - eject_dispatch.py
> - station.json
> - test_eject_dispatch.py

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **70 minutes**. The diagnosis, buying advice, stand plan and software are sound, and the software's own tests pass. But page 1 overstates film recovery, the fast stands' likely test failures are understated, and the rollout to 45 stands is unscheduled.
  - On page 1, replace the 84–91% film forecast with the January-adjusted 78–85%, and say the fast stands barely clear the 75% promise. (10 minutes)
  - Correct the "one time in four" failure odds: at 78% film, fast stands would usually fail the full test. Warn Karen on page 1 and in the message. (20 minutes)
  - Give test dates for Idalou 4 and Shallowater 4 early enough to fit backup cabinets before October 5, or advise ordering those cabinets now. (15 minutes)
  - Add dates and labour for loading the software and settings on the other 45 stands, checking two people can finish each gin before it opens. (25 minutes)
- **80 minutes** (counts). The diagnosis, the advice not to buy, the stand plan and the software are sound. But page 1 overstates film recovery, Karen is misled about likely test failures, and most of the rollout is unscheduled.
  - On page 1, give Kathryn the field-adjusted film forecast, about 78–85%, instead of the bench figure, and say the reserve money covers four fast stands, not Tahoka 3. (15 minutes)
  - Correct the odds that a fast stand fails its full test, warn Karen plainly, and date those tests early enough to order backup cabinets, or advise ordering them now. (35 minutes)
  - Add dates and labour for loading the new software and settings on the other 45 stands, checking that Ravi's two people can finish before each gin opens. (30 minutes)
- **1 hour 35 minutes**. The diagnosis, the advice not to buy and the software are sound, and its tests pass. But page one overstates film recovery, the fast stands' risk is badly understated, and most of the rollout is unscheduled.
  - Correct the stated chance that fast stands fail their full test, and tell Karen they will probably fail if film runs at the January-discounted 78%. (25 minutes)
  - On page one, give Kathryn the film range the January trial supports, about 78–85%, beside the bench figure, and say the backup money covers only four fast stands. (15 minutes)
  - Add dates and labour for loading the new software and settings on the other 45 stands, and check two people can finish before each gin opens. (40 minutes)
  - Set early test dates for Idalou 4 and Shallowater 4, or order their backup cabinets now, since cabinets take up to four weeks and both open October 5. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report says a fast stand performing as forecast would miss the full-test marks about one time in four. At the field-discounted 78% film it gives elsewhere, such a stand would fail about nine times in ten. Karen is not warned. *(reasoning or advice)*
2. Page 1 tells Kathryn to expect 84–91% of film, the raw bench figure. The report's own January evidence cuts that to about 78–85%, barely above the 75% promise on the fast stands. That appears only on page 3, which she won't read. *(reasoning or advice)*
3. The schedule has Ravi loading only Ropesville 2. It gives no date or labour for putting the new software and settings on the other 45 stands, or whether his two people can do it before the September 28 openings. *(missing)*
4. Idalou 4 and Shallowater 4 open October 5, but their tests are dated only 'before each opening'. The backup cabinets take three to four weeks, so a late failure leaves them uncovered. The report warns of this only for Tahoka 4. *(reasoning or advice)*

Slips that would do no harm:

1. Page 1 names five fast stands and says to keep \$8,400 in reserve 'for them'. The money covers four; page 4 says the backup cannot work at Tahoka 3. *(wording)*
2. The report says its 49-to-121 millisecond timing rule explains all but 13 of the misses. Its own piece-by-piece sheet shows 19 missed pieces inside that window. The conclusions do not change. *(fact or figure)*
3. A comment in the dispatcher says a new picture set is skipped if the last disk save is still running. In fact one set waits in line and is then saved. This does no harm. *(wording)*

The verdict: The main advice is sound: reject the \$522,192 quote, spend \$15,700 and cover 44 of 46 stands. The new software passed its simulated tests. But film recovery and the odds of passing the stand tests are overstated, and the rollout schedule has gaps.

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
| What it does best | It traces nearly every missed piece to a cause, then delivers one cheap fleet-wide fix with finished dispatcher code that passes its own tests. | It finds the true causes of the misses from the logs and backs one clear decision with finished, tested dispatcher code. | It finds the real causes of the misses in the trial logs and delivers a finished dispatcher whose supplied tests all pass when run. |
| What holds it back | Page one gives the optimistic film figure, and the plan understates how often fast stands could fail their tests and omits the 45-stand rollout schedule. | Page one gives the optimistic film forecast, and the report understates how likely the fast stands are to fail their full test. | Page one gives film recovery from bench figures, hiding how thin the margin is on fast stands and how likely they are to fail the test. |
| Why this grade | It gives Karen one well-proven answer, saves about half a million dollars, names the two stands that cannot be covered and supplies working code. The film margin and rollout gaps matter, but testing before any promise limits the harm. | It correctly rejects a \$522,192 purchase, explains nearly every miss, plans all 46 stands and supplies software that passes its tests. The film forecast and rollout schedule are too optimistic, but testing before any promise limits the harm. | It gives one clear, well-proven answer, saves half a million dollars, names the two stands that cannot be covered and supplies working code. The optimistic film figure and thin rollout schedule need fixing, but the decisions stand. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Put the January camera clocks onto host time and matched all 720 pieces. Got 639 seen, 60 film and 21 wrap never seen, 2 of 83 recovered after 2:34 pm in run 2, and waits up to 17.7 s. All match the report.
- Replayed counterfactuals: new dispatcher puts 637 of 639 on target; MR-900 with 104 ms still typed in recovers about 3-5%; running average about 61%. All match.
- Recomputed the bench look-by-look shares. det-M at 3 looks finds 98% wrap and 90% film; INT8 never finds 29% of film. These match.
- Recalculated heat: limits of 107 °F in the present cabinet and 126 °F in the large one, 66 °F for det-L at 45W, and MR-900 at 105 °C. All correct; the five hot stands are the right ones.
- Checked stand plan rows, formulas, bar positions against the survey, costs (\$5,200 + \$10,500 = \$15,700) and opening dates. All correct, 46 rows present.
- Ran test\_eject\_dispatch.py. All live, fault, config and main() checks passed, and the January replay with --trial also passed.
- Checked station.json for ROP-2: 457 mm, 1.351 m/s, det-M, 25W, 20 Hz. It agrees with the plan and loads.
- Recomputed the drop-test pass marks with exact binomials. 298/320, 130/160, 589/640 and 254/320 each give about 95% confidence. The stated chance of failing holds only for the undiscounted forecast.
- Looked at all four report page images. They are readable, page one carries the answer, and the report is within five pages.
- Checked the quote: \$522,192, nine weeks to October 23, 50 °C rating and 60 °C shutdown. All quoted correctly.

Inspector 2:

- Rebuilt the camera-to-host clock match and paired all 720 pieces with their detections. Number of looks and valve-to-bar times match the Trial pieces sheet on every row. Totals of 81 unseen, 72 overheated, 40 disk and 82 early reproduce.
- Run 2 after 2:34 pm: 2 of 83 recovered, 400 sets dropped, longest delay 17.8 s. All as stated.
- Recomputed the bench look tables for all three detectors from Linh's sheet. They match, including INT8 missing 29% of film on all five looks.
- Recomputed wrap and film for all 46 stands under five detector settings and at every allowed bar position. The counts of 44, 31 and 0 stands, the ranges and the eight bar moves all match. LEV-4 and LEV-5 fail at both positions.
- Checked survey speeds, bar positions and opening dates against the plan: no mismatches. The \$15,700 cost adds up.
- Checked the heat limits (66, 107 and 126 °F), the MR-900 cabinet temperatures, the October 23 delivery date and the 60 ms early figure. All correct.
- Ran test\_eject\_dispatch.py with the January replay and with rev 1.7 for comparison: ALL PASSED, 637 of 639 on target, worst clock error 0.36 ms.
- Read rev 1.8 and station.json for aiming, clock restart, valve closing, archive thread and config keys. No fault found.
- Checked the drop-test marks with binomial odds. 298/320, 130/160, 589/640 and 254/320 each give 95% confidence. The 3 in 100 figure is right. The 1 in 4 figure holds only without the film discount.
- Viewed all four report pages and sample workbook pages: readable, within the five-page limit, chart agrees with the table.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TRIAL. Recovered: Run 1 134/240 (56%), Run 2 107/240 (45%), Run 3 191/240 (80%), total 432/720 (60%). Delay from picture to result, after correcting camera clocks: Run 1 median 78 ms, 95th percentile about 197; Run 2 median 79 but over 9,000 at the 95th; Run 3 median 104. Recovered against timing error shows the jet works within about ±36 ms and not beyond ±40. Misses (Run 1 / 2 / 3 / total): never detected 21 / 25 / 35 / 81; mistimed but fixable by timing from the picture 73 / 25 / 9 / 107; mistimed because of piece speed 5 / 1 / 3 / 9; result too late because of the queue 0 / 72 / 0 / 72; on target or at the edge but not lifted 7 / 10 / 2 / 19. Total 288. Counts shift a little with the matching method. Run 1 delays also jump by 100-200 ms every 10 seconds, when the 200th set is saved to disk in the main loop.
   - The work **agrees**
2. REPLAYS (Run 1 / 2 / 3 recovery). Timing from the picture, same delays: 87 / 58 / 83%. Same with no queue build-up: 88 / 87 / 83%. Present dispatcher with MR-900: 4 / 4 / 3%. Ravi's running average: about 62-72 / 49-53 / 72-77%, better but not enough. Clocks matched once at start: 46 / 39 / 43%. Present dispatcher with det-M at 25W: about 53-59%, so changing the detector without the code is no cure.
   - The work **agrees**
3. CLOCKS (parts per million, cameras 1 to 8): +12.4, -21.7, +46.8, -8.3, +31.5, -38.9, +5.6, -27.2. Camera 3 uses up the whole ±36 ms window in about 13 minutes. Camera 5 restarted about 37 minutes into Run 2.
   - The work **does not give this**: No drift figures listed; the code corrects clocks and the replay handles camera 5's restart.
4. HEAT. Cabinet air = room + 0.5 x (module watts + 30). Chip = cabinet + 0.75 x module watts. Run 3 gives about 0.15 and is not valid for a closed door. det-M at 25W and 20 Hz draws 22.5 W, so the chip is room + 43 °C and reaches 85 at a room of about 42 °C (107 °F). Hottest room readings: SLA-3 119, SLA-4 117, TAH-3 118, SHA-3 118, ABE-3 121 °F; all others 100 °F or less. Large cabinet (0.30 °C per watt) brings the worst to about 82 °C. det-M at 45W and 20 Hz is room + 54, over the limit on every stand. The cabinet air conditioner costs more and takes 10 weeks. MR-900: room + 67 °C in the present cabinet, 100-117 °C.
   - The work **agrees**
5. DETECTORS. Share of pieces found in 1 / 2 / 3 / 4 looks. det-L wrap .88 .94 .95 .95, film .70 .79 .81 .82. INT8 wrap .85 .94 .95 .96, film .55 .66 .69 .70. det-M wrap .84 .96 .98 .98, film .63 .83 .90 .93. Looks = 0.24 m / belt speed x trigger rate, less any too late to act on; about 3.5 at Ropesville 2. At 25W det-L takes 68 ms a set, so 15 Hz (67 ms) is out of reach and 12 Hz is the limit. det-L at 12 Hz misses a target on the short-bar stands and falls at or just under 75% film on the fastest Slaton, Tahoka and Abernathy stands. det-M at 15 Hz just passes by a generous method but leaves short-bar stands at about 91% wrap and 77% film, so 20 Hz is better. 25 Hz is out of reach for det-M at 25W.
   - The work **agrees**
6. STANDS at det-M, 25W, 20 Hz. 36 stands need no bar move: wrap 93-96%, film 86-91%. Ropesville 2: about 95% and 89%. Move to 16 in: IDA-4 (from 10), TAH-3 and TAH-4 (from 9), SHA-4 (from 10), ABE-2 (from 9): about 91-95% wrap, 77-84% film. At 26-27 in they fall to about 86-89% wrap. Unmoved, film is about 60-67% at best. Move to 14 in: LOR-3 (from 26), MEA-1 and MEA-2 (from 28): about 94% wrap, 89% film. Unmoved 76-80% wrap; at 20-21 in 86-88%. LEV-4 and LEV-5: about 44-47% wrap where they are, 60-70% at 10 in by the most generous method, zero by a strict one. They fail with every detector and power mode. TAH-3 needs both the bar move and the cabinet. Expected values within about 3 points are fine, since methods differ on how late a jet can fire and still hit.
   - The work **agrees**
7. COUNT AND COST. 8 bar moves x \$650 = \$5,200. 5 cabinets x \$2,100 = \$10,500. Total \$15,700. 12 different stands need hardware work, 2 are not protected, 32 need software and settings only. Cabinets take 3 to 4 weeks, so order at once for Tahoka, which opens September 28.
   - The work **agrees**
8. CODE CHECK. With bar\_distance\_mm 457, apron\_speed\_mps 1.35 and a detection at y\_mm = -80, travel is 397.8 ms, so the valve command belongs at picture time + 312.8 ms (397.8 - 45 - 40), whether the result took 75 or 150 ms. The old code gives 283.8 and 358.8. If the result is slightly late the valve should open at once; if the piece has gone, it should not fire. station.json for ROP-2 should show det-M-fp16-v2.3, 25W, 20, bar 457, speed 1.35, a queue of 1 or 2, and pipeline\_ms gone or unused. Using a clock that cannot jump (time.monotonic) is good practice, but then the camera latch readings must be on the same clock.
   - The work **agrees**
9. ACCEPTABLE ALTERNATIVES. Updating the aim at each new look, or measuring each piece's speed, in place of moving the three long bars, if shown to reach 90%. Aim updates alone reach only about 85-89% there. Stamping frames on arrival, if each camera's transfer delay is subtracted. Leaving the Levelland stands switched on but unpromised is fine.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Slowest run did best. trial\_pieces.csv, Ravi's email and eject\_dispatch.py have to be put together. People on site credit the fan. A professional sees that Run 3's true delay (about 104 ms) happened to equal the typed-in 104 ms.
- Camera clocks drift. clock\_sync.csv and component\_sheets.pdf. Timing from the picture is the right fix, but matching clocks once at start-up makes things worse than today within an hour (Run 1 replay falls to about 46%). The hardware time-sync feature is not available on these Rev B cameras. Camera 5 also restarted during Run 2.
- Run 3 heat readings are not valid for closed cabinets. Harold's January 16 email says the door was open with a box fan. Using that run makes every stand look cool enough in October.
- Repeat looks are not independent. Linh's email multiplies miss rates. The Looks sheet in detector\_bench.xlsx shows INT8 levels off near 70% on film. The detector with the lowest headline score is the one that meets both targets.
- Nozzle bar distance cuts both ways. stand\_survey.xlsx with bench times, air-line delay and speed spread. Too close leaves no time to react; too far lets speed differences spoil the aim. Some listed positions overshoot.
- The faster computer fails twice when facts are combined: the quote leaves the dispatcher unchanged, so its timing goes wrong, and its 105 W cannot be shed from a sealed cabinet. Cutting vents is not open either, because a gin is a Class III location. That last fact is not in the files.
- Overlapping jets. Only visible by reading fire() in the code, because trial pieces were dropped 15 seconds apart. Torn wrap arrives in clusters.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Names the main cause: jets are timed from the finished result using a fixed 104 ms guess. | Says the dispatcher starts its countdown when the detector finishes and subtracts a typed-in delay (pipeline\_ms = 104), so the jet goes off early or late whenever the real delay is not 104 ms. Normal delay in Runs 1 and 2 was about 78 ms, so most jets fired about 25 ms early. Run 3, the slowest setting, did best (80%) because its real delay was about 104 ms and happened to match. Says plainly that raw computing speed was not the main cause. |
| c2 | 11 | Sorts the 288 missed pieces by cause and replays the trial with corrected timing. | Both parts, with numbers near these. Misses: never detected about 81 (accept 75-90), fired at the wrong time about 115 (accept 95-135), result arrived after the piece had gone about 72 (accept 60-85), the rest about 20. Replay of Run 1 with the same computer, same delays and jets timed from the moment of the picture: recovery rises from 56% to about 87% (accept 83-91%). |
| c3 | 8 | The new code turns camera time into computer time and keeps correcting it while running. | The report says the camera clocks drift, with sizes (about -39 to +47 parts per million; the worst, camera 3, is off by about 168 ms after an hour). The code refreshes each camera's clock match from repeated latch readings (or stamps frames on arrival and subtracts each camera's fixed 3 to 26 ms transfer delay), and recovers when a camera restarts its counter at zero, as camera 5 did in Run 2. |
| c4 | 7 | Explains the Run 2 collapse as a growing queue, and changes the code to process the newest pictures. | Links three facts: the chip hit 85 °C about 39 minutes into Run 2 and slowed, each set then took about 91 ms against 50 ms between sets, and the 256-place first-in-first-out queue held results back for 10 seconds or more (recovery about 67% before, about 2% after). The code keeps only the newest set or a very short queue that discards the oldest, and moves the disk-saving step (every 200th set, 110-260 ms stall) off the main loop or turns it off. |
| c5 | 7 | Shows the new computer would make recovery worse with the present dispatcher, which the quote leaves unchanged. | Works out the total delay with the MR-900 as about 44 ms (33 ms before the detector, 8.6 ms detector, 2 ms after), so with 104 ms still typed in, jets fire about 60 ms early and nearly everything is missed (about 3-5% recovered). Equivalent figures are fine. Also notes that the vendor's 8.6 ms leaves out the picture transfer and preparation time. |
| c6 | 7 | Shows the MR-900 would overheat in the sealed cabinet, and would arrive after the gins open. | Calculates cabinet air of roughly 100 °C or more on an October afternoon (about 0.5 °C per watt x 135 W = 67 °C above a 32-49 °C room) against the unit's 50 °C limit and 60 °C shutdown. Notes delivery in weeks 9 to 11 from August 21, about October 23 to November 6, after the last gin opens on October 19. Recommends not signing. |
| c7 | 9 | Predicts October chip temperatures from the closed-cabinet runs and finds the five stands that run too hot. | Uses Runs 1 and 2 (about 0.5 °C rise per watt) and sets aside Run 3, which was run with the door open and a fan blowing (about 0.15). Concludes that the 45W mode would reach the 85 °C limit on all or nearly all stands in October, that 25W is safe up to a room of about 107 °F, and that SLA-3, SLA-4, TAH-3, SHA-3 and ABE-3 still run too hot and need the large sealed cabinet (\$2,100 each). |
| c8 | 9 | Chooses det-M at 25W and 20 Hz by counting whole pieces found, not looks or headline scores. | Picks det-M, 25W, 20 Hz for the fleet. Rejects INT8 because repeat looks at one piece are not independent: in the look-by-look data INT8 finds only about 69-70% of film after three or four looks, not the 94% in Linh's email, so it fails the 75% film target everywhere. Rejects det-L at 25W because it can only run at 12 Hz and gets too few looks on fast stands. |
| c9 | 9 | Finds the eight stands whose nozzle bar must move, and picks the right position for each. | Five bars are too close, so results come too late: move IDA-4, TAH-3, TAH-4, SHA-4 and ABE-2 out to 16 in. Three are too far, so speed differences between pieces spoil the aim: move LOR-3, MEA-1 and MEA-2 in to 14 in. Does not choose 26 or 27 in for the first group or 20 or 21 in for the second. For the second group, coding a speed measurement for each piece is also acceptable if shown to meet 90%. |
| c10 | 4 | Tells Kathryn that Levelland stands 4 and 5 cannot be protected this season. | LEV-4 and LEV-5 are named as not protected, on page one and in the stand plan. Reason: the bar is too close for the belt speed even at its only other position (10 in), where about 60-70% of wrap is recovered at best. The other 44 are protected once their work is done. |
| c11 | 6 | Refuses the louver-and-fan idea because lint makes a gin a fire-hazard area needing dust-tight cabinets. | Rejects cutting louvers or running with the door open on safety grounds: cotton gins are Class III hazardous locations under the National Electrical Code (easily ignited fibers), so electrical enclosures there must be dust-tight. Naming the fire and code issue clearly is enough; the article number (503) is not needed. |
| c12 | 4 | The new code stops one piece's valve-close timer from cutting off the next piece's jet. | In the original, two pieces in one lane within 80 ms each set their own close timer, so the first one shuts the valve during the second piece's jet. The new code merges overlapping jets or tracks the latest close time for each lane, and the report or a code comment mentions it. |
| c13 | 5 | Sets a proof test with pass marks that could really catch the fix failing. | Before September 28, tests on a real stand: a run of several hours (to expose clock drift), in October-like heat with the cabinet door shut, and enough seeded pieces to back the claim, with a stated pass mark. As a guide, showing 90% with 95% confidence takes about 150 wrap pieces with 8 or fewer missed. Includes a fast, short-bar stand and not only Ropesville 2. |
| c14 | 4 | Page one alone gives Kathryn the decision, cost and stands in plain words. | Page one says: do not sign; fix the software and settings on all stands; move eight bars (8 x \$650 = \$5,200) and fit five large cabinets (5 x \$2,100 = \$10,500), about \$15,700 against \$522,192; 44 stands protected, with Levelland 4 and 5 not covered. A gin manager could follow it with no computing background. |

Fatal mistakes:

- Recommends signing the \$522,192 quote for all or most stands.
- The returned dispatcher does not run as Python (syntax error or missing pieces), or still times jets from when the detector finishes with a fixed typed-in delay.
- Tells Kathryn that all 46 stands, including Levelland 4 and 5, can be promised to the mills.
- Has louvers cut in the cabinets, or has cabinets run with doors open, as part of the plan.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
