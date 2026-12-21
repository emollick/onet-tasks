# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AquaView\_HMI\_Style\_Guide\_WW-HMI-02\_r5.docx

[Open the file](inputs/AquaView_HMI_Style_Guide_WW-HMI-02_r5.docx) · Word document, 125 KB

Mirasol Public Utilities Board, Water/Wastewater Division  
WW-HMI-02, Rev 5, September 18, 2023  
Prepared by P. Nakamura and T. Myers

#### 1. Where this applies

All AquaView screens: water operations desk, North and South plant control rooms, and the field tablets. They all run the same project file, so a change to the object library shows up everywhere.

#### 2. Equipment status colors

Screens have a light gray background. Pumps and valves are filled with the status color. The shape of the symbol does not change with status.

| **Color**         | **Meaning**                                                                                 |
|-------------------|---------------------------------------------------------------------------------------------|
| Green             | Pump, blower or generator running. Valve open. Utility power normal. Communications normal. |
| Red               | Pump, blower or generator stopped. Valve closed. Utility power lost.                        |
| Flashing green    | Starting or opening, not yet proven                                                         |
| Flashing red      | Stopping or closing, not yet proven                                                         |
| Yellow box with H | In HAND, out of automatic control                                                           |
| Magenta           | Communication failure or bad signal. Last value held.                                       |
| Gray              | Out of service. Operator can disregard.                                                     |
| Blue              | Water. Pipes and tank contents.                                                             |

The pilot lights on pump station and lift station panels follow the same convention, green for running and red for stopped. LOCAL / REMOTE is shown as text. In LOCAL the operator cannot start or stop the equipment from the screen.

#### 3. Operating equipment

Left-click a pump or valve to open its faceplate. START, STOP, OPEN and CLOSE take effect as soon as they are clicked. CANCEL is at lower left; the action buttons are at lower right.

(picture)

Figure 1. Pump faceplate.

To change a setpoint, click in the white box and type the value, or roll the mouse wheel to step it up or down by one unit. The new value is sent when you press Enter or click anywhere else.

#### 4. Keyboard and mouse

| **Input**   | **Action**                                                       |
|-------------|------------------------------------------------------------------|
| F4          | Close faceplate                                                  |
| F5          | Refresh screen                                                   |
| F7          | Trends                                                           |
| F8          | Previous screen                                                  |
| F9          | Print screen                                                     |
| F10         | Acknowledge all alarms, every site                               |
| F12         | Overview                                                         |
| Left click  | Open faceplate                                                   |
| Right click | Acknowledge the alarm on that object                             |
| Wheel       | Scroll the screen. Over an active setpoint box, steps the value. |

#### 5. Alarms

| **Level** | **Name** | **Operator response** | **Row color** | **Sound**                                           |
|-----------|----------|-----------------------|---------------|-----------------------------------------------------|
| 4         | Critical | Under 5 min           | Red           | Single chime, 600 Hz, every 30 s until acknowledged |
| 3         | High     | Within 15 min         | Orange        | Three beeps, 1000 Hz, once                          |
| 2         | Medium   | Before end of shift   | Yellow        | Three beeps, 1000 Hz, once                          |
| 1         | Low      | Note on shift report  | White         | Fast two-tone warble, 800/1000 Hz, 2 s              |

Level 4 is the most urgent. All four levels show on the alarm list, sound, and need an acknowledge. New alarms are added at the bottom of the list. Rows stay solid; an unacknowledged alarm has an asterisk at the left end of the row. The last three alarms show in the banner.

#### 6. Time, units and text

Local time, 12-hour clock, month/day/year. The same format is used in the alarm log and exports. Flow in MGD, pressure in psi, level in ft, chlorine residual in mg/L. Trends run left to right with the newest value at the right edge.

| **Text class**             | **Cap height, pixels** |
|----------------------------|------------------------|
| Screen title, live values  | 15                     |
| Alarm list and banner rows | 14                     |
| Equipment tags and labels  | 11                     |
| Wall display, tank levels  | 28                     |
| Wall display, site names   | 24                     |

Screens are built at 1920 x 1080, one screen per monitor, with no scaling.

#### 7. Log-in

After 15 minutes with no mouse or keyboard activity the station logs out and shows the log-in page. Alarms keep sounding. The alarm list and process screens come back after log-in.

#### 8. Site and tag abbreviations

| **Abbrev.** | **Meaning**                                                         | **Abbrev.** | **Meaning**                         |
|-------------|---------------------------------------------------------------------|-------------|-------------------------------------|
| BP          | Booster pump                                                        | LS          | Lift station, 01 to 38              |
| BPS         | Booster pump station, 01 to 09. "Station 7" on the radio is BPS-07. | NWTP / SWTP | North / South Water Treatment Plant |
| DV / SV     | Discharge / suction valve                                           | OOS         | Out of service                      |
| EST         | Elevated storage tank, 1 to 4                                       | PS          | Pressure switch                     |
| HOLD        | PID loop output held at last value                                  | TS          | Temperature switch                  |
| HH / LL     | High-high / low-low limit                                           | WW          | Wet well                            |

#### Figure 2. Typical process screen, BPS-07

(picture)

Captured 04/23/2026.

## GridSight\_Display\_Standard\_ED-STD-014\_r3.pdf

[Open the file](inputs/GridSight_Display_Standard_ED-STD-014_r3.pdf) · PDF, 109 KB

```
--- page 1 of 4 ---
Mirasol Public Utilities Board   ED-STD-014 Rev 3
Page 1
GridSight ADMS 11.4: Operator Display Standard
Mirasol Public Utilities Board, Electric Division
Document
Revision
Effective
Owner
Approved
ED-STD-014
3
02/12/2024
T. Myers, SCADA
R. Mills, Electric Dispatch
1. Scope
Covers every operator-facing display on the electric dispatch desk: one-lines, tabular displays, alarm list and the
wall map. The device state profile is the GridSight "North American utility" profile and is the same one used by our
mutual-aid partners and on the substation control panels.
2. Device symbols and colors
Displays use a black background. State is shown by color and by fill.
Symbol
Meaning
Breaker, switch, recloser or cap bank CLOSED. Solid red square.
Breaker, switch, recloser or cap bank OPEN. Hollow green square.
Line or bus energized. Red.
Line section de-energized. Gray.
Symbol flashing: device changed state and the change has not been acknowledged. Stops on acknowledge.
HOLD
Clearance tag (HOLD, HOT LINE, CAUTION). Magenta. The device is tagged and must not be operated.
?
Telemetry failed. Gray with "?". Last known value shown; actual state unknown.
M
State entered by hand by the dispatcher. Blue with "M".
LOCAL / REMOTE is shown as text. In LOCAL the dispatcher cannot operate the device.
3. Supervisory control
All controls are select, check, execute:
a) Left-click the device. The control window opens.
b) Choose TRIP or CLOSE. The system sends the selection to the RTU and waits for the check-back. The window
then shows ARMED with a 20 second countdown.
c) Press EXECUTE or F10. If the countdown runs out the selection clears and nothing operates.
EXECUTE is at lower left, CANCEL at lower right. The control window accepts F10 as long as GridSight has
keyboard focus.

--- page 2 of 4 ---
Mirasol Public Utilities Board   ED-STD-014 Rev 3
Page 2
Figure 1. Control window, armed.
4. Keyboard and mouse
Input
Action
F4
Silence horn
F5
Acknowledge the selected alarm
F7
Open alarm list
F8
Clear device selection
F9
Open tag window
F10
Execute armed control
F12
Home display
Left click
Select device, open control window
Right click
Tag and information menu
Wheel
Zoom in and out
5. Alarms
Priority
Use
Expected response
List color
Sound
1
Outage, equipment damage or safety
Immediately, under 5
min
Red text
Fast two-tone warble,
800/1000 Hz, repeats until
silenced
2
Abnormal, will get worse
Within 15 min
Yellow text
Three beeps, 1000 Hz, once
3
Needs attention this shift
Before end of shift
White text
Single chime, 600 Hz, once
4
Journal. Written to the log only. Not
shown on the alarm list, no sound, no
acknowledge.
None
n/a
None
Priority 1 is the most urgent. The alarm list puts the newest alarm at the top. Unacknowledged rows flash. Alarms
are acknowledged one at a time or by selected page. The last three alarms are repeated in the banner on every
display.
6. Time, units and text
Time is UTC, 24-hour, ISO format, with a trailing Z. The log and exports are always UTC. Power in MW and MVAR,
voltage in kV, current in A. Trends run left to right with the newest value at the right edge.
Text class
Cap height, pixels
Where used
Banner and alarm list
15
Banner, alarm list rows
Live values
14
MW, A, kV, tap position
Device labels
12
Breaker, switch, feeder and bus names

--- page 3 of 4 ---
Mirasol Public Utilities Board   ED-STD-014 Rev 3
Page 3
Text class
Cap height, pixels
Where used
Wall map, station names
24
Wall map only
Wall map, live values
20
Wall map only
Displays are drawn at 1920 x 1080. One display fills one monitor. On a higher-resolution monitor the client draws
pixel for pixel unless the scaling setting is used.
7. Session
The dispatch desk stays logged in. There is no idle time-out on DSP positions.
8. Abbreviations in device names
Abbrev.
Meaning
Abbrev.
Meaning
AOR
Area of responsibility
LTC
Load tap changer
BP
Bypass switch
OOS
Out of step
CAP
Capacitor bank
PS
Pole-top switch
CB
Circuit breaker
RCL
Recloser
CS
Circuit switcher
SUB 01 to 09
Substations. "Station 7" on the radio is
SUB 07 North.
F0704
Substation 07, feeder 04
TIE
Bus tie breaker
LS
Line switch
TS
Transfer switch

--- page 4 of 4 ---
Mirasol Public Utilities Board   ED-STD-014 Rev 3
Page 4
Figure 2. Typical one-line, SUB 07 North, captured 04/23/2026
Feeder F0704 is the normal supply to the North Water Treatment Plant. Feeder F0505 supplies Booster Pump Station 07. Feeder
F0206 supplies Lift Station 14. (Figure replaced 04/24/2026, no change to text.)
```

## HMI\_change\_options\_2026-05-06.xlsx

[Open the file](inputs/HMI_change_options_2026-05-06.xlsx) · Excel workbook, 8 KB

**Sheet: Options**

| HMI and console change options |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Compiled by T. Myers, SCADA, 05/06/2026. Vendor answers from GridSight support case 55218 (04/30) and Gabriel Holmes, Delta Vista Automation, AquaView integrator (05/04). |   |   |   |   |   |   |   |   |
| Vendor prices are fixed quotes, good through 07/31/2026. Lead time runs from purchase order, or from go-ahead for in-house work. In-house hours are MPUB staff time and do not come out of the project money. |   |   |   |   |   |   |   |   |
| No. | System | Change | Can it be done? | Done by | Price, USD | In-house hours | Lead time, weeks | Notes |
| G1 | GridSight | Device state colors and fill | Not in this version | Vendor | 38000 | 0 | n/a | Locked to the North American utility profile. Earliest is release 12, second quarter 2027. |
| G2 | GridSight | Show local time on displays | Yes | In-house | 0 | 1 | 1 | Per-position display setting, 24-hour local. Log and exports stay UTC. |
| G3 | GridSight | Reassign function keys or mouse buttons | No | Vendor | n/a | n/a | n/a | Fixed in the client. Not planned. |
| G4 | GridSight | Alarm sounds | Yes | In-house | 0 | 3 | 1 | Any WAV file per priority. |
| G5 | GridSight | Client scaling 100 / 125 / 150 % | Yes | In-house | 0 | 1 | 1 | Above 133 % a 1920 x 1080 display no longer fits a 2560 x 1440 monitor and the dispatcher has to pan. |
| G6 | GridSight | Put "E-" ahead of station and device names in lists and banner | Yes | In-house | 0 | 6 | 1 | Display only. Database names stay the same. |
| G7 | GridSight | On-delay or deadband on an alarm point | Yes | In-house | 0 | 2 | 1 | Hours are per point. RTU COMM FAIL takes a delay of 0 to 300 s. |
| G8 | GridSight | Wall map text size | Yes | In-house | 0 | 4 | 1 | Any size. Room on the map for live values up to 28 px cap height. |
| A1 | AquaView | Swap red and green in the present object library | Yes | In-house | 0 | 60 | 4 | One library for every client, so it also changes the plant control rooms and tablets. |
| A2 | AquaView | Replace the object library with the vendor grayscale library | Yes | Delta Vista | 11800 | 40 | 10 | Running or open: solid dark fill with text RUN or OPEN. Stopped or closed: hollow with text OFF or CLSD. Moving: text STARTING, STOPPING, no flash. Comm failure: hatched with "?". Out of service: dashed outline with text. Color is used for alarms only. All clients change. |
| A3 | AquaView | Confirm step on START / STOP / OPEN / CLOSE | Yes | Delta Vista | 3600 | 8 | 6 | Second window repeats the tag name and action. CONFIRM at lower left, CANCEL at lower right. |
| A4 | AquaView | Reassign function keys | Yes | In-house | 0 | 4 | 1 | Any key can be moved or turned off. Can be set per station. |
| A5 | AquaView | Right-click action | Yes | In-house | 0 | 1 | 1 | Can be turned off or set to open an information window. Can be set per station. |
| A6 | AquaView | Turn off mouse wheel on setpoint boxes | Yes | In-house | 0 | 2 | 1 |   |
| A7 | AquaView | Alarm sounds | Yes | In-house | 0 | 3 | 1 | Any WAV file per level. |
| A8 | AquaView | Alarm level label | Yes | In-house | 0 | 4 | 1 | Text label shown on the list can be anything, for example P1 to P4. Stored level numbers do not change. A level can also be set to log only. |
| A9 | AquaView | Newest alarm at top of list | Yes | In-house | 0 | 1 | 1 |   |
| A10 | AquaView | Night theme | Yes | In-house | 0 | 6 | 1 | Dark gray background. Mean screen luminance about 18 cd/m2 at the brightness used now. Works with either library. Can be set per station. |
| A11 | AquaView | Idle time-out | Yes | In-house | 0 | 1 | 1 | 15 to 720 min, or switch to view-only with alarms still on screen instead of logging out. Can be set per station. |
| A12 | AquaView | 24-hour clock | Yes | In-house | 0 | 1 | 1 | Local time only. UTC is not available. |
| A13 | AquaView | Put "W-" ahead of site and tag names in lists and banner | Yes | In-house | 0 | 12 | 2 | Display only. |
| A14 | AquaView | On-delay or deadband on an alarm point | Yes | In-house | 0 | 1 | 1 | Hours are per point. Delay 0 to 600 s, deadband in engineering units. LS-14 is set at 0 s and 0.1 ft now. |
| A15 | AquaView | Text size on screens | Yes | Delta Vista | 19500 | 30 | 16 | Means redrawing 74 screens. |
| C1 | Both | Single combined alarm window over both systems | Yes | Delta Vista | 64000 | 80 | 26 | Third-party middleware. Both systems stay as they are underneath. |
| C2 | Console | 27 in 1920 x 1080 monitors in place of 27 in 2560 x 1440 | Yes | Console supplier | 0 | 0 | 0 | No price change if the supplier hears before 06/30/2026. Pixel pitch 0.311 mm. |
| C3 | Console | Separate keyboard and mouse for each system in place of the software switch | Yes | Console supplier | 420 | 2 | 2 | Color-marked sets. Both fit on the worksurface. |
| C4 | Console | Separate alarm speaker for each system, left and right | Yes | Console supplier | 260 | 1 | 2 |   |
| C5 | Console | Change which screen goes on which monitor | Yes | In-house | 0 | 1 | 0 | Any screen can go on any monitor once both clients are loaded. |

## Ops\_console\_layout\_MPUB-OC-01\_revB.pdf

[Open the file](inputs/Ops_console_layout_MPUB-OC-01_revB.pdf) · PDF, 5 KB

```
M1
M2
M3
M4
D1
D2
Room wall, north
Seated eye point
Keyboard and mouse in front of M2 and M3
3,100 mm, eye to wall displays
PLAN VIEW. Dimensions govern, do not scale.
Display schedule
No.
Shows
Monitor
Eye dist.
Bearing
M1
GridSight one-line
27 in, 2560 x 1440
780 mm
67 left
M2
GridSight alarm list
27 in, 2560 x 1440
720 mm
23 left
M3
AquaView process screen
27 in, 2560 x 1440
720 mm
23 right
M4
AquaView alarm list
27 in, 2560 x 1440
780 mm
67 right
D1
GridSight wall map
55 in, 1920 x 1080
3,100 mm
12 left
D2
AquaView wall display
55 in, 1920 x 1080
3,100 mm
12 right
Eye distance is from the seated eye point to the screen center; screens are
square to the line of sight. Bearing is in degrees from straight ahead.
Pixel pitch: 27 in 2560 x 1440, 0.233 mm. 55 in 1920 x 1080, 0.630 mm.
Image is shown pixel for pixel at 100 % unless the client scales it.
Equipment
Item
Qty
Description
1
1
Height-adjustable console, 2,500 mm wide, worksurface 620 to 1,220 mm
2
4
27 in monitor on arm, tilt and height adjustable, arms locked at distances shown
3
2
55 in wall display, center 1,750 mm above floor
4
1
Keyboard and mouse, shared by software switch, focus follows pointer
5
1
Desk speaker, both systems
6
1
Radio and phone set, right of M4 arm base
Notes
1. Monitor order may be changed at no cost. All arms are the same.
2. Monitor model to be confirmed by MPUB by 06/30/2026.
3. Room lighting by others.
4. Two-person seating from 18:00 to 22:00 uses the existing side desk.
Combined night console, layout
Mirasol Public Utilities Board, electric dispatch room
Brasada Console Works
Drawn: S. Perez
Drawing MPUB-OC-01   Rev B
04/28/2026   Sheet 1 of 1
```

## Site\_notes\_night\_shift\_2026-04-22\_23.docx

[Open the file](inputs/Site_notes_night_shift_2026-04-22_23.docx) · Word document, 38 KB

#### Site notes: MPUB night shift, electric and water desks

Llano Grande Engineering, job 26-0417  
Observer: Liam Fisher  
Nights of Wed 04/22 and Thu 04/23/2026, 22:00 to 06:00  
Talked with: Raul Mills (electric dispatch lead), Pedro Nakamura (water operations lead), Timothy Myers (SCADA)

##### How it runs now

- Two rooms, about 2 miles apart. One dispatcher on electric, one operator on water, each shift. 12-hour shifts, 18:00 to 06:00 at night.

- Plan is to seat both systems in the electric dispatch room. Days keep two people. From 22:00 to 06:00 one person covers both. The 18:00 to 22:00 part stays at two people.

- Six people would rotate through the combined night seat: four from electric, two from water. All will be cross-trained. One of the six is red-green color deficient. He does fine on GridSight, says he goes by solid or hollow.

- An on-call supervisor is 25 to 40 minutes out. The second person for storms or planned work would be a normal scheduled or called-in shift.

- Both current desks: 24 in 1920 x 1080 monitors (0.277 mm pixel pitch), eye to screen about 620 mm. Nobody complained about reading anything.

##### Routine night work I timed

| **Desk** | **Task**                                            | **When**                                                                         | **Minutes each** | **Times per night** |
|----------|-----------------------------------------------------|----------------------------------------------------------------------------------|------------------|---------------------|
| Electric | Hourly load and voltage check                       | On the hour                                                                      | 4                | 8                   |
| Electric | Outage or trouble call, log and dispatch            | Random                                                                           | 8                | 3                   |
| Electric | Planned switching order, on the radio with the crew | Wed only. SO-26-0418, SUB 05. Raul says about two nights a week, 23:00 to 02:00. | 35, 28 and 41    | 1 order, 3 blocks   |
| Water    | Tank level and pressure round                       | Hourly                                                                           | 5                | 8                   |
| Water    | Midnight totals                                     | 00:00                                                                            | 20               | 1                   |
| Water    | Chlorine residual check                             | Every 2 h                                                                        | 3                | 4                   |
| Water    | Morning fill pump sequence                          | 04:45 to 05:30                                                                   | 45               | 1                   |
| Water    | Lift station trouble, call out field crew           | Random                                                                           | 8                | 2                   |

Alarm handling is on top of this. In the switching blocks the dispatcher reads each step to the crew, hears it back, operates, confirms. He did not leave the radio or touch anything else during a block. The longest one was 41 minutes.

##### Trial setup, Thursday

Timothy put an AquaView client on a spare monitor at the electric desk, sharing the GridSight keyboard and mouse through the software switch they plan to use in the new room. Focus goes to whichever system the pointer is over. Both systems came out of the same speaker.

- 00:40. Dispatcher looked at BPS-07 with BP-703 stopped (red) and said "three is on." Corrected himself about 10 seconds later when he saw 0 rpm.

- 01:25. Dispatcher meant to bump an alarm on the water side, hit F5 like he does on GridSight. Screen refreshed, alarm stayed. He then asked what does ack it and was told F10.

- 02:10. Warble sounded. Dispatcher went straight to the GridSight alarm list looking for a priority 1. It was a pump run time alarm on the water side, level 1.

- 03:05. Came back to the water screen after paperwork and it was at the log-in page.

- Pedro, watching: "LS-14 rattles like that all night, we just ack it." Raul says the same about the SUB 04 radio. I asked both about on-delays; neither has been tried.

- Raul uses F10 for execute without looking down. So do the other dispatchers I watched.

##### Light readings, Thursday 23:30, room lights at night setting

| **Surface**             | **Mean luminance, cd/m2** |
|-------------------------|---------------------------|
| GridSight one-line      | 5                         |
| GridSight alarm list    | 7                         |
| AquaView process screen | 112                       |
| AquaView alarm list     | 96                        |
| Wall behind monitors    | 9                         |
| Desk surface            | 14                        |

Same brightness setting on all monitors. Background noise at the desk 47 dBA, both alarm speakers easily heard.

##### Other

- Electric substation panels use red for closed and green for open, same as the screen. So do the crews, and the neighboring utilities they swap crews with.

- Timothy can make the in-house changes himself but wants them done on the test server first. Two weeks is enough for that.

## aquaview\_alarm\_export\_2026-04.csv

[Open the file](inputs/aquaview_alarm_export_2026-04.csv) · CSV table, 359 KB

| Alarm Time | Site | Tag | Message | Level | Value | Limit | Ack Time | Clear Time | Ack Station |
|---|---|---|---|---|---|---|---|---|---|
| 04/01/2026 06:10:35 AM | BPS-03 | BPS-03.DISCH\_PSI | DISCHARGE PRESSURE LO | 3 | 44.1 psi | 45.0 psi | 04/01/2026 06:13:04 AM | 04/01/2026 07:07:59 AM | WOP3 |
| 04/01/2026 06:10:38 AM | BPS-08 | BPS-08.P1 | PUMP FAIL TO START | 3 |   |   | 04/01/2026 06:11:05 AM | 04/01/2026 07:37:54 AM | WOP3 |
| 04/01/2026 06:19:57 AM | LS-22 | LS-22.COMM | COMMUNICATION FAIL | 2 |   |   | 04/01/2026 06:21:35 AM | 04/01/2026 06:29:16 AM | WOP3 |
| 04/01/2026 06:47:46 AM | NWTP | NWTP.FLT2\_DP | FILTER DIFF PRESSURE HI | 2 | 8.1 ft | 8.0 ft | 04/01/2026 06:48:16 AM | 04/01/2026 06:59:12 AM | WOP3 |
| 04/01/2026 07:05:52 AM | NWTP | NWTP.CL2\_RES | CHLORINE RESIDUAL LO | 2 | 1.09 mg/L | 1.20 mg/L | 04/01/2026 07:07:18 AM | 04/01/2026 08:30:29 AM | WOP3 |
| 04/01/2026 07:05:58 AM | LS-21 | LS-21.COMM | COMMUNICATION FAIL | 2 |   |   | 04/01/2026 07:08:59 AM | 04/01/2026 07:15:20 AM | WOP3 |
| 04/01/2026 07:24:28 AM | SWTP | SWTP.FLT6\_DP | FILTER DIFF PRESSURE HI | 2 | 8.3 ft | 8.0 ft | 04/01/2026 07:27:20 AM | 04/01/2026 08:14:40 AM | WOP3 |
| 04/01/2026 07:40:46 AM | EST-3 | EST-3.LVL | TANK LEVEL LO | 2 | 15.2 ft | 18.0 ft | 04/01/2026 07:43:42 AM | 04/01/2026 07:45:24 AM | WOP3 |
| 04/01/2026 08:38:34 AM | LS-07 | LS-07.WW\_LVL | WET WELL LEVEL HI | 3 | 7.1 ft | 6.5 ft | 04/01/2026 08:39:31 AM | 04/01/2026 09:36:52 AM | WOP3 |
| 04/01/2026 09:02:27 AM | LS-11 | LS-11.COMM | COMMUNICATION FAIL | 2 |   |   | 04/01/2026 09:05:00 AM | 04/01/2026 09:11:17 AM | WOP3 |
| 04/01/2026 09:03:54 AM | LS-16 | LS-16.WW\_LVL | WET WELL LEVEL HI | 3 | 6.5 ft | 6.5 ft | 04/01/2026 09:05:58 AM | 04/01/2026 09:19:24 AM | WOP3 |
| 04/01/2026 09:17:19 AM | EST-3 | EST-3.LVL | TANK LEVEL LO | 2 | 17.5 ft | 18.0 ft | 04/01/2026 09:18:11 AM | 04/01/2026 09:25:56 AM | WOP3 |
| 04/01/2026 09:26:47 AM | BPS-05 | BPS-05.P1 | PUMP FAIL TO START | 3 |   |   | 04/01/2026 09:27:40 AM | 04/01/2026 09:43:11 AM | WOP3 |
| 04/01/2026 09:30:24 AM | BPS-07 | BPS-07.DISCH\_PSI | DISCHARGE PRESSURE LO | 3 | 41.4 psi | 45.0 psi | 04/01/2026 09:33:18 AM | 04/01/2026 09:40:03 AM | WOP3 |
| 04/01/2026 09:37:37 AM | BPS-07 | BPS-07.DISCH\_PSI | DISCHARGE PRESSURE LO | 3 | 41.2 psi | 45.0 psi | 04/01/2026 09:38:48 AM | 04/01/2026 09:49:23 AM | WOP3 |
| 04/01/2026 09:40:27 AM | BPS-07 | BPS-07.P3 | PUMP FAIL TO START | 3 |   |   | 04/01/2026 09:43:17 AM | 04/01/2026 10:28:21 AM | WOP3 |
| 04/01/2026 09:59:31 AM | LS-05 | LS-05.P1\_RT | PUMP RUN TIME EXCEEDED | 1 |   |   | 04/01/2026 10:00:10 AM | 04/01/2026 10:07:38 AM | WOP3 |
| 04/01/2026 10:14:25 AM | LS-03 | LS-03.COMM | COMMUNICATION FAIL | 2 |   |   | 04/01/2026 10:15:37 AM | 04/01/2026 10:24:51 AM | WOP3 |
| 04/01/2026 10:28:37 AM | BPS-03 | BPS-03.P1 | PUMP FAIL TO START | 3 |   |   | 04/01/2026 10:30:46 AM | 04/01/2026 11:23:14 AM | WOP3 |
| 04/01/2026 10:32:26 AM | LS-03 | LS-03.P1\_RT | PUMP RUN TIME EXCEEDED | 1 |   |   | 04/01/2026 10:33:57 AM | 04/01/2026 10:43:30 AM | WOP3 |
| 04/01/2026 10:35:52 AM | BPS-05 | BPS-05.DISCH\_PSI | DISCHARGE PRESSURE LO | 3 | 40.6 psi | 45.0 psi | 04/01/2026 10:38:41 AM | 04/01/2026 11:49:30 AM | WOP3 |
| 04/01/2026 10:41:42 AM | NWTP | NWTP.CL2\_RES | CHLORINE RESIDUAL LO | 2 | 1.05 mg/L | 1.20 mg/L | 04/01/2026 10:44:43 AM | 04/01/2026 12:06:30 PM | WOP3 |
| 04/01/2026 11:14:32 AM | LS-33 | LS-33.WW\_LVL | WET WELL LEVEL HI | 3 | 6.7 ft | 6.5 ft | 04/01/2026 11:16:20 AM | 04/01/2026 11:42:41 AM | WOP3 |
| 04/01/2026 11:22:04 AM | SWTP | SWTP.CL2\_RES | CHLORINE RESIDUAL LO | 2 | 1.19 mg/L | 1.20 mg/L | 04/01/2026 11:24:36 AM | 04/01/2026 11:25:45 AM | WOP3 |
| 04/01/2026 11:42:36 AM | LS-03 | LS-03.P1\_RT | PUMP RUN TIME EXCEEDED | 1 |   |   | 04/01/2026 11:44:08 AM | 04/01/2026 11:45:54 AM | WOP3 |
| 04/01/2026 12:00:48 PM | LS-26 | LS-26.P2\_RT | PUMP RUN TIME EXCEEDED | 1 |   |   | 04/01/2026 12:01:31 PM | 04/01/2026 12:47:43 PM | WOP3 |
| 04/01/2026 12:15:37 PM | LS-03 | LS-03.COMM | COMMUNICATION FAIL | 2 |   |   | 04/01/2026 12:17:38 PM | 04/01/2026 12:20:14 PM | WOP3 |
| 04/01/2026 12:31:38 PM | LS-02 | LS-02.COMM | COMMUNICATION FAIL | 2 |   |   | 04/01/2026 12:32:02 PM | 04/01/2026 12:44:21 PM | WOP3 |
| 04/01/2026 12:38:09 PM | EST-3 | EST-3.LVL | TANK LEVEL LO | 2 | 15.2 ft | 18.0 ft | 04/01/2026 12:39:29 PM | 04/01/2026 12:43:11 PM | WOP3 |
| 04/01/2026 12:41:12 PM | LS-31 | LS-31.P1\_RT | PUMP RUN TIME EXCEEDED | 1 |   |   | 04/01/2026 12:43:06 PM | 04/01/2026 12:52:36 PM | WOP3 |
| 04/01/2026 01:36:36 PM | LS-26 | LS-26.WW\_LVL | WET WELL LEVEL HI | 3 | 6.5 ft | 6.5 ft | 04/01/2026 01:38:39 PM | 04/01/2026 03:05:21 PM | WOP3 |
| 04/01/2026 03:42:29 PM | NWTP | NWTP.FLT4\_DP | FILTER DIFF PRESSURE HI | 2 | 8.7 ft | 8.0 ft | 04/01/2026 03:43:05 PM | 04/01/2026 04:07:08 PM | WOP3 |
| 04/01/2026 03:42:52 PM | LS-09 | LS-09.WW\_LVL | WET WELL LEVEL HI | 3 | 6.9 ft | 6.5 ft | 04/01/2026 03:43:20 PM | 04/01/2026 04:43:59 PM | WOP3 |
| 04/01/2026 04:06:32 PM | LS-04 | LS-04.COMM | COMMUNICATION FAIL | 2 |   |   | 04/01/2026 04:08:44 PM | 04/01/2026 04:07:21 PM | WOP3 |
| 04/01/2026 04:25:50 PM | EST-1 | EST-1.LVL | TANK LEVEL LO | 2 | 17.5 ft | 18.0 ft | 04/01/2026 04:28:44 PM | 04/01/2026 04:47:12 PM | WOP3 |
| 04/01/2026 04:36:26 PM | LS-03 | LS-03.WW\_LVL | WET WELL LEVEL HI | 3 | 6.8 ft | 6.5 ft | 04/01/2026 04:36:56 PM | 04/01/2026 04:55:09 PM | WOP3 |
| 04/01/2026 04:59:04 PM | LS-09 | LS-09.WW\_LVL | WET WELL LEVEL HI | 3 | 6.9 ft | 6.5 ft | 04/01/2026 05:01:12 PM | 04/01/2026 05:02:16 PM | WOP3 |
| 04/01/2026 05:33:17 PM | LS-20 | LS-20.WW\_LVL | WET WELL LEVEL HI | 3 | 6.8 ft | 6.5 ft | 04/01/2026 05:34:19 PM | 04/01/2026 06:48:46 PM | WOP3 |
| 04/01/2026 05:33:54 PM | LS-19 | LS-19.COMM | COMMUNICATION FAIL | 2 |   |   | 04/01/2026 05:34:26 PM | 04/01/2026 05:38:46 PM | WOP3 |
| 04/01/2026 06:40:47 PM | NWTP | NWTP.FLT3\_DP | FILTER DIFF PRESSURE HI | 2 | 8.2 ft | 8.0 ft | 04/01/2026 06:42:44 PM | 04/01/2026 06:58:03 PM | WOP4 |
| 04/01/2026 06:41:45 PM | LS-19 | LS-19.WW\_LVL | WET WELL LEVEL HI | 3 | 6.6 ft | 6.5 ft | 04/01/2026 06:43:47 PM | 04/01/2026 07:21:52 PM | WOP4 |
| 04/01/2026 07:54:44 PM | BPS-06 | BPS-06.P3 | PUMP FAIL TO START | 3 |   |   | 04/01/2026 07:57:00 PM | 04/01/2026 07:56:21 PM | WOP4 |
| 04/01/2026 08:04:42 PM | EST-3 | EST-3.LVL | TANK LEVEL LO | 2 | 16.4 ft | 18.0 ft | 04/01/2026 08:07:54 PM | 04/01/2026 08:09:19 PM | WOP4 |
| 04/01/2026 08:04:46 PM | LS-16 | LS-16.COMM | COMMUNICATION FAIL | 2 |   |   | 04/01/2026 08:05:32 PM | 04/01/2026 08:05:27 PM | WOP4 |
| 04/01/2026 08:28:27 PM | LS-38 | LS-38.COMM | COMMUNICATION FAIL | 2 |   |   | 04/01/2026 08:29:34 PM | 04/01/2026 08:43:21 PM | WOP4 |
| 04/01/2026 08:54:55 PM | LS-22 | LS-22.P1\_RT | PUMP RUN TIME EXCEEDED | 1 |   |   | 04/01/2026 08:55:11 PM | 04/01/2026 09:44:15 PM | WOP4 |
| 04/01/2026 08:57:04 PM | LS-36 | LS-36.WW\_LVL | WET WELL LEVEL HI | 3 | 6.8 ft | 6.5 ft | 04/01/2026 08:58:59 PM | 04/01/2026 09:18:36 PM | WOP4 |
| 04/01/2026 09:14:05 PM | LS-35 | LS-35.WW\_LVL | WET WELL LEVEL HI | 3 | 7.1 ft | 6.5 ft | 04/01/2026 09:14:57 PM | 04/01/2026 09:27:47 PM | WOP4 |
| 04/01/2026 09:18:02 PM | BPS-05 | BPS-05.DISCH\_PSI | DISCHARGE PRESSURE LO | 3 | 41.6 psi | 45.0 psi | 04/01/2026 09:20:38 PM | 04/01/2026 10:39:55 PM | WOP4 |
| 04/01/2026 09:19:26 PM | SWTP | SWTP.FLT2\_DP | FILTER DIFF PRESSURE HI | 2 | 8.2 ft | 8.0 ft | 04/01/2026 09:19:56 PM | 04/01/2026 09:36:48 PM | WOP4 |
| 04/01/2026 09:42:25 PM | BPS-04 | BPS-04.P3 | PUMP FAIL TO START | 3 |   |   | 04/01/2026 09:42:53 PM | 04/01/2026 11:02:14 PM | WOP4 |
| 04/01/2026 09:55:23 PM | SWTP | SWTP.FLT5\_DP | FILTER DIFF PRESSURE HI | 2 | 8.9 ft | 8.0 ft | 04/01/2026 09:58:15 PM | 04/01/2026 10:07:13 PM | WOP4 |
| 04/01/2026 10:31:44 PM | LS-25 | LS-25.P1\_RT | PUMP RUN TIME EXCEEDED | 1 |   |   | 04/01/2026 10:34:15 PM | 04/01/2026 10:59:06 PM | WOP4 |
| 04/01/2026 10:48:49 PM | BPS-03 | BPS-03.DISCH\_PSI | DISCHARGE PRESSURE LO | 3 | 42.2 psi | 45.0 psi | 04/01/2026 10:50:59 PM | 04/01/2026 11:16:15 PM | WOP4 |
| 04/01/2026 10:49:23 PM | EST-4 | EST-4.LVL | TANK LEVEL LO | 2 | 17.6 ft | 18.0 ft | 04/01/2026 10:52:34 PM | 04/01/2026 11:17:07 PM | WOP4 |
| 04/02/2026 12:00:49 AM | BPS-07 | BPS-07.DISCH\_PSI | DISCHARGE PRESSURE LO | 3 | 44.1 psi | 45.0 psi | 04/02/2026 12:03:17 AM | 04/02/2026 12:02:41 AM | WOP1 |
| 04/02/2026 12:26:23 AM | LS-37 | LS-37.COMM | COMMUNICATION FAIL | 2 |   |   | 04/02/2026 12:28:23 AM | 04/02/2026 12:31:29 AM | WOP1 |
| 04/02/2026 12:45:29 AM | BPS-09 | BPS-09.P3 | PUMP FAIL TO START | 3 |   |   | 04/02/2026 12:45:58 AM | 04/02/2026 01:15:44 AM | WOP1 |
| 04/02/2026 01:05:57 AM | EST-3 | EST-3.LVL | TANK LEVEL LO | 2 | 15.3 ft | 18.0 ft | 04/02/2026 01:06:33 AM | 04/02/2026 01:09:01 AM | WOP1 |

… (2,854 more rows in the original file)

## gridsight\_alarm\_export\_2026-04.csv

[Open the file](inputs/gridsight_alarm_export_2026-04.csv) · CSV table, 221 KB

| SeqNo | TimeUTC | Station | StationName | Device | Description | Priority | AckUTC | NormalUTC | AckBy |
|---|---|---|---|---|---|---|---|---|---|
| 880412 | 2026-04-01T11:52:24Z | SUB02 | CITRUS | XFMR T2 | TOP OIL TEMP HIGH | 2 | 2026-04-01T11:54:17Z | 2026-04-01T13:12:32Z | DSP3 |
| 880413 | 2026-04-01T11:59:10Z | SUB07 | NORTH | LTC T2 | TAP RAISE | 4 |   |   |   |
| 880414 | 2026-04-01T12:10:26Z | SUB08 | EXPWY | CAP 081 | CAP BANK CLOSED | 4 |   |   |   |
| 880415 | 2026-04-01T12:34:53Z | SUB06 | INDUSTRIAL | CAP 062 | CAP BANK OPENED | 4 |   |   |   |
| 880416 | 2026-04-01T12:36:12Z | SUB05 | AIRPORT | RTU | TIME SYNC | 4 |   |   |   |
| 880417 | 2026-04-01T14:09:49Z | SUB05 | AIRPORT | RTU | TIME SYNC | 4 |   |   |   |
| 880418 | 2026-04-01T14:34:18Z | SUB09 | SOUTH | F0901 | FEEDER VOLTAGE LOW | 2 | 2026-04-01T14:34:45Z | 2026-04-01T14:48:52Z | DSP3 |
| 880419 | 2026-04-01T15:21:11Z | SUB06 | INDUSTRIAL | RTU | TIME SYNC | 4 |   |   |   |
| 880420 | 2026-04-01T15:39:43Z | SUB09 | SOUTH | F0904 | FEEDER VOLTAGE LOW | 2 | 2026-04-01T15:41:23Z | 2026-04-01T15:42:45Z | DSP3 |
| 880421 | 2026-04-01T16:29:45Z | SUB02 | CITRUS | F0201 | FEEDER VOLTAGE LOW | 2 | 2026-04-01T16:31:51Z | 2026-04-01T16:31:37Z | DSP3 |
| 880422 | 2026-04-01T16:33:34Z | SUB01 | PALMA | XFMR T2 | TOP OIL TEMP HIGH | 2 | 2026-04-01T16:35:44Z | 2026-04-01T17:42:46Z | DSP3 |
| 880423 | 2026-04-01T16:43:06Z | SUB04 | CANAL | RTU | TIME SYNC | 4 |   |   |   |
| 880424 | 2026-04-01T17:13:10Z | SUB04 | CANAL | RTU | COMM FAIL | 3 | 2026-04-01T17:14:06Z | 2026-04-01T17:13:18Z | DSP3 |
| 880425 | 2026-04-01T17:38:11Z | SUB04 | CANAL | F0405 | FEEDER VOLTAGE LOW | 2 | 2026-04-01T17:38:21Z | 2026-04-01T17:53:06Z | DSP3 |
| 880426 | 2026-04-01T17:44:38Z | SUB01 | PALMA | CAP 011 | CAP BANK FAIL TO SWITCH | 3 | 2026-04-01T17:45:01Z | 2026-04-01T19:02:22Z | DSP3 |
| 880427 | 2026-04-01T18:12:21Z | SUB07 | NORTH | LTC T1 | LTC TAP FAIL TO MOVE | 3 | 2026-04-01T18:13:22Z | 2026-04-01T18:19:06Z | DSP3 |
| 880428 | 2026-04-01T18:14:07Z | SUB05 | AIRPORT | CAP 052 | CAP BANK OPENED | 4 |   |   |   |
| 880429 | 2026-04-01T18:15:01Z | SUB06 | INDUSTRIAL | BATT | BATTERY CHARGER FAIL | 3 | 2026-04-01T18:16:10Z | 2026-04-01T19:23:49Z | DSP3 |
| 880430 | 2026-04-01T18:25:37Z | SUB09 | SOUTH | XFMR T1 | TOP OIL TEMP HIGH | 2 | 2026-04-01T18:27:30Z | 2026-04-01T19:35:43Z | DSP3 |
| 880431 | 2026-04-01T19:16:25Z | SUB04 | CANAL | RTU | COMM FAIL | 3 | 2026-04-01T19:18:25Z | 2026-04-01T19:16:34Z | DSP3 |
| 880432 | 2026-04-01T19:58:17Z | SUB03 | MESQUITE | RTU | TIME SYNC | 4 |   |   |   |
| 880433 | 2026-04-01T20:10:27Z | SUB07 | NORTH | CAP 071 | CAP BANK CLOSED | 4 |   |   |   |
| 880434 | 2026-04-01T20:23:30Z | SUB03 | MESQUITE | XFMR T2 | TOP OIL TEMP HIGH | 2 | 2026-04-01T20:25:31Z | 2026-04-01T20:42:36Z | DSP3 |
| 880435 | 2026-04-01T20:39:09Z | SUB02 | CITRUS | RTU | TIME SYNC | 4 |   |   |   |
| 880436 | 2026-04-01T21:24:53Z | SUB09 | SOUTH | RTU | COMM FAIL | 3 | 2026-04-01T21:26:49Z | 2026-04-01T21:29:20Z | DSP3 |
| 880437 | 2026-04-01T21:54:37Z | SUB09 | SOUTH | F0905 | FEEDER VOLTAGE LOW | 2 | 2026-04-01T21:55:13Z | 2026-04-01T21:56:39Z | DSP3 |
| 880438 | 2026-04-01T22:04:32Z | SUB07 | NORTH | F0705 | FEEDER VOLTAGE LOW | 2 | 2026-04-01T22:05:40Z | 2026-04-01T22:11:40Z | DSP3 |
| 880439 | 2026-04-01T22:10:38Z | SUB08 | EXPWY | RTU | TIME SYNC | 4 |   |   |   |
| 880440 | 2026-04-01T22:11:53Z | SUB03 | MESQUITE | CAP 031 | CAP BANK CLOSED | 4 |   |   |   |
| 880441 | 2026-04-01T22:36:44Z | SUB05 | AIRPORT | LTC T2 | LTC TAP FAIL TO MOVE | 3 | 2026-04-01T22:38:28Z | 2026-04-01T23:55:00Z | DSP3 |
| 880442 | 2026-04-01T22:39:57Z | SUB07 | NORTH | RTU | TIME SYNC | 4 |   |   |   |
| 880443 | 2026-04-01T22:44:29Z | SUB09 | SOUTH | LTC T1 | TAP RAISE | 4 |   |   |   |
| 880444 | 2026-04-01T22:49:31Z | SUB02 | CITRUS | LTC T1 | LTC TAP FAIL TO MOVE | 3 | 2026-04-01T22:49:58Z | 2026-04-01T23:08:05Z | DSP3 |
| 880445 | 2026-04-01T23:14:23Z | SUB09 | SOUTH | RTU | TIME SYNC | 4 |   |   |   |
| 880446 | 2026-04-01T23:15:53Z | SUB02 | CITRUS | LTC T2 | TAP RAISE | 4 |   |   |   |
| 880447 | 2026-04-01T23:55:24Z | SUB06 | INDUSTRIAL | CAP 062 | CAP BANK OPENED | 4 |   |   |   |
| 880448 | 2026-04-02T00:00:37Z | SUB09 | SOUTH | CAP 091 | CAP BANK OPENED | 4 |   |   |   |
| 880449 | 2026-04-02T00:01:02Z | SUB08 | EXPWY | CAP 083 | CAP BANK CLOSED | 4 |   |   |   |
| 880450 | 2026-04-02T01:30:22Z | SUB03 | MESQUITE | CAP 031 | CAP BANK OPENED | 4 |   |   |   |
| 880451 | 2026-04-02T01:44:26Z | SUB08 | EXPWY | F0806 | FEEDER VOLTAGE LOW | 2 | 2026-04-02T01:45:15Z | 2026-04-02T01:53:37Z | DSP4 |
| 880452 | 2026-04-02T02:10:54Z | SUB04 | CANAL | BATT | BATTERY CHARGER FAIL | 3 | 2026-04-02T02:11:47Z | 2026-04-02T02:49:28Z | DSP4 |
| 880453 | 2026-04-02T02:12:21Z | SUB07 | NORTH | LTC T2 | TAP RAISE | 4 |   |   |   |
| 880454 | 2026-04-02T02:34:22Z | SUB02 | CITRUS | CAP 023 | CAP BANK CLOSED | 4 |   |   |   |
| 880455 | 2026-04-02T02:40:45Z | SUB02 | CITRUS | LTC T2 | TAP RAISE | 4 |   |   |   |
| 880456 | 2026-04-02T02:58:20Z | SUB02 | CITRUS | LTC T1 | TAP LOWER | 4 |   |   |   |
| 880457 | 2026-04-02T03:05:19Z | SUB01 | PALMA | CAP 011 | CAP BANK OPENED | 4 |   |   |   |
| 880458 | 2026-04-02T03:39:56Z | SUB05 | AIRPORT | RTU | COMM FAIL | 3 | 2026-04-02T03:41:54Z | 2026-04-02T03:41:42Z | DSP4 |
| 880459 | 2026-04-02T04:19:44Z | SUB02 | CITRUS | XFMR T2 | TOP OIL TEMP HIGH | 2 | 2026-04-02T04:21:10Z | 2026-04-02T05:38:40Z | DSP4 |
| 880460 | 2026-04-02T04:40:40Z | SUB04 | CANAL | CAP 043 | CAP BANK CLOSED | 4 |   |   |   |
| 880461 | 2026-04-02T05:10:10Z | SUB02 | CITRUS | BATT | BATTERY CHARGER FAIL | 3 | 2026-04-02T05:10:21Z | 2026-04-02T05:28:40Z | DSP1 |
| 880462 | 2026-04-02T05:57:23Z | SUB02 | CITRUS | LTC T1 | TAP RAISE | 4 |   |   |   |
| 880463 | 2026-04-02T06:40:13Z | SUB04 | CANAL | LTC T2 | TAP LOWER | 4 |   |   |   |
| 880464 | 2026-04-02T06:41:17Z | SUB06 | INDUSTRIAL | LTC T1 | TAP RAISE | 4 |   |   |   |
| 880465 | 2026-04-02T06:45:21Z | SUB07 | NORTH | CAP 071 | CAP BANK CLOSED | 4 |   |   |   |
| 880466 | 2026-04-02T07:03:14Z | SUB01 | PALMA | F0104 | PHASE CURRENT IMBALANCE | 3 | 2026-04-02T07:03:33Z | 2026-04-02T07:57:59Z | DSP1 |
| 880467 | 2026-04-02T07:18:49Z | SUB08 | EXPWY | F0803 | PHASE CURRENT IMBALANCE | 3 | 2026-04-02T07:20:14Z | 2026-04-02T07:50:57Z | DSP1 |
| 880468 | 2026-04-02T08:19:39Z | SUB09 | SOUTH | RTU | TIME SYNC | 4 |   |   |   |
| 880469 | 2026-04-02T08:22:36Z | SUB03 | MESQUITE | CAP 033 | CAP BANK CLOSED | 4 |   |   |   |
| 880470 | 2026-04-02T08:23:26Z | SUB09 | SOUTH | CAP 093 | CAP BANK OPENED | 4 |   |   |   |

… (2,365 more rows in the original file)
