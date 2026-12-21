# Redraw a press's pneumatic schematic as built

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Industrial Engineering Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 22028

> **O\*NET task:** Create or interpret engineering drawings, schematic diagrams, formulas, or blueprints for management or engineering staff.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Draw the current air schematic and timed sequence diagram for a brush factory's handle press, working from a mechanic's tubing list, an outdated drawing and catalog pages. |
|:---|:---|
| Employer (invented) | Seaview Brush Company, Inc., Bridgeport, CT |
| To hand over | Two-sheet 11 x 17 drawing, PDF and DXF |
| Time a person needs from scratch | **14 hours** (three estimates: 12, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Tamika Brown  
> **To:** Jonathan Daniels  
> **Date:** Monday, July 13, 2026, 8:12 AM  
> **Subject:** FW: Air schematic for HS-2
>
> Jonathan,
>
> See Russell's note below. Our only schematic for HS-2 is Rev A from 2009, and the machine has changed since. Please draw it as it stands today and issue it as HS2-P-001 Rev B, ECN 26-031, two 11 x 17 sheets on our border.
>
> Sheet 1 is the pneumatic schematic, shown at rest with air on. Keep the tags and the style of Rev A. Show valve port numbers, tube sizes, pressure settings and the limit switches.
>
> Sheet 2 is the sequence: cylinder motion and solenoids on/off against time, using the average of Keith's good cycles. Put a cylinder table on the same sheet with bore, rod, stroke, pressure, theoretical force out and back, and free air per cycle. Total the air in SCFM at 480 brushes an hour. Cylinders only, leave out the tubing and the blow-off.
>
> Where Keith's list and Rev A differ, go by Keith. The catalog pages cover the model numbers he wrote down.
>
> Send me one PDF with both sheets, plus the DXF, by end of day Wednesday. Sign Drawn and leave Checked and Approved blank.
>
> Thanks,  
> Tamika
>
> **Attached:** HS2-P-001_RevA_2009.pdf, HS-2_walkdown_2026-07-08.xlsx, HS-2_sequence_and_timing.xlsx, Kestrel_catalog_pages.pdf, SBC_B-size_border.dxf
>
> ---------- Forwarded message ----------  
> **From:** Russell Baker  
> **To:** Tamika Brown  
> **Date:** Friday, July 10, 2026, 3:47 PM  
> **Subject:** Air schematic for HS-2
>
> Tamika,
>
> I am getting a quote to replace the old PLC on HS-2 and put a safety dump valve at the air inlet. The controls shop wants a current air schematic and the sequence before they will price it. They also asked where air stays trapped in the machine after V1 is shut and locked, so please have that marked on the schematic.
>
> Keith traced the lines and timed it this week. His sheets are attached. I need to send the drawing out Thursday.
>
> Russell

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HS-2\_sequence\_and\_timing.xlsx](inputs/HS-2_sequence_and_timing.xlsx) · Excel workbook, 9 KB
- [HS-2\_walkdown\_2026-07-08.xlsx](inputs/HS-2_walkdown_2026-07-08.xlsx) · Excel workbook, 9 KB
- [HS2-P-001\_RevA\_2009.pdf](inputs/HS2-P-001_RevA_2009.pdf) · PDF, 187 KB
- [Kestrel\_catalog\_pages.pdf](inputs/Kestrel_catalog_pages.pdf) · PDF, 11 KB
- [SBC\_B-size\_border.dxf](inputs/SBC_B-size_border.dxf) · CAD drawing (DXF), 46 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HS2-P-001\_RevB.dxf](output/HS2-P-001_RevB.dxf) · CAD drawing (DXF), 191 KB
- [HS2-P-001\_RevB.pdf](output/HS2-P-001_RevB.pdf) · PDF, 45 KB

HS2-P-001\_RevB.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="HS2-P-001_RevB.dxf, page 1" width="420"></a>

HS2-P-001\_RevB.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="HS2-P-001_RevB.pdf, page 1" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="HS2-P-001_RevB.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Tamika,
>
> HS2-P-001 Rev B is ready: one PDF with both 11 x 17 sheets, plus the DXF. Drawn is signed. Checked and Approved are blank, so it needs both before Russell sends it out Thursday.
>
> **For Russell: trapped air after V1 is shut and locked**
> - **Where:** Air stays in one place, between the clamp pilot check (POC1) and the cap end of CYL-1, at up to 45 psi. It is hatched on sheet 1.
> - **When:** It happens only if V1 is shut, or air is lost, while the clamp is closed. The clamp then stays closed. At rest, as drawn, nothing is trapped.
> - **Release:** Push the bleed button on POC1. SV1's hand override will not work, because that valve needs air to shift.
> - **Dump valve:** One at the inlet will not release this air either. The controls shop should know that before they price it.
> - **Crimp ram (not trapped air, but a hazard):** CYL-3 is mounted rod down and only air holds it up. It can drop when V1 is shut or the dump valve opens, so it should be blocked before anyone reaches in.
>
> **Sheet 2 results**
> - The machine cycle averages 4.32 s over 11 good cycles. I left out cycle 6, the E-stop.
> - Cylinder air is 0.290 cu ft per cycle, or **2.32 SCFM at 480 brushes an hour**.
>
> | Cylinder | psi | Force out, lbf | Force back, lbf | SCFM |
> |---|---|---|---|---|
> | CYL-1 clamp | 45 | 141 | 128 | 0.11 |
> | CYL-2 push | 85 | 150 | 137 | 0.64 |
> | CYL-3 crimp | 85 | 1,068 | 1,001 | 1.53 |
> | CYL-4 eject | 85 | 32 (after spring) | 3 to 6 (spring only) | 0.04 |
>
> **Please check**
> - **R1 pressure:** It is drawn at 85 psi per Keith. Rev A says 80. If 85 is not what you want, the setting and the numbers above both change.
> - **CYL-4 out time:** It has no switch and Keith did not time it. That stroke is a dashed line across the 0.50 s its solenoid is on.
> - **SV1 at rest:** It stays in its last position, so I drew it with the clamp open, where the program leaves it at the end of a cycle.
> - **Dates:** I used 07/13/26 for both Drawn and the Rev B line. Rev A's revision date matched its approval date, so change the Rev B date if you follow that practice.
>
> In the DXF, both sheets are side by side in model space, with a layout tab for each.
>
> Jonathan
>
> Files are in output/:
> - HS2-P-001_RevB.pdf
> - HS2-P-001_RevB.dxf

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

- **Nothing**. The drawing matches Keith's survey and the catalog, the averaged timings and air figures check out, and the trapped air is correctly marked with how to release it. Both requested files are there, signed as asked.
- **Nothing** (counts). The drawing matches Keith's notes and the catalog. Timings, forces and air total check out, and the trapped air is correctly marked with how to release it. Both sheets and the DXF are ready for checking and sending.
- **Nothing**. The drawing matches Keith's walkdown and catalog data, the averaged times, forces and air totals check out, and the trapped air is correctly marked with how to release it. It can go for checking and out to the controls shop.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The two sheets show the machine's air system as it was traced, mark the one place air stays trapped and how to release it, and give correct timing, forces and air use. Checked against the source files, nothing was found wrong.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It finds the one place air stays trapped, hatches it on the schematic, and says when it happens and how to release it safely. | It correctly finds and hatches the one trapped-air pocket at the clamp cylinder, and says when it occurs and how to release it. | It marks exactly where clamp air stays trapped after lockout, when that happens and how to release it, on a correct as-built schematic. |
| What holds it back | Sheet 1 is fairly dense, with small text and heavy hatching over FC1, and SV1's detent is stated in words rather than drawn. | Small text is crowded in places, and the speed controls carry only a general type in the notes, not their individual model numbers. | Sheet 1 is dense with small lettering, and the speed control model sizes from the walkdown are not fully shown. |
| Why this grade | The drawing matches Keith's walkdown, the averaged times, forces and air use check out, and the trapped air is correctly marked with release instructions. It could go to the controls shop as is. | Every valve, tube size and setting I checked matches the walkdown, and the timing averages, forces and air use recompute correctly. The trapped-air safety question is answered fully. The controls shop could quote from it as issued. | Every machine change since 2009 is drawn correctly, and the timing averages, forces and air use check out. The trapped-air warning is right and practical. The controls shop could price from it without questions. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The drawing matches Keith's survey and the catalog, the timings and air figures recompute correctly, and the trapped air is marked in the right place. Only the normal check and approval signatures remain.
- **Nothing** (counts). The drawing matches Keith's parts and tubing lists, the timing averages and air figures check out, and the trapped air is correctly marked. Both files open properly. Only the normal checking and approval signatures remain.
- **Nothing**. The drawing matches Keith's list of parts and tubes, the trapped air is correctly marked, and the timing, force and air figures check out. Both requested files are there, ready for the normal checking and approval signatures.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The two-sheet drawing matches the traced lines, catalog symbols and timing records, and its force and air figures check out. It correctly marks the one place air stays trapped and how to release it. No mistakes were found.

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
| What it does best | It pinpoints the one place air stays trapped, when it happens and how to release it, and warns that the crimp ram can drop. | It finds the one place air stays trapped, marks it on the schematic, and says when it happens and how to release it. | It correctly finds and marks the one place air stays trapped, says when it happens, and explains how to release it safely. |
| What holds it back | Sheet 1 carries a lot of small text, and the trapped air is hatched on a clamp drawn open, where none is actually trapped. | Sheet 1 is tightly packed with small text, and speed control sizes are not shown by each tag. | Sheet 1 is crowded with small text notes, and the speed controls show only a general model type rather than full part numbers. |
| Why this grade | The drawing matches the technician's survey and the catalog, and the timing, force and air figures I recalculated agree. It answers the trapped-air safety question fully and flags the few items needing a decision. It could go to checking as is. | The drawing matches the walkdown, and the valve positions, averaged timing, forces and air use all check out. It also answers the trapped air safety question clearly and warns that the crimp ram can drop. | The drawing matches the mechanic's list, and the valve symbols, forces and air use check out. It answers the trapped-air question fully and warns about the falling ram, which many drafters would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Averaged the 11 good cycles (cycle 6 E-stop excluded): 0.411, 1.151, 1.81, 2.11, 2.445, 3.053, 3.424, 3.924, 4.203 and 4.324 s. All match sheet 2 and the message.
- Measured the chart bars and ramps on sheet 2: the scale is linear at about 320 px/s, and every step edge, LS4 at 1.81 and CYL-4 back at 4.20 land correctly.
- Checked solenoid on/off bars against the Steps tab and the IO addresses: all seven outputs are correct, including SV2-14 held through step 4.
- Recalculated the forces from bore, rod and pressure: 141/128, 150/137, 1068/1001 and 37.6-6=32, with spring 3 to 6. All match.
- Recalculated free air per cycle: 0.0141+0.0797+0.1911+0.0052=0.290 cu ft, x 8 per min = 2.32 SCFM. Matches.
- Traced every line in Keith's tubing list against sheet 1 (ends, ports and tube sizes, including 1/2 to QE1, the 1/4 pilot tee and 3/8 to R2 and SV5): all agree.
- Compared the valve symbols and rest positions with the catalog (SV1 D, SV2 E centre, SV3/SV4 S, SV5 NC, POC1, QE1, meter-out and meter-in): all correct.
- Checked removed and added parts: L1 and FC6 are gone, station 1 is blank, DB1 outlet 4 and SV4 port 2 are plugged, MF1 to MF5 are placed correctly, and settings are 85/45/65 psi.
- Worked the circuit with V1 shut in each valve state: the only trapped volume is POC1 OUT to the CYL-1 cap with the clamp closed. The bleed release, SV1 override and crimp ram drop statements hold.
- Checked limit switch positions and states at rest: LS3, LS5 and LS6 are made, at the cap ends, as listed.
- Checked the title block, revision block, ECN, sheet numbers and 11 x 17 page size: correct, with Checked and Approved blank.
- Opened and audited the DXF: no errors, inch units, both sheets in model space, two 17 x 11 layout tabs, and text that matches the PDF.
- Looked at both PDF pages at high zoom: nothing unreadable and no text collisions that hide information.

Inspector 2:

- Averaged the 11 good cycles (cycle 6 left out): LS1 0.41, LS2 1.15, LS4 1.81, SV3-14 off 2.11, LS5 2.44, LS3 3.05, LS6 3.42, SV4-14 off 3.92, CYL-4 back 4.20, SV5-14 off 4.32. All match sheet 2.
- Measured the time axis and bar ends on sheet 2: drawn to scale, and solenoid on/off spans match the PLC step list.
- Recalculated bore, rod, stroke, force out and back for all four cylinders from the catalog: 141/128, 150/137, 1068/1001, 32 and 3 to 6 lbf. All match.
- Recalculated free air: 0.014 + 0.080 + 0.191 + 0.005 = 0.290 cu ft per cycle, x 8 per minute = 2.32 SCFM. Matches.
- Checked every component tag, model, setting and limit switch on sheet 1 against the walkdown list: all match, including L1 and FC6 removed, R1 at 85 psi and R2 at 45 psi.
- Traced every line and tube size against the tubing list, including the 1/4 pilot tee to POC1, DB1 outlets, plugs and MF1 to MF5: all match.
- Compared valve, speed control, pilot check and quick exhaust symbols with the catalog (D, E, S, K2-NC, KFC-O, KFC-I, KPC, KQE): flow paths, port numbers and check directions are right.
- Worked out trapped air with V1 shut for each valve state: only POC1 OUT to CYL-1 cap end, with the clamp closed. Marking, release method and dump valve warning are right.
- Opened the DXF: no audit errors, two 17 x 11 layouts, text matches the PDF, and it renders the same content.
- Checked the title block, ECN, sheet numbers and revision block: correct, Drawn signed, Checked and Approved blank.
- Looked at the page images enlarged: no unreadable or colliding text that affects use.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Valve symbols from the model codes: SV1 (K4-D) 5/2 double solenoid detented, drawn unclamped (1>2, 4>5); SV2 (K4-E) 5/3 spring centered, exhaust center (4>5, 2>3, 1 blocked), drawn at center; SV3 and SV4 (K4-S) 5/2 single solenoid spring return, SV4 port 2 plugged; SV5 (K2-NC) 2/2 normally closed spring return.
   - The work **agrees**
2. Supply path: drop > V1 (shown open) > F1 > R1/G1 85 psi > DB1 with PS1 at 65 psi falling. DB1 feeds M1 port 1 (1/2), R2 (3/8) and SV5 port 1 (3/8); outlet 4 plugged. R2/G2 at 45 psi feeds SV1 port 1 only. L1 is gone and M1 station 1 is blank.
   - The work **agrees**
3. Working lines: SV1-4 > POC1 > FC1 > CYL-1 cap, SV1-2 > FC2 > CYL-1 rod with a 1/4 tee to the POC1 pilot (dashed); SV2-4 > FC3 and SV2-2 > FC4 to CYL-2; SV3-4 > QE1 > CYL-3 cap (1/2 tube), SV3-2 > FC5 > CYL-3 rod, no FC6; SV4-4 > FC7 > CYL-4 cap (1/4); SV5-2 > NV1 > NZ1. FC1 to FC5 are meter-out, FC7 is meter-in. MF1/MF2 on M1 galleries 3/5, MF3/MF4 on SV1 ports 3/5, MF5 on QE1.
   - The work **agrees**
4. Trapped air with V1 shut: only the CYL-1 cap end and line between the OUT side of POC1 and the piston, when the machine is stopped with the clamp closed (45 psi). It is released with the POC1 bleed button. All other lines vent back through V1 or out the valve exhausts, since both regulators pass reverse flow.
   - The work **agrees**
5. Average event times over the 11 good cycles (cycle 6 left out), seconds: LS1 0.41, LS2 1.15, LS4 1.81, SV3-14 off 2.11, LS5 2.45 (2.445), LS3 3.05, LS6 3.42, SV4-14 off 3.92, CYL-4 back 4.20, SV5-14 off and cycle end 4.32.
   - The work **differs, and the work is right**: LS5 averages 2.4445 s over the 11 good cycles, so 2.44 is right, not 2.45. All other times match.
6. Solenoid on times: SV1-14 0 to 0.41; SV2-14 0.41 to 2.45; SV3-14 1.15 to 2.11; SV2-12 2.45 to 3.05; SV1-12 3.05 to 3.42; SV4-14 3.42 to 3.92; SV5-14 3.42 to 4.32. The clamp stays closed from 0.41 to 3.05 with both SV1 coils off.
   - The work **differs, and the work is right**: Only the LS5 changeover differs: 2.44 is the correct rounding of 2.4445. All other on times match.
7. Theoretical force out / back, lbf (pressure x area; rods from catalog 5/8, 7/16, 1, 1/4 in): CYL-1 at 45 psi 141 / 128; CYL-2 at 85 psi 150 / 137; CYL-3 at 85 psi 1068 / 1001; CYL-4 at 85 psi 37.6 out before the spring, about 31.6 net at full stroke, spring return 3 to 6 lbf.
   - The work **agrees**
8. Free air per cycle at 14.7 psia, scf: CYL-1 0.0140, CYL-2 0.0797, CYL-3 0.1911, CYL-4 0.0052 (out stroke only), total 0.290. At 480 per hour (8 cycles per minute) that is 2.32 SCFM.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
