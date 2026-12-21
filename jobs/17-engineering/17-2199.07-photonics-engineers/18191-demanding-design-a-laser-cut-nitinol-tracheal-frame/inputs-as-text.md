# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DI-TF16\_design\_inputs\_revB.docx

[Open the file](inputs/DI-TF16_design_inputs_revB.docx) · Word document, 39 KB

**TF-16 tracheal frame: design inputs**

#### 1 What it is

TF-16 is a self-expanding nitinol frame for large dogs with a collapsing trachea. It is cut from tube in one piece, shape set to 16 mm, etched and electropolished, fitted with tantalum markers, and pushed out of a small sheath into an airway of about 14 mm. It joins TF-14, which has been sold since March 2025 for airways of about 12 mm.

#### 2 Why we are not simply scaling TF-14

Of 112 TF-14 frames placed, 14 are known to have broken a strut within nine months, all in dogs that still coughed hard (see FA-2291). No TF-14 has been reported as letting the airway close. Two trial variants, builds B and C, were made on the TF-14 tube and put through the bench in January and February. Neither was released: B broke sooner than the released build, and C did not break but was judged too soft to hold a large airway.

#### 3 Requirements

| **No.** | **Requirement**                                                                                       | **Value**                                                                             | **Source**                        |
|---------|-------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------|-----------------------------------|
| R1      | Outside diameter, free, 37 C                                                                          | 16.0 mm ± 0.3                                                                         | Sizing chart                      |
| R2      | Airway it is placed in                                                                                | 14.0 mm nominal                                                                       | Sizing chart                      |
| R3      | Frame length at 14.0 mm, end crown to end crown, marker eyelets not counted                           | 62 mm ± 2                                                                             | I. Carlson                        |
| R4      | Length change from loaded to 14.0 mm                                                                  | 8 % or less                                                                           | I. Carlson                        |
| R5      | Radial force resisting the airway as it closes on the frame, at 12.0 mm, 37 C, per cm of frame length | 5.8 N/cm or more                                                                      | Cadaver work CW-118               |
| R6      | Cough life, 14.0 mm down to 11.6 mm and back                                                          | 10,000,000 cycles with no strut fracture                                              | Fluoroscopy, 9 dogs               |
| R7      | Distance between neighbouring crowns around the ring, at 14.0 mm                                      | 3.8 mm or less                                                                        | Tissue ingrowth, TF-14 field data |
| R8      | Delivery                                                                                              | 9 Fr sheath, YV-DS series                                                             | I. Carlson                        |
| R9      | Markers                                                                                               | At least 4 tantalum TM-080 at each end, evenly spaced                                 | I. Carlson                        |
| R10     | Material                                                                                              | Nitinol to ASTM F2063, superelastic in the airway                                     | Materials                         |
| R11     | Ring to ring connection                                                                               | At least 3 bridges per gap, evenly spaced, no bridge in line with one in the next gap | Neck bend test                    |
| R12     | Finished edges                                                                                        | Electropolished, no recast metal left                                                 | FA-2291                           |

R5 and R6 are measured the same way as for TF-14 (job TL-25-0388).

#### 4 Pilot lot

Forty finished frames by Friday 22 May 2026: 24 for the bench, 10 for the first cases, 6 held back. Shape setting, etch, markers and inspection take the last five working days. First cases are pencilled in for the second week of June. Regular production is planned at about 25 frames a week from the week of 6 July.

#### 5 Changes

| **Rev** | **Date**   | **Change**                                                                              | **By**                 |
|---------|------------|-----------------------------------------------------------------------------------------|------------------------|
| A       | 2026-03-06 | First issue                                                                             | H. Goldberg            |
| B       | 2026-04-13 | R5 raised from 5.0 to 5.8 N/cm after CW-118. R7 added. Length changed from 60 to 62 mm. | H. Goldberg, A. Pruitt |

## FA-2291\_TF-14\_explant\_report.pdf

[Open the file](inputs/FA-2291_TF-14_explant_report.pdf) · PDF, 36 KB

```
Yellowhouse Veterinary Products, Lubbock, TX
FA-2291 issue 1
Page 1
FA-2291: TF-14 explanted frames
Abebe Carr, Failure Analysis. 2026-01-30. Seven frames from six clinics, received August to December 2025.
Summary
All seven frames are released TF-14 (build A). Every one broke by fatigue at a crown. In six of the seven
the crack started on the bore-side edge of the crown, at a spot where a thin skin of recast metal was still
there after finishing. In the seventh (E4) the start point had been rubbed away. We saw no corrosion pits
and no bulk inclusions at any start point.
Frame
Months in
Broken
struts
Ring
Start of crack
Widest gap between
striations, µm
E1
5
1
2
ID edge, inside of crown
0.31
E2
8
2
5, 6
ID edge, inside of crown
0.28
E3
3
1
10
ID edge, inside of crown
0.35
E4
9
3
1, 2
rubbed, not readable
-
E5
4
1
6
ID edge, inside of crown
0.33
E6
6
1
11
ID edge, inside of crown
0.30
E7
4
2
5, 10
ID edge, inside of crown
0.34
Figure 1. Recast metal left on the finished edge, thickest of five sections per frame.
Discussion
The recast skin is brittle and cracks early, which gives the fatigue crack a head start. It is not the whole
story. Bench frames of build B, cut and finished the same way, broke sooner than A, and build C frames,
also cut and finished the same way, ran to ten million cycles. So the skin matters most where the crown is
already working hard. I would want both dealt with on the next frame, and I would not rely on one of them
to excuse the other.
The OD edges were clean on all frames. Traveller records show set Q-14 and the 10 minute etch cycle for
every lot involved.
Samples kept in cabinet 4, mounts 2291-01 to 2291-35.
```

## LCR-07\_laser\_cut\_rules\_revF.docx

[Open the file](inputs/LCR-07_laser_cut_rules_revF.docx) · Word document, 39 KB

**Laser-cut tube parts: design and drawing rules**

#### 1 Where this applies

Any implant or instrument part cut from tube on Station 2 (fibre) or Station 5 (femtosecond). It covers how we size cut features and how we want the pattern file. It does not tell you how strong or how soft a part should be.

#### 2 How the stations cut

- The beam is fixed and points straight at the tube axis. The tube turns and feeds under it. Neither station has an offset or tilt head.

- Tube feeds forward out of the collet through a guide bush and is cut just past the bush. Positive X on the pattern points back toward the collet, so X = 0 is the free end.

- Both stations cut wet, with water through the bore to protect the far wall.

#### 3 Cut features

| **Item**             | **Rule**                                                                                                                                                                                                     |
|----------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Widths               | Quoted at the outside diameter unless the drawing says otherwise.                                                                                                                                            |
| Slots between struts | As-cut width at least 2.5 times the kerf at the OD, and never under 0.060 mm. Anything tighter traps the sliver.                                                                                             |
| Recast               | Must be gone from every finished edge. The qualified-set sheet gives depth by edge; the etch log gives what we take off.                                                                                     |
| Loaded clearance     | Neighbouring struts keep at least 0.030 mm between them when the part is packed in its sheath.                                                                                                               |
| Bridges              | Same number in every ring gap, evenly spaced. Step the set round by one crown from gap to gap. Finished length at least 0.40 mm, crown edge to crown edge, so facing crowns do not lock when the neck bends. |
| Tube                 | Use nominal OD and wall for the pattern. The cell trims the angle scale to the measured stick.                                                                                                               |

#### 4 Etch and electropolish

The standard NiTi cycle is 10 minutes after shape setting, at 21 C. It may be set anywhere from 8 to 20 minutes. At least 0.010 mm must come off every surface, bore edges included, to clear the furnace oxide. The bath attacks the bore more slowly than the outside because it has to flow through the tube. Log EP lots give widths and walls before and after; flat faces go at the same rate as the edges next to them.

#### 5 Pattern file

- DXF, R2010 or later, millimetres, full size.

- X runs along the tube. Y runs round it, measured on the outside surface of the raw tube and seen from outside. One full turn, Y = 0 to Y = pi times raw OD. The whole part, not one repeat.

- The cut closes on itself at the seam. A closed shape that crosses the seam is drawn as one closed line running past the seam, not chopped in two. The two end profiles go right round the tube and are drawn from Y = 0 to Y = pi times OD with ends that meet.

- True polylines or lines and arcs. No splines, hatches or blocks. No doubled lines.

| **Layer**  | **What goes on it**                                                                 |
|------------|-------------------------------------------------------------------------------------|
| EDGE_ASCUT | Edge of the part as it leaves the laser, before etch                                |
| BEAM_PATH  | Centre of the beam. Kerf is already allowed for here; the controller adds no offset |
| PIERCE     | Pierce point and lead-in for every beam path, numbered in cutting order             |
| REF        | Tube outline, seam, axis, title text                                                |

#### 6 Cut sheet

Send one with every pattern: part, tube item and mill lot, station, qualified set, assist gas, kerf used, etch minutes, as-cut and finished sizes with limits for first-piece check, cut length and time per part. Any set not on the qualified list needs a section study first, which takes the cell about three weeks.

#### 7 Changes

| **Rev** | **Date**   | **Change**                                                                      |
|---------|------------|---------------------------------------------------------------------------------|
| D       | 2024-08-19 | Station 5 added                                                                 |
| E       | 2025-05-02 | Bridge stepping rule                                                            |
| F       | 2026-01-12 | Loaded clearance 0.030 mm, was 0.020. Recast rule reworded after FA-2291 draft. |

## SIM-0412\_TF-14\_strain\_summary.pdf

[Open the file](inputs/SIM-0412_TF-14_strain_summary.pdf) · PDF, 65 KB

```
Yellowhouse Veterinary Products, Lubbock, TX
SIM-0412 issue 2
Page 1
TF-14 strain summary, builds A and C
Julie Griffin, Simulation. 2026-02-27. Requested by H. Goldberg.
What was run
One ring of each build with its half bridges, finished sizes from the metrology sheet (wall 0.209 mm, strut
0.200 mm at the OD, 12 crowns). Superelastic material card from lot K7650 wire-equivalent tests at 37 C.
Set at 14.0 mm, closed to the 9 Fr sheath bore (2.50 mm), opened to 12.0 mm, then cycled 12.0 to 9.6 mm
and back, which is the cough used on rig CR-1. Build B was not run.
Result
Build
L, mm
Strain when loaded in
the sheath, %
Cough cycle, highest minus lowest
strain at the worst point, %
Where
A
4.0
7.1
1.47
Inside of crown, ID
side
C
5.5
3.7
0.78
Inside of crown, ID
side
Figure 1. Peak crown strain against frame diameter, measured from the set shape.
Notes
Over this range the crown strain follows diameter change closely enough to a straight line that I would be
comfortable reading between the points. The mesh was refined at the crowns until the peak moved by less
than 2 %. Edges are modelled clean: no recast, no notches. Struts are modelled with radial side walls, as
cut. I have no capacity for a TF-16 model before mid-May, sorry.
```

## TF-14-100\_revC\_frame\_drawing.pdf

[Open the file](inputs/TF-14-100_revC_frame_drawing.pdf) · PDF, 308 KB

```
--- page 1 of 2 ---
Yellowhouse Veterinary Products, Lubbock, TX
Frame, tracheal, 14 mm, flat pattern (build A)
Drawn  M. Snyder   2025-01-28
Checked  A. Pruitt   2025-02-03
TF-14-100
Scale as noted, mm
Rev C
Sheet 1 of 2
Flat pattern as cut, seen from outside, before etch. Pattern closes on itself at the two seam lines (blue).
Detail A: crowns and bridge, as cut
Section B-B: strut, as cut
NOTES
1. Tube NT-3200-240: 3.20 OD x 0.240 wall, nitinol.
2. Crowns per ring 12. Rings 11. Bridges 4 per gap, stepped
    one crown per gap.
3. Strut length L = 4.00, crown centre to crown centre. It stays
    the same from tube to set frame; only the angle changes.
4. Bridge after etch 0.50, crown edge to crown edge.
5. Station 2, set Q-14. Etch and electropolish 10 min.
6. Shape set to 14.0 OD in steps.
7. Finished strut width at OD 0.200 ± 0.010.
8. Ends plain. Markers crimped on bridge, see TF-14-120.
55.85 as cut
10.053
(π × 3.200)
strut width 0.240 at OD
slot 0.179
bridge 0.22 wide, 0.46 long
crown centreline radius 0.209
0.240
0.204
0.240
wall

--- page 2 of 2 ---
A
B
C
Strut width at OD
0.240 / 0.200
0.275 / 0.235
0.240 / 0.200
Strut length L
4.00
4.00
5.50
Crowns per ring
12
12
12
Rings
11
11
8
Bridge, finished
0.50
0.50
0.50
Length as cut
55.8
56.2
52.5
Length at 12.0 OD
52.5
52.9
50.8
Status
released
trial only
trial only
Yellowhouse Veterinary Products, Lubbock, TX
Frame, tracheal, 14 mm, set shape and trial builds
Drawn  M. Snyder   2025-01-28
Checked  A. Pruitt   2025-02-03
TF-14-100
Scale as noted, mm
Rev C
Sheet 2 of 2
Two rings at set diameter, 14.0 OD, flattened. Finished sizes.
Builds on this tube (as cut / finished)
REVISIONS
A  2024-10-14  First issue
B  2024-12-02  Bridge count 3 to 4
C  2025-02-03  Released for TF-14. Etch 10 min, was 8
—   2025-12-15  Table of trial builds added, no change to part (A. Pruitt)
4.20
0.50
3.665
π × 14.0 / 12
```

## TF-14\_bench\_results.xlsx

[Open the file](inputs/TF-14_bench_results.xlsx) · Excel workbook, 19 KB

**Sheet: Read me**

| TF-14 tracheal frame - bench results, builds A / B / C |   |
|---|---|
| Test Lab, Lubbock - M. Ward |   |
| Job TL-25-0388, closed 2026-02-19 |   |
| Radial force | Iris tester RF-2, water bath 37 C. Frame released at 14.0 mm, closed to 9.0 mm, opened again. Force is total radial force divided by frame length at the reading. |
|   | CLOSING = diameter going down. OPENING = diameter going back up. 1 mm/min. |
| Cough cycling | Pulsed sleeve rig CR-1, 12.0 mm to 9.6 mm and back, 25 Hz, 37 C saline. Stopped at 10,000,000 cycles or first strut fracture (borescope every 100k up to 1M, then every 250k). |
| Metrology | After shape setting, etch and electropolish. Widths on potted cross-sections, mid-strut. Mean of 10 struts per frame. |
| Build A = released TF-14 (drawing TF-14-100 rev C). B and C were trial variants on the same tube lot. All three cut on the fibre cell. |   |

**Sheet: Radial force raw**

| Build | Frame S/N | Direction | Diameter mm | Force N/cm | Bath C |
|---|---|---|---|---|---|
| A | 14A-112 | CLOSING | 14 | 0.01 | 37 |
| A | 14A-112 | CLOSING | 13.5 | 1.28 | 37 |
| A | 14A-112 | CLOSING | 13 | 2.52 | 36.8 |
| A | 14A-112 | CLOSING | 12.5 | 3.79 | 37 |
| A | 14A-112 | CLOSING | 12 | 5.04 | 37.3 |
| A | 14A-112 | CLOSING | 11.5 | 6.25 | 37 |
| A | 14A-112 | CLOSING | 11 | 7.48 | 36.8 |
| A | 14A-112 | CLOSING | 10.5 | 8.68 | 37 |
| A | 14A-112 | CLOSING | 10 | 9.88 | 37.1 |
| A | 14A-112 | CLOSING | 9.5 | 11.07 | 37 |
| A | 14A-112 | CLOSING | 9 | 12.23 | 37.3 |
| A | 14A-112 | OPENING | 9.5 | 5.77 | 36.9 |
| A | 14A-112 | OPENING | 10 | 5.18 | 36.8 |
| A | 14A-112 | OPENING | 10.5 | 4.55 | 37.2 |
| A | 14A-112 | OPENING | 11 | 3.93 | 36.9 |
| A | 14A-112 | OPENING | 11.5 | 3.3 | 36.9 |
| A | 14A-112 | OPENING | 12 | 2.67 | 36.9 |
| A | 14A-112 | OPENING | 12.5 | 2.02 | 37.1 |
| A | 14A-112 | OPENING | 13 | 1.35 | 37.1 |
| A | 14A-112 | OPENING | 13.5 | 0.67 | 37 |
| A | 14A-112 | OPENING | 14 | 0.01 | 36.9 |
| A | 14A-116 | CLOSING | 14 | 0 | 36.8 |
| A | 14A-116 | CLOSING | 13.5 | 1.29 | 37 |
| A | 14A-116 | CLOSING | 13 | 2.55 | 37.1 |
| A | 14A-116 | CLOSING | 12.5 | 3.81 | 36.9 |
| A | 14A-116 | CLOSING | 12 | 5.04 | 37 |
| A | 14A-116 | CLOSING | 11.5 | 6.29 | 37.1 |
| A | 14A-116 | CLOSING | 11 | 7.48 | 37 |
| A | 14A-116 | CLOSING | 10.5 | 8.68 | 37 |
| A | 14A-116 | CLOSING | 10 | 9.87 | 36.9 |
| A | 14A-116 | CLOSING | 9.5 | 11.09 | 36.8 |
| A | 14A-116 | CLOSING | 9 | 12.26 | 36.9 |
| A | 14A-116 | OPENING | 9.5 | 5.77 | 36.8 |
| A | 14A-116 | OPENING | 10 | 5.18 | 37.2 |
| A | 14A-116 | OPENING | 10.5 | 4.55 | 37.2 |
| A | 14A-116 | OPENING | 11 | 3.98 | 37.1 |
| A | 14A-116 | OPENING | 11.5 | 3.34 | 37 |
| A | 14A-116 | OPENING | 12 | 2.68 | 37.3 |
| A | 14A-116 | OPENING | 12.5 | 2.02 | 36.9 |
| A | 14A-116 | OPENING | 13 | 1.36 | 36.9 |
| A | 14A-116 | OPENING | 13.5 | 0.71 | 37 |
| A | 14A-116 | OPENING | 14 | 0.03 | 36.9 |
| A | 14A-119 | CLOSING | 14 | 0 | 36.9 |
| A | 14A-119 | CLOSING | 13.5 | 1.28 | 36.8 |
| A | 14A-119 | CLOSING | 13 | 2.51 | 37.1 |
| A | 14A-119 | CLOSING | 12.5 | 3.72 | 36.9 |
| A | 14A-119 | CLOSING | 12 | 4.94 | 37.2 |
| A | 14A-119 | CLOSING | 11.5 | 6.14 | 36.9 |
| A | 14A-119 | CLOSING | 11 | 7.34 | 37.2 |
| A | 14A-119 | CLOSING | 10.5 | 8.51 | 36.9 |
| A | 14A-119 | CLOSING | 10 | 9.7 | 36.8 |
| A | 14A-119 | CLOSING | 9.5 | 10.86 | 37 |
| A | 14A-119 | CLOSING | 9 | 12.02 | 36.9 |
| A | 14A-119 | OPENING | 9.5 | 5.67 | 37.1 |
| A | 14A-119 | OPENING | 10 | 5.08 | 36.8 |
| A | 14A-119 | OPENING | 10.5 | 4.49 | 36.9 |
| A | 14A-119 | OPENING | 11 | 3.87 | 37 |
| A | 14A-119 | OPENING | 11.5 | 3.27 | 36.8 |
| A | 14A-119 | OPENING | 12 | 2.63 | 36.8 |

… (319 more rows in the original file)

**Sheet: Cough cycling**

| Build | Frame S/N | Cycles at stop | Outcome | Where |
|---|---|---|---|---|
| A | 14A-140 | 600000 | fracture | crown, ring 5 |
| A | 14A-141 | 500000 | fracture | crown, ring 2 |
| A | 14A-142 | 1250000 | fracture | crown, ring 11 |
| A | 14A-143 | 900000 | fracture | crown, ring 2 |
| A | 14A-144 | 1750000 | fracture | crown, ring 11 |
| A | 14A-145 | 700000 | fracture | crown, ring 2 |
| A | 14A-146 | 400000 | fracture | crown, ring 11 |
| A | 14A-147 | 1000000 | fracture | crown, ring 2 |
| B | 14B-230 | 300000 | fracture | crown, ring 11 |
| B | 14B-231 | 200000 | fracture | crown, ring 1 |
| B | 14B-232 | 500000 | fracture | crown, ring 6 |
| B | 14B-233 | 400000 | fracture | crown, ring 5 |
| B | 14B-234 | 300000 | fracture | crown, ring 1 |
| B | 14B-235 | 600000 | fracture | crown, ring 5 |
| B | 14B-236 | 200000 | fracture | crown, ring 11 |
| B | 14B-237 | 400000 | fracture | crown, ring 11 |
| C | 14C-330 | 10000000 | run-out |   |
| C | 14C-331 | 10000000 | run-out |   |
| C | 14C-332 | 10000000 | run-out |   |
| C | 14C-333 | 10000000 | run-out |   |
| C | 14C-334 | 10000000 | run-out |   |
| C | 14C-335 | 10000000 | run-out |   |
| C | 14C-336 | 10000000 | run-out |   |
| C | 14C-337 | 10000000 | run-out |   |
| C | 14C-338 | 10000000 | run-out |   |
| C | 14C-339 | 10000000 | run-out |   |
| C | 14C-340 | 10000000 | run-out |   |
| C | 14C-341 | 10000000 | run-out |   |

**Sheet: Metrology**

| Build | Frame S/N | Finished OD (set) mm | Finished wall mm | Strut width at OD mm | Strut width at ID mm | Strut length L mm | Frame length at 12.0 mm | Crowns per ring | Rings |
|---|---|---|---|---|---|---|---|---|---|
| A | 14A-112 | 13.95 | 0.209 | 0.2 | 0.181 | 4 | 52.5 | 12 | 11 |
| A | 14A-115 | 13.92 | 0.209 | 0.2 | 0.181 | 4 | 52.6 | 12 | 11 |
| A | 14A-118 | 14.01 | 0.209 | 0.199 | 0.181 | 4.01 | 52.3 | 12 | 11 |
| A | 14A-121 | 13.94 | 0.21 | 0.2 | 0.184 | 4 | 52.6 | 12 | 11 |
| A | 14A-124 | 13.93 | 0.209 | 0.199 | 0.183 | 4 | 52.5 | 12 | 11 |
| B | 14B-203 | 14.15 | 0.209 | 0.233 | 0.211 | 4.01 | 52.8 | 12 | 11 |
| B | 14B-206 | 13.87 | 0.21 | 0.238 | 0.21 | 4 | 52.8 | 12 | 11 |
| B | 14B-209 | 13.99 | 0.207 | 0.236 | 0.211 | 3.99 | 53 | 12 | 11 |
| B | 14B-212 | 14.07 | 0.208 | 0.236 | 0.213 | 3.99 | 53 | 12 | 11 |
| B | 14B-215 | 14.04 | 0.21 | 0.235 | 0.211 | 4 | 53 | 12 | 11 |
| C | 14C-307 | 13.99 | 0.21 | 0.198 | 0.182 | 5.51 | 50.6 | 12 | 8 |
| C | 14C-310 | 13.97 | 0.208 | 0.2 | 0.181 | 5.5 | 50.8 | 12 | 8 |
| C | 14C-313 | 14.15 | 0.207 | 0.2 | 0.183 | 5.5 | 50.9 | 12 | 8 |
| C | 14C-316 | 13.9 | 0.209 | 0.199 | 0.184 | 5.5 | 50.9 | 12 | 8 |
| C | 14C-319 | 14.11 | 0.209 | 0.2 | 0.183 | 5.5 | 50.6 | 12 | 8 |

## YV-DS\_delivery\_and\_marker\_parts.pdf

[Open the file](inputs/YV-DS_delivery_and_marker_parts.pdf) · PDF, 3 KB

```
Yellowhouse Veterinary Products, Lubbock, TX
PDS-31 rev D
Page 1
Delivery sheaths and markers: dimensions
Controlled by A. Pruitt, Quality. 2025-11-06. For design use.
YV-DS delivery sheaths
Part
Size
Outside diameter,
mm
Bore, mm,
minimum
Usable length,
mm
Status
YV-DS-08
8 Fr
2.67
2.17
600
stock
YV-DS-09
9 Fr
3.00
2.50
600
stock
YV-DS-10
10 Fr
3.33
2.85
600
stock
YV-DS-11
11 Fr
3.67
3.17
600
stock
YV-DS-12
12 Fr
4.00
3.48
450
discontinued, 22
left
Bore is measured over the PTFE liner and is the space the packed frame sits in. All sizes use the YV-DP
inner pusher, 1.20 mm outside diameter. The YV-AD airway adapter seals on any sheath from 2.5 to 4.0
mm.
TM-080 tantalum marker
Feature
Value
Body diameter
0.800 +0.000 / -0.010 mm
Height before setting
0.28 mm
Finished hole it presses into
0.81 to 0.84 mm
Finished metal left around the hole
0.15 mm or more
Fitting
Pressed and coined after electropolish
Pack
100, stock
The coined marker must not stand proud of the strut wall by more than 0.02 mm on either face.
```

## email\_carlson\_2026-04-09.eml

[Open the file](inputs/email_carlson_2026-04-09.eml) · email, 2 KB

```
From: Isabella Carlson <isabella.carlson@yellowhousevet.com>
To: Heather Goldberg <heather.goldberg@yellowhousevet.com>
Cc: Abebe Carr <abebe.carr@yellowhousevet.com>
Date: Thu, 09 Apr 2026 17:48:12 -0500
Subject: Re: TF-16, a few clinical questions

Hi Heather,

Happy to answer these. In your order:

1. Who gets one. Labradors, goldens, a few big mixed breeds, 28 to 45 kg.
A 14 mm airway is typical. We place through the endotracheal tube with
the scope alongside. In dogs this size that is an 8.5 to 10 mm tube
(inside diameter), and the scope is 2.8 mm.

2. Sheath. I asked for 9 Fr because that is what TF-14 uses and what
every clinic already has in the drawer. The dilators and the adapter
come in the same pack. It would be nice not to have to teach anyone
a new kit.

3. What worries me. A broken strut. Of the fourteen, five dogs needed a
second frame put inside the first, and two did not make it. Getting a
broken one out is close to impossible once it has grown in. With a soft
frame the dog comes back noisy and we can usually manage it, though
CW-118 does say that under about 5.8 N/cm the big airways fold at the
thoracic inlet, and I would not want to place one that does that.

4. Length. Please don't give me a frame that jumps. With the old woven
ones I was guessing where the far end would land.

5. Markers. Four each end. I look for them on the C-arm, not the frame.

I have two dogs whose owners are waiting for June. I'm in surgery most of
next week, so a short message is the best way to get me.

Isabella

Isabella Carlson, DVM, DACVS
Clinical Lead, Airway and Vascular
Yellowhouse Veterinary Products


On Wed, 08 Apr 2026 at 09:15, Heather Goldberg wrote:
> Isabella, before I lock the inputs for TF-16: who are the typical
> patients, why 9 Fr, what outcome worries you most, how fussy are you on
> length, and how many markers? Thank you!!
> Heather
```

## etch\_electropolish\_log.csv

[Open the file](inputs/etch_electropolish_log.csv) · CSV table, 2 KB

| lot | date | alloy | tube\_mm | minutes | bath\_C | strut\_w\_OD\_before\_mm | strut\_w\_OD\_after\_mm | strut\_w\_ID\_before\_mm | strut\_w\_ID\_after\_mm | wall\_before\_mm | wall\_after\_mm | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EP-4415 | 2025-10-10 | NiTi | 3.20 x 0.240 | 10 | 20.8 | 0.275 | 0.236 | 0.234 | 0.212 | 0.240 | 0.209 |   |
| EP-4421 | 2025-10-14 | NiTi | 3.20 x 0.240 | 10 | 21.1 | 0.240 | 0.200 | 0.204 | 0.182 | 0.240 | 0.209 | TF-14 field lot |
| EP-4424 | 2025-10-20 | NiTi | 3.20 x 0.240 | 10 | 21.5 | 0.275 | 0.235 | 0.234 | 0.212 | 0.240 | 0.209 |   |
| EP-4429 | 2025-10-28 | NiTi | 3.50 x 0.320 | 12 | 21.0 | 0.240 | 0.193 | 0.196 | 0.170 | 0.320 | 0.283 |   |
| EP-4434 | 2025-11-05 | NiTi | 3.20 x 0.240 | 10 | 20.9 | 0.260 | 0.220 | 0.221 | 0.199 | 0.240 | 0.209 |   |
| EP-4435 | 2025-11-05 | 304V | 3.00 x 0.200 | 6 | 48.2 | 0.210 | 0.196 | 0.182 | 0.171 | 0.200 | 0.189 | steel bath, not NiTi |
| EP-4437 | 2025-11-10 | NiTi | 3.50 x 0.320 | 14 | 21.3 | 0.240 | 0.184 | 0.196 | 0.166 | 0.320 | 0.277 |   |
| EP-4442 | 2025-11-13 | NiTi | 3.50 x 0.320 | 10 | 21.1 | 0.300 | 0.260 | 0.245 | 0.223 | 0.320 | 0.289 |   |
| EP-4447 | 2025-11-18 | NiTi | 3.50 x 0.320 | 20 | 20.8 | 0.275 | 0.197 | 0.225 | 0.180 | 0.320 | 0.259 |   |
| EP-4453 | 2025-11-25 | NiTi | 3.50 x 0.320 | 16 | 20.6 | 0.240 | 0.176 | 0.196 | 0.161 | 0.320 | 0.270 |   |
| EP-4458 | 2025-12-03 | NiTi | 3.20 x 0.240 | 10 | 20.9 | 0.275 | 0.235 | 0.234 | 0.212 | 0.240 | 0.209 | operator trainee, HO checked |
| EP-4460 | 2025-12-08 | NiTi | 3.20 x 0.240 | 10 | 21.3 | 0.275 | 0.234 | 0.234 | 0.212 | 0.240 | 0.209 |   |
| EP-4465 | 2025-12-15 | NiTi | 3.20 x 0.240 | 10 | 20.9 | 0.240 | 0.199 | 0.204 | 0.181 | 0.240 | 0.208 |   |
| EP-4471 | 2025-12-18 | NiTi | 3.20 x 0.240 | 10 | 21.1 | 0.260 | 0.220 | 0.221 | 0.200 | 0.240 | 0.209 |   |
| EP-4472 | 2025-12-18 | NiTi | 3.20 x 0.240 | 10 | 27.9 | 0.240 | 0.188 | 0.204 | 0.175 | 0.240 | 0.199 | bath over temperature, lot scrapped |
| EP-4476 | 2025-12-23 | NiTi | 3.20 x 0.240 | 10 | 21.6 | 0.240 | 0.200 | 0.204 | 0.182 | 0.240 | 0.209 |   |
| EP-4480 | 2025-12-30 | NiTi | 3.20 x 0.240 | 12 | 21.1 | 0.240 | 0.193 | 0.204 | 0.178 | 0.240 | 0.203 |   |
| EP-4482 | 2026-01-06 | NiTi | 3.50 x 0.320 | 18 | 20.8 | 0.275 | 0.205 | 0.225 | 0.185 | 0.320 | 0.265 |   |
| EP-4485 | 2026-01-12 | NiTi | 3.20 x 0.240 | 8 | 21.3 | 0.275 | 0.242 | 0.234 | 0.216 | 0.240 | 0.215 |   |
| EP-4488 | 2026-01-19 | NiTi | 3.50 x 0.320 | 10 | 21.1 | 0.260 | 0.220 | 0.212 | 0.191 | 0.320 | 0.290 |   |
| EP-4494 | 2026-01-26 | NiTi | 3.20 x 0.240 | 18 | 20.7 | 0.300 | 0.230 | 0.255 | 0.216 | 0.240 | 0.186 |   |
| EP-4500 | 2026-01-30 | NiTi | 3.20 x 0.240 | 10 | 21.0 | 0.275 | 0.235 | 0.234 | 0.211 | 0.240 | 0.209 |   |
| EP-4506 | 2026-02-04 | NiTi | 3.20 x 0.240 | 15 | 21.1 | 0.240 | 0.181 | 0.204 | 0.171 | 0.240 | 0.194 |   |
| EP-4511 | 2026-02-09 | NiTi | 3.20 x 0.240 | 10 | 21.5 | 0.260 | 0.221 | 0.221 | 0.199 | 0.240 | 0.210 |   |

## laser\_cell\_qualified\_sets.xlsx

[Open the file](inputs/laser_cell_qualified_sets.xlsx) · Excel workbook, 7 KB

**Sheet: NiTi qualified sets**

| Laser cell - qualified parameter sets, NiTi tube. Widths and recast from potted sections, n = 10 each. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Station 2: 1070 nm pulsed fibre, 200 W avg max.  Station 5: 1030 nm femtosecond, 20 W avg max.  Both wet-cut, water through the bore. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Set | Station | Wall mm | Assist gas | Pulse energy | Rep rate kHz | Pulse width | Effective cut speed mm/s | Kerf at OD mm | Kerf at ID mm | Recast, OD edge mm | Recast, ID edge mm | Oxide on cut wall | Section notes | Last run |
| Q-14 | 2 fibre | 0.24 | Ar 12 bar | 38 mJ | 1.2 | 20 us | 7.5 | 0.04 | 0.034 | 0.006 | 0.014 | none visible | TF-14 production set | 2026-02-11 |
| Q-17 | 2 fibre | 0.24 | O2 6 bar | 26 mJ | 1.8 | 20 us | 11 | 0.04 | 0.035 | 0.004 | 0.009 | blue-gold, full wall | 3 of 10 sections cracked in the oxide skin | 2025-10-02 |
| Q-31 | 2 fibre | 0.32 | Ar 14 bar | 52 mJ | 1 | 20 us | 5.2 | 0.042 | 0.036 | 0.008 | 0.019 | none visible |   | 2026-01-22 |
| Q-32 | 2 fibre | 0.32 | O2 7 bar | 34 mJ | 1.5 | 20 us | 8.4 | 0.0415 | 0.036 | 0.005 | 0.01 | blue-gold, full wall | Least dross of the set. 4 of 10 sections cracked in the oxide skin | 2026-01-22 |
| Q-33 | 2 fibre | 0.32 | N2 14 bar | 50 mJ | 1 | 20 us | 5.6 | 0.042 | 0.036 | 0.007 | 0.017 | gold, lower third | Hard skin, HV 0.05 about twice parent | 2026-01-23 |
| F-08 | 5 femto | 0.24 | Ar 4 bar | 30 uJ | 250 | 350 fs | 2.3 | 0.025 | 0.022 | &lt;0.001 | 0.002 | none visible |   | 2025-11-18 |
| F-21 | 5 femto | 0.32 | Ar 5 bar | 55 uJ | 300 | 350 fs | 2.2 | 0.03 | 0.024 | 0.002 | 0.008 | none visible | Heat tint at tight crowns on 1 of 10 | 2026-02-04 |
| F-22 | 5 femto | 0.32 | Ar 5 bar | 40 uJ | 250 | 350 fs | 1.5 | 0.026 | 0.022 | &lt;0.001 | 0.002 | none visible |   | 2026-02-04 |
| F-25 | 5 femto | 0.5 | Ar 6 bar | 65 uJ | 250 | 350 fs | 0.6 | 0.033 | 0.024 | 0.001 | 0.004 | none visible |   | 2025-08-29 |
| Effective speed already includes repeat passes. Station 5: allow 6 min per part for load, focus find and drop-out check. Station 2: allow 4 min. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| M. Snyder, updated 2026-02-12 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Steel and CoCr**

| Set | Station | Alloy | Wall mm | Assist gas | Effective cut speed mm/s | Kerf at OD mm | Last run |
|---|---|---|---|---|---|---|---|
| S-03 | 2 fibre | 304V | 0.2 | O2 8 bar | 14 | 0.032 | 2026-03-03 |
| S-04 | 2 fibre | 304V | 0.35 | O2 8 bar | 9 | 0.036 | 2026-03-03 |
| S-11 | 2 fibre | 17-4 | 0.6 | N2 16 bar | 4.1 | 0.048 | 2025-12-09 |
| C-02 | 2 fibre | L605 | 0.12 | O2 6 bar | 12 | 0.026 | 2025-09-15 |

## station5\_schedule.csv

[Open the file](inputs/station5_schedule.csv) · CSV table, 1 KB

| week\_of | shift\_hours | booked\_hours | booked\_for | open\_hours |
|---|---|---|---|---|
| 2026-04-20 | 40 | 40 | dental burs, hypotube | 0 |
| 2026-04-27 | 40 | 34 | dental burs, hypotube | 6 |
| 2026-05-04 | 40 | 27 | hypotube | 13 |
| 2026-05-11 | 40 | 25 | hypotube, catheter skive | 15 |
| 2026-05-18 | 40 | 28 | hypotube, catheter skive | 12 |
| 2026-05-25 | 40 | 30 | catheter skive | 10 |
| 2026-06-01 | 40 | 31 | catheter skive, PM Thu | 9 |
| 2026-06-08 | 40 | 24 | hypotube | 16 |
| 2026-06-15 | 40 | 22 | hypotube | 18 |
| 2026-06-22 | 40 | 22 | hypotube | 18 |
| 2026-06-29 | 40 | 20 | hypotube | 20 |
| 2026-07-06 | 40 | 20 | hypotube | 20 |
| 2026-07-13 | 32 | 22 | hypotube, short week | 10 |
| 2026-07-20 | 40 | 20 | hypotube | 20 |
| 2026-07-27 | 40 | 20 | hypotube | 20 |
| 2026-08-03 | 40 | 20 | hypotube | 20 |

## tube\_stock\_2026-04-10.xlsx

[Open the file](inputs/tube_stock_2026-04-10.xlsx) · Excel workbook, 6 KB

**Sheet: Tube**

| Tube stock and open quotes, implant cage - count of 2026-04-10 (H. Cox) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Item | Mill lot | Alloy | OD mm | Wall mm | OD tol +/- | Wall tol +/- | Af after standard shape set, C | Length on hand m | Location | Lead time | Cost USD/m | Remarks |
| NT-2500-200 | K7204 | NiTi | 2.5 | 0.2 | 0.013 | 0.008 | 15 | 4.2 | Cage B2 | in stock | 118 |   |
| NT-3200-240 | K7650 | NiTi | 3.2 | 0.24 | 0.015 | 0.01 | 14 | 21.6 | Cage B3 | in stock | 131 | TF-14 |
| NT-3200-240 | K7811 | NiTi | 3.2 | 0.24 | 0.015 | 0.01 | 13 | 16.8 | Cage B3 | in stock | 131 | TF-14, received 2026-03-19 |
| NT-3500-320 | K8102 | NiTi | 3.5 | 0.32 | 0.015 | 0.01 | 44 | 9.5 | Cage B5 | in stock | 149 | Actuator job, thermal grade |
| NT-3500-320 | K7719 | NiTi | 3.5 | 0.32 | 0.015 | 0.01 | 16 | 11.4 | Cage B4 | in stock | 152 | Left from urethral frame, project closed 2025. Mill quotes 12 weeks for more |
| NT-3500-360 | - | NiTi | 3.5 | 0.36 | 0.015 | 0.012 | 15 | 0 | - | 18 weeks ARO | 188 | Mill quote 26-0417, 30 m minimum |
| NT-4000-240 | K7533 | NiTi | 4 | 0.24 | 0.018 | 0.01 | 17 | 6.3 | Cage B4 | in stock | 144 |   |
| NT-5000-300 | K7402 | NiTi | 5 | 0.3 | 0.02 | 0.012 | 18 | 3.1 | Cage B6 | in stock | 171 | One end kinked, 0.4 m unusable |
| SS-3000-200 | 88213-2 | 304V | 3 | 0.2 | 0.013 | 0.01 |   | 44 | Cage A1 | in stock | 22 |   |
| SS-4000-350 | 88407-1 | 304V | 4 | 0.35 | 0.015 | 0.012 |   | 31.5 | Cage A1 | in stock | 27 |   |
| PH-6000-600 | 51190 | 17-4 | 6 | 0.6 | 0.02 | 0.015 |   | 12 | Cage A4 | in stock | 41 | Condition A |
| CC-1800-120 | C3305 | L605 | 1.8 | 0.12 | 0.008 | 0.006 |   | 7.7 | Cage A6 | in stock | 205 |   |
| NiTi to ASTM F2063, certs on file. Sticks are 3.0 m or shorter. Last 90 mm of each stick stays in the collet. |   |   |   |   |   |   |   |   |   |   |   |   |
