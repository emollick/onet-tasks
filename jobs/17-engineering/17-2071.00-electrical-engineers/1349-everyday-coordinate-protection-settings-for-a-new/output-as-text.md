# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SUB9\_settings\_sheet.xlsx

[Open the file](output/SUB9_settings_sheet.xlsx) · Excel workbook, 10 KB

**Sheet: 52-F6 SEL-751**

| Relay settings, 52-F6 |   |   |   |   |   |
|---|---|---|---|---|---|
| Henry Fork Tape Company, Hickory Plant 2, SWGR-1. Form EE-014-F1. Yellow cells get filled in. |   |   |   |   |   |
| Setting | Description | Range | Value | Primary amps | Basis |
| CTR | Phase CT ratio (300:5 = 60) | 1 - 5000 | 60 |   | As installed, 300:5. Ground elements use the same CTs (residual), so this ratio applies to all pickups below. |
| 51P1P | Phase TOC pickup | 0.50 - 16.00 A sec | 2.25 | 135 | 135 A is 127 % of the 106.5 A fan-cooled full load (133 to 278 A allowed). Set low because that is faster on 480 V arcing faults and keeps the relay under the T9 damage curve shifted to 58 %. |
| 51P1C | Phase TOC curve | U1 - U5 | U3 |   | Same shape as 52-M. U1 at about 230 A would be 0.1 to 0.25 s faster at 600 to 800 A, but would see nothing from 135 to 230 A. |
| 51P1TD | Phase TOC time dial | 0.50 - 15.00 | 4.15 |   | 0.577 s at 1,295 A (480 V bus, 3PH), 0.257 s above the 52-S9 max clear of 0.32 s (0.25 s needed). With the 16 % on a 480 V L-L fault, 0.255 s. 0.97 s below 52-M at the closest point. |
| 51P1RS | Phase TOC EM reset | Y, N | N |   | Form default, left at N. |
| 50P1P | Phase instantaneous pickup | 0.50 - 100.00 A sec, OFF | 40 | 2400 | 2,400 A is above 1.75 x 1,295 = 2,266 A and above inrush at 25 x 92.6 = 2,315 A. Picks up at 1.99 x for the minimum L-L fault at T9 (4,775 A; 1.5 x needed). Same as SUB-3. |
| 50P1D | Phase instantaneous delay | 0.00 - 5.00 s | 0 |   | No intentional delay. With the breaker it clears in 0.108 s, 0.40 s ahead of 52-M at 6,800 A (0.30 s needed). |
| 51G1P | Residual TOC pickup | 0.50 - 16.00 A sec | 0.6 | 36 | 36 A is 12 % of the CT primary (10 to 30 % allowed). Same as SUB-3. T9 delta blocks 480 V ground faults, so only 52-M 51G matters here. |
| 51G1C | Residual TOC curve | U1 - U5 | U3 |   | Same curve as the other SWGR-1 feeders. 2.4 s below 52-M 51G at the closest point, 300 A (0.30 s needed). |
| 51G1TD | Residual TOC time dial | 0.50 - 15.00 | 1 |   | Same as SUB-3. A dial of 0.50 would also coordinate, but could time out on false residual during energizing. Bolted faults go to 50G, so 1.00 costs nothing there. |
| 51G1RS | Residual TOC EM reset | Y, N | N |   | Form default, left at N. |
| 50G1P | Residual instantaneous pickup | 0.50 - 100.00 A sec, OFF | 5 | 300 | 300 A. Above false residual at energizing (taken as 10 % of inrush, about 230 A). Minimum ground fault at T9 is 4,441 A, so it picks up at 15 x. |
| 50G1D | Residual instantaneous delay | 0.00 - 5.00 s | 0.05 |   | Shortest delay HFT-EE-014 allows. Clears in 0.158 s total, 0.35 s ahead of 52-M at 5,400 A (0.30 s needed). Faster than the 0.10 s on SUB-3. |
| Trip equation, breaker failure, metering and comms come from the SWGR-1 feeder template in QuickSet and are not on this form. |   |   |   |   |   |

**Sheet: SWBD-9 trip units**

| Trip unit settings, SWBD-9 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Form EE-014-F2. Micrologic 6.0A dials. Amp columns fill in by themselves. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Breaker | Serves | In (A) | Ir (x In) | Ir (A) | tr (s) | Isd (x Ir) | Isd (A) | tsd (s) | tsd I2t | Ii (x In) | Ii (A) | Ig dial (A-J) | Ig (A) | tg (s) | tg I2t |
| 52-S9 | T9 secondary main | 3000 | 0.95 | 2850 | 0.5 | 2 | 5700 | 0.3 | OFF | OFF | OFF | G | 1040 | 0.3 | OFF |
| 52-9-1 | DRV-9 | 1600 | 0.95 | 1520 | 0.5 | 2.5 | 3800 | 0.1 | OFF | 10 | 16000 | D | 800 | 0.1 | OFF |
| 52-9-2 | MCC-9A | 800 | 0.9 | 720 | 4 | 4 | 2880 | 0.1 | OFF | 10 | 8000 | D | 400 | 0.1 | OFF |
| 52-9-3 | IR-9 | 1200 | 0.9 | 1080 | 2 | 2.5 | 2700 | 0.1 | OFF | 10 | 12000 | D | 600 | 0.1 | OFF |
| 52-9-4 | DP-9 | 600 | 0.8 | 480 | 4 | 5 | 2400 | 0.1 | OFF | 10 | 6000 | D | 300 | 0.1 | OFF |
| 52-9-5 | Spare | 800 | 0.4 | 320 | 0.5 | 1.5 | 480 | 0.1 | OFF | 2 | 1600 | A | 160 | 0.1 | OFF |

… (more columns in the original file)

**Sheet: Sign-off**

| Sign-off |   |   |   |
|---|---|---|---|
| Form EE-014-F3 |   |   |   |
| Step | Name | Date | Notes |
| Prepared | Tamika | 2026-05-08 | Settings for review. Curves on TCC-1 to TCC-4, Rev A. |
| Reviewed | B. Flores |   |   |
| Loaded and tested, 52-F6 | K. Roberts |   |   |
| Dials set and injected, SWBD-9 | K. Roberts |   |   |

## SUB9\_TCC\_sheets.pdf

[Open the file](output/SUB9_TCC_sheets.pdf) · PDF, 275 KB

```
--- page 1 of 5 ---
SWGR-1  12.47 kV
SWBD-9  480 V
CHECKS ON THIS SHEET
HFT-EE-014
THIS SHEET
52-F6 51P pickup
133 to 278 A
135 A
52-F6 50P: 1.75 x 1,295 A through fault,
and above 25 x inrush
> 2,266 A
> 2,315 A
2,400 A
50P reach, min L-L at T9 primary
1.5 to 1
1.99 to 1
52-F6 over 52-S9 max clear (0.32 s),
480 V 3PH, and L-L with the 16 %
0.25 s
0.25 s
0.257 s
0.255 s
52-M over 52-F6 50P + breaker, 6,800 A
0.30 s
0.40 s
52-M over 52-F6 51P, closest point
0.30 s
0.97 s
52-F6 under T9 damage at 58 %
below
2.7 x at 934 A
52-S9 pickup: 100 % of 2,767 A to
125 % of 2,406 A
2,767 A to
3,008 A (1)
2,850 A
NOTES
1.
Before rounding up to the next standard rating.
2.
52-S9 max L-L is 0.866 x 33,636 = 29,129 A. With 16 % that is
1,301 A on the relay, so it lands with the 3-phase point.
3.
Above about 19 kA (720 A here) 52-S9 long-time is faster than
its short-time band. Margins use the 0.32 s short-time limit.
HENRY FORK TAPE COMPANY   HICKORY PLANT 2
SUB-9, COATER 9
TCC, PHASE, 12.47 kV TO 480 V
PREPARED BY  TAMIKA
DATE  2026-05-08     ISSUED FOR REVIEW
SHEET
TCC-1
SIZE  11 x 17
REV  A
ONE-LINE, DEVICES ON THIS SHEET
UTILITY 12.47 kV
52-M
800:5
51
SEL-751
52-F6
300:5
50
51
SEL-751
#4/0 Cu 15 kV, 640 ft
T9  2000/2300 kVA, 5.75 %
delta - wye gnd
52-S9
3200 AF / 3000 AS
52-9-1
1600 AF / 1600 AS, to DRV-9
1,000
10,000
100,000
300
500
2,000
3,000
5,000
20,000
30,000
50,000
200,000
Same current in amperes at 480 V (x 25.98)
10
100
1,000
10,000
20
30
50
200
300
500
2,000
3,000
5,000
CURRENT IN AMPERES AT 12.47 kV
0.01
0.1
1
10
100
1,000
0.02
0.03
0.05
0.2
0.3
0.5
2
3
5
20
30
50
200
300
500
TIME IN SECONDS
92.6 A, 2000 kVA
106.5 A, 2300 kVA
480 V bus
max 3PH
1,295 A
(33,636 A
at 480 V)
T9 primary, min L-L: 4,775 A
T9 primary, max 3PH: 6,605 A
SWGR-1, max 3PH: 6,800 A
50P + breaker = 0.108 s
52-M  SEL-751, 800:5  (EXISTING, NOT CHANGED)
51P 3.75 A sec = 600 A, U3, TD 4.00
50P OFF
52-F6  SEL-751, 300:5
51P 2.25 A sec = 135 A, U3, TD 4.15
50P 40.00 A sec = 2,400 A, 0.00 s
52-S9 main, Micrologic 6.0A
Ir 0.95 = 2,850 A, tr 0.5
Isd 2 = 5,700 A, tsd 0.3 I2t OFF
Ii OFF
52-9-1 DRV-9, Micrologic 6.0A
Ir 0.95 = 1,520 A, tr 0.5
Isd 2.5 = 3,800 A, tsd 0.1 I2t OFF
Ii 10 = 16,000 A
52-S9 max clearing as 52-F6 sees a
480 V L-L fault (x 1.16)
T9 damage, C57.109 Cat. II
3-phase, no shift
T9 damage shifted to 58 %
(480 V line-to-ground fault)
Inrush 12 x at 0.1 s
1,111 A
Inrush 25 x at 0.01 s
2,315 A
#4/0 Cu cable
damage, 250 C
0.26 s
0.40 s at 6,800 A
0.97 s at 2,400 A

--- page 2 of 5 ---
SWBD-9  480Y/277 V
CHECKS ON THIS SHEET
HFT-EE-014
THIS SHEET
52-9-1 pickup: 1.25 x 1,180 A to ampacity
1,475 to
1,900 A
1,520 A
52-9-1 min over 250 A Class J max clear
Long-time region, time ratio
Short-time pickup less 10 % (3,420 A)
above
> 1.0
> 0.042 s
2.9
0.080 s
52-9-2 pickup: 1.25 x 540 A to ampacity
675 to 760 A
720 A
52-9-2 min over 250 A TM max clear
Long-time region, time ratio
Short-time pickup less 10 %, over mag +20 %
above
> 1.0
> 2,400 A
1.25
2,592 A
52-9-2 holds through EF-901 start, 1,445 A
> 6 s
29 s
52-S9 min over 52-9-1 and 52-9-2 max
Long-time region, time ratio
Short-time, 0.3 over 0.1 (0.2 would touch)
clear space
> 1.0
> 0.14 s
1.57
0.23 s
52-S9 short-time pickup less 10 %
> 4,180 A
5,130 A
NOTES
1.
52-S9 sees T9 current only. Feeder breakers see T9 plus motors.
2.
Above each feeder Ii, selectivity with the molded case breaker
is given up, as HFT-EE-014 section 3 accepts.
3.
Above 19 kA, 52-S9 long-time is faster than its short-time band.
It is still clear of the feeder instantaneous: 0.10 s over 0.05 s.
4.
Class J data in the library stops at 5,000 A.
5.
Bands are compared at the same current, as section 5 asks. With
the other feeders loaded, 52-S9 can trip first on a feeder
overload of about 1.3 to 3.2 kA that lasts more than about 5 s.
HENRY FORK TAPE COMPANY   HICKORY PLANT 2
SUB-9, COATER 9
TCC, PHASE, 480 V: 52-9-1, 52-9-2
PREPARED BY  TAMIKA
DATE  2026-05-08     ISSUED FOR REVIEW
SHEET
TCC-2A
SIZE  11 x 17
REV  A
ONE-LINE, DEVICES ON THIS SHEET
T9  12.47 kV - 480Y/277 V
52-S9
3200 AF / 3000 AS
52-9-1
1600 AF / 1600 AS
DRV-9
250 A Class J
52-9-2
800 AF / 800 AS
MCC-9A
250 A TM
M
EF-901, 150 HP
100
1,000
10,000
100,000
200
300
500
2,000
3,000
5,000
20,000
30,000
50,000
CURRENT IN AMPERES AT 480 V
0.01
0.1
1
10
100
1,000
0.02
0.03
0.05
0.2
0.3
0.5
2
3
5
20
30
50
200
300
500
TIME IN SECONDS
MCC-9A, max 3PH: 29,749 A
DRV-9, max 3PH: 32,378 A
Through 52-S9, max 3PH: 33,636 A
SWBD-9, max 3PH: 37,912 A
52-S9 main, 3000 AS
Ir 0.95 = 2,850 A, tr 0.5
Isd 2 = 5,700 A, tsd 0.3, I2t OFF
Ii OFF
52-9-1 DRV-9, 1600 AS
Ir 0.95 = 1,520 A, tr 0.5
Isd 2.5 = 3,800 A, tsd 0.1, I2t OFF
Ii 10 = 16,000 A
52-9-2 MCC-9A, 800 AS
Ir 0.9 = 720 A, tr 4
Isd 4 = 2,880 A, tsd 0.1, I2t OFF
Ii 10 = 8,000 A
EF-901 breaker
250 A thermal-magnetic
magnetic 2,000 A
DRV-9 unwind drive
250 A Class J time-delay
EF-901 start, 1,085 A for 6 s
plus 360 A other MCC-9A load
= 1,445 A
Clear 0.09 s

--- page 3 of 5 ---
SWBD-9  480Y/277 V
CHECKS ON THIS SHEET
HFT-EE-014
THIS SHEET
52-9-3 pickup: 1.25 x 860 A to ampacity
1,075 to
1,340 A
1,080 A
52-9-3 min over 225 A TM max clear
Long-time region, time ratio
Short-time pickup less 10 %, over mag +20 %
above
> 1.0
> 2,160 A
1.85
2,430 A
52-9-4 pickup: 1.25 x 370 A to ampacity
463 to 620 A
480 A
52-9-4 min over 150 A TM max clear
Long-time region, time ratio
Short-time pickup less 10 %, over mag +20 %
above
> 1.0
> 1,800 A
1.58
2,160 A
52-S9 min over 52-9-3 and 52-9-4 max
Short-time pickup less 10 %
Short-time, 0.3 over 0.1 (0.2 would touch)
clear space
> 2,970 A
> 0.14 s
5,130 A
0.23 s
NOTES
1.
52-S9 picks up at 2,993 A at the earliest. Both feeders are
already in short-time there, so no long-time overlap.
2.
No motor data was given for DP-9 (two 60-ton RTUs, air dryer)
and IR-9 is resistive, so there is no motor start to plot. For
reference, 52-9-4 holds 1,000 A for 27 s.
3.
Above each feeder Ii, selectivity with the molded case breaker
is given up, as HFT-EE-014 section 3 accepts.
4.
Above 19 kA, 52-S9 long-time is faster than its short-time band.
It is still clear of the feeder instantaneous: 0.10 s over 0.05 s.
5.
Bands are compared at the same current, as section 5 asks. With
the other feeders loaded, 52-S9 can trip first on a feeder
overload of about 1.3 to 3.2 kA that lasts more than about 5 s.
6.
Spare 52-9-5 is racked out and not plotted. See TCC-4.
HENRY FORK TAPE COMPANY   HICKORY PLANT 2
SUB-9, COATER 9
TCC, PHASE, 480 V: 52-9-3, 52-9-4
PREPARED BY  TAMIKA
DATE  2026-05-08     ISSUED FOR REVIEW
SHEET
TCC-2B
SIZE  11 x 17
REV  A
ONE-LINE, DEVICES ON THIS SHEET
T9  12.47 kV - 480Y/277 V
52-S9
3200 AF / 3000 AS
52-9-3
1200 AF / 1200 AS
IR-9
225 A TM
52-9-4
800 AF / 600 AS
DP-9
150 A TM
100
1,000
10,000
100,000
200
300
500
2,000
3,000
5,000
20,000
30,000
50,000
CURRENT IN AMPERES AT 480 V
0.01
0.1
1
10
100
1,000
0.02
0.03
0.05
0.2
0.3
0.5
2
3
5
20
30
50
200
300
500
TIME IN SECONDS
IR-9, max 3PH: 29,551 A
DP-9, max 3PH: 29,638 A
Through 52-S9, max 3PH: 33,636 A
SWBD-9, max 3PH: 37,912 A
52-S9 main, 3000 AS
Ir 0.95 = 2,850 A, tr 0.5
Isd 2 = 5,700 A, tsd 0.3, I2t OFF
Ii OFF
52-9-3 IR-9, 1200 AS
Ir 0.9 = 1,080 A, tr 2
Isd 2.5 = 2,700 A, tsd 0.1, I2t OFF
Ii 10 = 12,000 A
52-9-4 DP-9, 600 AS
Ir 0.8 = 480 A, tr 4
Isd 5 = 2,400 A, tsd 0.1, I2t OFF
Ii 10 = 6,000 A
Largest on IR-9
225 A thermal-magnetic
magnetic 1,800 A
Largest on DP-9
150 A thermal-magnetic
magnetic 1,500 A
Clear 0.09 s

--- page 4 of 5 ---
SWGR-1  12.47 kV
CHECKS ON THIS SHEET
HFT-EE-014
THIS SHEET
52-F6 51G pickup, 10 to 30 % of 300 A CT
30 to 90 A
36 A (12 %)
52-F6 50G delay
0.05 s min
0.05 s
52-M 51G over 52-F6 50G total clear,
5,400 A
0.30 s
0.35 s
52-M 51G over 52-F6 51G, curve to curve
(closest, at 300 A)
0.30 s
2.4 s
50G reach, min SLG at T9 primary
for reference
15 to 1
NOTES
1.
Residual (calculated IG) from the phase CTs. The IN input is not
connected.
2.
T9 delta winding blocks 480 V ground faults, so these elements
coordinate with 52-M 51G only.
3.
SEL-751 time is constant above 30 x pickup: 4,800 A on 52-M,
1,080 A on 52-F6 51G.
4.
50G at 0.10 s, as on the other SWGR-1 feeders, would also pass
(0.303 s). 0.05 s is the faster setting that meets the standard.
HENRY FORK TAPE COMPANY   HICKORY PLANT 2
SUB-9, COATER 9
TCC, GROUND, 12.47 kV
PREPARED BY  TAMIKA
DATE  2026-05-08     ISSUED FOR REVIEW
SHEET
TCC-3
SIZE  11 x 17
REV  A
ONE-LINE, DEVICES ON THIS SHEET
UTILITY 12.47 kV
52-M
800:5
51G
SEL-751
52-F6
300:5
50G
51G
SEL-751, residual
#4/0 Cu 15 kV, 640 ft
T9  2000/2300 kVA, 5.75 %
delta - wye gnd
Delta blocks
480 V SLG
10
100
1,000
10,000
20
30
50
200
300
500
2,000
3,000
5,000
CURRENT IN AMPERES AT 12.47 kV
0.01
0.1
1
10
100
1,000
0.02
0.03
0.05
0.2
0.3
0.5
2
3
5
20
30
50
200
300
500
TIME IN SECONDS
50G (0.05 s + 0.025 s operate) + 5-cycle breaker = 0.158 s
T9 primary, min SLG: 4,441 A
T9 primary, max SLG: 5,184 A
SWGR-1, max SLG: 5,400 A
52-M  SEL-751, 800:5  (EXISTING, NOT CHANGED)
51G 1.00 A sec = 160 A, U1, TD 3.00
50G OFF
52-F6  SEL-751, 300:5, RESIDUAL
51G 0.60 A sec = 36 A, U3, TD 1.00
50G 5.00 A sec = 300 A, 0.05 s
0.35 s at 5,400 A
2.4 s at 300 A

--- page 5 of 5 ---
SWBD-9  480Y/277 V
CHECKS ON THIS SHEET
HFT-EE-014
THIS SHEET
52-S9 pickup
1,200 A max
1,040 A
52-S9 clears at 3,000 A
1 s max
0.32 s
52-S9 pickup less 10 % over 52-9-1 plus 10 %
> 880 A
936 A
52-S9 min trip over feeder max clear
(tg 0.2 would touch at 0.14 s)
> 0.14 s
0.23 s
Feeder pickup: half the sensor, and at least
the largest downstream device
52-9-1
52-9-2
52-9-3
52-9-4
800 A, 250 A
400 A, 250 A
600 A, 225 A
300 A, 150 A
800 A
400 A
600 A
300 A
52-9-5 spare, minimum dial
A
A = 160 A
NOTES
1.
The export gives no max SLG through T9 alone. 36,200 A is worked
from the export sequence impedances (T9 3PH 33,636 A, zero
sequence from the min-utility case). The rest of the 39,382 A bus
fault is motor contribution, which 52-S9 does not see.
2.
Feeder bands are shown to the SWBD-9 bus fault. They share the
same delay band and are told apart by pickup.
3.
Feeder ground trips ahead of a downstream device with no ground
function are accepted (HFT-EE-014 section 4).
4.
Spare 52-9-5 is racked out. Dashed, for reference.
HENRY FORK TAPE COMPANY   HICKORY PLANT 2
SUB-9, COATER 9
TCC, GROUND, 480 V
PREPARED BY  TAMIKA
DATE  2026-05-08     ISSUED FOR REVIEW
SHEET
TCC-4
SIZE  11 x 17
REV  A
ONE-LINE, DEVICES ON THIS SHEET
T9  12.47 kV - 480Y/277 V
52-S9
3200 AF / 3000 AS
52-9-1
1600 AS
DRV-9
52-9-2
800 AS
MCC-9A
52-9-3
1200 AS
IR-9
52-9-4
600 AS
DP-9
52-9-5
800 AS
SPARE
100
1,000
10,000
100,000
200
300
500
2,000
3,000
5,000
20,000
30,000
50,000
CURRENT IN AMPERES AT 480 V
0.01
0.1
1
10
100
1,000
0.02
0.03
0.05
0.2
0.3
0.5
2
3
5
20
30
50
200
300
500
TIME IN SECONDS
MCC-9A, min SLG: 23,591 A
SWBD-9, min SLG: 35,215 A
Through 52-S9, max SLG: 36,200 A (1)
SWBD-9, max SLG: 39,382 A
Limit for 52-S9:
clear in 1 s at 3,000 A
52-S9 main
Ig G = 1,040 A
tg 0.3, I2t OFF
52-9-5 SPARE  Ig A = 160 A, tg 0.1
52-9-4 DP-9  Ig D = 300 A, tg 0.1
52-9-2 MCC-9A  Ig D = 400 A, tg 0.1
52-9-3 IR-9  Ig D = 600 A, tg 0.1
52-9-1 DRV-9  Ig D = 800 A, tg 0.1
ALL FEEDERS  tg 0.1, I2t OFF: 0.08 to 0.14 s
52-S9  tg 0.3, I2t OFF: 0.23 to 0.32 s
Clear 0.09 s
880 to 936 A clear
```
