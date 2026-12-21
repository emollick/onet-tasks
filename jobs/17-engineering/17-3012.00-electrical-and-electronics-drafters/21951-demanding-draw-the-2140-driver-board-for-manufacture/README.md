# Draw the 2140 driver board for manufacture

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electrical and Electronics Drafters](../README.md) › demanding assignment for O\*NET task 21951

> **O\*NET task:** Draft detail and assembly drawings of design components, circuitry or printed circuit boards, using computer-assisted equipment or standard drafting techniques and devices.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Prepare the fabrication, heat sink detail and two-version assembly drawings for a pipe organ magnet driver board, with a one-page covering memo. |
|:---|:---|
| Employer (invented) | Neponset Organ Controls, LLC, Boston, MA |
| To hand over | One PDF drawing set, three DXF files and a one-page memo |
| Time a person needs from scratch | **30 hours** (three estimates: 30, 30, 32) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **NEPONSET ORGAN CONTROLS, LLC**  
> Dorchester, Boston, Massachusetts
>
> **MEMORANDUM**
>
> **To:** Drafting  
> **From:** Roy Wells  
> **Copy:** Stephanie Martin, Jack Robinson, Fatima Lynch  
> **Date:** 9 November 2026  
> **Subject:** Drawings for the 2140 Magnet Driver Board
>
> Ms. Martin has released the design of the 2140 Magnet Driver Board, which replaces our 2040 board in the relay trays at St. Brendan's. Please prepare the manufacturing drawings for its first issue:
>
> 1. **2140-F**, fabrication drawing of the bare board. This goes to Merrimack Circuit Works for quotation and manufacture.
> 2. **2140-H**, detail drawing of the heat sink bar. Mr. Robinson will have the bar machined from it.
> 3. **2140-A**, assembly drawing with parts list, covering versions 2140-01 and 2140-02. Mr. Robinson's assembly bench will build from it.
>
> Ms. Martin's release notes, the CAD exports, the bill of materials, the engineering change order, the component cards and the tray drawing are enclosed. Our drafting practice, DP-01, applies. The 1996 drawings of the 2040 are enclosed as an example of our house arrangement and may be used as a starting point for the notes.
>
> Please deliver:
>
> - one PDF, `2140_drawings.pdf`, containing all sheets of the three drawings in the order above, at full sheet size;
> - one DXF file for each drawing: `2140-F.dxf`, `2140-H.dxf` and `2140-A.dxf`;
> - a covering memorandum to me, of no more than one page, as a Word document or PDF. It should state the dimensions and parts you selected where the release left the choice to drafting, with the reason for each, and anything that Ms. Martin or Ms. Lynch must act upon before the drawings are signed.
>
> Ms. Martin and I will both be at St. Brendan's until the drawings are due and cannot be reached there. Where a matter is open, please settle it on the papers enclosed, draw it accordingly and record it in the memorandum.
>
> The drawings are required by noon on Tuesday, 17 November. I shall sign them that afternoon, and they will be sent out the same day.
>
> Roy Wells

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2040\_drawings\_1996.pdf](inputs/2040_drawings_1996.pdf) · PDF, 10 KB
- [2140C-NPTH.drl](inputs/2140C-NPTH.drl) · DRL file, 1 KB
- [2140C-PTH.drl](inputs/2140C-PTH.drl) · DRL file, 4 KB
- [2140C.ipc](inputs/2140C.ipc) · IPC file, 50 KB
- [2140C\_outline.dxf](inputs/2140C_outline.dxf) · CAD drawing (DXF), 16 KB
- [2140C\_placement.csv](inputs/2140C_placement.csv) · CSV table, 7 KB
- [2140\_BOM.xlsx](inputs/2140_BOM.xlsx) · Excel workbook, 8 KB
- [2140\_design\_release\_notes.docx](inputs/2140_design_release_notes.docx) · Word document, 38 KB
- [DP-01\_drafting\_practice.docx](inputs/DP-01_drafting_practice.docx) · Word document, 38 KB
- [ECO\_26-031.pdf](inputs/ECO_26-031.pdf) · PDF, 5 KB
- [T-118\_relay\_tray.pdf](inputs/T-118_relay_tray.pdf) · PDF, 5 KB
- [component\_cards.pdf](inputs/component_cards.pdf) · PDF, 17 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [2140-A.dxf](output/2140-A.dxf) · CAD drawing (DXF), 699 KB
- [2140-F.dxf](output/2140-F.dxf) · CAD drawing (DXF), 212 KB
- [2140-H.dxf](output/2140-H.dxf) · CAD drawing (DXF), 85 KB
- [2140\_drawings.pdf](output/2140_drawings.pdf) · PDF, 177 KB
- [2140\_memorandum.docx](output/2140_memorandum.docx) · Word document, 38 KB

2140-A.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="2140-A.dxf, page 1" width="420"></a>

2140-F.dxf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="2140-F.dxf, page 1" width="420"></a>

2140-H.dxf:

<a href="preview/3.webp"><img src="preview/3.webp" alt="2140-H.dxf, page 1" width="420"></a>

2140\_drawings.pdf (the first 1 of 7 pages):

<a href="preview/4.webp"><img src="preview/4.webp" alt="2140_drawings.pdf, page 1" width="420"></a>

2140\_memorandum.docx:

<a href="preview/5.webp"><img src="preview/5.webp" alt="2140_memorandum.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Mr. Wells,
>
> The drawings 2140-F, 2140-H and 2140-A are ready at Revision A, with the one-page memorandum. Four points need Ms. Martin's or Ms. Lynch's attention before you sign.
>
> **Before signature**
> 1. **U9 insulation (Ms. Martin).** The regulator's tab is its +5 V output, and the bar is grounded. The bill of materials insulates only Q1–Q8, so the 5 V supply would be shorted. I have drawn U9 with a pad and shoulder washer as well.
> 2. **R1–R32 (Ms. Martin).** They are drawn at 2.2 kΩ, as the change order directs. Near the measured 21.8 V, each would dissipate about .18 W when its LED is lit, and the part is rated 1/8 W. She should confirm the part or change it.
> 3. **What 2140-02 leaves off (Ms. Martin).** I worked this out from the netlist. TB4 stays, because its terminal 10 is the common for chest outputs 17–24. U4 stays, to keep thirty-two bits in the chain.
> 4. **C1 and C2 (Ms. Lynch).** Requisition 4471 must change from part A to part B, C-2235B. Part A is 1.299 high, and the tray leaves only 1.182 above the board. Part B takes three weeks, so it should be ordered by 18 December.
>
> **What I chose where the release left it open**
> - **Device holes:** .680 above the lower edge of the bar.
> - **Edge holes:** .148 from the device face, which is off center, so that the leads stand straight.
> - **Screws:** 4-40 x 3/8 throughout. The old 1/2 inch length would touch the tray wall at the devices.
>
> The reasons are in the memorandum.
>
> **Please also note**
> - I had no current index of specifications here, so the numbers cited should be checked before issue. The one to check first is MIL-PRF-8625 on the bar drawing.
> - 2140-F must go to Merrimack together with artwork 2140C and the CAD data files.
> - The drawings are dated 17 November and show DRAFTING under "drawn by". Checked and approved are left open.
>
> The PDF has seven sheets: one for 2140-F, one for 2140-H and five for 2140-A. All are D size except 2140-H, which is C.
>
> Files are in output/:
> - 2140_drawings.pdf
> - 2140-F.dxf
> - 2140-H.dxf
> - 2140-A.dxf
> - 2140_memorandum.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Holes, dimensions, part directions and parts lists I checked agree with the source files, and open choices are settled and explained. The stray title-block rectangle in the CAD files is obvious and changes nothing anyone makes.
- **Nothing** (counts). The dimensions, hole counts, part choices and polarities I checked agree with the papers supplied, and the open engineering questions are clearly flagged. The misplaced title block frame in the CAD files misleads nobody and affects nothing that gets made.
- **Nothing**. The sizes, hole counts, part directions and parts lists I checked agree with the supplied files, and the traps in them were caught and reported. The title box on the wrong CAD layer affects nobody making or building the board.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. In all three CAD files the title block's frame sits on the layer meant for the part's own outline. It belongs on the border layer the house drafting practice provides. Anyone isolating the outline gets a stray rectangle, plainly separate from the part. *(layout or craft)*

The verdict: The three drawings are accurate and ready to build from. They catch a 5-volt short to ground, a capacitor too tall for the tray and screws that are too long. The only fault is a title-block frame on the wrong CAD layer.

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
| What it does best | It finds the traps in the papers, such as the uninsulated regulator and the too-tall capacitor, draws the right answer and explains each choice briefly. | It catches the uninsulated regulator short, picks the only capacitor that fits, and works out correct bar dimensions and version contents from the papers. | It catches the traps in the papers: the regulator tab that would short to ground, the capacitor too tall for the tray, and the off-center bar holes. |
| What holds it back | Small parts and their labels are tiny and crowded on the assembly views, and the CAD title block frame sits on the wrong layer. | Small part labels are cramped on the 2:1 assembly views, and the title block frame sits on the wrong CAD layer. | Small parts and their lettering are tiny and crowded on the assembly views, and the title block frame sits on the wrong CAD layer. |
| Why this grade | All three drawings can be built from as they stand. The drafter caught a short circuit, a capacitor too tall for the tray and an overloaded resistor, which many experienced drafters would partly miss. Only trivial slips remain. | All three drawings can be built from, and the traps in the papers were found and settled correctly. The memo fits one page and names who must act. The only confirmed fault is a harmless CAD layer slip. | All three drawings can be built from, with sound dimensions and correct parts counts for both versions. It finds design conflicts many drafters would miss and explains them on one page. The only confirmed fault is a harmless layer slip. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Bar hole height: worst-case LM317T .620-.100+.155 = .675 and TIP122 .658, so .680 ±.005 clears every device; lowest case leaves about .08 shoulder clearance. Right.
- Edge holes: lead row Y1.380, BH1/BH2 Y1.130, tab-to-lead .095 plus pad .007 gives .148 from the device face. Right.
- Bar hole X positions and length recomputed from the placement file (centres 2.800 to 8.350, ends +.400): all ordinates and the hand of the view are right.
- Screw lengths: 3/8 ends about flush at the devices (up to .006 out) and gives .256 thread at the edge holes; 1/2 would stick out about .13 into a .068 gap. Right.
- C1/C2: 1.500-.250-.068 = 1.182 above the board; only part B fits height, pitch and holes. Right.
- Netlist traced for -02: Q1-Q8, U8, C10, D25-D32, DS25-DS32, R25-R48, F4 and XF4 off; TB4, U4 and C6 kept. Matches the drawings and parts list.
- Parts list checked line by line against the BOM, the ECO and both version counts, including 9/1 pads and shoulder washers, 11/3 screws and flat washers, 2/2 lock washers. Right.
- U9 tab is pin 2, +5V, and BH1/BH2 are GND, so insulating U9 is right.
- Hole chart recounted from the drill files: 163/24/4/27/40/16/2/2 plated, 2/6 non-plated; finished sizes are drilled less .004; slots .055 x .125. Right.
- Fabrication outline and named-hole coordinates from TH1 recomputed: all right. All 286 holes are drawn in position.
- Surface-mount body positions in 2140-A.dxf compared with the placement file, with sizes spot-checked against the cards: match; R57 is drawn as absent.
- Diode, LED, IC, header, capacitor and terminal block polarity or pin 1 checked against the netlist pads, including the mirrored secondary side. Right.
- R1-R32 dissipation: about .18 W at 21.8 V and .07 W at 14.5 V. Right.
- PDF: 7 sheets in the order asked, D size and C size, notes .100 or larger, designators .080. All page images legible.
- DXF files: R2010, inches, full size in model space, no audit errors. Layer contents checked: title block frame found on OUTLINE.
- Memorandum is one page and its figures agree with the drawings.

Inspector 2:

- Hole chart: counted both drill files. 278 plated (276 holes and 2 slots) and 8 non-plated; every quantity, finished size (drilled less .004) and slot size agrees.
- 2140-F DXF: all 284 round holes match the drill files in position and finished size. Board edge, notch, radii and named-hole coordinates from TH1 all agree.
- 2140-H: recalculated the ordinates from the placement and drill files, seen from the device face. All device holes, BH1/BH2 at 0 and 4.800, and the ends at -.85 and 5.50 are right; the views are in correct third angle.
- Device hole height: the worst-case LM317T needs .675, so .680 ± .005 works. Shoulder clearance of 0 to .08 is right.
- Edge-hole offset: .250 from lead row to BH, less .095 and .007, gives .148. The bar is correctly drawn as handed.
- Screws: the device stack is .374 max with the bar, so a 3/8 screw stands out about .01 at most. A 1/2 screw would reach the tray wall (gap .068). Edge-hole engagement is about .26.
- C1/C2: the tray leaves 1.182 minimum above the board. Part A (1.299) fails, part C has the wrong pitch and lead size, and part B is the right choice. The order date of 18 December works.
- 2140-02 contents: traced from the netlist. The omitted parts, and keeping TB4, U4, C6 and U9, are all correct; every -02 quantity agrees.
- Parts list: compared with the BOM and ECO 26-031. All three ECO changes, part numbers, stock numbers and hardware quantities (11/3 screws, 9/1 pads) are right.
- Polarity and pin 1: checked D1-D34, DS1-DS33, the ICs, J1/J2, TB, Q/U9 and C1/C2 against netlist pad positions. All marks are right on both sides, including the mirrored secondary views.
- U9 insulation and R1-R32 dissipation (.18 W at 21.8 V, .07 W at 14.5 V): recalculated, and both warnings are correct.
- DP-01: sheet sizes, title and revision blocks, lettering heights, required DXF layers, R2010 format and full-size model space all comply.
- Page images: looked at all seven sheets and the one-page memorandum. Nothing is illegible or missing, and the text agrees with the drawings.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. BACKGROUND. Coordinates in the files have the board's lower left corner at (1.000, 1.000). 'North' is the edge with terminal blocks TB1-TB4 (top of the plan); the heat sink bar is along the south edge.
   - The work **agrees**
2. BOARD (2140-F), measured from tooling hole TH1. Edges: left -.600, right +8.650, bottom -.250, top +5.250 (board 9.250 x 5.500). Cut-out at lower right: .700 x .700, its sides at X +7.950 and Y +.450. Outer corner radius .125, inner .094. Mounting holes .156 non-plated: (-.350, 0), (-.350, 5.000), (8.400, 5.000), (8.400, .700), (4.450, 2.500), (2.000, 2.500). TH2 (8.400, 4.550). Bar holes BH1 (1.500, -.120), BH2 (6.300, -.120). Finished plated size = drilled size less .004. The slot tool is .059 with .070 travel: .059 x .129 cut, .055 x .125 finished.
   - The work **agrees**
3. BAR (2140-H). Material 1/4 x 1.000 6061-T6, black anodized (MIL-PRF-8625 Type II Class 2 is the usual call-out; naming it is not required). Device centers in CAD X (pin 1 less .100): Q1 2.800, Q2 3.425, Q3 4.050, Q4 4.675, Q5 5.550, Q6 6.175, Q7 6.800, Q8 7.425, U9 8.350. Ends at 2.400 and 8.750, length 6.350. Distance from the left end seen from the device face = 8.750 less CAD X. Seen from the back face, left to right: Q1 .400, Q2 1.025, Q3 1.650, Q4 2.275, Q5 3.150, Q6 3.775, Q7 4.400, Q8 5.025, U9 5.950; BH1 .700, BH2 5.500. Nine holes tapped 4-40 UNC-2B through; two tapped in the lower edge.<br>Hole height: TIP122 .150 + .610 - .102 = .658. LM317T .155 + .620 - .100 = .675. A lower hole would force the largest device down on its lead shoulders, or the screw would not enter. A little more is harmless because the leads are long: at .720 they still pass well through the board.<br>Edge hole offset: lead row at CAD Y 1.380, BH at 1.130, difference .250. Lead center to tab face .085 to .105, mean .095; pad .007. Face of bar is .102 from the lead row, so the hole is .250 - .102 = .148 from the face.
   - The work **agrees**
4. SCREWS. Device: flat washer .032 + shoulder flange .030 + tab .050 + pad .007 = .119; a .375 screw leaves .256, flush with the back of the .250 bar within .006. A .500 screw stands out .131; free space behind the bar is .028 of board plus .040 to the wall = .068, so it would hit the tray. Bottom: lock .025 + flat .032 + board .062 = .119, leaving .256 in the bar, so full thread must be at least about .27 deep. Screw head below the board: .025 + .032 + .080 = .137, deeper than the tallest bottom part (.096) and within the .250 standoff.
   - The work **agrees**
5. INSULATORS. On a TO-220 package the metal tab is joined to the center lead. For TIP122 that is the collector (each output); for LM317T it is the output, net +5V. BH1 and BH2 are on net GND. Without a pad and shoulder washer at U9, +5 V is shorted to ground.
   - The work **agrees**
6. PARTS LIST after the change order, -01 / -02. Bare board 1/1; bar 1/1; C1-C2 2/2; 0.1 uF 8/7; 10 uF 2/2; S1G 24/24; S3GB 8/-; S5GC 1/1; SMCJ28A 1/1; red LED 32/24; AMBER LED DS33 1/1 (was green); 5 A fuse 3/3; 10 A fuse 1/-; J 2/2; TIP122 8/-; 2.2k R1-R32 32/24 (was 1.5k); 1k 8/- for R33-R40 plus 1/1 for R56; 10k 8/- for R41-R48 plus 1/1 for R55; 240 1/1; 715 1/1; 33 ohm 4/4; R57 not fitted in either; TB1-TB4 4/4; TB5 1/1; TP 4/4; U1-U4 4/4; U5-U7 3/3; U8 1/-; U9 1/1; fuse clips 8/6; pad 9/1; shoulder washer 9/1; screw 11/3; flat washer 11/3; lock washer 2/2. C10 sits directly under U8 and decouples only that part.
   - The work **agrees**
7. CAPACITOR. Height free: 1.500 - .250 - .062 = 1.188. A is 1.299, too tall by .111. B is 1.043, leaving about .145 (3.7 mm), which also meets the usual 3 mm vent clearance for an 18 mm can. C is 1.043 but has .394 pitch. B does not touch any neighbor (C1 and C2 are .900 apart). B takes 3 weeks, well before assembly on 11 January 2027.
   - The work **agrees**
8. SPECIFICATIONS. ANSI Y14.5M-1982 became ASME Y14.5; IPC-RB-276 became IPC-6012; MIL-P-13949 became IPC-4101; MIL-STD-275 became IPC-2221; QQ-S-571 became J-STD-006; MIL-STD-2000 became J-STD-001; MIL-F-14256 became J-STD-004; ANSI Y32.16 became IEEE 315 / ASME Y14.44. IPC-SM-840 now uses classes T and H. 0.75% is the IPC limit for bow and twist on surface-mount boards.
   - The work **agrees**
9. ACCEPTABLE ALTERNATIVES. Any sheet size B to D, any clear view arrangement, and separate -01 and -02 views or one view with absent parts marked. Single or split lines for the shared resistor values. A wider non-conflicting set of notes. Drawings are to be Revision A with checked and approved left blank; do not deduct elsewhere for this.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The bar faces south and its devices are on its north face, so looking at that face reverses the order shown in the board plan. The placement file also locates each device by pin 1, .100 east of its center. A professional subtracts .100, checks against pin 2 in the netlist file, reverses the order and labels the view.
- Device hole height: the cards give limits, not one size, and wide lead shoulders (.050 min) cannot enter the .046 hole (.049 max). The hole must be high enough for the tallest case of either package. The LM317T governs at .675, not the TIP122 at .658. The edge holes are also off center in the bar, because BH1 and BH2 are .250 from the lead row.
- The bill of materials and release notes allow insulators for Q1-Q8 only. Expert knowledge (LM317T tab is the output) plus the release notes (bar is grounded) show that U9 would short the 5 V supply. A professional lists nine sets and tells the engineer.
- Version -02 has to be worked out from the netlist. U4 drives the heavy outputs but also carries the serial chain; R57 is a tempting bypass but would lose eight bits; TB4 also carries a chest common; the bar is still needed for U9.
- The change order asks for 35 V capacitors, and purchasing has provisionally chosen one that is .111 too tall for the tray. Only the second option fits both the lid and the pads, at a larger diameter. This needs the change order, purchasing sheet, tray drawing and board thickness together.
- The 1996 notes offered as a starting point cite canceled specifications, tin-lead solder and a banned solvent. A professional rewrites them for a lead-free, immersion gold, surface-mount board. Nothing in the files lists the replacements.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | On 2140-H, device hole positions along the bar are correct and not left-right reversed. | Bar 6.350 long. Seen from the face the devices bolt to, with the lower edge down, holes from the LEFT end are: U9 .400, Q8 1.325, Q7 1.950, Q6 2.575, Q5 3.200, Q4 4.075, Q3 4.700, Q2 5.325, Q1 5.950. If the view is of the back face, the same figures apply from the RIGHT end. The view must say or clearly show which face it is (or dimension it so there is no doubt). Any origin is fine if it works out to the same places. Tolerance on the marker's check .005. |
| c2 | 9 | Height of device holes above the bar's lower edge suits the largest device, including U9. | One height between .675 and .720 (the best answers are .675 to .685), arrived at from the LM317T limits: lead shoulder .155 max + (body .620 max less hole-to-end .100 min) = .675. The memo or drawing shows the limits were used. |
| c3 | 6 | The two edge holes are offset correctly from the device face of the bar, not simply centered. | Edge-hole center line .148 from the device face (equal to .102 from the back face); .143 to .153 accepted. Worked as .250 from lead row to BH1/BH2, less .095 mean lead-to-face, less .007 pad. Positions along the bar from the same left end as c1: BH2 .850 and BH1 5.650. Tapped 4-40 with full thread at least .27 deep. |
| c4 | 9 | Regulator U9 is electrically insulated from the bar, and the change to the parts list is reported. | 2140-A shows or notes insulating pad AND shoulder washer at U9 as well as at Q1-Q8; parts list shows 9 of each for -01 and 1 of each for -02; memo tells Ms. Martin that her list of 8 is short, because the metal tab of an LM317T is its output (+5 V) and the bar is grounded. |
| c5 | 6 | Screw length and hardware quantities on 2140-A are right for both versions. | 4-40 x 3/8 screws throughout: 11 for -01, 3 for -02. Flat washers 11 and 3. Lock washers 2 and 2. (Device stack before the bar is about .119, leaving .256 in a .250 bar. A 1/2 screw stands out about .13 behind the bar, where only .068 is free before the tray wall. 1/4 gives little over one diameter of thread.) |
| c6 | 8 | Parts omitted from version -02 are correctly identified in the parts list and on the drawing. | Absent from -02: Q1-Q8, U8, D25-D32, DS25-DS32, R25-R32, R33-R40, R41-R48, C10, fuse F4 and its clips XF4. Parts-list quantities then read (-01 / -02): red LED 32/24, 2.2k resistor 32/24, 0.1 uF 8/7, S3GB 8/dash, TIP122 8/dash, U8 1/dash, 10 A fuse 1/dash, fuse clips 8/6; 1k 9/1 and 10k 9/1 if combined. The absent parts are also marked or shown on the views or in a table. Leaving C10 fitted costs nothing if the memo says so. |
| c7 | 7 | Parts that look heavy-output but must stay are kept in version -02. | All four are right in -02: U4 fitted (it passes the serial data on to J2 and gives the 32 bits); R57 not fitted in either version; TB4 fitted (its terminal 10 is the +MAG\_C3 common for chest outputs 17-24); U9 and the heat sink bar fitted. |
| c8 | 8 | C1 and C2 are the 35 V capacitor that fits under the tray lid, and purchasing is told. | Option B, EKY-350ELL222MMP1S, stock C-2235B, on the parts list and drawn at about .728 diameter. Memo says option A (1.299 high) will not go in the 1.188 above the board (1.500 - .250 - .062), that C has the wrong lead pitch (.394 against .295), and that requisition 4471 for A must be changed. |
| c9 | 6 | Secondary side view is drawn as seen from below, with parts in the right places. | View is mirrored left to right with readable lettering. The cut-out corner is at lower LEFT. All 40 parts (D1-D32, C3-C10) appear. Reading along the diode row from left: D32 at .90 from the left board edge, D25 at 2.30, D17 at 4.35, D9 at 6.40, D1 at 8.45. A view flipped top to bottom is accepted if consistent and clearly labeled. |
| c10 | 6 | Diode cathodes and other polarity marks are correct on both sides. | With the terminal blocks at the top of each view: secondary side cathode bands D1-D8 up, D9-D16 down, D17-D24 up, D25-D32 down. Primary side: DS1-DS32 cathode up; D33 and D34 cathode down; DS33 cathode left; C1 and C2 plus at left; pin 1 of U1-U7 at lower left and of U8 at upper right. |
| c11 | 5 | Hole chart on 2140-F gives finished sizes and true counts, with plated and non-plated holes separate. | Plated, finished: .016 x 163, .040 x 24, .042 x 4, .046 x 27, .051 x 40, .063 x 16, .125 x 2, slot .055 x .125 x 2. Non-plated: .125 x 2, .156 x 6. Symbols on the view match the chart. |
| c12 | 6 | Fabrication notes cite current specifications in place of the canceled ones on the 1996 drawing. | None of ANSI Y14.5M-1982, IPC-RB-276, MIL-P-13949, MIL-STD-275 or QQ-S-571 survives. In their place at least five of: ASME Y14.5; IPC-6012 Class 2; IPC-4101 with a slash sheet for lead-free FR-4 (such as /99, /101, /121, /124, /126 or /129); IPC-4552 for immersion gold; IPC-SM-840 Class T or H (not Class 3); IPC-9252 for electrical test; UL 94 V-0. Bow and twist is 0.75% (.0075 per inch), not .015. |
| c13 | 4 | Assembly notes give the bench what it needs to mount the devices and solder correctly. | At least four of these five: (1) tighten the device screws to 6 in-lb BEFORE soldering the device leads; (2) workmanship to J-STD-001 and/or IPC-A-610, Class 2, SAC305 no-clean; (3) trim leads to a stated limit no greater than .10 below the board; (4) pad used dry, without compound; (5) greatest heights given: 1.043 above (the capacitor) and about .137 below (screw head and washers under the bar). |
| c14 | 9 | The sheets look and read like finished professional drawings at printed size. | Open the PDF at 100%. Every reference designator is readable and belongs plainly to its part; no text collides with lines, parts or other text; board edge, parts, dimensions and center lines have visibly different line weights or types; parts are drawn to size; an enlarged section through one device shows screw, washers, tab, pad, bar, board and bottom screw in order; the bar has at least two properly related views; every dimension needed to make the board and the bar is there once, with the board dimensioned from TH1. The DXF files hold the same drawings at full size. |

Fatal mistakes:

- Any one of the three drawings (2140-F, 2140-H, 2140-A) is missing, or the PDF will not open.
- The board outline or the six mounting holes are wrong, so the board would not fit the tray.
- The assembly drawing does not show where most parts go, for example only a parts list or a sample of the parts.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
