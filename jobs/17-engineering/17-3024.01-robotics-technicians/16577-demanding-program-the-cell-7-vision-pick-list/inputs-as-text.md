# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BSP-1014-R.dxf

[Open the file](inputs/BSP-1014-R.dxf) · CAD drawing (DXF), 21 KB

```
Drawing with 10 objects on the layers 0, Defpoints, PROFILE, HOLES, DATUM, TEXT
Text in the drawing:
BSP-1014-R REV E  VIEW FROM FLANGE SIDE  OUTSIDE OF FLANGE  MM
```

## BSP-1014\_revE\_side\_plate.pdf

[Open the file](inputs/BSP-1014_revE_side_plate.pdf) · PDF, 33 KB

```
ESTRELLA COOLER MANUFACTURING, INC.   PHOENIX, AZ
SIDE PLATE, BLOWER HOUSING, 8 IN. WHEEL
DWG NO.  BSP-1014
REV  E
DRAWN C. OKAFOR   CHK J. PHILLIPS   2025-11-06   SCALE NONE   SHEET 1 OF 1   MM
X
Y
113.0
(253.5)
(203.0)
Ø96.0 ±0.2 THRU
DATUM A
Ø12.0 ±0.1 THRU
DATUM B (LOCATOR)
4X Ø9.0 ±0.1 THRU
ON Ø116.0 B.C.
38°
128°
218°
308°
VIEW FROM FLANGE SIDE, RIGHT HAND
32.0
±0.3
SECTION ON X AXIS  (NOT TO SCALE)
t 1.2
INLET FACE
NOTES
1.  MATERIAL: 18 GA (1.2) G90 GALVANIZED STEEL.
2.  BSP-1014-R RIGHT HAND SHOWN.  BSP-1014-L LEFT HAND OPPOSITE.
3.  FLANGE ALL ROUND, ONE SIDE, 32.0 OVERALL INCLUDING FACE.
4.  OUTER PROFILE PER BSP-1014-R.DXF, OUTSIDE OF FLANGE.
5.  ORIGIN AT DATUM A.  X AXIS FROM A THROUGH B.
6.  ALL HOLES PUNCHED BEFORE FORMING.  DEBURR.
7.  ONE R AND ONE L PER BLOWER HOUSING BH-1010.
REV E  2025-11-06  LOCATOR WAS Ø10.0    CO
REV D  2024-08-19  INLET BORE WAS Ø94.0    CO
```

## CI-7-04\_revD\_pick\_list.docx

[Open the file](inputs/CI-7-04_revD_pick_list.docx) · Word document, 39 KB

#### Cell 7 pick list: file format and run rules

##### 1. How the robot uses the list

The list is loaded to robot R7 before the belt moves. For each row coded P the robot waits over the pick line at UFRAME 2 X = 2050.0, at Y_PICK and R_PICK, with UTOOL 4 active. It comes down on the moving plate and closes vacuum when the belt encoder reaches ENC_PICK. The robot does no correction of its own. It picks what the list says, where the list says.

Plates that are not picked run off the end of the infeed into the return tote and are fed again.

##### 2. File

CSV, comma separated, one header row, named picklist\_\<run\>.csv. One row for each physical plate that shows in any frame of the run. A plate that shows in several frames is one row. Slugs, packing and other objects are not listed. Rows are in belt order by datum A, furthest downstream first.

| **Column** | **Content**                                                                                         | **Units**    |
|------------|-----------------------------------------------------------------------------------------------------|--------------|
| SEQ        | 1, 2, 3 and so on in belt order                                                                     |              |
| HAND       | R or L, the part the plate really is (BSP-1014-R or BSP-1014-L)                                     |              |
| CODE       | See section 3                                                                                       |              |
| FRAME      | First frame in which the whole plate is in view. All measured values in the row refer to this frame |              |
| X_A, Y_A   | Datum A (bore center) at the FRAME trigger, UFRAME 2                                                | mm, 0.1      |
| THETA      | Direction from datum A to datum B, UFRAME 2                                                         | deg, 0.1     |
| ENC_PICK   | Encoder count at which the pick center crosses X = 2050.0                                           | whole counts |
| Y_PICK     | Y of the pick center as it crosses X = 2050.0, UFRAME 2                                             | mm, 0.1      |
| R_PICK     | Direction of UTOOL 4 +X at the pick, UFRAME 2                                                       | deg, 0.1     |

Angles are measured from UFRAME 2 +X, positive counterclockwise seen from above, greater than -180 and not over 180. The pick center and tool direction on the plate are on EOAT-71-03. ENC_PICK, Y_PICK and R_PICK are filled for codes P, S, H and W and left blank for F. Code E rows carry SEQ, CODE and, where it can be told, HAND. The rest is blank.

##### 3. Codes

One code per row. Where more than one applies, use the first in this order.

| **Code** | **Meaning**                                                       |
|----------|-------------------------------------------------------------------|
| E        | Whole plate is never in view in any frame                         |
| F        | Plate is lying flange down. Cannot be gripped                     |
| H        | One or more of the six punched holes is missing. Not to be picked |
| W        | Y_PICK is outside the pick window, Y -150.0 to +165.0             |
| S        | Good plate, reachable, not picked on this run                     |
| P        | Pick                                                              |

##### 4. Run rules

1.  The belt runs at a steady 100 mm/s during the run. It does not stop for the robot.

2.  After closing on an L plate the robot needs 2.9 s before it can close on the next plate. After an R plate it needs 3.4 s, because the R rack is further away. These are the longest times seen in 50 cycles and need no further allowance.

3.  Plates leave the cell as sets, one L and one R for each blower housing. The racks are emptied at the end of every run. A run is planned for the most complete sets that the belt load allows, and a plate that will not end up in a set is left on the belt. The order in which L and R are picked does not matter.

4.  Each pick must land within 3 mm of the pick center on EOAT-71-03 and within 2 degrees, or a cup can open over a hole or ride up the flange.

##### 5. Vision PC

The vision PC runs Python 3 with NumPy, SciPy, OpenCV and Pillow. It has no network connection. List programs are started from the command line with the folder of input files and the name of the list to write.

cell7_config.json is released by Controls and is also loaded to the robot controller. Nobody else edits it. Send requests for a change to A. Porter with the old value, the new value and the basis.

##### 6. Revision history

| **Rev** | **Date**   | **Change**                                                                                     | **By**    |
|---------|------------|------------------------------------------------------------------------------------------------|-----------|
| D       | 2026-09-02 | Set rule added to section 4 at the request of Blower Assembly (S. Moreno). Rack times updated. | A. Porter |
| C       | 2026-03-11 | Pick line moved from X = 1900 to 2050.                                                         | A. Porter |
| B       | 2025-12-04 | EOAT-71 replaces EOAT-66.                                                                      | C. Okafor |
| A       | 2025-10-20 | First issue.                                                                                   | A. Porter |

## EOAT-71-03\_cup\_layout.pdf

[Open the file](inputs/EOAT-71-03_cup_layout.pdf) · PDF, 33 KB

```
ESTRELLA COOLER MANUFACTURING, INC.   PHOENIX, AZ
GRIPPER EOAT-71, CUP LAYOUT ON BSP-1014
DWG NO.  EOAT-71-03
REV  B
DRAWN C. OKAFOR   CHK A. PORTER   2025-12-02   SCALE NONE   SHEET 1 OF 1   MM
PLATE X
TOOL +X
56°
14.0
17.0
PICK CENTER (UTOOL 4 ORIGIN)
AT PLATE C.G.
VIEW FROM ABOVE, BSP-1014-R LYING FLANGE UP
+X
140.0
60.0
CUP PATTERN, 4X Ø25 BELLOWS
NOTES
1.  PICK CENTER AND TOOL +X DIMENSIONED FROM PLATE ORIGIN AND X AXIS, BSP-1014.
2.  BSP-1014-R SHOWN.  BSP-1014-L OPPOSITE HAND.
3.  CUPS SEAT ON THE FACE, INSIDE THE FLANGE.  FLANGE UP ONLY.
4.  MIN. 4 MM FROM CUP LIP TO ANY HOLE, BORE OR FLANGE AT NOMINAL.
5.  VACUUM LOST IF ANY ONE CUP IS OPEN.  SINGLE VENTURI.
6.  GRIPPER MASS 3.1 KG.  PLATE MASS 0.47 KG.
```

## RE\_run\_0917\_belt\_load.eml

[Open the file](inputs/RE_run_0917_belt_load.eml) · email, 1 KB

```
From: Dwight King <dking@estrellacoolermfg.com>
To: Charlotte Harper <charper@estrellacoolermfg.com>
Cc: Igor Hicks <ihicks@estrellacoolermfg.com>, Soo-ah Moreno <smoreno@estrellacoolermfg.com>
Date: Thu, 17 Sep 2026 15:38:22 -0700
Subject: RE: Run 0917 belt load

Charlotte,

Run 0917 is captured. 13 frames, trigger log exported from the vision PC.

Plates were dumped from the press tote onto the infeed the way they normally
come, both hands mixed, then pulled apart by hand so none are lapped. Some
are against each other. Some landed flange down and I left them. There is a
bore slug and some packing on the belt too.

I hit the trigger by hand once after frame 5 to check the strobe. That is
frame 6. It is a good picture.

After frame 13 I jogged the belt back to count 1,845,900 and locked it out,
tag 0463. Encoder was never reset. I watched the plates going back and none
of them moved on the belt. Robot was parked for the whole capture.

First and last plates are only partly in the picture. I did not chase them.

Dwight King
Second shift, Automation

> From: Charlotte Harper
> Sent: Wednesday, September 16, 2026 4:12 PM
>
> Dwight,
>
> Please load the Cell 7 infeed with a normal mixed load tomorrow, capture it
> end to end, and leave the plates in place on the belt. I want the first
> robot run to be against that same load.
>
> Charlotte Harper
```

## cal\_0915\_dotplate.png

[Open the file](inputs/cal_0915_dotplate.png) · picture, 593 KB

Picture, 1280 x 1024 pixels (593 KB).

## cal\_0915\_touchup.csv

[Open the file](inputs/cal_0915_touchup.csv) · CSV table, 1 KB

| # CELL 7  ROBOT R7 (FANUC M-20iA) POINTER TOUCH-UP ON DOT PLATE DP-40 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| # 15-SEP-26 14:52  TECH: D. KING   PROG: CAL\_TOUCH.TP |   |   |   |   |   |   |   |   |
| # UFRAME: 2 (INFEED BELT)  UTOOL: 9 (POINTER)  UNITS: MM | DEG |   |   |   |   |   |   |   |
| # PLATE DP-40: 19 COL X 15 ROW | 40.000 PITCH | 16 DIA DOTS. R1C1-R1C2-R1C3-R2C1 ARE OPEN DOTS. |   |   |   |   |   |   |
| # ROW/COL READ FROM THE OPEN-DOT CORNER. BELT STOPPED | IMAGE CAL\_0915\_DOTPLATE.PNG TAKEN BEFORE TOUCH-UP | PLATE NOT MOVED. |   |   |   |   |   |   |
| POS | ROW | COL | X | Y | Z | W | P | R |
| P\[1\] | 2 | 2 | 298.08 | 247.01 | 25.40 | -179.9 | 0.1 | 0.0 |
| P\[2\] | 2 | 10 | 618.22 | 242.05 | 25.45 | -179.9 | 0.1 | 0.0 |
| P\[3\] | 2 | 18 | 937.85 | 237.54 | 25.42 | -179.9 | 0.1 | 0.0 |
| P\[4\] | 5 | 6 | 456.26 | 124.46 | 25.28 | -179.9 | 0.1 | 0.0 |
| P\[5\] | 8 | 2 | 294.46 | 6.74 | 25.35 | -179.9 | 0.1 | 0.0 |
| P\[6\] | 8 | 10 | 614.54 | 2.29 | 25.31 | -179.9 | 0.1 | 0.0 |
| P\[7\] | 8 | 18 | 934.40 | -2.34 | 25.46 | -179.9 | 0.1 | 0.0 |
| P\[8\] | 11 | 14 | 772.76 | -120.03 | 25.36 | -179.9 | 0.1 | 0.0 |
| P\[9\] | 14 | 2 | 290.80 | -232.97 | 25.40 | -179.9 | 0.1 | 0.0 |
| P\[10\] | 14 | 10 | 610.95 | -237.90 | 25.34 | -179.9 | 0.1 | 0.0 |
| P\[11\] | 14 | 18 | 930.99 | -242.46 | 25.30 | -179.9 | 0.1 | 0.0 |

## cell7\_config.json

[Open the file](inputs/cell7_config.json) · JSON data, 1 KB

```
{
  "cell": "7",
  "title": "Infeed vision, side plates BSP-1014",
  "config_rev": "R14",
  "released": "2026-03-11",
  "released_by": "A. Porter, Controls",
  "camera": {
    "model": "Kestrel GE-1300M",
    "serial": "23K04417",
    "sensor_px": [
      1280,
      1024
    ],
    "pixel_um": 4.8,
    "mono": true,
    "lens": "12 mm C-mount, f/4, focus locked",
    "focal_length_nominal_mm": 12.0,
    "lens_height_above_belt_mm": 1600,
    "exposure_us": 400,
    "strobe": true
  },
  "encoder": {
    "device": "1024 ppr quadrature, head pulley shaft",
    "counts_per_rev": 4096,
    "counts_per_mm": 10.63,
    "counts_up": "downstream",
    "latch": "hardware, at strobe",
    "trigger_every_counts": 4150
  },
  "robot": {
    "id": "R7",
    "model": "FANUC M-20iA",
    "uframe": 2,
    "uframe_note": "Z0 at belt surface, +Z up, +X downstream along infeed rail",
    "utool_pick": 4,
    "utool_pointer": 9
  },
  "pick": {
    "pick_line_x_mm": 2050.0,
    "y_min_mm": -150.0,
    "y_max_mm": 165.0,
    "belt_speed_mm_s": 100.0,
    "min_time_after_L_s": 2.9,
    "min_time_after_R_s": 3.4
  }
}
```

## cell7\_maintenance\_log\_2026.xlsx

[Open the file](inputs/cell7_maintenance_log_2026.xlsx) · Excel workbook, 8 KB

**Sheet: Cell 7**

| CELL 7 MAINTENANCE LOG 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Exported 2026-09-18 from maintenance system. Asset group C7. |   |   |   |   |   |   |
| Date | WO | Asset | Work done | By | Hours | Parts |
| 2026-01-06 | 26-0031 | R7 robot | Quarterly PM. Greased J2, J3. Checked brakes. | I. Hicks | 3.5 |   |
| 2026-01-06 | 26-0032 | Infeed belt | Checked tracking, OK. Cleaned under belt. | I. Hicks | 0.5 |   |
| 2026-01-14 | 26-0078 | EOAT-71 | Replaced two bellows cups, worn lips. | D. King | 0.7 | 2 x cup 25 mm |
| 2026-01-20 | 26-0111 | Light curtain LC-7B | Nuisance trips. Realigned receiver. | I. Hicks | 1 |   |
| 2026-01-28 | 26-0149 | Vacuum unit | Filter element changed. | D. King | 0.3 | 1 x filter |
| 2026-02-03 | 26-0180 | Infeed belt | Side guide loose at station 2. Tightened. | I. Hicks | 0.4 |   |
| 2026-02-11 | 26-0222 | Vision PC | Windows updates, restart. Image save path checked. | D. King | 0.8 |   |
| 2026-02-17 | 26-0251 | R rack | Latch spring broken. Replaced. | I. Hicks | 0.6 | 1 x spring |
| 2026-02-25 | 26-0302 | R7 robot | SRVO-062 at power up. Replaced pulsecoder batteries, mastering checked good. | I. Hicks | 1.8 | 4 x D cell |
| 2026-03-03 | 26-0331 | Infeed belt | Head bearing noisy. Greased, monitor. | I. Hicks | 0.4 |   |
| 2026-03-10 | 26-0367 | Infeed belt | Pick line moved to X 2050 with Controls. Ran belt 3 m by tape, belt scale 10.630 counts/mm. | D. King, A. Porter | 3 |   |
| 2026-03-11 | 26-0367 | Vision PC | Config R14 loaded, robot and vision PC. | A. Porter | 0.5 |   |
| 2026-03-19 | 26-0418 | EOAT-71 | Venturi silencer blocked. Cleaned. | D. King | 0.4 |   |
| 2026-03-26 | 26-0455 | Light curtain LC-7B | Function test, monthly. Pass. | I. Hicks | 0.3 |   |
| 2026-04-02 | 26-0489 | L rack | Prox PX-12 bracket bent by pallet jack. Straightened, set 4 mm. | I. Hicks | 0.9 |   |
| 2026-04-07 | 26-0511 | R7 robot | Quarterly PM. Greased J2, J3. Checked brakes. | I. Hicks | 3.5 |   |
| 2026-04-07 | 26-0512 | Infeed belt | Head bearing replaced, drive side. Encoder coupling refitted. | I. Hicks | 2.6 | 1 x 1-1/4 pillow block |
| 2026-04-16 | 26-0570 | Vacuum unit | Filter element changed. | D. King | 0.3 | 1 x filter |
| 2026-04-24 | 26-0611 | Camera 7 | Window dusty. Cleaned lens window. | D. King | 0.2 |   |
| 2026-04-29 | 26-0634 | Light curtain LC-7B | Function test, monthly. Pass. | I. Hicks | 0.3 |   |
| 2026-05-06 | 26-0668 | EOAT-71 | Cup stem bent after crash on lapped plates. Replaced stem and cup, checked UTOOL 4 on pin, OK. | D. King | 1.7 | 1 x stem, 1 x cup |
| 2026-05-12 | 26-0701 | Infeed belt | Belt edge fraying, 200 mm. Trimmed. | I. Hicks | 0.5 |   |
| 2026-05-20 | 26-0744 | Infeed belt | Lacing broken at two hooks. Relaced. | I. Hicks | 1.1 | 1 x lacing kit |
| 2026-05-28 | 26-0790 | Light curtain LC-7B | Function test, monthly. Pass. | I. Hicks | 0.3 |   |
| 2026-06-04 | 26-0822 | Strobe | Strobe drops out at high temp. Moved driver out of sun side of cabinet. | D. King | 1.4 |   |
| 2026-06-11 | 26-0861 | Vision PC | Fan noise. Cleaned, 47 C cabinet. | D. King | 0.6 |   |
| 2026-06-17 | 26-0893 | Vacuum unit | Filter element changed. | D. King | 0.3 | 1 x filter |
| 2026-06-25 | 26-0937 | Light curtain LC-7B | Function test, monthly. Pass. | I. Hicks | 0.3 |   |
| 2026-06-30 | 26-0958 | Cell 7 | Shut down for rate season changeover. Cell to manual until press 4 tooling is back. | C. Harper | 0 |   |
| 2026-07-08 | 26-0990 | R7 robot | Quarterly PM. Greased J2, J3. Checked brakes. | I. Hicks | 3.5 |   |
| 2026-07-15 | 26-1021 | Cabinet 7 | AC unit filter and drain cleaned. | I. Hicks | 0.7 |   |
| 2026-07-29 | 26-1088 | Light curtain LC-7B | Function test, monthly. Pass. | I. Hicks | 0.3 |   |
| 2026-08-12 | 26-1140 | Cell 7 | Restart walkdown with Safety (A. Lockhart). Two guard bolts missing, replaced. | I. Hicks | 1.2 | 2 x M10 |
| 2026-08-19 | 26-1163 | Infeed belt | Belt slipping at start. Head pulley lagging worn through at crown. | I. Hicks | 0.5 |   |
| 2026-08-26 | 26-1163 | Infeed belt | Stripped old 1/8 in. lagging from head pulley, cemented new 3/16 in. SBR. Retensioned and tracked belt. Coupling not disturbed. | I. Hicks | 5.5 | 3/16 lagging, cement |
| 2026-08-27 | 26-1171 | Infeed belt | Shimmed infeed rail, 3 stations, after new belt height. | I. Hicks | 1.5 | shim stock |
| 2026-08-28 | 26-1171 | R7 robot | Retaught UFRAME 2 with pointer. Origin and X off the infeed rail, Z0 on belt. | D. King | 1 |   |
| 2026-08-31 | 26-1184 | Light curtain LC-7B | Function test, monthly. Pass. | I. Hicks | 0.3 |   |
| 2026-09-02 | 26-1190 | R7 robot | Timed rack moves with Controls, 50 cycles each hand. 2.9 s L, 3.4 s R worst case. | D. King | 1.6 |   |
| 2026-09-08 | 26-1207 | Vacuum unit | Filter element changed. | D. King | 0.3 | 1 x filter |
| 2026-09-10 | 26-1219 | Infeed belt | VFD set with hand tach on belt, 100 mm/s. | I. Hicks | 0.5 |   |
| 2026-09-14 | 26-1230 | Camera 7 | New bay light glares off plates. Swung camera on bracket until glare gone, tightened, pinned. Focus and iris not touched. Lens still about 1600 above belt by tape. | D. King | 1.3 | 2 x dowel |
| 2026-09-15 | 26-1230 | Camera 7 | Dot plate image and pointer touch-up, 11 dots. Plate up on 1 in. blocks to clear lacing. | D. King | 1.1 |   |
| 2026-09-17 | 26-1238 | Infeed belt | Run 0917 captured. Belt locked out with load on, tag 0463. | D. King | 1.4 |   |

## run\_0917\_frames.tif

[Open the file](inputs/run_0917_frames.tif) · picture, 2.1 MB

Picture, 1280 x 1024 pixels (2,182 KB).

## run\_0917\_triggers.csv

[Open the file](inputs/run_0917_triggers.csv) · CSV table, 1 KB

| # CELL 7 VISION PC TRIGGER LOG  RUN 0917  EXPORT 17-SEP-26 11:06 |   |   |   |   |   |
|---|---|---|---|---|---|
| # ENC\_COUNT = HEAD SHAFT ENCODER | HARDWARE LATCH AT STROBE |   |   |   |   |
| FRAME | TIME | ENC\_COUNT | EXPOSURE\_US | SOURCE | GAIN\_DB |
| 1 | 10:41:07 | 1846203 | 400 | AUTO | 6.0 |
| 2 | 10:41:13 | 1850353 | 400 | AUTO | 6.0 |
| 3 | 10:41:20 | 1854503 | 400 | AUTO | 6.0 |
| 4 | 10:41:27 | 1858653 | 400 | AUTO | 6.0 |
| 5 | 10:41:34 | 1862803 | 400 | AUTO | 6.0 |
| 6 | 10:41:36 | 1863989 | 400 | PB | 6.0 |
| 7 | 10:41:43 | 1868139 | 400 | AUTO | 6.0 |
| 8 | 10:41:50 | 1872289 | 400 | AUTO | 6.0 |
| 9 | 10:41:58 | 1877503 | 400 | AUTO | 6.0 |
| 10 | 10:42:05 | 1881653 | 400 | AUTO | 6.0 |
| 11 | 10:42:12 | 1885803 | 400 | AUTO | 6.0 |
| 12 | 10:42:19 | 1889953 | 400 | AUTO | 6.0 |
| 13 | 10:42:26 | 1894103 | 400 | AUTO | 6.0 |
