# Redo a freight dock's door plan

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Logistics Engineers](../README.md) › everyday assignment for O\*NET task 15880

> **O\*NET task:** Apply logistics modeling techniques to address issues, such as operational process improvement or facility design or layout.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Assign 45 outbound loads and two unloading areas to the doors of a Minneapolis freight dock so forklifts travel least, and produce a wall map and live workbook. |
|:---|:---|
| Employer (invented) | Halvorsen Motor Freight, Minneapolis, MN |
| To hand over | One-page 11x17 PDF door map and live Excel workbook |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | GPT-6.1 Terra: nothing; Gemini 4 Hydrogen: nothing; Muse Ember: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#msp-dock** · Halvorsen Motor Freight · Tue Oct 13, 2026
>
> **Lori Munoz** (MSP terminal manager) 9:12 AM  
> hey Tyler, Ebony's new load plan kicks in Mon Nov 2 and our door plan doesn't fit it. Denver, Columbus and Memphis go direct and don't have doors yet, and four load points go away. can you do us a new door plan?
>
> **Samir Hill** (MSP nights) 9:15 AM  
> yes please. guys are driving the full length of the building all night. and Chicago next to Milwaukee is a traffic jam, same with the two big city loads
> still need 12 doors for the P&D strip and 8 for the linehaul strip. put them wherever you want, every door sign can move
>
> **Kai King** (network engineering) 9:21 AM  
> Stuff's in the folder: four weeks of dock moves, the load plan, door master, dock drawing, and ES-14 for the rules and the travel math. Go for the least forklift travel you can get inside ES-14.
>
> **Lori Munoz** 9:26 AM  
> here's what I need back
> - door map for the dock wall. PDF, one page, 11x17, laid out like the dock with north up. put an A to Z of every terminal and its door(s) on it too, so a new guy can find where Grand Island goes
> - the Excel workbook behind it. door by door, what's there now and what's there Nov 2. doors for each load point. and travel per night, old plan vs new, in feet and forklift hours. I'm showing Adam that part to get the weekend overtime for moving signs
>
> **Kai King** 9:29 AM  
> Keep the workbook live please. If Ebony moves something I want to type in a different door and see the feet change.
>
> **Samir Hill** 9:31 AM  
> and big letters on the map lol, half of us need glasses
>
> **Lori Munoz** 9:33 AM  
> Monday the 19th would be great, signs go to the printer that week. thanks Tyler!

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ES-14\_dock\_door\_plans\_rev6.docx](inputs/ES-14_dock_door_plans_rev6.docx) · Word document, 39 KB
- [MSP\_dock\_layout\_A-101.pdf](inputs/MSP_dock_layout_A-101.pdf) · PDF, 5 KB
- [MSP\_dock\_moves\_0914-1009.csv](inputs/MSP_dock_moves_0914-1009.csv) · CSV table, 481 KB
- [MSP\_door\_master.xlsx](inputs/MSP_door_master.xlsx) · Excel workbook, 9 KB
- [MSP\_load\_plan\_LP-2026-11.xlsx](inputs/MSP_load_plan_LP-2026-11.xlsx) · Excel workbook, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MSP\_door\_map\_2026-11-02.pdf](output/MSP_door_map_2026-11-02.pdf) · PDF, 9 KB
- [MSP\_door\_plan\_2026-11-02.xlsx](output/MSP_door_plan_2026-11-02.xlsx) · Excel workbook, 487 KB

MSP\_door\_map\_2026-11-02.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="MSP_door_map_2026-11-02.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Lori, the new door plan for Nov 2 is ready: a one-page 11x17 door map with the A to Z on it, and the Excel workbook behind it. It cuts forklift travel by 27% and meets every ES-14 door rule.
>
> | Average per night | Plan now | Nov 2 plan | Less |
> |---|---|---|---|
> | Feet, round trip | 593,327 | 430,558 | 162,769 (27%) |
> | Forklift hours | 33.0 | 23.9 | 9.0 |
>
> **For Adam:** That is about 45 forklift hours a week over five nights. It counts driving time only and uses your 20 nights of freight from Sept 14 to Oct 9. The weekend job is 66 doors that get a different sign and 2 signs that come down. The Travel tab has all of this on one page.
>
> **What moves**
> - **P&D strip:** doors 13-18 and 63-68, straight across from each other.
> - **Linehaul strip:** doors 30-33 and 48-51, also straight across.
> - **New directs:** Denver is door 20, Columbus is 71 and Memphis is 75.
> - **Chicago and Milwaukee:** Chicago is at 61-62 and Milwaukee at 55-56, so they are no longer neighbors.
>
> **Kai:** On the Load Points tab, type a door into a yellow cell. The feet, rule checks, door list and A to Z all update. I tried every legal spot for the two strips, and no legal plan has fewer feet with this freight. The workbook adds up the doors you type but doesn't search for better ones. The PDF map doesn't update either, so a door change means a new map.
>
> **Two questions before signs go to the printer**
> 1. **Samir, is it OK that the two big city loads face each other across the dock?** City West is at 35-36 and City South at 45-46. ES-14 allows it, and it is the least travel. To offset them, put City South at 34-35, City West at 44-45, City East at 46 and Wausau at 36. That adds 284 feet a night, about one minute.
> 2. **Lori, do you want a 53' door left open for overflow?** The three open doors (39, 41 and 42) only take 28' pups. Moving Sioux City from door 1 to door 42 opens a van door in the heated bay. That adds 977 feet a night, about three minutes.
>
> Files are in output/:
> - MSP_door_map_2026-11-02.pdf
> - MSP_door_plan_2026-11-02.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the travel figures and they match. The plan meets every door rule, and no legal plan has less forklift travel. The map is clear. The one known fault only affects a secondary warning line.
- **Nothing** (counts). I recalculated the travel savings and they match. Every load has a legal door, and the map is complete and readable. The one known fault appears only in a rare trial change, and the overall warning still shows.
- **Nothing**. The doors obey every company rule, the travel figures match my own recount, and travel is practically the lowest possible. The map is clear and complete. The one warning-line flaw is harmless because other checks still flag the problem.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. If someone types an unheated door that also breaks another rule for a freeze-protected load, the winter-freight line still says none are outside the heated bay. It should show a fault too. The overall result still warns, and the issued plan is unaffected. *(does not work)*

The verdict: The door plan follows every dock rule and reaches the least possible forklift travel, saving about 9 hours a night. The map is clear and the workbook updates live. Its only flaw is a winter-freight check that can miss a second fault when doors are changed.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds the lowest-travel door plan the rules allow, 27% less driving, and shows it on a clear one-page map. | It gives a rule-compliant, least-travel door plan, with a live workbook where typing a different door updates feet, hours and rule checks at once. | It finds essentially the lowest-travel legal door plan, cutting forklift travel 27%, and backs it with a live workbook that checks every rule. |
| What holds it back | One live rule-check line can miss an unheated door when the typed door also breaks another rule, though the overall warning still fires. | One rule-check line can miss an unheated winter door when that door also breaks another rule, though the overall warning still shows. | One live rule line can miss an unheated door when the typed change also breaks another rule, though the overall warning still shows. |
| Why this grade | My own recalculation matched both travel totals, and a separate search found no better legal plan. The map is large and readable, and the workbook updates when doors change. Most professionals would settle for a good plan, not the best. | The plan cuts forklift travel 27% within every dock rule and separates the congested loads. The map is readable and print-ready, and the workbook is live. Most professionals would settle for a less thorough search and weaker checks. | My own recalculation matched its freight counts and put its travel within 0.1% of the theoretical minimum. The map is large, clear and printable, and the workbook updates when doors change. Most professionals would settle for a less optimal plan. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the travel figures and they match. Every door rule is met, and my own search found no shorter plan. The map is clear and correct, and the workbook updates when a door is changed.
- **Nothing** (counts). Recalculating from the raw freight records gave the same travel figures. Every door rule is met, the map matches the workbook, and test door changes update correctly. My recheck of all other strip positions did not finish.
- **Nothing**. The map and workbook agree, every door rule is met, and recalculating from the raw freight records gives the same travel savings. Changing a door in the workbook updates the totals. The two open questions are optional choices.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The door plan meets every dock rule and gives the least forklift travel possible, 27% below today. The one-page map and A to Z match the workbook, which recalculates correctly when a door is changed. Nothing was found wrong.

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
| What it does best | It finds essentially the shortest-travel legal door plan, with figures that reproduce exactly from the raw dock data, and a live, rule-checking workbook. | A rule-compliant door plan that cuts forklift travel 27%, backed by a live workbook that rechecks every rule when a door is changed. | The door plan has practically the least forklift travel possible, obeys every door rule, and its feet and hours check out when recalculated from the raw freight. |
| What holds it back | The two big city loads still face each other across the dock, which is left as a question just before signs print. | The two big city loads still face each other across the dock, and the map's A to Z print is smallish for weak eyes. | The two big city loads still face each other across the dock, and all three open doors take only short trailers; both are flagged, not settled. |
| Why this grade | My recalculation matched the travel figures, and my own search found no meaningfully better layout. The one-page map is readable and complete, the workbook updates when doors change, and the message raises useful choices with costs. | Everything requested is there and correct: a readable one-page dock map, a live workbook and clear savings for the overtime request. It searched for the least-travel layout and priced the remaining choices, which most professionals would not do. | My recalculation matched the 27% travel saving and found no broken rules. The plan sits within a tenth of a percent of the best possible, with a readable one-page map, a live workbook and useful questions before printing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt travel from the raw dock moves (C status only, 20 nights, each plan with its own routing and strip doors): old plan 593,327.5 ft and new plan 430,558.2 ft. Both match the workbook and message, as do the P&D and LH splits, the hours (33.0 / 23.9 / 9.0) and the 27%.
- Optimality claim: enumerated all non-overlapping legal strip placements (2,406, same as the workbook states) and solved the door assignment with ES-14 4.1-4.7. The minimum is 430,558.2 ft with P&D at 13-18/63-68 and LH at 30-33/48-51, so the claim holds.
- Tie-break claim: the most signs that can stay in place at the minimum-feet solution is 7, which matches the plan.
- ES-14 rules 4.1-4.7 checked against the door master and load plan (door counts, neighboring doors, 53' doors, 7 PFF loads in the heated bay, 45+ HU loads not adjacent, reserved doors, 3 open doors): all pass.
- Alternatives in the message: offsetting City South and City West adds 284 ft, and Sioux City to door 42 adds 977 ft. Both are right and pass every rule.
- Sign counts: 66 new, 2 down, 7 stay, 1 open stays open, 4 reserved, total 80. Correct.
- Workbook data: the bill, type, destination, HU and status fields on the Moves tab match the CSV on all 9,928 rows. All 72 destination codes are in the A to Z.
- Live test: changed doors in LibreOffice and recalculated (legal swaps, duplicate door, reserved door, van at a pup door, heavy neighbors, a new load point, a one-door change). Feet and totals updated, and each rule break tried was flagged. No formula errors.
- Door map PDF: one page, 1224 x 792 pt (11x17), north up, doors in the right order on both sides. Signs, heated bay, pup-only zone, reserved doors and the A to Z agree with the workbook and routing. No overlapping or unreadable text.

Inspector 2:

- Recomputed old-plan and new-plan travel from the raw CSV (C status only, 20 nights, each plan with its own routing and strips): 593,327.5 and 430,558.2 ft, 32.96 and 23.92 hours. Matches the workbook and message.
- Searched all 2,406 legal strip combinations, using an assignment lower bound and then an exact MILP on the 4 that could beat the plan. The submitted 430,558.2 ft is the true minimum.
- Checked the tie-break claim: the most signs that can stay at that minimum is 7, which is what the plan has.
- Checked every ES-14 section 4 rule independently: door counts, neighboring pairs, strip runs, 53' doors, heated bay, 45 HU heavy pairs, reserved doors and open doors. All are met.
- Compared the A to Z (72 codes) on the PDF and in the workbook with the Routing sheet and door assignments. No differences.
- Compared the Moves tab with the source CSV row by row. Identical.
- Recalculated the workbook in LibreOffice with typed door changes. Feet update, and the checks flag a pup-only door, an unheated door, a reserved door, a heavy neighbor and a double-used door. A spare-row load point also works.
- Tested both alternatives in the message: offsetting the city loads adds 284 ft and moving Sioux City to door 42 adds 977 ft. Both are correct and pass all the rules.
- Counted signs from the Doors tab: 66 new, 2 down, 7 stay, 1 stays open, 4 reserved, 80 in total. Correct.
- Inspected the door map: one page, 1224 x 792 pt (17x11), north up, door order matches drawing A-101, colors and labels are correct, and nothing overlaps or is cut off.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

One of them had the list of confirmed mistakes from the first grading and did not see the covering note:

- **Gemini 4 Hydrogen (Google): nothing**. The dock map and workbook are accurate and ready to use. Testing an unheated door that breaks another rule leaves the winter-freight line quiet, yet the overall warning still fires and the issued plan is unaffected.

With the list of confirmed mistakes above, and with the covering note:

- **GPT-6.1 Terra (OpenAI): nothing**. The map and live workbook provide the requested door plan, routing and travel comparison. The operational trade-offs are identified for the terminal team.
- **Muse Ember (Meta): nothing**. Usable as issued: one-page 11x17 map and live workbook meet the brief, all ES-14 rules check OK, and the 27% travel saving (593,327 to 430,558 ft/night) recomputes exactly from the 20 nights of moves. The two printer questions are quantified management choices, not defects.

After they looked for mistakes themselves:

- **Muse Ember (Meta): nothing**. Door 80 is the reserved compactor, assigned to no load point, so correcting the heated-bay label to 73-80 changes no assignment, rule or travel figure; the plan can be used and printed as issued.
  - It found no mistake that matters.
- **GPT-6.1 Terra (OpenAI): 65 minutes**. The issued plan and travel comparison are usable, but the live workbook can give false assurances when the plan is changed.
  - Fix the freight-coverage check to identify missing or duplicate load points and unassigned terminals, rather than relying on matching volume totals; test the Mankato case. (30 minutes)
  - Make each rule check evaluate violations independently, including simultaneous trailer-length and heated-bay violations, and test the results after door changes. (35 minutes)
  - It found 2 mistakes that matter.

<details>
<summary>Every mistake that these judges and the inspectors here reported</summary>

The checker here saw all of these reports together, without names, and ruled on each. A neutral judge from a third company, Gemini 4 Hydrogen (Google), did the same. The inspectors here are those of the first grading. The results at the top of this page do not use these rulings.

| | Reported by | Mistake | Said to matter | The checker here | Gemini 4 Hydrogen |
|---:|:---|:---|:---|:---|:---|
| 1 | GPT-6.1 Terra | The winter-freight rule can falsely report no loads outside the heated bay when the same assignment also breaks an earlier check. The single-status formula hides the second violation. | yes | **confirmed**: Recalculated with BIS at door 39: Check says 53 FT WON'T FIT, while rule 4.4 reads outside the bay 0, OK. | **confirmed**: Moving BIS to door 39 shows '53 FT WON'T FIT' in Q15, so Rule Check C9:D9 still says 0 / OK. |
| 2 | An inspector of this study | The 4.4 line counts only load points whose Check text is "NOT HEATED". Column Q shows only the first failure it finds, so a PFF load point that also fails an earlier test is missed. The 4.4 line then says "Outside the bay: 0 / OK" when a winter load is outside the heated bay. It should count every PFF load point at an unheated door. The plan as issued is not affected, and the overall result still shows "1 TO FIX". | no | **confirmed**: Recalculated with BIL at door 39: 4.4 stays OK though door 39 is unheated. The overall result still shows 1 TO FIX. | **confirmed**: Moving BIL to door 39 triggers '53 FT WON'T FIT' in Q14, so Rule Check C9:D9 misses the unheated error and says OK. |
| 3 | Muse Ember | Map states the heated bay is doors 1-8 and 73-79. Drawing A-101 and the door master both put door 80 in the heated bay (73-80). The workbook's Doors sheet correctly shows door 80 as Heated=Yes, so the map text omits a heated door. Door 80 is reserved (compactor) and shown grey on the same map, so no door assignment is affected. | no | **confirmed**: Drawing A-101 and the door master put door 80 in the heated bay; the map label stops at 79. Door 80 is reserved, so harmless. | **confirmed**: A-101, door master, workbook Doors, and the map's shaded box put door 80 in the heated bay, but the label says 73-79. |
| 4 | An inspector of this study | The tab says each rule "Turns to FIX if a door change breaks a rule". The Check formula returns only the first fault it finds for a load point, so a winter load that also breaks an earlier test is not counted under rule 4.4. That line should also turn to FIX. The overall result still shows a fault, and the plan as issued is not affected. | no | **confirmed**: Recalculated with BIS at door 42: 4.3 goes to FIX but 4.4 stays OK, though door 42 is unheated. | **confirmed**: Moving BIS to door 42 shows '53 FT WON'T FIT' in Q15; Rule Check flags 4.3 FIX while 4.4 stays OK. |
| 5 | GPT-6.1 Terra | The live freight-coverage check can report ALL OK when a load point is missing and another is duplicated. It compares only total HU, not whether every destination resolves to exactly one load point. | yes | **confirmed**: Reproduced: overwriting MKT with RST leaves ALL OK while Mankato and Marshall show NO LOAD POINT. Needs an unlikely edit and an exact HU tie. | **confirmed**: Setting Load Points A38 to RST drops Mankato/Marshall in A to Z while counting Rochester twice, leaving Rule Check ALL OK. |
| 6 | GPT-6.1 Terra | The rule-by-rule results can say OK for a real violation when the same load point has an earlier-listed violation. The single Check cell reports only the first problem, but the winter and trailer summaries count those cells as if they listed every problem. | yes | **confirmed**: Same fault as 1, 2 and 4. Reproduced with Billings at door 39; the winter line wrongly stays OK. | **confirmed**: Moving BIL to door 39 shows '53 FT WON'T FIT' in Q14, so Rule Check flags 4.3 FIX but reports 4.4 OK. |

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Freight base: 9,691 completed (STAT C) bills of 9,928 rows, 25,630 HU over 20 nights = 1,281.5 HU a night, 876.7 from the P&D strip and 404.8 from the linehaul strip. 119 void and 118 headload rows are excluded.
   - The work **agrees**
2. Old plan (current doors, LP-2026-05 routing): 593,328 ft round trip a night (296,664 ft one way), 32.96 forklift hours at 300 ft/min.
   - The work **agrees**
3. Best new plan under ES-14: about 430,560 ft round trip a night (215,279 ft one way), 23.9 forklift hours. Found by testing every legal pair of strip locations with an assignment lower bound and solving the best ones exactly. A plan within about 3% of this (under 444,000 ft) is strong.
   - The work **agrees**
4. Saving at the best plan: about 162,800 ft and 9.0 forklift hours a night, 27%. Leaving both strips where they are and moving only the load points gets 245,526 ft one way, 27.3 hours, so moving the strips is worth about 3.4 hours of it.
   - The work **agrees**
5. Best strip locations: P&D strip at doors 13-18 and 63-68 (two facing runs of 6), linehaul strip at 30-33 and 48-51 (two facing runs of 4). Several nearby locations come within 0.2%.
   - The work **agrees**
6. Load points averaging 45 HU or more on the new load plan, which may not be neighbors: CHI 82.3, FAR 57.9, CTS 54.1, DSM 52.2, CTW 49.7, OMA 47.6, MKE 46.2. Next is MKC at 40.0.
   - The work **agrees**
7. Door count: 45 load points need 53 doors, strips need 20, 4 are reserved (24, 40, 57, 80), so 3 of 80 stay open (at least 2 required). FAR, GFK, BIS, MOT, DLH, RAP and BIL (8 doors) must be in 1-8 or 73-79. 53-foot loads and the linehaul strip must stay out of 35-46.
   - The work **agrees**
8. One best assignment, others tie or nearly tie: ABR 43, ALO 29, AUW 37, BIL 4, BIS 7, BJI 52, CHI 61-62, CID 9, CMH 10, CTE 34, CTN 47, CTS 45-46, CTW 35-36, DAL 69, DEN 20, DET 76, DLH 8, DSM 21-22, DVN 23, EAU 53, FAR 73-74, FSD 54, GFK 78, GRB 60, GRR 77, IND 19, INE 12, INS 72, INW 71, LNK 44, LSE 38, MAD 58, MEM 75, MKC 5-6, MKE 55-56, MKT 25, MOT 2, OMA 27-28, RAP 79, RFD 3, RST 26, STC 59, STL 70, SUX 1, TOL 11. Open: 39, 41, 42.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
