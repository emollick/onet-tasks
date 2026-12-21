# Lay out a wind pressure sensor die

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Microsystems Engineers](../README.md) › demanding assignment for O\*NET task 16503

> **O\*NET task:** Create schematics and physical layouts of integrated microelectromechanical systems (MEMS) components or packaged assemblies consistent with process, functional, or package constraints.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Draw the complete mask layout, schematic and bond diagram for a small silicon pressure sensor that must fit an existing package, circuit board and factory process. |
|:---|:---|
| Employer (invented) | Yellowhouse Wind Instruments, Inc., Lubbock, TX |
| To hand over | DXF mask layout, PDF drawing set (schematic, dimensioned layout, bond diagram) and layout note of up to two pages |
| Time a person needs from scratch | **36 hours** (three estimates: 34, 36, 36) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Beverly Howard  
> **To:** Maxine Olson  
> **Date:** Monday, February 16, 2026, 8:14 AM  
> **Subject:** TP5D die: layout for the March run
>
> Morning Maxine,
>
> Hope the weekend was good. The wind took two of my fence panels, so I have plenty of use for tap loggers right now.
>
> It's your turn on the TP5D pressure die. The site on Manzano's March run is paid for, Evelyn has done the membrane numbers, and the package and board are the ones we already have on the shelf. What we don't have is a die. Could you draw it, all the way through to something I can send out?
>
> I need three things:
>
> 1. The mask layout for our one site, as a DXF on Manzano's layers. Start from their template. This is the file that goes to Susan Powell, so it needs to be the complete die and ready to release.
> 2. A drawing set in one PDF: the schematic (the die, and how it ties to the board), a dimensioned layout drawing, and the bond diagram for PKG-0718. Lisa Tidwell at Trinity Basin will build from the bond diagram. Luz and Joseph will read the schematic.
> 3. A layout note, two pages at most, Word or PDF. Tell me what you settled on and why, the numbers we should expect from the die as drawn, and anything we are giving up or that somebody here has to act on. I'll be reading it before I sign, and Dakota will want the output figure.
>
> Everything I have is in the folder: the requirements sheet, Manzano's manual and template, Evelyn's memo and her stress file, the package drawing, the board page and Joseph's config file, Trinity Basin's rules, and a couple of emails from last week. Oh, and the part number on the die is TP5D, revision A.
>
> Data is due to Manzano on Friday the 27th. I'd like yours by end of day Thursday the 19th so there's time for me to look it over properly. I'm at the dentist Wednesday, so don't panic if I go quiet.
>
> If you have to make a call on something, make it and write it down.
>
> Thanks so much!
>
> Beverly
>
> Beverly Howard  
> Engineering Manager, Yellowhouse Wind Instruments, Inc.  
> Lubbock, TX

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FW\_TP5D\_gain\_and\_dates.eml](inputs/FW_TP5D_gain_and_dates.eml) · email, 1 KB
- [Manzano\_SP-PR12\_Design\_Manual\_rev4.pdf](inputs/Manzano_SP-PR12_Design_Manual_rev4.pdf) · PDF, 58 KB
- [PKG-0718\_rev\_C.pdf](inputs/PKG-0718_rev_C.pdf) · PDF, 36 KB
- [PKG-0718\_rev\_C\_cavity.dxf](inputs/PKG-0718_rev_C_cavity.dxf) · CAD drawing (DXF), 21 KB
- [RE\_March\_shared\_run\_site.eml](inputs/RE_March_shared_run_site.eml) · email, 1 KB
- [SP-PR12\_site\_template.dxf](inputs/SP-PR12_site_template.dxf) · CAD drawing (DXF), 15 KB
- [TBM-ASM-022\_rev\_F\_die\_attach\_wirebond.pdf](inputs/TBM-ASM-022_rev_F_die_attach_wirebond.pdf) · PDF, 4 KB
- [TP5-AN-031\_membrane\_stress\_memo.docx](inputs/TP5-AN-031_membrane_stress_memo.docx) · Word document, 37 KB
- [TP5-PCB-203\_rev\_F\_sheet2.pdf](inputs/TP5-PCB-203_rev_F_sheet2.pdf) · PDF, 33 KB
- [TP5-REQ-014\_rev\_C\_die\_requirements.xlsx](inputs/TP5-REQ-014_rev_C_die_requirements.xlsx) · Excel workbook, 8 KB
- [edge\_stress\_5kPa.csv](inputs/edge_stress_5kPa.csv) · CSV table, 8 KB
- [tp5\_adc\_config.h](inputs/tp5_adc_config.h) · H file, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TP5D\_revA\_drawing\_set.pdf](output/TP5D_revA_drawing_set.pdf) · PDF, 80 KB
- [TP5D\_revA\_layout\_note.docx](output/TP5D_revA_layout_note.docx) · Word document, 40 KB
- [TP5D\_revA\_SP-PR12\_mask.dxf](output/TP5D_revA_SP-PR12_mask.dxf) · CAD drawing (DXF), 37 KB

TP5D\_revA\_SP-PR12\_mask.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TP5D_revA_SP-PR12_mask.dxf, page 1" width="300"></a>

TP5D\_revA\_drawing\_set.pdf (the first 1 of 4 pages):

<a href="preview/2.webp"><img src="preview/2.webp" alt="TP5D_revA_drawing_set.pdf, page 1" width="420"></a>

TP5D\_revA\_layout\_note.docx:

<a href="preview/3.webp"><img src="preview/3.webp" alt="TP5D_revA_layout_note.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Beverly,
>
> The TP5D rev A die is drawn and fits the March run, with no change to the package or the board. The mask file, drawing set and two-page layout note are ready for you to review.
>
> The mask file has no violations when I check it against Manzano's layout and file format rules. I also traced its connections back to the schematic. Manzano's own rule check is still the one that releases it.
>
> **For Dakota:** expect **12.3 mV/V at +5.0 kPa**. That is above the 10.8 must but below the 13.5 target, so the TP4 gain table does not carry over and Joseph needs to make a new one. Thickness variation at the fab alone moves it between 11.4 and 13.4. With every fab limit stacked, the lowest is 11.0.
>
> **Please look at these before you sign:**
>
> 1. **The membrane is 1647.5 µm, not Evelyn's 1800.** The etched cavity widens toward the back of the die. At 1800, Trinity Basin would get 0.226 mm of flat silicon to glue to, and they require 0.30 with no waivers. This is what costs us the 13.5.
> 2. **Pin 5 now gets a bond wire, so there are seven wires, not six.** Your requirements sheet lists it as "Open". With Joseph's excitation switching, the silicon under the resistors has to be held at 3.30 V. The rev F board already supplies that on pin 5 through R17. Please update the sheet, and have Luz confirm R17 is fitted on the built boards.
> 3. **May 11 does not work as scheduled.** Trinity Basin's ten working days end around May 8 to 11, before we have mounted, calibrated or installed anything. I suggest asking Lisa for an early partial lot covering the 212 taps plus spares.
> 4. **The die-to-pocket gap is exactly Lisa's 0.08 mm minimum.** It drops to 0.065 if the saw runs to its limit. The layout can't change that, so she needs to accept it. Her bond diagram is sheet 4, due to her March 6.
>
> **Two things are not fully settled:**
>
> - **Zero return after a temperature cycle:** I did not calculate this. I kept all metal off the membrane to protect it, but the first parts need a test.
> - **The 12.3 figure:** it includes a 1% correction from my own calculation, which Evelyn should look over before the 27th. Her method alone gives 12.9.
>
> The note also has a question for Joseph about settling time and the full list of who needs to do what.
>
> Maxine
>
> Files are in output/:
> - TP5D_revA_SP-PR12_mask.dxf
> - TP5D_revA_drawing_set.pdf
> - TP5D_revA_layout_note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The mask file passed my check of the fab's main layout rules, and its wiring matches the schematic. The expected output is sound, and the drawings and note are complete. Trade-offs and follow-ups are clearly flagged for sign-off.
- **Nothing** (counts). The chip design is complete, fits the factory's and assembler's limits, and is wired so pressure reads the right way. The drawings and note agree with it, and shortfalls and open questions are stated plainly for sign-off.
- **Nothing**. I re-checked the chip file against the fab's main layout rules and found no violations. The wiring, pressure direction, glue margin and expected output hold up. The shortfalls and open questions are stated plainly, so it can be signed.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The chip layout is complete, follows the factory's and assembler's rules, and is wired correctly to the board. The note's predicted output holds up when recalculated, and it plainly states the missed target, the extra wire and the tight schedule. No real mistakes were found.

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
| What it does best | It catches every hidden conflict, including membrane size, pin 5 bias and pressure sign, and resolves each in a clean, complete mask. | It finds the conflicts hidden across the source files (membrane size, pin 5 bias, pressure sign) and resolves each one in a complete, releasable mask. | It catches that the recommended membrane breaks the assembler's glue-land limit and that pin 5 must be wired, then draws a compliant die around both. |
| What holds it back | Output lands below the 13.5 target, and zero return after temperature cycling is left uncalculated, resting on a later test. | Output lands at 12.3 rather than the 13.5 target, and zero return after temperature cycling is left to a test without any estimate. | Zero return after a temperature cycle is left uncalculated, and the output figure rests partly on an unreviewed correction, though both are openly stated. |
| Why this grade | The chip file looks ready to release and the drawings agree with it. It rejects a recommended size that would have broken the assembler's rule, wires a pin others might miss, and plainly states costs and actions. | All three items are complete and usable. It shrinks the recommended membrane so the die can be glued reliably, powers the silicon layer correctly, gets the signal direction right, and warns plainly about output, schedule and fit. | The chip layout is complete and follows the factory's rules. It avoids several hidden conflicts between the supplied documents, gives an honest output figure, and tells each person what to do. Most experienced engineers would miss something here. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- DXF format: R2000 ASCII, micron units, closed polylines only, 0.5 µm grid, front edges at 0/45/90 and BSE at 0/90, template layers unchanged. No violations.
- DXF against every section 5 rule, rebuilt with polygon geometry. PPLUS space is 12.0 (min 12), CONT enclosure 4.0 (min 4), METAL to active edge 55, pin 1 mark gap 15. The narrowest label stroke is about 9.9, against the 8 label minimum. Clean.
- Connectivity traced from the mask: R1 EXC\_A–SIG\_P, R2 SIG\_P–EXC\_B, R3 EXC\_A–SIG\_N, R4 SIG\_N–EXC\_B, R5 TEMP\_P–TEMP\_N, n-layer to pad 5. Matches the schematic and the board page.
- Polarity: tap pressure enters from the cavity side, so edge stress reverses; R1 and R4 fall, R2 and R3 rise, and SIG\_P − SIG\_N rises in phase A. Correct.
- Membrane and land: a 2382 window gives a 1647.5 membrane (range 1629.4–1665.7) and a worst-case land of 302 µm. An 1800 membrane leaves 226 and a 1700 leaves 276. All as stated.
- Output recomputed from the stress CSV and the memo coefficients: 12.86 before corrections, 12.35 after the 3% and 1%. Thickness limits give 11.4 and 13.4; all limits stacked give 11.0 to 13.65. Matches. The memo's 13.9/15.5 baseline also reproduces.
- Resistance by 2-D sheet solve: perpendicular arm about 4971 ohm and parallel about 4970 before metal, R5 about 9987. This agrees with 4976/4976/4999/5001/9988 and a near-zero layout offset.
- Leakage area, interpolated nonlinearity, rim response and the 0.74 ms settling time constant all check as reasonable or correct.
- Bond diagram: pad and finger coordinates, 0.735 mm lengths, seven wires, NC on finger 8, pad opening, pitch, 92 µm pad-to-cavity clearance and the 0.080/0.065 pocket gap agree with PKG-0718, TBM-ASM-022 and the DXF.
- Dates, costs, quantities and names in the note and message checked against the emails and the manual. All agree.
- All drawing sheets and both note pages viewed: legible, dimensions match the DXF, note is within two pages, all three deliverables present.

Inspector 2:

- Manzano section 5 rules, checked with my own geometry code on the DXF: width, space, enclosure, overlap, keepout, edge and BSE rules all hold. The label V strokes measure 9.9 µm, which the 8 µm label rule allows.
- DXF format: R2000 ASCII, closed polylines only, 0.5 µm grid, 0/45/90° edges. Template layers are unchanged and the construction layers start with X\_.
- Connectivity traced from the DXF shapes: pads 1 to 7, the SIG\_N crossunder, R1 to R5 and the n-layer contact all match the schematic and the pin list.
- Back land: 1505 - 1191 - 6 - 6 = 302 µm, which meets the 300 limit. An 1800 membrane would leave 226 and a 1700 would leave 276, as stated.
- Membrane size: 2382 + 8 - 742.5 = 1647.5 µm, with a range of 1629.4 to 1665.7, as stated.
- Output recalculated from Evelyn's stress file: her 1800 baseline reproduces at 13.9 and 15.5. The drawn layout gives 12.86, and 12.3 mV/V after the stated corrections. The thickness and stacked limits also agree.
- Minimum-size resistor alternative: about 13.5 on the edge and about 12.4 at the registration limit, so the claim holds.
- Resistances from a 2D field solution of the drawn shapes: R1 and R2 about 4971 ohm before metal, crossunder 22 ohm, R5 9987 ohm. These agree with the tables.
- Polarity: tap pressure on the back puts the front edge in compression. R1 and R4 fall, R2 and R3 rise, so SIG\_P - SIG\_N rises in phase A.
- n-layer bias: pin 5 gets 3.30 V through R17 on the rev F board. This is correct with switched excitation.
- Leakage: about 0.08 mm² of p-type area at 2 nA/mm² gives under 0.2 nA.
- Settling: 7 kohm x 105 nF = 0.74 ms against a 900 µs wait, as stated.
- Bond diagram: pad and finger coordinates, 0.735 mm lengths, seven wires, NC on finger 8, pad support and pocket gap all agree with the package drawing and Trinity Basin's rules.
- Dates, costs, quantities and named people in the note and message agree with the emails and the manual.
- All page images viewed: legible, nothing overlapping that hides information, and the note is two pages.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO OPEN THE WORK. The DXF is in µm with (0,0) at the die center. Each layer can be listed with any CAD viewer or the Python library ezdxf. To trace nets: METAL shapes that touch are one net; METAL joins PPLUS or NPLUS only where a CONT shape lies in both; PPLUS joins PIEZO where they overlap; METAL crossing PPLUS with no CONT is not a connection. Count PIEZO length between PPLUS edges only.
   - The work **agrees**
2. 1. BSE WINDOW. KOH etches (100) silicon to walls at 54.74 degrees. Through 525 µm of handle the opening shrinks by 2 x 525 / tan(54.74) = 742.5 µm. Undercut adds 4 µm per side. Nominal membrane side = BSE + 8 - 742.5.<br>Worst-case land = (1520 - 15) - (BSE/2 + 4 + 2) - 6 = 1493 - BSE/2. At least 300 µm requires BSE &lt;= 2386 and membrane &lt;= about 1651. Nominal land = 1516 - BSE/2.<br>BSE 2350: membrane 1615.5, worst land 318, nominal 341.<br>BSE 2370: 1635.5, 308, 331.<br>BSE 2384: 1649.5, 301, 324.<br>BSE 2386: 1651.5, 300, 323.<br>BSE 2400: 1665.5, 293, 316 (fails, since the rule says worst combination).<br>BSE 2534 (the memo's 1800 µm): 1799.5, 226, 249 (fails).<br>Adding the 1 µm oxide or 12 µm device layer to the etch depth is a small error; accept it if BSE stays in range. A rectangle or shifted window gains nothing because the land limit is the same on all sides and pads need both sides.
   - The work **agrees**
3. 2. EDGE UNCERTAINTY AND OUTPUT. Edge moves by handle ±10 µm x 0.707 = ±7.1, undercut ±2, registration ±6: ±15.1 at worst, ±9.5 root-sum-square. Output = mean of the four arm magnitudes x 1000, using the stress file scaled by side squared, 0.000527 per MPa (perpendicular arms) and 0.000481 (parallel arms). Values in mV/V at 5 kPa for 10 µm wide legs, with 15 µm gaps, two legs of 107 µm (four legs of 54 µm in brackets), by distance of the PIEZO start from the membrane edge:<br>Membrane 1625.5 (BSE 2360): 10 µm 11.09 (11.18); 15 µm 10.76 (10.85); 20 µm 10.44 (10.53).<br>Membrane 1649.5 (BSE 2384): 0 µm 12.13 (12.23); 10 µm 11.46 (11.55); 15 µm 11.13 (11.22); 20 µm 10.80 (10.90); 30 µm 10.17 (10.26).<br>Membrane 1799.5: 15 µm 13.56 (does not fit).<br>Other leg widths and folds move these by a few percent. Nonlinearity at 1650 µm is about 0.25%, inside the 0.4% target. Minimum 10.8 is met; target 13.5 is missed by about 17%.
   - The work **differs, and the work is right**: Four in-line pieces 6 to 10 µm from the edge recompute to 12.3 mV/V from the stress file.
4. 3. POLARITY. Tap pressure acts on the back of the die. The membrane bows toward the front, so the front surface next to each edge is in compression. P-type silicon along &lt;110>: a resistor with current perpendicular to the edge falls in resistance, one with current parallel rises. In phase A (EXC\_A at AVDD) SIG\_P must rise and SIG\_N fall. So EXC\_A-SIG\_P = perpendicular, SIG\_P-EXC\_B = parallel, EXC\_B-SIG\_N = perpendicular, SIG\_N-EXC\_A = parallel. Which membrane sides are used does not matter. All four resistors may point along X (two at the left and right edges, two at the top and bottom), or the resistors may be arranged in other ways that meet the same test.
   - The work **agrees**
5. 4. N-TYPE LAYER. The device layer is one sheet under every resistor. It has to sit at or above the highest resistor voltage at all times. EXC\_A and EXC\_B swap between 3.30 V and 0 V at 50 Hz. Pin 5 is permanently at AVDD through R17. Route: pad 5 - METAL - CONT - NPLUS. One contact is enough; a ring is also fine.
   - The work **agrees**
6. 5. CROSSING. Exactly one crossing is needed in the simplest routing. One proven arrangement: EXC\_A node at the upper left of the membrane, SIG\_P lower left, EXC\_B lower right, SIG\_N upper right. EXC\_A goes to pad 1 and SIG\_P to pad 2 directly. SIG\_N runs down the right rim and along the bottom outside EXC\_B, then passes under the EXC\_B line in a PPLUS strip near the lower left and on to pad 3. A strip 70 µm wide and about 120 to 190 µm long is roughly 30 to 45 ohm. In a signal lead with 2 nA of current this has no effect. In one bridge arm 34 ohm would give about 1.7 mV/V offset, over the 1.0 limit. In an excitation lead it costs a little output and adds a temperature error.
   - The work **agrees**
7. 6. ARMS. With 10 µm drawn width the conducting width is 11.2 µm, so PIEZO alone needs 224 µm for 5.0 kohm. PPLUS leads and the link at the turn usually add 100 to 250 ohm, so two legs of about 107 to 110 µm are typical. Offset in mV/V: one arm off by dR gives about 1000 x dR / (4 x 5000), so 20 ohm = 1.0. If both perpendicular arms differ from both parallel arms by dR the offset is 1000 x dR / (2 x 5000), so 10 ohm = 1.0. Estimating PPLUS squares by hand is normally good to a few ohms.
   - The work **agrees**
8. 7. TEMPERATURE RESISTOR. 10 kohm at 10 µm drawn width is 448 µm of PIEZO alone, and slightly less once the PPLUS turns and contacts are counted. The right rim between the membrane and pads 6 and 7 is the natural place. Other free rim areas are fine.
   - The work **agrees**
9. 8. PADS AND WIRES. Finger centers in mm: 1 (-2.10, +1.05), 2 (-2.10, +0.35), 3 (-2.10, -0.35), 4 (-2.10, -1.05), 5 (+2.10, -1.05), 6 (+2.10, -0.35), 7 (+2.10, +0.35), 8 (+2.10, +1.05). Nets: 1 EXC\_A, 2 SIG\_P, 3 SIG\_N, 4 EXC\_B, 5 AVDD, 6 TEMP\_P, 7 TEMP\_N, 8 no wire. Pad openings lie between about 1204 and 1445 µm from center in X. Pads centered at X = ±1.33 mm and the finger Y values give straight wires of 0.77 mm. Seven wires.
   - The work **agrees**
10. 9. WHAT THE NOTE SHOULD SAY. BSE and membrane size and why 1800 does not fit; output near 11 mV/V against target 13.5 and minimum 10.8; a new gain table from Joseph (half a day plus a day of checking) and Dakota told; pin 5 now gets a wire, so R17 stays fitted; 400 µm wafers would allow 1800 µm (BSE about 2358, worst land about 314) but are not on the March run, would miss the 1 May date, and a dedicated lot costs \$46,000.
   - The work **differs, and the work is right**: Gives 12.3, not near 11; the drawn resistors support 12.3. Other points match.
11. ACCEPTABLE ALTERNATIVES. Any resistor fold or width within the rules; crossing SIG\_P in place of SIG\_N; METAL crossing matched PPLUS leads inside the arms; NPLUS ring; temperature resistor as equal X and Y lengths; pads shifted in Y if wires stay within 30 degrees. A root-sum-square tolerance argument giving BSE up to about 2400 earns the partial mark on criterion 1, because the assembler asks for worst case.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Membrane size against base land. The membrane memo recommends 1800 µm. The fab manual gives the handle thickness, undercut, registration and saw position; the assembly rules give a 0.30 mm worst-case land with no waiver. The 54.74 degree KOH sidewall is not in any file. Together they limit the BSE window to 2386 µm and the membrane to about 1651 µm. The requirements sheet separates the output minimum (10.8) from the target (13.5), so the target is what gives. A larger die does not fit the 3.20 mm pocket with 0.08 mm clearance, and 400 µm wafers miss the 1 May date.
- Resistor position against output. The memo starts resistors exactly on the membrane edge. Handle thickness (±7.1 µm per edge), undercut (±2) and registration (±6) move the real edge by up to about 15 µm. Resistors have to start further in, which costs output, and on the smaller membrane only about 10 to 20 µm is affordable before output drops below 10.8 mV/V.
- Polarity. The requirements sheet wants SIG\_P to rise with tap pressure. The package drawing brings the tap in through the base, so pressure acts on the back of a face-up die. The memo's stresses are for pressure on the front. The sign of surface stress, and with it the usual textbook bridge arrangement, is reversed.
- Bias of the n-type layer. The usual practice is to tie it to the positive bridge supply. The config file and board page show the excitation being reversed, so neither bridge supply pin is always the most positive. Pin 5 on the board carries AVDD and was unused on the older die. The layer goes to pin 5 through an NPLUS contact. The note should say R17 must stay fitted.
- Lead crossing. A closed bridge has excitation and signal nodes in alternating order round the ring, but the fixed pins run EXC\_A, SIG\_P, SIG\_N, EXC\_B. One crossing cannot be avoided, there is only one metal layer, and the assembler forbids crossed wires. The answer is a PPLUS strip under METAL, placed in a signal lead that carries almost no current.
- Permitted but harmful layout choices. The fab manual allows METAL on the membrane, but aluminum there causes zero shift after temperature cycling (requirement 6). A temperature resistor drawn along X or Y also responds to stress (requirement 9); 45 degrees on the rim avoids that.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Measure the BSE (backside etch) window in the DXF: is it sized to both etch geometry and base land? | BSE is one square centered on (0,0), side between 2350 and 2386 µm, and the note derives it. That gives a membrane of about 1615 to 1652 µm (membrane = BSE side + 8 − 742.5) and a worst-case land of 300 µm or more (land = 1493 − BSE side/2). The best answers sit at about 2370 to 2386. |
| c2 | 9 | Do active resistors start safely inside the membrane edge, with output from this geometry at or above 10.8 mV/V? | On all four arms the PIEZO part begins about 10 to 20 µm inside the nominal membrane edge, allowing for about ±15 µm edge uncertainty (±9.5 µm root-sum-square). The stated nominal full-scale output matches the drawn geometry within about 4% and is at least 10.8 mV/V. For a 1650 µm membrane with the start at 15 µm, expect about 11.1 (two legs) or 11.2 (four legs). |
| c3 | 6 | Trace the DXF: do four resistors form one closed bridge with opposite arms of the same type? | Tracing METAL, CONT, PPLUS and PIEZO gives EXC\_A–SIG\_P, SIG\_P–EXC\_B, EXC\_B–SIG\_N and SIG\_N–EXC\_A, one arm each, with no shorts or opens. The two arms with current perpendicular to their nearest membrane edge sit opposite each other in the bridge, and so do the two with current parallel. The schematic shows the same arrangement. |
| c4 | 9 | Does rising tap pressure raise SIG\_P relative to SIG\_N in phase A, given tap pressure acts on the die back? | The EXC\_A–SIG\_P and EXC\_B–SIG\_N arms have current perpendicular to the nearest membrane edge; SIG\_P–EXC\_B and SIG\_N–EXC\_A have current parallel to it. The note or schematic explains it: tap pressure enters through the base, pushes on the back, and puts the top-surface edges in compression, so perpendicular arms fall in resistance and parallel arms rise. |
| c5 | 10 | Is the shared n-type silicon layer connected to AVDD through pad 5, not to either excitation pad? | NPLUS with CONT and METAL on it connects the n-type layer to pad 5, which is wired to finger 5 (AVDD, 3.30 V). No connection goes from NPLUS to EXC\_A or EXC\_B. The note or schematic says why: excitation reverses 50 times a second, so a tie to either excitation pad would forward-bias the resistor junctions in one phase. |
| c6 | 10 | Is the one unavoidable bridge lead crossing made on the die where its resistance does no harm? | Pads 1 to 4 run EXC\_A, SIG\_P, SIG\_N, EXC\_B down the left side. The crossing is made with a PPLUS strip under METAL in a signal lead (SIG\_P or SIG\_N), outside the bridge arms, where almost no current flows. METAL crossing the matched PPLUS leads of the arms is equally good if all arms stay balanced. The note or schematic identifies the crossing. |
| c7 | 7 | Is all METAL kept off the membrane, with short PPLUS leads carrying the arms out to the rim? | No METAL or CONT lies inside the membrane outline, and METAL stays at least about 15 µm outside it (for a 1650 µm membrane, beyond ±840 µm). The note ties this to zero shift after temperature cycling (requirement 6), because aluminum yields and creeps, even though the fab manual permits metal there. |
| c8 | 6 | Is the temperature resistor off the membrane and laid out so that stress does not change it? | A PIEZO resistor of 9.5 to 10.5 kohm is wired to pads 6 and 7, wholly on the rim and about 100 µm or more from the membrane edge. Its legs run at 45 degrees to the die edges (the &lt;100> direction, where p-type piezoresistance is nearly zero), or equal lengths in X and Y cancel. The note or drawing gives the reason. |
| c9 | 6 | Recompute arm resistances from the drawn shapes: are arms 5.0 kohm and balanced, with PPLUS leads counted? | Each arm is 4.75 to 5.25 kohm using 250 × length/(drawn width + 1.2) plus 15 ohm per PPLUS square plus contacts. Layout offset is 1.0 mV/V or less: the perpendicular and parallel pairs differ by no more than about 10 ohm, and no single arm is off by more than about 20 ohm. The note states the calculated values. |
| c10 | 7 | Test the DXF against the fab layout rules: is it complete and clean? | All seven mask layers hold geometry, as closed polylines in µm on a 0.5 µm grid with no arcs, text or blocks. These all pass: METAL width and space 10 and 50 to the active edge; PPLUS space 12; PIEZO space 10 and 5 overlap into PPLUS; CONT enclosed 4 by METAL and by PPLUS or NPLUS; PASS 5 inside METAL; BSE rectangular; nothing in the two corner mark boxes or the street. |
| c11 | 7 | Do pads and the bond diagram meet the assembly rules, with every wire correct? | Pad openings are at least 90 × 130 µm with the long side along the wire, and lie wholly outside the worst-case cavity edge (BSE side/2 + 12, so beyond about 1204 µm) with METAL inside 1450 µm. There are seven wires, to fingers 1 to 7, none crossing, each 0.60 to 2.50 mm (about 0.77 mm for pads at ±1.33 mm). Finger 8 is marked NC. The wire table matches the DXF pad centers. |
| c12 | 6 | Does the note tell Beverly plainly what is given up, why, and who must act? | It says the recommended 1800 µm membrane does not fit (BSE about 2534 µm leaves only about 226 µm land at worst case, 249 nominal), that output is about 11 mV/V and not the 13.5 target but above the 10.8 minimum, and that Joseph must make a new gain table. It rejects 400 µm wafers for this run on date or cost, and may suggest them for a later revision. |
| c13 | 6 | Would the fab, the assembler and the circuit engineers be able to use the drawings without questions? | The three drawings are legible at print size with title, scale or units, date and revision. The layout sheet has a layer key, dimensions for the BSE window, membrane, pads and resistor positions, and an enlarged resistor view. Routing is tidy and near symmetrical. The die carries TP5D and A in metal polygons, and a pin 1 mark within 0.40 mm of pad 1 that does not look like a pad. |

Fatal mistakes:

- The BSE window is drawn for the 1800 µm membrane, or is otherwise so large (over 2432 µm) that the base land is under 300 µm even nominally. The assembler will refuse the die.
- The n-type layer is connected to EXC\_A or EXC\_B. The resistor junctions conduct in every second excitation phase and the sensor cannot be read.
- The traced DXF has a shorted or open bridge, or neighboring arms of the same type so that the outputs cancel.
- There is no usable DXF with mask geometry on the fab layers, or pads 1 to 4 do not follow the fixed pin order.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
