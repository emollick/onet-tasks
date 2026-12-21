# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 11-0437-DS\_revB\_HPU\_data\_sheet.pdf

[Open the file](inputs/11-0437-DS_revB_HPU_data_sheet.pdf) · PDF, 4 KB

```
ALMEDA FLUID POWER, INC.
HPU DATA SHEET  11-0437-DS  Rev B
Press P-4, Clinton Drive Rubber & Seal
A. Kaplan  06/30/2011   Rev B 09/08/2016 (F-1 element)
Page 1 of 1
1. Design basis (2011)
Press
320 ton upstroking compression press, one 16.00 in. ram, single acting, gravity return. Ram
rated 3,200 psi max.
Stroke
12.0 in. working stroke, open to mold closed
Duty
4.0 min cure in an 8.5 min cycle, two shifts
Ambient
90 °F at the unit
Calculated oil temperature
138 °F steady at the duty and ambient above. No heat exchanger furnished.
Fluid
ISO VG 46 AW, 7.25 lb/gal, specific heat 0.46 BTU/lb-°F
2. Components (tags per 11-0437-H1)
Tag
Description
Data
M-1
Motor, 20 HP, 1765 RPM, 460/3/60, TEFC, 256T, SF
1.15
Across-the-line starter. 6 starts per hour max.
P-1
Vane pump, high volume section
28 GPM at 1765 RPM. 1,000 psi max.
P-2
Gear pump, high pressure section, piggyback on P-1
3.0 GPM at 1765 RPM and 2,800 psi. 3,500 psi
max. Overall efficiency 0.85 at 2,800 psi.
CV-1, CV-2
Check valve, inline, 1 in. / 1/2 in.
5 psi crack, 5,000 psi
UV-1
Unloading valve, external pilot
Set 500 psi. 70 psi drop at 28 GPM when open.
RV-1
Relief valve, direct acting, screw-in cartridge, 3/4 in.
body
Adjustable 1,000 to 3,500 psi, 5 GPM nominal
DV-1
Directional valve, D07, 4-way 3-position, spring
centered, tandem center spool, 120 VAC
5,000 psi on P, A, B. P to T in center at 31 GPM: 90
psi. Spool leakage P to T and A to T at 2,800 psi:
up to 10 in³/min at 130 °F.
FC-1
Flow control with reverse check, 1-1/4 in.
Meters ram lowering. Free flow to ram.
HV-1
Ball valve, 1-1/4 in., 6,000 psi
Manual, at ram inlet
PT-1
Pressure transducer, 0 to 5,000 psi, 4-20 mA
Added Rev C of H1
F-1
Return filter, 10 micron
25 psi bypass
TS-1 / TT-1
High oil temperature switch / oil temperature
transmitter
Trip 155 °F, reset 135 °F
Reservoir
Steel, 1/4 in. plate, 60 L x 30 W x 20 H in., 6 in. legs
120 gal working. Empty weight 480 lb.
3. Motor M-1 performance
Load, % of 20 HP
10
25
50
75
100
Efficiency, %
71.5
85.5
90.0
91.0
91.0
4. Commissioning readings, 06/28/2011
Condition
Reading
Both pumps unloaded, DV-1 centered
90 psi at PG-1. Pump shaft power 2.1 HP, including 0.45 HP drag.
P-2 on relief, P-1 unloaded through UV-1
2,800 psi at PG-1. P-1 section 1.5 HP, including 0.35 HP drag.
Close, 12.0 in., platens and mold
20 s at 300 psi
Open, 12.0 in., FC-1 set
30 s
Oil temperature, 6 h at 4 min cures, 84 °F ambient
131 °F
```

## 11-0437-H1\_revC\_P-4\_hydraulic\_schematic.pdf

[Open the file](inputs/11-0437-H1_revC_P-4_hydraulic_schematic.pdf) · PDF, 35 KB

```
M
M-1  20 HP
1765 RPM
P-1
28 GPM
P-2
3.0 GPM
ST-1
ST-2
CV-1
CV-2
UV-1
UNLOAD 500 PSI
RV-1
SET 2800 PSI
F-1  10 MIC
W/ 25 PSI BYPASS
PG-1
PT-1
P
T
A
B
a
b
DV-1
D07  120 VAC
FC-1
LOWERING SPEED
HV-1
TP-1
PRESS P-4
UPSTROKING
MOLD
CYL-1
16.00 IN. RAM
SINGLE ACTING
GRAVITY RETURN
3200 PSI MAX
1-1/4 SCH 160
RESERVOIR 120 GAL WORKING
TS
TS-1  TRIP 155°F / RESET 135°F
TT
TT-1  OIL TEMP
LG
LG-1  SIGHT GLASS
SEQUENCE (PLC)
STEP
DESCRIPTION
SOL a
SOL b
ENDS ON
P-1 / P-2 FLOW TO
0
IDLE / LOAD
-
-
CYCLE START PB
TANK THRU DV-1 CENTER
1
CLOSE
ON
-
LS-1 MOLD CLOSED
RAM
2
BUILD
ON
-
PT-1 2750 PSI
P-1 TANK THRU UV-1 / P-2 RAM
3
CURE
ON
-
CURE TIMER
P-1 TANK THRU UV-1 / P-2 TANK THRU RV-1
4
OPEN
-
ON
LS-2 PRESS OPEN
TANK THRU DV-1
NOTES
1.  FLUID: ISO VG 46 AW HYDRAULIC OIL, 120 GAL.
2.  P LINE 1 IN. SCH 160.  RETURN LINE 1-1/2 IN. SCH 40.
3.  DV-1 SHOWN DE-ENERGIZED, SPRING CENTERED.
4.  E-STOP AND TS-1 DROP M-1 AND BOTH SOLENOIDS.
5.  LOCK OUT M-1 AND BLOCK PLATEN BEFORE OPENING ANY LINE.
ALMEDA FLUID POWER, INC.
HOUSTON, TEXAS
HYDRAULIC SCHEMATIC - 320 TON COMPRESSION PRESS P-4
CUSTOMER: CLINTON DRIVE RUBBER & SEAL
JOB 11-0437
DRAWN A. KAPLAN   05/17/2011
11-0437-H1
REV C
C
02/12/2024
ADDED TT-1, PT-1 TO PLC
BW
B
09/08/2016
F-1 WAS 25 MIC
AK
A
06/30/2011
AS BUILT
AK
0
05/17/2011
ISSUED FOR FABRICATION
AK
REV
DATE
DESCRIPTION
BY
```

## AFP\_press\_parts\_stock\_list\_2026-08-07.xlsx

[Open the file](inputs/AFP_press_parts_stock_list_2026-08-07.xlsx) · Excel workbook, 8 KB

**Sheet: Stock list**

| Almeda Fluid Power, Inc.: press and HPU parts, stock list |   |   |   |   |   |
|---|---|---|---|---|---|
| L. Jordan, Inside Sales, 08/07/2026. Lead is working days after PO. Stock ships next working day. |   |   |   |   |   |
| AFP part no. | Group | Description | Notes | On hand | Lead |
| ACC-01-30 | Accumulator | Bladder, 1 gal, 3,000 psi, ASME U stamp, buna bladder | 3/4 SAE. 7 dia x 18 H in. | 6 | Stock |
| ACC-02-30 | Accumulator | Bladder, 2.5 gal, 3,000 psi, ASME U stamp, buna bladder | 1-1/4 SAE. 9 dia x 22 H in. | 3 | Stock |
| ACC-05-30 | Accumulator | Bladder, 5 gal, 3,000 psi, ASME U stamp, buna bladder | 1-1/4 SAE. 9 dia x 34 H in. | 4 | Stock |
| ACC-10-30 | Accumulator | Bladder, 10 gal, 3,000 psi, ASME U stamp, buna bladder | 1-1/4 SAE. 9 dia x 56 H in. | 2 | Stock |
| ACC-15-30 | Accumulator | Bladder, 15 gal, 3,000 psi, ASME U stamp, buna bladder | 1-1/4 SAE. 9 dia x 79 H in. | 0 | 15 |
| ABR-09 | Accumulator | Floor stand, base bracket and clamps for 9 in. shell | 20 x 20 in. base. Adds 3 in. height | 5 | Stock |
| ASB-20-M | Accumulator | Safety block: shutoff, manual bleed, relief valve set 3,000 psi, gauge port | 1-1/4 SAE. Adds 6 in. height | 3 | Stock |
| ASB-20-E12 | Accumulator | Safety block: as ASB-20-M plus solenoid bleed, 120 VAC, normally open (opens on power loss) | 1-1/4 SAE. Adds 6 in. height | 2 | Stock |
| ACK-3K | Accumulator | Charging and gauging kit, 3,000 psi, hose to CGA 580 |   | 4 | Stock |
| N2B-HP | Accumulator | Nitrogen booster, rental, to 4,000 psi | Air driven | 1 | Stock |
| POC-12-3 | Check valve | Pilot-operated check, inline, 3/4 SAE, 25 GPM, 5,000 psi | Pilot ratio 3:1. Zero leak poppet | 4 | Stock |
| POC-20-3 | Check valve | Pilot-operated check, inline, 1-1/4 SAE, 60 GPM, 5,000 psi | Pilot ratio 3:1. Zero leak poppet | 2 | Stock |
| POC-20-3D | Check valve | Pilot-operated check with decompression poppet, inline, 1-1/4 SAE, 60 GPM, 5,000 psi | Pilot ratio 3:1 main, 12:1 decompression. Zero leak poppet. 25 psi at 31 GPM free flow | 2 | Stock |
| CKV-08 | Check valve | Inline check, 1/2 SAE, 12 GPM, 5,000 psi, 5 psi crack |   | 14 | Stock |
| D07-T-12 | Directional valve | D07, 3-position spring centered, tandem center (P to T, A and B blocked), 120 VAC | 90 psi P to T at 31 GPM | 3 | Stock |
| D07-O-12 | Directional valve | D07, 3-position spring centered, open center (P, A, B, T all open), 120 VAC | 60 psi P to T at 31 GPM | 1 | Stock |
| D07-F-12 | Directional valve | D07, 3-position spring centered, float center (P blocked, A and B to T), 120 VAC |   | 2 | Stock |
| D07-C-12 | Directional valve | D07, 3-position spring centered, closed center, 120 VAC |   | 3 | Stock |
| SV2-08-NO12 | Solenoid valve | 2-way poppet, normally open, 1/2 SAE, 12 GPM, 3,500 psi, 120 VAC | Zero leak when closed | 3 | Stock |
| SV2-08-NC12 | Solenoid valve | 2-way poppet, normally closed, 1/2 SAE, 12 GPM, 3,500 psi, 120 VAC | Zero leak when closed | 5 | Stock |
| RVC-12-35 | Relief valve | Direct acting cartridge, 5 GPM, 1,000 to 3,500 psi (as RV-1) | Not for continuous relieving | 9 | Stock |
| RVP-12-35 | Relief valve | Pilot operated, 3/4 SAE, 30 GPM, 500 to 3,500 psi, vent port |   | 2 | 5 |
| RVP-12-35V | Relief valve | Pilot operated, as RVP-12-35 with 120 VAC solenoid vent, normally open | 60 psi at 3 GPM vented | 0 | 12 |
| PTX-5K | Instrument | Pressure transducer, 0 to 5,000 psi, 4-20 mA, 1/4 NPT, 0.25 % | Same as PT-1 | 6 | Stock |
| PSW-3K | Instrument | Pressure switch, electronic, 0 to 3,000 psi, 2 outputs 24 VDC, adjustable hysteresis |   | 3 | Stock |
| PGG-25-5K | Instrument | Pressure gauge, 2-1/2 in., glycerin filled, 0 to 5,000 psi |   | 20 | Stock |
| ORF-KIT | Accessory | Orifice plug kit, 0.031 to 0.125 in. |   | 8 | Stock |
| FCV-04 | Accessory | Needle valve with lock, 1/4 NPT, 5,000 psi |   | 11 | Stock |
| PCP-03 | Pump | Pressure compensated piston pump, 3 GPM at 1765 RPM, 4,000 psi | 0.9 HP input at full deadhead, 2,800 psi. Case drain required | 0 | 60 |
| GPP-030 | Pump | Gear pump section, 3.0 GPM at 1765 RPM (as P-2) |   | 1 | Stock |
| AOC-15 | Cooler | Air-oil, fan driven, 1/4 HP, 150 BTU/hr-°F at 30 GPM | 300 psi max. 17 W x 14 D x 20 H in. | 2 | Stock |
| AOC-25 | Cooler | Air-oil, fan driven, 1/2 HP, 250 BTU/hr-°F at 30 GPM | 300 psi max. 22 W x 16 D x 24 H in. | 1 | Stock |
| AOC-40 | Cooler | Air-oil, fan driven, 1 HP, 400 BTU/hr-°F at 30 GPM | 300 psi max. 27 W x 18 D x 30 H in. | 0 | 10 |
| TBF-20 | Tube and fittings | 1-1/4 in. x 0.188 wall tube and SAE fitting set, 3,000 psi, shop bent | Up to 20 ft | 1 | 2 |
| TBF-04 | Tube and fittings | 1/4 in. x 0.049 wall tube and fitting set for pilot lines, 5,000 psi | Up to 20 ft | 4 | Stock |
| HSA-20 | Tube and fittings | Hose assembly, 1-1/4 in., 3,000 psi, made to length | Min bend radius 16.5 in. | 1 | 2 |
| OIL-46 | Fluid | ISO VG 46 AW, 55 gal drum |   | 12 | Stock |

## P-4\_HPU\_log\_2026-08-04\_to\_2026-08-06.csv

[Open the file](inputs/P-4_HPU_log_2026-08-04_to_2026-08-06.csv) · CSV table, 190 KB

| Timestamp | PLC\_Step | PT-1\_psi | TT-1\_Oil\_degF | TT-2\_Ambient\_degF | Motor\_kW | TS-1 |
|---|---|---|---|---|---|---|
| 08/04/2026 06:00 | 0-IDLE | 89 | 85.7 | 83.6 | 2.2 | OK |
| 08/04/2026 06:01 | 0-IDLE | 90 | 85.9 | 83.9 | 2.12 | OK |
| 08/04/2026 06:02 | 0-IDLE | 88 | 86.1 | 84.1 | 2.21 | OK |
| 08/04/2026 06:03 | 0-IDLE | 89 | 86.4 | 84.3 | 2.11 | OK |
| 08/04/2026 06:04 | 1-CLOSE | 300 | 86.1 | 84.0 | 5.45 | OK |
| 08/04/2026 06:05 | 3-CURE | 2818 | 86.9 | 84.4 | 6.11 | OK |
| 08/04/2026 06:06 | 3-CURE | 2825 | 87.4 | 84.2 | 6.14 | OK |
| 08/04/2026 06:07 | 3-CURE | 2809 | 88.3 | 83.6 | 6.15 | OK |
| 08/04/2026 06:08 | 3-CURE | 2816 | 89.0 | 83.9 | 6.17 | OK |
| 08/04/2026 06:09 | 3-CURE | 2815 | 89.4 | 83.5 | 6.1 | OK |
| 08/04/2026 06:10 | 3-CURE | 2822 | 90.1 | 84.0 | 6.19 | OK |
| 08/04/2026 06:11 | 3-CURE | 2818 | 90.7 | 84.1 | 6.17 | OK |
| 08/04/2026 06:12 | 3-CURE | 2818 | 91.5 | 84.2 | 6.19 | OK |
| 08/04/2026 06:13 | 3-CURE | 2821 | 92.0 | 84.0 | 6.1 | OK |
| 08/04/2026 06:14 | 3-CURE | 2798 | 92.4 | 84.3 | 6.12 | OK |
| 08/04/2026 06:15 | 3-CURE | 2828 | 93.2 | 84.2 | 6.13 | OK |
| 08/04/2026 06:16 | 3-CURE | 2819 | 93.9 | 84.2 | 6.14 | OK |
| 08/04/2026 06:17 | 3-CURE | 2811 | 94.3 | 83.9 | 6.15 | OK |
| 08/04/2026 06:18 | 3-CURE | 2802 | 94.9 | 84.0 | 6.18 | OK |
| 08/04/2026 06:19 | 4-OPEN | 97 | 95.3 | 83.9 | 2.22 | OK |
| 08/04/2026 06:20 | 0-IDLE | 90 | 95.2 | 83.8 | 2.14 | OK |
| 08/04/2026 06:21 | 0-IDLE | 94 | 95.4 | 84.2 | 2.12 | OK |
| 08/04/2026 06:22 | 0-IDLE | 88 | 95.6 | 84.3 | 2.13 | OK |
| 08/04/2026 06:23 | 1-CLOSE | 300 | 95.8 | 84.0 | 5.39 | OK |
| 08/04/2026 06:24 | 3-CURE | 2818 | 96.1 | 83.9 | 6.08 | OK |
| 08/04/2026 06:25 | 3-CURE | 2817 | 96.6 | 84.2 | 6.16 | OK |
| 08/04/2026 06:26 | 3-CURE | 2816 | 97.4 | 84.1 | 6.12 | OK |
| 08/04/2026 06:27 | 3-CURE | 2810 | 97.8 | 84.0 | 6.13 | OK |
| 08/04/2026 06:28 | 3-CURE | 2810 | 98.4 | 83.9 | 6.09 | OK |
| 08/04/2026 06:29 | 3-CURE | 2807 | 99.0 | 84.1 | 6.19 | OK |
| 08/04/2026 06:30 | 3-CURE | 2809 | 99.4 | 83.9 | 6.15 | OK |
| 08/04/2026 06:31 | 3-CURE | 2812 | 100.2 | 84.3 | 6.07 | OK |
| 08/04/2026 06:32 | 3-CURE | 2800 | 100.8 | 84.3 | 6.05 | OK |
| 08/04/2026 06:33 | 3-CURE | 2798 | 101.3 | 84.4 | 6.13 | OK |
| 08/04/2026 06:34 | 3-CURE | 2810 | 101.7 | 84.1 | 6.13 | OK |
| 08/04/2026 06:35 | 3-CURE | 2811 | 102.2 | 84.1 | 6.11 | OK |
| 08/04/2026 06:36 | 3-CURE | 2817 | 102.8 | 84.0 | 6.15 | OK |
| 08/04/2026 06:37 | 3-CURE | 2810 | 103.3 | 83.8 | 6.12 | OK |
| 08/04/2026 06:38 | 0-IDLE | 88 | 103.5 | 84.3 | 2.17 | OK |
| 08/04/2026 06:39 | 0-IDLE | 92 | 103.3 | 84.1 | 2.18 | OK |
| 08/04/2026 06:40 | 0-IDLE | 91 | 103.2 | 83.9 | 2.14 | OK |
| 08/04/2026 06:41 | 0-IDLE | 91 | 103.3 | 84.0 | 2.11 | OK |
| 08/04/2026 06:42 | 2-BUILD | 1595 | 103.6 | 84.0 | 4.22 | OK |
| 08/04/2026 06:43 | 3-CURE | 2805 | 104.0 | 84.2 | 6.1 | OK |
| 08/04/2026 06:44 | 3-CURE | 2812 | 104.9 | 84.1 | 6.15 | OK |
| 08/04/2026 06:45 | 3-CURE | 2818 | 105.1 | 83.9 | 6.18 | OK |
| 08/04/2026 06:46 | 3-CURE | 2810 | 105.6 | 83.7 | 6.15 | OK |
| 08/04/2026 06:47 | 3-CURE | 2808 | 106.3 | 84.3 | 6.13 | OK |
| 08/04/2026 06:48 | 3-CURE | 2810 | 106.5 | 84.4 | 6.11 | OK |
| 08/04/2026 06:49 | 3-CURE | 2804 | 106.9 | 84.2 | 6.12 | OK |
| 08/04/2026 06:50 | 3-CURE | 2809 | 107.4 | 84.7 | 6.15 | OK |
| 08/04/2026 06:51 | 3-CURE | 2807 | 107.9 | 84.3 | 6.13 | OK |
| 08/04/2026 06:52 | 3-CURE | 2803 | 108.4 | 84.1 | 6.08 | OK |
| 08/04/2026 06:53 | 3-CURE | 2803 | 108.9 | 84.2 | 6.16 | OK |
| 08/04/2026 06:54 | 3-CURE | 2812 | 109.0 | 84.5 | 6.12 | OK |
| 08/04/2026 06:55 | 3-CURE | 2795 | 109.9 | 84.3 | 6.1 | OK |
| 08/04/2026 06:56 | 3-CURE | 2798 | 110.1 | 84.2 | 6.15 | OK |
| 08/04/2026 06:57 | 0-IDLE | 93 | 110.2 | 84.1 | 2.15 | OK |
| 08/04/2026 06:58 | 0-IDLE | 89 | 110.3 | 84.3 | 2.15 | OK |

… (4,261 more rows in the original file)

## P-4\_site\_record\_2026-08-07.docx

[Open the file](inputs/P-4_site_record_2026-08-07.docx) · Word document, 38 KB

#### Press P-4 Hydraulic Unit: Site Record and Requirements

Clinton Drive Rubber & Seal, Houston plant, Press Room 2  
Prepared by Reggie Dean, Maintenance Lead, 08/07/2026. Reviewed by Opal Ivanova, 08/10/2026.

##### 1. Leak-down test, 08/07/2026

Mold closed on the empty steel mold, ram 12.0 in. off bottom, pumped to 2,800 psi. HV-1 closed, motor off. Calibrated test gauge at TP-1 (cal. due 02/2027). Oil at 118 °F. There is 18 in. of 1-1/4 sch 160 between HV-1 and the ram. No visible weep at the ram packing, which was replaced in May.

| **Time, s**   | **0** | **15** | **30** | **45** | **60** | **90** | **120** |
|---------------|-------|--------|--------|--------|--------|--------|---------|
| Pressure, psi | 2,800 | 2,760  | 2,720  | 2,680  | 2,640  | 2,565  | 2,490   |

Same test with HV-1 open and DV-1 centered, so the valve is in the circuit: 2,800 psi to 2,000 psi in 64 s.

##### 2. Process limits (M. Wilson, Quality)

| **Part family**              | **Cure, min** | **Cure pressure at ram, psi** | **Since**                  |
|------------------------------|---------------|-------------------------------|----------------------------|
| CD-7714 packer element, HNBR | 14            | 2,650 to 2,850                | 05/2025                    |
| CD-7720 packer element, HNBR | 18            | 2,650 to 2,850                | 11/2025                    |
| CD-3300 series pads, NBR     | 4 to 5        | 2,600 to 2,900                | moved to Press P-6 05/2025 |

If pressure leaves the range at any time during cure the mold load is scrapped. Press time outside the cure is now about 5 min per cycle (load, close, build, open). The cycle may grow by no more than 30 s.

##### 3. What the modification has to meet

- Oil no hotter than 135 °F in steady running at 102 °F ambient, the highest we have recorded beside the unit, on either packer element.

- Cure pressure inside the limits above for the full cure, on either part.

- No change to the ram, platens, reservoir or motor.

- With the press locked out, no stored pressure left anywhere on the machine. E-stop must not let the platen drop.

- TS-1 stays in service as it is set now.

- Work done in one outage: Saturday 09/05/2026 06:00 to Monday 09/07/2026 18:00.

##### 4. Site conditions

| **Item**               | **Condition**                                                                                                                                             |
|------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| Cooling water          | None in Press Room 2                                                                                                                                      |
| Free floor space       | One spot beside the unit, 24 x 24 in., 60 in. clear to the duct above                                                                                     |
| PLC spare points       | 2 relay outputs (120 VAC), 2 discrete inputs (24 VDC), 1 analog input (4-20 mA). Program changes are made by Darnell Romero, our controls tech.           |
| Data log               | TT-2 is the ambient sensor, 3 ft from the reservoir. Motor_kW is true input power at the starter. One sample per minute.                                  |
| Ran during the log     | 08/04 and 08/05: CD-7714. 08/06: CD-7720. Shifts 06:00 to 22:00.                                                                                          |
| Nitrogen               | Dry nitrogen bottles and regulator on site, 2,640 psi full                                                                                                |
| Other proposal in hand | Fan-driven air-oil cooler in the return line ahead of F-1, rated 150 BTU/hr per °F (oil in to air in) at 30 GPM, 1/2 HP fan. No other change to the unit. |

## P-4\_work\_orders\_2025-2026.xlsx

[Open the file](inputs/P-4_work_orders_2025-2026.xlsx) · Excel workbook, 7 KB

**Sheet: P-4 WO**

| Work order history: Press P-4 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Clinton Drive Rubber &amp; Seal. CMMS export 08/10/2026. CM = C. Marquez, DR = D. Romero, RD = R. Dean |   |   |   |   |   |   |   |
| Date | WO | Type | Asset | Work done | By | Hours | Mold loads scrapped |
| 2025-01-14 | 25-0061 | PM | P-4 HPU | Quarterly PM. Oil sample OK. F-1 element changed. | CM | 2 | 0 |
| 2025-03-20 | 25-0288 | CORR | P-4 HPU | LS-1 bracket loose, retightened. | DR | 0.5 | 0 |
| 2025-04-15 | 25-0367 | PM | P-4 HPU | Quarterly PM. Oil topped 3 gal. | CM | 2 | 0 |
| 2025-05-12 | 25-0455 | PROD | P-4 HPU | CD-7714 moved to P-4, 14 min cure. 3300 pads to Press P-6. | RD | 3 | 0 |
| 2025-06-18 | 25-0583 | CORR | P-4 HPU | Tripped TS-1 15:40. Let cool, reset. Level OK. | CM | 1.5 | 1 |
| 2025-06-24 | 25-0601 | CORR | P-4 HPU | TS-1 trip again. Cleaned reservoir top and sides. | CM | 2 | 1 |
| 2025-07-09 | 25-0655 | CORR | P-4 HPU | TS-1 trip x2. Checked switch against thermometer, reads 155 at 155. | RD | 3 | 2 |
| 2025-07-22 | 25-0698 | CORR | P-4 HPU | Cure pressure dropping to 2600 hot. RV-1 seat cut. New cartridge, set 2800. | CM | 3 | 2 |
| 2025-07-23 | 25-0704 | PM | P-4 HPU | Quarterly PM. F-1 element changed. Oil changed, 120 gal VG 46. | CM | 5 | 0 |
| 2025-08-06 | 25-0752 | CORR | P-4 HPU | TS-1 trip. Pedestal fan set on reservoir. | DR | 1 | 1 |
| 2025-08-19 | 25-0790 | CORR | P-4 HPU | TS-1 trip x2, fan running. | CM | 2 | 2 |
| 2025-09-04 | 25-0849 | CORR | P-4 HPU | TS-1 trip 16:10. | CM | 1.5 | 1 |
| 2025-10-16 | 25-0981 | PM | P-4 HPU | Quarterly PM. Fan removed, in the way of the fork truck. | CM | 2 | 0 |
| 2025-11-10 | 25-1066 | PROD | P-4 HPU | CD-7720 first article on P-4, 18 min cure. | RD | 4 | 0 |
| 2025-12-03 | 25-1139 | CORR | P-4 HPU | Cure pressure hunting 2550-2750. RV-1 cartridge replaced, seat wire drawn. Set 2800. | CM | 3 | 3 |
| 2026-01-15 | 26-0049 | PM | P-4 HPU | Quarterly PM. F-1 element changed. Oil sample: visc 42.8 cSt @ 40C, ISO 18/16/13. | CM | 2 | 0 |
| 2026-04-09 | 26-0341 | CORR | P-4 HPU | RV-1 noisy, pressure low end of cure. Cartridge replaced. Old one same wear as last 2. | CM | 3 | 1 |
| 2026-04-16 | 26-0366 | PM | P-4 HPU | Quarterly PM. | CM | 2 | 0 |
| 2026-05-21 | 26-0487 | CORR | P-4 HPU | Ram packing weeping. New packing set. | CM | 9 | 0 |
| 2026-06-11 | 26-0559 | CORR | P-4 HPU | TS-1 trip 15:20. | CM | 1.5 | 1 |
| 2026-06-30 | 26-0621 | CORR | P-4 HPU | TS-1 trip x2. | DR | 2 | 2 |
| 2026-07-14 | 26-0668 | CORR | P-4 HPU | TS-1 trip x2. Pump P-2 output checked 3.0 GPM at 2800, pump OK. UV-1 opens at 500. | RD | 4 | 2 |
| 2026-07-21 | 26-0690 | PM | P-4 HPU | Quarterly PM. F-1 element changed. Oil sample OK. | CM | 2 | 0 |
| 2026-07-27 | 26-0707 | CORR | P-4 HPU | RV-1 cartridge replaced, 4th since last July. Set 2800. | CM | 3 | 1 |
| 2026-08-04 | 26-0733 | CORR | P-4 HPU | TS-1 trip 15:02. | CM | 1 | 1 |
| 2026-08-05 | 26-0738 | CORR | P-4 HPU | TS-1 trip 14:28 and 19:24. | CM | 2 | 2 |
| 2026-08-06 | 26-0744 | CORR | P-4 HPU | TS-1 trip 13:47, 17:21, 21:45. | CM | 2.5 | 3 |
