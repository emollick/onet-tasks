# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 1187-OL\_RevC\_outline.png

[Open the file](inputs/1187-OL_RevC_outline.png) · picture, 155 KB

Picture, 1745 x 899 pixels (155 KB).

## ADS-1187\_Rev1\_advance\_information.pdf

[Open the file](inputs/ADS-1187_Rev1_advance_information.pdf) · PDF, 44 KB

```
--- page 1 of 2 ---
Bexley-Thorne Electronics Corporation
ADVANCE INFORMATION
CONFIDENTIAL. Disclosed to Picacho Tracker Systems, LLC under NDA BT-26-0332. Not to be copied or passed on
without written consent of Bexley-Thorne Electronics Corporation.
ADS-1187 Rev 1    9 March 2026    Page 1 of 2
QT75-48S12
18 to 75 V input, 12 V / 6.25 A output, 75 W isolated quarter-brick DC-DC converter
ADVANCE INFORMATION. This product is in development. All values are design targets and may change without notice.
Description
The QT75-48S12 is an isolated, regulated converter for 24 V and 48 V battery and telecom buses. It delivers 75 W from an
ultra-wide 18 to 75 V input in the industry-standard quarter-brick footprint. The aluminum baseplate allows conduction
cooling in sealed outdoor equipment.
Features
• 4:1 input range, 18 to 75 V
• 92 % typical efficiency at full load
• 2,250 Vdc input-output isolation, basic insulation
• Remote On/Off, positive or negative logic; remote sense; trim
• Protection against under-voltage, overload, over-voltage and over-temperature
• Operating baseplate temperature -40 to 100 °C
• Meets EN 55032 Class B conducted emissions with external filter
• 57.9 x 36.8 x 12.7 mm
Ordering information
Order code
On/Off logic
QT75-48S12N
Negative (low = on)
QT75-48S12P
Positive (high or open = on)
HSK-QB13
Heat sink kit, 12.7 mm fins
Thermal (estimate)
With heat sink kit HSK-QB13 the module is expected to deliver full output in natural convection at up to 65 °C ambient.
Planned availability
Engineering samples: August 2026. Production: first quarter 2027.

--- page 2 of 2 ---
Bexley-Thorne Electronics Corporation
ADVANCE INFORMATION
CONFIDENTIAL. Disclosed to Picacho Tracker Systems, LLC under NDA BT-26-0332. Not to be copied or passed on
without written consent of Bexley-Thorne Electronics Corporation.
ADS-1187 Rev 1    9 March 2026    Page 2 of 2
Electrical characteristics (design targets)
Vin = 48 V, baseplate -40 to 100 °C, full load unless stated.
Characteristic
Conditions
Min
Typ
Max
Unit
Operating input voltage
18
48
75
V
Input turn-on threshold
16.5
17.0
17.5
V
Input turn-off threshold
15.5
16.0
16.5
V
Maximum input current
Vin = 18 V, full load
4.8
A
No-load input current
Vin = 48 V
35
50
mA
Off-state input current
Vin = 48 V
2.5
5.0
mA
Output voltage set point
48 V, full load, 25 °C
11.88
12.00
12.12
V
Total output voltage band
All line, load, temperature
11.76
12.24
V
Line regulation
18 to 75 V
3
10
mV
Load regulation
0 to 6.25 A
6
15
mV
Output current
0
6.25
A
Efficiency
48 V, full load, 25 °C
92.0
%
Output ripple and noise
20 MHz bandwidth, full load
60
120
mVpp
External output capacitance
All temperatures
0
6,800
µF
Output voltage trim range
-20
+10
%
Turn-on delay from Vin
25
30
ms
Turn-on delay from On/Off
6
10
ms
Output rise time
10
15
ms
Load transient deviation
50-75-50 %, 0.1 A/µs
180
220
mV
Load transient recovery
To within 1 % of Vo
100
150
µs
Switching frequency
250
275
300
kHz
Current limit inception
6.9
8.1
9.4
A
Output over-voltage trip
13.8
14.4
15.0
V
Over-temperature trip
Baseplate
105
110
118
°C
Isolation, input to output
60 s
2,250
Vdc
```

## ES-0417\_datasheet\_standard.pdf

[Open the file](inputs/ES-0417_datasheet_standard.pdf) · PDF, 108 KB

```
--- page 1 of 2 ---
Bexley-Thorne Electronics Corporation
Power Conversion Division
Engineering Standard ES-0417
Data sheets for DC-DC converter modules
Owner: Floyd Stephens, Engineering Document Control.  Applies to: every data sheet that leaves the company.
1  Data sheet classes
Class
Number
When it is used
Where the numbers come from
Advance Information
ADS-nnnn
Before characterization
Design targets
Preliminary
PDS-nnnn
Characterized on the current 
hardware revision; qualification not 
finished
Characterization data, design values 
where a characteristic is not measured
Production
DS-nnnn
At production release
Characterization and production test 
limits
A Preliminary data sheet replaces the Advance Information sheet of the same number. Design targets are not 
carried forward: if a measured limit is wider than the target, the measured limit is published.
2  Contents of a Preliminary data sheet
1.
Title block, short description, features, applications, simplified application circuit.
2.
Ordering information.
3.
Absolute maximum ratings.
4.
Electrical characteristics (section 3).
5.
Typical characteristics: efficiency against load at three or more input voltages, turn-on, load transient.
6.
Functional description with block diagram, and application information: input and output components, On/Off, 
sense, trim, protection, EMC.
7.
Thermal information and derating curves.
8.
Outline drawing and pin table.
9.
Known limitations (section 4).
10. Qualification status.
11. Changes from Advance Information: every published value that differs, old and new.
12. Availability and budgetary price, if the product manager approves it. This goes on its own last page.
3  Electrical characteristics
Give each row a symbol, test conditions, the applicable minimum, typical and maximum, and a unit. State the 
default conditions once above the table and put exceptions in the row.
3.1  Deriving values from characterization data

Typical is the mean of all units at the typical condition in Table 1.

Minimum and maximum are the mean minus and plus 4 s, where s is the sample standard deviation over all 
units, lots pooled. Work out the limit separately at each measured condition in the range given in Table 1 and 
publish the worst one.

Round typical values to the nearest step in Table 1. Round minimum values down and maximum values up to 
the step.

Values that are not measured (resistors in the trim network, On/Off levels, isolation capacitance and so on) 
come from the hardware design description and carry the note "By design, not production tested".
Table 1  Measured rows
Characteristic
Typical at
Limits over
Publish
Step
Input turn-on threshold
25 °C
All temperatures
min, typ, max
0.1 V
Input turn-off threshold
25 °C
All temperatures
min, typ, max
0.1 V
Maximum input current
-
Lowest Vin, full load, all 
temperatures
max
0.1 A
ES-0417 Issue 6    14 January 2026    Page 1 of 2

--- page 2 of 2 ---
Bexley-Thorne Electronics Corporation
Power Conversion Division
Characteristic
Typical at
Limits over
Publish
Step
No-load input current
48 V, 25 °C
48 V, all temperatures
typ, max
1 mA
Off-state input current
25 °C
All temperatures
typ, max
0.1 mA
Output voltage set point
48 V, full load, 25 °C
Same condition
min, typ, max
0.01 V
Total output voltage band
-
All line, load and temperature
min, max
0.01 V
Line regulation
Full load, 25 °C
Full load, all temperatures
typ, max
1 mV
Load regulation
48 V, 25 °C
48 V, all temperatures
typ, max
1 mV
Efficiency, nominal
48 V, full load, 25 °C
Same condition
min, typ
0.1 %
Efficiency, full range
-
Full load, all line and temperature
min
0.1 %
Output ripple and noise
48 V, full load, 25 °C
Full load, all line and temperature
typ, max
1 mVpp
Turn-on delay from Vin; from On/Off
48 V, 25 °C
All line and temperature
typ, max
1 ms
Output rise time
48 V, 25 °C
All line and temperature
typ, max
1 ms
Load transient deviation
48 V, 25 °C
All line and temperature
typ, max
10 mV
Load transient recovery time
48 V, 25 °C
All line and temperature
typ, max
5 µs
Switching frequency
25 °C
All temperatures
min, typ, max
5 kHz
Current limit inception
25 °C
All temperatures
min, typ, max
0.1 A
Short-circuit average current
25 °C
All temperatures
typ, max
0.1 A
Output over-voltage trip
25 °C
All temperatures
min, typ, max
0.1 V
Over-temperature trip
All units
All units
min, typ, max
1 °C
Over-temperature restart
All units
-
typ
1 °C
4  Known limitations
List every issue that is Open or No fix planned on the hardware revision being supplied and that the customer can 
meet at the terminals or in applying the module. For each one give the conditions, the effect, the recommended 
action and the corrective plan. Do not list closed issues, or manufacturing, test, sourcing and cost matters. Refer to 
the limitation from each row of the data sheet that it affects.
5  Confidentiality
Advance and Preliminary data sheets are disclosed only under a non-disclosure agreement. Each page carries the 
class word, the document number and revision, the page number and count, and this line:
CONFIDENTIAL. Disclosed to [recipient] under NDA [number]. Not to be copied or passed on without written 
consent of Bexley-Thorne Electronics Corporation.
The following stay inside the company and are never in a data sheet: component reference designators and circuit 
values inside the module, controller and other bought-in part numbers, supplier and contract manufacturer names, 
standard cost and margin, yields, and internal target dates. Price and dates are given only as approved for 
customers.
6  Standard text
Preliminary status, first page:
PRELIMINARY. This product has been characterized but qualification is not complete. Specifications may 
change before production release. Bexley-Thorne Electronics Corporation gives no warranty on the basis of 
this document. Confirm the current revision before design release.
ES-0417 Issue 6    14 January 2026    Page 2 of 2
```

## HDD-1187\_RevC\_design\_description.docx

[Open the file](inputs/HDD-1187_RevC_design_description.docx) · Word document, 41 KB

**Hardware Design Description HDD-1187**

QT75-48S12 quarter-brick DC-DC converter, hardware revision C

Author: Omar Reid. Reviewed: Lars Martin, Ryan Carr. Company restricted: contains circuit detail and supplier names.

#### 1 Product

Isolated, regulated, single-output converter. Input 18 to 75 V (24 V and 48 V battery and telecom buses), output 12 V at up to 6.25 A, 75 W. Industry-standard quarter-brick footprint and pinout with aluminum baseplate for conduction cooling. Fixed-frequency operation, synchronous rectification. Intended for outdoor industrial control, battery-backed equipment, telecom and rail-side electronics. RoHS compliant.

Order codes: QT75-48S12N, negative On/Off logic. QT75-48S12P, positive On/Off logic. Heat sink kit HSK-QB13, 12.7 mm fins, fits the baseplate M3 holes.

#### 2 Ratings

| **Item**                                              | **Value**                            | **Note**                                          |
|-------------------------------------------------------|--------------------------------------|---------------------------------------------------|
| Operating input voltage                               | 18 to 75 V, 48 V nominal             |                                                   |
| Input voltage, continuous, absolute maximum           | -0.3 to 80 V                         |                                                   |
| Input transient, absolute maximum                     | 100 V for 100 ms                     | Operates through                                  |
| On/Off pin to Vin(-)                                  | -0.3 to 15 V                         | Absolute maximum                                  |
| Operating baseplate temperature                       | -40 to 100 °C                        | Full load, 100 °C maximum                         |
| Storage temperature                                   | -55 to 125 °C                        |                                                   |
| Output current                                        | 0 to 6.25 A                          | 75 W maximum, including trim-up                   |
| Isolation, input to output                            | 2,250 Vdc, 60 s                      | Basic insulation                                  |
| Isolation, input to baseplate and output to baseplate | 1,500 Vdc, 60 s                      |                                                   |
| Insulation resistance                                 | 10 MΩ min                            | At 500 Vdc, by design                             |
| Input-output capacitance                              | 1,000 pF typ                         | By design                                         |
| Pin soldering                                         | 260 °C, 10 s max                     | Wave or hand                                      |
| Humidity, altitude                                    | 5 to 95 % RH non-condensing, 3,000 m |                                                   |
| Calculated MTBF                                       | 1.62 million hours                   | Telcordia SR-332, 40 °C, 80 % load, ground benign |

#### 3 Pins

| **Pin** | **Name** | **Function**                                        |
|---------|----------|-----------------------------------------------------|
| 1       | Vin(+)   | Positive input                                      |
| 2       | On/Off   | Remote control, referred to Vin(-)                  |
| 3       | Vin(-)   | Negative input                                      |
| 4       | Vo(-)    | Negative output                                     |
| 5       | Sense(-) | Negative remote sense. Connect to Vo(-) if not used |
| 6       | Trim     | Output voltage adjust. Leave open for 12 V          |
| 7       | Sense(+) | Positive remote sense. Connect to Vo(+) if not used |
| 8       | Vo(+)    | Positive output                                     |

#### 4 Customer-side functions

##### 4.1 On/Off

Referred to Vin(-). Logic low: 0 to 0.8 V, sourcing up to 0.2 mA. Logic high: 2.4 to 15 V, or open; the open-circuit voltage is 5 V maximum and the pin may leak up to 10 µA to an open-collector driver. Version N: low is on, high or open is off; tie pin 2 to pin 3 for always on. Version P: high or open is on, low is off.

##### 4.2 Remote sense and trim

Sense plus trim-up together may raise the voltage at the output pins by no more than 10 % (1.2 V). Trim range -20 % to +10 %. With Δ in percent of 12 V and Vo = 12 V:

> Trim down, resistor from Trim to Sense(-): R = 511/Δ - 10.22 kΩ
>
> Trim up, resistor from Trim to Sense(+): R = 5.11·Vo·(100 + Δ)/(1.225·Δ) - 511/Δ - 10.22 kΩ

When trimmed up, reduce the current so that output power stays at or below 75 W.

##### 4.3 Protection

Input under-voltage lockout with hysteresis. Output current limit, then hiccup with automatic restart if the overload persists. Output over-voltage shutdown on an independent loop, automatic restart. Over-temperature shutdown sensed near the baseplate, automatic restart on cooling. No reverse-polarity protection and no internal fuse. Fit an external time-delay fuse, 8 A, rated 100 Vdc or more.

##### 4.4 External components

| **Location**                 | **Component**                                                                                                                                          | **Purpose**                                |
|------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------|
| Input                        | 100 µF, 100 V aluminum electrolytic, ESR under 0.7 Ω at 100 kHz, close to pins 1 and 3                                                                 | Source impedance damping. Required         |
| Output                       | 10 µF tantalum + 1 µF ceramic, close to the load                                                                                                       | Ripple figure is measured with these       |
| Output, optional             | Up to 6,800 µF total external capacitance                                                                                                              | Bulk hold-up. See issue log for cold start |
| EMC filter, source to module | 2 x 2.2 µF, 100 V X7R line to line; common-mode choke 2 x 470 µH, 6 A; 2 x 2.2 µF, 100 V X7R; then the 100 µF above. 4.7 nF, 2 kV from Vin(-) to Vo(-) | Configuration tested in TR-26-0719         |

#### 5 Thermal

Hot spot and limits are tied to the baseplate center. Keep it at or below 100 °C. Derating was measured in the wind tunnel with airflow along the long axis and is in TR-26-0711. Module long axis horizontal, baseplate up. In a sealed enclosure the ambient is the air inside the enclosure.

#### 6 Functional blocks

Input filter (two-section, internal) → primary power stage → isolation transformer → synchronous rectifier → output filter → Vo. Primary-side bias supply and under-voltage lockout feed the PWM controller. The On/Off input enables the controller through the lockout. Output voltage is sensed at Sense(+) and Sense(-), compared with the reference (the Trim pin acts here), and the error signal crosses the isolation barrier to the controller. Over-voltage, over-temperature and current-limit detection all shut down the controller.

#### 7 Implementation (restricted)

- Active-clamp forward, duty limited to 68 %. Controller U1 is the Norvane NV5170 on the primary side. Clamp Q2 with C14 (100 nF) and gate drive U4.

- Power switch Q1, 150 V, 11 mΩ. Rectifiers Q5 to Q8, 150 V, 9 mΩ, self-driven with charge pump assist from U6.

- Planar transformer T1, 4:5, windings in the main PCB, cores from Lorring Magnetics. No interwinding shield on Rev C.

- Error amplifier U5 with 1.225 V reference; digital isolator link at 2 MHz. Crossover 14 kHz, phase margin 56° at 48 V, full load.

- Current sense R7, 2 mΩ, with blanking R41/C38. Soft-start C22 (47 nF), discharge Q9.

- Built by Kestrin EMS, line 4, with 100 % X-ray of the rectifier row.

#### 8 Changes in revision C

| **Area**                | **Change**                                             |
|-------------------------|--------------------------------------------------------|
| Over-voltage protection | Longer blanking; auto-restart in place of latch        |
| Soft start              | Discharge FET added for restart after over-temperature |
| Rectifier footprint     | Stencil aperture                                       |

## Perkins\_to\_Reid\_PDS-1187\_release.eml

[Open the file](inputs/Perkins_to_Reid_PDS-1187_release.eml) · email, 1 KB

```
From: Linda Perkins <linda.perkins@bexleythorne.com>
To: Omar Reid <omar.reid@bexleythorne.com>
Cc: Floyd Stephens <floyd.stephens@bexleythorne.com>, Jerry Larson <jerry.larson@bexleythorne.com>
Date: Mon, 14 Sep 2026 14:22:08 -0600
Subject: PDS-1187 for Picacho - approval to release

Omar,

Doris Thompson's request came in today. Please prepare the Preliminary data
sheet and send it to her by Friday. You have my approval to disclose the
following to Picacho:

- Document PDS-1187 Rev 1, dated 18 September 2026. It replaces ADS-1187 Rev 1.
- NDA BT-26-0332, recipient Picacho Tracker Systems, LLC. It runs to 2029 and
  covers specifications, limitations, schedule and price.
- Known limitations and qualification status, in full, per ES-0417.
- The Customer commit dates on Jerry's schedule.
- The Approved prices sheet, all quantity breaks.

Everything supplied before Rev D is Rev C hardware, so write it for Rev C and
say what Rev D will change.

In the folder: Lars's characterization report (issue B), your HDD-1187, the
outline export, the issue log, Jerry's workbook, ES-0417 and the Advance sheet
Picacho already holds.

Sales contact on the document is me. Floyd will file the PDF after it goes out.

Linda

Linda Perkins
Product Manager, Isolated Power Modules
Bexley-Thorne Electronics Corporation
Las Cruces Design Center
```

## QT75\_issue\_log.xlsx

[Open the file](inputs/QT75_issue_log.xlsx) · Excel workbook, 8 KB

**Sheet: Issues**

| QT75-48S12 issue log |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Export of 11 September 2026, all records. "Found on" is the revision on which the issue was first seen. |   |   |   |   |   |   |   |   |   |   |   |
| ID | Opened | Found on | Status | Category | Severity | Description | Root cause | Action / workaround | Disposition | Closed | Owner |
| QT75-01 | 2026-02-17 | Rev A | Closed | Design | High | Primary FET drain ringing to 94 % of rating at 75 V, full load | Leakage inductance higher than model | Snubber values changed, interleave changed | Fixed in Rev B, verified | 2026-04-10 | Omar Reid |
| QT75-02 | 2026-02-26 | Rev A | Closed | Mechanical | Low | Pin 6 position 0.15 mm out of tolerance on 4 of 20 | PCB drill file offset | Drill file corrected | Fixed in Rev B | 2026-03-20 | Ryan Carr |
| QT75-03 | 2026-03-24 | Rev B | Closed | Design | High | OVP nuisance trip on 100 % to 10 % load dump, latches off | OVP filter time constant too short | OVP blanking lengthened; latch changed to auto-restart | Fixed in Rev C, verified on 32 units | 2026-06-26 | Omar Reid |
| QT75-04 | 2026-04-07 | Rev B | Closed | Design | Medium | Output overshoot 6 % on restart after OTP | Soft-start capacitor not discharged | Discharge FET added | Fixed in Rev C, verified | 2026-06-26 | Omar Reid |
| QT75-05 | 2026-05-12 | Rev B | Closed | Manufacturing | Medium | Voids over 25 % under rectifier FETs, 3 of 50 on X-ray | Stencil aperture at Kestrin | New stencil, X-ray 100 % until Cpk &gt; 1.67 | Rev C lots below 8 % | 2026-06-30 | Ryan Carr |
| QT75-06 | 2026-06-15 | Rev C | Open | Sourcing | Medium | Core set single sourced from Lorring Magnetics; 18 week lead time | - | Second source samples on order | First articles October |   | Ryan Carr |
| QT75-07 | 2026-07-21 | Rev C | Open | Design | High | Does not always start at full load into large external output capacitance when cold. At -40 °C: 5 of 8 start with 4,700 µF, none with 6,800 µF. At -30 °C: 7 of 8 with 4,700 µF, 2 of 8 with 6,800 µF. All start with 3,300 µF at every temperature, and all start with 6,800 µF at -20 °C and above. At 50 … | NV5170 current-limit blanking (R41/C38) expires before the output is up; FET and choke spread adds at cold | Below -20 °C baseplate keep external capacitance to 3,300 µF, or hold the load to 50 % or less until the output is in regulation | Fix in Rev D: longer start-up current-limit blanking. To be verified to 6,800 µF at -40 °C |   | Omar Reid |
| QT75-08 | 2026-07-28 | Rev C | Open | Test | Low | ATE station 2 false fails on Vo set point, about 1.5 % | Worn sense contacts in fixture | Replace contact block | Parts on order |   | Lars Martin |
| QT75-09 | 2026-07-30 | Rev C | No fix planned | Design | Medium | Below 0.5 A (8 % load) the module runs in burst mode. Output ripple rises to 240 mVpp max at a burst rate of 2 to 9 kHz, against full-load ripple. Faint audible noise from the module. Output average stays in regulation. | Pulse-skip threshold in NV5170 set for no-load input current; inherent to the mode | Keep a minimum load of 0.6 A, or add 470 µF low-ESR (under 30 mΩ) at the output, which brings ripple under 120 mVpp | Retained. Moving the threshold costs about 20 mA of no-load input current |   | Omar Reid |
| QT75-10 | 2026-08-05 | Rev C | Open | Design | Medium | If On/Off is switched off for less than 200 ms and back on, output may stay off. Seen on 3 of 8 units at 100 °C, none at 25 °C or -40 °C. Recovers with an off period of 250 ms or longer, or by cycling Vin. | Soft-start capacitor C22 not fully discharged through Q9 at hot; enable latch misses the edge | Hold the off command for 250 ms or longer | Fix in Rev D: faster discharge and re-arm |   | Omar Reid |
| QT75-11 | 2026-08-12 | Rev C | Closed | Test | Low | Unit 2621-011 damaged during characterization | Scope probe slipped, shorted gate to drain | Unit scrapped; n = 31 for protection tests | Not a product issue | 2026-08-14 | Lars Martin |
| QT75-12 | 2026-08-19 | Rev C | No fix planned | EMC | Medium | Conducted emissions with the recommended input filter meet EN 55032 Class A with 6.2 dB margin but exceed Class B by 3.1 dB at 0.81 MHz (48 V, full load) | Third harmonic of switching frequency; common mode through transformer interwinding capacitance (shield layer dropped to save USD 0.41) | For Class B add a second common-mode choke, 2 x 1.0 mH, ahead of the recommended filter. Measured margin 4.0 dB | No module change. Filter note goes in the data sheet |   | Lars Martin |
| QT75-13 | 2026-08-24 | Rev C | Open | Design | Medium | With output trimmed more than 10 % down (below 10.8 V) and Vin above 65 V, module skips pulses. Ripple up to 310 mVpp at full load. No effect at 65 V and below. | Minimum on-time of NV5170 reached | Limit trim-down to 10 % when Vin can exceed 65 V | Under evaluation for Rev D, not committed |   | Omar Reid |
| QT75-14 | 2026-09-02 | Rev C | Open | Cost | Low | Full cost is USD 2.12 over the program target at 25,000 pcs per year | PCB copper weight and transformer cores | Cost-down review | January 2027 |   | Jerry Larson |

## QT75\_program\_workbook.xlsx

[Open the file](inputs/QT75_program_workbook.xlsx) · Excel workbook, 10 KB

**Sheet: Schedule**

| QT75-48S12 program schedule |   |   |   |   |   |
|---|---|---|---|---|---|
| Jerry Larson, Program Management. Status at 11 September 2026. Customer commit dates approved by L. Perkins 10 September. |   |   |   |   |   |
| Milestone | Hardware | Internal target | Customer commit | Status | Remarks |
| Rev C engineering samples available | Rev C | 2026-09-21 | 2026-09-28 | On track | 40 pcs built, 32 used for characterization lots; new lot of 60 in final test |
| Design verification complete | Rev C | 2026-10-16 | 2026-10-30 | In progress | Waiting on -40 °C input transient |
| Magnetics second source first articles | Rev C | 2026-10-23 |   | In progress | Internal only |
| Rev D design release | Rev D | 2026-11-06 | 2026-11-20 | In progress | Carries QT75-07 and QT75-10 |
| Safety certification, IEC/UL 62368-1 | Rev C / D | 2026-11-20 | 2026-12-18 | Submitted | File opened 31 August; agency queue is 10 to 12 weeks |
| Rev D samples available | Rev D | 2026-12-11 | 2027-01-15 | Planned |   |
| BOM cost-down review | Rev D | 2027-01-22 |   | Planned | Internal only. Target USD 36.50 full cost |
| Product qualification complete | Rev D | 2027-02-12 | 2027-03-05 | Planned | HTOB and THB carried over from Rev C by similarity, delta tests on Rev D |
| Pilot lot complete | Rev D | 2027-03-12 | 2027-04-02 | Planned | 500 pcs, Kestrin line 4 |
| Production release; volume shipments start | Rev D | 2027-04-16 | 2027-05-14 | Planned | Production data sheet issued at this gate |

**Sheet: Qualification**

| Qualification and verification status, 11 September 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Sophia Elliott, Product Quality. |   |   |   |   |   |
| Test | Method / condition | Sample | Status | Result / forecast | Report |
| Electrical characterization | -40 / 25 / 100 °C baseplate, 18 / 48 / 75 V | 32 | Complete | See report | TR-26-0711 |
| Thermal derating | Wind tunnel, 0.2 / 1 / 2 m/s, with and without HSK-QB13 | 3 | Complete | See report | TR-26-0711 |
| Dielectric withstand, type test | 2,250 Vdc input-output; 1,500 Vdc input-baseplate and output-baseplate; 60 s | 10 | Complete | Pass, 10 of 10 | TR-26-0688 |
| Input transient | 100 V for 100 ms, full load | 6 | In progress | Pass at 25 °C and 100 °C. -40 °C run booked for 5 October 2026 | TR-26-0735 |
| Vibration and shock | 5 to 500 Hz, 5 g, 3 axes; 50 g, 11 ms half sine | 6 | Complete | Pass, 6 of 6 | TR-26-0702 |
| Thermal cycling | -40 °C to 125 °C, 500 cycles | 32 | In progress | 312 cycles done, no failures. Complete by 16 October 2026 | TR-26-0729 |
| High-temperature operating bias | 100 °C baseplate, 75 V, full load, 1,000 h | 32 | In progress | 504 h done, no failures. Complete by 9 October 2026 | TR-26-0730 |
| Temperature-humidity bias | 85 °C / 85 % RH, 75 V, 1,000 h | 32 | Planned | Starts 12 October 2026, complete by 4 December 2026 | - |
| Conducted emissions | EN 55032, 48 V, full load, with recommended input filter | 2 | Complete | Class A pass, 6.2 dB margin. Class B not met, see QT75-12 | TR-26-0719 |
| Safety | IEC/UL 62368-1, basic insulation |   | Submitted | Agency report pending | - |

**Sheet: Cost roll-up**

| Standard cost per unit, USD, at 25,000 pcs per year |   |   |
|---|---|---|
| Finance estimate 3 September 2026. COMPANY RESTRICTED: not for release outside Bexley-Thorne. |   |   |
| Item | Note | USD |
| Primary switch and clamp FETs |   | 3.42 |
| Synchronous rectifier FETs |   | 3.86 |
| Planar transformer and output inductor cores |   | 4.71 |
| Multilayer PCB, 12 layer, 3 oz |   | 6.38 |
| PWM controller NV5170 |   | 1.94 |
| Digital isolators and gate drivers |   | 2.77 |
| Ceramic capacitors |   | 3.05 |
| Bias supply parts |   | 1.12 |
| Resistors, small signal, thermistor |   | 0.83 |
| Pins and baseplate |   | 2.46 |
| Potting and thermal interface |   | 1.18 |
| Material total |   | 31.72 |
| Assembly and test, Kestrin EMS |   | 5.35 |
| Yield allowance, 2.5 % of material and assembly |   | 0.93 |
| Freight and duty |   | 0.62 |
| Full standard cost |   | 38.62 |
| Gross margin at 1,000 pcs price (USD 57.90) |   | 0.333 |
| Gross margin at 5,000 pcs price (USD 51.60) |   | 0.2516 |

**Sheet: Approved prices**

| Budgetary prices approved for external use |   |   |   |
|---|---|---|---|
| Approved L. Perkins, 10 September 2026. USD each, FCA Las Cruces, NM. Valid to 31 December 2026. |   |   |   |
| Order code | Quantity per release | Unit price (USD) | Remarks |
| QT75-48S12N or QT75-48S12P | 1 to 24 | 148 | Engineering samples, Rev C or Rev D |
| QT75-48S12N or QT75-48S12P | 25 to 99 | 96.5 |   |
| QT75-48S12N or QT75-48S12P | 100 to 499 | 71.8 |   |
| QT75-48S12N or QT75-48S12P | 500 to 999 | 63.4 |   |
| QT75-48S12N or QT75-48S12P | 1,000 to 2,499 | 57.9 |   |
| QT75-48S12N or QT75-48S12P | 2,500 to 4,999 | 54.2 |   |
| QT75-48S12N or QT75-48S12P | 5,000 and up | 51.6 |   |
| HSK-QB13 | Any | 6.85 | Heat sink kit: sink, thermal pad, four M3 screws |
| Lead time: samples 3 weeks from order; production quantities 12 weeks from order, first shipments no earlier than production release. |   |   |   |
| Packing: trays of 25. Orders of 100 and up in multiples of 25. |   |   |   |
| Budgetary only. A firm quotation is issued by Sales. |   |   |   |

## TR-26-0711\_QT75\_RevC\_characterization.xlsx

[Open the file](inputs/TR-26-0711_QT75_RevC_characterization.xlsx) · Excel workbook, 91 KB

**Sheet: Read me**

| Report | TR-26-0711  QT75-48S12 Rev C electrical characterization |
|---|---|
| Issue | B, 4 September 2026 |
| Prepared by | Lars Martin, Power Test Laboratory, Las Cruces |
| Hardware | QT75-48S12N, PCB assembly Rev C. 32 units: lot 2621A (16) and lot 2627B (16) |
| Test period | 6 July to 28 August 2026 |
| Conditions | Tbp is the baseplate temperature at the center of the baseplate, controlled on a cold plate to ±1 °C. Vin is at the module pins. Vo is at the output pins with both sense lines tied at the pins. No trim resistor fitted. |
| Full load | Io = 6.25 A (75 W). Electronic load in constant-current mode except where a sheet says otherwise. |
| Regulation | Vin, Iin, Vo and Io for each unit at 3 baseplate temperatures x 3 input voltages x 3 loads. Source for set point, total output band, line and load regulation, full-load efficiency, maximum input current and no-load input current. |
|   | Line regulation per unit = \|Vo(75 V) - Vo(18 V)\| at full load. Load regulation per unit = \|Vo(no load) - Vo(full load)\| at 48 V. Work them out at each Tbp. |
| Dynamic | Ripple and noise, turn-on and load transient at 3 baseplate temperatures x 3 input voltages. Ripple: peak to peak, 20 MHz bandwidth, full load, 10 µF tantalum + 1 µF ceramic at 50 mm from the output pins. |
|   | Turn-on delay: from Vin reaching the turn-on threshold (module enabled), or from the On/Off edge (Vin present), to 10 % of Vo. Rise time: 10 % to 90 % of Vo, full resistive load. |
|   | Load transient: 50 %-75 %-50 % of full load at 0.1 A/µs, no external capacitance beyond the ripple network. Recovery is to within 1 % of Vo. |
| Static | Input thresholds, off-state current and switching frequency at 3 baseplate temperatures, Vin = 48 V where it applies. |
| Protection | Vin = 48 V. Current limit inception is the load current at which Vo has fallen to 90 % of set point. OTP is measured once per unit at 3 A load. |
| Eff curves | 8 units, Tbp = 25 °C, 4 input voltages x 7 loads. Use for the typical efficiency curves only; table values come from Regulation. |
| Derating | Wind tunnel, Vin = 48 V. Highest continuous output current with the baseplate at or below 100 °C. Airflow along the long axis. 0.2 m/s is natural convection. |
| Cap load | Start-up into external output capacitance, Vin = 48 V, constant-resistance load, 8 units, 3 attempts each. Units counted only if all 3 attempts started. |
| Scope | Typical waveforms, unit 2621-004, Vin = 48 V, Tbp = 25 °C. |
| Notes | Unit 2621-011 was damaged by a slipped probe on 11 August before the protection tests. It has no entries on Protection (n = 31). Its other results stand. |
|   | Unit 2627-009 was retested at -40 °C on 22 July after a Kelvin clip was found loose. The retest values are the ones shown. |

**Sheet: Regulation**

| Line, load and temperature matrix |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| TR-26-0711 B, sheet 1. DMM 8½ digit on Vo; 5 mΩ precision shunt on Iin. |   |   |   |   |   |   |   |   |   |
| Unit | Lot | Tbp (°C) | Vin set (V) | Load (%) | Vin meas (V) | Iin (A) | Vo (V) | Io (A) | Remark |
| 2621-001 | 2621A | -40 | 18 | 0 | 18.007 | 0.064 | 11.9986 | 0 |   |
| 2621-001 | 2621A | -40 | 18 | 50 | 17.993 | 2.2609 | 11.9966 | 3.1253 |   |
| 2621-001 | 2621A | -40 | 18 | 100 | 17.993 | 4.6091 | 11.9935 | 6.2505 |   |
| 2621-001 | 2621A | -40 | 48 | 0 | 48.005 | 0.0386 | 12.0012 | 0 |   |
| 2621-001 | 2621A | -40 | 48 | 50 | 48.003 | 0.8514 | 11.9986 | 3.1251 |   |
| 2621-001 | 2621A | -40 | 48 | 100 | 48.002 | 1.7007 | 11.9959 | 6.2504 |   |
| 2621-001 | 2621A | -40 | 75 | 0 | 74.999 | 0.0368 | 12.0022 | 0 |   |
| 2621-001 | 2621A | -40 | 75 | 50 | 75.001 | 0.5571 | 11.9991 | 3.1244 |   |
| 2621-001 | 2621A | -40 | 75 | 100 | 75.007 | 1.0986 | 11.9967 | 6.2502 |   |
| 2621-001 | 2621A | 25 | 18 | 0 | 17.998 | 0.0668 | 12.0164 | 0 |   |
| 2621-001 | 2621A | 25 | 18 | 50 | 17.999 | 2.2826 | 12.0135 | 3.1249 |   |
| 2621-001 | 2621A | 25 | 18 | 100 | 17.996 | 4.6835 | 12.011 | 6.2503 |   |
| 2621-001 | 2621A | 25 | 48 | 0 | 48.005 | 0.0401 | 12.0187 | 0 |   |
| 2621-001 | 2621A | 25 | 48 | 50 | 48.002 | 0.8582 | 12.0159 | 3.1256 |   |
| 2621-001 | 2621A | 25 | 48 | 100 | 48.01 | 1.7191 | 12.0131 | 6.2496 |   |
| 2621-001 | 2621A | 25 | 75 | 0 | 75 | 0.038 | 12.0201 | 0 |   |
| 2621-001 | 2621A | 25 | 75 | 50 | 74.996 | 0.5615 | 12.0172 | 3.1252 |   |
| 2621-001 | 2621A | 25 | 75 | 100 | 74.994 | 1.1099 | 12.0139 | 6.25 |   |
| 2621-001 | 2621A | 100 | 18 | 0 | 18 | 0.069 | 11.9858 | 0 |   |
| 2621-001 | 2621A | 100 | 18 | 50 | 17.997 | 2.2972 | 11.9837 | 3.1249 |   |
| 2621-001 | 2621A | 100 | 18 | 100 | 17.995 | 4.7523 | 11.9804 | 6.2503 |   |
| 2621-001 | 2621A | 100 | 48 | 0 | 47.994 | 0.0416 | 11.9881 | 0 |   |
| 2621-001 | 2621A | 100 | 48 | 50 | 47.999 | 0.8611 | 11.9857 | 3.1249 |   |
| 2621-001 | 2621A | 100 | 48 | 100 | 48 | 1.7344 | 11.9828 | 6.2506 |   |
| 2621-001 | 2621A | 100 | 75 | 0 | 75 | 0.0394 | 11.9889 | 0 |   |
| 2621-001 | 2621A | 100 | 75 | 50 | 75.002 | 0.5639 | 11.9863 | 3.1251 |   |
| 2621-001 | 2621A | 100 | 75 | 100 | 75 | 1.1182 | 11.9841 | 6.2497 |   |
| 2621-002 | 2621A | -40 | 18 | 0 | 17.996 | 0.0612 | 12.01 | 0 |   |
| 2621-002 | 2621A | -40 | 18 | 50 | 18.003 | 2.269 | 12.0067 | 3.1247 |   |
| 2621-002 | 2621A | -40 | 18 | 100 | 17.993 | 4.631 | 12.0035 | 6.2504 |   |
| 2621-002 | 2621A | -40 | 48 | 0 | 47.998 | 0.0368 | 12.0128 | 0 |   |
| 2621-002 | 2621A | -40 | 48 | 50 | 48.002 | 0.8555 | 12.0089 | 3.1254 |   |
| 2621-002 | 2621A | -40 | 48 | 100 | 48.002 | 1.7076 | 12.0059 | 6.2501 |   |
| 2621-002 | 2621A | -40 | 75 | 0 | 75.001 | 0.0352 | 12.0139 | 0 |   |
| 2621-002 | 2621A | -40 | 75 | 50 | 75.006 | 0.5602 | 12.0107 | 3.1252 |   |
| 2621-002 | 2621A | -40 | 75 | 100 | 74.997 | 1.104 | 12.0071 | 6.2499 |   |
| 2621-002 | 2621A | 25 | 18 | 0 | 18 | 0.0634 | 12.0212 | 0 |   |
| 2621-002 | 2621A | 25 | 18 | 50 | 17.998 | 2.291 | 12.0176 | 3.125 |   |
| 2621-002 | 2621A | 25 | 18 | 100 | 17.998 | 4.7049 | 12.0148 | 6.2497 |   |
| 2621-002 | 2621A | 25 | 48 | 0 | 47.998 | 0.0384 | 12.0237 | 0 |   |
| 2621-002 | 2621A | 25 | 48 | 50 | 48.002 | 0.8612 | 12.0208 | 3.1247 |   |
| 2621-002 | 2621A | 25 | 48 | 100 | 48.003 | 1.7267 | 12.0182 | 6.2494 |   |
| 2621-002 | 2621A | 25 | 75 | 0 | 75.006 | 0.0365 | 12.025 | 0 |   |
| 2621-002 | 2621A | 25 | 75 | 50 | 75.004 | 0.5637 | 12.0218 | 3.1247 |   |
| 2621-002 | 2621A | 25 | 75 | 100 | 75 | 1.1145 | 12.0188 | 6.2498 |   |
| 2621-002 | 2621A | 100 | 18 | 0 | 17.997 | 0.0663 | 12.0044 | 0 |   |
| 2621-002 | 2621A | 100 | 18 | 50 | 17.992 | 2.3103 | 12.0014 | 3.1249 |   |
| 2621-002 | 2621A | 100 | 18 | 100 | 17.995 | 4.7823 | 11.9985 | 6.2503 |   |
| 2621-002 | 2621A | 100 | 48 | 0 | 47.997 | 0.04 | 12.0071 | 0 |   |
| 2621-002 | 2621A | 100 | 48 | 50 | 48.001 | 0.8661 | 12.0037 | 3.1245 |   |
| 2621-002 | 2621A | 100 | 48 | 100 | 48.005 | 1.7438 | 12.001 | 6.249 |   |
| 2621-002 | 2621A | 100 | 75 | 0 | 75.002 | 0.0378 | 12.0084 | 0 |   |
| 2621-002 | 2621A | 100 | 75 | 50 | 75 | 0.5672 | 12.0049 | 3.1246 |   |
| 2621-002 | 2621A | 100 | 75 | 100 | 74.997 | 1.1248 | 12.0023 | 6.2494 |   |
| 2621-003 | 2621A | -40 | 18 | 0 | 17.998 | 0.0635 | 12.0089 | 0 |   |
| 2621-003 | 2621A | -40 | 18 | 50 | 18 | 2.2591 | 12.0053 | 3.1255 |   |
| 2621-003 | 2621A | -40 | 18 | 100 | 17.988 | 4.6066 | 12.0015 | 6.2497 |   |

… (807 more rows in the original file)

**Sheet: Dynamic**

| Ripple, turn-on and load transient |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| TR-26-0711 B, sheet 2. |   |   |   |   |   |   |   |   |   |
| Unit | Lot | Tbp (°C) | Vin set (V) | Ripple+noise (mVpp) | Delay from Vin (ms) | Delay from On/Off (ms) | Rise time (ms) | Transient deviation (mV pk) | Recovery to 1 % (µs) |
| 2621-001 | 2621A | -40 | 18 | 101.7 | 24.9 | 6.54 | 11.06 | 211 | 123 |
| 2621-001 | 2621A | -40 | 48 | 109.7 | 25.1 | 6.52 | 10.9 | 201 | 110 |
| 2621-001 | 2621A | -40 | 75 | 125 | 25 | 6.43 | 10.93 | 194 | 109 |
| 2621-001 | 2621A | 25 | 18 | 71.5 | 22.6 | 6.13 | 10.2 | 187 | 110 |
| 2621-001 | 2621A | 25 | 48 | 75.1 | 22.6 | 5.94 | 10.24 | 174 | 99 |
| 2621-001 | 2621A | 25 | 75 | 85.6 | 22.7 | 5.85 | 10.25 | 171 | 97 |
| 2621-001 | 2621A | 100 | 18 | 66.8 | 21.6 | 5.92 | 10.09 | 191 | 111 |
| 2621-001 | 2621A | 100 | 48 | 71.4 | 21.7 | 5.8 | 9.86 | 177 | 102 |
| 2621-001 | 2621A | 100 | 75 | 82.6 | 21.4 | 5.89 | 10.06 | 175 | 100 |
| 2621-002 | 2621A | -40 | 18 | 109.1 | 25.2 | 6.37 | 10.68 | 218 | 113 |
| 2621-002 | 2621A | -40 | 48 | 118 | 25.2 | 6.56 | 10.6 | 207 | 104 |
| 2621-002 | 2621A | -40 | 75 | 133.6 | 25.1 | 6.45 | 10.38 | 202 | 100 |
| 2621-002 | 2621A | 25 | 18 | 75.4 | 23 | 6.04 | 9.8 | 189 | 100 |
| 2621-002 | 2621A | 25 | 48 | 80.3 | 22.7 | 5.93 | 10.04 | 179 | 93 |
| 2621-002 | 2621A | 25 | 75 | 91.1 | 22.5 | 5.99 | 10.08 | 175 | 91 |
| 2621-002 | 2621A | 100 | 18 | 69.7 | 22.1 | 5.93 | 9.54 | 197 | 103 |
| 2621-002 | 2621A | 100 | 48 | 75.4 | 22 | 5.89 | 9.45 | 184 | 95 |
| 2621-002 | 2621A | 100 | 75 | 86.4 | 21.7 | 5.76 | 9.68 | 179 | 93 |
| 2621-003 | 2621A | -40 | 18 | 102.1 | 27.8 | 7.12 | 9.68 | 215 | 122 |
| 2621-003 | 2621A | -40 | 48 | 110.3 | 27.7 | 7.26 | 9.72 | 199 | 109 |
| 2621-003 | 2621A | -40 | 75 | 126.6 | 27.7 | 7.21 | 9.71 | 197 | 106 |
| 2621-003 | 2621A | 25 | 18 | 69.8 | 25.4 | 6.56 | 9.08 | 190 | 107 |
| 2621-003 | 2621A | 25 | 48 | 74.8 | 25.5 | 6.64 | 8.97 | 177 | 97 |
| 2621-003 | 2621A | 25 | 75 | 85.8 | 25.4 | 6.55 | 9.1 | 174 | 94 |
| 2621-003 | 2621A | 100 | 18 | 67.4 | 24.2 | 6.52 | 8.76 | 195 | 108 |
| 2621-003 | 2621A | 100 | 48 | 72.5 | 24.3 | 6.4 | 8.67 | 180 | 98 |
| 2621-003 | 2621A | 100 | 75 | 82.3 | 24.3 | 6.35 | 8.86 | 174 | 97 |
| 2621-004 | 2621A | -40 | 18 | 98.3 | 28.5 | 7.25 | 10.45 | 221 | 115 |
| 2621-004 | 2621A | -40 | 48 | 106.3 | 28.3 | 7.32 | 10.38 | 207 | 107 |
| 2621-004 | 2621A | -40 | 75 | 121.5 | 28.2 | 7.26 | 10.4 | 203 | 104 |
| 2621-004 | 2621A | 25 | 18 | 67.7 | 25.6 | 6.92 | 9.68 | 194 | 104 |
| 2621-004 | 2621A | 25 | 48 | 72.7 | 25.8 | 6.74 | 9.86 | 182 | 97 |
| 2621-004 | 2621A | 25 | 75 | 82.9 | 25.7 | 6.81 | 9.85 | 178 | 93 |
| 2621-004 | 2621A | 100 | 18 | 65.1 | 24.7 | 6.73 | 9.57 | 198 | 109 |
| 2621-004 | 2621A | 100 | 48 | 69.9 | 24.7 | 6.59 | 9.5 | 184 | 98 |
| 2621-004 | 2621A | 100 | 75 | 80 | 24.6 | 6.55 | 9.36 | 180 | 95 |
| 2621-005 | 2621A | -40 | 18 | 100.1 | 27.5 | 6.97 | 10.37 | 214 | 113 |
| 2621-005 | 2621A | -40 | 48 | 109.7 | 27.2 | 7.06 | 10.31 | 200 | 103 |
| 2621-005 | 2621A | -40 | 75 | 124.7 | 27.3 | 7.01 | 10.31 | 198 | 104 |
| 2621-005 | 2621A | 25 | 18 | 68.4 | 24.7 | 6.41 | 9.53 | 188 | 100 |
| 2621-005 | 2621A | 25 | 48 | 73.9 | 24.7 | 6.26 | 9.47 | 174 | 90 |
| 2621-005 | 2621A | 25 | 75 | 84.2 | 24.5 | 6.5 | 9.48 | 173 | 90 |
| 2621-005 | 2621A | 100 | 18 | 66.6 | 23.7 | 6.16 | 9.35 | 190 | 102 |
| 2621-005 | 2621A | 100 | 48 | 70.8 | 23.4 | 6.2 | 9.24 | 176 | 93 |
| 2621-005 | 2621A | 100 | 75 | 80.5 | 23.6 | 6.14 | 9.24 | 173 | 92 |
| 2621-006 | 2621A | -40 | 18 | 104.8 | 26 | 6.77 | 10.58 | 216 | 113 |
| 2621-006 | 2621A | -40 | 48 | 112.5 | 25.9 | 6.53 | 10.47 | 202 | 103 |
| 2621-006 | 2621A | -40 | 75 | 126.6 | 26.2 | 6.79 | 10.69 | 201 | 101 |
| 2621-006 | 2621A | 25 | 18 | 70.6 | 22.9 | 6.17 | 9.91 | 189 | 102 |
| 2621-006 | 2621A | 25 | 48 | 77.9 | 23.7 | 6.09 | 9.87 | 176 | 93 |
| 2621-006 | 2621A | 25 | 75 | 87.1 | 23.3 | 6.4 | 9.7 | 172 | 91 |
| 2621-006 | 2621A | 100 | 18 | 70.1 | 22.5 | 6.01 | 9.62 | 194 | 104 |
| 2621-006 | 2621A | 100 | 48 | 73.6 | 22.7 | 6.01 | 9.56 | 178 | 97 |
| 2621-006 | 2621A | 100 | 75 | 84.6 | 22.8 | 5.92 | 9.7 | 178 | 94 |
| 2621-007 | 2621A | -40 | 18 | 110.8 | 26 | 6.62 | 11.27 | 213 | 116 |
| 2621-007 | 2621A | -40 | 48 | 121.5 | 25.9 | 6.67 | 11.07 | 200 | 107 |
| 2621-007 | 2621A | -40 | 75 | 137.3 | 25.4 | 6.7 | 11.35 | 195 | 103 |

… (231 more rows in the original file)

**Sheet: Static**

| Input thresholds, off-state current, switching frequency |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| TR-26-0711 B, sheet 3. |   |   |   |   |   |   |
| Unit | Lot | Tbp (°C) | Turn-on threshold (V) | Turn-off threshold (V) | Off-state Iin (mA) | Switching freq (kHz) |
| 2621-001 | 2621A | -40 | 17.03 | 15.92 | 2.31 | 270.7 |
| 2621-001 | 2621A | 25 | 16.98 | 15.85 | 2.5 | 275.3 |
| 2621-001 | 2621A | 100 | 16.93 | 15.78 | 2.84 | 277.9 |
| 2621-002 | 2621A | -40 | 17.05 | 15.85 | 2.34 | 265.3 |
| 2621-002 | 2621A | 25 | 16.98 | 15.83 | 2.52 | 270.1 |
| 2621-002 | 2621A | 100 | 16.94 | 15.75 | 2.81 | 272.8 |
| 2621-003 | 2621A | -40 | 17.16 | 15.74 | 2.4 | 261.3 |
| 2621-003 | 2621A | 25 | 17.09 | 15.71 | 2.57 | 266.4 |
| 2621-003 | 2621A | 100 | 17.03 | 15.63 | 2.92 | 269 |
| 2621-004 | 2621A | -40 | 17.13 | 15.93 | 2.39 | 270.6 |
| 2621-004 | 2621A | 25 | 17.08 | 15.88 | 2.57 | 274.8 |
| 2621-004 | 2621A | 100 | 17 | 15.81 | 2.89 | 277.8 |
| 2621-005 | 2621A | -40 | 17.01 | 15.88 | 2.41 | 264.6 |
| 2621-005 | 2621A | 25 | 16.95 | 15.82 | 2.57 | 269.3 |
| 2621-005 | 2621A | 100 | 16.91 | 15.77 | 2.9 | 272.4 |
| 2621-006 | 2621A | -40 | 17.01 | 15.84 | 2.53 | 266.1 |
| 2621-006 | 2621A | 25 | 16.94 | 15.79 | 2.7 | 270.9 |
| 2621-006 | 2621A | 100 | 16.9 | 15.75 | 3.08 | 273.6 |
| 2621-007 | 2621A | -40 | 17.07 | 15.78 | 2.36 | 263.5 |
| 2621-007 | 2621A | 25 | 17.04 | 15.74 | 2.51 | 267.1 |
| 2621-007 | 2621A | 100 | 17.01 | 15.67 | 2.87 | 271.3 |
| 2621-008 | 2621A | -40 | 17.14 | 15.79 | 2.42 | 266 |
| 2621-008 | 2621A | 25 | 17.09 | 15.74 | 2.58 | 269.9 |
| 2621-008 | 2621A | 100 | 17.02 | 15.7 | 2.91 | 273.9 |
| 2621-009 | 2621A | -40 | 17.06 | 15.75 | 2.44 | 267.2 |
| 2621-009 | 2621A | 25 | 17.01 | 15.7 | 2.63 | 272.3 |
| 2621-009 | 2621A | 100 | 16.94 | 15.66 | 2.91 | 275.4 |
| 2621-010 | 2621A | -40 | 17.18 | 16.02 | 2.52 | 263.7 |
| 2621-010 | 2621A | 25 | 17.14 | 16.01 | 2.72 | 267.9 |
| 2621-010 | 2621A | 100 | 17.07 | 15.94 | 3.06 | 270.5 |
| 2621-011 | 2621A | -40 | 16.93 | 15.98 | 2.49 | 263.4 |
| 2621-011 | 2621A | 25 | 16.87 | 15.91 | 2.66 | 268.9 |
| 2621-011 | 2621A | 100 | 16.82 | 15.87 | 3.05 | 271.6 |
| 2621-012 | 2621A | -40 | 17.06 | 15.91 | 2.48 | 267 |
| 2621-012 | 2621A | 25 | 17.02 | 15.85 | 2.67 | 271.6 |
| 2621-012 | 2621A | 100 | 16.95 | 15.8 | 3.03 | 274.6 |
| 2621-013 | 2621A | -40 | 16.98 | 15.85 | 2.53 | 269 |
| 2621-013 | 2621A | 25 | 16.93 | 15.8 | 2.74 | 273 |
| 2621-013 | 2621A | 100 | 16.87 | 15.77 | 3.08 | 276.4 |
| 2621-014 | 2621A | -40 | 16.98 | 15.87 | 2.6 | 263.1 |
| 2621-014 | 2621A | 25 | 16.91 | 15.82 | 2.81 | 268.5 |
| 2621-014 | 2621A | 100 | 16.88 | 15.76 | 3.18 | 271.2 |
| 2621-015 | 2621A | -40 | 17.09 | 15.77 | 2.5 | 266.3 |
| 2621-015 | 2621A | 25 | 17.04 | 15.72 | 2.68 | 270.8 |
| 2621-015 | 2621A | 100 | 16.96 | 15.66 | 3.04 | 273.6 |
| 2621-016 | 2621A | -40 | 17.17 | 15.82 | 2.41 | 274.1 |
| 2621-016 | 2621A | 25 | 17.1 | 15.79 | 2.6 | 278.8 |
| 2621-016 | 2621A | 100 | 17.06 | 15.72 | 2.91 | 281.8 |
| 2627-001 | 2627B | -40 | 17.16 | 15.88 | 2.55 | 265 |
| 2627-001 | 2627B | 25 | 17.11 | 15.82 | 2.73 | 269.5 |
| 2627-001 | 2627B | 100 | 17.06 | 15.77 | 3.11 | 273.1 |
| 2627-002 | 2627B | -40 | 16.98 | 15.84 | 2.43 | 263 |
| 2627-002 | 2627B | 25 | 16.92 | 15.78 | 2.59 | 268.8 |
| 2627-002 | 2627B | 100 | 16.86 | 15.75 | 2.93 | 271.5 |
| 2627-003 | 2627B | -40 | 16.95 | 15.8 | 2.52 | 266.7 |
| 2627-003 | 2627B | 25 | 16.87 | 15.74 | 2.7 | 271.6 |
| 2627-003 | 2627B | 100 | 16.81 | 15.67 | 3.08 | 274.6 |

… (39 more rows in the original file)

**Sheet: Protection**

| Current limit, over-voltage, over-temperature |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| TR-26-0711 B, sheet 4. OTP columns are filled on the 100 °C row only (one measurement per unit). |   |   |   |   |   |   |   |
| Unit | Lot | Tbp (°C) | Current limit inception (A) | OVP trip at output (V) | Short-circuit avg current, hiccup (A) | OTP trip, Tbp (°C) | OTP restart, Tbp (°C) |
| 2621-001 | 2621A | -40 | 8.33 | 14.21 | 1.24 |   |   |
| 2621-001 | 2621A | 25 | 8.02 | 14.27 | 1.18 |   |   |
| 2621-001 | 2621A | 100 | 7.68 | 14.34 | 1.16 | 111.8 | 100 |
| 2621-002 | 2621A | -40 | 8.61 | 14.3 | 1.27 |   |   |
| 2621-002 | 2621A | 25 | 8.3 | 14.4 | 1.22 |   |   |
| 2621-002 | 2621A | 100 | 7.94 | 14.46 | 1.18 | 111.9 | 99.7 |
| 2621-003 | 2621A | -40 | 8.48 | 14.41 | 1.17 |   |   |
| 2621-003 | 2621A | 25 | 8.19 | 14.48 | 1.12 |   |   |
| 2621-003 | 2621A | 100 | 7.79 | 14.56 | 1.08 | 110.4 | 98.9 |
| 2621-004 | 2621A | -40 | 8.47 | 14.17 | 1.3 |   |   |
| 2621-004 | 2621A | 25 | 8.12 | 14.25 | 1.26 |   |   |
| 2621-004 | 2621A | 100 | 7.79 | 14.34 | 1.21 | 111.8 | 99.3 |
| 2621-005 | 2621A | -40 | 8.35 | 14.36 | 1.27 |   |   |
| 2621-005 | 2621A | 25 | 8.03 | 14.42 | 1.22 |   |   |
| 2621-005 | 2621A | 100 | 7.69 | 14.52 | 1.16 | 112 | 99.8 |
| 2621-006 | 2621A | -40 | 8.24 | 14.26 | 1.18 |   |   |
| 2621-006 | 2621A | 25 | 7.95 | 14.31 | 1.12 |   |   |
| 2621-006 | 2621A | 100 | 7.58 | 14.4 | 1.07 | 110.9 | 99.6 |
| 2621-007 | 2621A | -40 | 8.41 | 14.47 | 1.27 |   |   |
| 2621-007 | 2621A | 25 | 8.06 | 14.55 | 1.21 |   |   |
| 2621-007 | 2621A | 100 | 7.75 | 14.65 | 1.16 | 112.7 | 101 |
| 2621-008 | 2621A | -40 | 8.28 | 14.37 | 1.12 |   |   |
| 2621-008 | 2621A | 25 | 7.95 | 14.43 | 1.06 |   |   |
| 2621-008 | 2621A | 100 | 7.61 | 14.52 | 1.02 | 112.8 | 100.3 |
| 2621-009 | 2621A | -40 | 8.32 | 14.37 | 1.22 |   |   |
| 2621-009 | 2621A | 25 | 8.01 | 14.45 | 1.17 |   |   |
| 2621-009 | 2621A | 100 | 7.64 | 14.52 | 1.13 | 113.4 | 101.5 |
| 2621-010 | 2621A | -40 | 8.29 | 14.26 | 1.22 |   |   |
| 2621-010 | 2621A | 25 | 8 | 14.36 | 1.19 |   |   |
| 2621-010 | 2621A | 100 | 7.6 | 14.42 | 1.12 | 109.6 | 96 |
| 2621-012 | 2621A | -40 | 8.4 | 14.08 | 1.35 |   |   |
| 2621-012 | 2621A | 25 | 8.08 | 14.16 | 1.29 |   |   |
| 2621-012 | 2621A | 100 | 7.7 | 14.2 | 1.25 | 109.9 | 97.5 |
| 2621-013 | 2621A | -40 | 8.31 | 14.54 | 1.22 |   |   |
| 2621-013 | 2621A | 25 | 7.99 | 14.62 | 1.17 |   |   |
| 2621-013 | 2621A | 100 | 7.64 | 14.69 | 1.13 | 111.3 | 100.1 |
| 2621-014 | 2621A | -40 | 8.31 | 14.24 | 1.25 |   |   |
| 2621-014 | 2621A | 25 | 8.01 | 14.3 | 1.17 |   |   |
| 2621-014 | 2621A | 100 | 7.64 | 14.38 | 1.15 | 109.8 | 99 |
| 2621-015 | 2621A | -40 | 8.44 | 14.21 | 1.24 |   |   |
| 2621-015 | 2621A | 25 | 8.13 | 14.27 | 1.17 |   |   |
| 2621-015 | 2621A | 100 | 7.77 | 14.38 | 1.13 | 112.3 | 101 |
| 2621-016 | 2621A | -40 | 8.29 | 14.38 | 1.22 |   |   |
| 2621-016 | 2621A | 25 | 7.99 | 14.46 | 1.18 |   |   |
| 2621-016 | 2621A | 100 | 7.62 | 14.52 | 1.15 | 115.2 | 103.2 |
| 2627-001 | 2627B | -40 | 8.4 | 14.35 | 1.31 |   |   |
| 2627-001 | 2627B | 25 | 8.09 | 14.42 | 1.22 |   |   |
| 2627-001 | 2627B | 100 | 7.72 | 14.49 | 1.2 | 111.7 | 99.3 |
| 2627-002 | 2627B | -40 | 8.35 | 14.35 | 1.28 |   |   |
| 2627-002 | 2627B | 25 | 8.06 | 14.4 | 1.24 |   |   |
| 2627-002 | 2627B | 100 | 7.68 | 14.49 | 1.17 | 111.3 | 99.5 |
| 2627-003 | 2627B | -40 | 8.59 | 14.36 | 1.24 |   |   |
| 2627-003 | 2627B | 25 | 8.29 | 14.44 | 1.19 |   |   |
| 2627-003 | 2627B | 100 | 7.92 | 14.53 | 1.16 | 111.8 | 100.4 |
| 2627-004 | 2627B | -40 | 8.47 | 14.45 | 1.26 |   |   |
| 2627-004 | 2627B | 25 | 8.17 | 14.54 | 1.18 |   |   |
| 2627-004 | 2627B | 100 | 7.79 | 14.62 | 1.14 | 112.9 | 101.5 |

… (36 more rows in the original file)

**Sheet: Eff curves**

| Efficiency against load, Tbp = 25 °C |   |   |   |   |   |
|---|---|---|---|---|---|
| TR-26-0711 B, sheet 5. 8 units. |   |   |   |   |   |
| Unit | Vin (V) | Io (A) | Iin (A) | Vo (V) | Efficiency (%) |
| 2621-001 | 18 | 0.625 | 0.4921 | 12.0163 | 84.79 |
| 2621-001 | 18 | 1.25 | 0.9287 | 12.0156 | 89.85 |
| 2621-001 | 18 | 2.5 | 1.8244 | 12.0144 | 91.46 |
| 2621-001 | 18 | 3.75 | 2.7477 | 12.0138 | 91.09 |
| 2621-001 | 18 | 4.6875 | 3.4594 | 12.0122 | 90.42 |
| 2621-001 | 18 | 5.625 | 4.1872 | 12.0118 | 89.65 |
| 2621-001 | 18 | 6.25 | 4.6815 | 12.0105 | 89.08 |
| 2621-001 | 24 | 0.625 | 0.3722 | 12.0164 | 84.08 |
| 2621-001 | 24 | 1.25 | 0.6993 | 12.0162 | 89.5 |
| 2621-001 | 24 | 2.5 | 1.3635 | 12.0147 | 91.79 |
| 2621-001 | 24 | 3.75 | 2.0478 | 12.0136 | 91.66 |
| 2621-001 | 24 | 4.6875 | 2.5729 | 12.0127 | 91.19 |
| 2621-001 | 24 | 5.625 | 3.1088 | 12.0132 | 90.57 |
| 2621-001 | 24 | 6.25 | 3.4717 | 12.0119 | 90.1 |
| 2621-001 | 48 | 0.625 | 0.1985 | 12.0183 | 78.85 |
| 2621-001 | 48 | 1.25 | 0.361 | 12.0171 | 86.68 |
| 2621-001 | 48 | 2.5 | 0.6902 | 12.0166 | 90.68 |
| 2621-001 | 48 | 3.75 | 1.0266 | 12.0149 | 91.44 |
| 2621-001 | 48 | 4.6875 | 1.283 | 12.0147 | 91.45 |
| 2621-001 | 48 | 5.625 | 1.5436 | 12.0139 | 91.21 |
| 2621-001 | 48 | 6.25 | 1.7194 | 12.0136 | 90.98 |
| 2621-001 | 75 | 0.625 | 0.1391 | 12.0192 | 72.02 |
| 2621-001 | 75 | 1.25 | 0.2431 | 12.0188 | 82.39 |
| 2621-001 | 75 | 2.5 | 0.4546 | 12.0174 | 88.12 |
| 2621-001 | 75 | 3.75 | 0.6692 | 12.0163 | 89.78 |
| 2621-001 | 75 | 4.6875 | 0.8325 | 12.0156 | 90.21 |
| 2621-001 | 75 | 5.625 | 0.998 | 12.0147 | 90.29 |
| 2621-001 | 75 | 6.25 | 1.1095 | 12.0141 | 90.23 |
| 2621-002 | 18 | 0.625 | 0.4949 | 12.0205 | 84.33 |
| 2621-002 | 18 | 1.25 | 0.9326 | 12.0198 | 89.51 |
| 2621-002 | 18 | 2.5 | 1.8316 | 12.0187 | 91.14 |
| 2621-002 | 18 | 3.75 | 2.7589 | 12.0172 | 90.75 |
| 2621-002 | 18 | 4.6875 | 3.4749 | 12.0164 | 90.05 |
| 2621-002 | 18 | 5.625 | 4.2069 | 12.0153 | 89.25 |
| 2621-002 | 18 | 6.25 | 4.7044 | 12.0149 | 88.68 |
| 2621-002 | 24 | 0.625 | 0.375 | 12.0205 | 83.47 |
| 2621-002 | 24 | 1.25 | 0.7017 | 12.0206 | 89.22 |
| 2621-002 | 24 | 2.5 | 1.3695 | 12.02 | 91.43 |
| 2621-002 | 24 | 3.75 | 2.0559 | 12.0179 | 91.34 |
| 2621-002 | 24 | 4.6875 | 2.5839 | 12.0175 | 90.84 |
| 2621-002 | 24 | 5.625 | 3.1214 | 12.0163 | 90.23 |
| 2621-002 | 24 | 6.25 | 3.4868 | 12.0154 | 89.74 |
| 2621-002 | 48 | 0.625 | 0.1998 | 12.0234 | 78.34 |
| 2621-002 | 48 | 1.25 | 0.3633 | 12.0232 | 86.19 |
| 2621-002 | 48 | 2.5 | 0.6937 | 12.021 | 90.25 |
| 2621-002 | 48 | 3.75 | 1.031 | 12.02 | 91.08 |
| 2621-002 | 48 | 4.6875 | 1.2885 | 12.0189 | 91.09 |
| 2621-002 | 48 | 5.625 | 1.55 | 12.0187 | 90.87 |
| 2621-002 | 48 | 6.25 | 1.7265 | 12.0177 | 90.63 |
| 2621-002 | 75 | 0.625 | 0.1409 | 12.0244 | 71.12 |
| 2621-002 | 75 | 1.25 | 0.2452 | 12.0241 | 81.73 |
| 2621-002 | 75 | 2.5 | 0.4569 | 12.0222 | 87.72 |
| 2621-002 | 75 | 3.75 | 0.6722 | 12.0212 | 89.42 |
| 2621-002 | 75 | 4.6875 | 0.8364 | 12.0204 | 89.82 |
| 2621-002 | 75 | 5.625 | 1.0027 | 12.0198 | 89.91 |
| 2621-002 | 75 | 6.25 | 1.1146 | 12.0182 | 89.85 |
| 2621-003 | 18 | 0.625 | 0.4913 | 12.0307 | 85.03 |

… (167 more rows in the original file)

**Sheet: Derating**

| Maximum continuous output current (A), Vin = 48 V, Tbp ≤ 100 °C |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| TR-26-0711 B, sheet 6. Heat sink: kit HSK-QB13, 12.7 mm fins, with supplied thermal pad. |   |   |   |   |   |   |
| Ambient (°C) | No heat sink, 0.2 m/s | No heat sink, 1 m/s | No heat sink, 2 m/s | HSK-QB13, 0.2 m/s | HSK-QB13, 1 m/s | HSK-QB13, 2 m/s |
| 25 | 6.25 | 6.25 | 6.25 | 6.25 | 6.25 | 6.25 |
| 30 | 6.25 | 6.25 | 6.25 | 6.25 | 6.25 | 6.25 |
| 35 | 6.25 | 6.25 | 6.25 | 6.25 | 6.25 | 6.25 |
| 40 | 5.9 | 6.25 | 6.25 | 6.25 | 6.25 | 6.25 |
| 45 | 5.5 | 6.25 | 6.25 | 6.25 | 6.25 | 6.25 |
| 50 | 5.1 | 6.25 | 6.25 | 6.25 | 6.25 | 6.25 |
| 55 | 4.65 | 6.25 | 6.25 | 6.25 | 6.25 | 6.25 |
| 60 | 4.2 | 5.95 | 6.25 | 6.25 | 6.25 | 6.25 |
| 65 | 3.7 | 5.35 | 6.25 | 5.65 | 6.25 | 6.25 |
| 70 | 3.1 | 4.7 | 6.15 | 5 | 6.25 | 6.25 |
| 75 | 2.4 | 4 | 5.35 | 4.25 | 6.25 | 6.25 |
| 80 | 1.55 | 3.15 | 4.4 | 3.4 | 5.45 | 6.25 |
| 85 | 0.2 | 2.05 | 3.3 | 2.3 | 4.25 | 5.9 |

**Sheet: Cap load**

| Start-up into external output capacitance: units started, of 8 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| TR-26-0711 B, sheet 7. Vin = 48 V, constant-resistance load, aluminum electrolytic + 10 % ceramic. Units that did not start stayed in hiccup. |   |   |   |   |   |   |
| Tbp (°C) | Load (%) | 1,000 µF | 2,200 µF | 3,300 µF | 4,700 µF | 6,800 µF |
| -40 | 50 | 8 | 8 | 8 | 8 | 8 |
| -40 | 100 | 8 | 8 | 8 | 5 | 0 |
| -30 | 50 | 8 | 8 | 8 | 8 | 8 |
| -30 | 100 | 8 | 8 | 8 | 7 | 2 |
| -20 | 50 | 8 | 8 | 8 | 8 | 8 |
| -20 | 100 | 8 | 8 | 8 | 8 | 8 |
| 25 | 50 | 8 | 8 | 8 | 8 | 8 |
| 25 | 100 | 8 | 8 | 8 | 8 | 8 |
| 100 | 50 | 8 | 8 | 8 | 8 | 8 |
| 100 | 100 | 8 | 8 | 8 | 8 | 8 |

**Sheet: Scope**

| Typical waveforms, unit 2621-004, Vin = 48 V, Tbp = 25 °C |   |   |   |   |   |
|---|---|---|---|---|---|
| Left: load step 50 %-75 %-50 % at 0.1 A/µs, Vo AC-coupled. Right: turn-on by application of Vin (threshold reached at t = 0), full resistive load. |   |   |   |   |   |
| Time (µs) | Vo deviation (mV) | Io (A) | Time (ms) | Vin (V) | Vo (V) |
| -50 | -4.6 | 3.125 | -10 | 0.05 | -0.003 |
| -47.5 | 1.1 | 3.125 | -9.8 | -0.03 | 0.007 |
| -45 | 4.3 | 3.125 | -9.6 | -0.07 | -0.009 |
| -42.5 | -1.6 | 3.125 | -9.4 | -0.03 | -0.001 |
| -40 | -1.4 | 3.125 | -9.2 | 0.01 | -0.005 |
| -37.5 | 2.9 | 3.125 | -9 | -0.06 | 0.005 |
| -35 | -2.8 | 3.125 | -8.8 | -0.02 | 0.005 |
| -32.5 | 0.9 | 3.125 | -8.6 | 0 | 0.003 |
| -30 | -3 | 3.125 | -8.4 | 0.04 | -0.025 |
| -27.5 | -6.1 | 3.125 | -8.2 | 0.03 | 0.009 |
| -25 | -0.7 | 3.125 | -8 | 0.04 | 0.02 |
| -22.5 | -4.1 | 3.125 | -7.8 | -0.11 | 0.005 |
| -20 | 1 | 3.125 | -7.6 | 0.03 | -0.002 |
| -17.5 | -10.5 | 3.125 | -7.4 | 0.03 | 0.006 |
| -15 | 3.6 | 3.125 | -7.2 | 0 | 0.011 |
| -12.5 | 2 | 3.125 | -7 | -0.04 | 0 |
| -10 | -0.5 | 3.125 | -6.8 | 0.03 | 0.012 |
| -7.5 | -2.4 | 3.125 | -6.6 | 0.06 | -0.012 |
| -5 | 0 | 3.125 | -6.4 | 0.04 | 0.02 |
| -2.5 | -1.2 | 3.125 | -6.2 | -0.01 | 0.011 |
| 0 | 1.2 | 3.125 | -6 | -0.03 | 0.006 |
| 2.5 | -26.5 | 3.375 | -5.8 | 0.16 | 0.022 |
| 5 | -54.4 | 3.625 | -5.6 | -0.07 | 0 |
| 7.5 | -74.9 | 3.875 | -5.4 | 0.02 | -0.024 |
| 10 | -89 | 4.125 | -5.2 | -0.02 | 0.01 |
| 12.5 | -102.2 | 4.375 | -5 | 0.04 | -0.003 |
| 15 | -123.3 | 4.625 | -4.8 | -0.03 | -0.031 |
| 17.5 | -130.5 | 4.688 | -4.6 | -0.04 | -0.022 |
| 20 | -142.6 | 4.688 | -4.4 | -0.05 | 0.015 |
| 22.5 | -154.6 | 4.688 | -4.2 | -0.02 | -0.001 |
| 25 | -161.7 | 4.688 | -4 | -0.03 | 0.051 |
| 27.5 | -174 | 4.688 | -3.8 | 0.05 | -0.011 |
| 30 | -164 | 4.688 | -3.6 | 0 | 0.009 |
| 32.5 | -170.3 | 4.688 | -3.4 | -0.08 | -0.008 |
| 35 | -182.3 | 4.688 | -3.2 | -0.03 | 0.025 |
| 37.5 | -179.1 | 4.688 | -3 | 0.06 | -0.018 |
| 40 | -184.6 | 4.688 | -2.8 | -0.12 | -0.011 |
| 42.5 | -186.1 | 4.688 | -2.6 | -0.09 | -0.013 |
| 45 | -178.6 | 4.688 | -2.4 | -0.01 | 0.028 |
| 47.5 | -177.4 | 4.688 | -2.2 | 0 | -0.003 |
| 50 | -178.8 | 4.688 | -2 | 0.07 | 0.012 |
| 52.5 | -173.8 | 4.688 | -1.8 | -0.03 | -0.003 |
| 55 | -180.9 | 4.688 | -1.6 | -0.02 | 0.006 |
| 57.5 | -180.5 | 4.688 | -1.4 | -0.09 | -0.001 |
| 60 | -177.9 | 4.688 | -1.2 | -0.03 | 0.018 |
| 62.5 | -161.7 | 4.688 | -1 | 0 | -0.016 |
| 65 | -165.4 | 4.688 | -0.8 | -0.01 | -0.015 |
| 67.5 | -166.8 | 4.688 | -0.6 | -0.02 | -0.013 |
| 70 | -163.5 | 4.688 | -0.4 | -0.01 | 0 |
| 72.5 | -153.4 | 4.688 | -0.2 | -0.03 | 0.017 |
| 75 | -156.5 | 4.688 | 0 | -0.01 | 0.014 |
| 77.5 | -152 | 4.688 | 0.2 | 48.01 | -0.005 |
| 80 | -136.4 | 4.688 | 0.4 | 48.04 | -0.031 |
| 82.5 | -142.6 | 4.688 | 0.6 | 47.99 | 0.005 |
| 85 | -137.2 | 4.688 | 0.8 | 48.02 | 0.011 |
| 87.5 | -135.5 | 4.688 | 1 | 48.02 | -0.01 |
| 90 | -122.6 | 4.688 | 1.2 | 47.96 | 0.001 |

… (363 more rows in the original file)
