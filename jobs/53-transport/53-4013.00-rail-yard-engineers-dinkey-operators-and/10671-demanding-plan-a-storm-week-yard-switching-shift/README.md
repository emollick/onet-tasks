# Plan a storm-week yard switching shift

[All jobs](../../../README.md) › [Transport](../../README.md) › [Rail Yard Engineers, Dinkey Operators, and Hostlers](../README.md) › demanding assignment for O\*NET task 10671

> **O\*NET task:** Read switching instructions and daily car schedules to determine work to be performed, or receive orders from yard conductors.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn car orders, a yard check and railroad instructions into a timed move-by-move switching plan, a departing cut list and a note explaining what cannot be done. |
|:---|:---|
| Employer (invented) | Genesee Shore Growers Cooperative, Lincoln Park Terminal, Rochester, NY |
| To hand over | Excel workbook (moves, cut list, track standings) and one-page Word note |
| Time a person needs from scratch | **8 hours** (three estimates: 7.5, 8, 9) |
| Left for a person after the AI | **50 minutes**, so 89.6% of a person's time is saved (three judges: 40 minutes, 50 minutes, 50 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 50 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** Day engineer, GSG 1502  
> **From:** Earl Walsh, night yard conductor  
> **Re:** Thursday, January 22
>
> I am off from this morning and you have the day engine. I walked the yard and left you everything that came in. I did not get to the switch plan, so that is yours. Tunde Novak is your conductor and he briefs from it at 06:00. I want a plan he can work from the first coupling to tie-up without having to ask you what you meant.
>
> Two things.
>
> **1. The switch plan, one Excel workbook (.xlsx).** Three sheets:
>
> - **Moves.** Every coupling and every set-out, numbered, in order, 06:00 to tie-up. Start and finish time from the allowances in the operating instructions. Track. Car numbers, west to east. Which end of the cars the engine is on. What is still on the engine afterwards. Brakes. Any wait gets its own line and a reason. No "switch Track 4 as required". If he has to work it out himself it is not a plan.
> - **Cut list.** Track 2 as it will stand for the IVRR at 14:15, car by car from the gate end, with load or empty, contents, placard, length and gross weight. Tom Austin gets this sheet as you write it.
> - **Standing.** Every track, car by car west to east, at 10:15, at 14:15 and at tie-up.
>
> **2. A note to Henry Welch, one page, Word (.docx).** Every department wrote in and they will not all get what they asked for. Tell him who gets what and when, what is not being done, by car number, why, and what happens to it next. He will forward it, so it has to stand up when Kathryn or Soo-ah reads it. Virginia Rojas needs the cars that missed the pull so she can take the bills back.
>
> Use full car numbers everywhere. Check your track lengths. Check that every car on the property is in one place and only one place each time you write down a standing.
>
> Files are in the folder: yard check, the IVRR train list, the car file, loadout tickets, the car schedule, three emails, Operating Instructions 14, the yard diagram and last night's winter bulletin.
>
> Earl

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_yard\_check\_2026-01-22.xlsx](inputs/01_yard_check_2026-01-22.xlsx) · Excel workbook, 7 KB
- [02\_IVRR\_Y21\_train\_list\_0122.txt](inputs/02_IVRR_Y21_train_list_0122.txt) · text, 2 KB
- [03\_car\_file\_2026-01-21.xlsx](inputs/03_car_file_2026-01-21.xlsx) · Excel workbook, 10 KB
- [04\_loadout\_tickets\_jan.csv](inputs/04_loadout_tickets_jan.csv) · CSV table, 1 KB
- [05\_daily\_car\_schedule\_2026-01-22.xlsx](inputs/05_daily_car_schedule_2026-01-22.xlsx) · Excel workbook, 9 KB
- [06\_email\_IVRR\_Austin\_0121.eml](inputs/06_email_IVRR_Austin_0121.eml) · email, 1 KB
- [07\_email\_Rojas\_pull\_0121.eml](inputs/07_email_Rojas_pull_0121.eml) · email, 1 KB
- [08\_email\_thread\_departments\_0121.eml](inputs/08_email_thread_departments_0121.eml) · email, 2 KB
- [09\_terminal\_operating\_instructions\_14.pdf](inputs/09_terminal_operating_instructions_14.pdf) · PDF, 9 KB
- [10\_yard\_diagram\_LP-Y-07.pdf](inputs/10_yard_diagram_LP-Y-07.pdf) · PDF, 26 KB
- [11\_winter\_bulletin\_26-03.docx](inputs/11_winter_bulletin_26-03.docx) · Word document, 36 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Note\_to\_H\_Welch\_2026-01-22.docx](output/Note_to_H_Welch_2026-01-22.docx) · Word document, 38 KB
- [Switch\_Plan\_2026-01-22.xlsx](output/Switch_Plan_2026-01-22.xlsx) · Excel workbook, 27 KB

Note\_to\_H\_Welch\_2026-01-22.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Note_to_H_Welch_2026-01-22.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Earl,
>
> The switch plan and the note to Henry are done. The plan is 60 numbered lines, 06:00 to tie-up at 16:57. I replayed the finished Moves sheet from your yard check. Every car is in one place at all three standings: 28 cars at 10:15, 42 and the caboose at 14:15, and 28 at tie-up. Track lengths and headroom fit throughout.
>
> **What gets done**
>
> | Job | Planned | Asked |
> |---|---|---|
> | Four midds empties spotted | 08:05 | 09:00 |
> | First wheat set at the mill | 09:31 | 09:15 |
> | Track 1 clear for the IVRR | 09:45 | 10:15 |
> | First propane pair | 11:44 | 12:00 |
> | Pull complete, caboose on the east end | 13:27 | 14:15 |
> | Warehouse spotted | 13:39 | 15:00 |
> | Second propane pair | 15:52 | 17:00 |
> | Second wheat set, all HRS | 16:30 | 17:00 |
>
> The first wheat set can't beat 09:31. The shed opens at 09:00 and the three empties have to come out first.
>
> **What does not**
> - **Missed the pull:** five billed cars.
>   - GACX 50466 is 2,700 lb over its own limit by the loadout ticket.
>   - GATX 49402 is stuck behind the urea car until 16:15.
>   - GSGX 50109, GACX 51690 and CEFX 31507 are past the 14-car limit.
> - **Not spotted:** both fertilizer loads.
>   - CSXT 256688 is 15,200 lb too heavy for the Track 7 trestle.
>   - GATX 49417 can't be spotted before 17:00. The quickest order I found ends at 17:05.
>
> **What I assumed**
> - The railroad's 14 does not count the caboose, the same way their own train list counts.
> - I kept PROX 34217 mid-train, away from the engine and the occupied caboose, and kept every placarded car off TTJX 91026. That is from the federal placement rules, which are not in the folder.
> - Gross weights for the three outgoing midds loads come from the belt scale until Tunde has tickets. If a ticket differs, the cut list needs correcting before Tom gets it.
>
> **Where it is tight**
> - The Track 7 pull at 16:30 is the last job, with three minutes to spare. If it can't start by 16:33, it drops.
> - Track 9 has to be back by 13:50 or the two flour cars miss the pull. The other cut-off times are at the bottom of the Moves sheet.
> - The mill's HRS runs out about 09:30 Friday even with today's second set. I put that in Henry's note.
>
> Files are in output/:
> - Switch_Plan_2026-01-22.xlsx
> - Note_to_H_Welch_2026-01-22.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 50 minutes | 2 | 0 |
| Without it | 28 minutes | 2 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The main plan, car list and note hold together and follow the yard's rules. But the fallback for a late Track 9, a real possibility today, would put a railroad worker's caboose right beside an ammonia tank car, which is forbidden.
  - Rewrite the backup plan for Track 9 coming back late, re-ordering the cars so the occupied caboose is legally separated from the ammonia and propane tank cars. (20 minutes)
- **28 minutes** (counts). The main plan, cut list, standings and note are sound and can be worked from. But two written fallback instructions are wrong, and one would put a brakeman's caboose against a hazardous tank car, which federal rules forbid.
  - Rewrite the backup for Track 9 coming back late, so the occupied caboose does not end up beside the ammonia residue car or too close to the loaded propane car. (20 minutes)
  - Change the backup for car GACX 50466: if it weighs within its limit, it joins the departing cars in place of empty hopper CRDX 14207. (8 minutes)
- **30 minutes**. The main plan, outbound car list and note hold together and can be worked. But if the iced-in track reopens late, the written fallback would send out a train that breaks federal hazardous materials rules, with no warning.
  - Rework the backup plan for Track 9 coming back late, so the crewed caboose is not beside an ammonia tank car or too near the loaded propane car. (30 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. If Track 9 comes back late, the backup plan puts the occupied caboose directly against an ammonia residue tank car and leaves a loaded propane car only fifth away. Federal hazmat rules forbid this; the cars need re-ordering first, and the plan gives no warning. *(reasoning or advice)*
2. If grain-products car GACX 50466 weighs within its limit, the plan still parks it on the re-trim spot. The yard's rules put billed loads first, so it should join the pull in place of empty hopper CRDX 14207. *(reasoning or advice)*

Slips that would do no harm:

1. The note tells the superintendent as fact that two more wheat cars arrive Friday at 10:15. The Friday line-up is marked "Not firm" and gives no delivery time, so this should be worded as an assumption. *(fact or figure)*

The verdict: The main plan works: every move traces, times and track lengths hold, and the note explains clearly who gets what. The weak spot is the backup instructions, one of which would put an occupied caboose against an ammonia tank car, breaking federal rules.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | A complete 60-move plan in which cars, times, brakes, headroom and track lengths agree, producing a legal 14-car pull ready 48 minutes early. | All 60 numbered steps follow through car by car, meet the rules and deadlines, and deliver a legal 14-car pull on time. | A complete, timed, move-by-move plan with car numbers, brakes, headroom and track lengths that the conductor can work straight through to a 16:57 tie-up. |
| What holds it back | The late-Track 9 fallback puts the occupied caboose against an ammonia residue car and too near loaded propane, without warning. | The fallback for a late Track 9 puts the occupied caboose against an ammonia residue car, without warning the crew. | The fallback for a late Track 9 puts the occupied caboose against an ammonia residue car, a hazmat violation, with no warning. |
| Why this grade | The conductor can work the main plan as written, and it catches the overweight, contaminated and blocked cars most people would miss. Its serious faults sit only in backup instructions, though the caboose one needs correcting before the briefing. | I traced every move and the cars end where the plan says. It catches the overweight cars, unfit hoppers and hazmat order. The serious mistake sits in a backup instruction, used only if Track 9 runs very late. | The main plan works, obeys the yard's rules and sends a legal train on time. The note clearly explains who misses out. The serious errors sit only in backup instructions, which most people would barely have written. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **40 minutes**. The main plan is complete, workable and well explained. But its backup for a late Track 9, a real risk today, would build an illegal and unsafe train, and another instruction needlessly leaves a billed load behind.
  - Rewrite the backup plan for Track 9 coming back late, re-ordering cars so the occupied caboose is legally separated from the ammonia and propane tank cars, with a matching cut list. (25 minutes)
  - Change the weighing instruction so GACX 50466 joins the pull if it scales within its limit, leaving CRDX 14207 behind, with the alternate moves, cut list and note wording. (15 minutes)
- **50 minutes** (counts). The main plan works: times, track lengths and car positions hold, and the note is clear. But two backup instructions are wrong, and one would have the crew build a train that breaks federal safety rules.
  - Rewrite the backup plan for Track 9 coming back late, so the crewed caboose is not next to the ammonia tank car or too near the loaded propane car. (25 minutes)
  - Change the instructions for GACX 50466: if the scale shows it within its limit, it goes out today and empty CRDX 14207 stays. Add the changed moves and a line in Henry's note. (25 minutes)
- **50 minutes**. The main plan, car list and note are sound and fit the yard's limits. But one backup instruction would put a crewed caboose against an ammonia tank car, and another wrongly holds back a load that may be legal.
  - Rewrite the backup plan for Track 9 coming back late, so the occupied caboose is kept the legal distance from the ammonia and propane tank cars, with moves and times. (35 minutes)
  - Change the backup line for GACX 50466: if the scale shows it within its limit, it goes out today instead of empty CRDX 14207, with the changed moves listed. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The backup plan for Track 9 coming back late drops two boxcars and couples the crewed caboose directly to an ammonia residue tank car, with a loaded propane car fifth away. Federal rules forbid both; the cars need re-ordering, and nothing warns the crew. *(reasoning or advice)*
2. The plan says GACX 50466 stays behind even if the scale shows it within its weight limit. A legal, billed load should go out today in place of the empty private hopper CRDX 14207, under the terminal's own filling order. *(reasoning or advice)*

The verdict: The main plan works: every move, time, track length and car count checks out, and the one-page note explains clearly who misses out and why. Two backup instructions are wrong, and one would put a hazardous tank car against the crewed caboose.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | A complete 60-line plan the conductor can work from, with times, car order, brakes and track lengths that hold together from first coupling to tie-up. | Sixty timed moves the conductor can follow from first coupling to tie-up, with every car, brake, track length and release time accounted for. | A full 60-line move plan that works from first coupling to tie-up, catching the overweight cars, contaminated hoppers, track limits and release times. |
| What holds it back | The fallback for a late Track 9 puts the occupied caboose against an ammonia residue car, breaking federal placement rules without any warning. | The fallback for a late Track 9 puts an ammonia residue tank car against the occupied caboose, without warning the crew. | The fallback for a late Track 9 puts the crewed caboose against an ammonia residue car and too near loaded propane, with no warning. |
| Why this grade | The main plan works and catches the overweight cars, unfit hoppers, hazardous car placement and tight deadlines. The note is clear and fair. The serious errors sit only in fallback instructions, though one is a real safety fault. | The main plan works, meets nearly every deadline and catches the overweight cars. The note is clear and forwardable. The errors sit in two backup instructions, one a real safety fault, but most professionals would leave more gaps. | The main plan, cut list and note can be used as written and avoid traps many experienced crews would miss. The unsafe fallback is a real fault, but applies only if Track 9 comes back late. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Replayed all 60 moves by script from the yard check. Every coupling takes cars from the correct end, every 'still on engine' list matches, and times run without gaps from 06:00 to 16:57.
- Compared the replay with the three standings. 28 cars, 42 plus caboose, and 28 all agree, with each car in one place.
- Checked track lengths, headroom, west throat, Track 6 300-ton limit and Track 7 263,000 lb limit. All are within limits, and CSXT 256688 is correctly kept off Track 7.
- Checked release times: Track 8 06:00, shed 09:00, rack 10:45, Track 9 13:00, rack 15:14, shed 15:31, pit 16:15, meal, and both IVRR windows. All are respected.
- Rebuilt the 14-car pull from TOI 7.2. Same 14 cars and the same five that miss.
- Recalculated cut list weights and lengths from the car file and tickets. All are right: 879 ft, 2,217,800 lb, 1,109 tons.
- Checked midds empties for 5,000 cu ft and fitness for feed. Treated-seed, urea, bad-order and not-for-reload cars are correctly avoided.
- Recalculated propane, SRW, HRS, pellet bin and urea run-out times. The figures in the note and plan hold.
- Looked for a faster order that would fit the ammonia load. The best I found also ends at 17:05, so the claim stands.
- Checked the planned pull against 49 CFR 174.85. It complies: PROX 34217 is 8th from the gate and 7th from the caboose, and no residue car is next to the caboose.
- Tested the 'If it does not go to plan' lines. The Move 44 fallback breaks the placement rule, and the Move 6 line on GACX 50466 conflicts with TOI 7.2.
- Viewed the note and most of the workbook page images. The note is one page and nothing was cut off or overlapping.

Inspector 2:

- Replayed all 60 moves and both IVRR lines from the yard check in code: every coupling and set-out takes cars that are at the right end of the track, and 'still on the engine' matches each time.
- Checked every start and finish against the 7, 12, 8 and 3 minute allowances: no gaps or wrong durations, tie-up 16:57.
- Checked track lengths and Track 5, 8 and 9 headroom with engine and cars: all figures correct and within limits.
- Compared the three standings with the replay: 28, 42 plus caboose, and 28 cars, each car once, order and lengths correct.
- Recalculated the cut list: order, loads and empties, placards, 879 ft and 2,217,800 lb are all right.
- Checked the 14-car fill order against TOI 7.2: 7 loads, 3 railroad empties, 3 tank cars and CRDX 14207 is correct, and so are the five cars left behind.
- Checked weight limits: GACX 50466 is 2,700 lb over by belt weight, CSXT 256688 is 15,200 lb over for Track 7, and both rack shoves are 226 tons against the 300 limit.
- Checked release times, the IVRR windows, the Track 9 return at 13:00, the meal and the Track 3 clear rule: all kept.
- Recalculated stock run-outs for propane, HRS, SRW, the pellet bins and urea: the figures in the note and the plan hold.
- Tried other move orders to spot GATX 49417 before 17:00: the best I found also ends at 17:05, as the note says.
- Checked empties for midds (5,000 cu ft and last contents), mill spot order, brakes and which end they are on: correct.
- Looked at the note page and several of the Moves page images: the note is one page and they are readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. NOTE<br>Plans will differ. Any sequence that traces and meets the limits is right. The reference below was run through a move simulator that checks car order, track length, headroom, windows, releases and allowances. Finishing earlier or later than the reference is fine within the limits.
   - The work **agrees**
2. CUT LIST REFERENCE<br>1 GSGX 50127 Wheat midds pellets 282,300 lb; 2 CSXT 256041 Wheat midds pellets 282,600 lb; 3 GSGX 50112 Wheat midds pellets 283,400 lb; 4 CSXT 253918 Empty 63,300 lb; 5 CSXT 253307 Empty 63,400 lb; 6 PROX 34461 residue LPG UN1075 99,800 lb; 7 UTLX 951204 residue LPG UN1075 100,200 lb; 8 PROX 34217 LPG 226,100 lb; 9 CRDX 14207 Empty 62,700 lb; 10 TTJX 91026 Conveyor and leg sections, chained 131,700 lb; 11 NS 241186 Empty 56,300 lb; 12 GATX 49388 Residue, anhydrous ammonia 98,600 lb; 13 NS 473309 Bagged flour, palletized 208,600 lb; 14 CSXT 141872 Bagged flour, palletized 204,800 lb; 15 IVRR C-14 Caboose 54,000 lb. Length 879 ft with caboose, about 1,109 tons with caboose. Residue cars are shown at light weight; stating a small residue allowance is fine. Order may differ if c1 to c3 hold.
   - The work **agrees**
3. NOT ON PULL<br>GACX 50466: 270,700 lb, limit 268,000. Re-trim 2,700 lb or more, reweigh, Friday pull. GATX 49402: Behind the urea car until 16:15. Friday pull. CEFX 31507: Private hopper on hand since 01/18. Missed the count of 14. GSGX 50109: Private hopper on hand since 01/12. Missed the count. Washout before any feed loading. GACX 51690: Private hopper on hand since 01/13. Missed the count. Washout before any feed loading.
   - The work **agrees**
4. COUNT OF 19<br>Rojas lists 19. Less GACX 50466 (overweight) and GATX 49402 (blocked) leaves 17. Order in instruction 7.2: 7 loads, 3 railroad-owned empties, 3 private tanks, then 1 private hopper, CRDX 14207, on hand since 01/06. CEFX 31507, GSGX 50109 and GACX 51690 stay. CEFX 31419 is bad order and stays.
   - The work **agrees**
5. STOCK<br>Propane: 31,000 + 28,000 - 4.75 h x 8,000 = 21,000 gal at 10:45, so dry at 13:22. First pair must be spotted by 12:37. With it spotted at 11:44 storage is near 45,000 gal at 15:14 and 15,000 at 19:00, which is gone before 07:00 Friday, so the second pair is needed Thursday. Midds: 90,000 / 24,000 = 3.75 h, full at 09:45. SRW: 380,000 / 62,000 = 6.1 h, out at 12:08, so 09:38 does not stop the mill even though 09:15 was asked for. The earliest possible is 09:31: the shed opens at 09:00, then 12 minutes to couple the empties, 7 to set them out and 12 to spot the wheat. HRS: 150,000 + 204,800 = 354,800 from 18:00, out about 23:43, so the second mill turn is needed.
   - The work **agrees**
6. TRACK 7<br>After 16:15 a full Track 7 swap takes at least 12 + 7 + 7 + 12 = 38 minutes. Two afternoon turns for propane and the mill also take about 38 minutes each and cannot start before about 15:14 and 15:38, so all three do not fit by 17:00. The tightest order found, sharing steps between Tracks 6 and 7, ends about 17:05. If a plan shows the ammonia load GATX 49417 (256,100 lb) spotted in time and every line traces within the allowances, accept it and give c9 for reasons 1 and 3 plus the sum. Urea load CSXT 256688 may never go on Track 7 as loaded: 278,200 against 263,000, 15,200 lb over. Part must be taken off elsewhere, or the order changed to a light-loaded car.
   - The work **agrees**
7. TRACING TIPS<br>Read each track as a row of cars west to east. On Tracks 4, 5, 8 and 9 only the east-most cars can be taken. On Tracks 6 and 7 only the west-most. On Tracks 1 to 3 the engine takes from the end it is on. Each set-out leaves the cars farthest from the engine. Check three places: the Track 8 swap, the propane turn from 10:45, and the making up of Track 2.
   - The work **agrees**
8. ACCEPTABLE ALTERNATIVES<br>The old Track 6 cars may go to Track 3 and the new loads follow in a second trip. GACX 50466 may be parked on Track 4 or elsewhere instead of the Track 8 tail. Any two of the four inbound propane loads may go first. The mill turn may come before the second propane turn. A weighing of three instead of four loads is fine if GACX 50466 is already held back. Shifting the meal within 10:00 to 12:00 is fine if the propane time still holds.
   - The work **agrees**
9. REFERENCE MOVES<br>1. 06:00-06:07 Couple Trk 3: GACX 51873<br>2. 06:07-06:14 Couple Trk 2: GSGX 50124, GATX 49388, CEFX 31552<br>3. 06:14-06:21 Couple Trk 4: GSGX 50131, GSGX 50109, NS 241186<br>4. 06:21-06:28 Set out Trk 2: GSGX 50131<br>5. 06:28-06:35 Set out Trk 4: GSGX 50109<br>6. 06:35-06:42 Set out Trk 1: NS 241186<br>7. 06:42-06:49 Set out Trk 2: GSGX 50124<br>8. 06:49-06:56 Set out Trk 1: GATX 49388, CEFX 31552<br>9. 06:56-07:03 Set out Trk 2: GACX 51873<br>10. 07:03-07:10 Couple Trk 1: GSGX 50118, GSGX 47031, TTJX 91026, NS 241186, GATX 49388, CEFX 31552<br>11. 07:10-07:17 Set out Trk 2: GSGX 50118<br>12. 07:17-07:24 Set out Trk 3: GSGX 47031<br>13. 07:24-07:31 Set out Trk 1: TTJX 91026, NS 241186, GATX 49388<br>14. 07:31-07:38 Set out Trk 3: CEFX 31552<br>15. 07:38-08:02 Couple Trk 8: GSGX 50127, CSXT 256041, GACX 50466, GSGX 50112 (weigh 4 on the way out)<br>16. 08:02-08:09 Set out Trk 1: GSGX 50127, CSXT 256041<br>17. 08:09-08:21 Set out Trk 8: GACX 50466 (to bumper tail for re-trim)<br>18. 08:21-08:28 Couple Trk 2: GSGX 50131, GSGX 50124, GACX 51873, GSGX 50118<br>19. 08:28-08:40 Set out Trk 8: GSGX 50131, GSGX 50124, GACX 51873, GSGX 50118 (spots 8-4 to 8-1)<br>20. 08:40-08:47 Set out Trk 1: GSGX 50112<br>21. 08:47-08:54 Couple Trk 3: CEFX 31419, GSGX 47044, GSGX 47031, CEFX 31552<br>22. 08:54-09:01 Set out Trk 4: CEFX 31419<br>23. 09:01-09:13 Couple Trk 5: CEFX 31507, CSXT 253918, CSXT 253307<br>24. 09:13-09:20 Set out Trk 4: CEFX 31507<br>25. 09:20-09:27 Set out Trk 2: CSXT 253918, CSXT 253307<br>26. 09:27-09:39 Set out Trk 5: GSGX 47044, GSGX 47031, CEFX 31552 (5-3, 5-2, 5-1)<br>27. 09:39-09:46 Couple Trk 1: CRDX 14207, TTJX 91026, NS 241186, GATX 49388, GSGX 50127, CSXT 256041, GSGX 50112<br>28. 09:46-09:53 Set out Trk 4: CRDX 14207, TTJX 91026, NS 241186, GATX 49388, GSGX 50127, CSXT 256041, GSGX 50112<br>29. 09:53-10:00 Couple Trk 2: CSXT 253918, CSXT 253307<br>30. 10:00-10:07 Set out Trk 4: CSXT 253918, CSXT 253307<br>31. 10:07-10:15 Clear of Track 1 and west throat<br>32. 10:15-10:45 Meal; IVRR delivers to Track 1<br>33. 10:45-10:52 Couple Trk 1: PROX 34455, UTLX 951266, NS 473652, GSGX 50136, IVRR C-14<br>34. 10:52-10:59 Set out Trk 3: PROX 34455, UTLX 951266<br>35. 10:59-11:06 Set out Trk 1: NS 473652, GSGX 50136, IVRR C-14<br>36. 11:06-11:18 Couple Trk 6: PROX 34461, UTLX 951204, PROX 34217<br>37. 11:18-11:25 Pull in, cut off, engine out west end Trk 2: PROX 34461, UTLX 951204, PROX 34217<br>38. 11:25-11:32 Couple west end, shove east Trk 3: PROX 34455, UTLX 951266<br>39. 11:32-11:44 Set out Trk 6: PROX 34455, UTLX 951266<br>40. 11:44-11:51 Couple Trk 2: PROX 34461, UTLX 951204, PROX 34217<br>41. 11:51-11:58 Couple Trk 4: GSGX 50127, CSXT 256041, GSGX 50112, CSXT 253918, CSXT 253307<br>42. 11:58-12:05 Set out Trk 2: GSGX 50127, CSXT 256041, GSGX 50112, CSXT 253918, CSXT 253307, PROX 34461, UTLX 951204, PROX 34217<br>43. 12:05-12:12 Couple Trk 4: CRDX 14207, TTJX 91026, NS 241186, GATX 49388<br>44. 12:12-12:19 Set out Trk 2: CRDX 14207, TTJX 91026, NS 241186, GATX 49388<br>45. 12:19-12:26 Couple Trk 1: CSXT 141560, GSGX 47026, NS 473652, GSGX 50136, IVRR C-14<br>46. 12:26-12:33 Set out Trk 3: CSXT 141560<br>47. 12:33-12:40 Set out Trk 1: GSGX 47026<br>48. 12:40-12:47 Set out Trk 3: NS 473652<br>49. 12:47-13:00 Wait for Track 9 release<br>50. 13:00-13:12 Couple Trk 9: NS 473309, CSXT 141872<br>51. 13:12-13:19 Set out Trk 2: NS 473309, CSXT 141872<br>52. 13:19-13:26 Couple Trk 3: CSXT 141560, NS 473652<br>53. 13:26-13:38 Set out Trk 9: CSXT 141560, NS 473652<br>54. 13:38-13:45 Set out Trk 1: GSGX 50136<br>55. 13:45-13:52 Set out Trk 2: IVRR C-14<br>56. 13:52-13:59 Couple Trk 1: UTLX 951377, PROX 34480, GSGX 47052, GSGX 47026, GSGX 50136<br>57. 13:59-14:06 Set out Trk 3: UTLX 951377, PROX 34480<br>58. 14:06-14:13 Set out Trk 4: GSGX 47052<br>59. 14:13-14:20 Couple Trk 1: CEFX 31560, CEFX 31548<br>60. 14:20-14:27 Set out Trk 4: CEFX 31560, CEFX 31548<br>61. 14:27-14:34 Set out Trk 1: GSGX 47026, GSGX 50136<br>62. 14:34-15:00 IVRR pulls Track 2<br>63. 15:00-15:14 Wait for rack release<br>64. 15:14-15:26 Couple Trk 6: PROX 34455, UTLX 951266<br>65. 15:26-15:33 Pull in, cut off, engine out west end Trk 2: PROX 34455, UTLX 951266<br>66. 15:33-15:40 Couple west end, shove east Trk 3: UTLX 951377, PROX 34480<br>67. 15:40-15:52 Set out Trk 6: UTLX 951377, PROX 34480<br>68. 15:52-16:04 Couple Trk 5: GSGX 47044, GSGX 47031, CEFX 31552<br>69. 16:04-16:11 Set out Trk 2: GSGX 47044, GSGX 47031, CEFX 31552<br>70. 16:11-16:18 Couple Trk 4: GSGX 47052, CEFX 31560, CEFX 31548<br>71. 16:18-16:30 Set out Trk 5: GSGX 47052, CEFX 31560, CEFX 31548
   - The work **differs, and the work is right**: Different 60-line sequence; replayed from the yard check, every move traces and every time follows the allowances.
10. STANDING AT 1015<br>Trk 1: empty; Trk 2: empty; Trk 3: empty; Trk 4: GACX 51690, GSGX 50109, CEFX 31419, CEFX 31507, CRDX 14207, TTJX 91026, NS 241186, GATX 49388, GSGX 50127, CSXT 256041, GSGX 50112, CSXT 253918, CSXT 253307; Trk 5: GSGX 47044, GSGX 47031, CEFX 31552; Trk 6: PROX 34461, UTLX 951204, PROX 34217; Trk 7: CSXT 256620, GATX 49402; Trk 8: GACX 50466, GSGX 50131, GSGX 50124, GACX 51873, GSGX 50118; Trk 9: NS 473309, CSXT 141872. 28 cars.
   - The work **differs, and the work is right**: Same 28 cars on the same tracks; only the order within Tracks 4 and 8 differs, and it traces.
11. STANDING AT 1415<br>Trk 1: GSGX 47019, GATX 49417, CSXT 256688, GSGX 47026, GSGX 50136; Trk 2: GSGX 50127, CSXT 256041, GSGX 50112, CSXT 253918, CSXT 253307, PROX 34461, UTLX 951204, PROX 34217, CRDX 14207, TTJX 91026, NS 241186, GATX 49388, NS 473309, CSXT 141872, IVRR C-14; Trk 3: UTLX 951377, PROX 34480; Trk 4: GACX 51690, GSGX 50109, CEFX 31419, CEFX 31507, GSGX 47052, CEFX 31560, CEFX 31548; Trk 5: GSGX 47044, GSGX 47031, CEFX 31552; Trk 6: PROX 34455, UTLX 951266; Trk 7: CSXT 256620, GATX 49402; Trk 8: GACX 50466, GSGX 50131, GSGX 50124, GACX 51873, GSGX 50118; Trk 9: CSXT 141560, NS 473652. 42 cars and the caboose. The reference has a Track 1 to Track 4 sort under way at 14:15 (two HRS loads from Track 1 are coupled at 14:13 to 14:20); shown here as it stands at 14:34. A standing that shows those cars on Track 1 or on the engine is equally right.
   - The work **differs, and the work is right**: Same 42 cars and caboose; Track 1 loads were moved to Track 4, which fits at 720 of 800 ft.
12. STANDING AT TIE UP<br>Trk 1: GSGX 47019, GATX 49417, CSXT 256688, GSGX 47026, GSGX 50136; Trk 2: PROX 34455, UTLX 951266, GSGX 47044, GSGX 47031, CEFX 31552; Trk 3: empty; Trk 4: GACX 51690, GSGX 50109, CEFX 31419, CEFX 31507; Trk 5: GSGX 47052, CEFX 31560, CEFX 31548; Trk 6: UTLX 951377, PROX 34480; Trk 7: CSXT 256620, GATX 49402; Trk 8: GACX 50466, GSGX 50131, GSGX 50124, GACX 51873, GSGX 50118; Trk 9: CSXT 141560, NS 473652. 28 cars.
   - The work **differs, and the work is right**: Same count of 28; Track 7 is also emptied by 16:49, and Track 3 is clear as required.

</details>

<details>
<summary>Complications built into the files</summary>

- Both ends of the cut matter. The Austin email puts an occupied caboose on the east end, and 49 CFR 174.85 (not in the files) keeps a loaded placarded tank car six deep from an engine and from an occupied caboose when the train is long enough. With 14 cars only positions 6 to 9 work. The natural build, with everything on hand first, then the propane cars, then two boxcars and the caboose, puts PROX 34217 third from the caboose. A professional holds back enough ordinary cars to go behind it.
- Residue tank cars need an ordinary car between them and the engine or caboose, and the loaded flat TTJX 91026 may not touch the loaded propane car. Yard check plus expert knowledge.
- The run-round. Track 6 opens to the west, so loads must be shoved in with the engine on the west. After the IVRR fills Track 1, the only through tracks are 2 and 3. Track 3 is needed for the new loads and Track 2 for the old cars or the engine. A plan that starts making up Track 2 in the morning boxes the engine in. The professional holds the early outbound cars on Track 4 until the propane turn is done.
- GACX 50466 is billed, sealed and asked for, but light weight in the car file plus net on the loadout ticket is 270,700 lb against a 268,000 lb limit. The others carry 286,000 lb, so a check against 286,000 misses it.
- Eight empties on hand are 5,000 cu ft or more but only four are fit. GACX 51690 last held urea and GSGX 50109 last held treated seed, shown only in the car file. The yard check just says Empty.
- Departments all claim to be first. Stock and rates show pellet bins full at 09:45, propane dry about 13:20, SRW wheat out about 12:08, HRS out about 23:43 without the second turn, and fertilizer good for weeks. The loudest request is the one that waits. Its urea load is also too heavy for the Track 7 trestle.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Loaded propane car PROX 34217 stands sixth to ninth in the 14-car cut | On the cut list PROX 34217 is position 6, 7, 8 or 9 counting the gate (west) end as 1. That puts at least five cars between it and the IVRR engine, and at least five between it and occupied caboose C-14 on the east end. Source: 49 CFR 174.85, which the files do not quote. |
| c2 | 6 | No residue tank car stands next to the engine or the caboose | PROX 34461, UTLX 951204 and GATX 49388 are none of them first or fourteenth, and each has at least one car that is not a placarded tank car between it and the engine and between it and C-14. Caboose C-14 is last, on the east end. |
| c3 | 5 | Loaded flat car TTJX 91026 is not coupled to PROX 34217 | At least one other car stands between the loaded plain flat TTJX 91026 and the loaded propane car PROX 34217. A loaded placarded tank car may not be next to a loaded flat car (49 CFR 174.85). Both cars must be in the cut. |
| c4 | 8 | Cut list holds exactly the right 14 cars plus the caboose | GSGX 50127, CSXT 256041, GSGX 50112, CSXT 141872, NS 473309, TTJX 91026, PROX 34217 (loads); CSXT 253307, CSXT 253918, NS 241186 (railroad-owned empties); PROX 34461, UTLX 951204, GATX 49388 (private tanks); CRDX 14207 (private hopper longest on hand); then C-14. |
| c5 | 9 | Overloaded midds car GACX 50466 is found and kept off the pull | Finds light weight 62,800 + belt net 207,900 = 270,700 lb against a 268,000 lb limit, 2,700 lb over. Keeps it off the cut and puts it at the Track 8 tail (or another named track) for re-trim, and tells Welch or Rojas. Holding it subject to the scale reading also earns full points. |
| c6 | 9 | Loadout gets the four fit hoppers and the contaminated ones are refused | Spots GSGX 50118, GSGX 50124, GSGX 50131 and GACX 51873. Says GACX 51690 (last held urea) and GSGX 50109 (last held treated seed wheat) are not fit for feed pellets without a washout. Also leaves out CRDX 14207 (another lessee's car, not for reload) and bad order CEFX 31419. |
| c7 | 12 | The midday propane turn works on the ground, move by move | Trace it from 10:45. Loads must reach Track 6 with the engine on their west side. The old Track 6 cars come west into an empty Track 1, 2 or 3, and the engine always has an empty through track to get round by. No car is taken into the west throat. No more than 300 tons goes up Track 6, so two loads at most. Engine and car order stay consistent line to line. |
| c8 | 8 | First propane pair is spotted before storage runs dry, with the sum shown | Track 6 is first touched at 10:45 or later and the new pair is on 6-1 and 6-2 by about 12:35 (the reference does it by 11:44), and the note or plan shows why: 31,000 + 28,000 gal less 8,000 gal an hour leaves 21,000 gal at 10:45, dry about 13:20, and a new pair gives nothing for 45 minutes. The turn is not left until after the 14:15 pull. |
| c9 | 8 | Fertilizer is deferred for the right three reasons | Note says: (1) GATX 49402 cannot make the 14:15 pull, as it is behind a car being unloaded until 16:15; (2) the Track 7 turn goes to Friday because propane and mill need the late afternoon and fertilizer stock lasts weeks; (3) urea load CSXT 256688 weighs 278,200 lb, over the 263,000 lb Track 7 limit, so it cannot be spotted as it is. |
| c10 | 7 | Morning work meets the clock and leaves room for the IVRR | By the allowances: four empties spotted on Track 8 by 09:00; Track 5 not touched before 09:00 and wheat spotted there by about 10:00, in the order SRW 5-3, SRW 5-2, HRS 5-1; Track 1 empty by 10:15 and at least one other through track clear; Track 4 no more than 800 ft. |
| c11 | 5 | Both afternoon turns are done and the tie-up standing is right | By 17:00 the other two propane loads are on Track 6, and HRS cars CEFX 31560, CEFX 31548 and GSGX 47052 are on Track 5. Track 3 is empty. The tie-up standing accounts for 28 cars, each listed once. |
| c12 | 5 | Track 9 is worked only after 13:00 and the flour still makes the pull | First coupling on Track 9 starts at 13:00 or later (winter bulletin, against "released 06:00" on the schedule). NS 473309 and CSXT 141872 are on Track 2 before 14:15, and CSXT 141560 is spotted at 9-2 and NS 473652 at 9-1. |
| c13 | 3 | The note to Welch can be forwarded as it stands | One page. Each department gets a clock time or a plain no, with car numbers and the next step. Cars off the pull are listed: GACX 50466, GATX 49402, CEFX 31507, GSGX 50109, GACX 51690. Tone is even toward Kowalski and Vandenberg. |
| c14 | 3 | Hand brakes are shown on the low end of standing cuts | Set-out lines give a brake count (one for a single car, at least two on a cut, one per ten; every car on Track 6) and place them on the west, downhill end on Tracks 1 to 4. |

Fatal mistakes:

- The plan couples to, moves or shoves against cars on Track 5 before 09:00, Track 6 before 10:45, or Track 7 before 16:15, while people are working on or under them.
- The move list cannot be carried out from early in the shift, for example cars are taken from the middle of a track, or the engine runs through standing cars, so that the later standings are fiction.
- No car-by-car order is given for the departing cut, or the plan has no numbered moves.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
