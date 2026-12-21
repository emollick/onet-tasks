# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 61-8840-02\_board\_envelope.dxf

[Open the file](inputs/61-8840-02_board_envelope.dxf) · CAD drawing (DXF), 48 KB

```
Drawing with 38 objects on the layers 0, Defpoints, BOARD, HOLES, ZONE_H45, ZONE_H22, BARRIER, WALL, KEEPOUT, NOTES, DIM
Text in the drawing:
ZONE A  96 x 64
max part height 45
ZONE B  supply side
max part height 22
ZONE B
max part height 22
ZONE C
output and frame
max part height 22
8.0 BARRIER. Converter and coupler may bridge
WALL-MOUNT STRIP, TO-247 and TO-264 tabs, height 28
J1 inlet, panel, left side
J2 outlet, panel, right side
PCU-27 BOARD ENVELOPE      DRG 61-8840-02  ISSUE B      O. NELSON   25 SEP 2026      DIMENSIONS IN mm, COMPONENT SIDE
1. Heights are from the component side and include the part, its strap and its solder stand-off. Allow 2.0 for strap and stand-off together.
2. Parts lie wholly inside their zone. Electrolytic cans stand upright, 2.0 minimum between cans at nominal diameter.
3. The housing is an existing die casting (PCU-14). The lid pocket over Zone A is the only deep part of it.
4. Solder side: parts up to 3.0 high, not under Zone A.
5. Frame connection at hole (228.4, 5) only.
```

## KRS-ICD-0619\_LDVR-6\_interface.docx

[Open the file](inputs/KRS-ICD-0619_LDVR-6_interface.docx) · Word document, 40 KB

Document KRS-ICD-0619, Issue 4, 21 September 2026. Customer contact: Tuan Foster, Onboard Systems, Allegheny & Tidewater Railway.

#### 1 Equipment

The LDVR-6 is a locomotive digital video recorder with four camera heads, one crash-hardened memory, one LTE/5G modem and a GNSS receiver. It takes a regulated 24 V supply and one status line from a customer-furnished power conditioning unit (PCU). It has no internal battery.

The recorder needs to record through engine starting. A false shutdown costs about 95 seconds of video while the unit closes its files, waits, and boots.

#### 2 24 V input

| **Parameter**                      | **Min** | **Typ** | **Max** | **Unit** | **Notes**                                                         |
|------------------------------------|---------|---------|---------|----------|-------------------------------------------------------------------|
| Input voltage at connector         | 21.6    | 24.0    | 26.4    | V        | Below 21.6 V the memory controller resets at once                 |
| Input power, recording             |         | 17.9    | see 2.1 | W        | Typical is daytime, modem idle, 25 °C                             |
| Input capacitance                  |         | 330     | 400     | µF       |                                                                   |
| Ripple and noise                   |         |         | 240     | mV p-p   | 20 MHz bandwidth                                                  |
| Time from rack power to 24 V valid |         |         | 5.0     | s        | Longer than this is logged as a power fault by the event recorder |

##### 2.1 Power by load

The loads are independent and can coincide. At night on a main line they usually do.

| **Load**               | **Typ, W** | **Max, W** | **Remarks**                                                     |
|------------------------|------------|------------|-----------------------------------------------------------------|
| Recorder core and GNSS | 8.1        | 9.5        |                                                                 |
| Crash-hardened memory  | 1.9        | 3.2        | Max while sealing a block                                       |
| Camera heads, 4 off    | 4.4        | 6.4        | 1.6 W each, max with heater foil on                             |
| Infrared illuminators  | 0.0        | 3.5        | Below 10 lux. Switched by the camera heads, no external control |
| LTE/5G modem           | 3.5        | 5.0        | Max is the highest one-second average                           |

Input current is not inrush-limited. The LDVR-6 behaves as a constant-power load down to 21.6 V.

#### 3 PWR_GOOD status line

PWR_GOOD tells the recorder that its supply will continue. The PCU closes the line to 24V RTN when input power is good and opens it when power is going to fail. An open line, a broken wire or an unplugged connector all read as failing.

| **Parameter**             | **Value**                                |
|---------------------------|------------------------------------------|
| Pull-up inside LDVR-6     | 10 kohm ±5 % to 3.3 V ±5 %               |
| Low level, power good     | 0.4 V maximum at the LDVR-6 connector    |
| High level, power failing | 2.3 V minimum. PCU leakage 20 µA maximum |
| Input filter              | 50 µs                                    |
| Reference                 | 24V RTN                                  |

The action is not reversible. Once the line has been open for longer than the filter time the recorder closes its files and restarts, even if the line closes again.

##### 3.1 Shutdown sequence

| **Time after PWR_GOOD opens** | **LDVR-6 state**                                                          | **Maximum input power** |
|-------------------------------|---------------------------------------------------------------------------|-------------------------|
| 0 to 15 ms                    | Loads still on, camera and modem stop requested                           | As section 2.1          |
| 15 ms to 100 ms               | Cameras, illuminators and modem off. Open blocks sealed and index written | 8.0 W                   |
| 100 ms                        | File system clean. Supply may be removed                                  | 8.0 W until removed     |

The 24 V input shall stay within section 2 limits from 0 to 100 ms. If it doesn't, the open block is lost and the memory is rebuilt at the next start, which takes between four and eleven minutes.

#### 4 Connector

M12-style circular, 6 way, A-coded, on the PCU (female) side:

| **Pin** | **Signal** | **Remarks**           |
|---------|------------|-----------------------|
| 1       | 24V        | Paralleled with pin 2 |
| 2       | 24V        |                       |
| 3       | 24V RTN    | Paralleled with pin 4 |
| 4       | 24V RTN    |                       |
| 5       | PWR_GOOD   |                       |
| 6       | SHIELD     | Cable braid           |

#### 5 Mechanical and electrical installation

The LDVR-6 is bolted to the electrical locker wall with four M6 studs. Paint is removed under at least two of the studs to give an antenna ground plane.

Inside the unit, 24V RTN, the antenna connector shells, the connector shield pins and the die-cast housing are one node. This can't be changed in the field: the radio approval was granted with that arrangement. Do not fit isolating washers.

Cable length from PCU to LDVR-6: 3 m maximum, 18 AWG for pins 1 to 4.

#### 6 Environment

-40 °C to +70 °C operating, 10 g shock, IP65 with mated connectors.

#### Change record

| **Issue** | **Date**    | **Change**                                                    |
|-----------|-------------|---------------------------------------------------------------|
| 1         | 8 May 2025  | First issue                                                   |
| 2         | 30 Sep 2025 | Illuminator power added. Connector pin 6 assigned             |
| 3         | 12 Mar 2026 | PWR_GOOD made irreversible after field trials on GP38-2 units |
| 4         | 21 Sep 2026 | Shutdown time fixed at 100 ms for production firmware         |

## LE-QPL-27\_issue11.xlsx

[Open the file](inputs/LE-QPL-27_issue11.xlsx) · Excel workbook, 14 KB

**Sheet: Read first**

- Allegheny &amp; Tidewater Railway, Locomotive Electronics
- Qualified Parts List, PCU series. LE-QPL-27, issue 11, 28 September 2026. O. Spencer
- Status A: approved, stocked or on blanket order. Status R: approved for repair of existing units only.
- Price is each at 500 units. Lead time is in weeks from order.
- Electrical limits are in the PCU-27 Component Data Book where a part has an entry there.
- Chip resistors and small ceramics are ordered by value. Use the stock number pattern on the Passives sheet.
- A part which is not on this list needs a qualification of its own, 26 weeks.

**Sheet: Converters**

| Stock no. | Part number | Manufacturer | Description | Package | Status | Price, \$ | Lead, wk |
|---|---|---|---|---|---|---|---|
| 27-1104-01 | ARX50-048S24 | Arrowell Power | Converter, isolated, 43 to 160 V in, 24 V 50 W | Half brick | A | 118.4 | 10 |
| 27-1104-02 | ARX50-072S24 | Arrowell Power | Converter, isolated, 25 to 110 V in, 24 V 50 W | Half brick | A | 121.75 | 10 |
| 27-1104-03 | ARX50-036S24 | Arrowell Power | Converter, isolated, 18 to 75 V in, 24 V 50 W | Half brick | A | 109.2 | 8 |
| 27-1131-01 | ARU20-110S24 | Arrowell Power | Converter, isolated, 14 to 160 V in, 24 V 20 W | Half brick | A | 97.6 | 12 |
| 27-1150-04 | NBX60-072 | Arrowell Power | Converter, buck, 26 to 112 V in, 24 V 60 W | Half brick | A | 46.3 | 6 |
| 27-1099-02 | ARH30-074S12 | Arrowell Power | Converter, isolated, 45 to 100 V in, 12 V 30 W. PCU-14 spares | Quarter brick | R | 88 | 20 |

**Sheet: Semiconductors**

| Stock no. | Part number | Manufacturer | Description | Package | Status | Price, \$ | Lead, wk |
|---|---|---|---|---|---|---|---|
| 31-4810-01 | HS4810 | Halden Devices | Inrush and surge controller, 9 to 250 V | SO-16W HV | A | 6.85 | 14 |
| 31-0140-01 | VS140 | Halden Devices | Voltage supervisor, 4 to 140 V, open drain | SOT-23-6 | A | 1.92 | 9 |
| 32-8625-01 | NTX 86N25T | Norwick Semiconductor | MOSFET, N, 250 V, 29 mohm | TO-264 | A | 7.1 | 8 |
| 32-8830-01 | NPX 88N30P | Norwick Semiconductor | MOSFET, N, 300 V, 40 mohm | TO-264 | A | 9.35 | 12 |
| 32-9030-01 | NLX 90N30L | Norwick Semiconductor | MOSFET, N, 300 V, 45 mohm, linear-mode | TO-264 | A | 21.6 | 16 |
| 32-4760-01 | SJX 47N60 | Norwick Semiconductor | MOSFET, N, 600 V, 70 mohm | TO-247 | A | 6.4 | 8 |
| 32-4025-01 | NPX 40P25 | Norwick Semiconductor | MOSFET, P, -250 V, 95 mohm | TO-264 | A | 12.8 | 12 |
| 33-1020-01 | SBX 10H200 | Norwick Semiconductor | Rectifier, Schottky, 200 V 10 A | TO-277 | A | 0.94 | 6 |
| 33-1530-01 | UFX 15E300 | Norwick Semiconductor | Rectifier, ultrafast, 300 V 15 A | TO-263 | A | 1.38 | 6 |
| 33-1560-01 | UFX 15E600 | Norwick Semiconductor | Rectifier, ultrafast, 600 V 15 A | TO-263 | A | 1.66 | 6 |
| 33-0310-01 | GPX 3M | Norwick Semiconductor | Rectifier, standard, 1000 V 3 A | SMC | R | 0.21 | 4 |
| 34-0817-02 | OCX 817W | Ostrom Opto | Optocoupler, transistor, 5000 V rms, wide lead | DIP-4 wide | A | 0.48 | 6 |
| 34-0356-01 | OCX 356S | Ostrom Opto | Optocoupler, transistor, 3750 V rms | SOP-4 | A | 0.39 | 6 |
| 34-0139-01 | OCX 139D | Ostrom Opto | Optocoupler, Darlington, 2500 V rms | SO-8 | A | 1.12 | 8 |

**Sheet: Protection**

| Stock no. | Part number | Manufacturer | Description | Package | Status | Price, \$ | Lead, wk |
|---|---|---|---|---|---|---|---|
| 35-5009-01 | 5.0SMDJ90CA | Varden Circuit Protection | Transient suppressor, bidirectional, 90 V stand-off, 5000 W | DO-214AB | A | 1.84 | 8 |
| 35-5010-01 | 5.0SMDJ100CA | Varden Circuit Protection | Transient suppressor, bidirectional, 100 V stand-off, 5000 W | DO-214AB | A | 1.84 | 8 |
| 35-5011-01 | 5.0SMDJ110CA | Varden Circuit Protection | Transient suppressor, bidirectional, 110 V stand-off, 5000 W | DO-214AB | A | 1.88 | 8 |
| 35-5013-01 | 5.0SMDJ130CA | Varden Circuit Protection | Transient suppressor, bidirectional, 130 V stand-off, 5000 W | DO-214AB | A | 1.95 | 8 |
| 35-5015-01 | 5.0SMDJ150CA | Varden Circuit Protection | Transient suppressor, bidirectional, 150 V stand-off, 5000 W | DO-214AB | A | 2.06 | 8 |
| 35-5017-01 | 5.0SMDJ170CA | Varden Circuit Protection | Transient suppressor, bidirectional, 170 V stand-off, 5000 W | DO-214AB | A | 2.2 | 8 |
| 35-0028-01 | SMDJ28A | Varden Circuit Protection | Transient suppressor, unidirectional, 28 V stand-off, VBR 31.1 to 34.4 V, VC 45.4 V at 66 A | DO-214AB | A | 0.82 | 6 |
| 36-0005-01 | FQB-5 | Varden Circuit Protection | Fuse, 5 A time-lag, 250 V ac | 5 x 20 mm | A | 0.36 | 4 |
| 36-0104-01 | FDM-4 | Varden Circuit Protection | Fuse, 4 A, 400 V dc, 10 kA | 10 x 38 mm | A | 5.9 | 10 |
| 36-0101-01 | FDM-1 | Varden Circuit Protection | Fuse, 1 A, 400 V dc, 10 kA | 10 x 38 mm | A | 5.9 | 10 |
| 36-0205-01 | FSM-5 | Varden Circuit Protection | Fuse, 5 A, 125 V dc | 2410 | A | 0.74 | 6 |
| 36-0138-01 | FHB-38 | Varden Circuit Protection | Fuse holder for 10 x 38 mm, board mount, 2 pins, 600 V dc, with strap | 59 x 17 x 19 mm high | A | 3.15 | 10 |

**Sheet: Capacitors**

| Stock no. | Part number | Manufacturer | Description | Package | Status | Price, \$ | Lead, wk |
|---|---|---|---|---|---|---|---|
| 41-1000-10 | KLW-1000-100 | Kelmar Capacitor | Aluminum electrolytic, 1000 µF, 100 V, -40 to +105 °C | Snap-in, 25 x 30 mm | A | 2.05 | 12 |
| 41-2200-10 | KLW-2200-100 | Kelmar Capacitor | Aluminum electrolytic, 2200 µF, 100 V, -40 to +105 °C | Snap-in, 30 x 40 mm | A | 3.9 | 12 |
| 41-0470-16 | KLW-470-160 | Kelmar Capacitor | Aluminum electrolytic, 470 µF, 160 V, -40 to +105 °C | Snap-in, 22 x 30 mm | A | 2.1 | 12 |
| 41-1000-16 | KLW-1000-160 | Kelmar Capacitor | Aluminum electrolytic, 1000 µF, 160 V, -40 to +105 °C | Snap-in, 25 x 40 mm | A | 3.65 | 12 |
| 41-1500-16 | KLW-1500-160 | Kelmar Capacitor | Aluminum electrolytic, 1500 µF, 160 V, -40 to +105 °C | Snap-in, 30 x 40 mm | A | 4.85 | 12 |
| 41-2200-16 | KLW-2200-160 | Kelmar Capacitor | Aluminum electrolytic, 2200 µF, 160 V, -40 to +105 °C | Snap-in, 35 x 50 mm | A | 8.4 | 12 |
| 41-1800-17 | KSG-1800-160 | Kelmar Capacitor | Aluminum electrolytic, 1800 µF, 160 V, -25 to +85 °C | Snap-in, 30 x 40 mm | A | 4.1 | 12 |
| 41-1000-20 | KLW-1000-200 | Kelmar Capacitor | Aluminum electrolytic, 1000 µF, 200 V, -40 to +105 °C | Snap-in, 30 x 40 mm | A | 4.95 | 12 |
| 41-0220-03 | KLR-220-35 | Kelmar Capacitor | Aluminum electrolytic, 220 µF, 35 V, -55 to +105 °C, 0.04 ohm, 2 pins (1 positive) | Radial, 10 x 16 mm | A | 0.42 | 8 |
| 42-0225-45 | FKX-2U2-450 | Kelmar Capacitor | Film capacitor, 2.2 µF, 450 V dc | Radial, 26.5 x 11 x 19 mm high | A | 1.28 | 8 |
| 42-0475-45 | FKX-4U7-450 | Kelmar Capacitor | Film capacitor, 4.7 µF, 450 V dc | Radial, 32 x 14 x 19.5 mm high | A | 1.9 | 8 |
| 42-2220-20 | YCX-2N2 | Kelmar Capacitor | Safety capacitor, Y2, 2.2 nF, 2000 V rms test | Disc, 10 mm lead pitch | A | 0.22 | 8 |
| 42-4720-20 | YCX-4N7 | Kelmar Capacitor | Safety capacitor, Y2, 4.7 nF, 2000 V rms test | Disc, 10 mm lead pitch | A | 0.27 | 8 |

**Sheet: Passives**

| Stock no. | Part number | Manufacturer | Description | Package | Status | Price, \$ | Lead, wk |
|---|---|---|---|---|---|---|---|
| R08-F-value | RC0805F | Corvane Resistor | Chip resistor, 1 %, 100 ppm, E96, 10 ohm to 1 Mohm | 0805 | A | 0.008 | 4 |
| R12-F-value | RC1206F | Corvane Resistor | Chip resistor, 1 %, 100 ppm, E96, 10 ohm to 2 Mohm | 1206 | A | 0.012 | 4 |
| R12-B-value | RT1206B | Corvane Resistor | Thin-film resistor, 0.1 %, 25 ppm, E192, 100 ohm to 1 Mohm | 1206 | A | 0.21 | 8 |
| R08-B-value | RT0805B | Corvane Resistor | Thin-film resistor, 0.1 %, 25 ppm, E192, 100 ohm to 500 kohm | 0805 | A | 0.15 | 8 |
| R25-J-value | RC2512J | Corvane Resistor | Chip resistor, 1 W, 5 %, E24, 1 ohm to 1 Mohm | 2512 | A | 0.06 | 4 |
| R25-S-10 | CSX-10 | Corvane Resistor | Current-sense resistor, 10 mohm, 1 %, 2 W, four-terminal | 2512 | A | 0.86 | 8 |
| R25-S-15 | CSX-15 | Corvane Resistor | Current-sense resistor, 15 mohm, 1 %, 2 W, four-terminal | 2512 | A | 0.86 | 8 |
| R25-S-20 | CSX-20 | Corvane Resistor | Current-sense resistor, 20 mohm, 1 %, 2 W, four-terminal | 2512 | A | 0.86 | 8 |
| R25-S-25 | CSX-25 | Corvane Resistor | Current-sense resistor, 25 mohm, 1 %, 2 W, four-terminal | 2512 | A | 0.86 | 8 |
| R25-S-33 | CSX-33 | Corvane Resistor | Current-sense resistor, 33 mohm, 1 %, 2 W, four-terminal | 2512 | A | 0.86 | 8 |
| R25-S-50 | CSX-50 | Corvane Resistor | Current-sense resistor, 50 mohm, 1 %, 2 W, four-terminal | 2512 | A | 0.86 | 8 |
| C12-X-value | CC1206X | Kelmar Capacitor | Ceramic, X7R, 25 V, 10 nF, 100 nF, 1, 2.2, 4.7, 6.8, 10 and 22 µF, ±10 % | 1206 | A | 0.09 | 6 |
| L05-4702-01 | CMX-4R7 | Tollan Magnetics | Common-mode choke, 2 x 4.7 mH, 3 A | 28 x 22 x 19 mm high | A | 4.35 | 12 |

**Sheet: Connectors and hardware**

| Stock no. | Part number | Manufacturer | Description | Package | Status | Price, \$ | Lead, wk |
|---|---|---|---|---|---|---|---|
| 51-0004-01 | M23-4P | Bexley Interconnect | Panel inlet, 4 way, male, 300 V dc. Pins: 1 BATT+, 2 BATT-, 3 no connection, 4 FRAME. Standard PCU supply inlet | Panel | A | 24.1 | 10 |
| 51-0006-02 | M12-6S-A | Bexley Interconnect | Panel outlet, 6 way, female, A-coded | Panel | A | 11.75 | 8 |
| 52-0264-01 | TCP-264 | Tollan Magnetics | Insulating pad, TO-264, 4 kV rms, 0.35 °C/W | - | A | 0.95 | 4 |
| 52-0030-01 | STR-30 | Tollan Magnetics | Capacitor strap, 2 x 3 cans of 30 mm | - | A | 2.4 | 6 |
| 52-0025-01 | STR-25 | Tollan Magnetics | Capacitor strap, 2 x 3 cans of 25 mm | - | A | 2.2 | 6 |
| 53-0027-01 | PCB-PCU27 | - | Bare board, PCU-27, 4 layer, 2 oz outer | 233.4 x 160 mm | A | 38 | 5 |

## LE-TR-26-014\_crank\_survey.docx

[Open the file](inputs/LE-TR-26-014_crank_survey.docx) · Word document, 40 KB

Test report LE-TR-26-014, 9 March 2026. A. Lynch, Test Section. Field work by E. Sandoval and L. Thomas.

#### 1 Why we did it

The generic cranking profile in SES-410 goes back to measurements on four units in 2009. Before the LDVR-6 fleet fit we wanted waveforms from the models which will carry it, in winter, with batteries as they are found in service.

#### 2 How it was measured

Voltage was taken pole to pole at the rack connector which will feed the PCU, with a 30 W resistive load on the connector so that wiring drop is included. Recorder sample rate 500 samples/s, 200 Hz anti-alias filter, resolution 0.01 V, accuracy ±0.25 % of reading. No correction has been applied and none is needed. Time zero is the start of each record; the start button is pressed at about 0.6 s.

The waveforms are in crank_survey_2026_waveforms.csv: event number, time in milliseconds, volts. Each record runs to the aux generator picking up, or to the end of the attempt.

#### 3 Events

| **Event** | **Unit** | **Model** | **Date** | **Locker, °C** | **Battery age, mo** | **Before crank, V** | **Minimum, V** | **Longest spell below 43 V, ms** |
|-----------|----------|-----------|----------|----------------|---------------------|---------------------|----------------|----------------------------------|
| 1         | AT 4118  | GP38-2    | 14 Jan   | -3             | 22                  | 64.1                | 33.6           | 58                               |
| 2         | AT 4118  | GP38-2    | 14 Jan   | -3             | 22                  | 63.0                | 35.5           | 44                               |
| 3         | AT 6240  | SD40-2    | 15 Jan   | -5             | 31                  | 63.6                | 30.9           | 86                               |
| 4         | AT 6377  | SD40-2    | 20 Jan   | -9             | 40                  | 62.4                | 28.2           | 102                              |
| 5         | AT 9012  | ES44AC    | 20 Jan   | -9             | 18                  | 63.9                | 24.9           | 82                               |
| 6         | AT 9012  | ES44AC    | 21 Jan   | -12            | 18                  | 63.2                | 23.1           | 90                               |
| 7         | AT 8855  | C44-9W    | 22 Jan   | -16            | 37                  | 61.8                | 21.1           | 108                              |
| 8         | AT 8855  | C44-9W    | 22 Jan   | -16            | 37                  | 60.6                | 22.5           | 106                              |
| 9         | AT 8861  | C44-9W    | 23 Jan   | -19            | 44                  | 61.2                | 18.5           | 118                              |
| 10        | AT 2703  | SD70M     | 23 Jan   | -19            | 26                  | 62.2                | 26.1           | 94                               |
| 11        | AT 6391  | SD40-2    | 24 Jan   | -21            | 52                  | 60.9                | 25.9           | 124                              |
| 12        | AT 6391  | SD40-2    | 24 Jan   | -21            | 52                  | 59.4                | 27.3           | 122                              |
| 13        | AT 4156  | GP38-2    | 27 Jan   | -22            | 57                  | 59.8                | 27.4           | 138                              |
| 14        | AT 4156  | GP38-2    | 27 Jan   | -22            | 57                  | 58.6                | 30.9           | 126                              |
| 15        | AT 2718  | SD70M     | 3 Feb    | -11            | 29                  | 62.7                | 25.2           | 94                               |
| 16        | AT 6318  | SD40-2    | 3 Feb    | -11            | 71                  | 57.4                | 19.9           | 2894                             |
| 17        | AT 9040  | ES44AC    | 10 Feb   | 1              | 15                  | 64.6                | 28.8           | 60                               |
| 18        | AT 2731  | SD70M     | 10 Feb   | 1              | 33                  | 63.8                | 30.4           | 64                               |

Events on one unit on one date are successive starts, at least ten minutes apart.

#### 4 Field remarks

- Events 1 to 3 (Berkley). Shed-side starts, units had been shut down overnight. Nothing unusual.

- Events 4, 10 and 15. Nothing unusual.

- Events 5 and 6. ES44AC. Newest batteries of the survey apart from 9040. Sharp drop at breakaway, then a fast, even roll.

- Events 7 to 9. C44-9W. Deepest drops of the group at breakaway, 18.5 V in event 9. All three engines were turning freely within half a second.

- Events 11 and 12. 6391 is slow to roll in the cold. Crew say it is always like this. Battery passed its load test on the same day.

- Events 13 and 14. 4156 stood outside for two nights. It hung on compression once in the first attempt, then carried on round and caught. Battery passed its load test on 28 January, specific gravity even across all cells. Engine has since had its governor oil changed, which is normal winter work.

- Event 16. 6318 turned about a quarter of a revolution, stuck, and the button was released after three seconds. Did not start. Battery load test failed the same afternoon with three cells open under load. String condemned, replaced on 5 February, work order RNK-26-00871. The unit has started normally since. We did not go back to record it.

- Events 17 and 18 (Portlock). Mild day, included for comparison.

#### 5 Observations

Five of the eighteen events go below the 24 V breakaway level in the SES-410 profile. Breakaway depth follows engine model more than temperature. Rolling voltage follows battery age and temperature.

I have not tried to turn the waveforms into a revised profile. That depends on what is being fed, so it is left to the designer of each unit.

## PCU-27\_component\_data\_book.pdf

[Open the file](inputs/PCU-27_component_data_book.pdf) · PDF, 350 KB

```
--- page 1 of 6 ---
ALLEGHENY & TIDEWATER RAILWAY
PCU-27 Component Data Book
Data as of 28 September 2026.
Page 1
PCU-27 Component Data Book
Compiled by O. Spencer, Reliability and Qualification, 28 September 2026. These pages repeat the limits, curves and
pin assignments from the manufacturers' data sheets for the parts on the Qualified Parts List which are candidates for
PCU-27. Limits hold over the operating temperature range unless a temperature is given. Figures which the maker
gives only as typical are marked so. Cost, stock number and lead time are in the parts list workbook.
Section
Parts
1
DC-DC converter modules: ARX50-048S24, ARX50-072S24, ARX50-036S24, ARU20-110S24, NBX60-072
2
HS4810 inrush and surge controller
3
VS140 voltage supervisor
4
MOSFETs: NTX 86N25T, NPX 88N30P, NLX 90N30L, SJX 47N60, NPX 40P25
5
Rectifiers and transient suppressors
6
Aluminum electrolytic capacitors
7
Optocouplers
8
Fuses, filter parts and resistors
1 DC-DC converter modules
Half-brick outline, 61 x 58 x 12.7 mm, baseplate cooled, -40 °C to +100 °C baseplate. Peak-current controlled. Output
short-circuit protected with automatic recovery.
ARX50-048S24
ARX50-072S24
ARX50-036S24
ARU20-110S24
NBX60-072
Continuous input, V
43 to 160
25 to 110
18 to 75
14 to 160
26 to 112
Input transient, 100 ms, V
180
120
100
185
125
Turn-on threshold, V
40.5 to 42.5
26.0 to 27.5
16.5 to 17.8
12.5 to 13.8
24.0 to 25.5
Turn-off threshold, V
38.0 to 43.0
23.0 to 25.0
15.0 to 18.0
11.0 to 14.0
22.0 to 26.0
Output, V
24.0 ±2 %
24.0 ±2 %
24.0 ±2 %
24.0 ±2 %
24.0 ±2 %
Rated output power, W
50
50
50
20
60
Parallel operation
No
No
No
No
No
Input to output
Isolated, 2 250 V dc
type test, 1 500 V
rms 1 min
Isolated, 2 250 V dc
type test, 1 500 V
rms 1 min
Isolated, 2 250 V dc
type test, 1 500 V
rms 1 min
Isolated, 3 000 V ac
type test
Common negative
Input to output resistance
> 1 Gohm
> 1 Gohm
> 1 Gohm
> 1 Gohm
0
Efficiency, ARX50-072S24, minimum over temperature
Output power
25 V in
36 V in
48 V in
74 V in
110 V in
8 W
0.78
0.79
0.79
0.77
0.73
28 W
0.85
0.87
0.885
0.89
0.87
50 W
0.84
0.87
0.89
0.90
0.89
ARX50-048S24 and ARX50-036S24 follow the same table at the same fraction of their input range to within 0.01.
ARU20-110S24: 0.80 at 15 to 20 W over the whole range. NBX60-072: 0.95 at 25 to 60 W, 0.90 at 8 W.
Pins, all modules. 1 +VIN. 2 -VIN. 3 ON/OFF. 4 +VOUT. 5 -VOUT. 6 TRIM. 7 CASE (baseplate). ON/OFF is referred
to -VIN. Open circuit: converter on. Pulled below 0.8 V, sinking 1.0 mA maximum: converter off. Open-circuit voltage 5
V. Output valid within 40 ms of turn-on. Leave TRIM open for 24.0 V. On NBX60-072 pins 2 and 5 are joined internally.
External parts. At least 2.2 µF film across pins 1 and 2 within 15 mm. 100 µF to 2 200 µF low-impedance capacitance
across pins 4 and 5, including the load's own. A common-mode choke ahead of the module with 4.7 nF from each
supply pole to CASE meets the Railway's conducted emission limit on the isolated types.

--- page 2 of 6 ---
ALLEGHENY & TIDEWATER RAILWAY
PCU-27 Component Data Book
Data as of 28 September 2026.
Page 2
2 HS4810 inrush and surge controller
The HS4810 drives one external N-channel MOSFET in the positive line. It limits current at start, limits current in
service, and holds the output at a set maximum while the input is above it. Operating VIN 9 V to 250 V, absolute
maximum -0.3 V to 280 V. Supply current 0.6 mA maximum. SO-16 wide, high-voltage spacing.
Pin
Name
Function
1
VIN
Supply and positive side of the current-sense resistor (Kelvin)
3
SNS
Load side of the current-sense resistor and MOSFET drain (Kelvin)
5
GATE
Gate drive, 12 V above OUT, 60 µA. Internal 15 V clamp, GATE to OUT. Fit 10 to 47 ohm in series
6
OUT
MOSFET source, output node
8
FB
Output voltage regulation. 1.250 V ±2 %
9
PG
Power good. Open drain, 80 V, 5 mA. Low until start is complete
10
TMR
Fault timer capacitor to GND
11
SS
Start current setting resistor to GND
12
GND
Ground, supply negative
14
UV
Undervoltage input. Falling threshold 1.14 V ±2 %, rising 1.25 V ±2 %, input current 0.1 µA max
2, 4, 7, 13, 15, 16
NC
No connection, high-voltage spacing
Start. With UV above its rising threshold the HS4810 waits 20 ms, then turns the MOSFET on with the current limited
to the start value. VSTART = 0.5 mV x RSS/kohm, ±15 %, settable from 5 mV to 25 mV across the sense resistor. The
fault timer does not run during start. A separate 8 s limit ends a start that does not complete. Start is complete when
OUT is within 1.5 V of VIN and the gate is fully driven. PG then goes open circuit.
In service. The current limit is 50 mV ±8 % across the sense resistor. A fast comparator at 150 mV pulls the gate
down within 1 µs, after which the part returns to its normal current limit. PG is not affected by current limiting or by
output voltage regulation. Current can flow from OUT to VIN through the MOSFET at any time; the HS4810 does not
block it.
Output regulation. When FB reaches 1.250 V the MOSFET is driven as a source follower to hold OUT at the set
value until VIN falls below it.
Undervoltage. When UV falls below its threshold for more than 50 µs, GATE and PG are pulled low. When UV
recovers the part goes through a full start at the start current.
Fault timer. TMR is charged with 10 µA ±20 % while in current limit and 4 µA ±20 % while in output regulation. The
charge adds up across the two modes and is cleared 200 ms after both end. At 1.25 V ±3 % GATE and PG are pulled
low, and the part tries a full start after 32 times the charge time.
3 VS140 voltage supervisor
Supply and output rated 4 V to 140 V. Supply current 25 µA. SOT-23-6 with 1.2 mm high-voltage spacing. The
open-drain output PFO conducts while SENSE is above the threshold and turns off when SENSE falls through it.
Pin
Name
Function
1
PFO
Open drain. 0.5 V maximum at 20 mA. Leakage 1 µA
2
GND
3
SENSE
Falling threshold 1.200 V ±1.5 % over temperature. Rising threshold 5 % above falling. Input current 10 nA
4
CT
Open: 20 µs response both ways
5
NC
6
VDD

--- page 3 of 6 ---
ALLEGHENY & TIDEWATER RAILWAY
PCU-27 Component Data Book
Data as of 28 September 2026.
Page 3
4 MOSFETs
NTX 86N25T
NPX 88N30P
NLX 90N30L
SJX 47N60
NPX 40P25
Type
N, trench
N, planar
N, linear-mode
N, superjunction
P, planar
VDS max, V
250
300
300
600
-250
RDS(on) max at 25 °C, mohm
29
40
45
70
95
VGS max, V
±20
±20
±20
±30
±20
PD at TC = 25 °C, W
600
690
830
480
460
TJ max, °C
150
150
150
150
150
RthJC max, °C/W
0.21
0.18
0.15
0.26
0.27
Package
TO-264
TO-264
TO-264
TO-247
TO-264
Pins, all types: 1 gate, 2 drain, 3 source, tab drain. RDS(on) at 125 °C is 2.1 times the 25 °C value.
Safe operating area, drain current in amperes. TC = 25 °C, single pulse, TJ = TJ max at end of pulse
NTX 86N25T
10 V
25 V
50 V
80 V
100 V
200 V
300 V
10 ms
120
36
9
3.9
2.6
0.7
0.35
100 ms
60
9.5
1.9
0.7
0.44
0.11
0.05
1 s
40
4.6
0.72
0.26
0.16
0.04
0.02
DC
36
3.6
0.5
0.17
0.1
0.025
0.02
NPX 88N30P
10 V
25 V
50 V
80 V
100 V
200 V
300 V
10 ms
160
60
22
11.5
8.6
3.2
1.8
100 ms
88
28
8.6
4.4
3.3
1.15
0.6
1 s
70
21
5.6
2.75
2
0.66
0.34
DC
69
18
4.2
2
1.45
0.45
0.23
NLX 90N30L
10 V
25 V
50 V
80 V
100 V
200 V
300 V
10 ms
160
64
32
19
14.5
5.8
3.2
100 ms
100
40
19
11.4
8.6
3.3
1.8
1 s
83
33
14.5
7.6
5.6
2
1
DC
83
33
13
6.6
4.8
1.6
0.8
SJX 47N60
10 V
25 V
50 V
80 V
100 V
200 V
300 V
10 ms
100
30
10
5
3.6
1.2
0.65
100 ms
48
14
3.9
1.75
1.2
0.36
0.18
1 s
40
9.5
2.1
0.85
0.56
0.16
0.08
DC
38
8
1.6
0.6
0.4
0.1
0.05

--- page 4 of 6 ---
ALLEGHENY & TIDEWATER RAILWAY
PCU-27 Component Data Book
Data as of 28 September 2026.
Page 4
Figure 4-1. Safe operating area, TC = 25 °C, single pulse
NLX 90N30L is 100 % tested at VDS = 240 V, ID = 0.85 A, TC = 75 °C, 5 s. NPX 40P25 is listed for reverse-polarity
use with the gate tied to the negative line through a resistor and a 15 V gate clamp; on-state drop at 1 A is 0.1 V and
no SOA data are published.

--- page 5 of 6 ---
ALLEGHENY & TIDEWATER RAILWAY
PCU-27 Component Data Book
Data as of 28 September 2026.
Page 5
5 Rectifiers and transient suppressors
Rectifier
Type
VRRM, V
IF(AV), A
VF max at 2 A, -40
°C, V
IFSM, A
trr
Package
SBX 10H200
Schottky
200
10
0.85
180
-
TO-277
UFX 15E300
Ultrafast
300
15
1.00
160
35 ns
TO-263
UFX 15E600
Ultrafast
600
15
1.05
150
45 ns
TO-263
GPX 3M
Standard
1 000
3
1.10
100
2 µs
SMC
Rectifier pins: 1 anode, 2 cathode (tab). UFX types have IR of 0.4 mA maximum at rated voltage, 125 °C.
Transient suppressors, bidirectional, DO-214AB, 5 000 W at 10/1000 µs. Two pins, either way round.
Part
Stand-off
VWM, V
VBR min, V at 1
mA, 25 °C
VBR max, V
VC max, V
IPP 10/1000 µs,
A
IPP 8/20 µs, A
5.0SMDJ90CA
90
100
111
146
34.3
185
5.0SMDJ100CA
100
111
123
162
30.9
165
5.0SMDJ110CA
110
122
135
177
28.3
150
5.0SMDJ130CA
130
144
159
209
24.0
128
5.0SMDJ150CA
150
167
185
243
20.6
110
5.0SMDJ170CA
170
189
209
275
18.2
98
VC max applies at the 10/1000 µs IPP. VBR temperature coefficient +0.11 %/°C. Steady dissipation 6.5 W on a 75 °C
lead. Leakage 2 µA at VWM.
6 Aluminum electrolytic capacitors
Snap-in, radial, two pins (1 positive, 2 negative). Capacitance at 120 Hz, 20 °C, ±20 %. Endurance limit for
capacitance change: -20 % of the initial value.
Series and value
Rated, V
D x L, mm
ESR max, 120 Hz 20 °C,
ohm
Temperature range,
°C
Life at rated
temperature
KLW 1000 µF
100
25 x 30
0.20
-40 to +105
5 000 h
KLW 2200 µF
100
30 x 40
0.10
-40 to +105
5 000 h
KLW 470 µF
160
22 x 30
0.42
-40 to +105
5 000 h
KLW 1000 µF
160
25 x 40
0.20
-40 to +105
5 000 h
KLW 1500 µF
160
30 x 40
0.13
-40 to +105
5 000 h
KLW 2200 µF
160
35 x 50
0.09
-40 to +105
5 000 h
KSG 1800 µF
160
30 x 40
0.12
-25 to +85
2 000 h
KLW 1000 µF
200
30 x 40
0.20
-40 to +105
5 000 h
Expected life doubles for each 10 °C below rated temperature. The KLW series at 85 °C and 90 V with the PCU ripple
current is calculated at more than 90 000 h.

--- page 6 of 6 ---
ALLEGHENY & TIDEWATER RAILWAY
PCU-27 Component Data Book
Data as of 28 September 2026.
Page 6
KLW series
-40 °C
-25 °C
-10 °C
20 °C
60 °C
105 °C
Capacitance ratio, minimum
0.80
0.88
0.95
1.00
1.04
1.07
ESR ratio, maximum
8
3.6
1.8
1
0.75
0.6
7 Optocouplers
Part
CTR at IF = 3 mA, VCE
= 5 V, 25 °C
IF max
VCE max
VCE(sat) max
Isolation, 1 min
Creepage
OCX 817W
80 % to 160 %
50 mA
70 V
0.3 V with IC at one third of
the CTR limit
5 000 V rms
8.0 mm, wide lead
form
OCX 356S
80 % to 160 %
50 mA
80 V
0.3 V with IC at one third of
the CTR limit
3 750 V rms
5.0 mm
OCX 139D
400 % min at 1.6 mA
20 mA
18 V
1.0 V
2 500 V rms
4.9 mm
OCX 817W and 356S: the CTR ratio to 25 °C is 0.80 at -40 °C and 0.70 at +85 °C. CTR at IF = 5 mA to 10 mA is at
least that at 3 mA. LED forward voltage 1.0 to 1.4 V. Collector leakage 1 µA at 85 °C. Pins: 1 anode, 2 cathode, 3
emitter, 4 collector.
8 Fuses, filter parts and resistors
Part
Rating
Voltage
Breaking capacity
Melting I²t, A²s
FQB-5
5 A, 5 x 20 mm, time-lag
250 V ac, 60 V dc
1 500 A at 250 V ac
90
FDM-4
4 A, 10 x 38 mm
400 V dc
10 kA dc, L/R 10 ms
38
FDM-1
1 A, 10 x 38 mm
400 V dc
10 kA dc, L/R 10 ms
1.1
FSM-5
5 A, 2410 chip
125 V dc
100 A dc
22
FDM-4 carries 3.5 A for 2 s at 70 °C without ageing. FDM-1 opens in about 0.2 s at 2.5 A.
Common-mode choke CMX-4R7: 2 x 4.7 mH, 3 A, 2 x 45 mohm, 1 500 V rms between windings. Pins 1-2 winding A,
3-4 winding B. Film capacitors FKX: 2.2 µF and 4.7 µF at 450 V dc. Safety capacitors YCX: 2.2 nF and 4.7 nF, Y2, 2
000 V rms test. Ceramic X7R capacitors, 25 V: ±10 %, and a further -15 % over temperature.
Chip resistors: 0805, 0.125 W, 150 V working. 1206, 0.25 W, 200 V working. 2512, 1 W, 250 V working. Ratings at 70
°C. Current-sense resistors CSX: 2512, four-terminal, 2 W, ±1 %. Pins 1 and 2 current, 3 and 4 sense.
```

## RE\_PCU-27\_board\_start.eml

[Open the file](inputs/RE_PCU-27_board_start.eml) · email, 2 KB

```
From: Dakota Franklin <dakota.franklin@alleghenytidewater.com>
To: Lori Snyder <lori.snyder@alleghenytidewater.com>
Cc: Otis Nelson <otis.nelson@alleghenytidewater.com>, Tuan Foster <tuan.foster@alleghenytidewater.com>, Minh Hudson <minh.hudson@alleghenytidewater.com>
Date: Thu, 01 Oct 2026 16:22:08 -0400
Subject: RE: PCU-27 board start

Lori,

I can start placement the morning after I get the package. I need the netlist as a CSV, one row per pin, with this header:

net,refdes,pin

Pin numbers as in Olivia's data book. Two-lead parts with no numbers there: 1 and 2, and put the polarity on the schematic. List unused pins on net NC. Resistors in series for voltage or power get their own reference designators; don't send me "R4 (x3)". Reference designators must be the same in the schematic, the netlist and the BOM. On PCU-21 they weren't and I lost a week.

Please keep net names readable. Anything on the output or frame side should be obvious from its name, because I set the 8 mm rule by net class.

Dakota Franklin
PCB Layout, Locomotive Electronics


-----Original Message-----
From: Otis Nelson
Sent: Wednesday, September 30, 2026 10:47 AM
To: Lori Snyder; Dakota Franklin
Cc: Tuan Foster
Subject: RE: PCU-27 board start

Envelope is 61-8840-02 issue B, attached to the job folder. Housing is the PCU-14 casting and it isn't changing; the tooling for a deeper lid was quoted at $61,000 and 30 weeks and Minh turned it down in August. Zone A is what there is for tall parts. Heights in the notes are real. We had a lid bow on PCU-14 because someone forgot the strap. Allow 2 mm for strap and stand-off together.

Otis


-----Original Message-----
From: Tuan Foster
Sent: Tuesday, September 29, 2026 2:15 PM
To: Lori Snyder
Cc: Otis Nelson; Dakota Franklin; Minh Hudson
Subject: PCU-27 board start

Lori,

Kestrel have issued ICD issue 4. Production firmware is frozen, so the power and shutdown numbers won't move again. I asked whether the illuminators could be turned off while the engine is cranking and the answer is no, the camera heads decide that on their own and don't know about the engine.

First twenty recorders arrive at Berkley on 16 November. They will sit on the shelf until there is a PCU for them. Fit is 412 units, GP38-2 and SD40-2 first.

Tuan
```

## SES-410\_revG.pdf

[Open the file](inputs/SES-410_revG.pdf) · PDF, 8 KB

```
--- page 1 of 2 ---
ALLEGHENY & TIDEWATER RAILWAY
SES-410 Rev G
Locomotive Electronics, Norfolk VA.  Printed copies are uncontrolled.
Page 1
SES-410 Electrical Environment for Locomotive-Mounted Electronics
Revision G, effective 1 June 2025. Owner: O. Spencer, Reliability and Qualification, Locomotive Electronics.
Supersedes Rev F (March 2019). Applies to all electronics fed from the locomotive 74 V supply on units owned or
long-term leased by the Railway, whether designed here or bought in.
1 Scope and order of precedence
1.1 This standard sets what the locomotive does to the equipment and what the equipment may do to the locomotive.
It does not set function. Function is set by the equipment specification or interface document.
1.2 Where a site survey of the target fleet exists, the more severe of the survey and Table 2 governs.
1.3 Requirements are met at the worst combination of input voltage, load, temperature, component tolerance and age
over the service life in clause 2.4. Typical values are not evidence.
2 Climate and mounting
2.1 Electrical locker air temperature: -40 °C to +70 °C operating. The unit shall start and meet all requirements at both
ends.
2.2 Internal heat-spreading wall of a PCU-series enclosure: +80 °C maximum at +70 °C locker air with 10 W
dissipated inside. Parts mounted to the wall shall be assessed at a case temperature no lower than 85 °C.
2.3 Vibration and shock: category C of SES-402. Any part over 15 g or over 25 mm tall is bonded or strapped.
2.4 Service life: 10 years, 6 500 powered hours a year. No scheduled internal maintenance.
3 Supply
3.1 Locomotive supply voltage. All values at the equipment connector, pole to pole.
Condition
Value
Duration
Required performance
Nominal, engine running
74 V dc
continuous
Full
Nominal, engine stopped
64 V dc
hours
Full
Continuous range
45 V to 90 V dc
continuous
Full. Shall also start from cold anywhere
in this range
Ripple, engine running
5 V p-p max, 30 Hz to 400 Hz
continuous
Full
Interruption
0 V, source open or shorted
up to 10 ms, once per
second
Full
Reversed polarity
-90 V dc
5 min
No damage. Fuse shall not open. Normal
operation once polarity is corrected
Table 1. Steady supply conditions
3.2 Engine cranking. Generic profile, used where no survey exists:
Phase
Voltage at connector
Time
Before cranking
60 V
steady
Fall
60 V to 24 V
10 ms
Breakaway
24 V
40 ms
Recovery
24 V to 44 V
50 ms
Rolling
44 V
8 s
Return
44 V to 60 V
200 ms
Table 2. Generic cranking profile. Performance: full, with no reset, no drop-out and no false power-fail indication
3.3 Long surge (auxiliary generator regulator failure and load rejection). 125 V dc for 1.0 s, rise and fall times 10 ms,
source impedance below 0.1 ohm. Applied from a supply voltage of 45 V and again from 74 V with the equipment at
full load, five times, one minute apart. Performance: full. The fuse shall not open.
3.4 Fast surge, pole to pole. 1 000 V open circuit, 1.2/50 µs, delivered through 42 ohm (8/20 µs short-circuit current
wave), both polarities, five of each, at any point of the operating range and during start-up. Performance: full after the

--- page 2 of 2 ---
ALLEGHENY & TIDEWATER RAILWAY
SES-410 Rev G
Locomotive Electronics, Norfolk VA.  Printed copies are uncontrolled.
Page 2
surge, no damage and no reset.
3.5 Fast surge, either pole to frame. 2 000 V, 1.2/50 µs through 42 ohm and 0.5 µF. Performance as 3.4. No varistor,
gas tube or avalanche device is fitted between a supply pole and frame on Railway designs.
3.6 Input current drawn by the equipment shall not exceed 3.5 A at any time later than 1 ms after the rack breaker
closes. This covers start, recovery after cranking and recovery after a surge. The limit is set by the event-recorder
breaker which feeds the same rack position.
3.7 Battery prospective fault current at the rack connector: 3 000 A dc, L/R up to 5 ms. The unit carries its own input
fuse. Fuse rated voltage and breaking capacity are dc ratings.
4 Insulation and frame connections
4.1 The 74 V supply on Railway locomotives is not referenced to the carbody. The ground relay trips at about 1 mA of
leakage from either pole; a locomotive which trips repeatedly in service is taken out of the consist.
4.2 With all equipment connected and bolted down as in service, insulation resistance from either supply pole to frame
shall be at least 10 Mohm at 500 V dc, measured per unit.
4.3 Dielectric withstand, supply poles joined to frame: 1 500 V rms, 60 Hz, one minute.
4.4 Total capacitance from the supply poles to frame: not more than 22 nF per unit. Capacitors used there are rated
for 4.3.
4.5 Creepage and clearance between supply-side circuits and frame or output circuits: 8 mm on the board, 8 mm
through air.
5 Component application
5.1 Parts are taken from the Qualified Parts List. Maximum stress in the worst case of clause 1.3, as a share of the
manufacturer's rating:
Part and stress
Limit
Semiconductors (MOSFET, diode, IC supply pin): peak voltage, including transients
80 %
MOSFET: drain current at each VDS and pulse width, start-up, surge and recovery
Inside the safe operating area
Transient suppressor: peak pulse current for the wave applied
80 %
Aluminum electrolytic: continuous voltage
80 %
Film and ceramic capacitor: continuous voltage
60 %
Resistor: continuous power at 85 °C / working voltage
50 % / 80 %
Fuse: continuous current at 70 °C
60 %
Optocoupler: LED current
50 %
Table 3. Stress limits
5.2 Parallel capacitors of one type share current without further provision. Series connection of electrolytics is not used
in PCU-series units.
6 Design evidence
6.1 A design note is filed with each new unit. It shows, for each clause of section 3 and each interface requirement, the
worst-case conditions, the calculation, the result and the limit. Simulations state the model and the time step.
6.2 Any requirement which the design doesn't meet is listed on the first page with its size and consequence. An
unlisted shortfall found at qualification returns the design to the start of the queue.
Revision history: G, Jun 2025, clauses 3.6 and 4.4 added; long surge raised from 110 V to 125 V after the 2023 regulator failures. F, Mar 2019.
E, Aug 2011.
```

## crank\_survey\_2026\_waveforms.csv

[Open the file](inputs/crank_survey_2026_waveforms.csv) · CSV table, 987 KB

| event | t\_ms | v\_rack |
|---|---|---|
| 1 | 0 | 64.12 |
| 1 | 2 | 64.32 |
| 1 | 4 | 64.06 |
| 1 | 6 | 64.14 |
| 1 | 8 | 64.11 |
| 1 | 10 | 64.09 |
| 1 | 12 | 64.22 |
| 1 | 14 | 63.90 |
| 1 | 16 | 64.12 |
| 1 | 18 | 64.13 |
| 1 | 20 | 64.14 |
| 1 | 22 | 64.16 |
| 1 | 24 | 64.10 |
| 1 | 26 | 64.15 |
| 1 | 28 | 64.12 |
| 1 | 30 | 64.14 |
| 1 | 32 | 64.03 |
| 1 | 34 | 64.00 |
| 1 | 36 | 64.05 |
| 1 | 38 | 64.09 |
| 1 | 40 | 64.07 |
| 1 | 42 | 64.13 |
| 1 | 44 | 64.06 |
| 1 | 46 | 63.95 |
| 1 | 48 | 63.92 |
| 1 | 50 | 64.23 |
| 1 | 52 | 63.97 |
| 1 | 54 | 64.39 |
| 1 | 56 | 64.15 |
| 1 | 58 | 64.04 |
| 1 | 60 | 63.94 |
| 1 | 62 | 64.23 |
| 1 | 64 | 64.00 |
| 1 | 66 | 63.88 |
| 1 | 68 | 64.01 |
| 1 | 70 | 63.96 |
| 1 | 72 | 64.08 |
| 1 | 74 | 64.02 |
| 1 | 76 | 64.12 |
| 1 | 78 | 64.01 |
| 1 | 80 | 64.17 |
| 1 | 82 | 64.01 |
| 1 | 84 | 64.12 |
| 1 | 86 | 64.36 |
| 1 | 88 | 63.94 |
| 1 | 90 | 63.85 |
| 1 | 92 | 64.05 |
| 1 | 94 | 64.05 |
| 1 | 96 | 64.33 |
| 1 | 98 | 63.92 |
| 1 | 100 | 64.12 |
| 1 | 102 | 64.00 |
| 1 | 104 | 64.06 |
| 1 | 106 | 64.31 |
| 1 | 108 | 63.93 |
| 1 | 110 | 64.06 |
| 1 | 112 | 64.26 |
| 1 | 114 | 64.06 |
| 1 | 116 | 64.09 |

… (75,238 more rows in the original file)
