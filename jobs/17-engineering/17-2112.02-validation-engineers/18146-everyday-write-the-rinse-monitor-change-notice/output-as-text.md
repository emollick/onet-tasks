# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ECN-26-0118\_AIT-310\_replacement.docx

[Open the file](output/ECN-26-0118_AIT-310_replacement.docx) · Word document, 92 KB

#### 1. Identification

| **ECN no.**             | ECN-26-0118                                              | **Title**             | Replace final rinse resistivity monitor AIT-310 (Dunmore RM-200) with Halvorsen LX-410 |
|-------------------------|----------------------------------------------------------|-----------------------|----------------------------------------------------------------------------------------|
| **Asset no. and name**  | EQ-0417, in-line aqueous cleaner (Corvane Aquastream 24) | **Line / process**    | Line 4, aqueous cleaning, final rinse                                                  |
| **From ECR no.**        | ECR-26-031                                               | **Change class**      | ☐ 1 Major ☒ 2 Moderate ☐ 3 Minor                                                       |
| **Prepared by**         | Validation Engineering                                   | **Date prepared**     | 2026-02-10                                                                             |
| **Implementation date** | Saturday 2026-04-11                                      | **Change board date** | Wednesday 2026-02-18                                                                   |

#### 2. Change and reason

[TABLE]

#### 3. Class

| **Reason for the class (SOP-QA-021 Table 1)** | Class 2, Moderate. AIT-310 is a critical instrument: it is in the process control plan (CP-L4-CLEAN line 50), the PFMEA (PFMEA-0417 lines 14 and 15) and the alarm and setpoint list (SET-0417). It is replaced by a different make and model, and its supply changes from 120 VAC to 24 VDC. Every validated parameter, range and limit and the control logic stay as they are, so class 1 does not apply. |
|-----------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

##### Does the change affect:

| **Item**                                               | **Yes / No** | **Explanation**                                                                                                                                                                                                                                                                                        |
|--------------------------------------------------------|--------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Validated process parameter or acceptance limit        | No           | Final rinse limit stays at 5.0 MΩ·cm or more, stop below 2.0 MΩ·cm (CP-L4-CLEAN line 50).                                                                                                                                                                                                              |
| Alarm or interlock limit                               | No           | Warning 5.00 MΩ·cm, loop fault 3.8 mA and relay trip 2.00 MΩ·cm stay, with the same delays. No value in SET-0417 changes.                                                                                                                                                                              |
| Control logic, PLC or HMI software                     | No           | PLC program stays at v4.12 and HMI application at v2.8. Same scaling, alarms and inputs.                                                                                                                                                                                                               |
| Process chemistry or materials in contact with product | No           | Saponifier and DI water stay. The new cell wets the final rinse water with titanium, PEEK and EPDM, rated 95 °C and 7 bar (URS-12 met). It does not touch product. Cell cleaning, done with the cell out of the machine, changes from 10 % hydrochloric acid to isopropyl alcohol and 5 % acetic acid. |
| Supply, wiring or connections                          | Yes          | 120 VAC from CB-7 (wires 1071, 1072) becomes 24 VDC from F12 (wires 24121, 24122). Terminal numbers change. New cell cable in conduit C-12.                                                                                                                                                            |
| Calibration or maintenance tasks                       | Yes          | CAL-0417-05: new cell constant, RTD value, terminals and resistor values. PM-0417: tasks Q-4, A-3 and A-5. Intervals stay.                                                                                                                                                                             |

#### 4. Old and new item compared

[TABLE]

| **Control supply load before** | PS-2, 24 VDC: 5.60 A (56.0 %) | **After**              | 5.60 A + 0.25 A = 5.85 A |
|--------------------------------|-------------------------------|------------------------|--------------------------|
| **Supply rating**              | 10 A. Limit 80 % = 8.0 A      | **After, % of rating** | 58.5 %                   |

#### 5. Documents

##### 5A. Will be revised

| **Document no.** | **Title**                                       | **Sheet / section**                                                                   | **Current rev** | **New rev** | **Owner**            |
|------------------|-------------------------------------------------|---------------------------------------------------------------------------------------|-----------------|-------------|----------------------|
| E-0417           | Electrical drawing, 8 sheets                    | Sheets 2, 3 and 6. The revision goes up on all 8 sheets.                              | C               | D           | Controls Engineering |
| IL-0417          | Instrument list                                 | Lines 9 and 10                                                                        | F               | G           | Controls Engineering |
| PL-0417          | Equipment parts and spares list                 | Stock no. 40-0091, 40-0066, 40-1180, 40-1182, 40-1183. New: 40-2251, 40-2252, 40-2253 | E               | F           | Maintenance          |
| WI-0417          | Operating the Line 4 in-line aqueous cleaner    | 2.5, 5.6, 5.7, 5.8, 6.3, 8.4, 8.5. New line 8.7                                       | K               | L           | Manufacturing        |
| OPL-L4-07        | Reading the final rinse resistivity             | Where, figure, steps 1 to 3, table, common mistake                                    | A               | B           | Manufacturing        |
| PM-0417          | Preventive maintenance, Line 4 cleaner          | Q-4, A-3, A-5                                                                         | H               | J           | Maintenance          |
| CAL-0417-05      | Calibration of AIT-310, final rinse resistivity | 1, 3.2 to 3.4, 4.1, 4.2, 4.4, 4.6, 4.7, 5.1 to 5.5, 6.1 to 6.4, 7.1. New line 4.8     | B               | C           | Calibration          |

##### 5B. Reviewed, no change

| **Document no.** | **Title**                                                    | **Rev** | **Reason for no change**                                                                                                                       |
|------------------|--------------------------------------------------------------|---------|------------------------------------------------------------------------------------------------------------------------------------------------|
| SET-0417         | Alarm and setpoint list, Line 4 cleaner                      | D       | AIT-310 signal, scale, limits, delays and actions stay. The list names the tag only. The LX-410 gives 3.6 mA on fault, below the 3.8 mA limit. |
| CP-L4-CLEAN      | Process control plan, Line 4 cleaning                        | F       | Line 50 names the tag only. Requirement, frequency, record and reaction stay. WI-0417 steps 6.4 and 6.5 keep their numbers.                    |
| PFMEA-0417       | Process FMEA, Line 4 cleaner                                 | C       | Lines 14 and 15 reviewed. They name the tag only, and the controls and scores still hold. See 8B.                                              |
| F-L4-02          | Cleaner shift log                                            | D       | Column heading "Final rinse resistivity, MΩ·cm". No model or tag. Still logged with one decimal.                                               |
| LOTO-0417        | Lockout sheet, Line 4 cleaner                                | B       | One isolation point, DS-1. No breakers or fuses are listed. DS-1 still isolates the new supply.                                                |
| URS-0417         | User requirements, Line 4 cleaner                            | B       | Requirements stay and are all met (section 4). No model is named.                                                                              |
| TM-0417          | Requirements trace matrix                                    | B       | Requirements and test numbers stay. The matrix names the tag only.                                                                             |
| IOQ-0417         | Installation and operational qualification, executed 2020-11 | A       | Executed record, never revised (SOP-QA-021, 5.3). The requalification goes in addendum IOQ-0417-A2.                                            |
| PQ-0417          | Performance qualification, executed 2020-12                  | A       | Executed record, never revised. PQ is not repeated. See 8B.                                                                                    |
| MAN-0417-01      | Corvane Aquastream 24 manual                                 | None    | Vendor manual. It does not describe the cell or monitor ("customer-supplied option").                                                          |
| MAN-0417-09      | Dunmore RM-200 manual                                        | None    | Vendor manual. Stays on file for EQ-0622.                                                                                                      |
| MAN-0417-14      | Halvorsen LX-410 manual                                      | None    | Vendor manual for the new transmitter. Filed 2026-02-05.                                                                                       |

#### 6. From / to

Plain text is the exact document text. Text in italics is a column name or an instruction to Document Control. "\|" separates the columns of a table line. Entries 1 to 15 carry the same numbers on the redlines.

[TABLE]

#### 7. Parts

##### 7A. Added

| **Stock no.** | **Description**                                                                   | **Qty** | **Unit cost** | **Total**  | **Min / max**     | **Where used**                |
|---------------|-----------------------------------------------------------------------------------|---------|---------------|------------|-------------------|-------------------------------|
| 40-2251       | Halvorsen LX-410 transmitter, S/N LX4-25-30882                                    | 1       | \$1,485.00    | \$1,485.00 | 0 / 0             | AIT-310. No spare, 5-day lead |
| 40-2252       | Halvorsen LC-41 cell, K 0.01, Pt1000. S/N 41-70316 (install) and 41-70317 (spare) | 2       | \$438.00      | \$876.00   | 1 / 1             | AE-310                        |
| 40-2253       | Halvorsen LXC-15 cell cable, 15 m                                                 | 1       | \$164.00      | \$164.00   | 0 / 0             | AIT-310 to AE-310. No spare   |
| 40-0091       | Fuse, 5 x 20 mm, 0.5 A, time delay. From stock, 10 on hand                        | 1       | \$0.95        | \$0.95     | 5 / 10, no change | F12                           |
| None          | Wire, 18 AWG MTW: blue (24121), white with blue stripe (24122)                    | 1 set   | Shop supply   | Not costed | None              | F12 and TB5-24 to AIT-310     |

##### 7B. Removed

| **Stock no.** | **Description**                                         | **Qty on hand** | **Value** | **Disposition (use up, transfer, scrap)**                                                                 | **Where used after** |
|---------------|---------------------------------------------------------|-----------------|-----------|-----------------------------------------------------------------------------------------------------------|----------------------|
| 40-1180       | Dunmore RM-200 monitor, installed unit, S/N RM2-18-0447 | 0 (1 installed) | \$0.00    | Transfer to EQ-0622 as emergency spare, after it passes the closing calibration and after the go decision | EQ-0622              |
| 40-1182       | Dunmore RC-20 cell, installed unit, S/N 20-33871        | 0 (1 installed) | \$0.00    | Scrap, after the go decision. Used cell. The two new cells below cover EQ-0622.                           | None                 |
| 40-1183       | Dunmore RC-20 patch cable, 15 m, installed              | 0 (1 installed) | \$0.00    | Scrap, after the go decision. Used cable. The new cable below covers EQ-0622.                             | None                 |
| 40-1182       | Dunmore RC-20 cell, K 0.1, Pt100, shelf stock           | 2               | \$624.00  | Transfer to EQ-0622                                                                                       | EQ-0622              |
| 40-1183       | Dunmore RC-20 cell cable, 15 m, shelf stock             | 1               | \$88.00   | Transfer to EQ-0622                                                                                       | EQ-0622              |
| 40-0066       | Fuse, 3AG glass, 1 A (inside RM-200), shelf stock       | 8               | \$10.00   | Transfer to EQ-0622                                                                                       | EQ-0622              |
| None          | Wires 1071 and 1072, 16 AWG MTW, CB-7 to AIT-310        | 0 (installed)   | \$0.00    | Scrap, after the go decision. Not a stock part.                                                           | None                 |

| **Cost of added parts** | \$2,525.95 (\$2,525.00 on PO 4500-88213, \$0.95 from stock) | **Value written off** | \$0.00 of stock. Stock worth \$722.00 is transferred. The used cell and cable are not in stock value (new price \$400.00). |
|-------------------------|-------------------------------------------------------------|-----------------------|----------------------------------------------------------------------------------------------------------------------------|

#### 8. Requalification and risk

##### 8A. Tests to repeat

| **Test no.** | **Test**                        | **What is repeated**                                                                                                                                                                                                         | **Reason**                                                                               |
|--------------|---------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------|
| IQ-03        | As-built electrical drawings    | Sheets 2, 3 and 6 against the draft of E-0417 Rev D: CB-7, F12, TB5-12, TB5-24 and the AIT-310 loop                                                                                                                          | These circuits change                                                                    |
| IQ-04        | Critical component identity     | AIT-310, AE-310 and cable: make, model, serial number, range, wetted materials and fit in FT-310, against the draft of IL-0417 Rev G and the data sheet                                                                      | New make and model                                                                       |
| IQ-06        | Control supplies and wiring     | Voltage at LX-410 terminals 1 and 2 (21.6 to 26.4 VDC), measured PS-2 load (8.0 A or less, 5.85 A calculated), F12 rating, CB-7 off and labeled SPARE, point-to-point check of every AIT-310 wire, LX-410 settings as loaded | New supply, new terminals, added load on PS-2                                            |
| IQ-08        | Calibration status              | AIT-310 with AE-310 and its own cable: calibration record, label and due date                                                                                                                                                | New instrument, calibrated in place before OQ (SOP-QA-021, 8.2)                          |
| IQ-09        | Manuals, spares and maintenance | MAN-0417-14 filed; 40-2251, 40-2252 and 40-2253 in the stores system; PM-0417 Rev J tasks Q-4, A-3 and A-5 in the maintenance system                                                                                         | New manual, spares and tasks                                                             |
| OQ-06        | Final rinse resistivity reading | All of the test: 2.0, 5.0, 10.0 and 18.0 MΩ·cm simulated (20.0, 50.0, 100 and 180 kΩ, with 1097.35 Ω as RTD). Display, HMI and logged value each within ±0.2 MΩ·cm                                                           | The reading of AIT-310 is the acceptance criterion                                       |
| OQ-07        | Low resistivity warning         | All of the test: warning and yellow light at 5.0 ±0.2 MΩ·cm, falling, after 10 s                                                                                                                                             | The warning uses the AIT-310 output                                                      |
| OQ-08        | Low resistivity interlock       | All of the test: infeed stop at 2.0 ±0.1 MΩ·cm, falling. Infeed stop on sensor fault, with RTD open and with cell open. Restart only after recovery and reset                                                                | The interlock uses the AIT-310 relay. Fail-safe and fault current are now menu settings. |
| OQ-11        | Loss of supply                  | AIT-310 part only: open F12. Contact 10-12 opens, the infeed stops, and there is no restart without reset                                                                                                                    | AIT-310 has a new supply circuit                                                         |

##### 8B. Not repeated, and addendum

[TABLE]

#### 9. Product and customers

| **Product made before the change**   | The closing calibration of the RM-200 on 2026-04-11 covers all product run since its last calibration on 2025-10-14. Pass: no action on product. Out of tolerance: stop the change, and Quality opens a nonconformance and reviews that product before work goes on (SOP-QA-021, 8.1). The RM-200 is due for calibration on 2026-04-14, so if the installation slips it needs its routine calibration by then. |
|--------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Product in process at the change** | None. Second shift runs the line empty by Friday 2026-04-10, 22:00. No product enters the cleaner until release and line clearance.                                                                                                                                                                                                                                                                            |

[TABLE]

#### 10. Implementation

[TABLE]

##### Training

[TABLE]

##### Back-out plan

[TABLE]

#### 11. Approval

| **Role**                                                                  | **Name**        | **Signature** | **Date** |
|---------------------------------------------------------------------------|-----------------|---------------|----------|
| Controls engineering                                                      | Vikram Cooper   |               |          |
| Validation                                                                | Diana Chavez    |               |          |
| Quality engineering                                                       | Heather Zhou    |               |          |
| Manufacturing, line owner                                                 | Steven Miller   |               |          |
| Calibration (a measuring instrument changes)                              | Julia Taylor    |               |          |
| Maintenance (tasks and spares change)                                     | Rachel Huang    |               |          |
| Environmental, health and safety (electrical supply and chemicals change) | Lawrence Hughes |               |          |
| Customer quality (customers must be told)                                 | Soo-ah Meyer    |               |          |
| Document Control (release)                                                | Crystal Carter  |               |          |

## ECN-26-0118\_E-0417\_RevC-to-D\_redlines.pdf

[Open the file](output/ECN-26-0118_E-0417_RevC-to-D_redlines.pdf) · PDF, 532 KB

```
--- page 1 of 3 ---
1
1
2
2
3
3
4
4
5
5
6
6
7
7
8
8
D
D
C
C
B
B
A
A
ALVISO PRECISION ELECTRONICS
San Jose, CA
LINE 4 IN-LINE AQUEOUS CLEANER, ASSET EQ-0417
120 VAC CONTROL POWER DISTRIBUTION
DRAWING NO.
E-0417
SHEET
2 OF 8
REV
C
SCALE
NONE
SIZE
B
DRAWN
V. COOPER
CHECKED
L. HUGHES
DATE
2023-06-14
ECN
23-0277
PANEL
CP-4
REV
DESCRIPTION
DATE
ECN
C
ADDED PSL-121, REPLACED PS-2 (5 A TO 10 A)
2023-06-14
23-0277
B
AS-BUILT AFTER IOQ
2020-11-03
20-0412
A
INITIAL RELEASE
2020-08-17
20-0301
CONTROLLED COPY - PRINTED BY DOCUMENT CONTROL 2026-02-09
480 VAC 1PH FROM DS-1 (SH 4)
CT-1  1.5 kVA
480:120 V
L
N
X2 BONDED TO PE BUS
BREAKER
WIRE
LOAD
WIRE
VA
CB-1
5 A
1011
PS-2  24 VDC POWER SUPPLY
1012
290
SH 3
CB-2
3 A
1021
PANEL FAN AND LIGHT
1022
95
CB-3
5 A
1031
SERVICE RECEPTACLE (GFCI)
1032
360
CB-4
2 A
1041
P-130 SAPONIFIER DOSING PUMP
1042
110
SH 4
CB-5
2 A
1051
DA-440 EXHAUST DAMPER ACTUATOR
1052
45
SH 4
CB-6
1 A
1061
TSH-411 DRYER OVERTEMP CONTROLLER
1062
10
SH 5
CB-7
1 A
1071
AIT-310 RESISTIVITY MONITOR
1072
12
SH 6
CB-8
1 A
1081
FS-441 EXHAUST FLOW SWITCH
1082
8
SH 5
CB-9
3 A
1091
NETWORK SWITCH, BARCODE READER
1092
60
CB-10
1 A
SPARE
NOTES
1. ALL 120 VAC WIRE 16 AWG MTW. L: BLACK. N: WHITE.
2. BREAKERS ARE IN A SINGLE DIN ROW, LEFT TO RIGHT CB-1 TO CB-10.
3. LABEL EVERY BREAKER WITH THE TAG OF ITS LOAD, OR "SPARE".
4. SPARE BREAKERS STAY SWITCHED OFF.
5. WIRE NUMBERS: 1, THEN TWO-DIGIT CB NUMBER, THEN 1 (L) OR 2 (N).
SPARE
1
NOTES TO DRAFTER (NOT PART OF THE DRAWING)
1
DRAW CB-7 THE SAME AS CB-10: "SPARE" ON THE CENTERLINE AFTER
THE BREAKER. THE BREAKER STAYS, 1 A. TAKE OUT WIRES 1071 AND 1072,
THE LOAD BOX, THE SHEET REFERENCE, THE VA AND THE DOT ON BUS N.
REDLINE
ECN-26-0118
SHEET 2 OF 8
DRAWING E-0417.  CURRENT REV: C.  NEXT REV: D.
MARKED BY: VALIDATION ENGINEERING.  DATE: 2026-02-10.
RED: ADDED.   GREEN, STRUCK THROUGH: REMOVED.
BLUE: NOTE TO DRAFTER.
NUMBER IN TRIANGLE: ENTRY IN SECTION 6 OF THE ECN.
TITLE BLOCK AND REVISION TABLE ARE NOT MARKED HERE. SEE ENTRY 16.

--- page 2 of 3 ---
1
1
2
2
3
3
4
4
5
5
6
6
7
7
8
8
D
D
C
C
B
B
A
A
ALVISO PRECISION ELECTRONICS
San Jose, CA
LINE 4 IN-LINE AQUEOUS CLEANER, ASSET EQ-0417
24 VDC DISTRIBUTION
DRAWING NO.
E-0417
SHEET
3 OF 8
REV
C
SCALE
NONE
SIZE
B
DRAWN
V. COOPER
CHECKED
L. HUGHES
DATE
2023-06-14
ECN
23-0277
PANEL
CP-4
REV
DESCRIPTION
DATE
ECN
C
ADDED PSL-121, REPLACED PS-2 (5 A TO 10 A)
2023-06-14
23-0277
B
AS-BUILT AFTER IOQ
2020-11-03
20-0412
A
INITIAL RELEASE
2020-08-17
20-0301
CONTROLLED COPY - PRINTED BY DOCUMENT CONTROL 2026-02-09
PS-2
120 VAC / 24 VDC, 10 A
FROM CB-1, WIRES 1011 / 1012 (SH 2)
+24
0 V
FUSE
TB5 (+)
WIRE
LOAD
WIRE
TB5 (0 V)
AMPS
F1
3 A
1
13
24011
PLC RACK AND CPU
24012
1.20
SH 7
F2
2 A
2
14
24021
HMI
24022
0.80
SH 7
F3
1 A
3
15
24031
DISCRETE INPUT SENSORS
24032
0.45
SH 7
F4
1 A
4
16
24041
PRESSURE AND TEMPERATURE TRANSMITTERS
24042
0.30
SH 5
F5
1 A
5
17
24051
CONVEYOR PROX AND ENCODER
24052
0.25
SH 4
F6
2 A
6
18
24061
SOLENOID VALVES, BANK A
24062
0.90
SH 7
F7
2 A
7
19
24071
SOLENOID VALVES, BANK B
24072
0.75
SH 7
F8
1 A
8
20
24081
STACK LIGHT AND HORN
24082
0.35
SH 7
F9
0.5 A
9
21
24091
INTERLOCK CONTACT SUPPLY
24092
0.10
SH 6, 7
F10
1 A
10
22
24101
SAFETY RELAY SR-1
24102
0.30
SH 4
F11
0.5 A
11
23
24111
LEVEL SWITCHES
24112
0.20
SH 5
F12
NO FUSE
12
24
SPARE
CONTINUOUS LOAD, TOTAL
5.60 A
NOTES
1. 24 VDC WIRE 18 AWG MTW. +24 V: BLUE. 0 V: WHITE WITH BLUE STRIPE.
2. CONTINUOUS LOAD ON PS-2 NOT TO EXCEED 80 % OF RATING (8.0 A).
3. FUSES 5 x 20 mm TIME DELAY IN DIN-RAIL FUSE TERMINALS.
4. WIRE NUMBERS: 24, THEN TWO-DIGIT FUSE NUMBER, THEN 1 (+24 V) OR 2 (0 V).
5. F12 FUSE TERMINAL AND TB5-12 / TB5-24 ARE FITTED, NOT USED.
0.5 A
24121
24122
AIT-310 RESISTIVITY TRANSMITTER
SH 6
0.25
2
5.85 A
3
4
NOTES TO DRAFTER (NOT PART OF THE DRAWING)
2
DRAW THE F12 BRANCH THE SAME AS F1 TO F11, WIRE FROM TB5-12 TO TB5-24.
NEW WIRE IS 18 AWG MTW PER NOTE 1: 24121 BLUE, 24122 WHITE WITH BLUE STRIPE.
3
5.60 A + 0.25 A = 5.85 A. THIS IS 58.5 % OF THE PS-2 RATING (10 A).
0.25 A IS THE LX-410 MAXIMUM: 6 W AT 24 VDC.
4
DELETE NOTE 5. NOTES 1 TO 4 STAY.
REDLINE
ECN-26-0118
SHEET 3 OF 8
DRAWING E-0417.  CURRENT REV: C.  NEXT REV: D.
MARKED BY: VALIDATION ENGINEERING.  DATE: 2026-02-10.
RED: ADDED.   GREEN, STRUCK THROUGH: REMOVED.
BLUE: NOTE TO DRAFTER.
NUMBER IN TRIANGLE: ENTRY IN SECTION 6 OF THE ECN.
TITLE BLOCK AND REVISION TABLE ARE NOT MARKED HERE. SEE ENTRY 16.

--- page 3 of 3 ---
1
1
2
2
3
3
4
4
5
5
6
6
7
7
8
8
D
D
C
C
B
B
A
A
ALVISO PRECISION ELECTRONICS
San Jose, CA
LINE 4 IN-LINE AQUEOUS CLEANER, ASSET EQ-0417
AIT-310 FINAL RINSE RESISTIVITY LOOP
DRAWING NO.
E-0417
SHEET
6 OF 8
REV
C
SCALE
NONE
SIZE
B
DRAWN
V. COOPER
CHECKED
L. HUGHES
DATE
2023-06-14
ECN
23-0277
PANEL
CP-4
REV
DESCRIPTION
DATE
ECN
C
ADDED PSL-121, REPLACED PS-2 (5 A TO 10 A)
2023-06-14
23-0277
B
AS-BUILT AFTER IOQ
2020-11-03
20-0412
A
INITIAL RELEASE
2020-08-17
20-0301
CONTROLLED COPY - PRINTED BY DOCUMENT CONTROL 2026-02-09
AIT-310
DUNMORE RM-200
RESISTIVITY
MONITOR
120 VAC, 12 VA
0-20 MΩ·cm = 4-20 mA
DOOR OF CP-4
1/4 DIN CUTOUT
1
L
2
N
3
PE
CB-7, 1 A
120 VAC
SH 2
1071
BLK
1072
WHT
GRN/YEL
PE BUS
11
mA +
12
mA -
PLC ANALOG INPUT
SLOT 4, CHANNEL 2, 250 Ω
IN2+
IN2-
SHLD
4021
4022
1 PR SHIELDED, 18 AWG
14
COM
15
NO
K1
RELAY K1, LOW
TRIP 2.00 MΩ·cm
FAIL-SAFE
F9, 24 VDC
SH 3
24091
PLC DISCRETE INPUT
I:2/06
1 = RESISTIVITY OK
3142
4
CELL INNER
WHT
5
CELL OUTER
BLK
6
SHIELD
BARE
8
RTD
RED
9
RTD
GRN
RC-20 PATCH CABLE, 15 m, CONDUIT C-12
AE-310
DUNMORE RC-20 CELL
K = 0.1 /cm
3/4 IN NPT IN TEE FT-310
FINAL RINSE MANIFOLD SUPPLY
CELL
Pt100
NOTES
1. GROUND THE mA SHIELD AT THE PLC END ONLY.
2. K1 IS FAIL-SAFE: COIL ENERGIZED AND CONTACT 14-15 CLOSED WHEN
    RESISTIVITY IS ABOVE TRIP. OPENS ON LOW, SENSOR FAULT OR POWER LOSS.
3. INFEED CONVEYOR STOP ON I:2/06 = 0: SEE SH 7.
4. PANEL LAYOUT: SEE SH 8 (TAG AND CUTOUT ONLY).
5. KEEP CELL CABLE IN ITS OWN CONDUIT, AWAY FROM 120 VAC WIRING.
6. 120 VAC TERMINALS 1-3 BEHIND RM-200 ARE LIVE WITH THE CP-4 DOOR OPEN.
F12, 0.5 A
24 VDC
SH 3
24121 BLU
24122 WHT/BLU
5
+24 V
0 V
6
HALVORSEN LX-410
7
TRANSMITTER
24 VDC, 6 W
8
13
14
17
15
16
9
LXC-15 CELL CABLE, 15 m, CONDUIT C-12
10
HALVORSEN
LC-41 CELL
K = 0.01 /cm
11
Pt1000
11
7
8
12
10
12
R1
RELAY 1, LOW
13
14
2. R1 IS FAIL-SAFE: COIL ENERGIZED AND CONTACT 10-12 CLOSED WHEN
RESISTIVITY IS ABOVE TRIP. OPENS ON LOW, SENSOR FAULT OR POWER LOSS.
14
NEW NOTE 2 ABOVE GOES IN THE PLACE OF THE OLD NOTE 2.
15
NOTES TO DRAFTER (NOT PART OF THE DRAWING)
TERMINAL POSITIONS ON THE SHEET STAY. ONLY THE NUMBERS AND LABELS CHANGE.
NO CHANGE: GRN/YEL TO TERMINAL 3, WIRES 4021, 4022, 24091 AND 3142, NOTES 1, 3, 4 AND 5.
LX-410 TERMINALS 4-6, 9, 11 AND 18-20 ARE NOT USED. DO NOT SHOW THEM.
9
SIGNAL ORDER ON THE SHEET STAYS: INNER 13, OUTER 14, SHIELD 17, RTD 15, RTD 16.
11
WRITE "HALVORSEN LC-41 CELL" ON ONE LINE. MARKED IN TWO PLACES.
REDLINE
ECN-26-0118
SHEET 6 OF 8
DRAWING E-0417.  CURRENT REV: C.  NEXT REV: D.
MARKED BY: VALIDATION ENGINEERING.  DATE: 2026-02-10.
RED: ADDED.   GREEN, STRUCK THROUGH: REMOVED.
BLUE: NOTE TO DRAFTER.
NUMBER IN TRIANGLE: ENTRY IN SECTION 6 OF THE ECN.
TITLE BLOCK AND REVISION TABLE ARE NOT MARKED HERE. SEE ENTRY 16.
```
