# Revise and test an oven controller board layout

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electrical and Electronics Drafters](../README.md) › demanding assignment for O\*NET task 21961

> **O\*NET task:** Key and program specified commands and engineering specifications into computer system to change functions and test final layout.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Take an oven controller circuit board from Rev C to Rev D, program its design rules, finish the layout, and test and document the result. |
|:---|:---|
| Employer (invented) | Meramec Oven Control Rebuilders, LLC, St. Louis, MO |
| To hand over | KiCad board file, KiCad custom rules file, and PDF layout test record with check plots |
| Time a person needs from scratch | **23 hours** (three estimates: 22, 23, 24) |
| Left for a person after the AI | **20 minutes**, so 98.6% of a person's time is saved (three judges: 20 minutes, 20 minutes, 20 minutes) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 35 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Judy Begay <jbegay@meramecoven.com>  
> **To:** Sophia Ortiz <sortiz@meramecoven.com>  
> **Date:** Monday, November 16, 2026, 8:12 AM  
> **Subject:** FW: OB-440 Rev D, ECO-2631 released to layout
>
> Ms. Ortiz,
>
> Please see Mr. Stone's message below. I should like you to take the OB-440 from Rev C to Rev D in KiCad: enter the change order and the design rules, finish the layout, and test it as LS-07 requires.
>
> Please return three files:
>
> 1. **OB-440_revD.kicad_pcb**, the finished Rev D board file, with its copper pours filled.
> 2. **OB-440_revD.kicad_dru**, the rules file it was tested under.
> 3. **OB-440_revD_layout_test_record.pdf**, the layout test record with its check plots, bound as one document.
>
> Mr. Stone will release the bare boards to Mississippi Valley Circuits from your board file, and Ms. Park will write the firmware from your pin table. The record should therefore be complete enough for both of them to work from without coming back to you.
>
> Mr. Stone and I will be at a customer's plant until Thursday and cannot be reached. Where the papers leave a choice to layout, please make it and state your reason in the record. If you find something that is not yours to change, please say so there and recommend what should be done.
>
> Respectfully,
>
> Judy Begay  
> Meramec Oven Control Rebuilders, LLC  
> St. Louis, Missouri
>
> ---------- Forwarded message ----------  
> **From:** Douglas Stone <dstone@meramecoven.com>  
> **To:** Judy Begay <jbegay@meramecoven.com>  
> **Cc:** Selam Park; Mark Dean  
> **Date:** Friday, November 13, 2026, 4:47 PM  
> **Subject:** OB-440 Rev D, ECO-2631 released to layout
>
> Ms. Begay,
>
> ECO-2631 for the Tower Grove ovens is ready for layout. I attach the order, the Rev D connection list and bill of material, Mr. Dean's mounting drawing, the pattern for the new steam relay, Ms. Park's signal list, and the board house's capability sheet. The Rev C board, its rules file and its 2021 test record are attached as the starting point, together with LS-07 and Ms. Kaplan's letter describing the new installation.
>
> The circuit is settled. I ask that the board outline, connectors and fixings be held to the drawing, because the console panels are already being cut.
>
> Respectfully,
>
> Douglas Stone

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ECO-2631\_OB-440.docx](inputs/ECO-2631_OB-440.docx) · Word document, 38 KB
- [LS-07\_layout\_standard.pdf](inputs/LS-07_layout_standard.pdf) · PDF, 6 KB
- [MVC\_capability\_sheet\_PC-2.pdf](inputs/MVC_capability_sheet_PC-2.pdf) · PDF, 3 KB
- [OB-440\_revC.kicad\_dru](inputs/OB-440_revC.kicad_dru) · KICAD_DRU file, 2 KB
- [OB-440\_revC.kicad\_pcb](inputs/OB-440_revC.kicad_pcb) · KICAD_PCB file, 241 KB
- [OB-440\_revC\_layout\_test\_record.pdf](inputs/OB-440_revC_layout_test_record.pdf) · PDF, 5 KB
- [OB-440\_revD\_BOM.xlsx](inputs/OB-440_revD_BOM.xlsx) · Excel workbook, 8 KB
- [OB-440\_revD\_netlist.csv](inputs/OB-440_revD_netlist.csv) · CSV table, 3 KB
- [RT16-12\_land\_pattern.kicad\_mod](inputs/RT16-12_land_pattern.kicad_mod) · KICAD_MOD file, 1 KB
- [SK-440-D\_mechanical.dxf](inputs/SK-440-D_mechanical.dxf) · CAD drawing (DXF), 74 KB
- [Tower\_Grove\_letter\_2026-10-19.docx](inputs/Tower_Grove_letter_2026-10-19.docx) · Word document, 37 KB
- [U1\_signal\_list\_firmware.xlsx](inputs/U1_signal_list_firmware.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [OB-440\_revD.kicad\_dru](output/OB-440_revD.kicad_dru) · KICAD_DRU file, 7 KB
- [OB-440\_revD.kicad\_pcb](output/OB-440_revD.kicad_pcb) · KICAD_PCB file, 415 KB
- [OB-440\_revD\_layout\_test\_record.pdf](output/OB-440_revD_layout_test_record.pdf) · PDF, 1.1 MB

OB-440\_revD\_layout\_test\_record.pdf (the first 2 of 9 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="OB-440_revD_layout_test_record.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="OB-440_revD_layout_test_record.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Ms. Begay,
>
> The OB-440 Rev D board file, rules file and layout test record are finished. My script test found no spacing or width violations, no opens and no shorts. KiCad was not available to me, so the board needs one check in KiCad before it goes out.
>
> **To settle before release (section 11 of the record)**
> 1. **KiCad check.** I tested the files, and filled the copper pour, with a script that applies the rules file. Before sending the board to Mississippi Valley Circuits, Mr. Stone should open it in KiCad 8, refill the pour and run the design rule check once.
> 2. **Copper weight.** Order 1 oz, not the 2 oz on the bill of material. The display connector's pins are too close together for the board house's 2 oz limits. The load conductors are sized for 1 oz.
> 3. **Line terminal J1.** It is rated 10 A and will carry 14.5 A. I recommend the TB20-762-2, which fits the same pattern.
> 4. **Load plugs.** The customer wants to re-use the present plugs. They must be confirmed for 14.4 A on the common and 12.0 A on the steam output.
>
> The record also lists open points on the OK1 approval, standoff height, the PS1 heat spreader and the 30 A supply.
>
> **Layout decisions**
> - **Pollution degree 3.** The side console has flour film and morning condensation, and the customer wants no coating. Mains to low-voltage spacing therefore rises from 5.0 to 8.0 mm. The least measured is 8.10 mm.
> - **Slot under OK1.** Its pin rows are only 6.02 mm apart, so I added a slot. The surface path around it is 9.31 mm.
> - **Controller pins.** The three pins named in the order could not serve the three new signals, because two of them are analog inputs only. I moved two existing signals, which is the fewest possible.
>
> | Signal | U1 pin |
> |---|---|
> | VENT_PWM | 1 |
> | HUM_AIN | 19 |
> | SETPOT (was 23) | 22 |
> | BUZZ (was 1) | 23 |
> | TC2_CS | 26 |
>
> Ms. Park has the full 32-pin table in section 7.
>
> The outline, connectors and fixings match SK-440-D. I left "Tested by / date" blank for signature and dated the board's title block November 16, 2026.
>
> Files are in /work/output:
> - OB-440_revD.kicad_pcb
> - OB-440_revD.kicad_dru
> - OB-440_revD_layout_test_record.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The layout, spacing, pin table and record are sound and complete enough to build and program from. But this mains-voltage board was never opened in the design program, so that one check must come before ordering.
  - Open the board in KiCad 8 with its rules file, refill the copper, run the built-in check, and confirm the courtyard error and silkscreen warnings it lists are harmless. (20 minutes)
- **20 minutes** (counts). The layout, safety spacings, pin table and record are sound, and open engineering points are clearly flagged. But the maker never ran the board through the company's own design program, so that check must precede ordering.
  - Open the board in KiCad 8, refill the copper, run the design check once, confirm the unpredicted courtyard error and silkscreen warnings are harmless, and save the file for the board house. (20 minutes)
- **20 minutes**. The board is sound: safety spacings, heavy conductors, connections and controller pins all hold up, and the record is thorough. But it was tested only by a homemade script, so the standard design-program check must be run before manufacture.
  - Open the board in KiCad 8, refill the copper areas, run the program's own rule check, and confirm the one overlap error and the silkscreen warnings are harmless. (20 minutes)

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The record tells Mr. Stone to expect only one courtyard 'notice' and some library notices from the KiCad check. KiCad 8 actually rates the courtyard item an error and adds 22 silkscreen warnings. None affects spacing, width or connections. *(fact or figure)*

The verdict: The board is sound: a real KiCad 8 check finds no spacing, width or connection faults, and the record is thorough and flags the right engineering concerns. Its only slip is an incomplete list of the harmless warnings KiCad will show.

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
| What it does best | It catches the damp, floury location, widens the mains spacing to suit, slots under the optocoupler, and proves each figure with a measured location. | It spots the wetter, dirtier location, raises mains spacing to 8 mm, and adds a slot where the optocoupler could not otherwise comply. | It moves the board to pollution degree 3, holds 8 mm mains spacing throughout, and slots the optocoupler where its pins are too close. |
| What holds it back | It was never run in KiCad, and the record understates the courtyard error and silkscreen warnings Mr. Stone will see there. | It was never run through KiCad itself, so the engineer must refill the pour and run the check before ordering boards. | The board was never run through KiCad itself, so Mr. Stone must refill and check it, with a slightly wrong list of expected notices. |
| Why this grade | The board meets the stricter safety spacing, carries the heavier current and fits the panel. The record gives firmware and purchasing what they need and flags real problems, such as an underrated terminal. Only harmless slips were found. | The board is finished and meets the stricter safety spacing. It corrects the impossible pin assignment and rejects the unworkable 2 oz copper. It also flags the under-rated terminal. The only slips are harmless, and the missing KiCad check is plainly disclosed. | The board is finished and safe to build. It catches the harsher location, the 2 oz copper conflict, the underrated terminal and the unusable controller pins. Many experienced drafters would miss at least one. Only a confirming KiCad check remains. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran the issued board and rules file through KiCad 8.0.9 design rule check, as issued: no clearance, width, hole or connection violations and 0 unconnected items. The only errors were the J3/F1 courtyard overlap and one keep-out hit at H4.
- Refilled the pour in KiCad and ran the check again: the H4 error cleared, leaving only the J3/F1 courtyard error and warnings.
- Put deliberate faults on a copy of the board: the mains-to-mains, mains-to-low-voltage, earthed-metal, OK1 slot, edge/slot and track-width rules all caught them, so the rules file works.
- Re-measured the copper separately in plan view: mains to low voltage 8.10 mm, OK1 path round the slot 9.32 and 9.58 mm, H5 to L1 5.46 mm, H1 to J3-1 5.58 mm, mains to mains 3.23 mm. All agree with the record.
- Checked pollution degree 3 and the 3.2 / 4.0 / 8.0 mm values against LS-07 Table 1 and the customer's letter: correct.
- Recalculated the IPC-2221 widths: 14.5 A needs 7.89 mm, 14.4 A needs 7.81 mm, 12.0 A needs 6.07 mm. The drawn widths of 8.5 and 6.5 mm are enough, and the temperature rises are right.
- Compared every pad with the Rev D netlist: 206 lines and 53 nets. The only differences are the five U1 pins that layout assigned or moved, and board and record agree on them.
- Checked the U1 pin choice against the ATmega328P pin functions and Ms. Park's notes: valid, and two moved signals is the fewest possible. The 977 Hz figure is right.
- Checked connector and fixing positions, the outline and the new footprints against SK-440-D, the K3 land pattern and the bill of material: all match.
- Checked the 1 oz / 2 oz argument, slot size, via ring, mask web and cost saving against sheet PC-2: correct.
- Checked capacitor distances, thermocouple routing (top layer, no vias, 39.5 mm or more from mains) and the one-piece ground pour: as stated.
- Looked at plots A to D and the record pages: readable, and they match the board file.

Inspector 2:

- Ran KiCad 8.0.9 DRC on the issued board with its rules file: no clearance, width, hole, edge or connection errors and 0 unconnected items. Tightening the rule values made the rules fire, so they do load.
- Refilled the pour in KiCad 8 and re-ran DRC: the only error left is the J3/F1 courtyard overlap. Plan-view pour spacing is still 8.10 mm.
- Recomputed plan-view mains to low voltage across both layers with separate geometry code: least is 8.10 mm away from OK1, as stated.
- Recomputed the path round the OK1 slot: 9.31 mm (pins 1 to 4) and 9.58 mm (pins 2 to 3). The slot is closed, 2.0 x 10.5 mm, and 2.01 mm from copper. All agree.
- Mains to mains 3.23 mm, K1/K2 pads 2.88 mm, K3 pads 2.50 mm, OK1 pads 0.94 mm, H5 hex standoff to L1 5.46 mm: all agree.
- IPC-2221 widths and temperature rises recalculated for every load conductor, including 92 °C at 30 A: all agree.
- Board pads compared with the Rev D netlist (206 connections, 53 nets): only the five U1 assignments listed in the record differ.
- U1 pin table checked against the board, the ATmega328P functions and Ms. Park's list: valid, and two moves is the minimum.
- Connector pins, holes and outline compared with SK-440-D: they match. Values and land patterns match the BOM; D3 and R9 are gone.
- The 1 oz argument, the price saving (\$6.45 each, \$161.25 in all) and the lead-time saving checked against sheet PC-2: correct.
- Decoupling distances, thermocouple routing, ground plane area and the moved/unmoved counts checked: they agree to rounding. File hashes match the record.
- All plot pages viewed: legible and consistent with the board file.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. COORDINATES. Board coordinates here are millimetres from the top left corner, y downward. Add 50 to both for the KiCad file. The mounting drawing uses the lower left corner, so y(drawing) = 100 - y.
   - The work **agrees**
2. SPACING. Pollution degree 3, 240 V: mains to other mains net 3.2; mains to earthed metal 4.0; mains to low voltage 8.0 in plan view. Mains nets are L1, L2, L1\_F, OUT1, OUT2, OUT3, DOOR, DOOR\_R and OPTO\_A. Under these values the Rev C board fails at: ground plane (5.25 mm), D1 and R8 and their tracks (6.15 to 6.7 mm), the 12 V relay-coil track, OK1 and the copper at its pins (6.02 mm), L2 beside R1, R2 (2.0 mm). L1 to K2 and K3 pin 4 measures 2.93 mm but falls under the 4 mm pin allowance, so either leaving or correcting it is acceptable.
   - The work **agrees**
3. OK1. Pads 1 and 2 are at (35, 44) and (37.54, 44); pads 4 and 3 at (35, 51.62) and (37.54, 51.62). A straight slot centred at y = 47.8 needs about 3.2 mm beyond the pad centres at each end, about 9 mm overall, for an 8.0 mm path at 1.5 mm width. The reference layout used a slot 2.0 mm wide from x = 31 to 43 with a 9.3 mm path.
   - The work **agrees**
4. CONDUCTORS. IPC-2221 external: A (sq mil) = (I / (0.048 x dT^0.44))^(1/0.725), dT = 20 C, 1 oz = 1.378 mil (35 µm).<br>12.0 A: 329.5 sq mil; 6.07 mm in one layer; 2.33 mm on each of two layers at 6.0 A each; 3.04 mm single in 2 oz.<br>14.4 A: 423.8 sq mil; 7.81 mm in one layer; 3.00 mm on each of two layers at 7.2 A each; 3.91 mm single in 2 oz.<br>2.4 A (L1 beyond K3): 0.66 mm. 2.0 A: 0.51 mm. The existing 1.5 mm is ample for those.<br>A worker who uses IPC-2152 or adds margin is right so long as the copper is no narrower than these figures. A single-layer L1 or L2 of 7.8 mm or more also passes. Where the two layers are not both present, the remaining layer must be full width.
   - The work **agrees**
5. COPPER. 1 oz. J5 pads are 0.30 mm at 0.50 mm pitch, gap 0.20 mm. Capability is 0.15 mm at 1 oz and 0.25 mm at 2 oz.
   - The work **agrees**
6. U1 PINS. Fixed: 3 to 11, 15 to 18, 20, 21 and 27 to 32. Movable positions: 1, 2, 12, 13, 14, 19, 22, 23, 24, 25, 26. Signals for them: digital BUZZ, LED\_RUN, TC1\_CS, TC2\_CS, DISP\_CS, DISP\_DC; PWM VENT\_PWM, DISP\_BL; analog HUM\_AIN, SETPOT, KEY\_A. Timer outputs are on 1 (OC2B), 13 (OC1A), 14 (OC1B); 9, 10 and 15 also have them but are frozen. One good answer: 1 VENT\_PWM, 19 HUM\_AIN, 22 SETPOT, 23 BUZZ, 26 TC2\_CS, all others as Rev C. Swapping 19 and 22, using KEY\_A in place of SETPOT, swapping 23 and 26, or moving DISP\_CS from 14 in place of BUZZ from 1 is equally good. Two moved signals is the minimum.
   - The work **agrees**
7. J1. TB10-762-2 rated 10 A, load 14.4 A. Recommend TB20-762-2, same pattern (stated in the bill of material against J2).
   - The work **agrees**
8. H5. Centre (64, 24). Mains copper must be 8.0 mm or more from that centre. A straight L2 run along y = 8 from J1-2 to J2-1 clears it.
   - The work **agrees**
9. FEASIBILITY. A complete two-layer solution at 1 oz exists and was checked by script: L1 3.2 mm wide on both layers down x = 45 and along y = 37.9 to K3, L2 3.2 mm on both layers along y = 8, OUT3 2.6 mm on both layers at x = 81.6, thin L2 feed taken round the top of J1-1 on the bottom layer, ground plane edge at y = 50.1 (53.1 left of x = 46), D1 and R8 at y = 52.8, K3 pin 1 at (78, 56.5). It measured 8.05 mm mains to low voltage, 3.2 mm mains to mains, 5.6 mm to the nearest screw head, no opens and no shorts. Other placements of K3 and other routes are acceptable if they meet the same figures.
   - The work **agrees**
10. HOW TO CHECK WITHOUT KICAD. The board file is plain text. Each track is a 'segment' with start, end, width, layer and net number; net numbers are listed near the top; filled ground copper is under 'filled\_polygon'; the slot appears as lines and arcs on 'Edge.Cuts'.
   - The work **does not give this**: A note on checking method, not something the request asked for.

</details>

<details>
<summary>Complications built into the files</summary>

- Pollution degree. The 2021 record and rules use degree 2. The letter describes flour film and expected condensation in the new console and forbids coating, so LS-07's definitions give degree 3, and 2.0/2.5/5.0 mm becomes 3.2/4.0/8.0 mm. This changes the rules, the plane, D1, R8, several tracks and OK1. A professional decides this first.
- Optocoupler OK1. Its 6.02 mm pad gap passed at 5.0 mm and fails at 8.0 mm. LS-07 allows a slot 'following the usual measuring practice'. The board house can cut 1.0 mm, but under IEC 60664-1 measuring practice a gap narrower than 1.5 mm is treated as bridged at degree 3. A professional cuts 1.5 mm or wider and checks the path round the ends.
- Current in the whole loop. The order speaks of the steam output only. L1 and L2 carry the sum of the loads (the letter says they run together), so they need more copper than OUT3. 2 oz copper would help but the 0.20 mm gaps at J5 rule it out. A professional stays at 1 oz and runs the conductors on both layers in parallel between plated holes, which then forces the thin L2 feed to the supply module to be rerouted so that it does not cut the bottom copper of L1.
- Controller pins. The order says three free pins match three new signals. Pins 19 and 22 are analog-only, and pin 26 has no PWM. Exactly 11 movable positions remain for 11 signals, so both analog-only pins must take analog signals, one of SETPOT or KEY\_A (or both) has to move, and BUZZ or DISP\_CS gives up a timer pin to VENT\_PWM.
- Terminal block J1. It is not on the change list and the bill of material still shows the 10 A type. Found only by adding the loads and comparing with the rating. Flag it and recommend TB20-762-2.
- New fixing H5. It has no net, so a normal clearance test does not see it as earthed metal. LS-07 measures from the 8 mm screw head on the drawing, and Rev C's L2 track runs 1.25 mm from it.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | Record assigns pollution degree 3 from the installation, not degree 2 carried over from Rev C. | The record states pollution degree 3 and gives the reason from the customer's letter: flour film plus regular morning condensation in a louvered console over the steam vent, and no coating allowed. It takes the 125 to 250 V, degree 3 row of LS-07: 3.2 mm functional, 4.0 mm basic, 8.0 mm reinforced. |
| c2 | 6 | The .kicad\_dru file carries all the spacing values, and the optocoupler exception is confined to OK1. | Open the file as text. Mains to low voltage is 8.0 mm, mains to mains 3.2 mm, and there is a rule for mains copper to the mounting screws equal to 4.0 mm from an 8 mm head (about 5.85 mm from the edge of the 4.3 mm hole, or 8.0 mm from its centre). Any relaxation names OK1 (or K1 to K3 own pins for the 3.2 mm rule) and gives a reason in a comment. The general 8.0 mm rule is not reduced. |
| c3 | 13 | On the board, all low-voltage copper is 8.0 mm or more from mains copper in plan view, both layers. | Away from OK1, no low-voltage pad, track, via or filled ground plane lies within 8.0 mm of mains copper seen from above, even on the opposite layer. Compare the top edge of the ground plane and the parts D1, R8, the 12 V track to the relay coils and DOOR\_N with the lowest mains copper. Rev C had the plane at 5.25 mm and D1 and R8 at 6.15 mm, so all of these must have moved back (or the mains copper moved up). |
| c4 | 9 | OK1 reaches 8.0 mm by a slot at least 1.5 mm wide and long enough, or by a wider part. | OK1's pads are 6.02 mm apart (7.62 mm rows, 1.6 mm pads), which fails 8.0 mm. The board has a routed slot on Edge.Cuts between pins 1-2 and pins 3-4, at least 1.5 mm wide (the accepted minimum for a gap to count at pollution degree 3) and about 9 mm long or more, centred near the part, so the surface path round either end is at least 8.0 mm. The record states that path. Also accepted: a 10.16 mm lead-form optocoupler with pads at least 8.0 mm apart, reported as a part change for engineering. |
| c5 | 11 | L1 from J1 to K3, and L2 from J1 to J2, are both sized for the total 14.4 A. | The record recognises that the line feed and the common return carry all three loads together, 12.0 + 2.0 + 0.4 = 14.4 A (14.5 A with the electronics is also right). On the board both L1 (J1-1 to the K3 COM pins) and L2 (J1-2 to J2-1) have enough copper: about 7.8 mm total width in 1 oz, for example 3.0 mm or more on each of two layers. Necks within 3 mm of a pad are allowed. |
| c6 | 5 | OUT3 is sized for 12 A by IPC-2221 at 20 °C rise, and the record shows correct required widths. | OUT3 from the K3 NO pins to J2-2 is at least about 6.1 mm of 1 oz copper in total, or 2.3 mm or more on each of two layers. The record's required widths agree within about 5% with: 12 A, 6.07 mm single or 2.33 mm per layer; 14.4 A, 7.81 mm single or 3.00 mm per layer (external conductors, 35 µm). |
| c7 | 6 | Copper weight is settled at 1 oz, because 2 oz cannot hold the 0.5 mm display connector. | The record rejects the 2 oz entry and confirms 1 oz finished copper. Reason: J5 has 0.3 mm pads at 0.5 mm pitch, leaving 0.20 mm gaps, and the board house needs 0.25 mm for 2 oz; J5 cannot change because the customer's display cable is re-used. The load conductors are sized for 1 oz. |
| c8 | 8 | U1 pins 19 and 22 carry only analog inputs, and the record says why the engineer’s count fails. | Pins 19 (ADC6) and 22 (ADC7) of the 32-pin ATmega328P are analog inputs only and cannot drive an output. On the board and in the pin table both carry analog signals, being two of HUM\_AIN, SETPOT and KEY\_A, with the third on one of pins 23 to 26. TC2\_CS is on a true digital pin. The record tells engineering that the three open pins do not fit the three new signals as they stand. |
| c9 | 6 | VENT\_PWM and DISP\_BL are on hardware PWM pins, with frozen signals unmoved and few moves. | VENT\_PWM and DISP\_BL occupy two of pins 1 (PD3), 13 (PB1) and 14 (PB2), the only movable-signal pins with timer outputs. The relay drives (9, 10, 11), SPI (15 to 17), I2C (27, 28), serial (30, 31), RESET (29), crystal (7, 8) and DOOR\_N (32) are where they were. Only two existing signals move, the least possible, for example SETPOT to 22 and BUZZ to 23 or 26. |
| c10 | 5 | H5 is at the drawing position with mains copper at least 4.0 mm from its 8 mm screw head. | H5 is 64 mm from the left edge and 24 mm below the top edge (64, 76 from lower left; 114, 74 in the KiCad file). No mains copper on either layer is within 8.0 mm of its centre. Rev C's L2 track at y = 18 mm, which would pass 1.25 mm from the head, has been moved. The record reports the measured distance or the rule applied. |
| c11 | 4 | Different mains nets are at least 3.2 mm apart on each layer. | Measured on each layer, outside the 4 mm pin allowance. Places that failed in Rev C are corrected: the bottom-layer L2 track beside R1, R2 and the DOOR\_R and OPTO\_A pads (2.0 mm). New wide L1, L2 and OUT3 copper also keeps 3.2 mm from its neighbours, and the thin L2 feed to the left side does not come too close to L1 where they cross or run together. |
| c12 | 6 | Record flags that terminal block J1 is rated 10 A but will carry 14.4 A, and recommends the replacement. | Under matters for engineering, the record says J1 (TB10-762-2, 10 A) is overloaded at 14.4 A. The order upgraded only J2. It recommends TB20-762-2 (20 A), which fits the same land pattern, and leaves the bill of material for engineering to change, or marks the change as needing approval. |
| c13 | 9 | Every Rev D connection is made in the board file, with no opens, shorts or leftover Rev C parts. | All added parts are present and fully routed (U5, J7, C13, R13, J8, R14, C14, J9, Q1, R15, R16, new K3, H5), with D3 and R9 removed. K3 pins 3 and 6 both join L1, and pins 4 and 5 both join OUT3. J7, J8 and J9 pin 1 are at x = 28, 46 and 104 mm, 6 mm from the lower edge. Ground reaches every ground pin through the refilled plane. A connection check against the supplied netlist gives no differences except the assigned U1 pins. |
| c14 | 5 | The record gives measured results that match the board, all 32 pins, and plots a reader can check. | Least measured spacings are given with positions and agree with the issued board within 0.1 mm. All 32 U1 pins are listed with changes marked. Plots show both copper layers and the component side, sharp enough to find the barrier, slot and load conductors. The TC2 pair runs side by side on one layer without vias, and unaffected parts remain where Rev C had them. |

Fatal mistakes:

- The board file is missing, will not open as a KiCad board, or is Rev C with only its title changed.
- Mains copper is joined to low-voltage copper, or comes within 5.0 mm of it anywhere other than across OK1's own pins.
- OUT3 still runs through the original 1.5 mm single-layer track, or is open, so the steam output would burn or not work.
- The record claims a clean test while many nets in the issued file are plainly unrouted or shorted.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
