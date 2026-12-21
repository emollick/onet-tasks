# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ATP-0087\_R8\_acceptance\_test.docx

[Open the file](inputs/ATP-0087_R8_acceptance_test.docx) · Word document, 38 KB

#### ATP-0087 R8 receiver acceptance test

Rillito Geophysical Instruments. Issue 3, 24 March 2026. Prepared by S. Burns. Approved by A. Fields.

##### 1. Rules

- Every receiver goes through Part A, then Part B, then Part C.

- Measuring equipment must be in calibration on every day it is used, and its uncertainty must be no more than one quarter of the tolerance being checked (QP-07).

- A unit that finishes Part A can go into a chamber the next working day or later.

- Equipment used for part of a test can be shared between benches.

##### 2. Part A, bench, 4 hours per receiver, one person

| **Test**           | **Time** | **Setup**                                                                                                                         | **Limit**                              |
|--------------------|----------|-----------------------------------------------------------------------------------------------------------------------------------|----------------------------------------|
| Connect and set up | 0.5 h    | One TH-210, one TH-212, one antenna coax, bench supply at 14.4 V                                                                  |                                        |
| A1 Supply current  | 0.25 h   | Record mode, WiFi and display off, 14.4 V                                                                                         | 190 mA maximum                         |
| A2 Gain            | 0.75 h   | DC applied and reversed, all channels in parallel: 2.0 V at x1, 250 mV at x8, 32 mV at x64. Applied voltage measured at the input | Within 0.05% at each gain              |
| A3 Noise           | 0.75 h   | x64, inputs on TN-1K terminations, 0.1 to 100 Hz, 10 minute record                                                                | 0.50 µV rms maximum, referred to input |
| A4 Distortion      | 0.5 h    | 16 Hz, 1.0 V rms, x1                                                                                                              | -100 dBc or better                     |
| A5 Common mode     | 0.5 h    | 1.4 V rms at the notch frequency fitted, both legs together                                                                       | 110 dB or better                       |
| A6 Timing          | 0.75 h   | GNSS locked on the external port. Receiver 1PPS against reference 1PPS                                                            | Within 1 µs                            |

##### 3. Part B, thermal, 2 working days per load

Load is four receivers at most. First day at -20 C, second day at +55 C, six hours at temperature each day. The two days need not be back to back. The load stays in its chamber until both are done. Units come out at the end of the second day and the next load goes in the following morning.

| **At each temperature**        | **Setup**                                  | **Limit**                |
|--------------------------------|--------------------------------------------|--------------------------|
| B1 Gain at x1 and noise at x64 | Through SB-4 scan box, all four units      | As Part A                |
| B2 Timing                      | All four units locked on the external port | Within 1 µs              |
| B3 Start-up                    | Power off 30 minutes, then start           | Records within 3 minutes |

##### 4. Part C, final run, 2 working days

All 24 receivers together, after the last thermal load is out. First day: leak test on LT-1, fit charged battery packs, start record in the yard on internal antennas. Second day: stop after 24 hours or at pack cut-off, check records, close out. Nothing is connected to the receivers during the run.

##### 5. Accessories

| **Accessory**             | **For**                                  | **How many**                                        |
|---------------------------|------------------------------------------|-----------------------------------------------------|
| TH-210 signal harness     | Each receiver on a bench or in a chamber | 1                                                   |
| TH-212 power/data harness | Each receiver on a bench or in a chamber | 1                                                   |
| Antenna coax, 5 m         | Each receiver on a bench or in a chamber | 1                                                   |
| IF-2 interface box        | Each bench, each chamber                 | 1                                                   |
| SB-4 scan box             | Each chamber                             | 1                                                   |
| Supply                    | Each bench, each chamber                 | 1 bench supply, or 1 four-output supply per chamber |
| TN-1K termination pair    | Each bench                               | 1                                                   |

## ECO-0412\_analog\_board.pdf

[Open the file](inputs/ECO-0412_analog_board.pdf) · PDF, 3 KB

```
ECO-0412   Analog board Rev D
Page 1
Engineering change order ECO-0412
Rillito Geophysical Instruments, LLC
Assembly
810-0110 Analog board, 4 channel
Revision
C to D (bare board 700-0110C to 700-0110D)
Raised by
Sven Ramirez, 2 March 2026
Approved
Kathryn Smith, 18 March 2026. Amy Fields, 18 March 2026
Effective
All boards built after 18 March 2026
Reason
Pilot units showed third harmonic at -88 dBc at 16 Hz and gain drift near the filter corner over temperature. Traced
to the X7R anti-alias capacitors. Filter corner also moved down, to about 1.45 kHz, for more alias margin.
Changes
No.
Change
From
To
Qty per
board
1
Anti-alias caps C117-C124
150-0223, 22 nF X7R 0805
150-0224, 22 nF C0G 1206
8
2
Filter resistors R113-R120
100-1001, 1.00k 1%
100-4991T, 4.99k 0.1% 10 ppm
8
3
Bare board
700-0110C
700-0110D
1
4
Test points TP14 to TP22
Beside the 0805 parts
Moved 2.5 to 6 mm to clear the 1206
parts
-
Remaining 100-1001 positions on this board do not change. No other assembly is affected.
Disposition
Item
Disposition
700-0110C in stores
No use in product. Keep for bench and training
Boards already built at Rev C
Pilot units only. Not for sale
Gerbers, pick and place, netlist at Rev D
Released 18 March 2026, in the 810-0110D folder
Build tooling
See the equipment register for what is held and where
BOM in the stores database
To be updated by stores
```

## EN-0087\_R8\_engineering\_notes.pdf

[Open the file](inputs/EN-0087_R8_engineering_notes.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
EN-0087 issue 4
Page 1
EN-0087 R8 receiver, engineering notes
Sven Ramirez. Issue 4, 20 March 2026. Covers analog board Rev D.
1. What the box is
Eight channel receiver for resistivity, IP and low frequency CSAMT. Two 4-channel analog boards, one digital/timing
board, one power board, one input terminal board, one battery pack. Sealed case, no fan. Data sheet temperature
range -20 to +55 C.
2. Data sheet figures that drive parts
Item
Figure
Full scale input
±2.5 V differential at x1, ±312 mV at x8, ±39 mV at x64
Noise
0.50 µV rms or less, 0.1 to 100 Hz, referred to input, x64, with the electrodes connected
DC error at the input
1 mV or less per leg from all bias and leakage currents, at the electrode resistance in use, 25 C
Gain accuracy
±0.05% at each gain
Harmonic distortion
-100 dBc or better, 16 Hz, 1 V rms
Common mode rejection
110 dB or better at mains frequency
Timing
Samples within 1 µs of UTC
Run time
Set by the survey. Not a data sheet line
3. Input path
Each leg goes from the panel connector to a gas tube, a 220 ohm resistor and a TVS (810-0140), then straight to a
preamp input. There is one dual op amp per channel, one amplifier per leg, so the source seen by each amplifier is
the electrode on that leg. A 100 Mohm resistor per leg returns the bias current. Preamp rails are ±5.0 V. With full
differential signal and normal common mode the preamp pins stay within ±3.25 V.
The PGA, filter, ADC and reference together add 120 nV rms referred to input at x64. Pilot units with 1 kohm
terminations measured 0.18 to 0.20 µV.
The preamp footprint is a standard dual SOIC-8. Offset is trimmed in firmware at start-up. Preamp must be unity
gain stable.
4. Mains notch
Twin-T, one per channel, capacitors common to both versions. Fitted as an assembly variant. It cannot be changed
in firmware.
Variant
R (8 per board)
R/2 (4 per board)
C
Centre
-60
26.7k
13.3k
100 nF
59.6 Hz
-50
32.0k
16.0k
100 nF
49.7 Hz
5. Anti-alias filter (Rev D)
C117 to C124 carry the signal. Pole matching holds with 2% capacitors or better. The corner error this leaves is
taken out by the factory cal at 25 C, so what matters after that is that the value stays put.
6. ADC bias
The 100-1002T dividers make the ADC common mode voltage, 1.25 V from the 2.5 V reference. The ADC is happy
with that voltage anywhere within 20 mV of nominal. Nothing ratiometric hangs on them.

--- page 2 of 2 ---
EN-0087 issue 4
Page 2
7. Power
All measured on pilot units in record mode, WiFi and display off, at the typical supply currents in the parts data.
Load
Power
Where
Digital, timing, GNSS, storage
1.30 W
At the battery
Analog, all except preamps
0.60 W
On the ±5 V rails
Preamps, 16 amplifiers
16 x supply current per amplifier x 10 V
On the ±5 V rails
Isolated ±5 V converter
82% efficient. 2.0 W rating, 1.7 W at +55 C
Battery to rails
The battery bay takes one 4S pack. BP-1 and BP-1H use the standard door. BP-2 is deeper and needs the deep
door kit 760-0231, which replaces door 760-0230, its gasket, the six 790-1020 screws and the six 790-1106
washers. The bay, contacts, fuel gauge and fuse suit all three. Packs cannot be changed while recording.
Pack bus capacitors C301 to C308 sit directly on the battery, 16.8 V with a full pack. The eFuse and the converter
are stable only if each one gives at least 5 µF in circuit.
3.3 V buck input is the pack bus. Load is 0.5 A on the digital board and 0.1 A on the power board.
8. Timing and antennas
The GNSS module runs from the internal patch antenna or from the external SMA on the panel. The external port
puts out 3.3 V and looks for an antenna drawing 5 to 30 mA. If the current is outside that, firmware marks the port
open and goes back to the patch. The module wants 15 to 35 dB net gain at the port.
9. Connectors
Two 16-position sealed input receptacles per receiver, 610-0441, channels 1-4 and 5-8. Mating cable plug is
610-0442 with backshell 610-0443.
10. Before a build
Any change to a part in sections 3 to 7 needs its effect on the rest of this note worked through. I am on leave from
13 April to 11 May.
```

## Old\_Pueblo\_kit\_guide\_2026.pdf

[Open the file](inputs/Old_Pueblo_kit_guide_2026.pdf) · PDF, 4 KB

```
Old Pueblo Circuit Assembly   Kit guide for RGI
Page 1
Old Pueblo Circuit Assembly
Consigned kit guide for Rillito Geophysical Instruments. Angela Ryan, Program Manager. 3 April 2026.
1. What you send and what we supply
You consign bare boards, all components, stencils and test fixtures. We supply solder paste, flux, cleaning,
conformal coat and packing.
2. Extra pieces
Our machines lose parts and need leader. Send the board quantity plus the extra below, worked out for each part
number on each assembly number separately. Take the larger of the percentage and the minimum. Round up.
Class
Packages
Percent
Minimum
A
Chip 0402, 0603
3%
50
B
Chip 0805, 1206, 1210. Diodes SMA, SMB, SOD-123
2%
20
C
SOT, SOIC, TSSOP. Power inductors (IND)
2%
5
D
QFN, TQFP, LQFP, BGA, plug-in modules (MODULE), oscillators and crystals
(OSC, XTAL)
2%
2
E
Through-hole (TH) and connectors (CONN)
1%
1
F
Bare boards (PCB). Order whole panels
2%
2
We count back unused parts to you after the job.
3. Condition of parts
We refuse any solderable part (classes A to F) with a date code more than 36 months old on the day the kit arrives.
Date codes are year and week, so 2317 is week 17 of 2023. Cut tape is fine in one piece per part number.
4. Starting a job
We start the working day after a complete kit is on our dock. All four R8 assemblies run as one job, 15 working days
from start to boards back at Rillito. The fifteenth day is the day you have them. In-circuit test is in the last four of
those days, so a probe plate can arrive up to then. Stencils come with the kit.
We do not start a short job. The one exception: if a single consigned IC is short, up to 10% of the boards on that
assembly number can go through without it. Those boards are finished by hand when the part comes in. Send one
extra piece for the hand work. Hand fitting takes 5 working days.
We are full through June and have no expedite or overtime to sell before 6 July.
5. Closed days
Weekends, Monday 25 May and Friday 19 June 2026.
6. Booking
R8 job: 52 analog, 26 digital, 26 power, 26 terminal boards. We will hold a May start for you. Please confirm the kit
date by 24 April.
```

## PO\_TA-26-0311\_Tres\_Alamos.pdf

[Open the file](inputs/PO_TA-26-0311_Tres_Alamos.pdf) · PDF, 3 KB

```
PO TA-26-0311
Page 1
Tres Alamos Exploration Services, LLC
2210 E. Ganley Road, Tucson, AZ 85706
Purchase order
TA-26-0311
Date
9 April 2026
Supplier
Rillito Geophysical Instruments, LLC, 3840 N. Romero
Road, Tucson
Your quote
RGI-Q-2658, 27 March 2026
Buyer
Susan Rivera, Field Operations
Terms
Net 30, FCA Tucson
Project
CQ-4 resistivity / IP survey
Required
Ready to collect Friday 26 June 2026
Line
Item
Qty
Notes
1
R8 receiver, 8 channel, one battery pack fitted
24
Mains notch to suit survey site
2
Battery pack for R8, exchange
24
One per receiver
3
Dual bay battery charger with line cord
12
Cord to suit survey site
4
Input plug, cable side, 16-pos, with backshell
60
For our electrode cables
5
Spares: analog board
4
6
Spares: digital/timing board
2
7
Spares: power board
2
8
Spares: input terminal board
2
9
Spares: battery pack for R8
6
Conditions
1. Lines 1 to 4 ship together on the required date. We are chartering freight for one load and cannot take the
receivers in parts. All 24 are laid out on the first spread.
2. Lines 5 to 9 may ship later, up to 90 days after the receivers.
3. Receivers and packs are to meet the R8 data sheet at the site conditions in our letter to Kathryn Smith of 7 April
2026, for the full 12 months of the survey.
4. Parts in the receivers are to be new, and bought from the maker or its franchised distributors. Certificates of
conformance to be kept for five years.
5. Survey site: Ollagüe district, Antofagasta Region, Chile. Camp at Ollagüe village. Consignee papers will follow
from our freight agent.
Issued by Susan Rivera for Tres Alamos Exploration Services, LLC
```

## R8\_BOM\_export\_2026-02-10.xlsx

[Open the file](inputs/R8_BOM_export_2026-02-10.xlsx) · Excel workbook, 17 KB

**Sheet: R8 top**

| R8 RECEIVER, 8 CHANNEL   Top assembly 800-0800 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| BOM export from stores database 10 Feb 2026, 14:22. Build-to revisions as of export. Check the ECO log before kitting. |   |   |   |   |   |   |
| Final assembly in house (D. Harper). Add 5% to 790-series fasteners, round up. No overage on anything else at this level. |   |   |   |   |   |   |
| Item | RGI PN | Description | Qty per | UoM | Source | Notes |
| 10 | 810-0110 | Analog board assembly | 2 | ea | Make | Make (Old Pueblo) |
| 20 | 810-0120 | Digital/timing board assembly | 1 | ea | Make | Make (Old Pueblo) |
| 30 | 810-0130 | Power board assembly | 1 | ea | Make | Make (Old Pueblo) |
| 40 | 810-0140 | Input terminal board assembly | 1 | ea | Make | Make (Old Pueblo) |
| 50 | 750-0200 | Case, molded, machined for R8 | 1 | ea | Buy |   |
| 60 | 750-0210 | Front panel, anodized, engraved | 1 | ea | Buy |   |
| 70 | 750-0215 | Panel gasket, silicone | 1 | ea | Buy |   |
| 80 | 750-0222 | Card cage bracket set | 1 | ea | Buy |   |
| 90 | 750-0225 | Shield can, analog, two-piece | 2 | ea | Buy |   |
| 100 | 760-0230 | Battery door, standard | 1 | ea | Buy | For BP-1 and BP-1H |
| 110 | 760-0235 | Battery door gasket, standard | 1 | ea | Buy |   |
| 120 | 760-0240 | Pressure relief valve, hydrophobic | 1 | ea | Buy |   |
| 130 | 760-0244 | Desiccant cartridge, 10 g | 1 | ea | Buy | Seal date marked on foil |
| 140 | 760-0250 | Carry strap, webbing | 1 | ea | Buy |   |
| 150 | 830-0151 | Battery pack BP-1, 4S2P | 1 | ea | Buy | Fitted at ATP Part C. Second pack per order, not on this BOM |
| 160 | 830-0010 | Coin cell, CR2032 | 1 | ea | Buy | RTC backup, fit at final assembly |
| 170 | 510-0032 | microSD card 32 GB industrial, -40/+85 | 1 | ea | Buy |   |
| 180 | 510-0105 | GNSS patch antenna, internal, with pigtail | 1 | ea | Buy |   |
| 190 | 620-0120 | Harness, power/data, internal | 1 | ea | Buy |   |
| 200 | 620-0125 | Harness, analog, shielded, internal | 2 | ea | Buy |   |
| 210 | 620-0131 | Coax jumper, SMA bulkhead to MMCX | 1 | ea | Buy |   |
| 220 | 610-0460 | Conn, RJ45 sealed bulkhead | 1 | ea | Buy |   |
| 230 | 610-0465 | Conn, 4-pos sealed, power (panel) | 1 | ea | Buy |   |
| 240 | 610-0470 | Binding post, ground, brass | 1 | ea | Buy |   |
| 250 | 650-0010 | Membrane switch, 4-key | 1 | ea | Buy |   |
| 260 | 650-0020 | OLED display 128x64, -40C | 1 | ea | Buy |   |
| 270 | 790-1008 | Screw, M3x8 pan SS | 34 | ea | Buy |   |
| 280 | 790-1012 | Screw, M3x12 flat SS | 12 | ea | Buy |   |
| 290 | 790-1020 | Screw, M4x20 captive SS | 6 | ea | Buy | Battery door |
| 300 | 790-1106 | Washer, sealing M4 | 6 | ea | Buy | Battery door |
| 310 | 790-1203 | Standoff, M3x12 hex | 16 | ea | Buy |   |
| 320 | 790-1210 | Insert, threaded M3 | 10 | ea | Buy |   |
| 330 | 795-0001 | Label set, serial/CE/UN38.3, R8 | 1 | ea | Buy |   |
| 340 | 795-0008 | Threadlocker 222, 10 ml bottle | 0.05 | btl | Buy | One bottle per 20 receivers |

**Sheet: 810-0110**

| 810-0110   Analog board, 4 channel   Rev C |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Quantities are per board. Variant: ALL = every build, -60 / -50 = fit one set only. See EN-0087 for variants. |   |   |   |   |   |   |   |
| Item | RGI PN | Description | Package | Qty per | RefDes | Variant | Notes |
| 10 | 700-0110C | PCB, analog 4-ch, 6-layer, Rev C | PCB | 1 | - | ALL |   |
| 20 | 410-0305 | ADC, 4-ch simultaneous 24-bit delta-sigma, DS4132-I | TQFP-64 | 1 | U101 | ALL |   |
| 30 | 410-0210 | Op amp, dual JFET-input precision, NV2810-2 | SOIC-8 | 4 | U102-U105 | ALL | Preamp, one dual per channel |
| 40 | 410-0222 | Programmable gain amp, x1/x8/x64, CA610 | TSSOP-16 | 4 | U106-U109 | ALL |   |
| 50 | 410-0231 | Op amp, quad low-power precision, CA2044 | SOIC-14 | 4 | U110-U113 | ALL | Notch and filter stages |
| 60 | 410-0240 | Voltage reference 2.500 V, 3 ppm/C, NV525 | SOIC-8 | 1 | U114 | ALL |   |
| 70 | 410-0251 | LDO +5.0 V low noise, CA7150P | SOT-23-5 | 1 | U115 | ALL |   |
| 80 | 410-0252 | LDO -5.0 V low noise, CA7250N | SOT-23-5 | 1 | U116 | ALL |   |
| 90 | 410-0260 | Analog switch, quad SPST, NV411 | TSSOP-16 | 2 | U117-U118 | ALL | Cal relay / self-test |
| 100 | 100-2672 | Res 26.7k 0.1% 10ppm thin film | 0603 | 8 | R101-R108 | -60 | Notch R |
| 110 | 100-1332 | Res 13.3k 0.1% 10ppm thin film | 0603 | 4 | R109-R112 | -60 | Notch R/2 |
| 120 | 100-3202 | Res 32.0k 0.1% 10ppm thin film | 0603 | 8 | R101-R108 | -50 | Notch R |
| 130 | 100-1602 | Res 16.0k 0.1% 10ppm thin film | 0603 | 4 | R109-R112 | -50 | Notch R/2 |
| 140 | 150-0104 | Cap 100 nF C0G 50 V 1% | 1206 | 16 | C101-C116 | ALL | Notch C |
| 150 | 150-0223 | Cap 22 nF X7R 50 V 5% | 0805 | 8 | C117-C124 | ALL | Anti-alias filter |
| 160 | 100-1001 | Res 1.00k 1% 100ppm | 0603 | 14 | R113-R126 | ALL |   |
| 170 | 100-1002T | Res 10.0k 0.1% 10ppm thin film | 0603 | 6 | R127-R132 | ALL | VCM bias divider |
| 180 | 100-1002 | Res 10.0k 1% 100ppm | 0603 | 12 | R133-R144 | ALL |   |
| 190 | 100-4992T | Res 49.9k 0.1% 10ppm thin film | 0603 | 8 | R145-R152 | ALL | Preamp feedback |
| 200 | 100-2491T | Res 2.49k 0.1% 10ppm thin film | 0603 | 8 | R153-R160 | ALL | Preamp gain set |
| 210 | 100-1004 | Res 1.00M 1% 100ppm | 0603 | 8 | R161-R168 | ALL |   |
| 220 | 100-0000 | Res 0R jumper | 0603 | 6 | R169-R174 | ALL |   |
| 230 | 100-49R9 | Res 49.9R 1% 100ppm | 0603 | 10 | R175-R184 | ALL |   |
| 240 | 150-1104 | Cap 100 nF X7R 50 V 10% | 0603 | 46 | C125-C170 | ALL | Decoupling |
| 250 | 150-1105 | Cap 1 uF X7R 25 V 10% | 0603 | 18 | C171-C188 | ALL |   |
| 260 | 150-1106 | Cap 10 uF X7R 10 V 10% | 0805 | 12 | C189-C200 | ALL | 5 V rails |
| 270 | 150-0101 | Cap 100 pF C0G 50 V 5% | 0603 | 16 | C201-C216 | ALL |   |
| 280 | 150-0102 | Cap 1 nF C0G 50 V 1% | 0603 | 12 | C217-C228 | ALL |   |
| 290 | 200-0601 | Ferrite bead 600R@100MHz 1 A | 0805 | 6 | FB101-FB106 | ALL |   |
| 300 | 300-0099 | Diode, dual low-leakage clamp, NV199 | SOT-23 | 8 | D101-D108 | ALL |   |
| 310 | 300-0110 | MOSFET, N-ch 30 V logic level | SOT-23 | 4 | Q101-Q104 | ALL |   |
| 320 | 610-0120 | Conn, board-to-board 40-pos receptacle 1.27 mm | CONN | 1 | J101 | ALL |   |
| 330 | 610-0131 | Conn, 10-pos shielded analog header | CONN | 1 | J102 | ALL |   |

**Sheet: 810-0120**

| 810-0120   Digital/timing board   Rev B |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Quantities are per board. |   |   |   |   |   |   |   |
| Item | RGI PN | Description | Package | Qty per | RefDes | Variant | Notes |
| 10 | 700-0120B | PCB, digital/timing, 8-layer, Rev B | PCB | 1 | - | ALL |   |
| 20 | 410-0401 | Microcontroller, 480 MHz, 2 MB flash | LQFP-144 | 1 | U201 | ALL |   |
| 30 | 410-0412 | SDRAM 256 Mbit, 16-bit, industrial | BGA-54 | 1 | U202 | ALL |   |
| 40 | 410-0420 | Ethernet PHY 10/100, industrial | QFN-32 | 1 | U203 | ALL |   |
| 50 | 410-0431 | USB-UART bridge | QFN-24 | 1 | U204 | ALL |   |
| 60 | 410-0440 | FPGA, small, timing | TQFP-64 | 1 | U205 | ALL |   |
| 70 | 410-0455 | RTC, temperature compensated | SOIC-8 | 1 | U206 | ALL |   |
| 80 | 410-0461 | EEPROM 256 kbit SPI | SOIC-8 | 1 | U207 | ALL |   |
| 90 | 410-0470 | Buck regulator 3.3 V 2 A, CA3320-T | SOT-23-5 | 2 | U208-U209 | ALL |   |
| 100 | 410-0475 | LDO 1.2 V 500 mA | SOT-23-5 | 1 | U210 | ALL |   |
| 110 | 410-0480 | Level translator, 8-bit | TSSOP-20 | 2 | U211-U212 | ALL |   |
| 120 | 500-0210 | GNSS timing module, L1, with ext antenna input | MODULE | 1 | U213 | ALL |   |
| 130 | 500-0221 | BLE module, FCC certified | MODULE | 1 | U214 | ALL |   |
| 140 | 420-0026 | TCXO 26 MHz 0.5 ppm 3.3 V | OSC-5032 | 1 | Y201 | ALL |   |
| 150 | 420-0032 | Crystal 32.768 kHz | XTAL-3215 | 1 | Y202 | ALL |   |
| 160 | 100-1002 | Res 10.0k 1% 100ppm | 0603 | 38 | R201-R238 | ALL |   |
| 170 | 100-1001 | Res 1.00k 1% 100ppm | 0603 | 16 | R239-R254 | ALL |   |
| 180 | 100-4701 | Res 4.70k 1% 100ppm | 0603 | 12 | R255-R266 | ALL |   |
| 190 | 100-49R9 | Res 49.9R 1% 100ppm | 0603 | 14 | R267-R280 | ALL |   |
| 200 | 100-33R0 | Res 33R 1% 100ppm | 0402 | 42 | R281-R322 | ALL |   |
| 210 | 100-0000 | Res 0R jumper | 0603 | 8 | R323-R330 | ALL |   |
| 220 | 100-1003 | Res 100k 1% 100ppm | 0603 | 9 | R331-R339 | ALL |   |
| 230 | 150-1104 | Cap 100 nF X7R 50 V 10% | 0603 | 64 | C201-C264 | ALL |   |
| 240 | 150-1105 | Cap 1 uF X7R 25 V 10% | 0603 | 16 | C265-C280 | ALL |   |
| 250 | 150-1106 | Cap 10 uF X7R 10 V 10% | 0805 | 14 | C281-C294 | ALL |   |
| 260 | 150-2226 | Cap 22 uF X5R 6.3 V 20% | 0805 | 6 | C295-C300 | ALL |   |
| 270 | 150-0180 | Cap 18 pF C0G 50 V 5% | 0402 | 6 | C301-C306 | ALL |   |
| 280 | 200-0601 | Ferrite bead 600R@100MHz 1 A | 0805 | 9 | FB201-FB209 | ALL |   |
| 290 | 200-2R2 | Inductor 2.2 uH 3 A shielded | IND-6x6 | 2 | L201-L202 | ALL |   |
| 300 | 300-0120 | ESD array, 4-line | SOT-23 | 5 | D201-D205 | ALL |   |
| 310 | 300-0201 | LED green | 0603 | 3 | D206-D208 | ALL |   |
| 320 | 300-0202 | LED red | 0603 | 2 | D209-D210 | ALL |   |
| 330 | 300-0110 | MOSFET, N-ch 30 V logic level | SOT-23 | 5 | Q201-Q205 | ALL |   |
| 340 | 610-0119 | Conn, board-to-board 40-pos plug 1.27 mm | CONN | 2 | J201-J202 | ALL |   |
| 350 | 610-0140 | Conn, SMA edge, 50R | CONN | 1 | J203 | ALL |   |
| 360 | 610-0145 | Conn, microSD push-push, sealed | CONN | 1 | J204 | ALL |   |
| 370 | 610-0150 | Conn, 12-pos power/data header | CONN | 1 | J205 | ALL |   |
| 380 | 640-0012 | Battery holder, CR2032 | TH | 1 | BT201 | ALL |   |

**Sheet: 810-0130**

| 810-0130   Power board   Rev B |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Quantities are per board. |   |   |   |   |   |   |   |
| Item | RGI PN | Description | Package | Qty per | RefDes | Variant | Notes |
| 10 | 700-0130B | PCB, power, 4-layer, Rev B | PCB | 1 | - | ALL |   |
| 20 | 410-0510 | Isolated DC/DC module, +/-5 V 2 W, 9-36 V in | MODULE | 1 | U301 | ALL |   |
| 30 | 410-0470 | Buck regulator 3.3 V 2 A, CA3320-T | SOT-23-5 | 1 | U302 | ALL |   |
| 40 | 410-0521 | Ideal diode controller | SOT-23-5 | 2 | U303-U304 | ALL |   |
| 50 | 410-0530 | Battery fuel gauge, 4S | TSSOP-20 | 1 | U305 | ALL |   |
| 60 | 410-0541 | Load switch / eFuse, 18 V 3 A | QFN-24 | 1 | U306 | ALL |   |
| 70 | 410-0461 | EEPROM 256 kbit SPI | SOIC-8 | 1 | U307 | ALL |   |
| 80 | 150-2506 | Cap 10 uF X7R 25 V 10% | 1210 | 8 | C301-C308 | ALL | Pack bus C301-C308 |
| 90 | 150-1106 | Cap 10 uF X7R 10 V 10% | 0805 | 10 | C309-C318 | ALL |   |
| 100 | 150-1104 | Cap 100 nF X7R 50 V 10% | 0603 | 22 | C319-C340 | ALL |   |
| 110 | 150-1105 | Cap 1 uF X7R 25 V 10% | 0603 | 8 | C341-C348 | ALL |   |
| 120 | 150-9470 | Cap 470 uF 25 V aluminum, -40C | TH | 2 | C349-C350 | ALL |   |
| 130 | 200-1000 | Inductor 10 uH 4 A shielded | IND-10x10 | 2 | L301-L302 | ALL |   |
| 140 | 200-0601 | Ferrite bead 600R@100MHz 1 A | 0805 | 4 | FB301-FB304 | ALL |   |
| 150 | 200-9001 | Common-mode choke 1 A | IND-6x6 | 1 | L303 | ALL |   |
| 160 | 100-1002 | Res 10.0k 1% 100ppm | 0603 | 14 | R301-R314 | ALL |   |
| 170 | 100-1003 | Res 100k 1% 100ppm | 0603 | 11 | R315-R325 | ALL |   |
| 180 | 100-1001 | Res 1.00k 1% 100ppm | 0603 | 7 | R326-R332 | ALL |   |
| 190 | 100-R010 | Res 0.010R 1% current sense | 1206 | 1 | R333 | ALL |   |
| 200 | 300-0301 | MOSFET, N-ch 40 V 5 mOhm | SOIC-8 | 4 | Q301-Q304 | ALL |   |
| 210 | 300-0320 | Schottky 40 V 3 A | SMB | 3 | D301-D303 | ALL |   |
| 220 | 300-0331 | TVS 18 V unidirectional, pack bus | SMB | 2 | D304-D305 | ALL |   |
| 230 | 330-0015 | Fuse 5 A fast, SMD | 1206 | 1 | F301 | ALL |   |
| 240 | 610-0150 | Conn, 12-pos power/data header | CONN | 1 | J301 | ALL |   |
| 250 | 610-0161 | Conn, battery bay blade, 6-pos | CONN | 1 | J302 | ALL |   |

**Sheet: 810-0140**

| 810-0140   Input terminal board   Rev A |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Quantities are per board. |   |   |   |   |   |   |   |
| Item | RGI PN | Description | Package | Qty per | RefDes | Variant | Notes |
| 10 | 700-0140A | PCB, input terminal, 4-layer, Rev A | PCB | 1 | - | ALL |   |
| 20 | 300-0410 | TVS 6.5 V bidirectional, low leakage, NV6L5 | SMB | 16 | D401-D416 | ALL | One per input leg |
| 30 | 320-0090 | Gas discharge tube 90 V | TH | 16 | GDT401-GDT416 | ALL |   |
| 40 | 100-0221 | Res 220R 1 W pulse-withstanding | 1210 | 16 | R401-R416 | ALL |   |
| 50 | 150-0101 | Cap 100 pF C0G 50 V 5% | 0603 | 16 | C401-C416 | ALL |   |
| 60 | 100-1006 | Res 100M 5% high value thick film | 0805 | 16 | R417-R432 | ALL | Input bias return, one per leg |
| 70 | 610-0132 | Conn, 10-pos shielded analog plug | CONN | 2 | J401-J402 | ALL |   |
| 80 | 610-0441 | Conn, circular 16-pos sealed receptacle, panel | CONN | 2 | J403-J404 | ALL | Mates with plug 610-0442 |

## email\_Burns\_test\_plan\_2026-04-14.eml

[Open the file](inputs/email_Burns_test_plan_2026-04-14.eml) · email, 2 KB

```
From: Sergio Burns <sburns@rillitogeophysical.com>
To: Kathryn Smith <ksmith@rillitogeophysical.com>, Brandon Estrada <bestrada@rillitogeophysical.com>
Date: Tue, 14 Apr 2026 15:52:00 -0700
Subject: R8 acceptance testing in June

Kathryn, Brandon,

Notes for the R8 plan from the test side.

People: me full time, plus one tech full time from 1 June. One of us per bench. Either of us can load and unload a chamber between bench jobs. 8 hour days, no weekends. The insurance people will not let us run a chamber with nobody here, so it is off at night. Closed Monday 25 May and Friday 19 June.

Benches: bench 1 is set up. Bench 2 has the space, the power and a scope but has only done R4 work.

I assumed one chamber, since that is what we have. Four R8 fill TC-2. The cable port is the limit as much as the shelf.

GPS: the lab roof is steel, so no sky inside. On the pilots I walked each unit out to the parking lot for the timing check. With 24 that gets old. I would like one of those GPS repeater kits so every unit in the room sees satellites.

Gain: at x64 the test signal is tiny. I was going to rent a calibrator for the month. Also maybe an audio analyzer for distortion.

David takes 5 working days for final assembly once all the boards are back, and hands the whole lot over at the end of the fifth day. I start the next morning. He wants 2 clear working days at the end to pack and do the paperwork, with the last one being the ship date. He needs his parts on the shelf the day before he starts.

Spare boards do not go through acceptance test. ICT at Old Pueblo covers those.

Sergio
```

## email\_Rivera\_site\_conditions\_2026-04-07.eml

[Open the file](inputs/email_Rivera_site_conditions_2026-04-07.eml) · email, 2 KB

```
From: Susan Rivera <srivera@tresalamosexploration.com>
To: Kathryn Smith <ksmith@rillitogeophysical.com>
Date: Tue, 07 Apr 2026 10:18:00 -0700
Subject: CQ-4 site conditions for the R8s

Kathryn,

You asked what the receivers will be up against, so here is what our crew lead sent back from the test lines in August plus my own notes. Treat this as our letter on site conditions. The PO will point to it.

Ground: salt crust over dry gravel on most of the lines. Contact resistance on the good lines was 4 to 8 kohm per electrode after watering. On lines 7 to 12 it stayed at 25 to 30 kohm per electrode whatever we did. Those are the lines the client cares about, so 30 is the number to work to.

Signals: small. We expect to be at your highest gain most of the time on those lines.

Altitude 3,700 to 4,100 m. We mobilise in early July and go straight to lines 7 to 12. Nights on the test lines were mostly -12 to -17 C and we logged -20 twice. Afternoons get to 8 or 10.

Routine: the crew sets receivers out by 17:30 and starts the record. Nobody goes back on the line in the dark. They are picked up from 07:30, so call it 14 hours of continuous record on one pack. Packs go back to camp and charge indoors on the village mains, and the exchange set goes out that evening. Every receiver works every night, six nights a week.

There is a mine feeder crossing lines 8 and 9, so the notch matters.

We have our own electrode cables and will fit your plugs to them in Tucson.

Thanks for being patient with us on the PO wording.

Susan

Susan Rivera
Field Operations, Tres Alamos Exploration Services, LLC
```

## offers\_and\_short\_lines\_2026-04-15.xlsx

[Open the file](inputs/offers_and_short_lines_2026-04-15.xlsx) · Excel workbook, 20 KB

**Sheet: Short lines**

| Short lines on the R8 build: what the distributors suggest |   |   |   |   |
|---|---|---|---|---|
| O. Myers, 15 April 2026. BOM part has no stock anywhere that gets here in time, or not enough of it. Pencilled, not ordered. |   |   |   |   |
| RGI PN | BOM part | Suggested instead | What I was told | Engineering decision |
| 410-0210 | Op amp, dual JFET, NV2810-2 | CA1171-2 | Meridian FAE says it is their upgrade path, much lower noise, drops right in |   |
| 410-0305 | ADC, DS4132-I | DS4132-C, or the broker lot | Meridian can ship -C today. ChipQuarry has real -I parts if we move fast |   |
| 150-0224 | Cap 22 nF C0G 1206 (new on Rev D) | 22 nF X7R 50 V 1206 | Same value, volts and size |   |
| 150-2506 | Cap 10 uF X7R 25 V 1210 | 10 uF X5R 25 V 0805 | Same value and volts. Angela says 0805 will solder to the 1210 pads if it has to |   |
| 300-0410 | TVS 6.5 V low leakage, SMB | NV6S5 | Same voltage, bigger surge rating, a quarter of the price |   |
| 100-1002T | Res 10.0k 0.1% 10 ppm | 10.0k 0.1% 25 ppm | Same tolerance, tempco is looser |   |
| 420-0026 | TCXO 26 MHz 0.5 ppm | 0.28 ppm version | Same package and supply |   |
| 410-0470 | Buck regulator CA3320-T | CA3320-TR | Meridian says the suffix is the reel |   |

**Sheet: Parts offers**

| Parts offers on file, 15 April 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Lead is working days after order (order day = day 0) to arrival at our dock or at Old Pueblo, freight included. All firm to 30 April. Qty available 0 = made to order. |   |   |   |   |   |   |   |   |   |   |
| Offer | RGI PN | Offered part | Supplier | Channel | Qty available | Min order | Multiple | Lead, working days | Unit price USD | Remark |
| Q101 | 100-0000 | Res 0R jumper | Halvorsen Electronics | Authorized | 62000 | 100 | 100 | 5 | 0.013 | Cut tape |
| Q102 | 100-0000 | Res 0R jumper | Pacific Rim Passives | Authorized | 175000 | 5000 | 5000 | 8 | 0.006 | Full reel |
| Q103 | 100-0221 | Res 220R 1 W pulse-withstanding | Halvorsen Electronics | Authorized | 5400 | 50 | 50 | 6 | 0.241 | Cut tape |
| Q104 | 100-1001 | Res 1.00k 1% 100ppm | Halvorsen Electronics | Authorized | 45000 | 100 | 100 | 3 | 0.016 | Cut tape |
| Q105 | 100-1001 | Res 1.00k 1% 100ppm | Pacific Rim Passives | Authorized | 85000 | 5000 | 5000 | 7 | 0.007 | Full reel |
| Q106 | 100-1002 | Res 10.0k 1% 100ppm | Halvorsen Electronics | Authorized | 52000 | 100 | 100 | 6 | 0.016 | Cut tape |
| Q107 | 100-1002 | Res 10.0k 1% 100ppm | Pacific Rim Passives | Authorized | 53000 | 5000 | 5000 | 9 | 0.007 | Full reel |
| Q108 | 100-1002T | 10.0k 0.1% 10 ppm/C 0603 | Pacific Rim Passives | Authorized | 0 | 1000 | 1000 | 50 | 0.24 |   |
| Q109 | for 100-1002T | 10.0k 0.1% 25 ppm/C 0603 | Halvorsen Electronics | Authorized | 6500 | 50 | 50 | 3 | 0.17 | Distributor suggestion |
| Q110 | 100-1003 | Res 100k 1% 100ppm | Halvorsen Electronics | Authorized | 71000 | 100 | 100 | 4 | 0.016 | Cut tape |
| Q111 | 100-1003 | Res 100k 1% 100ppm | Pacific Rim Passives | Authorized | 21000 | 5000 | 5000 | 9 | 0.007 | Full reel |
| Q112 | 100-1006 | Res 100M 5% high value thick film | Halvorsen Electronics | Authorized | 64000 | 100 | 100 | 4 | 0.192 | Cut tape |
| Q113 | 100-1006 | Res 100M 5% high value thick film | Pacific Rim Passives | Authorized | 180000 | 5000 | 5000 | 5 | 0.084 | Full reel |
| Q114 | 100-1602 | Res 16.0k 0.1% 10ppm thin film | Halvorsen Electronics | Authorized | 5700 | 50 | 50 | 8 | 0.391 | Cut tape |
| Q115 | 100-1602 | Res 16.0k 0.1% 10ppm thin film | Pacific Rim Passives | Authorized | 6700 | 1000 | 1000 | 21 | 0.204 | Full reel |
| Q116 | 100-2491T | Res 2.49k 0.1% 10ppm thin film | Halvorsen Electronics | Authorized | 2500 | 50 | 50 | 7 | 0.38 | Cut tape |
| Q117 | 100-3202 | Res 32.0k 0.1% 10ppm thin film | Halvorsen Electronics | Authorized | 3900 | 50 | 50 | 7 | 0.391 | Cut tape |
| Q118 | 100-33R0 | Res 33R 1% 100ppm | Halvorsen Electronics | Authorized | 80000 | 100 | 100 | 5 | 0.013 | Cut tape |
| Q119 | 100-33R0 | Res 33R 1% 100ppm | Pacific Rim Passives | Authorized | 65000 | 5000 | 5000 | 9 | 0.006 | Full reel |
| Q120 | 100-4701 | Res 4.70k 1% 100ppm | Halvorsen Electronics | Authorized | 26000 | 100 | 100 | 6 | 0.016 | Cut tape |
| Q121 | 100-4701 | Res 4.70k 1% 100ppm | Pacific Rim Passives | Authorized | 199000 | 5000 | 5000 | 6 | 0.007 | Full reel |
| Q122 | 100-4991T | Res 4.99k 0.1% 10ppm thin film | Halvorsen Electronics | Authorized | 1900 | 50 | 50 | 7 | 0.38 | Cut tape |
| Q123 | 100-49R9 | Res 49.9R 1% 100ppm | Halvorsen Electronics | Authorized | 76000 | 100 | 100 | 3 | 0.016 | Cut tape |
| Q124 | 100-49R9 | Res 49.9R 1% 100ppm | Pacific Rim Passives | Authorized | 142000 | 5000 | 5000 | 10 | 0.007 | Full reel |
| Q125 | 100-R010 | Res 0.010R 1% current sense | Halvorsen Electronics | Authorized | 1900 | 50 | 50 | 4 | 0.253 | Cut tape |
| Q126 | 150-0101 | Cap 100 pF C0G 50 V 5% | Halvorsen Electronics | Authorized | 21000 | 100 | 100 | 4 | 0.024 | Cut tape |
| Q127 | 150-0101 | Cap 100 pF C0G 50 V 5% | Pacific Rim Passives | Authorized | 194000 | 5000 | 5000 | 6 | 0.01 | Full reel |
| Q128 | 150-0102 | Cap 1 nF C0G 50 V 1% | Halvorsen Electronics | Authorized | 30000 | 100 | 100 | 3 | 0.08 | Cut tape |
| Q129 | 150-0102 | Cap 1 nF C0G 50 V 1% | Pacific Rim Passives | Authorized | 189000 | 5000 | 5000 | 7 | 0.035 | Full reel |
| Q130 | 150-0104 | Cap 100 nF C0G 50 V 1% | Halvorsen Electronics | Authorized | 1800 | 50 | 50 | 8 | 0.552 | Cut tape |
| Q131 | 150-0180 | Cap 18 pF C0G 50 V 5% | Halvorsen Electronics | Authorized | 72000 | 100 | 100 | 4 | 0.019 | Cut tape |
| Q132 | 150-0180 | Cap 18 pF C0G 50 V 5% | Pacific Rim Passives | Authorized | 124000 | 5000 | 5000 | 9 | 0.008 | Full reel |
| Q133 | 150-0224 | 22 nF C0G 50 V 1% 1206 | Pacific Rim Passives | Authorized | 0 | 500 | 500 | 45 | 0.29 |   |
| Q134 | for 150-0224 | 22 nF X7R 50 V 10% 1206 | Halvorsen Electronics | Authorized | 18000 | 100 | 100 | 3 | 0.05 | Distributor suggestion |
| Q135 | for 150-0224 | 22 nF C0G 50 V 2% 1206 | Halvorsen Electronics | Authorized | 3100 | 100 | 100 | 8 | 0.31 |   |
| Q136 | 150-1104 | Cap 100 nF X7R 50 V 10% | Halvorsen Electronics | Authorized | 77000 | 100 | 100 | 3 | 0.029 | Cut tape |
| Q137 | 150-1104 | Cap 100 nF X7R 50 V 10% | Pacific Rim Passives | Authorized | 137000 | 5000 | 5000 | 12 | 0.013 | Full reel |
| Q138 | 150-1105 | Cap 1 uF X7R 25 V 10% | Halvorsen Electronics | Authorized | 25000 | 100 | 100 | 4 | 0.064 | Cut tape |
| Q139 | 150-1105 | Cap 1 uF X7R 25 V 10% | Pacific Rim Passives | Authorized | 157000 | 5000 | 5000 | 10 | 0.028 | Full reel |
| Q140 | 150-1106 | Cap 10 uF X7R 10 V 10% | Halvorsen Electronics | Authorized | 87000 | 100 | 100 | 5 | 0.144 | Cut tape |
| Q141 | 150-1106 | Cap 10 uF X7R 10 V 10% | Pacific Rim Passives | Authorized | 89000 | 5000 | 5000 | 8 | 0.063 | Full reel |
| Q142 | 150-2226 | Cap 22 uF X5R 6.3 V 20% | Halvorsen Electronics | Authorized | 31000 | 100 | 100 | 4 | 0.176 | Cut tape |
| Q143 | 150-2226 | Cap 22 uF X5R 6.3 V 20% | Pacific Rim Passives | Authorized | 65000 | 5000 | 5000 | 8 | 0.077 | Full reel |
| Q144 | 150-2506 | 10 uF X7R 25 V 10% 1210 | Pacific Rim Passives | Authorized | 0 | 1000 | 1000 | 60 | 0.3 |   |
| Q145 | for 150-2506 | 10 uF X5R 25 V 10% 0805 | Halvorsen Electronics | Authorized | 42000 | 100 | 100 | 3 | 0.11 | Distributor suggestion |
| Q146 | for 150-2506 | 10 uF X7R 50 V 10% 1210 | Pacific Rim Passives | Authorized | 2800 | 50 | 50 | 6 | 0.62 |   |
| Q147 | 150-9470 | Cap 470 uF 25 V aluminum, -40C | Halvorsen Electronics | Authorized | 2300 | 50 | 50 | 8 | 0.851 | Cut tape |
| Q148 | 200-0601 | Ferrite bead 600R@100MHz 1 A | Halvorsen Electronics | Authorized | 38000 | 100 | 100 | 6 | 0.112 | Cut tape |
| Q149 | 200-0601 | Ferrite bead 600R@100MHz 1 A | Pacific Rim Passives | Authorized | 109000 | 5000 | 5000 | 12 | 0.049 | Full reel |
| Q150 | 200-1000 | Inductor 10 uH 4 A shielded | Meridian Components | Authorized | 273 | 10 | 10 | 5 | 1.155 |   |
| Q151 | 200-1000 | Inductor 10 uH 4 A shielded | Halvorsen Electronics | Authorized | 1541 | 50 | 50 | 6 | 0.903 |   |
| Q152 | 200-2R2 | Inductor 2.2 uH 3 A shielded | Meridian Components | Authorized | 556 | 10 | 10 | 5 | 0.682 |   |
| Q153 | 300-0201 | LED green | Halvorsen Electronics | Authorized | 64000 | 100 | 100 | 4 | 0.096 | Cut tape |
| Q154 | 300-0201 | LED green | Pacific Rim Passives | Authorized | 80000 | 5000 | 5000 | 6 | 0.042 | Full reel |
| Q155 | 300-0202 | LED red | Halvorsen Electronics | Authorized | 24000 | 100 | 100 | 3 | 0.096 | Cut tape |
| Q156 | 300-0202 | LED red | Pacific Rim Passives | Authorized | 126000 | 5000 | 5000 | 9 | 0.042 | Full reel |
| Q157 | 300-0320 | Schottky 40 V 3 A | Meridian Components | Authorized | 389 | 10 | 10 | 6 | 0.264 |   |

… (98 more rows in the original file)

**Sheet: Test gear offers**

| Test gear and calibration offers, 15 April 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Same lead time rule as the parts sheet. |   |   |   |   |   |   |
| Offer | Item | Supplier | Type | Price USD | Lead, working days | Remark |
| TE-01 | Thermal chamber TCR-8, 8 cu ft interior, -40 to +150 C, one 4 in port | Copper State Test Rental | Rent, 4 week minimum | 2,150 / 4 weeks | 15 | 208 V 3-phase, 20 A. Same inside size as TC-2. Arrives with current cal cert |
| TE-02 | Thermal chamber TCR-32, 32 cu ft interior, -65 to +175 C, two 4 in ports | Copper State Test Rental | Rent, 4 week minimum | 4,900 / 4 weeks | 10 | 480 V 3-phase, 50 A, plus cooling water |
| TE-03 | Benchtop chamber TCR-2, 1.8 cu ft interior, -10 to +100 C | Copper State Test Rental | Rent, 4 week minimum | 780 / 4 weeks | 5 | 120 V, 15 A |
| TE-04 | Multifunction calibrator, DC 0.0012% of setting | Copper State Test Rental | Rent, 4 week minimum | 2,900 / 4 weeks | 5 | With accredited cert |
| TE-05 | Audio analyzer, residual THD+N -112 dB at 1 kHz | Copper State Test Rental | Rent, 4 week minimum | 1,750 / 4 weeks | 5 |   |
| TE-06 | DMM, 6.5 digit, 1 year DC accuracy as DMM-1 | Copper State Test Rental | Buy | 1,390 each | 4 | Cert included |
| TE-07 | GPS L1 re-radiating kit: indoor transmit antenna, 30 dB amplifier, supply | Skyline RF Supply | Buy | 865 each | 6 | Covers a room to 10 m. "Every receiver in the lab sees live sky" |
| TE-08 | GPS L1 splitter, 1:4, amplified (0 dB), DC from port 1, other ports DC blocked with 200 ohm load | Skyline RF Supply | Buy | 240 each | 6 | SMA |
| TE-09 | GPS L1 splitter, 1:8, amplified (0 dB), DC from port 1, other ports DC blocked with 200 ohm load | Skyline RF Supply | Buy | 365 each | 6 | SMA |
| TE-10 | GPS L1 splitter, 1:16, amplified (0 dB), DC from port 1, other ports DC blocked with 200 ohm load | Skyline RF Supply | Buy | 590 each | 12 | SMA |
| TE-11 | GPS L1 splitter, 1:16, passive (14.5 dB loss), all ports pass DC | Skyline RF Supply | Buy | 210 each | 6 | SMA |
| TE-12 | Coax, SMA to SMA, 5 m, rated -55 to +105 C | Skyline RF Supply | Buy | 38 each | 4 | 1.5 dB at L1 |
| TE-13 | SB-4 scan box, built to our drawing 900-0214 | Old Pueblo Circuit Assembly | Build | 1,480 each | 20 | Same as the one we have |
| CAL-1 | Calibrate 6.5 digit DMM | Sonoran Metrology | Service | 185 | 10 | Away from our dock for all 10 days |
| CAL-2 | Calibrate thermal chamber on site | Sonoran Metrology | Service | 640 | 10 | 10 days notice, then half a day here |
| CAL-3 | Calibrate pressure decay tester | Sonoran Metrology | Service | 310 | 7 | Away from our dock for all 7 days |
| CAL-4 | Repair and calibrate 6.5 digit DMM | Sonoran Metrology | Service | 720 estimate | 35 |   |

## parts\_data\_extracts.pdf

[Open the file](inputs/parts_data_extracts.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Stores copy, 14 April 2026
Page 1
Parts data extracts, R8 short lines and battery packs
Copied from the makers' data sheets by stores, 14 April 2026. 25 C unless stated.
A. Dual op amps
NV2810-2 (BOM)
CA1171-2
TZ5540-2
NV2827-2
CA4188-2
Input type
JFET
Bipolar
CMOS zero-drift
JFET
CMOS zero-drift
Supply, total
4.5 to 36 V
8 to 36 V
1.8 to 5.5 V
4.5 to 36 V
4.5 to 36 V
Supply current per amplifier,
typ / max
1.8 / 2.1 mA
4.0 / 4.6 mA
1.0 / 1.4 mA
4.6 / 5.2 mA
0.6 / 0.8 mA
Voltage noise, 10 Hz
10 nV/√Hz
1.3 nV/√Hz
5.8 nV/√Hz
7.5 nV/√Hz
8.8 nV/√Hz
Voltage noise, 1 kHz
8.0 nV/√Hz
1.1 nV/√Hz
5.8 nV/√Hz
5.1 nV/√Hz
8.8 nV/√Hz
Voltage noise, 0.1 to 10 Hz
0.38 µV p-p
0.05 µV p-p
0.12 µV p-p
0.25 µV p-p
0.18 µV p-p
Current noise, 10 Hz
1 fA/√Hz
4.8 pA/√Hz
100 fA/√Hz
0.8 fA/√Hz
120 fA/√Hz
Current noise, 1 kHz
1 fA/√Hz
1.7 pA/√Hz
100 fA/√Hz
0.8 fA/√Hz
120 fA/√Hz
Input bias current, typ / max
2 / 10 pA
50 / 180 nA
70 / 300 pA
3 / 20 pA
0.85 / 1.5 nA
Offset, max
0.5 mV
0.125 mV
0.005 mV
0.4 mV
0.025 mV
Input range, ±5 V rails
-5.1 to +3.5 V
-3.5 to +3.5 V
Not applicable
-5.1 to +3.5 V
-5.1 to +3.5 V
Unity gain stable
Yes
Yes
Yes
Yes
Yes
Temperature
-40 to +125 C
-40 to +125 C
-40 to +125 C
-40 to +125 C
-40 to +125 C
Package
SOIC-8, dual
SOIC-8, dual
SOIC-8, dual
SOIC-8, dual
SOIC-8, dual
B. ADC
DS4132-I
DS4132-C
Channels / resolution
4 / 24 bit
4 / 24 bit
Operating temperature
-40 to +105 C
0 to +70 C
Noise, dynamic range
Same
Same
Package
TQFP-64, 0.5 mm
TQFP-64, 0.5 mm
C. TVS diodes, SMB, 6.5 V standoff, bidirectional
NV6L5 (BOM)
NV6S5
CALL65
Peak pulse power, 10/1000 µs
400 W
600 W
400 W
Clamping voltage, max
11.2 V at 35.7 A
11.2 V at 53.6 A
11.4 V at 35.1 A
Reverse leakage at standoff, max
5 nA
500 µA
10 nA
Reverse leakage at ±3.25 V, typ
0.2 nA
2 µA
0.3 nA

--- page 2 of 2 ---
Stores copy, 14 April 2026
Page 2
D. Capacitors
Part
Dielectric and range
Tolerance
Size
Maker's note in table
22 nF 50 V (BOM)
C0G, -55 to +125 C
1%
1206
22 nF 50 V
C0G, -55 to +125 C
2%
1206
22 nF 50 V
X7R, -55 to +125 C
10%
1206
General purpose
10 µF 25 V (BOM)
X7R, -55 to +125 C
10%
1210
7.1 µF at 16.8 V DC
10 µF 25 V
X5R, -55 to +85 C
10%
0805
Capacitance measured at 1 kHz, 1 V rms, no
DC
10 µF 50 V
X7R, -55 to +125 C
10%
1210
8.3 µF at 16.8 V DC
E. Others
Part
BOM part
Offered part
10.0k 0603 thin film
0.1%, 10 ppm/C
0.1%, 25 ppm/C
TCXO 26 MHz
0.5 ppm, -40 to +85 C, 3.3 V, clipped sine, 5032
4-pad
0.28 ppm, -40 to +85 C, 3.3 V, clipped sine, 5032
4-pad
Buck regulator CA3320
-T: 250 piece, 7 in reel
-TR: 3,000 piece, 13 in reel. Ordering code only,
same device
F. Battery packs for R8 (Volterra Pack)
BP-1
BP-1H
BP-2
Make-up
4S2P, 2.6 Ah cells
4S2P, 3.4 Ah cells
4S3P, 2.6 Ah cells
Nominal voltage / capacity
14.4 V / 5.2 Ah
14.4 V / 6.8 Ah
14.4 V / 7.8 Ah
Energy at 25 C
74.9 Wh
97.9 Wh
112.3 Wh
Full charge voltage
16.8 V
16.8 V
16.8 V
Energy available at 0 C, C/20 to C/10 load
88%
82%
88%
Energy available at -10 C
76%
66%
76%
Energy available at -20 C
62%
47%
62%
Charge temperature
0 to +45 C
0 to +45 C
0 to +45 C
Cycle life, full cycles
400 to 80% of rated
capacity
400 to 80% of rated
capacity
400 to 80% of rated
capacity
Depth
42 mm
42 mm
63 mm
Weight
0.46 kg
0.47 kg
0.68 kg
UN38.3 test summary
On file
On file
On file
Chargers CH-2 and CH-2U have the same bays and charge any 4S pack up to 9 Ah. They differ in mains input only.
```

## stores\_on\_hand\_2026-04-15.csv

[Open the file](inputs/stores_on_hand_2026-04-15.csv) · CSV table, 10 KB

| RGI\_PN | Description | Lot | Bin | DateCode | OnHand | Allocated | Status | Remark |
|---|---|---|---|---|---|---|---|---|
| 100-0221 | Res 220R 1 W pulse-withstanding | L61237 | D08-2 | 2441 | 265 | 0 | OK |   |
| 100-1001 | Res 1.00k 1% 100ppm | L61261 | A08-5 | 2512 | 989 | 395 | OK | Allocated R4 service build |
| 100-1002 | Res 10.0k 1% 100ppm | L61302 | C07-2 | 2524 | 1454 | 0 | OK |   |
| 100-1002T | Res 10.0k 0.1% 10ppm thin film | L61343 | B04-6 | 2420 | 90 | 0 | OK |   |
| 100-1003 | Res 100k 1% 100ppm | L61353 | A07-6 | 2413 | 341 | 0 | OK |   |
| 100-1004 | Res 1.00M 1% 100ppm | L61357 | C06-4 | 2520 | 873 | 0 | OK |   |
| 100-1006 | Res 100M 5% high value thick film | L61366 | C03-5 | 2417 | 289 | 115 | OK | Allocated R4 service build |
| 100-1332 | Res 13.3k 0.1% 10ppm thin film | L61375 | C01-2 | 2503 | 1880 | 0 | OK |   |
| 100-1503 | Res 150k 1% 100ppm 0603 | L64279 | C07-5 | 2533 | 125 | 0 | OK |   |
| 100-2491T | Res 2.49k 0.1% 10ppm thin film | L61394 | B09-4 | 2526 | 322 | 128 | OK | Allocated R4 service build |
| 100-2492 | Res 24.9k 1% 100ppm 0603 | L63963 | A04-1 | 2505 | 536 | 0 | OK |   |
| 100-2672 | Res 26.7k 0.1% 10ppm thin film | L61410 | D01-4 | 2503 | 3140 | 0 | OK |   |
| 100-3011 | Res 3.01k 1% 100ppm 0603 | L64020 | C01-6 | 2526 | 120 | 0 | OK |   |
| 100-33R0 | Res 33R 1% 100ppm | L61427 | D07-4 | 2541 | 1358 | 543 | OK | Allocated R4 service build |
| 100-4701 | Res 4.70k 1% 100ppm | L61440 | B09-5 | 2534 | 797 | 0 | OK |   |
| 100-4991T | Res 4.99k 0.1% 10ppm thin film | L61455 | A07-4 | 2530 | 120 | 0 | OK |   |
| 100-4992T | Res 49.9k 0.1% 10ppm thin film | L61461 | B09-2 | 2535 | 1394 | 0 | OK |   |
| 100-49R9 | Res 49.9R 1% 100ppm | L61499 | A07-3 | 2438 | 768 | 0 | OK |   |
| 100-6811 | Res 6.81k 1% 100ppm 0603 | L64299 | C01-4 | 2408 | 239 | 0 | OK |   |
| 100-7501 | Res 7.50k 1% 100ppm 0603 | L63987 | A02-4 | 2306 | 266 | 0 | OK |   |
| 100-R010 | Res 0.010R 1% current sense | L61527 | A05-4 | 2434 | 8 | 0 | OK |   |
| 150-0101 | Cap 100 pF C0G 50 V 5% | L61561 | A02-5 | 2548 | 287 | 0 | OK |   |
| 150-0102 | Cap 1 nF C0G 50 V 1% | L61575 | A09-1 | 2536 | 298 | 0 | OK |   |
| 150-0102 | Cap 1 nF C0G 50 V 1% | L61612 | C07-1 | 2208 | 519 | 0 | OK |   |
| 150-0104 | Cap 100 nF C0G 50 V 1% | L61618 | B03-5 | 2515 | 610 | 0 | OK |   |
| 150-0104 | Cap 100 nF C0G 50 V 1% | L61655 | C01-6 | 2207 | 400 | 0 | OK |   |
| 150-0180 | Cap 18 pF C0G 50 V 5% | L61684 | A01-3 | 2537 | 130 | 0 | OK |   |
| 150-0223 | Cap 22 nF X7R 50 V 5% | L61716 | D02-2 | 2446 | 3900 | 0 | OK |   |
| 150-0471 | Cap 470 pF C0G 50 V 5% 0603 | L64054 | C01-5 | 2441 | 895 | 0 | OK |   |
| 150-1104 | Cap 100 nF X7R 50 V 10% | L61724 | A01-6 | 2548 | 3780 | 0 | OK |   |
| 150-1105 | Cap 1 uF X7R 25 V 10% | L61737 | B06-1 | 2406 | 802 | 0 | OK |   |
| 150-1106 | Cap 10 uF X7R 10 V 10% | L61764 | B04-3 | 2537 | 576 | 0 | OK |   |
| 150-1475 | Cap 4.7 uF X7R 16 V 0805 | L64070 | A07-2 | 2409 | 201 | 0 | OK |   |
| 150-2226 | Cap 22 uF X5R 6.3 V 20% | L61769 | D02-4 | 2415 | 132 | 0 | OK |   |
| 150-2506 | Cap 10 uF X7R 25 V 10% | L61791 | B02-4 | 2502 | 36 | 0 | OK |   |
| 150-9820 | Cap 820 uF 450 V (TX-5) | L64212 | B04-4 | 2514 | 501 | 0 | OK |   |
| 200-0330 | Inductor 33 uH 2 A | L64330 | A07-4 | 2343 | 15 | 0 | OK |   |
| 200-0601 | Ferrite bead 600R@100MHz 1 A | L61809 | B05-3 | 2506 | 140 | 0 | OK |   |
| 200-1000 | Inductor 10 uH 4 A shielded | L61831 | D03-6 | 2537 | 22 | 0 | OK |   |
| 200-2R2 | Inductor 2.2 uH 3 A shielded | L61870 | D08-6 | 2435 | 58 | 23 | OK | Allocated R4 service build |
| 200-9001 | Common-mode choke 1 A | L61898 | A09-3 | 2425 | 55 | 0 | OK |   |
| 300-0055 | Bridge rectifier 2 A | L64110 | B08-2 | 2425 | 25 | 0 | OK |   |
| 300-0099 | Diode, dual low-leakage clamp, NV199 | L61927 | C04-1 | 2512 | 628 | 0 | OK |   |
| 300-0110 | MOSFET, N-ch 30 V logic level | L61960 | C01-4 | 2513 | 878 | 0 | OK |   |
| 300-0120 | ESD array, 4-line | L61963 | C07-1 | 2422 | 227 | 0 | OK |   |
| 300-0140 | Zener 12 V SOD-123 | L64359 | B05-1 | 2522 | 7 | 0 | OK |   |
| 300-0201 | LED green | L61993 | B02-2 | 2405 | 37 | 0 | OK |   |
| 300-0202 | LED red | L61999 | D08-5 | 2417 | 34 | 0 | OK |   |
| 300-0301 | MOSFET, N-ch 40 V 5 mOhm | L62004 | A03-6 | 2535 | 282 | 0 | OK |   |
| 300-0320 | Schottky 40 V 3 A | L62029 | D04-5 | 2502 | 45 | 0 | OK |   |
| 300-0320 | Schottky 40 V 3 A | L62057 | C01-6 | 2134 | 49 | 0 | OK |   |
| 300-0331 | TVS 18 V unidirectional, pack bus | L62098 | B08-5 | 2549 | 91 | 0 | OK |   |
| 300-0410 | TVS 6.5 V bidirectional, low leakage, NV6L5 | L62108 | C03-1 | 2444 | 110 | 0 | OK |   |
| 300-0712 | IGBT module 600 V 75 A (TX-5) | L64145 | A02-6 | 2545 | 25 | 0 | OK |   |
| 320-0090 | Gas discharge tube 90 V | L62144 | B01-3 | 2449 | 321 | 0 | OK |   |
| 330-0015 | Fuse 5 A fast, SMD | L62159 | C09-6 | 2504 | 61 | 0 | OK |   |
| 330-0060 | Fuse 30 A (TX-5) | L64176 | B05-6 | 2340 | 41 | 0 | OK |   |
| 410-0199 | Comparator, dual SOIC-8 | L64349 | B04-1 | 2441 | 18 | 0 | OK |   |
| 410-0210 | Op amp, dual JFET-input precision, NV2810-2 | L62186 | A09-1 | 2438 | 14 | 0 | OK |   |

… (87 more rows in the original file)

## test\_equipment\_register.xlsx

[Open the file](inputs/test_equipment_register.xlsx) · Excel workbook, 11 KB

**Sheet: Instruments**

| Test equipment register, Rillito Geophysical Instruments |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Kept by A. Fields. Printed status 14 April 2026. |   |   |   |   |   |   |
| ID | Item | Specification | Location | Cal due | Status | Note |
| DMM-1 | Digital multimeter, 6.5 digit | 1 year DCV accuracy, % of reading + % of range: 100 mV range 0.0050 + 0.0035; 1 V range 0.0040 + 0.0007; 10 V range 0.0035 + 0.0005. 20% over-range on all | Lab bench 1 | 2026-06-12 | In service |   |
| DMM-2 | Digital multimeter, 6.5 digit | As DMM-1 | Lab shelf | 2025-11-03 | Out of service | Failed ACV at last cal. Repair not ordered |
| DMM-3 | Handheld multimeter | DCV 0.05% + 2 counts, DC current 0.2% + 2 counts | Lab bench 1 | 2026-10-19 | In service |   |
| DMM-4 | Handheld multimeter | DCV 0.05% + 2 counts, DC current 0.2% + 2 counts | Lab bench 2 | 2026-10-19 | In service |   |
| DV-1 | Precision resistive divider, 100:1 | Ratio 0.005%, input 10 kohm, output 100 ohm. 20 V max | Cal cabinet | 2026-11-20 | In service | Bought for the R4 |
| CA-1 | DC calibrator, 5.5 digit | 0.01% when last certified | Storage | 2022-08-14 | Inactive | Output relay sticks |
| VS-1 | DC voltage source, low noise | 0 to +/-12 V, 0.2% setting, drift 5 ppm in 10 min | Lab bench 1 | Not required | In service | Reversing switch on front |
| FG-1 | Function generator, 2 ch, 25 MHz | Amplitude 1%, THD -62 dBc at 1 kHz | Lab bench 1 | 2027-01-15 | In service |   |
| FG-2 | Function generator, 2 ch, 25 MHz | Amplitude 1%, THD -62 dBc at 1 kHz | Lab bench 2 | 2027-01-15 | In service |   |
| DS-9 | Ultra low distortion sine source | 10 Hz to 20 kHz, THD -116 dBc below 5 kHz, 0 to 3 Vrms | Lab shelf | 2026-09-28 | In service |   |
| TC-2 | Thermal chamber, 8 cu ft interior | -40 to +150 C, one 4 in port, 208 V 3-phase | Lab, north wall | 2026-05-29 | In service | Max four R8 (port and airflow) |
| FR-1 | GPS disciplined oscillator | 1PPS within 50 ns of UTC when locked. Antenna input SMA, feeds 5 V to antenna | Rack | 2026-12-04 | In service | Fed straight from roof antenna AN-1 |
| TI-1 | Time interval counter | 100 ps resolution, 1 ns accuracy | Rack | 2026-12-04 | In service |   |
| SC-1 | Oscilloscope, 4 ch, 200 MHz | 3% vertical | Lab bench 1 | 2027-02-10 | In service |   |
| SC-2 | Oscilloscope, 2 ch, 100 MHz | 3% vertical | Lab bench 2 | 2027-02-10 | In service |   |
| SA-1 | Spectrum analyzer, 9 kHz to 3 GHz | Amplitude 1.5 dB | Rack | 2025-06-30 | Cal lapsed | Not used on receivers |
| LT-1 | Pressure decay leak tester | 0 to 5 psi, 0.001 psi resolution | Final assembly | 2026-06-19 | In service |   |
| PS-1 | Bench supply, 0-30 V 3 A | 0.1% + 10 mV | Lab bench 1 | Not required | In service |   |
| PS-2 | Bench supply, 0-30 V 3 A | 0.1% + 10 mV | Lab bench 2 | Not required | In service |   |
| PS-3 | Bench supply, 4 outputs, 0-30 V 1 A each | 0.1% + 10 mV | Chamber cart | Not required | In service | Runs one chamber load |
| PS-4 | Bench supply, 4 outputs, 0-30 V 1 A each | 0.1% + 10 mV | Lab shelf | Not required | In service |   |
| PS-5 | High voltage supply, 1 kV |   | TX bay | Not required | In service | Transmitter work only |
| LD-1 | Electronic load, 150 W | 0.1% | TX bay | 2026-08-22 | In service |   |
| LR-1 | LCR meter, 100 kHz | 0.1% | Incoming inspection | 2026-12-11 | In service |   |
| AN-1 | Roof GPS antenna, active L1 | Net gain 38 dB at antenna, runs on 3.3 to 5 V. 30 m coax to lab, 5 dB loss | Roof / rack | Not required | In service |   |
| MG-1 | Insulation tester, 500 V |   | TX bay | 2026-07-07 | In service |   |
| TL-1 | Torque driver, 0.2 to 2 N m | 3% | Final assembly | 2026-10-01 | In service |   |
| TL-2 | Torque driver, 0.2 to 2 N m | 3% | Final assembly | 2026-10-01 | In service |   |

**Sheet: Fixtures and cables**

| Test fixtures and cables, R8 and R4 |   |   |   |   |   |
|---|---|---|---|---|---|
| ID | Item | Count | Usable | Note | How made |
| TH-210 | Signal harness, R8 under test to bench strip or scan box | 6 | 5 | One with a crushed plug, tagged out | Build here, 1 day each. Parts for one: 2 x 610-0442, 2 x 610-0443, 3 m of 620-0310 |
| TH-212 | Power/data harness, R8 under test to supply and lab network | 6 | 6 |   | Build here, 2 hours each. Parts for one: 1 x 610-0450, 1 x 610-0461, 3 m of 620-0320 |
| SB-4 | Scan box, switches and records four R8 at a time. Own 0.01% reference and 1 kohm terminations inside | 1 | 1 | Lives on the chamber cart | Drawing 900-0214 |
| IF-2 | Lab interface box, 1PPS breakout, four receivers | 4 | 4 |   | Bought |
| TN-1K | Termination plug pair, 1 kohm per leg, one receiver | 2 | 2 |   | Made from 610-0442 plugs, 2025 |
| GC-5 | Coax, SMA to SMA, 5 m, -55 to +105 C | 6 | 6 | 1.5 dB at L1 | Bought |
| CP-8 | Leak test cap set | 2 | 2 |   | Bought |
| TH-160 | Signal harness, R4 (8-pin) | 5 | 5 | Will not mate with R8 | - |

**Sheet: Build tooling**

| Build tooling we own |   |   |   |   |   |
|---|---|---|---|---|---|
| ID | Item | For | Fits revision | Held at | Condition |
| ST-110C | SMT stencil pair | 810-0110 | C | Old Pueblo | Good |
| ST-120B | SMT stencil pair | 810-0120 | B | Old Pueblo | Good |
| ST-130B | SMT stencil pair | 810-0130 | B | Old Pueblo | Good |
| ST-140A | SMT stencil pair | 810-0140 | A | Old Pueblo | Good |
| FX-110 | ICT fixture base | 810-0110 | Any | Old Pueblo | Good |
| PP-110C | ICT probe plate for FX-110 | 810-0110 | C | Old Pueblo | Good. Probes sit on TP1-TP30 |
| FX-120 | ICT fixture with plate | 810-0120 | B | Old Pueblo | Good |
| FX-130 | ICT fixture with plate | 810-0130 | B | Old Pueblo | Good |
| FX-140 | ICT fixture with plate | 810-0140 | A | Old Pueblo | Good |
| MD-200 | Case mold | 750-0200 | - | Catalina Machine &amp; Plate | Good |

**Sheet: Lab services**

| Lab electrical and services |   |   |   |
|---|---|---|---|
| Service | Where | Rating | Status |
| 208 V 3-phase, L21-30 | North wall, position 1 | 30 A | TC-2 |
| 208 V 3-phase, L21-30 | North wall, position 2 | 30 A | Spare |
| 120 V, 5-20R | Benches 1 and 2 | 4 x 20 A circuits | In use, capacity left |
| 120 V, 5-20R | Chamber cart | 20 A | In use |
| 480 V | Not in building | - | Landlord quote declined 2023 |
| Chilled water | Not in building | - | - |
| Compressed air, 90 psi | Final assembly | - | In use |
