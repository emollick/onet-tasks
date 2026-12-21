# Design the MP-7 pallet power distribution unit

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Aerospace Engineering and Operations Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 21102

> **O\*NET task:** Design electrical and mechanical systems for avionic instrumentation applications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a 28-volt power distribution unit for an airborne instrument pallet, delivering the wiring diagram, front panel drawing, and a workbook of loads, wires and parts. |
|:---|:---|
| Employer (invented) | Nishna Airborne Research, Inc., Red Oak, IA |
| To hand over | Wiring diagram (PDF), front panel drawing (DXF and PDF), and load, wire and parts list workbook (Excel) |
| Time a person needs from scratch | **26 hours** (three estimates: 24, 26, 30) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | GPT-6.1 Terra: nothing; Gemini 4 Neon: nothing; Kimi K3.1 Pro: nothing; Muse Ember: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Keisha Pierce, Engineering Manager <k.pierce@nishnaairborne.com>  
> **To:** Christian Harvey <c.harvey@nishnaairborne.com>  
> **Cc:** Alan Thompson; Anthony Palmer  
> **Date:** Monday, September 14, 2026  
> **Subject:** MP-7 power distribution unit, design package
>
> Mr. Harvey,
>
> Please design the power distribution unit for pallet MP-7, which will fly in Ship 2 on the fall ammonia survey. It takes 28 VDC from the mission power receptacle and supplies the nine powered units on Dr. Fisher's equipment list.
>
> Please prepare the following:
>
> 1. **MP7-E-01, PDU Wiring Diagram** (PDF, 11 x 17). It should cover the complete circuit from J400 to each unit, including the cables.
> 2. **MP7-M-01, PDU Front Panel** (DXF at full size, and a PDF print). Please start from the FP-3U blank. Mr. Palmer will mill and engrave directly from the DXF.
> 3. **MP7-WL-01, Loads, Wire List and Parts List** (Excel). Please complete form NAR-WL.
>
> DS-101 governs the design. Please use stocked parts only, as there is no time to order. The chassis, rear plate and tray are our standard items and do not need drawings. Data and antenna cabling is being handled separately.
>
> The panel layout is yours to decide within DS-101 and the decisions recorded in the September 10 meeting notes.
>
> I need the package by the end of the day on Friday, September 18. Mr. Thompson will review it for signature, and Mr. Palmer intends to cut the panel on Monday, September 21. Please issue all three at revision A and leave the approval block open.
>
> Attached:
>
> - MP7_Equipment_Power_List.xlsx
> - MP7_Meeting_Notes_2026-09-10.docx
> - MP7-SK-01_Pallet_Arrangement.pdf
> - DS-101_Rev_F_Pallet_Power_Distribution.pdf
> - PDU_Stock_Parts_Sheet_2026-09.pdf
> - FP-3U_blank.dxf
> - Form_NAR-WL_Rev_B.xlsx
>
> Thank you.
>
> Keisha Pierce  
> Engineering Manager  
> Nishna Airborne Research, Inc.  
> Red Oak, Iowa

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DS-101\_Rev\_F\_Pallet\_Power\_Distribution.pdf](inputs/DS-101_Rev_F_Pallet_Power_Distribution.pdf) · PDF, 9 KB
- [FP-3U\_blank.dxf](inputs/FP-3U_blank.dxf) · CAD drawing (DXF), 50 KB
- [Form\_NAR-WL\_Rev\_B.xlsx](inputs/Form_NAR-WL_Rev_B.xlsx) · Excel workbook, 11 KB
- [MP7-SK-01\_Pallet\_Arrangement.pdf](inputs/MP7-SK-01_Pallet_Arrangement.pdf) · PDF, 3 KB
- [MP7\_Equipment\_Power\_List.xlsx](inputs/MP7_Equipment_Power_List.xlsx) · Excel workbook, 7 KB
- [MP7\_Meeting\_Notes\_2026-09-10.docx](inputs/MP7_Meeting_Notes_2026-09-10.docx) · Word document, 37 KB
- [PDU\_Stock\_Parts\_Sheet\_2026-09.pdf](inputs/PDU_Stock_Parts_Sheet_2026-09.pdf) · PDF, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MP7-E-01\_RevA\_PDU\_Wiring\_Diagram.pdf](output/MP7-E-01_RevA_PDU_Wiring_Diagram.pdf) · PDF, 18 KB
- [MP7-M-01\_RevA\_PDU\_Front\_Panel.dxf](output/MP7-M-01_RevA_PDU_Front_Panel.dxf) · CAD drawing (DXF), 197 KB
- [MP7-M-01\_RevA\_PDU\_Front\_Panel.pdf](output/MP7-M-01_RevA_PDU_Front_Panel.pdf) · PDF, 433 KB
- [MP7-WL-01\_RevA\_Loads\_Wire\_and\_Parts\_List.xlsx](output/MP7-WL-01_RevA_Loads_Wire_and_Parts_List.xlsx) · Excel workbook, 20 KB

MP7-M-01\_RevA\_PDU\_Front\_Panel.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="MP7-M-01_RevA_PDU_Front_Panel.dxf, page 1" width="420"></a>

MP7-E-01\_RevA\_PDU\_Wiring\_Diagram.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="MP7-E-01_RevA_PDU_Wiring_Diagram.pdf, page 1" width="420"></a>

MP7-M-01\_RevA\_PDU\_Front\_Panel.pdf:

<a href="preview/3.webp"><img src="preview/3.webp" alt="MP7-M-01_RevA_PDU_Front_Panel.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Ms. Pierce,
>
> The MP-7 package is ready for Mr. Thompson's review. All three documents are at revision A, with the approval blocks open on both drawings. The design uses stocked parts only and meets DS-101, with one point for Mr. Thompson and one check before the panel is cut, both below.
>
> **Pump and analyzer must not overlap during warm-up**
>
> | Condition | Continuous load (limit 32.0 A) |
> |---|---|
> | Analyzer warm-up, pump and OPC off | 24.5 A |
> | Analyzer ready, OPC on, pump off | 22.8 A |
> | Survey, everything running | 31.3 A |
> | Pump on during warm-up, all else on (not permitted) | 34.8 A |
>
> - **Operating limit:** The planned sequence stays within the limit only because the pump goes on last. The same applies if the analyzer is restarted in flight. Nothing in the PDU prevents the overlap, so please have Ms. Richardson put it in the checklist.
> - **No spare capacity:** The survey margin is 0.7 A, so nothing can be added to this pallet.
>
> **Before Mr. Palmer cuts the panel on Monday**
> - **CB2 tap length:** The wire from K1 to CB2 may be no longer than 6 in. The papers I have do not show where K1 sits on the tray, so please have him confirm the reach to CB2. If it falls short, CB2 has to move on the panel.
> - **What to cut:** He should cut only the CUTOUTS layer and engrave only the LEGEND layer. The legends are drawn as single lines, so no font is needed.
> - **Paper print:** The panel PDF is full size on a 22 x 17 sheet. Print it at 100 percent.
>
> **For Mr. Thompson**
> - **Heavier wire than the breaker alone requires:** Voltage drop sets the gauge on five cables. W12 and W13 are 14 AWG, W14 and W19 are 18 AWG, and W17 is 20 AWG. The feeder is 8 AWG for the same reason.
> - **Meter return:** M1's negative wire goes to the J1 side of the shunt, as the meter data requires. DS-101 6.1 sends control returns to TB1. As a result, the amps reading leaves out the meter's own 0.03 A.
>
> **Panel layout**
> - The nine breakers are in one row in power-up order.
> - MASTER and PUMP are 6.5 in apart, with CONTROL and INLET HEAT between them.
>
> **My assumptions**
> - The documents are dated September 18 and show C. Harvey as drawn by and prepared by.
> - The pump and inlet heat switches are numbered S13 and S14 to match their circuits.
> - Wire quantities allow 2 ft for each wire inside the PDU, plus 10 percent.
>
> Files are in output/:
> - MP7-E-01_RevA_PDU_Wiring_Diagram.pdf
> - MP7-M-01_RevA_PDU_Front_Panel.dxf
> - MP7-M-01_RevA_PDU_Front_Panel.pdf
> - MP7-WL-01_RevA_Loads_Wire_and_Parts_List.xlsx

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

- **Nothing**. The three documents agree with each other, follow the company standard, use only stocked parts and stay within the power limit. The panel file is full size and ready to cut once the usual signature is given.
- **Nothing** (counts). The circuit, wire sizes, breakers, parts and panel holes follow the company standard and agree across all three documents. The cutting file matches the print, so it can go for signature and then to the shop.
- **Nothing**. All three documents are complete and agree with each other. Breakers, wire sizes, loads and connectors follow the company standard, and the panel file's holes match the stocked parts. It can go straight to review, signature and cutting.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The package is complete and consistent: loads, breakers, wire sizes, connectors, circuit and panel cutouts all check out against the company standard and stock sheet. It also warns clearly against running the pump during analyzer warm-up. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | Breakers, wire gauges, numbering and panel holes all follow the standard and agree across the diagram, panel drawing and wire list. | Breakers, wire sizes, wire numbers and panel holes follow the standard and agree across the diagram, wire list, parts list and cutting file. | Breakers, wire sizes, wire numbers and panel holes all follow the company standard and agree across the drawings and lists. |
| What holds it back | The six-inch control tap from the tray to the panel breaker is left for the shop to confirm before cutting. | The wiring diagram is dense with small text, and the six-inch tap wire length is left for the shop to confirm before cutting. | It leaves the shop to confirm, just before cutting, that the 6-inch control tap wire will reach the breaker. |
| Why this grade | All three documents are complete, consistent and ready to build from. The work catches the overload if the pump runs during analyzer warm-up, and the panel file can be cut directly. Most professionals would leave more slips. | All three documents are complete, agree with each other and can be built from directly. It caught the subtle sizing traps and put the pump-during-warm-up overload warning on the drawing. Most professionals would let a few errors through. | The package is complete and ready to review, cut and wire. It catches the traps in voltage drop, pump start and warm-up load, and warns operators of the one unsafe combination. Few professionals would be this consistent in a week. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The circuit, loads, wire sizes, parts and panel cut-outs agree with each other, the company standard and the meeting decisions. The one unknown, a short wire's reach, is flagged for a quick shop check before cutting.
- **Nothing** (counts). The drawings, wire list and cutting file agree with each other, follow the company standard and use stocked parts. The overload risk and one short wire to check before cutting are clearly flagged. It can go for signature.
- **Nothing**. The wiring, panel cutting file and parts lists agree with each other, follow the company standard and use only stocked parts. The pump warm-up limit and the short-wire check are clearly flagged for the right people.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The package is complete and consistent: loads, breakers, wire sizes, circuit, parts and panel holes all meet the company standard and use stocked parts. It clearly flags the pump and analyzer overlap and the wire-length check needed before cutting. No mistakes were found.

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
| What it does best | Breakers, wire gauges, wire numbers and panel holes all follow the company standard and agree across the drawing, panel file and wire list. | The diagram, panel file and wire list agree with each other and the company standard, so the shop could build directly from them. | The drawings, wire list and load figures agree with each other and follow the company standard, down to voltage drop, grounding and meter wiring. |
| What holds it back | The 6-inch tap wire's reach to the control breaker is left for the shop to confirm before the panel is cut. | Whether the 6-inch wire reaches the control breaker is left for the shop to confirm just before the panel is cut. | The reach of the 6-inch wire to the control breaker is left for the shop to confirm before cutting. |
| Why this grade | All three documents are complete, consistent and ready for review. It catches the subtle voltage-drop and meter-wiring traps, warns clearly about the pump overload, and gives the machinist a file he can cut from directly. | All three documents are complete, consistent and ready for review. It catches the traps on wire size, warm-up load and meter wiring, gives a clean cutting file, and flags the overload risk. Most professionals would miss something here. | Everything requested is there, correct and ready for signature and cutting. It handles the easily missed points, warns plainly about the pump and analyzer overload, and closer testing found no mistake that matters. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Breaker ratings: worked out independently from the 80 percent rule and the stock list; all nine branches and CB2 match, and starting currents clear the trip table.
- Wire gauges and voltage drops: recalculated for nine branches and the feeder, continuous and intermittent; all match, meet the limits, and each is the smallest gauge allowed and fits the connector and unit.
- Load totals: 24.47, 22.77 and 31.27 A, the not-permitted 34.77 and 32.97 A cases, and 9.17 A before NH3 all check against the 32 A limit and match the message.
- Wire list: 76 unique wire numbers, gauge suffix agrees with AWG and stock number on every line, every number appears on MP7-E-01 and none is extra there.
- Unit terminals: checked against the equipment list, including A6 pins 1 and 3 with no ground wire, A8 V1 terminals, A4 GND and A7 FG; all correct.
- Control circuit: CB2 tap ahead of K1, DS1 and M1 live before MASTER, DS2 through the auxiliary contact, CR1 polarity, shunt in the return and meter sense and V- connections are all correct.
- Connector genders and inserts: correct at J400, P400, P1, J1, the 14S-7 outputs and the 16-10 outputs.
- Parts list: quantities, designators, blanking plates and wire footage recalculated; all correct and within stock on hand.
- Panel DXF: inches, full size, blank geometry unchanged; 28 holes and one cutout match the stock sheet sizes and key hole offsets.
- Panel spacing: bodies clear the keep-out and each other by at least 0.10 in, breakers and switches are at least 0.85 in apart, and the bus row is at equal 1.30 pitch in power-up order.
- Legends: wording matches the meeting notes, heights are 0.125 and 0.100 in, geometry is single-stroke, and none sits under a bezel, button or lever sweep.
- Prints and title blocks: E-01 is 17 x 11, the M-01 PDF is 22 x 17 at true scale, both are revision A with the approval block open, and all page images are readable.

Inspector 2:

- Sized all nine branch breakers independently (80% rule, stocked ratings, start current against the trip table): all match
- Recalculated wire gauge and voltage drop for each branch and the feeder, continuous and intermittent: all match, and each is the smallest gauge allowed
- Recalculated load totals 24.47 / 22.77 / 31.27 A, the not-permitted case 34.77 A, 32.97 A with the OPC off, and 9.17 A before NH3 and INLET HEAT: all correct
- Compared wire numbers on MP7-E-01 with the wire list: 76 on each, no differences or duplicates
- Traced the control circuit, coil diode polarity, shunt and meter connections, returns and grounds against DS-101 and stock sheet Figs. 4 and 5: correct
- Checked unit connector pins, accepted wire sizes and cable lengths against the equipment power list: correct, including A6 with no chassis wire
- Checked connector genders and insert sizes against DS-101 section 7: correct
- Checked parts list quantities against the design, stock on hand and rear plate positions, and recalculated wire footage: correct
- Measured the DXF: 28 holes and 1 cutout, with sizes, key hole offsets, pitch, keep-out and body clearances all within DS-101 and the stock sheet
- Compared DXF outline, rack slots, screw holes and keep-out with the FP-3U blank: unchanged
- Plotted the LEGEND layer: all legends spelled correctly, right heights, single-stroke, clear of levers and bezels; breakers in power-up order
- Measured the panel PDF: 22 x 17 sheet, panel 19.00 x 5.22 at full size; the wiring diagram is 11 x 17
- Viewed the page images of both drawings and the Loads, Wire list (first page) and Parts list sheets: no unreadable or overlapping content; approval blocks open, revision A
- Checked the statements in message.md against the files: they agree

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **Gemini 4 Neon (Google): nothing**. All four files are complete, consistent, and follow the company standard, stock list, and meeting decisions. Load calculations, wiring, parts counts, and the full-size cutting file check out and are ready for signature and machining.
- **Kimi K3.1 Pro (Moonshot AI): nothing**. The package covers all nine loads and cables, uses compliant stocked components and wire sizes, and provides a fabrication-ready panel and complete lists. The open approval block is as requested.

With the list of confirmed mistakes above, and with the covering note:

- **GPT-6.1 Terra (OpenAI): nothing**. The requested design package is complete for review and fabrication, with the operating restriction and pre-cut fit check clearly flagged.
- **Muse Ember (Meta): nothing**. Package meets DS-101, stocked-parts and panel requirements with consistent loads, wiring and parts across all documents. The pump operating limit and pre-cut CB2 reach check are already documented and assigned in the issue message, so no document change is needed.

After they looked for mistakes themselves:

- **Muse Ember (Meta): nothing**. The panel can be cut, parts and wire ordered, and the units wired from these drawings as issued. Loads, breaker and wire sizes, connectors, panel layout and parts all agree with DS-101, the equipment list and stock, with approval left open as requested.
  - It found no mistake that matters.
- **GPT-6.1 Terra (OpenAI): 3 hours 30 minutes**. The package is substantially complete, but the cable ends need fabrication details and the meter’s departure from the standard needs engineering disposition before release.
  - Identify the five unit-end mating connectors and their contacts, then add them to the wiring diagram and wire list for cable fabrication and tracing. (2 hours)
  - Resolve the meter’s 0.03 A exclusion with engineering, documenting an approved exception or updating the design to measure total pallet current. (1 hour 30 minutes)
  - It found 2 mistakes that matter.

<details>
<summary>Every mistake that these judges and the inspectors here reported</summary>

The checker here saw all of these reports together, without names, and ruled on each. A neutral judge from a third company, Gemini 4 Hydrogen (Google), did the same. The inspectors here are those of the first grading. The results at the top of this page do not use these rulings.

| | Reported by | Mistake | Said to matter | The checker here | Gemini 4 Hydrogen |
|---:|:---|:---|:---|:---|:---|
| 1 | GPT-6.1 Terra | The separate cable-end mating connectors and their contacts at the five circular-connector units are not shown or identified. The wires are instead taken directly to the unit connectors. Add the mating connector representations and identify their contacts so the cable assemblies can be made and traced as complete assemblies. | yes | **confirmed**: DS-101 10.1 asks for every connector. Five unit-end cable plugs appear only in note 13. Contacts are still traceable by unit pin, so it is minor. | **confirmed**: MP7-E-01 and Wire list terminate W11, W12, W15, W16, W19 directly at unit connectors instead of showing cable-end mating connectors and contacts. |
| 2 | GPT-6.1 Terra | The ammeter does not read the total pallet current as required. Its own supply return bypasses the shunt, so its approximately 0.03 A consumption is excluded. The drawing discloses the omission, but it remains a departure from DS-101 that needs resolving against the meter's specified wiring. | no | **not confirmed**: Stock sheet Fig. 4 requires V- on the J1 side of the shunt, exactly as drawn. The 0.03 A omission is inherent and disclosed in note 9. | **not confirmed**: Stock sheet Fig. 4 requires MTR-50 V- on the J1 side of R1; Note 9 discloses the 0.03 A omission and Loads includes it. |

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Continuous load against the 32 A limit (80% of the 40 A source): sampling condition 31.27 A (units 30.9 A with the analyzer at 7.5 A, plus control circuit 0.37 A = coil 0.30 + meter 0.03 + two lights 0.04); warm-up 24.47 A with the analyzer at 11.0 A and pump and OPC off. Both pass. Pump start is about 48.8 A for 0.5 s.
   - The work **agrees**
2. Breakers (smallest stocked rating with continuous load at or below 80%): DAQ 5 A, NH3 15 A (sized on the 11 A warm-up, which lasts over 2 minutes), PUMP 15 A, INLET HEAT 7.5 A, OPC 3 A, INS 3 A, DISPLAY 5 A, NETWORK 3 A, AIR DATA 3 A, CONTROL 3 A.
   - The work **agrees**
3. Branch wire gauges: A1 DAQ 22, A2 NH3 14, A3 pump 14, A4 inlet heater 18, A5 OPC 22, A6 INS 22, A7 display 20, A8 network 22, A9 air data probe 18 AWG. Continuous drops in the same order: 0.415, 0.404, 0.260, 0.429, 0.408, 0.117, 0.356, 0.049, 0.419 V. The pump needs 14 AWG because 16 AWG drops 1.25 V at the 26 A start (14 AWG: 0.80 V).
   - The work **agrees**
4. Feeder W1 is 8 AWG: 20 ft round trip x 0.701 ohm/1000 ft x 31.27 A = 0.44 V (0.68 V at pump start). 10 AWG drops 0.79 V and fails the 0.5 V limit.
   - The work **agrees**
5. Connectors: J12 and J13 (analyzer and pump) are 16-10 with sockets because their wire is 14 AWG; the other seven outputs are 14S-7 with sockets; J1 is 22-2 with pins. Cable W1 has pins at the J400 end and sockets at the PDU end. One BP-14 and one BP-16 cover unused rear plate positions.
   - The work **agrees**
6. Circuit: J1-A to K1 to bus bar to branch breakers. CB2 taps the feeder ahead of K1 (18 AWG minimum, 6 in maximum) and feeds S1 and the K1 coil, DS1, M1 V+ and K1 contact 13; contact 14 feeds DS2. CR1 is across the coil with cathode to +28 V. Shunt R1 is between return bus TB1 and J1-B, with M1 V- and S- on the J1 side. Pump and inlet heater toggles sit between breaker and receptacle. Return is isolated from chassis. W16 has no ground conductor because A6 has no chassis terminal.
   - The work **agrees**
7. Front panel on the 19.00 x 5.22 in blank: ten breakers (hole .445, key hole .130 at 0.50 below), three toggles (.475, key hole .130 at 0.44 above), two lights (.505) and one meter cutout (1.772 x .866), all bodies within x 1.35 to 17.65 and y 0.55 to 4.67. Nine bus-fed breakers in one equal-pitch row, left to right DAQ, NETWORK, INS, DISPLAY, AIR DATA, NH3, INLET HEAT, OPC, PUMP, with CONTROL apart. MASTER is lever-lock and not next to PUMP. A trial two-row layout at 1.35 in breaker pitch fits.
   - The work **agrees**
8. Wire list of about 76 wires when each wire is listed once: feeder 8, control and meter 13, branch wiring inside the PDU 29, branch cable conductors 26. Cable conductor footage before allowances: 8 AWG 30 ft, 14 AWG 33 ft, 18 AWG 108 ft, 20 AWG 18 ft, 22 AWG 50 ft, all within stock.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
