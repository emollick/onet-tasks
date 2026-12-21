# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-118\_Cal\_Data\_Sheets.xlsx

[Open the file](output/26-118_Cal_Data_Sheets.xlsx) · Excel workbook, 44 KB

**Sheet: CF-07X**

| SANDY BAYOU FEEDS, INC.   Inverness, Mississippi |   |   |   |   |   | CF-07X  Rev 3 |   |   |
|---|---|---|---|---|---|---|---|---|
| CALIBRATION DATA SHEET INDEX |   |   |   |   |   |   |   |   |
| Tag | Service | Form | Cal class | Calibrated range or set point | Display range | Output / action | Loop drawing / rev | Detail or elementary / rev |
| LT-201 | Boiler 2 drum level | CF-07A | A | -23.06 to -5.36 inWC | -10.0 to +10.0 in about NWL | 4-20 mA, linear, direct | L-201 / 1 | I-501 / 1, E-601 / 1 |
| LV-201 | Boiler 2 feedwater valve, with I/P LY-201 | CF-07C | A | 4-20 mA in, 3-15 psig out | 0 to 100 % open | Air to close, fails open | L-201 / 1 | E-601 / 1 |
| FT-202 | Boiler 2 steam flow | CF-07A | B | 0.00 to +150.00 inWC | 0 to 25,000 lb/hr | 4-20 mA, linear with DP, direct | L-202 / 1 | I-502 / 1, E-601 / 1 |
| PT-203 | Boiler 2 steam header pressure | CF-07A | A | 6.24 to 206.24 psig | 0 to 200 psig at the header tap | 4-20 mA, linear, direct | L-203 / 1 | I-502 / 1, E-601 / 1 |
| TT-204 | Feedwater temperature | CF-07A | B | 114.68 to 156.91 ohms<br>(100 to 300 °F) | 100 to 300 °F | 4-20 mA, linear with temperature, direct | L-204 / 2 | E-601 / 1 |
| FT-205 | Boiler 2 feedwater flow | CF-07A | B | 0.00 to +200.00 inWC | 0 to 60 GPM | 4-20 mA, square root of DP, direct | L-205 / 1 | I-502 / 1, E-601 / 1 |
| PSHH-206 | High steam pressure cutout | CF-07B | S | 140.00 psig rising | N/A | NC opens, manual reset | L-206 / 1 | E-601 / 1 |
| PT-207 | Furnace pressure | CF-07A | B | -2.00 to +6.00 inWC | -2.0 to +6.0 inWC | 4-20 mA, linear, direct | L-207 / 1 | E-601 / 1 |
| LT-301 | Poultry fat tank level | CF-07A | B | -28.25 to +208.03 inWC | 0 to 22.0 ft above 0 % line | 4-20 mA, linear, direct | L-301 / 1 | I-503 / 1, E-602 / 1 |
| LT-302 | Fish oil tank level | CF-07A | B | -106.59 to -18.75 inWC | 0 to 8.00 ft above 0 % line | 4-20 mA, linear, direct | L-302 / 1 | I-504 / 1, E-602 / 1 |
| TT-303 | Fat supply temperature | CF-07A | B | 0.507 to 6.421 mV<br>(50 to 250 °F) | 50 to 250 °F | 4-20 mA, linear with temperature, direct | L-303 / 1 | E-602 / 1 |
| TSL-305 | Low fat temperature cutout | CF-07B | S | 100 °F falling | N/A | NO opens, auto reset | L-305 / 1 | E-602 / 1 |

**Sheet: LT-201**

| SANDY BAYOU FEEDS, INC.   Inverness, Mississippi |   |   |   |   |   | CF-07A  Rev 3 |   |   |
|---|---|---|---|---|---|---|---|---|
| CALIBRATION DATA SHEET   TRANSMITTER |   |   |   |   |   |   |   |   |
| Tag |   | LT-201 |   |   | Cal class |   | A |   |
| Service |   | Boiler 2 drum level |   |   | Location |   | Boiler 2 front, north side |   |
| Manufacturer |   | Rosemount |   |   | Model |   | 3051CD2 |   |
| Serial number |   | 2604418 |   |   | Sensor limits |   | -250 to +250 inWC |   |
| P&amp;ID |   | PID-201 / 1 |   |   | Loop drawing / rev |   | L-201 / 1 |   |
| Detail drawing / rev |   | I-501 / 1 |   |   | Elementary / rev |   | E-601 / 1 |   |
| Input applied |   | Differential pressure, HP minus LP. Negative = pump LP, vent HP |   |   | Input units |   | inWC |   |
| Calibrated range LRV |   | -23.06 |   |   | Calibrated range URV |   | -5.36 |   |
| Calibrated span |   | 17.7 |   |   | Display range |   | -10.0 to +10.0 in about NWL |   |
| Output |   | 4-20 mA, linear, direct |   |   | Square root taken in |   | N/A |   |
| Tolerance, % of span |   | ± 0.5 |   |   | Tolerance, mA |   | ± 0.08 |   |
| Range derivation |   | Water above lower tap: 0 % = 13 - 10 = 3 in, 100 % = 13 + 10 = 23 in.  Wet leg on LP = 26 in (I-501).<br>LRV = (3 x 0.890) + (23 x 0.005) - (26 x 0.994) = 2.670 + 0.115 - 25.844 = -23.059 inWC<br>URV = (23 x 0.890) + (3 x 0.005) - (26 x 0.994) = 20.470 + 0.015 - 25.844 = -5.359 inWC<br>Span = 20 x … |   |   |   |   |   |   |
| Junction box / terminals |   | JB-21 / 1 (+), 2 (-) |   |   | Series meter point |   | CP-2, TB3-2 (KD) |   |
| Shield terminal |   | CP-2, TB3-SH1 |   |   | PLC address |   | PLC-2  1:3/0 |   |
| Out of service: what drops out or changes |   | Boiler 2 burner trips: CR-201 drops, opens limit string wires 6-7, both fuel valves shut (E-601). No bypass. LIC-201 goes to manual and LV-201 holds position. Horn AH-2 sounds. LSLL-208 stays active. Restart needs manual reset at BMS-2 and full purge. |   |   |   |   |   |   |
| % output | Input | PLC display | Expected mA | Low limit mA | High limit mA | As found mA | As left mA | Pass / fail |
| 0 | -23.06 | -10 | 4 | 3.92 | 4.08 |   |   |   |
| 25 | -18.63 | -5 | 8 | 7.92 | 8.08 |   |   |   |
| 50 | -14.21 | 0 | 12 | 11.92 | 12.08 |   |   |   |
| 75 | -9.78 | 5 | 16 | 15.92 | 16.08 |   |   |   |
| 100 | -5.36 | 10 | 20 | 19.92 | 20.08 |   |   |   |
| 75 down | -9.78 | 5 | 16 | 15.92 | 16.08 |   |   |   |
| 50 down | -14.21 | 0 | 12 | 11.92 | 12.08 |   |   |   |
| 25 down | -18.63 | -5 | 8 | 7.92 | 8.08 |   |   |   |
| 0 down | -23.06 | -10 | 4 | 3.92 | 4.08 |   |   |   |
| Standards used (ID / due date) |   |   |   |   |   |   |   |   |
| Remarks |   |   |   |   |   |   |   |   |
| Calibrated by / date |   |   |   |   | Reviewed by / date |   |   |   |

**Sheet: LV-201**

| SANDY BAYOU FEEDS, INC.   Inverness, Mississippi |   |   |   |   |   | CF-07C  Rev 3 |   |   |
|---|---|---|---|---|---|---|---|---|
| CALIBRATION DATA SHEET   I/P AND CONTROL VALVE |   |   |   |   |   |   |   |   |
| I/P tag |   | LY-201 |   |   | Valve tag |   | LV-201 |   |
| Service |   | Boiler 2 feedwater valve |   |   | Cal class |   | A |   |
| I/P manufacturer / model |   | Fisher / 846 |   |   | Valve manufacturer / model |   | Fisher / 657 / ES, 1-1/2 in |   |
| I/P serial number |   | F001938226 |   |   | Valve serial number |   | F001938219 |   |
| P&amp;ID |   | PID-201 / 1 |   |   | Loop drawing / rev |   | L-201 / 1 |   |
| I/P input |   | 4-20 mA |   |   | I/P output |   | 3-15 psig, direct |   |
| Air supply |   | 20 psig |   |   | Valve travel |   | 3/4 in |   |
| Valve action |   | Air to close (3 psig open, 15 psig closed) |   |   | Fail position |   | Open (FO) |   |
| I/P tolerance |   | ± 1.0 % of output span (± 0.12 psig) |   |   | Valve tolerance |   | ± 3 % of travel (± 3 % open) |   |
| Junction box / terminals |   | JB-22 / 7 (+), 8 (-) |   |   | Series meter point |   | CP-2, TB5-1 (KD) |   |
| PLC address |   | PLC-2  1:5/0 (AO) |   |   | PLC output scaling |   | 0 % open = 20 mA, 100 % open = 4 mA |   |
| Out of service: what drops out or changes |   | LV-201 goes full open on loss of loop current or air and LIC-201 cannot throttle feedwater to Boiler 2. Shut its block valves and feed the drum on the hand bypass (L-201 note 3). Opening this loop does not trip the burner, and the limit string has no high drum level trip. If the drum falls to -8.0 … |   |   |   |   |   |   |
| Input mA | Expected psig | Low limit psig | High limit psig | As found psig | As left psig | Expected % open | As found % open | As left % open |
| 4 | 3 | 2.88 | 3.12 |   |   | 100 |   |   |
| 8 | 6 | 5.88 | 6.12 |   |   | 75 |   |   |
| 12 | 9 | 8.88 | 9.12 |   |   | 50 |   |   |
| 16 | 12 | 11.88 | 12.12 |   |   | 25 |   |   |
| 20 | 15 | 14.88 | 15.12 |   |   | 0 |   |   |
| 16 | 12 | 11.88 | 12.12 |   |   | 25 |   |   |
| 12 | 9 | 8.88 | 9.12 |   |   | 50 |   |   |
| 8 | 6 | 5.88 | 6.12 |   |   | 75 |   |   |
| 4 | 3 | 2.88 | 3.12 |   |   | 100 |   |   |
| Standards used (ID / due date) |   |   |   |   |   |   |   |   |
| Remarks |   |   |   |   |   |   |   |   |
| Calibrated by / date |   |   |   |   | Reviewed by / date |   |   |   |

**Sheet: FT-202**

| SANDY BAYOU FEEDS, INC.   Inverness, Mississippi |   |   |   |   |   | CF-07A  Rev 3 |   |   |
|---|---|---|---|---|---|---|---|---|
| CALIBRATION DATA SHEET   TRANSMITTER |   |   |   |   |   |   |   |   |
| Tag |   | FT-202 |   |   | Cal class |   | B |   |
| Service |   | Boiler 2 steam flow |   |   | Location |   | Pipe stand, header platform |   |
| Manufacturer |   | Rosemount |   |   | Model |   | 3051CD2 |   |
| Serial number |   | 2604419 |   |   | Sensor limits |   | -250 to +250 inWC |   |
| P&amp;ID |   | PID-201 / 1 |   |   | Loop drawing / rev |   | L-202 / 1 |   |
| Detail drawing / rev |   | I-502 / 1 |   |   | Elementary / rev |   | E-601 / 1 (horn AH-2) |   |
| Input applied |   | Differential pressure, HP minus LP |   |   | Input units |   | inWC |   |
| Calibrated range LRV |   | 0 |   |   | Calibrated range URV |   | 150 |   |
| Calibrated span |   | 150 |   |   | Display range |   | 0 to 25,000 lb/hr |   |
| Output |   | 4-20 mA, linear with DP, direct |   |   | Square root taken in |   | PLC-2 |   |
| Tolerance, % of span |   | ± 1.0 |   |   | Tolerance, mA |   | ± 0.16 |   |
| Range derivation |   | Transmitter stays in linear mode, 0 to 150 inWC (L-202).  Legs equal, head correction = 0 (I-502).<br>PLC display = 25,000 x square root of (DP / 150)<br>25 %:  DP 37.50,   25,000 x 0.5000 = 12,500 lb/hr<br>50 %:  DP 75.00,   25,000 x 0.7071 = 17,678, enter 17,680 lb/hr<br>75 %:  DP 112.50,  25,000 … |   |   |   |   |   |   |
| Junction box / terminals |   | JB-21 / 4 (+), 5 (-) |   |   | Series meter point |   | CP-2, TB3-4 (KD) |   |
| Shield terminal |   | CP-2, TB3-SH2 |   |   | PLC address |   | PLC-2  1:3/1 |   |
| Out of service: what drops out or changes |   | LIC-201 reverts from three-element to single-element control on LT-201 (L-202 note 2), so LV-201 is positioned from drum level only. FI-202 steam flow is lost and horn AH-2 sounds (E-601). No shutdown, Boiler 2 keeps running. |   |   |   |   |   |   |
| % output | Input | PLC display | Expected mA | Low limit mA | High limit mA | As found mA | As left mA | Pass / fail |
| 0 | 0 | 0 | 4 | 3.84 | 4.16 |   |   |   |
| 25 | 37.5 | 12500 | 8 | 7.84 | 8.16 |   |   |   |
| 50 | 75 | 17680 | 12 | 11.84 | 12.16 |   |   |   |
| 75 | 112.5 | 21650 | 16 | 15.84 | 16.16 |   |   |   |
| 100 | 150 | 25000 | 20 | 19.84 | 20.16 |   |   |   |
| 75 down | 112.5 | 21650 | 16 | 15.84 | 16.16 |   |   |   |
| 50 down | 75 | 17680 | 12 | 11.84 | 12.16 |   |   |   |
| 25 down | 37.5 | 12500 | 8 | 7.84 | 8.16 |   |   |   |
| 0 down | 0 | 0 | 4 | 3.84 | 4.16 |   |   |   |
| Standards used (ID / due date) |   |   |   |   |   |   |   |   |
| Remarks |   |   |   |   |   |   |   |   |
| Calibrated by / date |   |   |   |   | Reviewed by / date |   |   |   |

**Sheet: PT-203**

| SANDY BAYOU FEEDS, INC.   Inverness, Mississippi |   |   |   |   |   | CF-07A  Rev 3 |   |   |
|---|---|---|---|---|---|---|---|---|
| CALIBRATION DATA SHEET   TRANSMITTER |   |   |   |   |   |   |   |   |
| Tag |   | PT-203 |   |   | Cal class |   | A |   |
| Service |   | Boiler 2 steam header pressure |   |   | Location |   | Boiler 2 gauge board |   |
| Manufacturer |   | Rosemount |   |   | Model |   | 3051TG3 |   |
| Serial number |   | 2604425 |   |   | Sensor limits |   | -14.7 to 800 psig |   |
| P&amp;ID |   | PID-201 / 1 |   |   | Loop drawing / rev |   | L-203 / 1 |   |
| Detail drawing / rev |   | I-502 / 1 |   |   | Elementary / rev |   | E-601 / 1 (horn AH-2) |   |
| Input applied |   | Pressure at transmitter connection |   |   | Input units |   | psig |   |
| Calibrated range LRV |   | 6.24 |   |   | Calibrated range URV |   | 206.24 |   |
| Calibrated span |   | 200 |   |   | Display range |   | 0 to 200 psig at the header tap |   |
| Output |   | 4-20 mA, linear, direct |   |   | Square root taken in |   | N/A |   |
| Tolerance, % of span |   | ± 0.5 |   |   | Tolerance, mA |   | ± 0.08 |   |
| Range derivation |   | Water leg = tap EL 112'-9" - PT-203 EL 98'-3" = 14'-6" = 174 in, condensate SG 0.994 (I-502).<br>Head = 174 x 0.994 = 172.956 inWC.   172.956 / 27.73 = 6.237 psi, added at the transmitter.<br>LRV = 0 + 6.237 = 6.24 psig<br>URV = 200 + 6.237 = 206.24 psig<br>Correction is in the transmitter range, … |   |   |   |   |   |   |
| Junction box / terminals |   | JB-21 / 7 (+), 8 (-) |   |   | Series meter point |   | CP-2, TB3-6 (KD) |   |
| Shield terminal |   | CP-2, TB3-SH3 |   |   | PLC address |   | PLC-2  1:3/2 |   |
| Out of service: what drops out or changes |   | PIC-203 goes to manual and BMS-2 holds the Boiler 2 burner at low fire (L-203 note 2). Horn AH-2 sounds (E-601). No shutdown. PT-203 is not in the limit string, PSHH-206 stays active. |   |   |   |   |   |   |
| % output | Input | PLC display | Expected mA | Low limit mA | High limit mA | As found mA | As left mA | Pass / fail |
| 0 | 6.24 | 0 | 4 | 3.92 | 4.08 |   |   |   |
| 25 | 56.24 | 50 | 8 | 7.92 | 8.08 |   |   |   |
| 50 | 106.24 | 100 | 12 | 11.92 | 12.08 |   |   |   |
| 75 | 156.24 | 150 | 16 | 15.92 | 16.08 |   |   |   |
| 100 | 206.24 | 200 | 20 | 19.92 | 20.08 |   |   |   |
| 75 down | 156.24 | 150 | 16 | 15.92 | 16.08 |   |   |   |
| 50 down | 106.24 | 100 | 12 | 11.92 | 12.08 |   |   |   |
| 25 down | 56.24 | 50 | 8 | 7.92 | 8.08 |   |   |   |
| 0 down | 6.24 | 0 | 4 | 3.92 | 4.08 |   |   |   |
| Standards used (ID / due date) |   |   |   |   |   |   |   |   |
| Remarks |   |   |   |   |   |   |   |   |
| Calibrated by / date |   |   |   |   | Reviewed by / date |   |   |   |

**Sheet: TT-204**

| SANDY BAYOU FEEDS, INC.   Inverness, Mississippi |   |   |   |   |   | CF-07A  Rev 3 |   |   |
|---|---|---|---|---|---|---|---|---|
| CALIBRATION DATA SHEET   TRANSMITTER |   |   |   |   |   |   |   |   |
| Tag |   | TT-204 |   |   | Cal class |   | B |   |
| Service |   | Feedwater temperature |   |   | Location |   | 2"-FW-201 at economizer inlet |   |
| Manufacturer |   | Rosemount |   |   | Model |   | 644H |   |
| Serial number |   | 2598102 |   |   | Sensor limits |   | Pt100, -328 to 1562 °F |   |
| P&amp;ID |   | PID-201 / 1 |   |   | Loop drawing / rev |   | L-204 / 2 |   |
| Detail drawing / rev |   | None |   |   | Elementary / rev |   | E-601 / 1 (horn AH-2) |   |
| Input applied |   | Resistance, Pt100 alpha 0.00385, 3-wire, at sensor terminals |   |   | Input units |   | ohms |   |
| Calibrated range LRV |   | 114.68 (100 °F) |   |   | Calibrated range URV |   | 156.91 (300 °F) |   |
| Calibrated span |   | 42.23 (200 °F) |   |   | Display range |   | 100 to 300 °F |   |
| Output |   | 4-20 mA, linear with temperature, direct, burnout upscale |   |   | Square root taken in |   | N/A |   |
| Tolerance, % of span |   | ± 1.0 |   |   | Tolerance, mA |   | ± 0.16 |   |
| Range derivation |   | Range 100 to 300 °F (L-204 rev 2).  Ohms from CP-07 Attachment A.<br>100 °F = 114.68   150 °F = 125.37   200 °F = 135.97   250 °F = 146.49   300 °F = 156.91 ohms<br>LRV = 100 °F = 114.68 ohms.   URV = 300 °F = 156.91 ohms.<br>Output is linear with temperature.  Use the table values, not equal ohm … |   |   |   |   |   |   |
| Junction box / terminals |   | JB-22 / 1 (+), 2 (-) |   |   | Series meter point |   | CP-2, TB3-10 (KD) |   |
| Shield terminal |   | CP-2, TB3-SH5 |   |   | PLC address |   | PLC-2  1:3/4 |   |
| Out of service: what drops out or changes |   | No equipment stops. TI-204 feedwater temperature and its 200 °F low alarm are lost. Bad signal gives an HMI alarm and horn AH-2 sounds (L-204 note 2, E-601). No interlock, Boiler 2 keeps running. |   |   |   |   |   |   |
| % output | Input | PLC display | Expected mA | Low limit mA | High limit mA | As found mA | As left mA | Pass / fail |
| 0 | 114.68 | 100 | 4 | 3.84 | 4.16 |   |   |   |
| 25 | 125.37 | 150 | 8 | 7.84 | 8.16 |   |   |   |
| 50 | 135.97 | 200 | 12 | 11.84 | 12.16 |   |   |   |
| 75 | 146.49 | 250 | 16 | 15.84 | 16.16 |   |   |   |
| 100 | 156.91 | 300 | 20 | 19.84 | 20.16 |   |   |   |
| 75 down | 146.49 | 250 | 16 | 15.84 | 16.16 |   |   |   |
| 50 down | 135.97 | 200 | 12 | 11.84 | 12.16 |   |   |   |
| 25 down | 125.37 | 150 | 8 | 7.84 | 8.16 |   |   |   |
| 0 down | 114.68 | 100 | 4 | 3.84 | 4.16 |   |   |   |
| Standards used (ID / due date) |   |   |   |   |   |   |   |   |
| Remarks |   |   |   |   |   |   |   |   |
| Calibrated by / date |   |   |   |   | Reviewed by / date |   |   |   |

**Sheet: FT-205**

| SANDY BAYOU FEEDS, INC.   Inverness, Mississippi |   |   |   |   |   | CF-07A  Rev 3 |   |   |
|---|---|---|---|---|---|---|---|---|
| CALIBRATION DATA SHEET   TRANSMITTER |   |   |   |   |   |   |   |   |
| Tag |   | FT-205 |   |   | Cal class |   | B |   |
| Service |   | Boiler 2 feedwater flow |   |   | Location |   | Pipe stand at FE-205 |   |
| Manufacturer |   | Rosemount |   |   | Model |   | 3051CD2 |   |
| Serial number |   | 2604420 |   |   | Sensor limits |   | -250 to +250 inWC |   |
| P&amp;ID |   | PID-201 / 1 |   |   | Loop drawing / rev |   | L-205 / 1 |   |
| Detail drawing / rev |   | I-502 / 1 |   |   | Elementary / rev |   | E-601 / 1 (horn AH-2) |   |
| Input applied |   | Differential pressure, HP minus LP |   |   | Input units |   | inWC |   |
| Calibrated range LRV |   | 0 |   |   | Calibrated range URV |   | 200 |   |
| Calibrated span |   | 200 |   |   | Display range |   | 0 to 60 GPM |   |
| Output |   | 4-20 mA, square root of DP, direct |   |   | Square root taken in |   | Transmitter |   |
| Tolerance, % of span |   | ± 1.0 |   |   | Tolerance, mA |   | ± 0.16 |   |
| Range derivation |   | Transmitter range 0 to 200 inWC, square root output ON (L-205).  Legs equal, head correction = 0 (I-502).<br>DP = 200 x (output fraction) squared.   PLC-2 is linear, display = 60 x output fraction.<br>25 %:  200 x 0.0625 = 12.50 inWC,   60 x 0.25 = 15 GPM<br>50 %:  200 x 0.2500 = 50.00 inWC,   60 x … |   |   |   |   |   |   |
| Junction box / terminals |   | JB-22 / 4 (+), 5 (-) |   |   | Series meter point |   | CP-2, TB3-16 (KD) |   |
| Shield terminal |   | CP-2, TB3-SH8 |   |   | PLC address |   | PLC-2  1:3/7 |   |
| Out of service: what drops out or changes |   | LIC-201 reverts from three-element to single-element control on LT-201 (L-205 note 2), so LV-201 is positioned from drum level only. FI-205 feedwater flow is lost and horn AH-2 sounds (E-601). No shutdown, Boiler 2 keeps running. |   |   |   |   |   |   |
| % output | Input | PLC display | Expected mA | Low limit mA | High limit mA | As found mA | As left mA | Pass / fail |
| 0 | 0 | 0 | 4 | 3.84 | 4.16 |   |   |   |
| 25 | 12.5 | 15 | 8 | 7.84 | 8.16 |   |   |   |
| 50 | 50 | 30 | 12 | 11.84 | 12.16 |   |   |   |
| 75 | 112.5 | 45 | 16 | 15.84 | 16.16 |   |   |   |
| 100 | 200 | 60 | 20 | 19.84 | 20.16 |   |   |   |
| 75 down | 112.5 | 45 | 16 | 15.84 | 16.16 |   |   |   |
| 50 down | 50 | 30 | 12 | 11.84 | 12.16 |   |   |   |
| 25 down | 12.5 | 15 | 8 | 7.84 | 8.16 |   |   |   |
| 0 down | 0 | 0 | 4 | 3.84 | 4.16 |   |   |   |
| Standards used (ID / due date) |   |   |   |   |   |   |   |   |
| Remarks |   |   |   |   |   |   |   |   |
| Calibrated by / date |   |   |   |   | Reviewed by / date |   |   |   |

**Sheet: PSHH-206**

| SANDY BAYOU FEEDS, INC.   Inverness, Mississippi |   |   |   |   | CF-07B  Rev 3 |   |   |
|---|---|---|---|---|---|---|---|
| CALIBRATION DATA SHEET   SWITCH |   |   |   |   |   |   |   |
| Tag |   | PSHH-206 |   | Cal class |   | S |   |
| Service |   | High steam pressure cutout |   | Location |   | Steam drum nozzle N7 |   |
| Manufacturer |   | United Electric |   | Model |   | H100-190 |   |
| Serial number |   | UE-88213 |   | Sensor limits |   | 20 to 200 psig, adjustable |   |
| P&amp;ID |   | PID-201 / 1 |   | Loop drawing / rev |   | L-206 / 1 |   |
| Detail drawing / rev |   | None |   | Elementary / rev |   | E-601 / 1 |   |
| Set point |   | 140.00 psig |   | Trips on (rising / falling) |   | Rising |   |
| Contact at set point |   | NC, opens at set point |   | Reset type |   | Manual, at switch |   |
| Reset value |   | 130 psig or lower (limit, no added tolerance) |   | Tolerance |   | ± 2.0 % of set point (± 2.80 psig) |   |
| Set point low limit |   | 137.20 psig |   | Set point high limit |   | 142.80 psig |   |
| Junction box / terminals |   | JB-21 / 21, 22 |   | Panel / terminals |   | BMS-2, TB1-5 and TB1-6 |   |
| Wire numbers |   | 5 and 6 |   | Circuit voltage |   | 120 VAC |   |
| Set point basis |   | L-206: 140 psig rising. Switch is level with nozzle N7, no head correction (note 1). Limits: 2.0 % of 140 = 2.80, so 137.20 to 142.80 psig. High limit is below PSV-2 at 150 psig (note 3). Set point is inside the 20 to 200 psig adjustable range. |   |   |   |   |   |
| Out of service: what drops out or changes |   | Boiler 2 burner trips: PSHH-206 opens limit string wires 5-6, "LIMITS MADE" is lost and both fuel valves shut (E-601). Hardwired, no bypass and no selector. Does not pass through PLC-2. Restart needs manual reset at the switch, manual reset at BMS-2 and full purge. Pull BMS-2 fuse FU-1 before … |   |   |   |   |   |
| Trial | As found trip |   | As found reset | As left trip |   | As left reset | Pass / fail |
| 1 |   |   |   |   |   |   |   |
| 2 |   |   |   |   |   |   |   |
| 3 |   |   |   |   |   |   |   |
| Standards used (ID / due date) |   |   |   |   |   |   |   |
| Remarks |   |   |   |   |   |   |   |
| Calibrated by / date |   |   |   | Reviewed by / date |   |   |   |

**Sheet: PT-207**

| SANDY BAYOU FEEDS, INC.   Inverness, Mississippi |   |   |   |   |   | CF-07A  Rev 3 |   |   |
|---|---|---|---|---|---|---|---|---|
| CALIBRATION DATA SHEET   TRANSMITTER |   |   |   |   |   |   |   |   |
| Tag |   | PT-207 |   |   | Cal class |   | B |   |
| Service |   | Furnace pressure |   |   | Location |   | Boiler 2 rear wall |   |
| Manufacturer |   | Rosemount |   |   | Model |   | 3051CD1 |   |
| Serial number |   | 2604431 |   |   | Sensor limits |   | -25 to +25 inWC |   |
| P&amp;ID |   | PID-201 / 1 |   |   | Loop drawing / rev |   | L-207 / 1 |   |
| Detail drawing / rev |   | None |   |   | Elementary / rev |   | E-601 / 1 |   |
| Input applied |   | Differential pressure, HP minus LP. Negative = pump LP, vent HP |   |   | Input units |   | inWC |   |
| Calibrated range LRV |   | -2 |   |   | Calibrated range URV |   | 6 |   |
| Calibrated span |   | 8 |   |   | Display range |   | -2.0 to +6.0 inWC |   |
| Output |   | 4-20 mA, linear, direct |   |   | Square root taken in |   | N/A |   |
| Tolerance, % of span |   | ± 1.0 |   |   | Tolerance, mA |   | ± 0.16 |   |
| Range derivation |   | Low side vented to boiler house.  Dry leg, no head correction (L-207 note 2).  Head = 0.<br>LRV = -2 + 0 = -2.00 inWC<br>URV = +6 + 0 = +6.00 inWC<br>Span = 6 - (-2) = 8.00 inWC<br>Range is inside sensor limits -25 to +25 inWC. |   |   |   |   |   |   |
| Junction box / terminals |   | JB-21 / 10 (+), 11 (-) |   |   | Series meter point |   | CP-2, TB3-8 (KD) |   |
| Shield terminal |   | CP-2, TB3-SH4 |   |   | PLC address |   | PLC-2  1:3/3 |   |
| Out of service: what drops out or changes |   | Boiler 2 burner trips: CR-207 drops, opens limit string wires 7-8, both fuel valves shut (E-601). No bypass. Also trips on test input of +5.0 inWC or higher. Horn AH-2 sounds. Restart needs manual reset at BMS-2 and full purge. |   |   |   |   |   |   |
| % output | Input | PLC display | Expected mA | Low limit mA | High limit mA | As found mA | As left mA | Pass / fail |
| 0 | -2 | -2 | 4 | 3.84 | 4.16 |   |   |   |
| 25 | 0 | 0 | 8 | 7.84 | 8.16 |   |   |   |
| 50 | 2 | 2 | 12 | 11.84 | 12.16 |   |   |   |
| 75 | 4 | 4 | 16 | 15.84 | 16.16 |   |   |   |
| 100 | 6 | 6 | 20 | 19.84 | 20.16 |   |   |   |
| 75 down | 4 | 4 | 16 | 15.84 | 16.16 |   |   |   |
| 50 down | 2 | 2 | 12 | 11.84 | 12.16 |   |   |   |
| 25 down | 0 | 0 | 8 | 7.84 | 8.16 |   |   |   |
| 0 down | -2 | -2 | 4 | 3.84 | 4.16 |   |   |   |
| Standards used (ID / due date) |   |   |   |   |   |   |   |   |
| Remarks |   |   |   |   |   |   |   |   |
| Calibrated by / date |   |   |   |   | Reviewed by / date |   |   |   |

**Sheet: LT-301**

| SANDY BAYOU FEEDS, INC.   Inverness, Mississippi |   |   |   |   |   | CF-07A  Rev 3 |   |   |
|---|---|---|---|---|---|---|---|---|
| CALIBRATION DATA SHEET   TRANSMITTER |   |   |   |   |   |   |   |   |
| Tag |   | LT-301 |   |   | Cal class |   | B |   |
| Service |   | Poultry fat tank level |   |   | Location |   | T-301 north, on stand |   |
| Manufacturer |   | Rosemount |   |   | Model |   | 3051CD2 / 1199 one seal |   |
| Serial number |   | 2604440 |   |   | Sensor limits |   | -250 to +250 inWC |   |
| P&amp;ID |   | PID-301 / 1 |   |   | Loop drawing / rev |   | L-301 / 1 |   |
| Detail drawing / rev |   | I-503 / 1 |   |   | Elementary / rev |   | E-602 / 1 |   |
| Input applied |   | Differential pressure, HP minus LP. Negative = pump LP, vent HP |   |   | Input units |   | inWC |   |
| Calibrated range LRV |   | -28.25 |   |   | Calibrated range URV |   | 208.03 |   |
| Calibrated span |   | 236.28 |   |   | Display range |   | 0 to 22.0 ft above 0 % line |   |
| Output |   | 4-20 mA, linear, direct |   |   | Square root taken in |   | N/A |   |
| Tolerance, % of span |   | ± 1.0 |   |   | Tolerance, mA |   | ± 0.16 |   |
| Range derivation |   | Fat above N4 (EL 101'-6"): 0 % EL 102'-0" = 6 in.  100 % EL 124'-0" = 22'-6" = 270 in.  SG 0.895 (I-503).<br>Fill leg: LT-301 EL 104'-6" is 3'-0" = 36 in ABOVE N4, so it subtracts.  36 x 0.934 = 33.624 inWC.<br>LRV = (6 x 0.895) - 33.624 = 5.370 - 33.624 = -28.254 inWC<br>URV = (270 x 0.895) - … |   |   |   |   |   |   |
| Junction box / terminals |   | JB-31 / 1 (+), 2 (-) |   |   | Series meter point |   | CP-2, TB4-2 (KD) |   |
| Shield terminal |   | CP-2, TB4-SH1 |   |   | PLC address |   | PLC-2  1:4/0 |   |
| Out of service: what drops out or changes |   | Fat pump P-301 stops in AUTO: CR-301 drops and opens the starter circuit (E-602). In HAND P-301 still runs, with no low level protection (TSL-305 still in circuit). LI-301 and the 21.0 ft high alarm are lost. SV-303 does not close with P-301. |   |   |   |   |   |   |
| % output | Input | PLC display | Expected mA | Low limit mA | High limit mA | As found mA | As left mA | Pass / fail |
| 0 | -28.25 | 0 | 4 | 3.84 | 4.16 |   |   |   |
| 25 | 30.82 | 5.5 | 8 | 7.84 | 8.16 |   |   |   |
| 50 | 89.89 | 11 | 12 | 11.84 | 12.16 |   |   |   |
| 75 | 148.96 | 16.5 | 16 | 15.84 | 16.16 |   |   |   |
| 100 | 208.03 | 22 | 20 | 19.84 | 20.16 |   |   |   |
| 75 down | 148.96 | 16.5 | 16 | 15.84 | 16.16 |   |   |   |
| 50 down | 89.89 | 11 | 12 | 11.84 | 12.16 |   |   |   |
| 25 down | 30.82 | 5.5 | 8 | 7.84 | 8.16 |   |   |   |
| 0 down | -28.25 | 0 | 4 | 3.84 | 4.16 |   |   |   |
| Standards used (ID / due date) |   |   |   |   |   |   |   |   |
| Remarks |   |   |   |   |   |   |   |   |
| Calibrated by / date |   |   |   |   | Reviewed by / date |   |   |   |

**Sheet: LT-302**

| SANDY BAYOU FEEDS, INC.   Inverness, Mississippi |   |   |   |   |   | CF-07A  Rev 3 |   |   |
|---|---|---|---|---|---|---|---|---|
| CALIBRATION DATA SHEET   TRANSMITTER |   |   |   |   |   |   |   |   |
| Tag |   | LT-302 |   |   | Cal class |   | B |   |
| Service |   | Fish oil tank level |   |   | Location |   | T-302 east, on stand |   |
| Manufacturer |   | Rosemount |   |   | Model |   | 3051CD2 / 1199 two seals |   |
| Serial number |   | 2604441 |   |   | Sensor limits |   | -250 to +250 inWC |   |
| P&amp;ID |   | PID-301 / 1 |   |   | Loop drawing / rev |   | L-302 / 1 |   |
| Detail drawing / rev |   | I-504 / 1 |   |   | Elementary / rev |   | E-602 / 1 |   |
| Input applied |   | Differential pressure, HP minus LP. Negative = pump LP, vent HP |   |   | Input units |   | inWC |   |
| Calibrated range LRV |   | -106.59 |   |   | Calibrated range URV |   | -18.75 |   |
| Calibrated span |   | 87.84 |   |   | Display range |   | 0 to 8.00 ft above 0 % line |   |
| Output |   | 4-20 mA, linear, direct |   |   | Square root taken in |   | N/A |   |
| Tolerance, % of span |   | ± 1.0 |   |   | Tolerance, mA |   | ± 0.16 |   |
| Range derivation |   | Oil above N3 (EL 102'-0"): 0 % EL 102'-6" = 6 in.  100 % EL 110'-6" = 8'-6" = 102 in.  SG 0.915 (I-504).<br>HP fill: LT EL 106'-0" - N3 = 48 in, subtracts.   LP fill: N6 EL 112'-0" - LT = 72 in, adds to LP.<br>Fill head = (48 + 72) x 0.934 = 112.080 inWC.   N2 at 0.5 psig is on both sides and … |   |   |   |   |   |   |
| Junction box / terminals |   | JB-31 / 4 (+), 5 (-) |   |   | Series meter point |   | CP-2, TB4-4 (KD) |   |
| Shield terminal |   | CP-2, TB4-SH2 |   |   | PLC address |   | PLC-2  1:4/1 |   |
| Out of service: what drops out or changes |   | Fish oil pump P-302 stops in AUTO: CR-302 drops and opens the starter circuit (E-602). In HAND P-302 still runs, with no low level protection. LI-302 and the 7.50 ft high alarm are lost. P-301 is not affected. |   |   |   |   |   |   |
| % output | Input | PLC display | Expected mA | Low limit mA | High limit mA | As found mA | As left mA | Pass / fail |
| 0 | -106.59 | 0 | 4 | 3.84 | 4.16 |   |   |   |
| 25 | -84.63 | 2 | 8 | 7.84 | 8.16 |   |   |   |
| 50 | -62.67 | 4 | 12 | 11.84 | 12.16 |   |   |   |
| 75 | -40.71 | 6 | 16 | 15.84 | 16.16 |   |   |   |
| 100 | -18.75 | 8 | 20 | 19.84 | 20.16 |   |   |   |
| 75 down | -40.71 | 6 | 16 | 15.84 | 16.16 |   |   |   |
| 50 down | -62.67 | 4 | 12 | 11.84 | 12.16 |   |   |   |
| 25 down | -84.63 | 2 | 8 | 7.84 | 8.16 |   |   |   |
| 0 down | -106.59 | 0 | 4 | 3.84 | 4.16 |   |   |   |
| Standards used (ID / due date) |   |   |   |   |   |   |   |   |
| Remarks |   |   |   |   |   |   |   |   |
| Calibrated by / date |   |   |   |   | Reviewed by / date |   |   |   |

**Sheet: TT-303**

| SANDY BAYOU FEEDS, INC.   Inverness, Mississippi |   |   |   |   |   | CF-07A  Rev 3 |   |   |
|---|---|---|---|---|---|---|---|---|
| CALIBRATION DATA SHEET   TRANSMITTER |   |   |   |   |   |   |   |   |
| Tag |   | TT-303 |   |   | Cal class |   | B |   |
| Service |   | Fat supply temperature |   |   | Location |   | 2"-PF-301, HX-303 outlet |   |
| Manufacturer |   | Rosemount |   |   | Model |   | 644H |   |
| Serial number |   | 2598107 |   |   | Sensor limits |   | Type J, -292 to 2192 °F |   |
| P&amp;ID |   | PID-301 / 1 |   |   | Loop drawing / rev |   | L-303 / 1 |   |
| Detail drawing / rev |   | None |   |   | Elementary / rev |   | E-602 / 1 |   |
| Input applied |   | Type J mV, 32 °F reference, at sensor terminals, cold junction comp. on |   |   | Input units |   | mV |   |
| Calibrated range LRV |   | 0.507 (50 °F) |   |   | Calibrated range URV |   | 6.421 (250 °F) |   |
| Calibrated span |   | 5.914 (200 °F) |   |   | Display range |   | 50 to 250 °F |   |
| Output |   | 4-20 mA, linear with temperature, direct, burnout upscale |   |   | Square root taken in |   | N/A |   |
| Tolerance, % of span |   | ± 1.0 |   |   | Tolerance, mA |   | ± 0.16 |   |
| Range derivation |   | Range 50 to 250 °F (L-303).  mV from CP-07 Attachment B, 32 °F reference.<br>50 °F = 0.507   100 °F = 1.942   150 °F = 3.412   200 °F = 4.907   250 °F = 6.421 mV<br>LRV = 50 °F = 0.507 mV.   URV = 250 °F = 6.421 mV.<br>Output is linear with temperature.  Use the table values, not equal mV … |   |   |   |   |   |   |
| Junction box / terminals |   | JB-31 / 7 (+), 8 (-) |   |   | Series meter point |   | CP-2, TB4-6 (KD) |   |
| Shield terminal |   | CP-2, TB4-SH3 |   |   | PLC address |   | PLC-2  1:4/2 |   |
| Out of service: what drops out or changes |   | Heater steam valve SV-303 closes and steam to HX-303 stops: CR-303 drops (E-602). SV-303 has no selector, so no HAND position. Also closes at test points of 190 °F and above. P-301 keeps running, so fat reaches the coater without HX-303 heat. |   |   |   |   |   |   |
| % output | Input | PLC display | Expected mA | Low limit mA | High limit mA | As found mA | As left mA | Pass / fail |
| 0 | 0.507 | 50 | 4 | 3.84 | 4.16 |   |   |   |
| 25 | 1.942 | 100 | 8 | 7.84 | 8.16 |   |   |   |
| 50 | 3.412 | 150 | 12 | 11.84 | 12.16 |   |   |   |
| 75 | 4.907 | 200 | 16 | 15.84 | 16.16 |   |   |   |
| 100 | 6.421 | 250 | 20 | 19.84 | 20.16 |   |   |   |
| 75 down | 4.907 | 200 | 16 | 15.84 | 16.16 |   |   |   |
| 50 down | 3.412 | 150 | 12 | 11.84 | 12.16 |   |   |   |
| 25 down | 1.942 | 100 | 8 | 7.84 | 8.16 |   |   |   |
| 0 down | 0.507 | 50 | 4 | 3.84 | 4.16 |   |   |   |
| Standards used (ID / due date) |   |   |   |   |   |   |   |   |
| Remarks |   |   |   |   |   |   |   |   |
| Calibrated by / date |   |   |   |   | Reviewed by / date |   |   |   |

… (1 more sheets in the original file: TSL-305)
