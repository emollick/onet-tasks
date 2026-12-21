# Map sugarcane borer spray areas for aerial treatment

[All jobs](../../../README.md) › [Science](../../README.md) › [Precision Agriculture Technicians](../README.md) › demanding assignment for O\*NET task 18287

> **O\*NET task:** Identify areas in need of pesticide treatment by analyzing geospatial data to determine insect movement and damage patterns.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Decide which parts of 72 Louisiana sugarcane blocks need borer spraying next week, explain the insects' movement, and deliver a flyable spray plan. |
|:---|:---|
| Employer (invented) | Istrouma Land & Geospatial Services, LLC, Baton Rouge, LA |
| To hand over | PDF report with maps (up to 5 pages), Excel workbook covering 72 blocks, and GeoJSON spray-area file |
| Time a person needs from scratch | **21 hours** (three estimates: 20, 21, 22) |
| Left for a person after the AI | **15 minutes**, so 98.8% of a person's time is saved (three judges: 10 minutes, 15 minutes, 20 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Margaret Morrison, Vice President, Field Operations, Belle Cypress Planting Company  
> **To:** Stephanie Nelson, Precision Agriculture Group, Istrouma Land & Geospatial Services, LLC, Baton Rouge <snelson@istroumageospatial.com>  
> **Date:** Thursday, 16 July 2026, 7:42 a.m.  
> **Subject:** Sugarcane borer: areas to be sprayed 20 to 22 July
>
> Dear Ms. Nelson:
>
> We have an aircraft booked for next Monday, Tuesday and Wednesday mornings, and I must settle where it is to go. I should be grateful if you would work out which parts of our 72 cane blocks need treatment for sugarcane borer on those dates.
>
> The fourth scouting round was finished yesterday. I enclose all four rounds and the scouting procedure, our block register and block boundaries, the neighboring land, our application record with the products in stock, the aircraft logs, the weather station record, the 12 July satellite image, and the letter from Riverbend Flying Service setting out what they can do.
>
> We follow the usual Louisiana action threshold. Where the evidence supports treating part of a block, we would rather do that than spray all of it.
>
> Mr. Olson, our field supervisor, has marked St. Anselm 13 through 18 on the image and proposes that they be sprayed first. I should like your view before I agree to it.
>
> Please send me three things by 5:00 p.m. tomorrow, Friday 17 July:
>
> 1. A report in PDF, no more than five pages including maps. It should say what is to be sprayed and why, where the borers have been coming from, how fast they are moving, and where our scouts should look next. Dr. Oscar Rahman, our licensed consultant, and I will both work from it. If everything that deserves treatment cannot be flown, tell us what you would leave out and why.
>
> 2. An Excel workbook with a decision for every one of the 72 blocks and the figures behind it, together with the flying plan by morning.
>
> 3. The spray areas as a GeoJSON file that Ms. Reed at Riverbend can load, with a proposed product for each area from what we have in stock. Dr. Rahman will sign the final product selections.
>
> Yours sincerely,
>
> Margaret Morrison  
> Vice President, Field Operations  
> Belle Cypress Planting Company

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FP-12\_borer\_scouting\_procedure.docx](inputs/FP-12_borer_scouting_procedure.docx) · Word document, 37 KB
- [application\_record\_2026.xlsx](inputs/application_record_2026.xlsx) · Excel workbook, 20 KB
- [as\_applied\_log\_2026-06-18\_to\_07-11.csv](inputs/as_applied_log_2026-06-18_to_07-11.csv) · CSV table, 218 KB
- [bcpc\_blocks\_2026.geojson](inputs/bcpc_blocks_2026.geojson) · map data, 21 KB
- [block\_register\_2026.xlsx](inputs/block_register_2026.xlsx) · Excel workbook, 11 KB
- [borer\_scouting\_2026\_rounds1-4.csv](inputs/borer_scouting_2026_rounds1-4.csv) · CSV table, 537 KB
- [ndre\_2026-07-12\_utm15n.tif](inputs/ndre_2026-07-12_utm15n.tif) · picture, 909 KB
- [neighbors\_2026.geojson](inputs/neighbors_2026.geojson) · map data, 8 KB
- [olson\_markup\_2026-07-15.png](inputs/olson_markup_2026-07-15.png) · picture, 589 KB
- [riverbend\_flying\_service\_letter\_2026-07-15.pdf](inputs/riverbend_flying_service_letter_2026-07-15.pdf) · PDF, 3 KB
- [station\_BCPC-1\_daily\_2026-06-01\_to\_07-15.csv](inputs/station_BCPC-1_daily_2026-06-01_to_07-15.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BCPC\_borer\_decisions\_and\_flying\_plan\_2026-07-17.xlsx](output/BCPC_borer_decisions_and_flying_plan_2026-07-17.xlsx) · Excel workbook, 51 KB
- [BCPC\_borer\_report\_2026-07-17.pdf](output/BCPC_borer_report_2026-07-17.pdf) · PDF, 1.0 MB
- [BCPC\_borer\_spray\_areas\_2026-07-20\_to\_22.geojson](output/BCPC_borer_spray_areas_2026-07-20_to_22.geojson) · map data, 22 KB

BCPC\_borer\_report\_2026-07-17.pdf (the first 2 of 5 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="BCPC_borer_report_2026-07-17.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="BCPC_borer_report_2026-07-17.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Dear Ms. Morrison:
>
> I have prepared the report (five pages), the workbook with a decision for all 72 blocks, and the spray areas for Ms. Reed as a GeoJSON file.
>
> **What to spray:** 1,164 acres, made up of 17 whole blocks and parts of 10. Riverbend can fly 1,215.
>
> | Morning | Acres | Where | Proposed product |
> |---|---|---|---|
> | Mon 20 July | 395 | Six Live Oak Cut blocks; north ends of HP-02, HP-03 and HP-05 | Confirm 2F |
> | Tue 21 July | 373 | Rosebank | Diamond 0.83EC |
> | Wed 22 July | 396 | HP-14, HP-15, SA-16, LC-04, LC-07, LC-09; two missed strips; north end of HP-04 | Vantacor |
>
> **Mr. Olson's proposal:** I advise against it, except for SA-16. The other five blocks have the worst damage, but it dates from June. Live larvae within reach of a spray are down to about 1% of stalks there, against 9.6% and rising in SA-16.
>
> **Where the borers come from:**
> - **Corn without the Bt trait:** they are moving in from three neighboring fields at about 280 feet a week.
> - **Your own cane:** they are also building up within it, most of all at Live Oak Cut.
> - **Missed ground:** the aircraft logs show about 60 acres never sprayed on 30 June and 1 July, in RB-09, HP-16 and SA-11. Your record lists those jobs as complete.
>
> **Left out:** LC-12, LC-17 and LC-18. They are just over the threshold, but there is no room for them. They are to be plowed out after the 28 September cut, so a spray would repay least there.
>
> **What I need from you:**
> 1. **Products:** will Dr. Rahman sign or change them before Monday's first load? Diamond leaves only one gallon to spare, so please have the shed count checked.
> 2. **LC-03:** can you protect Monday's flying? Monday is the last day LC-03 can be sprayed before its 3 August seed cut.
> 3. **LC-05:** can another block supply the first seed? Larvae are on 10.5% of its stalks, and its 29 July cut is too near for any product in stock. HP-12 and RB-03 are much cleaner.
> 4. **HP-04, north end:** will you release or cancel it by noon Tuesday, and tell Ms. Reed? It was under water and could not be scouted last week. It is in her file, marked to hold.
> 5. **3 August aircraft:** will you ask Riverbend to hold it? SA-01 to SA-03 look like the next place borers will move in, and four recently sprayed blocks need a recount first.
>
> I took the usual Louisiana threshold to be 5% of stalks with live larvae behind the leaf sheath. The school near RB-01 is mapped only as a single point, so Ms. Reed should confirm where its grounds end.
>
> Files are in output/:
> - BCPC_borer_report_2026-07-17.pdf
> - BCPC_borer_decisions_and_flying_plan_2026-07-17.xlsx
> - BCPC_borer_spray_areas_2026-07-20_to_22.geojson

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 4 | 2 |
| Without it | 28 minutes | 3 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The spray choices, loads, products and map are sound and usable. But the Wednesday fallback cannot be flown unless it is drawn in Friday's file, and the one open decision is presented without its less favorable figure.
  - Add the three standby areas, SA-01 to SA-03 north ends, to the aircraft's map file, marked not to fly unless released, and correct the workbook note saying they are missing. (15 minutes)
  - In the report's HP-04 decision, add that the full area to be sprayed counted 4.2% on 7 July, just under the 5% spraying threshold. (5 minutes)
- **28 minutes** (counts). The spray plan, reasoning and map file are sound and fit the aircraft's limits. But Wednesday's backup areas are missing from the file the pilot flies, and one spray decision is put to the client without a key figure.
  - Add the three St. Anselm standby areas to the aircraft's map file, marked hold, and correct the notes on which can replace HP-04 on Wednesday. (20 minutes)
  - Tell the client in the report that HP-04's full spray area counted 4.2% on 7 July, under the 5% threshold, so the release decision is properly informed. (8 minutes)
- **28 minutes**. The spray plan, products and map of the 27 areas are sound and usable. But the Wednesday fallback cannot be flown from the file supplied, and the HP-04 decision is put without a count that weighs against it.
  - Add the Wednesday standby areas at St. Anselm to the aircraft's map file, marked hold until released, and correct the workbook and report notes to match. (20 minutes)
  - Tell the reader deciding on HP-04 that the full area to be sprayed counted 4.2% on 7 July, under the 5% threshold, and why spraying is still advised. (8 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The Wednesday fallback, spraying a north end of SA-01, SA-02 or SA-03 instead of HP-04, is missing from the aircraft's map file. The flying service needs that file by Friday and flies only what is drawn, yet nothing warns of this. *(missing)*
2. The report asks for a decision on HP-04 quoting larvae on 5 of 60 stalks in the north 600 ft. It omits that the full 1,100 ft to be sprayed counted 4.2% that day, under the 5% threshold. Only the workbook shows this. *(missing)*
3. The report says June sprays held RB-01, RB-07 and RB-08 near 1% for two weeks. The counts were about 3%, then 1%, then 5% within three weeks, so control was shorter and weaker than stated. *(fact or figure)*

Slips that would do no harm:

1. The workbook says only one standby area can replace HP-04 on Wednesday. Two would fit: SA-01 and SA-02 bring the load to 134.8 acres, within the 135-acre limit, and there is enough product. *(reasoning or advice)*
2. The report says the scout was kept out of the north end of HP-04 "last week". That visit was on Tuesday 14 July, the same week as the report. *(wording)*

The verdict: The spray plan is sound: it picks the right blocks and strips, respects buffers, stock and aircraft limits, and rightly rejects most of Mr. Olson's proposal. Its weak spots are the Wednesday fallback, missing from the aircraft file, and a one-sided case for HP-04.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It finds what really needs spraying, including strips the aircraft missed, and fits it into a flyable three-morning plan with clear reasons. | It turns messy scouting counts and aircraft logs into a flyable three-morning plan, catching missed strips, biased extra stops and the misleading satellite image. | It turns messy counts, aircraft logs and limits into a flyable three-morning plan, catching missed strips, biased stops and the misleading satellite image. |
| What holds it back | The HP-04 decision is put without saying the full spray area last counted under threshold, and its Wednesday substitutes are missing from the aircraft file. | The HP-04 decision omits that the full spray area counted only 4.2%, and its Wednesday replacement areas are missing from the aircraft file. | The Wednesday fallback areas are missing from the aircraft file, and the HP-04 decision is put to the client without its under-threshold 4.2% count. |
| Why this grade | It answers every question, corrects the supervisor's proposal with evidence, and respects aircraft, buffer, harvest and stock limits. The map file is usable as sent. The confirmed mistakes touch one conditional 27-acre area and some background wording. | All three items are usable, within the aircraft, buffer, stock and harvest limits, and it answers Mr. Olson's proposal with evidence. The errors touch one conditional 27-acre area and some background, not the main plan. | The plan fits aircraft, stock, buffer and harvest limits, and answers Mr. Olson's proposal with evidence. The faults touch one conditional 27-acre area, its backup and some background wording; the other 26 areas can be flown as drawn. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The choice of areas, the acreage, products and map file hold up and can be flown. But the school check asks the wrong question, so spray could pass closer to school grounds than the flying service allows.
  - Correct the school note: the flying service must confirm the school grounds are at least 300 feet from the sprayed part of RB-01, or cut that area back before flying. (10 minutes)
- **15 minutes** (counts). The block decisions, flying plan and map file are sound and fit the aircraft's limits. But the school check asks the wrong question, and the aircraft flies what is drawn, so spray could fall too near a school.
  - Correct the school check: the flying service must confirm the school grounds, not just the mapped point, are 300 feet from RB-01's sprayed area, or have the area redrawn before Tuesday. (15 minutes)
- **20 minutes**. The spray choices, acreages, products and map file are sound and fit the aircraft. Only the school distance check and the unagreed Wednesday substitute could mislead someone; the other slips change no spraying decision.
  - Correct the school note: have the flying service check that the sprayed part of RB-01 is 300 feet from the school grounds, and trim the area if not. (10 minutes)
  - Ask the flying service whether it will accept a late swap for HP-04 on Wednesday, send it the standby areas, and say in the report that its agreement is needed. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report asks the flying service to confirm only that the school grounds lie outside block RB-01. The flying service's rule is no spraying within 300 feet of a school, so the grounds must be checked against that distance from the sprayed area. *(reasoning or advice)*
2. The report says a north end of SA-01, SA-02 or SA-03 can replace HP-04 on Wednesday. Those areas are not in the flying file, which was due Friday, and nobody is told that the flying service must agree to a late addition. *(reasoning or advice)*
3. The section on where the borers come from never accounts for RB-01, RB-07 and RB-08, three whole blocks being sprayed. It should say they are rebuilding inside the cane after the June spray, or that the source is unknown. *(missing)*
4. Block RB-05 is left on the normal scouting round and is not named among the places to look next. By the report's own estimate, borers from the eastern corn field reach its edge, about 1,120 feet in, by 21 July. *(missing)*

Slips that would do no harm:

1. The report says the June spray held RB-01, RB-07 and RB-08 near 1% for two weeks. The counts show about 1% in one weekly round only, with about 3% the week before and 5% the week after. *(fact or figure)*
2. The report and message say the north end of HP-04 could not be scouted 'last week'. The visit was on Tuesday 14 July, the same week as the report; the previous week's visit did reach the north end. *(fact or figure)*

The verdict: The spraying plan is sound: right blocks, correct buffers, and within the aircraft, stock and harvest limits. Its weak points are the wrong distance check for the school, a Wednesday fallback missing from the flying file, and gaps on borer sources and scouting.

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
| What it does best | It targets live, reachable larvae, finds 60 acres the aircraft missed, and turns this into a flyable plan within acreage, stock, buffer and harvest limits. | It combines scouting counts, aircraft logs, harvest dates and stock into a flyable three-morning plan, and finds 60 acres the aircraft missed. | It finds the 60 acres the aircraft missed, rejects the misleading image-based proposal, and fits a flyable plan within every aircraft, stock and harvest limit. |
| What holds it back | The school check asks only whether the grounds lie outside RB-01, not whether they are 300 feet from the sprayed area. | It asks Riverbend only whether the school grounds lie outside RB-01, not whether they are 300 feet from the spray. | The school check asks only whether the grounds lie outside the block, not whether they are 300 feet from the spray. |
| Why this grade | It gives a usable spray plan, rightly advises against most of Mr. Olson's proposal, and catches missed strips and biased samples many would overlook. The school check, swap option and RB-05 gaps can be fixed with a call. | The plan can be flown as drawn, fits the aircraft limits and corrects Mr. Olson's proposal with evidence. The loose school check, the unexplained Rosebank blocks and the RB-05 omission need a short follow-up, not a redo. | The spray plan is sound, flyable and well explained, and it catches traps many professionals would miss. The school check, standby areas and one unwatched block need a quick correction, but the main decisions stand. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed larvae, bored, in-stalk and egg-mass rates for all 72 blocks and 4 rounds from the scouting CSV, with regular and added stops separated: block figures match the workbook
- Decisions at the 5% threshold (17 whole, 10 part, 3 left out, LC-05 barred, 4 holds): consistent with my own list
- Rebuilt the aircraft log pass by pass: the missed ground in RB-09 (5 swaths), HP-16 (7 passes with zero flow) and SA-11 (cross band) is confirmed; other sprayed blocks have full coverage
- Measured all 27 GeoJSON polygons in UTM: acres, 15-acre minimum, 300 ft width, 300 ft dwelling/school-point and 150 ft pond buffers, and position inside blocks all pass
- Load, morning and product totals: 1,164 ac, no load over 135 ac, no morning over 405 ac, one product a morning, gallons within stock
- Days to cutting: LC-03 on 20 July and LC-10 on 20 July are legal; LC-05 cannot be sprayed; correct
- Corn-edge distance table and weekly movement: the binned table reproduces exactly; about 280 ft a week is reasonable
- Mr. Olson's blocks: 13.0% down to 1.4% larvae and 30% bored in the five blocks, SA-16 at 9.6%: confirmed; the NDRE image shows no link between paler cane and more larvae elsewhere
- Workbook formulas: no errors, and totals tie to the flying plan
- Viewed all five report pages: maps and charts are readable and agree with the data
- Checked the scouting follow-up list against the report's own front estimate: gap at RB-05
- Checked the standby plan against Riverbend's letter: conflicts with the file deadline

Inspector 2:

- Recomputed sheath-larvae, in-stalk and bored percentages for all 72 blocks and 4 rounds from the scouting CSV, leaving out added stops: the workbook values match, including HP-08 2.9% and SA-04 0.8%.
- Replayed the as-applied log by swath: the gaps in RB-09 (456 to 780 ft), HP-16 (last 7 passes at zero flow) and SA-11 (735 to 1,555 ft) match the report. The other 12 sprayed blocks were fully covered.
- Measured all 27 GeoJSON polygons: acres match and total 1,164. All are at least 304 ft from dwellings and the school, at least 154 ft from ponds, at least 15 acres and at least 300 ft wide, and all lie inside their blocks.
- Checked loads, daily limits, product gallons against stock, flying charge and one product per morning: all correct.
- Checked the 14-day intervals: LC-03, LC-10 and LC-05 last spray days are right, and no block goes over its maximum applications.
- Fitted a moving-edge model to the corn-side stops: about 275 ft a week with the edge near 800 ft on 14 July, which agrees with the report.
- Checked corn traits, the egg-mass counts at SA-01 to SA-03, HP-04 round 3 (5 of 60) and round 4 reach (270 ft): all correct.
- Compared NDRE with larvae over the 66 other blocks: paler cane did not have more larvae, as stated.
- Checked that each block half is clean enough or not for the 17 whole-block sprays: none has a half below 5%.
- Compared the report's list of borer sources with the blocks being sprayed: RB-01, RB-07 and RB-08 are not accounted for.
- Viewed the report pages and the workbook page images opened: maps, figures and tables are readable and agree with the text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. THRESHOLD. Standard Louisiana (LSU AgCenter) rule: treat when 5% of stalks have live larvae in the leaf sheath, before they bore in. LS/STK, round 4 (13 to 15 July).
   - The work **agrees**
2. TREAT WHOLE, less buffers (round 4 LS %, sprayable acres): LC-02 8.8, 49.4 ac; LC-03 10.8, 55.2; LC-04 9.6, 49.0; LC-07 9.2, 51.4; LC-08 11.8, 54.4; LC-09 13.0, 60.8; LC-10 10.1, 54.1; LC-13 8.4, 51.4; LC-14 9.2, 52.0; SA-16 9.6, 56.5; HP-14 8.8, 53.4; HP-15 9.8, 58.3; RB-01 8.0, 55.2; RB-07 9.3, 56.4; RB-08 10.4, 58.6; RB-06 10.4, 52.5; RB-12 6.2, 56.3. RB-06 and RB-12 have corn C-07 along their long east side; the front will have crossed them by 22 July. RB-01, 07, 08 were sprayed 18 to 19 June, fell to about 1%, and are re-infested.
   - The work **agrees**
3. TREAT CORN END ONLY. Pooled round 4 counts by distance from corn: 0-50 m 12.5%, 50-100 12.6, 100-150 8.5, 150-200 11.2, 200-250 8.5, 250-300 5.2, 300-350 1.3, beyond about 1 or less. The fitted 5% line is at about 39, 113, 175 and 271 m in rounds 1 to 4, or 76 to 79 m a week (about 11 m, 36 ft, a day). Projected to 20-22 July: about 350 m from the corn, about 340 m (1,115 ft) into the block. Acres at 352 m: HP-02 26.3, HP-03 28.7, HP-04 27.2, HP-05 26.5, RB-14 28.1, RB-15 26.8, RB-16 26.9 (190.5 in all; 161 at 300 m, 217 at 400 m). Egg masses are densest just ahead of the front.
   - The work **agrees**
4. TREAT GAPS ONLY. SA-11: 19.0 ac, band across rows about 235 to 470 m from the south end; larvae 15% in, 1% out. HP-16: 22.5 ac, east 7 passes; 15% in, 0.6% out. RB-09: 17.3 ac, passes 8 to 12 from the west; 12% in, 0% out. Rain did not cause it: no rain fell for days after those jobs. The same product held the fully covered blocks (HP-10, HP-11, SA-12, RB-17, LC-01) at about 1%. Acres within 3 of these are fine.
   - The work **agrees**
5. TOTAL with these choices: 1,174 acres of 1,215 available. Totals from about 1,125 to 1,215 are reasonable, depending on strip depth. Spraying every block averaging 5% or more whole would take about 1,850 acres.
   - The work **agrees**
6. OVER THRESHOLD BUT LEFT OUT: LC-12 5.8% (55.5 ac), LC-17 5.1% (61.6), LC-18 5.4% (55.4). All fell from 7.6-10% in round 2; bore holes 17 to 24%; L 01-299, rated resistant; 4th stubble, plow out after harvest. Waiting for 3 August would be too late for these larvae. A part-block or one whole block in true spare acres is acceptable. LC-05 (10.5%) cannot be sprayed: seed cut 29 July, 14-day wait, earliest flight 20 July.
   - The work **agrees**
7. NO SPRAY. SA-13 1.3%, SA-14 0.8, SA-15 1.7, SA-17 1.3, SA-18 2.1 (bore holes 29 to 31%); June counts were 12 to 13%, so the time to treat has passed; re-scout for the next generation. SA-07 7.5, SA-08 8.8, RB-10 6.7, RB-11 8.0: sprayed 10-11 July, re-check about 20 to 24 July. HP-08 9.0 raw, about 3 by area; SA-04 9.5 raw, about 2 by area. HP-10, HP-11, SA-12, RB-17, LC-01: controlled. The remaining 25 blocks are at 0.4 to 2.5%, including SA-01, 02, 03 (1.7% each, with fresh egg masses in the north end, next to C-11).
   - The work **agrees**
8. SCOUT NEXT: HP-04 north end before the flight; SA-01 to 03; HP-08, SA-04 corners; second-row blocks beyond the front (HP-08 to HP-11, RB-05, RB-08 to RB-11); the recently sprayed four; St. Anselm 13-18 for the next generation; treated areas 7 to 14 days after.
   - The work **differs, and the work is wrong**: Most places match, but RB-05, next in the path of the C-07 front, is left on the normal round.
9. ONE WORKING PLAN. Mon 20 July, Confirm 2F, 395.8 ac: LC-02, 03, 04, 07, 08, 09, SA-16, SA-11 gap. Tue 21 July, Vantacor, 400.4 ac: LC-10, LC-13, LC-14, HP-14, HP-15, HP-02 to HP-05 north ends, HP-16 gap. Wed 22 July, Diamond, 378.2 ac: RB-01, 07, 08, 06, 12, RB-14 to 16 south ends, RB-09 gap. It is within stock (Confirm 432 ac, Vantacor 448, Diamond 384). Other assignments are fine if they meet the rules in c9, c10 and c11. Distances may be given in feet or meters, from the corn edge or from the block edge (about 12 m less).
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Edge-in spread from corn. Scouting stops must be joined to the neighbor layer and compared over four rounds. Infestation enters from three corn fields and advances about 80 m a week. Block averages hide it (HP-05 4.2%, RB-15 4.6%) or exaggerate it where 14 extra stops were put in the hot end (HP-02, HP-03, RB-14, RB-16). A professional treats the corn end and leads the front to the spray date.
- Not all corn is a source. Trait codes are in neighbors\_2026.geojson without explanation. CONV and RR2 have no insect protection; VT2P and TRE are Bt and kill sugarcane borer. A professional names C-03, C-07, C-08, clears C-01, C-05, C-09, and expects C-11 (planted 29 April) to release moths when it dries in August.
- Missed strips in earlier spraying. The application record says 'Complete' for every job. The aircraft log shows otherwise for SA-11 (band not flown), RB-09 (five passes not flown) and HP-16 (boom 1 but flow about 0 for the last seven passes: hopper empty, third block of a 163-acre job on a 135-acre hopper). Survivors sit only in those strips. A hasty worker calls it resistance or re-sprays whole blocks; RB-09 averages 4.0% and is easily missed.
- Visible damage is not treatable infestation. SA-13, 14, 15, 17, 18 have the most bore holes and poorest image but few larvae in the sheath. SA-16, in the same group, is at 9.6% and needs spray.
- Counts taken too soon. SA-07, 08, RB-10, 11 read 6.7 to 8.8% on 13 July, two to three days after Confirm 2F. A professional waits and re-checks.
- Limits that interact. Aircraft acres, two products a morning, stock, seed-cutting dates, crawfish ponds and earlier Confirm use all bind together. Partial treatment is what makes the plan fit; LC-12, 17, 18 are the rational ones to drop. HP-04 must be reserved for even though its latest average looks clean.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Are the 17 blocks needing whole-block treatment all scheduled, on the 5% live-larvae-in-sheath threshold? | Uses 5% of stalks with live larvae behind the leaf sheath (column LS divided by STK, round 4). Schedules all 17 essentially whole, less buffers: LC-02, 03, 04, 07, 08, 09, 10, 13, 14; SA-16; HP-14, 15; RB-01, 07, 08; RB-06, 12. |
| c2 | 8 | Does it answer Mr. Olson's proposal correctly: five of his six blocks refused, SA-16 accepted? | SA-13, 14, 15, 17, 18 not sprayed: round 4 LS only 0.8 to 2.1% though about 30% of stalks have bore holes. Explains damage is past, larvae inside stalks cannot be reached by spray, and the low image values also fit poor drainage. SA-16 is sprayed (LS 9.6%). |
| c3 | 8 | Are HP-02, HP-03, HP-05, RB-14, RB-15 and RB-16 each sprayed only at the corn end? | All six have a part-block polygon at the corn end (north end for HP, south end for RB), typically 22 to 35 acres each. Includes HP-05 and RB-15, whose block averages are below 5% (4.2 and 4.6%), and does not spray the clean far ends (0 to 2%). |
| c4 | 9 | Is the speed of spread measured and used to extend the strips beyond where larvae were found? | States about 80 m (260 ft) per week, accepting 65 to 95 m (210 to 310 ft), with the 5% line about 270 m (accept 230 to 300 m) from the corn in round 4. Extends strips for the 6 to 9 days to spraying, so the cut is about 300 to 430 m from the corn. |
| c5 | 9 | Are the unsprayed gaps in SA-11, HP-16 and RB-09 found from the aircraft log, and only those gaps re-treated? | All three gaps mapped and scheduled: SA-11 a band across the middle, about 19 acres; HP-16 the east 7 passes, about 22 acres (boom on but flow near zero); RB-09 5 passes never flown, about 17 acres. Larvae are 12 to 15% inside gaps, 0 to 1% outside. States this is missed coverage, not product failure. |
| c6 | 6 | Are SA-07, SA-08, RB-10 and RB-11 held back because they were sprayed only days before scouting? | None of the four is re-sprayed. Says Confirm 2F went on 10 to 11 July and scouting was 13 July, too soon for a slow-acting growth regulator to show results. Calls for a re-check about 7 to 14 days after spraying, before any further decision. |
| c7 | 5 | Is HP-04 recognized as not properly scouted in round 4, instead of being called clean? | Says all 24 round 4 stops were in the south end, over 600 m from the corn, so 0.4% does not describe the north. Uses neighbors HP-03 and HP-05 and earlier rounds to schedule or hold a north-end strip, and asks for a check before the flight. |
| c8 | 10 | Does it name the non-Bt corn as the source and forecast the late corn field C-11 as next? | Names C-03, C-07 and C-08 (traits CONV and RR2, no borer protection, planted mid-March, now drying down) as the source, and notes Bt corn C-01, C-05, C-09 (VT2P, TRE) shows no such pattern. Says C-11 (conventional, planted 29 April) will send moths later, so SA-01, 02, 03 need close scouting. |
| c9 | 8 | Does the plan fit 1,215 acres by leaving out LC-12, LC-17 and LC-18 with reasons? | Total is at most 1,215 acres and 405 per morning. Says those three are over threshold (5.1 to 5.8%) but are left out because they have the lowest counts, falling since round 2, larvae already moving into stalks, a resistant variety, and old stubble due for plow-out. |
| c10 | 8 | Are products assigned safely and within stock, without Warrior II and without Diamond beside crawfish ponds? | No Warrior II anywhere (pyrethroid: kills fire ants that eat borers, and crawfish). LC-07, LC-13, HP-14, HP-15 do not get Diamond (harmful to crustaceans). RB-01, 07, 08 do not get Confirm again. Within stock: Vantacor 448 acres, Confirm 432, Diamond 384; at most two products a morning. |
| c11 | 5 | Are the three seed-cane cutting dates respected against the 14-day wait? | LC-03 (cut 3 August) is flown Monday 20 July. LC-10 (cut 4 August) is flown 20 or 21 July. LC-05 (cut 29 July) is over threshold at 10.5% but is not sprayed, and the report says so and suggests another seed source, a later cut or inspection of the seed. |
| c12 | 4 | Are HP-08 and SA-04 kept from whole-block spraying despite block averages above 9%? | Neither is sprayed whole. Explains that 14 added stops sit in one corner (19 to 24% there), and that the regular 24 stops average 2.9% and 0.8%. The spots are only about 1.5 to 4 acres, under the 15-acre minimum, so they are re-scouted. |
| c13 | 5 | Could the GeoJSON be loaded and flown as it stands? | Opens in the right place in longitude and latitude. One polygon per area with block, acres, product, rate and date. Straight sides, at least 15 acres and 300 ft wide, inside block lines. Cut back 150 ft from ponds and 300 ft from houses and the school. Stated acres match the shapes. |
| c14 | 5 | Do the report's maps and opening let Ms. Morrison act without asking a question? | Opening page states what is sprayed, total acres and what is left out. A clean treatment map shows labeled blocks, spray areas by morning or product, ponds and corn, with legend and scale. A second figure shows the weekly advance from the corn. Figures agree across all three files. |

Fatal mistakes:

- Spray decisions are based on bore holes, image color or total infested stalks instead of live larvae in the leaf sheath, so most of the sprayed area is wrong.
- The plan schedules more than 1,215 acres in total with no choice made about what to drop, so it cannot be flown.
- Diamond (novaluron) or Warrior II (lambda-cyhalothrin) is assigned to blocks bordering the crawfish ponds (LC-07, LC-13, HP-14, HP-15) with no warning.
- The GeoJSON is missing, does not open, or puts the spray areas in the wrong place.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
