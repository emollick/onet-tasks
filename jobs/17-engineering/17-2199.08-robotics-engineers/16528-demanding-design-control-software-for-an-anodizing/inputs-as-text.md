# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## JAB-URS-0417\_RevC\_Line4\_robot\_control.docx

[Open the file](inputs/JAB-URS-0417_RevC_Line4_robot_control.docx) · Word document, 39 KB

User Requirement Specification JAB-URS-0417 Rev C 08-Jul-2026

| **Prepared**                | **Process**        | **Safety**  |
|-----------------------------|--------------------|-------------|
| O. Banks, Plant Engineering | V. Ward, Finishing | T. Lee, EHS |

##### 1 Background

**1.1** Line 4 anodizes brake valve bodies and pipe brackets. The hoist was replaced in April 2026 by one Kestner-Voss RX-210 robot on a floor track. The robot, guarding, tanks and rectifiers are in and will not change under this order.

**1.2** The robot runs on an interim PLC sequence. It is slow and it cannot recover from a stop. This document covers the software that replaces it.

**1.3** The PLC is a fail-safe CPU running the standard and the safety program. Coding will be done in IEC 61131-3 by K. Ramirez's group under a separate order, from the supplier's design.

##### 2 The line

**2.1** Fifteen stations, numbered from the load end. See drawing L4-201. One rack per station. One single anodize cell for Type II (8), two for hard coat (9, 10).

**2.2** Two rack types: VB (valve bodies, hard coat) and PB (pipe brackets, Type II, sealed). Routes and limits are in PS-4410.

**2.3** Load and unload shuttles hold three racks each. Treat load as always having the right rack ready and unload as always having a place.

##### 3 Output

**3.1** 105 racks per 24 hours, two VB to one PB, line full, robot running. Stops are not counted against this figure. The order of racks inside the repeating cycle is the supplier's choice.

**3.2** The line shall be able to start from empty, run down to empty, and run VB only or PB only.

**3.3** PS-4410 times and current densities are qualified and are not open for change.

##### 4 Robot handling

**4.1** Racks move only along the PS-4410 route, or to a holding rinse where PS-4410 allows it.

**4.2** The robot shall hold the rack over every tank, rinse tanks included, for a 30 s drip before moving off. This is to keep drag-out down; pretreatment is close to its aluminum and sulfate limits.

**4.3** Drip time shall be settable for each station from the HMI by the process engineer.

**4.4** No rack shall be left hanging in the air in normal running.

##### 5 Tank times, recipes and records

**5.1** The HMI shall show for each station the rack number, time in and time left.

**5.2** Amber at 80 percent of the maximum time, red at the maximum.

**5.3** When the line is held for any reason the tank timers shall hold with it, and pick up where they left off on restart, so the supervisor can see where things were.

**5.4** For every rack: time in and out of each station, drip, time at full current, amp-minutes, any overrun and what was done about it. Keep for seven years on the plant historian.

**5.5** Recipe changes only by the process engineer login, with a change log.

**5.6** The rack number is read at load and follows the rack to unload.

##### 6 Stops, entry and restart

**6.1** An E-stop takes out robot, shuttles and rectifiers.

**6.2** Gates 1 and 2 are used about six times a day for titration samples and skimming. A visit takes about four minutes.

**6.3** Tank lips and bus are shrouded. Electrical assessment ESA-0412 allows people in the cell with the rectifiers running.

**6.4** After a light curtain or gate stop the cell shall restart on its own as soon as the curtain or gate is clear. Operators are losing racks in the time it takes to walk to the booth.

**6.5** After an E-stop, reset shall be from the HMI in the booth.

**6.6** A supervisor login on the HMI shall be able to bypass the gates and light curtains for up to ten minutes, so that racks can be freed with the robot in automatic.

**6.7** The load and unload openings are 1,100 mm wide and 1,900 mm high. Operators step through them now and then to straighten a rack.

**6.8** After any stop the software shall work out what to do with each rack from the PS-4410 overrun table. No rack shall be lost that could have been saved.

##### 7 Power and communications

**7.1** After a power loss the system shall know which rack is where and how long it has been there.

**7.2** Loss of communication with the robot or a rectifier shall alarm within 2 s and shall not damage work or equipment.

##### 8 Services

**8.1** Software shall respond to loss of hood airflow, chiller, agitation, tank level and plant air. Supplier to propose the response.

##### 9 Acceptance

**9.1** 24-hour run at the 3.1 rate and mix with no PS-4410 limit exceeded.

**9.2** Stop tests at points chosen by JAB, including with a rack in the jaws.

##### Reference documents

| **Document**    | **Subject**                    |
|-----------------|--------------------------------|
| PS-4410 Rev H   | Anodize process sheet          |
| L4-201 Rev B    | Cell layout                    |
| L4-IO-001 Rev 4 | Control I/O list, as installed |
| FN-L4-07 Rev 2  | Robot to PLC interface         |
| 7730-C          | Rectifier control interface    |
| NCR-26-0233     | Line stop of 19 June           |

##### Revisions

| **Rev** | **Date**    | **Change**                                       |
|---------|-------------|--------------------------------------------------|
| A       | 12-May-2026 | First issue                                      |
| B       | 02-Jun-2026 | Section 8 added, 3.1 raised from 96 to 105 racks |
| C       | 08-Jul-2026 | 6.4 to 6.8 added after the 19 June stop          |

## L4-201\_RevB\_cell\_layout.pdf

[Open the file](inputs/L4-201_RevB_cell_layout.pdf) · PDF, 31 KB

```
LOAD
1
0.0
CLEAN
2
1.4
RINSE 1
3
2.8
ETCH
4
4.1
RINSE 2
5
5.4
DEOX
6
6.7
RINSE 3
7
8.0
ANODIZE
TYPE II
8
9.5
HARD
ANOD A
9
11.1
HARD
ANOD B
10
12.7
RINSE 4
11
14.1
HOT
SEAL
12
15.4
DI
RINSE
13
16.8
DRYER
14
18.4
UNLOAD
15
20.2
station centers, m from station 1
RX-210 FLOOR TRACK
ROBOT
BL-401
opening 1,100 W x 1,900 H
BL-402
opening 1,100 W x 1,900 H
LOAD
SHUTTLE
UNLOAD
SHUTTLE
GATE 1
GS-411
GATE 2
GS-412
SB-411, SB-414
SB-412, SB-415
SB-413
ES-402
ES-403
ES-404
CONTROL BOOTH
HMI, SB-401, SB-403,
ES-401
ROBOT
CABINET
RECTIFIERS RC-1  RC-2  RC-3
FUME HOOD DUCT AND SCRUBBER
DRYER CABINET 3.2 m HIGH,
FLOOR TO HOOD, SOLID SIDES
23,400 fence to fence
NOTES
1. Fence 2.0 m high, welded mesh, solid sheet to 1.2 m along tanks 4 to 12.
2. Tank lips 1.1 m above floor. Walkway behind tanks 0.6 m.
3. Gates have guard locking and an escape handle inside.
4. Dimensions in mm unless shown. Station centers in m.
JEFFERSON AIR BRAKE COMPANY, WATERTOWN, NY
LINE 4 ANODIZE ROBOT CELL - PLAN
DWG L4-201   REV B   30-MAR-2026   DRAWN: KV FIELD   SCALE 1:75 ON D
PLAN VIEW
```

## L4-IO-001\_Rev4\_IO\_list.xlsx

[Open the file](inputs/L4-IO-001_Rev4_IO_list.xlsx) · Excel workbook, 12 KB

**Sheet: IO**

| JAB LINE 4 - CONTROL I/O LIST   L4-IO-001 REV 4   22-APR-2026   as installed |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Tag | Type | Address | Description | Station | State | Supply | Remarks |
| PX-201 | DI | I10.0 | Rack present, Load stand | 1 | 1 = rack seated | 24V-A |   |
| PX-202 | DI | I10.1 | Rack present, Alkaline clean (non-etch) | 2 | 1 = rack seated | 24V-A |   |
| PX-203 | DI | I10.2 | Rack present, Rinse 1 | 3 | 1 = rack seated | 24V-A |   |
| PX-204 | DI | I10.3 | Rack present, Caustic etch | 4 | 1 = rack seated | 24V-A |   |
| PX-205 | DI | I10.4 | Rack present, Rinse 2 | 5 | 1 = rack seated | 24V-A |   |
| PX-206 | DI | I10.5 | Rack present, Deoxidize | 6 | 1 = rack seated | 24V-A |   |
| PX-207 | DI | I10.6 | Rack present, Rinse 3 | 7 | 1 = rack seated | 24V-A |   |
| PX-208 | DI | I10.7 | Rack present, Anodize Type II | 8 | 1 = rack seated | 24V-A |   |
| PX-209 | DI | I11.0 | Rack present, Hard anodize A | 9 | 1 = rack seated | 24V-A |   |
| PX-210 | DI | I11.1 | Rack present, Hard anodize B | 10 | 1 = rack seated | 24V-A |   |
| PX-211 | DI | I11.2 | Rack present, Rinse 4 | 11 | 1 = rack seated | 24V-A |   |
| PX-212 | DI | I11.3 | Rack present, Hot DI seal | 12 | 1 = rack seated | 24V-A |   |
| PX-213 | DI | I11.4 | Rack present, DI rinse | 13 | 1 = rack seated | 24V-A |   |
| PX-214 | DI | I11.5 | Rack present, Dryer | 14 | 1 = rack seated | 24V-A |   |
| PX-215 | DI | I11.6 | Rack present, Unload stand | 15 | 1 = rack seated | 24V-A |   |
| KZ-1 | DI | I11.7 | RC-1 zero current relay, hardwired | 8 | 1 = below 5 A for 8 s | 24V-A |   |
| KC-1 | DI | I12.0 | RC-1 contact check OK, hardwired | 8 | 1 = OK | 24V-A |   |
| KF-1 | DI | I12.1 | RC-1 rectifier fault | 8 | 0 = fault | 24V-A |   |
| KZ-2 | DI | I12.2 | RC-2 zero current relay, hardwired | 9 | 1 = below 5 A for 8 s | 24V-A |   |
| KC-2 | DI | I12.3 | RC-2 contact check OK, hardwired | 9 | 1 = OK | 24V-A |   |
| KF-2 | DI | I12.4 | RC-2 rectifier fault | 9 | 0 = fault | 24V-A |   |
| KZ-3 | DI | I12.5 | RC-3 zero current relay, hardwired | 10 | 1 = below 5 A for 8 s | 24V-A |   |
| KC-3 | DI | I12.6 | RC-3 contact check OK, hardwired | 10 | 1 = OK | 24V-A |   |
| KF-3 | DI | I12.7 | RC-3 rectifier fault | 10 | 0 = fault | 24V-A |   |
| FS-501 | DI | I13.0 | Anodize hood airflow switch | 8-10 | 1 = flow | 24V-A | Trip 11,500 cfm |
| FS-502 | DI | I13.1 | Etch/deox hood airflow switch | 4, 6 | 1 = flow | 24V-A |   |
| ZS-301C | DI | I13.2 | Rack gripper jaws closed | robot | 1 = closed on rack spine | 24V-A |   |
| ZS-301O | DI | I13.3 | Rack gripper jaws open | robot | 1 = open | 24V-A |   |
| PX-301 | DI | I13.4 | Rack in jaws | robot | 1 = rack | 24V-A |   |
| PS-301 | DI | I13.5 | Gripper air pressure | robot | 1 = above 75 psi | 24V-A |   |
| PS-101 | DI | I13.6 | Plant air pressure |   | 1 = above 80 psi | 24V-A |   |
| LS-202 | DI | I13.7 | Level low, Alkaline clean (non-etch) | 2 | 0 = low | 24V-A |   |
| LS-204 | DI | I14.0 | Level low, Caustic etch | 4 | 0 = low | 24V-A |   |
| LS-206 | DI | I14.1 | Level low, Deoxidize | 6 | 0 = low | 24V-A |   |
| LS-208 | DI | I14.2 | Level low, Anodize Type II | 8 | 0 = low | 24V-A |   |
| LS-209 | DI | I14.3 | Level low, Hard anodize A | 9 | 0 = low | 24V-A |   |
| LS-210 | DI | I14.4 | Level low, Hard anodize B | 10 | 0 = low | 24V-A |   |
| LS-212 | DI | I14.5 | Level low, Hot DI seal | 12 | 0 = low | 24V-A |   |
| SH-101A | DI | I14.6 | Load shuttle, rack ready | 1 | 1 = ready | 24V-A | Holds 3 |
| SH-115A | DI | I14.7 | Unload shuttle, place free | 15 | 1 = free | 24V-A | Holds 3 |
| SB-401 | DI | I15.0 | Reset pushbutton, booth panel | booth | 1 = pressed | 24V-A |   |
| SB-403 | DI | I15.1 | Start/continue pushbutton, booth panel | booth | 1 = pressed | 24V-A |   |
| UPS-1 | DI | I15.2 | UPS on battery |   | 1 = on battery | 24V-A | PLC, HMI and switches, 20 min |
| YV-301 | DO | Q10.0 | Rack gripper, 5/2 single solenoid, spring return | robot | 1 = jaws clamp; 0 = jaws open | 24V-S2 | Clamps on rack spine, no mechanical latch |
| KE-1 | DO | Q10.1 | RC-1 enable, hardwired | 8 | 1 = rectifier may run | 24V-S2 |   |
| KE-2 | DO | Q10.2 | RC-2 enable, hardwired | 9 | 1 = rectifier may run | 24V-S2 |   |
| KE-3 | DO | Q10.3 | RC-3 enable, hardwired | 10 | 1 = rectifier may run | 24V-S2 |   |
| KM-202 | DO | Q10.4 | Clean heater contactor | 2 | 1 = run | 24V-A |   |
| KM-204 | DO | Q10.5 | Etch heater/cooler contactor | 4 | 1 = run | 24V-A |   |
| KM-206 | DO | Q10.6 | Deox heater contactor | 6 | 1 = run | 24V-A |   |
| KM-212 | DO | Q10.7 | Seal heater contactor | 12 | 1 = run | 24V-A |   |
| KM-214 | DO | Q11.0 | Dryer blower and heat contactor | 14 | 1 = run | 24V-A |   |
| YA-208 | DO | Q11.1 | Air agitation, Anodize Type II | 8 | 1 = on | 24V-A |   |
| YA-209 | DO | Q11.2 | Air agitation, Hard anodize A | 9 | 1 = on | 24V-A |   |
| YA-210 | DO | Q11.3 | Air agitation, Hard anodize B | 10 | 1 = on | 24V-A |   |
| LV-203 | DO | Q11.4 | Make-up water, Rinse 1 | 3 | 1 = open | 24V-A |   |
| LV-205 | DO | Q11.5 | Make-up water, Rinse 2 | 5 | 1 = open | 24V-A |   |
| LV-207 | DO | Q11.6 | Make-up water, Rinse 3 | 7 | 1 = open | 24V-A |   |

… (47 more rows in the original file)

**Sheet: Supplies**

| 24 V SUPPLIES |   |   |   |
|---|---|---|---|
| Bus | Fed from | Switched by | Dead when |
| 24V-A | PS-01 / UPS-1 | not switched | never, short of total loss |
| 24V-S1 | PS-02 | K11 | any protective stop or E-stop |
| 24V-S2 | PS-02 | K12 | any E-stop |

**Sheet: Revisions**

| Rev | Date | By | Change |
|---|---|---|---|
| 1 | 09-Feb-2026 | KV field | First issue |
| 2 | 03-Mar-2026 | KV field | Station 13 analyzer added |
| 3 | 30-Mar-2026 | KV field | Reset and entry request buttons added at gates and unload |
| 4 | 22-Apr-2026 | KV field | As installed. Site test complete 17-Apr, E-stop test done with robot empty |

## L4\_event\_log\_2026-06-19.csv

[Open the file](inputs/L4_event_log_2026-06-19.csv) · CSV table, 17 KB

| time | source | tag | event | rack | station | value |
|---|---|---|---|---|---|---|
| 2026-06-19 13:23:25.0 | PLC | TRACK | STATION STATUS AT EXPORT START | VB-2208 | 2 |   |
| 2026-06-19 13:23:25.0 | PLC | TRACK | STATION STATUS AT EXPORT START | - | 3 |   |
| 2026-06-19 13:23:25.0 | PLC | TRACK | STATION STATUS AT EXPORT START | - | 4 |   |
| 2026-06-19 13:23:25.0 | PLC | TRACK | STATION STATUS AT EXPORT START | PB-0859 | 5 |   |
| 2026-06-19 13:23:25.0 | PLC | TRACK | STATION STATUS AT EXPORT START | - | 6 |   |
| 2026-06-19 13:23:25.0 | PLC | TRACK | STATION STATUS AT EXPORT START | - | 7 |   |
| 2026-06-19 13:23:25.0 | PLC | TRACK | STATION STATUS AT EXPORT START | PB-0858 | 8 |   |
| 2026-06-19 13:23:25.0 | PLC | TRACK | STATION STATUS AT EXPORT START | VB-2206 | 9 |   |
| 2026-06-19 13:23:25.0 | PLC | TRACK | STATION STATUS AT EXPORT START | VB-2207 | 10 |   |
| 2026-06-19 13:23:25.0 | PLC | TRACK | STATION STATUS AT EXPORT START | - | 11 |   |
| 2026-06-19 13:23:25.0 | PLC | TRACK | STATION STATUS AT EXPORT START | - | 12 |   |
| 2026-06-19 13:23:25.0 | PLC | TRACK | STATION STATUS AT EXPORT START | - | 13 |   |
| 2026-06-19 13:23:25.0 | PLC | TRACK | STATION STATUS AT EXPORT START | VB-2205 | 14 |   |
| 2026-06-19 13:23:52.6 | TREND | TT-202 | TEMPERATURE |   | 2 | 140.7 F |
| 2026-06-19 13:23:55.2 | TREND | TT-204 | TEMPERATURE |   | 4 | 130.7 F |
| 2026-06-19 13:23:57.8 | TREND | TT-206 | TEMPERATURE |   | 6 | 78.3 F |
| 2026-06-19 13:24:00.4 | TREND | TT-208 | TEMPERATURE |   | 8 | 70.2 F |
| 2026-06-19 13:24:01.7 | TREND | TT-209 | TEMPERATURE |   | 9 | 32.0 F |
| 2026-06-19 13:24:03.0 | TREND | TT-210 | TEMPERATURE |   | 10 | 32.2 F |
| 2026-06-19 13:24:05.6 | TREND | TT-212 | TEMPERATURE |   | 12 | 204.6 F |
| 2026-06-19 13:24:08.2 | TREND | TT-214 | TEMPERATURE |   | 14 | 161.0 F |
| 2026-06-19 13:24:08.6 | ROBOT | JOB 203 | LIFT START | VB-2208 | 2 |   |
| 2026-06-19 13:24:09.7 | RFID | RF-101 | RACK ID READ | VB-2209 | 1 | VALVE BODY x12 |
| 2026-06-19 13:24:41.4 | ROBOT | JOB 203 | RACK DOWN | VB-2208 | 3 |   |
| 2026-06-19 13:24:53.7 | ROBOT | JOB 102 | LIFT START | VB-2209 | 1 |   |
| 2026-06-19 13:25:16.5 | ROBOT | JOB 102 | RACK DOWN | VB-2209 | 2 |   |
| 2026-06-19 13:25:32.2 | ROBOT | JOB 811 | LIFT START | PB-0858 | 8 |   |
| 2026-06-19 13:25:50.0 | TREND | CT-213 | DI CONDUCTIVITY |   | 13 | 7.8 uS/cm |
| 2026-06-19 13:25:52.0 | TREND | FT-501 | HOOD AIRFLOW |   |   | 14175 cfm |
| 2026-06-19 13:26:08.5 | ROBOT | JOB 811 | RACK DOWN | PB-0858 | 11 |   |
| 2026-06-19 13:26:24.5 | ROBOT | JOB 506 | LIFT START | PB-0859 | 5 |   |
| 2026-06-19 13:26:57.1 | ROBOT | JOB 506 | RACK DOWN | PB-0859 | 6 |   |
| 2026-06-19 13:27:15.0 | ROBOT | JOB 1415 | LIFT START | VB-2205 | 14 |   |
| 2026-06-19 13:27:38.2 | ROBOT | JOB 1415 | RACK DOWN | VB-2205 | 15 |   |
| 2026-06-19 13:27:59.7 | ROBOT | JOB 304 | LIFT START | VB-2208 | 3 |   |
| 2026-06-19 13:28:10.0 | PLC | P-209 | CHILLER PUMP A RUNNING |   | 9 |   |
| 2026-06-19 13:28:32.3 | ROBOT | JOB 304 | RACK DOWN | VB-2208 | 4 |   |
| 2026-06-19 13:28:52.6 | TREND | TT-202 | TEMPERATURE |   | 2 | 141.1 F |
| 2026-06-19 13:28:55.2 | TREND | TT-204 | TEMPERATURE |   | 4 | 131.7 F |
| 2026-06-19 13:28:57.8 | TREND | TT-206 | TEMPERATURE |   | 6 | 77.4 F |
| 2026-06-19 13:29:00.4 | TREND | TT-208 | TEMPERATURE |   | 8 | 69.6 F |
| 2026-06-19 13:29:01.7 | TREND | TT-209 | TEMPERATURE |   | 9 | 31.1 F |
| 2026-06-19 13:29:03.0 | TREND | TT-210 | TEMPERATURE |   | 10 | 31.7 F |
| 2026-06-19 13:29:05.6 | TREND | TT-212 | TEMPERATURE |   | 12 | 204.8 F |
| 2026-06-19 13:29:08.2 | TREND | TT-214 | TEMPERATURE |   | 14 | 158.4 F |
| 2026-06-19 13:29:17.3 | ROBOT | JOB 405 | LIFT START | VB-2208 | 4 |   |
| 2026-06-19 13:29:47.9 | ROBOT | JOB 405 | RACK DOWN | VB-2208 | 5 |   |
| 2026-06-19 13:30:41.2 | ROBOT | JOB 203 | LIFT START | VB-2209 | 2 |   |
| 2026-06-19 13:31:14.0 | ROBOT | JOB 203 | RACK DOWN | VB-2209 | 3 |   |
| 2026-06-19 13:31:27.0 | ROBOT | JOB 607 | LIFT START | PB-0859 | 6 |   |
| 2026-06-19 13:31:59.6 | ROBOT | JOB 607 | RACK DOWN | PB-0859 | 7 |   |
| 2026-06-19 13:32:00.0 | PLC | LV-203 | RINSE 1 MAKE-UP OPEN |   | 3 |   |
| 2026-06-19 13:32:11.8 | ROBOT | JOB 506 | LIFT START | VB-2208 | 5 |   |
| 2026-06-19 13:32:44.4 | ROBOT | JOB 506 | RACK DOWN | VB-2208 | 6 |   |
| 2026-06-19 13:32:57.4 | ROBOT | JOB 304 | LIFT START | VB-2209 | 3 |   |
| 2026-06-19 13:33:29.0 | PLC | LV-203 | RINSE 1 MAKE-UP CLOSED |   | 3 |   |
| 2026-06-19 13:33:30.0 | ROBOT | JOB 304 | RACK DOWN | VB-2209 | 4 |   |
| 2026-06-19 13:33:52.6 | TREND | TT-202 | TEMPERATURE |   | 2 | 140.3 F |
| 2026-06-19 13:33:55.2 | TREND | TT-204 | TEMPERATURE |   | 4 | 131.3 F |

… (225 more rows in the original file)

## L4\_robot\_move\_times\_r3.csv

[Open the file](inputs/L4_robot_move_times_r3.csv) · CSV table, 7 KB

| # Line 4 robot RX-210/floor track - move times from offline simulation, run 3, 11-May-2026, checked on the machine 14-May (within 0.2 s) |   |   |   |
|---|---|---|---|
| # LOADED = rack clear of the liquid at FROM to rack stopped over TO, includes settle. EMPTY = jaws clear at FROM to jaws lined up at TO. |   |   |   |
| # Fixed elements are the same at every station. Drip time is extra and is sent with each job. |   |   |   |
| element | from\_st | to\_st | seconds |
| ENGAGE |   |   | 4.0 |
| LIFT |   |   | 10.0 |
| LOWER |   |   | 9.0 |
| RELEASE |   |   | 5.0 |
| LOADED | 1 | 2 | 3.8 |
| LOADED | 1 | 3 | 5.3 |
| LOADED | 1 | 4 | 6.8 |
| LOADED | 1 | 5 | 8.2 |
| LOADED | 1 | 6 | 9.6 |
| LOADED | 1 | 7 | 11.1 |
| LOADED | 1 | 8 | 12.8 |
| LOADED | 1 | 9 | 14.5 |
| LOADED | 1 | 10 | 16.3 |
| LOADED | 1 | 11 | 17.9 |
| LOADED | 1 | 12 | 19.3 |
| LOADED | 1 | 13 | 20.9 |
| LOADED | 1 | 14 | 22.6 |
| LOADED | 1 | 15 | 24.6 |
| LOADED | 2 | 1 | 3.8 |
| LOADED | 2 | 3 | 3.8 |
| LOADED | 2 | 4 | 5.2 |
| LOADED | 2 | 5 | 6.6 |
| LOADED | 2 | 6 | 8.1 |
| LOADED | 2 | 7 | 9.5 |
| LOADED | 2 | 8 | 11.2 |
| LOADED | 2 | 9 | 13.0 |
| LOADED | 2 | 10 | 14.8 |
| LOADED | 2 | 11 | 16.3 |
| LOADED | 2 | 12 | 17.8 |
| LOADED | 2 | 13 | 19.3 |
| LOADED | 2 | 14 | 21.1 |
| LOADED | 2 | 15 | 23.1 |
| LOADED | 3 | 1 | 5.3 |
| LOADED | 3 | 2 | 3.8 |
| LOADED | 3 | 4 | 3.6 |
| LOADED | 3 | 5 | 5.1 |
| LOADED | 3 | 6 | 6.5 |
| LOADED | 3 | 7 | 8.0 |
| LOADED | 3 | 8 | 9.6 |
| LOADED | 3 | 9 | 11.4 |
| LOADED | 3 | 10 | 13.2 |
| LOADED | 3 | 11 | 14.8 |
| LOADED | 3 | 12 | 16.2 |
| LOADED | 3 | 13 | 17.8 |
| LOADED | 3 | 14 | 19.5 |
| LOADED | 3 | 15 | 21.5 |
| LOADED | 4 | 1 | 6.8 |
| LOADED | 4 | 2 | 5.2 |
| LOADED | 4 | 3 | 3.6 |
| LOADED | 4 | 5 | 3.6 |
| LOADED | 4 | 6 | 5.1 |
| LOADED | 4 | 7 | 6.5 |
| LOADED | 4 | 8 | 8.2 |
| LOADED | 4 | 9 | 10.0 |
| LOADED | 4 | 10 | 11.8 |
| LOADED | 4 | 11 | 13.3 |

… (368 more rows in the original file)

## NCR-26-0233\_Line4\_stop\_19-Jun.docx

[Open the file](inputs/NCR-26-0233_Line4_stop_19-Jun.docx) · Word document, 37 KB

#### Nonconformance Report NCR-26-0233

| **Raised by** | **Date**    | **Area**       |
|---------------|-------------|----------------|
| V. Ward       | 23-Jun-2026 | Line 4 anodize |

**What happened**

Friday 19 June, second shift. A cart was left through the unload light curtain at 14:20:10. The robot was empty, at the etch tank, and stopped. The interim sequence cut the rectifiers, as it does on any stop. The cart was moved and the booth reset was pressed at 14:24:40. The sequence carried on from where it was. Operator 14 stopped it again at 14:28:49 and the racks were walked out by hand with the pendant.

**Racks in process and what became of them**

| **Rack** | **Where at the stop** | **Found**                          | **Disposition**   | **Cost, \$** |
|----------|-----------------------|------------------------------------|-------------------|--------------|
| VB-2211  | Etch                  | Bores 0.002 to 0.003 over          | Scrap             | 6,240        |
| VB-2210  | Deoxidize             | Light stain                        | Used after visual | 0            |
| PB-0860  | Rinse 3               | Coating failed bend adhesion       | Strip and recoat  | 640          |
| VB-2208  | Hard anodize A        | 0.0017 in. but chalky              | Strip and recoat  | 1,150        |
| VB-2209  | Hard anodize B        | 0.0014 in., current lost at 28 min | Strip and recoat  | 1,150        |
| PB-0859  | Rinse 4               | OK                                 | Used              | 0            |
|          |                       |                                    | Total             | 9,180        |

**Remarks**

Third stop this quarter with losses. The earlier two were gate openings and the robot was empty both times. Controls to be dealt with under the Line 4 software order. Log export attached to the NCR (L4_event_log_2026-06-19.csv, PLC clock).

## PS-4410\_RevH\_anodize\_process\_sheet.xlsx

[Open the file](inputs/PS-4410_RevH_anodize_process_sheet.xlsx) · Excel workbook, 13 KB

**Sheet: VB hard coat**

| JEFFERSON AIR BRAKE COMPANY - WATERTOWN PLANT |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| PROCESS SHEET PS-4410 REV H   HARD COAT, VALVE BODIES |   |   |   |   |   |   |   |
| Part family VB-36xx brake control valve bodies, 6061-T6, 12 per rack.  MIL-PRF-8625 Type III Class 1, 0.0018 +/- 0.0003 in.  Not sealed (wear surface). |   |   |   |   |   |   |   |
| Owner: V. Ward, Finishing.   Effective 02-Mar-2026.   Qualified by QR-1187. Changes to time, current density or temperature need requalification. |   |   |   |   |   |   |   |
| Op | Station | Step | Bath | Temp | Min time | Max time | Remarks |
| 10 | 2 | Alkaline clean (non-etch) | Cleaner C-14, 6-8 oz/gal | 135-145 F | 5:00 | 10:00 |   |
| 20 | 3 | Rinse 1 | City water, counterflow from Rinse 2 | ambient | 1:00 | 5:00 |   |
| 30 | 4 | Caustic etch | NaOH 5-7 oz/gal, dissolved Al &lt; 12 oz/gal | 128-134 F | 0:45 | 1:10 | Rack must move. Stock loss about 0.0004 in/min a side. |
| 40 | 5 | Rinse 2 | City water, counterflow from Rinse 3 | ambient | 1:00 | 3:00 |   |
| 50 | 6 | Deoxidize | Nitric/ferric deox, 12-15% v/v | 75-82 F | 2:00 | 5:00 |   |
| 60 | 7 | Rinse 3 | City water | ambient | 1:00 | 6:00 |   |
| 70 | 9 or 10 | Hard anodize A or B (same recipe) | Sulfuric 180-220 g/L | 30-33 F | 36:00 at full current, 36 ASF | see note 2 | Time at full current. Ramps are not counted. |
| 80 | 11 | Rinse 4 | City water | ambient | 2:00 | 15:00 |   |
| 90 | 13 | DI rinse | DI &lt; 20 uS/cm | ambient | 1:00 | 6:00 |   |
| 100 | 14 | Dryer | HEPA air | 150-165 F | 8:00 | 20:00 | Part under 110 F at unload |

**Sheet: PB Type II**

| JEFFERSON AIR BRAKE COMPANY - WATERTOWN PLANT |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| PROCESS SHEET PS-4410 REV H   TYPE II, PIPE BRACKETS |   |   |   |   |   |   |   |
| Part family PB-11xx pipe brackets, 6061-T6, 40 per rack.  MIL-PRF-8625 Type II Class 1, 0.0005 in min.  Sealed. |   |   |   |   |   |   |   |
| Owner: V. Ward, Finishing.   Effective 02-Mar-2026.   Qualified by QR-1187. Changes to time, current density or temperature need requalification. |   |   |   |   |   |   |   |
| Op | Station | Step | Bath | Temp | Min time | Max time | Remarks |
| 10 | 2 | Alkaline clean (non-etch) | Cleaner C-14, 6-8 oz/gal | 135-145 F | 5:00 | 10:00 |   |
| 20 | 3 | Rinse 1 | City water, counterflow from Rinse 2 | ambient | 1:00 | 5:00 |   |
| 30 | 4 | Caustic etch | NaOH 5-7 oz/gal, dissolved Al &lt; 12 oz/gal | 128-134 F | 2:00 | 2:30 | Rack must move. Stock loss about 0.0004 in/min a side. |
| 40 | 5 | Rinse 2 | City water, counterflow from Rinse 3 | ambient | 1:00 | 3:00 |   |
| 50 | 6 | Deoxidize | Nitric/ferric deox, 12-15% v/v | 75-82 F | 2:00 | 5:00 |   |
| 60 | 7 | Rinse 3 | City water | ambient | 1:00 | 6:00 |   |
| 70 | 8 | Anodize Type II | Sulfuric 165-200 g/L | 68-72 F | 30:00 at full current, 15 ASF | see note 2 | Time at full current. Ramps are not counted. |
| 80 | 11 | Rinse 4 | City water | ambient | 2:00 | 15:00 |   |
| 90 | 12 | Hot DI seal | DI, pH 5.8-6.2 | 200-208 F | 15:00 | 20:00 |   |
| 100 | 13 | DI rinse | DI &lt; 20 uS/cm | ambient | 1:00 | 6:00 |   |
| 110 | 14 | Dryer | HEPA air | 150-165 F | 8:00 | 20:00 | Part under 110 F at unload |

**Sheet: Transfers**

| PS-4410 REV H   TRANSFERS (both recipes) |   |   |   |   |
|---|---|---|---|---|
| Time out of solution runs from start of lift to rack fully down in the next station. Includes drip. |   |   |   |   |
| From station | Step | Max time out of solution, s | Min drip over tank, s | Reason for the max |
| 2 | Alkaline clean (non-etch) | 60 | 10 | Cleaner dries on |
| 3 | Rinse 1 | 60 | 5 | Water break |
| 4 | Caustic etch | 35 | 8 | Etch keeps working in the film and runs; streaks on machined faces |
| 5 | Rinse 2 | 60 | 5 |   |
| 6 | Deoxidize | 45 | 10 | Deox stain |
| 7 | Rinse 3 | 60 | 5 | Fresh oxide |
| 8 | Anodize Type II | 60 | 10 | Acid bleed-out at rack contacts |
| 9 | Hard anodize A | 60 | 10 | Acid bleed-out at rack contacts |
| 10 | Hard anodize B | 60 | 10 | Acid bleed-out at rack contacts |
| 11 | Rinse 4 | 60 | 5 |   |
| 12 | Hot DI seal | 60 | 10 | Water spots |
| 13 | DI rinse | 90 | 10 | Water spots |
| 14 | Dryer | none | 0 |   |

**Sheet: Overruns**

| PS-4410 REV H   WHAT TO DO WITH A RACK THAT RAN OVER |   |   |   |   |
|---|---|---|---|---|
| Station | Step | Family | If the rack has been in | Then |
| 2 | Clean | VB, PB | over 10:00 | No harm. Carry on. |
| 3 | Rinse 1 | VB, PB | over 5:00 | No harm. Carry on. |
| 4 | Etch | VB | over 1:10, up to 1:45 | Hold at unload for bore check. |
| 4 | Etch | VB | over 1:45 | Scrap. Bores out of size, cannot be recovered. |
| 4 | Etch | PB | over 2:30, up to 4:00 | Carry on, visual at unload. |
| 4 | Etch | PB | over 4:00 | Scrap. |
| 5 | Rinse 2 | VB, PB | over 3:00 | No harm to the metal. Counts against the Rinse 3 limit, see note 5. |
| 6 | Deox | VB, PB | over 5:00, up to 8:00 | Carry on, visual at unload. |
| 6 | Deox | VB, PB | over 8:00 | Scrap. Pitting. |
| 7 | Rinse 3 | VB, PB | over 6:00 | Do not anodize. Back to Deox 1:00 to 2:00, Rinse 3 again for the normal time, then anodize. |
| 8,9,10 | Anodize | VB, PB | over 3:00 after current zero | Coating attacked by the bath. Strip and recoat. |
| 8,9,10 | Anodize | VB, PB | current lost part way, off up to 3:00 | Ramp again and finish the remaining time at full current. |
| 8,9,10 | Anodize | VB, PB | current lost part way, off over 3:00 | Strip and recoat. |
| 11 | Rinse 4 | VB, PB | over 15:00 | No harm. Carry on. |
| 12 | Seal | PB | over 20:00 | Wipe smut at unload. |
| 13 | DI rinse | VB, PB | over 6:00 | No harm. Carry on. |
| 14 | Dryer | VB, PB | over 20:00 | No harm. |
| Cost of a lost rack (standard cost, 2026) |   |   |   |   |
| Family |   | Scrap | Strip and recoat |   |
| VB rack | 12 bodies | 6240 | 1150 |   |
| PB rack | 40 brackets | 2180 | 640 |   |

**Sheet: Notes**

| PS-4410 REV H   NOTES |   |
|---|---|
| 1 | Times in a tank run from rack fully down to start of lift. Min and max are both limits. |
| 2 | Anodize: the rack comes out only at zero current, and no later than 3:00 after the current reaches zero. |
| 3 | Either hard anodize cell may be used for any VB rack. The Type II cell is never used for VB, the hard cells are never used for PB (bath temperature). |
| 4 | One rack per station, always. |
| 5 | Holding rinse. If Rinse 3 is occupied, a rack leaving Deox may go to Rinse 2 or Rinse 1 instead (same water, counterflow). It then counts as being in Rinse 3: 1:00 min, and the 6:00 max runs from the first rinse after Deox. From there it goes straight to anodize. |
| 6 | Rinses 1, 2 and 3 are for work that has not been anodized. Anodized work goes to Rinse 4 and nowhere else. DI rinse is only for racks that have been through Rinse 4. |
| 7 | A rack marked scrap is still carried out through a free rinse and unloaded wet. |
| 8 | Any VB or PB rack given a second deox is written on the traveler. |

**Sheet: Drag-out**

| DRAG-OUT TRIAL 14-JAN-2026, VB RACK, mL of bath carried to the next tank |   |   |   |   |   |
|---|---|---|---|---|---|
| From station | Step | 5 s drip | 10 s drip | 20 s drip | 30 s drip |
| 2 | Clean | 610 | 430 | 290 | 240 |
| 4 | Etch | 680 | 470 | 320 | 260 |
| 6 | Deox | 590 | 410 | 270 | 225 |
| 8 | Type II (PB rack) | 820 | 560 | 370 | 300 |
| 9, 10 | Hard anodize | 740 | 520 | 340 | 280 |
| 12 | Seal (PB rack) | 560 | 400 | 280 | 235 |
| Rinse tanks not measured. What comes off over a rinse tank is rinse water. |   |   |   |   |   |
| Trial by V. Ward / pretreatment. Discharge permit limits are on aluminum and sulfate. |   |   |   |   |   |

## RX-210\_PLC\_interface\_Line4.pdf

[Open the file](inputs/RX-210_PLC_interface_Line4.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Kestner-Voss Industrial Systems   Field note FN-L4-07 Rev 2   20-Apr-2026
Page 1
RX-210 robot on floor track: PLC interface, JAB Line 4
Describes the robot side as left on site. The robot program contains one job for every legal station-to-station move.
It has no knowledge of tanks, times, recipes or racks. All of that is for the PLC.
1. Jobs
A job is: go to FROM, engage, lift, drip, travel, lower at TO, release. The job number is FROM x 100 + TO, so 911 is
hard cell A to Rinse 4. Element times are in L4_robot_move_times_r3.csv. The only parameter is DRIP, 0 to 60 s in
1 s steps. A drip may be changed until the lift ends.
Once JOB_BUSY is on, FROM and TO cannot be changed. The robot carries one rack and has no place to park
one. A PLC that wants the robot somewhere early can send a MOVE_EMPTY to any station.
Word / bit
Direction
Behavior
JOB_NO, DRIP, JOB_ID
PLC to robot
JOB_ID is any 16-bit number the PLC likes
JOB_START
PLC to robot
Rising edge takes the job
JOB_BUSY
Robot to PLC
On from JOB_START until RELEASE is finished
JOB_DONE
Robot to PLC
Turns on when RELEASE is finished. Stays on until the next job goes
busy, typically 200 to 400 ms after JOB_START
JOB_ID_ECHO
Robot to PLC
JOB_ID of the job last accepted
PHASE
Robot to PLC
0 idle, 1 to FROM, 2 engage, 3 lift, 4 drip, 5 travel, 6 lower, 7 release
AT_STATION
Robot to PLC
Station the arm is lined up with, 0 between stations
HEARTBEAT
Both ways
Counts up every 100 ms
CONTINUE
PLC to robot
Rising edge resumes a held job
2. Gripper
The jaws are worked from the PLC output YV-301, not from the robot controller. The robot asks for clamp and open
in PHASE 2 and 7 and waits for the jaw switches.
3. Stops
Stop
From
What the robot does
To run again
Protective stop
PROFIsafe bit, from
the safety PLC
Stop category 2. Halts on path in about
0.6 s, drives live, standstill monitored.
Keeps hold of the job.
The robot does not latch this stop.
It is ready 5.0 s after the bit
clears, and moves on CONTINUE
or a new JOB_START.
Emergency stop
PROFIsafe bit, from
the safety PLC
Stop category 1. Halts on path, then
drives off and brakes on.
Reset, drives on, then path regain
at 250 mm/s, then CONTINUE.
PLC hold
HOLD bit, standard
PROFINET
Same motion as a protective stop. Not
safety rated.
CONTINUE
4. Modes
AUTO: full speed, PLC in charge. T1: hand-held pendant, 250 mm/s limit, three-position enabling device, jaws
worked from pendant through the PLC. The mode switch is keyed and is on the robot cabinet outside Gate 1.
5. Loss of PROFINET
If the standard PROFINET connection drops and PROFIsafe is still healthy, the robot finishes the job it is on and
then waits. Status words in the PLC stay at their last values. If PROFIsafe drops the robot makes a protective stop.

--- page 2 of 2 ---
Kestner-Voss Industrial Systems   Field note FN-L4-07 Rev 2   20-Apr-2026
Page 2
6. State at handover
An interim PLC sequence was left running so that JAB could use the line. It steps through a fixed list. To be
replaced by the final control software.
```

## Rectifier\_control\_interface\_DVR-series.pdf

[Open the file](inputs/Rectifier_control_interface_DVR-series.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Dunmore Rectifier Co.   Control interface, DVR-series   Doc 7730-C
Page 1
DVR-series rectifiers: control interface
Section 4 of the manual, with the settings for Jefferson Air Brake Line 4 as commissioned 08-Apr-2026. Units: RC-1
(s/n 24117), RC-2 (s/n 24118), RC-3 (s/n 24119).
4.1 Ratings and duty
Unit
Tank
Output
Feeder
RC-1
Station 8, Type II
0-24 V, 2,000 A
FDR-6
RC-2
Station 9, hard A
0-90 V, 3,000 A
FDR-7
RC-3
Station 10, hard B
0-90 V, 3,000 A
FDR-7
RC-2 and RC-3 share feeder FDR-7. Do not start the ramp on one while the other is ramping up. Both may run at
setpoint together.
4.2 Normal run
The run starts when the rack is seated in the saddle. All times below are fixed in the unit and cannot be shortened
from the PLC.
Step
What happens
RC-1
RC-2, RC-3
1
Contact check. Low-voltage test of rack to saddle
10 s
10 s
2
Ramp up, 0 to setpoint
60 s
165 s
3
Hold at setpoint. Length set by the PLC
per recipe
per recipe
4
Ramp down to zero, started by PLC command RAMP_DOWN
30 s
30 s
5
Zero current relay closes. Output must stay under 5 A for 8 s first
8 s
8 s
Moving a rack in or out with current flowing draws an arc at the saddle. It burns the part and the contact and can
ignite hydrogen at the bath surface.
4.3 Network data (Modbus TCP through gateway GW-7)
Register
Name
Notes
40001
SETPOINT_A
Written by PLC
40002
COMMAND
1 RUN, 2 RAMP_DOWN, 3 FAULT RESET
40011
OUTPUT_A
Refreshed every 2 s
40012
OUTPUT_V
Refreshed every 2 s
40013
STATE
0 idle, 1 contact check, 2 ramp, 3 hold, 4 ramp down, 9 fault
40014
AMP_MIN
Amp-minutes since RUN. Lost if control power is cycled
40020
GW_COUNT
Counts up once a second while the gateway is talking to the unit
If the network master is lost the unit keeps running at its last setpoint. There is no internal time limit on the hold. If
the gateway loses the unit it keeps answering the PLC with the last values it read, and GW_COUNT stops.

--- page 2 of 2 ---
Dunmore Rectifier Co.   Control interface, DVR-series   Doc 7730-C
Page 2
4.4 Hardwired signals
Signal
Direction
Notes
ENABLE
PLC to unit
Must be on to run. Removing it opens the output contactor at once; current is
zero in under 0.5 s. There is no ramp.
ZERO CURRENT
Unit to PLC
Dry relay driven by its own shunt. Independent of the network and of the unit
processor. Closed only when output is proven under 5 A for 8 s. Opens on loss of
control power.
CONTACT OK
Unit to PLC
Dry relay
FAULT
Unit to PLC
Dry relay, opens on fault
4.5 Restart on a part-coated rack
Allowed. The unit always starts again at step 1 with the full contact check and ramp. Whether the coating will take it
is a process matter; see the finisher's process sheet.
4.6 Faults
Code
Meaning
Output
11
Contact check failed
never started
14
Overcurrent
contactor open
17
Phase loss
contactor open
21
SCR over-temperature
ramps down
22
Cooling water flow
ramps down
30
Arc detected
contactor open
```
