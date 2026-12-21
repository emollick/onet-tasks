# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## E-901\_SUB9\_one-line\_RevB.pdf

[Open the file](inputs/E-901_SUB9_one-line_RevB.pdf) · PDF, 6 KB

```
UTILITY SERVICE, 12.47 kV, 3PH, 60 Hz
MAX 6,800 A 3PH (X/R 9.5), 5,400 A SLG
MIN 5,650 A 3PH (X/R 8.9), 4,600 A SLG
M
REVENUE METERING
52-M
1200 A, 25 kA
(3) 800:5
SEL-751
50/51, 50G/51G
SWGR-1   12.47 kV, 1200 A BUS, 25 kA
52-F1
200:5
SUB-1
1500 kVA
52-F2
200:5
SUB-2
1000 kVA
52-F3
300:5
SUB-3
2000 kVA
52-F4
100:5
CH-2
700 HP CHILLER
52-F5
200:5
SPARE
EXISTING, SEE E-101 FOR CONTINUATION
52-F6
1200 A, 25 kA
(3) 300:5
SEL-751
50/51, 50G/51G
3-1/C #4/0 Cu, 15 kV EPR 133%, MV-105
640 FT IN DUCT
T9
2000/2300 kVA, KNAN/KNAF, 65C
12.47 kV DELTA - 480Y/277 V
Z = 5.75 %, X/R 7.2
SOLIDLY GROUNDED
52-S9
3200 AF / 3000 AS, LSIG, 65 kA
SWBD-9   480Y/277 V, 3PH 4W, 3200 A BUS, 65 kA, UL 1558
52-9-1
1600 AF / 1600 AS
LSIG
5 SETS
3-500 kcmil Cu
145 FT
DRV-9
COATER 9 DRIVE LINEUP
480 V, 65 kA
LARGEST: 250 A CLASS J TD
52-9-2
800 AF / 800 AS
LSIG
2 SETS
3-500 kcmil Cu
110 FT
MCC-9A
COATER 9 MCC
480 V, 800 A, 42 kA
LARGEST: EF-901, 150 HP, 250 A TM
52-9-3
1200 AF / 1200 AS
LSIG
4 SETS
3-400 kcmil Cu
180 FT
IR-9
IR DRYER PANEL
480 V, 1200 A, 42 kA
LARGEST: 225 A TM
52-9-4
800 AF / 600 AS
LSIG
2 SETS
4-350 kcmil Cu
95 FT
DP-9
HVAC AND UTILITY PANEL
480Y/277 V, 600 A, 42 kA
LARGEST: 150 A TM
52-9-5
800 AF / 800 AS
LSIG
SPARE
NOTES
1. ALL SWBD-9 TRIP UNITS MICROLOGIC 6.0A. ZONE INTERLOCKING NOT WIRED.
2. SWGR-1 RELAY GROUND ELEMENTS ARE RESIDUAL FROM THE PHASE CTs.
3. SETTINGS PER HFT-EE-014. SEE SETTINGS SHEETS, NOT SHOWN HERE.
4. 12.47 kV SYSTEM IS GROUNDED AT THE UTILITY SUBSTATION.
5. AF = FRAME AMPS, AS = SENSOR AMPS (In), TM = THERMAL-MAGNETIC.
HENRY FORK TAPE COMPANY   HICKORY PLANT 2
SUB-9, COATER 9
ONE-LINE DIAGRAM
DWG
E-901
DRAWN  C. HAMILTON   2026-02-17
CHECKED  V. SORENSEN   2026-02-24
SCALE  NONE
REV  B
REV
DATE
DESCRIPTION
A
2026-02-24
ISSUED FOR CONSTRUCTION
B
2026-04-21
52-F6 RELAY ADDED, F6 LENGTH AS PULLED
```

## HFT-EE-014\_Settings\_and\_TCC\_RevD.docx

[Open the file](inputs/HFT-EE-014_Settings_and_TCC_RevD.docx) · Word document, 39 KB

| **Rev** | **Date**   | **By**      | **Change**                                                              |
|---------|------------|-------------|-------------------------------------------------------------------------|
| A       | 2012-03-05 | V. Sorensen | First issue                                                             |
| B       | 2016-09-19 | V. Sorensen | Electronic LV trip units added                                          |
| C       | 2019-06-03 | V. Sorensen | SEL-751 replaces CO relays at SWGR-1                                    |
| D       | 2023-02-14 | S. Hoffman  | Ground rules (4) split out. TCC sheet list (6) added. Approved M. Lucas |

#### 1. Scope

Unit substations fed from plant 12.47 kV switchgear, from the plant main relay down to the largest device on each 480 V feeder. The main relay settings at each plant are agreed with the utility and are not changed under this standard.

#### 2. Medium-voltage feeder relay, phase

- 51P pickup: at least 125 % of the transformer fan-cooled full load, and no more than 300 % of base full load.

- 51P stays below the transformer damage curve and above the 480 V main. For delta-wye units, shift the damage curve to 58 % for a secondary line-to-ground fault, and allow the extra 16 % primary current on a secondary line-to-line fault when checking against the 480 V main.

- 50P pickup: at least 175 % of the symmetrical primary current for a bolted fault on the 480 V bus, and above both inrush points. Inrush is plotted at 12 x base full load at 0.1 s and 25 x at 0.01 s. No intentional delay.

- 50P must pick up for a line-to-line fault at the transformer primary with minimum utility, with at least 1.5 to 1 margin.

#### 3. 480 V phase

- Long-time pickup: at least 125 % of design load and no more than conductor ampacity. For a transformer secondary main, at least 100 % of fan-cooled full load and no more than 125 % of base full load, rounded up to the next standard rating.

- Main: instantaneous OFF. The short-time band does the work.

- Feeders: instantaneous ON at 10 x In or higher, since MCCs and panels are braced for 3 cycles. We accept loss of selectivity with molded case breakers above that level.

- Below the feeder instantaneous, the feeder clears the top of the curve of its largest downstream device and rides through the largest motor start with the other load running.

- Short-time and ground I2t are OFF unless there is a reason.

- Spare breakers: every pickup and long-time delay dial at minimum, short-time and ground delay at 0.1, breaker racked out.

#### 4. Ground

- 12.47 kV: 51G pickup 10 to 30 % of CT primary. 50G needs at least 0.05 s delay to ride through false residual on energizing. 51G and 50G coordinate with the plant main 51G only.

- 480 V main: pickup no more than 1200 A, clearing in 1 s or less at 3000 A.

- 480 V feeders: pickup about half the sensor rating, no lower than the rating of the largest downstream device. Trips on ground faults ahead of a downstream device that has no ground function are accepted.

#### 5. Coordination margins

| **Upstream**  | **Downstream**      | **Minimum margin**                                                                                                                                                         |
|---------------|---------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Relay         | Relay and breaker   | 0.30 s from total clearing (relay time + breaker time) when the downstream element is instantaneous or definite time. 0.30 s curve to curve when both are time-overcurrent |
| Relay         | 480 V breaker       | 0.25 s from maximum clearing to relay curve                                                                                                                                |
| 480 V breaker | 480 V breaker       | Clear space between bands. Bands that touch do not count                                                                                                                   |
| 480 V breaker | Molded case or fuse | Downstream maximum clearing stays below upstream minimum                                                                                                                   |

Where several settings meet all of the above, use the faster one. It lowers incident energy at the gear.

#### 6. TCC sheets

One PDF, 11 x 17, one sheet per page:

| **Sheet** | **Contents**                                                                                                                                   | **Current scale** |
|-----------|------------------------------------------------------------------------------------------------------------------------------------------------|-------------------|
| TCC-1     | Phase, 12.47 kV to 480 V: plant main relay, feeder relay, transformer damage and inrush, feeder cable damage, 480 V main, largest 480 V feeder | A at 12.47 kV     |
| TCC-2     | Phase, 480 V: main, each feeder in service, largest downstream devices, largest motor start. Split over two pages if it gets crowded           | A at 480 V        |
| TCC-3     | Ground, 12.47 kV: plant main and feeder relay                                                                                                  | A at 12.47 kV     |
| TCC-4     | Ground, 480 V: main and feeders                                                                                                                | A at 480 V        |

- Log-log, 0.01 to 1000 s. LV trip units and molded case as bands, relays as single lines.

- End each curve at the maximum fault current that device sees. Mark the fault currents.

- Label each curve with device tag and settings. Include a small one-line of the devices on that sheet.

- Title block: plant, substation, sheet number, date, prepared by, revision.

#### 7. Records

Settings go on form EE-014 (F1 relay, F2 trip units, F3 sign-off). The relay technician loads from the signed form only.

## SUB9\_device\_data.xlsx

[Open the file](inputs/SUB9_device_data.xlsx) · Excel workbook, 9 KB

**Sheet: 480V breakers**

| SUB-9 480 V breakers and feeders |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| SWBD-9, 480Y/277 V, 3200 A bus, 65 kA. UL 1558 construction. All trip units Micrologic 6.0A (LSIG). ZSI is not wired on this lineup. |   |   |   |   |   |   |   |
| Breaker | Serves | Frame / sensor In (A) | Design load (A) | Feeder | Conductor ampacity, 75C (A) | Largest downstream device | Remarks |
| 52-S9 | T9 secondary main | 3200 / 3000 | - | Close-coupled bus | 3200 | - | - |
| 52-9-1 | DRV-9 drive lineup, coater 9 | 1600 / 1600 | 1180 | 5 sets 500 kcmil Cu, 145 ft | 1900 | Class J time-delay fuse, 250 A (150 HP unwind drive) | AC drives with 5% line reactors, precharge on DC link |
| 52-9-2 | MCC-9A | 800 / 800 | 540 | 2 sets 500 kcmil Cu, 110 ft | 760 | 250 A TM breaker, magnetic dial set at 2000 A (EF-901) | See motor below |
| 52-9-3 | IR-9 infrared dryer panel | 1200 / 1200 | 860 | 4 sets 400 kcmil Cu, 180 ft | 1340 | 225 A TM breaker, magnetic dial set at 1800 A | Resistive. SCR zones, phase-angle fired |
| 52-9-4 | DP-9 HVAC and utility panel | 800 / 600 | 370 | 2 sets 350 kcmil Cu, 95 ft | 620 | 150 A TM breaker, magnetic dial set at 1500 A | Two 60-ton RTUs, air dryer, lighting xfmr |
| 52-9-5 | Spare | 800 / 800 | - | none | - | - | Cell equipped, no cable landed |
| Design loads are feeder maximums and do not coincide. Diversified demand on T9 is 1,700 kVA (2,045 A). |   |   |   |   |   |   |   |
| Breakers 52-S9 and 52-9-1 through 52-9-5 all carry a 65 kA short-time rating, 30 cycles. |   |   |   |   |   |   |   |
| Largest motor on MCC-9A |   |   |   |   |   |   |   |
| Tag | Motor | FLC (A) | LRA (A) | Accel time (s) | Starter |   |   |
| EF-901 | 150 HP dryer exhaust fan, 460 V, 1785 rpm | 180 | 1085 | 6 | Full voltage, size 5 |   |   |

**Sheet: T9 and 12.47kV**

| Transformer T9 and 12.47 kV feeder F6 |   |   |
|---|---|---|
| Equipment | Item | Data |
| Transformer T9 | Serial | 26-04417 |
|   | Rating | 2000 kVA KNAN / 2300 kVA KNAF, 65 C rise, FR3 fluid |
|   | Voltage | 12,470 V delta - 480Y/277 V, solidly grounded |
|   | Nameplate impedance | 5.75 % at 2000 kVA |
|   | X/R | 7.2 |
|   | Taps | +/- 2 x 2.5 %, shipped on 12,470 |
|   | Full load, primary | 92.6 A at 2000 kVA, 106.5 A at 2300 kVA |
|   | Full load, secondary | 2,406 A at 2000 kVA, 2,767 A at 2300 kVA |
| Feeder F6 cable | Conductor | 3-1/C #4/0 Cu, 15 kV EPR 133 %, tape shield, MV-105 |
|   | Length | 640 ft, in duct |
| Breaker 52-F6 | Type | 15 kV vacuum, 1200 A, 25 kA, 5-cycle clearing (0.083 s) |
|   | Relay | SEL-751, 5 A phase inputs. IN input not connected |
|   | Phase CTs | 300:5, C100, one per phase. Ground is residual (calculated IG) |
|   | Space | Was equipped spare, relay added April 2026 |

**Sheet: SWGR-1 relays as left**

| SWGR-1 SEL-751 settings as left |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pulled from the relays by K. Roberts 2026-04-14. Pickups in secondary amps. All breakers 5-cycle. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Breaker | Serves | CT | 51P1P | 51P1C | 51P1TD | 50P1P | 50P1D (s) | 51G1P | 51G1C | 51G1TD | 50G1P | 50G1D (s) | Set date | Remarks |
| 52-M | SWGR-1 main | 800:5 | 3.75 | U3 | 4 | OFF | - | 1 | U1 | 3 | OFF | - | 2019-06-11 | Agreed with the utility (PFP ref HK-1207-19). Do not change. |
| 52-F1 | SUB-1, 1500 kVA, Z 5.75 % | 200:5 | 4.5 | U3 | 2.6 | 45 | 0 | 0.75 | U3 | 1 | 5 | 0.1 | 2019-06-12 |   |
| 52-F2 | SUB-2, 1000 kVA, Z 5.75 % | 200:5 | 3 | U2 | 2.1 | 32 | 0 | 0.75 | U3 | 1 | 5 | 0.1 | 2019-06-12 | U2 kept to match old CO-8 |
| 52-F3 | SUB-3, 2000 kVA, Z 5.75 % | 300:5 | 4 | U3 | 3.2 | 40 | 0 | 0.6 | U3 | 1 | 5 | 0.1 | 2021-11-03 | Retrimmed with sub main change |
| 52-F4 | Chiller CH-2, 12.47 kV, 700 HP | 100:5 | 1.9 | U3 | 4.5 | 18 | 0 | 0.5 | U3 | 0.5 | 3 | 0.1 | 2020-03-19 | 49 element also on |
| 52-F5 | Spare (was SUB-5, removed 2022) | 200:5 | 3 | U3 | 2 | 30 | 0 | 0.75 | U3 | 1 | 5 | 0.1 | 2014-08-20 | Racked out, settings never cleared |
| 52-F6 | T9 / SUB-9 | 300:5 |   |   |   |   |   |   |   |   |   |   |   | New |

## SUB9\_settings\_sheet\_BLANK.xlsx

[Open the file](inputs/SUB9_settings_sheet_BLANK.xlsx) · Excel workbook, 8 KB

**Sheet: 52-F6 SEL-751**

| Relay settings, 52-F6 |   |   |   |   |   |
|---|---|---|---|---|---|
| Henry Fork Tape Company, Hickory Plant 2, SWGR-1. Form EE-014-F1. Yellow cells get filled in. |   |   |   |   |   |
| Setting | Description | Range | Value | Primary amps | Basis |
| CTR | Phase CT ratio (300:5 = 60) | 1 - 5000 | 60 |   |   |
| 51P1P | Phase TOC pickup | 0.50 - 16.00 A sec |   |   |   |
| 51P1C | Phase TOC curve | U1 - U5 |   |   |   |
| 51P1TD | Phase TOC time dial | 0.50 - 15.00 |   |   |   |
| 51P1RS | Phase TOC EM reset | Y, N | N |   |   |
| 50P1P | Phase instantaneous pickup | 0.50 - 100.00 A sec, OFF |   |   |   |
| 50P1D | Phase instantaneous delay | 0.00 - 5.00 s |   |   |   |
| 51G1P | Residual TOC pickup | 0.50 - 16.00 A sec |   |   |   |
| 51G1C | Residual TOC curve | U1 - U5 |   |   |   |
| 51G1TD | Residual TOC time dial | 0.50 - 15.00 |   |   |   |
| 51G1RS | Residual TOC EM reset | Y, N | N |   |   |
| 50G1P | Residual instantaneous pickup | 0.50 - 100.00 A sec, OFF |   |   |   |
| 50G1D | Residual instantaneous delay | 0.00 - 5.00 s |   |   |   |
| Trip equation, breaker failure, metering and comms come from the SWGR-1 feeder template in QuickSet and are not on this form. |   |   |   |   |   |

**Sheet: SWBD-9 trip units**

| Trip unit settings, SWBD-9 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Form EE-014-F2. Micrologic 6.0A dials. Amp columns fill in by themselves. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Breaker | Serves | In (A) | Ir (x In) | Ir (A) | tr (s) | Isd (x Ir) | Isd (A) | tsd (s) | tsd I2t | Ii (x In) | Ii (A) | Ig dial (A-J) | Ig (A) | tg (s) | tg I2t |
| 52-S9 | T9 secondary main | 3000 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 52-9-1 | DRV-9 | 1600 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 52-9-2 | MCC-9A | 800 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 52-9-3 | IR-9 | 1200 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 52-9-4 | DP-9 | 600 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 52-9-5 | Spare | 800 |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Sign-off**

| Sign-off |   |   |   |
|---|---|---|---|
| Form EE-014-F3 |   |   |   |
| Step | Name | Date | Notes |
| Prepared |   |   |   |
| Reviewed | B. Flores |   |   |
| Loaded and tested, 52-F6 | K. Roberts |   |   |
| Dials set and injected, SWBD-9 | K. Roberts |   |   |

## SUB9\_short\_circuit\_export.csv

[Open the file](inputs/SUB9_short_circuit_export.csv) · CSV table, 1 KB

| CASE | BUS | DESCRIPTION | KV\_LL | I3PH\_SYM\_A | XR\_3PH | ILL\_SYM\_A | ISLG\_SYM\_A | XR\_SLG | FROM\_T9\_3PH\_A | T9\_PRI\_LINE\_A | MOTOR\_CONTRIB\_A | EQUIP\_KA |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MAX-UTIL | SWGR-1 | 12.47 kV switchgear bus | 12.47 | 6800 | 9.5 | 5889 | 5400 | 7.5 |   |   |   | 25 |
| MAX-UTIL | T9-PRI | T9 primary terminals | 12.47 | 6605 | 7.0 | 5720 | 5184 | 5.2 |   |   |   |   |
| MAX-UTIL | SWBD-9 | 480 V switchboard SUB-9 | 0.48 | 37912 | 7.1 | 32833 | 39382 | 7.1 | 33636 | 1295 | 4277 | 65 |
| MAX-UTIL | DRV-9 | Coater 9 drive lineup | 0.48 | 32378 | 4.6 | 28040 | 30605 | 3.9 | 29216 | 1125 | 3162 | 65 |
| MAX-UTIL | MCC-9A | Coater 9 MCC | 0.48 | 29749 | 4.0 | 25763 | 26001 | 3.2 | 26067 | 1003 | 3682 | 42 |
| MAX-UTIL | IR-9 | IR dryer panel | 0.48 | 29551 | 3.5 | 25592 | 26621 | 2.8 | 26911 | 1036 | 2640 | 42 |
| MAX-UTIL | DP-9 | HVAC / utility panel | 0.48 | 29638 | 3.4 | 25668 | 26200 | 2.7 | 26446 | 1018 | 3193 | 42 |
| MIN-UTIL | SWGR-1 | 12.47 kV switchgear bus | 12.47 | 5650 | 8.9 | 4893 | 4600 | 7.1 |   |   |   | 25 |
| MIN-UTIL | T9-PRI | T9 primary terminals | 12.47 | 5514 | 7.0 | 4775 | 4441 | 5.3 |   |   |   |   |
| MIN-UTIL | SWBD-9 | 480 V switchboard SUB-9 | 0.48 | 32380 | 7.2 | 28042 | 35215 | 7.2 | 32380 | 1246 | 0 | 65 |
| MIN-UTIL | DRV-9 | Coater 9 drive lineup | 0.48 | 28265 | 4.8 | 24478 | 28043 | 4.1 | 28265 | 1088 | 0 | 65 |
| MIN-UTIL | MCC-9A | Coater 9 MCC | 0.48 | 25311 | 3.9 | 21920 | 23591 | 3.2 | 25311 | 974 | 0 | 42 |
| MIN-UTIL | IR-9 | IR dryer panel | 0.48 | 26107 | 3.7 | 22609 | 24686 | 3.0 | 26107 | 1005 | 0 | 42 |
| MIN-UTIL | DP-9 | HVAC / utility panel | 0.48 | 25670 | 3.5 | 22231 | 24024 | 2.7 | 25670 | 988 | 0 | 42 |

## TCC\_library\_export.xlsx

[Open the file](inputs/TCC_library_export.xlsx) · Excel workbook, 10 KB

**Sheet: SEL-751**

| SEL-751 time-overcurrent curves |   |   |   |   |
|---|---|---|---|---|
| t = TD x (A + B / (M^p - 1)), M = multiple of pickup. Time is constant above M = 30. |   |   |   |   |
| Curve | Name | A | B | p |
| U1 | Moderately inverse | 0.0226 | 0.0104 | 0.02 |
| U2 | Inverse | 0.18 | 5.95 | 2 |
| U3 | Very inverse | 0.0963 | 3.88 | 2 |
| U4 | Extremely inverse | 0.0352 | 5.67 | 2 |
| U5 | Short-time inverse | 0.0026 | 0.0034 | 0.02 |
| Element | Range | Step |   |   |
| 51P1P, 51G1P (5 A CT) | 0.50 - 16.00 A sec | 0.01 |   |   |
| 51P1TD, 51G1TD | 0.50 - 15.00 | 0.01 |   |   |
| 50P1P, 50G1P (5 A CT) | 0.50 - 100.00 A sec | 0.01 |   |   |
| 50P1D, 50G1D | 0.00 - 5.00 s | 0.01 |   |   |
| Instantaneous operate time | 1.5 cycles (0.025 s) max | - |   |   |

**Sheet: Micrologic 6.0A**

| Micrologic 6.0A trip unit, 800 - 3200 A frames |   |   |
|---|---|---|
| Band edges are min = earliest trip, max = total clearing including breaker. |   |   |
| Function | Dial positions | Tolerance / band |
| Long-time pickup Ir | 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.98, 1.0  x In | Picks up between 1.05 and 1.20 x Ir |
| Long-time delay tr (at 6 x Ir) | 0.5, 1, 2, 4, 8, 12, 16, 20, 24 s | I2t const. Max = tr x (6 Ir / I)^2, min = 0.80 x max |
| Short-time pickup Isd | 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10  x Ir | +/- 10 % |
| Short-time delay tsd | 0, 0.1, 0.2, 0.3, 0.4 s, I2t ON or OFF | See delay bands |
| Instantaneous Ii | 2, 3, 4, 6, 8, 10, 12, 15  x In, or OFF | +/- 10 %. Min 0.020 s, max clear 0.050 s |
| Ground fault Ig, In 600 - 1200 A | A 0.2, B 0.3, C 0.4, D 0.5, E 0.6, F 0.7, G 0.8, H 0.9, J 1.0  x In | +/- 10 % |
| Ground fault Ig, In 1600 A and up | A 500, B 640, C 720, D 800, E 880, F 960, G 1040, H 1120, J 1200 A | +/- 10 % |
| Ground fault delay tg | 0, 0.1, 0.2, 0.3, 0.4 s, I2t ON or OFF | See delay bands |
| tsd / tg setting (I2t OFF) | Min trip (s) | Max clear (s) |
| 0 | 0.02 | 0.08 |
| 0.1 | 0.08 | 0.14 |
| 0.2 | 0.14 | 0.2 |
| 0.3 | 0.23 | 0.32 |
| 0.4 | 0.35 | 0.5 |
| I2t ON: below 10 x Ir (short-time) the band is multiplied by (10 Ir / I)^2. At and above 10 x Ir it is the same as OFF. |   |   |

**Sheet: TM breakers 150-250A**

| Thermal-magnetic molded case, 250 A frame (150, 225, 250 A trips) |   |   |
|---|---|---|
| Thermal band, 40 C ambient |   |   |
| Multiple of trip rating | Min trip (s) | Max clear (s) |
| 1.25 | 600 | - |
| 1.35 | 330 | 2400 |
| 1.5 | 160 | 900 |
| 2 | 60 | 260 |
| 3 | 20 | 85 |
| 4 | 10.5 | 45 |
| 5 | 6.5 | 28 |
| 6 | 4.4 | 19.5 |
| 8 | 2.5 | 11 |
| 10 | 1.6 | 7.2 |
| 12 | 1.1 | 5 |
| Magnetic: pickup +/- 20 % of dial amps. Trips in 0.008 s min, clears in 0.025 s max. Must hold at 1.25 x, so no max clear there. |   |   |

**Sheet: Class J TD 250A**

| Class J time-delay fuse, 600 V, 250 A, 200 kA |   |   |
|---|---|---|
| Current (A) | Min melt (s) | Total clear (s) |
| 350 | 950 | 2200 |
| 400 | 480 | 900 |
| 500 | 180 | 300 |
| 750 | 45 | 70 |
| 1000 | 20 | 30 |
| 1250 | 11 | 16 |
| 1500 | 4.2 | 7 |
| 1750 | 1.3 | 2.4 |
| 2000 | 0.5 | 0.9 |
| 2500 | 0.12 | 0.22 |
| 3000 | 0.045 | 0.08 |
| 3500 | 0.022 | 0.038 |
| 4000 | 0.013 | 0.023 |
| 5000 | 0.007 | 0.013 |

**Sheet: Damage curves**

| Damage curves |   |
|---|---|
| Transformer: C57.109 Category II, frequent fault, as multiples of base full load. Plotted for balanced three-phase current, no delta-wye shift applied. |   |
| T9 multiple of 92.6 A | Time (s) |
| 2 | 1800 |
| 3 | 300 |
| 5 | 50 |
| 8 | 19.53 |
| 10 | 12.5 |
| 12.17 | 8.43 |
| 12.17 | 4.08 |
| 14.5 | 2.88 |
| 17.39 | 2 |
| #4/0 Cu EPR, 105 C initial, 250 C final (ICEA P-32-382) |   |
| Current (A) | Time (s) |
| 5000 | 8.226 |
| 7000 | 4.197 |
| 10000 | 2.056 |
| 15000 | 0.914 |
| 20000 | 0.514 |
| 30000 | 0.228 |
| 45000 | 0.102 |
| (I / 211,600)^2 x t = 0.0297 x log10((250 + 234) / (105 + 234)) |   |
