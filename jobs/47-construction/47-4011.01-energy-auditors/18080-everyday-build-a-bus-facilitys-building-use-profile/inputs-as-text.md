# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BAS\_schedule\_report\_MIR-B1.pdf

[Open the file](inputs/BAS_schedule_report_MIR-B1.pdf) · PDF, 4 KB

```
MIR-B1 schedule report, 06/01/2026
Page 1
BAS Schedule and Setpoint Report
Site: MIR-B1, Operations and Maintenance Building. Printed 06/01/2026 10:42 by B. Stewart. Last schedule edit
05/12/2025.
Weekly schedule, occupied mode
Times are local clock. Any time not listed is unoccupied mode.
Unit
Zone
Mon to Thu
Fri
Sat
Sun
Holiday
Holiday
calendar
RTU-1
A Admin
05:00-19:00
05:00-19:00
07:00-13:00
Off
Off
HOL-ADMIN
RTU-2
T Training
06:00-22:00
06:00-22:00
07:00-17:00
Off
Off
HOL-ADMIN
RTU-3
D Dispatch
00:00-24:00
00:00-24:00
00:00-24:00
00:00-24:00
00:00-24:00
None
UH-1 to 8,
EF-1 to 4
M Bays
00:00-24:00
00:00-23:00
06:00-23:00
06:00-15:00,
21:00-24:00
06:00-15:00,
21:00-24:00
HOL-SERVICE
RTU-4
P Parts
00:00-24:00
00:00-24:00
06:00-23:00
06:00-15:00
06:00-15:00
HOL-SERVICE
Setpoints (deg F)
Unit
Occupied heating
Occupied cooling
Unoccupied heating
Unoccupied cooling
RTU-1
70
75
60
85
RTU-2
70
75
60
85
RTU-3
70
74
70
74
UH-1 to 8
62
No cooling
50
No cooling
RTU-4
68
76
60
85
Holiday calendars, 06/01/2025 to 05/31/2026
On a listed date the Holiday column replaces that day's weekly schedule.
HOL-ADMIN
HOL-SERVICE
Thu 06/19/2025
Fri 07/04/2025
Fri 07/04/2025
Mon 09/01/2025
Mon 09/01/2025
Thu 11/27/2025
Tue 11/11/2025
Thu 12/25/2025
Thu 11/27/2025
Thu 01/01/2026
Fri 11/28/2025
Mon 05/25/2026
Thu 12/25/2025
Fri 12/26/2025
Thu 01/01/2026
Mon 01/19/2026
Mon 02/16/2026
Mon 05/25/2026
```

## EP-07\_use\_profile\_conventions\_rev3.pdf

[Open the file](inputs/EP-07_use_profile_conventions_rev3.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
EP-07 rev 3
Page 1
Use Profiles and Space Needs: Working Conventions
Cuyamaca Transit District, Facilities Engineering, Energy Program. EP-07, revision 3, February 2026. Y. Parker
1. Period and day types
Profiles cover twelve full months. Every date gets one day type per zone from the operating calendar.
Zones
Day types
A Admin
Open weekday; Saturday; Sunday/closed
T Training
Class day; weekday without class; Saturday; Sunday/closed
D, M, P, W
Weekday service; Saturday service; Sunday/holiday service
A day the admin offices are closed counts as Sunday/closed for A and T whatever buses are running. For the other
zones the day type is the level of service operated that day, whatever the day of the week.
2. Hourly profiles
One 24-hour profile per zone and day type, being the mean of all logged days of that type. Occupancy is average
persons. Lighting is fraction of the hour on. Use complete days only. Where a lighting group has more than one
logger, average the loggers with equal weight. Groups without a logger that are marked always on run at 1.0.
Profiles from the logging period stand for the whole year unless the site tells us otherwise.
An hour is occupied for a day type when its average persons are at least 10% of the highest hourly average that
zone reaches on any day type.
3. Lighting and equipment
Lighting kWh = connected kW x fraction on, summed over the hours and days. Report lights-on hours per zone as
full-load hours of the switched groups: kWh divided by connected kW, with the always-on egress groups left out of
both.
Photocell lighting runs sunset to sunrise. Use the mid-month times below for every day of the month (San Diego,
local clock).
Month
Jan
Feb
Mar
Apr
May
Jun
Sunrise
06:51
06:32
07:00
06:19
05:49
05:39
Sunset
17:04
17:33
18:56
19:18
19:40
19:58
Month
Jul
Aug
Sep
Oct
Nov
Dec
Sunrise
05:51
06:12
06:32
06:52
06:19
06:44
Sunset
19:58
19:35
18:56
18:16
16:48
16:44
Equipment kWh uses the panel readings: the occupied figure in occupied hours, the unoccupied figure in all others.
4. Heating and cooling
Work hour by hour against the site outdoor temperature trend, each zone by itself. HVAC mode (occupied or
unoccupied) and setpoints come from the BAS schedule for that date and hour, since that is what the zone is asked
to hold. People and lights come from the day-type profile.
K = UA + 1.08 x cfm, with outside air cfm in occupied mode and infiltration cfm in unoccupied mode
G = people + lights + equipment + solar, in Btu/h
Heating need = K x (heating setpoint - outdoor temp) - G, not less than zero
Cooling need = K x (outdoor temp - cooling setpoint) + G, not less than zero
Sensible heat only, no thermal mass, no transfer between zones. All interior lighting, egress included, counts as
heat to its zone at 3,412 Btu/kWh. Equipment heat is the kW for that hour times the share released to the zone.
Spread daily solar evenly over the nine hours from 08:00 to 17:00.

--- page 2 of 2 ---
EP-07 rev 3
Page 2
Zone
A
T
D
M
P
Sensible heat per person (Btu/h)
250
250
250
375
275
These are needs at the space. Do not apply equipment efficiency, fan energy or economizer credit; those belong to
the system side. Hot water and bus washing water are tracked separately.
5. Units
Lighting and equipment in kWh. Heating in MMBtu and therms (10 therms per MMBtu). Cooling in MMBtu and
ton-hours (12,000 Btu). Keep full precision in the sheets and round for display.
```

## MIR-B1\_light\_loggers\_2026-04-27\_to\_05-31.csv

[Open the file](inputs/MIR-B1_light_loggers_2026-04-27_to_05-31.csv) · CSV table, 153 KB

| Plot Title: MIR-B1 lighting on/off, state-change records, loggers LL-01 to LL-21 merged |   |   |   |
|---|---|---|---|
| # | Logger | Date Time, GMT-07:00 | Light (1=On 0=Off) |
| 1 | LL-01 | 04/27/26 12:00:00 AM | 0 |
| 2 | LL-01 | 04/27/26 06:42:48 AM | 1 |
| 3 | LL-01 | 04/27/26 08:24:33 PM | 0 |
| 4 | LL-01 | 04/28/26 06:39:23 AM | 1 |
| 5 | LL-01 | 04/28/26 08:20:55 PM | 0 |
| 6 | LL-01 | 04/29/26 06:16:18 AM | 1 |
| 7 | LL-01 | 04/29/26 08:19:43 PM | 0 |
| 8 | LL-01 | 04/30/26 06:12:41 AM | 1 |
| 9 | LL-01 | 04/30/26 08:26:30 PM | 0 |
| 10 | LL-01 | 05/01/26 06:14:29 AM | 1 |
| 11 | LL-01 | 05/01/26 08:22:12 PM | 0 |
| 12 | LL-01 | 05/04/26 06:21:48 AM | 1 |
| 13 | LL-01 | 05/04/26 08:17:36 PM | 0 |
| 14 | LL-01 | 05/05/26 06:39:04 AM | 1 |
| 15 | LL-01 | 05/05/26 08:16:30 PM | 0 |
| 16 | LL-01 | 05/06/26 06:35:41 AM | 1 |
| 17 | LL-01 | 05/06/26 08:13:07 PM | 0 |
| 18 | LL-01 | 05/07/26 06:31:32 AM | 1 |
| 19 | LL-01 | 05/07/26 08:18:26 PM | 0 |
| 20 | LL-01 | 05/08/26 06:36:19 AM | 1 |
| 21 | LL-01 | 05/08/26 08:27:20 PM | 0 |
| 22 | LL-01 | 05/09/26 08:03:13 AM | 1 |
| 23 | LL-01 | 05/09/26 11:37:57 AM | 0 |
| 24 | LL-01 | 05/11/26 06:04:23 AM | 1 |
| 25 | LL-01 | 05/11/26 08:28:52 PM | 0 |
| 26 | LL-01 | 05/12/26 06:42:39 AM | 1 |
| 27 | LL-01 | 05/12/26 08:22:34 PM | 0 |
| 28 | LL-01 | 05/13/26 06:30:02 AM | 1 |
| 29 | LL-01 | 05/13/26 08:03:13 PM | 0 |
| 30 | LL-01 | 05/14/26 06:15:16 AM | 1 |
| 31 | LL-01 | 05/14/26 08:25:53 PM | 0 |
| 32 | LL-01 | 05/15/26 06:24:00 AM | 1 |
| 33 | LL-01 | 05/15/26 08:39:40 PM | 0 |
| 34 | LL-01 | 05/16/26 07:59:04 AM | 1 |
| 35 | LL-01 | 05/16/26 11:29:54 AM | 0 |
| 36 | LL-01 | 05/18/26 06:35:27 AM | 1 |
| 37 | LL-01 | 05/18/26 08:43:08 PM | 0 |
| 38 | LL-01 | 05/19/26 06:12:32 AM | 1 |
| 39 | LL-01 | 05/19/26 08:17:19 PM | 0 |
| 40 | LL-01 | 05/20/26 06:36:56 AM | 1 |
| 41 | LL-01 | 05/20/26 08:19:42 PM | 0 |
| 42 | LL-01 | 05/21/26 06:30:49 AM | 1 |
| 43 | LL-01 | 05/21/26 08:22:39 PM | 0 |
| 44 | LL-01 | 05/22/26 06:33:54 AM | 1 |
| 45 | LL-01 | 05/22/26 08:38:32 PM | 0 |
| 46 | LL-01 | 05/23/26 08:10:27 AM | 1 |
| 47 | LL-01 | 05/23/26 11:38:56 AM | 0 |
| 48 | LL-01 | 05/26/26 06:22:17 AM | 1 |
| 49 | LL-01 | 05/26/26 08:15:34 PM | 0 |
| 50 | LL-01 | 05/27/26 06:39:00 AM | 1 |
| 51 | LL-01 | 05/27/26 08:28:22 PM | 0 |
| 52 | LL-01 | 05/28/26 06:19:26 AM | 1 |
| 53 | LL-01 | 05/28/26 08:30:02 PM | 0 |
| 54 | LL-01 | 05/29/26 06:29:46 AM | 1 |
| 55 | LL-01 | 05/29/26 08:30:42 PM | 0 |
| 56 | LL-01 | 05/30/26 08:11:24 AM | 1 |
| 57 | LL-01 | 05/30/26 11:30:46 AM | 0 |
| 58 | LL-01 | 06/01/26 12:00:00 AM | End Of File |

… (4,439 more rows in the original file)

## MIR-B1\_takeoff.xlsx

[Open the file](inputs/MIR-B1_takeoff.xlsx) · Excel workbook, 13 KB

**Sheet: Zones**

| MIR-B1 Operations and Maintenance Building, Miramar Division: zones |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Takeoff from as-builts (rev. 2009) and walk of 04/24/2026. K. Li |   |   |   |   |   |   |   |
| UA = walls, roof, glass, doors and slab edge together. Outside air = total for the zone when its unit is in occupied mode (bays: make-up for exhaust fans). |   |   |   |   |   |   |   |
| Infiltration applies when the unit is in unoccupied mode. |   |   |   |   |   |   |   |
| Zone | Name | Level | Floor area (sf) | UA (Btu/h-F) | Outside air, occupied mode (cfm) | Infiltration, unoccupied mode (cfm) | HVAC unit |
| A | Admin offices | 2nd | 8240 | 1480 | 980 | 210 | RTU-1 |
| T | Training and conference | 2nd | 3120 | 610 | 720 | 90 | RTU-2 |
| D | Dispatch and ready room | 1st | 3960 | 720 | 650 | 160 | RTU-3 |
| M | Maintenance bays | 1st / high bay | 30400 | 8650 | 12200 | 3400 | UH-1 to UH-8, EF-1 to EF-4 |
| P | Parts and shop offices | 1st | 4780 | 960 | 520 | 240 | RTU-4 |
| W | Fuel and wash lanes | Grade, open-sided | 7560 | n/a | n/a | n/a | None (unconditioned) |
| Y | Yard | Exterior | n/a | n/a | n/a | n/a | None |

**Sheet: Lighting**

| MIR-B1 Operations and Maintenance Building, Miramar Division: lighting schedule |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Input watts include ballast or driver. Connected load = operating quantity x input watts; the rest are dead or delamped. |   |   |   |   |   |   |   |   |
| Group | Zone | Area served | Fixture | Control | Qty installed | Qty operating | Input W each | Loggers |
| A1 | A | Open office | 2x4 LED troffer | Wall switch | 68 | 66 | 38 | LL-01, LL-02 |
| A2 | A | Private offices | 2x2 LED troffer | Wall occupancy sensor | 36 | 36 | 29 | LL-03, LL-04, LL-05 |
| A3 | A | Corridor, lobby, restrooms | 6 in. LED downlight | Lighting panel time clock | 42 | 41 | 17 | LL-06 |
| A4 | A | Egress and exit | LED troffer on emergency circuit | None, always on | 9 | 9 | 38 | none |
| T1 | T | Classrooms 201 and 202 | 2x4 fluorescent, 3-lamp F32T8, electronic ballast | Wall switch | 36 | 34 | 88 | LL-07, LL-08 |
| T2 | T | Conference room 205 | 2x2 LED troffer | Wall occupancy sensor | 12 | 12 | 29 | LL-09 |
| D1 | D | Dispatch floor | 2x4 LED troffer, dimmed to fixed level | Wall switch | 18 | 18 | 24 | LL-10 |
| D2 | D | Ready room, lockers, corridor | 2x4 fluorescent, 2-lamp F32T8, electronic ballast | Wall switch | 44 | 43 | 59 | LL-11 |
| M1 | M | Bays 1 to 10, high bay | LED high bay | Contactor, switched at foreman office | 80 | 80 | 165 | LL-12, LL-13 |
| M2 | M | Bays 11 to 16, high bay | Fluorescent high bay, 6-lamp F54T5HO | Contactor, switched at bay 11 | 36 | 33 | 351 | LL-14 |
| M3 | M | Pits and under-lift task | Vapor-tight, 2-lamp F32T8 | Local switch | 48 | 45 | 59 | LL-15, LL-16 |
| M4 | M | Night and egress | LED vapor-tight on emergency circuit | None, always on | 14 | 14 | 42 | none |
| P1 | P | Parts storeroom aisles | 4 ft strip, 2-lamp F32T8 | Wall switch | 52 | 50 | 59 | LL-17 |
| P2 | P | Shop offices | 2x4 LED troffer | Wall switch | 16 | 16 | 38 | LL-18 |
| W1 | W | Fuel lane canopy | LED canopy | Wall switch, hostler booth | 24 | 24 | 96 | LL-19 |
| W2 | W | Wash lane | LED vapor-tight | Wall switch, wash control panel | 20 | 19 | 62 | LL-20 |
| Y1 | Y | Bus yard poles | LED area light, 30 ft pole | Photocell | 34 | 34 | 188 | LL-21 |
| Y2 | Y | Building wall packs | LED wall pack | Photocell (same relay as Y1) | 22 | 21 | 45 | none |

**Sheet: Loggers**

| MIR-B1 Operations and Maintenance Building, Miramar Division: logger deployment |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Light on/off state loggers. Delayed start 04/27/2026 00:00, all pulled 06/01/2026. |   |   |   |   |   |   |
| Logger | Serial | Lighting group | Location | Start | Stop | Remarks |
| LL-01 | 21407731 | A1 | Open office, north row | 04/27/2026 00:00 | 06/01/2026 00:00 |   |
| LL-02 | 21407732 | A1 | Open office, south row | 04/27/2026 00:00 | 06/01/2026 00:00 |   |
| LL-03 | 21407735 | A2 | Office 212 | 04/27/2026 00:00 | 06/01/2026 00:00 |   |
| LL-04 | 21407738 | A2 | Office 215 | 04/27/2026 00:00 | 06/01/2026 00:00 |   |
| LL-05 | 21407740 | A2 | Office 219 | 04/27/2026 00:00 | 06/01/2026 00:00 |   |
| LL-06 | 21407744 | A3 | Main corridor | 04/27/2026 00:00 | 06/01/2026 00:00 |   |
| LL-07 | 21407745 | T1 | Classroom 201 | 04/27/2026 00:00 | 06/01/2026 00:00 |   |
| LL-08 | 21407751 | T1 | Classroom 202 | 04/27/2026 00:00 | 06/01/2026 00:00 |   |
| LL-09 | 21407752 | T2 | Conference room 205 | 04/27/2026 00:00 | 06/01/2026 00:00 |   |
| LL-10 | 21407760 | D1 | Above console 2 | 04/27/2026 00:00 | 06/01/2026 00:00 | On the whole period, confirmed with dispatch. |
| LL-11 | 21407763 | D2 | Ready room | 04/27/2026 00:00 | 06/01/2026 00:00 |   |
| LL-12 | 21407766 | M1 | Bay 3 | 04/27/2026 00:00 | 06/01/2026 00:00 |   |
| LL-13 | 21407767 | M1 | Bay 8 | 04/27/2026 00:00 | 06/01/2026 00:00 |   |
| LL-14 | 21407771 | M2 | Bay 13 | 04/27/2026 00:00 | 06/01/2026 00:00 |   |
| LL-15 | 21407775 | M3 | Pit 2 | 04/27/2026 00:00 | 06/01/2026 00:00 |   |
| LL-16 | 21407778 | M3 | Pit 5 | 04/27/2026 00:00 | 05/17/2026 03:12 | Battery quit early. Data good up to the stop. |
| LL-17 | 21407781 | P1 | Aisle C | 04/27/2026 00:00 | 06/01/2026 00:00 |   |
| LL-18 | 21407786 | P2 | Foreman office | 04/27/2026 00:00 | 06/01/2026 00:00 |   |
| LL-19 | 21407790 | W1 | Fuel island 1 | 04/27/2026 00:00 | 06/01/2026 00:00 |   |
| LL-20 | 21407792 | W2 | Wash lane, entry end | 04/27/2026 00:00 | 06/01/2026 00:00 |   |
| LL-21 | 21407793 | Y1 | Pole 6 | 04/27/2026 00:00 | 06/01/2026 00:00 |   |

**Sheet: Equipment**

| MIR-B1 Operations and Maintenance Building, Miramar Division: plug and process load |   |   |   |   |
|---|---|---|---|---|
| Average kW from clamp-on readings at zone panels, week of 05/11/2026. Lighting, HVAC fans and bus charging are not in these figures. |   |   |   |   |
| Compressor sits in the outdoor enclosure and most tool energy leaves with the exhaust, hence the bay heat share. |   |   |   |   |
| Zone | What it covers | Occupied hours (avg kW) | Unoccupied hours (avg kW) | Share released to zone as heat |
| A | Office plug load, copiers, server closet | 5.6 | 2.1 | 1 |
| T | AV, trainee laptops, break counter | 1.9 | 0.4 | 1 |
| D | Dispatch consoles, radio and video racks, vending | 7.4 | 6.2 | 1 |
| M | Air compressor, lifts, shop tools, chargers | 21.5 | 5.2 | 0.4 |
| P | Shop terminals, vertical carousel, parts cooler | 2.3 | 0.9 | 1 |
| W | Fuel pumps, wash system, vacuum | 18.6 | 1.2 | 0 |

**Sheet: Solar**

| MIR-B1 Operations and Maintenance Building, Miramar Division: solar heat gain |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Average-day solar gain to the space, kBtu per day, glass and skylights with shading included. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Zone | Name | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |
| A | Admin offices | 205 | 220 | 235 | 240 | 225 | 220 | 245 | 255 | 260 | 245 | 220 | 200 |
| T | Training and conference | 62 | 74 | 90 | 104 | 108 | 110 | 114 | 110 | 98 | 80 | 66 | 58 |
| D | Dispatch and ready room | 70 | 74 | 78 | 78 | 74 | 72 | 78 | 82 | 86 | 82 | 74 | 68 |
| M | Maintenance bays | 610 | 790 | 1040 | 1260 | 1340 | 1390 | 1430 | 1320 | 1120 | 880 | 670 | 560 |
| P | Parts and shop offices | 38 | 44 | 52 | 58 | 58 | 58 | 61 | 60 | 56 | 48 | 40 | 36 |

## MIR-B1\_zone\_headcount\_2026-04-27\_to\_05-31.csv

[Open the file](inputs/MIR-B1_zone_headcount_2026-04-27_to_05-31.csv) · CSV table, 37 KB

| Access control muster report - average persons in partition, by hour (hour beginning) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Site: MIR-B1 | Run by: C. Gibson, Security | Run: 06/01/2026 09:14 |   |   |   |   |   |   |
| Date | Day | Hour | P21 ADMIN OFC 2F | P22 TRAINING 2F | P11 DISPATCH/READY RM | P12 MAINT BAYS | P13 PARTS/SHOP OFC | P14 FUEL-WASH |
| 04/27/2026 | Mon | 0 | 0.0 | 0.0 | 5.0 | 14.0 | 2.0 | 0.3 |
| 04/27/2026 | Mon | 1 | 0.0 | 0.0 | 3.0 | 14.0 | 2.0 | 0.0 |
| 04/27/2026 | Mon | 2 | 0.0 | 0.0 | 3.0 | 14.0 | 2.0 | 0.0 |
| 04/27/2026 | Mon | 3 | 0.0 | 0.0 | 7.0 | 14.0 | 2.0 | 0.0 |
| 04/27/2026 | Mon | 4 | 0.0 | 0.0 | 13.0 | 14.0 | 2.0 | 0.0 |
| 04/27/2026 | Mon | 5 | 0.0 | 0.0 | 18.0 | 14.7 | 2.0 | 0.0 |
| 04/27/2026 | Mon | 6 | 0.9 | 0.0 | 17.0 | 28.9 | 6.8 | 0.0 |
| 04/27/2026 | Mon | 7 | 14.9 | 0.0 | 9.0 | 21.0 | 7.3 | 0.0 |
| 04/27/2026 | Mon | 8 | 30.9 | 1.5 | 7.0 | 21.0 | 8.0 | 0.0 |
| 04/27/2026 | Mon | 9 | 32.0 | 9.0 | 9.0 | 21.0 | 8.0 | 2.7 |
| 04/27/2026 | Mon | 10 | 32.0 | 9.0 | 12.0 | 21.0 | 8.0 | 3.0 |
| 04/27/2026 | Mon | 11 | 30.5 | 6.6 | 13.0 | 21.0 | 8.0 | 0.4 |
| 04/27/2026 | Mon | 12 | 17.8 | 0.0 | 14.0 | 21.0 | 8.0 | 0.0 |
| 04/27/2026 | Mon | 13 | 31.8 | 7.9 | 15.0 | 22.7 | 8.0 | 0.0 |
| 04/27/2026 | Mon | 14 | 32.0 | 8.0 | 16.0 | 36.9 | 9.0 | 0.0 |
| 04/27/2026 | Mon | 15 | 31.9 | 0.1 | 12.0 | 26.0 | 5.9 | 0.0 |
| 04/27/2026 | Mon | 16 | 25.6 | 0.0 | 9.0 | 26.0 | 4.0 | 0.5 |
| 04/27/2026 | Mon | 17 | 6.0 | 0.0 | 9.0 | 26.0 | 4.0 | 7.0 |
| 04/27/2026 | Mon | 18 | 1.8 | 0.0 | 11.0 | 26.0 | 4.0 | 7.0 |
| 04/27/2026 | Mon | 19 | 2.0 | 0.0 | 11.0 | 26.0 | 4.0 | 7.0 |
| 04/27/2026 | Mon | 20 | 0.4 | 0.0 | 10.0 | 26.0 | 4.0 | 7.0 |
| 04/27/2026 | Mon | 21 | 0.0 | 0.0 | 9.0 | 26.0 | 4.0 | 7.0 |
| 04/27/2026 | Mon | 22 | 0.0 | 0.0 | 9.0 | 25.1 | 4.0 | 7.0 |
| 04/27/2026 | Mon | 23 | 0.0 | 0.0 | 8.0 | 13.0 | 2.0 | 7.0 |
| 04/28/2026 | Tue | 0 | 0.0 | 0.0 | 7.0 | 13.0 | 2.0 | 7.0 |
| 04/28/2026 | Tue | 1 | 0.0 | 0.0 | 5.0 | 13.0 | 2.0 | 7.0 |
| 04/28/2026 | Tue | 2 | 0.0 | 0.0 | 3.0 | 13.0 | 2.0 | 1.3 |
| 04/28/2026 | Tue | 3 | 0.0 | 0.0 | 6.0 | 13.0 | 2.0 | 0.0 |
| 04/28/2026 | Tue | 4 | 0.0 | 0.0 | 14.0 | 13.0 | 2.0 | 0.0 |
| 04/28/2026 | Tue | 5 | 0.0 | 0.0 | 18.0 | 13.0 | 2.1 | 0.0 |
| 04/28/2026 | Tue | 6 | 0.1 | 0.0 | 16.0 | 28.3 | 7.0 | 0.0 |
| 04/28/2026 | Tue | 7 | 10.4 | 0.0 | 11.0 | 22.0 | 6.9 | 0.0 |
| 04/28/2026 | Tue | 8 | 28.4 | 0.0 | 7.0 | 22.0 | 8.0 | 0.0 |
| 04/28/2026 | Tue | 9 | 31.0 | 8.7 | 9.0 | 22.0 | 8.0 | 2.3 |
| 04/28/2026 | Tue | 10 | 31.0 | 9.0 | 11.0 | 22.0 | 8.0 | 2.9 |
| 04/28/2026 | Tue | 11 | 29.3 | 6.5 | 13.0 | 22.0 | 8.0 | 0.0 |
| 04/28/2026 | Tue | 12 | 19.2 | 0.0 | 13.0 | 22.0 | 8.0 | 0.0 |
| 04/28/2026 | Tue | 13 | 30.9 | 4.5 | 15.0 | 22.0 | 8.0 | 0.0 |
| 04/28/2026 | Tue | 14 | 31.0 | 5.3 | 14.0 | 35.0 | 9.0 | 0.0 |
| 04/28/2026 | Tue | 15 | 30.4 | 0.0 | 12.0 | 26.0 | 5.5 | 0.0 |
| 04/28/2026 | Tue | 16 | 24.0 | 0.0 | 9.0 | 26.0 | 4.0 | 0.0 |
| 04/28/2026 | Tue | 17 | 7.4 | 0.0 | 9.0 | 26.0 | 4.0 | 7.0 |
| 04/28/2026 | Tue | 18 | 3.4 | 0.0 | 11.0 | 26.0 | 4.0 | 7.0 |
| 04/28/2026 | Tue | 19 | 2.0 | 0.0 | 11.0 | 26.0 | 4.0 | 7.0 |
| 04/28/2026 | Tue | 20 | 0.3 | 0.0 | 10.0 | 26.0 | 4.0 | 7.0 |
| 04/28/2026 | Tue | 21 | 0.0 | 0.0 | 9.0 | 26.0 | 4.0 | 7.0 |
| 04/28/2026 | Tue | 22 | 0.0 | 0.0 | 9.0 | 26.9 | 3.9 | 7.0 |
| 04/28/2026 | Tue | 23 | 0.0 | 0.0 | 7.0 | 13.0 | 2.0 | 7.0 |
| 04/29/2026 | Wed | 0 | 0.0 | 0.0 | 8.0 | 13.0 | 2.0 | 7.0 |
| 04/29/2026 | Wed | 1 | 0.0 | 0.0 | 5.0 | 13.0 | 2.0 | 7.0 |
| 04/29/2026 | Wed | 2 | 0.0 | 0.0 | 3.0 | 13.0 | 2.0 | 1.4 |
| 04/29/2026 | Wed | 3 | 0.0 | 0.0 | 7.0 | 13.0 | 2.0 | 0.0 |
| 04/29/2026 | Wed | 4 | 0.0 | 0.0 | 13.0 | 13.0 | 2.0 | 0.0 |
| 04/29/2026 | Wed | 5 | 0.0 | 0.0 | 18.0 | 13.0 | 2.1 | 0.0 |
| 04/29/2026 | Wed | 6 | 1.1 | 0.0 | 17.0 | 27.8 | 7.1 | 0.0 |
| 04/29/2026 | Wed | 7 | 16.9 | 0.0 | 9.0 | 21.0 | 7.1 | 0.0 |
| 04/29/2026 | Wed | 8 | 32.8 | 0.5 | 7.0 | 21.0 | 8.0 | 0.0 |

… (783 more rows in the original file)

## MIR\_OAT\_hourly\_2025-06\_to\_2026-05.csv

[Open the file](inputs/MIR_OAT_hourly_2025-06_to_2026-05.csv) · CSV table, 197 KB

| Trend log | MIR-B1.WX.OAT (rooftop sensor) |
|---|---|
| Units | degF, hourly average, hour beginning, local clock time |
| Note | DST: repeated hour on 11/02/2025 averaged into one value; missing 02:00 on 03/08/2026 interpolated. 8760 records. |
| Timestamp | OAT\_F |
| 06/01/2025 00:00 | 56.5 |
| 06/01/2025 01:00 | 56.6 |
| 06/01/2025 02:00 | 56.4 |
| 06/01/2025 03:00 | 56.5 |
| 06/01/2025 04:00 | 56.4 |
| 06/01/2025 05:00 | 56.7 |
| 06/01/2025 06:00 | 57.4 |
| 06/01/2025 07:00 | 58.9 |
| 06/01/2025 08:00 | 60.6 |
| 06/01/2025 09:00 | 62.7 |
| 06/01/2025 10:00 | 64.9 |
| 06/01/2025 11:00 | 67.2 |
| 06/01/2025 12:00 | 69.0 |
| 06/01/2025 13:00 | 69.9 |
| 06/01/2025 14:00 | 69.9 |
| 06/01/2025 15:00 | 69.2 |
| 06/01/2025 16:00 | 67.7 |
| 06/01/2025 17:00 | 66.0 |
| 06/01/2025 18:00 | 63.9 |
| 06/01/2025 19:00 | 62.0 |
| 06/01/2025 20:00 | 60.5 |
| 06/01/2025 21:00 | 59.3 |
| 06/01/2025 22:00 | 58.4 |
| 06/01/2025 23:00 | 58.7 |
| 06/02/2025 00:00 | 59.3 |
| 06/02/2025 01:00 | 60.0 |
| 06/02/2025 02:00 | 59.9 |
| 06/02/2025 03:00 | 59.7 |
| 06/02/2025 04:00 | 59.5 |
| 06/02/2025 05:00 | 59.5 |
| 06/02/2025 06:00 | 60.2 |
| 06/02/2025 07:00 | 61.3 |
| 06/02/2025 08:00 | 63.1 |
| 06/02/2025 09:00 | 65.3 |
| 06/02/2025 10:00 | 68.0 |
| 06/02/2025 11:00 | 70.7 |
| 06/02/2025 12:00 | 72.9 |
| 06/02/2025 13:00 | 74.6 |
| 06/02/2025 14:00 | 74.6 |
| 06/02/2025 15:00 | 73.7 |
| 06/02/2025 16:00 | 72.0 |
| 06/02/2025 17:00 | 70.6 |
| 06/02/2025 18:00 | 69.0 |
| 06/02/2025 19:00 | 67.2 |
| 06/02/2025 20:00 | 65.4 |
| 06/02/2025 21:00 | 63.8 |
| 06/02/2025 22:00 | 62.7 |
| 06/02/2025 23:00 | 61.4 |
| 06/03/2025 00:00 | 60.3 |
| 06/03/2025 01:00 | 59.3 |
| 06/03/2025 02:00 | 58.8 |
| 06/03/2025 03:00 | 58.7 |
| 06/03/2025 04:00 | 58.4 |
| 06/03/2025 05:00 | 58.5 |
| 06/03/2025 06:00 | 59.0 |
| 06/03/2025 07:00 | 60.2 |

… (8,704 more rows in the original file)

## MIR\_operating\_calendar\_2025-06\_to\_2026-05.docx

[Open the file](inputs/MIR_operating_calendar_2025-06_to_2026-05.docx) · Word document, 37 KB

#### Miramar Division: Operating Calendar and Shift Reference

June 1, 2025 to May 31, 2026. Issued by the division office, as operated. A. Harrison, 05/29/2026.

##### Service levels

Weekday service runs Monday to Friday, Saturday service on Saturdays and Sunday service on Sundays, except on the dates below.

| **Date**       | **Occasion**               | **Service operated** | **Admin offices and training** |
|----------------|----------------------------|----------------------|--------------------------------|
| Thu 06/19/2025 | Juneteenth                 | Weekday              | Closed                         |
| Fri 07/04/2025 | Independence Day           | Sunday               | Closed                         |
| Mon 09/01/2025 | Labor Day                  | Sunday               | Closed                         |
| Tue 11/11/2025 | Veterans Day               | Weekday              | Closed                         |
| Thu 11/27/2025 | Thanksgiving Day           | Sunday               | Closed                         |
| Fri 11/28/2025 | Day after Thanksgiving     | Saturday             | Closed                         |
| Thu 12/25/2025 | Christmas Day              | Sunday               | Closed                         |
| Fri 12/26/2025 | Day after Christmas        | Weekday              | Closed                         |
| Thu 01/01/2026 | New Year's Day             | Sunday               | Closed                         |
| Mon 01/19/2026 | Martin Luther King Jr. Day | Saturday             | Closed                         |
| Mon 02/16/2026 | Presidents' Day            | Saturday             | Closed                         |
| Mon 05/25/2026 | Memorial Day               | Sunday               | Closed                         |

##### New operator classes

Classes meet Monday to Friday, 8:00 to 16:30, in rooms 201 and 202. No class on days the admin offices are closed.

| **Class** | **First day**  | **Last day**   |
|-----------|----------------|----------------|
| 25-03     | Mon 06/02/2025 | Fri 07/11/2025 |
| 25-04     | Mon 08/18/2025 | Fri 09/26/2025 |
| 25-05     | Mon 10/06/2025 | Fri 11/14/2025 |
| 26-01     | Mon 01/05/2026 | Fri 02/13/2026 |
| 26-02     | Mon 03/02/2026 | Fri 04/10/2026 |
| 26-03     | Mon 05/04/2026 | Fri 06/12/2026 |

##### Shifts

| **Group**              | **Weekday service**                                               | **Saturday service**   | **Sunday/holiday service** |
|------------------------|-------------------------------------------------------------------|------------------------|----------------------------|
| Administration         | 7:30 to 17:00                                                     | None                   | None                       |
| Dispatch               | 24 hours                                                          | 24 hours               | 24 hours                   |
| Operators (ready room) | First sign-on about 3:30, last sign-off about 1:30                | Same span, fewer runs  | Same span, fewest runs     |
| Maintenance, 1st       | 6:00 to 14:30                                                     | 6:00 to 14:30          | 6:00 to 14:30              |
| Maintenance, 2nd       | 14:00 to 22:30                                                    | 14:00 to 22:30         | None                       |
| Maintenance, 3rd       | 22:00 the night before to 6:30                                    | None                   | None                       |
| Parts                  | Same three shifts as maintenance, plus office staff 7:30 to 16:00 | 1st and 2nd            | 1st                        |
| Fuel and wash          | 17:00 to 2:00, plus 9:00 to 11:00 wash                            | 18:00 to 1:15          | 18:00 to midnight          |
| Janitorial, 2nd floor  | 18:15 to 20:15                                                    | Some Saturday mornings | None                       |

## walk\_notes\_MIR-B1.txt

[Open the file](inputs/walk_notes_MIR-B1.txt) · text, 1 KB

```
MIR-B1 WALK NOTES   K. Li
04/24/26 walk + logger set, 06/01/26 logger pull

Earl Lane (maintenance)
- Three shifts since Jan 2024. Crew size doesn't move with the seasons. May is a fair picture of any month.
- 3rd shift mostly PMs, west end (bays 1-10). Bays 11-16 dark overnight.
- Bay lights on one contactor per group, foreman throws them at start and end of shift.
- Parts aisle lights get left on some Saturday nights.

Ravi Edwards (transportation)
- Ready room never really closes. Sept and Jan service changes moved a handful of sign-ons, nothing that changes the hours.
- Hostlers switch canopy and wash lights on when they start and off when the last bus is in. Same routine winter and summer.

Rebecca Lindqvist (training)
- Between classes the rooms go to staff meetings, morning and early afternoon. Week of 4/27 was a normal one.
- Nothing on weekends.

Billy Stewart (controls)
- Schedules not touched since May 2025. Holiday dates loaded each January and checked.
- Rooftop OAT sensor checked against handheld 4/24, within 1 F.

Christian Gibson (security)
- Partition counts need a badge in and out, good to about one person. Yard isn't a partition, so no count there.

Yard: poles and wall packs all on one photocell relay. LL-21 on pole 6 is there to prove it works.
Dispatch: console lights on 24/7, dimmed and left alone.
```
