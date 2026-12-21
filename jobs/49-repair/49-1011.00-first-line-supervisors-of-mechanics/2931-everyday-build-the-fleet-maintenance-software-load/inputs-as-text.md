# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## S2C\_severe\_duty\_chart.pdf

[Open the file](inputs/S2C_severe_duty_chart.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Ruby Hill Coach Lines, shop copy
Page 1
Freightliner S2C, severe duty maintenance chart
Units 211, 212, 213, 214. Cummins B6.7, Allison 2200, air drum brakes. Typed from the operator manuals by N. Hayes,
updated August 2025 when 214 came in. Interval is miles or months, whichever is first. Chassis, engine and air only. The
body is the same as the Fords.
System
Item
Do
Miles
Months
Chassis
Kingpins, tie rod ends, drag link, driveline, S-cams, slack
adjusters
Grease
5,000
3
Engine
Oil, coolant, trans, p/s, DEF levels
Check, top off
5,000
3
Engine
Belt, tensioner, hoses, charge air pipes
Inspect
5,000
3
Steering
Kingpins, linkage, box mounting, wheel free play
Inspect, measure
5,000
3
Suspension
Springs, air bags, shocks, height valve
Inspect
5,000
3
Brakes
Pushrod stroke, every chamber, 90 psi applied
Measure
5,000
3
Brakes
Drums, chambers, hoses, S-cam bushings
Inspect
5,000
3
Air
Build time, governor cut-out, low air warning, applied
leak-down
Test
5,000
3
Air
Tanks
Drain
5,000
3
Tires / wheels
Tread, pressure, nuts, rims, hub oil and seals
Inspect, measure, set
5,000
3
Exhaust
Pipes, clamps, DPF/SCR housings, DEF lines
Inspect
5,000
3
Engine
Oil and filter
Replace
15,000
6
Fuel
Fuel filter and water separator
Replace, prime
15,000
6
Brakes
Lining thickness, every axle
Measure
15,000
6
Brakes
Parking brake hold
Test
15,000
6
Tires / wheels
Wheel nuts
Torque
15,000
6
Cooling
Coolant freeze point
Measure
15,000
6
Electrical
Batteries, cables, rest voltage
Clean, measure
15,000
6
Electrical
Alternator output
Measure
15,000
6
Exhaust
DEF quality
Measure
15,000
6
Axles
Rear axle level, breather, pinion seal
Check
15,000
6
HVAC
Cab and rear heater / A/C filters
Replace
15,000
6
Steering
Steering arm, box and drag link bolts
Torque check
20,000
12
Engine
Air filter
Replace
30,000
12
Air
Air dryer cartridge
Replace
30,000
12
Suspension
Axle U-bolts
Retorque
30,000
12
Axles
Wheel bearing end play, front
Measure
30,000
12
Chassis
Alignment, toe
Measure
30,000
12
Electronics
Engine, trans, ABS codes
Scan, print
30,000
12
Steering
P/S fluid and filter
Replace
50,000
24
Engine
Crankcase vent filter
Replace
60,000
24
Transmission
Fluid and filters, TES 668
Replace
100,000
48
Axles
Rear axle lube
Replace
100,000
48
Engine
Valve lash
Check, adjust
150,000
48
Cooling
Coolant and thermostat
Replace
150,000
48
Exhaust
DEF pump filter
Replace
200,000
60
Exhaust
DPF
Remove, clean
200,000
60

--- page 2 of 2 ---
Ruby Hill Coach Lines, shop copy
Page 2
Limits for these four
Check
Limit
Pushrod stroke, front (type 20)
1-3/4" max
Pushrod stroke, rear (type 30)
2" max
Brake lining
10/32 min
Steering wheel free play
2" max
Air build 85 to 100 psi
45 sec max
Governor cut-out
120 to 135 psi
Low air warning
On at 55 psi or higher
Applied leak-down, 1 min
3 psi max
Tread, front / rear
5/32 min / 4/32 min
Cold tire psi, front / rear
105 / 95, within 5
Wheel nuts
475 ft-lb
Coolant freeze point
-34 F or lower
DEF quality
31 to 34%
Battery rest voltage
12.4 V min each
Alternator output
13.8 to 14.7 V
Front bearing end play
.005" max
Toe
0 to 1/8" in
```

## WL\_import\_template.xlsx

[Open the file](inputs/WL_import_template.xlsx) · Excel workbook, 10 KB

**Sheet: Equipment**

| Equipment\_ID | Unit\_No | Description | Class | Year | Make | Model | VIN | Plate | Engine | Transmission | Brake\_Type | Seats | GVWR\_LB | Lift | Site |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

… (more columns in the original file)

**Sheet: PM\_Programs**

| Program\_ID | Program\_Name | Applies\_To | Basis | Interval\_Miles | Interval\_Time | Time\_Unit | Fixed\_Date | Includes\_Program | Warn\_Miles | Warn\_Days |
|---|---|---|---|---|---|---|---|---|---|---|

**Sheet: PM\_Tasks**

| Program\_ID | Seq | System | Task | Task\_Type | UOM | Limit\_Min | Limit\_Max | Hold\_On\_Fail |
|---|---|---|---|---|---|---|---|---|

**Sheet: PM\_Assignments**

| Equipment\_ID | Program\_ID | Last\_Done\_Date | Last\_Done\_Meter | Baseline\_Source | Next\_Due\_Date | Next\_Due\_Meter | Load\_Status |
|---|---|---|---|---|---|---|---|

**Sheet: Load\_Notes**

| Tab | Row\_or\_ID | Note |
|---|---|---|

**Sheet: Lists**

| Brake\_Type | YN | Status | Basis | Time\_Unit | Task\_Type | Baseline\_Source | Load\_Status | UOM | System | System\_Name |
|---|---|---|---|---|---|---|---|---|---|---|
| AIR\_DISC | Y | ACTIVE | FLOAT | D | INSPECT | LOG | OVERDUE | IN | AIR | Air supply |
| AIR\_DRUM | N | DOWN | FIXED | M | MEASURE | LONG | DUE\_SOON | 32NDS | AXL | Axles, hubs, wheel bearings |
| HYD |   | RETIRED |   |   | READING | INSVC | CURRENT | MM | BOD | Body, doors, glass, mirrors |
|   |   |   |   |   | TEST |   |   | PSI | BRK | Brakes |
|   |   |   |   |   | SERVICE |   |   | V | CHS | Frame, chassis, lubrication |
|   |   |   |   |   | LUBE |   |   | DEGF | COL | Cooling |
|   |   |   |   |   | REPLACE |   |   | PCT | DRV | Driveline |
|   |   |   |   |   |   |   |   | SEC | ELE | Batteries, starting, charging |
|   |   |   |   |   |   |   |   | FT-LB | ENG | Engine |
|   |   |   |   |   |   |   |   | CYCLES | EXH | Exhaust and aftertreatment |
|   |   |   |   |   |   |   |   | RPM | FUE | Fuel |
|   |   |   |   |   |   |   |   |   | HVC | Heating and A/C |
|   |   |   |   |   |   |   |   |   | INT | Interior, seats, belts, restroom |
|   |   |   |   |   |   |   |   |   | LFT | Wheelchair lift and securement |
|   |   |   |   |   |   |   |   |   | LGT | Lights, horn, wipers |
|   |   |   |   |   |   |   |   |   | SAF | Safety equipment, exits, fire suppression |
|   |   |   |   |   |   |   |   |   | SCN | Electronics and diagnostics |
|   |   |   |   |   |   |   |   |   | STR | Steering and alignment |
|   |   |   |   |   |   |   |   |   | SUS | Suspension |
|   |   |   |   |   |   |   |   |   | TIR | Tires and wheels |
|   |   |   |   |   |   |   |   |   | TRN | Transmission |
|   |   |   |   |   |   |   |   |   | DOC | Paperwork, stickers |

## WrenchLedger\_import\_guide.pdf

[Open the file](inputs/WrenchLedger_import_guide.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
WrenchLedger Import Guide 3.2
Page 1
WrenchLedger Import Guide
Fleet edition, import format 3.2. For use with WL_import_template.xlsx
1. How the import works
The template has five tabs: Equipment, PM_Programs, PM_Tasks, PM_Assignments and Load_Notes. They load in that
order, so every ID used on a later tab has to exist on an earlier one. Keep the tab names, the column names and the
column order. Row 1 is the header and data starts in row 2. No blank rows, merged cells or total rows. Values only: the
importer reads a formula as blank. Dates are real Excel dates or YYYY-MM-DD.
The Lists tab holds the allowed values for the drop-down fields. The importer ignores it.
2. Equipment, one row per unit
Field
Required
What goes in it
Equipment_ID
Yes
Your unit ID, up to 12 characters. Letters, digits and dashes.
Unit_No
Yes
The number painted on the unit.
Description
Yes
Short description techs will recognize, up to 60 characters.
Class
Yes
Your class code, two letters.
Year, Make, Model
Yes
As on your fleet list.
VIN
Yes
17 characters.
Plate
No
Engine, Transmission
No
As on your fleet list.
Brake_Type
Yes
AIR_DISC, AIR_DRUM or HYD.
Seats, GVWR_LB
Yes
Numbers.
Lift
Yes
Y or N.
Site
Yes
Your site code.
In_Service_Date,
In_Service_Meter
Yes
When you put it in service and the miles on it that day.
Meter_Display
Yes
What the dash reads on the load date.
Meter_Offset
Yes
Miles to add to the dash reading to get life miles. 0 unless a meter was replaced.
Meter_Life
Yes
Meter_Display plus Meter_Offset. WrenchLedger runs all PMs on life miles.
Meter_Date
Yes
Date of the reading.
Status
Yes
ACTIVE, DOWN or RETIRED.
Notes
No
Up to 200 characters.

--- page 2 of 3 ---
WrenchLedger Import Guide 3.2
Page 2
3. PM_Programs, one row per program
Field
Required
What goes in it
Program_ID
Yes
Up to 8 characters. Letters, digits and dashes.
Program_Name
Yes
Prints at the top of the work order.
Applies_To
Yes
Class codes separated by semicolons. Use LIFT for every unit with Lift = Y.
Basis
Yes
FLOAT counts from the last time it was done. FIXED comes due on the same calendar date
every year.
Interval_Miles
Blank if the program has no mileage trigger.
Interval_Time,
Time_Unit
D for days, M for months. With both miles and time, whichever comes first. Blank on FIXED
programs.
Fixed_Date
MM-DD, FIXED programs only.
Includes_Program
No
The next smaller program done at the same visit. Its tasks print with this one and it is closed
with it, and so is anything it includes in turn. Do not repeat its tasks.
Warn_Miles,
Warn_Days
How far ahead the PM shows as due soon.
4. PM_Tasks, one row per task
Field
Required
What goes in it
Program_ID, Seq
Yes
Seq in steps of 10, in the order the tech should work around the unit.
System
Yes
System code from the Lists tab.
Task
Yes
What to do, up to 120 characters. Starts with a verb. Techs see only this line on the tablet,
so write it out, no shop shorthand.
Task_Type
Yes
INSPECT, MEASURE, READING, TEST, SERVICE, LUBE or REPLACE.
UOM, Limit_Min,
Limit_Max
For MEASURE: the unit and at least one limit. The tablet fails the line on its own if the entry
is outside. READING takes a unit and no limits. Blank on the others. Numbers only in the
limits, fractions as decimals.
Hold_On_Fail
Yes
Y puts the unit on hold when the line fails. N opens a follow-up work order.
One result per line. Things a tech looks at together in one spot can share a line. Every number that gets written down
needs its own line, so a low tread reading for each of three axles is three lines. Different task types don't share a line.
5. PM_Assignments, one row per unit per program
Field
Required
What goes in it
Equipment_ID,
Program_ID
Yes
Every program that applies to the unit, including the ones that are part of a bigger one.
Last_Done_Date
Yes
See below.
Last_Done_Meter
Life miles at that service. Blank if the program has no mileage trigger.
Baseline_Source
Yes
LOG from your service log, LONG from a separate record of long-interval services, INSVC if
it has never been done.
Next_Due_Date
Last done plus the time interval. On FIXED programs, the next fixed date on or after the
load date.
Next_Due_Meter
Last done meter plus the mileage interval.
Load_Status
Yes
OVERDUE if the load date is past Next_Due_Date or life miles are past Next_Due_Meter.
DUE_SOON if either is within the warning. Otherwise CURRENT.
The importer does not work out history for you. If a bigger service was the last one done, it is also the last-done for
everything it includes. If a program has never been done on a unit, use the in-service date and meter. Months are calendar
months: 8/25/25 plus 6 months is 2/25/26.

--- page 3 of 3 ---
WrenchLedger Import Guide 3.2
Page 3
6. Load_Notes
Anything your implementation specialist should know about a row: what you assumed, or what looks odd but is right. Tab,
row or ID, note. This tab is read by a person and does not load.
7. What gets a file bounced
Duplicate IDs. A Program_ID on PM_Tasks or PM_Assignments that isn't on PM_Programs. A program with no tasks. A
unit missing a program that applies to its class. A MEASURE line with no limit. Text over the length limit. A value that isn't
on the list. Formulas.
```

## fleet\_list\_2026-01-12.xlsx

[Open the file](inputs/fleet_list_2026-01-12.xlsx) · Excel workbook, 9 KB

**Sheet: Fleet**

| RUBY HILL COACH LINES  -  FLEET LIST |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Odometers read in the yard Mon 1/12/26, E. Ward. Odometer is dash reading in miles. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Type | Yr | Make | Model | VIN | Plate | In service | Odo at in service | Engine | Trans | Brakes | Seats | GVWR | Lift | Parks at |
| 101 | Coach | 2015 | MCI | J4500 | 1M8PDMHA7FP014471 | CRK-418 | 2015-04-14 | 312 | Cummins ISX12 | Allison B500 | Air disc | 56 | 54000 | N | Ruby Hill |
| 102 | Coach | 2014 | MCI | J4500 | 1M8PDMHA2EP013906 | CRK-402 | 2014-06-02 | 290 | Cummins ISX12 | Allison B500 | Air disc | 56 | 54000 | N | - |
| 103 | Coach | 2016 | MCI | J4500 | 1M8PDMHA2GP014962 | CRK-431 | 2016-05-09 | 305 | Cummins ISX12 | Allison B500 | Air disc | 56 | 54000 | N | Ruby Hill |
| 104 | Coach | 2017 | Prevost | H3-45 | 2PCH33499HC728814 | CRM-107 | 2017-03-20 | 488 | Volvo D13 | Allison B500 | Air disc | 56 | 54500 | N | Golden lot |
| 105 | Coach | 2018 | MCI | J4500 | 1M8PDMHA0JP015583 | CRM-155 | 2018-02-12 | 276 | Detroit DD13 | Allison B500 | Air disc | 54 | 54000 | Y | Golden lot |
| 106 | Coach | 2018 | Prevost | H3-45 | 2PCH33494JC729360 | CRM-162 | 2018-09-04 | 512 | Volvo D13 | Allison B500 | Air disc | 56 | 54500 | N | Ruby Hill |
| 107 | Coach | 2019 | MCI | J4500 | 1M8PDMHA1KP016047 | CSD-220 | 2019-03-25 | 298 | Detroit DD13 | Allison B500 | Air disc | 56 | 54000 | N | Ruby Hill |
| 108 | Coach | 2022 | Prevost | H3-45 | 2PCH33499NC731207 | CTW-346 | 2022-04-18 | 455 | Volvo D13 | Allison B500 | Air disc | 54 | 54500 | Y | Golden lot |
| 109 | Coach | 2025 | MCI | J4500 | 1M8PDMHA7SP018112 | DBF-091 | 2025-12-08 | 1146 | Detroit DD13 | Allison B500 | Air disc | 54 | 54000 | Y | Ruby Hill |
| 201 | Minibus | 2020 | Ford E-450 | Starcraft Allstar | 1FDFE4FNXLDC18834 | CSW-612 | 2020-07-13 | 1020 | Ford 7.3L gas | Ford 6R140 | Hydraulic | 25 | 14500 | Y | Ruby Hill |
| 202 | Minibus | 2020 | Ford E-450 | Starcraft Allstar | 1FDFE4FN1LDC18835 | CSW-613 | 2020-07-13 | 1008 | Ford 7.3L gas | Ford 6R140 | Hydraulic | 27 | 14500 | N | Ruby Hill |
| 203 | Minibus | 2020 | Ford E-450 | Starcraft Allstar | 1FDFE4FN7LDC21190 | CSW-640 | 2020-10-05 | 995 | Ford 7.3L gas | Ford 6R140 | Hydraulic | 27 | 14500 | N | - |
| 204 | Minibus | 2021 | Ford E-450 | Starcraft Allstar | 1FDFE4FN6MDC07752 | CTB-288 | 2021-05-24 | 1033 | Ford 7.3L gas | Ford 6R140 | Hydraulic | 25 | 14500 | Y | Ruby Hill |
| 205 | Minibus | 2021 | Ford E-450 | Starcraft Allstar | 1FDFE4FN5MDC07760 | CTB-289 | 2021-05-24 | 1015 | Ford 7.3L gas | Ford 6R140 | Hydraulic | 27 | 14500 | N | Ruby Hill |
| 206 | Minibus | 2022 | Ford E-450 | Starcraft Allstar | 1FDFE4FN8NDC11318 | CTX-530 | 2022-02-07 | 1027 | Ford 7.3L gas | Ford 6R140 | Hydraulic | 27 | 14500 | N | Golden lot |
| 211 | Minibus | 2023 | Freightliner S2C | Starcraft Allstar XL | 4UZADRFC4PCUJ4417 | CVN-704 | 2023-03-06 | 1240 | Cummins B6.7 | Allison 2200 | Air drum | 37 | 26000 | Y | Golden lot |
| 212 | Minibus | 2023 | Freightliner S2C | Starcraft Allstar XL | 4UZADRFC6PCUJ4418 | CVN-705 | 2023-03-06 | 1236 | Cummins B6.7 | Allison 2200 | Air drum | 40 | 26000 | N | Golden lot |
| 213 | Minibus | 2024 | Freightliner S2C | Starcraft Allstar XL | 4UZADRFC5RCVE1093 | CXH-187 | 2024-05-20 | 1188 | Cummins B6.7 | Allison 2200 | Air drum | 37 | 26000 | Y | Ruby Hill |
| 214 | Minibus | 2025 | Freightliner S2C | Starcraft Allstar XL | 4UZADRFC4SCWB2256 | DAP-365 | 2025-08-11 | 1205 | Cummins B6.7 | Allison 2200 | Air drum | 40 | 26000 | N | Ruby Hill |
| 221 | Van | 2019 | Ford | Transit 350HD XLT | 1FBVU4XM1KKA42215 | CSE-903 | 2019-04-22 | 640 | Ford 3.7L gas | Ford 6R80 | Hydraulic | 14 | 10360 | N | Ruby Hill |
| 222 | Van | 2019 | Ford | Transit 350HD XLT | 1FBVU4XM3KKA42216 | CSE-904 | 2019-04-22 | 633 | Ford 3.7L gas | Ford 6R80 | Hydraulic | 14 | 10360 | N | Ruby Hill |
| 223 | Van | 2021 | Ford | Transit 350HD XLT | 1FBVU4X82MKA15580 | CTA-447 | 2021-03-01 | 655 | Ford 3.5L gas | Ford 10R80 | Hydraulic | 14 | 10360 | N | Golden lot |
| 224 | Van | 2021 | Ford | Transit 350HD XLT | 1FBVU4X85MKA15587 | CTA-448 | 2021-03-01 | 648 | Ford 3.5L gas | Ford 10R80 | Hydraulic | 14 | 10360 | N | Golden lot |
| 225 | Van | 2022 | Ford | Transit 350HD XLT | 1FBVU4X89NKA30921 | CTZ-116 | 2022-06-13 | 702 | Ford 3.5L gas | Ford 10R80 | Hydraulic | 14 | 10360 | N | Ruby Hill |
| 226 | Van | 2023 | Ford | Transit 350HD XLT | 1FBVU4X87PKB08874 | CVT-058 | 2023-07-10 | 689 | Ford 3.5L gas | Ford 10R80 | Hydraulic | 10 | 10360 | Y | Ruby Hill |
| 301 | Svc truck | 2018 | Ford | F-350 w/ service body | 1FT8W3B69JEB61147 | AXT-772 | 2018-08-06 | 41 | Ford 6.2L gas | Ford 6R140 | Hydraulic | 5 | 11500 | N | Ruby Hill |

… (more columns in the original file)

## kickoff\_notes\_2026-01-08.docx

[Open the file](inputs/kickoff_notes_2026-01-08.docx) · Word document, 37 KB

#### WrenchLedger kickoff, what we decided

Thursday January 8, 2026, 1:30 pm, shop office  
Lorraine Crabtree, Matthew Papadakis, Luz Abebe (safety), Ethan Ward (dispatch), Mei Singh (WrenchLedger, by phone)  
Notes by Luz Abebe

##### Dates

- Load file goes to Mei by end of day Friday January 16. Go-live is Monday February 2.

- Load date is January 12, 2026. Ethan reads every odometer that morning and updates the fleet list. Due and overdue are figured as of that date.

##### Units

- Load every unit we still own. Sold and totaled units stay out.

- 205 gets loaded as DOWN. Its PMs keep running like everybody else's.

- Unit IDs are class code, dash, unit number, like MC-104. Classes: MC coaches, MG Ford minibuses, MD Freightliner minibuses, VN vans, SV service truck.

- Sites: RH is Ruby Hill, GL is the Golden lot.

- 107 had its cluster changed. Life miles go in, so it needs the offset.

##### PM programs

- Sheets Rev 4 are the starting point, same intervals. Program IDs are the sheet codes, except LIFT is LFT and A/C is ACS because WrenchLedger won't take a slash and Mei wants three letters on the shared ones.

- The service truck runs on the van sheets. It also gets DOT and EXT.

- The four Freightliners never had their own sheets, we've been running them on the Ford ones. They get their own programs now, built from the S2C chart Noah typed up. Driver area, body and passenger items come off the Ford sheets.

| **Program**       | **Miles** | **Time**  |
|-------------------|-----------|-----------|
| MD-A              | 5,000     | 90 days   |
| MD-B (includes A) | 15,000    | 6 months  |
| MD-C (includes B) | 30,000    | 12 months |
| MD-L              | 100,000   | 48 months |
| MD-V              | 150,000   | 48 months |

- Put each chart item in the longest one that doesn't run it past its chart interval, miles or months.

- A, B and C services already in the log for the Freightliners count for MD-A, MD-B and MD-C. No L or V has been done on any of them.

- Warnings: 10% of the mileage interval. 14 days on anything 6 months or shorter, 30 days on anything longer, including WIN and ACS.

- Hold on fail is Y for anything that would put the unit out of service at the roadside, and for everything that has to work on emergency exits and lifts. The rest is N. Matthew makes the call line by line.

##### Not in this load

- Parts lists, labor hours, shop equipment and old repair history. Those come after go-live.

## shop\_PM\_sheets\_rev4.docx

[Open the file](inputs/shop_PM_sheets_rev4.docx) · Word document, 45 KB

#### Shop PM sheets, Rev 4

March 2024. Copy the sheet you need, fill in unit, odometer and date, initial every line, turn it in to the shop office.

##### Which sheet, which unit

| **Sheet** | **Service**               | **Units and interval**                                                               |
|-----------|---------------------------|--------------------------------------------------------------------------------------|
| MC-A      | Coach A service           | Coaches. Every 6,000 mi or 60 days                                                   |
| MC-B      | Coach B service           | Coaches. Every 3rd A (18,000 mi) or 6 months. Do the A first                         |
| MC-C      | Coach C service           | Coaches. Every 4th B (72,000 mi) or 12 months. Do A and B first                      |
| MC-L      | Coach long service        | Coaches. Every 150,000 mi or 48 months. Books separate from C                        |
| MG-A      | Ford minibus A service    | E-450s. Every 5,000 mi or 90 days                                                    |
| MG-B      | Ford minibus B service    | E-450s. Every 3rd A (15,000 mi) or 6 months. Do the A first                          |
| MG-C      | Ford minibus C service    | E-450s. Every 2nd B (30,000 mi) or 12 months. Do A and B first                       |
| MG-L      | Ford minibus long service | E-450s. Every 90,000 mi or 60 months                                                 |
| VN-A      | Van A service             | Transits and the service truck. Every 5,000 mi or 120 days                           |
| VN-B      | Van B service             | Transits and the service truck. Every 4th A (20,000 mi) or 12 months. Do the A first |
| VN-L      | Van long service          | Transits and the service truck. Every 100,000 mi or 60 months                        |
| EMX       | Emergency exits           | Everything that carries passengers. Every 90 days (396.3)                            |
| DOT       | Annual inspection         | Every unit. 12 months (396.17)                                                       |
| LIFT      | Wheelchair lift           | Every unit with a lift. Every 90 days                                                |
| EXT       | Fire extinguishers        | Every unit. 12 months, outside vendor tags them                                      |
| WIN       | Winter prep               | Coaches and minibuses. Due Sept 1 every year                                         |
| A/C       | Spring A/C                | Everything that carries passengers. Due May 1 every year                             |

##### Shop limits

|                      | **Coach**       | **Ford minibus** | **Van / service truck** |
|----------------------|-----------------|------------------|-------------------------|
| Tread, steer / front | 5/32 min        | 5/32 min         | 5/32 min                |
| Tread, all other     | 4/32 min        | 4/32 min         | 4/32 min                |
| Brake pad            | 5 mm            | 4/32             | 4/32                    |
| Rotor                | 37 mm           | Cast on rotor    | Cast on rotor           |
| Wheel nuts, ft-lb    | 475             | 140              | 150 (truck 165)         |
| Cold tire psi        | 120 / 100 / 100 | 75 / 80          | Door placard            |
| Tire psi, OK within  | 5 either way    | 5 either way     | 5 either way            |

Mileage or time, whichever comes first. Coach tire pressures are steer / drive / tag, minibus are front / rear.

#### MC-A Coach A service

Coaches. Every 6,000 mi or 60 days

Unit \_\_\_\_\_\_\_\_ Odo \_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_ Tech \_\_\_\_\_\_\_\_

| **\#** | **Item**                                                                                  | **OK** | **Fixed** | **Write up** |
|--------|-------------------------------------------------------------------------------------------|--------|-----------|--------------|
|        | **Undercarriage / pit**                                                                   |        |           |              |
| 1      | Grease driveline U-joints and slip, steering joints, tag axle pivots. Wipe fittings first |        |           |              |
| 2      | Steering: tie rods, drag link, ball joints for play. Free play at wheel, 2" max           |        |           |              |
| 3      | Air bags, shocks, radius rods, height valves. Look for rubbing and broken brackets        |        |           |              |
| 4      | Brakes: rotors for cracks, calipers move on slides, hoses and chambers not rubbing        |        |           |              |
| 5      | Tires: record low tread each axle. Cuts, bulges, uneven wear, dual spacing                |        |           |              |
| 6      | Set tires cold: steer 120, drive 100, tag 100                                             |        |           |              |
| 7      | Wheels: loose nuts, rust streaks, cracked rims. Hub oil level and seals                   |        |           |              |
| 8      | Exhaust / DPF housing / DEF lines: leaks, loose clamps                                    |        |           |              |
|        | **Engine bay**                                                                            |        |           |              |
| 9      | Oil, coolant, trans, p/s, DEF: levels, top off                                            |        |           |              |
| 10     | Belts, tensioners, hoses, fan drive: wear and leaks                                       |        |           |              |
| 11     | Fire suppression gauge in the green, nozzle caps on                                       |        |           |              |
|        | **Air system**                                                                            |        |           |              |
| 12     | Build 85 to 100 psi, 45 sec max at high idle. Governor cut-out 120 to 135                 |        |           |              |
| 13     | Leak down, engine off, brakes applied, 3 psi max in 1 min                                 |        |           |              |
| 14     | Low air warning comes on at 55 psi or higher                                              |        |           |              |
| 15     | Drain tanks, note oil or water                                                            |        |           |              |
|        | **Walk around / inside**                                                                  |        |           |              |
| 16     | All outside lights and reflectors. Horn, wipers, washers, mirrors                         |        |           |              |
| 17     | Entry door, kneel, baggage door latches and struts                                        |        |           |              |
| 18     | Seats, seat belts, aisle and step lights, handrails, PA                                   |        |           |              |
| 19     | Triangles, extinguisher charged and mounted, spare fuses                                  |        |           |              |

#### MC-B Coach B service

Coaches. Every 3rd A (18,000 mi) or 6 months. Do the A first

Unit \_\_\_\_\_\_\_\_ Odo \_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_ Tech \_\_\_\_\_\_\_\_

| **\#** | **Item**                                                                           | **OK** | **Fixed** | **Write up** |
|--------|------------------------------------------------------------------------------------|--------|-----------|--------------|
|        | **Engine**                                                                         |        |           |              |
| 1      | Change oil and filter. Pull oil sample before draining                             |        |           |              |
| 2      | Fuel filters, primary and secondary. Drain water separator, prime, check for leaks |        |           |              |
| 3      | Coolant freeze point, -34 F or lower                                               |        |           |              |
| 4      | DEF quality with refractometer, 31 to 34%                                          |        |           |              |
|        | **Brakes / wheels**                                                                |        |           |              |
| 5      | Measure pads, low reading each axle (steer, drive, tag), 5 mm min                  |        |           |              |
| 6      | Measure rotors, low reading each axle, 37 mm min                                   |        |           |              |
| 7      | Parking brake holds in gear at 1,000 rpm                                           |        |           |              |
| 8      | Torque wheel nuts, 475 ft-lb                                                       |        |           |              |
|        | **Electrical**                                                                     |        |           |              |
| 9      | Batteries: clean and tighten, rest voltage 12.4 V min each battery                 |        |           |              |
| 10     | Alternator output, 27.5 to 28.5 V at high idle with A/C on                         |        |           |              |
|        | **Body / HVAC**                                                                    |        |           |              |
| 11     | Return air and driver heater filters, replace                                      |        |           |              |
| 12     | Restroom: pump, flush, vent fan, dump valve leaks                                  |        |           |              |

#### MC-C Coach C service

Coaches. Every 4th B (72,000 mi) or 12 months. Do A and B first

Unit \_\_\_\_\_\_\_\_ Odo \_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_ Tech \_\_\_\_\_\_\_\_

| **\#** | **Item**                                                   | **OK** | **Fixed** | **Write up** |
|--------|------------------------------------------------------------|--------|-----------|--------------|
|        | **Engine / driveline**                                     |        |           |              |
| 1      | Engine air filter, replace. Reset restriction gauge        |        |           |              |
| 2      | Crankcase breather filter, replace                         |        |           |              |
| 3      | DEF pump filter, replace                                   |        |           |              |
| 4      | Engine and trans mounts, cracks and loose bolts            |        |           |              |
| 5      | Scan engine, trans, ABS. Print codes, clear, road test     |        |           |              |
|        | **Chassis**                                                |        |           |              |
| 6      | Air dryer cartridge, replace. Check purge valve and heater |        |           |              |
| 7      | Alignment check all axles, steer toe 0 to 1/8" in          |        |           |              |
| 8      | Wheel bearing end play, steer and tag, .005" max           |        |           |              |
| 9      | Frame and bulkhead welds, corrosion in the baggage bays    |        |           |              |
|        | **Electrical**                                             |        |           |              |
| 10     | Starter and ground cables, voltage drop .5 V max cranking  |        |           |              |

#### MC-L Coach long service

Coaches. Every 150,000 mi or 48 months. Books separate from C

Unit \_\_\_\_\_\_\_\_ Odo \_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_ Tech \_\_\_\_\_\_\_\_

| **\#** | **Item**                                                  | **OK** | **Fixed** | **Write up** |
|--------|-----------------------------------------------------------|--------|-----------|--------------|
|        | **Fluids**                                                |        |           |              |
| 1      | Trans fluid and both filters (TES 668). Reset prognostics |        |           |              |
| 2      | Drive axle lube, clean magnet, new gasket                 |        |           |              |
| 3      | Coolant: drain, flush, refill, new thermostats            |        |           |              |
| 4      | P/S and fan drive fluid and filters                       |        |           |              |
| 5      | DPF: pull and send out for cleaning, new gaskets          |        |           |              |

#### MG-A Ford minibus A service

E-450s. Every 5,000 mi or 90 days

Unit \_\_\_\_\_\_\_\_ Odo \_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_ Tech \_\_\_\_\_\_\_\_

| **\#** | **Item**                                                          | **OK** | **Fixed** | **Write up** |
|--------|-------------------------------------------------------------------|--------|-----------|--------------|
|        | **Engine**                                                        |        |           |              |
| 1      | Change oil and filter                                             |        |           |              |
| 2      | Coolant, trans, p/s, brake fluid, washer: levels, top off         |        |           |              |
| 3      | Belt, hoses, fan clutch: wear and leaks                           |        |           |              |
|        | **Under**                                                         |        |           |              |
| 4      | Grease ball joints, tie rods, driveline                           |        |           |              |
| 5      | Steering and front end for play. Free play at wheel, 2" max       |        |           |              |
| 6      | Springs, shocks, U-bolts, body mounts                             |        |           |              |
| 7      | Brakes: rotors, calipers, hoses, lines, fluid leaks               |        |           |              |
| 8      | Tires: record low tread each axle. Cuts, uneven wear, inner duals |        |           |              |
| 9      | Set tires cold: front 75, rear 80                                 |        |           |              |
| 10     | Wheels: loose nuts, rust streaks. Exhaust hangers and leaks       |        |           |              |
|        | **Body**                                                          |        |           |              |
| 11     | All outside lights and reflectors. Horn, wipers, washers, mirrors |        |           |              |
| 12     | Passenger door and interlock, steps, step lights, handrails       |        |           |              |
| 13     | Seats, seat belts, floor and floor covering                       |        |           |              |
| 14     | Triangles, extinguisher charged and mounted, first aid kit        |        |           |              |

#### MG-B Ford minibus B service

E-450s. Every 3rd A (15,000 mi) or 6 months. Do the A first

Unit \_\_\_\_\_\_\_\_ Odo \_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_ Tech \_\_\_\_\_\_\_\_

| **\#** | **Item**                                                           | **OK** | **Fixed** | **Write up** |
|--------|--------------------------------------------------------------------|--------|-----------|--------------|
|        | **Chassis**                                                        |        |           |              |
| 1      | Measure pads, low reading each axle, 4/32 min                      |        |           |              |
| 2      | Parking brake holds on the ramp                                    |        |           |              |
| 3      | Torque wheel nuts, 140 ft-lb                                       |        |           |              |
| 4      | Rear diff level and seals                                          |        |           |              |
|        | **Engine / electrical**                                            |        |           |              |
| 5      | Coolant freeze point, -34 F or lower                               |        |           |              |
| 6      | Batteries: clean and tighten, rest voltage 12.4 V min each battery |        |           |              |
| 7      | Alternator output, 13.8 to 14.7 V                                  |        |           |              |
|        | **Body**                                                           |        |           |              |
| 8      | Rear heater and A/C filters, clean or replace                      |        |           |              |

#### MG-C Ford minibus C service

E-450s. Every 2nd B (30,000 mi) or 12 months. Do A and B first

Unit \_\_\_\_\_\_\_\_ Odo \_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_ Tech \_\_\_\_\_\_\_\_

| **\#** | **Item**                                               | **OK** | **Fixed** | **Write up** |
|--------|--------------------------------------------------------|--------|-----------|--------------|
|        | **Engine / driveline**                                 |        |           |              |
| 1      | Engine air filter, replace                             |        |           |              |
| 2      | Trans fluid and filter                                 |        |           |              |
| 3      | Scan engine, trans, ABS. Print codes, clear, road test |        |           |              |
|        | **Chassis**                                            |        |           |              |
| 4      | Brake fluid moisture, 3% max                           |        |           |              |
| 5      | Front wheel bearings: clean, repack, new seals         |        |           |              |
| 6      | Alignment check, toe 0 to 1/8" in                      |        |           |              |
| 7      | Body to frame bolts, retorque. Cage and floor rust     |        |           |              |

#### MG-L Ford minibus long service

E-450s. Every 90,000 mi or 60 months

Unit \_\_\_\_\_\_\_\_ Odo \_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_ Tech \_\_\_\_\_\_\_\_

| **\#** | **Item**                                      | **OK** | **Fixed** | **Write up** |
|--------|-----------------------------------------------|--------|-----------|--------------|
| 1      | Spark plugs and wires                         |        |           |              |
| 2      | Coolant: drain, flush, refill, new thermostat |        |           |              |
| 3      | Rear diff lube                                |        |           |              |
| 4      | Serpentine belt and tensioner, replace        |        |           |              |

#### VN-A Van A service

Transits and the service truck. Every 5,000 mi or 120 days

Unit \_\_\_\_\_\_\_\_ Odo \_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_ Tech \_\_\_\_\_\_\_\_

| **\#** | **Item**                                                    | **OK** | **Fixed** | **Write up** |
|--------|-------------------------------------------------------------|--------|-----------|--------------|
| 1      | Change oil and filter                                       |        |           |              |
| 2      | Coolant, brake fluid, washer: levels, top off               |        |           |              |
| 3      | Belt and hoses: wear and leaks                              |        |           |              |
| 4      | Steering, ball joints, struts, rear springs: play and leaks |        |           |              |
| 5      | Brakes: rotors, calipers, hoses, lines                      |        |           |              |
| 6      | Tires: record low tread each axle. Set cold to door placard |        |           |              |
| 7      | All outside lights. Horn, wipers, washers, mirrors          |        |           |              |
| 8      | Doors, seats, seat belts, running board                     |        |           |              |
| 9      | Triangles, extinguisher charged and mounted                 |        |           |              |

#### VN-B Van B service

Transits and the service truck. Every 4th A (20,000 mi) or 12 months. Do the A first

Unit \_\_\_\_\_\_\_\_ Odo \_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_ Tech \_\_\_\_\_\_\_\_

| **\#** | **Item**                                                 | **OK** | **Fixed** | **Write up** |
|--------|----------------------------------------------------------|--------|-----------|--------------|
| 1      | Measure pads, low reading each axle, 4/32 min            |        |           |              |
| 2      | Torque wheel nuts (Transit 150, service truck 165 ft-lb) |        |           |              |
| 3      | Engine air filter and cabin filter, replace              |        |           |              |
| 4      | Coolant freeze point, -34 F or lower                     |        |           |              |
| 5      | Battery: clean and tighten, rest voltage 12.4 V min      |        |           |              |
| 6      | Brake fluid moisture, 3% max                             |        |           |              |
| 7      | Driveshaft, guibo and center bearing: cracks and play    |        |           |              |
| 8      | Scan engine, trans, ABS. Print codes, clear, road test   |        |           |              |

#### VN-L Van long service

Transits and the service truck. Every 100,000 mi or 60 months

Unit \_\_\_\_\_\_\_\_ Odo \_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_ Tech \_\_\_\_\_\_\_\_

| **\#** | **Item**                      | **OK** | **Fixed** | **Write up** |
|--------|-------------------------------|--------|-----------|--------------|
| 1      | Spark plugs                   |        |           |              |
| 2      | Coolant: drain, flush, refill |        |           |              |
| 3      | Trans fluid and filter        |        |           |              |
| 4      | Rear diff lube                |        |           |              |

#### EMX Emergency exits

Everything that carries passengers. Every 90 days (396.3)

Unit \_\_\_\_\_\_\_\_ Odo \_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_ Tech \_\_\_\_\_\_\_\_

| **\#** | **Item**                                                              | **OK** | **Fixed** | **Write up** |
|--------|-----------------------------------------------------------------------|--------|-----------|--------------|
| 1      | Push-out windows: open every one, releases freely, closes and latches |        |           |              |
| 2      | Roof hatches open, close and seal                                     |        |           |              |
| 3      | Emergency door / rear doors open from inside, buzzer works            |        |           |              |
| 4      | Exit decals and instructions readable at every exit                   |        |           |              |
| 5      | Exit marking lights work                                              |        |           |              |
| 6      | Main door manual release works                                        |        |           |              |

#### DOT Annual inspection

Every unit. 12 months (396.17)

Unit \_\_\_\_\_\_\_\_ Odo \_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_ Tech \_\_\_\_\_\_\_\_

| **\#** | **Item**                                                                                                | **OK** | **Fixed** | **Write up** |
|--------|---------------------------------------------------------------------------------------------------------|--------|-----------|--------------|
| 1      | Full inspection per Appendix A to Part 396, every section that applies. Use the red form for signatures |        |           |              |
| 2      | Inspector signs, copy in the bus, copy in the office file, new sticker                                  |        |           |              |

#### LIFT Wheelchair lift

Every unit with a lift. Every 90 days

Unit \_\_\_\_\_\_\_\_ Odo \_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_ Tech \_\_\_\_\_\_\_\_

| **\#** | **Item**                                                               | **OK** | **Fixed** | **Write up** |
|--------|------------------------------------------------------------------------|--------|-----------|--------------|
| 1      | Record cycle counter                                                   |        |           |              |
| 2      | Cycle twice empty, once with the 600 lb test weight. Smooth, no drift  |        |           |              |
| 3      | Outer barrier and inner roll stop, stay up with weight on them         |        |           |              |
| 4      | Interlock: bus will not move with lift out                             |        |           |              |
| 5      | Manual backup pump, full down and up                                   |        |           |              |
| 6      | Pins, chains, rollers, handrails, platform lights                      |        |           |              |
| 7      | Grease pivots. Hydraulic fluid level and leaks                         |        |           |              |
| 8      | Tie-downs and shoulder belts, every position: webbing, ratchets, track |        |           |              |

#### EXT Fire extinguishers

Every unit. 12 months, outside vendor tags them

Unit \_\_\_\_\_\_\_\_ Odo \_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_ Tech \_\_\_\_\_\_\_\_

| **\#** | **Item**                                                              | **OK** | **Fixed** | **Write up** |
|--------|-----------------------------------------------------------------------|--------|-----------|--------------|
| 1      | Vendor annual maintenance and new tag, every extinguisher on the unit |        |           |              |
| 2      | Bracket tight, right size and type for the unit                       |        |           |              |

#### WIN Winter prep

Coaches and minibuses. Due Sept 1 every year

Unit \_\_\_\_\_\_\_\_ Odo \_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_ Tech \_\_\_\_\_\_\_\_

| **\#** | **Item**                                                                    | **OK** | **Fixed** | **Write up** |
|--------|-----------------------------------------------------------------------------|--------|-----------|--------------|
| 1      | Chains on board, full set, right size, tensioners. I-70 carry starts Sept 1 |        |           |              |
| 2      | Tread 6/32 min all positions for winter                                     |        |           |              |
| 3      | Heaters, defroster, booster pump, full heat at driver and rear              |        |           |              |
| 4      | Battery load test, each battery                                             |        |           |              |
| 5      | Block heater and cord                                                       |        |           |              |
| 6      | Air dryer heater (air brake units)                                          |        |           |              |
| 7      | Winter washer fluid. Shovel and sand on board                               |        |           |              |

#### A/C Spring A/C

Everything that carries passengers. Due May 1 every year

Unit \_\_\_\_\_\_\_\_ Odo \_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_ Tech \_\_\_\_\_\_\_\_

| **\#** | **Item**                                           | **OK** | **Fixed** | **Write up** |
|--------|----------------------------------------------------|--------|-----------|--------------|
| 1      | Clean condenser and evaporator coils, clear drains |        |           |              |
| 2      | Compressor belt, clutch, mounts                    |        |           |              |
| 3      | Leak check with sniffer, all fittings              |        |           |              |
| 4      | Vent temp after 15 min, 55 F max front and rear    |        |           |              |
| 5      | Blowers all speeds, condenser fans                 |        |           |              |

## shop\_service\_log.xlsx

[Open the file](inputs/shop_service_log.xlsx) · Excel workbook, 25 KB

**Sheet: Log**

| SHOP SERVICE LOG   7/1/24 to 1/9/26 |   |   |   |   |   |
|---|---|---|---|---|---|
| Codes: A, B, C = PM sheet for that type of unit. EMX = emergency exits. DOT = annual. LIFT = wheelchair lift. EXT = extinguishers. WIN = winter prep. A/C = spring A/C. R = repair. |   |   |   |   |   |
| B means the A was done too. C means A and B were done too. Odo is what the dash reads. |   |   |   |   |   |
| Date | Unit | Odo | Svc | Work done / remarks | Tech |
| 2024-07-04 | 223 | 71253 | R | Batt repl | JR |
| 2024-07-05 | 221 | 119051 | R | Batt repl | NH |
| 2024-07-10 | 104 | 450519 | B | Small leak at valve cover, watch | KR |
| 2024-07-10 | 202 | 92458 | DOT | Passed, new sticker | NH |
| 2024-07-12 | 211 | 36182 | EMX |   | NH |
| 2024-07-15 | 108 | 137218 | EMX, LIFT |   | JR |
| 2024-07-15 | 201 | 89214 | DOT | Passed, new sticker | KR |
| 2024-07-15 | 205 | 67678 | R | Front pads and rotors | JR |
| 2024-07-17 | 106 | 364258 | R | R/R drag link | NH |
| 2024-07-18 | 107 | 360521 | R | R/R LR marker light | NH |
| 2024-07-18 | 211 | 36614 | R | R/R LR marker light | NH |
| 2024-07-18 | 222 | 115409 | EMX |   | KR |
| 2024-07-22 | 102 | 601997 | R | Repl turbo actuator | NH |
| 2024-07-22 | 221 | 120114 | EMX | Good | JR |
| 2024-07-23 | 204 | 69119 | EMX, LIFT |   | KR |
| 2024-07-23 | 226 | 21069 | DOT | Passed, new sticker | JR |
| 2024-07-25 | 102 | 602558 | A | Seat belt latch seat 9 repl | JR |
| 2024-07-25 | 224 | 64569 | EMX | Good | KR |
| 2024-07-26 | 106 | 365870 | B | Good | NH |
| 2024-07-29 | 105 | 393593 | EMX |   | KR |
| 2024-07-29 | 107 | 362285 | A, WIN | Topped DEF | KR |
| 2024-07-29 | 108 | 139624 | A |   | KR |
| 2024-07-30 | 206 | 53429 | EMX |   | JR |
| 2024-07-31 | 105 | 394014 | B | Topped DEF | NH |
| 2024-08-05 | 103 | 517640 | A |   | NH |
| 2024-08-05 | 213 | 6784 | A | Wrote up 2 marker lights, fixed | JR |
| 2024-08-06 | 101 | 588905 | A, EMX | Steer tires getting low, watch | KR |
| 2024-08-06 | 105 | 395018 | R | Entry door air cylinder leaking, resealed | JR |
| 2024-08-06 | 226 | 21825 | EMX |   | NH |
| 2024-08-07 | 212 | 39748 | EMX, WIN |   | NH |
| 2024-08-08 | 203 | 67295 | WIN |   | KR |
| 2024-08-08 | 222 | 116714 | A | Small leak at valve cover, watch | NH |
| 2024-08-09 | 106 | 368400 | R | Repl destination sign fuse | KR |
| 2024-08-09 | 201 | 90728 | EMX |   | KR |
| 2024-08-09 | 206 | 54059 | A |   | JR |
| 2024-08-12 | 104 | 456436 | A | Steer tires getting low, watch | KR |
| 2024-08-12 | 106 | 368954 | WIN |   | KR |
| 2024-08-12 | 204 | 70367 | WIN |   | JR |
| 2024-08-12 | 205 | 69549 | A | Steer tires getting low, watch | NH |
| 2024-08-14 | 103 | 519410 | WIN |   | NH |
| 2024-08-14 | 108 | 142363 | R | DPF face clean, forced regen OK | KR |
| 2024-08-14 | 301 | 81275 | DOT | Passed, new sticker | KR |
| 2024-08-15 | 202 | 94733 | B |   | NH |
| 2024-08-16 | 102 | 605702 | WIN |   | NH |
| 2024-08-16 | 213 | 7676 | WIN |   | KR |
| 2024-08-19 | 201 | 91339 | A | Wrote up 2 marker lights, fixed | KR |
| 2024-08-19 | 203 | 67905 | A, EMX |   | JR |
| 2024-08-20 | 108 | 143610 | B, WIN | Steer tires getting low, watch | NH |
| 2024-08-20 | 206 | 54734 | WIN |   | JR |
| 2024-08-20 | 223 | 74279 | A | Good | KR |
| 2024-08-20 | 225 | 43560 | EMX |   | KR |
| 2024-08-21 | 101 | 590408 | WIN |   | NH |
| 2024-08-21 | 104 | 458063 | WIN |   | KR |
| 2024-08-22 | 211 | 39182 | A, WIN | Ford sheet plus stroke check, all in limits | KR |
| 2024-08-22 | 221 | 121798 | A |   | KR |
| 2024-08-22 | 223 | 74402 | R | R/R LR marker light | KR |

… (493 more rows in the original file)

**Sheet: Long services**

| LONG SERVICES (the L sheets), last one done. From the board in the shop office |   |   |   |
|---|---|---|---|
| Unit | Last L done | Odo | Remarks |
| 101 | 2023-10-09 | 561870 | Trans filters only came in late, finished same week |
| 103 | 2024-02-20 | 489260 |   |
| 104 | 2024-11-12 | 470415 | DPF back from Colorado Diesel Filter 11/14 |
| 105 | 2023-05-16 | 322410 |   |
| 106 | 2024-08-21 | 368940 |   |
| 107 | 2024-06-11 | 341250 |   |
| 108 | 2024-10-01 | 149780 |   |
| 109 |   |   | Not done yet |
| 201 | 2025-01-21 | 99980 |   |
| 202 | 2024-04-16 | 87020 |   |
| 204 | 2025-06-10 | 89210 | Plugs, belt, coolant, diff |
| 205 |   |   | Not done yet |
| 206 |   |   | Not done yet |
| 211 |   |   | Not done yet |
| 212 |   |   | Not done yet |
| 213 |   |   | Not done yet |
| 214 |   |   | Not done yet |
| 221 | 2023-04-11 | 97450 |   |
| 222 | 2023-06-06 | 95115 |   |
| 223 |   |   | Not done yet |
| 224 |   |   | Not done yet |
| 225 |   |   | Not done yet |
| 226 |   |   | Not done yet |
| 301 | 2023-08-22 | 71300 |   |
