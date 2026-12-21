# Lay out a MEMS accelerometer package assembly

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Microsystems Engineers](../README.md) › everyday assignment for O\*NET task 16503

> **O\*NET task:** Create schematics and physical layouts of integrated microelectromechanical systems (MEMS) components or packaged assemblies consistent with process, functional, or package constraints.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Place an accelerometer die, its interface chip and a capacitor in a ceramic package, route every bond wire, and issue the assembly drawing and bonder file. |
|:---|:---|
| Employer (invented) | Marburg Instrument Company, Cincinnati, OH |
| To hand over | Assembly layout drawing (DXF and PDF) and wire bond coordinate file (CSV) |
| Time a person needs from scratch | **12 hours** (three estimates: 11, 12, 13) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **ST-300 spindle sensor: build review notes**
>
> **Tuesday, October 13, 2026, 10:00. Marburg Instrument Company, Cincinnati, conference room B**  
> Present: Linda Hicks, Gabriel Fowler, Austin Li, Sean Powell, Sara Le. Notes: L. Hicks
>
> **Where we are**
> - Sensor dies, interface dies and ceramic packages are all in stock, enough for a 12-piece prototype build of the sensing element, part 40417.
> - Board 40382 rev B is at fab. The package pinout is frozen. Sean's list is final.
> - The build is on the bonder the week of October 19. Nothing can be bonded until Austin has a layout.
>
> **Decided**
> - Both dies and the VREF capacitor go in the one cavity.
> - +a on the sensor die points toward lead 1. That puts it along the spindle axis once the board is in the housing.
>
> **Action item 1. Owner: Sara. Due Friday, October 16, noon.**
>
> Do the assembly layout for 40417, rev X1: place the two dies and the capacitor in the package, and route every wire. Follow WI-418 and the two die sheets. Placement is your call inside those limits.
>
> Hand over:
> 1. `40417_X1.dxf`, the assembly layout drawing on our B border, with everything WI-418 section 5 calls for
> 2. `40417_X1.pdf`, the plot of the same sheet
> 3. `40417_X1_wires.csv`, the wire file for the bonder
>
> Title block: "LAYOUT, SENSING ELEMENT" / "1-AXIS, LCC-28".
>
> Gabriel checks the drawing and sets up the die attach from it. Austin programs the bonder from the CSV, so the two have to match.
>
> **Files**
> - `40417_connections.xlsx`: pinout, inside nets, parts (Sean)
> - `MX2140_die_sheet_revC.pdf`: sensor die
> - `TA7312_bare_die_sheet_r1p2.pdf`: interface die
> - `die_pad_coordinates.csv`: pads for both dies, same numbers as the sheets
> - `BTC-28C450-07_package.pdf` and `BTC-28C450-07_top.dxf`: package
> - `WI-418_revF.docx`: layout rules
> - `BORDER_B_15X.dxf`: border and layers
>
> Next review: Tuesday, October 20, 10:00.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [40417\_connections.xlsx](inputs/40417_connections.xlsx) · Excel workbook, 9 KB
- [BORDER\_B\_15X.dxf](inputs/BORDER_B_15X.dxf) · CAD drawing (DXF), 53 KB
- [BTC-28C450-07\_package.pdf](inputs/BTC-28C450-07_package.pdf) · PDF, 7 KB
- [BTC-28C450-07\_top.dxf](inputs/BTC-28C450-07_top.dxf) · CAD drawing (DXF), 51 KB
- [MX2140\_die\_sheet\_revC.pdf](inputs/MX2140_die_sheet_revC.pdf) · PDF, 7 KB
- [TA7312\_bare\_die\_sheet\_r1p2.pdf](inputs/TA7312_bare_die_sheet_r1p2.pdf) · PDF, 8 KB
- [WI-418\_revF.docx](inputs/WI-418_revF.docx) · Word document, 39 KB
- [die\_pad\_coordinates.csv](inputs/die_pad_coordinates.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [40417\_X1.dxf](output/40417_X1.dxf) · CAD drawing (DXF), 210 KB
- [40417\_X1.pdf](output/40417_X1.pdf) · PDF, 710 KB
- [40417\_X1\_wires.csv](output/40417_X1_wires.csv) · CSV table, 1 KB

40417\_X1.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="40417_X1.dxf, page 1" width="420"></a>

40417\_X1.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="40417_X1.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> The 40417 rev X1 layout is done: the drawing, its 15:1 B-size plot, and the 25-row wire file for the bonder. As drawn, it meets every WI-418 rev F limit and both die sheets. The wires in the drawing, the wire table and the CSV match each other and Sean's list.
>
> **Placement** (mm from package center, lead 1 at top)
>
> | Part | X | Y | Rotation from supplier sheet |
> |---|---|---|---|
> | MX2140 | -1.40 | -0.25 | 90° CCW, so +a points at lead 1 |
> | TA7312 | 1.50 | 0.00 | 90° CCW |
> | CREF | 0.20 | -2.50 | 0° |
>
> **Tightest results**
>
> | Check | Result | Limit |
> |---|---|---|
> | Die gap | 0.45 | 0.40 min |
> | CA, CM, CB wires | 0.702, 0.700, 0.702 | 0.80 max |
> | CA to CB length match | equal | within 0.02 |
> | VREF to capacitor | 0.873 | 1.20 max |
> | Longest wire (9, CSN) | 2.356 | 2.50 max |
> | Steepest wire (22, VSSD) | 38.7° | 45° max |
> | Closest wire pair (15 and 16) | 0.136 | 0.10 min |
> | Lid clearance over the sensor cap | 0.45 | 0.30 min |
>
> **For Gabriel**
> - **Placement tolerance:** the title block allows ±0.05 and ±1°, which is too loose to guarantee the two TA7312 sense-wire limits.
>   - If both dies shift the full 0.05 and one is turned 1°, the CA/CB mismatch reaches about 0.030 against the 0.02 limit.
>   - Those wires could also reach about 0.83 against the 0.80 limit.
>   - I suggest measuring both dies after cure and before bonding. Tighter placement at die attach would also work.
> - **Epoxy fillet:** the dashed line 0.10 from the TA7312 and CREF is my reference line, not a supplier figure. The note keeps the fillet under 0.35, off the sensor die and off the capacitor's top plate.
>
> **For Austin**
> - Wires 1 to 6 stitch onto gold bumps on TA7312 pads 16 to 21. The WI-418 CSV format has no row for bumps, so they need to be programmed separately.
>
> **Before issue**
> - I entered "S. LE" as drawn by, since this is Sara's action item, and left the drawn date blank. Once the date is added in the DXF, the PDF needs replotting. Checked and Released are blank, as WI-418 requires.
> - I checked the DXF with software but not in AutoCAD. Please open it there once before release.
>
> Files are in output/:
> - 40417_X1.dxf
> - 40417_X1.pdf
> - 40417_X1_wires.csv

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Part positions, all 25 wires and the clearances meet the rules, and the drawing matches the bonder file. The only gap is a blank drawing date, which changes nothing in the build and can be penned in at checking.
- **Nothing** (counts). Wire positions match the supplier pad data, the connections match the list, and spacing, length and height limits are met. The blank drawing date changes nothing for the people checking or building it.
- **Nothing**. The parts placement and all 25 wires meet the layout rules, and the drawing matches the bonding machine's file exactly. The blank drawing date affects nothing anyone does, and the checker can fill it in when signing.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The title block names S. Le as the drafter but leaves the date drawn blank. The company's layout rules let only the Checked and Released boxes stay empty, so the drawing date should be filled in. *(missing)*

The verdict: The layout is sound and ready to check: all 25 wires go to the right places, every spacing, length and height limit is met, and the drawing matches the bonder file. The only flaw is a blank drawn date in the title block.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | All 25 wires land on the right pads and leads, meet the tight spacing and length rules, and match between drawing and bonder file. | All 25 wires meet the length, angle, spacing and matching limits, and the wire file agrees with the drawing. | All 25 wires follow the length, spacing and bonding rules, and the bonder file matches the drawing wire for wire. |
| What holds it back | The drawing date is left blank in the title block, and labels are small and crowded around the capacitor and lower die pads. | The drawn date is blank in the title block, and a few dimension lines and small labels crowd the top view. | The drawing date is blank, and some small labels and dimension lines crowd each other around the dies and capacitor. |
| Why this grade | The placement obeys every company and supplier limit I checked, the sensor points the right way, and drawing and machine file agree. The team could build from it immediately; only a missing date needs filling in. | The build team could set up die attach and program the bonder from this as it stands. It catches the traps in the rules and die sheets, and the only confirmed slip is a missing date. | The chips are placed and wired within every limit checked, easily missed supplier rules are followed, and the drawing and machine file agree. The build could start from it; only a missing date needs filling in. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The placements and wire positions I checked agree with the supplier sheets and layout rules. The drawing and bonder file match, and everything requested is there. The blank date is a routine sign-off entry.
- **Nothing** (counts). The parts sit where the rules allow, every wire goes to the right place, and the drawing and machine file match exactly. The blank date and sign-offs are filled in during normal checking.
- **Nothing**. The parts fit, every connection goes to the right place within the length and spacing limits, and the drawing matches the bonding machine's file. The blank drawn date is a routine sign-off detail.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The layout is sound: both chips and the capacitor are placed within every limit, and all 25 wires connect the right points. The drawing, its plot and the bonding file match. No mistakes were found, and the message openly flags the placement tolerance risk.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | All 25 wires follow the layout rules and die sheets, and the drawing, wire table and bonder file agree exactly. | All 25 wires land on the right pads within every limit, and the drawing, wire table and bonder file agree exactly. | Every placement and wire meets the layout rules and both die sheets, and the drawing, wire table and bonder file agree exactly. |
| What holds it back | Some labels crowd or cross lines around the capacitor and interface die, and the drawing was never opened in AutoCAD. | The placement tolerance risk to the matched sense wires is raised only in the message, not on the drawing the die-attach setup uses. | The top view is slightly crowded, with small pad labels and dimension lines running through the parts, and the drawn date is left blank. |
| Why this grade | Parts and wires sit within every limit I checked, and the sheet carries everything the instruction lists. It also warns that the standard placement tolerance could break the sense-wire limits, which many professionals would miss. | The layout can go straight to checking and bonding: parts are correctly turned and placed, every wire meets the rules, and all three files match. It also warns that normal placement error could break two wire limits. | The layout can go straight to checking and bonder programming. All limits I checked are met, nothing required is missing, and the message warns that normal placement tolerance could break the critical sense-wire limits. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Pad positions: recalculated every MX2140 and TA7312 pad from die\_pad\_coordinates.csv with 90 deg CCW rotation and the stated centers; all bonded pads in the CSV match
- Wire lengths: recalculated all 25; all match the CSV and the drawing table to 0.001, within 0.50 to 2.50
- Netlist: every wire checked against Sean's pinout and inside nets, including OUTP/OUTN on leads 17/18 and VREF taken from the capacitor to lead 15; correct, with the right pads left open
- Sense wires: CA 0.702, CM 0.700, CB 0.702, under 0.80 and matched; VREF to capacitor 0.873, under 1.20; digital wires well over 0.50 from the sense wires
- Wire angles: steepest is wire 22 at 38.7 deg, under 45
- Wire spacing: no crossings; closest pair is 15 and 16 at 0.136, over 0.10
- Placement: die gap 0.45, capacitor to die at least 0.43, floor-edge margins, 0.05 grid and 90 deg steps all within WI-418
- Stitch sites: finger stitches 0.25 from the inner end, with 0.08 offsets on shared fingers; floor downbond 0.45 from the TA7312 and 0.38 from CREF; all pass
- Heights: cap top 1.000, loop 0.750, TA7312 0.405, CREF 0.175, lid clearance 0.45; all correct
- Sense axis: +a points to lead 1; silicone dots D1 to D3 are at the die-sheet positions after rotation
- DXF: opens and audits with no errors; wire lines and ball dots match the CSV; package outlines and fingers match the supplier DXF; border layers are kept; dimensions read true
- PDF: 17 x 11 in at 15:1; all page areas viewed enlarged and legible; every WI-418 section 5 item is present
- Parts table: stock numbers, descriptions and quantities match the Parts tab
- Message: the tightest-results table matches my figures; the tolerance warning reproduces at about 0.030 mismatch and 0.83 length
- Wire file: header, numbering order, site names and three-decimal format follow WI-418 section 6

Inspector 2:

- Pad positions: transformed all 35 die pads from die\_pad\_coordinates.csv with the stated centers and 90 deg CCW rotation. Every ball and die stitch in the CSV lands on the named pad to 0.001 mm.
- Nets: all 25 wires match Sean's final list, including OUTP on 17, OUTN on 18 and VREF taken from CREF to lead 15. The right pads are left open.
- Finger stitches: all sit 0.25 mm from the inner end on the centerline. The two-wire fingers (20 and 21) are at +/-0.08 mm.
- Wire lengths: recalculated all 25 and they match the CSV and the drawing table. Range is 0.552 to 2.356 mm, inside 0.50 to 2.50.
- Wire rules: steepest angle 38.7 deg, closest pair 0.136 mm (15 and 16), no crossings, and no wire over a part it does not bond to.
- TA7312 rules: CA/CM/CB are 0.702/0.700/0.702 mm, CA and CB are equal, VREF to CREF is 0.873 mm, and digital wires are more than 1.4 mm from the sense wires.
- Placement: die gap 0.45, MX2140 to CREF 0.43, TA7312 to CREF 0.53, floor edge clearances and the 0.05 mm grid all pass.
- Downbond: 0.45 mm from TA7312, 0.388 mm from CREF and 0.235 mm from the nearest wire. All pass.
- CREF bonds: at least 0.17 mm from the edge and 0.36 mm apart. Both pass.
- Section heights: cap 1.000, loop 0.750, TA7312 0.405, shelf 0.400, CREF 0.175 and lid clearance 0.45 all agree with the die, package and bond line data.
- Orientation: the +a arrow points to lead 1, and C1 goes to CA, so +a raises CA. Silicone dots D1 to D3 are transformed correctly.
- DXF: audits with no errors, is in mm, package geometry matches the supplier DXF, all dimensions are true measured values, and border layers and title block text are correct.
- PDF: 17 x 11 in, plots at 15:1, matches the DXF, and is readable when zoomed in.
- CSV: header, wire numbering order and site names follow WI-418 section 6. All rows match the drawing's wire table.
- Message: the tolerance warning (0.030 mm mismatch, about 0.83 mm length) was reproduced at 0.0299 and 0.826. The other stated results also check.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Orientation: the MX2140 is rotated 90 degrees counterclockwise so its +X sense arrow points to lead 1 (+Y). Its pad shelf then faces right (+X), so it sits on the left of the cavity. The TA7312 is also rotated 90 degrees counterclockwise so pads 16-22 face the sensor, and it sits on the right next to the used leads 15-28 and 1.
   - The work **agrees**
2. Wire count is 25: 6 die-to-die (SHLD-SHD, C1-CA, PM-CM, C2-CB, ST-STO, SUB-SUBB), VREF to capacitor, VSUB downbond to the floor, and 17 to package leads: capacitor to lead 15, one each to leads 1, 16, 17, 18, 19, 22, 23, 24, 25, 26, 27, 28, and two each to leads 20 (VSSA) and 21 (VDD).
   - The work **agrees**
3. No wire goes to leads 2-13 (NC) or lead 14 (tied to the die floor inside the package). Die pads left open: MX2140 WLT, and TA7312 TCAL, ATB0, ATB1, TM.
   - The work **agrees**
4. Relative die position: PM and CM must be level for CA and CB to match within 0.02 mm. The TA7312 center is therefore 0.25 mm above the MX2140 center (0.15 to 0.35 on the grid passes at a 0.45 mm gap). Placing both centers on the package centerline fails the match.
   - The work **agrees**
5. Die gap is 0.40, 0.45 or 0.50 mm on the grid: 0.40 is the WI-418 minimum, and above 0.50 the C1 and C2 wires exceed 0.80 mm.
   - The work **agrees**
6. Any placement that meets every limit is acceptable. With the two sense pads level and a 0.45 mm gap, TA7312 center X runs about 1.20 to 1.70 mm (left limit is the sensor die to floor edge, right limit is the 45 degree angle on the TEMP wire), and Y about -0.15 to +0.20 mm (2.50 mm wire limit and wire angles).
   - The work **agrees**
7. One checked solution, centers in mm: MX2140 (-1.30, -0.15), TA7312 (1.60, 0.10), capacitor (0.35, -2.55). Gap 0.45; CA and CB wires 0.702 each; VREF to capacitor 1.028; longest wire VCM to lead 16 at 2.414; downbond 0.500; no crossings. Single stitches land 3.80 mm from the package centerline (3.55 + 0.25).
   - The work **differs, and the work is right**: Different placement, recalculated from pad data: every spacing, length, angle and clearance limit is still met.
8. Heights above die floor: sensor die top 1.00 mm (0.050 + 0.950), sensor pads 0.55, interface die top 0.405 (0.025 + 0.380), finger shelf 0.40, lid underside 1.45. Clearance to lid is 0.45 mm against a 0.30 minimum; the highest loop is 0.75.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
