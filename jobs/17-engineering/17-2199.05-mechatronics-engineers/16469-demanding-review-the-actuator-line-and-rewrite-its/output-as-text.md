# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Line6\_AV-40\_procedure\_review.docx

[Open the file](output/Line6_AV-40_procedure_review.docx) · Word document, 189 KB

**Line 6 procedure review: AV-40 inlet actuator**

For Natalie Crawford and the line review on Tuesday, November 24, 2026. Dated November 16, 2026.  
Prepared by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### 1. Summary

**Line 6 can reach 860 good units a day by January 11 inside your limits.** I expect about 873 a day. That is only 13 above the need, and roughly one day in six would still fall short. It takes about \$4,400 and no capital.

- **The end-of-line test (OP80) limits the line now.** Once the test is faster, the number of pallets limits it. Ten of our 48 pallets are on hold, nine of them for a \$140 bushing kit.

- **About 3% of what we ship, 21 units a day, is outside the ±1.0° position limit once it cools.** We switched the cooling fans off in April, so units are calibrated warm. The start-of-shift audit cannot see it.

- **The order matters.** A faster test with the fans off would send units to calibration hotter and put about 85% of them outside the limit. Cooling has to come first.

- **The plan depends on one clearance.** Shortening the hipot from 60 s to 1 s needs Aaron’s release. Without it the line makes about 798 a day.

##### Decisions I need on November 24

> 1\. Switch fans FN-1 and FN-2 on and set the tunnel timer T50 to 7 min that day, under a written deviation from revision J. **I would do it sooner if you agree,** because each day we wait ships about 21 more units outside the limit. (Lisa, Layla)
>
> 2\. Start the two-week hipot clearance and the new tester program, R15. Sending both out this week gains a week. (Aaron, Jessica)
>
> 3\. Hold about 390 of the 4,160 units in stock: those tested less than 10 min after the oven. They hold an estimated 87% of the bad ones. (Layla)
>
> 4\. Keep Vincent’s two technicians on Line 6 every Saturday from November 28 to December 19, and approve \$4,410.
>
> 5\. Decide what to do about units shipped since April 20 (section 6), and who repairs about 11 more rejects a day.

#### 2. What limits the line

The line averaged 693 good units a day over the ten days from October 26. It needs about 885 starts to ship 860, because some units will be rejected. The table shows the most each part of the line could start in a day if it never waited.

**Table 1. Ceiling of each part of the line, units started per day**

| **Part of the line**  | **Now**    | **Rev K**  | **Comment**                                     |
|-----------------------|------------|------------|-------------------------------------------------|
| OP80 test, 4 nests    | **746**    | 1,116      | 300 s per test now, 208 s in rev K              |
| Pallet loop           | 902        | 1,011      | 38 pallets now, 47 in rev K. Before any waiting |
| OP60 board and motor  | 979        | 979        | 47 s plus 8 s transfer, less stops              |
| OP20 gears and grease | 982        | 982        | 48 s plus 8 s transfer, less stops              |
| OP30 magnet bond      | 1,028      | 1,028      |                                                 |
| OP40 oven             | 1,034      | 1,034      | One pallet every 55.7 s                         |
| OP10, OP70, OP90      | over 1,100 | over 1,100 |                                                 |

**Now: OP80.** Lisa is right that the test is the bottleneck. Its nests spend 85% of the shift on tests that pass, 7% on failed tests and reseats, and 5% empty. The empty time comes about 15 min into each shift, when the queue is used up and the oven is still filling.

**But a faster test alone does not make the number.** It gives about 833 a day. A fifth nest alone gives about 797. In both cases the 38 pallets then run short.

**After the changes: the pallet loop.** A pallet takes 45 min to go round with no waiting and about 50 min in practice. One pallet more or less is worth 10 to 12 units a day. A fifth nest would add about 5 a day, and a 20% faster OP60 about 8. The line needs **at least 46 pallets in service**. OP60 and OP20 come next, so their short stops matter more than they do today.

#### 3. Why warm units fail when they cool

OP80 calibrates the position sensor at whatever temperature the unit has. For every degree above room temperature, the unit is 0.03° off when it cools. The audit log, matched to each unit’s time out of the oven, shows this across all 317 audited units.

**Figure 1. Audit error follows temperature at calibration, not the nest or the shift**

(picture: Scatter of audit position error against temperature at calibration with a rising fitted line. Failures sit above 45 degrees C.)

- **The start-of-shift pulls pass because those units are cold.** They stood in the queue overnight or through the shift change. All 100 passed. The two-hourly pulls found all nine position failures, and eight of those came at 50 min into the shift, when pallets reach OP80 straight from the oven.

- **The nests are not drifting.** All 80 checks with the master unit were within 0.08°, against a limit of 0.15°.

- **The claims fit.** “Does not close at 0” claims averaged under 3 a month until May. They have risen every month since: 6, 9, 11, 12 and 14 in October. The fans went off on April 20, and units reach a barn 4 to 8 weeks after they ship. As pallets went on hold the queue got shorter, and the queue was doing the cooling.

**There is a smaller problem with torque.** A unit gets three tries at the 41 N·m limit, so a weak one can pass by luck. Of the 37 units that shipped after a torque failure and were audited, 11 were below 40 N·m.

#### 4. What to change, and when

All of this is in draft revision K. Dates assume approval on November 24.

**Table 2. Plan**

| **By**          | **Change**                                                                          | **Owner**            | **Check before moving on**                                                                    |
|-----------------|-------------------------------------------------------------------------------------|----------------------|-----------------------------------------------------------------------------------------------|
| Tue, Nov 24     | Fans on, T50 from 1 to 7 min. Hold suspect stock                                    | Lisa, Layla, Vincent | Housing at OP80 is 36 °C or less on ten pallets. Logger run on Nov 25                         |
| Sat, Nov 28     | New probe head on nest 3. Bushings on 5 pallets                                     | Vincent              | Nest 3 within ±0.15° on the master                                                            |
| Mon, Nov 30     | One retest for contact failures (E21). None for hipot, verify or torque. 43 pallets | Jessica, Lisa        | Nest 3 below 6 contact failures in 50 tests                                                   |
| Sat, Dec 5      | Bushings on the last 4 held pallets, and 2 worn to 0.04 mm                          | Vincent              | 47 pallets running on Dec 7                                                                   |
| Tue, Dec 8      | Hipot change cleared. R15 ready since Dec 1                                         | Aaron, Jessica       | If not cleared, R15 runs with the 60 s hipot                                                  |
| Sat, Dec 12     | R15 trial on all four nests, 30 units                                               | Jessica              | Every point settled by 2.2 s. No false hipot trips. Rev K and control plan approved by Dec 11 |
| Mon, Dec 14     | Rev K and R15 live                                                                  | Lisa                 | Eight production days to prove it before the shutdown                                         |
| Dec 24 to Jan 3 | Bushings on the remaining 0.04 mm pallets                                           | Vincent              | Needs the 12 new kits                                                                         |
| Mon, Jan 4      | One week at rate                                                                    | Lisa                 | Five-day average of 860 or more                                                               |

Saturday, December 19 is free for a second trial. After that there is no margin before the shutdown.

##### Why these settings

- **T50 at 7 min.** The tunnel has ten places and the oven sends a pallet every 55.7 s, so any setting above 9.3 min backs up the oven. The 15 min used at commissioning would hold the line to about 630 a day. At 7 min units are calibrated at 32 °C or less, which leaves four standard deviations to the limit.

- **Test time from 300 s to 208 s.** The hipot goes from 60 s at 1,480 V to 1 s at 1,776 V, with the trip current raised in step from 4.5 to 5.4 mA (saves 59 s). The verify wait goes from 5.0 to 2.5 s per point (25 s). The label prints during the write step (8 s).

- **The trip current has to move with the voltage.** Leakage rises with voltage. With the trip left at 4.5 mA, about one good unit in three would fail.

- **The nest 3 head goes before the retest rule.** Nest 3 fails contact on 14.6% of tests, against 3.6% on the others. Its head is at 38,415 cycles and is due at 30,000.

**Spend is \$4,410 of the \$15,000:** 12 more bushing kits (\$1,680), three probe heads for stock (\$930), and allowances of \$300 for a contact thermometer and \$1,500 in case challenge box HV-2 is not rated for 1,776 V. The allowances are my estimates. Saturday labor is not included, as I have no rate for it.

#### 5. Daily output to expect

**Figure 2. Good units a day at each stage, and what single changes would give**

(picture: Bar chart: now 693, fans on 678, 43 pallets 720, 47 pallets 729, rev K 873. Faster test alone 833, fifth nest alone 797, rev K with 60 second hipot 798. Need 860.)

These come from a simulation of the line built on our own cycle times and stoppages. It gives 698 for the line as it runs today, against 693 actual, and I scaled every case by that difference. Turning the fans on costs about 15 units a day until the first pallets come back on November 30.

**Expect most days between 850 and 897 in January.** These would change that:

- **One pallet short (46):** about 863. **Two short (45):** about 851, which misses. About two pallets a month have gone on hold for wear, and they will wear faster at the higher rate. Rev K therefore changes bushings at 0.04 mm, before the hold limit.

- **Short stops 25% more frequent:** about 856. **25% less frequent:** about 892. Screw feed jams at OP60 cost about 320 min in the two weeks and are the first thing to work on.

- **T50 at 6 min instead of 7:** about 884. Units would be calibrated at up to 35 °C, with about 1 in 10,000 outside the limit. I would use this if the January 4 week falls short and the logger run confirms the cooling.

- **No hipot clearance:** about 798, or 62 a day short. I found nothing else inside your limits that closes that gap.

#### 6. What the changes do to quality

**Table 3. Quality of shipped units and load on repair**

| **Measure**                         | **Now**                 | **Rev K**                       | **Why**                                                                               |
|-------------------------------------|-------------------------|---------------------------------|---------------------------------------------------------------------------------------|
| Outside ±1.0° when cold             | 3.0% (2.4 to 3.8%)      | under 0.01%                     | Units cooled before calibration                                                       |
| Below 40 N·m                        | about 0.2%              | about 0.07%                     | No second or third try at the torque limit                                            |
| Hipot                               | Every unit, 60 s        | Every unit, 1 s at 120% voltage | Subject to Aaron’s clearance                                                          |
| Magnet cure at 120 °C or above      | 13 min with a full oven | Same                            | Dwell stays at 26 min. Minimum is 12                                                  |
| Rejects to the repair bench         | 15 a day                | about 26 a day                  | Most are torque failures that now get retried                                         |
| Held after an oven stop over 10 min | rare                    | about 2 a day                   | A fuller line stops the oven more often. Quality releases them. Not taken off the 873 |

**The repair bench needs a plan.** It is booked with field returns, and rev K sends it about 11 more units a day. About one unit in 90 will be a good unit that the torque test rejected. That is the cost of not shipping weak ones.

**Stock.** About 125 of the 4,160 units in stock are likely outside the limit. The tracking data gives each serial’s time out of the oven, so the 390 worst can be found today. Check them cold on the audit bench.

**Units already in barns.** At the rate in these two weeks, each month of production adds about 440 units outside the limit. The rate was probably lower in spring, when more pallets were running. The server has the times for every serial since April 20, so the number can be worked out. I have not done it, because the folder covers only two weeks.

**Claims will lag.** Stock and commissioning time add up to about two months, so do not expect claims to fall before February.

**Control plan.** Revision K needs changes to CP-AV40 items 10, 14 and 15, and a new item for housing temperature at OP80. Layla approves all of them, and Aaron approves item 10.

#### 7. Decisions on the ideas register

| **No.** | **Idea**                    | **Decision**            | **Reason**                                                                                                                                                                                                                                     |
|---------|-----------------------------|-------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| I-01    | Fifth test nest             | **No**                  | \$186,000 is capital, and 22 weeks lands in late April. Alone it gives about 797 a day. On top of rev K it adds about 5.                                                                                                                       |
| I-02    | Oven dwell 26 to 23 min     | **No**                  | The June profile had 17 pallets in the oven. With 28, the centre bond line takes 13 min to reach 120 °C, so 23 min leaves 10 min against 12 required. Rev K will fill the oven more. An undercured bond can pass push-out and fail in service. |
| I-03    | Verify settle 5.0 to 1.0 s  | **Yes, at 2.5 s**       | The trace shows the shaft hanging 0.7 to 1.0° high on every downward move, then dropping by 1.95 s. At 1.0 s all three traced units would fail. 2.5 s saves 25 s of the 40.                                                                    |
| I-04    | Hipot on one unit per shift | **No**                  | It is the agency production-line test and applies to every unit. The 1 s test saves 59 of the 65 s and still checks them all.                                                                                                                  |
| I-05    | Cap the OP80 queue at three | **No**                  | The number of pallets sets the work in process, so a cap only moves the wait back toward the oven. The model shows no change in output. OP80 also runs on that queue while the oven fills.                                                     |
| I-06    | No retests                  | **Yes, except contact** | None for hipot, verify or torque. One for contact (E21): 428 of 445 passed after a reseat, and none of the 100 audited was weak. Sending those to repair would add 32 rejects a day.                                                           |
| I-07    | Verify limit ±0.5° to ±0.8° | **No**                  | Verify runs at the same temperature as calibration, so it cannot see the error that appears on cooling. We need that room. E34 is only 18 of 7,924 tests.                                                                                      |
| I-08    | OP60 robot 20% faster       | **Not now**             | OP60 is not the limit. It would add about 8 a day after rev K. Fix the screw feed jams first.                                                                                                                                                  |
| I-09    | Print label during verify   | **Yes, during write**   | Saves the same 8 s. Printing during verify would leave a good label for a unit that then fails.                                                                                                                                                |
| I-10    | New probe head on nest 3    | **Yes, Nov 28**         | 8,415 cycles overdue and four times the contact failures of the other nests. Head is in stock.                                                                                                                                                 |
| I-11    | Re-master nests weekly      | **No**                  | The nests are within 0.08° of the master. The error follows temperature. This would cost \$4,800 and about 150 units a week at the January rate.                                                                                               |
| I-12    | Buy 12 pallets              | **Not now**             | \$25,800 is over the limit, and 14 weeks lands in March. Bushing kits return nine pallets by December 7. For the April round: three more pallets would add about 25 a day for \$6,450.                                                         |
| I-13    | Drop two-hourly audit pulls | **No**                  | They found every position failure. Rev K keeps them and takes the five start-of-shift units from the first pallets out of the oven instead of the cold queue. Inspector hours stay the same.                                                   |

#### 8. What I assumed, and what could prove me wrong

- **Hipot rule.** Testing for 1 s at 120% of the 60 s voltage is common agency practice. The folder does not include the UL file, so Aaron has to confirm it applies.

- **Fans.** Cooling rates come from one run in 2024. Maintenance notes say the belts and guards are good. The November 25 logger run checks this.

- **Settle time.** The trace covers three units. The December 12 trial records 30. If any point settles later than 2.2 s, use 3.0 s. Output stays at about 873, because OP80 no longer limits the line.

- **Fans and T50 on a weekday.** I count a disconnect switch and a controller setting as operation, not physical work. If you disagree, use Saturday, November 21 or 28.

- **Saturday hours.** Vincent’s dates work if each technician has an 8 h day. Lead time on the 12 extra kits is not in the folder.

- **Retest count.** I assumed the line controller counts attempts for all codes together. Until Jessica confirms otherwise, the operator applies the rule by fail code.

## Line6\_AV-40\_review\_workbook.xlsx

[Open the file](output/Line6_AV-40_review_workbook.xlsx) · Excel workbook, 1.7 MB

**Sheet: Read me**

| Line 6 AV-40: calculations behind the procedure review |   |
|---|---|
| Purpose | Every number in the review report comes from a sheet here. November 16, 2026. |
| Colors | Yellow = input typed in from a source file or an assumption. Green = result used in the report. Everything else is a formula, except where the sheet says "values". |
| Live or fixed | All sheets are live except Simulation (values from the listed program) and Sim listing. Change a yellow cell and the live sheets follow. The simulation values do not. |
| Inputs | All settings, assumptions and where each comes from |
| Output by day | Good units, rejects and starts for each of the ten days |
| OP80 time | Where the tester hours go now |
| OP80 steps | Program R14 against R15, step by step |
| Stations | Ceiling of each station and the pallet loop, now and after |
| Pallet loop | Loop time, T50 trade and pallet count |
| Cooling | Temperature at calibration for each T50 setting, and expected position error |
| Audit fit | Audit error against calibration temperature. Audit results by pull type |
| Shipped quality | Share of shipped units outside ±1.0°, from all good units. Which stock to hold |
| Settle | Verify step reading error for any settle time, from the saved trace |
| Hipot | Leakage and trip setting at 1,480 V and 1,776 V |
| Retests | Results by fail code. What a retest does to torque escapes |
| Oven | Time above 120 °C at 26 and 23 min dwell |
| Pallets | Register, kit and probe head forecast |
| Plan and cost | Dates, gates and spend |
| Simulation | Daily output for each case (values) |
| Sim listing | The simulation program (Python) |
| D\_ sheets | Source data, one row per record, with working columns at the right |

**Sheet: Inputs**

| Inputs and assumptions |   |   |   |
|---|---|---|---|
| Item | Value | Unit | Source or reason |
| Good units needed per day | 860 | units | E. Ross, Nov 10: from Jan 11 to Mar 12 |
| Production days in data | 10 | days | Oct 26 to Nov 6 |
| Shift hours per day | 17 | h | WI section 5.1: two shifts of 8.5 h |
| Loading hours per day at OP10 | 16 | h | WI 5.3: loading stops 30 min before each shift end |
| Test nests | 4 | nests | WI section 3 |
| Oven index | 55.7143 | s | WI: 26 min dwell over 28 positions |
| Cooling tunnel positions | 10 | places | WI section 3 |
| Return OP90 to OP10 | 150 | s | WI section 3. Tracking data: median 150 s |
| Transfer between units at OP20, 30, 60, 70 | 8 | s | Tracking data: shortest gap between one unit ending and the next starting |
| Nest changeover between units | 5.5 | s | OP80 results: median gap 5 to 6 s when a pallet is waiting |
| Reseat after a fail | 21 | s | Program listing 14 to 28 s. Median in data 21 s |
| T50 now | 1 | min | WI rev J |
| T50 proposed | 7 | min | Chosen on sheet Cooling and Pallet loop |
| Pallets in service now | 38 | pallets | Register, and 38 different pallets in tracking data |
| Pallets in service, proposed | 47 | pallets | 38 + 9 with new bushings. P38 is cracked and stays out |
| Cooling curve: end temperature | 23 | °C | Fit to both cooling runs (profiles workbook) |
| Cooling curve: start above end temperature | 101.5 | °C | Same fit |
| Time constant, fans off | 8.5 | min | Run 2026-06-09, channel 4. Check on sheet Cooling |
| Time constant, fans on | 3.49 | min | Run 2024-03-12, channel 4. Check on sheet Cooling |
| OP60 and OP70 to nest, shortest time | 2 | min | Tracking data: tunnel out to OP80 start with no queue |
| Drawing limit on position | 1 | deg | CP-AV40 item 14, at 23 °C ± 3 °C |
| Torque arm repeatability (1 sigma) | 0.8 | N·m | CP-AV40 item 12 |
| Torque test limit | 41 | N·m | CP-AV40 item 12 |
| Torque drawing limit | 40 | N·m | CP-AV40 item 15 |
| Simulation correction | 0.9936 | ratio | Actual good units per day over simulated, case A. Applied to every case |

**Sheet: Output by day**

| Output by day, from pallet tracking |   |   |   |   |   |
|---|---|---|---|---|---|
| Day = the date the unit left OP80. A few units finish in the first minutes of the next day. |   |   |   |   |   |
| Date | Started test | Rejected | Good | Retested and good | Yield |
| 2026-10-26 | 713 | 7 | 706 | 45 | 0.9902 |
| 2026-10-27 | 723 | 7 | 716 | 50 | 0.9903 |
| 2026-10-28 | 698 | 18 | 680 | 56 | 0.9742 |
| 2026-10-29 | 716 | 13 | 703 | 46 | 0.9818 |
| 2026-10-30 | 689 | 22 | 667 | 52 | 0.9681 |
| 2026-11-02 | 715 | 14 | 701 | 51 | 0.9804 |
| 2026-11-03 | 692 | 21 | 671 | 46 | 0.9697 |
| 2026-11-04 | 713 | 18 | 695 | 39 | 0.9748 |
| 2026-11-05 | 714 | 14 | 700 | 53 | 0.9804 |
| 2026-11-06 | 713 | 19 | 694 | 45 | 0.9734 |
| Mean per day | 708.6 | 15.3 | 693.3 | 48.3 | 0.9784 |
| Total | 7086 | 153 | 6933 | 483 |   |
| Gap to need |   |   | 166.7 | units per day |   |

**Sheet: OP80 time**

| Where the OP80 nest hours go now |   |   |   |
|---|---|---|---|
| Share of 4 nests x 17 h x 10 days. |   |   |   |
| Use of nest time | Hours | Share | How worked out |
| Tests that passed | 577.747 | 0.8496 | D\_tests |
| Tests that failed E21 (contact) | 13.1611 | 0.0194 | D\_tests |
| Tests that failed E42 (torque) | 27.6278 | 0.0406 | D\_tests |
| Tests that failed E34 (verify) | 1.4153 | 0.0021 | D\_tests |
| Tests that failed E11 (hipot) | 0.0467 | 0.0001 | D\_tests |
| Reseats between attempts | 4.8883 | 0.0072 | Retests x 21 s |
| Changeover between units | 10.8258 | 0.0159 | Units x 5.5 s |
| Nest stops | 10.2333 | 0.015 | D\_stops |
| Idle, no pallet to test | 34.055 | 0.0501 | What is left. Nearly all of it in the first 50 min of each shift, while the oven fills |
| Total | 680 | 1 |   |
| Failed tests and reseats together | 47.1392 | 0.0693 | Idea I-06 claims about 10% of tester time |
| Contact failures by nest | Attempts | E21 fails | E21 rate per attempt |
| Nest 1 | 1956 | 75 | 0.0383 |
| Nest 2 | 1949 | 64 | 0.0328 |
| Nest 3 | 2078 | 304 | 0.1463 |
| Nest 4 | 1941 | 72 | 0.0371 |
| Nests 1, 2 and 4 | 5846 | 211 | 0.0361 |
| Chance of 6 or more E21 in 50 tests, good head |   |   | 0.009 |
| Chance of 6 or more E21 in 50 tests, nest 3 now |   |   | 0.7589 |

**Sheet: OP80 steps**

| OP80 program, R14 against proposed R15 |   |   |   |   |   |
|---|---|---|---|---|---|
| R15 settings are the ones in WI rev K section 7.8. |   |   |   |   |   |
| Step | Name | R14, s | R15, s | Saved, s | What changes |
| 10 | Clamp | 9 | 9 | 0 |   |
| 20 | Scan | 3 | 3 | 0 |   |
| 30 | Hipot | 65 | 6 | 59 | 1,776 V for 1 s in place of 1,480 V for 60 s. Ramp 3 s and discharge 2 s as now. Compliance must clear it |
| 40 | Contact | 8 | 8 | 0 |   |
| 50 | Home | 22 | 22 | 0 |   |
| 60 | Run-in | 48 | 48 | 0 | Four strokes stay (control plan item 11) |
| 70 | Calibrate | 30 | 30 | 0 |   |
| 80 | Torque | 26 | 26 | 0 |   |
| 90 | Verify | 65 | 40 | 25 | Settle 5.0 s to 2.5 s. See sheet Settle |
| 100 | Write | 9 | 9 | 0 |   |
| 110 | Label | 8 | 0 | 8 | Prints while step 100 writes. Adds no time, and no label prints for a unit that fails verify |
| 120 | Release | 7 | 7 | 0 |   |
|   | Total | 300 | 208 | 92 | Seconds for a unit that passes everything |
|   | If hipot stays at 60 s |   | 267 |   | Fallback if Compliance does not clear the 1 s test |
|   | Clamp to mid-calibration | 170 | 111 |   | Used for the temperature at calibration |

**Sheet: Stations**

| Ceiling of each station, now and after |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Ceiling = what the station could do if it always had work. Real output is lower because stops and waits add up. |   |   |   |   |   |   |   |   |   |
| Station | Standard time, s | Transfer, s | Stops in log, min | Stops, s per unit | Ceiling now, per h | Ceiling now, starts per day | Standard time after, s | Ceiling after, per h | Ceiling after, starts per day |
| OP10 load | 46 | 0 | 122.7 | 1.039 | 76.5323 | 1224.52 | 46 | 76.5323 | 1224.52 |
| OP20 gears and grease | 48 | 8 | 310.9 | 2.6325 | 61.3994 | 982.39 | 48 | 61.3994 | 982.39 |
| OP30 magnet bond | 46 | 8 | 241.8 | 2.0474 | 64.2313 | 1027.7 | 46 | 64.2313 | 1027.7 |
| OP60 board and motor | 47 | 8 | 452.1 | 3.8281 | 61.1952 | 979.124 | 47 | 61.1952 | 979.124 |
| OP70 cover | 42 | 8 | 191.1 | 1.6181 | 69.743 | 1115.89 | 42 | 69.743 | 1115.89 |
| OP90 pack | 36 | 8 | 129.2 | 1.094 | 79.8333 | 1277.33 | 36 | 79.8333 | 1277.33 |
| OP40 oven index | 55.7143 |   |   |   | 64.6154 | 1033.85 | 55.7143 | 64.6154 | 1033.85 |
| OP50 tunnel, 10 places | 6 |   |   |   | 600 | 9600 | 42 | 85.7143 | 1371.43 |
| OP80, 4 nests (nest s per unit) | 322.969 |   | 614 | 5.199 | 43.8799 | 745.958 | 214.253 | 65.6181 | 1115.51 |
| Pallet loop, no waiting | 2425.83 |   |   |   | 56.3931 | 902.29 | 2677.11 | 63.2025 | 1011.24 |
| Lowest ceiling |   |   |   |   |   | 745.958 |   |   | 979.124 |
| Starts needed per day at rev K yield |   |   |   |   |   |   |   |   | 884.993 |
| After the changes, the stations and the loop are within a few percent of each other. Sheet Simulation shows which one moves daily output. |   |   |   |   |   |   |   |   |   |
| OP80 nest seconds per unit, R15 | Value |   |   | Basis |   |   |   |   |   |
| Passing test | 208 |   |   | One full program per unit |   |   |   |   |   |
| Share of tests that fail E21 | 0.0361 |   |   | Nest 3 with a new head = the other three nests |   |   |   |   |   |
| Time lost per E21 and reseat | 54 |   |   | Stops at step 040, release 7 s, reseat |   |   |   |   |   |
| Share of units that fail E42 | 0.0244 |   |   | First attempts in data, no retest |   |   |   |   |   |
| Time of an E42 fail | 159 |   |   |   |   |   |   |   |   |
| Changeover | 5.5 |   |   |   |   |   |   |   |   |
| Nest seconds per unit | 214.253 |   |   |   |   |   |   |   |   |

**Sheet: Pallet loop**

| Pallet loop time |   |   |   |
|---|---|---|---|
| Each pallet carries one unit from OP10 to OP90 and back. Units per hour cannot exceed pallets / loop time. |   |   |   |
| Part of the loop, seconds | Now | Rev K | Basis |
| OP10 + OP20 + OP30 | 140 | 140 | Standard times |
| Transfers OP10 to OP30 | 16 | 16 |   |
| Wait for the next oven index | 27.8571 | 27.8571 | Half an index on average |
| Oven | 1560 | 1560 | 26 min, not changed |
| Cooling tunnel T50 | 60 | 420 |   |
| OP60 + OP70 | 89 | 89 |   |
| Transfers OP50 to OP80 | 24 | 24 |   |
| OP80 nest time per unit | 322.969 | 214.253 | Includes fails and retests |
| OP90 | 36 | 36 |   |
| Return to OP10 | 150 | 150 |   |
| Loop time with no waiting, s | 2425.83 | 2677.11 |   |
| Ceiling, units per hour | 56.3931 | 63.2025 |   |
| Loop time with no waiting, min | 40.4304 | 44.6185 |   |
| Loop time as it runs, min | 51.4818 | 50.1467 | Pallets x loading hours / starts per day (Little's law) |
| Waiting per trip, min | 11.0514 | 5.5282 | Now: the OP80 queue. Rev K: waits behind short stops |
| T50, min | Tunnel ceiling, per h | Below oven index rate? |   |
| 1 | 600 | No |   |
| 5 | 120 | No |   |
| 6 | 100 | No |   |
| 7 | 85.7143 | No |   |
| 8 | 75 | No |   |
| 9 | 66.6667 | No |   |
| 10 | 60 | Yes, oven backs up |   |
| 12 | 50 | Yes, oven backs up |   |
| 15 | 40 | Yes, oven backs up |   |
| Longest T50 that keeps up with the oven, min | 9.2857 |   | Ten places, one new pallet every 55.7 s |

**Sheet: Cooling**

| Temperature at calibration and position error |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Housing temperature after t minutes = end temperature + rise x EXP(-t / time constant). The 2024 and 2026 runs set the two time constants. |   |   |   |   |   |   |   |
| T50, min | Fans | Leaves tunnel, °C | At OP80, °C | At calibration, °C | Mean error, deg | Share outside ±1.0° | Sigmas to limit |
| 1 | off | 113.234 | 94.3158 | 74.1 | 1.5482 | 0.9989 | -3.0542 |
| 5 | on | 47.2252 | 42.1461 | 38.4013 | 0.4769 | 0.0018 | 2.9143 |
| 6 | on | 41.1898 | 37.3761 | 34.5643 | 0.3617 | 0.0002 | 3.5559 |
| 7 | on | 36.658 | 33.7945 | 31.6832 | 0.2753 | 0 | 4.0376 |
| 8 | on | 33.2553 | 31.1052 | 29.5199 | 0.2104 | 0 | 4.3993 |
| 9 | on | 30.7003 | 29.0859 | 27.8955 | 0.1616 | 0 | 4.6708 |
| 10 | on | 28.7819 | 27.5696 | 26.6759 | 0.125 | 0 | 4.8748 |
| 15 | on | 24.38 | 24.0906 | 23.8773 | 0.041 | 0 | 5.3426 |
| 20 | off | 32.6515 | 30.628 | 29.136 | 0.1988 | 0 | 4.4634 |
| These are the hottest units: no wait in front of OP80. Row 5 is the first pallets of a shift today. Row 13 is the fan fault rule in WI rev K 7.5. |   |   |   |   |   |   |   |
| Limit at OP80 entry |   |   |   |   |   |   |   |
| Housing, °C | 36 | At calibration | 33.4573 | Mean error | 0.3285 | Sigmas to limit | 3.7409 |
| Check on time constants (slope of LN(T - end temperature), housing, first 10 min with fans and first 20 min without) |   |   |   |   |   |   |   |
| Fans on | 3.4969 | min |   |   |   |   |   |
| Fans off | 8.5093 | min |   |   |   |   |   |

**Sheet: Audit fit**

| Audit position error against temperature at calibration |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| All 317 audited units. Temperature at calibration from each unit's own time out of the oven. |   |   |   |   |   |   |
| Slope, deg per °C | 0.03 |   |   |   |   |   |
| Error at 23 °C, deg | 0.0147 |   |   |   |   |   |
| Scatter (1 sigma), deg | 0.1795 |   |   |   |   |   |
| R squared | 0.7101 |   |   |   |   |   |
| Pull | Pulled | Position fails | Torque fails | Mean temp at calibration, °C | Mean error, deg | Fail rate |
| First five of the shift (SOS) | 100 | 0 | 0 | 23.2178 | 0.029 | 0 |
| Two-hourly (2HR) | 80 | 9 | 1 | 42.5975 | 0.5965 | 0.125 |
| Passed after a retest (RTP) | 137 | 0 | 11 | 34.382 | 0.3543 | 0.0803 |
| All | 317 | 9 | 12 |   |   | 0.0662 |
| Temperature at calibration | Units | Mean error, deg | Outside ±1.0° |   |   |   |
| below 25 °C | 103 | 0.0309 | 0 |   |   |   |
| 25 to 30 °C | 20 | 0.1615 | 0 |   |   |   |
| 30 to 35 °C | 76 | 0.2709 | 0 |   |   |   |
| 35 to 40 °C | 66 | 0.4856 | 0 |   |   |   |
| 40 to 50 °C | 37 | 0.6389 | 1 |   |   |   |
| 50 to 60 °C | 9 | 0.9611 | 3 |   |   |   |
| 60 to 80 °C | 6 | 1.3033 | 5 |   |   |   |
| Two-hourly pulls by time in shift | Units | Mean error, deg | Outside ±1.0° | Mean temp at calibration, °C |   |   |
| 50 min | 20 | 1.011 | 8 | 56.0213 |   |   |
| 2 h 50 min | 20 | 0.406 | 1 | 36.7746 |   |   |
| 4 h 50 min | 20 | 0.4735 | 0 | 38.7332 |   |   |
| 6 h 50 min | 20 | 0.4955 | 0 | 38.8608 |   |   |
| Total | 80 |   | 9 |   |   |   |
| Nest master checks, 20 shifts (values) | Nest 1 | Nest 2 | Nest 3 | Nest 4 | Limit |   |
| Largest reading away from certified, deg | 0.07 | 0.05 | 0.08 | 0.05 | 0.15 |   |
| Mean reading, deg | 0.026 | -0.005 | 0.032 | -0.026 |   |   |

(1 chart on this sheet)

**Sheet: Shipped quality**

| Position error of what we ship now |   |   |   |   |
|---|---|---|---|---|
| Each good unit in the two weeks gets a temperature at calibration and a chance of being outside ±1.0° (sheet D\_units). |   |   |   |   |
| Good units | 6933 |   |   |   |
| Expected outside ±1.0° | 209.191 |   |   |   |
| Share | 0.0302 |   |   |   |
| Per day | 20.9191 |   |   |   |
| 95% range of the share (bootstrap of the audit fit, values) | 0.0238 | 0.0377 |   |   |
| Which units to hold: oven out to last OP80 start | Share of good units | Share of bad units caught | Units in 6 days of stock | Expected bad left in the rest |
| 6 | 0.0138 | 0.42 | 57.6 | 0.0177 |
| 8 | 0.0333 | 0.6805 | 138.6 | 0.01 |
| 9 | 0.0538 | 0.7821 | 223.8 | 0.0069 |
| 10 | 0.0942 | 0.8683 | 391.8 | 0.0044 |
| 12 | 0.2904 | 0.9696 | 1207.8 | 0.0013 |
| Units in 6 days of stock, total | 4159.8 |   | Expected outside ±1.0° | 125.514 |
| Warranty claims by month (values) | Does not close / position | Other |   |   |
| 2025-06 | 2 | 5 |   |   |
| 2025-07 | 3 | 4 |   |   |
| 2025-08 | 2 | 6 |   |   |
| 2025-09 | 1 | 5 |   |   |
| 2025-10 | 3 | 7 |   |   |
| 2025-11 | 4 | 8 |   |   |
| 2025-12 | 3 | 9 |   |   |
| 2026-01 | 3 | 10 |   |   |
| 2026-02 | 4 | 8 |   |   |
| 2026-03 | 2 | 7 |   |   |
| 2026-04 | 3 | 6 |   |   |
| 2026-05 | 3 | 5 |   |   |
| 2026-06 | 6 | 5 |   |   |
| 2026-07 | 9 | 6 |   |   |
| 2026-08 | 11 | 4 |   |   |
| 2026-09 | 12 | 6 |   |   |
| 2026-10 | 14 | 8 |   |   |
| Mean, Jun 2025 to May 2026 | 2.75 | 6.6667 |   |   |
| Mean, Jun to Oct 2026 | 10.4 | 5.8 |   |   |

**Sheet: Settle**

| Verify step: reading error for a chosen settle time |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Change B4 to test another setting. Readings come from the trace (D\_trace). Moving down, the shaft hangs 0.7 to 1.0° high, then drops. |   |   |   |   |   |   |
| Settle time, s | 2.5 |   |   |   |   |   |
| Points outside ±0.5° | 0 |   |   |   |   |   |
| Latest time to settle, s | 1.95 |   |   |   |   |   |
| Serial | Point | Command, deg | Error at settle time, deg | Error at 1.0 s, deg | Settled after move, s (values) | Outside ±0.5°? |
| 4187412 | 1 | 0 | 0.1 | 0.08 | 0 | 0 |
| 4187412 | 2 | 22.5 | 0.1 | 0.11 | 0.45 | 0 |
| 4187412 | 3 | 45 | 0.09 | 0.09 | 0.45 | 0 |
| 4187412 | 4 | 67.5 | 0.14 | 0.14 | 0.55 | 0 |
| 4187412 | 5 | 90 | 0.14 | 0.12 | 0.55 | 0 |
| 4187412 | 6 | 67.5 | 0.14 | 0.91 | 1.75 | 0 |
| 4187412 | 7 | 45 | 0.14 | 0.9 | 1.9 | 0 |
| 4187412 | 8 | 22.5 | 0.04 | 0.81 | 1.7 | 0 |
| 4187412 | 9 | 0 | 0.08 | 0.86 | 1.65 | 0 |
| 4187412 | 10 | 45 | 0.09 | 0.09 | 0.55 | 0 |
| 4187430 | 1 | 0 | 0.05 | 0.04 | 0 | 0 |
| 4187430 | 2 | 22.5 | 0.09 | 0.08 | 0.55 | 0 |
| 4187430 | 3 | 45 | 0.1 | 0.1 | 0.5 | 0 |
| 4187430 | 4 | 67.5 | 0.08 | 0.08 | 0.45 | 0 |
| 4187430 | 5 | 90 | 0.11 | 0.1 | 0.5 | 0 |
| 4187430 | 6 | 67.5 | 0.02 | 0.71 | 1.6 | 0 |
| 4187430 | 7 | 45 | 0.15 | 0.83 | 1.7 | 0 |
| 4187430 | 8 | 22.5 | 0.12 | 0.8 | 1.9 | 0 |
| 4187430 | 9 | 0 | 0.12 | 0.82 | 1.6 | 0 |
| 4187430 | 10 | 45 | 0.06 | 0.07 | 0.5 | 0 |
| 4187455 | 1 | 0 | 0.08 | 0.07 | 0 | 0 |
| 4187455 | 2 | 22.5 | 0.11 | 0.1 | 0.5 | 0 |
| 4187455 | 3 | 45 | 0.1 | 0.11 | 0.55 | 0 |
| 4187455 | 4 | 67.5 | 0.07 | 0.08 | 0.5 | 0 |
| 4187455 | 5 | 90 | 0.1 | 0.11 | 0.5 | 0 |
| 4187455 | 6 | 67.5 | 0.05 | 0.88 | 1.6 | 0 |
| 4187455 | 7 | 45 | 0.12 | 0.95 | 1.95 | 0 |
| 4187455 | 8 | 22.5 | 0.1 | 0.94 | 1.75 | 0 |
| 4187455 | 9 | 0 | 0.14 | 0.97 | 1.65 | 0 |
| 4187455 | 10 | 45 | 0 | -0.03 | 0.5 | 0 |
| Points outside ±0.5° at 1.0 s | 12 |   |   |   |   |   |

**Sheet: Hipot**

| Hipot: leakage and trip current at the two voltages |   |   |   |
|---|---|---|---|
| Leakage through insulation capacitance rises in step with voltage. Voltage and time options: to be cleared by Compliance against the UL file. |   |   |   |
| Item | 60 s test now | 1 s test | Basis |
| Voltage, V AC | 1480 | 1776 | 1,000 V + 2 x 240 V. Common agency rule: 1 s at 120% of the 60 s voltage |
| Time, s | 60 | 1 |   |
| Mean leakage, mA | 3.6981 | 4.4377 | Data, then scaled |
| Spread (1 sigma), mA | 0.1522 | 0.1826 |   |
| Highest good reading, mA | 4.22 | 5.064 |   |
| Trip setting, mA | 4.5 | 5.4 | Same insulation fault trips both |
| Low limit (open lead), mA | 2 | 2.4 |   |
| False trips at that setting | 0 | 0 |   |
| False trips at 1,776 V if the trip stays at 4.5 mA |   | 0.3666 | About one good unit in three would fail |

… (12 more sheets in the original file: Retests, Oven, Pallets, Plan and cost, Simulation, Sim listing, D\_units, D\_tests, D\_audit, D\_trace, D\_stops, D\_profiles)

## WI-6-0412\_revK\_DRAFT\_Line6\_AV-40.docx

[Open the file](output/WI-6-0412_revK_DRAFT_Line6_AV-40.docx) · Word document, 52 KB

**Line 6: AV-40 inlet actuator. Assembly, magnet cure and end-of-line test**

| **Owner**                              | **Approved**                                                                                                   | **Plant**           | **Supersedes**                      |
|----------------------------------------|----------------------------------------------------------------------------------------------------------------|---------------------|-------------------------------------|
| Manufacturing Engineering, N. Crawford | Production L. Richards, Quality L. Castillo, Compliance A. RodriguezRodriguez. Approval of revision K: pending | Minneapolis, Line 6 | Revision H, 2026-06-29J, 2026-08-24 |

**Draft for approval.** All changes from revision J are tracked. Appendix C lists each one with its reason. Delete this block when the revision is issued.

**Still open before release:**

> a) Compliance has not cleared the hipot change (5.2 step 2, 7.8 step 030, 8 step 2). If it is not cleared, step 030 and the challenge keep the revision J values: 1,480 V AC, 60 s, trip 4.5 mA, low limit 2.0 mA. The program then takes 267 s.
>
> b) Program R15 has not been written or tried. The trial must show that every verify point settles by 2.2 s after the move.
>
> c) CP-AV40 revision E and the matching change to QP-8-021 have not been issued.
>
> d) Challenge box HV-2 must be confirmed for 1,776 V AC and a 5.4 mA trip.
>
> e) A logger run must confirm cooling with the fans on.

#### 1. Purpose and scope

This instruction covers every operation on Line 6 from loading the housing on the pallet to packing the tested actuator. It applies to all AV-40 part numbers (AV-40-120 and AV-40-240). Both are built and tested to the 240 V rating.

The AV-40 turns the air inlet baffle in livestock and poultry barns. It is a line-voltage actuator with a brushless motor, a four-stage steel gear train and a magnet on the output shaft that a sensor on the circuit board reads for position. The output shaft is captive in the housing from OP20 onward. The magnet carrier is larger than the bearing bore, so the magnet is bonded after the shaft is in place.

#### 2. References

| **Document**             | **Title**                                                 |
|--------------------------|-----------------------------------------------------------|
| CP-AV40 rev DE           | Control plan, AV-40                                       |
| EP-238 TDS               | Corvane EP-238 magnet bonding epoxy, technical data sheet |
| AV40_EOL_R14AV40_EOL_R15 | OP80 tester program                                       |
| QP-8-021                 | Outgoing audit                                            |
| ML-06                    | Line 6 maintenance list                                   |

#### 3. Equipment

| **Station** | **Equipment**                                                                                                         | **Set-up data**                                                               |
|-------------|-----------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------|
| OP10        | Manual load bench, scanner                                                                                            | Standard time 46 s                                                            |
| OP20        | Gear train placement and grease dispense                                                                              | Standard time 48 s. Grease 2.4 g ± 0.2 g                                      |
| OP30        | Epoxy dispense and magnet placement                                                                                   | Standard time 46 s. EP-238 0.11 g ± 0.02 g                                    |
| OP40        | Indexing tunnel oven, 28 pallet positions in single file                                                              | Air 125 °C ± 3 °C. Dwell 26 min. One index every 55.7 s                       |
| OP50        | Cooling tunnel, 10 pallet positions, fans FN-1 and FN-2, release timer T50 (0 to 20 min per pallet)                   | Fans OFF.ON. T50 = 17 min                                                     |
| OP60        | Robot: circuit board, motor and 6 screws                                                                              | Standard time 47 s                                                            |
| OP70        | Cover, gasket and 4 screws                                                                                            | Standard time 42 s                                                            |
| OP80        | End-of-line tester, 4 nests fed from one queue. Each nest has its own hipot channel (0 to 5 kV AC, trip 0.1 to 20 mA) | Program AV40_EOL_R14.AV40_EOL_R15. Nominal time 208 s. Queue holds 14 pallets |
| OP90        | Manual unload and pack                                                                                                | Standard time 36 s                                                            |
| Conveyor    | Pallet loop with RFID reader at each station                                                                          | OP90 to OP10 return, 150 s                                                    |

Pallets travel in a closed loop. The pallet carries one actuator from OP10 to OP90 and then returns empty to OP10. The line is set up for 48 pallets.pallets and needs at least 46 in service (section 6).

#### 4. Safety

> 1\. Oven exit parts are above 120 °C. Wear gloves rated for heat when handling any pallet between OP40 and OP60.
>
> 2\. OP80 applies high voltage.voltage, up to 1,776 V AC. The nest hood interlock must be closed. Do not defeat it. Only trained testers may reset an E11 failure.
>
> 3\. Follow the lockout sheet at each station before reaching into the guard. The cooling tunnel fans run all shift. Lock out disconnect DS-50 before reaching into the tunnel.
>
> 4\. Uncured EP-238 can irritate skin. Wear nitrile gloves at OP30.

#### 5. Start and end of shift

##### 5.1 Hours

Line 6 runs two shifts, 06:00 to 14:30 and 15:00 to 23:30, Monday to Friday. Relief operators cover breaks and lunch, so the line does not stop for them.

##### 5.2 Start of shift

> 1\. Confirm oven air reads 125 °C ± 3 °C at all three zones. Check that fans FN-1 and FN-2 are running and that T50 reads 7 min.
>
> 2\. At each OP80 nest, plug in challenge box HV-2. Run the hipot step at 1,4801,776 V AC for 601 s. The box must trip the tester at the 4.55.4 mA setting. Record the result. Do not run a nest that fails the challenge.
>
> 3\. Run master unit M-017 in each nest. The reading must be within ±0.15° of the certified value.
>
> 4\. Test the units left in the OP80 queue first, then release new units in the order they arrive.
>
> 5\. Quality pulls the first five good units off OP80 for audit from the first pallets that leave the oven in this shift (section 9).

##### 5.3 End of shift

> 1\. Stop loading at OP10 30 min before the end of the shift so that the oven runs empty.
>
> 2. Keep OP60 and OP70 running until the oven is empty, for up to 10 min after the shift ends. The oven cannot empty if the cooling tunnel is full.
>
> 2.3. Leave pallets that have passed the oven where they are. The next shift finishes them.
>
> 3.4. Do not leave any pallet in the oven between shifts.
>
> 5. Leave FN-1 and FN-2 running for at least 10 min after the last pallet leaves the oven.

#### 6. Pallets

> 1\. Check locating bushings every month. When bushing wear reaches 0.04 mm, fit a bushing kit (PB-06) on the next Saturday. Put a pallet on hold when bushing wear is above 0.05 mm.
>
> 2\. Enter held pallets in the pallet register. Fit the kit on the next Saturday and return the pallet to the line.
>
> 3\. Let pallets queue in front of OP80. Keep them in order of arrival.
>
> 4. Keep at least 46 pallets in service. Count them at the start of each week. If there are fewer than 46, tell Manufacturing Engineering the same day.

#### 7. Operations

##### 7.1 OP10 Load housing

> 1\. Scan the traveller. The controller links the serial number to the pallet.
>
> 2\. Place the housing on the pallet with the connector toward the operator. Push down until both dowels seat.
>
> 3\. Check the bearing bore for chips. Press the two green buttons to release.

##### 7.2 OP20 Gear train and grease

> 1\. The station places the output shaft and gears in order 1 to 4 and dispenses grease at three points.
>
> 2\. The camera checks for all gears and grease. On a miss, remove the pallet at the OP20 spur and correct by hand.
>
> 3\. Purge the grease nozzle when the station asks.

##### 7.3 OP30 Magnet bond

> 1\. The station dispenses 0.11 g of EP-238 into the carrier and places the magnet to the pallet datum.
>
> 2\. Change the mixer tip every 4 h or when the bead camera rejects two parts in a row.
>
> 3\. Send the pallet to the oven within 20 min of dispensing.

##### 7.4 OP40 Cure

> 1\. The oven takes one pallet at each index. If no pallet is waiting, the position stays empty.
>
> 2\. Dwell is 26 min at 125 °C air. The magnet bond line must be at 120 °C or above for at least 12 min.
>
> 3\. No part may go above 130 °C (magnet grade limit).
>
> 4\. If the oven stops for more than 10 min with parts inside, hold those serial numbers for Quality.
>
> 5. The oven stops when the cooling tunnel is full. Clear the stop at OP60 or OP70 first.

##### 7.5 OP50 Cool

> 1\. Pallets pass through the cooling tunnel with FN-1 and FN-2 switched off.running.
>
> 2\. T50 releases each pallet to OP60 after 17 min. Do not set T50 above 9 min while the fans run. The tunnel holds ten pallets, and a longer time stops the oven.
>
> 3. Measure the output side of the housing on the next pallet to enter an OP80 nest, at 50 min, 2 h 50 min, 4 h 50 min and 6 h 50 min into the shift. It must be 36 °C or less. Record it on the shift sheet.
>
> 4. If a fan stops or a housing is above 36 °C, set T50 to 20 min and call Maintenance. The line will run slower. Do not test a unit until its housing is 36 °C or less. Hold the units tested since the last good check for Quality.
>
> 5. Return T50 to 7 min when both fans run and three pallets in a row are 36 °C or less.

##### 7.6 OP60 Circuit board and motor

> 1\. The robot places the board and motor and drives six screws to 1.1 N·m ± 0.1 N·m.
>
> 2\. On a screw torque-angle reject, remove the pallet at the OP60 spur. Use a new screw. Do not drive the same hole more than twice.

##### 7.7 OP70 Cover

> 1\. The station places the gasket and cover and drives four screws to 1.4 N·m ± 0.1 N·m.
>
> 2\. Check that the gasket is not pinched at the cable gland.

##### 7.8 OP80 End-of-line test

The free nest takes the next pallet in the queue. The program AV40_EOL_R15 runs the steps below in order. Nominal time is 300 s.208 s for a unit that passes every step.

| **Step**       | **What happens**                                                                  | **Limit**      | **Fail code** |
|----------------|-----------------------------------------------------------------------------------|----------------|---------------|
| 1 Clamp        | Nest lifts and clamps the pallet. Probe head engages.                             |                |               |
| 2 Scan         | Reads serial number and loads the recipe.                                         |                |               |
| 3 Hipot        | 1,480 V AC, line and neutral tied, to ground. Ramp 3 s, hold 60 s, discharge 2 s. | Trip 4.5 mA    | E11           |
| 4 Contact      | Contact resistance on all signal probes, then power-up.                           | 150 mΩ max     | E21           |
| 5 Home         | Drives to both end stops.                                                         |                |               |
| 6 Run-in       | Four full strokes against a light brake.                                          | 0.35 to 0.50 A |               |
| 7 Calibrate    | Writes zero and span for the position sensor.                                     |                |               |
| 8 Stall torque | Against the torque arm at 45°.                                                    | 41 N·m min     | E42           |
| 9 Verify       | Ten positions, up then down. Waits 5.0 s at each before reading.                  | ±0.5°          | E34           |
| 10 Write       | Stores serial number and calibration. Locks the memory.                           |                |               |
| 11 Label       | Prints the label and waits for it.                                                |                |               |
| 12 Release     | Probe head retracts. Pallet goes to OP90.                                         |                |               |

[TABLE]

> 1. Steps 100 and 110 carry the same PAR number and run together. They start only after step 090 has passed, so a unit that fails verify never gets a label. Step 120 waits for both.
>
> 2. On a fail the program stops at the failing step and goes to step 120, as in R14. A permitted second attempt restarts from step 010.
>
> 3. The line controller allows two attempts. Section 8 says which fail codes may use the second.
>
> 4. All four nests run the same program. Settings not listed here stay as in R14.

##### 7.9 OP90 Unload and pack

> 1\. For a good unit, apply the label, fit the cable bag and pack.
>
> 2\. For a rejected unit, apply the red tag with the fail code and place it on the repair cart.
>
> 3\. Press release to send the empty pallet back to OP10.

#### 8. OP80 failures

> 1\. When a unit fails,fails E21, open the hood and reseat the unit on the pallet and the connector in the probe head. Run the full program once more in the same nest.
>
> 2\. Run the full program again in the same nest.When a unit fails E11, E34 or E42, do not test it again. Release the pallet to OP90 as a reject.
>
> 3\. A unit may have threetwo attempts in total. A good unit that passes on anythe first attempt, or on the second attempt is a good unit.after an E21.
>
> 4\. After three failures,a second failure with any code, release the pallet to OP90 as a reject.
>
> 5. If a nest gives six or more E21 failures in 50 tests, stop that nest and call Maintenance. Change the contact probe head and run master unit M-017 before restart.
>
> 6. Change each contact probe head at 30,000 cycles, whatever its failure rate.

| **Code** | **Meaning**                            | **Usual finding at repair bench** |
|----------|----------------------------------------|-----------------------------------|
| E11      | Hipot current above trip, or breakdown | Pinched lead, debris on board     |
| E21      | Contact resistance high or no power-up | None found, or bent connector pin |
| E34      | Verify position outside limit          | None found, or damaged magnet     |
| E42      | Stall torque low                       | Weak motor, gear train friction   |

| **Code** | **Meaning**                            | **Usual finding at repair bench** | **What to do**                                                     |
|----------|----------------------------------------|-----------------------------------|--------------------------------------------------------------------|
| E11      | Hipot current above trip, or breakdown | Pinched lead, debris on board     | Reject. No retest. Only a trained tester opens and resets the nest |
| E21      | Contact resistance high or no power-up | None found, or bent connector pin | Reseat and test once more                                          |
| E34      | Verify position outside limit          | None found, or damaged magnet     | Reject. No retest                                                  |
| E42      | Stall torque low                       | Weak motor, gear train friction   | Reject. No retest                                                  |

#### 9. Outgoing audit

> 1\. Each shift, Quality pulls the first five good units off OP80 at the start of eachfrom the first pallets that left the oven in that shift (code SOS).OV5). Do not take units that stood in the OP80 queue from the shift before. Those units were cold when they were calibrated.
>
> 2\. Quality also pulls one unit every two hours, at 50 min, 2 h 50 min, 4 h 50 min and 6 h 50 min into the shift (code 2HR).
>
> 3\. Quality pulls unitsevery fifth unit that passed after a failedon its second attempt (code RTP): all E34 and E42, every fifth of the rest.RTP).
>
> 4\. Units stand in the audit room until the next working day and are then tested per QP-8-021. Position must be within ±1.0° and stall torque 40 N·m or more.
>
> 5\. Any audit failure goes to repair. Quality enters the result in the audit log. After a position failure, check the housing temperature record and hold the units tested since the last good check (7.5 step 3).

#### 10. Records

Pallet tracking and OP80 results are kept on the line server for seven years. Challenge box andbox, master unit and housing temperature checks are kept with the shift sheet. The audit log is kept by Quality.

#### Appendix A. Parameter table

| **Parameter**               | **Set value**                          | **Set at**          |
|-----------------------------|----------------------------------------|---------------------|
| Oven air                    | 125 °C ± 3 °C                          | OP40 panel          |
| Oven dwell                  | 26 min (index 55.7 s)                  | OP40 panel          |
| Tunnel fans FN-1, FN-2      | OFFON                                  | Disconnect DS-50    |
| T50 tunnel release          | 17 min (9 min maximum with fans on)    | Line controller     |
| Housing temperature at OP80 | 36 °C max, four checks per shift       | Contact thermometer |
| T50 with a fan fault        | 20 min                                 | Line controller     |
| Hipot voltage               | 1,4801,776 V AC, 60 Hz                 | R14R15 step 3030    |
| Hipot ramp and discharge    | 3 s and 2 s                            | R15 step 030        |
| Hipot hold                  | 601 s                                  | R14R15 step 3030    |
| Hipot trip                  | 4.55.4 mA                              | R14R15 step 3030    |
| Hipot low limit             | 2.4 mA                                 | R15 step 030        |
| Contact limit               | 150 mΩ                                 | R14R15 step 4040    |
| Run-in                      | 4 strokes                              | R14R15 step 6060    |
| Stall torque limit          | 41 N·m                                 | R14R15 step 8080    |
| Verify settle               | 5.02.5 s per position                  | R14R15 step 9090    |
| Verify limit                | ±0.5°                                  | R14R15 step 9090    |
| Label print                 | Runs with step 100 (PAR 1)             | R15 step 110        |
| Attempts at OP80            | 32 (second attempt after E21 only)     | Line controller     |
| Probe head change           | 30,000 cycles, or six E21 in 50 tests  | Nest counter        |
| Pallets in loop             | 4848. At least 46 in service           | Pallet register     |
| Bushing wear                | Fit kit at 0.04 mm. Hold above 0.05 mm | Pallet register     |
| Loading stop                | 30 min before end of shift             | OP10                |

#### Appendix B. Revision history

| **Rev** | **Date**          | **Change**                                                                                                                                                                                                                               | **By**                    |
|---------|-------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------|
| E       | 2025-10-06        | Nest 4 added at OP80. Program R13.                                                                                                                                                                                                       | B. Johnston               |
| F       | 2026-01-19        | Stall torque limit raised from 40 to 41 N·m. Program R14.                                                                                                                                                                                | J. Reid                   |
| G       | 2026-04-20        | OP50 fans FN-1 and FN-2 switched off (energy project E-118). Units cool on the conveyor ahead of OP80.                                                                                                                                   | B. Johnston               |
| H       | 2026-06-29        | Loading stop added to 5.3 so that the oven runs empty at shift end.                                                                                                                                                                      | L. Richards               |
| J       | 2026-08-24        | Pallet hold rule and bushing wear limit added to section 6.                                                                                                                                                                              | V. Phillips               |
| K       | Draft, 2026-11-16 | OP50 fans back on, T50 = 7 min. Program R15: 1 s hipot, 2.5 s verify settle, label with write step. One retest, E21 only. Pallet count and bushing rule. Audit pull moved to the first pallets out of the oven. Full list in Appendix C. | To be entered at approval |

#### Appendix C. Changes from revision J

| **Section**      | **Change**                                                                                            | **Reason**                                                                                                        |
|------------------|-------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------|
| 3, 7.5, App. A   | Fans FN-1 and FN-2 on. T50 from 1 to 7 min, 9 min at most                                             | Units reached OP80 warm, were calibrated warm, and read up to 1.67° off when cold. About 3% shipped outside ±1.0° |
| 7.5              | Housing temperature check at OP80, four times a shift. Rule for a fan fault                           | Shows that the cooling works. At 20 min the tunnel cools units enough without fans                                |
| 4                | Hipot voltage named. Lockout of DS-50                                                                 | Higher test voltage. Fans now run all shift                                                                       |
| 5.2, 7.8, App. A | Hipot from 1,480 V for 60 s to 1,776 V for 1 s. Trip from 4.5 to 5.4 mA, low limit from 2.0 to 2.4 mA | Saves 59 s. Both current limits rise with the voltage. Needs Compliance clearance                                 |
| 7.8, App. A      | Verify settle from 5.0 to 2.5 s                                                                       | Saves 25 s. Traced units settle by 1.95 s on downward moves. 1.0 s is too short                                   |
| 7.8, App. A      | Label prints with the write step                                                                      | Saves 8 s. No label for a unit that fails verify                                                                  |
| 7.8              | Step numbers, settings, PAR numbers and times added to the step table. Nominal time from 300 to 208 s | Gives the programmer one source for R15                                                                           |
| 8, App. A        | One retest, for E21 only. Was three attempts for any code                                             | 30% of audited units that passed after an E42 were under 40 N·m. Contact failures pass after a reseat             |
| 8, App. A        | Nest alarm at six E21 in 50 tests. Probe head change at 30,000 cycles                                 | Nest 3 ran to 38,415 cycles with four times the E21 rate of the others                                            |
| 3, 6, App. A     | At least 46 pallets in service. Bushing kit at 0.04 mm                                                | Pallets limit the line once the test is faster. Ten were on hold in November                                      |
| 5.3              | OP60 and OP70 run on until the oven is empty. Fans run 10 min after the last pallet leaves the oven   | With 7 min in the tunnel, a full tunnel could trap pallets in the oven overnight                                  |
| 7.4              | What to do when a full tunnel stops the oven                                                          | New with a longer T50                                                                                             |
| 5.2, 9           | Five start-of-shift audit units come from the first pallets out of the oven (code OV5, was SOS)       | Units from the cold queue always pass and hide the position error                                                 |
| 9                | RTP pull covers E21 only. Hold rule after a position failure                                          | E34 and E42 units are no longer retested                                                                          |
| 2, 10            | CP-AV40 rev E, program R15, housing temperature record                                                | Follow from the changes above                                                                                     |
