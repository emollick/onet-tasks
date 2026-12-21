# Trace the 1923 reservoir contours into CAD

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Surveying and Mapping Technicians](../README.md) › everyday assignment for O\*NET task 22117

> **O\*NET task:** Trace contours or topographic details to generate maps that denote specific land or property locations or geographic attributes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Trace a scanned 1923 hand-drawn reservoir survey into a CAD map with correct modern coordinates and elevations, and plot it as a full-size sheet. |
|:---|:---|
| Employer (invented) | Pequonnock Valley Water Company (regional water utility, about 700 staff), Bridgeport, CT |
| To hand over | Contour map as a CAD drawing (DXF) and plotted 24 x 36 PDF sheet |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 25 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Ngozi Gomez, P.E., Talcott Reeve Engineers <ngomez@talcottreeve-eng.com>  
> **To:** Mei Yang, Mapping and Land Records <myang@pequonnockvalleywater.com>  
> **Cc:** Vernon Cook, Dam Safety <vcook@pequonnockvalleywater.com>  
> **Date:** Monday, October 19, 2026, 8:12 AM  
> **Subject:** Tamarack Hollow: need the 1923 contours traced (TRE 26-118)
>
> Mei,
>
> Vernon said to come straight to you. We're doing the spillway and sediment study at Tamarack Hollow. Our boat crew runs the bottom survey the first week of November, and I need the valley as it was before the water went in to compare against. Your Sheet TH-7 is the only record of it.
>
> Please trace the sheet into CAD on State Plane and NAVD 88: all the contours, plus the spot elevations, flow line, brook, swamp, road, cart path, walls, buildings, dam centerline, and the taking line with its bounds.
>
> Attached:
>
> - PVWC_TH-7_1923_scan.jpg: your scan, 200 dpi, full sheet
> - PVWC_19-144_bound_recovery.pdf: your 2019 report on the stone bounds, including the datum shift
> - TH_bounds_2019.csv: the same bounds as points
> - TRE_26-118_CAD_requirements.docx: our layers, tracing rules and sheet setup
>
> Send back two files:
>
> 1. 26-118-HT1.dxf
> 2. 26-118-HT1.pdf, the 24 x 36 sheet at 1" = 100'
>
> The contours go straight into a surface, so the elevation on each line matters more to me than anything else on the sheet. Please don't smooth or "improve" the old survey. If it's inked, trace it where it is.
>
> I need both by end of day Thursday, October 22.
>
> Ngozi Gomez, P.E.  
> Project Engineer  
> Talcott Reeve Engineers, New Haven

Files that came with it ([all of them as text](inputs-as-text.md)):

- [PVWC\_19-144\_bound\_recovery.pdf](inputs/PVWC_19-144_bound_recovery.pdf) · PDF, 6 KB
- [PVWC\_TH-7\_1923\_scan.jpg](inputs/PVWC_TH-7_1923_scan.jpg) · picture, 1.6 MB
- [TH\_bounds\_2019.csv](inputs/TH_bounds_2019.csv) · CSV table, 1 KB
- [TRE\_26-118\_CAD\_requirements.docx](inputs/TRE_26-118_CAD_requirements.docx) · Word document, 39 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-118-HT1.dxf](output/26-118-HT1.dxf) · CAD drawing (DXF), 260 KB
- [26-118-HT1.pdf](output/26-118-HT1.pdf) · PDF, 711 KB

26-118-HT1.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="26-118-HT1.dxf, page 1" width="420"></a>

26-118-HT1.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="26-118-HT1.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Ngozi,
>
> The tracing of Sheet TH-7 is done: `26-118-HT1.dxf` and `26-118-HT1.pdf`, the 24 x 36 sheet at 1" = 100'.
>
> **Contours**
> - There are 47 contour polylines, covering 265 to 340 Company Datum. That is Z 260.58 to 335.58 in NAVD 88, using the −4.42 ft shift from our 2019 report.
> - I set each elevation by counting from the inked labels. I then checked them against all 30 spot elevations and the 12 bound tops on the sheet, and found no conflicts.
> - No contour crosses or touches another. All the contour ink on the scan falls within your 2.5 ft tolerance of the tracing.
> - Contours stop where the ink stops, and nothing was interpolated. Where a label or other linework hides a contour, I carried it through on the line of the ink either side.
>
> **Before you build the surface**
> - The printed labels are Company Datum, as you asked. Use the object Z, not the text.
> - The closed contour around the pit north of the brook has no label. I read it as 280, between the 285 outside it and the labeled 275 inside, with a 273.9 spot at the bottom.
> - Add the spot points and the flow line (Z 297.58) to the contours, or the pit, the knoll and the valley floor will come out flat.
> - The sheet gives no accuracy for the 1923 plane table work. A common rule of thumb for 5 ft contours is about half an interval, or 2.5 ft. Please allow for that in the sediment volumes.
>
> **Position**
> - I took out the scan distortion using the grid ticks, bounds and border, which left 0.2 ft RMS. The fit to the eight bounds found in 2019 is within 0.13 ft.
> - M-43, M-46, M-48 and M-50 were not located in 2019. They are plotted from their 1924 coordinates, on V-CTRL-RECD.
>
> **Sheet**
> - "Drawn by" and "Checked by" are blank. The sheet still needs our checker's review.
> - I dated it October 22, 2026, your due date.
> - The PDF prints some layers darker than your layer colors, because yellow and light gray don't read on white paper. The DXF keeps your colors.
> - I checked the DXF with software but have not opened it in AutoCAD. Please tell us if anything loads oddly.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The contours, their elevations and the map position are right, and those feed the engineer's comparison. An empty "Drawn by" box and one old wall ending 7 feet short change nothing she will do with it.
- **Nothing** (counts). Laid over the old map, the traced height lines match the ink and carry the right elevations, which matters most. An empty "Drawn by" box and one wall drawn seven feet short don't affect the study.
- **Nothing**. The old contours are traced where they were inked, at the right elevations and map position, ready for the sediment comparison. An empty "Drawn by" box and one wall drawn 7 feet short change nothing the engineer will do.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The "Drawn by" box in the title block is blank on both the PDF and the CAD sheet. The client's requirements ask for it to be filled in; only "Checked by" was to be left empty. *(missing)*
2. One stone wall on the southeast slope is traced about 7 ft short of where the inked line ends at its northeast end. The allowed tracing error is 2.5 ft. No contour or elevation is affected. *(fact or figure)*

The verdict: An accurate, complete tracing: all 47 contours follow the old ink closely, sit at the right converted elevations and are correctly placed on the state grid. The only faults are a blank \"Drawn by\" box and one stone wall ending about 7 ft short.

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
| What it does best | Every contour is one continuous line at the correct converted elevation, traced where it was inked and placed properly on State Plane. | Every contour is one continuous line at the correct NAVD 88 elevation, placed on State Plane with scan distortion removed and the fit documented. | Every contour is one continuous line at the correct converted elevation, traced where inked, with no crossings, so it can go straight into a surface. |
| What holds it back | The "Drawn by" box is blank though the client asked for it, and one stone wall stops about 7 ft short. | The "Drawn by" box is blank, and one stone wall stops about 7 ft short of where the ink ends. | The "Drawn by" box was left blank though the client asked for it, and one stone wall stops about 7 ft short. |
| Why this grade | The elevations, which mattered most to the engineer, are right on every line, and scan distortion and unrecovered bounds were handled properly and explained. Most technicians would slip somewhere in this much tracing; the two slips here are trivial. | The engineer cares most about the elevation on each contour, and those are right and ready for her surface. Hand tracing this many lines usually leaves a wrong elevation or a break; here only two trivial slips turned up. | The engineer cared most about contour elevations, and all are right, continuous and correctly placed on the modern grid. The notes explain the datum shift and fit clearly. Only a blank initials box and one short wall need fixing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I laid the tracing over the old scan: the lines follow the ink, and contour heights agree with the spot elevations. Position, height shift and layers follow the request. The empty "Drawn by" box is openly stated and changes nothing.
- **Nothing** (counts). The traced contours sit on the old inked lines, carry the right elevations and agree with the spot heights and surveyed bounds. The empty "Drawn by" box is openly mentioned and changes nothing in the engineer's use.
- **Nothing**. Laid over the old scan, the traced lines follow the ink, and their heights agree with the spot elevations and datum shift. The empty "Drawn by" box is openly declared and does not affect the engineer's use.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The "Drawn by" box in the title block is empty. The drawing requirements asked for it to be filled in; only the "Checked by" box was to be left blank. The covering message says so openly. *(missing)*

The verdict: An accurate, complete tracing: all 47 contours carry the right elevation, follow the old ink closely and sit correctly on the modern grid, with every other requested feature included. The only fault is a blank \"Drawn by\" box, quickly filled in.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | better | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every contour sits on the old ink and carries the right NAVD 88 elevation, so the file can go straight into a surface. | Every contour is one continuous line at the correct NAVD 88 elevation, traced where the old ink lies and checked against the spot elevations. | Every contour is one clean line at the correct converted elevation, placed within tolerance and checked against the sheet's spot heights. |
| What holds it back | The "Drawn by" box is blank, and the DXF was never opened in AutoCAD before sending, though the message admits both. | The "Drawn by" box is left empty although the requirements asked for it, and the file was never opened in AutoCAD. | The "Drawn by" box is blank though it was asked for, and the file was never opened in AutoCAD itself. |
| Why this grade | Laid over the old scan, the traced lines match the ink and the elevations are right, which mattered most to the engineer. Layers, sheet and notes follow her rules, and only a blank name box is missing. | The engineer cared most about correct contour elevations, and all 47 are right and ready to use. Scan distortion was removed, layers and sheet follow the rules, and the message gives useful warnings. Only a title-block name is missing. | The engineer cared most about correct contour elevations, and all 47 are right, unbroken and in the right place. The message warns of the old survey's limits. Only a blank name box needs fixing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Fitted the Company grid to State Plane on the 8 recovered bounds: scale 0.999983, rotation 1°09'37" clockwise, largest residual 0.13 ft. This matches the sheet note and the message.
- Compared the taking line and bound symbols with the csv and with my transform of M-43, M-46, M-48 and M-50: all 12 agree to 0.01 ft, on the correct RECV and RECD layers.
- Registered the scan independently on 23 grid ticks and the bounds (about 0.35 ft RMS) and overlaid the DXF: all 47 contours sit on the ink, with a median offset of about 0 to 0.5 ft.
- Searched for brown contour ink not covered by a traced line: the largest leftovers are the legend samples and the red dam line. I found no missed contour.
- Checked every contour elevation by counting from the inked labels and against the 30 spots and 12 bound tops: no conflicts. Z equals Company Datum minus 4.42 throughout, and 300 is at 295.58.
- Read the 30 spot elevations against the scan: values, positions and Z are all correct.
- Tested contours and flow line for crossing, touching or self-intersection: none. Closed contours are flagged closed, and vertex spacing is 24 ft or less.
- Checked flow line, brook, branch, swamp, road, bridge, cart path, 7 walls, 7 buildings and dam centerline on the overlay: all match the ink.
- Checked the layer table (names, colors, linetypes), DXF version AC1032, survey-foot units and Z = 0 on other linework: all as specified. The ezdxf audit is clean.
- Checked the layout and PDF: 36 x 24 in., viewport at 1 in. = 100 ft, grid ticks and labels in the right places, and legend, north arrow, scale bar and source notes present and readable.
- Recalculated the mean of the eight vertical differences: -4.42 ft, as applied.
- Checked the title block: title, drawing number, date and preparer are present. The DRAWN BY box is empty.

Inspector 2:

- Fitted the Company grid to State Plane on the 8 recovered bounds: rotation 1°09'37" clockwise, scale 0.999983, largest residual 0.13 ft. This matches sheet note 7.
- Recomputed M-43, M-46, M-48 and M-50 from their 1924 coordinates: they match the DXF to 0.01 ft. The 8 recovered bounds match the CSV.
- Warped the scan on 23 grid ticks and overlaid every DXF line: all 47 contours lie on the ink, with no run over 12 ft off by more than about 2.5 ft. I saw no contour left untraced.
- Counted contour elevations from the inked labels on both valley sides, the knoll and the pit: every Z equals Company Datum minus 4.42. MAJR and MINR layers are correct, and the unlabeled pit contour at 280 is right.
- Checked all 30 spot elevations: values match the scan, Z is correct, and none conflicts with the contours around it.
- Checked contour geometry: no self-crossings, the closest pair is 9.0 ft apart, vertices are at most about 24 ft apart, there are no bulges or splines, and closed contours are flagged closed.
- Checked flow line (Z 297.58), brook, branch, swamp, road, bridge, cart path, walls, buildings, dam centerline and taking line: all are present, on the specified layers and on the ink.
- Checked layers, colors, linetypes, DXF version, units and viewport scale (1:100) against the CAD requirements: all conform. The ezdxf audit found no errors.
- Read the 36 x 24 PDF at high zoom: title block, legend, notes, grid ticks, scale bar and north arrow are correct and legible. Survey dates, vault number and datum text match the inputs.
- Checked the claims in the message (47 contours, 265 to 340, Z 260.58 to 335.58, 0.13 ft fit, blank drawn and checked boxes): all are true.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Vertical shift: NAVD 88 = Company Datum - 4.42 ft (2019 report, section 4). The 16 contour levels 265 to 340 by 5 ft become Z = 260.58 to 335.58; the heavy contours 275, 300 and 325 become 270.58, 295.58 and 320.58. Labels still read 265 to 340.
   - The work **agrees**
2. Horizontal fit: sheet put on CT State Plane from the 8 recovered bounds (M-41, 42, 44, 45, 47, 49, 51, 52). Company grid north lies about 1 deg 10 min clockwise of State Plane grid north, scale about 0.99998. An affine fit of the scan to the 8 bounds leaves residuals of about 1 ft or less, and traced contours fall within about 1.2 ft of true position. All traced contours lie roughly within E 848,911 to 851,730 and N 663,286 to 664,963.
   - The work **agrees**
3. Contour count: 47 separate contour lines on the sheet. By level: 265, 270, 285, 290, 295 one each; 275, 280, 300, 305 two each; 310 three; 315, 320, 335 five each; 325 six; 330 seven; 340 three. Total length about 64,700 ft. Unlabeled lines are found by counting from the labeled 275, 300 and 325 lines and the spot elevations.
   - The work **agrees**
4. Closed contours: the pit north of the brook near Company grid E 11,655 N 6,110 is a depression with hachured 280 and 275 loops (Z 275.58 and 270.58, going down; spot 273.9 inside). The knoll near E 11,558 N 5,760 has closed 300, 305 and 310 loops going up (spot 310.6). A 330 loop closes near M-52.
   - The work **agrees**
5. Flow line El. 302.0 is drawn at Z = 297.58 in two pieces: the main line starting and ending at the dam centerline, enclosing about 30.2 acres upstream of the dam, and a closed ring round the knoll of about 0.20 acre that would be an island.
   - The work **agrees**
6. Taking line: 12 courses closing on M-41 to M-52, area about 52.6 acres, matching note 5 on the sheet. The four bounds not located in 2019 fall from their sheet coordinates at about M-43 N 664,798.5 E 849,870.1; M-46 N 664,734.4 E 850,969.6; M-48 N 664,524.2 E 851,671.9; M-50 N 663,647.3 E 850,317.0, and belong on the record-only layer.
   - The work **agrees**
7. Other detail on the sheet: 30 spot elevations from 264.0 to 332.3 (Z 259.58 to 327.88), 7 buildings, 8 stone wall lines, Tamarack Brook and West Branch, one swamp limit, Hollow Road with a bridge, one cart path and the proposed dam centerline.
   - The work **differs, and the work is right**: Seven wall lines, not eight: two walls meeting at a corner are joined. All inked walls are traced.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
