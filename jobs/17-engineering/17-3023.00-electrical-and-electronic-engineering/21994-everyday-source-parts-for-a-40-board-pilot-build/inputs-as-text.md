# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 8140-0226\_RevC\_BOM.xlsx

[Open the file](inputs/8140-0226_RevC_BOM.xlsx) · Excel workbook, 11 KB

**Sheet: 8140-0226 Rev C**

| Company |   | Stourbridge Signal Company     Engineering Bill of Material |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Assembly |   | 8140-0226  PCBA, XLD-4 Crossing Lamp Driver, 4-channel |   |   |   |   |   |   |   |   |
| Revision |   | C |   |   |   |   |   |   |   |   |
| Released |   | 01/14/2026   ECO 26-0031 |   |   |   |   |   |   |   |   |
| Engineer |   | P. Hill |   |   |   |   |   |   |   |   |
| Project |   | R&amp;D 26-1107 |   |   |   |   |   |   |   |   |
| ATTR |   | Attrition class per ENG-WI-014, section 2 |   |   |   |   |   |   |   |   |
| Line | Part No. | Qty / Assy | Ref Des | Description | Package | Manufacturer | Mfr Part No. | Approved Alternate | ATTR | Notes |
| 1 | 8140-0225 | 1 | PCB1 | PCB, XLD-4 lamp driver, 4-layer, 2 oz, Rev C | — | Fab drawing | 8140-0225 Rev C |   | — | On order, PO 45-20871, due 2/6. Do not source. |
| 2 | 310-0431 | 1 | U1 | IC, MCU, Cortex-M4, 128 KB flash, 170 MHz | LQFP-48 | STMicroelectronics | STM32G431CBT6 |   | B |   |
| 3 | 312-0088 | 1 | U2 | IC, CAN FD transceiver, 5 V, 70 V bus fault | SOIC-8 | Texas Instruments | TCAN1042HVDR |   | B |   |
| 4 | 312-0102 | 1 | U3 | IC, RS-485 transceiver, 3-5.5 V, 50 Mbps | SOIC-8 | Texas Instruments | THVD1450DR |   | B |   |
| 5 | 314-0017 | 1 | U4 | IC, digital isolator, 3-ch (2/1), reinforced | SOIC-16W | Texas Instruments | ISO7731DWR |   | B |   |
| 6 | 316-0055 | 1 | U5 | IC, buck converter, 100 V 1 A, sync | SO PowerPAD-8 | Texas Instruments | LM5164DDAR |   | B |   |
| 7 | 316-0021 | 1 | U6 | IC, LDO, 3.3 V, 800 mA | SOT-223 | Texas Instruments | TLV1117-33CDCYR |   | B |   |
| 8 | 318-0040 | 4 | U7-U10 | IC, smart high-side switch, 40 V 100 mohm, analog current sense | HTSSOP-14 | Texas Instruments | TPS1H100BQPWPRQ1 |   | B | Version B only (CS output to ADC) |
| 9 | 320-0066 | 1 | U11 | IC, current-sense amp, 20 V/V, PWM rejection | SOIC-8 | Texas Instruments | INA240A1DR |   | B |   |
| 10 | 322-0009 | 1 | U12 | IC, EEPROM, 256 kbit, I2C | SOIC-8 | Microchip | 24LC256T-I/SN | Microchip 24LC256-I/SN | B | Alt is same part in tube |
| 11 | 324-0013 | 1 | U13 | IC, supervisor/watchdog, 2.93 V | SOT-23-5 | Texas Instruments | TPS3823-33DBVR |   | B |   |
| 12 | 330-0027 | 1 | PS1 | DC/DC converter, isolated, 5 V in / 5 V out, 1 W | SIP-4 | Traco Power | TEA 1-0505 |   | C |   |
| 13 | 340-0071 | 1 | Q1 | MOSFET, P-ch, 60 V 50 A, 15 mohm | DPAK (TO-252) | Vishay Siliconix | SUD50P06-15-GE3 |   | B | Reverse-battery FET |
| 14 | 340-0004 | 2 | Q2, Q3 | MOSFET, N-ch, 50 V 200 mA | SOT-23 | onsemi | BSS138LT1G | Diodes Inc. BSS138-7-F | B |   |
| 15 | 350-0033 | 5 | D1-D5 | TVS, unidirectional, 24 V, 1500 W | SMC (DO-214AB) | Littelfuse | SMCJ24A | Vishay SMCJ24A-E3/57T | B |   |
| 16 | 350-0041 | 1 | D6 | TVS array, RS-485, +12/-7 V | SOT-23 | Littelfuse | SM712-02HTG | Semtech SM712.TCT | B |   |
| 17 | 350-0042 | 1 | D7 | ESD protector, dual, CAN bus, 24 V | SOT-23 | onsemi | NUP2105LT1G |   | B |   |
| 18 | 352-0012 | 1 | D8 | Diode, Zener, 12 V 500 mW | SOD-123 | Diodes Inc. | BZT52C12-7-F |   | B |   |
| 19 | 352-0001 | 1 | D9 | Diode, switching, 100 V | SOD-123 | Diodes Inc. | 1N4148W-7-F |   | B |   |
| 20 | 352-0020 | 4 | D10-D13 | Diode, Schottky, dual series, 30 V 200 mA | SOT-23 | onsemi | BAT54SLT1G |   | B |   |
| 21 | 356-0003 | 5 | D14-D18 | LED, green | 0805 | Lite-On | LTST-C170KGKT |   | A |   |
| 22 | 356-0001 | 2 | D19, D20 | LED, red | 0805 | Lite-On | LTST-C170KRKT |   | A |   |
| 23 | 356-0002 | 2 | D21, D22 | LED, yellow | 0805 | Lite-On | LTST-C170KSKT |   | A |   |
| 24 | 360-0052 | 1 | L1 | Inductor, shielded, 33 uH, 20% | 12.5 x 12.5 x 6 mm | Bourns | SRR1260-330M | Bourns SRR1260A-330M | B |   |
| 25 | 362-0007 | 1 | L2 | Choke, common mode, CAN, 51 uH | 4532 | TDK | ACT45B-510-2P-TL003 |   | B |   |
| 26 | 364-0002 | 3 | FB1-FB3 | Ferrite bead, 220 ohm @ 100 MHz, 2 A | 0805 | Murata | BLM21PG221SN1D |   | A |   |
| 27 | 370-0008 | 1 | Y1 | Crystal, 8.000 MHz, 18 pF | 5.0 x 3.2 mm, 2-pad | Abracon | ABM3-8.000MHZ-D2Y-T |   | B |   |
| 28 | 380-0010 | 1 | F1 | Fuse, mini blade, 10 A, 32 V | Mini (ATM) | Littelfuse | 0297010.WXNV |   | C |   |
| 29 | 380-0031 | 1 | XF1 | Fuse holder, mini blade, PC mount | Through-hole | Keystone | 3568 |   | C |   |
| 30 | 382-0006 | 1 | K1 | Relay, DPDT, 2 A, 5 VDC coil, high sensitivity | Through-hole | Omron | G5V-2-H1-DC5 |   | C | Fault output |
| 31 | 410-0102 | 1 | J1 | Header, pluggable, 2-pos, 5.08 mm, RA | Through-hole | Phoenix Contact | 1757242 |   | C |   |
| 32 | 410-0108 | 1 | J2 | Header, pluggable, 8-pos, 5.08 mm, RA | Through-hole | Phoenix Contact | 1757307 |   | C |   |
| 33 | 410-0103 | 3 | J3-J5 | Header, pluggable, 3-pos, 5.08 mm, RA | Through-hole | Phoenix Contact | 1757255 |   | C |   |
| 34 | 410-0202 | 1 | P1 | Plug, screw clamp, 2-pos, 5.08 mm | — | Phoenix Contact | 1757019 |   | C | Bag with board |
| 35 | 410-0208 | 1 | P2 | Plug, screw clamp, 8-pos, 5.08 mm | — | Phoenix Contact | 1757077 |   | C | Bag with board |
| 36 | 410-0203 | 3 | P3-P5 | Plug, screw clamp, 3-pos, 5.08 mm | — | Phoenix Contact | 1757022 |   | C | Bag with board |
| 37 | 412-0019 | 1 | J6 | Header, 2x5, 1.27 mm, keyed shroud (SWD) | SMT | Samtec | FTSH-105-01-L-DV-K |   | B |   |
| 38 | 420-0005 | 1 | SW1 | Switch, DIP, 8-pos, half-profile tape | SMT | CTS | 219-8MST |   | B |   |
| 39 | 420-0011 | 1 | SW2 | Switch, tactile, 6 x 6 mm, 4.3 mm | SMT | C&amp;K | PTS645SM43SMTR92 LFS |   | B |   |
| 40 | 510-2210 | 2 | C1, C2 | Cap, alum. electrolytic, 220 uF 50 V, 20% | SMT 10 x 10.2 mm | Panasonic | EEE-FK1H221P |   | B |   |
| 41 | 512-2252 | 2 | C3, C4 | Cap, ceramic, 2.2 uF 100 V X7R | 1210 | Murata | GRM32ER72A225KA35L |   | B |   |
| 42 | 512-2261 | 2 | C5, C6 | Cap, ceramic, 22 uF 25 V X7R | 1210 | Murata | GRM32ER71E226KE15L |   | B |   |
| 43 | 512-1061 | 4 | C7-C10 | Cap, ceramic, 10 uF 25 V X7R | 1206 | Samsung | CL31B106KAHNNNE |   | B |   |
| 44 | 512-1051 | 8 | C11-C18 | Cap, ceramic, 1 uF 50 V X7R | 0805 | Samsung | CL21B105KBFNNNE | Murata GRM21BR71H105KA12L | A |   |
| 45 | 512-1041 | 28 | C19-C46 | Cap, ceramic, 0.1 uF 50 V X7R 10% | 0603 | KEMET | C0603C104K5RACTU | Yageo CC0603KRX7R9BB104 | A |   |
| 46 | 512-1031 | 8 | C47-C54 | Cap, ceramic, 0.01 uF 50 V X7R 10% | 0603 | KEMET | C0603C103K5RACTU |   | A |   |
| 47 | 512-1021 | 4 | C55-C58 | Cap, ceramic, 1000 pF 50 V X7R 10% | 0603 | KEMET | C0603C102K5RACTU |   | A |   |
| 48 | 512-2701 | 2 | C59, C60 | Cap, ceramic, 27 pF 50 V C0G 5% | 0603 | KEMET | C0603C270J5GACTU |   | A |   |
| 49 | 512-2221 | 1 | C61 | Cap, ceramic, 2200 pF 50 V X7R 10% | 0603 | KEMET | C0603C222K5RACTU |   | A |   |
| 50 | 512-4701 | 0 | C62 | Cap, ceramic, 47 pF 50 V C0G 5% | 0603 | KEMET | C0603C470J5GACTU |   | — | DNP |
| 51 | 620-0050 | 1 | R1 | Res, current sense, 0.005 ohm 1% 1 W | 2512 | Vishay Dale | WSL2512R0050FEA | Bourns CRA2512-FZ-R005ELF | B |   |
| 52 | 610-1002 | 14 | R2-R15 | Res, 10 kohm 1% 1/10 W | 0603 | Yageo | RC0603FR-0710KL |   | A |   |

… (12 more rows in the original file)

## ENG-WI-014\_RevF\_Sourcing.docx

[Open the file](inputs/ENG-WI-014_RevF_Sourcing.docx) · Word document, 38 KB

#### Sourcing Parts for Lab and Pilot Builds

Owner: W. Stone, Engineering Lab. Approved: B. Graham, Director of Engineering.

##### 1. Scope

Electronic and electromechanical parts for lab fixtures, prototypes and pilot builds up to 100 assemblies. Production buys go through Materials.

##### 2. How many to have

Build quantity = assemblies x quantity per assembly, plus attrition by the ATTR class on the BOM. Round attrition up to a whole piece.

| Class | Parts                                      | Attrition                         |
|-------|--------------------------------------------|-----------------------------------|
| A     | 0603 and 0805 chips, incl. LEDs and beads  | 10%, or 20 pieces if that is more |
| B     | All other machine-placed parts             | 5%, or 2 pieces if that is more   |
| C     | Through-hole, hand-placed and bagged parts | 2%, or 1 piece if that is more    |

##### 3. Crib stock first

- Use what is free in the Engineering crib (on hand less allocated) before buying, then buy the balance. It is fine to mix crib and purchased stock on a line.

- Do not use lots on QA HOLD, or lots whose date code is more than five years old at the build date. Solderability is not worth the argument.

- Crib stock is already expensed. Carry it at no charge.

##### 4. Where to buy

Franchised distributors with an open account only. No brokers or marketplace sellers.

| Distributor             | Account   | Freight per order                       | Transit (business days) |
|-------------------------|-----------|-----------------------------------------|-------------------------|
| Harbeck Electronics     | 118-40772 | \$12.95                                 | 2                       |
| Lehigh Component Supply | 5531      | Free at \$250 and up, otherwise \$18.00 | 1                       |
| Norvane Components      | SSC-2207  | \$28.00                                 | 4                       |

Stock items ship the business day after the PO is released. Anything not in stock ships on the date the distributor gives. Dock date is ship date plus transit. Receiving is closed on company holidays (2026: Jan 1, Jan 19, Feb 16, Apr 3, May 25). We are sales-tax exempt.

##### 5. Choosing the source

- Compare the total cost of the line: order quantity x unit price, plus tariff where the distributor adds it. Observe minimums and multiples. Take a higher price break when it makes the line total lower.

- Award each line to the lowest total that can put the full quantity on the dock by the need date.

- Keep a line with one distributor. Split it only when nobody can cover it alone by the need date and two together can; use the cheapest split.

- If it cannot be had by the need date at all, award to whoever is earliest and call it out, with how many assemblies we can complete meanwhile.

- Freight is added per requisition. It does not enter the line comparison.

##### 6. Alternates

- An approved alternate on the BOM is equal to the primary part. Buy whichever is cheaper.

- Anything else a distributor offers needs the responsible engineer's approval before it is bought.

##### 7. What goes to Purchasing

- A sourced BOM: every BOM line, with build quantity, crib draw, buy quantity, the line total at each distributor, the award, unit price, dock date and factory lead time.

- A requisition on Form PUR-208 for each distributor.

## EngLab\_crib\_onhand\_20260120.csv

[Open the file](inputs/EngLab_crib_onhand_20260120.csv) · CSV table, 4 KB

| Bin | Part No | Mfr Part No | Description | Lot | Date Code (YYWW) | On Hand | Allocated (other jobs) | Status |
|---|---|---|---|---|---|---|---|---|
| A-03-1 | 310-0288 | STM32F103C8T6 | IC, MCU, Cortex-M3, 64 KB flash | L21-0166 | 2122 | 37 | 0 | OK |
| A-03-2 | 310-0431 | STM32G431CBT6 | IC, MCU, Cortex-M4, 128 KB flash, 170 MHz | L24-0418 | 2437 | 14 | 14 | OK |
| A-03-3 | 312-0054 | SN65HVD230DR | IC, CAN transceiver, 3.3 V | L20-0301 | 2031 | 88 | 0 | OK |
| A-03-4 | 312-0088 | TCAN1042HVDR | IC, CAN FD transceiver, 5 V, 70 V bus fault | L23-0077 | 2310 | 61 | 12 | OK |
| A-04-1 | 318-0040 | TPS1H100BQPWPRQ1 | IC, smart high-side switch, 40 V 100 mohm, analog current sense | L25-0203 | 2506 | 18 | 12 | OK |
| A-04-2 | 316-0008 | LM2596S-5.0/NOPB | IC, buck converter, 5 V 3 A | L22-0107 | 2214 | 41 | 10 | OK |
| A-04-3 | 322-0009 | 24LC256-I/SN | IC, EEPROM, 256 kbit, I2C | L19-0311 | 1928 | 95 | 0 | OK |
| A-04-4 | 324-0013 | TPS3823-33DBVR | IC, supervisor/watchdog, 2.93 V | L24-0126 | 2409 | 30 | 0 | OK |
| A-04-5 | 326-0003 | LM393DR | IC, dual comparator | L23-0288 | 2332 | 410 | 0 | OK |
| A-05-1 | 326-0011 | MCP6002T-I/SN | IC, dual op amp, 1 MHz | L24-0055 | 2405 | 265 | 40 | OK |
| A-05-2 | 328-0002 | ULN2003ADR | IC, 7-ch Darlington array | L22-0340 | 2238 | 190 | 0 | OK |
| B-01-1 | 340-0004 | BSS138LT1G | MOSFET, N-ch, 50 V 200 mA | L24-0090 | 2402 | 640 | 150 | OK |
| B-01-2 | 340-0019 | IRLML6402TRPBF | MOSFET, P-ch, 20 V 3.7 A | L23-0210 | 2327 | 820 | 0 | OK |
| B-01-3 | 340-0022 | IRLZ44NPBF | MOSFET, N-ch, 55 V 47 A, TO-220 | L21-0045 | 2110 | 64 | 0 | OK |
| B-01-5 | 350-0033 | SMCJ24A | TVS, unidirectional, 24 V, 1500 W | L22-0245 | 2231 | 75 | 0 | OK |
| B-01-6 | 350-0012 | SMBJ15A | TVS, unidirectional, 15 V, 600 W | L24-0177 | 2419 | 930 | 300 | OK |
| B-01-7 | 352-0001 | 1N4148W-7-F | Diode, switching, 100 V | L23-0150 | 2318 | 1870 | 200 | OK |
| B-01-8 | 352-0030 | SS34 | Diode, Schottky, 40 V 3 A, SMA | L23-0312 | 2340 | 1105 | 0 | OK |
| B-02-1 | 356-0001 | LTST-C170KRKT | LED, red | L22-0019 | 2149 | 410 | 60 | OK |
| B-02-2 | 356-0003 | LTST-C170KGKT | LED, green | L25-0311 | 2514 | 300 | 0 | QA HOLD |
| B-02-3 | 356-0009 | LTST-C190KGKT | LED, green, 0603 | L22-0020 | 2150 | 2200 | 0 | OK |
| B-03-1 | 360-0018 | SRN6045-100M | Inductor, semi-shielded, 10 uH | L23-0401 | 2345 | 140 | 0 | OK |
| B-03-4 | 370-0002 | ABLS-16.000MHZ-B4-T | Crystal, 16.000 MHz, 18 pF | L22-0119 | 2216 | 85 | 0 | OK |
| B-05-1 | 512-1041 | C0603C104K5RACTU | Cap, ceramic, 0.1 uF 50 V X7R 10% | L25-0088 | 2446 | 4000 | 3500 | OK |
| B-05-2 | 512-1031 | C0603C103K5RACTU | Cap, ceramic, 0.01 uF 50 V X7R 10% | L24-0301 | 2422 | 2650 | 400 | OK |
| B-05-3 | 512-1043 | C0805C104K5RACTU | Cap, ceramic, 0.1 uF 50 V X7R, 0805 | L23-0055 | 2305 | 3850 | 0 | OK |
| B-05-4 | 512-1012 | GRM188R61E106MA73D | Cap, ceramic, 10 uF 25 V X5R, 0603 | L24-0188 | 2420 | 1600 | 800 | OK |
| B-05-5 | 512-1011 | C0603C101J5GACTU | Cap, ceramic, 100 pF 50 V C0G, 0603 | L22-0208 | 2221 | 2900 | 0 | OK |
| B-05-6 | 512-2701 | C0603C270J5GACTU | Cap, ceramic, 27 pF 50 V C0G 5% | L18-0207 | 1822 | 3100 | 0 | OK |
| B-06-1 | 510-2210 | EEE-FK1H221P | Cap, alum. electrolytic, 220 uF 50 V, 20% | L19-0090 | 1911 | 120 | 0 | OK |
| B-06-2 | 510-1010 | EEE-FK1E101P | Cap, alum. electrolytic, 100 uF 25 V | L23-0244 | 2330 | 310 | 0 | OK |
| B-07-1 | 610-1002 | RC0603FR-0710KL | Res, 10 kohm 1% 1/10 W | L25-0019 | 2451 | 5000 | 1200 | OK |
| B-07-2 | 610-1001 | RC0603FR-071KL | Res, 1 kohm 1% 1/10 W | L24-0222 | 2415 | 900 | 500 | OK |
| B-07-3 | 610-4701 | RC0603FR-074K7L | Res, 4.7 kohm 1% 1/10 W | L24-0223 | 2415 | 3300 | 0 | OK |
| B-07-4 | 610-3301 | RC0603FR-073K3L | Res, 3.3 kohm 1% 1/10 W, 0603 | L23-0198 | 2325 | 4100 | 0 | OK |
| B-07-5 | 610-1003 | RC0603FR-07100KL | Res, 100 kohm 1% 1/10 W | L23-0199 | 2325 | 2120 | 300 | OK |
| B-07-6 | 612-1002 | RC1206FR-0710KL | Res, 10 kohm 1% 1/4 W, 1206 | L22-0303 | 2235 | 1750 | 0 | OK |
| B-07-7 | 610-4992 | RC0603FR-0749K9L | Res, 49.9 kohm 1% 1/10 W, 0603 | L24-0224 | 2415 | 3800 | 0 | OK |
| B-07-8 | 610-2200 | RC0603FR-07220RL | Res, 220 ohm 1% 1/10 W, 0603 | L21-0099 | 2116 | 2460 | 0 | OK |
| B-07-9 | 610-0000 | RC0603JR-070RL | Res, 0 ohm jumper | L22-0180 | 2217 | 1440 | 0 | OK |
| C-01-1 | 382-0002 | G5LE-14-DC12 | Relay, SPDT, 10 A, 12 VDC coil | L22-0150 | 2219 | 33 | 0 | OK |
| C-02-1 | 380-0010 | 0297010.WXNV | Fuse, mini blade, 10 A, 32 V | L24-0510 | 2440 | 26 | 0 | OK |
| C-02-2 | 380-0012 | 0297015.WXNV | Fuse, mini blade, 15 A, 32 V | L24-0511 | 2440 | 60 | 0 | OK |
| C-02-3 | 382-0006 | G5V-2-H1-DC5 | Relay, DPDT, 2 A, 5 VDC coil, high sensitivity | L25-0140 | 2503 | 20 | 8 | OK |
| C-02-4 | 380-0044 | 0217002.MXP | Fuse, 5 x 20 mm, 2 A fast | L20-0118 | 2012 | 210 | 0 | OK |
| C-03-1 | 410-0122 | 1757268 | Header, pluggable, 4-pos, 5.08 mm, RA | L23-0065 | 2307 | 48 | 20 | OK |
| C-03-2 | 410-0202 | 1757019 | Plug, screw clamp, 2-pos, 5.08 mm | L23-0066 | 2307 | 9 | 0 | OK |
| C-03-3 | 410-0222 | 1757035 | Plug, screw clamp, 4-pos, 5.08 mm | L23-0067 | 2307 | 46 | 20 | OK |
| C-04-1 | 412-0003 | TSW-110-07-G-D | Header, 2x10, 2.54 mm | L24-0035 | 2403 | 120 | 0 | OK |
| C-04-2 | 420-0002 | EVQ-PAC04M | Switch, tactile, 6 x 6 mm, TH | L19-0222 | 1925 | 75 | 0 | OK |

## Harbeck\_BOMtool\_export\_20260120.xlsx

[Open the file](inputs/Harbeck_BOMtool_export_20260120.xlsx) · Excel workbook, 16 KB

**Sheet: BOM Tool Results**

| Harbeck Electronics - BOM Tool |   | Price and availability export |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Account |   | 118-40772  Stourbridge Signal Company |   |   |   |   |   |   |   |   |   |   |   |   |   |
| List name |   | XLD4 PILOT 8140-0226C |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Exported |   | 01/20/2026 13:42 ET by e.taylor |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Note |   | Prices USD. Tariff % is added to the line total at checkout. Next Avail = date balance is scheduled to ship. Stock subject to prior sale. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Customer Ref | Harbeck Part No. | Manufacturer | Mfr Part No. | Packaging | In Stock | Next Avail | Min Qty | Multiple | Mfr Std Lead (wks) | Part Status | Origin | Tariff % | Break 1 Qty | Break 1 Price | Break 2 Qty |
| 310-0431 | HB7225278-TY | STMicroelectronics | STM32G431CBT6 | Tray | 5624 |   | 1 | 1 | 18 | Active | TW | 0 | 1 | 6.087 | 10 |
| 312-0088 | HB4142828-CT | Texas Instruments | TCAN1042HVDR | Cut Tape | 5664 |   | 1 | 1 | 12 | Active | MY | 0 | 1 | 1.882 | 10 |
| 312-0102 | HB8222560-CT | Texas Instruments | THVD1450DR | Cut Tape | 2535 |   | 1 | 1 | 12 | Active | MY | 0 | 1 | 1.969 | 10 |
| 314-0017 | HB5007613-CT | Texas Instruments | ISO7731DWR | Cut Tape | 1616 |   | 1 | 1 | 14 | Active | PH | 0 | 1 | 2.446 | 10 |
| 316-0055 | HB8670567-CT | Texas Instruments | LM5164DDAR | Cut Tape | 1023 |   | 1 | 1 | 16 | Active | MY | 0 | 1 | 3.273 | 10 |
| 316-0021 | HB7791887-CT | Texas Instruments | TLV1117-33CDCYR | Cut Tape | 607 |   | 1 | 1 | 12 | Active | MX | 0 | 1 | 0.5901 | 10 |
| 318-0040 | HB9059105-CT | Texas Instruments | TPS1H100BQPWPRQ1 | Cut Tape | 96 | 2026-03-16 | 1 | 1 | 18 | Active | MY | 0 | 1 | 2.283 | 10 |
| 320-0066 | HB8206719-CT | Texas Instruments | INA240A1DR | Cut Tape | 783 |   | 1 | 1 | 12 | Active | PH | 0 | 1 | 2.973 | 10 |
| 322-0009 | HB7469638-CT | Microchip | 24LC256T-I/SN | Cut Tape | 845 |   | 1 | 1 | 8 | Active | TH | 0 | 1 | 1.13 | 10 |
| 322-0009 | HB9737022-TU | Microchip | 24LC256-I/SN | Tube | 2210 |   | 1 | 1 | 8 | Active | TH | 0 | 1 | 1.193 | 10 |
| 324-0013 | HB6446296-CT | Texas Instruments | TPS3823-33DBVR | Cut Tape | 355 |   | 1 | 1 | 12 | Active | MY | 0 | 1 | 1.361 | 10 |
| 330-0027 | HB2243313-BK | Traco Power | TEA 1-0505 | Bulk | 462 |   | 1 | 1 | 14 | Active | CN | 25 | 1 | 4.883 | 10 |
| 340-0071 | HB9049350-CT | Vishay Siliconix | SUD50P06-15-GE3 | Cut Tape | 5720 |   | 1 | 1 | 30 | NRND | TW | 0 | 1 | 2.105 | 10 |
| 340-0004 | HB5905925-CT | onsemi | BSS138LT1G | Cut Tape | 283 |   | 1 | 1 | 16 | Active | MY | 0 | 1 | 0.1775 | 10 |
| 350-0033 | HB8509212-CT | Littelfuse | SMCJ24A | Cut Tape | 1406 |   | 1 | 1 | 14 | Active | CN | 25 | 1 | 0.5627 | 10 |
| 350-0041 | HB4089205-CT | Littelfuse | SM712-02HTG | Cut Tape | 293 |   | 1 | 1 | 12 | Active | CN | 25 | 1 | 0.9485 | 10 |
| 350-0042 | HB7443993-CT | onsemi | NUP2105LT1G | Cut Tape | 684 |   | 1 | 1 | 14 | Active | MY | 0 | 1 | 0.3157 | 10 |
| 352-0012 | HB2434976-CT | Diodes Inc. | BZT52C12-7-F | Cut Tape | 1500 |   | 1 | 1 | 12 | Active | CN | 25 | 1 | 0.1412 | 10 |
| 352-0001 | HB9557301-CT | Diodes Inc. | 1N4148W-7-F | Cut Tape | 2016 |   | 1 | 1 | 10 | Active | CN | 25 | 1 | 0.0903 | 10 |
| 352-0020 | HB3315764-CT | onsemi | BAT54SLT1G | Cut Tape | 3088 |   | 1 | 1 | 14 | Active | MY | 0 | 1 | 0.1541 | 10 |
| 356-0003 | HB2949640-CT | Lite-On | LTST-C170KGKT | Cut Tape | 3315 |   | 1 | 1 | 12 | Active | CN | 25 | 1 | 0.1693 | 10 |
| 356-0001 | HB5118828-CT | Lite-On | LTST-C170KRKT | Cut Tape | 1785 |   | 1 | 1 | 12 | Active | CN | 25 | 1 | 0.1484 | 10 |
| 356-0002 | HB5934836-CT | Lite-On | LTST-C170KSKT | Cut Tape | 236 |   | 1 | 1 | 12 | Active | CN | 25 | 1 | 0.1547 | 10 |
| 360-0052 | HB9285048-CT | Bourns | SRR1260-330M | Cut Tape | 0 | 2026-03-27 | 1 | 1 | 16 | Active | CN | 25 | 1 | 1.233 | 10 |
| 360-0052 | HB4068402-CT | Bourns | SRR1260A-330M | Cut Tape | 388 |   | 1 | 1 | 16 | Active | CN | 25 | 1 | 1.216 | 10 |
| 362-0007 | HB5194028-CT | TDK | ACT45B-510-2P-TL003 | Cut Tape | 0 | 2026-03-20 | 1 | 1 | 26 | Active | CN | 25 | 1 | 1.609 | 10 |
| 364-0002 | HB6561396-CT | Murata | BLM21PG221SN1D | Cut Tape | 873 |   | 1 | 1 | 16 | Active | JP | 0 | 1 | 0.0762 | 10 |
| 370-0008 | HB2855423-CT | Abracon | ABM3-8.000MHZ-D2Y-T | Cut Tape | 2115 |   | 1 | 1 | 14 | Active | CN | 25 | 1 | 0.7139 | 10 |
| 380-0010 | HB6814567-BK | Littelfuse | 0297010.WXNV | Bulk | 1240 |   | 1 | 1 | 8 | Active | MX | 0 | 1 | 0.2807 | 10 |
| 380-0031 | HB4091537-BK | Keystone | 3568 | Bulk | 4792 |   | 1 | 1 | 6 | Active | US | 0 | 1 | 1.107 | 10 |
| 382-0006 | HB2110009-BK | Omron | G5V-2-H1-DC5 | Bulk | 0 | 2026-03-06 | 1 | 1 | 18 | Active | CN | 25 | 1 | 2.73 | 10 |
| 410-0102 | HB8133613-BK | Phoenix Contact | 1757242 | Bulk | 2800 |   | 1 | 1 | 8 | Active | DE | 10 | 1 | 0.9541 | 10 |
| 410-0108 | HB3818061-BK | Phoenix Contact | 1757307 | Bulk | 1570 |   | 1 | 1 | 8 | Active | DE | 10 | 1 | 3.12 | 10 |
| 410-0103 | HB5423819-BK | Phoenix Contact | 1757255 | Bulk | 4825 |   | 1 | 1 | 8 | Active | DE | 10 | 1 | 1.321 | 10 |
| 410-0202 | HB4344468-BK | Phoenix Contact | 1757019 | Bulk | 301 |   | 1 | 1 | 8 | Active | DE | 10 | 1 | 2.748 | 10 |
| 410-0208 | HB3527361-BK | Phoenix Contact | 1757077 | Bulk | 7136 |   | 1 | 1 | 8 | Active | DE | 10 | 1 | 9.228 | 10 |
| 410-0203 | HB9686862-BK | Phoenix Contact | 1757022 | Bulk | 1224 |   | 1 | 1 | 8 | Active | DE | 10 | 1 | 3.714 | 10 |
| 412-0019 | HB9276774-BK | Samtec | FTSH-105-01-L-DV-K | Bulk | 37 | 2026-02-24 | 1 | 1 | 5 | Active | US | 0 | 1 | 3.124 | 10 |
| 420-0005 | HB8423370-BK | CTS | 219-8MST | Bulk | 828 |   | 1 | 1 | 12 | Active | TW | 0 | 1 | 1.678 | 10 |
| 420-0011 | HB5266836-BK | C&amp;K | PTS645SM43SMTR92 LFS | Bulk | 1502 |   | 1 | 1 | 12 | Active | CN | 25 | 1 | 0.2925 | 10 |
| 510-2210 | HB3338857-CT | Panasonic | EEE-FK1H221P | Cut Tape | 891 |   | 1 | 1 | 22 | Active | JP | 0 | 1 | 1.126 | 10 |
| 512-2252 | HB8391493-CT | Murata | GRM32ER72A225KA35L | Cut Tape | 813 |   | 1 | 1 | 18 | Active | JP | 0 | 1 | 0.5874 | 10 |
| 512-2261 | HB8686953-CT | Murata | GRM32ER71E226KE15L | Cut Tape | 2445 |   | 1 | 1 | 18 | Active | JP | 0 | 1 | 1.001 | 10 |
| 512-1061 | HB2603407-CT | Samsung | CL31B106KAHNNNE | Cut Tape | 865 |   | 1 | 1 | 14 | Active | CN | 25 | 1 | 0.1685 | 10 |
| 512-1051 | HB3164065-CT | Samsung | CL21B105KBFNNNE | Cut Tape | 36662 |   | 1 | 1 | 14 | Active | CN | 25 | 1 | 0.3421 | 10 |
| 512-1051 | HB3164065-RL | Samsung | CL21B105KBFNNNE | Full Reel | 36000 |   | 3000 | 3000 | 14 | Active | CN | 25 | 3000 | 0.0109 |   |
| 512-1051 | HB7179567-CT | Murata | GRM21BR71H105KA12L | Cut Tape | 88000 |   | 1 | 1 | 18 | Active | CN | 25 | 1 | 0.5483 | 10 |
| 512-1051 | HB7179567-RL | Murata | GRM21BR71H105KA12L | Full Reel | 87000 |   | 3000 | 3000 | 18 | Active | CN | 25 | 3000 | 0.0174 |   |
| 512-1041 | HB3062830-CT | KEMET | C0603C104K5RACTU | Cut Tape | 79131 |   | 1 | 1 | 14 | Active | MX | 0 | 1 | 0.2647 | 10 |
| 512-1041 | HB3062830-RL | KEMET | C0603C104K5RACTU | Full Reel | 75000 |   | 5000 | 5000 | 14 | Active | MX | 0 | 5000 | 0.0084 |   |
| 512-1041 | HB2014888-CT | Yageo | CC0603KRX7R9BB104 | Cut Tape | 911000 |   | 1 | 1 | 12 | Active | MX | 0 | 1 | 0.1634 | 10 |
| 512-1041 | HB2014888-RL | Yageo | CC0603KRX7R9BB104 | Full Reel | 910000 |   | 5000 | 5000 | 12 | Active | MX | 0 | 5000 | 0.0052 |   |
| 512-1031 | HB2044569-CT | KEMET | C0603C103K5RACTU | Cut Tape | 215381 |   | 1 | 1 | 14 | Active | MX | 0 | 1 | 0.223 | 10 |
| 512-1031 | HB2044569-RL | KEMET | C0603C103K5RACTU | Full Reel | 215000 |   | 5000 | 5000 | 14 | Active | MX | 0 | 5000 | 0.0071 |   |

… (30 more rows and more columns in the original file)

## Lehigh\_Quote\_LQ-60417.pdf

[Open the file](inputs/Lehigh_Quote_LQ-60417.pdf) · PDF, 12 KB

```
--- page 1 of 2 ---
Lehigh Component Supply  |  Quotation LQ-60417
Page 1
Lehigh Component Supply
2180 Avenue C, Allentown, PA 18103
Franchised distributor, electronic and electromechanical components
QUOTATION LQ-60417
Date: January 20, 2026
Prices firm through: February 3, 2026
Inside sales: Madison Day
To: Emma Taylor, Purchasing, Stourbridge Signal Company, Scranton, PA
Customer account: 5531
Your reference: XLD-4 pilot, BOM 8140-0226 Rev C
Terms: Net 30. Ships from Allentown on our truck.
Freight: no charge on orders of $250 or more, otherwise $18.00
Tariff: included in all unit prices
Ln
Your P/N
Manufacturer
Mfr P/N quoted
Avail
now
Balance
ships
Fcty
wks
Min /
mult
1+
50+
100+
500+
1000+
Full
reel
Remarks
1
310-0431
STMicroelectronics
STM32G431CBT6
316
18
1
6.3420
4.5850
4.2850
3.7280
3.3420
2
312-0088
Texas Instruments
TCAN1042HVDR
1,848
12
1
1.8940
1.3700
1.2800
1.1140
0.9984
3
312-0102
Texas Instruments
THVD1450DR
0
2/18/26
12
1
2.0640
1.4920
1.3940
1.2130
1.0880
4
314-0017
Texas Instruments
ISO7731DWR
2,847
14
1
2.4140
1.7450
1.6310
1.4190
1.2720
5
316-0055
Texas Instruments
LM5164DDAR
30
2/20/26
16
1
3.0500
2.2050
2.0610
1.7930
1.6070
6
316-0021
Texas Instruments
TLV1117-33CDCYR
464
12
1
0.6287
0.4545
0.4248
0.3696
0.3313
7
318-0040
Texas Instruments
TPS1H100BQPWPRQ1
0
3/30/26
18
1
2.5180
1.8200
1.7010
1.4800
1.3270
8
318-0040
Texas Instruments
TPS1H100AQPWPRQ1
1,480
18
1
2.2920
1.6570
1.5480
1.3470
1.2080
SUBSTITUTE offered for
Ln 7. Version A, in stock.
9
320-0066
Texas Instruments
INA240A1DR
0
4/6/26
12
1
3.0380
2.1960
2.0530
1.7860
1.6010
10
320-0066
Texas Instruments
INA240A1PWR
860
12
1
2.7040
1.9550
1.8270
1.5890
1.4250
SUBSTITUTE offered for
Ln 9. TSSOP-8 package,
in stock.
11
322-0009
Microchip
24LC256T-I/SN
830
8
1
1.2700
0.9180
0.8580
0.7464
0.6692
12
324-0013
Texas Instruments
TPS3823-33DBVR
720
12
1
1.4060
1.0160
0.9500
0.8265
0.7410
13
330-0027
Traco Power
TEA 1-0505
NO BID, line not carried
14
340-0071
Vishay Siliconix
SUD50P06-15-GE3
630
30
1
2.2540
1.6300
1.5230
1.3250
1.1880
NRND per mfr
15
340-0004
onsemi
BSS138LT1G
254
16
1
0.1737
0.1256
0.1174
0.1021
0.0916
16
350-0033
Littelfuse
SMCJ24A
212
14
1
0.6527
0.4719
0.4410
0.3837
0.3440
17
350-0041
Littelfuse
SM712-02HTG
7,200
12
1
1.1810
0.8541
0.7982
0.6945
0.6226
18
350-0041
Semtech
SM712.TCT
540
12
1
1.2410
0.8975
0.8388
0.7297
0.6542
Your approved alternate
19
350-0042
onsemi
NUP2105LT1G
NO BID, line not carried
20
352-0012
Diodes Inc.
BZT52C12-7-F
NO BID, line not carried
21
352-0001
Diodes Inc.
1N4148W-7-F
1,815
10
1
0.1109
0.0802
0.0750
0.0652
0.0585
22
352-0020
onsemi
BAT54SLT1G
906
14
1
0.1525
0.1102
0.1030
0.0896
0.0804
23
356-0003
Lite-On
LTST-C170KGKT
352
12
1
0.2044
0.1478
0.1381
0.1202
0.1077
24
356-0001
Lite-On
LTST-C170KRKT
1,164
12
1
0.1910
0.1381
0.1290
0.1123
0.1006
25
356-0002
Lite-On
LTST-C170KSKT
4,416
12
1
0.2063
0.1492
0.1394
0.1213
0.1087
26
360-0052
Bourns
SRR1260-330M
844
16
1
1.5660
1.1320
1.0580
0.9204
0.8252
27
362-0007
TDK
ACT45B-510-2P-TL003
0
4/10/26
26
1
2.0410
1.4760
1.3790
1.2000
1.0760
28
364-0002
Murata
BLM21PG221SN1D
1,695
16
1
0.0799
0.0578
0.0540
0.0470
0.0421
29
370-0008
Abracon
ABM3-8.000MHZ-D2Y-T
NO BID, line not carried

--- page 2 of 2 ---
Lehigh Component Supply  |  Quotation LQ-60417
Page 2
Ln
Your P/N
Manufacturer
Mfr P/N quoted
Avail
now
Balance
ships
Fcty
wks
Min /
mult
1+
50+
100+
500+
1000+
Full
reel
Remarks
30
380-0010
Littelfuse
0297010.WXNV
1,070
8
1
0.2390
0.2018
0.1959
0.1763
31
380-0031
Keystone
3568
140
6
1
0.9310
0.7860
0.7631
0.6868
32
382-0006
Omron
G5V-2-H1-DC5
0
2/27/26
18
1
3.3910
2.8630
2.7800
2.5020
33
410-0102
Phoenix Contact
1757242
2,665
8
1
0.9016
0.7612
0.7390
0.6651
34
410-0108
Phoenix Contact
1757307
4,384
8
1
2.6860
2.2670
2.2010
1.9810
35
410-0103
Phoenix Contact
1757255
1,860
8
1
1.2270
1.0360
1.0050
0.9049
36
410-0202
Phoenix Contact
1757019
833
8
1
2.5920
2.1880
2.1240
1.9120
37
410-0208
Phoenix Contact
1757077
1,816
8
1
9.2200
7.7840
7.5580
6.8020
38
410-0203
Phoenix Contact
1757022
274
8
1
3.6160
3.0530
2.9640
2.6680
39
412-0019
Samtec
FTSH-105-01-L-DV-K
718
5
1
3.6720
3.1000
3.0100
2.7090
40
420-0005
CTS
219-8MST
1,118
12
1
1.4520
1.2260
1.1900
1.0710
41
420-0011
C&K
PTS645SM43SMTR92 LFS
1,630
12
1
0.3356
0.2833
0.2751
0.2476
42
510-2210
Panasonic
EEE-FK1H221P
560
22
1
1.1350
0.8208
0.7671
0.6674
0.5984
43
512-2252
Murata
GRM32ER72A225KA35L
3,040
18
1
0.6528
0.4720
0.4411
0.3838
0.3441
44
512-2261
Murata
GRM32ER71E226KE15L
480
18
1
1.0910
0.7884
0.7368
0.6411
0.5747
45
512-1061
Samsung
CL31B106KAHNNNE
501
14
1
0.2227
0.1610
0.1504
0.1309
0.1173
46
512-1051
Samsung
CL21B105KBFNNNE
339,000
14
3,000
0.0140
47
512-1041
KEMET
C0603C104K5RACTU
195,000
14
5,000
0.0083
48
512-1031
KEMET
C0603C103K5RACTU
385,000
14
5,000
0.0070
49
512-1021
KEMET
C0603C102K5RACTU
240,000
14
5,000
0.0070
50
512-2701
KEMET
C0603C270J5GACTU
415,000
14
5,000
0.0105
51
512-2221
KEMET
C0603C222K5RACTU
110,000
14
5,000
0.0079
52
620-0050
Vishay Dale
WSL2512R0050FEA
560
24
1
1.3330
0.9640
0.9010
0.7838
0.7027
53
610-1002
Yageo
RC0603FR-0710KL
125,000
12
5,000
0.0041
54
610-1001
Yageo
RC0603FR-071KL
220,000
12
5,000
0.0039
55
610-4701
Yageo
RC0603FR-074K7L
280,000
12
5,000
0.0038
56
610-1000
Yageo
RC0603FR-07100RL
55,000
12
5,000
0.0040
57
612-1200
Yageo
RC1206FR-07120RL
255,000
12
5,000
0.0073
58
610-1003
Yageo
RC0603FR-07100KL
190,000
12
5,000
0.0039
59
610-4533
Yageo
RC0603FR-07453KL
20,000
12
5,000
0.0042
60
610-1433
Yageo
RC0603FR-07143KL
395,000
12
5,000
0.0039
61
610-4122
Yageo
RC0603FR-0741K2L
220,000
12
5,000
0.0042
62
610-2201
Yageo
RC0603FR-072K2L
285,000
12
5,000
0.0042
63
610-0000
Yageo
RC0603JR-070RL
280,000
12
5,000
0.0033
Unit prices in USD. Available stock is subject to prior sale. "Balance ships" is the date scheduled stock leaves Allentown. "Fcty wks" is the manufacturer's current standard lead time. Chip
resistors and capacitors are sold in full reels only. All product is purchased directly from the manufacturer.
```

## Norvane\_PA\_8140-0226\_20260120.csv

[Open the file](inputs/Norvane_PA_8140-0226_20260120.csv) · CSV table, 22 KB

| cust\_pn | norvane\_sku | mfr | mpn | status | stock\_qty | next\_receipt\_ship\_date | moq | order\_mult | factory\_lead\_wks | coo | tariff\_pct | break\_qty | unit\_price\_usd |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 310-0431 | NV-40950 | STMicroelectronics | STM32G431CBT6 | ACTIVE | 2250 |   | 250 | 250 | 18 | TW | 0.0 | 250 | 3.6250 |
| 310-0431 | NV-40950 | STMicroelectronics | STM32G431CBT6 | ACTIVE | 2250 |   | 250 | 250 | 18 | TW | 0.0 | 500 | 3.3550 |
| 310-0431 | NV-40950 | STMicroelectronics | STM32G431CBT6 | ACTIVE | 2250 |   | 250 | 250 | 18 | TW | 0.0 | 1000 | 3.0080 |
| 312-0088 | NV-41570 | Texas Instruments | TCAN1042HVDR | ACTIVE | 790 |   | 1 | 1 | 12 | MY | 0.0 | 1 | 1.7220 |
| 312-0088 | NV-41570 | Texas Instruments | TCAN1042HVDR | ACTIVE | 790 |   | 1 | 1 | 12 | MY | 0.0 | 25 | 1.3150 |
| 312-0088 | NV-41570 | Texas Instruments | TCAN1042HVDR | ACTIVE | 790 |   | 1 | 1 | 12 | MY | 0.0 | 50 | 1.2450 |
| 312-0088 | NV-41570 | Texas Instruments | TCAN1042HVDR | ACTIVE | 790 |   | 1 | 1 | 12 | MY | 0.0 | 100 | 1.1640 |
| 312-0088 | NV-41570 | Texas Instruments | TCAN1042HVDR | ACTIVE | 790 |   | 1 | 1 | 12 | MY | 0.0 | 500 | 1.0120 |
| 312-0088 | NV-41570 | Texas Instruments | TCAN1042HVDR | ACTIVE | 790 |   | 1 | 1 | 12 | MY | 0.0 | 1000 | 0.9076 |
| 312-0102 | NV-42173 | Texas Instruments | THVD1450DR | ACTIVE | 615 |   | 1 | 1 | 12 | MY | 0.0 | 1 | 1.9250 |
| 312-0102 | NV-42173 | Texas Instruments | THVD1450DR | ACTIVE | 615 |   | 1 | 1 | 12 | MY | 0.0 | 25 | 1.4690 |
| 312-0102 | NV-42173 | Texas Instruments | THVD1450DR | ACTIVE | 615 |   | 1 | 1 | 12 | MY | 0.0 | 50 | 1.3910 |
| 312-0102 | NV-42173 | Texas Instruments | THVD1450DR | ACTIVE | 615 |   | 1 | 1 | 12 | MY | 0.0 | 100 | 1.3000 |
| 312-0102 | NV-42173 | Texas Instruments | THVD1450DR | ACTIVE | 615 |   | 1 | 1 | 12 | MY | 0.0 | 500 | 1.1310 |
| 312-0102 | NV-42173 | Texas Instruments | THVD1450DR | ACTIVE | 615 |   | 1 | 1 | 12 | MY | 0.0 | 1000 | 1.0140 |
| 314-0017 | NV-42179 | Texas Instruments | ISO7731DWR | ACTIVE | 421 |   | 1 | 1 | 14 | PH | 0.0 | 1 | 2.3640 |
| 314-0017 | NV-42179 | Texas Instruments | ISO7731DWR | ACTIVE | 421 |   | 1 | 1 | 14 | PH | 0.0 | 25 | 1.8050 |
| 314-0017 | NV-42179 | Texas Instruments | ISO7731DWR | ACTIVE | 421 |   | 1 | 1 | 14 | PH | 0.0 | 50 | 1.7090 |
| 314-0017 | NV-42179 | Texas Instruments | ISO7731DWR | ACTIVE | 421 |   | 1 | 1 | 14 | PH | 0.0 | 100 | 1.5970 |
| 314-0017 | NV-42179 | Texas Instruments | ISO7731DWR | ACTIVE | 421 |   | 1 | 1 | 14 | PH | 0.0 | 500 | 1.3900 |
| 314-0017 | NV-42179 | Texas Instruments | ISO7731DWR | ACTIVE | 421 |   | 1 | 1 | 14 | PH | 0.0 | 1000 | 1.2460 |
| 316-0055 | NV-42792 | Texas Instruments | LM5164DDAR | ACTIVE | 2004 |   | 1 | 1 | 16 | MY | 0.0 | 1 | 3.3080 |
| 316-0055 | NV-42792 | Texas Instruments | LM5164DDAR | ACTIVE | 2004 |   | 1 | 1 | 16 | MY | 0.0 | 25 | 2.5250 |
| 316-0055 | NV-42792 | Texas Instruments | LM5164DDAR | ACTIVE | 2004 |   | 1 | 1 | 16 | MY | 0.0 | 50 | 2.3910 |
| 316-0055 | NV-42792 | Texas Instruments | LM5164DDAR | ACTIVE | 2004 |   | 1 | 1 | 16 | MY | 0.0 | 100 | 2.2350 |
| 316-0055 | NV-42792 | Texas Instruments | LM5164DDAR | ACTIVE | 2004 |   | 1 | 1 | 16 | MY | 0.0 | 500 | 1.9440 |
| 316-0055 | NV-42792 | Texas Instruments | LM5164DDAR | ACTIVE | 2004 |   | 1 | 1 | 16 | MY | 0.0 | 1000 | 1.7430 |
| 316-0021 | NV-43489 | Texas Instruments | TLV1117-33CDCYR | ACTIVE | 2500 |   | 2500 | 2500 | 12 | MX | 0.0 | 2500 | 0.2722 |
| 318-0040 | NV-44216 | Texas Instruments | TPS1H100BQPWPRQ1 | ACTIVE | 110 | 2026-03-23 | 1 | 1 | 18 | MY | 0.0 | 1 | 2.3060 |
| 318-0040 | NV-44216 | Texas Instruments | TPS1H100BQPWPRQ1 | ACTIVE | 110 | 2026-03-23 | 1 | 1 | 18 | MY | 0.0 | 25 | 1.7610 |
| 318-0040 | NV-44216 | Texas Instruments | TPS1H100BQPWPRQ1 | ACTIVE | 110 | 2026-03-23 | 1 | 1 | 18 | MY | 0.0 | 50 | 1.6670 |
| 318-0040 | NV-44216 | Texas Instruments | TPS1H100BQPWPRQ1 | ACTIVE | 110 | 2026-03-23 | 1 | 1 | 18 | MY | 0.0 | 100 | 1.5580 |
| 318-0040 | NV-44216 | Texas Instruments | TPS1H100BQPWPRQ1 | ACTIVE | 110 | 2026-03-23 | 1 | 1 | 18 | MY | 0.0 | 500 | 1.3560 |
| 318-0040 | NV-44216 | Texas Instruments | TPS1H100BQPWPRQ1 | ACTIVE | 110 | 2026-03-23 | 1 | 1 | 18 | MY | 0.0 | 1000 | 1.2150 |
| 320-0066 | NV-44565 | Texas Instruments | INA240A1DR | ACTIVE | 20 | 2026-03-09 | 1 | 1 | 12 | PH | 0.0 | 1 | 2.6440 |
| 320-0066 | NV-44565 | Texas Instruments | INA240A1DR | ACTIVE | 20 | 2026-03-09 | 1 | 1 | 12 | PH | 0.0 | 25 | 2.0190 |
| 320-0066 | NV-44565 | Texas Instruments | INA240A1DR | ACTIVE | 20 | 2026-03-09 | 1 | 1 | 12 | PH | 0.0 | 50 | 1.9110 |
| 320-0066 | NV-44565 | Texas Instruments | INA240A1DR | ACTIVE | 20 | 2026-03-09 | 1 | 1 | 12 | PH | 0.0 | 100 | 1.7860 |
| 320-0066 | NV-44565 | Texas Instruments | INA240A1DR | ACTIVE | 20 | 2026-03-09 | 1 | 1 | 12 | PH | 0.0 | 500 | 1.5540 |
| 320-0066 | NV-44565 | Texas Instruments | INA240A1DR | ACTIVE | 20 | 2026-03-09 | 1 | 1 | 12 | PH | 0.0 | 1000 | 1.3930 |
| 322-0009 | NV-44635 | Microchip | 24LC256T-I/SN | ACTIVE | 4125 |   | 1 | 1 | 8 | TH | 0.0 | 1 | 1.0840 |
| 322-0009 | NV-44635 | Microchip | 24LC256T-I/SN | ACTIVE | 4125 |   | 1 | 1 | 8 | TH | 0.0 | 25 | 0.8274 |
| 322-0009 | NV-44635 | Microchip | 24LC256T-I/SN | ACTIVE | 4125 |   | 1 | 1 | 8 | TH | 0.0 | 50 | 0.7834 |
| 322-0009 | NV-44635 | Microchip | 24LC256T-I/SN | ACTIVE | 4125 |   | 1 | 1 | 8 | TH | 0.0 | 100 | 0.7322 |
| 322-0009 | NV-44635 | Microchip | 24LC256T-I/SN | ACTIVE | 4125 |   | 1 | 1 | 8 | TH | 0.0 | 500 | 0.6370 |
| 322-0009 | NV-44635 | Microchip | 24LC256T-I/SN | ACTIVE | 4125 |   | 1 | 1 | 8 | TH | 0.0 | 1000 | 0.5711 |
| 324-0013 | NV-44955 | Texas Instruments | TPS3823-33DBVR | ACTIVE | 3104 |   | 1 | 1 | 12 | MY | 0.0 | 1 | 1.2400 |
| 324-0013 | NV-44955 | Texas Instruments | TPS3823-33DBVR | ACTIVE | 3104 |   | 1 | 1 | 12 | MY | 0.0 | 25 | 0.9465 |
| 324-0013 | NV-44955 | Texas Instruments | TPS3823-33DBVR | ACTIVE | 3104 |   | 1 | 1 | 12 | MY | 0.0 | 50 | 0.8962 |
| 324-0013 | NV-44955 | Texas Instruments | TPS3823-33DBVR | ACTIVE | 3104 |   | 1 | 1 | 12 | MY | 0.0 | 100 | 0.8376 |
| 324-0013 | NV-44955 | Texas Instruments | TPS3823-33DBVR | ACTIVE | 3104 |   | 1 | 1 | 12 | MY | 0.0 | 500 | 0.7287 |
| 324-0013 | NV-44955 | Texas Instruments | TPS3823-33DBVR | ACTIVE | 3104 |   | 1 | 1 | 12 | MY | 0.0 | 1000 | 0.6533 |
| 340-0071 | NV-45321 | Vishay Siliconix | SUD50P06-15-GE3 | NRND | 0 | 2026-08-17 | 1 | 1 | 30 | TW | 0.0 | 1 | 1.8720 |
| 340-0071 | NV-45321 | Vishay Siliconix | SUD50P06-15-GE3 | NRND | 0 | 2026-08-17 | 1 | 1 | 30 | TW | 0.0 | 25 | 1.4290 |
| 340-0071 | NV-45321 | Vishay Siliconix | SUD50P06-15-GE3 | NRND | 0 | 2026-08-17 | 1 | 1 | 30 | TW | 0.0 | 50 | 1.3530 |
| 340-0071 | NV-45321 | Vishay Siliconix | SUD50P06-15-GE3 | NRND | 0 | 2026-08-17 | 1 | 1 | 30 | TW | 0.0 | 100 | 1.2650 |
| 340-0071 | NV-45321 | Vishay Siliconix | SUD50P06-15-GE3 | NRND | 0 | 2026-08-17 | 1 | 1 | 30 | TW | 0.0 | 500 | 1.1000 |
| 340-0071 | NV-45321 | Vishay Siliconix | SUD50P06-15-GE3 | NRND | 0 | 2026-08-17 | 1 | 1 | 30 | TW | 0.0 | 1000 | 0.9865 |
| 340-0004 | NV-46162 | onsemi | BSS138LT1G | ACTIVE | 774 |   | 1 | 1 | 16 | MY | 0.0 | 1 | 0.1569 |

… (204 more rows in the original file)

## PUR-208\_requisition\_form.xlsx

[Open the file](inputs/PUR-208_requisition_form.xlsx) · Excel workbook, 7 KB

**Sheet: REQ**

| PURCHASE REQUISITION - ENGINEERING |   |   |   |   |   |   |   |   |   | Form PUR-208  Rev 4 |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Supplier |   |   |   |   |   | Requester |   |   |   |   |   |
| Quote / export ref |   |   |   |   |   | Req date |   |   |   |   |   |
| Supplier account no. |   |   |   |   |   | Charge no. |   |   |   |   |   |
| Ship to |   | Engineering Lab, Bldg 2, Scranton |   |   |   | Buyer |   | E. Taylor |   |   |   |
| Req Ln | Our Part No. | Manufacturer | Mfr Part No. | Supplier Part No. | Order Qty | Unit Price | Ext Price | Tariff \$ | Line Total | Dock Date | Remarks |
| Insert rows above the subtotal as needed. |   |   |   |   |   |   |   | Lines subtotal |   |   |   |
|   |   |   |   |   |   |   |   | Freight |   |   |   |
|   |   |   |   |   |   |   |   | Requisition total |   |   |   |
