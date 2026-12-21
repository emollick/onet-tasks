# Build a 3D duct bank clearance model

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Geographic Information Systems Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 21740

> **O\*NET task:** Apply three-dimensional (3D) or four-dimensional (4D) technologies to geospatial data to allow for new or different analyses or applications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Model a hospital campus's buried utilities and a planned electric duct bank in 3D, then report where the new duct bank sits too close to existing lines. |
|:---|:---|
| Employer (invented) | Gravois Health, Tower Grove Campus, St. Louis, MO |
| To hand over | 3D DXF model, Excel clearance schedule and 11x17 PDF profile |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 24) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Rachel Garcia <rachel.garcia@gravoishealth.org>  
> **To:** Dylan Allen <dylan.allen@gravoishealth.org>  
> **Date:** Friday, July 17, 2026, 8:52 AM  
> **Subject:** FW: EDB-3 duct bank, 3D look before Thursday
>
> Good morning Dylan,
>
> This one has your name all over it. Joyce's note is below. The utility extract, buildings, bare-earth grid, Willie's structure survey, the test holes, Randy's alignment and our GIS-07 standard are all attached. Please follow GIS-07 for elevations, clearances and layers.
>
> If I could have it by end of day Wednesday, that gives Joyce the evening with it. Thank you, as always. You make these look easy.
>
> Rachel
>
> ---------- Forwarded message ----------  
> **From:** Joyce Santos <joyce.santos@gravoishealth.org>  
> **To:** Rachel Garcia <rachel.garcia@gravoishealth.org>  
> **Cc:** Randy Li, Lawrence Russell  
> **Date:** Thursday, July 16, 2026, 4:37 PM  
> **Subject:** EDB-3 duct bank, 3D look before Thursday
>
> Hi Rachel,
>
> I hope the new baby is letting you all sleep! Randy has the new duct bank from the Central Utility Plant to the North Tower at 60%, and the test holes are back. Before he goes further, could your team put it in the ground in 3D with everything that's already there? Our coordination meeting is Thursday, July 23.
>
> What would help us most:
>
> 1. A 3D model (DXF) of the existing utilities and structures in the extract, the new duct bank, the ground surface and the buildings. Randy will reference it straight into Civil 3D.
> 2. A clearance schedule (Excel) listing every line the duct bank crosses, by station, and anything running alongside within 5 ft. For each, please show the elevations, the clearance we have, the clearance we need, and whether it meets. For lines alongside, give the station range that falls short.
> 3. A profile along the duct bank (11x17 PDF), with the ground, the duct bank and each crossing drawn at its real size and depth. We'll have this one on the table.
>
> Please leave the design as Randy drew it. He'll make any changes himself once we've talked.
>
> Thank you so much, I know it's a busy month.
>
> Warmly,  
> Joyce
>
> Joyce Santos  
> Senior Project Manager, Utility Infrastructure  
> Gravois Health, Tower Grove Campus, St. Louis

Files that came with it ([all of them as text](inputs-as-text.md)):

- [EDB-3\_alignment\_profile\_60pct.xlsx](inputs/EDB-3_alignment_profile_60pct.xlsx) · Excel workbook, 7 KB
- [GIS-07\_3D\_utility\_standard.pdf](inputs/GIS-07_3D_utility_standard.pdf) · PDF, 7 KB
- [Meramec\_SUE\_test\_holes\_2026-06-25.csv](inputs/Meramec_SUE_test_holes_2026-06-25.csv) · CSV table, 1 KB
- [TGC\_bare\_earth\_2p5ft.asc](inputs/TGC_bare_earth_2p5ft.asc) · ASC file, 706 KB
- [TGC\_buildings.geojson](inputs/TGC_buildings.geojson) · map data, 3 KB
- [TGC\_structure\_survey\_2026-06.xlsx](inputs/TGC_structure_survey_2026-06.xlsx) · Excel workbook, 10 KB
- [TGC\_utility\_lines.geojson](inputs/TGC_utility_lines.geojson) · map data, 20 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [EDB-3\_3D\_utility\_model.dxf](output/EDB-3_3D_utility_model.dxf) · CAD drawing (DXF), 5.4 MB
- [EDB-3\_clearance\_schedule.xlsx](output/EDB-3_clearance_schedule.xlsx) · Excel workbook, 25 KB
- [EDB-3\_profile\_11x17.pdf](output/EDB-3_profile_11x17.pdf) · PDF, 33 KB

EDB-3\_3D\_utility\_model.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="EDB-3_3D_utility_model.dxf, page 1" width="420"></a>

EDB-3\_profile\_11x17.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="EDB-3_profile_11x17.pdf, page 1" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="EDB-3_profile_11x17.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Rachel,
>
> The 3D model, clearance schedule and profile for Joyce's July 23 meeting are ready. As drawn, the duct bank hits the chilled water return line and is too close to four other active lines. I left Randy's design unchanged.
>
> **What falls short**
>
> | Line | Station | Clearance we have | Clearance we need |
> |---|---|---|---|
> | Steam tunnel (TUN-501) | 1+65.01 | 18.6 in. | 24 in. |
> | 24 in. storm sewer (ST-211) | 2+82.44 | 8.7 in. | 12 in. |
> | Chilled water supply (CHS-402) | 3+54.86 | 1.1 in. | 12 in. |
> | Chilled water return (CHR-412) | 3+58.86 | Overlaps by 3.7 in. | 12 in. |
> | Gas main alongside (GM-702) | 5+90.83 to 7+16.43 | 25.9 in. at the tightest | 36 in. |
>
> - **Other active crossings:** the remaining 12 of 16 meet the standard.
> - **Abandoned water main:** WM-390 runs through the concrete at 2+02.00, so its removal needs to go on the drawings.
>
> **What to raise on Thursday**
> - **West Garage water service (WS-311, 1+00.00):** it meets by only 2.7 in., based on record depth with no test hole. The test holes found most lines deeper than record, by up to 1.3 ft. If this one is more than 0.22 ft deeper, it fails, so I suggest a test hole there.
> - **Steam tunnel:** its elevation comes from 1958 drawings on Plant Datum, which I converted per GIS-07. Nobody measured it in June.
> - **Vaults EMH-1 and EMH-9:** these sit at the two ends of the duct bank but aren't in the survey or the extract, so they aren't in the model.
>
> **For Randy**
> - **Not tested in Civil 3D:** I checked the model's crossing elevations against the schedule, but I had no copy of Civil 3D to open it in.
> - **Attaching it:** if Civil 3D won't attach the DXF directly, open it and save it as a DWG first.
> - **Units:** the file is in US survey feet. Attach it at 0,0 with a scale of exactly 1. If the units don't match, it will shift about 2 ft. The start of the duct bank should land at N 1011292.43, E 893486.74.
>
> Sheet 1 of the PDF is the one for the table. Its vertical scale is stretched 10 times so the depths can be read. I added sheet 2, which shows the problem spots in true proportion with a key plan.
>
> Files are in output/:
> - EDB-3_3D_utility_model.dxf
> - EDB-3_clearance_schedule.xlsx
> - EDB-3_profile_11x17.pdf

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

- **Nothing**. All three pieces are there, agree with each other and flag every conflict clearly. One small gas pipe is hard to see on the profile, but its label is right and it clears easily, so no decision changes.
- **Nothing** (counts). The model, schedule and drawing are complete, consistent and flag every conflict. One small gas pipe is hard to see on the drawing, but its label is correct and it has ample clearance, so no decision changes.
- **Nothing**. All three pieces are there, follow the house standard and flag every conflict clearly. One small gas pipe is hard to see on the drawing, but it has ample room and its label gives the right figures.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. On the printed profile, the small gas service GS-711 at station 6+21 is hidden inside the red band of gas main GM-702, so its pointer seems to mark the main. It needed an outline, contrasting color or note. Its labeled size and clearance are correct. *(layout or craft)*

The verdict: The model, schedule and profile are accurate and complete: all 17 crossings, the four that fall short and the gas main alongside check out against the source files. The only flaw is one small gas pipe that cannot be seen on the printed profile.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every crossing's clearance is correct and traceable, with the old tunnel datum converted, test holes applied and the true conflicts flagged plainly. | It finds every clearance failure correctly, handling the tunnel's different datum and the test-hole depths, and puts the failures first on every document. | Every crossing is correctly worked out from mixed sources, with shortfalls, conflict and gas main range stated plainly and traceable to live workings. |
| What holds it back | On the main profile sheet the small gas service at 6+21 disappears behind the red gas main band. | On the printed profile, the small gas service at 6+21 is lost inside the red band of the gas main. | On the stretched profile, the small gas service GS-711 disappears inside the gas main's red band, so its pointer seems to mark the main. |
| Why this grade | All three items are complete, correct and follow the house standard. It also adds true-scale views of each conflict and warns where a pass rests on unverified depth. The only slip is one hidden small pipe on a drawing. | All three requested items are complete and correct, and traps in the source data were caught. It also adds true-scale sections and warns which "meets" results are shaky. The only flaw is one small pipe that is hard to see. | All three requested items are delivered, correct and ready for the meeting. It catches the old-datum tunnel, test-hole depths and pipe overlap, and warns which passing result is shaky. The only flaw is one hidden small pipe. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All three requested files are complete. The crossing locations, depths and required clearances agree with the source files and the hospital's standard. The conflicts are clearly shown, and the uncertain depths are openly flagged.
- **Nothing** (counts). My independent recalculation matched the crossing stations, ground and duct bank elevations. The model, schedule and profile agree with each other and follow the standard. The untested Civil 3D import and unverified depths are openly flagged.
- **Nothing**. The model, schedule and profile are complete, agree with each other, and follow the survey, test holes and clearance standard. The conflicts are clearly shown, the design is untouched, and the uncertain depths are openly flagged for the meeting.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The model, schedule and profile agree with each other and the source files. They correctly show four crossings and one parallel gas main too close, plus an abandoned pipe inside the concrete. No mistakes were found, and the limits of the records are stated plainly.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every crossing is correctly worked from the right elevation source, with live formulas, and the five shortfalls are stated plainly by station. | Every crossing gets a correct, traceable clearance, with the old-datum steam tunnel, test holes and abandoned water main all handled properly. | Every crossing is correctly worked out from mixed sources, with the five shortfalls and the shaky water service "pass" clearly flagged for the meeting. |
| What holds it back | The 3D model was never opened in Civil 3D, so the engineer may need to convert it before he can attach it. | The 3D model was never opened in Civil 3D, so Randy may need a conversion step before he can reference it. | The table profile's tenfold vertical stretch turns small pipes into thin slivers, and the model was never opened in Civil 3D. |
| Why this grade | All three files are complete, follow the hospital's standard and agree with each other. They catch the real pipe conflict, handle the old height datum correctly, and warn which "passes" rest on unproven depths. Few professionals would deliver this much. | All three pieces are complete, agree with each other and follow the house standard. It finds the real conflicts, warns where a pass rests on unverified depth, and adds a true-scale sheet most people would not. | All three files are complete and follow the hospital's standard, and the old-datum and pipe-wall traps were handled correctly. True-scale sections, live formulas and honest warnings go beyond what most professionals would supply. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 17 crossings from inputs/ (stations, ground, utility and duct bank elevations, clearances): every figure matches the schedule, and 4 of 16 active crossings fail as stated
- Steam tunnel: Plant Datum +414.36 ft, 9 in. floor slab and 102 in. outside height applied correctly; 18.6 in. against 24 in. confirmed
- Test hole rules: surveyed tops used within 5 ft, and cover interpolated between TH-6 and TH-7 for GM-702; correct
- GM-702 alongside: within 5 ft from 5+44.8, short from 5+90.8 to 7+16.43, minimum 25.9 in.; confirmed. No other near-parallel line is within 5 ft (GM-701 is 6.7 ft away)
- Workbook formulas traced: no errors, and links to the workings sheet are right
- DXF: layers and colours match GIS-07; all 44 lines, 27 structures, 7 buildings, EDB-3 and 5 conflict markers are present as watertight meshes with IDs in extended data
- DXF: sampled tops and bottoms of every line are within about 0.1 ft of my values, and the test-holed crossings I sampled match exactly; terrain is within 0.04 ft of every grid point; file audit is clean
- PDF: 11x17 page size, stated scales, pipe sizes, depths and table values measured and correct on sheet 1; sheet 2 sections and key plan agree with the schedule
- Message and notes: test hole cover differences (-0.12 to +1.27 ft), WS-311 margin of 0.22 ft, the roughly 2 ft foot-unit shift and the duct bank start coordinate all check out

Inspector 2:

- Recomputed all 17 crossings from the alignment, profile, utility extract, inverts, test holes and ground grid: stations, elevations and clearances all match the schedule (16 active, 4 short, 1 abandoned).
- Checked GIS-07 rules: invert less wall plus outside diameter, Plant Datum + 414.36, 9 in. tunnel slabs, test hole tops within 5 ft, and 12/24/36 in. minimums: all applied correctly.
- Recomputed GM-702 alongside: within 5 ft from 5+44.77, short from 5+90.83 to 7+16.43, 25.9 in. minimum: matches. No other line within 30 degrees of parallel comes within 5 ft; GM-701 is 6.7 ft clear, as stated.
- Traced the workbook formulas and compared the schedule, workings, GM-702 sheet and notes: consistent.
- Sampled the DXF bodies of all 44 existing lines and EDB-3 against my own elevations: they match to within a few hundredths of a foot, at true coordinates and size. All 44 LINE\_IDs are present as extended data.
- Checked DXF layers and colors against GIS-07, units (US survey feet), closed meshes, structures, buildings and conflict markers: all correct.
- Compared the DXF ground surface with the grid at 400 points: largest difference 0.03 ft, inside the 0.04 ft claimed.
- Checked the PDF: 11x17 sheets, stated scales, ground and duct elevations in the band, crossing positions and sheet 2 sections: correct. GS-711 is drawn at its true small size and shows only faintly over the GM-702 band, but it is labeled.
- Checked the message's claims (test hole depth differences, WS-311 margin, missing EMH-1 and EMH-9, 2 ft unit shift, start coordinate): all true.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The 766.42 ft duct bank crosses 17 existing lines (16 active, 1 abandoned), from SS-101 at sta. 0+35 to ST-226 at sta. 7+33; one line, gas main GM-702, runs alongside within 5 ft.
   - The work **agrees**
2. Four active crossings miss the minimum: TUN-501, ST-211, CHS-402 and CHR-412. The other 12 meet it.
   - The work **agrees**
3. TUN-501 steam tunnel, sta. 1+65.0: floor is Plant Datum + 414.36; outside top about 504.85 ft, duct bank bottom 506.40 ft, clearance about 1.55 ft against 2.0 ft needed, short about 0.45 ft (5 in.).
   - The work **agrees**
4. ST-211 24 in. storm, sta. 2+82.4: surveyed inverts give an outside top of about 504.60 ft, duct bank bottom 505.32 ft, clearance about 0.72 ft against 1.0 ft, short about 0.28 ft (3 in.).
   - The work **agrees**
5. CHS-402 chilled water supply, sta. 3+54.9: test hole TH-1 top 505.67, jacket bottom 504.34, duct bank top 504.24, clearance about 0.10 ft against 1.0 ft. At record cover of 4.0 ft it would have passed at about 1.0 ft.
   - The work **agrees**
6. CHR-412 chilled water return, sta. 3+58.9: test hole TH-2 top 505.26, jacket bottom 503.93, duct bank top 504.24, so the two occupy the same space by about 0.31 ft; short about 1.31 ft.
   - The work **agrees**
7. GM-702 4 in. gas runs alongside on the north: the 36 in. horizontal minimum is not met from about sta. 5+91 to 7+16, where the main bends away (to 7+19 if the bend is included), about 125 to 128 ft. Least clearance is about 2.16 ft at sta. 7+16. It is within 5 ft from about sta. 5+45.
   - The work **agrees**
8. WM-390, abandoned 6 in. cast iron water, sta. 2+02.0: outside top 507.54, bottom 506.97, inside the duct bank envelope (508.56 to 506.06). No minimum applies; listed as Abandoned, in contact, for removal. Closest passing crossing is HPS-511, sta. 6+76.4, at about 2.21 ft against 2.0 ft.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
