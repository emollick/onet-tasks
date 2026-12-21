# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CMP\_logo\_cleared.svg

[Open the file](inputs/CMP_logo_cleared.svg) · drawing (SVG), 6 KB

```
Calloway Municipal Power - logo, cleared 8/28/26
```

## Fwd\_Sc31\_board\_look\_and\_tech\_notes.eml

[Open the file](inputs/Fwd_Sc31_board_look_and_tech_notes.eml) · email, 3 KB

```
From: Agnieszka Valdez <agnieszka@vinelandplayback.com>
To: Graphics <graphics@vinelandplayback.com>
Cc: Gregory Mensah <gregory@vinelandplayback.com>
Date: Wed, 16 Sep 2026 18:22:10 -0700
Subject: Fwd: 106 Sc. 31 system board: look, director's note, tech

Everything the show has said about the board, newest first.

Agnieszka


---------- Forwarded message ----------
From: Minh Simpson
Date: Wed, Sep 16, 2026 at 4:48 PM
Subject: Re: 106 Sc. 31 system board

Clearance is done on all 15 station names and on the Calloway Municipal
Power logo. Use the names the way they're spelled in Ann's rev 3. The logo
can go one color or lighter for a dark screen. Please don't redraw it.

Minh Simpson
Script coordinator


---------- Forwarded message ----------
From: Ann Jordan
Date: Wed, Sep 16, 2026 at 1:15 PM
Subject: Re: 106 Sc. 31 system board

Tech notes to go with the spreadsheet.

A real one of these is over in about four seconds. Gabriel needs forty. I've
made my peace with it.

When a station goes, its district goes dark and every line touching it goes
dead at the same moment. The other lines pick up the difference, so some
flows jump and a few turn around. Watch the Eastgate to Mill Street line when
Ridgeline opens: it was carrying power into town and now it's pulling the
other way. That's the bit an operator would notice, so please get the
directions right. Anything under 10 MW can just sit still.

The four numbers they'd have up big are frequency, system load, import and
customers out. Load is the sum of the stations still on. Losing Ridgeline
doesn't change load, only import. Customers out starts at 0 and adds up as
stations go. Calloway Point and Dry Fork stay on throughout.

An operator would also want a trace of frequency, the last several seconds
or so, next to the number.

Ann


---------- Forwarded message ----------
From: Gabriel Spencer
Date: Tue, Sep 15, 2026 at 9:31 PM
Subject: Re: 106 Sc. 31 system board

Rehearsal was good. Vincent has the timings and I'm happy with them, so
treat those as locked.

The scene is Cannery. Everything before it is fast. Then there's one
district hanging on by one line, and we sit there for seven seconds and look
at it. Somebody on a couch with no idea how a grid works has to get
that from a wide shot. When it goes I don't want a bang, I want it to just
go.

G.


---------- Forwarded message ----------
From: Elizabeth Sanchez
Date: Mon, Sep 14, 2026 at 11:06 AM
Subject: 106 Sc. 31 system board

Look notes from the art department.

- This is a city utility. The system was bought in about 2014 by someone with
  decent taste and no money. Plain, flat, a bit worn in. No glass, no
  holograms, no radar sweeps, no spinning rings.
- The map is the picture. Give it the most room, numbers off to one side.
- The set is dark teal and wood with warm desk lamps. Keep the board cool and
  dark so it sits in there. Amber is for warning. Save red for things that
  have actually failed, and don't flood the map with it.
- A dead district should go dark, like streets with the lights off. I want to
  feel the city going out. Please don't turn it bright red.
- Lit districts should feel alive at idle. Small stuff. It's right
  behind Park for the top of the scene and it can't pull focus from him.

Base map is attached to the job folder. Recolor it however you like, the
greys are only there so you can see the shapes.

Elizabeth Sanchez
Production designer
```

## NL106\_Sc31\_board\_cues.xlsx

[Open the file](inputs/NL106_Sc31_board_cues.xlsx) · Excel workbook, 9 KB

**Sheet: Cues**

| NIGHT LOAD 106 - Sc. 31 - system board cues |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Timed at rehearsal Tue 9/15/26, V. Burton. 3 runs, all within 1 sec. Frames count from the trigger (0) at 24 to the second. Drops lead the line by half a second so Franklin has something to read. |   |   |   |   |   |   |   |
| Cue | Frame | Sec:fr | Board | Banner | Event log line | Dialogue | Line starts (frame) |
| B-00 | 0 | 0:00 | Trigger. Board exactly as idle. Clock 02:47. | SYSTEM NORMAL |   |   |   |
| B-01 | 48 | 2:00 | Ridgeline intertie opens. Import goes to zero, frequency starts down. | LOSS OF IMPORT | 02:47:26.0  RDG 230 INTERTIE OPEN  -540 MW | FRANKLIN: "Ridgeline just opened." | 72 |
| B-02 | 144 | 6:00 | Orchard drops. | UNDERFREQUENCY LOAD SHED | 02:47:30.0  ORC LOAD SHED  -62 MW | FRANKLIN: "Orchard. Orchard's gone." | 156 |
| B-03 | 216 | 9:00 | Eastgate drops. | (same) | 02:47:33.0  EGT LOAD SHED  -88 MW | FRANKLIN: "Eastgate." | 228 |
| B-04 | 276 | 11:12 | Tannery drops. | (same) | 02:47:35.5  TAN LOAD SHED  -54 MW | FRANKLIN: "Tannery." | 288 |
| B-05 | 300 | 12:12 | Mill Street drops, right on top of Tannery. | (same) | 02:47:36.5  MLS LOAD SHED  -96 MW | FRANKLIN: "Mill Street --" | 312 |
| B-06 | 480 | 20:00 | Union Yard drops. Nobody's talking. | (same) | 02:47:44.0  UNY LOAD SHED  -71 MW | PARK: "There goes Union Yard." | 492 |
| B-07 | 516 | 21:12 | Harbor drops. Cannery now on the Quarry line only. Holds like this for 7:12. | (same) | 02:47:45.5  HBR LOAD SHED  -84 MW | FRANKLIN: "Harbor." | 528 |
| B-08 | 696 | 29:00 | Cannery drops. Silence in the room. Customers Out can take its time climbing, but it must be sitting still by 816 (34:00). | (same) | 02:47:53.0  CAN LOAD SHED  -85 MW | none |   |
| B-09 | 768 | 32:00 | Frequency turns and comes back up. | ISLANDED | 02:47:56.0  SYSTEM ISLANDED  640 MW | FRANKLIN: "It's stopped." | 792 |
| B-10 | 864 | 36:00 | Clock flips to 02:48. Nothing else happens. | (same) |   | under Franklin's last line |   |
| END | 959 | 39:23 | Last frame of B. Frame 960 would be frame 0 of C. | (same) |   |   |   |

**Sheet: Frequency**

| Frequency readout, clip B |   |   |
|---|---|---|
| Hz, two decimals. Numbers from A. Jordan. Run smoothly between these.  Idle (A): drifts between 59.98 and 60.02, starts and ends on 60.00.  Aftermath (C): drifts between 59.93 and 59.95, starts and ends on 59.94. |   |   |
| Frame | Hz | Note |
| 0 | 60 | Level with idle |
| 48 | 60 | B-01 |
| 144 | 59.5 | B-02 |
| 216 | 59.44 | B-03 |
| 276 | 59.38 | B-04 |
| 300 | 59.36 | B-05 |
| 384 | 59.3 | Franklin reads it off at 396: "Fifty-nine three." |
| 432 | 59.3 | Held since 384 so it's still there when Park looks up |
| 480 | 59.24 | B-06 |
| 516 | 59.2 | B-07 |
| 696 | 59.11 | B-08 |
| 768 | 59.08 | B-09, bottom |
| 960 | 59.94 | First frame of C |

**Sheet: Log at open**

| Event log, already on the board when we start |   |
|---|---|
| Newest at top. New entries push in above these. |   |
| # | Event log line |
| 1 | 02:41:17.2  FTH XFMR 2 TAP RAISE |
| 2 | 02:33:50.8  QRY CB 114 CLOSED |
| 3 | 02:33:04.1  QRY CB 114 TEST COMPLETE |
| 4 | 02:18:26.6  DRF UNIT 3 OFFLINE SCHEDULED |
| 5 | 02:05:12.9  NFD CAP BANK 1 OUT |

## NL106\_Sc31\_sides\_BLUE.pdf

[Open the file](inputs/NL106_Sc31_sides_BLUE.pdf) · PDF, 4 KB

```
--- page 1 of 2 ---
NIGHT LOAD  #106  "Two Forty-Seven"
BLUE 9/11/26   38.
31
INT. CALLOWAY MUNICIPAL POWER - SYSTEM OPERATIONS - NIGHT
31
A windowless room, too big for two people. The SYSTEM BOARD
fills the middle of the far wall: the city as a map, every
line lit. A clock in the corner reads 02:47.
EMILY FRANKLIN (30s) has her shoes off under the desk. PETER
PARK (50s), shift supervisor, is eating somebody else's
birthday cake out of the box.
PARK
Who turns forty on a Tuesday.
FRANKLIN
Read the cake.
He reads the cake. Behind him, on the board, the line at the
top right corner of the city goes out.
FRANKLIN
(sitting up)
Ridgeline just opened.
PARK
Opened or tripped?
She doesn't answer. A piece of the map GOES DARK.
FRANKLIN
Orchard. Orchard's gone.
Another.
FRANKLIN (CONT'D)
Eastgate.
Two more, nearly together.
FRANKLIN (CONT'D)
Tannery. Mill Street --
PARK
Stop reading me the map. Frequency.
FRANKLIN
Fifty-nine three.
(CONTINUED)

--- page 2 of 2 ---
NIGHT LOAD  #106  "Two Forty-Seven"
BLUE 9/11/26   39.
31
CONTINUED:
31
Park puts down the cake.
ON THE BOARD: the dark has reached the river.
PARK
There goes Union Yard.
FRANKLIN
Harbor.
The whole east side is out. Below it, on the water, one last
district is hanging on.
PARK
Cannery?
FRANKLIN
Holding. One line left, out of
Quarry.
PARK
St. Brendan's is on Cannery.
They both stand there and look at it. One line, one
district, the river next to it.
Cannery GOES DARK.
Neither of them says anything. On the board the frequency
finds the bottom, and turns.
FRANKLIN
It's stopped.
PARK
How many?
FRANKLIN
(reading)
Two hundred eighteen thousand, four
hundred.
The clock rolls over to 02:48.
PARK
That's meters. Double it.
He picks up the red phone. She finds her shoes.
CUT TO:
```

## board\_monitor\_template\_1920x1080.png

[Open the file](inputs/board_monitor_template_1920x1080.png) · picture, 39 KB

Picture, 1920 x 1080 pixels (39 KB).

## calloway\_basemap.svg

[Open the file](inputs/calloway_basemap.svg) · drawing (SVG), 36 KB

```
City of Calloway - service territory base map 
 Night Load, Ep. 106. Fictional city. Map units match the Map X / Map Y columns in the system data sheet (origin top left, y down). Flat greys are placeholders. District ids use the substation codes.
```

## calloway\_system\_data\_rev3.xlsx

[Open the file](inputs/calloway_system_data_rev3.xlsx) · Excel workbook, 9 KB

**Sheet: Stations**

| Calloway Municipal Power - stations |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| NIGHT LOAD Ep. 106, Sc. 31.  Rev 3, A. Jordan, 9/15/26.  Conditions at 02:47 before the trip.  Map X / Map Y are in base map units. |   |   |   |   |   |   |   |   |   |
| Code | Name on board | Type | kV | Map X | Map Y | Load MW | Customers | Supply MW | Notes |
| RDG | Ridgeline Intertie | Intertie | 230 | 1060 | 120 |   |   | 540 | The outside world. Everything the city buys comes in here. |
| CPT | Calloway Point Generating Station | Generation | 230 | 170 | 590 |   |   | 520 | On the coast. Label can shorten to CALLOWAY POINT. |
| DRF | Dry Fork Hydro | Generation | 115 | 330 | 110 |   |   | 120 |   |
| BEL | Belmont | Load | 230/12 | 300 | 480 | 131 | 61500 |   |   |
| CAN | Cannery | Load | 115/12 | 560 | 770 | 85 | 44200 |   | St. Brendan's Hospital is on this sub. |
| COL | College | Load | 230/12 | 480 | 400 | 118 | 52300 |   |   |
| EGT | Eastgate | Load | 230/12 | 930 | 310 | 88 | 34900 |   | Was Eastlake. Changed 9/2, clearance. |
| FTH | Foothill | Load | 115/12 | 350 | 280 | 102 | 46800 |   |   |
| HBR | Harbor | Load | 115/12 | 850 | 770 | 84 | 28300 |   | Port terminals. |
| MLS | Mill Street | Load | 230/12 | 720 | 430 | 96 | 41200 |   |   |
| NFD | Northfield | Load | 230/12 | 580 | 190 | 125 | 57600 |   |   |
| ORC | Orchard | Load | 115/12 | 1040 | 500 | 62 | 27400 |   |   |
| QRY | Quarry | Load | 230/12 | 370 | 700 | 164 | 38900 |   | Cement plant, runs nights. |
| TAN | Tannery | Load | 115/12 | 880 | 590 | 54 | 19800 |   |   |
| UNY | Union Yard | Load | 115/12 | 680 | 620 | 71 | 22600 |   |   |

**Sheet: Lines**

| Calloway Municipal Power - lines and MW flow |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Plus = From toward To.  Minus = the other way.  OUT = dead.  Rounded to whole MW.  After B-08 holds through B-09, B-10 and the aftermath. |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | From | To | kV | Before | After B-01 | After B-02 | After B-03 | After B-04 | After B-05 | After B-06 | After B-07 | After B-08 |
| L-201 | RDG | NFD | 230 | 179 | OUT | OUT | OUT | OUT | OUT | OUT | OUT | OUT |
| L-202 | RDG | EGT | 230 | 361 | OUT | OUT | OUT | OUT | OUT | OUT | OUT | OUT |
| L-203 | EGT | MLS | 230 | 176 | -132 | -88 | OUT | OUT | OUT | OUT | OUT | OUT |
| L-204 | NFD | COL | 230 | 91 | 5 | -4 | -16 | -24 | -40 | -48 | -58 | -68 |
| L-205 | COL | MLS | 230 | 71 | 349 | 301 | 229 | 178 | OUT | OUT | OUT | OUT |
| L-206 | CPT | BEL | 230 | 249 | 480 | 456 | 420 | 395 | 320 | 311 | 301 | 291 |
| L-207 | CPT | QRY | 230 | 271 | 478 | 453 | 417 | 398 | 395 | 346 | 288 | 229 |
| L-208 | BEL | COL | 230 | 99 | 339 | 311 | 271 | 244 | 167 | 153 | 137 | 120 |
| L-209 | COL | QRY | 230 | 1 | -123 | -111 | -92 | -76 | 9 | -13 | -39 | -65 |
| L-101 | DRF | FTH | 115 | 83 | 92 | 88 | 84 | 82 | 80 | 75 | 69 | 63 |
| L-102 | DRF | NFD | 115 | 37 | 130 | 121 | 109 | 101 | 85 | 77 | 67 | 57 |
| L-103 | FTH | BEL | 115 | -19 | -10 | -14 | -18 | -20 | -22 | -27 | -33 | -39 |
| L-104 | EGT | ORC | 115 | 96 | 44 | OUT | OUT | OUT | OUT | OUT | OUT | OUT |
| L-105 | ORC | TAN | 115 | 34 | -18 | OUT | OUT | OUT | OUT | OUT | OUT | OUT |
| L-106 | MLS | TAN | 115 | 63 | 72 | 64 | 69 | OUT | OUT | OUT | OUT | OUT |
| L-107 | MLS | UNY | 115 | 89 | 50 | 53 | 64 | 82 | OUT | OUT | OUT | OUT |
| L-108 | UNY | CAN | 115 | -4 | -50 | -43 | -33 | -26 | -86 | OUT | OUT | OUT |
| L-109 | QRY | CAN | 115 | 108 | 191 | 177 | 161 | 158 | 240 | 169 | 85 | OUT |
| L-110 | TAN | HBR | 115 | 43 | -1 | 10 | 15 | OUT | OUT | OUT | OUT | OUT |
| L-111 | UNY | HBR | 115 | 21 | 29 | 26 | 26 | 37 | 15 | OUT | OUT | OUT |
| L-112 | CAN | HBR | 115 | 19 | 56 | 49 | 43 | 47 | 69 | 84 | OUT | OUT |

## playback\_spec\_system\_board\_revC.pdf

[Open the file](inputs/playback_spec_system_board_revC.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Vineland Playback & Graphics, North Hollywood, CA
Rev C   1
Vineland Playback & Graphics
NIGHT LOAD: playback spec, system board
Stage 4, Sys Ops set. Rev C, 8/31/26. G. Mensah. Replaces Rev B (console size changed).
1. Screen
Monitor
55 in. LCD, landscape, matte. One screen, center of the far wall.
Distance
Actors at 11 ft. Camera A at 14 ft over the console, 50 mm. Camera B goes in for inserts.
Pixels
1920 x 1080, full frame. Run the background all the way to the edges; the bezel is a
separate piece and moves.
Readable area: x 60 to 1860, y 60 to 930
Anything anyone has to read goes inside this
Behind the console from Camera A: y 948 and below

--- page 2 of 2 ---
Vineland Playback & Graphics, North Hollywood, CA
Rev C   2
2. How it plays
QLab. The idle clip vamps. On the trigger QLab finishes the pass it's on and goes into the event clip, which runs once
and auto-follows into the aftermath clip. The aftermath vamps until cut. There are no dissolves anywhere in this, so
every join has to be clean by itself: idle into idle, idle into event, event into aftermath, aftermath into aftermath. Last
frame to first frame should look like any other pair of neighbors, with no repeated frame.
Clip
Length and file name
A, idle
240 frames. NL106_SC31_BOARD_A-IDLE_v01.mp4
B, event
960 frames. NL106_SC31_BOARD_B-EVENT_v01.mp4
C, aftermath
240 frames. NL106_SC31_BOARD_C-AFTER_v01.mp4
3. Files
Frame rate
23.976 progressive (24000/1001), constant. Camera is locked to it.
Codec
MP4, H.264 High, 8-bit 4:2:0, Rec. 709. Quality high enough that flat darks don't band.
Peaks under 50 Mbps.
Audio
No audio track.
4. Reading on camera
Big numbers
Frequency and customers out: capital/numeral height 56 px or more. System load and
import: 36 px or more.
Labels
Station names 18 px cap height or more. Nothing meant to be read under 16 px.
Moire
No strokes thinner than 3 px. No hatching, scan lines, fine grids or tight parallel lines.
Levels
Nothing brighter than RGB 225 on any channel. Darkest background no lower than RGB
12. Big white areas flare on the matte screen.
Flashing
No full-screen flashes. Nothing blinks faster than 3 times a second.
Clock
Hours and minutes only on the board clock. A seconds display jumps every time a clip
vamps.
5. Clearance
Only cleared names and marks. No real utility, software maker, map data or operating system look. Typefaces: open
license or ones the shop owns. Nothing on screen that isn't in the show's own paperwork, apart from plain labels.
```
