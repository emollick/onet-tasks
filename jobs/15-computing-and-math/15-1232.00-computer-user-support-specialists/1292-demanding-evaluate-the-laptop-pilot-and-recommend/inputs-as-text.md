# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Application\_and\_Peripheral\_Register.xlsx

[Open the file](inputs/Application_and_Peripheral_Register.xlsx) · Excel workbook, 8 KB

**Sheet: Register**

| Deep River Motor Lines, Inc. - Application and Peripheral Register |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Revision 14, 2026-01-28. Desktop Engineering. P-04 withdrawn 2024. |   |   |   |   |   |   |   |   |
| ID | Name | Type | Used by | Version | Package architecture | Component type | Vendor-stated OS support | Remarks |
| S-01 | FreightPath TMS client | Application | All departments | 9.4.2 | x64 | Desktop program | Windows 10/11 |   |
| S-02 | FreightPath Dispatch Console | Application | Dispatch &amp; Linehaul | 9.4.2 | x64 | Desktop program | Windows 10/11 | Runs alongside S-01, S-05 and S-06 all shift |
| S-03 | RateDesk rating engine | Application | Billing &amp; Rating | 6.1 | x86 | Desktop program | Windows 10/11 |   |
| S-04 | Microsoft 365 Apps | Application | All departments | Monthly Enterprise | x64 / Arm64 | Desktop program | Windows 11 |   |
| S-05 | RouteView Linehaul Map | Application | Dispatch &amp; Linehaul | 3.12 | x64 | Desktop program | Windows 10/11 | Three-pane layout used at planning desks |
| S-06 | Softphone and presence client | Application | All departments | 14.2 | x64 / Arm64 | Desktop program | Windows 11 |   |
| S-07 | Microsoft Edge | Application | All departments | Stable channel | x64 / Arm64 | Desktop program | Windows 11 |   |
| S-08 | Secure remote access (VPN) client | Application | All departments | 5.1.6 | x64 / Arm64 | Service and network driver | Windows 11 | Arm64 package available since 5.1 |
| S-09 | Endpoint protection sensor | Application | All departments | 7.2x | x64 / Arm64 | Service and kernel-mode driver | Windows 11 |   |
| S-10 | Document imaging viewer (BOL / POD) | Application | Billing &amp; Rating; Safety &amp; Claims; Outside Sales | 11.0 | x86 | Desktop program | Windows 10/11 |   |
| S-11 | General ledger client | Application | Administration | 2023 R2 | x64 | Desktop program | Windows 10/11 |   |
| S-12 | Payroll and timekeeping portal | Application | All departments | - | Browser | Web application | Any current browser |   |
| S-13 | CRM | Application | Outside Sales | - | Browser | Web application | Any current browser |   |
| S-14 | Fleet maintenance system | Application | Fleet Maintenance | 8.3 | x64 | Desktop program | Windows 10/11 |   |
| S-15 | Electronic parts catalog | Application | Fleet Maintenance | - | Browser | Web application | Any current browser |   |
| S-16 | Engine diagnostic suite (multi-make) | Application | Fleet Maintenance | 2025.3 | x86 | Desktop program | Windows 10/11 | Communicates with the vehicle through P-07 |
| S-17 | ECM crash-data download utility | Application | Safety &amp; Claims (Safety Investigators) | 4.8 | x86 | Desktop program | Windows 10/11 | Communicates with the vehicle through P-07 |
| S-18 | Dash-camera review client | Application | Safety &amp; Claims | 5.5 | x64 | Desktop program | Windows 10/11 | Cards must be opened through S-19 |
| S-19 | VaultPass evidence-media encryption | Application | Safety &amp; Claims | 7.0.3 | x64 | Desktop program with file-system filter driver (kernel mode) | Windows 10/11 64-bit | Required by Legal on every Safety &amp; Claims laptop, for dash-camera cards and claim photographs |
| S-20 | Claims case manager | Application | Safety &amp; Claims | - | Browser | Web application | Any current browser |   |
| S-21 | Hours-of-service / ELD portal | Application | Dispatch &amp; Linehaul; Safety &amp; Claims | - | Browser | Web application | Any current browser |   |
| S-22 | PDF editor | Application | Billing &amp; Rating; Administration; Outside Sales | 2025 | x64 | Desktop program | Windows 10/11 |   |
| S-23 | Remote support agent | Application | All departments | 23.1 | x64 / Arm64 | Service | Windows 11 |   |
| S-24 | Label design program | Application | Dispatch &amp; Linehaul | 10.1 | x64 | Desktop program | Windows 10/11 | Terminal Operations Clerks only |
| S-25 | Fuel tax reporting workbook (IFTA) | Application | Administration | 2025 | Excel workbook | Macro workbook, no add-ins | Microsoft 365 |   |
| S-26 | Scale ticket archive | Application | Dispatch &amp; Linehaul | - | Browser | Web application | Any current browser |   |
| P-01 | USB headset | Peripheral | Dispatch &amp; Linehaul | - | In-box class driver | USB audio class | Windows 10/11 |   |
| P-02 | USB digital calipers / moisture meter | Peripheral | Safety &amp; Claims | - | In-box class driver | USB HID | Windows 10/11 |   |
| P-03 | PTT radio console interface, CommBridge CB-2 | Peripheral | Dispatch &amp; Linehaul | Driver 3.4 | x64 | Kernel-mode audio/GPIO driver | Windows 10/11 64-bit | Desk radio. Jessica Carlson: no dispatch desk may run without it |
| P-05 | Thermal label printer, 4 in. | Peripheral | Dispatch &amp; Linehaul | Driver 8.6 | x64 / Arm64 | Printer driver | Windows 10/11 |   |
| P-06 | Handheld 2D scanner | Peripheral | Fleet Maintenance | - | In-box class driver | USB HID keyboard | Windows 10/11 |   |
| P-07 | RP1210 vehicle datalink adapter, TruckLink USB | Peripheral | Fleet Maintenance; Safety &amp; Claims | Driver 6.2.1 | x86 and x64 | Kernel-mode USB driver plus RP1210 API library | Windows 10/11 (32- and 64-bit) | Used with S-16 and S-17. Last driver release 2025-06 |
| P-08 | Desktop check scanner | Peripheral | Administration | Driver 12.4 | x64 / Arm64 | WinUSB | Windows 10/11 |   |
| P-09 | ID badge card printer | Peripheral | Administration | Driver 4.1 | x64 | Printer driver | Windows 10/11 64-bit | Two HR desks |
| P-10 | Portable USB-C display | Peripheral | Outside Sales | - | None needed | DisplayPort Alternate Mode | - |   |
| P-11 | Line-matrix forms printer (multi-part freight bills) | Peripheral | Billing &amp; Rating | Driver 2.9 | x64 | Printer driver | Windows 10/11 64-bit | Directly attached by USB |
| P-12 | Network multifunction printers | Peripheral | All departments | - | In-box class driver | IPP class driver | Windows 11 |   |

## Bench\_Results.xlsx

[Open the file](inputs/Bench_Results.xlsx) · Excel workbook, 10 KB

**Sheet: Timed tasks**

| Pilot bench results - timed tasks |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Mains power, balanced profile, image 1.0 / 1.1, 8-12 December 2025. Five runs each. Seconds and percent: lower is better. Frames: higher is better. |   |   |   |   |   |   |   |   |
| Task | Unit | Model | Run 1 | Run 2 | Run 3 | Run 4 | Run 5 | Mean |
| Start to sign-in screen | s | Corvane L14 G5 | 13 | 13.4 | 13 | 13.3 | 13.3 | 13.2 |
| Start to sign-in screen | s | Tessaro Air 14 | 9.9 | 9.9 | 9.7 | 9.7 | 9.8 | 9.8 |
| Start to sign-in screen | s | Brightmoor 1440A | 14 | 14.2 | 14 | 13.9 | 13.4 | 13.9 |
| TMS client cold start | s | Corvane L14 G5 | 6.1 | 6.1 | 6.2 | 6.1 | 6 | 6.1 |
| TMS client cold start | s | Tessaro Air 14 | 7.4 | 7.4 | 7.4 | 7.3 | 7.5 | 7.4 |
| TMS client cold start | s | Brightmoor 1440A | 6.1 | 6.3 | 6.2 | 6.3 | 6.1 | 6.2 |
| RateDesk: rate 500 shipments | s | Corvane L14 G5 | 40.8 | 41.1 | 41.5 | 41.9 | 42.2 | 41.5 |
| RateDesk: rate 500 shipments | s | Tessaro Air 14 | 52.2 | 53.4 | 52.6 | 52.4 | 53.4 | 52.8 |
| RateDesk: rate 500 shipments | s | Brightmoor 1440A | 43.5 | 42.2 | 43.6 | 42.6 | 42.6 | 42.9 |
| Excel: recalculate IFTA fuel tax workbook | s | Corvane L14 G5 | 17.7 | 17.6 | 17.8 | 18 | 17.9 | 17.8 |
| Excel: recalculate IFTA fuel tax workbook | s | Tessaro Air 14 | 18.4 | 18.6 | 18.6 | 18.5 | 18.9 | 18.6 |
| Excel: recalculate IFTA fuel tax workbook | s | Brightmoor 1440A | 17.8 | 18.2 | 18 | 18.1 | 18.4 | 18.1 |
| Open and page through 40-page BOL packet | s | Corvane L14 G5 | 8.8 | 8.7 | 8.9 | 8.9 | 8.7 | 8.8 |
| Open and page through 40-page BOL packet | s | Tessaro Air 14 | 10 | 10.2 | 10.2 | 10 | 10.1 | 10.1 |
| Open and page through 40-page BOL packet | s | Brightmoor 1440A | 9.2 | 9.1 | 9.3 | 9.3 | 9.6 | 9.3 |
| RouteView map redraw while panning, two QHD monitors | frames/s | Corvane L14 G5 | 57 | 57 | 57.1 | 56.1 | 57.8 | 57 |
| RouteView map redraw while panning, two QHD monitors | frames/s | Tessaro Air 14 | 53.4 | 54.1 | 53.9 | 53.3 | 55.3 | 54 |
| RouteView map redraw while panning, two QHD monitors | frames/s | Brightmoor 1440A | 30.7 | 31.6 | 31.4 | 31.3 | 30 | 31 |
| PDF scroll, two QHD monitors | frames/s | Corvane L14 G5 | 58.7 | 58.8 | 59.5 | 59.1 | 58.9 | 59 |
| PDF scroll, two QHD monitors | frames/s | Tessaro Air 14 | 59.3 | 57.9 | 59.5 | 58.3 | 60 | 59 |
| PDF scroll, two QHD monitors | frames/s | Brightmoor 1440A | 37.7 | 38 | 38.7 | 37.9 | 37.7 | 38 |
| Video call with screen share and map open, dropped frames | percent | Corvane L14 G5 | 1.2 | 1.2 | 1.2 | 1.2 | 1.2 | 1.2 |
| Video call with screen share and map open, dropped frames | percent | Tessaro Air 14 | 1 | 1 | 1 | 1 | 1 | 1 |
| Video call with screen share and map open, dropped frames | percent | Brightmoor 1440A | 6.8 | 6.7 | 6.9 | 6.8 | 6.8 | 6.8 |

**Sheet: Units tested**

| Units on the bench |   |   |   |   |
|---|---|---|---|---|
| Model | Processor | Memory fitted | Battery fitted | Dock used |
| Corvane L14 G5 | Intel Core Ultra 5 235U | 16 GB LPDDR5x, soldered | 57 Wh | Corvane TB4 Dock 300 |
| Tessaro Air 14 | Snapdragon X Plus X1P-42-100 | 16 GB LPDDR5x, soldered | 54 Wh | Corvane TB4 Dock 300 |
| Brightmoor 1440A | AMD Ryzen 5 PRO 220 | 1 x 16 GB DDR5-5600 SODIMM, second slot empty | 47 Wh | Anselm U-Dock 10 |

**Sheet: Display check**

| Display check |   |   |   |
|---|---|---|---|
| Bench has two monitors. Single cable to dock. |   |   |   |
| Model | Dock | Monitors | Result |
| Corvane L14 G5 | Corvane TB4 Dock 300 | 2 x FHD 1920x1080 | Pass, both at 60 Hz |
| Corvane L14 G5 | Corvane TB4 Dock 300 | 2 x QHD 2560x1440 | Pass, both at 60 Hz |
| Tessaro Air 14 | Corvane TB4 Dock 300 | 2 x FHD 1920x1080 | Pass, both at 60 Hz |
| Tessaro Air 14 | Corvane TB4 Dock 300 | 2 x QHD 2560x1440 | Pass, both at 60 Hz |
| Brightmoor 1440A | Anselm U-Dock 10 | 2 x FHD 1920x1080 | Pass, both at 60 Hz |
| Brightmoor 1440A | Anselm U-Dock 10 | 2 x QHD 2560x1440 | Pass, both at 60 Hz |

**Sheet: Application check**

| Application check |   |   |   |
|---|---|---|---|
| Installs, opens, signs in, completes one routine task. Programs common to headquarters staff. No peripherals attached. |   |   |   |
| Program | Corvane L14 G5 | Tessaro Air 14 | Brightmoor 1440A |
| S-01 FreightPath TMS client | Pass | Pass | Pass |
| S-03 RateDesk rating engine | Pass | Pass | Pass |
| S-04 Microsoft 365 Apps | Pass | Pass | Pass |
| S-05 RouteView Linehaul Map | Pass | Pass | Pass |
| S-06 Softphone and presence client | Pass | Pass | Pass |
| S-07 Microsoft Edge | Pass | Pass | Pass |
| S-08 VPN client | Pass | Pass | Pass |
| S-09 Endpoint protection sensor | Pass | Pass | Pass |
| S-10 Document imaging viewer | Pass | Pass | Pass |
| S-11 General ledger client | Pass | Pass | Pass |
| S-12 Payroll and timekeeping portal | Pass | Pass | Pass |
| S-13 CRM | Pass | Pass | Pass |
| S-22 PDF editor | Pass | Pass | Pass |
| S-23 Remote support agent | Pass | Pass | Pass |

## Interim\_Pilot\_Summary\_2026-01-30.pdf

[Open the file](inputs/Interim_Pilot_Summary_2026-01-30.pdf) · PDF, 3 KB

```
Deep River Motor Lines, Inc. - Interim Pilot Summary
Page 1
Interim Pilot Summary
Endpoint Replacement 2026. Prepared by Nathan Palmer, Project Analyst, 30 January 2026, for the Equipment
Standards Committee. Data through 23 January 2026.
Standing at the interim point
Measure
Corvane L14 G5
Tessaro Air 14
Brightmoor 1440A
Average battery life per full charge, hours
11.9
20.7
11.6
Service desk tickets logged
31
16
53
User survey, overall (out of 5)
3.8
4.6
2.7
Programs passing the application check
14 of 14
14 of 14
14 of 14
Map redraw on two monitors, frames per
second
57
54
31
Base price
$1,298
$1,189
$1,049
Rank
2
1
3
Observations
The Tessaro Air 14 leads on battery life, tickets and user satisfaction, and costs less than the Corvane. Users who
have it do not want to give it back. Its maker states that it runs existing x86 and x64 Windows programs through
built-in emulation, and the application check found no failures.
The Corvane L14 G5 is a sound conventional laptop. Its docking problems in November were settled by a dock
firmware update.
The Brightmoor 1440A has the lowest price but by far the most tickets and the lowest satisfaction. Wireless is the
main complaint. Screen scrolling and map movement were noticeably slower than on the other two.
Interim recommendation
Adopt the Tessaro Air 14 as the single company standard for all 386 seats, subject to the final evaluation. Drop
the Brightmoor from further consideration.
Battery life is elapsed time on battery divided by the share of charge used, averaged across all sessions. Tickets are a count of all
tickets raised from pilot devices.
```

## Lease\_Return\_Notice\_CEF-2207-118.pdf

[Open the file](inputs/Lease_Return_Notice_CEF-2207-118.pdf) · PDF, 3 KB

```
CEF-2207-118-R
Page 1
Catawba Equipment Finance, Inc.
Asset Returns, 9100 Westinghouse Commons Drive, Charlotte, NC 28273
12 January 2026
Deep River Motor Lines, Inc.
Attention: Kayla Sullivan, Procurement
Lease CEF-2207-118: end of term and return of equipment
The term of this lease ends on 30 June 2026. Our records show 398 laptops placed on lease in July 2022, of
which 4 have already been returned and closed. The remaining 394 laptops, with power adapters, must be
received at the address above on or before 30 June 2026.
Equipment received after that date is charged a full additional quarter at $74.25 per unit. The company has told us
it does not intend to extend or buy out the lease, and we have released the residual value on that basis.
Please note:
Condition
Normal wear accepted. Battery wear is not charged.
Data
Drives are to be erased before shipment. An erase certificate for each serial number must be sent
with each consignment.
Docks and monitors
Not part of this lease. Do not ship.
Consignments
Partial consignments are accepted from 1 March 2026. Use reference CEF-2207-118-R on each
pallet.
Asset Returns Desk
returns@catawbaequipmentfinance.com
```

## Pilot\_Battery\_Sessions.csv

[Open the file](inputs/Pilot_Battery_Sessions.csv) · CSV table, 99 KB

| session\_id | device | start\_local | elapsed\_min | screen\_on\_min | start\_pct | end\_pct | avg\_panel\_pct | network | full\_charge\_wh | design\_wh |
|---|---|---|---|---|---|---|---|---|---|---|
| 70110 | PX1011 | 2025-11-10 07:13 | 395 | 382 | 96 | 25 | 79 | CELL | 56.8 | 57 |
| 70111 | PX3011 | 2025-11-10 07:14 | 294 | 282 | 100 | 44 | 72 | CELL | 46.6 | 47 |
| 70112 | PX3015 | 2025-11-10 07:41 | 321 | 306 | 94 | 28 | 82 | CELL | 47.3 | 47 |
| 70113 | PX3016 | 2025-11-10 08:22 | 350 | 327 | 99 | 34 | 78 | CELL | 47.4 | 47 |
| 70114 | PX1008 | 2025-11-10 08:30 | 296 | 283 | 100 | 47 | 86 | CELL | 56.4 | 57 |
| 70115 | PX3012 | 2025-11-10 08:37 | 249 | 242 | 100 | 48 | 81 | CELL | 47.6 | 47 |
| 70116 | PX1013 | 2025-11-10 08:46 | 262 | 250 | 99 | 50 | 85 | CELL | 57.3 | 57 |
| 70117 | PX1016 | 2025-11-10 09:06 | 414 | 392 | 94 | 14 | 86 | CELL | 57.8 | 57 |
| 70118 | PX1010 | 2025-11-10 09:13 | 377 | 362 | 94 | 27 | 82 | CELL | 58.0 | 57 |
| 70119 | PX3013 | 2025-11-10 09:23 | 163 | 139 | 97 | 79 | 31 | WIFI | 47.9 | 47 |
| 70120 | PX1005 | 2025-11-10 09:33 | 55 | 51 | 100 | 93 | 35 | WIFI | 56.3 | 57 |
| 70121 | PX1012 | 2025-11-10 10:14 | 293 | 197 | 99 | 72 | 47 | WIFI | 57.9 | 57 |
| 70122 | PX1006 | 2025-11-10 10:26 | 218 | 160 | 100 | 76 | 55 | WIFI | 56.5 | 57 |
| 70123 | PX3004 | 2025-11-10 10:26 | 104 | 84 | 100 | 87 | 45 | WIFI | 47.3 | 47 |
| 70124 | PX3014 | 2025-11-10 10:30 | 183 | 172 | 94 | 69 | 45 | WIFI | 46.4 | 47 |
| 70125 | PX3002 | 2025-11-10 10:44 | 248 | 182 | 96 | 66 | 48 | WIFI | 46.5 | 47 |
| 70126 | PX1014 | 2025-11-10 11:22 | 146 | 108 | 100 | 87 | 51 | WIFI | 57.2 | 57 |
| 70127 | PX1001 | 2025-11-10 11:25 | 119 | 89 | 100 | 87 | 42 | WIFI | 57.9 | 57 |
| 70128 | PX1002 | 2025-11-10 11:29 | 205 | 140 | 100 | 80 | 37 | WIFI | 57.4 | 57 |
| 70129 | PX3007 | 2025-11-10 12:01 | 203 | 138 | 99 | 78 | 52 | WIFI | 47.6 | 47 |
| 70130 | PX3006 | 2025-11-10 12:09 | 140 | 115 | 97 | 79 | 49 | WIFI | 47.3 | 47 |
| 70131 | PX3001 | 2025-11-10 14:19 | 75 | 57 | 98 | 90 | 34 | WIFI | 47.5 | 47 |
| 70132 | PX1010 | 2025-11-11 06:01 | 294 | 277 | 100 | 48 | 82 | CELL | 58.0 | 57 |
| 70133 | PX3013 | 2025-11-11 06:10 | 264 | 258 | 100 | 47 | 89 | CELL | 47.9 | 47 |
| 70134 | PX1016 | 2025-11-11 07:24 | 356 | 342 | 98 | 39 | 88 | CELL | 57.8 | 57 |
| 70135 | PX1015 | 2025-11-11 08:08 | 303 | 288 | 100 | 41 | 88 | CELL | 57.3 | 57 |
| 70136 | PX1013 | 2025-11-11 08:24 | 92 | 86 | 97 | 85 | 47 | WIFI | 57.3 | 57 |
| 70137 | PX3010 | 2025-11-11 08:30 | 181 | 125 | 96 | 77 | 52 | WIFI | 46.8 | 47 |
| 70138 | PX3014 | 2025-11-11 09:02 | 168 | 158 | 100 | 77 | 43 | WIFI | 46.4 | 47 |
| 70139 | PX1014 | 2025-11-11 09:04 | 136 | 127 | 97 | 79 | 47 | WIFI | 57.2 | 57 |
| 70140 | PX1005 | 2025-11-11 09:10 | 129 | 102 | 99 | 84 | 53 | WIFI | 56.3 | 57 |
| 70141 | PX3009 | 2025-11-11 09:13 | 162 | 145 | 100 | 80 | 35 | WIFI | 46.4 | 47 |
| 70142 | PX3007 | 2025-11-11 09:36 | 142 | 108 | 94 | 78 | 51 | WIFI | 47.6 | 47 |
| 70143 | PX1002 | 2025-11-11 09:40 | 138 | 108 | 100 | 84 | 55 | WIFI | 57.4 | 57 |
| 70144 | PX3004 | 2025-11-11 09:46 | 182 | 142 | 100 | 79 | 46 | WIFI | 47.3 | 47 |
| 70145 | PX1012 | 2025-11-11 09:53 | 290 | 277 | 96 | 45 | 72 | CELL | 57.9 | 57 |
| 70146 | PX3015 | 2025-11-11 10:23 | 85 | 65 | 97 | 87 | 53 | WIFI | 47.3 | 47 |
| 70147 | PX1004 | 2025-11-11 10:33 | 225 | 161 | 100 | 76 | 41 | WIFI | 57.9 | 57 |
| 70148 | PX1006 | 2025-11-11 10:46 | 192 | 168 | 99 | 76 | 40 | WIFI | 56.5 | 57 |
| 70149 | PX3006 | 2025-11-11 10:52 | 80 | 57 | 97 | 89 | 48 | WIFI | 47.3 | 47 |
| 70150 | PX1003 | 2025-11-11 11:26 | 98 | 89 | 96 | 82 | 55 | WIFI | 57.2 | 57 |
| 70151 | PX3001 | 2025-11-11 11:46 | 195 | 147 | 99 | 77 | 54 | WIFI | 47.5 | 47 |
| 70152 | PX1009 | 2025-11-11 13:21 | 174 | 116 | 100 | 82 | 50 | WIFI | 56.6 | 57 |
| 70153 | PX3012 | 2025-11-11 14:25 | 130 | 101 | 97 | 85 | 31 | WIFI | 47.6 | 47 |
| 70154 | PX1011 | 2025-11-11 14:32 | 140 | 100 | 97 | 82 | 49 | WIFI | 56.8 | 57 |
| 70155 | PX3011 | 2025-11-11 14:43 | 264 | 185 | 99 | 68 | 48 | WIFI | 46.6 | 47 |
| 70156 | PX1010 | 2025-11-12 06:16 | 290 | 276 | 100 | 43 | 90 | CELL | 58.0 | 57 |
| 70157 | PX1016 | 2025-11-12 06:52 | 308 | 300 | 96 | 35 | 92 | CELL | 57.8 | 57 |
| 70158 | PX3013 | 2025-11-12 07:41 | 373 | 355 | 98 | 27 | 74 | CELL | 47.9 | 47 |
| 70159 | PX3002 | 2025-11-12 08:06 | 192 | 168 | 100 | 74 | 44 | WIFI | 46.5 | 47 |
| 70160 | PX3010 | 2025-11-12 08:12 | 107 | 86 | 97 | 85 | 44 | WIFI | 46.8 | 47 |
| 70161 | PX1012 | 2025-11-12 08:22 | 117 | 109 | 94 | 80 | 37 | WIFI | 57.9 | 57 |
| 70162 | PX1013 | 2025-11-12 08:36 | 342 | 327 | 96 | 41 | 75 | CELL | 57.3 | 57 |
| 70163 | PX1014 | 2025-11-12 09:17 | 250 | 240 | 100 | 51 | 90 | CELL | 57.2 | 57 |
| 70164 | PX3008 | 2025-11-12 09:33 | 141 | 123 | 97 | 79 | 36 | WIFI | 47.5 | 47 |
| 70165 | PX1006 | 2025-11-12 10:26 | 161 | 116 | 100 | 83 | 30 | WIFI | 56.5 | 57 |
| 70166 | PX3012 | 2025-11-12 10:39 | 69 | 65 | 100 | 90 | 33 | WIFI | 47.6 | 47 |
| 70167 | PX3001 | 2025-11-12 11:00 | 110 | 91 | 98 | 83 | 54 | WIFI | 47.5 | 47 |
| 70168 | PX1015 | 2025-11-12 12:03 | 134 | 117 | 99 | 83 | 32 | WIFI | 57.3 | 57 |

… (1,607 more rows in the original file)

## Pilot\_Charter\_and\_Requirements.docx

[Open the file](inputs/Pilot_Charter_and_Requirements.docx) · Word document, 39 KB

Deep River Motor Lines, Inc., Greensboro, North Carolina  
Document ITS-CH-025, revision 3, 5 February 2026  
Owner: Equipment Standards Committee (Joyce Morgan, chair)

#### 1. Purpose

The 48-month lease on the company's laptops (lease CEF-2207-118) ends on 30 June 2026. This charter sets out what the replacement must do, how the three candidates are to be tried, and the limits within which the Committee will decide. The replacement laptops will be purchased and kept for 48 months from issue.

Company-owned monitors, peripherals and docks in working order stay in service where they meet section 4.

#### 2. Candidates

| **Candidate**    | **Processor family**  | **Pilot units** | **Issued**                      |
|------------------|-----------------------|-----------------|---------------------------------|
| Corvane L14 G5   | Intel Core Ultra      | 16              | 10 November 2025                |
| Tessaro Air 14   | Qualcomm Snapdragon X | 16              | 1 December 2025 (late delivery) |
| Brightmoor 1440A | AMD Ryzen PRO         | 16              | 10 November 2025                |

All pilot units were accepted in the configuration the manufacturer had available for loan. Production configurations are open; the options are in the supplier's quotation.

#### 3. Who uses the laptops

| **Department**      | **Seats** | **How they work**                                                                                                                                                                                 |
|---------------------|-----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Dispatch & Linehaul | 128       | Desks at all terminals. Dispatcher and most planner desks are shared across shifts. FreightPath console, RouteView map, TMS and softphone stay open for the full shift. Sponsor: Jessica Carlson. |
| Billing & Rating    | 92        | Fixed desks, mostly Greensboro.                                                                                                                                                                   |
| Administration      | 28        | Fixed desks and meeting rooms, Greensboro.                                                                                                                                                        |
| Fleet Maintenance   | 44        | Shop Technicians work at shop benches and diagnostic carts with mains power. Road Service Technicians work from a service truck at the roadside. Sponsor: Bruce Martin.                           |
| Safety & Claims     | 36        | Crash scenes, customer docks and freight yards. Some also have an office desk. Sponsor: Alejandra Harrison.                                                                                       |
| Outside Sales       | 58        | Customer sites all day. Some also have an office desk.                                                                                                                                            |
| Total               | 386       |                                                                                                                                                                                                   |

Outside Sales, Safety & Claims and Road Service Technicians are referred to below as field positions.

#### 4. Requirements

Every seat must be given a laptop that meets all of the following. The Committee will not grant exceptions by seat.

| **No.** | **Requirement**                                                                                                                                                                                                                                                     |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R1      | Runs Windows 11 Enterprise under the company's device management, with TPM 2.0 and Secure Boot.                                                                                                                                                                     |
| R2      | Runs every program and peripheral that the position uses, on the one laptop. No user is to be left with a second computer.                                                                                                                                          |
| R3      | At a desk, one cable connects laptop and dock. Every monitor on the desk runs at its native resolution and 60 Hz, all at the same time. USB graphics adapters that need their own display driver are not permitted.                                                 |
| R4      | In a field position, completes eight hours of field duty on one charge, without vehicle or building power, throughout the 48 months. Field duty means screen on, panel at 70 percent brightness or higher, and cellular data. Replacement batteries are not funded. |
| R5      | Field positions have built-in cellular.                                                                                                                                                                                                                             |
| R6      | Installed memory holds the position's ordinary working load.                                                                                                                                                                                                        |
| R7      | Manufacturer hardware coverage for the full 48 months.                                                                                                                                                                                                              |

#### 5. Limits

| **No.** | **Limit**                                                                                                                                                                                                        |
|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| L1      | One model is preferred. Two are acceptable. Desktop Engineering cannot image, patch and stock parts for more than two.                                                                                           |
| L2      | Funding is \$548,000. It covers laptops, options, coverage, docks and spares. It does not have to cover sales tax, freight or installers' time, which are budgeted elsewhere. There is no further money in 2026. |
| L3      | Spare laptops are bought with the order: for each model adopted, one spare for every 40 seats or part of 40. A spare must be able to stand in for any seat that uses that model. No spare docks.                 |
| L4      | Every seat must be changed over in time for its leased unit to reach the lessor by 30 June 2026.                                                                                                                 |

#### 6. Preferences

The Committee would like the following if funding allows. They are not requirements.

P1. 32 GB of memory in every laptop.

P2. A new dock at every desk that has monitors.

#### 7. Changeover

The purchase order can be released on Monday 2 March 2026. The field installers can complete seven changeovers in a working day across the terminals, Monday to Friday, starting no earlier than 30 March. The company is closed on Friday 3 April and Monday 25 May. After a changeover, allow five working days to erase, pack and ship the leased unit to the lessor.

Departments may be changed over in any order. A department may be split.

#### 8. Pilot records

Nathan Palmer keeps the roster, tickets and survey. Desktop Engineering (Latoya Banks) keeps the bench results, the image change log, the seat schedule and the application register. Device data was collected from issue until the pilot closed on 13 February 2026.

## Pilot\_Image\_Change\_Log.txt

[Open the file](inputs/Pilot_Image_Change_Log.txt) · text, 2 KB

```
DEEP RIVER MOTOR LINES - DESKTOP ENGINEERING
PILOT IMAGE AND FIRMWARE CHANGE LOG
Kept by: Latoya Banks
Newest entry last.

2025-11-07  Image 1.0 released for Corvane and Brightmoor pilot units. Windows 11
            Enterprise 24H2, company baseline, standard program set by department.
2025-11-10  Pilot units issued: 16 Corvane, 16 Brightmoor. Tessaro delayed by maker.
2025-11-19  Corvane TB4 Dock 300 firmware 1.0.21 pushed to all pilot docks on the
            Corvane units. Fixes lost detection after sleep (tickets 11-12 to 11-18).
2025-12-01  Image 1.1 (Arm64) released. Tessaro pilot units issued: 16. VPN, endpoint
            protection, Microsoft 365, softphone and remote support installed from the
            makers' Arm64 packages. Remaining programs installed from x86/x64 packages.
            Where a program would not install it was left off the pilot unit.
2025-12-04  PRB-0447 opened. Repeated wireless drops on Brightmoor units, both at
            Greensboro and at outlying terminals. Other models on the same access
            points not affected.
2025-12-11  PRB-0447. Reproduced on the bench. Adapter loses association on roam and on
            wake. Driver is the one that came in the maker's November driver pack.
2025-12-18  PRB-0447. Case open with Brightmoor. Workaround: power saving off. Partial
            help only.
2026-01-08  PRB-0447. Corrected driver received from Brightmoor. 72-hour soak on two
            bench units, roaming between three access points: no drops.
2026-01-12  Image 1.3. Corrected wireless driver pushed to all 16 Brightmoor units
            before start of business. All 16 confirmed on new driver by 07:40.
2026-01-20  Tessaro firmware 1.14. Corrects blank camera after sleep.
2026-01-26  PRB-0447 closed. Corrected driver is now in the maker's production driver
            pack and will be on new units.
2026-02-06  Corvane graphics driver refreshed on all pilot units. Routine.
2026-02-13  Pilot closed. Data collection stopped 17:00.
```

## Pilot\_Memory\_Daily.csv

[Open the file](inputs/Pilot_Memory_Daily.csv) · CSV table, 96 KB

| device | date | installed\_gb | active\_hours | mem\_in\_use\_peak\_pct | commit\_p95\_gb | hard\_faults\_per\_sec |
|---|---|---|---|---|---|---|
| PX1001 | 2025-11-10 | 16 | 7.9 | 95 | 19.5 | 309 |
| PX1002 | 2025-11-10 | 16 | 8.6 | 97 | 19.2 | 247 |
| PX1003 | 2025-11-10 | 16 | 9.1 | 97 | 20.0 | 311 |
| PX1004 | 2025-11-10 | 16 | 8.9 | 90 | 19.5 | 341 |
| PX1005 | 2025-11-10 | 16 | 8.9 | 94 | 19.2 | 274 |
| PX1006 | 2025-11-10 | 16 | 7.6 | 84 | 10.4 | 3 |
| PX1007 | 2025-11-10 | 16 | 9.0 | 83 | 11.7 | 6 |
| PX1008 | 2025-11-10 | 16 | 7.1 | 84 | 9.3 | 4 |
| PX1010 | 2025-11-10 | 16 | 7.7 | 84 | 9.3 | 3 |
| PX1011 | 2025-11-10 | 16 | 6.9 | 83 | 9.8 | 12 |
| PX1012 | 2025-11-10 | 16 | 7.1 | 82 | 8.4 | 5 |
| PX1013 | 2025-11-10 | 16 | 8.7 | 81 | 9.6 | 8 |
| PX1014 | 2025-11-10 | 16 | 7.3 | 84 | 9.0 | 5 |
| PX1016 | 2025-11-10 | 16 | 8.8 | 86 | 7.8 | 11 |
| PX3001 | 2025-11-10 | 16 | 7.0 | 93 | 19.9 | 345 |
| PX3002 | 2025-11-10 | 16 | 8.6 | 96 | 19.8 | 285 |
| PX3003 | 2025-11-10 | 16 | 6.9 | 91 | 19.5 | 298 |
| PX3004 | 2025-11-10 | 16 | 8.5 | 97 | 19.2 | 298 |
| PX3005 | 2025-11-10 | 16 | 8.6 | 96 | 19.5 | 344 |
| PX3006 | 2025-11-10 | 16 | 7.4 | 96 | 20.1 | 311 |
| PX3007 | 2025-11-10 | 16 | 7.7 | 86 | 12.2 | 7 |
| PX3008 | 2025-11-10 | 16 | 6.9 | 83 | 11.8 | 12 |
| PX3010 | 2025-11-10 | 16 | 7.4 | 88 | 11.3 | 3 |
| PX3011 | 2025-11-10 | 16 | 7.3 | 84 | 9.1 | 6 |
| PX3012 | 2025-11-10 | 16 | 9.1 | 84 | 8.2 | 7 |
| PX3013 | 2025-11-10 | 16 | 7.9 | 81 | 9.3 | 5 |
| PX3014 | 2025-11-10 | 16 | 8.0 | 84 | 8.5 | 5 |
| PX3015 | 2025-11-10 | 16 | 8.0 | 85 | 10.3 | 2 |
| PX3016 | 2025-11-10 | 16 | 7.0 | 81 | 9.8 | 8 |
| PX1001 | 2025-11-11 | 16 | 8.9 | 97 | 19.6 | 353 |
| PX1002 | 2025-11-11 | 16 | 9.2 | 91 | 19.0 | 271 |
| PX1003 | 2025-11-11 | 16 | 9.1 | 97 | 20.2 | 288 |
| PX1004 | 2025-11-11 | 16 | 8.4 | 90 | 18.6 | 251 |
| PX1005 | 2025-11-11 | 16 | 9.2 | 96 | 19.8 | 359 |
| PX1006 | 2025-11-11 | 16 | 6.8 | 84 | 10.1 | 10 |
| PX1007 | 2025-11-11 | 16 | 8.8 | 86 | 10.7 | 6 |
| PX1009 | 2025-11-11 | 16 | 9.0 | 83 | 9.3 | 11 |
| PX1010 | 2025-11-11 | 16 | 7.6 | 79 | 9.8 | 7 |
| PX1011 | 2025-11-11 | 16 | 8.9 | 80 | 9.7 | 6 |
| PX1012 | 2025-11-11 | 16 | 9.1 | 88 | 8.1 | 11 |
| PX1013 | 2025-11-11 | 16 | 9.0 | 81 | 8.8 | 5 |
| PX1014 | 2025-11-11 | 16 | 8.3 | 88 | 9.0 | 5 |
| PX1015 | 2025-11-11 | 16 | 8.7 | 87 | 10.0 | 11 |
| PX1016 | 2025-11-11 | 16 | 8.0 | 82 | 9.8 | 4 |
| PX3001 | 2025-11-11 | 16 | 7.2 | 95 | 20.1 | 417 |
| PX3002 | 2025-11-11 | 16 | 9.1 | 97 | 21.1 | 437 |
| PX3003 | 2025-11-11 | 16 | 7.2 | 94 | 20.0 | 345 |
| PX3004 | 2025-11-11 | 16 | 8.0 | 95 | 20.8 | 349 |
| PX3006 | 2025-11-11 | 16 | 7.8 | 97 | 20.8 | 461 |
| PX3007 | 2025-11-11 | 16 | 9.1 | 88 | 11.7 | 3 |
| PX3008 | 2025-11-11 | 16 | 8.0 | 84 | 11.8 | 13 |
| PX3009 | 2025-11-11 | 16 | 6.9 | 82 | 11.4 | 8 |
| PX3010 | 2025-11-11 | 16 | 8.0 | 83 | 11.8 | 14 |
| PX3011 | 2025-11-11 | 16 | 8.7 | 85 | 7.8 | 5 |
| PX3012 | 2025-11-11 | 16 | 8.4 | 85 | 9.6 | 10 |
| PX3013 | 2025-11-11 | 16 | 8.4 | 81 | 9.6 | 9 |
| PX3014 | 2025-11-11 | 16 | 7.2 | 84 | 8.2 | 7 |
| PX3015 | 2025-11-11 | 16 | 7.8 | 82 | 9.8 | 3 |
| PX1001 | 2025-11-12 | 16 | 8.4 | 93 | 19.5 | 262 |

… (2,647 more rows in the original file)

## Pilot\_Records.xlsx

[Open the file](inputs/Pilot_Records.xlsx) · Excel workbook, 22 KB

**Sheet: Roster**

| Endpoint Replacement Pilot - Device roster |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Device | Model | Issued | Seat ID | Department | Position | Terminal | Monitors used in pilot | Dock used in pilot | How selected |
| PX1001 | Corvane L14 G5 | 2025-11-10 | S-167 | Dispatch &amp; Linehaul | Dispatcher | CLT | 3 x 27in QHD 2560x1440 60Hz | Corvane TB4 Dock 300 | Named by department |
| PX1002 | Corvane L14 G5 | 2025-11-10 | S-161 | Dispatch &amp; Linehaul | Dispatcher | CLT | 3 x 27in QHD 2560x1440 60Hz | Corvane TB4 Dock 300 | Named by department |
| PX1003 | Corvane L14 G5 | 2025-11-10 | S-115 | Dispatch &amp; Linehaul | Dispatcher | GSO | 3 x 27in QHD 2560x1440 60Hz | Corvane TB4 Dock 300 | Named by department |
| PX1004 | Corvane L14 G5 | 2025-11-10 | S-337 | Dispatch &amp; Linehaul | City Dispatcher | FLO | 2 x 24in FHD 1920x1080 60Hz | Corvane TB4 Dock 300 | Named by department |
| PX1005 | Corvane L14 G5 | 2025-11-10 | S-302 | Dispatch &amp; Linehaul | City Dispatcher | AVL | 2 x 24in FHD 1920x1080 60Hz | Corvane TB4 Dock 300 | Named by department |
| PX1006 | Corvane L14 G5 | 2025-11-10 | S-050 | Billing &amp; Rating | Billing Specialist | GSO | 2 x 27in QHD 2560x1440 60Hz | Corvane TB4 Dock 300 | Named by department |
| PX1007 | Corvane L14 G5 | 2025-11-10 | S-080 | Billing &amp; Rating | Billing Specialist | GSO | 2 x 27in QHD 2560x1440 60Hz | Corvane TB4 Dock 300 | Named by department |
| PX1008 | Corvane L14 G5 | 2025-11-10 | S-396 | Outside Sales | Account Executive | TRI | None | - | Named by department |
| PX1009 | Corvane L14 G5 | 2025-11-10 | S-377 | Outside Sales | Account Executive | ROA | None | - | Named by department |
| PX1010 | Corvane L14 G5 | 2025-11-10 | S-299 | Outside Sales | Account Executive | AGS | None | - | Named by department |
| PX1011 | Corvane L14 G5 | 2025-11-10 | S-307 | Outside Sales | Account Executive | AVL | None | - | Named by department |
| PX1012 | Corvane L14 G5 | 2025-11-10 | S-222 | Fleet Maintenance | Road Service Technician | GSP | None | - | Named by department |
| PX1013 | Corvane L14 G5 | 2025-11-10 | S-205 | Fleet Maintenance | Road Service Technician | RIC | None | - | Named by department |
| PX1014 | Corvane L14 G5 | 2025-11-10 | S-206 | Fleet Maintenance | Road Service Technician | RIC | None | - | Named by department |
| PX1015 | Corvane L14 G5 | 2025-11-10 | S-230 | Safety &amp; Claims | Safety Investigator | GSP | 2 x 24in FHD 1920x1080 60Hz | Corvane TB4 Dock 300 | Named by department |
| PX1016 | Corvane L14 G5 | 2025-11-10 | S-317 | Safety &amp; Claims | Cargo Claims Inspector | CAE | None | - | Named by department |
| PX2001 | Tessaro Air 14 | 2025-12-01 | S-010 | Administration | Department Director | GSO | 1 x 27in QHD 2560x1440 60Hz | Corvane TB4 Dock 300 | Volunteer |
| PX2002 | Tessaro Air 14 | 2025-12-01 | S-013 | Administration | HR / Administrative Staff | GSO | 2 x 24in FHD 1920x1080 60Hz | Corvane TB4 Dock 300 | Volunteer |
| PX2003 | Tessaro Air 14 | 2025-12-01 | S-014 | Administration | HR / Administrative Staff | GSO | 2 x 24in FHD 1920x1080 60Hz | Corvane TB4 Dock 300 | Volunteer |
| PX2004 | Tessaro Air 14 | 2025-12-01 | S-016 | Administration | HR / Administrative Staff | GSO | 2 x 24in FHD 1920x1080 60Hz | Corvane TB4 Dock 300 | Volunteer |
| PX2005 | Tessaro Air 14 | 2025-12-01 | S-030 | Administration | HR / Administrative Staff | GSO | 2 x 24in FHD 1920x1080 60Hz | Corvane TB4 Dock 300 | Volunteer |
| PX2006 | Tessaro Air 14 | 2025-12-01 | S-005 | Administration | Accounting Analyst | GSO | 2 x 27in QHD 2560x1440 60Hz | Corvane TB4 Dock 300 | Volunteer |
| PX2007 | Tessaro Air 14 | 2025-12-01 | S-008 | Administration | Accounting Analyst | GSO | 2 x 27in QHD 2560x1440 60Hz | Corvane TB4 Dock 300 | Volunteer |
| PX2008 | Tessaro Air 14 | 2025-12-01 | S-001 | Administration | Accounting Analyst | GSO | 2 x 27in QHD 2560x1440 60Hz | Corvane TB4 Dock 300 | Volunteer |
| PX2009 | Tessaro Air 14 | 2025-12-01 | S-047 | Billing &amp; Rating | Billing Specialist | GSO | 2 x 27in QHD 2560x1440 60Hz | Corvane TB4 Dock 300 | Volunteer |
| PX2010 | Tessaro Air 14 | 2025-12-01 | S-084 | Billing &amp; Rating | Billing Specialist | GSO | 2 x 27in QHD 2560x1440 60Hz | Corvane TB4 Dock 300 | Volunteer |
| PX2011 | Tessaro Air 14 | 2025-12-01 | S-068 | Billing &amp; Rating | Billing Specialist | GSO | 2 x 27in QHD 2560x1440 60Hz | Corvane TB4 Dock 300 | Volunteer |
| PX2012 | Tessaro Air 14 | 2025-12-01 | S-036 | Billing &amp; Rating | Billing Specialist | GSO | 2 x 27in QHD 2560x1440 60Hz | Corvane TB4 Dock 300 | Volunteer |
| PX2013 | Tessaro Air 14 | 2025-12-01 | S-379 | Outside Sales | Account Executive | ROA | None | - | Volunteer |
| PX2014 | Tessaro Air 14 | 2025-12-01 | S-315 | Outside Sales | Account Executive | CAE | None | - | Volunteer |
| PX2015 | Tessaro Air 14 | 2025-12-01 | S-347 | Outside Sales | Account Executive | HKY | None | - | Volunteer |
| PX2016 | Tessaro Air 14 | 2025-12-01 | S-308 | Safety &amp; Claims | Cargo Claims Inspector | AVL | None | - | Volunteer |
| PX3001 | Brightmoor 1440A | 2025-11-10 | S-164 | Dispatch &amp; Linehaul | Dispatcher | CLT | 3 x 27in QHD 2560x1440 60Hz | Anselm U-Dock 10 | Named by department |
| PX3002 | Brightmoor 1440A | 2025-11-10 | S-163 | Dispatch &amp; Linehaul | Dispatcher | CLT | 3 x 27in QHD 2560x1440 60Hz | Anselm U-Dock 10 | Named by department |
| PX3003 | Brightmoor 1440A | 2025-11-10 | S-116 | Dispatch &amp; Linehaul | Dispatcher | GSO | 3 x 27in QHD 2560x1440 60Hz | Anselm U-Dock 10 | Named by department |
| PX3004 | Brightmoor 1440A | 2025-11-10 | S-320 | Dispatch &amp; Linehaul | City Dispatcher | CHA | 2 x 24in FHD 1920x1080 60Hz | Anselm U-Dock 10 | Named by department |
| PX3005 | Brightmoor 1440A | 2025-11-10 | S-319 | Dispatch &amp; Linehaul | City Dispatcher | CHA | 2 x 24in FHD 1920x1080 60Hz | Anselm U-Dock 10 | Named by department |
| PX3006 | Brightmoor 1440A | 2025-11-10 | S-390 | Dispatch &amp; Linehaul | City Dispatcher | TRI | 2 x 24in FHD 1920x1080 60Hz | Anselm U-Dock 10 | Named by department |
| PX3007 | Brightmoor 1440A | 2025-11-10 | S-091 | Billing &amp; Rating | Billing Specialist | GSO | 2 x 27in QHD 2560x1440 60Hz | Anselm U-Dock 10 | Named by department |
| PX3008 | Brightmoor 1440A | 2025-11-10 | S-041 | Billing &amp; Rating | Billing Specialist | GSO | 2 x 27in QHD 2560x1440 60Hz | Anselm U-Dock 10 | Named by department |
| PX3009 | Brightmoor 1440A | 2025-11-10 | S-045 | Billing &amp; Rating | Billing Specialist | GSO | 2 x 27in QHD 2560x1440 60Hz | Anselm U-Dock 10 | Named by department |
| PX3010 | Brightmoor 1440A | 2025-11-10 | S-035 | Billing &amp; Rating | Billing Specialist | GSO | 2 x 27in QHD 2560x1440 60Hz | Anselm U-Dock 10 | Named by department |
| PX3011 | Brightmoor 1440A | 2025-11-10 | S-395 | Outside Sales | Account Executive | TRI | None | - | Named by department |
| PX3012 | Brightmoor 1440A | 2025-11-10 | S-356 | Outside Sales | Account Executive | ILM | None | - | Named by department |
| PX3013 | Brightmoor 1440A | 2025-11-10 | S-136 | Fleet Maintenance | Road Service Technician | GSO | None | - | Named by department |
| PX3014 | Brightmoor 1440A | 2025-11-10 | S-169 | Fleet Maintenance | Road Service Technician | CLT | None | - | Named by department |
| PX3015 | Brightmoor 1440A | 2025-11-10 | S-381 | Safety &amp; Claims | Safety Investigator | ROA | None | - | Named by department |
| PX3016 | Brightmoor 1440A | 2025-11-10 | S-300 | Safety &amp; Claims | Cargo Claims Inspector | AGS | None | - | Named by department |

**Sheet: Tickets**

| Endpoint Replacement Pilot - Service desk tickets on pilot devices, 2025-11-10 to 2026-02-13 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Ticket | Opened | Closed | Device | Model | Department | Terminal | Short description | Category | Resolution note |
| INC184240 | 2025-11-10 | 2025-11-11 | PX1012 | Corvane L14 G5 | Fleet Maintenance | GSP | Password expired, cannot sign in | Account | Reset through self-service |
| INC184250 | 2025-11-11 | 2025-11-14 | PX3005 | Brightmoor 1440A | Dispatch &amp; Linehaul | CHA | "No internet" - has to toggle airplane mode | Network | Rebooted, reconnected. Advised to call back |
| INC184257 | 2025-11-11 | 2025-11-12 | PX3003 | Brightmoor 1440A | Dispatch &amp; Linehaul | GSO | Third monitor not coming on | Accessory | Swapped DP cable. Two screens working, user will try third later |
| INC184278 | 2025-11-12 | 2025-11-13 | PX1002 | Corvane L14 G5 | Dispatch &amp; Linehaul | CLT | Dock not detected after firmware prompt | Accessory | Dock firmware updated by hand |
| INC184294 | 2025-11-12 | 2025-11-13 | PX3004 | Brightmoor 1440A | Dispatch &amp; Linehaul | CHA | Wireless slow then disconnects, again | Network | Rebooted, reconnected. Advised to call back |
| INC184310 | 2025-11-13 | 2025-11-19 | PX3002 | Brightmoor 1440A | Dispatch &amp; Linehaul | CLT | Only two of three screens work on dock | Accessory | Tried second dock, same. Cable ordered |
| INC184347 | 2025-11-13 | 2025-11-17 | PX3013 | Brightmoor 1440A | Fleet Maintenance | GSO | TMS session drops, wireless icon shows globe | Network | Forgot and rejoined network. OK at close |
| INC184350 | 2025-11-14 | 2025-11-17 | PX1001 | Corvane L14 G5 | Dispatch &amp; Linehaul | CLT | All three screens black after lunch | Display | Dock firmware. Added to change log |
| INC184368 | 2025-11-14 | 2025-11-17 | PX3012 | Brightmoor 1440A | Outside Sales | ILM | Password expired, cannot sign in | Account | Reset through self-service |
| INC184399 | 2025-11-17 | 2025-11-21 | PX3005 | Brightmoor 1440A | Dispatch &amp; Linehaul | CHA | Cannot stay connected to DRML-Corp wireless | Network | Rebooted, reconnected. Advised to call back |
| INC184409 | 2025-11-17 | 2025-11-18 | PX3005 | Brightmoor 1440A | Dispatch &amp; Linehaul | CHA | Wireless slow then disconnects, again | Network | Rebooted, reconnected. Advised to call back |
| INC184434 | 2025-11-18 | 2025-11-19 | PX1003 | Corvane L14 G5 | Dispatch &amp; Linehaul | GSO | Dock USB ports dead until re-plugged | Accessory | Dock firmware, see change log |
| INC184474 | 2025-11-18 | 2025-11-18 | PX3010 | Brightmoor 1440A | Billing &amp; Rating | GSO | Laptop loses wireless when moving between dock office and floor | Network | Rebooted, reconnected. Advised to call back |
| INC184500 | 2025-11-19 | 2025-11-24 | PX3003 | Brightmoor 1440A | Dispatch &amp; Linehaul | GSO | Third screen comes on at 1024x768 only | Accessory | New cable fitted, no change. User content with two screens for pilot |
| INC184515 | 2025-11-20 | 2025-11-21 | PX3002 | Brightmoor 1440A | Dispatch &amp; Linehaul | CLT | Calls drop on softphone, wireless reconnecting | Network | Rebooted, reconnected. Advised to call back |
| INC184548 | 2025-11-20 | 2025-11-24 | PX1009 | Corvane L14 G5 | Outside Sales | ROA | Fan noise loud on customer visit | Hardware | Within spec. BIOS thermal profile set to Quiet |
| INC184587 | 2025-11-24 | 2025-11-26 | PX3010 | Brightmoor 1440A | Billing &amp; Rating | GSO | Scrolling jerky on big monitors | Display | Graphics driver current. No fault found |
| INC184608 | 2025-11-25 | 2025-12-01 | PX1014 | Corvane L14 G5 | Fleet Maintenance | RIC | Battery nearly flat by end of shift | Power | Battery report normal. Long day on roadside call, screen at full brightness |
| INC184638 | 2025-12-01 | 2025-12-01 | PX3016 | Brightmoor 1440A | Safety &amp; Claims | AGS | Password expired, cannot sign in | Account | Reset through self-service |
| INC184646 | 2025-12-01 | 2025-12-03 | PX3008 | Brightmoor 1440A | Billing &amp; Rating | GSO | Where is the old Start menu layout? | How-to | Showed pinning |
| INC184681 | 2025-12-02 | 2025-12-03 | PX3007 | Brightmoor 1440A | Billing &amp; Rating | GSO | Cannot stay connected to DRML-Corp wireless | Network | Rebooted, reconnected. Advised to call back |
| INC184689 | 2025-12-02 | 2025-12-04 | PX1016 | Corvane L14 G5 | Safety &amp; Claims | CAE | Excel macro blocked by banner | Software | File unblocked, moved to trusted location |
| INC184730 | 2025-12-02 | 2025-12-03 | PX2010 | Tessaro Air 14 | Billing &amp; Rating | GSO | Network printer on 2nd floor not listed | Software | Added queue |
| INC184734 | 2025-12-02 | 2025-12-02 | PX1008 | Corvane L14 G5 | Outside Sales | TRI | Password expired, cannot sign in | Account | Reset through self-service |
| INC184766 | 2025-12-02 | 2025-12-04 | PX3002 | Brightmoor 1440A | Dispatch &amp; Linehaul | CLT | When third monitor is plugged in another one goes off | Accessory | Monitor swapped. Left on two screens |
| INC184798 | 2025-12-03 | 2025-12-05 | PX1015 | Corvane L14 G5 | Safety &amp; Claims | GSP | Cellular does not reconnect after tunnel | Network | WWAN profile re-pushed |
| INC184804 | 2025-12-03 | 2025-12-03 | PX3003 | Brightmoor 1440A | Dispatch &amp; Linehaul | GSO | Needs access to shared folder | Account | Added to group, manager approved |
| INC184832 | 2025-12-03 | 2025-12-05 | PX3006 | Brightmoor 1440A | Dispatch &amp; Linehaul | TRI | TMS session drops, wireless icon shows globe | Network | Rebooted, reconnected. Advised to call back |
| INC184850 | 2025-12-03 | 2025-12-04 | PX2016 | Tessaro Air 14 | Safety &amp; Claims | AVL | VaultPass will not install | Pilot scope | Installer reports unsupported platform. Left off pilot unit; user keeps old laptop for camera cards and photographs |
| INC184855 | 2025-12-03 | 2025-12-08 | PX3009 | Brightmoor 1440A | Billing &amp; Rating | GSO | Wi-Fi drops several times an hour | Network | Reset adapter in Device Manager |
| INC184892 | 2025-12-04 | 2025-12-08 | PX1004 | Corvane L14 G5 | Dispatch &amp; Linehaul | FLO | Locked out of TMS after three tries | Account | Unlocked in TMS admin |
| INC184925 | 2025-12-04 | 2025-12-05 | PX2002 | Tessaro Air 14 | Administration | GSO | PDF editor slow to open first time | Software | Opens normally on second launch |
| INC184956 | 2025-12-05 | 2025-12-05 | PX1006 | Corvane L14 G5 | Billing &amp; Rating | GSO | Excel macro blocked by banner | Software | File unblocked, moved to trusted location |
| INC184965 | 2025-12-05 | 2025-12-08 | PX3001 | Brightmoor 1440A | Dispatch &amp; Linehaul | CLT | Laptop loses wireless when moving between dock office and floor | Network | Linked to problem record PRB-0447 |
| INC185003 | 2025-12-05 | 2025-12-08 | PX3006 | Brightmoor 1440A | Dispatch &amp; Linehaul | TRI | Map jerky when panning | Display | Graphics driver current. No fault found |
| INC185035 | 2025-12-08 | 2025-12-08 | PX2012 | Tessaro Air 14 | Billing &amp; Rating | GSO | Scanned BOLs open in wrong viewer | Software | Reset default app |
| INC185047 | 2025-12-08 | 2025-12-11 | PX3005 | Brightmoor 1440A | Dispatch &amp; Linehaul | CHA | Wireless slow then disconnects, again | Network | Linked to PRB-0447, awaiting driver |
| INC185066 | 2025-12-09 | 2025-12-10 | PX1006 | Corvane L14 G5 | Billing &amp; Rating | GSO | Fingerprint reader not recognised | Hardware | Driver reinstalled |
| INC185071 | 2025-12-09 | 2025-12-10 | PX2015 | Tessaro Air 14 | Outside Sales | HKY | How do I move my Outlook signature? | How-to | Walked user through roaming signatures |
| INC185104 | 2025-12-09 | 2025-12-09 | PX3005 | Brightmoor 1440A | Dispatch &amp; Linehaul | CHA | Map toolbar missing in RouteView | Software | Reset layout |
| INC185130 | 2025-12-10 | 2025-12-11 | PX2013 | Tessaro Air 14 | Outside Sales | ROA | Bluetooth mouse disconnects | Hardware | Re-paired, firmware updated |
| INC185138 | 2025-12-10 | 2025-12-15 | PX3004 | Brightmoor 1440A | Dispatch &amp; Linehaul | CHA | Wi-Fi drops several times an hour | Network | Reset adapter in Device Manager |
| INC185141 | 2025-12-11 | 2025-12-12 | PX1004 | Corvane L14 G5 | Dispatch &amp; Linehaul | FLO | Laptop very slow mid-shift, everything stutters | Hardware | Closed some programs. Disk busy at 100 percent. Rebooted |
| INC185164 | 2025-12-11 | 2025-12-15 | PX3007 | Brightmoor 1440A | Billing &amp; Rating | GSO | TMS session drops, wireless icon shows globe | Network | Moved to wired at desk as workaround |
| INC185199 | 2025-12-12 | 2025-12-15 | PX3004 | Brightmoor 1440A | Dispatch &amp; Linehaul | CHA | Slow in afternoons, hour-glass | Hardware | Disk busy. Rebooted |
| INC185234 | 2025-12-15 | 2025-12-16 | PX3013 | Brightmoor 1440A | Fleet Maintenance | GSO | Wi-Fi disconnects after laptop wakes | Network | Linked to problem record PRB-0447 |
| INC185251 | 2025-12-15 | 2025-12-15 | PX3007 | Brightmoor 1440A | Billing &amp; Rating | GSO | Wi-Fi drops several times an hour | Network | Adapter power saving unticked. Monitor |
| INC185256 | 2025-12-16 | 2025-12-16 | PX3004 | Brightmoor 1440A | Dispatch &amp; Linehaul | CHA | "No internet" - has to toggle airplane mode | Network | Reset adapter in Device Manager |
| INC185268 | 2025-12-16 | 2025-12-19 | PX3004 | Brightmoor 1440A | Dispatch &amp; Linehaul | CHA | Calls drop on softphone, wireless reconnecting | Network | Adapter power saving unticked. Monitor |
| INC185304 | 2025-12-16 | 2025-12-17 | PX2009 | Tessaro Air 14 | Billing &amp; Rating | GSO | Cannot add forms printer in Bay 4 | Pilot scope | No driver offered. Not user's own printer; prints at colleague's desk |
| INC185335 | 2025-12-16 | 2025-12-16 | PX2007 | Tessaro Air 14 | Administration | GSO | Needs access to shared folder | Account | Added to group, manager approved |
| INC185344 | 2025-12-16 | 2025-12-19 | PX1005 | Corvane L14 G5 | Dispatch &amp; Linehaul | AVL | TMS report prints landscape | Software | Saved new print profile |
| INC185349 | 2025-12-16 | 2025-12-16 | PX3008 | Brightmoor 1440A | Billing &amp; Rating | GSO | Teams meeting add-in missing | Software | Repaired Office |
| INC185356 | 2025-12-17 | 2025-12-18 | PX3011 | Brightmoor 1440A | Outside Sales | TRI | Battery only just gets through the day | Power | Battery report normal |
| INC185374 | 2025-12-17 | 2025-12-18 | PX3013 | Brightmoor 1440A | Fleet Maintenance | GSO | Password expired, cannot sign in | Account | Reset through self-service |
| INC185392 | 2025-12-17 | 2025-12-17 | PX3011 | Brightmoor 1440A | Outside Sales | TRI | Password expired, cannot sign in | Account | Reset through self-service |
| INC185405 | 2025-12-17 | 2025-12-18 | PX1016 | Corvane L14 G5 | Safety &amp; Claims | CAE | TMS report prints landscape | Software | Saved new print profile |
| INC185444 | 2025-12-17 | 2025-12-19 | PX3009 | Brightmoor 1440A | Billing &amp; Rating | GSO | Where is the old Start menu layout? | How-to | Showed pinning |

… (58 more rows in the original file)

**Sheet: Survey**

| Endpoint Replacement Pilot - User survey, 5-7 January 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 = poor, 5 = excellent. 48 invited, 45 replied. |   |   |   |   |   |   |   |   |   |   |   |
| Date | Device | Model | Department | Build and keyboard | Speed | Battery | Wireless | Screens and docking | Weight and noise | Overall | Comment |
| 2026-01-06 | PX1001 | Corvane L14 G5 | Dispatch &amp; Linehaul | 4 | 4 | 4 | 4 | 4 | 4 | 4 |   |
| 2026-01-06 | PX1002 | Corvane L14 G5 | Dispatch &amp; Linehaul | 4 | 4 | 3 | 3 | 5 | 4 | 4 | Dock was fussy the first two weeks, fine since. |
| 2026-01-07 | PX1003 | Corvane L14 G5 | Dispatch &amp; Linehaul | 4 | 3 | 3 | 4 | 4 | 4 | 4 | Three screens on one cable, very happy with that. |
| 2026-01-06 | PX1004 | Corvane L14 G5 | Dispatch &amp; Linehaul | 4 | 4 | 3 | 4 | 5 | 4 | 3 | Gets slow when everything is open. |
| 2026-01-05 | PX1006 | Corvane L14 G5 | Billing &amp; Rating | 4 | 3 | 4 | 3 | 5 | 4 | 4 | Solid. Does what the old one did, faster. |
| 2026-01-05 | PX1007 | Corvane L14 G5 | Billing &amp; Rating | 4 | 5 | 3 | 3 | 4 | 4 | 5 |   |
| 2026-01-05 | PX1008 | Corvane L14 G5 | Outside Sales | 4 | 4 | 3 | 4 | 4 | 3 | 4 | Good on the road, runs a bit warm. |
| 2026-01-07 | PX1009 | Corvane L14 G5 | Outside Sales | 4 | 3 | 3 | 4 | 3 | 4 | 4 | Battery is OK but I carry the charger. |
| 2026-01-07 | PX1010 | Corvane L14 G5 | Outside Sales | 5 | 3 | 4 | 4 | 3 | 4 | 3 | Bright enough outdoors. |
| 2026-01-06 | PX1011 | Corvane L14 G5 | Outside Sales | 4 | 4 | 3 | 4 | 5 | 4 | 4 |   |
| 2026-01-07 | PX1013 | Corvane L14 G5 | Fleet Maintenance | 4 | 4 | 4 | 4 | 4 | 4 | 4 |   |
| 2026-01-05 | PX1014 | Corvane L14 G5 | Fleet Maintenance | 5 | 3 | 4 | 4 | 4 | 5 | 3 | No complaints. |
| 2026-01-05 | PX1015 | Corvane L14 G5 | Safety &amp; Claims | 4 | 3 | 4 | 4 | 4 | 4 | 4 | Fan is noticeable. |
| 2026-01-05 | PX1016 | Corvane L14 G5 | Safety &amp; Claims | 4 | 4 | 4 | 4 | 4 | 4 | 3 | Like the keyboard. |
| 2026-01-06 | PX2001 | Tessaro Air 14 | Administration | 5 | 5 | 5 | 5 | 5 | 5 | 5 | Very quick. |
| 2026-01-05 | PX2002 | Tessaro Air 14 | Administration | 5 | 5 | 4 | 4 | 4 | 4 | 5 | Love it. |
| 2026-01-06 | PX2003 | Tessaro Air 14 | Administration | 4 | 5 | 4 | 5 | 4 | 5 | 5 | Would recommend to everyone in HR. |
| 2026-01-07 | PX2004 | Tessaro Air 14 | Administration | 5 | 5 | 5 | 5 | 5 | 5 | 5 | Silent. Please let me keep it. |
| 2026-01-05 | PX2005 | Tessaro Air 14 | Administration | 5 | 3 | 5 | 4 | 5 | 5 | 4 | Never think about charging it. |
| 2026-01-05 | PX2006 | Tessaro Air 14 | Administration | 4 | 5 | 4 | 4 | 5 | 4 | 5 |   |
| 2026-01-05 | PX2007 | Tessaro Air 14 | Administration | 5 | 4 | 5 | 5 | 4 | 4 | 5 | So light! |
| 2026-01-05 | PX2008 | Tessaro Air 14 | Administration | 5 | 4 | 5 | 5 | 5 | 5 | 5 | Battery lasts two days in the office. |
| 2026-01-05 | PX2009 | Tessaro Air 14 | Billing &amp; Rating | 4 | 4 | 4 | 4 | 4 | 5 | 5 |   |
| 2026-01-05 | PX2010 | Tessaro Air 14 | Billing &amp; Rating | 5 | 4 | 5 | 5 | 5 | 5 | 5 |   |
| 2026-01-05 | PX2011 | Tessaro Air 14 | Billing &amp; Rating | 5 | 5 | 5 | 4 | 5 | 5 | 4 | Camera did not work for one meeting. |
| 2026-01-06 | PX2012 | Tessaro Air 14 | Billing &amp; Rating | 5 | 5 | 5 | 5 | 4 | 5 | 5 | Best laptop I have had here. |
| 2026-01-07 | PX2013 | Tessaro Air 14 | Outside Sales | 4 | 5 | 4 | 5 | 4 | 5 | 4 | Wakes instantly. |
| 2026-01-07 | PX2014 | Tessaro Air 14 | Outside Sales | 4 | 5 | 5 | 5 | 5 | 4 | 4 |   |
| 2026-01-07 | PX2015 | Tessaro Air 14 | Outside Sales | 5 | 5 | 5 | 4 | 4 | 5 | 4 |   |
| 2026-01-06 | PX2016 | Tessaro Air 14 | Safety &amp; Claims | 4 | 4 | 5 | 4 | 5 | 4 | 4 | Great. Still carrying my old one for the camera cards though. |
| 2026-01-05 | PX3001 | Brightmoor 1440A | Dispatch &amp; Linehaul | 4 | 3 | 4 | 2 | 3 | 3 | 3 | Wi-Fi. |
| 2026-01-05 | PX3002 | Brightmoor 1440A | Dispatch &amp; Linehaul | 4 | 4 | 3 | 2 | 2 | 3 | 3 | Fine when it is plugged into the wall network. |
| 2026-01-06 | PX3003 | Brightmoor 1440A | Dispatch &amp; Linehaul | 4 | 4 | 3 | 2 | 4 | 3 | 2 | Cannot get my third screen to work. |
| 2026-01-06 | PX3004 | Brightmoor 1440A | Dispatch &amp; Linehaul | 3 | 3 | 4 | 2 | 3 | 4 | 3 | Wireless, wireless, wireless. |
| 2026-01-07 | PX3005 | Brightmoor 1440A | Dispatch &amp; Linehaul | 3 | 3 | 4 | 2 | 2 | 4 | 2 | Map stutters. |
| 2026-01-05 | PX3006 | Brightmoor 1440A | Dispatch &amp; Linehaul | 3 | 3 | 2 | 2 | 3 | 3 | 3 | Do not buy this one. |
| 2026-01-05 | PX3007 | Brightmoor 1440A | Billing &amp; Rating | 3 | 3 | 3 | 1 | 3 | 3 | 2 |   |
| 2026-01-07 | PX3008 | Brightmoor 1440A | Billing &amp; Rating | 3 | 2 | 3 | 2 | 3 | 3 | 3 | Drops me out of TMS all day long. |
| 2026-01-05 | PX3010 | Brightmoor 1440A | Billing &amp; Rating | 3 | 4 | 3 | 2 | 2 | 4 | 3 | Scrolling is choppy on the monitors. |
| 2026-01-06 | PX3011 | Brightmoor 1440A | Outside Sales | 3 | 2 | 3 | 2 | 3 | 3 | 3 | Keyboard is nice, the rest no. |
| 2026-01-06 | PX3012 | Brightmoor 1440A | Outside Sales | 4 | 3 | 3 | 2 | 2 | 4 | 2 | Wi-Fi is terrible. |
| 2026-01-06 | PX3013 | Brightmoor 1440A | Fleet Maintenance | 4 | 4 | 3 | 2 | 3 | 3 | 3 | Good on a roadside job, sturdy. Wireless in the shop is poor. |
| 2026-01-05 | PX3014 | Brightmoor 1440A | Fleet Maintenance | 4 | 3 | 4 | 2 | 3 | 3 | 2 |   |
| 2026-01-07 | PX3015 | Brightmoor 1440A | Safety &amp; Claims | 3 | 3 | 3 | 2 | 3 | 4 | 4 | Feels cheap next to the one Accounting got. |
| 2026-01-07 | PX3016 | Brightmoor 1440A | Safety &amp; Claims | 3 | 3 | 3 | 2 | 2 | 3 | 3 | Rang the help desk more than once about Wi-Fi. |

**Sheet: Data notes**

- Notes on the pilot data files
- Pilot\_Battery\_Sessions.csv: one line for each period away from external power of 30 minutes or more.
- elapsed\_min = minutes from unplugging to plugging in, including time asleep. screen\_on\_min = minutes of that with the panel lit.
- start\_pct / end\_pct = charge at start and end. avg\_panel\_pct = average panel brightness while lit. network = CELL or WIFI, whichever carried most of the session.
- full\_charge\_wh = capacity the pilot unit reported at issue. design\_wh = label capacity of the battery fitted to the pilot unit.
- Pilot\_Memory\_Daily.csv: one line per device per working day.
- mem\_in\_use\_peak\_pct = highest "memory in use" reading in Task Manager. commit\_p95\_gb = 95th percentile of committed bytes. hard\_faults\_per\_sec = average reads from disk to satisfy page faults.
- Pilot units are on loan from the manufacturers and go back on 13 March 2026.

## Product\_Data\_Sheets.pdf

[Open the file](inputs/Product_Data_Sheets.pdf) · PDF, 10 KB

```
--- page 1 of 5 ---
Manufacturer data sheets, collected by Desktop Engineering, 9 February 2026
Page 1
Corvane L14 G5
The dependable 14-inch business laptop.
Item
Specification
Processor
Intel Core Ultra 5 235U, 12 cores, Intel vPro
Operating system
Windows 11 Pro 64-bit (x64)
Memory
16 GB or 32 GB LPDDR5x, soldered to the system board
Storage
512 GB M.2 NVMe SSD, replaceable
Graphics
Intel Graphics, integrated. Up to three external displays
Display
14.0 in. 1920 x 1200 IPS, 500 nits
USB-C ports
2 x Thunderbolt 4 (40 Gb/s), DisplayPort 2.1 source, HBR3, USB Power Delivery
Other ports
2 x USB-A 5 Gb/s, HDMI 2.1, audio
Wireless
Wi-Fi 7, Bluetooth 5.4, optional 5G
Battery
57 Wh, internal. No other size offered. Up to 15 hours*
Security
TPM 2.0, fingerprint reader, IR camera
Weight
1.39 kg (3.06 lb)
Durability
MIL-STD-810H tested
*Local 1080p video playback, 150 nits, wireless off.

--- page 2 of 5 ---
Manufacturer data sheets, collected by Desktop Engineering, 9 February 2026
Page 2
Tessaro Air 14
All-day battery. Instant wake. The apps you already use.
Item
Specification
Processor
Qualcomm Snapdragon X Plus X1P-42-100, 8 cores
Operating system
Windows 11 Pro for Arm-based PCs (Arm64)
Application support
Runs existing x86 and x64 Windows apps with built-in emulation
Memory
16 GB or 32 GB LPDDR5x, soldered to the system board
Storage
512 GB M.2 NVMe SSD, replaceable
Graphics
Qualcomm Adreno, integrated. Up to three external displays
Display
14.0 in. 1920 x 1200 IPS, 500 nits
USB-C ports
2 x USB4 (40 Gb/s), DisplayPort 1.4, HBR3, USB Power Delivery
Other ports
1 x USB-A 5 Gb/s, audio
Wireless
Wi-Fi 7, Bluetooth 5.4, optional 5G
Battery
54 Wh, internal. Up to 27 hours*
Security
TPM 2.0 (Microsoft Pluton), fingerprint reader, IR camera
Weight
1.22 kg (2.69 lb)
Durability
MIL-STD-810H tested
*Local 1080p video playback, 150 nits, wireless off.

--- page 3 of 5 ---
Manufacturer data sheets, collected by Desktop Engineering, 9 February 2026
Page 3
Brightmoor 1440A
Built to be serviced. Priced to deploy.
Item
Specification
Processor
AMD Ryzen 5 PRO 220, 6 cores
Operating system
Windows 11 Pro 64-bit (x64)
Memory
2 x SODIMM slots, DDR5-5600, up to 64 GB. Bottom cover removes with five captive
screws
Storage
512 GB M.2 NVMe SSD, replaceable
Graphics
AMD Radeon 740M, integrated, uses system memory. Up to three external displays
Display
14.0 in. 1920 x 1200 IPS, 500 nits
USB-C ports
2 x USB 3.2 Gen 2 (10 Gb/s), DisplayPort 1.4 Alternate Mode, HBR3, USB Power Delivery
Other ports
2 x USB-A 5 Gb/s, HDMI 2.1, RJ-45, audio
Wireless
Wi-Fi 6E, Bluetooth 5.3, optional 5G
Battery
47 Wh or 70 Wh, internal. Up to 13 hours (47 Wh) or 19 hours (70 Wh)*. The 70 Wh battery
adds 0.15 kg
Security
TPM 2.0 (Microsoft Pluton), fingerprint reader, IR camera
Weight
1.51 kg (3.33 lb) with 47 Wh
Durability
MIL-STD-810H tested
*Local 1080p video playback, 150 nits, wireless off.

--- page 4 of 5 ---
Manufacturer data sheets, collected by Desktop Engineering, 9 February 2026
Page 4
Corvane TB4 Dock 300
One cable. Every screen.
Item
Specification
Host connection
Thunderbolt 4, 40 Gb/s
Host requirement
Laptop with a Thunderbolt 4 or USB4 40 Gb/s port. Not for use with USB 3.2 hosts
Video outputs
2 x DisplayPort 1.4, 1 x HDMI 2.1
Display support
Three displays at 2560 x 1440 60 Hz, or two at 3840 x 2160 60 Hz
Data
4 x USB-A, 1 x USB-C, 2.5 Gb Ethernet, audio
Power to host
96 W
Driver
None required for video
Anselm U-Dock 10
The universal dock. Connect up to three displays.
Item
Specification
Host connection
USB-C. USB 3.2 Gen 2 data and DisplayPort 1.4 Alternate Mode together, DisplayPort pin
assignment D
DisplayPort link
Up to HBR3 (8.1 Gb/s per lane). No Display Stream Compression
Video outputs
2 x DisplayPort 1.4, 1 x HDMI 2.0, through internal MST hub
Display support
Up to three displays. Resolution and refresh rate depend on the host and on total display
bandwidth
Data
4 x USB-A, 1 x USB-C, Gigabit Ethernet, audio
Power to host
90 W
Driver
None required for video

--- page 5 of 5 ---
Manufacturer data sheets, collected by Desktop Engineering, 9 February 2026
Page 5
Anselm U-Dock 5 (2022, discontinued)
USB-C docking for the modern desk.
Item
Specification
Host connection
USB-C. USB 3.2 Gen 1 data and DisplayPort 1.2 Alternate Mode together, DisplayPort pin
assignment D
DisplayPort link
Up to HBR2 (5.4 Gb/s per lane). No Display Stream Compression
Video outputs
2 x DisplayPort 1.2, 1 x HDMI 1.4, through internal MST hub
Display support
Multiple displays. Resolution and refresh rate depend on the host and on total display
bandwidth
Data
3 x USB-A, Gigabit Ethernet, audio
Power to host
65 W
Driver
None required for video
Sheet retained by Desktop Engineering for docks already in service.
```

## Quotation\_BCT-26-0318.pdf

[Open the file](inputs/Quotation_BCT-26-0318.pdf) · PDF, 4 KB

```
--- page 1 of 2 ---
Quotation BCT-26-0318
Page 1
Buffalo Creek Technology Supply, LLC
2214 Battleground Commerce Court, Suite 110, Greensboro, NC 27408
Quotation BCT-26-0318
Date
11 February 2026
Valid through
13 March 2026
For
Deep River Motor Lines, Inc., attention Kayla Sullivan, Procurement
Basis
Unit prices, for any mix totalling 350 laptops or more. Sales tax and freight extra.
Laptops. All base units: 14 in. display, 512 GB SSD, 36-month coverage, 65 W USB-C
adapter
Part
Description
Unit price
COR-L14G5-16
Corvane L14 G5, Intel Core Ultra 5 235U, 16 GB, 57 Wh
$1,298.00
COR-M32
Memory 32 GB in place of 16 GB (factory only)
+ $164.00
COR-WW
5G cellular module
+ $118.00
COR-C48
Coverage extended from 36 to 48 months
+ $62.00
TES-A14-16
Tessaro Air 14, Snapdragon X Plus X1P-42-100, 16 GB, 54 Wh
$1,189.00
TES-M32
Memory 32 GB in place of 16 GB (factory only)
+ $170.00
TES-WW
5G cellular module
+ $110.00
TES-C48
Coverage extended from 36 to 48 months
+ $66.00
BRM-1440A-16
Brightmoor 1440A, AMD Ryzen 5 PRO 220, 1 x 16 GB, 47 Wh
$1,049.00
BRM-M2X8
Memory 2 x 8 GB in place of 1 x 16 GB
+ $9.00
BRM-M2X16
Memory 2 x 16 GB in place of 1 x 16 GB
+ $118.00
BRM-B70
Battery 70 Wh in place of 47 Wh (factory only)
+ $46.00
BRM-WW
5G cellular module
+ $122.00
BRM-C48
Coverage extended from 36 to 48 months
+ $58.00
Docks
Part
Description
Unit price
COR-TB300
Corvane TB4 Dock 300
$229.00
ANS-UD10
Anselm U-Dock 10
$139.00
Availability, from receipt of order
Item
Delivery
Corvane L14 G5, 16 GB
5 weeks
Corvane L14 G5, 32 GB
10 weeks, built to order
Tessaro Air 14, any configuration
4 weeks
Brightmoor 1440A, 47 Wh battery, any memory, with or without cellular
4 weeks
Brightmoor 1440A, 70 Wh battery
8 weeks, built to order

--- page 2 of 2 ---
Quotation BCT-26-0318
Page 2
Item
Delivery
Corvane TB4 Dock 300
6 weeks
Anselm U-Dock 10
2 weeks
Deliveries arrive complete at the Greensboro terminal on the dates above. Partial orders may be placed against
this quotation until it expires. Built-to-order units cannot be cancelled or returned after five working days. Batteries
are covered for 12 months against defects; loss of capacity with use is not a defect.
```

## Seat\_Schedule.xlsx

[Open the file](inputs/Seat_Schedule.xlsx) · Excel workbook, 30 KB

**Sheet: Seat Schedule**

| Deep River Motor Lines, Inc. - Seat Schedule, Lease CEF-2207-118 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One line per leased laptop. Desk survey completed 2025-12-19; battery scan 2026-01-23. Maintained by Desktop Engineering. |   |   |   |   |   |   |   |   |   |   |   |   |
| Seat ID | Asset tag | Terminal | Department | Position | Seat status | Monitors on desk | Dock on desk | Dock condition | Peripherals (register ID) | Cellular line | Battery full-charge capacity, % of design | Remarks |
| S-001 | DR22005 | GSO | Administration | Accounting Analyst | Active | 2 x 27in QHD 2560x1440 60Hz | Anselm U-Dock 5 | Good | P-08 | N | 85 | Key user for TMS upgrade |
| S-002 | DR22008 | GSO | Administration | Accounting Analyst | Active | 2 x 27in QHD 2560x1440 60Hz | Anselm U-Dock 5 | Good | P-08 | N | 81 | Keyboard tray |
| S-003 | DR22014 | GSO | Administration | Accounting Analyst | Active | 2 x 27in QHD 2560x1440 60Hz | Anselm U-Dock 5 | Good | P-08 | N | 86 |   |
| S-004 | DR22019 | GSO | Administration | Accounting Analyst | Active | 2 x 27in QHD 2560x1440 60Hz | Anselm U-Dock 5 | Good | P-08 | N | 79 |   |
| S-005 | DR22020 | GSO | Administration | Accounting Analyst | Active | 2 x 27in QHD 2560x1440 60Hz | Anselm U-Dock 5 | Good | P-08 | N | 86 |   |
| S-006 | DR22021 | GSO | Administration | Accounting Analyst | Active | 2 x 27in QHD 2560x1440 60Hz | Anselm U-Dock 5 | Good | P-08 | N | 88 |   |
| S-007 | DR22022 | GSO | Administration | Accounting Analyst | Active | 2 x 27in QHD 2560x1440 60Hz | Anselm U-Dock 5 | Good | P-08 | N | 83 |   |
| S-008 | DR22026 | GSO | Administration | Accounting Analyst | Active | 2 x 27in QHD 2560x1440 60Hz | Anselm U-Dock 5 | Good | P-08 | N | 77 |   |
| S-009 | DR22027 | GSO | Administration | Accounting Analyst | Active | 2 x 27in QHD 2560x1440 60Hz | Anselm U-Dock 5 | Good | P-08 | N | 86 |   |
| S-010 | DR22030 | GSO | Administration | Department Director | Active | 1 x 27in QHD 2560x1440 60Hz | Anselm U-Dock 5 | Good | - | N | 93 | Key user for TMS upgrade |
| S-011 | DR22032 | GSO | Administration | Department Director | Active | 1 x 27in QHD 2560x1440 60Hz | Anselm U-Dock 5 | Good | - | N | 85 | Keyboard tray |
| S-012 | DR22033 | GSO | Administration | HR / Administrative Staff | Active | 2 x 24in FHD 1920x1080 60Hz | Anselm U-Dock 5 | Good | - | N | 90 |   |
| S-013 | DR22037 | GSO | Administration | HR / Administrative Staff | Active | 2 x 24in FHD 1920x1080 60Hz | Anselm U-Dock 5 | Good | - | N | 81 | Key user for TMS upgrade |
| S-014 | DR22045 | GSO | Administration | HR / Administrative Staff | Active | 2 x 24in FHD 1920x1080 60Hz | Anselm U-Dock 5 | Good | - | N | 85 | Key user for TMS upgrade |
| S-015 | DR22046 | GSO | Administration | HR / Administrative Staff | Active | 2 x 24in FHD 1920x1080 60Hz | Anselm U-Dock 5 | Good | - | N | 80 |   |
| S-016 | DR22052 | GSO | Administration | HR / Administrative Staff | Active | 2 x 24in FHD 1920x1080 60Hz | Anselm U-Dock 5 | Good | - | N | 82 |   |
| S-017 | DR22058 | GSO | Administration | HR / Administrative Staff | Active | 2 x 24in FHD 1920x1080 60Hz | Anselm U-Dock 5 | Good | - | N | 76 |   |
| S-018 | DR22060 | GSO | Administration | HR / Administrative Staff | Active | 2 x 24in FHD 1920x1080 60Hz | Anselm U-Dock 5 | Good | - | N | 80 |   |
| S-019 | DR22064 | GSO | Administration | HR / Administrative Staff | Returned | None | None |   | - | N |   | Unit returned to lessor early (hardware failure), RMA closed |
| S-020 | DR22066 | GSO | Administration | HR / Administrative Staff | Returned | None | None |   | - | N |   | Unit returned to lessor early (hardware failure), RMA closed |
| S-021 | DR22067 | GSO | Administration | HR / Administrative Staff | Returned | None | None |   | - | N |   | Unit returned to lessor early (hardware failure), RMA closed |
| S-022 | DR22069 | GSO | Administration | HR / Administrative Staff | Active | 2 x 24in FHD 1920x1080 60Hz | Anselm U-Dock 5 | Good | - | N | 88 |   |
| S-023 | DR22070 | GSO | Administration | HR / Administrative Staff | Active | 2 x 24in FHD 1920x1080 60Hz | Anselm U-Dock 5 | Good | - | N | 82 |   |
| S-024 | DR22071 | GSO | Administration | HR / Administrative Staff | Returned | None | None |   | - | N |   | Unit returned to lessor early (hardware failure), RMA closed |
| S-025 | DR22074 | GSO | Administration | HR / Administrative Staff | Active | 2 x 24in FHD 1920x1080 60Hz | Anselm U-Dock 5 | Good | - | N | 81 |   |
| S-026 | DR22075 | GSO | Administration | HR / Administrative Staff | Active | 2 x 24in FHD 1920x1080 60Hz | Anselm U-Dock 5 | Good | P-09 | N | 87 |   |
| S-027 | DR22078 | GSO | Administration | HR / Administrative Staff | Active | 2 x 24in FHD 1920x1080 60Hz | Anselm U-Dock 5 | Good | - | N | 84 | Monitor arm fitted 2025-11 |
| S-028 | DR22079 | GSO | Administration | HR / Administrative Staff | Active | 2 x 24in FHD 1920x1080 60Hz | Anselm U-Dock 5 | Good | P-09 | N | 85 |   |
| S-029 | DR22080 | GSO | Administration | HR / Administrative Staff | Active | 2 x 24in FHD 1920x1080 60Hz | Anselm U-Dock 5 | Good | - | N | 84 |   |
| S-030 | DR22081 | GSO | Administration | HR / Administrative Staff | Active | 2 x 24in FHD 1920x1080 60Hz | Anselm U-Dock 5 | Good | - | N | 88 | Keyboard tray |
| S-031 | DR22086 | GSO | Administration | Payroll Specialist | Active | 1 x 27in QHD 2560x1440 60Hz; 1 x 24in FHD 1920x1080 60Hz | Anselm U-Dock 5 | Failed - no video | P-08 | N | 83 |   |
| S-032 | DR22089 | GSO | Administration | Payroll Specialist | Active | 1 x 27in QHD 2560x1440 60Hz; 1 x 24in FHD 1920x1080 60Hz | Anselm U-Dock 5 | Good | P-08 | N | 84 |   |
| S-033 | DR22090 | GSO | Billing &amp; Rating | Billing Specialist | Active | 2 x 27in QHD 2560x1440 60Hz | Anselm U-Dock 5 | Good | - | N | 72 |   |
| S-034 | DR22092 | GSO | Billing &amp; Rating | Billing Specialist | Active | 2 x 27in QHD 2560x1440 60Hz | Anselm U-Dock 5 | Good | - | N | 79 |   |
| S-035 | DR22094 | GSO | Billing &amp; Rating | Billing Specialist | Active | 2 x 27in QHD 2560x1440 60Hz | Anselm U-Dock 5 | Good | - | N | 77 | Left-hand mouse |
| S-036 | DR22100 | GSO | Billing &amp; Rating | Billing Specialist | Active | 2 x 27in QHD 2560x1440 60Hz | Anselm U-Dock 5 | Good | - | N | 86 | Monitor arm fitted 2025-11 |
| S-037 | DR22101 | GSO | Billing &amp; Rating | Billing Specialist | Active | 2 x 27in QHD 2560x1440 60Hz | Anselm U-Dock 5 | Good | P-11 | N | 85 |   |
| S-038 | DR22102 | GSO | Billing &amp; Rating | Billing Specialist | Active | 2 x 27in QHD 2560x1440 60Hz | Anselm U-Dock 5 | Good | P-11 | N | 80 |   |
| S-039 | DR22103 | GSO | Billing &amp; Rating | Billing Specialist | Active | 2 x 27in QHD 2560x1440 60Hz | Anselm U-Dock 5 | Good | P-11 | N | 82 |   |
| S-040 | DR22105 | GSO | Billing &amp; Rating | Billing Specialist | Active | 2 x 27in QHD 2560x1440 60Hz | Anselm U-Dock 5 | Good | - | N | 80 |   |
| S-041 | DR22108 | GSO | Billing &amp; Rating | Billing Specialist | Active | 2 x 27in QHD 2560x1440 60Hz | Anselm U-Dock 5 | Good | - | N | 81 |   |
| S-042 | DR22114 | GSO | Billing &amp; Rating | Billing Specialist | Active | 2 x 27in QHD 2560x1440 60Hz | Anselm U-Dock 5 | Good | - | N | 82 |   |
| S-043 | DR22115 | GSO | Billing &amp; Rating | Billing Specialist | Active | 2 x 27in QHD 2560x1440 60Hz | Anselm U-Dock 5 | Good | - | N | 79 |   |
| S-044 | DR22118 | GSO | Billing &amp; Rating | Billing Specialist | Active | 2 x 27in QHD 2560x1440 60Hz | (assigned, not found) | Missing | - | N | 79 |   |
| S-045 | DR22123 | GSO | Billing &amp; Rating | Billing Specialist | Active | 2 x 27in QHD 2560x1440 60Hz | Anselm U-Dock 5 | Good | - | N | 85 |   |
| S-046 | DR22130 | GSO | Billing &amp; Rating | Billing Specialist | Active | 2 x 27in QHD 2560x1440 60Hz | Anselm U-Dock 5 | Good | - | N | 82 |   |
| S-047 | DR22131 | GSO | Billing &amp; Rating | Billing Specialist | Active | 2 x 27in QHD 2560x1440 60Hz | Anselm U-Dock 5 | Good | - | N | 85 |   |
| S-048 | DR22134 | GSO | Billing &amp; Rating | Billing Specialist | Active | 2 x 27in QHD 2560x1440 60Hz | Anselm U-Dock 5 | Good | - | N | 83 |   |
| S-049 | DR22135 | GSO | Billing &amp; Rating | Billing Specialist | Closed | 2 x 27in QHD 2560x1440 60Hz | None |   | - | N | 80 | Position eliminated 2025-09; unit in IT cage for return |
| S-050 | DR22136 | GSO | Billing &amp; Rating | Billing Specialist | Active | 2 x 27in QHD 2560x1440 60Hz | Anselm U-Dock 5 | Failed - no video | - | N | 81 |   |
| S-051 | DR22140 | GSO | Billing &amp; Rating | Billing Specialist | Active | 2 x 27in QHD 2560x1440 60Hz | (assigned, not found) | Missing | - | N | 82 |   |
| S-052 | DR22144 | GSO | Billing &amp; Rating | Billing Specialist | Active | 2 x 27in QHD 2560x1440 60Hz | Anselm U-Dock 5 | Good | P-11 | N | 74 |   |
| S-053 | DR22147 | GSO | Billing &amp; Rating | Billing Specialist | Active | 2 x 27in QHD 2560x1440 60Hz | Anselm U-Dock 5 | Good | P-11 | N | 82 |   |
| S-054 | DR22154 | GSO | Billing &amp; Rating | Billing Specialist | Active | 2 x 27in QHD 2560x1440 60Hz | Anselm U-Dock 5 | Good | - | N | 80 | Monitor arm fitted 2025-11 |
| S-055 | DR22162 | GSO | Billing &amp; Rating | Billing Specialist | Active | 2 x 27in QHD 2560x1440 60Hz | Anselm U-Dock 5 | Good | - | N | 78 |   |
| S-056 | DR22163 | GSO | Billing &amp; Rating | Billing Specialist | Active | 2 x 27in QHD 2560x1440 60Hz | Anselm U-Dock 5 | Good | - | N | 75 |   |
| S-057 | DR22164 | GSO | Billing &amp; Rating | Billing Specialist | Active | 2 x 27in QHD 2560x1440 60Hz | Anselm U-Dock 5 | Good | P-11 | N | 83 |   |

… (341 more rows in the original file)

**Sheet: Notes**

- Notes to the Seat Schedule
- Seat status: Active = position is filled or approved and needs a laptop. Closed = no replacement laptop needed; the leased unit still has to go back. Returned = unit already with the lessor.
- Monitors on desk: as installed after the November 2025 monitor refresh. Company-owned; they stay. "None" = no desk set-up at this seat.
- Dock on desk: Anselm U-Dock 5 units were bought outright in 2022 and are not part of the lease. Condition is as found at the December desk survey.
- Peripherals: register IDs refer to the Application and Peripheral Register.
- Battery: full-charge capacity reported by the laptop divided by design capacity. All units are original batteries placed in service in July 2022.
- Terminal codes: GSO is headquarters and the Greensboro terminal.
