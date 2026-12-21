# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LG-40\_WI-014\_RevD\_Numbers.xlsx

[Open the file](output/LG-40_WI-014_RevD_Numbers.xlsx) · Excel workbook, 54 KB

**Sheet: Summary**

| LG-40: getting from 8 a week to 12 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Backs up WI-014 Rev D. Ticket #1187. |   |   |   |   |   |   |   |
| Rev D should give about 14 a week with the same hours. We need 12. |   |   |   |   |   |   |   |
|   |   | Now (Rev C) | After (Rev D) |   |   |   |   |
| Finished units per week |   | 8 | 13.9223 |   |   |   |   |
| James, minutes per unit, all in |   | 117.587 | 67.5673 |   |   |   |   |
| first time through, hands |   | 53 | 56 |   |   |   |   |
| waiting on a machine with nothing to do |   | 39 | 6 |   |   |   |   |
| repairs and repeat tests |   | 25.5865 | 5.5673 |   |   |   |   |
| Passes first time |   | 0.7115 | 0.9207 |   |   |   |   |
| Bench, minutes per unit |   | 120 | 86.0769 |   |   |   |   |
| Most the bench could build per week |   | 11.9892 | 16.7142 |   |   |   |   |
| What holds us up | James and the test stand. Sara and Willie already build faster than he can test. |   |   |   |   |   |   |
| Where his time goes | Of 118 minutes a unit, 39 is standing by a machine and 26 is repairs and retests. 30 of 104 units failed first time, and gland leaks alone took 56% of the repair time. |   |   |   |   |   |   |
| What fixes it | Two things, and we need both: overlap the waiting at the stand, and stop the failures at the bench. Either one alone falls short of 12 (What-if sheet). |   |   |   |   |   |   |
| How much room | About 11 minutes a unit. If the fixes stop only half the failures I expect, it is 12.5 a week, which ends at about 91 by Dec 4. Having Sara or Willie fit the lid (step 135 allows it) would make that up. If they stop none, it is 11.3. |   |   |   |   |   |   |
| Thanksgiving | Closed Thursday Nov 26, the other weeks have to average 12.5 a week, and about 13 once you allow for a slow first two weeks. The week-by-week plan gets to 96 with room for about 6 more. |   |   |   |   |   |   |
| Cost | About \$420, mostly a second torque driver. My guess at prices, not quotes. |   |   |   |   |   |   |
| TS-014 | Every requirement met. Leak, stall and limit tests are the same as before. Travel goes from 10 cycles to the 5 the spec asks for. |   |   |   |   |   |   |
| What is measured and what is not | Step times are from six units and failures from 104. How many failures the fixes stop, and the few minutes the new checks take, are my estimates. They are yellow on Inputs. |   |   |   |   |   |   |
|   |   |   |   | Chart data, James min per unit |   |   |   |
|   |   |   |   |   | Hands, first time | Waiting | Repairs and retests |
|   |   |   |   | Now (Rev C) | 53 | 39 | 25.5865 |
|   |   |   |   | After (Rev D) | 56 | 6 | 5.5673 |

(1 chart on this sheet)

**Sheet: Changes**

| What each change saves and why |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Minutes per unit. Taken in this order, so nothing is counted twice. A minus means the change costs time. |   |   |   |   |   |   |   |   |   |
| # | Change | WI-014 step | Why | James saves | Bench saves | James min per unit after | Units/week after | TS-014 | How solid |
|   | Rev C today |   |   |   |   | 117.587 | 8 |   |   |
| 1 | Run 5 travel cycles, not 10 | 120 | All 6 travel failures this summer came by cycle 3. The spec asks for 5. | 12 | 0 | 105.587 | 8.9092 | 2.4 | Measured |
| 2 | Do the label, traveler and box while travel runs | 120, 160 | 12 minutes of standing there, with the desk next to the stand. James stays in reach of the stop button. | 8 | 0 | 97.5865 | 9.6396 | 3.5 | Measured |
| 3 | Do the radio check while the leak test runs | 140, 150 | The spec allows it with the box under pressure, motor inhibited. | 7 | 0 | 90.5865 | 10.3845 | 3.4 | Measured |
| 4 | Move the leak test off the stand, load the next unit during the hold | 140 | LT-1 is on a cart. Frees the stand and James for the last 8 minutes. Less 1.5 min to move it, and the last unit each day still waits. | 4.5 | 0 | 86.0865 | 10.9273 | 2.6, 3.3 | Part estimate |
| 5 | Fit the lid once, after stall trip | 90, 110, 135 | Today it goes on at the bench, comes off and goes back on at the stand. The spec allows 2.3 to 2.5 with the lid off. | 2 | 5 | 84.0865 | 11.1872 | 3.2, 3.3 | Measured |
| 6 | After a repair, repeat only what TS-014 asks for | 5.4 | Rev C restarts everything at 100. A pinched gasket cost 70 min of retest; the spec asks for the leak test only. Repair minutes unchanged. | 4.1635 | 0 | 79.9231 | 11.77 | 4 | Calculated |
| 7 | Torque the glands, check them with the clear lid before wiring | 40, 45 | 12 gland leaks, about 2 hours each. More than half of James's repair and retest time. Rev C just says "snug". | 10.8923 | -8.5769 | 69.0308 | 13.6271 | 5, 2.6 | Estimate |
| 8 | Label the switch leads, torque and tug TB1, light check | 30, 50, 80 | 5 units had open and closed swapped: same black and blue wires on both. 2 had a loose conductor. | 1.8462 | -3.5 | 67.1846 | 14.0016 | 5, 2.3 | Estimate |
| 9 | Two-pass star pattern on the lid | 135 | 5 pinched gaskets. Rev C goes clockwise at full torque. Costs a little more than it saves, but the spec requires it. | -0.6587 | 0 | 67.8433 | 13.8657 | 5 | Estimate |
| 10 | Torque and paint-mark the limit brackets | 110 | 3 brackets slid during travel. Rev C gives no value. Costs a little more than it saves, but the spec requires it. | -0.6779 | 0 | 68.5212 | 13.7285 | 5 | Estimate |
| 11 | Name the right firmware file | 15 | Rev C still says v3.1. TS-014 has required v3.2.1 since May 18. | 1.4538 | 0 | 67.0673 | 14.0261 | 2.1 | Estimate |
| 12 | Check battery voltage before travel | 120 | The spec requires 12.6 V at rest at the start. Rev C never checks it there. | -0.5 | 0 | 67.5673 | 13.9223 | 2.2 | Estimate |
| 13 | Kit three at a time | 10 | Pulling two on one list took 8.5 min each, against 14.5 for singles. Three sets is all the cart takes. | 0 | 6 | 67.5673 | 13.9223 |   | Measured |
| 14 | Flash boards on the mat, ahead | 15 | 9 minutes of progress bar. The board runs off USB. | 0 | 9 | 67.5673 | 13.9223 | 2.1 | Measured |
| 15 | Charge batteries ahead on the 4-bay charger | 10, 80 | 26 minutes on a clip lead in the box. The charger is already on the shelf. | 0 | 26 | 67.5673 | 13.9223 | 2.2 | Measured |
|   | Rev D |   |   | 50.0192 | 33.9231 | 67.5673 | 13.9223 |   |   |
|   | Check: running total less "Time after" |   |   |   |   | 0 |   |   |   |
|   | Check: bench saving less (now - after) |   |   |   | 0 |   |   |   |   |
| Changes 13 to 15 do not add output by themselves, because the bench is not what holds us up. They pay for the new bench checks and keep the bench ahead of James. |   |   |   |   |   |   |   |   |   |
| Units/week after depends on the order the changes are listed. The minutes are the better guide to which ones matter. |   |   |   |   |   |   |   |   |   |

**Sheet: Time now**

| Where the time goes now, Rev C (minutes per unit) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Under Rev C the person stays with the unit, so waiting counts as their time. |   |   |   |   |   |   |
| Step | What | Who | Hands | Wait | Total | Note |
| 10 | Pull parts for one unit from stockroom | Builder | 14.5 | 0 | 14.5 |   |
| 20 | Drive module to base plate, 4x M8 | Builder | 8 | 0 | 8 |   |
| 30 | Mount limit switches and brackets | Builder | 9 | 0 | 9 |   |
| 40 | Fit glands, pull cables W1-W5 into box | Builder | 11 | 0 | 11 |   |
| 50 | Strip, ferrule, land 14 wires on TB1 | Builder | 23 | 0 | 23 |   |
| 60 | Mount controller board, plug J1-J4 | Builder | 7 | 0 | 7 |   |
| 70 | Flash firmware, write serial no. | Builder | 2.5 | 9 | 11.5 | Progress bar |
| 80 | Install battery, charge to 12.8 V | Builder | 4 | 26 | 30 | Battery charges inside the box, lid off |
| 90 | Gasket and lid | Builder | 6 | 0 | 6 |   |
|   | Builder total | Builder | 85 | 35 | 120 |   |
| 100 | Load on test stand, hook up | James | 6 | 0 | 6 |   |
| 110a | Take lid off | James | 3 | 0 | 3 | Lid the builder just fitted comes off |
| 110b | Trim open and closed limits | James | 6 | 0 | 6 |   |
| 110c | Put lid back on | James | 5 | 0 | 5 | Second time the lid goes on |
| 120 | Travel test, 10 cycles loaded | James | 2 | 24 | 26 | 10 cycles. TS-014 asks for 5 |
| 130 | Stall trip check | James | 6 | 0 | 6 |   |
| 140 | Leak test | James | 5 | 15 | 20 | 5 min settle, 10 min hold |
| 150 | Radio pairing with the app | James | 7 | 0 | 7 |   |
| 160a | Print label, fill in traveler, make up box and foam | James | 8 | 0 | 8 | Could be done while a machine runs |
| 160b | Stick label, look it over, box it | James | 5 | 0 | 5 |   |
|   | James, first time through | James | 53 | 39 | 92 |   |
|   | Repairs and repeat tests, averaged over every unit | James | 25.5865 |   | 25.5865 | 30 of 104 units failed first time. See Failures |
|   | James total per unit | James |   |   | 117.587 |   |
|   | Check against the log |   |   |   | Value |   |
|   | What 17 h should give by the minutes, units/week |   |   |   | 8.6745 |   |
|   | What the log shows, units/week |   |   |   | 8 | 104 units in 13 weeks |
|   | Log as a share of the minutes |   |   |   | 0.9222 | Same factor is used for the Rev D forecast |
|   | Most Sara and Willie could build under Rev C, units/week |   |   |   | 11.9892 | Right at 12, with nothing spare, even if James were free |
|   | So the limit today is |   |   |   | James and the stand | Matches the four or five units James sees waiting |

**Sheet: Time after**

| What it should take under Rev D (minutes per unit) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| "Wait left" is waiting with no other job to fill it. |   |   |   |   |   |   |   |   |
| Step | What | Who | Hands | Machine runs | Filled with other work | Wait left | Person time | How worked out |
| 10 | Kit three units at once, batteries on charger | Builder | 8.5 | 0 | 0 | 0 | 8.5 | Measured on a pull of two (8.5 each). Three should be a little better; not counted |
| 15 | Flash board on the mat (was 70) | Builder | 2.5 | 9 | 9 | 0 | 2.5 | Builder goes on to 20 to 40 while it runs |
| 20 | Drive module to base plate | Builder | 8 | 0 | 0 | 0 | 8 | No change |
| 30 | Limit switches, brackets, lead labels | Builder | 10 | 0 | 0 | 0 | 10 |   |
| 40 | Glands, torqued | Builder | 13 | 0 | 0 | 0 | 13 |   |
| 45 | Gland check with clear lid (new) | Builder | 4.5769 | 2 | 0 | 2 | 6.5769 | Includes fixing loose ones at today's leak rate |
| 50 | Wire TB1, torque and tug | Builder | 24.5 | 0 | 0 | 0 | 24.5 |   |
| 60 | Mount board | Builder | 7 | 0 | 0 | 0 | 7 | No change |
| 80 | Charged battery in, light check | Builder | 5 | 26 | 26 | 0 | 5 | Charges on the 4-bay charger beforehand. Hands time kept at the old figure |
| 90 | Bag lid, take to rack | Builder | 1 | 0 | 0 | 0 | 1 | Lid moves to 135 |
|   | Builder total | Builder | 84.0769 | 37 | 35 | 2 | 86.0769 |   |
| 100 | Load on stand | James | 6 | 0 | 0 | 0 | 6 | No change |
| 110 | Set limits, torque, paint mark | James | 7.5 | 0 | 0 | 0 | 7.5 | Lid is already off |
| 120 | Battery check, 5 travel cycles | James | 2.5 | 12 | 8 | 4 | 6.5 | Label, traveler and box made up at the desk by the stand |
| 130 | Stall trip | James | 6 | 0 | 0 | 0 | 6 | No change |
| 135 | Gasket and lid, once | James | 7.5 | 0 | 0 | 0 | 7.5 | Builder's stopwatch time for step 90, plus second pass |
|   | Move unit off the stand | James | 1.5 | 0 | 0 | 0 | 1.5 |   |
| 140 | Leak test, beside the stand | James | 5 | 15 | 15 | 0 | 5 | Radio check, then load and set limits on the next unit |
| 150 | Radio check, box under pressure | James | 7 | 0 | 0 | 0 | 7 | Allowed by TS-014 3.4 |
| 160a | Label, traveler, box and foam | James | 8 | 0 | 0 | 0 | 8 | Counted once, here. It fills the travel run above |
| 160b | Stick label, look over, box | James | 5 | 0 | 0 | 0 | 5 | No change |
|   | Last unit of the day: no next unit to load | James | 0 | 2 | 0 | 2 | 2 | Leak wait on the last unit each test day, spread over 12 |
|   | James, first time through | James | 56 | 29 | 23 | 6 | 62 |   |
|   | Repairs and repeat tests, averaged | James | 5.5673 |   |   |   | 5.5673 | See Failures |
|   | James total per unit | James |   |   |   |   | 67.5673 |   |
|   | What we should get |   |   |   |   |   | Units/week |   |
|   | James and the stand |   |   |   |   |   | 13.9223 | 17 h, same 92% as the summer |
|   | Sara and Willie |   |   |   |   |   | 16.7142 | 26 h, same factor |
|   | What we should get per week |   |   |   |   |   | 13.9223 | The lower of the two |
|   | One stand, one leak tester |   |   |   |   |   | h/week at 12 |   |
|   | TS-1 tied up |   |   |   |   |   | 8.6 | Out of 17 h. James runs out before the stand does |
|   | LT-1 tied up, both uses |   |   |   |   |   | 5.2 | Free while James sets up, runs travel and stall, and all day Monday |

**Sheet: Failures**

| What fails and what it costs James |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Counts and minutes come from the Log sheet by formula. Rev D columns use the shares on Inputs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Code | Units failed | Share of units | Repair, min each | Repeat test, min each | Min each | Total min | Min per unit built | What was found | What Rev D does | Stopped before the stand | Failures left per 104 | Rev D repeat test, min each | Rev D min per unit built | If nothing were prevented, min per unit |
| LK-G | 12 | 0.1154 | 55 | 70 | 125 | 1500 | 14.4231 | Gland nuts not tight, one crooked seal. 8 of 12 name G1. Found after the box is wired, so the wires come off | Torque values at step 40. Pressure check at 45 before wiring | 0.8 | 2.4 | 63 | 2.7231 | 13.6154 |
| LK-L | 5 | 0.0481 | 15 | 69.6 | 84.6 | 423 | 4.0673 | Gasket pinched or rolled, mostly at corners | Two passes in star order, lid on once. Only the leak test is repeated | 0.5 | 2.5 | 20 | 0.8413 | 1.6827 |
| WIRE | 7 | 0.0673 | 25 | 17.2857 | 42.2857 | 296 | 2.8462 | 5 swapped limit leads (all at 110), 2 loose in clamp | Lead labels, TB1 torque and tug, light check | 0.8 | 1.4 | 9.2857 | 0.4615 | 2.3077 |
| LIM | 3 | 0.0288 | 20.3333 | 25.6667 | 46 | 138 | 1.3269 | Bracket slid during cycle 2 or 3 | 2.0 N·m after final position, paint mark | 0.75 | 0.75 | 17.6667 | 0.274 | 1.0962 |
| FW | 2 | 0.0192 | 14 | 76.5 | 90.5 | 181 | 1.7404 | v3.1 loaded. Rev C step 70 says v3.1; TS-014 says v3.2.1 | Right file name in the step, read back before start | 0.9 | 0.2 | 70 | 0.1615 | 1.6154 |
| MTR | 1 | 0.0096 | 92 | 31 | 123 | 123 | 1.1827 | Noisy gearmotor, 12 A. Sent back to vendor | Nothing. Travel test still catches it in cycle 1 | 0 | 1 | 23 | 1.1058 | 1.1058 |
| All | 30 | 0.2885 |   |   |   | 2661 | 25.5865 |   |   | 0.725 | 8.25 |   | 5.5673 | 21.4231 |
| Units tested | 104 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Passed first time | 0.7115 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Expected, Rev D | 0.9207 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Travel failures by cycle, 104 units at 10 cycles each |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cycle | Failed |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1 | 2 |   | Every travel failure all summer showed up by cycle 3. Cycles 6 to 10 found nothing and cost James about 12 minutes on every unit. |   |   |   |   |   |   |   |   |   |   |   |
| 2 | 3 |   | TS-014 2.4 asks for at least 5, a number set in Nov 2025 from three seasons of field returns. The 10 in WI-014 was carried over from the pilot units. |   |   |   |   |   |   |   |   |   |   |   |
| 3 | 1 |   | Limit of this evidence: none in about 100 units means the true rate in cycles 6 to 10 is probably under 3%, not zero. |   |   |   |   |   |   |   |   |   |   |   |
| 4 | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5 | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 6 | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 7 | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 8 | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 9 | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 10 | 0 |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: What-if**

| What if I am wrong? |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Each line changes one thing from Rev D as written. |   |   |   |   |   |   |
| Case | What changes | James min per unit | Units/week, full pace | 12 a week? | Finished by Dec 4 | Makes 96? |
| Rev D as written |   | 67.5673 | 13.9223 | Yes | 101.865 | Yes |
| The fixes stop half as many failures as I think | Every "stopped" share cut in half | 75.4952 | 12.4603 | Yes | 91.1678 | No |
| The fixes stop no failures at all | Only the new stand routine and shorter retests | 83.4231 | 11.2762 | No | 82.5039 | No |
| My time estimates are half what they should be | Every James estimate on Inputs doubled | 72.5673 | 12.963 | Yes | 94.8462 | No |
| Leak test has to stay on the stand | No room beside it. Radio still done during the hold | 72.0673 | 13.053 | Yes | 95.5042 | No |
| Only the failure fixes, stand run the old way | Lid twice, 10 cycles, no overlap, full retests | 99.176 | 9.4851 | No | 69.3992 | No |
| Only the stand routine, Rev C fastening and full retests | No fewer failures | 84.0865 | 11.1872 | No | 81.853 | No |
| James gets 15 h instead of 17 | Out sick, other jobs | 67.5673 | 12.2844 | Yes | 89.8807 | No |
| In reserve: Sara or Willie fits the lid at 135 | Uses spare bench time. Rev D step 135 allows it; not counted in the numbers | 60.0673 | 15.3746 | Yes | 112.491 | Yes |
| Fixes stop half, and the reserve is used | Both of the above | 67.9952 | 13.8347 | Yes | 101.224 | Yes |
| Most James can spend per unit and still make 12 |   | 78.391 |   |   |   |   |
| Room per unit |   | 10.8237 |   |   |   |   |
| Share of the expected failure savings we can lose and still make 12 |   | 0.6826 |   |   |   |   |
| "Finished by Dec 4" uses the 8-week plan: slower first two weeks and Thanksgiving Thursday off. That is why 12 a week at full pace is not quite enough. |   |   |   |   |   |   |

**Sheet: 8-week plan**

| Roan Bench, 96 units, Oct 12 to Dec 4 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Thanksgiving is in week 7. A flat 12 a week does not get there if you close Thursday, because that is a test day. |   |   |   |   |   |   |   |   |
| Week | Monday | Test days | Share of full pace | Could finish | Plan | Plan, running total | Room, running total | Note |
| 1 | 2026-10-12 | 3 | 0.75 | 10.4417 | 10 | 10 | 0.4417 | Learning the new order. My guess at the pace |
| 2 | 2026-10-19 | 3 | 0.9 | 12.5301 | 12 | 22 | 0.9718 | Still settling in. My guess |
| 3 | 2026-10-26 | 3 | 1 | 13.9223 | 13 | 35 | 1.8941 |   |
| 4 | 2026-11-02 | 3 | 1 | 13.9223 | 13 | 48 | 2.8164 |   |
| 5 | 2026-11-09 | 3 | 1 | 13.9223 | 13 | 61 | 3.7387 | Veterans Day is Wed Nov 11. Plan assumes open |
| 6 | 2026-11-16 | 3 | 1 | 13.9223 | 13 | 74 | 4.661 |   |
| 7 | 2026-11-23 | 2 | 1 | 9.2815 | 9 | 83 | 4.9425 | Assumes closed Thu Nov 26 |
| 8 | 2026-11-30 | 3 | 1 | 13.9223 | 13 | 96 | 5.8648 | Last units leave by Fri Dec 4 |
|   | Total | 23 |   | 101.865 | 96 |   | 5.8648 | Plan has to equal 96 |
|   | Average needed per full week with Thursday Nov 26 closed |   |   | 12.5217 |   |   |   |   |
|   | Weeks at full pace, after the slow start and the holiday |   |   | 7.3167 |   |   |   |   |
| If week 2 ends under 22 finished, use the reserve on the What-if sheet (Sara or Willie fits the lid) rather than waiting. Any units finished before Oct 12 also help. |   |   |   |   |   |   |   |   |

**Sheet: TS-014 check**

| Does Rev D still meet TS-014 Rev 3? |   |   |   |   |
|---|---|---|---|---|
| Line by line. TS-014 is not changed. Rev C fell short of it in the rows marked. |   |   |   |   |
| TS-014 | Requirement | Rev C | Rev D step | Rev D |
| 2.1 | v3.2.1, stored serial matches label | SHORT. Step 70 loads v3.1. Label printed after the radio check, so never compared | 15, 150 | Meets. Right file, read back at 150 against the printed label |
| 2.2 | 12.6 V or more, at rest, when travel starts | SHORT. Charged to 12.8 V at the bench, up to 6 days before test. No check at the stand | 10, 120 | Meets. Charged ahead, read at the stand, written down |
| 2.3 | Closed limit 3 mm ±1, open limit 610 mm ±3 | Meets | 110 | Meets. No change |
| 2.4 | At least 5 full cycles, 600 lbf, 10 A or less, back to 0 ±2 mm | Meets (10 cycles) | 120 | Meets (5 cycles, the minimum) |
| 2.5 | Cut off at 14 A ±1 in 0.5 s, three in a row | Meets | 130 | Meets. No change |
| 2.6 | 1.0 psi, 5 min settle, 10 min hold, 0.05 psi or less | Meets | 140 | Meets. Same times, same limit |
| 2.7 | Pair, read back three items, OPEN and STOP answered | Meets | 150 | Meets |
| 3.1 | Limits, then travel, then stall | Meets | 110, 120, 130 | Meets. Order kept |
| 3.2 | 2.3 to 2.5 lid on or off | Lid on for travel and stall | 110 to 130 | Lid off for all three |
| 3.3 | Leak test on the finished box, own lid, after the last opening | Meets | 135, 140 | Meets. Lid stays on from 135. The clear-lid check at 45 is extra and does not count as 2.6 |
| 3.4 | Radio with lid on, motor stopped, inhibit on. Under pressure is allowed | SHORT. Inhibit not mentioned | 150 | Meets. Inhibit on is in the step |
| 3.5 | Operator in reach of stop while stand moves | Meets | 2, 120 | Meets. Only desk jobs next to the stand are done during travel |
| 3.6 | Never over 1.5 psi | Meets | 2, 45, 140 | Meets. Covers the clear lid too |
| 4 | What to repeat after a repair | Does more than asked | 5.4 | Meets. Same table, put in WI step numbers |
| 5 | Drive bolts 24 N·m | Meets | 20 | Meets |
| 5 | Limit bracket 2.0 N·m, paint mark | SHORT. "Tighten the brackets" | 110 | Meets |
| 5 | Glands: M20 5.0 and 4.0, M16 3.0 and 2.5 N·m | SHORT. "Snug" | 40 | Meets |
| 5 | TB1 0.6 N·m, tug each | SHORT. No value, no tug | 50 | Meets |
| 5 | Lid 1.2 then 2.5 N·m, 1-5-3-7-2-6-4-8 | SHORT. One pass, clockwise | 135 | Meets |
| 5 | Vent plug 0.8 N·m | Meets | 140 | Meets |
| Worth a look: Rev C step 150 does not say which firmware version to expect. Two v3.1 units were caught this summer. The log cannot show whether others went out; the travelers or the app could. |   |   |   |   |

**Sheet: Before Oct 12**

| What has to happen before Oct 12 |   |   |   |   |
|---|---|---|---|---|
| Prices are rough guesses, not quotes. |   |   |   |   |
| # | What | Who (suggested) | Rough cost \$ | Why |
| 1 | Buy a second torque driver, 0.5 to 6 N·m, like the one at James's end, with 20 and 24 mm crowfoot and a calibration certificate. Order first | Marilyn | 300 | Steps 40 and 50 need it all day. There is only one and it lives at the stand |
| 2 | Heat-shrink label stock for OPEN and CLOSED | Marilyn | 40 | Four labels a unit |
| 3 | Paint pens, timer for the leak test, tags for flashed boards | Marilyn | 40 | Steps 110, 140, 15 |
| 4 | Volt meter at the stand, if the clamp meter does not read DC volts | James | 40 | Step 120 battery check |
| 5 | Set the stand's travel program to 5 cycles | James | 0 | I have assumed the count can be changed |
| 6 | Pick a spot beside the stand for the leak test, in reach of the desk | James | 0 | If there is none it is about 13 a week, and Dec 4 gets very tight (What-if) |
| 7 | Run the clear lid on a known good box and write down how much the gauge moves in 2 minutes | James | 0 | The foam seal may creep a little. Sara and Willie need to know what "holding" looks like |
| 8 | Test one battery on the 4-bay charger: does it stop at 12.8 V, and how long does it take? | Willie | 0 | I used BC-1 times |
| 9 | Take LG40\_v3\_1.hex out of the shared folder | Scott or James | 0 | So it cannot be picked by mistake |
| 10 | Add lines to traveler F-014 for steps 15, 45 and 135, battery volts, and leak readings at 5 and 15 min; drop 70 | Marilyn | 0 | I did not have F-014 to work from |
| 11 | Try Rev D on three units and time James | Marilyn | 0 | Best check there is on my estimates |
| 12 | Confirm the sub-assembly bench can feed 12 or 13 DRV-40s a week | Marilyn | 0 | Not covered by the time study or the log |
| 13 | Sign WI-014 Rev D, pull Rev C from the Bench 1 binder | Scott | 0 |   |
|   | Total |   | 420 | Against the \$500 |

**Sheet: Inputs**

| Inputs |   |   |   |   |
|---|---|---|---|---|
| Yellow cells drive the whole workbook. Change one and everything else follows. |   |   |   |   |
| Input | Value | Unit | Kind | Where it comes from |
| James, testing and repairs | 17 | h/week | Given | Ticket #1187 |
| Sara and Willie together | 26 | h/week | Given | Ticket #1187 |
| Order size | 96 | units | Given | Ticket #1187 |
| Needed | 12 | units/week | Given | Ticket #1187 |
| Weeks in the summer log | 13 | weeks | Given | Build log, Jun 1 to Aug 28 |
| Travel cycles, Rev C | 10 | cycles | Given | WI-014 Rev C step 120 |
| Travel cycles, Rev D | 5 | cycles | Given | TS-014 2.4 minimum |
| Time per travel cycle | 2.4 | min | Measured | Time study note 6 |
| UPS interruption, unit 3 step 50 | 14 | min | Measured | Time study note 2. Taken out of the average |
| Days a week James tests | 3 | days | Measured | Build log: every unit was tested on a Tue, Wed or Thu |
| Extra time for two-pass lid tightening | 1.5 | min | Estimate | Eight more screws to visit |
| Torque and paint-mark both brackets | 1.5 | min | Estimate | Four screws |
| Read and write down battery voltage | 0.5 | min | Estimate |   |
| Move unit from stand to leak test spot | 1.5 | min | Estimate | Assumes a spot right beside the stand |
| Print and shrink labels on switch leads | 1 | min | Estimate |   |
| Torque 10 gland nuts instead of "snug" | 2 | min | Estimate |   |
| Gland check, hands | 4 | min | Estimate | James says about 1 min to fit the clear lid. Plus hose, fill, vent, remove |
| Gland check, watching the gauge | 2 | min | Measured | James email: shows "inside the first two minutes" |
| Torque and tug 14 TB1 conductors | 1.5 | min | Estimate |   |
| Switch light check, read board tag | 1 | min | Estimate |   |
| Bag the lid, gasket and screws with the unit | 1 | min | Estimate |   |
| Fix a loose gland found at the bench check | 5 | min | Estimate | Nothing is wired yet |
| Gland leaks stopped before the stand | 0.8 | share | Estimate | 10 of 12 log notes say loose or badly seated; two say only "G1 leak" and "G1 again". Torque removes the cause, the check catches the rest |
| Lid leaks stopped | 0.5 | share | Estimate | Two passes, star order, lid fitted once. A gasket can still be pinched |
| Wiring faults stopped | 0.8 | share | Estimate | 5 of 7 were swapped switch leads, 2 were loose clamps |
| Bracket slips stopped | 0.75 | share | Estimate | 2.0 N·m and a paint mark |
| Wrong firmware stopped | 0.9 | share | Estimate | Rev C itself names the old file |
| Drive module faults stopped | 0 | share | Estimate | Vendor part. Nothing here prevents it |
| Share of the hours that turns into finished units | 0.9222 | share | Calculated | What the log shows (8.0 a week) over what the minutes say 17 h should give under Rev C. Covers walking, questions and stops. Applied to everything in this workbook. |

**Sheet: Stopwatch**

| Time study, Aug 18 to 27, 2026 (minutes) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Hannah's readings as recorded. The two right-hand columns are the averages used in this workbook. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | What | Who | U1 hands | U1 wait | U2 hands | U2 wait | U3 hands | U3 wait | U4 hands | U4 wait | U5 hands | U5 wait | U6 hands | U6 wait | Average hands |
| 10 | Pull parts for one unit from stockroom | Builder | 17 |   | 15.5 |   | 12 |   | 13.5 |   | 8.5 |   | 8.5 |   | 14.5 |
| 20 | Drive module to base plate, 4x M8 | Builder | 8.4 |   | 7.8 |   | 9.1 |   | 6.6 |   | 8.6 |   | 7.5 |   | 8 |
| 30 | Mount limit switches and brackets | Builder | 9.8 |   | 9.5 |   | 8.7 |   | 9.5 |   | 8.7 |   | 7.8 |   | 9 |
| 40 | Fit glands, pull cables W1-W5 into box | Builder | 11.9 |   | 11.7 |   | 10 |   | 11 |   | 12.1 |   | 9.3 |   | 11 |
| 50 | Strip, ferrule, land 14 wires on TB1 | Builder | 22.8 |   | 23.3 |   | 36.4 |   | 23.6 |   | 23.2 |   | 22.7 |   | 23 |
| 60 | Mount controller board, plug J1-J4 | Builder | 6.3 |   | 6.9 |   | 8 |   | 6.7 |   | 6.6 |   | 7.5 |   | 7 |
| 70 | Flash firmware, write serial no. | Builder | 2 | 8.6 | 2.8 | 8.9 | 2.9 | 9.3 | 2.3 | 9.1 | 2.9 | 9.1 | 2.1 | 9 | 2.5 |
| 80 | Install battery, charge to 12.8 V | Builder | 4.3 | 29.4 | 3.9 | 26 | 3.2 | 24.6 | 4.2 | 26.7 | 4.2 | 23.3 | 4.2 | 26 | 4 |
| 90 | Gasket and lid | Builder | 6.8 |   | 5.3 |   | 6.1 |   | 6.4 |   | 5 |   | 6.4 |   | 6 |
| 100 | Load on test stand, hook up | Test | 6.3 |   | 6.1 |   | 6.5 |   | 5.9 |   | 5 |   | 6.2 |   | 6 |
| 110a | Take lid off | Test | 2.7 |   | 2.9 |   | 3.3 |   | 3.3 |   | 2.8 |   | 3 |   | 3 |
| 110b | Trim open and closed limits | Test | 6.3 |   | 7 |   | 5.4 |   | 5 |   | 6.3 |   | 6 |   | 6 |
| 110c | Put lid back on | Test | 4.8 |   | 5.1 |   | 4.9 |   | 5.4 |   | 4.9 |   | 4.9 |   | 5 |
| 120 | Travel test, 10 cycles loaded | Test | 1.8 | 23.8 | 2 | 23.8 | 1.9 | 24.1 | 1.9 | 24.2 | 2.3 | 24.1 | 2.1 | 24 | 2 |
| 130 | Stall trip check | Test | 6 |   | 5.4 |   | 6.2 |   | 6.2 |   | 5.9 |   | 6.3 |   | 6 |
| 140 | Leak test | Test | 4.2 | 15 | 5.2 | 15 | 5.5 | 15 | 4.9 | 15 | 4.6 | 15 | 5.6 | 15 | 5 |
| 150 | Radio pairing with the app | Test | 6.8 |   | 7.4 |   | 6.6 |   | 7.4 |   | 6.4 |   | 7.4 |   | 7 |
| 160a | Print label, fill in traveler, make up box and foam | Test | 7.7 |   | 8.7 |   | 7.7 |   | 8.1 |   | 7.7 |   | 8.1 |   | 8 |
| 160b | Stick label, look it over, box it | Test | 5.8 |   | 5.3 |   | 4.4 |   | 4.3 |   | 4.9 |   | 5.3 |   | 5 |
| (1) Sara pulled units 5 and 6 together off one list, 17.0 min for both. I split it in half. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| (2) Unit 3: UPS truck came, Sara was off the bench 14 min. It is in the 50 time. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| (3) Unit 2 failed here, G1 gland. Times shown are the first run. 150 and 160 were timed after James fixed it. Repair is in the build log, not here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| (4) The wait is the progress bar. Nobody touches it until it says DONE. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| (5) Batteries come in around 12.5 V. Charger is clipped on in the box, lid off. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| (6) 2.4 min per cycle, same every time. The stand runs itself once you hit start. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| (7) Label printer and traveler forms are on the desk next to the stand. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Log**

| Build and test log, Jun to Aug 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied from LG-40\_build\_log\_Jun-Aug\_2026.xlsx, not edited. |   |   |   |   |   |   |   |   |   |   |   |
| Traveler | Serial | Built | Builder | Tested | 1st test | Failed at step | Code | Travel cycle # at fail | Found / fixed | Repair min | Repeat test min |
| T-2211 | LG40-26-0087 | 2026-05-28 | SC | 2026-06-02 | PASS |   |   |   |   |   |   |
| T-2212 | LG40-26-0088 | 2026-05-28 | SC | 2026-06-02 | FAIL | 140 | LK-L |   | gasket pinched, bottom edge | 16 | 71 |
| T-2213 | LG40-26-0089 | 2026-06-01 | WC | 2026-06-03 | FAIL | 140 | LK-L |   | gasket pinched | 13 | 72 |
| T-2214 | LG40-26-0090 | 2026-06-02 | SC | 2026-06-03 | PASS |   |   |   |   |   |   |
| T-2215 | LG40-26-0091 | 2026-06-02 | SC | 2026-06-03 | FAIL | 120 | LIM | 2 | open bracket slipped | 19 | 25 |
| T-2216 | LG40-26-0092 | 2026-06-02 | SC | 2026-06-04 | PASS |   |   |   |   |   |   |
| T-2217 | LG40-26-0093 | 2026-06-02 | SC | 2026-06-04 | PASS |   |   |   |   |   |   |
| T-2218 | LG40-26-0094 | 2026-06-03 | SC | 2026-06-04 | FAIL | 120 | WIRE | 2 | TB1-2 motor neg loose in clamp | 30 | 24 |
| T-2219 | LG40-26-0095 | 2026-06-03 | SC | 2026-06-04 | PASS |   |   |   |   |   |   |
| T-2220 | LG40-26-0096 | 2026-06-03 | SC | 2026-06-09 | PASS |   |   |   |   |   |   |
| T-2221 | LG40-26-0097 | 2026-06-03 | SC | 2026-06-09 | PASS |   |   |   |   |   |   |
| T-2222 | LG40-26-0098 | 2026-06-04 | SC | 2026-06-09 | PASS |   |   |   |   |   |   |
| T-2223 | LG40-26-0099 | 2026-06-08 | SC | 2026-06-10 | PASS |   |   |   | customer pickup |   |   |
| T-2224 | LG40-26-0100 | 2026-06-08 | WC | 2026-06-10 | PASS |   |   |   |   |   |   |
| T-2225 | LG40-26-0101 | 2026-06-08 | SC | 2026-06-10 | PASS |   |   |   |   |   |   |
| T-2226 | LG40-26-0102 | 2026-06-09 | SC | 2026-06-11 | FAIL | 120 | LIM | 3 | closed switch bracket walked, hit hard stop | 22 | 29 |
| T-2227 | LG40-26-0103 | 2026-06-09 | WC | 2026-06-11 | PASS |   |   |   |   |   |   |
| T-2228 | LG40-26-0104 | 2026-06-09 | WC | 2026-06-11 | PASS |   |   |   |   |   |   |
| T-2229 | LG40-26-0105 | 2026-06-09 | WC | 2026-06-11 | PASS |   |   |   |   |   |   |
| T-2230 | LG40-26-0106 | 2026-06-10 | SC | 2026-06-16 | FAIL | 110 | WIRE |   | open/closed limit wires swapped at TB1 | 24 | 14 |
| T-2231 | LG40-26-0107 | 2026-06-15 | WC | 2026-06-16 | PASS |   |   |   |   |   |   |
| T-2232 | LG40-26-0108 | 2026-06-16 | SC | 2026-06-17 | FAIL | 140 | LK-G |   | G1 leak, nut was barely past hand tight | 55 | 72 |
| T-2233 | LG40-26-0109 | 2026-06-16 | WC | 2026-06-17 | PASS |   |   |   |   |   |   |
| T-2234 | LG40-26-0110 | 2026-06-16 | SC | 2026-06-17 | PASS |   |   |   |   |   |   |
| T-2235 | LG40-26-0111 | 2026-06-16 | SC | 2026-06-18 | FAIL | 150 | FW |   | old firmware (3.1), reflashed | 15 | 78 |
| T-2236 | LG40-26-0112 | 2026-06-17 | SC | 2026-06-23 | PASS |   |   |   |   |   |   |
| T-2237 | LG40-26-0113 | 2026-06-18 | SC | 2026-06-23 | PASS |   |   |   |   |   |   |
| T-2238 | LG40-26-0114 | 2026-06-18 | WC | 2026-06-23 | PASS |   |   |   |   |   |   |
| T-2239 | LG40-26-0115 | 2026-06-18 | SC | 2026-06-23 | PASS |   |   |   |   |   |   |
| T-2240 | LG40-26-0116 | 2026-06-18 | WC | 2026-06-24 | FAIL | 140 | LK-G |   | G3 gland body loose in box wall | 52 | 71 |
| T-2241 | LG40-26-0117 | 2026-06-23 | WC | 2026-06-25 | PASS |   |   |   |   |   |   |
| T-2242 | LG40-26-0118 | 2026-06-24 | SC | 2026-06-25 | FAIL | 140 | LK-L |   | gasket rolled out of groove | 17 | 69 |
| T-2243 | LG40-26-0119 | 2026-06-24 | WC | 2026-06-25 | FAIL | 110 | WIRE |   | open and closed limit swapped | 25 | 13 |
| T-2244 | LG40-26-0120 | 2026-06-24 | SC | 2026-06-30 | PASS |   |   |   |   |   |   |
| T-2245 | LG40-26-0121 | 2026-06-25 | SC | 2026-06-30 | PASS |   |   |   |   |   |   |
| T-2246 | LG40-26-0122 | 2026-06-25 | SC | 2026-06-30 | FAIL | 140 | LK-G |   | G4 dome nut loose | 50 | 69 |
| T-2247 | LG40-26-0123 | 2026-06-25 | WC | 2026-07-01 | FAIL | 140 | LK-G |   | G2 body loose | 51 | 68 |
| T-2248 | LG40-26-0124 | 2026-06-29 | SC | 2026-07-01 | FAIL | 150 | FW |   | v3.1 loaded, should be 3.2.1 | 13 | 75 |
| T-2249 | LG40-26-0125 | 2026-07-01 | SC | 2026-07-02 | PASS |   |   |   |   |   |   |
| T-2250 | LG40-26-0126 | 2026-07-01 | WC | 2026-07-02 | PASS |   |   |   |   |   |   |
| T-2251 | LG40-26-0127 | 2026-07-01 | SC | 2026-07-02 | FAIL | 110 | WIRE |   | W3 and W4 crossed | 26 | 14 |
| T-2252 | LG40-26-0128 | 2026-07-02 | SC | 2026-07-07 | PASS |   |   |   |   |   |   |
| T-2253 | LG40-26-0129 | 2026-07-02 | WC | 2026-07-07 | FAIL | 140 | LK-G |   | G1 dome nut loose | 54 | 72 |
| T-2254 | LG40-26-0130 | 2026-07-06 | WC | 2026-07-08 | PASS |   |   |   |   |   |   |
| T-2255 | LG40-26-0131 | 2026-07-06 | SC | 2026-07-08 | PASS |   |   |   |   |   |   |
| T-2256 | LG40-26-0132 | 2026-07-06 | WC | 2026-07-08 | PASS |   |   |   |   |   |   |
| T-2257 | LG40-26-0133 | 2026-07-07 | SC | 2026-07-08 | PASS |   |   |   |   |   |   |
| T-2258 | LG40-26-0134 | 2026-07-07 | WC | 2026-07-09 | PASS |   |   |   |   |   |   |
| T-2259 | LG40-26-0135 | 2026-07-07 | WC | 2026-07-09 | FAIL | 140 | LK-G |   | G1 leak. pulled TB1 1-2, reseated seal, retightened | 61 | 70 |
| T-2260 | LG40-26-0136 | 2026-07-08 | SC | 2026-07-14 | FAIL | 140 | LK-G |   | G1 leak | 49 | 66 |
| T-2261 | LG40-26-0137 | 2026-07-08 | WC | 2026-07-14 | PASS |   |   |   |   |   |   |
| T-2262 | LG40-26-0138 | 2026-07-13 | SC | 2026-07-14 | PASS |   |   |   |   |   |   |
| T-2263 | LG40-26-0139 | 2026-07-13 | SC | 2026-07-15 | PASS |   |   |   |   |   |   |
| T-2264 | LG40-26-0140 | 2026-07-13 | WC | 2026-07-15 | PASS |   |   |   |   |   |   |
| T-2265 | LG40-26-0141 | 2026-07-14 | SC | 2026-07-15 | PASS |   |   |   |   |   |   |
| T-2266 | LG40-26-0142 | 2026-07-14 | SC | 2026-07-16 | FAIL | 120 | LIM | 2 | closed bracket slid, reset + tightened | 20 | 23 |
| T-2267 | LG40-26-0143 | 2026-07-14 | SC | 2026-07-16 | FAIL | 140 | LK-L |   | pinched at lower right corner, new gasket | 15 | 66 |

… (47 more rows in the original file)

## WI-014\_RevD\_LG-40\_Final\_Assembly\_and\_Test.docx

[Open the file](output/WI-014_RevD_LG-40_Final_Assembly_and_Test.docx) · Word document, 182 KB

**WORK INSTRUCTION**

**LG-40 Slide Gate Actuator: Final Assembly and Test**

| Document           | WI-014                                | Revision    | D                     |
|--------------------|---------------------------------------|-------------|-----------------------|
| Effective          | On the date signed below              | Replaces    | Rev C, March 10, 2025 |
| Written by         |                                       | Approved by | Scott Brooks          |
| Product            | LG-40, 12 V DC, 600 lbf, 24 in stroke | Test spec   | TS-014 Rev 3          |
| Approval signature |                                       | Date        |                       |

##### What changed from Rev C

Everything new is shaded like this. In the step tables the right-hand column also says NEW, CHANGED or MOVED. Anything not shaded is the same as Rev C. Step numbers are the same, except the ones listed here.

| **Step**    | **What is different**                                                                                                       | **Why**                                                              |
|-------------|-----------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------|
| 10          | Pull three sets at a time. Batteries go on the 4-bay charger now, not in the box at 80.                                     | Fewer trips. No standing by a charger.                               |
| 15 (was 70) | Flash the board on the mat, before it goes in the box. The file is **LG40_v3_2_1.hex**.                                     | Nobody waits on the progress bar. Rev C named the old version.       |
| 30          | OPEN and CLOSED labels on the switch leads.                                                                                 | Five units had them swapped this summer.                             |
| 40, 50      | Torque values for glands and TB1. No more "snug".                                                                           | 12 gland leaks and 2 loose wires.                                    |
| 45 (new)    | Quick pressure check with the clear lid, before wiring.                                                                     | Fix a loose gland while you can still reach it.                      |
| 80          | Press each limit switch and watch the light.                                                                                | Catches swapped leads at the bench.                                  |
| 90, 135     | **The lid does not go on at the bench.** It goes on once, at the stand, after stall trip. Two passes, star order.           | It was going on twice and coming off once. Five pinched gaskets.     |
| 110         | Torque the brackets and paint-mark them.                                                                                    | Three slid during travel.                                            |
| 120         | Read battery volts first. **5 cycles, not 10.** Do the label, traveler and box while it runs.                               | TS-014 asks for 5. Every travel failure this summer came by cycle 3. |
| 140, 150    | Leak test beside the stand, not on it. Radio check while the box holds pressure, motor inhibit on, then load the next unit. | Frees the stand, and 15 minutes of waiting.                          |
| 5.3         | Figure 1 moved here from section 4. Same drawing, same number.                                                              | Next to the wiring table.                                            |
| 5.4         | After a repair, repeat only the steps in the table.                                                                         | Rev C started over from 100 every time.                              |
| 5.5 (new)   | All the torque values in one table.                                                                                         | Rev C was missing most of them.                                      |

#### 1. What this covers

Building one LG-40 from a finished drive module (DRV-40, from the sub-assembly bench) through test and boxing. Steps 10 to 90 are done at the bench by the builder. Steps 100 to 160 are done at the test stand by the tester. Pull parts in sets of three, then assemble one unit at a time. When a machine is running on its own, go on to the next job if the step says you can. Initial each step on the traveler, form F-014. If your traveler has no box for 15, 45 or 135, initial in the margin.

TS-014 is the spec the customer holds us to. If this sheet and TS-014 ever disagree, follow TS-014 and tell Scott.

#### 2. Safety

- Safety glasses at the bench and the stand.

- The lead screw can crush a hand. Keep the guard closed any time the stand moves, and stay where you can reach the stop button. That includes anything you do while the travel test runs.

- Battery stays disconnected until step 80. Cover the terminals with the red caps while handling.

- From step 80 until the lid goes on at 135, the battery is live and the box is open. Keep loose tools and metal away from TB1 and the battery. Unplug W6 before you touch a wire.

- Wrist strap on when the controller board is out of its bag.

- Never put more than 1.5 psi in the control box. Same with the clear lid on.

- The clear lid is only held by clamps. Keep your face away from over it, and let the air out before you open a clamp.

#### 3. Tools and equipment

[TABLE]

#### 4. Parts for one unit

| **Part no.** | **Description**                                                                                | **Qty** |
|--------------|------------------------------------------------------------------------------------------------|---------|
| DRV-40       | Drive module, gearmotor and lead screw, hall sensor fitted                                     | 1       |
| 40-1010      | Base plate, machined                                                                           | 1       |
| 40-1022      | Control box, drilled, antenna bulkhead fitted                                                  | 1       |
| 40-1023      | Lid with serial window                                                                         | 1       |
| 40-1031      | Lid gasket, silicone cord, molded                                                              | 1       |
| CTL-12       | Controller board                                                                               | 1       |
| LS-07        | Limit switch with 1.2 m lead, black/blue                                                       | 2       |
| 40-1044      | Limit switch bracket                                                                           | 2       |
| GL-20        | Cable gland M20, nylon, with nut and seal                                                      | 1       |
| GL-16        | Cable gland M16, nylon, with nut and seal                                                      | 4       |
| (label)      | Heat-shrink label: two OPEN, two CLOSED                                                        | 4       |
| W1           | Motor cable, 2 x 2.5 mm²                                                                       | 1       |
| W2           | Hall cable, 4 x 0.25 mm²                                                                       | 1       |
| W5           | Solar pigtail with connector                                                                   | 1       |
| W6           | Battery lead, fused 20 A                                                                       | 1       |
| BAT-12       | Battery, AGM 12 V 12 Ah                                                                        | 1       |
| VP-12        | Vent plug M12                                                                                  | 1       |
| HK-40        | Hardware kit: 4 ea M8x25, 4 ea M4x12, 4 ea board standoffs and M3 screws, 8 ea M5x16, ferrules | 1       |
| PK-40        | Box, foam set, manual                                                                          | 1       |

#### 5. Procedure

##### 5.1 Bench (builder)

[TABLE]

##### 5.2 Test stand (tester)

[TABLE]

(picture: Timeline of two units at the test stand: unit 2 is loaded while unit 1 holds pressure for the leak test)

*Two units going at once. Times are about what to expect, not limits.*

##### 5.3 TB1 wiring

(picture)

*Figure 1. Control box and lid*

| **TB1** | **Signal**           | **Cable**         | **Gland** | **Color** | **Label** |
|---------|----------------------|-------------------|-----------|-----------|-----------|
| 1       | Motor +              | W1                | G1        | Red       |           |
| 2       | Motor -              | W1                | G1        | Black     |           |
| 3       | Hall +5 V            | W2                | G2        | Brown     |           |
| 4       | Hall ground          | W2                | G2        | Blue      |           |
| 5       | Hall A               | W2                | G2        | Black     |           |
| 6       | Hall B               | W2                | G2        | White     |           |
| 7       | Open limit, NC       | W3 (open LS-07)   | G3        | Black     | OPEN      |
| 8       | Open limit, common   | W3 (open LS-07)   | G3        | Blue      | OPEN      |
| 9       | Closed limit, NC     | W4 (closed LS-07) | G4        | Black     | CLOSED    |
| 10      | Closed limit, common | W4 (closed LS-07) | G4        | Blue      | CLOSED    |
| 11      | Solar +              | W5                | G5        | Red       |           |
| 12      | Solar -              | W5                | G5        | Black     |           |
| 13      | Battery +            | W6                | inside    | Red       |           |
| 14      | Battery -            | W6                | inside    | Black     |           |

##### 5.4 If a unit fails

Red tag it and write down the step. The tester finds it and fixes it. Then repeat the steps below, in order, and no less. This is TS-014 section 4 put into our step numbers. If the unit is off the stand and needs 110 to 130, start at 100.

| **What you disturbed**                     | **Repeat**                                                                       |
|--------------------------------------------|----------------------------------------------------------------------------------|
| Lid or gasket only                         | 135, 140                                                                         |
| Cable gland, wires left on TB1             | 140 (135 first if the lid was off)                                               |
| Any wire on TB1, taken off or landed again | 110, 120, 130, 135, 140                                                          |
| Limit switch or bracket                    | 110, 120, 130. Also 135 and 140 if the box was opened after a leak test          |
| Firmware reloaded                          | 15, 110, 120, 130, 150. Also 135 and 140 if the box was opened after a leak test |
| Drive module or controller board           | All of them, 100 to 150. New board: 15 first                                     |

If the wires have to come off to reach a gland, torque it to step 40 and do the check at 45 before you land them again. Until the lid goes on at 135 there is no leak test to redo: fix it, go back to the first step listed, and carry on.

##### 5.5 Fastening values

Copied from TS-014 Rev 3 section 5. TS-014 rules if they ever differ.

| **Joint**                                          | **Value**         | **Step** |
|----------------------------------------------------|-------------------|----------|
| Drive module to base plate, M8x25                  | 24 N·m            | 20       |
| Gland body in box wall, M20 (G1) / M16 (G2 to G5)  | 5.0 / 3.0 N·m     | 40       |
| Gland dome nut on cable, M20 (G1) / M16 (G2 to G5) | 4.0 / 2.5 N·m     | 40       |
| TB1 clamp screws                                   | 0.6 N·m           | 50       |
| Limit bracket to rail, M4x12, after final position | 2.0 N·m           | 110      |
| Lid, M5x16                                         | 1.2, then 2.5 N·m | 135      |
| Vent plug, M12                                     | 0.8 N·m           | 140      |

#### 6. Revision history

| **Rev** | **Date**  | **Change**                                                                                                                                                                                                                                | **By** |
|---------|-----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------|
| A       | 3/6/2023  | First issue. Travel test cycles carried over from the pilot units.                                                                                                                                                                        | JB     |
| B       | 1/22/2024 | Added step 150 for the radio.                                                                                                                                                                                                             | JB     |
| C       | 3/10/2025 | Added charging to step 80, two units shipped flat. Firmware to v3.1.                                                                                                                                                                      | JB     |
| D       |           | Reworked to build 12 a week. Parts in threes, flashing and charging ahead, gland check added, lid fitted once, travel to 5 cycles, radio check during leak test, retest by table. Fastening values and firmware v3.2.1 from TS-014 Rev 3. |        |
