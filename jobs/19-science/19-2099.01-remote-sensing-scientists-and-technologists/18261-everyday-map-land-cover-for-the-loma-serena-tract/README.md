# Map land cover for the Loma Serena tract

[All jobs](../../../README.md) › [Science](../../README.md) › [Remote Sensing Scientists and Technologists](../README.md) › everyday assignment for O\*NET task 18261

> **O\*NET task:** Process aerial or satellite imagery to create products such as land cover maps.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a four-band aerial image of a 54-acre water company service tract into a finished five-class land cover map with acreages and an accuracy check. |
|:---|:---|
| Employer (invented) | Arbolada Landscape Water Consultants, Los Angeles, CA |
| To hand over | Land cover GeoTIFF, 17 by 11 inch map sheet (PDF), and acreage and accuracy workbook (Excel) |
| Time a person needs from scratch | **20 hours** (three estimates: 18, 20, 21) |
| Left for a person after the AI | **51 minutes**, so 95.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 51 minutes, 51 minutes, 56 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 25 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Walter Greene, General Manager, Loma Serena Mutual Water Company  
> **To:** Leilani Hill, Arbolada Landscape Water Consultants, leilani.hill@arboladawater.com  
> **Cc:** Nicole Austin, Field Operations  
> **Date:** Tuesday, April 14, 2026  
> **Subject:** Work Authorization 26-014: land cover map of the Loma Serena tract
>
> Dear Ms. Hill:
>
> Work Authorization 26-014 is now signed, and I ask that you proceed with the land cover map of our service tract.
>
> The map is to be made from the four-band orthoimage that Cordova Aerial Surveys flew for us on August 14, 2025. It should show five classes of cover across Meter Routes 101 through 105: tree and shrub canopy, irrigated grass, dry and bare ground, buildings and paving, and water. Exhibit A, enclosed, sets out the class definitions, mapping rules, map format and file names.
>
> Please deliver three files:
>
> 1. The land cover raster (GeoTIFF)
> 2. The map sheet, 17 by 11 inches (PDF)
> 3. The acreage workbook, by class and by route, with the accuracy table (Excel)
>
> Our Board will use the map and acreages on May 19 to set landscape water budgets for each route and to decide where to offer turf replacement first. The sheet will be projected at the meeting and printed for the directors, so it should be ready to present as delivered.
>
> Ms. Austin and Mr. Tanaka visited 118 points in March for checking the map. A few of those sites have changed since the flight, and the remarks say what was there before. Please keep these points for the accuracy table and do not use them to train the classification.
>
> I would be grateful to have the files by Thursday, April 23.
>
> Respectfully,
>
> Walter Greene  
> General Manager  
> Loma Serena Mutual Water Company  
> South El Monte, California
>
> **Enclosures:** orthoimage with world file; Cordova delivery report; Exhibit A; meter routes; street centerlines; field checks

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Cordova\_25-0817\_Delivery\_Report.pdf](inputs/Cordova_25-0817_Delivery_Report.pdf) · PDF, 4 KB
- [LSMWC\_Field\_Checks\_Mar2026.xlsx](inputs/LSMWC_Field_Checks_Mar2026.xlsx) · Excel workbook, 12 KB
- [LSMWC\_Meter\_Routes.geojson](inputs/LSMWC_Meter_Routes.geojson) · map data, 17 KB
- [LSMWC\_Street\_Centerlines.geojson](inputs/LSMWC_Street_Centerlines.geojson) · map data, 14 KB
- [LomaSerena\_Ortho\_20250814\_2ft\_RGBN.tfw](inputs/LomaSerena_Ortho_20250814_2ft_RGBN.tfw) · TFW file, 1 KB
- [LomaSerena\_Ortho\_20250814\_2ft\_RGBN.tif](inputs/LomaSerena_Ortho_20250814_2ft_RGBN.tif) · picture, 2.0 MB
- [WA26-014\_Exhibit\_A\_Land\_Cover\_Standards.pdf](inputs/WA26-014_Exhibit_A_Land_Cover_Standards.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LomaSerena\_LandCover\_2025.pdf](output/LomaSerena_LandCover_2025.pdf) · PDF, 117 KB
- [LomaSerena\_LandCover\_2025.tif](output/LomaSerena_LandCover_2025.tif) · picture, 38 KB
- [LomaSerena\_LandCover\_2025.xlsx](output/LomaSerena_LandCover_2025.xlsx) · Excel workbook, 25 KB

LomaSerena\_LandCover\_2025.tif:

<a href="preview/1.webp"><img src="preview/1.webp" alt="LomaSerena_LandCover_2025.tif, page 1" width="420"></a>

LomaSerena\_LandCover\_2025.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="LomaSerena_LandCover_2025.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Mr. Greene,
>
> The land cover raster, the map sheet and the acreage workbook for Work Authorization 26-014 are finished. The map agrees with all 118 field checks when they are judged on August 14, 2025 conditions. Exhibit A requires 85 percent.
>
> | Route | Trees and shrubs | Irrigated grass | Dry and bare | Buildings and paving | Water | Total acres |
> |---|---|---|---|---|---|---|
> | 101 | 1.28 | 1.31 | 1.03 | 4.83 | 0.09 | 8.54 |
> | 102 | 1.06 | 1.20 | 0.92 | 3.35 | 0.02 | 6.54 |
> | 103 | 1.53 | 3.71 | 2.36 | 7.41 | 0.08 | 15.08 |
> | 104 | 1.86 | 1.92 | 2.85 | 7.35 | 0.23 | 14.20 |
> | 105 | 0.42 | 0.24 | 1.06 | 8.21 | 0.01 | 9.93 |
> | **Tract** | **6.14** | **8.37** | **8.21** | **31.14** | **0.43** | **54.29** |
>
> **For the Board on May 19**
> - **Route 103 has the most irrigated grass, but 2.33 of its 3.71 acres are the Elderwood School play field.** In Route 102, 0.67 of the 1.20 acres is Pepperwood Park lawn. Set these apart before ranking routes for turf replacement.
> - **Three lawns on the map are already gone.** They are the front yards at 2207 Dunmore St, 2334 Tilden St and 2422 Elderwood St. The map shows them as grass because it records the flight date.
> - **Artificial turf counts as buildings and paving**, as Exhibit A directs.
>
> **How far to trust the map**
> - **The perfect score flatters the map.** The check points stand well inside lawns, roofs and tree crowns, so they do not test edges or shade.
> - **An informal second check was lower.** I re-read 100 random spots by eye, and the map agreed on 93. Narrow side yards, and gravel next to concrete, are the least certain. Please check a parcel on the ground before making a decision about it.
> - **Four check points were scored on their earlier cover**, as the remarks direct. Scored on their March condition, agreement would be 96.6 percent.
> - **The check points were not used for training.** No training sample came from within 15 feet of one. I corrected about 0.5 percent of the tract by hand, and the score is the same without those corrections.
>
> **Please confirm the two title-block entries I filled in.** The sheet is dated April 23, 2026, your due date. The preparer is given as Arbolada Landscape Water Consultants, with no individual named.
>
> Print the sheet at actual size, not "fit to page", to keep the scale of 1 inch = 150 feet.
>
> Files are in output/:
> - LomaSerena_LandCover_2025.tif
> - LomaSerena_LandCover_2025.pdf
> - LomaSerena_LandCover_2025.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 51 minutes | 3 | 2 |
| Without it | nothing | 0 | 4 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All three files are complete and the acreages agree with each other. The known mapping slips cover a few hundredths of an acre out of 54, too little to change any water budget or turf decision.
- **Nothing** (counts). The map matches the aerial photo well, the acreages add up and the sheet is ready to present. The known errors total under a tenth of an acre in 54, too little to change budgets or turf priorities.
- **Nothing**. All three files follow the required format and their figures agree. The mapping slips total under a tenth of an acre in 54, too little to change any route's water budget or the turf replacement order.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The shadow beside the Well 4 tank is mapped as building, so the tank looks too large and lopsided. The rules say shaded ground takes its own class, here gravel. About 0.03 acre in Route 104 is affected. *(fact or figure)*
2. In a back yard on Halloran Street in Route 101, a straight-sided block of open lawn is mapped as trees. It should be irrigated grass. About 700 square feet is affected. *(fact or figure)*
3. The bare or gravel back yard at about 2230 Tilden Street in Route 102 is mapped as buildings and paving. Similar yards elsewhere are mapped as dry ground. About 0.02 acre is affected. *(fact or figure)*
4. The accuracy sheet says every field point lies at least 4 feet from a mapped edge. Eleven of the 118 are closer, the nearest about 2.5 feet. The accuracy result itself does not change. *(fact or figure)*

The verdict: The map, acreages and accuracy table are complete, consistent with each other and ready for the Board. A few small patches carry the wrong cover, most visibly the water tank's shadow drawn as building, but they barely change any route's acreage.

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
| What it does best | The map follows the image closely, gives shaded ground its real cover, and its acreages trace by formula to pixel counts that match company records. | The map follows the photo closely, shadows and look-alike surfaces included, and its acreages tie exactly across raster, sheet and workbook. | A clean, shadow-free land cover map whose raster, sheet and workbook agree exactly and follow nearly every rule in the client's exhibit. |
| What holds it back | A few small patches are misclassified, including the Well 4 tank shadow mapped as building, and the note on point-to-edge distance is slightly wrong. | A few small patches are in the wrong class, and the note on how far check points sit from edges is slightly overstated. | A few small yard and shadow patches are misclassified, and the claim about field points' distance from mapped edges is slightly wrong. |
| Why this grade | All three files meet the specification and are ready for the Board. Changed sites are handled correctly and the perfect accuracy score is honestly qualified. The known errors are hundredths of an acre and would not alter any budget. | All three files meet the specification and can go to the Board as delivered. Sites changed since the flight are handled correctly, the accuracy limits are stated honestly, and the known errors are too small to affect budgets. | The Board can use all three files as delivered. Changed sites, artificial turf and shade were handled correctly, acreages reconcile, and accuracy limits are stated honestly. The confirmed errors cover hundredths of an acre and would not affect budgets. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All three files meet the specification, and the map closely follows the photograph. The few misdrawn yards total under a tenth of an acre in 54, change no route's standing, and fall within the uncertainty already disclosed.
- **Nothing** (the middle answer). All three files meet the specification. The mislabelled yard patches total about 3,000 square feet of 54 acres, moving route figures by about 0.02 acre. No budget or turf decision changes, and the message warns about parcel-level errors.
- **Nothing**. The map follows the rules and beats the required accuracy. The misdrawn yards and tank shadow total about 0.07 of 54 acres, too little to change route budgets or turf priorities, and the message advises checking individual parcels.

So the judges left nothing to do. But 3 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **51 minutes**
  - Redraw the open yard behind 2230 Tilden as dry ground, keeping trees, outbuilding and driveway; then recount acreages and update the workbook, map sheet and message for all three corrections. (35 minutes)
  - Trace the Well 4 tank's true round edge on the image and change the shadow crescent on its west and northwest side from buildings and paving to dry ground. (8 minutes)
  - Redraw the sunlit brown wedge behind 2226 Dunmore as dry ground, leaving only the small patio against the house as paving. (8 minutes)
- **51 minutes** (counts)
  - Redraw the open yard as dry ground, keeping garage, driveway and trees; then, once for all three fixes, update the raster, acreages, map sheet, accuracy check and message. (35 minutes)
  - Trim the tank outline to its bright round roof and change the dark crescent of shaded gravel on its north and west sides to dry and bare ground. (8 minutes)
  - Trace the real back edge of the house and the small patio, then change the rest of the wrongly grey wedge to dry and bare ground. (8 minutes)
- **56 minutes**
  - Redraw the open yard at 2230 Tilden as dry ground, keeping trees, house, garage and driveway; then once, for all three fixes, update the acreages, workbook, map sheet and message. (40 minutes)
  - Trim the Well 4 tank to its true round edge and change the crescent of shadow on its north-west side to dry and bare ground. (8 minutes)
  - Redraw the brown wedge behind 2226 Dunmore as dry and bare ground, leaving only the small patio against the house as paving. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The back yard of 2230 Tilden St (Route 102) is mapped entirely as buildings and paving apart from its trees. The image shows open gravel or bare soil, which should be dry and bare ground, roughly 1,000 square feet. *(fact or figure)*
2. At the Well 4 yard (Route 104), the water tank's shadow on gravel is mapped as part of the tank, so the tank is drawn too large. The client's rules class shaded ground by its surface: about 1,000 square feet should be dry ground. *(fact or figure)*
3. Behind the house at 2226 Dunmore St (Route 101), a wedge of sunlit brown yard is mapped as buildings and paving. Apart from a small patio it should be dry and bare ground, about 620 square feet. *(fact or figure)*

Slips that would do no harm:

1. In the back yard of 2202 Halloran St (Route 101), a square-edged block of open lawn beside the trees is mapped as tree canopy. It should be irrigated grass, about 470 square feet. *(fact or figure)*
2. The workbook's accuracy note says every check point stands at least 4 feet from any mapped edge. Eleven of the 118 are closer, the nearest about 2.5 feet. *(fact or figure)*

The verdict: A sound, complete and presentable map: acreages add up, all 118 field checks match, and its limits are stated openly. A few yards and one tank shadow are wrongly shown as paving, which barely moves route totals but misleads for those properties.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | better | about the same | about the same |
| Coverage | about the same | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Shadows, parked cars, artificial turf and lawns changed since the flight are handled correctly almost everywhere, giving clean acreages the Board can use. | A clean, presentation-ready map and matching acreages, with candid advice on how far the perfect check score can be trusted. | Delivers a clean, board-ready map and reconciled acreages, and says plainly that the perfect field-check score flatters the map. |
| What holds it back | A few yards, and the water tank's shadow, are mapped as buildings and paving when they should be dry ground. | Two back yards and the water tank's shadow are mapped as buildings and paving when they should be dry ground. | Two back yards and the Well 4 tank shadow are mapped as paving or building when they are dry ground. |
| Why this grade | All three files follow the client's standards and the map sheet is ready to present. The confirmed mapping errors cover about 0.1 percent of the tract, and the message is candid about the limits of the perfect score. | All three files meet the specification and the Board can use them. The confirmed mapping errors total well under one percent of the tract, so route budgets hold, though a few individual yards are wrong. | All three files meet the specification and are ready for the Board. The misclassified yards total well under a tenth of an acre in 54, so route budgets hold, though a few parcels are visibly wrong. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Raster format: 1000x800, 8-bit, one band, EPSG 2229, origin 6551000/1849600, NoData 0, scheduled palette. All as Exhibit A asks.
- Recounted pixels by route from the raster and route polygons: every class and route count matches the workbook exactly. Acres, percents and totals agree across workbook, map sheet and message.
- Minimum mapping unit: no patch under 16 pixels in any class, with 4- or 8-neighbour connection.
- Field checks: sampled the raster at all 118 points. 118 of 118 agree on August 2025 cover and 114 of 118 (96.6%) on March codes. Error matrix and the four changed sites are correct.
- Play field 2.33 ac and park lawn about 0.67 ac confirmed from the raster.
- Compared the raster with the colour and near-infrared image across the tract. Artificial turf, rubber surfacing, tank roof, channel lining, pools and canopy are classed as Exhibit A directs. Found two local errors, listed below.
- Map sheet: 17 x 11 in, scale measures 1 in = 150 ft, colours match the schedule, and all required elements are present and readable.
- Measured the distance from each check point to the nearest mapped class edge: 11 of 118 are closer than the 4 ft the workbook states.

Inspector 2:

- Recounted the raster by route polygon (pixel centers): all 25 class/route counts, the acres and the percents match the workbook, map sheet and message exactly.
- Raster format: 1000x800, 8-bit, one band, EPSG 2229, same grid as the orthoimage, NoData 0, scheduled colors. No unmapped pixels inside the tract and none mapped outside it.
- Minimum mapping unit: no patch under 16 pixels in any class.
- Sampled the raster at all 118 field points: 118 of 118 agree on August 2025 conditions and 96.6% on March codes. The four changed sites are handled correctly, and the error matrix formulas are right.
- Elderwood School play field 2.33 ac is confirmed. The three replaced lawns match the field remarks.
- Map sheet: one page, 17 x 11 in, drawn at 1 in = 150 ft. Every required element is present and readable, and the figures match the workbook.
- Compared the map with the true-color and infrared image tile by tile. Artificial turf, painted courts, rubber surfacing, vehicles and most shade are classed correctly. A few interior patches are wrong.
- An independent block-wise reclassification, trained on the interiors of the map's own patches, agreed on about 93% of pixels. That is consistent with the 93 of 100 the author disclosed.
- Measured each check point's distance to the nearest mapped class edge: 11 points are closer than the 4 ft claimed.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Mapped area is 54.30 acres (about 591,275 pixels of 4 sq ft). By route: 101 = 8.54, 102 = 6.54, 103 = 15.08, 104 = 14.20, 105 = 9.93 acres, from the route polygons. Class acres must sum to these.
   - The work **agrees**
2. Reference tract acres by class after the 16-pixel minimum unit: tree/shrub 6.36 (11.7%), irrigated grass 8.86 (16.3%), dry/bare 8.22 (15.1%), buildings/paving 30.38 (56.0%), water 0.47 (0.9%). From the known cover of the scene. A sound classification should land within about 10% of each figure (a test random forest with no manual editing gave 6.63, 8.79, 8.51, 29.90, 0.47).
   - The work **agrees**
3. Reference acres by route (tree, irrigated grass, dry/bare, built/paved, water): 101: 1.31, 1.44, 1.06, 4.64, 0.10; 102: 1.09, 1.25, 0.93, 3.25, 0.02; 103: 1.58, 3.84, 2.33, 7.24, 0.09; 104: 1.93, 2.06, 2.88, 7.08, 0.25; 105: 0.44, 0.28, 1.02, 8.18, 0.01. Expect wider relative spread in the small cells.
   - The work **agrees**
4. Route 103 (School) has the most irrigated grass, about 3.8 acres or 25% of the route, mainly the school play field and front lawn. Route 105 is over 80% buildings and paving. Route 104 has the most dry/bare ground (about 2.9 acres) and the most water (about 0.25 acre).
   - The work **agrees**
5. Four field checks changed after the flight and are scored on flight-date cover given in Remarks: FC-004, FC-072 and FC-096 were irrigated grass (2); FC-043 was tree canopy (1). Leaving these four out with a stated reason is also workable, giving 114 points.
   - The work **agrees**
6. With those four restored, the 118 reference points are: tree 28, irrigated grass 27, dry/bare 23, built/paved 30, water 10. These are the reference totals of the error matrix. Overall agreement must be at least 85% (100 of the 118 is 84.7%, so 101 or more); a good map scores above 90%.
   - The work **agrees**
7. Class calls fixed by Exhibit A: covered round tank at the Well 4 yard, concrete channel lining, red rubber play area and artificial turf are class 4. Artificial turf (about 0.2 acre in the tract) looks green but has low near infrared. Shaded ground takes its underlying class and the raster has no value but 1 to 5 inside the tract, 0 outside.
   - The work **agrees**
8. Raster is 1,000 by 800 pixels at 2.0 ft, EPSG 2229, upper left corner 6,551,000 E, 1,849,600 N. At 1 inch = 150 feet the tract (1,853 by 1,422 ft) measures about 12.4 by 9.5 inches and fits the 17 by 11 sheet with a side panel.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
