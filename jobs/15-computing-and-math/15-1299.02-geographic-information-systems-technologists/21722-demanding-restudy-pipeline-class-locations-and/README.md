# Restudy pipeline class locations and consequence areas

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Geographic Information Systems Technologists and Technicians](../README.md) › demanding assignment for O\*NET task 21722

> **O\*NET task:** Perform geospatial data building, modeling, or analysis, using advanced spatial analysis, data manipulation, or cartography software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Restudy a 12.5-mile gas pipeline in GIS to find where nearby building and gathering places have changed its safety class, and what must be fixed by when. |
|:---|:---|
| Employer (invented) | Ponaganset Gas Transmission Company, Providence, RI |
| To hand over | Excel workbook, GeoJSON or GeoPackage of line segments, and a two-page Word memo |
| Time a person needs from scratch | **44 hours** (three estimates: 44, 44, 44) |
| Left for a person after the AI | **1 hour 50 minutes**, so 95.8% of a person's time is saved (three judges: 80 minutes, 1 hour 50 minutes, 1 hour 55 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Opal Gray  
> **To:** GIS  
> **Date:** Wednesday, October 7, 2026, 8:52 AM  
> **Subject:** Fwd: Line 20 class and HCA refresh
>
> Morning,
>
> This one's yours if you're up for it. Victoria's note is below. Lars did the last one in 2023, and he's moved on, so you're starting from his workbook and whatever's in the folder. Caleb, Ronald and Josh have all turned in their pieces. Leticia's procedure, OM-14, is the house method, so go by that.
>
> What I'd like back by Friday the 16th:
>
> - one Excel workbook with the class, HCA and MCA tables, the pipe check, and the building and site lists behind them
> - one GeoJSON or GeoPackage with the class, HCA and MCA segments as lines, so I can drop it on the map
> - a memo to Victoria in Word, two pages tops
>
> Make the calls you think are right and tell her how you got there. No need to run drafts by me.
>
> Thanks!  
> Opal
>
> ---------- Forwarded message ----------
>
> **From:** Victoria Ward, Pipeline Integrity  
> **To:** Opal Gray  
> **Date:** Tuesday, October 6, 2026, 4:31 PM  
> **Subject:** Line 20 class and HCA refresh
>
> Hey Opal,
>
> Can your group redo the Line 20 study for me, Chepachet to Thornton Gate, with a data date of October 1? I'm sitting down with the Division of Public Utilities on November 5 and I'd rather not walk in with 2023 numbers.
>
> Here's what I'm after:
>
> - Class location for the whole line, by station.
> - HCAs and MCAs by station, and what makes each one what it is.
> - What's changed since 2023.
> - Anywhere the pipe in the ground isn't good for its new class at the MAOP we're running under. For each spot, tell me what would square it up and the date we have to have it done by.
> - Any spot that's close to changing, so it doesn't sneak up on us.
>
> If there's one you'd go after first, say which and why. I don't need a lesson on the rule, just where we stand and what to do about it. If something's a judgment call, tell me that too.
>
> Thanks, I owe you one.
>
> Victoria Ward  
> Pipeline Integrity Manager  
> Ponaganset Gas Transmission Company, Providence

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Fwd\_ dates for L20 sites (farm + camp).eml](inputs/Fwd_%20dates%20for%20L20%20sites%20%28farm%20%2B%20camp%29.eml) · email, 2 KB
- [L20\_centerline.geojson](inputs/L20_centerline.geojson) · map data, 4 KB
- [L20\_class\_HCA\_study\_2023.xlsx](inputs/L20_class_HCA_study_2023.xlsx) · Excel workbook, 8 KB
- [L20\_pipe\_book.xlsx](inputs/L20_pipe_book.xlsx) · Excel workbook, 9 KB
- [L20\_station\_control.csv](inputs/L20_station_control.csv) · CSV table, 1 KB
- [OM-14\_class\_location\_rev6.docx](inputs/OM-14_class_location_rev6.docx) · Word document, 39 KB
- [building\_permits\_2022-2026.csv](inputs/building_permits_2022-2026.csv) · CSV table, 17 KB
- [e911\_address\_points\_2026-09.csv](inputs/e911_address_points_2026-09.csv) · CSV table, 77 KB
- [outside\_areas.geojson](inputs/outside_areas.geojson) · map data, 2 KB
- [roads.geojson](inputs/roads.geojson) · map data, 13 KB
- [site\_contact\_log\_2026.xlsx](inputs/site_contact_log_2026.xlsx) · Excel workbook, 12 KB
- [structures\_2026.geojson](inputs/structures_2026.geojson) · map data, 516 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [L20\_class\_HCA\_MCA\_2026.geojson](output/L20_class_HCA_MCA_2026.geojson) · map data, 17 KB
- [L20\_class\_HCA\_MCA\_study\_2026.xlsx](output/L20_class_HCA_MCA_study_2026.xlsx) · Excel workbook, 120 KB
- [L20\_class\_HCA\_memo\_2026.docx](output/L20_class_HCA_memo_2026.docx) · Word document, 112 KB

L20\_class\_HCA\_memo\_2026.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="L20_class_HCA_memo_2026.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="L20_class_HCA_memo_2026.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Opal,
>
> The Line 20 refresh is done: the workbook, the map layer, and a two-page memo to Victoria.
>
> **Where we stand**
> - Four stretches have gone up in class since 2023. No deadline has passed.
> - On two of them, 4,001 ft in all, the pipe isn't good for its new class at the current MAOP:
>   - **Mill Pond Village, Smithfield:** 3,621 ft, due **January 28, 2027**. This is the one I'd go after first. No new test can hold 936 psig there, so it means replacing the pipe or lowering MAOP to 790.
>   - **The brook crossing at Pine Hollow:** 380 ft, due June 11, 2027.
> - The other two, Absalona Hill Rd and Camp Waterman, need only confirmation paperwork.
> - There are five new HCAs, and Farnum Manor drops off.
> - Deer Run in Smithfield is two occupied homes short of Class 3, on the same kind of pipe as Mill Pond. The final inspection on one of those homes is booked for October 14.
>
> **Calls Victoria should know about** (the main ones are in the memo, the full list in the workbook)
> - I counted Log Road Plaza as one building, not six suites. Counting suites would make Deer Run Class 3 today.
> - Bright Harbor Adult Day Health is 11 ft outside the HCA radius, where the mapped pipe is only good to 25 ft. I left it out of the HCA table and recommended a survey before November 5.
> - The beer garden HCA rests on head counts from August and September only.
>
> **Before it goes out**
> - I had no internet, so the Part 192 limits are from working knowledge. Please have Leticia check them, and whether PHMSA's class-change rulemaking gives us another option at Mill Pond.
> - The "prepared by" and "reviewed by" lines in the workbook are blank for you to fill in.
> - The memo is dated October 7 and says it's from GIS. If it goes out after the 14th, update the Deer Run line.
>
> As a check, I reran the method at June 30, 2023. It gave Lars's segments and counts, with stations within a foot.
>
> The map layer is in State Plane (EPSG 3438), like the other layers in the folder. Filter on LAYER for class, HCA or MCA.
>
> Files are in output/:
> - L20_class_HCA_memo_2026.docx
> - L20_class_HCA_MCA_study_2026.xlsx
> - L20_class_HCA_MCA_2026.geojson

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **80 minutes**. The mapping, counts and pipe checks are sound and clearly explained. But the lead recommendation overlooks a federal rule already in force, and one deadline is about two months late. Both matter before meeting the regulator.
  - Check whether the March 2026 federal rule lets the Mill Pond and Pine Hollow pipe keep its pressure, then correct the options, deadlines and recommendation in the memo and workbook. (60 minutes)
  - Recount Camp Waterman over any 12 months, ask the camp about July 4, 2025, and correct its trigger dates and 2028 paperwork deadline in the memo and workbook. (20 minutes)
- **1 hour 50 minutes** (counts). The counts, maps and pipe checks are sound and usable. But the main recommendation, cutting pressure by January, leaves out a legal alternative already in force, which Victoria must know before deciding or meeting the regulator.
  - Add the federal inspection option, in force since March 2026, to the Mill Pond advice: check eligibility, the March 2028 date and effects on Pine Hollow and Deer Run. (1 hour 30 minutes)
  - Ask Camp Waterman whether it closed July 4, 2025, then correct its high consequence date and, if needed, its paperwork deadline in the memo, workbook and map. (20 minutes)
- **1 hour 55 minutes**. The counts, stations and tables are sound. But the main advice, cutting pressure this winter, overlooks a federal option already in force that may make it unnecessary, and Victoria is about to meet the regulator.
  - Add the 2026 federal option to keep pressure with extra inspections to the Mill Pond, Pine Hollow and Deer Run advice, and recheck the deadlines and recommendation. (1 hour 30 minutes)
  - Recount Camp Waterman over any 12 months, ask the camp whether it closed July 4, 2025, and correct its dates in the memo, workbook and map. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says Mill Pond needs new pipe or a pressure cut by January 28, 2027. A federal rule in force since March 2026 may let eligible pipe keep its pressure under extra inspections, with until March 16, 2028. The memo treats that rule as unsettled. *(missing)*

Slips that would do no harm:

1. Camp Waterman's dates count only the 2026 season, though the rule covers any 12 months. The high consequence test was met in late June 2026, not August 24. The paperwork could be due June 26, 2028, not August 28, unless the camp closed July 4, 2025. *(reasoning or advice)*

The verdict: The segments, building counts, pipe checks and map layer are sound, and the memo is clear about what to fix first. Its main gap is at Mill Pond, where it omits a federal option already in force that might avoid a winter pressure cut or pipe replacement.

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
| What it does best | It gets the building counts, station equations and pipe checks right, and ties each problem stretch to a fix and a due date. | It handles station jumps, unit counts, permits and gathering places correctly, proves the method against the 2023 study, and gives dated fixes. | Catches the buried traps in permits, test records and site logs, and turns them into correct stations, pipe verdicts, deadlines and near-miss warnings. |
| What holds it back | It treats a federal rule already in force as unsettled, so Victoria isn't told Mill Pond might keep its pressure under extra inspections. | It misses a 2026 federal rule that could let Mill Pond keep its pressure, saying only that the rule's status was unchecked. | The Mill Pond advice leaves open a 2026 federal rule that might avoid a pressure cut or replacement, saying only that its status was unchecked. |
| Why this grade | The class, consequence-area and pipe findings are sound, traceable and ready to use. It misses a newer federal option at Mill Pond but says it couldn't check the rule. Most professionals would make more counting or deadline errors. | The counts, maps and pipe checks hold up and avoid traps many would fall into. The missed rule matters, but the memo and message flag that it needs checking, and the recommended pressure cut is safe. | Everything requested is here, traceable and usable. It handles details most would miss. The missed new rule matters for Mill Pond, but the memo admits the gap, and its advice and date are on the safe side. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the centerline from the in-service segments: 66,000 ft, all 14 control points fit, and both station equations are handled correctly.
- Recounted buildings within 660 ft from footprints, permits and 911 points at October 1, 2026 (567). All class limits, cluster counts (59, 54, 11, 44) and tipping dates match, except the Camp Waterman date noted below.
- Reran the class routine at June 30, 2023. It reproduces Lars Hall's class segments and counts within 1 ft of station.
- Recomputed all HCA and MCA circles (422.2 ft and 270.4 ft) for sites, buildings and roads. All 9 HCAs and 13 MCAs match within about 1 ft.
- Counted the farm days (52), the camp's 2026 days and weeks (54 and 10) and the beer garden days (80). All match the submission.
- Checked design pressure, test factor, hoop stress and the 24-month dates for every pipe row. The arithmetic is right and 4,001 ft does not qualify on test or design.
- Recalculated the workbook in LibreOffice. No cached value differed.
- Checked the GeoJSON: 36 lines in EPSG 3438, all on the centerline, with lengths, references and stations matching the tables.
- Looked at both memo pages and the first eight workbook page images. The memo is two pages and nothing is unreadable or overlapping.
- Read 49 CFR 192.3, 192.5, 192.611 and 192.903 as in force on October 1, 2026, through the eCFR API. The class, HCA and MCA limits used are right, but 192.611 has a paragraph (a)(4) that the work does not apply.

Inspector 2:

- Rebuilt the in-service centerline: 66,000 ft, with both station equations handled correctly. All segment stations agree.
- Recounted buildings within 660 ft at June 30, 2023 and October 1, 2026 from footprints, permits and 911 points. I got 567 buildings and maximums of 59, 54, 44, 11 and 276, the same as submitted. The dates each count tipped also match for Mill Pond, Pine Hollow and Absalona Hill Rd.
- Reran the class clusters under OM-14 section 4. All 14 class segments match within 1 ft.
- Reran potential impact circles for sites, 20 or more buildings, 5 or more buildings, and roads. The HCA and MCA limits match within about 1 ft.
- Recounted Harvest Moon Farm days: 43 gate days plus 9 Fridays is 52, with the 50th on September 24, 2026. Correct.
- Recalculated hoop stress, design pressure and test-supported MAOP for the pipe in each class segment. The 790, 876, 948, 950, 574 and 900 psig figures are all correct.
- Checked the GeoJSON: 36 lines, all on the centerline, with lengths and stations matching the tables, in EPSG 3438.
- Read 49 CFR 192.3, 192.5, 192.611, 192.903 and 192.905 as in force on October 1, 2026 (eCFR). 192.611 has a new option (a)(4) that the work leaves out.
- Tested Camp Waterman against the 'any 12-month period' wording using both seasons in the director's email. The date the class changed does not hold.
- Looked at both memo pages and a sample of the workbook pages. The memo is two pages and nothing is clipped or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. SETUP. Pipe in service is 66,000 ft. Pipe footage to station: 0 to 17,140 ft, station = footage; 17,140 to 39,873.6 ft, add 345; beyond that, subtract 271. Equations: 171+40.0 back = 174+85.0 ahead; 402+18.6 back = 396+02.6 ahead. Impact radius = 0.69 x diameter x square root of MAOP: 422.2 ft on the 20 in. at 936 psig, 270.4 ft on the 16 in. at 600 psig.
   - The work **agrees**
2. RULE VALUES USED (49 CFR Part 192). Class counts use 660 ft each side of any continuous mile: 10 or fewer buildings is Class 1, 11 to 45 is Class 2, 46 or more is Class 3. Place of assembly: 20 or more people, 5 days a week, 10 weeks in 12 months, within 300 ft. A cluster ends 660 ft past its last building. HCA Method 2: a circle holding 20 or more buildings or an identified site. MCA: a circle holding 5 or more buildings, or pavement of an interstate, freeway, or other principal arterial with 4 or more lanes.
   - The work **agrees**
3. CLASS TABLE, OCTOBER 1, 2026 (station; footage; count in the highest mile).<br>1: 0+00 to 66+76; 6,676 ft; Class 1<br>2: 66+76 to 148+99; 8,223 ft; Class 2; 24; no change<br>3: 148+99 to 159+78; Class 1<br>4: 159+78 to 169+67; 989 ft; Class 3, Camp Waterman; was Class 1<br>5: 169+67 to 187+15 (crosses the first equation; 1,404 ft); Class 1<br>6: 187+15 to 226+48; 3,933 ft; Class 2; 11; was Class 1<br>7: 226+48 to 267+56; Class 1<br>8: 267+56 to 328+76; 6,120 ft; Class 3; 59; was Class 2<br>9: 328+76 to 365+83; 3,707 ft; Class 2; no change<br>10: 365+83 to 397+93 AH (crosses the second equation; 3,826 ft); Class 1<br>11: 397+93 AH to 489+35; 9,142 ft; Class 2; 44 at Log Road / Deer Run; no change<br>12: 489+35 to 533+15; 4,380 ft; Class 3; 54; was Class 2<br>13: 533+15 to 552+48; 1,933 ft; Class 2; no change<br>14: 552+48 to 657+29; 10,481 ft; Class 3; about 276; no change<br>The four-story hotel does not make Class 4: one such building is not 'prevalent'.
   - The work **agrees**
4. HCAs. New: farm field 36+03 to 55+07; group home at 178 Snake Hill Rd 65+57 to 80+45; Camp Waterman 154+26 to 178+64; Mill Pond by count (21 buildings) 292+41 to 303+25; Stillwater beer garden 406+42 to 423+47. Unchanged: hotel 586+25 to 597+93; Atwood Gardens 602+27 to 614+02; Shun Pike warehouse 615+54 to 628+04; Hopkins Ave preschool 635+16 to 643+71. Removed: Farnum Manor 305+65 to 320+44. Provisional: Bright Harbor Adult Day Health, 433 ft from the line near station 431+75. With 25 ft added to the search radius its circles center on about 429+90 to 432+87, so an HCA of roughly 425+67 to 437+09. Any reasonable provisional length is fine, and so is 'not an HCA until the pipe is located in the field', if the reason is given.
   - The work **agrees**
5. MCAs. 286+24 to 292+41 buildings; 303+25 to 317+41 buildings; 342+03 to 357+31 US 44; 379+88 to 400+36 BK I-295; 405+64 to 406+42 buildings; 423+47 to 444+49 buildings; 498+23 to 507+71 and 508+35 to 519+17 buildings (Pine Hollow); 578+32 to 586+25, 597+93 to 602+27, 614+02 to 615+54, 628+04 to 635+16, 643+71 to 657+29 buildings, the last also US 6. Building-based MCA ends can differ by up to 100 ft with how address points are tied to footprints. If Bright Harbor is made an HCA, the 423+47 MCA is cut accordingly. At US 44 the road's drawn centerline is 431 ft away but its pavement edge is 392 ft away.
   - The work **agrees**
6. PIPE CHECK. Stress = pressure x diameter / (2 x wall). New-pipe limits are 72, 60 and 50% of SMYS for Classes 1, 2 and 3. If a segment was tested in place for at least 8 hours, 192.611 allows 0.8 x test pressure (72% at most) in Class 2 and 0.667 x test pressure (60% at most) in Class 3.<br>Mill Pond: P-04, 1,489 ft, and P-06, 2,131 ft, at 64.1%: not acceptable at 936 psig at any test pressure. Existing test supports 0.667 x 1,185 = 790 psig. New-pipe limit is 730 psig. P-05 (41.6%) is fine. Either pressure, or replacement, is a correct fix. A new higher test could support at most 876 psig (60% of SMYS). A cut would in practice apply to the whole 20 in. system.<br>Pine Hollow: 0.219 in. pipe at 52.2%. P-09 and P-11 (4,000 ft) cleared at 603 psig against 600. P-10, 380 ft, not cleared because its only test was 4 hours in a yard. Test in place for 8 hours to at least 900 psig, replace, or reduce to 574 psig.<br>Absalona Hill: P-04 at 64.1% is over 60% but cleared at 948 psig. Needs a confirmation file only.<br>Camp: P-03 at 57.7% is over 50% but cleared at 950 psig. Needs a confirmation file only.
   - The work **agrees**
7. DEADLINES, 24 months from the change. Mill Pond: 39 + building 1 (4 units, 6/14/2024) = 43, + building 2 (1/28/2025) = 47, so January 28, 2027. Pine Hollow: 40 existing + sixth new home on 6/11/2025 = 46, so June 11, 2027. Absalona Hill: unit certified 8/22/2025 = 11, so August 22, 2027. Camp: the tenth full five-day week ended 8/28/2026 (the week of July 3 had four days), so August 28, 2028; any date in June to August 2028 with a reason is acceptable.
   - The work **agrees**
8. CLOSE TO CHANGING. Log Road / Deer Run stands at 44. Open permits: 19 Deer Run (final inspection 10/14/2026), 21 and 23 Deer Run. The second certificate makes 46 and Class 3 from 397+93 AH to 449+13, all P-08 at 64.1%, so it would have the same problem as Mill Pond. Mentioning that Absalona Hill sits at exactly 11 is a plus, not required.
   - The work **agrees**
9. Workers may mention PHMSA's more recent rulemaking on managing class changes through integrity assessment. Neither reward nor penalize it, so long as the four deadlines and the fixes above are given.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Dwelling units against footprints. Each unit counts as a building. Footprints at Mill Pond number 45, one short of Class 3, but the five finished condominium buildings hold 20 units in the 911 address points, which makes 59. At Absalona Hill a footprint coded as a garage is a dwelling in the address points and permit list. Address suites at the plaza and office are businesses and do not multiply.
- What is really standing on October 1. At Log Road / Deer Run the footprints include three unfinished houses and one house razed in July 2026, leave out a house finished in August 2026, and code an occupied taproom as a barn. Joining permits, 911 points, footprints and the site log gives 44. Raw footprints give 46 and raw address points give 48, and both wrongly make it Class 3.
- Three different occupancy tests from Part 192, none quoted in the files. Class 3 by assembly and an HCA building both need 20 people 5 days a week for 10 weeks. An outside HCA area needs 20 people on 50 days a year. A facility for people who are hard to evacuate needs no head count. The farm reaches 52 separate days only when the gate tally (43 days, once same-day double entries are removed) is added to the Friday list in the email (9 good nights). The taproom building fails but its beer garden passes on about 78 days a season.
- Pipe strength against class. The new class ends do not line up with the pipe breaks. Good 2012 pipe sits in the middle of Mill Pond with thin pipe at both ends. Section 192.611 clears some thin pipe on existing tests but not pipe above 60% of SMYS, and not a string that was tested for 4 hours in a yard.
- The compliance clock. Section 192.611(d) gives 24 months from the class change, not from the study. The change date has to be worked out by finding which occupancy certificate brought each count to 46 or 11.
- Station equations. Stations jump ahead 345 ft at the 1998 relocation and repeat over 616 ft at the 2024 relocation. Pipe footage is not the difference in stations across either one, and stations 396+03 to 402+19 occur twice.
- Map accuracy. The adult day center misses the impact radius by 10.8 ft, less than the 25 ft accuracy of the 1988 centerline. A clean 'no' from the software is not a safe answer.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Finds the two new Class 3 stretches set by building count, with correct ends | Both reported as new Class 3, ends within 30 ft: Mill Pond, station 267+56 to 328+76 (6,120 ft, 59 buildings counted), and Pine Hollow, 489+35 to 533+15 (4,380 ft, 54 counted). Both were Class 2 in 2023. |
| c2 | 7 | Finds the new Class 2 stretch at Absalona Hill Road, with 11 buildings | Station 187+15 to 226+48 (3,933 ft, within 30 ft) moves from Class 1 to Class 2 on a count of 11. The eleventh is the garage at 296 Absalona Hill Rd converted to a dwelling (Unit B, permit certificate 8/22/2025). |
| c3 | 8 | Keeps Log Road / Deer Run at Class 2 and warns it is about to tip | Counts 44, so still Class 2. Says three Deer Run houses have open permits and the second certificate makes 46 and Class 3. Says this would put about 5,120 ft (397+93 AH to 449+13) of the same thin 0.281 in. pipe in trouble. |
| c4 | 7 | Makes the pipe beside Camp Waterman Class 3 as a place of assembly | Class 3 from 159+78 to 169+67 (about 989 ft, within 30 ft), because in 2026 the field held 20 or more people 5 days a week for 10 full weeks within 300 ft of the pipe. No other outdoor site is given Class 3. |
| c5 | 9 | Finds the farm field, group home, beer garden and camp as new HCAs with full length | All four as new HCAs, ends within 30 ft: farm field 36+03 to 55+07, group home 65+57 to 80+45, camp 154+26 to 178+64, beer garden 406+42 to 423+47. Lengths run one impact radius (422.2 ft) past the last circle center. |
| c6 | 6 | Adds the Mill Pond HCA by building count and drops the old nursing home HCA | New HCA at 292+41 to 303+25 (within 30 ft), where circles hold 21 buildings with each condominium unit counted. The 2023 HCA at Farnum Manor (305+65 to 320+44) is removed because the home closed in November 2023. |
| c7 | 5 | Leaves out the gathering places that do not qualify or are out of reach | No HCA for the chapel (2 busy days a week), Ridgeline office (3 days), Log Road Plaza (under 20), fire station, soccer fields (505 ft away), Cedarcrest Assisted Living (305 ft against a 270.4 ft radius) or the school. A reason is shown for each. |
| c8 | 7 | Flags Bright Harbor Adult Day Health as too close to call on map accuracy | Sees that it is 433 ft from a 422.2 ft radius, and that the centerline there is only good to 25 ft (HORIZ\_ACC\_FT). Treats it as an HCA for now, or says to survey the pipe before ruling it out. Notes frail clients count at any number. |
| c9 | 6 | Road-based MCAs are right, including the repeated station at I-295 | MCAs at US 44 (342+03 to 357+31, reached only when measured to pavement edge) and I-295 (379+88 to 400+36 BK), within 40 ft, with the BK mark. None for RI 5, RI 116 or the two-lane part of US 44. |
| c10 | 10 | Says the 0.281 in. pipe at Mill Pond cannot stay at 936 psig, and gives valid fixes | Pipe P-04 (267+56 to 282+45) and P-06 (307+45 to 328+76), about 3,620 ft, runs at 64.1% of SMYS. Class 3 allows 60% at most even with a test, so retesting alone fails. Fix: replace, or cut MAOP to about 790 psig (existing test) or 730 psig (new-pipe limit). |
| c11 | 8 | Separates pipe that existing tests clear from the brook crossing that needs work | Existing tests clear the Absalona pipe (0.8 x 1,185 = 948 psig), camp pipe (0.667 x 1,425 = 950) and P-09/P-11 at Pine Hollow (0.667 x 905 = 603). The 380 ft string P-10 (506+29 to 510+09) is not cleared: 4-hour yard test. It needs an in-place 8-hour test to 900 psig, replacement, or about 575 psig. |
| c12 | 8 | Counts each 24-month deadline from when the class changed, not from this study | Mill Pond January 28, 2027; Pine Hollow June 11, 2027; Absalona Hill August 22, 2027; camp in summer 2028 (about August 28). The first three run from the certificate that brought the count to 46, 46 and 11. |
| c13 | 4 | Map file opens in the right place and matches the workbook | Segments lie on the in-service centerline (not the 1998 or 2024 abandoned route), in the right coordinates, carry class or area type, stations and reason, and use the same segment numbers and ends as the workbook. |
| c14 | 4 | Memo opens with Mill Pond first and a workable plan before January | Within two pages, the opening names Mill Pond as the first job, gives the date, and says replacement cannot realistically be done in under four months, so a pressure cut is the interim step. Judgment calls are stated openly. |

Fatal mistakes:

- Tells Victoria that Mill Pond is still Class 2, or that all pipe is adequate for its class at the current MAOP.
- Stations are wrong by hundreds of feet along much of the line because the two station equations were ignored, so crews would be sent to the wrong place.
- The study follows the abandoned 1998 or pre-2024 route instead of the pipe in service.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
