# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 8140-0226\_RevC\_Sourced\_BOM\_XLD-4\_Pilot.xlsx

[Open the file](output/8140-0226_RevC_Sourced_BOM_XLD-4_Pilot.xlsx) · Excel workbook, 38 KB

**Sheet: Sourced BOM**

| 8140-0226 Rev C, XLD-4 lamp driver: sourced BOM for the 40-board pilot |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Charge no. 26-1107.  On dock by Fri 2/13/26 for SMT on Wed 2/18/26.  Prices and stock as of 1/20/26.  Dock dates assume POs go out Mon 1/26/26. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Total, freight included |   |   | Cost per board (40 boards, excludes bare boards and crib stock) | Pilot budget | Under budget by |   |   |   | Assemblies |   |   |   |   |   |   |
| 3209.76 |   |   | 80.244 | 3500 | 290.24 |   |   |   | 40 |   |   |   |   |   |   |
| K1 fault relay is late |   |   | Misses 2/13. No distributor has stock; the 29 we need land Mon 3/2/26 at the earliest, from Lehigh. The crib has 12 free. K1 is through-hole, so all 40 boards can still run SMT on 2/18, but only 12 can be finished. The other 28 wait for K1. Eight more are in the crib but allocated to other jobs. |   |   |   |   |   |   |   |   |   |   |   |   |
| Everything else makes it |   |   | All other purchased parts land by Mon 2/2/26. |   |   |   |   |   |   |   |   |   |   |   |   |
| U7-U10 supply is thin |   |   | We need 162 high-side switches and only 206 are in stock across all three distributors, so the line is split between Norvane and Harbeck. Place these first; nobody else can fill a shortfall by 2/13. |   |   |   |   |   |   |   |   |   |   |   |   |
| Buy from |   |   | Lands | Parts, tariff included | Freight |   | Total |   | BOM lines |   |   |   |   |   |   |
| Harbeck Electronics |   |   | Thu 1/29/26 | 1368.58 | 12.95 |   | 1381.53 |   | 27 |   |   |   |   |   |   |
| Lehigh Component Supply |   |   | Wed 1/28/26; K1 only, Mon 3/2/26 | 919.31 | 0 |   | 919.31 |   | 9 |   |   |   |   |   |   |
| Norvane Components |   |   | Mon 2/2/26 | 880.92 | 28 |   | 908.92 |   | 16 |   |   |   |   |   |   |
| Total |   |   |   | 3168.81 | 40.95 |   | 3209.76 |   | (U7-U10 on two) |   |   |   |   |   |   |
| July release |   | Over 20 weeks, or going away |   | Factory lead | Ships if ordered 1/26 |   |   | What it needs (300 boards plus WI-014 attrition) |   |   |   |   |   |   |   |
| Q1 |   | Reverse-battery FET, SUD50P06-15-GE3 |   | 30 weeks, and NRND (going away) | 8/24/26 |   |   | No approved alternate. Pick a replacement, or buy about 315 from stock now (Harbeck has 5,678 left after this buy). |   |   |   |   |   |   |   |
| L2 |   | CAN choke, ACT45B-510-2P-TL003 |   | 26 weeks | 7/27/26 |   |   | No approved alternate. Buy about 315 from stock now; Norvane has the only stock, 1,108 left. |   |   |   |   |   |   |   |
| C1, C2 |   | 220 uF 50 V cap, EEE-FK1H221P |   | 22 weeks | 6/29/26 |   |   | Buy about 630 from stock (Norvane has 5,100 left), or order from the factory by 1/28 for 7/1. |   |   |   |   |   |   |   |
| R1 |   | 0.005 ohm sense resistor, WSL2512R0050FEA |   | 24 weeks | 7/13/26 |   |   | No action if production uses the approved Bourns alternate: 14 weeks, and what we are buying now. |   |   |   |   |   |   |   |
| U7-U10, K1 |   | High-side switch and fault relay. Under 20 weeks, but stock is nearly gone. |   | 18 weeks | 6/1/26 |   |   | Need about 1,260 switches and 306 relays. After this buy, 44 switches and no relays are in stock. Order by 2/25 for 7/1. |   |   |   |   |   |   |   |
| Distributor totals include tariff, at each one's best order quantity. Green = awarded. Grey italic = cannot land the full quantity by 2/13. Crib stock is at no charge. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Part No. | Ref Des | Description | BOM Mfr P/N | Qty / Assy | ATTR | Build Qty | Usable in Crib | Crib Draw | Buy Qty | Harbeck Line Total | Lehigh Line Total | Norvane Line Total | Award | Mfr P/N to Buy |
| 1 | 8140-0225 | PCB1 | PCB, XLD-4 lamp driver, 4-layer, 2 oz, Rev C | 8140-0225 Rev C | 1 | — | 40 |   |   |   | — | — | — | On order |   |
| 2 | 310-0431 | U1 | IC, MCU, Cortex-M4, 128 KB flash, 170 MHz | STM32G431CBT6 | 1 | B | 42 | 0 | 0 | 42 | 195.17 | 229.25 | 906.25 | Harbeck | STM32G431CBT6 |
| 3 | 312-0088 | U2 | IC, CAN FD transceiver, 5 V, 70 V bus fault | TCAN1042HVDR | 1 | B | 42 | 49 | 42 | 0 | — | — | — | Crib |   |
| 4 | 312-0102 | U3 | IC, RS-485 transceiver, 3-5.5 V, 50 Mbps | THVD1450DR | 1 | B | 42 | 0 | 0 | 42 | 63.13 | 74.6 | 61.7 | Norvane | THVD1450DR |
| 5 | 314-0017 | U4 | IC, digital isolator, 3-ch (2/1), reinforced | ISO7731DWR | 1 | B | 42 | 0 | 0 | 42 | 78.41 | 87.25 | 75.81 | Norvane | ISO7731DWR |
| 6 | 316-0055 | U5 | IC, buck converter, 100 V 1 A, sync | LM5164DDAR | 1 | B | 42 | 0 | 0 | 42 | 104.96 | 110.25 | 106.05 | Harbeck | LM5164DDAR |
| 7 | 316-0021 | U6 | IC, LDO, 3.3 V, 800 mA | TLV1117-33CDCYR | 1 | B | 42 | 0 | 0 | 42 | 18.93 | 22.73 | 680.5 | Harbeck | TLV1117-33CDCYR |
| 8a | 318-0040 | U7-U10 | IC, smart high-side switch, 40 V 100 mohm, analog current sense | TPS1H100BQPWPRQ1 | 4 | B | 168 | 6 | 6 | 162 | 249.8 | 275.56 | 252.4 | Norvane | TPS1H100BQPWPRQ1 |
| 8b | 318-0040 | U7-U10 | IC, smart high-side switch, 40 V 100 mohm, analog current sense | TPS1H100BQPWPRQ1 |   | B |   |   |   |   | — | — | — | Harbeck | TPS1H100BQPWPRQ1 |
| 9 | 320-0066 | U11 | IC, current-sense amp, 20 V/V, PWM rejection | INA240A1DR | 1 | B | 42 | 0 | 0 | 42 | 95.34 | 109.8 | 84.8 | Harbeck | INA240A1DR |
| 10 | 322-0009 | U12 | IC, EEPROM, 256 kbit, I2C | 24LC256T-I/SN | 1 | B | 42 | 0 | 0 | 42 | 36.23 | 45.9 | 34.75 | Norvane | 24LC256T-I/SN |
| 11 | 324-0013 | U13 | IC, supervisor/watchdog, 2.93 V | TPS3823-33DBVR | 1 | B | 42 | 30 | 30 | 12 | 13.69 | 16.87 | 14.88 | Harbeck | TPS3823-33DBVR |
| 12 | 330-0027 | PS1 | DC/DC converter, isolated, 5 V in / 5 V out, 1 W | TEA 1-0505 | 1 | C | 41 | 0 | 0 | 41 | 219.5 | No bid | Not listed | Harbeck | TEA 1-0505 |
| 13 | 340-0071 | Q1 | MOSFET, P-ch, 60 V 50 A, 15 mohm | SUD50P06-15-GE3 | 1 | B | 42 | 0 | 0 | 42 | 67.49 | 81.5 | 60.02 | Harbeck | SUD50P06-15-GE3 |
| 14 | 340-0004 | Q2, Q3 | MOSFET, N-ch, 50 V 200 mA | BSS138LT1G | 2 | B | 84 | 490 | 84 | 0 | — | — | — | Crib |   |
| 15 | 350-0033 | D1-D5 | TVS, unidirectional, 24 V, 1500 W | SMCJ24A | 5 | B | 210 | 75 | 75 | 135 | 64.16 | 59.54 | 56.89 | Norvane | SMCJ24A-E3/57T |
| 16 | 350-0041 | D6 | TVS array, RS-485, +12/-7 V | SM712-02HTG | 1 | B | 42 | 0 | 0 | 42 | 38.03 | 42.71 | 33.65 | Norvane | SM712.TCT |
| 17 | 350-0042 | D7 | ESD protector, dual, CAN bus, 24 V | NUP2105LT1G | 1 | B | 42 | 0 | 0 | 42 | 10.13 | No bid | 10.35 | Harbeck | NUP2105LT1G |
| 18 | 352-0012 | D8 | Diode, Zener, 12 V 500 mW | BZT52C12-7-F | 1 | B | 42 | 0 | 0 | 42 | 5.66 | No bid | 5.38 | Norvane | BZT52C12-7-F |
| 19 | 352-0001 | D9 | Diode, switching, 100 V | 1N4148W-7-F | 1 | B | 42 | 1670 | 42 | 0 | — | — | — | Crib |   |
| 20 | 352-0020 | D10-D13 | Diode, Schottky, dual series, 30 V 200 mA | BAT54SLT1G | 4 | B | 168 | 0 | 0 | 168 | 17.49 | 17.3 | 17.12 | Norvane | BAT54SLT1G |
| 21 | 356-0003 | D14-D18 | LED, green | LTST-C170KGKT | 5 | A | 220 | 0 | 0 | 220 | 31.46 | 30.38 | 29.73 | Norvane | LTST-C170KGKT |
| 22 | 356-0001 | D19, D20 | LED, red | LTST-C170KRKT | 2 | A | 100 | 350 | 100 | 0 | — | — | — | Crib |   |
| 23 | 356-0002 | D21, D22 | LED, yellow | LTST-C170KSKT | 2 | A | 100 | 0 | 0 | 100 | 13.06 | 13.94 | 12.66 | Norvane | LTST-C170KSKT |
| 24 | 360-0052 | L1 | Inductor, shielded, 33 uH, 20% | SRR1260-330M | 1 | B | 42 | 0 | 0 | 42 | 48.74 | 56.6 | 46.85 | Norvane | SRR1260-330M |
| 25 | 362-0007 | L2 | Choke, common mode, CAN, 51 uH | ACT45B-510-2P-TL003 | 1 | B | 42 | 0 | 0 | 42 | 64.48 | 73.8 | 85.05 | Norvane | ACT45B-510-2P-TL003 |
| 26 | 364-0002 | FB1-FB3 | Ferrite bead, 220 ohm @ 100 MHz, 2 A | BLM21PG221SN1D | 3 | A | 140 | 0 | 0 | 140 | 7.21 | 7.56 | 149.6 | Harbeck | BLM21PG221SN1D |
| 27 | 370-0008 | Y1 | Crystal, 8.000 MHz, 18 pF | ABM3-8.000MHZ-D2Y-T | 1 | B | 42 | 0 | 0 | 42 | 28.61 | No bid | 26.19 | Norvane | ABM3-8.000MHZ-D2Y-T |
| 28 | 380-0010 | F1 | Fuse, mini blade, 10 A, 32 V | 0297010.WXNV | 1 | C | 41 | 26 | 26 | 15 | 3.87 | 3.59 | Not listed | Lehigh | 0297010.WXNV |
| 29 | 380-0031 | XF1 | Fuse holder, mini blade, PC mount | 3568 | 1 | C | 41 | 0 | 0 | 41 | 39.81 | 38.17 | Not listed | Lehigh | 3568 |
| 30 | 382-0006 | K1 | Relay, DPDT, 2 A, 5 VDC coil, high sensitivity | G5V-2-H1-DC5 | 1 | C | 41 | 12 | 12 | 29 | 86.83 | 98.34 | 79.5 | Lehigh | G5V-2-H1-DC5 |
| 31 | 410-0102 | J1 | Header, pluggable, 2-pos, 5.08 mm, RA | 1757242 | 1 | C | 41 | 0 | 0 | 41 | 37.74 | 36.97 | Not listed | Lehigh | 1757242 |
| 32 | 410-0108 | J2 | Header, pluggable, 8-pos, 5.08 mm, RA | 1757307 | 1 | C | 41 | 0 | 0 | 41 | 123.4 | 110.13 | Not listed | Lehigh | 1757307 |
| 33 | 410-0103 | J3-J5 | Header, pluggable, 3-pos, 5.08 mm, RA | 1757255 | 3 | C | 123 | 0 | 0 | 123 | 146.53 | 123.62 | Not listed | Lehigh | 1757255 |
| 34 | 410-0202 | P1 | Plug, screw clamp, 2-pos, 5.08 mm | 1757019 | 1 | C | 41 | 9 | 9 | 32 | 84.83 | 82.94 | Not listed | Lehigh | 1757019 |
| 35 | 410-0208 | P2 | Plug, screw clamp, 8-pos, 5.08 mm | 1757077 | 1 | C | 41 | 0 | 0 | 41 | 365.04 | 378.02 | Not listed | Harbeck | 1757077 |
| 36 | 410-0203 | P3-P5 | Plug, screw clamp, 3-pos, 5.08 mm | 1757022 | 3 | C | 123 | 0 | 0 | 123 | 411.85 | 364.57 | Not listed | Lehigh | 1757022 |
| 37 | 412-0019 | J6 | Header, 2x5, 1.27 mm, keyed shroud (SWD) | FTSH-105-01-L-DV-K | 1 | B | 42 | 0 | 0 | 42 | 115.08 | 154.22 | 125.75 | Norvane | FTSH-105-01-L-DV-K |
| 38 | 420-0005 | SW1 | Switch, DIP, 8-pos, half-profile tape | 219-8MST | 1 | B | 42 | 0 | 0 | 42 | 61.78 | 60.98 | Not listed | Lehigh | 219-8MST |
| 39 | 420-0011 | SW2 | Switch, tactile, 6 x 6 mm, 4.3 mm | PTS645SM43SMTR92 LFS | 1 | B | 42 | 0 | 0 | 42 | 13.48 | 14.1 | Not listed | Harbeck | PTS645SM43SMTR92 LFS |

… (26 more rows and more columns in the original file)

**Sheet: PUR-208 Harbeck**

| PURCHASE REQUISITION - ENGINEERING |   |   |   |   |   |   |   |   |   | Form PUR-208  Rev 4 |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Supplier |   | Harbeck Electronics |   |   |   | Requester |   | L. Hernandez |   |   |   |
| Quote / export ref |   | BOM Tool export 01/20/2026 13:42, list XLD4 PILOT 8140-0226C |   |   |   | Req date |   | 2026-01-23 |   |   |   |
| Supplier account no. |   | 118-40772 |   |   |   | Charge no. |   | 26-1107 |   |   |   |
| Ship to |   | Engineering Lab, Bldg 2, Scranton |   |   |   | Buyer |   | E. Taylor |   |   |   |
| Req Ln | Our Part No. | Manufacturer | Mfr Part No. | Supplier Part No. | Order Qty | Unit Price | Ext Price | Tariff \$ | Line Total | Dock Date | Remarks |
| 1 | 310-0431 | STMicroelectronics | STM32G431CBT6 | HB7225278-TY | 42 | 4.647 | 195.17 | 0 | 195.17 | 2026-01-29 |   |
| 2 | 316-0055 | Texas Instruments | LM5164DDAR | HB8670567-CT | 42 | 2.499 | 104.96 | 0 | 104.96 | 2026-01-29 |   |
| 3 | 316-0021 | Texas Instruments | TLV1117-33CDCYR | HB7791887-CT | 42 | 0.4506 | 18.93 | 0 | 18.93 | 2026-01-29 |   |
| 4 | 318-0040 | Texas Instruments | TPS1H100BQPWPRQ1 | HB9059105-CT | 52 | 1.743 | 90.64 | 0 | 90.64 | 2026-01-29 | Ship 52 from stock, no backorder. Balance of 110 on Norvane. |
| 5 | 320-0066 | Texas Instruments | INA240A1DR | HB8206719-CT | 42 | 2.27 | 95.34 | 0 | 95.34 | 2026-01-29 |   |
| 6 | 324-0013 | Texas Instruments | TPS3823-33DBVR | HB6446296-CT | 12 | 1.141 | 13.69 | 0 | 13.69 | 2026-01-29 |   |
| 7 | 330-0027 | Traco Power | TEA 1-0505 | HB2243313-BK | 41 | 4.283 | 175.6 | 43.9 | 219.5 | 2026-01-29 | 25% tariff. |
| 8 | 340-0071 | Vishay Siliconix | SUD50P06-15-GE3 | HB9049350-CT | 42 | 1.607 | 67.49 | 0 | 67.49 | 2026-01-29 | NRND. |
| 9 | 350-0042 | onsemi | NUP2105LT1G | HB7443993-CT | 42 | 0.2411 | 10.13 | 0 | 10.13 | 2026-01-29 |   |
| 10 | 364-0002 | Murata | BLM21PG221SN1D | HB6561396-CT | 140 | 0.0515 | 7.21 | 0 | 7.21 | 2026-01-29 |   |
| 11 | 410-0208 | Phoenix Contact | 1757077 | HB3527361-BK | 41 | 8.094 | 331.85 | 33.19 | 365.04 | 2026-01-29 | 10% tariff. |
| 12 | 420-0011 | C&amp;K | PTS645SM43SMTR92 LFS | HB5266836-BK | 42 | 0.2566 | 10.78 | 2.7 | 13.48 | 2026-01-29 | 25% tariff. |
| 13 | 512-2261 | Murata | GRM32ER71E226KE15L | HB8686953-CT | 84 | 0.7645 | 64.22 | 0 | 64.22 | 2026-01-29 |   |
| 14 | 512-1061 | Samsung | CL31B106KAHNNNE | HB2603407-CT | 168 | 0.1139 | 19.14 | 4.79 | 23.93 | 2026-01-29 | 25% tariff. |
| 15 | 512-1051 | Samsung | CL21B105KBFNNNE | HB3164065-CT | 500 | 0.0225 | 11.25 | 2.81 | 14.06 | 2026-01-29 | 25% tariff. |
| 16 | 512-1041 | Yageo | CC0603KRX7R9BB104 | HB2014888-CT | 732 | 0.0108 | 7.91 | 0 | 7.91 | 2026-01-29 | Approved alternate. |
| 17 | 512-1021 | KEMET | C0603C102K5RACTU | HB8489374-CT | 180 | 0.0237 | 4.27 | 0 | 4.27 | 2026-01-29 |   |
| 18 | 512-2701 | KEMET | C0603C270J5GACTU | HB3391304-CT | 100 | 0.0348 | 3.48 | 0 | 3.48 | 2026-01-29 |   |
| 19 | 512-2221 | KEMET | C0603C222K5RACTU | HB3396573-CT | 100 | 0.0264 | 2.64 | 0 | 2.64 | 2026-01-29 |   |
| 20 | 620-0050 | Bourns | CRA2512-FZ-R005ELF | HB3668404-CT | 42 | 0.6997 | 29.39 | 0 | 29.39 | 2026-01-29 | Approved alternate. |
| 21 | 610-1001 | Yageo | RC0603FR-071KL | HB7686054-CT | 128 | 0.0107 | 1.37 | 0.34 | 1.71 | 2026-01-29 | 25% tariff. |
| 22 | 610-1000 | Yageo | RC0603FR-07100RL | HB9893478-CT | 500 | 0.0065 | 3.25 | 0.81 | 4.06 | 2026-01-29 | 25% tariff. |
| 23 | 612-1200 | Yageo | RC1206FR-07120RL | HB3651541-CT | 100 | 0.0215 | 2.15 | 0.54 | 2.69 | 2026-01-29 | 25% tariff. |
| 24 | 610-4533 | Yageo | RC0603FR-07453KL | HB2180944-CT | 100 | 0.0114 | 1.14 | 0.29 | 1.43 | 2026-01-29 | 25% tariff. |
| 25 | 610-1433 | Yageo | RC0603FR-07143KL | HB5480489-CT | 100 | 0.0121 | 1.21 | 0.3 | 1.51 | 2026-01-29 | 25% tariff. |
| 26 | 610-4122 | Yageo | RC0603FR-0741K2L | HB9849997-CT | 100 | 0.0116 | 1.16 | 0.29 | 1.45 | 2026-01-29 | 25% tariff. |
| 27 | 610-2201 | Yageo | RC0603FR-072K2L | HB4213014-CT | 500 | 0.0068 | 3.4 | 0.85 | 4.25 | 2026-01-29 | 25% tariff. |
| Insert rows above the subtotal as needed. |   |   |   |   |   |   |   | Lines subtotal | 1368.58 |   |   |
|   |   |   |   |   |   |   |   | Freight | 12.95 |   |   |
|   |   |   |   |   |   |   |   | Requisition total | 1381.53 |   |   |

**Sheet: PUR-208 Lehigh**

| PURCHASE REQUISITION - ENGINEERING |   |   |   |   |   |   |   |   |   | Form PUR-208  Rev 4 |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Supplier |   | Lehigh Component Supply |   |   |   | Requester |   | L. Hernandez |   |   |   |
| Quote / export ref |   | Quotation LQ-60417, 01/20/2026 |   |   |   | Req date |   | 2026-01-23 |   |   |   |
| Supplier account no. |   | 5531 |   |   |   | Charge no. |   | 26-1107 |   |   |   |
| Ship to |   | Engineering Lab, Bldg 2, Scranton |   |   |   | Buyer |   | E. Taylor |   |   |   |
| Req Ln | Our Part No. | Manufacturer | Mfr Part No. | Supplier Part No. | Order Qty | Unit Price | Ext Price | Tariff \$ | Line Total | Dock Date | Remarks |
| 1 | 380-0010 | Littelfuse | 0297010.WXNV | Quote Ln 30 | 15 | 0.239 | 3.59 | 0 | 3.59 | 2026-01-28 |   |
| 2 | 380-0031 | Keystone | 3568 | Quote Ln 31 | 41 | 0.931 | 38.17 | 0 | 38.17 | 2026-01-28 |   |
| 3 | 382-0006 | Omron | G5V-2-H1-DC5 | Quote Ln 32 | 29 | 3.391 | 98.34 | 0 | 98.34 | 2026-03-02 | BACKORDER. Ships 2/27. Do not hold the rest of the order for this line. |
| 4 | 410-0102 | Phoenix Contact | 1757242 | Quote Ln 33 | 41 | 0.9016 | 36.97 | 0 | 36.97 | 2026-01-28 |   |
| 5 | 410-0108 | Phoenix Contact | 1757307 | Quote Ln 34 | 41 | 2.686 | 110.13 | 0 | 110.13 | 2026-01-28 |   |
| 6 | 410-0103 | Phoenix Contact | 1757255 | Quote Ln 35 | 123 | 1.005 | 123.62 | 0 | 123.62 | 2026-01-28 |   |
| 7 | 410-0202 | Phoenix Contact | 1757019 | Quote Ln 36 | 32 | 2.592 | 82.94 | 0 | 82.94 | 2026-01-28 |   |
| 8 | 410-0203 | Phoenix Contact | 1757022 | Quote Ln 38 | 123 | 2.964 | 364.57 | 0 | 364.57 | 2026-01-28 |   |
| 9 | 420-0005 | CTS | 219-8MST | Quote Ln 40 | 42 | 1.452 | 60.98 | 0 | 60.98 | 2026-01-28 |   |
| Insert rows above the subtotal as needed. |   |   |   |   |   |   |   | Lines subtotal | 919.31 |   |   |
|   |   |   |   |   |   |   |   | Freight | 0 |   |   |
|   |   |   |   |   |   |   |   | Requisition total | 919.31 |   |   |

**Sheet: PUR-208 Norvane**

| PURCHASE REQUISITION - ENGINEERING |   |   |   |   |   |   |   |   |   | Form PUR-208  Rev 4 |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Supplier |   | Norvane Components |   |   |   | Requester |   | L. Hernandez |   |   |   |
| Quote / export ref |   | P&amp;A file Norvane\_PA\_8140-0226\_20260120 |   |   |   | Req date |   | 2026-01-23 |   |   |   |
| Supplier account no. |   | SSC-2207 |   |   |   | Charge no. |   | 26-1107 |   |   |   |
| Ship to |   | Engineering Lab, Bldg 2, Scranton |   |   |   | Buyer |   | E. Taylor |   |   |   |
| Req Ln | Our Part No. | Manufacturer | Mfr Part No. | Supplier Part No. | Order Qty | Unit Price | Ext Price | Tariff \$ | Line Total | Dock Date | Remarks |
| 1 | 312-0102 | Texas Instruments | THVD1450DR | NV-42173 | 42 | 1.469 | 61.7 | 0 | 61.7 | 2026-02-02 |   |
| 2 | 314-0017 | Texas Instruments | ISO7731DWR | NV-42179 | 42 | 1.805 | 75.81 | 0 | 75.81 | 2026-02-02 |   |
| 3 | 318-0040 | Texas Instruments | TPS1H100BQPWPRQ1 | NV-44216 | 110 | 1.558 | 171.38 | 0 | 171.38 | 2026-02-02 | Ship 110 from stock, no backorder. Takes all 110 in stock. Balance of 52 on Harbeck. |
| 4 | 322-0009 | Microchip | 24LC256T-I/SN | NV-44635 | 42 | 0.8274 | 34.75 | 0 | 34.75 | 2026-02-02 |   |
| 5 | 350-0033 | Vishay | SMCJ24A-E3/57T | NV-47689 | 135 | 0.3371 | 45.51 | 11.38 | 56.89 | 2026-02-02 | 25% tariff. Approved alternate. |
| 6 | 350-0041 | Semtech | SM712.TCT | NV-48207 | 42 | 0.641 | 26.92 | 6.73 | 33.65 | 2026-02-02 | 25% tariff. Approved alternate. |
| 7 | 352-0012 | Diodes Inc. | BZT52C12-7-F | NV-49188 | 42 | 0.1024 | 4.3 | 1.08 | 5.38 | 2026-02-02 | 25% tariff. |
| 8 | 352-0020 | onsemi | BAT54SLT1G | NV-50095 | 168 | 0.1019 | 17.12 | 0 | 17.12 | 2026-02-02 |   |
| 9 | 356-0003 | Lite-On | LTST-C170KGKT | NV-50156 | 220 | 0.1081 | 23.78 | 5.95 | 29.73 | 2026-02-02 | 25% tariff. |
| 10 | 356-0002 | Lite-On | LTST-C170KSKT | NV-50447 | 100 | 0.1013 | 10.13 | 2.53 | 12.66 | 2026-02-02 | 25% tariff. |
| 11 | 360-0052 | Bourns | SRR1260-330M | NV-51217 | 42 | 0.8924 | 37.48 | 9.37 | 46.85 | 2026-02-02 | 25% tariff. |
| 12 | 362-0007 | TDK | ACT45B-510-2P-TL003 | NV-52454 | 42 | 1.62 | 68.04 | 17.01 | 85.05 | 2026-02-02 | 25% tariff. |
| 13 | 370-0008 | Abracon | ABM3-8.000MHZ-D2Y-T | NV-52891 | 42 | 0.4988 | 20.95 | 5.24 | 26.19 | 2026-02-02 | 25% tariff. |
| 14 | 412-0019 | Samtec | FTSH-105-01-L-DV-K | NV-54265 | 42 | 2.994 | 125.75 | 0 | 125.75 | 2026-02-02 |   |
| 15 | 510-2210 | Panasonic | EEE-FK1H221P | NV-54696 | 84 | 0.7384 | 62.03 | 0 | 62.03 | 2026-02-02 |   |
| 16 | 512-2252 | Murata | GRM32ER72A225KA35L | NV-55073 | 84 | 0.4283 | 35.98 | 0 | 35.98 | 2026-02-02 |   |
| Insert rows above the subtotal as needed. |   |   |   |   |   |   |   | Lines subtotal | 880.92 |   |   |
|   |   |   |   |   |   |   |   | Freight | 28 |   |   |
|   |   |   |   |   |   |   |   | Requisition total | 908.92 |   |   |
