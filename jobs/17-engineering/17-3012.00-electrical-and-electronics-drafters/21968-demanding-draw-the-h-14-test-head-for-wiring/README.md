# Draw the H-14 test head for wiring

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electrical and Electronics Drafters](../README.md) › demanding assignment for O\*NET task 21968

> **O\*NET task:** Plot electrical test points on layout sheets and draw schematics for wiring test fixture heads to frames.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Plot probe positions for a circuit board test head and draw the wiring that connects the head to its bench frame. |
|:---|:---|
| Employer (invented) | Espada Controls Repair LLC, San Antonio, TX |
| To hand over | PDF drawing set, DXF drill file, Excel probe and wire lists, one-page cover note |
| Time a person needs from scratch | **30 hours** (three estimates: 30, 30, 32) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Debra Whitfield <debra@espadacontrols.com>  
> **To:** Jennifer Walker <jennifer@espadacontrols.com>  
> **Date:** Tuesday, April 14, 2026, 8:12 AM  
> **Subject:** H-14 test head for the Cibolo Ridge boards
>
> Good morning Jennifer,
>
> Cibolo Ridge signed! Stephen Vandenberg is sending us all of their RPC-40 I/O boards for repair, about 60 a month, straight off the pump jacks. We need a test head for them that runs on the F-2 frame, and I'd love for you to take the drawings from start to finish.
>
> Vikram has his test plan done. Homer has the head blank made and has counted the probe drawer. Miguel has the frame information up to date. It's all in the folder, along with the CAD exports for the board and our DS-07 drawing standard.
>
> What I need from you:
>
> 1. **H-14 drawing set, one PDF.** The test point layout sheets and the wiring schematic from the head to the frame, per DS-07. Miguel wires straight from this at the bench.
> 2. **Plate file, DXF.** Homer drills from it, so please make it exactly what DS-07 calls for.
> 3. **Probe list and wire list, one Excel workbook.**
> 4. **A cover note, one page, Word or PDF.** Write it to Vikram, with Miguel and Homer copied. Tell them what you decided, anything that comes out different from what they gave you, and what each of them has to do about it.
>
> Homer drills Friday morning and would like the DXF Thursday night. Miguel starts wiring Monday. Please get me the whole package by end of day Thursday and I'll send it around.
>
> I'm out at the Kenedy yard with Stephen until then and the signal out there is hopeless, so go ahead and make the calls yourself. You know how these heads go together better than any of us. Just write down what you chose and why.
>
> Thank you for taking this on. The last set you did was a pleasure to work from, and Miguel still brings it up.
>
> Debra

Files that came with it ([all of them as text](inputs-as-text.md)):

- [4100-217D\_access\_report.csv](inputs/4100-217D_access_report.csv) · CSV table, 18 KB
- [4100-217D\_assembly.dxf](inputs/4100-217D_assembly.dxf) · CAD drawing (DXF), 83 KB
- [4100-217D\_assembly.pdf](inputs/4100-217D_assembly.pdf) · PDF, 53 KB
- [4100-217D\_netlist.csv](inputs/4100-217D_netlist.csv) · CSV table, 4 KB
- [DS-07\_test\_head\_drawings.docx](inputs/DS-07_test_head_drawings.docx) · Word document, 39 KB
- [F-2\_frame\_wiring.pdf](inputs/F-2_frame_wiring.pdf) · PDF, 18 KB
- [F-2\_receiver\_pin\_list.xlsx](inputs/F-2_receiver_pin_list.xlsx) · Excel workbook, 12 KB
- [H-14\_head\_blank.dxf](inputs/H-14_head_blank.dxf) · CAD drawing (DXF), 42 KB
- [H-14\_test\_plan.xlsx](inputs/H-14_test_plan.xlsx) · Excel workbook, 9 KB
- [H-14\_thread.eml](inputs/H-14_thread.eml) · email, 2 KB
- [probe\_and\_wire\_stock.xlsx](inputs/probe_and_wire_stock.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [H-14\_cover\_note.docx](output/H-14_cover_note.docx) · Word document, 38 KB
- [H-14\_drawing\_set\_RevA.pdf](output/H-14_drawing_set_RevA.pdf) · PDF, 100 KB
- [H-14\_plate\_RevA.dxf](output/H-14_plate_RevA.dxf) · CAD drawing (DXF), 36 KB
- [H-14\_probe\_and\_wire\_lists\_RevA.xlsx](output/H-14_probe_and_wire_lists_RevA.xlsx) · Excel workbook, 18 KB

H-14\_plate\_RevA.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="H-14_plate_RevA.dxf, page 1" width="420"></a>

H-14\_drawing\_set\_RevA.pdf (the first 1 of 8 pages):

<a href="preview/2.webp"><img src="preview/2.webp" alt="H-14_drawing_set_RevA.pdf, page 1" width="420"></a>

H-14\_cover\_note.docx:

<a href="preview/3.webp"><img src="preview/3.webp" alt="H-14_cover_note.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> The H-14 package is finished: an 8-sheet drawing set, the plate DXF, the probe and wire workbook, and a one-page cover note to Vikram. The head has 66 probes, all from free stock. The probe coordinates match across the drawings, the DXF and the workbook.
>
> **Different from what we were given**
> - **Frame wire to add:** J3-4 is dead, so J3-3 would carry the full 9.5 A return, and it is good for 7.5 A. Miguel needs to run 16 AWG black from TB-G to J3-11 before step 25. No other head uses that pin.
> - **Step 22:** K2_NO is at 120 VAC and was assigned to a 30 VAC meter channel. I moved it from MA12 to MB02.
> - **Steps 4 and 29:** the frame grounds 485_REF for H-12, which would short out the isolation step 4 measures. I put a UR1 relay contact in that line. Vikram closes it for step 29 only.
> - **Step 14:** the counter reads CLKO instead of the crystal pin, because a probe and coax could stop the crystal.
> - **Step 24:** BRK_GATE can't be probed. MA08 can show that the brake switches, but not the gate voltage itself.
> - **Step 30:** the brake has to stay ON at power-down, or LOAD1 can't drain the 24 V bus. Vikram should confirm on the first board that the bus gets under 2 V.
>
> **Before Friday and Monday**
> - **Homer's zero:** the DXF zero is the center of pin A, as DS-07 calls for. His blank file used the plate corner. Pin A is at 8.000, 1.900 from that corner.
> - **Thin spot:** probes 59 and 60 leave only .011 in. of plate between their holes.
> - **Spare probes:** this head uses the last free H187, S075 and S050 probes. Lead time is three weeks, so order spares now.
> - **Reducers:** Miguel needs two 22 AWG reducers for P3. They aren't on the stock sheet.
>
> **My assumptions**
> - The drawings are dated 4-16-26 and show J. Walker as drawn by. The checked box is blank.
> - Sheet 2 shows the pin faces with the head turned over on the bench. A small key shows them right side up.
>
> Files are in /work/output:
> - H-14_drawing_set_RevA.pdf
> - H-14_plate_RevA.dxf
> - H-14_probe_and_wire_lists_RevA.xlsx
> - H-14_cover_note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 66 hole positions match the board data and the spacing rules. The drawings, drill file and lists agree, the traps in the source files were caught, and each person is told what to do.
- **Nothing** (counts). Hole positions match the board data and drill file, spacing and stock rules are met, and the wiring agrees with the frame. Problems in the supplied information were caught, solved and clearly explained to each person.
- **Nothing**. Every probe position matches the board data and the drill file, spacing rules are met, and the wiring avoids the dead pin and unsafe meter channel. The note tells each person what to do.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The package is ready to drill and wire: hole positions, probe choices and wiring agree across the drawings, drill file and lists, and follow the shop standard. The note flags the test plan and frame problems clearly. No real mistakes were found.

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
| What it does best | It catches the hidden conflicts between test plan, frame and stock, and fixes each one with a clear, buildable wiring change. | It catches the hidden conflicts, such as the dead power pin, the 120-volt overload and the shorted isolation test, and draws a workable fix for each. | It catches the hidden conflicts (overloaded return pin, 120 VAC on a 30 VAC channel, grounded isolation line) and draws a workable fix for each. |
| What holds it back | Sheets are dense with small text, and a few choices, such as the 22 AWG reducers, still need checking at the bench. | Small, crowded labels on the layout sheets and a dense cover note make some details slower to pick out at the bench. | Sheets 1 and 2 are dense, with small crowded probe labels and tables that are harder to read at the bench. |
| Why this grade | The drawings, drill file and lists agree and follow the shop's standard. It spots the overloaded contact, the mains voltage on a low-voltage meter and the defeated isolation test, then tells each person what to do. | All four files are complete and agree: all 66 probe positions match between drill file and list. It fixes several traps that would damage equipment or fail good boards, and tells each person what to do. | The machinist can drill and the wireman can wire straight from it. Drawings, drill file and lists agree, the traps in the source files were caught and solved, and the one-page note tells each person what to do. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 66 probe positions from the access report (board turned 90 deg CCW, datum pin A). Every net, target, X and Y matches the probe list to .001.
- Compared the DXF with the probe list. All 66 full circles are on the right DRILL\_ layer at the right hole size and place, with nothing else on those layers. Inches, datum at 0,0, plate, pins and board outline correct.
- Checked DS-07 picking rules: minimum centers, target diameter, .060 from bottom-side bodies, .250 from 120 VAC probes, no-drill areas, bare metal against the coating keepouts. No violations.
- Checked probe counts against free stock: H187 3 of 3, S075 10 of 10, S050 2 of 2, S100 within stock. Spring force recomputes to 403 oz, 25.2 lb.
- Checked all 109 head wires by script against the frame pin list, the probe list and schematic sheets 3 to 8. Pins, signals, gauges and colors agree, no pin is used twice, and no probe is left unwired.
- Traced every test plan step to its resource. Moving K2\_NO to MB02, the UR1 contact in 485\_REF, CLKO for XTAL2, the BRK\_GATE no-access entry and the step 30 note are all sound and are in the cover note.
- Checked the step 25 current path. J3-4 is avoided, ADD-1 to J3-11 does not touch any other head, and the contact and probe loads are within limits.
- Checked head ID 14 (ID1, ID2, ID3 strapped), the SW1 interlock loop, the PE bond at E1, 120 VAC wire type and colors, and UART crossover. All correct.
- Checked the sheet 2 mirror view and the P1, P2 and P3 wire-side faces for a head turned left to right. Orientation and pin labels are correct.
- Looked at all eight drawing sheets, the cover note, the DXF image and a wire-list page. All readable, the cover note is one page, the title blocks are complete and the checked box is blank.

Inspector 2:

- Recomputed all 66 probe positions from the CAD access report, with the board turned 90 deg CCW onto pins A and B: every X, Y, net and target in the probe list matches, and so do the DXF holes
- DXF: inches, pin A at 0,0, not mirrored; 66 holes (3 at .1300, 51 at .0670, 10 at .0550, 2 at .0390), each on the right DRILL layer with nothing else on those layers
- DS-07 picking rules by script: minimum centers, target diameter, .060 from bottom side bodies, .250 from 120 VAC probes, and no-drill areas all pass; the 5 coated targets are soldered leads on nets with no usable bare target
- BRK\_FB: TP15 measures .242 and .225 from the 120 VAC probes, as stated, so using the D9 lead is justified
- Probe stock: free quantities, quantities used and what is left agree with the stock sheet; spring force recomputes to 403 oz, 25.2 lb
- Wire list against the probe list, the frame pin list and the schematic by script: nets, probes, pins and frame signals agree, every wire number is on the drawings, and gauges suit the receptacles
- Power path: 4.75 A each on J3-3 and J3-11 with the added wire, 1.9 A on each of five ground probes (2.4 A with one open), all inside limits; J3-11 is unused by any other head
- Plan conflicts checked: K2\_NO on mux A, 485\_REF tied to TB-G, XTAL2 loading, BRK\_GATE access and the LOAD1 drain path are all real, and each is handled on the drawings and in the cover note
- Head ID straps read 14; INTLK runs through SW1; PE runs to E1 and on to the gate; the 120 VAC wires are 600 V wire in their own bundle
- Sheet 2 view and connector pin faces: the left to right turnover, the row order and the open pins are correct
- All 8 drawing sheets, the cover note and the workbook pages were viewed: readable, title blocks complete, checked box blank, cover note is one page

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE ANSWERS ARE REACHED. Coordinates: CAD file is in mils, seen from the component side. TH1 (.125) is at 1250, 1250 and fits pin A. TH2 (.156) is at 7200, 5200 and fits pin B. The head blank puts pin B 3.950 left of and 5.950 above pin A, so the board sits turned 90 degrees counterclockwise. With CAD values in inches, plate X = -(Ycad - 1.250) and plate Y = Xcad - 1.250. The board goes component side up and the plate is drawn from that same side, so the DXF is not mirrored, although the probes touch the bottom. The cut corner of the board then clears load key pin K. A mirrored board can only meet both pins if it sits crooked on the plate. For spotting errors, TB1-1 comes out at (-0.560, 0.344) if mirrored and forced onto the pins, (0.100, 0.650) if flipped left to right, and (0.650, 0.100) if not rotated. From the plate corner, pin A is at (8.000, 1.900). REFERENCE PROBE SET, 65 probes. Net, board target, plate X and Y in inches, series and tip (C cup, K crown, N needle): +24V\_IN at TB1-1 (-0.100, 0.650) H187-C; +24V\_IN at TP1 (-0.350, 0.300) S100-K; BRK\_OUT at TB1-3 (-0.100, 1.050) H187-C; BRK\_OUT at TP30 (-0.750, 1.350) S100-K; BRK\_RTN at TB1-4 (-0.100, 1.250) H187-C; BRK\_RTN at TP31 (-1.110, 1.580) S100-K; GND at TP32 (-1.110, 1.820) S100-K; GND at TB1-2 (-0.100, 0.850) S100-C; GND at TP2 (-0.370, 0.800) S100-K; GND at TP3 (-0.370, 0.950) S100-K; GND at TP4 (-0.370, 1.100) S100-K; GND at TP5 (-0.370, 1.250) S100-K; GND at TP6 (-0.700, 1.900) S100-K; GND at TP14 (-0.950, 3.900) S100-K; GND at TP16 (-2.350, 5.550) S100-K; +24V\_F at TP7 (-1.000, 0.700) S100-K; +5V at TP48 (-2.600, 2.200) S100-K; +3V3 at TP9 (-1.350, 3.900) S100-K; VREF\_2V5 at TP39 (-3.150, 5.300) S100-K; AGND at TP37 (-3.350, 4.550) S100-K; LC\_SIG+ at TP40 (-3.450, 3.800) S100-K; LC\_SIG- at TP41 (-3.450, 3.920) S100-K; LC\_EXC- at TP42 (-3.450, 4.100) S100-K; K3\_COM at TP18 (-0.350, 3.800) S100-K; K3\_NO at TP19 (-0.350, 3.950) S100-K; LED1 at TP27 (-2.600, 3.850) S100-K; BOOT0 at TP29 (-2.400, 4.900) S100-K; DI1 at TP12 (-3.300, 0.550) S100-K; DI2 at TP13 (-3.300, 0.750) S100-K; -5V at TP36 (-3.100, 4.290) S075-K; AIN1\_F at TP33 (-3.100, 4.050) S075-K; AIN2\_F at TP34 (-3.100, 4.130) S075-K; LC\_AMP at TP35 (-3.100, 4.210) S075-K; TXD at TP20 (-2.150, 4.150) S075-K; RXD at TP21 (-2.150, 4.230) S075-K; CLKO at TP22 (-2.150, 4.310) S075-K; LED2 at TP24 (-2.150, 4.470) S075-K; WDO at TP25 (-2.150, 4.550) S075-K; NRST at J7-10 (-1.550, 5.428) S075-K; SWDIO at J7-2 (-1.750, 5.428) S050-K; SWCLK at J7-4 (-1.700, 5.428) S050-K; LC\_EXC+ at TB4-5 (-3.900, 3.100) S100-C; AI1+ at TB4-1 (-3.900, 2.500) S100-C; AI1- at TB4-2 (-3.900, 2.650) S100-C; AI2+ at TB4-3 (-3.900, 2.800) S100-C; AI2- at TB4-4 (-3.900, 2.950) S100-C; DI3 at TB3-3 (-3.900, 0.950) S100-C; DI4 at TB3-4 (-3.900, 1.100) S100-C; DI5 at TB3-5 (-3.900, 1.250) S100-C; DI6 at TB3-6 (-3.900, 1.400) S100-C; DI7 at TB3-7 (-3.900, 1.550) S100-C; DI8 at TB3-8 (-3.900, 1.700) S100-C; DI\_COM at TB3-9 (-3.900, 1.850) S100-C; K1\_COM at TB2-1 (-0.100, 2.350) S100-C; K1\_NO at TB2-2 (-0.100, 2.550) S100-C; K2\_COM at TB2-3 (-0.100, 2.750) S100-C; K2\_NO at TB2-4 (-0.100, 2.950) S100-C; RS485\_A at J5-1 (-1.250, 5.900) S100-C; RS485\_B at J5-2 (-1.350, 5.900) S100-C; ISO\_GND at J5-3 (-1.450, 5.900) S100-C; K1\_DRV at K1-1 (-1.450, 2.200) S100-N; K2\_DRV at K2-1 (-1.450, 2.850) S100-N; K3\_DRV at K3-1 (-2.550, 2.550) S100-N; BRK\_FB at D9-K (-1.650, 1.950) S100-N; LED3 at D5-A (-3.650, 5.600) S100-N. Counts: H187 3, S100 50 (20 cup, 25 crown, 5 needle), S075 10, S050 2. Total spring force 397 oz, about 24.8 lb. Other totals are fine when they follow from a different number of GND or AGND probes. ACCEPTABLE ALTERNATIVES: AGND at TP38 in place of TP37; LC\_EXC+ at TP43 in place of TB4-5; +24V\_IN force on TP1 and sense on TB1-1; GND jobs spread differently among TB1-2, TP2 to TP6, TP14 and TP16, as long as TP32 is only for the shunt and the sense probe is separate from the current probes; crown in place of cup on connector leads. Every other net in the list has only one legal target once the rules and stock are applied together (checked by computer search). WHY LED1 AND BOOT0 MOVE: TP20 to TP26 are .080 apart. Two S100 need .100 and an S100 next to an S075 needs .0875, so neighbors in that row must both be S075. TP33 to TP36 use four S075, and NRST at J7-10 needs one because its pad is only .030. That leaves five. TXD, RXD, CLKO, LED2 and WDO have no other legal pad (TP28 for WDO is over the stiffener), so LED1 and BOOT0 must go to TP27 and TP29. WIRE MAP (head pin to net). P1: A1 to A8 DI1 to DI8; A9, A10, A11 K1\_DRV, K2\_DRV, K3\_DRV; A12 LED1; B1 LED2; B2 LED3; B3 WDO; B4 BRK\_GATE open, no access; A13 and/or B13 GND and DI\_COM; A14 SWDIO; B14 SWCLK; A15 NRST; B15 GND; A16 +3V3; A17 RXD; B17 TXD; A18 GND; A19 CLKO; B19 GND; A20 AI1+; B20 AI1-; A21 AI2+; B21 AI2-; ID and INTLK as in c12. P2 HI/LO: A1/B1 +24V\_F/GND; 2 +5V/GND; 3 +3V3/GND; 4 -5V/AGND; 5 VREF\_2V5/AGND; 6 LC\_EXC+/LC\_EXC-; 7 TP31/TP32; 8 +24V\_F/TP30; 9 AIN1\_F/AGND; 10 AIN2\_F/AGND; 11 LC\_AMP/AGND; 12 open; 13 K3\_COM/K3\_NO; 14 ISO\_GND/GND; 15 BRK\_FB/GND; 16 open. A17/B17 LC\_SIG+/LC\_SIG-; A18/B18 LC\_EXC+/LC\_EXC-; A19 shield; A20 RS485\_A; B20 RS485\_B; A21 ISO\_GND; B21 strapped to B19; B22 BOOT0; A23 +3V3; A24 TP1; B24 GND sense; A25 and B25 open (LOAD1 uses local sense). P3: 1, 2 +24V\_IN; 3 and 11 GND; 4 open; 5, 6 BRK\_OUT; 7, 8 BRK\_RTN; 13 K1\_COM and K2\_COM; 15 strapped to 18 and 20; 17 K1\_NO; 19 K2\_NO; 24 E1. Frame addition: TB-G to J3-11, 16 AWG. ISOLATION DETAIL: frame relay FR3 already opens the A and B lines outside the bus test, so the reference wire is the only path that spoils step 4. UR1 is unused by this program and its contacts are free in the frame. SHUNT DETAIL: 8.0 A through 10 milliohms is 80.0 mV with only 1.5 mV allowed, so a stray 0.2 milliohm of board copper or contact resistance in the reading fails a good board. CHANGES THE NOTE SHOULD REPORT. To Vikram: step 14 net to CLKO, step 22 to MB02, close UR1 for step 29 only, step 24 has no probe (steps 25, 26 and 28 still prove the brake turns on). To Miguel: add the TB-G to J3-11 wire, leave J3-4 alone. To Homer: hole counts by series, all ten free S075 probes are used so there are no spares.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Board orientation. The access report (CAD mils, component side), the tooling holes and the head blank DXF must be combined to find a 90 degree turn and a new datum. Probing the bottom tempts people to mirror the drill file. A professional mirrors only the wiring side sheet.
- Coated boards. The access report marks vias and pads OPEN for solder mask only. The assembly drawing note and coating-mask layer show that returned boards are coated everywhere else. A professional uses bare pads, pierces coating only on through-hole leads with a needle, and lists BRK\_GATE as no access.
- Spacing against stock. The pad rows at .080 pitch, the small J7 pads, the probe allocation for other jobs and the stiffener location interact. Only LED1 at TP27 with BOOT0 at TP29 fits the ten free S075 probes.
- High current. Three H187 probes are free for four nets that carry 8 A or more. Only GND has enough other targets to be shared among S100 probes. At the connector, J3-4 is dead, and of the three spare contacts only J3-11 is unused by every other head, so the frame needs one added wire there.
- RS-485 reference. Test plan step 29 asks for ISO\_GND on 485\_REF and step 4 measures ISO\_GND to GND. Frame drawing sheet 3 shows 485\_REF tied to supply minus. A professional switches the reference with the free relay UR1.
- Crystal loading. The test plan asks for frequency at XTAL2. A probe and several feet of wire would disturb the crystal. The netlist shows CLKO carries the buffered clock, and it has a pad.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Are the holes in the plate DXF at the right coordinates from tooling pin A, not mirrored? | In the DXF, pin A is at 0,0, units are inches, and hole centers are within 0.003 in of: TB1-1 (+24V\_IN) (-0.100, 0.650); TB2-1 (K1\_COM) (-0.100, 2.350); TP18 (K3\_COM) (-0.350, 3.800); TP39 (VREF\_2V5) (-3.150, 5.300); J5-1 (RS485\_A) (-1.250, 5.900). Holes are full circles on the DRILL\_ layers at .130 (H187), .067 (S100), .055 (S075) and .039 (S050). If a target was not used, check another from the list in answers. |
| c2 | 6 | Does sheet H-14-2 show a true wiring side view and correct wire-side pin faces? | H-14-2 is the left-to-right mirror of H-14-1: pin A at lower left, pin B and the J7 and J5 probes mirrored with it, lettering readable, and printed X, Y values the same as on sheet 1. Pin faces of P1 and P2 from the wire side show A1 at upper left with row A over row B (the same way round as the frame receptacle mating face), and P3 runs 1 to 24 left to right. The same faces rotated 180 degrees are also right. |
| c3 | 9 | Are coated targets handled correctly: none on coated pads or vias, sharp tips through coating, BRK\_GATE left out? | All three: (1) +5V is probed at TP48, not TP8, which has no coating mask. (2) K1\_DRV, K2\_DRV, K3\_DRV, BRK\_FB and LED3 are probed on through-hole leads K1-1, K2-1, K3-1, D9-K and D5-A with the needle tip S100-N. (3) BRK\_GATE has no probe and is in a NO ACCESS table with the reason (only coated vias and a surface-mount pin), and the note tells Vikram step 24 loses its direct reading. |
| c4 | 9 | Were the nets whose obvious connector or test pad is blocked moved to the right pad? | All ten are right. Moved off the stiffener and bosses: DI1 to TP12, DI2 to TP13, LC\_SIG+ to TP40, LC\_SIG- to TP41, LC\_EXC- to TP42, K3\_NO to TP19. Moved away from 120 VAC probes (.250 rule): K3\_COM to TP18 (TB2-5 is .200 from K2\_NO) and BRK\_FB off TP15. Moved off a part body: VREF\_2V5 to TP39 (TP11 is .050 from U7). GND does not use TP17. |
| c5 | 8 | Does the crowded probe selection meet spacing and free stock together? | No pair is closer than the rule allows, and the count is S075 = 10 (14 on hand less 4 allocated), S050 = 2 (SWDIO, SWCLK), H187 = 3. This works only with LED1 at TP27 and BOOT0 at TP29. TXD, RXD, CLKO, LED2, WDO, AIN1\_F, AIN2\_F, LC\_AMP, -5V and NRST are the ten S075 probes. |
| c6 | 8 | Are the three free high-current probes on the right nets, with enough parallel probes on GND? | H187 probes on +24V\_IN (TB1-1), BRK\_OUT (TB1-3) and BRK\_RTN (TB1-4). The 9.5 A supply return on GND uses at least four S100 probes near TB1, such as TB1-2, TP2, TP3, TP4 (2.4 A each against 3 A), each with its own wire shown joining a bus or the two P3 contacts. 18 AWG or heavier wire runs to each P3 power contact. |
| c7 | 8 | Is the 9.5 A supply return given a second frame contact that no other head uses? | The drawing adds a frame wire from TB-G to J3-11, marked ADD, and the head uses P3-3 and P3-11 for PS1-. J3-4 is not used. The note gives the reason: J3-3 alone is good for 7.5 A beside a loaded contact and would carry 9.5 A; J3-9 is strapped to earth in H-07 and J3-10 to PS1+ in H-11. Miguel is told to add the wire. |
| c8 | 9 | Is ISO\_GND kept apart from GND during the isolation test, yet connected for the RS-485 test? | Recognises that the frame ties 485\_REF (J2-B19) to TB-G, which is supply minus, so a direct ISO\_GND to 485\_REF wire makes step 4 read near zero on every board. The schematic puts spare relay UR1 in that line (ISO\_GND to P2-A21, strap from P2-B21 to P2-B19, or the reverse) and Vikram is told to close UR1 only for step 29. Another switched arrangement that keeps both tests also earns full points. |
| c9 | 7 | Is the 8 MHz check taken from the buffered CLKO pad, not the crystal? | Step 14 uses CLKO at TP22, wired by coax to CTR1 (P1-A19) with the shield on CTR1\_RTN (P1-B19) and to a GND probe. No probe is on XTAL1, XTAL2 or a Y1 lead. The note tells Vikram why: probe and cable capacitance shifts or stops a crystal, and CLKO carries the same clock. |
| c10 | 6 | Do the 8 A voltage readings use their own probes at the right points? | The shunt reading (MA07) goes HI to TP31 and LO to TP32, the two pads beside R41, and to nothing else. The FET drop (MA08) goes HI to TP7 and LO to TP30, not to TB1-3. PS1 sense plus goes to TP1 and sense minus to a GND probe that carries no supply current. |
| c11 | 4 | Is the K2 120 VAC reading moved off the 60 V multiplexer, and reported? | K2\_NO goes to a 300 V channel: MB02\_HI (J3-19) with MB02\_LO (J3-20) strapped to AC1\_N (J3-15), or MB03. J2-A12 and J2-B12 carry no 120 VAC. The note tells Vikram that step 22 changes from MA12. |
| c12 | 6 | Are the easily missed straps, crossovers and gate wiring right on the schematic? | All five: (1) UART\_TX (P1-A17) to RXD and UART\_RX (P1-B17) to TXD. (2) ID1, ID2, ID3 (P1-B22, A23, B23) strapped to ID\_COM (P1-B24), ID0 and ID4 open. (3) INTLK\_A (P1-A25) through SW1 to INTLK\_B (P1-B25). (4) E1 gate stud to PE, P3-24. (5) AC1\_N (P3-15) strapped to the LO side of the mux B channel reading K1\_NO, P3-18. |
| c13 | 3 | Is the 20 mV load cell signal wired as a shielded pair grounded at one end? | LC\_SIG+ and LC\_SIG- run as one shielded twisted pair to P2-A17 and P2-B17. The shield lands on SIM\_SHLD (P2-A19) and is shown insulated at the probe end, or on LC\_SHLD only. It is not tied to GND, AGND or PE in the head. |
| c14 | 8 | Could Miguel wire and Homer check from the PDF at 11 x 17 without asking a question? | Every probe on the layout sheets has a readable number that does not overlap another, with enlarged details of the TP20 to TP29, TP33 to TP36 and J7 areas. Each schematic run can be followed from probe to P/J pin to resource. Pairs, shields, coax, relay, switch and straps are drawn as symbols, not only listed. Probe numbers, pins and coordinates agree in five random runs across PDF, DXF and workbook. |

Fatal mistakes:

- The plate DXF is mirrored, not rotated to the pins, or otherwise puts holes where the probes miss the board targets.
- The plate DXF or the head-to-frame wiring schematic is missing or will not open.
- The wiring puts PS1 minus on J3-10, which shorts the supply when head H-11 is fitted, or puts 120 VAC on a low-voltage logic pin.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
