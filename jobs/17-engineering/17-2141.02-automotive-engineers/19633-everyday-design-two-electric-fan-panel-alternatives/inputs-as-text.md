# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 3400\_duty\_and\_fan\_baseline.xlsx

[Open the file](inputs/3400_duty_and_fan_baseline.xlsx) · Excel workbook, 10 KB

**Sheet: Duty**

| 3400 series annual duty, average per bus |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Telematics, buses 3404, 3409, 3417, 3420, 3425. July 2024 to June 2025. Pulled by M. Welch 2026-03-24. |   |   |   |   |   |   |
| Airflow needed = steady airflow through each core to hold setpoint in that mode (Millcreek simulation on our logged heat loads). |   |   |   |   |   |   |
| Season | Mode | Hours per year | Average engine rpm | Radiator airflow needed (kg/s) | CAC airflow needed (kg/s) | Hydraulic fan on HIGH (% of time) |
| Warm (above 24 C) | Layover idle | 305 | 700 | 0.55 | 0.1 | 35 |
| Warm (above 24 C) | Stop dwell | 262 | 700 | 0.8 | 0.12 | 60 |
| Warm (above 24 C) | Urban under 20 mph | 418 | 1180 | 1.5 | 0.35 | 72 |
| Warm (above 24 C) | Arterial 20-40 mph | 212 | 1450 | 2 | 0.6 | 78 |
| Warm (above 24 C) | Grade / SE-SW Fwy | 58 | 1780 | 2.7 | 0.9 | 91 |
| Mild (10 to 24 C) | Layover idle | 288 | 700 | 0.3 | 0.05 | 11 |
| Mild (10 to 24 C) | Stop dwell | 241 | 700 | 0.45 | 0.08 | 20 |
| Mild (10 to 24 C) | Urban under 20 mph | 392 | 1180 | 0.95 | 0.25 | 38 |
| Mild (10 to 24 C) | Arterial 20-40 mph | 205 | 1450 | 1.35 | 0.45 | 47 |
| Mild (10 to 24 C) | Grade / SE-SW Fwy | 51 | 1780 | 1.95 | 0.7 | 66 |
| Cold (below 10 C) | Layover idle | 296 | 700 | 0 | 0 | 0 |
| Cold (below 10 C) | Stop dwell | 224 | 700 | 0.1 | 0.05 | 3 |
| Cold (below 10 C) | Urban under 20 mph | 355 | 1180 | 0.45 | 0.15 | 10 |
| Cold (below 10 C) | Arterial 20-40 mph | 176 | 1450 | 0.7 | 0.3 | 16 |
| Cold (below 10 C) | Grade / SE-SW Fwy | 44 | 1780 | 1.1 | 0.5 | 31 |
| Total |   | 3527 |   |   |   |   |
| Fuel used, same five buses, average: 9,310 gal per bus per year. Fleet in service: 26 buses (3401 to 3426). |   |   |   |   |   |   |
| Fan valve is either HIGH or LOW. LOW is the rest of the time. |   |   |   |   |   |   |

**Sheet: Hydraulic fan test**

| Hydraulic fan drive, bus 3417, in-line flow meter and pressure gauge at pump outlet |   |   |   |   |   |
|---|---|---|---|---|---|
| Shop test 2026-03-11, oil at 70 C. O. Wagner / M. Reynolds. |   |   |   |   |   |
| Fan pump is gear driven at engine speed and serves the fan only. Steering has its own pump. Pump overall efficiency 0.82 (maker data). |   |   |   |   |   |
| Engine rpm | Pump flow (L/min) | Pressure, fan HIGH (bar) | Pressure, fan LOW (bar) | Fan rpm, HIGH | Fan rpm, LOW |
| 700 | 18.6 | 19 | 11 | 690 | 310 |
| 1000 | 26.9 | 37 | 14 | 975 | 355 |
| 1300 | 35.2 | 61 | 17 | 1260 | 400 |
| 1600 | 43.4 | 92 | 20 | 1545 | 440 |
| 1900 | 51.6 | 129 | 24 | 1835 | 480 |
| 2200 | 59.7 | 171 | 28 | 2110 | 520 |
| HIGH is the fail-safe position, valve de-energized. |   |   |   |   |   |
| Case drain weep noted at fan motor, about 1 drip per 10 s. Third motor on this bus since 2021. |   |   |   |   |   |

**Sheet: Bus air restriction**

| Inlet screen plus engine compartment exhaust, bus 3417 |   |
|---|---|
| Measured 2026-03-12 with calibrated blower, side door closed. Both cores removed. Air at 1.20 kg/m3, use as read. |   |
| Total module airflow (kg/s) | Pressure drop (Pa) |
| 2 | 11 |
| 3 | 26 |
| 4.5 | 58 |
| 5.2 | 77 |

## 3400\_electrical\_load.xlsx

[Open the file](inputs/3400_electrical_load.xlsx) · Excel workbook, 9 KB

**Sheet: Connected load**

| 3400 series continuous electrical load at 28 V |   |   |   |
|---|---|---|---|
| M. Reynolds, clamp meter on bus 3417 and 3409, 2026-03-13. Hot day and cold day columns are separate conditions. |   |   |   |
| Load | Detail | Hot day (A) | Cold day (A) |
| Evaporator blowers, roof A/C | 2 units, high speed | 34 | 22 |
| Condenser fans, roof A/C | 4 x 6.5 A | 26 | 0 |
| A/C clutch and controls |   | 3.5 | 0.5 |
| Floor heater blowers | 2 units | 0 | 9 |
| Engine and transmission controls |   | 9.5 | 9.5 |
| Hydraulic fan control valve | LOW position | 1.5 | 1.5 |
| Interior lighting | LED | 6 | 6 |
| Exterior lighting | LED, headlamps on | 7.5 | 7.5 |
| Destination signs | Front, side, rear | 4 | 4 |
| Door controls and interlock |   | 1.5 | 1.5 |
| Cameras, telematics, passenger Wi-Fi |   | 6.5 | 6.5 |
| Passenger counters and fareless tally unit |   | 1 | 1 |
| USB charging | 10 ports, average | 3.5 | 3.5 |
| Air dryer heater |   | 0 | 3.5 |
| Battery charge allowance |   | 9 | 11 |
| Total |   | 113.5 | 87 |
| Wipers, ramp and horn are intermittent and left out. |   |   |   |

**Sheet: Alternators**

| 28 V alternators that fit the 3400 accessory drive |   |   |
|---|---|---|
| Hot output at 93 C ambient under hood. Efficiency is shaft to DC output and includes the belt. |   |   |
| Item | Fitted now | Option |
| Model | Ridgeway AL-270 | Ridgeway AL-400 |
| Hot output, engine governed speed (A) | 270 | 400 |
| Hot output, engine idle 700 rpm (A) | 172 | 235 |
| Efficiency, 40 to 85% load | 0.66 | 0.66 |
| Mass (kg) | 29 | 41 |
| Mounting | Pad mount, existing bracket | Pad mount, needs new bracket and 10-rib pulley |
| Stock | 4 on shelf | Order, 5 weeks |

## Boreas\_BX\_fan\_data\_sheet.pdf

[Open the file](inputs/Boreas_BX_fan_data_sheet.pdf) · PDF, 113 KB

```
--- page 1 of 2 ---
Boreas Axial Products   BX Series 28 V Brushless Fans
Data sheet BX-28-06, January 2026. Suction type, mounts to a flat panel downstream of the core. Sealed IP6K9K,
integral drive.
BX-225
BX-280
BX-385
Blade diameter (mm)
225
280
385
Frame, square (mm)
250
305
415
Bolt pitch, square, 4 holes (mm)
226
276
384
Panel cutout diameter (mm)
233
290
396
Depth behind panel, motor side (mm)
71
84
108
Minimum gap, core face to panel (mm)
50
50
60
Mass (kg)
2.3
3.1
5.2
Full speed (rpm)
4600
3900
2750
Nameplate current at 28 V (A)
9.5
15.5
19.5
Recommended fuse (A)
15
25
30
Panel bolt holes
6.6 dia, M6
6.6 dia, M6
6.6 dia, M6
Control and installation
• Speed is set by PWM from 30 to 100% of full speed. A command below 30% runs the fan at 30%.
• Loss of the PWM signal drives the fan to full speed. Soft start 4 s, so no inrush above nameplate current.
• Fans on one core share a plenum. Give all fans on a core the same speed command.
• When a fan stops, air can short-circuit back through its opening. Flap kits (BX-FK) are available for every size and
add no depth.

--- page 2 of 2 ---
BX Series performance at full speed, 28.0 V
Static pressure and input power, inlet air 1.20 kg/m3, fan on flat panel with the minimum gap above. Airflow is the
volume at the fan inlet. Standard fan laws apply for other speeds and densities.
BX-225
0.0
0.1
0.2
0.3
0.4
0.5
0.6
Pa
470
415
362
312
246
148
18
W
262
258
256
259
262
248
221
BX-280
0.0
0.1
0.2
0.3
0.4
0.5
0.6
0.7
0.8
0.9
Pa
575
520
468
428
395
358
310
243
150
28
W
432
425
418
414
415
420
424
418
396
352
BX-385
0.0
0.2
0.4
0.6
0.8
1.0
1.2
1.4
1.5
Pa
540
488
446
412
368
305
221
108
34
W
545
534
522
516
518
522
512
473
445
First row of each table is airflow in m3/s.
```

## MCW-1187-2\_core\_performance.xlsx

[Open the file](inputs/MCW-1187-2_core_performance.xlsx) · Excel workbook, 10 KB

**Sheet: Radiator**

| Millcreek Core Works   Quote MCW-1187-2   Radiator core |   |   |   |
|---|---|---|---|
| Core 1000 W x 870 H x 76 D mm. Coolant flow 5.0 kg/s, 50/50 glycol. Tested 2026-02-19. |   |   |   |
| Air-side pressure drop is corrected to 1.20 kg/m3 air. Q/ITD = heat rejected per deg C between coolant inlet and air inlet. |   |   |   |
| Face velocity, std air (m/s) | Air mass flow (kg/s) | Q/ITD (kW/C) | Air-side pressure drop (Pa) |
| 0.5 | 0.522 | 0.491 | 7 |
| 1 | 1.044 | 0.908 | 22 |
| 1.5 | 1.566 | 1.278 | 41 |
| 2 | 2.088 | 1.615 | 64 |
| 2.5 | 2.61 | 1.927 | 91 |
| 3 | 3.132 | 2.221 | 122 |
| 3.5 | 3.654 | 2.498 | 156 |
| 4 | 4.176 | 2.763 | 192 |
| 4.5 | 4.698 | 3.016 | 231 |
| 5 | 5.22 | 3.26 | 273 |

**Sheet: Charge air cooler**

| Millcreek Core Works   Quote MCW-1187-2   Charge air cooler core |   |   |   |
|---|---|---|---|
| Core 330 W x 870 H x 76 D mm. Charge air flow 0.30 kg/s (rated). Tested 2026-02-20. |   |   |   |
| Air-side pressure drop is corrected to 1.20 kg/m3 air. Q/ITD = heat rejected per deg C between charge air inlet and cooling air inlet. |   |   |   |
| Face velocity, std air (m/s) | Air mass flow (kg/s) | Q/ITD (kW/C) | Air-side pressure drop (Pa) |
| 0.5 | 0.172 | 0.126 | 6 |
| 1 | 0.345 | 0.1814 | 18 |
| 1.5 | 0.517 | 0.2149 | 34 |
| 2 | 0.689 | 0.236 | 53 |
| 2.5 | 0.861 | 0.2503 | 75 |
| 3 | 1.034 | 0.2606 | 100 |
| 3.5 | 1.206 | 0.2682 | 127 |
| 4 | 1.378 | 0.274 | 156 |
| 4.5 | 1.55 | 0.2786 | 187 |
| 5 | 1.723 | 0.2822 | 221 |

**Sheet: Rated heat loads**

| Heat loads at rated power, 8.9 L diesel, 280 hp at 2200 rpm |   |   |   |
|---|---|---|---|
| Supplied by Tiber Creek, used by MCW to size both cores. |   |   |   |
| Item | Value | Unit | Note |
| Heat to coolant | 125 | kW | Includes transmission oil cooler |
| Charge air heat | 36 | kW |   |
| Charge air temperature into cooler | 185 | C |   |
| Charge air flow | 0.3 | kg/s |   |

## VE-14-112\_rev\_C.dxf

[Open the file](inputs/VE-14-112_rev_C.dxf) · CAD drawing (DXF), 69 KB

```
Drawing with 87 objects on the layers 0, Defpoints, CORE, PANEL, HOLES, KEEPOUT, CENTER, EXISTING_FAN, ENGINE_LIMIT, DIM, TEXT, BORDER
Text in the drawing:
KO-1
HOSE
KO-2
DRAIN
EXISTING FAN OPENING DIA 813
(REMOVED WITH HYDRAULIC DRIVE)
CHARGE AIR
COOLER
330 x 870
RADIATOR
1000 x 870
80 WIDE
18x DIA 9 PANEL MOUNTING HOLES, M8 INTO MODULE SIDE CHANNELS (RE-USE)
VIEW FROM ENGINE SIDE (LOOKING OUTBOARD AT CORE REAR FACE)
0,0 = LOWER LEFT CORNER OF CHARGE AIR COOLER CORE
NEAREST ENGINE-SIDE HARDWARE (STATIC)
AIR
SECTION THROUGH CORE
CORE REAR FACE TO ENGINE SIDE
TIBER CREEK COACH & SHUTTLE  -  VEHICLE ENGINEERING
3400 COOLING MODULE, ENVELOPE FOR FAN PANEL
DWG VE-14-112
REV C
SCALE 1:5 ON A3
UNITS mm
DRAWN O. WAGNER
CHK R. HARRISON
DATE 2025-11-06
NOTES
1. PANEL 1400 x 920 OVERALL. HOLE CENTRES 12.5 mm FROM PANEL EDGE ALL ROUND.
2. 20 WIDE BULKHEAD BETWEEN CHARGE AIR COOLER AND RADIATOR IS SEALED TO THE PANEL.
3. KO-1: UPPER RADIATOR HOSE ELBOW. KO-2: DRAIN COCK ACCESS. BOTH FULL DEPTH.
4. REV C: KO-2 ADDED AFTER HOSE RE-ROUTE, BUSES 3401-3426.
```

## VE-14-112\_rev\_C.pdf

[Open the file](inputs/VE-14-112_rev_C.pdf) · PDF, 183 KB

1 drawn or scanned page (183 KB).

## VE-STD-07\_Rev4.docx

[Open the file](inputs/VE-STD-07_Rev4.docx) · Word document, 38 KB

#### VE-STD-07 Cooling and accessory drive retrofits

Rev 4, 9 January 2026. Owner: B. Boudreaux. Applies to all diesel buses over 26,000 lb GVWR.

##### 1. Cooling design condition

- Rated engine power, bus stationary, no ram air.

- Ambient 43 C. Add 4 C at the core face for recirculation.

- Coolant into the radiator (top tank) not above 102 C.

- Air density from actual temperature at 101.3 kPa.

- With every fan at full speed, each core must get at least 110% of the airflow it needs at this condition. The 10% covers core fouling.

##### 2. Calculation conventions

- Work in air mass flow. Correct core pressure drop and fan curves from 1.20 kg/m3 to the density at the design condition. Use mean core air density for the core and air-off density at the fan.

- Add the measured bus restriction at total module airflow.

- Annual fan energy: one line per duty mode, with each core's fans at the speed that gives the airflow needed. Use data sheet watts without density correction.

- Accessory shaft power to fuel: 0.213 kg of fuel per kWh at the crank (incremental, dyno 2023). Diesel 3.21 kg per US gal.

##### 3. Electrical

- Continuous load must not exceed 85% of alternator hot output. Check at governed speed with all fans at nameplate current, and at idle with fans at the warm-weather idle duty.

- Use the hot day load. Remove loads that go away with the retrofit.

- One fuse per fan.

##### 4. Packaging

- Fan frames: 10 mm minimum to each other, to the edge of their own core, and to any keep-out.

- A fan serves one core only. No fan may sit across a bulkhead.

- 25 mm minimum between any fan and engine-side hardware, for engine movement.

- Fan panels are 3 mm 5052-H32 aluminum, flat, with a spacer frame to set the gap to the core. Use the existing module bolt holes.

- Keep the gap to the core the same across the whole panel.

##### 5. Layout drawings

- Millimetres, A3 landscape, 1:5. Same view direction and 0,0 datum as the module envelope drawing.

- Show panel outline, cutouts, all holes, keep-outs, a section with gap, depth and clearance, and a fan table with position, model and centre coordinates.

- Dimension cutout centres from 0,0. Title block as VE-14-112.

- Concept layouts are issued at Rev P1 and marked FOR DESIGN REVIEW.

##### Revision history

| Rev | Date       | Change                                       |
|-----|------------|----------------------------------------------|
| 2   | 2021-05-17 | Fuel conversion factor added                 |
| 3   | 2023-10-02 | Factor updated from 2023 dyno runs           |
| 4   | 2026-01-09 | Electric fan rules added to sections 3 and 4 |
