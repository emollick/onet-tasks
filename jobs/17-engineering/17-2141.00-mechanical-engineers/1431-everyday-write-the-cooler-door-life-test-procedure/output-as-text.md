# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DS-1187\_RevA\_CL-30\_Door\_Life\_Data\_Sheets.xlsx

[Open the file](output/DS-1187_RevA_CL-30_Door_Life_Data_Sheets.xlsx) · Excel workbook, 136 KB

**Sheet: Index**

| Lindqvist-Barton Refrigeration Group  \|  DS-1187 Rev A  \|  CL-30 door life test, procedure TP-1187 Rev A |   |   |   |   |
|---|---|---|---|---|
| DS-1187 Rev A: Data sheets for the CL-30 reach-in door life test |   |   |   |   |
| Use with TP-1187 Rev A. Yellow cells are for entries, grey cells are worked out by the sheet. Formula cells are locked without a password. Save the file in the lab server folder TP-1187 after every session. |   |   |   |   |
| Test result now |   | OPEN: test not complete, no failures so far |   |   |
| Station | Door serial | Part no. | Lot | Status |
| A1 | CL30-P-0011 | 30-71842-02 Rev D | P-0726 | OPEN |
| A2 | CL30-P-0012 | 30-71842-02 Rev D | P-0726 | OPEN |
| A3 | CL30-P-0013 | 30-71842-02 Rev D | P-0726 | OPEN |
| B1 | CL30-P-0014 | 30-71842-02 Rev D | P-0726 | OPEN |
| B2 | CL30-P-0016 | 30-71842-02 Rev D | P-0726 | OPEN |
| B3 | CL30-P-0017 | 30-71842-02 Rev D | P-0726 | OPEN |
| Sheet | Use |   |   | When |
| 1 Setup | Check-in, installation, closer setting, rig settings |   |   | 08 to 10 SEP 2026 |
| 2-0 | First readings: full inspection to PRD-4410 Part 4, 4.2, at 0 cycles |   |   | 10 SEP |
| 2-30k | 10% of design life: full inspection to PRD-4410 Part 4, 4.2, at 30,000 cycles |   |   | 15 SEP |
| 2-150k | 50% of design life: full inspection to PRD-4410 Part 4, 4.2, at 150,000 cycles |   |   | 28 SEP |
| 2-300k | 100% of design life: full inspection to PRD-4410 Part 4, 4.2, at 300,000 cycles |   |   | 15 OCT |
| 2-400k | Between design life and end: full inspection to PRD-4410 Part 4, 4.2, at 400,000 cycles |   |   | 27 OCT |
| 2-500k | Between design life and end: full inspection to PRD-4410 Part 4, 4.2, at 500,000 cycles |   |   | 09 NOV |
| 2-575k | End of test: full inspection to PRD-4410 Part 4, 4.2, at 575,000 cycles |   |   | 16 NOV |
| 3 Daily | Daily checks and progress against plan |   |   | Every working day |
| 4 Stops | Every unplanned stop and every door failure |   |   | As they happen |
| 5 Service | Rig service |   |   | Every 100,000 cycles |
| 6 Holds | Hold-point signatures |   |   | At each hold |
| 7 Summary | Door results and test result |   |   | Read only |
| 8 Trends | Readings against cycles for each door |   |   | Read only |
| Limits | Limits and constants behind the formulas |   |   | Enter actual start time once |
| Instruments | Issued instruments and calibration dates |   |   | Add swaps |

**Sheet: 1 Setup**

| Lindqvist-Barton Refrigeration Group  \|  DS-1187 Rev A  \|  CL-30 door life test, procedure TP-1187 Rev A |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sheet 1: Check-in, installation and rig settings |   |   |   |   |   |   |   |   |   |   |   |
| Fill in from top to bottom while working through TP-1187 section 8 and section 9.2. Yellow cells are for entries. |   |   |   |   |   |   |   |   |   |   |   |
| Step | A. Receiving and check-in | Unit | Limit or setting | Asset no. | A1<br>CL30-P-0011 | A2<br>CL30-P-0012 | A3<br>CL30-P-0013 | B1<br>CL30-P-0014 | B2<br>CL30-P-0016 | B3<br>CL30-P-0017 | Remarks |
| 8.1 | Serial label on top edge matches this column; part 30-71842-02 Rev D, lot P-0726 | Yes / No | Yes |   |   |   |   |   |   |   |   |
| 8.1 | No shipping damage: glass, gasket, handle, hinges, heater lead | Yes / No | Yes |   |   |   |   |   |   |   |   |
| 8.1 | Date checked in | date |   |   |   |   |   |   |   |   |   |
| 8.1 | Initials |   |   |   |   |   |   |   |   |   |   |
| Step | B. Case opening and hanging | Unit | Limit or setting | Asset no. | A1<br>CL30-P-0011 | A2<br>CL30-P-0012 | A3<br>CL30-P-0013 | B1<br>CL30-P-0014 | B2<br>CL30-P-0016 | B3<br>CL30-P-0017 | Remarks |
| 8.2 | Case opening diagonal 1 | in. |   | VL-0315 |   |   |   |   |   |   |   |
| 8.2 | Case opening diagonal 2 | in. |   |   |   |   |   |   |   |   |   |
| 8.2 | Square |   | differ 0.125 max |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| 8.2 | Plumb error over height of opening | in. | 0.0625 max | VL-0318 |   |   |   |   |   |   |   |
| 8.2 | Plumb |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| 8.3 | Eight hinge screws tightened | Yes / No | 60 ± 5 in·lbf | VL-0203 |   |   |   |   |   |   |   |
| 8.3 | Two handle screws tightened | Yes / No | 25 ± 3 in·lbf | VL-0204 |   |   |   |   |   |   |   |
| 8.3 | Gap, hinge side | in. |   | VL-0309 |   |   |   |   |   |   |   |
| 8.3 | Gap, latch side | in. |   |   |   |   |   |   |   |   |   |
| 8.3 | Gaps equal |   | differ 0.0625 max |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| 8.3 | Ground strap fitted, bare metal both ends | Yes / No | Yes |   |   |   |   |   |   |   |   |
| 8.3 | Heater lead plugged in, 3 in. service loop, clear of hinge arm from 0° to 90° | Yes / No | Yes |   |   |   |   |   |   |   |   |
| Step | C. Closer setting (once only) | Unit | Limit or setting | Asset no. | A1<br>CL30-P-0011 | A2<br>CL30-P-0012 | A3<br>CL30-P-0013 | B1<br>CL30-P-0014 | B2<br>CL30-P-0016 | B3<br>CL30-P-0017 | Remarks |
| 8.3 | Force at handle creeping closed at 5°, 1 | lbf |   | VL-0114 |   |   |   |   |   |   |   |
| 8.3 | Force at handle creeping closed at 5°, 2 | lbf |   |   |   |   |   |   |   |   |   |
| 8.3 | Force at handle creeping closed at 5°, 3 | lbf |   |   |   |   |   |   |   |   |   |
| 8.3 | Closer torque, door closed = average × 27.50 − 1.75 | in·lbf | 45 ± 4 |   |   |   |   |   |   |   |   |
| 8.3 | Closer torque as set |   | 41 to 49 |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| 8.3 | Adjuster set screw tightened | Yes / No | 15 ± 2 in·lbf | VL-0204 |   |   |   |   |   |   |   |
| 8.4 | Gasket seated and door closed, left from | date, time |   |   |   |   |   |   |   |   |   |
| 8.4 | Seal may be checked from | date, time | 12 hours later |   |   |   |   |   |   |   |   |
| 8.3, 8.4 | Initials of the people who hung and set the door |   |   |   |   |   |   |   |   |   |   |
| Step | D. Rig checks with doors, after first readings | Unit | Limit or setting | Asset no. | A1<br>CL30-P-0011 | A2<br>CL30-P-0012 | A3<br>CL30-P-0013 | B1<br>CL30-P-0014 | B2<br>CL30-P-0016 | B3<br>CL30-P-0017 | Remarks |
| 9.2 | Strap slack, door closed, cylinder out | in. | 1/4 to 3/4 | VL-0315 |   |   |   |   |   |   |   |
| 9.2 | Static strap pull, door blocked shut, 45 psi | lbf | 14.5 to 16.0 | VL-0140 |   |   |   |   |   |   |   |
| 9.2 | Static strap pull |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| 9.2 | Opening time, type A, from rig log | s | 1.5 ± 0.2 | VL-0416 |   |   |   |   |   |   |   |
| 9.2 | Opening time, type B, from rig log | s | 2.0 ± 0.2 |   |   |   |   |   |   |   |   |
| 9.2 | Opening times |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| 9.2 | Highest strap pull while cycling, twenty cycles | lbf | 20 max | VL-0140 |   |   |   |   |   |   |   |
| 9.2 | Handle force limit, PRD 4.4(d) |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| 9.2 | Both type B cycles: strap slack, door rests in hold-open until Y4, hinge stop not hit | Yes / No | Yes |   |   |   |   |   |   |   |   |
| 9.2 | Heater current | A | 0.80 to 1.01 | VL-0415 |   |   |   |   |   |   |   |
| 9.2 | Heater supply voltage at the station | V AC | 110 to 120 | VL-0402 |   |   |   |   |   |   |   |
| 9.2 | Heater supply |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| 9.2 | Setup cycles run before counter was zeroed | cycles | 50 max |   |   |   |   |   |   |   |   |
| 9.2 | Initials and date |   |   |   |   |   |   |   |   |   |   |
| Step | E. Controller and regulator settings | Unit | Required | As set | Check | Meaning |   |   |   |   |   |
| 8.5 | N\_TARGET | cycles | 575000 |   | OPEN | Rig stops for good |   |   |   |   |   |
| 8.5 | N\_STOP 1 | cycles | 30000 |   | OPEN | Inspection |   |   |   |   |   |
| 8.5 | N\_STOP 2 | cycles | 100000 |   | OPEN | Rig service |   |   |   |   |   |
| 8.5 | N\_STOP 3 | cycles | 150000 |   | OPEN | Inspection |   |   |   |   |   |
| 8.5 | N\_STOP 4 | cycles | 200000 |   | OPEN | Rig service |   |   |   |   |   |
| 8.5 | N\_STOP 5 | cycles | 300000 |   | OPEN | Inspection and rig service |   |   |   |   |   |
| 8.5 | N\_STOP 6 | cycles | 400000 |   | OPEN | Inspection and rig service |   |   |   |   |   |
| 8.5 | N\_STOP 7 | cycles | 500000 |   | OPEN | Inspection and rig service |   |   |   |   |   |
| 8.5 | N\_STOP 8 to 12 | cycles | 9999999 |   | OPEN | Not used |   |   |   |   |   |
| 8.5 | MIX |   | 9A+1B |   | OPEN | Nine shopping, then one stocking |   |   |   |   |   |
| 8.5 | T\_OPEN\_A | s | 1.5 |   | OPEN | Start of pull to S2 |   |   |   |   |   |
| 8.5 | T\_OPEN\_B | s | 2 |   | OPEN | Start of pull to S3 |   |   |   |   |   |
| 8.5 | T\_HOLD\_A | s | 1 |   | OPEN | S2 to strap release |   |   |   |   |   |

… (12 more rows in the original file)

**Sheet: 2-0**

| Lindqvist-Barton Refrigeration Group  \|  DS-1187 Rev A  \|  CL-30 door life test, procedure TP-1187 Rev A |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sheet 2-0: First readings, 0 counted cycles |   |   |   |   |   |   |   |   |   |   |   |   |
| Yellow cells are for readings. Grey cells are worked out by the sheet. Take the strap off the handle before any reading. OPEN means a reading, date, count or initials is still missing. Methods: TP-1187 steps 9.1.5 to 9.1.24. |   |   |   |   |   |   |   |   |   |   |   |   |
| Req. | Reading | Unit | Limit | Instrument asset no. | Cal. on reading date | A1<br>CL30-P-0011 | A2<br>CL30-P-0012 | A3<br>CL30-P-0013 | B1<br>CL30-P-0014 | B2<br>CL30-P-0016 | B3<br>CL30-P-0017 | Remarks |
|   | Door still on test? |   |   |   |   | ON | ON | ON | ON | ON | ON |   |
|   | Station counter at this inspection | cycles | 0 |   |   |   |   |   |   |   |   |   |
|   | Count check |   |   |   |   |   |   |   |   |   |   |   |
|   | Date of readings | date |   |   |   |   |   |   |   |   |   |   |
|   | Initials of person taking readings |   |   |   |   |   |   |   |   |   |   |   |
| D-06 | Dial reading at latch-side bottom corner, REF face set to 0.500 | in. | this − first ≤ 0.125 | VL-0301 |   |   |   |   |   |   |   |   |
| D-06 | Drop since first reading | in. | 0.125 max |   |   |   |   |   |   |   |   |   |
| D-06 | Door sag |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-07 | Shim station H1: does the 0.005 in. shim enter? | Yes / No | No | VL-0312 |   |   |   |   |   |   |   |   |
| D-07 | Shim station H2: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station H3: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station H4: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station L1: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station L2: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station L3: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station L4: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station T1: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station T2: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station B1: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station B2: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Gasket seal |   | No at all 12 |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-08 | Heater resistance at hinge plug, breaker off | ohm | 121.6 to 134.4 | VL-0402 |   |   |   |   |   |   |   |   |
| D-08 | Heater interruptions longer than 0.1 s since last inspection, cause in the door | number | 0 | VL-0415 |   |   |   |   |   |   |   |   |
| D-08 | Anti-sweat heater circuit |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-09 | Ground bond, door frame to case, four-wire | milliohm | 100 max | VL-0406 |   |   |   |   |   |   |   |   |
| D-09 | Ground bond |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-01 | Opening force, pull 1 (closed 60 s or longer first) | lbf |   | VL-0118 |   |   |   |   |   |   |   |   |
| D-01 | Opening force, pull 2 (closed 60 s or longer first) | lbf |   |   |   |   |   |   |   |   |   |   |
| D-01 | Opening force, pull 3 (closed 60 s or longer first) | lbf |   |   |   |   |   |   |   |   |   |   |
| D-01 | Average | lbf | 10.0 max |   |   |   |   |   |   |   |   |   |
| D-01 | Force to open |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-02 | Force at handle creeping closed at 5°, 1 | lbf |   | VL-0114 |   |   |   |   |   |   |   |   |
| D-02 | Force at handle creeping closed at 5°, 2 | lbf |   |   |   |   |   |   |   |   |   |   |
| D-02 | Force at handle creeping closed at 5°, 3 | lbf |   |   |   |   |   |   |   |   |   |   |
| D-02 | Closing torque = average force × 27.50 in. | in·lbf | 35 min |   |   |   |   |   |   |   |   |   |
| D-02 | Closing torque at 5° |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-03 | Closing time from 70°, release 1 | s | 1.2 to 4.0 each | VL-0420 |   |   |   |   |   |   |   |   |
| D-03 | Closing time from 70°, release 2 | s | 1.2 to 4.0 each |   |   |   |   |   |   |   |   |   |
| D-03 | Closing time from 70°, release 3 | s | 1.2 to 4.0 each |   |   |   |   |   |   |   |   |   |
| D-03 | Within 0.2 s of a limit? Film and re-read (step 9.1.18) |   |   |   |   |   |   |   |   |   |   |   |
| D-03 | Closing time |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-04 | Closes and seals unaided from 10°, release 1 | Yes / No | Yes | VL-0320 |   |   |   |   |   |   |   |   |
| D-04 | Closes and seals unaided from 10°, release 2 | Yes / No | Yes |   |   |   |   |   |   |   |   |   |
| D-04 | Closes and seals unaided from 10°, release 3 | Yes / No | Yes |   |   |   |   |   |   |   |   |   |
| D-04 | Closing from 10° |   | 3 of 3 |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-05 | Stays in hold-open 60 s unaided | Yes / No | Yes | VL-0420 |   |   |   |   |   |   |   |   |
| D-05 | Gap, door face to 90° line at handle center (+ more open, − less open) | in. | ± 1.44 | VL-0309 |   |   |   |   |   |   |   |   |
| D-05 | Hold-open angle | ° | 87 to 93 |   |   |   |   |   |   |   |   |   |
| D-05 | Release force toward closed, peak, 1 | lbf |   | VL-0114 |   |   |   |   |   |   |   |   |
| D-05 | Release force toward closed, peak, 2 | lbf |   |   |   |   |   |   |   |   |   |   |
| D-05 | Release force toward closed, peak, 3 | lbf |   |   |   |   |   |   |   |   |   |   |
| D-05 | Average | lbf | 2.0 to 6.0 |   |   |   |   |   |   |   |   |   |
| D-05 | Hold-open |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-10 | Any part cracked or broken? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-10 | Any part detached or loose? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-10 | Gasket torn? | Yes / No | No |   |   |   |   |   |   |   |   |   |

… (4 more rows in the original file)

**Sheet: 2-30k**

| Lindqvist-Barton Refrigeration Group  \|  DS-1187 Rev A  \|  CL-30 door life test, procedure TP-1187 Rev A |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sheet 2-30k: 10% of design life, 30,000 cycles |   |   |   |   |   |   |   |   |   |   |   |   |
| Yellow cells are for readings. Grey cells are worked out by the sheet. Take the strap off the handle before any reading. OPEN means a reading, date, count or initials is still missing. Methods: TP-1187 steps 9.1.5 to 9.1.24. |   |   |   |   |   |   |   |   |   |   |   |   |
| Req. | Reading | Unit | Limit | Instrument asset no. | Cal. on reading date | A1<br>CL30-P-0011 | A2<br>CL30-P-0012 | A3<br>CL30-P-0013 | B1<br>CL30-P-0014 | B2<br>CL30-P-0016 | B3<br>CL30-P-0017 | Remarks |
|   | Door still on test? |   |   |   |   | ON | ON | ON | ON | ON | ON |   |
|   | Station counter at this inspection | cycles | 30,000 or more |   |   |   |   |   |   |   |   |   |
|   | Count check |   |   |   |   |   |   |   |   |   |   |   |
|   | Date of readings | date |   |   |   |   |   |   |   |   |   |   |
|   | Initials of person taking readings |   |   |   |   |   |   |   |   |   |   |   |
| D-06 | Dial reading at latch-side bottom corner, REF face set to 0.500 | in. | this − first ≤ 0.125 | VL-0301 |   |   |   |   |   |   |   |   |
| D-06 | Drop since first reading | in. | 0.125 max |   |   |   |   |   |   |   |   |   |
| D-06 | Door sag |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-07 | Shim station H1: does the 0.005 in. shim enter? | Yes / No | No | VL-0312 |   |   |   |   |   |   |   |   |
| D-07 | Shim station H2: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station H3: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station H4: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station L1: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station L2: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station L3: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station L4: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station T1: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station T2: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station B1: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station B2: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Gasket seal |   | No at all 12 |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-08 | Heater resistance at hinge plug, breaker off | ohm | 121.6 to 134.4 | VL-0402 |   |   |   |   |   |   |   |   |
| D-08 | Heater interruptions longer than 0.1 s since last inspection, cause in the door | number | 0 | VL-0415 |   |   |   |   |   |   |   |   |
| D-08 | Anti-sweat heater circuit |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-09 | Ground bond, door frame to case, four-wire | milliohm | 100 max | VL-0406 |   |   |   |   |   |   |   |   |
| D-09 | Ground bond |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-01 | Opening force, pull 1 (closed 60 s or longer first) | lbf |   | VL-0118 |   |   |   |   |   |   |   |   |
| D-01 | Opening force, pull 2 (closed 60 s or longer first) | lbf |   |   |   |   |   |   |   |   |   |   |
| D-01 | Opening force, pull 3 (closed 60 s or longer first) | lbf |   |   |   |   |   |   |   |   |   |   |
| D-01 | Average | lbf | 10.0 max |   |   |   |   |   |   |   |   |   |
| D-01 | Force to open |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-02 | Force at handle creeping closed at 5°, 1 | lbf |   | VL-0114 |   |   |   |   |   |   |   |   |
| D-02 | Force at handle creeping closed at 5°, 2 | lbf |   |   |   |   |   |   |   |   |   |   |
| D-02 | Force at handle creeping closed at 5°, 3 | lbf |   |   |   |   |   |   |   |   |   |   |
| D-02 | Closing torque = average force × 27.50 in. | in·lbf | 35 min |   |   |   |   |   |   |   |   |   |
| D-02 | Closing torque at 5° |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-03 | Closing time from 70°, release 1 | s | 1.2 to 4.0 each | VL-0420 |   |   |   |   |   |   |   |   |
| D-03 | Closing time from 70°, release 2 | s | 1.2 to 4.0 each |   |   |   |   |   |   |   |   |   |
| D-03 | Closing time from 70°, release 3 | s | 1.2 to 4.0 each |   |   |   |   |   |   |   |   |   |
| D-03 | Within 0.2 s of a limit? Film and re-read (step 9.1.18) |   |   |   |   |   |   |   |   |   |   |   |
| D-03 | Closing time |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-04 | Closes and seals unaided from 10°, release 1 | Yes / No | Yes | VL-0320 |   |   |   |   |   |   |   |   |
| D-04 | Closes and seals unaided from 10°, release 2 | Yes / No | Yes |   |   |   |   |   |   |   |   |   |
| D-04 | Closes and seals unaided from 10°, release 3 | Yes / No | Yes |   |   |   |   |   |   |   |   |   |
| D-04 | Closing from 10° |   | 3 of 3 |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-05 | Stays in hold-open 60 s unaided | Yes / No | Yes | VL-0420 |   |   |   |   |   |   |   |   |
| D-05 | Gap, door face to 90° line at handle center (+ more open, − less open) | in. | ± 1.44 | VL-0309 |   |   |   |   |   |   |   |   |
| D-05 | Hold-open angle | ° | 87 to 93 |   |   |   |   |   |   |   |   |   |
| D-05 | Release force toward closed, peak, 1 | lbf |   | VL-0114 |   |   |   |   |   |   |   |   |
| D-05 | Release force toward closed, peak, 2 | lbf |   |   |   |   |   |   |   |   |   |   |
| D-05 | Release force toward closed, peak, 3 | lbf |   |   |   |   |   |   |   |   |   |   |
| D-05 | Average | lbf | 2.0 to 6.0 |   |   |   |   |   |   |   |   |   |
| D-05 | Hold-open |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-10 | Any part cracked or broken? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-10 | Any part detached or loose? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-10 | Gasket torn? | Yes / No | No |   |   |   |   |   |   |   |   |   |

… (6 more rows in the original file)

**Sheet: 2-150k**

| Lindqvist-Barton Refrigeration Group  \|  DS-1187 Rev A  \|  CL-30 door life test, procedure TP-1187 Rev A |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sheet 2-150k: 50% of design life, 150,000 cycles |   |   |   |   |   |   |   |   |   |   |   |   |
| Yellow cells are for readings. Grey cells are worked out by the sheet. Take the strap off the handle before any reading. OPEN means a reading, date, count or initials is still missing. Methods: TP-1187 steps 9.1.5 to 9.1.24. |   |   |   |   |   |   |   |   |   |   |   |   |
| Req. | Reading | Unit | Limit | Instrument asset no. | Cal. on reading date | A1<br>CL30-P-0011 | A2<br>CL30-P-0012 | A3<br>CL30-P-0013 | B1<br>CL30-P-0014 | B2<br>CL30-P-0016 | B3<br>CL30-P-0017 | Remarks |
|   | Door still on test? |   |   |   |   | ON | ON | ON | ON | ON | ON |   |
|   | Station counter at this inspection | cycles | 150,000 or more |   |   |   |   |   |   |   |   |   |
|   | Count check |   |   |   |   |   |   |   |   |   |   |   |
|   | Date of readings | date |   |   |   |   |   |   |   |   |   |   |
|   | Initials of person taking readings |   |   |   |   |   |   |   |   |   |   |   |
| D-06 | Dial reading at latch-side bottom corner, REF face set to 0.500 | in. | this − first ≤ 0.125 | VL-0301 |   |   |   |   |   |   |   |   |
| D-06 | Drop since first reading | in. | 0.125 max |   |   |   |   |   |   |   |   |   |
| D-06 | Door sag |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-07 | Shim station H1: does the 0.005 in. shim enter? | Yes / No | No | VL-0312 |   |   |   |   |   |   |   |   |
| D-07 | Shim station H2: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station H3: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station H4: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station L1: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station L2: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station L3: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station L4: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station T1: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station T2: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station B1: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station B2: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Gasket seal |   | No at all 12 |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-08 | Heater resistance at hinge plug, breaker off | ohm | 121.6 to 134.4 | VL-0402 |   |   |   |   |   |   |   |   |
| D-08 | Heater interruptions longer than 0.1 s since last inspection, cause in the door | number | 0 | VL-0415 |   |   |   |   |   |   |   |   |
| D-08 | Anti-sweat heater circuit |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-09 | Ground bond, door frame to case, four-wire | milliohm | 100 max | VL-0406 |   |   |   |   |   |   |   |   |
| D-09 | Ground bond |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-01 | Opening force, pull 1 (closed 60 s or longer first) | lbf |   | VL-0118 |   |   |   |   |   |   |   |   |
| D-01 | Opening force, pull 2 (closed 60 s or longer first) | lbf |   |   |   |   |   |   |   |   |   |   |
| D-01 | Opening force, pull 3 (closed 60 s or longer first) | lbf |   |   |   |   |   |   |   |   |   |   |
| D-01 | Average | lbf | 10.0 max |   |   |   |   |   |   |   |   |   |
| D-01 | Force to open |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-02 | Force at handle creeping closed at 5°, 1 | lbf |   | VL-0114 |   |   |   |   |   |   |   |   |
| D-02 | Force at handle creeping closed at 5°, 2 | lbf |   |   |   |   |   |   |   |   |   |   |
| D-02 | Force at handle creeping closed at 5°, 3 | lbf |   |   |   |   |   |   |   |   |   |   |
| D-02 | Closing torque = average force × 27.50 in. | in·lbf | 35 min |   |   |   |   |   |   |   |   |   |
| D-02 | Closing torque at 5° |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-03 | Closing time from 70°, release 1 | s | 1.2 to 4.0 each | VL-0420 |   |   |   |   |   |   |   |   |
| D-03 | Closing time from 70°, release 2 | s | 1.2 to 4.0 each |   |   |   |   |   |   |   |   |   |
| D-03 | Closing time from 70°, release 3 | s | 1.2 to 4.0 each |   |   |   |   |   |   |   |   |   |
| D-03 | Within 0.2 s of a limit? Film and re-read (step 9.1.18) |   |   |   |   |   |   |   |   |   |   |   |
| D-03 | Closing time |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-04 | Closes and seals unaided from 10°, release 1 | Yes / No | Yes | VL-0320 |   |   |   |   |   |   |   |   |
| D-04 | Closes and seals unaided from 10°, release 2 | Yes / No | Yes |   |   |   |   |   |   |   |   |   |
| D-04 | Closes and seals unaided from 10°, release 3 | Yes / No | Yes |   |   |   |   |   |   |   |   |   |
| D-04 | Closing from 10° |   | 3 of 3 |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-05 | Stays in hold-open 60 s unaided | Yes / No | Yes | VL-0420 |   |   |   |   |   |   |   |   |
| D-05 | Gap, door face to 90° line at handle center (+ more open, − less open) | in. | ± 1.44 | VL-0309 |   |   |   |   |   |   |   |   |
| D-05 | Hold-open angle | ° | 87 to 93 |   |   |   |   |   |   |   |   |   |
| D-05 | Release force toward closed, peak, 1 | lbf |   | VL-0114 |   |   |   |   |   |   |   |   |
| D-05 | Release force toward closed, peak, 2 | lbf |   |   |   |   |   |   |   |   |   |   |
| D-05 | Release force toward closed, peak, 3 | lbf |   |   |   |   |   |   |   |   |   |   |
| D-05 | Average | lbf | 2.0 to 6.0 |   |   |   |   |   |   |   |   |   |
| D-05 | Hold-open |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-10 | Any part cracked or broken? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-10 | Any part detached or loose? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-10 | Gasket torn? | Yes / No | No |   |   |   |   |   |   |   |   |   |

… (6 more rows in the original file)

**Sheet: 2-300k**

| Lindqvist-Barton Refrigeration Group  \|  DS-1187 Rev A  \|  CL-30 door life test, procedure TP-1187 Rev A |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sheet 2-300k: 100% of design life, 300,000 cycles |   |   |   |   |   |   |   |   |   |   |   |   |
| Yellow cells are for readings. Grey cells are worked out by the sheet. Take the strap off the handle before any reading. OPEN means a reading, date, count or initials is still missing. Methods: TP-1187 steps 9.1.5 to 9.1.24. |   |   |   |   |   |   |   |   |   |   |   |   |
| Req. | Reading | Unit | Limit | Instrument asset no. | Cal. on reading date | A1<br>CL30-P-0011 | A2<br>CL30-P-0012 | A3<br>CL30-P-0013 | B1<br>CL30-P-0014 | B2<br>CL30-P-0016 | B3<br>CL30-P-0017 | Remarks |
|   | Door still on test? |   |   |   |   | ON | ON | ON | ON | ON | ON |   |
|   | Station counter at this inspection | cycles | 300,000 or more |   |   |   |   |   |   |   |   |   |
|   | Count check |   |   |   |   |   |   |   |   |   |   |   |
|   | Date of readings | date |   |   |   |   |   |   |   |   |   |   |
|   | Initials of person taking readings |   |   |   |   |   |   |   |   |   |   |   |
| D-06 | Dial reading at latch-side bottom corner, REF face set to 0.500 | in. | this − first ≤ 0.125 | VL-0301 |   |   |   |   |   |   |   |   |
| D-06 | Drop since first reading | in. | 0.125 max |   |   |   |   |   |   |   |   |   |
| D-06 | Door sag |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-07 | Shim station H1: does the 0.005 in. shim enter? | Yes / No | No | VL-0312 |   |   |   |   |   |   |   |   |
| D-07 | Shim station H2: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station H3: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station H4: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station L1: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station L2: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station L3: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station L4: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station T1: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station T2: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station B1: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station B2: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Gasket seal |   | No at all 12 |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-08 | Heater resistance at hinge plug, breaker off | ohm | 121.6 to 134.4 | VL-0402 |   |   |   |   |   |   |   |   |
| D-08 | Heater interruptions longer than 0.1 s since last inspection, cause in the door | number | 0 | VL-0415 |   |   |   |   |   |   |   |   |
| D-08 | Anti-sweat heater circuit |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-09 | Ground bond, door frame to case, four-wire | milliohm | 100 max | VL-0406 |   |   |   |   |   |   |   |   |
| D-09 | Ground bond |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-01 | Opening force, pull 1 (closed 60 s or longer first) | lbf |   | VL-0118 |   |   |   |   |   |   |   |   |
| D-01 | Opening force, pull 2 (closed 60 s or longer first) | lbf |   |   |   |   |   |   |   |   |   |   |
| D-01 | Opening force, pull 3 (closed 60 s or longer first) | lbf |   |   |   |   |   |   |   |   |   |   |
| D-01 | Average | lbf | 10.0 max |   |   |   |   |   |   |   |   |   |
| D-01 | Force to open |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-02 | Force at handle creeping closed at 5°, 1 | lbf |   | VL-0114 |   |   |   |   |   |   |   |   |
| D-02 | Force at handle creeping closed at 5°, 2 | lbf |   |   |   |   |   |   |   |   |   |   |
| D-02 | Force at handle creeping closed at 5°, 3 | lbf |   |   |   |   |   |   |   |   |   |   |
| D-02 | Closing torque = average force × 27.50 in. | in·lbf | 35 min |   |   |   |   |   |   |   |   |   |
| D-02 | Closing torque at 5° |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-03 | Closing time from 70°, release 1 | s | 1.2 to 4.0 each | VL-0420 |   |   |   |   |   |   |   |   |
| D-03 | Closing time from 70°, release 2 | s | 1.2 to 4.0 each |   |   |   |   |   |   |   |   |   |
| D-03 | Closing time from 70°, release 3 | s | 1.2 to 4.0 each |   |   |   |   |   |   |   |   |   |
| D-03 | Within 0.2 s of a limit? Film and re-read (step 9.1.18) |   |   |   |   |   |   |   |   |   |   |   |
| D-03 | Closing time |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-04 | Closes and seals unaided from 10°, release 1 | Yes / No | Yes | VL-0320 |   |   |   |   |   |   |   |   |
| D-04 | Closes and seals unaided from 10°, release 2 | Yes / No | Yes |   |   |   |   |   |   |   |   |   |
| D-04 | Closes and seals unaided from 10°, release 3 | Yes / No | Yes |   |   |   |   |   |   |   |   |   |
| D-04 | Closing from 10° |   | 3 of 3 |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-05 | Stays in hold-open 60 s unaided | Yes / No | Yes | VL-0420 |   |   |   |   |   |   |   |   |
| D-05 | Gap, door face to 90° line at handle center (+ more open, − less open) | in. | ± 1.44 | VL-0309 |   |   |   |   |   |   |   |   |
| D-05 | Hold-open angle | ° | 87 to 93 |   |   |   |   |   |   |   |   |   |
| D-05 | Release force toward closed, peak, 1 | lbf |   | VL-0114 |   |   |   |   |   |   |   |   |
| D-05 | Release force toward closed, peak, 2 | lbf |   |   |   |   |   |   |   |   |   |   |
| D-05 | Release force toward closed, peak, 3 | lbf |   |   |   |   |   |   |   |   |   |   |
| D-05 | Average | lbf | 2.0 to 6.0 |   |   |   |   |   |   |   |   |   |
| D-05 | Hold-open |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-10 | Any part cracked or broken? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-10 | Any part detached or loose? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-10 | Gasket torn? | Yes / No | No |   |   |   |   |   |   |   |   |   |

… (6 more rows in the original file)

**Sheet: 2-400k**

| Lindqvist-Barton Refrigeration Group  \|  DS-1187 Rev A  \|  CL-30 door life test, procedure TP-1187 Rev A |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sheet 2-400k: Between design life and end, 400,000 cycles |   |   |   |   |   |   |   |   |   |   |   |   |
| Yellow cells are for readings. Grey cells are worked out by the sheet. Take the strap off the handle before any reading. OPEN means a reading, date, count or initials is still missing. Methods: TP-1187 steps 9.1.5 to 9.1.24. |   |   |   |   |   |   |   |   |   |   |   |   |
| Req. | Reading | Unit | Limit | Instrument asset no. | Cal. on reading date | A1<br>CL30-P-0011 | A2<br>CL30-P-0012 | A3<br>CL30-P-0013 | B1<br>CL30-P-0014 | B2<br>CL30-P-0016 | B3<br>CL30-P-0017 | Remarks |
|   | Door still on test? |   |   |   |   | ON | ON | ON | ON | ON | ON |   |
|   | Station counter at this inspection | cycles | 400,000 or more |   |   |   |   |   |   |   |   |   |
|   | Count check |   |   |   |   |   |   |   |   |   |   |   |
|   | Date of readings | date |   |   |   |   |   |   |   |   |   |   |
|   | Initials of person taking readings |   |   |   |   |   |   |   |   |   |   |   |
| D-06 | Dial reading at latch-side bottom corner, REF face set to 0.500 | in. | this − first ≤ 0.125 | VL-0301 |   |   |   |   |   |   |   |   |
| D-06 | Drop since first reading | in. | 0.125 max |   |   |   |   |   |   |   |   |   |
| D-06 | Door sag |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-07 | Shim station H1: does the 0.005 in. shim enter? | Yes / No | No | VL-0312 |   |   |   |   |   |   |   |   |
| D-07 | Shim station H2: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station H3: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station H4: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station L1: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station L2: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station L3: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station L4: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station T1: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station T2: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station B1: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station B2: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Gasket seal |   | No at all 12 |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-08 | Heater resistance at hinge plug, breaker off | ohm | 121.6 to 134.4 | VL-0402 |   |   |   |   |   |   |   |   |
| D-08 | Heater interruptions longer than 0.1 s since last inspection, cause in the door | number | 0 | VL-0415 |   |   |   |   |   |   |   |   |
| D-08 | Anti-sweat heater circuit |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-09 | Ground bond, door frame to case, four-wire | milliohm | 100 max | VL-0406 |   |   |   |   |   |   |   |   |
| D-09 | Ground bond |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-01 | Opening force, pull 1 (closed 60 s or longer first) | lbf |   | VL-0118 |   |   |   |   |   |   |   |   |
| D-01 | Opening force, pull 2 (closed 60 s or longer first) | lbf |   |   |   |   |   |   |   |   |   |   |
| D-01 | Opening force, pull 3 (closed 60 s or longer first) | lbf |   |   |   |   |   |   |   |   |   |   |
| D-01 | Average | lbf | 10.0 max |   |   |   |   |   |   |   |   |   |
| D-01 | Force to open |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-02 | Force at handle creeping closed at 5°, 1 | lbf |   | VL-0114 |   |   |   |   |   |   |   |   |
| D-02 | Force at handle creeping closed at 5°, 2 | lbf |   |   |   |   |   |   |   |   |   |   |
| D-02 | Force at handle creeping closed at 5°, 3 | lbf |   |   |   |   |   |   |   |   |   |   |
| D-02 | Closing torque = average force × 27.50 in. | in·lbf | 35 min |   |   |   |   |   |   |   |   |   |
| D-02 | Closing torque at 5° |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-03 | Closing time from 70°, release 1 | s | 1.2 to 4.0 each | VL-0420 |   |   |   |   |   |   |   |   |
| D-03 | Closing time from 70°, release 2 | s | 1.2 to 4.0 each |   |   |   |   |   |   |   |   |   |
| D-03 | Closing time from 70°, release 3 | s | 1.2 to 4.0 each |   |   |   |   |   |   |   |   |   |
| D-03 | Within 0.2 s of a limit? Film and re-read (step 9.1.18) |   |   |   |   |   |   |   |   |   |   |   |
| D-03 | Closing time |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-04 | Closes and seals unaided from 10°, release 1 | Yes / No | Yes | VL-0320 |   |   |   |   |   |   |   |   |
| D-04 | Closes and seals unaided from 10°, release 2 | Yes / No | Yes |   |   |   |   |   |   |   |   |   |
| D-04 | Closes and seals unaided from 10°, release 3 | Yes / No | Yes |   |   |   |   |   |   |   |   |   |
| D-04 | Closing from 10° |   | 3 of 3 |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-05 | Stays in hold-open 60 s unaided | Yes / No | Yes | VL-0420 |   |   |   |   |   |   |   |   |
| D-05 | Gap, door face to 90° line at handle center (+ more open, − less open) | in. | ± 1.44 | VL-0309 |   |   |   |   |   |   |   |   |
| D-05 | Hold-open angle | ° | 87 to 93 |   |   |   |   |   |   |   |   |   |
| D-05 | Release force toward closed, peak, 1 | lbf |   | VL-0114 |   |   |   |   |   |   |   |   |
| D-05 | Release force toward closed, peak, 2 | lbf |   |   |   |   |   |   |   |   |   |   |
| D-05 | Release force toward closed, peak, 3 | lbf |   |   |   |   |   |   |   |   |   |   |
| D-05 | Average | lbf | 2.0 to 6.0 |   |   |   |   |   |   |   |   |   |
| D-05 | Hold-open |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-10 | Any part cracked or broken? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-10 | Any part detached or loose? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-10 | Gasket torn? | Yes / No | No |   |   |   |   |   |   |   |   |   |

… (6 more rows in the original file)

**Sheet: 2-500k**

| Lindqvist-Barton Refrigeration Group  \|  DS-1187 Rev A  \|  CL-30 door life test, procedure TP-1187 Rev A |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sheet 2-500k: Between design life and end, 500,000 cycles |   |   |   |   |   |   |   |   |   |   |   |   |
| Yellow cells are for readings. Grey cells are worked out by the sheet. Take the strap off the handle before any reading. OPEN means a reading, date, count or initials is still missing. Methods: TP-1187 steps 9.1.5 to 9.1.24. |   |   |   |   |   |   |   |   |   |   |   |   |
| Req. | Reading | Unit | Limit | Instrument asset no. | Cal. on reading date | A1<br>CL30-P-0011 | A2<br>CL30-P-0012 | A3<br>CL30-P-0013 | B1<br>CL30-P-0014 | B2<br>CL30-P-0016 | B3<br>CL30-P-0017 | Remarks |
|   | Door still on test? |   |   |   |   | ON | ON | ON | ON | ON | ON |   |
|   | Station counter at this inspection | cycles | 500,000 or more |   |   |   |   |   |   |   |   |   |
|   | Count check |   |   |   |   |   |   |   |   |   |   |   |
|   | Date of readings | date |   |   |   |   |   |   |   |   |   |   |
|   | Initials of person taking readings |   |   |   |   |   |   |   |   |   |   |   |
| D-06 | Dial reading at latch-side bottom corner, REF face set to 0.500 | in. | this − first ≤ 0.125 | VL-0301 |   |   |   |   |   |   |   |   |
| D-06 | Drop since first reading | in. | 0.125 max |   |   |   |   |   |   |   |   |   |
| D-06 | Door sag |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-07 | Shim station H1: does the 0.005 in. shim enter? | Yes / No | No | VL-0312 |   |   |   |   |   |   |   |   |
| D-07 | Shim station H2: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station H3: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station H4: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station L1: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station L2: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station L3: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station L4: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station T1: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station T2: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station B1: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station B2: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Gasket seal |   | No at all 12 |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-08 | Heater resistance at hinge plug, breaker off | ohm | 121.6 to 134.4 | VL-0402 |   |   |   |   |   |   |   |   |
| D-08 | Heater interruptions longer than 0.1 s since last inspection, cause in the door | number | 0 | VL-0415 |   |   |   |   |   |   |   |   |
| D-08 | Anti-sweat heater circuit |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-09 | Ground bond, door frame to case, four-wire | milliohm | 100 max | VL-0406 |   |   |   |   |   |   |   |   |
| D-09 | Ground bond |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-01 | Opening force, pull 1 (closed 60 s or longer first) | lbf |   | VL-0118 |   |   |   |   |   |   |   |   |
| D-01 | Opening force, pull 2 (closed 60 s or longer first) | lbf |   |   |   |   |   |   |   |   |   |   |
| D-01 | Opening force, pull 3 (closed 60 s or longer first) | lbf |   |   |   |   |   |   |   |   |   |   |
| D-01 | Average | lbf | 10.0 max |   |   |   |   |   |   |   |   |   |
| D-01 | Force to open |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-02 | Force at handle creeping closed at 5°, 1 | lbf |   | VL-0114 |   |   |   |   |   |   |   |   |
| D-02 | Force at handle creeping closed at 5°, 2 | lbf |   |   |   |   |   |   |   |   |   |   |
| D-02 | Force at handle creeping closed at 5°, 3 | lbf |   |   |   |   |   |   |   |   |   |   |
| D-02 | Closing torque = average force × 27.50 in. | in·lbf | 35 min |   |   |   |   |   |   |   |   |   |
| D-02 | Closing torque at 5° |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-03 | Closing time from 70°, release 1 | s | 1.2 to 4.0 each | VL-0420 |   |   |   |   |   |   |   |   |
| D-03 | Closing time from 70°, release 2 | s | 1.2 to 4.0 each |   |   |   |   |   |   |   |   |   |
| D-03 | Closing time from 70°, release 3 | s | 1.2 to 4.0 each |   |   |   |   |   |   |   |   |   |
| D-03 | Within 0.2 s of a limit? Film and re-read (step 9.1.18) |   |   |   |   |   |   |   |   |   |   |   |
| D-03 | Closing time |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-04 | Closes and seals unaided from 10°, release 1 | Yes / No | Yes | VL-0320 |   |   |   |   |   |   |   |   |
| D-04 | Closes and seals unaided from 10°, release 2 | Yes / No | Yes |   |   |   |   |   |   |   |   |   |
| D-04 | Closes and seals unaided from 10°, release 3 | Yes / No | Yes |   |   |   |   |   |   |   |   |   |
| D-04 | Closing from 10° |   | 3 of 3 |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-05 | Stays in hold-open 60 s unaided | Yes / No | Yes | VL-0420 |   |   |   |   |   |   |   |   |
| D-05 | Gap, door face to 90° line at handle center (+ more open, − less open) | in. | ± 1.44 | VL-0309 |   |   |   |   |   |   |   |   |
| D-05 | Hold-open angle | ° | 87 to 93 |   |   |   |   |   |   |   |   |   |
| D-05 | Release force toward closed, peak, 1 | lbf |   | VL-0114 |   |   |   |   |   |   |   |   |
| D-05 | Release force toward closed, peak, 2 | lbf |   |   |   |   |   |   |   |   |   |   |
| D-05 | Release force toward closed, peak, 3 | lbf |   |   |   |   |   |   |   |   |   |   |
| D-05 | Average | lbf | 2.0 to 6.0 |   |   |   |   |   |   |   |   |   |
| D-05 | Hold-open |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-10 | Any part cracked or broken? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-10 | Any part detached or loose? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-10 | Gasket torn? | Yes / No | No |   |   |   |   |   |   |   |   |   |

… (6 more rows in the original file)

**Sheet: 2-575k**

| Lindqvist-Barton Refrigeration Group  \|  DS-1187 Rev A  \|  CL-30 door life test, procedure TP-1187 Rev A |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sheet 2-575k: End of test, 575,000 cycles |   |   |   |   |   |   |   |   |   |   |   |   |
| Yellow cells are for readings. Grey cells are worked out by the sheet. Take the strap off the handle before any reading. OPEN means a reading, date, count or initials is still missing. Methods: TP-1187 steps 9.1.5 to 9.1.24. |   |   |   |   |   |   |   |   |   |   |   |   |
| Req. | Reading | Unit | Limit | Instrument asset no. | Cal. on reading date | A1<br>CL30-P-0011 | A2<br>CL30-P-0012 | A3<br>CL30-P-0013 | B1<br>CL30-P-0014 | B2<br>CL30-P-0016 | B3<br>CL30-P-0017 | Remarks |
|   | Door still on test? |   |   |   |   | ON | ON | ON | ON | ON | ON |   |
|   | Station counter at this inspection | cycles | 575,000 or more |   |   |   |   |   |   |   |   |   |
|   | Count check |   |   |   |   |   |   |   |   |   |   |   |
|   | Date of readings | date |   |   |   |   |   |   |   |   |   |   |
|   | Initials of person taking readings |   |   |   |   |   |   |   |   |   |   |   |
| D-06 | Dial reading at latch-side bottom corner, REF face set to 0.500 | in. | this − first ≤ 0.125 | VL-0301 |   |   |   |   |   |   |   |   |
| D-06 | Drop since first reading | in. | 0.125 max |   |   |   |   |   |   |   |   |   |
| D-06 | Door sag |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-07 | Shim station H1: does the 0.005 in. shim enter? | Yes / No | No | VL-0312 |   |   |   |   |   |   |   |   |
| D-07 | Shim station H2: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station H3: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station H4: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station L1: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station L2: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station L3: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station L4: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station T1: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station T2: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station B1: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Shim station B2: does the 0.005 in. shim enter? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-07 | Gasket seal |   | No at all 12 |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-08 | Heater resistance at hinge plug, breaker off | ohm | 121.6 to 134.4 | VL-0402 |   |   |   |   |   |   |   |   |
| D-08 | Heater interruptions longer than 0.1 s since last inspection, cause in the door | number | 0 | VL-0415 |   |   |   |   |   |   |   |   |
| D-08 | Anti-sweat heater circuit |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-09 | Ground bond, door frame to case, four-wire | milliohm | 100 max | VL-0406 |   |   |   |   |   |   |   |   |
| D-09 | Ground bond |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-01 | Opening force, pull 1 (closed 60 s or longer first) | lbf |   | VL-0118 |   |   |   |   |   |   |   |   |
| D-01 | Opening force, pull 2 (closed 60 s or longer first) | lbf |   |   |   |   |   |   |   |   |   |   |
| D-01 | Opening force, pull 3 (closed 60 s or longer first) | lbf |   |   |   |   |   |   |   |   |   |   |
| D-01 | Average | lbf | 10.0 max |   |   |   |   |   |   |   |   |   |
| D-01 | Force to open |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-02 | Force at handle creeping closed at 5°, 1 | lbf |   | VL-0114 |   |   |   |   |   |   |   |   |
| D-02 | Force at handle creeping closed at 5°, 2 | lbf |   |   |   |   |   |   |   |   |   |   |
| D-02 | Force at handle creeping closed at 5°, 3 | lbf |   |   |   |   |   |   |   |   |   |   |
| D-02 | Closing torque = average force × 27.50 in. | in·lbf | 35 min |   |   |   |   |   |   |   |   |   |
| D-02 | Closing torque at 5° |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-03 | Closing time from 70°, release 1 | s | 1.2 to 4.0 each | VL-0420 |   |   |   |   |   |   |   |   |
| D-03 | Closing time from 70°, release 2 | s | 1.2 to 4.0 each |   |   |   |   |   |   |   |   |   |
| D-03 | Closing time from 70°, release 3 | s | 1.2 to 4.0 each |   |   |   |   |   |   |   |   |   |
| D-03 | Within 0.2 s of a limit? Film and re-read (step 9.1.18) |   |   |   |   |   |   |   |   |   |   |   |
| D-03 | Closing time |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-04 | Closes and seals unaided from 10°, release 1 | Yes / No | Yes | VL-0320 |   |   |   |   |   |   |   |   |
| D-04 | Closes and seals unaided from 10°, release 2 | Yes / No | Yes |   |   |   |   |   |   |   |   |   |
| D-04 | Closes and seals unaided from 10°, release 3 | Yes / No | Yes |   |   |   |   |   |   |   |   |   |
| D-04 | Closing from 10° |   | 3 of 3 |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-05 | Stays in hold-open 60 s unaided | Yes / No | Yes | VL-0420 |   |   |   |   |   |   |   |   |
| D-05 | Gap, door face to 90° line at handle center (+ more open, − less open) | in. | ± 1.44 | VL-0309 |   |   |   |   |   |   |   |   |
| D-05 | Hold-open angle | ° | 87 to 93 |   |   |   |   |   |   |   |   |   |
| D-05 | Release force toward closed, peak, 1 | lbf |   | VL-0114 |   |   |   |   |   |   |   |   |
| D-05 | Release force toward closed, peak, 2 | lbf |   |   |   |   |   |   |   |   |   |   |
| D-05 | Release force toward closed, peak, 3 | lbf |   |   |   |   |   |   |   |   |   |   |
| D-05 | Average | lbf | 2.0 to 6.0 |   |   |   |   |   |   |   |   |   |
| D-05 | Hold-open |   |   |   |   | OPEN | OPEN | OPEN | OPEN | OPEN | OPEN |   |
| D-10 | Any part cracked or broken? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-10 | Any part detached or loose? | Yes / No | No |   |   |   |   |   |   |   |   |   |
| D-10 | Gasket torn? | Yes / No | No |   |   |   |   |   |   |   |   |   |

… (4 more rows in the original file)

**Sheet: 3 Daily**

| Lindqvist-Barton Refrigeration Group  \|  DS-1187 Rev A  \|  CL-30 door life test, procedure TP-1187 Rev A |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sheet 3: Daily checks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| One line every working day while the doors are on the rig, at the start of the shift (TP-1187 steps 9.3.1 to 9.3.10). On Mondays check the whole weekend in the rig log. Leave a day blank if nothing was cycling. ACTION: tell B. Vargas. LATE: tell H. Collins and A. Lawson too. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| On test? |   |   | ON | ON | ON | ON | ON | ON |   |   |   |   |   |   |   |
|   |   |   | Station counters |   |   |   |   |   | Progress (worked out) |   |   |   |   | Room air since last check, VL-0610 (70 to 80 °F, 30 to 65% RH) |   |
| Date | Time | Initials | A1 | A2 | A3 | B1 | B2 | B3 | Lowest count on test | Plan count at 85% | Days ahead (+) or behind (−) | Projected end of cycling | Schedule | Temp. low, °F | Temp. high, °F |
| 2026-09-11 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-09-14 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-09-15 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-09-16 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-09-17 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-09-18 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-09-21 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-09-22 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-09-23 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-09-24 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-09-25 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-09-28 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-09-29 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-09-30 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-10-01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-10-02 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-10-05 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-10-06 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-10-07 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-10-08 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-10-09 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-10-12 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-10-13 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-10-14 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-10-15 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-10-16 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-10-19 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-10-20 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-10-21 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-10-22 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-10-23 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-10-26 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-10-27 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-10-28 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-10-29 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-10-30 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-11-02 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-11-03 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-11-04 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-11-05 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-11-06 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-11-09 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-11-10 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-11-11 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-11-12 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-11-13 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-11-16 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-11-17 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-11-18 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-11-19 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-11-20 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-11-23 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-11-24 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-11-25 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: 4 Stops**

| Lindqvist-Barton Refrigeration Group  \|  DS-1187 Rev A  \|  CL-30 door life test, procedure TP-1187 Rev A |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sheet 4: Stops and failures |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| One line for every stop that was not planned and for every door failure, also those found at an inspection. One line per door. See TP-1187 section 11. Choose "Door failure" only after I. Peterson and S. Hawkins have decided; until then "Not decided yet". |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Stopped, date and time | Found, date and time | Station | Door serial | Count on that station at stop | What the rig showed, or how it was found | What you saw (door angle, strap, parts). Photos taken? | Requirement missed, if any | Cause found | What was done | Decided by | Class | Restart, date and time | Restarted by (initials) | Hours stopped |
| 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 6 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 7 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 8 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 9 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 10 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 11 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 12 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 13 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 14 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 15 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 16 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 17 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 18 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 19 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 20 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 21 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 22 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 23 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 24 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 25 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 26 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 27 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 28 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 29 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 30 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 31 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 32 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 33 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 34 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 35 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 36 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 37 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 38 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 39 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 40 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 41 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 42 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 43 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 44 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 45 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 46 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 47 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 48 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 49 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 50 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 51 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 52 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 53 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 54 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 55 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 56 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (4 more rows and more columns in the original file)

**Sheet: 5 Service**

| Lindqvist-Barton Refrigeration Group  \|  DS-1187 Rev A  \|  CL-30 door life test, procedure TP-1187 Rev A |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Sheet 5: Rig service |   |   |   |   |   |   |   |   |
| Every 100,000 cycles, rig locked out (TP-1187 steps 9.3.11 to 9.3.18). Do not touch the doors. |   |   |   |   |   |   |   |   |
| Item | Unit | Limit | Asset no. | 100,000 | 200,000 | 300,000 | 400,000 | 500,000 |
| Date | date |   |   |   |   |   |   |   |
| Highest station counter at service | cycles | 100,000 since last |   |   |   |   |   |   |
| Locked out: V-41, DS-4, LP-4 circuit 12 | Yes / No | Yes |   |   |   |   |   |   |
| Six straps changed | Yes / No | Yes |   |   |   |   |   |   |
| Sheave bearings checked | Yes / No | Yes |   |   |   |   |   |   |
| Bumper rubber checked | Yes / No | Yes |   |   |   |   |   |   |
| Air filter drained | Yes / No | Yes |   |   |   |   |   |   |
| Pressure after service, frame A | psi | 45 ± 2 | VL-0502 |   |   |   |   |   |
| Pressure after service, frame B | psi | 45 ± 2 | VL-0502 |   |   |   |   |   |
| Strap slack, door closed, all six | Yes / No | 1/4 to 3/4 in. | VL-0315 |   |   |   |   |   |
| Lowest static strap pull of six | lbf | 14.5 to 16.0 | VL-0140 |   |   |   |   |   |
| Highest static strap pull of six | lbf | 14.5 to 16.0 | VL-0140 |   |   |   |   |   |
| Opening times right on next ten cycles, all six | Yes / No | 1.5 ± 0.2, 2.0 ± 0.2 s | VL-0416 |   |   |   |   |   |
| Doors not touched, adjusted or cleaned | Yes / No | Yes |   |   |   |   |   |   |
| Initials |   |   |   |   |   |   |   |   |
| SERVICE RESULT |   |   |   |   |   |   |   |   |
| If a service has to be brought forward to a working day, the next service still comes no later than 100,000 cycles after it. |   |   |   |   |   |   |   |   |

… (5 more sheets in the original file: 6 Holds, 7 Summary, 8 Trends, Limits, Instruments)

## TP-1187\_RevA\_CL-30\_Door\_Life\_Test.docx

[Open the file](output/TP-1187_RevA_CL-30_Door_Life_Test.docx) · Word document, 499 KB

**CL-30 reach-in door: life test on rig DC-06**

| **Procedure no.**      | TP-1187                                | **Revision**       | A           |
|------------------------|----------------------------------------|--------------------|-------------|
| **Product / part no.** | CL-30 reach-in door, 30-71842-02 Rev D | **Date**           | 21 AUG 2026 |
| **Program**            | CL-30 ClearLine                        | **Test type**      | Validation  |
| **Author**             | B. Vargas                              | **Data sheet no.** | DS-1187     |

| **Approval**                | **Name**    | **Signature** | **Date** |
|-----------------------------|-------------|---------------|----------|
| Author                      | B. Vargas   |               |          |
| Lab Supervisor              | H. Collins  |               |          |
| Reliability Engineering     | I. Peterson |               |          |
| EHS                         | S. Nguyen   |               |          |
| Manager, Product Validation | A. Lawson   |               |          |

| **Rev** | **Date**    | **Change**  |
|---------|-------------|-------------|
| A       | 21 AUG 2026 | First issue |

#### 1 Purpose

This test shows whether the CL-30 reach-in door lasts its design life of 300,000 openings with 90% reliability at 90% confidence, as PRD-4410 Part 4 requires. The result goes to Product Engineering (S. Hawkins) for the CL-30 design release review on 03 DEC 2026.

#### 2 Scope

**Covered.** Door assembly 30-71842-02 (30 in. by 75 in., left-hand hinge), drawing Rev D, from pilot lot P-0726: requirements D-01 to D-10 of PRD-4410 Rev C Part 4, from receiving the doors to taking them down.

**Not covered.** Construction, thermal performance, and glass and electrical safety (PRD-4410 Parts 1 to 3). Refrigerated operation: the case stays at room temperature. The right-hand door 30-71842-01 is not tested; the drawing shows it as the mirror image, and any decision to read this result across to it belongs to Product and Reliability Engineering.

#### 3 References

| **Document**        | **Title**                                                                                     | **Revision or date** |
|---------------------|-----------------------------------------------------------------------------------------------|----------------------|
| PRD-4410 Part 4     | Product Requirements: CL-30 ClearLine Reach-In Door Assembly, Door operation and durability   | Rev C, 06 JUL 2026   |
| 30-71842            | Door Assembly, Reach-In, CL-30, 30 x 75 (2 sheets)                                            | Rev D, 19 JUN 2026   |
| RDS-DC06            | Rig Data Sheet, DC-06 Door Cycling Rig                                                        | Rev 4, 12 MAY 2026   |
| E-mail, I. Peterson | RE: CL-30 door life test: sample plan and rig dates (with H. Collins and S. Hawkins below it) | 14 AUG 2026          |
| Instrument list     | Product Validation Lab, Austin: Instrument List                                               | 14 AUG 2026          |
| TR-1129             | Test Report, CL-20 Door Life (source of the Weibull shape)                                    | January 2024         |
| QP-702              | Product Test Procedures and Records                                                           | Issue in force       |
| EHS-014             | Control of Hazardous Energy (Lockout/Tagout)                                                  | Issue in force       |
| EHS-031             | Unattended Operation of Test Equipment                                                        | Issue in force       |
| DS-1187             | Data sheets for this procedure (Excel)                                                        | Rev A                |

#### 4 Test samples

Six doors, all the pilot lot can supply. All are part 30-71842-02 Rev D, pilot lot P-0726, pilot build, new and untested.

| **Station** | **Serial number** | **Station** | **Serial number** |
|-------------|-------------------|-------------|-------------------|
| A1          | CL30-P-0011       | B1          | CL30-P-0014       |
| A2          | CL30-P-0012       | B2          | CL30-P-0016       |
| A3          | CL30-P-0013       | B3          | CL30-P-0017       |

- **CL30-P-0015 is not part of this test.** It was dropped in receiving. There are no spare doors and no swaps.

- **Receiving:** the doors are in the lab cage. They are checked in as section 8.1 and recorded on DS-1187 sheet 1 Setup.

- **Afterward:** every door, passed or failed, is tagged and kept in the lab cage until the test report is approved. A failed door is not repaired, cleaned or taken apart before I. Peterson and S. Hawkins release it.

#### 5 Test plan summary

**Table 5-1. Plan**

| **Item**                       | **Value**                                              | **Where it comes from**                           |
|--------------------------------|--------------------------------------------------------|---------------------------------------------------|
| **Claim**                      | 90% reliability at 300,000 cycles, 90% confidence      | PRD-4410 Part 4, 4.1                              |
| **Doors and failures allowed** | 6 doors, 0 failures                                    | I. Peterson, 14 AUG 2026                          |
| **Weibull shape**              | 2.0 (limit: 2.5 design lives)                          | I. Peterson, from TR-1129                         |
| **Target count**               | **575,000 cycles on every door** (1.92 design lives)   | 572,551 rounded up to the next 5,000; Appendix A1 |
| **Cycle mix**                  | 9 shopping (70°) + 1 stocking (90°), repeated          | PRD-4410 Part 4, 4.3                              |
| **Cycle time**                 | 8.0 s shopping, 11.5 s stocking, 8.35 s average        | Sum of PRD steps; Appendix A3                     |
| **Running time**               | 1,333.7 h cycling; 65.4 days on the calendar at 85%    | Appendix A3; 85% from H. Collins                  |
| **Strap pull and pressure**    | 15.3 lbf at 45 psi                                     | 1.25 × 12.2 lbf; Appendix A4                      |
| **Handle force limit**         | 20 lbf at any time                                     | PRD-4410 Part 4, 4.4(d)                           |
| **Room air**                   | 75 ± 5 °F, 30 to 65% RH, case not refrigerated         | PRD-4410 Part 4, 4.4(a)                           |
| **Heater supply**              | 115 ± 5 V AC, on while cycling                         | PRD-4410 Part 4, 4.4(b)                           |
| **Full inspections**           | 0; 30,000; 150,000; 300,000; 400,000; 500,000; 575,000 | PRD-4410 Part 4, 4.4(e); Appendix A2              |
| **Rig service**                | Every 100,000 cycles                                   | RDS-DC06, section 7                               |

**Table 5-2. Planned dates**

| **Counted cycles** | **Reached at 85% pace** | **Earliest, no stops** | **Planned working day** | **Work**                                                       |
|--------------------|-------------------------|------------------------|-------------------------|----------------------------------------------------------------|
| –                  | –                       | –                      | Tue 08 to Wed 09 SEP    | Check in, hang and set doors; gaskets seat overnight           |
| 0                  | –                       | –                      | Thu 10 SEP              | First readings, then rig checks                                |
| 0                  | –                       | –                      | **Fri 11 SEP, 08:00**   | **Start cycling**, around the clock, 7 days                    |
| 30,000             | Mon 14 SEP, 18:00       | Mon 14 SEP, 06:00      | Tue 15 SEP              | Inspection (10% of design life)                                |
| 100,000            | Tue 22 SEP, 17:00       | Mon 21 SEP, 00:00      | Wed 23 SEP              | Rig service                                                    |
| 150,000            | Mon 28 SEP, 09:00       | Fri 25 SEP, 20:00      | Mon 28 SEP              | Inspection (50%)                                               |
| 200,000            | Sun 04 OCT, 02:00       | Wed 30 SEP, 16:00      | Mon 05 OCT              | Rig service                                                    |
| 300,000            | Thu 15 OCT, 11:00       | Sat 10 OCT, 08:00      | Thu 15 OCT              | Inspection (100%) and rig service                              |
| 400,000            | Mon 26 OCT, 20:00       | Tue 20 OCT, 00:00      | Tue 27 OCT              | Inspection and rig service                                     |
| 500,000            | Sat 07 NOV, 03:00       | Thu 29 OCT, 16:00      | Mon 09 NOV              | Inspection and rig service                                     |
| **575,000**        | **Sun 15 NOV, 16:00**   | Thu 05 NOV, 21:00      | **Mon 16 NOV**          | **Final inspection**                                           |
| –                  | –                       | –                      | Tue 17 to Wed 18 NOV    | Doors off the rig, tagged and stored                           |
| –                  | –                       | –                      | Wed 25 NOV              | Last day for doors off; shelf line has the rig from Mon 30 NOV |

Times are local, to the nearest hour; clocks go back one hour on 01 NOV. If the rig parks early, inspect on the next working day and the later dates move up. The plan leaves seven days between the forecast end and Monday 23 NOV, 08:00, the latest the target can be reached with the final inspection and take-down still done by 25 NOV. The test makes that date as long as the rig cycles at least 76% of the clock (Appendix A3).

#### 6 Equipment and instruments

Homer Collins is asked to reserve these instruments for TP-1187 from 08 SEP to 25 NOV 2026. All are in date to 25 NOV. The check of each against the lab rules of F-702-1 is in Appendix A8.

**Table 6-1. Instruments judged against a requirement or a test condition**

| **What is measured**                                    | **Instrument**                 | **Asset**   | **Range**                 | **Accuracy**        | **Cal. due** |
|---------------------------------------------------------|--------------------------------|-------------|---------------------------|---------------------|--------------|
| D-01 opening force (peak)                               | Force gauge, peak hold         | **VL-0118** | 0 to 25 lbf               | ± 0.05 lbf          | 26 JAN 2027  |
| D-02 closing torque, closer setting, D-05 release force | Force gauge, hook and flat tip | **VL-0114** | 0 to 10 lbf               | ± 0.02 lbf          | 20 APR 2027  |
| D-05 hold-open angle, as a gap at the handle            | Caliper, 12 in.                | **VL-0309** | 0 to 12 in.               | ± 0.0015 in.        | 04 MAY 2027  |
| D-06 door sag                                           | Dial indicator                 | **VL-0301** | 0 to 1.000 in.            | ± 0.001 in.         | 09 FEB 2027  |
| D-07 gasket seal                                        | Shim set, 1/2 in. blades       | **VL-0312** | 0.0015 to 0.035 in.       | ± 0.0003 in.        | 08 DEC 2026  |
| D-08 heater resistance; supply voltage                  | Multimeter, CAT III            | **VL-0402** | 600 ohm, 600 V AC         | ± 0.4% of reading   | 02 MAR 2027  |
| D-08 heater current                                     | DC-06 current sensors          | **VL-0415** | 0 to 2 A                  | ± 0.02 A            | 11 MAY 2027  |
| D-09 ground bond                                        | Milliohmmeter, four-wire       | **VL-0406** | 0 to 200 milliohm         | ± 0.5 milliohm      | 13 APR 2027  |
| Strap pull                                              | Load cell with reader          | **VL-0140** | 0 to 50 lbf               | ± 0.1 lbf           | 01 JUN 2027  |
| Regulator pressure                                      | Test gauge, 6 in.              | **VL-0502** | 0 to 100 psi              | ± 0.5 psi           | 15 JUN 2027  |
| Room air                                                | Logger                         | **VL-0610** | 32 to 120 °F, 5 to 95% RH | ± 0.8 °F, ± 2.5% RH | 26 MAY 2027  |

**Table 6-2. Hand tools, timers and angle template**

| **Used for**                                            | **Tool**               | **Asset**   | **Range**       | **Accuracy**           | **Cal. due** |
|---------------------------------------------------------|------------------------|-------------|-----------------|------------------------|--------------|
| D-03 closing time, D-05 60 s hold                       | Stopwatch              | **VL-0420** | 0 to 24 h       | ± 0.01 s plus operator | 05 JAN 2027  |
| Opening and closing times while cycling                 | DC-06 clock and timers | **VL-0416** | 0.01 to 600 s   | ± 0.02 s               | 11 MAY 2027  |
| 5°, 10°, 70°, 90° positions                             | Door angle template    | **VL-0320** | 5, 10, 70, 90°  | ± 0.5°                 | 08 JUN 2027  |
| Hinge screws, 60 in·lbf                                 | Torque wrench, dial    | **VL-0203** | 0 to 150 in·lbf | ± 3 in·lbf             | 13 JAN 2027  |
| Handle screws, 25 in·lbf; adjuster set screw, 15 in·lbf | Torque screwdriver     | **VL-0204** | 5 to 40 in·lbf  | ± 6% of reading        | 13 JAN 2027  |
| Case diagonals, strap slack                             | Tape measure           | **VL-0315** | 0 to 25 ft      | ± 1/32 in.             | 12 JAN 2027  |
| Case plumb                                              | Level, 24 in.          | **VL-0318** | –               | 0.005 in. per ft       | 12 JAN 2027  |

**Spares in date:** VL-0112 (D-02 and closer setting), VL-0302 (D-06), VL-0401 (D-08 resistance). There is no second instrument in date and in range for D-05 release force, D-09, strap pull, pressure or room air. If one of these is lost, stop at the next inspection and tell B. Vargas.

**Other items:** DC-06 rig, sheave posts in hole pattern A; six new straps, and six more for each of five services; six small steel blocks with clamps in case the case frames have no flat face for the sag reference (step 8.4.5); padded bar to block a door shut; phone or camera.

#### 7 Safety

| **Hazard**                                                   | **Control**                                                                                                                                                                                                                 |
|--------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Door weighs 72 lb                                            | Two people lift and hang, every time. Safety shoes.                                                                                                                                                                         |
| Glass: three tempered panes can burst into small pieces      | Safety glasses and cut-resistant gloves whenever the guard is open. If a pane breaks, lock out before clearing up and keep the pieces.                                                                                      |
| Moving doors, straps and cylinders: pinch, strike            | Interlocked guard fence with both gates shut whenever air is on. Never defeat a gate switch. Emergency stops at each gate and at the panel.                                                                                 |
| Compressed air, 45 psi; a cylinder can move when air returns | Lock out V-41 (bleeds downstream when shut). Clear everyone from inside the fence before air goes back on.                                                                                                                  |
| Strap breaks and whips                                       | Nobody inside the fence while cycling. Strap changed every 100,000 cycles. Break-link parts at 35 lbf: it protects the rig, not the door, so it does not enforce the 20 lbf handle limit. The locked 45 psi stop does that. |
| Heater supply, 115 V AC                                      | Lock out LP-4 circuit 12 (GFCI) before the hinge plug is touched. Supply voltage is measured live, with VL-0402 (CAT III), only by a person trained for it.                                                                 |
| Fire or runaway with nobody there                            | Smoke detector over the bay tied to the rig supply; heater-current, missed-close and low-air stops; EHS-031 conditions below.                                                                                               |

**Lockout (EHS-014).** Before anyone goes inside the fence to work on a door, strap or sensor, park the rig with doors closed, then lock and tag all three: **V-41** main air ball valve, **DS-4** panel disconnect, **LP-4 circuit 12** heater supply breaker. Try the start button to prove it is dead. Each person working fits their own lock.

**Unattended running (EHS-031).** The rig runs nights and weekends with only the security round in the building. This is allowed only when:

- the EHS-031 guard check has been signed for this job (hold point H3);

- all settings in Table 8-1 are entered and the two regulator stops are locked at 45 psi;

- the first 1,000 cycles have been watched without a fault;

- a notice on both gates gives TP-1187, "do not enter, do not restart", and whom to call. The security round does not reset anything. It calls, and the rig stays stopped until the next working day.

#### 8 Setup

Record everything in this section on **DS-1187 sheet 1 Setup**.

##### 8.1 Receiving and check-in (Tue 08 SEP)

1.  Bring the six doors from the lab cage to Bay 4, upright, two people to each door.

2.  Read the serial label on the top edge, hinge side. It must be one of the six in section 4, and each door goes only to the station listed there.

3.  Check the part number (30-71842-02), revision (D) and lot (P-0726) on the label or the traveler.

4.  Look over the glass, gasket, handle, both hinges and heater lead for shipping damage. If you find any, set the door aside and tell B. Vargas before going on.

##### 8.2 Case frames (Tue 08 SEP)

1.  Lock out V-41, DS-4 and LP-4 circuit 12 as in section 7.

2.  Check that both sheave posts are in **hole pattern A**.

3.  Measure both diagonals of each case opening with VL-0315. They must agree within **1/8 in.**

4.  Check plumb on the hinge side with VL-0318. The limit is **1/16 in.** over the height of the opening, which is 0.010 in. per ft, two divisions of the level.

5.  Correct the case frame until both limits are met. Do this before the door is hung, not after.

(picture: Plan view of one rig station with strap pull directions and loads)

**Figure 8-1.** One station from above, door hinged left (-02). Strap loads are from Appendix A4.

##### 8.3 Hang the doors and set the closers (Tue 08 to Wed 09 SEP)

1.  With one person holding the door the whole time, set it on the lower hinge and fit the upper hinge. Start all eight hinge screws by hand.

2.  Tighten the eight hinge screws to **60 ± 5 in·lbf** with VL-0203.

3.  Tighten the two handle screws to **25 ± 3 in·lbf** with VL-0204.

4.  Measure the gap between door and case frame on the hinge side and on the latch side with VL-0309. The two must agree within **1/16 in.**

5.  Fit the braided ground strap across the lower hinge, bare metal to bare metal at both ends.

6.  Plug in the heater lead at the upper hinge. Leave a 3 in. service loop.

7.  Swing the door by hand from closed to hold-open. The lead must not touch the hinge arm at any angle.

8.  Do not add grease or oil anywhere. The hinge pins are greased for life.

9.  Zero force gauge VL-0114 lying level, with the hook fitted.

10. Open the door a little past 5°. Hook the gauge at the handle center (36.00 in. up from the bottom edge, 27.50 in. from the hinge axis) and keep it square to the door face.

11. Let the door creep slowly toward closed against the gauge and read the force as the door passes the **5°** mark of VL-0320. Take three readings and average them. Aim for **1.70 lbf; accept 1.56 to 1.84 lbf**. This is the drawing setting of 45 ± 4 in·lbf with the door closed (Appendix A6).

12. If the average is outside, turn the closer adjuster on the lower hinge. One click is about 4 in·lbf, or 0.15 lbf on the gauge. Then go back to step 8.3.10.

13. Lock the adjuster with its set screw at **15 ± 2 in·lbf** (VL-0204).

14. Take the three readings once more and record these. **This is the only time the closer is set.**

(picture: Front view of door showing where each reading is taken)

**Figure 8-2.** Where the readings are taken. Seen from the customer side.

##### 8.4 Sensors, air and overnight rest (Wed 09 SEP)

1.  Hold the door at 70° on VL-0320 and set sensor **S2** to make there.

2.  With the door still at 70°, set bumper **Y3** to just touch it.

3.  Put the door in hold-open and check it with the 90° arm of VL-0320. Set sensor **S3** to make at **90° ± 2°**, as the door settles into hold-open.

4.  Check that sensor **S1** makes within 1/8 in. of gasket contact.

5.  Next to the latch-side bottom corner of each door, choose a flat, fixed face on the case frame that faces down and is within 0.3 in. of the level of the door's bottom edge. If there is none, clamp a small steel block to the case frame. Mark the face **REF**.

6.  Stand dial indicator VL-0301 where it can reach both the REF face and the door corner, and draw the outline of its base on the case frame.

7.  Mark the twelve shim stations of Figure 8-2 on the case frame with tape. Put no tape on the door or the gasket.

8.  Mark one bare-metal spot on the door frame and one on the case for the ground bond reading.

9.  With no straps tied, everyone out and the gates shut, clear the lockout on V-41 and DS-4.

10. Tee test gauge VL-0502 in at the frame A regulator. Set **45 psi (43 to 47)** and lock the stop there.

11. Do the same for frame B. Leave the Y4 pusher regulator alone; it is factory set at 12 lbf.

12. Start logger VL-0610 at one reading every 10 minutes. Hang it at handle height in Bay 4, out of any direct draft.

13. Seat each gasket by hand all round.

14. Close every door and write down the time. **Leave all doors closed at least 12 hours** before the seal is checked.

##### 8.5 Controller settings

Enter these on Thursday after first readings (step 9.2.1). H. Collins checks them at hold point H2.

**Table 8-1. Every rig setting**

| **Setting**            | **Value**         | **Why**                                                                                                                                                                  |
|------------------------|-------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| N_TARGET               | **575,000**       | Target count, Appendix A1                                                                                                                                                |
| N_STOP 1               | **30,000**        | Inspection, 10% of design life                                                                                                                                           |
| N_STOP 2               | **100,000**       | Rig service                                                                                                                                                              |
| N_STOP 3               | **150,000**       | Inspection, 50%                                                                                                                                                          |
| N_STOP 4               | **200,000**       | Rig service                                                                                                                                                              |
| N_STOP 5               | **300,000**       | Inspection, 100%, and rig service                                                                                                                                        |
| N_STOP 6               | **400,000**       | Inspection and rig service                                                                                                                                               |
| N_STOP 7               | **500,000**       | Inspection and rig service                                                                                                                                               |
| N_STOP 8 to 12         | **9,999,999**     | Not used; beyond N_TARGET, so never reached                                                                                                                              |
| MIX                    | **9A+1B**         | Nine shopping, one stocking in every ten, PRD 4.3                                                                                                                        |
| T_OPEN_A / T_OPEN_B    | **1.5 s / 2.0 s** | PRD 4.3; the rig flags anything more than 0.2 s off, the PRD tolerance                                                                                                   |
| T_HOLD_A / T_HOLD_B    | **1.0 s / 3.0 s** | PRD 4.3, stay open                                                                                                                                                       |
| T_CLOSE_A / T_CLOSE_B  | **4.0 s / 5.0 s** | PRD 4.3, fixed allowance; not shortened when the door closes early                                                                                                       |
| T_SHUT                 | **1.5 s**         | PRD 4.3, stay closed                                                                                                                                                     |
| Y2_B                   | **0.0 s**         | Strap lets go as soon as S3 is made, so the door's own hold-open carries it for the full 3.0 s. Pay-out takes 0.9 s at most, so the strap is slack 2.1 s before Y4 fires |
| ALM_CLOSE              | **1**             | One door that does not close by itself may be a door failure (PRD 4.5). Stop on the first, with the evidence as it stands                                                |
| ALM_OPEN               | **3.0 s**         | One value serves both types: clear of the slowest good opening, 2.2 s                                                                                                    |
| I_LOW                  | **0.75 A**        | Below the lowest good current with sensor error, 0.80 A; well above an open circuit, 0 A; Appendix A5                                                                    |
| T_LOW                  | **0.10 s**        | D-08 limit for an interruption                                                                                                                                           |
| P_STOP, frames A and B | **45 psi**        | 15.3 lbf at the strap, 1.25 times the largest need; Appendix A4                                                                                                          |
| Sheave post            | **Pattern A**     | 30 in. doors, RDS-DC06 section 2                                                                                                                                         |
| FC1, each station      | **Set by trial**  | Turn until the log shows the opening times above (step 9.2.9)                                                                                                            |
| Y4 pusher regulator    | **12 lbf, as is** | Factory set. Above the 6.0 lbf release limit, under the 20 lbf handle limit                                                                                              |

(picture: Timing of shopping and stocking cycles with controller settings)

**Figure 8-3.** The two cycle types and the settings that time them. The closing curves are typical only.

#### 9 Test procedure

E. Sims carries out the test. B. Vargas is the test engineer. Readings go on **DS-1187**, in the sheet named in the step. Yellow cells are for entries; the sheet works out pass or fail. A hold point (**HOLD**, shaded) stops the work until the named person has signed DS-1187 sheet 6 Holds.

##### 9.1 First readings

Thu 10 SEP, sheet **2-0**. The same reading steps (9.1.5 to 9.1.24) are used at every later inspection. Allow about 40 minutes for each door.

1.  Check that the rig is locked out: V-41, DS-4 and LP-4 circuit 12.

2.  Check that all doors have been closed at least 12 hours (step 8.4.14). This applies to first readings only.

3.  Check that no strap is tied to a handle. All readings are taken with the strap off.

4.  Enter the station counter (0 today), the date and your initials.

5.  **D-06 sag.** Put the base of dial indicator VL-0301 on its outline, plunger pointing up against the REF face, and set the dial to 0.500 in.

6.  With the door closed and not yet touched, move the plunger to the underside of the bottom corner, latch side, 1/2 in. in from the edge. Record the reading. A higher reading means a lower door. Limit at later inspections: **no more than 0.125 in. above the first reading.**

7.  **D-07 gasket seal.** With light finger pressure, try to push the **0.005 in.** blade of VL-0312 past the gasket face at each of the twelve stations: H1 to H4, L1 to L4, T1, T2, B1, B2. Record Yes if it goes in, No if it does not. Limit: **No at all twelve.**

8.  **D-08 heater.** With LP-4 circuit 12 locked off, unplug the heater at the upper hinge. Measure across the two pins on the door side with VL-0402. Limit: **121.6 to 134.4 ohm.**

9.  Plug the heater back in. Leave the service loop as it was.

10. From the rig log, enter the number of heater interruptions longer than 0.1 s since the last inspection that were traced to the door. Limit: **0**. Today enter 0.

11. **D-09 ground bond.** Clip the four leads of VL-0406 to the marked spots on the door frame and the case. Limit: **100 milliohm (0.10 ohm).**

12. **D-01 opening force.** Wait until the door has been closed at least **60 s**. Set VL-0118 to peak hold and zero it, then hook it at the handle center.

13. Pull steadily, square to the door, until the gasket lets go. Record the peak.

14. Close the door and repeat until you have three peaks, with the door closed 60 s before each. Limit: **average 10.0 lbf or less.**

15. **D-02 closing torque.** With VL-0114 at the handle center, let the door creep toward closed and read the force at **5°**, as in step 8.3.10. Three readings. The sheet multiplies the average by 27.50 in. Limit: **35 in·lbf or more**, which is 1.28 lbf or more on the gauge.

16. **D-03 closing time.** Open the door to **70°** on VL-0320, hold it still and swing the template clear.

17. Let go without pushing and start VL-0420. Stop it when the gasket touches all round. Do three releases. Limit: **each from 1.2 to 4.0 s.**

18. If the sheet shows NEAR LIMIT, repeat the three releases with the running stopwatch in view of a camera. Take the times from the film, enter those, and write the hand-timed values in Remarks. Hand timing can be off by 0.2 s, and a good door is expected at about 1.4 to 2 s (Appendix A6).

19. **D-04 closing from 10°.** Hold the door still at **10°** on VL-0320, then let go. It must close and seal by itself. Limit: **three out of three.**

20. **D-05 hold-open.** Open the door by hand into hold-open and let go. It must stay **60 s** unaided (VL-0420).

21. While it is held, line up the 90° arm of VL-0320. Measure, at the handle center, the gap from the 90° line to the door face with VL-0309. Enter it as plus if the door is more open than 90°, minus if less. Limit: **± 1.44 in., which is ± 3°.**

22. Fit the flat tip to VL-0114. At the handle center, push the door square to its face, toward closed, until it leaves hold-open. Record the peak. If this gauge has no peak hold, film the display.

23. Return the door to hold-open and repeat until you have three peaks. Limit: **average 2.0 to 6.0 lbf.**

24. **D-10 condition.** Look at the glass, gasket, handle, both hinges, heater lead, ground strap and screws. Answer the four questions on the sheet. Wear marks, polishing at the hinge pins and light gasket scuffing are acceptable. Do not tighten, wipe or grease anything. Photograph each hinge and anything unusual.

25. If a reading misses its limit, check the gauge and your set-up, then read once more with B. Vargas present. The first reading stands unless a fault in the gauge or the set-up is found and written in Remarks. Do not adjust the door. Go to section 11.

26. Repeat steps 9.1.5 to 9.1.25 for the other doors. Every door must show **PASS** on sheet 2-0.

27. **HOLD H1. B. Vargas and I. Peterson review the first readings and installation checks and sign before any cycling. If a door misses a limit when new, the test does not start until I. Peterson decides; there are no spare doors. From this point nobody adjusts, tightens, cleans or lubricates any door until the test ends.**

##### 9.2 Start of test

Thu 10 SEP after first readings, and Fri 11 SEP. Record on sheet **1 Setup**, parts D and E. Steps 9.2.3 to 9.2.12 are done one station at a time with the other stations switched off. Use no more than 50 setup cycles on any door. They are written down but not counted.

1.  Enter every setting in **Table 8-1** at the controller. Type what the panel shows into sheet 1 Setup, part E. Every line must read OK.

2.  Switch on LP-4 circuit 12 and measure the heater supply at each station's supply terminals with VL-0402: **110 to 120 V AC**. Live work: trained person only.

3.  With the rig locked out and the cylinder fully out, tie the strap at the handle center with load cell VL-0140 in the strap line.

4.  Set the strap length so that it hangs **1/4 to 3/4 in. slack** with the door closed. More slack and the cylinder may run out of stroke before 90°; less and the strap may hold the door off its gasket (Appendix A4).

5.  Block the door shut with the padded bar across the case frame.

6.  Clear everyone out, shut the gates, clear the lockout and switch on air and heaters. The rig will not cycle with the heaters off, because I_LOW stops it.

7.  From the panel, pull the strap against the blocked door. The load cell must read **14.5 to 16.0 lbf**. If it does not, check the pressure (step 8.4.10); do not raise the pressure to correct a sticking cylinder.

8.  Lock out, take the bar away, clear the lockout.

9.  Run ten cycles. From the log, read the opening times. Turn flow control FC1 until type A is **1.5 ± 0.2 s** and type B is **2.0 ± 0.2 s**. Do not use pressure to change the time.

10. Run twenty cycles and watch the load cell reader, filming it if it has no peak hold. The highest pull must be **20 lbf or less**. If it is more, stop and tell B. Vargas.

11. Watch the two type B cycles among them. The strap must go slack, the door must rest in hold-open until Y4 pushes it, and it must not hit the hinge stop. If it does not settle into hold-open, move S3 within its ± 2° (step 8.4.3) and try again. If that does not cure it, call B. Vargas. Leave Y2_B at 0.0 s.

12. Lock out, take the load cell out, retie the strap and check the slack again.

13. When all six stations are done, read each heater current on the panel: **0.80 to 1.01 A**.

14. **HOLD H2. H. Collins checks the rig settings and checks (sheet 1 Setup, parts D and E) and signs before the counters are zeroed.**

15. **HOLD H3. S. Nguyen confirms that the EHS-031 guard check is signed for this job, before any unattended running.**

16. Fri 11 SEP, 08:00: set all six counters to zero and start. Enter the actual start date and time on sheet **Limits**; the progress forecast uses it.

17. Stay with the rig for the first **1,000 cycles**, about 2 h 20 min.

18. Put up the gate notices (section 7) and leave the rig running.

##### 9.3 Running and daily checks

Every working day at the start of the shift, sheet **3 Daily**. Stay outside the fence: opening a gate trips the rig. On Mondays, go through the log for the whole weekend.

1.  Enter the time, your initials and the six station counters.

2.  Read the lowest and highest temperature and humidity since the last check from VL-0610. Limits: **70 to 80 °F, 30 to 65% RH.** If either is outside now, park the rig, log it on sheet 4 Stops and tell B. Vargas. Restart when the room is back within limits. I. Peterson decides about any cycles already run outside them.

3.  Read the six heater currents. Each must be **0.80 to 1.01 A**.

4.  From the rig log since the last check, enter the number of openings flagged more than 0.2 s off, and the shortest and longest type A closing times. Openings that drift usually mean air or strap, not the door. Closing times should stay between **1.2 and 4.0 s**.

5.  Watch one full set of ten cycles on every door. Each door must open fully, stay in hold-open on the stocking cycle until it is pushed, and then close and seal by itself with the strap slack. The rig has no alarm for a door that leaves hold-open early, so this has to be seen.

6.  Look at the glass, gasket, handle, hinges, heater lead and ground strap of every door. Enter OK or Fault.

7.  If something looks wrong and you cannot see it from outside, park the rig with doors closed, lock out and look closer. Do not touch, tighten or clean the door.

8.  Check that both regulator stops are still locked and both gates are shut.

9.  Read DAY RESULT. If it says **ACTION**, tell B. Vargas the same day. If the schedule says **LATE**, tell H. Collins and A. Lawson as well.

10. Save the workbook and copy the rig log to the lab server folder TP-1187.

**Rig service,** at 100,000, 200,000, 300,000, 400,000 and 500,000 cycles, sheet **5 Service**. About two hours.

11. Lock out V-41, DS-4 and LP-4 circuit 12.

12. Change all six straps. Do not touch the doors.

13. Check the sheave bearings and the bumper rubber. Replace worn parts.

14. Drain the air filter.

15. Set the strap slack to **1/4 to 3/4 in.** (step 9.2.4).

16. Clear the lockout. Check **45 ± 2 psi** on both frames with VL-0502, and the strap pull at each station, **14.5 to 16.0 lbf**, as in steps 9.2.3 to 9.2.7.

17. Lock out, take the load cell out and check the slack again.

18. Restart and check the opening times over the next ten cycles. After an inspection, wait for hold point H4 first.

19. If a service would fall on a night or weekend, H. Collins may bring it forward to a working day. The next one still comes no more than 100,000 cycles later, so change the N_STOP values and note it on sheet 5. Never move the 30,000, 150,000 or 300,000 inspections.

##### 9.4 Inspections

| **At this count**   | **30,000** | **150,000** | **300,000** | **400,000** | **500,000** | **575,000** |
|---------------------|------------|-------------|-------------|-------------|-------------|-------------|
| **Sheet**           | 2-30k      | 2-150k      | 2-300k      | 2-400k      | 2-500k      | 2-575k      |
| **Planned day**     | Tue 15 SEP | Mon 28 SEP  | Thu 15 OCT  | Tue 27 OCT  | Mon 09 NOV  | Mon 16 NOV  |
| **Rig service too** | –          | –           | Yes         | Yes         | Yes         | –           |

1.  The rig parks by itself with doors closed. If nobody is there, it waits for the next working day.


… (the rest is in the original file)
