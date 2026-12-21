# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-09-04\_Washington\_factory\_test\_LK5-MB.eml

[Open the file](inputs/2026-09-04_Washington_factory_test_LK5-MB.eml) · email, 3 KB

```
From: Brian Washington <brian.washington@ashgrovelorrimer.com>
To: Terminal Hardware Engineering <terminal-hw@ashgrovelorrimer.com>
Cc: Maria Hollis <maria.hollis@ashgrovelorrimer.com>, Ravi Bryant <ravi.bryant@ashgrovelorrimer.com>
Date: Fri, 04 Sep 2026 14:12:37 -0400
Subject: LK5-MB factory test and programming - for HFS-0512 section 10

Here is what Talbrook and I need section 10 to cover, and the facts for it.

PART NUMBERS
510-0512-01  LK5-MB, US (LAYOUT_SEL open)
510-0512-02  LK5-MB, UK (LAYOUT_SEL strapped low, R88 fitted, key switch K45 position fitted)
Everything else is common to both.

STATION ORDER
S1  In-circuit test, unpowered then powered. Rails at the test points.
S2  Program. Bootloader and application over SWD (TP6, TP7, TP8). Then the board is
    reset and the identity EEPROM is written and the secure element is provisioned
    over the test UART (TP9, TP10). The secure element config zone is locked here. It is
    one time only, so a board that fails after this point cannot be re-provisioned.
S3  Functional test, complete board in fixture, up to 95 s per board. Talbrook will exercise
    whatever the HFS says the board does, so please make it clear which functions have to
    be exercised on every board. The fixture can emulate all three source current levels on CC,
    meter VBUS current from 10 uA to 3 A, load both downstream ports, close any key
    position and loop back the headset jack.
S4  Final assembly: fingerprint challenge, key check, label check, then lock the debug
    port (RDP level 2). Nothing is programd after S4.

Fixture limits come straight from the HFS. I need min/max at each rail test point, and
maximum VBUS current in suspend and before configuration with nothing plugged into the
downstream ports.

IDENTITY EEPROM (U8), written at S2
0x00-0x0F  Board part number, ASCII, space padded
0x10-0x1B  Board serial number, 12 characters ASCII
0x1C       Board revision (same value as BRD_REV straps)
0x1D       Layout: 0x01 US, 0x02 UK
0x1E-0x1F  Reserved, 0xFF
0x20-0x27  Date of manufacture, ASCII YYYYMMDD
0x28-0x7D  Reserved, 0xFF
0x7E-0x7F  CRC-16/CCITT-FALSE over 0x00-0x7D, high byte first
0x80-0xF9  Reserved, factory write-protected by the part
0xFA-0xFF  EUI-48, factory written by the part, read only

SERIAL NUMBER
K5 + year (2 digits) + week (2 digits) + six-digit running number, 12 characters.
First DVT board will be K52643000001. Same number goes on the 2D label on the underside
of the board, at the location on Hector's outline drawing.

BUILDS
DVT   60 units, start 19 Oct 2026 (40 US, 20 UK). Ten of the US units are the
      engineering units with J7 fitted. Those ten skip the lock at S4.
PVT   400 units, January 2027
Ship  April 2027

Brian

Brian Washington
Manufacturing Test Engineer, Terminal Hardware Engineering
Ashgrove Lorrimer Financial Data, Inc.
```

## DD-0512\_r4\_LK5-MB\_Design\_Data.xlsx

[Open the file](inputs/DD-0512_r4_LK5-MB_Design_Data.xlsx) · Excel workbook, 25 KB

**Sheet: Release**

| LK5-MB Design Data   DD-0512 r4   DVT |   |   |   |
|---|---|---|---|
| Board: 4-layer FR-4, 440.0 x 168.0 x 1.6 mm, ENIG. All key switches, controller and connectors are on this one board. |   |   |   |
| DNP = on the layout, not fitted. NC = no connection. |   |   |   |
| Rev | Date | By | Change |
| r1 | 2026-01-16 | R. Bryant | EVT1 issue |
| r2 | 2026-05-08 | R. Bryant | EVT2. Load switch U9 added, 3V3\_SW rail created for fingerprint module and indicators. BRD\_REV 010 |
| r3 | 2026-08-24 | R. Bryant | DVT draft. TVS D14, J2 pin 10 to bezel ground, L5/L6 footprints |
| r4 | 2026-09-03 | R. Bryant | DVT release. FP\_IRQ to PA8, LED\_CAPS to PB0. U12 set to not fitted. BRD\_REV 011 |

**Sheet: Components**

| Principal components |   |   |   |   |   |
|---|---|---|---|---|---|
| Ref | Function | Part | Package | Supply | DVT status |
| U1 | Controller. Key scan, HID, source detection, power control. 8 MHz crystal Y1. Runs at 168 MHz active. User settings kept in an internal flash sector | STM32F429VIT6 | LQFP100 | 3V3 | Fitted |
| U2 | USB 2.0 hub, 4-port, individual port power and overcurrent. 24 MHz crystal Y2 | USB2514B | QFN36 | 3V3 | Fitted |
| U3 | USB audio codec, full-speed, stereo out / mono mic in. 6 MHz crystal Y3 | PCM2912A | TQFP32 | 5V\_SYS | Fitted |
| U4 | Input eFuse with current monitor, auto-retry, soft start. Limit 1.65 A +/-8%. UVLO 4.25 V rising / 3.95 V falling. OVP 5.9 V | TPS25940A | WQFN20 | VBUS\_IN | Fitted |
| U5 | 3.3 V buck converter, 2 A, 1.5 MHz, power good | TLV62569P | SOT563 | 5V\_SYS | Fitted |
| U6 | Dual downstream port switch, active-high enables. Limit per port 0.56 A min / 0.65 A nom / 0.74 A max. Fault outputs open drain | TPS2561A | VSON10 | 5V\_SYS | Fitted |
| U7 | Secure element, device identity (ECC P-256) | ATECC608B | UDFN8 | 3V3 | Fitted |
| U8 | Identity EEPROM, 2 Kbit with EUI-48 | 24AA02E48 | SOT23-5 | 3V3 | Fitted |
| U9 | Load switch for 3V3\_SW | TPS22918 | SOT23-6 | 3V3 | Fitted |
| U10 | Mono class-D speaker amplifier, gain set for 0.5 W into 8 ohm | TPA2005D1 | MSOP8 | 5V\_SYS | Fitted |
| U11 | Analog switch in microphone path. Open when MIC\_MUTE high | TS5A3167 | SOT23-5 | 3V3 | Fitted |
| U12 | Ambient light sensor | VEML7700 | OPLGA4 | 3V3 | DNP |
| U13 | Backlight LED driver, constant current, PWM input, fault output | 510-LEDDRV-07 (house part) | QFN16 | 5V\_SYS | Fitted |
| U14 | Dual AND gate. Port enable = hub PRTPWR3/4 AND DN\_PWR\_EN | SN74LVC2G08 | VSSOP8 | 3V3 | Fitted |
| MOD1 | Fingerprint module, capacitive, match in module, up to 10 templates. Connects at J2 | Veridian Touch VT-210 | FPC module | 3V3\_SW | Fitted |
| D1-D6 | ESD arrays on USB data pairs, CC1, CC2 | TPD4E05U06 | USON10 | – | Fitted |
| D14 | TVS array at J2 | TPD4E05U06 | USON10 | – | Fitted |
| L5, L6 | Common-mode chokes, J3 and J4 data pairs, 90 ohm at 100 MHz | DLW21SN900 | 0805 | – | Fitted |
| C1 | Bulk capacitor at VBUS\_IN ahead of U4, 4.7 uF | – | 0805 | VBUS\_IN | Fitted |
| C61, C62 | Downstream port bulk capacitors, 120 uF each, after U6 | – | case D | VBUS\_DN1/2 | Fitted |
| R5, R6 | CC1 and CC2 pull-down Rd, 5.1 kohm 1% | – | 0402 | – | Fitted |
| R88 | LAYOUT\_SEL strap to GND | – | 0402 | – | UK only |
| D201-D317 | One diode per key position, anode to column, cathode to row | 1N4148WT | SOD523 | – | Fitted |

**Sheet: Rails**

| Power rails |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Min and max are steady-state limits at the test point, over the VBUS operating range and full load. |   |   |   |   |   |   |   |
| Rail | Source | Nominal V | Min V | Max V | Capability | On when | Feeds |
| VBUS\_IN | J1 | 5.0 | 4.50 | 5.25 | – | Host | U4. Not damaged at 5.50 V |
| 5V\_SYS | U4 | 5.0 | 4.40 | 5.25 | 1.52 A | On above UVLO, soft start 5 ms typ | U3, U5, U6, U10, U13 |
| 3V3 | U5 | 3.30 | 3.20 | 3.40 | 2.0 A | On with 5V\_SYS | U1, U2, U7, U8, U9, U11, U14 |
| 3V3\_SW | U9 | 3.30 | 3.17 | 3.40 | 0.5 A | SW3V3\_EN high | MOD1, all indicator LEDs incl. LED\_MIC |
| VBUS\_DN1 | U6 ch 1 | 5.0 | 4.40 | 5.25 | 0.5 A rated | PRTPWR3 AND DN\_PWR\_EN | J3. Min applies with VBUS\_IN at 4.75 V or more |
| VBUS\_DN2 | U6 ch 2 | 5.0 | 4.40 | 5.25 | 0.5 A rated | PRTPWR4 AND DN\_PWR\_EN | J4. Min applies with VBUS\_IN at 4.75 V or more |

**Sheet: U1\_Pins**

| U1 pin assignment, DVT |   |   |   |   |   |
|---|---|---|---|---|---|
| PU/PD = resistor to 3V3 / GND unless noted. The external bias sets the level while U1 is in reset. |   |   |   |   |   |
| Pin | Port | Net | Function | External bias | Notes |
| 1 | PE2 | KB\_COL2 | Out | – | Key matrix column, driven high one at a time |
| 2 | PE3 | KB\_COL3 | Out | – | Key matrix column, driven high one at a time |
| 3 | PE4 | KB\_COL4 | Out | – | Key matrix column, driven high one at a time |
| 4 | PE5 | KB\_COL5 | Out | – | Key matrix column, driven high one at a time |
| 5 | PE6 | KB\_COL6 | Out | – | Key matrix column, driven high one at a time |
| 6 | VBAT | 3V3 | Power | – |   |
| 7 | PC13 | BRD\_REV0 | In | Strap | BRD\_REV = 011 on DVT |
| 8 | PC14 | BRD\_REV1 | In | Strap |   |
| 9 | PC15 | BRD\_REV2 | In | Strap |   |
| 10 | VSS | GND | Power | – |   |
| 11 | VDD | 3V3 | Power | – | 100 nF each |
| 12 | PH0 | HSE\_IN | Osc | – | 8 MHz crystal Y1 |
| 13 | PH1 | HSE\_OUT | Osc | – |   |
| 14 | NRST | NRST | In | PU 10k | From U5 power good through 10 ms RC. J7-10, TP8 |
| 15 | PC0 | CC1\_SNS | ADC IN10 | – | J1 A5, 1k series |
| 16 | PC1 | CC2\_SNS | ADC IN11 | – | J1 B5, 1k series |
| 17 | PC2 | VBUS\_SNS | ADC IN12 | Divider 2:1 | VBUS\_IN |
| 18 | PC3 | IIN\_MON | ADC IN13 | – | U4 current monitor, 1.00 V per A |
| 19 | VDD | 3V3 | Power | – | 100 nF each |
| 20 | VSSA | GND | Power | – |   |
| 21 | VREF+ | 3V3A | Power | – |   |
| 22 | VDDA | 3V3A | Power | – | 3V3 through ferrite FB2 |
| 23 | PA0 | LAYOUT\_SEL | In | PU 100k | High = US, low = UK (R88) |
| 24 | PA1 | ALS\_INT# | In | PU 100k | U12 not fitted |
| 25 | PA2 | NC | – | – |   |
| 26 | PA3 | NC | – | – |   |
| 27 | VSS | GND | Power | – |   |
| 28 | VDD | 3V3 | Power | – | 100 nF each |
| 29 | PA4 | FP\_CS# | Out | PU 100k to 3V3\_SW | J2-6 |
| 30 | PA5 | FP\_SCK | SPI1 SCK | – | J2-3. 8 MHz, mode 0 |
| 31 | PA6 | FP\_MISO | SPI1 MISO | – | J2-4 |
| 32 | PA7 | FP\_MOSI | SPI1 MOSI | – | J2-5 |
| 33 | PC4 | SW3V3\_EN | Out | PD 100k | High turns 3V3\_SW on |
| 34 | PC5 | LED\_NUM | Out | – | High = lit |
| 35 | PB0 | LED\_CAPS | Out | – | High = lit. Was PA8 |
| 36 | PB1 | FP\_RST# | Out | PD 100k | J2-8 |
| 37 | PB2 | BOOT1 | In | PD 10k |   |
| 38 | PE7 | KB\_COL7 | Out | – | Key matrix column, driven high one at a time |
| 39 | PE8 | KB\_COL8 | Out | – | Key matrix column, driven high one at a time |
| 40 | PE9 | KB\_COL9 | Out | – | Key matrix column, driven high one at a time |
| 41 | PE10 | KB\_COL10 | Out | – | Key matrix column, driven high one at a time |
| 42 | PE11 | KB\_COL11 | Out | – | Key matrix column, driven high one at a time |
| 43 | PE12 | KB\_COL12 | Out | – | Key matrix column, driven high one at a time |
| 44 | PE13 | KB\_COL13 | Out | – | Key matrix column, driven high one at a time |
| 45 | PE14 | KB\_COL14 | Out | – | Key matrix column, driven high one at a time |
| 46 | PE15 | KB\_COL15 | Out | – | Key matrix column, driven high one at a time |
| 47 | PB10 | DBG\_TXD | USART3 TX | – | TP9. 115200 8N1 |
| 48 | PB11 | DBG\_RXD | USART3 RX | PU 100k | TP10 |
| 49 | VCAP\_1 | VCAP\_1 | Power | – | 2.2 uF |
| 50 | VDD | 3V3 | Power | – | 100 nF each |
| 51 | PB12 | SPK\_SD# | Out | PD 100k | Low = amplifier U10 off |
| 52 | PB13 | HP\_DET# | In, interrupt | PU 100k | J5 switch. Low = plug in |
| 53 | PB14 | MIC\_MUTE | Out | PU 10k | High = muted. Opens U11 and lights LED\_MIC (red, supplied from 3V3\_SW) |
| 54 | PB15 | AUD\_SSPND# | In | – | U3 suspend flag |
| 55 | PD8 | HUB\_RST# | Out | PD 100k | Low = hub in reset |
| 56 | PD9 | SPARE | In | PD int. | TP18 |
| 57 | PD10 | HUB\_SUSP | In, interrupt | – | High = hub suspended |

… (43 more rows in the original file)

**Sheet: Connectors**

| Connector pinouts |   |   |   |   |
|---|---|---|---|---|
| Ref | Description | Contact | Net | Notes |
| J1 | USB Type-C receptacle, 16-contact, upstream | A1, A12, B1, B12 | GND |   |
| J1 | USB Type-C receptacle, 16-contact, upstream | A4, A9, B4, B9 | VBUS\_IN |   |
| J1 | USB Type-C receptacle, 16-contact, upstream | A5 | CC1 | Rd R5, ESD D2 |
| J1 | USB Type-C receptacle, 16-contact, upstream | B5 | CC2 | Rd R6, ESD D2 |
| J1 | USB Type-C receptacle, 16-contact, upstream | A6, B6 | USB\_UP\_DP | To hub upstream |
| J1 | USB Type-C receptacle, 16-contact, upstream | A7, B7 | USB\_UP\_DM | To hub upstream |
| J1 | USB Type-C receptacle, 16-contact, upstream | A8, B8 | NC | SBU |
| J1 | USB Type-C receptacle, 16-contact, upstream | Shell | CHASSIS |   |
| J2 | FPC 12-way 0.5 mm, fingerprint module | 1 | 3V3\_SW |   |
| J2 | FPC 12-way 0.5 mm, fingerprint module | 2 | GND |   |
| J2 | FPC 12-way 0.5 mm, fingerprint module | 3 | FP\_SCK |   |
| J2 | FPC 12-way 0.5 mm, fingerprint module | 4 | FP\_MISO |   |
| J2 | FPC 12-way 0.5 mm, fingerprint module | 5 | FP\_MOSI |   |
| J2 | FPC 12-way 0.5 mm, fingerprint module | 6 | FP\_CS# |   |
| J2 | FPC 12-way 0.5 mm, fingerprint module | 7 | FP\_IRQ |   |
| J2 | FPC 12-way 0.5 mm, fingerprint module | 8 | FP\_RST# |   |
| J2 | FPC 12-way 0.5 mm, fingerprint module | 9 | GND |   |
| J2 | FPC 12-way 0.5 mm, fingerprint module | 10 | CHASSIS | Module bezel, from DVT |
| J2 | FPC 12-way 0.5 mm, fingerprint module | 11 | NC |   |
| J2 | FPC 12-way 0.5 mm, fingerprint module | 12 | GND |   |
| J3 | USB 2.0 Type-A receptacle, downstream, rear left | 1 | VBUS\_DN1 |   |
| J3 | USB 2.0 Type-A receptacle, downstream, rear left | 2 | USB\_DN1\_DM | Hub port 3, through L5 |
| J3 | USB 2.0 Type-A receptacle, downstream, rear left | 3 | USB\_DN1\_DP | Hub port 3, through L5 |
| J3 | USB 2.0 Type-A receptacle, downstream, rear left | 4 | GND |   |
| J3 | USB 2.0 Type-A receptacle, downstream, rear left | Shell | CHASSIS |   |
| J4 | USB 2.0 Type-A receptacle, downstream, rear right | 1 | VBUS\_DN2 |   |
| J4 | USB 2.0 Type-A receptacle, downstream, rear right | 2 | USB\_DN2\_DM | Hub port 4, through L6 |
| J4 | USB 2.0 Type-A receptacle, downstream, rear right | 3 | USB\_DN2\_DP | Hub port 4, through L6 |
| J4 | USB 2.0 Type-A receptacle, downstream, rear right | 4 | GND |   |
| J4 | USB 2.0 Type-A receptacle, downstream, rear right | Shell | CHASSIS |   |
| J5 | 3.5 mm TRRS jack with switch, CTIA | Tip | HP\_L |   |
| J5 | 3.5 mm TRRS jack with switch, CTIA | Ring 1 | HP\_R |   |
| J5 | 3.5 mm TRRS jack with switch, CTIA | Ring 2 | GND\_AUD |   |
| J5 | 3.5 mm TRRS jack with switch, CTIA | Sleeve | MIC\_IN | 2.2 kohm bias, then U11 |
| J5 | 3.5 mm TRRS jack with switch, CTIA | Switch | HP\_DET# | Low with plug in |
| J6 | 2-way 1.25 mm, speaker 8 ohm 1 W | 1 | SPK\_P |   |
| J6 | 2-way 1.25 mm, speaker 8 ohm 1 W | 2 | SPK\_N |   |
| J7 | 10-way 1.27 mm SWD header. Fitted on ten DVT engineering units only | 1 | 3V3 | Reference |
| J7 | 10-way 1.27 mm SWD header. Fitted on ten DVT engineering units only | 2 | SWDIO |   |
| J7 | 10-way 1.27 mm SWD header. Fitted on ten DVT engineering units only | 3 | GND |   |
| J7 | 10-way 1.27 mm SWD header. Fitted on ten DVT engineering units only | 4 | SWCLK |   |
| J7 | 10-way 1.27 mm SWD header. Fitted on ten DVT engineering units only | 5 | GND |   |
| J7 | 10-way 1.27 mm SWD header. Fitted on ten DVT engineering units only | 6 | SWO |   |
| J7 | 10-way 1.27 mm SWD header. Fitted on ten DVT engineering units only | 7 | NC | Key |
| J7 | 10-way 1.27 mm SWD header. Fitted on ten DVT engineering units only | 8 | NC |   |
| J7 | 10-way 1.27 mm SWD header. Fitted on ten DVT engineering units only | 9 | GND |   |
| J7 | 10-way 1.27 mm SWD header. Fitted on ten DVT engineering units only | 10 | NRST |   |

**Sheet: I2C**

| I2C1 device addresses (7-bit), 100 kHz |   |   |   |
|---|---|---|---|
| Address | Ref | Device | Notes |
| 0x2C | U2 | USB2514B configuration port | Only before USB\_ATTACH is written |
| 0x50-0x57 | U8 | 24AA02E48 | Part ignores address bits A2-A0 and answers on all eight |
| 0x60 | U7 | ATECC608B | Needs wake pulse |
| 0x10 | U12 | VEML7700 | Not fitted |

**Sheet: Hub\_Config**

| U2 configuration images, loaded by U1 over I2C1 after HUB\_RST# goes high |   |   |   |   |
|---|---|---|---|---|
| Register | Name | Bus-powered image (Default) | Self-powered image (1.5 A, 3.0 A) | Meaning |
| 0x00 | VIDL | 0x7C | 0x7C | Vendor ID 0x3A7C, low byte |
| 0x01 | VIDM | 0x3A | 0x3A | Vendor ID, high byte |
| 0x02 | PIDL | 0x05 | 0x05 | Product ID 0x5105 (hub) |
| 0x03 | PIDM | 0x51 | 0x51 |   |
| 0x04 | DIDL | 0x11 | 0x11 | Device release 3.11 (BCD), DVT |
| 0x05 | DIDM | 0x03 | 0x03 |   |
| 0x06 | CFG1 | 0x1B | 0x9B | Bit 7 self-powered. Multi-TT on, individual overcurrent sensing and port power |
| 0x07 | CFG2 | 0x28 | 0x28 | Compound device. Overcurrent filter 8 ms |
| 0x08 | CFG3 | 0x00 | 0x00 | No port remap, no strings |
| 0x09 | NRD | 0x06 | 0x06 | Ports 1 and 2 non-removable |
| 0x0A | PDS | 0x00 | 0x00 | No ports disabled, self-powered |
| 0x0B | PDB | 0x00 | 0x00 | No ports disabled, bus-powered |
| 0x0C | MAXPS | 0x01 | 0x01 | 2 mA units |
| 0x0D | MAXPB | 0xFA | 0xFA | 500 mA (2 mA units) |
| 0x0E | HCMCS | 0x01 | 0x01 | 2 mA units |
| 0x0F | HCMCB | 0x96 | 0x96 | 300 mA (2 mA units), hub plus ports 1 and 2 |
| 0x10 | PWRT | 0x32 | 0x32 | Power on to power good 100 ms |
| 0xFF | STCMD | 0x01 | 0x01 | USB\_ATTACH. Written last |
| USB topology and HID |   |   |   |   |
| Hub port | Device | Speed | USB ID | Functions |
| 1 | U1 controller | Full | 3A7C:5101 | Configuration 1. IF0 HID boot keyboard, 8-byte report. IF1 HID: report 1 N-key bitmap, report 2 consumer control, report 3 vendor keys, report 4 vendor control (backlight, sign-on, identity, self-test). IF2 vendor firmware update. Interrupt IN interval 1 ms |
| 2 | U3 audio codec | Full | 3A7C:5102 | USB Audio Class 1.0 playback and capture, HID off |
| 3 | J3 | High / Full / Low | – | User device |
| 4 | J4 | High / Full / Low | – | User device |

**Sheet: Key\_Matrix**

| Key matrix, 16 columns x 8 rows |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Positions not listed have no switch. UK legends differ where shown on MD-0512-07; usages are by position. |   |   |   |   |   |   |
| Switch | Legend (US) | Row | Column | HID usage page | HID usage | Fitted |
| SW1 | EQUITY | KB\_ROW0 | KB\_COL0 | 0xFF5A Vendor | 0x01 | Both |
| SW2 | RATES | KB\_ROW0 | KB\_COL1 | 0xFF5A Vendor | 0x02 | Both |
| SW3 | CREDIT | KB\_ROW0 | KB\_COL2 | 0xFF5A Vendor | 0x03 | Both |
| SW4 | FX | KB\_ROW0 | KB\_COL3 | 0xFF5A Vendor | 0x04 | Both |
| SW5 | COMDTY | KB\_ROW0 | KB\_COL4 | 0xFF5A Vendor | 0x05 | Both |
| SW6 | NEWS | KB\_ROW0 | KB\_COL5 | 0xFF5A Vendor | 0x06 | Both |
| SW7 | MSG | KB\_ROW0 | KB\_COL6 | 0xFF5A Vendor | 0x07 | Both |
| SW8 | HELP | KB\_ROW0 | KB\_COL7 | 0xFF5A Vendor | 0x08 | Both |
| SW9 | MENU | KB\_ROW0 | KB\_COL8 | 0xFF5A Vendor | 0x09 | Both |
| SW10 | VOL - | KB\_ROW0 | KB\_COL9 | 0x0C Consumer | 0xEA | Both |
| SW11 | VOL + | KB\_ROW0 | KB\_COL10 | 0x0C Consumer | 0xE9 | Both |
| SW12 | MIC MUTE | KB\_ROW0 | KB\_COL11 | 0xFF5A Vendor | 0x0A | Both |
| SW13 | Print Screen | KB\_ROW0 | KB\_COL12 | 0x07 Keyboard | 0x46 | Both |
| SW14 | Scroll Lock | KB\_ROW0 | KB\_COL13 | 0x07 Keyboard | 0x47 | Both |
| SW15 | Pause | KB\_ROW0 | KB\_COL14 | 0x07 Keyboard | 0x48 | Both |
| SW16 | Esc | KB\_ROW1 | KB\_COL0 | 0x07 Keyboard | 0x29 | Both |
| SW17 | F1 | KB\_ROW1 | KB\_COL1 | 0x07 Keyboard | 0x3A | Both |
| SW18 | F2 | KB\_ROW1 | KB\_COL2 | 0x07 Keyboard | 0x3B | Both |
| SW19 | F3 | KB\_ROW1 | KB\_COL3 | 0x07 Keyboard | 0x3C | Both |
| SW20 | F4 | KB\_ROW1 | KB\_COL4 | 0x07 Keyboard | 0x3D | Both |
| SW21 | F5 | KB\_ROW1 | KB\_COL5 | 0x07 Keyboard | 0x3E | Both |
| SW22 | F6 | KB\_ROW1 | KB\_COL6 | 0x07 Keyboard | 0x3F | Both |
| SW23 | F7 | KB\_ROW1 | KB\_COL7 | 0x07 Keyboard | 0x40 | Both |
| SW24 | F8 | KB\_ROW1 | KB\_COL8 | 0x07 Keyboard | 0x41 | Both |
| SW25 | F9 | KB\_ROW1 | KB\_COL9 | 0x07 Keyboard | 0x42 | Both |
| SW26 | F10 | KB\_ROW1 | KB\_COL10 | 0x07 Keyboard | 0x43 | Both |
| SW27 | F11 | KB\_ROW1 | KB\_COL11 | 0x07 Keyboard | 0x44 | Both |
| SW28 | F12 | KB\_ROW1 | KB\_COL12 | 0x07 Keyboard | 0x45 | Both |
| SW29 | Insert | KB\_ROW1 | KB\_COL13 | 0x07 Keyboard | 0x49 | Both |
| SW30 | Home | KB\_ROW1 | KB\_COL14 | 0x07 Keyboard | 0x4A | Both |
| SW31 | Page Up | KB\_ROW1 | KB\_COL15 | 0x07 Keyboard | 0x4B | Both |
| SW32 | \` \~ | KB\_ROW2 | KB\_COL0 | 0x07 Keyboard | 0x35 | Both |
| SW33 | 1 | KB\_ROW2 | KB\_COL1 | 0x07 Keyboard | 0x1E | Both |
| SW34 | 2 | KB\_ROW2 | KB\_COL2 | 0x07 Keyboard | 0x1F | Both |
| SW35 | 3 | KB\_ROW2 | KB\_COL3 | 0x07 Keyboard | 0x20 | Both |
| SW36 | 4 | KB\_ROW2 | KB\_COL4 | 0x07 Keyboard | 0x21 | Both |
| SW37 | 5 | KB\_ROW2 | KB\_COL5 | 0x07 Keyboard | 0x22 | Both |
| SW38 | 6 | KB\_ROW2 | KB\_COL6 | 0x07 Keyboard | 0x23 | Both |
| SW39 | 7 | KB\_ROW2 | KB\_COL7 | 0x07 Keyboard | 0x24 | Both |
| SW40 | 8 | KB\_ROW2 | KB\_COL8 | 0x07 Keyboard | 0x25 | Both |
| SW41 | 9 | KB\_ROW2 | KB\_COL9 | 0x07 Keyboard | 0x26 | Both |
| SW42 | 0 | KB\_ROW2 | KB\_COL10 | 0x07 Keyboard | 0x27 | Both |
| SW43 | - | KB\_ROW2 | KB\_COL11 | 0x07 Keyboard | 0x2D | Both |
| SW44 | = | KB\_ROW2 | KB\_COL12 | 0x07 Keyboard | 0x2E | Both |
| SW45 | Backspace | KB\_ROW2 | KB\_COL13 | 0x07 Keyboard | 0x2A | Both |
| SW46 | Delete | KB\_ROW2 | KB\_COL14 | 0x07 Keyboard | 0x4C | Both |
| SW47 | End | KB\_ROW2 | KB\_COL15 | 0x07 Keyboard | 0x4D | Both |
| SW48 | Tab | KB\_ROW3 | KB\_COL0 | 0x07 Keyboard | 0x2B | Both |
| SW49 | Q | KB\_ROW3 | KB\_COL1 | 0x07 Keyboard | 0x14 | Both |
| SW50 | W | KB\_ROW3 | KB\_COL2 | 0x07 Keyboard | 0x1A | Both |
| SW51 | E | KB\_ROW3 | KB\_COL3 | 0x07 Keyboard | 0x08 | Both |
| SW52 | R | KB\_ROW3 | KB\_COL4 | 0x07 Keyboard | 0x15 | Both |
| SW53 | T | KB\_ROW3 | KB\_COL5 | 0x07 Keyboard | 0x17 | Both |
| SW54 | Y | KB\_ROW3 | KB\_COL6 | 0x07 Keyboard | 0x1C | Both |
| SW55 | U | KB\_ROW3 | KB\_COL7 | 0x07 Keyboard | 0x18 | Both |
| SW56 | I | KB\_ROW3 | KB\_COL8 | 0x07 Keyboard | 0x0C | Both |
| SW57 | O | KB\_ROW3 | KB\_COL9 | 0x07 Keyboard | 0x12 | Both |

… (60 more rows in the original file)

**Sheet: Test\_Points**

| Test points, bottom side, 1.0 mm pads |   |   |
|---|---|---|
| Ref | Net | Used at station |
| TP1 | VBUS\_IN | S1, S3 |
| TP2 | 5V\_SYS | S1, S3 |
| TP3 | 3V3 | S1, S3 |
| TP4 | 3V3\_SW | S1, S3 |
| TP5 | GND | all (four places) |
| TP6 | SWDIO | S2, S4 |
| TP7 | SWCLK | S2, S4 |
| TP8 | NRST | S2 |
| TP9 | DBG\_TXD | S2, S3 |
| TP10 | DBG\_RXD | S2, S3 |
| TP11 | I2C1\_SCL | S1 |
| TP12 | I2C1\_SDA | S1 |
| TP13 | BL\_PWM | S3 |
| TP14 | HUB\_RST# | S1 |
| TP15 | MIC\_MUTE | S3 |
| TP16 | VBUS\_DN1 | S1, S3 |
| TP17 | VBUS\_DN2 | S1, S3 |
| TP18 | SPARE (PD9) | – |

## DR-0512-03\_DVT\_Entry\_Review\_Minutes.docx

[Open the file](inputs/DR-0512-03_DVT_Entry_Review_Minutes.docx) · Word document, 41 KB

**LK5-MB DVT Entry Design Review**

Minutes and decisions DR-0512-03 Review held 3 September 2026, 10:00–12:30, 14th floor lab, New York Minutes issued 4 September 2026

| **Present**            | **Role**                                |
|------------------------|-----------------------------------------|
| Regina Grant (chair)   | Director, Terminal Hardware Engineering |
| Maria Hollis (minutes) | Program Manager, LK5                    |
| Ravi Bryant            | Lead Electrical Engineer                |
| Emma Stone             | Firmware Lead                           |
| Hector Perkins         | Mechanical Lead                         |
| Brian Washington       | Manufacturing Test Engineer             |
| Randy Ortiz            | Compliance Engineer                     |
| Julia Meyer            | Product Manager                         |

Apologies: Gloria Hussain (Document Control).

#### 1 Outcome

DVT entry approved. Reviewed against PRD-0512 Rev C, the EVT2 measurement file and design data release r4. DVT board files release to the contract manufacturer (Talbrook Electronics, Rochester NY) on 25 September, subject to HFS-0512 Rev A being in Document Control. DVT build starts 19 October: 60 units, 40 US and 20 UK.

#### 2 Decisions

| **No.** | **Decision**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | **PRD**             |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
| D1      | Ambient light sensor removed. Subscriber trials preferred a fixed level. R-022 is withdrawn (J. Meyer agreed). U12 stays on the layout and is not fitted.                                                                                                                                                                                                                                                                                                                                                           | R-022               |
| D2      | ESD level raised to +/-8 kV contact, +/-15 kV air, criterion B, after field returns on LK4. Replaces the levels in R-071. The DVT board has TVS D14 at the fingerprint connector and the module bezel bonded to chassis ground through J2 pin 10.                                                                                                                                                                                                                                                                   | R-071               |
| D3      | Backlight PWM set at 25 kHz +/-2%. The 4 kHz used on EVT2 was audible.                                                                                                                                                                                                                                                                                                                                                                                                                                              | R-021               |
| D4      | Source detection. No USB Power Delivery. Firmware reads both CC pins and classes the source on the active pin: above 0.20 V Default, above 0.66 V 1.5 A, above 1.23 V 3.0 A. The reading must be stable for 120 ms at attach. 3.0 A is treated exactly as 1.5 A. The class is fixed at attach; a later increase is ignored until the next attach.                                                                                                                                                                   | R-061               |
| D5      | At Default current the speaker amplifier is held off and the backlight is limited. The limit is the highest 10% step at which the budget still meets the HW-STD-014 margin. The figure is to be worked in the HFS from the EVT2 loads and firmware will take it from there. A higher request from the host is accepted, stored and applied at the limit.                                                                                                                                                            | R-020, R-061        |
| D6      | Source current reduced while running. A drop seen for 15 ms counts. Within 60 ms of the drop: DN_PWR_EN low, SPK_SD# low, backlight to the Default limit. Firmware then resets the hub, loads the bus-powered image, re-attaches, and takes DN_PWR_EN high again. The keyboard is absent from the host for this time (2.1 s worst on EVT2); accepted.                                                                                                                                                               | R-065               |
| D7      | Key scan at 1 kHz full-matrix rate. A key changes state after five identical consecutive samples, on make and on break.                                                                                                                                                                                                                                                                                                                                                                                             | R-011, R-013        |
| D8      | Microphone is muted at power-up and after any controller reset. The user's setting is kept through suspend and resume.                                                                                                                                                                                                                                                                                                                                                                                              | R-042               |
| D9      | Pin change carried in design data r4: FP_IRQ moved from PB0 to PA8, LED_CAPS from PA8 to PB0. On EVT2 FP_IRQ shared interrupt line 0 with KB_ROW0 and was lost when a row wake was armed.                                                                                                                                                                                                                                                                                                                           | –                   |
| D10     | In suspend the 3V3_SW rail is off, so the fingerprint module and all indicators are off. Columns are held high and any row wakes the controller. A finger does not wake the host; keys do. Downstream ports stay powered so attached devices can wake the host.                                                                                                                                                                                                                                                     | R-062, R-063        |
| D11     | Firmware and debug. Two program banks: the update is written to the idle bank, signature checked, then made the active bank by the bootloader. A new image that does not pass its self-test on first boot is abandoned and the previous bank is restored. Debug port is locked (RDP level 2) at the last factory station; this cannot be undone, so a locked board takes firmware only as a signed USB update. J7 is fitted on ten DVT engineering units, which are not locked. It is not fitted on any other unit. | R-034, R-035, R-091 |
| D12     | Common-mode chokes L5 and L6 are fitted on the downstream ports for DVT to add margin at 480 MHz.                                                                                                                                                                                                                                                                                                                                                                                                                   | R-080               |
| D13     | Overcurrent. The port switch limits the faulted port, the hub removes power from that port alone and reports it to the host. The controller also sees the fault line and logs it. The host re-enables the port.                                                                                                                                                                                                                                                                                                     | R-052               |
| D14     | Hub reports the power source to the host by configuration image: bus-powered image at Default, self-powered image at 1.5 A or 3.0 A. Values as in design data r4, sheet Hub_Config.                                                                                                                                                                                                                                                                                                                                 | R-051, R-061        |

#### 3 Open items carried into DVT

These may be carried in HFS-0512 Rev A.

| **No.** | **Item**                                                                                                                                  | **Owner**      | **Due**    |
|---------|-------------------------------------------------------------------------------------------------------------------------------------------|----------------|------------|
| OI-1    | Second source for the fingerprint module (primary: Veridian Touch VT-210). Sample evaluation in progress; same 12-pin interface required. | Ravi Bryant    | 2026-10-02 |
| OI-2    | Formal EMC test on DVT units with L5 and L6 fitted.                                                                                       | Randy Ortiz    | 2026-11-20 |
| OI-3    | ESD at the D2 levels on five DVT units. Only two reworked EVT2 units tested so far.                                                       | Randy Ortiz    | 2026-11-13 |
| OI-4    | MTBF calculation for R-074 from the DVT bill of materials.                                                                                | Ravi Bryant    | 2026-10-16 |
| OI-5    | USB-IF certification submission.                                                                                                          | Randy Ortiz    | 2027-01-15 |
| OI-6    | Safety construction review to 62368-1 of the DVT unit.                                                                                    | Randy Ortiz    | 2026-11-20 |
| OI-7    | Backlight noise at 25 kHz measured on one reworked unit only. Repeat on five DVT units.                                                   | Hector Perkins | 2026-11-06 |
| OI-8    | RoHS and REACH declarations for the full DVT bill of materials.                                                                           | Randy Ortiz    | 2026-11-20 |

#### 4 Actions

| **Action**                             | **Owner**                     | **Due**    |
|----------------------------------------|-------------------------------|------------|
| Write HFS-0512 Rev A (ticket HWE-3381) | Terminal Hardware Engineering | 2026-09-17 |
| Factory test needs to the HFS author   | Brian Washington              | 2026-09-04 |
| Release DVT board files                | Ravi Bryant                   | 2026-09-25 |
| Fixture design kickoff with Talbrook   | Brian Washington              | 2026-09-28 |

## HW-STD-014\_RevF\_Functional\_Specifications.pdf

[Open the file](inputs/HW-STD-014_RevF_Functional_Specifications.pdf) · PDF, 63 KB

```
--- page 1 of 2 ---
HW-STD-014 Rev F   Hardware Functional Specifications
Hardware Functional Specifications
Engineering Standard   HW-STD-014   Rev F   4 March 2025   Owner: Document Control, Terminal 
Hardware Engineering
1  Purpose
A hardware functional specification (HFS) is the record of what a board does and how its functions are realized. 
It is the document that firmware, mechanical, test, compliance and the contract manufacturer work from during 
hardware introduction. An HFS at Rev A is required before a DVT board is released for build.
2  Precedence

Design review decisions take precedence over the product requirements document. Where a decision 
changes or withdraws a requirement, the HFS carries the decision and cites it.

The current design data release takes precedence over earlier measurements for pins, nets, parts and 
addresses.

The HFS does not change a requirement. If the design does not meet one, say so and carry it as an open 
item.
3  Contents
Use these sections, in this order.
Section
Contents
Front matter
Title, document number, revision, date, status; revision history; approval table with 
names and roles, signatures blank
1  Scope
What the specification covers and does not cover
2  References and terms
Controlled documents by number and revision; external standards; abbreviations
3  Overview
Short description of the board and a block diagram (figure)
4  Operating states
State diagram (figure), entry and exit conditions, what is on and off in each state; power-
up sequence with timing
5  Functional requirements
By function. Normal behavior, limits, and fault behavior
6  Interfaces
Connector pinouts, bus addresses, USB topology and hub configuration, HID functions
7  Power
Power tree (figure), rails, power budget for each source level and for suspend
8  Mechanical and 
environmental
Outline, connector locations, environment, ESD, thermal
9  Regulatory
Applicable standards and status
10  Manufacture and 
introduction
Build variants, programming, identity data, test access and test limits, build-stage status
11  Open items
Number, item, owner, due date
Appendix A
Traceability matrix
Appendix B onward
Controller pin assignment, key map and other long tables
4  Requirement statements

Each requirement is one sentence using shall, states one thing, and can be verified. Numeric limits carry 
units and a tolerance or a min/max.

Number requirements HFS-nnn. Numbers are not reused. Leave gaps between functions for later 
additions.
Ashgrove Lorrimer Financial Data, Inc.  |  Internal – Engineering  |  Page 1 of 2

--- page 2 of 2 ---
HW-STD-014 Rev F   Hardware Functional Specifications

Give each requirement its source (PRD number, design review decision or design data sheet) and its 
verification method: T test, A analysis, I inspection, D demonstration.

Explanatory text is kept apart from requirements and does not use shall.

Signal names match the design data exactly. Active-low signals keep the # suffix.
5  Power budget

Refer all loads to the board input at the minimum operating input voltage.

Use the maximum column of the measured loads. Input current of a converter is output voltage times load 
current, divided by efficiency and input voltage.

Include the full rated current of every powered downstream port.

Leave at least 5% of the source limit unallocated. The HFS is the record for budget totals; they are not kept 
in measurement files.
6  Timing
Sequences are given as a table with the event, its maximum duration and the cumulative maximum from time 
zero. Computed worst cases show how they were built up, with the measured figure alongside where there is 
one.
7  Traceability
Appendix A lists every requirement in the PRD, in PRD order, with the HFS requirement(s) that satisfy it, the 
verification method and the status at release. Requirements allocated wholly to another document are listed 
and marked with that document number. Withdrawn requirements are listed and marked withdrawn with the 
decision number.
Status is one of: Met (verified on hardware representative of the release), Verify at DVT, Open (see open item), 
Withdrawn, Other document.
8  Open items
An HFS may be released at Rev A with open items provided each has one named owner and a due date. The 
abbreviation TBD is not used without an open item number beside it.
9  Form
Word document (.docx), US Letter, numbered pages, document number and revision on every page, table of 
contents, numbered figures and tables. File name HFS-nnnn_RevX.docx, where nnnn is the program number. 
Figures are drawn for the HFS and are legible in black and white.
Rev
Date
Change
E
2023-09-18
Verification methods added
F
2025-03-04
Budget margin set at 5% (was 3%). Precedence clause added
Ashgrove Lorrimer Financial Data, Inc.  |  Internal – Engineering  |  Page 2 of 2
```

## MD-0512-03\_RevD\_LK5-MB\_Board\_Outline.pdf

[Open the file](inputs/MD-0512-03_RevD_LK5-MB_Board_Outline.pdf) · PDF, 7 KB

```
J1
J3
J4
J5
J2
J6
J7
MOD1
window 20 x 14
2D label, underside
440.0
60.0
95.0
220.0
380.0
168.0
101.25 to top of number row
Datum 0,0 = lower left corner of board. Viewed from key side.
Ref
X center
Y center
Description
Note
J1
220.0
164.0
USB-C upstream
Flush with rear edge +0.8
J3
60.0
161.0
USB-A downstream, left
Rear edge
J4
380.0
161.0
USB-A downstream, right
Rear edge
J5
95.0
162.0
3.5 mm TRRS
Rear edge
J2
396.0
151.0
Fingerprint FPC
Opens to front
J6
330.0
158.0
Speaker
Top entry
J7
250.0
157.0
SWD header
DVT engineering units only
MOD1
396.0
121.5
Fingerprint module window
Module held by top case
CONNECTOR LOCATIONS (mm)
Hole
X
Y
H1
4.0
164.0
H2
120.0
164.0
H3
285.0
164.0
H4
436.0
164.0
H5
4.0
3.0
H6
150.0
3.0
H7
290.0
3.0
H8
436.0
3.0
H9
355.7
122.0
H10
355.7
55.0
MOUNTING HOLES, 2.7 dia, plated
H1 to H8 bonded to CHASSIS.
H9 and H10 not connected.
NOTES
1. All dimensions in millimeters. Board outline +/-0.2. Holes +/-0.1. Connectors +/-0.15.
2. Board 1.6 mm +/-10%, 4-layer FR-4, 94V-0. Weight of bare board 265 g nominal.
3. Component height: key side 1.2 max under keys (LEDs),
    4.5 max in rear strip Y 147 to 168 except connectors.
    Underside 3.0 max, except C61 and C62, 4.3 max.
4. Key pitch 19.05. 117 switch positions. US layout shown (116 keys).
    UK: K45 position added between Left Shift and Z.
5. No copper within 0.5 of board edge.
6. 1.0 mm keepout round each mounting hole, both sides.
7. Headset and downstream ports reached from the rear.
ASHGROVE LORRIMER FINANCIAL DATA, INC.
LK5-MB  BOARD OUTLINE, DVT
DRAWING NO.
MD-0512-03
REV
D
DRAWN
H. Perkins
DATE
2026-08-31
SCALE
4:5 on 17 x 11
SHEET
1 OF 1
```

## PRD-0512\_RevC\_LK5\_Product\_Requirements.pdf

[Open the file](inputs/PRD-0512_RevC_LK5_Product_Requirements.pdf) · PDF, 134 KB

```
--- page 1 of 3 ---
PRD-0512 Rev C   LK5 Terminal Keyboard – Product Requirements Document
LK5 Terminal Keyboard
Product Requirements Document   PRD-0512   Rev C   12 June 2026   Status: Released
Rev
Date
By
Change
A
2025-11-14
J. Meyer
First release for concept review
B
2026-02-20
J. Meyer
Headset jack changed from 2 x 3.5 mm to single TRRS. Second downstream 
port added (R-050)
C
2026-06-12
J. Meyer
UK ISO layout brought into first release (R-010). Suspend current restated to 
include port allowance (R-062)
1  Purpose
The LK5 replaces the LK4 keyboard supplied to Lorrimer Terminal subscribers. It is the only piece of dedicated 
hardware on most subscriber desks: it enters orders and functions, signs the user on by fingerprint, and carries 
desk audio. About 61,000 LK4 units are in service; first-year demand for LK5 is planned at 18,000 units (14,500 
US, 3,500 UK).
This document states what the product must do. It covers the whole product. How the electronics meet it is 
recorded in the hardware functional specification; the enclosure is covered by mechanical drawing set MD-
0512 and the host software by SRS-2207.
2  Users and use

Traders, sales staff and analysts, typically 10 to 12 hours a day, with sustained fast entry and frequent 
chorded shortcuts.

Subscriber IT staff, who will connect it to laptops over Type-C, to older desktops over a Type-C to Type-A 
cable, to docks and to KVM switches.

Lorrimer field service, who swap complete units at the desk. There is no board-level repair in the field.
3  What is in the box
Keyboard, 1.8 m detachable USB Type-C to Type-C cable (3 A, USB 2.0), Type-C to Type-A cable (1.8 m), 
quick start card. No power adapter.
4  Requirements
Allocation shows which engineering document carries the requirement. EL = main board electronics and its 
firmware-visible behavior (hardware functional specification). ME = enclosure and mechanics (MD-0512). SW = 
host software (SRS-2207).
4.1  Host connection
ID
Requirement
Alloc.
R-001
One upstream USB Type-C receptacle. USB 2.0 High-Speed upstream.
EL
R-002
Works from a Type-C host port, and from a Type-A host port through the supplied cable, with 
no external power adapter.
EL
R-003
Signals attach to the host within 1.0 s of VBUS becoming valid. Keys usable at the Windows 
sign-on screen within 2.5 s.
EL
R-004
Works as a keyboard in UEFI setup and pre-boot environments (HID boot protocol).
EL
R-005
Keys and audio work with operating system class drivers. No Lorrimer driver needed.
EL
Ashgrove Lorrimer Financial Data, Inc.  |  Internal – Engineering  |  Page 1 of 3

--- page 2 of 3 ---
PRD-0512 Rev C   LK5 Terminal Keyboard – Product Requirements Document
4.2  Keys
ID
Requirement
Alloc.
R-010
One main board supports the US ANSI layout (116 keys) and the UK ISO layout (117 keys), 
each with the 12 dedicated terminal keys.
EL
R-011
Key latency no more than 8 ms, from settled contact closure to the HID report being taken by 
the host.
EL
R-012
Full N-key rollover with no ghost or blocked keys.
EL
R-013
Contact bounce of up to 4 ms produces no extra and no missed keystroke.
EL
R-014
Key switches rated for 50 million operations.
ME
R-015
The dedicated terminal keys are reported separately from standard keyboard usages so the 
host software can tell them apart.
EL
4.3  Backlight
ID
Requirement
Alloc.
R-020
White key backlight, off plus ten levels in 10% steps, set from the host software.
EL
R-021
No visible flicker. Audible noise from the backlight circuit no more than 22 dBA at 30 cm.
EL
R-022
Backlight dims automatically with room light (ambient light sensor).
EL
R-023
Last backlight level restored after power is removed and reapplied.
EL
4.4  Sign-on and security
ID
Requirement
Alloc.
R-030
User signs on by fingerprint. Matching is done inside the fingerprint module. Templates and 
images never leave the module.
EL
R-031
Match result delivered to the host within 1.5 s of finger placement.
EL
R-032
Each keyboard has a unique hardware-protected identity that the host can challenge.
EL
R-033
Sign-on indicator: off when idle, blue when waiting for a finger, green on match, red on no 
match.
EL
R-034
Keyboard runs only firmware signed by Lorrimer.
EL
R-035
Debug access closed on every unit that leaves the factory for a subscriber.
EL
R-036
Enrollment and re-enrollment screens.
SW
4.5  Audio
ID
Requirement
Alloc.
R-040
3.5 mm TRRS headset jack, CTIA wiring: stereo out, mono microphone in.
EL
R-041
Built-in speaker for alerts and calls, 0.5 W. Speaker silent when a headset is plugged in.
EL
R-042
Microphone mute key. Mute breaks the microphone signal in hardware, and the red mute 
indicator is driven by the same signal so the two cannot disagree.
EL
R-043
Headset audio available at every source current level. The speaker may be turned off at USB 
Default current.
EL
4.6  Downstream ports
ID
Requirement
Alloc.
R-050
Two downstream USB 2.0 High-Speed Type-A ports.
EL
R-051
500 mA available at each port, both at once, when the host offers 1.5 A or more. 100 mA at 
each port at USB Default current.
EL
R-052
An overload or short on one port does not reset the keyboard or disturb the other port. The 
port works again within 2 s of the host re-enabling it, without unplugging the keyboard.
EL
R-053
At least 4.40 V at each port at full rated load with 4.75 V at the upstream receptacle.
EL
Ashgrove Lorrimer Financial Data, Inc.  |  Internal – Engineering  |  Page 2 of 3

--- page 3 of 3 ---
PRD-0512 Rev C   LK5 Terminal Keyboard – Product Requirements Document
4.7  Power
ID
Requirement
Alloc.
R-060
Operates from 4.50 V to 5.25 V at the upstream receptacle. No damage at 5.50 V.
EL
R-061
Draws no more than 100 mA before it is configured by the host, 500 mA at USB Default 
current, and 1.5 A when the host offers 1.5 A or more.
EL
R-062
Draws no more than 2.5 mA in USB suspend. This includes 0.5 mA set aside for each 
downstream port.
EL
R-063
Any key press wakes a suspended host.
EL
R-064
Inrush at plug-in within USB limits (no more than 10 uF seen directly at VBUS).
EL
R-065
If the host lowers its current offer while running, the keyboard is within the new limit in 60 ms.
EL
4.8  Environment and reliability
ID
Requirement
Alloc.
R-070
Operating 5 to 40 C, 10 to 85% RH non-condensing. Storage -20 to 60 C.
EL
R-071
ESD per IEC 61000-4-2: +/-4 kV contact, +/-8 kV air. Self-recovering (criterion B).
EL
R-072
No touchable surface above 45 C at 35 C ambient.
EL / ME
R-073
100 ml water spill on the keys causes no safety hazard.
ME
R-074
Main board MTBF at least 100,000 h at 30 C (Telcordia SR-332).
EL
4.9  Regulatory
ID
Requirement
Alloc.
R-080
EMC: FCC Part 15 Subpart B Class B, ICES-003, EN 55032 Class B, EN 55035.
EL
R-081
Safety: IEC/UL 62368-1.
EL / ME
R-082
EU and UK RoHS, REACH.
EL / ME
R-083
USB-IF certified (TID on file before launch).
EL
4.10  Service and introduction
ID
Requirement
Alloc.
R-090
Serial number, board revision and layout readable by the host.
EL
R-091
Firmware updated over USB. An interrupted or bad update never leaves the keyboard dead.
EL
R-092
Power-on self-test with result readable by the host.
EL
R-093
Keycap legends, colors and the UK currency legends per legend drawing MD-0512-07.
ME
5  Program dates
Milestone
Date
EVT2 complete
August 2026
DVT build
October 2026
PVT build
January 2027
First customer shipment
April 2027
Ashgrove Lorrimer Financial Data, Inc.  |  Internal – Engineering  |  Page 3 of 3
```

## TR-0512-EVT2\_Measurements.xlsx

[Open the file](inputs/TR-0512-EVT2_Measurements.xlsx) · Excel workbook, 14 KB

**Sheet: Setup**

| LK5-MB EVT2 measurement file   TR-0512-EVT2   issue 4 |   |
|---|---|
| Item | Detail |
| Units | Five EVT2 boards, serials K52628000003, 007, 011, 018, 024. Firmware 0.9.14 |
| Rework | 003 and 011 reworked in August with D14, bezel ground wire and 25 kHz PWM firmware (0.9.17). Used where stated |
| Supply | Programmable source at J1 with selectable CC advertisement. Loads taken at 4.50 V at J1 unless stated |
| Ambient | 23 C +/-2 C unless stated |
| Current readings | Typical = mean of five units. Max = highest of five units plus meter uncertainty |
| Tested by | R. Bryant, E. Stone, B. Washington, 10 to 28 August 2026 |
| Issue 3 | 2026-09-01. Backlight sweep repeated at 25 kHz on 003 and 011 |
| Issue 4 | 2026-09-04. Issue log updated with review decisions D1 to D14. No new measurements |

**Sheet: Loads**

| Load currents by operating state, mA |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| 3V3 and 3V3\_SW currents are at 3.3 V, taken after U5. 5V\_SYS currents are equal to the current at J1. |   |   |   |   |   |   |   |   |
| Fingerprint capture, a secure element signature and full audio can occur together at sign-on. |   |   |   |   |   |   |   |   |
| Load | Rail | Before configuration typ | Before configuration max | Running typ | Running max | Suspend typ | Suspend max | Condition when running |
| U1 controller | 3V3 | 19 | 22 | 51 | 58 | 0.23 | 0.28 | 168 MHz, scanning, USB active |
| U2 hub | 3V3 | 36 | 41 | 64 | 72 | 0.39 | 0.42 | High-speed upstream, both downstream ports active |
| U7 secure element | 3V3 | 0 | 0 | 2 | 14 | 0 | 0 | Max is during a signature |
| U8 EEPROM | 3V3 | 1 | 1 | 1 | 2 | 0.001 | 0.005 | Max is during a write |
| Indicators | 3V3\_SW | 0 | 0 | 5 | 8 | 0 | 0 | All lit, incl. LED\_MIC |
| Fingerprint module | 3V3\_SW | 0 | 0 | 36 | 45 | 0 | 0 | Capturing |
| U3 audio codec | 5V\_SYS | 10 | 12 | 43 | 52 | 0.18 | 0.21 | Playback and capture, headset at full level |
| U10 speaker amplifier | 5V\_SYS | 0 | 0 | 61 | 92 | 0 | 0 | 0.5 W, 1 kHz. Zero when SPK\_SD# low |
| Quiescent: U4, U5, U6, U13, divider | 5V\_SYS | 1 | 1 | 1 | 1 | 0.33 | 0.38 |   |
| Backlight | 5V\_SYS | 0 | 0 | see Backlight | see Backlight | 0 | 0 |   |
| Downstream ports | VBUS\_DN1/2 | 0 | 0 | rated load | rated load | allowance | allowance | See PRD R-051, R-062 |
| U5 efficiency at the total load of each state, VBUS 4.50 V |   |   |   |   |   |   |   |   |
| State | Efficiency, % |   |   |   |   |   |   |   |
| Before configuration | 88 |   |   |   |   |   |   |   |
| Running | 90 |   |   |   |   |   |   |   |
| Suspend | 84 |   |   |   |   |   |   |   |

**Sheet: Backlight**

| Backlight current at J1, mA, units 003 and 011, 25 kHz PWM, 4.50 V |   |   |
|---|---|---|
| Includes driver losses. All LEDs on one level. |   |   |
| Level % | Typ | Max |
| 0 | 0 | 0 |
| 10 | 11 | 12 |
| 20 | 20 | 22 |
| 30 | 30 | 33 |
| 40 | 40 | 44 |
| 50 | 50 | 55 |
| 60 | 60 | 66 |
| 70 | 70 | 77 |
| 80 | 79 | 87 |
| 90 | 89 | 98 |
| 100 | 99 | 109 |

**Sheet: Power\_up**

| Power-up timing, ms. Steps run one after the other |   |   |   |   |
|---|---|---|---|---|
| Step | From / to | Typ | Max | How measured |
| 1 | VBUS\_IN above 4.25 V (time zero) to 5V\_SYS above 4.0 V | 5.1 | 6.2 | Scope |
| 2 | 5V\_SYS to 3V3 in regulation, U5 power good | 1.3 | 1.8 | Scope |
| 3 | Power good to NRST high | 9.8 | 10.4 | Scope |
| 4 | Bootloader: signature check of active bank, jump to application | 228 | 236 | GPIO trace |
| 5 | Source class stable on CC | 120 | 120 | Firmware timer |
| 6 | HUB\_RST# high, configuration image loaded | 19 | 21 | GPIO trace |
| 7 | USB\_ATTACH written to upstream pull-up seen at J1 | 0.6 | 1 | Scope |
|   | After attach | Typ | Max | How measured |
|   | VBUS valid to keys usable at Windows 11 sign-on screen | 1480 | 1810 | Stopwatch script, 3 hosts, 20 plugs each |
|   | SW3V3\_EN high to fingerprint module ready | 42 | 48 | Scope. Rail is turned on when the host configures the controller |

**Sheet: Functional**

| Functional and environmental results |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Test | Measurement | PRD | Typical / result | Worst | Outcome | Notes |
| F1 | Key latency, settled closure to report taken, ms. 1,000 presses | R-011 | mean 5.2 | 6.1 | Pass | Built up as: up to 1.0 ms to first sample, 4.0 ms for the next four samples, report build 0.3 ms, USB interval 1.0 ms |
| F2 | N-key rollover, all 117 positions closed in turn and 30 at once | R-012 | no ghosts | – | Pass | UK-strapped boards |
| F3 | Bounce injection 0.5 to 4.0 ms on 10 keys | R-013 | no extra, no missed | – | Pass |   |
| F4 | Fingerprint: finger placed to result at host, s | R-031 | 0.92 | 1.21 | Pass |   |
| F5 | UEFI setup, 6 host models | R-004 | works | – | Pass |   |
| F6 | Voltage at J3 / J4, 500 mA on each, 4.75 V at J1, V | R-053 | 4.66 / 4.65 | min 4.64 / 4.63 | Pass |   |
| F7 | Short on J3 with 500 mA on J4 | R-052 | no reset. J4 dip to 4.58 V | – | Pass | J3 back 0.9 s after host re-enable |
| F8 | Suspend current at J1, ports empty, mA | R-062 | 1.04 | 1.18 | Pass | With 3V3\_SW off |
| F9 | Wake from suspend by key, all rows | R-063 | works | – | Pass | FP\_IRQ lost when row 0 armed, see issue 7 |
| F10 | Source drop 1.5 A to Default at full load: time to below 500 mA, ms | R-065 | 38 | 44 | Pass | Re-attach complete 1.9 s typ, 2.1 s max. Firmware 0.9.17 |
| F11 | Inrush at plug-in, charge, uC | R-064 | 27 | 31 | Pass | USB limit 50 uC |
| F12 | Default source, backlight 100%, ports 100 mA each, headset, fingerprint, speaker off: J1 current, mA | R-061 | 489 | 518 | Fail | See issue 4 |
| F13 | 1.5 A source, everything on, ports 500 mA each: J1 current, mA | R-061 | 1351 | 1398 | Pass |   |
| F14 | Surface temperature, hottest point of top case at 35 C ambient, C | R-072 | 38.9 | 39.6 | Pass | Hottest part on board U4, 66 C |
| F15 | Operation at 5 C and 40 C, 85% RH, 24 h each | R-070 | no faults | – | Pass | Storage -20 C / 60 C also passed |
| F16 | Backlight noise at 30 cm, dBA | R-021 | 29 at 4 kHz | 19 at 25 kHz | Pass at 25 kHz | 25 kHz on unit 003 only |
| F17 | ESD +/-4 kV contact, +/-8 kV air | R-071 | recovers | – | Pass | Fingerprint module locked up at +/-6 kV contact on bezel |
| F18 | ESD +/-8 kV contact, +/-15 kV air | – | recovers | – | Pass | Units 003 and 011, reworked |
| F19 | Radiated emissions pre-scan, 3 m, FCC Class B, quasi-peak | R-080 | 42.2 dBuV/m at 480 MHz, limit 46.0 | margin 3.8 dB | Pass | Next: 36.9 dBuV/m at 144 MHz, limit 43.5. L5 and L6 not fitted |
| F20 | Bad and interrupted update, 50 cycles | R-091 | always recovers | – | Pass |   |
| F21 | Unsigned and altered image offered | R-034 | rejected | – | Pass |   |
| F22 | Speaker level 0.5 W. Off with plug in J5 | R-041 | works | – | Pass |   |
| F23 | Microphone mute: signal at U3 input with MIC\_MUTE high | R-042 | -78 dB | -74 dB | Pass | LED\_MIC follows the net |
| F24 | 3V3 ripple, mV p-p | – | 21 | 28 | Pass |   |

**Sheet: Issues**

| Issue log |   |   |   |   |
|---|---|---|---|---|
| No. | Found | Issue | Change | State |
| 1 | EVT1 | Suspend current 3.9 mA. Fingerprint module stayed powered | U9 and 3V3\_SW added | Closed, F8 |
| 2 | EVT1 | Keyboard reset when J3 shorted. Single shared port switch | U6 dual switch fitted | Closed, F7 |
| 3 | EVT1 | Occasional double entry on worn switches with three-sample filter | Five samples | Closed, F3 |
| 4 | EVT2 | 518 mA from a Default source with backlight at 100% | Limit backlight at Default. DR-0512-03 D5 | Level to be set in HFS-0512 |
| 5 | EVT2 | Audible whine from backlight driver inductor at 4 kHz | 25 kHz. D3 | Verify on DVT |
| 6 | EVT2 | Fingerprint module latch-up, +/-6 kV contact at bezel | D14, bezel to chassis. D2 | Verify on DVT |
| 7 | EVT2 | FP\_IRQ missed when KB\_ROW0 wake armed. Same interrupt line | FP\_IRQ to PA8. D9 | Verify on DVT |
| 8 | EVT2 | Microphone live for about 250 ms at power-up | MIC\_MUTE pull-up 10k, was pull-down | Closed, bench check on 018 |
| 9 | EVT2 | 480 MHz margin under 4 dB | L5, L6 fitted. D12 | Verify on DVT |
| 10 | EVT2 | Hub enumerated as bus-powered on a 1.5 A source after brown-out | CC re-read after every hub reset | Closed, firmware 0.9.14 |
