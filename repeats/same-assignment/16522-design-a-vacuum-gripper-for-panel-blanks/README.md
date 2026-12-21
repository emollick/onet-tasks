# Design a vacuum gripper for panel blanks

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 16522 of [Robotics Engineers](../../../jobs/17-engineering/17-2199.08-robotics-engineers/README.md)

> **O\*NET task:** Design end-of-arm tooling.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second attempt at the same assignment.** The agent did not know of [the first one](../../../jobs/17-engineering/17-2199.08-robotics-engineers/16522-everyday-design-a-vacuum-gripper-for-panel-blanks/README.md). Both were graded in the same way at first, by different graders. The first one was graded again later, with the covering note.

| What was asked | Design one robot-mounted vacuum tool that lifts four different sheet-metal blanks and hangs them on a powder-coating line, with drawings, a cut file and load figures. |
|:---|:---|
| Employer (invented) | Manzano Fluid Power & Automation, Albuquerque, NM |
| To hand over | PDF drawing set with parts list and pick positions, plate DXF, one-page sizing sheet |
| Time a person needs from scratch | **20 hours** (three estimates: 17, 20, 20) |
| Left for a person after the AI | **20 minutes**, so 98.3% of a person's time is saved (three judges: 15 minutes, 20 minutes, 20 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **From:** Carolyn Garcia, Manufacturing Engineer, Alameda Cooler Works  
> **To:** Abebe Franklin, Manzano Fluid Power & Automation (abebe.franklin@manzanofluidpower.com)  
> **Cc:** Lucas Butler  
> **Date:** Tuesday, February 10, 2026, 7:42 AM  
> **Subject:** Vacuum tool for powder line robot, need drawings Thursday
>
> Abebe,
>
> PO 26-0318 is in for the gripper on powder line 1. Please design the vacuum tool that takes flat blanks off the cart and hangs them on the line.
>
> Four blanks, one tool, no changeover. They are the green rows in the schedule, and the DXFs are as they come off the turret press. Station limits are on HS-04. The hook strip grew to 4 inches in rev B, so use that one. Robot sheet and the Kolbrand pages your counter sent me are attached too.
>
> We are cutting the plate here from our own 1/4 aluminum. It is on the laser Friday morning. You supply everything else that goes on it.
>
> By end of day Thursday I need:
>
> 1. Drawing set, PDF. The assembled tool with a parts list (Kolbrand order codes, quantities, hardware), the plate fully dimensioned in inches, and a sheet showing where the cups land on each of the four blanks. Give me the pick position for each blank, flange center measured from the lower left corner of the blank, hook edge up. David Martin will teach from those numbers.
> 2. Plate DXF, ready to cut.
> 3. One page of numbers, PDF: holding force, grip time, tool weight and payload. Lucas needs it for the risk assessment file.
>
> One vacuum circuit or two is your call, as long as it runs on the signals we have at the wrist. Round cups only, and nothing that needs a mill. Hoses and the cable just need to be listed and shown roughly where they run.
>
> Put your drawing number on it and call it rev A.
>
> Carolyn Garcia  
> Alameda Cooler Works

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Blank\_schedule\_powder\_line\_1.xlsx](inputs/Blank_schedule_powder_line_1.xlsx) · Excel workbook, 7 KB
- [Brennholt\_R12\_tool\_flange\_datasheet.pdf](inputs/Brennholt_R12_tool_flange_datasheet.pdf) · PDF, 6 KB
- [EC-2201\_C.dxf](inputs/EC-2201_C.dxf) · CAD drawing (DXF), 17 KB
- [EC-2214\_F.dxf](inputs/EC-2214_F.dxf) · CAD drawing (DXF), 17 KB
- [EC-2226\_D.dxf](inputs/EC-2226_D.dxf) · CAD drawing (DXF), 23 KB
- [EC-2240\_B.dxf](inputs/EC-2240_B.dxf) · CAD drawing (DXF), 17 KB
- [HS-04\_load\_station.pdf](inputs/HS-04_load_station.pdf) · PDF, 6 KB
- [Kolbrand\_vacuum\_catalog\_extract.pdf](inputs/Kolbrand_vacuum_catalog_extract.pdf) · PDF, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MFP-0318-01\_plate\_rev\_A.dxf](output/MFP-0318-01_plate_rev_A.dxf) · CAD drawing (DXF), 20 KB
- [MFP-0318\_numbers\_rev\_A.pdf](output/MFP-0318_numbers_rev_A.pdf) · PDF, 45 KB
- [MFP-0318\_vacuum\_tool\_rev\_A.pdf](output/MFP-0318_vacuum_tool_rev_A.pdf) · PDF, 93 KB

MFP-0318-01\_plate\_rev\_A.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="MFP-0318-01_plate_rev_A.dxf, page 1" width="420"></a>

MFP-0318\_numbers\_rev\_A.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="MFP-0318_numbers_rev_A.pdf, page 1" width="300"></a>

MFP-0318\_vacuum\_tool\_rev\_A.pdf (the first 1 of 4 pages):

<a href="preview/3.webp"><img src="preview/3.webp" alt="MFP-0318_vacuum_tool_rev_A.pdf, page 1" width="420"></a>

Covering note. The graders did not see it.

> Carolyn,
>
> The vacuum tool package is ready: a four-sheet drawing set, the plate DXF and the one-page numbers sheet for Lucas. One tool picks all four blanks. All six 60 mm round cups land on solid metal on every blank, so there is nothing to change over. It is one vacuum circuit and uses two outputs and one input at the wrist.
>
> | Check | Result | Limit |
> |---|---|---|
> | Slip safety factor, EC-2201 hanging vertical | 3.33 | 2.5 minimum |
> | Grip time | 0.29 s | 0.5 s |
> | Tool weight | 7.5 lb | – |
> | Tool plus heaviest blank | 9.36 kg (78% of rating) | 10.8 kg (90%) |
>
> Grip time is calculated from the catalog, which gives no valve or switch delay. Please time it on the first pick.
>
> **Pick positions for David** (flange center from the lower left corner, hook edge up, hold within ±0.12 in.)
>
> | Blank | X, in. | Y, in. |
> |---|---|---|
> | EC-2201 | 17.000 | 17.000 |
> | EC-2214 | 15.250 | 19.700 |
> | EC-2226 | 14.000 | 15.375 |
> | EC-2240 | 12.350 | 9.300 |
>
> - **Corner:** the corners are notched, so measure from where the left and bottom edge lines would meet.
> - **Direction:** flange +X points left when you look down on the blank.
> - **Height:** the tool does not sense stack height. The robot needs to know the top of the stack to within about 1/8 in.
>
> **Before the laser on Friday**
> - The dowel hole is cut as a 0.219 pilot, then reamed to 6 mm H7. It is the only hole finished by hand.
> - Etch the face that goes toward the robot, and do not mirror the part. The plate will also bolt on backward, so check the etch at assembly.
>
> **For Lucas**
> - The slip figure assumes light mill oil. On wet oil, EC-2201 drops to 2.38, below the 2.5 minimum.
> - The ejector holds vacuum if power or air is lost. It does not cover a torn cup or a leak, so the robot should stop if "vacuum OK" drops while carrying.
> - Joint 6 must stay at or below 120°/s with a blank on.
>
> **Still open**
> - **Silicone:** the cups are nitrile and the catalog clears the spring mounts. It says nothing either way about the ejector, manifold, tube and fittings. Get Kolbrand's written confirmation before those go on the line.
> - **Cable and ports:** the catalog gives no pin map for the cable and no port positions for the ejector. Check the cable with a meter before power goes on. Hoses may need small re-routing.
> - **Bend lines:** your DXFs do not show them, so I took them at the corner notch depth. Tell me if any blank bends elsewhere.
> - **Drawing number:** I based MFP-0318 on your PO number. Drawn and checked boxes are blank for signature.
>
> The centering disc and dowel come from the robot's accessory bag, R12-ACC-04, so please have it on hand.
>
> Files are in output/:
> - MFP-0318_vacuum_tool_rev_A.pdf
> - MFP-0318-01_plate_rev_A.dxf
> - MFP-0318_numbers_rev_A.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The tool design, pick positions and safety numbers hold up against the station, robot and catalog limits. Only two small hose-tie holes are missing, and they are easiest to add before the plate is cut.
  - Add a second tie hole beside G3 and G4 in the plate cutting file, hole table and drawings, so those two hose ties can be fitted. (15 minutes)
- **20 minutes** (counts). The tool design, pick positions and safety figures hold up and can be used. But two hose ties cannot be fitted as drawn, and the missing holes are easiest to add before Friday's cutting.
  - Add a second tie hole across the hose at G3 and G4, in both the plate cutting file and the drawings, before the plate is cut. (20 minutes)
- **20 minutes**. The tool fits the robot, holds all four sheets safely and has correct pick positions. But two hose ties cannot be fitted as drawn, and the missing holes are easiest to add before Friday's cutting.
  - Add a second tie hole across the tube from G3 and from G4, in the cutting file, plate drawing, hole table and hose sheet, before the plate is cut. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Two of the seven hose ties, at holes G3 and G4, cannot be fitted as drawn. Each has one hole in solid plate, with nothing to loop back through. Each needs a second hole across the tube, added before the plate is cut. *(does not work)*

Slips that would do no harm:

1. The parts list says 2.4 m of the 6 mm tube is used, but the cut lengths on sheet 2 add up to 2.465 m. The 3 m ordered is still enough. *(fact or figure)*
2. The note on sheet 4 names only two blanks as deliberately picked off center. EC-2226 is also off center, by 0.625 in. in Y, and should be named. Its taught position is correct. *(wording)*

The verdict: A sound, well-documented tool design: holding force, grip time, payload and all four pick positions check out against the source files. Its one real fault is two hose-tie holes that cannot work as drawn and should be fixed before the plate is cut.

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
| What it does best | All six cups land on sound metal on all four blanks, and the pick positions, flange orientation and altitude-corrected holding force are right. | One six-cup tool lands correctly on all four blanks, with pick positions, plate file and force figures that check out against the source files. | One six-cup tool lands cleanly on all four blanks, with correct pick positions, altitude-corrected holding force and a plate file ready to cut. |
| What holds it back | Two hose ties, at G3 and G4, cannot be fitted because each lacks a second hole, and the plate is cut Friday morning. | Two hose ties cannot be fitted as drawn, because each needs a second hole that is missing from the ready-to-cut plate file. | Two hose-tie holes, G3 and G4, lack a partner hole, so those ties cannot be fitted until the shop adds two small holes. |
| Why this grade | Everything requested is here, and the cup positions, plate fit, forces and payload hold up against the source files. It avoids traps many would miss. The two missing tie holes are easily drilled and don't affect lifting. | The grip, cup positions, robot fit and load figures are right, and the easy traps were avoided. Two missing tie holes are a nuisance the shop can drill in minutes, and they do not affect how the tool works. | The grip, fit, weight and teaching positions are right, and it avoids traps such as altitude, the mirrored flange and the wider hook strip. The missing tie holes are a small nuisance, easily drilled, and don't affect lifting. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed holding force from the catalog formula, interpolated atmosphere and schedule weights. Vertical factors 3.33, 3.81, 6.22 and 8.30, flat factors and wet-oil factors all match.
- Recomputed grip time: 119 cm³ at 2.4 s per liter gives 0.29 s, which matches.
- Computed plate weight from the DXF area: 4.24 lb (1.93 kg), matches. Tool total of about 3.39 kg matches.
- Computed blank centers of mass from the DXFs. Combined offsets 41, 75, 32 and 29 mm, worst moment 6.4 Nm and inertias 0.87, 0.82, 0.48 and 0.29 kg·m² all match.
- Checked payload derating at each offset and the 90% limit. All four blanks pass as stated.
- Placed all six cups on all four blank DXFs. Cup centers, lip-to-feature clearances (2.03, 0.57, 0.55, 0.54 in.), keep-out clearances and overhangs all match and pass.
- Checked that the plate stays inside the HS-04 rev B keep-out line (4.0 in. hook strip, 1.0 in. other sides) at every pick position. It does.
- Compared the plate DXF with the sheet 3 dimensions and hole table. They match. Outline is closed, units are inch, and entities are on CUT and ETCH only.
- Checked the flange pattern, dowel position, mirrored +X direction and wrist connector side against the R12 sheet. All correct.
- Checked the stack-up: M6 thread engagement 8 mm (7 to 10 allowed), dowel and disc depth, M4 screw lengths, and 2.376 and 2.06 in. heights. All correct.
- Checked the ejector and manifold against the 75 mm wrist radius. Both clear it.
- Checked order codes, voltages, signals, cable and tube sizes against the Kolbrand and R12 pages. All correct.
- Added up the tube cut lengths: 2.465 m, against 2.4 m on the parts list and 2.45 m on the numbers page.
- Looked at every page image. Everything is legible, and measured drawing scales match those stated.

Inspector 2:

- Holding force recomputed from the catalog and schedule: 121.4 N per cup and 729 N total. Factors are 3.33 / 3.81 / 6.22 / 8.30 vertical and 9.5 flat for EC-2201. All match.
- Grip volume and time recomputed: about 119 cm³ and 0.29 s. Matches.
- Plate area and weight from the DXF: 175.0 sq in, 4.24 lb, 1.93 kg. Matches. Tool total of 3.39 kg adds up.
- Combined center of mass, payload derating, static moment and inertia recomputed for all four blanks from the DXF geometry: 41/75/32/29 mm, 6.4 Nm, 0.87 kg·m². All match.
- Cups overlaid on the four blank DXFs: clearance to holes, slots and bend lines, the 4.0 in. hook strip, the 1.0 in. sides, overhang and the ±0.12 allowance. All within limits and the tables are right.
- Plate DXF against sheet 3: outline, all 25 holes, layers, units and closed profile agree.
- Flange pattern, dowel, centering bore, ejector, manifold and compensator hole sizes and spacings against the data sheets: right.
- View handedness (flange +X left and connector on the right from the robot side): right.
- Screw lengths, thread engagement, stack-up and pick height of 2.06 in.: right.
- Wrist 75 mm clearance to the ejector, manifold and compensators: clear.
- Signals, connector, no-silicone and no-milling rules, and parts list codes against the inputs: right.
- Cable tie holes checked against the plate outline and the routing on sheet 2: G3 and G4 do not work as drawn.
- Tube cut lengths added up: 2.465 m, against 2.4 m stated on sheet 1.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Governing load: EC-2201, 13.17 lb (5.97 kg), held vertical at 3 m/s2. Required total cup force = 5.97 x (9.81+3.0) x 2.5 / 0.35 = about 547 N, using the OG oil-grip cup on light oil. Horizontal pick (S = 2.0) needs only about 153 N.
   - The work **agrees**
2. Working vacuum: 4,990 ft gives about 84.3 kPa atmosphere; 60% switch setting = about 50.6 kPa. Cup force is 0.843 of catalog: OG-50 = 84.3 N, OG-60 = 121.4 N, OG-80 = 216 N.
   - The work **agrees**
3. Cup choice: 6 x OG-60-N gives 728 N, S = 3.3 (pass); 8 x OG-50-N gives 674 N, S = 3.1 (pass). 6 x OG-50 gives S = 2.3 and 4 x OG-60 gives S = 2.2 (both below 2.5). SF cups are silicone and barred; BL cups are not for vertical use. OG-80 needs a 3.98 in solid strip and the EC-2226 ribs are 3.75 in.
   - The work **agrees**
4. Cup pattern: with OG-60 cups in two vertical columns, columns sit about 18.0 to 18.75 in apart (set by the EC-2226 ribs centered 18.55 in apart) with outer rows at least 12 in apart (22 ga overhang limit of 10 in on the 32 in EC-2226). Checked example: columns at +/-9.25 in, rows at -6.5, 0, +6.5 in, plate 21.5 x 15.5 in.
   - The work **agrees**
5. Pick positions for that example, flange center from lower left corner: EC-2201 (17.0, 17.0), EC-2214 (15.0, 13.875), EC-2226 (14.0, 16.125), EC-2240 (12.25, 9.0). Other patterns give other positions; every one must keep lips 8 mm from edges and openings, tool 1.0 in inside three sides and 4.0 in below the hook edge.
   - The work **differs, and the work is right**: Different cup pattern; its positions clear every edge, hole, slot, bend line and keep-out when checked against the DXFs.
6. Level compensator: LC-15 (14.5 mm plate hole, 30 N side load). With six cups the side load is 76.5/6 = 12.8 N, over the LC-10 limit of 12 N; stack tilt of 3/8 in is 9.5 mm.
   - The work **agrees**
7. Grip time: about 0.12 liter for six OG-60, compensators, tube and manifold. VE-10 about 0.29 s and VE-15 about 0.17 s meet 0.5 s; VE-07 about 0.74 s does not. One VE ejector uses the 2 outputs and 1 of the 2 inputs at the wrist.
   - The work **agrees**
8. Payload: center of mass is near 35 to 55 mm from the flange face, so the rating is about 12.0 kg and the 90% limit about 10.8 kg. Tool must stay under about 4.8 kg. An uncut 21.5 x 15.5 in plate comes to about 11.0 kg total and fails; an H-shaped or lightened plate gives about 9.5 kg. Flange screws M6 x 16 (about 8 mm engagement with a washer).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
