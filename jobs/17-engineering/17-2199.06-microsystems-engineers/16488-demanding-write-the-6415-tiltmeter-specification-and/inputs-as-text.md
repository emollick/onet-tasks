# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-04-08\_Wagner\_6415\_questions.eml

[Open the file](inputs/2026-04-08_Wagner_6415_questions.eml) · email, 2 KB

```
From: Logan Wagner <lwagner@meduxnekeaggeo.com>
To: Lauren Miller <lmiller@fishriverinstruments.com>
Date: Wed, 08 Apr 2026 15:22:41 -0400
Subject: 6415 questions before we finish the submittal (PO 26-0388, 12 units)

Lauren,

Thanks for the loan of the demo unit (S/N 0104). Twelve 6415s are on order for the abutment and wing wall job and I have to send the owner a submittal with your spec table in it. Things I could not find on the P3 sheet:

1. Spec clause. The owner's instrumentation section says: "2.3.B  With the instrument on a stationary base, the zero reading on either axis shall not change by more than 0.010 degree from its value at +20 C at any temperature from -30 C to +50 C. Submit manufacturer's published specification." P3 says 0.008 so I think we are fine, but they want it from the released document and not a preliminary sheet.

2. Power. One 12 V, 12 Ah sealed lead-acid battery in the logger box, small solar panel. The owner wants 14 days with no sun, in January. Logger draws 5 mA all the time and cuts off at 11.3 V. With the 6410s we switched the sensors on for 2 s each hour, read, and switched off. P3 says 1 s warm-up, so same again?

3. Cable. All twelve on one line. Logger to the first unit is 120 m, then 15 m from each unit to the next. We would buy your 22 AWG cable. The battery feeds the sensors straight through a relay in the logger. Any trouble with that?

4. Alarms. Owner is asking for amber at 0.010 degree of change and red at 0.020, checked every hour, any season. Can the instrument carry that?

5. Registers. I polled the demo unit at 30001 and 30002 and got E2F4 and FFFF. My logger makes that -4872.60161 degrees, which would be quite a wall. What am I doing wrong?

6. Mounting. The wing wall has a 1:12 batter, so a bracket bolted flat to it leans 4.8 degrees, all of it on B. We zero everything at installation anyway, so is there any reason to spend time levelling them? Crew time up there is not cheap.

7. How do I check one in place in two years' time without taking it back to you? And how do I turn degrees into mm at the top of a 3 m panel? The owner thinks in mm.

I need to send the package out on the 24th.

Logan Wagner, P.E.
Meduxnekeag Geotechnical, Houlton, Maine
```

## 6415-OD\_outline\_drawing\_revB.pdf

[Open the file](inputs/6415-OD_outline_drawing_revB.pdf) · PDF, 43 KB

```
A+
B+
MODEL 6415
S/N 6415-____
IN
OUT
150
138
80
3 × Ø5.5 THRU, holes 60 apart at gland end
PLAN VIEW
55
A+
SIDE VIEW (base 6 thick)
TERMINALS (inside lid; IN and OUT rows are joined on the board)
TERM
SIGNAL
6415 CABLE, P/N 02-422
1
+V  (9 to 28 V DC at the terminal)
Red
2
0 V
Black
3
D+
White
4
D−
Green
5
SHLD  (not joined to the case)
Bare drain
NOTES
1.  Dimensions in millimetres. Tolerance ±0.5 unless shown.
2.  Reading on an axis is positive when its + end is above level.
3.  Case: die-cast aluminum A380, grey powder coat. Lid: 4 captive M4 screws,
     1.5 N·m, silicone gasket.
4.  Base pads at the three holes machined flat within 0.05.
     Fix with three M5 or No. 10 stainless screws, 3 N·m.
5.  Glands: M16, for cable 5 to 9 mm diameter, 2.5 N·m. Blanking plug 02-431
     supplied for the last unit on a line.
6.  Cable 02-422: two twisted pairs, 22 AWG stranded tinned copper, foil and
     braid shield, PUR jacket, 6.4 mm diameter.
7.  Case ground: M4 stud beside the A+ hole, not shown.
8.  Mass 0.68 kg.
9.  Wall bracket 6415-BRK (separate item): stainless angle, fixes with two M10
     anchors 100 apart, holds the base level on a vertical face. Slots and
     jacking screws give ±5° of adjustment on both axes.
FISH RIVER INSTRUMENTS, INC.   FORT KENT, MAINE
OUTLINE, MODEL 6415 BIAXIAL TILTMETER
Drawn H. Valdez  2025-08-14      Checked J. Garrett  2025-08-20
DRAWING 6415-OD     SHEET 1 OF 1     NOT TO SCALE
REV B  2025-11-03
```

## 6415\_interface\_notes\_fw2.1.txt

[Open the file](inputs/6415_interface_notes_fw2.1.txt) · text, 3 KB

```
6415 firmware 2.1 - interface notes
J. Flores, 2026-03-11. Working notes, internal. Covers what the register
file does; nobody has turned this into words for customers yet.

PHYSICAL
  RS-485 half duplex, Modbus RTU. 1/8 unit load transceiver.
  Default: address 1, 19200 baud, 8 data, even parity, 1 stop.
  Every unit leaves the building at address 1.
  First valid reply 0.8 s after power reaches the terminals.
  Reply starts 4 to 12 ms after end of request.
  Internal 120 ohm terminator is off by default, see TERM.

INPUT REGISTERS  (function 04)      addresses are the ones on the wire, hex, start at 0
  0000-0001  TILT_A    int32   1 count = 0.00001 deg
  0002-0003  TILT_B    int32   1 count = 0.00001 deg
  0004       TEMP      int16   1 count = 0.01 C   (inside the case)
  0005       STATUS    bits, below
  0006-0007  SERIAL    uint32  digits after the dash, so 6415-0171 reads 171
  0008       FWVER     uint16  210 = 2.10
  0009       VIN       uint16  mV at the unit's terminals

  32-bit values: low word at the lower address. Bytes inside each word are
  the usual Modbus order. It is that way round because the 6410 did it and
  the old logger programs depend on it.

  TILT_A = angle between the A axis and horizontal, B the same. Computed as
  asin(a/g) on each axis by itself. Not roll and pitch.

STATUS
  bit 0  WINDOW   averaging window not full yet
  bit 1  RANGE    an axis is beyond 15.5 deg
  bit 2  LOWV     VIN under 9.0 V at any time since power on
  bit 3  FAULT    sensor self-check failed, tilt registers hold 0x80000000

HOLDING REGISTERS  (function 03 read, 06 or 16 write; kept through power off)
  0000       ADDR      1 to 247. Reply comes from the old address, then the
                       new one is live.
  0001       BAUD      0 = 9600, 1 = 19200, 2 = 38400. Live after power cycle.
  0002       AVGWIN    1 to 600 s, default 10
  0003       PARITY    0 = none (2 stop), 1 = even. Live after power cycle.
  0004       TERM      1 = internal 120 ohm across D+/D- on
  0005-0006  ZERO_A    int32, same scaling and word order. Subtracted from
                       TILT_A. Default 0.
  0007-0008  ZERO_B    same for B

  Broadcast (address 0) writes are obeyed, including ADDR.

AVERAGING
  Plain running mean of the last AVGWIN seconds, refreshed once a second.
  Until the window is full TILT holds the mean of whatever has arrived so
  far and WINDOW is set. Changing AVGWIN empties the window. So does a
  power cycle.

FACTORY BLOCK  (do not pass on)
  Write 5A6C to holding 00FF to open 0100-013F: cal coefficients, serial,
  ship date. Closes on power off. Writing in here voids the calibration.

EXCEPTIONS
  01 bad function, 02 bad address, 03 bad value. No reply on a CRC error.

BUS CAPTURE, unit at address 1 on my bench, 2026-03-10  (hex, CRC at the end)
  > 01 04 00 00 00 06 70 08
  < 01 04 0C E2 40 00 01 AB 56 FF FE 08 59 00 00 24 B9
      Display at the time: A +1.23456  B -0.87210  T 21.37
  > 01 04 00 00 00 06 70 08
  < 01 04 0C E2 F4 FF FF A3 93 00 00 F8 B8 00 01 11 5B
      taken in the freezer, 4 s after switch on

  > 01 06 00 02 00 1E A8 02            (AVGWIN to 30)
  < 01 06 00 02 00 1E A8 02
  > 01 06 00 00 00 07 C8 08            (ADDR to 7)
  < 01 06 00 00 00 07 C8 08
  > 07 04 00 09 00 01 E1 AE            (VIN)
  < 07 04 02 2E 40 2D 60
```

## 6415\_preliminary\_data\_sheet\_P3.pdf

[Open the file](inputs/6415_preliminary_data_sheet_P3.pdf) · PDF, 41 KB

```
Fish River Instruments, Inc.   6415 P3
Page 1
Model 6415 Biaxial MEMS Tiltmeter
Preliminary data sheet P3, 22 January 2026. Fish River Instruments, Inc., 41 Market Street, Fort Kent, Maine
The 6415 measures tilt on two axes at once and sends it digitally, so long cables add no error. Made for bridges,
retaining walls, dams and buildings that have to be watched for years. A drop-in step up from our 6410.
Specification
Value
Range
±15°, both axes
Resolution
0.00001°
Noise
0.00002° with 300 s averaging
Nonlinearity
±0.008° max
Zero change with temperature
±0.008° max, −30 to +50 °C¹
Temperature coefficient of zero
0.00005°/°C typical
Cross-axis
Axes fully independent
Long-term stability
Better than ±0.005° a year, guaranteed
Warm-up
1 s
Operating temperature
−40 to +70 °C, fully compensated
Supply
9 to 28 V DC, 18 mA
Output
RS-485, Modbus RTU, up to 32 units on a line
Cable
Up to 1200 m
Enclosure
Die-cast aluminum, IP68
Approvals
CE, FCC Part 15 Class B
¹ Measured on the first two evaluation lots.
Preliminary. Figures may change before release. Contact Lauren Miller, lmiller@fishriverinstruments.com, 207-555-0142.
```

## ATP-6415\_revC.docx

[Open the file](inputs/ATP-6415_revC.docx) · Word document, 37 KB

#### ATP-6415 Calibration and acceptance test, Model 6415

Rev C, 4 March 2026. Owner: Jean Garrett, Manufacturing Test. Internal.

Every unit goes through all steps in this order. No sampling. Stations log to the test database by serial number.

##### Calibration

| **Step** | **Station** | **What is done**                                                                                                                                                                                                                                    |
|----------|-------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 10       | 2           | Scale and linearity at +20 °C. Fit a straight line through −15, 0 and +15° on each axis. Write scale and offset.                                                                                                                                    |
| 20       | 2           | Axis alignment. Tilt B to ±15° with A level, then A to ±15° with B level. Record the reading on the level axis. Not corrected in firmware.                                                                                                          |
| 30       | 4           | Temperature. Soak 90 min at each of −20, +20 and +50 °C, unit powered. Fit a second-order curve of zero against internal temperature through the three points. Write the coefficients. Station 4 measures the tilt of its own plate and removes it. |
| 40       | 4           | Span over temperature: lot constant from the sensor sheet. Not adjusted per unit.                                                                                                                                                                   |

##### Acceptance

| **Step** | **Station** | **Check**                                                                                      | **Limit**                       |
|----------|-------------|------------------------------------------------------------------------------------------------|---------------------------------|
| 50       | 2           | Linearity at +20 °C, read at −15, −7.5, 0, +7.5, +15°                                          | ±0.008°                         |
| 55       | 2           | Level-axis reading from step 20, as a share of the sine of the tilt on the other axis          | ±0.50 %                         |
| 60       | 4           | Zero over temperature. Repeat the −20, +20 and +50 °C soaks with the new coefficients in place | ±0.004° from the +20 °C reading |
| 70       | 2           | As-shipped zero on the level block                                                             | ±0.1°                           |
| 80       | 6           | Noise: standard deviation of 60 readings at 1 s window                                         | 0.0007° max                     |
| 85       | 6           | Supply current at 12 V; reply at 9.0 V and 28.0 V                                              | 22 mA max; replies              |
| 90       | 6           | Leak: 20 kPa vacuum decay, 60 s                                                                | Pass/fail                       |
| 95       | 6           | Address 1, 19200, even parity, AVGWIN 10, TERM 0, ZERO 0 confirmed. Print test certificate     | —                               |

Station uncertainty, two standard deviations: station 2 0.0010° in angle and 0.02 % in alignment; station 4 0.0010°. Limits above already stand inside what the product has to do by at least that much.

Units leave step 60 having been proved over the full compensated temperature range. First-pass yield, lots 2537, 2544 and 2606: 30 of 31. One unit failed step 90.

The test certificate sent with each unit lists serial number, date, linearity readings from step 50, zero readings from step 60 and as-shipped zero from step 70.

## DCS-07\_customer\_documents.docx

[Open the file](inputs/DCS-07_customer_documents.docx) · Word document, 37 KB

#### DCS-07 Customer documents

Issue 4, 3 June 2025. Owner: Tammy Gilbert, Document Control.

##### What a customer can rely on

A minimum or maximum in a customer document is a promise. Any unit we ship must meet it, under the conditions printed beside it, and we replace units that do not. “Typical” is what an ordinary unit from current production does, and carries no promise. Mark which is which on every line of a specification table. Print the conditions with the number.

Do not print an approval, rating or certificate we do not hold.

##### What stays in the building

Lot numbers, yields, test report and ECN numbers, supplier and material names, production test steps and limits, names of other customers, anything marked internal or “do not pass on”.

##### Numbering

Manuals are MAN- and the model number, with a revision letter starting at A. Put number, revision and month of issue on the cover and in the footer of every page. Page numbers as “n of N”. First issue says it replaces any preliminary sheet, by name.

##### Layout

US Letter, portrait, prints in black and white without losing anything. Body type 10 point or larger. Number the figures and tables and refer to each in the text. Contents list if over eight pages. 24 pages is the limit: it lives in a truck.

Metric units first. Inch or foot sizes in brackets where a field crew will buy or drill something. Angles in decimal degrees; give mm/m once for comparison.

Company block on the last page: Fish River Instruments, Inc., 41 Market Street, Fort Kent, Maine 04743. 207-555-0140. support@fishriverinstruments.com.

##### Warnings

DANGER, WARNING, CAUTION and NOTICE in their ordinary ANSI Z535.6 meanings. Put each one ahead of the step it belongs to. Do not use WARNING for something that can only hurt the equipment.

##### Warranty text, use as is

“Fish River Instruments warrants this product against defects in material and workmanship for 13 months from the date of shipment. Units returned within that period and found defective will be repaired or replaced at our option. The warranty does not cover damage from misuse, lightning, incorrect wiring or opening of the sensor module. The user is responsible for judging whether the product suits the application and for interpreting the readings.”

## ECN-2291\_die\_attach.pdf

[Open the file](inputs/ECN-2291_die_attach.pdf) · PDF, 41 KB

```
Fish River Instruments, Inc.   ECN-2291   INTERNAL
Page 1
Engineering change notice ECN-2291
Raised by
Henry Valdez, Packaging
Date raised
8 December 2025
Item
640-201 MEMS sensor sub-assembly
Revision
C to D
Products
6415 (all)
Class
Form/fit/function: no change
expected
Approved
H. Valdez; J. Garrett; B. Duncan
Date approved
19 January 2026
Reason
Norvane has ended production of SX-40 silicone die-attach gel. Our last-time buy (4 cartridges) passed its shelf
life on 31 December 2025. No equivalent gel is available in our quantities.
Change
Attach the accelerometer die to the ceramic header with Corlith E-118 filled epoxy, 25 ± 5 µm bond line, cured 60
min at 150 °C. Was: SX-40 gel, 80 µm, cured 30 min at 125 °C. Work instruction WI-640-12 updated. Die, header,
lid, ASIC and firmware unchanged.
Evidence
Check
Result
Die shear, 10 parts
Min 4.1 kgf (gel: not applicable)
Temperature cycling −40 to +85 °C, 100 cycles, 8 parts
No electrical failures
Wire pull after cure
Pass
ATP-6415 on first 10 finished units
10 of 10 pass
Effectivity
Assembly lot 2606 and every lot after it. Finished 6415 units from lots 2537 and 2544 are not to be sold. They stay
in-house as engineering and demonstration units.
Other effects
Drawings: 640-201 only. Test: ATP-6415 limits unchanged. Include one rev D lot in TR-0417. Customer
documents: none issued yet. Cost: minus $3.10 a unit.
Closed 2 March 2026, B. Duncan, Quality.
```

## TR-0417\_autocollimator.csv

[Open the file](inputs/TR-0417_autocollimator.csv) · CSV table, 3 KB

| lot | soak | set\_C | leg | time | plate\_X\_arcsec | plate\_Y\_arcsec |
|---|---|---|---|---|---|---|
| 2537 | 1 | 20 | down | 2025-10-06 08:10 | 120.1 | -65.1 |
| 2537 | 2 | 10 | down | 2025-10-06 10:16 | 111.9 | -61.4 |
| 2537 | 3 | 0 | down | 2025-10-06 12:22 | 103.6 | -57.2 |
| 2537 | 4 | -10 | down | 2025-10-06 14:28 | 94.5 | -55.0 |
| 2537 | 5 | -20 | down | 2025-10-06 16:34 | 85.0 | -51.2 |
| 2537 | 6 | -30 | down | 2025-10-06 18:40 | 74.6 | -48.9 |
| 2537 | 7 | -40 | down | 2025-10-06 20:46 | 64.4 | -45.3 |
| 2537 | 8 | -30 | up | 2025-10-06 22:52 | 75.2 | -48.2 |
| 2537 | 9 | -20 | up | 2025-10-07 00:58 | 84.7 | -51.4 |
| 2537 | 10 | -10 | up | 2025-10-07 03:04 | 94.4 | -54.3 |
| 2537 | 11 | 0 | up | 2025-10-07 05:10 | 103.6 | -57.3 |
| 2537 | 12 | 10 | up | 2025-10-07 07:16 | 112.1 | -61.3 |
| 2537 | 13 | 20 | up | 2025-10-07 09:22 | 120.3 | -65.4 |
| 2537 | 14 | 30 | up | 2025-10-07 11:28 | 127.9 | -68.9 |
| 2537 | 15 | 40 | up | 2025-10-07 13:34 | 137.0 | -73.1 |
| 2537 | 16 | 50 | up | 2025-10-07 15:40 | 145.1 | -77.1 |
| 2537 | 17 | 60 | up | 2025-10-07 17:46 | 153.1 | -82.0 |
| 2537 | 18 | 70 | up | 2025-10-07 19:52 | 161.9 | -86.4 |
| 2537 | 19 | 60 | down | 2025-10-07 21:58 | 154.1 | -82.1 |
| 2537 | 20 | 50 | down | 2025-10-08 00:04 | 144.7 | -77.2 |
| 2537 | 21 | 40 | down | 2025-10-08 02:10 | 136.5 | -72.8 |
| 2537 | 22 | 30 | down | 2025-10-08 04:16 | 128.1 | -68.5 |
| 2537 | 23 | 20 | down | 2025-10-08 06:22 | 120.0 | -64.5 |
| 2544 | 1 | 20 | down | 2025-11-17 07:55 | 127.0 | -53.7 |
| 2544 | 2 | 10 | down | 2025-11-17 10:01 | 119.3 | -49.8 |
| 2544 | 3 | 0 | down | 2025-11-17 12:07 | 109.5 | -46.8 |
| 2544 | 4 | -10 | down | 2025-11-17 14:13 | 101.1 | -43.2 |
| 2544 | 5 | -20 | down | 2025-11-17 16:19 | 90.4 | -40.5 |
| 2544 | 6 | -30 | down | 2025-11-17 18:25 | 80.3 | -38.0 |
| 2544 | 7 | -40 | down | 2025-11-17 20:31 | 70.0 | -35.5 |
| 2544 | 8 | -30 | up | 2025-11-17 22:37 | 80.1 | -37.8 |
| 2544 | 9 | -20 | up | 2025-11-18 00:43 | 90.8 | -40.9 |
| 2544 | 10 | -10 | up | 2025-11-18 02:49 | 100.3 | -44.1 |
| 2544 | 11 | 0 | up | 2025-11-18 04:55 | 110.3 | -46.6 |
| 2544 | 12 | 10 | up | 2025-11-18 07:01 | 118.7 | -50.3 |
| 2544 | 13 | 20 | up | 2025-11-18 09:07 | 127.3 | -53.8 |
| 2544 | 14 | 30 | up | 2025-11-18 11:13 | 135.9 | -57.5 |
| 2544 | 15 | 40 | up | 2025-11-18 13:19 | 143.7 | -60.8 |
| 2544 | 16 | 50 | up | 2025-11-18 15:25 | 152.9 | -65.7 |
| 2544 | 17 | 60 | up | 2025-11-18 17:31 | 161.3 | -70.3 |
| 2544 | 18 | 70 | up | 2025-11-18 19:37 | 170.3 | -74.1 |
| 2544 | 19 | 60 | down | 2025-11-18 21:43 | 161.3 | -69.9 |
| 2544 | 20 | 50 | down | 2025-11-18 23:49 | 152.8 | -65.6 |
| 2544 | 21 | 40 | down | 2025-11-19 01:55 | 144.5 | -61.7 |
| 2544 | 22 | 30 | down | 2025-11-19 04:01 | 135.7 | -58.3 |
| 2544 | 23 | 20 | down | 2025-11-19 06:07 | 127.7 | -53.8 |
| 2606 | 1 | 20 | down | 2026-02-23 08:05 | 134.5 | -43.1 |
| 2606 | 2 | 10 | down | 2026-02-23 10:11 | 125.1 | -39.5 |
| 2606 | 3 | 0 | down | 2026-02-23 12:17 | 116.7 | -35.8 |
| 2606 | 4 | -10 | down | 2026-02-23 14:23 | 106.6 | -33.0 |
| 2606 | 5 | -20 | down | 2026-02-23 16:29 | 97.1 | -29.5 |
| 2606 | 6 | -30 | down | 2026-02-23 18:35 | 86.3 | -27.8 |
| 2606 | 7 | -40 | down | 2026-02-23 20:41 | 74.9 | -25.7 |
| 2606 | 8 | -30 | up | 2026-02-23 22:47 | 86.1 | -28.1 |
| 2606 | 9 | -20 | up | 2026-02-24 00:53 | 96.9 | -30.8 |
| 2606 | 10 | -10 | up | 2026-02-24 02:59 | 107.3 | -33.1 |
| 2606 | 11 | 0 | up | 2026-02-24 05:05 | 116.3 | -36.3 |
| 2606 | 12 | 10 | up | 2026-02-24 07:11 | 125.7 | -40.3 |
| 2606 | 13 | 20 | up | 2026-02-24 09:17 | 134.8 | -42.6 |

… (10 more rows in the original file)

## TR-0417\_bench\_tests.xlsx

[Open the file](inputs/TR-0417_bench_tests.xlsx) · Excel workbook, 20 KB

**Sheet: Linearity 20C**

| Linearity at +20 C |   |   |   |
|---|---|---|---|
| Dividing head DH-2 (uncertainty 0.0008 deg). Other axis held level. Zero removed at 0 deg. Powered &gt; 2 h. |   |   |   |
| serial | head angle deg | tilt\_A deg | tilt\_B deg |
| 6415-0171 | -15 | -15.0005 | -14.9985 |
| 6415-0171 | -12.5 | -12.4998 | -12.5003 |
| 6415-0171 | -10 | -10.0016 | -10.0014 |
| 6415-0171 | -7.5 | -7.5004 | -7.5013 |
| 6415-0171 | -5 | -5.0011 | -5.0009 |
| 6415-0171 | -2.5 | -2.4998 | -2.5019 |
| 6415-0171 | 0 | 0.0008 | -0.0006 |
| 6415-0171 | 2.5 | 2.5001 | 2.5002 |
| 6415-0171 | 5 | 4.9982 | 4.9993 |
| 6415-0171 | 7.5 | 7.4997 | 7.4997 |
| 6415-0171 | 10 | 9.999 | 10.0008 |
| 6415-0171 | 12.5 | 12.4997 | 12.4994 |
| 6415-0171 | 15 | 15.0017 | 14.9979 |
| 6415-0172 | -15 | -15.0015 | -14.9984 |
| 6415-0172 | -12.5 | -12.4983 | -12.4995 |
| 6415-0172 | -10 | -9.9983 | -10.0007 |
| 6415-0172 | -7.5 | -7.4975 | -7.5001 |
| 6415-0172 | -5 | -4.9981 | -5.0003 |
| 6415-0172 | -2.5 | -2.499 | -2.5006 |
| 6415-0172 | 0 | 0 | 0.0003 |
| 6415-0172 | 2.5 | 2.5011 | 2.5011 |
| 6415-0172 | 5 | 5.0016 | 5.0002 |
| 6415-0172 | 7.5 | 7.5008 | 7.5006 |
| 6415-0172 | 10 | 10.0013 | 10.0016 |
| 6415-0172 | 12.5 | 12.5015 | 12.501 |
| 6415-0172 | 15 | 15.0013 | 14.9983 |
| 6415-0173 | -15 | -15.0013 | -15.002 |
| 6415-0173 | -12.5 | -12.5014 | -12.5002 |
| 6415-0173 | -10 | -10.0014 | -10.0004 |
| 6415-0173 | -7.5 | -7.5017 | -7.5001 |
| 6415-0173 | -5 | -5.002 | -5.0007 |
| 6415-0173 | -2.5 | -2.5016 | -2.5003 |
| 6415-0173 | 0 | 0 | -0.0001 |
| 6415-0173 | 2.5 | 2.4972 | 2.5007 |
| 6415-0173 | 5 | 4.9963 | 4.9986 |
| 6415-0173 | 7.5 | 7.4959 | 7.4994 |
| 6415-0173 | 10 | 9.9969 | 9.9989 |
| 6415-0173 | 12.5 | 12.4974 | 12.4997 |
| 6415-0173 | 15 | 15.002 | 15.0015 |
| 6415-0174 | -15 | -15.0017 | -14.9988 |
| 6415-0174 | -12.5 | -12.5001 | -12.502 |
| 6415-0174 | -10 | -10.0004 | -10.0023 |
| 6415-0174 | -7.5 | -7.5001 | -7.503 |
| 6415-0174 | -5 | -5.0009 | -5.0017 |
| 6415-0174 | -2.5 | -2.501 | -2.5003 |
| 6415-0174 | 0 | 0.0001 | -0.0006 |
| 6415-0174 | 2.5 | 2.4994 | 2.5008 |
| 6415-0174 | 5 | 4.9991 | 5.0017 |
| 6415-0174 | 7.5 | 7.4991 | 7.5023 |
| 6415-0174 | 10 | 9.9992 | 10.0023 |
| 6415-0174 | 12.5 | 12.4991 | 12.5016 |
| 6415-0174 | 15 | 15.0023 | 14.9986 |
| 6415-0175 | -15 | -14.9993 | -14.9991 |
| 6415-0175 | -12.5 | -12.4997 | -12.4997 |
| 6415-0175 | -10 | -10.0005 | -9.9988 |
| 6415-0175 | -7.5 | -7.4999 | -7.4997 |
| 6415-0175 | -5 | -5.0014 | -4.9989 |

… (73 more rows in the original file)

**Sheet: Two-axis**

| Reading on the level axis while the other axis is tilted, +20 C |   |   |   |
|---|---|---|---|
| Zero removed at 0 deg. Level axis held within 0.0005 deg by autocollimator. |   |   |   |
| serial | tilt of other axis deg | tilt\_A deg (B tilted) | tilt\_B deg (A tilted) |
| 6415-0171 | -15 | -0.046 | 0.0373 |
| 6415-0171 | -10 | -0.0305 | 0.0255 |
| 6415-0171 | -5 | -0.0157 | 0.0136 |
| 6415-0171 | 0 | 0.0005 | 0.0006 |
| 6415-0171 | 5 | 0.0155 | -0.0128 |
| 6415-0171 | 10 | 0.0306 | -0.0254 |
| 6415-0171 | 15 | 0.0455 | -0.0367 |
| 6415-0172 | -15 | 0.0329 | -0.0557 |
| 6415-0172 | -10 | 0.0219 | -0.0376 |
| 6415-0172 | -5 | 0.0107 | -0.0187 |
| 6415-0172 | 0 | -0.0003 | 0.0002 |
| 6415-0172 | 5 | -0.0116 | 0.0189 |
| 6415-0172 | 10 | -0.0217 | 0.0373 |
| 6415-0172 | 15 | -0.0327 | 0.056 |
| 6415-0174 | -15 | -0.0626 | -0.0171 |
| 6415-0174 | -10 | -0.042 | -0.012 |
| 6415-0174 | -5 | -0.0211 | -0.0059 |
| 6415-0174 | 0 | 0.0001 | -0.0006 |
| 6415-0174 | 5 | 0.0211 | 0.0058 |
| 6415-0174 | 10 | 0.0417 | 0.0121 |
| 6415-0174 | 15 | 0.0628 | 0.0184 |
| 6415-0175 | -15 | -0.026 | 0.0644 |
| 6415-0175 | -10 | -0.0182 | 0.0442 |
| 6415-0175 | -5 | -0.0089 | 0.0221 |
| 6415-0175 | 0 | -0.0005 | -0.0002 |
| 6415-0175 | 5 | 0.0088 | -0.022 |
| 6415-0175 | 10 | 0.0184 | -0.044 |
| 6415-0175 | 15 | 0.0267 | -0.0652 |
| 6415-0178 | -15 | 0.0537 | -0.0434 |
| 6415-0178 | -10 | 0.0359 | -0.0284 |
| 6415-0178 | -5 | 0.0178 | -0.014 |
| 6415-0178 | 0 | -0.0003 | -0.0001 |
| 6415-0178 | 5 | -0.0179 | 0.015 |
| 6415-0178 | 10 | -0.0348 | 0.029 |
| 6415-0178 | 15 | -0.0533 | 0.0434 |
| 6415-0180 | -15 | -0.0399 | 0.0488 |
| 6415-0180 | -10 | -0.0266 | 0.034 |
| 6415-0180 | -5 | -0.0135 | 0.016 |
| 6415-0180 | 0 | 0.0008 | 0.0007 |
| 6415-0180 | 5 | 0.0137 | -0.0169 |
| 6415-0180 | 10 | 0.0258 | -0.0324 |
| 6415-0180 | 15 | 0.0403 | -0.0495 |

**Sheet: Span vs temp**

| Reading at +10 and -10 deg on the tilting stage in the small chamber |   |   |   |   |
|---|---|---|---|---|
| Stage angle by encoder outside the chamber. Zero at each temperature removed. Unit left to soak 2 h at each temperature, powered. |   |   |   |   |
| serial | axis | set C | reading at +10 deg | reading at -10 deg |
| 6415-0173 | A | -30 | 9.9852 | -9.9852 |
| 6415-0173 | B | -30 | 9.9854 | -9.9854 |
| 6415-0173 | A | -20 | 9.9888 | -9.9888 |
| 6415-0173 | B | -20 | 9.9903 | -9.9903 |
| 6415-0173 | A | 0 | 9.9953 | -9.9953 |
| 6415-0173 | B | 0 | 9.9949 | -9.9949 |
| 6415-0173 | A | 20 | 10 | -10 |
| 6415-0173 | B | 20 | 10 | -10 |
| 6415-0173 | A | 50 | 10.0083 | -10.0083 |
| 6415-0173 | B | 50 | 10.0077 | -10.0077 |
| 6415-0176 | A | -30 | 9.9833 | -9.9833 |
| 6415-0176 | B | -30 | 9.9847 | -9.9847 |
| 6415-0176 | A | -20 | 9.9882 | -9.9882 |
| 6415-0176 | B | -20 | 9.9895 | -9.9895 |
| 6415-0176 | A | 0 | 9.9938 | -9.9938 |
| 6415-0176 | B | 0 | 9.9948 | -9.9948 |
| 6415-0176 | A | 20 | 10 | -10 |
| 6415-0176 | B | 20 | 10 | -10 |
| 6415-0176 | A | 50 | 10.009 | -10.009 |
| 6415-0176 | B | 50 | 10.0081 | -10.0081 |
| 6415-0177 | A | -30 | 9.9863 | -9.9863 |
| 6415-0177 | B | -30 | 9.9877 | -9.9877 |
| 6415-0177 | A | -20 | 9.9909 | -9.9909 |
| 6415-0177 | B | -20 | 9.9914 | -9.9914 |
| 6415-0177 | A | 0 | 9.9952 | -9.9952 |
| 6415-0177 | B | 0 | 9.996 | -9.996 |
| 6415-0177 | A | 20 | 10 | -10 |
| 6415-0177 | B | 20 | 10 | -10 |
| 6415-0177 | A | 50 | 10.0069 | -10.0069 |
| 6415-0177 | B | 50 | 10.0064 | -10.0064 |
| 6415-0179 | A | -30 | 9.9838 | -9.9838 |
| 6415-0179 | B | -30 | 9.9848 | -9.9848 |
| 6415-0179 | A | -20 | 9.9891 | -9.9891 |
| 6415-0179 | B | -20 | 9.99 | -9.99 |
| 6415-0179 | A | 0 | 9.9948 | -9.9948 |
| 6415-0179 | B | 0 | 9.9952 | -9.9952 |
| 6415-0179 | A | 20 | 10 | -10 |
| 6415-0179 | B | 20 | 10 | -10 |
| 6415-0179 | A | 50 | 10.0082 | -10.0082 |
| 6415-0179 | B | 50 | 10.0072 | -10.0072 |

**Sheet: Power-up**

| A axis after switch-on, unit off &gt; 8 h beforehand |   |   |   |
|---|---|---|---|
| Reading minus the mean reading between 2 h and 3 h. Each entry is the mean of 10 switch-ons, so noise is averaged down. |   |   |   |
| serial | set C | seconds after power on | difference deg |
| 6415-0172 | -20 | 1 | -0.0086 |
| 6415-0172 | -20 | 2 | -0.0082 |
| 6415-0172 | -20 | 5 | -0.0074 |
| 6415-0172 | -20 | 10 | -0.0072 |
| 6415-0172 | -20 | 20 | -0.007 |
| 6415-0172 | -20 | 30 | -0.0067 |
| 6415-0172 | -20 | 60 | -0.0059 |
| 6415-0172 | -20 | 120 | -0.0046 |
| 6415-0172 | -20 | 180 | -0.0035 |
| 6415-0172 | -20 | 300 | -0.0022 |
| 6415-0172 | -20 | 450 | -0.0013 |
| 6415-0172 | -20 | 600 | -0.0006 |
| 6415-0172 | -20 | 900 | -0.0002 |
| 6415-0172 | -20 | 1200 | -0.0001 |
| 6415-0172 | -20 | 1800 | -0 |
| 6415-0172 | -20 | 2700 | 0.0002 |
| 6415-0172 | -20 | 3600 | 0.0002 |
| 6415-0172 | 20 | 1 | -0.0068 |
| 6415-0172 | 20 | 2 | -0.0063 |
| 6415-0172 | 20 | 5 | -0.0059 |
| 6415-0172 | 20 | 10 | -0.0056 |
| 6415-0172 | 20 | 20 | -0.0053 |
| 6415-0172 | 20 | 30 | -0.0052 |
| 6415-0172 | 20 | 60 | -0.0046 |
| 6415-0172 | 20 | 120 | -0.0035 |
| 6415-0172 | 20 | 180 | -0.0028 |
| 6415-0172 | 20 | 300 | -0.0018 |
| 6415-0172 | 20 | 450 | -0.0009 |
| 6415-0172 | 20 | 600 | -0.0004 |
| 6415-0172 | 20 | 900 | 0.0001 |
| 6415-0172 | 20 | 1200 | -0.0001 |
| 6415-0172 | 20 | 1800 | -0.0001 |
| 6415-0172 | 20 | 2700 | -0.0001 |
| 6415-0172 | 20 | 3600 | -0.0002 |
| 6415-0172 | 50 | 1 | -0.0056 |
| 6415-0172 | 50 | 2 | -0.0049 |
| 6415-0172 | 50 | 5 | -0.0046 |
| 6415-0172 | 50 | 10 | -0.0042 |
| 6415-0172 | 50 | 20 | -0.004 |
| 6415-0172 | 50 | 30 | -0.0039 |
| 6415-0172 | 50 | 60 | -0.0033 |
| 6415-0172 | 50 | 120 | -0.0026 |
| 6415-0172 | 50 | 180 | -0.0021 |
| 6415-0172 | 50 | 300 | -0.0013 |
| 6415-0172 | 50 | 450 | -0.0007 |
| 6415-0172 | 50 | 600 | -0.0003 |
| 6415-0172 | 50 | 900 | -0.0001 |
| 6415-0172 | 50 | 1200 | -0.0001 |
| 6415-0172 | 50 | 1800 | -0 |
| 6415-0172 | 50 | 2700 | 0 |
| 6415-0172 | 50 | 3600 | 0.0001 |
| 6415-0174 | -20 | 1 | -0.008 |
| 6415-0174 | -20 | 2 | -0.0075 |
| 6415-0174 | -20 | 5 | -0.007 |
| 6415-0174 | -20 | 10 | -0.0071 |
| 6415-0174 | -20 | 20 | -0.0066 |
| 6415-0174 | -20 | 30 | -0.0062 |

… (147 more rows in the original file)

**Sheet: Power-cycle repeat**

| A axis, +20 C, power on for 30 s once an hour, reading taken at 30 s, averaging window 10 s |   |   |
|---|---|---|
| Difference from the settled reading with power left on. |   |   |
| serial | cycle | difference deg |
| 6415-0172 | 1 | -0.0049 |
| 6415-0172 | 2 | -0.005 |
| 6415-0172 | 3 | -0.0054 |
| 6415-0172 | 4 | -0.0048 |
| 6415-0172 | 5 | -0.0055 |
| 6415-0172 | 6 | -0.0051 |
| 6415-0172 | 7 | -0.0052 |
| 6415-0172 | 8 | -0.0047 |
| 6415-0172 | 9 | -0.0046 |
| 6415-0172 | 10 | -0.0053 |
| 6415-0172 | 11 | -0.0051 |
| 6415-0172 | 12 | -0.0056 |
| 6415-0174 | 1 | -0.0049 |
| 6415-0174 | 2 | -0.0047 |
| 6415-0174 | 3 | -0.0053 |
| 6415-0174 | 4 | -0.0048 |
| 6415-0174 | 5 | -0.0044 |
| 6415-0174 | 6 | -0.0046 |
| 6415-0174 | 7 | -0.0047 |
| 6415-0174 | 8 | -0.0044 |
| 6415-0174 | 9 | -0.0048 |
| 6415-0174 | 10 | -0.0049 |
| 6415-0174 | 11 | -0.0049 |
| 6415-0174 | 12 | -0.0045 |
| 6415-0176 | 1 | -0.006 |
| 6415-0176 | 2 | -0.0061 |
| 6415-0176 | 3 | -0.006 |
| 6415-0176 | 4 | -0.0059 |
| 6415-0176 | 5 | -0.0061 |
| 6415-0176 | 6 | -0.006 |
| 6415-0176 | 7 | -0.0062 |
| 6415-0176 | 8 | -0.006 |
| 6415-0176 | 9 | -0.0057 |
| 6415-0176 | 10 | -0.0062 |
| 6415-0176 | 11 | -0.0057 |
| 6415-0176 | 12 | -0.0058 |
| 6415-0180 | 1 | -0.0052 |
| 6415-0180 | 2 | -0.0056 |
| 6415-0180 | 3 | -0.0054 |
| 6415-0180 | 4 | -0.0055 |
| 6415-0180 | 5 | -0.0055 |
| 6415-0180 | 6 | -0.005 |
| 6415-0180 | 7 | -0.0056 |
| 6415-0180 | 8 | -0.0052 |
| 6415-0180 | 9 | -0.0053 |
| 6415-0180 | 10 | -0.0055 |
| 6415-0180 | 11 | -0.0049 |
| 6415-0180 | 12 | -0.0055 |

**Sheet: Long-term**

| A axis, units bolted to the granite pier, powered throughout, read Mondays, 10 s window |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Change from first reading, deg. Pier checked against the bedrock mark 2025-10 and 2026-03: no movement above 0.0003 deg. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| date | pier C | 6415-0101 | 6415-0102 | 6415-0103 | 6415-0105 | 6415-0106 | 6415-0107 | 6415-0108 | 6415-0110 | 6415-0171 | 6415-0173 | 6415-0177 | 6415-0178 |
| 2025-10-13 | 19.8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |
| 2025-10-20 | 20 | -0.0008 | -0.0006 | 0.0003 | 0.0005 | -0.0001 | 0.0006 | -0.0007 | -0.0004 |   |   |   |   |
| 2025-10-27 | 19.5 | -0.0008 | -0.0009 | 0.0009 | 0.0007 | -0.0004 | 0.0011 | -0.0009 | -0.0008 |   |   |   |   |
| 2025-11-03 | 19.7 | -0.0014 | -0.0009 | 0.0011 | 0.0008 | -0.0008 | 0.0011 | -0.0013 | -0.001 |   |   |   |   |
| 2025-11-10 | 18.7 | -0.0015 | -0.0011 | 0.0017 | 0.0012 | -0.0009 | 0.0016 | -0.0012 | -0.0012 |   |   |   |   |
| 2025-11-17 | 18.6 | -0.0017 | -0.0012 | 0.0022 | 0.0014 | -0.0008 | 0.0018 | -0.0016 | -0.0014 |   |   |   |   |
| 2025-11-24 | 18.9 | -0.0016 | -0.0013 | 0.0021 | 0.0015 | -0.0011 | 0.002 | -0.0018 | -0.0014 |   |   |   |   |
| 2025-12-01 | 17.7 | -0.0018 | -0.0012 | 0.0024 | 0.0017 | -0.001 | 0.0025 | -0.0018 | -0.0015 |   |   |   |   |
| 2025-12-08 | 18.7 | -0.0023 | -0.0016 | 0.0024 | 0.0016 | -0.0014 | 0.0022 | -0.0021 | -0.0018 |   |   |   |   |
| 2025-12-15 | 18.6 | -0.0026 | -0.0018 | 0.0026 | 0.0017 | -0.0013 | 0.0025 | -0.002 | -0.0019 |   |   |   |   |
| 2025-12-22 | 18.1 | -0.0024 | -0.0018 | 0.0028 | 0.0019 | -0.0015 | 0.0026 | -0.0022 | -0.002 |   |   |   |   |
| 2025-12-29 | 18.8 | -0.0025 | -0.0018 | 0.0028 | 0.0019 | -0.0016 | 0.0027 | -0.0024 | -0.0021 |   |   |   |   |
| 2026-01-05 | 18.2 | -0.0029 | -0.0019 | 0.003 | 0.0021 | -0.0016 | 0.0029 | -0.0022 | -0.0023 |   |   |   |   |
| 2026-01-12 | 18.3 | -0.0029 | -0.002 | 0.0032 | 0.0022 | -0.0017 | 0.0029 | -0.0025 | -0.0024 |   |   |   |   |
| 2026-01-19 | 17.8 | -0.0027 | -0.0019 | 0.0033 | 0.0022 | -0.0016 | 0.0031 | -0.0025 | -0.0021 |   |   |   |   |
| 2026-01-26 | 18.5 | -0.0033 | -0.0024 | 0.0033 | 0.0022 | -0.0019 | 0.0031 | -0.0029 | -0.0024 |   |   |   |   |
| 2026-02-02 | 17.9 | -0.003 | -0.0021 | 0.0032 | 0.0025 | -0.0018 | 0.0033 | -0.0028 | -0.0026 |   |   |   |   |
| 2026-02-09 | 18.2 | -0.0031 | -0.0023 | 0.0035 | 0.0022 | -0.002 | 0.0033 | -0.0028 | -0.0025 |   |   |   |   |
| 2026-02-16 | 18.2 | -0.0034 | -0.0023 | 0.0035 | 0.0024 | -0.0022 | 0.0035 | -0.003 | -0.0026 |   |   |   |   |
| 2026-02-23 | 18.5 | -0.0033 | -0.0023 | 0.0037 | 0.0025 | -0.002 | 0.0033 | -0.0029 | -0.0027 |   |   |   |   |
| 2026-03-02 | 18.5 | -0.0034 | -0.0027 | 0.0038 | 0.0024 | -0.0021 | 0.0034 | -0.0031 | -0.0027 | 0 | 0 | 0 | 0 |
| 2026-03-09 | 18.5 | -0.0035 | -0.0025 | 0.0037 | 0.0024 | -0.0022 | 0.0036 | -0.0032 | -0.0029 | -0.0012 | -0.0012 | -0.001 | 0.0012 |
| 2026-03-16 | 18.7 | -0.0037 | -0.0026 | 0.0038 | 0.0024 | -0.0025 | 0.0035 | -0.0033 | -0.0029 | -0.0019 | -0.0022 | -0.002 | 0.002 |
| 2026-03-23 | 19.1 | -0.0038 | -0.0028 | 0.0037 | 0.0024 | -0.0024 | 0.0037 | -0.0034 | -0.0031 | -0.003 | -0.0031 | -0.0027 | 0.0026 |
| 2026-03-30 | 19.5 | -0.0038 | -0.0028 | 0.0039 | 0.0025 | -0.0027 | 0.0035 | -0.0036 | -0.0032 | -0.0037 | -0.0036 | -0.0032 | 0.0029 |
| 2026-04-06 | 20 | -0.0041 | -0.0031 | 0.0037 | 0.0023 | -0.0025 | 0.0034 | -0.0037 | -0.0032 | -0.0041 | -0.0042 | -0.0039 | 0.0034 |

## TR-0417\_chamber\_log.csv

[Open the file](inputs/TR-0417_chamber_log.csv) · CSV table, 151 KB

| lot | soak | time | set\_C | chamber\_C | leg | slot | serial | rdg | tilt\_A\_deg | tilt\_B\_deg | internal\_C | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2537 | 1 | 2025-10-06 08:11 | 20 | 20.1 | down | 1 | 6415-0101 | 1 | 0.03024 | 0.04449 | 21.22 |   |
| 2537 | 1 | 2025-10-06 08:11 | 20 | 20.1 | down | 2 | 6415-0102 | 1 | -0.08912 | -0.0558 | 21.15 |   |
| 2537 | 1 | 2025-10-06 08:11 | 20 | 20.1 | down | 3 | 6415-0103 | 1 | -0.06925 | 0.08563 | 21.19 |   |
| 2537 | 1 | 2025-10-06 08:11 | 20 | 20.1 | down | 4 | 6415-0104 | 1 | -0.02775 | 0.0354 | 21.15 |   |
| 2537 | 1 | 2025-10-06 08:11 | 20 | 20.1 | down | 5 | 6415-0105 | 1 | 0.02176 | 0.05988 | 21.08 |   |
| 2537 | 1 | 2025-10-06 08:11 | 20 | 20.1 | down | 6 | 6415-0106 | 1 | -0.05579 | -0.01064 | 21.16 |   |
| 2537 | 1 | 2025-10-06 08:11 | 20 | 20.1 | down | 7 | 6415-0107 | 1 | -0.0514 | 0.02052 | 21.3 |   |
| 2537 | 1 | 2025-10-06 08:11 | 20 | 20.1 | down | 8 | 6415-0108 | 1 | 0.03024 | 0.01755 | 21.13 |   |
| 2537 | 1 | 2025-10-06 08:11 | 20 | 20.1 | down | 9 | 6415-0109 | 1 | -0.02792 | -0.08043 | 21.21 |   |
| 2537 | 1 | 2025-10-06 08:11 | 20 | 20.1 | down | 10 | 6415-0110 | 1 | 0.07167 | 0.03323 | 21.22 |   |
| 2537 | 1 | 2025-10-06 08:16 | 20 | 20.1 | down | 1 | 6415-0101 | 2 | 0.03027 | 0.04479 | 21.19 |   |
| 2537 | 1 | 2025-10-06 08:16 | 20 | 20.1 | down | 2 | 6415-0102 | 2 | -0.08911 | -0.05588 | 21.17 |   |
| 2537 | 1 | 2025-10-06 08:16 | 20 | 20.1 | down | 3 | 6415-0103 | 2 | -0.06909 | 0.08546 | 21.26 |   |
| 2537 | 1 | 2025-10-06 08:16 | 20 | 20.1 | down | 4 | 6415-0104 | 2 | -0.02784 | 0.03556 | 21.11 |   |
| 2537 | 1 | 2025-10-06 08:16 | 20 | 20.1 | down | 5 | 6415-0105 | 2 | 0.02163 | 0.05965 | 21.35 |   |
| 2537 | 1 | 2025-10-06 08:16 | 20 | 20.1 | down | 6 | 6415-0106 | 2 | -0.05586 | -0.01084 | 21.14 |   |
| 2537 | 1 | 2025-10-06 08:16 | 20 | 20.1 | down | 7 | 6415-0107 | 2 | -0.051 | 0.02058 | 21.21 |   |
| 2537 | 1 | 2025-10-06 08:16 | 20 | 20.1 | down | 8 | 6415-0108 | 2 | 0.03031 | 0.01787 | 21.22 |   |
| 2537 | 1 | 2025-10-06 08:16 | 20 | 20.1 | down | 9 | 6415-0109 | 2 | -0.02821 | -0.0803 | 21.12 |   |
| 2537 | 1 | 2025-10-06 08:16 | 20 | 20.1 | down | 10 | 6415-0110 | 2 | 0.07147 | 0.03371 | 21.23 |   |
| 2537 | 1 | 2025-10-06 08:21 | 20 | 20.1 | down | 1 | 6415-0101 | 3 | 0.03022 | 0.04469 | 21.06 |   |
| 2537 | 1 | 2025-10-06 08:21 | 20 | 20.1 | down | 2 | 6415-0102 | 3 | -0.08932 | -0.05584 | 21.15 |   |
| 2537 | 1 | 2025-10-06 08:21 | 20 | 20.1 | down | 3 | 6415-0103 | 3 | -0.06937 | 0.08553 | 21.23 |   |
| 2537 | 1 | 2025-10-06 08:21 | 20 | 20.1 | down | 4 | 6415-0104 | 3 | -0.02779 | 0.03543 | 21.23 |   |
| 2537 | 1 | 2025-10-06 08:21 | 20 | 20.1 | down | 5 | 6415-0105 | 3 | 0.02131 | 0.06014 | 21.16 |   |
| 2537 | 1 | 2025-10-06 08:21 | 20 | 20.1 | down | 6 | 6415-0106 | 3 | -0.05571 | -0.01087 | 21.19 |   |
| 2537 | 1 | 2025-10-06 08:21 | 20 | 20.1 | down | 7 | 6415-0107 | 3 | -0.05118 | 0.02037 | 21.14 |   |
| 2537 | 1 | 2025-10-06 08:21 | 20 | 20.1 | down | 8 | 6415-0108 | 3 | 0.03025 | 0.01791 | 21.23 |   |
| 2537 | 1 | 2025-10-06 08:21 | 20 | 20.1 | down | 9 | 6415-0109 | 3 | -0.02803 | -0.08057 | 21.21 |   |
| 2537 | 1 | 2025-10-06 08:21 | 20 | 20.1 | down | 10 | 6415-0110 | 3 | 0.0718 | 0.03365 | 21.18 |   |
| 2537 | 2 | 2025-10-06 10:17 | 10 | 9.9 | down | 1 | 6415-0101 | 1 | 0.02929 | 0.04386 | 11.15 |   |
| 2537 | 2 | 2025-10-06 10:17 | 10 | 9.9 | down | 2 | 6415-0102 | 1 | -0.08992 | -0.05644 | 11.14 |   |
| 2537 | 2 | 2025-10-06 10:17 | 10 | 9.9 | down | 3 | 6415-0103 | 1 | -0.06983 | 0.08495 | 11.11 |   |
| 2537 | 2 | 2025-10-06 10:17 | 10 | 9.9 | down | 4 | 6415-0104 | 1 | -0.02864 | 0.0343 | 11.03 |   |
| 2537 | 2 | 2025-10-06 10:17 | 10 | 9.9 | down | 5 | 6415-0105 | 1 | 0.02082 | 0.05908 | 10.86 |   |
| 2537 | 2 | 2025-10-06 10:17 | 10 | 9.9 | down | 6 | 6415-0106 | 1 | -0.05194 | -0.01384 | 10.98 |   |
| 2537 | 2 | 2025-10-06 10:17 | 10 | 9.9 | down | 7 | 6415-0107 | 1 | -0.0476 | 0.01745 | 10.95 |   |
| 2537 | 2 | 2025-10-06 10:17 | 10 | 9.9 | down | 8 | 6415-0108 | 1 | 0.03406 | 0.01511 | 11.04 |   |
| 2537 | 2 | 2025-10-06 10:17 | 10 | 9.9 | down | 9 | 6415-0109 | 1 | -0.0243 | -0.08295 | 10.89 |   |
| 2537 | 2 | 2025-10-06 10:17 | 10 | 9.9 | down | 10 | 6415-0110 | 1 | 0.07491 | 0.03104 | 10.92 |   |
| 2537 | 2 | 2025-10-06 10:22 | 10 | 9.9 | down | 1 | 6415-0101 | 2 | 0.02933 | 0.04391 | 11.03 |   |
| 2537 | 2 | 2025-10-06 10:22 | 10 | 9.9 | down | 2 | 6415-0102 | 2 | -0.08977 | -0.05646 | 11.01 |   |
| 2537 | 2 | 2025-10-06 10:22 | 10 | 9.9 | down | 3 | 6415-0103 | 2 | -0.06982 | 0.08494 | 11.03 |   |
| 2537 | 2 | 2025-10-06 10:22 | 10 | 9.9 | down | 4 | 6415-0104 | 2 | -0.02861 | 0.03434 | 11.04 |   |
| 2537 | 2 | 2025-10-06 10:22 | 10 | 9.9 | down | 5 | 6415-0105 | 2 | 0.02103 | 0.0592 | 11.03 |   |
| 2537 | 2 | 2025-10-06 10:22 | 10 | 9.9 | down | 6 | 6415-0106 | 2 | -0.05245 | -0.01372 | 10.82 |   |
| 2537 | 2 | 2025-10-06 10:22 | 10 | 9.9 | down | 7 | 6415-0107 | 2 | -0.04763 | 0.01751 | 11.11 |   |
| 2537 | 2 | 2025-10-06 10:22 | 10 | 9.9 | down | 8 | 6415-0108 | 2 | 0.03414 | 0.01502 | 10.98 |   |
| 2537 | 2 | 2025-10-06 10:22 | 10 | 9.9 | down | 9 | 6415-0109 | 2 | -0.02428 | -0.08308 | 11.07 |   |
| 2537 | 2 | 2025-10-06 10:22 | 10 | 9.9 | down | 10 | 6415-0110 | 2 | 0.07516 | 0.031 | 10.83 |   |
| 2537 | 2 | 2025-10-06 10:27 | 10 | 9.9 | down | 1 | 6415-0101 | 3 | 0.02943 | 0.04389 | 10.95 |   |
| 2537 | 2 | 2025-10-06 10:27 | 10 | 9.9 | down | 2 | 6415-0102 | 3 | -0.09 | -0.05612 | 10.92 |   |
| 2537 | 2 | 2025-10-06 10:27 | 10 | 9.9 | down | 3 | 6415-0103 | 3 | -0.06993 | 0.08506 | 10.86 |   |
| 2537 | 2 | 2025-10-06 10:27 | 10 | 9.9 | down | 4 | 6415-0104 | 3 | -0.02857 | 0.03418 | 10.91 |   |
| 2537 | 2 | 2025-10-06 10:27 | 10 | 9.9 | down | 5 | 6415-0105 | 3 | 0.02081 | 0.05922 | 10.95 |   |
| 2537 | 2 | 2025-10-06 10:27 | 10 | 9.9 | down | 6 | 6415-0106 | 3 | -0.0521 | -0.01375 | 10.86 |   |
| 2537 | 2 | 2025-10-06 10:27 | 10 | 9.9 | down | 7 | 6415-0107 | 3 | -0.0475 | 0.01751 | 11.02 |   |
| 2537 | 2 | 2025-10-06 10:27 | 10 | 9.9 | down | 8 | 6415-0108 | 3 | 0.03382 | 0.01474 | 10.93 |   |
| 2537 | 2 | 2025-10-06 10:27 | 10 | 9.9 | down | 9 | 6415-0109 | 3 | -0.02417 | -0.08318 | 11.19 |   |

… (2,011 more rows in the original file)

## TR-0417\_characterization\_report.pdf

[Open the file](inputs/TR-0417_characterization_report.pdf) · PDF, 66 KB

```
--- page 1 of 3 ---
Fish River Instruments, Inc.   TR-0417 issue 2   INTERNAL
Page 1
TR-0417 Model 6415 biaxial tiltmeter: characterization
Prepared by Sven Greene, Test Engineering. Issue 2, 2 April 2026. Internal.
1 Scope
Measurements on pilot-built 6415 tiltmeters between September 2025 and March 2026. This issue adds lot 2606
and the bench tests run on it. It reports what was measured. It does not set published limits; reduction to customer
figures has not been done.
2 Units
Lot
Serials
Qty
Sensor sub-assembly
Assembled
Chamber run
2537
6415-0101 to -0110
10
640-201 rev C
Sept 2025
6 to 8 Oct 2025
2544
6415-0131 to -0140
10
640-201 rev C
Oct/Nov 2025
17 to 19 Nov 2025
2606
6415-0171 to -0180
10
640-201 rev D
Feb 2026
23 to 25 Feb 2026
All units were calibrated and passed ATP-6415 before test. Firmware 2.1 in every unit. Range is ±15° on both
axes. The serial number is on the lid label and in registers.
3 Temperature
One lot at a time on the aluminum plate in chamber 2, plate nominally level. Soaks in order: +20, down to −40, up
to +70, back to +20, in 10 °C steps, about two hours each with the last ten minutes logged (three readings, 5 min
apart). Averaging window 60 s. Units stayed powered for the whole run and for at least two hours before the first
soak. File: TR-0417_chamber_log.csv.
Slots 1 to 5 sit with A+ along plate +X and B+ along plate +Y. Slots 6 to 10 are turned 180° so that both rows of
cables leave through the middle.
slot 1
A+
slot 2
A+
slot 3
A+
slot 4
A+
slot 5
A+
slot 6
A+
slot 7
A+
slot 8
A+
slot 9
A+
slot 10
A+
mirrors X, Y
plate +X
plate +Y
chamber door side
Figure 1. Plate seen from above. B+ is 90° counter-clockwise from A+ on every unit.
Two autocollimators looked through the side port at mirrors on the plate, one for each plate axis. Plate attitude at
each soak is in TR-0417_autocollimator.csv, in arc-seconds. Positive plate X means the +X edge is up; positive
plate Y means the +Y edge is up. A unit reads positive when its + end is up. Uncertainty of the plate readings is 1
arc-second.

--- page 2 of 3 ---
Fish River Instruments, Inc.   TR-0417 issue 2   INTERNAL
Page 2
Table 2. Change from the first +20 °C soak, degrees, all 30 units, as logged
Set °C
A mean
A s.d.
A min
A max
B mean
B s.d.
B min
B max
-40
-0.0202
0.0180
-0.0503
+0.0033
+0.0181
0.0083
+0.0051
+0.0364
-30
-0.0074
0.0133
-0.0262
+0.0083
+0.0067
0.0051
-0.0009
+0.0163
-20
+0.0001
0.0101
-0.0112
+0.0114
+0.0000
0.0038
-0.0044
+0.0048
-10
+0.0035
0.0074
-0.0052
+0.0134
-0.0030
0.0031
-0.0082
+0.0017
0
+0.0038
0.0049
-0.0026
+0.0114
-0.0034
0.0024
-0.0080
+0.0004
10
+0.0023
0.0025
-0.0009
+0.0065
-0.0020
0.0013
-0.0047
+0.0002
20
+0.0000
0.0003
-0.0008
+0.0006
-0.0000
0.0003
-0.0006
+0.0007
30
-0.0019
0.0025
-0.0057
+0.0016
+0.0017
0.0012
-0.0004
+0.0043
40
-0.0023
0.0048
-0.0088
+0.0037
+0.0020
0.0022
-0.0014
+0.0058
50
+0.0000
0.0072
-0.0081
+0.0083
+0.0000
0.0032
-0.0042
+0.0046
60
+0.0064
0.0098
-0.0068
+0.0209
-0.0054
0.0047
-0.0127
+0.0025
70
+0.0177
0.0140
-0.0024
+0.0415
-0.0153
0.0076
-0.0296
-0.0029
Unit 0137 stopped answering at +60 and +70 °C. A connector in the chamber harness was loose. It was reseated
and the unit has behaved since.
4 Bench tests
All in TR-0417_bench_tests.xlsx, one sheet for each test. Serial numbers are on the sheets.
Sheet
What was done
Linearity 20C
Ten units, each axis in turn through ±15° on the dividing head, other axis level.
Two-axis
Six units. One axis held level, the other tilted.
Span vs temp
Four units at ±10° on the tilting stage at five temperatures.
Power-up
Four units from cold switch-on at three temperatures.
Power-cycle repeat
Same four units, switched on for 30 s every hour, twelve times.
Long-term
Eight units on the pier since 13 October 2025. Four more joined them on 2 March 2026, after their
other tests were finished. Test continues.
5 Noise
Three units (0172, 0175, 0179) on the granite pier in the basement lab, A axis, eight hours overnight, one reading
a second with the averaging window set to 1 s. File: TR-0417_noise_log.csv. B axis spot-checked on 0175 and no
different.
6 Supply
Current is constant with supply voltage (linear regulator). 18 mA typical at +20 °C; highest seen 21.4 mA at −40 °C
while transmitting, so use 22 mA for sizing. Readings unaffected from 9.0 to 28.0 V measured at the unit’s own
terminals. Below 9.0 V readings shift without warning; below about 7.6 V the unit resets.
7 Environment
Test
Result
Immersion, 1 m of water, 30 min, glands fitted (3 units)
No water found inside
Dust chamber, 8 h, under vacuum (2 units)
No dust found inside
Storage −40 and +85 °C, 72 h each, unpowered (4 units)
Zero change below 0.002° after return to +20 °C
Drop, 1 m to concrete, one on each face, unpowered (2 units)
Working. Zero moved 0.004° and 0.011°

--- page 3 of 3 ---
Fish River Instruments, Inc.   TR-0417 issue 2   INTERNAL
Page 3
Test
Result
Reverse polarity 28 V, 5 min (2 units)
No damage
Surge, 1 kV line to ground on supply and data, 1.2/50 µs (2 units)
No damage
Radiated and conducted emissions
Pre-scan on our own bench only. Formal EMC
test is booked at an outside lab for the week of
18 May 2026
8 Notes
Zero in this report always means change from the first reading of the test unless the text says otherwise.
As-shipped zero offset is set within ±0.1° by ATP-6415. Weight of a unit with both glands is 0.68 kg.
```

## TR-0417\_noise\_log.csv

[Open the file](inputs/TR-0417_noise_log.csv) · CSV table, 1.0 MB

| # TR-0417 sec 5  granite pier | basement lab  start 2026-03-14 22:00  avg window 1 s | 1 reading/s | powered since 2026-03-13 |   |
|---|---|---|---|---|
| elapsed\_s | 6415-0172\_A\_deg | 6415-0175\_A\_deg | 6415-0179\_A\_deg | pier\_C |
| 0 | -0.00383 | -0.00714 | -0.03955 | 20.89 |
| 1 | -0.00339 | -0.00713 | -0.03961 | 20.89 |
| 2 | -0.00365 | -0.00755 | -0.03901 | 20.92 |
| 3 | -0.00366 | -0.00623 | -0.03879 | 20.92 |
| 4 | -0.00322 | -0.00714 | -0.03915 | 20.9 |
| 5 | -0.00289 | -0.00786 | -0.038 | 20.9 |
| 6 | -0.00292 | -0.00762 | -0.03888 | 20.9 |
| 7 | -0.00364 | -0.00676 | -0.03916 | 20.9 |
| 8 | -0.00341 | -0.0072 | -0.03881 | 20.91 |
| 9 | -0.00362 | -0.00665 | -0.03868 | 20.92 |
| 10 | -0.00333 | -0.00777 | -0.0378 | 20.91 |
| 11 | -0.00345 | -0.00762 | -0.03874 | 20.91 |
| 12 | -0.00285 | -0.00737 | -0.03902 | 20.89 |
| 13 | -0.0028 | -0.00737 | -0.03864 | 20.9 |
| 14 | -0.00355 | -0.00712 | -0.03866 | 20.89 |
| 15 | -0.00325 | -0.00699 | -0.03916 | 20.89 |
| 16 | -0.00273 | -0.00732 | -0.03938 | 20.9 |
| 17 | -0.00324 | -0.00694 | -0.03936 | 20.92 |
| 18 | -0.00325 | -0.00753 | -0.03922 | 20.88 |
| 19 | -0.00298 | -0.0074 | -0.03906 | 20.89 |
| 20 | -0.00398 | -0.00757 | -0.03864 | 20.91 |
| 21 | -0.0038 | -0.00756 | -0.03906 | 20.91 |
| 22 | -0.00353 | -0.00692 | -0.03889 | 20.89 |
| 23 | -0.00374 | -0.00688 | -0.03833 | 20.9 |
| 24 | -0.00368 | -0.00671 | -0.03948 | 20.91 |
| 25 | -0.00318 | -0.00771 | -0.03911 | 20.9 |
| 26 | -0.00328 | -0.00692 | -0.03891 | 20.9 |
| 27 | -0.00288 | -0.00714 | -0.03894 | 20.91 |
| 28 | -0.00284 | -0.00745 | -0.03907 | 20.89 |
| 29 | -0.00422 | -0.00717 | -0.03863 | 20.91 |
| 30 | -0.00418 | -0.007 | -0.03908 | 20.9 |
| 31 | -0.00334 | -0.00773 | -0.03884 | 20.89 |
| 32 | -0.00392 | -0.00718 | -0.03887 | 20.89 |
| 33 | -0.00256 | -0.00774 | -0.03875 | 20.89 |
| 34 | -0.00288 | -0.00738 | -0.03861 | 20.89 |
| 35 | -0.00333 | -0.00719 | -0.03877 | 20.9 |
| 36 | -0.00332 | -0.0072 | -0.03907 | 20.91 |
| 37 | -0.00333 | -0.00837 | -0.03849 | 20.91 |
| 38 | -0.00328 | -0.00691 | -0.03902 | 20.89 |
| 39 | -0.0025 | -0.00787 | -0.03905 | 20.91 |
| 40 | -0.00336 | -0.00784 | -0.03856 | 20.88 |
| 41 | -0.00399 | -0.00725 | -0.03906 | 20.89 |
| 42 | -0.00397 | -0.0073 | -0.03986 | 20.9 |
| 43 | -0.0022 | -0.00768 | -0.03848 | 20.89 |
| 44 | -0.00395 | -0.00747 | -0.03944 | 20.9 |
| 45 | -0.00343 | -0.00745 | -0.03814 | 20.89 |
| 46 | -0.00359 | -0.00749 | -0.03902 | 20.9 |
| 47 | -0.00336 | -0.00722 | -0.03938 | 20.89 |
| 48 | -0.00353 | -0.00676 | -0.03896 | 20.9 |
| 49 | -0.00352 | -0.00735 | -0.03925 | 20.92 |
| 50 | -0.00364 | -0.00741 | -0.03872 | 20.91 |
| 51 | -0.00349 | -0.00685 | -0.03832 | 20.9 |
| 52 | -0.00351 | -0.00741 | -0.03894 | 20.9 |
| 53 | -0.00423 | -0.00774 | -0.03927 | 20.92 |
| 54 | -0.004 | -0.00771 | -0.03835 | 20.9 |
| 55 | -0.00438 | -0.0081 | -0.03929 | 20.9 |
| 56 | -0.00375 | -0.00766 | -0.03949 | 20.88 |
| 57 | -0.00385 | -0.0073 | -0.03907 | 20.89 |

… (28,742 more rows in the original file)
