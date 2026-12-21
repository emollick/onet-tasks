# Build a reservoir storage table from satellite images

[All jobs](../../../README.md) › [Science](../../README.md) › [Remote Sensing Technicians](../README.md) › demanding assignment for O\*NET task 19806

> **O\*NET task:** Provide remote sensing data for use in addressing environmental issues, such as surface water modeling or dust cloud detection.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Map a reservoir's surface on twelve satellite images and turn the results into an elevation, area and storage table for a water model. |
|:---|:---|
| Employer (invented) | Crossroads Hydrographic Survey, LLC, Indianapolis, IN |
| To hand over | Excel workbook, GeoTIFF lake masks and a delivery note of up to two pages (.docx) |
| Time a person needs from scratch | **25 hours** (three estimates: 24, 25, 26) |
| Left for a person after the AI | **12 minutes**, so 99.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 12 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Douglas Wheeler <dwheeler@crossroadshydro.com>  
> **To:** Pedro Ward <pward@crossroadshydro.com>  
> **Date:** Tuesday, September 8, 2026, 10:42 AM  
> **Subject:** Stotts Fork Reservoir: elevation, area and storage for Alice Munoz
>
> Pedro,
>
> Stotts Fork Water Authority has hired us to give them an elevation, area and storage table for their reservoir model, worked from satellite images. Alice Munoz is building the model. Her data request is in the folder and it sets the range, the units and the format. Please follow it.
>
> Henry has pulled twelve Sentinel-2 dates over the lake and clipped them. The Authority sent the pool stage record and the gage station description, the 1968 area-capacity table, the 2020 drawdown inspection report and the 2023 dredging completion record. That is everything there is. Nobody is going out to survey.
>
> Please send me three things:
>
> 1. **An Excel workbook (.xlsx).** One sheet is the finished table, El. 730.0 to 744.0 every 0.5 ft, with area, storage, what each row rests on and how far off it could be. A second sheet lists all twelve images with the pool elevation at the time of the image, the lake area you mapped, and whether you used it and why.
>
> 2. **The lake masks (GeoTIFF).** One file for each image you rely on, coded the way Alice asks.
>
> 3. **A delivery note to Alice (.docx), two pages at most.** Tell her how much water comes out of the lake between El. 742.0 and El. 731.0, how sure we are of that number, and anything she has to know before she puts the table in the model. She is an engineer but she does not work with imagery, so write it for her.
>
> Alice loads the table on Monday and the 2027 drawdown plan gets written from it. I need all of it by end of day Thursday so I can read it Friday. She and Vernon are both out in the field this week, so if something has to be decided, decide it and say in the note what you did.
>
> Thanks,  
> Doug
>
> Douglas Wheeler  
> Operations Manager  
> Crossroads Hydrographic Survey, LLC  
> Indianapolis, IN

Files that came with it ([all of them as text](inputs-as-text.md)):

- [1968\_area\_capacity\_table.xlsx](inputs/1968_area_capacity_table.xlsx) · Excel workbook, 6 KB
- [2020\_drawdown\_inspection\_LDE-20-117.pdf](inputs/2020_drawdown_inspection_LDE-20-117.pdf) · PDF, 55 KB
- [Data\_request\_2026-11\_Munoz.docx](inputs/Data_request_2026-11_Munoz.docx) · Word document, 37 KB
- [S2\_T16SEJ\_lake\_B03\_10m.tif](inputs/S2_T16SEJ_lake_B03_10m.tif) · picture, 1.3 MB
- [S2\_T16SEJ\_lake\_B04\_20m.tif](inputs/S2_T16SEJ_lake_B04_20m.tif) · picture, 368 KB
- [S2\_T16SEJ\_lake\_B08\_10m.tif](inputs/S2_T16SEJ_lake_B08_10m.tif) · picture, 1.5 MB
- [S2\_T16SEJ\_lake\_B11\_20m.tif](inputs/S2_T16SEJ_lake_B11_20m.tif) · picture, 409 KB
- [S2\_T16SEJ\_lake\_SCL\_20m.tif](inputs/S2_T16SEJ_lake_SCL_20m.tif) · picture, 30 KB
- [SFR-1\_pool\_stage\_2019-2026.csv](inputs/SFR-1_pool_stage_2019-2026.csv) · CSV table, 526 KB
- [SFR-1\_station\_description.pdf](inputs/SFR-1_station_description.pdf) · PDF, 4 KB
- [SFWA\_22-04\_dredging\_completion\_record.pdf](inputs/SFWA_22-04_dredging_completion_record.pdf) · PDF, 84 KB
- [scene\_list.xlsx](inputs/scene_list.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [lake\_masks/StottsFork\_lake\_mask\_20190220.tif](output/lake_masks/StottsFork_lake_mask_20190220.tif) · picture, 2 KB
- [lake\_masks/StottsFork\_lake\_mask\_20200922.tif](output/lake_masks/StottsFork_lake_mask_20200922.tif) · picture, 1 KB
- [lake\_masks/StottsFork\_lake\_mask\_20201007.tif](output/lake_masks/StottsFork_lake_mask_20201007.tif) · picture, 1 KB
- [lake\_masks/StottsFork\_lake\_mask\_20201216.tif](output/lake_masks/StottsFork_lake_mask_20201216.tif) · picture, 1 KB
- [lake\_masks/StottsFork\_lake\_mask\_20210520.tif](output/lake_masks/StottsFork_lake_mask_20210520.tif) · picture, 2 KB
- [lake\_masks/StottsFork\_lake\_mask\_20230420.tif](output/lake_masks/StottsFork_lake_mask_20230420.tif) · picture, 2 KB
- [lake\_masks/StottsFork\_lake\_mask\_20241120.tif](output/lake_masks/StottsFork_lake_mask_20241120.tif) · picture, 1 KB
- [lake\_masks/StottsFork\_lake\_mask\_20250404.tif](output/lake_masks/StottsFork_lake_mask_20250404.tif) · picture, 2 KB
- [StottsFork\_delivery\_note\_Munoz.docx](output/StottsFork_delivery_note_Munoz.docx) · Word document, 143 KB
- [StottsFork\_elevation\_area\_storage.xlsx](output/StottsFork_elevation_area_storage.xlsx) · Excel workbook, 150 KB

lake\_masks/StottsFork\_lake\_mask\_20190220.tif (map data without colors of its own, shown here in gray):

<a href="preview/1.webp"><img src="preview/1.webp" alt="lake_masks/StottsFork_lake_mask_20190220.tif, page 1" width="420"></a>

lake\_masks/StottsFork\_lake\_mask\_20200922.tif (map data without colors of its own, shown here in gray):

<a href="preview/2.webp"><img src="preview/2.webp" alt="lake_masks/StottsFork_lake_mask_20200922.tif, page 1" width="420"></a>

lake\_masks/StottsFork\_lake\_mask\_20201007.tif (map data without colors of its own, shown here in gray):

<a href="preview/3.webp"><img src="preview/3.webp" alt="lake_masks/StottsFork_lake_mask_20201007.tif, page 1" width="420"></a>

lake\_masks/StottsFork\_lake\_mask\_20201216.tif (map data without colors of its own, shown here in gray):

<a href="preview/4.webp"><img src="preview/4.webp" alt="lake_masks/StottsFork_lake_mask_20201216.tif, page 1" width="420"></a>

lake\_masks/StottsFork\_lake\_mask\_20210520.tif (map data without colors of its own, shown here in gray):

<a href="preview/5.webp"><img src="preview/5.webp" alt="lake_masks/StottsFork_lake_mask_20210520.tif, page 1" width="420"></a>

lake\_masks/StottsFork\_lake\_mask\_20230420.tif (map data without colors of its own, shown here in gray):

<a href="preview/6.webp"><img src="preview/6.webp" alt="lake_masks/StottsFork_lake_mask_20230420.tif, page 1" width="420"></a>

Covering note. The graders had it too.

> Doug,
>
> The workbook, eight lake masks and a two-page note to Alice are ready for you to read Friday.
>
> **The answer for Alice:** going from El. 742.0 to 731.0 takes about 4,400 acre-feet out of the lake, give or take 150. The 1968 table gives about 4,980. Her 1968 starting value of 2,290 acre-feet at El. 730 should be 1,906.
>
> **What I decided, all of it stated in the note or workbook:**
> - **Datum:** everything is in NAVD88, as Alice asked. The gage and dam drawings are on the 1929 datum, 0.38 ft higher.
> - **Gage errors:** the gage read 0.21 ft high from October 2018 until its reset on October 1, 2021, so I corrected for that. It was also stuck during the 2020 low pool, so I used the inspection report's tape readings for the October 7 image.
> - **Images:** I relied on eight of the twelve. Lotus hides the shoreline in the other four, so they served only as a check, and they have no mask files.
> - **Dredging:** I put the finished dredge and bench grades into the images taken before the 2022–23 work.
> - **East cove:** it is counted only above El. 737.82. Below that, the road pipes hold its water back.
> - **Bottom storage:** it starts from the 2020 boat sounding. I made no allowance for silt since then, which could be roughly 100 acre-feet.
>
> **Look at these before it goes out:**
> 1. **Weakest part of the table:** no image falls between El. 729.1 and 733.4, and that gap includes the 731.0 hold level. The note says so plainly.
> 2. **The 2027 hold:** gage SFR-1 goes blind below El. 731.62, so it cannot read a pool held at 731.0. Someone will have to tape down from the intake tower. Vernon should hear this directly.
> 3. **The ±150:** it is my judgment backed by checks, not a formal survey error budget. My shoreline came within about 1 percent of the 2020 GNSS shoreline. The breakdown is on the Notes sheet.
>
> The note is dated September 10 and comes from Crossroads with no person named. Add a name if you want one.
>
> Files are in output/:
> - StottsFork_elevation_area_storage.xlsx
> - StottsFork_delivery_note_Munoz.docx
> - lake_masks/ (eight GeoTIFFs)

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The table, masks and note answer the request, and the lake outlines, water levels and drawdown volume held up when checked. The two wording gaps would not change the drawdown figure or how the table is used.
- **Nothing** (the middle answer). The table, masks and note follow the request, and levels, dredging and the cut-off cove are handled correctly. The two confirmed faults are small wording gaps that change neither the drawdown volume nor how Alice uses the table.
- **Nothing**. The table, masks and note meet the request and handle the height references, faulty gage, dredging and cut-off cove correctly. The unstated cove water and loose "weakest part" wording change neither the drawdown volume nor the model's results.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Reword the note's cove paragraph and the table heading to say the cove's trapped, never-measured water is missing from every row; the figures and drawdown volume stay unchanged.
- **12 minutes** (counts). Reword the note's cove item and the table heading to say the cove's unmeasured trapped water is missing from every row's storage, while the drawdown volume is unaffected.
- **15 minutes**. Reword the table heading, the note's cove and total-storage passages, and the cover message to say the cove's unmeasured trapped water is missing from every row; no figures change.

### Confirmed mistakes

Mistakes that matter:

1. The note says the east cove's trapped water is left out only below El. 737.82, and the table is headed "total storage". That water is missing from every higher row too, so those totals run slightly low. Only the Notes sheet says so. *(missing)*

Slips that would do no harm:

1. The note calls El. 730 to 733 the weakest part of the table, yet its own error figures are larger for El. 738 to 741 (up to 22 acres against 16). It never explains how it ranked them. *(wording)*

The verdict: The table, masks and drawdown volume of about 4,400 acre-feet are sound, with gage, datum, dredging and cloud problems handled correctly. The note's main fault is not saying that upper-level storage totals leave out water trapped in the east cove.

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
| What it does best | It finds and corrects the hidden traps: datum shift, misreading and stuck gage, dredging, cut-off cove and lotus, then gives one defensible drawdown figure. | It catches the datum shift, gage error, stuck gage, dredging and cut-off cove, and turns them into a drawdown volume Alice can use. | It catches the datum shift, gage error, stuck gage, dredging and cut-off cove, and turns them into a defensible drawdown volume of 4,400 acre-feet. |
| What holds it back | The note does not say that the east cove's trapped water is also missing from storage totals above El. 737.82, so those run slightly low. | The table is headed total storage, but the cove's trapped water is missing from every row and only the Notes sheet says so. | The note does not tell Alice that the east cove's trapped water is missing from every "total storage" row, not just the low ones. |
| Why this grade | The drawdown volume is sound, the table can be loaded, and the weak parts are named plainly. Most professionals would miss at least one gage, datum, dredging or cove problem. The cove omission does not change the drawdown figure. | The drawdown figure is sound and checked against field surveys, with its uncertainty stated plainly. Most professionals would miss at least one hidden data problem. The omitted cove water slightly lowers totals but leaves the drawdown volume unaffected. | The drawdown figure is sound and honestly bounded, and the table and masks follow the request. It avoids traps many professionals would miss. The omitted cove water barely affects the drawdown answer and is disclosed in the workbook. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Gage lookups: read SFR-1 at about 11:45 EST for all 12 dates, applied the -0.21 ft correction before 10/1/2021 and -0.38 ft to NAVD88. All 12 pool elevations match.
- Oct 7, 2020 level: interpolating the Oct 5 and Oct 8 tape readings gives El. 729.11. The gage was flat at 32.02 from Oct 1 to Nov 30, as stated.
- Gage bias: nine 2020 tape readings inside the gage range give 0.19 to 0.22 ft high, as stated.
- Masks: 320 x 300, EPSG:32616, correct corner, values 0/1/255 only. Pixel counts give 676, 362, 226, 229 (+99 hidden), 580, 555, 395 and 616 (+24 hidden) acres, matching the Images sheet.
- Mask outlines overlaid on the imagery: shoreline, flooded trees, cloud, road and cut-off cove are handled correctly. The quarry pond and river are excluded.
- Cloud fill on Dec 16, 2020: the lower and upper bounds recompute as 55 and 75 acres. The 69 acres used lies between them.
- Dredge polygons: Area 1 is 36.1 acres and the bench is 11.8 acres. Replacing them with finished grades reproduces the 'today' areas.
- Curve and storage: an independent monotone cubic through the mapped areas comes within about 1 to 2 acres of the Calc sheet. The storage sums and the 4,405 ac-ft drawdown are correct.
- 1968 comparison: 742.38 minus 731.38 NGVD29 gives about 4,980 ac-ft, 13 percent more than the new figure. Correct.
- Lotus images: the wet share of visible ground at El. 738.9, 740.2 and 740.6 puts the main lake within about 6 acres of the curve, so the check claim holds.
- April 2025 peak: 45.16 + 699.62 = 744.78. Correct.
- Delivery note: two pages, readable, and the chart matches the table. All requested items are present.

Inspector 2:

- Gage and datum: re-interpolated the stage record at each of the 12 image times, applied -0.21 ft before 10/1/2021 and -0.38 ft to NAVD88. All 12 pool elevations match.
- Oct 7, 2020 level: gage was flat at 32.02 from Oct 1 to Dec 1. Interpolating the Oct 5 and Oct 8 tape readings gives El. 729.11, which matches.
- Gage offset: nine in-range tape readings from 2020 show the gage 0.19 to 0.22 ft high, which supports the 0.21 ft correction.
- Masks: all eight are on the source grid (320x300, 10 m, EPSG:32616, correct corner) and use only codes 0, 1 and 255. Pixel counts reproduce every area on the Images sheet.
- Masks over imagery: outlines follow the visible shoreline. The quarry pond, river, stream channel and cut-off cove are excluded. Cloud is coded 255.
- Dec 16, 2020 cloud fill: 99 ac hidden, of which 54.8 ac was wet on Oct 7 and 74.7 ac on Sep 22. The stated 55 to 75 ac bounds are right, and 69 is plausible.
- Dredge and bench: the limit coordinates give 36.1 and 11.8 ac. Grades 733.0 and 743.5 NGVD29 convert to 732.62 and 743.12. 114,850 cu yd is 71 ac-ft.
- Area curve and storage rebuilt from the masks with a monotone cubic: areas within 0.5 ac in every row, 1,905 ac-ft at El. 730, and 4,405 ac-ft from 742 to 731.
- 1968 comparison: shifted by 0.38 ft it gives about 4,979 ac-ft between 742 and 731, matching 4,980 and 13 percent more.
- Error budget: the components combine to 69 ac-ft, as stated.
- April 2025 peak: 45.16 ft gage height is El. 744.78, as stated.
- Workbook formulas, rounding, support labels and shaded rows checked. Storage rises in every row. The note is two pages and its chart and table agree with the workbook.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. These values come from the terrain used to make the images, and were checked by a separate run of the method below on the supplied bands, which landed within 4.1 percent on every row checked and within 1.5 percent from 737.0 up. CORRECT TABLE (elevation NAVD88: area, storage), lake as it is today, cove included from 737.82 up: 730.0: 234 ac, 1,902 ac-ft; 730.5: 241 ac, 2,021 ac-ft; 731.0: 248 ac, 2,143 ac-ft; 731.5: 256 ac, 2,269 ac-ft; 732.0: 264 ac, 2,399 ac-ft; 732.5: 272 ac, 2,533 ac-ft; 733.0: 313 ac, 2,682 ac-ft; 733.5: 322 ac, 2,841 ac-ft; 734.0: 330 ac, 3,004 ac-ft; 734.5: 338 ac, 3,171 ac-ft; 735.0: 347 ac, 3,342 ac-ft; 735.5: 356 ac, 3,518 ac-ft; 736.0: 365 ac, 3,698 ac-ft; 736.5: 376 ac, 3,884 ac-ft; 737.0: 385 ac, 4,074 ac-ft; 737.5: 394 ac, 4,269 ac-ft; 738.0: 437 ac, 4,474 ac-ft; 738.5: 452 ac, 4,696 ac-ft; 739.0: 474 ac, 4,927 ac-ft; 739.5: 492 ac, 5,169 ac-ft; 740.0: 508 ac, 5,419 ac-ft; 740.5: 525 ac, 5,677 ac-ft; 741.0: 542 ac, 5,944 ac-ft; 741.5: 559 ac, 6,220 ac-ft; 742.0: 576 ac, 6,503 ac-ft; 742.5: 594 ac, 6,796 ac-ft; 743.0: 613 ac, 7,097 ac-ft; 743.5: 639 ac, 7,411 ac-ft; 744.0: 658 ac, 7,735 ac-ft. The cove's share is 33 ac at 738.0, 41 at 739.0, 48 at 740.0, 54 at 741.0, 60 at 742.0, 65 at 743.0 and 70 at 744.0. VOLUME from 742.0 to 731.0: 6,503 - 2,143 = about 4,360 acre-feet. TRUE LAKE AREA ON EACH IMAGE DATE, acres, main lake + cove, as the lake was that day: 2019-02-20 605+72; 2020-09-22 358+32; 2020-10-07 222+32; 2020-12-16 295+32; 2021-05-20 524+60; 2022-08-18 484+52; 2023-04-20 496+56; 2024-09-16 428+40; 2024-11-20 392+32; 2025-04-04 573+68; 2026-07-13 510+59; 2026-09-01 466+49. With today's bed, the main lake would be 320 at the 2020-12-16 level, 370 at 2020-09-22 and 516 at 2021-05-20. WHAT A PLAIN GREEN/NEAR-INFRARED INDEX WITH A CUTOFF OF ZERO GIVES for the main lake, so a marker can spot it: 525, 353, 220, 213, 506, 421, 490, 398, 387, 512, 418 and 408 acres in the same date order. METHOD: convert gage to NAVD88 at 11:45 Eastern Standard Time; map water on each date with a cutoff suited to that date; keep only water joined to the lake, with the cove held separately; fill cloud, lotus and algae from images at lower levels; correct the dredged area and bench; interpolate area between the good images, with steps at 732.6 (dredged floor) and 737.8 (cove); add up storage from 1,645 acre-feet at 728.86. The good images are 2020-10-07, 2020-12-16 (filled), 2020-09-22, 2024-11-20, 2023-04-20, 2021-05-20 (bench removed), 2025-04-04 and 2019-02-20. ACCEPTABLE ALTERNATIVES: any sound water index, classifier or sub-pixel method; average-end-area or conic storage formulas; leaving out the summer images or correcting them; leaving the covered part of 2020-12-16 as 255 in the mask while filling it for the table; masks showing the lake as it was on the date or as it is today, if labeled; two tables, main lake and cove, if the single-pool table is also given. The main table may leave the cove's trapped water out of total storage above 737.8 as long as this is said; it was never sounded. Any volume given for it must be called an estimate (the terrain used here holds about 77 acre-feet). DIGITAL NUMBERS: products from baseline N0400 on (2022-08-18 and later) carry a +1000 offset and earlier ones do not. This does not change an index with a cutoff of zero but does shift any other fixed cutoff. Area results show whether it was handled, so it has no criterion of its own.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Gage intake. The station description puts the intake pipe at El. 732.0 NGVD29. The stage record goes flat at 32.02 to 32.03 from early October 2020, which looks like a level of 731.4 NAVD88. The real level on 7 October comes from the tape readings in the inspection report: 747.13 - about 17.64 = 729.49 NGVD29 = 729.1 NAVD88. The tape is tied to a bench mark, so the 0.21 ft gage correction does not apply to it.
- Gage conversion. NAVD88 = 700.00 + gage height - 0.38, and a further - 0.21 before 1 October 2021. The clock is Eastern Standard Time all year, so 16:45 UTC is 11:45 in the record. It matters on 4 April 2025, when the lake was rising about 0.2 ft an hour.
- Cut-off cove. The inspection report gives a pipe invert of El. 738.2 NGVD29 under County Road 550 W. The images show the cove full at every date, even with the main lake at 729.1. Alice's model is a single level pool read at the dam, so the cove belongs in the table only at and above 737.8 NAVD88.
- The lake changed. The only low-level images (2020) predate dredging of 36.6 acres to El. 733.0 NGVD29 and the building of a 12-acre bench to El. 743.5 NGVD29. The low images have to be kept for the rest of the lake and corrected inside the two surveyed outlines in the completion record. The newest images cannot replace them: they show the lake only at 740.2 and 741.8, with plants on it.
- Water the images do not show as water. Lotus beds cover 30 to 85 acres of lake on the four July to September images, and a small algae patch near the dam does the same on 13 July 2026. Flooded leafless woods at the upper end are missed on both high-water images by the usual index cutoff of zero. A professional uses the rule that ground under water at one level is under water at every higher level, and compares flooded woods with dry woods in the same image.
- Cloud and mud. Cloud and shadow hide part of the lake on 16 December 2020, the only image between 729.1 and 736.2. Wet mud on the 2020 images reads as water in the green/shortwave index, while muddy flood water weakens the green/near-infrared one. One index with one cutoff does not suit all dates.
- Starting storage. Alice has been using the 1968 figure at El. 730. It is on the old datum and takes no account of 50 years of silt. The October 2020 sounding is the only measured volume and is better.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Pool elevation given for the 7 October 2020 image is about 729.1 ft, not about 731.4 ft. | Image sheet shows 729.1 ft NAVD88 (accept 729.0 to 729.2) for 2020-10-07, taken from the hand tape readings in Table 1 of the inspection report (17.52 ft on 10/5 and 17.69 ft on 10/8 below RM-2). The work says the gage could not be used because the lake was below its intake pipe (record flat at 32.02 to 32.03). |
| c2 | 9 | The other eleven pool elevations are corrected for datum, gage error and clock. | All within 0.1 ft of: 2019-02-20 744.45; 2020-09-22 736.2; 2020-12-16 733.4; 2021-05-20 742.0; 2022-08-18 740.6; 2023-04-20 741.3; 2024-09-16 738.9; 2024-11-20 737.4; 2025-04-04 743.55; 2026-07-13 741.8; 2026-09-01 740.2. |
| c3 | 12 | The table leaves out the east cove below about El. 737.8 and includes it above. | Table area has no cove area at rows 730.0 to 737.5 and includes it from 738.0 up (33 acres at 738.0, about 60 at 742.0), so area steps up by about 32 acres between 737.5 and 738.0. The work gives the reason: the pipe invert is El. 738.2 NGVD29 = 737.8 NAVD88, and below that the cove holds its own water and does not follow the lake. |
| c4 | 10 | Area at rows 733.0 to 736.0 reflects the lake bed after the 2022-23 dredging. | At least three of these four are within 5 percent: 733.0 = 313 ac, 734.0 = 330 ac, 735.0 = 347 ac, 736.0 = 365 ac. The work says the 2020 images predate dredging and that the 36.6-acre dredged area (floor El. 733.0 NGVD29 = 732.6 NAVD88) was added as water above that level. |
| c5 | 10 | Area at 743.0 to 744.0 includes water standing under leafless trees. | 743.0 = 612 ac, 743.5 = 639 ac and 744.0 = 658 ac, each within 3 percent (594-630, 620-658, 638-678), and the work says that flooded woods at the lake edge on 2019-02-20 and 2025-04-04 were mapped or allowed for. |
| c6 | 8 | Floating lotus beds on the summer images are not treated as dry land. | The work says the 2022-08-18, 2024-09-16, 2026-07-13 and 2026-09-01 images under-map the lake because floating plants cover water, and corrects or drops them. Rows 739.0 = 474, 740.0 = 508 and 741.0 = 543 ac are each within 3 percent (460-488, 493-524, 526-559). |
| c7 | 9 | Storage starts from the October 2020 sounding, not from the 1968 design table. | Storage at El. 730.0 is 1,840 to 1,960 acre-feet (right answer 1,902), built from 1,645 acre-feet at El. 728.86 NAVD88 (729.24 NGVD29). The note tells Alice that her 1968 figure (2,290 as printed, about 2,390 after datum conversion) is too high, by roughly 400 to 500 acre-feet. |
| c8 | 8 | Volume between El. 742.0 and El. 731.0 is stated in the note and is right. | Between 4,230 and 4,490 acre-feet (right answer about 4,360), it matches the difference between the two rows of the table, and it carries an error range of roughly 2 to 6 percent. |
| c9 | 4 | Cloud and cloud shadow over the lake on 16 December 2020 are not counted as dry ground. | The area used for 2020-12-16 without the cove is 275 to 312 acres as the lake was that day, or 302 to 337 acres after adding the dredged area. The work says how the covered part was filled, for example from the images at 729.1 and 736.2. |
| c10 | 4 | The 2023 shoreline bench is removed from areas taken from images older than the bench. | The work says the 12-acre bench on the north shore (top El. 743.5 NGVD29 = 743.1 NAVD88) is now dry ground at normal pool and takes it out of results from the 2021-05-20 or 2022-08-18 images, or uses only later images between about 737 and 743. The lake loses about 8 acres at El. 742.0. |
| c11 | 6 | The support column separates strong rows from weak ones and the error sizes are believable. | Rows are marked as resting on an image or filled in between. Rows 730.0 to about 733.0 are named as the weakest, because they lie between one image at 729.1 and a partly clouded one at 733.4, and carry a larger error than rows near 742. No row claims better than 1 percent. |
| c12 | 5 | The mask GeoTIFFs lie on the image grid, use codes 0, 1 and 255, and match the areas reported. | Files open at 320 x 300 pixels of 10 m, EPSG:32616, upper left corner 555980, 4379040. Counting the 1s in any two masks and multiplying by 0.02471 gives the acres on the image sheet, within 1 percent or with the difference explained. The quarry pond, farm ponds and river below the dam are coded 0. Spots that could not be read are 255. |
| c13 | 5 | The note explains plainly what the cove and the area jumps mean for Alice's model. | Says that at El. 731 the cove keeps a separate pool of about 32 acres at about El. 737.8 that will not drain through the outlet, that its volume was never measured, and that the area jumps near 737.8 and 732.6 are real and should not be smoothed. Within two pages, with imaging terms explained or avoided. |

Fatal mistakes:

- Table elevations are on NGVD29 or gage height while labeled NAVD88.
- Storage falls or stays level from one row to the next, so the model cannot load the table.
- The finished table is missing, or covers less than half of El. 730.0 to 744.0.
- Areas come from all water in the image frame, including the quarry pond and river, with no limit to the lake.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
