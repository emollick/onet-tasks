# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## EN-112\_PR-40\_structure\_note.pdf

[Open the file](inputs/EN-112_PR-40_structure_note.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
EN-112 issue 6
Page 1
PR-40 Controller: Software Structure Note
EN-112, issue 6, 14 January 2026. D. Reed, Firmware. Pond River Controls, Livermore, Kentucky.
1. The controller
One PR-40 runs one poultry house. It reads two to six temperature probes, humidity and static pressure, and
switches up to ten fans, the sidewall and tunnel inlets, cool cell pumps, brooders, space heaters, feed, light
and water. It calls the grower when a limit is passed. The program is a single image. There is one image for
all hardware revisions, and the program reads the board revision at start-up.
2. Hardware revisions in service
Rev
Shipped
Notes
B
to 2020
Older display panel, 8 relay outputs plus expander
C
2021 to August 2024
16 relay outputs
D
from September 2024
New processor and settings memory. Supported from release 5.3. Also used
for board replacements
3. Ventilation modes
Minimum: fans on a timer for air quality, young birds and cold weather. Transitional: temperature stages
with sidewall inlets. Tunnel: all air enters at one end and runs the length of the house, with cool cells, for
large birds in hot weather. Tunnel code runs only in tunnel mode. In our counties that is May to September.
4. Source layout
The change log gives the files in each commit. The label on a commit is typed by the developer and says
what the change was for.
Path
What it does
Modules that use it
vent/
Fan stages, minimum-vent timer, inlets, tunnel mode,
cool cells
VENT
heat/
Brooders, space heaters, heat/vent interlock
HEAT
alarm/
Limits, alarm queue, horn
ALARM
sensor/
Probe reading, filter, house average, static pressure
SENSOR, VENT, HEAT,
ALARM
power/
Restart, settings recovery, battery
POWER
comm/dialer.c
Places the alarm call, land line or cellular
ALARM, COMM
comm/ (all other files)
Portal, house network, history upload
COMM
ui/
Panel screens
UI
feed/, light/, water/
Augers and bins, dimmers, meters and medicator
FEED, LIGHT, WATER
shared/units.c
Temperature and pressure units, offset arithmetic
SENSOR, VENT, HEAT, UI
shared/timer_wheel.c
All timed actions: stage delays, repeat calls, auger
limit, screen time-out
VENT, ALARM, FEED, UI
shared/config_store.c
Reads and writes saved settings
POWER, VENT, HEAT
shared/ring_buffer.c
Sample and message buffers
SENSOR, COMM
shared/strings.c
Panel and portal text, English and Spanish
UI, COMM

--- page 2 of 2 ---
EN-112 issue 6
Page 2
Path
What it does
Modules that use it
docs/, tools/
Release notes, guides, build scripts. Not in the running
program
None
5. Test bench
Twelve benches, each a PR-40 with simulated loads: B01 to B04 rev B, B05 to B08 rev C, B09 to B12 rev
D. Before release 5.3 the split was six and six. One environmental chamber holds four controllers and is
needed for tunnel and cool cell cases. A full regression takes ten working days with the chamber available.
Benches run day and night if left set up.
6. Restart behaviour
Outputs hold their last state through a watchdog restart of up to 45 seconds. Settings are read from memory
at start-up. If they cannot be read, the last good copy is loaded.
```

## Exhibit\_C\_draft\_3.pdf

[Open the file](inputs/Exhibit_C_draft_3.pdf) · PDF, 4 KB

```
Supply Agreement TW-2026-017, Exhibit C, draft 3
Page 1
Exhibit C: Controller Software Performance
Supply Agreement TW-2026-017 between Pond River Controls, Inc., Livermore, Kentucky ("Seller") and
Tradewater Farms, LLC, Providence, Kentucky ("Buyer"). Draft 3, 6 May 2026, B. Howard. For signature
with the Agreement.
C-1 Definitions
Software means the program supplied by Seller that runs in the PR-40 house controller, in any version.
Release means a version of the Software offered for installation in Buyer's Houses, including a correction.
House means a broiler house listed in Buyer's house list, 412 in number at the date of this draft.
Class A Event means that, by reason of the Software, ventilation, heating or alarm in a House with birds in
it stops, or works other than as set, for ten minutes or longer. An event is a Class A Event whether or not
birds are lost. Cool cells are part of ventilation. Alarm includes the call to the grower.
Contract Year means each twelve months from 1 July 2026.
C-2 Reporting
Seller shall report each Class A Event to Buyer within 24 hours of learning of it, with the farm, the House,
the version and what is known of the cause. Where one trouble is reported more than once it is one event.
Trouble in two Houses is two events.
C-3 Performance
There shall be not more than two (2) Class A Events in any Contract Year across all of Buyer's Houses taken
together.
C-4 Demonstration before installation
Before any Release is installed in Buyer's Houses, Seller shall demonstrate by test, at 95 percent confidence,
that the Release meets C-3.
C-5 Installation
(a) A Release shall be installed only in an empty House, after catch and before the next placement. (b) A
correction under C-6 may be installed with birds in the House if Buyer's Live Production office agrees and a
Seller technician is on the farm. (c) Seller shall complete installation of Release 5.8 in all Houses by 1 July
2026.
C-6 Corrections
Seller shall deliver a correction for the cause of any Class A Event within seven (7) calendar days of the
report.
C-7 Release readiness
Seller shall keep a written release readiness standard agreed with Buyer. Buyer may decline to install a
Release that does not meet it. The standard is attached to the Agreement as Exhibit D. [Exhibit D to come
from Pond River. R.M.]
C-8 Remedy
If C-3 is not met, Seller shall credit Buyer $18,500 for each Class A Event above two in the Contract Year.
Bird loss is dealt with in Section 9 of the Agreement.
For Pond River Controls, Inc.
For Tradewater Farms, LLC
Name and date
Bradley Howard, Vice President, Live Operations
```

## QP-14\_Firmware\_Release\_RevC.docx

[Open the file](inputs/QP-14_Firmware_Release_RevC.docx) · Word document, 37 KB

#### QP-14 Firmware Release

Pond River Controls, Inc., Livermore, Kentucky  
Revision C, 8 November 2021. Owner: D. Cole, Quality

##### 1. Purpose

This procedure says when PR-40 firmware may be released to customers. It applies to feature releases and hotfixes.

##### 2. Severity

| Level | Meaning                                                                             |
|-------|-------------------------------------------------------------------------------------|
| Sev 1 | Birds lost, confirmed by Field Service                                              |
| Sev 2 | A control or alarm function does not work as described, or a feature cannot be used |
| Sev 3 | A function works with a workaround                                                  |
| Sev 4 | Appearance or wording                                                               |

Severity is set by the person who opens the defect. Priority is set by Firmware.

##### 3. Release criteria

1.  Full regression complete on the release branch.

2.  Pass rate 95 percent or higher. Pass rate is passed cases divided by passed plus failed cases, last attempt. Blocked cases are left out.

3.  No open Sev 1 defects.

4.  Smoke test passed on the build to be shipped.

5.  Release notes written.

##### 4. Deferred defects

Sev 2 and lower may be deferred to a later release by Firmware. Deferred defects are listed in the defect system with status Deferred.

##### 5. Exceptions

A criterion may be excepted by the Quality lead, the Engineering Director or the Vice President of Sales. The exception is noted in the release register.

##### 6. Hotfixes

A hotfix corrects one defect found in the field. Full regression is not required. The Quality lead picks the cases to run. Field Service installs hotfixes at once, with birds in the house if need be.

##### 7. Installation

Feature releases are offered to all customers on the GA date and installed by Field Service at the next empty house.

##### 8. Records

The release register holds the dates, shipped build, pass rate, exceptions and signature for each release. Test executions and defects are kept in their own systems.

##### Revision history

| Rev | Date            | Change                            |
|-----|-----------------|-----------------------------------|
| A   | 12 March 2018   | First issue                       |
| B   | 3 June 2020     | Hotfix section added              |
| C   | 8 November 2021 | Smoke test on shipped build added |

## change\_log.csv

[Open the file](inputs/change_log.csv) · CSV table, 71 KB

| commit | committed | build | version | author | label | summary | files | lines\_added | lines\_removed |
|---|---|---|---|---|---|---|---|---|---|
| 54c340b6 | 2022-02-21 17:49 | 1999 | 4.6 | dreed | COMM | History upload chunk size | comm/history\_upload.c | 7 | 82 |
| c0ddd601 | 2022-02-22 08:05 | 1999 | 4.6 | mws | COMM | Certificate date on service page | comm/cert\_store.c | 77 | 25 |
| 4dcc513d | 2022-02-22 09:50 | 1999 | 4.6 | mws | SENSOR | Probe filter 40 s | sensor/filter.c | 56 | 75 |
| 92107c90 | 2022-02-22 10:25 | 1999 | 4.6 | jlk | LIGHT | Light program by age | light/program.c | 176 | 65 |
| a87e5a4b | 2022-02-22 12:38 | 1999 | 4.6 | contract2 | COMM | History 15-min rows | comm/history\_upload.c | 17 | 20 |
| f3b92c07 | 2022-02-23 09:04 | 1999 | 4.6 | dreed | SENSOR | Filter reset on probe swap | sensor/filter.c | 92 | 75 |
| ffff3195 | 2022-02-23 14:17 | 1999 | 4.6 | dreed | COMM | House net cable pull recovery | comm/house\_net.c | 27 | 72 |
| 5b65a91d | 2022-03-07 07:24 | 2000 | 4.6 | jlk | VENT | Inlet pot filter | vent/inlet.c | 47 | 13 |
| 300aed2e | 2022-03-07 10:36 | 2000 | 4.6 | contract2 | SENSOR | Static transducer zero drift | sensor/static\_press.c | 78 | 86 |
| 71bd6a2b | 2022-03-07 12:58 | 2000 | 4.6 | mws | LIGHT | Light program by age, after bench check | light/program.c | 13 | 79 |
| 8f28f41e | 2022-03-07 13:32 | 2000 | 4.6 | mws | LIGHT | Dawn ramp 30 min | light/dimmer.c | 27 | 26 |
| 88dfa93e | 2022-03-07 14:41 | 2000 | 4.6 | dreed | LIGHT | Light program copy | light/dimmer.c;light/program.c | 216 | 5 |
| da314554 | 2022-03-07 15:31 | 2000 | 4.6 | jlk | BUILD | Image signing step | tools/pack\_image.py | 56 | 72 |
| 15b11f5c | 2022-03-07 17:19 | 2000 | 4.6 | contract2 | VENT | Tunnel inlet opens before sidewall fans stop | vent/tunnel\_inlet.c | 163 | 21 |
| 5dc94fa7 | 2022-03-15 11:57 | 2001 | 4.6 | jlk | VENT | Cool cell duty cycle setting | vent/cool\_cell.c | 126 | 73 |
| a039c77d | 2022-03-15 16:40 | 2001 | 4.6 | jlk | COMM | Certificate renewal | comm/cert\_store.c | 24 | 61 |
| 216d63d1 | 2022-03-16 10:09 | 2001 | 4.6 | dreed | UI | Alarm bar colour | ui/home\_screen.c;ui/icons.c | 73 | 58 |
| 2e5fa8b4 | 2022-03-16 16:28 | 2001 | 4.6 | jlk | VENT | Tunnel inlet close time 90 s | vent/tunnel\_inlet.c;vent/tunnel\_stage.c | 137 | 56 |
| 2d2d058b | 2022-03-17 08:20 | 2001 | 4.6 | contract2 | LIGHT | Dimmer minimum 0.5 fc | light/dimmer.c | 216 | 49 |
| eec0a0f9 | 2022-03-17 11:32 | 2001 | 4.6 | jlk | BUILD | Image size report | tools/pack\_image.py | 129 | 81 |
| 0540a7ed | 2022-03-17 13:21 | 2001 | 4.6 | dreed | COMM | Portal time zone Central | comm/portal\_sync.c | 95 | 76 |
| 9eec39ea | 2022-03-28 16:48 | 2002 | 4.6 | dreed | COMM | Reject expired certificate | comm/cert\_store.c | 38 | 36 |
| 93a37036 | 2022-03-29 07:59 | 2002 | 4.6 | mws | UI | Graph alarm marks | ui/trend\_graph.c | 175 | 62 |
| 9a2a0911 | 2022-03-29 09:36 | 2002 | 4.6 | jlk | BUILD | Image signing step, move constant to header | tools/pack\_image.py | 62 | 17 |
| 344d3bcf | 2022-03-29 10:34 | 2002 | 4.6 | jlk | UI | Home screen water by hour | ui/home\_screen.c | 182 | 19 |
| 5209ada8 | 2022-03-29 10:56 | 2002 | 4.6 | mws | COMM | Portal retry back-off | comm/portal\_sync.c | 49 | 31 |
| 4aa0df28 | 2022-03-29 13:05 | 2002 | 4.6 | contract2 | VENT | Tunnel inlet opens before sidewall fans stop, comment only | vent/tunnel\_inlet.c | 205 | 37 |
| 34f156f0 | 2022-04-11 09:03 | 2003 | 4.6 | dreed | UI | Warn before factory reset | ui/home\_screen.c;ui/setup\_menu.c | 68 | 48 |
| ca757057 | 2022-04-11 09:35 | 2003 | 4.6 | dreed | UI | Setup menu order | ui/setup\_menu.c | 42 | 85 |
| 312427c8 | 2022-04-11 11:21 | 2003 | 4.6 | contract2 | VENT | Tunnel exit hysteresis setting | vent/tunnel\_stage.c | 118 | 52 |
| 68b3e923 | 2022-04-11 11:28 | 2003 | 4.6 | contract2 | LIGHT | Light program by age, review comments | light/program.c | 4 | 33 |
| 02605e88 | 2022-04-11 14:23 | 2003 | 4.6 | mws | LIGHT | Dimmer minimum 0.5 fc, second part | light/dimmer.c | 214 | 77 |
| bc8dd100 | 2022-04-11 14:55 | 2003 | 4.6 | dreed | BUILD | Image size report, unit test | tools/pack\_image.py | 194 | 3 |
| e13242aa | 2022-04-11 17:05 | 2003 | 4.6 | contract2 | VENT | Inlet pot fault: hold last position | vent/inlet.c | 160 | 16 |
| 28b891e7 | 2022-04-18 09:59 | 2004 | 4.6 | mws | COMM | Reject expired certificate, second part | comm/cert\_store.c | 161 | 75 |
| 0c811cc1 | 2022-04-19 07:18 | 2004 | 4.6 | mws | VENT | Stage-down delay by house length | vent/stage\_ctl.c;vent/stage\_table.c | 74 | 32 |
| 89b50333 | 2022-04-19 12:10 | 2004 | 4.6 | dreed | SENSOR | Show excluded probes | sensor/probe\_avg.c | 96 | 32 |
| 8c08e026 | 2022-04-19 13:16 | 2004 | 4.6 | jlk | LIGHT | Light program copy, comment only | light/program.c | 146 | 11 |
| a8ad5e3b | 2022-04-19 16:08 | 2004 | 4.6 | jlk | SENSOR | Static range setting | sensor/static\_press.c | 159 | 55 |
| 4ee2a384 | 2022-04-19 17:46 | 2004 | 4.6 | mws | COMM | House net address list sort | comm/cert\_store.c;comm/house\_net.c | 129 | 3 |
| c349bcaf | 2022-04-20 08:50 | 2004 | 4.6 | dreed | LIGHT | Light program by age, unit test | light/program.c | 40 | 72 |
| 1b98f500 | 2022-05-02 09:57 | 2006 | 4.6 | dreed | UI | Lock out after 5 tries | ui/login.c | 128 | 35 |
| 0b9fd149 | 2022-05-02 11:08 | 2006 | 4.6 | contract2 | SENSOR | Static transducer zero drift, rename variable | sensor/static\_press.c | 107 | 21 |
| 03f5c1dc | 2022-05-02 11:34 | 2006 | 4.6 | dreed | COMM | Skip rows already sent | comm/history\_upload.c | 2 | 56 |
| 257d7653 | 2022-05-02 12:24 | 2006 | 4.6 | mws | BUILD | Image signing step, second part | tools/pack\_image.py | 87 | 90 |
| 443ccb28 | 2022-05-02 13:04 | 2006 | 4.6 | mws | BUILD | Image size report, tidy | tools/pack\_image.py | 29 | 40 |
| 527da285 | 2022-05-02 15:40 | 2006 | 4.6 | mws | BUILD | Compiler warnings | tools/build.mk | 108 | 50 |
| afa9d88c | 2022-05-02 16:27 | 2006 | 4.6 | contract2 | VENT | Inlet step time setting | vent/inlet.c | 173 | 87 |
| 99875c7b | 2022-05-11 08:41 | 2011 | 4.6 | jlk | VENT | Min vent: 30 s steps | vent/min\_timer.c | 163 | 15 |
| 5e593b4f | 2022-05-12 11:56 | 2011 | 4.6 | contract2 | SENSOR | Ring buffer bounds | shared/ring\_buffer.c | 155 | 42 |
| 461d2815 | 2022-05-12 17:57 | 2011 | 4.6 | dreed | DOCS | Installer guide wiring table | docs/installer\_guide.md | 77 | 49 |
| 6614eba2 | 2022-05-13 08:48 | 2011 | 4.6 | mws | COMM | History upload chunk size, unit test | comm/cert\_store.c;comm/history\_upload.c | 147 | 69 |
| 28bd9e17 | 2022-05-13 15:16 | 2011 | 4.6 | mws | UI | Larger house temperature | ui/home\_screen.c | 110 | 20 |
| 2357eca5 | 2022-05-13 15:47 | 2011 | 4.6 | jlk | VENT | Hand/auto state in stage loop | vent/stage\_ctl.c | 13 | 5 |
| 7a8068bc | 2022-06-29 07:45 | 2012 | 4.7 | dreed | COMM | Portal retry back-off | comm/portal\_sync.c | 188 | 17 |
| cdf8cbe7 | 2022-06-29 11:17 | 2012 | 4.7 | jlk | COMM | Certificate renewal | comm/cert\_store.c | 146 | 57 |
| 4fd46bb7 | 2022-06-30 09:52 | 2012 | 4.7 | mws | COMM | House net duplicate address | comm/history\_upload.c;comm/house\_net.c | 84 | 83 |
| 1230ed8e | 2022-06-30 10:18 | 2012 | 4.7 | mws | BUILD | Image signing step | tools/pack\_image.py | 73 | 59 |
| 7d68bdab | 2022-06-30 11:49 | 2012 | 4.7 | jlk | ALARM | Alarm log start and end times | alarm/horn.c;alarm/queue.c | 144 | 15 |

… (668 more rows in the original file)

## defects\_export.csv

[Open the file](inputs/defects_export.csv) · CSV table, 90 KB

| defect\_id | title | description | module | severity | priority | status | found\_in\_phase | found\_in\_version | root\_cause\_commit | fix\_version | opened | closed | resolution |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PR40-1500 | Humidity reads 102 |   | SENSOR | Sev 2 | Low | Closed | Dev test | 4.6 | 4dcc513d | 4.6 | 2022-02-25 | 2022-03-01 | Not a defect |
| PR40-1501 | Portal retry log noise |   | COMM | Sev 3 | Low | Closed | Dev test | 4.6 | c0ddd601 | 4.6 | 2022-02-27 | 2022-03-04 | Fixed |
| PR40-1502 | Humidity reads 102 on rev B |   | SENSOR | Sev 2 | Medium | Closed | Dev test | 4.6 | f3b92c07 | 4.6 | 2022-02-28 | 2022-03-01 | Fixed |
| PR40-1503 | Ramp preview wrong |   | LIGHT | Sev 3 | Medium | Closed | Dev test | 4.6 | 92107c90 | 4.6 | 2022-02-28 | 2022-03-03 | Not a defect |
| PR40-1504 | Humidity reads 102, 2nd report |   | SENSOR | Sev 3 | Low | Closed | Dev test | 4.6 | 300aed2e | 4.6 | 2022-03-10 | 2022-03-20 | Fixed |
| PR40-1505 | Tunnel entry 2 F late |   | VENT | Sev 3 | Medium | Closed | Dev test | 4.6 | 15b11f5c | 4.6 | 2022-03-11 | 2022-03-13 | Duplicate |
| PR40-1506 | Ramp preview wrong on rev B |   | LIGHT | Sev 3 | Low | Closed | Dev test | 4.6 | 71bd6a2b | 4.6 | 2022-03-13 | 2022-03-18 | Fixed |
| PR40-1507 | Inlet target off by 5 pct at low pressure |   | VENT | Sev 2 | High | Closed | Dev test | 4.6 | 15b11f5c | 4.6 | 2022-03-14 | 2022-03-22 | Not a defect |
| PR40-1508 | Program list order on rev C |   | LIGHT | Sev 4 | Medium | Closed | Dev test | 4.6 | 8f28f41e | 4.6 | 2022-03-15 | 2022-03-27 | Fixed |
| PR40-1510 | House net address list unsorted, 2nd report |   | COMM | Sev 3 | Medium | Closed | Dev test | 4.6 | a039c77d | 4.6 | 2022-03-16 | 2022-03-22 | Fixed |
| PR40-1511 | Humidity reads 102 on rev C |   | SENSOR | Sev 2 | Low | Closed | Dev test | 4.6 | 300aed2e | 4.6 | 2022-03-16 | 2022-03-24 | Fixed |
| PR40-1512 | History upload slow at 7 days on rev B |   | COMM | Sev 3 | Low | Closed | Dev test | 4.6 | 0540a7ed | 4.6 | 2022-03-19 | 2022-03-28 | Fixed |
| PR40-1513 | Cool cell pump short cycles |   | VENT | Sev 3 | Medium | Closed | Dev test | 4.6 | 2e5fa8b4 | 4.6 | 2022-03-21 | 2022-03-24 | Fixed |
| PR40-1514 | Inlet target off by 5 pct at low pressure |   | VENT | Sev 2 | High | Closed | Dev test | 4.6 | 5dc94fa7 | 4.6 | 2022-03-21 | 2022-03-27 | Fixed |
| PR40-1515 | Offline banner stays up |   | COMM | Sev 3 | High | Closed | Dev test | 4.6 | a039c77d | 4.6 | 2022-03-22 | 2022-03-31 | Fixed |
| PR40-1516 | Ramp preview wrong on rev B |   | LIGHT | Sev 3 | Medium | Closed | Dev test | 4.6 | 2d2d058b | 4.6 | 2022-03-26 | 2022-04-02 | Fixed |
| PR40-1517 | Colour too pale in sunlight mode |   | UI | Sev 4 | High | Closed | Dev test | 4.6 | 93a37036 | 4.6 | 2022-03-31 | 2022-04-05 | Not a defect |
| PR40-1518 | Wrong icon on setup page after restart |   | UI | Sev 4 | Low | Closed | Dev test | 4.6 | 344d3bcf | 4.6 | 2022-03-31 | 2022-04-05 | Fixed |
| PR40-1520 | Button label truncated, 2nd report |   | UI | Sev 3 | Medium | Closed | Dev test | 4.6 | 344d3bcf | 4.6 | 2022-04-04 | 2022-04-09 | Fixed |
| PR40-1521 | Wrong icon on setup page |   | UI | Sev 4 | Medium | Closed | Dev test | 4.6 | 344d3bcf | 4.6 | 2022-04-06 | 2022-04-11 | Fixed |
| PR40-1522 | Cool cell pump short cycles |   | VENT | Sev 2 | Low | Closed | Dev test | 4.6 | e13242aa | 4.6 | 2022-04-12 | 2022-04-19 | Duplicate |
| PR40-1523 | Stage offset edit not saved |   | VENT | Sev 2 | High | Closed | Dev test | 4.6 | 312427c8 | 4.6 | 2022-04-14 | 2022-04-25 | Not a defect |
| PR40-1524 | Ramp preview wrong, 2nd report |   | LIGHT | Sev 3 | Medium | Closed | Dev test | 4.6 | 02605e88 | 4.6 | 2022-04-19 | 2022-04-24 | Fixed |
| PR40-1525 | Program list order, 2nd report |   | LIGHT | Sev 4 | Medium | Closed | Dev test | 4.6 | 8c08e026 | 4.6 | 2022-04-20 | 2022-04-26 | Fixed |
| PR40-1526 | Ramp preview wrong on rev B |   | LIGHT | Sev 3 | Low | Closed | Dev test | 4.6 | c349bcaf | 4.6 | 2022-04-21 | 2022-04-26 | Fixed |
| PR40-1527 | House net address list unsorted, 2nd report |   | COMM | Sev 3 | Medium | Closed | Dev test | 4.6 | 4ee2a384 | 4.6 | 2022-04-22 | 2022-05-01 | Duplicate |
| PR40-1528 | Program list order after restart |   | LIGHT | Sev 3 | High | Closed | Dev test | 4.6 | c349bcaf | 4.6 | 2022-04-29 | 2022-05-10 | Fixed |
| PR40-1530 | Portal confirm box twice on rev B |   | COMM | Sev 3 | High | Closed | Dev test | 4.6 | 03f5c1dc | 4.6 | 2022-05-04 | 2022-05-06 | Duplicate |
| PR40-1531 | Graph legend overlaps on rev C |   | UI | Sev 4 | High | Closed | Dev test | 4.6 | 1b98f500 | 4.6 | 2022-05-09 | 2022-05-14 | Fixed |
| PR40-1532 | Failed probe flagged late on rev C |   | SENSOR | Sev 2 | High | Closed | Dev test | 4.6 | 5e593b4f | 4.6 | 2022-05-12 | 2022-05-14 | Fixed |
| PR40-1533 | Humidity reads 102 after restart |   | SENSOR | Sev 2 | Low | Closed | Dev test | 4.6 | 5e593b4f | 4.6 | 2022-05-12 | 2022-05-14 | Fixed |
| PR40-1534 | Stage 7 fan not assigned after profile load on rev C |   | VENT | Sev 3 | High | Closed | Dev test | 4.6 | 2357eca5 | 4.6 | 2022-05-12 | 2022-05-14 | Fixed |
| PR40-1535 | Wrong icon on setup page after restart |   | UI | Sev 3 | Low | Closed | Dev test | 4.6 | 28bd9e17 | 4.6 | 2022-05-12 | 2022-05-14 | Fixed |
| PR40-1536 | Wrong icon on setup page on rev B |   | UI | Sev 3 | Medium | Closed | Dev test | 4.6 | 28bd9e17 | 4.6 | 2022-05-12 | 2022-05-14 | Duplicate |
| PR40-1537 | UIX-008 fails on rev C: trend graph 7 day view | Deferred at release | UI | Sev 3 | Low | Closed | Regression | 4.6 |   | 4.7 | 2022-05-18 | 2022-08-30 | Fixed |
| PR40-1538 | COM-024 fails on rev C: house network 8 panels addressed; 2-probe house | Deferred at release | COMM | Sev 3 | Medium | Closed | Regression | 4.6 |   | 4.7 | 2022-05-21 | 2022-08-31 | Fixed |
| PR40-1540 | UIX-044 fails on rev C: home screen shows stage and mode; 6-probe house | Deferred at release | UI | Sev 3 | Low | Closed | Regression | 4.6 |   | 4.7 | 2022-05-21 | 2022-08-24 | Fixed |
| PR40-1541 | LGT-010 fails on rev B: dimmer follows age program; 2-probe house | Deferred at release | LIGHT | Sev 3 | Medium | Closed | Regression | 4.6 |   | 4.7 | 2022-05-23 | 2022-08-29 | Fixed |
| PR40-1542 | COM-019 fails on rev B: portal handles two users editing; 2-probe house | Deferred at release | COMM | Sev 3 | Low | Closed | Regression | 4.6 |   | 4.7 | 2022-05-24 | 2022-09-05 | Fixed |
| PR40-1543 | FED-020 fails on rev C: feed auger reports empty bin; 6-probe house | Deferred at release | FEED | Sev 3 | Medium | Closed | Regression | 4.6 |   | 4.7 | 2022-05-25 | 2022-09-03 | Fixed |
| PR40-1544 | UIX-012 fails on rev B: trend graph blank data gap shown | Deferred at release | UI | Sev 4 | Low | Closed | Regression | 4.6 |   | 4.7 | 2022-05-25 | 2022-08-23 | Fixed |
| PR40-1545 | FED-025 fails on rev B: feed auger stops at 45-min run limit; 400 ft house | Deferred at release | FEED | Sev 3 | Low | Closed | Regression | 4.6 |   | 4.7 | 2022-05-26 | 2022-08-26 | Fixed |
| PR40-1546 | UIX-005 fails on rev C: home screen readable in sunlight mode | Deferred at release | UI | Sev 3 | Medium | Closed | Regression | 4.6 |   | 4.7 | 2022-05-26 | 2022-09-04 | Fixed |
| PR40-1547 | UIX-036 fails on rev B: login lockout after 5 tries; 2-probe house | Deferred at release | UI | Sev 4 | Medium | Closed | Regression | 4.6 |   | 4.7 | 2022-05-27 | 2022-08-29 | Fixed |
| PR40-1548 | House net address list unsorted on rev B |   | COMM | Sev 3 | Medium | Closed | Dev test | 4.7 | 2eb10cf7 | 4.7 | 2022-07-02 | 2022-07-10 | Duplicate |
| PR40-1550 | Portal retry log noise |   | COMM | Sev 4 | Medium | Closed | Dev test | 4.7 | cdf8cbe7 | 4.7 | 2022-07-02 | 2022-07-10 | Duplicate |
| PR40-1551 | PIN field keeps focus, 2nd report |   | UI | Sev 3 | Medium | Closed | Dev test | 4.7 | 3aa81f67 | 4.7 | 2022-07-06 | 2022-07-10 | Fixed |
| PR40-1552 | House net address list unsorted on rev C |   | COMM | Sev 3 | Medium | Closed | Dev test | 4.7 | 3e5c3b8d | 4.7 | 2022-07-17 | 2022-07-22 | Fixed |
| PR40-1553 | Offline banner stays up on rev B |   | COMM | Sev 3 | High | Closed | Dev test | 4.7 | addd4d99 | 4.7 | 2022-07-19 | 2022-07-29 | Fixed |
| PR40-1554 | Wrong icon on setup page |   | UI | Sev 3 | Medium | Closed | Dev test | 4.7 | b83f4af1 | 4.7 | 2022-07-23 | 2022-08-01 | Fixed |
| PR40-1555 | Home screen flickers on page change after restart |   | UI | Sev 3 | High | Closed | Dev test | 4.7 | cbc91caa | 4.7 | 2022-07-28 | 2022-08-03 | Fixed |
| PR40-1556 | Button label truncated on rev C |   | UI | Sev 3 | Medium | Closed | Dev test | 4.7 | cbc91caa | 4.7 | 2022-07-31 | 2022-08-06 | Fixed |
| PR40-1557 | Auger total rounds down |   | FEED | Sev 4 | Low | Closed | Dev test | 4.7 | f57584f7 | 4.7 | 2022-08-03 | 2022-08-08 | Fixed |
| PR40-1558 | Bin name limited to 8 after restart |   | FEED | Sev 4 | Low | Closed | Dev test | 4.7 | 83682515 | 4.7 | 2022-08-04 | 2022-08-07 | Fixed |
| PR40-1560 | High limit not age adjusted on rev C |   | ALARM | Sev 3 | Medium | Closed | Dev test | 4.7 | a5f2fe9f | 4.7 | 2022-08-04 | 2022-08-14 | Fixed |
| PR40-1561 | High limit not age adjusted |   | ALARM | Sev 2 | Medium | Closed | Dev test | 4.7 | 629e72ca | 4.7 | 2022-08-12 | 2022-08-14 | Not a defect |
| PR40-1562 | Button label truncated, 2nd report |   | UI | Sev 3 | Low | Closed | Dev test | 4.7 | 264fd531 | 4.7 | 2022-08-17 | 2022-08-29 | Duplicate |
| PR40-1563 | Button label truncated, 2nd report |   | UI | Sev 3 | Low | Closed | Dev test | 4.7 | 0267f207 | 4.7 | 2022-08-17 | 2022-08-20 | Fixed |
| PR40-1564 | Portal retry log noise on rev B |   | COMM | Sev 4 | Medium | Closed | Dev test | 4.7 | 4ab0641c | 4.7 | 2022-08-17 | 2022-08-22 | Fixed |

… (629 more rows in the original file)

## email\_thread\_files\_and\_5.8\_status.txt

[Open the file](inputs/email_thread_files_and_5.8_status.txt) · text, 3 KB

```
From: Igor Hicks <igor.hicks@pondrivercontrols.com>
To: Quality
Cc: Dmitri Reed; Alan Matthews; Gary Santos; Steven Greene
Date: Fri, 15 May 2026 16:22
Subject: RE: RE: PR-40 5.8 status / files for Tradewater standard

All yours. Ruben has asked for this to come straight from you, and that is fine with me. I have told him he can see the release history. Other customers are codes in the files, so leave them as codes.

What is in the folder from our side:

release_register.xlsx - every release since 4.6, plus 5.8 as it stands
change_log.csv - every commit from 4.6 to the 5.8 candidate, with the build it first went into
test_case_catalogue.csv - the cases. Full regression runs each one on every board rev we support at the time
test_executions.csv - for each release, the last full regression and everything run after it. One row per attempt
defects_export.csv - the defect system, 4.6 on. Root cause commit is filled in when Dmitri's group has traced it
field_service_cases.csv - Alan's cases, 1 Sept 2022 to 30 April 2026. Firmware is what was in the panel that day
installed_house_days.csv - one house for one day is one house-day. By month, firmware, board rev and the mode the house was in. Empty houses have their own column. Same dates as Alan's cases
EN-112 and QP-14

QP-14 is Dylan's, from before he moved to Production. Nobody is wedded to it. If you can defend something better, Gary and I will sign it.

Igor

-----
From: Dmitri Reed <dmitri.reed@pondrivercontrols.com>
Date: Thu, 14 May 2026 11:05
Subject: RE: PR-40 5.8 status / files for Tradewater standard

5.8 candidate is build 2216. Full regression is done, pass rate is 99.1, no Sev 1 open, smoke passed on 2216. By QP-14 it can go as soon as someone signs.

Main thing in it is wind-chill compensation in tunnel, which Ruben's people asked for. It builds on the outside probe input that went into 5.7.

The rev D tunnel cases are waiting on the chamber. The hardware group has it for the rev D cert through Friday 29 May, then it is ours again. Tunnel passed on B and C.

If anything needs a code change I can usually turn it in three or four working days.

Dmitri

-----
From: Alan Matthews <alan.matthews@pondrivercontrols.com>
Date: Wed, 13 May 2026 08:40
Subject: RE: PR-40 5.8 status / files for Tradewater standard

On the install side: my crews can do about 25 houses a day at Tradewater if the houses are empty. Ruben's list has the catch and placement dates.

All 412 of theirs are on 5.6 today. They sat out 5.7 because 5.8 was coming.

The hotfix in Feb 2025 took us from Dmitri's fix on the 17th to on the farms on the 21st. I would not want to lose that. We had new houses going down every day that week.

Alan

-----
From: Gary Santos <gary.santos@pondrivercontrols.com>
Date: Tue, 12 May 2026 17:51
Subject: PR-40 5.8 status / files for Tradewater standard

Tradewater is our biggest account and they have been good to us through a hard year. They want 5.8 and they want something in writing on how we decide a release is ready. Bradley would like to sign the agreement in early June. Let's give them something we can live with for the next five years.

Gary
```

## field\_service\_cases.csv

[Open the file](inputs/field_service_cases.csv) · CSV table, 104 KB

| case\_id | event\_date | customer | farm | house | hw\_rev | firmware | vent\_mode | bird\_age\_days | function\_affected | reported\_as | minutes\_affected | birds\_lost | cause | internal\_sev | defect\_id |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FS-3001 | 2022-09-01 | C-06 | C-06/018 | 1 | B | 4.6 | Transitional | 25 | Heating | Setpoint entered 10 F low | 0 | 0 | Operator |   |   |
| FS-3002 | 2022-09-01 | C-02 | C-02/045 | 6 | B | 4.6 | Empty |   | Heating | Igniter failed | 0 | 0 | Hardware |   |   |
| FS-3003 | 2022-09-02 | C-10 | C-10/002 | 1 | B | 4.6 | Empty |   | Ventilation | Lightning, main board replaced | 30 | 0 | Power |   |   |
| FS-3004 | 2022-09-03 | C-09 | C-09/011 | 1 | B | 4.6 | Minimum | 6 | Ventilation | Utility out, generator did not transfer | 15 | 0 | Power |   |   |
| FS-3005 | 2022-09-12 | C-08 | C-08/002 | 2 | B | 4.6 | Transitional | 37 | Water | Water total off by one pulse | 20 | 0 | Software | Sev 3 | PR40-1577 |
| FS-3006 | 2022-09-14 | C-04 | C-04/016 | 1 | C | 4.6 | Transitional | 39 | Portal | Grower changed router | 45 | 0 | Operator |   |   |
| FS-3007 | 2022-09-17 | Tradewater | TW-072 | 3 | C | 4.6 | Empty |   | Display | Forgot PIN | 150 | 0 | Operator |   |   |
| FS-3008 | 2022-09-19 | C-03 | C-03/011 | 1 | C | 4.6 | Empty |   | Heating | Igniter failed | 300 | 0 | Hardware |   |   |
| FS-3009 | 2022-09-20 | C-02 | C-02/037 | 1 | B | 4.6 | Transitional | 28 | Heating | Setpoint entered 10 F low | 300 | 0 | Operator |   |   |
| FS-3010 | 2022-09-21 | C-02 | C-02/014 | 8 | B | 4.6 | Transitional | 27 | Display | Home screen freezes on water page | 0 | 0 | Software | Sev 3 | PR40-1585 |
| FS-3011 | 2022-09-24 | C-06 | C-06/006 | 2 | B | 4.6 | Empty |   | Ventilation | Loose neutral at fan 7 | 150 | 0 | Wiring |   |   |
| FS-3012 | 2022-09-25 | C-06 | C-06/018 | 1 | B | 4.6 | Empty |   | Ventilation | Relay board output 5 dead | 5 | 0 | Hardware |   |   |
| FS-3013 | 2022-09-27 | Tradewater | TW-071 | 1 | B | 4.6 | Transitional | 46 | Ventilation | Lightning, main board replaced | 300 | 0 | Power |   |   |
| FS-3014 | 2022-09-28 | C-02 | C-02/014 | 4 | C | 4.6 | Transitional | 35 | Ventilation | Probe cut by birds | 30 | 0 | Hardware |   |   |
| FS-3015 | 2022-09-29 | C-12 | C-12/005 | 2 | B | 4.6 | Transitional | 24 | Portal | Network cable chewed | 0 | 0 | Wiring |   |   |
| FS-3016 | 2022-09-29 | C-10 | C-10/010 | 1 | B | 4.6 | Minimum | 11 | Ventilation | Lightning, main board replaced | 90 | 0 | Power |   |   |
| FS-3017 | 2022-10-03 | C-04 | C-04/029 | 1 | B | 4.6 | Transitional | 46 | Portal | Network cable chewed | 15 | 0 | Wiring |   |   |
| FS-3018 | 2022-10-05 | C-02 | C-02/052 | 1 | C | 4.6 | Empty |   | Ventilation | Relay board output 5 dead | 0 | 0 | Hardware |   |   |
| FS-3019 | 2022-10-12 | Tradewater | TW-081 | 2 | B | 4.6 | Empty |   | Ventilation | Utility out, generator did not transfer | 0 | 0 | Power |   |   |
| FS-3020 | 2022-10-12 | C-09 | C-09/011 | 8 | B | 4.6 | Transitional | 46 | Ventilation | Utility out, generator did not transfer | 60 | 0 | Power |   |   |
| FS-3021 | 2022-10-13 | C-02 | C-02/021 | 4 | C | 4.6 | Transitional | 35 | Ventilation | Contactor welded, fan ran on | 300 | 150 | Hardware |   |   |
| FS-3022 | 2022-10-18 | C-05 | C-05/017 | 2 | B | 4.6 | Minimum | 6 | Portal | Network cable chewed | 90 | 0 | Wiring |   |   |
| FS-3023 | 2022-10-18 | C-07 | C-07/023 | 5 | B | 4.6 | Minimum | 29 | Ventilation | Fans dropped out and came back | 4 | 0 | Software | Sev 2 | PR40-1587 |
| FS-3024 | 2022-10-20 | C-07 | C-07/023 | 8 | C | 4.6 | Minimum | 27 | Portal | Network cable chewed | 300 | 0 | Wiring |   |   |
| FS-3025 | 2022-10-21 | C-10 | C-10/008 | 5 | C | 4.6 | Minimum | 19 | Ventilation | Inlets shut, pressure alarm ignored by inlets | 18 | 0 | Software | Sev 2 | PR40-1588 |
| FS-3026 | 2022-10-22 | C-02 | C-02/001 | 3 | C | 4.7 | Minimum | 2 | Alarm | Alarm call came late | 2 | 0 | Software | Sev 2 | PR40-1590 |
| FS-3027 | 2022-10-25 | Tradewater | TW-062 | 4 | B | 4.6 | Transitional | 40 | Portal | Offline overnight, back by morning | 0 | 0 | No fault found |   |   |
| FS-3028 | 2022-10-26 | C-10 | C-10/002 | 1 | B | 4.6 | Transitional | 44 | Heating | Zone 2 wired to zone 3 | 150 | 7800 | Wiring |   |   |
| FS-3029 | 2022-10-27 | C-09 | C-09/012 | 3 | C | 4.6 | Minimum | 9 | Ventilation | Fans dropped out and came back | 6 | 0 | Software | Sev 2 | PR40-1587 |
| FS-3030 | 2022-10-28 | Tradewater | TW-063 | 3 | C | 4.6 | Minimum | 4 | Portal | Network cable chewed | 8 | 0 | Wiring |   |   |
| FS-3031 | 2022-10-31 | C-03 | C-03/005 | 7 | B | 4.7 | Empty |   | Alarm | Siren not connected | 45 | 0 | Wiring |   |   |
| FS-3032 | 2022-11-05 | C-06 | C-06/007 | 2 | B | 4.6 | Transitional | 41 | Portal | Duplicate history rows | 180 | 0 | Software | Sev 3 | PR40-1594 |
| FS-3033 | 2022-11-07 | C-02 | C-02/039 | 3 | B | 4.6 | Minimum | 44 | Portal | Grower changed router | 90 | 0 | Operator |   |   |
| FS-3034 | 2022-11-15 | Tradewater | TW-039 | 4 | C | 4.7 | Empty |   | Portal | Certificate expired on portal link | 0 | 0 | Software | Sev 3 | PR40-1602 |
| FS-3035 | 2022-11-16 | C-03 | C-03/046 | 1 | B | 4.6 | Minimum | 30 | Ventilation | House hot, one probe reading 32 | 18 | 0 | Software | Sev 2 | PR40-1600 |
| FS-3036 | 2022-11-21 | C-12 | C-12/001 | 8 | B | 4.7 | Minimum | 13 | Alarm | Dialer battery dead | 45 | 0 | Hardware |   |   |
| FS-3037 | 2022-11-23 | C-06 | C-06/025 | 2 | C | 4.6 | Minimum | 17 | Ventilation | Utility out, generator did not transfer | 45 | 0 | Power |   |   |
| FS-3038 | 2022-11-23 | C-04 | C-04/029 | 8 | C | 4.6 | Minimum | 34 | Display | Panel dark, backlight board | 5 | 0 | Hardware |   |   |
| FS-3039 | 2022-11-24 | C-02 | C-02/035 | 3 | C | 4.6 | Minimum | 26 | Alarm | Alarm turned off at clean-out, not turned back on | 60 | 0 | Operator |   |   |
| FS-3040 | 2022-11-24 | C-03 | C-03/043 | 1 | C | 4.7 | Minimum | 36 | Ventilation | Loose neutral at fan 7 | 8 | 0 | Wiring |   |   |
| FS-3041 | 2022-11-27 | C-14 | C-14/003 | 3 | B | 4.7 | Empty |   | Ventilation | Lightning, main board replaced | 60 | 0 | Power |   |   |
| FS-3042 | 2022-12-02 | C-13 | C-13/004 | 1 | B | 4.7 | Minimum | 10 | Alarm | Phone line down after storm | 0 | 0 | Power |   |   |
| FS-3043 | 2022-12-05 | C-05 | C-05/025 | 2 | B | 4.7 | Minimum | 3 | Display | Spanish label cut off | 0 | 0 | Software | Sev 3 | PR40-1623 |
| FS-3044 | 2022-12-16 | C-06 | C-06/006 | 3 | C | 4.7 | Minimum | 23 | Portal | Network cable chewed | 150 | 0 | Wiring |   |   |
| FS-3045 | 2022-12-16 | C-08 | C-08/008 | 6 | C | 4.7 | Minimum | 42 | Portal | Grower changed router | 60 | 0 | Operator |   |   |
| FS-3046 | 2022-12-19 | C-14 | C-14/001 | 1 | B | 4.7 | Empty |   | Ventilation | Contactor welded, fan ran on | 90 | 0 | Hardware |   |   |
| FS-3047 | 2022-12-23 | C-07 | C-07/023 | 6 | C | 4.7 | Minimum | 29 | Portal | Grower changed router | 30 | 0 | Operator |   |   |
| FS-3048 | 2022-12-28 | C-03 | C-03/032 | 2 | B | 4.6 | Minimum | 44 | Portal | Network cable chewed | 8 | 0 | Wiring |   |   |
| FS-3049 | 2022-12-30 | Tradewater | TW-047 | 7 | C | 4.7 | Minimum | 43 | Heating | Zone 2 wired to zone 3 | 45 | 400 | Wiring |   |   |
| FS-3050 | 2022-12-30 | C-03 | C-03/010 | 2 | B | 4.7 | Minimum | 38 | Ventilation | Contactor welded, fan ran on | 30 | 0 | Hardware |   |   |
| FS-3051 | 2022-12-31 | Tradewater | TW-062 | 3 | C | 4.6 | Empty |   | Heating | Zone 2 wired to zone 3 | 300 | 0 | Wiring |   |   |
| FS-3052 | 2023-01-01 | C-04 | C-04/020 | 2 | B | 4.7 | Empty |   | Feed | Bin weight not updating on screen | 1440 | 0 | Software | Sev 3 | PR40-1633 |
| FS-3053 | 2023-01-01 | C-08 | C-08/015 | 3 | C | 4.7 | Minimum | 29 | Alarm | Dialer battery dead | 45 | 0 | Hardware |   |   |
| FS-3054 | 2023-01-02 | C-03 | C-03/046 | 2 | C | 4.7 | Minimum | 3 | Ventilation | Contactor welded, fan ran on | 15 | 0 | Hardware |   |   |
| FS-3055 | 2023-01-03 | Tradewater | TW-086 | 3 | C | 4.7 | Minimum | 1 | Ventilation | Loose neutral at fan 7 | 8 | 0 | Wiring |   |   |
| FS-3056 | 2023-01-06 | C-11 | C-11/010 | 2 | B | 4.7 | Minimum | 46 | Ventilation | Lightning, main board replaced | 5 | 0 | Power |   |   |
| FS-3057 | 2023-01-07 | C-02 | C-02/041 | 4 | B | 4.7 | Minimum | 40 | Portal | Offline overnight, back by morning | 30 | 0 | No fault found |   |   |
| FS-3058 | 2023-01-08 | C-14 | C-14/001 | 4 | B | 4.7 | Minimum | 15 | Portal | Portal shows old firmware number | 1440 | 0 | Software | Sev 3 | PR40-1634 |
| FS-3059 | 2023-01-08 | C-11 | C-11/010 | 6 | B | 4.7 | Empty |   | Heating | Zone 2 wired to zone 3 | 8 | 0 | Wiring |   |   |

… (858 more rows and more columns in the original file)

## installed\_house\_days.csv

[Open the file](inputs/installed_house_days.csv) · CSV table, 12 KB

| month | firmware | hw\_rev | hd\_empty | hd\_minimum | hd\_transitional | hd\_tunnel | hd\_total |
|---|---|---|---|---|---|---|---|
| 2022-09 | 4.6 | B | 3503 | 2977 | 4864 | 1166 | 12510 |
| 2022-09 | 4.6 | C | 1863 | 1710 | 3419 | 680 | 7672 |
| 2022-10 | 4.6 | B | 2030 | 4424 | 5192 | 0 | 11646 |
| 2022-10 | 4.6 | C | 1606 | 2818 | 3173 | 0 | 7597 |
| 2022-10 | 4.7 | B | 875 | 406 | 0 | 0 | 1281 |
| 2022-10 | 4.7 | C | 710 | 425 | 5 | 0 | 1140 |
| 2022-11 | 4.6 | B | 566 | 4563 | 319 | 0 | 5448 |
| 2022-11 | 4.6 | C | 239 | 3335 | 177 | 0 | 3751 |
| 2022-11 | 4.7 | B | 2958 | 4104 | 0 | 0 | 7062 |
| 2022-11 | 4.7 | C | 1850 | 3443 | 2 | 0 | 5295 |
| 2022-12 | 4.6 | B | 375 | 1830 | 0 | 0 | 2205 |
| 2022-12 | 4.6 | C | 332 | 1065 | 0 | 0 | 1397 |
| 2022-12 | 4.7 | B | 2499 | 8223 | 0 | 0 | 10722 |
| 2022-12 | 4.7 | C | 2436 | 7416 | 0 | 0 | 9852 |
| 2023-01 | 4.6 | B | 440 | 1316 | 0 | 0 | 1756 |
| 2023-01 | 4.6 | C | 202 | 928 | 0 | 0 | 1130 |
| 2023-01 | 4.7 | B | 2487 | 8054 | 0 | 0 | 10541 |
| 2023-01 | 4.7 | C | 2397 | 7969 | 0 | 0 | 10366 |
| 2023-01 | 4.8 | B | 515 | 115 | 0 | 0 | 630 |
| 2023-01 | 4.8 | C | 529 | 236 | 0 | 0 | 765 |
| 2023-02 | 4.6 | B | 25 | 884 | 0 | 0 | 909 |
| 2023-02 | 4.6 | C | 20 | 539 | 0 | 0 | 559 |
| 2023-02 | 4.7 | B | 385 | 5335 | 0 | 0 | 5720 |
| 2023-02 | 4.7 | C | 341 | 4762 | 0 | 0 | 5103 |
| 2023-02 | 4.8 | B | 2231 | 2816 | 0 | 0 | 5047 |
| 2023-02 | 4.8 | C | 2403 | 3440 | 0 | 0 | 5843 |
| 2023-03 | 4.6 | B | 59 | 225 | 0 | 0 | 284 |
| 2023-03 | 4.6 | C | 18 | 82 | 1 | 0 | 101 |
| 2023-03 | 4.7 | B | 160 | 1801 | 23 | 0 | 1984 |
| 2023-03 | 4.7 | C | 224 | 1390 | 18 | 0 | 1632 |
| 2023-03 | 4.8 | B | 579 | 1160 | 0 | 0 | 1739 |
| 2023-03 | 4.8 | C | 596 | 1459 | 0 | 0 | 2055 |
| 2023-03 | 4.8.1 | B | 2748 | 5997 | 175 | 0 | 8920 |
| 2023-03 | 4.8.1 | C | 2915 | 6680 | 252 | 0 | 9847 |
| 2023-04 | 4.6 | B | 2 | 53 | 61 | 0 | 116 |
| 2023-04 | 4.6 | C | 0 | 7 | 11 | 0 | 18 |
| 2023-04 | 4.7 | B | 43 | 212 | 240 | 0 | 495 |
| 2023-04 | 4.7 | C | 26 | 210 | 187 | 0 | 423 |
| 2023-04 | 4.8.1 | B | 2660 | 5736 | 3503 | 0 | 11899 |
| 2023-04 | 4.8.1 | C | 3226 | 6505 | 4132 | 0 | 13863 |
| 2023-05 | 4.6 | B | 40 | 27 | 11 | 0 | 78 |
| 2023-05 | 4.7 | B | 62 | 60 | 87 | 2 | 211 |
| 2023-05 | 4.7 | C | 20 | 17 | 85 | 7 | 129 |
| 2023-05 | 4.8.1 | B | 2833 | 2440 | 5969 | 451 | 11693 |
| 2023-05 | 4.8.1 | C | 3709 | 3353 | 7782 | 566 | 15410 |
| 2023-05 | 4.9 | B | 699 | 246 | 0 | 0 | 945 |
| 2023-05 | 4.9 | C | 968 | 285 | 104 | 31 | 1388 |
| 2023-06 | 4.6 | B | 0 | 1 | 24 | 35 | 60 |
| 2023-06 | 4.7 | B | 0 | 5 | 39 | 74 | 118 |
| 2023-06 | 4.7 | C | 20 | 14 | 14 | 18 | 66 |
| 2023-06 | 4.8.1 | B | 399 | 632 | 1994 | 3037 | 6062 |
| 2023-06 | 4.8.1 | C | 734 | 1140 | 2828 | 4253 | 8955 |
| 2023-06 | 4.9 | B | 2389 | 2109 | 1163 | 609 | 6270 |
| 2023-06 | 4.9 | C | 3248 | 2736 | 1469 | 936 | 8389 |
| 2023-07 | 4.6 | B | 0 | 0 | 0 | 11 | 11 |
| 2023-07 | 4.7 | B | 0 | 0 | 0 | 10 | 10 |
| 2023-07 | 4.7 | C | 11 | 14 | 12 | 25 | 62 |
| 2023-07 | 4.8.1 | B | 388 | 292 | 202 | 1189 | 2071 |
| 2023-07 | 4.8.1 | C | 757 | 553 | 403 | 2043 | 3756 |

… (298 more rows in the original file)

## release\_register.xlsx

[Open the file](inputs/release_register.xlsx) · Excel workbook, 10 KB

**Sheet: Releases**

| Release | Type | Regression start | Regression end | Regression complete on release branch | Pass rate % | Sev 1 open | Shipped build | GA date | Exceptions | Exception approved by | Checklist signed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 4.6 | Feature | 2022-05-16 | 2022-05-27 | Yes | 97.9 | 0 | 2011 | 2022-06-13 | 4 water cases, no meter | D. Cole | D. Cole |
| 4.7 | Feature | 2022-09-12 | 2022-09-23 | Yes | 98.3 | 0 | 2020 | 2022-10-10 |   |   | D. Cole |
| 4.8 | Feature | 2022-12-12 | 2022-12-23 | Yes | 98.8 | 0 | 2036 | 2023-01-16 |   |   | D. Cole |
| 4.8.1 | Hotfix | 2023-02-28 | 2023-03-03 | Targeted only | 100 | 0 | 2038 | 2023-03-03 |   |   | D. Cole |
| 4.9 | Feature | 2023-04-17 | 2023-04-28 | Yes | 97.7 | 0 | 2051 | 2023-05-15 | 16 heat cases rev B, load bank failed | I. Hicks | D. Cole |
| 5.0 | Feature | 2023-07-31 | 2023-08-11 | Yes | 95.4 | 0 | 2093 | 2023-08-28 | 9 lighting cases, rig on loan | D. Cole | D. Cole |
| 5.1 | Feature | 2023-10-16 | 2023-10-27 | Yes | 99.6 | 0 | 2102 | 2023-11-13 | 30 tunnel cases on B and C, chamber out for repair. Code read through instead | G. Santos | D. Cole |
| 5.2 | Feature | 2024-02-05 | 2024-02-16 | Yes | 98.6 | 0 | 2114 | 2024-03-04 | Same 30 tunnel cases, chamber still out | G. Santos | D. Cole |
| 5.2.1 | Hotfix | 2024-06-01 | 2024-06-04 | Targeted only | 100 | 0 | 2116 | 2024-06-07 |   |   | D. Cole |
| 5.3 | Feature | 2024-08-12 | 2024-08-23 | Yes | 97.4 | 0 | 2131 | 2024-09-09 |   |   | D. Cole |
| 5.4 | Feature | 2024-12-09 | 2024-12-20 | Yes | 99.2 | 0 | 2142 | 2025-01-13 |   |   | D. Cole |
| 5.4.1 | Hotfix | 2025-02-18 | 2025-02-21 | Targeted only | 100 | 0 | 2145 | 2025-02-21 |   |   | D. Cole |
| 5.5 | Feature | 2025-03-10 | 2025-03-21 | Yes | 98.5 | 0 | 2161 | 2025-04-07 | 6 panel cases rev B | D. Cole | D. Cole |
| 5.6 | Feature | 2025-05-05 | 2025-05-16 | Yes | 98.1 | 0 | 2181 | 2025-06-02 | 7 portal cases, test server down | S. Greene | S. Greene |
| 5.7 | Feature | 2025-11-03 | 2025-11-14 | Yes | 98.8 | 0 | 2194 | 2025-12-08 |   |   | S. Greene |
| 5.8 | Feature | 2026-04-13 | 2026-04-24 | Yes | 99.1 | 0 | 2216 |   | 38 tunnel cases rev D, chamber booked |   |   |

**Sheet: Builds**

| Build | Release | Built | Tag |
|---|---|---|---|
| 1999 | 4.6 | 2022-02-23 | DEV |
| 2000 | 4.6 | 2022-03-07 | DEV |
| 2001 | 4.6 | 2022-03-17 | DEV |
| 2002 | 4.6 | 2022-03-29 | DEV |
| 2003 | 4.6 | 2022-04-11 | DEV |
| 2004 | 4.6 | 2022-04-20 | DEV |
| 2006 | 4.6 | 2022-05-02 | DEV |
| 2011 | 4.6 | 2022-05-13 | RC1 |
| 2012 | 4.7 | 2022-07-01 | DEV |
| 2013 | 4.7 | 2022-07-15 | DEV |
| 2014 | 4.7 | 2022-07-29 | DEV |
| 2015 | 4.7 | 2022-08-12 | DEV |
| 2016 | 4.7 | 2022-08-26 | DEV |
| 2017 | 4.7 | 2022-09-09 | RC1 |
| 2019 | 4.7 | 2022-09-29 | RC2 |
| 2020 | 4.7 | 2022-10-03 | RC3 |
| 2021 | 4.8 | 2022-10-24 | DEV |
| 2022 | 4.8 | 2022-10-31 | DEV |
| 2024 | 4.8 | 2022-11-07 | DEV |
| 2025 | 4.8 | 2022-11-15 | DEV |
| 2026 | 4.8 | 2022-11-23 | DEV |
| 2033 | 4.8 | 2022-12-01 | DEV |
| 2034 | 4.8 | 2022-12-09 | RC1 |
| 2035 | 4.8 | 2023-01-03 | RC2 |
| 2036 | 4.8 | 2023-01-06 | RC3 |
| 2038 | 4.8.1 | 2023-02-27 | RC1 |
| 2039 | 4.9 | 2023-02-01 | DEV |
| 2040 | 4.9 | 2023-02-13 | DEV |
| 2041 | 4.9 | 2023-02-27 | DEV |
| 2044 | 4.9 | 2023-03-09 | DEV |
| 2045 | 4.9 | 2023-03-21 | DEV |
| 2047 | 4.9 | 2023-04-03 | DEV |
| 2048 | 4.9 | 2023-04-14 | RC1 |
| 2050 | 4.9 | 2023-05-03 | RC2 |
| 2051 | 4.9 | 2023-05-08 | RC3 |
| 2052 | 5.0 | 2023-05-23 | DEV |
| 2053 | 5.0 | 2023-05-29 | DEV |
| 2054 | 5.0 | 2023-05-30 | DEV |
| 2055 | 5.0 | 2023-06-05 | DEV |
| 2056 | 5.0 | 2023-06-07 | DEV |
| 2058 | 5.0 | 2023-06-12 | DEV |
| 2059 | 5.0 | 2023-06-14 | DEV |
| 2060 | 5.0 | 2023-06-19 | DEV |
| 2061 | 5.0 | 2023-06-21 | DEV |
| 2062 | 5.0 | 2023-06-26 | DEV |
| 2063 | 5.0 | 2023-06-28 | DEV |
| 2064 | 5.0 | 2023-07-03 | DEV |
| 2065 | 5.0 | 2023-07-06 | DEV |
| 2067 | 5.0 | 2023-07-10 | DEV |
| 2069 | 5.0 | 2023-07-13 | DEV |
| 2080 | 5.0 | 2023-07-17 | DEV |
| 2084 | 5.0 | 2023-07-20 | DEV |
| 2088 | 5.0 | 2023-07-24 | DEV |
| 2089 | 5.0 | 2023-07-28 | RC1 |
| 2091 | 5.0 | 2023-08-18 | RC2 |
| 2092 | 5.0 | 2023-08-21 | RC3 |
| 2093 | 5.0 | 2023-08-22 | RC4 |
| 2094 | 5.1 | 2023-09-08 | DEV |
| 2095 | 5.1 | 2023-09-15 | DEV |

… (72 more rows in the original file)

## test\_case\_catalogue.csv

[Open the file](inputs/test_case_catalogue.csv) · CSV table, 32 KB

| case\_id | title | module | vent\_mode | critical | added\_in | est\_min |
|---|---|---|---|---|---|---|
| ALM-001 | High-temperature alarm trips at setpoint + 10 F | ALARM | Any | Y | 4.6 | 25 |
| ALM-002 | High-temperature alarm trips on one probe of six | ALARM | Any | Y | 4.6 | 10 |
| ALM-003 | High-temperature alarm re-arms after acknowledge | ALARM | Any | Y | 4.6 | 10 |
| ALM-004 | High-temperature alarm follows age-adjusted limit | ALARM | Any | N | 4.6 | 8 |
| ALM-005 | High-temperature alarm horn within 5 s | ALARM | Any | Y | 4.6 | 8 |
| ALM-006 | Low-temperature alarm trips at setpoint - 8 F | ALARM | Any | Y | 4.6 | 8 |
| ALM-007 | Low-temperature alarm delays 2 min | ALARM | Any | Y | 4.6 | 25 |
| ALM-008 | Low-temperature alarm clears at - 6 F | ALARM | Any | N | 4.6 | 6 |
| ALM-009 | Dial-out reaches first contact within 60 s | ALARM | Any | Y | 4.6 | 10 |
| ALM-010 | Dial-out reaches second contact when first does not answer, mains lost | ALARM | Any | Y | 4.6 | 12 |
| ALM-011 | Dial-out repeats until acknowledged | ALARM | Any | Y | 4.6 | 15 |
| ALM-012 | Dial-out runs on battery 4 h | ALARM | Any | N | 4.6 | 15 |
| ALM-013 | Dial-out reports house number correctly | ALARM | Any | Y | 4.6 | 8 |
| ALM-014 | Dial-out falls back to cellular when line is down | ALARM | Any | Y | 4.6 | 8 |
| ALM-015 | Power-fail alarm trips at 30 s | ALARM | Any | Y | 4.6 | 15 |
| ALM-016 | Power-fail alarm clears on return | ALARM | Any | N | 4.6 | 20 |
| ALM-017 | Power-fail alarm logs start and end | ALARM | Any | Y | 4.6 | 20 |
| ALM-018 | Static-pressure alarm trips at 0.15 in w.c. | ALARM | Any | Y | 4.6 | 15 |
| ALM-019 | Static-pressure alarm ignored during inlet calibration | ALARM | Any | Y | 4.6 | 6 |
| ALM-020 | Static-pressure alarm trips on low pressure in tunnel | ALARM | Any | N | 4.6 | 25 |
| ALM-021 | High-temperature alarm trips at setpoint + 10 F; 2-probe house | ALARM | Any | Y | 4.6 | 10 |
| ALM-022 | High-temperature alarm trips on one probe of six; 2-probe house | ALARM | Any | Y | 4.6 | 6 |
| ALM-023 | High-temperature alarm re-arms after acknowledge; 2-probe house | ALARM | Any | Y | 4.6 | 25 |
| ALM-024 | High-temperature alarm follows age-adjusted limit; 2-probe house | ALARM | Any | N | 4.6 | 12 |
| ALM-025 | High-temperature alarm horn within 5 s; 2-probe house | ALARM | Any | Y | 4.6 | 8 |
| ALM-026 | Low-temperature alarm trips at setpoint - 8 F; 2-probe house | ALARM | Any | Y | 4.6 | 25 |
| ALM-027 | Low-temperature alarm delays 2 min; 2-probe house | ALARM | Any | Y | 4.6 | 25 |
| ALM-028 | Low-temperature alarm clears at - 6 F; 2-probe house | ALARM | Any | N | 4.6 | 8 |
| ALM-029 | Dial-out reaches first contact within 60 s; 2-probe house | ALARM | Any | Y | 4.6 | 15 |
| ALM-030 | Dial-out reaches second contact when first does not answer, mains lost; 2-probe house | ALARM | Any | Y | 4.6 | 25 |
| ALM-031 | Dial-out repeats until acknowledged; 2-probe house | ALARM | Any | Y | 4.6 | 12 |
| ALM-032 | Dial-out runs on battery 4 h; 2-probe house | ALARM | Any | N | 4.6 | 8 |
| ALM-033 | Dial-out reports house number correctly; 2-probe house | ALARM | Any | Y | 4.6 | 10 |
| ALM-034 | Dial-out falls back to cellular when line is down; 2-probe house | ALARM | Any | Y | 4.6 | 10 |
| ALM-035 | Power-fail alarm trips at 30 s; 2-probe house | ALARM | Any | Y | 4.6 | 6 |
| ALM-036 | Power-fail alarm clears on return; 2-probe house | ALARM | Any | N | 4.6 | 6 |
| ALM-037 | Power-fail alarm logs start and end; 2-probe house | ALARM | Any | Y | 4.6 | 15 |
| ALM-038 | Static-pressure alarm trips at 0.15 in w.c.; 2-probe house | ALARM | Any | Y | 4.6 | 25 |
| ALM-039 | Static-pressure alarm ignored during inlet calibration; 2-probe house | ALARM | Any | Y | 4.6 | 10 |
| ALM-040 | Static-pressure alarm trips on low pressure in tunnel; 2-probe house | ALARM | Any | N | 4.6 | 15 |
| ALM-041 | High-temperature alarm trips at setpoint + 10 F; 6-probe house | ALARM | Any | Y | 4.6 | 12 |
| ALM-042 | High-temperature alarm trips on one probe of six; 6-probe house | ALARM | Any | Y | 4.6 | 8 |
| ALM-043 | High-temperature alarm re-arms after acknowledge; 6-probe house | ALARM | Any | Y | 4.6 | 8 |
| ALM-044 | High-temperature alarm follows age-adjusted limit; 6-probe house | ALARM | Any | N | 4.6 | 8 |
| ALM-045 | High-temperature alarm horn within 5 s; 6-probe house | ALARM | Any | Y | 4.6 | 6 |
| ALM-046 | Low-temperature alarm trips at setpoint - 8 F; 6-probe house | ALARM | Any | Y | 4.6 | 6 |
| ALM-047 | Low-temperature alarm delays 2 min; 6-probe house | ALARM | Any | Y | 4.6 | 25 |
| ALM-048 | Low-temperature alarm clears at - 6 F; 6-probe house | ALARM | Any | N | 4.6 | 8 |
| ALM-049 | Dial-out reaches first contact within 60 s; 6-probe house | ALARM | Any | Y | 4.6 | 20 |
| ALM-050 | Dial-out reaches second contact when first does not answer, mains lost; 6-probe house | ALARM | Any | Y | 4.6 | 15 |
| ALM-051 | Dial-out repeats until acknowledged; 6-probe house | ALARM | Any | Y | 4.6 | 12 |
| ALM-052 | Dial-out runs on battery 4 h; 6-probe house | ALARM | Any | N | 4.6 | 15 |
| ALM-053 | Dial-out reports house number correctly; 6-probe house | ALARM | Any | Y | 4.6 | 20 |
| ALM-054 | Dial-out falls back to cellular when line is down; 6-probe house | ALARM | Any | Y | 4.6 | 15 |
| COM-001 | Portal sync resumes after 24 h offline | COMM | Any | N | 4.6 | 6 |
| COM-002 | Portal uploads 15-min history | COMM | Any | N | 4.6 | 6 |
| COM-003 | Portal rejects expired certificate | COMM | Any | N | 4.6 | 25 |
| COM-004 | Portal shows last contact time | COMM | Any | N | 4.6 | 25 |
| COM-005 | Portal pushes setpoint change with confirmation | COMM | Any | N | 4.6 | 20 |

… (383 more rows in the original file)

## test\_executions.csv

[Open the file](inputs/test_executions.csv) · CSV table, 1,000 KB

| exec\_id | executed | release | build | suite | case\_id | hw\_rev | bench | attempt | result | tester | note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 60101 | 2022-05-16 07:04 | 4.6 | 2011 | FULL | ALM-039 | B | B04 | 1 | Pass | sgreene |   |
| 60102 | 2022-05-16 07:17 | 4.6 | 2011 | FULL | ALM-025 | C | B12 | 1 | Pass | sgreene |   |
| 60103 | 2022-05-16 07:24 | 4.6 | 2011 | FULL | ALM-014 | B | B06 | 1 | Pass | tlab2 |   |
| 60104 | 2022-05-16 07:26 | 4.6 | 2011 | FULL | ALM-006 | C | B10 | 1 | Pass | sgreene |   |
| 60105 | 2022-05-16 07:27 | 4.6 | 2011 | FULL | ALM-017 | B | B01 | 1 | Pass | sgreene |   |
| 60106 | 2022-05-16 07:31 | 4.6 | 2011 | FULL | ALM-007 | C | B09 | 1 | Pass | tlab3 |   |
| 60107 | 2022-05-16 07:33 | 4.6 | 2011 | FULL | ALM-005 | B | B02 | 1 | Pass | tlab3 |   |
| 60108 | 2022-05-16 07:41 | 4.6 | 2011 | FULL | ALM-050 | B | B02 | 1 | Pass | sgreene |   |
| 60109 | 2022-05-16 07:44 | 4.6 | 2011 | FULL | ALM-005 | C | B10 | 1 | Pass | tlab3 |   |
| 60110 | 2022-05-16 07:44 | 4.6 | 2011 | FULL | ALM-020 | C | B10 | 1 | Pass | tlab2 |   |
| 60111 | 2022-05-16 07:48 | 4.6 | 2011 | FULL | ALM-037 | C | B07 | 1 | Pass | tlab2 |   |
| 60112 | 2022-05-16 07:49 | 4.6 | 2011 | FULL | ALM-012 | C | B11 | 1 | Pass | sgreene |   |
| 60113 | 2022-05-16 07:59 | 4.6 | 2011 | FULL | ALM-032 | C | B08 | 1 | Pass | sgreene |   |
| 60114 | 2022-05-16 08:09 | 4.6 | 2011 | FULL | ALM-054 | C | B11 | 1 | Pass | tlab3 |   |
| 60115 | 2022-05-16 08:10 | 4.6 | 2011 | FULL | ALM-032 | B | B04 | 1 | Pass | sgreene |   |
| 60116 | 2022-05-16 08:27 | 4.6 | 2011 | FULL | ALM-029 | B | B03 | 1 | Pass | tlab3 |   |
| 60117 | 2022-05-16 08:28 | 4.6 | 2011 | FULL | ALM-043 | C | B12 | 1 | Pass | sgreene |   |
| 60118 | 2022-05-16 08:36 | 4.6 | 2011 | FULL | ALM-039 | C | B07 | 1 | Pass | tlab3 |   |
| 60119 | 2022-05-16 08:39 | 4.6 | 2011 | FULL | ALM-034 | C | B12 | 1 | Pass | tlab2 |   |
| 60120 | 2022-05-16 08:41 | 4.6 | 2011 | FULL | ALM-042 | B | B05 | 1 | Pass | sgreene |   |
| 60121 | 2022-05-16 08:49 | 4.6 | 2011 | FULL | ALM-045 | C | B11 | 1 | Pass | sgreene |   |
| 60122 | 2022-05-16 08:56 | 4.6 | 2011 | FULL | ALM-049 | C | B07 | 1 | Pass | sgreene |   |
| 60123 | 2022-05-16 09:07 | 4.6 | 2011 | FULL | ALM-049 | B | B05 | 1 | Pass | sgreene |   |
| 60124 | 2022-05-16 09:27 | 4.6 | 2011 | FULL | ALM-044 | B | B04 | 1 | Pass | sgreene |   |
| 60125 | 2022-05-16 09:38 | 4.6 | 2011 | FULL | ALM-046 | B | B01 | 1 | Pass | sgreene |   |
| 60126 | 2022-05-16 09:46 | 4.6 | 2011 | FULL | ALM-042 | C | B11 | 1 | Pass | tlab2 |   |
| 60127 | 2022-05-16 10:02 | 4.6 | 2011 | FULL | ALM-010 | C | B10 | 1 | Pass | tlab3 |   |
| 60128 | 2022-05-16 10:16 | 4.6 | 2011 | FULL | ALM-013 | C | B08 | 1 | Pass | tlab3 |   |
| 60129 | 2022-05-16 10:20 | 4.6 | 2011 | FULL | ALM-024 | B | B02 | 1 | Pass | sgreene |   |
| 60130 | 2022-05-16 10:22 | 4.6 | 2011 | FULL | ALM-045 | B | B02 | 1 | Pass | tlab2 |   |
| 60131 | 2022-05-16 10:27 | 4.6 | 2011 | FULL | ALM-002 | C | B07 | 1 | Pass | tlab2 |   |
| 60132 | 2022-05-16 10:40 | 4.6 | 2011 | FULL | ALM-001 | B | B03 | 1 | Pass | tlab2 |   |
| 60133 | 2022-05-16 10:52 | 4.6 | 2011 | FULL | ALM-051 | B | B06 | 1 | Pass | tlab2 |   |
| 60134 | 2022-05-16 10:59 | 4.6 | 2011 | FULL | ALM-033 | C | B08 | 1 | Pass | tlab3 |   |
| 60135 | 2022-05-16 11:03 | 4.6 | 2011 | FULL | ALM-003 | C | B07 | 1 | Pass | tlab2 |   |
| 60136 | 2022-05-16 11:07 | 4.6 | 2011 | FULL | ALM-040 | B | B04 | 1 | Pass | tlab3 |   |
| 60137 | 2022-05-16 11:17 | 4.6 | 2011 | FULL | ALM-025 | B | B05 | 1 | Pass | sgreene |   |
| 60138 | 2022-05-16 11:17 | 4.6 | 2011 | FULL | ALM-026 | B | B01 | 1 | Pass | tlab3 |   |
| 60139 | 2022-05-16 11:28 | 4.6 | 2011 | FULL | ALM-036 | B | B03 | 1 | Pass | sgreene |   |
| 60140 | 2022-05-16 11:28 | 4.6 | 2011 | FULL | ALM-036 | C | B08 | 1 | Pass | tlab2 |   |
| 60141 | 2022-05-16 11:29 | 4.6 | 2011 | FULL | ALM-019 | B | B05 | 1 | Pass | sgreene |   |
| 60142 | 2022-05-16 11:58 | 4.6 | 2011 | FULL | ALM-030 | B | B04 | 1 | Pass | sgreene |   |
| 60143 | 2022-05-16 12:06 | 4.6 | 2011 | FULL | ALM-009 | C | B11 | 1 | Pass | tlab2 |   |
| 60144 | 2022-05-16 12:09 | 4.6 | 2011 | FULL | ALM-054 | B | B03 | 1 | Pass | sgreene |   |
| 60145 | 2022-05-16 12:12 | 4.6 | 2011 | FULL | ALM-027 | C | B09 | 1 | Pass | tlab3 |   |
| 60146 | 2022-05-16 12:25 | 4.6 | 2011 | FULL | ALM-015 | B | B03 | 1 | Pass | tlab2 |   |
| 60147 | 2022-05-16 12:25 | 4.6 | 2011 | FULL | ALM-015 | C | B09 | 1 | Pass | sgreene |   |
| 60148 | 2022-05-16 12:27 | 4.6 | 2011 | FULL | ALM-012 | B | B05 | 1 | Pass | tlab3 |   |
| 60149 | 2022-05-16 12:37 | 4.6 | 2011 | FULL | ALM-013 | B | B01 | 1 | Pass | sgreene |   |
| 60150 | 2022-05-16 12:45 | 4.6 | 2011 | FULL | ALM-034 | B | B03 | 1 | Pass | tlab2 |   |
| 60151 | 2022-05-16 12:51 | 4.6 | 2011 | FULL | ALM-021 | C | B11 | 1 | Pass | sgreene |   |
| 60152 | 2022-05-16 12:57 | 4.6 | 2011 | FULL | ALM-053 | B | B05 | 1 | Pass | sgreene |   |
| 60153 | 2022-05-16 13:07 | 4.6 | 2011 | FULL | ALM-011 | B | B02 | 1 | Pass | sgreene |   |
| 60154 | 2022-05-16 13:26 | 4.6 | 2011 | FULL | ALM-009 | B | B01 | 1 | Pass | sgreene |   |
| 60155 | 2022-05-16 13:32 | 4.6 | 2011 | FULL | ALM-052 | C | B12 | 1 | Pass | tlab2 |   |
| 60156 | 2022-05-16 13:33 | 4.6 | 2011 | FULL | ALM-011 | C | B10 | 1 | Pass | tlab2 |   |
| 60157 | 2022-05-16 13:47 | 4.6 | 2011 | FULL | ALM-026 | C | B12 | 1 | Pass | sgreene |   |
| 60158 | 2022-05-16 13:47 | 4.6 | 2011 | FULL | ALM-023 | B | B01 | 1 | Pass | tlab2 |   |
| 60159 | 2022-05-16 13:57 | 4.6 | 2011 | FULL | ALM-004 | B | B03 | 1 | Pass | sgreene |   |

… (15,149 more rows in the original file)

## tradewater\_house\_list.xlsx

[Open the file](inputs/tradewater_house_list.xlsx) · Excel workbook, 27 KB

**Sheet: Houses**

| Tradewater Farms, PR-40 house list. Dates as of 18 May 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Farm | Farm name | County | House | Length ft | HW rev | Firmware | Backup thermostat | Backup last tested | Separate alarm dialer | Last catch | Placed | Planned catch | Next placement | Note |
| TW-001 | Glenville | Henderson | 1 | 500 | C | 5.6 | N |   | Y | 2026-04-29 |   |   | 2026-05-19 |   |
| TW-001 | Glenville | Henderson | 2 | 500 | C | 5.6 | N |   | Y |   | 2026-05-18 | 2026-07-06 | 2026-07-22 |   |
| TW-001 | Glenville | Henderson | 3 | 500 | C | 5.6 | N |   | Y |   | 2026-05-17 | 2026-07-05 | 2026-07-21 |   |
| TW-002 | Lisman | Muhlenberg | 1 | 500 | C | 5.6 | N |   | N | 2026-05-08 |   |   | 2026-05-20 |   |
| TW-002 | Lisman | Muhlenberg | 2 | 500 | C | 5.6 | N |   | N | 2026-05-07 |   |   | 2026-05-19 |   |
| TW-002 | Lisman | Muhlenberg | 3 | 500 | C | 5.6 | N |   | N | 2026-05-08 |   |   | 2026-05-20 |   |
| TW-002 | Lisman | Muhlenberg | 4 | 500 | C | 5.6 | N |   | N | 2026-05-07 |   |   | 2026-05-19 |   |
| TW-003 | Elk Creek | Hopkins | 1 | 400 | C | 5.6 | N |   | Y |   | 2026-05-05 | 2026-06-23 | 2026-07-09 |   |
| TW-003 | Elk Creek | Hopkins | 2 | 400 | C | 5.6 | N |   | Y |   | 2026-05-03 | 2026-06-21 | 2026-07-07 |   |
| TW-003 | Elk Creek | Hopkins | 3 | 400 | C | 5.6 | N |   | Y |   | 2026-05-04 | 2026-06-22 | 2026-07-08 |   |
| TW-003 | Elk Creek | Hopkins | 4 | 400 | C | 5.6 | N |   | Y |   | 2026-05-04 | 2026-06-22 | 2026-07-08 |   |
| TW-004 | Rumsey | Union | 1 | 500 | C | 5.6 | Y | 2026-01-23 | Y | 2026-05-08 |   |   | 2026-05-26 | New curtain machine April |
| TW-004 | Rumsey | Union | 2 | 500 | C | 5.6 | Y | 2026-01-23 | Y | 2026-05-09 |   |   | 2026-05-27 |   |
| TW-004 | Rumsey | Union | 3 | 500 | C | 5.6 | Y | 2026-01-23 | Y | 2026-05-07 |   |   | 2026-05-25 |   |
| TW-004 | Rumsey | Union | 4 | 500 | C | 5.6 | Y | 2026-01-23 | Y | 2026-05-09 |   |   | 2026-05-27 |   |
| TW-004 | Rumsey | Union | 5 | 500 | C | 5.6 | Y | 2026-01-23 | Y | 2026-05-07 |   |   | 2026-05-25 |   |
| TW-004 | Rumsey | Union | 6 | 500 | C | 5.6 | Y | 2026-01-23 | Y | 2026-05-09 |   |   | 2026-05-27 |   |
| TW-005 | Old Sebree Road | Hopkins | 1 | 400 | C | 5.6 | N |   | Y |   | 2026-04-25 | 2026-06-15 | 2026-06-30 |   |
| TW-005 | Old Sebree Road | Hopkins | 2 | 400 | C | 5.6 | N |   | Y |   | 2026-04-26 | 2026-06-16 | 2026-07-01 |   |
| TW-006 | Wheatcroft | Hopkins | 1 | 400 | D | 5.6 | N |   | N |   | 2026-04-03 | 2026-05-19 | 2026-06-01 |   |
| TW-006 | Wheatcroft | Hopkins | 2 | 400 | D | 5.6 | N |   | N | 2026-05-17 |   |   | 2026-05-30 |   |
| TW-007 | Buttonsberry | Muhlenberg | 1 | 500 | C | 5.6 | N |   | Y |   | 2026-05-12 | 2026-06-28 | 2026-07-11 |   |
| TW-007 | Buttonsberry | Muhlenberg | 2 | 500 | C | 5.6 | N |   | Y |   | 2026-05-14 | 2026-06-30 | 2026-07-13 |   |
| TW-007 | Buttonsberry | Muhlenberg | 3 | 500 | C | 5.6 | N |   | Y |   | 2026-05-12 | 2026-06-28 | 2026-07-11 |   |
| TW-007 | Buttonsberry | Muhlenberg | 4 | 500 | C | 5.6 | N |   | Y |   | 2026-05-12 | 2026-06-28 | 2026-07-11 |   |
| TW-007 | Buttonsberry | Muhlenberg | 5 | 500 | C | 5.6 | N |   | Y |   | 2026-05-13 | 2026-06-29 | 2026-07-12 |   |
| TW-007 | Buttonsberry | Muhlenberg | 6 | 500 | C | 5.6 | N |   | Y |   | 2026-05-14 | 2026-06-30 | 2026-07-13 |   |
| TW-007 | Buttonsberry | Muhlenberg | 7 | 500 | C | 5.6 | N |   | Y |   | 2026-05-13 | 2026-06-29 | 2026-07-12 |   |
| TW-007 | Buttonsberry | Muhlenberg | 8 | 500 | C | 5.6 | N |   | Y |   | 2026-05-13 | 2026-06-29 | 2026-07-12 |   |
| TW-008 | Weirs Creek | Hopkins | 1 | 500 | D | 5.6 | Y | 2026-04-19 | Y |   | 2026-04-01 | 2026-05-21 | 2026-06-07 |   |
| TW-008 | Weirs Creek | Hopkins | 2 | 500 | D | 5.6 | Y | 2026-04-19 | Y |   | 2026-03-31 | 2026-05-20 | 2026-06-06 | Gate code from office |
| TW-008 | Weirs Creek | Hopkins | 3 | 500 | D | 5.6 | Y | 2026-04-19 | Y |   | 2026-04-01 | 2026-05-21 | 2026-06-07 |   |
| TW-008 | Weirs Creek | Hopkins | 4 | 500 | D | 5.6 | Y | 2026-04-19 | Y |   | 2026-04-02 | 2026-05-22 | 2026-06-08 |   |
| TW-009 | Beulah Church | Hopkins | 1 | 600 | C | 5.6 | Y | 2026-04-04 | Y |   | 2026-04-25 | 2026-06-14 | 2026-07-02 |   |
| TW-009 | Beulah Church | Hopkins | 2 | 600 | C | 5.6 | Y | 2026-04-04 | Y |   | 2026-04-26 | 2026-06-15 | 2026-07-03 |   |
| TW-010 | Pratt Hollow | Hopkins | 1 | 500 | B | 5.6 | Y | 2026-03-07 | N |   | 2026-03-28 | 2026-05-19 | 2026-06-06 |   |
| TW-010 | Pratt Hollow | Hopkins | 2 | 500 | B | 5.6 | Y | 2026-03-07 | N |   | 2026-03-29 | 2026-05-20 | 2026-06-07 |   |
| TW-010 | Pratt Hollow | Hopkins | 3 | 500 | B | 5.6 | Y | 2026-03-07 | N | 2026-05-18 |   |   | 2026-06-05 |   |
| TW-010 | Pratt Hollow | Hopkins | 4 | 500 | B | 5.6 | Y | 2026-03-07 | N |   | 2026-03-28 | 2026-05-19 | 2026-06-06 |   |
| TW-011 | Jewel City | Union | 1 | 500 | B | 5.6 | N |   | N |   | 2026-05-15 | 2026-07-04 | 2026-07-19 |   |
| TW-011 | Jewel City | Union | 2 | 500 | C | 5.6 | N |   | N |   | 2026-05-15 | 2026-07-04 | 2026-07-19 | House 2 shares meter |
| TW-012 | Island Station | Hopkins | 1 | 400 | C | 5.6 | N |   | N | 2026-05-05 |   |   | 2026-05-20 |   |
| TW-012 | Island Station | Hopkins | 2 | 400 | C | 5.6 | N |   | N | 2026-05-06 |   |   | 2026-05-21 |   |
| TW-012 | Island Station | Hopkins | 3 | 400 | C | 5.6 | N |   | N | 2026-05-07 |   |   | 2026-05-22 |   |
| TW-012 | Island Station | Hopkins | 4 | 400 | C | 5.6 | N |   | N | 2026-05-07 |   |   | 2026-05-22 |   |
| TW-012 | Island Station | Hopkins | 5 | 400 | C | 5.6 | N |   | N | 2026-05-05 |   |   | 2026-05-20 |   |
| TW-012 | Island Station | Hopkins | 6 | 400 | C | 5.6 | N |   | N | 2026-05-07 |   |   | 2026-05-22 |   |
| TW-013 | Vaughn Ridge | Hopkins | 1 | 600 | C | 5.6 | N |   | N |   | 2026-05-16 | 2026-07-01 | 2026-07-20 |   |
| TW-013 | Vaughn Ridge | Hopkins | 2 | 600 | C | 5.6 | N |   | N |   | 2026-05-16 | 2026-07-01 | 2026-07-20 |   |
| TW-013 | Vaughn Ridge | Hopkins | 3 | 600 | C | 5.6 | N |   | N |   | 2026-05-16 | 2026-07-01 | 2026-07-20 |   |
| TW-013 | Vaughn Ridge | Hopkins | 4 | 600 | B | 5.6 | N |   | N |   | 2026-05-14 | 2026-06-29 | 2026-07-18 |   |
| TW-013 | Vaughn Ridge | Hopkins | 5 | 600 | B | 5.6 | N |   | N |   | 2026-05-14 | 2026-06-29 | 2026-07-18 |   |
| TW-014 | Deer Creek | Henderson | 1 | 600 | D | 5.6 | N |   | Y |   | 2026-04-03 | 2026-05-22 | 2026-06-10 |   |
| TW-014 | Deer Creek | Henderson | 2 | 600 | D | 5.6 | N |   | Y |   | 2026-04-03 | 2026-05-22 | 2026-06-10 |   |
| TW-014 | Deer Creek | Henderson | 3 | 600 | D | 5.6 | N |   | Y |   | 2026-04-03 | 2026-05-22 | 2026-06-10 |   |
| TW-014 | Deer Creek | Henderson | 4 | 600 | D | 5.6 | N |   | Y |   | 2026-04-04 | 2026-05-23 | 2026-06-11 | Generator on order |
| TW-014 | Deer Creek | Henderson | 5 | 600 | D | 5.6 | N |   | Y |   | 2026-04-03 | 2026-05-22 | 2026-06-10 |   |
| TW-015 | Nebo Road | Union | 1 | 400 | C | 5.6 | N |   | N |   | 2026-04-08 | 2026-05-29 | 2026-06-18 |   |

… (354 more rows in the original file)
