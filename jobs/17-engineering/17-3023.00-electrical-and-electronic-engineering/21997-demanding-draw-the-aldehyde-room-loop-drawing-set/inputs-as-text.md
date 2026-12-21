# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CN-114\_control\_narrative\_r1.docx

[Open the file](inputs/CN-114_control_narrative_r1.docx) · Word document, 38 KB

#### CN-114 Control narrative, Room 114 aldehyde storage and dilution

Project P-2618 Revision 1 October 16, 2026 Prepared by Frances Morrison, Process Engineering

##### 1. What the room does

TK-114 is a 1,150 gallon jacketed stainless vessel, 120 in on the straight side. It stored 190 proof ethanol until this spring. Under MOC-26-031 it now holds neat acetaldehyde (99.5 %), bought in returnable portable tanks and unloaded through XV-1405. P-114 transfers from TK-114 to R-116, where the aldehyde is diluted into ethanol to make the 10 % stock that Compounding uses for the green apple, citrus and dairy lines.

Acetaldehyde boils at about 69 degF at atmospheric pressure. We hold it at 38 degF under a nitrogen pad. Lose cooling and the tank pressure climbs; lose the pad and we pull air. Every device tagged 14xx is inside Room 114 except where the index says otherwise.

##### 2. Loops

**1401 Level.** LT-1401 gives TK-114 level to the PLC. LAH and LAL on the HMI. LI-1401 repeats it at the unloading station because the driver and our operator both have to read the level at the hose before they open up. SOP-UL-07 requires it, and the fire department asked for it in the 2025 walkthrough, so it stays.

**1402 Pad pressure.** PIC-1402 holds 8 psig on TK-114 by throttling nitrogen through PV-1402. Nitrogen only adds pressure. Relief and venting are mechanical and outside this narrative. On loss of air, signal or power the nitrogen shuts.

**1403 Temperature.** TIC-1403 throttles -5 degF glycol to the TK-114 jacket through TV-1403. On loss of air, signal or power the jacket must go to full glycol flow. Too cold is a nuisance. Too warm is an emergency.

**1404 Transfer flow.** FIC-1404 controls transfer to R-116 on FV-1404. FQIC-1404 totalizes mass and closes FV-1404 at the batch target. On loss of air, signal or power the transfer stops.

**1405 High-high level and unloading valve.** LSHH-1405 is independent of LT-1401. XV-1405 opens when XY-1405 is energized and springs closed when it is not. ZSO-1405 and ZSC-1405 report position; the PLC alarms if neither or both are made for more than 8 seconds.

**1406 Low-low level.** LSLL-1406 protects P-114. It is a sealless mag drive pump and will not survive running dry.

**1407 R-116 temperature.** TT-1407 is indication and a high alarm. Nothing acts on it. Dilution is slightly exothermic and the batch sheet has the operator watch it.

**1408 R-116 pressure.** PT-1408 is indication and a high alarm. The rupture disc is the protection.

**1409 Room gas.** AT-1409 alarms at 20 % LEL and trips at 40 % LEL. A detector fault (signal under 3.6 mA) is treated as a trip.

##### 3. Interlocks

| No. | Cause                                                  | Effect                                    | Reset                        |
|-----|--------------------------------------------------------|-------------------------------------------|------------------------------|
| I-1 | LSHH-1405 high-high level, or any fault in its circuit | De-energize XY-1405, XV-1405 closes       | Operator, after level clears |
| I-2 | LSLL-1406 low-low level, or any fault in its circuit   | Open P-114 permit, pump stops             | Operator                     |
| I-3 | AT-1409 at 40 % LEL or detector fault                  | De-energize XY-1405 and open P-114 permit | Supervisor key               |

A broken wire, a shorted pair or a dead isolator on 1405 or 1406 has to look like a trip to the PLC. All interlock logic is in the PLC-4 program. The operator interface is the Control Room HMI.

##### 4. References

PID-114 rev C; instrument index P-2618 rev 3; MOC-26-031; E-0410 area classification; SOP-UL-07.

## E-0410\_area\_classification\_r2.pdf

[Open the file](inputs/E-0410_area_classification_r2.pdf) · PDF, 24 KB

```
THROOP & CERMAK FLAVORS, INC.  CHICAGO, IL
AREA CLASSIFICATION  ROOMS 108, 110, 112, 114
E-0410
REV 2
2011-05-09
AG
ROOM 114
SOLVENT STORAGE
ROOM 112
COMPOUNDING
COR. 110
ROOM 108
ELECTRICAL
TK-114
R-116
CLASS I, DIVISION 1
ENTIRE ROOM, FLOOR TO ROOF DECK
CLASS I, DIVISION 2
ENTIRE ROOM
UNCLASS.
UNCLASSIFIED
UNLOADING DOOR
BASIS
ROOM
MATERIAL
FLASH POINT
CLASS / DIV
GROUP
114
ETHANOL, 190 PROOF
62 DEGF
I / 1
D
114
ETHYL ACETATE
24 DEGF
I / 1
D
112
ETHANOL, OPEN TANKS
62 DEGF
I / 2
D
NOTES
1. VENTILATION 1 CFM/SQ FT, NOT INTERLOCKED.
2. SEALS AT EVERY BOUNDARY CROSSING.
3. CLASSIFICATION HOLDS FOR THE MATERIALS LISTED.
REV 1  2009-03-20  ROOM 114 REBUILT        REV 2  2011-05-09  ETHYL ACETATE ADDED
```

## E-0872\_LIC-14\_loop\_2009.pdf

[Open the file](inputs/E-0872_LIC-14_loop_2009.pdf) · PDF, 27 KB

```
THROOP & CERMAK FLAVORS, INC.  CHICAGO, IL
LOOP DIAGRAM  LIC-14  ETHANOL TANK TK-114 LEVEL
E-0872
REV 1
2009-08-14
RPK
FIELD, ROOM 114
JB-114A
PANEL CP-2, REAR
PANEL CP-2, FRONT
TK-114
190 PROOF
ETHANOL
LT
14
HALVIK GR-30
0-120 IN
+
-
1
2
RED
BLACK
C-114A PR 1
SHIELD
NZ-2893R
BARRIER
3
4
1
2
IS GND
24 VDC + FROM PS-2
100 OHM, 0.1 %
LIC
14
CONTROLLER, 0.4-2.0 V INPUT
INDICATE AND ALARM ONLY
NOTES
1. CLASS I DIV 1 GROUP D, ROOM 114. CP-2 IN UNCLASSIFIED AREA.
2. BARRIER NZ-2893R: VOC 28 V, ISC 93 MA, CA 0.66 UF, LA 24 MH (GROUP D).
3. LT-14: VMAX 30 V, IMAX 150 MA, CI 0.012 UF, LI 0.05 MH.   CABLE: 60 PF/FT X 700 FT = 0.042 UF.  OK.
4. IS WIRING BLUE TAGGED.
REV 0  2009-06-02  AS BUILT           REV 1  2009-08-14  BARRIER MODEL CORRECTED
STAMPED: CP-2 OUT OF SERVICE 2026-10-26
```

## P-2618\_RIO-4\_IO\_and\_BC-114\_rack\_r2.xlsx

[Open the file](inputs/P-2618_RIO-4_IO_and_BC-114_rack_r2.xlsx) · Excel workbook, 9 KB

**Sheet: IO list**

| P-2618  RIO-4 I/O list |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Rev 2   2026-10-30   D. Howell / Controls Engineering |   |   |   |   |   |   |   |   |   |
| Slot | Module | Ch | Tag | Signal | Ch. mode | Engineering scaling | BC-114 position | Cable / pair BC-114 to RIO-4 | Remarks |
| 1 | KX-AI8H | 0 | LT-1401 | AI 4-20 mA | 2W | 0-100 % | 1 | C-4001 pr 1 |   |
| 1 | KX-AI8H | 1 | PT-1402 | AI 4-20 mA | 4W | 0-30 psig | 2 | C-4001 pr 2 |   |
| 1 | KX-AI8H | 2 | TT-1403 | AI 4-20 mA | 4W | -20 to 100 degF | 3 | C-4001 pr 3 |   |
| 1 | KX-AI8H | 3 | TT-1407 | AI 4-20 mA | 4W | 0-200 degF | 4 | C-4001 pr 4 |   |
| 1 | KX-AI8H | 4 | PT-1408 | AI 4-20 mA | 4W | 0-50 psig | 5 | C-4001 pr 5 |   |
| 1 | KX-AI8H | 5 | FT-1404 | AI 4-20 mA | 2W | 0-60 lb/min | none (TB-X 1/2) | C-4001 pr 6 |   |
| 1 | KX-AI8H | 6 | AT-1409 | AI 4-20 mA | 4W | 0-100 % LEL | - | C-114B direct | 3-wire detector |
| 1 | KX-AI8H | 7 | spare | AI 4-20 mA |   |   |   |   |   |
| 2 | KX-AO4 | 0 | PV-1402 | AO 4-20 mA |   | 4-20 mA = 0-100 % open | 6 | C-4002 pr 1 |   |
| 2 | KX-AO4 | 1 | TV-1403 | AO 4-20 mA |   | 4-20 mA = 0-100 % open | 7 | C-4002 pr 2 |   |
| 2 | KX-AO4 | 2 | FV-1404 | AO 4-20 mA |   | 4-20 mA = 0-100 % open | 8 | C-4002 pr 3 |   |
| 2 | KX-AO4 | 3 | spare | AO 4-20 mA |   |   |   |   |   |
| 3 | KX-DI16 | 0 | LSHH-1405 | DI 24 VDC |   | 1 = normal, 0 = trip | 9 ch 1 | C-4003 pr 1 |   |
| 3 | KX-DI16 | 1 | LSLL-1406 | DI 24 VDC |   | 1 = normal, 0 = trip | 9 ch 2 | C-4003 pr 2 |   |
| 3 | KX-DI16 | 2 | ZSO-1405 | DI 24 VDC |   | 1 = valve open | 10 ch 1 | C-4003 pr 3 |   |
| 3 | KX-DI16 | 3 | ZSC-1405 | DI 24 VDC |   | 1 = valve closed | 10 ch 2 | C-4003 pr 4 |   |
| 3 | KX-DI16 | 4-15 | spare |   |   |   |   |   |   |
| 4 | KX-DO8R | 0 | XY-1405 | DO relay |   | 1 = energize, XV-1405 open | - | C-114B direct | 24 VDC from FU-44 |
| 4 | KX-DO8R | 1 | P-114 permit | DO relay |   | 1 = permit to run | - | C-4006 | Dry contact into MCC-2 bucket 4C, TB 5/6, 120 VAC control circuit |
| 4 | KX-DO8R | 2-7 | spare |   |   |   |   |   |   |
| 1. Slot and channel assignments frozen 10/30. Program is downloaded and tested against them. |   |   |   |   |   |   |   |   |   |
| 2. Ch. mode is a software setting per channel (see KX-AI8H data). It can be changed at download. |   |   |   |   |   |   |   |   |   |
| 3. RIO-4 is in Electrical Room 108, unclassified. |   |   |   |   |   |   |   |   |   |

**Sheet: BC-114 rack**

| BC-114 isolator and barrier rack |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Corridor 110, unclassified. 10 positions, 10 used. Rail supply 24 VDC from RIO-4 FU-41 via C-4005 to TB-P 1(+) / 2(-). |   |   |   |   |   |   |
| Position | Device | Ident | Function | Assigned to | 24 VDC supply | Remarks |
| 1 | NZ-2893R | ZB-01 | 2-ch zener barrier, 28 V + return | LT-1401 | none | From CP-2 stock, see R. Gray |
| 2 | NT-410 | NT-02 | Transmitter supply isolator | PT-1402 | rail |   |
| 3 | NT-410 | NT-03 | Transmitter supply isolator | TT-1403 | rail |   |
| 4 | NT-410 | NT-04 | Transmitter supply isolator | TT-1407 | rail |   |
| 5 | NT-410 | NT-05 | Transmitter supply isolator | PT-1408 | rail |   |
| 6 | NA-420 | NA-06 | Output isolator | PV-1402 | rail |   |
| 7 | NA-420 | NA-07 | Output isolator | TV-1403 | rail |   |
| 8 | NA-420 | NA-08 | Output isolator | FV-1404 | rail |   |
| 9 | NS-222 | NS-09 | 2-ch NAMUR switch isolator | LSHH-1405 / LSLL-1406 | rail | Switches as shipped |
| 10 | NS-222 | NS-10 | 2-ch NAMUR switch isolator | ZSO-1405 / ZSC-1405 | rail | Switches as shipped |
| IG bar: insulated copper bar in BC-114, 1/4-20 studs, #6 AWG to building ground grid at column C4. Measured 0.4 ohm 10/28. |   |   |   |   |   |   |
| Chassis ground stud is separate from the IG bar. |   |   |   |   |   |   |
| TB-X is a 4-point terminal block on the safe side for circuits that pass through without a barrier. |   |   |   |   |   |   |

**Sheet: RIO-4 power**

| RIO-4 24 VDC distribution |   |   |   |   |
|---|---|---|---|---|
| PS-4: 120 VAC in from UPS-1 ckt 6, 24 VDC 20 A out, set at 24.0 V. 0 V bus bonded to ground at PS-4. |   |   |   |   |
| Fuse | Rating | Feeds | Terminal + | Return |
| FU-41 | 3 A | BC-114 rail | TB4-1 | TB4-11 |
| FU-42 | 2 A | KX-AI8H module and channel supply (L+) | TB4-2 | TB4-12 |
| FU-43 | 1 A | KX-DI16 contact wetting (+) | TB4-3 | TB4-13 to module COM |
| FU-44 | 2 A | XY-1405, through DO ch 0 | TB4-4 | TB4-14 |
| FU-45 | 1 A | AT-1409 supply | TB4-5 | TB4-15 |
| FU-46 | 2 A | spare | TB4-6 | TB4-16 |

## P-2618\_cable\_schedule\_r2.xlsx

[Open the file](inputs/P-2618_cable_schedule_r2.xlsx) · Excel workbook, 8 KB

**Sheet: Cables**

| P-2618  Cable schedule |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Rev 2   2026-10-23   T. Hayes / Controls Engineering |   |   |   |   |   |   |   |   |   |   |   |
| Cable | From | To | Type | Length ft | Conductor ohm/1000 ft | Cap. pF/ft | Ind. uH/ft | Colours | New / exist. | Landing at destination | Remarks |
| C-1401A | LT-1401 | LI-1401 | 1 pr 18 AWG shld | 60 | 6.5 | 42 | 0.18 | BK+ / WH- | New | LI-1401 |   |
| C-1401B | LI-1401 | JB-114A | 1 pr 18 AWG shld | 35 | 6.5 | 42 | 0.18 | BK+ / WH- | New | TB1-1 / 2 / 3 |   |
| C-1402A | PT-1402 | JB-114A | 1 pr 18 AWG shld | 55 | 6.5 | 42 | 0.18 | BK+ / WH- | New | TB1-4 / 5 / 6 |   |
| C-1403A | TT-1403 | JB-114A | 1 pr 18 AWG shld | 40 | 6.5 | 42 | 0.18 | BK+ / WH- | New | TB1-7 / 8 / 9 |   |
| C-1407A | TT-1407 | JB-114A | 1 pr 18 AWG shld | 45 | 6.5 | 42 | 0.18 | BK+ / WH- | New | TB1-10 / 11 / 12 |   |
| C-1408A | PT-1408 | JB-114A | 1 pr 18 AWG shld | 60 | 6.5 | 42 | 0.18 | BK+ / WH- | New | TB1-13 / 14 / 15 |   |
| C-1402B | PV-1402 | JB-114A | 1 pr 18 AWG shld | 70 | 6.5 | 42 | 0.18 | BK+ / WH- | New | TB1-16 / 17 / 18 |   |
| C-1403B | TV-1403 | JB-114A | 1 pr 18 AWG shld | 85 | 6.5 | 42 | 0.18 | BK+ / WH- | New | TB1-19 / 20 / 21 |   |
| C-1404B | FV-1404 | JB-114A | 1 pr 18 AWG shld | 65 | 6.5 | 42 | 0.18 | BK+ / WH- | New | TB1-22 / 23 / 24 |   |
| C-1405A | LSHH-1405 | JB-114A | 1 pr 18 AWG shld | 45 | 6.5 | 42 | 0.18 | BK+ / WH- | New | TB1-25 / 26 / 27 |   |
| C-1406A | LSLL-1406 | JB-114A | 1 pr 18 AWG shld | 50 | 6.5 | 42 | 0.18 | BK+ / WH- | New | TB1-28 / 29 / 30 |   |
| C-1405B | ZSO-1405 | JB-114A | 1 pr 18 AWG shld | 75 | 6.5 | 42 | 0.18 | BK+ / WH- | New | TB1-31 / 32 / 33 |   |
| C-1405D | ZSC-1405 | JB-114A | 1 pr 18 AWG shld | 75 | 6.5 | 42 | 0.18 | BK+ / WH- | New | TB1-34 / 35 / 36 |   |
| C-1404S | FT-1404 signal | JB-114A | 1 pr 18 AWG shld | 50 | 6.5 | 42 | 0.18 | BK+ / WH- | Exist. | TB1-37 / 38 / 39 | Continues on C-114A pr 13 |
| C-1404P | LP-4 ckt 14 | FT-1404 power | 3/C 14 AWG | 190 | 2.6 |   |   | BK L / WH N / GN G | Exist. | FT-1404 L / N / G | 120 VAC, own conduit. Disconnect DS-1404 in corridor 110 |
| C-1405C | XY-1405 | JB-114B | 1 pr 16 AWG | 75 | 4.1 |   |   | RD+ / BK- | Exist. | TB2-1 / 2 | Conduit, seal at JB |
| C-1409A | AT-1409 | JB-114B | 3/C 18 AWG shld | 30 | 6.5 |   |   | RD +24 / BK 0V / WH SIG | New | TB2-4 / 5 / 6, shield 7 | Conduit, seal at JB |
| C-114A | JB-114A TB1 | BC-114 | 16 pr 18 AWG, indiv. shld + overall | 640 | 6.5 |   |   | Numbered pairs, BK+ / WH- | Exist. (2009) | Pair n from TB1 (3n-2) + / (3n-1) - / (3n) shld. Lands on the isolator for that tag | Maker not known, jacket print gone. 14-16 spare |
| C-114B | JB-114B TB2 | RIO-4 | 6 pr 18 AWG, indiv. shld + overall | 750 | 6.5 |   |   | Numbered pairs, BK+ / WH- | Exist. (2015) | Pr 1: TB2-1/2, shld 3. Pr 2: TB2-4/5. Pr 3: TB2-6 on BK, WH spare, shld 7 | Pr 4, 5, 6 spare, coiled in both ends |
| C-4001 | BC-114 | RIO-4 slot 1 | 8 pr 20 AWG, indiv. shld | 110 | 10.2 | 30 | 0.17 | Numbered pairs, BK+ / WH- | New | KX-AI8H | Pr n from BC-114 position n; pr 6 from TB-X 1/2; 7-8 spare |
| C-4002 | BC-114 | RIO-4 slot 2 | 4 pr 20 AWG, indiv. shld | 110 | 10.2 | 30 | 0.17 | Numbered pairs, BK+ / WH- | New | KX-AO4 | Pr 1-3 to positions 6-8; 4 spare |
| C-4003 | BC-114 | RIO-4 slot 3 | 8 pr 20 AWG, overall shld | 110 | 10.2 | 30 | 0.17 | Numbered pairs, BK / WH | New | KX-DI16 | Pr 1-2 position 9, pr 3-4 position 10; 5-8 spare. BK = +24, WH = return to DI |
| C-4005 | RIO-4 TB4-1 / 11 | BC-114 TB-P 1 / 2 | 2/C 14 AWG | 110 | 2.6 |   |   | RD+ / BK- | New | TB-P 1 / 2 | BC-114 rail supply |
| C-4006 | RIO-4 slot 4 | MCC-2 bucket 4C | 2/C 14 AWG | 240 | 2.6 |   |   | RD / RD | New | TB 5 / 6 | 120 VAC control, foreign voltage in RIO-4 |
| C-114A and C-114B parameters: no data on file. |   |   |   |   |   |   |   |   |   |   |   |

## P-2618\_instrument\_index\_r3.xlsx

[Open the file](inputs/P-2618_instrument_index_r3.xlsx) · Excel workbook, 9 KB

**Sheet: Index**

| P-2618  Room 114 controls migration - Instrument index |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rev 3   2026-10-21   F. Morrison / Process    Throop &amp; Cermak Flavors, Inc. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Loop | Service | Location | Device | Mfr / model | New / exist. | Signal | Calibrated range | Field terminals | Fail position | Area class. | Protection | P&amp;ID | Remarks |
| LT-1401 | 1401 | TK-114 level | Rm 114, TK-114 top nozzle N3 | Guided wave radar transmitter | Halvik GR-30 | Exist. (was LT-14) | 4-20 mA + HART, 2-wire | 0-120 in = 0-100 % | + / - | - | Cl I Div 1 Gr D | IS | PID-114 | Kept from old system, retagged |
| LI-1401 | 1401 | TK-114 level at unloading station | Rm 114, unloading station, west door | Loop-powered indicator | Orrin LPI-2 | New | 4-20 mA series | 0-100 % | + / - / S | - | Cl I Div 1 Gr D | IS | PID-114 | In series with LT-1401 |
| PT-1402 | 1402 | TK-114 pad pressure | Rm 114, TK-114 top | Pressure transmitter | Keldrum KP-50 | New | 4-20 mA + HART, 2-wire | 0-30 psig | + / - | - | Cl I Div 1 Gr D | IS | PID-114 |   |
| PV-1402 | 1402 | Nitrogen pad valve | Rm 114, N2 header | 3/4 in globe valve w/ positioner | Keldrum DV-8 positioner | New | 4-20 mA | 0-100 % | 11+ / 12- | FC | Cl I Div 1 Gr D | IS | PID-114 | I.A. 60 psig |
| TE-1403 | 1403 | TK-114 temperature | Rm 114, TK-114 thermowell TW-3 | Thermocouple type T | Tavner W6-T-G | Exist. | mV | -20 to 100 degF | + / - | - | Cl I Div 1 Gr D | Simple app. | PID-114 | Tip welded to sheath |
| TT-1403 | 1403 | TK-114 temperature | Rm 114, head of TE-1403 | Head-mount transmitter | Tavner TH-2N | Exist. | 4-20 mA, 2-wire | -20 to 100 degF | 1+ / 2- | - | Cl I Div 1 Gr D | IS | PID-114 |   |
| TV-1403 | 1403 | Glycol to TK-114 jacket | Rm 114, glycol supply | 1-1/2 in ball valve w/ positioner | Keldrum DV-8 positioner | Exist. valve, new positioner | 4-20 mA | 0-100 % | 11+ / 12- | FC | Cl I Div 1 Gr D | IS | PID-114 | I.A. 60 psig |
| FT-1404 | 1404 | Transfer to R-116, mass flow | Rm 114, P-114 discharge | Coriolis flowmeter, 4-wire | Merrow CF-200 | Exist. | 4-20 mA | 0-60 lb/min | 1 / 2 sig; L / N / G pwr | - | Cl I Div 1 Gr D | XP, Gr B,C,D | PID-114 | 120 VAC from LP-4 ckt 14 |
| FV-1404 | 1404 | Transfer to R-116, batch flow | Rm 114, P-114 discharge | 1 in globe valve w/ positioner | Keldrum DV-8 positioner | New | 4-20 mA | 0-100 % | 11+ / 12- | FC | Cl I Div 1 Gr D | IS | PID-114 | I.A. 60 psig |
| LSHH-1405 | 1405 | TK-114 high-high level | Rm 114, TK-114 nozzle N5 | Vibrating fork, NAMUR | Halvik VF-20N | New | NAMUR | Trip at 108 in | + / - | - | Cl I Div 1 Gr D | IS | PID-114 |   |
| XV-1405 | 1405 | Unloading valve to TK-114 | Rm 114, unloading line | 2 in ball valve, spring return | - | Exist. | Pneumatic | - | - | FC | Cl I Div 1 Gr D | - | PID-114 |   |
| XY-1405 | 1405 | Solenoid for XV-1405 | Rm 114, on XV-1405 | 3-way solenoid, 24 VDC, 9 W | Stanwell 8320 | Exist. | 24 VDC | - | 1 / 2 | Vents on loss of power | See remarks | XP | PID-114 | Nameplate per walkdown |
| ZSO-1405 | 1405 | XV-1405 open | Rm 114, on XV-1405 | Inductive prox., NAMUR | Orrin PN-8 | New | NAMUR | Target at sensor = open | BN+ / BU- | - | Cl I Div 1 Gr D | IS | PID-114 |   |
| ZSC-1405 | 1405 | XV-1405 closed | Rm 114, on XV-1405 | Inductive prox., NAMUR | Orrin PN-8 | New | NAMUR | Target at sensor = closed | BN+ / BU- | - | Cl I Div 1 Gr D | IS | PID-114 |   |
| LSLL-1406 | 1406 | TK-114 low-low level (P-114 dry run) | Rm 114, TK-114 nozzle N7 | Vibrating fork, NAMUR | Halvik VF-20N | New | NAMUR | Trip at 8 in | + / - | - | Cl I Div 1 Gr D | IS | PID-114 |   |
| TE-1407 | 1407 | R-116 temperature | Rm 114, R-116 thermowell TW-1 | Pt100 RTD, 3-wire | Tavner W6-P | New | ohm | 0-200 degF | 3 / 4 / 5 | - | Cl I Div 1 Gr D | Simple app. | PID-114 | Element insulated from sheath |
| TT-1407 | 1407 | R-116 temperature | Rm 114, head of TE-1407 | Head-mount transmitter | Tavner TH-5I | New | 4-20 mA + HART, 2-wire | 0-200 degF | 1+ / 2- | - | Cl I Div 1 Gr D | IS | PID-114 | Indication and alarm |
| PT-1408 | 1408 | R-116 pressure | Rm 114, R-116 top | Pressure transmitter | Merrow 7700 | Exist. (was PT-22) | 4-20 mA, 2-wire | 0-50 psig | + / - | - | Cl I Div 1 Gr D | IS | PID-114 | Indication and alarm |
| AT-1409 | 1409 | Room 114 combustible gas | Rm 114, north wall, 18 in AFF | Gas detector, 3-wire | Safeline Orbis GD-4 | New | 4-20 mA source | 0-100 % LEL | 1 +24 / 2 0V / 3 SIG | - | Cl I Div 1 Gr D | XP, Gr B,C,D | PID-114 | 24 VDC, 0.25 A |

**Sheet: Setpoints**

| P-2618  Alarm and control setpoints |   |   |
|---|---|---|
| Rev 3   2026-10-21 |   |   |
| Loop | Setpoints | Function |
| 1401 | LAH 85 %, LAL 15 % | Indicate, alarm |
| 1402 | SP 8 psig; PAH 18, PAL 4 psig | PIC-1402 controls PV-1402 |
| 1403 | SP 38 degF; TAH 48 degF | TIC-1403 controls TV-1403 |
| 1404 | SP by batch, normal 40 lb/min; FQI-1404 totalizes lb | FIC-1404 controls FV-1404; batch total in FQIC-1404 |
| 1405 | LSHH at 108 in | Interlock I-1 |
| 1406 | LSLL at 8 in | Interlock I-2 |
| 1407 | TAH 120 degF | Indicate, alarm |
| 1408 | PAH 25 psig | Indicate, alarm |
| 1409 | AAH 20 % LEL; AAHH 40 % LEL | Interlock I-3 |

## P-2618\_vendor\_data\_extracts.pdf

[Open the file](inputs/P-2618_vendor_data_extracts.pdf) · PDF, 21 KB

```
--- page 1 of 9 ---
P-2618 vendor data extracts   compiled 2026-11-05   Throop & Cermak Flavors, Inc. Controls Engineering
1
NORVANE NZ-2893R Zener barrier, two channel
Data sheet NZ-28 / 11, page 3. Transmitter supply barrier, 28 V channel plus diode return
NZ-2893R
Hazardous
Safe
Ch 1, to field +
3
Ch 2, from field -
4
Ch 1, supply +
1
Ch 2, signal return
2
Mounting feet to IS ground
Ratings
Item
Value
Ch 1 series resistance, end to end
300 ohm nominal, 327 ohm maximum
Ch 2 series resistance, end to end
36 ohm maximum plus 0.9 V diode drop
Maximum working voltage, ch 1 to ground
25.5 V at 10 uA leakage
Maximum safe area voltage Um
250 V
Fuse
50 mA, not replaceable
Isolation between field and safe circuits
None. Both circuits are referenced to the mounting feet
Ambient
-20 to 60 degC
Entity parameters, hazardous side, Class I Div 1
Voc
Isc
Po
28.0 V
93 mA
0.65 W
Groups
Ca uF
La mH
A, B
0.083
3.0
C, E
0.25
12.0
D, F, G
0.66
24.0
Values are for both channels taken together with the field loop between terminals 3 and 4.
cFMus, associated apparatus. Control drawing NZ-CD-28.

--- page 2 of 9 ---
P-2618 vendor data extracts   compiled 2026-11-05   Throop & Cermak Flavors, Inc. Controls Engineering
2
NORVANE NT-410 Transmitter supply isolator
Data sheet NT-4 / 06, page 2. One channel, 1:1, HART transparent
NT-410
Hazardous
Safe
Field + (supply to transmitter)
1
Field -
2
4-20 mA out + (source)
7
4-20 mA out -
8
24 VDC +
11
24 VDC -
12
Ratings
Item
Value
Field supply voltage at terminals 1 and 2
16.0 V minimum at 20 mA; 15.5 V minimum at 22.5 mA
Output
4-20 mA active, source only. Load 0 to 700 ohm
Isolation
Field / output / supply, 1500 V test
Line fault
Output follows field current below 3.6 and above 21 mA
Supply
20 to 30 VDC, 70 mA. Power rail or terminals 11 and 12
Um
250 V
Entity parameters, hazardous side, Class I Div 1
Voc
Isc
Po
26.2 V
90 mA
0.59 W
Groups
Ca uF
La mH
A, B
0.110
3.2
C, E
0.33
12.8
D, F, G
0.88
25.6
No intrinsic safety ground is needed. cFMus, associated apparatus. Control drawing NT-CD-04.

--- page 3 of 9 ---
P-2618 vendor data extracts   compiled 2026-11-05   Throop & Cermak Flavors, Inc. Controls Engineering
3
NORVANE NA-420 Output isolator
Data sheet NA-4 / 03, page 2. One channel, for I/P converters and positioners
NA-420
Hazardous
Safe
Field +
1
Field -
2
4-20 mA in +
7
4-20 mA in -
8
24 VDC +
11
24 VDC -
12
Ratings
Item
Value
Input
4-20 mA, 100 ohm
Field drive
14.0 V minimum at 20 mA
Open field circuit
Input goes high impedance, seen by the card as an open loop
Supply
20 to 30 VDC, 60 mA. Power rail or terminals 11 and 12
Um
250 V
Entity parameters, hazardous side, Class I Div 1
Voc
Isc
Po
25.2 V
92 mA
0.58 W
Groups
Ca uF
La mH
A, B
0.107
3.1
C, E
0.32
12.4
D, F, G
0.85
24.8
cFMus, associated apparatus. Control drawing NA-CD-04.

--- page 4 of 9 ---
P-2618 vendor data extracts   compiled 2026-11-05   Throop & Cermak Flavors, Inc. Controls Engineering
4
NORVANE NS-222 NAMUR switch isolator, two channel
Data sheet NS-2 / 09, pages 2 and 3. Relay outputs
NS-222
Hazardous
Safe
Ch 1 field +
1
Ch 1 field -
3
Ch 2 field +
4
Ch 2 field -
6
Ch 1 relay common
7
Ch 1 relay NO
8
Ch 2 relay common
9
Ch 2 relay NO
10
24 VDC +
11
24 VDC -
12
Input
EN 60947-5-6 (NAMUR). Input current 2.1 mA and over is HIGH, 1.2 mA and under is LOW. Below 0.1 mA is wire
break; above 6 mA is short circuit.
Front DIP switches
Switch
Position I
Position II
Factory
S1, channel 1 action
Relay energized when input is HIGH
Relay energized when input is LOW
I
S2, channel 2 action
Relay energized when input is HIGH
Relay energized when input is LOW
I
S3, line fault detection, both
channels
On. Either line fault drops the relay of
that channel whatever S1 / S2
Off. Wire break reads as LOW, short
circuit reads as HIGH
II
Entity parameters, hazardous side, Class I Div 1
Voc
Isc
Po
10.5 V
13 mA
0.034 W
Groups
Ca uF
La mH
A, B
2.4
200
C, E
7.2
800
D, F, G
19.2
1000
Supply 20 to 30 VDC, 50 mA. Um 250 V. cFMus. Control drawing NS-CD-02.

--- page 5 of 9 ---
P-2618 vendor data extracts   compiled 2026-11-05   Throop & Cermak Flavors, Inc. Controls Engineering
5
KERNEX KX-AI8H Analog input module
KX I/O hardware manual, section 4. 8 channels, HART
Channel n (n = 0 to 7)
Field
L+  24 V channel supply out
3n+1
IN+
3n+2
IN-
3n+3
Channel mode (software, per channel)
Mode
Use
Connection
2W
Module powers the loop
Loop from L+ to IN+. IN- is tied to module 0 V internally; leave the
terminal open
4W
Current comes from outside the module
Source + to IN+, source - to IN-. L+ is disconnected; leave the terminal
open
Ratings
Item
Value
Input resistance
250 ohm, both modes
L+
Module supply voltage less 0 V, current limited at 30 mA per channel
4W common mode
+/- 10 V from IN- to module 0 V. A source whose supply shares the 0 V bus needs IN- tied to
that bus
Signal
0 to 25 mA. Under 3.6 mA = underrange fault, over 21.0 mA = overrange fault
Damage level
Two supplies in series on one input can exceed the 30 mA input limit
Shields: one end only, on the clamp rail below the module unless the circuit is already grounded elsewhere.

--- page 6 of 9 ---
P-2618 vendor data extracts   compiled 2026-11-05   Throop & Cermak Flavors, Inc. Controls Engineering
6
KERNEX KX-AO4, KX-DI16, KX-DO8R
KX I/O hardware manual, sections 6, 8 and 9
KX-AO4, 4 channels, 4-20 mA source
Terminal
Use
2n+1
Channel n OUT+
2n+2
Channel n OUT-
Load 0 to 600 ohm. On CPU stop or module fault the output goes to 0 mA (default).
KX-DI16, 16 channels, 24 VDC, sinking
Terminal
Use
n+1
Channel n input
17
COM, to 0 V
ON above 15 V, 6 mA typical. Contact is wetted from an external fused +24 V.
KX-DO8R, 8 relay outputs
Terminal
Use
2n+1
Channel n common
2n+2
Channel n normally open contact
2 A at 30 VDC or 125 VAC. Contacts open on CPU stop or module fault. Fit a suppression diode across DC coils, at the
coil or at the output terminals. Keep 120 VAC circuits on their own wireway.

--- page 7 of 9 ---
P-2618 vendor data extracts   compiled 2026-11-05   Throop & Cermak Flavors, Inc. Controls Engineering
7
Field instruments 1: level
Extracts from makers' manuals and control drawings
HALVIK GR-30 guided wave radar transmitter
GR-30
Loop +
+
Loop -
-
Item
Value
Supply at terminals
12.0 V minimum at any current from 3.6 to 22 mA, 36 V maximum
Alarm current
22.0 mA high (factory)
Approval
cFMus IS Class I Div 1 Groups A, B, C, D, T4
Entity
Vmax 30 V, Imax 150 mA, Pi 1.0 W, Ci 0.012 uF, Li 0.05 mH
ORRIN LPI-2 loop-powered indicator
LPI-2
Loop in
+
Loop out
-
Spare tie point, not connected internally
S
Item
Value
Voltage drop
2.2 V maximum at 22 mA, backlight off
Approval
cFMus IS Class I Div 1 Groups A, B, C, D, T4
Entity
Vmax 30 V, Imax 120 mA, Pi 0.9 W, Ci 0.004 uF, Li 0.02 mH
HALVIK VF-20N vibrating fork switch, NAMUR
DIP
Fork free
Fork covered
MAX
2.2 to 2.5 mA
0.6 to 1.0 mA
MIN
0.6 to 1.0 mA
2.2 to 2.5 mA
Item
Value
Terminals
+ and -
Approval
cFMus IS Class I Div 1 Groups A, B, C, D, T4
Entity
Vmax 16 V, Imax 25 mA, Pi 0.064 W, Ci 0.030 uF, Li 0.10 mH

--- page 8 of 9 ---
P-2618 vendor data extracts   compiled 2026-11-05   Throop & Cermak Flavors, Inc. Controls Engineering
8
Field instruments 2: pressure and temperature
Extracts from makers' manuals and control drawings
KELDRUM KP-50 pressure transmitter
Item
Value
Terminals
+ and -
Supply at terminals
10.5 V minimum, 42 V maximum
Alarm current
21.75 mA high or 3.6 mA low, jumper. Ships high
Approval
cFMus IS Class I Div 1 Groups A, B, C, D, T4
Entity
Vmax 30 V, Imax 200 mA, Pi 0.9 W, Ci 0.012 uF, Li 0.01 mH
MERROW 7700 pressure transmitter (series A, 2006 to 2013)
Item
Value
Terminals
+ and -
Supply at terminals
8.5 V minimum, 40 V maximum
Alarm current
22.0 mA high
Circuit
Sensor isolated from case. RFI filter across the terminals
Approval
FM IS Class I Div 1 Groups C, D, T4
Entity
Vmax 30 V, Imax 165 mA, Pi 0.8 W, Ci 0.24 uF, Li 0.05 mH
TAVNER TH-2N and TH-5I head-mount transmitters
Item
TH-2N
TH-5I
Input
T/C types J, K, T
Pt100 3-wire, T/C
Loop terminals
1 (+), 2 (-)
1 (+), 2 (-)
Sensor terminals
3 (T/C +), 4 (T/C -)
3, 4 (common pair), 5
Input to output isolation
None, T/C - is common with loop -
1500 V
Supply at terminals
8.0 V minimum, 36 V maximum
8.0 V minimum, 36 V maximum
High alarm current
21.75 mA
22.5 mA
Approval
cFMus IS Cl I Div 1 A, B, C, D, T4
cFMus IS Cl I Div 1 A, B, C, D, T4
Entity
Vmax 30 V, Imax 110 mA, Pi 0.75 W, Ci 0.010
uF, Li 0.01 mH
Vmax 30 V, Imax 130 mA, Pi 0.80 W, Ci 0.012
uF, Li 0.05 mH

--- page 9 of 9 ---
P-2618 vendor data extracts   compiled 2026-11-05   Throop & Cermak Flavors, Inc. Controls Engineering
9
Field instruments 3: positioner, switch, flow, gas, solenoid
Extracts from makers' manuals and control drawings
KELDRUM DV-8 valve positioner
Item
Value
Terminals
11 (+), 12 (-)
Voltage at 20 mA
9.5 V. Output to actuator vents below 3.6 mA
Approval
cFMus IS Class I Div 1 Groups A, B, C, D, T4
Entity
Vmax 30 V, Imax 130 mA, Pi 0.9 W, Ci 0.008 uF, Li 0.10 mH
ORRIN PN-8 inductive proximity sensor, NAMUR
Item
Value
Wires
BN (+), BU (-)
Target away / target present
2.2 mA or more / 1.0 mA or less
Approval
cFMus IS Class I Div 1 Groups A, B, C, D, T4
Entity
Vmax 16 V, Imax 25 mA, Pi 0.064 W, Ci 0.10 uF, Li 0.10 mH
MERROW CF-200 Coriolis flowmeter
Item
Value
Power
120 VAC, terminals L, N, G. 15 VA
Analog output
Terminals 1 (+), 2 (-). 4-20 mA. Built active or passive, by order code. Active: sources into 0 to
600 ohm. Passive: 12 to 30 V external
Approval
cFMus explosionproof, Class I Div 1 Groups B, C, D, T4. Output is not intrinsically safe. Seal
within 18 in
SAFELINE ORBIS GD-4 gas detector
Item
Value
Terminals
1 (+24 VDC), 2 (0 V), 3 (SIG)
Output
4-20 mA, source, returns on terminal 2. Load 0 to 600 ohm. Fault 2.0 mA
Supply
18 to 30 VDC, 0.25 A
Approval
cFMus explosionproof, Class I Div 1 Groups B, C, D, T4
STANWELL 8320 solenoid valve
3-way, 24 VDC, 9 W, terminals 1 and 2, not polarized without the diode option. The Group rating depends on the coil
housing; go by the nameplate.
```

## PID-114\_revC.pdf

[Open the file](inputs/PID-114_revC.pdf) · PDF, 31 KB

```
THROOP & CERMAK FLAVORS, INC.  CHICAGO, IL
P&ID  ROOM 114  ALDEHYDE STORAGE AND DILUTION
PID-114
REV C
2026-09-30
FM
TK-114
ACETALDEHYDE
1,150 GAL, JACKETED
PORTABLE TANK
UNLOADING
FC
XV-1405
XY
1405
ZSO
1405
ZSC
1405
NITROGEN 40 PSIG
FC
PV-1402
PT
1402
PIC
1402
LT
1401
LI
1401
LAH
LAL
LI
1401
AT UNLOADING STATION
(IN SERIES WITH LT-1401)
LSHH
1405
I-1
LSLL
1406
I-2
TE
1403
TT
1403
TIC
1403
GLYCOL SUPPLY -5 DEGF
FO
TV-1403
GLYCOL RETURN
P-114
FT
1404
FC
FV-1404
FIC
1404
FQIC
1404
R-116
DILUTION VESSEL
10 % IN ETHANOL
ETHANOL
TT
1407
TI
1407
TAH
PT
1408
PI
1408
PAH
AT
1409
AI
1409
AAH
AAHH I-3
CIRCLE IN SQUARE = PLC-4, SHOWN ON HMI
NOTES
1. I-1: LSHH-1405 CLOSES XV-1405.
2. I-2: LSLL-1406 STOPS P-114.
3. I-3: AT-1409 AT 40 % LEL CLOSES XV-1405 AND STOPS P-114.
4. RELIEF, VENT AND RUPTURE DISC LINES ON PID-115.
5. ALL INSTRUMENTS IN ROOM 114.
REV C  2026-09-30  SERVICE CHANGE MOC-26-031, LOOPS RENUMBERED 14XX
```

## RE\_BC-114\_isolators\_short.eml

[Open the file](inputs/RE_BC-114_isolators_short.eml) · email, 2 KB

```
From: Ronald Gray <r.gray@throopcermak.com>
To: Diana Howell <d.howell@throopcermak.com>
Cc: Ryan Sanders <rsanders@canalportelectric.com>, Tariq Hayes <t.hayes@throopcermak.com>, Joe Ward <j.ward@throopcermak.com>
Date: Tue, 03 Nov 2026 15:47:10 -0600
Subject: RE: RE: BC-114 isolators short

Diana,

Done. Pulled an NZ-2893R off the shelf from the old CP-2 spares and put it in
position 1 for the level. Same barrier LT-14 ran on from 2009 until we shut the
old panel, never gave us a minute of trouble. Rack is full, door closes.

Ron

> From: Diana Howell
> Sent: Tuesday, November 3, 2026 11:20 AM
> To: Ronald Gray; Ryan Sanders
> Cc: Tariq Hayes; Joe Ward
> Subject: RE: BC-114 isolators short
>
> Joe will not move the shutdown. We start Sat Dec 5 and he wants aldehyde back
> in the tank Mon Dec 14. January is no use. Ron, what have we got on the shelf?
> I'm not buying a second brand for one position.
>
> Diana
>
> > From: Ryan Sanders
> > Sent: Tuesday, November 3, 2026 9:02 AM
> > To: Diana Howell
> > Cc: Ronald Gray
> > Subject: BC-114 isolators short
> >
> > Diana,
> >
> > Packing slip 88213 on the Norvane order: 4 of 5 NT-410 received, 1
> > backordered, ship date 1/22/27. NA-420 (3) and NS-222 (2) all here. The four
> > are mounted in 2 through 5.
> >
> > On the drawings, my guys land by the sheet. They need cable, core number,
> > colour, terminal at both ends, and any switch or jumper setting written right
> > on it. If it isn't on the loop sheet it doesn't get done. They'll have one
> > sheet on the clipboard per loop, not the whole book.
> >
> > Ryan Sanders
> > Canalport Electric Co.
```

## TCF-B-LOOP.dxf

[Open the file](inputs/TCF-B-LOOP.dxf) · CAD drawing (DXF), 32 KB

```
Drawing with 1 objects on the layers 0, Defpoints, E-BORDER, E-ZONE, E-DEVICE, E-TERM, E-WIRE, E-WIRE-IS, E-SHLD, E-GND, E-PROC, E-BNDRY, E-TEXT, E-HOLD
Text in the drawing:
```

## TCF-STD-021\_loop\_drawing\_CAD\_standard\_r4.pdf

[Open the file](inputs/TCF-STD-021_loop_drawing_CAD_standard_r4.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
TCF-STD-021 rev 4
Page 1
TCF-STD-021 Instrument loop drawings: CAD standard
Throop & Cermak Flavors, Inc. Controls Engineering Revision 4 March 2, 2026 Supersedes revision 3
1. General
1.1 Loop drawings follow ANSI/ISA-5.4 for content and ANSI/ISA-5.1 for symbols and tags. NEC Article 504 and
ANSI/ISA-RP12.06.01 apply to intrinsically safe circuits.
1.2 A loop sheet is a wiring document. The electrician has that sheet and no other. It stands on its own.
1.3 New drawings are drawn from current field information. Old drawings are kept for history and are not traced.
2. Files
2.1 One DXF per sheet, R2013 or later, named by drawing number and revision, for example E-2618-04_A.dxf.
2.2 Units are inches. Model space, 1:1, on the 17 x 11 border TCF-B-LOOP.dxf at 0,0. Use the border block as supplied
and fill its attributes.
2.3 One combined PDF of the set, plotted at full size from the DXF files, in sheet order.
2.4 Text, lines, circles and blocks are live entities. No images and no exploded text.
3. Layers
Layer
For
Color
Linetype
Weight mm
E-BORDER
Border and title block
7
Continuous
0.50
E-ZONE
Area divisions and their headings
8
DASHED
0.25
E-DEVICE
Instruments, modules, isolators, bubbles
7
Continuous
0.35
E-TERM
Terminals and terminal numbers
7
Continuous
0.25
E-WIRE
Wiring, not intrinsically safe
3
Continuous
0.35
E-WIRE-IS
Wiring, intrinsically safe
5
Continuous
0.35
E-SHLD
Shields and drains
8
DASHED
0.18
E-GND
Grounds
3
Continuous
0.25
E-PROC
Process lines, vessels, valves, air
4
Continuous
0.50
E-BNDRY
Hazardous area boundary
1
PHANTOM
0.70
E-TEXT
Text, tables, notes
7
Continuous
0.18
E-HOLD
Hold clouds and hold numbers
30
Continuous
0.35

--- page 2 of 2 ---
TCF-STD-021 rev 4
Page 2
4. Text
4.1 Upper case. Style TCF. Minimum height on the plotted sheet 0.08 in; tags 0.10 in; area headings 0.125 in.
4.2 Text does not cross lines or other text.
5. Loop sheets
5.1 One sheet per loop number. A control loop with a measurement and a valve is one sheet.
5.2 Divide the sheet left to right: FIELD (ROOM 114) / JUNCTION BOX / BC-114 / RIO-4 / CONTROL ROOM HMI.
5.3 Label each cable with its number and pair. Give conductor colour and the terminal number at every landing.
5.4 Show contacts de-energized.
5.5 Settings for configurable hardware go on the sheet.
5.6 For each intrinsically safe circuit, tabulate the entity comparison on the sheet, with the figures. Unused columns and
circuits are left off.
6. Set
6.1 Sheet 01 is the drawing index, symbol legend, general notes and hold list. The last sheet is the termination table for
the junction boxes and BC-114.
6.2 An item that cannot be settled when the sheet is issued is clouded and given a hold number. Holds are listed on
sheet 01 with who has to act.
7. Title block and revision
7.1 First issue is revision A, ISSUED FOR APPROVAL. Drafter fills DRAWN and DATE. CHECKED and APPROVED
are filled by those people and by no one else.
7.2 Project drawing numbers for P-2618 are E-2618-01 onward. Loop 1401 is E-2618-02.
Owner: D. Howell. Questions and changes to the Controls Engineering office, Room 206.
```

## Walkdown\_Rm114\_BC-114\_RGray.docx

[Open the file](inputs/Walkdown_Rm114_BC-114_RGray.docx) · Word document, 38 KB

#### Room 114 / BC-114 walkdown

Ronald Gray, E&I October 28 and 29, 2026 Room gas-free, permit HW-1187, old loops off

Everything below is what is there, not what the paper says. Left tags on both ends of everything I touched.

##### A. JB-114A to BC-114, cable C-114A ring-out

One man at TB1 in JB-114A shorting + to - on each set of terminals, me at the BC-114 end. Core numbers are the ones printed on the insulation. Field cables not landed yet except where noted.

| JB-114A terminals | Tag on terminal  | Core no. at BC-114 | Loop ohms | Insulation 500 V |
|-------------------|------------------|--------------------|-----------|------------------|
| TB1-1 / 2         | 1401             | 1                  | 8.3       | OK               |
| TB1-4 / 5         | PT-1402          | 2                  | 8.2       | OK               |
| TB1-7 / 8         | TT-1403          | 3                  | 8.4       | OK               |
| TB1-10 / 11       | TT-1407          | 5                  | 8.3       | OK               |
| TB1-13 / 14       | PT-1408          | 4                  | 8.3       | OK               |
| TB1-16 / 17       | PV-1402          | 6                  | 8.5       | OK               |
| TB1-19 / 20       | TV-1403          | 7                  | 8.2       | OK               |
| TB1-22 / 23       | FV-1404          | 8                  | 8.4       | OK               |
| TB1-25 / 26       | LSHH-1405        | 9                  | 8.3       | OK               |
| TB1-28 / 29       | LSLL-1406        | 10                 | 8.3       | OK               |
| TB1-31 / 32       | ZSO-1405         | 11                 | 8.4       | OK               |
| TB1-34 / 35       | ZSC-1405         | 12                 | 8.2       | OK               |
| TB1-37 / 38       | FT-1404 (landed) | 13                 | 8.3       | OK               |
| TB1-40 / 41       | spare            | 14                 | 8.5       | OK, tape residue |
| TB1-43 / 44       | spare            | 15                 | 8.4       | OK               |
| TB1-46 / 47       | spare            | 16                 | 8.3       | OK               |

C-114A cores at the BC-114 end are cut back and loose, ready to land. In JB-114A they are landed and crimped; I would sooner nobody opens those terminations up again inside the room.

##### B. Junction boxes

- JB-114A: stainless NEMA 4X, blue terminals, labelled for intrinsically safe circuits. TB1 has 48 points. Shields are on every third terminal. Those terminals also have a jumper bar across to the box ground stud, and the drains are on ground at the old panel end too.

- JB-114B: cast, explosionproof, nameplate Class I Groups B, C, D. TB2 has 16 points, 1 to 7 used, 8 to 16 open. Three 1/2 in hubs plugged. It is on the same wall about 6 ft left of JB-114A.

- FT-1404 signal comes out of the meter in 1/2 in rigid with a seal at the meter, and drops into JB-114A. Cable has about 12 ft coiled above the box.

##### C. Field devices

| Tag                  | What I found                                                                                                                                                                  |
|----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| LT-1401              | Powered it on the bench supply, reads fine. Nameplate matches the index.                                                                                                      |
| TE / TT-1403         | Meter from T/C + to tank shell: 0.3 ohm. Same for T/C -. TT-1403 is the plain two-wire head module, model TH-2N.                                                              |
| TV-1403              | Air to close. Spring opens it. New positioner was set up by the valve shop. Stroked from my calibrator: 4 mA wide open, 12 mA half, 20 mA shut.                               |
| PV-1402, FV-1404     | Both air to open. 4 mA shut, 20 mA wide open.                                                                                                                                 |
| FT-1404              | Powered up, zero flow. Pulled the signal pair off the old panel and put a meter on it: 16.8 V across 1 and 2 with nothing connected, 4.00 mA into the meter. Terminal 1 is +. |
| LSHH-1405, LSLL-1406 | Still in the box in the shop, both VF-20N. DIP on both is at MAX, as shipped.                                                                                                 |
| XY-1405              | Nameplate: Stanwell 8320, 24 VDC, 9 W, Class I Div 1 Group D, T3C. No suppression diode fitted.                                                                               |
| ZSO / ZSC-1405       | Brackets on. Sensors not mounted yet.                                                                                                                                         |
| AT-1409              | Mounted. Terminals 1 +24, 2 0V, 3 SIG.                                                                                                                                        |

##### D. BC-114

All ten positions filled. ZB-01 feet are not bonded to anything yet. NS-222 DIP switches are at factory setting, all three on both units: S1 = I, S2 = I, S3 = II. There is an empty shield clamp rail right above the IG bar.
