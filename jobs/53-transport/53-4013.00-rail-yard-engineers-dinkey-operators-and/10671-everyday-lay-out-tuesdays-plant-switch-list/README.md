# Lay out Tuesday's plant switch list

[All jobs](../../../README.md) › [Transport](../../README.md) › [Rail Yard Engineers, Dinkey Operators, and Hostlers](../README.md) › everyday assignment for O\*NET task 10671

> **O\*NET task:** Read switching instructions and daily car schedules to determine work to be performed, or receive orders from yard conductors.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a juice plant's daily car schedule, yard check and standing instructions into a timed switch list, interchange delivery list and end-of-shift track standing. |
|:---|:---|
| Employer (invented) | Cowiche Bench Juice Company, Yakima, WA |
| To hand over | Excel workbook, Form SW-3 completed: switch list, interchange delivery list, end-of-shift standing |
| Time a person needs from scratch | **3.5 hours** (three estimates: 3.5, 3.5, 4) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; Kimi K3.1 Pro: nothing; Muse Ember: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Vernon Washington, engineer, plant switch crew  
> **From:** Ann Boyd, Rail and Yard Superintendent  
> **Date:** Monday, December 14, 2026, 4:35 pm  
> **Re:** Switch list for Tuesday
>
> Vernon,
>
> I'm between the holiday shipping call and the budget meeting, so this is quick. I need you to lay out tomorrow's switching, Tuesday the 15th, day shift. You're on 41 with Austin on the ground.
>
> Ruth's car schedule is out and Austin walked the yard at 4:00. Work from those two and No. 7. We touch all of it tomorrow: resin, syrup, the dock and the caustic. Jose's people only give us the dock from 10:30 to 12:30, so have his cars dug out and ready before then. Walt wants two blocks on 2 track. His email is in the folder.
>
> What I want back is one Excel file, our SW-3 form filled in, all three tabs:
>
> 1. Switch List. Every move in order, with times, the cars, and what's on the engine after each one. Austin has to be able to work straight off it.
> 2. Delivery to NGRY. I'll send this one to Walt in the morning.
> 3. End of Shift. How everything stands when you tie up. Wednesday's crew starts from this.
>
> Add or take out rows as you need. Please set it to print clean on letter paper, because one copy goes on the engine and one on the board.
>
> Leave a little room at the end of the day if you can. Something always runs late the week before Christmas week.
>
> I need it before you go home tonight. I won't be reachable after 5.
>
> Thanks,  
> Ann
>
> In the folder:
> - daily_car_schedule_2026-12-15.xlsx
> - yard_check_2026-12-14_1600.pdf
> - cars_on_hand_2026-12-14.csv
> - standing_switching_instructions_no7.pdf
> - plant_track_diagram_Y-102.pdf
> - NGRY_pickup_tuesday.eml
> - switch_list_form_SW-3.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [NGRY\_pickup\_tuesday.eml](inputs/NGRY_pickup_tuesday.eml) · email, 1 KB
- [cars\_on\_hand\_2026-12-14.csv](inputs/cars_on_hand_2026-12-14.csv) · CSV table, 2 KB
- [daily\_car\_schedule\_2026-12-15.xlsx](inputs/daily_car_schedule_2026-12-15.xlsx) · Excel workbook, 8 KB
- [plant\_track\_diagram\_Y-102.pdf](inputs/plant_track_diagram_Y-102.pdf) · PDF, 30 KB
- [standing\_switching\_instructions\_no7.pdf](inputs/standing_switching_instructions_no7.pdf) · PDF, 6 KB
- [switch\_list\_form\_SW-3.xlsx](inputs/switch_list_form_SW-3.xlsx) · Excel workbook, 10 KB
- [yard\_check\_2026-12-14\_1600.pdf](inputs/yard_check_2026-12-14_1600.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SW-3\_switch\_list\_2026-12-15.xlsx](output/SW-3_switch_list_2026-12-15.xlsx) · Excel workbook, 14 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Ann,
>
> Tuesday's SW-3 is filled in, all three tabs, and set to print on letter paper. The switch list is three pages; the other two tabs are one page each.
>
> **The day:** There are 31 moves, starting at 06:30. The last one finishes at 12:30, with 41 empty and clear of 1 and 2. That leaves 13:00 to 14:30 open for whatever runs late.
>
> | Spot | Done | Due |
> |---|---|---|
> | Resin | 09:00 (track 5 down 1 h 30 min, limit 2 h) | 11:00 |
> | Syrup | 09:20 | 10:00 |
> | Caustic | 10:10 | 13:00 |
> | Dock | 11:50 (start 10:30) | 12:30 |
>
> - **If the morning runs late:** A note at the bottom of the switch list gives Austin and me a fallback. We go to the dock first and spot the caustic right after it, before lunch.
> - **Walt's 9 cars:** Pasco is 5 cars on the east end and Auburn is 4 behind it. The caustic residue tank is second from the east, with an unplacarded car on each side.
> - **Car choices where more than one would fill the order:**
>   - 5A gets ACFX 99482, the oldest PET.
>   - 6A gets GATX 214077, the oldest HFCS.
>   - 7-3 gets CRYX 2264. CRYX 2318 is older, but QA rejected it, so it goes out to Auburn.
> - **Wednesday:** The cars for 7-1, 7-2 and 5B are standing at the west ends of 3 and 4, so nobody has to dig for them.
>
> **Two things to know:**
> 1. I allowed 20 minutes for each spot move, even with several cars in it. No. 7 says cars pulled or set together count as one move but doesn't mention spots. The dock has 40 minutes to spare if the four-car spot takes longer. If you meant 20 minutes a car, the dock would run past 12:30 and the list would need redoing.
> 2. The End of Shift tab shows the yard at tie-up, before NGRY comes about 15:00. After that, 2 will be empty and Walt's 5 inbound cars will be on 1. I noted that on the tab for Wednesday's crew.
>
> I put my name in "Prepared by" on the Delivery and End of Shift tabs. Change it if you want yours on Walt's copy.
>
> Vernon
>
> The file is `output/SW-3_switch_list_2026-12-15.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I traced all 31 moves car by car. Order, weights, lengths, times and final positions all agree with the yard check, schedule and rules. The railway's two blocks are right, there is spare time, and it prints cleanly.
- **Nothing** (counts). I replayed all 31 moves car by car. The order, weights, lengths, deadlines and final positions all hold, the railway's two groups are right, the backup plan works, and it prints cleanly on letter paper.
- **Nothing**. All 31 moves check out car by car: lengths, weights, times and yard rules hold. The railway gets its two blocks in the right order, the day ends with spare time, and all three sheets print cleanly.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The crew can work straight from this list. All 31 moves check out against the yard check, the rules and every deadline, finishing at 12:30 with two hours spare. The railway's delivery list and the end-of-shift sheet match, and no mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | better | better | better |
| What it does best | All 31 moves work exactly as written, meeting every spot deadline and engine limit, and finish at 12:30 with the afternoon free. | All 31 moves work in sequence, with correct cars, feet and tons, and every spot deadline, dock window and railway block is met. | All 31 moves work in order, meet every time window and limit, and finish by 12:30 with two hours spare after lunch. |
| What holds it back | The switch list runs three pages with small, crowded remarks, so the ground man must hunt for key instructions beneath the repeated engine list. | Remarks are dense small print that repeats the full engine consist on each line, so key warnings take a moment to find outdoors. | Remarks are dense because every line repeats the full engine consist, and the running-late plan is squeezed into one small-print paragraph. |
| Why this grade | I replayed every move against the yard check: cars, lengths and weights all matched. Deadlines, railway blocks and caustic rules are met, Wednesday's cars are placed first out, and there is a workable late-running plan. | I replayed every move and the cars, lengths and weights all matched. It meets every deadline, finishes by 12:30 with two hours spare, includes a running-late plan, and sets up Wednesday's crew. Most working engineers would slip somewhere. | Every car ends up where it should, on time and within the rules. The railway's two blocks are right, Wednesday's cars are placed first out, and there is a workable fallback. Most experienced crews would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I replayed all 31 moves against the yard check. Every car, length, weight and final position agrees. Deadlines, safety rules and the railway's two-block order are met, and it prints cleanly with time to spare.
- **Nothing** (counts). I traced all 31 moves car by car. They work, meet every deadline and stay within the length and weight limits. The railroad's delivery order and the closing yard positions are right, and the pages print cleanly.
- **Nothing**. I traced all 31 moves car by car. Every car ends where it should, deadlines and yard rules are met, the railway's blocks are right, and it prints cleanly with spare time left in the day.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The switch list can be worked as written: all 31 moves follow from the yard check, stay within the engine and track limits, and finish by 12:30 with time to spare. The delivery and end-of-shift sheets match it, and nothing was found wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | better |
| What it does best | All 31 moves work car by car, with correct lengths, tonnages and times, and every spot is finished before its deadline. | All 31 moves work in order, with correct cars, feet and tons, meeting every deadline and finishing two hours early. | All 31 moves work in order, with correct cars, feet and tons, and every spot is finished before its deadline. |
| What holds it back | Cars left on the engine are buried in small-print remarks, which makes the list harder to read on the ground. | Remarks are dense with full car lists in small print, so key safety notes are harder to spot on the engine. | The remarks column packs the engine consist, brakes and warnings into small type, which is hard to read quickly on the ground. |
| Why this grade | Replaying every move found no errors. The plan meets the dock window, the railway's car order and the safety rules, finishes two hours early, includes a workable late-running fallback and sets up Wednesday's crew. | I replayed every move against the yard check and found no errors. All deadlines, weight limits and railway blocking are met, with spare time, a workable late-running fallback and Wednesday's cars placed ready. | I replayed every move and the plan works: right cars, limits kept, deadlines met, railway blocks correct. It finishes by 12:30, leaves spare time, includes a workable late-running plan and sets up Wednesday's crew. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Simulated all 31 moves in code from the 16:00 yard check: every pull takes the west cars actually standing there, and every set or spot drops the east cars on the engine. No impossible moves.
- Recalculated feet and tons on the engine after every line: all match. The maximums are 423 ft and 629 tons, against limits of 480 ft and 800 tons.
- Checked the times: continuous from 06:30 to 12:30, 10 min per pull or set and 20 min per spot, with no moves in lunch.
- Checked ready times and due times: syrup, resin, caustic and dock all fall inside their windows. The first dock pull is at 10:30 and the last spot finishes at 11:50. Track 5 is down 1 h 30 min, under the 2 h limit.
- Checked car selection: oldest PET (ACFX 99482), oldest HFCS (GATX 214077) and oldest QA-passed insulated box (CRYX 2264). Rejected CRYX 2318 goes out, and part loads ACFX 99316 and CRYX 2297 return to 5B and 7-2.
- Checked track 2: the five Pasco cars are on the east end and the four Auburn cars are behind them. Residue tank UTLX 128391 is second from the east with an unplacarded car on each side.
- Compared the delivery list with the car file and schedule: kinds, contents, routes, bills, tons and lengths match. Totals of 9 cars, 481 tons and 548 ft are right, and so are the block subtotals.
- Compared End of Shift with the simulated final positions: all 25 cars, feet standing, feet left and brake counts match. Wednesday's cars are at the west ends of 3 and 4.
- Checked the on-engine lists, cars-left counts and brake counts in the remarks for every line: all correct.
- Walked through the running-late fallback: it works physically, and caustic is spotted by 12:30 at the latest if the dock starts by 10:40.
- Checked print setup and page images: letter landscape, fit to width, repeated headers, 3 + 1 + 1 pages, nothing cut off or overlapping.
- Checked the claims in the message against the files: times, choices, counts and the stated spot-time assumption all hold.

Inspector 2:

- Simulated all 31 moves from the 16:00 yard check: every pull takes cars from the west end, and every set or spot comes off the east end of the cut. No errors.
- Recomputed feet and tons on the engine after each line: all match. The peaks are 423 ft and 629 tons, under the 480 ft and 800 ton limits.
- Checked the 'On engine', 'Left on' and 'Now on' remarks and brake counts against the simulation: all match rule 7.1.
- Checked times: 10 min per pull or set and 20 min per spot, continuous from 06:30 to 12:30, with no moves in lunch. Ready times and due times are met for tracks 5, 6, 7 and 8.
- Track 5 is down from 07:30 to 09:00, which is 1 h 30 min against the 2 h limit.
- Car choices follow first-arrived and QA rules: ACFX 99482, GATX 214077 and CRYX 2264. CRYX 2318 was correctly not spotted.
- Delivery tab: nine cars match the car file and schedule for kind, tons, length, route and bill. Totals of 481 tons and 548 ft are correct.
- Pasco block is on the east end with Auburn behind it. The residue tank is second from the east with an unplacarded car on each side.
- End of Shift tab: car order, counts, feet standing, feet left and brakes match the simulated final yard, 25 cars in all.
- Wednesday's cars for 5B, 7-1 and 7-2 stand at the west ends of tracks 4 and 3.
- Walked the 'If running late' fallback with a 10:30 and a 10:40 dock start: the car order works, the dock finishes by 12:00 and the caustic by 12:30.
- Viewed all five page images: letter landscape, header rows repeat, no clipped or overlapping text.
- Checked the cover message's claims against the workbook and No. 7: they hold, including the flagged assumption on spot times.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

One of them had the list of confirmed mistakes from the first grading and did not see the covering note:

- **Kimi K3.1 Pro (Moonshot AI): nothing**. The workbook is complete and usable: all 31 moves are timed and within engine limits, spot windows and NGRY blocking are met, and the delivery and end-of-shift tabs reconcile. All five letter-size pages print cleanly.

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. Complete and consistent: all 25 cars are accounted for, every move and engine load checks out, delivery blocks and hazardous-car spacing follow the rules, and it prints cleanly. Minor note gaps wouldn't change the crew's actions.
- **Muse Ember (Meta): nothing**. All moves, spots, times, engine limits, delivery blocks and end-of-shift positions check against the schedule, yard check and No.7; it prints cleanly on letter, so the crew and Walt can use it as stands.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Cars to spot: 5A ACFX 99482 (oldest PET load, arrived 12-07), 5B ACFX 99316 back, 5C TCMX 45116; 6A GATX 214077 (oldest HFCS load, 12-08), 6B GATX 221764; 7-1 TBOX 662905 (PO 48815), 7-2 CRYX 2297 back, 7-3 CRYX 2264 (oldest accepted empty, 12-09; CRYX 2318 is older but QA rejected it), 7-4 FBOX 503377; 8-1 UTLX 128407.
   - The work **agrees**
2. Nine cars go to NGRY on track 2, 548 ft and 481 gross tons. Pasco block on the east end: CEFX 57608, TCMX 44873, TILX 191277, BNSF 780874, UTLX 128391. Auburn block on the west end: BNSF 781020, GATX 221690, TBOX 661730, CRYX 2318. Order inside a block is free except for the residue tank.
   - The work **agrees**
3. UTLX 128391 (caustic residue, placarded) cannot be the east-end car on track 2 and must have a car without placards on each side. The delivery list runs from the east end.
   - The work **agrees**
4. End of shift: track 1 empty. Track 3 has TBOX 664218, BNSF 780952 and BNSF 781146 (204 ft, 226 left), with 781146 on the east end. Track 4 has CEFX 57944, CEFX 58231 and TILX 191385 (184 ft, 216 left), with 57944 on the west end. Wednesday's cars are 664218, 780952 and 57944. Track 5 has 199 ft, 6 has 100, 7 has 262 and 8 has 44. 25 cars in total: 9 out, 16 staying.
   - The work **agrees**
5. Hand brakes at end of shift under rule 7.1: track 2 three, track 3 one, track 4 one, and one on every spotted car (5: 3, 6: 2, 7: 4, 8: 1).
   - The work **agrees**
6. The move order is not unique. Any valid list must replay from the yard check: cars come off and go on at the west end only, never over 480 ft or 800 gross tons on the engine, no track over its clear feet, only called-for cars on 5 to 8, and 10 minutes per pull or set and 20 per spot with no moves 12:30 to 13:00.
   - The work **agrees**
7. Time limits any valid list meets: first move 06:30; track 6 spotted by 10:00; track 5 not pulled before 07:00, spotted by 11:00 and down no more than 2 hours; track 8 pulled and spotted between 08:00 and 13:00; track 7 pulled and spotted between 10:30 and 12:30; engine clear of 1 and 2 by 14:30.
   - The work **agrees**
8. The day fits with room to spare. One checked plan takes 32 moves and finishes at 13:10, with a peak of 474 ft and 793 tons on the engine, track 5 down 07:10 to 09:10 and the dock worked 10:30 to 12:20. Somewhat longer lists that still clear by 14:30 are also good.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
