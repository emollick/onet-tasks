# Design the Eastbrook warehouse rooftop solar array

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Solar Energy Systems Engineers](../README.md) › everyday assignment for O\*NET task 16574

> **O\*NET task:** Design or coordinate design of photovoltaic (PV) or solar thermal systems, including system components, for residential and commercial buildings.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Lay out a 275 kW solar array on a warehouse roof in Birmingham and size its strings, ballast and material order. |
|:---|:---|
| Employer (invented) | Ensley-Moore Roofing & Envelope Co., Birmingham, AL (commercial roofing contractor, about 1,100 staff) |
| To hand over | Roof array layout drawing (DXF and PDF) and Excel design workbook |
| Time a person needs from scratch | **20 hours** (three estimates: 18, 20, 20) |
| Left for a person after the AI | **35 minutes**, so 97.1% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 35 minutes, 35 minutes, 40 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 25 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#26-0418-eastbrook-pv**
>
> **Brandon Huang** · Tue Jun 9, 8:12 AM  
> Eastbrook Restaurant Supply is signed and the reroof is dried in. Need the roof array design from you by end of day Thursday so it goes out with the permit set.
>
> **Brandon Huang** · 8:14 AM  
> Two things back:
> 1. PV-101, the roof array layout, as a DXF on top of Bobby's survey plus a 24x36 PDF plot. Every module drawn, key setbacks and pathways dimensioned, modules marked by inverter and string number.
> 2. An Excel workbook with the string sizing, the inverter and string schedule, ballast and roof load by subarray, and the material takeoff in order quantities.
>
> **Brandon Huang** · 8:15 AM  
> Contract size, climate data, layout rules and order rules are all on the design input sheet. Module, inverter and racking are locked, cut sheets attached. You pick string length, row spacing and where the array goes.
>
> **Kevin Hernandez** · 8:21 AM  
> Walkway pad and drains on the survey are final, my crew has already welded the pad down. Please don't move it.
>
> **Brandon Huang** · 8:22 AM  
> Doug McCoy's roof letter is in there too. Stay off the 1974 end. He seals off your layout and block count, so show the ballast count by zone.
>
> **Piotr Wells** · 8:30 AM  
> I've got the one-line, conduit and wire sizing. I just need your string count and modules per string for each inverter, and which MPPT each string lands on.
>
> **Brandon Huang** · 8:31 AM  
> Richard reviews Friday morning. Files:
> - 26-0418_design_input_sheet.docx
> - 26-0418_roof_survey.dxf and .pdf
> - 26-0418_rooftop_schedule.xlsx
> - McCoy_Hartwell_roof_capacity_letter.pdf
> - Corvane_CV-580_module_datasheet.pdf
> - Halden_HP-50K-480_inverter_datasheet.pdf
> - Keystay_BR10_racking_design_guide.pdf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [26-0418\_design\_input\_sheet.docx](inputs/26-0418_design_input_sheet.docx) · Word document, 38 KB
- [26-0418\_roof\_survey.dxf](inputs/26-0418_roof_survey.dxf) · CAD drawing (DXF), 90 KB
- [26-0418\_roof\_survey.pdf](inputs/26-0418_roof_survey.pdf) · PDF, 174 KB
- [26-0418\_rooftop\_schedule.xlsx](inputs/26-0418_rooftop_schedule.xlsx) · Excel workbook, 8 KB
- [Corvane\_CV-580\_module\_datasheet.pdf](inputs/Corvane_CV-580_module_datasheet.pdf) · PDF, 43 KB
- [Halden\_HP-50K-480\_inverter\_datasheet.pdf](inputs/Halden_HP-50K-480_inverter_datasheet.pdf) · PDF, 41 KB
- [Keystay\_BR10\_racking\_design\_guide.pdf](inputs/Keystay_BR10_racking_design_guide.pdf) · PDF, 45 KB
- [McCoy\_Hartwell\_roof\_capacity\_letter.pdf](inputs/McCoy_Hartwell_roof_capacity_letter.pdf) · PDF, 41 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-0418\_PV-101\_roof\_array\_layout.dxf](output/26-0418_PV-101_roof_array_layout.dxf) · CAD drawing (DXF), 1.2 MB
- [26-0418\_PV-101\_roof\_array\_layout.pdf](output/26-0418_PV-101_roof_array_layout.pdf) · PDF, 1.6 MB
- [26-0418\_PV\_design\_workbook.xlsx](output/26-0418_PV_design_workbook.xlsx) · Excel workbook, 72 KB

26-0418\_PV-101\_roof\_array\_layout.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="26-0418_PV-101_roof_array_layout.dxf, page 1" width="420"></a>

26-0418\_PV-101\_roof\_array\_layout.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="26-0418_PV-101_roof_array_layout.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Brandon, PV-101 is ready for Richard's Friday review, as a DXF on Bobby's survey and a 24x36 plot at 1" = 10'. The workbook goes with it. The array is 476 modules, 276.08 kW DC, one module over the contract minimum. It stays off the 1974 end and misses the pad, drains and every setback.
>
> **Piotr: strings**
> - There are 28 strings of 17 modules, seven per inverter (69.02 kW each).
> - On every inverter, strings 1 and 2 land on MPPT-1 and strings 3 and 4 on MPPT-2. Strings 5, 6 and 7 land on MPPT-3, 4 and 5.
> - String voltage is 961.7 V at -11 °C, against the 1000 V limit.
> - 15 strings sit south of the walkway, so their home runs cross the walkway and the gas main. One of them, 4-7, feeds INV-4 from the southwest array.
>
> **Doug: ballast**
>
> | | Modules | Blocks |
> |---|---|---|
> | Field, interior | 146 | 146 |
> | Field, array edge | 211 | 422 |
> | Roof edge, interior | 37 | 74 |
> | Roof edge, array edge | 82 | 246 |
> | **Total** | **476** | **888** |
>
> - The highest subarray average is 4.31 psf (limit 5.0). The highest load under one module is 4.75 psf (limit 5.5).
> - Blocks by subarray are on the drawing and in the workbook. Conduit weight is not included.
>
> **Order quantities**
> - 14 module pallets
> - 4 inverters
> - 25 boxes of rapid shutdown devices
> - 23 bundles of KB-T10-14 trays
> - 25 bundles of wind deflectors
> - 12 packs of slip sheets
> - 11 cubes of block
>
> **Check before it goes out**
> 1. **The southwest array has no slack.** It can move about 1 1/2 in north or south before it hits a skylight clearance or vent shade. Kevin should set it out first. The roof has only six spare module positions, all on the east side.
> 2. **Deliveries need at least two drops.** Doug allows one pallet per bay at a time. I counted block cubes as pallets, which makes 25 loads for 15 bays.
> 3. **Row shade is clear on a level roof.** The 58 in row pitch leaves 14.0 in between rows, and 13.5 in is needed. Where the roof falls north, expect a sliver of shade for about 5 minutes at each end of the 10:00 to 14:00 window. The next wider spacing did not fit the contract size in any layout I tried.
> 4. **Hatch rail height is my assumption.** The schedule doesn't give it, so I used 3.5 ft above the hatch for shade. The nearest module to the north is well clear.
>
> "Drawn by" and Richard's review date are blank for you to fill in. I shifted some survey labels so they read clear of the modules; the survey linework is unchanged.
>
> Files are in output/:
> - 26-0418_PV-101_roof_array_layout.dxf
> - 26-0418_PV-101_roof_array_layout.pdf
> - 26-0418_PV_design_workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 35 minutes | 1 | 2 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Panel count, wiring groups, clearances, roof weight and order quantities all check out, and drawing and workbook agree. The few minutes of slight shade and the undercounted spare positions change nothing anyone will build, order or approve.
- **Nothing** (counts). The layout, wiring groups, ballast counts, roof loads and order quantities agree with each other and meet the limits checked. The overstated shade note and missed spare positions would not change what anyone builds, orders or approves.
- **Nothing**. Panel count, wiring groups, clearances, ballast and order quantities all check out against the rules supplied. The brief winter shade sliver is disclosed in the workbook, and the undercounted spare positions change nothing being built or ordered.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The drawing says no panel is shaded from 10:00 to 14:00 on December 21. The workbook admits that rows on north-sloping roof get a sliver of shade for about five minutes at each end. The drawing should state that exception. *(wording)*
2. The workbook says only six spare panel positions meet every rule. Two more, at the southwest corner of the northwest array, also qualify, so there are eight. The issued layout is unaffected. *(fact or figure)*

The verdict: A sound, permit-ready design: the 476-panel layout, wiring, ballast, roof loads and order quantities all check out against the source files. The only faults are a shade note that omits a tiny exception and an undercount of spare panel positions.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | about the same | better |
| What it does best | Every one of 476 modules is drawn, tagged by string and ballast count, and tied to a live workbook that checks every clearance and load limit. | Fits 476 modules on a crowded roof within every setback, shade, voltage and load limit, with each clearance measured and shown. | It fits 476 modules on a crowded roof within every fire, structural, shade and electrical limit, and checks each clearance against the issued drawing. |
| What holds it back | The drawing states no shade at all from 10 to 2, while the workbook admits a brief sliver on north-sloping roof. | The drawing states no shade from 10:00 to 14:00 without the brief north-slope exception that the workbook admits. | The drawing states no shade from 10:00 to 14:00 without the small exception the workbook admits for rows on north-sloping roof. |
| Why this grade | The layout fits a crowded roof, meets contract size, voltage, fire, wind and weight limits, and gives the electrician, structural engineer and buyer exactly what each needs. The only slips are small wording points. | The layout meets the contract size and all roof, fire and electrical rules, and the drawing and workbook agree. Every person waiting on it gets what they need. The two slips found change nothing that would be built or ordered. | The drawing and workbook agree, meet the contract size and every limit, and give the structural engineer, electrician and buyer what each needs. The two known slips are harmless. Most professionals would check and document less. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Panel positions, clearances, wiring groups, roof loads and order quantities all check out against the rules. The spare-position, brief-shade and pipe-crossing slips are minor, the shade is disclosed in the message, and none changes what gets built or ordered.
- **Nothing** (the middle answer). The layout, wiring schedule, roof loads and order quantities are sound and meet the limits. The flaws are small: the message already discloses the brief shade, and the spare-panel and pipe-crossing remarks don't change the design.
- **Nothing**. Layout, clearances, block counts, roof loads, string sizing and order quantities all check out. The brief edge-of-window shade is disclosed in the message, and the spare-position and pipe-routing slips do not change what gets built or ordered.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **35 minutes**. Recheck every empty panel position against the clearance, shade and roof-load rules, then correct the count and locations in the workbook's clearance note and the message.
- **35 minutes** (counts). Recheck every open spot on the drawing against the clearance, shade and racking rules, then correct the spare-position count and locations in the workbook note and the message.
- **40 minutes**. Recheck every open spot against clearance, shade, run-length and load rules, then correct the spare count, locations and 'all on the east side' wording in the workbook note and message.

### Confirmed mistakes

Mistakes that matter:

1. The message and workbook say only six spare panel positions exist, all on the east side. At least ten meet every rule, including two in the northwest array. With the job one panel over the contract minimum, the crew's fallback list is incomplete. *(fact or figure)*

Slips that would do no harm:

1. The permit drawing says flatly that no panel is shaded from 10:00 to 14:00 on December 21. The designer's own workbook says rows get about five minutes of slight shade at each end where the roof slopes north. The drawing should say so. *(wording)*
2. The electrician is told all 15 strings south of the walkway must cross the gas pipe. The pipe stops short of the roof's east side, so the seven southeast strings can be routed around its end. *(fact or figure)*

The verdict: A sound, complete design: panel count, wiring, spacing, setbacks, ballast and order quantities all check out, and drawing and workbook match. The main flaw is an undercount of spare panel positions; a shade note and a gas-pipe remark are also slightly overstated.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It fits a contract-size array on a crowded roof within every setback, voltage and load limit, with each panel labelled by string and ballast. | It fits 476 panels on a crowded roof within every clearance, and the drawing, string schedule, ballast counts and order quantities all agree. | All 476 modules fit a crowded roof within every setback, and drawing, string schedule, ballast counts and order quantities agree with each other. |
| What holds it back | It says only six spare panel positions exist when at least ten do, so the crew's fallback list is incomplete on a tight job. | It says only six spare panel positions exist when at least ten do, and the drawing's no-shade note ignores slight shade on sloped areas. | It undercounts spare panel positions, and the permit drawing claims no shade although the workbook admits brief slivers where the roof slopes north. |
| Why this grade | The layout, wiring groups, roof loads and order quantities hold up and could go to review as they stand. The errors affect side notes, not the design. Most professionals would check and explain less. | The layout meets contract size, voltage, fire-path and roof-load limits, and the counts I rechecked were right. The errors affect fallback options and one note, not the design. Most professionals would leave more to fix. | The layout meets contract size, setbacks, voltage and roof load limits, and my recount of ballast and trays matched exactly. The confirmed errors affect fallback options and a note, not the design. Most professionals would leave more to fix. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- String sizing recalculated from the cut sheets: cold Voc 961.7 V, hot Vmp 642.2 V, MPPT currents, 69.02 kW per inverter, 276.08 kW total. All correct and within limits.
- All 476 module blocks in the DXF compared with the Module list tab: position, string, module number and block count match, and no modules overlap.
- Roof zone, array edge or interior, blocks and trays re-derived for every module from Keystay section 5: no differences. 888 blocks and 561 trays confirmed.
- Subarray loads recalculated: highest average 4.31 psf, highest single module 4.75 psf. Both are within the McCoy limits.
- Clearances measured from the rooftop schedule to every module: perimeter, joint, hatch, pad, drains, RTUs, skylights, fans, vents, gas main and 8 ft pathway all pass and agree with the Clearance check tab.
- December 21 shade from every rooftop item and parapet run from 10:00 to 14:00: no hits. Row shade needs 13.5 in on a level roof, against 14.0 in provided.
- String paths and MPPT assignments checked: 28 strings of 17, continuous except the disclosed 4-5 jump, two strings each on MPPT-1 and MPPT-2.
- BR10 limits checked: runs of at least 2 modules, subarrays of at least 8 modules. Pass.
- Takeoff spares and rounding to order units recalculated for all seven parts. Correct.
- DXF base compared with the survey: linework and origin unchanged, PV work on PV- layers, viewport at 1 in = 10 ft, PDF is 24 x 36. Dimension text matches measured values.
- Open positions on the subarray grids tested against every clearance, shade and racking rule: found two legal positions that the work says do not exist.

Inspector 2:

- String sizing recalculated: cold Voc 56.571 V x 17 = 961.7 V, hot Vmp 642.2 V, 26.8 A and 35.55 A per doubled MPPT, 69.02 kW per inverter, 476 modules = 276.08 kW. All correct and within limits.
- All 476 module blocks read from the DXF: 28 strings of 17, numbering complete, MPPT and layer tags consistent. The only non-adjacent step is 4-5 between 09 and 10, which is disclosed.
- Module list compared with the DXF line by line (position, subarray, zone, array position, blocks, trays): 476 of 476 match.
- Clearances measured from module rectangles to every scheduled item, perimeter, expansion joint, gas, fire path and 8 ft smoke pathway: all pass and agree with the Clearance check tab.
- Ballast zones and array edge/interior recomputed independently: 146/211/37/82 modules, 888 blocks. Correct row of Table 5A used (Exposure B, 110 mph).
- Tray count recomputed from runs: 561. Roof loads 3.58 to 4.31 psf average and 4.75 psf maximum: correct against the 5.0 and 5.5 psf limits.
- BR10 limits checked: no single-module runs, and the smallest subarray is 8 modules in 4 rows. Pass.
- Takeoff spares and rounding recalculated: 14, 4, 25, 23, 25, 12 and 11 order units are all correct.
- December 21 shade recomputed for all rooftop items and parapets: no module hit. Row spacing need is 13.48 in against 14.0 in on a level roof. On a north-falling slope the need is 14.16 in at 10:00, clearing within about 5 minutes, as the message says.
- Survey base compared with the submitted DXF: linework, layers and origin unchanged, only labels moved. The PDF is 36 x 24 in at 1 in = 10 ft.
- Open module positions tested on the issued grids against every layout rule: at least ten valid positions found, not six.
- L18 spacing searched on a coarse grid: best result was 472 modules, which is consistent with the claim that L18 did not fit the contract.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Module count: 275.0 to 283.25 kW DC at 580 W means 475 to 488 modules. Cleanest fit is 476 modules = 276.08 kW DC, 28 strings of 17. 480 modules = 278.4 kW, 30 strings of 16 also passes.
   - The work **agrees**
2. String length: cold Voc = 51.90 x (1 + 0.0025 x 36) = 56.57 V at -11 C, so 1000 V / 56.57 = 17 maximum (961.7 V at 17; 18 gives 1018 V and fails). Hot Vmp = 43.30 x (1 - 0.0029 x 44) = 37.77 V at 69 C cell, so 540 / 37.77 = 15 minimum for full-power MPPT (642 V at 17).
   - The work **agrees**
3. Inverters: 4 x HP-50K-480. With 17-module strings, 7 strings and 119 modules each = 69.02 kW DC, DC/AC 1.38, under the 75 kW limit; 8 strings of 17 (78.9 kW) exceeds it. Seven strings over 5 MPPTs = 2,2,1,1,1. Two strings per MPPT: 26.8 A operating (limit 32), 28.4 A Isc, 35.6 A with 1.25 factor (limit 44).
   - The work **agrees**
4. Row spacing: at 10:00 solar time on Dec 21, latitude 33.5 N, sun altitude 26.3 deg and azimuth 30.8 deg off south. Module rise 7.75 in gives a 13.5 in shadow to the north, so the L14 link (14 in clear, 58.0 in pitch, tray KB-T10-14) is the right pick. L10 fails. L18 clears the shade but a grid search tops out at about 478 modules including single-module runs that the racking guide forbids, so it is marginal at best against the 475 needed.
   - The work **agrees**
5. Shade from rooftop items: reach north = 1.74 x height above the 5 in module low edge and 1.04 x to east and west. About 8.8 ft north of RTU-3 to RTU-6 (more than the 3 ft clearance) and 3.6 ft north of exhaust fans (more than 2 ft). Skylight, vent and parapet shadows fall within or near the fixed clearances.
   - The work **agrees**
6. Layout: no modules west of X = 42 ft (1974 building and expansion joint). An 8 ft north-south smoke pathway is needed because the addition allows about 192 ft east-west; the 4 ft walkway path splits the array north and south. A layout with the L14 link and four subarrays fits roughly 490 to 505 modules, so 476 to 480 fits.
   - The work **agrees**
7. Ballast: 107 mph rounds up to the 110 mph row, Exposure B: 1 / 2 / 2 / 3 blocks per module (field interior, field array edge, roof edge zone interior, roof edge zone array edge). Roof edge zone is within 0.6 x 24 = 14.4 ft of the parapet. Depends on layout: the reference 476-module layout gives about 887 blocks, 556 trays, 64,200 lb, 3.7 psf average (limit 5.0). Worst single module about 4.85 psf (limit 5.5).
   - The work **agrees**
8. Takeoff for 476 modules: modules 476 + 1% = 481, 14 pallets (504); RSD 486, 25 boxes; deflectors 486, 25 bundles; 4 inverters. Layout dependent: about 23 tray bundles, 12 slip sheet packs, 11 block cubes.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
