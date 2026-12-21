# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## L4-AOI\_arrangement.dxf

[Open the file](output/L4-AOI_arrangement.dxf) · CAD drawing (DXF), 161 KB

```
Drawing with 449 objects on the layers 0, Defpoints, ROLLS, WEB, STRUCTURE, AREA_CLASS, DIM, TEXT, CENTRE, BORDER, CAMERA, LIGHT, FIELD, KEEPOUT, INDICATIVE, ENCODER
Text in the drawing:
VIEW A - MACHINE DIRECTION AT THE STATION
From operator side. Scale 1:5. Web runs left to right.
NIP GUARD
THREADING TRAY
EXHAUST DUCT
25 below duct: nothing above this line
cables
Beam zone
(suggested)
mount
ENC-5000 on R14
operator-side stub
R14 dia 150 chrome
17 %%p1
light body to roll
TL-M-625, 1600 active
56 x 95 body, light faces up
CV-16K5-TDI200, 90 x 90
seven off
AL-80/4-LS at f/5.6
m = 0.376
Web, resist side up. PET side on R14.
S2
VIEW B - ACROSS THE WEB AT THE STATION, LOOKING DOWNSTREAM
Scale 1:5
DRIVE SIDE FRAME
OPERATOR SIDE FRAME
DUCT
TRAY
TL-M-625, lit face up
C1
C2
C3
C4
C5
C6
C7
Eight equal spaces of 215 between frame faces. Set each camera from the line centreline, %%p0.15, not from its neighbour.
15
15 each end
LOCATION - WHERE THE STATION SITS ON LINE 4
Scale 1:20. Line as L4-2217 rev D.
DRYER 6
EXHAUST DUCT
TRAY
WALKWAY
CLASS I DIV 2
ORDINARY
R13
R14
N1
S3
STATION
DETAIL C - DRIVE-SIDE EDGE
Enlarged: prints 4:1. Dimensions true.
coated edge wanders 5 each way
not seen, web centred
least trim sold (layout C2)
C1 field starts here, 753.9 from line centreline
DETAIL D - OVERLAP C1 / C2
Enlarged: prints 4:1. Typical of six.
least 2.1 with all errors at their limit
C1 field ends
C2 field starts
CAMERA POSITIONS
Camera
From line CL
From drive frame
Field from
Field to
C1
-645
215
-753.9
-536.1
C2
-430
430
-538.9
-321.1
C3
-215
645
-323.9
-106.1
C4
0
860
-108.9
+108.9
C5
+215
1075
+106.1
+323.9
C6
+430
1290
+321.1
+538.9
C7
+645
1505
+536.1
+753.9
Plus = toward operator side. Field is measured from the line centreline.
SET AND LOCK
What
Set to
Tolerance
How to check
Station axis to R14 axis
120
%%p1
From the roll itself. Light body never nearer than 15.
Light exit face to web
50
%%p1
Line stopped, web at tension, both ends
Light, centred across
15 each end
%%p5
To frame faces
Light and cameras, lean along web
square to web
%%p1 deg
Signal drops if the two disagree by over 2.5 deg
Cameras, across web
table
%%p0.15
From line centreline
Cameras, along web
one line
%%p1
Ruled target across all seven
Camera yaw
square to travel
%%p1 mrad
0.08 over the sensor. Ruled target.
Field of each camera (m = 0.376)
217.9
217.7 to 218.1
Tube spacers, 0.05 steps. Then lock.
Camera height
399.8 to start
focus %%p0.03
Best at resist surface, same at both ends of field
Aperture
f/5.6 engraved
locked

NOTES
1
All dimensions mm. Line as L4-2217 rev D (survey tolerance %%p2). Model space 1:1.
2
Heights are from the resist surface of HR-7140 at tension, line stopped.
3
Light is fixed to the side frames, not to the tray. Keep 285 below it open for

threading.
4
Nothing within 15 of a roll or 25 of the duct. Nothing hung from the duct.
5
Everything stands downstream of the Div 2 boundary.
6
Mount travel needed: height %%p10, across %%p5, along %%p5, yaw %%p1 deg, tilts %%p2

deg.
7
Beam bolts to the frames. It must not move the cameras more than 0.02 with the line

running.
8
Light goes off by relay: guard open, web below 55 m/min, or speed signal lost.
9
Dashed outlines are indicative: lens, cables, mount, beam. Get the lens outline from

Aldbrook before cutting metal. Encoder is shown for position only.
10
Encoder: 20 bore on the dia 20 x 45 stub, with a torque arm to the frame.
11
Guard over the light as on Line 2. Not shown.
HONEOYE IMAGING FILMS, INC.   ROCHESTER NY
LINE 4 WEB INSPECTION STATION, ARRANGEMENT
PROJECT FY26-L4-031    ISSUE A    JULY 2026
DWG NO.                         (to be issued)
DRAWN                           CHK
SCALE 1:5 ON A1, 1:10 ON A3, OR AS SHOWN
```

## L4-AOI\_arrangement.pdf

[Open the file](output/L4-AOI_arrangement.pdf) · PDF, 722 KB

1 drawn or scanned page (722 KB).

## L4-AOI\_design\_note.docx

[Open the file](output/L4-AOI_design_note.docx) · Word document, 105 KB

**To:** Jerry Freeman, Quality **Copy:** Joseph Myers, Purchasing; Gerald Estrada **From:** \_\_\_\_\_\_\_\_\_\_  
**Project:** FY26-L4-031 **Issue:** A, July 2026, for the capital meeting of 20 July **Against:** L4-AOI-REQ rev C

The station will find 40 µm gels and particles, and 0.5 mm streaks, at every production speed, without marking any product Line 4 is planned to run. It costs **\$331,391** with contingency and a spare camera, against the approved \$335,000. Two of your requirements cannot be met as written: full coated width (R-02) and ±0.75 mm depth of field (R-08). The detection limit stays at 40 µm, but it is met with almost nothing to spare, and it rests on a web height that has been worked out, not measured. Gerald can check that before orders go out on 21 July.

#### What you need to agree

| **No.** | **You asked for**                                   | **You get**                     | **Why, and what is proposed**                                                                                                                                                                                                                                                                                                                                                                 |
|---------|-----------------------------------------------------|---------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R-02    | 1,520 mm, the full coated width                     | 1,508 mm                        | The outer 6 mm of coating at each edge is not seen, or 11 mm on one side when the web is 5 mm off centre. All of it goes to trim: **every sold roll in the H2 slit plan is fully inspected**. In return, no layout may trim less than 12 mm a side. Layout A4 (7 mm) must stay withdrawn. An eighth camera would see the full width but takes the total to \$358,617, which is \$23,617 over. |
| R-08    | ±0.75 mm depth of field                             | ±0.31 mm                        | ±0.75 mm was set for 120 µm defects on Line 2. No quoted lens holds 40 µm detail over that depth; the best would give half the sharpness R-04 asks for. Proposed instead: R-04 must hold at every height the web reaches at the station, which is ±0.26 mm plus 0.05 mm for setting up.                                                                                                       |
| R-05    | Streaks: contrast-to-noise of 6, using the R-04 MTF | 8.6 on HR-8840, 20.6 on HR-7140 | R-04 describes 20 µm detail, and a streak is 25 times wider. These figures use the sharpness at streak width. Read word for word, HR-8840 streaks would score 2.7 and fail. Please confirm the reading.                                                                                                                                                                                       |
| R-11    | 10-bit data, preferred                              | 8-bit                           | The camera gives 10-bit only up to 127 m/min. One that does it at full speed takes the total to about \$449,000.                                                                                                                                                                                                                                                                              |

#### What we are putting in

[TABLE]

#### The light must go off when the web stops

HR-8840 starts in week 36. If it stops under the light at its normal level, the light uses up the station’s whole allowance in **about 26 seconds**. All 100 stops in the Q2 log were longer than that, and the web was kept after 68 of them. So the light is hard-wired to go off when the web slows below 55 m/min, when the guard is opened, or when the speed signal is lost. Web made below 60 m/min is scrapped anyway, so no inspection is lost. The relay is in the parts list and must not be cut to save money. The older resists would stand more than seven hours.

#### Against your requirements

| **No.** | **Requirement**                | **Result**                                                                                       | **Met?**                |
|---------|--------------------------------|--------------------------------------------------------------------------------------------------|-------------------------|
| R-01    | Find gels, particles, streaks  | All three, with one light and one setting                                                        | Yes                     |
| R-02    | Full coated width              | 1,508 of 1,520 mm; all sold width                                                                | No, see above           |
| R-03    | 3 pixels across 40 µm          | 3.01, both directions                                                                            | Yes                     |
| R-04    | MTF 0.30 at 25 lp/mm           | 0.304 along the web and 0.366 across, with web height, focus and speed errors all at their worst | Yes, just               |
| R-05    | Contrast-to-noise of 6         | Gels 6.0, particles 25.8, both at that same worst; streaks 8.6 or better                         | Yes, see below          |
| R-06    | Must not expose the resist     | 0.03 % of the HR-8840 allowance in one pass, less on the others                                  | Yes, with the interlock |
| R-07    | 60 to 150 m/min                | To 157.5 m/min, which covers the 5 % trim the operators use. Nothing left above that             | Yes                     |
| R-08    | Depth of field ±0.75 mm        | ±0.31 mm                                                                                         | No, see above           |
| R-09    | Overlap 2 mm                   | 2.9 mm, 2.1 mm at worst                                                                          | Yes                     |
| R-10    | Signal 80 %, light 70 %        | 80 %; 65 % at most (HR-7140 at 157.5 m/min)                                                      | Yes                     |
| R-11    | 10-bit preferred               | 8-bit                                                                                            | No, see above           |
| R-12    | Optics untouched at changeover | Recipe light level only                                                                          | Yes                     |
| R-13    | Fits the line as drawn         | 47 mm to spare below the duct clearance; light 17 mm from R14 (15 needed)                        | Yes                     |
| R-14    | \$335,000                      | \$331,391; \$3,609 left                                                                          | Yes                     |

#### Cost

| **Item**                                        | **USD**     |
|-------------------------------------------------|-------------|
| Eight cameras and lenses (one set spare)        | 170,800     |
| Light and controller                            | 25,600      |
| Frame grabbers, hosts, encoder                  | 53,200      |
| Camera mounts and cables                        | 11,410      |
| Beam, enclosure with air purge, light interlock | 30,600      |
| Installation and commissioning                  | 24,000      |
| Contingency, 5 %                                | 15,781      |
| **Total**                                       | **331,391** |

#### Where it is tight

**Faint gels.** The 6.0 is for an average 40 µm gel with every error at its limit at once. The faintest of the five HR-7140 sample gels would score 5.7 in that case. With the web as surveyed and focus exact, the average gel scores 6.4. The R-04 figure uses a deliberately strict focus calculation; a fuller one gives 0.335 in place of 0.304.

**Web height.** The survey could not reach this close to R14, so the ±0.26 mm is carried down from the mid-span readings. It was also taken on HR-7140 only, at three speeds. The worst was 125 m/min, and it could be worse in between or on another product.

**What was not tried.** There were no HR-7150 or HR-7140T samples on the bench. HR-8840 was ten pieces, with streak contrast given only as 0.5 %.

#### Before orders go out on 21 July

- **Gerald:** repeat the height survey with a head 120 mm before R14, from 100 to 157.5 m/min in steps of 5, on each product that runs before then. Up to ±0.26 mm is a pass. Between 0.26 and 0.41 mm the station still meets R-04 on the fuller calculation, with less to spare. Above 0.41 mm it does not, and the order should wait.

- **Joseph:** the priced list is the sheet “Parts list” in the workbook. Only the camera quote shows an expiry date (30 September). Please ask Aldbrook for the lens outline and its distortion (we need 0.05 % or better). Please also confirm that the enclosure price includes the light guard and its switch, and that \$3,609 covers a splitter to take one encoder to seven frame grabbers. Neither is quoted separately.

- **Gerald:** do not cut the camera mounts until the lens outline is in. Every setting dimension and tolerance is on the drawing. The 120 mm is the one to hold: the light touches the roll clearance at 118 mm, and sharpness falls below R-04 past about 124 mm.

#### To set or check at commissioning

| **What**                                                                                                                                  | **Pass**                                                             |
|-------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------|
| Light off: web slowed below 55 m/min, guard opened, speed signal pulled. Do this first, before any HR-8840 is run. Dana Fowler to witness | Dark in under a second each time                                     |
| Camera field and focus, on the ruled target at web height, then lock                                                                      | Field 217.7 to 218.1 mm; focus within 0.03 mm, the same at both ends |
| Trigger ratio for each camera, on the ruled target (start at 39/22)                                                                       | One line per 13.3 µm pixel, within 0.03 %                            |
| Light level recipe for each product, then at 60, 100, 150 and 157.5 m/min                                                                 | Brightest pixel no higher than 80 %; light no higher than 70 %       |
| Flat-field, with no web in view or on clean moving web. Never on stopped web: a streak would be calibrated out                            | Even across all seven cameras                                        |
| Web height at the station, every product, 100 to 157.5 m/min                                                                              | ±0.26 mm                                                             |
| Known 40 µm gels and particles, and a 0.5 mm streak, on every product including HR-7150 and HR-8840                                       | Contrast-to-noise of 6 or better, at field centre and edge           |
| HR-8840 roll-end test after a deliberate stop in the station                                                                              | No shift in speed or line width                                      |

## L4-AOI\_design\_workbook.xlsx

[Open the file](output/L4-AOI_design_workbook.xlsx) · Excel workbook, 663 KB

**Sheet: Summary**

| Line 4 web inspection: design workbook |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Issue A, July 2026. Project FY26-L4-031. Requirements L4-AOI-REQ rev C. The figures in the third and fourth columns are live. |   |   |   |   |   |   |
| No. | Requirement | Design gives | Asked for | Unit | Result | Comment |
| R-01 | Find classes A, B and C | A, B, C | A, B, C |   | Met | In one light, at one setting. See R-05. |
| R-02 | Width inspected | 1507.87 | 1520 | mm | Not met | Every sold roll in the slit plan is covered with the web 5 mm off either way. 6 mm at each coated edge (11 mm at worst) is not seen and goes to trim. Jerry Freeman to agree. |
| R-03 | Pixels across 40 um | 3.008 | 3 |   | Met | Both directions. Magnification may not go below 0.375. |
| R-04 | System MTF at 25 lp/mm, worst of everything | 0.3039 | 0.3 |   | Met | Along the web, web at its limits and focus out by the full allowance. Little to spare on this strict calculation. |
|   | same, with diffraction in the focus term | 0.3345 | 0.3 |   |   | Cross-check, closer to what will be seen. |
| R-05 | CNR, class A, 40 um, one pixel | 6.0393 | 6 |   | Met | Same worst case, average gel. The faintest of the five sample gels comes to 5.7, the faintest HR-8840 gel to 5.96, in that worst case. |
|   | CNR, class B, 40 um, one pixel | 25.7675 | 6 |   | Met |   |
|   | CNR, class C, HR-7140 | 20.5667 | 6 |   | Met |   |
|   | CNR, class C, HR-8840 | 8.5695 | 6 |   | Met | With MTF taken at the size of a streak. Reading to be agreed: sheet CNR, section 3. |
| R-06 | HR-8840 allowance used, web running | 0.0003 | 1 |   | Met | Other products less. |
|   | Time a stopped HR-8840 web can stand the light | 26.3615 |   | s | Met with interlock | Light goes off by hard wiring below 55 m/min. |
| R-07 | Line rate at 157.5 m/min | 197.4 | 200 | kHz | Met | 150 m/min plus the 5 % operators use. Nothing left above that. |
| R-08 | Depth of field, +/- | 0.3131 | 0.75 | mm | Not met | Cannot be met with a 13 um pixel by any quoted lens. Replace by R-04 at the web heights surveyed. Jerry Freeman to agree. |
|   | web height to be covered at the station, +/- | 0.3051 | 0.3131 | mm | Met | What matters in place of R-08. |
| R-09 | Overlap, worst | 2.1646 | 2 | mm | Met | Nominal 2.9 mm. |
| R-10 | Brightest pixel, share of full well | 0.8 | 0.8 |   | Met |   |
|   | Light level, HR-7140, 157.5 m/min | 0.6547 | 0.7 |   | Met | The most any product needs. |
| R-11 | Image data, bits | 8 | 10 | bit | Not met | A preference. The camera does 10-bit to 127 m/min only. The faster camera is far over the figure. |
| R-12 | Optics touched at product change | none | none |   | Met | Recipe changes light gain only. |
| R-13 | Spare below the duct clearance line | 47.154 | 0 | mm | Met |   |
|   | Light body to R14 | 17 | 15 | mm | Met |   |
|   | Station past the Div 2 boundary | 1130 | 0 | mm | Met |   |
| R-14 | Total with contingency and one spare | 331390 | 335000 | USD | Met | Sheet Parts list |
| Sheets |   |   |   |   |   |   |
|   | Settings | what to enter for each product |   |   |   |   |
|   | Parts list | priced, with the effect of other choices on the total |   |   |   |   |
|   | Options | what was turned down |   |   |   |   |
|   | Layout to Encoder | the calculations |   |   |   |   |
|   | Assumptions | what was assumed and who can close it |   |   |   |   |
|   | Inputs | every source figure and design choice |   |   |   |   |
|   | Quotes to Stop log | source data, copied unchanged |   |   |   |   |

**Sheet: Settings**

| Settings by product |   |   |   |   |   |
|---|---|---|---|---|---|
| Nothing in the optics changes between products. Only the light level and the recipe name change. |   |   |   |   |   |
| Setting | HR-7140 | HR-7140T | HR-7150 | HR-8840 | Note |
| Fixed for all products |   |   |   |   |   |
| Magnification | 0.376 | 0.376 | 0.376 | 0.376 | Set by spacers, then locked |
| Engraved aperture | 5.6 | 5.6 | 5.6 | 5.6 | Locked |
| TDI stages | 128 | 128 | 128 | 128 |   |
| Output | 8-bit | 8-bit | 8-bit | 8-bit |   |
| Pixel on web, um | 13.2979 | 13.2979 | 13.2979 | 13.2979 | Both directions |
| Encoder M / D | 39 / 22 | 39 / 22 | 39 / 22 | 39 / 22 | Starting value. Same for all products. At commissioning each camera gets its own, matched to its own magnification. |
| Web to sensor plane, mm | 399.846 | 399.846 | 399.846 | 399.846 | Starting height. Focus is then set on the target and locked. |
| Light on above, m/min | 55 | 55 | 55 | 55 | Light off below this, when the guard is open, or when either signal is lost |
| Light level, % of rated (TC-A). Follows speed in a straight line. |   |   |   |   |   |
| At 60 m/min | 0.2494 | 0.2494 | 0.2206 | 0.1334 |   |
| At 100 m/min | 0.4157 | 0.4157 | 0.3677 | 0.2223 |   |
| At 125 m/min | 0.5196 | 0.5196 | 0.4596 | 0.2779 |   |
| At 150 m/min | 0.6235 | 0.6235 | 0.5516 | 0.3335 |   |
| At 157.5 m/min (150 + 5 % trim) | 0.6547 | 0.6547 | 0.5791 | 0.3502 |   |
| Recipe gain, % per m/min | 0.4157 | 0.4157 | 0.3677 | 0.2223 | Level = gain x speed. The only number that changes with the recipe. |
| Control voltage at 157.5 m/min, V | 6.5468 | 6.5468 | 5.7914 | 3.5018 | Taken as 10 V = 100 %. Check on the controller. |
| What it gives |   |   |   |   |   |
| Brightest pixel, share of full well | 0.8 | 0.8 | 0.8 | 0.8 | Trim the recipe gain at commissioning to land here or just under |
| CNR, 40 um gel, worst case | 6.0393 | 6.0393 | not tried | 5.9587 | HR-7140 retains only; HR-8840 from ten pieces. HR-7150 was not on the bench. |
| CNR, 0.5 mm streak, averaged | 20.5667 | 20.5667 | 16.8098 | 8.5695 | HR-7150 estimated from its dye |
| Share of light allowance used, one pass | 0 | 0 | 0 | 0.0003 | 1 = all of it |
| Seconds stopped with light on before the allowance is gone | 27276.2 | 27276.2 | 40084.2 | 26.3615 | Why the interlock is hard-wired |

**Sheet: Parts list**

| Priced parts list |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Prices from component\_options\_2026-07.xlsx (sheet Quotes). Quantities follow the camera count on sheet Inputs. |   |   |   |   |   |   |   |
| No. | Part | Description | Quote | Qty | Unit, USD | Total, USD | Note |
| 1 | CV-16K5-TDI200 | TDI line camera, 16,384 x 5 um, mono, CXP-12, M95 mount | Corvane CI-60718, valid to 30 Sep 2026 | 8 | 17900 | 143200 | Seven fitted, one spare |
| 2 | AL-80/4-LS | Line-scan lens, 80 mm f/4, M95, focus lock, 0.05 mm tube spacers | Aldbrook price list July 2026 | 8 | 3450 | 27600 | Seven fitted, one spare. Ask for spacers to set m = 0.376, and for the distortion figure. |
| 3 | TL-M-625 | LED line light, 625 nm, +/-4 deg along web, +/-35 deg across, 1600 mm active, 1690 overall | Tessaline TS-2291 rev 2 | 1 | 21400 | 21400 | Not the 1500 (too short for the outer cameras) or the 1700 (1790 overall, does not fit) |
| 4 | TC-A | Light controller, 0-10 V, external enable | Tessaline TS-2291 rev 2 | 1 | 4200 | 4200 |   |
| 5 | BL-Q12 | Frame grabber, 4 x CXP-12, encoder input with M/D converter | Acquisition list | 7 | 2950 | 20650 | One per camera |
| 6 | HOST-2 | Industrial host, two grabber slots, GPU | Acquisition list | 4 | 7800 | 31200 | Fourth host has one free slot |
| 7 | ENC-5000 | Hollow-shaft encoder, 5,000 ppr, 20 mm bore | Acquisition list | 1 | 1350 | 1350 | On the R14 operator-side stub. Signal must be split to seven grabbers: see Assumptions. |
| 8 | Five-axis camera mount | One per fitted camera | Budgetary, J. Myers 2 July | 7 | 1150 | 8050 |   |
| 9 | CXP cable set and power | One per fitted camera | Budgetary, J. Myers 2 July | 7 | 480 | 3360 |   |
| 10 | Camera beam and frame brackets | Per station | Budgetary, J. Myers 2 July | 1 | 18600 | 18600 | Gerald Estrada |
| 11 | Enclosure and filtered air purge | Per station | Budgetary, J. Myers 2 July | 1 | 9400 | 9400 | Confirm it includes the light guard and its switch |
| 12 | Light interlock relay and speed signal to PLC | Per station | Budgetary, J. Myers 2 July | 1 | 2600 | 2600 | Needed for R-06, not optional |
| 13 | Installation, alignment target, commissioning | Per station | Budgetary, J. Myers 2 July | 1 | 24000 | 24000 |   |
|   |   | Sum |   |   |   | 315610 |   |
|   |   | Contingency, 5 % |   |   |   | 15780.5 |   |
|   |   | Total |   |   |   | 331390 |   |
|   |   | Approved figure (R-14) |   |   |   | 335000 |   |
|   |   | Left |   |   |   | 3609.5 |   |
| What other choices would do to the total |   |   |   |   |   |   |   |
|   | Change |   |   |   | Change in sum, USD | New total, USD | Against the approved figure |
|   | Eighth camera, for the full 1,520 mm (camera, lens, mount, cables, grabber) |   |   |   | 25930 | 358617 | Over by 23,617 |
|   | CV-16K5-TDI300 for 10-bit at full speed (two grabbers each) |   |   |   | 112050 | 449043 | Over by 114,043 |
|   | 100 mm lens in place of 80 mm |   |   |   | 4240 | 335842 | Over by 843 |
|   | TL-N-625 in place of TL-M-625 |   |   |   | 4700 | 336326 | Over by 1,326 |
|   | Existing N1 encoder in place of ENC-5000 |   |   |   | -1350 | 329973 | FITS by 5,027 |
|   | No spare camera (R-14 asks for one) |   |   |   | -21350 | 308973 | FITS by 26,027 |

**Sheet: Options**

| Options turned down, and why |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Figures are live. Yellow figures in Inputs drive them. |   |   |   |   |   |   |   |
| 1  Where to look |   |   |   |   |   |   |   |
| Place | CNR, 40 um gel | Web, +/- mm | Height free, mm |   |   | Result | Why |
| S2, 120 mm before R14 | 6.0393 | 0.2551 | 615 |   |   | Selected | Selected. Only place where light comes through bare film and the web is held by a roll. |
| S2, mid-span |   | 1.175 | 615 |   |   | No | Web moves over four times as much; MTF is lost (sheet Web position). |
| S1, on R14 | 2.3739 | 0.028 | 615 |   |   | No | Steadiest web, but light cannot come through. Gel contrast in reflection is about 5 %. |
| S3, after the laminator | 2.6763 | 0.149 | 620 |   |   | No | Room, and a flat web. But the matte PE film cuts gel contrast from 15 % to 6 %, and no setting recovers it. |
| S2, light leant to get nearer R14 |   | 0.2286 |   |   |   | No | Leaning camera and light by 10 deg gains about 15 mm and 0.03 mm of web motion, at the cost of a harder mount and alignment. Not needed. |
| S2, light dropped below R14 |   |   |   |   |   | No | At 165 mm below the web the outer cameras look past the uniform length of the light, and the maker states its figures at 50 mm. |
| 2  Camera (every camera set to the pixel on the web used here, where its lens allows) |   |   |   |   |   |   |   |
| Camera | Magnification needed | Fastest speed 8-bit, m/min | Fastest speed 10-bit, m/min | Field, mm | Cameras for the sold width | Result | Why |
| CV-16K5-TDI200 | 0.376 | 159.575 | 127.66 | 217.872 | 7 | Selected | Selected. Keeps up with 157.5 m/min in 8-bit, seven cover the sold width, and it fits the money. |
| CV-16K5-TDI300 | 0.376 | 239.362 | 191.489 | 217.872 | 7 | No | Does everything, in 10-bit. Total would be far over the approved figure: dearer camera, two grabbers each, three more hosts. |
| CV-16K35-2L | 0.2632 | 95.7447 | 71.8085 | 217.872 | 7 | No | Too slow. Small full well (11,000 e-) as well. |
| CV-12K5-TDI150 | 0.376 | 119.681 | 95.7447 | 163.404 | 10 | No | Too slow. |
| CV-8K5-TDI200 | 0.376 | 159.575 | 127.66 | 108.936 | 15 | No | Fast enough, but fifteen cameras are needed. Cameras and lenses alone cost more than the selected set. |
| CV-8K7-2L | 0.5264 | 111.702 | 87.766 | 108.936 | 15 | No | Too slow, and no quoted lens covers 0.50 to 0.80, so the pixel needed cannot be set. |
| CV-8K7-C | 0.5264 | 52.6596 | 52.6596 | 108.936 | 15 | No | As above, and slower. Colour adds nothing under a red light. |
| Cost check, 15 + 1 small cameras | 193600 |   |   |   |   |   | USD, cameras and lenses only, against the selected set in the next row |
| Selected, 7 + 1 | 170800 |   |   |   |   |   | USD, cameras and lenses only. The small-camera set also needs eight more mounts and cable sets and one more grabber. |
| 3  Number of cameras |   |   |   |   |   |   |   |
| Cameras | Width inspected, mm | Spare over sold width, mm | Total, USD |   |   | Result | Why |
| 7 | 1507.87 | 1.1646 | 331390 |   |   | Selected | Selected. Every current layout covered with the web anywhere in its wander. |
| 8 | 1722.87 |   | 358617 |   |   | No | Would see the full 1,520 mm. Over the approved figure. |
| 4  Lens |   |   |   |   |   |   |   |
| Lens | Image circle, mm | Magnification range | Spare under duct, mm | MTF f/5.6 625 nm, 60 lp/mm | Total, USD | Result | Why |
| AL-80/4-LS | 90 | 0.25 - 0.50 | 47.154 | 0.58 | 331390 | Selected | Selected. Covers the 82 mm sensor and fits under the duct with cables. |
| AL-100/4-LS | 100 | 0.25 - 0.50 | -53.0574 | 0.58 | 335842 | No | Same sharpness but 100 mm taller: cables would be inside the duct clearance. Also over the figure. |
| AL-60/4-LS | 62 | 0.20 - 0.50 |   | 0.575 |   | No | Image circle smaller than the sensor. |
| AL-80/2.8-W | 82 | 0.05 - 0.20 |   |   |   | No | Made for 0.05 to 0.20. Not for 0.376. |
| AL-90/3.5-M | 90 | 0.80 - 1.25 |   |   |   | No | Made for 0.80 to 1.25. |
| AL-120/5.6-LS | 110 | 0.25 - 0.50 | -153.269 |   |   | No | Taller still, and no MTF curve received. |
| 5  Aperture, at 128 stages |   |   |   |   |   |   |   |
| Aperture | MTF, MD, strict | MTF, MD, with diffraction | Depth of field, +/- mm | Drive, HR-7140 |   | Result | Why |
| f/4 | 0.2822 | 0.3277 | 0.2777 | 0.334 |   | No | Sharper in focus, but loses it sooner. Below 0.30 with the web at its limits. |
| f/5.6 | 0.3039 | 0.3345 | 0.3131 | 0.6547 |   | Selected | Selected. The only one at or above 0.30 at the limits of web height. |
| f/8 | 0.2523 | 0.2679 | 0 | 1.3361 |   | No | Below 0.30 even in focus, and needs more light than there is. |
| f/11 | 0.1486 | 0.1544 | 0 | 2.526 |   | No | As f/8, worse. |
| 6  Light |   |   |   |   |   |   |   |
| Light | Worst dose, times HR-8840 share | CNR, 40 um gel | Total, USD |   |   | Result | Why |
| TL-M-625, 1600 mm | 0.0003 | 6.0393 | 331390 |   |   | Selected | Selected. Shows gels, particles and streaks, does not mark any product on the move, and reaches the outer cameras. |
| TL-M-525 | 8.0305 |   |   |   |   | No | Exposes HR-8840 on the running web, and cannot reach the level HR-8840 needs (drive needed on sheet Exposure). |
| TL-M-450 | 10.7776 |   |   |   |   | No | As 525, worse. Harmful to HR-7140 in a stop too. |
| TL-M-850 |   |   |   |   |   | No | Lens is corrected to 700 nm, camera sees little, no bench data. |
| TL-C-525, TL-C-625 |   |   |   |   |   | No | Collimated across the web as well (4 deg). The cameras look out to 20 deg, so most of each field would be dark. |
| TL-D panels (525, 625, white) |   | 0.9663 |   |   |   | No | Gels almost disappear in diffuse light. White also exposes resist. |
| TL-N-625 |   |   | 336326 |   |   | No | 1.2 deg is narrower than the 1.4 deg the lens accepts, so it would stop the lens down along the web. No bench data. Over the figure. |
| Dark field, any head |   |   |   |   |   | No | Best for gels but streaks do not show at all. A second light would be needed. |
| 7  Trigger, controller, acquisition |   |   |   |   |   |   |   |
| Item | MTF, MD |   |   |   |   | Result | Why |
| ENC-5000 on R14 | 0.3039 |   |   |   |   | Selected | Selected. Turns with the web at the station. Ordinary area. |
| N1 encoder, as it is | 0.1893 |   |   |   |   | No | N1 pulls 0.6 to 1.0 % fast. Over 128 stages that is more than a pixel of smear. |
| N1 encoder, mean draw taken out | 0.2925 |   |   |   |   | No | Draw moves by 0.2 % either way during a roll. Just under 0.30, and the roll map would drift. |
| Encoder on R13 |   |   |   |   |   | No | Classified area. No rated encoder offered. |
| ENC-2500 |   |   |   |   |   | No | Would work. \$470 cheaper, but the converter would have to make 3.5 lines from each count. Keep as fallback. |
| TC-10 controller |   |   |   |   |   | No | Front-panel knob. Cannot follow speed or be switched off by the interlock. |
| TC-S controller |   |   |   |   |   | No | 60 kHz at most. The cameras run at up to 197 kHz. |
| BL-Q6 grabber |   |   |   |   |   | No | 2.4 GB/s. Each camera sends 3.2 GB/s. |

**Sheet: Layout**

| Camera layout and heights |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Magnification, field, coverage across the web, and the height stack under the duct. |   |   |   |   |   |   |   |
| 1  Pixel and field |   |   |   |   |   |   |   |
| Item | Value | Unit | How |   |   |   |   |
| Largest pixel allowed on the web | 13.3333 | um | R-03 |   |   |   |   |
| Pixel on the web | 13.2979 | um | Pixel pitch / m. The same along the web, because one line is taken per pixel of travel. |   |   |   |   |
| Pixels across the smallest defect | 3.008 |   |   |   |   |   |   |
| Field of one camera | 217.872 | mm |   |   |   |   |   |
| Sensor length | 81.92 | mm | Inside the 90 mm image circle |   |   |   |   |
| Line rate at the fastest speed | 197.4 | kHz | Limit 200 kHz in 8-bit |   |   |   |   |
| Fastest speed in 10-bit | 127.66 | m/min | Why R-11 is not taken up |   |   |   |   |
| 2  Coverage across the web |   |   |   |   |   |   |   |
| Item | Value | Unit | How |   |   |   |   |
| Magnification step from one 0.05 mm spacer | 0.0006 |   | Spacers set m, camera height sets focus |   |   |   |   |
| Field, smallest (m half a step high) | 217.691 | mm |   |   |   |   |   |
| Pixel, largest (m half a step low, web at its lowest) | 13.3228 | um | Still inside 13.333 |   |   |   |   |
| Overlap, nominal | 2.8723 | mm |   |   |   |   |   |
| Overlap, worst | 2.1646 | mm | Field smallest, web at its highest, two cameras out by the full tolerance |   |   |   |   |
| Width inspected | 1507.87 | mm | Fixed in space, centred on the line |   |   |   |   |
| Half of it, worst | 753.582 | mm |   |   |   |   |   |
| Shortfall against R-02 | 12.1277 | mm |   |   |   |   |   |
| Coated edge not seen, web centred | 6.0638 | mm | Each side |   |   |   |   |
| Coated edge not seen, web 5 mm off centre | 11.0638 | mm | One side; about 1 mm the other |   |   |   |   |
| 3  Sold width against coverage, every layout in the slit plan (issue 11) |   |   |   |   |   |   |   |
| Layout | Product | Trim drive side, mm | Trim operator side, mm | Furthest sold edge from centreline, web off by 5 mm | Spare, worst case, mm | Covered? | Status |
| A1 | HR-7140 | 22 | 25 | 743 | 10.5823 | OK | Active |
| A2 | HR-7140 | 15 | 20 | 750 | 3.5823 | OK | Active |
| A3 | HR-7140 | 24 | 24 | 741 | 12.5823 | OK | Active |
| A4 | HR-7140 | 7 | 7 | 758 | -4.4177 | FAILS | Withdrawn 05/2026 |
| B1 | HR-7140T | 30 | 32 | 735 | 18.5823 | OK | Active |
| B2 | HR-7140T | 25 | 25 | 740 | 13.5823 | OK | Active |
| C1 | HR-7150 | 23 | 23 | 742 | 11.5823 | OK | Active |
| C2 | HR-7150 | 12 | 12 | 753 | 0.5823 | OK | Active |
| C3 | HR-7150 | 30 | 30 | 735 | 18.5823 | OK | Active |
| D1 | HR-8840 | 17 | 18 | 748 | 5.5823 | OK | From wk 36 2026 |
| D2 | HR-8840 | 20 | 27 | 745 | 8.5823 | OK | From wk 36 2026 |
| Least trim the station can accept, each side | 11.4177 | mm | C2 has 12. A4 has 7: it is withdrawn and must stay so. |   |   |   |   |
| 4  Camera positions |   |   |   |   |   |   |   |
| Camera | From line centreline, mm | From drive-side frame face, mm | Field starts, from centreline | Field ends, from centreline | Grabber | Host |   |
| C1 | -645 | 215 | -753.936 | -536.064 | G1 | H1 | Counted from the drive side |
| C2 | -430 | 430 | -538.936 | -321.064 | G2 | H1 |   |
| C3 | -215 | 645 | -323.936 | -106.064 | G3 | H2 |   |
| C4 | 0 | 860 | -108.936 | 108.936 | G4 | H2 |   |
| C5 | 215 | 1075 | 106.064 | 323.936 | G5 | H3 |   |
| C6 | 430 | 1290 | 321.064 | 538.936 | G6 | H3 |   |
| C7 | 645 | 1505 | 536.064 | 753.936 | G7 | H4 |   |
| 5  Height above the web |   |   |   |   |   |   |   |
| Item | Selected 80 mm | 100 mm | 60 mm (smaller image circle) |   |   |   | How |
| Web to front principal plane | 292.766 | 365.957 | 219.575 |   |   |   | f (1 + 1/m) |
| Rear principal plane to sensor | 110.08 | 137.6 | 82.56 |   |   |   | f (1 + m) |
| Web to sensor plane | 399.846 | 500.057 | 299.635 |   |   |   | Sum + HH' |
| Web to rear face of camera | 477.846 | 578.057 | 377.635 |   |   |   | + 78 |
| Web to top of cable zone | 567.846 | 668.057 | 467.635 |   |   |   | + 90 |
| Spare under the duct clearance line | 47.154 | -53.0574 | 147.365 |   |   |   | Limit 640 - 25 = 615 |
| 6  Light and station position |   |   |   |   |   |   |   |
| Item | Value | Unit | How |   |   |   |   |
| Light body to R14 surface | 17 | mm | Limit 15 |   |   |   |   |
| Nearest the station could go | 118 | mm |   |   |   |   |   |
| Station from R13 axis | 1780 | mm |   |   |   |   |   |
| Station past the Div 2 boundary | 1130 | mm | Ordinary area |   |   |   |   |

… (7 more rows in the original file)

**Sheet: Web position**

| Where the web is at the station |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| From the height survey of 18 June 2026 (sheet Survey data). |   |   |   |   |   |   |
| 1  Highest, lowest and largest reading in each run, mm |   |   |   |   |   |   |
| Channel | 100 m/min | 125 m/min | 150 m/min | Worst |   | Where |
| CH1 S2 mid-span, highest | 0.634 | 1.161 | 0.891 | 1.161 |   | 950 mm from R14 |
| CH1 S2 mid-span, lowest | -0.609 | -1.14 | -0.868 | -1.14 |   |   |
| CH1 S2 mid-span, largest either way | 0.634 | 1.161 | 0.891 | 1.161 |   |   |
| CH2 S2 quarter-span, highest | 0.419 | 0.792 | 0.601 | 0.792 |   | 475 mm from R14 |
| CH2 S2 quarter-span, lowest | -0.462 | -0.836 | -0.642 | -0.836 |   |   |
| CH2 S2 quarter-span, largest either way | 0.462 | 0.836 | 0.642 | 0.836 |   |   |
| CH3 S3 mid-span, highest | 0.098 | 0.149 | 0.132 | 0.149 |   | 160 mm from R18 |
| CH3 S3 mid-span, lowest | -0.086 | -0.135 | -0.113 | -0.135 |   |   |
| CH3 S3 mid-span, largest either way | 0.098 | 0.149 | 0.132 | 0.149 |   |   |
| CH4 web on R14, highest | 0.015 | 0.016 | 0.015 | 0.016 |   | roll runout and surface included |
| CH4 web on R14, lowest | -0.028 | -0.028 | -0.028 | -0.028 |   |   |
| CH4 web on R14, largest either way | 0.028 | 0.028 | 0.028 | 0.028 |   |   |
| 2  Shape of the motion |   |   |   |   |   |   |
| CH2 range / CH1 range | 0.7088 | 0.7075 | 0.7067 |   |   | Measured |
| sin(pi x 475 / 1900) | 0.7071 |   |   |   |   | One belly between the rolls: half a sine wave |
| The two agree, so the motion is one half-sine between R13 and R14, nothing at the rolls and most at mid-span. That lets the CH1 reading be carried to the station, where no head could be mounted. It is an interpolation, not a measurement. |   |   |   |   |   |   |
| 3  Web height at the station |   |   |   |   |   |   |
| Item | Value | Unit |   |   |   | How |
| Web motion at the station, +/- | 0.2289 | mm |   |   |   | Mid-span worst x sin(pi x / span) |
| R14 runout carried to the station, +/- | 0.0262 | mm |   |   |   | CH4 worst, falling to nothing at R13 |
| Running web, worst, +/- | 0.2551 | mm |   |   |   | Added, not combined as squares |
| With the focus allowance, +/- | 0.3051 | mm |   |   |   | Used for R-04 and R-05 |
| 4  Web motion and MTF against distance from R14 (f-number and other choices as Inputs) |   |   |   |   |   |   |
| Distance from R14 top tangent, mm | Motion +/- mm | With runout and focus | MTF, MD | Light body clears R14? | R-04 | Comment |
| 80 | 0.1531 | 0.2299 | 0.3283 | No | FAILS | Light body inside the roll clearance |
| 100 | 0.1911 | 0.2676 | 0.3168 | No | FAILS | As above |
| 120 | 0.2289 | 0.3051 | 0.3039 | Yes | OK | The station |
| 150 | 0.285 | 0.3608 | 0.2824 | Yes | FAILS |   |
| 200 | 0.377 | 0.452 | 0.2424 | Yes | FAILS |   |
| 300 | 0.5526 | 0.6262 | 0.1571 | Yes | FAILS |   |
| 475 | 0.821 | 0.892 | 0.0364 | Yes | FAILS | CH2 |
| 950 | 1.161 | 1.225 | -0.0429 | Yes | FAILS | CH1, mid-span |
| Past about 124 mm the strict MTF falls below 0.30. Nearer than 118 mm the light head is within 15 mm of the roll. The usable window is a few millimetres wide, so 120 mm must be held to +/-1. |   |   |   |   |   |   |
| 5  What the survey did not cover |   |   |   |   |   |   |
| Mid-span motion at which MTF reaches 0.30, focus allowance kept | 1.2018 | mm |   |   |   | Against the worst reading: |
| The same, with diffraction in the focus term | 1.95 | mm |   |   |   | Closer to where the image would really fall below 0.30 |
| Web motion at the station allowed in a repeat survey, roll runout included, +/- | 0.2631 | mm |   |   |   | Strict. With diffraction: |
|   | 0.4106 | mm |   |   |   | Above this the station would not meet R-04 |
| Worst mid-span reading so far | 1.161 | mm |   |   |   | 125 m/min |
| The survey was HR-7140 only, at 100, 125 and 150 m/min. 125 was worst, so the peak is somewhere in the middle and could be higher between the three speeds. HR-7140T, HR-7150, HR-8840 and 157.5 m/min were not measured. Repeat it at the station before the order is placed or, at the latest, at … |   |   |   |   |   |   |

**Sheet: MTF**

| System MTF at 25 lp/mm on the web (R-04) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Every term is a multiplier. MD = machine direction, CW = cross-web. |   |   |   |   |   |   |   |
| 1  Terms that do not depend on web height |   |   |   |   |   | x | 2 J1(x)/x |
| Term | f/4 | f/5.6 | f/8 | f/11 | How | 0.0001 | 1 |
| Engraved aperture | 4 | 5.6 | 8 | 11 |   | 0.01 | 1 |
| Working aperture | 5.504 | 7.7056 | 11.008 | 15.136 | Engraved x (1 + m); pupil magnification taken as 1 | 0.02 | 1 |
| Frequency on the sensor, lp/mm | 66.4894 | 66.4894 | 66.4894 | 66.4894 | 25 lp/mm on the web / m | 0.03 | 0.9999 |
| Lens, measured | 0.5961 | 0.5362 | 0.4063 | 0.2298 | Aldbrook curve at 625 nm, m 0.38, worst point of the image circle, read between 60 and 80 lp/mm. Diffraction is already in it. | 0.04 | 0.9998 |
| Pixel | 0.8279 | 0.8279 | 0.8279 | 0.8279 | sinc(frequency x pixel on web) | 0.05 | 0.9997 |
| Web travel in one line period (MD) | 0.8279 | 0.8279 | 0.8279 | 0.8279 | Charge moves in one-line steps, so one more pixel of blur along the web | 0.06 | 0.9996 |
| Synchronisation error over all stages, pixels (MD) | 0.2767 | 0.2767 | 0.2767 | 0.2767 | Stages x total speed error (sheet Encoder) | 0.07 | 0.9994 |
| Synchronisation (MD) | 0.9861 | 0.9861 | 0.9861 | 0.9861 |   | 0.08 | 0.9992 |
| Yaw, over all stages (CW) | 0.997 | 0.997 | 0.997 | 0.997 | Camera rows not square to web travel, 1 mrad | 0.09 | 0.999 |
| Image shift at field edge from web lift (CW) | 0.9872 | 0.9872 | 0.9872 | 0.9872 | Web rises or falls during the 128 stages; seen at 20 deg at the field edge | 0.1 | 0.9988 |
| Product, machine direction | 0.4029 | 0.3624 | 0.2746 | 0.1553 | At perfect focus | 0.11 | 0.9985 |
| Product, cross-web | 0.4857 | 0.4369 | 0.3311 | 0.1873 | At perfect focus | 0.12 | 0.9982 |
| Blur diameter per mm out of focus, mm | 0.0683 | 0.0488 | 0.0342 | 0.0248 | m / working aperture | 0.13 | 0.9979 |
|   |   |   |   |   |   | 0.14 | 0.9976 |
| Web lift during the stages, mm, worst run | 0.0095 |   |   |   | Vertical speed x integration time at 125 m/min | 0.15 | 0.9972 |
| Sideways shift at field edge, mm | 0.0035 |   |   |   |   | 0.16 | 0.9968 |
|   |   |   |   |   |   | 0.17 | 0.9964 |
| 2  With the web out of focus, strict calculation (geometric blur disc). This is the pass/fail figure. |   |   |   |   |   | 0.18 | 0.996 |
| Case | f/4 | f/5.6 | f/8 | f/11 | How | 0.19 | 0.9955 |
| Running web as surveyed, MD | 0.3156 | 0.3208 | 0.2589 | 0.1506 | Web position sheet, section 3 | 0.2 | 0.995 |
| Running web as surveyed, CW | 0.3805 | 0.3867 | 0.3121 | 0.1815 |   | 0.21 | 0.9945 |
| Running web plus focus allowance, MD | 0.2822 | 0.3039 | 0.2523 | 0.1486 | The design figure for R-04 | 0.22 | 0.994 |
| Running web plus focus allowance, CW | 0.3402 | 0.3664 | 0.3041 | 0.1791 |   | 0.23 | 0.9934 |
| R-04 | FAILS | OK | FAILS | FAILS | Both directions | 0.24 | 0.9928 |
| At +/-0.75 mm (R-08), MD | -0.015 | 0.0969 | 0.1572 | 0.1173 | No aperture gets near 0.30. Below zero means contrast is reversed. | 0.25 | 0.9922 |
| Depth of field for MTF 0.30, +/- mm | 0.2777 | 0.3131 | 0 | 0 | From the table in columns H and I | 0.26 | 0.9916 |
|   |   |   |   |   |   | 0.27 | 0.9909 |
| 3  Cross-check with diffraction in the focus term |   |   |   |   |   | 0.28 | 0.9902 |
| Case | f/4 | f/5.6 | f/8 | f/11 | How | 0.29 | 0.9895 |
| 1 - frequency / cut-off | 0.7713 | 0.6798 | 0.5426 | 0.371 | Stokseth approximation for a defocused lens | 0.3 | 0.9888 |
| Running web as surveyed, MD | 0.3493 | 0.3428 | 0.2699 | 0.1547 |   | 0.31 | 0.988 |
| Running web plus focus allowance, MD | 0.3277 | 0.3345 | 0.2679 | 0.1544 |   | 0.32 | 0.9873 |
| At +/-0.75 mm (R-08), MD | 0.0778 | 0.2149 | 0.2357 | 0.1497 | R-08 still fails at every aperture | 0.33 | 0.9864 |
| Depth of field for MTF 0.30, +/- mm | 0.3601 | 0.4606 | 0 | 0 |   | 0.34 | 0.9856 |
| The geometric disc overstates the loss for small focus errors. The cross-check is the more realistic figure and shows the true reserve is larger than the strict one. Pass or fail is judged on the strict figure. |   |   |   |   |   | 0.35 | 0.9848 |
|   |   |   |   |   |   | 0.36 | 0.9839 |
|   |   |   |   |   |   | 0.37 | 0.983 |
|   |   |   |   |   |   | 0.38 | 0.9821 |
|   |   |   |   |   |   | 0.39 | 0.9811 |
|   |   |   |   |   |   | 0.4 | 0.9801 |
|   |   |   |   |   |   | 0.41 | 0.9791 |
|   |   |   |   |   |   | 0.42 | 0.9781 |
|   |   |   |   |   |   | 0.43 | 0.9771 |
|   |   |   |   |   |   | 0.44 | 0.976 |
|   |   |   |   |   |   | 0.45 | 0.9749 |
|   |   |   |   |   |   | 0.46 | 0.9738 |
|   |   |   |   |   |   | 0.47 | 0.9726 |
|   |   |   |   |   |   | 0.48 | 0.9715 |
|   |   |   |   |   |   | 0.49 | 0.9703 |
|   |   |   |   |   |   | 0.5 | 0.9691 |
|   |   |   |   |   |   | 0.51 | 0.9678 |
|   |   |   |   |   |   | 0.52 | 0.9666 |
|   |   |   |   |   |   | 0.53 | 0.9653 |
|   |   |   |   |   |   | 0.54 | 0.964 |
|   |   |   |   |   |   | 0.55 | 0.9627 |
|   |   |   |   |   |   | 0.56 | 0.9613 |

… (327 more rows in the original file)

**Sheet: Light level**

| Signal and light level (R-10) |   |   |   |   |   |
|---|---|---|---|---|---|
| Working aperture = engraved aperture x (1 + m). The camera integrates for the full line period on every stage. |   |   |   |   |   |
| 1  Signal and drive |   |   |   |   |   |
| Item | HR-7140 | HR-7140T | HR-7150 | HR-8840 | How |
| Transmission, PET + resist, 625 nm | 0.46 | 0.46 | 0.52 | 0.86 | RC-DS-114 |
| Irradiance on the sensor at 100 %, W/m2 | 1.9167 | 1.9167 | 2.1667 | 3.5833 | pi L T / (4 x working aperture squared), field centre |
| Photon energy, J | 0 | 0 | 0 | 0 |   |
| Integration time at fastest speed, us | 648.43 | 648.43 | 648.43 | 648.43 | Stages x line period |
| Electrons at 100 % drive, fastest speed | 48879 | 48879 | 55254.5 | 91382.4 | Brightest pixel |
| Electrons wanted | 32000 | 32000 | 32000 | 32000 | 80 % of full well |
| Drive at fastest (157.5 m/min) | 0.6547 | 0.6547 | 0.5791 | 0.3502 | Proportional to speed |
| Drive at 150 m/min | 0.6235 | 0.6235 | 0.5516 | 0.3335 |   |
| Drive at 125 m/min | 0.5196 | 0.5196 | 0.4596 | 0.2779 |   |
| Drive at 100 m/min | 0.4157 | 0.4157 | 0.3677 | 0.2223 |   |
| Drive at 60 m/min | 0.2494 | 0.2494 | 0.2206 | 0.1334 |   |
| Drive at light-off speed (55 m/min) | 0.2286 | 0.2286 | 0.2022 | 0.1223 |   |
| Within the 70 % limit? | OK | OK | OK | OK | R-10 |
| Above the 5 % floor of TC-A? | OK | OK | OK | OK | Lowest drive in use |
| 2  Stages and aperture, HR-7140 at the fastest speed: drive needed |   |   |   |   |   |
| Stages | f/4 | f/5.6 | f/8 | f/11 | How |
| 16 | 2.6722 | 5.2374 | 10.6886 | 20.2082 | Over 70 % breaks R-10. Over 100 % is not possible. |
| 32 | 1.3361 | 2.6187 | 5.3443 | 10.1041 |   |
| 64 | 0.668 | 1.3094 | 2.6722 | 5.052 |   |
| 96 | 0.4454 | 0.8729 | 1.7814 | 3.368 |   |
| 128 | 0.334 | 0.6547 | 1.3361 | 2.526 | Selected: 128 stages, f/5.6 |
| The light level must follow line speed, because a TDI camera has no exposure control: twice the line period is twice the signal. TC-A takes a 0-10 V signal and answers in under 1 ms. |   |   |   |   |   |

**Sheet: CNR**

| Contrast-to-noise (R-05) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Taken at the pixel with the least light. Contrast from sheet Bench data. |   |   |   |   |   |   |   |
| 1  Noise at the pixel with the least light |   |   |   |   |   |   |   |
| Item | Value | Unit | How |   |   |   |   |
| Brightest pixel | 32000 | e- |   |   |   |   |   |
| Fall-off at the field edge | 0.7716 |   | cos^4 of the field angle |   |   |   |   |
| Light, dimmest against brightest | 0.9048 |   |   |   |   |   |   |
| Signal at the dimmest pixel | 22338.5 | e- |   |   |   |   |   |
| Shot noise | 149.461 | e- |   |   |   |   |   |
| Read noise | 40 | e- |   |   |   |   |   |
| PRNU | 67.0155 | e- |   |   |   |   |   |
| Total noise, one pixel | 168.611 | e- | Added as squares |   |   |   |   |
| Signal / noise | 132.486 |   |   |   |   |   |   |
| 8-bit rounding noise | 45.2824 | e- | Not in R-05, shown for completeness (full well = 255 counts) |   |   |   |   |
| Signal / noise with 8-bit rounding | 127.952 |   |   |   |   |   |   |
| Noise after averaging 32 x 32 | 12.7954 | e- | PRNU belongs to a sensor column. Averaging along the web does not reduce it, so it falls by root 32 only. |   |   |   |   |
| 2  Class A and B, 40 um, one pixel, HR-7140 bench contrast |   |   |   |   |   |   |   |
| Where and how | Class A contrast | Class B contrast | MTF used | CNR, class A | CNR, class B | R-05, A and B | Comment |
| S2 at the station, bright field +/-4 deg | 0.15 | 0.64 | 0.3039 | 6.0393 | 25.7675 | OK | Selected |
| S2 at the station, diffuse panel | 0.024 | 0.58 | 0.3039 | 0.9663 | 23.3518 | FAILS | Gels vanish in diffuse light |
| S1 on R14, reflection | 0.05 | 0.4898 | 0.3584 | 2.3739 | 23.2544 | FAILS | Best web position on the line, weakest gel contrast |
| S3 after the laminator, bright field | 0.06 | 0.5758 | 0.3367 | 2.6763 | 25.6834 | FAILS | The matte PE film scatters the light |
| S3, bright field, perfect focus | 0.06 | 0.5758 | 0.3624 | 2.8807 | 27.6451 | FAILS | Even with no web motion |
| All rows are given the full 80 % signal, which flatters the rows that fail. Dark field is left out: streaks do not show in it at all (0.05 %), so it cannot meet R-01 alone. |   |   |   |   |   |   |   |
| Lowest of the five 40 um gel readings, 625 nm bright field | 0.141 |   | Sample A40-2 |   |   |   |   |
| CNR for that gel | 5.6769 |   | Every allowance at its limit at once |   |   |   |   |
| CNR for the average gel, web as surveyed and focus exact | 6.375 |   |   |   |   |   |   |
| CNR for the average gel, 8-bit rounding added | 5.8326 |   | Outside the R-05 definition. Every allowance at its limit at once. |   |   |   |   |
| CNR for the average gel, diffraction focus term and 8-bit rounding | 6.4203 |   | The realistic figure |   |   |   |   |
| HR-8840 gels at the same light, lowest | 0.148 |   | Bench data, Setup note: 14.8 to 15.3 % |   |   |   |   |
| CNR, HR-8840 gel, lowest | 5.9587 |   |   |   |   |   |   |
| 3  Class C, 0.5 mm streak, averaged 32 x 32 pixels |   |   |   |   |   |   |   |
| Product | Bench contrast | MTF at 1 lp/mm | CNR | CNR if MTF at 25 lp/mm is used | R-05 as read here |   | Source of contrast |
| HR-7140, HR-7140T | 0.012 | 0.9817 | 20.5667 | 6.3665 | OK |   | Bench average |
| HR-7150 | 0.0098 | 0.9817 | 16.8098 | 5.2036 | OK |   | No retains were tried. Scaled from HR-7140 by dye absorption. |
| HR-8840 | 0.005 | 0.9817 | 8.5695 | 2.6527 | OK |   | Bench data, Setup note: 0.5 % |
| R-05 multiplies contrast by the MTF of R-04. That MTF is for 20 um detail. A 0.5 mm streak is 1 lp/mm detail and the averaging block (0.43 mm) sits inside it, so the MTF at 1 lp/mm is used here. Read the other way, with MTF 0.30, HR-8840 streaks fail at about 2.7. This reading is for Jerry Freeman … |   |   |   |   |   |   |   |
| Flat-field must be set with no web in the view or on clean moving web. Set on a stationary or streaked web it calibrates the streak away. |   |   |   |   |   |   |   |

**Sheet: Exposure**

| Resist exposure from the station light (R-06) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Limits and sensitivities from RC-DS-114 issue 3 (sheet Resist data). |   |   |   |   |   |   |   |   |   |   |
| 1  Sensitivity averaged over the LED spectrum |   |   |   |   |   |   |   |   |   |   |
| An LED is not one wavelength. HR-8840 is much faster at 605 nm than at 625 nm, so the 18 nm wide spectrum is weighted through the sensitivity table (straight lines on a log scale). A Gaussian shape is assumed. |   |   |   |   |   |   |   |   |   |   |
| Offset from peak, nm | Weight | 450 / 7140 | 450 / 7150 | 450 / 8840 | 525 / 7140 | 525 / 7150 | 525 / 8840 | 625 / 7140 | 625 / 7150 | 625 / 8840 |
| -30 | 0.0005 | 0.46 | 0.42 | 0.35 | 0.0003 | 0.0003 | 0.9448 | 0 | 0 | 0.003 |
| -28 | 0.0012 | 0.3889 | 0.351 | 0.365 | 0.0003 | 0.0003 | 0.9378 | 0 | 0 | 0.0022 |
| -26 | 0.0031 | 0.3287 | 0.2934 | 0.3807 | 0.0003 | 0.0002 | 0.9307 | 0 | 0 | 0.0017 |
| -24 | 0.0072 | 0.2779 | 0.2452 | 0.3971 | 0.0002 | 0.0002 | 0.9238 | 0 | 0 | 0.0013 |
| -22 | 0.0159 | 0.2349 | 0.2049 | 0.4141 | 0.0002 | 0.0002 | 0.9169 | 0 | 0 | 0.0009 |
| -20 | 0.0326 | 0.1986 | 0.1713 | 0.4319 | 0.0002 | 0.0001 | 0.91 | 0 | 0 | 0.0007 |
| -18 | 0.0625 | 0.1679 | 0.1432 | 0.4505 | 0.0001 | 0.0001 | 0.8812 | 0 | 0 | 0.0005 |
| -16 | 0.1118 | 0.1419 | 0.1196 | 0.4698 | 0.0001 | 0.0001 | 0.8534 | 0 | 0 | 0.0004 |
| -14 | 0.1869 | 0.12 | 0.1 | 0.49 | 0.0001 | 0.0001 | 0.8264 | 0 | 0 | 0.0003 |
| -12 | 0.2916 | 0.0989 | 0.0829 | 0.5068 | 0.0001 | 0.0001 | 0.8003 | 0 | 0 | 0.0002 |
| -10 | 0.425 | 0.0815 | 0.0688 | 0.5241 | 0.0001 | 0.0001 | 0.775 | 0 | 0 | 0.0001 |
| -8 | 0.5783 | 0.0672 | 0.0571 | 0.542 | 0.0001 | 0.0001 | 0.7505 | 0 | 0 | 0.0001 |
| -6 | 0.7349 | 0.0554 | 0.0473 | 0.5605 | 0.0001 | 0 | 0.7268 | 0 | 0 | 0.0001 |
| -4 | 0.872 | 0.0456 | 0.0392 | 0.5797 | 0 | 0 | 0.7038 | 0 | 0 | 0 |
| -2 | 0.9663 | 0.0376 | 0.0326 | 0.5995 | 0 | 0 | 0.6815 | 0 | 0 | 0 |
| 0 | 1 | 0.031 | 0.027 | 0.62 | 0 | 0 | 0.66 | 0 | 0 | 0 |
| 2 | 0.9663 | 0.0254 | 0.0222 | 0.6384 | 0 | 0 | 0.6329 | 0 | 0 | 0 |
| 4 | 0.872 | 0.0208 | 0.0182 | 0.6572 | 0 | 0 | 0.607 | 0 | 0 | 0 |
| 6 | 0.7349 | 0.017 | 0.015 | 0.6767 | 0 | 0 | 0.5821 | 0 | 0 | 0 |
| 8 | 0.5783 | 0.0139 | 0.0123 | 0.6967 | 0 | 0 | 0.5493 | 0 | 0 | 0 |
| 10 | 0.425 | 0.0114 | 0.0101 | 0.7174 | 0 | 0 | 0.5103 | 0 | 0 | 0 |
| 12 | 0.2916 | 0.0093 | 0.0083 | 0.7386 | 0 | 0 | 0.474 | 0 | 0 | 0 |
| 14 | 0.1869 | 0.0077 | 0.0068 | 0.7605 | 0 | 0 | 0.4402 | 0 | 0 | 0 |
| 16 | 0.1118 | 0.0063 | 0.0056 | 0.783 | 0 | 0 | 0.4089 | 0 | 0 | 0 |
| 18 | 0.0625 | 0.0051 | 0.0046 | 0.8061 | 0 | 0 | 0.3798 | 0 | 0 | 0 |
| 20 | 0.0326 | 0.0042 | 0.0038 | 0.83 | 0 | 0 | 0.3528 | 0 | 0 | 0 |
| 22 | 0.0159 | 0.0034 | 0.0031 | 0.8445 | 0 | 0 | 0.3174 | 0 | 0 | 0 |
| 24 | 0.0072 | 0.0027 | 0.0025 | 0.8593 | 0 | 0 | 0.2767 | 0 | 0 | 0 |
| 26 | 0.0031 | 0.0022 | 0.002 | 0.8743 | 0 | 0 | 0.2412 | 0 | 0 | 0 |
| 28 | 0.0012 | 0.0018 | 0.0016 | 0.8895 | 0 | 0 | 0.2102 | 0 | 0 | 0 |
| 30 | 0.0005 | 0.0014 | 0.0013 | 0.9051 | 0 | 0 | 0.1833 | 0 | 0 | 0 |
| Average over the spectrum |   | 0.0403 | 0.0346 | 0.62 | 0 | 0 | 0.651 | 0 | 0 | 0.0001 |
| Table value at the peak |   | 0.031 | 0.027 | 0.62 | 0 | 0 | 0.66 | 0 | 0 | 0 |
| 2  Dose on the running web, selected light (TL-M-625) |   |   |   |   |   |   |   |   |   |   |
| Item | HR-7140 | HR-7140T | HR-7150 | HR-8840 | How |   |   |   |   |   |
| Share allowed, mJ/cm2 | 0.1 | 0.1 | 0.13 | 0.003 | RC-DS-114 |   |   |   |   |   |
| Sensitivity, averaged | 0 | 0 | 0 | 0.0001 | Section 1. HR-71xx is an upper bound. |   |   |   |   |   |
| Drive at fastest speed | 0.6547 | 0.6547 | 0.5791 | 0.3502 | Drive and speed fall together, so the running dose is the same at every speed |   |   |   |   |   |
| Equivalent dose, one pass, mJ/cm2 | 0 | 0 | 0 | 0 | Irradiance x time in an 18 mm wide band x sensitivity |   |   |   |   |   |
| Share of allowance used | 0 | 0 | 0 | 0.0003 | 1 = all of it |   |   |   |   |   |
| R-06, running | OK | OK | OK | OK |   |   |   |   |   |   |
| 3  Web stopped under the light |   |   |   |   |   |   |   |   |   |   |
| Item | HR-7140 | HR-7140T | HR-7150 | HR-8840 | How |   |   |   |   |   |
| Seconds to use the whole allowance, light left at running level | 27276.2 | 27276.2 | 40084.2 | 26.3615 |   |   |   |   |   |   |
| Seconds, light at 100 % | 17857.1 | 17857.1 | 23214.3 | 9.2312 |   |   |   |   |   |   |
| Stops in Q2 | 100 | Stop log |   |   |   |   |   |   |   |   |
| of which the web in S2 was kept and sold | 68 |   |   |   |   |   |   |   |   |   |
| Shortest stop, minutes | 1.2 |   |   |   |   |   |   |   |   |   |
| Stops longer than the HR-8840 time above | 100 | Every one of them |   |   |   |   |   |   |   |   |
| On the older resists a stop does not matter. On HR-8840, due from week 36, any stop with the light on would mark the web lying over it, and most of that web is kept. So the light must go off by hard wiring when the web slows below 55 m/min. TC-A goes dark in under 2 ms. Web below 60 m/min is … |   |   |   |   |   |   |   |   |   |   |
| 4  The other colours, at the drive each would need at f/5.6, 128 stages |   |   |   |   |   |   |   |   |   |   |
| Item | 525 nm, HR-7140 | 525 nm, HR-7150 | 525 nm, HR-8840 | 450 nm, HR-7140 | 450 nm, HR-7150 | 450 nm, HR-8840 |   |   |   |   |
| Drive needed at fastest speed | 0.4751 | 0.4819 | 1.1244 | 0.4436 | 0.4839 | 0.9506 |   |   |   |   |
| Equivalent dose, one pass, mJ/cm2 | 0 | 0 | 0.0241 | 0.001 | 0.0009 | 0.0323 |   |   |   |   |
| Times the allowance | 0 | 0 | 8.0305 | 0.0098 | 0.0071 | 10.7776 |   |   |   |   |

… (1 more rows in the original file)

**Sheet: Encoder**

| Line trigger and TDI synchronisation |   |   |   |   |   |
|---|---|---|---|---|---|
| One output line per pixel of web travel. Output = encoder counts x M / D. |   |   |   |   |   |
| 1  New encoder on the R14 stub |   |   |   |   |   |
| Item | Value | Unit | How |   |   |
| Counts per turn | 20000 |   | ENC-5000, x4 quadrature |   |   |
| Web travel per turn | 471.415 | mm | Roll diameter + web thickness |   |   |
| Web travel per count | 23.5707 | um |   |   |   |
| M/D wanted | 1.7725 |   |   |   |   |
| M/D set | 1.7727 |   | Starting value 39/22; whole numbers 1 to 255 |   |   |
| Rounding error | 0.0001 |   |   |   |   |
| 2  Speed error seen by the TDI |   |   |   |   |   |
| Source | R14 encoder | N1, mean draw corrected | N1, not corrected |   | How |
| M/D rounding | 0.0001 | 0.0001 | 0.0001 |   | Same order for either encoder |
| Draw between encoder and station | 0 | 0.002 | 0.01 |   | 0.6 to 1.0 %, and it moves during a roll |
| Calibration residual | 0.0003 | 0.0003 | 0.0003 |   |   |
| Roll runout | 0.0004 | 0.0004 | 0.0004 |   |   |
| Web height changes magnification | 0.0009 | 0.0009 | 0.0009 |   | Height / object distance |
| Lens, local magnification | 0.0005 | 0.0005 | 0.0005 |   | Allowance |
| Total | 0.0022 | 0.0042 | 0.0122 |   | Added, not combined as squares |
| Smear over 128 stages, pixels | 0.2767 | 0.5327 | 1.5567 |   |   |
| MTF of the smear | 0.9861 | 0.9492 | 0.6141 |   |   |
| System MTF, MD, worst web height + focus | 0.3039 | 0.2925 | 0.1893 |   |   |
| R-04 | OK | FAILS | FAILS |   |   |
| R13 also turns with the web but stands in the classified area, and no Division 2 encoder is offered. R14 is in the ordinary area, next to the station, and turns with the web. |   |   |   |   |   |
| 3  Best M/D for the pitch above (use after R14 has been calibrated) |   |   |   |   |   |
| D | M | Error |   |   |   |
| 1 | 2 | 0.1283 | Smallest error | 0.0001 |   |
| 2 | 4 | 0.1283 | at D | 123 |   |
| 3 | 5 | 0.0597 |   |   |   |
| 4 | 7 | 0.0127 |   |   |   |
| 5 | 9 | 0.0155 |   |   |   |
| 6 | 11 | 0.0343 |   |   |   |
| 7 | 12 | 0.0329 |   |   |   |
| 8 | 14 | 0.0127 |   |   |   |
| 9 | 16 | 0.003 |   |   |   |
| 10 | 18 | 0.0155 |   |   |   |
| 11 | 19 | 0.0255 |   |   |   |
| 12 | 21 | 0.0127 |   |   |   |
| 13 | 23 | 0.0019 |   |   |   |
| 14 | 25 | 0.0074 |   |   |   |
| 15 | 27 | 0.0155 |   |   |   |
| 16 | 28 | 0.0127 |   |   |   |
| 17 | 30 | 0.0044 |   |   |   |
| 18 | 32 | 0.003 |   |   |   |
| 19 | 34 | 0.0096 |   |   |   |
| 20 | 35 | 0.0127 |   |   |   |
| 21 | 37 | 0.006 |   |   |   |
| 22 | 39 | 0.0001 |   |   |   |
| 23 | 41 | 0.0057 |   |   |   |
| 24 | 43 | 0.0108 |   |   |   |
| 25 | 44 | 0.0071 |   |   |   |
| 26 | 46 | 0.0019 |   |   |   |
| 27 | 48 | 0.003 |   |   |   |
| 28 | 50 | 0.0074 |   |   |   |
| 29 | 51 | 0.0078 |   |   |   |
| 30 | 53 | 0.0033 |   |   |   |
| 31 | 55 | 0.0009 |   |   |   |
| 32 | 57 | 0.0049 |   |   |   |
| 33 | 58 | 0.0084 |   |   |   |
| 34 | 60 | 0.0044 |   |   |   |

… (110 more rows in the original file)

**Sheet: Assumptions**

| Assumptions and open points |   |   |   |   |
|---|---|---|---|---|
| What the folder did not settle, what was assumed, and who can close it. |   |   |   |   |
| No. | Point | What was assumed | Who can close it | When |
| 1 | Web height at the station was not measured. It is carried from CH1 by the half-sine shape. | Worst mid-span reading (1.16 mm at 125 m/min) x sin(pi x 120/1900) + R14 runout. | Gerald Estrada | Before orders on 21 July if he can fit a head at 120 mm; otherwise at commissioning |
| 2 | Survey covers HR-7140 only, at 100, 125 and 150 m/min. The peak may lie between, and thinner or lighter webs beat differently. | No product or speed is worse than HR-7140 at 125 m/min. | Gerald Estrada | Same survey, 100 to 157.5 m/min in steps of 5, all products. Accept +/-0.26 mm at the station, roll runout included. |
| 3 | R-05 for streaks: which MTF? | MTF at 1 lp/mm, the size of the streak, with PRNU averaging along one direction only. | Jerry Freeman | With the note |
| 4 | Bench lens aperture is not recorded. Gel contrast in bright field depends on it. | Bench contrast applies at f/5.6, m 0.376. | Station owner | Commissioning, with retains A40-1 to A40-5 |
| 5 | No HR-7150 or HR-7140T retains were tried. | Gels as HR-7140. HR-7150 streaks scaled by dye absorption. | Station owner | Commissioning |
| 6 | HR-8840 streak contrast is given to one figure (0.5 %). | 0.50 %. | Station owner | Commissioning |
| 7 | Lens distortion is not quoted. It makes the image run at a different speed at the field edge. | Local magnification error within 0.05 %. | Joseph Myers to ask Aldbrook | Before order |
| 8 | Lens outline (length, diameter) is not quoted. | Outline on the drawing is indicative. Principal planes and sensor plane are calculated. | Joseph Myers to ask Aldbrook | Before Gerald cuts metal |
| 9 | Light uniformity "within 5 %". | +/-5 %, the harder reading. | Joseph Myers to ask Tessaline | With the order |
| 10 | LED spectrum shape. | Gaussian, 625 nm peak, 18 nm wide. A peak of 620 nm would raise the HR-8840 figure but not by enough to matter on running web. | Joseph Myers to ask Tessaline | With the order |
| 11 | One encoder must drive seven grabbers in four hosts. No splitter is quoted. | Covered by the cable sets or by what is left of the approved figure. | Joseph Myers | Before order |
| 12 | The guard over the light, as on Line 2, is not a separate line in the quotes. | Included in the enclosure price. | Joseph Myers, Gerald Estrada | Before order |
| 13 | Tessaline, Aldbrook and acquisition prices show no expiry date. Only Corvane does (30 September). | Good on 21 July. | Joseph Myers | Before order |
| 14 | R14 diameter is a drawing figure. | 150.0 mm. Only sets the starting M/D. | Station owner | Commissioning: measure the line pitch on a ruled target |
| 15 | Pupil magnification of the lens. | 1. | Aldbrook | Only matters to the light level, checked at commissioning |

… (6 more sheets in the original file: Inputs, Quotes, Resist data, Bench data, Survey data, Stop log)
