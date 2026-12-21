# Design a cyclone feed pump box

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mining and Geological Engineers, Including Mining Safety Engineers](../README.md) › everyday assignment for O\*NET task 3578

> **O\*NET task:** Design mining and mineral treatment equipment and machinery in collaboration with other engineering specialists.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a rubber-lined steel box that feeds sand slurry to a pump, and produce its arrangement drawing and supporting calculations. |
|:---|:---|
| Employer (invented) | Ocmulgee Wash Systems, Inc., Macon, GA |
| To hand over | General arrangement drawing (DXF and PDF) and Excel design calculations |
| Time a person needs from scratch | **26 hours** (three estimates: 26, 26, 28) |
| Left for a person after the AI | **20 minutes**, so 98.7% of a person's time is saved (three judges: 15 minutes, 20 minutes, 20 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 23 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#2614-echeconnee**  Friday, May 15, 2026
>
> **Rachel Simmons** 8:12 AM  
> @Carmen you're up on PB-01, the cyclone feed pump box for the Echeconnee fine sand plant. Pad's poured and the pump is bought, so the box has to fit what's there.
>
> **Rachel Simmons** 8:13 AM  
> Need D-2614-11 Rev A, "Issued for Review": general arrangement of the box on our D-size border. DXF plus a PDF plot. And the design calcs in Excel.
>
> **Kwame Medina** 8:17 AM  
> Process basis is rev 1, flows are final. I'm checking your calcs, so live formulas please, and show each ES-014 limit next to what you got.
>
> **Vincent Garcia** 8:21 AM  
> I need pump speed and motor hp off your drawing. Belts and motor get ordered from that. Line list has my discharge take-off. Suction spool is mine, just put the N4 flange where the layout says.
>
> **Andrea Jensen** 8:26 AM  
> Emailed you yesterday about the supports. I need weights, CG and post loads for all three cases, on the drawing. 13,000 lb max on any post.
>
> **Nicole Elliott** 8:30 AM  
> I'm pricing the fab off this one sheet, so please put a bill of material with weights on it. No shop details yet.
>
> **Rachel Simmons** 8:33 AM  
> Box size is your call inside the envelope. Follow ES-014. Everything's in the job folder:
> - 2614_process_basis_rev1.xlsx
> - ES-014_Pump_Boxes_RevD.pdf
> - M-2614-02_Area_Layout_RevB (.dxf and .pdf)
> - PMP-101_Tidewell_TR10x8_data_sheet.pdf
> - 2614_PMP-101_line_list.xlsx
> - A_Jensen_PB-01_supports.eml
> - OWS_D-size_border.dxf
>
> Three files back here by noon Tuesday: the DXF, the PDF and the calc workbook. Kwame checks Tuesday afternoon and it goes to the customer Wednesday.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2614\_PMP-101\_line\_list.xlsx](inputs/2614_PMP-101_line_list.xlsx) · Excel workbook, 7 KB
- [2614\_process\_basis\_rev1.xlsx](inputs/2614_process_basis_rev1.xlsx) · Excel workbook, 12 KB
- [A\_Jensen\_PB-01\_supports.eml](inputs/A_Jensen_PB-01_supports.eml) · email, 1 KB
- [ES-014\_Pump\_Boxes\_RevD.pdf](inputs/ES-014_Pump_Boxes_RevD.pdf) · PDF, 10 KB
- [M-2614-02\_Area\_Layout\_RevB.dxf](inputs/M-2614-02_Area_Layout_RevB.dxf) · CAD drawing (DXF), 123 KB
- [M-2614-02\_Area\_Layout\_RevB.pdf](inputs/M-2614-02_Area_Layout_RevB.pdf) · PDF, 424 KB
- [OWS\_D-size\_border.dxf](inputs/OWS_D-size_border.dxf) · CAD drawing (DXF), 70 KB
- [PMP-101\_Tidewell\_TR10x8\_data\_sheet.pdf](inputs/PMP-101_Tidewell_TR10x8_data_sheet.pdf) · PDF, 184 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [2614\_PB-01\_design\_calcs\_RevA.xlsx](output/2614_PB-01_design_calcs_RevA.xlsx) · Excel workbook, 72 KB
- [D-2614-11\_RevA.dxf](output/D-2614-11_RevA.dxf) · CAD drawing (DXF), 298 KB
- [D-2614-11\_RevA.pdf](output/D-2614-11_RevA.pdf) · PDF, 1.1 MB

D-2614-11\_RevA.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="D-2614-11_RevA.dxf, page 1" width="420"></a>

D-2614-11\_RevA.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="D-2614-11_RevA.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> D-2614-11 Rev A is ready for Kwame's check: the DXF, the PDF plot and the calc workbook. PB-01 fits the pad and envelope and meets every ES-014 limit. Vincent and Kwame each have a question to settle before it goes to the customer.
>
> **Box:** 7'-0" square outside, with the rim at EL 111'-0" and the floor at EL 101'-6". Retention is 46.4 s, which is close to the 45 s minimum. NOL can't drop without failing that limit.
>
> **Vincent**
> - Pump speed is **595 rpm** and the motor is **60 hp**. The calculated need is 590.4 rpm and 57.0 hp.
> - **Can you settle the suction spool before ordering anything for it?** ES-014 calls for the eccentric reducer flat side up, which puts the pump end 1 in. above N4. The layout shows both at EL 102'-3". I drew N4 per the layout. Dropping N4 to EL 102'-2" would fix it and still meet ES-014.
>
> **Kwame**
> - **Is it OK for N3 to run at normal flow?** Your basis says it is closed then, but the fixed-speed pump moves about 2,180 gpm against 1,877 gpm of feed.
>     - N3 has to add about 230 to 300 gpm of its 400 gpm maximum, or the box draws down and trips.
>     - Below about 91% of normal feed, the pump trips on low level even with N3 wide open.
>
> **Andrea**
>
> | | Empty | Operating | Sanded |
> |---|---|---|---|
> | Total, lb | 6,108 | 20,966 | 36,978 |
> | Highest post (NE), lb | 1,864 | 6,081 | 10,514 |
>
> - All four post loads and the CGs are on the drawing.
> - If the overflow box also packs with sand, the NE post goes to about 11,800 lb, still under 13,000.
> - The loads include the drop pipes but no live load on the grating.
> - M-2614-02 doesn't locate the W14 screen beam north-south. It sits 8 in. above the grating, so please check that the level transmitter and grating panels clear it.
>
> **Nicole**
> - The bill of material totals 6,108 lb, including 10% for welds, clips and bolts.
> - These are net weights with no plate offcuts. The posts (369 lb) are listed separately.
> - The drain elbow and knife gate weights, 45 lb each, are my estimates.
>
> I put CO and 05/15/26 in the title block and left Checked and Approved blank. Change the date if you want the issue date.
>
> Files are in output/:
> - D-2614-11_RevA.dxf
> - D-2614-11_RevA.pdf
> - 2614_PB-01_design_calcs_RevA.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 1 | 1 |
| Without it | 35 minutes | 2 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The design is sound: pump speed, motor, weights and post loads are worked out and meet the limits. But the drawing omits some overflow box sizes and a known 1-inch pipe mismatch that its readers need.
  - Add the overflow box's depth, floor level and outside length to the drawing, in both file formats, because the fabricator prices from this sheet. (15 minutes)
  - Put a note on the drawing that the required pipe reducer leaves the pump end 1 inch higher than the box outlet, and get the piping engineer's decision. (15 minutes)
- **35 minutes** (counts). The design is sound: sizes, pump speed, motor, weights and post loads all hold up. But the drawing hides a pipe misalignment from the engineer who must fix it, and lacks a few dimensions the fabricator needs.
  - Put the 1-inch height mismatch between box outlet and pump on the drawing as an open point, and get the piping engineer to settle the outlet level. (20 minutes)
  - Add the overflow box's missing depth, floor level and outside length to the drawing, then reissue both the drawing file and the PDF. (15 minutes)
- **35 minutes**. The box design, pump speed, motor, weights and post loads are sound and follow the standard. But the drawing lacks some overflow box sizes the fabricator needs and doesn't warn the piping engineer of a 1 inch mismatch.
  - Add the overflow box's missing sizes to the drawing (floor 1'-6" below the lip at EL 108'-6", 4'-7" outside length), then re-plot the PDF. (20 minutes)
  - Settle with the piping engineer the 1 inch height mismatch between box outlet and pump, and put a note about it on the drawing. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The drawing never gives the depth, floor level or outside length of the overflow box. The company standard asks for full dimensions, and the fabricator's price comes from this sheet. It should show the floor 1'-6" below the lip, at EL 108'-6", and 4'-7" long. *(missing)*
2. The required pipe reducer puts the pump end 1 inch higher than the box's suction outlet, yet both are set at the same level. The designer noted this only at the back of the workbook; the drawing the piping engineer uses carries no warning. *(missing)*

Slips that would do no harm:

1. The overflow outlet check compares the size with a typed 16 instead of the size the standard's table requires, and shows no actual limit. The 16 inch result is right today, but the check would wrongly fail if the flow changed. *(does not work)*

The verdict: The box design is sound: sizes, pump speed, motor, weights and post loads all hold up and meet the standard. The drawing needs two fixes before it goes out: overflow box dimensions, and a warning about a known 1 inch suction pipe misalignment.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | better | better | better |
| What it does best | The box fits the tight envelope and meets the standard, with pump speed, motor, weights and post loads correct and traceable through live formulas. | The box fits the poured pad and bought pump, and live calculations correctly support the speed, motor, weights and post loads. | The box fits the poured pad and bought pump, meets every limit in the standard, and the live calculations support the speed, motor and post loads. |
| What holds it back | The drawing leaves out the overflow box's depth, floor level and length, and never warns the piping engineer about the 1 inch reducer mismatch. | The drawing omits the overflow box's depth, floor level and length, and gives no warning of the 1 inch suction pipe mismatch. | The drawing omits the overflow box's depth, floor level and length, and does not warn the piping engineer of the 1 inch suction offset. |
| Why this grade | Each person who asked gets correct numbers on one clear sheet, backed by a checkable workbook. The missing overflow box dimensions and the buried reducer warning are real gaps, but quick fixes at the review stage. | Pump speed, motor, loads and box size are right and traceable, and each colleague gets what they asked for. The missing overflow box dimensions and the buried pipe warning are quick fixes at the review stage. | Pump speed, motor size, weights and post loads can be relied on, and the drawing is clear. The missing overflow box dimensions and unflagged pipe offset are quick fixes at Tuesday's check; most professionals would leave more to correct. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The design, pump selection, weights and loads are sound and meet the company standard. But the drawing that the fabricator prices from leaves out the overflow box's depth, which the standard requires. The correct figures are already in the workbook.
  - Add the overflow box's depth below the lip, floor level and inside width to the drawing, in both the CAD file and the PDF. (15 minutes)
- **20 minutes** (counts). The design fits the site, meets the company limits and gives everyone their numbers. But the one sheet the fabricator prices from leaves out key overflow box sizes that the company standard requires.
  - Add the overflow box's missing depth, floor level and inside width to the drawing, using the workbook's figures, then reissue both the drawing file and the PDF. (20 minutes)
- **20 minutes**. The design, pump selection, loads and parts list hold together and are ready for checking. But the fabricator prices from this one sheet, and it omits key overflow box sizes that the company standard requires.
  - Add the overflow box's depth below the lip, floor level and inside width to the drawing, then re-plot the PDF so both drawing files match. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The drawing never gives the overflow box's depth, floor level or inside width. The company standard asks for full dimensions, and the fabricator is priced from this sheet. It should show 18 in. below the lip, floor at EL 108'-6", and 25 1/2 in. inside width. *(missing)*

Slips that would do no harm:

1. The message says the normal operating level cannot drop without failing the 45-second holding-time limit. By the workbook's own figures it can drop about 1 5/8 in. first. *(fact or figure)*

The verdict: The box fits the site, and its sizing, pump speed, motor, weights and post loads all check out, with open questions clearly flagged. The drawing leaves out the overflow box's depth, floor level and inside width, which should be added before pricing.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Pump speed, motor, post loads and box geometry all meet the standard, with live calculations and real conflicts between source documents flagged to the right people. | Pump speed, motor, box size and post loads are right, traceable through live formulas, and checked clause by clause against the company standard. | The box fits a tight site and meets every company limit, with live, traceable calculations behind the pump speed, motor size and post loads. |
| What holds it back | The drawing leaves out the overflow box's depth, floor level and inside width, which the fabricator needs to price from this one sheet. | The drawing leaves out the overflow box's depth, floor level and inside width, which the fabricator needs to price from this sheet. | The drawing omits the overflow box's depth, floor level and inside width, which the fabricator needs for pricing and the company standard requires. |
| Why this grade | The box fits the site, meets every company limit and gives each colleague the numbers they asked for. It also catches a pipe mismatch and a control problem many would miss. The missing overflow box dimensions are quickly added. | The box fits, meets the standard, and gives each colleague the numbers they asked for. It also catches a suction pipe mismatch and a make-up water problem. The missing overflow box dimensions are a quick fix at review. | Each colleague gets the numbers they asked for, and they hold up. It also catches a suction pipe mismatch and a pump flow problem many would miss. The missing overflow box dimensions are a quick fix at checking. |

<details>
<summary>1 report that did not hold when checked</summary>

- The message says the box "meets every ES-014 limit" and the Checks sheet shows 0 limits not met. But the N4 arrangement as drawn cannot meet ES-014 4.1, which requires an eccentric reducer with the flat side up. With that reducer the pump end sits 1 in. above N4, yet N4 and the pump are both at EL 102'-3". The clause-by-clause Checks list leaves this requirement out, and the drawing carries no hold or note at N4. The message does raise the conflict with Vincent.
  - Dropped: The reducer sits in Vincent's spool, N4 follows the layout as he asked, and the clash and fix are flagged in the message, Pump and Assumptions sheets.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Design flow, SG and solids reworked from the stream table: 2,158.4 gpm, 1.0676 and 10.2%. All match.
- Volumes and centroids integrated numerically at LLL, NOL and lip: 68.95, 223.03 and 246.95 cu ft. Retention is 46.4 s. All match.
- Pump duty recomputed independently: TDH 56.89 ft; speed 590.4 to 590.6 rpm from the 550, 600 and 650 curves, so 595 rpm; 56.97 hp, so a 60 hp motor. All match.
- Pump and system curve intersections at NOL, LLL and lip: 2,181, 2,108 and 2,191 gpm. The N3 make-up of 231 to 304 gpm and the 91% turndown figure are right.
- N4 size, velocity, submergence and bore-to-floor, lip head, freeboard and N5 size checked against ES-014. All pass.
- Stiffener spacing and spans checked panel by panel against Tables 3 and 4. All pass.
- Take-off lines, BOM sum, CG and lever-rule post loads reviewed. They are consistent and the drawing tables match the workbook.
- Envelope, pad edge, N5 zone, rim EL and tie points checked against M-2614-02. All fit.
- Workbook recalculated in LibreOffice: no errors and no changed values.
- DXF audited with no errors. All 44 dimensions read against the geometry, and the PDF plots at 34 x 22 in.
- Drawing content checked against ES-014 section 11: the overflow box depth and floor elevation are missing.
- Message claims checked against the calcs: the statement that NOL cannot drop is not true.

Inspector 2:

- Design flow: streams 1+2 = 1,877 gpm, SG 1.068; x 1.15 = 2,158 gpm. Matches.
- Box volume, retention, LLL-NOL, slopes and valleys recalculated: 223 cu ft, 46.4 s, 32.0 s, 50.6/67.7/47.4 deg. All match.
- N4 velocity, submergence, bore height above floor, overflow head and Table 2 outlet size all agree with ES-014.
- Pump head, speed and motor reworked from the data sheet and line list: 56.9 ft, 590.4 rpm to 595 rpm, 57.0 hp to 60 hp. Correct.
- NPSH margin of 25.1 ft at LLL checks.
- Operating-point claims check: about 2,180 gpm at NOL, 230 to 300 gpm of N3 make-up, trip below 91% of normal feed.
- Stiffener spacing and span checked panel by panel against Tables 3 and 4. All within limits; two front panels sit exactly at the limit.
- Weight take-off, CG and four post loads checked for all three cases. Totals and lever-rule loads agree; highest post is 10,514 lb against 13,000 lb. The 11,800 lb packed-overflow case also checks.
- Envelope, pad edge, N5 zone, rim elevation and tie-point coordinates checked against M-2614-02 Rev B. All fit.
- Workbook recalculated in LibreOffice: no cached value differs and formulas are live.
- DXF opened and audited clean. It uses the company border and layers, its 44 dimensions are live, and their values match the calcs. The PDF is 34 x 22 in.
- PDF viewed at 200 dpi: all views and tables can be read, and their values match the workbook.
- Eccentric reducer offset of 1 in. and the EL 102'-2" fix checked. Both are right.
- Retention margin tested: NOL can drop about 1.6 in. before reaching 45 s, so the message is wrong on this point.
- Searched the drawing for the overflow box depth or floor elevation. Neither is given.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Design flow is 2,158 gpm (4.81 cfs) at slurry SG 1.068: streams N1 and N2 total 51 stph solids and 1,800 gpm water, or 1,877 gpm of slurry, times 1.15. The N3 make-up is left out under ES-014 2.2.
   - The work **agrees**
2. Suction nozzle N4 is 12 in. (11.50 in. lined bore): 6.67 ft/s is inside the 6 to 8 ft/s limit, while 10 in. gives 9.7 and 14 in. gives 5.4. Flange face is at X 9'-3", Y 5'-0", EL 102'-3".
   - The work **agrees**
3. Minimum submergence over the N4 centerline is 3.60 ft (43.3 in.), F = 1.20, so LLL is at or above about EL 105'-10 1/4" (EL 106'-0" is a sensible round figure).
   - The work **agrees**
4. Volume from floor to NOL must be 216 to 361 ft3 (45 to 75 s). One box that works is 6'-6" x 6'-6" inside, floor EL 101'-6" with a 24 x 24 in. flat, knuckle EL 106'-11", rim EL 111'-6", lip EL 110'-5", NOL EL 109'-11". It holds about 234 ft3 (48.6 s), with back slope 50.3 deg, sides 67.4 deg and valleys 47.1 deg. A 6'-0" x 6'-0" box at the same levels falls short at about 43.6 s. Other sizes inside the envelope are acceptable if every ES-014 limit is met.
   - The work **agrees**
5. Overflow: a 4 ft lip passes 4.81 cfs at H = 0.507 ft, so the lip is at least 12.1 in. below the rim, with NOL at least 6 in. lower again. The outlet N5 is 16 in. from Table 2. Other lip lengths change H by Q = 3.33 L H^1.5.
   - The work **agrees**
6. Pump total head is about 56.5 ft of slurry with NOL near EL 109'-11": static 18.1, cyclone pressure 14.5 psi or 31.4 ft, friction 4.8 ft on 127 ft equivalent, suction 0.7, velocity head 1.5. Dividing by 0.97 gives about 58.2 ft of water.
   - The work **agrees**
7. Pump speed is 590 rpm (588.7 calculated, rounded up to the next 5; 595 if NOL is set about a foot lower). Efficiency on water is about 74 percent and brake horsepower about 45.6; divided by 0.95 and times 1.15 that is about 55, so the motor is 60 hp. At LLL the motor load is about 52 hp, still inside 60. NPSH available at LLL is about 33 ft against about 8 ft required.
   - The work **agrees**
8. Loads for the 6'-6" box, by estimate and dependent on the take-off: empty about 5,600 lb, operating about 21,200 lb, sanded about 37,500 lb (about 255 ft3 at 125 lb/ft3 plus the empty weight). The sanded CG is near X 5.3 ft, toward the pump, and Y 5.1 ft, with the heaviest post (northeast) at about 10,400 lb, under the 13,000 lb limit.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
