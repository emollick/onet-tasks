# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Corvane\_robot\_load\_template.xlsx

[Open the file](inputs/Corvane_robot_load_template.xlsx) · Excel workbook, 10 KB

**Sheet: Read\_Me**

- Corvane CMMS - robot history load template
- Prepared by Ruth Santos, Maintenance Systems. Load date 12/01/2026.
- 1. Do not rename tabs or change the column headings. Extra columns go to the right of the last one.
- 2. Dates as real dates. Hours as numbers.
- 3. Service\_History: one row for each completed job on each robot, oldest first, from commissioning to 11/18/2026. Cancelled and open work orders are not loaded. A job entered twice is loaded once.
- 4. Arm\_Hours is the running total for the arm since commissioning. Corvane keeps one running total per robot and rejects a row if the figure is lower than an earlier row for that robot. If no reading was taken, work it out from the nearest readings.
- 5. Component\_Register: the tracked component fitted in each position now, one row each.
- 6. PM\_Status: one row per robot per PM code, 56 rows, as of 11/18/2026. Corvane schedules from these, so whatever is in Last\_Done is what it will count from.
- 7. Record\_Queries: anything where the load differs from MaintTrak, or that the records cannot settle.
- 8. Allowed values are on the Lists tab.

**Sheet: Service\_History**

| Robot | Completed\_Date | Job\_Type | PM\_Code | Description | Arm\_Hours | Performed\_By | Labour\_Hrs | Serial\_Out | Serial\_In | Source\_Ref | Record\_Status | Remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|

**Sheet: Component\_Register**

| Robot | Component | Position | Serial\_No | Fitted\_Date | Arm\_Hours\_At\_Fit | Hours\_In\_This\_Position | Total\_Component\_Hours | Previous\_Serial | Source\_Ref | Remarks |
|---|---|---|---|---|---|---|---|---|---|---|

**Sheet: PM\_Status**

| Robot | PM\_Code | Last\_Done\_Date | Last\_Done\_Arm\_Hours | Hours\_Since | Limit\_By\_Date | Limit\_By\_Hours\_Date | Next\_Due | Status | Source\_Ref | Remarks |
|---|---|---|---|---|---|---|---|---|---|---|

**Sheet: Shutdown\_List**

| Order | Robot | Job | When | Plan\_Hours | Parts | Reason | Sign\_Off\_Needed |
|---|---|---|---|---|---|---|---|

**Sheet: Record\_Queries**

| Query\_No | Robot | MaintTrak\_Ref | MaintTrak\_Says | Load\_File\_Says | Evidence | Action\_Needed | Owner |
|---|---|---|---|---|---|---|---|

**Sheet: Lists**

| Robot | Job\_Type | PM\_Code | Component | Record\_Status | Status |
|---|---|---|---|---|---|
| R-01 | PM | P1 | ARM | AS RECORDED | OK |
| R-02 | CM | P2 | CONTROLLER | CORRECTED | DUE BY 02/13/2027 |
| R-03 | MOD | P3 | MAIN BOARD | ADDED | OVERDUE |
| R-04 |   | P4 | WRIST UNIT | NOT SUPPORTED |   |
| R-05 |   | P5 | SERVO MOTOR |   |   |
| R-06 |   | P6 | CABLE HARNESS |   |   |
| R-07 |   | P7 |   |   |   |
| R-08 |   |   |   |   |   |

## MS-114\_robot\_maintenance\_standard\_rev4.pdf

[Open the file](inputs/MS-114_robot_maintenance_standard_rev4.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
MS-114 rev 4 - Tilden & Shaw Seafoods
Page 1
Tilden & Shaw Seafoods - Maintenance Standard
MS-114   Robot Maintenance and Service Records
Revision 4  |  Effective 01/05/2026  |  Owner: Maintenance and Reliability Manager
1. Scope
FANUC robots R-01 to R-08 at Drydock Avenue. Grippers, conveyors and guarding are covered by their own
standards except where a robot safety function depends on them.
2. Hours
"Hours" in this standard means servo-on time. A robot's running total is the servo-on time of the arm since
commissioning. Intervals on replaced components run from the date that component was fitted. For forecasting, use
the average daily servo-on hours over about the last 90 days.
3. Preventive maintenance tasks
Where both limits are given, the task is due at whichever comes first.
Code
Task
Interval
What complete means
Plan hours
P1
Quarterly inspection
3 months
Visual and noise check, leaks, dress pack, gripper
bolts, cabinet filters
1.5
P2
Annual inspection
12 months
P1 plus connectors, brakes, hard stops, cabinet
fans, pendant switches
4
P3
Arm (encoder) battery
replacement
12 months
All 4 cells replaced, box dated
1
P4
Reducer grease
replacement
36 months or 11,520
h
Every gearbox purged with new grease until clean at
the outlet, pressure relieved, plugs resealed
M-410iC 10;
R-2000iC 11;
M-710iC 8
P5
Cable harness
replacement
48 months or 15,360
h
Mechanical unit harness replaced, full range run in
T1
8
P6
Main board battery
replacement
48 months
Battery replaced
0.5
P7
Controller backup
6 months, and after
any change to
motors, mastering,
DCS or controller
hardware
All-of-above and image, on the server and opened to
check
0.5
P1, P3, P6 and P7 and any job of 2 hours or less fit a Sunday stop. P2, P4 and P5 need a longer outage.
4. Planning data
Job
Plan hours / quantity
Mastering one or more axes, with RS-2 sheet
2 h
DCS parameter load, zone stop test, RS-2 sheet
2 h
Program position check and touch-up
2 h
Extra purge where a gearbox holds contaminated or wrong grease
add 4 h and double the grease
P4 grease quantity, whole robot
M-410iC 14 kg; R-2000iC 12 kg; M-710iC 6 kg
5. Lubricants
Use
Grease
Stock No
Robot reducers and gearboxes, all models
Kyodo Yushi Vigogrease RE0
GR-RE0-16
Gripper rods, conveyor bearings, anything above open
product
Food grade H1, aluminum complex
GR-H1-400

--- page 2 of 2 ---
MS-114 rev 4 - Tilden & Shaw Seafoods
Page 2
6. Running past an interval
P2, P4 and P5 may run up to 10 percent past the limit that comes due first, in hours or in months. This needs form
RS-7, signed by the Maintenance and Reliability Manager and the Plant Manager before that limit is reached. One
extension per interval. No other task can be extended. A task past its limit without a signed RS-7 is overdue and goes
into the next outage.
7. Return to service
An RS-2 sheet is filled in after any motor, reducer or wrist unit change, any other work that disturbs an encoder, and
any DCS change. The sheet is the reference for the robot until a newer one replaces it.
8. Records
One record per completed job per robot. Original records are never edited or deleted. If a record is wrong, the
correction refers to the original number and gives the evidence. A PM is credited only where there is evidence the task
was completed as defined in section 3. Tracked components are followed by serial number: arm, controller, main
board, wrist unit (M-710iC only), J1, J2 and J3 servo motors, cable harness.
Revision history
Rev
Date
Change
2
12/04/2023
P4 interval raised from 18 to 36 months / 11,520 h
3
02/10/2025
RS-2 sheet made compulsory after motor changes
4
01/05/2026
Form RS-7 and 10 percent limit added
```

## MaintTrak\_WO\_export\_robots\_2026-11-18.csv

[Open the file](inputs/MaintTrak_WO_export_robots_2026-11-18.csv) · CSV table, 57 KB

| WO\_No | Status | Asset | Asset\_Desc | WO\_Type | PM\_Code | Opened | Closed | Description | Completion\_Notes | Tech | Labour\_Hrs | Meter\_At\_Close |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| W-010427 | CLOSED | R-01 | Palletizer Line 1 (chilled) | CM |   | 05/21/2022 | 05/21/2022 | Vacuum generator blocked | Cleaned, new silencer. | L. Murphy | 0.6 | 713 |
| W-010438 | CLOSED | R-01 | Palletizer Line 1 (chilled) | PM | P1 | 06/17/2022 | 06/26/2022 | Quarterly inspection | Done. Wiped down, no leaks at covers. | T. Harris | 1.2 | 1071 |
| W-010449 | CLOSED | R-02 | Palletizer Line 2 (chilled) | PM | P1 | 06/17/2022 | 06/26/2022 | Quarterly inspection | Done in Sunday stop. | R. Clark | 1.8 | 1224 |
| W-010464 | CLOSED | R-02 | Palletizer Line 2 (chilled) | CM |   | 07/03/2022 | 07/03/2022 | Vacuum cups replaced | Cups zone A replaced, vacuum back to normal. | L. Murphy | 0.7 | 1313 |
| W-010476 | CLOSED | R-03 | Palletizer Line 3 (freezer infeed) | PM | P1 | 07/05/2022 | 07/10/2022 | Quarterly inspection | No defects. Gripper bolts checked. | R. Clark | 1.5 |   |
| W-010487 | CLOSED | R-03 | Palletizer Line 3 (freezer infeed) | CM |   | 08/06/2022 | 08/06/2022 | Air leak at gripper | Split hose replaced at manifold. | L. Murphy | 1.0 | 1063 |
| W-010498 | CLOSED | R-01 | Palletizer Line 1 (chilled) | PM | P1 | 09/12/2022 | 09/18/2022 | Quarterly inspection | All good | T. Harris | 1.5 | 1934 |
| W-010514 | CLOSED | R-01 | Palletizer Line 1 (chilled) | CM |   | 09/24/2022 | 09/24/2022 | Case-present sensor fault | Photo eye replaced and aligned. | T. Harris | 0.6 | 2000 |
| W-010518 | CLOSED | R-02 | Palletizer Line 2 (chilled) | PM | P1 | 09/22/2022 | 09/25/2022 | Quarterly inspection | OK, slight oil film J2 cover, wiped, watch. | L. Murphy | 1.5 | 2375 |
| W-010522 | CLOSED | R-02 | Palletizer Line 2 (chilled) | PM | P7 | 09/19/2022 | 09/25/2022 | Controller backup | AOA/image to server R-folder. | L. Murphy | 0.5 |   |
| W-010533 | CLOSED | R-03 | Palletizer Line 3 (freezer infeed) | PM | P1 | 09/25/2022 | 10/02/2022 | Quarterly inspection | OK | L. Murphy | 1.5 | 1727 |
| W-010538 | CLOSED | R-01 | Palletizer Line 1 (chilled) | PM | P7 | 10/16/2022 | 10/23/2022 | Controller backup | AOA/image to server R-folder. | R. Clark | 0.5 | 2311 |
| W-010553 | CLOSED | R-03 | Palletizer Line 3 (freezer infeed) | CM |   | 11/14/2022 | 11/14/2022 | Air leak at gripper | Split hose replaced at manifold. | R. Clark | 1.0 | 2247 |
| W-010558 | CLOSED | R-05 | Case packer A | PM | P7 | 11/17/2022 | 11/20/2022 | Controller backup | AOA/image to server R-folder. | T. Harris | 0.5 | 818 |
| W-010569 | CLOSED | R-04 | Tub dumper A | PM | P1 | 11/24/2022 | 11/27/2022 | Quarterly inspection | OK, slight oil film J2 cover, wiped, watch. | R. Clark | 1.8 | 1018 |
| W-010583 | CLOSED | R-02 | Palletizer Line 2 (chilled) | CM |   | 12/02/2022 | 12/02/2022 | Vacuum generator blocked | Cleaned, new silencer. | R. Clark | 0.9 |   |
| W-010589 | CLOSED | R-06 | Case packer B | CM |   | 12/05/2022 | 12/05/2022 | Cabinet over-temperature warning | Filters replaced. | L. Murphy | 0.5 |   |
| W-010603 | CLOSED | R-01 | Palletizer Line 1 (chilled) | PM | P1 | 12/08/2022 | 12/11/2022 | Quarterly inspection | No defects. Gripper bolts checked. | T. Harris | 1.2 | 2824 |
| W-010620 | CLOSED | R-02 | Palletizer Line 2 (chilled) | PM | P1 | 12/13/2022 | 12/18/2022 | Quarterly inspection | No defects. Gripper bolts checked. | T. Harris | 1.8 | 3464 |
| W-010638 | CLOSED | R-03 | Palletizer Line 3 (freezer infeed) | PM | P7 | 12/13/2022 | 12/18/2022 | Controller backup | AOA/image to server R-folder. | L. Murphy | 0.5 | 2624 |
| W-010654 | CLOSED | R-05 | Case packer A | CM |   | 12/24/2022 | 12/24/2022 | Case-present sensor fault | Photo eye replaced. | L. Murphy | 0.9 | 1186 |
| W-010660 | CLOSED | R-03 | Palletizer Line 3 (freezer infeed) | PM | P1 | 12/19/2022 | 12/25/2022 | Quarterly inspection | All good | L. Murphy | 1.5 | 2712 |
| W-010673 | CLOSED | R-04 | Tub dumper A | CM |   | 12/31/2022 | 12/31/2022 | Air leak at gripper | Hose and fitting replaced. | L. Murphy | 0.9 | 1355 |
| W-010688 | CLOSED | R-02 | Palletizer Line 2 (chilled) | CM |   | 01/07/2023 | 01/07/2023 | Vacuum cups replaced | Cups zone B replaced, vacuum back to normal. | L. Murphy | 0.9 | 3722 |
| W-010707 | CLOSED | R-08 | Tub dumper B | CM |   | 01/09/2023 | 01/09/2023 | Cabinet over-temperature warning | Filters replaced. | L. Murphy | 0.3 |   |
| W-010720 | CLOSED | R-05 | Case packer A | PM | P1 | 01/08/2023 | 01/15/2023 | Quarterly inspection | Done. Wiped down, no leaks at covers. | R. Clark | 1.2 | 1421 |
| W-010729 | CLOSED | R-06 | Case packer B | PM | P1 | 01/11/2023 | 01/15/2023 | Quarterly inspection | No abnormal noise. Fan filters cleaned. | L. Murphy | 1.8 | 1700 |
| W-010730 | CLOSED | R-06 | Case packer B | PM | P1 | 01/11/2023 | 01/15/2023 | Quarterly inspection | No abnormal noise. Fan filters cleaned. | L. Murphy | 1.8 | 1700 |
| W-010737 | CLOSED | R-06 | Case packer B | CM |   | 01/21/2023 | 01/21/2023 | Washdown cover torn | Wrist cover replaced. | L. Murphy | 0.7 | 1789 |
| W-010752 | CLOSED | R-02 | Palletizer Line 2 (chilled) | CM |   | 01/28/2023 | 01/28/2023 | Gripper side clamp sticking | Bushings cleaned, food-grade lube on clamp rods. | L. Murphy | 0.7 | 4002 |
| W-010756 | CLOSED | R-08 | Tub dumper B | PM | P1 | 01/26/2023 | 01/29/2023 | Quarterly inspection | OK, slight oil film J2 cover, wiped, watch. | L. Murphy | 1.2 | 708 |
| W-010768 | CLOSED | R-04 | Tub dumper A | CM |   | 02/03/2023 | 02/03/2023 | Dress pack rubbing at J3 | Ties and sleeve replaced, rerouted. | L. Murphy | 0.9 | 1683 |
| W-010784 | CLOSED | R-07 | Tray loader Line 4 | PM | P1 | 02/09/2023 | 02/12/2023 | Quarterly inspection | All good | R. Clark | 1.5 | 1211 |
| W-010797 | CLOSED | R-08 | Tub dumper B | CM |   | 02/15/2023 | 02/15/2023 | Clamp pads worn | Pads replaced both sides. | T. Harris | 0.9 | 861 |
| W-010810 | CLOSED | R-04 | Tub dumper A | PM | P1 | 02/10/2023 | 02/19/2023 | Quarterly inspection | OK | L. Murphy | 1.2 | 1849 |
| W-010824 | CLOSED | R-04 | Tub dumper A | PM | P7 | 02/16/2023 | 02/19/2023 | Controller backup | Saved to server, opened on laptop to check. | R. Clark | 0.5 | 1849 |
| W-010829 | CLOSED | R-08 | Tub dumper B | PM | P7 | 02/21/2023 | 02/26/2023 | Controller backup | Saved to server, opened on laptop to check. | R. Clark | 0.5 | 969 |
| W-010848 | CLOSED | R-06 | Case packer B | CM |   | 03/11/2023 | 03/11/2023 | Washdown cover torn | Wrist cover replaced. | R. Clark | 0.8 | 2460 |
| W-010860 | CLOSED | R-01 | Palletizer Line 1 (chilled) | PM | P1 | 03/07/2023 | 03/12/2023 | Quarterly inspection | OK | L. Murphy | 1.5 |   |
| W-010878 | CLOSED | R-01 | Palletizer Line 1 (chilled) | PM | P2 | 03/08/2023 | 03/12/2023 | Annual inspection | Connectors, brakes, hard stops, fans, gripper checked per MS-114. | T. Harris | 4.0 |   |
| W-010896 | CLOSED | R-01 | Palletizer Line 1 (chilled) | PM | P3 | 03/07/2023 | 03/12/2023 | Arm battery replacement | 4 x D fitted. | R. Clark | 1.0 | 3802 |
| W-010904 | CLOSED | R-02 | Palletizer Line 2 (chilled) | PM | P1 | 03/11/2023 | 03/19/2023 | Quarterly inspection | All good | R. Clark | 1.8 | 4649 |
| W-010911 | CLOSED | R-02 | Palletizer Line 2 (chilled) | PM | P2 | 03/10/2023 | 03/19/2023 | Annual inspection | Connectors, brakes, hard stops, fans, gripper checked per MS-114. | L. Murphy | 4.0 | 4649 |
| W-010924 | CLOSED | R-02 | Palletizer Line 2 (chilled) | PM | P3 | 03/12/2023 | 03/19/2023 | Arm battery replacement | 4 cells replaced, date label on box. | L. Murphy | 1.0 | 4649 |
| W-010930 | CLOSED | R-03 | Palletizer Line 3 (freezer infeed) | PM | P1 | 03/16/2023 | 03/19/2023 | Quarterly inspection | No abnormal noise. Fan filters cleaned. | T. Harris | 1.8 | 3704 |
| W-010939 | CLOSED | R-02 | Palletizer Line 2 (chilled) | PM | P7 | 03/17/2023 | 03/26/2023 | Controller backup | AOA/image to server R-folder. | L. Murphy | 0.5 |   |
| W-010957 | CLOSED | R-06 | Case packer B | CM |   | 04/02/2023 | 04/02/2023 | Case-present sensor fault | Photo eye replaced. | T. Harris | 0.6 | 2755 |
| W-010964 | CLOSED | R-05 | Case packer A | PM | P1 | 04/05/2023 | 04/09/2023 | Quarterly inspection | No defects. Gripper bolts checked. | T. Harris | 1.5 | 2361 |
| W-010968 | CLOSED | R-06 | Case packer B | PM | P1 | 04/13/2023 | 04/16/2023 | Quarterly inspection | Done. Wiped down, no leaks at covers. | T. Harris | 1.8 |   |
| W-010985 | CLOSED | R-07 | Tray loader Line 4 | PM | P7 | 04/12/2023 | 04/16/2023 | Controller backup | Saved to server, opened on laptop to check. | R. Clark | 0.5 | 2008 |
| W-011001 | CLOSED | R-01 | Palletizer Line 1 (chilled) | PM | P7 | 04/15/2023 | 04/23/2023 | Controller backup | Saved to server, opened on laptop to check. | T. Harris | 0.5 | 4234 |
| W-011019 | CLOSED | R-06 | Case packer B | PM | P7 | 04/17/2023 | 04/23/2023 | Controller backup | AOA + image to server. | L. Murphy | 0.5 | 3032 |
| W-011022 | CLOSED | R-08 | Tub dumper B | PM | P1 | 04/20/2023 | 04/23/2023 | Quarterly inspection | No defects. Gripper bolts checked. | T. Harris | 1.8 | 1468 |
| W-011037 | CLOSED | R-03 | Palletizer Line 3 (freezer infeed) | PM | P2 | 04/25/2023 | 04/30/2023 | Annual inspection | Connectors, brakes, hard stops, fans, gripper checked per MS-114. | L. Murphy | 4.0 | 4187 |
| W-011043 | CLOSED | R-03 | Palletizer Line 3 (freezer infeed) | PM | P3 | 04/25/2023 | 04/30/2023 | Arm battery replacement | 4 x D fitted. | R. Clark | 0.5 | 4187 |
| W-011055 | CLOSED | R-05 | Case packer A | PM | P7 | 05/04/2023 | 05/07/2023 | Controller backup | AOA + image to server. | T. Harris | 0.5 | 2660 |
| W-011065 | CLOSED | R-07 | Tray loader Line 4 | CM |   | 05/10/2023 | 05/10/2023 | Cabinet over-temperature warning | Filters replaced. | R. Clark | 0.5 | 2291 |
| W-011072 | CLOSED | R-07 | Tray loader Line 4 | PM | P1 | 05/07/2023 | 05/14/2023 | Quarterly inspection | Dress pack ties x3 replaced. | T. Harris | 1.5 | 2344 |
| W-011091 | CLOSED | R-04 | Tub dumper A | PM | P1 | 05/15/2023 | 05/21/2023 | Quarterly inspection | Gripper finger pads worn, still inside limit. | R. Clark | 1.5 | 2718 |

… (347 more rows in the original file)

## Merrow\_field\_service\_reports\_2024-2026.pdf

[Open the file](inputs/Merrow_field_service_reports_2024-2026.pdf) · PDF, 17 KB

```
--- page 1 of 9 ---
Merrow Automation Services - copies supplied to customer
Page 1
MERROW AUTOMATION SERVICES
41 Cummings Park Road, Woburn, MA  |  FIELD SERVICE REPORT
Report
FSR-24-1187
Date
10/12/2024
Customer
Tilden & Shaw Seafoods, Drydock Ave, Boston
Engineer
M. Doyle
Robot
R-01  M-410iC/185  F218341
Hours on job
9.0
Subject
Contract service visit
Hour meter (servo-on)
9,795
Work carried out
Scheduled service visit, Line 1 down for the day. Site asked for J1-J4 reducer grease to be changed while we had the
robot.
Old grease drained, each gearbox purged with new Vigogrease RE0 until clean at the outlet, pressure relieved by
running axes at low speed, plugs refitted with new seals. Old grease dark, no chips on magnet. Grease supplied from
our truck, 14 kg used.
Robot returned to production 16:30.
Parts
RE0 grease 14 kg; plug seal kit
Engineer
M. Doyle
Customer
L. Murphy

--- page 2 of 9 ---
Merrow Automation Services - copies supplied to customer
Page 2
MERROW AUTOMATION SERVICES
41 Cummings Park Road, Woburn, MA  |  FIELD SERVICE REPORT
Report
FSR-25-0093
Date
01/17/2025
Customer
Tilden & Shaw Seafoods, Drydock Ave, Boston
Engineer
E. Duncan
Robot
R-06  M-710iC/50  F222019
Hours on job
8.5
Subject
Call-out: collision
Hour meter (servo-on)
11,380
Work carried out
Robot drove into jammed tote at infeed. J5 housing cracked, J6 will not turn by hand.
Removed wrist unit WU-2109. Fitted customer spare WU-1874 (new, unused). J5 and J6 mastered at witness marks
with L. Murphy. J1-J4 marks checked, all line up. Counts on site sheet.
WU-2109 to come to our bench for rebuild.
Parts
Customer spare wrist WU-1874
Engineer
E. Duncan
Customer
L. Murphy

--- page 3 of 9 ---
Merrow Automation Services - copies supplied to customer
Page 3
MERROW AUTOMATION SERVICES
41 Cummings Park Road, Woburn, MA  |  FIELD SERVICE REPORT
Report
FSR-25-0162
Date
02/08/2025
Customer
Tilden & Shaw Seafoods, Drydock Ave, Boston
Engineer
E. Duncan
Robot
R-02  M-410iC/185  F218342
Hours on job
10.0
Subject
Controller exchange
Hour meter (servo-on)
13,637
Work carried out
Wash water got into cabinet through a cut door seal. Corrosion on backplane and servo amp. Not economic to repair.
Installed refurbished R-30iB Plus controller S/N E24F01963, main board MB-2406-0085, new main board battery fitted
at our shop. Programs and setup loaded from customer backup. Master counts keyed in from commissioning sheet
and all axes checked at zero marks. DCS re-entered, tested with L. Murphy.
Old controller servo-on time at removal 13,637 h. Refurb unit came to us with time on it: servo-on 6,214 h, power-on
11,870 h at install. We do not clear timers.
Old controller E22C04418 taken for core credit.
Parts
Controller exchange unit; door seal
Engineer
E. Duncan
Customer
L. Murphy

--- page 4 of 9 ---
Merrow Automation Services - copies supplied to customer
Page 4
MERROW AUTOMATION SERVICES
41 Cummings Park Road, Woburn, MA  |  FIELD SERVICE REPORT
Report
FSR-25-0417
Date
04/22/2025
Customer
Tilden & Shaw Seafoods, Drydock Ave, Boston
Engineer
P. Anselmo
Robot
Shop bench
Hours on job
14.0
Subject
Wrist unit rebuild WU-2109
Hour meter (servo-on)
n/a
Work carried out
Unit received 01/22/2025 from Tilden & Shaw.
Cracked J5 housing replaced. J5 and J6 reducers, bearings and seals replaced new. Filled with RE0. Backlash after
rebuild J5 0.9 arc-min, J6 1.1 arc-min. Run-in 8 h on stand.
Returned to customer storeroom as a rebuilt spare.
Parts
Housing, J5/J6 reducer set, seals
Engineer
P. Anselmo
Customer
(by mail)

--- page 5 of 9 ---
Merrow Automation Services - copies supplied to customer
Page 5
MERROW AUTOMATION SERVICES
41 Cummings Park Road, Woburn, MA  |  FIELD SERVICE REPORT
Report
FSR-25-1033
Date
11/05/2025
Customer
Tilden & Shaw Seafoods, Drydock Ave, Boston
Engineer
P. Anselmo
Robot
Shop bench
Hours on job
2.5
Subject
Wrist unit inspection WU-2107
Hour meter (servo-on)
n/a
Work carried out
Unit received 10/22/2025. Tag wired to it reads 'case packer A'.
J5 backlash 6.8 arc-min, reducer teeth pitted, bore worn. Housing not reusable. Rebuild would cost more than a new
unit.
Scrapped with customer's OK (N. Black, by phone 11/04).
Parts
None
Engineer
P. Anselmo
Customer
(by mail)

--- page 6 of 9 ---
Merrow Automation Services - copies supplied to customer
Page 6
MERROW AUTOMATION SERVICES
41 Cummings Park Road, Woburn, MA  |  FIELD SERVICE REPORT
Report
FSR-26-0340
Date
04/18/2026
Customer
Tilden & Shaw Seafoods, Drydock Ave, Boston
Engineer
P. Anselmo
Robot
R-04  R-2000iC/165F  F221560
Hours on job
5.0
Subject
Clamp gripper cylinders
Hour meter (servo-on)
13,050
Work carried out
Both clamp cylinders leaking by. Rebuilt with seal kits, replaced four hoses. Clamp force checked 1,150 N.
Robot itself not touched.
Parts
Cylinder seal kits x2, hoses x4
Engineer
P. Anselmo
Customer
T. Harris

--- page 7 of 9 ---
Merrow Automation Services - copies supplied to customer
Page 7
MERROW AUTOMATION SERVICES
41 Cummings Park Road, Woburn, MA  |  FIELD SERVICE REPORT
Report
FSR-26-0588
Date
06/11/2026
Customer
Tilden & Shaw Seafoods, Drydock Ave, Boston
Engineer
E. Duncan
Robot
R-07  M-710iC/50  F223144
Hours on job
6.5
Subject
J3 servo motor
Hour meter (servo-on)
16,538
Work carried out
J3 motor hot, repeat SRVO-046. Motor C2211-0106 removed, C2611-0159 fitted with new O-ring. Reducer not
opened. About 150 ml of RE0 lost at the flange was topped up.
Motor carries its own pulsecoder, so J3 was mastered again at the zero mark. New count written on site RS-2 sheet.
Cycle run with product, placement good.
Customer changed arm batteries while we were there.
Parts
Customer stock motor
Engineer
E. Duncan
Customer
L. Murphy

--- page 8 of 9 ---
Merrow Automation Services - copies supplied to customer
Page 8
MERROW AUTOMATION SERVICES
41 Cummings Park Road, Woburn, MA  |  FIELD SERVICE REPORT
Report
FSR-26-0702
Date
07/22/2026
Customer
Tilden & Shaw Seafoods, Drydock Ave, Boston
Engineer
E. Duncan
Robot
R-07  M-710iC/50  F223144
Hours on job
6.0
Subject
Infeed C7 relocation and DCS change
Hour meter (servo-on)
17,023
Work carried out
Moved infeed conveyor C7 and the guard line 24 in toward the robot to open up a standing tray-load position on the
aisle side. Operators now stand on the outside of that guard.
DCS Cartesian position check zone 1 X+ limit changed from 1650 mm to 1040 mm so arm and tool stop inside the
new guard line. Parameters applied, stop tested in T1 and AUTO at full speed with product. Signature on RS-2 sheet.
TRAY_MAIN and TRAY_ALT pick positions re-taught for the new conveyor position. R. Clark took a backup when we
finished.
Parts
Guard panels x3, fixings
Engineer
E. Duncan
Customer
R. Clark

--- page 9 of 9 ---
Merrow Automation Services - copies supplied to customer
Page 9
MERROW AUTOMATION SERVICES
41 Cummings Park Road, Woburn, MA  |  FIELD SERVICE REPORT
Report
FSR-26-0871
Date
09/16/2026
Customer
Tilden & Shaw Seafoods, Drydock Ave, Boston
Engineer
E. Duncan
Robot
R-07  M-710iC/50  F223144
Hours on job
5.0
Subject
Call-out: controller will not boot
Hour meter (servo-on)
15,351
Work carried out
Arrived 08:50. Controller dead since previous night, pendant blank. Main board failed. Tried known good memory
card, same.
Main board MB-2605-0440 fitted with new battery. Old board MB-2210-0652 would not power up so nothing could be
read from it.
Restored image from newest backup on customer server, folder R-07_2026-03-09. Pulse mismatch on all axes at first
start, reset with RES_PCA and power cycled. Applied DCS parameters. Pick positions for C7 touched up, trays tested
by TH.
Mastering not needed, data came in with the backup. New as-left backup put on server. Robot handed over running
13:40. Hour meter below is as read after the restore.
Parts
Main board, battery
Engineer
E. Duncan
Customer
T. Harris
```

## PM\_tracker\_L\_Murphy\_2026-11-02.xlsx

[Open the file](inputs/PM_tracker_L_Murphy_2026-11-02.xlsx) · Excel workbook, 8 KB

**Sheet: PM tracker**

| Robot PM tracker - L. Murphy |   |   |   | As of | 2026-11-02 |   |   |
|---|---|---|---|---|---|---|---|
| Robot | PM | Last done | Meter then | Meter now | Hours since | Next due | Status |
| R-01 | P1 | 2026-09-20 |   |   |   | 2026-12-20 | OK |
| R-01 | P2 | 2026-03-15 |   |   |   | 2027-03-15 | OK |
| R-01 | P3 | 2026-03-15 |   |   |   | 2027-03-15 | OK |
| R-01 | P4 | none on file | 0 | 17881 | 17881 | over hours | OVERDUE |
| R-01 | P5 | 2025-12-27 | 14557 | 17881 | 3324 | 2029-05-12 | OK |
| R-01 | P6 | 2026-03-15 |   |   |   | 2030-03-15 | OK |
| R-01 | P7 | 2026-09-20 |   |   |   | 2027-03-20 | OK |
| R-02 | P1 | 2026-10-18 |   |   |   | 2027-01-18 | OK |
| R-02 | P2 | 2026-03-22 |   |   |   | 2027-03-22 | OK |
| R-02 | P3 | 2026-03-22 |   |   |   | 2027-03-22 | OK |
| R-02 | P4 | 2024-06-15 | 10467 | 14531 | 4064 | 2027-06-15 | OK |
| R-02 | P5 | 2025-02-08 | 6214 | 14531 | 8317 | 2028-04-23 | OK |
| R-02 | P6 | none on file |   |   |   | 2026-03-21 | OVERDUE |
| R-02 | P7 | 2026-08-23 |   |   |   | 2027-02-23 | OK |
| R-03 | P1 | 2026-10-04 |   |   |   | 2027-01-04 | OK |
| R-03 | P2 | 2026-05-03 |   |   |   | 2027-05-03 | OK |
| R-03 | P3 | 2026-05-03 |   |   |   | 2027-05-03 | OK |
| R-03 | P4 | 2026-02-21 | 16325 | 19299 | 2974 | 2028-08-17 | OK |
| R-03 | P5 | 2025-11-29 | 15311 | 19299 | 3988 | 2029-03-22 | OK |
| R-03 | P6 | 2026-05-03 |   |   |   | 2030-05-03 | OK |
| R-03 | P7 | 2026-10-04 |   |   |   | 2027-04-04 | OK |
| R-04 | P1 | 2026-10-11 |   |   |   | 2027-01-11 | OK |
| R-04 | P2 | 2026-07-26 |   |   |   | 2027-07-26 | OK |
| R-04 | P3 | 2026-05-19 |   |   |   | 2027-05-19 | OK |
| R-04 | P4 | 2025-05-17 | 9719 | 14970 | 5251 | 2028-02-24 | OK |
| R-04 | P5 | 2026-07-04 | 13800 | 14970 | 1170 | 2029-10-25 | OK |
| R-04 | P6 | 2026-07-26 |   |   |   | 2030-07-26 | OK |
| R-04 | P7 | 2026-07-05 |   |   |   | 2027-01-05 | OK |
| R-05 | P1 | 2026-09-13 |   |   |   | 2026-12-13 | OK |
| R-05 | P2 | 2026-09-13 |   |   |   | 2027-09-13 | OK |
| R-05 | P3 | 2026-09-13 |   |   |   | 2027-09-13 | OK |
| R-05 | P4 | 2024-09-21 | 8183 | 33854 | 25671 | over hours | OVERDUE |
| R-05 | P5 | none on file | 0 | 33854 | 33854 | over hours | OVERDUE |
| R-05 | P6 | 2026-09-13 |   |   |   | 2030-09-13 | OK |
| R-05 | P7 | 2026-09-14 |   |   |   | 2027-03-14 | OK |
| R-06 | P1 | 2026-09-06 |   |   |   | 2026-12-06 | OK |
| R-06 | P2 | 2026-09-06 |   |   |   | 2027-09-06 | OK |
| R-06 | P3 | 2025-08-10 |   |   |   | 2026-08-10 | OVERDUE |
| R-06 | P4 | 2024-11-30 | 10732 | 20259 | 9527 | 2027-04-01 | OK |
| R-06 | P5 | 2025-10-18 | 15086 | 20259 | 5173 | 2028-12-21 | OK |
| R-06 | P6 | 2026-09-06 |   |   |   | 2030-09-06 | OK |
| R-06 | P7 | 2026-09-06 |   |   |   | 2027-03-06 | OK |
| R-07 | P1 | 2026-08-16 |   |   |   | 2026-11-16 | DUE |
| R-07 | P2 | 2025-11-02 |   |   |   | 2026-11-02 | DUE |
| R-07 | P3 | 2026-06-11 |   |   |   | 2027-06-11 | OK |
| R-07 | P4 | 2024-03-16 | 6144 | 15931 | 9787 | 2027-03-12 | OK |
| R-07 | P5 | 2026-02-14 | 15060 | 15931 | 871 | 2029-11-17 | OK |
| R-07 | P6 | none on file |   |   |   | 2026-11-07 | DUE |
| R-07 | P7 | 2026-03-09 |   |   |   | 2026-09-09 | OVERDUE |
| R-08 | P1 | 2026-11-01 |   |   |   | 2027-02-01 | OK |
| R-08 | P2 | 2026-11-01 |   |   |   | 2027-11-01 | OK |
| R-08 | P3 | 2026-08-15 |   |   |   | 2027-08-15 | OK |
| R-08 | P4 | 2023-11-25 | 3427 | 13538 | 10111 | 2026-11-25 | DUE |
| R-08 | P5 | 2026-08-15 | 12794 | 13538 | 744 | 2029-11-27 | OK |
| R-08 | P6 | 2026-08-15 |   |   |   | 2030-08-15 | OK |
| R-08 | P7 | 2026-07-12 |   |   |   | 2027-01-12 | OK |

**Sheet: Thanksgiving**

| Robot | Job | Hours | Who |
|---|---|---|---|
| R-01 | P4 grease | 10 | TH / RC |
| R-05 | P4 grease | 8 | TH / RC |
| R-08 | P4 grease | 11 | TH / RC |
| R-06 | P3 batteries | 1 | RC |
|   | Total | 30 |   |
| R-05 harness waiting on part, PO 88134. |   |   |   |

## RE\_Thanksgiving\_shutdown\_window.eml

[Open the file](inputs/RE_Thanksgiving_shutdown_window.eml) · email, 2 KB

```
From: Beatriz Howard <bhoward@tildenshaw.com>
To: Kavita Hawkins <khawkins@tildenshaw.com>
Cc: Victoria Turner <vturner@tildenshaw.com>, Nancy Black <nblack@tildenshaw.com>
Date: Tue, 17 Nov 2026 16:22:08 -0500
Subject: RE: Thanksgiving shutdown - maintenance window

Kavita,

Agreed on the window. One page back from you on what you're doing with it and anything you need me to sign. I'm in the building through Tuesday night and away from Wednesday the 25th, so get signatures before then.

After this we run flat out to Christmas Eve and I'm not giving up any line for a planned outage in December unless you show me why. Sunday two-hour stops carry on as normal. Next proper window is Presidents' Day weekend, Sat Feb 13 to Mon Feb 15, all lines.

If Line 4 ever loses the tray loader we can hand load with three people from the agency at about 60 percent rate. Not cheap, but it runs.

Beatriz Howard
Plant Manager

-----Original Message-----
From: Kavita Hawkins
Sent: Tuesday, November 17, 2026 11:48 AM
To: Beatriz Howard
Cc: Victoria Turner; Nancy Black
Subject: RE: Thanksgiving shutdown - maintenance window

Beatriz,

Robots get the floor Thu Nov 26 06:00 and hand back to sanitation Sat Nov 28 18:00. I have Tyler and Raul, two ten-hour shifts each, so 40 tech-hours. No more overtime in the budget. Emma Duncan says Merrow is shut from Wed Nov 25 and back Mon Nov 30, so no contract help.

Facilities are opening up MCC-4 on the Friday for breaker testing. That takes 480 V off the whole tub dump room, both robots, 06:00 to 18:00 Fri Nov 27. Everything else stays live.

Kavita

-----Original Message-----
From: Victoria Turner
Sent: Tuesday, November 17, 2026 9:15 AM
To: Kavita Hawkins; Beatriz Howard
Subject: RE: Thanksgiving shutdown - maintenance window

Fine from EHS. Usual lockout permits, one per robot, to me by end of day Tuesday. The new stand at Line 4 tray load passed its ergonomic review last month, people on it both shifts, no changes needed there.

Victoria Turner
EHS Manager

-----Original Message-----
From: Nancy Black
Sent: Monday, November 16, 2026 2:37 PM
To: Kavita Hawkins
Subject: Thanksgiving shutdown - maintenance window

Four pails of the robot grease on the shelf and eight D cells. Count sheet is in the ledger file. Merrow confirmed the R-05 harness for Dec 18, they will not do better.

Nancy
Storeroom
```

## RS-2\_mastering\_DCS\_sheets\_binder.pdf

[Open the file](inputs/RS-2_mastering_DCS_sheets_binder.pdf) · PDF, 16 KB

```
--- page 1 of 8 ---
Tilden & Shaw Seafoods - Form RS-2 rev 2 - robot binder, Maintenance office
Page 1
RS-2   MASTERING AND DCS AS-LEFT SHEET
Sheet
RS2-220314-01
Date
03/14/2022
Robot
R-01  M-410iC/185
Arm S/N
F218341
Reason
Commissioning
Axis
J1
J2
J3
J4
Master count
8135416
3688333
-9309294
5897181
DCS signature (total)
-1040662091
Zone 1 X+ limit
2450 mm
Note
As-left at handover.
Done by
Merrow / E. Duncan
Checked by
L. Murphy
RS-2   MASTERING AND DCS AS-LEFT SHEET
Sheet
RS2-220321-02
Date
03/21/2022
Robot
R-02  M-410iC/185
Arm S/N
F218342
Reason
Commissioning
Axis
J1
J2
J3
J4
Master count
-7642478
-9272729
-1477722
8825046
DCS signature (total)
-1909272574
Zone 1 X+ limit
2450 mm
Note
As-left at handover.
Done by
Merrow / E. Duncan
Checked by
L. Murphy

--- page 2 of 8 ---
Tilden & Shaw Seafoods - Form RS-2 rev 2 - robot binder, Maintenance office
Page 2
RS-2   MASTERING AND DCS AS-LEFT SHEET
Sheet
RS2-220502-03
Date
05/02/2022
Robot
R-03  M-410iC/185
Arm S/N
F219007
Reason
Commissioning
Axis
J1
J2
J3
J4
Master count
2845672
-2795132
1633751
9441609
DCS signature (total)
1485032220
Zone 1 X+ limit
2380 mm
Note
As-left at handover.
Done by
Merrow / E. Duncan
Checked by
L. Murphy
RS-2   MASTERING AND DCS AS-LEFT SHEET
Sheet
RS2-220815-04
Date
08/15/2022
Robot
R-04  R-2000iC/165F
Arm S/N
F221560
Reason
Commissioning
Axis
J1
J2
J3
J4
J5
J6
Master count
-8348151
-9235688
9277242
-2229977
6720944
-5336706
DCS signature (total)
-1572344796
Zone 1 X+ limit
2100 mm
Note
As-left at handover.
Done by
Merrow / E. Duncan
Checked by
L. Murphy

--- page 3 of 8 ---
Tilden & Shaw Seafoods - Form RS-2 rev 2 - robot binder, Maintenance office
Page 3
RS-2   MASTERING AND DCS AS-LEFT SHEET
Sheet
RS2-220912-05
Date
09/12/2022
Robot
R-05  M-710iC/50
Arm S/N
F222018
Reason
Commissioning
Axis
J1
J2
J3
J4
J5
J6
Master count
-7581425
-5218836
-3376146
4486010
7433501
-4335891
DCS signature (total)
-787041187
Zone 1 X+ limit
1580 mm
Note
As-left at handover.
Done by
Merrow / E. Duncan
Checked by
L. Murphy
RS-2   MASTERING AND DCS AS-LEFT SHEET
Sheet
RS2-220912-06
Date
09/12/2022
Robot
R-06  M-710iC/50
Arm S/N
F222019
Reason
Commissioning
Axis
J1
J2
J3
J4
J5
J6
Master count
-7521674
-4467941
-2425075
2222499
5587264
-8135199
DCS signature (total)
-1472653278
Zone 1 X+ limit
1580 mm
Note
As-left at handover.
Done by
Merrow / E. Duncan
Checked by
L. Murphy

--- page 4 of 8 ---
Tilden & Shaw Seafoods - Form RS-2 rev 2 - robot binder, Maintenance office
Page 4
RS-2   MASTERING AND DCS AS-LEFT SHEET
Sheet
RS2-221107-07
Date
11/07/2022
Robot
R-07  M-710iC/50
Arm S/N
F223144
Reason
Commissioning
Axis
J1
J2
J3
J4
J5
J6
Master count
-1349382
6047880
6844345
-4831734
4984479
-4103439
DCS signature (total)
-1446910974
Zone 1 X+ limit
1650 mm
Note
As-left at handover.
Done by
Merrow / E. Duncan
Checked by
L. Murphy
RS-2   MASTERING AND DCS AS-LEFT SHEET
Sheet
RS2-221114-08
Date
11/14/2022
Robot
R-08  R-2000iC/165F
Arm S/N
F223290
Reason
Commissioning
Axis
J1
J2
J3
J4
J5
J6
Master count
-3788948
2831650
-6781318
-9042290
1493210
-2006835
DCS signature (total)
-1302483795
Zone 1 X+ limit
2100 mm
Note
As-left at handover.
Done by
Merrow / E. Duncan
Checked by
L. Murphy

--- page 5 of 8 ---
Tilden & Shaw Seafoods - Form RS-2 rev 2 - robot binder, Maintenance office
Page 5
RS-2   MASTERING AND DCS AS-LEFT SHEET
Sheet
RS2-240817-03
Date
08/17/2024
Robot
R-03  M-410iC/185
Arm S/N
F219007
Reason
J1 servo motor replaced
Axis
J1
J2
J3
J4
Master count
3286813
-2795132
1633751
9441609
DCS signature (total)
1485032220
Zone 1 X+ limit
2380 mm
Note
J1 single axis mastered at witness mark. DCS not touched.
Done by
L. Murphy
Checked by
T. Harris
RS-2   MASTERING AND DCS AS-LEFT SHEET
Sheet
RS2-250117-06
Date
01/17/2025
Robot
R-06  M-710iC/50
Arm S/N
F222019
Reason
Wrist unit replaced after collision
Axis
J1
J2
J3
J4
J5
J6
Master count
-7521674
-4467941
-2425075
2222499
5999502
-8423504
DCS signature (total)
-1472653278
Zone 1 X+ limit
1580 mm
Note
J5, J6 mastered at witness marks. J1-J4 checked, marks line up.
Done by
L. Murphy
Checked by
Merrow / E. Duncan

--- page 6 of 8 ---
Tilden & Shaw Seafoods - Form RS-2 rev 2 - robot binder, Maintenance office
Page 6
RS-2   MASTERING AND DCS AS-LEFT SHEET
Sheet
RS2-250208-02
Date
02/08/2025
Robot
R-02  M-410iC/185
Arm S/N
F218342
Reason
Controller exchange
Axis
J1
J2
J3
J4
Master count
-7642478
-9272729
-1477722
8825046
DCS signature (total)
1293202431
Zone 1 X+ limit
2450 mm
Note
Counts keyed in from commissioning sheet, all marks line up at zero. DCS
re-entered and tested.
Done by
Merrow / E. Duncan
Checked by
L. Murphy
RS-2   MASTERING AND DCS AS-LEFT SHEET
Sheet
RS2-250308-01
Date
03/08/2025
Robot
R-01  M-410iC/185
Arm S/N
F218341
Reason
J2 servo motor replaced
Axis
J1
J2
J3
J4
Master count
8135416
3864039
-9309294
5897181
DCS signature (total)
-1040662091
Zone 1 X+ limit
2450 mm
Note
J2 single axis mastered at witness mark.
Done by
L. Murphy
Checked by
R. Clark

--- page 7 of 8 ---
Tilden & Shaw Seafoods - Form RS-2 rev 2 - robot binder, Maintenance office
Page 7
RS-2   MASTERING AND DCS AS-LEFT SHEET
Sheet
RS2-251018-05
Date
10/18/2025
Robot
R-05  M-710iC/50
Arm S/N
F222018
Reason
Wrist unit replaced (J5 backlash)
Axis
J1
J2
J3
J4
J5
J6
Master count
-7581425
-5218836
-3376146
4486010
7135112
-3971673
DCS signature (total)
-787041187
Zone 1 X+ limit
1580 mm
Note
J5, J6 mastered at witness marks.
Done by
T. Harris
Checked by
L. Murphy
RS-2   MASTERING AND DCS AS-LEFT SHEET
Sheet
RS2-260611-07
Date
06/11/2026
Robot
R-07  M-710iC/50
Arm S/N
F223144
Reason
J3 servo motor replaced
Axis
J1
J2
J3
J4
J5
J6
Master count
-1349382
6047880
6726539
-4831734
4984479
-4103439
DCS signature (total)
-1446910974
Zone 1 X+ limit
1650 mm
Note
J3 mastered at zero, marks line up. DCS not touched.
Done by
Merrow / E. Duncan
Checked by
L. Murphy

--- page 8 of 8 ---
Tilden & Shaw Seafoods - Form RS-2 rev 2 - robot binder, Maintenance office
Page 8
RS-2   MASTERING AND DCS AS-LEFT SHEET
Sheet
RS2-260722-07
Date
07/22/2026
Robot
R-07  M-710iC/50
Arm S/N
F223144
Reason
DCS zone 1 changed, C7 conveyor move
Axis
J1
J2
J3
J4
J5
J6
Master count
-1349382
6047880
6726539
-4831734
4984479
-4103439
DCS signature (total)
1347094957
Zone 1 X+ limit
1040 mm
Note
X+ limit 1650 to 1040. Stop tested in T1 and AUTO at new guard line.
Done by
Merrow / E. Duncan
Checked by
R. Clark
```

## controller\_snapshots\_2026-11-18.txt

[Open the file](inputs/controller_snapshots_2026-11-18.txt) · text, 15 KB

```
TILDEN & SHAW SEAFOODS - ROBOT CONTROLLER SNAPSHOT
Pulled over plant network 18-NOV-2026 05:40-06:25  (R. Clark)
All robots: mastering data, DCS verify summary, system timers, last alarms
==============================================================================

------------------------------------------------------------------------------
ROBOT R-01   M-410iC/185   F-No F218341   R-30iB Plus   Palletizer Line 1 (chilled)
------------------------------------------------------------------------------
SYSTEM TIMERS (h)
  Power-on time         38394.1
  Servo-on time         18095.1
  Running time          12847.5
  Waiting time           3438.1

MASTERING  $DMR_GRP[1].$MASTER_COUN   $MASTER_DONE=TRUE
  J1       8135416
  J2       3864039
  J3      -9309294
  J4       5897181

DCS VERIFY SUMMARY
  Signature total    -1040662091   (current = latched)
  Cart. position check  zone 1  ENABLE   X+ limit 2450.0 mm
  Status OK

ALARM HISTORY (newest first)
  17-NOV-26 16:23:54  SRVO-037 IMSTP input (Group:1)
  01-NOV-26 00:34:09  SRVO-050 Collision Detect alarm (G:1 A:4)
  24-OCT-26 13:02:27  SRVO-001 Operator panel E-stop
  24-OCT-26 05:40:19  SRVO-002 Teach pendant E-stop
  15-OCT-26 13:25:11  SRVO-004 Fence open
  09-OCT-26 20:41:17  SRVO-002 Teach pendant E-stop
  08-OCT-26 20:11:56  SRVO-002 Teach pendant E-stop
  05-OCT-26 11:20:45  SRVO-037 IMSTP input (Group:1)
  26-SEP-26 03:31:42  SRVO-007 External emergency stops
  12-SEP-26 01:22:28  SRVO-004 Fence open
  09-SEP-26 19:15:09  SRVO-001 Operator panel E-stop
  04-SEP-26 01:31:53  SRVO-001 Operator panel E-stop
  03-SEP-26 06:31:15  SRVO-007 External emergency stops
  03-SEP-26 06:22:49  SRVO-050 Collision Detect alarm (G:1 A:1)
  25-AUG-26 19:10:51  SRVO-001 Operator panel E-stop

------------------------------------------------------------------------------
ROBOT R-02   M-410iC/185   F-No F218342   R-30iB Plus   Palletizer Line 2 (chilled)
------------------------------------------------------------------------------
SYSTEM TIMERS (h)
  Power-on time         26431.3
  Servo-on time         14804.6
  Running time          10511.2
  Waiting time           2812.9

MASTERING  $DMR_GRP[1].$MASTER_COUN   $MASTER_DONE=TRUE
  J1      -7642478
  J2      -9272729
  J3      -1477722
  J4       8825046

DCS VERIFY SUMMARY
  Signature total    1293202431   (current = latched)
  Cart. position check  zone 1  ENABLE   X+ limit 2450.0 mm
  Status OK

ALARM HISTORY (newest first)
  11-NOV-26 20:27:20  SRVO-050 Collision Detect alarm (G:1 A:3)
  09-NOV-26 06:16:17  SRVO-002 Teach pendant E-stop
  31-OCT-26 22:54:48  SRVO-002 Teach pendant E-stop
  30-OCT-26 09:25:31  SRVO-004 Fence open
  24-OCT-26 18:17:04  SRVO-002 Teach pendant E-stop
  10-OCT-26 13:31:09  SRVO-002 Teach pendant E-stop
  10-OCT-26 02:53:55  SRVO-001 Operator panel E-stop
  01-OCT-26 09:57:49  SRVO-002 Teach pendant E-stop
  27-SEP-26 17:19:11  SRVO-007 External emergency stops
  23-SEP-26 16:04:01  SRVO-001 Operator panel E-stop
  16-SEP-26 11:37:50  SRVO-037 IMSTP input (Group:1)
  12-SEP-26 10:40:45  SRVO-050 Collision Detect alarm (G:1 A:1)
  03-SEP-26 16:06:26  SRVO-037 IMSTP input (Group:1)
  01-SEP-26 19:36:40  SRVO-001 Operator panel E-stop
  18-AUG-26 20:13:59  SRVO-007 External emergency stops
  16-AUG-26 11:34:41  SRVO-050 Collision Detect alarm (G:1 A:3)
  16-AUG-26 06:03:11  SRVO-004 Fence open

------------------------------------------------------------------------------
ROBOT R-03   M-410iC/185   F-No F219007   R-30iB Plus   Palletizer Line 3 (freezer infeed)
------------------------------------------------------------------------------
SYSTEM TIMERS (h)
  Power-on time         37289.7
  Servo-on time         19536.4
  Running time          13870.9
  Waiting time           3711.9

MASTERING  $DMR_GRP[1].$MASTER_COUN   $MASTER_DONE=TRUE
  J1       3286813
  J2      -2795132
  J3       1633751
  J4       9441609

DCS VERIFY SUMMARY
  Signature total    1485032220   (current = latched)
  Cart. position check  zone 1  ENABLE   X+ limit 2380.0 mm
  Status OK

ALARM HISTORY (newest first)
  15-NOV-26 13:10:22  SRVO-002 Teach pendant E-stop
  27-OCT-26 13:00:00  SRVO-007 External emergency stops
  16-OCT-26 22:08:34  SRVO-050 Collision Detect alarm (G:1 A:1)
  10-OCT-26 16:53:35  SRVO-050 Collision Detect alarm (G:1 A:4)
  08-OCT-26 04:22:30  SRVO-050 Collision Detect alarm (G:1 A:3)
  28-SEP-26 04:54:32  SRVO-007 External emergency stops
  27-SEP-26 13:05:51  SRVO-037 IMSTP input (Group:1)
  26-SEP-26 06:50:00  SRVO-037 IMSTP input (Group:1)
  25-SEP-26 08:55:41  SRVO-050 Collision Detect alarm (G:1 A:2)
  22-SEP-26 16:47:12  SRVO-037 IMSTP input (Group:1)
  18-SEP-26 14:54:33  SRVO-002 Teach pendant E-stop
  11-SEP-26 17:36:34  SRVO-002 Teach pendant E-stop
  09-SEP-26 06:30:59  SRVO-004 Fence open
  05-SEP-26 17:51:06  SRVO-037 IMSTP input (Group:1)

------------------------------------------------------------------------------
ROBOT R-04   R-2000iC/165F   F-No F221560   R-30iB Plus   Tub dumper A
------------------------------------------------------------------------------
SYSTEM TIMERS (h)
  Power-on time         34901.4
  Servo-on time         15168.7
  Running time          10769.8
  Waiting time           2882.1

MASTERING  $DMR_GRP[1].$MASTER_COUN   $MASTER_DONE=TRUE
  J1      -8348151
  J2      -9235688
  J3       9277242
  J4      -2229977
  J5       6720944
  J6      -5336706

DCS VERIFY SUMMARY
  Signature total    -1572344796   (current = latched)
  Cart. position check  zone 1  ENABLE   X+ limit 2100.0 mm
  Status OK

ALARM HISTORY (newest first)
  17-NOV-26 04:33:17  SRVO-065 BLAL alarm (Group:1 Axis:1)
  16-NOV-26 17:35:03  SRVO-050 Collision Detect alarm (G:1 A:2)
  14-NOV-26 04:36:14  SRVO-065 BLAL alarm (Group:1 Axis:1)
  13-NOV-26 03:39:13  SRVO-002 Teach pendant E-stop
  10-NOV-26 04:38:32  SRVO-065 BLAL alarm (Group:1 Axis:1)
  05-NOV-26 04:28:47  SRVO-065 BLAL alarm (Group:1 Axis:1)
  04-NOV-26 18:08:21  SRVO-001 Operator panel E-stop
  31-OCT-26 05:28:47  SRVO-065 BLAL alarm (Group:1 Axis:1)
  27-OCT-26 21:32:26  SRVO-037 IMSTP input (Group:1)
  26-OCT-26 14:55:25  SRVO-002 Teach pendant E-stop
  25-OCT-26 04:29:12  SRVO-065 BLAL alarm (Group:1 Axis:1)
  19-OCT-26 22:22:09  SRVO-037 IMSTP input (Group:1)
  19-OCT-26 07:56:20  SRVO-004 Fence open
  18-OCT-26 13:42:54  SRVO-002 Teach pendant E-stop
  18-OCT-26 05:15:33  SRVO-065 BLAL alarm (Group:1 Axis:1)
  14-OCT-26 21:09:10  SRVO-007 External emergency stops
  14-OCT-26 18:56:36  SRVO-007 External emergency stops
  12-OCT-26 04:27:31  SRVO-065 BLAL alarm (Group:1 Axis:1)
  07-OCT-26 04:51:06  SRVO-065 BLAL alarm (Group:1 Axis:1)
  03-OCT-26 05:01:55  SRVO-065 BLAL alarm (Group:1 Axis:6)
  03-OCT-26 05:01:54  SRVO-065 BLAL alarm (Group:1 Axis:5)
  03-OCT-26 05:01:53  SRVO-065 BLAL alarm (Group:1 Axis:4)
  03-OCT-26 05:01:52  SRVO-065 BLAL alarm (Group:1 Axis:3)
  03-OCT-26 05:01:51  SRVO-065 BLAL alarm (Group:1 Axis:2)
  03-OCT-26 05:01:50  SRVO-065 BLAL alarm (Group:1 Axis:1)
  28-SEP-26 16:47:30  SRVO-002 Teach pendant E-stop
  27-SEP-26 17:39:39  SRVO-007 External emergency stops
  05-SEP-26 15:05:29  SRVO-007 External emergency stops
  04-SEP-26 23:17:43  SRVO-001 Operator panel E-stop
  04-SEP-26 04:07:28  SRVO-002 Teach pendant E-stop
  25-AUG-26 16:13:10  SRVO-002 Teach pendant E-stop
  22-AUG-26 02:57:26  SRVO-050 Collision Detect alarm (G:1 A:1)
  18-AUG-26 14:33:33  SRVO-004 Fence open
  16-AUG-26 11:42:39  SRVO-004 Fence open

------------------------------------------------------------------------------
ROBOT R-05   M-710iC/50   F-No F222018   R-30iB Plus   Case packer A
------------------------------------------------------------------------------
SYSTEM TIMERS (h)
  Power-on time         34285.3
  Servo-on time         17243.4
  Running time          12242.8
  Waiting time           3276.2

MASTERING  $DMR_GRP[1].$MASTER_COUN   $MASTER_DONE=TRUE
  J1      -7581425
  J2      -5218836
  J3      -3376146
  J4       4486010
  J5       7135112
  J6      -3971673

DCS VERIFY SUMMARY
  Signature total    -787041187   (current = latched)
  Cart. position check  zone 1  ENABLE   X+ limit 1580.0 mm
  Status OK

ALARM HISTORY (newest first)
  15-NOV-26 21:11:30  SRVO-002 Teach pendant E-stop
  01-NOV-26 20:57:40  SRVO-004 Fence open
  01-NOV-26 15:48:12  SRVO-050 Collision Detect alarm (G:1 A:5)
  27-OCT-26 13:04:38  SRVO-002 Teach pendant E-stop
  24-OCT-26 02:21:59  SRVO-004 Fence open
  17-OCT-26 00:18:27  SRVO-037 IMSTP input (Group:1)
  14-OCT-26 05:20:01  SRVO-002 Teach pendant E-stop
  07-OCT-26 03:03:01  SRVO-007 External emergency stops
  29-SEP-26 11:05:52  SRVO-001 Operator panel E-stop
  26-SEP-26 06:05:42  SRVO-001 Operator panel E-stop
  20-SEP-26 14:13:40  SRVO-002 Teach pendant E-stop
  20-SEP-26 09:46:12  SRVO-004 Fence open
  17-SEP-26 02:36:32  SRVO-050 Collision Detect alarm (G:1 A:4)
  15-SEP-26 15:54:56  SRVO-004 Fence open
  14-SEP-26 10:19:41  SRVO-002 Teach pendant E-stop
  18-AUG-26 11:24:00  SRVO-002 Teach pendant E-stop
  17-AUG-26 02:11:25  SRVO-007 External emergency stops

------------------------------------------------------------------------------
ROBOT R-06   M-710iC/50   F-No F222019   R-30iB Plus   Case packer B
------------------------------------------------------------------------------
SYSTEM TIMERS (h)
  Power-on time         34265.4
  Servo-on time         20532.2
  Running time          14577.9
  Waiting time           3901.1

MASTERING  $DMR_GRP[1].$MASTER_COUN   $MASTER_DONE=TRUE
  J1      -7521674
  J2      -4467941
  J3      -2425075
  J4       2222499
  J5       5999502
  J6      -8423504

DCS VERIFY SUMMARY
  Signature total    -1472653278   (current = latched)
  Cart. position check  zone 1  ENABLE   X+ limit 1580.0 mm
  Status OK

ALARM HISTORY (newest first)
  13-NOV-26 12:04:47  SRVO-001 Operator panel E-stop
  23-OCT-26 04:44:43  SRVO-050 Collision Detect alarm (G:1 A:2)
  20-OCT-26 00:24:19  SRVO-004 Fence open
  10-OCT-26 19:47:49  SRVO-001 Operator panel E-stop
  09-OCT-26 01:56:55  SRVO-037 IMSTP input (Group:1)
  06-OCT-26 04:27:50  SRVO-001 Operator panel E-stop
  03-OCT-26 16:41:29  SRVO-004 Fence open
  02-OCT-26 23:21:05  SRVO-007 External emergency stops
  02-OCT-26 05:45:55  SRVO-002 Teach pendant E-stop
  29-SEP-26 06:13:55  SRVO-037 IMSTP input (Group:1)
  25-SEP-26 22:09:22  SRVO-004 Fence open
  23-SEP-26 21:48:57  SRVO-001 Operator panel E-stop
  18-SEP-26 08:05:45  SRVO-037 IMSTP input (Group:1)
  06-SEP-26 21:11:12  SRVO-037 IMSTP input (Group:1)

------------------------------------------------------------------------------
ROBOT R-07   M-710iC/50   F-No F223144   R-30iB Plus   Tray loader Line 4
------------------------------------------------------------------------------
SYSTEM TIMERS (h)
  Power-on time         28692.2
  Servo-on time         16198.7
  Running time          11501.1
  Waiting time           3077.8

MASTERING  $DMR_GRP[1].$MASTER_COUN   $MASTER_DONE=TRUE
  J1      -1349382
  J2       6047880
  J3       6844345
  J4      -4831734
  J5       4984479
  J6      -4103439

DCS VERIFY SUMMARY
  Signature total    -1446910974   (current = latched)
  Cart. position check  zone 1  ENABLE   X+ limit 1650.0 mm
  Status OK

ALARM HISTORY (newest first)
  15-NOV-26 02:03:44  SRVO-050 Collision Detect alarm (G:1 A:1)
  13-NOV-26 06:04:16  SRVO-004 Fence open
  12-NOV-26 08:06:07  SRVO-004 Fence open
  06-NOV-26 04:59:48  SRVO-037 IMSTP input (Group:1)
  02-NOV-26 06:47:19  SRVO-050 Collision Detect alarm (G:1 A:2)
  26-OCT-26 22:39:31  SRVO-037 IMSTP input (Group:1)
  24-OCT-26 02:51:05  SRVO-002 Teach pendant E-stop
  21-OCT-26 00:21:52  SRVO-037 IMSTP input (Group:1)
  16-OCT-26 15:19:20  SRVO-050 Collision Detect alarm (G:1 A:1)
  09-OCT-26 05:45:15  SRVO-037 IMSTP input (Group:1)
  09-OCT-26 04:58:55  SRVO-004 Fence open
  07-OCT-26 15:45:38  SRVO-037 IMSTP input (Group:1)
  06-OCT-26 05:17:46  SRVO-037 IMSTP input (Group:1)
  05-OCT-26 13:19:12  SRVO-037 IMSTP input (Group:1)
  05-OCT-26 12:32:41  SRVO-050 Collision Detect alarm (G:1 A:1)
  05-OCT-26 06:44:03  SRVO-002 Teach pendant E-stop
  29-SEP-26 13:36:55  SRVO-007 External emergency stops
  16-SEP-26 13:17:00  SYST-026 System normal power up
  16-SEP-26 13:09:50  SYST-212 Need to apply to DCS param
  16-SEP-26 13:05:55  SYST-026 System normal power up
  16-SEP-26 13:00:05  SRVO-038 Pulse mismatch (Group:1 Axis:6)
  16-SEP-26 13:00:04  SRVO-038 Pulse mismatch (Group:1 Axis:5)
  16-SEP-26 13:00:03  SRVO-038 Pulse mismatch (Group:1 Axis:4)
  16-SEP-26 13:00:02  SRVO-038 Pulse mismatch (Group:1 Axis:3)
  16-SEP-26 13:00:01  SRVO-038 Pulse mismatch (Group:1 Axis:2)
  16-SEP-26 13:00:00  SRVO-038 Pulse mismatch (Group:1 Axis:1)

------------------------------------------------------------------------------
ROBOT R-08   R-2000iC/165F   F-No F223290   R-30iB Plus   Tub dumper B
------------------------------------------------------------------------------
SYSTEM TIMERS (h)
  Power-on time         32870.1
  Servo-on time         13727.5
  Running time           9746.5
  Waiting time           2608.2

MASTERING  $DMR_GRP[1].$MASTER_COUN   $MASTER_DONE=TRUE
  J1      -3788948
  J2       3096596
  J3      -6781318
  J4      -9042290
  J5       1493210
  J6      -2006835

DCS VERIFY SUMMARY
  Signature total    -1302483795   (current = latched)
  Cart. position check  zone 1  ENABLE   X+ limit 2100.0 mm
  Status OK

ALARM HISTORY (newest first)
  16-NOV-26 19:24:24  SRVO-037 IMSTP input (Group:1)
  16-NOV-26 19:24:15  SRVO-001 Operator panel E-stop
  05-NOV-26 15:02:50  SRVO-007 External emergency stops
  17-OCT-26 05:43:07  SRVO-007 External emergency stops
  30-SEP-26 07:43:51  SRVO-007 External emergency stops
  29-SEP-26 19:44:07  SRVO-004 Fence open
  22-SEP-26 14:48:18  SRVO-001 Operator panel E-stop
  21-SEP-26 06:42:35  SRVO-001 Operator panel E-stop
  19-SEP-26 05:02:29  SRVO-037 IMSTP input (Group:1)
  18-SEP-26 06:38:17  SRVO-002 Teach pendant E-stop
  12-SEP-26 21:27:25  SRVO-037 IMSTP input (Group:1)
  28-AUG-26 02:23:05  SRVO-037 IMSTP input (Group:1)
  24-AUG-26 17:06:28  SRVO-037 IMSTP input (Group:1)
  22-AUG-26 22:47:49  SRVO-001 Operator panel E-stop
  22-AUG-26 17:55:21  SRVO-050 Collision Detect alarm (G:1 A:1)
  15-AUG-26 10:14:04  SYST-026 System normal power up
  15-AUG-26 09:42:57  SRVO-075 Pulse not established (G:1 A:2)
  15-AUG-26 09:30:10  SRVO-062 BZAL alarm (Group:1 Axis:2)

==============================================================================
BACKUP FOLDER ON SERVER  \\tsdock-fs01\robots\backups   (newest two per robot)

  R-01\R-01_2026-03-29_AOA_IMG\
  R-01\R-01_2026-09-20_AOA_IMG\
  R-02\R-02_2026-02-22_AOA_IMG\
  R-02\R-02_2026-08-23_AOA_IMG\
  R-03\R-03_2026-04-19_AOA_IMG\
  R-03\R-03_2026-10-04_AOA_IMG\
  R-04\R-04_2026-01-11_AOA_IMG\
  R-04\R-04_2026-07-05_AOA_IMG\
  R-05\R-05_2026-03-22_AOA_IMG\
  R-05\R-05_2026-09-14_AOA_IMG\
  R-06\R-06_2026-03-08_AOA_IMG\
  R-06\R-06_2026-09-06_AOA_IMG\
  R-07\R-07_2025-09-14_AOA_IMG\
  R-07\R-07_2026-03-09_AOA_IMG\
  R-07\R-07_2026-09-16_AOA_IMG_Merrow_asleft\
  R-08\R-08_2026-01-11_AOA_IMG\
  R-08\R-08_2026-07-12_AOA_IMG\
```

## night\_shift\_notebook\_R\_Clark.docx

[Open the file](inputs/night_shift_notebook_R_Clark.docx) · Word document, 38 KB

#### Night shift robot notebook - R. Clark

Typed up from the green notebook, Sept 2024 to now. Dates are the night the shift started.

###### September 2024

**9/8** R-05 annual done. ok

**9/16** R-03 - gripper side clamp sticking, back up 23:40

###### October 2024

**10/6** backup to server on R-01, 04:25

**10/6** R-05 quarterly done. ok

**10/6** R-05 - backup to server, back up 03:50

**10/12** R-01 down for Merrow all day. Back up when I came on.

###### November 2024

**11/3** R-01 quarterly done. ok

**11/3** R-04 - quarterly done, back up 00:25

**11/14** R-07 vacuum cups replaced. ok

###### December 2024

**12/2** R-05 - washdown cover torn, back up 23:10

**12/8** R-06 quarterly done. ok

###### January 2025

**1/6** Quiet night.

**1/11** Trainee with me tonight, showed fence reset.

**1/17** R-06 wreck on days, new wrist on. Slow speed til midnight, ok.

**1/26** quarterly done on R-01, 04:10

**1/26** R-04 quarterly done. ok

**1/29** Trainee with me tonight, showed fence reset.

###### February 2025

**2/9** R-02 new cabinet. Runs the same. Cabinet fan louder than old one.

**2/19** Ice on floor by R-03 cage, told sanitation.

**2/23** R-02 backup to server. ok

###### March 2025

**3/16** R-02 arm batteries. ok

**3/16** R-08 quarterly done. ok

**3/23** backup to server on R-07, 00:10

**3/28** R-03 - vacuum cups replaced, back up 01:25

**3/29** cabinet over-temperature warning on R-01, 02:40

**3/30** R-07 - quarterly done, back up 03:25

**3/31** Pallet dispenser jam x3, not robots.

###### April 2025

**4/6** backup to server on R-01, 02:25

**4/7** Compressor 2 tripped, all grippers lost vac. Reset.

###### May 2025

**5/18** R-02 - quarterly done, back up 03:50

**5/19** Ice on floor by R-03 cage, told sanitation.

###### June 2025

**6/8** quarterly done on R-08, 00:10

**6/19** R-01 pendant dropping out, cable chewed at the strain relief. New pendant cable from stores. ok 01:20

###### July 2025

**7/13** R-01 quarterly done. ok

**7/20** R-08 - backup to server, back up 22:40

**7/26** Stretch wrapper down, hand wrap.

**7/27** R-03 quarterly done. ok

**7/31** R-08 cabinet over-temperature warning. ok

###### August 2025

**8/10** quarterly done on R-02, 04:10

**8/10** R-06 - arm batteries, back up 22:10

**8/12** Stretch wrapper down, hand wrap.

**8/24** R-02 backup to server. ok

**8/25** Compressor 2 tripped, all grippers lost vac. Reset.

###### September 2025

**9/8** Trainee with me tonight, showed fence reset.

**9/14** cabinet over-temperature warning on R-05, 02:10

**9/14** R-07 - quarterly done, back up 22:50

**9/21** R-05 backup to server. ok

**9/23** R-03 cups zone A 02:15, pallet board sticking up

###### October 2025

**10/4** Ice on floor by R-03 cage, told sanitation.

**10/12** R-01 quarterly done. ok

**10/15** R-07 air leak at gripper. ok

**10/18** Two jobs on the packers today. B got its harness, A got the rebuilt wrist. Both running by 19:00.

###### November 2025

**11/3** Trainee with me tonight, showed fence reset.

**11/16** case-present sensor fault on R-05, 03:50

###### January 2026

**1/11** R-08 - backup to server, back up 02:25

**1/13** R-03 cabinet fan seized, over temp. New fan in 23:40. Will tell Latoya in the am.

**1/18** quarterly done on R-03, 23:50

**1/29** Ice on floor by R-03 cage, told sanitation.

###### February 2026

**2/1** quarterly done on R-02, 22:40

**2/13** Pallet dispenser jam x3, not robots.

**2/16** R-07 new harness good, tie wrap rubbing at J2, moved it

**2/22** R-02 backup to server. ok

###### March 2026

**3/1** quarterly done on R-07, 22:40

**3/9** backup to server on R-07, 03:40

**3/12** R-05 - tool changer not latching, back up 22:25

**3/22** backup to server on R-05, 04:10

**3/25** Quiet night.

**3/29** R-01 quarterly done. ok

###### April 2026

**4/2** R-08 clamp prox dead. New one in, gap 2 mm.

###### May 2026

**5/3** R-03 annual done. ok

**5/4** Line 2 ran out of corrugate, robots idle 2 h.

###### June 2026

**6/11** R-07 J3 motor done on days. Nice and quiet now.

###### July 2026

**7/5** R-03 quarterly done. ok

**7/5** R-04 - backup to server, back up 00:50

**7/7** Compressor 2 tripped, all grippers lost vac. Reset.

**7/8** R-01 - gripper side clamp sticking, back up 23:10

**7/12** quarterly done on R-04, 23:10

**7/22** R-07 C7 moved + zone change w/ Emma. Share drive down so AOA + image went on the red USB, locker 14. Copy to server when its back.

**7/26** annual done on R-04, 04:40

**7/26** main board battery on R-04, 01:40

**7/27** Quiet night.

###### August 2026

**8/9** R-06 packer B arm batteries, 4 cells. No alarms. Couldnt get into MaintTrak, do it tmrw.

**8/15** R-08 motor on days, ran test tubs 20:30 for them, stacking square, no touch up needed.

**8/15** R-08 - main board battery, back up 00:40

**8/16** R-07 quarterly done. ok

**8/22** air leak at gripper on R-01, 01:50

**8/25** Stretch wrapper down, hand wrap.

###### September 2026

**9/6** R-06 main board battery. ok

**9/13** R-05 arm batteries. ok

**9/14** R-05 backup to server. ok

**9/15** R-07 pendant blank 22:10, wont boot. Called Merrow. Hand loading.

**9/20** R-01 quarterly done. ok

**9/24** R-07 trays low at the far end, touched up TRAY_MAIN P4 P5 P6 about 12 mm

###### October 2026

**10/2** R-04 yellow light, reset, came back. Runs ok.

**10/14** R-07 far end low again on the long reach, near end fine. TH did these last week??

**10/15** Trainee with me tonight, showed fence reset.

**10/18** quarterly done on R-02, 22:50

**10/26** Pallet dispenser jam x3, not robots.

###### November 2026

**11/1** quarterly done on R-08, 03:40

**11/1** R-08 annual done. ok

**11/4** R-04 light on again at start up of shift. Reset.

**11/17** Pulled snapshots for Kavita, all 8. Walked the plates.

## robot\_asset\_register.xlsx

[Open the file](inputs/robot_asset_register.xlsx) · Excel workbook, 8 KB

**Sheet: Robots**

| Tag | Make | Model | Location | Arm S/N | Controller | Controller S/N | Main board S/N | Commissioned | Criticality | Integrator |
|---|---|---|---|---|---|---|---|---|---|---|
| R-01 | FANUC | M-410iC/185 | Palletizer Line 1 (chilled) | F218341 | R-30iB Plus | E22C04417 | MB-2203-1178 | 2022-03-14 | B | Merrow |
| R-02 | FANUC | M-410iC/185 | Palletizer Line 2 (chilled) | F218342 | R-30iB Plus | E22C04418 | MB-2203-1181 | 2022-03-21 | B | Merrow |
| R-03 | FANUC | M-410iC/185 | Palletizer Line 3 (freezer infeed) | F219007 | R-30iB Plus | E22D05102 | MB-2204-0236 | 2022-05-02 | A | Merrow |
| R-04 | FANUC | R-2000iC/165F | Tub dumper A | F221560 | R-30iB Plus | E22G07733 | MB-2207-0914 | 2022-08-15 | B | Merrow |
| R-05 | FANUC | M-710iC/50 | Case packer A | F222018 | R-30iB Plus | E22H08120 | MB-2208-0377 | 2022-09-12 | B | Merrow |
| R-06 | FANUC | M-710iC/50 | Case packer B | F222019 | R-30iB Plus | E22H08121 | MB-2208-0379 | 2022-09-12 | B | Merrow |
| R-07 | FANUC | M-710iC/50 | Tray loader Line 4 | F223144 | R-30iB Plus | E22K08846 | MB-2210-0652 | 2022-11-07 | A | Merrow |
| R-08 | FANUC | R-2000iC/165F | Tub dumper B | F223290 | R-30iB Plus | E22K08901 | MB-2210-0660 | 2022-11-14 | B | Merrow |

**Sheet: As-built components**

| Tag | Component | Position | Serial at commissioning |
|---|---|---|---|
| R-01 | Servo motor | J1 | C2203-0978 |
| R-01 | Servo motor | J2 | C2203-0797 |
| R-01 | Servo motor | J3 | C2203-0331 |
| R-01 | Cable harness | J1-J3 | H-30300 |
| R-02 | Servo motor | J1 | C2203-0624 |
| R-02 | Servo motor | J2 | C2203-0150 |
| R-02 | Servo motor | J3 | C2203-0169 |
| R-02 | Cable harness | J1-J3 | H-30871 |
| R-03 | Servo motor | J1 | C2205-0864 |
| R-03 | Servo motor | J2 | C2205-0945 |
| R-03 | Servo motor | J3 | C2205-0490 |
| R-03 | Cable harness | J1-J3 | H-30233 |
| R-04 | Servo motor | J1 | C2208-0152 |
| R-04 | Servo motor | J2 | C2208-0947 |
| R-04 | Servo motor | J3 | C2208-0696 |
| R-04 | Cable harness | J1-J6 | H-30362 |
| R-05 | Servo motor | J1 | C2209-0568 |
| R-05 | Servo motor | J2 | C2209-0817 |
| R-05 | Servo motor | J3 | C2209-0621 |
| R-05 | Cable harness | J1-J6 | H-30655 |
| R-05 | Wrist unit | J5/J6 | WU-2107 |
| R-06 | Servo motor | J1 | C2209-0201 |
| R-06 | Servo motor | J2 | C2209-0539 |
| R-06 | Servo motor | J3 | C2209-0734 |
| R-06 | Cable harness | J1-J6 | H-30719 |
| R-06 | Wrist unit | J5/J6 | WU-2109 |
| R-07 | Servo motor | J1 | C2211-0751 |
| R-07 | Servo motor | J2 | C2211-0307 |
| R-07 | Servo motor | J3 | C2211-0106 |
| R-07 | Cable harness | J1-J6 | H-30955 |
| R-07 | Wrist unit | J5/J6 | WU-2131 |
| R-08 | Servo motor | J1 | C2211-0922 |
| R-08 | Servo motor | J2 | C2211-0136 |
| R-08 | Servo motor | J3 | C2211-0600 |
| R-08 | Cable harness | J1-J6 | H-30352 |
| STORES | Wrist unit (spare, new 06/2024) | J5/J6 | WU-1874 |

**Sheet: Walkdown 2026-11-18**

| Tag | Arm plate | Controller plate | Other plates seen | Remarks |
|---|---|---|---|---|
| R-01 | F218341 | E22C04417 |   |   |
| R-02 | F218342 | E24F01963 |   | Cabinet has refurb sticker |
| R-03 | F219007 | E22D05102 |   | Frost on J1 cover |
| R-04 | F221560 | E22G07733 |   |   |
| R-05 | F222018 | E22H08120 |   | Wrist plate painted over, could not read |
| R-06 | F222019 | E22H08121 | Wrist WU-1874 |   |
| R-07 | F223144 | E22K08846 | Wrist WU-2131 |   |
| R-08 | F223290 | E22K08901 |   | Motor plates behind guard, not read |
| R. Clark, nights. Plates read from outside the fence unless noted. |   |   |   |   |

## robot\_hour\_meter\_log.csv

[Open the file](inputs/robot_hour_meter_log.csv) · CSV table, 10 KB

| Date | Robot | Hour\_Meter | Read\_By |
|---|---|---|---|
| 03/31/2022 | R-01 | 187 | LM |
| 04/29/2022 | R-01 | 484 | LM |
| 04/29/2022 | R-02 | 509 | LM |
| 05/31/2022 | R-01 | 803 | LM |
| 05/31/2022 | R-02 | 894 | LM |
| 05/31/2022 | R-03 | 318 | LM |
| 06/30/2022 | R-01 | 1109 | LM |
| 06/30/2022 | R-02 | 1272 | LM |
| 06/30/2022 | R-03 | 656 | LM |
| 07/29/2022 | R-01 | 1394 | LM |
| 07/29/2022 | R-02 | 1617 | LM |
| 07/29/2022 | R-03 | 969 | LM |
| 08/31/2022 | R-01 | 1733 | LM |
| 08/31/2022 | R-02 | 2043 | LM |
| 08/31/2022 | R-03 | 1345 | LM |
| 08/31/2022 | R-04 | 162 | LM |
| 09/30/2022 | R-01 | 2060 | LM |
| 09/30/2022 | R-02 | 2443 | LM |
| 09/30/2022 | R-03 | 1703 | LM |
| 09/30/2022 | R-04 | 460 | LM |
| 09/30/2022 | R-05 | 209 | LM |
| 09/30/2022 | R-06 | 253 | LM |
| 10/31/2022 | R-01 | 2397 | LM |
| 10/31/2022 | R-02 | 2864 | LM |
| 10/31/2022 | R-03 | 2073 | LM |
| 10/31/2022 | R-04 | 767 | LM |
| 10/31/2022 | R-05 | 569 | LM |
| 10/31/2022 | R-06 | 679 | LM |
| 11/30/2022 | R-01 | 2694 | LM |
| 11/30/2022 | R-02 | 3227 | LM |
| 11/30/2022 | R-03 | 2408 | LM |
| 11/30/2022 | R-04 | 1044 | LM |
| 11/30/2022 | R-05 | 899 | LM |
| 11/30/2022 | R-06 | 1062 | LM |
| 11/30/2022 | R-07 | 255 | LM |
| 11/30/2022 | R-08 | 127 | LM |
| 12/30/2022 | R-01 | 3030 | LM |
| 12/30/2022 | R-02 | 3626 | LM |
| 12/30/2022 | R-03 | 2765 | LM |
| 12/30/2022 | R-04 | 1342 | LM |
| 12/30/2022 | R-05 | 1245 | LM |
| 12/30/2022 | R-06 | 1486 | LM |
| 12/30/2022 | R-07 | 641 | LM |
| 12/30/2022 | R-08 | 419 | LM |
| 01/31/2023 | R-01 | 3371 | LM |
| 01/31/2023 | R-02 | 4036 | LM |
| 01/31/2023 | R-03 | 3144 | LM |
| 01/31/2023 | R-04 | 1654 | LM |
| 01/31/2023 | R-05 | 1601 | LM |
| 01/31/2023 | R-06 | 1925 | LM |
| 01/31/2023 | R-07 | 1055 | LM |
| 01/31/2023 | R-08 | 721 | LM |
| 02/28/2023 | R-01 | 3677 | LM |
| 02/28/2023 | R-02 | 4400 | LM |
| 02/28/2023 | R-03 | 3477 | LM |
| 02/28/2023 | R-04 | 1934 | LM |
| 02/28/2023 | R-05 | 1914 | LM |
| 02/28/2023 | R-06 | 2303 | LM |
| 02/28/2023 | R-07 | 1414 | LM |

… (350 more rows in the original file)

## storeroom\_robot\_parts\_ledger.xlsx

[Open the file](inputs/storeroom_robot_parts_ledger.xlsx) · Excel workbook, 15 KB

**Sheet: Movements**

| Date | Type | Stock No | Description | Qty | UoM | Serial / Lot | WO | Area | Issued to / by |
|---|---|---|---|---|---|---|---|---|---|
| 2022-05-21 | ISSUE | SL-38 | Silencer 3/8 | 1 | EA |   | W-010427 | Palletizers | L. Murphy |
| 2022-07-03 | ISSUE | VC-80-SIL | Vacuum cup 80 mm silicone | 5 | EA |   | W-010464 | Palletizers | L. Murphy |
| 2022-08-06 | ISSUE | HS-10-PU | PU hose 10 mm (m) | 4 | EA |   | W-010487 | Palletizers | L. Murphy |
| 2022-08-30 | RECEIPT | GR-H1-400 | Grease, food grade H1, aluminum complex NLGI 2, 400 g cartridge | 24 | EA |   |   | Stores | N. Black |
| 2022-09-20 | RECEIPT | BT-D-ALK | Battery D alkaline, robot arm | 24 | EA |   |   | Stores | N. Black |
| 2022-09-24 | ISSUE | PE-18-DR | Photo eye diffuse 18 mm | 1 | EA |   | W-010514 | Palletizers | T. Harris |
| 2022-11-14 | ISSUE | HS-10-PU | PU hose 10 mm (m) | 2 | EA |   | W-010553 | Palletizers | R. Clark |
| 2022-12-02 | ISSUE | SL-38 | Silencer 3/8 | 2 | EA |   | W-010583 | Palletizers | R. Clark |
| 2022-12-05 | ISSUE | FL-CAB | Cabinet filter mat | 2 | EA |   | W-010589 | Case packers | L. Murphy |
| 2022-12-24 | ISSUE | PE-18-DR | Photo eye diffuse 18 mm | 1 | EA |   | W-010654 | Case packers | L. Murphy |
| 2022-12-31 | ISSUE | HS-10-PU | PU hose 10 mm (m) | 2 | EA |   | W-010673 | Tub dump | L. Murphy |
| 2023-01-07 | ISSUE | VC-80-SIL | Vacuum cup 80 mm silicone | 5 | EA |   | W-010688 | Palletizers | L. Murphy |
| 2023-01-09 | ISSUE | FL-CAB | Cabinet filter mat | 2 | EA |   | W-010707 | Tub dump | L. Murphy |
| 2023-01-21 | ISSUE | CV-710-W | Wrist cover M-710 | 1 | EA |   | W-010737 | Case packers | L. Murphy |
| 2023-02-03 | ISSUE | SLV-50 | Braided sleeve 50 mm (m) | 2 | EA |   | W-010768 | Tub dump | L. Murphy |
| 2023-02-15 | ISSUE | PD-TUB | Clamp pad, tub | 4 | EA |   | W-010797 | Tub dump | T. Harris |
| 2023-03-11 | ISSUE | CV-710-W | Wrist cover M-710 | 1 | EA |   | W-010848 | Case packers | R. Clark |
| 2023-03-12 | ISSUE | BT-D-ALK | Battery D alkaline, robot arm | 4 | EA |   | W-010896 | Palletizers | R. Clark |
| 2023-03-19 | ISSUE | BT-D-ALK | Battery D alkaline, robot arm | 4 | EA |   | W-010924 | Palletizers | L. Murphy |
| 2023-04-02 | ISSUE | PE-18-DR | Photo eye diffuse 18 mm | 1 | EA |   | W-010957 | Case packers | T. Harris |
| 2023-04-30 | ISSUE | BT-D-ALK | Battery D alkaline, robot arm | 4 | EA |   | W-011043 | Palletizers | R. Clark |
| 2023-05-09 | ISSUE | GR-H1-400 | Grease, food grade H1, aluminum complex NLGI 2, 400 g cartridge | 4 | EA |   |   | Conveyors | T. Harris |
| 2023-05-10 | ISSUE | FL-CAB | Cabinet filter mat | 2 | EA |   | W-011065 | Line 4 | R. Clark |
| 2023-06-07 | ISSUE | CV-710-W | Wrist cover M-710 | 1 | EA |   | W-011127 | Case packers | R. Clark |
| 2023-06-17 | ISSUE | HS-10-PU | PU hose 10 mm (m) | 3 | EA |   | W-011159 | Tub dump | L. Murphy |
| 2023-06-19 | ISSUE | HS-08-PU | PU hose 8 mm (m) | 3 | EA |   | W-011173 | Line 4 | L. Murphy |
| 2023-08-06 | ISSUE | BT-D-ALK | Battery D alkaline, robot arm | 4 | EA |   | W-011243 | Tub dump | L. Murphy |
| 2023-08-27 | ISSUE | BT-D-ALK | Battery D alkaline, robot arm | 4 | EA |   | W-011295 | Case packers | L. Murphy |
| 2023-09-05 | RECEIPT | BT-D-ALK | Battery D alkaline, robot arm | 36 | EA |   |   | Stores | N. Black |
| 2023-09-10 | ISSUE | BT-D-ALK | Battery D alkaline, robot arm | 4 | EA |   | W-011343 | Case packers | R. Clark |
| 2023-09-18 | ISSUE | VC-80-SIL | Vacuum cup 80 mm silicone | 11 | EA |   | W-011380 | Palletizers | L. Murphy |
| 2023-09-25 | ISSUE | HS-10-PU | PU hose 10 mm (m) | 3 | EA |   | W-011398 | Tub dump | L. Murphy |
| 2023-10-03 | ISSUE | SLV-50 | Braided sleeve 50 mm (m) | 2 | EA |   | W-011431 | Tub dump | R. Clark |
| 2023-10-10 | ISSUE | FL-CAB | Cabinet filter mat | 2 | EA |   | W-011484 | Line 4 | L. Murphy |
| 2023-10-11 | ISSUE | PE-18-DR | Photo eye diffuse 18 mm | 1 | EA |   | W-011488 | Case packers | L. Murphy |
| 2023-10-15 | ISSUE | BT-D-ALK | Battery D alkaline, robot arm | 4 | EA |   | W-011491 | Line 4 | T. Harris |
| 2023-10-17 | RECEIPT | GR-RE0-16 | Reducer grease, Kyodo Yushi Vigogrease RE0, 16 kg pail | 4 | PAIL |   |   | Stores | N. Black |
| 2023-10-29 | ISSUE | BT-D-ALK | Battery D alkaline, robot arm | 4 | EA |   | W-011530 | Tub dump | T. Harris |
| 2023-11-24 | ISSUE | GR-RE0-16 | Reducer grease, Kyodo Yushi Vigogrease RE0, 16 kg pail | 1 | PAIL |   | W-011592 | Tub dump | L. Murphy |
| 2023-11-28 | ISSUE | TC-SEAL | Tool changer seal kit | 1 | EA |   | W-011616 | Case packers | T. Harris |
| 2023-12-08 | ISSUE | GR-RE0-16 | Reducer grease, Kyodo Yushi Vigogrease RE0, 16 kg pail | 1 | PAIL |   | W-011632 | Palletizers | L. Murphy |
| 2024-01-05 | ISSUE | FL-CAB | Cabinet filter mat | 2 | EA |   | W-011669 | Case packers | T. Harris |
| 2024-01-12 | ISSUE | HS-10-PU | PU hose 10 mm (m) | 4 | EA |   | W-011678 | Palletizers | L. Murphy |
| 2024-01-21 | ISSUE | CV-710-W | Wrist cover M-710 | 1 | EA |   | W-011681 | Line 4 | L. Murphy |
| 2024-01-26 | ISSUE | FL-CAB | Cabinet filter mat | 2 | EA |   | W-011700 | Tub dump | L. Murphy |
| 2024-02-04 | ISSUE | CV-710-W | Wrist cover M-710 | 1 | EA |   | W-011711 | Case packers | L. Murphy |
| 2024-02-13 | ISSUE | GR-H1-400 | Grease, food grade H1, aluminum complex NLGI 2, 400 g cartridge | 5 | EA |   |   | Conveyors | R. Clark |
| 2024-03-10 | ISSUE | BT-D-ALK | Battery D alkaline, robot arm | 4 | EA |   | W-011787 | Palletizers | R. Clark |
| 2024-03-15 | ISSUE | GR-RE0-16 | Reducer grease, Kyodo Yushi Vigogrease RE0, 16 kg pail | 1 | PAIL |   | W-011826 | Line 4 | L. Murphy |
| 2024-03-17 | ISSUE | BT-D-ALK | Battery D alkaline, robot arm | 4 | EA |   | W-011853 | Palletizers | T. Harris |
| 2024-04-28 | ISSUE | BT-D-ALK | Battery D alkaline, robot arm | 4 | EA |   | W-011964 | Palletizers | R. Clark |
| 2024-05-09 | ISSUE | PE-18-DR | Photo eye diffuse 18 mm | 1 | EA |   | W-011994 | Palletizers | R. Clark |
| 2024-05-21 | RECEIPT | GR-RE0-16 | Reducer grease, Kyodo Yushi Vigogrease RE0, 16 kg pail | 4 | PAIL |   |   | Stores | N. Black |
| 2024-06-02 | ISSUE | BT-D-ALK | Battery D alkaline, robot arm | 4 | EA |   | W-012042 | Tub dump | T. Harris |
| 2024-06-14 | ISSUE | GR-RE0-16 | Reducer grease, Kyodo Yushi Vigogrease RE0, 16 kg pail | 1 | PAIL |   | W-012047 | Palletizers | L. Murphy |
| 2024-07-05 | ISSUE | VC-40-SIL | Vacuum cup 40 mm silicone | 6 | EA |   | W-012095 | Case packers | L. Murphy |
| 2024-08-15 | ISSUE | HS-08-PU | PU hose 8 mm (m) | 2 | EA |   | W-012195 | Case packers | R. Clark |
| 2024-08-16 | ISSUE | SM-M410-J1 | Servo motor J1 M-410iC/185 | 1 | EA | C2418-0731 | W-012198 | Palletizers | L. Murphy |
| 2024-08-18 | ISSUE | BT-D-ALK | Battery D alkaline, robot arm | 4 | EA |   | W-012213 | Case packers | L. Murphy |

… (96 more rows in the original file)

**Sheet: Count 2026-11-12**

| Stock No | Description | Received since 1/1/2022 | Issued net | Book | Counted | Bin |
|---|---|---|---|---|---|---|
| BT-D-ALK | Battery D alkaline, robot arm | 132 | 124 | 8 | 8 | C-04 |
| GR-RE0-16 | Reducer grease, Kyodo Yushi Vigogrease RE0, 16 kg pail | 11 | 7 | 4 | 4 | F-01 |
| GR-H1-400 | Grease, food grade H1, aluminum complex NLGI 2, 400 g cartridge | 36 | 18 | 18 | 18 | F-02 |
| BT-MB-LI | Main board battery, R-30iB | 10 | 6 | 4 | 4 | C-04 |
| HN-M710 | Cable harness M-710iC/50 | 2 | 2 | 0 | 0 | R-11 |
| WU-M710 | Wrist unit M-710iC/50 | 2 | 2 | 0 | 0 | R-12 |
| Counted by N. Black, no variances. |   |   |   |   |   |   |

**Sheet: Open POs**

| PO | Stock No | Description | Qty | Ordered | Supplier | Promise date | Note |
|---|---|---|---|---|---|---|---|
| 88134 | HN-M710 | Cable harness M-710iC/50 | 1 | 2026-09-22 | Merrow Automation Services | 2026-12-18 | Factory backorder. For R-05. |
| 88190 | VC-80-SIL | Vacuum cup 80 mm silicone | 100 | 2026-11-04 | Baystate Pneumatics | 2026-11-24 |   |
| 88207 | FL-CAB | Cabinet filter mat | 24 | 2026-11-10 | Baystate Pneumatics | 2026-12-01 |   |
