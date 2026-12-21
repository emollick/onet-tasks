# Map wetland inundation from six satellite scenes

[All jobs](../../../README.md) › [Science](../../README.md) › [Remote Sensing Technicians](../README.md) › everyday assignment for O\*NET task 19806

> **O\*NET task:** Provide remote sensing data for use in addressing environmental issues, such as surface water modeling or dust cloud detection.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn six Sentinel-2 scenes into water masks and a table of flooded acres per wetland cell, checked against field observations, for a water budget model. |
|:---|:---|
| Employer (invented) | Gar Slough Mitigation Bank, Houston, TX |
| To hand over | Six water mask GeoTIFFs, one CSV table and a short readme |
| Time a person needs from scratch | **7 hours** (three estimates: 7, 7, 8) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#gar-slough-hydro** · Mon, Sep 14, 2026
>
> **Julie Rios** 9:52 AM  
> @Kimberly Park hi, between calls, sorry for the pile-on. I need the 2026 inundation set for the Gar Slough water budget model. Calibration run is Thursday morning, so end of day Wednesday please
>
> **Julie Rios** 9:53 AM  
> six Sentinel-2 clips, Jan to Aug, are in the folder with the cell polygons. GSMB_inundation_request_2026.xlsx has my rules, scene info, Layla's field checks and the table columns
>
> **Julie Rios** 9:55 AM  
> what I need back:
> - a water mask for each scene, GeoTIFF, six total
> - the obs table, one CSV, acres wet per cell per date
> - a short readme.txt: what index and cutoff(s) you used, how it did against the field checks by date, anything I should know about a particular scene or cell. Half a page is plenty, it gets pasted in the model log
>
> **Julie Rios** 9:56 AM  
> last year's set only picked up open water and came out way low. If it's wet under the maidencane it has to count. You pick the method, but use the same one on all six dates so I can compare them
>
> **Layla Begay** 10:03 AM  
> points are from the Feb 19, May 5 and Jun 24 walks. Heather and I did Feb and June, I did May alone. W-7 is all willow and ash, we were standing in water you won't see from above
>
> **Julie Rios** 10:04 AM  
> yep, W-7 is covered in the rules
>
> **Julie Rios** 10:11 AM  
> and please don't fill in anything under cloud. A blank is fine, a guess will wreck the calibration. Barbara is showing the Corps the results on the 24th
>
> **Julie Rios** 10:12 AM  
> ok next meeting, thank you!!

Files that came with it ([all of them as text](inputs-as-text.md)):

- [GSMB\_S2\_L2A\_20260115.tif](inputs/GSMB_S2_L2A_20260115.tif) · picture, 392 KB
- [GSMB\_S2\_L2A\_20260219.tif](inputs/GSMB_S2_L2A_20260219.tif) · picture, 392 KB
- [GSMB\_S2\_L2A\_20260410.tif](inputs/GSMB_S2_L2A_20260410.tif) · picture, 392 KB
- [GSMB\_S2\_L2A\_20260505.tif](inputs/GSMB_S2_L2A_20260505.tif) · picture, 392 KB
- [GSMB\_S2\_L2A\_20260624.tif](inputs/GSMB_S2_L2A_20260624.tif) · picture, 392 KB
- [GSMB\_S2\_L2A\_20260813.tif](inputs/GSMB_S2_L2A_20260813.tif) · picture, 392 KB
- [GSMB\_cells.geojson](inputs/GSMB_cells.geojson) · map data, 4 KB
- [GSMB\_inundation\_request\_2026.xlsx](inputs/GSMB_inundation_request_2026.xlsx) · Excel workbook, 14 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [GSMB\_inundation\_obs\_2026.csv](output/GSMB_inundation_obs_2026.csv) · CSV table, 2 KB
- [GSMB\_water\_20260115.tif](output/GSMB_water_20260115.tif) · picture, 39 KB
- [GSMB\_water\_20260219.tif](output/GSMB_water_20260219.tif) · picture, 39 KB
- [GSMB\_water\_20260410.tif](output/GSMB_water_20260410.tif) · picture, 39 KB
- [GSMB\_water\_20260505.tif](output/GSMB_water_20260505.tif) · picture, 39 KB
- [GSMB\_water\_20260624.tif](output/GSMB_water_20260624.tif) · picture, 39 KB
- [GSMB\_water\_20260813.tif](output/GSMB_water_20260813.tif) · picture, 39 KB
- [readme.txt](output/readme.txt) · text, 2 KB

GSMB\_water\_20260115.tif (map data without colors of its own, shown here in gray):

<a href="preview/1.webp"><img src="preview/1.webp" alt="GSMB_water_20260115.tif, page 1" width="300"></a>

GSMB\_water\_20260219.tif (map data without colors of its own, shown here in gray):

<a href="preview/2.webp"><img src="preview/2.webp" alt="GSMB_water_20260219.tif, page 1" width="300"></a>

GSMB\_water\_20260410.tif (map data without colors of its own, shown here in gray):

<a href="preview/3.webp"><img src="preview/3.webp" alt="GSMB_water_20260410.tif, page 1" width="300"></a>

GSMB\_water\_20260505.tif (map data without colors of its own, shown here in gray):

<a href="preview/4.webp"><img src="preview/4.webp" alt="GSMB_water_20260505.tif, page 1" width="300"></a>

GSMB\_water\_20260624.tif (map data without colors of its own, shown here in gray):

<a href="preview/5.webp"><img src="preview/5.webp" alt="GSMB_water_20260624.tif, page 1" width="300"></a>

GSMB\_water\_20260813.tif (map data without colors of its own, shown here in gray):

<a href="preview/6.webp"><img src="preview/6.webp" alt="GSMB_water_20260813.tif, page 1" width="300"></a>

Covering note. The graders had it too.

> Julie, the 2026 set is ready: six water masks, the obs table (54 rows) and the readme for your model log. The masks agree with 89 of the 90 usable field checks (98.9%, target 90%).
>
> **Method:** I used one rule on all six dates. A pixel is wet if MNDWI (the green/shortwave-infrared water index) is above -0.30 and B11 reflectance is below 0.14. The usual MNDWI cutoff of 0 found only 13 of the 30 wet checks standing in plants; this rule finds 29.
>
> | Date | Field checks matched |
> |---|---|
> | Feb 19 | 30 of 31 |
> | May 5 | 31 of 31 |
> | Jun 24 | 28 of 28 (3 more were under cloud) |
>
> I set the cutoffs using these same checks, so this isn't an independent test. January, April and August have no checks.
>
> **Before Thursday's run:**
> - **Five blanks:** W-1, W-2 and W-5 on Apr 10, and W-4 and W-9 on Jun 24, were less than 80% clear. The masks still show the clear part of those cells, so don't total it.
> - **Two partials:** W-3 on Apr 10 and W-6 on Aug 13 report only what was seen, not scaled up.
> - **W-7 is not a drawdown record:** it goes from 27.8 acres in February to 2.5 in April and 0.5 in May, as the canopy leafs out. Only one of Layla's six wet checks there was picked up. Keep it strictly as a lower bound, including the 0.0 in August.
>
> **Outside the cells:**
> - **Rice field:** it maps wet in June under a full crop, with no field check to confirm it.
> - **Roadside ditch:** it is only a pixel or two wide and has gaps, so use it for wet or dry, not area.
>
> I checked that the masks open correctly and match your scene grid, but I didn't have GIS software here. Please drop one into your GIS before the run.
>
> Files are in output/:
> - GSMB_water_20260115.tif
> - GSMB_water_20260219.tif
> - GSMB_water_20260410.tif
> - GSMB_water_20260505.tif
> - GSMB_water_20260624.tif
> - GSMB_water_20260813.tif
> - GSMB_inundation_obs_2026.csv
> - readme.txt

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Recalculating all six maps and the 54-row table gave identical results. They follow her rules, leave clouded areas blank and match 89 of 90 field checks. One loosely worded note about a burned area changes no figure.
- **Nothing** (counts). All six maps and the 54-row table recompute exactly, follow the rules, leave cloud blank and match 89 of 90 field checks. One note on the burned area is loosely worded, but the figures are right.
- **Nothing**. All six maps and 54 table rows follow the rules, clouded cells are left blank, and 89 of 90 field checks match. One readme line about the burned area is loosely worded, but the numbers the model uses are right.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The readme says the burned north part of cell W-8 maps dry on Feb 19. Only the black stubble does; about 11.7 of the roughly 33.6 acres inside the burn outline are flooded and mapped wet. The mask and table are right. *(wording)*

The verdict: The six water maps and the acreage table follow the rules, leave clouded cells blank, and match 89 of 90 usable field checks. The only flaw is a loose readme sentence about the burned part of one cell; no figures are affected.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | One simple rule on all six dates catches water under the plants and agrees with 89 of 90 usable field checks. | One consistent rule picks up water under the marsh grass and matches 89 of 90 usable field checks, with every mask and table value reproducible. | One fixed rule catches water under marsh plants on all six dates and matches 89 of 90 usable field checks, with cloud left blank. |
| What holds it back | The readme says the burned north part of W-8 maps dry in February, though about a third of the burn outline is mapped wet. | The readme loosely says the burned north part of W-8 maps dry, when about a third of it is flooded and mapped wet. | The readme loosely says W-8's burned north part maps dry, though about a third of the burn area is mapped wet. |
| Why this grade | I rebuilt every mask and table figure from the source images and all matched. Clouded cells are left blank as ordered, water under plants is counted, and the short readme warns honestly about weak spots. One wording slip is harmless. | All six maps and the 54-row table follow her rules exactly and leave clouded cells blank. Wet marsh is counted this time. The short note warns honestly about weak spots; its one loose sentence changes no numbers. | I rebuilt the masks and table from the imagery and they matched exactly. Every rule on cloud, naming and acreage was followed, and the short note is honest about weak spots. Only one loosely worded sentence is off. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated every map and table figure from the satellite images and all matched. Wet ground under plants is counted, cloud is left blank, field agreement is 89 of 90, and the notes flag the weak spots honestly.
- **Nothing** (counts). All six maps and the 54-row table match a fresh recalculation from the images and follow the written rules. They agree with 89 of 90 usable field checks, cloud is left blank, and the weak spots are stated.
- **Nothing**. I recomputed all six maps, all 54 table rows and the field-check score from the original imagery, and everything matched. Water under plants is counted, cloud is left blank, and weak spots are clearly flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The six water maps, the acreage table and the notes follow the request, and every figure checked against the satellite files holds up. Water under marsh plants is counted, clouded cells are left blank, and the wooded cell's limits are plainly explained. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | One tested rule on all six dates catches water under marsh plants, matching 89 of 90 usable field checks while keeping cloud blank. | One consistent rule catches water under marsh plants on all six dates, matching 89 of 90 usable field checks, with every table figure reproducible. | One simple rule catches water under plants on all six dates and matches 89 of 90 usable field checks. |
| What holds it back | The cutoffs were tuned on the same field checks used to score them, so the 98.9% agreement is not independent, though it says so. | The readme is dense and slightly over the half page requested, and the cutoffs were tuned on the same points used to score them. | The readme is dense and slightly over half a page, and the cutoffs were tuned on the same checks used to score them. |
| Why this grade | I rebuilt all six maps and all 54 table rows from the source images and they matched exactly. It follows every rule, fixes last year's undercount, and warns plainly about the cells and dates to treat carefully. | Rebuilding the masks and table from the source images gave identical results. It follows every rule, leaves clouded cells blank, fixes last year's undercount, and warns plainly where the numbers shouldn't be trusted. | Recalculating every mask and table row gave the same results. Clouded areas were left blank as asked, plant-covered water is counted, and the notes honestly warn about the wooded cell, rice field and untested dates. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all six masks from the input bands (offset applied, MNDWI > -0.30 and B11 &lt; 0.14, SCL classes 0/1/3/8/9/10 = 255): 0 pixels differ on any date
- Mask format: 8-bit, single band, NoData 255, EPSG:32615, same 200 x 200 grid and transform as the scene clips, correct file names; all six open in rasterio
- Recomputed all 54 CSV rows by pixel-centre count at 100 m2 per pixel: every acreage, percent, flag, canopy value and blank matches; columns and sort order follow the Obs table tab
- Scored the field checks from the coordinates: 30/31 Feb, 31/31 May, 28/28 Jun, 89/90 overall; the one miss is 0219-03; the cloud-covered points are 0624-14, -30 and -31, as stated
- Emergent-plant wet checks: MNDWI > 0 finds 13 of 30 and the submitted rule finds 29 of 30, as stated
- W-7: 1 of 6 wet checks detected; 27.8, 2.5, 0.5 and 0.0 ac confirmed
- Cutoff sensitivity (MNDWI +/-0.05, B11 +/-0.02): largest change outside W-7 is 2.8 ac; W-7 changes by up to 10.3 ac in April, which matches the readme
- Clouded cells: the five NO\_OBS and two PARTIAL cells and their clear percentages are correct; nothing is filled in or scaled up
- Off-cell features: rice field maps wet in Apr, May and Jun only; ditch is 1 to 2 pixels wide with gaps; shop yard maps dry on all dates; stock pond maps wet on all dates
- Compared the readme and message with the brief and the Rules tab: all requested items are present, and the in-sample tuning and scene and cell cautions are disclosed

Inspector 2:

- Rebuilt all six masks from the raw scenes (offset applied, MNDWI > -0.30 and B11 &lt; 0.14, SCL 0/1/3/8/9/10 = 255): 0 pixels differ from the submitted masks on any date
- Mask format: 200x200, 8-bit, single band, NoData 255, origin 217400/3315000, 10 m pixels, EPSG:32615. All match the scene clips, and the file names follow the rule
- Recomputed all 54 CSV rows from the cell polygons by pixel centre: every acreage, percent, flag, blank, canopy value and the sort order match
- Cloud rules: five NO\_OBS rows (Apr W-1, W-2, W-5; Jun W-4, W-9) and two PARTIAL rows (Apr W-3 96.9%, Aug W-6 85.9%) are right, with nothing scaled up
- Field checks re-run: Feb 30/31, May 31/31, Jun 28/28, total 89/90 = 98.9%. The one miss is 0219-03, and the clouded points are 0624-14, -30 and -31, as stated
- Emergent-plant claim: MNDWI > 0 finds 13 of 30 wet checks and the submitted rule finds 29 of 30, as stated
- Sensitivity claim: moving MNDWI by 0.05 or B11 by 0.02 changes every reported cell by under 3 ac except W-7, which moves up to 10.3 ac in April, as stated
- W-7 claims: 27.8, 2.5, 0.5 and 0.0 ac, and 1 of 6 wet checks detected, all confirmed
- Viewed false-colour composites beside each mask: rice field is wet Apr, May and Jun only; ditch is 1 to 2 pixels wide with gaps; shop yard is dry; the burned W-8 ground maps dry apart from a wet patch of about 0.3 ac, too small to matter
- Readme covers the index and cutoffs, results by date, and scene and cell notes at about half a page. The message agrees with the files

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Cell acres by pixel-center count (100 m2 pixels): W-1 49.5, W-2 29.6, W-3 39.2, W-4 42.9, W-5 46.6, W-6 34.4, W-7 46.4, W-8 57.1, W-9 77.3.
   - The work **agrees**
2. Five of 54 rows are NO\_OBS (under 80% clear from SCL 0/1/3/8/9/10) with blank inundated acres: 2026-04-10 W-1 (0.0% clear), W-2 (0.1%), W-5 (70.5%); 2026-06-24 W-4 (64.1%), W-9 (37.7%). Two are PARTIAL: 2026-04-10 W-3 (96.9%) and 2026-08-13 W-6 (85.9%). The other 47 are OK.
   - The work **agrees**
3. Reflectance is (DN - 1000) / 10000. Without the offset, MNDWI is pulled toward zero and the same cutoff overstates water badly (for example W-1 on 2026-05-05 about 42 ac instead of about 20).
   - The work **agrees**
4. Reference inundated acres using MNDWI (B03, B11) > -0.28 and B11 &lt; 0.15, in order Jan 15, Feb 19, Apr 10, May 5, Jun 24, Aug 13: W-1 28.2, 38.5, blank, 20.2, 31.4, 5.7; W-2 14.5, 21.2, blank, 9.6, 16.7, 1.8; W-3 25.0, 32.0, 27.4, 21.3, 27.3, 10.8; W-4 34.0, 38.2, 35.9, 32.2, blank, 23.1; W-5 24.1, 35.2, blank, 17.1, 28.0, 3.8; W-6 14.6, 22.8, 17.4, 9.2, 17.7, 1.5; W-8 13.3, 25.8, 16.6, 6.8, 18.0, 0.0; W-9 47.5, 61.2, 54.7, 39.9, blank, 22.9. Other sound methods should land within about 10% or 2.5 ac, whichever is larger.
   - The work **agrees**
5. The usual open-water cut of MNDWI > 0 fails: 73 of 90 usable field checks (81%), with misses in flooded maidencane and spikerush, and acreage far too low (W-1 May 5 10.9 ac, W-6 Feb 19 11.1 ac). NDWI (B03, B08) > 0 does worse, 59 of 90. A cutoff near -0.2 to -0.35 tuned to the field points is needed.
   - The work **agrees**
6. Field checks: 102 points, less 9 in W-7 and 3 under cloud or shadow on Jun 24, leaves 90 usable (31 Feb 19, 31 May 5, 28 Jun 24). The reference method agrees on 88 of 90 (98%): 30/31, 31/31, 27/28. The minimum asked is 90%. A low MNDWI cut with no second test turns parts of the county road and shop yard wet; a B11 ceiling near 0.15 removes most of that.
   - The work **differs, and the work is right**: Slightly different cutoffs match 89 of 90; recomputing from the masks gives 30/31, 31/31, 28/28.
7. W-7 rows carry canopy = Y. Reference acres are 16.9, 25.2, 2.1, 0.4, 1.9, 0.0, depend heavily on cutoff, and are a lower bound because summer canopy hides standing water the crew recorded; the readme should say so.
   - The work **agrees**
8. Wettest date is Feb 19 and driest is Aug 13; W-8 shows no surface water on Aug 13. Masks are 200 x 200, 10 m, EPSG:32615, upper left 217400 E, 3315000 N, values 0/1/255 with 255 as NoData.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
