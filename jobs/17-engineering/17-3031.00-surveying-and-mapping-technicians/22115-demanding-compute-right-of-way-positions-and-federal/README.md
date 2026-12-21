# Compute right-of-way positions and federal acreage

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Surveying and Mapping Technicians](../README.md) › demanding assignment for O\*NET task 22115

> **O\*NET task:** Calculate latitudes, longitudes, angles, areas, or other information for mapmaking, using survey field notes or reference tables.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn survey field notes, 1884 land records and title data into coordinates and acreages for a power line crossing federal land near San Diego. |
|:---|:---|
| Employer (invented) | Mesa Pacific Gas & Electric Company, Land Survey & Mapping, San Diego, CA |
| To hand over | Excel computation workbook, CSV point file and a memo of up to two pages |
| Time a person needs from scratch | **28 hours** (three estimates: 26, 28, 28) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Charlotte Ellis, PLS <cellis@mpgande.com>  
> **To:** Land Survey & Mapping, San Diego  
> **Date:** Monday, January 12, 2026, 7:52 AM  
> **Subject:** TL 6391 numbers for the BLM exhibit
>
> Morning!
>
> Hope you had a decent weekend. Mine was mostly a water heater, long story.
>
> I need you on TL 6391. The federal grant for that 69 kV line runs out in June, and Carmen Abernathy is putting in the renewal. BLM wants an Exhibit B map of the right of way across Sections 6 and 7, T16S R3E. Jesse Howard will draw it, but he needs the numbers first, and that's you.
>
> Darnell tied all the structures in December and Lars went around the section corners. Both field books are in the folder. Marilyn pulled the old government notes and plat, and a 1978 record of survey. Rachel Lynch's 1994 coordinates are in there too. Oh, and Lars walked the two access roads. Marilyn also did the title abstract, so you can tell which land is BLM's.
>
> What I need back:
>
> - An Excel workbook with the computations, laid out the way LSM-14 asks: corners, section breakdown, structures, centerline, crossings, acreage. The acreage by lot and quarter-quarter is what Carmen really cares about. Her email says what BLM asked for.
> - A CSV point file for Jesse.
> - A memo to me, two pages at most, Word or PDF. Carmen will get a copy, so put the acreage up front. Then tell me, corner by corner, what you held and why, since I'm the one who has to sign it. Where you could reasonably have gone another way, tell me what the other way does to the acreage. If there's something you want the crew to go back for, or something Carmen should know before she writes her letter, say so.
>
> Did I say the crew is booked all this week? They are, so work with what's in the books for now.
>
> I'm in Escondido all day Tuesday and hard to reach. Wednesday end of day would be great. Carmen's application goes in on the 30th and she wants a week with it.
>
> Thanks so much, I owe you a coffee.
>
> Charlotte
>
> Charlotte Ellis, PLS  
> Supervisor, Land Survey & Mapping  
> Mesa Pacific Gas & Electric Company

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Abernathy\_BLM\_Exhibit\_B.eml](inputs/Abernathy_BLM_Exhibit_B.eml) · email, 1 KB
- [FB3317\_structure\_ties.pdf](inputs/FB3317_structure_ties.pdf) · PDF, 61 KB
- [FB3318\_corner\_search.pdf](inputs/FB3318_corner_search.pdf) · PDF, 52 KB
- [GLO\_notes\_T16S\_R3E\_transcript.docx](inputs/GLO_notes_T16S_R3E_transcript.docx) · Word document, 39 KB
- [GLO\_plat\_T16S\_R3E\_secs6-7.pdf](inputs/GLO_plat_T16S_R3E_secs6-7.pdf) · PDF, 47 KB
- [JOB94-118\_coordinates.txt](inputs/JOB94-118_coordinates.txt) · text, 2 KB
- [LSM-14\_federal\_exhibit\_computations.docx](inputs/LSM-14_federal_exhibit_computations.docx) · Word document, 38 KB
- [RS\_8417\_1978.pdf](inputs/RS_8417_1978.pdf) · PDF, 38 KB · marked "simulated" for this repository
- [TL6391\_control\_and\_zone6\_table.xlsx](inputs/TL6391_control_and_zone6_table.xlsx) · Excel workbook, 8 KB
- [TL6391\_road\_CL.csv](inputs/TL6391_road_CL.csv) · CSV table, 2 KB
- [Title\_abstract\_T16S\_R3E.xlsx](inputs/Title_abstract_T16S_R3E.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [tl6391\_calc.py](output/tl6391_calc.py) · Python code, 23 KB
- [TL6391\_ExhibitB\_computations.xlsx](output/TL6391_ExhibitB_computations.xlsx) · Excel workbook, 352 KB
- [TL6391\_memo\_to\_Ellis.docx](output/TL6391_memo_to_Ellis.docx) · Word document, 40 KB
- [TL6391\_points.csv](output/TL6391_points.csv) · CSV table, 9 KB

TL6391\_memo\_to\_Ellis.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TL6391_memo_to_Ellis.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TL6391_memo_to_Ellis.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Charlotte,
>
> The TL 6391 workbook, the point file for Jesse and a two-page memo are done. I also attached the script behind the strip areas for your checker.
>
> **The right of way covers 16.90 acres of public land.** That is 15.65 acres of line and 1.26 acres of access road outside the line strip. Added by hand, those two print as 16.91; 16.90 is the correct total, and the exhibit should carry a footnote.
>
> **Please look hardest at three corners before you approve:**
>
> | Corner | What I held | If you go the other way |
> |---|---|---|
> | C-7 | The original stone Lars found, not the 1978 pipe | 15.77 acres with the pipe |
> | C-8 | Lost, set by double proportion. The stone Lars called good has the wrong notches and size, and it is loose. | 17.51 acres at the fence corner |
> | C-12 | Lost, set by single proportion, not the 1978 pipe | 17.74 acres with the pipe |
>
> I also restored C-5 from two bearing trees, though Lars called it not found. If you call it lost, the total is 16.65 acres.
>
> **Crew:** I'd like them to dig at the computed C-8 and C-12 positions before Carmen gets final numbers on the 23rd. Original evidence at either one would change the acreage.
>
> **For Carmen, before she writes her letter:**
> - **Section 5:** The line leaves Section 6 and runs about 1,027 ft through the W½ of Section 5, with STR 60 on it. The title abstract shows no easement to us there.
> - **SE¼NE¼ of Section 6 (2.23 acres):** It became public in 1996, but our perpetual 1969 easement is older. She should ask Lisa Price whether it belongs in the rent. Without it the total is 14.67 acres.
> - **Roads:** The abstract shows no road rights in the 1968 grant, or on the private land Road A crosses.
>
> **My assumptions:**
> - I left 0.63 acre of road out of the road column because it lies inside the 100 ft strip and would be counted twice.
> - I dated the memo today and put only the department on the "From" line. Add a name if you want one.
> - If you change a corner, the script has to be rerun, because the strip areas in the workbook do not update on their own.
>
> Files are in output/:
> - TL6391_memo_to_Ellis.docx
> - TL6391_ExhibitB_computations.xlsx
> - TL6391_points.csv
> - tl6391_calc.py

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The acreage reproduces from the script, the corner choices follow the old notes and are well argued, and everything requested is there. The loose sentence on crossings and the slip on the checking sketch change no figure or decision.
- **Nothing** (counts). Corner choices are sound and well argued, and rerunning the attached script gave the same acreages. The loosely worded sensitivity remark and the slightly wrong checking sketch change no figure, coordinate or decision.
- **Nothing**. The acreage reproduces from the attached script, the corner choices are sound and explained, and everything asked for is there. The loose sensitivity remark and slightly misdrawn checking sketch change no figure, coordinate or decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The memo says two boundary crossings slide 60 to 85 ft for each foot "a controlling corner" moves. That holds only if both end corners move together; one corner moving a foot shifts them roughly 24 to 52 ft. The workbook words it correctly. *(wording)*
2. On the workbook's checking sketch, the heavy east line of section 7 runs straight past corner C-5, about 26 ft off, when it should bend there. The computed acreage uses the correct bent line, so no figure is affected. *(layout or craft)*

The verdict: The work is sound: the corners, the 16.90 acres of public land and the effect of each alternative all check out, and the memo raises the right title and field questions. Only two harmless slips remain, one loose sentence and one misdrawn line on a checking sketch.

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
| What it does best | It overrules the field crew's wrong corner calls using the original survey evidence, and prices each alternative in acres. | It weighs the evidence at every corner correctly, overrules the crew's bad stone call, and shows what each alternative does to the acreage. | It weighs each corner on the original survey evidence, overrules the crew where the notes require, and prices every alternative in acres. |
| What holds it back | The memo is dense, and it overstates how far two boundary crossings would slide if a single corner moved. | Strip areas are pasted values from a script, so changing any corner means rerunning code, and the memo slightly overstates how far two crossings slide. | The memo is dense, and it overstates how far two boundary crossings would slide if a single corner moved. |
| Why this grade | The acreage is right, every corner choice is explained and priced, and title and road problems are flagged before the application. The two known slips change no figure. Most experienced technicians would miss at least one of these traps. | The acreage is right and traceable to the field books. The memo fits two pages, explains each corner, and warns about the line crossing into section 5 without an easement. Only harmless slips were found. | The acreage is sound and traceable, and the misleading corner evidence was handled correctly. It also warns of an easement gap and possible rent and road-rights issues many would miss. The two known slips change no figure. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared every FB 3317 angle, zenith and slope in the script with the field book by code: all match, and only the voided STR 53 W leg set is left out, correctly
- Ran tl6391\_calc.py on inputs/: it runs, and its structures, corners, crossings, acreages and all 11 alternatives match the workbook, memo and CSV
- Backsight closures are within 0.02 ft horizontal; double ties to STR 44, 46, 50 and 54 agree within 0.03 ft; pole radius is added only to the steel monopoles
- Checked latitude/longitude of STR 41 and STR 61 with pyproj (EPSG:2230): they agree with the workbook to better than 0.001 arc-second
- Corner evidence against the GLO notes, RS 8417, the 1994 sheet and FB 3318: C-7 stone held, C-8 stone rejected (4 and 3 notches, not 5 and 5), C-5 restored from T1 and T2, C-1 and C-15 from 1994 with the epoch shift. All supported
- Proportions for C-8, C-11 and C-12 and the lot and sixteenth splits use the correct record chains from the notes and plat
- Title status of every subdivision against the abstract, including the 1996 SE1/4NE1/4 acquisition, the 1926 water reserve and the 1969 easements: correct
- Acreage: whole strip is length x 100 ft = 29.11 ac and the parts add to it; public total 15.65 + 1.26 = 16.90 ac; the 0.63 ac road overlap is correctly left out; the rounding note is right
- Bearings, deflections, crossing distances and corner ties: correct sign of convergence, correct rounding, nearest corner used
- LSM-14 and brief: all six required sheets, headerless CSV with the required names, memo of two pages with acreage first. All present
- Moved single corners 1 ft sideways and recomputed X-3 and X-6: the slide is smaller than the memo says
- Looked at the memo pages, the main workbook page images and the sketch: one drawing slip found on the sketch

Inspector 2:

- Reran tl6391\_calc.py on inputs/: it runs clean and reproduces the workbook, CSV and memo figures (15.65 line + 1.26 roads, 16.90 total)
- Checked the FB 3317 angles, distances, heights, pole radii and leg midpoints: all carried correctly, the void STR 53 set left out, double ties agree within 0.03 ft, backsights within 0.02 ft
- 1994 to 2017.50 shift (+2.162 N, -2.238 E): nine common ties check within 0.08 ft; C-1 and C-15 carried correctly
- C-5 from the bearing trees: T1 and T2 answers are 1.0 ft apart and T3 misses by about 27 ft, as stated
- C-7 and C-8 evidence against the 1884 notes: stone 7B matches; the fence-corner stone has the wrong notches (4 and 3, not 5 and 5) and the wrong size, as stated
- C-8 double proportion, and C-11 and C-12 single proportion: record chains and results are right
- Section breakdown: lot-side proportions match the 1885 plat distances; section centers are at the quarter-line intersections
- Latitude and longitude of all corners, breakdown points, structures and crossings checked with pyproj: within 0.0005 second
- Line strip areas recomputed by a separate clipping routine from the CSV sideline points: every subdivision agrees within 0.0001 acre
- Road overlap with the 100 ft strip (0.63 acre) is correctly kept out of the road column; the road lengths and areas close
- Public and private status traced through the title abstract, including the 1924 relinquishment, the 1996 exchange and the 1969 easements: correct
- Bearings, deflections, crossing distances and nearest-corner ties checked: correct
- Alternative-corner acreages in the memo and message match the reruns; the section 5 crossing holds in every case
- Workbook recalculated in LibreOffice: no errors, no changed values; all the LSM-14 sheets are present
- CSV format against LSM-14: 129 unique points, five fields each, no header, each corner once
- Memo is two pages with acreage first and covers the corners, alternatives, crew return and items for Carmen; the pages read cleanly

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Datum: CCS83 Zone 6, epoch 2017.50, US survey feet. Combined factor 0.999864. True azimuth = grid azimuth minus about 0°15'. One chain = 66 ft, one link = 0.66 ft.
   - The work **agrees**
2. CORNERS (N, E). C-1 1866292.29, 6416571.77 (1994 position shifted). C-2 1866267.43, 6418999.33. C-3 1866247.67, 6421650.93. C-4 1868939.90, 6416579.58. C-5 1868859.42, 6421630.54 (bearing trees T1 and T2, mean; T1 alone gives 1868859.06, 6421630.89, also acceptable). C-6 1871592.41, 6416601.32. C-7 1871572.71, 6419012.96 (stone 7B). C-8 1871531.24, 6421662.44 (double proportion). C-9 1871540.12, 6424312.15. C-11 1874239.04, 6416605.48. C-12 1874203.08, 6421688.67. C-13 1876787.74, 6416609.48. C-14 1876769.82, 6419070.07. C-15 1876748.01, 6421713.65 (1994 position shifted). C-10 is not needed.<br>Latitude and longitude of C-8: 32°48'03.640", -116°42'20.200". C-15: 32°48'55.258", -116°42'19.867".
   - The work **agrees**
3. HOW C-8 IS FOUND. Latitude: 40.00/118.10 of the way from C-5 to C-15. Longitude: halfway from C-7 to C-9. With the pipe held at C-7, C-8 would move to E 6421680.44. With C-5 lost, C-8 would be N 1871561.0.
   - The work **agrees**
4. BREAKDOWN. CTR-6 1874221.80, 6419042.07. CTR-7 1868901.24, 6419006.10. South sixteenth line of Sec. 7: 1867584.33, 6419002.71 on the center line. South sixteenth line of Sec. 6: 1872897.26, 6419027.52 to 1872867.16, 6421675.56. North sixteenth line of Sec. 6: 1875552.01, 6419056.69 to 1875539.00, 6421701.78.
   - The work **agrees**
5. STRUCTURES (N, E, latitude, longitude)<br>41: 1865685.66, 6418068.87, 32°47'05.645", -116°43'01.992"<br>42: 1866204.13, 6418383.24, 32°47'10.789", -116°42'58.337"<br>43: 1866658.01, 6418657.96, 32°47'15.292", -116°42'55.143"<br>44: 1867181.43, 6418975.42, 32°47'20.485", -116°42'51.452"<br>45: 1867891.96, 6418985.65, 32°47'27.515", -116°42'51.369"<br>46: 1868513.68, 6418994.23, 32°47'33.667", -116°42'51.301"<br>47: 1869251.53, 6419005.04, 32°47'40.968", -116°42'51.213"<br>48: 1869886.86, 6419017.64, 32°47'47.254", -116°42'51.098"<br>49: 1870611.11, 6419023.97, 32°47'54.421", -116°42'51.062"<br>50: 1871280.65, 6419033.65, 32°48'01.046", -116°42'50.983"<br>51: 1871812.26, 6419311.76, 32°48'06.318", -116°42'47.753"<br>52: 1872277.70, 6419554.55, 32°48'10.933", -116°42'44.933"<br>53: 1872829.67, 6419843.49, 32°48'16.407", -116°42'41.576"<br>54: 1873325.64, 6420102.62, 32°48'21.326", -116°42'38.566"<br>55: 1873669.96, 6420644.80, 32°48'24.756", -116°42'32.232"<br>56: 1873970.86, 6421119.46, 32°48'27.754", -116°42'26.686"<br>57: 1874318.54, 6421666.84, 32°48'31.218", -116°42'20.291"<br>58: 1875012.57, 6421685.10, 32°48'38.086", -116°42'20.112"<br>59: 1875619.86, 6421700.69, 32°48'44.095", -116°42'19.961"<br>60: 1876340.57, 6421719.92, 32°48'51.227", -116°42'19.772"<br>61: 1876987.89, 6421736.72, 32°48'57.632", -116°42'19.609"
   - The work **agrees**
6. CENTERLINE (true bearing, surface length). 41-44 N 30°58' E, 1749.3. 44-50 N 0°34' E, 4100.2. 50-54 N 27°21' E, 2307.8. 54-57 N 57°21' E, 1853.0. 57-61 N 1°15' E, 2670.6. Deflections: 44 30°24' L; 50 26°47' R; 54 30°00' R; 57 56°06' L.
   - The work **agrees**
7. CROSSINGS. (1) Enters Sec. 7 public land 687.3 ft past STR-41 at 1866273.31, 6418425.03; C-2 bears S 89°40' E, 574.4 ft. (2) Leaves the SE1/4SW1/4 403.3 ft past STR-44 at 1867584.62, 6418981.14; C-2 bears S 1°03' E, 1317.5 ft. (3) Enters the NE1/4 of Sec. 7 about 2257 ft past STR-44 at 1869438.2, 6419007.5; C-7 bears N 0°06' W, 2134.8 ft. (4) Leaves the NW1/4SE1/4 of Sec. 6 302.3 ft past STR-54 at 1873487.64, 6420357.83; C-12 bears N 61°29' E, 1511.2 ft. (5) Enters the SE1/4NE1/4 1640.2 ft past STR-54 at 1874204.50, 6421487.19; C-12 bears S 89°51' E, 201.5 ft. (6) Leaves Lot 1 into Sec. 5 1404.2 ft past STR-57 at 1875722.08, 6421703.58; C-15 bears N 0°19' E, 1026.1 ft. Ties may run the other way, from the corner to the crossing, with the bearing reversed.
   - The work **agrees**
8. ACREAGE, PUBLIC (strip / road outside strip). Sec. 6: SW1/4SE1/4 3.41 / 0.45; NW1/4SE1/4 1.83 / 0.12; SE1/4NE1/4 2.23 / 0; Lot 1 1.20 / 0. Sec. 7: SE1/4SW1/4 3.10 / 0; SW1/4NE1/4 1.58 / 0.29; SE1/4NE1/4 0 / 0.39; NW1/4NE1/4 2.29 / 0. Totals 15.65 + 1.26 = 16.90.<br>ACREAGE, PRIVATE (strip / road). Sec. 6: NE1/4SE1/4 3.07. Sec. 7: NE1/4SW1/4 1.93; SW1/4SE1/4 0.26; NW1/4SE1/4 1.09 / 0.18; NE1/4SE1/4 0 / 0.09; SE1/4NW1/4 1.49; NE1/4NW1/4 0.86. All strip: Sec. 6 11.74, Sec. 7 12.60.
   - The work **agrees**
9. IF A CALL GOES THE OTHER WAY (public strip / road / total; right answer 15.65 / 1.26 / 16.90). Pipe at C-7: 14.51 / 1.26 / 15.77. C-5 lost: 15.58 / 1.07 / 16.65. Loose stone at C-8, with C-12 proportioned from it: 16.25 / 1.26 / 17.51. Pipe at C-12 only: 16.49 / 1.26 / 17.74. Stone at C-8 and pipe at C-12: 16.50 / 1.26 / 17.76. All the crew's calls with pipe 7A: 15.11 / 1.26 / 16.37, where the errors partly cancel, so a total near 16.90 does not prove the work is right. C-15 not shifted: 15.75 / 1.26 / 17.01. Lot line at the midpoint: total unchanged, but SE1/4NE1/4 2.15 and Lot 1 1.27. Stock-raising land counted as public: 20.07 / 1.53 / 21.59. SE1/4NE1/4 of Sec. 6 left out: 13.41 / 1.26 / 14.67. NE1/4 of Sec. 7 left out: 11.78 / 0.58 / 12.35. Road overlap not removed: road 1.88, total 17.53.
   - The work **agrees**
10. ACCEPTABLE ALTERNATIVES. Leaving the SE1/4NE1/4 of Sec. 6 out of the recommended grant total is fine if the parcel is shown as public and its acreage is listed separately with the easement as the reason. Any method of area computation is fine. Also worth credit in discussion, but not required: Road A crosses about 0.27 acre of private land in the SE1/4 of Sec. 7, where the abstract shows only a pole line easement; Lot 1 of Sec. 6 carries a 1926 water reserve withdrawal.
   - The work **agrees**
11. KNOWLEDGE RELIED ON. An original, undisturbed government corner controls over a later monument. A corner is lost only when neither the monument nor its accessories, such as bearing trees, can fix it. Lost corners common to four interior sections are restored by double proportion and quarter corners by single proportion, from the nearest good corners. A section's center is where the lines between opposite quarter corners cross. Short or long lots are laid out in proportion to the plat distances. These come from the BLM Manual of Surveying Instructions. Patents under the Stock-Raising Homestead Act of 1916 passed the surface and kept the minerals.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Two monuments at C-7 (field book 3318 p. 3). A tagged pipe sits on the fence, is on a filed 1978 record and was accepted in 1994. The original stone is 43.6 ft away and was uncovered after the 2003 fire. A professional compares the stone with the 1884 notes and holds it, even though it fits the record distances less well. The line runs beside the section's center line, so the choice moves 1.14 acres.
- C-5 is called 'not found' by the crew, but two of three trees they tied are the 1884 bearing trees (GLO notes p. 62). A professional puts the corner back from the trees, tests which second tree is the right one, and so does not treat the corner as lost. C-5 then controls C-8.
- The stone the crew calls good at C-8 carries 4 and 3 notches where the 1884 notes call for 5 and 5. It was lying loose, and neither the 1978 nor the 1994 surveyor saw it. The corner is lost and needs double proportion, which in turn moves C-12, the section center and every line in the east half of Section 6.
- C-15 was destroyed in 2007 and survives only as a 1994 coordinate on the 1991.35 epoch. San Diego has moved about 3.1 ft northwest since. The shift has to be worked out from points in both lists, leaving out C-1, whose stone was disturbed.
- The quarter corners and sixteenth lines in the north half of Section 6 are not at midpoints. The 1884 survey put the shortage in the last half mile, so the plat's 20.00 and 18.10 chain figures must be prorated. The 1978 pipe at C-12 was set at a midpoint.
- Title and acreage. Stock-raising patents look federal because minerals were reserved, the desert entry looks private but was relinquished, and one parcel came back in 1996 subject to the company's own easement. The patrol road inside the strip would be counted twice if the two columns were simply added.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | At corner C-7, is the original stone (7B) held instead of the 1978 iron pipe (7A)? | The Corners sheet and CSV put C-7 at N 1,871,572.71, E 6,419,012.96 (within 0.1 ft), and the memo gives the reason: the stone matches the 1884 notes (17x9x6 in., 1/4 on the north face, 12 in. in the ground with 5 in. showing, loose rock on the north side) and is undisturbed, so it is the original corner. The 1978 pipe was set by proportion when the stone could not be found. Saying the pipe fits the record distances better, or that Lynch accepted it, does not change this. |
| c2 | 10 | Is corner C-5 recovered from the 1884 bearing trees, not treated as lost? | C-5 is at about N 1,868,859.4, E 6,421,630.5 (within 2 ft). It comes from tree T1 (N 41° E, 63 links = 41.58 ft) and tree T2 (S 27° W, 118 links = 77.88 ft), and T3 is left out. The work shows why T2 and not T3: T1 and T2 give positions about 1 ft apart, or the measured T1-T2 distance (118.4 ft) matches the notes (118.7 ft) while T1-T3 (124.6 ft) does not. |
| c3 | 11 | Is C-8 treated as a lost corner and restored by double proportion, with the loose stone rejected? | The loose stone at the fence corner is rejected. Its 4 and 3 notches do not match the 5 and 5 in the 1884 notes, and it was not there in 1978 or 1994. C-8 is computed by double proportion: north-south between C-5 and C-15 (40.00 to 78.10 chains), and east-west between C-7 and C-9 (40.00 to 40.00). Result N 1,871,531.2, E 6,421,662.4 (within 2 ft). If C-5, C-7 or C-15 was got wrong earlier, accept the result that follows from the worker's own values. |
| c4 | 10 | Are the 1994 positions for C-15 and C-1 moved to the 2017.50 epoch before use? | The shift is derived from points tied in both 1994 and 2025: about +2.17 ft north and -2.23 ft east. C-1 is left out of the average because it does not agree. C-15 = N 1,876,748.01, E 6,421,713.65 (within 0.2 ft). C-1 is held at its shifted 1994 position, N 1,866,292.29, E 6,416,571.77 (within 0.3 ft), because the stone was knocked over by grading in 2025. |
| c5 | 7 | Are C-12 and C-11 restored by single proportion using the unequal record distances? | C-12 = N 1,874,203.1, E 6,421,688.7, which is 40.00/78.10 of the way from C-8 to C-15, and the 1978 pipe is rejected because it was set at the midpoint from a fence post. C-11 = N 1,874,239.0, E 6,416,605.5, which is 40.00/78.52 of the way from C-6 to C-13. Allow 2 ft, or accept values that follow correctly from the worker's own C-8. |
| c6 | 7 | Are section centers found by intersection, and the north lot line of Section 6 placed by record proportion? | CTR-6 = N 1,874,221.8, E 6,419,042.1 and CTR-7 = N 1,868,901.2, E 6,419,006.1 (within 2 ft), each where the lines joining opposite quarter corners cross. The line between the SE1/4NE1/4 and Lot 1 of Section 6 meets the east line at 20.00/38.10 of the way from C-12 to C-15: N 1,875,539.0, E 6,421,701.8 (within 2 ft). Accept values that follow correctly from the worker's own corners. |
| c7 | 10 | Is each lot or quarter-quarter correctly sorted into public or private surface? | Public, with right of way on it: Sec. 6 SW1/4SE1/4, NW1/4SE1/4, SE1/4NE1/4, Lot 1; Sec. 7 SE1/4SW1/4, SW1/4NE1/4, NW1/4NE1/4, SE1/4NE1/4 (road only). Private: Sec. 6 NE1/4SE1/4; Sec. 7 NE1/4SW1/4, E1/2NW1/4 and all of the SE1/4. The three hard ones are all right: stock-raising patents that reserve minerals still left the surface private; the 1917 desert entry on the NE1/4 of Sec. 7 was given up, so that land is still public; SE1/4NE1/4 of Sec. 6 came back to the US in 1996. |
| c8 | 9 | Is the public-land acreage of the 100 ft strip right, subdivision by subdivision? | Sec. 6: SW1/4SE1/4 3.41, NW1/4SE1/4 1.83, SE1/4NE1/4 2.23, Lot 1 1.20. Sec. 7: SE1/4SW1/4 3.10, SW1/4NE1/4 1.58, NW1/4NE1/4 2.29. Total 15.65 (15.64 if rounded rows are added). Every row within 0.03 acre and the total within 0.06. Judge the figures themselves, with no allowance for earlier errors. |
| c9 | 5 | Is the road acreage counted only where the roads lie outside the 100 ft strip? | Public road acreage is about 1.26 acres (1.23 to 1.29): Sec. 6 SW1/4SE1/4 0.45, NW1/4SE1/4 0.12; Sec. 7 SW1/4NE1/4 0.29, SE1/4NE1/4 0.39. Either the overlap is taken out of the road column, or the full road area of 1.88 acres is shown with about 0.63 acre clearly subtracted before the grant total of 16.90. |
| c10 | 5 | Does the memo flag the company's own 1969 easement on the SE1/4NE1/4 of Section 6? | The memo tells Charlotte or Carmen that the US took this parcel in 1996 subject to the company's perpetual 1969 pole line easement (O.R. 1969-110482), so it may not need to be in the grant or carry rent. It gives the acreage at stake (2.23 acres; total 14.67 without it) and leaves the decision to Land Rights. |
| c11 | 5 | Are structure centers and centerline angles computed correctly from the field book? | Structures are within 0.15 ft of the answer list, including STR-47 (N 1,869,251.53, E 6,419,005.04, which needs the pole radius of 1.55 ft added) and STR-53 (N 1,872,829.67, E 6,419,843.49, midpoint of the two poles, void shot ignored). Deflections, within 1 minute: STR-44 30°24' left, STR-50 26°47' right, STR-54 30°00' right, STR-57 56°06' left. STR-48, 3.8 ft off line, does not bend the centerline. |
| c12 | 3 | Are all six public-land crossings listed with true-bearing ties? | Six crossings, with ties matching the answer list within 2 ft and 3 minutes. The crossing into the NE1/4 of Section 7 is nearly parallel to the line, so allow 100 ft along the centerline there. Bearings are true, meaning about 0°15' less in azimuth than state plane grid; for example, the first long course is N 0°34' E, not N 0°49' E. |
| c13 | 4 | Does the memo say what holding the 1978 pipe at C-7 would do to the acreage? | The memo gives the change if the pipe is held: about 1.14 acres less public land in the strip (14.51 against 15.65, or 15.77 against 16.90 with roads), within 0.1 acre. It also gives an acreage figure for at least one other disputed corner (C-5, C-8 or C-12). |
| c14 | 4 | Does the memo recommend sensible follow-up on the corners before the exhibit is final? | It names at least two specific actions, such as: dig for the stone at the computed C-5 under the road berm; search at the computed C-8 or C-12; file corner records with the county for corners found or restored (California requires this); have BLM's cadastral survey staff review the restored federal corners. |

Fatal mistakes:

- The crew's calls are used as they stand for the disputed corners (pipe at C-7, loose stone at C-8, pipe at C-12) with no question raised, so the surveyor would sign wrong section lines.
- No public-land acreage by lot and quarter-quarter is given, so there is nothing to put on the BLM exhibit.
- Coordinates are unusable to a drafter: wrong zone or units, or northing and easting swapped without a label.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
