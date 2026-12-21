# Design the sauce plant's distribution center

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Logistics Engineers](../README.md) › demanding assignment for O\*NET task 15865

> **O\*NET task:** Design plant distribution centers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn an empty building beside a hot sauce plant into a working distribution center, with drawings, a rack schedule and parts list, and a letter to the client. |
|:---|:---|
| Employer (invented) | Eastside Rack & Dock, Los Angeles, CA |
| To hand over | PDF drawing set, DXF floor plan, Excel workbook and two-page Word letter |
| Time a person needs from scratch | **42 hours** (three estimates: 32, 42, 42) |
| Left for a person after the AI | **4 hours 45 minutes**, so 88.7% of a person's time is saved (three judges: 4 hours, 4 hours 45 minutes, 5 hours 15 minutes) |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 28 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#erd-jobs** · Mon Jan 12, 2026
>
> **Judy Luna** 8:07 AM  
> morning! ok so Casa Perdida, the hot sauce people on Harriet Spur. they leased the empty building next to their plant and it's going to be their distribution center. Astrid sent her list Friday and it's a lot 😅 can you take this one? I want the actual design, not a sketch
>
> **Judy Luna** 8:09 AM  
> everything I have is in the folder. her email, pallet list, dock log, Sanjay's measurements, the sprinkler report, the lease page about racks, Yolanda's truck sheets, Winona's yard count
>
> **Sanjay Petrov** 8:15 AM  
> existing plan is in there as dxf and pdf. inches, 0,0 is the inside southwest corner. please build on top of mine so I can lay it out on the floor from your numbers
>
> **Judy Luna** 8:21 AM  
> what I need back:
>
> 1. drawing set, one PDF. floor plan with everything on it and dimensioned, rack elevations for each kind of bay, plus whatever other sheet you need so a person can see where things go and how pallets move
> 2. the plan as a DXF, Sanjay wants that one
> 3. one Excel file. rack schedule row by row, which pallets live where (by type is fine, not every SKU), and a parts list against Winona's count so I know what we have and what I'm buying. use our yard stuff first pls
> 4. a letter to Astrid, Word, two pages tops. what she's getting, what she asked for that she isn't getting and why, and what has to happen before we can start bolting things down
>
> **Judy Luna** 8:22 AM  
> no prices, I'll do those after
>
> **Sanjay Petrov** 8:26 AM  
> also I will be the one standing there when the first truck comes down the aisle so make it real
>
> **Judy Luna** 8:31 AM  
> ha yes. oh and it goes to Astrid, then the landlord, then our engineer for the permit. so nobody is around to fill in gaps for you, if you have to pick something just pick it and write down what you picked. she said pallets first if it won't all fit, so start there
>
> **Judy Luna** 8:32 AM  
> Wednesday end of day would be amazing. thank you!! ☕

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-01-09\_cruz\_what\_we\_need.eml](inputs/2026-01-09_cruz_what_we_need.eml) · email, 3 KB
- [casa\_perdida\_pallet\_master.xlsx](inputs/casa_perdida_pallet_master.xlsx) · Excel workbook, 15 KB
- [harborline\_dock\_log\_nov\_2025.csv](inputs/harborline_dock_log_nov_2025.csv) · CSV table, 10 KB
- [harriet\_spur\_existing\_plan.dxf](inputs/harriet_spur_existing_plan.dxf) · CAD drawing (DXF), 120 KB
- [harriet\_spur\_existing\_plan.pdf](inputs/harriet_spur_existing_plan.pdf) · PDF, 10 KB
- [lease\_exhibit\_F\_rack\_rider.pdf](inputs/lease_exhibit_F_rack_rider.pdf) · PDF, 3 KB
- [puente\_lift\_truck\_data.pdf](inputs/puente_lift_truck_data.pdf) · PDF, 3 KB
- [site\_walk\_notes\_2026-01-07.docx](inputs/site_walk_notes_2026-01-07.docx) · Word document, 37 KB
- [sprinkler\_report\_LFP-25-1184.pdf](inputs/sprinkler_report_LFP-25-1184.pdf) · PDF, 5 KB
- [yard\_count\_2026-01-09.xlsx](inputs/yard_count_2026-01-09.xlsx) · Excel workbook, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ERD-2602\_Casa\_Perdida\_Drawing\_Set.pdf](output/ERD-2602_Casa_Perdida_Drawing_Set.pdf) · PDF, 153 KB
- [ERD-2602\_Casa\_Perdida\_Plan.dxf](output/ERD-2602_Casa_Perdida_Plan.dxf) · CAD drawing (DXF), 502 KB
- [ERD-2602\_Letter\_Astrid\_Cruz.docx](output/ERD-2602_Letter_Astrid_Cruz.docx) · Word document, 39 KB
- [ERD-2602\_Rack\_Schedule\_and\_Parts.xlsx](output/ERD-2602_Rack_Schedule_and_Parts.xlsx) · Excel workbook, 68 KB

ERD-2602\_Casa\_Perdida\_Plan.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="ERD-2602_Casa_Perdida_Plan.dxf, page 1" width="300"></a>

ERD-2602\_Casa\_Perdida\_Drawing\_Set.pdf (the first 1 of 9 pages):

<a href="preview/2.webp"><img src="preview/2.webp" alt="ERD-2602_Casa_Perdida_Drawing_Set.pdf, page 1" width="420"></a>

ERD-2602\_Letter\_Astrid\_Cruz.docx:

<a href="preview/3.webp"><img src="preview/3.webp" alt="ERD-2602_Letter_Astrid_Cruz.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Judy, I've finished the drawing set (nine sheets), the DXF, the Excel file and the letter to Astrid, which runs just under two pages. All the rack pallets fit: 1,648 spots against the 1,606 she needs, which is peak day plus 10%, QA hold included. That still depends on the engineer and the Fire Department.
>
> **What changed from her list** (the letter explains each one)
> - **Trucks:** she needs the two reach trucks as well as her own. Her two alone get roughly 1,150 pallets in. The quote runs out February 22.
> - **Shipping lanes:** four lanes of 25, not six of 26. The dock log never shows more than four doors busy, and the biggest outbound load was 21 pallets.
> - **Empty pallets:** they go in the fenced yard.
> - **Chemicals:** the acid sits across the building from the bleach, because the two make chlorine gas if they mix.
>
> **Settle these before you order or promise dates**
> 1. **Vinegar:** it's 30% acid, and 22 totes may count as hazardous under the fire code. If so, most of it can't stay. I worked from memory of the code, so the engineer has to confirm.
> 2. **Earthquake design:** most rows run at 96% of the frame rating on Winona's count, before any earthquake load. If the engineer lowers that, the layout and the buy list both change.
> 3. **Glass:** the 5 oz and 12 oz pallets are 102 in tall, the 16 oz are 100 in, and the plant door opening is 100 in. I drew the glass going out the grade door and around. Astrid needs to confirm that works.
> 4. **Code year:** the lease names the 2022 codes, but permits filed now fall under the 2025 ones. It's noted on the first sheet.
>
> **Buying new**
>
> | Item | Count |
> |---|---|
> | 144 in beams | 80 |
> | 96 in beams | 14 |
> | 26 in row spacers | 105 |
> | 3,000 lb wire decks | 136 |
>
> Small items are on the parts list. All 173 frames come from the yard, with one spare 240 in frame and three spare decks. The anchor count is a placeholder until the engineer picks one.
>
> **Sanjay:** your plan is untouched, and my layers start with R-. Every frame has a point at its southwest corner, and sheet R-2 lists the coordinates. Every column sits in a gap between back-to-back rows with 7 in clear each side. Check those first.
>
> What I picked where the folder was silent is listed on sheet R-0. "Prepared by" and "Checked by" are blank for you. The letter is in your name, so read it before it goes. It tells Astrid not to give notice at Harborline yet, and that you can't promise the end of April.
>
> Files are in output/:
> - ERD-2602_Casa_Perdida_Drawing_Set.pdf
> - ERD-2602_Casa_Perdida_Plan.dxf
> - ERD-2602_Rack_Schedule_and_Parts.xlsx
> - ERD-2602_Letter_Astrid_Cruz.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **4 hours**. The rack layout, parts list and permit warnings are solid. But the client is told four shipping lanes and two reach trucks will cope on busy days, and the work's own figures show they won't.
  - Rework the shipping lanes so up to six loads can wait at once, then correct the floor plan, floor-marking coordinates, other sheets, DXF, and the letter's explanation. (2 hours 30 minutes)
  - Add the trips taking ingredients and packaging back to the plant, recalculate the reach-truck workload, and tell the client how peak days will be covered. (60 minutes)
  - Correct the plant drop-zone instructions: reach trucks can pick up only from the south end, so decide how drivers should handle the last-in, first-out order. (25 minutes)
  - Change the workbook's allergen label for row R18, bay 5, level 3 from sesame to peanut paste, matching the drawings. (5 minutes)
- **4 hours 45 minutes** (counts). The rack layout, parts count and clearances are sound and can be kept. But the shipping area is too small for the client's busy mornings, and the truck plan omits daily work and has an unworkable pickup.
  - Redo the shipping lanes so up to six waiting loads each have space, then correct the plan, CAD file, detail sheets and the explanation in the client letter. (2 hours 30 minutes)
  - Add the route for ingredients and packaging going back to the plant, recount the reach trucks' daily work, and tell the client if two trucks are not enough. (75 minutes)
  - Rework the drop-off spots by the plant door so reach trucks pick pallets up the right way round and the first one in is not trapped. (45 minutes)
  - Correct the workbook label that puts sesame-only stock under peanut paste in allergen row bay 5, so it matches the drawings. (5 minutes)
  - Correct the letter and summary notes that call Line 2 the tightest type, since several other types have no spare spaces or only one. (10 minutes)
- **5 hours 15 minutes**. The rack layout, parts list and letter are sound and honest about open questions. But the shipping lanes, truck workload and plant drop-off would not work as described on busy days, and the client would commit on that basis.
  - Rework the shipping lanes so up to six staged loads each have a place, then correct the plan, coordinates, CAD file, flow sheet and the letter's explanation. (3 hours)
  - Add the daily return of ingredients and packaging to the plant, recalculate the reach-truck workload, and tell the client if two trucks cannot cope on peak days. (1 hour 30 minutes)
  - Correct the plant drop zone so reach trucks can lift pallets the right way round, by changing the layout or the pick-up instruction wherever it is shown. (40 minutes)
  - Change the workbook's bay types tab so level 3 of allergen row bay 5 reads peanut paste, matching the drawings. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The work says four shipping lanes are enough because only four doors were ever busy. Pallets are staged before trucks arrive, so by its own 45-minute rule up to six loads need lanes at once, and no two of those fit in one. *(reasoning or advice)*
2. The pallet flow sheet never shows ingredients and packaging going from the racks back to the plant, roughly 56 pallets a day. The reach-truck workload leaves them out too, so two trucks already rated 'no spare' would be overloaded on peak days. *(missing)*
3. The flow sheet tells reach trucks to pick plant pallets from the aisle side. That picks them up sideways, too wide for the rack slots. Only the south end works, so the first pallet set down is the last one out. *(does not work)*
4. The letter tells the client Line 2 squeeze bottles are the tightest type, with three spare spaces. The workbook shows none spare for mole and macha, sesame seed, and light packaging, and one each for quality hold and vinegar. *(fact or figure)*

Slips that would do no harm:

1. The workbook's 'Bay types' tab labels level 3 of allergen row bay 5 'Sesame only', under peanut paste, which breaks the design's own allergen rule. The drawings and the 'Bays' tab correctly show peanut paste on both levels. *(fact or figure)*

The verdict: The rack design is sound: 1,648 spaces against 1,606 needed, with sprinkler, column and weight checks that hold up. How pallets move is weaker: four shipping lanes are too few for its own staging rule, and daily ingredient trips to the plant are missing.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It fits every rack pallet around columns, sloping sprinklers, load ratings and usable yard stock, with coordinates Sanjay can lay out from. | Every peak pallet gets a checked rack home, with columns, sprinklers, beam ratings, allergens and yard stock all worked through to exact coordinates. | It fits all 1,606 rack pallets around columns, sprinklers, load ratings and yard stock, with coordinates the installer can lay out directly. |
| What holds it back | The working-day side is thinner: four shipping lanes can fall short, and ingredient pallets returning to the plant are missing from flow and truck workload. | Daily operation is under-planned: too few shipping lanes for staged loads, and ingredient trips to the plant missing from flow and truck workload. | The daily operation is under-planned: four shipping lanes are too few at peak, and reach-truck work omits ingredients returning to the plant. |
| Why this grade | The racks fit, the parts list is usable, and it catches hazards many would miss, such as glass too tall for the door. Lane count and truck workload need correcting, but the core design stands. | The rack design fits, can be built from, and catches traps many would miss, such as glass too tall for the door. Lane count, truck workload and drop zone need fixing, but the core layout stands. | The rack design, parts list and letter are thorough and usable, and catch hazards many would miss. Shipping lanes and truck workload are understated and need correcting, but the main layout and permit path hold up. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Demand: rebuilt 1,310 released and raw + 150 hold = 1,460, x 1.10 = 1,606. Matches, and so do the rounded-up needs by type.
- Homes, bays, frames, beams, decks, spacers, clips, anchors and buy list: recounted from the Bays sheet and the yard count. All tie.
- Beam, deck and frame loads and reach truck ratings by fork height: recalculated. All within the figures in the inputs.
- Sprinkler clearance: recalculated for all 152 bays from the LFP-25-1184 deflector heights. Minimum is 36.5 in, as stated.
- Column and wall clearances, aisle widths, exits, switchboard and riser clear space: measured in the DXF. They agree with the sheets.
- DXF: existing layers have the same entity counts as Sanjay's plan. All 173 setting-out points match the Excel file.
- Allergen row, QA hold, glass lanes, chemical split, yard stacks and kitting area: checked. They hold.
- Dock log: 4 doors busy at most, biggest outbound load 21 pallets at 43,740 lb, both confirmed. The 86-pallet staging peak was reproduced, but those loads do not fit in four lanes.
- Pallet flow on R-6: traced against the storage map, the log's inbound loads and the drawn pallet orientation. Two faults found.

Inspector 2:

- Demand recomputed from the pallet master and QA hold note: 1,198 finished + 112 raw/pack rack + 150 hold = 1,460; x 1.1 = 1,606. Matches.
- Rack homes, beam pairs, decks, frames, spacers, clips and buy quantities recounted from bay types: 1,648 homes, 173 frames, 80 / 14 beams, 105 spacers, 136 decks. All match.
- Beam, deck, frame and reach-truck ratings checked level by level against the yard count and Puente sheet. All within the static ratings; heaviest frame 20,370 of 21,200 lb.
- Sprinkler clearance checked per bay against LFP-25-1184: minimum 36.5 in. Correct.
- DXF compared with Sanjay's original: existing layers have the same entity counts, all new entities are on R- layers, 173 frame points, columns have 7 in clear each side. Good.
- Aisle widths, exits, switchboard space, plant door zone, glass block and charging positions measured in the DXF. No overlaps found.
- Dock log replayed: at most 4 doors busy at once and largest outbound load 21 pallets are both right. The four-lane staging claim fails once loads are staged ahead of the truck.
- Pallet flow sheet checked against what moves through the building: raw and pack going to the plant is missing from the flows and the workload.
- Spare homes by type compared across the letter, R-0 and the Pallet map tab: the 'Line 2 is tightest' statement conflicts with the workbook.
- Letter checked: under two pages, quote expiry of Feb 22, lease terms, vinegar and chemical statements are consistent with inputs.
- All nine drawing sheets viewed: readable, with no significant overlaps.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. DEMAND. Released 1,198 (Line 1 glass 366 at 48-50 in and 2,560-2,640 lb; Line 2 squeeze 606 at 54-56 in and about 1,985-2,125 lb, of which 56 mole and macha are allergen; Line 3 gallons 226 at 38-40 in and 2,120-2,180 lb). Raw/pack in rack 112 (20 vinegar totes on the floor level only, 12 allergen, 30 short items at 36-40 in, 50 other). Hold = 6 days x (7 + 14 + 4) = 150 (42 heavy, 84 tall, 24 short). Total 1,460; x 1.10 = 1,606. Sixty glass pallets on the floor = 30 stacks.
   - The work **agrees**
2. ONE LAYOUT THAT WORKS (checked for overlaps and for fit by pallet type). Other layouts are equally acceptable if they pass the same checks. Rows run north-south. Nine back-to-back pairs are centred 20, 40, 60 ... 180 ft from the west wall, plus a single row on the east wall: 19 rows. Pairs centred at 40, 80, 120 and 160 ft have 24 in between frames (18 in between loads) and hide the columns; the other five use 12 in spacers (6 in between loads). Aisles are 132 to 135 in between loads. Each long row runs from 47 ft 2 in to 137 ft 5 in off the dock wall: two 96 in bays, then six 144 in bays = 22 pallets a level, leaving 55 in at the north wall. The east row is broken for the switchboard and east exit: 16 a level. Total 18 x 22 + 16 = 412 a level x 4 levels = 1,648 positions (13% over peak; 42 over the 1,606 target).
   - The work **differs, and the work is right**: Uses 21 rows with different bays; also reaches 1,648 homes, clears columns, and passes aisle checks.
3. HEIGHTS. Beams at 66, 132 and 198 in. Fourth-level tops: 198 + 56 = 254 in for tall, 198 + 40 = 238 in for short. Limits are deflector height less 36 in: BL-1 275, BL-2 272.5, then 2.5 in less for each line, to BL-14 242.5. Tall fourth loads are allowed in the first four bays (to about 88 ft): 185 positions. The other 227 fourth-level positions take short pallets only; 280 short pallets exist at peak. With three levels in the north this layout would hold only 1,421, under peak.
   - The work **differs, and the work is right**: Beams mostly at 60, 126, 192 in; top loads limited to 50 in up north; at least 36.5 in clearance.
4. FIT BY TYPE. With hold in two facing rows (176 positions) and allergens in one row (88), every group can grow by at least 11% inside the height, beam and truck limits. The 96 in bays give 152 raised positions at 66 and 132 in for heavy pallets that do not fit on the floor.
   - The work **differs, and the work is right**: Some types grow just over 10%, not 11%, but every type meets the ten percent asked.
5. SOUTH STRIP. Four lanes, each 5 wide x 5 deep (18 ft x 20 ft 8 in, 25 spots), start 14 ft off the dock wall; main aisle 12 ft 6 in. Glass: six lanes x five deep in the southwest, two high. Kitting: 40 ft x 12 ft 8 in (507 sq ft) north of the office. Chargers: beside the dock and beside the office. Acid pad in the west, bleach and caustic pad near the grade door. Drop spots either side of the plant door along the west wall. Empties in the yard.
   - The work **differs, and the work is right**: Same four 25-spot lanes; glass, kitting and chemicals are placed differently but fit. The lane-count justification is faulted separately.
6. PARTS FOR THAT LAYOUT. 171 frames of 42 x 240 in (138 good, buy 33). 144 x 5 in beams: 112 bays x 6 = 672 (512 in stock, buy 160). 96 in beams: 38 bays x 6 = 228 (276 in stock). Decks: 1,236 (1,105 in stock, buy 131). 12 in spacers: about 135 (310 in stock). 24 in spacers: about 108 (none, buy). Frame load is at most about 19,200 lb against 21,200 lb at 66 in beam spacing. The 192 in frames cannot carry a beam at 198 in; using them in bays with lower top beams is fine. These numbers change with the layout, so check the worker's list against the worker's own plan.
   - The work **differs, and the work is right**: Counts follow its own layout: 173 frames, 592 and 290 beams, 136 heavy decks; they tie to the schedule.
7. WHAT DOES NOT FIT. 26-pallet lanes three wide at six doors push the racks north and leave about 1,350 positions. 21-pallet lanes three wide at six doors leave about 1,496: above peak, short of plus ten percent. Counterbalance trucks only: at most about 1,200, because of wide aisles and the 171 in fork height. These are guide figures for layouts like the one above.
   - The work **agrees**
8. ALTERNATIVES. Rows running east-west can also work (about 1,600 or slightly more) if the columns, plant door, switchboard and exits are respected. A layout that honestly falls between 1,460 and 1,605 and says so is a sound answer, but not the best one. Two heavy pallets on a 144 in level is fine if the lost third position is deducted. Beam spacings a little different from 66 in are fine if the clearances hold, with 4 to 6 in of lift room above each load. Any mesh fence, gate or dedicated rows are fine for hold, if exit paths stay open.
   - The work **does not give this**: East-west rows were an optional alternative; the work reaches the full target with north-south rows.
9. TRADE FACTS USED. 36 in below ESFR deflectors and nominal 6 in flues (NFPA 13). 44 in minimum aisle in sprinklered buildings and 50 ft dead-end limit (California Fire Code, high-piled storage chapter). About 36 in or more in front of a 480 V switchboard (electrical code). High-piled storage means over 12 ft for ordinary goods. Trailer freight limit is about 43,000 to 45,000 lb at 80,000 lb gross. The 2025 California codes took effect January 1, 2026.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Sloping sprinklers (sprinkler report table + trade knowledge + pallet heights). The report gives deflector heights but says clearance was not applicable. A professional knows ESFR heads need 36 in, sees the limit fall from 275 in at the dock wall to 242.5 in at the north wall, and saves the north fourth level for short pallets.
- Trailers fill by weight, not floor space (Astrid's email + dock log). She asks for 26 pallets at six doors. Her product weighs about 2,000 to 2,640 lb a pallet, so loads stop at 15 to 21 pallets, and at most 4 doors are busy. Smaller lanes free the depth that makes the racks fit.
- The plant door blocks the new trucks (walk notes + truck sheets). The reach truck's lowered mast is 107 in and the door is 100 in and cannot change. A professional adds a handoff area and keeps the old trucks for the door and the dock.
- Heavy glass pallets (pallet master + yard count + truck rating table). Three do not fit the 144 in beams' rating, and the reach truck cannot lift them above 150 in. There are more than the floor level can hold, so some 96 in bays, or two-pallet levels, are needed.
- Columns and overhang (existing plan + lease F-4 + yard spacers). Pallets overhang frames by 3 in each side, so aisles and flues must be measured between loads. The tightest row spacing puts columns in aisles. A 20 ft repeat with widened gaps at columns keeps them out.
- Reasonable-sounding requests that are unsafe (email + sanitation tab + placard + trade knowledge). Empties stacked high on the north wall are a fire hazard and block the exit aisle. Acid next to bleach and caustic is dangerous.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Enough usable rack positions are actually drawn, and the count matches the plan. | Demand is stated as 1,460 rack pallets at peak (1,198 released + 112 raw/pack + 150 on hold) and 1,606 with ten percent added. The plan shows at least 1,606 positions that can really be used. Check by counting: bays x pallets per level x levels, row by row. The Excel total equals the drawn total. Positions lost to columns, exits, the switchboard or a third pallet a beam cannot carry are left out. |
| c2 | 11 | Top loads stay at least 36 in below the sprinkler deflectors everywhere, allowing for the sloping roof. | The 36 in ESFR clearance is applied line by line to the report's deflector heights. The highest allowed load top is 257.5 in at BL-8 (75 ft from the dock wall), 255 in at BL-9 (85 ft), 252.5 in at BL-10, 250 in at BL-11, 247.5 in at BL-12, 245 in at BL-13 and 242.5 in at BL-14 (135 ft). Elevations therefore differ between the south and north of the building. A 56 in pallet as fourth load (top about 254 in) appears only south of about 89 ft. North of that the fourth level is kept for loads of about 40 to 44 in (gallon cases, labels, caps), or the bay has three levels. |
| c3 | 7 | Reach trucks work the storage aisles, and aisle width is a real clear width between loads. | The design uses the quoted RS-30 reach trucks for the racks. It explains that the counterbalance trucks cannot do it: 171 in fork height is below the fourth level (beam near 198 in), and they need about 12 ft or wider aisles, so the count falls far short. Aisles measure at least 104 in (98 in maker's minimum plus 6 in or more) between facing loads. Pallets are counted as overhanging the 42 in frames by 3 in front and back. |
| c4 | 7 | Building columns are absorbed inside racks, with open flues and 6 in from rack steel. | None of the eight columns (40, 80, 120 and 160 ft from the west wall; 57 and 98 ft from the dock wall) stands in an aisle. Columns sit in a widened gap between back-to-back rows (about 24 in between frames, 18 in between loads), or the pallet positions they take are removed from the count. Rack steel is 6 in or more from columns and walls (lease F-4). Other back-to-back pairs keep about 6 in clear between loads, which needs 12 in row spacers, not 8 in. |
| c5 | 6 | A handoff spot inside the plant door, because reach trucks cannot pass through it. | The design notices that the RS-30's lowered mast (107 in) is taller than the plant door (8 ft 4 in = 100 in). A marked drop area near the west-wall door is drawn, clear of the fire door's path, with about 8 or more pallet spots (about 25 pallets a day arrive over two shifts). The existing counterbalance trucks (81 in mast, 83 in guard) bring pallets through. They also load trailers, because the RS-30 is not for dock plates or ramps. |
| c6 | 8 | Shipping lanes are sized from real loads and dock use, not 26 pallets at six doors. | Uses the dock log and explains it to Astrid: full outbound loads run 15 to 21 pallets because trailers reach their weight limit (about 44,000 lb of freight) before they fill up, and never more than 4 of the 12 doors were busy at once. Lanes hold at least 21 pallets for each of four active doors. All six doors remain usable, with about 12 ft or more clear behind the dock wall and a cross aisle of about 12 ft between lanes and racks. The letter says what she gives up and that the space became rack. |
| c7 | 7 | Heavy glass-bottle pallets go only where beams and the reach truck can carry them. | Line 1 pallets weigh 2,560 to 2,640 lb, so three weigh about 7,700 to 7,900 lb against 6,800 lb for a pair of 144 in x 5 in beams. They are placed on the floor level, two to a 96 in bay (5,900 lb/pair), or two to a 144 in level with the third position deducted. None is placed where forks go above 150 in, because the RS-30 is rated 2,500 lb from 150 to 180 in. The count is handled: 408 heavy pallets at peak (366 + 42 on hold), 449 with ten percent, which is more than the floor level can take. Vinegar totes (20 at peak) also need floor positions. |
| c8 | 7 | Exits, rack aisles, switchboard and sprinkler riser all stay reachable. | All of these can be measured on the plan: no storage aisle longer than 50 ft is a dead end, so rows running north-south stop short of the north wall and leave at least 44 in; both north exits, the east exit, the south exit and the office door each have a clear path at least 44 in wide; at least 36 in is clear in front of the switchboard (36 to 48 in is fine); about 3 ft is clear at the riser valves. |
| c9 | 6 | Incompatible chemicals are split up, and allergens are kept from sitting above other food. | Says no to all four chemical pallets together by the plant door. The acid descaler tote is stored well apart from the bleach (toxic chlorine gas) and the caustic (violent reaction): about 20 ft or a solid barrier, on spill containment, away from food, packaging and the product path. Bleach and caustic may share an area. Peanut and sesame pallets (56 finished + 12 raw = 68) have dedicated bays, or bottom positions with nothing non-allergen beneath them. |
| c10 | 6 | Empties leave the north wall, and glass, kitting and charging get workable space. | The 300 empty pallets go to the fenced yard, stacked below the 8 ft fence. The letter gives a fire reason: stacked idle wood pallets are a special hazard that the sprinkler placard does not cover, or they would block the exit aisle. The plan also shows 60 glass pallets as 30 two-high stacks of 44 x 56 in pallets that a truck can reach, about 500 sq ft of kitting, and four charging spots with ventilation and an eyewash for lead-acid batteries. |
| c11 | 6 | Pallets are assigned to locations by type, with a separate hold area. | A table in the Excel file sets each group (heavy glass, squeeze, gallon, allergen, raw/pack, totes, short goods, hold) against the positions allowed for it. Each group fits, and the groups add to 1,460 at peak, or 1,606 with the allowance. Peak groups: Line 1 366, Line 2 606 including 56 allergen, Line 3 226, raw/pack 112, hold 150 (42, 84, 24). Hold has 165 positions (150 + 10%) in its own rows or a fenced or gated block, not mixed with released stock. That works within the height and weight limits. |
| c12 | 5 | The parts list matches the drawn rack and the usable yard stock. | Parts follow from the plan: frames = bays + 1 for each unbroken run; beams = 2 for each raised level in each bay. These are compared with usable stock only: 138 good 42 x 240 in frames, 512 of the 144 x 5 in beams, 276 of the 96 in beams, 1,105 decks, 310 of the 12 in spacers. Left out: the 22 bent frames, all keyhole frames and beams (they do not fit teardrop), and the 144 x 4 in beams for three-pallet levels. Items to buy are listed, including about 24 in spacers at columns if used. |
| c13 | 4 | The letter names the approvals needed first and the current code edition. | Says no rack goes up before: a City of Los Angeles (LADBS) rack permit with seismic calculations stamped by a California engineer; Fire Department high-piled storage approval (storage over 12 ft); and landlord approval. Sending the drawing to the sprinkler contractor is a plus. Notes that an application filed in 2026 falls under the 2025 California codes, effective January 1, 2026, not the 2022 edition named in the lease rider. |
| c14 | 8 | An installer could lay out the racks from the drawings without asking a question. | The PDF plan and DXF agree and sit on the existing plan with the same southwest origin and inch units, at true scale, on sensible layers. Row starts, aisles, bay sizes, gaps at columns, main aisle and lanes are dimensioned and tie to the walls. Every row is numbered to match the Excel file. Each bay type has an elevation with beam heights (on 2 in steps), load heights, load per level and sprinkler limit. A sheet shows pallet flow from plant door to dock. Text is readable and nothing overlaps. |

Fatal mistakes:

- Racks or stacked loads are drawn through a building column, across an exit or across the plant door.
- Pallets are shown less than 36 in below the sprinklers over a large part of the building, while the letter tells the client it fits.
- The letter promises all 1,606 pallets a home, but the plan holds fewer than 1,460.
- There is no scaled floor plan.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
