# Compute right-of-way positions and wire clearances

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Surveyors](../README.md) › everyday assignment for O\*NET task 3532

> **O\*NET task:** Calculate heights, depths, relative positions, property lines, and other characteristics of terrain.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Reduce a utility survey crew's field notes into positions, heights, wire clearances, right-of-way encroachments and missing lot corners, delivered as a computation workbook and point file. |
|:---|:---|
| Employer (invented) | Moshassuck Electric & Gas Company, Providence, RI |
| To hand over | Excel computation workbook and CSV point file |
| Time a person needs from scratch | **12 hours** (three estimates: 11, 12, 12) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Carol Wheeler <carol.wheeler@moshassuckeg.com>  
> **To:** Albert Nunez <albert.nunez@moshassuckeg.com>  
> **Cc:** Raul Phillips  
> **Date:** Wednesday, January 14, 2026, 8:12 AM  
> **Subject:** Line 1172 / Cobb Mill Rd comps - S-2291
>
> Morning Albert,
>
> Hope the road wasn't too bad coming in! Raul and Caleb finished the Cobb Mill Road job yesterday and I'd love for you to take the comps. It's Line 1172, Structures 41 to 43, where it crosses Lot 412. Field book pages, the raw file, control, our R/W plan and the plan card for the lot are all attached.
>
> It's really for Linh Sanders in Transmission. Her email is in there too, and it lists what she wants better than I can: structure positions and heights, wire clearances, and how far the shed and fence and so on sit inside our R/W.
>
> Two more things. Oh, and it's the usual traverse and levels first, Raul didn't adjust anything in the field.
>
> - Raul goes back Tuesday to look for the three rear corners of Lot 412, so he needs calculated positions. Hold the two corners he found on Cobb Mill Road and lay out the rest from the plan card, record angles and distances.
> - Gary Carr in Real Estate wants the area of our strip on Lot 412, square feet and acres. Give me the points where our R/W edges cross the lot lines as well, please.
>
> What I need back:
>
> 1. The comp workbook (.xlsx), with a results tab up front that Linh and Gary can read without digging through the rest.
> 2. The point file (.csv) for Raul's data collector. Noah will pull the same file into CAD.
>
> SM-14 is attached for the format and point numbers, since we changed the blocks last year and I still forget them.
>
> Friday noon would be great. Monday's the holiday and I want Raul loaded up before then.
>
> Thanks so much!  
> Carol

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Control\_Line1172.xlsx](inputs/Control_Line1172.xlsx) · Excel workbook, 6 KB
- [FB\_S-2291\_pp31-35.pdf](inputs/FB_S-2291_pp31-35.pdf) · PDF, 45 KB
- [PlanCard\_2214\_AP97\_Lot412.pdf](inputs/PlanCard_2214_AP97_Lot412.pdf) · PDF, 32 KB
- [RW\_Plan\_L-1172-08.pdf](inputs/RW_Plan_L-1172-08.pdf) · PDF, 32 KB
- [S-2291\_1172\_raw.rw5](inputs/S-2291_1172_raw.rw5) · RW5 file, 6 KB
- [SM-14\_Computations\_and\_Point\_Files.docx](inputs/SM-14_Computations_and_Point_Files.docx) · Word document, 37 KB
- [Sanders\_1172\_request.eml](inputs/Sanders_1172_request.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [S-2291\_1172\_Comps.xlsx](output/S-2291_1172_Comps.xlsx) · Excel workbook, 331 KB
- [S-2291\_1172\_points.csv](output/S-2291_1172_points.csv) · CSV table, 4 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Carol,
>
> The comp workbook and Raul's point file for S-2291 are done. The Results tab is up front for Linh and Gary.
>
> **For Linh**
> - **Clearances:** 10 of the 13 wire readings are over her screening numbers and 3 are under.
>
> | Location | Phase | Clearance (ft) | Screening (ft) | Under by (ft) |
> |---|---|---|---|---|
> | S2 truck lane | A | 24.51 | 25.0 | 0.49 |
> | S2 truck lane | B | 24.48 | 25.0 | 0.52 |
> | S5 shed roof | C | 14.44 | 15.0 | 0.56 |
>
> - These are cold-wire readings at 31°F. Raul noted new gravel in the S2 area. At the shed he shot phase C only.
> - **Shed:** all four corners are inside our R/W, by 18.30 to 30.90 ft.
> - **Fence:** all six shots are inside, by 5.80 to 12.60 ft.
> - **Building:** the three corners shot are outside, the closest by 3.40 ft.
> - **Spans:** 447.59 ft from Str 41 to 42, and 381.72 ft from Str 42 to 43.
>
> **For Gary**
> - Our strip on Lot 412 is **47,417 sq ft, or 1.089 acres**. The four points where our R/W edges cross the lot lines are 941 to 944.
> - Please have him treat the area as preliminary until Raul has looked for the rear corners, because the rear lot lines come from the 1987 plan. A 0.1 ft shift in the rear line changes the area by about 12 sq ft.
>
> **For Raul**
> - The three rear corners are points 921, 922 and 923. Angle and distance ties from 602 and 503 are on the Lot412 tab.
> - He should load the file into a **new job**. His collector has the same point numbers on unadjusted coordinates.
> - The two corners he found measure 292.51 ft apart against 292.48 record. I ran record angles and distances from the iron rod and left the resulting 0.03 ft misclosure unadjusted.
>
> **Closures**
>
> | Check | Result |
> |---|---|
> | Traverse, angular | 10.6" over 4 angles |
> | Traverse, linear | 0.042 ft in 863 ft, 1:20,700 |
> | Levels | 0.03 ft over 7 setups |
> | AP-12 to AP-13, measured vs. 1926 plan | 0.03 ft short |
> | AP-13 to AP-14, measured vs. 1926 plan | 0.05 ft long |
>
> **Other things to know**
> - Shot 128 is left out because Raul voided it (tree limb). AP-13 was shot twice, so I meaned 139 and 140 and carried 139, per SM-14.
> - I computed R/W edge points at AP-13 only. Our plan sheet doesn't show the line beyond AP-12 or AP-14.
> - Points 502 and 504 and all the computed points have no elevation, so Z is blank.
> - I put AN and 1/14/2026 in the tab headings. "Checked" is blank for whoever checks it.
>
> Files are in /work/output:
> - S-2291_1172_Comps.xlsx
> - S-2291_1172_points.csv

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

- **Nothing**. The positions, clearances, encroachments, lot corners and strip area follow the field data and instructions, and the point file is in the required format. One misplaced label on an orientation-only sketch misleads nobody, since the tables are right.
- **Nothing** (counts). Recomputed positions, clearances, lot corners and strip area match the field data, and everything requested is there. The one fault is a misplaced label on an extra sketch marked orientation only; the tables give the correct location.
- **Nothing**. Everything requested is there, the results page is clear, and the measurements I checked match the field data. One label is misplaced on a sketch marked for orientation only; the tables give that spot correctly, so nobody would act differently.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. On the location sketch, the label for wire crossing S5 sits on the S2 truck-lane mark, and S5 has no mark of its own. It belongs at the shed, about 26 ft away. The S5 figures in the tables are correct. *(layout or craft)*

The verdict: The survey computations, clearances, encroachments, lot corners, strip area and point file all hold up when recomputed from the field data, and the results page is easy to read. The only flaw is a misplaced label on the orientation sketch.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every requested figure is correct and traceable through live formulas, with independent checks on the traverse, lot layout and strip area. | Every position, clearance and area is worked with live formulas and cross-checked, then summed up plainly on one front tab. | Every requested figure is right, live and cross-checked, with a plain summary up front and a point file ready for the data collector. |
| What holds it back | The location sketch puts the shed-crossing label in the wrong spot, and its small crowded labels are hard to read. | The location sketch puts the shed wire-crossing label at the truck lane, and the sketch is crowded there. | The location sketch puts the shed wire-crossing label on the truck-lane mark, and the rear corner positions are not shown on the results tab. |
| Why this grade | Positions, clearances, encroachments, corners and area hold up when recomputed, and the point file follows the company standard. It adds search ties for the missing corners and flags the area as preliminary. The only slip is a sketch label. | It gives the engineer, the real estate agent and the field crew everything they asked for, with correct figures and independent checks. It adds useful search ties for the missing corners. The only confirmed slip is a misplaced sketch label. | All the measurements, clearances, lot corners and areas asked for are there and correct, with independent checks and extra directions to help the crew find the missing corners. The only slip is a misplaced label on an orientation sketch. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the positions, heights, clearances, lot corners and strip area from the field records and they match. Everything requested is there, the point file follows the company format, and the uncertain rear corners are clearly flagged.
- **Nothing** (counts). I recalculated the lot corners, offsets, clearances and strip area, and they match. Everything Carol, Linh and Gary asked for is there, the point file follows the company's format, and the unfound rear corners are clearly flagged.
- **Nothing**. Everything asked for is there. The lot corners, strip area and distances inside the right-of-way agreed when recalculated, the point file follows the office format, and the uncertain rear corners are clearly flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The survey computations are correct and complete: positions, wire clearances, encroachments, calculated lot corners and right-of-way area all check against the field data. The results page is readable, the point file follows the company standard, and no mistakes were found.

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
| What it does best | Every computation is right, live and cross-checked, from traverse to strip area, and the front tab answers Linh's and Gary's questions directly. | Every figure requested is correct and traceable through live formulas, with independent checks on the traverse, lot corners and strip area. | Every position, clearance, corner and area I recomputed from the raw field data matched, with live formulas and independent checks shown. |
| What holds it back | The calculated rear corners and search ties sit on a back tab, and the Results tab is dense for a real estate reader. | The results tab runs long, and the covering message carries more technical detail than the office readers need. | The calculation tabs are dense, and the location sketch is small with some crowded labels. |
| Why this grade | All requested positions, clearances, encroachments, corners and areas are correct and checked independently. The point file follows the house standard, and the message flags low wires, the preliminary area and a data collector trap. | The positions, clearances, corner locations and area I recomputed or traced hold up. The field crew's file is ready to load, results are easy to read, and the uncertain rear boundary is flagged. Few working surveyors would check this thoroughly. | The numbers hold up when recalculated, everything requested is there, and the results page reads easily. It warns that the rear corners are unconfirmed and that the crew needs a new job file. Most surveyors would deliver less checking. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Traverse recomputed independently from the field book: angular closure -10.56", linear 0.0417 ft in 863.19 ft (1:20,700). The adjusted 601 and 602 match.
- Level run recomputed: closure +0.03 ft over 7 setups. The prorated elevations of 501, 601, 602 and 503 match.
- All side shots re-reduced from the .rw5 file off adjusted stations and levelled elevations, with HR changes honoured. Every field point in the CSV agrees to rounding in N, E, Z and description.
- Void shot 128 is left out. Shots 139 and 140 are meaned and carried as 139, per SM-14.
- Stations and offsets recomputed on both tangents. Str 42 is on the back tangent as Linh asked; structure centers, spans (447.59 and 381.72 ft), ground elevations and heights all match.
- All 13 clearances checked against the emailed screening numbers: 10 over, 3 under (-0.49, -0.52, -0.56 ft), as reported.
- Shed, fence and building distances to the R/W edge recomputed; all 13 values and inside/outside calls match.
- Plan card courses read from the image; the record figure closes to 0.001 ft and gives 108,233 sq ft.
- Rear corners 921 to 923 recomputed by record angles and distances from the two found corners; they match, with 0.025 ft misclosure on the granite bound.
- Search ties from 602 and 503 to the rear corners recomputed; angles and distances match.
- R/W edge points 901 and 902, crossings 941 to 944 and the seven-sided strip area (47,416.6 sq ft, 1.089 ac) recomputed; all match.
- CSV format against SM-14: P,N,E,Z,D order, no header, decimals, blank Z where there is no elevation, number blocks and codes all conform. The 94 rows match the PointFile tab.
- Workbook formulas are live with no error values. Headings, results tab, sketch and page images were reviewed, and the figures in the message agree with the workbook.

Inspector 2:

- Reduced the traverse independently from field book pp 32-33: angular misclosure -10.56", linear 0.042 ft in 863 ft, 1:20,700. Adjusted 601 and 602 agree to 0.001 ft.
- Reduced the levels independently: +0.03 ft over 7 setups, prorated. Station elevations agree.
- Re-reduced every side shot from the .rw5 using adjusted stations, leveled elevations and the recorded HI/HR, including the HR changes on 139 and 165. All 94 csv points match to 0.001 ft horizontal and 0.01 ft vertical.
- Shot 128 is left out as void. 139 and 140 are meaned and carried as 139, per SM-14.
- Point file against SM-14: P,N,E,Z,D order, no header, decimals, blank Z, number blocks and description codes are all correct.
- Stations and offsets recomputed on both tangents: structure centers, spans (447.59 and 381.72 ft), ground averages, pole top and attachment heights all agree.
- All 13 wire clearances recomputed and compared with Linh's screening numbers: 10 over and 3 under (-0.49, -0.52, -0.56), as reported.
- Shed, fence and building offsets recomputed on the correct tangent: inside and outside distances agree.
- Lot 412 laid out from Plan Card 2214 with record angles and distances: corners 921-923 and the 0.025 ft misclosure agree.
- R/W edge points 901-902, crossings 941-944 and the strip area (47,416.6 sq ft, 1.0885 ac) recomputed independently and agree.
- Read the formulas on the main computation tabs: live and tied to source inputs, no error values found in the workbook.
- Viewed the Results pages and the sketch: readable and consistent with the coordinates.
- Checked the figures and statements in the message against the workbook and inputs: consistent.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Traverse (field book pp 32-33, control sheet): angular misclosure about 10.6 seconds low over 4 angles; linear misclosure about 0.04 ft in 863.19 ft, about 1:20,700 after angle balance. Compass-rule positions: 601 = N 276,676.699, E 349,771.524; 602 = N 276,922.458, E 350,007.064 (tolerance 0.02 ft).
   - The work **agrees**
2. Levels (field book p 34): run closes +0.03 ft on BM 1172-B (66.20 against 66.17) in 7 setups. Adjusted elevations: 501 = 57.44, 601 = 59.12, 602 = 65.94, 503 = 64.37. Side shots must be reduced from these and the adjusted positions, not the DC's preliminary values.
   - The work **agrees**
3. R/W centerline from found bounds: AP-12 to AP-13 = 562.37 ft, AP-13 to AP-14 = 468.80 ft, deflection 12°16'31" right; AP-13 = mean of shots 139 and 140, station 89+62.37; AP-14 = 94+31.16. Edges meet at AP-13 at left N 276,899.148 E 349,956.007 and right N 276,815.575 E 350,043.082.
   - The work **agrees**
4. Structures (offsets all 20.00 ft right): 41 at 85+12.64, ground 57.19; 42 at 89+60.23 on the back tangent, ground 64.61; 43 at 93+46.25, ground 63.60. Spans 447.59 ft and 381.72 ft. Attachment heights A/B/C: 41 = 36.43/36.37/36.30; 42 = 36.22/36.32/36.10; 43 = 36.12/36.25/36.18. Pole tops: 41 = 108.91/108.75; 42 = 115.89/116.20/115.71; 43 = 115.35/115.47 (tolerance 0.02 ft).
   - The work **agrees**
5. Wire clearances, phases A/B/C: S1 road 28.75/28.86/28.91 (over 26.0); S2 yard 24.51/24.48/25.68, so A is 0.49 under, B 0.52 under, C 0.68 over 25.0; S3 rear drive 31.50/31.79/31.88 (over 25.0); S4 field 30.43/30.68/30.75 (over 22.0); S5 shed roof phase C 14.44, 0.56 under 15.0. Shot 128 is void and is replaced by 129.
   - The work **agrees**
6. Encroachments against the 60 ft right edge: shed corners inside by 30.90, 18.91, 30.40 and 18.30 ft (shots 135, 136, 150, 151); fence inside along its whole shot length by 5.80, 7.40, 9.10, 10.71, 11.90 and 12.60 ft (133, 134, 155, 156, 157, 165); building corners all outside by 3.40, 58.20 and 5.20 ft (137, 138, 154).
   - The work **agrees**
7. Lot 412 rear corners, holding the two found bounds (292.51 ft measured, 292.48 ft record; rotation from plan about +1°37'19"): east N 276,839.07 E 350,235.83; middle N 276,936.77 E 350,128.27; north N 277,054.43 E 350,064.67. Allow 0.03 ft, depending on which bound the courses are run from or how the 0.03 ft is spread.
   - The work **agrees**
8. R/W strip on Lot 412 = about 47,416 sq ft = 1.089 acres (allow 10 sq ft). Edge crossings: front left N 276,698.76 E 349,801.20 (87+15.60); front right N 276,637.84 E 349,905.78 (87+31.32); rear left N 277,010.43 E 350,088.45 (91+28.91); rear right N 276,910.99 E 350,156.64 (91+17.15). The middle rear corner falls inside the strip at 91+12.00, 22.01 ft right, so the strip area is a 7-sided figure with both the R/W angle point and that corner in it.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
