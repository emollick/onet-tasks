# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ATP-FH-014\_RevC.docx

[Open the file](inputs/ATP-FH-014_RevC.docx) · Word document, 40 KB

**Acceptance Test Procedure ATP-FH-014**

Flood gate hoists, 10 ton, electric wire rope, stations with 10 ft gates

| **Revision** | **Date**   | **Prepared** | **Approved** | **Change**                                                                     |
|--------------|------------|--------------|--------------|--------------------------------------------------------------------------------|
| A            | 05/18/2021 | G. Li        | D. Nichols   | First issue                                                                    |
| B            | 09/09/2023 | G. Li        | D. Nichols   | Position transmitter check added (7.9)                                         |
| C            | 10/14/2025 | G. Li        | D. Nichols   | Insulation reading after heat run added (6.4). Gate travel corrected to 10 ft. |

#### 1 Purpose and scope

This procedure covers shop acceptance of rebuilt flood gate hoists before they are returned to a pumping station. It applies to hoists rebuilt outside the District and to hoists rebuilt in our own shop. Each hoist is tested as an assembly except for the motor, which is run separately on the dynamometer bench before it is coupled.

Flood gates close against the river while the station pumps are running. A hoist that will not release, will not hold or trips out early leaves the gate where it is, so the results are used by Operations to decide what is hung and what stays in the shop.

#### 2 References

- NEMA MG 1, Motors and Generators

- IEEE Std 112, Test Procedure for Polyphase Induction Motors and Generators

- IEEE Std 43, Testing Insulation Resistance of Electric Machinery

- Rebuilder's data sheet for the hoist under test

- BMSFD EM-003, Control of test instruments

#### 3 Hoist description

Motor, spring-set shoe brake with ac release coil, helical-worm reducer, grooved drum, two-part wire rope, geared limit switch, drum-driven position transmitter, and a load-sensing overload cutout on the rope dead end. Design values:

| **Item**             | **Value**                                                             |
|----------------------|-----------------------------------------------------------------------|
| Rated line load      | 20,000 lbf                                                            |
| Rated hoisting speed | 12 ft/min                                                             |
| Motor                | 10 HP, 460 V, 3 ph, 60 Hz, 13.2 A, 60 minute duty, Class F insulation |
| Brake torque setting | 35 lb-ft at the motor shaft, coil 460 V ac                            |
| Position transmitter | 0 to 120 in = 4 to 20 mA                                              |

#### 4 Test stands

DY-2 motor dynamometer bench, fed from MCC-2. DAQ records torque, speed, line voltages and currents, input power and three thermocouples: shop air, motor frame, and stator end turn.

TT-1 load tower, fed from MCC-4. Line load is applied by a weight basket for travelling tests and by the hydraulic cylinder for static and cutout tests. Load is measured by cell LC-101 with conditioner SC-204. Hook position is measured by laser LP-06. Brake coil voltage for 7.5 comes from the separate variable supply, not from MCC-4.

#### 5 General conditions

- Shop air between 10 and 40 °C.

- Motor supply 460 V, plus or minus 5 %, 60 Hz.

- Instruments identified in the test log and within their calibration interval.

- DY-2 DAQ running before the insulation and cold resistance readings are taken.

- Load channel zero and shunt readings recorded in the DAQ header at the start of each tower day.

- Every run is logged, including runs that are stopped or repeated.

#### 6 Motor bench tests (DY-2)

##### 6.1 Winding resistance balance

Measure the three line-to-line resistances cold with the micro-ohmmeter. Unbalance is the largest deviation from the average, divided by the average. Limit 2.0 %.

##### 6.2 Insulation resistance before heat run

500 V dc, winding to frame, one-minute reading. Correct to 40 °C using KT = 0.5^((40 - T)/10), where T is the winding temperature in °C. Corrected value not less than 100 megohms.

##### 6.3 Heat run

Run the motor at rated torque, 30.1 lb-ft, for its 60 minute time rating. After shutdown measure the resistance between T1 and T2 and go on reading it for ten minutes. Determine the temperature rise by the resistance method in accordance with IEEE 112 and NEMA MG 1. Windings are copper. Rise not more than 80 °C at rated load.

##### 6.4 Insulation resistance after heat run

Repeat 6.2 within 30 minutes of shutdown. Same correction, same limit.

#### 7 Hoist tests (TT-1)

Rated load means 20,000 lbf plus or minus 5 %.

##### 7.1 Hoisting and lowering speed

Raise and lower rated load through at least 100 in. Speed is taken over the steady part of the travel. 12 ft/min plus or minus 10 % in both directions.

##### 7.2 Line current

No phase above motor nameplate current while raising rated load, steady travel.

##### 7.3 Current unbalance

From the same run as 7.2. Largest deviation of any phase from the average of the three, divided by the average. Not more than 10 %.

##### 7.4 Brake stop

Lower rated load and open the motor contactor. Five stops. Distance from contactor opening to rest not more than 2.00 in on any stop.

##### 7.5 Brake release voltage

Raise brake coil voltage slowly from zero until the release switch makes. Three trials. Brake to release at or below 85 % of rated coil voltage on every trial.

##### 7.6 Static brake hold

Power off, brake set. Apply not less than 150 % of rated load (30,000 lbf) with the cylinder and hold for ten minutes. Hook movement not more than 0.05 in during the hold.

##### 7.7 Overload cutout

Raise against the cylinder and increase the load until the cutout opens. Three trials. Every trip between 115 % and 125 % of rated load.

##### 7.8 Geared limit switch

Ten approaches to each limit. Every trip within 0.25 in of the average for that limit.

##### 7.9 Position transmitter

Eleven points across the span against LP-06. Error not more than 0.5 % of span at any point.

#### 8 Acceptance criteria

| **Step** | **Test**                                          | **Limit**                           |
|----------|---------------------------------------------------|-------------------------------------|
| 6.1      | Winding resistance unbalance                      | 2.0 % max                           |
| 6.2      | Insulation resistance before heat run, at 40 °C   | 100 megohms min                     |
| 6.3      | Winding temperature rise, rated load, 60 min      | 80 °C max                           |
| 6.4      | Insulation resistance after heat run, at 40 °C    | 100 megohms min                     |
| 7.1      | Speed, raise and lower                            | 10.8 to 13.2 ft/min                 |
| 7.2      | Line current, any phase                           | 13.2 A max                          |
| 7.3      | Current unbalance                                 | 10 % max                            |
| 7.4      | Brake stop distance, each of 5                    | 2.00 in max                         |
| 7.5      | Brake release voltage, each of 3                  | 85 % max (391 V)                    |
| 7.6      | Static brake hold at 150 % or more, 10 min        | 0.05 in max                         |
| 7.7      | Overload cutout, each of 3                        | 115 to 125 % (23,000 to 25,000 lbf) |
| 7.8      | Limit switch repeatability, each of 10, both ends | 0.25 in max from average            |
| 7.9      | Position transmitter error, each of 11            | 0.5 % of span max (0.60 in)         |

#### 9 Report and release

The test report gives the result, the limit and the disposition for every hoist against every line of the table in section 8, with enough of the working for the Reliability Engineer to check it.

A hoist is released for installation when it has met every line of the table. Anything else goes to the Reliability Engineer, who may accept an exception in writing. Central Maintenance does not grant its own exceptions.

## ClarkLanding\_CL-26-011\_data\_sheet.pdf

[Open the file](inputs/ClarkLanding_CL-26-011_data_sheet.pdf) · PDF, 4 KB

```
Clark Landing Hoist and Motor Works   job CL-26-011   02/19/2026
Page 1
Clark Landing Hoist and Motor Works
1840 Riverport Spur, Jeffersonville, Indiana
Rebuild data sheet and shipping record, job CL-26-011
Customer
Beargrass Metropolitan Sewer and Flood District, Central Maintenance, Louisville, KY
Customer PO
45-118206
Units
Four 10 ton wire rope gate hoists, s/n CL-26-0117, 0118, 0119, 0120 (tags FGH-2201 to FGH-2204)
Shipped
February 19, 2026, our truck
Contact
Tariq Turner, service manager
1. Motor, all four units
Frame / enclosure
215TZ, TENV
Rating
10 HP, 1745 rpm
Volts / phase / Hz
460 / 3 / 60
Full load amps
13.2
Duty
60 MIN
Ambient
40 °C
Insulation
Class F, varnish dip and bake, two cycles
Winding
Random wound, copper, 3 ph star
Service factor
1.0
Temperature rise
80 °C by resistance, rated load, 60
min
2. Work done
All four: stator stripped in burnout oven and rewound, bearings replaced, rotor balanced. Reducer seals and bearings
replaced. Brake shoes relined, coil replaced. New rope, limit switch, position transmitter and overload cutout. Unit
0120: burn damage found at slots 14 to 17 from the old winding failure, laminations dressed and recoated before
winding.
3. Our shop readings
Reading
0117
0118
0119
0120
Core loss before strip, W/lb
2.2
2.1
2.2
2.9
Core loss after strip, W/lb
2.2
2.2
2.3
3.6
Resistance T1-T2 at 25 °C, ohm
1.162
1.158
1.161
1.163
Insulation resistance 500 V dc, megohms
2,100
1,900
2,200
1,850
No-load amps, L1 / L2 / L3
5.0 / 5.1 / 5.0
5.1 / 5.0 / 5.0
5.0 / 5.0 / 5.1
5.3 / 5.2 / 5.3
Surge comparison
Good
Good
Good
Good
Motors were not load tested at our shop. Customer runs rated-load tests to ATP-FH-014.
4. Brake setting
Spring-set shoe brake, ac coil 460 V. Set to 35 lb-ft before shipping. Torque is set by compressed spring length:
Spring length, in
1-1/2
1-7/16
1-3/8
1-5/16
1-1/4
1-3/16
Torque, lb-ft
22
25
28
31
35
39 (max)
Armature gap 0.030 in new, reset when it reaches 0.045 in.
5. Overload cutout
Set to open at 120 % of rated line load, adjusted on a spring tester before assembly. Field adjustment by the locknut
under the cover, one flat is about 1 %.
6. Warranty
Twelve months on materials and workmanship, including failure to meet the acceptance limits of ATP-FH-014 in a test
carried out to that procedure. For acceptance test failures the claim must reach us in writing with the supporting test
readings by March 31, 2026. The warranty does not cover conditions caused by the customer's power supply, test
equipment, handling or storage.
```

## DY2\_heat\_runs\_hoists\_1-4.xlsx

[Open the file](inputs/DY2_heat_runs_hoists_1-4.xlsx) · Excel workbook, 153 KB

**Sheet: RUN 1A**

| Stand | DY-2 motor dynamometer bench (feeder MCC-2) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Hoist | 1   s/n CL-26-0117   tag FGH-2201 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | 1A |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | 03/02/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Operator | C. Edwards |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Torque set point | 30.1 lb-ft |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Torque transducer | TQ-07 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Power analyzer | PA-03 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Thermocouples | TC-1 shop air 3 ft from motor / TC-2 frame, top center / TC-3 stator end turn, DE, under varnish tape |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Shop RH at start (%) | 41 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Scan | 10 s under load and after shutdown, 60 s before start |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Time | Elapsed\_min | Status | Torque\_lbft | Speed\_rpm | V\_L12 | V\_L23 | V\_L31 | I\_L1 | I\_L2 | I\_L3 | Input\_kW | TC1\_air\_C | TC2\_frame\_C | TC3\_endturn\_C |
| 07:30:00 | -40 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21 | 20.6 | 20.7 |
| 07:31:00 | -39 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.9 | 20.7 | 20.6 |
| 07:32:00 | -38 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21 | 20.6 | 20.7 |
| 07:33:00 | -37 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21 | 20.6 | 20.7 |
| 07:34:00 | -36 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21 | 20.5 | 20.8 |
| 07:35:00 | -35 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21 | 20.7 | 20.7 |
| 07:36:00 | -34 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21 | 20.8 | 20.7 |
| 07:37:00 | -33 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21 | 20.6 | 20.8 |
| 07:38:00 | -32 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21 | 20.8 | 20.6 |
| 07:39:00 | -31 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21 | 20.8 | 20.7 |
| 07:40:00 | -30 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.9 | 20.6 | 20.8 |
| 07:41:00 | -29 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.1 | 20.6 | 20.7 |
| 07:42:00 | -28 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.1 | 20.6 | 20.7 |
| 07:43:00 | -27 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.9 | 20.8 | 20.6 |
| 07:44:00 | -26 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.9 | 20.7 | 20.7 |
| 07:45:00 | -25 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21 | 20.6 | 20.7 |
| 07:46:00 | -24 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.9 | 20.7 | 20.7 |
| 07:47:00 | -23 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.8 | 20.7 | 20.7 |
| 07:48:00 | -22 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.9 | 20.6 | 20.6 |
| 07:49:00 | -21 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.9 | 20.6 | 20.5 |
| 07:50:00 | -20 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.9 | 20.6 | 20.6 |
| 07:51:00 | -19 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.9 | 20.5 | 20.4 |
| 07:52:00 | -18 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.8 | 20.5 | 20.6 |
| 07:53:00 | -17 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.9 | 20.6 | 20.6 |
| 07:54:00 | -16 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.9 | 20.5 | 20.6 |
| 07:55:00 | -15 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.8 | 20.5 | 20.5 |
| 07:56:00 | -14 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.9 | 20.7 | 20.5 |
| 07:57:00 | -13 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.8 | 20.7 | 20.6 |
| 07:58:00 | -12 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.9 | 20.5 | 20.5 |
| 07:59:00 | -11 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.8 | 20.5 | 20.6 |
| 08:00:00 | -10 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.8 | 20.5 | 20.5 |
| 08:01:00 | -9 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.8 | 20.6 | 20.5 |
| 08:02:00 | -8 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.8 | 20.6 | 20.6 |
| 08:03:00 | -7 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.8 | 20.7 | 20.5 |
| 08:04:00 | -6 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.8 | 20.6 | 20.7 |
| 08:05:00 | -5 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.9 | 20.5 | 20.7 |
| 08:06:00 | -4 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.9 | 20.6 | 20.7 |
| 08:07:00 | -3 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.8 | 20.6 | 20.6 |
| 08:08:00 | -2 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.8 | 20.8 | 20.7 |
| 08:09:00 | -1 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21 | 20.7 | 20.7 |
| 08:10:00 | 0 | LOAD | 12.4 | 1779 | 461.5 | 460.4 | 461.2 | 5.32 | 5.22 | 5.29 | 3.44 | 20.8 | 20.6 | 20.7 |
| 08:10:10 | 0.167 | LOAD | 30.1 | 1748 | 461.3 | 459.7 | 461 | 12.73 | 12.61 | 12.68 | 8.33 | 20.9 | 20.9 | 21.4 |
| 08:10:20 | 0.333 | LOAD | 30 | 1747 | 461.4 | 459.6 | 460.8 | 12.67 | 12.52 | 12.65 | 8.3 | 20.9 | 21 | 22.2 |
| 08:10:30 | 0.5 | LOAD | 30.1 | 1748 | 460.9 | 461 | 460.7 | 12.76 | 12.6 | 12.67 | 8.32 | 20.9 | 21.3 | 22.9 |
| 08:10:40 | 0.667 | LOAD | 30 | 1746 | 460.7 | 460.3 | 461.5 | 12.7 | 12.49 | 12.71 | 8.31 | 21 | 21.5 | 23.5 |
| 08:10:50 | 0.833 | LOAD | 30.2 | 1748 | 461.6 | 460.1 | 461 | 12.77 | 12.59 | 12.7 | 8.33 | 20.9 | 21.9 | 24.3 |
| 08:11:00 | 1 | LOAD | 30.1 | 1748 | 461.8 | 460.7 | 460.9 | 12.69 | 12.59 | 12.75 | 8.34 | 20.8 | 21.9 | 25 |
| 08:11:10 | 1.167 | LOAD | 30.1 | 1747 | 461.5 | 460.5 | 461 | 12.71 | 12.51 | 12.69 | 8.31 | 20.9 | 22.1 | 25.5 |

… (203 more rows in the original file)

**Sheet: RUN 1B**

| Stand | DY-2 motor dynamometer bench (feeder MCC-2) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Hoist | 1   s/n CL-26-0117   tag FGH-2201 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | 1B |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | 03/02/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Operator | C. Edwards |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Torque set point | 30.1 lb-ft |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Torque transducer | TQ-07 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Power analyzer | PA-03 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Thermocouples | TC-1 shop air 3 ft from motor / TC-2 frame, top center / TC-3 stator end turn, DE, under varnish tape |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Shop RH at start (%) | 41 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Scan | 10 s under load and after shutdown, 60 s before start |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Time | Elapsed\_min | Status | Torque\_lbft | Speed\_rpm | V\_L12 | V\_L23 | V\_L31 | I\_L1 | I\_L2 | I\_L3 | Input\_kW | TC1\_air\_C | TC2\_frame\_C | TC3\_endturn\_C |
| 10:31:00 | -10 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.8 | 30.9 | 30.9 |
| 10:32:00 | -9 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.6 | 30.8 | 30.8 |
| 10:33:00 | -8 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.8 | 30.7 | 30.8 |
| 10:34:00 | -7 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.9 | 30.7 | 30.6 |
| 10:35:00 | -6 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.8 | 30.7 | 30.6 |
| 10:36:00 | -5 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.9 | 30.5 | 30.5 |
| 10:37:00 | -4 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.8 | 30.6 | 30.5 |
| 10:38:00 | -3 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21 | 30.5 | 30.6 |
| 10:39:00 | -2 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.9 | 30.2 | 30.2 |
| 10:40:00 | -1 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.9 | 30.1 | 30.3 |
| 10:41:00 | 0 | LOAD | 12.4 | 1779 | 461.1 | 460.6 | 460.9 | 5.31 | 5.17 | 5.29 | 3.44 | 20.8 | 30.4 | 30.3 |
| 10:41:10 | 0.167 | LOAD | 30.1 | 1747 | 460.9 | 459.9 | 460.9 | 12.74 | 12.58 | 12.7 | 8.34 | 20.9 | 30.4 | 31 |
| 10:41:20 | 0.333 | LOAD | 30.1 | 1747 | 461 | 459.9 | 461 | 12.76 | 12.69 | 12.82 | 8.36 | 21 | 30.6 | 31.6 |
| 10:41:30 | 0.5 | LOAD | 30.1 | 1747 | 460.8 | 459.9 | 461.1 | 12.82 | 12.68 | 12.74 | 8.37 | 20.9 | 30.9 | 32.4 |
| 10:41:40 | 0.667 | LOAD | 30.2 | 1747 | 461.2 | 459.4 | 461 | 12.75 | 12.64 | 12.75 | 8.37 | 20.8 | 30.9 | 33.1 |
| 10:41:50 | 0.833 | LOAD | 30.1 | 1746 | 461.1 | 460.7 | 460.3 | 12.85 | 12.66 | 12.79 | 8.38 | 20.9 | 31.3 | 33.8 |
| 10:42:00 | 1 | LOAD | 30 | 1746 | 461.1 | 459.6 | 460.9 | 12.8 | 12.66 | 12.72 | 8.35 | 21 | 31.3 | 34.5 |
| 10:42:10 | 1.167 | LOAD | 30.1 | 1748 | 461.4 | 460.7 | 461.3 | 12.76 | 12.66 | 12.72 | 8.36 | 21 | 31.7 | 34.9 |
| 10:42:20 | 1.333 | LOAD | 30 | 1747 | 461.1 | 460 | 461 | 12.76 | 12.56 | 12.71 | 8.32 | 20.9 | 31.7 | 35.5 |
| 10:42:30 | 1.5 | LOAD | 30.1 | 1747 | 460.8 | 460.4 | 461.2 | 12.75 | 12.62 | 12.77 | 8.35 | 20.9 | 32.1 | 36.2 |
| 10:42:40 | 1.667 | LOAD | 30.1 | 1747 | 461.2 | 460.3 | 460.7 | 12.81 | 12.63 | 12.79 | 8.37 | 21 | 32.2 | 36.8 |
| 10:42:50 | 1.833 | LOAD | 30.1 | 1746 | 460.8 | 460.5 | 461 | 12.83 | 12.62 | 12.81 | 8.37 | 20.9 | 32.4 | 37.2 |
| 10:43:00 | 2 | LOAD | 30.2 | 1747 | 461.2 | 460.2 | 461.6 | 12.87 | 12.68 | 12.82 | 8.4 | 21 | 32.7 | 37.7 |
| 10:43:10 | 2.167 | LOAD | 30.1 | 1748 | 460.6 | 460 | 461.2 | 12.83 | 12.68 | 12.83 | 8.36 | 21 | 32.9 | 38.5 |
| 10:43:20 | 2.333 | LOAD | 30.1 | 1747 | 461.3 | 460.1 | 460.2 | 12.83 | 12.71 | 12.82 | 8.4 | 21 | 33.2 | 39.1 |
| 10:43:30 | 2.5 | LOAD | 30.1 | 1746 | 461 | 460.1 | 461.3 | 12.82 | 12.7 | 12.85 | 8.4 | 20.9 | 33.3 | 39.5 |
| 10:43:40 | 2.667 | LOAD | 30.1 | 1747 | 460.4 | 459.5 | 460.9 | 12.84 | 12.69 | 12.76 | 8.38 | 20.9 | 33.5 | 40.1 |
| 10:43:50 | 2.833 | LOAD | 30 | 1746 | 461.6 | 460.5 | 461.2 | 12.82 | 12.66 | 12.82 | 8.37 | 21 | 33.8 | 40.6 |
| 10:44:00 | 3 | LOAD | 30.1 | 1747 | 461.2 | 460.4 | 461 | 12.83 | 12.65 | 12.84 | 8.39 | 20.9 | 33.9 | 41.1 |
| 10:44:10 | 3.167 | LOAD | 30.1 | 1746 | 461.2 | 460.4 | 460.9 | 12.8 | 12.67 | 12.76 | 8.38 | 21 | 34.3 | 41.3 |
| 10:44:20 | 3.333 | LOAD | 30.1 | 1746 | 461.7 | 460 | 460.8 | 12.78 | 12.67 | 12.79 | 8.37 | 21.1 | 34.3 | 41.9 |
| 10:44:30 | 3.5 | LOAD | 30.2 | 1747 | 461.2 | 460.5 | 461.1 | 12.92 | 12.7 | 12.85 | 8.42 | 21.1 | 34.5 | 42.3 |
| 10:44:40 | 3.667 | LOAD | 30.1 | 1747 | 461.3 | 461 | 460.5 | 12.85 | 12.64 | 12.79 | 8.38 | 21 | 34.7 | 42.8 |
| 10:44:50 | 3.833 | LOAD | 30.1 | 1746 | 460.9 | 460.5 | 460.8 | 12.85 | 12.7 | 12.74 | 8.4 | 20.9 | 34.9 | 43.1 |
| 10:45:00 | 4 | LOAD | 30.1 | 1746 | 461.1 | 460.1 | 460.4 | 12.82 | 12.76 | 12.87 | 8.41 | 21.1 | 35.2 | 43.7 |
| 10:45:10 | 4.167 | LOAD | 30.1 | 1746 | 460.8 | 460.1 | 461 | 12.82 | 12.69 | 12.83 | 8.39 | 20.9 | 35.4 | 44 |
| 10:45:20 | 4.333 | LOAD | 30.1 | 1746 | 461.5 | 459.8 | 461.4 | 12.8 | 12.7 | 12.8 | 8.39 | 21 | 35.6 | 44.4 |
| 10:45:30 | 4.5 | LOAD | 30 | 1746 | 461.6 | 460.4 | 460.9 | 12.81 | 12.69 | 12.77 | 8.41 | 21 | 35.6 | 44.9 |
| 10:45:40 | 4.667 | LOAD | 30.1 | 1746 | 460.7 | 460.7 | 460.9 | 12.78 | 12.65 | 12.79 | 8.38 | 21.1 | 36.1 | 45.5 |
| 10:45:50 | 4.833 | LOAD | 30.1 | 1746 | 461.1 | 460.5 | 460.5 | 12.77 | 12.68 | 12.8 | 8.38 | 21.1 | 36 | 45.8 |
| 10:46:00 | 5 | LOAD | 30 | 1746 | 461.5 | 460.5 | 461.1 | 12.83 | 12.63 | 12.79 | 8.36 | 21.1 | 36.3 | 46.1 |
| 10:46:10 | 5.167 | LOAD | 30.1 | 1746 | 460.3 | 460.3 | 461 | 12.78 | 12.69 | 12.79 | 8.39 | 21 | 36.6 | 46.3 |
| 10:46:20 | 5.333 | LOAD | 30.1 | 1746 | 461.7 | 460.6 | 460 | 12.85 | 12.62 | 12.82 | 8.39 | 21 | 36.8 | 46.8 |
| 10:46:30 | 5.5 | LOAD | 30.1 | 1747 | 461.5 | 460.6 | 460.2 | 12.79 | 12.74 | 12.87 | 8.41 | 21 | 37.1 | 47.2 |
| 10:46:40 | 5.667 | LOAD | 30.1 | 1746 | 460.7 | 460.3 | 460.9 | 12.81 | 12.7 | 12.8 | 8.41 | 21 | 37.1 | 47.4 |
| 10:46:50 | 5.833 | LOAD | 30.1 | 1745 | 461.1 | 460.3 | 460.8 | 12.84 | 12.66 | 12.8 | 8.39 | 21.1 | 37.3 | 47.8 |
| 10:47:00 | 6 | LOAD | 30.1 | 1745 | 461.7 | 459.9 | 461 | 12.86 | 12.71 | 12.88 | 8.41 | 21.1 | 37.5 | 48 |
| 10:47:10 | 6.167 | LOAD | 30.1 | 1746 | 461.1 | 460.2 | 460.9 | 12.75 | 12.69 | 12.84 | 8.39 | 21 | 37.8 | 48.6 |

… (443 more rows in the original file)

**Sheet: RUN 2**

| Stand | DY-2 motor dynamometer bench (feeder MCC-2) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Hoist | 2   s/n CL-26-0118   tag FGH-2202 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | 03/04/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Operator | C. Edwards |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Torque set point | 30.1 lb-ft |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Torque transducer | TQ-07 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Power analyzer | PA-03 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Thermocouples | TC-1 shop air 3 ft from motor / TC-2 frame, top center / TC-3 stator end turn, DE, under varnish tape |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Shop RH at start (%) | 44 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Scan | 10 s under load and after shutdown, 60 s before start |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Time | Elapsed\_min | Status | Torque\_lbft | Speed\_rpm | V\_L12 | V\_L23 | V\_L31 | I\_L1 | I\_L2 | I\_L3 | Input\_kW | TC1\_air\_C | TC2\_frame\_C | TC3\_endturn\_C |
| 07:30:00 | -35 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.4 | 22.2 | 22 |
| 07:31:00 | -34 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.5 | 22.2 | 22.1 |
| 07:32:00 | -33 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.4 | 22 | 22 |
| 07:33:00 | -32 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.4 | 22.1 | 22.1 |
| 07:34:00 | -31 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.5 | 22.1 | 22 |
| 07:35:00 | -30 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.5 | 22.1 | 22.1 |
| 07:36:00 | -29 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.5 | 22.2 | 21.9 |
| 07:37:00 | -28 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.4 | 21.9 | 22.1 |
| 07:38:00 | -27 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.4 | 22 | 22 |
| 07:39:00 | -26 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.4 | 22.1 | 22.1 |
| 07:40:00 | -25 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.4 | 21.9 | 22 |
| 07:41:00 | -24 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.4 | 22 | 22.2 |
| 07:42:00 | -23 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.3 | 22 | 21.9 |
| 07:43:00 | -22 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.4 | 21.8 | 22 |
| 07:44:00 | -21 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.3 | 21.8 | 21.8 |
| 07:45:00 | -20 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.4 | 22 | 21.9 |
| 07:46:00 | -19 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.4 | 21.9 | 21.8 |
| 07:47:00 | -18 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.3 | 21.9 | 21.9 |
| 07:48:00 | -17 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.3 | 22 | 21.9 |
| 07:49:00 | -16 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.3 | 21.9 | 21.9 |
| 07:50:00 | -15 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.3 | 21.9 | 21.9 |
| 07:51:00 | -14 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.4 | 21.8 | 21.8 |
| 07:52:00 | -13 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.3 | 21.8 | 21.9 |
| 07:53:00 | -12 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.3 | 21.9 | 21.9 |
| 07:54:00 | -11 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.3 | 21.6 | 21.9 |
| 07:55:00 | -10 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.3 | 21.9 | 21.9 |
| 07:56:00 | -9 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.3 | 21.8 | 22 |
| 07:57:00 | -8 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.4 | 21.9 | 21.9 |
| 07:58:00 | -7 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.4 | 21.8 | 22 |
| 07:59:00 | -6 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.4 | 21.8 | 21.9 |
| 08:00:00 | -5 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.3 | 21.8 | 21.9 |
| 08:01:00 | -4 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.4 | 21.9 | 21.8 |
| 08:02:00 | -3 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.3 | 21.9 | 21.9 |
| 08:03:00 | -2 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.4 | 21.8 | 21.7 |
| 08:04:00 | -1 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.3 | 21.9 | 21.8 |
| 08:05:00 | 0 | LOAD | 12.4 | 1779 | 461.3 | 460.3 | 460.8 | 5.25 | 5.12 | 5.23 | 3.41 | 21.4 | 21.8 | 22 |
| 08:05:10 | 0.167 | LOAD | 30.1 | 1748 | 461.3 | 460.5 | 461.3 | 12.72 | 12.54 | 12.61 | 8.28 | 21.4 | 22.1 | 22.5 |
| 08:05:20 | 0.333 | LOAD | 30 | 1747 | 460.6 | 460.3 | 461.3 | 12.64 | 12.5 | 12.64 | 8.27 | 21.3 | 22.4 | 23.4 |
| 08:05:30 | 0.5 | LOAD | 30.2 | 1747 | 461 | 460.6 | 461.1 | 12.72 | 12.55 | 12.72 | 8.32 | 21.5 | 22.6 | 24 |
| 08:05:40 | 0.667 | LOAD | 30.1 | 1747 | 460.9 | 460.6 | 461.3 | 12.68 | 12.56 | 12.67 | 8.3 | 21.4 | 22.8 | 24.8 |
| 08:05:50 | 0.833 | LOAD | 30.1 | 1747 | 461.7 | 460.4 | 460.9 | 12.7 | 12.62 | 12.67 | 8.31 | 21.4 | 23 | 25.6 |
| 08:06:00 | 1 | LOAD | 30 | 1747 | 461.4 | 459.7 | 461 | 12.69 | 12.55 | 12.66 | 8.3 | 21.4 | 23.1 | 26.1 |
| 08:06:10 | 1.167 | LOAD | 30 | 1747 | 460.6 | 460.3 | 461.3 | 12.62 | 12.49 | 12.54 | 8.26 | 21.5 | 23.5 | 26.8 |
| 08:06:20 | 1.333 | LOAD | 30.1 | 1748 | 461.3 | 460.5 | 460.5 | 12.72 | 12.56 | 12.7 | 8.32 | 21.4 | 23.8 | 27.5 |
| 08:06:30 | 1.5 | LOAD | 30.2 | 1747 | 461 | 460.1 | 460.9 | 12.77 | 12.63 | 12.76 | 8.34 | 21.4 | 23.9 | 28 |
| 08:06:40 | 1.667 | LOAD | 30.1 | 1747 | 461.4 | 460.1 | 460.2 | 12.72 | 12.59 | 12.73 | 8.33 | 21.6 | 24.2 | 28.7 |
| 08:06:50 | 1.833 | LOAD | 30.1 | 1747 | 461.5 | 460.4 | 460.7 | 12.73 | 12.55 | 12.75 | 8.33 | 21.4 | 24.4 | 29.2 |
| 08:07:00 | 2 | LOAD | 30.2 | 1747 | 461.1 | 460.8 | 461.6 | 12.74 | 12.59 | 12.65 | 8.33 | 21.4 | 24.7 | 29.8 |

… (468 more rows in the original file)

**Sheet: RUN 3**

| Stand | DY-2 motor dynamometer bench (feeder MCC-2) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Hoist | 3   s/n CL-26-0119   tag FGH-2203 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | 3 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | 03/09/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Operator | C. Edwards |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Torque set point | 30.1 lb-ft |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Torque transducer | TQ-07 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Power analyzer | PA-03 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Thermocouples | TC-1 shop air 3 ft from motor / TC-2 frame, top center / TC-3 stator end turn, DE, under varnish tape |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Shop RH at start (%) | 58 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Scan | 10 s under load and after shutdown, 60 s before start |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Time | Elapsed\_min | Status | Torque\_lbft | Speed\_rpm | V\_L12 | V\_L23 | V\_L31 | I\_L1 | I\_L2 | I\_L3 | Input\_kW | TC1\_air\_C | TC2\_frame\_C | TC3\_endturn\_C |
| 07:20:00 | -32 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.9 | 7.7 | 7.8 |
| 07:21:00 | -31 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.8 | 7.9 | 8 |
| 07:22:00 | -30 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.8 | 8 | 8.1 |
| 07:23:00 | -29 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.9 | 8 | 8 |
| 07:24:00 | -28 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.9 | 8.2 | 8.1 |
| 07:25:00 | -27 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.9 | 8.3 | 8.3 |
| 07:26:00 | -26 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.9 | 8.3 | 8.4 |
| 07:27:00 | -25 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.8 | 8.5 | 8.6 |
| 07:28:00 | -24 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.8 | 8.4 | 8.6 |
| 07:29:00 | -23 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.9 | 8.6 | 8.7 |
| 07:30:00 | -22 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.7 | 8.8 | 8.8 |
| 07:31:00 | -21 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.9 | 8.9 | 8.7 |
| 07:32:00 | -20 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.8 | 9 | 9 |
| 07:33:00 | -19 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.8 | 9.1 | 8.9 |
| 07:34:00 | -18 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.8 | 9 | 9.3 |
| 07:35:00 | -17 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.7 | 9.2 | 9.1 |
| 07:36:00 | -16 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.8 | 9.3 | 9.4 |
| 07:37:00 | -15 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.7 | 9.4 | 9.4 |
| 07:38:00 | -14 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.6 | 9.4 | 9.4 |
| 07:39:00 | -13 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.7 | 9.4 | 9.4 |
| 07:40:00 | -12 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.8 | 9.7 | 9.5 |
| 07:41:00 | -11 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.7 | 9.9 | 9.8 |
| 07:42:00 | -10 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.7 | 10 | 9.7 |
| 07:43:00 | -9 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.7 | 10.1 | 10 |
| 07:44:00 | -8 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.6 | 10 | 10.1 |
| 07:45:00 | -7 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.7 | 10.1 | 10.1 |
| 07:46:00 | -6 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.8 | 10.3 | 10 |
| 07:47:00 | -5 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.8 | 10.2 | 10.3 |
| 07:48:00 | -4 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.8 | 10.2 | 10.4 |
| 07:49:00 | -3 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.7 | 10.3 | 10.5 |
| 07:50:00 | -2 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.8 | 10.6 | 10.5 |
| 07:51:00 | -1 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.8 | 10.7 | 10.7 |
| 07:52:00 | 0 | LOAD | 12.4 | 1779 | 461.3 | 460.8 | 461.2 | 5.27 | 5.21 | 5.18 | 3.42 | 20.9 | 10.7 | 10.9 |
| 07:52:10 | 0.167 | LOAD | 30.1 | 1748 | 460.1 | 460.4 | 461.2 | 12.68 | 12.52 | 12.72 | 8.32 | 20.7 | 11.1 | 11.6 |
| 07:52:20 | 0.333 | LOAD | 30.1 | 1747 | 460.9 | 460.3 | 461.2 | 12.71 | 12.52 | 12.65 | 8.31 | 20.7 | 11.3 | 12.4 |
| 07:52:30 | 0.5 | LOAD | 30.1 | 1748 | 461.7 | 460.3 | 461.3 | 12.76 | 12.52 | 12.72 | 8.33 | 20.8 | 11.6 | 13 |
| 07:52:40 | 0.667 | LOAD | 30.2 | 1748 | 461.8 | 460.2 | 461.2 | 12.77 | 12.66 | 12.75 | 8.37 | 20.8 | 12 | 13.9 |
| 07:52:50 | 0.833 | LOAD | 30.1 | 1748 | 461.4 | 459.9 | 461 | 12.75 | 12.63 | 12.73 | 8.34 | 20.8 | 12.2 | 14.6 |
| 07:53:00 | 1 | LOAD | 30.1 | 1747 | 460.9 | 460.1 | 460 | 12.75 | 12.62 | 12.72 | 8.35 | 20.8 | 12.5 | 15.3 |
| 07:53:10 | 1.167 | LOAD | 30 | 1748 | 461.2 | 460.5 | 460.9 | 12.74 | 12.57 | 12.69 | 8.34 | 20.8 | 12.7 | 16.1 |
| 07:53:20 | 1.333 | LOAD | 30.2 | 1747 | 460.8 | 460.4 | 460.7 | 12.84 | 12.71 | 12.83 | 8.38 | 20.9 | 13.1 | 16.7 |
| 07:53:30 | 1.5 | LOAD | 30 | 1748 | 462.2 | 461.1 | 461.5 | 12.72 | 12.53 | 12.78 | 8.32 | 20.9 | 13.4 | 17.5 |
| 07:53:40 | 1.667 | LOAD | 30 | 1748 | 461.5 | 459.7 | 461.7 | 12.76 | 12.59 | 12.75 | 8.34 | 20.7 | 13.5 | 18.2 |
| 07:53:50 | 1.833 | LOAD | 30.2 | 1747 | 461 | 460.5 | 461.4 | 12.82 | 12.68 | 12.81 | 8.38 | 20.8 | 14 | 18.7 |
| 07:54:00 | 2 | LOAD | 30.1 | 1748 | 461.8 | 460.6 | 461.5 | 12.79 | 12.67 | 12.72 | 8.36 | 20.9 | 14.1 | 19.6 |
| 07:54:10 | 2.167 | LOAD | 30.2 | 1747 | 461.2 | 460.3 | 461.4 | 12.82 | 12.69 | 12.78 | 8.38 | 20.7 | 14.5 | 19.9 |
| 07:54:20 | 2.333 | LOAD | 30 | 1747 | 461.5 | 459.7 | 461.6 | 12.67 | 12.54 | 12.65 | 8.31 | 20.7 | 14.6 | 20.5 |
| 07:54:30 | 2.5 | LOAD | 30.1 | 1747 | 461.4 | 460.2 | 460.7 | 12.74 | 12.62 | 12.73 | 8.35 | 20.9 | 15.1 | 21.2 |

… (465 more rows in the original file)

**Sheet: RUN 4**

| Stand | DY-2 motor dynamometer bench (feeder MCC-2) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Hoist | 4   s/n CL-26-0120   tag FGH-2204 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | 4 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | 03/11/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Operator | C. Edwards |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Torque set point | 30.1 lb-ft |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Torque transducer | TQ-07 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Power analyzer | PA-03 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Thermocouples | TC-1 shop air 3 ft from motor / TC-2 frame, top center / TC-3 stator end turn, DE, under varnish tape |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Shop RH at start (%) | 46 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Scan | 10 s under load and after shutdown, 60 s before start |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Time | Elapsed\_min | Status | Torque\_lbft | Speed\_rpm | V\_L12 | V\_L23 | V\_L31 | I\_L1 | I\_L2 | I\_L3 | Input\_kW | TC1\_air\_C | TC2\_frame\_C | TC3\_endturn\_C |
| 07:40:00 | -40 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.1 | 20.6 | 20.7 |
| 07:41:00 | -39 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.2 | 20.7 | 20.6 |
| 07:42:00 | -38 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.1 | 20.6 | 20.7 |
| 07:43:00 | -37 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.2 | 20.9 | 20.6 |
| 07:44:00 | -36 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.2 | 20.5 | 20.7 |
| 07:45:00 | -35 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.2 | 20.6 | 20.6 |
| 07:46:00 | -34 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21 | 20.7 | 20.7 |
| 07:47:00 | -33 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.1 | 20.7 | 20.8 |
| 07:48:00 | -32 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.2 | 20.7 | 20.7 |
| 07:49:00 | -31 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.2 | 20.9 | 20.9 |
| 07:50:00 | -30 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.2 | 20.8 | 20.7 |
| 07:51:00 | -29 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.2 | 20.6 | 20.7 |
| 07:52:00 | -28 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.2 | 20.9 | 20.8 |
| 07:53:00 | -27 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.1 | 20.7 | 20.7 |
| 07:54:00 | -26 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.2 | 20.6 | 20.7 |
| 07:55:00 | -25 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21 | 20.7 | 20.7 |
| 07:56:00 | -24 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.3 | 20.8 | 20.7 |
| 07:57:00 | -23 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.2 | 20.6 | 20.7 |
| 07:58:00 | -22 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.1 | 20.7 | 20.8 |
| 07:59:00 | -21 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.2 | 20.6 | 20.7 |
| 08:00:00 | -20 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.1 | 20.7 | 20.6 |
| 08:01:00 | -19 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.1 | 20.7 | 20.5 |
| 08:02:00 | -18 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.1 | 20.6 | 20.6 |
| 08:03:00 | -17 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.1 | 20.7 | 20.7 |
| 08:04:00 | -16 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21 | 20.6 | 20.6 |
| 08:05:00 | -15 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.1 | 20.6 | 20.5 |
| 08:06:00 | -14 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21 | 20.6 | 20.8 |
| 08:07:00 | -13 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21 | 20.6 | 20.7 |
| 08:08:00 | -12 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21 | 20.6 | 20.7 |
| 08:09:00 | -11 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21 | 20.5 | 20.6 |
| 08:10:00 | -10 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21 | 20.7 | 20.7 |
| 08:11:00 | -9 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.1 | 20.4 | 20.4 |
| 08:12:00 | -8 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21 | 20.5 | 20.6 |
| 08:13:00 | -7 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.1 | 20.5 | 20.5 |
| 08:14:00 | -6 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.1 | 20.5 | 20.7 |
| 08:15:00 | -5 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.1 | 20.8 | 20.8 |
| 08:16:00 | -4 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21 | 20.7 | 20.7 |
| 08:17:00 | -3 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21 | 20.7 | 20.5 |
| 08:18:00 | -2 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.1 | 20.6 | 20.7 |
| 08:19:00 | -1 | PRE | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21.1 | 20.7 | 20.7 |
| 08:20:00 | 0 | LOAD | 12.4 | 1779 | 461.5 | 459.8 | 460.9 | 5.47 | 5.44 | 5.41 | 3.55 | 21.1 | 20.9 | 20.7 |
| 08:20:10 | 0.167 | LOAD | 30.1 | 1747 | 460.6 | 460.3 | 460.4 | 13.13 | 13.08 | 13.1 | 8.61 | 21.1 | 21 | 21.6 |
| 08:20:20 | 0.333 | LOAD | 30.1 | 1747 | 460.9 | 461.3 | 460.7 | 13.15 | 13.06 | 13.17 | 8.61 | 21 | 21.4 | 22.4 |
| 08:20:30 | 0.5 | LOAD | 30.2 | 1747 | 461 | 460.7 | 461.4 | 13.19 | 13.03 | 13.21 | 8.65 | 21.1 | 21.6 | 23.1 |
| 08:20:40 | 0.667 | LOAD | 30.2 | 1747 | 460.4 | 460.2 | 461.1 | 13.23 | 13.11 | 13.24 | 8.67 | 21.1 | 22 | 23.9 |
| 08:20:50 | 0.833 | LOAD | 30.1 | 1747 | 460.4 | 460.5 | 460.7 | 13.24 | 13.03 | 13.21 | 8.63 | 21.1 | 22.2 | 24.7 |
| 08:21:00 | 1 | LOAD | 30.1 | 1747 | 461.4 | 460.3 | 461.3 | 13.18 | 13.06 | 13.21 | 8.63 | 21.2 | 22.4 | 25.3 |
| 08:21:10 | 1.167 | LOAD | 30.1 | 1747 | 461.6 | 459.9 | 461.2 | 13.19 | 13 | 13.13 | 8.62 | 21.1 | 22.8 | 26.1 |

… (485 more rows in the original file)

## Instrument\_register\_20260313.xlsx

[Open the file](inputs/Instrument_register_20260313.xlsx) · Excel workbook, 7 KB

**Sheet: Register**

| Central Maintenance, test instrument register |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Kept by E. Yoshida, instrument shop. Printed 03/13/2026. Control procedure EM-003. |   |   |   |   |   |   |   |   |   |
| ID | Instrument | Range | Accuracy | Last calibrated | Due | Last result | Certificate | Location | Remarks |
| AM-11 | Clamp meter | 600 A | 2 % | 08/14/2025 | 08/14/2026 | In tolerance | SR-25-1177 | Crib |   |
| CT-11 | Current transformer, tower L1 | 50:5 A | 0.3 % | 10/02/2025 | 10/02/2027 | In tolerance | SR-25-1390 | TT-1 | Two year interval |
| CT-12 | Current transformer, tower L2 | 50:5 A | 0.3 % | 10/02/2025 | 10/02/2027 | In tolerance | SR-25-1391 | TT-1 | Two year interval |
| CT-13 | Current transformer, tower L3 | 50:5 A | 0.3 % | 10/02/2025 | 10/02/2027 | In tolerance | SR-25-1392 | TT-1 | Two year interval |
| DI-04 | Dial indicator | 1.000 in | 0.001 in | 04/22/2025 | 04/22/2026 | In tolerance | In house | Crib |   |
| FG-02 | Feeler gauge set | 0.0015 to 0.035 in | 0.0002 in | 01/12/2026 | 01/12/2027 | In tolerance | In house | Crib |   |
| HG-08 | Shop thermo-hygrometer | 0 to 50 °C, 10 to 90 % RH | 0.5 °C, 2 % RH | 09/30/2025 | 09/30/2026 | In tolerance | SR-25-1366 | Wall, bay 1 | Feeds DY-2 header |
| IR-05 | Insulation tester | 500 V, to 10 gigohm | 5 % | 05/06/2025 | 05/06/2026 | In tolerance | SR-25-0611 | DY-2 cart |   |
| IR-06 | Insulation tester | 5 kV | 5 % | 11/19/2025 | 11/19/2026 | In tolerance | SR-25-1588 | Field truck 4 |   |
| LC-101 | Load cell, tower, with SC-204 | 50,000 lbf | 0.5 % of reading | 03/24/2025 | 03/31/2026 | In tolerance | SR-25-0402 | Sent out 03/13 | At Salt River for routine calibration |
| LC-102 | Load cell, spare | 25,000 lbf | 0.5 % of reading | 07/15/2025 | 07/15/2026 | In tolerance | SR-25-0966 | Crib |   |
| LP-06 | Laser position sensor, tower | 0 to 200 in | 0.01 in | 12/03/2025 | 12/03/2026 | In tolerance | SR-25-1640 | TT-1 |   |
| MA-04 | Loop calibrator | 0 to 24 mA | 0.01 mA | 10/21/2025 | 10/21/2026 | In tolerance | SR-25-1466 | TT-1 |   |
| MO-02 | Micro-ohmmeter | 0 to 20 ohm | 0.05 % | 07/22/2025 | 07/22/2026 | In tolerance | SR-25-0988 | DY-2 cart | Spare Kelvin clips in cabinet C |
| PA-03 | Power analyzer, DY-2 and TT-1 volts | 600 V, 50 A | 0.1 % | 06/18/2025 | 06/18/2026 | In tolerance | SR-25-0820 | DY-2 |   |
| PG-19 | Pressure gauge, cylinder | 0 to 5,000 psi | 1 % | 02/11/2026 | 02/11/2027 | In tolerance | In house | TT-1 | Indication only |
| TCM-12 | Thermocouple module, type T, 3 ch. | -20 to 200 °C | 0.5 °C | 11/05/2025 | 11/05/2026 | In tolerance | SR-25-1512 | DY-2 |   |
| TQ-07 | Torque transducer | 100 lb-ft | 0.2 % | 09/12/2025 | 09/12/2026 | In tolerance | SR-25-1301 | DY-2 |   |
| TW-03 | Torque wrench | 20 to 150 lb-ft | 3 % | 08/28/2025 | 08/28/2026 | In tolerance | In house | Crib |   |
| VB-02 | Vibration meter | 0 to 2 in/s | 5 % | 01/27/2026 | 01/27/2027 | In tolerance | SR-26-0121 | Field truck 2 |   |
| VM-09 | Voltmeter, true rms, brake coil | 750 V | 0.3 % | 06/25/2025 | 06/25/2026 | In tolerance | SR-25-0844 | TT-1 |   |

## Patel\_RE\_Chickasaw\_gate\_hoists.eml

[Open the file](inputs/Patel_RE_Chickasaw_gate_hoists.eml) · email, 2 KB

```
From: Kathleen Patel <kpatel@beargrassflood.org>
To: Dennis Nichols <dnichols@beargrassflood.org>
Cc: Gloria Li <gli@beargrassflood.org>
Date: Tue, 17 Mar 2026 14:22:10 -0400
Subject: RE: Chickasaw gate hoists

Dennis,

Thanks for pushing these through. Here is where I am at Chickasaw.

The crane is booked for Thursday, March 26, and I can hang two hoists that day, gates 3 and 5. The other two gates are blocked and chained and can wait for a second crane day in April, as long as I know this week that they are waiting. Going by Caleb's note below I have hoists 2 and 4 down for the 26th.

The river is at 19 feet and the forecast has it coming up the first week of April, so I do not want to hang something and have to take it back down. If one of these hoists stops a gate halfway I have water in the station.

I am not an electrical person. I need to be able to read the first page and know which ones I can have and what I am waiting on for the rest.

If any of them are going back to Clark Landing, I will be the one telling Tariq Turner. He has been decent with us, but he will argue anything he can argue, and his cutoff for claims is March 31. Please keep whatever is ours separate from whatever is his.

Kathleen

Kathleen Patel
Manager, Flood Protection Operations
Beargrass Metropolitan Sewer and Flood District

-----Original Message-----
From: Caleb Edwards <cedwards@beargrassflood.org>
Sent: Thursday, March 12, 2026 4:05 PM
To: Kathleen Patel <kpatel@beargrassflood.org>
Cc: Dennis Nichols <dnichols@beargrassflood.org>
Subject: Chickasaw gate hoists

Hi Kathleen,

All four are through the shop. Short version: 2 and 4 look good to me. 4 ran the cleanest of the bunch. 1 has the motor amps out of balance, and 3 has an overload cutout that opens too high, so I have those two tagged HOLD. I'd expect both to go back to Clark Landing.

The heat run numbers still have to be worked up and the report written. I'm out starting tomorrow, baby is coming any minute, so somebody else will finish the paperwork.

Caleb
```

## SR-26-0388\_LC-101\_calibration.pdf

[Open the file](inputs/SR-26-0388_LC-101_calibration.pdf) · PDF, 3 KB

```
Salt River Calibration Laboratory   SR-26-0388   Not to be reproduced except in full
Page 1
Salt River Calibration Laboratory
Shepherdsville, Kentucky
Certificate of calibration SR-26-0388
Customer
Beargrass Metropolitan Sewer and Flood District, attn. Earl Yoshida, instrument shop
Item
Load measuring channel: tension/compression cell LC-101 (50,000 lbf, s/n 60718) with conditioner
SC-204 (s/n C2291) and 25 ft cable, calibrated as a system
Received / calibrated
03/16/2026 / 03/17/2026
Calibrated to
Plus or minus 0.5 % of reading, 5,000 to 40,000 lbf
Reference
Deadweight and transfer cell standard TC-9, expanded uncertainty 0.08 % of reading (k = 2)
Lab conditions
20.4 °C, 43 % RH
Previous certificate
SR-25-0402, 03/24/2025, in tolerance, left as found, shunt reading 15,002 lbf
Next due
03/17/2027
Readings, tension, lbf
Applied
As found
Error, %
As left
Error, %
5,000
5,210
+4.20
5,002
+0.04
10,000
10,420
+4.20
9,997
-0.03
15,000
15,633
+4.22
15,004
+0.03
20,000
20,842
+4.21
20,006
+0.03
25,000
26,052
+4.21
24,995
-0.02
30,000
31,266
+4.22
30,008
+0.03
35,000
36,470
+4.20
35,009
+0.03
40,000
41,684
+4.21
39,993
-0.02
Other readings
As found
As left
Zero, no load
5 lbf
2 lbf
Shunt reading (nominal 15,000 lbf)
15,632 lbf
15,003 lbf
Conditioner excitation (nominal 10.000 V)
10.421 V
10.001 V
Cell output at 40,000 lbf, mV/V
2.4013
2.4013 (2025: 2.4011)
Remarks
Condition as received: out of tolerance. Excitation regulator in SC-204 replaced and channel readjusted. Cell LC-101
not adjusted. Results relate only to the item calibrated and to its condition on the date of calibration.
Calibrated by: R. Amsler        Issued 03/17/2026
```

## Shop\_test\_log\_WO260412.pdf

[Open the file](inputs/Shop_test_log_WO260412.pdf) · PDF, 12 KB

```
--- page 1 of 4 ---
WO 260412   Shop test log   C. Edwards
Page 1
Shop test log, flood gate hoists 1 to 4
Work order WO 260412. Procedure ATP-FH-014 Rev C. Log kept by C. Edwards, printed 03/13/2026.
Hoist
Serial
Tag
Received
Where kept before test
1
CL-26-0117
FGH-2201
02/19
Shop, bay 2
2
CL-26-0118
FGH-2202
02/19
Shop, bay 2
3
CL-26-0119
FGH-2203
02/19
Yard trailer, tarped
4
CL-26-0120
FGH-2204
02/19
Shop, bay 3
Instruments: MO-02 micro-ohmmeter, IR-05 insulation tester (500 V), DY-2 with TQ-07, PA-03 and TCM-12, TT-1 with
LC-101/SC-204, LP-06, CT-11/12/13, VM-09 on the brake coil, MA-04 on the transmitter loop, FG-02 feeler gauges.
Monday 03/02/2026, hoist 1, DY-2
Shop 21 °C, 41 % RH. Outside 44 °F, rain.
07:20
Hoist 1 motor on the bench, coupled. Thermocouples on. DAQ started 07:30.
07:35
Insulation to frame, 1 minute: 1,450 megohms.
07:45
Cold ohms T1-T2 / T2-T3 / T3-T1: 1.1413 / 1.1433 / 1.1401.
08:10
Heat run started (run 1A).
08:33
Dyno tripped on low cooling water flow. 23 minutes in. Strainer was packed solid. Pulled it and flushed the
line.
09:20
Water back. Parts washer vendor here, lost half an hour to that. Ate early.
10:41
Started again from zero (run 1B), full 60 minutes. Used this morning's cold ohms, did not take them again.
11:41
Shutdown. Leads on and first reading at 26 s.
Time after shutdown, s
T1-T2, ohm
Time after shutdown, s
T1-T2, ohm
26
1.4806
330
1.4255
60
1.4711
360
1.4220
90
1.4643
390
1.4185
120
1.4583
420
1.4161
150
1.4515
450
1.4130
180
1.4463
480
1.4110
210
1.4413
510
1.4085
240
1.4371
540
1.4071
270
1.4324
570
1.4045
300
1.4285
600
1.4025
11:55
Insulation to frame, hot, 1 minute: 52 megohms.
13:30
Motor back on hoist 1, aligned, brake at 1-1/4 in spring length, gap 0.030. Rope reeved on TT-1.
Tuesday 03/03/2026, hoist 1, TT-1
Shop 20 °C, 40 % RH.
08:10
Load cell zeroed, shunt taken, both in the file header. Fab shop has the preheat blankets going on the tank
saddle job, fed off MCC-4, so watch the trip hazard by the tower.
08:40
Rated load raise. Amps 12 % out between phases. Limit is 10.
08:49
Rolled the motor leads one position (T1 to L2, T2 to L3, T3 to L1) and ran it again, 1-T02. Still 12 % out.
Rolled once more, 1-T03. Same. No help, put them back the way they were.
09:31
Lowering, five stops, brake release, static hold, overload cutout all run straight through. Nothing to note.
10:36
Limits and transmitter. Done 11:20. Hoist 1 off the tower, tagged HOLD for the amps.
Wednesday 03/04/2026, hoist 2, DY-2
Shop 21 °C, 44 % RH.

--- page 2 of 4 ---
WO 260412   Shop test log   C. Edwards
Page 2
07:35
Insulation to frame, 1 minute: 1,620 megohms.
07:43
Cold ohms: 1.1440 / 1.1432 / 1.1466.
08:05
Heat run. Christopher on the water valve this time. No trouble.
09:05
Shutdown, first reading at 24 s.
Time after shutdown, s
T1-T2, ohm
Time after shutdown, s
T1-T2, ohm
24
1.4644
330
1.4090
60
1.4548
360
1.4054
90
1.4478
390
1.4029
120
1.4410
420
1.3998
150
1.4351
450
1.3974
180
1.4298
480
1.3952
210
1.4255
510
1.3932
240
1.4204
540
1.3905
270
1.4169
570
1.3881
300
1.4138
600
1.3869
09:19
Insulation hot, 1 minute: 68 megohms.
13:00
Motor back on hoist 2. TT-1 sheave greased, weight basket pins checked.
Thursday 03/05/2026, hoist 2, TT-1
Shop 21 °C, 42 % RH.
08:05
Zero and shunt in the header. Fab shop finished the saddles last night, quiet in here.
08:25
Rated load up and down, five stops, three brake releases. All fine. Stops are longer than hoist 1 but inside 2
in.
09:10
Static hold. Let go at about 27,300 lbf on the way up, never got to 30,000. Hook ran down about 1.7 in
before I dumped the cylinder. Nothing hurt.
09:25
Brake cover off. Spring length 1-7/16 in. Gap 0.036, left that alone. Shoes look good, full contact. Wound
the spring in to 1-1/4 in per the Clark Landing sheet and locked it.
09:57
Static hold again, 2-T12. Held 10 minutes.
10:14
Overload cutout, limits, transmitter. All fine. Off the tower by 11:15.
Friday 03/06/2026
No hoist tests.
08:00
Tower lent to Earl's crew for the day to proof the new spreader bars. They ran their own numbers on it.
Christopher and I pulled the hoist 4 motor and did the bench housekeeping.
Monday 03/09/2026, hoist 3, DY-2
Shop 21 °C, 58 % RH. Outside 41 °F, fog, rained most of the weekend.
06:50
Brought hoist 3 in off the yard trailer, pulled the motor straight onto the bench. Christopher wiped it down.
DAQ on 07:20.
07:28
Insulation to frame, 1 minute: 610 megohms. Lower than the others but way over 100.
07:36
Cold ohms: 1.0894 / 1.0910 / 1.0916. Shop air 21 °C.
07:52
Heat run. Wanted an early start to get the bench clear.
08:52
Shutdown, first reading at 27 s.
Time after shutdown, s
T1-T2, ohm
Time after shutdown, s
T1-T2, ohm
27
1.4803
330
1.4255
60
1.4718
360
1.4219
90
1.4645
390
1.4196
120
1.4580
420
1.4162

--- page 3 of 4 ---
WO 260412   Shop test log   C. Edwards
Page 3
Time after shutdown, s
T1-T2, ohm
Time after shutdown, s
T1-T2, ohm
150
1.4519
450
1.4137
180
1.4471
480
1.4114
210
1.4415
510
1.4087
240
1.4376
540
1.4062
270
1.4331
570
1.4045
300
1.4291
600
1.4022
09:06
Insulation hot, 1 minute: 47 megohms.
13:15
Motor back on hoist 3. Brake at 1-1/4 in, gap 0.030.
Tuesday 03/10/2026, hoist 3, TT-1
Shop 21 °C, 49 % RH.
08:20
Zeroed, shunt in the header.
08:50
Rated load up and down, stops, brake release. Fine.
09:35
Static hold, held 10 minutes.
09:52
Overload cutout opens at 25,400 to 25,500, over the top of the band. All three the same. Did not touch the
adjuster, wanted somebody to see it first.
10:05
Limits and transmitter. Transmitter reads a bit high mid travel, inside the limit. Tagged HOLD for the cutout.
Wednesday 03/11/2026, hoist 4, DY-2
Shop 21 °C, 46 % RH.
07:47
Insulation to frame, 1 minute: 1,280 megohms.
07:55
Cold ohms: 1.1435 / 1.1460 / 1.1444.
08:20
Heat run. No trouble with the bench.
09:20
Shutdown. One of the Kelvin clips came apart in my hand, had to get the spare set out of the cabinet. First
reading at 150 s, every 30 s from there.
Time after shutdown, s
T1-T2, ohm
Time after shutdown, s
T1-T2, ohm
150
1.5000
390
1.4650
180
1.4946
420
1.4629
210
1.4892
450
1.4594
240
1.4850
480
1.4571
270
1.4794
510
1.4550
300
1.4757
540
1.4523
330
1.4722
570
1.4497
360
1.4693
600
1.4481
09:34
Insulation hot, 1 minute: 24 megohms.
13:10
Motor back on hoist 4. Brake at 1-1/4 in, gap 0.031.
Thursday 03/12/2026, hoist 4, TT-1
Shop 20 °C, 45 % RH.
07:50
Zeroed, shunt in the header.
08:15
Whole sequence start to finish with no stops. Smoothest of the four.
09:29
Limits and transmitter. Off the tower 10:20.
15:10
LC-101 and SC-204 pulled and boxed for Earl, they are due at the end of the month anyway.

--- page 4 of 4 ---
WO 260412   Shop test log   C. Edwards
Page 4
Quick tally, my read, 03/12/2026
Heat runs still need working up from the ohms. End-turn thermocouple looked normal for all of them.
Hoist 1
Hoist 2
Hoist 3
Hoist 4
6.1 ohms balance
OK
OK
OK
OK
6.2 / 6.4 insulation, as read
1,450 / 52
1,620 / 68
610 / 47
1,280 / 24
6.3 heat run
To work up
To work up
To work up
To work up
7.1 speed
OK
OK
OK
OK
7.2 amps
OK
OK
OK
OK
7.3 amps unbalance
NO, 12 %
OK
OK
OK
7.4 stops
OK
OK
OK
OK
7.5 brake release
OK
OK
OK
OK
7.6 static hold
OK
OK on repeat
OK
OK
7.7 overload cutout
OK
OK
NO, 127 %
OK
7.8 limits
OK
OK
OK
OK
7.9 transmitter
OK
OK
OK
OK
My read
Hold
Good
Hold
Good
```

## TR-2025-31\_bar\_screen\_rake\_drive.docx

[Open the file](inputs/TR-2025-31_bar_screen_rake_drive.docx) · Word document, 38 KB

**Test Report TR-2025-31**

Rebuilt bar screen rake drive, Southwest Headworks, screen 2

| Equipment             | Rake drive gearmotor, 3 HP, tag BSR-1102, s/n 88-4471 |
|-----------------------|-------------------------------------------------------|
| Work order            | WO 251907                                             |
| Procedure             | ATP-BS-006 Rev A                                      |
| Tested                | 11/04/2025 to 11/05/2025, DY-2                        |
| Tested by / report by | C. Edwards / C. Edwards                               |
| Distribution          | D. Nichols, G. Li, K. Patel                           |

#### 1 Summary

The rake drive met all seven acceptance criteria and can be returned to screen 2. Nothing is outstanding.

#### 2 Results

| **Step** | **Test**                         | **Result**          | **Limit**        | **Disposition** |
|----------|----------------------------------|---------------------|------------------|-----------------|
| 5.1      | Winding resistance unbalance     | 0.4 %               | 2.0 % max        | Pass            |
| 5.2      | Insulation resistance at 40 °C   | 890 megohms         | 100 min          | Pass            |
| 5.3      | No-load current, highest phase   | 2.1 A               | 2.6 A max        | Pass            |
| 5.4      | Full-load speed                  | 34.8 rpm            | 34 to 36 rpm     | Pass            |
| 5.5      | Full-load current, highest phase | 4.4 A               | 4.8 A max        | Pass            |
| 5.6      | Torque limiter trip, 3 trials    | 412, 409, 415 lb-ft | 390 to 430 lb-ft | Pass            |
| 5.7      | Gearcase temperature, 2 h        | 61 °C               | 80 °C max        | Pass            |

#### 3 How the tests were run

All tests were run on DY-2 in the order of the procedure. Shop air was 19 to 21 °C. Insulation resistance was read at 1,950 megohms with the winding at 28.7 °C and corrected to 40 °C. The torque limiter was tripped three times from cold with two minutes between trials.

#### 4 Departures from the procedure

None.

#### 5 Instruments

| **ID** | **Instrument**               | **Calibration due** |
|--------|------------------------------|---------------------|
| TQ-07  | Torque transducer, 100 lb-ft | 09/12/2026          |
| PA-03  | Power analyzer               | 06/18/2026          |
| IR-05  | Insulation tester            | 05/06/2026          |
| MO-02  | Micro-ohmmeter               | 07/22/2026          |

#### 6 Signatures

| Prepared | C. Edwards | 11/06/2025 |
|----------|------------|------------|
| Reviewed | D. Nichols | 11/07/2025 |
| Accepted | G. Li      | 11/07/2025 |

## TT1\_hoist1\_20260303.csv

[Open the file](inputs/TT1_hoist1_20260303.csv) · CSV table, 325 KB

| # BMSFD CENTRAL MAINTENANCE - LOAD TOWER TT-1 - DAQ EXPORT |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| # Hoist: 1   s/n CL-26-0117   tag FGH-2201 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # Date: 03/03/2026   Operator: C. Edwards   Tower helper: C. Watkins |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # Tower supply: MCC-4 bucket 7   Line CTs: CT-11/12/13 on supply side of contactor (L1 L2 L3) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # Load channel: LC-101 cell / SC-204 conditioner | lbf   Position channel: LP-06 laser | inches above low stop (up = +) |   |   |   |   |   |   |   |   |   |   |   |   |
| # Daily load channel readings: zero 4 lbf   shunt 15004 lbf |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # MTR\_ON = motor contactor aux   BRK\_REL = brake release switch (1 = released)   OL\_TRIP = hoist overload cutout contact (1 = tripped)   V\_BRK = brake coil volts |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # RUN INDEX |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # 1-T01  08:40:00  RATED LOAD RAISE  10 Hz  500 rows |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # 1-T02  08:49:49  RATED LOAD RAISE (repeat | leads rolled 1)  10 Hz  500 rows |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # 1-T03  09:04:39  RATED LOAD RAISE (repeat | leads rolled 2)  10 Hz  500 rows |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # 1-T04  09:31:29  RATED LOAD LOWER  10 Hz  480 rows |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # 1-T05  09:40:17  BRAKE STOP | LOWERING | 1 of 5  50 Hz  200 rows |   |   |   |   |   |   |   |   |   |   |   |   |
| # 1-T06  09:43:21  BRAKE STOP | LOWERING | 2 of 5  50 Hz  200 rows |   |   |   |   |   |   |   |   |   |   |   |   |
| # 1-T07  09:46:25  BRAKE STOP | LOWERING | 3 of 5  50 Hz  200 rows |   |   |   |   |   |   |   |   |   |   |   |   |
| # 1-T08  09:49:29  BRAKE STOP | LOWERING | 4 of 5  50 Hz  200 rows |   |   |   |   |   |   |   |   |   |   |   |   |
| # 1-T09  09:52:33  BRAKE STOP | LOWERING | 5 of 5  50 Hz  200 rows |   |   |   |   |   |   |   |   |   |   |   |   |
| # 1-T10  09:55:37  BRAKE RELEASE VOLTAGE | 1 of 3  5 Hz  211 rows |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # 1-T11  09:59:19  BRAKE RELEASE VOLTAGE | 2 of 3  5 Hz  211 rows |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # 1-T12  10:03:01  BRAKE RELEASE VOLTAGE | 3 of 3  5 Hz  212 rows |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # 1-T13  10:06:43  STATIC BRAKE HOLD  1 Hz  660 rows |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # 1-T14  10:23:42  OVERLOAD CUTOUT | 1 of 3  10 Hz  176 rows |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # 1-T15  10:28:00  OVERLOAD CUTOUT | 2 of 3  10 Hz  177 rows |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # 1-T16  10:32:17  OVERLOAD CUTOUT | 3 of 3  10 Hz  175 rows |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| RUN | t\_s | LOAD\_lbf | POS\_in | V\_L12 | V\_L23 | V\_L31 | I\_L1 | I\_L2 | I\_L3 | kW | MTR\_ON | V\_BRK | BRK\_REL | OL\_TRIP |
| 1-T01 | 0.0 | 20060 | 4.00 | 467.2 | 454.5 | 465.5 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | 0 | 0 | 0 |
| 1-T01 | 0.1 | 20063 | 4.00 | 466.3 | 454.4 | 464.9 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | 0 | 0 | 0 |
| 1-T01 | 0.2 | 20046 | 4.00 | 467.3 | 454.3 | 465.7 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | 0 | 0 | 0 |
| 1-T01 | 0.3 | 20055 | 4.00 | 466.9 | 453.6 | 465.9 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | 0 | 0 | 0 |
| 1-T01 | 0.4 | 20049 | 4.00 | 467.1 | 453.9 | 465.4 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | 0 | 0 | 0 |
| 1-T01 | 0.5 | 20063 | 4.00 | 467.5 | 454.0 | 465.0 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | 0 | 0 | 0 |
| 1-T01 | 0.6 | 20047 | 4.00 | 466.5 | 454.3 | 465.4 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | 0 | 0 | 0 |
| 1-T01 | 0.7 | 20046 | 4.00 | 466.5 | 454.6 | 465.2 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | 0 | 0 | 0 |
| 1-T01 | 0.8 | 20050 | 4.00 | 466.9 | 454.0 | 465.7 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | 0 | 0 | 0 |
| 1-T01 | 0.9 | 20044 | 4.00 | 467.4 | 454.3 | 465.1 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | 0 | 0 | 0 |
| 1-T01 | 1.0 | 20054 | 4.06 | 466.3 | 453.6 | 464.2 | 65.87 | 52.03 | 57.76 | 15.41 | 1 | 460 | 1 | 0 |
| 1-T01 | 1.1 | 20086 | 4.18 | 466.2 | 453.3 | 464.7 | 54.48 | 42.78 | 48.20 | 15.42 | 1 | 463 | 1 | 0 |
| 1-T01 | 1.2 | 20036 | 4.36 | 465.5 | 452.5 | 464.1 | 43.07 | 33.69 | 38.01 | 15.46 | 1 | 460 | 1 | 0 |
| 1-T01 | 1.3 | 20096 | 4.60 | 465.9 | 452.9 | 464.5 | 31.81 | 24.80 | 28.17 | 15.46 | 1 | 461 | 1 | 0 |
| 1-T01 | 1.4 | 20056 | 4.84 | 465.3 | 452.9 | 463.8 | 12.62 | 10.02 | 11.18 | 7.35 | 1 | 458 | 1 | 0 |
| 1-T01 | 1.5 | 20069 | 5.08 | 465.6 | 452.7 | 464.7 | 12.69 | 9.83 | 11.23 | 7.33 | 1 | 462 | 1 | 0 |
| 1-T01 | 1.6 | 20097 | 5.32 | 466.2 | 452.6 | 464.4 | 12.72 | 9.94 | 11.12 | 7.37 | 1 | 460 | 1 | 0 |
| 1-T01 | 1.7 | 20060 | 5.56 | 465.9 | 454.0 | 464.4 | 12.58 | 9.99 | 11.14 | 7.35 | 1 | 459 | 1 | 0 |
| 1-T01 | 1.8 | 20080 | 5.80 | 466.6 | 453.2 | 464.4 | 12.65 | 9.98 | 11.10 | 7.36 | 1 | 459 | 1 | 0 |
| 1-T01 | 1.9 | 20065 | 6.04 | 466.1 | 453.0 | 464.4 | 12.70 | 9.94 | 11.16 | 7.34 | 1 | 460 | 1 | 0 |
| 1-T01 | 2.0 | 20029 | 6.28 | 466.3 | 452.9 | 464.0 | 12.71 | 9.92 | 11.15 | 7.33 | 1 | 460 | 1 | 0 |
| 1-T01 | 2.1 | 20027 | 6.52 | 465.8 | 453.1 | 464.8 | 12.64 | 9.97 | 11.20 | 7.33 | 1 | 460 | 1 | 0 |
| 1-T01 | 2.2 | 20097 | 6.76 | 465.9 | 452.8 | 464.4 | 12.71 | 9.97 | 11.18 | 7.32 | 1 | 459 | 1 | 0 |
| 1-T01 | 2.3 | 20103 | 7.00 | 465.3 | 452.8 | 464.3 | 12.65 | 9.91 | 11.24 | 7.34 | 1 | 459 | 1 | 0 |
| 1-T01 | 2.4 | 20009 | 7.24 | 465.8 | 453.4 | 464.6 | 12.63 | 9.98 | 11.19 | 7.33 | 1 | 460 | 1 | 0 |
| 1-T01 | 2.5 | 19998 | 7.48 | 465.6 | 453.1 | 464.0 | 12.65 | 10.04 | 11.17 | 7.35 | 1 | 461 | 1 | 0 |
| 1-T01 | 2.6 | 20090 | 7.72 | 466.0 | 452.5 | 464.4 | 12.69 | 9.91 | 11.19 | 7.33 | 1 | 459 | 1 | 0 |
| 1-T01 | 2.7 | 20044 | 7.96 | 465.7 | 452.8 | 464.3 | 12.66 | 9.96 | 11.22 | 7.34 | 1 | 460 | 1 | 0 |
| 1-T01 | 2.8 | 20031 | 8.20 | 465.2 | 453.5 | 464.4 | 12.52 | 10.00 | 11.29 | 7.37 | 1 | 460 | 1 | 0 |
| 1-T01 | 2.9 | 20077 | 8.44 | 465.9 | 454.0 | 464.6 | 12.54 | 9.99 | 11.13 | 7.34 | 1 | 461 | 1 | 0 |
| 1-T01 | 3.0 | 20083 | 8.68 | 466.0 | 453.6 | 464.5 | 12.59 | 10.01 | 11.16 | 7.37 | 1 | 458 | 1 | 0 |
| 1-T01 | 3.1 | 20055 | 8.92 | 465.9 | 453.8 | 463.9 | 12.55 | 10.07 | 11.14 | 7.32 | 1 | 459 | 1 | 0 |
| 1-T01 | 3.2 | 20048 | 9.16 | 465.6 | 453.2 | 464.3 | 12.60 | 10.01 | 11.20 | 7.37 | 1 | 460 | 1 | 0 |

… (4,796 more rows in the original file)

## TT1\_hoist2\_20260305.csv

[Open the file](inputs/TT1_hoist2_20260305.csv) · CSV table, 254 KB

| # BMSFD CENTRAL MAINTENANCE - LOAD TOWER TT-1 - DAQ EXPORT |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| # Hoist: 2   s/n CL-26-0118   tag FGH-2202 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # Date: 03/05/2026   Operator: C. Edwards   Tower helper: C. Watkins |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # Tower supply: MCC-4 bucket 7   Line CTs: CT-11/12/13 on supply side of contactor (L1 L2 L3) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # Load channel: LC-101 cell / SC-204 conditioner | lbf   Position channel: LP-06 laser | inches above low stop (up = +) |   |   |   |   |   |   |   |   |   |   |   |   |
| # Daily load channel readings: zero -6 lbf   shunt 14997 lbf |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # MTR\_ON = motor contactor aux   BRK\_REL = brake release switch (1 = released)   OL\_TRIP = hoist overload cutout contact (1 = tripped)   V\_BRK = brake coil volts |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # RUN INDEX |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # 2-T01  08:25:00  RATED LOAD RAISE  10 Hz  500 rows |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # 2-T02  08:34:49  RATED LOAD LOWER  10 Hz  480 rows |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # 2-T03  08:43:37  BRAKE STOP | LOWERING | 1 of 5  50 Hz  200 rows |   |   |   |   |   |   |   |   |   |   |   |   |
| # 2-T04  08:46:41  BRAKE STOP | LOWERING | 2 of 5  50 Hz  200 rows |   |   |   |   |   |   |   |   |   |   |   |   |
| # 2-T05  08:49:45  BRAKE STOP | LOWERING | 3 of 5  50 Hz  200 rows |   |   |   |   |   |   |   |   |   |   |   |   |
| # 2-T06  08:52:49  BRAKE STOP | LOWERING | 4 of 5  50 Hz  200 rows |   |   |   |   |   |   |   |   |   |   |   |   |
| # 2-T07  08:55:53  BRAKE STOP | LOWERING | 5 of 5  50 Hz  200 rows |   |   |   |   |   |   |   |   |   |   |   |   |
| # 2-T08  08:58:57  BRAKE RELEASE VOLTAGE | 1 of 3  5 Hz  189 rows |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # 2-T09  09:02:35  BRAKE RELEASE VOLTAGE | 2 of 3  5 Hz  190 rows |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # 2-T10  09:06:13  BRAKE RELEASE VOLTAGE | 3 of 3  5 Hz  190 rows |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # 2-T11  09:09:50  STATIC BRAKE HOLD  1 Hz  62 rows |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # 2-T12  09:57:51  STATIC BRAKE HOLD (repeat)  1 Hz  660 rows |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # 2-T13  10:14:50  OVERLOAD CUTOUT | 1 of 3  10 Hz  172 rows |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # 2-T14  10:19:08  OVERLOAD CUTOUT | 2 of 3  10 Hz  173 rows |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # 2-T15  10:23:25  OVERLOAD CUTOUT | 3 of 3  10 Hz  173 rows |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| RUN | t\_s | LOAD\_lbf | POS\_in | V\_L12 | V\_L23 | V\_L31 | I\_L1 | I\_L2 | I\_L3 | kW | MTR\_ON | V\_BRK | BRK\_REL | OL\_TRIP |
| 2-T01 | 0.0 | 20090 | 4.00 | 462.4 | 461.2 | 463.0 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | 0 | 0 | 0 |
| 2-T01 | 0.1 | 20094 | 4.00 | 462.0 | 460.3 | 462.9 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | 0 | 0 | 0 |
| 2-T01 | 0.2 | 20076 | 4.00 | 462.8 | 461.3 | 462.9 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | 0 | 0 | 0 |
| 2-T01 | 0.3 | 20084 | 4.00 | 462.4 | 461.3 | 463.6 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | 0 | 0 | 0 |
| 2-T01 | 0.4 | 20106 | 4.00 | 462.8 | 460.7 | 463.2 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | 0 | 0 | 0 |
| 2-T01 | 0.5 | 20093 | 4.00 | 462.8 | 461.0 | 463.2 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | 0 | 0 | 0 |
| 2-T01 | 0.6 | 20064 | 4.00 | 462.4 | 461.3 | 462.7 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | 0 | 0 | 0 |
| 2-T01 | 0.7 | 20109 | 4.00 | 462.3 | 460.8 | 462.9 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | 0 | 0 | 0 |
| 2-T01 | 0.8 | 20076 | 4.00 | 462.3 | 460.9 | 463.3 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | 0 | 0 | 0 |
| 2-T01 | 0.9 | 20088 | 4.00 | 463.0 | 460.9 | 463.5 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | 0 | 0 | 0 |
| 2-T01 | 1.0 | 20099 | 4.06 | 461.6 | 459.1 | 461.7 | 59.72 | 57.24 | 58.30 | 15.44 | 1 | 459 | 1 | 0 |
| 2-T01 | 1.1 | 20077 | 4.18 | 460.6 | 459.7 | 461.5 | 48.74 | 47.73 | 48.67 | 15.47 | 1 | 460 | 1 | 0 |
| 2-T01 | 1.2 | 20068 | 4.36 | 461.3 | 460.0 | 461.6 | 38.60 | 37.59 | 38.32 | 15.45 | 1 | 460 | 1 | 0 |
| 2-T01 | 1.3 | 20078 | 4.60 | 461.0 | 460.2 | 461.1 | 28.27 | 28.08 | 27.94 | 15.42 | 1 | 461 | 1 | 0 |
| 2-T01 | 1.4 | 20089 | 4.84 | 461.5 | 460.2 | 461.4 | 11.34 | 11.21 | 11.22 | 7.33 | 1 | 460 | 1 | 0 |
| 2-T01 | 1.5 | 20092 | 5.08 | 461.2 | 460.3 | 461.8 | 11.30 | 11.13 | 11.30 | 7.39 | 1 | 460 | 1 | 0 |
| 2-T01 | 1.6 | 20036 | 5.32 | 461.8 | 459.3 | 461.9 | 11.51 | 11.00 | 11.23 | 7.33 | 1 | 460 | 1 | 0 |
| 2-T01 | 1.7 | 20121 | 5.56 | 462.0 | 459.5 | 462.4 | 11.49 | 10.93 | 11.25 | 7.38 | 1 | 460 | 1 | 0 |
| 2-T01 | 1.8 | 20114 | 5.80 | 461.8 | 460.2 | 462.5 | 11.40 | 11.02 | 11.29 | 7.39 | 1 | 460 | 1 | 0 |
| 2-T01 | 1.9 | 20088 | 6.04 | 461.1 | 459.7 | 461.8 | 11.36 | 11.04 | 11.29 | 7.34 | 1 | 459 | 1 | 0 |
| 2-T01 | 2.0 | 20050 | 6.28 | 461.9 | 459.7 | 462.2 | 11.47 | 10.99 | 11.23 | 7.36 | 1 | 460 | 1 | 0 |
| 2-T01 | 2.1 | 20049 | 6.52 | 461.1 | 459.4 | 461.7 | 11.42 | 11.02 | 11.32 | 7.36 | 1 | 461 | 1 | 0 |
| 2-T01 | 2.2 | 20068 | 6.76 | 461.5 | 459.6 | 461.7 | 11.43 | 11.02 | 11.23 | 7.35 | 1 | 459 | 1 | 0 |
| 2-T01 | 2.3 | 20127 | 7.00 | 461.9 | 460.2 | 461.8 | 11.43 | 11.14 | 11.19 | 7.34 | 1 | 461 | 1 | 0 |
| 2-T01 | 2.4 | 20126 | 7.24 | 461.3 | 460.2 | 462.0 | 11.38 | 11.01 | 11.29 | 7.33 | 1 | 460 | 1 | 0 |
| 2-T01 | 2.5 | 20058 | 7.48 | 460.8 | 460.2 | 462.5 | 11.24 | 11.02 | 11.38 | 7.35 | 1 | 459 | 1 | 0 |
| 2-T01 | 2.6 | 20059 | 7.72 | 461.3 | 460.1 | 461.5 | 11.36 | 11.11 | 11.25 | 7.33 | 1 | 460 | 1 | 0 |
| 2-T01 | 2.7 | 20101 | 7.96 | 460.5 | 460.1 | 461.9 | 11.28 | 11.06 | 11.39 | 7.34 | 1 | 459 | 1 | 0 |
| 2-T01 | 2.8 | 20111 | 8.20 | 461.7 | 459.9 | 462.0 | 11.40 | 11.03 | 11.30 | 7.38 | 1 | 459 | 1 | 0 |
| 2-T01 | 2.9 | 20090 | 8.44 | 461.1 | 459.4 | 461.6 | 11.42 | 11.00 | 11.28 | 7.35 | 1 | 460 | 1 | 0 |
| 2-T01 | 3.0 | 20058 | 8.68 | 461.1 | 459.8 | 461.9 | 11.31 | 11.04 | 11.29 | 7.36 | 1 | 459 | 1 | 0 |
| 2-T01 | 3.1 | 20113 | 8.92 | 461.9 | 460.3 | 462.2 | 11.42 | 11.10 | 11.20 | 7.37 | 1 | 462 | 1 | 0 |
| 2-T01 | 3.2 | 20080 | 9.16 | 461.2 | 459.4 | 461.8 | 11.38 | 11.03 | 11.25 | 7.37 | 1 | 459 | 1 | 0 |
| 2-T01 | 3.3 | 20103 | 9.40 | 461.3 | 459.9 | 461.5 | 11.38 | 11.11 | 11.23 | 7.34 | 1 | 458 | 1 | 0 |

… (3,782 more rows in the original file)

## TT1\_hoist3\_20260310.csv

[Open the file](inputs/TT1_hoist3_20260310.csv) · CSV table, 260 KB

| # BMSFD CENTRAL MAINTENANCE - LOAD TOWER TT-1 - DAQ EXPORT |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| # Hoist: 3   s/n CL-26-0119   tag FGH-2203 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # Date: 03/10/2026   Operator: C. Edwards   Tower helper: C. Watkins |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # Tower supply: MCC-4 bucket 7   Line CTs: CT-11/12/13 on supply side of contactor (L1 L2 L3) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # Load channel: LC-101 cell / SC-204 conditioner | lbf   Position channel: LP-06 laser | inches above low stop (up = +) |   |   |   |   |   |   |   |   |   |   |   |   |
| # Daily load channel readings: zero 3 lbf   shunt 15631 lbf |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # MTR\_ON = motor contactor aux   BRK\_REL = brake release switch (1 = released)   OL\_TRIP = hoist overload cutout contact (1 = tripped)   V\_BRK = brake coil volts |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # RUN INDEX |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # 3-T01  08:50:00  RATED LOAD RAISE  10 Hz  500 rows |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # 3-T02  08:59:49  RATED LOAD LOWER  10 Hz  480 rows |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # 3-T03  09:08:37  BRAKE STOP | LOWERING | 1 of 5  50 Hz  200 rows |   |   |   |   |   |   |   |   |   |   |   |   |
| # 3-T04  09:11:41  BRAKE STOP | LOWERING | 2 of 5  50 Hz  200 rows |   |   |   |   |   |   |   |   |   |   |   |   |
| # 3-T05  09:14:45  BRAKE STOP | LOWERING | 3 of 5  50 Hz  200 rows |   |   |   |   |   |   |   |   |   |   |   |   |
| # 3-T06  09:17:49  BRAKE STOP | LOWERING | 4 of 5  50 Hz  200 rows |   |   |   |   |   |   |   |   |   |   |   |   |
| # 3-T07  09:20:53  BRAKE STOP | LOWERING | 5 of 5  50 Hz  200 rows |   |   |   |   |   |   |   |   |   |   |   |   |
| # 3-T08  09:23:57  BRAKE RELEASE VOLTAGE | 1 of 3  5 Hz  214 rows |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # 3-T09  09:27:40  BRAKE RELEASE VOLTAGE | 2 of 3  5 Hz  213 rows |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # 3-T10  09:31:22  BRAKE RELEASE VOLTAGE | 3 of 3  5 Hz  214 rows |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # 3-T11  09:35:05  STATIC BRAKE HOLD  1 Hz  660 rows |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # 3-T12  09:52:04  OVERLOAD CUTOUT | 1 of 3  10 Hz  200 rows |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # 3-T13  09:56:24  OVERLOAD CUTOUT | 2 of 3  10 Hz  199 rows |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # 3-T14  10:00:44  OVERLOAD CUTOUT | 3 of 3  10 Hz  201 rows |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| RUN | t\_s | LOAD\_lbf | POS\_in | V\_L12 | V\_L23 | V\_L31 | I\_L1 | I\_L2 | I\_L3 | kW | MTR\_ON | V\_BRK | BRK\_REL | OL\_TRIP |
| 3-T01 | 0.0 | 20056 | 4.00 | 462.6 | 462.2 | 461.6 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | 0 | 0 | 0 |
| 3-T01 | 0.1 | 20091 | 4.00 | 462.9 | 461.7 | 461.1 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | 0 | 0 | 0 |
| 3-T01 | 0.2 | 20074 | 4.00 | 463.3 | 462.0 | 461.6 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | 0 | 0 | 0 |
| 3-T01 | 0.3 | 20045 | 4.00 | 463.1 | 462.3 | 460.8 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | 0 | 0 | 0 |
| 3-T01 | 0.4 | 20066 | 4.00 | 463.0 | 462.3 | 461.5 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | 0 | 0 | 0 |
| 3-T01 | 0.5 | 20049 | 4.00 | 462.8 | 461.3 | 461.2 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | 0 | 0 | 0 |
| 3-T01 | 0.6 | 20068 | 4.00 | 463.4 | 462.1 | 462.1 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | 0 | 0 | 0 |
| 3-T01 | 0.7 | 20064 | 4.00 | 463.3 | 462.4 | 461.4 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | 0 | 0 | 0 |
| 3-T01 | 0.8 | 20059 | 4.00 | 463.0 | 461.7 | 461.4 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | 0 | 0 | 0 |
| 3-T01 | 0.9 | 20055 | 4.00 | 463.3 | 462.0 | 461.3 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | 0 | 0 | 0 |
| 3-T01 | 1.0 | 20049 | 4.06 | 462.0 | 461.2 | 460.5 | 56.52 | 56.08 | 55.15 | 14.77 | 1 | 460 | 1 | 0 |
| 3-T01 | 1.1 | 20095 | 4.18 | 461.8 | 461.5 | 460.4 | 46.95 | 46.70 | 45.45 | 14.81 | 1 | 461 | 1 | 0 |
| 3-T01 | 1.2 | 20053 | 4.36 | 462.1 | 460.5 | 459.9 | 37.27 | 36.70 | 35.79 | 14.79 | 1 | 460 | 1 | 0 |
| 3-T01 | 1.3 | 20054 | 4.60 | 461.6 | 460.4 | 460.7 | 27.32 | 26.73 | 26.60 | 14.84 | 1 | 460 | 1 | 0 |
| 3-T01 | 1.4 | 20059 | 4.84 | 461.4 | 460.1 | 460.2 | 10.98 | 10.76 | 10.64 | 7.04 | 1 | 459 | 1 | 0 |
| 3-T01 | 1.5 | 20097 | 5.08 | 461.6 | 461.2 | 460.7 | 10.82 | 10.75 | 10.68 | 7.03 | 1 | 459 | 1 | 0 |
| 3-T01 | 1.6 | 20014 | 5.32 | 462.1 | 460.8 | 460.7 | 10.96 | 10.76 | 10.63 | 7.10 | 1 | 459 | 1 | 0 |
| 3-T01 | 1.7 | 20113 | 5.56 | 462.4 | 460.5 | 461.2 | 11.02 | 10.60 | 10.69 | 7.07 | 1 | 459 | 1 | 0 |
| 3-T01 | 1.8 | 20095 | 5.80 | 461.7 | 461.1 | 460.1 | 10.90 | 10.85 | 10.57 | 7.06 | 1 | 459 | 1 | 0 |
| 3-T01 | 1.9 | 20048 | 6.04 | 461.8 | 460.9 | 460.7 | 10.92 | 10.72 | 10.62 | 7.05 | 1 | 460 | 1 | 0 |
| 3-T01 | 2.0 | 20031 | 6.28 | 462.0 | 460.9 | 460.0 | 10.93 | 10.80 | 10.56 | 7.07 | 1 | 462 | 1 | 0 |
| 3-T01 | 2.1 | 20087 | 6.52 | 462.6 | 460.7 | 459.9 | 11.01 | 10.80 | 10.45 | 7.04 | 1 | 460 | 1 | 0 |
| 3-T01 | 2.2 | 20060 | 6.76 | 462.2 | 460.4 | 460.1 | 11.00 | 10.80 | 10.53 | 7.03 | 1 | 458 | 1 | 0 |
| 3-T01 | 2.3 | 20035 | 7.01 | 462.8 | 460.6 | 459.9 | 11.04 | 10.77 | 10.44 | 7.05 | 1 | 459 | 1 | 0 |
| 3-T01 | 2.4 | 20036 | 7.25 | 462.6 | 460.6 | 460.9 | 10.97 | 10.68 | 10.60 | 7.07 | 1 | 458 | 1 | 0 |
| 3-T01 | 2.5 | 20026 | 7.49 | 462.0 | 461.2 | 460.4 | 10.86 | 10.82 | 10.56 | 7.09 | 1 | 459 | 1 | 0 |
| 3-T01 | 2.6 | 20036 | 7.73 | 462.2 | 459.4 | 460.3 | 11.16 | 10.65 | 10.60 | 7.02 | 1 | 459 | 1 | 0 |
| 3-T01 | 2.7 | 20065 | 7.97 | 461.7 | 460.1 | 460.3 | 11.05 | 10.71 | 10.57 | 7.09 | 1 | 458 | 1 | 0 |
| 3-T01 | 2.8 | 20048 | 8.21 | 462.3 | 460.5 | 460.9 | 11.01 | 10.63 | 10.62 | 7.04 | 1 | 461 | 1 | 0 |
| 3-T01 | 2.9 | 20089 | 8.45 | 462.1 | 460.6 | 460.2 | 11.00 | 10.80 | 10.59 | 7.02 | 1 | 461 | 1 | 0 |
| 3-T01 | 3.0 | 20059 | 8.69 | 462.2 | 461.1 | 461.2 | 10.88 | 10.69 | 10.69 | 7.03 | 1 | 460 | 1 | 0 |
| 3-T01 | 3.1 | 20042 | 8.93 | 461.9 | 460.5 | 460.5 | 11.01 | 10.72 | 10.64 | 7.09 | 1 | 462 | 1 | 0 |
| 3-T01 | 3.2 | 20066 | 9.17 | 461.8 | 460.4 | 460.0 | 11.01 | 10.84 | 10.56 | 7.06 | 1 | 460 | 1 | 0 |
| 3-T01 | 3.3 | 20048 | 9.41 | 462.2 | 460.6 | 460.0 | 11.01 | 10.86 | 10.58 | 7.05 | 1 | 460 | 1 | 0 |
| 3-T01 | 3.4 | 20075 | 9.65 | 462.7 | 460.7 | 460.5 | 11.01 | 10.72 | 10.54 | 7.08 | 1 | 458 | 1 | 0 |

… (3,873 more rows in the original file)

## TT1\_hoist4\_20260312.csv

[Open the file](inputs/TT1_hoist4_20260312.csv) · CSV table, 252 KB

| # BMSFD CENTRAL MAINTENANCE - LOAD TOWER TT-1 - DAQ EXPORT |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| # Hoist: 4   s/n CL-26-0120   tag FGH-2204 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # Date: 03/12/2026   Operator: C. Edwards   Tower helper: C. Watkins |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # Tower supply: MCC-4 bucket 7   Line CTs: CT-11/12/13 on supply side of contactor (L1 L2 L3) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # Load channel: LC-101 cell / SC-204 conditioner | lbf   Position channel: LP-06 laser | inches above low stop (up = +) |   |   |   |   |   |   |   |   |   |   |   |   |
| # Daily load channel readings: zero 8 lbf   shunt 15634 lbf |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # MTR\_ON = motor contactor aux   BRK\_REL = brake release switch (1 = released)   OL\_TRIP = hoist overload cutout contact (1 = tripped)   V\_BRK = brake coil volts |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # RUN INDEX |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # 4-T01  08:15:00  RATED LOAD RAISE  10 Hz  500 rows |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # 4-T02  08:24:49  RATED LOAD LOWER  10 Hz  480 rows |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # 4-T03  08:33:37  BRAKE STOP | LOWERING | 1 of 5  50 Hz  200 rows |   |   |   |   |   |   |   |   |   |   |   |   |
| # 4-T04  08:36:41  BRAKE STOP | LOWERING | 2 of 5  50 Hz  200 rows |   |   |   |   |   |   |   |   |   |   |   |   |
| # 4-T05  08:39:45  BRAKE STOP | LOWERING | 3 of 5  50 Hz  200 rows |   |   |   |   |   |   |   |   |   |   |   |   |
| # 4-T06  08:42:49  BRAKE STOP | LOWERING | 4 of 5  50 Hz  200 rows |   |   |   |   |   |   |   |   |   |   |   |   |
| # 4-T07  08:45:53  BRAKE STOP | LOWERING | 5 of 5  50 Hz  200 rows |   |   |   |   |   |   |   |   |   |   |   |   |
| # 4-T08  08:48:57  BRAKE RELEASE VOLTAGE | 1 of 3  5 Hz  210 rows |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # 4-T09  08:52:39  BRAKE RELEASE VOLTAGE | 2 of 3  5 Hz  211 rows |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # 4-T10  08:56:21  BRAKE RELEASE VOLTAGE | 3 of 3  5 Hz  211 rows |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # 4-T11  09:00:03  STATIC BRAKE HOLD  1 Hz  660 rows |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # 4-T12  09:17:02  OVERLOAD CUTOUT | 1 of 3  10 Hz  164 rows |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # 4-T13  09:21:18  OVERLOAD CUTOUT | 2 of 3  10 Hz  163 rows |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # 4-T14  09:25:35  OVERLOAD CUTOUT | 3 of 3  10 Hz  165 rows |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| RUN | t\_s | LOAD\_lbf | POS\_in | V\_L12 | V\_L23 | V\_L31 | I\_L1 | I\_L2 | I\_L3 | kW | MTR\_ON | V\_BRK | BRK\_REL | OL\_TRIP |
| 4-T01 | 0.0 | 20076 | 4.00 | 461.9 | 463.3 | 461.1 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | 0 | 0 | 0 |
| 4-T01 | 0.1 | 20060 | 4.00 | 462.1 | 462.7 | 461.4 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | 0 | 0 | 0 |
| 4-T01 | 0.2 | 20059 | 4.00 | 461.9 | 462.5 | 461.3 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | 0 | 0 | 0 |
| 4-T01 | 0.3 | 20055 | 4.00 | 462.2 | 463.5 | 461.4 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | 0 | 0 | 0 |
| 4-T01 | 0.4 | 20059 | 4.00 | 462.2 | 463.2 | 461.5 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | 0 | 0 | 0 |
| 4-T01 | 0.5 | 20072 | 4.00 | 461.6 | 463.0 | 461.2 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | 0 | 0 | 0 |
| 4-T01 | 0.6 | 20060 | 4.00 | 461.8 | 462.9 | 461.4 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | 0 | 0 | 0 |
| 4-T01 | 0.7 | 20081 | 4.00 | 461.9 | 463.2 | 461.0 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | 0 | 0 | 0 |
| 4-T01 | 0.8 | 20060 | 4.00 | 461.6 | 462.9 | 461.6 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | 0 | 0 | 0 |
| 4-T01 | 0.9 | 20074 | 4.00 | 461.6 | 462.4 | 461.4 | 0.00 | 0.00 | 0.00 | 0.00 | 0 | 0 | 0 | 0 |
| 4-T01 | 1.0 | 20053 | 4.06 | 460.8 | 461.9 | 460.2 | 55.45 | 56.52 | 55.70 | 14.79 | 1 | 459 | 1 | 0 |
| 4-T01 | 1.1 | 20050 | 4.18 | 460.7 | 461.9 | 460.4 | 45.53 | 47.06 | 46.06 | 14.81 | 1 | 463 | 1 | 0 |
| 4-T01 | 1.2 | 20066 | 4.36 | 460.8 | 461.5 | 460.2 | 36.43 | 37.06 | 36.56 | 14.79 | 1 | 460 | 1 | 0 |
| 4-T01 | 1.3 | 20051 | 4.60 | 460.5 | 461.7 | 460.1 | 26.48 | 27.47 | 26.87 | 14.77 | 1 | 459 | 1 | 0 |
| 4-T01 | 1.4 | 20056 | 4.84 | 460.7 | 462.3 | 460.6 | 10.55 | 10.96 | 10.78 | 7.02 | 1 | 461 | 1 | 0 |
| 4-T01 | 1.5 | 20041 | 5.08 | 461.2 | 462.3 | 460.0 | 10.62 | 11.06 | 10.67 | 7.07 | 1 | 461 | 1 | 0 |
| 4-T01 | 1.6 | 20071 | 5.32 | 460.8 | 461.8 | 460.2 | 10.68 | 10.97 | 10.71 | 7.08 | 1 | 461 | 1 | 0 |
| 4-T01 | 1.7 | 20029 | 5.56 | 460.6 | 461.0 | 459.5 | 10.73 | 10.93 | 10.65 | 7.07 | 1 | 460 | 1 | 0 |
| 4-T01 | 1.8 | 20043 | 5.80 | 460.8 | 461.7 | 460.5 | 10.62 | 10.92 | 10.74 | 7.02 | 1 | 459 | 1 | 0 |
| 4-T01 | 1.9 | 20105 | 6.04 | 460.7 | 461.6 | 460.8 | 10.67 | 10.85 | 10.80 | 7.09 | 1 | 459 | 1 | 0 |
| 4-T01 | 2.0 | 20098 | 6.28 | 460.7 | 462.4 | 459.9 | 10.56 | 11.05 | 10.70 | 7.02 | 1 | 459 | 1 | 0 |
| 4-T01 | 2.1 | 20049 | 6.52 | 461.0 | 462.1 | 460.3 | 10.63 | 10.95 | 10.73 | 7.07 | 1 | 460 | 1 | 0 |
| 4-T01 | 2.2 | 20029 | 6.76 | 460.8 | 462.1 | 459.8 | 10.57 | 11.05 | 10.70 | 7.03 | 1 | 459 | 1 | 0 |
| 4-T01 | 2.3 | 20073 | 7.00 | 460.7 | 462.6 | 459.8 | 10.51 | 11.09 | 10.70 | 7.02 | 1 | 460 | 1 | 0 |
| 4-T01 | 2.4 | 20020 | 7.24 | 460.7 | 461.8 | 460.0 | 10.62 | 10.96 | 10.73 | 7.05 | 1 | 461 | 1 | 0 |
| 4-T01 | 2.5 | 20074 | 7.48 | 460.1 | 461.5 | 460.8 | 10.52 | 10.93 | 10.86 | 7.06 | 1 | 461 | 1 | 0 |
| 4-T01 | 2.6 | 20069 | 7.72 | 460.2 | 461.6 | 460.0 | 10.56 | 10.95 | 10.79 | 7.03 | 1 | 461 | 1 | 0 |
| 4-T01 | 2.7 | 20046 | 7.96 | 460.7 | 461.4 | 459.6 | 10.67 | 10.95 | 10.73 | 7.04 | 1 | 461 | 1 | 0 |
| 4-T01 | 2.8 | 20088 | 8.20 | 460.8 | 462.2 | 460.3 | 10.59 | 10.93 | 10.74 | 7.07 | 1 | 459 | 1 | 0 |
| 4-T01 | 2.9 | 20060 | 8.44 | 460.8 | 461.7 | 460.1 | 10.65 | 10.95 | 10.73 | 7.03 | 1 | 458 | 1 | 0 |
| 4-T01 | 3.0 | 20014 | 8.68 | 460.9 | 461.9 | 460.0 | 10.66 | 10.99 | 10.75 | 7.01 | 1 | 461 | 1 | 0 |
| 4-T01 | 3.1 | 20040 | 8.92 | 461.0 | 462.0 | 460.8 | 10.62 | 10.89 | 10.77 | 7.06 | 1 | 460 | 1 | 0 |
| 4-T01 | 3.2 | 20006 | 9.16 | 461.2 | 461.9 | 460.8 | 10.65 | 10.87 | 10.73 | 7.05 | 1 | 461 | 1 | 0 |
| 4-T01 | 3.3 | 20028 | 9.40 | 460.2 | 461.8 | 460.3 | 10.56 | 10.98 | 10.80 | 7.04 | 1 | 458 | 1 | 0 |
| 4-T01 | 3.4 | 20035 | 9.64 | 460.5 | 462.0 | 460.5 | 10.61 | 10.94 | 10.81 | 7.04 | 1 | 459 | 1 | 0 |

… (3,756 more rows in the original file)
