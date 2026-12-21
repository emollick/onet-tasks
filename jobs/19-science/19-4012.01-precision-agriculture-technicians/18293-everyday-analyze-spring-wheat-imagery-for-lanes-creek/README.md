# Analyze spring wheat imagery for Lanes Creek Farm

[All jobs](../../../README.md) › [Science](../../README.md) › [Precision Agriculture Technicians](../README.md) › everyday assignment for O\*NET task 18293

> **O\*NET task:** Analyze remote sensing imagery to identify relationships between soil quality, crop canopy densities, light reflectance, and weather history.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Analyze four satellite scenes of a farm's wheat to show how soils and spring weather shaped the canopy, and pick the spots to walk. |
|:---|:---|
| Employer (invented) | Steele Creek Farm & Timber Management, Charlotte, NC |
| To hand over | PDF imagery report (3 to 4 pages) and Excel workbook |
| Time a person needs from scratch | **18 hours** (three estimates: 18, 18, 18) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 3 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Roger Vasquez <rvasquez@steelecreekfarmtimber.com>  
> **To:** Precision Ag Desk  
> **Cc:** Crystal Sanchez  
> **Date:** Monday, May 11, 2026, 8:12 AM  
> **Subject:** Lanes Creek wheat imagery
>
> Morning!
>
> The May 6 scene for Lanes Creek came in Friday, so we finally have all four dates for the wheat. Can you do the imagery analysis on the full set? Crystal is walking the farm with Justin Hawkins on Thursday and John Singh, our agronomist, wants to read it before then, so Wednesday noon would be great.
>
> What I keep going back and forth on: the farm looked pretty even in March and now it's all over the place. How much of that is the ground, how much is this spring's weather, and what's left that neither one explains? So please show how the canopy has tracked the soils at each date and what the rain was doing in between. Crystal took canopy readings on March 17, the same day as that scene, so use those to put real ground cover numbers on the March picture.
>
> Then give Crystal the spots worth her boots. Where, about how many acres, what the imagery shows and what she should check when she gets there. If there's a field we can't really judge from this last scene, say so.
>
> Wheat only please, the corn is barely up.
>
> Send me:
>
> - a PDF report, 3 or 4 pages, maps and charts in it, something Crystal can carry and John can argue with
> - an Excel workbook with the numbers behind it
>
> Everything's attached: the imagery zip (readme inside), field and soil layers that Rosa exported, the weather station file, and the field records workbook. Justin keeps that log himself and it's in good shape.
>
> Oh, and the Wrights, who own the farm, may ask for a copy later, so keep it readable.
>
> Thanks a bunch,  
> Roger
>
> Roger Vasquez  
> Director of Farm Operations  
> Steele Creek Farm & Timber Management, Charlotte, NC

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LanesCreek\_2026\_field\_records.xlsx](inputs/LanesCreek_2026_field_records.xlsx) · Excel workbook, 10 KB
- [LanesCreek\_S2\_L2A\_2026.zip](inputs/LanesCreek_S2_L2A_2026.zip) · ZIP archive, 1.6 MB
- [LanesCreek\_fields.geojson](inputs/LanesCreek_fields.geojson) · map data, 7 KB
- [LanesCreek\_soils.geojson](inputs/LanesCreek_soils.geojson) · map data, 44 KB
- [LanesCreek\_station\_daily.csv](inputs/LanesCreek_station_daily.csv) · CSV table, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LanesCreek\_2026\_Wheat\_Imagery\_Numbers.xlsx](output/LanesCreek_2026_Wheat_Imagery_Numbers.xlsx) · Excel workbook, 1.2 MB
- [LanesCreek\_2026\_Wheat\_Imagery\_Report.pdf](output/LanesCreek_2026_Wheat_Imagery_Report.pdf) · PDF, 1.7 MB

LanesCreek\_2026\_Wheat\_Imagery\_Report.pdf (the first 2 of 4 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="LanesCreek_2026_Wheat_Imagery_Report.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="LanesCreek_2026_Wheat_Imagery_Report.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Roger,
>
> The four-page report and the workbook for the Lanes Creek wheat are ready. Page 4 is a walk sheet Crystal can pull out and carry.
>
> **How much is ground, weather, or neither**
> - **Ground and weather:** Soil type accounts for 71% of the canopy variation on May 6, up from 38% on March 17. The dry spring is what brought it out. The station caught 1.14 in. from March 17 to May 6, against about 6.2 normal, and the thinnest soil faded first and hardest. One season can't split ground from weather any finer than that.
> - **March:** It was less even than it looked. Crystal's readings ran from 43% to 75% green cover, and the wheat averaged about 60%.
> - **Neither one:** Three spots and one whole field are left over.
>
> **Where to send Crystal**
>
> | Spot | Where | Acres | What I think it is |
> |---|---|---|---|
> | 1 | LC-8, northwest | 3 | Normal on April 11, then fell off hard. I'd check leaf disease first, but the imagery can't confirm it. LC-8 got no fungicide. |
> | 2 | LC-3, north-south strip | 6 | Looks like two topdress passes missed or badly shorted. |
> | 3 | LC-1, southeast | 2 | Thin, rocky ground the soil map doesn't show. |
> | 4 | LC-5, whole field | 43 | Behind at all four dates. Soil pH tested 5.2 and the lime isn't spread yet. |
>
> If she runs short of time, spots 1 and 2 matter most.
>
> **Can't judge:** LC-2. Cloud shadow and a safety margin around it cover 37% of the field on May 6. LC-6 also lost 19% to cloud.
>
> **Before Thursday**
> - **Ask Justin about LC-3.** His log shows the whole field topdressed at 90 lb, started March 6 and finished March 9. The strip is about 180 ft wide, twice his boom, so it's worth asking before the Wrights see the report.
> - **For John:** The soil test is one sample per field from November 2024, so LC-5 needs fresh pH samples. Nothing in the report estimates yield.
>
> The workbook's numbers are complete, but I couldn't run a last formatting pass. Some headings are in a different font, and the Read me sheet prints across two pages.
>
> Files are in output/:
> - LanesCreek_2026_Wheat_Imagery_Report.pdf
> - LanesCreek_2026_Wheat_Imagery_Numbers.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 3 |
| Without it | 40 minutes | 3 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **35 minutes**. The maps, spots, acres and walk sheet are sound and usable. But the report blames the weather on rain alone, missing a damaging freeze, and leaves out a field history fact the agronomist needs to judge disease.
  - Add the hard freeze of March 21 to 23 to the weather story, say what the images can and cannot show about it, and tell Crystal how to check for damage. (25 minutes)
  - Say that the failing patch's field, LC-8, was also the only wheat planted into disked corn stubble, in both the cause table and the walk sheet. (10 minutes)
- **40 minutes** (counts). The maps, acres, rain figures and walking spots are sound and answer the request. But Roger asked about spring weather, and a hard freeze goes unmentioned, as does a field-history fact the agronomist needs. Both are short additions.
  - Add the March 21-23 hard freeze (low of 19.3 F) to the weather explanation, say how far it could explain the fading, and add freeze-damage checks to Crystal's walk sheet. (30 minutes)
  - Say in the report and walk sheet that the failing LC-8 patch is in the only wheat field planted into corn stubble and disked, which matters when judging disease. (10 minutes)
- **40 minutes**. The maps, figures and walk sheet are sound and answer the request. But the report blames weather on rain alone, missing a hard freeze, and leaves out a field history fact the agronomist needs to judge disease.
  - Add the March 21-23 hard freeze (low of 19.3 F) to the weather explanation, say what the images can and cannot show about it, and give Crystal freeze-damage checks. (30 minutes)
  - State that the failing LC-8 field is the only wheat planted into corn stubble and the only one disked, and adjust the disease checks for that patch. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The report treats spring weather as rain alone. The farm's station logged a hard freeze on March 21-23, down to 19.3 F, between two scenes. It should be named as a possible cause or ruled out, and Crystal told to check for freeze damage. *(missing)*
2. For the failing patch in LC-8, the report mentions only the skipped fungicide. The field log also shows it is the only wheat planted into corn stubble, and the only field disked. The agronomist needs that to judge disease. *(missing)*
3. The page 1 map of what soil does not explain paints wheat along many soil lines as normal when it is well below its soil's average. LC-5 gets a false healthy ring and the LC-3 strip looks broken. No note says the map was adjusted. *(layout or craft)*

Slips that would do no harm:

1. The workbook says only spots 1 to 3 and LC-5 met its size and strength rule. Patches of about 0.6 to 1 acre in LC-1, LC-3 and LC-4 also meet it. They lie mostly along soil lines, and their exclusion should be stated. *(fact or figure)*
2. The walk sheet says every compare point is on the same soil as its spot. At stop B in LC-2, one point is on Badin soil and the other on Tatum, so a difference there could just be soil. *(fact or figure)*

The verdict: The soil, rain and ground-cover numbers hold up, and the walk sheet sends Crystal to the right places. But it never mentions a hard March freeze, omits the corn stubble behind the worst patch, and its main map hides weak wheat along soil lines.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It separates soil, drought and unexplained trouble with real numbers, then gives Crystal a one-page walk sheet with coordinates, comparison points and specific checks. | It separates soil, weather and leftover problems with numbers, then gives Crystal four well-diagnosed spots with coordinates, comparison points and specific checks. | It splits soil, weather and leftover causes with real numbers, then gives Crystal a one-page walk sheet with coordinates, comparison points and specific checks. |
| What holds it back | It never mentions the hard March freeze, or that the failing LC-8 patch sits in the only field planted into corn stubble. | It never mentions the hard March freeze, or that the failing LC-8 patch sits in the only disked, corn-stubble wheat field. | It never mentions the March 21-23 hard freeze or LC-8's corn stubble and disking, both of which the agronomist needs to judge causes. |
| Why this grade | It answers all Roger's questions, finds the real trouble spots, admits what cannot be judged and is ready to carry. The missed freeze and stubble history are real gaps, but the walk would still go right. | It answers all of Roger's questions, finds the real trouble spots and is ready to carry into the field. The missed freeze and corn stubble matter, but the walk would still go to the right places. | It answers every question Roger asked, finds the right trouble spots and handles the cloud honestly. The missed freeze and corn stubble are real gaps, but the walk would still go to the right places. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The report answers every question, gives Crystal precise stops and checks, and flags the field that can't be judged. The loose wording in the workbook, missing shading note and uneven fonts would not change what anyone does Thursday.
- **Nothing** (counts). The report answers every question, flags the field that can't be judged, and gives Crystal clear places and checks. The misworded workbook note, unexplained gray shading and uneven formatting would not change what anyone does Thursday.
- **Nothing**. The report answers every question asked. The walking points, rainfall and image values I checked match the source files. The faults are a loosely worded workbook note, an unexplained gray map background and plain formatting; none changes Thursday's walk.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The workbook says only spots 1 to 3 and field LC-5 met its stated test for a trouble spot. LC-5 falls short of the cutoff, and several patches up to 1 acre pass. It should state that ground near soil lines was screened out. *(fact or figure)*
2. The walk-sheet map shades fields from light to dark gray, but nothing on the page says what the shading means. The legend should say lighter gray is thinner wheat on May 6. *(layout or craft)*
3. The workbook was sent with unfinished formatting: headings mix two fonts, and the Read me sheet prints with its labels on one page and the explanations on another. The message admits this. *(layout or craft)*

The verdict: The report soundly separates soil, dry weather and unexplained trouble, and gives Crystal accurate places to walk with sensible checks. Its faults are small: a misstated rule for choosing spots, an unexplained map shading and unfinished workbook formatting.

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
| What it does best | It separates soil, weather and unexplained trouble with real numbers, then gives Crystal a one-page walk sheet with coordinates, comparison points and specific checks. | It separates soil, weather and unexplained trouble with numbers, then gives Crystal a walk sheet with coordinates, comparison points and specific checks. | It separates soil, weather and unexplained trouble with numbers, then gives Crystal a one-page walk sheet with coordinates, comparison points and specific checks. |
| What holds it back | The workbook went out with unfinished formatting and misstates which patches met its own test for a trouble spot. | The workbook went out with mixed fonts, a badly printing Read me sheet, and a stated spot-screening rule that LC-5 does not actually meet. | The workbook went out with mixed fonts and awkward printing, and its stated rule for picking trouble spots does not match LC-5. |
| Why this grade | It answers every question Roger asked, finds the real trouble spots, admits what the images cannot show, and can be used in the field as is. The slips are small and confined to labels and workbook formatting. | It answers the manager's real question, finds the hidden trouble spots, admits what cannot be judged, and is ready to carry into the field. The slips are cosmetic or buried in workbook notes. | It answers every question asked, finds the real problem spots, admits what the imagery cannot show, and can be carried into the field as is. The flaws are small workbook and map-legend slips. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed NDRE and NDVI from the raw bands with the (DN-1000)/10000 offset: all 15,660 Pixels rows match to 4 decimals on all four dates, and field, soil and cloud flags all match
- Split of variation: soil 24/38/61/71%, three spots 9% and LC-5 plus LC-6 4% in May, total variance 37 to 120; all reproduced
- Acres by field and soil, and May 6 readable share (LC-2 63%, LC-6 81%, 56% of LC-6 Goldston lost): all match
- Cover calibration: slope 147.7, intercept -2.1, R squared 0.91, leave-one-out error 3.4 points, farm mean 60%: all match
- Rain, prorated normals and ETo between scenes (2.80, 0.64, 0.50 in.; 1.14 against 6.19) and drawdown: match the station file
- LC-3 strip: 5 to 6 pixels wide on the 10 m bands, full field length, absent March 17 and present April 11; about 180 ft and 5.8 ac hold up
- All walk-sheet coordinates fall in the stated field; compare points for spots 1 to 4 are on the same soil and outside the spot; the B points are under shadow
- Planting, topdress, fungicide, pH and lime statements checked against the field log and soil test: correct
- Applied the workbook's stated spot rule to the May 6 pixels: result does not match its claim (see mistake)
- Viewed all four report pages and most of the workbook page images: nothing unreadable or contradicting the text; workbook formatting flaws are disclosed in the message

Inspector 2:

- Rebuilt NDRE/NDVI from the raw bands with the readme offset: all 15,660 rows on the Pixels sheet match to rounding, and field, soil, edge and readable flags match 100%
- Wheat acres: pixel count gives 387; field boundaries match the log within 0.1 ac; soil acres 50/156/60/86/35 confirmed
- Share explained by soil: 24%, 38%, 61%, 71% on the four dates reproduced; total variance up 3.2 times from March to May
- Rain, prorated normals and ETo between scenes, February 5.61 in., 1.14 vs 6.19 in., and the drawdown crossing dates: all confirmed
- Cloud and shadow mask widened 2 pixels: LC-2 37% lost, LC-6 19%, LC-5 8%, LC-1 5%; 56% of LC-6 Goldston lost: confirmed
- Canopy calibration: all 20 stops fall in their logged fields; my single-pixel fit gives R2 0.92, the workbook's 3x3 fit 0.91; wheat mean 60% confirmed
- Spots 1 to 3: acres (3.1, 5.8, 1.8) confirmed; strip dip spans 6 pixels, about 180 ft, shows no overall offset in March and is clear in April and May
- Walk coordinates: every point falls in the stated field, compare points are on the same mapped soil as their spots, and both B points are under shadow
- LC-5 is below the comparison average on every soil at all four dates: confirmed
- Field log, soil test, variety, planting, topdress and fungicide facts checked against the records workbook: no errors
- Applied the stated 'what counts as a spot' rule to May 6: other patches also pass it and the LC-5 field average does not
- Looked at all four PDF pages and the workbook page images: legible, no overlaps that hide content; page 4 map shading has no key

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Mean wheat NDVI by soil, Feb 20 / Mar 17 / Apr 11 / May 6 (DN offset removed, cloud and shadow masked, 15 m inside field edge, all nine fields): Tatum TaB .49/.69/.85/.75; Badin BaB .47/.65/.80/.65; Goldston GoC .46/.62/.69/.47; Cid CmB .42/.57/.78/.64; Chewacla ChA .41/.60/.84/.82. Leaving out late-planted LC-6 raises TaB, BaB and GoC by about .02 to .03 in Feb and by .02 in Mar. Values within about .02 are fine; different buffers and masks shift them slightly.
   - The work **differs, and the work is right**: Workbook NDVI runs slightly higher because it uses seven comparison fields away from soil lines; same pattern.
2. The soil ranking flips with the weather. In Feb and Mar the wet soils (CmB, ChA) are thinnest; by May 6 ChA is best and shallow GoC is worst. Pixel correlation of NDVI with available water storage is about 0 in Feb and 0.1 in Mar, then 0.7 in Apr and 0.8 in May. Map unit explains about 17%, 29%, 62% and 71% of NDVI variation on the four dates (about 52%, 51%, 59% and 70% without LC-6).
   - The work **agrees**
3. Weather: Dec to Feb rain 14.08 in against 10.8 in normal (wet). March 2.17 against 4.1; April 0.59 against 3.7. Between scenes, start date excluded and end date included: Feb 20 to Mar 17 2.80 in rain, 2.26 in ETo; Mar 17 to Apr 11 0.64 in rain, 3.20 in ETo; Apr 11 to May 6 0.50 in rain, 4.39 in ETo. The 6.5 in shortfall from Mar 17 to May 6 exceeds storage on GoC (1.5 in), BaB (3.9), CmB (4.3) and slightly TaB (6.2), but not ChA (8.4).
   - The work **agrees**
4. March 17 ground cover: 20 Canopeo stops against NDVI give about cover % = 125 to 130 x NDVI - 19 to 22, R2 about 0.88. Mean cover is roughly TaB 66%, BaB 62%, GoC 58%, ChA 56%, CmB 52%. The fit belongs to March and should not be carried to the May scene, when heads and senescence change the signal.
   - The work **differs, and the work is right**: Uses NDRE instead of NDVI; fit is slightly better (R2 0.91 against 0.88) and limited to March.
5. LC-3 strip to walk: straight north-south band about 180 ft wide (two 90 ft boom passes), full field length, about 5 ac, centre near 35.0274, -80.3439. No difference on Feb 20 or Mar 17; after the Mar 9 topdress it falls behind its neighbours: NDRE .51 against .64 on Apr 11 and .40 against .54 on May 6 (NDVI .79 against .85, .64 against .75). Crosses soil lines, so a missed or short nitrogen pass is the likely cause.
   - The work **agrees**
6. LC-8 patch to walk: about 4 ac on deep Tatum near 35.0195, -80.3482. Normal through Apr 11 (NDVI .84 against .85), then .44 against .74 on May 6. Not soil or drought pattern. Field was corn stubble with no fungicide, so check for disease (head, root or crown) and lodging.
   - The work **agrees**
7. LC-1 spot: about 2 ac mapped Badin near 35.0261, -80.3525. Even with Badin in Feb, then .69 against .81 on Apr 11 and .45 against .66 on May 6, matching Goldston. Likely an unmapped shallow-rock inclusion; probe for depth. This one is ground plus dry weather.
   - The work **agrees**
8. Field-wide exceptions and limits: LC-5 runs .06 to .08 below the same soils elsewhere on all four dates, in line with pH 5.2 and lime not spread. LC-6 is .16 low in Feb and .13 in Mar, then level by Apr 11, from Nov 22 planting. In LC-2 about 40% of the field is lost to cloud shadow on May 6 and cannot be judged; LC-6 loses about 18% and LC-5 about 7% to cloud.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
