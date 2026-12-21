# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Addison\_S14\_seal\_data\_sheet.pdf

[Open the file](inputs/Addison_S14_seal_data_sheet.pdf) · PDF, 3 KB

```
S14-DS rev 4    Addison Molded Seals, Inc., Addison, IL
Page 1
ADDISON MOLDED SEALS, INC.
S14 family: single-bead liquid silicone cell seals, 55 Shore A. Data sheet S14-DS rev 4, 14 November 2025. Made to
Kinzie plate outline BP-220-14 (seven loops, joined by thin webs outside the sealing line).
Bead heights
Part
Free bead height mm
Bead width mm
S14-115
1.15 +/-0.02
2.2
S14-125
1.25 +/-0.02
2.2
S14-135
1.35 +/-0.02
2.3
S14-145
1.45 +/-0.02
2.3
The seal fills the space from groove floor to groove floor. Squeeze = (free height - compressed height) / free height.
Line load, new seal, N per mm of seal centreline
Squeeze
10 %
15 %
20 %
25 %
30 %
35 %
Line load N/mm
0.60
1.15
1.85
2.70
3.80
5.40
Same curve for all four heights within 5 %. Change from -40 C to +80 C is less than 5 %.
Load kept in service
Hours at 80 C, wet
24
1,000
5,000
15,000
Share of new line load
0.92
0.79
0.70
0.65
Working range
Squeeze 20 % to 30 % at nominal dimensions, at all times in service. Below 20 % hydrogen leakage is not assured.
Above 30 % the bead splits at the parting line within a few hundred thermal cycles. Minimum line load for hydrogen to
0.15 MPa: 0.8 N/mm.
Handling
Keep bagged until use. Do not stretch. Do not use petroleum grease or RTV on or near the bead. Shelf life 10 years at
5 to 30 C.
Ordering
Minimum 1,000 pieces per height. Existing tool K-2207 makes all four heights with change inserts.
```

## BP-220-14\_revB\_bipolar\_plate.dxf

[Open the file](inputs/BP-220-14_revB_bipolar_plate.dxf) · CAD drawing (DXF), 84 KB

```
Drawing with 142 objects on the layers 0, Defpoints, OUTLINE, MANIFOLD, SEAL-CL, ACTIVE, FLOW, DIM, TEXT, CENTRE, BORDER
Text in the drawing:
AIR IN
COOL IN
H2 IN
AIR OUT
COOL OUT
H2 OUT
VIEW ON ANODE FACE
(looking at the hydrogen side; key notch top left)
SEAL CENTRELINE: 7 CLOSED LOOPS, LAYER SEAL-CL
ANODE FACE
CATHODE FACE
SECTION A-A   10:1   anode and cathode lands share centrelines
DEPTH 0.30 %%p0.02
DEPTH 0.30 %%p0.02
SECTION B-B   10:1   seal groove, both faces, floor flat
Groove depths are from the land plane of the same face.
NOTES
1. DIMENSIONS IN mm. THIRD ANGLE. ASME Y14.5-2018.
2. MATERIAL: COMPRESSION MOULDED GRAPHITE / VINYL ESTER, GRADE PB-41. HALVES BONDED.
3. PLATE THICKNESS 3.60 +/-0.03 OVER LANDS. PARALLEL WITHIN 0.02 OVER FULL LENGTH.
4. THROUGH-PLANE THERMAL EXPANSION 30E-6 /K (-40 TO 100 C). COMPRESSIVE MODULUS 9.5 GPa.
5. KEY NOTCH SITS ON THE FIXTURE PIN. PLATES BUILD ONE WAY ROUND ONLY.
6. BLANK-FACED PLATES BP-220-14-1 (FIRST) AND -2 (LAST) SAME THICKNESS AND SEAL PATTERN.
7. NO LOOSE FIBRE OR FLASH ABOVE LAND PLANE.  MAX FLASH 0.01.
8. RECEIVING: MEASURE THICKNESS AT SIX POINTS PER QP-07.
KINZIE STACK SERVICE CO.  -  CHICAGO, IL
BIPOLAR PLATE, 220 cm2, LIQUID COOLED
DWG  BP-220-14
REV  B
DRAWN  J. WASHINGTON  2025-10-09
CHK  R. STEPHENS   SHEET 1 OF 1
REV B 2025-10-09  Cathode channel 1.00 -> 1.20, land 1.00 -> 0.80 (ECN-311)
```

## BP-220-14\_revB\_bipolar\_plate.pdf

[Open the file](inputs/BP-220-14_revB_bipolar_plate.pdf) · PDF, 238 KB

1 drawn or scanned page (238 KB).

## BS-084\_revF\_build\_sheet.docx

[Open the file](inputs/BS-084_revF_build_sheet.docx) · Word document, 142 KB

#### BS-084 Build sheet, KR-9 stack, 84 cells

Rev F, 6 June 2025. Owner: K. Peterson, production. Applies to cell plate BP-220-14 rev A and GDL NC-280.

##### 1. Clamping parts

| **Item** | **Part**                                           | **Per stack** | **Remarks**                                |
|----------|----------------------------------------------------|---------------|--------------------------------------------|
| 1        | End plate EP-084-03 (free end, with recesses)      | 1             | 6061-T6, 25.4 thick                        |
| 2        | End plate EP-084-04 (port end, plain holes, ports) | 1             | 6061-T6, 25.4 thick                        |
| 3        | Tie rod, M10, 4140                                 | 10            | Nut both ends. Cut to 455                  |
| 4        | Disc spring FR-40x20.4x2.25-Z                      | 40            | Four per rod, alternating, at the free end |
| 5        | Thrust washer 40 x 10.5 x 5.0                      | 10            | Free end, between springs and nut          |
| 6        | Hex nut M10 class 8, ISO 4032, 8.4 high            | 20            |                                            |
| 7        | Flat washer M10                                    | 10            | Port end                                   |
| 8        | Spring guide tube, 20.0 OD x 10.2 ID x 12          | 10            | Hardened                                   |
| 9        | Current collector, insulator plate                 | 2 each        |                                            |
| 10       | Cell seal S14-145                                  | 84            |                                            |

##### 2. Equipment

- Assembly fixture AF-9 with key pin and side rails.

- Stack press, 60 kN, load cell checked to 1 % of reading, swivel upper platen. Ten-leg spider bears on the thrust washers, with wrench access to all nuts. Used for lift-off checks and teardown. About two hours a day are free at the present build rate.

- Torque wrench TW-11, 2 to 20 N·m.

- Acceptance stand 2, leak bench LB-1.

- Depth micrometer, 150 mm inside caliper.

##### 3. Assembly

1.  Fit the port end plate, insulator and collector on the fixture. Place the first plate with the key notch on the pin.

2.  Build the cells in order. Check that every seal lies in its groove.

3.  Fit the last plate, collector, insulator and free end plate. Fit tie rods, springs, washers and nuts. Oil the rod threads lightly.

4.  Snug all nuts by hand.

5.  Tighten in three passes, 1.5, 3.0 and 4.2 N·m. Work from the middle pair of rods outward, side to side.

6.  Check that the end plates are parallel within 0.25 mm at the four corners. Adjust nuts as needed to bring them parallel.

7.  QA lift-off check on the press. Record the clamp load.

##### 4. After assembly

| **Step** | **Operation**                                                                               | **Time**   | **Record** |
|----------|---------------------------------------------------------------------------------------------|------------|------------|
| A        | Acceptance run on stand 2. Humidified gas, stack at 66 C, stepped load, operating pressures | 24 h       | AR-form    |
| B        | Cool to room temperature on the stand, vent, disconnect                                     | 3 h        |            |
| C        | Leak test on LB-1, all three circuits at 0.10 MPa                                           | 40 min     | LT-form    |
| D        | Mark nuts with witness paint. Nuts are not touched after this                               | 5 min      | Photo      |
| E        | Fit to enclosure, seal enclosure, ship                                                      | half a day | Traveler   |

##### 5. Free end plate, for reference

(picture)

##### 6. Changes

| **Rev** | **Date**   | **Change**                                      |
|---------|------------|-------------------------------------------------|
| D       | 2024-02-19 | Torque 3.6 to 4.2 N·m after leak returns        |
| E       | 2024-11-04 | QA lift-off check added at step 7               |
| F       | 2025-06-06 | Acceptance run 16 h to 24 h at customer request |

## FT-26-01\_freezer\_trial\_2026-01-22.csv

[Open the file](inputs/FT-26-01_freezer_trial_2026-01-22.csv) · CSV table, 17 KB

| # FT-26-01  Freezer trial | Stockyards Cold Storage | Bay 6 | 22 Jan 2026. Unit KR9-0147 (84-cell stack | 4140 tie rods). Logged by O. Hawkins |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| # All temperatures deg C. T\_core = thermocouple bonded in plate 42. T\_rod\_1..4 = tie rods 2 | 4 | 7 | 9 at mid length. Unit parked in the freezer overnight before start. |   |   |   |   |   |   |   |
| # T\_rod\_3 connector came loose during the morning and was refitted at the break. |   |   |   |   |   |   |   |   |   |   |
| time | T\_ambient | T\_cool\_in | T\_cool\_out | T\_core | T\_rod\_1 | T\_rod\_2 | T\_rod\_3 | T\_rod\_4 | T\_enclosure\_air | stack\_A |
| 2026-01-22 05:00 | -28.4 | -28.2 | -28.3 | -27.9 | -29.2 | -27.7 | -26.9 | -28.2 | -27.9 | 0 |
| 2026-01-22 05:02 | -28.0 | -28.4 | -28.3 | -28.0 | -29.0 | -27.5 | -26.7 | -28.6 | -27.3 | 0 |
| 2026-01-22 05:04 | -27.6 | -28.0 | -28.4 | -28.0 | -28.8 | -27.8 | -27.3 | -28.4 | -27.5 | 0 |
| 2026-01-22 05:06 | -28.2 | -28.3 | -28.5 | -28.2 | -28.8 | -27.3 | -26.9 | -28.2 | -27.9 | 0 |
| 2026-01-22 05:08 | -28.6 | -27.7 | -28.0 | -27.7 | -29.2 | -27.7 | -27.0 | -28.4 | -27.5 | 0 |
| 2026-01-22 05:10 | -27.8 | -28.0 | -28.1 | -27.8 | -29.2 | -27.7 | -26.7 | -28.3 | -28.0 | 0 |
| 2026-01-22 05:12 | -28.1 | -28.3 | -28.4 | -27.9 | -28.9 | -27.7 | -26.8 | -28.8 | -28.2 | 0 |
| 2026-01-22 05:14 | -28.0 | -28.1 | -28.1 | -27.9 | -28.9 | -27.3 | -27.0 | -28.6 | -27.3 | 0 |
| 2026-01-22 05:16 | -27.5 | -28.0 | -28.1 | -27.9 | -28.8 | -27.6 | -26.9 | -28.4 | -28.1 | 0 |
| 2026-01-22 05:18 | -28.1 | -28.1 | -28.1 | -27.8 | -29.0 | -27.5 | -26.8 | -28.2 | -27.3 | 0 |
| 2026-01-22 05:20 | -28.1 | -28.3 | -28.4 | -28.1 | -28.9 | -27.6 | -26.7 | -28.3 | -28.1 | 0 |
| 2026-01-22 05:22 | -27.3 | -28.0 | -28.2 | -27.9 | -28.7 | -27.6 | -26.9 | -28.4 | -27.8 | 0 |
| 2026-01-22 05:24 | -27.0 | -28.4 | -28.7 | -28.2 | -28.7 | -27.5 | -26.9 | -28.3 | -28.0 | 0 |
| 2026-01-22 05:26 | -28.3 | -28.1 | -28.3 | -28.0 | -28.8 | -27.7 | -27.1 | -28.4 | -27.8 | 0 |
| 2026-01-22 05:28 | -27.3 | -28.3 | -28.6 | -28.2 | -28.9 | -27.6 | -27.0 | -28.3 | -28.3 | 0 |
| 2026-01-22 05:30 | -28.1 | -6.2 | -6.3 | -6.1 | -28.0 | -26.9 | -26.5 | -27.5 | -27.4 | 25 |
| 2026-01-22 05:32 | -28.0 | 10.8 | 10.5 | 11.0 | -27.3 | -26.7 | -26.3 | -27.0 | -26.5 | 25 |
| 2026-01-22 05:34 | -28.2 | 23.9 | 23.5 | 24.0 | -27.0 | -25.9 | -24.8 | -26.5 | -25.3 | 25 |
| 2026-01-22 05:36 | -28.1 | 33.5 | 33.3 | 33.7 | -26.6 | -24.9 | -24.4 | -25.7 | -24.5 | 25 |
| 2026-01-22 05:38 | -28.0 | 41.2 | 41.2 | 41.4 | -25.6 | -24.4 | -23.7 | -25.0 | -23.1 | 135 |
| 2026-01-22 05:40 | -28.3 | 46.9 | 46.7 | 47.1 | -24.9 | -23.7 | -23.0 | -24.0 | -22.1 | 147 |
| 2026-01-22 05:42 | -28.0 | 51.5 | 51.6 | 51.8 | -24.5 | -22.4 | -21.9 | -23.3 | -21.2 | 102 |
| 2026-01-22 05:44 | -27.7 | 55.0 | 54.9 | 55.1 | -23.3 | -22.0 | -21.3 | -22.6 | -19.9 | 103 |
| 2026-01-22 05:46 | -28.7 | 53.5 | 57.2 | 57.6 | -22.7 | -21.2 | -20.4 | -21.8 | -19.1 | 82 |
| 2026-01-22 05:48 | -27.9 | 55.5 | 59.1 | 59.6 | -21.6 | -20.4 | -19.2 | -20.8 | -17.9 | 107 |
| 2026-01-22 05:50 | -28.3 | 56.8 | 60.7 | 61.0 | -20.7 | -19.3 | -18.7 | -19.8 | -17.1 | 81 |
| 2026-01-22 05:52 | -27.9 | 58.5 | 62.2 | 62.5 | -19.8 | -18.7 | -17.5 | -18.9 | -16.5 | 92 |
| 2026-01-22 05:54 | -28.4 | 59.0 | 62.8 | 63.1 | -19.0 | -17.7 | -16.7 | -18.5 | -16.1 | 79 |
| 2026-01-22 05:56 | -28.3 | 59.9 | 63.9 | 64.0 | -17.9 | -16.8 | -16.3 | -17.7 | -15.4 | 137 |
| 2026-01-22 05:58 | -27.4 | 60.7 | 64.7 | 64.7 | -17.2 | -15.9 | -15.4 | -16.6 | -14.9 | 141 |
| 2026-01-22 06:00 | -27.4 | 60.8 | 64.4 | 64.8 | -16.8 | -14.9 | -14.4 | -16.3 | -14.4 | 127 |
| 2026-01-22 06:02 | -28.1 | 60.9 | 64.7 | 65.0 | -15.7 | -14.3 | -13.9 | -15.1 | -13.2 | 129 |
| 2026-01-22 06:04 | -27.6 | 61.3 | 65.2 | 65.4 | -14.8 | -13.8 | -13.1 | -14.7 | -13.6 | 135 |
| 2026-01-22 06:06 | -28.5 | 61.4 | 65.1 | 65.4 | -14.7 | -13.4 | -12.7 | -14.0 | -12.6 | 122 |
| 2026-01-22 06:08 | -27.9 | 61.3 | 65.0 | 65.4 | -13.9 | -12.5 | -11.7 | -13.0 | -13.4 | 132 |
| 2026-01-22 06:10 | -27.8 | 61.5 | 65.6 | 65.8 | -13.4 | -12.0 | -11.4 | -12.7 | -12.6 | 179 |
| 2026-01-22 06:12 | -28.6 | 62.0 | 65.7 | 66.0 | -12.8 | -11.4 | -11.1 | -12.3 | -12.4 | 164 |
| 2026-01-22 06:14 | -27.6 | 61.7 | 65.6 | 65.9 | -12.2 | -11.2 | -10.1 | -12.0 | -11.6 | 164 |
| 2026-01-22 06:16 | -28.3 | 62.1 | 65.8 | 66.1 | -11.9 | -10.5 | -10.1 | -11.3 | -11.6 | 164 |
| 2026-01-22 06:18 | -28.4 | 62.1 | 65.7 | 66.1 | -11.5 | -10.2 | -9.3 | -11.1 | -11.1 | 152 |
| 2026-01-22 06:20 | -28.2 | 62.1 | 65.9 | 66.2 | -11.2 | -9.6 | -9.2 | -10.7 | -11.5 | 167 |
| 2026-01-22 06:22 | -28.0 | 62.2 | 65.9 | 66.2 | -10.8 | -9.5 | -8.8 | -10.7 | -11.2 | 158 |
| 2026-01-22 06:24 | -26.9 | 62.2 | 65.9 | 66.1 | -10.5 | -9.3 | -7.8 | -9.7 | -10.8 | 60 |
| 2026-01-22 06:26 | -27.3 | 62.1 | 66.0 | 66.2 | -9.7 | -8.8 | -8.3 | -9.7 | -10.6 | 61 |
| 2026-01-22 06:28 | -27.5 | 61.9 | 65.8 | 66.1 | -9.7 | -8.4 | -8.0 | -8.9 | -10.8 | 71 |
| 2026-01-22 06:30 | -28.0 | 62.1 | 66.1 | 66.2 | -9.4 | -8.5 | -7.4 | -9.2 | -10.0 | 45 |
| 2026-01-22 06:32 | -28.0 | 62.1 | 65.9 | 66.1 | -9.5 | -8.3 | -7.0 | -8.8 | -10.5 | 73 |
| 2026-01-22 06:34 | -27.9 | 61.9 | 65.8 | 66.1 | -8.9 | -7.9 | -7.4 | -8.6 | -10.3 | 71 |
| 2026-01-22 06:36 | -28.0 | 62.1 | 66.1 | 66.2 | -8.7 | -7.7 | -6.9 | -8.1 | -9.9 | 54 |
| 2026-01-22 06:38 | -28.0 | 61.7 | 65.5 | 65.9 | -8.7 | -7.5 | -6.8 | -8.3 | -9.5 | 94 |
| 2026-01-22 06:40 | -28.1 | 62.3 | 66.1 | 66.4 | -8.8 | -7.6 | -6.9 | -8.0 | -10.3 | 115 |
| 2026-01-22 06:42 | -27.9 | 61.9 | 65.8 | 66.2 | -8.5 | -7.2 | -6.6 | -7.8 | -10.2 | 98 |
| 2026-01-22 06:44 | -28.3 | 62.1 | 65.9 | 66.3 | -8.4 | -7.1 | -6.5 | -7.7 | -9.9 | 104 |
| 2026-01-22 06:46 | -27.4 | 62.0 | 65.6 | 66.1 | -8.1 | -6.9 | -6.1 | -7.4 | -10.1 | 115 |
| 2026-01-22 06:48 | -28.1 | 62.1 | 65.9 | 66.2 | -7.9 | -6.3 | -6.3 | -7.6 | -9.8 | 108 |
| 2026-01-22 06:50 | -27.8 | 62.1 | 66.0 | 66.3 | -7.7 | -6.6 | -6.0 | -7.0 | -9.8 | 117 |

… (185 more rows in the original file)

## FoxRiver\_FR-25\_disc\_spring\_stock\_list.xlsx

[Open the file](inputs/FoxRiver_FR-25_disc_spring_stock_list.xlsx) · Excel workbook, 9 KB

**Sheet: Single discs**

| FOX RIVER DISC SPRING CO.   Aurora, IL        Stock list FR-25, effective 1 October 2025 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dimensions to DIN EN 16983 (formerly DIN 2093), groups 1 and 2, no contact flats. Spring steel 51CrV4. Loads are calculated for one disc, N. Deflection s in mm. h0 = l0 - t. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part no. | Series | De mm | Di mm | t mm | l0 mm | h0 mm | s at 0.25 h0 | F at 0.25 h0, N | s at 0.50 h0 | F at 0.50 h0, N | s at 0.75 h0 | F at 0.75 h0, N | s at 1.00 h0 | F at 1.00 h0, N | g each |
| FR-12.5x6.2x0.7 | A | 12.5 | 6.2 | 0.7 | 1 | 0.3 | 0.075 | 239 | 0.15 | 455 | 0.225 | 660 | 0.3 | 855 | 0.5 |
| FR-12.5x6.2x0.5 | B | 12.5 | 6.2 | 0.5 | 0.85 | 0.35 | 0.087 | 120 | 0.175 | 215 | 0.262 | 293 | 0.35 | 365 | 0.4 |
| FR-16x8.2x0.9 | A | 16 | 8.2 | 0.9 | 1.25 | 0.35 | 0.087 | 365 | 0.175 | 695 | 0.262 | 1015 | 0.35 | 1320 | 1 |
| FR-16x8.2x0.6 | B | 16 | 8.2 | 0.6 | 1.05 | 0.45 | 0.113 | 172 | 0.225 | 305 | 0.338 | 410 | 0.45 | 505 | 0.7 |
| FR-18x9.2x1 | A | 18 | 9.2 | 1 | 1.4 | 0.4 | 0.1 | 450 | 0.2 | 865 | 0.3 | 1255 | 0.4 | 1630 | 1.5 |
| FR-18x9.2x0.7 | B | 18 | 9.2 | 0.7 | 1.2 | 0.5 | 0.125 | 233 | 0.25 | 415 | 0.375 | 565 | 0.5 | 700 | 1 |
| FR-20x10.2x1.1 | A | 20 | 10.2 | 1.1 | 1.55 | 0.45 | 0.113 | 550 | 0.225 | 1050 | 0.338 | 1520 | 0.45 | 1975 | 2 |
| FR-20x10.2x0.8 | B | 20 | 10.2 | 0.8 | 1.35 | 0.55 | 0.138 | 305 | 0.275 | 545 | 0.413 | 750 | 0.55 | 930 | 1.5 |
| FR-22.5x11.2x1.25 | A | 22.5 | 11.2 | 1.25 | 1.75 | 0.5 | 0.125 | 695 | 0.25 | 1330 | 0.375 | 1930 | 0.5 | 2510 | 2.9 |
| FR-22.5x11.2x0.8 | B | 22.5 | 11.2 | 0.8 | 1.45 | 0.65 | 0.163 | 305 | 0.325 | 535 | 0.488 | 705 | 0.65 | 855 | 1.9 |
| FR-25x12.2x1.5 | A | 25 | 12.2 | 1.5 | 2.05 | 0.55 | 0.138 | 1040 | 0.275 | 2005 | 0.413 | 2925 | 0.55 | 3820 | 4.4 |
| FR-25x12.2x0.9 | B | 25 | 12.2 | 0.9 | 1.6 | 0.7 | 0.175 | 365 | 0.35 | 645 | 0.525 | 860 | 0.7 | 1050 | 2.6 |
| FR-28x14.2x1.5 | A | 28 | 14.2 | 1.5 | 2.15 | 0.65 | 0.163 | 1035 | 0.325 | 1970 | 0.488 | 2840 | 0.65 | 3680 | 5.4 |
| FR-28x14.2x1 | B | 28 | 14.2 | 1 | 1.8 | 0.8 | 0.2 | 475 | 0.4 | 830 | 0.6 | 1105 | 0.8 | 1340 | 3.6 |
| FR-31.5x16.3x1.75 | A | 31.5 | 16.3 | 1.75 | 2.45 | 0.7 | 0.175 | 1390 | 0.35 | 2670 | 0.525 | 3870 | 0.7 | 5035 | 7.8 |
| FR-31.5x16.3x1.25 | B | 31.5 | 16.3 | 1.25 | 2.15 | 0.9 | 0.225 | 790 | 0.45 | 1410 | 0.675 | 1915 | 0.9 | 2360 | 5.6 |
| FR-35.5x18.3x2 | A | 35.5 | 18.3 | 2 | 2.8 | 0.8 | 0.2 | 1865 | 0.4 | 3575 | 0.6 | 5185 | 0.8 | 6745 | 11.4 |
| FR-35.5x18.3x1.25 | B | 35.5 | 18.3 | 1.25 | 2.25 | 1 | 0.25 | 730 | 0.5 | 1275 | 0.75 | 1700 | 1 | 2060 | 7.1 |
| FR-40x20.4x2.25 | A | 40 | 20.4 | 2.25 | 3.15 | 0.9 | 0.225 | 2335 | 0.45 | 4480 | 0.675 | 6500 | 0.9 | 8455 | 16.4 |
| FR-40x20.4x1.5 | B | 40 | 20.4 | 1.5 | 2.65 | 1.15 | 0.287 | 1110 | 0.575 | 1955 | 0.862 | 2620 | 1.15 | 3200 | 10.9 |
| FR-45x22.4x2.5 | A | 45 | 22.4 | 2.5 | 3.5 | 1 | 0.25 | 2775 | 0.5 | 5320 | 0.75 | 7715 | 1 | 10035 | 23.5 |
| FR-45x22.4x1.75 | B | 45 | 22.4 | 1.75 | 3.05 | 1.3 | 0.325 | 1525 | 0.65 | 2700 | 0.975 | 3645 | 1.3 | 4475 | 16.4 |
| FR-50x25.4x3 | A | 50 | 25.4 | 3 | 4.1 | 1.1 | 0.275 | 4255 | 0.55 | 8215 | 0.825 | 11975 | 1.1 | 15640 | 34.3 |
| FR-50x25.4x2 | B | 50 | 25.4 | 2 | 3.4 | 1.4 | 0.35 | 1950 | 0.7 | 3490 | 1.05 | 4760 | 1.4 | 5900 | 22.9 |
| FR-56x28.5x3 | A | 56 | 28.5 | 3 | 4.3 | 1.3 | 0.325 | 4140 | 0.65 | 7895 | 0.975 | 11390 | 1.3 | 14750 | 43 |
| FR-56x28.5x2 | B | 56 | 28.5 | 2 | 3.6 | 1.6 | 0.4 | 1910 | 0.8 | 3335 | 1.2 | 4440 | 1.6 | 5380 | 28.7 |

… (more columns in the original file)

**Sheet: Use notes**

| Subject | Note |
|---|---|
| Deflection | Do not plan to work a disc beyond 0.75 h0. Preload to at least 0.15 h0. |
| Load tolerance, single disc at 0.75 h0 | t below 1.25 mm: +25 / -7.5 %.   t 1.25 to 3.0 mm: +15 / -7.5 %.   t above 3.0 mm: +10 / -5 %. |
| Column of single discs (alternating) | Deflections add. Load is that of one disc. Friction at the edges: up to 2.5 % either side of the calculated load. |
| Nested discs (parallel) | Loads add. Friction: up to 5 % for two nested, 7.5 % for three. |
| Free length tolerance of a column | +/-0.10 mm on l0 per disc, t 1.25 to 2 mm. |
| Finish suffix | -P zinc phosphate and oil (stock).  -Z zinc electroplated and passivated, 8 micron (stock).  -M mechanically plated zinc, 8 micron (3 weeks).  -S 17-7PH stainless, plain; loads 0.96 x steel (5 weeks, 3.1 x price). |
| Hardness | 42 to 52 HRC, steel and 17-7PH. |
| Minimum order | 50 discs per size and finish. |
| Temperature | 51CrV4: to 100 C with less than 3 % relaxation at 0.75 h0. Suitable to -40 C. |

## MIS-2216\_revC\_module\_interface.pdf

[Open the file](inputs/MIS-2216_revC_module_interface.pdf) · PDF, 8 KB

```
--- page 1 of 2 ---
MIS-2216 rev C    2 March 2026    Kinzie Stack Service Co.    Uncontrolled when printed
Page 1
KINZIE STACK SERVICE CO.
MIS-2216   Module interface and design requirements
KR-9 replacement stack, 96 cells
Customer
Stockyards Cold Storage LLC, Chicago (41 reach trucks, two freezer buildings)
Revision
C, 2 March 2026. Prepared by F. Kaplan, program manager. Approved by T. Gonzalez.
Supersedes
Rev B, 12 January 2026 (cell count was 92)
1. Scope and wording
This document fixes what the 96-cell replacement stack must fit and withstand. The stack goes into the existing KR-9
power unit enclosure in place of the 84-cell stack. The enclosure tooling, the manifold block and the cell plate are
released and will not change. "Shall" is binding. "Should" is a preference that may be set aside with a stated reason.
2. Envelope
Ref
Item
Requirement
2.1
Overall length
Shall not exceed 487.0 mm as clamped at 20 C, measured between the outermost points at each
end, including nuts and rod ends. Beyond 487 the end cover touches.
2.2
End plate outline
Shall be within 240 wide x 312 high. The present 240 x 310 outline fits the handling frame.
2.3
Tie rods
Ten M10, outside the cell plates. Centres at x = +/-95.0 and y = 0, +/-62.0, +/-124.0. The assembly
fixture and the press spider are built to this pattern. Shall not change.
2.4
Mounting
The port end plate bolts to the enclosure frame. The other end is free and rests on two rollers. Port
end plate shall have M8 x 1.25 tapped holes, 16 deep, two in the top edge and two in the bottom
edge, at x = +/-70, mid-thickness.
2.5
Reach truck
counterweight
Unit service weight shall be 1,180 lb minimum (truck data plate). The present unit carries 71 kg of
steel ballast, in pieces from 2 to 12 kg, to reach it. There is no maximum below 1,310 lb.
3. Cell stack
Component
Number
Thickness mm
Notes
Plates, BP-220-14 rev B (incl. first and last
blank-faced)
97
3.60 nominal
Lot B2602 received, see QP-07 record
Gas diffusion layer, NC-235
192
See supplier
sheet
One each side of every membrane, 110 x 200. The
same grade on both sides
Catalyst coated membrane, CCM-15
96
0.030
15 micron reinforced membrane plus both
electrodes. Membrane swells 12 % in thickness from
dry to wet. Delivered and assembled dry
Cell seal, Addison S14 family
96
See supplier
sheet
One per cell, seated in the grooves of the two facing
plates. Bead height to be selected
Current collector, CC-220-02
2
2.0
Outside first and last plate
Insulator plate, IP-220-02
2
10.0
Between collector and end plate
Cells build in one orientation. Anode faces look toward the free (spring) end of the stack. Key notches are at the top.
4. Clamping system
Ref
Requirement
4.1
Contact pressure on the gas diffusion layer shall stay inside the supplier's limits, on both the anode and the cathode side, at
every state in section 5 marked "contact", from first use to 15,000 run hours.
4.2
Seal squeeze shall stay inside the supplier's working range over the same states and life.
4.3
Tie rods shall be sprung. Disc springs shall be from the Fox River stock list.
4.4
End plate bow shall not exceed 0.060 mm at the highest clamp load, taken at the centre of the plate relative to the tie rod lines x
= +/-95. Both end plates.

--- page 2 of 2 ---
MIS-2216 rev C    2 March 2026    Kinzie Stack Service Co.    Uncontrolled when printed
Page 2
Ref
Requirement
4.5
The enclosure is sealed at shipment. No adjustment of the clamp in the field for the life of the stack.
4.6
Live parts (cell plates, collectors) shall have 8 mm clear air to clamping hardware and end plates, or an insulating part between.
4.7
Stocked parts and stocked materials should be used where they meet this document.
4.8
Metal end plates shall not be wetted by coolant, hydrogen or process air. Ports pass through PPS inserts.
5. Operating states
Pressures are gauge. The enclosed area at each cell is everything inside the seal centrelines.
State
Stack temperature
H2 MPa
Air MPa
Coolant
MPa
Applies to
S1   Clamped at the bench
20 C
0
0
0
contact, seal
S2   Leak test
20 C
0.100
0.100
0.100
seal only
S3   Running, ambient -28 to +40 C
up to 66 C
0.070
0.055
0.070
contact, seal
S4   Just stopped, vented
as S3
0
0
0
contact, seal
S5   Cold start after parking overnight in the
freezer
-28 C, all parts
0.070
0.055
0.070
contact, seal
Temperatures of the clamping hardware in service: see freezer trial record FT-26-01. The enclosure and its ventilation
are the same for the new stack. In a 40 C ambient the rods run at about 49 C.
6. Ports in the port end plate
All six ports are at the port end. The free end plate has no ports. Bores are through, concentric with the plate manifolds
(manifold centres on drawing BP-220-14).
Service
Bore for insert, mm
Seat
Air in, air out
32.0 H8
Flat, outer face, 44 dia clear
Coolant in, coolant out
28.0 H8
Flat, outer face, 36 dia clear
Hydrogen in, hydrogen out
20.0 H8
Flat, outer face, 28 dia clear
7. Production
First article 20 April 2026. 41 stacks, then about 60 a year. Assembly, acceptance run and leak test follow BS-084 until
a 96-cell build sheet is issued.
8. Reference documents
BP-220-14 rev B; BS-084 rev F; QP-07 lot B2602; FT-26-01; Norwood NC-235 data sheet; Addison S14 data sheet;
Fox River FR-25 stock list; stock and materials list of 4 March 2026.
```

## Norwood\_NC-235\_data\_sheet.pdf

[Open the file](inputs/Norwood_NC-235_data_sheet.pdf) · PDF, 48 KB

```
TDS-235 issue 6    Norwood Carbon Media
Page 1
NORWOOD CARBON MEDIA  |  NC-235
Wet-proofed carbon paper with microporous layer, for liquid cooled PEM stacks. Technical data sheet TDS-235, issue
6, September 2025. Typical values unless marked as limits.
General
Property
Value
Method
Thickness at 0.025 MPa
0.235 +/-0.012 mm (lot mean +/-0.004)
ASTM D645
Areal weight
98 g/m2
ASTM D646
Through-plane permeability at 1 MPa
1.6e-12 m2
Gurley, converted
Electrical resistance, in plane
5.9 mOhm cm
Four point
Thickness under pressure, 23 C
Pressure MPa
0.025
0.1
0.25
0.5
0.75
1
1.25
1.5
1.75
2
2.5
First loading, mm
0.2350
0.2260
0.2160
0.2060
0.1995
0.1945
0.1905
0.1870
0.1840
0.1815
0.1775
Unloading from 2.0
MPa, mm
0.1892
0.1868
0.1852
0.1840
0.1830
0.1822
0.1815
All pressures in this sheet are for samples pressed between flat platens, 25 cm2, full-face contact.
Contact resistance, NC-235 to moulded graphite plate, each interface
Pressure MPa
0.25
0.5
0.75
1.0
1.25
1.5
2.0
mOhm cm2
14.8
8.9
6.4
5.0
4.4
4.0
3.5
Working limits
Limit
Value
Reason
Minimum contact pressure
1.0 MPa
Below this the contact resistance rises quickly and varies
from cell to cell
Maximum contact pressure, membranes of 20
micron or less
2.0 MPa
Above this fibres break at the rib edge and can pierce the
membrane
Maximum contact pressure, membranes above 20
micron
2.6 MPa
As above
Permanent loss of thickness under steady load
Held at 1.5 MPa, 80 C, 100 % relative humidity, with wet and dry gas exchanged every 6 h. Loss is per layer,
measured under load, after the elastic compression of first loading. Mean of five samples. Between 1.0 and 2.0 MPa
the result changes by less than 8 %.
Hours
1
3
10
30
100
300
1,000
Loss, micron
4.0
4.7
5.5
6.2
7.0
7.7
8.5
The test ended at 1,000 h. Norwood Carbon Media gives no warranty for a particular application.
```

## QP-07\_plate\_receiving\_lot\_B2602.csv

[Open the file](inputs/QP-07_plate_receiving_lot_B2602.csv) · CSV table, 7 KB

| # QP-07 receiving record. Part BP-220-14 rev B. Lot B2602 | 104 pcs. Micrometer M-31 (cal due 2026-08). Thickness over lands | mm | 20 C |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| # Points t1 t2 t3 at y = +140 (x = -60 | 0 | +60). Points t4 t5 t6 at y = -140 (x = -60 | 0 | +60). Drawing axes. |   |   |   |   |   |   |
| serial | date | insp | t1 | t2 | t3 | t4 | t5 | t6 | disposition | remark |
| B2602-001 | 2026-02-24 | RS | 3.625 | 3.624 | 3.626 | 3.613 | 3.612 | 3.614 | ACCEPT |   |
| B2602-002 | 2026-02-24 | RS | 3.628 | 3.630 | 3.630 | 3.620 | 3.617 | 3.621 | ACCEPT |   |
| B2602-003 | 2026-02-24 | RS | 3.625 | 3.623 | 3.626 | 3.617 | 3.616 | 3.616 | ACCEPT |   |
| B2602-004 | 2026-02-24 | RS | 3.624 | 3.625 | 3.624 | 3.613 | 3.613 | 3.616 | ACCEPT |   |
| B2602-005 | 2026-02-24 | RS | 3.625 | 3.627 | 3.626 | 3.617 | 3.616 | 3.616 | ACCEPT |   |
| B2602-006 | 2026-02-24 | RS | 3.630 | 3.628 | 3.628 | 3.618 | 3.617 | 3.617 | ACCEPT |   |
| B2602-007 | 2026-02-24 | RS | 3.625 | 3.624 | 3.624 | 3.613 | 3.613 | 3.615 | ACCEPT |   |
| B2602-008 | 2026-02-24 | RS | 3.630 | 3.630 | 3.628 | 3.617 | 3.615 | 3.618 | ACCEPT |   |
| B2602-009 | 2026-02-24 | RS | 3.630 | 3.630 | 3.630 | 3.620 | 3.620 | 3.620 | ACCEPT |   |
| B2602-010 | 2026-02-24 | RS | 3.625 | 3.622 | 3.626 | 3.614 | 3.616 | 3.615 | ACCEPT |   |
| B2602-011 | 2026-02-24 | RS | 3.626 | 3.627 | 3.626 | 3.614 | 3.615 | 3.614 | ACCEPT |   |
| B2602-012 | 2026-02-24 | RS | 3.625 | 3.627 | 3.627 | 3.615 | 3.613 | 3.615 | ACCEPT |   |
| B2602-013 | 2026-02-24 | RS | 3.625 | 3.624 | 3.626 | 3.616 | 3.615 | 3.615 | ACCEPT |   |
| B2602-014 | 2026-02-24 | RS | 3.628 | 3.630 | 3.629 | 3.617 | 3.616 | 3.616 | ACCEPT |   |
| B2602-015 | 2026-02-24 | RS | 3.625 | 3.626 | 3.625 | 3.614 | 3.614 | 3.613 | ACCEPT |   |
| B2602-016 | 2026-02-24 | RS | 3.629 | 3.629 | 3.629 | 3.617 | 3.616 | 3.619 | ACCEPT |   |
| B2602-017 | 2026-02-24 | RS | 3.627 | 3.625 | 3.625 | 3.615 | 3.615 | 3.614 | ACCEPT |   |
| B2602-018 | 2026-02-24 | RS | 3.655 | 3.656 | 3.657 | 3.646 | 3.646 | 3.645 | REJECT | over thickness |
| B2602-019 | 2026-02-24 | RS | 3.622 | 3.623 | 3.623 | 3.614 | 3.616 | 3.614 | ACCEPT |   |
| B2602-020 | 2026-02-24 | RS | 3.626 | 3.626 | 3.626 | 3.618 | 3.618 | 3.616 | ACCEPT |   |
| B2602-021 | 2026-02-24 | RS | 3.626 | 3.625 | 3.624 | 3.613 | 3.612 | 3.614 | ACCEPT |   |
| B2602-022 | 2026-02-24 | RS | 3.629 | 3.627 | 3.627 | 3.616 | 3.616 | 3.617 | ACCEPT |   |
| B2602-023 | 2026-02-24 | RS | 3.627 | 3.626 | 3.627 | 3.617 | 3.616 | 3.618 | ACCEPT |   |
| B2602-024 | 2026-02-24 | RS | 3.626 | 3.626 | 3.626 | 3.619 | 3.618 | 3.617 | ACCEPT |   |
| B2602-025 | 2026-02-24 | RS | 3.626 | 3.627 | 3.627 | 3.615 | 3.614 | 3.615 | ACCEPT |   |
| B2602-026 | 2026-02-24 | RS | 3.621 | 3.621 | 3.622 | 3.613 | 3.612 | 3.614 | ACCEPT |   |
| B2602-027 | 2026-02-24 | RS | 3.623 | 3.624 | 3.622 | 3.613 | 3.611 | 3.612 | ACCEPT |   |
| B2602-028 | 2026-02-24 | RS | 3.624 | 3.624 | 3.624 | 3.613 | 3.614 | 3.612 | ACCEPT |   |
| B2602-029 | 2026-02-24 | RS | 3.622 | 3.621 | 3.623 | 3.613 | 3.614 | 3.615 | ACCEPT |   |
| B2602-030 | 2026-02-24 | RS | 3.623 | 3.622 | 3.625 | 3.611 | 3.611 | 3.609 | ACCEPT |   |
| B2602-031 | 2026-02-24 | RS | 3.624 | 3.622 | 3.625 | 3.611 | 3.612 | 3.610 | ACCEPT |   |
| B2602-032 | 2026-02-24 | RS | 3.622 | 3.621 | 3.620 | 3.612 | 3.612 | 3.613 | ACCEPT |   |
| B2602-033 | 2026-02-24 | RS | 3.627 | 3.627 | 3.627 | 3.616 | 3.616 | 3.615 | ACCEPT |   |
| B2602-034 | 2026-02-24 | RS | 3.626 | 3.625 | 3.628 | 3.616 | 3.616 | 3.613 | ACCEPT |   |
| B2602-035 | 2026-02-24 | RS | 3.622 | 3.622 | 3.624 | 3.614 | 3.613 | 3.612 | ACCEPT |   |
| B2602-036 | 2026-02-24 | RS | 3.629 | 3.626 | 3.627 | 3.619 | 3.618 | 3.617 | ACCEPT |   |
| B2602-037 | 2026-02-24 | RS | 3.625 | 3.625 | 3.626 | 3.615 | 3.613 | 3.614 | ACCEPT |   |
| B2602-038 | 2026-02-24 | RS | 3.624 | 3.624 | 3.625 | 3.612 | 3.612 | 3.611 | ACCEPT |   |
| B2602-039 | 2026-02-24 | RS | 3.625 | 3.626 | 3.625 | 3.612 | 3.613 | 3.612 | ACCEPT |   |
| B2602-040 | 2026-02-24 | RS | 3.625 | 3.625 | 3.624 | 3.610 | 3.611 | 3.610 | ACCEPT |   |
| B2602-041 | 2026-02-24 | RS | 3.627 | 3.627 | 3.627 | 3.614 | 3.613 | 3.613 | ACCEPT |   |
| B2602-042 | 2026-02-24 | RS | 3.624 | 3.623 | 3.623 | 3.612 | 3.612 | 3.611 | ACCEPT |   |
| B2602-043 | 2026-02-24 | RS | 3.622 | 3.620 | 3.622 | 3.611 | 3.611 | 3.612 | ACCEPT |   |
| B2602-044 | 2026-02-24 | RS | 3.619 | 3.621 | 3.621 | 3.611 | 3.610 | 3.611 | ACCEPT |   |
| B2602-045 | 2026-02-24 | RS | 3.629 | 3.629 | 3.629 | 3.621 | 3.619 | 3.619 | REJECT | chipped corner at key notch |
| B2602-046 | 2026-02-24 | RS | 3.624 | 3.623 | 3.624 | 3.613 | 3.612 | 3.612 | ACCEPT |   |
| B2602-047 | 2026-02-24 | RS | 3.624 | 3.624 | 3.623 | 3.616 | 3.614 | 3.614 | ACCEPT |   |
| B2602-048 | 2026-02-24 | RS | 3.625 | 3.626 | 3.626 | 3.614 | 3.613 | 3.613 | ACCEPT |   |
| B2602-049 | 2026-02-24 | RS | 3.621 | 3.620 | 3.620 | 3.614 | 3.615 | 3.612 | ACCEPT |   |
| B2602-050 | 2026-02-24 | RS | 3.622 | 3.619 | 3.620 | 3.610 | 3.609 | 3.612 | ACCEPT |   |
| B2602-051 | 2026-02-24 | RS | 3.626 | 3.627 | 3.626 | 3.615 | 3.615 | 3.615 | ACCEPT |   |
| B2602-052 | 2026-02-24 | RS | 3.626 | 3.627 | 3.627 | 3.615 | 3.616 | 3.618 | ACCEPT |   |
| B2602-053 | 2026-02-24 | RS | 3.624 | 3.625 | 3.624 | 3.614 | 3.613 | 3.613 | ACCEPT |   |
| B2602-054 | 2026-02-24 | RS | 3.626 | 3.628 | 3.628 | 3.617 | 3.617 | 3.618 | ACCEPT |   |
| B2602-055 | 2026-02-24 | RS | 3.625 | 3.626 | 3.626 | 3.617 | 3.616 | 3.615 | ACCEPT |   |
| B2602-056 | 2026-02-24 | RS | 3.626 | 3.625 | 3.625 | 3.615 | 3.617 | 3.615 | ACCEPT |   |
| B2602-057 | 2026-02-24 | RS | 3.626 | 3.624 | 3.625 | 3.617 | 3.616 | 3.614 | ACCEPT |   |

… (47 more rows in the original file)

## RE\_KR-9\_96-cell\_clamping.eml

[Open the file](inputs/RE_KR-9_96-cell_clamping.eml) · email, 2 KB

```
From: Kimberly Peterson <kpeterson@kinziestack.com>
To: Tyrone Gonzalez <tgonzalez@kinziestack.com>
Cc: Omar Hawkins <ohawkins@kinziestack.com>, Joan Torres <jtorres@kinziestack.com>, Ronald Stephens <rstephens@kinziestack.com>
Date: Fri, 06 Mar 2026 15:42:10 -0600
Subject: RE: KR-9 96-cell, clamping

Tyrone,

Three points from production for the new design.

1. We have 22 machined end plates left from the 84-cell build (EP-084-03). The outline and rod holes are the same. Recutting the recesses is no trouble. I would like them used. That is about $2,600 of parts already paid for, and they cover the free end of the first 22 stacks. We would make port end plates from the same material to match.

2. We also have 2,610 of the 1.45 seals, enough for 27 stacks. Same outline, so they drop straight into the new plate.

3. I would prefer to stay with the torque wrench. The crew knows the three passes and 4.2 N·m, and if the springs hold about the same load the figure should carry over.

Regards,
Kimberly Peterson
Production Supervisor

-----Original Message-----
From: Omar Hawkins
Sent: Thursday, March 5, 2026 4:18 PM
To: Tyrone Gonzalez
Cc: Kimberly Peterson; Ronald Stephens
Subject: KR-9 96-cell, clamping

Tyrone,

The list of 2025 returns is on the shared drive (returned_units_84-cell_2025.xlsx). Fourteen stacks came back. Nine of them were from freezer trucks, and most of those leaked on a cold start. The load on the rods was well down on every one we checked.

My view is that these stacks leave here too loose. The average at build was 21 kN. For the new stack I would ask for 15 percent more, 24 kN at the bench, so that there is still enough left after the stack settles. The 2024 torque increase helped, and this would finish the job.

I can also confirm that the freezer trial unit was parked overnight in Bay 6 before the log starts, so the first half hour is a fair picture of a cold start.

Regards,
Omar Hawkins
Field Service Manager

-----Original Message-----
From: Joan Torres
Sent: Wednesday, March 4, 2026 9:31 AM
To: Tyrone Gonzalez
Subject: KR-9 96-cell, stock and materials

Tyrone,

The stock and materials list is updated as of this morning. Prices are from quotations received in February. Lincoln Park Precision can cut and grind plate in either steel or aluminum in about eight working days from a released drawing. Plating adds three.

Joan Torres
Purchasing
```

## returned\_units\_84-cell\_2025.xlsx

[Open the file](inputs/returned_units_84-cell_2025.xlsx) · Excel workbook, 6 KB

**Sheet: 84-cell returns**

| KR-9 84-cell stacks returned in 2025. Built to BS-084 rev E/F, GDL NC-280. Clamp load by press lift-off: at build = QA check the same day; at return = before teardown. |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Unit | Run hours | Freezer truck | Build torque N·m | Clamp load at build kN | Stack height lost mm | Clamp load at return kN | Discs cracked (of 40) | Found at teardown |
| KR9-0031 | 3120 | Y | 4.2 | 21.4 | 0.88 | 13.4 | 0 | Hydrogen leak on cold start, clears when warm |
| KR9-0038 | 1870 | Y | 4.2 | 16.2 | 0.85 | 8.3 | 2 | Leak on cold start. Seal beads sound |
| KR9-0044 | 5240 | N | 4.2 | 25.9 | 1.02 | 16.1 | 0 | Dry patches. Carbon fibres pressed into membrane, inlet rows |
| KR9-0052 | 4460 | Y | 4.2 | 18.8 | 0.97 | 8.4 | 0 | Leak on cold start |
| KR9-0057 | 2210 | N | 4.2 | 27.1 | 0.95 | 19.2 | 1 | Two cells shorted through membrane. GDL crushed under cathode lands |
| KR9-0063 | 6890 | Y | 4.2 | 20.3 | 1.03 | 9.9 | 0 | High resistance all cells. Leak below -20 C |
| KR9-0079 | 980 | Y | 4.2 | 14.9 | 0.89 | 6.5 | 3 | Leak on first cold start at customer |
| KR9-0084 | 7350 | N | 4.2 | 23.6 | 1.06 | 13.5 | 0 | Low cells 1-6. GDL crushed under cathode lands |
| KR9-0090 | 3905 | Y | 4.2 | 19.2 | 0.98 | 9.9 | 0 | High resistance, all cells |
| KR9-0101 | 1440 | N | 4.2 | 26.4 | 0.84 | 18.8 | 2 | Shorted cell 51. GDL crushed under cathode lands |
| KR9-0104 | 5610 | Y | 4.2 | 17.3 | 1 | 7.7 | 0 | Leak on cold start |
| KR9-0112 | 2730 | Y | 4.2 | 22.2 | 0.9 | 12.5 | 0 | High resistance, leak on cold start |
| KR9-0118 | 4120 | Y | 4.2 | 15.6 | 0.95 | 6.9 | 1 | Leak on cold start. High resistance |
| KR9-0123 | 6015 | N | 4.2 | 24.8 | 1 | 15.7 | 0 | Pinholes cells 12, 40. GDL crushed under cathode lands |
| Cracked discs: radial cracks from the bore, no flattening or wear. Same cracks found in two new stacks opened for a seal change within a week of build. |   |   |   |   |   |   |   |   |
| NC-280 is discontinued. 96-cell build uses NC-235. |   |   |   |   |   |   |   |   |

## stock\_and\_materials\_2026-03-04.xlsx

[Open the file](inputs/stock_and_materials_2026-03-04.xlsx) · Excel workbook, 9 KB

**Sheet: On hand**

| Item | Description | On hand | Unit | Replacement cost USD | Remarks |
|---|---|---|---|---|---|
| EP-084-03 | End plate, 6061-T6, 25.4 x 240 x 310, 10 rod holes, spring recess 6 deep | 22 | ea | 0 | Machined. Left from KR-9 84-cell build. Standard cost 118.00 |
| S14-145 | Cell seal, bead 1.45, Addison | 2610 | ea | 0 | Same outline as BP-220-14. Bought at 1.12 each |
| S14-135 | Cell seal, bead 1.35, Addison | 0 | ea | 1.18 | Min 1,000. 10 working days |
| S14-125 | Cell seal, bead 1.25, Addison | 40 | ea | 1.18 | Samples. Min 1,000. 10 working days |
| S14-115 | Cell seal, bead 1.15, Addison | 0 | ea | 1.18 | Min 1,000. 10 working days |
| FR-40x20.4x2.25-Z | Disc spring, KR-9 84-cell | 412 | ea | 0 |   |
| TR-M10-B7-3M | Threaded rod M10 x 1.5, ASTM A193 B7, 3 m, plain | 14 | length | 31.4 |   |
| TR-M10-304-3M | Threaded rod M10 x 1.5, 304 stainless, 3 m | 6 | length | 38.75 |   |
| RB-10-4140 | Round bar 10 mm, 4140 HT, 3.66 m | 9 | length | 27.1 |   |
| HN-M10-8 | Hex nut M10, ISO 4032, class 8, 8.4 high | 650 | ea | 0.14 |   |
| TW-40 | Thrust washer 40 x 10.5 x 5.0, hardened 45 HRC | 230 | ea | 2.65 | KR-9 84-cell |
| SW-M10 | Spherical washer pair M10, DIN 6319 C/D, 6.5 high assembled | 60 | pair | 4.9 | OD 21 (C), 24 (D) |
| FW-M10 | Flat washer M10, ISO 7089, 20 x 10.5 x 2.0 | 900 | ea | 0.05 |   |
| CC-220-02 | Current collector, gold-flashed copper, 2.0 thick | 31 | ea | 46 | Carries over to 96-cell |
| IP-220-02 | Insulator plate, G-10/FR4, 10.0 thick, 152 x 302 | 27 | ea | 38.5 | Carries over to 96-cell. Port insert clearance bores already in |
| PI-AIR | Port insert, PPS GF40, air, seats in 32.0 bore | 44 | ea | 9.8 |   |
| PI-COOL | Port insert, PPS GF40, coolant, seats in 28.0 bore | 44 | ea | 8.9 |   |
| PI-H2 | Port insert, PPS GF40, hydrogen, seats in 20.0 bore | 41 | ea | 8.4 |   |
| TU-20x10.2 | Tube, 1045 ground, 20.0 OD x 10.2 ID, 1 m, hardenable | 5 | length | 44 |   |
| NC-235 | Gas diffusion layer, die cut 110 x 200 | 1980 | ea | 2.06 | Lot 25-1107 |
| CCM-15-220 | Catalyst coated membrane, 15 micron | 1005 | ea | 21.3 | Lot 2551 |

**Sheet: Plate and bar**

| Material | Nominal | Supplied thickness mm | Allow for clean-up, total mm | USD per 250 x 320 blank | Lead time |
|---|---|---|---|---|---|
| A36 hot rolled plate | 3/4 in | 19.05 | 0.8 | 41 | 2 days |
| A36 hot rolled plate | 7/8 in | 22.23 | 0.8 | 48 | 2 days |
| A36 hot rolled plate | 1 in | 25.4 | 0.8 | 55 | 2 days |
| A36 hot rolled plate | 1-1/4 in | 31.75 | 1 | 69 | 2 days |
| 1018 cold finished flat | 3/4 in | 19.05 | 0.15 | 66 | 3 days |
| 1018 cold finished flat | 1 in | 25.4 | 0.15 | 88 | 3 days |
| 304 stainless plate | 3/4 in | 19.05 | 0.8 | 167 | 5 days |
| 304 stainless plate | 1 in | 25.4 | 0.8 | 221 | 5 days |
| 6061-T651 plate | 1 in | 25.4 | 0.4 | 61 | 2 days |
| 6061-T651 plate | 1-1/4 in | 31.75 | 0.4 | 77 | 2 days |
| 6061-T651 plate | 1-1/2 in | 38.1 | 0.4 | 92 | 2 days |
| 7075-T651 plate | 1-1/4 in | 31.75 | 0.4 | 158 | 6 days |

**Sheet: Material data**

| Material | E GPa | Yield MPa | Density kg/m3 | Thermal expansion 1e-6/K |
|---|---|---|---|---|
| A36 steel | 200 | 250 | 7850 | 11.7 |
| 1018 cold finished | 205 | 370 | 7870 | 11.7 |
| 4140 HT / A193 B7 | 205 | 720 | 7850 | 12.3 |
| 304 stainless | 193 | 215 | 8000 | 17.3 |
| 6061-T6 / T651 | 68.9 | 276 | 2700 | 23.6 |
| 7075-T651 | 71.7 | 503 | 2810 | 23.4 |
| G-10/FR4, through thickness | 18 |   | 1850 | 50 |
| Copper C110 | 117 |   | 8940 | 17 |
| PPS GF40 | 14 |   | 1660 | 22 |
