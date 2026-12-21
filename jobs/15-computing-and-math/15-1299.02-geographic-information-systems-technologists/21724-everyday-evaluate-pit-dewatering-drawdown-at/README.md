# Evaluate pit dewatering drawdown at Stillhouse Plant

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Geographic Information Systems Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 21724

> **O\*NET task:** Perform integrated or computerized Geographic Information Systems (GIS) analyses to address scientific problems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out how far a gravel pit's pumping has lowered the water table and which neighbouring household wells it affects, using well readings and map layers. |
|:---|:---|
| Employer (invented) | Losantiville Stone & Gravel Co., Cincinnati, OH |
| To hand over | Two-figure map PDF, Excel workbook and GeoPackage of contours |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 18) |
| Left for a person after the AI | **5 minutes**, so 99.5% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 5 minutes, 5 minutes, 5 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Randy Rose, GIS Supervisor <rrose@losantivillesg.com>  
> **Sent:** Monday, November 9, 2026 8:12 AM  
> **Subject:** FW: Stillhouse October round, drawdown evaluation
>
> This one's yours. Files attached. Follow Section 6 of the monitoring plan for the method. It also has what goes on the figures and in the tables. Send direct to Silvia by end of day Thursday, copy me.
>
> Hand over three files:
>
> - Figures 1 and 2 in one PDF, 11x17
> - Tables 1 and 2 in one Excel workbook
> - The contours and the 1-ft cone polygon in one GeoPackage
>
> Randy
>
> ---
>
> **From:** Silvia Whitfield, Senior Hydrogeologist <swhitfield@losantivillesg.com>  
> **Sent:** Friday, November 6, 2026 4:47 PM  
> **To:** Randy Rose  
> **Cc:** Jean Marshall  
> **Subject:** Stillhouse October round, drawdown evaluation
>
> Randy,
>
> The October water levels at Stillhouse are in and checked. I need the annual drawdown evaluation, October 2026 against the October 2019 baseline. Jean puts it in the annual permit report to ODNR, so the figures and tables need to be ready to insert.
>
> What I have to be able to answer from it:
>
> 1. How far does the 1-ft drawdown line reach past our permit boundary, and where is it farthest out?
> 2. Which domestic wells are inside the cone, and how much drawdown does each one have?
> 3. Which domestic wells have less than 10 ft of water over the pump, in the cone or not?
>
> Attached:
>
> - Gauging export, all rounds since October 2019
> - Monitoring network register, with locations and survey history
> - ODNR well log pull for the domestic wells
> - Base layers (permit boundary, pit pond from the October 13 drone flight, aquifer limit, river, roads)
> - Section 6 of the monitoring plan
>
> MW-16 didn't get measured in October because the gate was locked. Go without it.
>
> Thanks,  
> Silvia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [GW\_Monitoring\_Plan\_Rev3\_Section6.pdf](inputs/GW_Monitoring_Plan_Rev3_Section6.pdf) · PDF, 6 KB
- [domestic\_wells\_ODNR\_logs.csv](inputs/domestic_wells_ODNR_logs.csv) · CSV table, 2 KB
- [gauging\_export\_2019Q4-2026Q4.csv](inputs/gauging_export_2019Q4-2026Q4.csv) · CSV table, 27 KB
- [monitoring\_network\_register.xlsx](inputs/monitoring_network_register.xlsx) · Excel workbook, 10 KB
- [stillhouse\_base\_layers.gpkg](inputs/stillhouse_base_layers.gpkg) · map data, 80 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Stillhouse\_2026-10\_Contours.gpkg](output/Stillhouse_2026-10_Contours.gpkg) · map data, 184 KB
- [Stillhouse\_2026-10\_Figures\_1-2.pdf](output/Stillhouse_2026-10_Figures_1-2.pdf) · PDF, 275 KB
- [Stillhouse\_2026-10\_Tables\_1-2.xlsx](output/Stillhouse_2026-10_Tables_1-2.xlsx) · Excel workbook, 16 KB

Stillhouse\_2026-10\_Figures\_1-2.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Stillhouse_2026-10_Figures_1-2.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Stillhouse_2026-10_Figures_1-2.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> **To:** Silvia Whitfield  
> **Cc:** Randy Rose  
> **Subject:** Stillhouse October round, drawdown evaluation
>
> Silvia,
>
> The October 2026 drawdown evaluation against October 2019 is done, following Section 6 of the monitoring plan. The figures and tables are ready for Jean to insert.
>
> **1. How far does the 1-ft line reach past the permit boundary?**
> - It reaches 1,116 ft, on the west side just past Ferry Landing Rd, between 7498 and 7455 (E 1,321,198, N 442,250).
> - The north side is nearly as far out, at about 1,060 ft.
>
> **2. Which domestic wells are inside the cone?**
>
> There are six, and one of them is our own.
>
> | ODNR log | Address | Drawdown (ft) |
> |---|---|---|
> | 899985 | 7455 Ferry Landing Rd | 2.3 |
> | 740603 | 7540 Ferry Landing Rd | 2.0 |
> | 407293 | 7498 Ferry Landing Rd | 2.0 |
> | 629739 | 7430 Ferry Landing Rd | 1.5 |
> | 998881 | 7384 Ferry Landing Rd | 1.4 |
> | 2061733 | 11475 Plant Rd (our scale house) | 1.3 |
>
> **3. Which domestic wells have less than 10 ft of water over the pump?**
>
> There are two, each with 8.0 ft:
> - **407293, 7498 Ferry Landing Rd, inside the cone.** It had about 10.9 ft in October 2019. Of the 2.9 ft it has lost, 2.0 ft is drawdown from dewatering.
> - **361670, 11274 Stillhouse Rd, outside the cone.** Drawdown there is 0.1 ft. It was already under 10 ft in October 2019, at about 8.9 ft.
>
> **Before this goes to ODNR**
> - **Bedrock wells:** The plan does not evaluate the three shale or limestone wells, so questions 2 and 3 don't cover them. One of them, 499623 at 7391 Ferry Landing Rd, sits inside the 1-ft line on the map. ODNR or the owner may ask about it.
> - **Pump depths:** These come from the original well logs, 1972 for 407293 and 1969 for 361670. I'd confirm both pump settings with the owners.
> - **Precision of the reach:** The west line is interpolated between monitoring wells, and MW-17 and MW-18 have no 2019 reading. A 0.1-ft change in drawdown there moves the line 75 to 85 ft.
> - **MW-16:** It is left out of October 2026 but kept in the 2019 baseline, because it was measured then. Dropping it from both changes the reach by about 1 ft and no well's result.
> - **Survey changes:** MW-7, PZ-2 and SG-2 were re-surveyed after they were installed. I used the elevation in effect on each reading date, and these are shaded in Table 1.
> - **Regional change:** The amount subtracted is 0.87 ft (MW-1 fell 0.85 ft and MW-2 fell 0.89 ft).
>
> The 1-ft cone polygon includes the pit pond and covers 537 acres.
>
> Files are in output/:
> - Stillhouse_2026-10_Figures_1-2.pdf
> - Stillhouse_2026-10_Tables_1-2.xlsx
> - Stillhouse_2026-10_Contours.gpkg

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 5 minutes | 1 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Recalculating the water surfaces from the raw readings gave the same well drawdowns, pump margins and roughly 1,116-foot reach. All three questions are answered, and the figures and tables follow the monitoring plan and are ready to insert.
- **Nothing** (counts). Recalculating the water surfaces from the source data reproduced the contours, the 1,116 ft reach and every well figure. All three questions are answered, and the maps and tables follow the monitoring plan and are ready to insert.
- **Nothing**. I recalculated the water surfaces independently. The 1,116 ft reach, every well's drawdown and the map lines all matched. All three questions are answered, and the figures and tables follow the monitoring plan and can go into the report.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The maps, tables and map data follow the monitoring plan and clearly answer all three questions: how far the cone reaches, which wells are inside it, and which have little water over the pump. Recalculating from the source files gave the same results; no mistakes found.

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
| What it does best | Every water level, drawdown and the 1,116 ft reach matched an independent rebuild, including the re-surveyed wells and replaced river gauge. | Every drawdown, well flag and the 1,116 ft reach reproduces independently from the raw readings, using the correct re-surveyed elevations. | Every survey change, bedrock well and missing reading is handled correctly, and Figure 2 answers all three of the hydrogeologist's questions on one sheet. |
| What holds it back | The location of the farthest reach is shown only by an arrow on the map, not described in words or coordinates there. | It has no short cover note giving Silvia direct answers; she must read them off Figure 2 and Table 2. | The location of the greatest reach is shown only by an arrow on the map, never stated in words such as "west side". |
| Why this grade | All three of the hydrogeologist's questions are answered directly on Figure 2. The numbers hold up when recalculated, the plan's method is followed throughout, and the sheets can go into the permit report as they are. | I recalculated the water surfaces and matched its results throughout. It avoids the traps in the survey history and bedrock wells, answers all three questions on one map, and is ready for the permit report. | It follows the monitoring plan closely, avoids the traps in the data, and has no mistake that matters. The maps, tables and map data can go into the permit report as they are, which few professionals manage first time. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The maps, tables and map data follow the monitoring plan and answer all three questions. The only slips are loose wording in the cover message; the coordinates and map beside it are right, and no result changes.
- **Nothing** (the middle answer). The maps, tables and map data follow the monitoring plan and answer all three questions correctly. The two slips are loose wording in the cover message only; the figure and coordinates show the right place, and no well's status changes.
- **Nothing**. The maps, tables and map data follow the monitoring plan and answer all three questions. The two slips are loose wording in the covering message only. The figures going into the permit report show the right location and results.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. Measure the distance from the farthest point to the road, then reword that sentence in the message to say about 670 ft west of Ferry Landing Rd.
- **5 minutes** (counts). Measure from the farthest point to Ferry Landing Rd on the map, then reword that one line in the message to say about 670 ft west of the road.
- **5 minutes**. Measure from the farthest point to the road on the map, then reword that line of the message to say it lies about 670 ft west of Ferry Landing Rd.

### Confirmed mistakes

Mistakes that matter:

1. The message says the drawdown line is farthest out "just past Ferry Landing Rd". That point is about 670 ft west of the road, more than half of the 1,116-ft reach. The coordinates and Figure 2 show it correctly. *(wording)*

Slips that would do no harm:

1. The message says leaving well MW-16 out of both rounds changes no well's result. The reported drawdown would shift by 0.1 ft at three distant domestic wells, though none would change its in-cone or low-water status. *(fact or figure)*

The verdict: The figures, tables and map data follow the monitoring plan, and their numbers hold up when recalculated, so they are ready to insert. The covering message wrongly places the farthest point just past Ferry Landing Rd; it is about 670 ft beyond.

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
| What it does best | It follows the monitoring plan closely, including survey changes and bedrock exclusions, and answers all three questions directly with figures and tables ready to insert. | It follows the monitoring plan closely, applies re-surveyed elevations correctly, and answers all three questions with report-ready figures, tables and map layers. | It follows the monitoring plan closely, handling re-surveyed wells, bedrock wells and regional change correctly, and answers all three questions directly. |
| What holds it back | The message places the farthest point "just past Ferry Landing Rd" when it is about 670 ft west of the road. | The message puts the farthest point "just past Ferry Landing Rd" when it is about 670 ft west of the road. | The message places the farthest point "just past" Ferry Landing Rd when it is about 670 ft west of it. |
| Why this grade | The maps, tables and map data follow the required method, and the well findings are sound. One loose location phrase in the message needs correcting, but the coordinates and map beside it are right. Useful cautions were added. | The maps, tables and data can go into the permit report as they stand, with traps handled and useful warnings given. One loose location phrase in the message needs correcting, but the coordinates and map are right. | Figures, tables and map data are complete, follow the required method and can go into the permit report. One loose location phrase in the message needs correcting, but the coordinates and Figure 2 show the spot correctly. |

<details>
<summary>1 report that did not hold when checked</summary>

- The message says the north side reaches 'about 1,060 ft'. The submitted 1-ft line reaches about 1,068 ft there, so it should say about 1,070 ft.
  - Dropped: The north lobe peaks at 1,061 ft (E 1,324,600, N 445,500), so "about 1,060" holds. The 1,068 ft point is off the northwest corner.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed every water elevation from the gauging export, using the measuring point in effect on each reading date: all Table 1 elevations match, and the regional change is 0.87 ft.
- Rebuilt both kriged surfaces independently (linear variogram, no nugget, 76 and 131 control points, 50-ft grid): greatest reach is 1,115.7 ft at E 1,321,197.5, N 442,250, and the cone is 536.9 acres. Both match.
- Re-projected all 19 domestic wells and recomputed intake elevation, baseline and current elevation, drawdown, water column, distance to permit and Y/N flags: Table 2 matches.
- GeoPackage: layers are in EPSG:3735 with contour values as attributes. Contour vertices sit on my surfaces within about 0.05 ft, and the cone polygon is identical to mine.
- Figure 1: measured 26 flow arrows against the computed gradient, and all agree within about 1 degree. Posted elevations, labels, legend and scale are correct.
- Figure 2: well symbols, drawdown labels, reach dimension, inset table, heavier 1-ft line and scale are correct and readable.
- Message sensitivity claims: a 0.1-ft change moves the west line 75 to 83 ft, and dropping MW-16 from the baseline changes the reach by about 1 ft. Both are confirmed.
- Message location wording: measured the distance from the farthest point on the 1-ft line to Ferry Landing Rd. It is 666 ft, not 'just past' the road.
- Section 6.7 to 6.9 content and the three requested files: all present.

Inspector 2:

- Recomputed all October 2019 and October 2026 water elevations from the gauging export and survey history, using the measuring point in effect on each date: all match Table 1, including MW-7, PZ-2 and SG-2
- Regional change: MW-1 0.85 ft and MW-2 0.89 ft, average 0.87 ft, matches
- Rebuilt both surfaces by ordinary kriging (linear variogram, no nugget, river points every 250 ft, pond points every 100 ft, 50-ft grid): control counts of 19, 60 and 52 match
- Greatest reach: I got 1,115.7 ft at E 1,321,197.5, N 442,250, against 1,116 ft stated
- Cone area: I got 536.9 acres, matches the polygon and the message
- Reprojected all 19 domestic wells and recomputed pump intake, baseline, current level, drawdown, water column and distance to permit: all match Table 2
- Inside-cone list (6 wells) and low-water-column list (407293 and 361670, 8.0 ft each) confirmed, as are the 2019 columns of 10.9 and 8.9 ft
- GeoPackage: integrity OK, EPSG:3735, contour values as attributes, every contour vertex within 0.05 ft of my surfaces, none inside the pond or outside the aquifer, polygon matches the 1-ft line
- Flow arrows on Figure 1: all 32 point within about 2 degrees of the computed gradient
- Figures: 11x17 landscape, 1 inch = 1,000 ft measures correctly, all plan-required elements present and readable
- Sensitivity claims: a 0.1-ft change moves the west line about 75 to 83 ft; dropping MW-16 from the baseline changes the reach by 1.3 ft and no well's Y/N result
- Side-by-side reach: north side maximum is 1,068 ft, against 'about 1,060 ft' in the message
- Distance from the farthest point to Ferry Landing Rd is 666 ft, against 'just past' in the message

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Regional change is 0.87 ft of decline: MW-1 fell 0.85 ft (481.01 to 480.16) and MW-2 fell 0.89 ft (480.79 to 479.90); the average is subtracted from drawdown everywhere.
   - The work **agrees**
2. Elevations use the measuring point in force on the date. MW-7 (re-surveyed Aug 2022) is 479.01 in 2019 and 472.63 in Oct 2026, net drawdown 5.51 ft. PZ-2 (extended Mar 2024) is 471.16, SG-2 (new zero June 2023) is 473.93 and the pit pond at SG-3 is 464.67.
   - The work **agrees**
3. Control points: 2019 surface uses outwash wells MW-1 to MW-16 plus the river; 2026 uses MW-1 to MW-19 except MW-4 (destroyed) and MW-16 (not measured), plus PZ-1, PZ-2, river and pond edge. MW-5D, MW-9D and MW-12D (bedrock) are tabulated only.
   - The work **agrees**
4. The 1-ft drawdown line is a closed loop around the pit that stops short of the river and valley wall. It reaches farthest past the permit boundary on the west side, about 1,100 ft (1,116 ft by the plan's kriging; roughly 1,050 to 1,180 ft is reasonable), near E 1,321,200 N 442,240. The cone covers about 540 acres including the pond.
   - The work **agrees**
5. Six outwash domestic wells are inside the cone, with drawdown by the plan's kriging: 7455 Ferry Landing 2.3 ft, 7498 Ferry Landing 2.1 ft (2.05), 7540 Ferry Landing 2.0 ft, 7430 Ferry Landing 1.5 ft, 7384 Ferry Landing 1.4 ft, 11475 Plant Rd scale house 1.3 ft. Allow about 0.2 ft for gridding choices.
   - The work **agrees**
6. Two domestic wells have under 10 ft of water over the pump intake: 7498 Ferry Landing Rd (about 8.0 ft, inside the cone) and 11274 Stillhouse Rd (about 8.0 ft, outside the cone, drawdown about 0.1 ft). The next lowest is 7185 Ferry Landing Rd at about 12.3 ft.
   - The work **agrees**
7. Three domestic wells are in bedrock (SH/LS) and are listed but not evaluated: 11361 Stillhouse, 11129 Stillhouse (also outside the aquifer limit) and 7391 Ferry Landing, which plots inside the 1-ft line. The remaining ten outwash wells have 0.5 ft of drawdown or less.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
