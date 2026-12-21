# Map the pipeline right-of-way crop losses

[All jobs](../../../README.md) › [Science](../../README.md) › [Precision Agriculture Technicians](../README.md) › demanding assignment for O\*NET task 18289

> **O\*NET task:** Create, layer, and analyze maps showing precision agricultural data, such as crop yields, soil characteristics, input applications, terrain, drainage patterns, or field management history.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a map set, GIS layers and a memo showing where a buried pipeline is still hurting corn yields, what is owed and what needs repair. |
|:---|:---|
| Employer (invented) | Stafford Meadow Land Restoration, Scranton, PA |
| To hand over | 11x17 PDF map set, GeoPackage or GeoJSON layers, and a two-page Word memo |
| Time a person needs from scratch | **34 hours** (three estimates: 30, 34, 34) |
| Left for a person after the AI | **45 minutes**, so 97.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 45 minutes, 45 minutes, 60 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Victoria Lucas, Stafford Meadow Land Restoration  
> **To:** You  
> **Date:** Monday, March 16, 2026, 8:05 AM  
> **Subject:** Tract 014 map set, need it Thursday
>
> Writing this between the landowner call and the insurance people, so bear with me.
>
> Tract 014 on the Benton Lateral (Carol Mills owns it, Nick Fernandez farms it) is up for its third-year decision. Rachel Simpson at Martins Creek Interstate wants to know three things: is the right-of-way yielding what it should, what do they owe Nick for 2025, and what are we going back to fix. She will close segments and cut a check off what we send her. Ama has the ripper held for the week of April 13 on Yuki's notes and needs something she can work from.
>
> I need three things from you by end of day Thursday:
>
> 1. **Map set, one PDF, 11x17 landscape.** The as-built line, workspace and Exhibit C segments laid over yield, soils, terrain and drainage, what went on the field, and the field's history. Rachel has never set foot on this farm. She should be able to flip through and see why each segment did what it did. Make the last sheet Ama's work sheet: what gets done, where, how and when, with stations and lat/longs.
>
> 2. **The GIS layers behind it.** GeoPackage or GeoJSON, whichever you like, zipped if it is more than one file. Cleaned yield points, segments with their results, anything we are paying for, and the work areas.
>
> 3. **Memo to Rachel, Word, two pages max, for my signature.** Segment by segment: restored or not, why, bushels and dollars, what we do next. Tell her how sure we are. She is sharp but she is a land agent, not an agronomist.
>
> Everything we have on 014 is in the folder. Nick is difficult but he is not a liar, and he will go over the number with a pencil. I am in Harrisburg Tuesday and Wednesday with no signal to speak of, so make whatever calls you need to make.
>
> Thanks,  
> Victoria

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2025\_probe\_and\_soil\_data.xlsx](inputs/2025_probe_and_soil_data.xlsx) · Excel workbook, 12 KB
- [2025\_season\_notes\_014.docx](inputs/2025_season_notes_014.docx) · Word document, 37 KB
- [BL-LA-014\_asbuilt.xlsx](inputs/BL-LA-014_asbuilt.xlsx) · Excel workbook, 13 KB
- [BL-LA-014\_restoration\_agreement\_excerpt.pdf](inputs/BL-LA-014_restoration_agreement_excerpt.pdf) · PDF, 5 KB
- [FW\_014\_ripper\_files\_notes.eml](inputs/FW_014_ripper_files_notes.eml) · email, 3 KB
- [Mills\_farm\_field\_book.xlsx](inputs/Mills_farm_field_book.xlsx) · Excel workbook, 11 KB
- [asapplied\_sidedress\_N\_2025.csv](inputs/asapplied_sidedress_N_2025.csv) · CSV table, 316 KB
- [fields\_asplanted\_2025.geojson](inputs/fields_asplanted_2025.geojson) · map data, 3 KB
- [lidar\_dem\_10ft.asc](inputs/lidar_dem_10ft.asc) · ASC file, 583 KB
- [soils\_clip.geojson](inputs/soils_clip.geojson) · map data, 14 KB
- [yield\_2021\_corn\_30ft\_grid.csv](inputs/yield_2021_corn_30ft_grid.csv) · CSV table, 137 KB
- [yield\_2025\_corn\_points.csv](inputs/yield_2025_corn_points.csv) · CSV table, 1.7 MB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BL-LA-014\_gis\_layers.zip](output/BL-LA-014_gis_layers.zip) · ZIP archive, 488 KB
- [BL-LA-014\_map\_set.pdf](output/BL-LA-014_map_set.pdf) · PDF, 4.3 MB
- [BL-LA-014\_memo\_to\_Simpson.docx](output/BL-LA-014_memo_to_Simpson.docx) · Word document, 40 KB

BL-LA-014\_map\_set.pdf (the first 1 of 10 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="BL-LA-014_map_set.pdf, page 1" width="420"></a>

BL-LA-014\_memo\_to\_Simpson.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="BL-LA-014_memo_to_Simpson.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Victoria,
>
> The map set, GIS layers and memo for 014 are done. The memo is two pages, dated Thursday and ready for you to sign.
>
> **The answer for Rachel:** two segments can close and four can't. Nick is owed **\$1,415.28 for 312.7 bushels**.
>
> | Segment | Yield Ratio | Why | Next |
> |---|---|---|---|
> | 014-1 | 81% | Packed travel lane from the September 2023 ruts | Rip in August |
> | 014-2 | 97% | Natural wet run | Close |
> | 014-3 | 85% | Farm drain cut at 14+62, no repair on record | Reconnect week of April 13 |
> | 014-4 | 68% | Never got sidedress nitrogen | Full nitrogen in 2026 |
> | 014-5 | 99% | Nick's old stone row, already there in 2021 | Close |
> | 014-6 | 85% | Topsoil stripped thin and mixed with rock | Topsoil this fall |
>
> **Before you sign:**
>
> 1. **This overrides Yuki's write-up.** The August probe readings were in dry soil and read the same on and off the right-of-way, so they don't show compaction. Yuki also cleared 014-3 and 014-6, and both fail.
> 2. **Ama should cancel the April ripper by Friday, March 27** to get the \$1,500 back. The rip is now 0.82 acre, not 5.5, and April is too wet. Nick also plans to have oats in there by about April 10.
> 3. **The 014-4 loss traces to our flags.** Lars told Nick to stay out on June 23, and that accounts for \$517.78 of the total. The memo says so plainly. Decide how you want to handle that with Rachel.
> 4. **Check for any repair record on the 14+62 drain.** I found none. Carol's 1987 sketch would also help before the dig.
>
> **Nick's number:** his 25% works out to about \$1,555. The right-of-way was short 16%, but he also lost 105 bushels outside it that he didn't claim. Sheet 9 has the arithmetic line by line. His dry-tank strip and late corn are left out.
>
> **How sure:**
> - **Pass or fail:** solid. The closest segments are about 5 points under the 90% line.
> - **Dollars:** good to about \$150 either way, because 2021 is our only corn map from before construction.
> - **014-4:** some compaction there isn't ruled out, so Ama's sheet has a moist-soil probe check in April.
> - **Topsoil on 014-6:** the volume is a planning figure, with no source or price yet.
>
> I set the drain repair details, rip depths and August dates on Ama's sheet myself, so have her and the Company's rep look them over. I checked the GIS files for errors but haven't opened them in GIS software.
>
> Files are in output/:
> - BL-LA-014_map_set.pdf
> - BL-LA-014_gis_layers.zip
> - BL-LA-014_memo_to_Simpson.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The causes, payment and repair plan hold up against the records, and the memo can be signed. The crew can measure the 100-foot soil holes from the corner points given. The file and wording slips change no decision.
- **Nothing** (the middle answer). The findings, payment and repair plan hold up against the source files. The crew can tape the soil-depth holes from corner points already listed. The other slips change no result, payment or job.
- **Nothing**. The segment decisions, payment and repairs are right and traceable to the files. The crew can tape the soil-depth holes from the mapped corners and pipe. The scale-ticket wording and one supporting map file's blanks change no decision.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **45 minutes**. Work out the roughly 18 hole positions on the three lines, then add their stations and lat/longs to the crew sheet's table and map, the points file and the GIS layer.
- **45 minutes** (counts). Work out station, offset and latitude/longitude for each of the roughly 18 holes, then add them to the crew sheet's map, instructions and point table, and both GIS point files.
- **60 minutes**. Set about 18 numbered hole positions on the three lines, calculate each station and latitude/longitude, and add them to the crew sheet's table and map and both GIS point files.

### Confirmed mistakes

Mistakes that matter:

1. The crew sheet orders soil-depth holes every 100 feet on three lines in segment 014-6 but gives no hole stations or coordinates. The crew lead asked for points to key into her handheld, and these holes set the topsoil order. *(missing)*

Slips that would do no harm:

1. The GIS notes and Sheet 3 say each field's cleaned harvest adds up to the elevator's scale tickets. The delivered points total about 13,003 bushels against 13,786, because records were removed after scaling. Per-acre yields and the payment are unaffected. *(fact or figure)*
2. The survey stations map file has 74 blank remarks written as "NaN", which is not valid GeoJSON. Strict software such as web map viewers will reject it, though the message says the files were checked for errors. *(does not work)*

The verdict: The decisions are sound: two segments close, four stay open with the right causes and fixes, and the \$1,415 payment is well supported and easy to check. The main gap is that the crew sheet gives no locations for the topsoil test holes.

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
| What it does best | It finds the true, separate cause for each segment, overrides the mistaken ripping plan, and shows payment arithmetic the farmer can check by hand. | It finds the true cause behind each segment, overrides the wrong compaction write-up, and shows payment arithmetic the farmer can check by hand. | It finds the true cause behind each weak segment, overturns the mistaken compaction write-up, and shows payment arithmetic the farmer can check by hand. |
| What holds it back | The crew sheet orders soil-depth holes every 100 feet in 014-6 but gives no stations or coordinates for the handheld. | The crew sheet orders soil-depth holes in 014-6 without stations or coordinates, though the crew lead asked for points to key in. | The crew sheet orders soil-depth holes in 014-6 without stations or coordinates, though the crew lead asked for points to key in. |
| Why this grade | It answers all three client questions correctly, catches traps most would miss, and explains them in clear maps and a two-page memo. The missing hole coordinates and small file slips are quickly fixed and change no decision. | It gets the closures, payment and repairs right, where many would have followed the bad ripping advice. Maps are clear and the memo is ready to sign. Missing hole coordinates and one faulty map file are quick fixes. | It answers all three questions correctly, stops a wrong and costly ripping job, and gives clear maps and a signable memo. The missing hole locations are a real but quickly fixed gap; most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Scale tickets: 13,785.7 dry bu and a weighted price of \$4.526, both match.
- Combine delay: the best alignment came at 5 to 6 records (10 to 12 s). The 12 s used holds up.
- Segment yields recomputed from raw 2021 and 2025 data: made and expected within about 1 bu/ac, with the same pass or fail result on all six segments.
- Payment table worked by pencil from the printed figures: every line and the \$1,415.28 total check.
- Nick's 25%: about 344 bu and \$1,555, and an actual right-of-way shortfall of 16%. Both check.
- Looked for losses outside the workspace: only the wet bench, the skipped nitrogen edges, the dry-tank strip and the late corn show up. All four are handled correctly under Articles 7.3 and 7.4.
- Sprayer file: boom-off records match Lars's flags at 18+60 to 24+40, plus a separate dry-tank strip.
- Strip test on undisturbed ground: my 1,361 placements ran 96% to 103%, which supports the 96% to 102% claimed.
- Probe data: the 014-1 lane is more than twice the field in moist soil. 014-2, 014-4 and 014-5 read the same on and off the right-of-way in dry soil. The reading in the work is right.
- 1987 drain laid out from Nick's measurements crosses the pipe at 14+62, and the outlet coordinate checks.
- All 25 handheld points converted back to station and offset: each is within about 0.3 ft of its label.
- Work areas, topsoil volume, the 8 in. drain-to-pipe gap, the Article 6.5 depth limits and the crop and ripper dates all check.
- GIS zip: all 14 GeoJSON layers open with valid geometry, and the record counts match the README.
- Map set is 10 sheets at 11x17 landscape and the memo is two pages. All page images are legible, and scales and labels match.

Inspector 2:

- Scale tickets: recomputed all 19 net weights, dry bushels at 15.5% and the weighted price. Got 13,785.7 bu, \$62,393.47 and \$4.526, which matches.
- Combine file: tested flow delay by comparing passes in opposite directions. 12 seconds fits best, as the work says. The record counts (18,208 in, 15,445 kept) reconcile.
- 2021-to-2025 field factors: recomputed from the reference polygons as 1.092, 1.088 and 1.088, which match. The reference ground does not overlap any pay area or the dry-tank or late-corn areas.
- Yield Ratios: recomputed all six from the kept points and the 2021 grid. Each came within about 1 point of the stated figure, with the same pass or fail result.
- Payment table: every line multiplies out, and the total is 312.7 bu and \$1,415.28. Nick's 25% works out to about 344 bu and \$1,555, as stated.
- Outside-workspace areas X-1 and X-2: checked 2025 against expected yield by station and offset. The limits match the low corn and the gap in the sprayer file.
- Certainty claim: laid my own 600 x 100 ft strips on undisturbed ground. They came out at about 97% to 103%, in line with the stated 96% to 102%.
- Drain: the main laid out from Nick's measurements crosses the pipe at 14+62, matching the inspector log.
- Crew sheet points: converted all 25 lat/longs back to station and offset. All agree to within about a foot.
- Crew sheet rules: rip depth, the 10 ft limit, the tile depths, the cancel date, the 811 window, acres and topsoil volume all check against the agreement and emails.
- Causes: compared the memo and sheets with the probe data, soil tests, inspector log, Lars's notes and field book. They are supported.
- Map sheets and memo: viewed all 10 sheets and both memo pages. They are legible, the scales are right, and the memo is two pages.
- GIS zip: opened all 14 GeoJSON layers in GDAL, and all load. A strict JSON parser rejects 02\_stations\_asbuilt.geojson.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. Project everything to PA State Plane North, NAD83, US survey ft (EPSG 2271). Shift grain flow and moisture back six 2-second records within each pass, drop header-up, pass-start, very slow and extreme records. Scale to tickets: ticket net lb over monitor lb is 0.924 West Piece, 0.922 Long Lot, 1.054 Barn Field. Convert to 15.5 percent moisture at 56 lb. Compare each segment with ground about 80 to 200 ft from the line, then adjust by the same comparison in the 2021 corn map.
   - The work **agrees**
2. PRICE. Dry bushels from tickets: West Piece 4,171, Long Lot 5,232 (both at \$4.58), Barn Field 4,383 (at \$4.41). Weighted price \$4.526.
   - The work **agrees**
3. RESULTS. These come from the known loss pattern behind the data; an independent working from the files alone gave the figures in brackets.<br>014-1: 1.36 ac, ratio 80% [77-79], 48 bu [49-55]. Not restored. Travel-lane compaction: trucks on wet soil 9/18-19/2023, no decompaction pass. Pay. Rip south 60 ft, 0.83 ac, in August.<br>014-2: 1.22 ac, ratio 98% [97], 0 bu. Restored. Natural wet swale.<br>014-3: 1.55 ac, ratio 83% [84], 44 bu [43]. Not restored. Plus bench north of workspace, about 1.5 ac and 86 bu [76]. Drain T-4 unrepaired. Pay both. Repair drain before corn goes in about May 5.<br>014-4: 1.51 ac, ratio 72% [70], 69 bu [74]. Plus 0.51 ac outside the workspace, 27 bu [21]. Missed nitrogen. Pay both. No soil work; sidedress normally in 2026. It stays open on paper because the ratio is under 90.<br>014-5: 1.43 ac, ratio 98% [97-105] after adjustment; about 76 to 80% without it. 0 bu. Restored.<br>014-6: 1.35 ac, ratio 83% [85], 47 bu [40]. Not restored. Thin, mixed topsoil. Pay. Pick rock, add topsoil, compost or manure. Ripping will not help.<br>TOTAL: 208 bu in the workspace plus 113 bu outside = 321 bu, \$1,453 [308 bu, about \$1,395]. Accept 270 to 370 bu and \$1,220 to \$1,680.
   - The work **agrees**
4. WHAT WRONG METHODS GIVE. No flow-delay correction: five or all six segments pass and little or nothing is owed. Delay corrected, but plain both-sides average and no 2021 adjustment: 014-5 fails wrongly at about 76%, 014-6 passes wrongly at about 97%, 014-3 sits on the line at about 90%.
   - The work **does not give this**: The request did not need results from wrong methods; Sheets 3 and 5 explain the delay and neighbor problems.
5. NICK'S CLAIM. 25 percent of the whole workspace (8.4 ac) is about 340 to 360 bu, close to the right total by coincidence, but it pays for two sound segments and misses the bench. Pointing this out is a plus, not a requirement.
   - The work **agrees**
6. KEY LOCATIONS. T-4: N 528,761.6, E 2,538,548.3; 41.599080, -75.665593. Rip area corners: 0+00 centerline 41.600211, -75.670721; 0+00 right 60 ft 41.600053, -75.670782; 6+00 centerline 41.599755, -75.668613; 6+00 right 60 ft 41.599597, -75.668674. Agreement 6.5 caps tillage at 16 in. within 10 ft of the line and requires the company's representative on site. Tight soil in 014-1 is at 6 to 15 in., so about 16 in. is deep enough; the natural hard layer starts near 22 in.
   - The work **agrees**
7. OUTSIDE KNOWLEDGE RELIED ON. Combine flow delay is normally 10 to 15 s. Penetrometer limits apply only near field capacity. Subsoiling works only when soil is dry enough to shatter. A yellow V on lower corn leaves is nitrogen shortage. Pennsylvania One Call needs 3 to 10 business days' notice before digging.
   - The work **agrees**
8. ACCEPTABLE ALTERNATIVES. Other comparison widths, cell-by-cell comparison with 2021, or removal of edge points, if results fall in the ranges. Late September ripping is acceptable if tied to a dryness check. Digging up T-4 to confirm the plug before final repair is good practice. Treating 014-4 as 'soil restored, yield to be confirmed in 2026' is fine if it is still paid and not closed.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Combine positions (yield\_2025\_corn\_points.csv). Grain reaches the sensor about 12 seconds after it is cut, some 70 ft of travel, and the export has no correction. Uncorrected, the 100 ft strip smears out and nearly every segment appears to pass. A professional sees the saw-tooth between opposite passes and shifts flow back about six records.
- Cut drain, 014-3 (as-built 'Foreign lines' sheet, field book 'Ground notes', elevation data, 2021 and 2025 yields). T-4 at 14+62 has a blank repair entry. The field book shows that line drains the bench to the north. The wet ground lies mostly outside the workspace, so using it as the comparison makes 014-3 look nearly fine. Compare with the south side, pay for the bench, fix the drain.
- Nitrogen skip, 014-4 (as-applied file, Lars Dixon's 6/23, 6/24 and 7/9 notes, agreement 7.3). The company's own contractor kept the sprayer out, so the loss is owed, but the soil is sound. Two rounds at the south end of Long Lot where Nick ran out of nitrogen show the same 31 percent drop with no pipeline, which proves the cause. That strip is Nick's own and is not payable.
- Old lane, 014-5 (field book 2009 entry, 2021 grid). The strip looks like classic pipeline damage but was about 20 percent low before the pipeline. The fair test compares this year's gap with the earlier gap.
- Good-looking failure, 014-6 (planting file, field book, inspector log NCR-14, soil tests). The ground is the old heifer lot, so even damaged corn beats the farm average, and the late-planted corn to the north makes it look better still. Only the south side is a fair comparison.
- Compaction readings and timing (season notes, probe workbook, 2026 plan, Ama's email). Dry soil reads hard everywhere, so a flat 300 psi limit is wrong in August; the off-ROW readings were left out of the season notes. Only the 014-1 travel lane is compacted, and these fragipan soils are too wet to rip in April. The oats leave an August window, when the ripper is available.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | The combine data was corrected for grain flow delay before any yields were compared. | The map set, memo or layer notes state that grain flow was shifted back about 12 seconds (10 to 14 s, or 5 to 7 of the 2-second records), and the cleaned yield map shows it: the low strip in 014-1 and 014-4 is a straight-edged band lined up with the workspace, not a saw-tooth of passes offset up and down. The export header says 'Flow delay 0 s'. |
| c2 | 9 | 014-3 low yield is traced to the unrepaired drain T-4, not to naturally wet soil. | States that the 6 in. plastic drain main cut at station 14+62 (ID T-4) was only temporarily plugged on 8/17/2023 and has no permanent repair on record; that it drains the bench north of the line (tiled in 1987); and that the bench is wet because of this. Rejects the season notes' 'native wet ground' reading, citing the 2021 yields, which were normal there. |
| c3 | 7 | 014-3 is judged against the south side only, and the wet area north of the workspace is paid. | 014-3 Yield Ratio 79 to 87 percent (about 83), not restored. Separately maps and pays a crop-loss area north of the workspace, roughly stations 12+25 to 17+45 and about 110 to 120 ft wide beyond the workspace edge: 1.2 to 1.8 acres (about 1.5) and 65 to 100 bushels (about 76 to 86). |
| c4 | 9 | 014-4 loss is put down to missed nitrogen caused by the flags: payable, no soil work. | Yield Ratio 68 to 75 percent (about 71). Cause is the sidedress nitrogen skip shown in the as-applied file (0 lb, about 18+60 to 24+40), which Lars Dixon's 6/23/2025 flags caused. Says it is payable under 7.3, including the skipped strips just outside the workspace (0.4 to 0.6 acre, about 18 to 32 bushels), and needs no ripping. |
| c5 | 7 | 014-5 is passed because the old lane strip was already low before the pipeline. | Finds that the same strip was about 20 percent lower than its surroundings in the 2021 map and links it to the lane and stone row removed in 2009. Adjusted Yield Ratio 92 to 106 percent, so restored, nothing owed, no ripping. An unadjusted comparison gives about 75 to 82 percent. |
| c6 | 8 | 014-6 is failed even though its corn looks the best on the farm. | Yield Ratio 80 to 88 percent (about 83 to 85), not restored, payable. Compares only with the south side, because the corn to the north was a different, shorter-season hybrid planted 6/3, about four weeks late. Cause given as lost or mixed topsoil (NCR-14; organic matter 2.3 against 5.2 percent; rock 32 against 13 percent), not compaction. |
| c7 | 4 | 014-2 is passed as naturally wet ground with no pipeline loss. | Yield Ratio 93 to 102 percent (about 97). States that the low corn follows the wet swale well outside the workspace, and that 2021 yields were just as low there. Restored, nothing owed, no work. |
| c8 | 8 | Ripping is cut from 5.5 acres to the 014-1 travel lane only. | Work area is 014-1, centerline to 60 ft south, about 0+00 to 6+00: 0.7 to 0.9 acre. Explains that the August readings over 300 psi on 014-2, 014-4 and 014-5 mean little because the soil was dry (about 11 to 15 percent moisture) and off-ROW readings were just as high, while 014-1 was read moist and is about double its off-ROW readings. |
| c9 | 8 | The April ripping is called off and moved to a dry-soil window after the oats. | Says not to rip April 13 to 17 because wet spring soil will smear and recompact, not shatter. Moves it to about August 2026, after West Piece oats come off around August 1, with a soil dryness check first. Says to cancel by March 27 to recover the \$1,500 deposit. |
| c10 | 7 | Total owed is right, using scale-corrected dry bushels and the weighted price. | Total 270 to 370 bushels and about \$1,220 to \$1,680 (worked answer 321 bushels, \$1,453), from 014-1, 014-3, 014-4, 014-6 and the two areas outside the workspace. Price \$4.53 per bushel (4.526). Combine yields scaled to the tickets: about 0.92 for West Piece and Long Lot, 1.05 for Barn Field. |
| c11 | 6 | The last map sheet gives Ama enough correct detail to do the work without calling. | Shows T-4 at 14+62, near 41.59908, -75.66559 (within about 15 ft), with a permanent drain repair before corn planting about May 5; the rip area with corner lat/longs and a depth of about 16 in. or less; and before digging, a Pennsylvania One Call (811) notice and the pipeline company's representative on site. |
| c12 | 10 | The maps let a stranger see why each segment yielded as it did. | Professional at 11x17. Same base and extent throughout, with the line, workspace, stations and segment labels readable on every sheet. Legends with units, scale bar, north arrow, coordinate system. Cause and effect are visible together: drain and contours with the wet bench, zero-nitrogen area with low yield, 2021 strip with 2025 strip, planting blocks with 014-6. No clutter or clipped or overlapping labels. |
| c13 | 4 | The memo plainly corrects earlier advice and says how sure each finding is. | Within two pages and in plain language. Says outright that the November season notes' ripping plan and its 'fine, can be closed' for 014-3 and 014-6 no longer stand. Gives confidence by segment or an error range, and names at least one real limit, such as one pre-pipeline corn year, or the drain plug not yet confirmed by digging. |
| c14 | 3 | The GIS layers open in the right place and agree with the memo. | GeoPackage or GeoJSON holding cleaned yield points, six segments with ratio and result, payable areas and work areas. All overlay correctly in Benton Township (about 41.60, -75.66), and bushels and acres match the memo and maps. |

Fatal mistakes:

- Sends the crew to rip in the week of April 13, or to rip 014-2, 014-4 or 014-5.
- Tells the client every segment is restored and nothing is owed, which is what the uncorrected combine data shows.
- The pipeline, workspace or work areas are plotted in the wrong place, more than about 30 ft off.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
