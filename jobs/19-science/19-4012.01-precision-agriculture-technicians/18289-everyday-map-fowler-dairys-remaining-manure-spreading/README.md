# Map Fowler Dairy's remaining manure spreading ground

[All jobs](../../../README.md) › [Science](../../README.md) › [Precision Agriculture Technicians](../README.md) › everyday assignment for O\*NET task 18289

> **O\*NET task:** Create, layer, and analyze maps showing precision agricultural data, such as crop yields, soil characteristics, input applications, terrain, drainage patterns, or field management history.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Layer setbacks, soils, slope, drainage and prior application into field maps showing a dragline crew where manure can still be spread, with acres and gallons. |
|:---|:---|
| Employer (invented) | Shakey River Nutrient Services LLC, Stephenson, MI |
| To hand over | Seven-page PDF map set and zipped shapefile of open ground |
| Time a person needs from scratch | **10 hours** (three estimates: 9, 10, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#fowler-dairy** · Tuesday, November 10, 2026
>
> **Vincent Day** 7:52 AM  
> Soo-ah, need spread maps for Fowler before the crew goes back in. Dragline sets up Wed the 18th, everybody's home from deer camp by then
>
> **Vincent Day** 7:54 AM  
> one PDF, letter landscape, it lives in the cabs. Whole farm on page 1, then a page per field. Show where they can spread, where they can't and why, what's already covered, contours, where the water runs
>
> **Virginia Gutierrez** 7:58 AM  
> Rates, setbacks, no-go ground and map colors are all on my sheet (Fowler_spread_sheet_rev3.pdf). I redid it yesterday so use that one. Layers and the lidar DEM are in the folder with it
>
> **Kenneth Espinoza** 8:03 AM  
> Long 60 we got the west side done Oct 8 til the rain ran us off. monitor log is in there. map should just leave us the rest
>
> **Kenneth Espinoza** 8:04 AM  
> and send me the open ground as a shapefile for the display. zipped, WGS84, one shape per field with field name, rate and acres on it. no slivers pls, last one had me chasing confetti
>
> **Vincent Day** 8:11 AM  
> page 1 also needs a table, in Virginia's pump order: total ac, ac out, ac done, ac left to spread, gal/ac, gallons, running total
>
> **Vincent Day** 8:12 AM  
> Gary stuck the pit yesterday, 2.1 million gal has to come out. Put on there whether it all fits and if it doesn't how many gallons we're stuck with. he'll have to find me more ground
>
> **Vincent Day** 8:13 AM  
> Gary's here Friday at 1 so I need it by noon Friday. in meetings til 11, just go

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Fowler\_DEM\_5m.asc](inputs/Fowler_DEM_5m.asc) · ASC file, 697 KB
- [Fowler\_DEM\_5m.prj](inputs/Fowler_DEM_5m.prj) · PRJ file, 1 KB
- [Fowler\_layers.zip](inputs/Fowler_layers.zip) · ZIP archive, 15 KB
- [Fowler\_spread\_sheet\_rev3.pdf](inputs/Fowler_spread_sheet_rev3.pdf) · PDF, 5 KB
- [Long60\_asapplied\_2026-10-08.csv](inputs/Long60_asapplied_2026-10-08.csv) · CSV table, 183 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Fowler\_open\_ground\_WGS84.zip](output/Fowler_open_ground_WGS84.zip) · ZIP archive, 11 KB
- [Fowler\_spread\_maps\_2026-11.pdf](output/Fowler_spread_maps_2026-11.pdf) · PDF, 864 KB

Fowler\_spread\_maps\_2026-11.pdf (the first 4 of 7 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="Fowler_spread_maps_2026-11.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Fowler_spread_maps_2026-11.pdf, page 2" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="Fowler_spread_maps_2026-11.pdf, page 3" width="420"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="Fowler_spread_maps_2026-11.pdf, page 4" width="420"></a>

Covering note. The graders had it too.

> Vincent, the Fowler spread maps are done, and Kenneth's shapefile is with them.
>
> **The pit does not all fit. We're stuck with 258,000 gal.** Gary stuck 2,100,000 gal, and the open ground takes 1,842,000. To place the rest he needs about 28.7 more open acres at 9,000 gal/ac, or 51.6 at 5,000, after setbacks.
>
> | Pump order | Field | Ac left to spread | Gallons | Running total |
> |---|---|---|---|---|
> | 1 | Long 60 | 35.0 | 350,000 | 350,000 |
> | 2 | Creek Bottom | 55.6 | 500,000 | 850,000 |
> | 3 | Home 40 | 36.3 | 327,000 | 1,177,000 |
> | 4 | Ridge | 40.4 | 283,000 | 1,460,000 |
> | 5 | North Hay | 36.0 | 180,000 | 1,640,000 |
> | 6 | Lavigne | 40.4 | 202,000 | 1,842,000 |
>
> **Before you see Gary Friday**
> - I took the 2.1 million as what's in the pit now, after the Oct 8 pumping. The monitor log shows about 260,000 gal already went on Long 60, and I did not subtract it again.
> - The 1,842,000 has no cushion. It assumes every open acre gets covered at full rate, so any ground you skip for wet spots adds to the 258,000.
>
> **For the crew**
> - **Long 60:** 25.7 ac are covered. The last pass quit about 930 ft north of the south field line.
> - **North Hay:** the muck cuts off 1.1 open acres in the southwest corner. I counted it, and it looks reachable from Bergson Rd. If you skip it, that's about 5,000 gal more left over.
> - **Creek Bottom:** the west tile inlet was capped in 2024, so it has no setback. The east one does.
> - **Leftovers:** ground too small or narrow to spread is hatched white on the maps and counted as out. Virginia's sheet doesn't give it a color.
>
> **Kenneth:** the shapefile has one shape per field, six in all, with name, rate and acres. Long 60 and North Hay each have two pieces under one record. The smallest piece anywhere is 1.1 ac, so no confetti. I read the file back and it checked out, but I couldn't try it on your display, so load it before the 18th.
>
> Files are in output/:
> - Fowler_spread_maps_2026-11.pdf
> - Fowler_open_ground_WGS84.zip

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the acres and open-ground shapes from the source files and they match; gallons and the 258,000 shortfall follow. The one stray setback label sits on ground correctly shown as open and changes nothing the crew does.
- **Nothing** (counts). Acres, gallons, the shortfall, no-go areas and the display file all match the source data when recalculated. One stray setback label on the Ridge page points at open ground, but colors, acres and the display file there are right.
- **Nothing**. Acres, gallons, the pit shortfall and the display file all match my own check against the source files. The one stray setback label on Ridge points at a corner correctly colored open, and changes no acres or gallons.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The Ridge page labels a 50 ft creek/drain setback at the southeast corner, and its note says the creek setback falls at both south corners. That corner is over 60 ft from both, so it is open; only the southwest corner has one. *(fact or figure)*

The verdict: The maps, acres, gallons and display file check out against the source data, and the 258,000 gallon shortfall is right. The one slip is a setback label and note at Ridge's southeast corner, where none applies; no acres or gallons change.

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
| What it does best | Acres, setbacks, no-go ground and gallons are right and tie together, and page 1 plainly says the pit is 258,000 gallons over. | Acres, gallons and the 258,000-gallon shortfall are correct and easy to find, on clean cab-ready maps that follow the spread sheet's rules. | It answers the pit question outright, 258,000 gallons over, and backs it with clean field maps that label every no-go area with its reason. |
| What holds it back | The Ridge page labels a creek and drain setback at the southeast corner where none applies, and the whole-farm map is crowded with labels. | The Ridge page labels a creek and drain setback at the southeast corner where none applies. | The Ridge page labels a creek and drain setback at the southeast corner where none applies, which could briefly puzzle a driver. |
| Why this grade | Everything asked for is there and correct: clear cab maps, the pump-order table, the pit shortfall with extra acres needed, and a clean display file. The one stray setback label changes no acres or gallons. | Everything requested is there: seven clear maps, the pump-order table, the pit answer and a clean display file. The numbers hold up, and the one mislabeled corner would not change what the crew does. | Every requested map, table and display file is there, the acres and gallons hold up, and traps such as the capped inlet and wider broadcast setbacks were handled. The only confirmed slip is one harmless label. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The maps, table, pit answer and display file cover everything asked. The one confirmed slip is a stray setback label on a corner correctly colored as open; acres and gallons are unaffected, and at worst a driver skips a tiny corner.
- **Nothing** (counts). The maps, acres, gallons, pit shortfall and display file agree with each other and follow the spread sheet. One setback label points at a corner that is actually open, but the map colors it correctly and no figures change.
- **Nothing**. The acres, gallons, pit shortfall and display file agree with each other and follow the rate sheet. One stray setback label on the Ridge map points at open ground, but the colors and totals there are right.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The Ridge page says the creek setback touches both south corners and points a "Creek / Drain 50 ft" label at the southeast one. That corner is over 60 ft from both, so it is open ground, as the map's green shows. Acres and gallons are unaffected. *(fact or figure)*

The verdict: The maps, acres, gallons and shapefile hold up against the source files, and the 258,000-gallon shortfall is right and prominent. The only error found is a label and note on the Ridge page showing a setback at a corner that has none.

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
| What it does best | Page 1 settles the manager's question at once: the pit does not fit, 258,000 gallons are left, and this many more acres are needed. | Acres, gallons and the 258,000-gallon shortfall are right, and the cab maps plainly show where to spread, where not to, and why. | Correct acres and gallons, with a plain answer that 258,000 gallons will not fit and how much more ground is needed. |
| What holds it back | The Ridge page labels a creek and drain setback at the southeast corner, where the ground is actually open. | The Ridge page labels a setback at the southeast corner where none applies, which could briefly puzzle a driver. | The Ridge page labels a creek and drain setback at the southeast corner where none applies, which could briefly puzzle the crew. |
| Why this grade | Every map, table and shapefile asked for is there, follows the current rate sheet and is easy to read in a cab. The acres and gallons hold up, and the one mislabeled corner changes nothing. | Everything asked for is there and the numbers hold up. The maps are easy to read in a cab, the shortfall is stated up front with the extra acres needed, and the only slip is one harmless label. | Everything asked for is there and the numbers hold up. The maps are easy to read in a cab, the display file is clean, and the note flags the right cautions. The one wrong label changes no acres or gallons. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt open ground for all six fields from the layers, DEM and monitor log using the Rev. 3 rules. I got 35.0, 55.5, 36.3, 40.4, 36.0 and 40.4 ac against 35.0, 55.6, 36.3, 40.4, 36.0 and 40.4 handed in. The Creek Bottom gap is rounding (55.54 vs 55.55).
- Overlaid the submitted shapes on mine. They differ by no more than 0.3 ac on Ridge, 0.16 ac on Lavigne (both from smoothing the slope patches) and 0.03 ac or less elsewhere.
- Submitted open ground does not fall in setbacks, muck, shallow bedrock or covered ground beyond about 0.003 ac.
- Checked injected and broadcast setbacks by field, the capped west inlet, Gary's own house exemption, and the Reynolds and Little wells and houses. All were applied correctly.
- Slope over 9 percent from the DEM came to 5.3 ac on Ridge and 1.8 ac on Lavigne, against 5.4 and 1.9 shown. The small difference fits the smoothing asked for.
- Monitor log: 259,826 gal applied, which supports the message's 260,000. The last pass stopped about 927 ft north of the south line, against 930 stated. The covered swath is about 25.3 to 25.7 ac depending on how pass ends are treated, against 25.7 shown.
- Page 1 table: every row, column total, gallon figure and running total adds up. The total of 1,842,000 gal, the 258,000 gal shortfall, and the 28.7 ac and 51.6 ac needed are all right.
- Ran flow accumulation on the DEM at the 5 ac threshold. The paths match the maps, and the 49, 36 and about 90 ac drainage figures are confirmed.
- Redrew 2 ft contours from the DEM in feet. The shapes and the labels I compared match the maps.
- Measured the scale bars on all seven pages against field dimensions. All are correct.
- Shapefile: six records in WGS84, with field name, rate and acres. Geometry is valid, ring direction is correct, the smallest piece is 1.09 ac, and there are no slivers.
- Looked at all seven pages: letter landscape, pump order correct, colors as the sheet asks, reasons labeled, north arrow and scale in feet present, nothing important unreadable.

Inspector 2:

- Rebuilt open ground for all six fields from the layers, DEM and monitor log. I got 34.99, 55.54, 36.28, 40.52, 36.01 and 40.45 ac, against 35.0, 55.6, 36.3, 40.4, 36.0 and 40.4 handed in. All agree within rounding or slope-smoothing choice.
- Field totals from the shapes (64.9, 58.9, 39.3, 46.0, 41.2, 51.5 ac), acres out, gallons, running totals and farm totals all check.
- Pit check: 2,100,000 less 1,842,000 is 258,000 gal. That is 28.7 ac at 9,000 gal/ac or 51.6 ac at 5,000. Correct.
- Monitor log: 259,826 gal applied. The last pass stopped 927 ft north of the south field line. Covered ground is about 25.3 to 25.7 ac depending on how pass ends are treated. All consistent with the work.
- Setback distances by method, the capped west inlet, Gary's own house exemption, bedrock under 20 in, muck and slope over 9% were all applied per Rev. 3.
- Shapefile: WGS84, six valid records with name, rate and acres. Geometry matches my open ground, does not materially overlap setbacks, no-go or covered ground, and its smallest piece is 1.1 ac.
- Flow accumulation from the DEM: about 91 ac in Creek Bottom, 49 ac in Home 40 and 36 ac in North Hay. These match the notes, and the drawn paths match mine.
- PDF is 7 pages, letter landscape. Scale bars on all pages agree with field widths, and contour labels agree with the DEM in feet.
- Measured every Ridge field corner to the creek and drain centerlines. The southeast corner is outside both 50 ft setbacks, which contradicts the page 5 label and note.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Open acres left to spread, by field: Long 60 about 35.0, Creek Bottom 55.5, Home 40 36.3, Ridge 40.5, North Hay 36.0, Lavigne 40.5; about 243.7 ac in all. Field shape less setbacks, shallow bedrock, muck, slope over 9% and ground already covered. Within about 0.5 ac per field is fine because slope smoothing varies.
   - The work **agrees**
2. Field acres from the shapes (not the FSA acres): Long 60 64.9, Creek Bottom 58.9, Home 40 39.3, Ridge 46.0, North Hay 41.2, Lavigne 51.5; total 301.7 ac.
   - The work **agrees**
3. Already covered on Oct 8: about 25.4 ac on the west side of Long 60, from the Applied = 1 log points converted from WGS84 and given a 30 ft swath. The last pass stops part way up the field.
   - The work **agrees**
4. Acres out (setbacks plus no-go, overlaps counted once, dropped leftovers included): Long 60 about 4.5, Creek Bottom 3.3, Home 40 3.0, Ridge 5.5, North Hay 5.2, Lavigne 11.0.
   - The work **agrees**
5. Gallons in pump order with running total: Long 60 350,000; Creek Bottom 500,000 (850,000); Home 40 327,000 (1,176,000); Ridge 283,000 (1,460,000); North Hay 180,000 (1,640,000); Lavigne 202,000 (1,842,000).
   - The work **agrees**
6. The pit does not fit: 2,100,000 gal less about 1,842,000 gal of room leaves about 258,000 gal with no ground (roughly 250,000 to 270,000 depending on smoothing).
   - The work **agrees**
7. What is blocked and why: Home 40 has 3.0 ac of 15 in. bedrock (Summerville); North Hay 5.1 ac muck; Creek Bottom 2.5 ac muck and 0.7 ac around the east inlet (the west inlet is capped, no setback); Ridge 5.4 ac over 9% in two bands on the sides of the hill; Lavigne 5.0 ac shallow bedrock, 1.8 ac steep, and 4.2 ac of broadcast setbacks (creek, drain, Little house and well); Long 60 about 4.0 ac of waterway, drain, inlet, well and house setbacks.
   - The work **agrees**
8. Flow paths with 5 ac or more contributing: besides the mapped waterway in Long 60, an unmapped run goes south through Home 40 and on through Creek Bottom to the creek (about 49 ac draining at the south edge of Home 40, about 91 ac at the creek), and another through North Hay into the west side of Creek Bottom (about 36 ac at the road). Shown as cautions, not taken out of the acres.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
