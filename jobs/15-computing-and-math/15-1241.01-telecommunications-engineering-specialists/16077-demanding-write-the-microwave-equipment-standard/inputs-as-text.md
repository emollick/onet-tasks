# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-09-14\_Richards\_TS-410\_Rev\_D.eml

[Open the file](inputs/2026-09-14_Richards_TS-410_Rev_D.eml) · email, 2 KB

```
From: Ronald Richards <ronald.richards@nickajackgas.com>
To: Anita Stewart <anita.stewart@nickajackgas.com>
Cc: Jean Stephens <jean.stephens@nickajackgas.com>, Lisa Roberts <lisa.roberts@nickajackgas.com>
Date: Mon, 14 Sep 2026 16:42:10 -0400
Subject: TS-410 Rev D for the Hiwassee turnover

Anita,

Bobby Bergstrom at Hiwassee is going to write you for the microwave equipment standard. Give him a real one. Rev C still describes the DM-6 radios we turned off in 2023.

How I'd like it done:

- Issue it as TS-410 Rev D and keep the section order from Rev C, so the references in other documents still work. It replaces Rev C completely. Jean will file it. Leave my approval line blank and I'll sign after I read it.
- Committed payload is 110 Mbps on every hop, both directions. That covers SCADA, dispatch voice, the two-way backhaul and the station cameras. Anything above that is gravy.
- Keep the 30 dB fade margin rule and the battery reserve rule. Those were argued over for a year and I'm not reopening them.
- ATPC stays on at the hops that have it. The frequency coordinator counted on it when those paths were cleared. Target stays at -45.
- The 2023 commissioning readings were all signed off, so I'd start from those for the RSL values.
- Floyd wants one low-RSL alarm number for the whole system, see below. Do it if it works. If it doesn't, tell him what he's getting instead and why.

I've put the August survey, config pull and NMS download in the folder with everything else.

Ronald

-----Original Message-----
From: Floyd Delgado
Sent: Friday, September 11, 2026 5:58 AM
To: Ronald Richards
Subject: RSL alarms

Ronald,

Every receiver is set to alarm at -60 and I can't remember it ever going off except in a thunderstorm. I'd like one number for the whole system that means something. I was thinking -55. My operators have 22 receivers on the screen and they are not going to do arithmetic at 3 in the morning.

If it has to be different by receiver the NMS can hold that, up to two levels each. It can also alarm on a calculated point, like one reading minus another from the far end. We've never used either. It will delay an alarm by however many minutes you tell it.

Floyd
Gas Control
```

## Calloway\_CM6000i\_CM1100s\_datasheet.pdf

[Open the file](inputs/Calloway_CM6000i_CM1100s_datasheet.pdf) · PDF, 8 KB

```
--- page 1 of 2 ---
CALLOWAY MICROWAVE
Data sheet CMW-DS-0611, issue 7
Calloway Microwave, Inc.   CMW-DS-0611-7
Page 1
CM-6000i and CM-1100s Series
Licensed point-to-point digital microwave, 5.925 to 11.7 GHz. The CM-6000i is an all-indoor radio for waveguide-fed
antennas. The CM-1100s is a split-mount radio with an outdoor unit (ODU) that slips directly onto the antenna. Both share the
same modem, alarm and management platform (firmware 5.x).
1. General
Item
CM-6000i
CM-1100s
Band
5.925 to 6.425 GHz
10.7 to 11.7 GHz
Construction
All-indoor, 3 RU, 19 in rack
Indoor unit (IDU) 1 RU plus ODU
Channel bandwidth used in this
data
30 MHz (29.65 MHz raster)
40 MHz
Configurations
1+0; 1+1 hot standby (HSB-C)
1+0; 1+1 hot standby
Frequency stability
±5 ppm over temperature and life
±5 ppm over temperature and life
Residual BER
1 x 10-12 or better, unfaded
1 x 10-12 or better, unfaded
Interfaces
4 x GbE (2 SFP), 16 x T1 pseudowire
4 x GbE (2 SFP)
Latency, one way
0.35 ms at 256QAM; 1.1 ms at QPSK
0.30 ms at 256QAM; 0.9 ms at QPSK
DC input
−40.5 to −57.0 V, positive ground
−40.5 to −57.0 V, positive ground
Power draw
1+0: 98 W typical; 1+1: 172 W typical
62 W typical, IDU and ODU
Operating temperature
23 to 122 °F (indoor)
IDU 23 to 131 °F; ODU −27 to 131 °F
Humidity
5 to 95 %, non-condensing
ODU 100 %, IP66
Antenna port
CPR137G flange, gas-tight mica window, 5 psig
maximum
Slip-fit circular, not pressurized
Weight
31 lb (1+0), 52 lb (1+1)
IDU 8 lb, ODU 13 lb
2. Transmitter
Rated maximum output by profile, at the antenna port of the unit. In 1+1 the port is ahead of the coupler described in section
5.
Profile
QPSK
16QAM
64QAM
128QAM
256QAM
CM-6000i
33 dBm
32 dBm
31 dBm
30 dBm
29 dBm
CM-1100s
27 dBm
26 dBm
24.5 dBm
24 dBm
23 dBm
Output set accuracy and readback accuracy are ±1.0 dB over temperature. Setpoint range is +3 dBm to the 256QAM
maximum, in 0.5 dB steps. The setpoint is the output in the 256QAM (reference) profile.
ACM power mode. fixed: the setpoint is held in every profile. adaptive (factory default): as the modem shifts down, the output
rises above the setpoint by the difference between the rated maxima of the two profiles in the table above, and returns when
the modem shifts back up. Ceiling. The parameter tx_ceiling_dbm is an absolute cap on unit output in any profile and
either power mode. Factory default is no ceiling.
ATPC. Range is from the setpoint down to +3 dBm. The far-end transmitter is adjusted to keep the local RSL at the target.
Adjustment rate 50 dB/s. Any ACM step in adaptive mode is added on top of the ATPC setpoint when the ATPC range is used
up. The alarm tx_at_max is raised when the ATPC has been at the setpoint for longer than the timer (default 5 minutes). It
ships masked.

--- page 2 of 2 ---
CALLOWAY MICROWAVE
Data sheet CMW-DS-0611, issue 7
Calloway Microwave, Inc.   CMW-DS-0611-7
Page 2
3. Receiver
Receiver threshold, dBm, for BER 1 x 10-6, at the antenna port of the unit. Guaranteed values. Payload is Ethernet throughput
at 512-byte frames.
Profile
QPSK
16QAM
64QAM
128QAM
256QAM
CM-6000i, 30 MHz threshold
−90
−83
−77
−74
−71
CM-6000i, 30 MHz payload, Mbps
46
92
138
161
184
CM-1100s, 40 MHz threshold
−87
−80
−74
−71
−68
CM-1100s, 40 MHz payload, Mbps
61
122
184
214
245
ACM changes profile 3 dB above the threshold of the profile in use. Maximum input for error-free operation: −25 dBm at
256QAM, −20 dBm at QPSK. Damage level: 0 dBm. RSL readback accuracy: ±2 dB from −25 to −75 dBm. RSL is read at the
antenna port of each receiver.
4. Alarm and status points
Point
Type
Settable
Factory setting
rsl_low_dbm
Level, per receiver
−30 to −95 dBm, 1 dB steps
−60
rsl_high_dbm
Level, per receiver
−10 to −40 dBm
off
tx_at_max
State, per transmitter
Timer 1 to 60 min
masked
tx_fail
State, per transmitter
3 dB below commanded output
on
acm_below_profile
State, per receiver
Any profile
off
ber_hi
Level, per receiver
10-3 to 10-8
10-6
hsb_switched
State, per 1+1 end
n/a
on, informational
psu_fail
State
n/a
on
5. 1+1 hot standby coupler, option HSB-C (CM-6000i)
One antenna serves both units through an asymmetric coupler. Each unit transmits and receives through its own arm, so the
arm loss applies in both directions. Both receivers are always live and the better one is selected without errors. Only one
transmitter is on line at a time; transmitter switching is non-revertive unless set otherwise.
Arm
Unit
Insertion loss
Main
A
1.6 dB
Standby
B
6.8 dB
Calloway Microwave, Inc. Data sheet CMW-DS-0611 issue 7, March 2022. Values are typical unless stated as guaranteed. All levels in this data sheet
are referred to the antenna port of the unit.
```

## FCC\_license\_extract\_2026-08-12.pdf

[Open the file](inputs/FCC_license_extract_2026-08-12.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
NICKAJACK GAS TRANSMISSION COMPANY
FCC license extract, 12 Aug 2026
Licensee FRN on file with Regulatory Affairs. Extract for internal use; ULS is the record.
Page 1
Working extract of the station authorizations held by Nickajack Gas Transmission Company, keyed from the FCC ULS
reference copies by L. Roberts, 12 August 2026. One block for each call sign. Radio service MG (Microwave
Industrial/Business Pool), 47 CFR Part 101. All authorizations are active, with construction notifications accepted.
EIRP is the maximum authorized for the path, in dBm. The same value covers every modulation listed for the path.
WRXK412 Chattanooga Gas Control (CGC)
Hamilton County, TN. NAD83 35-02-55.4 N, 85-18-07.0 W. Ground 690 ft AMSL. Structure 180 ft AGL. Expires 2032-11-08. Frequency tolerance per
101.107.
Path
To
Transmit,
MHz
Pol.
Emission
Modulation
Max. EIRP,
dBm
Antenna, gain
dBi
AGL,
ft
Azimuth
001
RCM
WRXK413
11225.00
V
40M0D7W
QPSK to
256QAM,
adaptive
64.4
HX4-107, 40.4
150
274.2°
002
WOM
WRXK424
6286.19
H
30M0D7W
QPSK to
256QAM,
adaptive
68.5
HX8-59, 41.3
120
71.6°
WRXK413 Raccoon Mountain (RCM)
Marion County, TN. NAD83 35-03-18.4 N, 85-24-31.4 W. Ground 1650 ft AMSL. Structure 160 ft AGL. Expires 2032-11-08. Frequency tolerance per
101.107.
Path
To
Transmit,
MHz
Pol.
Emission
Modulation
Max. EIRP,
dBm
Antenna, gain
dBi
AGL,
ft
Azimuth
001
CGC
WRXK412
10735.00
V
40M0D7W
QPSK to
256QAM,
adaptive
64.4
HX4-107, 40.4
130
94.2°
002
WHM
WRXK415
5974.85
H
30M0D7W
QPSK to
256QAM,
adaptive
63.4
HX6-59, 38.9
140
327.1°
WRXK415 Whitwell Mountain (WHM)
Marion County, TN. NAD83 35-14-11.2 N, 85-33-07.8 W. Ground 1890 ft AMSL. Structure 200 ft AGL. Expires 2032-11-08. Frequency tolerance per
101.107.
Path
To
Transmit,
MHz
Pol.
Emission
Modulation
Max. EIRP,
dBm
Antenna, gain
dBi
AGL,
ft
Azimuth
001
RCM
WRXK413
6226.89
H
30M0D7W
QPSK to
256QAM,
adaptive
62.9
HX6-59, 38.9
165
147.1°
002
DCS WRXK416
11305.00
V
40M0D7W
QPSK to
256QAM,
adaptive
62.4
HX4-107, 40.4
175
28.9°
WRXK416 Dunlap Compressor Station (DCS)
Sequatchie County, TN. NAD83 35-20-45.0 N, 85-28-41.0 W. Ground 1010 ft AMSL. Structure 240 ft AGL. Expires 2032-11-15. Frequency tolerance
per 101.107.
Path
To
Transmit,
MHz
Pol.
Emission
Modulation
Max. EIRP,
dBm
Antenna, gain
dBi
AGL,
ft
Azimuth
001
WHM
WRXK415
10815.00
V
40M0D7W
QPSK to
256QAM,
adaptive
62.4
HX4-107, 40.4
180
209.0°
002
MWB
WRXK419
6034.15
V
30M0D7W
QPSK to
256QAM,
adaptive
64.8
HX6-59, 38.9
115
107.6°

--- page 2 of 3 ---
NICKAJACK GAS TRANSMISSION COMPANY
FCC license extract, 12 Aug 2026
Licensee FRN on file with Regulatory Affairs. Extract for internal use; ULS is the record.
Page 2
WRXK419 Mowbray Mountain (MWB)
Hamilton County, TN. NAD83 35-16-40.0 N, 85-13-00.0 W. Ground 1780 ft AMSL. Structure 200 ft AGL. Expires 2032-11-15. Frequency tolerance per
101.107.
Path
To
Transmit,
MHz
Pol.
Emission
Modulation
Max. EIRP,
dBm
Antenna, gain
dBi
AGL,
ft
Azimuth
001
DCS WRXK416
6286.19
V
30M0D7W
QPSK to
256QAM,
adaptive
65.2
HX6-59, 38.9
90
287.8°
002
GRY
WRXK421
6345.49
H
30M0D7W
QPSK to
256QAM,
adaptive
65.4
HX6-59, 38.9
125
32.8°
WRXK421 Graysville Ridge (GRY)
Rhea County, TN. NAD83 35-26-34.0 N, 85-05-10.0 W. Ground 1120 ft AMSL. Structure 220 ft AGL. Expires 2032-12-06. Frequency tolerance per
101.107.
Path
To
Transmit,
MHz
Pol.
Emission
Modulation
Max. EIRP,
dBm
Antenna, gain
dBi
AGL,
ft
Azimuth
001
MWB
WRXK419
6093.45
H
30M0D7W
QPSK to
256QAM,
adaptive
64.6
HX6-59, 38.9
170
212.9°
002
BIR WRXK422
10895.00
H
40M0D7W
QPSK to
256QAM,
adaptive
62.4
HX4-107, 40.4
185
127.8°
WRXK422 Birchwood (BIR)
Hamilton County, TN. NAD83 35-21-43.0 N, 84-57-30.0 W. Ground 960 ft AMSL. Structure 260 ft AGL. Expires 2032-12-06. Frequency tolerance per
101.107.
Path
To
Transmit,
MHz
Pol.
Emission
Modulation
Max. EIRP,
dBm
Antenna, gain
dBi
AGL,
ft
Azimuth
001
GRY
WRXK421
11385.00
H
40M0D7W
QPSK to
256QAM,
adaptive
62.4
HX4-107, 40.4
190
307.9°
002
WOM
WRXK424
6226.89
V
30M0D7W
QPSK to
256QAM,
adaptive
63.2
HX6-59, 38.9
210
192.9°
WRXK424 White Oak Mountain (WOM)
Hamilton County, TN. NAD83 35-07-25.0 N, 85-01-30.0 W. Ground 1390 ft AMSL. Structure 180 ft AGL. Expires 2032-12-13. Frequency tolerance per
101.107.
Path
To
Transmit,
MHz
Pol.
Emission
Modulation
Max. EIRP,
dBm
Antenna, gain
dBi
AGL,
ft
Azimuth
001
BIR WRXK422
5974.85
V
30M0D7W
QPSK to
256QAM,
adaptive
66.6
HX8-59, 41.3
130
12.9°
002
CGC
WRXK412
6034.15
H
30M0D7W
QPSK to
256QAM,
adaptive
68.1
HX8-59, 41.3
125
251.8°
003
CLE WRXK427
10975.00
V
40M0D7W
QPSK to
256QAM,
adaptive
62.4
HX4-107, 40.4
140
72.5°

--- page 3 of 3 ---
NICKAJACK GAS TRANSMISSION COMPANY
FCC license extract, 12 Aug 2026
Licensee FRN on file with Regulatory Affairs. Extract for internal use; ULS is the record.
Page 3
WRXK427 Cleveland Meter Station (CLE)
Bradley County, TN. NAD83 35-09-55.0 N, 84-51-48.0 W. Ground 905 ft AMSL. Structure 190 ft AGL. Expires 2033-01-10. Frequency tolerance per
101.107.
Path
To
Transmit,
MHz
Pol.
Emission
Modulation
Max. EIRP,
dBm
Antenna, gain
dBi
AGL,
ft
Azimuth
001
WOM
WRXK424
11465.00
V
40M0D7W
QPSK to
256QAM,
adaptive
62.4
HX4-107, 40.4
160
252.6°
```

## Hartwell\_antenna\_waveguide\_bulletin\_2217.pdf

[Open the file](inputs/Hartwell_antenna_waveguide_bulletin_2217.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
HARTWELL ANTENNA & CABLE CO.
Bulletin 2217
Hartwell Antenna & Cable Co.   Bulletin 2217
Page 1
HX series high performance shrouded antennas
Single-polarized, shrouded, with planar radome. Meets FCC Part 101 Category A for the bands shown. Gain and beamwidth
are mid-band unless stated.
Model
Band, GHz
Dia.,
ft
Gain low / mid / top, dBi
3 dB beam,
deg
Front to
back, dB
Cross-pol,
dB
Return loss,
dB
HX6-59
5.925-6.425
6
38.5 / 38.9 / 39.2
1.9
66
30
26.4
HX8-59
5.925-6.425
8
41.0 / 41.3 / 41.6
1.4
69
30
26.4
HX10-59
5.925-6.425
10
42.9 / 43.2 / 43.5
1.1
71
30
26.4
HX3-107
10.7-11.7
3
37.6 / 38.0 / 38.3
2.0
62
30
17.7
HX4-107
10.7-11.7
4
40.0 / 40.4 / 40.8
1.5
66
30
17.7
HX6-107
10.7-11.7
6
43.5 / 43.9 / 44.2
1.0
70
30
17.7
Mechanical
HX4
HX6
HX8
Net weight, lb
92
188
345
Operational wind, mph (deflection under 0.1°)
70
70
70
Survival wind, mph
125
125
125
Fine azimuth adjustment, deg
±15
±5
±5
Fine elevation adjustment, deg
±20
±5
±5
Feed input (59 models)
direct ODU slip-fit
CPR137G, 8 psig max
CPR137G, 8 psig max
HE63 elliptical waveguide
Corrugated copper, black polyethylene jacket, 5.85 to 7.125 GHz.
Frequency, GHz
Attenuation, dB per 100 ft
Attenuation, dB per 100 m
Group velocity, % c
5.925
1.39
4.56
77.1
6.175
1.35
4.43
79.2
6.425
1.32
4.33
81.0
6.775
1.28
4.20
83.2
Property
Value
Premium connectorized return loss, 5.925 to 6.425 GHz
26.4 dB (VSWR 1.10)
Minimum bend radius, E plane / H plane
10 in / 29 in
Maximum twist
2° per ft
Maximum operating pressure
10 psig
Hanger spacing, maximum
3.5 ft
Grounding
Kits at antenna, tower base and entry port; add one mid-run
above 200 ft

--- page 2 of 2 ---
HARTWELL ANTENNA & CABLE CO.
Bulletin 2217
Hartwell Antenna & Cable Co.   Bulletin 2217
Page 2
DryLine DL-3 wall-mount dehydrator
Membrane dehydrator for pressurized waveguide up to 60 cubic feet total.
Property
Value
Outlet pressure, adjustable
0.5 to 10 psig; factory set 7 psig
Compressor cut-in
1 psi below outlet set
Dew point at outlet
−40 °F or lower
Normal duty cycle on a tight line
under 10 %
Low-pressure alarm
Form C contact, adjustable 0.5 to 6 psig, factory set 1.5 psig
High-duty alarm
Form C contact, over 50 % in any hour
Membrane and filter service
every 24 months
Power
120 VAC, 85 W running
Set the outlet to suit the lowest-rated component on the line. Dry nitrogen may be used for temporary pressurization.
Hartwell Antenna & Cable Co., Bulletin 2217, 2021. Weights approximate.
```

## MSA\_NGT-26-0931\_Exhibit\_C\_service\_levels.docx

[Open the file](inputs/MSA_NGT-26-0931_Exhibit_C_service_levels.docx) · Word document, 38 KB

#### Exhibit C. Service levels for microwave maintenance

Contract administrator: Pedro Alvarado. Service starts 1 November 2026. Term 36 months.

C.1 The Contractor maintains the microwave equipment at nine sites to the Owner's current equipment standard (the "Standard"). The Standard sets the readings. If a reading is not in the Standard, the Contractor is not held to it.

C.2 Readings are sorted into three conditions, and the Standard shall say where each one starts:

| **Condition** | **What the Contractor does**                            | **Charge**                       |
|---------------|---------------------------------------------------------|----------------------------------|
| Normal        | Nothing                                                 | None                             |
| Scheduled     | On site within 10 business days, with a written finding | Included, up to 24 visits a year |
| Emergency     | On site within 4 hours, any day, any hour               | \$1,850 for each dispatch        |

C.3 If the Contractor is dispatched and the equipment was running as designed, the dispatch is charged and does not count against the Contractor's response record.

C.4 Readings come from the radio's own readback or from the Contractor's calibrated power meter (±0.5 dB). Where they disagree by more than 2 dB the meter governs.

C.5 The Contractor shall not change transmitter output, frequency, modulation, power mode or ATPC settings without written approval from the Owner. Lisa Roberts in Regulatory Affairs signs for anything that touches a license.

C.6 From the start date the Contractor restores equipment to the Standard at its own cost. Equipment that does not meet the Standard on the start date is excluded if the Owner lists it as an exception in or with the Standard, giving the temporary limit to use, who corrects it and by when.

C.7 Gas control (Floyd Delgado) opens all tickets. The Contractor's technicians see the Standard on tablets as a table they can sort and filter by site.

C.8 Spare radios are held at Chattanooga Gas Control. The Contractor supplies test equipment, climbing gear and consumables.

## PowerCrest\_battery\_rectifier\_PC-FTLF-09.pdf

[Open the file](inputs/PowerCrest_battery_rectifier_PC-FTLF-09.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
POWERCREST DC SYSTEMS
Publication PC-FTLF-09, rev. E
PowerCrest DC Systems   PC-FTLF-09 rev. E
Page 1
PowerCrest FT series front-terminal batteries (VRLA, AGM)
12 V monoblocs for 48 V telecom strings of four. Ratings below are for new batteries after three cycles.
Amps per string to 1.75 V per cell,
77 °F
1 h
2 h
3 h
4 h
5 h
6 h
8 h
10 h
20 h
FT100
62.0
36.5
26.5
21.0
17.5
15.1
12.0
10.0
5.4
FT170
107.0
63.5
45.5
36.0
30.0
25.9
20.6
17.0
9.2
Cell temperature, °F
77
68
60
50
40
32
Available capacity, % of 77 °F value (4 to 10 h rates)
100
95
90
84
77
70
Charging and limits
Value
Float voltage
2.27 V per cell at 77 °F (54.5 V per string)
Temperature compensation
−3 mV per cell per °C (−72 mV per °C per string), upper limit 56.4 V
Freshening charge
2.35 V per cell, 12 to 24 h
Recommended end voltage, 4 to 10 h rates
1.75 to 1.80 V per cell
Design life in float service
12 years at 77 °F
Float life effect of heat
halved for each 15 °F above 77 °F
PowerCrest LF100-15 lithium iron phosphate module
48 V nominal, 15 cells in series, internal battery management system (BMS). 3 RU rack mount, up to 8 in parallel.
Property
Value
Rated capacity
100 Ah, at loads up to 50 A and cell temperatures of 41 to 113 °F
Charge and float voltage
53.5 V, ±0.5 V
Temperature compensation
None. Disable at the rectifier.
Equalize or boost charge
Not permitted
BMS overvoltage disconnect
55.5 V; opens the module until reset or voltage falls below 54.0 V for 10 min
BMS undervoltage disconnect
42.0 V
Recommended load disconnect
45.0 V
Charge cutoff at low temperature
32 °F
Monitoring
RS-485 and Form C alarm contact

--- page 2 of 2 ---
POWERCREST DC SYSTEMS
Publication PC-FTLF-09, rev. E
PowerCrest DC Systems   PC-FTLF-09 rev. E
Page 2
PowerCrest RX-48 rectifier shelf
Modular, hot-swap, 120/208/240 VAC input, with CX-2 controller.
Property
Value
Module output
30 A at 54 V, 93 % efficiency
Shelf capacity
4 modules, N+1 recommended
Voltage range
−42 to −58 V, set in 0.1 V steps
Regulation
±0.5 %
Current limit
settable, 10 to 100 %
Temperature compensation
0 to 5 mV per cell per °C, referenced to 77 °F (25 °C), by battery probe; on/off
Low-voltage disconnect (LVD)
40.0 to 48.0 V, reconnect 4 V above
Alarm relays
AC fail, module fail, high voltage, low voltage, battery on discharge, LVD open
Factory settings
54.5 V float; compensation on at 3 mV; LVD 43.2 V; low-voltage alarm 48.0 V
PowerCrest DC Systems, Publication PC-FTLF-09, rev. E, 2023.
```

## TS-410\_Rev\_C\_Microwave\_Radio\_Equipment.docx

[Open the file](inputs/TS-410_Rev_C_Microwave_Radio_Equipment.docx) · Word document, 40 KB

**Microwave Radio Equipment: Technical Specification and Operating Standard**

| **Document** | **Revision** | **Effective** | **Owner**           | **Approved**                 |
|--------------|--------------|---------------|---------------------|------------------------------|
| TS-410       | C            | 22 June 2009  | Telecom Engineering | G. Haskell, Manager, Telecom |

#### 1. Scope

1.1 This standard covers the private microwave system used for gas control telemetry, dispatch voice and corporate data. It states what the equipment is, the values it shall be operated at, and the limits outside which it shall be corrected.

1.2 It applies to radios, antennas, waveguide, pressurization, DC plant and alarms at all microwave sites.

#### 2. References

2.1 47 CFR Part 94, Private Operational-Fixed Microwave Service.

2.2 ANSI C95.1-1982, radio frequency exposure. Limit 5 mW/cm² averaged over 6 minutes at microwave frequencies, for all persons.

2.3 TIA/EIA-222-F, structural standard for antenna towers.

2.4 Farragut DM-6 instruction manual, issue 4.

#### 3. General requirements

3.1 Shelters shall be held between 40 and 90 °F.

3.2 Site ground resistance shall not exceed 5 ohms. Antenna supports, waveguide and equipment frames shall be bonded to the site ground ring.

3.3 Each hop shall have a data sheet (section 9) kept at both ends.

3.4 No transmitter shall be operated above the values on the station license.

#### 4. Radio

4.1 The radio is the Farragut DM-6, 6 GHz, three DS3, 64QAM, non-protected or hot standby.

| **Characteristic**                 | **Requirement**          |
|------------------------------------|--------------------------|
| Transmitter output at antenna port | +29.0 dBm                |
| Frequency tolerance                | ±0.005 %                 |
| Emission                           | 30M0D7W                  |
| Receiver threshold, BER 1 x 10⁻⁶   | −75.0 dBm                |
| Payload                            | 3 DS3 plus 1 DS1 wayside |
| Power                              | −48 V, 4.1 A             |

4.2 Radios shall run error free when not faded. Residual BER shall be 1 x 10⁻¹⁰ or better.

4.3 Hot standby units shall be tested by forced switch twice a year.

4.4 Flat fade margin shall be at least 30 dB on every hop. It is measured from the unfaded received signal to the 1 x 10⁻⁶ threshold for the committed payload, and it applies with either hot standby unit in service.

4.5 Dual units on a common antenna shall be treated as one transmitter for licensing.

#### 5. Antenna and waveguide

5.1 Waveguide shall be kept under dry air at 6 to 8 psig. Pressure below 4 psig shall alarm.

5.2 Antenna system return loss shall be 23 dB or better across the channel.

5.3 Antennas shall be aligned for maximum received signal.

#### 6. DC plant

6.1 Nominal voltage is 48 V, positive ground. Float is 54.5 V at 77 °F.

6.2 Battery reserve shall be at least 8 hours at the site load. Where a permanent standby generator is installed, 4 hours is enough.

6.3 The low-voltage disconnect shall be set at 43.2 V.

6.4 Rectifiers shall be arranged so that one module can fail without dropping load.

#### 7. Operating limits

7.1 Received signal shall be within 5 dB of the commissioning value.

7.2 Transmitter output shall be within 1 dB of the rated output.

7.3 A hop that does not meet 4.4 shall be reported to Telecom Engineering.

#### 8. Alarms

8.1 Each site shall report radio fail, low received signal, low waveguide pressure, rectifier fail, low battery voltage, commercial power fail and shelter door to gas control.

8.2 The low received signal alarm shall be set at −60 dBm.

#### 9. Hop data sheet

One for each end of each hop. The form is below. Attach as Appendix A.

| **Item**                                     | **Value** |
|----------------------------------------------|-----------|
| Hop, end, call sign                          |           |
| Transmit and receive frequency, polarization |           |
| Antenna model, height, azimuth               |           |
| Transmitter output                           |           |
| Licensed EIRP                                |           |
| Received signal, unfaded                     |           |
| Fade margin                                  |           |
| Waveguide length and loss                    |           |
| Battery type and reserve                     |           |

#### 10. Revision record

| **Rev.** | **Date**    | **Change**                                                                                        |
|----------|-------------|---------------------------------------------------------------------------------------------------|
| A        | March 1991  | First issue                                                                                       |
| B        | August 1998 | DM-6 digital radio replaces analog                                                                |
| C        | June 2009   | Fade margin rule added at 4.4. Battery reserve raised from 6 to 8 hours. References not reviewed. |

## commissioning\_records\_2023.xlsx

[Open the file](inputs/commissioning_records_2023.xlsx) · Excel workbook, 17 KB

**Sheet: NJ-01**

| Link commissioning record   NJ-01   CGC to RCM |   |   |
|---|---|---|
| Date | 2023-03-14 |   |
| Installer | Tri-Ridge Microwave Installers, Inc. |   |
| Crew lead | Andre Ford |   |
| Weather | Clear |   |
| Time of readings | 11:40 |   |
| Item | End A: CGC | End B: RCM |
| Transmitter on line | A | A |
| Tx setpoint, dBm | 20 | 20 |
| Tx power readback, dBm | 19.8 | 19.9 |
| ATPC | Off | Off |
| ACM top profile | 256QAM | 256QAM |
| RSL unit A, dBm | -31.3 | -32.2 |
| Antenna | HX4-107 | HX4-107 |
| Azimuth as left, deg true (GPS compass) | 274.3 | 94.2 |
| ODU to IDU cable, ft | 165 | 150 |
| Errored seconds, 24 h | 0 | 0 |
| Path calculation RSL | not supplied to crew | not supplied to crew |
| Remarks | None. |   |
| Result | ACCEPTED |   |
| Signed | A. Ford / W. Moretti |   |

**Sheet: NJ-02**

| Link commissioning record   NJ-02   RCM to WHM |   |   |
|---|---|---|
| Date | 2023-03-22 |   |
| Installer | Tri-Ridge Microwave Installers, Inc. |   |
| Crew lead | Andre Ford |   |
| Weather | Clear |   |
| Time of readings | 13:55 |   |
| Item | End A: RCM | End B: WHM |
| Transmitter on line | A | A |
| Tx setpoint, dBm | 27 | 27 |
| Tx power readback, dBm | 26.8 | 27.2 |
| ATPC | Off | Off |
| ACM top profile | 256QAM | 256QAM |
| RSL unit A, dBm | -36 | -36.1 |
| Antenna | HX6-59 | HX6-59 |
| Azimuth as left, deg true (GPS compass) | 327 | 146.9 |
| Feeder return loss, dB | 26.7 | 27.3 |
| Errored seconds, 24 h | 0 | 0 |
| Path calculation RSL | not supplied to crew | not supplied to crew |
| Remarks | Guy at WHM retensioned before final peak. 24 h BER clean. |   |
| Result | ACCEPTED |   |
| Signed | A. Ford / W. Moretti |   |

**Sheet: NJ-03**

| Link commissioning record   NJ-03   WHM to DCS |   |   |
|---|---|---|
| Date | 2023-03-30 |   |
| Installer | Tri-Ridge Microwave Installers, Inc. |   |
| Crew lead | Andre Ford |   |
| Weather | Clear, light wind |   |
| Time of readings | 14:05 |   |
| Item | End A: WHM | End B: DCS |
| Transmitter on line | A | A |
| Tx setpoint, dBm | 22 | 22 |
| Tx power readback, dBm | 10.8 | 10.4 |
| ATPC | On | On |
| ACM top profile | 256QAM | 256QAM |
| RSL unit A, dBm | -45.1 | -45.4 |
| Antenna | HX4-107 | HX4-107 |
| Azimuth as left, deg true (GPS compass) | 28.8 | 209.1 |
| ODU to IDU cable, ft | 180 | 205 |
| Errored seconds, 24 h | 0 | 0 |
| Path calculation RSL | not supplied to crew | not supplied to crew |
| Remarks | Link up first try. 24 h BER clean. ATPC left on as ordered. |   |
| Result | ACCEPTED |   |
| Signed | A. Ford / W. Moretti |   |

**Sheet: NJ-04**

| Link commissioning record   NJ-04   DCS to MWB |   |   |
|---|---|---|
| Date | 2023-04-13 |   |
| Installer | Tri-Ridge Microwave Installers, Inc. |   |
| Crew lead | Andre Ford |   |
| Weather | Overcast, dry |   |
| Time of readings | 13:55 |   |
| Item | End A: DCS | End B: MWB |
| Transmitter on line | B | A |
| Tx setpoint, dBm | 28 | 28 |
| Tx power readback, dBm | 28 | 27.8 |
| ATPC | Off | Off |
| ACM top profile | 256QAM | 256QAM |
| RSL unit A, dBm | -37.6 | -43.6 |
| RSL unit B, dBm | -42.9 | -48.5 |
| Antenna | HX6-59 | HX6-59 |
| Azimuth as left, deg true (GPS compass) | 107.4 | 287.9 |
| Feeder return loss, dB | 27.5 | 27.3 |
| Errored seconds, 24 h | 0 | 0 |
| Path calculation RSL | not supplied to crew | not supplied to crew |
| Remarks | DCS switched to B for HSB test and left there for the readings. Both switch directions under 50 ms. 24 h BER clean. |   |
| Result | ACCEPTED |   |
| Signed | A. Ford / W. Moretti |   |

**Sheet: NJ-05**

| Link commissioning record   NJ-05   MWB to GRY |   |   |
|---|---|---|
| Date | 2023-04-26 |   |
| Installer | Tri-Ridge Microwave Installers, Inc. |   |
| Crew lead | Andre Ford |   |
| Weather | Clear |   |
| Time of readings | 13:20 |   |
| Item | End A: MWB | End B: GRY |
| Transmitter on line | A | A |
| Tx setpoint, dBm | 29 | 29 |
| Tx power readback, dBm | 18.2 | 17.8 |
| ATPC | On | On |
| ACM top profile | 256QAM | 256QAM |
| RSL unit A, dBm | -45.1 | -45.4 |
| Antenna | HX6-59 | HX6-59 |
| Azimuth as left, deg true (GPS compass) | 32.7 | 213 |
| Feeder return loss, dB | 27.8 | 25.8 |
| Errored seconds, 24 h | 0 | 0 |
| Path calculation RSL | not supplied to crew | not supplied to crew |
| Remarks | ATPC on as ordered. Old waveguide at GRY swept, return loss 25.8 dB, ok. 24 h BER clean. |   |
| Result | ACCEPTED |   |
| Signed | A. Ford / W. Moretti |   |

**Sheet: NJ-06**

| Link commissioning record   NJ-06   GRY to BIR |   |   |
|---|---|---|
| Date | 2023-05-04 |   |
| Installer | Tri-Ridge Microwave Installers, Inc. |   |
| Crew lead | Andre Ford |   |
| Weather | Clear |   |
| Time of readings | 11:40 |   |
| Item | End A: GRY | End B: BIR |
| Transmitter on line | A | A |
| Tx setpoint, dBm | 22 | 22 |
| Tx power readback, dBm | 22.2 | 22.1 |
| ATPC | Off | Off |
| ACM top profile | 256QAM | 256QAM |
| RSL unit A, dBm | -34.6 | -34.3 |
| Antenna | HX4-107 | HX4-107 |
| Azimuth as left, deg true (GPS compass) | 127.7 | 307.8 |
| ODU to IDU cable, ft | 180 | 150 |
| Errored seconds, 24 h | 0 | 0 |
| Path calculation RSL | not supplied to crew | not supplied to crew |
| Remarks | None. |   |
| Result | ACCEPTED |   |
| Signed | A. Ford / W. Moretti |   |

**Sheet: NJ-07**

| Link commissioning record   NJ-07   BIR to WOM |   |   |
|---|---|---|
| Date | 2023-05-17 |   |
| Installer | Tri-Ridge Microwave Installers, Inc. |   |
| Crew lead | Andre Ford |   |
| Weather | Clear, windy |   |
| Time of readings | 13:55 |   |
| Item | End A: BIR | End B: WOM |
| Transmitter on line | A | A |
| Tx setpoint, dBm | 28 | 28 |
| Tx power readback, dBm | 28.1 | 28.1 |
| ATPC | Off | Off |
| ACM top profile | 256QAM | 256QAM |
| RSL unit A, dBm | -56.1 | -55.7 |
| Antenna | HX6-59 | HX8-59 |
| Azimuth as left, deg true (GPS compass) | 193 | 15.2 |
| Feeder return loss, dB | 26.8 | 26.9 |
| Errored seconds, 24 h | 0 | 0 |
| Path calculation RSL | not supplied to crew | not supplied to crew |
| Remarks | Wind 15 to 20 mph at WOM. Peaked azimuth then elevation, both ends, until no more improvement. 256QAM both ways, 24 h BER clean. Accepted. |   |
| Result | ACCEPTED |   |
| Signed | A. Ford / W. Moretti |   |

**Sheet: NJ-08**

| Link commissioning record   NJ-08   WOM to CGC |   |   |
|---|---|---|
| Date | 2023-05-25 |   |
| Installer | Tri-Ridge Microwave Installers, Inc. |   |
| Crew lead | Andre Ford |   |
| Weather | Overcast, dry |   |
| Time of readings | 14:05 |   |
| Item | End A: WOM | End B: CGC |
| Transmitter on line | A | A |
| Tx setpoint, dBm | 27 | 27 |
| Tx power readback, dBm | 26.8 | 26.8 |
| ATPC | Off | Off |
| ACM top profile | 256QAM | 256QAM |
| RSL unit A, dBm | -34.5 | -35.6 |
| RSL unit B, dBm | -40.6 | -40.2 |
| Antenna | HX8-59 | HX8-59 |
| Azimuth as left, deg true (GPS compass) | 251.8 | 71.4 |
| Feeder return loss, dB | 27.9 | 27.4 |
| Errored seconds, 24 h | 0 | 0 |
| Path calculation RSL | not supplied to crew | not supplied to crew |
| Remarks | None. 24 h BER clean. |   |
| Result | ACCEPTED |   |
| Signed | A. Ford / W. Moretti |   |

**Sheet: NJ-09**

| Link commissioning record   NJ-09   WOM to CLE |   |   |
|---|---|---|
| Date | 2023-06-08 |   |
| Installer | Tri-Ridge Microwave Installers, Inc. |   |
| Crew lead | Andre Ford |   |
| Weather | Clear |   |
| Time of readings | 13:20 |   |
| Item | End A: WOM | End B: CLE |
| Transmitter on line | A | A |
| Tx setpoint, dBm | 22 | 22 |
| Tx power readback, dBm | 22 | 21.9 |
| ATPC | Off | Off |
| ACM top profile | 256QAM | 256QAM |
| RSL unit A, dBm | -34.5 | -42.7 |
| Antenna | HX4-107 | HX4-107 |
| Azimuth as left, deg true (GPS compass) | 72.6 | 252.5 |
| ODU to IDU cable, ft | 165 | 195 |
| Errored seconds, 24 h | 0 | 0 |
| Path calculation RSL | not supplied to crew | not supplied to crew |
| Remarks | CLE reads a few dB under WOM. 256QAM both ways, 24 h BER clean. Accepted. |   |
| Result | ACCEPTED |   |
| Signed | A. Ford / W. Moretti |   |

## dc\_plant\_and\_walkdown\_2026-08.xlsx

[Open the file](inputs/dc_plant_and_walkdown_2026-08.xlsx) · Excel workbook, 8 KB

**Sheet: DC plant**

| DC plant survey, 17 to 28 August 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| W. Moretti. Loads by clamp meter, everything on. Shelter temperatures from the thermostat logger. Last column is rated Ah divided by load. |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Battery model | Strings or modules | Battery year | Load on battery bus, A at float | Float voltage, V at 77 °F ref. | Temp. compensation | LVD, V | Equalize | Rectifier modules, 30 A | Shelter low, °F (last winter) | Shelter high, °F (this summer) | Rated Ah / load, h |
| CGC | FT170 | 2 | 2022 | 31.4 | 54.4 | on, 3 mV | 43.2 | Off | 3 | 68 | 76 | 10.8 |
| RCM | FT100 | 2 | 2023 | 12.6 | 54.5 | on, 3 mV | 43.2 | Off | 2 | 50 | 84 | 15.9 |
| WHM | FT170 | 1 | 2023 | 10.8 | 54.4 | on, 3 mV | 43.2 | Off | 2 | 50 | 83 | 15.7 |
| DCS | FT170 | 1 | 2021 | 17.2 | 54.4 | on, 3 mV | 43.2 | Auto, 56.4 V every 90 days | 2 | 60 | 86 | 9.9 |
| MWB | FT170 | 2 | 2020 | 34.2 | 54.4 | on, 3 mV | 43.2 | Off | 4 | 50 | 85 | 9.9 |
| GRY | FT100 | 1 | 2022 | 10.4 | 54.4 | on, 3 mV | 43.2 | Off | 2 | 50 | 88 | 9.6 |
| BIR | LF100-15 | 2 | 2025 | 11.9 | 54.4 | on, 3 mV | 43.2 | Auto, 56.4 V every 90 days | 2 | 46 | 84 | 16.8 |
| WOM | FT170 | 3 | 2022 | 33 | 54.4 | on, 3 mV | 43.2 | Off | 4 | 50 | 82 | 15.5 |
| CLE | FT100 | 1 | 2023 | 5.6 | 54.4 | on, 3 mV | 43.2 | Off | 2 | 50 | 91 | 17.9 |

**Sheet: Walkdown**

| Site walkdown, 17 to 28 August 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| W. Moretti |   |   |   |   |   |   |   |
| Site | Waveguide pressure, psig | Outlet setting, psig | Compressor | Low-pressure alarm wired to NMS | Ground resistance, ohms | Lightning kits | Remarks |
| CGC | 6.5 | 6.5 | idle | Yes | 1.8 | OK | Clean. No issues. |
| RCM | 6 | 6 | idle | Yes | 4.6 | OK | One obstruction light out on tower, reported to tower contractor. |
| WHM | 7 | 7 | idle | Yes | 4.1 | OK | Fence needs repair on north side. |
| DCS | 6.5 | 6.5 | idle | Yes | 1.2 | OK | Old DM-6 bay still in the way. Radios ok. |
| MWB | 6 | 6 | idle | Yes | 3.9 | OK | Router and the two-way repeater were moved onto this plant last year. Batteries clean, no swelling. |
| GRY | 0.8 | 6 | running | No | 3.3 | OK | Compressor running when I got there and still running an hour later when I left. Alarm contact not landed on anything. |
| BIR | 6.5 | 6.5 | idle | Yes | 2.7 | OK | New lithium modules look good. Rectifier left like it was. Alarm log shows battery disconnect and reconnect, 5 times in January and February. |
| WOM | 6.5 | 6.5 | idle | Yes | 4.4 | OK | NJ-08 on B transmitter since the 8/9 storm. A shows healthy, nobody has switched it back. Antennas and hardware tight. |
| CLE | n/a |   | n/a | n/a | 2.9 | OK | Cabinet fan noisy. ODU connectors dry and tight. |

## microwave\_network\_data.xlsx

[Open the file](inputs/microwave_network_data.xlsx) · Excel workbook, 13 KB

**Sheet: Sites**

| Microwave sites |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Coordinates from the 2022 tower survey. |   |   |   |   |   |   |   |   |   |   |
| Code | Site | County | Call sign | Lat (NAD83) | Lon (NAD83) | Ground, ft AMSL | Structure, ft AGL | Shelter | Standby generator | Access |
| CGC | Chattanooga Gas Control | Hamilton | WRXK412 | 35.0487 | -85.3019 | 690 | 180 | Equipment room 214, HQ annex | Yes, gas | Badge, escort after 1800 |
| RCM | Raccoon Mountain | Marion | WRXK413 | 35.0551 | -85.4087 | 1650 | 160 | Concrete shelter 10x12 | No | Gate key K-11 |
| WHM | Whitwell Mountain | Marion | WRXK415 | 35.2364 | -85.5522 | 1890 | 200 | Concrete shelter 10x12 | No | Gate key K-11, 4WD in winter |
| DCS | Dunlap Compressor Station | Sequatchie | WRXK416 | 35.3458 | -85.4781 | 1010 | 240 | Control building | Yes, gas | Compressor station orientation required |
| MWB | Mowbray Mountain | Hamilton | WRXK419 | 35.2778 | -85.2167 | 1780 | 200 | Concrete shelter 10x12 | No | Gate key K-14 |
| GRY | Graysville Ridge | Rhea | WRXK421 | 35.4428 | -85.0861 | 1120 | 220 | Concrete shelter 10x12 | No | Gate key K-15, locked by landowner Nov to Jan (deer season) |
| BIR | Birchwood | Hamilton | WRXK422 | 35.3619 | -84.9583 | 960 | 260 | Concrete shelter 10x12 | No | Gate key K-15 |
| WOM | White Oak Mountain | Hamilton | WRXK424 | 35.1236 | -85.025 | 1390 | 180 | Concrete shelter 10x12 | No | Shared road, code from gas control |
| CLE | Cleveland Meter Station | Bradley | WRXK427 | 35.1653 | -84.8633 | 905 | 190 | Outdoor cabinet | No | Meter yard key |

**Sheet: Paths**

| Microwave paths, end A to end B |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Azimuth and length from survey coordinates. "Other fixed loss" is connectors, flex and transition. 1+1 coupler loss is not included. Clearance checked against 2022 survey, trees at 80 ft. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hop | End A | End B | Length, km | Band | Protection | Pol. | True azimuth A to B, deg | True azimuth B to A, deg | Antenna A | AGL A, ft | Antenna B | AGL B, ft | HE63 waveguide A, ft | HE63 waveguide B, ft | Other fixed loss A, dB |
| NJ-01 | CGC | RCM | 9.75 | 11 GHz | 1+0 | V | 274.2 | 94.2 | HX4-107 | 150 | HX4-107 | 130 |   |   | 0 |
| NJ-02 | RCM | WHM | 24.01 | 6 GHz | 1+0 | H | 327.1 | 147.1 | HX6-59 | 140 | HX6-59 | 165 | 145 | 185 | 0.5 |
| NJ-03 | WHM | DCS | 13.9 | 11 GHz | 1+0 | V | 28.9 | 209 | HX4-107 | 175 | HX4-107 | 180 |   |   | 0 |
| NJ-04 | DCS | MWB | 24.9 | 6 GHz | 1+1 | V | 107.6 | 287.8 | HX6-59 | 115 | HX6-59 | 90 | 145 | 120 | 0.5 |
| NJ-05 | MWB | GRY | 21.84 | 6 GHz | 1+0 | H | 32.8 | 212.9 | HX6-59 | 125 | HX6-59 | 170 | 150 | 205 | 0.5 |
| NJ-06 | GRY | BIR | 14.66 | 11 GHz | 1+0 | H | 127.8 | 307.9 | HX4-107 | 185 | HX4-107 | 190 |   |   | 0 |
| NJ-07 | BIR | WOM | 27.18 | 6 GHz | 1+0 | V | 192.9 | 12.9 | HX6-59 | 210 | HX8-59 | 130 | 240 | 160 | 0.5 |
| NJ-08 | WOM | CGC | 26.54 | 6 GHz | 1+1 | H | 251.8 | 71.6 | HX8-59 | 125 | HX8-59 | 120 | 155 | 130 | 0.5 |
| NJ-09 | WOM | CLE | 15.41 | 11 GHz | 1+0 | V | 72.5 | 252.6 | HX4-107 | 140 | HX4-107 | 160 |   |   | 0 |

… (more columns in the original file)

**Sheet: Inventory**

| Equipment in service and spares |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| From the asset register, 31 August 2026. |   |   |   |   |   |   |   |   |   |
| Site | Hop | Item | Maker | Model | Serial | Qty | Installed | Status | Remarks |
| CGC | NJ-01 | Radio, unit A | Calloway | CM-1100s | C1122155 | 1 | 2023 | In service |   |
| CGC | NJ-01 | Antenna | Hartwell | HX4-107 | H70424 | 1 | 2023 | In service |   |
| CGC | NJ-08 | Radio, unit A | Calloway | CM-6000i | C622821 | 1 | 2023 | In service |   |
| CGC | NJ-08 | Radio, unit B | Calloway | CM-6000i | C622858 | 1 | 2023 | In service | HSB-C coupler, standby arm |
| CGC | NJ-08 | Antenna | Hartwell | HX8-59 | H70671 | 1 | 2023 | In service |   |
| CGC | NJ-08 | Waveguide, ft | Hartwell | HE63 |   | 130 | 2023 | In service |   |
| CGC |   | Dehydrator | Hartwell | DryLine DL-3 | D3350 | 1 | 2023 | In service |   |
| CGC |   | Battery, strings of four | PowerCrest | FT170 |   | 2 | 2022 | In service |   |
| CGC |   | Rectifier modules | PowerCrest | RX-48, CX-2 controller |   | 3 | 2022 | In service |   |
| CGC |   | Radio, spare unit | Calloway | CM-6000i | C624870 | 1 | 2023 | Spare, room 214 |   |
| CGC |   | Radio, spare IDU and ODU | Calloway | CM-1100s | C1124911 | 1 | 2023 | Spare, room 214 | ODU is low-band transmit; no high-band spare |
| RCM | NJ-01 | Radio, unit A | Calloway | CM-1100s | C1122192 | 1 | 2023 | In service |   |
| RCM | NJ-01 | Antenna | Hartwell | HX4-107 | H70437 | 1 | 2023 | In service |   |
| RCM | NJ-02 | Radio, unit A | Calloway | CM-6000i | C622229 | 1 | 2023 | In service |   |
| RCM | NJ-02 | Antenna | Hartwell | HX6-59 | H70450 | 1 | 2023 | In service |   |
| RCM | NJ-02 | Waveguide, ft | Hartwell | HE63 |   | 145 | 2023 | In service |   |
| RCM |   | Dehydrator | Hartwell | DryLine DL-3 | D3351 | 1 | 2023 | In service |   |
| RCM |   | Battery, strings of four | PowerCrest | FT100 |   | 2 | 2023 | In service |   |
| RCM |   | Rectifier modules | PowerCrest | RX-48, CX-2 controller |   | 2 | 2022 | In service |   |
| WHM | NJ-02 | Radio, unit A | Calloway | CM-6000i | C622266 | 1 | 2023 | In service |   |
| WHM | NJ-02 | Antenna | Hartwell | HX6-59 | H70463 | 1 | 2023 | In service |   |
| WHM | NJ-02 | Waveguide, ft | Hartwell | HE63 |   | 185 | 2023 | In service |   |
| WHM | NJ-03 | Radio, unit A | Calloway | CM-1100s | C1122303 | 1 | 2023 | In service |   |
| WHM | NJ-03 | Antenna | Hartwell | HX4-107 | H70476 | 1 | 2023 | In service |   |
| WHM |   | Dehydrator | Hartwell | DryLine DL-3 | D3352 | 1 | 2023 | In service |   |
| WHM |   | Battery, strings of four | PowerCrest | FT170 |   | 1 | 2023 | In service |   |
| WHM |   | Rectifier modules | PowerCrest | RX-48, CX-2 controller |   | 2 | 2022 | In service |   |
| DCS | NJ-03 | Radio, unit A | Calloway | CM-1100s | C1122340 | 1 | 2023 | In service |   |
| DCS | NJ-03 | Antenna | Hartwell | HX4-107 | H70489 | 1 | 2023 | In service |   |
| DCS | NJ-04 | Radio, unit A | Calloway | CM-6000i | C622377 | 1 | 2023 | In service |   |
| DCS | NJ-04 | Radio, unit B | Calloway | CM-6000i | C622414 | 1 | 2023 | In service | HSB-C coupler, standby arm |
| DCS | NJ-04 | Antenna | Hartwell | HX6-59 | H70515 | 1 | 2023 | In service |   |
| DCS | NJ-04 | Waveguide, ft | Hartwell | HE63 |   | 145 | 2023 | In service |   |
| DCS |   | Dehydrator | Hartwell | DryLine DL-3 | D3353 | 1 | 2023 | In service |   |
| DCS |   | Battery, strings of four | PowerCrest | FT170 |   | 1 | 2021 | In service |   |
| DCS |   | Rectifier modules | PowerCrest | RX-48, CX-2 controller |   | 2 | 2022 | In service |   |
| DCS |   | Radio | Farragut | DM-6 | 0417 | 2 | 1998 | Dead, not removed | Old DS3 radio, power pulled |
| MWB | NJ-04 | Radio, unit A | Calloway | CM-6000i | C622451 | 1 | 2023 | In service |   |
| MWB | NJ-04 | Radio, unit B | Calloway | CM-6000i | C622488 | 1 | 2023 | In service | HSB-C coupler, standby arm |
| MWB | NJ-04 | Antenna | Hartwell | HX6-59 | H70541 | 1 | 2023 | In service |   |
| MWB | NJ-04 | Waveguide, ft | Hartwell | HE63 |   | 120 | 2023 | In service |   |
| MWB | NJ-05 | Radio, unit A | Calloway | CM-6000i | C622525 | 1 | 2023 | In service |   |
| MWB | NJ-05 | Antenna | Hartwell | HX6-59 | H70554 | 1 | 2023 | In service |   |
| MWB | NJ-05 | Waveguide, ft | Hartwell | HE63 |   | 150 | 2023 | In service |   |
| MWB |   | Dehydrator | Hartwell | DryLine DL-3 | D3354 | 1 | 2023 | In service |   |
| MWB |   | Battery, strings of four | PowerCrest | FT170 |   | 2 | 2020 | In service |   |
| MWB |   | Rectifier modules | PowerCrest | RX-48, CX-2 controller |   | 4 | 2022 | In service |   |
| GRY | NJ-05 | Radio, unit A | Calloway | CM-6000i | C622562 | 1 | 2023 | In service |   |
| GRY | NJ-05 | Antenna | Hartwell | HX6-59 | H70567 | 1 | 2023 | In service |   |
| GRY | NJ-05 | Waveguide, ft | Hartwell | HE63 |   | 205 | 2014 | In service | Reused from DM-6 system, new connectors 2023 |
| GRY | NJ-06 | Radio, unit A | Calloway | CM-1100s | C1122599 | 1 | 2023 | In service |   |
| GRY | NJ-06 | Antenna | Hartwell | HX4-107 | H70580 | 1 | 2023 | In service |   |
| GRY |   | Dehydrator | Hartwell | DryLine DL-3 | D3355 | 1 | 2021 | In service | Membrane service last recorded 11/2022 |
| GRY |   | Battery, strings of four | PowerCrest | FT100 |   | 1 | 2022 | In service |   |
| GRY |   | Rectifier modules | PowerCrest | RX-48, CX-2 controller |   | 2 | 2022 | In service |   |
| BIR | NJ-06 | Radio, unit A | Calloway | CM-1100s | C1122636 | 1 | 2023 | In service |   |
| BIR | NJ-06 | Antenna | Hartwell | HX4-107 | H70593 | 1 | 2023 | In service |   |

… (23 more rows in the original file)

## nms\_daily\_levels\_2026-07\_2026-08.csv

[Open the file](inputs/nms_daily_levels_2026-07_2026-08.csv) · CSV table, 92 KB

| date | hop | site | far\_site | rx\_unit | rsl\_median\_dbm | rsl\_min\_dbm | rsl\_max\_dbm | acm\_lowest\_profile | local\_tx\_unit\_on\_line | local\_tx\_median\_dbm | local\_tx\_max\_dbm | errored\_s | unavail\_s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-07-01 | NJ-01 | CGC | RCM | A | -32.3 | -34.1 | -30.8 | 256QAM | A | 20.1 | 20.1 | 0 | 0 |
| 2026-07-01 | NJ-01 | RCM | CGC | A | -32.3 | -34.0 | -30.5 | 256QAM | A | 20.0 | 20.1 | 0 | 0 |
| 2026-07-01 | NJ-02 | RCM | WHM | A | -36.5 | -38.2 | -33.5 | 256QAM | A | 27.0 | 27.1 | 0 | 0 |
| 2026-07-01 | NJ-02 | WHM | RCM | A | -36.1 | -37.9 | -33.1 | 256QAM | A | 27.0 | 27.1 | 0 | 0 |
| 2026-07-01 | NJ-03 | WHM | DCS | A | -44.9 | -46.3 | -44.0 | 256QAM | A | 10.3 | 12.2 | 0 | 0 |
| 2026-07-01 | NJ-03 | DCS | WHM | A | -45.2 | -46.3 | -43.9 | 256QAM | A | 10.4 | 12.1 | 0 | 0 |
| 2026-07-01 | NJ-04 | DCS | MWB | A | -38.6 | -49.3 | -36.4 | 256QAM | A | 28.1 | 28.1 | 0 | 0 |
| 2026-07-01 | NJ-04 | DCS | MWB | B | -43.1 | -53.8 | -40.6 | 256QAM | A | 28.1 | 28.1 | 0 | 0 |
| 2026-07-01 | NJ-04 | MWB | DCS | A | -37.4 | -47.7 | -36.3 | 256QAM | A | 28.0 | 28.0 | 0 | 0 |
| 2026-07-01 | NJ-04 | MWB | DCS | B | -43.0 | -53.3 | -40.9 | 256QAM | A | 28.0 | 28.0 | 0 | 0 |
| 2026-07-01 | NJ-05 | MWB | GRY | A | -45.1 | -51.7 | -44.0 | 256QAM | A | 19.4 | 29.1 | 0 | 0 |
| 2026-07-01 | NJ-05 | GRY | MWB | A | -44.8 | -51.7 | -44.1 | 256QAM | A | 18.8 | 29.1 | 0 | 0 |
| 2026-07-01 | NJ-06 | GRY | BIR | A | -34.0 | -35.7 | -32.7 | 256QAM | A | 22.0 | 22.0 | 0 | 0 |
| 2026-07-01 | NJ-06 | BIR | GRY | A | -33.9 | -35.7 | -33.1 | 256QAM | A | 22.1 | 22.1 | 0 | 0 |
| 2026-07-01 | NJ-07 | BIR | WOM | A | -55.9 | -71.2 | -54.6 | 64QAM | A | 28.0 | 28.1 | 0 | 0 |
| 2026-07-01 | NJ-07 | WOM | BIR | A | -54.9 | -69.7 | -53.7 | 128QAM | A | 27.9 | 28.0 | 0 | 0 |
| 2026-07-01 | NJ-08 | WOM | CGC | A | -34.9 | -36.6 | -31.9 | 256QAM | A | 27.1 | 27.1 | 0 | 0 |
| 2026-07-01 | NJ-08 | WOM | CGC | B | -40.0 | -41.7 | -39.0 | 256QAM | A | 27.1 | 27.1 | 0 | 0 |
| 2026-07-01 | NJ-08 | CGC | WOM | A | -34.8 | -36.7 | -32.5 | 256QAM | A | 27.0 | 27.0 | 0 | 0 |
| 2026-07-01 | NJ-08 | CGC | WOM | B | -40.6 | -42.4 | -39.7 | 256QAM | A | 27.0 | 27.0 | 0 | 0 |
| 2026-07-01 | NJ-09 | WOM | CLE | A | -34.8 | -35.3 | -33.1 | 256QAM | A | 22.1 | 22.1 | 0 | 0 |
| 2026-07-01 | NJ-09 | CLE | WOM | A | -42.2 | -42.6 | -41.0 | 256QAM | A | 22.0 | 22.1 | 0 | 0 |
| 2026-07-02 | NJ-01 | CGC | RCM | A | -32.3 | -33.0 | -31.2 | 256QAM | A | 20.0 | 20.0 | 0 | 0 |
| 2026-07-02 | NJ-01 | RCM | CGC | A | -32.4 | -33.1 | -30.5 | 256QAM | A | 19.9 | 20.1 | 0 | 0 |
| 2026-07-02 | NJ-02 | RCM | WHM | A | -36.9 | -44.9 | -35.4 | 256QAM | A | 27.0 | 27.1 | 0 | 0 |
| 2026-07-02 | NJ-02 | WHM | RCM | A | -36.3 | -44.4 | -34.4 | 256QAM | A | 27.1 | 27.1 | 0 | 0 |
| 2026-07-02 | NJ-03 | WHM | DCS | A | -44.8 | -46.5 | -44.1 | 256QAM | A | 10.3 | 11.3 | 0 | 0 |
| 2026-07-02 | NJ-03 | DCS | WHM | A | -45.2 | -46.0 | -44.3 | 256QAM | A | 10.4 | 11.1 | 0 | 0 |
| 2026-07-02 | NJ-04 | DCS | MWB | A | -38.8 | -42.0 | -37.3 | 256QAM | A | 28.0 | 28.1 | 0 | 0 |
| 2026-07-02 | NJ-04 | DCS | MWB | B | -43.4 | -46.5 | -40.4 | 256QAM | A | 28.0 | 28.1 | 0 | 0 |
| 2026-07-02 | NJ-04 | MWB | DCS | A | -37.6 | -40.6 | -36.3 | 256QAM | A | 28.0 | 28.1 | 0 | 0 |
| 2026-07-02 | NJ-04 | MWB | DCS | B | -43.1 | -46.1 | -41.8 | 256QAM | A | 28.0 | 28.1 | 0 | 0 |
| 2026-07-02 | NJ-05 | MWB | GRY | A | -44.9 | -46.5 | -44.0 | 256QAM | A | 19.3 | 24.8 | 0 | 0 |
| 2026-07-02 | NJ-05 | GRY | MWB | A | -44.9 | -45.6 | -43.9 | 256QAM | A | 19.1 | 24.8 | 0 | 0 |
| 2026-07-02 | NJ-06 | GRY | BIR | A | -34.2 | -35.9 | -33.3 | 256QAM | A | 22.0 | 22.1 | 0 | 0 |
| 2026-07-02 | NJ-06 | BIR | GRY | A | -34.4 | -36.1 | -32.4 | 256QAM | A | 22.0 | 22.1 | 0 | 0 |
| 2026-07-02 | NJ-07 | BIR | WOM | A | -55.7 | -57.5 | -53.0 | 256QAM | A | 28.0 | 28.1 | 0 | 0 |
| 2026-07-02 | NJ-07 | WOM | BIR | A | -55.0 | -57.0 | -52.1 | 256QAM | A | 27.9 | 28.0 | 0 | 0 |
| 2026-07-02 | NJ-08 | WOM | CGC | A | -35.2 | -36.9 | -32.1 | 256QAM | A | 27.1 | 27.1 | 0 | 0 |
| 2026-07-02 | NJ-08 | WOM | CGC | B | -40.2 | -42.0 | -39.6 | 256QAM | A | 27.1 | 27.1 | 0 | 0 |
| 2026-07-02 | NJ-08 | CGC | WOM | A | -34.5 | -36.4 | -32.7 | 256QAM | A | 27.0 | 27.1 | 0 | 0 |
| 2026-07-02 | NJ-08 | CGC | WOM | B | -40.3 | -42.1 | -37.8 | 256QAM | A | 27.0 | 27.1 | 0 | 0 |
| 2026-07-02 | NJ-09 | WOM | CLE | A | -34.7 | -36.4 | -33.1 | 256QAM | A | 22.0 | 22.1 | 0 | 0 |
| 2026-07-02 | NJ-09 | CLE | WOM | A | -42.0 | -43.7 | -40.9 | 256QAM | A | 21.9 | 22.0 | 0 | 0 |
| 2026-07-03 | NJ-01 | CGC | RCM | A | -32.2 | -32.9 | -31.0 | 256QAM | A | 19.9 | 20.0 | 0 | 0 |
| 2026-07-03 | NJ-01 | RCM | CGC | A | -32.4 | -33.1 | -31.6 | 256QAM | A | 20.0 | 20.0 | 0 | 0 |
| 2026-07-03 | NJ-02 | RCM | WHM | A | -36.8 | -40.0 | -35.3 | 256QAM | A | 27.0 | 27.0 | 0 | 0 |
| 2026-07-03 | NJ-02 | WHM | RCM | A | -35.9 | -39.0 | -33.0 | 256QAM | A | 27.0 | 27.1 | 0 | 0 |
| 2026-07-03 | NJ-03 | WHM | DCS | A | -45.2 | -45.6 | -43.5 | 256QAM | A | 10.4 | 12.4 | 0 | 0 |
| 2026-07-03 | NJ-03 | DCS | WHM | A | -45.2 | -45.7 | -44.2 | 256QAM | A | 9.9 | 12.0 | 0 | 0 |
| 2026-07-03 | NJ-04 | DCS | MWB | A | -38.5 | -41.3 | -35.9 | 256QAM | A | 27.9 | 28.1 | 0 | 0 |
| 2026-07-03 | NJ-04 | DCS | MWB | B | -43.1 | -45.8 | -41.3 | 256QAM | A | 27.9 | 28.1 | 0 | 0 |
| 2026-07-03 | NJ-04 | MWB | DCS | A | -37.7 | -40.6 | -36.2 | 256QAM | A | 28.1 | 28.1 | 0 | 0 |
| 2026-07-03 | NJ-04 | MWB | DCS | B | -43.3 | -46.1 | -40.9 | 256QAM | A | 28.1 | 28.1 | 0 | 0 |
| 2026-07-03 | NJ-05 | MWB | GRY | A | -45.0 | -46.0 | -44.4 | 256QAM | A | 19.2 | 26.4 | 0 | 0 |
| 2026-07-03 | NJ-05 | GRY | MWB | A | -45.1 | -45.8 | -44.4 | 256QAM | A | 19.2 | 25.7 | 0 | 0 |
| 2026-07-03 | NJ-06 | GRY | BIR | A | -34.1 | -35.0 | -32.5 | 256QAM | A | 22.1 | 22.1 | 0 | 0 |
| 2026-07-03 | NJ-06 | BIR | GRY | A | -34.4 | -35.3 | -32.8 | 256QAM | A | 22.0 | 22.1 | 0 | 0 |
| 2026-07-03 | NJ-07 | BIR | WOM | A | -55.6 | -56.7 | -53.5 | 256QAM | A | 28.0 | 28.1 | 0 | 0 |

… (1,301 more rows in the original file)

## radio\_config\_export\_2026-08-31.json

[Open the file](inputs/radio_config_export_2026-08-31.json) · JSON data, 16 KB

```
{
 "export": "radio configuration",
 "source": "CM Element Manager 5.2",
 "generated": "2026-08-31T07:12:44-04:00",
 "unit_count": 22,
 "units": [
  {
   "node": "CGC-NJ-01-A",
   "hop": "NJ-01",
   "site": "CGC",
   "far_site": "RCM",
   "unit": "A",
   "model": "CM-1100s",
   "firmware": "5.2.1",
   "protection": {
    "mode": "none"
   },
   "rf": {
    "tx_mhz": 11225.0,
    "rx_mhz": 10735.0,
    "channel_mhz": 40,
    "polarization": "V",
    "tx_setpoint_dbm": 20,
    "tx_ceiling_dbm": null
   },
   "acm": {
    "enabled": true,
    "top_profile": "256QAM",
    "bottom_profile": "QPSK",
    "power_mode": "adaptive"
   },
   "atpc": {
    "enabled": false,
    "target_rsl_dbm": null
   },
   "alarms": {
    "rsl_low_dbm": -60,
    "rsl_high_dbm": null,
    "tx_at_max": "masked",
    "tx_fail": "on",
    "acm_below_profile": "off",
    "ber_hi": "1e-6"
   }
  },
  {
   "node": "RCM-NJ-01-A",
   "hop": "NJ-01",
   "site": "RCM",
   "far_site": "CGC",
   "unit": "A",
   "model": "CM-1100s",
   "firmware": "5.2.3",
   "protection": {
    "mode": "none"
   },
   "rf": {
    "tx_mhz": 10735.0,
    "rx_mhz": 11225.0,
    "channel_mhz": 40,
    "polarization": "V",
    "tx_setpoint_dbm": 20,
    "tx_ceiling_dbm": null
   },
   "acm": {
    "enabled": true,
    "top_profile": "256QAM",
    "bottom_profile": "QPSK",
    "power_mode": "adaptive"
   },
   "atpc": {
    "enabled": false,
    "target_rsl_dbm": null
   },
   "alarms": {
    "rsl_low_dbm": -60,
    "rsl_high_dbm": null,
    "tx_at_max": "masked",
    "tx_fail": "on",
    "acm_below_profile": "off",
    "ber_hi": "1e-6"
   }
  },
  {
   "node": "RCM-NJ-02-A",
   "hop": "NJ-02",
   "site": "RCM",
   "far_site": "WHM",
   "unit": "A",
   "model": "CM-6000i",
   "firmware": "5.2.1",
   "protection": {
    "mode": "none"
   },
   "rf": {
    "tx_mhz": 5974.85,
    "rx_mhz": 6226.89,
    "channel_mhz": 30,
    "polarization": "H",
    "tx_setpoint_dbm": 27,
    "tx_ceiling_dbm": null
   },
   "acm": {
    "enabled": true,
    "top_profile": "256QAM",
    "bottom_profile": "QPSK",
    "power_mode": "adaptive"
   },
   "atpc": {
    "enabled": false,
    "target_rsl_dbm": null
   },
   "alarms": {
    "rsl_low_dbm": -60,
    "rsl_high_dbm": null,
    "tx_at_max": "masked",
    "tx_fail": "on",
    "acm_below_profile": "off",
    "ber_hi": "1e-6"
   }
  },
  {
   "node": "WHM-NJ-02-A",
   "hop": "NJ-02",
   "site": "WHM",
   "far_site": "RCM",
   "unit": "A",
   "model": "CM-6000i",
   "firmware": "5.2.3",
   "protection": {
    "mode": "none"
   },
   "rf": {
    "tx_mhz": 6226.89,
    "rx_mhz": 5974.85,
    "channel_mhz": 30,
    "polarization": "H",
    "tx_setpoint_dbm": 27,
    "tx_ceiling_dbm": null
   },
   "acm": {
    "enabled": true,
    "top_profile": "256QAM",
    "bottom_profile": "QPSK",
    "power_mode": "adaptive"
   },
   "atpc": {
    "enabled": false,
    "target_rsl_dbm": null
   },
   "alarms": {
    "rsl_low_dbm": -60,
    "rsl_high_dbm": null,
    "tx_at_max": "masked",
    "tx_fail": "on",
    "acm_below_profile": "off",
    "ber_hi": "1e-6"
   }
  },
  {
   "node": "WHM-NJ-03-A",
   "hop": "NJ-03",
   "site": "WHM",
   "far_site": "DCS",
   "unit": "A",
   "model": "CM-1100s",
   "firmware": "5.2.1",
   "protection": {
    "mode": "none"
   },
   "rf": {
    "tx_mhz": 11305.0,
    "rx_mhz": 10815.0,
    "channel_mhz": 40,
    "polarization": "V",
    "tx_setpoint_dbm": 22,
    "tx_ceiling_dbm": null
   },
   "acm": {
    "enabled": true,
    "top_profile": "256QAM",
    "bottom_profile": "QPSK",
    "power_mode": "fixed"
   },
   "atpc": {
    "enabled": true,
    "target_rsl_dbm": -45
   },
   "alarms": {
    "rsl_low_dbm": -60,
    "rsl_high_dbm": null,
    "tx_at_max": "masked",
    "tx_fail": "on",
    "acm_below_profile": "off",
    "ber_hi": "1e-6"
   }
  },
  {
   "node": "DCS-NJ-03-A",
   "hop": "NJ-03",
   "site": "DCS",
   "far_site": "WHM",
   "unit": "A",
   "model": "CM-1100s",
   "firmware": "5.2.1",
   "protection": {
    "mode": "none"
   },
   "rf": {
    "tx_mhz": 10815.0,
    "rx_mhz": 11305.0,
    "channel_mhz": 40,
    "polarization": "V",
    "tx_setpoint_dbm": 22,
    "tx_ceiling_dbm": null
   },
   "acm": {
    "enabled": true,
    "top_profile": "256QAM",
    "bottom_profile": "QPSK",
    "power_mode": "fixed"
   },
   "atpc": {
    "enabled": true,
    "target_rsl_dbm": -45
   },
   "alarms": {
    "rsl_low_dbm": -60,
    "rsl_high_dbm": null,
    "tx_at_max": "masked",
    "tx_fail": "on",
    "acm_below_profile": "off",
    "ber_hi": "1e-6"
   }
  },
  {
   "node": "DCS-NJ-04-A",
   "hop": "NJ-04",
   "site": "DCS",
   "far_site": "MWB",
   "unit": "A",
   "model": "CM-6000i",
   "firmware": "5.2.1",
   "protection": {
    "mode": "hsb-c",
    "revertive": false
   },
   "rf": {
    "tx_mhz": 6034.15,
    "rx_mhz": 6286.19,
    "channel_mhz": 30,
    "polarization": "V",
    "tx_setpoint_dbm": 28,
    "tx_ceiling_dbm": null
   },
   "acm": {
    "enabled": true,
    "top_profile": "256QAM",
    "bottom_profile": "QPSK",
    "power_mode": "adaptive"
   },
   "atpc": {
    "enabled": false,
    "target_rsl_dbm": null
   },
   "alarms": {
    "rsl_low_dbm": -60,
    "rsl_high_dbm": null,
    "tx_at_max": "masked",
    "tx_fail": "on",
    "acm_below_profile": "off",
    "ber_hi": "1e-6"
   }
  },
  {
   "node": "DCS-NJ-04-B",
   "hop": "NJ-04",
   "site": "DCS",
   "far_site": "MWB",
   "unit": "B",
   "model": "CM-6000i",
   "firmware": "5.2.1",
   "protection": {
    "mode": "hsb-c",
    "revertive": false
   },
   "rf": {
    "tx_mhz": 6034.15,
    "rx_mhz": 6286.19,
    "channel_mhz": 30,
    "polarization": "V",
    "tx_setpoint_dbm": 28,
    "tx_ceiling_dbm": null
   },
   "acm": {
    "enabled": true,
    "top_profile": "256QAM",
    "bottom_profile": "QPSK",
    "power_mode": "adaptive"
   },
   "atpc": {
    "enabled": false,
    "target_rsl_dbm": null
   },
   "alarms": {
    "rsl_low_dbm": -60,
    "rsl_high_dbm": null,
    "tx_at_max": "masked",
    "tx_fail": "on",
    "acm_below_profile": "off",
    "ber_hi": "1e-6"
   }
  },
  {
   "node": "MWB-NJ-04-A",
   "hop": "NJ-04",
   "site": "MWB",
   "far_site": "DCS",
   "unit": "A",
   "model": "CM-6000i",
   "firmware": "5.2.1",
   "protection": {
    "mode": "hsb-c",
    "revertive": false
   },
   "rf": {
    "tx_mhz": 6286.19,
    "rx_mhz": 6034.15,
    "channel_mhz": 30,
    "polarization": "V",
    "tx_setpoint_dbm": 28,
    "tx_ceiling_dbm": null
   },
   "acm": {
    "enabled": true,
    "top_profile": "256QAM",
    "bottom_profile": "QPSK",
    "power_mode": "adaptive"
   },
   "atpc": {
    "enabled": false,
    "target_rsl_dbm": null
   },
   "alarms": {
    "rsl_low_dbm": -60,
    "rsl_high_dbm": null,
    "tx_at_max": "masked",
    "tx_fail": "on",
    "acm_below_profile": "off",
    "ber_hi": "1e-6"
   }
  },
  {
   "node": "MWB-NJ-04-B",
   "hop": "NJ-04",
   "site": "MWB",
   "far_site": "DCS",
   "unit": "B",
   "model": "CM-6000i",
   "firmware": "5.2.3",
   "protection": {
    "mode": "hsb-c",
    "revertive": false
   },
   "rf": {
    "tx_mhz": 6286.19,
    "rx_mhz": 6034.15,
    "channel_mhz": 30,
    "polarization": "V",
    "tx_setpoint_dbm": 28,
    "tx_ceiling_dbm": null
   },
   "acm": {
    "enabled": true,
    "top_profile": "256QAM",
    "bottom_profile": "QPSK",
    "power_mode": "adaptive"
   },
   "atpc": {
    "enabled": false,
    "target_rsl_dbm": null
   },
   "alarms": {
    "rsl_low_dbm": -60,
    "rsl_high_dbm": null,
    "tx_at_max": "masked",
    "tx_fail": "on",
    "acm_below_profile": "off",
    "ber_hi": "1e-6"
   }
  },
  {
   "node": "MWB-NJ-05-A",
   "hop": "NJ-05",
   "site": "MWB",
   "far_site": "GRY",
   "unit": "A",
   "model": "CM-6000i",
   "firmware": "5.2.3",
   "protection": {
    "mode": "none"
   },
   "rf": {
    "tx_mhz": 6345.49,
    "rx_mhz": 6093.45,
    "channel_mhz": 30,
    "polarization": "H",
    "tx_setpoint_dbm": 29,
    "tx_ceiling_dbm": null
   },
   "acm": {
    "enabled": true,
    "top_profile": "256QAM",
    "bottom_profile": "QPSK",
    "power_mode": "fixed"
   },
   "atpc": {
    "enabled": true,
    "target_rsl_dbm": -45
   },
   "alarms": {
    "rsl_low_dbm": -60,
    "rsl_high_dbm": null,
    "tx_at_max": "masked",
    "tx_fail": "on",
    "acm_below_profile": "off",
    "ber_hi": "1e-6"
   }
  },
  {
   "node": "GRY-NJ-05-A",
   "hop": "NJ-05",
   "site": "GRY",
   "far_site": "MWB",
   "unit": "A",
   "model": "CM-6000i",
   "firmware": "5.2.1",
   "protection": {
    "mode": "none"
   },
   "rf": {
    "tx_mhz": 6093.45,
    "rx_mhz": 6345.49,
    "channel_mhz": 30,
    "polarization": "H",
    "tx_setpoint_dbm": 29,
    "tx_ceiling_dbm": null
   },
   "acm": {
    "enabled": true,
    "top_profile": "256QAM",
    "bottom_profile": "QPSK",
    "power_mode": "adaptive"
   },
   "atpc": {
    "enabled": true,
    "target_rsl_dbm": -45
   },
   "alarms": {
    "rsl_low_dbm": -60,
    "rsl_high_dbm": null,
    "tx_at_max": "masked",
    "tx_fail": "on",
    "acm_below_profile": "off",
    "ber_hi": "1e-6"
   }
  },
  {
   "node": "GRY-NJ-06-A",
   "hop": "NJ-06",
   "site": "GRY",
   "far_site": "BIR",
   "unit": "A",
   "model": "CM-1100s",
   "firmware": "5.2.1",
   "protection": {
    "mode": "none"
   },
   "rf": {
    "tx_mhz": 10895.0,
    "rx_mhz": 11385.0,
    "channel_mhz": 40,
    "polarization": "H",
    "tx_setpoint_dbm": 22,
    "tx_ceiling_dbm": null
   },
   "acm": {
    "enabled": true,
    "top_profile": "256QAM",
    "bottom_profile": "QPSK",
    "power_mode": "adaptive"
   },
   "atpc": {
    "enabled": false,
    "target_rsl_dbm": null
   },
   "alarms": {
    "rsl_low_dbm": -60,
    "rsl_high_dbm": null,
    "tx_at_max": "masked",
    "tx_fail": "on",
    "acm_below_profile": "off",
    "ber_hi": "1e-6"
   }
  },
  {
   "node": "BIR-NJ-06-A",
   "hop": "NJ-06",
   "site": "BIR",
   "far_site": "GRY",
   "unit": "A",
   "model": "CM-1100s",
   "firmware": "5.2.1",
   "protection": {
    "mode": "none"
   },
   "rf": {
    "tx_mhz": 11385.0,
    "rx_mhz": 10895.0,
    "channel_mhz": 40,
    "polarization": "H",
    "tx_setpoint_dbm": 22,
    "tx_ceiling_dbm": null
   },
   "acm": {
    "enabled": true,
    "top_profile": "256QAM",
    "bottom_profile": "QPSK",
    "power_mode": "adaptive"
   },
   "atpc": {
    "enabled": false,
    "target_rsl_dbm": null
   },
   "alarms": {
    "rsl_low_dbm": -60,
    "rsl_high_dbm": null,
    "tx_at_max": "masked",
    "tx_fail": "on",
    "acm_below_profile": "off",
    "ber_hi": "1e-6"
   }
  },
  {
   "node": "BIR-NJ-07-A",
   "hop": "NJ-07",
   "site": "BIR",
   "far_site": "WOM",
   "unit": "A",
   "model": "CM-6000i",
   "firmware": "5.2.1",
   "protection": {
    "mode": "none"
   },
   "rf": {
    "tx_mhz": 6226.89,
    "rx_mhz": 5974.85,
    "channel_mhz": 30,
    "polarization": "V",
    "tx_setpoint_dbm": 28,
    "tx_ceiling_dbm": null
   },
   "acm": {
    "enabled": true,
    "top_profile": "256QAM",
    "bottom_profile": "QPSK",
    "power_mode": "fixed"
   },
   "atpc": {
    "enabled": false,
    "target_rsl_dbm": null
   },
   "alarms": {
    "rsl_low_dbm": -60,
    "rsl_high_dbm": null,
    "tx_at_max": "masked",
    "tx_fail": "on",
    "acm_below_profile": "off",
    "ber_hi": "1e-6"
   }
  },
  {
   "node": "WOM-NJ-07-A",
   "hop": "NJ-07",
   "site": "WOM",
   "far_site": "BIR",
   "unit": "A",
   "model": "CM-6000i",
   "firmware": "5.2.1",
   "protection": {
    "mode": "none"
   },
   "rf": {
    "tx_mhz": 5974.85,
    "rx_mhz": 6226.89,
    "channel_mhz": 30,
    "polarization": "V",
    "tx_setpoint_dbm": 28,
    "tx_ceiling_dbm": null
   },
   "acm": {
    "enabled": true,
    "top_profile": "256QAM",
    "bottom_profile": "QPSK",
    "power_mode": "fixed"
   },
   "atpc": {
    "enabled": false,
    "target_rsl_dbm": null
   },
   "alarms": {
    "rsl_low_dbm": -60,
    "rsl_high_dbm": null,
    "tx_at_max": "masked",
    "tx_fail": "on",
    "acm_below_profile": "off",
    "ber_hi": "1e-6"
   }
  },
  {
   "node": "WOM-NJ-08-A",

… (the rest is in the original file)
```
