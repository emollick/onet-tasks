# Build the fire department hydrant map book

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Geographic Information Systems Technologists and Technicians](../README.md) › demanding assignment for O\*NET task 21716

> **O\*NET task:** Design or prepare graphic representations of Geographic Information Systems (GIS) data, using GIS hardware or software applications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a print-ready hydrant map book for fire officers, rating every hydrant from raw flow tests, and write the one-page cover letter that goes with it. |
|:---|:---|
| Employer (invented) | Merritt Falls Utilities District, Merritt Falls, ME |
| To hand over | 11x17 PDF map book (index, map sheets, hydrant list) and one-page Word cover letter |
| Time a person needs from scratch | **36 hours** (three estimates: 34, 36, 40) |
| Left for a person after the AI | **65 minutes**, so 97% of a person's time is saved (three judges: 40 minutes, 65 minutes, 80 minutes) |
| Mistakes that matter | **5**, and 1 harmless slip |
| The AI worked for | 23 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MERRITT FALLS UTILITIES DISTRICT**  
> **Work Order 26-0262**
>
> | | |
> |---|---|
> | Opened | Mon 12/14/2026, 7:50 AM |
> | Requested by | Lisa Turner, Superintendent |
> | Assigned to | GIS Technician |
> | Type | Mapping |
> | Priority | High |
> | Due | Mon 12/21/2026, noon |
> | For | Chief Gerald Patterson, Merritt Falls Fire Department |
>
> **Description**
>
> Build the new hydrant map book for the fire trucks. It replaces the 2014 book, which comes off the trucks the day this one goes on. Officers will use it in the cab, at night, to pick a hydrant and decide on a hose lay.
>
> Chief Patterson's list is in his 12/8 email. Treat it as the spec. MS-04 applies, since this leaves the office.
>
> 1. Map sheets covering every hydrant he could be sent to: ours, the four at Northern Crown, and the department's two dry hydrants.
> 2. An index sheet that gets an officer from a street to the right page.
> 3. A hydrant list in tag order: tag, location, sheet, NFPA 291 class, gpm, main size.
>
> Class and gpm come from our flow tests. The workbook is field readings only. Nobody has worked up the ratings, so that is yours to do. Round gpm to the nearest 10.
>
> Show what an officer needs to find a hydrant and put it to work. Leave the rest off.
>
> Also write the cover letter to the Chief, for my signature. One page. Tell him how to read the book and what his officers have to know before they rely on it. If the book departs from anything on his list or in MS-04, say what and why. He will read it to the officers at the 12/22 drill, so write it for them.
>
> **Hand over**
>
> - Hydrant book: one PDF, 11x17, at finished size, ready to print at 100 percent. I am sending it straight to the printer, so no draft marks on the sheets.
> - Cover letter: Word file, one page.
>
> **Attachments**
>
> - patterson_hydrant_book_2026-12-08.eml
> - MS-04_map_and_drawing_standard.docx
> - data_dictionary.txt (read this first)
> - hydrant_inventory.csv
> - hydrant_flow_tests_2022-2026.xlsx
> - work_orders_2025-2026.csv
> - GIS layers, GeoJSON: water_mains, water_appurtenances, road_centerlines, structures, hydrography, rail_and_bridges
>
> I am out until Friday and Jason has the crew on the Birch Street job. Use your judgment and write down what you decided.
>
> L. Turner

Files that came with it ([all of them as text](inputs-as-text.md)):

- [MS-04\_map\_and\_drawing\_standard.docx](inputs/MS-04_map_and_drawing_standard.docx) · Word document, 37 KB
- [data\_dictionary.txt](inputs/data_dictionary.txt) · text, 2 KB
- [hydrant\_flow\_tests\_2022-2026.xlsx](inputs/hydrant_flow_tests_2022-2026.xlsx) · Excel workbook, 15 KB
- [hydrant\_inventory.csv](inputs/hydrant_inventory.csv) · CSV table, 12 KB
- [hydrography.geojson](inputs/hydrography.geojson) · map data, 10 KB
- [patterson\_hydrant\_book\_2026-12-08.eml](inputs/patterson_hydrant_book_2026-12-08.eml) · email, 2 KB
- [rail\_and\_bridges.geojson](inputs/rail_and_bridges.geojson) · map data, 5 KB
- [road\_centerlines.geojson](inputs/road_centerlines.geojson) · map data, 33 KB
- [structures.geojson](inputs/structures.geojson) · map data, 266 KB
- [water\_appurtenances.geojson](inputs/water_appurtenances.geojson) · map data, 23 KB
- [water\_mains.geojson](inputs/water_mains.geojson) · map data, 33 KB
- [work\_orders\_2025-2026.csv](inputs/work_orders_2025-2026.csv) · CSV table, 13 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MFUD\_Hydrant\_Map\_Book\_2026-12.pdf](output/MFUD_Hydrant_Map_Book_2026-12.pdf) · PDF, 281 KB
- [MFUD\_Hydrant\_Map\_Book\_Cover\_Letter\_2026-12.docx](output/MFUD_Hydrant_Map_Book_Cover_Letter_2026-12.docx) · Word document, 37 KB
- [MFUD\_Hydrant\_Ratings\_Worksheet\_2026-12.xlsx](output/MFUD_Hydrant_Ratings_Worksheet_2026-12.xlsx) · Excel workbook, 28 KB

MFUD\_Hydrant\_Map\_Book\_2026-12.pdf (the first 1 of 12 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="MFUD_Hydrant_Map_Book_2026-12.pdf, page 1" width="420"></a>

MFUD\_Hydrant\_Map\_Book\_Cover\_Letter\_2026-12.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="MFUD_Hydrant_Map_Book_Cover_Letter_2026-12.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Lisa,
>
> The hydrant book and the Chief's cover letter are done. I added a ratings worksheet for our files. It shows how each rating was worked up and lists my decisions, and it names restricted facilities, so keep it in the office.
>
> The book is 12 sheets, two per sleeve, so it fits his six. Sheet 1 is the index, 2 to 11 are maps, and 12 is the hydrant list. Have the printer run it at 100 percent, not "fit to page," or the scale bar will be wrong.
>
> **Read these before you sign**
>
> 1. **The scale is 1 inch = 300 feet, not the 200 he asked for.** At 200 the book needs eight sleeves. The letter opens with this, because 1,000 feet of hose is now 3 1/3 inches on the page instead of 5.
> 2. **The East Side has about 360 gpm in total.** Since the Mill Street main was lost in April, everything across the river runs on one 6 inch main. Only 47, 48 and 49 were retested, and they fell from about 1,300 gpm to about 360. I threw out the older tests over there. The other nine East Side hydrants are marked class C, under 400. That is my judgment, not a test, and the letter calls it our one exception to MS-04.
> 3. **Twenty hydrants are not rated.** Sixteen have no usable test, including the four at Northern Crown. On 4, 29, 39 and 85 the pressure barely dropped, so the book shows the measured flow with a plus sign.
> 4. **Hydrants 10 and 73 are shown out of service,** from the December and November work orders. With 73 out, the nearest working hydrant to the nursing home is 69. It is about 1,100 feet away and has no flow test. I would test it first.
> 5. **Bonnet colors are wrong on 16 of the 68 hydrants I could rate.** Twelve of those promise more water than they give. The letter tells his officers to trust the book over the bonnet.
>
> **Other choices I made**
>
> - No restricted facilities are shown. The Standpipe Road main stops just past hydrant 39 so it doesn't point to one.
> - Dead ends come from our main layer, which has no line from the wells. I took Houlton Road as fed from town only. Please tell me if that is wrong.
> - The letter is dated December 21. Change it if you sign another day.
>
> Files are in output/:
> - MFUD_Hydrant_Map_Book_2026-12.pdf
> - MFUD_Hydrant_Map_Book_Cover_Letter_2026-12.docx
> - MFUD_Hydrant_Ratings_Worksheet_2026-12.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **40 minutes**. The maps are clear, complete and safe to use, and the scale change is justified and explained. But two hydrants carry the wrong class, the Chief gets wrong bonnet counts, and estimates appear in the trucks unlabeled.
  - Re-rate the four low-pressure hydrants (83, 84, 87, 94) by the national rule, then correct the maps, list, worksheet and the letter's wrong-color bonnet counts. (30 minutes)
  - State on the two East Side map sheets and the hydrant list that the nine 'under 400' ratings are estimates, not test results. (10 minutes)
- **65 minutes** (counts). The book is clear, complete and nearly ready to print. But two hydrants carry the wrong class, nine estimates look like test results, and three labels hide shared water. These are quick fixes, best made before printing.
  - Re-rate low-pressure hydrants 83, 84, 87 and 94 by the national standard, then correct the maps, list, worksheet and the letter's wrong-color bonnet counts. (40 minutes)
  - Say in the book itself, on the East Side maps and the list, that nine hydrants' 'under 400' figures are estimates, not test results. (15 minutes)
  - Mark hydrants 59, 64 and 67 as fed from one direction on Sheet 2 and in the list, so crews don't assume separate water. (10 minutes)
- **80 minutes**. The maps are clear, complete and nearly ready to print. But two hydrants carry the wrong class, some estimates look like test results, a few shared-main warnings are missing, and the letter repeats wrong figures to the Chief.
  - Re-rate low-pressure hydrants 83, 84, 87 and 94 by the national standard, correct the maps, list and worksheet, and note the different basis. (35 minutes)
  - Mark the nine untested East Side hydrants as estimates on sheets 10, 11 and 12, since the book says its flows come from tests. (15 minutes)
  - Mark hydrants 59, 64 and 67, and the four private plant hydrants on the map, as dead end, so two engines don't unknowingly share one main. (15 minutes)
  - Correct the letter's wrong-color bonnet counts to 14 and 10, and match them in the worksheet. (5 minutes)
  - Correct the claim that the Chief's 200-foot scale needs eight sleeves, and the worksheet's reason for rejecting 250 feet. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Hydrants 83, 84, 87 and 94 have standing pressure under 40 psi, which the national standard rates differently. The book prints 83 as class B (should be A, about 1,100 gpm) and 84 as C (should be B, about 550), without saying so. *(fact or figure)*
2. Nine East Side hydrants are printed as class C, 'under 400 GPM', with nothing in the book saying this is an estimate. Sheet 1 says flows come from tests. Only the cover letter, which stays out of the truck, admits it is judgment. *(missing)*
3. The letter tells officers 16 bonnets are the wrong color and 12 promise too much water. Hydrants 83 and 84 are actually painted correctly, so the counts should be 14 and 10. *(fact or figure)*
4. The Chief is told his 200-foot scale needs eight sleeves. Using the half-page maps this book already uses, it needs about seven, and narrower panels could fit six. The worksheet also wrongly dismisses 250 feet, which would fit. *(reasoning or advice)*
5. Hydrants 59, 64 and 67 sit on a loop fed by one main, but the list and labels do not mark them as dead end. The private plant hydrants, fed the same way, are marked in the list but not on the map. *(fact or figure)*

Slips that would do no harm:

1. On Sheet 7, 'Mill Street' is printed twice in one block and not at all east of Main Street. Bridge Street is named only at its far west end. *(layout or craft)*

The verdict: A clear, readable 12-sheet book that handles the lost river main, posted bridge and out-of-service hydrants well. But two hydrants carry the wrong class, nine estimates look like test results, and the letter's bonnet counts and scale explanation are wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It catches the lost river main, throws out the outdated East Side tests, and warns officers on the map that about 360 gpm is all there is. | It turns raw tests and work orders into clear, print-ready maps that warn officers about the weak East Side, dead hydrants and the posted bridge. | It catches the lost river main, voids the outdated East Side tests, and warns officers on the map that about 360 gpm is all there is. |
| What holds it back | It gives up the Chief's 200-foot scale on an overstated sleeve count, and prints two low-pressure hydrants one class too low without saying so. | Two low-pressure hydrants are rated a class too low, and nine East Side ratings are not plainly marked as estimates inside the book. | It overstates how many sleeves the Chief's 200-foot scale needs, and dismisses 250 feet, so he loses his first request on a weak reason. |
| Why this grade | Clear, print-ready maps fit the binder and flag dead, dry and weak hydrants that many would miss. The rating errors understate water, so they err on the safe side. The scale change is disclosed, though its reason is overstated. | The book is usable in the truck and catches dangers many technicians would miss, such as outdated East Side tests and out-of-service hydrants. Its rating errors are few and mostly understate the water available. | The book is clear, printable and usable in a dark cab, and it catches hazards many would miss. Its rating errors are few and understate the water. The scale argument is flawed but openly disclosed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated all flow tests (Q = 29.84 c d² √p, rated to 20 psi, latest valid test): every printed gpm and NFPA 291 class agrees, including 3, 77 and 83, which sit on a rounding edge
- Bonnet check: 68 rated, 16 wrong, 12 over-promising. Confirmed
- Counts: 20 not rated (16 no test, 4 too light), 9 East Side by judgment, 2 dry hydrants. All 99 hydrants accounted for and 42 noted as removed. Confirmed
- Work orders: 10 and 73 out, 32 back in service, 91 to 93 seasonal, Mill Street main lost, bridge posted at 10 tons. All carried through correctly
- Reprojected the roads and measured the rewritten location distances along the centerlines: all agree within about 10 ft
- Track crossings: Church, Mill, Elm, Bridge and Starch Factory Road only. Confirmed
- Main sizes in the list agree with the mains layer
- PDF: 12 pages at 11x17, smallest type 8.5 pt, one embedded sans family, scale bar correct at 1 inch = 300 ft, MS-04 statement word for word, no restricted facility drawn
- Traced feed direction through the mains: dead-end marking is inconsistent on Sheet 2 and in the list
- Solved for the fewest sheets that cover all hydrants at 200 and 250 ft per inch: 200 does not fit six sleeves, but the stated sheet counts ignore split sheets
- Cover letter is one page in Word, and its figures agree with the book

Inspector 2:

- Recalculated all 81 worked tests (coefficients, pitot flow, 20 psi formula, latest test used): the arithmetic matches the book, but the rating pressure is wrong for hydrants with static under 40 psi
- Checked the main size printed for each hydrant against the MAIN\_ID join, and the dead-end flags by eye against main connectivity: correct
- Checked status against the work orders: 10 and 73 out, 32 back in service, 42 removed, 91 to 93 seasonal, East Side tests before April 2026 voided: correct
- Projected the state layers to Maine East and measured the distances in the location text along the centerlines: all agree to within about 10 ft
- Checked plotted hydrant positions and the scale bar on sheets 2 to 11: true at 1 inch = 300 feet
- Checked track crossings (Church, Mill, Elm, Bridge, Starch Factory Road): correct
- Checked PDF page size, embedded fonts, smallest text (8.5 pt), printer margin, the MS-04 statement and restricted facilities: all meet the standard
- Ran a set-cover calculation for sheets needed at 200 and 250 feet per inch: it does not support the eight-sleeve claim
- Recounted the bonnet mismatches: 16 and 12 match the worksheet, but fall to 14 and 10 once 83 and 84 are rated correctly
- Looked at every page image: no unreadable or missing hydrants found

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. Flow per outlet Q = 29.84 x c x 2.5^2 x sqrt(pitot psi), c = 0.90 RND, 0.80 SQ, 0.70 PROJ. Add all outlets and both flow hydrants. Rated flow = Q x ((static - base)/(static - residual))^0.54, where base is 20 psi, or half of static when static is under 40 psi. Result goes to the gauge hydrant. Use the newest test: 1, 9, 15 and 23 were retested in 2026, and 47, 48 and 49 were retested 9/16/2026. Classes: AA 1,500 and up, A 1,000 to 1,499, B 500 to 999, C under 500. Worked example, hydrant 62: pitot 27, RND, Q = 872; (62-20)/(62-31) = 1.355; to the 0.54 = 1.178; 1,028, shown as 1,030, class A. RATED, 68 hydrants (tag, class, gpm): 1 AA 2340; 2 AA 1780; 3 AA 2130; 4 AA 2510; 5 AA 2630; 6 AA 2470; 7 AA 2320; 8 AA 2330; 9 AA 2400; 11 AA 1910; 12 AA 1650; 13 A 1120; 14 AA 2360; 15 AA 1700; 16 AA 2510; 17 AA 1870; 20 AA 2130; 21 AA 1980; 22 AA 2240; 23 B 970; 24 A 1450; 25 AA 1800; 26 AA 1960; 27 AA 1790; 28 AA 2210; 29 AA 3330; 30 AA 2300; 32 AA 2280; 33 C 450; 34 B 870; 36 C 410; 37 AA 2220; 39 AA 4630; 40 AA 1840; 47 C 370; 48 C 360; 49 C 360; 54 A 1280; 55 A 1210; 56 B 560; 57 A 1430; 58 AA 1630; 59 B 840; 61 A 1120; 62 A 1030; 63 A 1090; 64 B 660; 66 B 570; 67 B 690; 68 B 820; 70 A 1270; 71 A 1230; 72 B 800; 74 B 660; 76 C 490; 77 B 620; 78 C 410; 79 AA 1770; 80 A 1440; 81 AA 1570; 83 A 1100; 84 B 550; 85 AA 2730; 86 AA 2590; 87 A 1200; 88 B 850; 89 C 460; 94 A 1340. Count: 33 AA, 14 A, 13 B, 8 C. Hydrant 76 (490) and 62 (1,030) sit close to a class line but round the same way with any usual form of the constant. NOT TESTED, 13: 18, 19, 31, 35, 38, 41, 50, 60, 65, 69, 75, 82, 90. Several of these were opened as flow hydrants, which does not rate them. WITHDRAWN, 7, with the 2024 figures that should not be used: 43 B 840; 44 A 1,440; 45 A 1,460; 46 B 810; 51 A 1,070; 52 A 1,190; 53 B 630. Untested 41 and 50 are on the same weakened system. West bank ratings do not change, because the village grid feeds them. OUT OF SERVICE, 2: 10 (hit by plow 12/3/2026, would rate AA 2,170) and 73 (frozen 11/24/2026, would rate B 590). Both still read IN SERVICE in the inventory, which was run 11/20. Printing the old rating is acceptable only if out of service dominates. 32 was repaired 8/28/2026 and is in service. WINTER DRY, 3: 91 (never tested), 92 (B 770 when charged), 93 (B 690 when charged). OTHER: P-1 to P-4 private, no data. D-1 and D-2 dry hydrants, no pressure. 42 removed in 2021. Total on the maps: 99. BONNET MISMATCHES, 14 rated hydrants (tag, paint, tested class): 1 green, AA; 11 orange, AA; 23 green, B; 25 green, AA; 33 green, C; 47 green, C; 48 green, C; 49 green, C; 55 lt blue, A; 56 green, B; 59 green, B; 70 orange, A; 78 green, C; 89 orange, C. Paint too high at 23, 33, 47, 48, 49, 55, 56, 59, 78, 89. Paint too low at 1, 11, 25, 70. Withdrawn hydrants with green bonnets (44, 45, 51, 52) and orange bonnets (43, 46, 53) are fair additions. SCALE CHECK. Straight-line distances between hydrant symbols on the printed page: 1 to 4: 1196 ft = 5.98 in at 1 in=200 ft, 3.99 in at 300, 2.99 in at 400; 3 to 15: 1463 ft = 7.32 in at 1 in=200 ft, 4.88 in at 300, 3.66 in at 400; 71 to 72: 2133 ft = 10.66 in at 1 in=200 ft, 7.11 in at 300, 5.33 in at 400; 62 to 59: 935 ft = 4.67 in at 1 in=200 ft, 3.12 in at 300, 2.34 in at 400; 74 to 77: 985 ft = 4.93 in at 1 in=200 ft, 3.28 in at 300, 2.46 in at 400; 88 to 87: 960 ft = 4.80 in at 1 in=200 ft, 3.20 in at 300, 2.40 in at 400; 79 to 80: 585 ft = 2.92 in at 1 in=200 ft, 1.95 in at 300, 1.46 in at 400. The page must be 17 x 11 inches. SHEET COUNT. Covering only the hydrants, landscape north-up sheets using the whole printable 16.5 x 10.5 inches need 15 at 1 inch = 200 feet, 10 at 300 and 7 at 400. With a normal border and title strip it is 16, 11 and 8. Turning some sheets on their side brings 300 down to 10 with all mains covered. Acceptable answers: one scale near 1 inch = 300 feet in 12 faces; 200 in the village with 400 or similar outside, flagged on every sheet; strip maps at 200 with two panels to a face; any other layout that fits 12 faces, stays at 8 point and is explained. Holding 200 and running past 12 faces ignores the binder, which will not close on a seventh sleeve. BRIDGE. Mill Street Bridge is posted at 10 tons (20,000 lb). Engine 2 is 41,200 lb, Engine 3 is 38,600 lb, Tank 4 is 58,000 lb. All must use the Bridge Street Bridge to reach the East Side. NURSING HOME. Hydrant 73 is the only hydrant at St. Anne Nursing Home. Hydrant 69, at the foot of Hospital Drive, is about 1,130 feet from 73 and has never been tested. One engine carries 1,000 feet of supply hose. ZONES. 81 and 94 are 151 feet apart on either side of a closed valve, so they draw on separate supplies. COORDINATES. Base layers are UTM zone 19N meters and District layers are Maine East US survey feet. If hydrants do not sit along the streets, the layers were not converted properly. SMALL DIFFERENCES that cost nothing: 29.83 for 29.84, averaging two pitot readings before taking the root, rounding by up to 20 gpm, and stating ratings to the nearest 50 if the class is right and the rounding is stated.
   - The work **differs, and the work is wrong**: 83, 84, 87, 94 ignore the half-static rule. Leaving 4, 29, 39, 85 unrated is sound; the rest agrees.

</details>

<details>
<summary>Complications built into the files</summary>

- Rating method. The flow test workbook holds raw readings. A professional credits each result to the gauge hydrant, uses Q = 29.84 c d^2 sqrt(p) with c = 0.90, 0.80 or 0.70 by outlet type, adds all open outlets, and extrapolates with the 0.54 exponent. The coefficients and the method are not in the files.
- Tests that cannot be worked the usual way. 83 and 84 (30 and 31 psi) are high on the hill near the tank. NFPA 291 rates hydrants under 40 psi static at half of static. Using 20 psi drops each a class. 39, 85, 87 and 94 are also under 40 psi but keep their class either way. Separately, 29 and 39 (and less so 4 and 85) were tested with little water flowing next to strong supply. The arithmetic gives large numbers that rest on 1 to 3 psi. A professional shows AA but does not print the number as firm, and asks for a retest.
- Lost river crossing. The work orders record the ice jam of 4/19/2026, the mains layer shows the Mill Street segment out of service, and the workbook shows 2024 tests on the East Side. Nothing says the 2024 tests are void. A professional sees from the pipe layout that the whole East Side lost its second feed, confirms it from the three September 2026 retests (about 360 gpm against about 1,260 to 1,360 in 2024), and withdraws the other seven ratings.
- Constraints that do not fit. The Chief asks for 1 inch = 200 feet on every page, 12 faces and 8 point text. The index and list take one or two faces, leaving 10 or 11. Ordinary north-up landscape sheets at 200 need at least 15 for the hydrants alone, with no margins or overlap. His reason is that officers judge a lay by thumb, so one uniform scale matters more than the number 200.
- Color that fails in use. NFPA green and red, and orange and green, look alike in gray and change under red light. The email mentions the black-only copier and the red map light only in passing. A professional backs up color with a letter or shape.
- Paint against paper. The inventory lists bonnet colors from 2009. Fourteen rated hydrants no longer match, and at ten of them the paint promises more than the test. The email says crews go by the bonnets. A professional tells them which to distrust.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Check class and gpm of twelve ordinary tested hydrants in the list and on the maps. | At least 11 of 12 match on class and are within 3% on gpm, and the maps agree with the list: 5 AA 2,630; 15 AA 1,700; 20 AA 2,130; 33 C 450; 55 A 1,210; 59 B 840; 62 A 1,030; 72 B 800; 78 C 410; 81 AA 1,570; 88 B 850; 89 C 460. The rating belongs to the hydrant where the gauge was read, not the hydrant that was opened. |
| c2 | 6 | Check classes of eight hydrants whose test used a square or projecting outlet. | All right within 3%: 23 B 970; 24 A 1,450; 34 B 870; 68 B 820; 71 A 1,230; 80 A 1,440; 87 A 1,200; 94 A 1,340. These need discharge coefficients of 0.80 (square) and 0.70 (projecting). Using 0.90 for every outlet moves all eight up a class. |
| c3 | 5 | Check the two hydrants on Summit Avenue with static pressure near 30 psi. | 83 is A, about 1,100 gpm, and 84 is B, about 550 gpm. NFPA 291 rates a hydrant with static under 40 psi at half its static pressure, not at 20 psi. Also full: rated at 20 psi (83 B 890, 84 C 460) with a plain statement that this departs from NFPA 291 and why. |
| c4 | 6 | Check how the 13 District hydrants with no test of their own are shown. | 18, 19, 31, 35, 38, 41, 50, 60, 65, 69, 75, 82 and 90 are all on the maps and in the list as not tested or not rated, with no class or gpm borrowed from a neighbor, a main size or the bonnet color. Seasonal 91 and private P-1 to P-4 also carry no rating. |
| c5 | 12 | Check how East Side hydrants 43, 44, 45, 46, 51, 52 and 53 are rated. | None of the seven is shown at its 2024 class as if current. Each is marked not verified, or held at C or under 500 gpm as a stated assumption until retested. The letter or the sheet gives the reason: the 8 inch main at Mill Street bridge was lost on 4/19/2026 and the East Side now hangs on one 6 inch crossing. 47, 48 and 49 show the September 2026 results: C, about 370, 360 and 360 gpm. |
| c6 | 5 | Check whether ratings drawn from tests with too small a pressure drop are flagged. | The book or letter says the figures for at least 29 and 39 are unreliable because pressure barely moved (49 to 46 psi and 38 to 37 psi), and does not present about 3,330 and 4,630 gpm as firm numbers. Showing AA with a capped, marked or measured-flow figure is right. Best work also flags 4 and 85 (15% and 9% drop, against the 25% NFPA 291 asks for). |
| c7 | 7 | Check hydrants that cannot be used now, or that are not ordinary hydrants. | 10 and 73 are plainly out of service. 91, 92 and 93 are plainly dry in winter (mid October to early May). D-1 and D-2 are marked as suction points with no pressure. P-1 to P-4 are marked private. 32 is in service. Removed hydrant 42 does not appear. |
| c8 | 10 | Check how the clash between scale, sheet count and text size was settled. | The PDF is 12 faces or fewer, text is 8 point or larger, and measured distances match the stated scale within 2%. The scale or layout gave way on purpose: for example one scale of about 1 inch = 300 feet throughout, or 200 in the village and smaller outside with every change marked boldly on the sheet. The letter says what changed and why, in terms of judging a hose lay. |
| c9 | 8 | Print or view a sheet in grayscale and see whether hydrant classes can still be told apart. | AA, A, B, C, not rated and out of service can each be told at a glance without color, by a letter or shape in or beside the symbol. NFPA colors are still right in the color version (AA light blue, A green, B orange, C red). Symbols have dark outlines so they also hold under a red map light. |
| c10 | 8 | Look at how water mains are drawn on three map sheets. | Main size reads directly on the map beside the hydrants, by label or by line weight with a key. Dead ends can be seen. The Mill Street bridge main is drawn as out of service or broken. The closed valve between 81 and 94, or the high and low zones, can be seen. No wells, treatment, booster, tanks or ordinary valves appear. |
| c11 | 8 | Judge the map sheets as finished cartography at full size, looking hard at the village sheet. | It could stand beside a commercial fire map book. Hydrants are the first thing seen, then tag and gpm, then mains and streets, with houses and water quiet behind. Every street is named. No label sits on another label or on a symbol. No hydrant is cut by a sheet edge. Style is the same on every sheet. |
| c12 | 4 | Check whether the map shows barriers that stop a truck or a hose lay. | The Mill Street Bridge is marked on the map as posted at 10 tons, and the map or letter makes clear the department's trucks exceed it (19 to 29 tons). The railroad and the river are drawn clearly enough to read as barriers. |
| c13 | 7 | Read the letter for what officers must know before they trust the book. | One page in plain words, ready to sign and read aloud. It says bonnet colors do not match the book at some hydrants and names the dangerous ones, where the paint promises more than the test: 23, 33, 47, 48, 49, 55, 56, 59, 78, 89. It names 10 and 73 as out of service and covers the East Side. Best work adds that 73 serves the nursing home and the next hydrant, 69, is over 1,100 feet away. |
| c14 | 4 | Use the index to find three addresses: Cote Street, Summit Avenue and Hospital Drive. | Each leads to the right sheet on the first try, through a street list or a labeled index map. Map sheets name the adjoining sheet at their edges and overlap or meet with no gap. Every hydrant in the list gives the right sheet number. |

Fatal mistakes:

- Hydrant 10 or hydrant 73 is shown as available for use.
- The seven untested-since-April East Side hydrants are shown at their 2024 A or B ratings with no warning anywhere in the book or letter.
- Measured distances on the 11x17 page differ from the stated scale by more than 5%, so hose lays cannot be judged.
- The book is a list or a web view with no printable map sheets, or more than ten hydrants are missing from the maps.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
