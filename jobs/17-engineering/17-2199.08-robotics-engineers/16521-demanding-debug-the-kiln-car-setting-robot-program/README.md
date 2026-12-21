# Debug the kiln car setting robot program

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Robotics Engineers](../README.md) › demanding assignment for O\*NET task 16521

> **O\*NET task:** Debug robotics programs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Find and correct the faults in a brick-setting robot's program, explain each one, and list which kiln cars it spoiled. |
|:---|:---|
| Employer (invented) | Anderson Creek Refractories Company, Curwensville, PA |
| To hand over | Four corrected RAPID modules (.mod), a Word report of up to five pages, and an Excel list of affected loads |
| Time a person needs from scratch | **28 hours** (three estimates: 26, 28, 28) |
| Left for a person after the AI | **25 minutes**, so 98.5% of a person's time is saved (three judges: 25 minutes, 25 minutes, 30 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Deborah Crawford, Engineering Manager <dcrawford@andersoncreekrefractories.com>  
> **To:** Keoni Griffin, Robotics Engineer <kgriffin@andersoncreekrefractories.com>  
> **Cc:** Carmen Ruiz, Jorge Vargas  
> **Date:** Friday, October 16, 2026, 4:20 p.m.  
> **Subject:** Cell 4 kiln car setting robot, program faults
>
> Mr. Griffin,
>
> Since late September the Cell 4 robot has produced first courses that are crushed or dropped, empty slots, courses out of line on 12B35, more chipped edges than we are used to, and one car that was stopped at the height gate. We have replaced the deck laser and the clamp switch. The trouble continues. I would like you to take the program itself in hand, find the causes and correct them.
>
> The attached folder holds the four program modules as copied from the controller this afternoon, an extract of the controller configuration, the event log, the robot's setting log, the kiln car ledger, the trouble log, the pattern drawings and the integrator's handover notes.
>
> Please provide the following:
>
> 1. The corrected program modules, complete and ready to load, under their present file names (.mod).
> 2. A report in Word, not more than five pages, addressed to me. For each fault, state the cause, the evidence for it and what you changed. If anything needs to be done outside the program, say so. Include the steps Mr. Vargas is to follow to put the program into service.
> 3. An Excel list of the loads set by Cell 4 since September 28 that were affected, showing load number, car number, what is wrong with each, and its present status. Ms. Ruiz will not push any Cell 4 car from the holding track until she has it, so please make clear which of those cars must be inspected first and which may go.
>
> The cell is locked out until Wednesday, October 21. Mr. Vargas will load the program at 5:30 that morning and first shift will set from it. You will not have access to the robot before then, so the work must be done from the files.
>
> The press will not be slowed to suit the robot. Please keep that in mind in whatever you change.
>
> Thank you for your attention to this.
>
> Respectfully,
>
> Deborah Crawford  
> Engineering Manager  
> Anderson Creek Refractories Company  
> Curwensville, Pennsylvania

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Cell4\_config\_extract.cfg](inputs/Cell4_config_extract.cfg) · CFG file, 2 KB
- [Cell4\_handover\_notes.docx](inputs/Cell4_handover_notes.docx) · Word document, 38 KB
- [Cell4\_trouble\_log.xlsx](inputs/Cell4_trouble_log.xlsx) · Excel workbook, 9 KB
- [CommTask.mod](inputs/CommTask.mod) · MOD file, 2 KB
- [Event\_log\_2026-10-16.txt](inputs/Event_log_2026-10-16.txt) · text, 23 KB
- [Kiln\_car\_ledger.xlsx](inputs/Kiln_car_ledger.xlsx) · Excel workbook, 54 KB
- [MainSet.mod](inputs/MainSet.mod) · MOD file, 4 KB
- [PickPlace.mod](inputs/PickPlace.mod) · MOD file, 4 KB
- [Recipe.mod](inputs/Recipe.mod) · MOD file, 2 KB
- [SETLOG.CSV](inputs/SETLOG.CSV) · CSV table, 1.5 MB
- [SP-400\_Setting\_Patterns.pdf](inputs/SP-400_Setting_Patterns.pdf) · PDF, 27 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Cell4\_affected\_loads.xlsx](output/Cell4_affected_loads.xlsx) · Excel workbook, 29 KB
- [Cell4\_program\_report.docx](output/Cell4_program_report.docx) · Word document, 44 KB
- [CommTask.mod](output/CommTask.mod) · MOD file, 3 KB
- [MainSet.mod](output/MainSet.mod) · MOD file, 6 KB
- [PickPlace.mod](output/PickPlace.mod) · MOD file, 5 KB
- [Recipe.mod](output/Recipe.mod) · MOD file, 3 KB

Cell4\_program\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Cell4_program_report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Cell4_program_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ms. Crawford,
>
> I have prepared the four corrected program modules, the report (four pages) and the load list. The program has five faults, and all five are corrected. The deck laser and the clamp switch were not the cause.
>
> | What was seen | Cause |
> |---|---|
> | First course crushed or dropped | The new 8-digit load numbers were rounded. The robot sometimes took a new car for the one before it and used that car's deck height. |
> | Empty slots, and the pack at the height gate | Each pack was counted before it was set, so a restart or a clamp alarm skipped a slot. |
> | 12B35 out of line | The jaw offset was not turned with the gripper on cross courses. |
> | Chipped edges | Since noon on October 2 the jaws have opened before the robot comes to rest. |
> | Motion supervision stops | Every pack was entered as 39 kg; a 12B35 pack weighs 92.8 kg. |
>
> **Press:** Correcting the chipped edges costs 0.4 s a pack. I recovered it by removing a needless stop over the take-off table. By calculation the robot needs 17.9 s a pack against the press at 18.5 s.
>
> **Testing:** In a desk simulation the old program reproduced all 21,029 lines of the setting log. The corrected program set the same loads without a fault. It has not run on the robot or passed the controller's own program check. Mr. Vargas's steps cover both, and all four modules must be loaded together.
>
> **For Ms. Ruiz, the 37 cars on the holding track:**
> - **Inspect first (10 cars):** 112, 122, 207, 262, 307, 323, 344, 384, 392 and 395. Six have open slots that nobody has recorded as filled. Car 384 has 41 bottom course rejects and is not in the trouble log.
> - **Inspect second (12 cars):** all are 12B35 and need your decision below.
> - **May go (15 cars):** these have small edge chips only.
>
> Four cars already in the kilns have damaged first courses: 138 and 251 in kiln 1, and 132 and 239 in kiln 2. They should be watched as they come out.
>
> **Needed from you:**
> 1. Will you have the clamp re-sealed before Wednesday? It is past the limit in the handover notes and is causing the clamp alarms. The program cannot cure that.
> 2. May car 340 come off the turntable and be finished by hand? Its deck height was read before the bearing job and may no longer be right. If the turntable height is confirmed unchanged within 1 mm, the program will resume at the right pack.
> 3. Do you accept the 19 mm offset on the 12 cars of 12B35? The drawing allows 6 mm. I suggest they go if a walk-round finds them sound, since 42 loads with the same offset have been fired with no remark about it in the ledger.
>
> Respectfully,  
> Keoni Griffin
>
> Files are in output/:
> - MainSet.mod
> - PickPlace.mod
> - Recipe.mod
> - CommTask.mod
> - Cell4_program_report.docx
> - Cell4_affected_loads.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The causes are right, well proven and properly corrected, and the car list is sound. But the robot can get stuck after repeated clamp failures, and two misaligned cars are missing from the decision the manager must make.
  - Make the robot program release the take-off table before it stops after three failed clamps, so a new pack can arrive if the operator removes the bad one. (15 minutes)
  - Ask the manager to accept the misalignment on 14 cars, not 12, in message, report and list, and bar cars 395 and 207 from release until she does. (10 minutes)
- **25 minutes** (counts). The causes are well proven and the program corrections and car list are sound. Two small gaps matter: two misaligned cars could go to the kiln without approval, and the robot can get stuck after repeated clamp failures.
  - Ask the manager to accept the 19 mm misalignment on 14 held cars, not 12, and mark cars 395 and 207 as also waiting for her decision after repair. (10 minutes)
  - Change the program so that, after three failed clamps, it frees the take-off table before stopping; otherwise removing the bad pack leaves the robot waiting forever. (15 minutes)
- **30 minutes**. The causes are found and proved from the records, and the corrected program, start-up steps and car list are sound. One stop can leave the robot waiting, and two misaligned cars are missing from the manager's decision.
  - Make the program release the take-off table before it stops after three failed clamps, so a new pack can arrive if the operator removes the bad one. (15 minutes)
  - Ask the manager to accept the misalignment on 14 held cars, not 12, adding cars 395 and 207 in the message, report and load list. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The manager is asked to accept the 19 mm misalignment on 12 held cars of 12B35, but 14 have it. Cars 395 and 207 could be released once their other damage is repaired, without anyone accepting the misalignment. *(reasoning or advice)*
2. After three failed clamps the robot stops and tells the operator to check the pack and press Start, but the take-off table stays held. If the pack was removed, no new one can arrive and the robot waits; the hold should be released first. *(does not work)*

Slips that would do no harm:

1. The report says the robot carried on "from pack 31" on the bare car, load 26104968. The setting log shows it set pack 33 there; pack 31 was the last one on the previous car. *(fact or figure)*

The verdict: The work finds and corrects every program fault, keeps pace with the press, and sorts the 37 held cars correctly. Two gaps need fixing: the misalignment decision omits two cars, and the new clamp stop can leave the robot waiting.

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
| What it does best | It finds the real root cause of every fault, proves each from the logs, and corrects the code without slowing the press. | It finds the true cause of every fault, proves each from the logs, and corrects the code without slowing the press. | It finds the true cause of every fault, proves each from the logs, and corrects the program without slowing the press. |
| What holds it back | After three failed clamps the robot stops with the take-off table still held, so removing the pack leaves the cell waiting. | After three failed clamps the table stays held, so removing the pack strands the robot; the misalignment decision also omits two held cars. | The manager is asked to accept the misalignment on 12 cars when 14 have it, so two could be released without that decision. |
| Why this grade | All five program faults are correctly traced and fixed, with careful start-up steps and a clear hold-or-go car list. The table-hold gap and the 12-versus-14 car count are real but easily put right; most engineers would miss more. | All root causes are found, proven and fixed, with careful start-up steps and a clear hold-or-go car list. The two real mistakes are narrow: one rare stall, and two cars already held for inspection anyway. | All five program faults are correctly found and fixed, with clear start-up steps and a usable car list. The miscount of misaligned cars and the awkward stop after three failed clamps are real but easily put right. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Matched all 262 Cell 4 ledger loads to the 21,029 setting-log lines by car and time. 28 loads skipped the deck reading, 20 set loads were more than 3 mm off the survey, and those 20 are exactly the loads with 5 or more bottom course rejects. All agree with the report.
- Checked 8-digit load numbers in 24-bit precision. 26104343, 26104344 and 26104345 all become 26104344, as stated. The load number is dnum in every place it is used in MainSet, CommTask and PickPlace.
- Looked for missing pack numbers. There are 14 on 12 cars, matching 4 restarts and 10 clamp alarms. Six of those cars are on the holding track with no fill recorded, and the slot and position descriptions are correct.
- Compared all 197 rows of the load list with the ledger, log and deck survey for car, product, rejects, status and deck error. There were no mismatches, and the 33/64/100 counts and 65 unaffected loads are right.
- Checked the holding track: 37 cars split 10, 12 and 15. None of the 15 'may go' cars has a skipped deck reading, an open slot or a 12B35 offset.
- Worked the jaw offset through the tool quaternions. RelTool with -nGripOff puts the pack centre on the drawing for parallel and cross courses. The 9S30 robot positions stay within 0.25 mm of the present ones.
- Compared the Recipe tables with the SP-400 sheets. Slot centres, courses, course heights, offsets, pack weights, centres of gravity and inertias all agree.
- Read through the corrected modules for normal run, clamp retry, three failures, restart with a pack in the jaws, car change, part-set car and resuming car 340 at 40 packs. The logic held in each case. Not run on a controller.
- Recalculated the cycle times from the handover notes and the log: 18.0, 17.9, 17.9 and 17.6 s against the press at 18.5 s. They agree.
- Checked the other evidence: 14,106 packs since 12:00:13 on October 2, other rejects 2.2 to 9.2, clamp average 0.57 to 0.88 s and over 0.80 s on October 14, and 75 loads of 12B35 with 42 fired. All agree.
- Recalculated the tape-check table for near faces on all four sizes. It is correct.
- Checked the deliverables: four .mod files, a four-page Word report with start-up steps, and the Excel list. All are present, and the report pages and the list pages I viewed are readable.

Inspector 2:

- Rebuilt the load-number rounding in 32-bit float: 28 of 262 loads took the previous car's deck height. 20 set loads plus the void load were more than 3 mm out. Matches the report and list.
- Found missing pack numbers from SETLOG.CSV: 14 slots on 12 cars, matching 4 restarts and 10 clamp alarms. Six of those cars are on the holding track with no fill recorded. Matches.
- Checked all 197 rows of the affected list and all 37 holding cars against the ledger, setting log and deck survey (car, product, rejects, status, deck error, start time). No differences and no missing loads.
- Checked the tool-Y offset for every size against SP-400 to SP-407. RelTool sign and the restored 9S30 table are right, 9S30 positions stay within 0.25 mm, and 12B35 and 9S20 are corrected.
- Recalculated pack weights, centres of gravity, inertias and the tape-measure table. All correct.
- Recalculated reject rates (2.2 to 9.2), clamp averages (0.57 to 0.88 s), 14,106 packs since noon October 2, daily counts and pack-to-pack times. All agree.
- Read the four modules by eye for restart, clamp retry, release and resume at pack 41. The count and resume logic is sound. One loose end found in the new three-try stop.
- Viewed report pages 1, 3 and 4 and three sheets of the printed list. They are legible, and the report is 4 pages, within the limit.
- The desk simulation was not supplied, so that claim could not be checked directly. Logged X, Y and Z positions are consistent with the old program.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CAUSES AND FIXES. (1) Stale deck: num is single precision, so between 16,777,216 and 33,554,432 only even whole numbers exist. An odd load number rounds to a neighbour that divides by 4, so numbers 4k-1, 4k and 4k+1 all become 4k. If two Cell 4 loads in a row fall in one such group, rGetCar sees the same load and skips rProbeDeck. Fix: dnum or string in MainSet and CommTask. Clearing bDeckOK in rReleaseCar is good extra protection but not a full fix. (2) Empty slots: move Incr nIdx to just after WaitDI diClampOpen in rPlace and use fTarget(nIdx+1). (3) Clamp alarm handler: at the table, SetDO doClamp,0, wait for diClampOpen, then lift 60 mm and RETRY. An acceptable alternative is a handler inside rPick that opens, closes again and retries, provided it commands the clamp closed before waiting. A limit on tries with an operator message is a bonus. (4) Offset: the drawing has the fixed jaw at Y = -161.25 in the tool frame, so the pack centre is at W/2 - 161.25: 0, 32.25, 18.75 and -32.25 mm for products 1 to 4. nGripOff is right; its direction is wrong on cross courses. The error on cross courses is +d in X and +d in Y, which gives 18.75 mm (3/4 in.) toward the kiln door and the pit on 12B35. RelTool(p,0,-nGripOff{nProd},0) is right for both orientations. The 12B35 slot table matches SP-407 and must not be changed. (5) 9S30 cross table restored to SP-402: (503,468) (503,950) (503,1432) (950,468) (950,950) (950,1432) (1397,468) (1397,950) (1397,1432). (6) Loads: [38.9,[0,0,-58]], [46.7,[0,32.25,-58]], [92.8,[0,18.75,-77]], [31.1,[0,-32.25,-58]]. With the 84.2 kg gripper, 12B35 totals 177 kg of the 200 kg rating. TuneValue 100. (7) Set-down: fine instead of z10 in rPlace. CYCLE\_S was about 13.1 s before midday on 2 October and about 12.8 s just after; the slowing clamp has since added about 0.3 s, so it now reads 13.0. Adding 0.4 s and the 4.9 s swing back gives 18.3 s against 18.5 s, and about 18.0 s with the clamp repaired. 12B35 has 24.0 s. (8) Clamp daily average: 0.57 s on 28 Sept, 0.70 on 9 Oct, 0.79 on 13 Oct, 0.82 on 14 Oct, 0.88 on 16 Oct. LOADS SET ON A STALE DECK READING (28, actual deck minus reading used, mm, from the car deck survey, good to about 1 mm; negative means dropped, positive means crushed): 26104301 +1.9; 26104344 -5.9; 26104365 -11.0; 26104388 +1.6; 26104441 -12.0; 26104468 +8.3; 26104516 -3.7; 26104537 +6.4; 26104560 +8.7; 26104577 +8.7; 26104601 +4.5; 26104613 -12.0; 26104621 -3.6; 26104641 +3.9; 26104693 -1.9; 26104753 -1.5; 26104833 -1.6; 26104845 +1.9; 26104869 0.0; 26104925 -8.5; 26104952 -8.2; 26104957 +5.4; 26104968 -5.9 (void, renumbered 26104970); 26104985 +10.0; 26105037 -5.3; 26105045 +7.2; 26105065 +8.7; 26105105 +12.7. In the setting log each shows exactly the same DECK\_Z as the load before. Listing only those beyond 3 mm (21 loads) is acceptable if the rule is stated. EMPTY SLOTS (load, course/slot): 26104335 4/11; 26104503 7/4; 26104753 3/4; 26104803 8/7; 26104852 9/12, plus an extra pack at 10/1; 26104908 5/2 and 5/3; 26105012 4/1; 26105063 4/9 and 8/3; 26105080 3/8; 26105085 1/9; 26105098 3/4; 26105104 6/5. Those of 26104335, 26104503, 26104753 and 26105012 follow restarts from main; the rest follow clamp alarms. 26104967 was pulled at 31 packs and finished by hand, and 26105111 is part set; neither is a fault. 12B35: all 75 loads from 26104528 to 26105037, cross courses 2, 4 and 6 out by 18.75 mm in X and Y against 6 mm allowed. 9S30 cross courses are within 0.3 mm of the drawing today and are not affected. Every Cell 4 car since midday 2 October was also set with early release, which shows as more chips; a general note is enough. HOLDING TRACK (37 Cell 4 cars). Inspect 22: 12B35 loads 26104993, 26104996, 26105000, 26105004, 26105006, 26105009, 26105012 (also empty slot), 26105015, 26105019, 26105025, 26105027, 26105032, 26105035, 26105037 (also dropped first course); plus 26105045, 26105065 and 26105105 (first course crushed) and 26105063, 26105080, 26105085, 26105098 and 26105104 (empty slots). May go, 15: 26105040, 26105043, 26105048, 26105054, 26105058, 26105060, 26105062, 26105068, 26105070, 26105071, 26105075, 26105089, 26105094, 26105102, 26105108. Holding the 12B35 cars is the plain reading of the drawing tolerance. Passing them after a stated alignment check is also acceptable; passing them without comment is not. Where a load number is odd, the setting log shows its even neighbour, so cars must be matched by car number and time. PART-SET CAR. Load 26105111, car 340, 9S30, 40 packs set (course 5, slot 4). The robot was waiting for pack 41 with empty jaws and nIdx already raised to 41. This car's own deck reading is good (-3.4 mm). Carrying on with nIdx 40 is safe because the restored table and the offset fix together leave 9S30 positions unchanged to within 0.3 mm.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Rounded load numbers. MainSet and CommTask hold the number as num. Nothing in the files says num has limited precision. The evidence is in the setting log, where every load number is even, against the ledger, where about half are odd. A professional knows the limit, compares the two files and stops chasing the laser. The tempting fix of always probing would break the resume function.
- Counting before setting. Incr nIdx is in rSetNext (PickPlace) and the error handler is in rSetCar (MainSet). One must know that RETRY in the calling routine repeats the whole call. The same fault explains the pack above the height gate and the slots lost after restarts from main, which no one had connected.
- Hidden touch-up. The 9S30 cross slots in Recipe were shifted by 32 mm to hide the offset fault. The handover notes mention a touch-up but not how much or where. Only comparison with sheet SP-402 shows it. Correcting the offset without restoring this table spoils a product that is running well. The 9S20, not yet run on the robot, has the same latent fault (-32.25 mm) and is cured by the code change.
- Masked protection. The supervision setting of 250 hid a wrong payload and also let the robot press 13 mm into a deck without stopping. Payload and supervision must be corrected together.
- Two layers behind the clamp alarm. The alarm comes from a worn clamp (mechanical), the empty slot from the program, and the dropped pack from the order of steps in the handler. A longer wait, as the operator asks for, hides the first and cures neither of the others.
- Part-set car and saved values. Module files carry the live values at the time of saving. The file says 41 packs and load 26105112. The setting log ends at pack 40 and the ledger says 26105111. Once the precision fault is cured, the saved number no longer matches the one the kiln office sends, and the robot would start the car again from the deck.
- Press pace. There is 0.2 s to spare after the set-down stop is restored. Turning every passing point into a stop would add about 2 s and stop the press.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Report explains why the robot skips the deck reading on some new cars: load numbers are rounded. | States all three links. (1) A RAPID num is single precision: whole numbers are exact only to about 8.39 million (2^23), and above 16,777,216 only even numbers can be held. (2) The 8-digit load numbers used since 28 September are therefore rounded, so two different loads in a row can look equal (example: 26104968 right after 26104967). (3) rGetCar then takes the 'same load' branch and keeps the previous car's nDeckZ, so the first course is dropped or crushed. The deck laser is cleared. |
| c2 | 8 | In the modules, the load number is carried exactly everywhere, and a resumed car is still not re-probed. | nLoadNew is dnum (or string) in BOTH MainSet and CommTask, the local nL in fParse is changed to match, nLoadCur is changed, and text output uses matching calls (DnumToStr, TPWrite \Dnum, or the string itself) in rGetCar, rSetCar, rReleaseCar and rLogPack. The branch that resumes the same load without probing still exists. |
| c3 | 8 | Report explains empty slots and the pack above the 9th course as one counting fault, with both triggers. | rSetNext adds 1 to nIdx before the pack is set. The clamp timeout in rPick is handled in rSetCar, so RETRY runs the whole of rSetNext again and adds 1 a second time, skipping a slot. On the last pack (108 on load 26104852) the count goes to 109, which is the 10th course. A restart from main part way through a pack skips a slot for the same reason. Both triggers are named: 10 clamp alarms and 4 restarts from main (29 Sept, 2 Oct, 8 Oct, 15 Oct). |
| c4 | 7 | In the modules, the pack count goes up once, only when the pack has actually been released. | nIdx is raised after the jaws are confirmed open in rPlace (or straight after rPlace returns), and the target is worked out from nIdx+1. The setting log and alarm text still give the right pack number. A retry or a restart from main takes the same slot again, and the last pack cannot run on to pack 109. |
| c5 | 5 | After a clamp alarm, the corrected program opens the jaws at the table before the robot lifts. | The handler, at the pick position, commands the clamp open and waits for diClampOpen before moving up, and the retry closes the clamp again. The report connects this to the 9 October entry: the slow clamp had taken hold of the pack, the robot lifted it 60 mm, and the first line of rPick then let it fall. |
| c6 | 9 | The 12B35 cross-course shift is traced to the offset direction and corrected with the right sign. | Cause: Offs moves along the car's Y axis whichever way the gripper is turned, but the pack is off centre along the jaws. Fix: RelTool(p,0,-nGripOff{nProd},0), or +offset in Y on odd courses and -offset in X on even courses. Check: 12B35 cross slot 1 is commanded at X 511.25, Y 631 (was 530, 649.75). Odd courses do not move (slot 1 stays at 631, 548.75). |
| c7 | 8 | The touched-up 9S30 cross-course table is put back to the drawing when the offset is corrected. | Notices that the 9S30 (product 2) cross slots in Recipe are 32 mm lower than SP-402 in both X and Y, from the touch-up of 14 September, and restores them: X 503, 950, 1397 and Y 468, 950, 1432. Says that correcting the offset alone would move good 9S30 cross courses 32 mm out in both directions. Cross slot 1 is then commanded at 470.75, 468. |
| c8 | 7 | Real pack loads are set for each product, and motion supervision goes back to 100 percent. | loPack is a fixed 39 kg, right for 9S25 only. A 12B35 pack is 8 x 11.60 = 92.8 kg, which caused the nine 50204 stops on 5 and 6 October. The program now selects load by product: about 38.9, 46.7, 92.8 and 31.1 kg for products 1 to 4, with centre of gravity offset in tool Y of 0, 32.25, 18.75 and -32.25 mm and about half the brick height in -Z. TuneValue 250 is returned to 100, and the report says that 250 removed the collision protection and let the robot crush courses. |
| c9 | 7 | Only the set-down point becomes a full stop again, with figures showing that the press is not held up. | MoveL pSet goes from z10 to fine, because the jaws were being told to open before the robot reached the slot. This is tied to the midday 2 October change, the 50024 messages and the rise in other rejects (about 2 to about 9 per Cell 4 car, hand lines unchanged). Pace shown: about 13.0 + 0.4 + 4.9 = 18.3 s against 18.5 s. The 0.35 s wait, 50 percent acceleration, 150 mm/s set-down speed and other passing points are kept. |
| c10 | 5 | The clamp alarms are traced to a slowing clamp that needs repair, not to a short wait time. | Uses CLAMP\_S in the setting log: daily average rises from about 0.57 s on 28 September to about 0.88 s on 16 October and passes the 0.80 s service limit on 14 October. Asks for cylinder seals, valve and air to be checked before Wednesday, and does not offer a longer MaxTime as the cure. |
| c11 | 9 | The start-up steps or module values deal safely with part-set car 340 left on the turntable. | Recognises that the car holds 40 packs while nIdx in the file reads 41, and that the saved load number 26105112 is the rounded form of 26105111. Either (a) starts with nIdx 40, nLoadCur 26105111, bDeckOK TRUE and nDeckZ -3.4, so pack 41 is next, or (b) has the car removed and finished by hand, and starts on an empty car with nIdx 0 and bDeckOK FALSE. Warns that otherwise the robot would treat the car as new and drive into the set brick. |
| c12 | 7 | The Excel list has the right loads for stale deck readings, empty slots and out-of-line cross courses. | Contains, within one or two in each group: 28 loads set on the previous car's deck reading (one is void 26104968; 21 were more than 3 mm out), 12 loads with empty slots (14 slots in all), and all 75 loads of 12B35. Groups overlap; together they come to 103 different loads. Load lists are in 'answers'. |
| c13 | 7 | Cars on the holding track are split correctly, under the ledger's load numbers and not the robot log's. | Of 37 Cell 4 cars in holding, 22 are to be inspected: the 14 of 12B35 plus 26105045, 26105063, 26105065, 26105080, 26105085, 26105098, 26105104 and 26105105. The other 15 may go. Numbers are the true ones, for example 26105063 (car 323) and 26105085 (car 122), not 26105064 and 26105084, which belong to hand-set cars. The 12B35 cars may be a separate group if a clear decision is given for them. |
| c14 | 4 | Start-up steps load both tasks together, restart the controller and prove the changes before production. | Says that CommTask and the T\_ROB1 modules must go in together because they share the load number, and that T\_COMM is a semistatic task, so it needs a controller restart (or to be switched to normal) for the change to take effect. Calls for a reduced-speed first run that checks at least cross-course position and a forced clamp alarm or restart. |

Fatal mistakes:

- The corrected program reads the deck on every start, including a part-set car, so it would measure the top of set brick and drive packs into the stack.
- The modules are missing, are fragments only, or declare nLoadNew as different types in CommTask and MainSet, so the program cannot be loaded and run.
- The offset change has the wrong sign or frame, so parallel courses that are right today would be set out of place.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
