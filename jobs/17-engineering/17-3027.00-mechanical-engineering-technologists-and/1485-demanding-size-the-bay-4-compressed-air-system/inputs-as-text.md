# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_CAS-2601\_Design\_Basis\_RevB.docx

[Open the file](inputs/01_CAS-2601_Design_Basis_RevB.docx) · Word document, 39 KB

**Design Basis: Central Compressed Air System Replacement**

Project CAS-2601, Bay 4 expansion. 19200 block S. Normandie Ave., Harbor Gateway, Los Angeles, CA

| **Rev** | **Date**   | **By**    | **Change**                                                                                                                                  |
|---------|------------|-----------|---------------------------------------------------------------------------------------------------------------------------------------------|
| A       | 11/18/2025 | K. Hanson | Issued for comment                                                                                                                          |
| B       | 01/07/2026 | K. Hanson | 3.4 added at Bond Shop's request. 3.6 revised from "N+1 desirable". 3.7 moved to S. Kelley's email. Leak allowance added to the Bay 4 list. |

#### 1 Scope

**1.1** Replace the compressor room plant with one new central system serving Bays 1 to 3 and the new Bay 4. Bay 4 brings autoclave AC-2 (bought used from a closed shop in Wichita), blast room BB-2, touch-up booth PB-3, a clean lay-up room and a trim and assembly area.

**1.2** Demolish C-1, C-2, dryer RD-1, dryer DD-1 and receiver R-1. Nothing in the compressor room is reused.

**1.3** Distribution mains are under a separate Phase 1 contract and are already released. Sizes are fixed as shown on M-201.

#### 2 Site and reference conditions

| **Item**              | **Value**                                                                     |
|-----------------------|-------------------------------------------------------------------------------|
| Barometric pressure   | 14.67 psia                                                                    |
| Outdoor summer design | 95 °F dry bulb, 40% RH coincident                                             |
| Compressor room       | Not more than 10 °F above outdoors at full running load                       |
| Compressor intake     | From the compressor room, through the package filter. No ducted intake.       |
| scfm in this project  | 14.5 psia, 68 °F, 0% RH (same reference as ISO 1217 and the CAGI data sheets) |

#### 3 Performance

**3.1** Supply pressure. Sequencer set point 105 psig, sensed at the dry receiver. Not less than 95 psig at the AC-2 drop at any time.

**3.2** Air quality. Pressure dew point of -40 °F or lower at paint, bond primer, bond prep and breathing air. +38 °F pressure dew point everywhere else. Oil carryover 0.01 ppm or lower at paint and bond.

**3.3** Demand basis. Size on the highest coincident 15-minute average, not on shift averages and not on connected load. For existing production use what FT-1 measured rather than the nameplate list. Add 10% for growth on production demand. No growth on autoclave charging or dryer purge.

**3.4** Autoclaves. AC-2 to pressurize at 5 psi/min, same as AC-1, so it can turn two loads a day (A. Wood). Either autoclave can start at any time.

**3.5** Blast rooms. BB-1 and BB-2 both blasting at the same time, both shifts (W. Russell).

**3.6** Reliability. With any one compressor out of service, the rest carry the full design demand at their rated pressure. When a running compressor trips, the standby starts on its own and 3.1 still holds.

**3.7** Electrical. Everything in the compressor room stays inside the limit S. Kelley gives.

**3.8** Machines. Air-cooled, lubricated rotary screw, Tarrant line to match our maintenance contract. Three pads, so three compressors at most, all three permanently installed.

**3.9** Ventilation. State the outdoor air quantity the compressor room needs, and how the packages are to discharge their cooling air.

**3.10** Codes. The set goes to LADBS for plan check. Meet the codes in force on the filing date, planned for the week of February 16, 2026.

#### 4 Reference documents

| **File** | **Contents**                                                         |
|----------|----------------------------------------------------------------------|
| 02       | Air user list, existing building and Bay 4, from the area leads      |
| 03       | FT-1 header trend, December 8 to 14, 2025, 1 minute                  |
| 04       | Autoclave data and cure process sheet BSP-114                        |
| 05       | Autoclave run log for the trend week and the April 2026 plan         |
| 06, 07   | Dominguez Air Equipment budget proposal and Tarrant engineering data |
| 08 to 11 | Emails from Kelley, Patterson, Russell and Knight                    |
| 12       | M-201 compressed air one-line                                        |

#### 5 Equipment tags

Compressors AC-101, AC-102, AC-103. Wet receiver WR-101. Pre-filter PF-101. Main dryer RD-101. After-filter AF-101. -40 °F dryer DD-101. Dry receiver DR-101. Room supply fan SF-101. Don't confuse AC-101 (compressor) with AC-1 (autoclave).

## 02\_Air\_User\_List\_Rev3.xlsx

[Open the file](inputs/02_Air_User_List_Rev3.xlsx) · Excel workbook, 12 KB

**Sheet: Existing Bays 1-3**

| CAS-2601 Air user list, existing building |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From area leads' walkdown, Nov 2025. Rev 3, 12/19/2025. scfm per design basis unless another unit is shown. |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Area | Description | Qty installed | Most in use at once | Flow each while running | Flow unit | Pressure at tool, psig | On-time in a busy 15 min, % | On-time, shift average, % | Dew point, °F | Status | Notes |
| M-01 | Bay 1 Machine | Haas VF-5 machining center, air blast and tool change | 2 | 2 | 12 | scfm | 90 | 60 | 35 | +38 | Existing |   |
| M-02 | Bay 1 Machine | 5-axis gantry mill, spindle purge | 1 | 1 | 9 | scfm | 90 | 100 | 80 | +38 | Existing | Purge stays on when machine is idle |
| M-03 | Bay 1 Machine | Manual lathes, chuck clamps | 3 | 2 | 3 | scfm | 90 | 20 | 10 | +38 | Existing |   |
| M-04 | Bay 1 Machine | Deburr bench die grinders, 1/4 in collet | 6 | 4 | 20 | scfm | 90 | 55 | 25 | +38 | Existing |   |
| M-05 | Bay 1 Machine | Coolant mist collectors, pulse jet | 2 | 2 | 4 | scfm | 90 | 100 | 60 | +38 | Existing |   |
| M-06 | Bay 1 Machine | Waterjet table, abrasive hopper and valves | 1 | 1 | 6 | scfm | 90 | 80 | 30 | +38 | Existing |   |
| M-07 | Bay 1 Machine | Blow-off guns | 8 | 3 | 12 | scfm | 80 | 15 | 8 | +38 | Existing | OSHA tips fitted 2023 |
| M-08 | Bay 1 Machine | CMM air bearings | 1 | 1 | 5 | scfm | 75 | 100 | 100 | +38 | Existing | Own point-of-use filter/dryer |
| S-01 | Bay 2 Sheet metal | Rivet guns, 4X | 10 | 4 | 18 | scfm | 90 | 25 | 15 | +38 | Existing |   |
| S-02 | Bay 2 Sheet metal | C-squeezers | 4 | 2 | 6 | scfm | 90 | 20 | 10 | +38 | Existing |   |
| S-03 | Bay 2 Sheet metal | Drill motors, 90-degree and pistol | 14 | 5 | 22 | scfm | 90 | 25 | 12 | +38 | Existing |   |
| S-04 | Bay 2 Sheet metal | Rivet shavers | 4 | 2 | 25 | scfm | 90 | 20 | 8 | +38 | Existing |   |
| S-05 | Bay 2 Sheet metal | Hydro-pneumatic press brake clamps | 1 | 1 | 4 | scfm | 90 | 50 | 20 | +38 | Existing |   |
| S-06 | Bay 2 Sheet metal | Positioner air motors, nacelle fixtures | 3 | 2 | 30 | scfm | 90 | 10 | 4 | +38 | Existing |   |
| S-07 | Bay 2 Sheet metal | DA sanders, 6 in, composite trim benches | 3 | 2 | 17 | scfm | 90 | 70 | 40 | +38 | Existing | See also Bay 4 tab, line B4-13 |
| S-08 | Bay 2 Sheet metal | CNC trim router CR-2 | 1 | 1 | 13.4 | scfm | 90 | 100 | 55 | +38 | Existing | See also Bay 4 tab, line B4-14 |
| S-09 | Bay 2 Sheet metal | Hole-finishing units, core drill | 2 | 1 | 22 | scfm | 90 | 40 | 20 | +38 | Existing | See also Bay 4 tab, line B4-15 |
| S-10 | Bay 2 Sheet metal | Blow-off guns | 10 | 4 | 12 | scfm | 80 | 15 | 8 | +38 | Existing |   |
| S-11 | Bay 2 Sheet metal | Vacuum venturis, hold-down | 6 | 4 | 130 | L/min (ANR) | 80 | 100 | 60 | +38 | Existing |   |
| C-01 | Bay 2 Bond shop | Autoclave AC-1 charge | 1 | 1 |   | see autoclave data | 95 |   |   | +38 | Existing | Plant air. 2 loads a day |
| C-02 | Bay 2 Bond shop | AC-1 instrument air and hold make-up | 1 | 1 | 10 | scfm | 95 | 100 | 70 | +38 | Existing |   |
| C-03 | Bay 2 Bond shop | Bond prep room, clean blow-off | 4 | 2 | 12 | scfm | 60 | 20 | 10 | -40 | Existing |   |
| C-04 | Bay 2 Bond shop | Oven 1 and 2 damper actuators | 2 | 2 | 1.5 | scfm | 80 | 30 | 30 | +38 | Existing |   |
| C-05 | Bay 2 Bond shop | Vacuum bag leak check venturis | 4 | 3 | 95 | L/min (ANR) | 80 | 100 | 45 | +38 | Existing |   |
| C-06 | Bay 2 Bond shop | Ply cutter table, pinch rollers | 1 | 1 | 5 | scfm | 90 | 70 | 40 | +38 | Existing |   |
| P-01 | Bay 3 Paint | PB-1 HVLP guns | 4 | 2 | 18 | scfm | 45 | 60 | 30 | -40 | Existing |   |
| P-02 | Bay 3 Paint | PB-1 painter supplied-air hoods | 4 | 4 | 15 | scfm | 60 | 100 | 55 | -40 | Existing | Through Grade D panel |
| P-03 | Bay 3 Paint | PB-2 HVLP guns | 2 | 1 | 18 | scfm | 45 | 60 | 30 | -40 | Existing |   |
| P-04 | Bay 3 Paint | PB-2 painter supplied-air hoods | 2 | 2 | 15 | scfm | 60 | 100 | 55 | -40 | Existing | Through Grade D panel |
| P-05 | Bay 3 Paint | PR-1 bond primer booth, gravity guns | 3 | 2 | 14 | scfm | 40 | 60 | 25 | -40 | Existing | Chromated primer, hoods mandatory |
| P-06 | Bay 3 Paint | PR-1 supplied-air hoods | 2 | 2 | 15 | scfm | 60 | 100 | 40 | -40 | Existing | Through Grade D panel |
| P-07 | Bay 3 Paint | Paint mix room agitators | 5 | 3 | 4 | scfm | 60 | 100 | 50 | +38 | Existing |   |
| P-08 | Bay 3 Paint | Booth make-up air damper actuators | 6 | 6 | 0.5 | scfm | 80 | 50 | 50 | +38 | Existing |   |
| P-09 | Bay 3 Paint | DA sanders, paint prep | 8 | 4 | 17 | scfm | 90 | 50 | 25 | +38 | Existing |   |
| B-01 | Bay 3 Blast | BB-1 blast room, pressure pot, one No. 5 nozzle (5/16 in) | 1 | 1 |   | not on nameplate | 60 |   | 40 | +38 | Existing | Pot rated 125 psig. 60 psig at the nozzle. Operator's air not in this line |
| B-02 | Bay 3 Blast | BB-1 dust collector pulse jets | 1 | 1 | 6 | scfm | 90 | 100 | 40 | +38 | Existing | Own timer, runs all day with the Bay 3 exhaust fan |
| B-03 | Bay 3 Blast | Small glove-box cabinet, suction gun | 1 | 1 | 28 | scfm | 70 | 40 | 15 | +38 | Existing |   |
| G-01 | General | Shipping stapler and strapping tools | 4 | 2 | 5 | scfm | 90 | 20 | 10 | +38 | Existing |   |
| G-02 | General | Dock levelers and door operators | 3 | 1 | 6 | scfm | 90 | 10 | 5 | +38 | Existing |   |
| G-03 | General | Wastewater AOD pumps, 1 in | 2 | 1 | 24 | scfm | 80 | 60 | 30 | +38 | Existing |   |
| G-04 | General | Maintenance shop drops | 6 | 2 | 20 | scfm | 90 | 15 | 5 | +38 | Existing |   |
| G-05 | General | HVAC pneumatic controls, original building | 1 | 1 | 3 | scfm | 20 | 100 | 100 | +38 | Existing | Abandon 2027 |
| G-06 | General | Inspection bench gauging | 4 | 2 | 2.5 | scfm | 60 | 50 | 30 | +38 | Existing |   |

**Sheet: Bay 4**

| CAS-2601 Air user list, Bay 4 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rev 3, 12/19/2025, leakage line added 1/7/2026. Includes equipment moving over from Bay 2. |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Area | Description | Qty installed | Most in use at once | Flow each while running | Flow unit | Pressure at tool, psig | On-time in a busy 15 min, % | On-time, shift average, % | Dew point, °F | Status | Notes |
| B4-01 | Bay 4 Trim | DA sanders, 6 in | 5 | 2 | 17 | scfm | 90 | 70 | 35 | +38 | New |   |
| B4-02 | Bay 4 Assembly | Drill motors, pistol | 6 | 2 | 22 | scfm | 90 | 15 | 10 | +38 | New |   |
| B4-03 | Bay 4 Lay-up | Vacuum venturis, hold-down and bag check | 4 | 4 | 120 | L/min (ANR) | 80 | 100 | 60 | +38 | New | Maker's catalog figure, air consumption not vacuum flow |
| B4-04 | Bay 4 Trim | CNC trim router CR-3, spindle purge and clamps | 1 | 1 | 21 | Nm3/h | 90 | 100 | 55 | +38 | New | From the maker's German data sheet (0 °C, 1013 mbar) |
| B4-05 | Bay 4 Autoclave | AC-2 circulation fan shaft seal purge | 1 | 1 | 12 | scfm | 95 | 100 | 70 | +38 | New | On whenever the fan runs, pressurizing included |
| B4-06 | Bay 4 Paint | PB-3 HVLP guns, touch-up booth | 2 | 1 | 18 | scfm | 45 | 60 | 30 | -40 | New |   |
| B4-07 | Bay 4 Paint | PB-3 painter supplied-air hoods | 2 | 2 | 15 | scfm | 60 | 100 | 50 | -40 | New | Through Grade D panel |
| B4-08 | Bay 4 General | Blow-off guns | 6 | 2 | 12 | scfm | 80 | 15 | 8 | +38 | New |   |
| B4-09 | Bay 4 Assembly | Duct leak-check station LT-1 | 1 | 1 | 6 | scfm | 130 | 50 | 10 | +38 | New | Test calls for 130 psig at the part. 10 to 15 minutes a job, about 3 jobs a week |
| B4-10 | Bay 4 Autoclave | AC-2 door seal and lock ring actuators | 1 | 1 | 2 | scfm | 90 | 10 | 5 | +38 | New |   |
| B4-11 | Bay 4 Lay-up | Film adhesive table, clean blow-off | 1 | 1 | 5 | scfm | 60 | 30 | 15 | -40 | New |   |
| B4-12 | Bay 4 | Allowance for leakage on new Bay 4 piping and drops | 1 | 1 | 8 | scfm | 105 | 100 | 100 | +38 | New | Per K. Hanson |
| B4-13 | Bay 4 Trim | DA sanders, 6 in, composite trim benches | 3 | 2 | 17 | scfm | 90 | 70 | 40 | +38 | Relocate | Was S-07. Benches move over with the crew |
| B4-14 | Bay 4 Trim | CNC trim router CR-2 | 1 | 1 | 13.4 | scfm | 90 | 100 | 55 | +38 | Relocate | Was S-08. Move week of 3/23 |
| B4-15 | Bay 4 Trim | Hole-finishing units, core drill | 2 | 1 | 22 | scfm | 90 | 40 | 20 | +38 | Relocate | Was S-09 |
| B4-16 | Bay 4 Autoclave | Autoclave AC-2 charge | 1 | 1 |   | see autoclave data | 95 |   |   | +38 | New | Plant air. 1 to 2 loads a day |
| B4-17 | Bay 4 Blast | BB-2 blast room, pressure pot, one No. 6 nozzle (3/8 in) | 1 | 1 |   | not on nameplate | 60 |   | 40 | +38 | New | 60 psig at the nozzle. Operator's air not in this line |
| B4-18 | Bay 4 Blast | BB-2 dust collector pulse jets | 1 | 1 | 6 | scfm | 90 | 100 | 40 | +38 | New |   |

## 03\_FT-1\_header\_trend\_2025-12-08\_to\_12-14.csv

[Open the file](inputs/03_FT-1_header_trend_2025-12-08_to_12-14.csv) · CSV table, 410 KB

| Normandie Aerostructures Repair - BAS trend export |   |   |   |   |   |
|---|---|---|---|---|---|
| Points: CR-PT-1 CR-FT-1 CR-CT-C1 CR-CT-C2 CR-DP-1 / interval 1 min / snapshot |   |   |   |   |   |
| timestamp | PT1\_psig | FT1\_scfm | C1\_amps | C2\_amps | RD1\_dewpt\_F |
| 12/08/2025 00:00 | 117.1 | 137 | 116.2 | 0.0 | 41.6 |
| 12/08/2025 00:01 | 106.6 | 139 | 46.4 | 0.0 | 40.6 |
| 12/08/2025 00:02 | 113.6 | 138 | 47.0 | 0.0 | 40.8 |
| 12/08/2025 00:03 | 109.9 | 140 | 117.3 | 0.0 | 41.3 |
| 12/08/2025 00:04 | 109.3 | 141 | 48.0 | 0.0 | 41.3 |
| 12/08/2025 00:05 | 116.1 | 138 | 47.2 | 0.0 | 41.4 |
| 12/08/2025 00:06 | 106.1 | 135 | 46.3 | 0.0 | 41.7 |
| 12/08/2025 00:07 | 112.5 | 140 | 47.5 | 0.0 | 41.2 |
| 12/08/2025 00:08 | 112.2 | 140 | 118.8 | 0.0 | 40.4 |
| 12/08/2025 00:09 | 109.0 | 137 | 47.3 | 0.0 | 41.5 |
| 12/08/2025 00:10 | 115.7 | 141 | 48.0 | 0.0 | 41.3 |
| 12/08/2025 00:11 | 105.3 | 139 | 47.0 | 0.0 | 41.4 |
| 12/08/2025 00:12 | 112.1 | 138 | 47.4 | 0.0 | 41.2 |
| 12/08/2025 00:13 | 111.6 | 137 | 116.1 | 0.0 | 40.9 |
| 12/08/2025 00:14 | 108.5 | 141 | 46.4 | 0.0 | 41.6 |
| 12/08/2025 00:15 | 115.4 | 139 | 46.0 | 0.0 | 41.5 |
| 12/08/2025 00:16 | 107.3 | 137 | 117.3 | 0.0 | 40.9 |
| 12/08/2025 00:17 | 111.7 | 138 | 47.8 | 0.0 | 40.7 |
| 12/08/2025 00:18 | 113.4 | 139 | 116.7 | 0.0 | 40.5 |
| 12/08/2025 00:19 | 108.3 | 139 | 47.4 | 0.0 | 40.9 |
| 12/08/2025 00:20 | 114.6 | 140 | 47.8 | 0.0 | 40.7 |
| 12/08/2025 00:21 | 106.5 | 138 | 117.8 | 0.0 | 40.7 |
| 12/08/2025 00:22 | 110.8 | 138 | 47.3 | 0.0 | 41.0 |
| 12/08/2025 00:23 | 115.2 | 139 | 117.8 | 0.0 | 41.0 |
| 12/08/2025 00:24 | 107.5 | 137 | 47.3 | 0.0 | 41.3 |
| 12/08/2025 00:25 | 114.1 | 140 | 47.6 | 0.0 | 41.4 |
| 12/08/2025 00:26 | 108.8 | 138 | 119.2 | 0.0 | 40.4 |
| 12/08/2025 00:27 | 110.4 | 139 | 47.8 | 0.0 | 40.8 |
| 12/08/2025 00:28 | 114.6 | 138 | 117.1 | 0.0 | 40.6 |
| 12/08/2025 00:29 | 107.1 | 136 | 46.4 | 0.0 | 41.0 |
| 12/08/2025 00:30 | 114.0 | 138 | 46.8 | 0.0 | 40.5 |
| 12/08/2025 00:31 | 108.7 | 136 | 118.1 | 0.0 | 41.0 |
| 12/08/2025 00:32 | 110.4 | 138 | 47.0 | 0.0 | 41.3 |
| 12/08/2025 00:33 | 114.3 | 139 | 118.5 | 0.0 | 40.3 |
| 12/08/2025 00:34 | 106.7 | 137 | 46.9 | 0.0 | 41.4 |
| 12/08/2025 00:35 | 113.4 | 140 | 47.6 | 0.0 | 40.7 |
| 12/08/2025 00:36 | 110.6 | 139 | 117.2 | 0.0 | 41.9 |
| 12/08/2025 00:37 | 110.0 | 135 | 46.5 | 0.0 | 41.1 |
| 12/08/2025 00:38 | 116.6 | 139 | 116.1 | 0.0 | 41.0 |
| 12/08/2025 00:39 | 106.6 | 139 | 47.6 | 0.0 | 40.2 |
| 12/08/2025 00:40 | 113.1 | 139 | 47.8 | 0.0 | 41.1 |
| 12/08/2025 00:41 | 110.3 | 139 | 117.1 | 0.0 | 41.0 |
| 12/08/2025 00:42 | 109.6 | 137 | 48.1 | 0.0 | 40.1 |
| 12/08/2025 00:43 | 116.4 | 138 | 118.0 | 0.0 | 41.2 |
| 12/08/2025 00:44 | 106.1 | 138 | 47.8 | 0.0 | 41.0 |
| 12/08/2025 00:45 | 112.7 | 139 | 47.2 | 0.0 | 40.4 |
| 12/08/2025 00:46 | 112.2 | 138 | 116.7 | 0.0 | 40.5 |
| 12/08/2025 00:47 | 109.2 | 138 | 46.5 | 0.0 | 42.0 |
| 12/08/2025 00:48 | 115.8 | 141 | 47.5 | 0.0 | 42.0 |
| 12/08/2025 00:49 | 105.4 | 137 | 47.0 | 0.0 | 41.0 |
| 12/08/2025 00:50 | 111.9 | 136 | 46.4 | 0.0 | 40.8 |
| 12/08/2025 00:51 | 111.7 | 138 | 117.4 | 0.0 | 40.8 |
| 12/08/2025 00:52 | 109.0 | 137 | 47.3 | 0.0 | 41.5 |
| 12/08/2025 00:53 | 115.8 | 139 | 47.3 | 0.0 | 40.7 |
| 12/08/2025 00:54 | 105.4 | 138 | 48.5 | 0.0 | 41.6 |
| 12/08/2025 00:55 | 112.4 | 136 | 46.8 | 0.0 | 41.2 |
| 12/08/2025 00:56 | 111.4 | 137 | 116.8 | 0.0 | 41.4 |

… (10,023 more rows in the original file)

## 04\_Autoclave\_Data\_and\_BSP-114.pdf

[Open the file](inputs/04_Autoclave_Data_and_BSP-114.pdf) · PDF, 45 KB

```
--- page 1 of 2 ---
Normandie Aerostructures Repair, Inc.   Autoclave data and BSP-114 extract
Page 1
Autoclave Data and Cure Process Sheet
Compiled by A. Wood, Bond Shop, 12/16/2025. Vessel data from the ASME data reports and the Wichita seller's
file.
1 Vessel data
AC-1 (existing, Bay 2)
AC-2 (arriving March, Bay 4)
Year built, National Bd. no.
2001, 3318
1998, 2874
Shell inside diameter
66 in
110 in
Shell length, tangent to tangent
14 ft 0 in
24 ft 6 in
Heads, both ends
2:1 ellipsoidal
2:1 ellipsoidal
Working envelope
4 ft dia x 11 ft
8 ft dia x 20 ft
Volume taken up by ducting, insulation,
heater, fan and floor
22 ft³
95 ft³
MAWP
125 psig at 400 °F
150 psig at 450 °F
Pressurizing medium
Plant air, +38 °F dew point is fine
Plant air, +38 °F dew point is fine
Pressurizing rate control
0.5 to 6 psi/min, PLC ramp
0.5 to 8 psi/min, PLC ramp, new controls
2026
Start permissive input from other equipment
Yes, spare contact
Yes, spare contact
Leakage at 85 psig hold
In the Bay 2 list
Under 2 scfm after new door seal
Working envelope 8 ft dia x 20 ft (tooling and parts)
Shell, tangent to tangent 24 ft 6 in
Shell ID
110 in
Door, 2:1 ellipsoidal
Rear head, 2:1 ellipsoidal
Fan,
heater
AC-2 elevation, not to scale
Tooling and parts displace anywhere from 15 ft³ to 110 ft³ in AC-2 depending on the job. Repair jobs often run a single light tool.

--- page 2 of 2 ---
Normandie Aerostructures Repair, Inc.   Autoclave data and BSP-114 extract
Page 2
2 Process sheet BSP-114 Rev F, 250 °F cure (extract)
Two recipes. Same thermal cycle, different pressure. Applies to AC-1 and AC-2.
Step
Requirement
CP-45 honeycomb bond
CP-85 laminate
1
Load temperature at start
70 °F (lay-up rooms held at 70 °F)
70 °F
2
Vacuum under bag before pressurizing
22 in Hg minimum, 5 minute leak
check
22 in Hg minimum, 5 minute leak
check
3
Cure pressure
45 +5/-0 psig
85 +5/-0 psig
4
Pressurizing rate, constant
1.5 to 5 psi/min
1.5 to 5 psi/min
5
Vent bag to atmosphere
At 15 psig
At 15 psig
6
Start heat-up
When vessel reaches 15 psig, not
before
When vessel reaches 15 psig, not
before
7
Heat-up rate, leading thermocouple
3 °F/min set point. 1 to 3.5 °F/min
allowed
3 °F/min set point. 1 to 3.5 °F/min
allowed
8
Full pressure on
Before leading thermocouple reaches
180 °F
Before leading thermocouple reaches
180 °F
9
Dwell
250 ±10 °F, 120 min from lagging
thermocouple
250 ±10 °F, 120 min from lagging
thermocouple
10
Cool-down
5 °F/min maximum, hold pressure to
140 °F
5 °F/min maximum, hold pressure to
140 °F
11
Vent and open
10 to 15 min
10 to 15 min
Notes
a. Pressurizing and heat-up overlap. Vessel pressure is held by the PLC during heat-up, and air is vented as the
gas warms.
b. A load that misses step 8 is rejected. The resin has started to gel and the bond line will not consolidate. It cannot
be re-cured.
c. Steps 3 to 10 are customer-approved limits. Anything inside them is the shop's choice. Anything outside needs
customer engineering, allow 90 days.
d. AC-1 has always been run at 5 psi/min.
e. Typical AC-1 load, pressurize start to door open: about 4 h 10 min for CP-85, 3 h 30 min for CP-45. Allow 45 min
to unload and clean.
```

## 05\_Autoclave\_Run\_Log\_and\_Plan.xlsx

[Open the file](inputs/05_Autoclave_Run_Log_and_Plan.xlsx) · Excel workbook, 8 KB

**Sheet: Run log Dec 8-14**

| Autoclave run log |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| AC-1 chart recorder times, week of 12/8/2025. BAS and recorder clocks agree within a minute. |   |   |   |   |   |   |   |   |
| Load | Vessel | Recipe | Day | Date | Pressurize start | At full pressure | Door open | Parts |
| 12-0841 | AC-1 | CP-85 | Mon | 12/08/2025 | 06:22 | 06:39 | 10:39 | TR inner wall skins (2) |
| 12-0842 | AC-1 | CP-45 | Mon | 12/08/2025 | 13:41 | 13:50 | 17:09 | Blocker door panels (6) |
| 12-0843 | AC-1 | CP-45 | Tue | 12/09/2025 | 06:17 | 06:26 | 09:46 | Fan cowl core repair |
| 12-0844 | AC-1 | CP-85 | Tue | 12/09/2025 | 12:58 | 13:15 | 17:11 | Pylon fairing laminates (3) |
| 12-0845 | AC-1 | CP-85 | Wed | 12/10/2025 | 06:31 | 06:48 | 10:45 | TR inner wall skins (2) |
| 12-0846 | AC-1 | CP-45 | Wed | 12/10/2025 | 14:06 | 14:15 | 17:38 | Acoustic panel bond, inlet |
| 12-0847 | AC-1 | CP-45 | Thu | 12/11/2025 | 06:20 | 06:29 | 09:53 | Blocker door panels (6) |
| 12-0848 | AC-1 | CP-85 | Thu | 12/11/2025 | 13:12 | 13:29 | 17:29 | Strake laminates (8) |
| 12-0849 | AC-1 | CP-85 | Fri | 12/12/2025 | 06:19 | 06:36 | 10:30 | TR translating sleeve patch |
| 12-0850 | AC-1 | CP-45 | Fri | 12/12/2025 | 13:27 | 13:36 | 16:56 | Fan cowl core repair |
| 12-0851 | AC-1 | CP-45 | Sat | 12/13/2025 | 07:04 | 07:13 | 10:34 | Acoustic panel bond, inlet |

**Sheet: Plan wk 4-20-2026**

| Autoclave plan, first full week with AC-2 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| A. Cox, 12/22/2025. Slot is pressurize start to vessel unloaded and ready for the next load. |   |   |   |   |   |   |
| Day | Vessel | Load no. | Recipe | Pressurize start | Slot ends | Type |
| Mon 4/20 | AC-1 | 1 | CP-85 | 06:15 | 12:30 | Laminate, 85 psig |
| Mon 4/20 | AC-1 | 2 | CP-45 | 13:00 | 19:15 | Honeycomb bond, 45 psig |
| Mon 4/20 | AC-2 | 1 | CP-85 | 06:15 | 12:30 | Laminate, 85 psig |
| Mon 4/20 | AC-2 | 2 | CP-85 | 13:00 | 19:15 | Laminate, 85 psig |
| Tue 4/21 | AC-1 | 1 | CP-45 | 06:15 | 12:30 | Honeycomb bond, 45 psig |
| Tue 4/21 | AC-1 | 2 | CP-85 | 13:00 | 19:15 | Laminate, 85 psig |
| Tue 4/21 | AC-2 | 1 | CP-85 | 06:15 | 12:30 | Laminate, 85 psig |
| Tue 4/21 | AC-2 | 2 | CP-45 | 13:00 | 19:15 | Honeycomb bond, 45 psig |
| Wed 4/22 | AC-1 | 1 | CP-85 | 06:15 | 12:30 | Laminate, 85 psig |
| Wed 4/22 | AC-1 | 2 | CP-45 | 13:00 | 19:15 | Honeycomb bond, 45 psig |
| Wed 4/22 | AC-2 | 1 | CP-85 | 06:15 | 12:30 | Laminate, 85 psig |
| Thu 4/23 | AC-1 | 1 | CP-45 | 06:15 | 12:30 | Honeycomb bond, 45 psig |
| Thu 4/23 | AC-1 | 2 | CP-85 | 13:00 | 19:15 | Laminate, 85 psig |
| Thu 4/23 | AC-2 | 1 | CP-85 | 06:15 | 12:30 | Laminate, 85 psig |
| Thu 4/23 | AC-2 | 2 | CP-85 | 13:00 | 19:15 | Laminate, 85 psig |
| Fri 4/24 | AC-1 | 1 | CP-85 | 06:15 | 12:30 | Laminate, 85 psig |
| Fri 4/24 | AC-1 | 2 | CP-45 | 13:00 | 19:15 | Honeycomb bond, 45 psig |
| Fri 4/24 | AC-2 | 1 | CP-45 | 06:15 | 12:30 | Honeycomb bond, 45 psig |
| Fri 4/24 | AC-2 | 2 | CP-85 | 13:00 | 19:15 | Laminate, 85 psig |
| Sat 4/25 | AC-1 | 1 | CP-45 | 07:00 | 13:15 | Honeycomb bond, 45 psig |

## 06\_Dominguez\_Budget\_Proposal\_DAE-25-1188.pdf

[Open the file](inputs/06_Dominguez_Budget_Proposal_DAE-25-1188.pdf) · PDF, 42 KB

```
DAE-25-1188   Budget proposal, not a firm offer
Page 1
Dominguez Air Equipment Co.
Sales, rental and service. 21700 block S. Alameda St., Carson, CA
December 22, 2025
Kathryn Hanson, P.E.
Normandie Aerostructures Repair, Inc.
Los Angeles, CA
Budget proposal DAE-25-1188: compressed air system for Bay 4 expansion
Kathryn,
Thank you for walking me through the compressor room on the 11th. Based on the user list you sent and on what
we have seen in similar shops, we put your design flow at 1,350 cfm with both autoclaves and the new blast room
on. We recommend the following package.
Item
Qty
Model
Rated
Remarks
Base compressor
2
RS-150, 100 psig class
755 acfm each
150 hp, fixed speed
Trim compressor
1
RV-150, 100 psig class
735 acfm
150 hp, VSD. Runs with one RS-150, the
other is standby
Pre-filter
1
FP-1600
1,600 scfm
Dryer
1
HL-1600 heatless
1,600 scfm
-40 °F for the whole plant. One dryer, one
dew point, no mix-ups
After-filter
1
FC-1600
1,600 scfm
Wet receiver
1
660 gal
150 psig MAWP
Dry receiver
1
1,550 gal
150 psig MAWP
About 1 gal per cfm
Sequencer
1
SQ-4
Any two machines give you at least 1,490 cfm against 1,350, so you have 10% in hand with one machine down. All
three compressors are the same frame size and share most of the filters and spares, which your maintenance crew
will like. The RS-150 and RV-150 also draw well under the 480 amps Mr. Kelley mentioned.
Running the plant at 100 psig instead of 125 saves roughly half a percent of power for each psi. We suggest you
stay at the 100 psig class.
Budget price $418,600 delivered, freight included, tax, rigging and installation not included. Lead time 14 to 16
weeks for compressors, 8 weeks for dryer and tanks. Budget is good for 60 days. Other models in the Tarrant data
book are available at similar lead times and we can re-quote in two days.
Regards,
Frances Sandoval
Application Engineer
fsandoval@dominguezair.com
cc: Madison Howard, Purchasing, Normandie Aerostructures
```

## 07\_Tarrant\_TDB-40\_Engineering\_Data.pdf

[Open the file](inputs/07_Tarrant_TDB-40_Engineering_Data.pdf) · PDF, 48 KB

```
--- page 1 of 3 ---
Tarrant RS/RV Series Engineering Data   TDB-40   2025
Page 1
Tarrant RS and RV Series Engineering Data
Air-cooled lubricated rotary screw compressors, dryers, filters and receivers. Data book TDB-40, 2025 edition.
Supplied by Dominguez Air Equipment Co.
1 RS series, fixed speed, load/unload
Capacity in acfm at each full-load operating pressure. A machine is built for one pressure class (gearing and motor). State the class
when ordering.
Model
Motor
hp
100 psig
110 psig
125 psig
150 psig
Package input,
kW at 125 psig
Package
amps, 460
V
Cooling air,
cfm
RS-100
100
478
452
424
378
90.5
126
9,800
RS-125
125
612
579
541
484
113.0
156
11,900
RS-150
150
755
714
665
596
134.5
183
13,800
RS-200
200
1,002
946
882
790
179.0
244
17,900
2 RV series, variable speed
Capacity in acfm. RV machines stop and restart automatically below minimum speed.
Model
Motor
hp
100 psig,
max
speed
110 psig,
max
speed
125 psig,
max
speed
125 psig,
min
speed
Package input,
kW at 125 psig,
max speed
Package
amps, 460
V
Cooling air,
cfm
RV-100
100
470
444
411
98
90.8
129
9,900
RV-125
125
598
564
523
122
114.8
158
12,100
RV-150
150
735
692
645
148
138.4
188
14,000
RV-200
200
974
919
858
192
181.5
240
18,200
Notes to sections 1 and 2
1. Capacity and input measured to ISO 1217 at the package discharge. Inlet 14.5 psia, 68 °F, 0% RH. Capacity is the volume at inlet
conditions, and holds within 1% for inlet air from 40 °F to 115 °F.
2. Maximum full flow pressure equals the class pressure. Fixed-speed machines unload at the class pressure. Allow a 5 psi
load/unload band below it in a sequenced system.
3. Compressed air leaves the aftercooler 15 °F above the cooling air entering the package. Moisture separator and drain included.
4. Maximum ambient 115 °F.
5. Heat: with the cooling air exhaust ducted outdoors, about 4% of package input stays in the room. Without ducting, treat all of the
package input as heat to the room. Exhaust duct static 0.25 in wc maximum, or add a booster fan.
6. Start from standstill to full delivery at class pressure: 20 seconds, RS and RV.
7. Sequencer SQ-4: one pressure set point, up to four machines, mixed RS and RV. It calls the standby 10 seconds after a running
machine trips. Dry contact outputs available for load inhibit.

--- page 2 of 3 ---
Tarrant RS/RV Series Engineering Data   TDB-40   2025
Page 2
3 RD series refrigerated dryers, +38 °F pressure dew point
Rated in scfm at 100 °F inlet, 100 psig inlet, 100 °F ambient. Multiply rated flow by every factor that applies.
Model
Rated flow,
scfm
Input, kW
Amps, 460 V
Heat to room,
Btu/h
Condenser air,
cfm
Pressure drop
at rated flow,
psi
RD-800
800
7.1
10
46,000
2,100
3.5
RD-1000
1,000
8.0
11
55,000
2,600
3.5
RD-1250
1,250
9.1
13
68,000
3,200
3.5
RD-1600
1,600
10.6
15
87,000
4,100
3.5
RD-2000
2,000
12.4
17
108,000
5,000
3.5
RD-2500
2,500
15.2
21
134,000
6,200
3.5
Inlet temperature
90 °F
100 °F
110 °F
120 °F
130 °F
Factor
1.20
1.00
0.82
0.68
0.56
Inlet pressure
80 psig
100 psig
110 psig
125 psig
150 psig
Factor
0.94
1.00
1.03
1.07
1.12
Ambient
80 °F
90 °F
100 °F
105 °F
110 °F
Factor
1.12
1.06
1.00
0.95
0.90
Outlet air is reheated to about 20 °F below inlet temperature.
4 HL series heatless desiccant dryers, -40 °F pressure dew point
Rated in scfm of inlet flow at 100 °F inlet, 100 psig. Purge averages 15% of rated capacity and is set by an orifice. It does not fall with
load. Purge is taken from the dryer outlet, so the flow delivered is inlet flow less purge. Pre-filter required. Install after a refrigerated
dryer where inlet air is above 100 °F.
Model
HL-100 / HL-150 / HL-200 / HL-250 / HL-350 /
HL-500
HL-650 / HL-800 / HL-1000 / HL-1300 / HL-1600
/ HL-2000
Rated inlet flow, scfm
100 / 150 / 200 / 250 / 350 / 500
650 / 800 / 1,000 / 1,300 / 1,600 / 2,000
Amps, 460 V
1
2
Inlet temperature
90 °F
100 °F
110 °F
120 °F
Factor
1.00
1.00
0.85
0.70
Inlet pressure
80 psig
100 psig
110 psig
125 psig
Factor
0.83
1.00
1.09
1.22
5 BP series blower purge desiccant dryers, -40 °F
Same rating basis and factors. No compressed air used for regeneration. Heater and blower run at 460 V.
Model
BP-500
BP-800
BP-1200
BP-1600
BP-2000
Rated inlet flow, scfm
500
800
1,200
1,600
2,000
Amps, heater and blower
19
29
43
56
70
Heat to room, Btu/h
17,000
27,000
40,000
53,000
66,000

--- page 3 of 3 ---
Tarrant RS/RV Series Engineering Data   TDB-40   2025
Page 3
6 FP and FC series filters
Rated in scfm at 100 psig. FP is the 1 micron particulate and bulk liquid pre-filter. FC is the 0.01 micron coalescing after-filter, 0.01
ppm oil carryover.
Size
800
1000
1250
1600
2000
2500
FP clean drop at rated flow, psi
1.0
1.0
1.0
1.0
1.0
1.0
FC clean drop at rated flow, psi (oil wetted)
2.0
2.0
2.0
2.0
2.0
2.0
Change element at, psi
5.0
5.0
5.0
5.0
5.0
5.0
Operating pressure
80 psig
100 psig
115 psig
125 psig
Factor
0.83
1.00
1.13
1.22
7 Receivers, ASME Section VIII, vertical, 150 psig MAWP
Volume, gal
400
660
1,060
1,550
2,200
3,000
3,800
5,000
Diameter, in
36
42
48
54
60
66
72
84
Overall height, ft-in
7-9
8-6
12-0
13-9
15-10
17-11
19-1
18-6
Receivers may stand outdoors. Relief valve and gauge supplied.
8 Accessories
SB-30 air-driven pressure booster. 2:1 ratio, 30 gal tank, up to 200 psig outlet, for single high-pressure users. Delivers 10 scfm at
150 psig from a 100 psig supply, taking about 22 scfm of plant air while it runs.
MB-15 electric booster. 1.5 hp, 480 V, mounts at the point of use. 10 scfm, 90 psig inlet, 150 psig outlet.
```

## 08\_Kelley\_electrical\_limit.eml

[Open the file](inputs/08_Kelley_electrical_limit.eml) · email, 1 KB

```
From: Sanjay Kelley <skelley@normandie-aero.com>
To: Kathryn Hanson <khanson@normandie-aero.com>
Cc: Bryan Patterson <bpatterson@normandie-aero.com>
Date: Tue, 06 Jan 2026 10:41:07 -0800
Subject: RE: CAS-2601 what can the compressor room have

Kathryn,

Compressor room feed is SWBD-2, breaker 14. 600 A frame, 600 A trip, 480 V, not a 100% rated breaker. So 480 A running, continuous, and that has to cover everything in the room: compressors, dryers, fans, controls. Use the package amps off the data sheets at 460 V.

A standby compressor doesn't count against the 480 as long as it can't run with the other two. I'd want a hardwired interlock on the starters plus the sequencer, not just the sequencer. Tell me if you need it.

I asked LADWP about more service. They're quoting 16 to 20 months for a new transformer on this block, and SWBD-2 has no more room anyway. So treat 480 as fixed for this job.

Existing for reference: C-1 is 117 A loaded, C-2 is 88 A.

Sanjay Kelley
Electrical
```

## 09\_Patterson\_existing\_system\_notes.eml

[Open the file](inputs/09_Patterson_existing_system_notes.eml) · email, 2 KB

```
From: Bryan Patterson <bpatterson@normandie-aero.com>
To: Kathryn Hanson <khanson@normandie-aero.com>
Date: Mon, 15 Dec 2025 15:22:40 -0800
Subject: Air trend export and what was going on that week

Kathryn

Export for the week of the 8th is on the drive. Normal production week, full crews, no holidays. Notes so nobody misreads it:

- FT-1 is the insertion meter on the header leaving the compressor room, after RD-1 and R-1. It's scaled to 14.7 psia and 60 F dry. Calibrated in September, it's good.
- DD-1, the little heatless dryer for paint and bond, tees off downstream of FT-1. Nameplate is 400 scfm at 100 psig. No demand control on it, the purge runs 24/7 whether anybody is painting or not. It feeds its own 2 inch copper line to Bay 3 and the bond shop, separate from the main loop.
- BB-1 was down all week. Pot valve failed on the 3rd and the part only got here this morning. Should be blasting again Wednesday.
- Thursday, a little after 10, we cracked the 1-1/2 drain at the end of the Bay 3 loop to blow it down for a valve swap. Fifteen, twenty minutes.
- BAS dropped out for a few minutes early Wednesday. You'll see Comm Fail.
- Nights and Sunday there's nobody here and it still sits around 140. I have a leak list but no hours to work it.

C-1 is a 2004 and C-2 a 2009. C-1 carried the place nearly all week. C-2 only helped out for the blowdown and when AC-1 was pumping up.

Bryan
```

## 10\_Russell\_blast\_rooms.eml

[Open the file](inputs/10_Russell_blast_rooms.eml) · email, 1 KB

```
From: Winona Russell <wrussell@normandie-aero.com>
To: Kathryn Hanson <khanson@normandie-aero.com>
Date: Thu, 18 Dec 2025 07:58:13 -0800
Subject: RE: how you run the blast rooms

Morning Kathryn,

Answers to your questions.

BB-1 is one operator, one pot, No. 5 nozzle. BB-2 will be the same setup with a No. 6. Both set for 60 psig at the nozzle, we needle-gauge it, because anything hotter warps the skins.

Yes, at the same time. That's the whole reason we bought BB-2, I have a crew for each room on both shifts and the reverser jobs need both. Please don't give me a system where one has to wait on the other.

A panel is 25 to 30 minutes with the trigger down, then they flip it or change parts. So no, I can't call it 50 percent for your purposes.

Nozzles are tungsten carbide. We gauge them Mondays and toss them once the bore is a sixteenth over.

Oven-dry media only. If the air is wet the pots clog, but the +38 air has been fine.

Winona
```

## 11\_Knight\_breathing\_air.eml

[Open the file](inputs/11_Knight_breathing_air.eml) · email, 1 KB

```
From: Angela Knight <aknight@normandie-aero.com>
To: Kathryn Hanson <khanson@normandie-aero.com>
Cc: Winona Russell <wrussell@normandie-aero.com>
Date: Fri, 09 Jan 2026 13:05:51 -0800
Subject: CAS-2601 breathing air

Kathryn,

Breathing air points for the new system:

1. Every supplied-air hood and blast helmet gets 15 scfm. That covers painters, the primer booth, and the operator in each blast room. Don't diversify it. If someone is in the hood the air is on.
2. It comes off the -40 dry air line and then through our own Grade D panels (filters, carbon, CO monitor). The panels are mine to buy, not part of your package.
3. It can't be shed. If the system ever has to drop load, hoods and helmets are the last thing to go.
4. Intake for the new compressors stays away from the dock. I know the current design pulls from the room, that's fine.

BB-1's operator has been on a rented bottle cart since the summer. The cart goes back when the new system starts up, so plan on plant air in both blast rooms.

Angela Knight
EHS
```

## 12\_M-201\_Compressed\_Air\_One-Line.pdf

[Open the file](inputs/12_M-201_Compressed_Air_One-Line.pdf) · PDF, 43 KB

```
COMPRESSOR ROOM (equipment under this project, capacities to follow)
AC-101
air cooled
AC-102
air cooled
AC-103
air cooled
WR-101
wet
PF-101
RD-101
main dryer
AF-101
DR-101
dry
PT set pt
DD-101
-40 °F dryer
DD-101: location and size to follow
from capacity calculation
M1  6 in
Bay 2 tee
existing loop
Bays 1 to 3 loop
existing 3 in, stays
M2  4 in
Bay 4
header
AC-2 drop
95 psig min
BB-2
Trim, assembly,
lay-up, general
M3  3 in
Bays 2 and 3, -40 °F users
paint, primer, bond prep, BB-1 air
Bay 4, -40 °F users
PB-3, film table, BB-2 air
D1  2 in copper, -40 °F dry air line. Existing to Bays 2/3, Phase 1 extends it to Bay 4
PIPE SCHEDULE, PHASE 1 (RELEASED)
Line
Service
Size / inside dia.
Straight run
Fittings, equivalent
Material
M1
Compressor room to Bay 2 tee
6 in Sch 40 / 6.065 in
210 ft
84 ft
Steel, welded
M2
Bay 2 tee to Bay 4 header
4 in Sch 40 / 4.026 in
365 ft
92 ft
Steel, welded
M3
Bay 4 header to AC-2 drop
3 in Sch 40 / 3.068 in
60 ft
38 ft
Steel, threaded
D1
-40 °F dry air, room to Bay 4
2 in type L / 1.985 in
540 ft
60 ft
Copper, brazed
NOTES
1. Solid blue is +38 °F dew point plant air. Dashed green is -40 °F dry air.
2. Equipment boxes show sequence only. No sizes are implied.
3. Existing FT-1 is relocated to M1 downstream of DR-101.
4. All drops off the top of the header. Isolation valve at every drop.
5. Not to scale. Lengths from site walk 11/20/2025.
NORMANDIE AEROSTRUCTURES REPAIR, INC.
Harbor Gateway, Los Angeles, CA
COMPRESSED AIR ONE-LINE, PROPOSED
Project CAS-2601, Phase 1 and 2
DWG M-201    REV 1    12/19/2025    DRAWN B.P.    CHECKED K.H.
```
