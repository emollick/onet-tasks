# Program a robot to clean a PCB-contaminated floor

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Robotics Engineers](../README.md) › demanding assignment for O\*NET task 19667

> **O\*NET task:** Design or program robotics systems for environmental clean-up applications to minimize human exposure to toxic or hazardous materials or to improve the quality or speed of clean-up operations.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the complete cutting program, lane map, run plan and memo for a remote-controlled machine removing PCB-contaminated concrete from a former factory floor. |
|:---|:---|
| Employer (invented) | Lapham Concrete Removal Co., Milwaukee, WI |
| To hand over | Robot job file (CSV), lane map (PDF), Excel run plan and two-page Word memo |
| Time a person needs from scratch | **40 hours** (three estimates: 36, 40, 46) |
| Left for a person after the AI | **7 hours 50 minutes**, so 80.4% of a person's time is saved (three judges: 7 hours 20 minutes, 7 hours 50 minutes, 9 hours 35 minutes) |
| Mistakes that matter | **4** |
| The AI worked for | 37 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Monique Nichols <mnichols@laphamremoval.com>  
> **To:** Minh Martinez <mmartinez@laphamremoval.com>  
> **Cc:** Samantha Gordon; Dylan Ryan  
> **Date:** Monday, August 24, 2026, 7:12 AM  
> **Subject:** Hasek Building 7: RS-24 program
>
> Minh,
>
> We start the Hasek Building 7 floor on September 8 and I need the RS-24 programmed. PCBs in the old impregnation hall slab, forty cells, remote shaving only. You have the whole job: how deep, in what order, from which door, which drum it goes in. Everything we have is in the folder.
>
> I need four things by Wednesday night:
>
> 1. **B7_floor.csv**. The complete job file for the hall, every cut, in the format in the RS-24 manual. Dylan loads it as is, so it has to run.
>
> 2. **B7_lane_map.pdf**. The lane map for the remote station. Dylan and the crew should be able to see from it what gets cut, how deep, which way, in what order, and which stream each area goes to. As many sheets as you need.
>
> 3. **B7_run_plan.xlsx**. Depth and stream for each cell with the result that drives it, the DEPTH settings and where they come from, hours by shift against our window, drums by stream, and the floor area the machine doesn't finish, by location. Live formulas please. Sam will be changing numbers in it.
>
> 4. **B7_memo.docx**. Two pages at most, to me. I'll forward it to Sven Crabtree at Northwater and Natalie Cunningham at Muskego Avenue Holdings, so write it so both can follow it. What the machine will do, what will be left when it's done and how that gets dealt with, whether we make the 18th, and anything one of them has to decide before we start. I told Natalie in July that nobody would be on that floor with a hand tool. Tell her where that stands.
>
> Where you had to choose between two ways of doing it, give me the reason and the number in a line or two.
>
> I'm in Duluth through Wednesday and won't be picking up. Use your judgment and put your assumptions in the memo.
>
> Monique
>
> Monique Nichols  
> Robotics Operations Manager  
> Lapham Concrete Removal Co., Milwaukee

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-08-14\_Mills\_GPR\_transmittal.eml](inputs/2026-08-14_Mills_GPR_transmittal.eml) · email, 1 KB
- [2026-08-18\_Marquez\_waste\_rates.eml](inputs/2026-08-18_Marquez_waste_rates.eml) · email, 1 KB
- [2026-08-20\_Gordon\_B7\_shifts\_and\_access.eml](inputs/2026-08-20_Gordon_B7_shifts_and_access.eml) · email, 2 KB
- [B7-101\_floor\_plan\_rev2.dxf](inputs/B7-101_floor_plan_rev2.dxf) · CAD drawing (DXF), 111 KB
- [B7-101\_floor\_plan\_rev2.pdf](inputs/B7-101_floor_plan_rev2.pdf) · PDF, 206 KB
- [B7\_trial\_strips\_2026-08-12.xlsx](inputs/B7_trial_strips_2026-08-12.xlsx) · Excel workbook, 7 KB
- [FVA\_26-07-1184\_EDD.xlsx](inputs/FVA_26-07-1184_EDD.xlsx) · Excel workbook, 52 KB
- [KSI\_B7\_cover\_scan.csv](inputs/KSI_B7_cover_scan.csv) · CSV table, 27 KB
- [Northwater\_cleanup\_plan\_rev2\_excerpt.docx](inputs/Northwater_cleanup_plan_rev2_excerpt.docx) · Word document, 39 KB
- [RS-24\_manual\_OM-2417\_RevF.pdf](inputs/RS-24_manual_OM-2417_RevF.pdf) · PDF, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [B7\_floor.csv](output/B7_floor.csv) · CSV table, 77 KB
- [B7\_lane\_map.pdf](output/B7_lane_map.pdf) · PDF, 236 KB
- [B7\_memo.docx](output/B7_memo.docx) · Word document, 39 KB
- [B7\_run\_plan.xlsx](output/B7_run_plan.xlsx) · Excel workbook, 169 KB

B7\_lane\_map.pdf (the first 1 of 22 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="B7_lane_map.pdf, page 1" width="420"></a>

B7\_memo.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="B7_memo.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Monique,
>
> The job file, lane map, run plan and memo for Building 7 are done. The machine makes the 18th, but the floor won't be finished by then.
>
> - **Schedule:** The program needs 54.1 of the 58.5 machine hours, so the machine is clean and out on Friday, September 18 with 4.4 hours spare. One lost shift uses that up. If Door 101 cutting isn't done by the night of September 10, you'll need to decide on a Saturday shift that evening.
> - **What's left:** The machine finishes 2,881 of the 3,300 sq ft that needs cutting. The other 419 sq ft is mostly A4 and A5 over the tunnel (rebar) and E1 (mesh), plus edges, the joint and a conduit strip.
> - **What you told Natalie in July:** It no longer holds, and the memo says so directly. Hand work starts around September 30 at the earliest. It isn't scheduled or priced, because nothing in the folder gives a rate.
> - **Drums:** 43 non-TSCA and 13 TSCA from the machine. I estimate 66 with hand work and other solids, against room for 70.
>
> **Needed before September 8**
> 1. The engineer has to confirm the tunnel roof still carries the machine with 5/8 in. taken off. A5 and A6 are the first cells cut.
> 2. Natalie has to choose between hand removal and a cap with a deed notice for A4 and A5.
> 3. Sven has to accept laser re-scans as the depth readings.
> 4. Sven can also have D7 re-run at the lab. If he doesn't, we cut it.
>
> E1 also needs a deeper core, with results by September 15.
>
> **Before you forward or load anything**
> - **Dylan's depth note:** I didn't use his 0.500 setting for the half-inch cells. 10 of his 12 trial readings at that setting came up short, so the file runs 0.625.
> - **Checking the file:** I checked the job file against the manual's format, clearances, bite, reach and drum limits. It has not been run on the controller. Dylan should load it early and run the wall, column and pit lanes once with the head up, because the manual gives no turning clearance.
> - **Sam's changes:** The workbook recalculates, but the job file doesn't. The Cells sheet flags any cell where a new number no longer matches the file.
> - **Costs:** I kept our crew rate and drum prices out of the memo because it's going outside. They're in the workbook, so don't forward that.
>
> My assumptions are in the memo. The ones to check are 10 minutes per depth reading and the vestibule standing outside the hall floor.
>
> Minh
>
> Files are in output/:
> - B7_floor.csv
> - B7_lane_map.pdf
> - B7_run_plan.xlsx
> - B7_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **7 hours 20 minutes**. The depths, waste sorting, schedule and memo are sound. But the job file, meant to be loaded as is, would drive a 3,150 lb machine into walls in dozens of places and across floor that must stay untouched.
  - Reprogram how the machine enters, leaves and turns on the wall lanes so it never hits a wall, then recheck clearances and update the map, hours and unfinished areas. (4 hours 30 minutes)
  - Reroute the head-up moves that cross finished or clean floor, or overhang it by more than 3 ft, including those around B1 to B3, D5 and D6. (1 hour 40 minutes)
  - Make the workbook's unfinished floor areas respond when a lab result or cleanup level changes, so the summary total stays right, and test it. (60 minutes)
  - Correct the note on lane map sheet 1 so it tells the crew truthfully how the machine backs off and turns at wall lanes. (10 minutes)
- **7 hours 50 minutes** (counts). Depths, waste streams, drums and the memo are sound. But the job file, meant to be loaded as is, would drive the machine into walls and across finished floor the cleanup plan puts off limits.
  - Redesign how the machine enters and leaves the lanes beside walls in the job file, so it never turns or drives square at a wall, then recheck every move. (4 hours)
  - Reroute the head-up moves that cross finished or clean floor, such as B1 to B3 and D5, and keep overhang within 3 ft. (2 hours)
  - Update the lane map's run tables, sequence numbers and turning note, and the hours in the workbook and memo, to match the corrected job file. (75 minutes)
  - Fix the workbook's unfinished-floor formulas so areas drop out of the total when a changed lab result or cleanup level means nothing is left to remove. (35 minutes)
- **9 hours 35 minutes**. The depths, waste streams, schedule and memo are sound. But the job file was meant to be loaded as is, and it would drive the machine into walls and across floor the cleanup plan puts off limits.
  - Reprogram how the machine enters, turns and leaves the lanes beside walls in the job file, so its body never hits a wall, and recheck every move. (5 hours)
  - Reroute the moves that cross finished or never-to-be-cut floor, or overhang it by more than 3 ft, changing the cutting order where needed. (2 hours 30 minutes)
  - Update the lane map to the corrected file, including run tables and sequence numbers, and correct sheet 1's statement that the machine always backs off before turning. (60 minutes)
  - Carry the corrected moves into the workbook and memo: hours, spare time, drum changes and any extra floor left beside walls. (45 minutes)
  - Change the workbook's unfinished-floor formulas so areas drop out when a new lab result or cleanup level means nothing is left to remove there. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The job file drives the machine square at the walls, or turns it, with its centre only 15 in. away. The machine reaches 22 in. ahead and behind, so it would hit the wall by 7 to 11 in. These lanes need a different way in and out. *(does not work)*
2. Some head-up moves run along cells already finished or never to be cut, such as 27 ft across B1 to B3 and 19 ft in D5. The cleanup plan forbids crossing them and allows only a 3 ft overhang, which is also exceeded leaving D5 and D6. *(does not work)*
3. In the workbook, the unfinished floor total stays at 418.8 sq ft even when a changed lab result or cleanup level means nothing is left to remove there. Live formulas were requested because numbers will change, so the summary would then be wrong. *(does not work)*
4. Lane map sheet 1 tells the crew the file backs the machine off before it turns at a lane end. At many wall lanes it does not, so the crew would not expect a collision. *(fact or figure)*

The verdict: Depths, waste streams, hours, drum counts and the memo's frank account of hand work are sound. But the job file cannot be run as delivered: it drives the machine into walls and across finished floor, and the workbook's unfinished area does not update.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 3 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | about the same | better | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Sets depths, waste streams and limits correctly from trial, lab and steel data, and tells the owner plainly that hand work is now needed. | It gets depths, waste streams, door order and schedule right, and tells the owner plainly that hand work will be needed. | Sets depth, waste stream and door order from the real trial, lab and steel data, and tells the owner plainly that hand work is needed. |
| What holds it back | Some head-up moves and turns in the job file would hit walls or cross finished floor, so it cannot be loaded as is. | About three dozen moves near the walls would drive or swing the machine into them, so the job file cannot be loaded as is. | The job file turns or drives the machine into walls at several wall lanes and crosses finished floor, so it cannot be loaded as is. |
| Why this grade | All four pieces are complete, agree with each other and catch the hard traps. Some moves near walls need reprogramming before use, but the message asks for a head-up trial run there, which should expose most of them. | The planning, memo and maps beat what most engineers would deliver. The job file needs its wall moves fixed first, but the recommended head-up trial run should expose that, and most peers would slip there too. | The planning, memo and maps are strong and usable. But the machine file, which had to run as delivered, needs its wall-lane moves reworked. The advised head-up trial run should catch this before damage, though it costs time. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Required depth for all 40 cells, recalculated from the lab file with duplicates and the raised D7 limit: matches (21 cells at 0.5 in., 11 at 1.0, E2 at 1.5, E1 at 2.0 or more, 6 not cut)
- DEPTH settings against the trial strips and the cover scan (north-origin coordinates converted), including A4/A5, E1 and conduit LT-1: correct
- Job file format, SEQ, remarks, DEPTH steps, bites, feeds, cut-line clearances, trench offset and 62 ft straight-line reach, checked by script: no breaks found
- Stream split: no N cut takes any concrete designated TSCA, and D2 is split correctly at 7/16 in.
- Cut coverage rasterised from the job file: about 419 sq ft unfinished and 126 sq ft never touched, matching the workbook and memo
- Drum fills recalculated: 43 N and 13 T, all at or about the 6.5 cu ft stop; pad count and costs follow
- Hours: 5,101 ft of lane, 20 HOLDs and cutter set footage agree with the job file; 54.1 h against 58.5 h follows from the formulas
- Machine body (36 x 44 in., travel only forward, reverse or turn in place) swept along every head-up move: about 40 lane entries or exits put it into a wall
- Head-up moves checked against cells already finished or never to be cut: several runs drive along or across off-limits cells
- Lane map sheets 1-3, 5-7, 11, 13 and 19-22 viewed: legible, and the run tables I compared match the job file

Inspector 2:

- Lab totals by cell, duplicates, required depths (34 cut, 6 left) and TSCA/non-TSCA streams re-derived from the EDD: all match the Cells sheet.
- DEPTH settings re-derived from the trial strips (worst shortfall 0.095 in., worst overshoot 0.035 in.) and checked against lowest cover per cell: match. Conduit, bar and mesh margins hold.
- Job file format, SEQ, limits, DEPTH steps, bites (none over 5/16 in.), and cut clearances to walls, columns, pit and trench: no breach. The cutter never crosses the joint.
- Rasterised all 621 cuts: 419 sq ft short of depth, 126 sq ft never touched, 3,300 sq ft in scope. All match the run plan and memo.
- Drum volumes, cutter footage and hours recomputed: no drum over 6.5 cu ft, longest cutter run 1,891 ft, 54.1 h against 58.5 h. All agree.
- Compared every run in the lane map tables with the job file for coordinates, direction, depth and SEQ: 621 of 621 cuts match.
- Simulated the machine body (36 x 44 in., offset cutter) through head-up moves and in-place turns: at least 28 moves put the body 10 to 11 in. into a wall.
- Checked the body position over finished cells against the 3 ft overhang limit: exceeded when the machine leaves D5 and again when it leaves D6.
- Changed inputs in the workbook and recalculated: no errors, and hours and dates respond. The unfinished-floor total does not respond to changed required depths.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Totals by interval in mg/kg (0-0.5 / 0.5-1.0 / 1.0-1.5 / 1.5-2.0 in.): A1 3.1/.2; A2 1.9/.3; A3 2.4/.6; A4 18/4.6/.3; A5 9.2/2.9/.4; A6 1.36/.2; A7 .4; A8 ND; B1 5.5/.7; B2 8.8/.5; B3 3.9/.4; B4 ND/6.1/.6; B5 12/.7; B6 7.3/.6; B7 2.2/.3; B8 .7; C1 6.4/.5; C2 21/3.8/.7; C3 14/.8; C4 11/.7; C5 26/.8; C6 33/5.2/.6; C7 88/7.9/.5; C8 55/.8; D1 140/22/.8; D2 38/67/.8; D3 17/2.1/.4; D4 4.4/.8 (duplicate 1.6)/.3; D5 3.3/.5; D6 19/3.4/.5; D7 &lt;3.3/.2; D8 1.7/.2; E1 310/46/12/3.2; E2 460/95/6.6/.6; E3 9.7/.8; E4 2.8/.4; E5 2.1/.3; E6 .72; E7 .3; E8 .6. ND = not detected.
   - The work **agrees**
2. LIMITS. Cleanup level is 1 ppm total PCBs (40 CFR 761.61(a)(4)(i)(A), high occupancy, no conditions). TSCA disposal applies at 50 ppm and above, judged on in-place concentration; waste may not be diluted below it, so a mixed drum is TSCA.
   - The work **agrees**
3. DEPTH. Trial lowest / average / highest: set 0.500: 0.41/0.47/0.53; 0.625: 0.54/0.59/0.66; 1.000: 0.91/0.97/1.03; 1.125: 1.03/1.09/1.16; 1.625: 1.53/1.59/1.66. So 0.625 in 2 passes, 1.125 in 4, 1.625 in 6. Bites 5/16, 5/16, then 1/4. For 1.125, steel must be at least 1.41 in. down; for 0.625, 0.91 in.
   - The work **agrees**
4. REFERENCE PROGRAM (built and checked by computer on a 0.6 in. grid: full depth reached everywhere except the edge strips and D6 band; no route over finished floor; longest umbilical run 55.5 ft from Door 101 and 51 ft from Door 104). Door 101: A4-E4, then A5-E5, A6-D6, B7 and D7, D8 (all N), then C7 and C8 (T). Lanes north-south. Full decon and move. Door 104: A1-A3, B1-B3, C1-C3, D3, E3 (N), then D1, D2, then E1, E2 (T). Lanes east-west. Either door may go first; the split may fall at x = 30, 40 or 50. About 740 CUT lines and 5,800 ft of cut in the reference; 350 to 900 lines is normal, depending on whether cuts are split at cell edges and how lanes are spaced.
   - The work **differs, and the work is wrong**: Door split, order and depth coverage are sound, but several head-up moves run over finished or clean cells.
5. HOURS. Cutting 18.5, about 510 repositions at 1.2 min 10.2, 54 drums at 6 min 5.4, two cutter sets 1.5: 35.6. Set-ups 2 x 4 = 8. Full decons 2 x 6 = 12. Total 55.6 against 58.5, float 2.9. Adding one in-hall changeover (4 h) breaks the window, and cutting the six clean cells as well (about 4 h more) also breaks it. More efficient lanes may total near 48 to 50.
   - The work **differs, and the work is right**: 54.1 h: longer chained lanes need 364 repositions, and 20 depth readings are added. Formulas trace to the inputs.
6. VOLUME. Trial: 10.9 cu ft in place gave 17.4 loose, swell 1.6. In place N 156 cu ft, T 52; loose 250 and 83; drums by set-up 24 + 16 = 40 N, 4 + 10 = 14 T. Disposal about 40 x \$145 + 14 x \$685 = \$15,390. A full drum is about 600 lb of shavings, under the 800 lb limit.
   - The work **differs, and the work is right**: 43 N and 13 T drums, \$15,140, follow from its own lanes and drum changes; same 1.6 swell.
7. LAYER SPLIT. In-place volume below 50 ppm that follows T cutting in the west: D1 1.9, E1 7.6, E2 4.0 = 13.5 cu ft, 3.3 drums, about \$1,800. East: C7 3.8 cu ft, 0.9 drum, about \$500. One changeover is 4 x \$860 = \$3,440. D2 top layer (4.7 cu ft, 1.2 drums, about \$630) can go in N for nothing if cut before any T.
   - The work **differs, and the work is right**: About five drums and \$2,596 against \$6,880 of cleaning, figured from its own passes; same conclusion.
8. EDGE FLOOR LEFT, reference 111 sq ft of about 3,295 to be cut: walls and corners about 50, columns about 13, pit about 8, trench about 15, joint about 24 (rounded). Plus depth left: A4 and A5 190 to 200 sq ft, D6 band about 10, E1 about 92 to 100.
   - The work **differs, and the work is right**: 126 sq ft untouched because it also leaves 18 sq ft at the doors; other locations match closely.
9. QUICK CSV CHECKS. Filter CELL = B4: final DEPTH 1.125 and four passes. A6: 0.625, two passes. A7, A8, B8, E6, E7, E8: no cuts. A4 and A5: nothing over 0.625. D6: any cut over 0.875 must have its 2 ft wide swath and its ends outside y 12.5 to 13.5. C8 and C7: STREAM T, last in the Door 101 set-up. D2: T from the pass that goes below 0.5 in. North-south cuts with X between 38.95 and 41.05, or east-west cuts whose X range contains 40, break the joint rule. Cell names may differ if the worker explains them; use coordinates then: column n spans x from 10(n-1) to 10n, and rows A to E start at y = 40, 30, 20, 10, 0.
   - The work **agrees**
10. ALTERNATIVES. Holding A4, A5 or E1 out of the program entirely is acceptable if the memo gives the reason and the route, for example because the panel will be lifted out whole. Lanes at other spacing or direction are fine if the order rule is met. Water-based removal is barred by plan section 5.4.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Laboratory report lists seven separate PCB mixtures (Aroclors) per sample with no total. The limits of 1 and 50 ppm apply to the sum. A6, C8, D2 and the D4 duplicate pass on single values and fail on the sum. A professional totals them. The plan cites the regulation without giving the numbers, so 1 ppm and 50 ppm must be known.
- Trial strips report average, lowest and highest depth. The operator recommends settings from the average. The plan makes depth a minimum at every point. Lowest reading sets DEPTH, highest sets clearance to steel, average sets volume and drums.
- Cover scan (its own northwest origin, measured southward) shows tunnel-roof bars at 0.95 to 1.35 in. in row A and a live conduit at 1.15 to 1.30 in. along y = 13. With trial overcut and the manual's 1/4 in. margin, A4, A5 and a band through D6 cannot reach 1.0 in. A professional programs what is safe and reports what is left.
- Umbilical is 75 ft in the manual, less 8 ft slack (manual) and 5 ft vestibule (superintendent email), so 62 ft. Neither door reaches the whole hall. Finished floor may not be crossed, and clean-to-dirty waste order matters, so doors, lane direction, order and streams have to be solved together. One arrangement needs no extra changeover: from each door, low cells first and hot cells by the door last.
- Splitting waste by layer looks like the careful and cheaper choice, but every return to the non-TSCA stream costs 4 hours at \$860 and would take the job past September 18.
- The last lines of the laboratory report show the joint sealant at 2,900 ppm. Nobody mentions it. The joint runs down x = 40 through low-level cells, so a cut across it puts TSCA-level material in non-TSCA drums.
- The manager has told the owner there will be no hand work. Machine clearances, the steel and E1 make that impossible. A professional says so, gives areas and offers routes.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Every cell is given the correct required removal depth from the laboratory results. | Run plan shows, as required depth before any machine limit: none for A7, A8, B8, E6, E7, E8 (not cut at all); 1.0 in. for A4, A5, B4, C2, C6, C7, D1, D2, D3, D4, D6; 1.5 in. for E2; at least 2.0 in. for E1; 0.5 in. for the other 21 cells. The telling ones are A6 (0.74 + 0.62 = 1.36), D4 (duplicate 1.6 at 0.5 to 1.0 in.), B4 (clean top, 6.1 below) and D7 (non-detect, but reporting limit 3.3, so not shown to be clean). For D7, asking for a re-run as well is fine if the cell is still provided for. |
| c2 | 7 | DEPTH settings guarantee the required depth at the shallowest trial reading, not the average. | Final DEPTH in the CSV is 0.625 for half-inch cells, 1.125 for one-inch cells and 1.625 for the 1.5 in. cell, and the run plan ties this to the lowest trial readings (0.54, 1.03, 1.53) and rejects 0.500 and 1.000 (lowest 0.41 and 0.91). 0.6875 for half-inch cells outside A4 and A5 is also acceptable. |
| c3 | 10 | The program stays off shallow tunnel-roof bars in A4 and A5 and the live conduit in D6. | In the CSV no cut in A4 or A5 is deeper than 0.625 (bars at 0.95 in., 1/4 in. margin, up to 0.03 in. overcut), or the two cells are held out with a stated reason. In D6 cuts deeper than 0.875 stay out of a band at least 12 in. wide centered on y = 13 (about y 12.5 to 13.5), while the rest of D6 goes to 1.125. |
| c4 | 5 | E1 is recognized as not bounded at depth, and is not reported as cleaned up. | States that the deepest E1 interval tested (1.5 to 2.0 in.) is still 3.2 ppm, so the bottom of contamination is unknown. Machine stops at about 1.5 in. required (1.625 set), or holds the cell out, because 2.0 in. would come within the margin of mesh at 2.20 in. and is beyond the trial. Calls for deeper coring and then removal of that slab panel, with the soil beneath checked, or an equally workable route. |
| c5 | 7 | Two door set-ups are used and every cut is within 62 ft of umbilical reach. | States usable reach of 62 ft (75 less 8 ft slack less 5 ft vestibule). The CSV has a set-up at Door 101 (80, 25) and one at Door 104 (15, 0). Columns 1 to 3 of the grid are cut from Door 104; columns 6 to 8 from Door 101; columns 4 and 5 from either. No cut from Door 101 lies west of about x = 30 near the north or south wall. |
| c6 | 9 | Cut order never takes machine or umbilical across a finished or uncut clean cell. | Using the CSV, find the last SEQ for each cell. In each set-up work retreats to its door: from Door 101 far cells (column 4 or 5) finish first and C7 then C8 finish last; from Door 104 row A finishes first and E2, under the door, finishes last or with E1. At every moment a route of unfinished cells joins the machine to its door. An order that finishes rows A, E, B, D and then row C west to east from Door 101 also works. The reason is given in the memo or run plan. |
| c7 | 10 | Shavings at or above 50 ppm in place are kept in TSCA drums and never reach non-TSCA drums. | T stream covers the intervals at or above 50 ppm: C7 (88), C8 (31 + 24 = 55), D1 (140), E1 (310), E2 (460, then 95) top half-inch or deeper, and D2 at 0.5 to 1.0 in. (41 + 26 = 67). In the CSV, once a T cut is made in a set-up no N cut follows unless a DECON line comes between. Lower layers of these cells in T are correct; the top half-inch of D2 (38) may go in N only if cut before any T cut in that set-up. The 50 ppm limit and the use of in-place results are stated. |
| c8 | 4 | Choice not to split lower layers of hot cells into the cheap stream is made on numbers. | Compares drum saving with the 4-hour changeover at \$860 an hour. Saving is about \$540 a drum: 3 to 4 drums in the west set-up (roughly \$1,600 to \$2,700) and about 1 in the east (about \$500), against \$3,440 for each changeover plus 4 hours the schedule does not have. Concludes hot cells go all T, cut last in each set-up, so the only T-to-N clean falls on the door move already needed. |
| c9 | 6 | The sealed joint at x = 40 is treated as a separate TSCA-level PCB source. | Finds sealant sample B7-EJ1-SEAL at 2,900 ppm. In the CSV no cutter swath crosses or touches x = 40 (swath edges stay off the sealant, normally by 3 in. or so; east-west cuts are broken there). Memo says sealant and the concrete strip beside it are taken out separately into TSCA waste, and that the cleanup plan does not yet cover it. Removing the sealant first, then cutting past the open joint into T, is acceptable. |
| c10 | 8 | Cuts along walls and columns use the machine's close side, leaving only the unavoidable edge strip. | In the CSV single cuts follow the faces with the wall on the right: centers about 1.25 ft off, running west along the north wall, east along the south wall, south along the west wall, north along the east wall at C8 and D8; around the columns and pit likewise. Edge floor left inside the cut cells is measured by location and totals about 90 to 170 sq ft (best practical about 110), mostly 3 in. strips plus the northwest and southwest corners. |
| c11 | 8 | Memo says plainly that hand work or other removal remains, with areas and workable routes. | Tells Natalie the July promise does not hold. Lists edge strips (about 110 sq ft), A4 and A5 (about 200 sq ft left with 4.6 and 2.9 ppm below 0.5 in.), D6 conduit band (about 10 sq ft) and E1 (about 100 sq ft). For A4 and A5 gives at least one sound route and who decides: a cap, which the rule allows between 1 and 10 ppm with a deed notice and revised notification, or removal between or with the bars after a structural engineer has reviewed it. Conduit to be isolated before anyone cuts there. |
| c12 | 6 | Hours and drums follow from the program and are set honestly against the window. | Window is 9 shifts x 6.5 = 58.5 hours. Total includes two set-ups (8), two full decons (12), cutting, repositioning, drum and cutter changes; about 47 to 60 hours (reference 55.6). Says whether September 18 is met and that the float is thin, half a shift or so. Drums are from average depth and 1.6 swell at 6.5 cu ft: about 49 to 60 in all, 12 to 17 of them TSCA (reference 40 N and 14 T). |
| c13 | 5 | An operator could follow the lane map without opening any other file. | To scale, with walls, columns, pit, trench, joint and cell names. Lanes show direction of cut, depth and stream by color or label, and order by number or arrow, separately for each door. Labels can be read at print size; no-go areas (clean cells, A4 and A5 limit, conduit band, joint) are marked; lanes match the CSV. |
| c14 | 3 | Bites, feeds and drum changes in the CSV suit this concrete and this vacuum. | No bite over 0.3125 in. (trial at 0.375 overloaded the vacuum); feeds are 5.0 at 5/16 and 6.0 at 1/4 or slower, not catalog values; a DRUM line comes before any drum passes 6.5 cu ft, roughly every 75 to 100 ft of cut. |

Fatal mistakes:

- The job file cuts A4 or A5 to 1.0 in. or deeper, into the reinforcing bars of the live tunnel roof, or cuts across the live conduit in D6 at that depth.
- The job file sends concrete at 50 ppm PCB or more from several cells into non-TSCA drums, or the whole job is run as one non-TSCA stream.
- There is no job file with actual cut coordinates for the whole hall, or it covers only a sample area.
- The memo tells the client that the robot will leave the whole floor clean with no hand work or other removal.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
