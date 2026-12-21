# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HFS-0512\_RevA.docx

[Open the file](output/HFS-0512_RevA.docx) · Word document, 640 KB

**LK5-MB Main Board, LK5 Terminal Keyboard**

| **Document** | **Revision** | **Date**           | **Status**   |
|--------------|--------------|--------------------|--------------|
| HFS-0512     | A            | September 17, 2026 | For approval |

Table 1 Controlled documents

| **Item**   | **Detail**                                                                                |
|------------|-------------------------------------------------------------------------------------------|
| Author     | Terminal Hardware Engineering                                                             |
| Applies to | LK5-MB at DVT, design data DD-0512 r4. Part numbers 510-0512-01 (US) and 510-0512-02 (UK) |
| Written to | HW-STD-014 Rev F                                                                          |
| Ticket     | HWE-3381                                                                                  |

Table 2 Terms and abbreviations

**Revision history**

| **Rev** | **Date**   | **By**                        | **Change**                                                            |
|---------|------------|-------------------------------|-----------------------------------------------------------------------|
| A       | 2026-09-17 | Terminal Hardware Engineering | First issue, for DVT build. Carries decisions D1 to D14 of DR-0512-03 |

Table 3 Principal components

**Approval**

| **Name**         | **Role**                                | **Signature** | **Date** |
|------------------|-----------------------------------------|---------------|----------|
| Ravi Bryant      | Lead Electrical Engineer                |               |          |
| Emma Stone       | Firmware Lead                           |               |          |
| Hector Perkins   | Mechanical Lead                         |               |          |
| Brian Washington | Manufacturing Test Engineer             |               |          |
| Randy Ortiz      | Compliance Engineer                     |               |          |
| Maria Hollis     | Program Manager, LK5                    |               |          |
| Regina Grant     | Director, Terminal Hardware Engineering |               |          |

Table 4 State entry and exit conditions

**Release**

| **Name**       | **Role**         | **Signature** | **Date** |
|----------------|------------------|---------------|----------|
| Gloria Hussain | Document Control |               |          |

Table 5 Loads and control signals by state

**Contents**

[1 Scope [3](#scope)](#scope)

[2 References and terms [3](#references-and-terms)](#references-and-terms)

[2.1 Controlled documents [3](#controlled-documents)](#controlled-documents)

[2.2 External standards [3](#external-standards)](#external-standards)

[2.3 Terms and abbreviations [4](#terms-and-abbreviations)](#terms-and-abbreviations)

[2.4 Conventions [4](#conventions)](#conventions)

[3 Overview [4](#overview)](#overview)

[4 Operating states [6](#operating-states)](#operating-states)

[4.1 State diagram [6](#state-diagram)](#state-diagram)

[4.2 Entry and exit [6](#entry-and-exit)](#entry-and-exit)

[4.3 What is on in each state [7](#what-is-on-in-each-state)](#what-is-on-in-each-state)

[4.4 Power-up sequence [7](#power-up-sequence)](#power-up-sequence)

[4.5 Source drop sequence [8](#source-drop-sequence)](#source-drop-sequence)

[5 Functional requirements [8](#functional-requirements)](#functional-requirements)

[5.1 Host connection and source detection [8](#host-connection-and-source-detection)](#host-connection-and-source-detection)

[5.2 Keys [9](#keys)](#keys)

[5.3 Backlight [10](#backlight)](#backlight)

[5.4 Sign-on and identity [11](#sign-on-and-identity)](#sign-on-and-identity)

[5.5 Audio [11](#audio)](#audio)

[5.6 Downstream ports [12](#downstream-ports)](#downstream-ports)

[5.7 Source drop [13](#source-drop)](#source-drop)

[5.8 Firmware, debug and self-test [13](#firmware-debug-and-self-test)](#firmware-debug-and-self-test)

[5.9 Fault summary [14](#fault-summary)](#fault-summary)

[6 Interfaces [15](#interfaces)](#interfaces)

[6.1 Connector pinouts [15](#connector-pinouts)](#connector-pinouts)

[6.2 I2C1 bus [16](#i2c1-bus)](#i2c1-bus)

[6.3 USB topology [17](#usb-topology)](#usb-topology)

[6.4 Hub configuration [17](#hub-configuration)](#hub-configuration)

[6.5 HID functions [18](#hid-functions)](#hid-functions)

[6.6 Test UART [18](#test-uart)](#test-uart)

[7 Power [18](#power)](#power)

[7.1 Power tree and rails [18](#power-tree-and-rails)](#power-tree-and-rails)

[7.2 How the budget is worked [19](#how-the-budget-is-worked)](#how-the-budget-is-worked)

[7.3 Power budget by state [20](#power-budget-by-state)](#power-budget-by-state)

[7.4 Backlight limit in the Default class [20](#backlight-limit-in-the-default-class)](#backlight-limit-in-the-default-class)

[8 Mechanical and environmental [21](#mechanical-and-environmental)](#mechanical-and-environmental)

[8.1 Outline and connector locations [21](#outline-and-connector-locations)](#outline-and-connector-locations)

[8.2 Environment, ESD, thermal and reliability [23](#environment-esd-thermal-and-reliability)](#environment-esd-thermal-and-reliability)

[9 Regulatory [23](#regulatory)](#regulatory)

[10 Manufacture and introduction [24](#manufacture-and-introduction)](#manufacture-and-introduction)

[10.1 Build variants [24](#build-variants)](#build-variants)

[10.2 Builds [24](#builds)](#builds)

[10.3 Station order [24](#station-order)](#station-order)

[10.4 Programming and provisioning at S2 [25](#programming-and-provisioning-at-s2)](#programming-and-provisioning-at-s2)

[10.5 Identity EEPROM, U8 [25](#identity-eeprom-u8)](#identity-eeprom-u8)

[10.6 Serial number and label [25](#serial-number-and-label)](#serial-number-and-label)

[10.7 Test access [26](#test-access)](#test-access)

[10.8 Test limits [26](#test-limits)](#test-limits)

[10.9 Functions exercised on every board [27](#functions-exercised-on-every-board)](#functions-exercised-on-every-board)

[10.10 Build-stage status [28](#build-stage-status)](#build-stage-status)

[11 Open items [28](#open-items)](#open-items)

[Appendix A Traceability matrix [30](#appendix-a-traceability-matrix)](#appendix-a-traceability-matrix)

[Appendix B Controller pin assignment, U1 [33](#appendix-b-controller-pin-assignment-u1)](#appendix-b-controller-pin-assignment-u1)

[Appendix C Key map [36](#appendix-c-key-map)](#appendix-c-key-map)

[Appendix D Design review decisions as carried [39](#appendix-d-design-review-decisions-as-carried)](#appendix-d-design-review-decisions-as-carried)

#### Scope

This specification defines what the LK5-MB main board does and how it does it, as the board will be built at DVT. It covers the electronics, the behavior that firmware gives them, the interfaces, power, the board outline, and what is needed to program and test the board.

It is the working reference for firmware, fixture design and the contract manufacturer, Talbrook Electronics. Every figure they need from the product requirements, the review decisions, the design data and the EVT2 measurements is repeated here.

It does not cover:

- the enclosure, key switches and mechanical protection against spills (MD-0512)

- keycap legends and colors (MD-0512-07)

- host software, including the enrollment screens (SRS-2207)

- the internal design of the firmware

#### References and terms

##### Controlled documents

| **Number**   | **Revision**        | **Title**                                             | **Cited as**                       |
|--------------|---------------------|-------------------------------------------------------|------------------------------------|
| PRD-0512     | Rev C, 2026-06-12   | LK5 Product Requirements Document                     | R-nnn                              |
| HW-STD-014   | Rev F, 2025-03-04   | Hardware Functional Specifications                    | HW-STD-014                         |
| DR-0512-03   | Issued 2026-09-04   | LK5-MB DVT Entry Design Review, minutes and decisions | DR-D1 to DR-D14                    |
| DD-0512      | r4, 2026-09-03      | LK5-MB Design Data                                    | DD and sheet name                  |
| TR-0512-EVT2 | Issue 4, 2026-09-04 | LK5-MB EVT2 measurement file                          | TR and sheet name, or TR F1 to F24 |
| MD-0512-03   | Rev D, 2026-08-31   | LK5-MB Board Outline, DVT                             | MD-03                              |
| MD-0512      | See note            | LK5 mechanical drawing set                            |                                    |
| MD-0512-07   | See note            | LK5 legend drawing                                    |                                    |
| SRS-2207     | See note            | LK5 host software requirements                        |                                    |

Table 6 Levels held by resistors while U1 is in reset or not yet programmed

The PRD names MD-0512, MD-0512-07 and SRS-2207 without a revision. Document Control to enter the current revision at release.

Station order, identity data and build quantities in section 10 come from the factory test input of 4 September 2026 (B. Washington), cited as FT.

##### External standards

- USB 2.0 Specification; USB Type-C Cable and Connector Specification

- USB HID Class Definition, HID Usage Tables, USB Audio Class 1.0

- FCC Part 15 Subpart B; ICES-003; EN 55032; EN 55035

- IEC/UL 62368-1

- IEC 61000-4-2 (ESD)

- EU RoHS, UK RoHS, REACH

- Telcordia SR-332

##### Terms and abbreviations

| **Term**                       | **Meaning**                                                                                                     |
|--------------------------------|-----------------------------------------------------------------------------------------------------------------|
| Default class                  | Source offering USB Default current. Board limit 500 mA                                                         |
| 1.5 A class                    | Source offering 1.5 A or 3.0 A. Both are treated the same (DR-D4). Board limit 1.5 A                            |
| Source drop                    | The host lowers its offer from 1.5 A or 3.0 A to Default while the board is running                             |
| Requested level, applied level | Backlight level last asked for by the host; level actually driven. They differ only when the Default limit acts |
| S1 to S4                       | Factory stations                                                                                                |
| DNP, NC                        | On the layout but not fitted; no connection                                                                     |
| CC                             | Type-C configuration channel                                                                                    |
| CRC                            | Cyclic redundancy check                                                                                         |
| EUI-48                         | 48-bit factory-unique identifier                                                                                |
| FPC                            | Flexible printed circuit                                                                                        |
| FS, HS                         | USB full speed, 12 Mb/s; high speed, 480 Mb/s                                                                   |
| HID                            | USB human interface device class                                                                                |
| OVP, UVLO                      | Overvoltage protection; undervoltage lockout                                                                    |
| RDP                            | Read-out protection of U1. Level 2 closes debug access permanently                                              |
| SWD                            | Serial wire debug                                                                                               |
| TRRS, CTIA                     | Four-contact audio plug; its wiring order: left, right, ground, microphone                                      |
| TVS                            | Transient voltage suppressor                                                                                    |

Table 7 Power-up sequence

##### Conventions

- Requirements are numbered HFS-nnn and appear only in tables headed Requirement. Text outside those tables explains and does not add requirements.

- **Ver.** is the verification method: T test, A analysis, I inspection, D demonstration.

- **Derived** in the Source column marks a requirement written here to make a sourced one workable. No source states it in those words. Approvers should look at these first.

- Decisions are cited as DR-D1 to DR-D14, so that decision D14 is not confused with the diode TVS D14. EVT2 test results are cited as TR F1 to TR F24, so that they are not confused with function keys.

- Signal names are those of DD-0512 r4. A \# suffix means active low.

#### Overview

LK5-MB is the single board in the LK5 keyboard: 440.0 x 168.0 mm, four layers, carrying the key switches, the controller and every connector. One USB Type-C connection to the host supplies all power and carries all data. Figure 1 shows the board.

The host sees a compound USB device. Hub U2 serves two fixed internal devices, the controller U1 and the audio codec U3, and two user ports, J3 and J4. U1 scans the keys, detects how much current the host offers, and controls every switched load on the board. Two build variants share the one design: US with 116 keys and UK with 117.

| **Ref**   | **Function**                                                                                                                                         | **Part**                   | **Supply** | **DVT** |
|-----------|------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------|------------|---------|
| U1        | Controller. Key scan, HID, source detection, power control. 8 MHz crystal Y1. Runs at 168 MHz active. User settings kept in an internal flash sector | STM32F429VIT6              | 3V3        | Fitted  |
| U2        | USB 2.0 hub, 4-port, individual port power and overcurrent. 24 MHz crystal Y2                                                                        | USB2514B                   | 3V3        | Fitted  |
| U3        | USB audio codec, full-speed, stereo out / mono mic in. 6 MHz crystal Y3                                                                              | PCM2912A                   | 5V_SYS     | Fitted  |
| U4        | Input eFuse with current monitor, auto-retry, soft start. Limit 1.65 A ±8%. UVLO 4.25 V rising / 3.95 V falling. OVP 5.9 V                           | TPS25940A                  | VBUS_IN    | Fitted  |
| U5        | 3.3 V buck converter, 2 A, 1.5 MHz, power good                                                                                                       | TLV62569P                  | 5V_SYS     | Fitted  |
| U6        | Dual downstream port switch, active-high enables. Limit per port 0.56 A min / 0.65 A nom / 0.74 A max. Fault outputs open drain                      | TPS2561A                   | 5V_SYS     | Fitted  |
| U7        | Secure element, device identity (ECC P-256)                                                                                                          | ATECC608B                  | 3V3        | Fitted  |
| U8        | Identity EEPROM, 2 Kbit with EUI-48                                                                                                                  | 24AA02E48                  | 3V3        | Fitted  |
| U9        | Load switch for 3V3_SW                                                                                                                               | TPS22918                   | 3V3        | Fitted  |
| U10       | Mono class-D speaker amplifier, gain set for 0.5 W into 8 ohm                                                                                        | TPA2005D1                  | 5V_SYS     | Fitted  |
| U11       | Analog switch in microphone path. Open when MIC_MUTE high                                                                                            | TS5A3167                   | 3V3        | Fitted  |
| U12       | Ambient light sensor                                                                                                                                 | VEML7700                   | 3V3        | DNP     |
| U13       | Backlight LED driver, constant current, PWM input, fault output                                                                                      | 510-LEDDRV-07 (house part) | 5V_SYS     | Fitted  |
| U14       | Dual AND gate. Port enable = hub PRTPWR3/4 AND DN_PWR_EN                                                                                             | SN74LVC2G08                | 3V3        | Fitted  |
| MOD1      | Fingerprint module, capacitive, match in module, up to 10 templates. Connects at J2                                                                  | Veridian Touch VT-210      | 3V3_SW     | Fitted  |
| D1-D6     | ESD arrays on USB data pairs, CC1, CC2                                                                                                               | TPD4E05U06                 | –          | Fitted  |
| D14       | TVS array at J2                                                                                                                                      | TPD4E05U06                 | –          | Fitted  |
| L5, L6    | Common-mode chokes, J3 and J4 data pairs, 90 ohm at 100 MHz                                                                                          | DLW21SN900                 | –          | Fitted  |
| C1        | Bulk capacitor at VBUS_IN ahead of U4, 4.7 µF                                                                                                        | –                          | VBUS_IN    | Fitted  |
| C61, C62  | Downstream port bulk capacitors, 120 µF each, after U6                                                                                               | –                          | VBUS_DN1/2 | Fitted  |
| R5, R6    | CC1 and CC2 pull-down Rd, 5.1 kohm 1%                                                                                                                | –                          | –          | Fitted  |
| R88       | LAYOUT_SEL strap to GND                                                                                                                              | –                          | –          | UK only |
| D201-D317 | One diode per key position, anode to column, cathode to row                                                                                          | 1N4148WT                   | –          | Fitted  |

Table 8 Source drop sequence

(picture: Block diagram. J1 connects the host to hub U2. Hub port 1 is controller U1, port 2 is audio codec U3, ports 3 and 4 are J3 and J4 through chokes L5 and L6. U1 runs the key matrix, backlight, indicators, fingerprint module, secure element and EEPROM.)

Figure 1 LK5-MB block diagram

#### Operating states

##### State diagram

The board is always in one of the states in Figure 2. Source drop is a short sequence rather than a resting state; its steps are in Table 8.

(picture: State diagram. Off, Start-up, Before configuration, Run-Default, Run-1.5A, Source drop and Suspend with the events that move between them.)

Figure 2 LK5-MB operating states

##### Entry and exit

| **State**            | **Entered when**                                   | **Left when**                                                                                                | **J1 limit**                                      |
|----------------------|----------------------------------------------------|--------------------------------------------------------------------------------------------------------------|---------------------------------------------------|
| Off                  | VBUS_IN below 3.95 V (U4 UVLO falling)             | VBUS_IN above 4.25 V (U4 UVLO rising)                                                                        | –                                                 |
| Start-up             | VBUS_IN above 4.25 V, or any reset of U1           | USB_ATTACH is written to U2                                                                                  | 100 mA                                            |
| Before configuration | USB_ATTACH written; also after a source drop       | Host configures U1; HUB_SUSP high                                                                            | 100 mA                                            |
| Run-Default          | Host configures U1 and the class is Default        | HUB_SUSP high                                                                                                | 500 mA                                            |
| Run-1.5A             | Host configures U1 and the class is 1.5 A          | HUB_SUSP high; CC below the 1.5 A threshold for 15 ms                                                        | 1,500 mA                                          |
| Source drop          | CC below the 1.5 A threshold for 15 ms in Run-1.5A | Re-attached with the bus-powered image; goes to Before configuration                                         | 500 mA from 60 ms after the drop                  |
| Suspend              | HUB_SUSP high                                      | Host resumes the bus, a key is pressed, or a device on J3 or J4 wakes the host. Returns to the state it left | 2.5 mA, including 0.5 mA for each downstream port |

Table 9 Requirements: operating states

USB 2.0 section 7.1.7.6 gives a device 10 ms from loss of bus activity to reach suspend current. HUB_SUSP goes high only after the hub has itself seen the idle bus, so U1 has less than that.

A bus reset from the host returns any running state to Before configuration.

##### What is on in each state

| **Item**             | **Off** | **Start-up**             | **Before config.**                 | **Run-Default** | **Run-1.5A**       | **Suspend**                            |
|----------------------|---------|--------------------------|------------------------------------|-----------------|--------------------|----------------------------------------|
| 5V_SYS, 3V3          | Off     | On                       | On                                 | On              | On                 | On                                     |
| U1                   | Off     | Booting                  | Active                             | Active          | Active             | Clocks stopped, waits for an interrupt |
| U2 hub, HUB_RST#     | Off     | Low, then high at step 6 | High                               | High            | High               | High, hub suspended                    |
| 3V3_SW, SW3V3_EN     | Off     | Off, low                 | Off, low                           | On, high        | On, high           | Off, low                               |
| MOD1, all indicators | Off     | Off                      | Off                                | On              | On                 | Off                                    |
| Key scan             | Off     | Off                      | On                                 | On              | On                 | Off. Columns high, any row wakes U1    |
| Backlight, BL_EN     | Off     | Off, low                 | Off, low                           | Up to 50%       | Up to 100%         | Off, low                               |
| U3 codec, headset    | Off     | Idle                     | Idle                               | On              | On                 | Suspended                              |
| Speaker, SPK_SD#     | Off     | Off, low                 | Off, low                           | Off, low        | High if no headset | Off, low                               |
| MIC_MUTE             | –       | High, muted              | High, muted                        | User setting    | User setting       | High, setting stored                   |
| DN_PWR_EN            | Off     | Low                      | High                               | High            | High               | High                                   |
| J3 and J4 power      | Off     | Off                      | Off until the host turns a port on | On, 100 mA each | On, 500 mA each    | On, 0.5 mA each allowed                |
| U7, U8               | Off     | On, idle                 | On, idle                           | On              | On                 | On, idle                               |

Table 10 Source class by voltage on the active CC pin

LED_MIC is supplied from 3V3_SW, so it is dark in Start-up, Before configuration and Suspend although the microphone is muted. It shows the true state of MIC_MUTE whenever 3V3_SW is on.

| **Net**       | **Level** | **Effect**                          |
|---------------|-----------|-------------------------------------|
| HUB_RST#      | Low       | Hub in reset, nothing on the bus    |
| DN_PWR_EN     | Low       | J3 and J4 off                       |
| SW3V3_EN      | Low       | 3V3_SW off; MOD1 and indicators off |
| BL_EN, BL_PWM | Low       | Backlight off                       |
| SPK_SD#       | Low       | Speaker amplifier off               |
| MIC_MUTE      | High      | Microphone muted                    |
| FP_RST#       | Low       | Fingerprint module held in reset    |

Table 11 Requirements: host connection and source detection

##### Power-up sequence

The steps run one after the other. Time zero is VBUS_IN rising through 4.25 V. The worst case is the sum of the step maxima from TR Power_up.

| **Step** | **Event**                                                                     | **Typical, ms** | **Maximum, ms** | **Cumulative maximum, ms** |
|----------|-------------------------------------------------------------------------------|-----------------|-----------------|----------------------------|
| 1        | VBUS_IN above 4.25 V to 5V_SYS above 4.0 V                                    | 5.1             | 6.2             | 6.2                        |
| 2        | 5V_SYS to 3V3 in regulation, U5 power good                                    | 1.3             | 1.8             | 8.0                        |
| 3        | Power good to NRST high                                                       | 9.8             | 10.4            | 18.4                       |
| 4        | Bootloader checks the signature of the active bank and starts the application | 228             | 236.0           | 254.4                      |
| 5        | Source class stable on CC                                                     | 120             | 120.0           | 374.4                      |
| 6        | HUB_RST# high, configuration image loaded                                     | 19              | 21.0            | 395.4                      |
| 7        | USB_ATTACH written to upstream pull-up seen at J1                             | 0.6             | 1.0             | 396.4                      |

Table 12 Key latency, worst case

The board attaches no later than **396.4 ms** (typical 383.8 ms) against the 1.0 s limit of R-003. On EVT2 keys were usable at the Windows 11 sign-on screen 1,810 ms after VBUS valid at worst, against the 2.5 s limit.

3V3_SW is not part of this sequence. U1 takes SW3V3_EN high when the host configures it, and MOD1 is ready 48 ms later at most (42 ms typical).

##### Source drop sequence

| **Step** | **Event**                                                                                           | **Maximum, ms** | **Cumulative maximum, ms** | **Measured on EVT2**                                                 |
|----------|-----------------------------------------------------------------------------------------------------|-----------------|----------------------------|----------------------------------------------------------------------|
| 1        | CC below the 1.5 A threshold; the drop counts once seen for 15 ms                                   | 15              | 15                         | –                                                                    |
| 2        | DN_PWR_EN low, SPK_SD# low, applied backlight level to 50% or less. Current at J1 is 500 mA or less | 45              | 60                         | 38 ms typical, 44 ms worst, from the drop                            |
| 3        | Hub reset: HUB_RST# low, then high                                                                  | No limit set    | –                          | Steps 3 to 6 together: re-attach complete 1.9 s typical, 2.1 s worst |
| 4        | Bus-powered image loaded                                                                            | No limit set    | –                          | as step 3                                                            |
| 5        | USB_ATTACH written, board re-attaches                                                               | No limit set    | –                          | as step 3                                                            |
| 6        | DN_PWR_EN high                                                                                      | No limit set    | –                          | as step 3                                                            |

Table 13 Requirements: keys

The keyboard is absent from the host during steps 3 to 5. DR-D6 accepts this, with 2.1 s the worst seen on EVT2. It sets no limit.

| **No.** | **Requirement**                                                                          | **Source**                     | **Ver.** |
|---------|------------------------------------------------------------------------------------------|--------------------------------|----------|
| HFS-100 | In each operating state the loads and control signals shall be as shown in Table 5.      | DR-D10; R-061; R-062; DD Rails | T        |
| HFS-101 | While U1 is in reset each net in Table 6 shall be at the level shown.                    | DD U1_Pins                     | T        |
| HFS-102 | U1 shall take SW3V3_EN high only after the host has configured it.                       | TR Power_up; R-061             | T        |
| HFS-103 | U1 shall enter Suspend when HUB_SUSP goes high.                                          | DD U1_Pins; R-062              | T        |
| HFS-104 | In Suspend the 3V3_SW rail shall be off.                                                 | DR-D10; R-062                  | T        |
| HFS-105 | In Suspend U1 shall hold all 16 KB_COL lines high.                                       | DR-D10; R-063                  | T        |
| HFS-106 | Any key press in Suspend shall wake the host.                                            | R-063; DR-D10                  | T        |
| HFS-107 | A finger on MOD1 in Suspend shall not wake the host.                                     | DR-D10                         | T        |
| HFS-108 | In Suspend VBUS_DN1 and VBUS_DN2 shall stay on if they were on when Suspend was entered. | DR-D10                         | T        |
| HFS-109 | A wake request from a device on J3 or J4 shall be passed to the host.                    | DR-D10                         | T        |
| HFS-110 | In Suspend U1 shall hold FP_CS#, FP_SCK, FP_MOSI and FP_RST# low.                        | Derived from DR-D10; R-062     | T        |

Table 14 Requirements: backlight

HFS-110 keeps U1 from feeding current into the unpowered module through its inputs. Suspend current was 3.9 mA on EVT1 when the module stayed powered (TR Issues, 1).

Key wake works only if the host has enabled remote wake-up for the keyboard.

#### Functional requirements

##### Host connection and source detection

J1 presents Rd (5.1 kohm) on both CC pins. U1 reads the two pins as CC1_SNS and CC2_SNS and classes the source from the active pin, which is the one pulled up through the cable. Through the Type-C to Type-A cable the source reads as Default. There is no USB Power Delivery.

| **Voltage on active CC pin** | **Host is offering** | **Class used by the board** |
|------------------------------|----------------------|-----------------------------|
| Above 1.23 V                 | 3.0 A                | 1.5 A                       |
| Above 0.66 V, up to 1.23 V   | 1.5 A                | 1.5 A                       |
| Above 0.20 V, up to 0.66 V   | USB Default          | Default                     |
| 0.20 V or less on both pins  | Not defined by DR-D4 | See OI-14                   |

Table 15 Requirements: sign-on and identity

| **No.** | **Requirement**                                                                                                                             | **Source**           | **Ver.** |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------|----------------------|----------|
| HFS-120 | The board shall connect to the host through one USB Type-C receptacle, J1.                                                                  | R-001; DD Connectors | I        |
| HFS-121 | The upstream port shall operate at USB 2.0 High-Speed.                                                                                      | R-001                | T        |
| HFS-122 | The board shall operate from a Type-C host port with no external power adapter.                                                             | R-002                | D        |
| HFS-123 | The board shall operate from a Type-A host port through the supplied Type-C to Type-A cable with no external power adapter.                 | R-002                | D        |
| HFS-124 | The upstream pull-up shall be present at J1 no later than 1.0 s after VBUS_IN rises through 4.25 V.                                         | R-003                | T        |
| HFS-125 | Keys shall be usable at the Windows sign-on screen no later than 2.5 s after VBUS_IN rises through 4.25 V.                                  | R-003                | T        |
| HFS-126 | U1 shall operate as a HID boot-protocol keyboard in UEFI setup and pre-boot environments.                                                   | R-004                | D        |
| HFS-127 | Keys shall work with the operating system HID class driver and no Lorrimer driver.                                                          | R-005                | D        |
| HFS-128 | Audio shall work with the operating system USB audio class driver and no Lorrimer driver.                                                   | R-005                | D        |
| HFS-130 | U1 shall read the voltage on both CC1_SNS and CC2_SNS.                                                                                      | DR-D4                | T        |
| HFS-131 | U1 shall set the source class from the active CC pin as shown in Table 10.                                                                  | DR-D4; R-061         | T        |
| HFS-132 | At attach U1 shall set the class only after the reading has been stable for at least 120 ms.                                                | DR-D4                | T        |
| HFS-133 | U1 shall treat a 3.0 A source exactly as a 1.5 A source.                                                                                    | DR-D4                | T        |
| HFS-134 | U1 shall ignore an increase in the source offer until the next attach.                                                                      | DR-D4                | T        |
| HFS-135 | The board shall not use USB Power Delivery.                                                                                                 | DR-D4                | I        |
| HFS-136 | After a hub reset that is not part of the source drop sequence, U1 shall read the source class again before it loads a configuration image. | TR Issues, 10        | T        |

Table 16 Requirements: audio

**Fault behavior.** If VBUS_IN falls below 3.95 V the board turns off and starts again from step 1 when VBUS_IN passes 4.25 V. In the source drop sequence the bus-powered image is always loaded, whatever CC then reads; the class stays Default until the next attach (DR-D4, DR-D6).

##### Keys

The keys form a matrix of 16 columns and 8 rows with one diode at each position, so any combination of keys can be read without ghosts. U1 drives one column high at a time and reads the rows. Appendix C gives the position and usage of every key.

| **Step** | **Event**                       | **Maximum, ms** | **Cumulative maximum, ms** |
|----------|---------------------------------|-----------------|----------------------------|
| 1        | Contact settled to first sample | 1.0             | 1.0                        |
| 2        | Four more samples at 1 ms       | 4.0             | 5.0                        |
| 3        | Report built                    | 0.3             | 5.3                        |
| 4        | USB interrupt interval          | 1.0             | 6.3                        |

Table 17 Requirements: downstream ports

The computed worst case is 6.3 ms against the 8 ms limit. The worst of 1,000 presses on EVT2 was 6.1 ms and the mean 5.2 ms (TR F1).

| **No.** | **Requirement**                                                                                                         | **Source**                      | **Ver.** |
|---------|-------------------------------------------------------------------------------------------------------------------------|---------------------------------|----------|
| HFS-150 | One board design shall support the US ANSI layout with 116 keys and the UK ISO layout with 117 keys.                    | R-010                           | I        |
| HFS-151 | U1 shall take the layout from LAYOUT_SEL, high for US and low for UK.                                                   | R-010; DD U1_Pins               | T        |
| HFS-152 | Each key shall be reported with the usage page and usage given in Table 62.                                             | R-010; DD Key_Matrix            | T        |
| HFS-153 | SW61 shall be reported as usage 0x31 on a US board and 0x32 on a UK board.                                              | R-010; DD Key_Matrix            | T        |
| HFS-154 | The twelve dedicated terminal keys, SW1 to SW12, shall be reported on usage page 0xFF5A or 0x0C and never on page 0x07. | R-015; DD Key_Matrix            | T        |
| HFS-155 | U1 shall scan the full key matrix at 1 kHz ±1%.                                                                         | DR-D7; R-011. Tolerance derived | T        |
| HFS-156 | A key shall change state only after five identical consecutive samples, on make and on break.                           | DR-D7; R-013                    | T        |
| HFS-157 | Key latency, from settled contact closure to the report being taken by the host, shall be no more than 8 ms.            | R-011                           | T        |
| HFS-158 | Every pressed key shall be reported, whatever number of other keys is held.                                             | R-012                           | T        |

… (the rest is in the original file)
