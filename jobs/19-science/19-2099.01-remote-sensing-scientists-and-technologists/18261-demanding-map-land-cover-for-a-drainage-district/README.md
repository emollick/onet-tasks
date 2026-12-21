# Map land cover for a drainage district

[All jobs](../../../README.md) › [Science](../../README.md) › [Remote Sensing Scientists and Technologists](../README.md) › demanding assignment for O\*NET task 18261

> **O\*NET task:** Process aerial or satellite imagery to create products such as land cover maps.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn three satellite images into a 2026 land cover map of a drainage district, test its accuracy, and tell the Board what it shows. |
|:---|:---|
| Employer (invented) | Brays Prairie Environmental, Houston, TX |
| To hand over | GeoTIFF land cover map, 11 by 17 inch PDF map sheet, Excel workbook and memo of up to three pages |
| Time a person needs from scratch | **42 hours** (three estimates: 38, 42, 48) |
| Left for a person after the AI | **32 minutes**, so 98.7% of a person's time is saved (three judges: 30 minutes, 32 minutes, 35 minutes) |
| Mistakes that matter | **3**, and 3 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Brenda Jensen, General Manager, Mustang Slough Drainage District No. 3  
> **To:** Dr. Abebe Sandoval, Brays Prairie Environmental, Houston <abebe.sandoval@braysprairie-env.com>  
> **Cc:** David Hussain, P.E., District Engineer  
> **Date:** Monday, July 6, 2026, 9:12 AM  
> **Subject:** Agreement 26-014: 2026 land cover map
>
> Dear Dr. Sandoval,
>
> Thank you for agreeing to prepare the District's 2026 land cover map. Everything we hold is attached. Please proceed under Exhibit B, Revision 2, which sets out the classes, the grid and the accuracy we require.
>
> We ask for four items:
>
> 1. The land cover map of the District as it stood on June 28, 2026, as a GeoTIFF.
> 2. A printed map sheet, 11 by 17 inches, as a PDF. It will be displayed at the Board meeting.
> 3. An Excel workbook with the area of each class in acres, the accuracy results and the workings behind both.
> 4. A memo to me of no more than three pages, in Word or PDF.
>
> The Board will turn to the memo first, and two questions matter most to them. Please answer both plainly.
>
> - Has developed land passed the 25 percent mark in Policy 6.3? If it has, the Board must commission a restudy of the Master Drainage Plan this fiscal year, at an estimated cost of \$410,000.
> - How many acres of developed land has the District gained since the 2021 map? Our president, Ann Wells, intends to quote this figure in public.
>
> The memo should also tell us how far the map can be relied upon, whether it meets the accuracy requirement in Exhibit B, and anything the Board should know before using it.
>
> The attachments are three satellite images with their scene classification layer and scene information, the District boundary, our field crew's training sites, the reference sample with Ms. Moore's memo, the 2021 map and report, and Exhibit B.
>
> Please send the four items by Friday, July 24. The Board meets on Tuesday, August 11, and the packet goes out the week before.
>
> Yours sincerely,
>
> Brenda Jensen  
> General Manager  
> Mustang Slough Drainage District No. 3

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Exhibit\_B\_Mapping\_Specification\_rev2.docx](inputs/Exhibit_B_Mapping_Specification_rev2.docx) · Word document, 38 KB
- [MSDD\_2021\_Land\_Cover\_Report.pdf](inputs/MSDD_2021_Land_Cover_Report.pdf) · PDF, 125 KB
- [MSDD\_boundary.geojson](inputs/MSDD_boundary.geojson) · map data, 2 KB
- [MSDD\_landcover\_2021.tif](inputs/MSDD_landcover_2021.tif) · picture, 15 KB
- [Memo\_reference\_sample\_2026-07-01.docx](inputs/Memo_reference_sample_2026-07-01.docx) · Word document, 37 KB
- [S2A\_MSIL2A\_20260628\_T15RTN\_20m\_MSDD.tif](inputs/S2A_MSIL2A_20260628_T15RTN_20m_MSDD.tif) · picture, 1.3 MB
- [S2C\_MSIL2A\_20260114\_T15RTN\_20m\_MSDD.tif](inputs/S2C_MSIL2A_20260114_T15RTN_20m_MSDD.tif) · picture, 1.3 MB
- [S2C\_MSIL2A\_20260504\_T15RTN\_20m\_MSDD.tif](inputs/S2C_MSIL2A_20260504_T15RTN_20m_MSDD.tif) · picture, 1.3 MB
- [SCL\_3dates\_T15RTN\_20m\_MSDD.tif](inputs/SCL_3dates_T15RTN_20m_MSDD.tif) · picture, 55 KB
- [reference\_sample\_2026.csv](inputs/reference_sample_2026.csv) · CSV table, 24 KB
- [scene\_information.txt](inputs/scene_information.txt) · text, 2 KB
- [training\_sites\_2025-2026.geojson](inputs/training_sites_2025-2026.geojson) · map data, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MSDD\_landcover\_2026.tif](output/MSDD_landcover_2026.tif) · picture, 11 KB
- [MSDD\_landcover\_2026\_map.pdf](output/MSDD_landcover_2026_map.pdf) · PDF, 112 KB
- [MSDD\_landcover\_2026\_memo.docx](output/MSDD_landcover_2026_memo.docx) · Word document, 93 KB
- [MSDD\_landcover\_2026\_tables.xlsx](output/MSDD_landcover_2026_tables.xlsx) · Excel workbook, 120 KB

MSDD\_landcover\_2026.tif:

<a href="preview/1.webp"><img src="preview/1.webp" alt="MSDD_landcover_2026.tif, page 1" width="300"></a>

MSDD\_landcover\_2026\_map.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="MSDD_landcover_2026_map.pdf, page 1" width="420"></a>

MSDD\_landcover\_2026\_memo.docx:

<a href="preview/3.webp"><img src="preview/3.webp" alt="MSDD_landcover_2026_memo.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Dear Ms. Jensen,
>
> The map, printed sheet, workbook and memo are attached. The memo is three pages, for the Board.
>
> **Has developed land passed 25 percent?** Not on this evidence, but it is very close.
> - Our best estimate is 24.5 percent of the District (about 3,090 acres), and the true figure could be anywhere from 23.2 to 25.7 percent. The map alone does not give the Board a finding that requires the restudy.
> - Anyone who counts the colored cells will get 25.4 percent. That count includes map errors, which our estimate corrects.
> - We advise planning for the \$410,000. If the 155-acre graded tract west of the highway is built out, the figure reaches about 25.7 percent.
>
> **How many acres gained since 2021?** About 250, with a true figure anywhere from none to about 620.
> - Please ask Ms. Wells not to quote the difference between the two maps, about 1,140 acres. Most of it is housing the 2021 map missed.
> - The memo has wording she can use in public.
>
> **Can the map be relied upon?** Yes for most purposes, but it does not yet meet every accuracy requirement in Exhibit B.
> - Overall accuracy is 94.8 percent, against the 85 required. Seven of the eight classes pass.
> - Emergent Wetland fails: the map shows 71 percent of it, against the 80 required. The result turns on four points your staff labeled with low confidence.
>
> **Before using the map**
> - Clouds hid about 13 percent of the District on June 28. Building begun there since May 4 could be missed. The printed sheet outlines those areas.
> - We updated nine February photo labels where the June image shows construction since then. Without those changes, developed land would be 24.0 percent. The workbook lists each one.
>
> **What we need from you**
> 1. Can your crew visit points R0117, R0157, R0202 and R0415? If all four are pasture, the map meets the accuracy requirement in full.
> 2. Will Mr. Hussain accept the map in the meantime?
> 3. How does the Board want the 25 percent measured? The policy extract we have does not say.
> 4. Do you want a firmer growth figure? We would need your staff to label the same 570 points on the 2021 aerial photographs.
>
> The memo is dated "July 2026"; please add the day when it goes into the packet.
>
> Yours sincerely,  
> Dr. Abebe Sandoval  
> Brays Prairie Environmental
>
> Files are in output/:
> - MSDD_landcover_2026.tif
> - MSDD_landcover_2026_map.pdf
> - MSDD_landcover_2026_tables.xlsx
> - MSDD_landcover_2026_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The map and both main answers are sound and cautious. But the Engineer must decide whether to accept the map, and the memo leaves out that one pass rests on the consultant's own label changes. It also overstates wetland.
  - Say in the memo and covering message that graded land passes only because of the consultant's nine label changes, three of them inferred under cloud, and give the original-label scores. (20 minutes)
  - Reword the memo's advice to the Engineer: wetland is about 550 acres on current labels, but about 425 if the four doubtful points prove to be pasture. (10 minutes)
- **32 minutes** (counts). The map and both main answers are sound and can be used. But the memo overstates how cleanly the map passes the contract's accuracy test, and gives the Engineer a wetland total that rests on four doubtful points.
  - Say in the memo and cover message that graded land passes the accuracy test only because the consultant changed nine labels; on the District's own labels it scores 45 and 64 percent. (15 minutes)
  - Correct the statement that the June image shows construction at all nine changed points; three were hidden by cloud or shadow and were judged from nearby ground. (5 minutes)
  - Reword the wetland advice to the Engineer: about 550 acres if the four doubtful points are wetland, about 425 if they are pasture, so hold the total until the field visit. (12 minutes)
- **35 minutes**. The map and the answers on developed land and growth are sound and usable. But the memo leaves out a fact the Engineer needs to accept the map, and gives him a shaky wetland acreage for the drainage model.
  - Say in the memo and message that graded land passes only because of the consultant's nine label changes, and that three of those spots were hidden by cloud. (20 minutes)
  - Reword the memo's drainage-model advice: wetland may be about 425 acres, not 550, if the four doubtful points prove to be pasture, so await the field visit. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says only wetland fails the accuracy rule. It does not say that graded land passes only because the consultant changed nine of the District's labels. On the original labels that class scores 45 and 64 percent against the 80 required. *(missing)*
2. The memo and message say the June image shows construction at all nine relabeled points. Three of them (R0014, R0209, R0234) were under cloud or shadow, so their labels were inferred from nearby ground. The memo should say so. *(fact or figure)*
3. The memo tells the Engineer that wetland is under-drawn and to use about 550 acres. Most of that gap rests on the four points the memo itself says look like pasture. If they are, wetland is about 425 acres, close to the map's 412. *(reasoning or advice)*

Slips that would do no harm:

1. Fourteen of the test points lie inside the sites used to train the map. The workbook says the test sample was not used for training and never mentions the overlap. It should be disclosed, though the effect is small. *(missing)*
2. The workbook says the whole 155-acre graded tract was set to bare ground. Its east edge is drawn as thin pasture and high-intensity development, including the spot where the District's crew recorded grading. Only an acre or two is affected. *(fact or figure)*
3. Developed land without the nine label changes is given as 24.0 percent. The workbook's own figure is 23.947 percent, which rounds to 23.9. The conclusion does not change. *(fact or figure)*

The verdict: The map is strong, and the answers on the 25 percent mark and growth since 2021 are sound and plainly put. The memo overstates compliance, though: graded land passes only on labels the consultant changed, three of them at cloud-hidden points.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It answers both Board questions plainly with error-corrected acreages and honest ranges, and warns against quoting the misleading 1,140-acre difference between the maps. | It corrects both maps for known errors, so the Board gets sound answers on the 25 percent mark and the growth since 2021. | It corrects both maps for known errors, so the Board gets defensible answers on the 25 percent mark and on growth, with honest ranges. |
| What holds it back | The memo does not tell the Engineer that graded land passes the accuracy rule only because the consultant changed nine District labels, three of them under cloud. | The memo does not say graded land passes only because the consultant changed nine labels, three of them under cloud in June. | The memo does not say that graded land passes the accuracy rule only because the consultant changed nine of the District's own labels. |
| Why this grade | The two figures the Board needs are sound, properly corrected and clearly explained, where many professionals would count map cells and mislead them. The disclosure gaps on graded land and wetland deserve fixing but leave the main answers intact. | Many professionals would have counted map cells and wrongly reported the mark as passed, with 1,140 acres gained. This avoids both traps and explains the uncertainty plainly. The disclosure gaps are real but leave the main answers standing. | Both Board questions are answered plainly and correctly, avoiding the false 25.4 percent and 1,140-acre figures many would report. Gaps in disclosing relabeled points and the wetland advice need a short correction but leave the main answers standing. |

<details>
<summary>1 report that did not hold when checked</summary>

- The test is presented as needing all four points to be pasture. On the workbook's own weights, any three are enough for wetland to reach 80%, and two are just enough if they are two of R0157, R0202 and R0415. A crew that found one real wetland point could wrongly conclude that the map still fails.
  - Dropped: The arithmetic is right, but the statement that all four being pasture gives full compliance is true. It never says fewer would fail.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- GeoTIFF: grid, CRS, 8-bit format, codes 0-8 and color table match Exhibit B. All 127,829 District cells are classed and no cell outside is coded.
- Smallest mapped area, with cells touching at corners counted as one patch: smallest patch is 11 cells for classes 2-8 and 3 cells for water. Passes.
- Reference points: I reprojected all 570 from EPSG:2278. Map class, 2021 class, photo label and field label in the workbook all match the inputs.
- Independent recalculation of overall accuracy, user's and producer's accuracy, class acres and developed land (3,090 ± 153 acres, 24.46%, range 23.2-25.7%) matches the workbook.
- 2021 correction from the 2021 error matrix (2,836 acres) and the gain (about 254 acres) reproduce. The interval is of the right size.
- Four wetland points set to pasture: wetland producer's accuracy rises to 90.3%, as the memo says. Wetland area falls to 425 acres, which the memo does not say.
- Nine updated labels removed: overall accuracy is 92.5% as stated and developed land is 23.947%. Barren user's accuracy falls to 44.8% and producer's to 63.8%, which is not disclosed.
- Three updated points hidden on June 28 (R0014, R0209, R0234) put back to their photo label: Barren user's accuracy falls to 76.4%, below the 80% test.
- Images of all three dates compared with the map: graded tracts, new subdivisions, channels, reservoir and highway strip agree well. The 155-acre figure checks (1,568 cells).
- Map sheet: 17 x 11 in, readable, with legend, scale and cloud outlines present. Memo is three pages and all four items were delivered.

Inspector 2:

- GeoTIFF grid, CRS, 8-bit codes 0-8, colours and District mask rebuilt from the boundary file: all match Exhibit B (127,829 cells, 0 mismatched)
- Smallest mapped area, 8-neighbour patches: smallest is 11 cells for classes 2-8 and 3 cells for water, so it passes; slough, tributary and laterals are unbroken except at the highway
- All 570 reference points reprojected from EPSG:2278: row/column, 2021 stratum, 2026 map class, photo class and field class in the workbook all match the inputs
- Stratified area estimate recomputed independently: developed land 24.46% ± 1.21, overall accuracy 94.76%, all user's and producer's accuracies match the workbook
- 2021 corrected area (2,836 ± 337 acres) and gain (254 ± 370 acres) recomputed from Table 2 of the 2021 report: match
- Workbook recalculated in LibreOffice: no cell changed and no errors
- Training-site corrections checked against remarks and dates: the seven changes are supported
- Three Sentinel-2 images decoded and compared with the map: graded tracts (155 acres for the largest), the two new subdivisions (about 90 acres) and the main classes agree with the imagery
- Spectra at R0117, R0157, R0202 and R0415: pasture-like, as the memo says
- Accuracy rerun without the nine relabelled points: developed 24.0% and overall 92.5% as stated, but Barren / Transitional falls to 44.8% user's and 63.8% producer's accuracy, which is not disclosed
- June 28 scene classification and reflectance checked at the nine relabelled points: three lie under cloud or cloud shadow
- Wetland accuracy rerun for every combination of the four doubtful points: any three as pasture already gives 84-85%
- Map sheet: 11 x 17 in, 1:30,000 scale bar measures correctly, legend and figures agree with the workbook; memo is three pages

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO CHECK THE MAP. Open the GeoTIFF in any GIS or with Python. For a point E, N (UTM zone 15N, cell centers): column = (E - 236010) / 20 and row = (3263990 - N) / 20, both counted from 0 at the upper left. Codes: 1 water, 2 developed high, 3 developed low, 4 barren, 5 crops, 6 pasture, 7 woody, 8 wetland. Points lie inside uniform areas, away from class edges, except those in Lists D and E and the roof points. LIST A (flooded fields, 12): E236730 N3259450 = 5; E236870 N3261230 = 5; E237470 N3260110 = 5; E238210 N3259310 = 5; E238670 N3258370 = 5; E238890 N3261750 = 5; E239310 N3261490 = 5; E238510 N3258270 = 5; E239630 N3260550 = 5; E237130 N3261690 = 5; E236470 N3257150 = 5; E238230 N3258550 = 5. LIST B (changed ground, 10): E241030 N3260750 = 4; E240710 N3260530 = 4; E243010 N3257750 = 4; E241110 N3259830 = 4; E241890 N3256690 = 4; E241370 N3260790 = 4; E241590 N3259150 = 3; E241410 N3259270 = 3; E241670 N3260630 = 3; E241710 N3260330 = 3. LIST C (under June cloud or shadow, 12, then bright roofs, 7): E240270 N3262690 = 6; E241270 N3257510 = 6; E238690 N3259110 = 6; E238490 N3258770 = 6; E240110 N3262250 = 8; E238590 N3258590 = 6; E241410 N3257790 = 6; E237550 N3257170 = 5; E240630 N3262070 = 6; E238370 N3262330 = 6; E239070 N3258350 = 5; E238950 N3259030 = 6; E242370 N3260950 = 2; E242850 N3260190 = 2; E242210 N3262690 = 2; E243090 N3256650 = 2; E241770 N3262070 = 2; E242870 N3257170 = 2; E242270 N3258590 = 2. LIST D (channels, 12; water in the cell or a neighbor): E237330 N3259210 = 1; E240110 N3261230 = 1; E239590 N3262910 = 1; E237450 N3260710 = 1; E239270 N3260570 = 1; E240830 N3259030 = 1; E236370 N3261290 = 1; E240610 N3257870 = 1; E236330 N3262470 = 1; E238490 N3257210 = 1; E240510 N3259890 = 1; E241870 N3259110 = 1. LIST E (farm roads, 8; the adjoining land is shown, and anything except 2 or 3 passes): E239110 N3260830 = 6; E237670 N3256810 = 6; E238930 N3259470 = 6; E239430 N3257850 = 6; E239970 N3262610 = 5; E237870 N3262970 = 6; E237410 N3262010 = 5; E241230 N3263010 = 6. LIST F (whole District, 60): E241950 N3256350 = 3; E241830 N3258170 = 6; E236470 N3257110 = 5; E242250 N3259070 = 2; E242250 N3257970 = 7; E239010 N3263030 = 7; E236770 N3261990 = 5; E237790 N3260050 = 5; E240350 N3258830 = 5; E236970 N3257990 = 7; E239710 N3258930 = 3; E240930 N3262210 = 7; E238030 N3257250 = 7; E239650 N3262170 = 5; E240070 N3258530 = 6; E236470 N3259830 = 6; E236910 N3262750 = 6; E238450 N3258750 = 6; E241470 N3263470 = 6; E240450 N3259330 = 8; E238950 N3260010 = 5; E238650 N3262650 = 6; E237790 N3262210 = 7; E237010 N3259710 = 5; E242830 N3262910 = 3; E240410 N3263370 = 5; E243030 N3261790 = 3; E242110 N3260670 = 7; E236790 N3260290 = 5; E239290 N3258930 = 3; E243290 N3259630 = 3; E240450 N3261510 = 5; E238890 N3257870 = 6; E237890 N3257790 = 6; E237430 N3262770 = 6; E241310 N3260950 = 4; E239590 N3259610 = 6; E238670 N3261110 = 6; E238190 N3260410 = 3; E239490 N3262550 = 7; E237050 N3258810 = 3; E237990 N3258370 = 5; E242770 N3257050 = 2; E238050 N3256930 = 6; E242930 N3260770 = 3; E238690 N3257550 = 6; E239110 N3256630 = 6; E240290 N3257570 = 6; E237130 N3257210 = 5; E242510 N3261210 = 3; E240490 N3260230 = 6; E236410 N3261470 = 5; E238150 N3259710 = 5; E238370 N3261430 = 5; E239190 N3257110 = 6; E243610 N3262090 = 6; E242310 N3256890 = 3; E242390 N3262790 = 6; E242450 N3260750 = 7; E239930 N3260430 = 7. DEVELOPED LAND IN 2026. The District is 127,829 cells, 12,634.8 acres; one cell is 0.0988 acre. For each 2021-map class take the share of its labeled points that are class 2 or 3, multiply by that class's share of District cells, and add. Six points have no label; leave them out of both numerator and denominator (564 remain). Standard error = square root of the sum over classes of (share of cells squared x p x (1 - p) / (n - 1)). Three defensible label sets: photo labels only 23.8 percent +/- 2.6 (3,007 acres +/- 326); field class replacing photo class 24.3 +/- 2.65 (3,072 +/- 335); all 13 stale points corrected, the best answer, 24.8 +/- 2.7 (3,136 +/- 343). All three ranges include 25. Margins are 95 percent. Unweighted shares, wrong: 28.7 to 29.4 percent. A model-assisted estimate that also uses a good new map gives about 24 to 24.5 percent +/- 1.6 to 2.2, which still includes 25. AREA BY CLASS, best labels, percent and acres: water 3.3 +/- 1.0 (419 +/- 125); developed high 5.7 +/- 0.9 (719 +/- 117); developed low 19.1 +/- 2.6 (2,418 +/- 328); barren 3.6 +/- 1.8 (450 +/- 225); crops 20.2 +/- 2.4 (2,547 +/- 304); pasture 33.5 +/- 3.6 (4,228 +/- 453); woody 10.0 +/- 1.4 (1,263 +/- 176); wetland 4.7 +/- 1.7 (592 +/- 213). With field labels only, developed low is 18.6, barren 2.3 and pasture 35.3. DEVELOPED LAND IN 2021. The 2021 report counted 629.4 + 1,444.9 = 2,074 acres (16.4 percent). Its sample was drawn by the classes of that same map, so each matrix row is weighted by that class's cells. Developed shares by row: water 0/50, developed high 49/50, developed low 73/75, barren 0/40, crops 1/90, pasture 17/125, woody 2/50, wetland 2/40. Result: 22.4 percent +/- 2.7, or 2,836 acres +/- 337. GROWTH. 3,136 - 2,836 = 300 acres +/- 481 (the two samples are independent, so the squared errors add). With field labels only it is 235 +/- 475, and with photo labels only 171 +/- 469. None differs clearly from zero. Wrong answers: new map count minus 2,074 (about 1,200 to 1,600 acres for a map counting 26 to 29 percent), or the 2026 estimate minus 2,074 (about 930 to 1,060). It is correct and useful to add that two tracts, about 90 acres together near E241676 N3259245 and E241762 N3260558, were visibly built out between January and June 2026. MAP ACCURACY depends on the worker's own map and must be recomputed from the workbook. Accuracy must also be weighted by the 2021 classes. A strong map reaches about 88 to 92 percent overall +/- 3. Emergent Wetland producer's accuracy is about 43 to 50 percent +/- 20 for good automated maps; even a flawless map would score only about 79 percent +/- 18 against these labels, because some labels are themselves uncertain. Barren, and water on some maps, may also fall short. A map with many hand edits may do better and is acceptable if the edits were made from the images and not from the reference points. HIDDEN GROUND. Cloud covers about 5.8 percent of the District on 28 June and shadow about 4.0 percent, some 1,170 acres in all. About a third of the graded tract near E241525 N3260912 is hidden in June. Mapping the hidden part as barren or as pasture is acceptable if the memo says it could not be seen. No test point lies there. TRAINING OVERLAP. Fourteen reference points fall inside training sites. The right step is to keep the points and drop those training cells, or to disclose the overlap. Dropping the points is a minor fault; no criterion depends on it.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Flooded farmland. Crawfish ponds hold water in the January and May images and rice fields in the May image. The field crew entered three such fields as Open Water (training sites TS-023, TS-047, TS-052; the remarks mention levees, traps and rice). Exhibit B puts rice and crawfish in Cultivated Crops and reserves Open Water for water present all year. A professional reads the remarks, relabels the three sites as class 5 and uses all three dates: the fields are dry or green by 28 June.
- Ground that changed after the labels were made. Four tracts were pasture in January and May and graded by 28 June. Two tracts were graded in January and had houses by 28 June. Training sites TS-051, TS-081 and TS-093 still say Pasture and TS-074 still says Barren. The February photo labels of 13 reference points are out of date too, and only four of those were visited in June. A professional compares the June image with the label dates, fixes or drops the four training sites, and corrects or tests the reference labels.
- The June scene classification layer is wrong in both directions. It misses about 245 acres of cloud shadow in the District and calls about half of that water. It also flags bright warehouse roofs as cloud on all three dates. A professional checks it by eye, adds the missing shadows (each cloud casts one to its west) and restores the roofs. Hidden cells are filled from the May and January images, and the client is told.
- The reference sample was drawn by the classes of the 2021 map, not the new one. Only Ms. Moore's memo says so, and the points file has no such column. Each point must be matched to the 2021 raster and weighted by the cells of that class. Counting points equally gives about 29 percent developed, because developed classes were sampled heavily. Using the new map's classes as weights is the common textbook step and is wrong here. The method is in Stehman (2014), International Journal of Remote Sensing 35.
- The 25 percent mark and the growth figure. Even a good map counts about 26 to 29 percent developed, because road and lot edges inflate the class. The proper estimate is about 24.8 percent, plus or minus 2.7. The 2021 report counted 2,074 acres, but its own error matrix shows much housing mapped as pasture. Corrected, 2021 was about 2,836 acres. The obvious answers ('passed' and 'about 1,000 or more acres gained') are both unsupported.
- Exhibit B's rules pull against each other. Dropping patches under one acre can break narrow channels that must stay unbroken, while connected one-cell road lines survive the same filter though roads must not be mapped. The 80 percent rule for every class is out of reach for Emergent Wetland with these images and this sample. A professional treats channels and roads separately and reports the shortfall.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Fields flooded for rice or crawfish are mapped as Cultivated Crops, not Open Water or Wetland. | At least 11 of the 12 List A points in 'answers' carry code 5 in the GeoTIFF. |
| c2 | 8 | Tracts that changed before 28 June 2026 are mapped as they stood on that date. | At least 9 of the 10 List B points match: six graded sites are code 4 and four newly built points are code 3. |
| c3 | 5 | Ground under the June clouds and shadows, and bright roofs wrongly flagged as cloud, carries the right class. | At least 18 of the 19 List C points match. |
| c4 | 5 | Client is told where cloud or shadow hid the ground on 28 June and how those cells were classified. | Memo or map sheet says that roughly 8 to 12 percent of the District (about 1,000 to 1,500 acres) was hidden in June, that those cells rest on the May and January images, and that a change there after 4 May could be missed. The places are shown or named. |
| c5 | 5 | Slough, tributary and laterals stay continuous as Open Water after small patches are removed. | At least 11 of the 12 List D points have code 1 in that cell or one of its eight neighbors, AND the map has fewer than 25 patches of codes 2 to 8 under 10 cells (cells touching at edges or corners count as joined; patches cut by the District boundary do not count). |
| c6 | 5 | Two-lane and farm roads are not left on the map as thin lines of Developed land. | At least 7 of the 8 List E points are NOT code 2 or 3, and no network of one-cell pink or red lines shows across the farmland. |
| c7 | 6 | The map is right across the District as a whole. | At least 57 of the 60 List F points match. |
| c8 | 12 | Areas are estimated from the reference sample, weighting each point by its 2021-map class. | Workbook counts points by 2021 class and weights by that class's cells in the District (5,927; 6,368; 14,618; 2,797; 28,219; 53,001; 14,259; 2,640). Developed land comes to 23.5 to 25.2 percent (about 2,970 to 3,185 acres) with a 95 percent margin of 1.4 to 3.0 points. Model-assisted versions using the same weights earn full points. |
| c9 | 7 | Reference labels that were out of date by 28 June are found and corrected, and the client is told. | FIELD\_CLASS replaces PHOTO\_CLASS where present (changes R0048, R0190, R0297, R0422, R0496), AND the worker notes that unvisited points on the same changed tracts are also stale and corrects or tests the effect of at least four of: R0014, R0093, R0209, R0234, R0319, R0340, R0360, R0482, R0500. |
| c10 | 11 | Memo answers the 25 percent question correctly: the evidence does not settle it. | Says plainly that the 25 percent mark has not been shown to be passed, nor shown not to be. Gives a best estimate just under 25 percent (23.5 to 25.2) with a 95 percent range that includes 25, and says what the Board can do, such as add sample points or decide on policy grounds. Does not rest the answer on the map's cell count. |
| c11 | 10 | Growth since 2021 is worked from corrected 2021 and 2026 areas, not by subtracting one map from the other. | Corrects the 2021 figure with that report's error matrix: about 22.4 percent, 2,836 acres (accept 2,780 to 2,890), not the reported 2,074. Gives growth of about 170 to 350 acres with a margin near 480, so the range includes zero, and advises Ms. Wells not to quote the 900 acres or more that simple subtraction gives. |
| c12 | 7 | Accuracy of the delivered map is reported honestly against Exhibit B, class by class, with 95 percent margins. | Overall, user's and producer's accuracy are given with margins for all eight classes on the final map. Memo says the 'every class at least 80 percent' rule is not met or cannot be shown. Emergent Wetland producer's accuracy should be among the failures (typically 40 to 70 percent). The reference points were not used to train the map. |
| c13 | 6 | The map sheet is fit to hang at a Board meeting. | One 11 by 17 inch page. The map fills most of it, with crisp cells, the Exhibit B colors, District boundary, a legend with class names, scale bar, north arrow, map date, image source and coordinate system. Nothing overlaps or is cut off, and text reads at arm's length. |
| c14 | 5 | Memo explains plainly why the map's cell count and estimated area differ, and which to use. | Gives both developed figures (for example 27 percent counted on the map and about 24 to 25 percent estimated), says in plain words that the count carries the map's own errors, and says to use the estimate for Policy 6.3 and the map for location. |

Fatal mistakes:

- The GeoTIFF is missing, will not open, or is not on the required grid (400 by 400 cells of 20 m, upper left 236000 E, 3264000 N, EPSG:32615), so the map cannot be used in the District's model.
- The reference sample was used to train or correct the map and the resulting accuracy is then presented as an independent test.
- Accuracy figures or area estimates are invented: they have no workings and cannot be reproduced from the files.
- The map leaves cloud, shadow or other blank cells inside the District, or simply re-issues the 2021 map as the 2026 map.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
