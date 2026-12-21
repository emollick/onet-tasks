# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PCA-2140\_RevD\_BOM.xlsx

[Open the file](output/PCA-2140_RevD_BOM.xlsx) · Excel workbook, 13 KB

**Sheet: BOM Rev D**

| BILL OF MATERIAL |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Assembly: PCA-2140   VM-2 vault monitor board |   |   |   |   |   |   |   |
| Revision: D    Date: 02/20/2026    Source: Aramingo Instrument &amp; Electronics, from Brandywine Rev C dated 08/02/2022 |   |   |   |   |   |   |   |
| Marked lines: yellow = changed from Rev C, green = added, red with strikeout = deleted. All other lines are the same as Rev C. |   |   |   |   |   |   |   |
| Item | Ref des | Qty | Description | Brandywine P/N | AIE stock no. | Unit \$ (AIE) | Notes |
| 1 | C1 | 1 | CAP, ALUM ELEC, 470 uF 50 V, 105C, 10000 h, RADIAL 12.5 x 20, LS 5.0 | - | 14-0238 | 1.48 | CHANGED. Was 1000 uF 35 V 2000 h, 14-0210 |
| 2 | C2 | 1 | CAP, ALUM ELEC, 100 uF 25 V, 105C, 5000 h, RADIAL 6.3 x 11, LS 2.5 | - | 14-0162 | 0.38 | CHANGED. Was 16 V 2000 h, 14-0155 |
| 3 | C3,C4,C5,C6 | 4 | CAP, CER, 0.1 uF 50 V X7R, 0805 | BT-2101-0104 | 14-0031 | 0.02 |   |
| 4 | D1 | 1 | DIODE, 1N4007, 1 A 1000 V, DO-41 | BT-3001-4007 | 21-0007 | 0.09 |   |
| 5 | D2 | 1 | TVS, SMBJ30A, 600 W UNI, SMB | - | 21-0130 | 0.42 | CHANGED. Was SMBJ24A, 21-0124 |
| 6 | D3 | 1 | DIODE, 1N4148W, SOD-123 | BT-3001-4148 | 21-0011 | 0.04 |   |
| 7 | F1 | 1 | FUSE, 2 A 250 V SLO-BLO, 5 x 20, W/ CLIPS | BT-5001-0200 | 33-0020 | 0.35 |   |
| 8 | HS1 | 0 | HEATSINK, CLIP-ON, TO-220 VERT, 10.4 C/W | BT-6002-0011 | 41-0011 | 0.58 | DELETED. Remove with old U1, fit nothing |
| 9 | J1 | 1 | TERMINAL BLOCK, 3-POS, 5.08 mm | BT-4001-0003 | 30-0103 | 0.74 |   |
| 10 | J2 | 1 | TERMINAL BLOCK, 4-POS, 5.08 mm | BT-4001-0004 | 30-0104 | 0.96 |   |
| 11 | J3 | 1 | TERMINAL BLOCK, 2-POS, 5.08 mm | BT-4001-0002 | 30-0102 | 0.52 |   |
| 12 | J4 | 1 | SOCKET, 2 x 10, 2.54 mm | BT-4005-0020 | 30-0220 | 1.15 |   |
| 13 | K1 | 1 | RELAY, SPDT, 5 V 125 OHM COIL, 10 A 30 VDC, SEALED, 85C MAX AMB. | - | 26-0008 | 3.85 | CHANGED. Was flux-proof 70C, 26-0005 |
| 14 | LED1 | 1 | LED, GREEN, 3 mm | BT-3101-0001 | 21-0301 | 0.06 |   |
| 15 | M1 | 1 | MODULE, CPU / RADIO, VM-2 | BT-9001-0002 | (customer) |   | Not repaired by AIE. Moves with board |
| 16 | Q1 | 1 | TRANSISTOR, NPN, MMBT2222A, SOT-23 | BT-3201-2222 | 22-0022 | 0.05 |   |
| 17 | R1,R3,R5 | 3 | RES, 1 K 1% 1/4 W, 1206 | BT-1001-1001 | 11-1001 | 0.01 |   |
| 18 | R2,R4 | 2 | RES, 200 OHM 0.1% 25 ppm 1/4 W, 1206 | BT-1005-2000 | 11-5200 | 0.48 |   |
| 19 | R7 | 1 | RES, 1 K 1% 1/4 W, 1206 | BT-1001-1001 | 11-1001 | 0.01 | R6 not used |
| 20 | U1 | 1 | REGULATOR MODULE, SWITCHING, 5 V 0.5 A, 9-72 V IN, 3-PIN SIP, 78xx PINOUT, 17.5 mm TALL | - | 24-0220 | 12.9 | CHANGED. Was LM7805CT, 24-0005. 2 weeks lead |
| 21 | PCB | 1 | PCB, PCA-2140 REV C, 2-LAYER FR4, 120 x 90 mm | BT-7001-2140 | - |   |   |
| 22 | D4 | 1 | DIODE, 1N4007, 1 A 1000 V, DO-41 | - | 21-0007 | 0.09 | ADDED. Across J3, solder side, band to pad 1 |
| 23 | COAT | 1 | CONFORMAL COAT, ACRYLIC TYPE AR, SPRAY, BOTH SIDES, INCL. MASKING | - | 80-0011 | 9.5 | ADDED. Price includes labor |
| Prices on changed lines are the 25+ column (good through 03/31/2026). Order all 40 sets together to get them. |   |   |   |   |   |   |   |
| U1, C1 and D2 go in together. Do not fit an LM7805, a 35 V C1 or an SMBJ24A to a Rev D board. |   |   |   |   |   |   |   |
| The bare PCB stays Rev C, with no track cuts. Mark the finished assembly "REV D". |   |   |   |   |   |   |   |
| Build steps and checks are on the next sheet. Circuit changes are on PCA-2140\_RevD\_schematic\_markup.pdf. |   |   |   |   |   |   |   |

**Sheet: Build and check**

| PCA-2140 Rev D: build steps, checks and the 11 shelf boards |   |   |   |   |
|---|---|---|---|---|
| 1. Build, every board |   |   |   |   |
| Step | Do this | Hold to |   |   |
| Incoming | Clean and inspect. Corrosion clean and trace repair at J2, R2, R4 where needed. | No residue left under the coating |   |   |
| Remove | U1 with HS1, C1, C2, D2, K1. Some shelf boards already have C1 or D2 off. | HS1 is not refitted |   |   |
| Fit | U1 24-0220, pin 1 to IN. C1 14-0238. C2 14-0162. D2 21-0130, cathode to +24F. K1 26-0008. | C1 20 mm and U1 17.5 mm tall, limit 23 mm |   |   |
| Add D4 | 1N4007 on the solder side across J3, band to pad 1 (VALVE +). Find pad 1 by ringing through to K1 N.O. Lie it flat, sleeve the leads. | Under 3 mm below the board |   |   |
| Fuse | Check F1. Replace if open. | 2 A slo-blo, 33-0020 |   |   |
| Test | Functional test before coating, with M1 fitted. |   |   |   |
| Coat | Take M1 off. Mask J1 to J4, F1 clips and mounting holes. Acrylic, both sides. Cover J2, R2, R4 and D4 fully. | Cure before M1 goes back on |   |   |
| Burn-in | 24 h powered at 65C, then repeat the functional test. Mark the board REV D. |   |   |   |
| 2. First article: build VM2-0316 first and pass all of these before the other ten. It has the Rev C readings of 02/02 to 02/04/2026 to compare with. |   |   |   |   |
| Check | How | Pass | Rev C reading | Rev D reading |
| Box temperature rise | Same setup as the Rev C test: room 25C, 27.4 V, lid on, gland plugged, relay off, 24 h. Read air above M1 and air beside U1. | 5 C or less, both points (3.7 C calculated) | 17.0 C |   |
| Input current | 27.4 V, relay off | About 42 mA | 190 mA |   |
| +5V rail | At 21.0, 27.4 and 29.1 V in, relay off and on, through a radio burst | 4.75 to 5.25 V. Ripple 100 mVp-p or less | 5.02 V, 4 mVp-p |   |
| Ride-through | 21.0 V in, relay on, cut the input for 30 ms so that it covers a radio burst. Repeat 10 times. | No reboot, +5V stays above 4.75 V | Not measured |   |
| D2 at equalize | 29.1 V across D2 at 25C | Less than 0.1 mA | 41 mA or more on 5 of 6 at 28.8 V |   |
| Valve output | Pilot valve on J3 at 27.4 V. Watch K1 as it opens. | No visible arc. VALVE + goes no more than 2 V below 0 V. Valve drops out in under 1 s (about 55 ms calculated) | Arc, over 400 V |   |
| 4-20 mA inputs | 4 and 20 mA into J2, both channels, radio on and off | 0.800 V and 4.000 V, as steady as on a Rev C board | Not measured |   |
| Radio | Link to gateway, lid on | Same signal as a Rev C board | Not measured |   |
| 3. The 11 shelf boards. All get the full Rev D set. The last column is extra. |   |   |   |   |
| Unit | Finding on arrival | RMA | Came from | Extra work |
| VM2-0316 | C1 dried out: 240 uF, ESR 2.2 ohm. C1 since removed. | R25-0200 | V-16 | None. First article |
| VM2-0331 | D2 reads 0.4 ohm. F1 open. | R25-0192 | V-33 | New F1 |
| VM2-0325 | C1 end vent open, dried out: 260 uF, ESR 5.2 ohm. | R25-0196 | V-01 | Corrosion clean and trace repair |
| VM2-0324 | C1 end vent open, dried out: 490 uF, ESR 7.1 ohm. C2 ESR up too, 2.9 ohm. | R25-0202 | V-28 | None |
| VM2-0302 | C1 end vent open, dried out: 490 uF, ESR 8.1 ohm. | R25-0210 | V-11 | None |
| VM2-0335 | C1 dried out: 330 uF, ESR 2.0 ohm. C2 ESR up too, 2.9 ohm. | R25-0217 | V-14 | Corrosion clean and trace repair |
| VM2-0339 | C1 dried out: 490 uF, ESR 3.2 ohm. | R25-0220 | V-26 | None |
| VM2-0329 | D2 shorted and scorched, F1 open. | R26-0007 | V-28 | New F1 |
| VM2-0304 | K1 N.O. contact welded. | R26-0013 | V-12 | None |
| VM2-0323 | K1 N.O. contact welded. | R26-0015 | V-06 | None |
| VM2-0319 | C1 end vent open, dried out: 330 uF, ESR 8.6 ohm. | R26-0017 | V-05 | None |
| 4. Price per board, 2026 shop rates |   |   |   |   |
| Item | Basis | \$ per board |   |   |
| Parts | Changed and added parts on the BOM, 25+ price | 19.12 |   |   |
| Labor | 0.6 h basic, 5 parts at 0.1 h, D4 at 0.15 h, at \$92 per hour | 115 |   |   |
| Coating | 80-0011 | 9.5 |   |   |
| Burn-in | 24 h at 65C | 12 |   |   |
| Per board |   | 155.62 |   |   |
| 40 boards |   | 6224.8 |   |   |
| One-time | First article check, drawing and BOM update | 1150 |   |   |
| F1, 2 boards | Part \$0.35 and 0.1 h each | 19.1 |   |   |
| Corrosion clean | 2 shelf boards, plus an allowance for 6 of the 29 still running, 0.5 h each | 368 |   |   |
| Whole job |   | 7761.9 |   |   |

## PCA-2140\_RevD\_schematic\_markup.pdf

[Open the file](output/PCA-2140_RevD_schematic_markup.pdf) · PDF, 115 KB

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
SMBJ30A
1
470uF 50V
105C 10000h
2
24-0220
U1: AIE 24-0220 SWITCHING MODULE, 5V 0.5A,
9-72V IN, 3-PIN SIP.  HS1 DELETED
3
100uF 25V
105C 5000h
4
26-0008 SEALED, 85C
5
26-0008 SEALED
5
ADD D4
1N4007
6
CATHODE TO VALVE+
CONFORMAL COAT, ACRYLIC TYPE AR (AIE 80-0011), BOTH SIDES. MASK J1-J4, F1 CLIPS, MOUNTING HOLES.
7
6.  U1, C1, D2 AND K1 ARE A SET. DO NOT REFIT REV C PARTS ON A REV D BOARD.
D
REV D MARKUP   02/20/2026   Aramingo Instrument & Electronics   Red = change from Rev C   CHECKED ______  APPROVED ______
1
D2
SMBJ24A to SMBJ30A (21-0130)
2
C1
1000uF 35V to 470uF 50V 105C 10000h (14-0238)
3
U1
LM7805CT to switching module (24-0220). HS1 deleted
4
C2
100uF 16V to 100uF 25V 105C 5000h (14-0162)
5
K1
26-0005 to sealed relay (26-0008)
6
D4
Added: 1N4007 (21-0007) across J3, solder side
7
BOARD
Acrylic conformal coat added (80-0011)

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
470uF
50V
2
HS1 DELETED. 24-0220 module
(11.5 x 8.5, 17.5 mm tall)
stands in U1 holes, pin 1 = IN
3
4
25V 5000h
30A
1
26-0008 SEALED
5
D4
6
ADD D4 1N4007, SOLDER SIDE, ACROSS J3 PADS. BAND TO PAD 1 (VALVE +).
LIES FLAT, LEADS SLEEVED AND FORMED BACK TO THE PADS. BODY 2.7 mm MAX, CLEARANCE 3 mm.
PAD 1 IS THE ONE THAT RINGS THROUGH TO K1 N.O. CHECK BEFORE SOLDERING.
24-0220: 11.5 x 8.5 mm,
17.5 mm tall
12.5 dia. x 20
6.3 dia. x 11
COATING
7
Acrylic type AR (80-0011), both sides, after functional test.
Cover J2, R2, R4 area and D4 fully.
Mask J1, J2, J3, J4, F1 clips and mounting holes.
Mark the board "REV D" beside the part number.
D
REV D MARKUP   02/20/2026   Aramingo Instrument & Electronics   Red = change from Rev C   CHECKED ______  APPROVED ______
1
D2
SMBJ24A to SMBJ30A (21-0130)
2
C1
1000uF 35V to 470uF 50V 105C 10000h (14-0238)
3
U1
LM7805CT to switching module (24-0220). HS1 deleted
4
C2
100uF 16V to 100uF 25V 105C 5000h (14-0162)
5
K1
26-0005 to sealed relay (26-0008)
6
D4
Added: 1N4007 (21-0007) across J3, solder side
7
BOARD
Acrylic conformal coat added (80-0011)
```

## VM-2\_recommendation.docx

[Open the file](output/VM-2_recommendation.docx) · Word document, 215 KB

**To:** Virginia Parker, Operations Director, and Nadia Richardson, Maintenance Superintendent, Callowhill Steam Company  
**From:** Dmitri Reed, Aramingo Instrument & Electronics  
**Date:** February 20, 2026

#### Recommendation

**Modify the VM-2 boards. Stop repairing them as we do now, and do not buy the VM-3.** Changing five parts, removing one, adding one and coating the board deals with every fault we have seen in two years of returns. All 40 monitors can be done for **\$7,762**, which fits in the \$12,000 left in this year's maintenance budget.

| **Through summer 2031** | **Keep repairing** | **Modify the board**    | **Buy VM-3**                                                 |
|-------------------------|--------------------|-------------------------|--------------------------------------------------------------|
| Total cost              | \$169,000          | **\$21,000**            | \$125,000                                                    |
| To start                | None               | \$7,762                 | \$81,320                                                     |
| When                    | Now                | Maintenance budget, now | Capital request, October at the earliest                     |
| Vault monitors failing  | About 36 a year    | 2 a year allowed for    | About 36 a year until spring 2027, then 2 a year allowed for |

**Why the repairs do not hold.** The boards fail from heat they make themselves, a surge clamp set too low for your battery charger, a relay with no protection from the valve coil, and no coating against damp. Each repair puts the same part back. Between February 2024 and January 2026 there were 72 failures, and each one costs you about \$850: \$780 to enter the vault and \$70 for the repair.

**Why not the VM-3.** With the extended temperature option it would suit your vaults. But it costs ten times as much to start, the money is not available before October, and delivery takes another 16 to 18 weeks. It would miss this year's inspection, and the present boards would keep failing until it arrived.

##### What we need from you

- **By Friday, February 27: release \$7,762** for all 40 boards. The new regulator takes two weeks to arrive. A later release puts the April 6 start at risk.

- **Release the 11 boards on our shelf** for modification. None should go back out repaired the old way.

- **Let Brandywine's quote lapse.** It expires March 23.

##### What you get

- One modified board tested in full before we build the rest. Our figures for the new board are calculated until then (section 3).

- All seven dark vaults back in service by the end of March.

- The other 29 monitors swapped during the inspection, April 6 to May 29, with no extra vault entries. This needs our shop to turn boards around in three working days instead of five (section 5).

#### 1. What is failing and why

| **What fails**                             | **Of 72** | **Why**                                                                                                                                                                                                                                                                                                                                                                     |
|--------------------------------------------|-----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| C1, input capacitor (C2 also worn 6 times) | 37        | **Heat.** The U1 regulator turns 4.1 W into heat and the sealed box runs 17°C hotter than the vault. C1 sits 3.5 mm from the heatsink, 24°C hotter than the vault. It is a 2,000-hour part. At those temperatures that is 15 months in V-19 and 28 months in V-07. The log agrees: 16.6 months for the first C1 in V-19.                                                    |
| D2, surge clamp (blows F1)                 | 14        | **Wrong voltage.** All 14 failed within two days of a quarterly battery equalize. D2 may start to conduct at 26.7 V, or about 28 V when hot, and the charger reaches 29.1 V (28.8 V +1%) for 24 hours. Of six working D2s Igor Ford pulled, five drew 41 mA or more at 28.8 V, and two were already conducting at the normal 27.4 V. They are good parts of the wrong type. |
| U1, regulator                              | 9         | **Heat.** U1 passes its 125°C limit whenever the vault is above 44°C. At V-19's 64°C peak it reaches 145°C, and it shuts itself off near 150°C. All nine failures came between late June and mid-September.                                                                                                                                                                 |
| K1, valve relay                            | 8         | **Arcing.** The valve coil stores 0.4 J and has nowhere to put it when K1 opens, so it arcs across the contacts, 12 to 20 times a day. The contacts weld or burn. A welded contact leaves the ejector steam on.                                                                                                                                                             |
| Corrosion at J2                            | 4         | **No coating.** Moisture leaks across the level and temperature inputs and gives false readings. Five of the 11 shelf boards show residue.                                                                                                                                                                                                                                  |

No failure was traced to the CPU/radio module, the bare board or any other part. Because only the failed part is changed, the next weak part soon follows: 23 of the 72 failures came within six months of the unit going into that vault.

#### 2. What we would change

| **Place** | **Now**                            | **Rev D part**                                   | **Why it will hold up**                                                                                                                                                                                                                    |
|-----------|------------------------------------|--------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| U1        | LM7805CT linear, with heatsink HS1 | 24-0220 switching module, 5 V 0.5 A. HS1 removed | Cuts heat in the box from 5.2 W to 1.1 W, so the box runs about 4°C above the vault, not 17°C. Full load to 75°C. Takes 72 V in (80 V absolute). Peak load is 0.27 A. Drops into the same three holes, 17.5 mm tall against a 23 mm limit. |
| C1        | 1000 µF 35 V, 2,000 h              | 14-0238, 470 µF 50 V, 10,000 h                   | Five times the rated life and about 20°C cooler. Calculated life is over 20 years in the hottest vault, so age of the seal, not heat, will set the limit. Same size and holes. Still carries the 30 ms transfer gap (section 3).           |
| C2        | 100 µF 16 V, 2,000 h               | 14-0162, 100 µF 25 V, 5,000 h                    | Even in the cooler box the present part would last only about 4.6 years in the hottest vault. This one calculates to 11.                                                                                                                   |
| D2        | SMBJ24A                            | 21-0130, SMBJ30A                                 | Rated for 30.0 V continuous, above the 29.1 V equalize peak. Limits a surge to 48.4 V, just under C1's 50 V.                                                                                                                               |
| K1        | Open relay, 70°C                   | 26-0008, sealed, 85°C                            | Same pins and coil. The box can reach 70°C, so the old relay would have no margin. The sealed type can be coated.                                                                                                                          |
| D4 (new)  | Nothing                            | 21-0007, 1N4007, across J3, solder side          | Gives the valve current a path when K1 opens, so the contacts no longer arc. The valve closes in about 55 ms, against your 1 second limit.                                                                                                 |
| Board     | Bare                               | 80-0011, acrylic coating                         | Keeps moisture off J2, R2 and R4. A cooler box dries itself less, so coating is a required part of this change.                                                                                                                            |

**U1, C1 and D2 only work as a set.** The higher-voltage D2 lets through up to 48.4 V, which would destroy the old 35 V regulator and capacitor. The smaller C1 carries the transfer gap only because the new regulator draws less current and runs down to 9 V.

##### Candidates we turned down

- **U1.** 24-0210 is limited to 28 V and would see 28.3 V at equalize. 24-0214 survives 40 V, but any D2 that tolerates equalize passes more than that in a surge. 24-0305 does not fit the holes. A bigger heatsink (41-0030) is 38 mm tall and leaves the heat in the box.

- **C1.** 14-0215 is 25 mm tall and 14-0242 is 16 mm across, and neither fits. 14-0251 is only a 35 V part.

- **D2.** SMBJ26A and SMBJ28A are rated below the 29.1 V peak. SMBJ33A passes 53.3 V, more than C1's 50 V.

- **Valve output.** The snubber is far too small for 0.4 J. The MOV holds only to 340 V, so a 30 V contact would still arc.

- **Coating.** Silicone costs \$4.50 more per board for heat resistance we do not need, and is harder to strip for repair.

#### 3. Will it last in the hottest vault?

V-19 peaked at 64.4°C in 2025. V-10 read 1°C hotter than V-19 at the April inspection but has no logger, so we designed for 66°C.

| **At 66°C vault air**                           | **Limit**                    | **Rev C today**                  | **Rev D**                                      |
|-------------------------------------------------|------------------------------|----------------------------------|------------------------------------------------|
| Air in the box, valve on                        | 75°C for new U1 at full load | 83 to 87°C                       | 70 to 71°C                                     |
| Old U1 chip                                     | 125°C                        | 147°C                            | Part gone. New U1 makes 0.2 W                  |
| K1 surroundings                                 | Old 70°C, new 85°C           | 85°C                             | 71°C                                           |
| C1 life at V-19's 2025 temperatures             | 5.5 years needed             | 1.2 years                        | 24 years calculated                            |
| D2 continuous rating                            | 29.1 V equalize              | 24.0 V                           | 30.0 V                                         |
| Ride-through at 21.0 V, valve on, radio sending | 30 ms                        | 38 ms new, fails as C1 dries out | 38 ms new, 31 ms if C1 also loses 20% with age |
| Surge reaching U1                               | Old 35 V, new 80 V           | Up to 38 V                       | Up to 48 V                                     |

(picture)

Box temperatures are the 2025 logger readings plus the measured 17.0°C rise for Rev C and a calculated 3.7°C for Rev D. C1 life uses the usual rule that life doubles for every 10°C cooler. The 18 original C1s on the chart lasted on average 16% longer than that rule predicts.

**Not yet proven.** The Rev D figures are calculated. We will build one board first and check it before the other ten: box temperature, a 30 ms dropout at 21.0 V, 29.1 V on D2, the valve output, 5 V level and ripple, and the 4-20 mA and radio readings. We will use VM2-0316, the same unit and box Igor measured on February 2 to 4. If it fails a check, we stop and tell you before building more.

#### 4. Cost through summer 2031

| **March 2026 through August 2031** | **Keep repairing**      | **Modify the board**   | **Buy VM-3**                         |
|------------------------------------|-------------------------|------------------------|--------------------------------------|
| Boards or units                    | \$757                   | \$7,762                | \$81,320                             |
| Failures before the change         |                         | 5 entries: \$3,900     | 11 repairs and 42 failures: \$36,461 |
| Failures after                     | 198 at \$850: \$168,320 | 10.5 at \$850: \$8,926 | 8.7 entries: \$6,760                 |
| **Total**                          | **\$169,077**           | **\$20,588**           | **\$124,541**                        |

- **The \$7,762:** \$155.62 a board for 40 boards (\$19.12 parts, \$115.00 labor, \$9.50 coating, \$12.00 burn-in), \$1,150 one-time drawing and first-board work, \$19 for two fuses and \$368 for corrosion cleaning on about eight boards.

- **Keep repairing:** 36 failures a year is the two-year average. The last 12 months had 39. The \$757 repairs the 11 shelf boards like for like.

- **Two failures a year** for Rev D and VM-3 is our allowance, not a measurement. The log has no failures outside the five causes above in 72 monitor-years, which points to fewer than 1.5 a year from anything else.

- **VM-3:** assumes today's price still holds in October, and that the units go in at no entry cost during a spring 2027 inspection. Without that, add \$28,080 for 36 entries. Even 36 units with no spares cost \$73,188. The quote does not say whether a VM-3 rides through your 30 ms transfer gap.

- **How wrong could we be?** Modified boards would have to fail 15 times a year before they cost more than the VM-3 purchase alone. The work pays for itself in about three months.

**This year's budget.** \$7,762 leaves \$4,238, enough for five unplanned entries. We expect about five failures among the 29 before they are swapped. If those entries come out of the same \$12,000, leave any monitor that fails after mid-March until its inspection visit.

#### 5. What to do with the boards, and in what order

| **When**        | **What**                                                                                                                                                                |
|-----------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| By Feb 27       | Release. We order all 40 part sets at once. Everything except U1 is in stock.                                                                                           |
| Mar 13 to 24    | U1 arrives. First board built and checked, then the other ten shelf boards. A release on Feb 23 brings this forward four working days.                                  |
| By Mar 31       | Seven boards go to the dark vaults, hottest first: **V-14, V-05, V-26, V-11, V-06, V-28, V-12**. Four boards stay back as the swap pool.                                |
| Apr 6           | Inspection starts. It is also the next equalize day, with 29 old boards still in service. Expect one or two to blow D2, and move those vaults to the front of the list. |
| Apr 6 to May 29 | At each visit the crew fits a Rev D board and brings the old one out. Boards come to us Tuesdays and Fridays and go back modified.                                      |
| Early June      | The last boards come back. They are your four spares. All 40 are Rev D before the July 6 equalize and the summer heat, and billed before June 30.                       |

**Swap order for the 29.** Hottest first. Where vaults tie, the one that has gone longest since its last failure goes first.

| **Week of** | **Swap**               | **Week of** | **Swap**               |
|-------------|------------------------|-------------|------------------------|
| Apr 6       | V-10, V-19, V-22, V-25 | May 4       | V-20, V-01, V-24, V-21 |
| Apr 13      | V-09, V-04, V-30, V-23 | May 11      | V-08, V-29, V-35, V-13 |
| Apr 20      | V-17, V-33, V-36, V-03 | May 18      | V-18, V-27, V-07, V-16 |
| Apr 27      | V-15, V-34, V-31, V-32 | May 26      | V-02                   |

The seven former dark vaults need inspection but no swap. Fit one into each of the first four weeks and three into the last.

**The swap depends on turnaround.** With four boards in the pool, a three-working-day turn covers all 29. Our standard five-day turn covers only 22. Each batch is two boards, about 2.5 hours of bench work plus a day of burn-in, so three days is workable, but our shop has not yet set the time aside. If we cannot confirm it by March 24, hold back V-12 and V-28, the two coolest dark vaults, until the last week of May. A pool of six covers all 29 at the five-day turn.

The log does not show which serial number is in each running vault today. Please have the crew write it down at each swap.
