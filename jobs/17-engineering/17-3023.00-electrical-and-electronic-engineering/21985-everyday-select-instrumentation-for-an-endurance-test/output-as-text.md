# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Stand7\_instrumentation\_selection.xlsx

[Open the file](output/Stand7_instrumentation_selection.xlsx) · Excel workbook, 51 KB

**Sheet: Summary**

| Stand 7 instrumentation selection |   |   |   |
|---|---|---|---|
| Brannock Ground Support Equipment, Product Test Lab. Basis: TS-07 Rev B, drawing TL-2607 Rev 1, parts library extract of 10 Aug 2026. |   |   |   |
| Result |   |   |   |
| Channels inside their error limit | 12 of 12 | Closest to its limit: PT-101, at 80% (tab 2) |   |
| Parts that meet every checked requirement | 21 of 21 | 12 sensors, chassis, six modules, supply, converter (tab 1) |   |
| 24 V supply loading at 50 °C | 0.652 | Limit 80% |   |
| ±15 V converter loading at pump start | 0.79 | Limit 80% |   |
| To buy, at list | 5955 | 17 order lines (tab 4) |   |
| Last delivery if ordered on the date in tab 4 | 2026-09-18 | Must be in by 25 Sep (5 weeks); build starts 28 Sep 2026 |   |
| Please check or decide before the order goes on 21 August |   |   |   |
| Who | Item | What to know | What to do |
| Sven | PT-101 transmitter | Section 8.3 gives DM4-5000-S4-C, both bought, \$424. KP30-5000-S4-MA has one in the cage, so only one would be bought, \$268: \$156 less, with 20.8 psi error instead of 24.0. | The list follows 8.3 as written. If you would rather have the KP30, tell Christine before Friday. Cordset, channel and current draw stay the same. |
| Sven | IT-110 converter | It runs at 79% at 650 A. It reaches 80% at 660 A. | If you raise the start current above 660 A, change to BX-15D-330 (\$88). |
| Andre | ST-112 gap | Worst gap is 3.2 mm and the sensor is assured to 3.24 mm. There is 0.04 mm in hand. | Set the 3.0 mm gap with a feeler gauge. If the bracket cannot hold it, NV12-06-PF (\$52) is good to 4.86 mm and also meets the spec. |
| Andre | Cabinet space | The chassis is the 8-slot one, 266 mm wide, and needs 50 mm clear above and below. The cabinet drawing was not in the folder. | Confirm it fits with the 45 mm supply, the converter and ET-111. |
| Keoni | Cage stock | The count is from 10 August. This build takes the last KP30-0100-S4-MA, CX-TC4, CX-CTR4, LC-M4S-PUR-15 and LC-TCK-PUR-10. | Set aside the "From cage" quantities in tab 4 now. If one has gone, tell Christine before she orders. |
| Christine | Lead times | Nothing is longer than 4 weeks. The 4-week items (PT-101, LC-108, ZT-109, IT-110 and the bridge module) leave one week in hand. | Order from the BUY column in section A of tab 4. Please get the 4-week dates confirmed. |
| How to use it |   |   |   |
| Yellow cells with blue figures are inputs. Change one and the error, loading, cordset length, quantity and cost figures follow. The reasons and part descriptions are text and do not. To swap a part, change its number and figures in tabs 1, 2, 2b, 3 and 4. |   |   |   |
| Sign-off |   |   |   |
| Prepared by |   |   | Date: |
| Selections approved (S. Flores) |   |   | Date: |

**Sheet: 1 Selection**

| 1. Selection schedule |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Judged against TS-07 Rev B. Figures in the "Part" and "Calculated" columns are drawn from the working tabs, so they follow any change made there. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sensors, one per tag |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Measurement | Part number | What it is | Unit | Must record to | Part reads to | Must survive | Part rated to | Max error (±) | Calculated error (±) | Sample rate, min S/s | Module rate, S/s | Other requirements and how the part meets them | Cordset | Source |
| PT-101 | Pump outlet pressure | DM4-5000-S4-C | 0-5,000 psi transmitter, 4-20 mA 2-wire | psi | 4800 | 5000 | 4800 | 10000 | 30 | 23.9873 | 2000 | 10000 | Response 1 ms (needs 1 ms). SAE-4 port. M12-4, IP67. Oil to 105 °C. | LC-M4S-PUR-10 | Buy |
| PT-102 | Lift cylinder pressure, cap end | KP30-3000-S4-MA | 0-3,000 psi transmitter, 4-20 mA 2-wire | psi | 2750 | 3000 | 3600 | 9000 | 18 | 12.462 | 2000 | 10000 | Response 1 ms (needs 1 ms). SAE-4 port. M12-4, IP67. Oil to 125 °C. | LC-M4S-PUR-15 | Cage |
| PT-103 | Return line pressure, before filter | KP30-0100-S4-MA | 0-100 psi transmitter, 4-20 mA 2-wire | psi | 90 | 100 | 240 | 300 | 0.6 | 0.4154 | 100 | 10000 | Response 1 ms (needs 10 ms). SAE-4 port. M12-4, IP67. Oil to 125 °C. | LC-M4S-PUR-10 | Cage 1, buy 1 |
| TE-104 | Tank oil temperature | PR-A4-N4-040 | Pt100 class A probe, 4-wire, 4 in | °C | 80 | 200 | - | - | 0.5 | 0.3982 | 1 | 10 | 1/4 NPT. Insertion 4 in exactly. M12-4, IP67. | LC-M4S-PUR-10 | Buy |
| TE-105 | Pump motor case temperature | TK-RU-M6 | Type K ring sensor, M6, ungrounded | °C | 140 | 260 | - | - | 3.5 | 2.5554 | 1 | 10 | M6 ring. Element insulated from the ring. Mini plug K, IP65. | LC-TCK-PUR-10 | Cage |
| TE-106 | Motor controller heat sink temperature | TK-RU-M6 | Type K ring sensor, M6, ungrounded | °C | 95 | 260 | - | - | 3.5 | 2.5554 | 1 | 10 | As TE-105. | LC-TCK-PUR-05 | Cage |
| TE-107 | Air temperature at the stand | PA-B4-WM | Pt100 class B air probe, 4-wire, wall mount | °C | 45 | 80 | - | - | 1 | 0.5815 | 1 | 10 | Two M4 screws, fits the plate. M12-4, IP65. | LC-M4S-PUR-05 | Cage |
| LC-108 | Boom tip load, tension | AS2-3000-M | 3,000 lbf S-beam, 3 mV/V | lbf | 2800 | 3000 | 4000 | 4500 | 6 | 3.0561 | 500 | 10000 | 1/2-20 UNF both ends. Full bridge. M12-8, IP67. | LC-M8S-PUR-15 | Buy |
| ZT-109 | Lift cylinder stroke | TW2-040-MA | 40 in draw-wire, 4-20 mA 2-wire | in | 34 | 40 | - | - | 0.15 | 0.1132 | 100 | 10000 | 500,000 cycles (needs 120,000). 40 in/s (needs 9). External. M12-4, IP67. | LC-M4S-PUR-15 | Buy |
| IT-110 | Battery current | LQ-C500 | ±800 A closed-loop transducer, ±8 V | A | 650 | 800 | - | - | 8 | 5.1575 | 2000 | 10000 | Reads both directions (-80 A needed). DC to 100 kHz (needs 1 kHz). Isolated. 30 mm hole for 19 mm cable. 500 A continuous. M12-5, IP65. | LC-M5S-PUR-05 | Buy |
| ET-111 | Battery voltage | LQ-V150-D | 0-150 V isolated transducer, 4-20 mA | V | 110 | 150 | - | - | 0.6 | 0.3773 | 100 | 10000 | Isolated, 2.5 kV. DIN rail in the cabinet, rated to 60 °C. DC to 100 Hz. | None, in cabinet | Buy |
| ST-112 | Pump shaft speed | NV12-04-PN | M12 inductive sensor, 4 mm, PNP NO | rpm | 3600 | 7500 | - | - | 10 | 0.72 | 10 | Counter | Assured distance 0.81 x 4 = 3.24 mm (gap 3.2 mm at worst). M12 x 1, PNP NO. 1,000 Hz (needs 480). M12-4, IP67. | LC-M4S-PUR-10 | Buy |
| Shared equipment |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Job | Part number | What it is | Spec asks |   |   |   |   | Part gives |   |   |   |   |   | Source |
| Chassis | Holds six modules | CX-CH8 | 8 slots, Ethernet | Ethernet link. Six modules and at least one empty slot (5.1, 5.4). 50 °C cabinet. |   |   |   |   | Ethernet, rated to 55 °C. 8 slots, 2 empty. |   |   |   |   |   | Buy |
| 4-20 mA | PT-101, 102, 103, ZT-109, ET-111 | CX-AI8C | 8-channel current input, simultaneous | Five channels on one module, one spare (5.2, 5.4). Simultaneous, 2,000 S/s on every channel (5.3). |   |   |   |   | 8 channels, 3 spare. Simultaneous, 10,000 S/s per channel. |   |   |   |   |   | Buy |
| Voltage | IT-110 | CX-AI4V | 4-channel ±10 V input, simultaneous | One channel and one spare. Simultaneous with the current module, 2,000 S/s (5.3). |   |   |   |   | 4 channels, 3 spare. Simultaneous, 10,000 S/s per channel, common chassis clock. |   |   |   |   |   | Buy |
| Thermocouple | TE-105, TE-106 | CX-TC4 | 4-channel thermocouple input | Two type K channels and one spare. 1 S/s. |   |   |   |   | 4 channels, 2 spare. 10 S/s. Channels isolated from each other, 250 V. |   |   |   |   |   | Cage |
| RTD | TE-104, TE-107 | CX-RTD4 | 4-channel Pt100 input | Two 4-wire Pt100 channels and one spare. 1 S/s. |   |   |   |   | 4 channels, 2 spare. 10 S/s. 4-wire. |   |   |   |   |   | Buy |
| Bridge | LC-108 | CX-BR4 | 4-channel bridge input | One full-bridge channel and one spare. 500 S/s. At the dock in 5 weeks (8.2). |   |   |   |   | 4 channels, 3 spare. 10,000 S/s. 10 V excitation, remote sense. Lead 4 weeks. |   |   |   |   |   | Buy |
| Counter | ST-112 | CX-CTR4 | 4-channel frequency input, sinking | One PNP frequency channel and one spare. 480 Hz. |   |   |   |   | 4 channels, 3 spare. 0.1 Hz to 100 kHz, for PNP. |   |   |   |   |   | Cage |
| 24 V supply | Feeds everything in section 6 | ST-E120-24 | 120 W wide-temperature DIN supply | One DIN supply, 120 VAC in. No more than 80% of what it delivers at 50 °C (6.1, 6.2). |   |   |   |   | Load 3.26 A against 5.00 A at 50 °C: 65%. |   |   |   |   |   | Buy |
| ±15 V converter | Feeds IT-110 | BX-15D-200 | DIN DC/DC, ±15 V, 200 mA per rail | DIN rail DC/DC from 24 V (6.5). No more than 80% per rail at the 650 A start (6.2). |   |   |   |   | +15 V rail 158 mA of 200 mA: 79%. Full rating to 60 °C. |   |   |   |   |   | Buy |
| Sensor cordsets: see tab 1b for the length working. The nearest parts considered for each tag, with their errors, are on the last tab. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: 1b Cordsets**

| 1b. Sensor cordsets |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Length = tray route (TL-2607 Rev 1) + allowance, then the next standard length up (TS-07 section 7.2). All shielded, PUR jacket, straight female connector at the device. |   |   |   |   |   |   |   |   |   |
| Allowance for drop and tail (m) |   |   | 1.5 |   |   |   |   |   |   |
| Tag | Device connector | Cordset type | Tray route (m) | Length needed (m) | Standard length (m) | Cordset part number | Spare length (m) | Long enough? | Why this type |
| PT-101 | M12-4 | LC-M4S-PUR | 6.2 | 7.7 | 10 | LC-M4S-PUR-10 | 2.3 | Yes |   |
| PT-102 | M12-4 | LC-M4S-PUR | 8.8 | 10.3 | 15 | LC-M4S-PUR-15 | 4.7 | Yes | 10.3 m needed, so a 10 m cordset is just too short |
| PT-103 | M12-4 | LC-M4S-PUR | 5.6 | 7.1 | 10 | LC-M4S-PUR-10 | 2.9 | Yes |   |
| TE-104 | M12-4 | LC-M4S-PUR | 4.6 | 6.1 | 10 | LC-M4S-PUR-10 | 3.9 | Yes | 4-wire Pt100 uses all four poles; shield is separate |
| TE-105 | Mini plug K | LC-TCK-PUR | 6.4 | 7.9 | 10 | LC-TCK-PUR-10 | 2.1 | Yes | Type K extension to match the sensor |
| TE-106 | Mini plug K | LC-TCK-PUR | 3.2 | 4.7 | 5 | LC-TCK-PUR-05 | 0.3 | Yes | Type K extension to match the sensor |
| TE-107 | M12-4 | LC-M4S-PUR | 2.1 | 3.6 | 5 | LC-M4S-PUR-05 | 1.4 | Yes | 4-wire Pt100 |
| LC-108 | M12-8 | LC-M8S-PUR | 11.6 | 13.1 | 15 | LC-M8S-PUR-15 | 1.9 | Yes | Enough poles for 6-wire bridge with remote sense |
| ZT-109 | M12-4 | LC-M4S-PUR | 9.7 | 11.2 | 15 | LC-M4S-PUR-15 | 3.8 | Yes |   |
| IT-110 | M12-5 | LC-M5S-PUR | 2.8 | 4.3 | 5 | LC-M5S-PUR-05 | 0.7 | Yes | ±15 V, 0 V, output and shield |
| ST-112 | M12-4 | LC-M4S-PUR | 6.9 | 8.4 | 10 | LC-M4S-PUR-10 | 1.6 | Yes | 3-wire sensor; M12-4 fits |
| ET-111 | Screw | None needed. It sits in the cabinet and its fused sense leads already land on TB3. |   |   |   |   |   |   |   |

**Sheet: 2 Errors**

| 2. Channel error |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TS-07 Rev B section 9: root of the sum of the squares of a, b and c, in the units of the measurement. Yellow cells with blue figures are inputs; everything else is calculated. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Input module accuracy (Corvane DS-CX-0426) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Module | Signal | % of reading | % of module full scale | Module full scale |   |   | Module | Sensor type | Module error (±) | Unit |   |   |   |   |   |
| CX-AI8C | mA | 0.05 | 0.02 | 20 |   |   | CX-RTD4 | Pt100, 4-wire | 0.25 | °C |   |   |   |   |   |
| CX-AI4V | V | 0.05 | 0.02 | 10 |   |   | CX-TC4 | Type K, cold junction included | 1.3 | °C |   |   |   |   |   |
| CX-BR4 | mV/V | 0.05 | 0.02 | 4 |   |   | CX-CTR4 | Frequency | 0.02 | % of reading |   |   |   |   |   |
| Pressure, load, position, current and voltage |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Part number | Unit | Sensor full scale | Accuracy, ±% FS | a  Sensor accuracy | Thermal, ±% FS/°C | Largest diff. from 25 °C | b  Thermal effect | Module | Signal at full scale | Signal span, zero to full scale | c  Module error | Combined error (±) | Max error allowed (±) | % of limit used |
| PT-101 | DM4-5000-S4-C | psi | 5000 | 0.25 | 12.5 | 0.01 | 40 | 20 | CX-AI8C | 20 | 16 | 4.375 | 23.9873 | 30 | 0.7996 |
| PT-102 | KP30-3000-S4-MA | psi | 3000 | 0.25 | 7.5 | 0.008 | 40 | 9.6 | CX-AI8C | 20 | 16 | 2.625 | 12.462 | 18 | 0.6923 |
| PT-103 | KP30-0100-S4-MA | psi | 100 | 0.25 | 0.25 | 0.008 | 40 | 0.32 | CX-AI8C | 20 | 16 | 0.0875 | 0.4154 | 0.6 | 0.6923 |
| LC-108 | AS2-3000-M | lbf | 3000 | 0.03 | 0.9 | 0.003 | 20 | 1.8 | CX-BR4 | 3 | 3 | 2.3 | 3.0561 | 6 | 0.5094 |
| ZT-109 | TW2-040-MA | in | 40 | 0.25 | 0.1 | 0.005 | 20 | 0.04 | CX-AI8C | 20 | 16 | 0.035 | 0.1132 | 0.15 | 0.755 |
| IT-110 | LQ-C500 | A | 800 | 0.5 | 4 | 0.02 | 20 | 3.2 | CX-AI4V | 8 | 8 | 0.6 | 5.1575 | 8 | 0.6447 |
| ET-111 | LQ-V150-D | V | 150 | 0.2 | 0.3 | 0.005 | 25 | 0.1875 | CX-AI8C | 20 | 16 | 0.1313 | 0.3773 | 0.6 | 0.6289 |
| Temperature (thermal effect not used, section 9b) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Part number | Unit | Top of normal range | Tolerance floor | Fixed part | Slope per °C |   | a  Sensor tolerance | Module |   |   | c  Module error | Combined error (±) | Max error allowed (±) | % of limit used |
| TE-104 | PR-A4-N4-040 | °C | 80 | 0 | 0.15 | 0.002 |   | 0.31 | CX-RTD4 |   |   | 0.25 | 0.3982 | 0.5 | 0.7965 |
| TE-105 | TK-RU-M6 | °C | 140 | 2.2 | 0 | 0.0075 |   | 2.2 | CX-TC4 |   |   | 1.3 | 2.5554 | 3.5 | 0.7301 |
| TE-106 | TK-RU-M6 | °C | 95 | 2.2 | 0 | 0.0075 |   | 2.2 | CX-TC4 |   |   | 1.3 | 2.5554 | 3.5 | 0.7301 |
| TE-107 | PA-B4-WM | °C | 45 | 0 | 0.3 | 0.005 |   | 0.525 | CX-RTD4 |   |   | 0.25 | 0.5815 | 1 | 0.5815 |
| Speed (counter module error only, section 9) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Part number | Unit | Highest speed recorded | Teeth on wheel | Pulse rate at that speed, Hz | Sensor switching limit, Hz |   |   | Module |   |   | c  Module error | Combined error (±) | Max error allowed (±) | % of limit used |
| ST-112 | NV12-04-PN | rpm | 3600 | 8 | 480 | 1000 |   |   | CX-CTR4 |   |   | 0.72 | 0.72 | 10 | 0.072 |
| c is the module error in signal units (% of reading at the sensor's full-scale signal, plus % of module full scale), divided by the signal span and multiplied by the sensor full scale. A 4-20 mA input error is therefore spread over 16 mA, not 20. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: 2b 24 V loading**

| 2b. 24 V loading |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| TS-07 section 6: every load at datasheet maximum, all on together. No supply or converter above 80% of what it can deliver at 50 °C. |   |   |   |   |   |   |   |   |   |
| Loads on the 24 V supply |   |   |   |   |   |   |   |   |   |
| Load | Part number | Qty | mA each | Total mA | Source |   |   |   |   |
| Chassis, own draw | CX-CH8 | 1 | 420 | 420 | Corvane p.1 |   |   |   |   |
| Current input module | CX-AI8C | 1 | 110 | 110 | Corvane p.1 |   |   |   |   |
| Voltage input module | CX-AI4V | 1 | 80 | 80 | Corvane p.1 |   |   |   |   |
| Thermocouple module | CX-TC4 | 1 | 60 | 60 | Corvane p.2 |   |   |   |   |
| RTD module | CX-RTD4 | 1 | 70 | 70 | Corvane p.2 |   |   |   |   |
| Bridge module | CX-BR4 | 1 | 190 | 190 | Corvane p.2; includes LC-108 excitation |   |   |   |   |
| Counter module | CX-CTR4 | 1 | 80 | 80 | Corvane p.2 |   |   |   |   |
| PT-101 loop | DM4-5000-S4-C | 1 | 20 | 20 | Library |   |   |   |   |
| PT-102 loop | KP30-3000-S4-MA | 1 | 20 | 20 | Library |   |   |   |   |
| PT-103 loop | KP30-0100-S4-MA | 1 | 20 | 20 | Library |   |   |   |   |
| ZT-109 loop | TW2-040-MA | 1 | 20 | 20 | Library |   |   |   |   |
| ET-111 transducer | LQ-V150-D | 1 | 65 | 65 | Lindqvist p.2; includes its output loop |   |   |   |   |
| ST-112 proximity sensor | NV12-04-PN | 1 | 15 | 15 | Library |   |   |   |   |
| IT-110 converter, full-load input | BX-15D-200 | 1 | 290 | 290 | Bexley p.2, counted per 6.4 |   |   |   |   |
| Panel PC | By others | 1 | 1100 | 1100 | TS-07 6.3 |   |   |   |   |
| Network switch | By others | 1 | 300 | 300 | TS-07 6.3 |   |   |   |   |
| Cabinet fan | By others | 1 | 220 | 220 | TS-07 6.3 |   |   |   |   |
| Status beacon | By others | 1 | 180 | 180 | TS-07 6.3 |   |   |   |   |
| Total load |   |   |   | 3260 | 3.26 A |   |   |   |   |
| TE-104 to TE-107 and LC-108 take nothing from the 24 V rail directly: their modules excite them. IT-110 is fed through the converter. |   |   |   |   |   |   |   |   |   |
| Cabinet temperature (°C) | 50 |   |   |   |   |   |   |   |   |
| Highest loading allowed | 0.8 |   |   |   |   |   |   |   |   |
| 24 V supply: chosen part and the ones it was judged against |   |   |   |   |   |   |   |   |   |
| Supply | Rated A | Full rating up to °C | Lost per °C above that | Delivers at cabinet temp., A | Loading | 80% or less? | Cage qty | List USD | Result |
| ST-E120-24 | 5 | 60 | 0.05 | 5 | 0.652 | Yes | 0 | 124 | CHOSEN. Cheapest that passes |
| BX-DR120-24 | 5 | 40 | 0.025 | 3.75 | 0.8693 | NO | 4 | 79 | Four in the cage, but too small once derated |
| BX-DR240-24 | 10 | 40 | 0.025 | 7.5 | 0.4347 | Yes | 0 | 142 | Passes, costs more |
| ST-E240-24 | 10 | 60 | 0.05 | 10 | 0.326 | Yes | 0 | 198 | Passes, costs more |
| ST-E075-24 | 3.2 | 60 | 0.05 | 3.2 | 1.0188 | NO | 1 | 91 | Too small |
| ±15 V converter for IT-110 |   |   |   |   |   |   |   |   |   |
| Start current to work at, A (from tab 1) | 650 |   |   |   |   |   |   |   |   |
| Largest return current, A | 80 |   |   |   |   |   |   |   |   |
| LQ-C500 turns ratio | 5000 |   |   |   |   |   |   |   |   |
| Quiescent current per rail, mA | 28 |   |   |   |   |   |   |   |   |
| +15 V rail at start, mA | 158 |   |   |   |   |   |   |   |   |
| -15 V rail at full return current, mA | 44 |   |   |   |   |   |   |   |   |
| Converter | Rated mA per rail | Full rating up to °C | Input at full load, mA | Worst rail, mA | Loading | 80% or less? | Cage qty | List USD | Result |
| BX-15D-200 | 200 | 60 | 290 | 158 | 0.79 | Yes | 0 | 67 | CHOSEN. Cheapest that passes |
| BX-15D-330 | 330 | 60 | 475 | 158 | 0.4788 | Yes | 0 | 88 | Passes, costs more |
| BX-15D-100 | 100 | 60 | 150 | 158 | 1.58 | NO | 2 | 58 | Two in the cage, but overloaded at pump start |
| Highest start current the chosen converter can carry at 80%, A | 660 |   |   |   |   |   |   |   |   |

**Sheet: 3 Slots and channels**

| 3. Slot and channel assignments |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| CX-CH8 chassis. Slots and channels are numbered from 1, left to right. Temperature modules sit at the far end from the bridge module, as Corvane advises. |   |   |   |   |   |   |   |   |   |   |   |
| Slot map |   |   |   |   |   |   |   |   |   |   |   |
| Slot | Module | Chs | Spare | Signal | One spare or more? |   |   |   |   |   |   |
| 1 | CX-TC4 | 4 | 2 | Type K thermocouple | Yes |   |   |   |   |   |   |
| 2 | CX-RTD4 | 4 | 2 | Pt100, 4-wire | Yes |   |   |   |   |   |   |
| 3 | Empty | - | - | Spare slot, blank cover fitted | - |   |   |   |   |   |   |
| 4 | Empty | - | - | Spare slot, blank cover fitted | - |   |   |   |   |   |   |
| 5 | CX-CTR4 | 4 | 3 | 24 V pulse, PNP | Yes |   |   |   |   |   |   |
| 6 | CX-AI8C | 8 | 3 | 4-20 mA | Yes |   |   |   |   |   |   |
| 7 | CX-AI4V | 4 | 3 | ±10 V | Yes |   |   |   |   |   |   |
| 8 | CX-BR4 | 4 | 3 | Full bridge | Yes |   |   |   |   |   |   |
| Channels |   |   |   |   |   |   |   |   |   |   |   |
| Slot | Module | Ch | Tag | Measurement | Device | Signal | Scaling to enter | Cordset | Powered from | Min. rate, S/s | Connection |
| 1 | CX-TC4 | 1 | TE-105 | Pump motor case temperature | TK-RU-M6 | Type K | Type K | LC-TCK-PUR-10 | Module (passive) | 1 | Extension wire straight to the module terminals, no copper between |
| 1 | CX-TC4 | 2 | TE-106 | Motor controller heat sink temp. | TK-RU-M6 | Type K | Type K | LC-TCK-PUR-05 | Module (passive) | 1 | As TE-105 |
| 1 | CX-TC4 | 3 | Spare |   |   |   |   |   |   |   |   |
| 1 | CX-TC4 | 4 | Spare |   |   |   |   |   |   |   |   |
| 2 | CX-RTD4 | 1 | TE-104 | Tank oil temperature | PR-A4-N4-040 | Pt100, 4-wire | Pt100 | LC-M4S-PUR-10 | Module | 1 | All four conductors through to the module |
| 2 | CX-RTD4 | 2 | TE-107 | Air temperature at the stand | PA-B4-WM | Pt100, 4-wire | Pt100 | LC-M4S-PUR-05 | Module | 1 | As TE-104 |
| 2 | CX-RTD4 | 3 | Spare |   |   |   |   |   |   |   |   |
| 2 | CX-RTD4 | 4 | Spare |   |   |   |   |   |   |   |   |
| 5 | CX-CTR4 | 1 | ST-112 | Pump shaft speed | NV12-04-PN | PNP pulse, NO | 8 pulses per rev, rpm | LC-M4S-PUR-10 | 24 V supply | 10 | 3-wire. Set the gap at 3.0 mm; assured limit is 3.24 mm |
| 5 | CX-CTR4 | 2 | Spare |   |   |   |   |   |   |   |   |
| 5 | CX-CTR4 | 3 | Spare |   |   |   |   |   |   |   |   |
| 5 | CX-CTR4 | 4 | Spare |   |   |   |   |   |   |   |   |
| 6 | CX-AI8C | 1 | PT-101 | Pump outlet pressure | DM4-5000-S4-C | 4-20 mA, 2-wire | 4-20 mA = 0 to 5,000 psi | LC-M4S-PUR-10 | 24 V supply, loop | 2000 | +24 V to transmitter, return to input +, input - to 0 V |
| 6 | CX-AI8C | 2 | PT-102 | Lift cylinder pressure, cap end | KP30-3000-S4-MA | 4-20 mA, 2-wire | 4-20 mA = 0 to 3,000 psi | LC-M4S-PUR-15 | 24 V supply, loop | 2000 | As PT-101 |
| 6 | CX-AI8C | 3 | PT-103 | Return line pressure | KP30-0100-S4-MA | 4-20 mA, 2-wire | 4-20 mA = 0 to 100 psi | LC-M4S-PUR-10 | 24 V supply, loop | 100 | As PT-101 |
| 6 | CX-AI8C | 4 | ZT-109 | Lift cylinder stroke | TW2-040-MA | 4-20 mA, 2-wire | 4-20 mA = 0 to 40 in | LC-M4S-PUR-15 | 24 V supply, loop | 100 | As PT-101 |
| 6 | CX-AI8C | 5 | ET-111 | Battery voltage | LQ-V150-D | 4-20 mA, active | 4-20 mA = 0 to 150 V | None, in cabinet | 24 V supply, own terminals | 100 | Output is powered: straight to input + and -, no 24 V in the loop. Input side from TB3 |
| 6 | CX-AI8C | 6 | Spare |   |   |   |   |   |   |   |   |
| 6 | CX-AI8C | 7 | Spare |   |   |   |   |   |   |   |   |
| 6 | CX-AI8C | 8 | Spare |   |   |   |   |   |   |   |   |
| 7 | CX-AI4V | 1 | IT-110 | Battery current | LQ-C500 | ±8 V | ±8 V = ±800 A, + is discharge | LC-M5S-PUR-05 | BX-15D-200, ±15 V | 2000 | M12-5: 1 +15 V, 2 -15 V, 3 0 V, 4 output, 5 shield. Arrow points from battery to load |
| 7 | CX-AI4V | 2 | Spare |   |   |   |   |   |   |   |   |
| 7 | CX-AI4V | 3 | Spare |   |   |   |   |   |   |   |   |
| 7 | CX-AI4V | 4 | Spare |   |   |   |   |   |   |   |   |
| 8 | CX-BR4 | 1 | LC-108 | Boom tip load | AS2-3000-M | 3 mV/V, full bridge | 3 mV/V = 3,000 lbf (then cal. sheet value) | LC-M8S-PUR-15 | Module, 10 V excitation | 500 | 6-wire, remote sense connected |
| 8 | CX-BR4 | 2 | Spare |   |   |   |   |   |   |   |   |
| 8 | CX-BR4 | 3 | Spare |   |   |   |   |   |   |   |   |
| 8 | CX-BR4 | 4 | Spare |   |   |   |   |   |   |   |   |
| Wiring notes for Andre |   |   |   |   |   |   |   |   |   |   |   |
| 1 | Shields: land them at the chassis end only, on the shield bar under the module. At the device end leave them off. |   |   |   |   |   |   |   |   |   |   |
| 2 | Reference: bond the 24 V supply 0 V to chassis ground. The AI8C channels share one reference and work only within ±10 V of chassis ground. |   |   |   |   |   |   |   |   |   |   |
| 3 | The converter output is isolated and would otherwise float. Tie its 0 V to the AI4V channel 1 low side and to chassis ground at the cabinet. |   |   |   |   |   |   |   |   |   |   |
| 4 | IT-110: power the ±15 V before the battery circuit is live. Lindqvist warns against long periods with current in the cable and the transducer unpowered. |   |   |   |   |   |   |   |   |   |   |
| 5 | Clearances: 50 mm above and below the chassis (266 mm wide), 15 mm each side of the 24 V supply (45 mm wide). |   |   |   |   |   |   |   |   |   |   |
| 6 | Keep sensor cordsets 150 mm clear of the battery cable and cross it at right angles (TL-2607 note 3). |   |   |   |   |   |   |   |   |   |   |
| 7 | The ST-E120-24 input needs a 6 A or 10 A type C breaker (Stannard). Please check the one already on order. |   |   |   |   |   |   |   |   |   |   |
| 8 | Pin numbers are given only where a datasheet in the folder shows them (IT-110). Take the rest from the sheet packed with each device. |   |   |   |   |   |   |   |   |   |   |

**Sheet: 4 Parts list**

| 4. Parts list |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cage count and prices from the library extract pulled 10 Aug 2026. "Buy" is the quantity to order. All parts are status A. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Order date |   | 2026-08-21 |   | Longest lead allowed (weeks) | 5 |   |   |   |   |   |   |   |   |   |   |
| A. Order these (Christine). Quantity to order is in the BUY column. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Part number | Mfr | Description | Used for | In use | Shelf spares | Total needed | In cage | From cage | BUY | List USD each | Buy cost USD | Lead (wk) | Due at dock | Within 5 weeks? |
| 1 | DM4-5000-S4-C | Dunmore | Transmitter, hydraulic, SS diaphragm, 0 to 5,000 psi, 4-20 mA, SAE-4, M12-4 | PT-101 | 1 | 1 | 2 | 0 | 0 | 2 | 212 | 424 | 4 | 2026-09-18 | Yes |
| 2 | KP30-0100-S4-MA | Kelder | Transmitter, thin film, high overload, 0 to 100 psi, 4-20 mA, SAE-4, M12-4 | PT-103 | 1 | 1 | 2 | 1 | 1 | 1 | 256 | 256 | 3 | 2026-09-11 | Yes |
| 3 | PR-A4-N4-040 | Pell | Probe, 316 SS 1/4 in dia, Pt100 class A, 4-wire, 1/4 NPT, 4 in, M12-4 | TE-104 | 1 | 0 | 1 | 0 | 0 | 1 | 94 | 94 | 3 | 2026-09-11 | Yes |
| 4 | AS2-3000-M | Arden | S-beam, alloy steel, tens/comp, 3,000 lbf, 1/2-20 UNF, M12-8 | LC-108 | 1 | 0 | 1 | 0 | 0 | 1 | 398 | 398 | 4 | 2026-09-18 | Yes |
| 5 | TW2-040-MA | Tidewell | Draw-wire, conductive plastic + transmitter, 40 in, 4-20 mA, M12-4 | ZT-109 | 1 | 0 | 1 | 0 | 0 | 1 | 396 | 396 | 4 | 2026-09-18 | Yes |
| 6 | LQ-C500 | Lindqvist | Current transducer, solid core, ±800 A, ±8 V, M12-5 | IT-110 | 1 | 0 | 1 | 0 | 0 | 1 | 274 | 274 | 4 | 2026-09-18 | Yes |
| 7 | LQ-V150-D | Lindqvist | DC voltage transducer, DIN rail, 0 to 150 V, 4-20 mA | ET-111 | 1 | 0 | 1 | 0 | 0 | 1 | 158 | 158 | 3 | 2026-09-11 | Yes |
| 8 | NV12-04-PN | Norvik | Inductive proximity, 3-wire NO, M12x1, 4 mm, non-flush, PNP, M12-4 | ST-112 | 1 | 0 | 1 | 0 | 0 | 1 | 31 | 31 | 1 | 2026-08-28 | Yes |
| 9 | CX-CH8 | Corvane | Chassis, Ethernet, 8 slots | DAQ chassis | 1 | 0 | 1 | 0 | 0 | 1 | 1390 | 1390 | 3 | 2026-09-11 | Yes |
| 10 | CX-AI8C | Corvane | Analog input, 8 ch, ±20 mA, simultaneous | 4-20 mA channels | 1 | 0 | 1 | 0 | 0 | 1 | 640 | 640 | 3 | 2026-09-11 | Yes |
| 11 | CX-AI4V | Corvane | Analog input, 4 ch, ±10 V, simultaneous | IT-110 channel | 1 | 0 | 1 | 0 | 0 | 1 | 455 | 455 | 3 | 2026-09-11 | Yes |
| 12 | CX-RTD4 | Corvane | RTD input, 4 ch, Pt100 | TE-104, TE-107 channels | 1 | 0 | 1 | 0 | 0 | 1 | 420 | 420 | 3 | 2026-09-11 | Yes |
| 13 | CX-BR4 | Corvane | Bridge input, 4 ch, ±4 mV/V | LC-108 channel | 1 | 0 | 1 | 0 | 0 | 1 | 720 | 720 | 4 | 2026-09-18 | Yes |
| 14 | ST-E120-24 | Stannard | DIN supply, wide temperature, 120 W, 24 VDC 5 A, 100-240 VAC in | 24 V supply | 1 | 0 | 1 | 0 | 0 | 1 | 124 | 124 | 2 | 2026-09-04 | Yes |
| 15 | BX-15D-200 | Bexley | DC/DC converter, isolated, ±15 VDC 200 mA per rail | ±15 V for IT-110 | 1 | 0 | 1 | 0 | 0 | 1 | 67 | 67 | 2 | 2026-09-04 | Yes |
| 16 | LC-M4S-PUR-15 | Lattice | Cordset, 4-pole, shielded, PUR, M12-4 F to flying leads, 15 m | PT-102, ZT-109 cables | 2 | 0 | 2 | 1 | 1 | 1 | 48 | 48 | 1 | 2026-08-28 | Yes |
| 17 | LC-M8S-PUR-15 | Lattice | Cordset, 8-pole, shielded, PUR, M12-8 F to flying leads, 15 m | LC-108 cable | 1 | 0 | 1 | 0 | 0 | 1 | 60 | 60 | 1 | 2026-08-28 | Yes |
| B. Nothing to buy: all from the cage (Keoni). Also draw the "From cage" quantities in section A. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Part number | Mfr | Description | Used for | In use | Shelf spares | Total needed | In cage | From cage | BUY | List USD each | Buy cost USD | Lead (wk) | Due at dock | Within 5 weeks? |
| 18 | KP30-3000-S4-MA | Kelder | Transmitter, thin film, high overload, 0 to 3,000 psi, 4-20 mA, SAE-4, M12-4 | PT-102 | 1 | 1 | 2 | 3 | 2 | 0 | 268 | 0 | 3 | - | - |
| 19 | TK-RU-M6 | Pell | Ring thermocouple, M6 hole, type K, ungrounded, mini plug K | TE-105, TE-106 | 2 | 0 | 2 | 4 | 2 | 0 | 27 | 0 | 2 | - | - |
| 20 | PA-B4-WM | Pell | Air probe, vented guard, wall mount, Pt100 class B, 4-wire, M12-4 | TE-107 | 1 | 0 | 1 | 2 | 1 | 0 | 58 | 0 | 2 | - | - |
| 21 | CX-TC4 | Corvane | Thermocouple input, 4 ch | TE-105, TE-106 channels | 1 | 0 | 1 | 1 | 1 | 0 | 390 | 0 | 3 | - | - |
| 22 | CX-CTR4 | Corvane | Counter / frequency, 4 ch, 24 V sinking | ST-112 channel | 1 | 0 | 1 | 1 | 1 | 0 | 345 | 0 | 3 | - | - |
| 23 | LC-M4S-PUR-10 | Lattice | Cordset, 4-pole, shielded, PUR, M12-4 F to flying leads, 10 m | PT-101, PT-103, TE-104, ST-112 cables | 4 | 0 | 4 | 6 | 4 | 0 | 38 | 0 | 1 | - | - |
| 24 | LC-M4S-PUR-05 | Lattice | Cordset, 4-pole, shielded, PUR, M12-4 F to flying leads, 5 m | TE-107 cable | 1 | 0 | 1 | 4 | 1 | 0 | 28 | 0 | 1 | - | - |
| 25 | LC-M5S-PUR-05 | Lattice | Cordset, 5-pole, shielded, PUR, M12-5 F to flying leads, 5 m | IT-110 cable | 1 | 0 | 1 | 2 | 1 | 0 | 32 | 0 | 1 | - | - |
| 26 | LC-TCK-PUR-10 | Lattice | Extension, type K, shielded, PUR, mini jack K to bare wire, 10 m | TE-105 cable | 1 | 0 | 1 | 1 | 1 | 0 | 43 | 0 | 1 | - | - |
| 27 | LC-TCK-PUR-05 | Lattice | Extension, type K, shielded, PUR, mini jack K to bare wire, 5 m | TE-106 cable | 1 | 0 | 1 | 3 | 1 | 0 | 34 | 0 | 1 | - | - |
|   |   |   |   | Totals |   |   |   |   | 17 | 18 | To buy | 5955 |   |   |   |
|   |   |   |   | Selected items not on this list (should be 0) |   |   |   |   |   |   |   | 0 |   |   |   |
| Prices are list, from the July 2026 price file, before freight and tax. The shelf spares are Russell's: one of each pressure transmitter, no others. Blank covers for the two empty slots come with the chassis. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Alternatives checked**

| Alternatives checked |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The library parts that came close, with the same error sum as tab 2. Green rows are the parts chosen. Where several pass, TS-07 8.3 decides. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Part number | Sensor full scale | Sensor error, % FS | Thermal, % FS/°C | Module error, % of sensor FS | Combined error (±) | Limit (±) | Error OK? | Status | Cage qty | Lead (wk) | List USD | Meets every requirement? | What decided it |
| PT-101 | DM4-5000-S4-C | 5000 | 0.25 | 0.01 | 0.0875 | 23.9873 | 30 | Yes | A | 0 | 4 | 212 | Yes | CHOSEN. Lowest list price of the two that pass |
| PT-101 | KP30-5000-S4-MA | 5000 | 0.25 | 0.008 | 0.0875 | 20.7699 | 30 | Yes | A | 1 | 3 | 268 | Yes | Cage has 1 of the 2 needed; list price is higher |
| PT-101 | DM4-7500-S4-C | 7500 | 0.25 | 0.01 | 0.0875 | 35.981 | 30 | NO | A | 0 | 4 | 239 | NO | Error too large |
| PT-101 | DM2-5000-S4-C | 5000 | 0.5 | 0.02 | 0.0875 | 47.3724 | 30 | NO | A | 2 | 2 | 104 | NO | Error too large; 2 ms response |
| PT-101 | KP35-5000-S4-MA | 5000 | 0.1 | 0.004 | 0.0875 | 10.3991 | 30 | Yes | A | 1 | 7 | 585 | NO | 5 ms response, needs 1 ms; 7 weeks |
| PT-101 | KP30-5000-S4-10V | 5000 | 0.25 | 0.008 | 0.07 | 20.6034 | 30 | Yes | A | 2 | 3 | 261 | NO | Built-in fly leads; not a 4-20 mA signal |
| PT-101 | DM4-5000-N4-C | 5000 | 0.25 | 0.01 | 0.0875 | 23.9873 | 30 | Yes | A | 3 | 4 | 205 | NO | 1/4 NPT, port is SAE-4 |
| PT-101 | KP20-5000-S4-MA | 5000 | 0.25 | 0.01 | 0.0875 | 23.9873 | 30 | Yes | O | 2 | 0 | 0 | NO | Obsolete |
| PT-102 | KP30-3000-S4-MA | 3000 | 0.25 | 0.008 | 0.0875 | 12.462 | 18 | Yes | A | 3 | 3 | 268 | Yes | CHOSEN. Cage covers sensor and spare |
| PT-102 | DM4-3000-S4-C | 3000 | 0.25 | 0.01 | 0.0875 | 14.3924 | 18 | Yes | A | 0 | 4 | 212 | Yes | None in the cage |
| PT-102 | DM2-3000-S4-C | 3000 | 0.5 | 0.02 | 0.0875 | 28.4234 | 18 | NO | A | 4 | 2 | 104 | NO | Error too large; 2 ms response |
| PT-102 | KP30-5000-S4-MA | 5000 | 0.25 | 0.008 | 0.0875 | 20.7699 | 18 | NO | A | 1 | 3 | 268 | NO | Error too large on the wider range |
| PT-102 | DM4-3000-N4-C | 3000 | 0.25 | 0.01 | 0.0875 | 14.3924 | 18 | Yes | A | 2 | 4 | 205 | NO | 1/4 NPT, port is SAE-4 |
| PT-102 | KP20-3000-S4-MA | 3000 | 0.25 | 0.01 | 0.0875 | 14.3924 | 18 | Yes | O | 5 | 0 | 0 | NO | Obsolete |
| PT-103 | KP30-0100-S4-MA | 100 | 0.25 | 0.008 | 0.0875 | 0.4154 | 0.6 | Yes | A | 1 | 3 | 256 | Yes | CHOSEN. Only part that passes |
| PT-103 | DM4-0100-S4-C | 100 | 0.25 | 0.01 | 0.0875 | 0.4797 | 0.6 | Yes | A | 2 | 4 | 188 | NO | Proof 200 psi, needs 240 |
| PT-103 | DM4-0200-S4-C | 200 | 0.25 | 0.01 | 0.0875 | 0.9595 | 0.6 | NO | A | 0 | 4 | 188 | NO | Error too large |
| PT-103 | KP30-0200-S4-MA | 200 | 0.25 | 0.008 | 0.0875 | 0.8308 | 0.6 | NO | A | 0 | 3 | 256 | NO | Error too large |
| PT-103 | DM2-0100-S4-C | 100 | 0.5 | 0.02 | 0.0875 | 0.9474 | 0.6 | NO | A | 0 | 2 | 96 | NO | Proof 150 psi; error too large |
| PT-103 | KP35-0100-S4-MA | 100 | 0.1 | 0.004 | 0.0875 | 0.208 | 0.6 | Yes | A | 0 | 7 | 540 | NO | Proof 200 psi; 7 weeks |
| TE-104 | PR-A4-N4-040 |   |   |   |   | 0.3982 | 0.5 | Yes | A | 0 | 3 | 94 | Yes | CHOSEN. Only part that passes |
| TE-104 | PR-B4-N4-040 |   |   |   |   | 0.7433 | 0.5 | NO | A | 2 | 2 | 66 | NO | Error too large |
| TE-104 | PR-B3-N4-040 |   |   |   |   | 0.922 | 0.5 | NO | A | 3 | 2 | 61 | NO | Error too large |
| TE-104 | PR-A4-N4-025 |   |   |   |   | 0.3982 | 0.5 | Yes | A | 1 | 3 | 92 | NO | 2.5 in, stays in the bung |
| TE-104 | PR-A4-N4-060 |   |   |   |   | 0.3982 | 0.5 | Yes | A | 2 | 3 | 97 | NO | 6 in, hits the baffle |
| TE-104 | PR-A4-S6-040 |   |   |   |   | 0.3982 | 0.5 | Yes | A | 0 | 4 | 104 | NO | SAE-6 thread, bung is 1/4 NPT |
| TE-104 | TT-PU-N4-040 |   |   |   |   | 1.6401 | 0.5 | NO | A | 1 | 2 | 48 | NO | Error too large |
| TE-105 | TK-RU-M6 |   |   |   |   | 2.5554 | 3.5 | Yes | A | 4 | 2 | 27 | Yes | CHOSEN. Cage covers TE-105 and TE-106 |
| TE-105 | TK-RG-M6 |   |   |   |   | 2.5554 | 3.5 | Yes | A | 9 | 1 | 19 | NO | Grounded; element must be insulated |
| TE-105 | PS-B4-M6 |   |   |   |   | 1.0308 | 3.5 | Yes | A | 0 | 4 | 71 | NO | Rated to 130 °C, needs 140 |
| TE-105 | TJ-RU-M6 |   |   |   |   | 2.5554 | 3.5 | Yes | N | 2 | 2 | 26 | NO | Status N |
| TE-106 | TK-RU-M6 |   |   |   |   | 2.5554 | 3.5 | Yes | A | 4 | 2 | 27 | Yes | CHOSEN. Cage covers TE-105 and TE-106 |
| TE-106 | PS-B4-M6 |   |   |   |   | 0.8143 | 3.5 | Yes | A | 0 | 4 | 71 | Not proven | None in the cage; insulation from the ring not stated |
| TE-107 | PA-B4-WM |   |   |   |   | 0.5815 | 1 | Yes | A | 2 | 2 | 58 | Yes | CHOSEN. In the cage |
| TE-107 | PA-A4-WM |   |   |   |   | 0.3466 | 1 | Yes | A | 0 | 3 | 83 | Yes | None in the cage |
| TE-107 | PA-B3-WM |   |   |   |   | 0.7973 | 1 | Yes | A | 4 | 2 | 49 | NO | IP54, needs IP65 |
| LC-108 | AS2-3000-M | 3000 | 0.03 | 0.003 | 0.0767 | 3.0561 | 6 | Yes | A | 0 | 4 | 398 | Yes | CHOSEN. Only part that passes |
| LC-108 | AE1-3000-M | 3000 | 0.1 | 0.01 | 0.0767 | 7.0915 | 6 | NO | A | 2 | 2 | 214 | NO | Error too large |
| LC-108 | AS2-3000-L | 3000 | 0.03 | 0.003 | 0.0767 | 3.0561 | 6 | Yes | A | 1 | 4 | 372 | NO | Built-in cable |
| LC-108 | AS2-5000-M | 5000 | 0.03 | 0.003 | 0.0767 | 5.0936 | 6 | Yes | A | 1 | 4 | 425 | NO | 5/8-18 thread, rod is 1/2-20 |
| LC-108 | AP5-5000-M | 5000 | 0.02 | 0.002 | 0.0767 | 4.4378 | 6 | Yes | A | 0 | 6 | 890 | NO | 5/8-18 thread; 6 weeks |
| LC-108 | AS2-2500-M | 2500 | 0.03 | 0.003 | 0.0767 | 2.5468 | 6 | Yes | A | 0 | 4 | 392 | NO | 2,500 lbf, needs 2,800; overload 3,750, needs 4,000 |
| ZT-109 | TW2-040-MA | 40 | 0.25 | 0.005 | 0.0875 | 0.1132 | 0.15 | Yes | A | 0 | 4 | 396 | Yes | CHOSEN. Lowest list price; none of those that pass are in the cage |
| ZT-109 | TW2-050-MA | 50 | 0.25 | 0.005 | 0.0875 | 0.1416 | 0.15 | Yes | A | 0 | 4 | 418 | Yes | Costs more |
| ZT-109 | TL3-040-MA | 40 | 0.2 | 0.01 | 0.0875 | 0.1184 | 0.15 | Yes | A | 0 | 5 | 735 | Yes | Costs more; also needs a reflective target |
| ZT-109 | TW2-080-MA | 80 | 0.25 | 0.005 | 0.0875 | 0.2265 | 0.15 | NO | A | 1 | 4 | 472 | NO | Error too large |
| ZT-109 | TW1-040-MA | 40 | 0.25 | 0.01 | 0.0875 | 0.1328 | 0.15 | Yes | A | 2 | 2 | 214 | NO | 50,000 cycles, needs 120,000; IP54 |
| ZT-109 | TW2-030-MA | 30 | 0.25 | 0.005 | 0.0875 | 0.0849 | 0.15 | Yes | A | 1 | 4 | 378 | NO | 30 in, needs 34 |
| ZT-109 | TM5-036-MA | 36 | 0.05 | 0.003 | 0.0875 | 0.0422 | 0.15 | Yes | A | 0 | 10 | 1140 | NO | Needs the cylinder drilled; 10 weeks |
| IT-110 | LQ-C500 | 800 | 0.5 | 0.02 | 0.075 | 5.1575 | 8 | Yes | A | 0 | 4 | 274 | Yes | CHOSEN. Only part that passes |
| IT-110 | LQ-C1000 | 1500 | 0.5 | 0.02 | 0.07 | 9.6619 | 8 | NO | A | 1 | 4 | 361 | NO | Error too large |
| IT-110 | LQ-C300 | 500 | 0.5 | 0.02 | 0.07 | 3.2206 | 8 | Yes | A | 2 | 4 | 236 | NO | ±500 A, needs 650 |
| IT-110 | LQ-U800 | 800 | 0.5 | 0.02 | 0.0875 | 5.1701 | 8 | Yes | A | 1 | 4 | 295 | NO | Cannot read return current |
| IT-110 | LQ-S800 | 1200 | 2 | 0.05 | 0.07 | 26.846 | 8 | NO | A | 1 | 3 | 172 | NO | Error too large |
| IT-110 | SH-800-50 |   |   |   |   | - | 8 | - | A | 1 | 1 | 52 | NO | Not isolated; IP00 |
| ET-111 | LQ-V150-D | 150 | 0.2 | 0.005 | 0.0875 | 0.3773 | 0.6 | Yes | A | 0 | 3 | 158 | Yes | CHOSEN. Only part that passes |
| ET-111 | LQ-V100-D | 100 | 0.2 | 0.005 | 0.0875 | 0.2516 | 0.6 | Yes | A | 2 | 3 | 158 | NO | Output limits at 105 V, needs 110 |

… (8 more rows in the original file)
