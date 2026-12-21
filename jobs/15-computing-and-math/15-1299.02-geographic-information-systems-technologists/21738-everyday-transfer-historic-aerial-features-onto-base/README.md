# Transfer historic aerial features onto base map

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Geographic Information Systems Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 21738

> **O\*NET task:** Transfer or rescale information from original photographs onto maps or other photographs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Transfer 18 outlined gasworks features from two marked-up historic aerial photographs onto the current site base map and plot the finished 1 inch = 50 feet sheet. |
|:---|:---|
| Employer (invented) | Boroughs Union Gas Company, Environmental Operations, New York, NY |
| To hand over | DXF drawing and full-size (22 x 34 in.) PDF plot |
| Time a person needs from scratch | **8 hours** (three estimates: 7.5, 8, 8) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kayla Ross <kross@boroughsuniongas.com>  
> **To:** Ryan Garza <rgarza@boroughsuniongas.com>  
> **Cc:** Luis Freeman <lfreeman@boroughsuniongas.com>  
> **Date:** Tuesday, July 14, 2026, 9:12 AM  
> **Subject:** Coffey Basin: 1951 and 1966 photo features onto the base map
>
> Good morning Ryan,
>
> I hope you had a good weekend. The Pell Landing sheet you turned around last month went over really well, so I'm happy to be sending you the next one.
>
> Luis has finished marking up the two old aerials for the Coffey Basin gas works. The old holders, tanks, buildings and so on are outlined in red on the scans, 11 on the 1951 print and 7 on the 1966. Could you please transfer all 18 onto our current site base map at 1" = 50'? Danielle Delgado is laying out soil borings from this sheet on Friday, so she needs to see where each old structure sits relative to what's out there today.
>
> I've attached:
>
> - the two marked-up scans
> - Luis's feature key, with a photo log on the second tab
> - the surveyor's coordinates for the control points circled in blue on the prints
> - the base map, as a DXF with our sheet layout in it and a PDF plot so you can see it
> - GIS-14, our standard for these drawings
>
> Please send me back the finished drawing as a DXF, plus a full-size PDF plot of the sheet. Both years go on the one sheet.
>
> For the title block:
>
> - Title: Historic Structures from 1951 and 1966 Aerial Photographs
> - Drawing no.: 0417-HIS-01
> - Rev: 0
> - Sheet: 1 of 1
>
> You're the drafter and I'll check it.
>
> End of day Thursday would be wonderful. That gives me time to look it over before Danielle's meeting. Thank you so much, Ryan. I really appreciate the care you put into these.
>
> Warmly,  
> Kayla

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BUG-0417-BASE.dxf](inputs/BUG-0417-BASE.dxf) · CAD drawing (DXF), 106 KB
- [BUG-0417-BASE.pdf](inputs/BUG-0417-BASE.pdf) · PDF, 219 KB
- [BUG\_CoffeyBasin\_1951-04-12\_R14-87\_marked.jpg](inputs/BUG_CoffeyBasin_1951-04-12_R14-87_marked.jpg) · picture, 735 KB
- [BUG\_CoffeyBasin\_1966-04-21\_TB66-3-112\_marked.jpg](inputs/BUG_CoffeyBasin_1966-04-21_TB66-3-112_marked.jpg) · picture, 638 KB
- [GIS-14\_Historic\_Photo\_Transfer.pdf](inputs/GIS-14_Historic_Photo_Transfer.pdf) · PDF, 4 KB
- [MGP-0417\_feature\_key.xlsx](inputs/MGP-0417_feature_key.xlsx) · Excel workbook, 8 KB
- [photo\_control\_2026-06.csv](inputs/photo_control_2026-06.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [0417-HIS-01.dxf](output/0417-HIS-01.dxf) · CAD drawing (DXF), 140 KB
- [0417-HIS-01.pdf](output/0417-HIS-01.pdf) · PDF, 716 KB

0417-HIS-01.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="0417-HIS-01.dxf, page 1" width="420"></a>

0417-HIS-01.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="0417-HIS-01.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Good morning Kayla,
>
> The Coffey Basin sheet is ready for your check. All 18 features are on it: 11 from 1951 in red and 7 from 1966 in blue, labeled from Luis's key. It's on our 22 x 34 layout at 1" = 50'.
>
> **How well the prints fit**
>
> | Print | Fit | Points used | RMS | Largest miss |
> |---|---|---|---|---|
> | 1951 | Projective | CP-1 to CP-6, CP-8 | 0.17 ft | 0.34 ft |
> | 1966 | Projective | CP-1 to CP-6, CP-8, CP-9 | 0.19 ft | 0.39 ft |
>
> - **Control left out:** I left CP-7 out of both fits because the surveyor lists it as check only. The old bulkhead corner plots about 5 ft inboard of today's steel sheeting on both prints, which matches his remark.
> - **Cross-check:** The 1951 positions for A1, A6 and A7 land on the same ring and tanks in the 1966 photo.
> - **Recorded sizes:** Every feature with a recorded size came out within 1 ft of it, so there are no size exceptions to note.
>
> **For Danielle**
> - A2 falls almost entirely under the present Service Center, and A1 is partly under its west end. A6 is under the regulator station.
> - A2, A6 and A7 were still standing in 1966. They are drawn once, from the 1951 print.
> - Locations are good to plus or minus 5 ft and need field verification. That statement is Note 1 on the sheet.
>
> **For your check**
> - I dated the sheet 7/14/2026. Please change it if you want the issue date. Checked By is blank for you.
> - The A2 and A6 outlines run through two gray base labels, "1-STY STEEL FRAME (1984)" and "REG. STA." I left those alone because GIS-14 says not to change the base layers.
> - The drawing file passed an error check and the base linework is unchanged, but I haven't opened it in AutoCAD. Please take a quick look at the layout tab there before it goes to Danielle.
>
> Files are in output/:
> - 0417-HIS-01.dxf
> - 0417-HIS-01.pdf
>
> Ryan

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 18 old structures are drawn and labelled. My independent check of the photo positions put them within a foot or two, well inside the stated five-foot tolerance. The title block, notes, legend and both files are complete.
- **Nothing** (counts). All 18 old structures are on the map, labeled and in the right places when re-measured from the photos. The sheet follows the company's drawing standard, and the required notes and title details are filled in.
- **Nothing**. All 18 old structures are on the sheet, labeled, and in the right places when I re-fitted both photos independently. Layers, notes, legend and title block follow the company standard, so it can go to the checker.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 18 old structures sit where they were traced on the two photographs, correctly placed against today's site. Labels, legend, notes and title block are complete, and the base map is untouched. No mistakes were found; it is ready for the checker.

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
| What it does best | All 18 old structures land where they were traced, each photo fitted separately to within about 0.2 ft, with the misleading control point left out. | All 18 old structures land within a foot or two of where an independent fit of the photos puts them. | All 18 old structures land within a foot or two of where an independent fit of the marked-up photos puts them. |
| What holds it back | Small drafting niggles only: the Oil Tank No. 3 leader crosses the dike line, and some historic lines run over base map text. | A few base-map labels, such as the service center and regulator station, are crossed by the historic outlines. | Dike, slip and drum yard lines look slightly wobbly because they follow the hand trace, and a few labels sit close to linework. |
| Why this grade | My own rough refit put the features checked within about a foot or so of where they are drawn. Layers, labels, notes and title block follow the company standard, so the boring planner could use the sheet as is. | Every old structure is placed correctly, labeled and drawn to the company standard. The misleading control point was left out and explained. The borings planner could use the sheet as it stands, with only trivial cosmetic flaws. | Every structure is correctly placed, labeled and layered to the company standard. The misleading control point was left out and explained, and the notes are complete. The checker could pass it to the boring planner almost untouched. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 18 old structures are on the sheet, and my own check of the photo fit put them within a few feet. Layers, labels, notes, title block and full-size plot follow the company standard. Small label overlaps are harmless.
- **Nothing** (counts). All 18 old structures are drawn and labeled. A separate check of the positions agreed within a couple of feet, well inside the stated 5. Scale, notes, legend and title block follow the company standard.
- **Nothing**. All 18 old structures are on the sheet, and a separate check put them in the right places. Labels, notes, legend and title block follow the company standard, and the base map is unchanged. It is ready for Kayla's normal check.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 18 old structures sit where they were traced, checked against both photographs and the survey points, and the sheet follows the company's drawing standard. Nothing was found wrong, and it can be used to lay out the borings within its stated 5-foot accuracy.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | All 18 old structures sit in the right place on today's map, at ground line, with very tight fits and the check-only control point left out. | All 18 old structures sit where they were traced at ground level, with tight fits and the misleading control point correctly left out. | All 18 old structures land where they were traced at ground level, with tight, documented fits that correctly leave out the misleading control point. |
| What holds it back | A few outlines run through gray base labels, and the drawing was never opened in AutoCAD before being sent. | Two historic outlines run through gray base labels, and the drawing was never opened in AutoCAD before delivery. | Two historic outlines cross gray base labels, and the drawing file was never opened in AutoCAD before delivery. |
| Why this grade | Every feature is placed accurately, labeled and drawn to the company standard, with complete notes. The message tells the checker what to look at and warns which old tanks lie under present buildings. It is ready to use. | My own check of the photo fits put the features within a couple of feet of where they are drawn. The sheet follows the company standard closely, reads clearly, and the message flags what the checker and boring planner need. | My own rough refit of both photos put the features I checked within a few feet of the drawing. It follows the company standard closely, and the message flags what the checker and boring planner need to know. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Refitted both prints from the pinpricks with my own projective fit: RMS 0.18 ft (1951) and 0.19 ft (1966). The sheet says 0.17 and 0.19, within reading error.
- CP-7 plots 5.2 ft and 4.8 ft inboard of the surveyed point on the two prints, so leaving it out and the note about it are right.
- Projected every drawn feature back onto the scans: all 18 lie on the red traces, mean 0.15 to 0.19 ft off and worst 0.55 ft. The B3 closing line is untraced by design and runs straight across as the key asks.
- Features follow the ground-line traces, not the leaning roofs, and the south-up 1966 print is oriented correctly.
- Recorded sizes: A1 90.0, A2 160.4, A3 70.3 x 140.3, A4 44.8 x 95.5, A5 23.9, A6 50.3, A7 49.6, A11 about 76 wide, B1 54.6 x 109.9, B2 30.4 x 39.7, B5 59.5 ft. All are within about 1 ft of record, as claimed.
- Cross-check claim: the A1 ring and the two standing oil tanks on the 1966 print transfer to the A1, A6 and A7 positions.
- Layers: names, colors, linetypes and lineweights match GIS-14. Tanks are true circles, closed features are closed, A9 and A11 are open, and linetype generation is on so dashes will show.
- Base entities in model space and the layout are unchanged from the base DXF, and the file audit gave 0 errors.
- Labels: all 18 match the key in number and name, plot at 0.11 in. and are readable. The two gray base labels that are crossed are disclosed in the message.
- PDF is 34 x 22 in. and measures 1 in. = 50 ft (A1 plots at 90.0 ft). Historic lines plot at 0.50 mm.
- Title block, legend and notes: title, number, rev, sheet, photo data, fit data and the required GIS-14 statement are all present and correct, with Checked By left blank.
- Message statements on A1, A2 and A6 against the Service Center and regulator station agree with the base coordinates.

Inspector 2:

- Fitted both prints independently from the pinpricks with CP-7 left out (projective): RMS 0.19 ft for 1951 and 0.17 ft for 1966, largest miss 0.30 ft and 0.41 ft. This agrees with the stated 0.17/0.34 and 0.19/0.39 within digitizing noise and is well inside the GIS-14 limits.
- CP-7 check: the photo corner plots about 5 ft inboard of the surveyed corner on both prints, as the note and message say.
- Transferred the red grease-pencil pixels to State Plane and overlaid the DXF: all 18 features lie within about 0.5 ft of the trace. The only part off the trace is the B3 closing line at the bulkhead, which the key asks for.
- Sizes measured in the DXF for A1 to A7, B1, B2 and B5 are all within 1 ft of record, and A11 scales about 75 ft wide. The message and Note 11 hold.
- Geometry rules: tanks are true circles, structures are four-corner closed rectangles, areas and the dike are closed, A9 is open, and A11 is open at the mouth.
- Layers: all ten HIST layers match GIS-14 for color, linetype and lineweight, and features are on the right layers, drawn ByLayer.
- Base comparison: all 229 base model-space entities are unchanged, and nothing was removed from the layout.
- Labels: all 18 match the key, plot at 0.11 in., and do not touch each other or the historic linework. The two gray base labels crossed by outlines are disclosed in the message.
- 1951 to 1966 cross-check: A1 falls on the ring visible in 1966, and A6 and A7 fall on the tank bases.
- Overlap with present buildings: A2 is about 99.9% inside the Service Center, A1 about half inside it, and A6 sits at the regulator station, as stated.
- Sheet: the PDF is 34 x 22 in., the viewport is 1 in. = 50 ft, the legend shows every symbol by year, the required notes and disclaimer are present, and the title block matches the request with Checked By blank.
- Photo dates, flyers and roll/exposure in the notes match the photo log and print margins.
- The DXF opens and audits with no errors in ezdxf. It was not tested in AutoCAD, which the message also discloses.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Control fit: each print fitted separately to photo\_control\_2026-06.csv, with CP-7 left out of both (surveyor lists it as check only; the 1978 sheeting moved the corner about 5 ft). That leaves 7 points for 1951 (CP-9 not on that print) and 8 for 1966. RMS is about 0.2 to 0.8 ft for 1951 and 0.2 to 0.6 ft for 1966 with a projective or affine fit, inside the 2.0 ft limit. A plain scale-and-rotate fit gives about 2.1 ft on 1951 and fails.
   - The work **agrees**
2. True print scales are about 1 in. = 146 ft (1951) and 1 in. = 125 ft (1966), not the nominal 150 and 120; the top of the 1966 print is roughly south. Using nominal scales misplaces features.
   - The work **agrees**
3. All 18 features appear, A1 to A11 on HIST-1951 layers and B1 to B7 on HIST-1966 layers, by class: TANK A1 A2 A5 A6 A7 B5; STRUCT A3 A4 A10 B1 B2; AREA A8 B3 B4 B6; LINE A9 A11 B7.
   - The work **agrees**
4. Tank and holder centres (E, N, NAD 83 Long Island ftUS, within about 2 ft) and diameters: A1 984667, 186785, 90 ft; A2 984860, 186776, 160 ft; A5 984975, 186646, 24 ft; A6 985031, 186785, 50 ft; A7 985100, 186795, 50 ft; B5 985169, 186805, 60 ft. Centres follow the red ground-line trace, not the roof, which leans up to about 31 ft (A2 roof) or 50 ft (top of its guide frame) away on 1951.
   - The work **agrees**
5. Structure centres and sizes (within about 2 ft): A3 984715, 186589, 70 x 140 ft; A4 984879, 186630, 45 x 95 ft; A10 984890, 186575, about 12 x 22 ft; B1 984720, 186587, 55 x 110 ft; B2 984819, 186602, 30 x 40 ft. No transferred size differs from the record by more than 5 ft, so no discrepancy note is needed.
   - The work **agrees**
6. A11 slip is three-sided and open to the basin, 75 ft wide and 170 ft deep, corners near (985167, 186466), (985143, 186634), (985217, 186645), (985241, 186476). It lies inside the B3 fill outline (about 24,200 sq ft once closed across the bulkhead ends). Both stop about 4 to 6 ft short of the present 1978 sheet pile line and should not be snapped to it.
   - The work **agrees**
7. Relation to the site today: holder A2 falls entirely under the present Service Center and about half of A1 does; oil tank A6 lies wholly inside the regulator station fence and A7 just clips its east side; the coal pile A8 lies in the south yard between the parking row and the bulkhead.
   - The work **agrees**
8. Sheet carries title 'Historic Structures from 1951 and 1966 Aerial Photographs', drawing 0417-HIS-01, Rev 0, Sheet 1 of 1, drawn by Ryan Garza, Checked By blank, legend by year, the GIS-14 notes on photo source, fit, points used, RMS and CP-7, and the plus or minus 5 ft statement. It plots at 1 in. = 50 ft on 22 x 34 in.
   - The work **agrees**

</details>

### Checks on the graders

This assignment was also used to test the graders: a second grading by fresh graders, a hurried version of this work, a version with three planted mistakes. See [21738-everyday](../../../../grader-tests/21738-everyday/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
