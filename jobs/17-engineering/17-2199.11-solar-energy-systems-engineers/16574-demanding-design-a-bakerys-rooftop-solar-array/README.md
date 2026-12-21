# Design a bakery's rooftop solar array

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Solar Energy Systems Engineers](../README.md) › demanding assignment for O\*NET task 16574

> **O\*NET task:** Design or coordinate design of photovoltaic (PV) or solar thermal systems, including system components, for residential and commercial buildings.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Lay out the largest allowable rooftop solar array on a commercial bakery, choose its racking, inverters and strings, and explain the changes from the signed contract. |
|:---|:---|
| Employer (invented) | Econ River Roofing & Solar, Inc., Orlando, FL |
| To hand over | Array plan in DXF and PDF, Excel design workbook, and two-page Word memo |
| Time a person needs from scratch | **26 hours** (three estimates: 24, 26, 29) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **DESIGN DESK WORK ORDER 26-0417-D1**
>
> **Opened:** Tuesday, September 15, 2026  
> **Requested by:** Rebecca Hall, Project Manager  
> **Assigned to:** Design Desk  
> **Reviewer:** Soo-ah Rios, PE  
> **Customer:** Lake Holden Baking Company, Orlando (Timothy Stone)  
> **Due:** Friday, September 18, 2026, end of day
>
> **Request**
>
> I need the rooftop PV layout package for the Lake Holden commissary. Survey, structural letter, pull tests and the customer's answers are all in, so go ahead.
>
> Get the most DC capacity on the roof that the customer's terms, the roof, the service and our own standard allow. Pick the racking, the inverters and the string arrangement. Place and string every module. Tell me how it ties into the existing panel and what has to change there, if anything.
>
> The modules are fixed. We hold 224 Solvane 580 W on this job and they are in the warehouse. Racking and inverters are not ordered, so those are open within the Palisade LowLine and Corriente lines.
>
> **Hand over**
>
> 1. `LHB-PV1.dxf` and `LHB-PV1.pdf`: the array plan, ARCH D, drawn on our base plan to DS-07.
> 2. `LHB-PV1_design.xlsx`: the design workbook. String schedule, electrical checks, service tie-in, roof load, attachment count, bill of materials.
> 3. `LHB-PV1_memo.docx`: cover memo to me, two pages at most. Say what we can build, how it compares with the August 5 contract and why, and list what Tim Stone has to agree to. I'll be working from it when I call him Monday, so keep it readable for someone who isn't an engineer.
>
> **Not needed**
>
> No single-line, wire sizing, energy model or pricing. Those are separate work orders.
>
> Soo-ah reviews Monday morning. The layout then goes to Wekiwa Structural, and we order racking and inverters off your bill of materials. If you have to assume something, write it down in the workbook and keep going.
>
> Files are in the job folder.
>
> R. Hall

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-09-11\_Stone\_RE\_solar\_size\_and\_roof.eml](inputs/2026-09-11_Stone_RE_solar_size_and_roof.eml) · email, 3 KB
- [2026-09-14\_Gonzales\_MAU-1\_location.eml](inputs/2026-09-14_Gonzales_MAU-1_location.eml) · email, 1 KB
- [Corriente\_CX-480\_and\_HALT-2\_datasheet.pdf](inputs/Corriente_CX-480_and_HALT-2_datasheet.pdf) · PDF, 5 KB
- [DEF\_usage\_history\_acct-4471.csv](inputs/DEF_usage_history_acct-4471.csv) · CSV table, 1 KB
- [ERR\_DS-07\_rooftop\_PV\_design\_standard\_R6.pdf](inputs/ERR_DS-07_rooftop_PV_design_standard_R6.pdf) · PDF, 8 KB
- [LHB-R1\_roof\_plan\_base.dxf](inputs/LHB-R1_roof_plan_base.dxf) · CAD drawing (DXF), 97 KB
- [LHB\_MDP\_panel\_schedule.xlsx](inputs/LHB_MDP_panel_schedule.xlsx) · Excel workbook, 6 KB
- [LHB\_attachment\_pull\_tests\_2026-08-21.xlsx](inputs/LHB_attachment_pull_tests_2026-08-21.xlsx) · Excel workbook, 6 KB
- [LHB\_site\_survey\_2026-08-19.pdf](inputs/LHB_site_survey_2026-08-19.pdf) · PDF, 7 KB
- [Palisade\_LowLine\_planning\_guide.pdf](inputs/Palisade_LowLine_planning_guide.pdf) · PDF, 6 KB
- [Solvane\_SV144-M10N\_datasheet.pdf](inputs/Solvane_SV144-M10N_datasheet.pdf) · PDF, 5 KB
- [WSG\_26-118\_roof\_capacity\_letter.pdf](inputs/WSG_26-118_roof_capacity_letter.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LHB-PV1.dxf](output/LHB-PV1.dxf) · CAD drawing (DXF), 470 KB
- [LHB-PV1.pdf](output/LHB-PV1.pdf) · PDF, 1.5 MB
- [LHB-PV1\_design.xlsx](output/LHB-PV1_design.xlsx) · Excel workbook, 97 KB
- [LHB-PV1\_memo.docx](output/LHB-PV1_memo.docx) · Word document, 39 KB

LHB-PV1.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="LHB-PV1.dxf, page 1" width="420"></a>

LHB-PV1.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="LHB-PV1.pdf, page 1" width="420"></a>

LHB-PV1\_memo.docx:

<a href="preview/3.webp"><img src="preview/3.webp" alt="LHB-PV1_memo.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Rebecca,
>
> The Lake Holden layout package is done. We can build **200 modules, 116.0 kW DC, on two Corriente CX-40-480 inverters (80 kW AC)**. The racking is Palisade LL-5A, attached, at 5 degrees. The August 5 contract had 224 modules and 100 kW AC.
>
> **What changed from the contract**
> - **Duke:** Florida counts 85% of the panel nameplate for Tier 2, not the inverter rating. The contract comes to 110.4 kW, which is Tier 3. This design is 98.6 kW.
> - **Ballast:** The lightest ballasted system weighs 5.0 psf and Wekiwa allows 3.0. That means about 390 attachments through the membrane.
> - **Tilt:** The best 10 degree layout I found holds 168 modules, so I used 5 degrees.
> - **Main panel:** It stays, but the main breaker's rating plug goes from 400 A to 350 A. The solar goes on a new 125 A breaker at the bottom of the panel, where the dock heaters are now. The dock heaters move to an open position.
>
> Tim Stone has to agree to each of these, plus a Sunday shutdown. Page 2 of the memo is set up for your call, with what happens if he says no to each one.
>
> **Before you call or order**
> 1. The 85% rule (PSC Rule 25-6.065) is not in the job folder; I used it from my own knowledge. Please have someone confirm it with Duke before Monday if you can. The design stays the same either way, because the panel and the string lengths also stop us at 200.
> 2. Hold the racking and inverter orders until Soo-ah releases the layout, Wekiwa has seen it, and Tim agrees.
> 3. Don't promise Tim the roof warranty carries on. The warranty desk needs its form and ten working days first.
>
> **For Soo-ah**
> - **Run NE5:** It has only about 1/4 in to spare against the RTU-3 shadow line. The crew should set it out first.
> - **Pull test 11:** It read low, with light rust on the deck, and it sets the attachment count for the whole roof. Wekiwa should look at that spot.
> - **Main breaker load:** The load comes to about 335 A on the 350 A plug, so there is little room for anything else large.
>
> The capped curb can stay. The other assumptions are on the last sheet of the workbook. I left "Drawn" blank on the title block for you to fill in.
>
> Files are in output/:
> - LHB-PV1.dxf
> - LHB-PV1.pdf
> - LHB-PV1_design.xlsx
> - LHB-PV1_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I checked the layout, shading, electrical limits, roof loads and counts against the job files, and they hold. The misstated small clearance changes nothing: that row is still unshaded and already flagged to be set out first.
- **Nothing** (counts). Every module position, electrical limit, roof load and count I rechecked holds. The memo is ready for Monday's call. The misquoted quarter inch changes nothing: the panels are still unshaded and the crew is told to start there.
- **Nothing**. All 200 panels fit the roof, shade, weight and electrical limits when checked independently. The memo is ready for the customer call. The slightly misstated shadow gap changes nothing, since the crew is already told to set that row first.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The drawing, workbook and message say module run NE5 clears the shadow of rooftop unit RTU-3 by about 1/4 inch. The real clearance is about 0.1 inch. The run is still out of the shadow, and the advice to set it out first still holds. *(fact or figure)*

The verdict: A sound, complete package: 200 modules fit the roof, shade, weight, electrical and Duke limits, and the memo is ready for the customer call. The only error found is a slightly overstated shadow clearance for one row, which still passes.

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
| What it does best | It finds every limit on the job, from Duke's 85% rule to the breaker plug, and turns them into one buildable 200-module layout. | It finds every limit that breaks the signed contract and still delivers a fully placed, strung and checked 200-module layout. | It finds every limit on the job, including Duke's 85% rule missing from the folder, and turns them into one buildable 200-module layout. |
| What holds it back | The tightest module run clears the RTU-3 shadow by about 0.1 inch, not the 1/4 inch stated, leaving almost no setting-out tolerance. | One module run clears a shadow line by about 0.1 inch, less than stated, and the single drawing sheet is dense with small tables. | The tightest module run clears a shadow line by about 0.1 inch, not the 1/4 inch stated, leaving almost no setting-out tolerance. |
| Why this grade | The layout meets the utility, roof, panel and shading limits, several of which many designers would miss. The memo gives the manager a ready script for her customer call. The only confirmed error is harmless. | It catches the utility size rule, roof weight limit, weak pull test and main breaker problem that many would miss, then gives the manager a clear call sheet. The only confirmed slip is harmless. | The size, racking, inverters and panel changes all hold up against the job files. The memo gives the manager a clear call sheet with fallbacks. Most professionals would miss at least one of these traps; the only slip is harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read all 200 module outlines, tags and layers from the DXF: true size, closed, one tag each, and all match the Modules sheet.
- Checked the module outlines against the perimeter, fire paths, closed bay 4-5 and all 21 roof items using survey and MAU-1 positions: no violations.
- Rebuilt the 21 December 9:00 to 15:00 shadows with the 15 degree rotation, parapets included: no module is shaded, but the stated margin at NE5 is wrong.
- Checked row pitch, gaps, minimum run length and the 1 ft block offset: all pass.
- Recounted wind zones (70/64/66), 46 runs, Class III and attachments (390, order 402): correct.
- Recomputed cold and hot string voltage, MPPT and HALT-2 currents, HALT-2 pairing and DC/AC ratio: correct.
- Recomputed demand with power factor (June governs, 225.1 A), load (326 and 335 A), 350 A plug, 120% bus rule (470 of 480 A) and 125 A breaker at the bottom of the bus: correct.
- Checked the Tier 2 test (98.6 kW against 110.4 kW for the contract) and other inverter sets: 200 modules is the most that fits.
- Packed the roof independently at 10 degrees: 175 modules raw, which falls to 168 with strings of 16 or 18 per roof area. This supports the memo's 168.
- Recalculated the workbook in LibreOffice: no values changed and no errors.
- Checked roof load (2.34 psf), ballast weights, bill of materials, yields, the October 18 date and the inverter wall location: correct.
- Viewed the PDF sheet (36 x 24) and both memo pages: readable, with the required title block and content, and the memo is within two pages.

Inspector 2:

- System size worked out independently: Tier 2 at 85% of DC gives 202 modules at most. Even strings of 16 or 18 on six MPPTs, inside the bus limit, give 200. Matches.
- Inverter sets: only two CX-40 reach 200 modules within 104 A of output. The other seven sets in the Options sheet recalculate correctly.
- String voltages: 982.5 V cold and 600/675 V hot. MPPT current 27.04 A, Isc x 1.25 35.9 A, DC/AC 1.45. All match and pass.
- Service: June 2026 kVA (187.2) governs. Load is 334.7 A with oven and MAU-1. 350 A plug plus 120.25 A is 470.25 A against 480 A. 125 A solar breaker at the far end of the bus. All right.
- DXF: 200 closed module polylines at 7.474 x 3.72 ft, 200 string tags, every position matches the workbook Modules sheet.
- Clear distances to all 21 roof items, perimeter, both centre paths, hatch path and closed bay 4-5 measured from the DXF: no breach.
- Shadows from 9:00 to 15:00 on 21 December rebuilt for every item and the parapets, with the 15 degree rotation: no module in shadow.
- Row pitch, runs of at least two, block spacing, strings staying on one side of the paths, and HALT-2 pairing of string neighbours: all pass. Five devices join modules in neighbouring rows, as stated.
- Attachments: pull-out Class III at 430 lb. Zones 70/64/66 plus 92 run ends gives 390, order 402. Matches.
- Roof load 2.22 to 2.34 psf against 3.0 psf. Ballast minimum 5.0 psf is correctly ruled out.
- 10 degree option repacked with my own row-packing routine: 175 modules raw with the curb out, which comes to 168 once strings are set. Supports the memo.
- Workbook recalculated in LibreOffice: no value changed and all checks stay OK.
- Memo: two pages, figures agree with the workbook, October 18 date is right, contract figures match the September 10 email.
- PDF is one 36 x 24 in sheet, legible. Title block carries the DS-07 items.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. COORDINATES: feet from the inside southwest corner of the parapet, x to plan east (0-192), y to plan north (0-92). Gridlines 1-9 are 24 ft apart, A-E 23 ft apart. SIZE: Tier 2 gross rating = 0.85 x DC, at most 100 kW, so DC is at most 117.65 kW = 202 modules. HALT-2 needs even strings. 18 is the longest (19 cold = 1,037 V at -0.6 C). 16 is the shortest even length (14 hot = 525 V, under 550 V; 15 is odd). Solar output is limited to 80% of (480 - 350) = 104 A, or 86.5 kW. In the CX-480 range only two CX-40 (80 kW, 6 MPPTs, 12 strings) gives enough inputs. 50+30 gives 10 strings, at most 180 modules. With equal strings on each MPPT, twelve strings total a multiple of 4, so 200 is the most at or under 202. Eleven strings give at most 198. So 200 = 8 strings of 16 + 4 of 18 = 116.0 kW DC, rated 98.6 kW. Each inverter carries 100 modules, 58.0 kW, ratio 1.45 (limit 1.50). SERVICE: June 2026, 166.2 kW / 0.888 = 187.2 kVA = 225.1 A, x 1.25 = 281.4 A. Oven 33.7 A (42.1 A at 125%). Air unit 11.2 A (its MCA already includes the margin). Total 326.3 A, or 334.7 A with the oven at 125%. Either is accepted. July gives 182.1 kVA and 273.8 A at 125%. 350 A plug: 350 + 120.3 = 470.3 A, at or under 480 A. Two 50 kW units: 350 + 150.3 = 500.3 A, fails. With the main at 400 A only 64 A (53 kW) of solar could connect. Circuits 37-42 at the bottom are occupied. Dock heaters (38-40-42, 30 A) are easiest to move to 8-10-12, or CU-1 (37-39-41) can move. The oven and air unit also need places: 13-15-17 and the spare at 20-22-24. Each inverter: 48.1 x 1.25 = 60.1 A, so a 70 A breaker. Changing the plug needs the main off, a Sunday with three weeks' notice, and the utility seal may be involved. RACKING: LL-5A. LL-5B is 5.0/6.7/9.4 psf and LL-10B 6.1/8.3/11.7 psf at 140 mph, against 3.0 psf. With the best row positions found, 10 degrees holds about 175 modules before string rules and about 168 after. 200 x 0.58 x 1,452 = 168,400 kWh. 175 x 0.58 x 1,478 = 150,000 kWh. KEEP-OUTS: perimeter x&lt;4, x>188, y&lt;4, y>88. Paths x 94-98 and y 44-48. Closed bay x 72-96. Equipment boxes with clearance: RTU-1 x 19-37, y 10-23.5; RTU-2 inside closed bay; RTU-3 x 119-135, y 55-68; RTU-4 x 31-47, y 55-68; RTU-5 x 153-167.5, y 17-28.5; CU-1 x 161-179, y 67-77; GF-1 and GF-2 x 51-71, y 26-39; FL-1 x 107-114, y 11-18; MAU-1 x 123-138, y 16-28; SK-1 x 6-18, y 52-64; SK-2 x 174-186, y 49-61; RH-1 inside closed bay; drains RD-1 x 35-38, y 41-44; RD-2 x 145-148, y 41-44; RD-3 x 23-26, y 85.5-88.5; RD-4 x 149-152, y 85.5-88.5; vents 1 ft around (44,24), (108,76), (176,34). AC-1 (x 111-118, y 31-38) may be removed on the owner's written OK, and the memo or plan should say so if it is built over. SHADOWS: per foot of height above the 1 ft module plane, in plan directions: 9:00 = 1.20 west, 2.12 north. Noon = 0.33 east, 1.24 north. 15:00 = 2.10 east, 1.24 north. South parapet (2.5 ft effective) shades to y = 5.3. West parapet shades to x = 5.3. East parapet shades 3.0 ft, inside the perimeter. RTU-1 h'=5.0 ft: 9:00 tip shifts 6.0 W, 10.6 N; 15:00 tip shifts 10.5 E, 6.2 N; overall x 16.0-44.5, y to 31.1; RTU-2 h'=6.0 ft: 9:00 tip shifts 7.2 W, 12.7 N; 15:00 tip shifts 12.6 E, 7.4 N; overall x 72.8-99.6, y to 49.7; RTU-3 h'=4.5 ft: 9:00 tip shifts 5.4 W, 9.6 N; 15:00 tip shifts 9.5 E, 5.6 N; overall x 116.6-141.5, y to 74.6; RTU-4 h'=4.5 ft: 9:00 tip shifts 5.4 W, 9.6 N; 15:00 tip shifts 9.5 E, 5.6 N; overall x 28.6-53.5, y to 74.6; RTU-5 h'=3.5 ft: 9:00 tip shifts 4.2 W, 7.4 N; 15:00 tip shifts 7.4 E, 4.3 N; overall x 151.8-171.9, y to 32.9; CU-1 h'=4.0 ft: 9:00 tip shifts 4.8 W, 8.5 N; 15:00 tip shifts 8.4 E, 5.0 N; overall x 159.2-184.4, y to 82.5; GF-1 h'=2.5 ft: 9:00 tip shifts 3.0 W, 5.3 N; 15:00 tip shifts 5.3 E, 3.1 N; overall x 53.0-64.3, y to 39.3; GF-2 h'=2.5 ft: 9:00 tip shifts 3.0 W, 5.3 N; 15:00 tip shifts 5.3 E, 3.1 N; overall x 60.0-71.3, y to 39.3; FL-1 h'=6.0 ft: 9:00 tip shifts 7.2 W, 12.7 N; 15:00 tip shifts 12.6 E, 7.4 N; overall x 102.8-123.6, y to 27.7; RH-1 h'=0.2 ft: 9:00 tip shifts 0.2 W, 0.4 N; 15:00 tip shifts 0.4 E, 0.2 N; overall x 75.8-79.4, y to 82.9; MAU-1 h'=4.5 ft: 9:00 tip shifts 5.4 W, 9.6 N; 15:00 tip shifts 9.5 E, 5.6 N; overall x 120.6-144.5, y to 34.6; VTR-1 h'=0.5 ft: 9:00 tip shifts 0.6 W, 1.1 N; 15:00 tip shifts 1.1 E, 0.6 N; overall x 43.4-45.6, y to 25.6; VTR-2 h'=0.5 ft: 9:00 tip shifts 0.6 W, 1.1 N; 15:00 tip shifts 1.1 E, 0.6 N; overall x 107.4-109.6, y to 77.6; VTR-3 h'=0.5 ft: 9:00 tip shifts 0.6 W, 1.1 N; 15:00 tip shifts 1.1 E, 0.6 N; overall x 175.4-177.6, y to 35.6. The shadow is the box swept along the curve through those tips, so the overall rectangle is larger than the real shape and modules may sit in its corners. PROOF THAT 200 FITS (one valid layout, 5 degrees, 4.40 ft minimum pitch, 7.54 ft module spacing, y is the south edge of the row): SW (36): y=6.25: 8 from x=5.3; y=13.45: 4 from x=41.1; y=17.85: 3 from x=44.5; y=22.25: 3 from x=45.6; y=31.45: 6 from x=5.3; y=35.85: 6 from x=5.3; y=40.25: 3 from x=5.3 and 3 from x=38.0 | SE (52): y=7.25: 11 from x=98.0; y=12.25: 9 from x=114.3; y=18.25: 2 from x=167.8; y=22.65: 2 from x=171.9; y=27.05: 2 from x=171.9; y=31.45: 2 from x=99.6 and 2 from x=134.2; y=35.85: 11 from x=99.6; y=40.25: 6 from x=99.6 and 5 from x=148.0 | NW (48): y=48.25: 8 from x=5.3; y=53.05: 3 from x=47.0; y=57.45: 3 from x=49.4; y=62.25: 2 from x=53.5; y=66.65: 3 from x=5.3 and 2 from x=53.5; y=71.05: 3 from x=5.3 and 3 from x=44.1; y=75.45: 8 from x=5.3; y=79.85: 8 from x=5.3; y=84.25: 5 from x=33.5 | NE (64): y=48.05: 10 from x=98.0; y=52.45: 2 from x=98.0 and 5 from x=135.0; y=56.85: 2 from x=98.0 and 5 from x=136.4; y=62.25: 2 from x=98.0 and 5 from x=141.5; y=66.65: 2 from x=98.0 and 2 from x=141.5; y=71.05: 2 from x=98.0 and 3 from x=132.1; y=75.45: 6 from x=109.6; y=79.85: 8 from x=98.0; y=84.25: 6 from x=98.0 and 4 from x=152.0. Strings: SW two of 18; SE two of 18 and one of 16; NW three of 16; NE four of 16, each made of neighboring modules. Any other arrangement that meets the rules is equally good. Other quadrant splits also work. The roof holds about 209 modules at 5 degrees before string rules. ATTACHMENTS for that layout: 69 modules in zone 1', 68 in zone 1, 63 in zone 2, 44 runs. 69 + 102 + 126 + 88 = 385, or 397 with 3% extra. Dead load = (200 x 71.5 + 385 x 1.9) / (200 x 33.2 sq ft) = 2.27 psf. A different layout gives a different count. Check it against the worker's own plan. ACCEPTABLE ALTERNATIVES: 198 modules with one MPPT carrying a single string is sound and earns partial on c2 only. Conservative checks at the record low of -7.2 C still allow 18 modules (998 V). Output-limiting controls under NEC 705.13 may be mentioned as an option, but the inverter datasheet rules out resetting the output in the field, so 350 A remains the practical answer.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Tier 2 limit. The salesman's email in the Stone thread equates two 50 kW inverters with 100 kW. Florida rule 25-6.065 rates inverter systems at 0.85 x DC nameplate, so 129.92 kW DC rates 110.4 kW. No file says this. A professional caps the array at 117.6 kW DC and tells the owner why the contract size cannot be built.
- Even strings. The shutdown device datasheet (installation notes) needs two modules on every device, so string lengths must be even. The voltage checks then leave only 16 and 18. The natural choice of 12 strings of 17 is wrong twice: it is odd, and its 204 modules rate 100.6 kW, over Tier 2.
- Panel capacity. The survey, panel schedule, utility history and two emails must be joined with NEC 705.12 and 220.87. A 400 A main leaves room for only 64 A of solar output. The owner will not replace the panel and no tap can be made ahead of the main. The way through is a 350 A rating plug, proven against the worst kVA month plus the oven and air unit. Forgetting the new loads or the 125% points wrongly to 300 A.
- Ballast against roof load. The owner wants no holes. The structural letter's 3.0 psf with the racking guide's 140 mph line rules out ballast in every zone, so the owner's preference has to give way and he must be told why.
- Tilt against count. The owner wants 10 degrees. Its 5.20 ft pitch fits one or two fewer rows per quadrant, so the array falls well short of 200. The lower tilt gives more energy overall.
- Shade on a rotated building. Plan north is 15 degrees west of true north (arrow on the DXF). A flat setback on all sides of every unit leaves room for far fewer than 200 modules. Turning the shadows the wrong way shows more space than exists and puts modules in shade. The right answer uses sun positions turned to plan directions.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | System size is limited using Florida's gross power rating rule: DC nameplate times 0.85, at most 100 kW. | States that Tier 2 is judged on 0.85 x DC nameplate, not on inverter AC nameplate. Gives the cap as about 117.6 kW DC, or 202 modules of 580 W. Shows that the contract's 129.92 kW DC rates about 110.4 kW and is Tier 3. Final design rates 100 kW or less (200 modules = 98.6 kW). |
| c2 | 8 | The design reaches 200 modules (116.0 kW DC), and that many are really drawn. | 200 modules counted on the plan, with the same 200 in the workbook and memo. 200 is the most that the Tier 2 cap, even string lengths and equal strings on each MPPT allow. |
| c3 | 10 | No module sits in a fire path, equipment clearance, the closed bay, or the future air unit's space. | Zero conflicts with the list under KEEP-OUTS in the answers. This includes x = 72 to 96 (no load reserve), the paths at x = 94 to 98 and y = 44 to 48, and MAU-1 at x 126-135, y 19-25 plus 3 ft, which appears only in an email. Items missing from the base plan (RTU-5, GF-2, FL-1, larger RTU-3) are respected. |
| c4 | 10 | Modules stay out of shadows worked from real sun positions and the building's 15 degree rotation. | Uses December 21, 9:00 to 15:00 solar, sun about 22.3 degrees high at both ends. Shadows lean the right way on plan: long to the north and slightly west at 9:00, long to the east and less to the north at 15:00 (see SHADOWS). South rows start at y = 5.3 ft or more and west rows at x = 5.3 ft or more. No module falls in a shadow. |
| c5 | 9 | Strings have 16 or 18 modules, stay in one roof quadrant, and share an MPPT only with equals. | All strings are 16 or 18 long, because each shutdown device needs two modules and other even lengths fail the voltage checks. None crosses a fire path. Modules of a string are neighbors that could be wired in sequence. Strings sharing an MPPT match. Tags on the plan agree with the schedule. Usual answer: eight of 16 and four of 18. |
| c6 | 9 | Chooses attached 5 degree racking over the owner's ballasted 10 degrees, and proves both reasons with numbers. | Selects LL-5A. Ballasted weighs 5.0 to 9.4 psf at 5 degrees and 6.1 to 11.7 psf at 10 degrees in 140 mph wind, against a 3.0 psf limit, so it fails in every zone. 10 degrees fits about 175 modules or fewer, so the 1.8% better yield per kW does not make up for at least 12% less capacity. Compares annual energy, about 168 MWh against 150 MWh or less. |
| c7 | 11 | Shows the main breaker must drop to 350 A and that this still carries the building's future load. | Takes the worst month in kVA, June 2026 (166.2 kW at 88.8% = 187.2 kVA = 225 A), not July, which has the highest kW. Applies 125% (281 A), then adds the 28 kW oven (34 A, or 42 A at 125%) and the air unit (11.2 A). Total is about 326 to 335 A. 350 A works, 300 A does not, and 400 A leaves too little room for solar. |
| c8 | 8 | Two 40 kW inverters pass the 120% busbar rule, with the solar breaker at the bottom of the panel. | Two CX-40-480 (80 kW AC, 96.2 A). 1.25 x 96.2 = 120.3 A, plus 350 = 470.3 A, under 480 A (120% of the 400 A bus). 125 A solar breaker at the end away from the main, where an existing load must be moved to a free space. Says that a tap ahead of the main is not possible here. |
| c9 | 3 | Cold and hot string voltages and MPPT current are calculated correctly. | 18 modules cold: about 982 V at -0.6 C, or 998 V at the record -7.2 C, under 1000 V. 19 would exceed it. 16 modules hot at 68.4 C: about 600 V, above 550 V. Two strings per MPPT: 2 x 14.35 x 1.25 = 35.9 A, under 40 A. |
| c10 | 5 | Attachment count uses pull-out Class III, counted by roof zone, plus run ends; dead load is about 2.3 psf. | Design value is 430 lb (lowest test 860 / 2, which is below the mean 1,412 / 3 = 471), so Class III. Count = 1.0, 1.5 and 2.0 per module in zones 1', 1 and 2, plus two per run, matching the worker's own plan. About 350 to 430 in total. Dead load about 2.2 to 2.4 psf, under 3.0. |
| c11 | 3 | The bill of materials could be ordered from and agrees with the plan. | 200 modules from stock (24 left over), 100 HALT-2 devices, two CX-40-480, LL-5A racking for 200, attachments with 3% extra, two 70 A inverter breakers (60.1 A is just over 60), 125 A solar breaker, 350 A rating plug, AC combiner, and a lockable AC disconnect near the utility meter. |
| c12 | 5 | The memo tells the manager plainly what changed from the contract and what the owner must agree to. | Gives 224 to 200 modules, 129.92 to 116.0 kW DC and 100 to 80 kW AC, with the reason for each in plain words. Lists the owner's decisions: smaller system and contract change, holes through the roof, 5 degrees, the smaller main with little spare left for new load (roughly 15 to 25 A), and the Sunday shutdown. Two pages or less. |
| c13 | 3 | Warns that the 2014 roof will wear out before the solar array does. | Says that the roof is about 12 years old with warranty ending November 2034, while the array should last 25 years or more. The owner should expect to remove and reset it, or plan the re-roof. Also asks for the membrane manufacturer's approval before any attachment goes in. |
| c14 | 5 | The array plan looks like a professional sheet an installer could build from. | ARCH D at 1 in = 10 ft on the base plan. Modules true size (7.47 x 3.72 ft). String tags readable and not overlapping. Strings easy to tell apart. Clear areas and shadows outlined. Enough dimensions to set out the rows. Inverters shown on the clear north wall (x 65.5 to 104). Title block and legend complete. PDF matches DXF. |

Fatal mistakes:

- The design is over 117.6 kW DC (more than 202 modules), so it falls in Tier 3, which the owner said ends the project.
- Ballasted racking is specified, or the array is placed on the bay between gridlines 4 and 5, so the roof structure is overloaded.
- The solar is connected to the panel with a busbar sum over 480 A, for example 80 kW or more with the main left at 400 A.
- There is no scaled plan showing the individual modules, so nothing can be checked or built.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
