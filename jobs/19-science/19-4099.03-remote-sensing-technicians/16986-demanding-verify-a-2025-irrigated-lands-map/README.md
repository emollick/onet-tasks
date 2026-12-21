# Verify a 2025 irrigated lands map

[All jobs](../../../README.md) › [Science](../../README.md) › [Remote Sensing Technicians](../README.md) › demanding assignment for O\*NET task 16986

> **O\*NET task:** Verify integrity and accuracy of data contained in remote sensing image analysis systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Independently check a mapping firm's irrigated lands map, estimate true irrigated acreage, and advise a ground water district on billing and contract action. |
|:---|:---|
| Employer (invented) | Harrison Hollow Water Consultants, Boise, ID |
| To hand over | Two-page Word memo and Excel workbook |
| Time a person needs from scratch | **30 hours** (three estimates: 28, 30, 32) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Brenda Mensah, Manager, Owinza Flat Ground Water District  
> **To:** Crystal Gibson <crystal.gibson@harrisonhollowwater.com>  
> **Cc:** Maxine Garrett <maxine.garrett@harrisonhollowwater.com>  
> **Date:** Tuesday, February 3, 2026, 8:47 AM  
> **Subject:** Independent check of our 2025 irrigated lands map
>
> Crystal,
>
> Maxine said you would be doing this one. Pahsimeroi Mapping delivered our 2025 irrigated lands map on January 14. I need someone outside that firm to verify the data before the District relies on it. Everything they gave us is attached, along with Exhibit A from their contract and the meter rounds Dana Bailey drove last spring.
>
> Here is how we use it. The District has a 2026 mitigation cost of \$1,480,000 to recover. The board divides that by irrigated acres to set a rate, and each member is billed the rate times the acres the map shows on their ground. The board meets February 19 and again March 19. Bills go out April 1.
>
> Please tell me:
>
> 1. Whether the delivered map meets each item in section A-5 of Exhibit A, using your own figures and not the ones in their report.
> 2. How many acres were irrigated in the District in 2025, with a range I can defend if a member challenges it.
> 3. Whether I can use this map to set the rate and to bill individual members. If I can't, tell me what to do instead and what it means in dollars.
> 4. What I should do about Pahsimeroi: the \$18,600 we still owe them, and anything they need to fix, in order of importance.
>
> Send me two things:
>
> - A memo to me, Word (.docx), two pages at most. Janet Lane, our chair, will read it too. Neither of us is a mapping person, so put the answers first.
> - An Excel workbook (.xlsx) with your checks and calculations, including your record for each of the 600 reference points. Gabriel Green at Pahsimeroi will get a copy, so he needs to be able to follow how you got each number.
>
> I need both by noon on Thursday, February 12. I'm in the field most of this week and won't be able to answer questions, so if you have to assume something, say so in the memo.
>
> Thank you,
>
> Brenda Mensah  
> Manager, Owinza Flat Ground Water District
>
> **Attached:** PSA_2025-04_Exhibit_A.pdf; PMC_25-117_mapping_report.pdf; PMC_25-117_processing.log.txt; OFGWD_2025_landcover_v1_draft.tif; OFGWD_2025_landcover_v2_final.tif; OFGWD_divisions.tif; accuracy_points_v2.csv; accuracy_points_ndvi_2025.csv; training_samples_v2.csv; scene_inventory_2025.csv; OFGWD_acres_by_division_v2.xlsx; OFGWD_meter_rounds_2025.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [OFGWD\_2025\_landcover\_v1\_draft.tif](inputs/OFGWD_2025_landcover_v1_draft.tif) · picture, 84 KB
- [OFGWD\_2025\_landcover\_v2\_final.tif](inputs/OFGWD_2025_landcover_v2_final.tif) · picture, 83 KB
- [OFGWD\_acres\_by\_division\_v2.xlsx](inputs/OFGWD_acres_by_division_v2.xlsx) · Excel workbook, 6 KB
- [OFGWD\_divisions.tif](inputs/OFGWD_divisions.tif) · picture, 26 KB
- [OFGWD\_meter\_rounds\_2025.xlsx](inputs/OFGWD_meter_rounds_2025.xlsx) · Excel workbook, 9 KB
- [PMC\_25-117\_mapping\_report.pdf](inputs/PMC_25-117_mapping_report.pdf) · PDF, 132 KB
- [PMC\_25-117\_processing.log.txt](inputs/PMC_25-117_processing.log.txt) · text, 4 KB
- [PSA\_2025-04\_Exhibit\_A.pdf](inputs/PSA_2025-04_Exhibit_A.pdf) · PDF, 6 KB
- [accuracy\_points\_ndvi\_2025.csv](inputs/accuracy_points_ndvi_2025.csv) · CSV table, 64 KB
- [accuracy\_points\_v2.csv](inputs/accuracy_points_v2.csv) · CSV table, 35 KB
- [scene\_inventory\_2025.csv](inputs/scene_inventory_2025.csv) · CSV table, 5 KB
- [training\_samples\_v2.csv](inputs/training_samples_v2.csv) · CSV table, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [OFGWD\_2025\_map\_check.xlsx](output/OFGWD_2025_map_check.xlsx) · Excel workbook, 323 KB
- [OFGWD\_2025\_map\_check\_memo.docx](output/OFGWD_2025_map_check_memo.docx) · Word document, 110 KB

OFGWD\_2025\_map\_check\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="OFGWD_2025_map_check_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="OFGWD_2025_map_check_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Brenda,
>
> I've prepared the two-page memo and the Excel workbook. One item can't wait: **Pahsimeroi needs your written notice by Friday, February 13.** After that the contract treats the map as accepted and the \$18,600 comes due. You can send the notice yourself, and there is suggested wording at the end of section 4 of the memo.
>
> 1. **Does the map meet A-5?** No. It meets two of the six items.
>    - It misses many fields irrigated in spring and finished before August.
>    - The eastern 40 percent of the map sits about 108 m out of place; the limit is 30 m.
>    - The division acreage table does not match the delivered map.
> 2. **Acres irrigated in 2025:** about 186,000, with a range of 179,300 to 192,600. The map shows 165,117.
> 3. **Rate and bills:** don't use this map for either.
>    - It would set \$8.96 an acre. My acreage supports about \$7.96, with a range of \$7.68 to \$8.25.
>    - Don't use \$7.96 with this map's acres; that would collect \$166,000 too little.
>    - On February 19, give the board a planning figure only. Set the rate March 19 from the corrected map.
> 4. **Pahsimeroi:** hold the \$18,600. The memo lists the fixes in order of importance. If you send notice on February 12 or 13, the corrected map is due March 5 or 6.
>
> **Expect a challenge on accuracy.** On Pahsimeroi's own labels for the check points, the map would pass all three accuracy items. I changed 30 of their labels because the contract counts land irrigated at any time from April through October. The position and the division table fail either way.
>
> **What I assumed:** I made no field visits and did not have the aerial photographs. I judged irrigation mainly from satellite greenness through the season, supported by Dana's meter rounds. Please have your attorney confirm the notice deadline and my reading of the contract.
>
> **Before the workbook goes to Gabriel Green:**
> - It lists meter numbers, crops and field locations from Dana's rounds. Remove the "Meter rounds" sheet if you don't want to share those. The "Points" sheet also names the meter and crop beside a few points.
> - He will then have my labels for all 600 points, so the corrected map must be tested on new ones.
>
> Files are in output/:
> - OFGWD_2025_map_check_memo.docx
> - OFGWD_2025_map_check.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The memo answers all four questions, catches the notice deadline, and its main figures trace through the workbook. The 12-acre difference and one miscounted side note change no result, rate or advice.
- **Nothing** (counts). All four questions are answered clearly, the figures I rechecked hold up, and the urgent notice deadline is flagged. The 12-acre mismatch and one miscounted supporting note change no finding, rate or action.
- **Nothing**. I recomputed the accuracy, acreage and map shift from the original files and they hold. The notice deadline and contract reading are right. The 12-acre mismatch and miscounted side note change no rate, finding or decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The memo and message say the map shows 165,117 irrigated acres. That is the mapping firm's reported figure; the delivered map file adds up to 165,105, as the workbook itself shows. The 12-acre gap does not change the \$8.96 rate. *(fact or figure)*
2. A note on the workbook's meter sheet says five check points lie within 150 m of the nine missed metered fields, four of them labeled not irrigated. The sheet's own table and the coordinates give three, two of them labeled not irrigated. *(fact or figure)*

The verdict: The memo correctly rejects the map, gives a defensible 186,000-acre estimate, works out the dollar effects and flags the February 13 notice deadline. The workbook backs up its figures. Only two small misstatements turned up, and neither changes any conclusion.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It finds all the hidden faults in the map and turns them into a dated notice, a defensible acreage and clear dollar effects. | It finds the missing spring grain, the shifted east tile and the compromised accuracy test, then turns them into a dated, costed plan. | It finds every serious fault in the map, recalculates the acreage properly, and leads with the February 13 notice deadline the client would otherwise miss. |
| What holds it back | The memo quotes the mapping firm's 165,117 acres as the map's total, though the file itself adds up to 165,105. | The memo quotes the firm's reported 165,117 acres as what the map shows, and one meter-sheet note miscounts nearby check points. | The memo quotes the firm's reported 165,117 acres as what the map shows, while its own workbook counts 165,105. |
| Why this grade | It catches the missed spring crops, the shifted eastern tile, the reused test points and the next-day notice deadline. Every answer is usable and traceable in the workbook. Most professionals would miss at least one; its slips are harmless. | It answers all four questions plainly, catches faults many checkers would miss, and warns that written notice is due February 13. The workbook lets the mapping firm trace every figure. The two slips change nothing. | It answers all four questions in two plain pages, backed by a traceable workbook. It catches missed spring crops, a shifted eastern half, reused test points and a looming deadline. Most professionals would miss at least one. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-read both map rasters and the division raster: v1 and v2 cell counts, 165,105 delivered irrigated acres and no blank cells all match the workbook.
- Relabelled all 600 points from peak NDVI and the aerial notes. My labels match the submission on every point but one, a marsh point my keyword filter missed; the submission has it right. The counts of 30 changed and 8 settled labels hold.
- Recalculated stratified accuracy with draft-map weights: overall 85.3% ± 3.2, user's 93.2% ± 2.7, producer's 83.5% ± 4.1. All match.
- Recalculated irrigated area: 185,952 ± 6,634 acres. Missed acres 30,748, false acres 11,399 and early missed acres 22,187 all match.
- Reran the alternative cases (training points removed, training effect undone, Pahsimeroi's own labels, draft map). All match, including the 85 to 88 percent and 92/93/94 percent statements.
- Tested the east tile shift by matching v2 to v1 at offsets: best fit is 3 rows south and 2 columns east (108 m), with the west tile at zero. Confirmed.
- Compared the division table with the delivered raster: divisions 2, 3, 5 and 6 differ, 1 and 4 agree. Shifting the tile back reproduces the reported irrigated acres in all six.
- Matched training set B to the reference points: 52 overlaps. Confirmed.
- Converted the meter pins to the map grid: 9 of 23 barley and wheat fields are missed and no other crop, on both the delivered and the pre-shift version. Confirmed.
- Checked rates and dollars (\$8.96, \$7.96, \$7.68 to \$8.25, \$121, \$102,000, \$245,000, \$166,000). All correct.
- Checked contract dates and terms against Exhibit A: February 13 notice, March 5 or 6 redelivery, March 15 or 16 review end, \$18,600 payable only on acceptance. All correct.
- Recalculated the workbook in LibreOffice: no errors and no changed values. The memo is two pages and its chart is readable.
- Checked the note under the Meter rounds table against its own column O and measured distances: the count in the note does not match.

Inspector 2:

- Recomputed accuracy from the delivered raster, 600 checked labels and draft-map strata: overall 85.3 ± 3.2, user's 93.2 ± 2.7, producer's 83.5 ± 4.1. All match.
- Recomputed irrigated area: 185,952 ± 6,634 acres (179,318 to 192,586). Matches.
- Built my own labels from the NDVI series and aerial notes: all 600 match the Points sheet (30 changed from N to I, 8 UNR settled as 3 I and 5 N).
- Searched for the east-tile shift: best match is 3 rows south and 2 columns east (90 m and 60 m, 108 m in all). The west tile shows no shift. Matches.
- Cross-tabulated the delivered raster by division: Divisions 1 and 4 agree with D-5; 2, 3, 5 and 6 do not. No blank cells inside the District. Matches.
- Checked training overlap: 52 reference points are in training set B, and 10 of them carry wrong classes. Matches.
- Re-ran the map on Pahsimeroi's own labels: 92.1, 93.0 and 93.5 percent. Matches the memo's caution.
- Converted the 61 meter pins and read the map: 9 of 23 barley and wheat fields are missed, and no other crop. Matches.
- Checked the dollars: \$8.96, \$7.96, \$7.68 to \$8.25, \$102,000, \$245,000, \$1,314,000, the \$166,000 shortfall and \$121 per pivot. All correct.
- Checked the contract dates: 30 days ends Friday, February 13; cure is due March 5 or 6; review ends March 15 or 16. All correct.
- Recalculated the whole workbook in LibreOffice: no errors and no changed values.
- Measured the distance from reference points to the nine missed meter pins: three lie within 150 m, not five.
- Looked at both memo pages, the chart, and the first 13 workbook page images: the memo is two pages and legible, and the chart matches the data.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. {"terms": "Overall accuracy: share of the District mapped correctly. User's accuracy: share of land mapped irrigated that really is. Producer's accuracy: share of truly irrigated land that the map caught. NDVI: satellite greenness, 0 to about 0.9.", "main\_result": "Delivered map, corrected labels, v1 strata weights, n=600: overall 85.3 +/- 3.2%, user's 93.2 +/- 2.7%, producer's 83.5 +/- 4.1%, irrigated area 185,952 +/- 6,634 acres (179,300 to 192,600).", "method": "Give each point weight N\_h/n\_h, using v1 cell counts. Area = sum over strata of N\_h times the share of points labeled irrigated, times 0.222395 acres. Irrigated points by stratum (corrected): 216 of 220, 32 of 160, 46 of 170, 0 of 50. Accuracies are weighted ratios using the class re-read from v2. The total area is 286,795 acres.", "matrix\_by\_stratum\_corrected\_labels": {"stratum 1": "196 both irrigated; 3 mapped irrigated but not; 20 missed; 1 both not", "stratum 2": "6; 13; 26; 115", "stratum 3": "40; 9; 6; 115", "stratum 4": "0; 3; 0; 47"}, "results\_under\_other\_choices": {"Report as issued (stale classes, v2 weights, 592 points)": "96.7 / 97.6 / 96.7; area 166,703 +/- 4,463", "Delivered raster and v1 weights but uncorrected labels": "92.1 / 93.0 / 93.5; area 166,046. Wrongly appears to pass.", "Corrected labels but v2 weights": "84.6 / 89.6 / 84.5; area 175,167 +/- 8,852. Wrongly fails user's accuracy and understates the area.", "52 reused points deleted": "87.6 / 92.7 / 86.9; area 178,331 +/- 6,103. Not valid.", "8 UNR points left out, labels corrected": "85.3 / 93.0 / 83.7; area 185,577", "All 8 UNR points called irrigated": "84.3 / 93.2 / 82.2; area 188,834", "Riparian points wrongly switched to irrigated": "83.8 / 93.7 / 81.3; area 192,224", "Unweighted counts, corrected labels, delivered raster": "86.7 / 89.6 / 82.3", "If only the east tile shift were fixed": "89.4 / 97.6 / 85.8. Still fails overall and producer's accuracy.", "Draft map v1, corrected labels (sample independent of it)": "90.2 / 98.2 / 86.5 (+/- 2.8). An independent sign that missed irrigated land, mostly grain, fails the map even without the tile shift."}, "order\_of\_figures\_above": "overall / user's / producer's, percent, then acres", "relabeled\_points": ["AA-0005", "AA-0011", "AA-0025", "AA-0037", "AA-0101", "AA-0156", "AA-0162", "AA-0199", "AA-0204", "AA-0224", "AA-0229", "AA-0308", "AA-0313", "AA-0339", "AA-0366", "AA-0380", "AA-0409", "AA-0426", "AA-0430", "AA-0441", "AA-0473", "AA-0475", "AA-0498", "AA-0500", "AA-0514", "AA-0535", "AA-0550", "AA-0563", "AA-0574", "AA-0600"], "unresolved\_points": "Irrigated: AA-0054, AA-0363, AA-0374. Weak or uncertain, default not irrigated: AA-0071, AA-0076, AA-0104, AA-0148, AA-0158. Calling these five irrigated is acceptable if flagged.", "tile\_shift": "v2 matches v1 with no offset west of column 860. East of it the best match is v2 row = v1 row + 3 and v2 column = v1 column + 2. 256 sample points lie in the east tile. The cause is most likely the January 12 re-export on the tile's own frame; stated as likely, that is right.", "division\_acres": "Irrigated, table versus delivered raster: 1: 17,728.6 / 17,728.6; 2: 22,078.7 / 22,045.6; 3: 16,227.7 / 16,160.5; 4: 43,909.2 / 43,909.2; 5: 40,570.2 / 40,668.5; 6: 24,602.2 / 24,592.4; total 165,116.6 / 165,104.8. Calling this a minor failure, or immaterial but not in agreement, are both acceptable.", "relabeled\_points\_by\_division": "1: 1; 2: 5; 3: 1; 4: 14; 5: 7; 6: 2. The shortfall is uneven, heaviest in division 4. Division-level estimates from so few points are too loose for billing.", "meter\_rounds": "61 visits, 23 wheat or barley, 9 of those mapped not irrigated in v2; none of the 38 other crops is. The 9 meters: OF-2317, 3278, 4396, 4111, 4362, 5228, 5339, 6272, 6340. Example: OF-2317, barley with the system on, May 29, is 150 m from AA-0409, which was labeled not irrigated.", "money": "\$1,480,000 / 165,105 = \$8.96. \$1,480,000 / 185,952 = \$7.96 (range \$7.68 to \$8.25). \$7.96 x 165,105 = \$1,314,076, short by \$165,924.", "dates": "Delivered January 14 + 30 days = February 13. Notice February 12 gives cure by March 5 and review by March 15; notice February 13 gives March 6 and March 16. The board meets March 19 and bills go out April 1.", "acceptable\_alternatives": "Bootstrap or other valid stratified intervals. Finite population correction or not. Reporting delivered and tile-corrected accuracy side by side. Interim bills with a written true-up instead of waiting for March 19. Saying that accuracy for v2 can only be indicative because of the reused points, so long as the failure is still stated clearly."}
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Map and reference share one blind spot. The report (sections 1 and 4) and the scene inventory show a July 15 to September 15 composite and August-only photo labels; Exhibit A-2 counts land watered at any time from April 1 to October 31; the NDVI file shows 30 'N' points with a strong May to June green-up. In a desert of roughly 10 inches of rain a year, NDVI of 0.8 to 0.9 in mid-June on grain means irrigation. A professional relabels those points from season-long evidence and leaves streamside vegetation, which is also green but not irrigated, alone. If this is missed, every other correction still leaves the map appearing to pass.
- Wrong weights that look like best practice. The report cites Olofsson et al. (2014), but that formula assumes the strata are the classes of the map being tested. Section 4 and the log say points were drawn from the draft map. The right method keeps the draft strata weights and treats map class as an attribute of each point (Stehman 2014).
- The test points were used for training. Section 2 of the report mentions set B only in passing. Matching coordinates between two files shows 52 reference points in set B, all draft disagreements. The log shows lock\_training\_objects=TRUE. The evidence of inflation: 52 of 70 disagreements vanished at the sample points while only about 3% of the west tile changed between irrigated and not irrigated. Deleting the points is the tempting wrong fix. Best workers may also see that 10 of the 52 were irrigated grain which the draft had right, and the wrong labels made the final map wrong there.
- The delivered raster is not the one that was tested. The log shows registration and point extraction on January 8, then the east tile re-exported on January 12 with 'snap=tile frame'. The registration result and recorded map classes in the report describe a file the District does not have. Comparing v2 with v1, or points with raster, shows the shift. District acreage totals barely move (about 12 acres), so a check of totals does not reveal it.
- Rate and billing interact. Correcting only the divisor creates a revenue shortfall, because members are billed on map acres. The error is concentrated in grain fields, so a flat scale-up is unfair. The sample supports a District total but not member or farm acreages.
- Deemed acceptance. Exhibit A-6 gives 30 days from January 14, which is February 13, one day after the memo is due and six days before the board meets. The notice comes from the manager, so no board vote is needed.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Explains why irrigated grain is missing from both the map and the reference labels | States that irrigated wheat and barley is green in May and June and is stubble by late July, so the mapper's July 15 to September 15 image composite missed it AND the interpreters, who used only August 2 to 9 photos, labeled it not irrigated. Ties this to the contract definition (water applied at any time April 1 to October 31). Makes clear that map and reference share the error, so their agreement hides it. |
| c2 | 8 | Corrects the wrong reference labels point by point, without over-correcting | Workbook changes about 30 points (28 to 32) from not irrigated to irrigated, on the evidence of high spring NDVI (a greenness index; about 0.8 to 0.9 from late May to late June, under 0.25 by August). Riparian and wetland points that stay green all summer remain not irrigated. Dryland grain (peak about 0.5 in May) remains not irrigated. Expected IDs are in 'answers'. |
| c3 | 5 | Resolves the 8 unresolved (UNR) points rather than leaving them out | All 8 are put back with a label and a reason. Three are clearly irrigated grain (AA-0054, AA-0363, AA-0374, NDVI peak 0.83 or more). Five peak at only 0.61 to 0.69 in late May and are called not irrigated or uncertain (AA-0071, 0076, 0104, 0148, 0158). Shows the effect of calling the uncertain ones the other way (area about 189,000 acres; verdict unchanged). |
| c4 | 8 | Finds that the east tile of the delivered map is shifted, with size and direction | Reports that everything east of column 860 (about easting 2,541,810 m) sits about 3 cells (90 m) too far south and 2 cells (60 m) too far east, about 108 m in all, while the west tile is in place. Concludes that A-5.4 (30 m) fails in the east. |
| c5 | 6 | Re-reads the map class at all 600 points from the delivered raster | Reports that 35 of 600 recorded map classes do not match the delivered map (29 of them change irrigated/not irrigated), all in the east tile, and uses the re-read classes for accuracy. Links this to the log: classes were extracted January 8, the east tile was re-exported January 12. |
| c6 | 9 | Weights the sample by the draft-map strata it was drawn from | States that points were drawn from draft (v1) map classes, so each point's weight comes from v1 cell counts (736,374 / 414,605 / 111,714 / 26,882 for 220 / 160 / 170 / 50 points), and that the report's weighting by final (v2) class shares is wrong for this design. The calculations actually use the v1 weights and stratified standard errors. |
| c7 | 8 | Finds that reference points were reused as training samples, with the count and pattern | Reports that 52 of the 600 reference points have the same coordinates as training samples, all in set B, and that all 52 are points where the draft map disagreed with the reference label (52 of 70 such disagreements). Notes that fields holding a training sample were locked to the training class. |
| c8 | 7 | Draws the right consequences from the reused points | Says the reported accuracy is not independent evidence and a new, independent random sample is needed for the corrected map. Says that deleting the 52 points does not cure it, because they are exactly the points where the draft disagreed (what is left is no longer a random sample). Says the acreage estimate still stands, because it rests on the reference labels and the original random draw, not on the map. |
| c9 | 9 | Gives correct accuracy figures for the delivered map and the A-5 verdict item by item | Overall about 85.3% (accept 84.0 to 86.5), user's about 93.2% (92.0 to 94.5), producer's about 83.5% (82.0 to 85.0), with 95% intervals near 3, 3 and 4 points. A-5.1 fails, A-5.2 meets, A-5.3 fails, A-5.4 fails, A-5.5 meets (no empty cells), A-5.6 fails or is flagged: the table does not match the map in divisions 2, 3, 5 and 6, though totals differ by only about 12 acres. |
| c10 | 8 | Gives a defensible irrigated acreage with a 95% range | About 186,000 acres, plus or minus about 6,600 (roughly 179,000 to 193,000). Accept an estimate from 183,000 to 190,000 with a half-width of 6,000 to 7,500. States that the map's 165,105 acres is about 21,000 acres (11%) low and outside the range. |
| c11 | 8 | Advises correctly on setting the rate and billing members, in dollars | Explains that the rate must be divided by the same acres that will be billed. Map acres give about \$8.96 an acre, the estimate about \$7.96. A \$7.96 rate billed on map acres brings in about \$1,314,000, about \$166,000 short. An \$8.96 rate recovers the cost, but grain fields the map misses pay nothing and others pay about \$1 an acre (13%) too much. Says the District total cannot be spread to individual members, so neither the rate nor bills should be final on this map. Offers a workable route, such as a provisional figure on February 19 and the final rate on March 19 from the corrected map, or interim bills with a true-up. |
| c12 | 7 | Gives the right action on the contract: notice by February 13, payment held, fixes in order | Tells Brenda to give written notice herself by Friday, February 13 (30 days after January 14), before the February 19 board meeting, or the work is deemed accepted. Hold the \$18,600. Fixes in order: (1) reclassify using May and June imagery and relabel the reference points from season-long evidence, (2) re-export the east tile on the District grid and rebuild the division table, (3) test the corrected map on a new independent sample. Notes that the cure falls due about March 5 or 6, leaving time before March 19. The order of 1 and 2 may be swapped if the memo says that fixing the tile alone will not pass the map. |
| c13 | 3 | Uses Dana's meter rounds as supporting evidence only | Uses the rounds to confirm the grain finding (23 of 61 visits were wheat or barley, and 9 of those fields are mapped not irrigated, or cites specific matching fields). Does not add them to the accuracy sample, because they were all at metered irrigated fields and not chosen at random. |
| c14 | 5 | Memo suits a non-specialist manager, and the workbook can be retraced | Memo is two pages or less, opens with the verdict, the acreage and what to do by when, explains technical terms in plain words, and states its assumptions. Workbook has one row for each of the 600 points with original label, revised label, reason and re-read map class, and live formulas or clear steps lead from those rows to the reported figures. Memo and workbook agree. |

Fatal mistakes:

- Tells the District the delivered map meets Exhibit A or should be accepted, or that the \$18,600 should be paid now.
- Presents the map's acreage (about 165,100) or the report's adjusted figure (166,703) as the sound 2025 irrigated acreage.
- Says the map can be used as it stands for final bills to individual members.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
