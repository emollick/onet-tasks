# Calculate heat loads and size wall-mount units

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Architectural and Civil Drafters](../README.md) › everyday assignment for O\*NET task 21941

> **O\*NET task:** Calculate heat loss and gain of buildings and structures to determine required equipment specifications, following standard procedures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out room-by-room heat gain and heat loss for a modular office and training building, then select its two wall-mount heat pumps and set the room airflows. |
|:---|:---|
| Employer (invented) | Tamiami Modular Buildings, Inc., Medley (Miami), FL |
| To hand over | Excel heat load workbook with equipment schedule, plus a PDF print of it |
| Time a person needs from scratch | **11 hours** (three estimates: 11, 11, 11) |
| Left for a person after the AI | **60 minutes**, so 90.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 60 minutes, 60 minutes, 75 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket ENG-2214**  
> **Queue:** Engineering / Drafting  
> **Opened by:** Julie Gutierrez, Project Coordination  
> **Opened:** Tuesday, March 10, 2026  
> **Needed by:** Friday, March 13  
> **Job:** 26-031, Redland Tropical Growers, Field Office & Training Building  
> **Subject:** Heat load calc + unit sizing for 26-031
>
> Hi! The growers signed off on the plans (yay), so 26-031 is ready for its heat loss / heat gain calc. Could you run it and pick the two wall-mount units?
>
> It's the 36 x 60 three-module one going to Homestead. Two zones, WM-1 on the north end and WM-2 on the south end, and the plan notes say which rooms go with which. Please do it the DS-07 way, start to finish, room by room. Albert wants to be able to follow the numbers, so please leave the formulas live.
>
> What I need back:
>
> - the calc package as an Excel workbook, everything DS-07 section 10 lists, with the room airflows and the equipment schedule in there
> - a PDF print of the same workbook, since that's what goes in the plan-review submittal
>
> Who's waiting on it: Albert Graham reviews and seals it. Kavita is holding the M sheet for your room cfm and the equipment schedule. And Timothy wants to order the units on Friday, so he needs full model numbers, with every digit of the Cayo code filled in. Oh, and they paid for the coated coils! That's on the order sheet, with the cabinet color.
>
> Attached: A-1 and A-2 (PDF, plus the A-1 DXF if you'd rather measure in CAD), the order data sheet, Tiffany Morales's email about what they're plugging in, DS-07, and the Cayo data book.
>
> No drawings needed from you on this one. Thank you!!
>
> Julie

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-03-05\_Morales\_equipment-list.eml](inputs/2026-03-05_Morales_equipment-list.eml) · email, 2 KB
- [26-031\_A-1\_A-2\_RevB.pdf](inputs/26-031_A-1_A-2_RevB.pdf) · PDF, 631 KB
- [26-031\_A-1\_Floor-Plan\_RevB.dxf](inputs/26-031_A-1_Floor-Plan_RevB.dxf) · CAD drawing (DXF), 139 KB
- [26-031\_Order-Data-Sheet.xlsx](inputs/26-031_Order-Data-Sheet.xlsx) · Excel workbook, 8 KB
- [Cayo\_WH-Series\_Technical-Data\_WH-TD-25.pdf](inputs/Cayo_WH-Series_Technical-Data_WH-TD-25.pdf) · PDF, 9 KB
- [DS-07\_Heat-Loss-and-Gain\_Rev6.pdf](inputs/DS-07_Heat-Loss-and-Gain_Rev6.pdf) · PDF, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-031\_Heat-Load-Calc.pdf](output/26-031_Heat-Load-Calc.pdf) · PDF, 155 KB
- [26-031\_Heat-Load-Calc.xlsx](output/26-031_Heat-Load-Calc.xlsx) · Excel workbook, 79 KB

26-031\_Heat-Load-Calc.pdf (the first 2 of 20 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="26-031_Heat-Load-Calc.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="26-031_Heat-Load-Calc.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Julie, the calc package for 26-031 is done: the Excel workbook with live formulas and a 20-page PDF print of it. Both follow DS-07 Rev 6 room by room and cover everything in section 10.
>
> **For Timothy: hold the order until Albert has reviewed it**
>
> | | WM-1 (rooms 101–108) | WM-2 (rooms 109–111) |
> |---|---|---|
> | **Full model number** | **WH048-A-05-D-3-C** | **WH036-A-05-R-3-C** |
> | Size | 4 ton | 3 ton |
> | Cooling load / capacity at design, Btuh | 42,700 / 45,900 | 31,700 / 34,400 |
> | Heat loss / heater, Btuh | 12,100 / 17,065 (5 kW) | 7,000 / 17,065 (5 kW) |
> | Supply / outdoor air, cfm | 1,600 / 205 | 1,200 / 285 |
> | MCA / maximum breaker, amperes | 58 / 60 | 51 / 60 |
>
> - Both units are gray with coated coils, for the 240 V single-phase service.
> - WM-2 gets the energy recovery ventilator because DS-07 requires it for training rooms. WM-1 gets the motorized damper.
> - The next size down fails on total, sensible and latent capacity for both units.
> - Cayo calls for two-stage thermostats with an occupied output. The order sheet says programmable with an occupied output, but doesn't mention two-stage.
>
> **For Kavita**
> - The numbers for the M sheet are on the Room Airflow and Equipment Schedule tabs.
> - Each restroom exhausts 70 cfm but gets only 15 cfm of supply. Please show door undercuts or transfer grilles.
>
> **For Albert**
> 1. **Is there enough clearance at WM-2?** Cayo wants 20 in. clear on the control side. On A-1, the unit is 15 in. from the Training Room exterior door opening. The data book doesn't say which side the controls are on, so please check with Cayo before the wall is framed.
> 2. **How should the IT room be cooled when the building is closed?** The network cabinet runs around the clock, but the room shares WM-2 with the Training Room and Field Supervisors. DS-07 doesn't cover nights and Sundays. This doesn't change the unit size.
>
> My one assumption was to count no R-value for the 1 in. air space above the roof batts, because DS-07 doesn't give one. The "Prepared by" and seal lines are blank for you and Albert to fill in.
>
> Files are in output/:
> - 26-031_Heat-Load-Calc.xlsx
> - 26-031_Heat-Load-Calc.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 60 minutes | 1 | 0 |
| Without it | 50 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The loads, room airflows and both full model numbers match the approved plans, company standard and manufacturer's data. The workbook's one weakness appears only if someone later adds items to a room that had none.
- **Nothing** (the middle answer). The loads, unit sizes, room airflows and full order codes follow the company standard and match the approved plans. The one known fault only matters if someone later adds items to a room, and the plans are signed off.
- **Nothing**. The loads, unit sizes, model numbers and room airflows follow the company standard and match the approved plans. The one confirmed fault only matters if someone later adds items to a room, and these plans are signed off.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **45 minutes**. Add the missing window, door, people and equipment lines to each room's heat gain table, add a check that every input is counted, test it, and reprint the PDF.
- **50 minutes** (counts). Add the missing window, door, people and equipment lines to each room's heat-gain table, add a check that all entered items are counted, test it, and reprint the PDF.
- **60 minutes**. Add the missing people, equipment, window and door lines to each room's heat gain, add a check that all inputs are counted, test it, and reprint the PDF.

**Confirmed mistakes**

Mistakes that matter:

1. The summary note says changing any input count updates the loads. A window, computer or other item added where a room had none is left out of that room's heat gain, yet every check still reads OK. The figures issued for the current plan are unaffected. *(does not work)*

The verdict: The loads, both unit selections, full model numbers, room airflows and equipment schedule are correct and complete for the approved plan. The one fault is a note promising that any input change carries through, when some added windows or equipment are silently missed.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Every load, airflow and both full model numbers follow the company standard correctly, with live formulas the engineer can trace room by room. | Loads, unit picks, room airflows and full model numbers all match an independent recalculation by the company's standard, with every step traceable. | Follows the company procedure exactly, room by room with live formulas, and reaches correct loads, units and full model numbers ready to order. |
| What holds it back | It claims any changed count carries through, but an item added to a room that had none is silently missed while checks read OK. | The summary says any changed count updates the loads, but items added to a room that had none are silently left out. | It claims any changed count updates the loads, but an item added to a room that had none is silently missed while checks read OK. |
| Why this grade | The units can be ordered and the calculation sealed as issued. It also flags a tight clearance beside one unit and night cooling for the network room. The one flaw only bites if the plan changes later. | Everything needed to order units, finish the mechanical sheet and seal the calculation is present and correct. It also flags a real clearance problem and restroom air transfer. The spreadsheet flaw only affects later changes. | The measurements, loads, airflows and both model numbers hold up against the source files, and it flags a real clearance problem at one unit. The one fault affects only later plan changes, not what is issued now. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The loads, unit sizes, model numbers and airflows agree with the drawings, the company standard and the manufacturer's data. The update flaw only matters if openings or equipment are later added to rooms without them; today's figures are unaffected.
- **Nothing** (the middle answer). The loads, both unit choices, model numbers and airflows match the approved plans, company standard and manufacturer's data. The faulty claim about updating matters only if someone later adds a window, door or equipment to a room without one.
- **Nothing**. I recalculated the loads, room airflows and unit sizes independently and they match; model numbers fit the order. The spreadsheet flaw only matters if someone later adds windows, doors or equipment, and the plans are already approved.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **60 minutes**. Give every room live cooling-load lines for all window types, doors, people and equipment, add a check that compares them with the entered counts, test it, and reprint the PDF.
- **60 minutes** (counts). Add the missing window, door, equipment and people lines to every room's cooling calculation, add a check that catches omissions, test with trial changes, and reprint the PDF.
- **75 minutes**. Add the missing window, door, people and equipment lines to every room's cooling calculation, add a check that catches omissions, test with trial entries, and reprint the PDF.

### Confirmed mistakes

Mistakes that matter:

1. The Summary says changing any blue count updates the loads and unit choice. It does not: a window, door or equipment added to a room that had none is left out of the cooling load, yet every check still reads OK. *(does not work)*

The verdict: The loads, room airflows, equipment schedule and both unit model numbers are correct for the approved plan, and the package is complete. However, the workbook wrongly promises that later changes to windows, doors or equipment will always carry through to the cooling load.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Every load, airflow and both full model numbers come out right under the company standard, with each step traceable room by room. | Every load, both unit picks and the full model numbers follow the company standard correctly, with live formulas the engineer can trace room by room. | Every load, unit size and model number digit follows the company standard and source documents, with live formulas the engineer can trace room by room. |
| What holds it back | The Summary claims any changed count updates the loads, but items added to rooms that had none are silently dropped from cooling. | The Summary wrongly promises any changed count updates the loads; adding an opening or equipment to a room without one is silently missed. | The Summary promises any changed count updates the loads, but a window, door or equipment added to a room without one is silently missed. |
| Why this grade | The unit sizes, model codes and airflows are correct and ready for review, and it flags real site problems. The false claim about automatic updates only matters if someone later adds items to certain rooms. | The figures, unit choices and order codes are right for this building, everything requested is there, and real site problems are flagged. The formula gap only matters if someone later adds items to certain rooms. | Both units are sized and coded correctly, everything asked for is there, and it flags a real clearance problem. The overstated update claim only bites if the approved plan later changes, so today's order and submittal are sound. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the whole DS-07 calculation independently in code from A-1/A-2, the Order Data Sheet, the Morales email, DS-07 and WH-TD-25. U-values 0.059 / 0.025 / 0.052 match.
- Take-off: room areas total 2,160 sf, wall lengths, orientations and the 8 A / 5 B / 1 SF1 / 3 D1 openings by room all match A-1 and the DXF.
- Room gains at all 11 hours, room peak hours, latent loads and room heat losses match my figures for every room.
- Zone loads match: WM-1 42,673 total / 30,627 sensible / 12,046 latent / 12,068 heat loss; WM-2 31,705 / 23,431 / 8,274 / 6,989; both peak at hour 16.
- Outdoor air of 205 and 285 cfm, the ERV 300 cfm row, entering wet bulbs and the interpolated capacities all match.
- WH048 and WH036 are the smallest models that pass. WH042 and WH030 fail total, sensible and latent, as claimed.
- Model numbers WH048-A-05-D-3-C and WH036-A-05-R-3-C decode correctly for voltage, heater kit, ventilation, gray finish and coated coils.
- MCA 58/51 A, max breaker 60/60 A, weights 580/540 lb and 47 °F heating 45,000/33,800 Btuh match the Cayo tables.
- Room airflows match my figures and add up to 1,600 and 1,200 cfm.
- DS-07 and Cayo tables as transcribed in the workbook were compared with the source PDFs; no differences found.
- WM-2 clearance claim (15 in. to the D1 opening, 63 in. on the other side) agrees with the DXF geometry.
- All 20 PDF pages viewed: legible, nothing cut off, values match the workbook, and every DS-07 section 10 item is present.
- Recalculated in LibreOffice: no errors, base results unchanged. Changes to people, wall height, space type and finish carry through correctly.
- Changed the blue opening counts on Take-Off: new openings do not reach the Room Gain sheet correctly (see mistake).

Inspector 2:

- Recalculated U-values, areas, net walls and openings from A-1/A-2 in separate code: 0.059 / 0.025 / 0.052, 2,160 sq ft, 8 A, 5 B, 1 SF1 and 3 D1 all match
- Recalculated all 11 rooms for hours 8 to 18, with peak hours and latent gain: every room and both 16:00 zone peaks match
- Recalculated room heat loss, outdoor air (205 / 285 cfm), ERV row (300 cfm) and zone totals (42,673 / 31,705 cooling; 12,068 / 6,989 heating): match
- Interpolated capacities for the picked size and next size down: WH048 and WH036 pass; WH042 and WH030 fail on total, sensible and latent, as stated
- Checked model codes, MCA/breaker, weights, heater kit, 47 °F heating, coil and finish codes against the Cayo data and order sheet: all correct
- Recalculated room cfm: rounds and adds up to 1,600 and 1,200, as shown
- Measured WM-2 in the DXF: 15 in. to the D1 opening and 63 in. to the window, as stated
- Rendered the 20-page PDF: looked over all pages at small scale and read the Summary, Unit Selection, Equipment Schedule and DS-07 Tables pages closely; no clipping or mismatch found
- Changed blue inputs and recalculated in LibreOffice: some count changes do not carry into the cooling load, and all Summary checks still read OK

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. U-values by parallel path from A-2 layers and DS-07 Table 2: wall 0.059, roof 0.025, floor 0.052 Btuh/sq ft-F.
   - The work **agrees**
2. WM-1 zone (rooms 101-108, 1,296 sq ft) peaks at hour 16: room sensible 26,794 Btuh incl. 5% duct; outdoor air 205 cfm through a damper adds 3,834 sensible and 7,946 latent; room latent 4,100. Block load about 30,600 sensible + 12,000 latent = 42,700 Btuh total.
   - The work **agrees**
3. WM-2 zone (rooms 109-111, 864 sq ft) peaks at hour 16: room sensible 21,726 Btuh; outdoor air 285 cfm through the ERV (300 cfm row: 0.68 sensible, 0.60 latent) adds 1,705 sensible and 4,419 latent; room latent 3,855. Block load about 23,400 sensible + 8,300 latent = 31,700 Btuh total.
   - The work **agrees**
4. Design heat loss incl. outdoor air: WM-1 about 12,100 Btuh, WM-2 about 7,000 Btuh (winter ERV 0.72). The 5 kW kit (17,065 Btuh at 240 V) covers each zone.
   - The work **agrees**
5. WM-1 = WH048-A-05-D-3-C. At 92 F outdoor and 64.5 F entering WB it gives about 45,900 total / 32,900 sensible / 13,000 latent; WH042 (about 39,700 / 28,500 / 11,200) falls short on all three. 1,600 cfm, MCA 58, max. breaker 60, 580 lb, 45,000 Btuh heating at 47 F.
   - The work **agrees**
6. WM-2 = WH036-A-05-R-3-C. At 92 F outdoor and 63.9 F entering WB it gives about 34,400 total / 24,800 sensible / 9,600 latent; WH030 (about 28,300 / 20,500 / 7,800) falls short. 1,200 cfm, MCA 51, max. breaker 60, 540 lb, 33,800 Btuh heating at 47 F.
   - The work **agrees**
7. Room peak sensible gains, Btuh (hour): 101 5,643 (16); 102 2,938 (17); 103 2,162 (17); 104 10,326 (10); 105 1,096 (18); 106 and 107 248 each (16); 108 4,660 (10); 109 14,871 (16); 110 2,610 (14); 111 4,416 (13).
   - The work **agrees**
8. Room supply airflow, cfm: 101 330; 102 170; 103 125; 104 605; 105 65; 106 15; 107 15; 108 275 (total 1,600). 109 815; 110 145; 111 240 (total 1,200). From each room's own peak sensible gain, rounded to 5 cfm.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
