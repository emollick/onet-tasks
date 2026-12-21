# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BX4-1100\_revF\_chamber\_layout.pdf

[Open the file](inputs/BX4-1100_revF_chamber_layout.pdf) · PDF, 30 KB

```
MELT LEVEL  Z = 0
G1  Ta2O5
G2  SiO2
ROTATING PLATE  Ø900  20 RPM
OLD SURFACE
MASK PLANE (M1 / M2)
XTAL
310
340
850 (SINCE JUL 2026)
800 (BEFORE)
770 (SLOT 1, AS SET)
ADJ 770 TO 840
ELEVATION (LOOKING ALONG +Y)
G1
G2
M1
M2
XTAL
310
340
150
500
PLATE Ø900
+X
+Y
PLAN (VIEW FROM ABOVE)
NOTES
1. DIMENSIONS IN MM. ORIGIN = PLATE AXIS AT MELT LEVEL.
2. G1 BEAM SWEEP Ø30 AT MELT. G2 BEAM SWEEP Ø50 ON RING.
3. M1 SWINGS IN FOR G1 ONLY, M2 FOR G2 ONLY. OTHER MASK PARKS AT WALL.  MASKS DO NOT ROTATE.
4. EACH MASK HAS ITS OWN HANGER, 15 SLOTS AT 5 MM PITCH:  SLOT 1 = 770, SLOT 15 = 840 ABOVE MELT.
5. KEEP 10 MIN CLEARANCE, MASK PLANE TO COATED SURFACE.
6. CRYSTAL HEAD FIXED TO CHAMBER AT (150, 500, 760), FACING DOWN. NOT MOVED IN REBUILD.
7. PARTS AND WITNESS SLIDES SIT WITH COATED FACE FLUSH AT PLATE SURFACE HEIGHT.
8. MASK OUTLINES: BX4-1141 (M1), BX4-1142 (M2).
CASTLE ISLAND OPTICS, INC.   BOSTON, MA
BX-4 COATING CHAMBER: SOURCE, PLATE, MASK LAYOUT
DWG BX4-1100   REV F   SHEET 1 OF 1
DRAWN A. ROBERTS   2026-08-05   NTS
REV F: PLATE HEIGHT AFTER ROTARY DRIVE REBUILD
```

## BX4-1141\_M1\_revC.dxf

[Open the file](inputs/BX4-1141_M1_revC.dxf) · CAD drawing (DXF), 37 KB

```
Drawing with 9 objects on the layers 0, Defpoints, OUTLINE, HANGER, CENTER, TEXT
Text in the drawing:
BX4-1141 REV C  MASK M1  (GUN G1 Ta2O5)
BX-4 CHAMBER COORDINATES, ORIGIN = PLATE AXIS, VIEW FROM ABOVE
UNITS MM.  1.0 MM 304 SS, FLAT.  HANGER ARM OUTSIDE R420
CASTLE ISLAND OPTICS, INC.
```

## BX4-1142\_M2\_revB.dxf

[Open the file](inputs/BX4-1142_M2_revB.dxf) · CAD drawing (DXF), 37 KB

```
Drawing with 9 objects on the layers 0, Defpoints, OUTLINE, HANGER, CENTER, TEXT
Text in the drawing:
BX4-1142 REV B  MASK M2  (GUN G2 SiO2)
BX-4 CHAMBER COORDINATES, ORIGIN = PLATE AXIS, VIEW FROM ABOVE
UNITS MM.  1.0 MM 304 SS, FLAT.  HANGER ARM OUTSIDE R420
CASTLE ISLAND OPTICS, INC.
```

## BX4\_uniformity\_runs\_2026.xlsx

[Open the file](inputs/BX4_uniformity_runs_2026.xlsx) · Excel workbook, 10 KB

**Sheet: Run log**

| BX-4 uniformity runs, 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Single layers on witness slides. Plate rotation 20 rpm, tooling set to 100 % on both guns for every run. |   |   |   |   |   |   |   |   |   |   |   |
| Run | Date | Gun | Material | Mask | Coated surface above melt (mm) | Mask plane above melt (mm) | Crystal final reading (nm) | Rate setpoint (Å/s) | O2 pressure (mTorr) | Operator | Remarks |
| 26-0312 | 2026-03-10 | G1 | Ta2O5 | parked | 800 | - | 220.1 | 3 | 0.147 | SF | Bare plate baseline, mask parked |
| 26-0313 | 2026-03-10 | G2 | SiO2 | parked | 800 | - | 221 | 6 | 0.082 | SF | Bare plate baseline, mask parked |
| 26-0319 | 2026-03-12 | G1 | Ta2O5 | parked | 800 | - | 220.8 | 3 | 0.147 | SP | Repeat of 0312 |
| 26-0320 | 2026-03-12 | G2 | SiO2 | parked | 800 | - | 220.5 | 6 | 0.087 | SP | Repeat of 0313 |
| 26-0407 | 2026-04-07 | G1 | Ta2O5 | M1 rev C | 800 | 770 | 220 | 3 | 0.155 | SF | Monthly uniformity check |
| 26-0408 | 2026-04-07 | G2 | SiO2 | M2 rev B | 800 | 770 | 220.3 | 6 | 0.077 | SF | Monthly uniformity check |
| 26-0611 | 2026-06-09 | G1 | Ta2O5 | M1 rev C | 800 | 770 | 220.6 | 3 | 0.152 | SP | Monthly uniformity check |
| 26-0612 | 2026-06-09 | G2 | SiO2 | M2 rev B | 800 | 770 | 220.3 | 6 | 0.077 | SP | Monthly uniformity check |
| 26-0804 | 2026-08-11 | G1 | Ta2O5 | M1 rev C | 850 | 770 | 220.3 | 3 | 0.146 | SF | First check after drive rebuild. Inner slides thick, outer thin |
| 26-0805 | 2026-08-11 | G2 | SiO2 | M2 rev B | 850 | 770 | 220.6 | 6 | 0.074 | SF | First check after drive rebuild. Inner slides thick, outer thin |
| 26-0809 | 2026-08-13 | G1 | Ta2O5 | M1 rev C | 850 | 770 | 220.1 | 3 | 0.149 | SF | Repeat of 0804 with new melt charge and gun re-centered. No change |
| 26-0810 | 2026-08-13 | G2 | SiO2 | M2 rev B | 850 | 770 |   | 6 | 0.086 | SP | Repeat of 0805 with new ring. Crystal failed at 131 nm, finished on time at last good rate |
| 26-0817 | 2026-08-20 | G1 | Ta2O5 | parked | 850 | - | 220.3 | 3 | 0.146 | SP | Bare plate, mask parked |
| 26-0818 | 2026-08-20 | G2 | SiO2 | parked | 850 | - | 220.3 | 6 | 0.08 | SP | Bare plate, mask parked |

**Sheet: Thickness**

| Witness slide thickness (nm) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Radius is slide center from plate axis. NM = not measured. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Radius (mm) | 26-0312 | 26-0313 | 26-0319 | 26-0320 | 26-0407 | 26-0408 | 26-0611 | 26-0612 | 26-0804 | 26-0805 | 26-0809 | 26-0810 | 26-0817 | 26-0818 |
|   | Ta2O5 bare | SiO2 bare | Ta2O5 bare | SiO2 bare | Ta2O5 masked | SiO2 masked | Ta2O5 masked | SiO2 masked | Ta2O5 masked | SiO2 masked | Ta2O5 masked | SiO2 masked | Ta2O5 bare | SiO2 bare |
| 50 | 373.6 | 494.2 | 377.4 | 493.1 | 305 | 399.7 | 303.5 | 400 | 291.6 | 395.9 | 288.2 | 393.7 | 344.7 | 452.4 |
| 70 | 370.1 | 492.9 | 374.3 | 490.6 | 262.5 | 366.8 | 261.6 | 366.3 | 253 | 360 | 250.3 | 357.6 | 343.8 | 451.4 |
| 90 | 369.1 | 488.3 | 370.7 | 487.9 | 253.8 | 369.5 | 253.3 | 367.7 | 242.4 | 342.8 | 240.6 | 342 | 340.8 | 448.9 |
| 110 | 365.2 | 486.7 | 369.1 | 486.6 | 255.8 | 369 | 254.5 | 368.2 | 237.3 | 341 | 234.5 | 340.4 | 339.4 | 445.7 |
| 130 | 363.1 | 484.2 | 364.8 | 481.2 | 255 | 369.5 | 254.4 | 369 | 236.1 | 341.4 | 233.9 | 340.8 | 334.6 | 443.1 |
| 150 | 358 | 479.5 | 361.8 | 478.4 | 255.7 | 367.8 | 254.6 | 369.3 | 236.2 | 340.8 | 233.7 | 340.9 | 332.1 | 437.3 |
| 170 | 354.2 | 474.8 | 356.9 | 474.2 | 256.1 | 369 | 255 | 368 | 236 | 340.6 | 233.7 | 339.4 | 328.5 | 434.9 |
| 190 | 349.1 | 469.4 | 352.1 | 468.3 | 256.9 | 368 | 255.8 | 367.6 | 236.1 | 340 | 233.6 | 340.4 | 324.3 | 432.3 |
| 210 | 343.4 | 463.5 | 345.8 | 462.5 | 255.4 | 366.9 | 255.2 | 368.2 | 235.7 | 341.4 | 234 | 339.1 | 318.9 | 425 |
| 230 | 337.6 | 458.2 | 339.4 | 456.6 | 255.7 | 367.7 | 255.8 | 367.1 | 234.9 | 337.4 | 233.5 | 337.5 | 313.8 | 419.4 |
| 250 | 332.3 | 452 | 333.8 | 450.5 | 256.1 | 367.8 | 254.9 | 367.3 | 234 | 338 | 233.4 | 336 | 308.1 | 413.6 |
| 270 | 324.7 | 443.1 | 327.2 | 441.1 | 256.3 | 365.4 | 255.2 | 365.7 | 234.7 | 337.5 | 232.7 | 335.8 | 301.2 | 408 |
| 290 | 316.1 | 435.4 | 319.2 | 434.2 | 256.3 | 367.1 | 255.6 | 366.3 | 233.8 | 336.8 | 232.4 | 335.6 | 293.8 | 399.4 |
| 310 | 309.3 | 428.3 | 311.7 | 424.5 | 256.4 | 367.9 | 256.1 | 367.7 | 234.2 | 335.9 | 231.3 | 335.7 | 287.9 | 394.1 |
| 330 | 301.9 | 417.7 | 303.4 | 416.9 | 257.4 | 369.3 | 255.6 | 368.6 | 233.5 | 335.5 | 230.8 | 334.8 | 279.3 | 387.1 |
| 350 | 292.6 | 408.9 | 293.9 | 407.1 | 257.7 | 369 | 257.4 | 368.1 | 233.1 | 334.9 | 230.5 | 334.4 | 273.2 | 377.2 |
| 370 | 283.4 | 399.6 | 286.3 | 398.7 | 257.3 | 366.9 | NM | 366.9 | 232.7 | 333.9 | 230.6 | 334 | 265.2 | 369.2 |
| 390 | 273.4 | 389.4 | 276.1 | 389 | 257.3 | 365.2 | 258 | 364.8 | 231.4 | 333.5 | 230 | 332.7 | 257.6 | 361.1 |
| 410 | 264.8 | 378.8 | 267.4 | 379.1 | 255 | 360 | 255 | 359.7 | 230.8 | 329.5 | 228.5 | 328.8 | 248.8 | 351.5 |

**Sheet: Measurement notes**

- Measurement notes (A. Ward, metrology)
- Slides are 15 mm B270 squares in a radial witness bar, one every 20 mm from 50 to 410 mm. Read at slide center.
- Physical thickness from spectrophotometer transmission fit, one index model per material all year.
- Repeatability on one slide is 0.2 % (1 sigma). Absolute scale good to about 0.5 %, common to all slides in a run.
- 26-0611: the 370 mm slide chipped on unload, not measured.
- Crystal reading repeats to about 0.4 % run to run against the slides. Crystal density and Z-ratio settings are book values and have not been touched this year.
- Surface and mask heights are from melt level, taken with the height gauge to 1 mm. Melt level is held by the feeder on G1 and the ring index on G2.

## Pena\_2026-09-16\_BX4\_job\_26-118.eml

[Open the file](inputs/Pena_2026-09-16_BX4_job_26-118.eml) · email, 2 KB

```
From: Regina Pena <rpena@castleisland-optics.com>
To: Linda Myers <lmyers@castleisland-optics.com>
Cc: Steven Fox <sfox@castleisland-optics.com>, Judy Rivera <jrivera@castleisland-optics.com>
Date: Wed, 16 Sep 2026 15:42:10 -0400
Subject: BX-4 uniformity / job 26-118

Linda,

Job 26-118 (beamsplitters, Ta2O5/SiO2) is booked on BX-4 starting Monday Sept 28. Where we are:

- Four parts per load, 300 mm diameter, centers on a 230 mm radius. Clear aperture is 280 mm. So we care about plate radius 90 to 370 mm.
- Customer limit is +/-1.0 % thickness nonuniformity across the clear aperture for each material, (max - min)/(max + min).
- Since the drive rebuild both materials come out thick toward the center and thin toward the edge, and we are out of limit. Steven changed the melt charge, re-centered the gun, changed the SiO2 ring. Nothing moved it.
- The new drive shaft is shorter than the old one, so the plate stays at 850. It can't go back to 800.

The chamber is open Tuesday the 22nd. Steven can move the mask hangers that day, or we pull both masks and send new ones out to be cut. New masks take about two weeks, which loses us the slot. I need to know which before we open up.

If the hangers move, tell me the slot for each mask and the tooling factor to type in for each gun. We set thickness at 230 mm radius (part center). Tooling is at 100 % now, and factor = actual / crystal reading x 100.

A lot of people here think the guns have changed. If they haven't, please show me something I can put in front of them.

Regina
```
