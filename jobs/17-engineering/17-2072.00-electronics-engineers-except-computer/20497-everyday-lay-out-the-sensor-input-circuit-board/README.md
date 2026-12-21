# Lay out the sensor input circuit board

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electronics Engineers, Except Computer](../README.md) › everyday assignment for O\*NET task 20497

> **O\*NET task:** Operate computer-assisted engineering or design software or equipment to perform electronics engineering tasks.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Place and route a two-layer, 49-footprint isolated sensor input board from a frozen schematic, then produce the board file, fabrication files and prints. |
|:---|:---|
| Employer (invented) | Poso Creek Sorting Equipment, Inc., Bakersfield, CA |
| To hand over | Routed KiCad board file, Gerber and drill ZIP, and four-sheet PDF of prints |
| Time a person needs from scratch | **10 hours** (three estimates: 10, 10, 11) |
| Left for a person after the AI | **53 minutes**, so 91.2% of a person's time is saved (three judges: 35 minutes, 53 minutes, 60 minutes) |
| Mistakes that matter | **3** |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order ENG-2638**  
> **Opened:** Tuesday, July 14, 2026  
> **Requested by:** Emma Murray, Electronics Engineering (emurray@posocreeksort.com)  
> **Project:** Pistachio line sensor retrofit  
> **Board:** PCB-0417 Rev A, 4-channel isolated sensor input  
> **Needed by:** end of day Thursday, July 16
>
> Hi there,
>
> Good news: Kai signed off the schematic for the sensor input board last week, so it's ready for layout, and I'd love for you to take it from here.
>
> Could you please place and route PCB-0417 and put together the release package? Priya is ordering 30 bare boards from Cal-Mesa on Friday morning, and Logan's bench will stuff them by hand. The first ones go to Russell's field crew before harvest starts.
>
> I've set up the KiCad 8 board file for you. The netlist is loaded, and the outline, mounting holes and connectors are already placed and locked to match Andrew's enclosure drawing. Everything else is parked off to the right, waiting for a home. The schematic and parts are frozen, so please leave those as they are.
>
> Two layers, all parts on top, and our usual rules in ED-012. Russell's crew wires these from the silkscreen, often up a ladder with a flashlight, so please mark every terminal clearly: 24V and 0V on the supply, then IN1 to IN4 with 24V, SIG and 0V on each. The LEDs should read PWR and IN1 to IN4 in the same way.
>
> When you're done, please attach to this work order:
>
> 1. The finished board file, `PCB-0417.kicad_pcb`
> 2. The fab files for Cal-Mesa, `PCB-0417-A_fab.zip` (Gerbers and drill)
> 3. The prints, `PCB-0417-A_prints.pdf`
>
> Priya will send the ZIP and sheet 1 of the prints straight on to Cal-Mesa, so they should be ready to order from.
>
> Thank you so much. This one is going to make a lot of people's August easier!
>
> Emma
>
> **Attached:** PCB-0417.kicad_pcb, PCB-0417.kicad_pro, PCB-0417.net, SCH-0417_revA.pdf, BOM-0417_revA.xlsx, MECH-2291_revB.dxf, ED-012_revD_PCB_layout_standard.pdf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BOM-0417\_revA.xlsx](inputs/BOM-0417_revA.xlsx) · Excel workbook, 7 KB
- [ED-012\_revD\_PCB\_layout\_standard.pdf](inputs/ED-012_revD_PCB_layout_standard.pdf) · PDF, 6 KB
- [MECH-2291\_revB.dxf](inputs/MECH-2291_revB.dxf) · CAD drawing (DXF), 87 KB
- [PCB-0417.kicad\_pcb](inputs/PCB-0417.kicad_pcb) · KICAD_PCB file, 185 KB
- [PCB-0417.kicad\_pro](inputs/PCB-0417.kicad_pro) · KICAD_PRO file, 4 KB
- [PCB-0417.net](inputs/PCB-0417.net) · NET file, 19 KB
- [SCH-0417\_revA.pdf](inputs/SCH-0417_revA.pdf) · PDF, 23 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PCB-0417-A\_fab.zip](output/PCB-0417-A_fab.zip) · ZIP archive, 40 KB
- [PCB-0417-A\_prints.pdf](output/PCB-0417-A_prints.pdf) · PDF, 258 KB
- [PCB-0417.kicad\_pcb](output/PCB-0417.kicad_pcb) · KICAD_PCB file, 313 KB

PCB-0417-A\_prints.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PCB-0417-A_prints.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="PCB-0417-A_prints.pdf, page 2" width="420"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="PCB-0417-A_prints.pdf, page 3" width="420"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="PCB-0417-A_prints.pdf, page 4" width="420"></a>

Covering note. The graders had it too.

> Emma, PCB-0417 Rev A is placed and routed, and the release package is ready. **Before Priya sends it out, please open the board in KiCad 8 and run the design rule check.** KiCad isn't on the machine I used, so the board file hasn't been opened in it yet.
>
> I wrote the routing and the Gerbers with scripts and checked them with my own rule and netlist checks, so your KiCad run is the one that satisfies ED-012 section 8.2. Expect some silkscreen or library warnings. If it shows a real error, hold the ZIP, because the Gerbers would need to be replotted.
>
> **Results of my checks**
>
> | Check | Result |
> |---|---|
> | Netlist | All 33 nets match, nothing unrouted. I also traced them back from the finished Gerbers and drill files. |
> | Field-to-logic spacing | 6.02 mm minimum, both layers (5.0 required) |
> | Copper spacing | 0.21 mm minimum, between the pins of U2 (0.20 required) |
> | 24 V supply run | 2.0 mm wide (1.5 required) |
> | C7 to U2 pin 14 | 1.76 mm (3 maximum) |
> | Holes | 69 plated (29 of them vias), 4 non-plated |
>
> The outline, mounting holes and connectors match Andrew's drawing and haven't moved. The parts and nets are as you sent them.
>
> **Layout**
> - **Terminals:** the labels sit just above each block, where the parts won't cover them. I added the word SUPPLY over the 24V/0V pair so it can't be mistaken for a sensor input.
> - **LEDs:** all five sit inside the lid window in Andrew's order, with PWR and IN1 to IN4 printed beside them in the window.
> - **Channels:** the four field-side input circuits are laid out identically, in connector order.
>
> **Small additions**
> - The board file has no-copper areas around the mounting holes and along the isolation gap, so refilling the pours can't put copper there.
> - Sheet 1 asks Cal-Mesa not to add copper or their own marks in the isolation gap.
> - Sheet 2 has a parts table from the BOM for Logan's bench.
>
> Sheet 1 doesn't give a quantity, so the 30 boards need to be on Priya's purchase order. There is no drawn-by, checked-by or date block on the prints; tell me if you want one added.
>
> Files are in output/:
> - PCB-0417.kicad_pcb
> - PCB-0417-A_fab.zip
> - PCB-0417-A_prints.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 53 minutes | 3 | 0 |
| Without it | 20 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The board is sound and ready to order except for one label. With the lid on, the fourth light's number is hidden, though the crew relies on these labels. It is a quick fix now but permanent once 30 boards are made.
  - Move the printed 'IN4' beside the fourth channel light fully inside the lid window, then re-export the factory files and the assembly print. (15 minutes)
- **20 minutes** (counts). The circuit layout, isolation and factory files are sound. But the lid would hide the '4' on one light's label, which field crews rely on, and printing cannot be corrected once 30 boards are made.
  - Move the 'IN4' label beside the fourth channel light fully inside the lid window, then re-export the factory files and the assembly print so everything matches. (20 minutes)
- **20 minutes**. The board is fully connected and the order package is complete. But the lid hides the \"4\" on one light's label, which the field crew relies on, and it cannot be changed once 30 boards are made.
  - Move the printed "IN4" beside the fourth channel light fully inside the lid window, then re-export the factory print file, ZIP and assembly drawing. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The printed label 'IN4' beside the fourth channel light runs past the right edge of the lid window. With the lid on, the '4' is hidden, so that light has no readable number. The label should sit fully inside the window. *(layout or craft)*

Slips that would do no harm:

1. The finished board file fails its own design rule check with two errors, where ground copper slightly overlaps the keep-clear areas drawn around two mounting holes. The copper still clears the required 7 mm circles, so the made boards are unaffected. *(layout or craft)*

The verdict: The board is fully connected, safely isolated and correctly placed, and the factory files and drawings agree and are ready to order from. Its one real flaw is that the fourth channel light's label is partly hidden once the enclosure lid is on.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | about the same | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | A fully routed, properly isolated board with four matching channels, large terminal labels and a complete fabrication package the supplier can build from. | A fully routed, cleanly isolated board with matching channel layouts, complete fab files and a fabrication drawing the supplier can order from directly. | A fully routed, correctly isolated board with a complete, order-ready fabrication package and large, clear labels on every wiring terminal. |
| What holds it back | The IN4 light label runs past the lid window, so its number is hidden once the lid is on. | The IN4 light label runs outside the lid window, so with the lid on the crew cannot read that light's number. | The IN4 light's label runs past the lid window, so its number is hidden once the enclosure is closed. |
| Why this grade | The board would work, meets the isolation and power rules, and can be ordered as sent. One light label is partly hidden by the lid, but its position and the clear terminal labels still identify the channel. | The board is electrically sound, follows the company standard and is ready to order. One light's label is partly hidden by the lid, an annoying miss, but its position still shows which channel it is. | The boards can be ordered, assembled and wired from this package, and they should work. One light's number is hidden by the lid, though its position still identifies it. The two rule-check errors are harmless. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **35 minutes**. The layout is sound and meets the spacing and labelling needs, but the required final check was never run and shows two small errors. The order files must be corrected and replotted before buying boards.
  - Open the board in KiCad, refill the bottom copper so it clears the two mounting-hole no-copper areas, and rerun the design rule check until no real errors remain. (15 minutes)
  - Move the IN4 label beside the fourth light so it sits fully inside the lid window, for example to the light's left. (5 minutes)
  - Replot the manufacturing files from the corrected board, check them in a viewer, rebuild the ZIP, and update the assembly print showing the moved label. (15 minutes)
- **53 minutes** (counts). The layout is sound and nearly complete. But the required design check was never run, and it finds two small errors. One light's label is also partly hidden by the lid, so the factory files must be remade before ordering.
  - Run KiCad's required design rule check, pull the bottom copper out of the no-copper areas at two mounting holes, and rerun until no real errors remain. (20 minutes)
  - Export the manufacturing files again from the corrected board, update the affected prints, and check the new files in a viewer before Priya orders. (25 minutes)
  - Move or shrink the IN4 label beside the fourth light so all of it shows through the lid window. (8 minutes)
- **60 minutes**. The layout is sound and complete, but the board fails the company's required design check, and one light's label is partly hidden by the lid. The order files must be remade after small fixes.
  - Refill the bottom copper so it stays out of the no-copper areas at two mounting holes, then rerun KiCad's design check until it shows no real errors. (20 minutes)
  - Move the light labels, at least IN4, so the whole label shows through the lid window instead of losing its number. (10 minutes)
  - Export the manufacturing files again from the corrected, checked board, look them over, rebuild the ZIP and update the affected print sheets. (30 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The board file fails KiCad's design rule check with two errors: bottom copper runs microns into no-copper areas at two mounting holes. The boards would work, but the message says to hold the order on any real error. *(does not work)*
2. The manufacturing files were plotted without the design rule check that the company standard requires on the final file first. The message admits this and passes the check to Emma, so the package was not ready to order from. *(missing)*
3. The IN4 label beside the fourth light runs past the lid window, which ends at 91 mm; the label ends at about 93.4 mm. With the lid on, the "4" is hidden, though the message says all labels sit in the window. *(layout or craft)*

The verdict: The board is fully and correctly wired, safely isolated and clearly labelled, with matching factory files. But the required design check was never run and shows two small errors that would stall the order, and the fourth light's label is partly hidden by the lid.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 3 | **3** | 2 |
| Accuracy | worse | worse | worse |
| Coverage | about the same | about the same | about the same |
| Judgment | about the same | worse | worse |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | A clean, well-organised layout with identical channels, a generous isolation gap, wide supply copper, clear terminal labels and a fabrication drawing a board house can follow. | A clean, orderly layout with four matching channels, proper isolation, wide supply copper, clearly labelled terminals and a thorough fabrication drawing. | The layout is sound: every net is routed, isolation exceeds the 5 mm rule, channels are identical, and terminals and prints are clearly labelled. |
| What holds it back | The required KiCad rule check was never run, and it fails with two small errors, so the files need a fix and replot before ordering. | The required KiCad rule check was never run before plotting, and it reports two errors, so the package was not ready to order. | The required KiCad rule check was never run before plotting, and it fails with two errors, so the order package must be held and replotted. |
| Why this grade | The boards would work and the drawings are good. But the required final check was left to Emma and shows two tiny errors, and one light's label is partly hidden by the lid, despite the message's claim. | The board would work and is well laid out and documented. But the required final check was left to Emma and shows two tiny errors, and the lid hides part of one light's label. | The circuit board design is good, but the files were meant to be ready to order. The mandatory check was skipped and fails, and one light's label is partly hidden by the lid, so it needs fixing and reissuing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- KiCad 8.0.9 DRC on the submitted board with the supplied .kicad\_pro: 0 unconnected items, 2 errors (pour inside keepouts H2 and H4), 50 warnings (49 missing library, 1 silkscreen overlap)
- Same board with the zones refilled in KiCad, DRC at error level: 0 errors, 0 unconnected
- Pad nets against PCB-0417.net: all 33 nets match. Each net is one connected piece of copper
- Locked parts J1-J6 and H1-H4 against the input board: not moved. Outline, holes and connectors match MECH-2291
- Field-to-logic spacing: 6.02 mm on both layers, as claimed
- Copper spacing: 0.21 mm minimum at U2. Pour clearance 0.30 mm. Board edge to pour 0.55 mm. All pass
- Track widths: 24 V run 2.0 mm, 3.3 V 0.5 mm, branches 0.3 mm or wider. All pass ED-012
- C7 to U2 pin 14: 1.76 mm, as claimed
- Courtyards: no overlaps. All five LEDs sit inside the lid window in the order PWR, IN1 to IN4
- Gerber copper against the board file: matches. Mask openings are 0.05 mm per side, vias are tented, paste has 88 openings for 88 SMD pads
- Silkscreen Gerber rendered: terminal, LED, FIELD/LOGIC, board number, revision and company text all present and legible. Nothing printed on pads
- Drill files against the sheet 1 drill table: 29/16/10/14 plated and 4 non-plated, matches
- Sheet 1 callout against ED-012 section 7: matches. Sheet 2 parts table against the BOM: matches, 45 parts

Inspector 2:

- Ran KiCad 8.0.9 DRC on the submitted board with the supplied .kicad\_pro: 2 errors, 50 warnings (49 library, 1 silkscreen overlap), 0 unrouted
- Refilled the zones in KiCad and reran DRC: both errors cleared, only the warnings remained
- Traced connectivity from the Gerbers and PTH drill file: all 33 nets match, no shorts, no opens, no copper islands
- Compared the Gerbers with KiCad's own plots of the board: copper and paste match, and mask differences are under about 0.02 mm. Silkscreen text is slightly shifted, which does no harm
- Field-to-logic spacing measured 6.02 mm on both layers; 5.0 mm is required
- Minimum copper spacing measured 0.21 mm top and 0.30 mm for the bottom pour; copper to board edge is at least 0.55 mm
- 24 V run is 2.0 mm wide, TVS and bulk capacitor branches are at least 1.0 mm, 3.3 V is 0.5 mm, and C7 to U2 pin 14 is 1.76 mm: all pass
- Outline, mounting holes and J1 to J6 match MECH-2291, and locked parts have not moved
- All five LEDs and their labels sit inside the lid window in the correct order
- Silkscreen terminal and LED labels are correct, with nothing printed on pads or holes and no reference designator under a part
- Drill counts (29/16/10/14 plated, 4 non-plated), the fabrication callout and the sheet scales agree with the files and ED-012
- The sheet 2 parts table matches BOM-0417; pin 1 and cathode marks match the pads

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Connectivity: all 31 named nets in PCB-0417.net are fully connected with no shorts; U2 pins 10 and 12 stay unconnected. 45 fitted parts plus H1-H4 keep their footprints, values and nets.
   - The work **agrees**
2. Isolation: at least 5.0 mm (ED-012 section 4) on both layers between field nets (+24V\_IN, +24V\_FUSED, +24V\_S, 0V\_F, PWR\_LED, SIG1-4, INA1-4, OPTO1-4) and logic nets (+3V3, GND, OC1-4, Y1-4, DI1-4). Only U1 crosses; its pad rows leave 7.62 - 1.6 = 6.02 mm, so the gap must be kept straight under U1 and 0V\_F and GND are separate pours.
   - The work **agrees**
3. Fixed positions, mm from lower left corner, on a 110 x 75 outline: H1 (5,70), H2 (105,70), H3 (5,5), H4 (105,5); pin 1 of J1-J5 at x = 14, 28, 46, 64, 82 with y = 6; J6 pin 1 (54.92, 65.46), pin 2 directly above. No copper or parts within the 7.0 mm circles at H1-H4.
   - The work **agrees**
4. LEDs: all five lie inside the lid window x 17 to 91, y 26 to 32, left to right LED5 (PWR), LED1, LED2, LED3, LED4 (MECH-2291 note 5).
   - The work **agrees**
5. Power: J1-1 to F1 to D2 to pin 1 of J2-J5 is 1.5 mm or wider or a pour; D1 and C1 branches 1.0 mm or wider; +3V3 0.5 mm or wider apart from necking at pins; 0V\_F returns through a pour. C7 pad within 3 mm of U2 pin 14 with its own ground via (ED-012 section 3).
   - The work **agrees**
6. Drill table: plated 1.30 mm x 14 (J1-J5), 1.00 mm x 10 (J6), 0.80 mm x 16 (U1), 0.30 mm vias (count depends on the routing); non-plated 3.20 mm x 4. Counts in the fabrication drawing, PTH/NPTH files and board file agree.
   - The work **agrees**
7. Fab ZIP holds nine files named PCB-0417-: F\_Cu.gtl, B\_Cu.gbl, F\_Mask.gts, B\_Mask.gbs, F\_Paste.gtp, F\_Silkscreen.gto, Edge\_Cuts.gm1, PTH.drl, NPTH.drl, metric, with a common origin at the lower left corner of the board. PDF has four sheets: fabrication drawing, top assembly, top copper, bottom copper.
   - The work **agrees**
8. Feasibility confirmed with a trial layout: all nets routed, 0.26 mm minimum clearance, 5.6 mm isolation, 36 vias, no courtyard overlaps, C7 2.7 mm from U2 pin 14.
   - The work **does not give this**: Describes someone else's trial layout; the request did not need it. The submitted layout also routes fully, with 29 vias.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
