# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HFS-011\_TG-1\_RevC.docx

[Open the file](inputs/HFS-011_TG-1_RevC.docx) · Word document, 39 KB

#### HFS-011 TG-1 Timecode Generator: Hardware Functional Specification

| **Doc** | **Rev** | **Date**     | **Board**      | **Author** | **Approved** |
|---------|---------|--------------|----------------|------------|--------------|
| HFS-011 | C       | 6 March 2023 | 510-0117 Rev D | V. Freeman | A. Salazar   |

##### House rules for an HFS

- The HFS says what the hardware does. Firmware, test and the assembler work from it and not from the schematic.

- Every requirement has a number (HFS-011-Txx), one limit with units, the conditions it holds under, and how it is checked: T test, A analysis, I inspection, D demonstration.

- Typical figures are marked typ. Limits are what we will replace a unit for.

- A figure we do not have yet is marked OPEN with an owner and a date.

- An HFS describes one board revision. Name it.

##### 1 Scope

TG-1 makes LTC at one of five rates from a trimmed 12.288 MHz TCXO and puts it on a 5-pin LEMO. It can be jammed from external LTC. No sync output, no radio. This document covers board 510-0117 Rev D in case 700-0061.

##### 2 Function

The MCU (PIC24FJ64GA102) reads LTC from TC IN, sets its counters and then free-runs from the TCXO. The encoder output is filtered and buffered to TC OUT. A DIP switch sets the rate and is read at power-on only.

##### 3 Interfaces

| **Pin** | **J2, LEMO 0B 5-pin** | **Limit**                             | **Check** |
|---------|-----------------------|---------------------------------------|-----------|
| 1       | Ground                | \-                                    | I         |
| 2       | TC IN                 | 0.5 to 5 Vpp, 47 kΩ typ               | T         |
| 3       | Not connected         | \-                                    | I         |
| 4       | Not connected         | \-                                    | I         |
| 5       | TC OUT                | 2.5 Vpp ±10 % into 10 kΩ, source 1 kΩ | T         |

| **No.**     | **Requirement**                | **Conditions**                        | **Check** |
|-------------|--------------------------------|---------------------------------------|-----------|
| HFS-011-T01 | Rates 23.98, 24, 25, 29.97, 30 | All                                   | T         |
| HFS-011-T02 | Jam within 3 s of valid LTC    | 0.5 Vpp, 25 °C                        | T         |
| HFS-011-T03 | Free-run accuracy ±2.5 ppm     | 0 to +40 °C, within 12 months of trim | T, A      |

##### 4 Power

| **No.**     | **Requirement**                     | **Conditions**            | **Check** |
|-------------|-------------------------------------|---------------------------|-----------|
| HFS-011-P01 | 2 x AA alkaline, 1.8 to 3.2 V       | At battery clips          | T         |
| HFS-011-P02 | Supply current 31 mA max, 26 mA typ | 2.4 V, TC running         | T         |
| HFS-011-P03 | Run time 60 h typ                   | New alkaline cells, 25 °C | T         |
| HFS-011-P04 | Off current 5 µA max                | 3.0 V                     | T         |

| **State**           | **MCU**     | **TCXO** | **TC OUT**          | **LED**    |
|---------------------|-------------|----------|---------------------|------------|
| Off                 | Off         | Off      | Open                | Off        |
| Start (0.4 s)       | Reset, init | Settling | Open                | Off        |
| Free run            | Run         | On       | LTC                 | Green 1 Hz |
| Jam                 | Run         | On       | LTC held until lock | Green 4 Hz |
| Low battery (2.0 V) | Run         | On       | LTC                 | Red 1 Hz   |
| Cut-off (1.8 V)     | Stop        | Off      | Open                | Off        |

##### 5 Environment

| **No.**     | **Requirement**       | **Conditions** | **Check** |
|-------------|-----------------------|----------------|-----------|
| HFS-011-E01 | Operates 0 to +40 °C  | Non-condensing | T         |
| HFS-011-E02 | Storage -20 to +60 °C | Cells removed  | A         |

##### 6 Verification record

All T items run on 5 boards of the Rev D pilot lot, 13 to 24 February 2023, log TL-0388. All passed. E02 by parts review.

##### 7 Changes

| **Rev** | **Date**    | **Change**                                         |
|---------|-------------|----------------------------------------------------|
| A       | 12 Nov 2021 | First issue, board Rev B                           |
| B       | 3 Aug 2022  | Board Rev C. TCXO second source                    |
| C       | 6 Mar 2023  | Board Rev D. TC OUT source impedance 600 Ω to 1 kΩ |

## TG-2\_BOM\_510-0231\_revA.xlsx

[Open the file](inputs/TG-2_BOM_510-0231_revA.xlsx) · Excel workbook, 10 KB

**Sheet: BOM Rev A**

| TG-2 MAIN BOARD  510-0231  REV A  BOM |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Released 2026-04-30  M. Kaplan   Build: EVT, 8 boards, Pacoima Circuit Assembly |   |   |   |   |   |   |   |   |
| Item | House P/N | Qty | Ref des | Value | Description | Manufacturer | Mfr P/N | Fit |
| 1 | 411-0101 | 10 | C1, C2, C10, C11, C13, C15, C26, C31, C40, C59 | 10uF | CAP 10uF X7R 16V 0603 | Murata | GRM188R61A106KE69D | Y |
| 2 | 411-0102 | 4 | C3, C7, C8, C9 | 22uF | CAP 22uF X7R 16V 0805 | Murata | GRM21BR61A226ME44L | Y |
| 3 | 411-0103 | 27 | C4, C5, C14, C20, C21, C22, C23, C24, C25, C33, C34, C35, C36, C37, C38, C39, C43, C47, C48, C50, C51, C52, C53, C54, C55, C56, C57 | 100nF | CAP 100nF X7R 16V 0402 | Murata | GRM155R71C104KA88D | Y |
| 4 | 411-0104 | 7 | C6, C12, C27, C29, C42, C49, C58 | 1uF | CAP 1uF X7R 16V 0402 | Murata | GRM155R61A105KE15D | Y |
| 5 | 411-0105 | 2 | C16, C17 | 12pF | CAP 12pF C0G 50V 0402 | Murata | GRM1555C1H120JA01D | Y |
| 6 | 411-0106 | 2 | C18, C19 | 18pF | CAP 18pF C0G 50V 0402 | Murata | GRM1555C1H180JA01D | Y |
| 7 | 411-0107 | 2 | C28, C41 | 10nF | CAP 10nF X7R 16V 0402 | Murata | GRM155R71H103KA88D | Y |
| 8 | 411-0108 | 1 | C30 | 4.7nF | CAP 4.7nF X7R 16V 0402 | Murata | GRM155R71H472KA01D | Y |
| 9 | 411-0109 | 1 | C32 | 2.2uF | CAP 2.2uF X7R 16V 0603 | Murata | GRM188R61C225KE15D | Y |
| 10 | 411-0110 | 1 | C44 | 470uF | CAP 470uF polymer 6.3V 7343 | KEMET | T520V477M006ATE | Y |
| 11 | 420-0101 | 1 | D1 | TVS 5V | TVS 5V unidirectional SOD-323 | Semtech | SD05C.TCT | Y |
| 12 | 420-0102 | 1 | D3 | LED R/G | LED dual red/green 1206, common cathode | Lite-On | LTST-C155KGJRKT | Y |
| 13 | 420-0103 | 1 | D4 | BAV99 | DIODE dual series SOT-23 | onsemi | BAV99LT1G | Y |
| 14 | 413-0101 | 1 | F1 | PTC 1.1A | FUSE resettable 1.1A hold 1206 | Littelfuse | 1206L110/12YR | Y |
| 15 | 413-0102 | 1 | FB1 | 600R | FERRITE 600R@100MHz 0402 | Murata | BLM15AG601SN1D | Y |
| 16 | 440-0101 | 1 | J1 | USB-C | CONN USB Type-C receptacle, 16-pin, USB 2.0 | Kestrel Interconnect | KUC-16M-T | Y |
| 17 | 440-0102 | 1 | J2 | BATT 3P | CONN battery header 3-pos 1.5 mm | JST | S3B-ZR-SM4A-TF | Y |
| 18 | 440-0103 | 1 | J3 | LEMO 5P | CONN receptacle 5-pos size 0B | LEMO | EGG.0B.305.CLL | Y |
| 19 | 440-0104 | 1 | J4 | BNC 75R | CONN BNC 75 ohm edge-launch | Amphenol RF | 112640-75 | Y |
| 20 | 440-0105 | 1 | J5 | OLED FPC | CONN FPC 8-pos 0.5 mm | Kestrel Interconnect | KF05-08B | Y |
| 21 | 412-0101 | 1 | L1 | 2.2uH | IND 2.2uH 2.4A shielded 3x3 | Coilcraft | XFL3012-222MEC | Y |
| 22 | 412-0102 | 1 | L2 | 4.7uH | IND 4.7uH 1.1A shielded 2.5x2 | Coilcraft | XFL2510-472MEC | Y |
| 23 | 421-0101 | 1 | Q1 | PMOS | MOSFET P-ch 20V SOT-23 | Diodes Inc | DMP2035U-7 | Y |
| 24 | 410-0101 | 2 | R1, R2 | 5.1k | RES 5.1k 1% 1/16W 0402 | Yageo | RC0402FR-075K1L | Y |
| 25 | 410-0102 | 1 | R3 | 2.21k | RES 2.21k 1% 1/16W 0402 | Yageo | RC0402FR-072K21L | Y |
| 26 | 410-0103 | 17 | R4, R5, R6, R8, R13, R14, R15, R20, R32, R36, R37, R38, R47, R48, R49, R52, R53 | 100k | RES 100k 1% 1/16W 0402 | Yageo | RC0402FR-07100KL | Y |
| 27 | 410-0104 | 14 | R7, R9, R11, R17, R18, R21, R22, R24, R31, R34, R39, R54, R55, R56 | 10.0k | RES 10.0k 1% 1/16W 0402 | Yageo | RC0402FR-0710K0L | Y |
| 28 | 410-0105 | 0 | R12 | 0Ω | RES 0Ω jumper 0402 | Yageo | RC0402JR-070RL | DNP |
| 29 | 410-0106 | 1 | R16 | 150k | RES 150k 1% 1/16W 0402 | Yageo | RC0402FR-07150KL | Y |
| 30 | 410-0107 | 1 | R19 | 200k | RES 200k 1% 1/16W 0402 | Yageo | RC0402FR-07200KL | Y |
| 31 | 410-0108 | 1 | R23 | 100Ω | RES 100Ω 1% 1/16W 0402 | Yageo | RC0402FR-07100RL | Y |
| 32 | 410-0109 | 1 | R25 | 33.2Ω | RES 33.2Ω 1% 1/16W 0402 | Yageo | RC0402FR-0733R2L | Y |
| 33 | 410-0110 | 1 | R30 | 6.49k | RES 6.49k 1% 1/16W 0402 | Yageo | RC0402FR-076K49L | Y |
| 34 | 410-0111 | 1 | R33 | 221Ω | RES 221Ω 1% 1/16W 0402 | Yageo | RC0402FR-07221RL | Y |
| 35 | 410-0112 | 2 | R40, R41 | 3.01k | RES 3.01k 1% 1/16W 0402 | Yageo | RC0402FR-073K01L | Y |
| 36 | 410-0113 | 1 | R42 | 150Ω | RES 150Ω 1% 1/16W 0402 | Yageo | RC0402FR-07150RL | Y |
| 37 | 410-0114 | 2 | R43, R44 | 1.00k | RES 1.00k 1% 1/16W 0402 | Yageo | RC0402FR-071K00L | Y |
| 38 | 410-0115 | 1 | R45 | 75.0Ω | RES 75.0Ω 1% 1/16W 0402 | Yageo | RC0402FR-0775R0L | Y |
| 39 | 410-0116 | 1 | R46 | 1.00M | RES 1.00M 1% 1/16W 0402 | Yageo | RC0402FR-071R00ML | Y |
| 40 | 410-0117 | 2 | R50, R51 | 332Ω | RES 332Ω 1% 1/16W 0402 | Yageo | RC0402FR-07332RL | Y |
| 41 | 410-0118 | 1 | R57 | 0Ω | RES 0Ω jumper 0402 | Yageo | RC0402JR-070RL | Y |
| 42 | 445-0101 | 1 | SW1 | PWR | SWITCH tact side-push | C&amp;K | KMR221GLFS | Y |
| 43 | 445-0102 | 3 | SW2, SW3, SW4 | UP | SWITCH tact 6x6 | C&amp;K | PTS645SM43SMTR92LFS | Y |
| 44 | 430-0101 | 1 | U1 | HC4220 | IC Li-ion linear charger w/ power path | Halden Micro | HC4220-42QD | Y |
| 45 | 430-0102 | 1 | U2 | FG2036 | IC fuel gauge, 1-cell, I2C | Halden Micro | FG2036-S6 | Y |
| 46 | 430-0103 | 1 | U3 | PB3330 | IC buck-boost 3.3V 1A | Orrick Semiconductor | PB3330-33 | Y |
| 47 | 430-0104 | 1 | U4 | BT5050 | IC boost 5.0V 300mA | Orrick Semiconductor | BT5050-50 | Y |
| 48 | 430-0105 | 1 | U5 | CP2500 | IC charge-pump inverter -2.5V 60mA | Orrick Semiconductor | CP2500-N25 | Y |
| 49 | 430-0106 | 1 | U6 | LD1012 | IC LDO 1.2V 250mA | Orrick Semiconductor | LD1012-12 | Y |
| 50 | 430-0107 | 1 | U8 | STM32L476RGT6 | IC MCU Cortex-M4 1MB LQFP64 | STMicroelectronics | STM32L476RGT6 | Y |
| 51 | 430-0108 | 1 | U9 | CV1K-Q100 | IC FPGA 1280 LUT, 1 PLL, VQ100 | Corvane Logic | CV1K-Q100-C | Y |
| 52 | 430-0109 | 1 | U10 | 27.000MHz | VCTCXO 27.000 MHz clipped sine/CMOS 5x3.2 | Ostrand Frequency | OVT53-27.000-C3 | Y |
| 53 | 430-0110 | 1 | U11 | OA2350 | IC op-amp dual RRIO 38MHz | Tennant Analog | OA2350-M8 | Y |
| 54 | 430-0111 | 1 | U12 | AS4501 | IC analog switch SPST NO, 5V | Tennant Analog | AS4501-S6 | Y |
| 55 | 430-0112 | 1 | U13 | VA6100 | IC video op-amp 200MHz w/ power-down | Tennant Analog | VA6100-S6 | Y |
| 56 | 430-0113 | 1 | U14 | TDA12-60 | IC DAC 12-bit I2C w/ NVM SOT-23-6 | Tennant Analog | TDA12-60S6 | Y |
| 57 | 430-0114 | 1 | U15 | TS4810 | IC temp sensor I2C | Tennant Analog | TS4810-S6 | Y |

… (9 more rows in the original file)

## TG-2\_ECO\_log.xlsx

[Open the file](inputs/TG-2_ECO_log.xlsx) · Excel workbook, 8 KB

**Sheet: ECO log**

| TG-2  ENGINEERING CHANGE LOG   510-0231 Rev A to Rev B |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Kept by M. Kaplan. Last edit 2026-08-13. "Approved" = goes into Rev B layout and BOM. Anything else does not. |   |   |   |   |   |   |   |   |   |   |   |
| ECO | Raised | By | Reason | Change | Sheets | Parts / nets touched | Cost per unit | Status | Status date | Signed | Notes |
| ECO-001 | 2026-06-16 | M. Kaplan | J1 shell tabs lifted on 1 of 8 boards | J1 footprint to 4 plated slots. Same connector. | 1 | J1 | 0.00 | Approved | 2026-06-18 | MK | No electrical change |
| ECO-002 | 2026-06-16 | C. Lee | D3 far too bright on a dark stage | R50, R51 from 332Ω to 2.00k | 6 | R50, R51 | 0.00 | Approved | 2026-06-18 | MK | Tried on SN004. Good |
| ECO-003 | 2026-06-17 | L. Delgado | BLE drops out at low battery when the OLED lights | Add C60 22uF 0805 at U18 pin 2 | 6 | C60 (new) | 0.06 | Approved | 2026-06-18 | MK |   |
| ECO-004 | 2026-06-24 | M. Kaplan | Tennant TDA12 last-time-buy 30 Sep | U14 from TDA12-60S6 to PD5312-S6. Same pads, A0 stays strapped to GND. VREF net follows ECO-005. | 4 | U14 | -0.22 | Approved | 2026-07-02 | MK | Different I2C address from the old part. See data book |
| ECO-005 | 2026-06-24 | M. Kaplan | Trim voltage moves with the 3V3 rail when the OLED switches | Add U7 LD1030-30 (3.0 V LDO, in +3V3, EN tied to +3V3). U10 VDD and U14 VREF move to new net +3V0\_TCXO. FB1 moves to U7 input. C42 moves to U7 output. Add C61 1uF at U7 input. | 4 | U7, C61 (new), U10, U14, FB1, C42 | 0.31 | Approved | 2026-07-02 | MK | Lifted-pad trial on SN005: step of 0.08 ppm gone |
| ECO-006 | 2026-06-25 | M. Kaplan | Pack thermistor not wired. PRD PWR-3 | Fit R12 (0Ω), remove R11. Pack 610-0044 changes to 610-0044-3W with NTC lead on J2 pin 2. | 1 | R11, R12, pack | 0.55 | Deferred | 2026-07-23 | AS | Moved to Rev C. 3-wire pack is 5 weeks from order and we hold 60 of the 2-wire |
| ECO-007 | 2026-06-30 | L. Delgado | SCL rise 0.93 us at 400 kHz, out of spec | R17, R18 from 10.0k to 2.20k | 3 | R17, R18 | 0.00 | Approved | 2026-07-02 | MK | 0.21 us on SN002 after rework |
| ECO-008 | 2026-07-08 | L. Delgado | Smaller rear panel | J4 from BNC to DIN 1.0/2.3 | 5 | J4, enclosure | -0.40 | Rejected | 2026-07-23 | VF | Rental houses have BNC leads. Stays BNC |
| ECO-009 | 2026-07-15 | M. Kaplan | PRD r4 UI-1: rotary encoder replaces UP / DOWN / SEL buttons | Delete SW2, SW3, SW4. Add EN1 (encoder with push). EN1-A to PC6 and EN1-B to PC7 so TIM3 counts it in hardware. Push to PC9 (was BTN\_SEL, now ENC\_SW). R54, R55, R56 stay as pull-ups on ENC\_A, ENC\_B, ENC\_SW. PB8 and PB9 left open. LTC\_OE moves from PC6 to PB4, R36 follows the net. | 3, 5, 6 | EN1 (new), SW2-SW4, U8 pins 37, 38, 40, 56, 61, 62, R36, R54-R56 | 1.85 | Approved | 2026-07-23 | MK | PB4 is only NJTRST and we debug SWD-only, so it is free. Next to U12, short route |
| ECO-010 | 2026-07-16 | C. Lee | TC walks against TLS at 23.98 and 29.97 (EVT item 3). Timebase suspected | U10 from OVT53 TCXO to Ostrand OCX14-27.000 OCXO | 4 | U10, U7, C42 | 41.60 | Pending | 2026-07-23 |   | VF: hold for the spec. Pads for both will not fit. Ostrand has 100 in stock |
| ECO-011 | 2026-07-20 | M. Kaplan | D4 drop too high to protect U20 | D4 from BAV99 to BAT54S. Same pads | 5 | D4 | 0.01 | Approved | 2026-07-23 | MK |   |
| ECO-012 | 2026-07-20 | B. Mills, Pacoima | Fixture access for board test | Add 1.0 mm test pads TP10 to TP16: +5VA, -2V5, +1V2, +3V0\_TCXO, CLK27, TRIM\_V, LTC\_OE | all | TP10-TP16 (new) | 0.00 | Approved | 2026-07-23 | MK |   |

## TG-2\_EVT\_data.xlsx

[Open the file](inputs/TG-2_EVT_data.xlsx) · Excel workbook, 13 KB

**Sheet: T06 frequency**

| T-06  LTC FRAME FREQUENCY   counter gate 1000 s, GPS reference, units trimmed at 25 °C on 22 June |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Date | Unit | Chamber °C | Rate | Nominal Hz | Measured Hz | Error ppm | Operator |
| 2026-06-24 | SN001 | 25 | 23.98 | 23.976 | 23.976 | -0.046 | CL |
| 2026-06-24 | SN001 | 25 | 25 | 25 | 25 | 0.028 | CL |
| 2026-06-24 | SN001 | 25 | 29.97 | 29.97 | 29.97 | -0.09 | CL |
| 2026-06-24 | SN002 | 25 | 23.98 | 23.976 | 23.976 | -0.074 | CL |
| 2026-06-24 | SN002 | 25 | 25 | 25 | 25 | -0.011 | CL |
| 2026-06-24 | SN002 | 25 | 29.97 | 29.97 | 29.97 | -0.122 | CL |
| 2026-06-24 | SN003 | 25 | 23.98 | 23.976 | 23.976 | -0.086 | CL |
| 2026-06-24 | SN003 | 25 | 25 | 25 | 25 | -0.02 | CL |
| 2026-06-24 | SN003 | 25 | 29.97 | 29.97 | 29.97 | -0.132 | CL |
| 2026-06-24 | SN004 | 25 | 23.98 | 23.976 | 23.976 | -0.039 | CL |
| 2026-06-24 | SN004 | 25 | 25 | 25 | 25 | 0.032 | CL |
| 2026-06-24 | SN004 | 25 | 29.97 | 29.97 | 29.97 | -0.082 | CL |
| 2026-06-24 | SN005 | 25 | 23.98 | 23.976 | 23.976 | -0.062 | CL |
| 2026-06-24 | SN005 | 25 | 25 | 25 | 25 | -0.007 | CL |
| 2026-06-24 | SN005 | 25 | 29.97 | 29.97 | 29.97 | -0.108 | CL |
| 2026-06-24 | SN006 | 25 | 23.98 | 23.976 | 23.976 | -0.053 | CL |
| 2026-06-24 | SN006 | 25 | 25 | 25 | 25 | 0.01 | CL |
| 2026-06-24 | SN006 | 25 | 29.97 | 29.97 | 29.97 | -0.096 | CL |
| 2026-06-25 | SN001 | -20 | 23.98 | 23.976 | 23.976 | -0.186 | CL |
| 2026-06-25 | SN001 | -20 | 25 | 25 | 25 | -0.12 | CL |
| 2026-06-25 | SN001 | -20 | 29.97 | 29.97 | 29.97 | -0.232 | CL |
| 2026-06-25 | SN002 | -20 | 23.98 | 23.976 | 23.976 | -0.295 | CL |
| 2026-06-25 | SN002 | -20 | 25 | 25 | 25 | -0.234 | CL |
| 2026-06-25 | SN002 | -20 | 29.97 | 29.97 | 29.97 | -0.336 | CL |
| 2026-06-25 | SN003 | -20 | 23.98 | 23.976 | 23.976 | 0.014 | CL |
| 2026-06-25 | SN003 | -20 | 25 | 25 | 25 | 0.081 | CL |
| 2026-06-25 | SN003 | -20 | 29.97 | 29.97 | 29.97 | -0.025 | CL |
| 2026-06-25 | SN004 | -20 | 23.98 | 23.976 | 23.976 | -0.127 | CL |
| 2026-06-25 | SN004 | -20 | 25 | 25 | 25 | -0.065 | CL |
| 2026-06-25 | SN004 | -20 | 29.97 | 29.97 | 29.97 | -0.17 | CL |
| 2026-06-25 | SN005 | -20 | 23.98 | 23.976 | 23.976 | 0.047 | CL |
| 2026-06-25 | SN005 | -20 | 25 | 25 | 25 | 0.108 | CL |
| 2026-06-25 | SN005 | -20 | 29.97 | 29.97 | 29.97 | 0.001 | CL |
| 2026-06-25 | SN006 | -20 | 23.98 | 23.976 | 23.976 | -0.233 | CL |
| 2026-06-25 | SN006 | -20 | 25 | 25 | 25 | -0.167 | CL |
| 2026-06-25 | SN006 | -20 | 29.97 | 29.97 | 29.97 | -0.282 | CL |
| 2026-06-26 | SN001 | 0 | 23.98 | 23.976 | 23.976 | -0.115 | CL |
| 2026-06-26 | SN001 | 0 | 25 | 25 | 25 | -0.048 | CL |
| 2026-06-26 | SN001 | 0 | 29.97 | 29.97 | 29.97 | -0.163 | CL |
| 2026-06-26 | SN002 | 0 | 23.98 | 23.976 | 23.976 | -0.175 | CL |
| 2026-06-26 | SN002 | 0 | 25 | 25 | 25 | -0.112 | CL |
| 2026-06-26 | SN002 | 0 | 29.97 | 29.97 | 29.97 | -0.217 | CL |
| 2026-06-26 | SN003 | 0 | 23.98 | 23.976 | 23.976 | -0.027 | CL |
| 2026-06-26 | SN003 | 0 | 25 | 25 | 25 | 0.038 | CL |
| 2026-06-26 | SN003 | 0 | 29.97 | 29.97 | 29.97 | -0.071 | CL |
| 2026-06-26 | SN004 | 0 | 23.98 | 23.976 | 23.976 | -0.037 | CL |
| 2026-06-26 | SN004 | 0 | 25 | 25 | 25 | 0.027 | CL |
| 2026-06-26 | SN004 | 0 | 29.97 | 29.97 | 29.97 | -0.082 | CL |
| 2026-06-26 | SN005 | 0 | 23.98 | 23.976 | 23.976 | 0.005 | CL |
| 2026-06-26 | SN005 | 0 | 25 | 25 | 25 | 0.068 | CL |
| 2026-06-26 | SN005 | 0 | 29.97 | 29.97 | 29.97 | -0.036 | CL |
| 2026-06-26 | SN006 | 0 | 23.98 | 23.976 | 23.976 | -0.157 | CL |
| 2026-06-26 | SN006 | 0 | 25 | 25 | 25 | -0.086 | CL |
| 2026-06-26 | SN006 | 0 | 29.97 | 29.97 | 29.97 | -0.201 | CL |
| 2026-06-29 | SN001 | 40 | 23.98 | 23.976 | 23.976 | -0.004 | CL |
| 2026-06-29 | SN001 | 40 | 25 | 25 | 25 | 0.058 | CL |
| 2026-06-29 | SN001 | 40 | 29.97 | 29.97 | 29.97 | -0.049 | CL |
| 2026-06-29 | SN002 | 40 | 23.98 | 23.976 | 23.976 | -0.106 | CL |

… (32 more rows in the original file)

**Sheet: T08 TC to TLS**

| T-08  TC FRAME START MINUS TLS FRAME START   SN003, 25 °C, time interval counter, zeroed at rate change. Counter carried past whole frames. |   |   |   |
|---|---|---|---|
| Hours | 25 fps, µs | 23.98 fps, µs | 29.97 fps, µs |
| 0 | 2.4 | 2.1 | 2.3 |
| 1 | 2.5 | 3838.6 | 3998.1 |
| 2 | 1.7 | 7674.9 | 7994 |
| 3 | 2.2 | 11510.7 | 11990 |
| 4 | 2 | 15346.3 | 15986.9 |
| 5 | 2.1 | 19182.6 | 19982.8 |
| 6 | 2.6 | 23019.1 | 23978.5 |
| 7 | 2.1 | 26855.5 | 27973.8 |
| 8 | 2.5 | 30691.3 | 31970 |
| 9 | 1.9 | 34527.1 | 35966.1 |
| 10 | 2.5 | 38363.9 | 39962.2 |
| 11 | 2.2 | 42200.6 | 43958.6 |
| 12 | 2 | 46036.3 | 47953.6 |
| 13 | 2 | 49872.7 | 51950.6 |
| 14 | 2 | 53708.6 | 55946.2 |
| 15 | 2.4 | 57544.4 | 59943 |
| 16 | 1.4 | 61380.7 | 63938.2 |
| 17 | 1.9 | 65217 | 67934.8 |
| 18 | 2.5 | 69054 | 71930.4 |
| 19 | 2.4 | 72889.4 | 75926.9 |
| 20 | 2.3 | 76724.9 | 79922.8 |
| 21 | 2.9 | 80561.8 | 83918.7 |
| 22 | 1.3 | 84397.6 | 87915 |
| 23 | 2 | 88234.4 | 91909.9 |
| 24 | 2.5 | 92070 | 95906.6 |

**Sheet: T03 T04 current**

| T-03 / T-04  BATTERY CURRENT at 3.70 V, 25 °C, mean of SN001 to SN006 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| State | TC | TLS | OLED | BLE | Mean mA | Max mA | Note |
| Off | off | off | off | off | 0.014 | 0.019 | Switched off, no USB |
| Start | off | off | on | off | 128 | 141 | Press to first frame, 1.42 s |
| Run, normal | on | on | dim | advertising | 96 | 99.4 | PRD PWR-1 condition |
| Run, OLED bright | on | on | full | advertising | 118 | 122 |   |
| Run, OLED off | on | on | off | advertising | 84.1 | 87 |   |
| Run, sync off | on | off | dim | advertising | 71.3 | 73.8 |   |
| Firmware update | off | off | off | off | 22.5 | 24 | ROM bootloader, USB connected |
| Run-down: run, normal, full pack to 3.20 V |   |   |   |   |   |   |   |
| Unit | Chamber °C | Hours | mAh out |   |   |   |   |
| SN001 | 25 | 24.7 | 2371 |   |   |   |   |
| SN004 | 25 | 24.9 | 2388 |   |   |   |   |
| SN002 | -10 | 17.6 | 1690 |   |   |   |   |
| SN006 | -20 | 14.8 | 1421 |   |   |   |   |

**Sheet: T12 start**

| T-12  START SEQUENCE   SN003, 3.8 V pack, time from power button press |   |   |
|---|---|---|
| Event | ms | Seen on |
| Q1 on | 4 | VSW |
| +3V3 in regulation | 11 | U3 PG |
| +5VA in regulation | 13 | C10 |
| -2V5 in regulation | 14 | C11 |
| NRST released | 23 | U8 pin 7 |
| MCU pins configured | 61 | LED on |
| FPGA reset released | 63 | FPGA\_CRESET\_N |
| FPGA configured | 148 | FPGA\_CDONE |
| PLL locked | 151 | FR\_STATUS |
| Trim and oscillator settled | 1290 | counter |
| LTC\_OE high, first valid frame on TC OUT | 1420 | J3 pin 5 |
| TLS on (if enabled) | 1425 | J4 |

## TG-2\_EVT\_report\_TL-0451.pdf

[Open the file](inputs/TG-2_EVT_report_TL-0451.pdf) · PDF, 226 KB

```
--- page 1 of 3 ---
Casitas Sync Works LLC   TL-0451   16 July 2026
Page 1
TG-2 EVT Test Report
Report
Board
Units
Dates
By
TL-0451
510-0231 Rev A
SN001 to SN008
22 June to 16 July 2026
Carol Lee
Eight boards from Pacoima, hand-finished in the shop, two-wire packs. SN001 to SN006 ran the full list. SN007 went to
Luis and SN008 is the cut-up board. Firmware 0.9.3, FPGA 0x0107. Raw readings are in TG-2_EVT_data.xlsx.
1 Results
Test
PRD
What
Result
Limit
Verdict
T-01
-
Supply rails, no load to full load
+3V3 3.28 to 3.33, +5VA 4.96 to 5.06, -2V5
-2.44 to -2.53, +1V2 1.19 to 1.21 V
±5 %
Pass
T-02
PWR-5
Off current
14 µA mean, 19 µA max
30 µA
Pass
T-03
PWR-1
Run current, normal
96.0 mA mean, 99.4 max at 3.70 V
-
Info
T-04
PWR-1
Run-down at 25 °C
24.7 h, 24.9 h
24 h
Pass
T-05
TC-3, TC-4
TC OUT into 10 kΩ load box, Fig. 1
1.94 to 1.98 Vpp, rise 39.6 to 41.9 µs
1.8 to 2.2 Vpp,
30 to 50 µs
Pass
T-06
TIM-1
LTC frequency against nominal,
-20 to +50 °C
Worst +0.24 and -0.23 ppm at 25 fps.
Section 2
±0.65 ppm
Pass
T-07
TIM-1
Two units jammed, 24 h on the
bench at 25 °C
SN001/SN002 at 25 fps: 0.07 frame.
SN003/SN005 at 23.98: 0.04 frame
1 frame
Pass
T-08
TIM-3
TC to TLS alignment over 24 h.
Section 3
25: 2 µs, no trend. 23.98: 92.1 ms. 29.97:
95.9 ms
±50 µs
Open,
item 3
T-09
GEN-2
TLS at J4, 1 m RG-59 to the scope,
Fig. 2
0.598 to 0.606 Vpp, half-sync 592 ns, rise 49
ns
0.6 Vpp ±10 %
Pass
T-10
TC-5, TC-6
Jam from 0.5, 2 and 5 Vpp LTC, all
rates
0.9 s worst. No false lock in 200 tries
2 s
Pass
T-11
PWR-2
Charge from empty, unit off, 23
°C
450 mA, 6.7 h. Ends at 4.20 V
8 h
Pass
T-12
TC-7, UI-4
Start-up and reset, J3 pin 5 on
scope
First frame at 1.42 s. Nothing over 12 mV
before that. NRST held low 10 s: nothing
3 s, 50 mV
Pass
T-13
-
I2C at 400 kHz
SCL rise 0.93 µs. 0.21 µs with 2.2 kΩ
0.30 µs
Fail,
ECO-007
T-14
RF-1
Phone connects
18 m indoors
-
Info
T-15
ENV-1
Runs 4 h each at -20 and +50 °C
6 of 6
No stop
Pass
T-16
PWR-4
Low battery
Warn at 3.45 V, 2.1 h before cut-off. Off at
3.20 V, outputs mute first
30 min
Pass
T-17
FW-1
Firmware update over USB
12 of 12. TC OUT quiet throughout
50 mV
Pass
Not run at EVT: PWR-3 (charger TS is a fixed resistor on Rev A), ENV-2, ENV-3, ENV-4, emissions. Pack weight not final, so
MEC-1 is open. Assembled SN001 weighs 178 g.
2 Frequency over temperature (T-06)
LTC frame frequency on a counter with GPS reference, 1000 s gate, in ppm from nominal. Units were trimmed at 25 °C on
22 June. 25 fps shown. 23.98 and 29.97 came out the same within 0.12 ppm, see the data file.

--- page 2 of 3 ---
Casitas Sync Works LLC   TL-0451   16 July 2026
Page 2
Unit
-20 °C
0 °C
25 °C
40 °C
50 °C
SN001
-0.12
-0.05
+0.02
+0.06
+0.09
SN002
-0.23
-0.11
-0.01
-0.04
-0.10
SN003
+0.08
+0.04
-0.02
-0.07
-0.12
SN004
-0.06
+0.03
+0.03
+0.15
+0.24
SN005
+0.11
+0.07
+0.00
+0.05
+0.13
SN006
-0.17
-0.09
+0.01
+0.08
+0.16
All six are inside the data book figure for U10 (±0.5 ppm over temperature plus trim and supply). No ageing data. The
boards are too new.
3 TC walks against TLS (T-08, item 3)
At 24, 25 and 30 the two outputs stay together. At 23.98 and 29.97 timecode slides later against sync at a steady rate,
about 3.8 ms and 4.0 ms an hour. Every unit does it and by the same amount. Power cycling puts it back to zero and it
starts again. Chamber temperature makes no difference.
SN003 at 25 °C.
Cause not found. Suspect the timebase: U10 noise, or the PLL in U9 losing count. I have put in ECO-010 to change U10 for
an oven part. Luis says the PLL lock bit never drops.

--- page 3 of 3 ---
Casitas Sync Works LLC   TL-0451   16 July 2026
Page 3
4 Scope captures
Fig. 1. TC OUT, SN003, 25 fps, 10 kΩ load box.
Fig. 2. TLS at J4, SN003, 1080p24.
5 Open items
Item
What
Where it went
1
I2C rise time
ECO-007, reworked and checked
2
Trim steps 0.08 ppm when OLED switches
ECO-005, tried on SN005
3
TC walks against TLS at 23.98 and 29.97
ECO-010, pending
4
LED too bright
ECO-002
5
BLE drop-out at low battery
ECO-003
6
Pack thermistor not wired
ECO-006
C. Lee, 16 July 2026
```

## TG-2\_PRD\_r4.docx

[Open the file](inputs/TG-2_PRD_r4.docx) · Word document, 39 KB

#### TG-2 Timecode and Sync Generator: Product Requirements

| **Doc**  | **Revision** | **Date**     | **Owner**      |
|----------|--------------|--------------|----------------|
| PRD TG-2 | r4           | 14 July 2026 | Andrea Salazar |

##### 1 What it is

A pocket box that sits on a camera, recorder or slate and gives it timecode and tri-level sync. It is jammed once from a master and then free-runs on its own crystal. It replaces the TG-1, which has timecode only, and is aimed at rental houses and sound mixers. First customer is Magnolia Camera Rental with 24 units. First shipment is 5 October 2026 from a pilot build of 40.

##### 2 How it is used

Normal day: units are jammed together at call, fixed to cameras with hook-and-loop or carried in a sound bag, and left alone. Cameras may be outside in the desert or on a car rig while the recorder is in an air-conditioned stage. Units are charged overnight from USB wall plugs, usually switched off and usually in the truck. Setup is from the front panel or a phone.

##### 3 Requirements

**Timecode**

| **ID** | **Requirement**                                                                                                                                             |
|--------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|
| TC-1   | Rates: 23.98, 24, 25, 29.97 NDF, 29.97 DF, 30.                                                                                                              |
| TC-2   | LTC to SMPTE ST 12-1 on TC OUT, with user bits.                                                                                                             |
| TC-3   | TC OUT level 2.0 Vpp ±10 % into 10 kΩ.                                                                                                                      |
| TC-4   | TC OUT rise and fall 40 ±10 µs, 10 to 90 %.                                                                                                                 |
| TC-5   | TC IN takes 0.5 to 5 Vpp. Input impedance 10 kΩ or more.                                                                                                    |
| TC-6   | Jams to TC IN within 2 s of valid code.                                                                                                                     |
| TC-7   | TC OUT is silent (no change over 50 mV) from power-on to the first valid frame, and through reset, firmware update and power-off. Cameras latch on to junk. |

**Timing**

| **ID** | **Requirement**                                                                                                                                                                |
|--------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| TIM-1  | Two TG-2 units jammed together agree within 1 frame after 24 h, at every rate, anywhere in the operating temperature range, for 12 months from shipment without recalibration. |
| TIM-2  | A unit set to time of day stays within 1 frame of real time for 24 h at every rate.                                                                                            |
| TIM-3  | The TC frame start and the TLS frame start are aligned within ±50 µs and stay aligned for as long as the unit runs.                                                            |
| TIM-4  | Crystal can be trimmed on a bench against a 10 MHz or 1 PPS reference without opening the case. Date of last trim is stored and shown.                                         |

**Sync**

| **ID** | **Requirement**                                                              |
|--------|------------------------------------------------------------------------------|
| GEN-1  | Tri-level sync for 1080p at 23.98, 24, 25, 29.97, 30 and 1080i at 50, 59.94. |
| GEN-2  | Tri-level sync to SMPTE ST 274 on a 75 Ω BNC.                                |
| GEN-3  | Sync output can be turned off to save battery.                               |

**Power**

| **ID** | **Requirement**                                                                                       |
|--------|-------------------------------------------------------------------------------------------------------|
| PWR-1  | Runs 24 h on a full new pack at 25 °C with TC and sync on and display dimmed.                         |
| PWR-2  | Charges from any USB-C 5 V source in 8 h or less. Runs while charging.                                |
| PWR-3  | Charging is blocked when the pack is outside its rated charging temperature, with the unit on or off. |
| PWR-4  | Warns at 30 min or more remaining. Shuts down cleanly.                                                |
| PWR-5  | Loses no more than 10 % of charge in 6 months switched off.                                           |

**Panel**

| **ID** | **Requirement**                                                                         |
|--------|-----------------------------------------------------------------------------------------|
| UI-1   | Rotary encoder with push for all setup. Separate power button on the side. (New in r4.) |
| UI-2   | OLED shows running timecode, rate, battery, sync state.                                 |
| UI-3   | Red/green LED readable in sun and not a nuisance on a dark stage.                       |
| UI-4   | Running timecode within 3 s of pressing power.                                          |

**Radio and firmware**

| **ID** | **Requirement**                                    |
|--------|----------------------------------------------------|
| RF-1   | Bluetooth LE for setup from a phone.               |
| RF-2   | Ready-made certified radio module only.            |
| FW-1   | Firmware update over USB without opening the case. |

**Environment and case**

| **ID** | **Requirement**                                                             |
|--------|-----------------------------------------------------------------------------|
| ENV-1  | Works from -20 to +50 °C.                                                   |
| ENV-2  | Stored from -30 to +60 °C.                                                  |
| ENV-3  | Survives 1 m drop to concrete, 6 faces.                                     |
| ENV-4  | ESD ±4 kV contact, ±8 kV air on all connectors and controls, IEC 61000-4-2. |
| MEC-1  | Case 90 x 62 x 24 mm, 190 g or less.                                        |
| MEC-2  | Rear panel: TC on 5-pin LEMO 0B, sync on BNC, USB-C.                        |

**Introduction**

| **ID** | **Requirement**                                                                                                  |
|--------|------------------------------------------------------------------------------------------------------------------|
| COM-1  | Sold and rented in the US first. The HFS lists every approval, mark and test needed before the first unit ships. |
| COM-2  | Board test at the assembler 6 min or less per board.                                                             |

##### 4 Revisions

| **Rev** | **Date**    | **Change**                                               |
|---------|-------------|----------------------------------------------------------|
| r1      | 9 Feb 2026  | First issue                                              |
| r2      | 2 Mar 2026  | Sync output added                                        |
| r3      | 11 May 2026 | PWR-5, ENV-4 added. TC OUT level cut from 2.5 to 2.0 Vpp |
| r4      | 14 Jul 2026 | UI-1 encoder. TIM-4 and COM-2 added                      |

## TG-2\_databook\_pages.pdf

[Open the file](inputs/TG-2_databook_pages.pdf) · PDF, 41 KB

```
--- page 1 of 4 ---
TG-2 data book pages   13 August 2026
Page 1
TG-2 data book pages
Copied from makers' data books by M. Kaplan, 13 August 2026. Only parts where the HFS will need a number.
STM32L476 is not here (ST DS10198 and RM0351). Passives, regulators and connectors are to their usual series ratings.
U10 Ostrand OVT53-27.000-C3, voltage-trimmed TCXO (fitted, Rev A and Rev B)
27.000 MHz, CMOS output, 5.0 x 3.2 mm. Supply 2.8 to 3.5 V.
Item
Value
Condition
Frequency at 25 °C, as shipped
±1.5 ppm max
After reflow, VC at mid-range. Trims out
Frequency over temperature
±0.5 ppm max
-30 to +75 °C, referred to 25 °C
Supply sensitivity
±0.1 ppm max
VDD ±5 %
Ageing, first year
±1.0 ppm max
At 25 °C
Ageing, each year after
±0.5 ppm max
At 25 °C
Trim range
±8 ppm min
VC 0.5 to 2.5 V, frequency rises with VC
Start-up
2 ms typ, 10 ms max
To 90 % amplitude
Settling
1.5 s max
To within ±0.1 ppm of final, 25 °C
Supply current
1.5 mA typ, 2.5 mA
max
Ostrand OCX14-27.000, oven oscillator (named in ECO-010)
27.000 MHz, CMOS output, 14.0 x 9.0 mm, 7-pad. Supply 3.3 V ±5 %.
Item
Value
Condition
Frequency over temperature
±0.02 ppm max
-20 to +70 °C
Supply sensitivity
±0.01 ppm max
VDD ±5 %
Ageing, first year
±0.3 ppm max
After 30 days running
Trim range
±3 ppm min
VC 0.3 to 3.0 V
Warm-up
3 min max
To within ±0.1 ppm of final, 25 °C
Power, warm-up
1.1 W max
At 3.3 V
Power, steady
360 mW typ at 25 °C,
560 mW typ at -20 °C
At 3.3 V, still air
Price, 100 off
$45.90
Quote OF-22817, 15 July 2026
U14 Trim DAC
12-bit, I2C, non-volatile start-up code. Output = VREF x code / 4096. Start-up code is loaded at power-on, before the bus
is used.
Item
Value
Condition
Tennant TDA12-60S6 (Rev A)
0x60
A0 to GND. 0x61 with A0 to VDD
Paxton PD5312-S6 (ECO-004)
0x4C
A0 to GND. 0x4D with A0 to VDD
Start-up code from maker
0x800, both parts
Mid-scale. Rewritten at trim
Non-volatile writes
10,000 min
PD5312

--- page 2 of 4 ---
TG-2 data book pages   13 August 2026
Page 2
U9 Corvane CV1K-Q100, FPGA
1280 logic cells, one PLL, loaded over SPI by a host or from flash.
Item
Value
Condition
User I/O before CDONE is high
Input with pull-up, 50
kΩ typ
From power-on, and whenever CRESET_N is low
User I/O after CDONE
As configured
Within 1 µs
VOH, LVCMOS33
VCCIO - 0.2 V min
4 mA
PLL output range
16 to 275 MHz
Integer feedback and output dividers
PLL period jitter
±60 ps typ
135 MHz from 27 MHz
U12 Tennant AS4501-S6, analog switch
Single pole, normally open. IN high closes the switch. V+ 5 V, V- -2.5 V.
Item
Value
Condition
IN high
1.5 V min
Closed
IN low
0.5 V max
Open
IN input current
±1 µA max
On resistance
9 Ω typ, 15 Ω max
Off isolation
-78 dB typ
10 kΩ load, 20 kHz
U13 Tennant VA6100-S6, video amplifier
Voltage feedback, 200 MHz, stable at a gain of 2 or more. V+ 5 V, V- -2.5 V.
Item
Value
Condition
Output swing
-1.3 to +3.8 V min
150 Ω load
Output current
±80 mA min
PD_N low
Output high
impedance, 25 µA
supply
Threshold 0.6 V max low, 1.4 V min high
Bandwidth at gain of 4
60 MHz typ
150 Ω load

--- page 3 of 4 ---
TG-2 data book pages   13 August 2026
Page 3
U1 Halden HC4220-42QD, charger with power path
Linear, 4.20 V ±0.5 %. SYS is fed from VIN when USB is present, load first, pack with what is left.
Item
Value
Condition
Charge current
1000 V / R_ISET
452 mA with 2.21 kΩ
Input current limit
500 mA max
Fixed
Ends charge at
10 % of set current
CE_N
Low = charge.
Pull-down 1 MΩ
inside
0.4 V max low, 1.4 V min high
TS, charge stops when R above
28.2 kΩ
0 °C with a 10 kΩ, B 3380 thermistor
TS, charge stops when R below
4.90 kΩ
45 °C with the same thermistor
TS not used
10 kΩ to GND
Thermal fold-back
Starts at 110 °C
junction
Packs 610-0044 and 610-0044-3W
One cell, lithium-ion, with protection board. Lucerne Cell LC103464.
Item
Value
Condition
Rated capacity
2600 mAh min
0.2 C, 25 °C, 4.20 to 3.00 V
Charge temperature
0 to +45 °C
Not to be charged outside this range
Discharge temperature
-20 to +60 °C
Charge current
1300 mA max
Capacity after 300 cycles
80 % min
25 °C
Harness, 610-0044
2-wire
In stock, 60
Harness, 610-0044-3W
3-wire, 10 kΩ B 3380
NTC on middle wire
5 weeks from order, 50 minimum
UN 38.3
Test summary
LC-4403
Both harnesses
U18 Norvane NB51-M-A2, Bluetooth LE module
Bluetooth 5.1, chip antenna on the module.
Item
Value
Condition
Output power
+4 dBm max
Conducted
FCC
Single modular
approval, FCC ID
2AZQN-NB51M
Part 15.247. Mobile and portable use
ISED
IC 27710-NB51M
Serial port
1 Mbit/s, RTS/CTS
Maker default
RST_N
Low 1 ms min resets

--- page 4 of 4 ---
TG-2 data book pages   13 August 2026
Page 4
Small parts
Item
Value
Condition
U21 PC2950 push-button controller
Turns on after 32 ms
press. Off when
KILL_N is low, or 8 s
press
KILL_N ignored for 500 ms after turn-on
U17 RS2930 reset
2.93 V ±1.5 %, 10 ms
typ
Open drain
U2 FG2036 fuel gauge
I2C 0x36, fixed
U15 TS4810 temperature
I2C 0x48 with ADD0
to GND
±1 °C, sits beside U10
U19 24LC02B EEPROM
I2C 0x50
J5 OLED 620-0013
I2C 0x3C with SA0 low
128 x 64, SSD1306 type
U3 PB3330 buck-boost
90 % typ efficiency
VIN 3.7 V, 100 to 300 mA
U7 LD1030-30 LDO (ECO-005)
3.0 V ±1 %, 150 mA
0.1 V dropout at 10 mA
D4 BAT54S (ECO-011)
0.32 V max
1 mA
```

## TG-2\_handover\_thread.eml

[Open the file](inputs/TG-2_handover_thread.eml) · email, 4 KB

```
From: Minh Kaplan <minh@casitassync.com>
To: hardware@casitassync.com
Cc: Andrea Salazar <andrea@casitassync.com>, Luis Delgado <luis@casitassync.com>
Date: Fri, 14 Aug 2026 18:22:10 -0700
Subject: TG-2 handover, I'm out from tomorrow until 8 Sept

Where TG-2 stands.

Rev B layout is finished to the approved ECOs and plotted. It is not released.
Nobody has redrawn the schematic to Rev B yet, so Rev A sheets + netlist + ECO
log is the Rev B definition. Resistor and cap values are free to change until
the files go Monday 24th. Luis can move a net to another pin in the layout,
call it half a day. Anything that needs a new footprint is a new layout and
costs us the October date.

U9 has no flash, Luis loads it from the MCU. Until that is done its pins
are whatever the data book says they are.

Firmware update: the app writes a flag, resets, and jumps to the ST ROM
bootloader. A unit can sit there as long as the user leaves it, I have seen
20 minutes.

Data book pages for the parts that are ours to worry about are in the PDF.
I did not copy anything for the STM32, you know it better than I do.

The mails below are the ones that changed something.

Minh


---------- Forwarded message ----------
From: Bradley Mills <bmills@pacoimacircuit.com>
To: Minh Kaplan <minh@casitassync.com>
Date: Tue, 11 Aug 2026 09:05:44 -0700
Subject: RE: 510-0231 rev B slot

Minh,

You have the line from 31 Aug. Files and BOM by end of Monday 24 Aug or we
give the slot to somebody else. 40 boards, tested, back to you Fri 11 Sept.

For board test my people need numbers with limits and what to connect. The
fixture has USB power, a bench supply on the battery connector, a DMM, a
counter with GPS reference, a scope, and SWD. They will not read a schematic.
If it isn't in your spec it doesn't get tested.

Bradley Mills
Program Manager, Pacoima Circuit Assembly


---------- Forwarded message ----------
From: Guadalupe Flores <gflores@magnoliacamera.com>
To: Andrea Salazar <andrea@casitassync.com>
Date: Thu, 30 Jul 2026 15:48:02 -0700
Subject: Re: TG-2, PO MCR-4471

Andrea,

PO for 24 is signed, MCR-4471, deliver 5 October.

You asked how they will really be used. Twelve go out in pairs on camera
packages, twelve loose. Jobs mix your boxes with two other makes and with
our TG-1s, and half the cameras take sync as well as code. Jam is at call and
again at lunch, so six hours apart, seven on a bad day. Nobody will do it
more often than that. Outside units can be on a hood mount at 110 F while
the recorder is in the truck with the AC on.

Features and episodic are nearly all 23.98. The reality shows want 29.97 drop on time of day, set to
the wall clock in the morning and still right at wrap.

Sync leads are 75 ohm, some run 30 feet into a camera or a DA.

We have a GPS reference on the bench and check everything with a crystal in
it once a year. We could do it more often if you tell us to, but tell us now
because it goes in the job system. What I need from you is a figure for the rental
sheet: how many frames two of these will be apart, after how long. We will
check it when they arrive and send back any that miss.

Guadalupe Flores
Service Manager, Magnolia Camera Rental


---------- Forwarded message ----------
From: Vernon Freeman <vernon@casitassync.com>
To: all@casitassync.com
Date: Thu, 23 Jul 2026 17:31:15 -0700
Subject: EVT review, what we decided

Short version of today.

1. Interlaced sync is gone. 1080p only, all five rates. Nobody at Magnolia or
   anywhere else asked for it. PRD stays as it is, the HFS will say p only.
2. Run time goes from 24 h to 20 h at 25 C. We measured 24.7 and I want margin
   for old packs. That is the floor. Magnolia has been told 20.
3. Sync stays on BNC (ECO-008 dead).
4. Pack thermistor moves to Rev C. We have 60 of the two-wire packs.
5. The oven oscillator, ECO-010: I am not signing $41.60 a unit on "suspected".
   Show me in the HFS that we need it or that we don't.
6. Encoder is in (ECO-009).

Vernon
```

## TG-2\_netlist\_510-0231\_revA.csv

[Open the file](inputs/TG-2_netlist_510-0231_revA.csv) · CSV table, 13 KB

| # 510-0231 REV A netlist export 2026-04-30 18:12  (NC = no connect) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| REFDES | VALUE | SHEET | PIN | PINNAME | NET | FITTED |
| C1 | 10uF | 1 | 1 | 1 | VBUS\_F | Y |
| C1 | 10uF | 1 | 2 | 2 | GND | Y |
| C2 | 10uF | 1 | 1 | 1 | VBAT | Y |
| C2 | 10uF | 1 | 2 | 2 | GND | Y |
| C3 | 22uF | 1 | 1 | 1 | VSYS | Y |
| C3 | 22uF | 1 | 2 | 2 | GND | Y |
| C4 | 100nF | 1 | 1 | 1 | +3V3 | Y |
| C4 | 100nF | 1 | 2 | 2 | GND | Y |
| C5 | 100nF | 1 | 1 | 1 | VBAT | Y |
| C5 | 100nF | 1 | 2 | 2 | GND | Y |
| C6 | 1uF | 2 | 1 | 1 | CPP | Y |
| C6 | 1uF | 2 | 2 | 2 | CPN | Y |
| C7 | 22uF | 2 | 1 | 1 | VSW | Y |
| C7 | 22uF | 2 | 2 | 2 | GND | Y |
| C8 | 22uF | 2 | 1 | 1 | +3V3 | Y |
| C8 | 22uF | 2 | 2 | 2 | GND | Y |
| C9 | 22uF | 2 | 1 | 1 | +3V3 | Y |
| C9 | 22uF | 2 | 2 | 2 | GND | Y |
| C10 | 10uF | 2 | 1 | 1 | +5VA | Y |
| C10 | 10uF | 2 | 2 | 2 | GND | Y |
| C11 | 10uF | 2 | 1 | 1 | -2V5 | Y |
| C11 | 10uF | 2 | 2 | 2 | GND | Y |
| C12 | 1uF | 2 | 1 | 1 | +1V2 | Y |
| C12 | 1uF | 2 | 2 | 2 | GND | Y |
| C13 | 10uF | 2 | 1 | 1 | +1V2 | Y |
| C13 | 10uF | 2 | 2 | 2 | GND | Y |
| C14 | 100nF | 2 | 1 | 1 | NRST | Y |
| C14 | 100nF | 2 | 2 | 2 | GND | Y |
| C15 | 10uF | 2 | 1 | 1 | VSW | Y |
| C15 | 10uF | 2 | 2 | 2 | GND | Y |
| C16 | 12pF | 3 | 1 | 1 | OSC32\_IN | Y |
| C16 | 12pF | 3 | 2 | 2 | GND | Y |
| C17 | 12pF | 3 | 1 | 1 | OSC32\_OUT | Y |
| C17 | 12pF | 3 | 2 | 2 | GND | Y |
| C18 | 18pF | 3 | 1 | 1 | OSC\_IN | Y |
| C18 | 18pF | 3 | 2 | 2 | GND | Y |
| C19 | 18pF | 3 | 1 | 1 | OSC\_OUT | Y |
| C19 | 18pF | 3 | 2 | 2 | GND | Y |
| C20 | 100nF | 3 | 1 | 1 | +3V3 | Y |
| C20 | 100nF | 3 | 2 | 2 | GND | Y |
| C21 | 100nF | 3 | 1 | 1 | +3V3 | Y |
| C21 | 100nF | 3 | 2 | 2 | GND | Y |
| C22 | 100nF | 3 | 1 | 1 | +3V3 | Y |
| C22 | 100nF | 3 | 2 | 2 | GND | Y |
| C23 | 100nF | 3 | 1 | 1 | +3V3 | Y |
| C23 | 100nF | 3 | 2 | 2 | GND | Y |
| C24 | 100nF | 3 | 1 | 1 | +3V3 | Y |
| C24 | 100nF | 3 | 2 | 2 | GND | Y |
| C25 | 100nF | 3 | 1 | 1 | +3V3 | Y |
| C25 | 100nF | 3 | 2 | 2 | GND | Y |
| C26 | 10uF | 3 | 1 | 1 | +3V3 | Y |
| C26 | 10uF | 3 | 2 | 2 | GND | Y |
| C27 | 1uF | 3 | 1 | 1 | +3V3 | Y |
| C27 | 1uF | 3 | 2 | 2 | GND | Y |
| C28 | 10nF | 3 | 1 | 1 | VSW\_SENSE | Y |
| C28 | 10nF | 3 | 2 | 2 | GND | Y |
| C29 | 1uF | 2 | 1 | 1 | VSYS | Y |
| C29 | 1uF | 2 | 2 | 2 | GND | Y |

… (415 more rows in the original file)

## TG-2\_schematic\_510-0231\_revA.pdf

[Open the file](inputs/TG-2_schematic_510-0231_revA.pdf) · PDF, 39 KB

```
--- page 1 of 6 ---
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
A
A
B
B
C
C
D
D
E
E
F
F
CASITAS SYNC WORKS LLC
Los Angeles, CA
TG-2 MAIN BOARD - USB, CHARGER, BATTERY
DWG 510-0231  REV A  2026-04-30  DRAWN M. KAPLAN
SHEET 1 OF 6
NOTES
1. Charge current set by R3.
2. R12 not fitted. Pack harness is 2-wire, J2 pins 1 and 3.
3. J1: two 5.1k Rd, sink only, no PD.
J1
USB-C
VBUS
A4/B9
USB_VBUS
CC1
A5
CC1
CC2
B5
CC2
D+
A6/B6
USB_DP_C
D-
A7/B7USB_DM_C
GND
A1/B12
GND
SHIELD SH
CHASSIS
U16
ESD-2CH
IO1
1
USB_DP_C
GND
2
GND
IO2
3
USB_DM_C
IO2 4
USB_DM
VBUS 5
VBUS_F
IO1 6
USB_DP
U1
HC4220
VIN
1
VBUS_F
ISET
2
CHG_ISET
TS
3
CHG_TS
CE_N
4
CHG_CE_N
STAT_N
5
CHG_STAT_N
GND 6
GND
BAT
7
VBAT
SYS
8
VSYS
GND EP
GND
J2
BATT 3P
BAT+
1
VBAT
NTC
2
BAT_NTC
BAT- 3
GND
U2
FG2036
CELL
1
VBAT
GND
2
GND
SDA
3
I2C1_SDA
SCL 4
I2C1_SCL
ALRT_N 5
VDD 6
+3V3
R1
5.1k
CC1
GND
R2
5.1k
CC2
GND
F1
PTC 1.1A
USB_VBUS
VBUS_F
D1
TVS 5V
VBUS_F
GND
R3
2.21k
CHG_ISET
GND
R11
10.0k
CHG_TS
GND
R12
0Ω  DNP
CHG_TS
BAT_NTC
R13
100k
CHG_CE_N
GND
R14
100k
CHG_STAT_N
+3V3
R15
100k
VBUS_F
VBUS_DET
R16
150k
VBUS_DET
GND
C1
10uF
VBUS_F
GND
C2
10uF
VBAT
GND
C3
22uF
VSYS
GND
C4
100nF
+3V3
GND
C5
100nF
VBAT
GND

--- page 2 of 6 ---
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
A
A
B
B
C
C
D
D
E
E
F
F
CASITAS SYNC WORKS LLC
Los Angeles, CA
TG-2 MAIN BOARD - POWER SWITCH, RAILS, RESET
DWG 510-0231  REV A  2026-04-30  DRAWN M. KAPLAN
SHEET 2 OF 6
NOTES
1. Press SW1 to latch on. KILL_N from MCU drops the latch.
2. +5VA and -2V5 run whenever +3V3 is up.
Q1
PMOS
G
1
PWR_GATE
S
2
VSYS
D 3
VSW
U21
PC2950
VIN
1
VSYS
PB_N
2
BTN_PWR
GND
3
GND
EN_N 4
PWR_GATE
INT_N 5
PWR_BTN_N
KILL_N 6
PWR_KILL_N
U3
PB3330
VIN
1
VSW
EN
2
VSW
L1
3
LX1
L2
4
LX2
VOUT 5
+3V3
PG
6
PG_3V3
GND 7
GND
U4
BT5050
VIN
1
VSW
EN
2
+3V3
SW
3
LX3
VOUT
4
+5VA
GND
5
GND
U5
CP2500
VIN
1
+3V3
GND
2
GND
C+
3
CPP
C- 4
CPN
VOUT 5
-2V5
U6
LD1012
VIN
1
+3V3
GND
2
GND
EN
3
+3V3
NC
4
VOUT 5
+1V2
U17
RS2930
GND
1
GND
RST_N
2
NRST
VDD 3
+3V3
R4
100k
VSYS
PWR_GATE
R5
100k
+3V3
PWR_KILL_N
SW1
PWR
BTN_PWR
GND
R6
100k
+3V3
PWR_BTN_N
L1
2.2uH
LX1
LX2
L2
4.7uH
VSW
LX3
C6
1uF
CPP
CPN
R7
10.0k
+3V3
NRST
R8
100k
+3V3
PG_3V3
C7
22uF
VSW
GND
C8
22uF
+3V3
GND
C9
22uF
+3V3
GND
C10
10uF
+5VA
GND
C11
10uF
-2V5
GND
C12
1uF
+1V2
GND
C13
10uF
+1V2
GND
C14
100nF
NRST
GND
C15
10uF
VSW
GND
C29
1uF
VSYS
GND

--- page 3 of 6 ---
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
A
A
B
B
C
C
D
D
E
E
F
F
CASITAS SYNC WORKS LLC
Los Angeles, CA
TG-2 MAIN BOARD - MCU
DWG 510-0231  REV A  2026-04-30  DRAWN M. KAPLAN
SHEET 3 OF 6
NOTES
1. Debug is SWD only (J6). Unused pins left open.
2. VDDA tied to +3V3 through plane, no ferrite.
U8
STM32L476RGT6
VBAT
1
+3V3
PC13
2
PWR_BTN_N
PC14
3
OSC32_IN
PC15
4
OSC32_OUT
PH0
5
OSC_IN
PH1
6
OSC_OUT
NRST
7
NRST
PC0
8
VSW_SENSE
PC1
9
PC2
10
PC3
11
VSSA
12
GND
VDDA
13
+3V3
PA0
14
BLE_CTS
PA1
15
BLE_RTS
PA2
16
BLE_TXD
PA3
17
BLE_RXD
VSS
18
GND
VDD
19
+3V3
PA4
20
FPGA_SS_N
PA5
21
FPGA_SCK
PA6
22
FPGA_MISO
PA7
23
FPGA_MOSI
PC4
24
FPGA_CRESET_N
PC5
25
FPGA_CDONE
PB0
26
FRAME_TICK
PB1
27
BLE_RST_N
PB2
28
PB10
29
PB11
30
VSS
31
GND
VDD
32
+3V3
PB12 33
CHG_CE_N
PB13 34
CHG_STAT_N
PB14 35
LTC_DET
PB15 36
PC6 37
LTC_OE
PC7 38
PC8 39
TLS_PD_N
PC9 40
BTN_SEL
PA8 41
LED_R
PA9 42
VBUS_DET
PA10 43
LED_G
PA11 44
USB_DM
PA12 45
USB_DP
PA13 46
SWDIO
VSS 47
GND
VDDUSB
48
+3V3
PA14 49
SWCLK
PA15 50
PC10 51
PC11 52
PC12 53
PWR_KILL_N
PD2 54
OLED_RST_N
PB3 55
SWO
PB4 56
PB5 57
PB6 58
I2C1_SCL
PB7 59
I2C1_SDA
PH3-BOOT0 60
BOOT0
PB8 61
BTN_UP
PB9 62
BTN_DN
VSS 63
GND
VDD 64
+3V3
Y2
8.000MHz
1
1
OSC_IN
3
3
OSC_OUT
GND 2/4
GND
Y1
32.768k
OSC32_IN
OSC32_OUT
C16
12pF
OSC32_IN
GND
C17
12pF
OSC32_OUT
GND
C18
18pF
OSC_IN
GND
C19
18pF
OSC_OUT
GND
R9
10.0k
BOOT0
GND
R17
10.0k
+3V3
I2C1_SCL
R18
10.0k
+3V3
I2C1_SDA
R19
200k
VSW
VSW_SENSE
R20
100k
VSW_SENSE
GND
C20
100nF
+3V3
GND
C21
100nF
+3V3
GND
C22
100nF
+3V3
GND
C23
100nF
+3V3
GND
C24
100nF
+3V3
GND
C25
100nF
+3V3
GND
C26
10uF
+3V3
GND
C27
1uF
+3V3
GND
C28
10nF
VSW_SENSE
GND
TP1
BOOT0
TP2
+3V3

--- page 4 of 6 ---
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
A
A
B
B
C
C
D
D
E
E
F
F
CASITAS SYNC WORKS LLC
Los Angeles, CA
TG-2 MAIN BOARD - FPGA, TIMEBASE, I2C
DWG 510-0231  REV A  2026-04-30  DRAWN M. KAPLAN
SHEET 4 OF 6
NOTES
1. U9 configured by MCU over SPI (passive). No flash.
2. CLK27 to global input, PLL x5 = 135 MHz fabric clock.
U9
CV1K-Q100
IO_7
7
TLS_A
IO_8
8
TLS_B
IO_12
12
LTC_TX
IO_13
13
LTC_RX
GBIN_15
15
CLK27
IO_20
20
FRAME_TICK
IO_21
21
LTC_DET
CDONE
42
FPGA_CDONE
CRESET_N
43
FPGA_CRESET_N
SDO 45
FPGA_MISO
SDI 46
FPGA_MOSI
SCK 48
FPGA_SCK
SS_N 49
FPGA_SS_N
VCC 27/51/76
+1V2
VCCIO 6/30/38/57
+3V3
VCCPLL 35
+1V2_PLL
GND
5/9/31/55/70
GND
U10
27.000MHz
VC
1
TRIM_V
GND
2
GND
OUT 3
CLK27_S
VDD 4
+3V3_TCXO
U14
TDA12-60
VOUT
1
TRIM_V
GND
2
GND
VREF
3
+3V3_TCXO
SDA
4
I2C1_SDA
SCL
5
I2C1_SCL
A0 6
GND
U15
TS4810
SCL
1
I2C1_SCL
GND
2
GND
ALERT
3
VDD 4
+3V3
ADD0
5
GND
SDA 6
I2C1_SDA
U19
24xx02
SCL
1
I2C1_SCL
VSS
2
GND
SDA
3
I2C1_SDA
VCC 4
+3V3
WP 5
GND
R21
10.0k
+3V3
FPGA_CDONE
R22
10.0k
FPGA_CRESET_N
GND
R23
100Ω
+1V2
+1V2_PLL
R24
10.0k
+3V3
FPGA_SS_N
R25
33.2Ω
CLK27_S
CLK27
FB1
600R
+3V3
+3V3_TCXO
C33
100nF
+3V3
GND
C34
100nF
+3V3
GND
C35
100nF
+3V3
GND
C36
100nF
+3V3
GND
C37
100nF
+1V2
GND
C38
100nF
+1V2
GND
C39
100nF
+1V2
GND
C40
10uF
+1V2_PLL
GND
C41
10nF
+1V2_PLL
GND
C42
1uF
+3V3_TCXO
GND
C43
100nF
TRIM_V
GND
C47
100nF
+3V3
GND
C48
100nF
+3V3
GND

--- page 5 of 6 ---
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
A
A
B
B
C
C
D
D
E
E
F
F
CASITAS SYNC WORKS LLC
Los Angeles, CA
TG-2 MAIN BOARD - LTC I/O AND TRI-LEVEL SYNC
DWG 510-0231  REV A  2026-04-30  DRAWN M. KAPLAN
SHEET 5 OF 6
NOTES
1. J3 pin-out: 1 GND, 2 TC IN, 3 NC, 4 NC, 5 TC OUT.
2. TLS_A/TLS_B: 00 = bottom, 01 = blanking, 11 = top.
3. U12: IN high = closed.
LTC OUTPUT
LTC_TX
R30
6.49k
LTC_SH
R31
10.0k
C30
4.7nF
+
-
3
2
1
U11A
OA2350
+5VA
-2V5
8
4
LTC_BUF
C31
10uF
LTC_AC
R32
100k
U12
AS4501
NO
COM
IN
1
2
4
+5VA
-2V5
6
3
5
LTC_OE
R36
100k
LTC_SW
R33
221Ω
LTC_OUT
J3
LEMO EGG.0B.305.CLL
TC OUT
5
NC
4
NC
3
TC IN
2
GND
1
SHELL
SH
CHASSIS
LTC_IN
+
-
5
6
7
U11B
spare
U11B_OUT
LTC INPUT
LTC_IN
R34
10.0k
C32
2.2uF
LTC_IN_P
LTC_CMP
R37
100k
+3V3
R38
100k
+3V3
D4
BAV99
R39
10.0k
+
-
3
4
1
U20
CM331
LTC_CMP_P
R46
1.00M
LTC_RX
LTC_VMID
+3V3
5
2
R47
100k
+3V3
LTC_VMID
R48
100k
LTC_VMID
GND
C49
1uF
LTC_VMID
GND
TRI-LEVEL SYNC OUTPUT
TLS_A
R40
3.01k
TLS_B
R41
3.01k
TLS_SUM
R42
150Ω
+
-
3
4
1
U13
VA6100
+5VA
-2V5
TLS_PD_N
5
6
2
R43
1.00k
TLS_AMP
TLS_FB
R44
1.00k
C44
470uF
TLS_C
R45
75.0Ω
TLS_OUT
J4
BNC 75R
R49
100k
TLS_PD_N
GND
C50
100nF
+5VA
GND
C51
100nF
-2V5
GND
C52
100nF
+5VA
GND
C53
100nF
-2V5
GND
C54
100nF
+5VA
GND
C55
100nF
-2V5
GND
C56
100nF
+3V3
GND

--- page 6 of 6 ---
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
A
A
B
B
C
C
D
D
E
E
F
F
CASITAS SYNC WORKS LLC
Los Angeles, CA
TG-2 MAIN BOARD - UI, BLE, DEBUG, MECHANICAL
DWG 510-0231  REV A  2026-04-30  DRAWN M. KAPLAN
SHEET 6 OF 6
NOTES
1. OLED module SA0 tied low on J5 pin 6.
2. U18 antenna keep-out per module drawing.
J5
OLED FPC
GND
1
GND
VDD
2
+3V3
SCL
3
I2C1_SCL
SDA
4
I2C1_SDA
RES_N 5
OLED_RST_N
SA0 6
GND
VBAT 7
+3V3
GND
8
GND
D3
LED R/G
A_R
1
LED_RA
A_G
2
LED_GA
K
3
GND
U18
NB51-M
GND
1
GND
VDD
2
+3V3
RXD
5
BLE_TXD
TXD
6
BLE_RXD
CTS
7
BLE_RTS
RTS
8
BLE_CTS
RST_N
9
BLE_RST_N
GND 14
GND
J6
SWD TC2030
VCC
1
+3V3
SWDIO
2
SWDIO
NRST
3
NRST
SWCLK 4
SWCLK
GND
5
GND
SWO 6
SWO
H1
M2.5
1
1
CHASSIS
H2
M2.5
1
1
CHASSIS
H3
M2.5
1
1
CHASSIS
H4
M2.5
1
1
CHASSIS
R53
100k
OLED_RST_N
GND
SW2
UP
BTN_UP
GND
R54
10.0k
+3V3
BTN_UP
SW3
DN
BTN_DN
GND
R55
10.0k
+3V3
BTN_DN
SW4
SEL
BTN_SEL
GND
R56
10.0k
+3V3
BTN_SEL
R50
332Ω
LED_R
LED_RA
R51
332Ω
LED_G
LED_GA
R52
100k
BLE_RST_N
GND
C57
100nF
+3V3
GND
C58
1uF
+3V3
GND
C59
10uF
+3V3
GND
R57
0Ω
CHASSIS
GND
```

## tg2\_board.h

[Open the file](inputs/tg2_board.h) · H file, 6 KB

```
/* ---------------------------------------------------------------------------
 * tg2_board.h    TG-2 board support           Casitas Sync Works LLC
 * L. Delgado     last change 2026-07-10       fw 0.9.4 / fpga 0x0107
 *
 * Matches 510-0231 Rev A. Rev B pins to be taken from the HFS when released.
 * ------------------------------------------------------------------------- */
#ifndef TG2_BOARD_H
#define TG2_BOARD_H

/* ---- clocks ------------------------------------------------------------ */
#define HSE_HZ              8000000UL     /* Y2, USB + core PLL             */
#define SYSCLK_HZ           80000000UL
#define TCXO_HZ             27000000UL    /* U10                            */
#define FPGA_CLK_HZ         135000000UL   /* U9 PLL, TCXO x 5               */

/* ---- GPIO, STM32L476 LQFP64, Rev A ------------------------------------- */
#define PIN_PWR_BTN_N       PC13   /* in,  low = pressed, EXTI / WKUP2      */
#define PIN_VSW_SENSE       PC0    /* ADC1_IN1, VSW / 3                     */
#define PIN_BLE_CTS         PA0    /* USART2 AF7                            */
#define PIN_BLE_RTS         PA1    /* USART2 AF7                            */
#define PIN_BLE_TXD         PA2    /* USART2 AF7                            */
#define PIN_BLE_RXD         PA3    /* USART2 AF7                            */
#define PIN_FPGA_SS_N       PA4    /* out, idle high                        */
#define PIN_FPGA_SCK        PA5    /* SPI1 AF5, 20 MHz max                  */
#define PIN_FPGA_MISO       PA6    /* SPI1 AF5                              */
#define PIN_FPGA_MOSI       PA7    /* SPI1 AF5                              */
#define PIN_FPGA_CRESET_N   PC4    /* out, low = FPGA held in reset         */
#define PIN_FPGA_CDONE      PC5    /* in,  high = configured                */
#define PIN_FRAME_TICK      PB0    /* in,  1 pulse per TC frame, EXTI       */
#define PIN_BLE_RST_N       PB1    /* out, low = reset                      */
#define PIN_CHG_CE_N        PB12   /* out od, low or float = charge allowed */
#define PIN_CHG_STAT_N      PB13   /* in,  low = charging                   */
#define PIN_LTC_DET         PB14   /* in,  high = valid LTC on TC IN        */
#define PIN_LTC_OE          PC6    /* out, high = TC OUT connected          */
#define PIN_TLS_PD_N        PC8    /* out, high = sync amp on               */
#define PIN_BTN_SEL         PC9    /* in,  low = pressed                    */
#define PIN_LED_R           PA8    /* TIM1_CH1 pwm                          */
#define PIN_VBUS_DET        PA9    /* in,  high = USB 5 V present           */
#define PIN_LED_G           PA10   /* TIM1_CH3 pwm                          */
#define PIN_USB_DM          PA11
#define PIN_USB_DP          PA12
#define PIN_SWDIO           PA13
#define PIN_SWCLK           PA14
#define PIN_PWR_KILL_N      PC12   /* out od, low >= 1 ms = power off       */
#define PIN_OLED_RST_N      PD2    /* out, low = reset                      */
#define PIN_SWO             PB3
#define PIN_I2C1_SCL        PB6    /* AF4 */
#define PIN_I2C1_SDA        PB7    /* AF4 */
#define PIN_BTN_UP          PB8    /* in,  low = pressed                    */
#define PIN_BTN_DN          PB9    /* in,  low = pressed                    */

/* ---- I2C1, 7-bit addresses --------------------------------------------- */
#define I2C1_HZ             400000UL
#define ADDR_FUEL_GAUGE     0x36   /* U2                                    */
#define ADDR_OLED           0x3C   /* J5 module                             */
#define ADDR_TEMP           0x48   /* U15                                   */
#define ADDR_EEPROM         0x50   /* U19 serial no., cal date, trim copy   */
#define ADDR_TRIM_DAC       0x60   /* U14                                   */

/* ---- battery ----------------------------------------------------------- */
#define VBAT_WARN_MV        3450   /* amber blink                           */
#define VBAT_OFF_MV         3200   /* mute both outputs, then KILL_N        */

/* ---- FPGA register file, SPI1 mode 0, 8-bit address, 24-bit data, MSB first
 *      write = addr | 0x80                                                  */
#define FR_ID               0x00   /* r   0x0107                            */
#define FR_CTRL             0x01   /* b0 tc_run  b1 tls_run  b2 df  b3 jam  */
#define FR_TB_DIV           0x02   /* LTC frame period, 135 MHz ticks       */
#define FR_TLS_LINE         0x03   /* TLS line period, 135 MHz ticks        */
#define FR_TLS_SYNC         0x04   /* TLS half-sync width, 135 MHz ticks    */
#define FR_TC_BCD           0x05   /* hh mm ss in, frames in next word      */
#define FR_TC_FF            0x06
#define FR_STATUS           0x07   /* b0 pll_lock b1 ltc_det b2 jam_ok      */

/* The LTC frame counter and the TLS line counter are separate. Both run off
 * the 135 MHz clock and are zeroed together on a rate change or a jam.
 * TLS is always 1125 lines per frame. The LTC encoder spreads the 160
 * half-bits over TB_DIV ticks, so TB_DIV need not divide by 160.            */

struct tg2_rate { const char *name; double fps; uint32_t tb_div; uint32_t tls_line; uint8_t df; };

static const struct tg2_rate TG2_RATES[] = {
    /* name       fps      tb_div = FPGA_CLK_HZ / fps    tls_line   df */
    { "23.98",   23.976,   5630631UL,                    5005UL,    0 },
    { "24",      24.000,   5625000UL,                    5000UL,    0 },
    { "25",      25.000,   5400000UL,                    4800UL,    0 },
    { "29.97",   29.970,   4504505UL,                    4004UL,    0 },
    { "29.97DF", 29.970,   4504505UL,                    4004UL,    1 },
    { "30",      30.000,   4500000UL,                    4000UL,    0 },
};
#define TLS_SYNC_TICKS      80         /* 592.6 ns, each half                */

#endif
```
