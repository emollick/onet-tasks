# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FV-5\_light\_bar\_boards.dxf

[Open the file](output/FV-5_light_bar_boards.dxf) · CAD drawing (DXF), 248 KB

```
Drawing with 536 objects on the layers 0, Defpoints, OUTLINE, HOLES, CONNECTOR, LED, LENS, LENS_ARROW, STRING_1, STRING_2, POLARITY, REFDES, CENTERLINE, DIM, TEXT
Text in the drawing:
+
-
+
-
D1
S1
+
D2
S1
+
D3
S2
+
D4
S2
+
D5
S1
+
D6
S1
+
D7
S2
+
D8
S2
+
D9
S1
+
D10
S1
+
D11
S2
+
D12
S2
+
D13
S1
+
D14
S1
+
D15
S2
+
D16
S2
+
D17
S1
+
D18
S1
+
D19
S2
+
D20
S2
+
D21
S1
+
D22
S1
+
D23
S2
+
D24
S2
+
D25
S1
+
D26
S1
+
D27
S2
+
D28
S2
+
D29
S1
+
D30
S1
+
D31
S2
+
D32
S2
+
BOARD A   MULLION, TOP AND BOTTOM
8 per case: bars 2, 3, 4, 5, bottom and top positions. Same either way up.
HOLE SIDE
CONNECTOR SIDE
END 1
END 2
3 HOLES DIA 3.4 THRU
LED  Brightmoor BM3030-D, flux rank S7, 4000 K, CRI 80 min: 32 per board
LENS  Orrin RF-70S: 32 per board. Arrows alternate: odd LEDs to the hole side, even LEDs to the connector side.
STRINGS  2 of 16 in series, in parallel. S1 = D1, D2, D5, D6 ... D29, D30. S2 = D3, D4, D7, D8 ... D31, D32. Each string lights both sides.
+
-
+
-
D1
S1
+
D2
S1
+
D3
S1
+
D4
S1
+
D5
S1
+
D6
S1
+
D7
S1
+
D8
S1
+
D9
S1
+
D10
S1
+
D11
S1
+
D12
S1
+
D13
S1
+
D14
S1
+
D15
S1
+
D16
S1
+
BOARD B   MULLION, MIDDLE
4 per case: bars 2, 3, 4, 5, middle position. Same either way up.
HOLE SIDE
CONNECTOR SIDE
END 1
END 2
3 HOLES DIA 3.4 THRU
LED  Brightmoor BM3030-D, flux rank S7, 4000 K, CRI 80 min: 16 per board
LENS  Orrin RF-70D: 16 per board. Throws both ways along +Y and -Y. No arrow. Set the locating pins so the beam is square to the board length.
STRINGS  1 of 16 in series. S1 = D1 to D16.
+
-
+
-
D1
S1
+
D2
S1
+
D3
S1
+
D4
S1
+
D5
S1
+
D6
S1
+
D7
S1
+
D8
S1
+
D9
S1
+
D10
S1
+
D11
S1
+
D12
S1
+
D13
S1
+
D14
S1
+
D15
S1
+
D16
S1
+
BOARD C   END FRAME, ALL POSITIONS
6 per case: bars 1 and 6, all three positions. Arrows must point toward the door. Bar 1: END 1 down. Bar 6: END 1 up (same board turned end for end).
HOLE SIDE
CONNECTOR SIDE
END 1
END 2
3 HOLES DIA 3.4 THRU
LED  Brightmoor BM3030-D, flux rank S7, 4000 K, CRI 80 min: 16 per board
LENS  Orrin RF-70S: 16 per board. Every arrow to the hole side.
STRINGS  1 of 16 in series. S1 = D1 to D16.
GENERAL NOTES (ALL BOARDS)
1.  Full size, millimeters. View on the LED side. Per LTG-014 rev E section 4. Do not scale a printout.
2.  Aluminum-core board, 480 x 24. One row of LEDs on the centerline, even pitch, half a pitch at each end. One lens per LED, no cover.
3.  Connector pad areas 8 x 5 at each end, flush to the board end. + is the outer half, - is the inner half, at both ends, so polarity holds when a board is turned end for end.
4.  + and - run through from end to end. Every string sits across + and -. The + beside each LED marks its anode, which faces END 1. First LED of each string goes to +, last LED to -.
5.  String lines show the order of connection only. They are not copper artwork. Copper, pad and mask layout by the board shop from the LED and lens makers' drawings.
6.  Lens outside diameter 12.5. Clear of the connector areas by 0.75. Fastener heads over 5.2 diameter would touch lenses next to the 40 and 440 holes on board A.
7.  BUILD RULE: build each case set (8 A, 4 B, 6 C = 18 boards, 416 LEDs) from one LED reel. One reel carries one flux rank and one Vf bin. Never mix Vf bins in a case.
8.  Mark each board with its letter, END 1, +, -, reel number and Vf bin. Pack and ship as case sets.
9.  Design point: 43.1 V, 42.8 mA per string on A, 40.5 mA on B and C. Case total 1,090 mA.
10. Harpeth part numbers and drawing number to be assigned before release.
BOARD
POSITION
LEDS
PITCH
LENS
STRINGS
PER CASE
A
Mullion top, bottom
32
15.0
RF-70S, alternating
2 x 16
8
B
Mullion middle
16
30.0
RF-70D
1 x 16
4
C
End frame, all
16
30.0
RF-70S, hole side
1 x 16
6
FV-5 FROZEN, FIVE DOOR   LIGHT BAR BOARD ASSEMBLIES A, B, C
```

## FV-5\_light\_bar\_calcs.xlsx

[Open the file](output/FV-5_light_bar_calcs.xlsx) · Excel workbook, 5.2 MB

**Sheet: Summary**

| FV-5 light bars: design result |   |   |   |   |
|---|---|---|---|---|
| LTG-014 rev E. Every number on this sheet is a live link to the calculation sheets. |   |   |   |   |
| Requirement | Limit | Result | Status | Where |
| Average light, dimmest door, maintained (lux) | 1250 | 1260.84 | PASS | Lux\_New. At 50,000 h, -23 C, rank minimum |
| Brightest to dimmest point, worst door | 2.5 | 2.4496 | PASS | Lux\_New. Holds only with the one-reel rule, see Variation |
| TM-21 value reportable at 50,000 h | YES | YES | PASS | TM21 |
| TM-21 value used |   | 0.9185 |   | TM21 |
| Start voltage at -29 C, highest Vf (V) | 50 | 47.9696 | PASS | Operating |
| Driver: current, load, power factor, Class 2 | 50 to 100% load | 0.7826 | PASS | Operating. At 50 to 100% load the maker guarantees power factor 0.93 at 120 V |
| Board assemblies per case | 3 | 3 | PASS | A, B, C |
| Lighting material per case | 142 | 132.34 | PASS | BOM |
| Saving asked for (kWh/day) | 2 | 1.883 | NOT MET | Energy. LEDs with typical Vf |
| same, every LED at highest Vf | 2 | 1.8183 | NOT MET | Energy. The figure every case will meet at 1,090 mA |
| All-in energy (kWh/day) | Today | New | Saving |   |
| Driver input | 2.9664 | 1.2589 | 1.7075 |   |
| Frame heaters | 0.4512 | 0.8112 | -0.36 |   |
| Compressor | 1.2442 | 0.7087 | 0.5355 |   |
| Total | 4.6618 | 2.7788 | 1.883 |   |
| The design |   |   |   |   |
| LED | BM3030-D rank S7 |   |   |   |
| Boards per case | A x 8, B x 4, C x 6  (18 boards, 416 LEDs) |   |   |   |
| Board A, mullion top and bottom | 32 LEDs, 15.0 mm pitch, 2 strings of 16, RF-70S with arrows alternating side to side |   |   |   |
| Board B, mullion middle | 16 LEDs, 30.0 mm pitch, 1 string of 16, RF-70D |   |   |   |
| Board C, end frames | 16 LEDs, 30.0 mm pitch, 1 string of 16, RF-70S with all arrows toward the door |   |   |   |
| Driver | One TX-60 in the canopy, programmed to 1,090 mA, feeding all six bars |   |   |   |
| LED current | 42.8 mA on board A, 40.5 mA on boards B and C |   |   |   |
| Frame heater settings | 6.2 W each mullion, 4.5 W each end frame |   |   |   |

**Sheet: Inputs**

| Inputs and design choices |   |   |   |
|---|---|---|---|
| Blue = typed input. Yellow = a design choice you can change. Black = formula. |   |   |   |
| Design choices |   |   |   |
| LED (1 = HL2835-G4, 2 = CV3030-X, 3 = BM3030-D) | 3 |   | Switches the electrical, flux, TM-21 and price data. CV3030-X has no TM-21 reportable value at 50,000 h. |
| Driver (1 = TX-60, 2 = TX-40, 3 = HV-75, 4 = KC-100) | 1 |   | One driver feeds all six bars. |
| Drivers per case | 1 |   |   |
| Programmed output current, each driver | 1090 | mA | Set in 10 mA steps. 1,090 is the lowest step that keeps every door at 1,250 lux or more. |
| LEDs in series per string | 16 |   | LTG-014 4.4, same for every string. Fixed for this workbook: the optics sheets are laid out for 16. |
| Strings on board A (mullion, top and bottom) | 2 |   | Fixed for this workbook. |
| Strings on board B (mullion, middle) | 1 |   | Fixed for this workbook. |
| Strings on board C (end frame, all three positions) | 1 |   | Fixed for this workbook. |
| Board A per case | 8 |   | 2 per mullion bar x 4 bars |
| Board B per case | 4 |   | 1 per mullion bar x 4 bars |
| Board C per case | 6 |   | 3 per end-frame bar x 2 bars. Bar 6 carries the same board turned end for end. |
| Geometry |   |   |   |
| Door pitch | 762 | mm | D-20417 rev C |
| Mullion / end frame face to load line | 139 | mm | D-20417 note 2 |
| LED plane stands inward of that face | 24 | mm | D-20417 note 3 |
| LED plane to product plane | 115 | mm | 115, not 139. Confirmed against TR-1187 on sheet Baseline\_check. |
| Board length | 480 | mm | LTG-014 4.1 |
| Requirements |   |   |   |
| Average per door, maintained, at least | 1250 | lux | LTG-014 1.2 |
| Brightest to dimmest point, at most | 2.5 | : 1 | LTG-014 1.3 |
| Maintained at | 50000 | h | LTG-014 1.2, 2.1 |
| Power factor, at least | 0.9 |   | LTG-014 3.5 |
| Lighting material, at most | 142 | \$ / case | G. Hansen, 5 June 2026 |
| Saving asked for | 2 | kWh/day | G. Hansen, 5 June 2026 |
| Cases per year | 1800 |   | G. Hansen, 5 June 2026 |
| Temperatures |   |   |   |
| Box air, rated | -23 | C | LTG-014 1.2 |
| Cold-start soak | -29 | C | LTG-014 3.4 |
| Board rise over box air, measured | 7.6 | K | TR-1187 B Temps, last hour, bar 3 |
| at bar power | 17.6 | W | TR-1187 |
| over lit length | 1.44 | m | TR-1187 |
| Board rise per watt per metre | 0.6218 | K per W/m | Carries over, same extrusion and tape (M. Medina note) |
| Refrigeration and frame heat |   |   |   |
| EER at this evaporator temperature | 6.7 | Btu/Wh | R. Dean, 28 May 2026 |
| Btu per Wh | 3.412 |   | Unit conversion |
| Heat removed per unit of compressor energy | 1.9637 | W/W | EER / 3.412 |
| Heat each mullion needs | 8.4 | W | R. Dean. Bar conduction plus heater. |
| Heat each end frame needs | 5.8 | W | R. Dean |
| Share of bar watts conducted into its frame | 0.25 |   | R. Dean |
| Share of frame heat that ends up in the box | 0.5 |   | R. Dean, same for heater watts and bar watts |
| Heater controller step | 0.1 | W | R. Dean |
| Hours per day | 24 | h | LTG-014 5.1 |
| Boards and assembly |   |   |   |
| Board, 480 x 24 mm aluminum core, connectors fitted | 2.45 | \$ | CCA-0388, 21 May 2026 |
| Place one LED and one lens | 0.009 | \$ | CCA-0388 |

**Sheet: Lux\_New**

| New design: lux at every measurement point |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Maintained at 50,000 h, box at -23 C, warmed up, rank-minimum LEDs, direct light from all six bars. x is from the left edge line of each door. |   |   |   |   |   |   |   |   |   |
| Door 1 |   |   |   |   |   |   | Door | Average | Max : min |
| Height (mm) | x = 63.5 | x = 190.5 | x = 317.5 | x = 444.5 | x = 571.5 | x = 698.5 | Door 1 | 1271.84 | 2.4496 |
| 1360 | 1026.78 | 1309.45 | 761.797 | 806.376 | 1495.86 | 1361.73 | Door 2 | 1260.95 | 2.2981 |
| 1200 | 1217.94 | 1681.06 | 980.042 | 1014.62 | 1853.96 | 1587.58 | Door 3 | 1260.84 | 2.2974 |
| 1040 | 1244.89 | 1770.36 | 1054.88 | 1030.63 | 1741.56 | 1470.93 | Door 4 | 1260.95 | 2.2981 |
| 880 | 1250.47 | 1789.97 | 1061.21 | 949.024 | 1367.09 | 922.274 | Door 5 | 1271.84 | 2.4496 |
| 720 | 1249.65 | 1792.77 | 1057.91 | 912.391 | 1245.82 | 820.065 | Worst door | 1260.84 | 2.4496 |
| 560 | 1250.67 | 1790.85 | 1065.11 | 965.1 | 1418.43 | 957.731 | Requirement | 1250 | 2.5 |
| 400 | 1245.03 | 1771.15 | 1058.66 | 1046.19 | 1792.25 | 1504.44 | Result | PASS | PASS |
| 240 | 1217.75 | 1680.76 | 979.578 | 1014.06 | 1853.53 | 1587.37 | Margin | 0.0087 | 0.0201 |
| 80 | 1026.22 | 1307.95 | 756.829 | 789.161 | 1443.88 | 1327.71 |   |   |   |
|   |   |   |   |   |   |   | If all LEDs ran at equal current |   |   |
| Door 2 |   |   |   |   |   |   | max:min would compute lower (about 2.40). |   |   |
| Height (mm) | x = 63.5 | x = 190.5 | x = 317.5 | x = 444.5 | x = 571.5 | x = 698.5 | The table includes the extra current the |   |   |
| 1360 | 1329.06 | 1448.94 | 806.955 | 819.297 | 1499.72 | 1363.19 | warmer two-string boards draw. |   |   |
| 1200 | 1587.5 | 1854.32 | 1020.92 | 1021.03 | 1854.47 | 1587.52 |   |   |   |
| 1040 | 1502.57 | 1784.77 | 1025.57 | 1013.69 | 1734.51 | 1468.2 | First-article test at 24 C, new boards |   |   |
| 880 | 953.961 | 1402.3 | 912.356 | 900.002 | 1351.12 | 916.73 | Marvin measures at 24 C with new LEDs, so |   |   |
| 720 | 815.626 | 1226.33 | 847.013 | 846.791 | 1225.46 | 813.213 | expect more light than the table. Every door |   |   |
| 560 | 918.747 | 1351.84 | 900.183 | 912.166 | 1401.57 | 951.978 | should average 1,286 lux or more at 1,090 mA. |   |   |
| 400 | 1469.2 | 1734.85 | 1013.78 | 1025.46 | 1784.4 | 1501.56 | (Static value, from the same model.) |   |   |
| 240 | 1587.41 | 1854.38 | 1020.98 | 1020.91 | 1854.33 | 1587.49 |   |   |   |
| 80 | 1362.28 | 1499.29 | 819.141 | 807.014 | 1449.23 | 1329.71 |   |   |   |
| Door 3 |   |   |   |   |   |   |   |   |   |
| Height (mm) | x = 63.5 | x = 190.5 | x = 317.5 | x = 444.5 | x = 571.5 | x = 698.5 |   |   |   |
| 1360 | 1329.76 | 1449.36 | 807.242 | 819.489 | 1499.83 | 1363.22 |   |   |   |
| 1200 | 1587.53 | 1854.44 | 1021.08 | 1021.17 | 1854.56 | 1587.55 |   |   |   |
| 1040 | 1501.59 | 1784.48 | 1025.55 | 1013.78 | 1734.58 | 1468.22 |   |   |   |
| 880 | 952.004 | 1401.64 | 912.193 | 900.025 | 1351.18 | 916.751 |   |   |   |
| 720 | 813.235 | 1225.52 | 846.792 | 846.792 | 1225.52 | 813.235 |   |   |   |
| 560 | 916.751 | 1351.18 | 900.025 | 912.193 | 1401.64 | 952.004 |   |   |   |
| 400 | 1468.22 | 1734.58 | 1013.78 | 1025.55 | 1784.48 | 1501.59 |   |   |   |
| 240 | 1587.55 | 1854.56 | 1021.17 | 1021.08 | 1854.44 | 1587.53 |   |   |   |
| 80 | 1363.22 | 1499.83 | 819.489 | 807.242 | 1449.36 | 1329.76 |   |   |   |
| Door 4 |   |   |   |   |   |   |   |   |   |
| Height (mm) | x = 63.5 | x = 190.5 | x = 317.5 | x = 444.5 | x = 571.5 | x = 698.5 |   |   |   |
| 1360 | 1329.71 | 1449.23 | 807.014 | 819.141 | 1499.29 | 1362.28 |   |   |   |
| 1200 | 1587.49 | 1854.33 | 1020.91 | 1020.98 | 1854.38 | 1587.41 |   |   |   |
| 1040 | 1501.56 | 1784.4 | 1025.46 | 1013.78 | 1734.85 | 1469.2 |   |   |   |
| 880 | 951.978 | 1401.57 | 912.166 | 900.183 | 1351.84 | 918.747 |   |   |   |
| 720 | 813.213 | 1225.46 | 846.791 | 847.013 | 1226.33 | 815.626 |   |   |   |
| 560 | 916.73 | 1351.12 | 900.002 | 912.356 | 1402.3 | 953.961 |   |   |   |
| 400 | 1468.2 | 1734.51 | 1013.69 | 1025.57 | 1784.77 | 1502.57 |   |   |   |
| 240 | 1587.52 | 1854.47 | 1021.03 | 1020.92 | 1854.32 | 1587.5 |   |   |   |
| 80 | 1363.19 | 1499.72 | 819.297 | 806.955 | 1448.94 | 1329.06 |   |   |   |
| Door 5 |   |   |   |   |   |   |   |   |   |
| Height (mm) | x = 63.5 | x = 190.5 | x = 317.5 | x = 444.5 | x = 571.5 | x = 698.5 |   |   |   |
| 1360 | 1327.71 | 1443.88 | 789.161 | 756.829 | 1307.95 | 1026.22 |   |   |   |
| 1200 | 1587.37 | 1853.53 | 1014.06 | 979.578 | 1680.76 | 1217.75 |   |   |   |
| 1040 | 1504.44 | 1792.25 | 1046.19 | 1058.66 | 1771.15 | 1245.03 |   |   |   |
| 880 | 957.731 | 1418.43 | 965.1 | 1065.11 | 1790.85 | 1250.67 |   |   |   |
| 720 | 820.065 | 1245.82 | 912.391 | 1057.91 | 1792.77 | 1249.65 |   |   |   |
| 560 | 922.274 | 1367.09 | 949.024 | 1061.21 | 1789.97 | 1250.47 |   |   |   |
| 400 | 1470.93 | 1741.56 | 1030.63 | 1054.88 | 1770.36 | 1244.89 |   |   |   |
| 240 | 1587.58 | 1853.96 | 1014.62 | 980.042 | 1681.06 | 1217.94 |   |   |   |
| 80 | 1361.73 | 1495.86 | 806.376 | 761.797 | 1309.45 | 1026.78 |   |   |   |

**Sheet: Energy**

| All-in lighting energy, per LTG-014 section 5 |   |   |   |   |   |
|---|---|---|---|---|---|
| Driver input + frame heater input + compressor energy to remove the heat the bars and heaters put in the box. 24 h a day. |   |   |   |   |   |
| Watts unless stated | Today (TR-1187) | New, typical Vf | New, highest Vf | New, lowest Vf | How |
| LED power, whole case | 105.6 | 46.9546 | 49.0474 | 44.6874 | Today measured. New from Operating; Vf cases shift every LED to the datasheet limit at the same current. |
| Power, each mullion bar | 17.6 | 9.1201 | 9.5266 | 8.6797 | Six equal bars today. |
| Power, each end-frame bar | 17.6 | 5.2371 | 5.4705 | 4.9843 |   |
| Driver efficiency | 0.8544 | 0.8951 | 0.8963 | 0.8932 | Today is measured. New is the 120 V row of the driver sheet at this load. |
| A. Driver input | 123.6 | 52.4557 | 54.719 | 50.0284 | TR-1187 B Electrical for today. |
| Heater setting, each mullion | 4 | 6.2 | 6.1 | 6.3 | 8.4 W less a quarter of the bar watts, rounded up to 0.1 W. |
| Heater setting, each end frame | 1.4 | 4.5 | 4.5 | 4.6 | 5.8 W less a quarter of the bar watts, rounded up to 0.1 W. |
| B. Frame heater input | 18.8 | 33.8 | 33.4 | 34.4 | 4 mullions, 2 end frames. Lower bar watts mean the heaters work harder. |
| Bar heat into the box | 92.4 | 41.0852 | 42.9164 | 39.1014 | 75% direct, plus half of the 25% that goes into the frame. |
| Heater heat into the box | 9.4 | 16.9 | 16.7 | 17.2 | Half. |
| C. Compressor energy to remove it | 51.842 | 29.5292 | 30.3599 | 28.6717 | Divide by EER / 3.412. Driver losses stay in the canopy. |
| All-in power | 194.242 | 115.785 | 118.479 | 113.1 | A + B + C |
| All-in energy, kWh per day | 4.6618 | 2.7788 | 2.8435 | 2.7144 |   |
| Saving against today, kWh per day |   | 1.883 | 1.8183 | 1.9474 |   |
| Short of 2.0 by, kWh per day |   | 0.117 | 0.1817 | 0.0526 |   |
| Saving, percent |   | 0.4039 | 0.39 | 0.4177 |   |
| kWh per day by part |   |   |   |   |   |
| Driver input | 2.9664 | 1.2589 | 1.3133 | 1.2007 |   |
| Frame heaters | 0.4512 | 0.8112 | 0.8016 | 0.8256 |   |
| Compressor | 1.2442 | 0.7087 | 0.7286 | 0.6881 |   |
| LED power figures use the rank-minimum sizing current, so light output does not change the watts. Highest and lowest Vf bracket every case we could ship at 1,090 mA. |   |   |   |   |   |
| If the heaters get one fixed setting for all production, use the lowest-Vf column (6.3 W mullion, 4.6 W end frame). On a typical case that costs about 0.02 kWh a day. |   |   |   |   |   |

**Sheet: BOM**

| Bill of materials and cost, per case |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Priced at the annual volume for 1,800 cases. Breaks are per part number. |   |   |   |   |   |   |   |
| Item | Part | Per case | Per year | Price break | Unit (\$) | Per case (\$) | Note |
| LED, 4000 K, CRI 80 | BM3030-D rank S7 | 416 | 748800 | 500k-999k | 0.058 | 24.128 | One flux rank and one Vf bin per reel. Build each case set from one reel. |
| Lens, boards A and C | Orrin RF-70S | 352 | 633600 | 500k-999k | 0.085 | 29.92 | Same lens part on A and C. |
| Lens, board B | Orrin RF-70D | 64 | 115200 | 100k-249k | 0.107 | 6.848 | Clears the 100k break by 15%. |
| Board A, 32 LED | 480 x 24 mm Al core | 8 | 14400 | flat | 2.45 | 19.6 | Mullion top and bottom |
| Board B, 16 LED | 480 x 24 mm Al core | 4 | 7200 | flat | 2.45 | 9.8 | Mullion middle |
| Board C, 16 LED | 480 x 24 mm Al core | 6 | 10800 | flat | 2.45 | 14.7 | End frame, all positions |
| Place LED and lens | Cumberland | 416 | 748800 | flat | 0.009 | 3.744 | Per LED position, reflowed and tested |
| Driver | TX-60 | 1 | 1800 | flat | 23.6 | 23.6 | Programmed to 1,090 mA |
| Lighting material per case |   |   |   |   |   | 132.34 |   |
| Allowance |   |   |   |   |   | 142 |   |
| Under allowance by |   |   |   |   |   | 9.66 |   |
| Result |   |   |   |   |   | PASS |   |
| Whole case sets per reel |   | 12 |   |   |   |   | 12 sets use 4,992 of 5,000 LEDs. Plan on 11 to allow for pick-and-place loss. |
| Cost if only 11 sets are built per reel |   |   |   |   |   | 134.576 | LED spend with the reel tail scrapped. The tail can also go to service boards. |
| Extrusion, end caps and harness carry over and are outside this cost (LTG-014 6.1). |   |   |   |   |   |   |   |
| LED quotes run 90 days: BM3030-D is dated 12 May 2026, so it lapses about 10 August 2026. Lead times: LED 8 wk, RF-70S 8 wk, RF-70D 6 wk, TX-60 10 wk. |   |   |   |   |   |   |   |

**Sheet: Operating**

| Operating point: current sharing, temperature, voltage, driver |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| All strings hang on one voltage. Two-string boards run warmer, so their LEDs take slightly more current. Solved by iteration below. |   |   |   |   |   |   |   |   |   |
| Iteration (typical Vf, box at rated temperature) | I, 1-string (mA) | I, 2-string (mA) | String V / LED (V) | Tj 1-string (C) | Tj 2-string (C) | Vf 1 at I, Tj | Vf 2 at I, Tj | Slope 1 (V/mA) | Slope 2 (V/mA) |
| 0 | 41.9231 | 41.9231 | 2.78 | -19.3606 | -16.9449 | 2.6949 | 2.6904 | 0.0021 | 0.0021 |
| 1 | 40.6135 | 42.7416 | 2.6921 | -19.5857 | -17.0219 | 2.6925 | 2.6922 | 0.0021 | 0.0021 |
| 2 | 40.5331 | 42.7918 | 2.6924 | -19.5922 | -17.0143 | 2.6924 | 2.6923 | 0.0021 | 0.0021 |
| 3 | 40.5255 | 42.7965 | 2.6923 | -19.5928 | -17.0136 | 2.6924 | 2.6923 | 0.0021 | 0.0021 |
| 4 | 40.5248 | 42.797 | 2.6923 | -19.5929 | -17.0136 | 2.6923 | 2.6923 | 0.0021 | 0.0021 |
| 5 | 40.5248 | 42.797 | 2.6923 | -19.5929 | -17.0136 | 2.6923 | 2.6923 | 0.0021 | 0.0021 |
| 6 | 40.5248 | 42.797 | 2.6923 | -19.5929 | -17.0136 | 2.6923 | 2.6923 | 0.0021 | 0.0021 |
| 7 | 40.5248 | 42.797 | 2.6923 | -19.5929 | -17.0136 | 2.6923 | 2.6923 | 0.0021 | 0.0021 |
| 8 | 40.5248 | 42.797 | 2.6923 | -19.5929 | -17.0136 | 2.6923 | 2.6923 | 0.0021 | 0.0021 |
| 9 | 40.5248 | 42.797 | 2.6923 | -19.5929 | -17.0136 | 2.6923 | 2.6923 | 0.0021 | 0.0021 |
| Result |   |   |   |   |   |   |   |   |   |
| LED current, boards B and C (mA) | 40.5248 |   |   |   |   |   |   |   |   |
| LED current, board A (mA) | 42.797 |   |   |   |   |   |   |   |   |
| Voltage per LED (V) | 2.6923 |   |   |   |   |   |   |   |   |
| Output voltage, typical Vf (V) | 43.0776 |   |   |   |   |   |   |   |   |
| LED power, whole case (W) | 46.9546 |   |   |   |   |   |   |   |   |
| Power, each mullion bar (W) | 9.1201 |   |   |   |   |   |   |   |   |
| Power, each end-frame bar (W) | 5.2371 |   |   |   |   |   |   |   |   |
| Check: bars add up to case power | OK |   |   |   |   |   |   |   |   |
| Maintained lumens per bare LED, boards B and C | 22.3722 | Rank minimum x current x temperature x TM-21 value. Lens efficiency is already inside the IES candela. |   |   |   |   |   |   |   |
| Maintained lumens per bare LED, board A | 23.5101 | Rank minimum x current x temperature x TM-21 value. Lens efficiency is already inside the IES candela. |   |   |   |   |   |   |   |
| Voltage limits |   |   |   |   |   |   |   |   |   |
| Highest start voltage, full datasheet Vf max, no low-current credit (V) | 47.9696 | Strings soaked at -29 C, highest-Vf LED we could receive. Driver shuts down above its maximum. |   |   |   |   |   |   |   |
| Same, with Vf at the design current (V) | 45.3596 |   |   |   |   |   |   |   |   |
| Lowest running voltage, Vf minimum (V) | 40.9976 |   |   |   |   |   |   |   |   |
| Inside driver voltage range? | PASS |   |   |   |   |   |   |   |   |
| For reference: 17 in series, highest start voltage (V) | 50.9677 | Over 50 V unless credit is taken for the lower design current. |   |   |   |   |   |   |   |
| Driver |   |   |   |   |   |   |   |   |   |
| Load on each driver (%) | 78.2576 |   |   |   |   |   |   |   |   |
| Efficiency at 120 V (%) | 89.5129 | Interpolated in the 120 V row. |   |   |   |   |   |   |   |
| Driver input, whole case (W) | 52.4557 |   |   |   |   |   |   |   |   |
| Output at highest Vf (W) | 49.0474 |   |   |   |   |   |   |   |   |
| Current, power, load above 50% (power factor) and Class 2? | PASS |   |   |   |   |   |   |   |   |
| Current an LED string gains if its Vf bin is 0.1 V lower (mA) | 47.619 | Larger than the design current. Boards from different Vf bins must never share a case. |   |   |   |   |   |   |   |

**Sheet: TM21**

| Lumen maintenance: TM-21 fit for each LED |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LM-80 data at 55 C case temperature, the lowest tested. Boards run near -18 C, so this is conservative; TM-21 does not allow extrapolating below the tested range. |   |   |   |   |   |   |   |   |   |   |   |
| HL2835-G4 hours | % (55 C) | Used in fit | LN(value) | CV3030-X hours | % (55 C) | Used in fit | LN(value) | BM3030-D hours | % (55 C) | Used in fit | LN(value) |
| 0 | 100 | 0 | 0 | 0 | 100 | 0 | 0 | 0 | 100 | 0 | 0 |
| 1000 | 99.68 | 0 | -0.0032 | 1000 | 100.05 | 1 | 0.0005 | 1000 | 99.98 | 0 | -0.0002 |
| 2000 | 99.25 | 0 | -0.0075 | 2000 | 99.87 | 1 | -0.0013 | 2000 | 99.93 | 0 | -0.0007 |
| 3000 | 98.96 | 0 | -0.0105 | 3000 | 99.78 | 1 | -0.0022 | 3000 | 99.83 | 0 | -0.0017 |
| 4000 | 98.7 | 0 | -0.0131 | 4000 | 99.57 | 1 | -0.0043 | 4000 | 99.59 | 1 | -0.0041 |
| 5000 | 98.36 | 1 | -0.0165 | 5000 | 99.49 | 1 | -0.0051 | 5000 | 99.51 | 1 | -0.0049 |
| 6000 | 98.1 | 1 | -0.0192 | 6000 | 99.31 | 1 | -0.0069 | 6000 | 99.28 | 1 | -0.0072 |
| 7000 | 97.79 | 1 | -0.0223 |   |   |   |   | 7000 | 99.14 | 1 | -0.0086 |
| 8000 | 97.5 | 1 | -0.0253 |   |   |   |   | 8000 | 98.91 | 1 | -0.011 |
| 9000 | 97.19 | 1 | -0.0285 |   |   |   |   | 9000 | 98.75 | 1 | -0.0126 |
| 10000 | 96.98 | 1 | -0.0307 |   |   |   |   |   |   |   |   |
| 10000 | Test length (h) |   |   | 6000 | Test length (h) |   |   | 9000 | Test length (h) |   |   |
| 0 | Decay rate alpha (1/h) |   |   | 0 | Decay rate alpha (1/h) |   |   | 0 | Decay rate alpha (1/h) |   |   |
| 0.998 | Initial constant B |   |   | 1.0018 | Initial constant B |   |   | 1.0034 | Initial constant B |   |   |
| 0.8632 | Fitted value at 50,000 h |   |   | 0.9319 | Fitted value at 50,000 h |   |   | 0.9185 | Fitted value at 50,000 h |   |   |
| 60000 | Longest reportable (h), 6 x test |   |   | 36000 | Longest reportable (h), 6 x test |   |   | 54000 | Longest reportable (h), 6 x test |   |   |
| YES | Reportable at 50,000 h? |   |   | NO | Reportable at 50,000 h? |   |   | YES | Reportable at 50,000 h? |   |   |
| Value used in design |   |   | 0.9185 | YES |   |   |   |   |   |   |   |
| Method: TM-21 least squares on LN(flux), data from the last 5,000 h of test (tests are 6,000 to 10,000 h), sample of 25 units so the 6x limit applies. |   |   |   |   |   |   |   |   |   |   |   |
| CV3030-X: 6,000 h of data reports to 36,000 h only. Its "L90 &gt; 74,000 h" is a calculated figure and cannot be used under LTG-014 2.1. |   |   |   |   |   |   |   |   |   |   |   |
| Each LM-80 test current (100 or 150 mA) is above the design current, which is the conservative direction. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Variation**

| How much board-to-board difference the contrast limit can stand |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Takes the brightest and dimmest points in the worst door (door 1), lit by different boards, and lets every board drift by +/- d in the direction that hurts most. |   |   |   |   |   |   |   |
| Brightest point: height, x |   |   | 1200 | 571.5 | 1853.96 | is max |   |
| Dimmest point: height, x |   |   | 80 | 317.5 | 756.829 | is min |   |
| Bar | Position | Board | Lux at brightest | Lux at dimmest | Share, bright | Share, dim | Worst direction |
| 1 | 1 | C | 5.9937 | 485.507 | 0.0032 | 0.6415 | -1 |
| 1 | 2 | C | 31.3095 | 40.9923 | 0.0169 | 0.0542 | -1 |
| 1 | 3 | C | 75.9109 | 4.322 | 0.0409 | 0.0057 | 1 |
| 2 | 1 | A | 6.5471 | 198.868 | 0.0035 | 0.2628 | -1 |
| 2 | 2 | B | 64.9134 | 17.2709 | 0.035 | 0.0228 | 1 |
| 2 | 3 | A | 1653.89 | 4.889 | 0.8921 | 0.0065 | 1 |
| 3 | 1 | A | 2.311 | 2.6917 | 0.0012 | 0.0036 | -1 |
| 3 | 2 | B | 2.9717 | 0.8777 | 0.0016 | 0.0012 | 1 |
| 3 | 3 | A | 8.9447 | 0.8446 | 0.0048 | 0.0011 | 1 |
| 4 | 1 | A | 0.2891 | 0.2365 | 0.0002 | 0.0003 | -1 |
| 4 | 2 | B | 0.2161 | 0.0978 | 0.0001 | 0.0001 | -1 |
| 4 | 3 | A | 0.4947 | 0.1268 | 0.0003 | 0.0002 | 1 |
| 5 | 1 | A | 0.0408 | 0.0327 | 0 | 0 | -1 |
| 5 | 2 | B | 0.0271 | 0.0154 | 0 | 0 | -1 |
| 5 | 3 | A | 0.0597 | 0.0265 | 0 | 0 | -1 |
| 6 | 1 | C | 0.013 | 0.0108 | 0 | 0 | -1 |
| 6 | 2 | C | 0.0142 | 0.0104 | 0 | 0 | -1 |
| 6 | 3 | C | 0.0147 | 0.0095 | 0 | 0 | -1 |
|   |   |   | Board spread +/- d | Worst max:min | Within 2.5? |   |   |
|   |   |   | 0 | 2.4496 | yes |   |   |
|   |   |   | 0.005 | 2.4727 | yes |   |   |
|   |   |   | 0.01 | 2.496 | yes | proposed limit |   |
|   |   |   | 0.015 | 2.5195 | NO |   |   |
|   |   |   | 0.0189 | 2.5378 | NO | boards from anywhere in the rank |   |
| What this means: the design passes 2.5 : 1 only if the 18 boards in a case match each other within about +/- 1% in light. |   |   |   |   |   |   |   |
| One reel carries one rank and one Vf bin, so building each case set from one reel is the control. Mixing reels, even inside rank S7, can break the limit. |   |   |   |   |   |   |   |
| Today's six bars share current within +/- 0.3% (TR-1187 B Electrical), about the resolution of the reading, so +/- 1% looks achievable. Check it on the first article. |   |   |   |   |   |   |   |
| Not covered: TX-60 output current tolerance (not on the datasheet) and flux tester tolerance at the LED maker. Both move the average, not the contrast. |   |   |   |   |   |   |   |

**Sheet: Options**

| What else was considered |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Static results from a sweep of every quoted LED, lens and TX/KC driver, 11 to 17 LEDs in series, 1 to 3 strings a board, all symmetric placements of up to three assemblies. Same physics as this workbook. |   |   |   |   |   |   |   |   |   |   |
| Design | Output (mA) | LEDs | LED W | Lowest door avg (lux) | Worst max:min | All-in (kWh/day) | Saving (kWh/day) | Cost (\$) | Meets all? | Why not |
| PICK: BM3030-D, 16 in series, A/B/C boards, one TX-60 | 1090 | 416 | 46.9546 | 1260.84 | 2.4496 | 2.7788 | 1.883 | 132.34 | Yes | Holds contrast with the one-reel-per-case rule. |
| Same, 17 in series | 1020 | 442 | 46.5868 | 1255.16 | 2.4442 | 2.7655 | 1.8963 | 136.38 | Yes, thin | 0.01 kWh better for \$4 more. Start voltage is over 50 V unless we take credit for the lower design current, and the middle lens on boards B and C sits under the center screw (4.5 mm head at most). |
| Same, RF-70D on board A | 1070 | 416 | 46.068 | 1252.12 | 2.5156 | 2.7526 | 1.9092 | 132.628 | No | Contrast is 2.44 if every LED runs at equal current, but the warmer two-string boards take more and it lands at 2.52. |
| Same, A/B/A boards on the end frames too (fallback) | 1280 | 480 | 55.1516 | 1259.32 | 2.3661 | 3.0273 | 1.6345 | 142.772 | No | Best contrast margin and only two assemblies, but half the end-frame light goes into the wall and it is \$0.77 over. |
| All RF-70D, two assemblies | 1260 | 480 | 54.2649 | 1254.15 | 2.4982 | 2.9942 | 1.6676 | 141.62 | Yes, thin | Costs 0.2 kWh a day. Contrast sits right on the limit. |
| RF-62D on the mullions | 1000 | 416 | 42.9666 | 1258.26 | 5.7141 | 2.6637 | 1.9981 | 130.068 | No | Leaves the dark stripe: far outside 2.5 : 1. |
| HL2835-G4, same boards | 1160 | 416 | 51.0537 | 1252.01 | 2.4282 | 2.8996 | 1.7622 | 117.364 | Yes | \$15 cheaper, but loses 14% of its light by 50,000 h against 8%, so it needs more power. |
| CV3030-X, same boards | 990 | 416 | 41.7431 | 1260.73 | 2.4453 | 2.6251 | 2.0367 | 137.748 | No | LM-80 test stops at 6,000 h. TM-21 reports to 36,000 h only, so it cannot show 50,000 h yet. |
| Two TX-40 drivers | 1100 | 416 | 47.398 | 1272.01 | 2.4496 | 2.8215 | 1.8403 | 146.54 | No | Each runs at 59% load and lower efficiency, and cost is over. |
| One KC-100 (current driver) | 1090 | 416 | 46.9546 | 1260.84 | 2.4496 | 2.8548 | 1.807 | 136.14 | No | 47% load: less efficient, and power factor is only guaranteed from 50% load. |
| HV-75 driver |   |   |   |   |   |   |   |   | No | Not a Class 2 output (60 to 108 V), so it cannot feed the door harness. Its headline 94.2% is at 277 V; at 120 V it is under 93%. |
| Check: row 1 saving against the live Energy sheet |   |   |   |   |   |   | OK |   |   |   |
| Output current in each row is the lowest 10 mA step that gives 1,250 lux in the dimmest door, with that LED's own rank minimum and TM-21 value. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Parts**

| Quoted parts: LED, driver and lens data |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From RFQ-2611 datasheets and quote summary. The Selected column follows the choice on Inputs. |   |   |   |   |   |   |   |   |   |   |   |   |
| LED | HL2835-G4 | CV3030-X | BM3030-D | Selected |   |   |   |   |   |   |   |   |
| Test current (mA) | 65 | 150 | 150 | 150 |   |   |   |   |   |   |   |   |
| Flux at test current, rank minimum (lm) | 35.5 | 84 | 78 | 78 |   |   |   |   |   |   |   |   |
| Flux at test current, rank maximum (lm) | 37 | 87 | 81 | 81 |   |   |   |   |   |   |   |   |
| Vf minimum (V) | 2.6 | 2.6 | 2.65 | 2.65 |   |   |   |   |   |   |   |   |
| Vf typical (V) | 2.72 | 2.72 | 2.78 | 2.78 |   |   |   |   |   |   |   |   |
| Vf maximum (V) | 2.9 | 2.84 | 2.9 | 2.9 |   |   |   |   |   |   |   |   |
| Junction to solder point (K/W) | 19 | 9.5 | 10.5 | 10.5 |   |   |   |   |   |   |   |   |
| Maximum current (mA) | 180 | 240 | 240 | 240 |   |   |   |   |   |   |   |   |
| Flux rank quoted | N4 | T2 | S7 | S7 |   |   |   |   |   |   |   |   |
| Reel size (pieces) | 4000 | 5000 | 5000 | 5000 |   |   |   |   |   |   |   |   |
| 100k to 249k a year (\$) | 0.0275 | 0.0865 | 0.071 | 0.071 |   |   |   |   |   |   |   |   |
| 250k to 499k (\$) | 0.0241 | 0.0775 | 0.0632 | 0.0632 |   |   |   |   |   |   |   |   |
| 500k to 999k (\$) | 0.022 | 0.071 | 0.058 | 0.058 |   |   |   |   |   |   |   |   |
| Table 1. Current (mA) | HL I | HL flux | HL Vf | CV I | CV flux | CV Vf | BM I | BM flux | BM Vf | Sel. I | Sel. flux | Sel. Vf |
| 1 | 20 | 0.33 | 2.585 | 20 | 0.148 | 2.515 | 20 | 0.1465 | 2.56 | 20 | 0.1465 | 2.56 |
| 2 | 30 | 0.487 | 2.62 | 30 | 0.221 | 2.54 | 30 | 0.219 | 2.587 | 30 | 0.219 | 2.587 |
| 3 | 40 | 0.638 | 2.655 | 40 | 0.293 | 2.562 | 40 | 0.2905 | 2.611 | 40 | 0.2905 | 2.611 |
| 4 | 50 | 0.783 | 2.685 | 50 | 0.364 | 2.582 | 50 | 0.361 | 2.632 | 50 | 0.361 | 2.632 |
| 5 | 65 | 1 | 2.72 | 65 | 0.468 | 2.607 | 65 | 0.465 | 2.659 | 65 | 0.465 | 2.659 |
| 6 | 80 | 1.202 | 2.755 | 80 | 0.569 | 2.63 | 80 | 0.566 | 2.683 | 80 | 0.566 | 2.683 |
| 7 | 100 | 1.459 | 2.795 | 100 | 0.7 | 2.658 | 100 | 0.6975 | 2.713 | 100 | 0.6975 | 2.713 |
| 8 | 120 | 1.7 | 2.835 | 150 | 1 | 2.72 | 150 | 1 | 2.78 | 150 | 1 | 2.78 |
| 9 | 150 | 2.03 | 2.89 | 200 | 1.27 | 2.775 | 200 | 1.268 | 2.838 | 200 | 1.268 | 2.838 |
| Table 2. Junction temperature (C) | HL flux | HL dVf | CV flux | CV dVf | BM flux | BM dVf | Sel. Tj | Sel. flux | Sel. dVf |   |   |   |
| -40 | 1.094 | 0.13 | 1.08 | 0.117 | 1.085 | 0.119 | -40 | 1.085 | 0.119 |   |   |   |
| -20 | 1.068 | 0.089 | 1.058 | 0.08 | 1.062 | 0.081 | -20 | 1.062 | 0.081 |   |   |   |
| 0 | 1.039 | 0.048 | 1.032 | 0.043 | 1.034 | 0.044 | 0 | 1.034 | 0.044 |   |   |   |
| 25 | 1 | 0 | 1 | 0 | 1 | 0 | 25 | 1 | 0 |   |   |   |
| 50 | 0.958 | -0.043 | 0.965 | -0.038 | 0.963 | -0.039 | 50 | 0.963 | -0.039 |   |   |   |
| 85 | 0.893 | -0.097 | 0.91 | -0.087 | 0.905 | -0.088 | 85 | 0.905 | -0.088 |   |   |   |
| 105 | 0.85 | -0.124 | 0.872 | -0.112 | 0.865 | -0.113 | 105 | 0.865 | -0.113 |   |   |   |
| Driver (120 V figures) | TX-60 | TX-40 | HV-75 | KC-100 | Selected |   |   |   |   |   |   |   |
| Rated output (W) | 60 | 40 | 75 | 100 | 60 |   |   |   |   |   |   |   |
| Minimum current (mA) | 700 | 350 | 350 | 1050 | 700 |   |   |   |   |   |   |   |
| Maximum current (mA) | 1500 | 1000 | 950 | 2100 | 1500 |   |   |   |   |   |   |   |
| Minimum voltage (V) | 27 | 27 | 60 | 36 | 27 |   |   |   |   |   |   |   |
| Maximum voltage (V) | 50 | 50 | 108 | 54 | 50 |   |   |   |   |   |   |   |
| Efficiency at 40% load, 120 V (%) | 85.6 | 83.9 | 88 | 83.1 | 85.6 |   |   |   |   |   |   |   |
| Efficiency at 50% load, 120 V (%) | 87.3 | 85.8 | 89.8 | 85 | 87.3 |   |   |   |   |   |   |   |
| Efficiency at 60% load, 120 V (%) | 88.4 | 87 | 91 | 86.3 | 88.4 |   |   |   |   |   |   |   |
| Efficiency at 70% load, 120 V (%) | 89.1 | 87.8 | 91.8 | 87.2 | 89.1 |   |   |   |   |   |   |   |
| Efficiency at 80% load, 120 V (%) | 89.6 | 88.3 | 92.3 | 87.8 | 89.6 |   |   |   |   |   |   |   |
| Efficiency at 90% load, 120 V (%) | 89.8 | 88.6 | 92.6 | 88.2 | 89.8 |   |   |   |   |   |   |   |
| Efficiency at 100% load, 120 V (%) | 89.8 | 88.6 | 92.7 | 88.3 | 89.8 |   |   |   |   |   |   |   |
| UL 1310 Class 2 output (1 = yes) | 1 | 1 | 0 | 1 | 1 |   |   |   |   |   |   |   |
| Price, 1,000 to 4,999 a year (\$) | 23.6 | 18.9 | 25.2 | 27.4 | 23.6 |   |   |   |   |   |   |   |
| Power factor at 50 to 100% load, 120 V | 0.93 | 0.93 | 0.93 | 0.93 | 0.93 |   |   |   |   |   |   |   |
| Load points (%) | 40 | 50 | 60 | 70 | 80 | 90 | 100 |   |   |   |   |   |
| Selected efficiency (%) | 85.6 | 87.3 | 88.4 | 89.1 | 89.6 | 89.8 | 89.8 |   |   |   |   |   |
| KC-100 has no 120 V operating problem, but below 50% load its power factor is not guaranteed. The 277 V efficiency rows are not used: the case circuit is 120 V. |   |   |   |   |   |   |   |   |   |   |   |   |
| Lens | Throws to | Efficiency | 100k-249k (\$) | 250k-499k (\$) | 500k-999k (\$) |   |   |   |   |   |   |   |
| RF-70D | both sides | 0.865 | 0.107 | 0.0965 | 0.087 |   |   |   |   |   |   |   |
| RF-62D | both sides | 0.915 | 0.0985 | 0.088 | 0.079 |   |   |   |   |   |   |   |
| RF-70S | arrow side | 0.85 | 0.096 | 0.0905 | 0.085 |   |   |   |   |   |   |   |

**Sheet: Baseline\_check**

| Today: measured lux (TR-1187) and the same model run on the current bar |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Left: M. Medina, case at 24 C. Right: this model with the current bar file at 115 mm. If the two agree, the model can be trusted for the new boards. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Door 1 |   |   |   |   |   |   | Door 1 model |   |   |   |   |   |   | Door | Measured avg |
| Height (mm) | x = 63.5 | x = 190.5 | x = 317.5 | x = 444.5 | x = 571.5 | x = 698.5 | Height (mm) | x = 63.5 | x = 190.5 | x = 317.5 | x = 444.5 | x = 571.5 | x = 698.5 | Door 1 | 1482.8 |
| 1360 | 2334 | 1013 | 342 | 355 | 998 | 2324 | 1360 | 2317.22 | 997.036 | 350.829 | 352.19 | 1001.55 | 2326.43 | Door 2 | 1481.94 |
| 1200 | 2750 | 1290 | 450 | 468 | 1301 | 2761 | 1200 | 2756.24 | 1287.08 | 458.359 | 459.962 | 1292.42 | 2767.3 | Door 3 | 1484.98 |
| 1040 | 2820 | 1356 | 505 | 495 | 1365 | 2815 | 1040 | 2808.4 | 1360.6 | 506.455 | 508.246 | 1366.59 | 2820.84 | Door 4 | 1487.06 |
| 880 | 2777 | 1390 | 530 | 529 | 1397 | 2836 | 880 | 2820.21 | 1381.13 | 524.812 | 526.72 | 1387.5 | 2833.47 | Door 5 | 1479.7 |
| 720 | 2857 | 1395 | 532 | 531 | 1401 | 2869 | 720 | 2822.15 | 1385.8 | 529.527 | 531.474 | 1392.31 | 2835.68 | All doors | 1483.3 |
| 560 | 2849 | 1360 | 520 | 533 | 1373 | 2849 | 560 | 2820.21 | 1381.13 | 524.812 | 526.72 | 1387.5 | 2833.47 |   |   |
| 400 | 2877 | 1395 | 514 | 500 | 1380 | 2788 | 400 | 2808.4 | 1360.6 | 506.455 | 508.246 | 1366.59 | 2820.84 | Measured / model, average | 1.0003 |
| 240 | 2704 | 1299 | 463 | 459 | 1311 | 2766 | 240 | 2756.24 | 1287.08 | 458.359 | 459.962 | 1292.42 | 2767.3 | RMS point difference | 0.0109 |
| 80 | 2332 | 987 | 355 | 351 | 989 | 2331 | 80 | 2317.22 | 997.036 | 350.829 | 352.19 | 1001.55 | 2326.43 | The measured max:min runs up to 4% above the model because it picks the extreme readings. |   |
| Door 2 |   |   |   |   |   |   | Door 2 model |   |   |   |   |   |   |   |   |
| Height (mm) | x = 63.5 | x = 190.5 | x = 317.5 | x = 444.5 | x = 571.5 | x = 698.5 | Height (mm) | x = 63.5 | x = 190.5 | x = 317.5 | x = 444.5 | x = 571.5 | x = 698.5 |   |   |
| 1360 | 2300 | 989 | 353 | 350 | 1009 | 2318 | 1360 | 2326.76 | 1002.62 | 354.237 | 354.342 | 1002.95 | 2327.38 |   |   |
| 1200 | 2752 | 1306 | 459 | 467 | 1315 | 2769 | 1200 | 2767.67 | 1293.63 | 462.288 | 462.402 | 1293.99 | 2768.35 |   |   |
| 1040 | 2764 | 1347 | 520 | 508 | 1386 | 2875 | 1040 | 2821.24 | 1367.9 | 510.789 | 510.912 | 1368.29 | 2821.97 |   |   |
| 880 | 2851 | 1396 | 523 | 524 | 1391 | 2849 | 880 | 2833.9 | 1388.88 | 529.4 | 529.527 | 1389.29 | 2834.65 |   |   |
| 720 | 2857 | 1384 | 534 | 529 | 1397 | 2853 | 720 | 2836.11 | 1393.71 | 534.201 | 534.329 | 1394.12 | 2836.88 |   |   |
| 560 | 2815 | 1382 | 529 | 530 | 1359 | 2823 | 560 | 2833.9 | 1388.88 | 529.4 | 529.527 | 1389.29 | 2834.65 |   |   |
| 400 | 2828 | 1363 | 513 | 512 | 1361 | 2789 | 400 | 2821.24 | 1367.9 | 510.789 | 510.912 | 1368.29 | 2821.97 |   |   |
| 240 | 2711 | 1277 | 458 | 451 | 1298 | 2777 | 240 | 2767.67 | 1293.63 | 462.288 | 462.402 | 1293.99 | 2768.35 |   |   |
| 80 | 2349 | 1013 | 354 | 356 | 1005 | 2297 | 80 | 2326.76 | 1002.62 | 354.237 | 354.342 | 1002.95 | 2327.38 |   |   |
| Door 3 |   |   |   |   |   |   | Door 3 model |   |   |   |   |   |   |   |   |
| Height (mm) | x = 63.5 | x = 190.5 | x = 317.5 | x = 444.5 | x = 571.5 | x = 698.5 | Height (mm) | x = 63.5 | x = 190.5 | x = 317.5 | x = 444.5 | x = 571.5 | x = 698.5 |   |   |
| 1360 | 2290 | 1006 | 358 | 362 | 1022 | 2364 | 1360 | 2327.41 | 1003.06 | 354.535 | 354.535 | 1003.06 | 2327.41 |   |   |
| 1200 | 2775 | 1273 | 467 | 462 | 1280 | 2799 | 1200 | 2768.38 | 1294.11 | 462.613 | 462.613 | 1294.11 | 2768.38 |   |   |
| 1040 | 2793 | 1377 | 510 | 518 | 1406 | 2880 | 1040 | 2822.01 | 1368.42 | 511.136 | 511.136 | 1368.42 | 2822.01 |   |   |
| 880 | 2854 | 1401 | 532 | 532 | 1396 | 2877 | 880 | 2834.69 | 1389.42 | 529.76 | 529.76 | 1389.42 | 2834.69 |   |   |
| 720 | 2825 | 1374 | 524 | 536 | 1395 | 2883 | 720 | 2836.92 | 1394.26 | 534.565 | 534.565 | 1394.26 | 2836.92 |   |   |
| 560 | 2823 | 1371 | 529 | 522 | 1384 | 2811 | 560 | 2834.69 | 1389.42 | 529.76 | 529.76 | 1389.42 | 2834.69 |   |   |
| 400 | 2807 | 1360 | 509 | 520 | 1360 | 2760 | 400 | 2822.01 | 1368.42 | 511.136 | 511.136 | 1368.42 | 2822.01 |   |   |
| 240 | 2808 | 1297 | 461 | 461 | 1302 | 2793 | 240 | 2768.38 | 1294.11 | 462.613 | 462.613 | 1294.11 | 2768.38 |   |   |
| 80 | 2297 | 987 | 354 | 353 | 968 | 2281 | 80 | 2327.41 | 1003.06 | 354.535 | 354.535 | 1003.06 | 2327.41 |   |   |
| Door 4 |   |   |   |   |   |   | Door 4 model |   |   |   |   |   |   |   |   |
| Height (mm) | x = 63.5 | x = 190.5 | x = 317.5 | x = 444.5 | x = 571.5 | x = 698.5 | Height (mm) | x = 63.5 | x = 190.5 | x = 317.5 | x = 444.5 | x = 571.5 | x = 698.5 |   |   |
| 1360 | 2324 | 1011 | 348 | 355 | 995 | 2326 | 1360 | 2327.38 | 1002.95 | 354.342 | 354.237 | 1002.62 | 2326.76 |   |   |
| 1200 | 2771 | 1297 | 467 | 456 | 1292 | 2779 | 1200 | 2768.35 | 1293.99 | 462.402 | 462.288 | 1293.63 | 2767.67 |   |   |
| 1040 | 2846 | 1369 | 505 | 505 | 1368 | 2857 | 1040 | 2821.97 | 1368.29 | 510.912 | 510.789 | 1367.9 | 2821.24 |   |   |
| 880 | 2800 | 1360 | 535 | 531 | 1375 | 2824 | 880 | 2834.65 | 1389.29 | 529.527 | 529.4 | 1388.88 | 2833.9 |   |   |
| 720 | 2884 | 1393 | 538 | 538 | 1427 | 2875 | 720 | 2836.88 | 1394.12 | 534.329 | 534.201 | 1393.71 | 2836.11 |   |   |
| 560 | 2851 | 1404 | 532 | 526 | 1402 | 2824 | 560 | 2834.65 | 1389.29 | 529.527 | 529.4 | 1388.88 | 2833.9 |   |   |
| 400 | 2787 | 1380 | 518 | 516 | 1362 | 2806 | 400 | 2821.97 | 1368.29 | 510.912 | 510.789 | 1367.9 | 2821.24 |   |   |
| 240 | 2821 | 1291 | 460 | 455 | 1279 | 2787 | 240 | 2768.35 | 1293.99 | 462.402 | 462.288 | 1293.63 | 2767.67 |   |   |
| 80 | 2320 | 1008 | 350 | 358 | 1009 | 2304 | 80 | 2327.38 | 1002.95 | 354.342 | 354.237 | 1002.62 | 2326.76 |   |   |
| Door 5 |   |   |   |   |   |   | Door 5 model |   |   |   |   |   |   |   |   |
| Height (mm) | x = 63.5 | x = 190.5 | x = 317.5 | x = 444.5 | x = 571.5 | x = 698.5 | Height (mm) | x = 63.5 | x = 190.5 | x = 317.5 | x = 444.5 | x = 571.5 | x = 698.5 |   |   |
| 1360 | 2316 | 1010 | 348 | 353 | 995 | 2352 | 1360 | 2326.43 | 1001.55 | 352.19 | 350.829 | 997.036 | 2317.22 |   |   |
| 1200 | 2754 | 1313 | 455 | 457 | 1284 | 2794 | 1200 | 2767.3 | 1292.42 | 459.962 | 458.359 | 1287.08 | 2756.24 |   |   |
| 1040 | 2795 | 1372 | 511 | 516 | 1362 | 2786 | 1040 | 2820.84 | 1366.59 | 508.246 | 506.455 | 1360.6 | 2808.4 |   |   |
| 880 | 2839 | 1383 | 522 | 521 | 1360 | 2826 | 880 | 2833.47 | 1387.5 | 526.72 | 524.812 | 1381.13 | 2820.21 |   |   |
| 720 | 2861 | 1387 | 534 | 536 | 1393 | 2831 | 720 | 2835.68 | 1392.31 | 531.474 | 529.527 | 1385.8 | 2822.15 |   |   |
| 560 | 2808 | 1389 | 533 | 519 | 1386 | 2828 | 560 | 2833.47 | 1387.5 | 526.72 | 524.812 | 1381.13 | 2820.21 |   |   |
| 400 | 2843 | 1340 | 505 | 504 | 1380 | 2758 | 400 | 2820.84 | 1366.59 | 508.246 | 506.455 | 1360.6 | 2808.4 |   |   |
| 240 | 2729 | 1288 | 453 | 468 | 1280 | 2773 | 240 | 2767.3 | 1292.42 | 459.962 | 458.359 | 1287.08 | 2756.24 |   |   |
| 80 | 2326 | 998 | 356 | 344 | 994 | 2336 | 80 | 2326.43 | 1001.55 | 352.19 | 350.829 | 997.036 | 2317.22 |   |   |

… (more columns in the original file)

**Sheet: Board\_light**

| Light from each board position, by height and sideways distance |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lux on the product plane from one board, at the design current. Columns are distance from the bar in mm. Position 1 = bottom, 2 = middle, 3 = top. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | Mullion bar, toward the right-hand door side (lux) |   |   |   |   |   |   |   |   |   |   |   |   |
| Height | Position | Key | 63.5 | 190.5 | 317.5 | 444.5 | 571.5 | 698.5 | 825.5 | 952.5 | 1079.5 | 1206.5 | 1333.5 | 1460.5 | 1587.5 |
| 1360 | 1 | 13601 | 1.2404 | 3.2354 | 4.7712 | 4.889 | 4.0001 | 3.007 | 2.2042 | 1.6013 | 1.163 | 0.8446 | 0.6138 | 0.4467 | 0.3256 |
| 1360 | 2 | 13602 | 4.7725 | 19.0751 | 23.514 | 17.2709 | 10.3969 | 6.114 | 3.6635 | 2.2337 | 1.3819 | 0.8777 | 0.5857 | 0.3997 | 0.277 |
| 1360 | 3 | 13603 | 1255.13 | 1318.29 | 540.129 | 198.868 | 76.4049 | 33.3723 | 16.1477 | 8.4763 | 4.6955 | 2.6917 | 1.6153 | 1.0586 | 0.7105 |
| 1200 | 1 | 12001 | 2.2615 | 6.1871 | 9.2187 | 8.7321 | 6.6375 | 4.7063 | 3.2646 | 2.2488 | 1.5593 | 1.096 | 0.7751 | 0.5523 | 0.396 |
| 1200 | 2 | 12002 | 16.3365 | 64.9134 | 60.426 | 35.2374 | 17.9577 | 9.4113 | 5.1718 | 2.9717 | 1.7529 | 1.0602 | 0.6812 | 0.4565 | 0.3117 |
| 1200 | 3 | 12003 | 1488.56 | 1653.89 | 660.349 | 232.21 | 85.8339 | 36.4466 | 17.297 | 8.9447 | 4.9061 | 2.7916 | 1.6561 | 1.0822 | 0.7247 |
| 1040 | 1 | 10401 | 4.4861 | 13.7204 | 19.2198 | 16.4352 | 11.4155 | 7.4785 | 4.8597 | 3.1601 | 2.0716 | 1.393 | 0.9596 | 0.6687 | 0.4708 |
| 1040 | 2 | 10402 | 121.502 | 263.484 | 150.839 | 66.6377 | 28.6313 | 13.4434 | 6.8364 | 3.7209 | 2.1126 | 1.2329 | 0.7615 | 0.5035 | 0.3402 |
| 1040 | 3 | 10403 | 1288.86 | 1370 | 557.03 | 203.582 | 77.7325 | 33.8098 | 16.311 | 8.5432 | 4.7263 | 2.7065 | 1.6213 | 1.062 | 0.7125 |
| 880 | 1 | 8801 | 10.108 | 36.4252 | 44.7064 | 33.0512 | 20.0425 | 11.8615 | 7.1418 | 4.3702 | 2.7124 | 1.7274 | 1.1543 | 0.7882 | 0.5464 |
| 880 | 2 | 8802 | 557.7 | 675.539 | 278.495 | 102.219 | 39.0908 | 17.01 | 8.2054 | 4.2992 | 2.3785 | 1.3617 | 0.8159 | 0.5346 | 0.3587 |
| 880 | 3 | 8803 | 295.337 | 552.898 | 307.21 | 134.174 | 57.3668 | 26.8765 | 13.6517 | 7.4225 | 4.2118 | 2.4575 | 1.5164 | 1.0021 | 0.677 |
| 720 | 1 | 7201 | 34.7857 | 122.657 | 114.652 | 67.4697 | 34.6796 | 18.2952 | 10.1034 | 5.8244 | 3.4445 | 2.089 | 1.3446 | 0.9015 | 0.6159 |
| 720 | 2 | 7202 | 650.796 | 830.556 | 335.068 | 117.971 | 43.5408 | 18.4579 | 8.7465 | 4.519 | 2.4772 | 1.4086 | 0.8351 | 0.5457 | 0.3654 |
| 720 | 3 | 7203 | 38.418 | 136.498 | 123.809 | 71.3662 | 36.1576 | 18.8938 | 10.3628 | 5.9458 | 3.5042 | 2.1176 | 1.3585 | 0.9098 | 0.6209 |
| 560 | 1 | 5601 | 259.371 | 498.298 | 287.721 | 128.307 | 55.5464 | 26.23 | 13.3979 | 7.3118 | 4.1601 | 2.4326 | 1.5056 | 0.9957 | 0.6731 |
| 560 | 2 | 5602 | 557.7 | 675.539 | 278.495 | 102.219 | 39.0908 | 17.01 | 8.2054 | 4.2992 | 2.3785 | 1.3617 | 0.8159 | 0.5346 | 0.3587 |
| 560 | 3 | 5603 | 10.6548 | 39.685 | 48.1136 | 35.0056 | 20.9734 | 12.2992 | 7.3557 | 4.4792 | 2.768 | 1.7554 | 1.1698 | 0.7976 | 0.5522 |
| 400 | 1 | 4001 | 1255.13 | 1318.29 | 540.129 | 198.868 | 76.4049 | 33.3723 | 16.1477 | 8.4763 | 4.6955 | 2.6917 | 1.6153 | 1.0586 | 0.7105 |
| 400 | 2 | 4002 | 121.502 | 263.484 | 150.839 | 66.6377 | 28.6313 | 13.4434 | 6.8364 | 3.7209 | 2.1126 | 1.2329 | 0.7615 | 0.5035 | 0.3402 |
| 400 | 3 | 4003 | 4.7044 | 14.717 | 20.5416 | 17.3523 | 11.9384 | 7.7622 | 5.0159 | 3.2454 | 2.118 | 1.4183 | 0.9748 | 0.6782 | 0.4768 |
| 240 | 1 | 2401 | 1488.56 | 1653.89 | 660.349 | 232.21 | 85.8339 | 36.4466 | 17.297 | 8.9447 | 4.9061 | 2.7916 | 1.6561 | 1.0822 | 0.7247 |
| 240 | 2 | 2402 | 16.3365 | 64.9134 | 60.426 | 35.2374 | 17.9577 | 9.4113 | 5.1718 | 2.9717 | 1.7529 | 1.0602 | 0.6812 | 0.4565 | 0.3117 |
| 240 | 3 | 2403 | 2.3615 | 6.5471 | 9.7372 | 9.1721 | 6.9252 | 4.8829 | 3.37 | 2.311 | 1.5954 | 1.1179 | 0.7889 | 0.5612 | 0.4018 |
| 80 | 1 | 801 | 1288.86 | 1370 | 557.03 | 203.582 | 77.7325 | 33.8098 | 16.311 | 8.5432 | 4.7263 | 2.7065 | 1.6213 | 1.062 | 0.7125 |
| 80 | 2 | 802 | 4.7725 | 19.0751 | 23.514 | 17.2709 | 10.3969 | 6.114 | 3.6635 | 2.2337 | 1.3819 | 0.8777 | 0.5857 | 0.3997 | 0.277 |
| 80 | 3 | 803 | 1.2906 | 3.3895 | 5.0238 | 5.1065 | 4.1602 | 3.1141 | 2.2734 | 1.6447 | 1.1908 | 0.8628 | 0.6257 | 0.4545 | 0.3309 |
| Whole bar, three boards added (lux) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Height |   |   | 63.5 | 190.5 | 317.5 | 444.5 | 571.5 | 698.5 | 825.5 | 952.5 | 1079.5 | 1206.5 | 1333.5 | 1460.5 | 1587.5 |
| 1360 |   |   | 1261.14 | 1340.6 | 568.414 | 221.028 | 90.8019 | 42.4933 | 22.0153 | 12.3113 | 7.2404 | 4.414 | 2.8149 | 1.905 | 1.3131 |
| 1200 |   |   | 1507.15 | 1724.99 | 729.993 | 276.18 | 110.429 | 50.5643 | 25.7334 | 14.1652 | 8.2183 | 4.9478 | 3.1124 | 2.091 | 1.4323 |
| 1040 |   |   | 1414.85 | 1647.2 | 727.089 | 286.655 | 117.779 | 54.7316 | 28.0071 | 15.4242 | 8.9105 | 5.3323 | 3.3424 | 2.2342 | 1.5235 |
| 880 |   |   | 863.145 | 1264.86 | 630.411 | 269.444 | 116.5 | 55.748 | 28.9989 | 16.0919 | 9.3027 | 5.5466 | 3.4866 | 2.3248 | 1.582 |
| 720 |   |   | 724 | 1089.71 | 573.529 | 256.807 | 114.378 | 55.6468 | 29.2126 | 16.2892 | 9.4259 | 5.6152 | 3.5382 | 2.3571 | 1.6022 |
| 560 |   |   | 827.726 | 1213.52 | 614.329 | 265.531 | 115.611 | 55.5392 | 28.959 | 16.0902 | 9.3067 | 5.5497 | 3.4913 | 2.3279 | 1.5841 |
| 400 |   |   | 1381.34 | 1596.49 | 711.51 | 282.858 | 116.975 | 54.5779 | 28 | 15.4426 | 8.926 | 5.3428 | 3.3517 | 2.2403 | 1.5275 |
| 240 |   |   | 1507.25 | 1725.35 | 730.512 | 276.62 | 110.717 | 50.7408 | 25.8387 | 14.2274 | 8.2544 | 4.9698 | 3.1262 | 2.0999 | 1.4382 |
| 80 |   |   | 1294.93 | 1392.46 | 585.568 | 225.96 | 92.2896 | 43.0379 | 22.2478 | 12.4216 | 7.2991 | 4.4469 | 2.8328 | 1.9163 | 1.3204 |

… (more columns in the original file)

… (5 more sheets in the original file: Optics\_A, Optics\_B, Optics\_C, Optics\_today, IES)

## FV-5\_light\_bar\_design\_note.pdf

[Open the file](output/FV-5_light_bar_design_note.pdf) · PDF, 126 KB

```
--- page 1 of 2 ---
FV-5 light bars: design note
For Gloria Hansen and Alexander Hall. June 2026. Calculations: FV-5_light_bar_calcs.xlsx. Board drawings: FV-5_light_bar_boards.dxf.
We cannot say 2.0. The best design that meets our lighting spec saves 1.88 kWh a day, all in: 4.66 down to
2.78, or 40%. LEDs at the high end of their voltage range bring that to 1.82, so plan on 1.8 for the spec sheet,
once a first case has been tested. The lighting material comes to $132.34 a case against the $142 limit. The
dark stripe down the middle of each door gets twice the light it has today.
Today is Marvin Medina's test TR-1187. New is calculated. The same model run on today's bars matches his 270 readings, with no offset in the
average and 1.1% point to point.
What was asked
Limit
New design
Today
Average light in the dimmest door, after 50,000 h
1,250 lux or more
1,261 lux
1,480 lux (new LEDs, 24 C)
Brightest to dimmest point in a door
2.5 to 1 or better
2.45 to 1
8.4 to 1
Lighting material per case
$142
$132.34
not costed
All-in saving
2.0 kWh/day
1.88 typical, 1.82 with
high-voltage LEDs
What we picked
Board
Where
LEDs
Lens
A, 8 per case
Mullions, top and bottom
32, two strings of 16
Orrin RF-70S, one-sided, pointing left and right
in turn
B, 4 per case
Mullions, middle
16, one string
Orrin RF-70D, two-sided
C, 6 per case
End frames, all positions
16, one string
Orrin RF-70S, all pointing toward the door
All 416 LEDs are Brightmoor BM3030-D, flux rank S7, run at about 42 mA. One Tarrant TX-60 driver in the canopy
feeds all six bars at 1,090 mA.
LED. At the low current we need, the Brightmoor part gives more light per watt than the Halden, and it keeps 92% of its
light at 50,000 hours against 86%. Boards. The top and bottom of a door need more light than the middle, so board A
has twice the LEDs. The end frames only have a door on one side, so one-sided lenses there stop us lighting the side of
the case. Driver. At 78% load the TX-60 runs at 89.5% on our 120 V circuit. Today's drivers measure 85.4%.
Why not 2.0
The LEDs themselves drop from 106 W to 47 W. Some of that comes back: today a quarter of each bar's heat helps
keep the door frames from sweating. With cooler bars the frame heaters have to make it up, from 19 W to 34 W. That
costs 0.36 kWh a day before the compressor is counted.
One LED on the table gets there. The Corvane CV3030-X in the same boards would save 2.04 typical and 1.99 at the
high end of its voltage range, for $137.75. Our spec needs a 50,000-hour figure based on the maker's own life test.
Corvane has published 6,000 hours, which supports a claim to 36,000. At 9,000 hours it would support 54,000. If you
want 2.0, ask Corvane when that reading is due. The design would then need re-running on the new data.

--- page 2 of 2 ---
What we passed on
Option
Saving,
kWh/day
Cost
Why not
Corvane CV3030-X LED
2.04
$137.75
Life data too short for our 50,000 h rule
Halden HL2835-G4 LED
1.76
$117.36
Meets spec and is $15 cheaper, but uses more power
RF-62D lens on the mullions
2.00
$130.07
Keeps the dark stripe: 5.7 to 1
RF-70D lens on board A
1.91
$132.63
2.52 to 1 once the warmer boards' extra current is counted
RF-70D on every board
1.67
$141.62
Half the end-frame light goes into the side of the case, and contrast
sits right at 2.5 to 1
17 LEDs in a string, not 16
1.90
$136.38
0.01 better for $4 more. Can pass the driver's 50 V limit on a cold
start if a high-voltage LED is taken at its full rating
Two TX-40 drivers
1.84
$146.54
Over cost
Tarrant HV-75 driver
n/a
n/a
Output is not Class 2, so it cannot feed the door harness. Its 94.2%
is at 277 V
Safety points for Alexander
The TX-60 has a UL 1310 Class 2 output. On a -29 C start with the highest-voltage LEDs the strings need 48.0 V at
most, and the driver shuts down above 50 V. Power factor is rated 0.93 or better at this load. One driver now feeds the
whole case, where today each of two feeds half. If it fails, all five doors go dark.
What has to happen for these numbers to hold
• Build each case set from one LED reel. The contrast figure has only 2% to spare, and it passes only if the boards in
a case match within about 1%. One reel is one brightness rank and one voltage bin, and it makes 11 to 12 case sets.
Mixing voltage bins in a case would throw the light far out, because all the strings share one voltage. Replacement
boards for the field must match the bin too.
• Get the TX-60 output current tolerance from Tarrant. It is not on the datasheet, and average light has only 0.9% to
spare. Covering a 5% tolerance would take 1,150 mA. That drops the saving to 1.81 typical and 1.75 with
high-voltage LEDs, so the spec sheet number would be about 1.7.
• Test a first case before printing a number. With new LEDs at 24 C, every door should average 1,286 lux or more.
A 2% contrast margin is smaller than the 3% uncertainty of our light meter.
• Set the frame heaters to 6.2 W per mullion and 4.5 W per end frame. If every case gets one fixed setting, use 6.3
and 4.6, which costs about 0.02 kWh a day.
If one reel per case set is not workable, use boards A, B, A on the end frames as well. Contrast improves to 2.37 to 1
with two board types instead of three, but the saving falls to 1.63 kWh a day and the cost rises to $142.77, 77 cents
over.
The Brightmoor quote lapses around August 10. The longest lead time is the TX-60, at 10 weeks.
```
