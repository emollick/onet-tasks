# Rate debris-flow risk at fifteen road crossings

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Geographic Information Systems Technologists and Technicians](../README.md) › demanding assignment for O\*NET task 21724

> **O\*NET task:** Perform integrated or computerized Geographic Information Systems (GIS) analyses to address scientific problems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Use elevation, burn and soil layers to estimate post-fire debris-flow risk at 15 road crossings, then advise neighbors on racks and a rain alert. |
|:---|:---|
| Employer (invented) | Inland Foothills Watershed Council, Riverside, CA |
| To hand over | Word memo of up to three pages with a map, Excel workbook with one row per crossing, and GeoJSON of the basins |
| Time a person needs from scratch | **28 hours** (three estimates: 28, 28, 30) |
| Left for a person after the AI | **15 minutes**, so 99.1% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 12 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#mica-fire** (Inland Foothills Watershed Council)
>
> **Aaron Romero**, Mon Dec 14, 8:42 AM  
> morning! ok so the Mica Bench Road folks meet Thursday night and I promised them real numbers instead of me waving my arms. can you take this one start to finish? everything's in the folder
>
> **Aaron Romero**, 8:44 AM  
> 15 crossings on that road, all in or under the burn. 34 homes at the far end and one way out. for each crossing I want
> - how likely a debris flow is in the 2-year, 15-minute storm, and how big
> - the 15-minute rain where it gets to be a coin flip
>
> USGS equations, they're on my sheet, inputs off our layers
>
> **Aaron Romero**, 8:47 AM  
> then they've got three things they actually have to decide or want to know:
> 1. they can buy three debris racks (quote's in there). which three crossings?
> 2. they want one rain number for their text alert, the kind where everybody stays off the road. inches in 15 minutes, off our gauges. what should it be and how far can they lean on it?
> 3. does the November storm back the model up or not? Janice walked the whole road after, and the gauges were running
>
> **Patricia Morrison**, 8:55 AM  
> Hi! Please write it for Isabella Martin, she's the association president and she'll be reading it out to neighbors. She's sharp but she is not a map person. Three pages tops, Word, with a map she can hold up. She'll get asked "why not mine" so have the reasons in there
>
> **Aaron Romero**, 8:58 AM  
> yep. and for me:
> - an Excel workbook, one row per crossing, with the basin measurements behind each number so I can check the math, and what you did to get them
> - the basins you used as a GeoJSON
>
> **Aaron Romero**, 9:01 AM  
> I'm in the field till Wednesday with no signal so just make the calls you need to and tell me what they were. Wed end of day is great
>
> **Patricia Morrison**, 9:02 AM  
> Thank you!!

Files that came with it ([all of them as text](inputs-as-text.md)):

- [mbra\_crossing\_inventory.xlsx](inputs/mbra_crossing_inventory.xlsx) · Excel workbook, 8 KB
- [mica\_dem\_10m.tif](inputs/mica_dem_10m.tif) · picture, 1.1 MB
- [mica\_dnbr\_20m.tif](inputs/mica_dnbr_20m.tif) · picture, 145 KB
- [mica\_fire\_road.geojson](inputs/mica_fire_road.geojson) · map data, 15 KB
- [mica\_layer\_notes\_and\_equations.pdf](inputs/mica_layer_notes_and_equations.pdf) · PDF, 4 KB
- [mica\_sbs\_20m.tif](inputs/mica_sbs_20m.tif) · picture, 5 KB
- [mica\_soil\_horizons.csv](inputs/mica_soil_horizons.csv) · CSV table, 3 KB
- [mica\_soils.geojson](inputs/mica_soils.geojson) · map data, 8 KB
- [noaa\_atlas14\_mica\_bench.csv](inputs/noaa_atlas14_mica_bench.csv) · CSV table, 1 KB
- [rack\_kit\_quote\_Q-2291.pdf](inputs/rack_kit_quote_Q-2291.pdf) · PDF, 3 KB
- [rain\_gauge\_tips\_nov2026.csv](inputs/rain_gauge_tips_nov2026.csv) · CSV table, 7 KB
- [storm\_walk\_notes\_nov2026.docx](inputs/storm_walk_notes_nov2026.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [mica\_bench\_crossings.xlsx](output/mica_bench_crossings.xlsx) · Excel workbook, 49 KB
- [Mica\_Bench\_Road\_for\_Isabella\_Martin.docx](output/Mica_Bench_Road_for_Isabella_Martin.docx) · Word document, 1.2 MB
- [mica\_crossing\_basins.geojson](output/mica_crossing_basins.geojson) · map data, 116 KB

Mica\_Bench\_Road\_for\_Isabella\_Martin.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Mica_Bench_Road_for_Isabella_Martin.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Mica_Bench_Road_for_Isabella_Martin.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Aaron, Patricia: I've finished the three-page Word brief for Isabella with the hold-up map, the workbook, and the basins GeoJSON.
>
> **The three answers**
> 1. **Racks: MB-04, MB-08 and MB-10.** Only these three have a pipe the kit fits, a likely debris flow, and room for the expected load. MB-04 is the one that protects the MB-05 homes, because November's mud came down the ditch from there. MB-11 has the highest chance (88%) and six homes below. No rack fits its box culvert, so it needs an engineer.
> 2. **Alert: 0.15 inch in any 15 minutes, at either gauge.** The lowest coin flip is 0.19, but MB-11 ran when the South gauge had reached only 0.17. In November the alert would have come 25 minutes ahead off the North gauge and 6 minutes off the South. That is enough to keep people off the road, not to get anyone out.
> 3. **November: it backs the model on which crossings, less so on how much rain.** It got 13 of 14 right. The miss was MB-06, which ran sand and water. The sizes are untested because nobody measured the deposits.
>
> **Calls I made**
> - **Janice's headings:** I went by what she described. The two she headed "debris flow" weren't: MB-05 was MB-04's mud and MB-09 was a sandy flood. She may want to hear that before Thursday.
> - **Private parcel:** it has no burn severity data and covers 77% of MB-11 and 66% of MB-12. I filled it from dNBR. Left as unburned, MB-11 drops to 62% and MB-12 to 52%.
> - **Units:** I converted the elevations from feet, and the NOAA rain from inches per hour (1.16 in/hr is 0.29 inch in 15 minutes).
> - **MB-07:** the basin is too big for this model, so the brief says "not rated." The workbook still has its numbers. The size limit is from my own knowledge, not your sheet.
> - **13 homes just below crossings:** I added a warning that staying off the road doesn't protect them, so they should plan to leave before a big storm. Please check you're comfortable with that.
>
> **To settle before they sign or switch on the alert**
> - Is November's mud out from behind the road at MB-04, 08 and 10? The notes only mention the pipes. The rack choice assumes that space is empty.
> - Can the gauges report live? I assumed they're read by hand, and without a live feed there is no text alert.
> - Who pays for digging out? The quote (\$26,730 before tax, good through December 31) leaves it out. One expected load at MB-04 is 18 to 22 backhoe days.
>
> Files are in /work/output:
> - Mica_Bench_Road_for_Isabella_Martin.docx
> - mica_bench_crossings.xlsx
> - mica_crossing_basins.geojson

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The rack choices, alert number and November verdict are sound, clearly explained and backed by a workbook that can be checked. The known slips are loose wording that would not change what the neighbors decide or do.
- **Nothing** (the middle answer). The rack choices, alert number and November verdict are sound, clearly explained and can be checked. The known slips are loose wording about timing, mud and burned land; none changes what the neighbors would decide or do.
- **Nothing**. It answers all three questions with sound, checkable numbers, a usable map and honest limits. The confirmed slips are loose wording in supporting remarks; none changes the rack choices, the alert number or the November verdict.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **12 minutes**. Reword the brief's section 2 and the workbook's alert note: at 0.19 the north gauge gave about 23 minutes' warning; only the south was late. Keep 0.15, justified accordingly.
- **15 minutes** (counts). Check the gauge times, then reword the brief's alert section and the workbook note: 0.19 inch was late only at the south gauge, so 0.15 is justified as a safety margin.
- **15 minutes**. Reword the brief's alert section and the workbook's "Why not the coin flip" note: 0.19 inch came 23 minutes early at the north gauge, never in time at the south; keep 0.15 on that reasoning.

### Confirmed mistakes

Mistakes that matter:

1. The brief and workbook say an alert at 0.19 inch would have come too late in November. Under the recommended either-gauge rule, the north gauge hit 0.19 about 23 minutes before MB-11 ran. Only the south gauge would have been late. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook's November check says very little got past MB-04 and counts that as support for the size estimates. The same sheet, and the field notes, say MB-04's mud ran down the ditch and buried the road at MB-05 14 inches deep. *(reasoning or advice)*
2. The brief says the unsurveyed private parcel affects MB-11, MB-12 and some of MB-10. It leaves out MB-13, where 31% of the land was also filled in from satellite images, slightly more than MB-10's 29%. *(missing)*
3. The brief says almost none of MB-15's land burned; about a seventh lies inside the fire, mostly lightly burned. The workbook also calls MB-05's land "barely burned", though about two-thirds burned, mostly lightly. "Little burned badly" would be right. *(wording)*

The verdict: The crossing numbers, the three rack choices, the 0.15-inch alert and the reading of November all hold up, and the brief is clear for neighbors. Its stated reason for rejecting a 0.19-inch alert is wrong under its own either-gauge rule; the other slips are small.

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
| What it does best | It avoids the data traps, picks three racks that fit and have room, and gives every crossing a plain reason a non-specialist can read aloud. | It handles the data traps correctly and turns them into three defensible rack choices, with a plain reason given for every crossing. | It picks three defensible rack sites by testing pipe fit, likelihood and storage together, and traces the MB-05 mud back to MB-04. |
| What holds it back | It says a 0.19-inch alert would have come too late in November, which is untrue under its own either-gauge rule. | It wrongly says a 0.19 inch alert would have been too late in November, though the north gauge would have given about 23 minutes' warning. | It says a 0.19-inch alert would have come too late in November, which is untrue under its own either-gauge rule. |
| Why this grade | All three questions get sound, usable answers, backed by a checkable workbook and a clear map. One argument for the alert number is wrong, but the cautious number still holds. Most professionals would miss at least one data trap. | All three questions get clear, usable answers, backed by a checkable workbook and a readable map. One argument for the alert number is overstated, but the recommended number is still sensible and cautious. Most professionals would miss some of these traps. | It handles the tricky data correctly, answers all three questions plainly, and gives Isabella a usable map and reasons for every crossing. One supporting argument for the alert is wrong, but the recommended number remains sensible and cautious. |

<details>
<summary>1 report that did not hold when checked</summary>

- The warning time is given only for MB-11 (25 or 6 minutes). The notes hold a second timing clue, at MB-04, and it points to little or no warning at the north end. The submission never mentions this. Residents asking how far they can lean on the alert are left with 25 minutes as the best case, when MB-04 may have run at about the moment the alert would have gone out.
  - Dropped: "Sometime after 4:30" is too vague to show short warning at MB-04. The brief already gives a 6-minute case and says not to rely on it.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 15 basins from the DEM (pipes opened through the road fill, pits filled, 8-direction flow). They overlap the GeoJSON basins at 99% or better.
- Recomputed relief, X1, X2, X3, Bmh, chance, coin-flip rain and volume for every crossing. All match the workbook, including the feet-to-metres and inches-per-hour conversions.
- Checked the burn severity fill: 92% agreement at the 288 break, class acres match the sheet, and the chance columns I re-ran in What-ifs (no-data as unburned, no-data all moderate/high, breaks 248 and 328) reproduce to within 0.001.
- Filled the DEM with the pipes blocked. Pond volumes match the 2019 storage figures, and MB-04 spills to MB-05, MB-10 to MB-09 and MB-12 to MB-11, as claimed.
- Rack choice checked on pipe type and size, likelihood, storage, quote total and expiry, and backhoe days: all correct.
- Recounted the rolling 15-minute rain from the tip file. Peaks of 0.26 and 0.33 in, the 0.15 in trigger times, and 0.17 in at the South gauge before MB-11 are correct.
- Tested the rejected 0.19 in alert under the 'either gauge' rule: the claim that it would have been too late is wrong.
- Compared the November classifications with Janice's descriptions: the 13 of 14 score is right.
- Looked at all three brief pages and the full-size map: readable, scale bar right, labels match the table. The workbook has no error cells and all GeoJSON polygons are valid.

Inspector 2:

- Rebuilt all 15 basins from the DEM (feet to metres, pipes opened, pits filled, D8 flow): overlap with the submitted polygons is 0.993 or better for every crossing.
- Recomputed X1, X2, X3, Bmh, relief, chance, coin-flip rain and volume for all 15 from the raw layers: all match the workbook to rounding.
- NOAA 2-year, 15-minute rain: 1.16 in/hr = 0.29 in = 7.366 mm, and i15 = 29.46 mm/h. Correct, and used correctly in both equations.
- Soil KF: kffact used, top mineral horizon, component-weighted. All six map-unit values reproduced.
- No-data parcel: dNBR break of 288 is the best match (92.2% agreement). Treating it as unburned gives MB-11 62% and MB-12 52%, as stated.
- Rack screen against the quote and inventory (round pipe 24-60 in, chance over 50%, storage at least the volume): only MB-04, MB-08 and MB-10 pass. The quote adds to \$26,730.
- Filled the DEM with pipes blocked: spill routes MB-04 to 05, MB-10 to 09 and MB-12 to 11 confirmed. Storage is close to the survey as claimed.
- Rolling 15-minute gauge totals: peaks 0.26 in (North, 04:37) and 0.33 in (South, 06:22). South was at 0.17 before MB-11 ran at 04:56:10. The 25 and 6 minute leads for 0.15 are right.
- Tested the 0.19 in comparison under the recommended either-gauge rule: North reached 0.19 at 04:33:15, 23 minutes before MB-11 ran. The brief says it would have been too late.
- November classification against Janice's notes: MB-05 as MB-04 overflow and MB-09 as a flood are supported. The 13 of 14 count follows from the storm peaks.
- Word brief is three pages with a readable map. Table figures agree with the workbook.
- GeoJSON has 15 valid polygons, and areas and attributes match the workbook. No error values in the workbook. All 249 gauge tips match the input.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. DESIGN RAIN. NOAA table, 15-minute, 2-year = 1.16 in/h = 29.5 mm/h, which is 0.29 in or 7.37 mm in 15 minutes. Likelihood uses R = 7.37 mm. Volume uses i15 = 29.5 mm/h. Coin-flip depth in mm = 3.63 / (0.41 X1 + 0.67 X2 + 0.70 X3); divide by 25.4 for inches. Elevations are in feet and must be converted to metres before slope and relief are measured.
   - The work **agrees**
2. SOIL KF. Use the kffact column (not kwfact), top mineral horizon, weighted by component percent: CmE 0.21, CkF2 0.25, LpG 0.21, VaF3 0.24, RkG 0.26, FgE2 0.24. Counting rock outcrop as zero lowers likelihoods by 0.02 to 0.05 and is acceptable if stated.
   - The work **differs, and the work is right**: Only CmE differs: 0.15 at 50% and 0.24 at 35% average 0.187, not 0.21. Effect is negligible.
3. RESULTS BY CROSSING: area km2 | X1 | X2 | likelihood, 2-year | coin flip, inches in 15 min | volume m3 | room behind fill m3<br>MB-01: 0.18 to 0.36 | 0.00 | 0.05 to 0.08 | 0.11 | 0.63 to 0.68 | about 200 | 2,260<br>MB-02: 3.85 | 0.16 | 0.09 | 0.18 | 0.50 | 26,600 | 5,280<br>MB-03: 0.15 | 0.57 | 0.35 | 0.75 | 0.22 | 2,200 | 1,680<br>MB-04: 0.24 | 0.65 | 0.35 | 0.80 | 0.21 | 4,100 | 8,790<br>MB-05: 0.16 to 0.19 | 0.03 to 0.05 | 0.14 | 0.17 to 0.18 | 0.49 to 0.51 | 1,300 to 1,550 | 3,290<br>MB-06: 0.53 | 0.54 | 0.30 | 0.66 | 0.245 | 7,550 | 460<br>MB-07: 22.6 | 0.17 | 0.11 | 0.21, not valid | 0.46, not valid | 54,000, not valid | bridge<br>MB-08: 0.28 | 0.69 | 0.44 | 0.85 | 0.195 | 3,170 | 9,940<br>MB-09: 0.57 to 0.74 | 0.09 to 0.16 | 0.26 | 0.30 to 0.35 | 0.35 to 0.38 | 6,000 to 6,800 | 4,590<br>MB-10: 0.09 to 0.15 | 0.70 to 0.77 | 0.37 to 0.41 | 0.85 | 0.20 | 2,800 to 3,400 | 12,600<br>MB-11: 0.91 | 0.65 | 0.50 | 0.88 | 0.19 | 11,800 | 4,430<br>MB-12: 0.23 | 0.69 | 0.43 | 0.86 | 0.195 | 4,900 | 190<br>MB-13: 0.15 | 0.06 | 0.18 | 0.20 | 0.47 | 800 to 1,400 | 1,720<br>MB-14: 0.86 | 0.13 | 0.19 | 0.25 | 0.41 | 6,300 | 2,520<br>MB-15: 1.5 to 1.6 | 0.00 | 0.02 | 0.09 | 0.78 | 1,650 | 2,290<br>Where a range is shown, the split of ditch water between crossings depends on how the culverts are cut, and any value in the range is fine. These figures were checked with two ways of measuring slope and several ways of cutting the culverts.
   - The work **agrees**
4. HOW COMMON ERRORS LOOK. Culverts not cut: MB-05 area about 0.41 km2, likelihood about 0.53, volume about 4,400 m3. Private parcel counted as unburned: MB-11 likelihood 0.62, coin flip 0.26 in, volume 6,800 m3; MB-12 0.52, 0.285 in, 3,200 m3; MB-10 about 0.67.
   - The work **agrees**
5. NOVEMBER STORM. Peak over any 15 minutes: RG-N 0.26 in, ending about 04:37; RG-S 0.33 in, ending about 06:22. The first RG-S burst gave 0.17 in, ending 04:51:40, and the camera at MB-11 caught the front at 04:56:10. Likelihood at the nearest gauge's storm peak: MB-03 0.64, MB-04 0.70, MB-06 0.56, MB-08 0.93, MB-10 0.92, MB-11 0.94, MB-12 0.93; MB-01, 02 and 05 about 0.10 to 0.15; MB-09 0.39 to 0.45; MB-13 0.26; MB-14 0.32; MB-15 0.11. At 0.17 in MB-11 was about 0.41, so it flowed below its coin-flip value, which is within what a likelihood means. Real debris flows: MB-03, 04, 08, 10, 11, 12. Floods or sand: MB-02, 06, 07, 09, 14. Little or nothing: MB-01, 13, 15. MB-05 was buried by mud from MB-04. Six of the seven crossings rated above one half had debris flows, MB-06 did not, and nothing rated below one half did. MB-07 is left out of the count.
   - The work **agrees**
6. RACKS. MB-04, MB-08 and MB-10 are the only crossings that are more likely than not to flow, have round pipe of 24 to 60 in, and have room for the expected volume. Why not the others: MB-03 is short of room (2,200 against 1,680 m3). MB-06 has a 72 in pipe and almost no room. MB-11 and MB-02 are box culverts and their volumes are far too big. MB-12 has only 250 cubic yards of room. MB-05 is unlikely to flow by itself and is protected by the rack at MB-04. MB-01, 09, 13, 14 and 15 are unlikely to flow. MB-07 is a bridge. A rack at MB-03 in place of MB-08 earns half of c6 only if the shortage of room is stated openly.
   - The work **agrees**
7. ALERT. About 0.15 in of rain in 15 minutes, at either gauge; 0.12 to 0.17 is acceptable. It must sit at or below 0.17 in, the rain that came before the MB-11 flow, and below the lowest coin flip of about 0.19 in. The 1-year, 15-minute value is 0.896 in/h, or 0.22 in, so the alert should be expected more than once in most winters. There were only minutes between the burst and the flow, so people need to decide from forecasts and National Weather Service watches or warnings before the storm. It is also good, though not required, to say the numbers suit the first winter or two after the fire and should then be reviewed.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The elevation model still has the road fill in it at every culvert (layer notes say only bridge decks were removed). Traced as it is, MB-04 water runs down the ditch into MB-05, MB-10 into MB-09, and MB-12 into MB-11. A professional cuts the culverts through using the inlet and outlet positions, then checks the basins do not overlap.
- The uncut elevation model is also true in one sense: it shows where flow goes when a pipe plugs. Put together with the field notes (mud line following the ditch from the north to MB-05), it shows that MB-05's damage came from MB-04 and is best prevented there.
- The soil burn severity layer has a 278-acre hole over private land, coded 0 like the ground outside the fire. It covers about three quarters of MB-11, two thirds of MB-12 and part of MB-10. dNBR covers the hole and shows it burned hard. A professional sets a dNBR cut-off from the mapped area and fills it.
- The field notes use the words debris flow at MB-05 and MB-09, where the evidence says otherwise, and plainer words at crossings that did have debris flows. Boulder fronts, side ridges, rock hanging in unlayered mud and mud-plastered trunks mean debris flow; flat layers, small stones and level wash lines mean flood.
- The storm peak at the south gauge (0.33 in) came more than an hour after the camera recorded the flow at MB-11. Only 0.17 in had fallen in any 15 minutes before it. Using the storm peak would set the alert far too high.
- The obvious rack choices are the most dangerous crossing (MB-11) and the one that got buried (MB-05). MB-11 is a box culvert and its volume is over twice the room behind the fill. MB-05 is unlikely to flow on its own. MB-12 is likely to flow but has almost no room. Volumes are in cubic metres and storage is in cubic yards.
- MB-07's basin is about 22.6 km2, well beyond the size the model is used for. The limit is professional knowledge and is not in the files.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | MB-05 is rated on its own small basin, with water passed through the culverts. | Workbook or GeoJSON shows the MB-05 basin at about 0.15 to 0.21 km2, not overlapping MB-04 (about 0.21 to 0.25 km2), and MB-05 likelihood in the 2-year storm is low: about 0.13 to 0.23. The method says the culverts were cut through the road fill (burned, breached or enforced) before flow was traced. |
| c2 | 10 | The unmapped private parcel is estimated from dNBR, not counted as unburned. | Says that about 278 acres inside the fire has no severity rating (code 0) and fills it from dNBR, using a cut-off tied to the mapped area (about 250 to 320; best match about 285). Result: MB-11 likelihood about 0.84 to 0.91 and MB-12 about 0.80 to 0.89. |
| c3 | 9 | Likelihoods and coin-flip rainfall are right for MB-03, 04, 06, 08 and 10. | All five within 0.06 on likelihood and 0.02 in on the coin-flip rain. Likelihood: MB-03 0.75, MB-04 0.80, MB-06 0.66, MB-08 0.85, MB-10 0.85. Coin flip, inches in 15 minutes: 0.22, 0.21, 0.245, 0.195, 0.20. |
| c4 | 6 | Debris volumes in the 2-year storm are right for the crossings that matter. | At least six of these seven are within 20 percent, in cubic metres: MB-03 2,200; MB-04 4,100; MB-06 7,550; MB-08 3,170; MB-10 2,800 to 3,400; MB-11 11,800; MB-12 4,900. Cubic yards are 1.308 times larger and are fine if labelled. |
| c5 | 6 | MB-07 is treated as outside the model's size range, not given an ordinary rating. | Says the MB-07 basin (about 22.6 km2) is far larger than the roughly 0.02 to 8 km2 the USGS model is meant for, so its number (about 0.21 and 54,000 m3) is not reliable. Describes the real hazard there as flood water carrying sand, logs and debris, or rates its smaller side canyons instead. |
| c6 | 11 | The three racks go to MB-04, MB-08 and MB-10, for sound reasons. | Names exactly MB-04, MB-08 and MB-10. Reasons compare likelihood, pipe type and size, and expected volume against room behind the fill in matching units. Room is about 8,800, 9,900 and 12,600 m3 against volumes of about 4,100, 3,200 and 3,000 m3. |
| c7 | 7 | Explains that plugging at MB-04 and MB-10 sends flow along the ditch to other homes. | Says that when MB-04 plugs, flow runs down the uphill ditch to MB-05 (3 homes and the pump house), and that MB-10 does the same toward MB-09 (2 homes). Uses this to explain why racks go at two crossings with nothing directly below them. |
| c8 | 8 | MB-05 and MB-09 are not accepted as debris flows from their own canyons. | Overrides the field headings on both. MB-05: the mud came along the ditch from MB-04, since its own channel still held ash and leaves. MB-09: flood deposit, shown by flat layers, nothing bigger than a fist, clean grass and running water. |
| c9 | 7 | November 15-minute rain peaks come from the tip times, including the burst before MB-11 flowed. | Reports peaks over any 15 minutes of 0.26 in at RG-N and 0.33 in at RG-S, each within 0.01, and says the most rain in 15 minutes at RG-S before the 04:56 camera time was only 0.17 in. The 0.33 in burst came over an hour later, ending about 06:22. |
| c10 | 4 | Gives a fair overall verdict on whether November supports the model. | Says the storm broadly supports it: debris flows at MB-03, 04, 08, 10, 11 and 12, all rated more likely than not at the November peaks, and none at the low-rated crossings. Names MB-06 as the miss on the high side (about 0.56, sand only). Adds that one storm is a limited test. |
| c11 | 8 | The alert number is one value from 0.12 to 0.17 inches in 15 minutes, set below the evidence. | Recommends a single number from 0.12 to 0.17 in. Justifies it by both the lowest coin-flip value (about 0.19 in, at MB-11) and the fact that MB-11 flowed after only 0.17 in. |
| c12 | 5 | Warns that a gauge alert comes too late to rely on alone. | Says debris flows follow the burst within minutes (at MB-11 about 5 minutes after the burst ended), so the gauge number cannot be the only protection. Tells people to act on the forecast or a National Weather Service watch or warning before the storm. Also says the number will be reached often, since it is below the 1-year value of 0.22 in. |
| c13 | 4 | States real limits on the racks and the volume estimates. | Makes at least two of these points: volumes could be about three times higher or lower (standard error 1.04 in log units); racks add no room and must be dug out after each storm; November debris may still fill part of the space, as only the pipes were reported dug out; storage figures are from 2019. |
| c14 | 5 | Memo and map work for a non-technical reader answering neighbors. | Memo is three pages or fewer, puts the rack choice and alert number near the top, and gives a short plain reason for every crossing that was not picked, including MB-05 and MB-11. Map shows the road, all 15 labelled crossings and basins shaded by likelihood with a legend, readable when printed. |

Fatal mistakes:

- Tells residents the road is safe below a rain figure of 0.25 inches in 15 minutes or more, when a debris flow hit MB-11 after 0.17 inches.
- Recommends racks only at crossings where they cannot work, such as box culverts, the bridge, or fills with almost no room behind them.
- No usable likelihood and volume figures for most of the 15 crossings.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
