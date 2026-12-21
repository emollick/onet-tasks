# Diagnose and recover a water district's GPS points

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Geographic Information Systems Technologists and Technicians](../README.md) › demanding assignment for O\*NET task 21741

> **O\*NET task:** Conduct research, data analysis, systems design, or support for software such as Geographic Information Systems (GIS) or Global Positioning Systems (GPS) mapping software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Find out why four GPS crews' points disagree, recover the ones that can be saved, list the re-shots, and set every tablet up correctly. |
|:---|:---|
| Employer (invented) | Red Fork Instrument & Positioning, Tulsa, OK |
| To hand over | Word report, Excel workbook and one-page PDF setup card |
| Time a person needs from scratch | **40 hours** (three estimates: 38, 40, 40) |
| Left for a person after the AI | **1 hour 30 minutes**, so 96.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 75 minutes, 1 hour 30 minutes, 1 hour 30 minutes) |
| Mistakes that matter | **3**, and 3 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Jennifer Hudson, Horsepen Creek Rural Water District  
> **To:** Bryan Kealoha, Red Fork Instrument & Positioning, Tulsa  
> **Date:** Tuesday, May 12, 2026  
> **Subject:** Our GPS points don't line up, can you sort us out?
>
> Hi Bryan,
>
> I hope all is well at the shop. Thank you again for lunch at the rural water conference. I'm taking you up on your offer to look at our mapping mess.
>
> Since January my four crews have shot most of our valves, hydrants and meters with the receivers we got from you. Some points land right on our map. Others are off by anything from a foot to several feet, and it depends on who shot them and when. Olivia Rojas, who is building our hydraulic model, says a lot of the elevations are too low as well. Everyone here has a theory, and I wrote them all down for you.
>
> I've attached everything I could find: the exports, the tablet settings, the base receiver log, the correction service notice, the app reference, Linh Choi's survey papers, our GIS points, Olivia's list and our accuracy requirements.
>
> Could you send me three things by Thursday, May 21?
>
> 1. **A report in Word**, about four pages. Tell us what went wrong, how you know, and what we can keep. I'll share it with my board and with Benjamin, so please write it so that both can follow it. Please answer Benjamin's four questions too.
> 2. **An Excel workbook.** I need one line for every asset, with the location and elevation we should load, where they came from, and whether they meet our requirements. Please also show what you did to each batch of points, so Benjamin can check it. Then give me a list for Homer of what to shoot again, in the order he should do it. He can manage about 40 shots before June 5, and I'd hate to waste any of them.
> 3. **A one-page setup card as a PDF** that the crews can keep in the trucks, so that all four tablets are set the same way and stay that way.
>
> If some of this turns out to be our own doing, just say so. Nobody here will be offended. I'd much rather know than guess.
>
> Thank you so much. The crews worked hard on this through a cold winter, and I'm hoping we can save most of it.
>
> Warmly,
>
> Jennifer Hudson  
> District Manager  
> Horsepen Creek Rural Water District

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AsBuilt\_2012\_sheet\_G-01.pdf](inputs/AsBuilt_2012_sheet_G-01.pdf) · PDF, 3 KB
- [Choi\_control\_letter\_2019.pdf](inputs/Choi_control_letter_2019.pdf) · PDF, 4 KB
- [Crew\_notes\_2026-05-11.docx](inputs/Crew_notes_2026-05-11.docx) · Word document, 37 KB
- [FieldLine\_Collect\_reference\_excerpts.pdf](inputs/FieldLine_Collect_reference_excerpts.pdf) · PDF, 7 KB
- [FieldLine\_export\_T1\_T2\_T3.csv](inputs/FieldLine_export_T1_T2_T3.csv) · CSV table, 109 KB
- [FieldLine\_short\_export\_T4.csv](inputs/FieldLine_short_export_T4.csv) · CSV table, 17 KB
- [HCRWD\_mapping\_requirements\_rev2.docx](inputs/HCRWD_mapping_requirements_rev2.docx) · Word document, 37 KB
- [PlainsNet\_notice\_2026-03.pdf](inputs/PlainsNet_notice_2026-03.pdf) · PDF, 4 KB
- [R-401\_base\_log.txt](inputs/R-401_base_log.txt) · text, 1 KB
- [VVE\_model\_node\_list.xlsx](inputs/VVE_model_node_list.xlsx) · Excel workbook, 9 KB
- [WaterAssets\_GIS\_export.xlsx](inputs/WaterAssets_GIS_export.xlsx) · Excel workbook, 38 KB
- [tablet\_profiles\_2026-05-08.json](inputs/tablet_profiles_2026-05-08.json) · JSON data, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HCRWD\_GPS\_report.docx](output/HCRWD_GPS_report.docx) · Word document, 150 KB
- [HCRWD\_GPS\_setup\_card.pdf](output/HCRWD_GPS_setup_card.pdf) · PDF, 5 KB
- [HCRWD\_GPS\_workbook.xlsx](output/HCRWD_GPS_workbook.xlsx) · Excel workbook, 509 KB

HCRWD\_GPS\_setup\_card.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="HCRWD_GPS_setup_card.pdf, page 1" width="300"></a>

HCRWD\_GPS\_report.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="HCRWD_GPS_report.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Jennifer, the report, the workbook and the truck card are ready. Most of the winter's work can be saved.
>
> | Your 710 assets | Count |
> |---|---|
> | Meet your requirements, load now | 622 |
> | Should meet them once one check is done | 28 |
> | Good location, still need an elevation | 8 |
> | Have to be shot again | 52 |
>
> **What went wrong:** Most of the crews' shots were good, but the settings behind them were not.
> - **Sergio and Pedro:** their tablets were set to the wrong kind of foot.
> - **Sergio, Pedro and Danielle:** their corrections came in a newer coordinate system, and the tablets didn't convert it.
> - **Match to map:** this hid the problem near the office without fixing it.
> - **Homer's own base:** on three days it broadcast a rough guess of its position.
> - **Danielle's receiver:** after its April 2 update it took the pole height off twice. That is why some elevations are so low.
> - **Your old map:** it is also off, by up to 4 feet in the east.
>
> Some of this was the district's doing. Danielle's tablet was ours: it left our bench set wrong, and I'm sorry.
>
> **What to do first**
> 1. **Stop shooting** until all four tablets match the card and pass a check on one of Linh's caps. Pedro's app needs updating to version 5.2. If his tablet can't run it, retire it.
> 2. **Hold the 28 points from April 22.** They rest on Homer having used the same nail both times, and nothing in the files proves it. Please have him send us the March 18 and April 22 files from the spare receiver's card. Stop 19 on his list checks the same thing.
> 3. **Ask the crews where they set the pole on hydrants**, on the ground or on top. Olivia needs ground elevations, and the files don't say. The averages suggest the ground.
>
> **Homer's 40 shots** cover every model node that still needs an elevation and every valve 6 inches and larger that still needs a location. They also include the April 22 check and one hydrant next to another stop. Another 21 smaller items are on a standby list.
>
> **Olivia** can use 80 node elevations now, from the Model nodes sheet. She should throw out the first batch.
>
> The card is good until December 31, when that correction stream ends. Please write in your office phone number before you print it. Benjamin's four questions are answered in the report; the short answer to each is no.
>
> Files are in output/:
> - HCRWD_GPS_report.docx
> - HCRWD_GPS_workbook.xlsx
> - HCRWD_GPS_setup_card.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The corrected locations, elevations, reshoot list and truck card are sound and well checked. The slips are in wording and driving order; the list itself flags nearby stops, so nobody would load or shoot anything wrong.
- **Nothing** (the middle answer). The corrections match the surveyor's control points, every asset has a clear load-or-wait status, and Homer's list flags nearby stops so trips can be combined. The remaining slips are small wording errors that change nobody's actions.
- **Nothing**. Causes are right, corrections check out against the surveyor's points, and unproven points are held back. Homer's list follows the district's own priorities and flags nearby stops. The wording slips change nobody's actions.

So the judges left nothing to do. But 3 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **75 minutes**
  - Correct the report's opening summary to say 41 assets had positions too weak to correct and 11 were never shot, and say the same in the cover message. (10 minutes)
  - Re-sequence the 40 stops into one sensible drive, keeping urgent items early, then update every stop number in the workbook, its map picture, the report and the message. (60 minutes)
  - Rewrite the cover message's old-map line: surveyed points are up to 4 feet off in the east, but most of the map is typically 10 or 27 feet off. (5 minutes)
- **1 hour 30 minutes** (counts)
  - Reword the report's opening to say 41 assets had positions too weak to correct and 11, two hydrants and nine meters, were never shot; add this to the message. (10 minutes)
  - Reorder the 40 stops into one driving route with neighbors together, then update the numbers on the map, other workbook sheets, notes, report and message. (75 minutes)
  - Rewrite the message's old-map line: 2012 survey points drift up to 4 feet in the east, traced points are typically 10 feet off, billing-address points about 27. (5 minutes)
- **1 hour 30 minutes**
  - Count the never-shot assets in the workbook, then reword the report's opening to say 41 had weak positions and 11 (two hydrants, nine meters) were never shot. (10 minutes)
  - Reorder Homer's 40 stops into one sensible driving route, then update the new numbers in the workbook's lists, notes and map, the report and the cover message. (75 minutes)
  - Rewrite the cover message's old-map line: 2012 survey points drift up to 4 feet in the east; the rest is typically 10 or 27 feet off. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report says all 52 assets to be shot again had receiver positions too weak to correct. Eleven of them were never shot by any crew. Only the workbook shows this, so the manager and board are not told. *(fact or figure)*
2. Homer's numbered list is not an efficient order. Hydrant H-043 comes last, 8.6 miles from the stop before it, though it stands 226 ft from stop 22. Valve V-061, 60 ft from stop 17, is numbered 28. *(reasoning or advice)*
3. The cover message says the old map is off by up to 4 feet in the east. That is true only of the 2012 survey points. About three quarters of the map is typically 10 or 27 feet off, as the report says. *(fact or figure)*

Slips that would do no harm:

1. The report says only two of the 27 control-point checks were used to make corrections and the rest are independent. Pedro's six were also used, to set his elevation correction and date his settings changes. The effect is tiny. *(fact or figure)*
2. The report's 2012 survey check reads as if five moved valves were compared with good GPS shots. Only three were; V-020 and V-210 had weak satellite positions. All five had still clearly moved. *(wording)*
3. Satellite-only positions were converted using a 2020 reference date instead of the date they were shot. That leaves them about 0.3 ft off in easting, which is harmless because they are only good to about 3 ft. *(reasoning or advice)*

The verdict: The diagnosis, corrected coordinates, counts and truck card are sound and can be relied on. The report hides that 11 assets were never shot, Homer's list sends him back across the district needlessly, and the message understates the old map's errors.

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
| What it does best | It untangles six overlapping GPS errors by crew and date, corrects them, and proves the result against control caps, the 2012 survey and repeat shots. | It untangles six overlapping GPS errors batch by batch and proves the corrections against surveyed caps, the 2012 survey and repeat shots. | It untangles six overlapping errors batch by batch, then proves the corrections against survey caps, the 2012 survey and repeat shots. |
| What holds it back | Homer's numbered order sends him back across the district for stops beside earlier ones, and the report hides that eleven assets were never shot. | Homer's numbered route wastes driving, with the last stop miles away although it sits beside stop 22. | Homer's numbered route doubles back, leaving a hydrant beside stop 22 until last, and the report hides that eleven assets were never shot. |
| Why this grade | The causes and corrections are right and well proven, uncertain points are held back, and every request is answered plainly. The routing and wording mistakes are real, but the list flags nearby stops and no loaded coordinate is spoiled. | The causes are right, corrected points check within inches, and doubtful points are held back. The route order and a few loose statements need fixing, but the list flags nearby stops and the results remain safe to use. | It finds every real cause, rescues most of the winter's work with proof, and holds back the one doubtful day. The route order and a few loose statements are easily fixed and do not spoil the corrected locations. |

<details>
<summary>1 report that did not hold when checked</summary>

- H-097's 2012 location is marked as meeting the requirement and final ('Location is good'), but nobody has shot it, so nothing shows it has not moved. It should be provisional until Homer shoots it.
  - Dropped: 158 of 161 comparable 2012 points check within 0.2 ft, so keeping this one is defensible. Homer visits it anyway at No. 23.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 628 T1-T3 shots from LAT/LON/ELLHT (ITRF2020 at 2020.0 to NAD83(2011), ftUS, pole, base shifts). All match the Shots sheet within 0.002 ft.
- Re-derived the Feb 11, Mar 18 and Apr 22 base corrections and the tank gate nail position from the base log. They match the workbook.
- Checked T4 day by day against the 2012 points scaled to grid. The batch dates (Mar 6 stream change, shift on by Apr 2) are supported, with a worst residual of 0.16 ft.
- Checked all 710 Assets rows for ID completeness, priority group, source shot, coordinates, lat/long and good-shot count. No errors found.
- Reproduced the status counts of 622 / 28 / 8 / 52 and the Start here COUNTIFS totals.
- Reproduced the report figures: 145 of 789 weak shots, 158 survey points within 0.2 ft, 64 repeats, 170 of 195 for the single-shift test, and 46 of 80 elevations more than 1 ft off.
- Checked Homer's list and the standby list: coordinates, nearest cap, nearest good shot and reshoot numbers all agree. Every non-loading asset is on one of the lists.
- Compared the setup card with the Choi letter, the app reference and the PlainsNet notice. Settings and all five caps are correct, and it fits on one legible page.
- Viewed the report pages, the card and the map. Nothing is unreadable or inconsistent with the text.
- Looked for field shots of every asset marked 'Shoot again' or 'Location only'. Twelve have none in either export.

Inspector 2:

- Recomputed all 628 T1-T3 shots from raw lat/lon/height (NAD83(2011) SPC North ftUS, ITRF2020 at epoch 2020.00, pole, geoid). Network shots match the workbook within 0.002 ft.
- Checked the units, shift and stream dates: T2 international feet throughout, shift begins after 15:26Z on Mar 24, station 2120 from Mar 10. All as reported.
- Base days: recomputed the Mar 18 move from five repeats and carried the nail to Apr 22 using the logged ARP positions and heights. The figures and nail coordinates match.
- Control shots: all 27 after-correction misses checked. Worst are 0.08 ft horizontal and 0.13 ft vertical, as stated.
- 2012 survey scaled to grid: 158 unmoved points with fixed shots agree within about 0.2 ft. Greatest map offset is 4.0 ft. Both as stated.
- Repeats: 64 assets with more than one fixed shot, 53 of them by different crews, spread 0.14 ft and 0.21 ft. As stated.
- One-shift-per-tablet test: 170 of 195 shots still more than 1 ft off. Reproduced.
- Assets sheet: 710 unique IDs, none missing from the GIS, priorities and sizes correct, and the counts 622/28/8/52 reproduce.
- Homer and standby lists: all 60 assets that need a shot are listed, plus the H-102 check. Coordinates and nearest caps are correct.
- Model nodes: all 108 nodes, demands and placeholders match Olivia's list. 80 are ready, and 46 of those were exported more than 1 ft off.
- Setup card: one page, settings agree with the app reference and stream list, and all five caps match Choi's letter.
- Looked at the report, card and workbook page images. Nothing found unreadable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO MARK: open the workbook, look up the asset IDs below and compare. Horizontal tolerance is 0.15 ft for RTK days and 0.2 ft for base days and FIX 2; elevation 0.2 ft. Solving the shifts from control points or with published 14-parameter values are both fine and agree within that.
   - The work **agrees**
2. BATCH CORRECTIONS, in U.S. survey feet, to add to the exported grid values (east, north, elevation). T1 on OOLO\_83, RTK: 0, 0, 0. T1 April 14-15 with R-422: 0, 0, +6.56. T1 February 11 base: +1.57, +4.99, -4.76. T1 March 18 base: +5.71, -1.23, +7.59. T1 April 22 base: -2.01, -6.84, -2.90. T2 January 14 to March 3: -5.21, -1.00, 0. T2 March 10 to March 24 (through T2-2144): -1.78, -3.07, +3.68. T2 after that: -1.34, -0.87, +3.68. T3 January 21 to March 26: +3.44, -2.05, +3.68. T3 from April 3: +3.44, -2.05, +10.24. T4 February 5 to March 3: -5.21, -1.00, 0. T4 March 6 to 25: -1.79, -3.06, +3.68. T4 from April 2: -1.31, -0.88, +3.68.
   - The work **agrees**
3. FIX 1 and 2 points are ITRF at the date of observation on every tablet. Frame part is about +3.76, -1.98, +3.67, plus that batch's foot, shift and pole fixes.
   - The work **differs, and the work is wrong**: Uses epoch 2020 for satellite-only points, about 0.3 ft short in easting; harmless at their 3 ft accuracy.
4. The foot effect varies by about 0.1 ft across the district, so a single rounded shift for a batch is slightly less exact than recomputing but still within tolerance.
   - The work **agrees**
5. CONTROL: after correction all 27 control shots fall within about 0.08 ft horizontally and 0.13 ft vertically of Choi's values. Before correction, typical misses are: T2 January +5.2/+1.0/0; T3 March -3.5/+2.1/-3.6; T3 April -3.5/+2.0/-10.2; T1 April 14 0/0/-6.5.
   - The work **agrees**
6. BASE NAIL: true ground position of the nail is about E 2,622,484.00, N 519,588.03. HERE positions for the two days differ by 7.72 ft east, 5.61 ft north and 10.48 ft up (ground marks, after taking off antenna heights).
   - The work **agrees**
7. APRIL 22: 28 assets, 6 of them model nodes. Elevations: H-067 683.87, H-102 674.05, H-038 689.47, BO-01 707.63, H-032 725.86, H-063 716.35.
   - The work **agrees**
8. COUNTS: 710 assets in all (702 in the GIS and 8 new ones seen only in the field: M-0012, M-0065, M-0115, M-0124, M-0230, V-015, V-018, V-150). 650 meet the requirement: 568 from RTK fixed shots, 69 meters from FIX 2 or float shots, 13 valves from corrected 2012 locations. 60 do not: 22 model nodes, 16 valves 6 inch and larger, 12 other valves and hydrants, 10 meters. Of the 108 model nodes, 86 have a usable elevation. Counts within about 5 are fine where the worker's rule is stated.
   - The work **agrees**
9. EIGHT NODES HAVE A GOOD CORRECTED 2012 LOCATION but no usable elevation, so they can be loaded for location and still need a shot: H-029, H-039, H-065, H-074, H-077, H-097, PRV-03, PS-01.
   - The work **agrees**
10. WAITING, beyond the 40 shots: H-011, H-043, V-009, V-021, V-032, V-056, V-070, V-113, V-117, V-127, V-197, V-209. Meters, last: M-0028, M-0057, M-0066, M-0243, M-0248, M-0296, M-0315, M-0344, M-0353, M-0357. Nine of these meters were never shot; M-0066 has only an autonomous position.
   - The work **agrees**
11. NOT NEEDED ON THE LIST, because a later RTK shot of the same asset is good: AR-01, BO-08, BO-12, H-003, H-017, H-019, PRV-04, V-055, V-087, V-111, V-149, V-160, V-176, V-215, V-217.<br>MOVED ASSETS: V-020, V-210 (poor GPS, re-shoot) and V-092, V-124, V-133 (good GPS, load the GPS location, not the 2012 one).
   - The work **agrees**
12. AS-BUILT FORMULA: grid = CP-1 + (map - CP-1) / 1.00007969, with CP-1 at E 2,589,856.538, N 493,041.383. Example: H-029 goes from 2,638,091.52 / 501,678.18 to 2,638,087.68 / 501,677.49. DIG-2006 and BILLING-GC locations scatter by many feet and cannot be kept for valves, hydrants or meters.
   - The work **agrees**
13. BENJAMIN: (1) No single shift per tablet. Each tablet has several batches, and the map itself stretches with distance. (2) No, keep the U.S. survey foot. (3) Not yet. (4) No. The figure is one-sigma precision relative to the correction source. It cannot see a wrong frame, wrong base, wrong unit or wrong pole height, so a control shot is needed.
   - The work **agrees**
14. ACCEPTABLE ALTERNATIVES: the card may use OKNE\_VRS\_20 with source ITRF2020 epoch 2020.00, or OKNE\_OOLO\_83 with source NAD83(2011), noting it ends December 31, 2026. T4 may be updated to version 5 or retired. Holding April 22 for OPUS is sound practice and earns partial credit in c7. It does not change the 38. T4's GEOID12B setting makes a difference of a few hundredths of a foot to a tenth and may be noted as minor.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Correction stream changed frame without anyone touching a tablet. The notice gives March 2, the profiles still show OKNE\_VRS\_83, but REF\_ID in the export shows 2010 on March 3 and 2120 from March 10 (T2). T4 has no REF\_ID, so control shots must show it: HC-1 on March 3 is still NAD83, HC-3 on March 6 is not. The shift is three-dimensional and tied to epoch 2020.00, not the observation date.
- Errors hide each other. The international foot (+5.2 ft east) and the ITRF stream (-3.4 ft east) partly cancel, and Sergio's 'Match to map' shift absorbs the rest near the office. His points look best on the map but are about 1.3 ft east and 0.9 ft north of true, and 3.7 ft low. The shift begins mid-session on March 24 after point T2-2144, not in 'the middle of March', and was copied to T4 between March 25 and April 2.
- The pole-height fault follows receiver R-422, not a tablet. It needs the firmware note, Danielle's April 2 update and Homer's two borrowed days to be put together.
- HERE base days look perfect (fixed, 2 cm) but carry errors of 5 to 7 ft horizontally. February 11 is solved from control, March 18 from repeat shots, and April 22 only by carrying the solved nail position across with the antenna heights in the base log.
- The old map is wrong too. The surveyor's 2012 points are surface coordinates loaded as grid. Once scaled back they save 13 valves from being shot again, except for two valves moved since 2012.
- More unusable valves, hydrants and fittings (50) than shots (about 40). The order of importance, the engineer's list (three nodes were never shot at all), existing good repeat shots and corrected as-builts decide who gets a shot.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | The ITRF2020 correction stream is identified as a cause and corrected in all three dimensions for the right batches. | Says points with station ID 2120 are in ITRF2020, not NAD83. Applies it to all T3 network points, T2 from March 10 and T4 from March 6, and not to March 3. Correction is about +3.44 ft east, -2.05 ft north AND +3.68 ft elevation. Check in the workbook: V-187 = E 2,604,742.52, N 517,759.86, elev 660.29; V-091 = E 2,603,760.39, N 523,039.70, elev 649.91 (within 0.15 ft horizontal, 0.2 ft elevation). |
| c2 | 6 | The stream's fixed epoch of 2020.00 is used, in the corrections and on the setup card. | Report or workbook states epoch 2020.00 for RTK points on this stream (or derives the shift from the control points, which gives the same answer), so V-187 easting is within 0.15 ft of 2,604,742.52. If the card uses OKNE\_VRS\_20, it tells crews to enter source epoch 2020.00 and not leave it blank. A card that uses OKNE\_OOLO\_83 with source NAD83(2011) also meets the card half. |
| c3 | 6 | The international foot setting on T2 and T4 is found and its effect stated and removed. | Says T2 and T4 were set to 'ft' (international) instead of 'ftUS', which adds about 5.2 ft to eastings and 1.0 ft to northings. V-072 = E 2,602,270.58, N 512,485.52, elev 682.99, within 0.15 ft. |
| c4 | 7 | T4 is recovered from its grid-only export, with the stream change and copied shift placed on the right dates. | Splits T4 into three: to March 3 (feet only), March 6 to 25 (feet and ITRF), April 2 onward (feet, ITRF and Sergio's shift of -0.48, -2.20 ft removed). Dates are backed by control shots or repeat shots. V-087 = E 2,607,995.02, N 494,015.11. M-0144 = E 2,633,076.47, N 507,214.31. V-132 = E 2,592,470.71, N 515,125.49, elev 654.21. Within 0.15 ft horizontal, 0.2 ft elevation. |
| c5 | 7 | The double pole-height subtraction is tied to receiver R-422 from April 3, including Homer's borrowed days. | Says firmware 3.2 already reports the pole tip and the app subtracts 2.000 m again, so elevations are a further 6.56 ft low. Fixes T3 from April 3 AND T1 on April 14 and 15. H-071 elev 723.48. V-123 (Homer, April 14) elev 672.62. Within 0.2 ft. |
| c6 | 7 | Own-base days are recognized as precise but wrongly placed, and February 11 and March 18 are recovered. | Explains that HERE started the base from an uncorrected position, so every point that day carries one constant error despite 'fixed, 2 cm'. February 11 is solved from its two HC-4 shots: add about +1.57 E, +4.99 N, -4.76 elev (M-0252 = E 2,627,471.64, N 505,759.15). March 18 is solved from five assets shot again on other days: add about +5.71 E, -1.23 N, +7.59 elev (PRV-01 = E 2,616,805.90, N 520,414.79, elev 682.65). Within 0.2 ft. |
| c7 | 8 | April 22, which has no control or repeat shots, is recovered through the shared base nail. | Sees that March 18 and April 22 used the same nail, so solved March 18 position fixes April 22. Allows for antenna heights of 1.655 m and 1.402 m. Adds about -2.01 E, -6.84 N, -2.90 elev. V-164 = E 2,633,083.53, N 520,357.29, elev 711.46, within 0.2 ft. Recommends an independent check, by one or two tie shots or by processing the base's raw file through OPUS. |
| c8 | 7 | Satellite-corrected (FIX 2) points are treated separately from RTK points, even inside NAD83 sessions. | Says FIX 2 positions are in the WAAS/ITRF frame at the date of observation whatever stream was selected, so they get the frame correction even on T1 and early T2 and T4 days. M-0126 is about E 2,615,771.0, N 512,489.9, and M-0177 about E 2,593,146.1, N 493,383.6, within 0.2 ft. Then keeps FIX 2 meters as meeting the 5 ft rule and rejects FIX 2 valves and hydrants for the 1 ft rule, after turning one-sigma HRMS into 95 percent. |
| c9 | 8 | The 2012 as-built points are shown to be surface coordinates and the old map is not used as truth. | Links the G-01 note to the map: AB-2012 points are scaled by 1.00007969 about CP-1 (= HC-1), so the map error grows with distance, to about 4 ft in the east. Refuses to shift new points onto the map. Says AB-2012 points should be scaled back, and shows they then match good GPS points to about 0.1 ft (median 0.07 ft). |
| c10 | 9 | The re-shot list has the right 38 priority assets, model nodes first, then valves 6 inch and larger. | First the 22 model nodes without a usable elevation: BO-06, H-004, H-007, H-016, H-029, H-039, H-046, H-047, H-048, H-061, H-065, H-068, H-074, H-076, H-077, H-078, H-079, H-083, H-089, H-097, PRV-03, PS-01. Then 16 valves 6 inch and larger: V-004, V-008, V-020, V-039, V-061, V-118, V-121, V-125, V-158, V-173, V-180, V-181, V-185, V-201, V-210, V-220. Any remaining shots go to checking the April 22 day or are kept spare. At least 36 of the 38 are present, no more than 2 wrong entries rank among them, and nodes come first. The other 12 valves and hydrants and 10 meters are named as waiting. |
| c11 | 6 | Shots are saved by keeping corrected as-built valves, while the two moved valves are still re-shot. | These 13 valves have only poor GPS shots but get a corrected 2012 location, so are not on the list: V-029, V-048, V-051, V-065, V-079, V-101, V-102, V-128, V-152, V-177, V-179, V-183, V-191. V-020 and V-210 also have 2012 locations, but were moved for road widening (GPS is 26 to 33 ft away), so they ARE on the list. Example: V-029 = E 2,635,982.33, N 501,919.40, within 0.3 ft. |
| c12 | 5 | Benjamin's questions on feet and the new datum get correct, reasoned answers. | Feet: stay on the U.S. survey foot, and change T2 and T4 back. Its 2022 retirement does not redefine existing NAD83 State Plane zones, and Oklahoma North is defined in survey feet. Datum: stay on NAD83(2011) for now, keep the reference frame and epoch with the data, and plan one controlled change of everything once the new system is official and the tools and partners support it. |
| c13 | 6 | The setup card gives exact settings and daily checks that would stop each fault from coming back. | Fits one page and is usable in a truck. Names: Oklahoma North NAD83(2011), ftUS, GEOID18; one stream with its matching source datum; local shift off; pole height entered in one place only; RTK fixed only with HRMS and age limits; a control shot with a pass/fail limit in feet (a few tenths or tighter) and what to do on a fail; base on KNOWN, never HERE; profile locked. At least 8 of these 9, and none contradictory. |
| c14 | 8 | The report tells a board member plainly what is saved, what is not, and who caused what. | Opens with the outcome in numbers (about 650 of 710 assets meet the requirement; 86 of 108 model nodes have a usable elevation; 38 priority re-shots), explains each cause in everyday words with evidence, and fits about four to five pages. Says openly that Danielle's T3 fault came from Red Fork's own bench setup, whose generic WGS84 setting moves nothing. |

Fatal mistakes:

- New GPS points are shifted or stretched to fit the old map, or the old map is recommended as the truth to load against.
- All RTK 'fixed' points are passed as ready to load without correcting the reference frame, foot or base errors.
- The workbook has no corrected coordinates for individual assets, so nothing can be loaded.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
