# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Brandywine\_quote\_BT-26-0118\_VM-3.pdf

[Open the file](inputs/Brandywine_quote_BT-26-0118_VM-3.pdf) · PDF, 3 KB

```
BRANDYWINE TELEMETRY INC.
West Chester, PA
Quotation
BT-26-0118
Date
January 22, 2026. Valid 60 days
To
Nadia Richardson, Callowhill Steam Company, Philadelphia, PA
From
Gregory Gibson, Sales
Subject
VM-3 vault monitors to replace VM-2
Line
Description
Qty
Unit
Total
1
VM-3-24 vault monitor, 24 VDC, with radio. Two 4-20 mA inputs,
one 24 VDC valve output
40
$1,710.00
$68,400.00
2
Option XT: extended temperature, per unit
40
$285.00
$11,400.00
3
Adapter plate, VM-2 hole pattern, per unit
40
$38.00
$1,520.00
Total, lines 1 to 3
$81,320.00
Specifications
Input
18 to 32 VDC, 6 W max.
Operating ambient
-20 to +60 C standard. -20 to +75 C with option XT
Enclosure
NEMA 4X, board coated
Radio
Same gateway as VM-2, new firmware load needed at gateway (no charge)
Warranty
24 months
Terms
Delivery 16 to 18 weeks after order. Net 30. FOB West Chester. Installation by others. Minimum order 10 units. The
VM-2 was discontinued December 31, 2023 and is no longer repaired by us.
Gregory Gibson
Brandywine Telemetry Inc.
```

## Candidate\_parts\_and\_shop\_rates.xlsx

[Open the file](inputs/Candidate_parts_and_shop_rates.xlsx) · Excel workbook, 9 KB

**Sheet: Candidate parts**

| Candidate parts for VM-2 board PCA-2140 (data from makers' sheets) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| S. Bennett, Aramingo Instrument &amp; Electronics, 02/05/2026. Prices are selling prices, good through 03/31/2026. |   |   |   |   |   |   |   |   |
| For | AIE stock no. | Part | Ratings | Package (mm) | Unit \$ 1-24 | Unit \$ 25+ | Lead time | Remarks |
| U1 | 24-0005 | LM7805CT linear, 5 V 1 A, TO-220 (present part) | Vin abs. max 35 V. Iq 5 mA. Tj 125C max operating, shutdown typ. 150C. Rth j-c 5 C/W | TO-220 | 0.95 | 0.95 | Stock |   |
| HS1 | 41-0030 | Heatsink, TO-220 vert, 5.1 C/W |   | 42 x 25 mm, 38 mm tall | 2.85 | 2.85 | Stock | Fits 24-0005 |
| U1 | 24-0210 | Switching regulator module, 5 V 1 A | Vin 7-28 V, abs. max 30 V. Eff. 88% at 24 V. Full load to 70C, then derate to zero at 95C. Ripple 60 mVp-p | 3-pin SIP, 78xx pinout, 11.6 x 8.5, 10.4 mm tall | 6.4 | 5.75 | Stock | No heatsink. 22 uF min. at input |
| U1 | 24-0214 | Switching regulator module, 5 V 1 A | Vin 7-36 V, abs. max 40 V. Eff. 87% at 24 V. Full load to 70C, then derate to zero at 95C. Ripple 50 mVp-p | 3-pin SIP, 78xx pinout, 11.6 x 8.5, 10.4 mm tall | 8.95 | 8.1 | Stock | No heatsink. 22 uF min. at input |
| U1 | 24-0220 | Switching regulator module, 5 V 0.5 A | Vin 9-72 V, abs. max 80 V. Eff. 84% at 24 V, 0.2 A. Full load to 75C, then derate to half load at 90C. Ripple 50 mVp-p | 3-pin SIP, 78xx pinout, 11.5 x 8.5, 17.5 mm tall | 14.4 | 12.9 | 2 weeks | No heatsink. 22 uF min. at input |
| U1 | 24-0305 | Isolated DC-DC brick, 5 V 2 A | Vin 18-75 V. Eff. 86%. Case to 100C | 25 x 25 mm, 5 pins, 10 mm tall | 34.5 | 31 | 6 weeks | Not 78xx pinout |
| C1 | 14-0210 | 1000 uF 35 V, 105C, 2000 h (present part) | Tol. +/-20% | 12.5 x 20, LS 5.0 | 0.62 | 0.62 | Stock |   |
| C1 | 14-0215 | 1000 uF 50 V, 105C, 2000 h | Tol. +/-20% | 12.5 x 25, LS 5.0 | 0.98 | 0.9 | Stock |   |
| C1 | 14-0242 | 1000 uF 50 V, 105C, 10000 h | Tol. +/-20% | 16 x 25, LS 7.5 | 2.35 | 2.1 | 3 weeks |   |
| C1 | 14-0238 | 470 uF 50 V, 105C, 10000 h | Tol. +/-20% | 12.5 x 20, LS 5.0 | 1.65 | 1.48 | Stock |   |
| C1 | 14-0251 | 470 uF 35 V, 125C, 4000 h | Tol. +/-20% | 12.5 x 20, LS 5.0 | 3.1 | 2.85 | 3 weeks |   |
| C2 | 14-0155 | 100 uF 16 V, 105C, 2000 h (present part) | Tol. +/-20% | 6.3 x 11, LS 2.5 | 0.21 | 0.21 | Stock |   |
| C2 | 14-0162 | 100 uF 25 V, 105C, 5000 h | Tol. +/-20% | 6.3 x 11, LS 2.5 | 0.42 | 0.38 | Stock |   |
| D2 | 21-0124 | SMBJ24A (present part) | Standoff 24.0 V. Breakdown 26.7-29.5 V at 1 mA. Clamp 38.9 V at 15.4 A | SMB | 0.42 | 0.42 | Stock | All SMBJ: 600 W 10/1000 us, tempco +0.1%/C |
| D2 | 21-0126 | SMBJ26A | Standoff 26.0 V. Breakdown 28.9-31.9 V at 1 mA. Clamp 42.1 V at 14.3 A | SMB | 0.42 | 0.42 | Stock |   |
| D2 | 21-0128 | SMBJ28A | Standoff 28.0 V. Breakdown 31.1-34.4 V at 1 mA. Clamp 45.4 V at 13.2 A | SMB | 0.42 | 0.42 | Stock |   |
| D2 | 21-0130 | SMBJ30A | Standoff 30.0 V. Breakdown 33.3-36.8 V at 1 mA. Clamp 48.4 V at 12.4 A | SMB | 0.42 | 0.42 | Stock |   |
| D2 | 21-0133 | SMBJ33A | Standoff 33.0 V. Breakdown 36.7-40.6 V at 1 mA. Clamp 53.3 V at 11.3 A | SMB | 0.42 | 0.42 | Stock |   |
| K1 | 26-0005 | Relay SPDT, 5 V 125 ohm coil (present part) | Contact 10 A 30 VDC resistive, 3 A inductive (L/R 7 ms). 70C max ambient. Flux-proof, not sealed | Sugar cube, 5-pin | 2.6 | 2.6 | Stock |   |
| K1 | 26-0008 | Relay SPDT, 5 V 125 ohm coil, sealed | Contact 10 A 30 VDC resistive, 3 A inductive (L/R 7 ms). 85C max ambient. Sealed, washable | Sugar cube, 5-pin, same pins as 26-0005 | 4.2 | 3.85 | Stock | Can be coated over |
| Valve output | 21-0007 | Diode 1N4007, 1 A 1000 V | 30 A surge | DO-41 axial | 0.09 | 0.09 | Stock |   |
| Valve output | 29-0012 | RC snubber, 100 ohm + 0.1 uF, 250 VAC |   | Radial, LS 15 | 1.35 | 1.35 | Stock |   |
| Valve output | 29-0021 | MOV, 130 VAC, 14 mm | Clamp 340 V | Radial, LS 7.5 | 0.48 | 0.48 | Stock |   |
| Board | 80-0011 | Conformal coat, acrylic (type AR), spray, incl. masking | -65 to +125C |   | 9.5 | 9.5 | In house | Per board, labor included |
| Board | 80-0014 | Conformal coat, silicone (type SR), dip, incl. masking | -65 to +200C |   | 14 | 14 | In house | Per board, labor included |

**Sheet: Shop rates**

| Shop rates, job for Callowhill Steam (customer 0417), 2026 |   |   |
|---|---|---|
| Item | Rate | Unit |
| Bench labor | 92 | \$ per hour |
| Receive, clean, inspect, functional test, pack | 0.6 | hours per board |
| Remove and replace one part (heatsink goes with U1) | 0.1 | hours per part |
| Remove old part only, nothing refitted | 0.05 | hours per part |
| Add one part that has no footprint | 0.15 | hours per part |
| Corrosion clean and trace repair, when needed | 0.5 | hours per board |
| Burn-in, 24 h powered at 65C | 12 | \$ per board |
| One-time: first article check, drawing and BOM update to new revision | 1150 | \$ per job |
| Freight | 0 | customer pickup |
| Standard turnaround, batch of up to 12, parts in hand | 5 | working days |

## PCA-2140\_RevC\_BOM.xlsx

[Open the file](inputs/PCA-2140_RevC_BOM.xlsx) · Excel workbook, 7 KB

**Sheet: BOM Rev C**

| BILL OF MATERIAL |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Assembly: PCA-2140   VM-2 vault monitor board |   |   |   |   |   |   |   |
| Revision: C    Date: 08/02/2022    Source: Brandywine Telemetry Inc. (AIE stock numbers and prices added 01/2026, S. Bennett) |   |   |   |   |   |   |   |
| Item | Ref des | Qty | Description | Brandywine P/N | AIE stock no. | Unit \$ (AIE) | Notes |
| 1 | C1 | 1 | CAP, ALUM ELEC, 1000 uF 35 V, 105C, 2000 h, RADIAL 12.5 x 20, LS 5.0 | BT-2103-1035 | 14-0210 | 0.62 |   |
| 2 | C2 | 1 | CAP, ALUM ELEC, 100 uF 16 V, 105C, 2000 h, RADIAL 6.3 x 11, LS 2.5 | BT-2103-0116 | 14-0155 | 0.21 |   |
| 3 | C3,C4,C5,C6 | 4 | CAP, CER, 0.1 uF 50 V X7R, 0805 | BT-2101-0104 | 14-0031 | 0.02 |   |
| 4 | D1 | 1 | DIODE, 1N4007, 1 A 1000 V, DO-41 | BT-3001-4007 | 21-0007 | 0.09 |   |
| 5 | D2 | 1 | TVS, SMBJ24A, 600 W UNI, SMB | BT-3010-0024 | 21-0124 | 0.42 |   |
| 6 | D3 | 1 | DIODE, 1N4148W, SOD-123 | BT-3001-4148 | 21-0011 | 0.04 |   |
| 7 | F1 | 1 | FUSE, 2 A 250 V SLO-BLO, 5 x 20, W/ CLIPS | BT-5001-0200 | 33-0020 | 0.35 |   |
| 8 | HS1 | 1 | HEATSINK, CLIP-ON, TO-220 VERT, 10.4 C/W | BT-6002-0011 | 41-0011 | 0.58 | Fit with grease |
| 9 | J1 | 1 | TERMINAL BLOCK, 3-POS, 5.08 mm | BT-4001-0003 | 30-0103 | 0.74 |   |
| 10 | J2 | 1 | TERMINAL BLOCK, 4-POS, 5.08 mm | BT-4001-0004 | 30-0104 | 0.96 |   |
| 11 | J3 | 1 | TERMINAL BLOCK, 2-POS, 5.08 mm | BT-4001-0002 | 30-0102 | 0.52 |   |
| 12 | J4 | 1 | SOCKET, 2 x 10, 2.54 mm | BT-4005-0020 | 30-0220 | 1.15 |   |
| 13 | K1 | 1 | RELAY, SPDT, 5 V 125 OHM COIL, 10 A 30 VDC, FLUX-PROOF, 70C MAX AMB. | BT-5101-0005 | 26-0005 | 2.6 |   |
| 14 | LED1 | 1 | LED, GREEN, 3 mm | BT-3101-0001 | 21-0301 | 0.06 |   |
| 15 | M1 | 1 | MODULE, CPU / RADIO, VM-2 | BT-9001-0002 | (customer) |   | Not repaired by AIE. Moves with board |
| 16 | Q1 | 1 | TRANSISTOR, NPN, MMBT2222A, SOT-23 | BT-3201-2222 | 22-0022 | 0.05 |   |
| 17 | R1,R3,R5 | 3 | RES, 1 K 1% 1/4 W, 1206 | BT-1001-1001 | 11-1001 | 0.01 |   |
| 18 | R2,R4 | 2 | RES, 200 OHM 0.1% 25 ppm 1/4 W, 1206 | BT-1005-2000 | 11-5200 | 0.48 |   |
| 19 | R7 | 1 | RES, 1 K 1% 1/4 W, 1206 | BT-1001-1001 | 11-1001 | 0.01 | R6 not used |
| 20 | U1 | 1 | REGULATOR, LINEAR, LM7805CT, 5 V 1 A, TO-220 | BT-3301-7805 | 24-0005 | 0.95 |   |
| 21 | PCB | 1 | PCB, PCA-2140 REV C, 2-LAYER FR4, 120 x 90 mm | BT-7001-2140 | - |   |   |

## PCA-2140\_RevC\_schematic.pdf

[Open the file](inputs/PCA-2140_RevC_schematic.pdf) · PDF, 44 KB

```
--- page 1 of 2 ---
BRANDYWINE TELEMETRY INC.
West Chester, PA
VM-2 VAULT MONITOR - POWER, VALVE OUTPUT, 4-20 mA INPUTS
DWG  PCA-2140
REV  C
SHEET 1 OF 2
DRN  RLH   14 JUN 2021
APP  GG    02 AUG 2022
J1
24 VDC IN
1
+24
2
0V
3
SHLD
F1
2A SLO-BLO 5x20
+24F
D2
SMBJ24A
D1
1N4007
+VIN
+
C1
1000uF
35V 105C
C3
0.1uF
U1
LM7805CT
1 IN
OUT 3
2 GND
HS1 clip-on heatsink, TO-220 vert.
+5V
+
C2
100uF
16V 105C
C4
0.1uF
R7 1K
GRN
K1-A
N.O.
J3
1  VALVE +
2  VALVE -
24 VDC
EJECTOR
VALVE
M1
CPU / RADIO MODULE
(plugs on at J4)
+5V
GND
VALVE_ON
AIN1 (0-4.096V)
AIN2 (0-4.096V)
R1 1K
Q1  MMBT2222A
K1 coil 5V 125R
+5V
D3 1N4148
4-20 mA IN
J2
1 LEVEL+
2 LEVEL-
R2 200R
0.1%
R3 1K
C5 0.1uF
AIN1
3 TEMP+
4 TEMP-
R4 200R
0.1%
R5 1K
C6 0.1uF
AIN2
AIN1
AIN2
NOTES, UNLESS OTHERWISE SPECIFIED:
1.  RESISTORS 1/4 W 1%.  UNMARKED CAPACITORS X7R 50 V.
2.  4-20 mA TRANSMITTERS ARE POWERED AT THE STREET CABINET, NOT FROM THIS BOARD.
3.  M1 SUPPLY LIMITS: 5.0 V +/-5 %, RIPPLE 100 mVp-p MAX.
4.  K1 IS A 5 V COIL SPDT RELAY; N.C. CONTACT NOT USED.
5.  NO CONFORMAL COATING ON THIS ASSEMBLY.
LED1

--- page 2 of 2 ---
BRANDYWINE TELEMETRY INC.
West Chester, PA
VM-2 VAULT MONITOR - COMPONENT PLACEMENT AND HEIGHT LIMITS
DWG  PCA-2140
REV  C
SHEET 2 OF 2
DRN  RLH   14 JUN 2021
APP  GG    02 AUG 2022
J1
J2
F1
D2
D1
C1
U1
HS1
C2
K1
Q1
R2
R4
J3
HEIGHT LIMIT 23 mm ABOVE BOARD
M1 TRAY OVER
J4 / M1
module footprint
120.0 mm
90.0 mm
C1 can to HS1 fin: 3.5 mm
COMPONENT SIDE
FOOTPRINTS
C1
radial, 5.0 mm lead spacing, 13.0 mm max can dia.
C2
radial, 2.5 mm lead spacing, 6.5 mm max can dia.
U1
3-pin in-line, 2.54 mm pitch, vertical
pin 1 IN, pin 2 GND, pin 3 OUT
10 mm clear front and back with HS1 off
K1
SPDT "sugar cube", 5-pin, 19 x 15.5 mm
D1
axial, 10.16 mm lead spread
D2
SMB (DO-214AA), cathode to +24F
J3
2-pos. terminal, 5.08 mm pitch;
pads open on solder side,
3 mm clear under board
HEIGHT
Dashed area: 23 mm max. above board.
Elsewhere: 30 mm max. to lid.
Enclosure: NEMA 4X polycarbonate,
160 x 120 x 75 mm, sealed, no vents.
```

## VM-2\_bench\_notes\_2026-02-04.docx

[Open the file](inputs/VM-2_bench_notes_2026-02-04.docx) · Word document, 37 KB

#### VM-2 bench measurements

Aramingo Instrument & Electronics, Aramingo Ave., Philadelphia  
Tech: Igor Ford Dates: 02/02 to 02/04/2026 Customer: 0417 Callowhill Steam  
Board: PCA-2140 Rev C

##### 1. Temperatures

Unit VM2-0316 with a new C1 fitted for the test (taken out again after). In its own box, lid on, gland plugged. 24 h soak, room held at 25.0 C. Input 27.4 V at J1. Radio on normal schedule. Relay off. Type K thermocouples, meter cal due 08/2026.

| Point                     | Reading, C |
|---------------------------|------------|
| Room air, 150 mm from box | 25.0       |
| Air inside box, above M1  | 42.0       |
| C1 can, side facing HS1   | 49.0       |
| C2 can                    | 46.5       |
| K1 case                   | 43.5       |
| U1 tab                    | 85.0       |
| D1 body                   | 47.0       |

##### 2. Currents and voltages (same setup)

| Item                            | Reading                                                |
|---------------------------------|--------------------------------------------------------|
| Input current at J1, relay off  | 190 mA                                                 |
| +5V rail current, relay off     | 185 mA average, 230 mA peak during radio burst (80 ms) |
| +5V rail current added by K1 on | 40 mA                                                  |
| D1 drop                         | 0.75 V                                                 |
| +VIN at U1 pin 1                | 26.65 V                                                |
| +5V rail                        | 5.02 V, ripple 4 mVp-p                                 |

All of the +5V load is on the board or in M1, so it all ends up as heat in the box.

##### 3. TVS parts

Pulled D2 from six boards on the shelf that came in for other faults. Tested out of circuit at 25 C. Supply limited at 100 mA.

| D2 from  | Breakdown at 1 mA | Current at 27.4 V | Current at 28.8 V |
|----------|-------------------|-------------------|-------------------|
| VM2-0316 | 26.9 V            | 100 mA (limit)    | 100 mA (limit)    |
| VM2-0325 | 27.3 V            | 14 mA             | 100 mA (limit)    |
| VM2-0324 | 27.7 V            | 0.1 mA            | 100 mA (limit)    |
| VM2-0335 | 28.1 V            | less than 0.01 mA | 100 mA (limit)    |
| VM2-0302 | 28.6 V            | less than 0.01 mA | 41 mA             |
| VM2-0339 | 29.1 V            | less than 0.01 mA | 0.2 mA            |

##### 4. Valve output

Customer lent us one ejector pilot valve. Coil measures 30 ohm, 0.96 H with the plunger in. Ran it from J3 at 27.4 V. At each opening of K1 the contact arcs, visible with the cover off, and the voltage across it goes past the 400 V range of the probe. The coil drops out when current falls under about 0.15 A.

##### 5. Other

- Light corrosion or residue near J2 on 5 of the 11 shelf boards. None has an open trace. VM2-0325 and VM2-0335 are the worst and need the corrosion clean. The other three come up with the normal clean.

- C1 on boards that have run over a year: can top is darker on the side next to HS1.

- Copper and pads at U1, C1, K1 and D2 are good on all 11 boards. They will take one more rework without trouble.

- M1 modules all pass test on a bench supply.

## VM-2\_repair\_log\_2024-2026.xlsx

[Open the file](inputs/VM-2_repair_log_2024-2026.xlsx) · Excel workbook, 13 KB

**Sheet: VM-2 repairs**

| Aramingo Instrument &amp; Electronics - repair log, customer 0417 Callowhill Steam |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Unit: Brandywine VM-2 vault monitor (board PCA-2140 Rev C). Received 02/01/2024 through 01/31/2026. Exported 02/04/2026 I. Ford |   |   |   |   |   |   |   |   |   |   |   |   |   |
| RMA | Received | Unit S/N | Vault | Installed in this vault | Failed | Customer complaint | Bench finding | Part(s) failed | C1 age at failure (months) | Bench hrs | Invoice \$ | Shipped back | Status |
| R24-0025 | 2024-02-14 | VM2-0337 | V-23 | 2023-12-10 | 2024-02-13 | Valve stayed on, steam running to ejector | K1 contact welded, freed when tapped. Heavy pitting. | K1 | 10.9 | 0.7 | 67 | 2024-03-06 | Closed |
| R24-0033 | 2024-04-03 | VM2-0323 | V-11 | 2024-01-16 | 2024-04-01 | Offline, new fuse blew right away | D2 cracked/shorted, F1 open. Rest of board OK. | D2, F1 | 14.6 | 0.8 | 74.37 | 2024-04-15 | Closed |
| R24-0040 | 2024-04-08 | VM2-0325 | V-25 | 2023-01-21 | 2024-04-01 | Dead, no LED | D2 shorted, F1 open. | D2, F1 | 14.3 | 0.8 | 74.37 | 2024-04-29 | Closed |
| R24-0044 | 2024-04-08 | VM2-0326 | V-26 | 2023-01-25 | 2024-04-03 | Dead. F1 open in field | D2 cracked/shorted, F1 open. Rest of board OK. | D2, F1 | 14.3 | 0.8 | 74.37 | 2024-05-01 | Closed |
| R24-0052 | 2024-04-08 | VM2-0336 | V-36 | 2023-03-13 | 2024-04-03 | Dead, no LED | D2 shorted and scorched, F1 open. | D2, F1 | 12.7 | 0.8 | 74.37 | 2024-04-30 | Closed |
| R24-0059 | 2024-04-22 | VM2-0314 | V-14 | 2022-12-01 | 2024-04-17 | Reboots when ejector valve opens | C1 end vent open, dried out: 530 uF, ESR 5.2 ohm. Board browned around HS1. | C1 | 16.5 | 0.7 | 65.02 | 2024-05-02 | Closed |
| R24-0063 | 2024-05-17 | VM2-0319 | V-19 | 2022-12-24 | 2024-05-13 | No comms. Power LED dim/flickering | C1 low cap / high ESR: 310 uF, ESR 5.0 ohm. | C1 | 16.6 | 0.7 | 65.02 | 2024-06-03 | Closed |
| R24-0068 | 2024-05-20 | VM2-0301 | V-01 | 2022-10-03 | 2024-05-15 | Valve will not open, unit online | K1 N.O. contact burned away. | K1 | 19.4 | 0.7 | 67 | 2024-06-10 | Closed |
| R24-0075 | 2024-06-06 | VM2-0305 | V-05 | 2022-10-21 | 2024-06-05 | Valve works on and off | K1 contact welded, freed when tapped. Heavy pitting. | K1 | 19.5 | 0.7 | 67 | 2024-06-20 | Closed |
| R24-0081 | 2024-07-01 | VM2-0309 | V-09 | 2022-11-08 | 2024-06-26 | Drops offline several times a day | C1 end vent open, dried out: 610 uF, ESR 3.4 ohm. | C1 | 19.6 | 0.7 | 65.02 | 2024-07-22 | Closed |
| R24-0084 | 2024-07-01 | VM2-0320 | V-20 | 2022-12-29 | 2024-06-27 | Offline afternoons, back by night | Shuts down on hot soak, restarts when cooled. U1 tab discolored. | U1 | 17.9 | 0.7 | 65.35 | 2024-07-11 | Closed |
| R24-0089 | 2024-07-05 | VM2-0317 | V-17 | 2022-12-15 | 2024-07-01 | Dead. F1 open in field | D2 shorted, F1 open. | D2, F1 | 18.5 | 0.8 | 74.37 | 2024-07-22 | Closed |
| R24-0094 | 2024-07-08 | VM2-0326 | V-17 | 2024-07-02 | 2024-07-03 | Dead, no LED. Cabinet volts OK | D2 shorted and scorched, F1 open. | D2, F1 | 17.2 | 0.8 | 74.37 | 2024-07-22 | Closed |
| R24-0101 | 2024-07-15 | VM2-0310 | V-10 | 2022-11-13 | 2024-07-09 | Reboot every few min | C1 bulged, low cap: 540 uF, ESR 5.5 ohm. | C1 | 19.8 | 0.7 | 65.02 | 2024-08-02 | Closed |
| R24-0105 | 2024-08-01 | VM2-0335 | V-35 | 2023-03-08 | 2024-07-29 | Level reads 60-70% in dry vault | Corrosion at J2 pins 1-2. Trace repaired. | (clean/repair) | 16.7 | 1.1 | 101.2 | 2024-08-26 | Closed |
| R24-0107 | 2024-08-07 | VM2-0303 | V-03 | 2022-10-12 | 2024-08-06 | Level reading drifts up after rain | Green corrosion J2 to R2, leakage across AIN1 trace. | (clean/repair) | 21.8 | 1.1 | 101.2 | 2024-08-28 | Closed |
| R24-0115 | 2024-08-09 | VM2-0305 | V-20 | 2024-06-28 | 2024-08-08 | Dead on cabinet transfer, came back, then dead | C1 dried out: 570 uF, ESR 4.5 ohm. C2 ESR up too, 2.9 ohm. | C1, C2 | 21.6 | 0.8 | 74.52 | 2024-08-19 | Closed |
| R24-0121 | 2024-08-28 | VM2-0332 | V-32 | 2023-02-22 | 2024-08-23 | Offline 2-6 pm daily | OK on cold bench. Thermal shutdown at 65C soak. | U1 | 18 | 0.7 | 65.35 | 2024-09-17 | Closed |
| R24-0124 | 2024-09-19 | VM2-0314 | V-19 | 2024-05-14 | 2024-09-16 | Cycles on/off in hot weather | Shuts down on hot soak, restarts when cooled. U1 tab discolored. | U1 | 4.5 | 0.7 | 65.35 | 2024-10-09 | Closed |
| R24-0132 | 2024-09-26 | VM2-0315 | V-15 | 2022-12-06 | 2024-09-25 | Reboot every few min | C1 bulged, low cap: 280 uF, ESR 7.9 ohm. | C1 | 21.6 | 0.7 | 65.02 | 2024-10-08 | Closed |
| R24-0134 | 2024-10-10 | VM2-0304 | V-04 | 2022-10-16 | 2024-10-09 | Dead on cabinet transfer, came back, then dead | C1 dried out: 400 uF, ESR 5.7 ohm. | C1 | 23.8 | 0.7 | 65.02 | 2024-10-25 | Closed |
| R24-0140 | 2024-10-10 | VM2-0324 | V-11 | 2024-04-02 | 2024-10-09 | Offline, new fuse blew right away | D2 reads 0.4 ohm. F1 open. | D2, F1 | 20.8 | 0.8 | 74.37 | 2024-10-21 | Closed |
| R24-0144 | 2024-10-14 | VM2-0307 | V-07 | 2022-10-30 | 2024-10-09 | Dead. F1 open in field | D2 reads 0.4 ohm. F1 open. | D2, F1 | 23.3 | 0.8 | 74.37 | 2024-10-25 | Closed |
| R24-0146 | 2024-10-21 | VM2-0306 | V-06 | 2022-10-26 | 2024-10-16 | Reboots when ejector valve opens | C1 low cap / high ESR: 480 uF, ESR 4.1 ohm. C2 ESR up too, 2.9 ohm. | C1, C2 | 23.7 | 0.8 | 74.52 | 2024-11-04 | Closed |
| R24-0150 | 2024-11-08 | VM2-0323 | V-14 | 2024-04-18 | 2024-11-06 | Reboot every few min | C1 low cap / high ESR: 370 uF, ESR 8.8 ohm. | C1 | 21.8 | 0.7 | 65.02 | 2024-11-29 | Closed |
| R24-0155 | 2024-11-22 | VM2-0329 | V-29 | 2023-02-08 | 2024-11-17 | Valve will not open, unit online | K1 contacts burned, high and erratic resistance. | K1 | 21.3 | 0.7 | 67 | 2024-12-05 | Closed |
| R24-0161 | 2024-12-26 | VM2-0330 | V-30 | 2023-02-13 | 2024-12-25 | Random resets, worse each week | C1 bulged, low cap: 480 uF, ESR 2.9 ohm. Board browned around HS1. | C1 | 22.4 | 0.7 | 65.02 | 2025-01-14 | Closed |
| R25-0014 | 2025-01-06 | VM2-0311 | V-23 | 2024-02-14 | 2025-01-02 | Reboots when ejector valve opens | C1 low cap / high ESR: 370 uF, ESR 2.5 ohm. Board browned around HS1. | C1 | 25.5 | 0.7 | 65.02 | 2025-01-27 | Closed |
| R25-0022 | 2025-01-13 | VM2-0328 | V-28 | 2023-02-04 | 2025-01-07 | Dead, no LED | D2 reads 0.4 ohm. F1 open. | D2, F1 | 23.1 | 0.8 | 74.37 | 2025-01-27 | Closed |
| R25-0024 | 2025-01-13 | VM2-0305 | V-32 | 2024-08-24 | 2025-01-08 | Dead. F1 open in field | D2 shorted and scorched, F1 open. | D2, F1 | 4.7 | 0.8 | 74.37 | 2025-01-22 | Closed |
| R25-0032 | 2025-01-21 | VM2-0320 | V-10 | 2024-07-11 | 2025-01-18 | Drops offline several times a day | C1 end vent open, dried out: 480 uF, ESR 2.7 ohm. | C1 | 24.7 | 0.7 | 65.02 | 2025-02-03 | Closed |
| R25-0039 | 2025-01-29 | VM2-0301 | V-09 | 2024-06-27 | 2025-01-27 | No comms. Power LED dim/flickering | C1 low cap / high ESR: 580 uF, ESR 5.9 ohm. Board browned around HS1. | C1 | 27.8 | 0.7 | 65.02 | 2025-02-07 | Closed |
| R25-0042 | 2025-02-03 | VM2-0326 | V-15 | 2024-09-26 | 2025-01-29 | Dead on cabinet transfer, came back, then dead | C1 dried out: 590 uF, ESR 5.8 ohm. | C1 | 24.1 | 0.7 | 65.02 | 2025-02-13 | Closed |
| R25-0045 | 2025-02-04 | VM2-0322 | V-22 | 2023-01-07 | 2025-02-03 | Reboot every few min | C1 dried out: 470 uF, ESR 5.9 ohm. | C1 | 24.9 | 0.7 | 65.02 | 2025-02-18 | Closed |
| R25-0049 | 2025-02-05 | VM2-0334 | V-34 | 2023-03-03 | 2025-02-01 | Drops offline several times a day | C1 end vent open, dried out: 300 uF, ESR 2.1 ohm. | C1 | 23 | 0.7 | 65.02 | 2025-02-20 | Closed |
| R25-0057 | 2025-02-18 | VM2-0331 | V-31 | 2023-02-18 | 2025-02-17 | No comms. Power LED dim/flickering | C1 low cap / high ESR: 430 uF, ESR 4.1 ohm. C2 ESR up too, 2.9 ohm. | C1, C2 | 24 | 0.8 | 74.52 | 2025-03-06 | Closed |
| R25-0064 | 2025-02-24 | VM2-0321 | V-21 | 2023-01-03 | 2025-02-22 | Temp channel reads high, level jumpy | White residue and corrosion around J2/R2/R4. Reads OK after clean. | (clean/repair) | 25.7 | 1.1 | 101.2 | 2025-03-17 | Closed |
| R25-0071 | 2025-03-03 | VM2-0303 | V-19 | 2024-09-17 | 2025-02-27 | Reboots when ejector valve opens | C1 dried out: 580 uF, ESR 8.8 ohm. | C1 | 28.5 | 0.7 | 65.02 | 2025-03-24 | Closed |
| R25-0078 | 2025-03-03 | VM2-0308 | V-08 | 2022-11-04 | 2025-02-27 | Dead on cabinet transfer, came back, then dead | C1 bulged, low cap: 240 uF, ESR 8.1 ohm. K1 contacts pitted. | C1 | 27.8 | 0.7 | 65.02 | 2025-03-26 | Closed |
| R25-0080 | 2025-04-08 | VM2-0328 | V-34 | 2025-02-02 | 2025-04-05 | Random resets, worse each week | C1 bulged, low cap: 320 uF, ESR 4.4 ohm. | C1 | 26 | 0.7 | 65.02 | 2025-05-01 | Closed |
| R25-0085 | 2025-04-14 | VM2-0301 | V-31 | 2025-02-18 | 2025-04-07 | Dead, no LED. Cabinet volts OK | D2 cracked/shorted, F1 open. Rest of board OK. | D2, F1 | 1.9 | 0.8 | 74.37 | 2025-04-25 | Closed |
| R25-0093 | 2025-04-18 | VM2-0309 | V-35 | 2024-07-30 | 2025-04-16 | Valve works on and off | K1 N.O. contact welded. | K1 | 8.8 | 0.7 | 67 | 2025-05-12 | Closed |
| R25-0097 | 2025-04-28 | VM2-0321 | V-35 | 2025-04-17 | 2025-04-25 | Reboot every few min | C1 dried out: 330 uF, ESR 7.2 ohm. | C1 | 27.7 | 0.7 | 65.02 | 2025-05-16 | Closed |
| R25-0103 | 2025-04-29 | VM2-0333 | V-33 | 2023-02-27 | 2025-04-28 | Reboots when ejector valve opens | C1 low cap / high ESR: 550 uF, ESR 7.7 ohm. C2 ESR up too, 2.9 ohm. | C1, C2 | 26 | 0.8 | 74.52 | 2025-05-20 | Closed |
| R25-0111 | 2025-05-05 | VM2-0332 | V-11 | 2024-10-10 | 2025-05-04 | No comms. Power LED dim/flickering | C1 end vent open, dried out: 400 uF, ESR 5.5 ohm. | C1 | 26.3 | 0.7 | 65.02 | 2025-05-19 | Closed |
| R25-0114 | 2025-05-19 | VM2-0313 | V-13 | 2022-11-27 | 2025-05-16 | Drops offline several times a day | C1 dried out: 280 uF, ESR 4.4 ohm. Board browned around HS1. | C1 | 29.6 | 0.7 | 65.02 | 2025-06-02 | Closed |
| R25-0118 | 2025-05-27 | VM2-0317 | V-20 | 2024-08-09 | 2025-05-25 | Random resets, worse each week | C1 end vent open, dried out: 330 uF, ESR 5.9 ohm. K1 contacts pitted. | C1 | 29.3 | 0.7 | 65.02 | 2025-06-09 | Closed |
| R25-0120 | 2025-06-03 | VM2-0307 | V-30 | 2024-12-26 | 2025-06-02 | Drops offline several times a day | C1 end vent open, dried out: 240 uF, ESR 5.0 ohm. | C1 | 31.1 | 0.7 | 65.02 | 2025-06-25 | Closed |
| R25-0123 | 2025-06-06 | VM2-0323 | V-23 | 2025-01-03 | 2025-06-05 | Valve will not open, unit online | K1 N.O. contact burned away. | K1 | 6.2 | 0.7 | 67 | 2025-06-30 | Closed |
| R25-0128 | 2025-07-14 | VM2-0334 | V-08 | 2025-02-28 | 2025-07-08 | Offline, new fuse blew right away | D2 cracked/shorted, F1 open. Rest of board OK. | D2, F1 | 4.5 | 0.8 | 74.37 | 2025-07-28 | Closed |
| R25-0135 | 2025-07-17 | VM2-0326 | V-19 | 2025-02-28 | 2025-07-15 | Offline 2-6 pm daily | OK on cold bench. Thermal shutdown at 65C soak. | U1 | 5 | 0.7 | 65.35 | 2025-08-04 | Closed |
| R25-0141 | 2025-07-28 | VM2-0335 | V-06 | 2024-10-17 | 2025-07-23 | Cycles on/off in hot weather | OK on cold bench. Thermal shutdown at 65C soak. | U1 | 28.5 | 0.7 | 65.35 | 2025-08-12 | Closed |
| R25-0149 | 2025-08-04 | VM2-0336 | V-17 | 2024-07-03 | 2025-07-30 | False high level alarm | White residue and corrosion around J2/R2/R4. Reads OK after clean. | (clean/repair) | 28.6 | 1.1 | 101.2 | 2025-08-19 | Closed |
| R25-0153 | 2025-08-04 | VM2-0302 | V-02 | 2022-10-07 | 2025-07-31 | Offline 2-6 pm daily | U1 cutting out hot; heatsink grease baked dry. | U1 | 33.8 | 0.7 | 65.35 | 2025-08-18 | Closed |
| R25-0155 | 2025-08-08 | VM2-0328 | V-11 | 2025-05-05 | 2025-08-03 | Offline afternoons, back by night | Shuts down on hot soak, restarts when cooled. U1 tab discolored. | U1 | 3.1 | 0.7 | 65.35 | 2025-08-20 | Closed |
| R25-0160 | 2025-08-08 | VM2-0326 | V-11 | 2025-08-04 | 2025-08-06 | Cycles on/off in hot weather | OK on cold bench. Thermal shutdown at 65C soak. | U1 | 5.7 | 0.7 | 65.35 | 2025-08-25 | Closed |
| R25-0165 | 2025-08-11 | VM2-0304 | V-14 | 2024-11-07 | 2025-08-06 | Offline 2-6 pm daily | U1 cutting out hot; heatsink grease baked dry. | U1 | 9.4 | 0.7 | 65.35 | 2025-09-01 | Closed |

… (18 more rows in the original file)

## VM-2\_site\_data\_Callowhill.pdf

[Open the file](inputs/VM-2_site_data_Callowhill.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
VM-2 vault monitors: site data
Callowhill Steam Company, Maintenance Department, Philadelphia, PA
Prepared by Nadia Richardson, 02/06/2026. Electrical data from Jason Cook, crew data from Matthew Vasquez.
1. What we have
Installed
36 vaults, V-01 to V-36, one VM-2 each. 40 units owned. Put in service October 2022 to
March 2023.
What it does
Reads condensate level and vault temperature, sends both by radio, opens the steam ejector
valve when level is high.
Now
11 units on your shelf, 29 running. Dark vaults: V-05, V-06, V-11, V-12, V-14, V-26, V-28.
Crew checks these by hand.
How long we need
them
Through summer 2031. The whole monitoring system goes out with the loop rebuild that
year.
2. Power from the street cabinet
Supply
24 VDC, two 12 V sealed lead-acid batteries in series on a float charger, above ground
Float
27.4 V
Equalize
28.8 V for 24 hours, first Monday of each quarter, automatic. Charger regulation +/-1%. The
battery maker requires it, so it stays.
Low battery cutoff
21.0 V
Transfer gap
When the cabinet swaps feeds the 24 V drops out for up to 30 ms. Can happen at any
battery voltage. Monitors must ride through it without a reboot.
Cable to vault
Under 60 ft, #14. Drop is negligible.
3. Ejector valve
Pilot valve
24 VDC coil, 19 W nominal, on/off
Duty
About 3 minutes on, 12 to 20 times a day. Never two starts within 10 minutes.
Closing time
Not critical. Anything under 1 second is fine.
4. Vault conditions
Condensing humidity most of the year. Splash and washdown at inspection. Boxes are mounted high on the wall
and have not been under water. Vaults are not a classified (hazardous) location. Loggers ran all of 2025 in V-07,
V-19 and V-31, hung beside the monitor box (vault_air_temps_2025.csv). V-19 is our hottest vault. Spot air
temperatures from the April 2025 inspection, deg C:
Vault
C
Vault
C
Vault
C
Vault
C
Vault
C
Vault
C
V-01
48
V-07
45
V-13
46
V-19
56
V-25
51
V-31
49
V-02
43
V-08
47
V-14
54
V-20
48
V-26
53
V-32
49
V-03
49
V-09
51
V-15
49
V-21
47
V-27
46
V-33
50
V-04
50
V-10
57
V-16
44
V-22
52
V-28
48
V-34
49
V-05
53
V-11
51
V-17
50
V-23
50
V-29
46
V-35
46
V-06
50
V-12
45
V-18
46
V-24
47
V-30
50
V-36
49
5. Getting into a vault
Unplanned entry
$780 each: three-person confined space crew, street permit, half shift. Every monitor failure
means one entry.

--- page 2 of 2 ---
2026 inspection
April 6 to May 29, all 36 vaults, 4 to 5 a week. The crew can swap a monitor during inspection
at no added cost. Swap takes 20 minutes.
Dark vaults
Entries to put the seven dark vaults back are already funded. We will go as soon as units are
ready.
6. Money
$12,000 is left for VM-2 work in the maintenance budget for the year ending June 30, 2026. Anything above that is a
capital request and cannot be spent before October. Brandywine no longer builds or repairs the VM-2. They
released the drawings to us and have no objection to changes. Their quote for new VM-3 units is attached
separately.
```

## vault\_air\_temps\_2025.csv

[Open the file](inputs/vault_air_temps_2025.csv) · CSV table, 274 KB

| timestamp\_EST | V-07\_C | V-19\_C | V-31\_C |
|---|---|---|---|
| 2025-01-01 00:00 | 41.6 | 51.6 | 45.8 |
| 2025-01-01 01:00 | 41.6 | 51.0 | 45.4 |
| 2025-01-01 02:00 | 41.6 | 51.4 | 45.2 |
| 2025-01-01 03:00 | 41.4 | 51.2 | 45.2 |
| 2025-01-01 04:00 | 41.4 | 51.2 | 45.6 |
| 2025-01-01 05:00 | 41.2 | 50.8 | 45.8 |
| 2025-01-01 06:00 | 41.4 | 50.6 | 46.2 |
| 2025-01-01 07:00 | 41.4 | 50.6 | 46.0 |
| 2025-01-01 08:00 | 41.8 | 51.0 | 46.6 |
| 2025-01-01 09:00 | 42.2 | 50.8 | 47.2 |
| 2025-01-01 10:00 | 42.2 | 51.0 | 47.6 |
| 2025-01-01 11:00 | 42.6 | 51.6 | 47.8 |
| 2025-01-01 12:00 | 43.0 | 52.0 | 47.8 |
| 2025-01-01 13:00 | 43.0 | 52.2 | 48.2 |
| 2025-01-01 14:00 | 43.8 | 52.0 | 47.8 |
| 2025-01-01 15:00 | 44.0 | 52.2 | 48.0 |
| 2025-01-01 16:00 | 43.8 | 51.8 | 48.0 |
| 2025-01-01 17:00 | 43.4 | 51.8 | 47.8 |
| 2025-01-01 18:00 | 43.4 | 51.8 | 48.4 |
| 2025-01-01 19:00 | 43.4 | 51.8 | 48.6 |
| 2025-01-01 20:00 | 43.0 | 51.6 | 48.4 |
| 2025-01-01 21:00 | 43.0 | 51.2 | 48.0 |
| 2025-01-01 22:00 | 42.6 | 51.0 | 47.4 |
| 2025-01-01 23:00 | 42.2 | 50.6 | 47.2 |
| 2025-01-02 00:00 | 41.8 | 50.8 | 46.8 |
| 2025-01-02 01:00 | 41.6 | 50.8 | 46.8 |
| 2025-01-02 02:00 | 41.0 | 50.0 | 46.8 |
| 2025-01-02 03:00 | 40.6 | 49.8 | 47.0 |
| 2025-01-02 04:00 | 40.2 | 50.0 | 46.6 |
| 2025-01-02 05:00 | 40.0 | 50.4 | 46.4 |
| 2025-01-02 06:00 | 40.4 | 50.4 | 46.8 |
| 2025-01-02 07:00 | 40.2 | 50.6 | 47.2 |
| 2025-01-02 08:00 | 40.6 | 50.4 | 47.0 |
| 2025-01-02 09:00 | 40.6 | 51.0 | 47.0 |
| 2025-01-02 10:00 | 40.8 | 51.4 | 46.8 |
| 2025-01-02 11:00 | 41.0 | 52.0 | 46.8 |
| 2025-01-02 12:00 | 41.0 | 52.4 | 46.8 |
| 2025-01-02 13:00 | 41.0 | 53.0 | 47.2 |
| 2025-01-02 14:00 | 41.0 | 52.8 | 47.4 |
| 2025-01-02 15:00 | 41.2 | 53.2 | 48.0 |
| 2025-01-02 16:00 | 41.2 | 53.0 | 48.4 |
| 2025-01-02 17:00 | 41.6 | 53.2 | 48.2 |
| 2025-01-02 18:00 | 41.0 | 53.0 | 48.2 |
| 2025-01-02 19:00 | 41.2 | 52.6 | 48.4 |
| 2025-01-02 20:00 | 41.0 | 52.2 | 48.0 |
| 2025-01-02 21:00 | 40.8 | 52.2 | 47.6 |
| 2025-01-02 22:00 | 40.6 | 52.0 | 47.2 |
| 2025-01-02 23:00 | 40.6 | 51.6 | 46.8 |
| 2025-01-03 00:00 | 40.8 | 51.6 | 46.4 |
| 2025-01-03 01:00 | 40.8 | 51.2 | 46.6 |
| 2025-01-03 02:00 | 40.8 | 51.2 | 45.8 |
| 2025-01-03 03:00 | 40.0 | 51.0 | 46.0 |
| 2025-01-03 04:00 | 40.2 | 50.8 | 46.0 |
| 2025-01-03 05:00 | 40.2 | 50.8 | 46.2 |
| 2025-01-03 06:00 | 40.2 | 50.4 | 46.8 |
| 2025-01-03 07:00 | 40.6 | 50.8 | 46.6 |
| 2025-01-03 08:00 | 41.2 | 51.2 | 47.0 |
| 2025-01-03 09:00 | 41.4 | 52.0 | 47.0 |
| 2025-01-03 10:00 | 41.6 | 52.0 | 47.6 |

… (8,701 more rows in the original file)
