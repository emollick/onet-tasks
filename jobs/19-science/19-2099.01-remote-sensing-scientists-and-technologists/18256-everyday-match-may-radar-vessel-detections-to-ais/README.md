# Match May radar vessel detections to AIS

[All jobs](../../../README.md) › [Science](../../README.md) › [Remote Sensing Scientists and Technologists](../README.md) › everyday assignment for O\*NET task 18256

> **O\*NET task:** Analyze data acquired from aircraft, satellites, or ground-based platforms, using statistical analysis software, image analysis software, or Geographic Information Systems (GIS).

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Sort a month of satellite radar ship detections into matched, non-vessel and unmatched, then deliver a workbook and map for a fisheries patrol partner. |
|:---|:---|
| Employer (invented) | Farwater Institute (ocean monitoring nonprofit), Washington, DC |
| To hand over | Excel workbook and one-page PDF map |
| Time a person needs from scratch | **16 hours** (three estimates: 14, 16, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Farwater Institute – Work Request**
>
> **Ticket:** MA-0618  
> **Opened:** Tuesday, June 9, 2026  
> **Requested by:** Folake Weaver, Partner Programs  
> **Assigned to:** Tyler Ortiz, Maritime Analysis  
> **Reviewer:** Grace Burton  
> **Due:** Friday, June 12, 2026, noon  
> **Subject:** WG-4 vessel detections, May 2026
>
> Please run the May analysis for monitoring box WG-4 and prepare the monthly package for the Western Gulf Fisheries Surveillance Centre. They use it to plan their July patrol flights, and this is the first month with closure SC-2 in force.
>
> There were five Sentinel-1 passes in May (4, 10, 16, 22 and 28). The detector has been run on all of them and the AIS has been pulled. What I need is every detection sorted into matched, not a vessel, or unmatched, and the unmatched ones placed against the closure.
>
> Follow AP-07 rev 4 for the matching rules, codes, sheet list and map contents.
>
> Hand over:
>
> 1. `WG4_2026-05_vessel_detections.xlsx`, with the five sheets in AP-07 section 5
> 2. `WG4_2026-05_map.pdf`, one landscape page, as in AP-07 section 6
>
> The Unmatched sheet and the map go to the Centre as they are, so please make sure they can be read without the rest of the workbook. The Centre's duty officers are not radar people. Spell out the codes on both, and say on both how far off an imaged position could be for a moving vessel.
>
> Attached:
>
> - `AP-07_SAR-AIS_matching_rev4.docx`
> - `detections_2026-05.csv`
> - `ais_positions_2026-05.csv`
> - `ais_vessels_2026-05.csv`
> - `passes_2026-05.csv`
> - `fixed_structures.csv`
> - `areas_WG4.geojson`
>
> No separate write-up is needed. If you propose a change to the fixed structures list, put a line on the Passes sheet and Grace will pick it up.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AP-07\_SAR-AIS\_matching\_rev4.docx](inputs/AP-07_SAR-AIS_matching_rev4.docx) · Word document, 40 KB
- [ais\_positions\_2026-05.csv](inputs/ais_positions_2026-05.csv) · CSV table, 294 KB
- [ais\_vessels\_2026-05.csv](inputs/ais_vessels_2026-05.csv) · CSV table, 2 KB
- [areas\_WG4.geojson](inputs/areas_WG4.geojson) · map data, 1 KB
- [detections\_2026-05.csv](inputs/detections_2026-05.csv) · CSV table, 15 KB
- [fixed\_structures.csv](inputs/fixed_structures.csv) · CSV table, 1 KB
- [passes\_2026-05.csv](inputs/passes_2026-05.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WG4\_2026-05\_map.pdf](output/WG4_2026-05_map.pdf) · PDF, 69 KB
- [WG4\_2026-05\_vessel\_detections.xlsx](output/WG4_2026-05_vessel_detections.xlsx) · Excel workbook, 51 KB

WG4\_2026-05\_map.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="WG4_2026-05_map.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> The May workbook and map for WG-4 are ready for Grace's review. Of 155 detections, 80 matched AIS, 48 were not vessels or were duplicate returns, and 27 are unmatched, a 25.2% unmatched share.
>
> | Unmatched | Inside SC-2 | On the line | Outside |
> |---|---|---|---|
> | 27 (22 high confidence, 5 low) | 15 | 1 | 11 |
>
> These are detections, not different vessels. The same vessel may appear on more than one date.
>
> **What the Centre may ask about**
> - **Possible names:** Three unmatched detections fit a fishing vessel whose AIS had a gap: ORIENT PIONEER 606, OCEAN LARK 27 and AFIA STAR. The first two detections are inside SC-2. The names are possibilities only, and the gaps may be poor reception.
> - **28 May, inside SC-2:** Detection 260528-007 (40 m) was about 200 m from a fishing gear beacon on AIS, with two more beacons within 2.4 km.
> - **10 May, inside SC-2:** Two unmatched vessels, 58 m and 115 m, were about 700 m apart.
> - **Fishing vessels on AIS inside SC-2:** There were five matched detections from four vessels: OCEAN LARK 27, MONTE OLABERRIZ (twice), SEA BOUNTY 5 and ORIENT PIONEER 608. OCEAN LARK 27 was moving at 10.6 kn, which suggests transit. These are on the Closure sheet, which does not go to the Centre as it stands.
>
> **Position error:** Both the Unmatched sheet and the map say a moving vessel can be plotted too far north or south by up to about 40 m per knot. That is about 400 m at 10 kn.
>
> **For Grace**
> - **New fixed object:** I propose adding one at 4.2960, -2.3843 to the structures list. It was imaged on the last four passes but not on 4 May. It is similar in size to FX-04, the drilling unit that left its site in March, but I can't confirm it is the same unit. The line is on the Passes sheet.
> - **Small boats inside SC-2:** PO 1 SKIFF and PECHEUR 51 were there on AIS on 22 May with no matching detection. AP-07 puts them on the AIS only sheet, so I noted them under the Closure table.
> - **Gear beacons:** AP-07 leaves these out of matching, so they are not counted or mapped. Two more, BUOY-306 and BUOY-309, were inside SC-2 on 16 May with no detection nearby. That is recorded only in this note.
>
> Please send the Centre only the Unmatched sheet and the map, as the other sheets are internal.
>
> Files are in output/:
> - WG4_2026-05_vessel_detections.xlsx
> - WG4_2026-05_map.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I re-sorted all 155 radar detections independently and got the same category, ship match and closure status each time. The partner sheet and map stand alone, explain codes plainly and state the position error.
- **Nothing** (counts). I re-ran the sorting from the raw files and all 155 detections, vessel matches and closure results agreed. The map and Unmatched sheet explain codes and position error in plain words, so both can go out.
- **Nothing**. Re-sorting all 155 radar detections from the raw files gave the same result for every one, including closure status and confidence. The sheet and map for the Centre explain codes and position error in plain words.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The work sorts all 155 radar detections correctly and places the 27 unmatched ones properly against the fishing closure. The map and partner sheet explain codes and position error in plain language. A full recalculation from the source files found nothing wrong.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Sorts every detection correctly under the procedure and explains, in plain words duty officers can use, how far off a moving vessel's position could be. | Every detection is sorted correctly, and the partner sheet and map explain codes, closure status and position error in plain language. | It sorts all 155 detections correctly, including radar ghosts, motion shift and AIS gaps, and explains the position error plainly to non-radar duty officers. |
| What holds it back | The Unmatched sheet opens with a dense block of notes, and the map packs many labels into small type. | The Unmatched sheet opens with a dense block of small explanatory text before the duty officer reaches the table. | The Unmatched sheet opens with a dense block of explanation, and some map labels sit tightly together inside the closure. |
| Why this grade | All 155 detections are coded by the rules, with radar ghosts, the AIS gaps and a new fixed object caught. The partner sheet and map stand alone, spell out codes and limits, and can go out unchanged. | The difficult steps, such as correcting for ship motion, removing radar ghosts and spotting a new fixed object, are done correctly. Both partner documents stand alone, and a non-specialist could plan patrol flights from them. | The matching follows the procedure with no significant error found, both partner pages stand alone in plain language, and useful remarks go beyond the minimum. Most professionals would slip on a rule or explain less clearly. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I re-ran the matching independently: all 155 codes agreed, as did closure status and confidence for every unmatched vessel. The one grey background dot hidden by a map label changes nothing for patrol planning.
- **Nothing** (counts). Re-running the sorting rules gave the same results, and the sheet and map explain themselves in plain words. One grey background dot hidden under a map label would not change any patrol plan.
- **Nothing**. The sorting follows the house rules, the totals agree across sheets and map, and the pages for the Centre are in plain language. One hidden grey background dot, an identified vessel outside the closure, changes no patrol decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The map legend says 80 matched vessels are shown as grey dots, but one (detection 260504-023, 4 May) is hidden behind the 'FX-01 oil production ship' label, so only 79 can be seen. The label should be moved. *(layout or craft)*

The verdict: The sorting of all 155 radar detections, the closure counts, the possible vessel names and the position-error warning are all correct and clearly explained for non-specialists. The only flaw is cosmetic: one grey dot on the map is hidden behind a label.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It sorts all 155 detections correctly under the procedure and explains codes and position error in plain words for non-radar duty officers. | Every detection is correctly sorted under the procedure, and the position error is explained with direction and worked distances that a duty officer can use. | Every detection is correctly sorted under the house procedure, and the partner sheet and map explain position error in terms a duty officer can use. |
| What holds it back | One matched vessel's grey dot is hidden behind a label on the map, and the notes above the Unmatched table are dense. | The map is busy, with small text and one matched vessel hidden behind a label, and the Unmatched sheet opens with a dense block of notes. | The map is crowded in places, and one label hides a matched vessel's grey dot. |
| Why this grade | Every detection is sorted by the rules with no error that matters. The partner sheet and map stand alone, say which way positions may be off, and avoid accusing vessels. The only slip is one hidden dot. | All 155 radar detections are sorted correctly, including traps such as radar ghosts and a new fixed object. The sheet and map can be read by non-specialists, and the only confirmed fault is one hidden grey dot. | All 155 radar detections are sorted correctly, including easily missed ghosts, gaps and a new fixed object. The partner pages stand alone in plain language. The only confirmed slip is one hidden grey dot on the map. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the full AP-07 rev 4 process from the inputs in my own code. This covered AIS clean-up, interpolation and dead reckoning, azimuth shift, and the S/F/M/A/N/C/G/D order. All 155 codes agree with the submission.
- Code totals per pass and for the month agree: M 80, D 24, G 3, A 16, F 13, C 13, N 4, S 2. The unmatched share is 25.2%.
- AIS clean-up counts agree: 4,308 rows, 148 duplicates, 20 default positions, 2 position jumps, and 439 rows from fixed facilities and beacons.
- For all 80 matches, the vessel, match distance and reported AIS position agree. The largest distance is 74 m and the median 22 m. Only 260516-023 is dead-reckoned.
- The Unmatched sheet has all 27 D and G rows. Positions (decimal and degrees-minutes), times, lengths, confidence and closure status all agree.
- The three G candidates agree on name, MMSI, gap length (70, 100 and 83 min) and distance (about 1010, 1130 and 910 m).
- Closure status recalculated against the SC-2 polygon: 15 In, 1 On line (260516-016, 631 m from the line), 11 Out.
- The Closure sheet has the right 29 rows. Vessel details, speeds, type 30 flags and shading are correct.
- The AIS only sheet has the right 12 cases. Positions, speeds and courses agree.
- All ambiguity (A) sources and the new persistent return hold up: the four positions are within 72 m of each other, and the FX-04 site is 31 km away.
- The position error note is right in size (about 31 to 41 m per knot across the swath) and in direction (a westbound vessel was really south of its mark).
- The detector export columns were carried into All detections unchanged, and the Passes sheet formulas cover the right ranges.
- The map has every item AP-07 section 6 asks for. Marks, colours, labels, scale bars and per-pass counts match the data, and it is one landscape page.
- Claims in the message about gear beacons, the 700 m pair, small boats and fishing vessels inside SC-2 were checked against the AIS and are correct.

Inspector 2:

- Re-coded all 155 detections from the raw inputs under AP-07 steps 1-8 (S, F, M, A, N, C, G, D): every code agrees with the submission
- Recomputed the 80 matches with azimuth shift: same MMSIs, reported positions within 40 m, maximum 74 m and median 22 m as stated
- AIS clean-up recounted: 148 duplicates, 20 default positions, 2 jumps and 439 excluded rows, all as stated
- Split, ambiguity and fixed-structure sources recomputed: all agree
- Confidence and closure status recomputed for all 27 D/G detections: 22 High and 5 Low; 15 In, 1 On line (629 m) and 11 Out, all agree
- AIS-gap candidates: gap lengths and distances (about 1014, 1131 and 914 m) agree for all three named vessels
- Pass counts, totals and unmatched shares (25.2% for the month) agree
- Closure sheet: 14 M, 13 D and 2 G, with 5 fishing-vessel matches from 4 vessels, agree
- AIS only sheet: the same 12 cases from 6 vessels were found
- New fixed object: mean position, 72 m spread, 85 x 38 m size and 31 km from FX-04 all agree
- Position-error statement: about 31-41 m per knot across the swath, and the north/south direction is right for an ascending right-looking pass
- Raw detector columns in All detections compared with the CSV: no differences
- Map marks measured against coordinates and scale bars checked: all correctly placed; one grey M mark is covered by a label
- Required sheets, map elements and imagery credit are all present; the message's figures agree with the files

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All 155 detections coded: M 80, D 24, G 3, A 16, F 13, C 13, N 4, S 2. Follows from applying AP-07 steps 1-8 in order; by pass (4/10/16/22/28 May) totals are 29/30/33/29/34.
   - The work **agrees**
2. Matched vessels by pass: 16, 15, 17, 14, 18. This needs the azimuth shift -(R/V) x radial speed, with vessels moving away from the radar (eastward, on these ascending right-looking passes) displaced backward along track (roughly south). Without the shift only 53 match; with the wrong sign even fewer.
   - The work **agrees**
3. Unmatched vessels (D+G) by pass: 4, 6, 5, 6, 6 = 27. Unmatched share (D+G)/(M+D+G): 20.0%, 28.6%, 22.7%, 30.0%, 25.0%; month 27/107 = 25.2%.
   - The work **agrees**
4. Closure SC-2: 15 unmatched detections In (13 D, 2 G; by pass 2, 4, 2, 5, 2), 1 On line (260516-016, about 630 m from the line), 11 Out. 14 matched detections are In, of which 5 are AIS type 30 fishing: OCEAN LARK 27 (4 May), MONTE OLABERRIZ (10 and 22 May), SEA BOUNTY 5 (22 May), ORIENT PIONEER 608 (28 May).
   - The work **agrees**
5. Possible AIS-gap vessels: 260510-011 ORIENT PIONEER 606 (gap about 70 min, about 1.0 km), 260522-011 OCEAN LARK 27 (about 100 min, 1.1 km), 260528-020 AFIA STAR (about 83 min, 0.9 km). The first two are In the closure, the third Out.
   - The work **agrees**
6. New persistent return near 4.296 N, 2.384 W, about 86 m long, on 10, 16, 22 and 28 May (260510-016, 260516-014, 260522-014, 260528-021), not on the fixed structures list: propose adding it.
   - The work **agrees**
7. Low confidence unmatched: 260504-001, 260510-005, 260516-001, 260522-010, 260528-005 (VH missing or below 6 dB). The other 22 are High.
   - The work **agrees**
8. AIS only: 12 vessel-passes (2, 1, 4, 2, 3), all boats of 13-17 m. Includes PO 1 SKIFF on 22 May, which lies about 200 m from 260522-005 (75 m long) but fails the length test, so that detection stays D. Imaged-position error is along track (near north-south), about 31-41 m per knot of ground speed toward or away from the radar: roughly 0.3-0.4 km at 10 kn and up to about 0.7 km at 18 kn.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
