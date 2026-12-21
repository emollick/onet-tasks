# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BDR\_amp\_readings\_Jan2026.xlsx

[Open the file](inputs/BDR_amp_readings_Jan2026.xlsx) · Excel workbook, 9 KB

**Sheet: AC and DC**

| AC / DC readings. Meter: true RMS clamp, cal due 06/2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Date, time | Location | Tech | AC volts | AC amps | B+ VDC | Ripple mV | Remark |
| 2026-01-07 10:05 | PS-1 output | JW | 61.2 | 6.1 |   |   |   |
| 2026-01-07 10:40 | A1 | JW | 56.7 | 3.3 in | 24.1 | 7 |   |
| 2026-01-07 11:15 | A2 | JW | 53.8 | 2.4 in | 24 | 6 | Express port to HC 1.4 A |
| 2026-01-07 11:50 | DC-7, A2 side | JW | 52.8 |   |   |   | Checked one side only, V-7 half full of water |
| 2026-01-07 13:20 | A3 | JW | 43.3 | 1.4 | 24 | 8 | In range for the pack. Pack still suspect, see log |
| 2026-01-12 13:05 | B1 | JW | 59 | 1.7 in | 24.1 | 6 |   |
| 2026-01-12 14:10 | B2 | JW | 57.9 | 0.8 | 24.1 | 7 |   |

**Sheet: RF forward**

| Forward levels at test points, dBmV corrected for test point loss. MER is worst channel. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Date, time | Test point | Tech | 57 MHz | 261 MHz | 597 MHz | 849 MHz | MER dB |
| 2026-01-07 10:40 | A1 input | JW | 30.4 | 25.9 | 23.5 | 22.2 | 39.6 |
| 2026-01-07 10:45 | A1 feeder output | JW | 37.8 | 40.4 | 44.7 | 48.1 | 39.3 |
| 2026-01-07 10:48 | A1 trunk output | JW | 34.3 | 36.5 | 40.9 | 44.1 | 39.4 |
| 2026-01-07 11:15 | A2 input | JW | 28.9 | 25.2 | 23.2 | 22.5 | 39.4 |
| 2026-01-07 11:20 | A2 feeder output | JW | 39 | 41.5 | 46 | 48.8 | 39.2 |
| 2026-01-07 11:24 | A2 express output | JW | 31.9 | 34.4 | 38.7 | 42 | 39.3 |
| 2026-01-07 13:20 | A3 input | JW | 26 | 22.7 | 21.5 | 21 | 39.2 |
| 2026-01-07 13:26 | A3 feeder output | JW | 35.8 | 38.6 | 42.5 | 45.9 | 39.1 |
| 2026-01-12 13:05 | B1 input | JW | 30.6 | 26.5 | 24.2 | 23.6 | 39.5 |
| 2026-01-12 13:12 | B1 feeder output | JW | 38.9 | 41.8 | 45.9 | 49.2 | 35.1 |
| 2026-01-12 13:16 | B1 express output | JW | 34.9 | 37.4 | 41.9 | 44.9 | 35.3 |
| 2026-01-12 14:10 | B2 input | JW | 30 | 26.9 | 25 | 24.4 | 35 |
| 2026-01-12 14:18 | B2 feeder output | JW | 44.2 | 46.5 | 51 | 54 | 31 |

**Sheet: Pads found**

| Plug-in pads found in the housings |   |   |   |   |
|---|---|---|---|---|
| Date | Amp | Fwd pad dB | Return out pad dB | Remark |
| 2026-01-07 | A1 | 2 | 2 |   |
| 2026-01-07 | A2 | 2 | 11 |   |
| 2026-01-07 | A3 | 1 | 2 |   |
| 2026-01-12 | B1 | 0 | 3 |   |
| 2026-01-12 | B2 | 0 | 2 |   |

**Sheet: PS-1 batteries**

| PS-1 batteries. Rated 100 AH, conductance when new about 1,150 mhos |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Date, time | Battery | Date code | Float VDC | Rested VDC | Conductance, mhos | Remark |
| 2026-01-07 10:12 | 1 | 11/2019 | 13.9 | 12.7 | 1085 |   |
| 2026-01-07 10:12 | 2 | 11/2019 | 13.9 | 12.6 | 1040 |   |
| 2026-01-07 10:12 | 3 | 11/2019 | 12.8 | 11.3 | 395 | Case slightly swollen |

## BDR\_as-built\_rev\_G.pdf

[Open the file](inputs/BDR_as-built_rev_G.pdf) · PDF, 13 KB

```
--- page 1 of 3 ---
CRAGGY VIEW CABLE & DATA, INC.  Asheville, NC
RF DISTRIBUTION SCHEMATIC  (footage is cable footage)
Beaverdam Ridge Retirement Community (BDR)
SHEET 1 OF 3
REV G   03/2024
NOT TO SCALE
N1 / CCAP
Commons basement
1 DS port, 1 US port
legs A + B combined
PS-1
60 VAC 15 A
LEG A   1,240' .625
1,130' .625
DC-7 DC-8, vault V-7, 15 A power-passing. Tap leg terminated (future chapel)
408' .500
412' .500
LEG B   1,180' .625
880' .500
A1
DOGWOOD LANE  D-01 to D-32
26
T1
D-01 to 07
88'
23
T2
D-08 to 14
132'
20
T3
D-15 to 20
126'
17
T4
D-21 to 26
141'
11
T5
D-27 to 32
118'
(T)
A2
LAUREL LOOP  L-01 to L-40
26
T1
L-01 to 06
74'
23
T2
L-07 to 12
112'
20
T3
L-13 to 18
97'
17
T4
L-19 to 24
128'
14
T5
L-25 to 30
136'
11
T6
L-31 to 36
102'
8
T7
L-37 to 40
114'
(T)
A3
HEALTH CENTER  HC-101 to HC-312, NS1-3  (in-building, RG-11)
26
T1
HC-101 to 106
46'
23
T2
HC-107 to 112
+ HC-NS1
92'
20
T3
HC-201 to 206
64'
17
T4
HC-207 to 212
+ HC-NS2
92'
14
T5
HC-301 to 306
66'
11
T6
HC-307 to 312
+ HC-NS3
92'
(T)
B1
HAWTHORN HALL  HA-101 to HA-314  (in-building, RG-11)
26
T1
HA-101 to 107
52'
23
T2
HA-108 to 114
86'
20
T3
HA-201 to 207
58'
17
T4
HA-208 to 214
86'
14
T5
HA-301 to 307
118'
8
T6
HA-308 to 314
86'
(T)
B2
RHODODENDRON WAY  R-01 to R-36
26
T1
R-01 to 06
72'
23
T2
R-07 to 12
84'
20
T3
R-13 to 17
96'
11
T4
R-18 to 22
SP-2
V-12
168'
167'
335' total
11
T5
R-23 to 27
92'
8
T6
R-28 to 32
168'
4
T7
R-33 to 36
88'
(T)
LEGEND
Circle = multitap, value in dB (port to port at 860 MHz), units served below.   (T) = end of line, terminated
Crossed box = hardline splice.   Triangle = amplifier.   DC = directional coupler.   V = underground vault
Outdoor feeder is .500 JCASS direct-buried in common trench. Feeder taps carry no AC.

--- page 2 of 3 ---
CRAGGY VIEW CABLE & DATA, INC.  Asheville, NC
SPAN AND ACTIVE DESIGN TABLES
Beaverdam Ridge Retirement Community (BDR)
SHEET 2 OF 3
REV G   03/2024
NOT TO SCALE
SPAN TABLE
From
To
Cable
Feet
Route / remarks
N1
A1
.625
1,240
Conduit, main drive
A1
A2
.625
1,130
Conduit, main drive
A2
DC-7
.500
408
Direct buried, back drive
DC-7
A3
.500
412
Direct buried to HC mechanical room
N1
B1
.625
1,180
Conduit to Hawthorn Hall riser room
B1
B2
.500
880
Direct buried, lower road
A1
A1-T1
.500
88
A1-T1
A1-T2
.500
132
A1-T2
A1-T3
.500
126
A1-T3
A1-T4
.500
141
A1-T4
A1-T5
.500
118
A2
A2-T1
.500
74
A2-T1
A2-T2
.500
112
A2-T2
A2-T3
.500
97
A2-T3
A2-T4
.500
128
A2-T4
A2-T5
.500
136
A2-T5
A2-T6
.500
102
A2-T6
A2-T7
.500
114
A3
A3-T1
RG-11
46
Mech. room to 1N
A3-T1
A3-T2
RG-11
92
1N to 1S
A3-T2
A3-T3
RG-11
64
1S to 2S
A3-T3
A3-T4
RG-11
92
2S to 2N
A3-T4
A3-T5
RG-11
66
2N to 3N
A3-T5
A3-T6
RG-11
92
3N to 3S
B1
B1-T1
RG-11
52
Riser room to 1W closet
B1-T1
B1-T2
RG-11
86
1W to 1E
B1-T2
B1-T3
RG-11
58
1W ceiling to 2W closet
B1-T3
B1-T4
RG-11
86
2W to 2E
B1-T4
B1-T5
RG-11
118
2E ceiling and Stair 2 chase to 3E closet
B1-T5
B1-T6
RG-11
86
3E to 3W
B2
B2-T1
.500
72
B2-T1
B2-T2
.500
84
B2-T2
B2-T3
.500
96
B2-T3
B2-T4
.500
335
Cut by irrigation crew 6/2019. SP-2 in V-12 at 168' from T3
B2-T4
B2-T5
.500
92
B2-T5
B2-T6
.500
168
B2-T6
B2-T7
.500
88
ACTIVES, DESIGN (dBmV, 68 F)
Amp
Power draw (VA)
Fwd in 849/57
Fwd pad
Trunk/express out 849/57
Feeder out 849/57
Ret in, feeder
Ret out pad
A1
52
22.4 / 30.3
2 dB
44 / 34
48 / 38
12.0
2 dB
A2
52
22.5 / 28.8
2 dB
42 / 32
49 / 39
11.0
3 dB
A3
60
21.4 / 26.2
1 dB
-
46 / 36
12.5
2 dB
B1
52
23.5 / 30.6
4 dB
41 / 31
45 / 35
13.0
3 dB
B2
46
20.6 / 26.1
0 dB
-
50 / 40
13.0
2 dB
N1 RF head draws 70 VA. A3 and B2 are end amps, no express output.
A2 express output port passes AC toward DC-7 and A3 through its own plug-in fuse. Pulling it drops A3 only.
All amp DC packs: switch-mode, 38-90 VAC input, +24 VDC out.
CABLE
Cable
Loop resistance, ohm per 1,000 ft @ 68 F
Vp
.625 JCASS
1.10
87%
.500 JCASS
1.72
87%
RG-11
not used for AC
85%
RG-6
not used for AC
85%
SHOP TURN-UP LIMITS
Item
Limit
Downstream level at modem, every channel
-8 to +15 dBmV
Downstream MER (256-QAM)
33 dB or better
Upstream transmit, each of 4 channels (64-QAM, 6.4 MHz)
48.0 dBmV or less
Upstream receive at CCAP
0 dBmV nominal
Upstream SNR at CCAP
30 dB or better
Amp output vs design
within 1 dB
CHANNEL PLAN
Service
MHz
Upstream, 4 x 6.4 MHz
17.8, 24.2, 30.6, 37.0
Downstream bonded channels
24, spread 261 to 849
Channels exported by the modem poll
261, 405, 597, 741, 849
Video QAM
57 to 849, interleaved

--- page 3 of 3 ---
CRAGGY VIEW CABLE & DATA, INC.  Asheville, NC
REVISION HISTORY AND GENERAL NOTES
Beaverdam Ridge Retirement Community (BDR)
SHEET 3 OF 3
REV G   03/2024
NOT TO SCALE
REVISIONS
Rev
Date
By
Change
A
11/2014
M. Harper
Original turn-up. 5 amps, 30 multitaps.
B
04/2016
M. Harper
A2-T7 added for L-37 to L-40.
C
07/2019
D. Stone
SP-2 added in V-12 after irrigation cut between B2-T3 and B2-T4.
D
12/2019
M. Harper
PS-1 replaced. Batteries new 11/2019.
E
09/2021
J. Patterson
CCAP installed in Commons. Single upstream port for both legs.
F
02/2023
D. Stone
DC-7 tap leg cut back and terminated. Chapel job cancelled.
G
03/2024
D. Stone
R-16 drop moved from B2-T3 to B2-T4 pedestal for patio extension. V-7 lid replaced.
GENERAL NOTES
1.  Unit and tap assignments are kept in the unit list (spreadsheet), not on this drawing. Units shown on sheet 1 are as built at turn-up.
2.  Amp levels are set to the sheet 2 design values. Record any change of pad or equalizer on the site log.
3.  In-building cable at Hawthorn Hall and the Health Center passes between floors in open chases. No conduit.
4.  Vaults V-7 and V-12 hold pin-type hardline connectors with heat shrink. Allow a slack loop each side when remaking.
5.  All modems on site are DOCSIS 3.0, four upstream channels bonded.
6.  Beaverdam Ridge outage rules are in Exhibit C of the service agreement.
```

## BDR\_site\_log.docx

[Open the file](inputs/BDR_site_log.docx) · Word document, 38 KB

#### Beaverdam Ridge (BDR) site log

Dec 2025 to Jan 2026. Newest at the bottom. RC = Randy Chapman, JW = Jeffrey Washington, JP = James Patterson (headend).

| **Date**  | **Who** | **Entry**                                                                                                                                                                                                                                                                   |
|-----------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Wed 12/10 | RC      | Noise complaints campus-wide, evenings. HC-103 levels all good at 10 am. Could not reproduce.                                                                                                                                                                               |
| Mon 12/15 | RC      | AM: R-04, swapped modem, levels good. 2 pm: R-21 no dial tone this morning, fine now, swapped modem. R-26 same story, all green, left it alone. About 36 out when I was in the vault area, sun on it.                                                                       |
| Tue 12/16 | RC      | Return noise: tried leg B first. 5 pm put 8 dB extra in B1 return out. James watching the CCAP, SNR stayed in the low 20s, no change. Took it back out 5:40. R-22 NTF earlier, swapped modem.                                                                               |
| Wed 12/17 | RC      | 1:40 pm, A2 return out pad changed 3 to 11. If it is leg A this should knock it down. James: let me know tonight.                                                                                                                                                           |
| Wed 12/17 | JP      | Evening SNR up about 8 dB on every upstream channel compared with last night. Holding around 30. Good enough to close the noise tickets.                                                                                                                                    |
| Fri 12/19 | JW      | HC-101 one-way audio. Downstream is fine. Swapped eMTA, same. Transmit is 51. Drop and fittings look good, put new ends on anyway, no change.                                                                                                                               |
| Fri 12/19 | RC      | HC had a 10 minute outage 2:15 am. By the time I got here everything was up. A3 running, nothing hot, nothing wet.                                                                                                                                                          |
| Mon 12/22 | JP      | CCAP software upgrade 10:15 to 10:40 am. All modems off and back. Planned, emailed to Mr. Stallworth on the 18th.                                                                                                                                                           |
| Tue 12/30 | RC      | R-24 out this morning. On site 1 pm, levels good, swapped modem. Opened B2 and the T4 pedestal. Tightened everything I could reach. 33 degrees and windy.                                                                                                                   |
| Sat 01/03 | RC      | Mr. Stallworth called it in: heating line leaked over the Stair 2 landing, Hawthorn Hall, Friday night around 10. Ceiling down, chase wet, fans running. Our cable in there looks OK from outside.                                                                          |
| Sun 01/04 | JP      | PS-1 went to batteries 5:22 am, quit at 5:43. Utility back 5:53. Batteries should carry this site for hours. Checked levels from here afterward, normal.                                                                                                                    |
| Tue 01/06 | RC      | Rhododendron Way 2 pm, 48 degrees. Walked T4 through T7, metered every tap port, forward and return sweep good at all four. No trouble found. I think it is the modems, they are all the same age.                                                                          |
| Wed 01/07 | JW      | Leg A readings, on the readings sheet. A3 is getting AC in range and B+ is 24.0, but it is the only amp that quits when HC goes down, so the pack must be dropping out when it gets warm or loaded. PR in for a pack. Battery 3 in PS-1 is bad.                             |
| Fri 01/09 | RC      | 8 am, 12 degrees. Everything on the back drive has frost on it but the V-7 lid, bare and dry. Parked on it. Then Hawthorn Hall third floor, upper channels low at the modems. 11:20 am, pulled the 4 dB pad in B1 forward, put in a 0. Third floor came up 4. HA-306 happy. |
| Mon 01/12 | RC      | HC flapped again Saturday 10 pm. Pumped V-7 and opened DC-7, dry inside. 44.2 VAC on the A3 side of it so AC is getting through to HC. Agree with Jeffrey on the A3 pack.                                                                                                   |
| Mon 01/12 | JW      | Leg B readings. B2 output MER is 31, input looks better than that. AC and B+ are good. That module is 11 years old. I say it is dying. PR in for one. R-02, R-10, R-13 all tiling.                                                                                          |

## BDR\_tickets\_and\_units.xlsx

[Open the file](inputs/BDR_tickets_and_units.xlsx) · Excel workbook, 19 KB

**Sheet: Tickets**

| Beaverdam Ridge tickets 2025-12-08 to 2026-01-13, exported by J. Sims 2026-01-14 08:40 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Ticket | Opened | Unit | Category | What the caller said | Action notes | Status | Closed |
| CV25-4407 | 2025-12-08 18:20 | L-08 | Internet | Resident says internet quits after supper and comes back by bedtime. Second night running. | JS: modem online when I looked 10 min later. | Closed | 2025-12-18 |
| CV25-4412 | 2025-12-09 20:15 | HC-206 | Phone | Callers sound like they are under water this evening. Fine all day. |   | Closed | 2025-12-18 |
| CV25-4413 | 2025-12-10 19:22 | HA-105 | Internet | Video call with family froze twice, about 7 pm. | Rebooted modem. Closed. | Closed | 2025-12-18 |
| CV25-4418 | 2025-12-10 19:41 | HC-103 | Phone | Dropped two calls tonight. | RC 12/11: levels good, no trouble found. | Closed | 2025-12-18 |
| CV25-4420 | 2025-12-11 18:30 | L-19 | Internet | Slow and choppy evenings only. Asked us to look at it during the evening, not the morning. |   | Closed | 2025-12-18 |
| CV25-4422 | 2025-12-11 21:10 | D-10 | Phone | Garbled calls tonight. |   | Closed | 2025-12-18 |
| CV25-4425 | 2025-12-12 18:40 | L-10 | Internet | Off and on since 5:30. |   | Closed | 2025-12-18 |
| CV25-4428 | 2025-12-12 19:05 | R-13 | Phone | Crackly and dropping this evening. |   | Closed | 2025-12-18 |
| CV25-4431 | 2025-12-13 20:30 | R-04 | Internet | Third evening this week it has cut out. | RC 12/15: modem replaced. Levels good. | Closed | 2025-12-18 |
| CV25-4432 | 2025-12-14 18:05 | HC-101 | Phone | Nurse aide reports phone in room cut out mid-call. |   | Closed | 2025-12-18 |
| CV25-4434 | 2025-12-14 19:10 | HA-311 | Internet | Evening dropouts all week. | Closed 12/18 per RC, return noise handled. | Closed | 2025-12-18 |
| CV25-4437 | 2025-12-15 07:25 | R-21 | Phone | No dial tone this morning. Came back while we were talking. | RC 12/15 2 pm: dial tone OK, levels OK, modem replaced. | Closed | 2025-12-16 |
| CV25-4440 | 2025-12-15 08:20 | R-26 | Internet | Internet light blinking since she got up at 6. | RC 12/15 pm: all green on arrival. NTF. | Closed | 2025-12-16 |
| CV25-4445 | 2025-12-16 07:40 | R-22 | Phone | Phone out again early this morning. | RC 12/16 pm: NTF. Modem replaced. | Closed | 2025-12-17 |
| CV25-4450 | 2025-12-16 18:15 | D-08 | Internet | Cuts out every evening around the news. |   | Open |   |
| CV25-4452 | 2025-12-16 19:45 | HA-210 | Phone | Evening calls break up. Wants to know when it will be fixed for good, not just better. | Better since 12/17 but he still hears it some nights. | Open |   |
| CV25-4455 | 2025-12-17 10:05 | L-22 | Account | Will be away 12/20 to 12/28. Unplugging everything. | Noted. | Closed | 2025-12-17 |
| CV25-4460 | 2025-12-18 09:15 | L-01 | Internet | Upload is terrible since yesterday. Cannot send photos at any hour. |   | Open |   |
| CV25-4461 | 2025-12-18 13:50 | HC-103 | Phone | Other party cannot hear resident well, she hears them fine. All day, not just evenings. |   | Open |   |
| CV25-4464 | 2025-12-18 14:30 | L-14 | Account | Away 12/22 through 1/2. Will switch off power strips for TV corner and modem. Keep service active. | Noted on account. | Closed | 2025-12-18 |
| CV25-4467 | 2025-12-19 02:40 | HC-NS1 | Phone | Nurse station phone and both hall phones dead about 10 minutes at 2:15 am. Back now. |   | Open |   |
| CV25-4468 | 2025-12-19 08:10 | HC-207 | Phone | Phone and TV both went off in the night. Aide says whole building. |   | Open |   |
| CV25-4470 | 2025-12-19 11:20 | HC-101 | Phone | One-way audio on calls, daytime too. Started this week. | JW 12/19: DS good. Tx reads 51. Replaced eMTA, no change. | Open |   |
| CV25-4477 | 2025-12-19 15:00 | R-09 | Account | Away 12/22 to 1/2, please do not disconnect. | Noted. | Closed | 2025-12-19 |
| CV25-4484 | 2025-12-20 10:30 | L-06 | Internet | Video calls freeze on the other person's end. Started Thursday. |   | Open |   |
| CV25-4487 | 2025-12-21 16:20 | HA-206 | Internet | Internet drops any time of day for 2 or 3 minutes, all the lights go out and start over. |   | Open |   |
| CV25-4489 | 2025-12-22 08:05 | HC-NS2 | Phone | 3 am outage again at the Health Center, about 8 minutes. Night supervisor logged it. |   | Open |   |
| CV25-4492 | 2025-12-22 10:24 | HC-308 | Internet | No internet or phone right now, mid-morning. | JS: lots of calls at once, all buildings. | Open |   |
| CV25-4499 | 2025-12-23 09:40 | HC-105 | Phone | Family says her voice cuts in and out on every call. |   | Open |   |
| CV25-4506 | 2025-12-23 14:10 | D-17 | Internet | Printer will not connect to the wireless since new router from grandson. |   | Open |   |
| CV25-4511 | 2025-12-26 11:15 | R-08 | TV | The high definition channels at the top of the guide break into squares. Started with the rain on Christmas Eve. |   | Open |   |
| CV25-4513 | 2025-12-27 13:30 | L-05 | Internet | Upload test shows under 1 meg. Download is normal. |   | Open |   |
| CV25-4516 | 2025-12-29 09:50 | L-21 | TV | Son-in-law put TVs in both bedrooms yesterday using a splitter he had. Now pictures freeze and the phone cuts out. |   | Open |   |
| CV25-4517 | 2025-12-29 17:58 | HC-NS1 | Phone | All phones and TVs out at Health Center for 15 minutes from about 5:40 pm. Lights flickered first. |   | Open |   |
| CV25-4518 | 2025-12-29 18:05 | HC-310 | TV | TV went black at supper time, back now. |   | Open |   |
| CV25-4523 | 2025-12-30 07:20 | R-31 | Phone | No phone when he woke up, second time this month. |   | Open |   |
| CV25-4530 | 2025-12-30 08:30 | R-24 | Internet | Internet down this morning, modem keeps hunting. | RC 12/30 1 pm: 4 bars, levels good. Modem replaced. | Open |   |
| CV25-4532 | 2025-12-30 08:45 | D-28 | TV | Cannot find the movie app on the new TV. |   | Open |   |
| CV25-4534 | 2025-12-31 07:15 | R-18 | Phone | Pendant base says NO LINE this morning. Resident worried about falling. |   | Open |   |
| CV25-4539 | 2025-12-31 08:25 | R-23 | Internet | Out at breakfast, fine by lunch. Same as yesterday. |   | Open |   |
| CV25-4546 | 2025-12-31 08:40 | R-16 | Phone | Phone dead early this morning and yesterday too. | JS: neighbors on either side at R-15 and R-17 say theirs is OK. | Open |   |
| CV26-1004 | 2026-01-01 07:50 | R-32 | TV | Low number channels break up and internet is out. Cold in the house, is it related? |   | Open |   |
| CV26-1006 | 2026-01-01 08:35 | R-28 | Phone | No dial tone at 7:30. Third time. |   | Open |   |
| CV26-1007 | 2026-01-03 08:30 | HA-308 | TV | Top of the guide channels tiling since last night. Wet ceiling in the stairwell by her door. |   | Open |   |
| CV26-1009 | 2026-01-03 09:15 | HA-305 | Internet | Internet slow since the pipe leak. |   | Open |   |
| CV26-1014 | 2026-01-03 11:40 | L-14 | TV | Home from trip. Same two channels break up that broke up before Christmas. Others perfect. Home Fridays after 1 pm, out most other days. |   | Open |   |
| CV26-1016 | 2026-01-04 05:55 | D-10 | All services | Everything went off around quarter to six and is still off. Power company outage too. | JS: power back 5:53. | Open |   |
| CV26-1017 | 2026-01-04 06:10 | HA-204 | All services | TV, phone and internet all out before 6. Thought we had batteries for this. |   | Open |   |
| CV26-1018 | 2026-01-04 06:15 | HC-NS3 | Phone | Health Center lost phones at 5:22, a good 20 minutes before the rest of campus did. Supervisor wants to know why. |   | Open |   |
| CV26-1019 | 2026-01-04 07:30 | L-16 | All services | Off this morning about 10 minutes. |   | Open |   |
| CV26-1024 | 2026-01-04 18:10 | HC-211 | Phone | Calls drop and the phone goes dead by itself, off and on all day since they moved the bed yesterday. |   | Open |   |
| CV26-1031 | 2026-01-05 08:15 | HC-NS1 | Phone | Another 3 am outage, 8 or 9 minutes. Night supervisor asks if somebody is working on it at that hour. | JS: nobody scheduled. | Open |   |
| CV26-1036 | 2026-01-05 13:20 | HA-301 | TV | Picture squares on upper channels, worse than the weekend. |   | Open |   |
| CV26-1039 | 2026-01-05 15:10 | D-05 | TV | Two channels side by side break up all the time, rest are fine. |   | Open |   |
| CV26-1046 | 2026-01-06 10:00 | L-35 | Internet | Wireless does not reach the sunroom. |   | Open |   |
| CV26-1047 | 2026-01-06 14:45 | HA-313 | TV | Third floor lounge TV and hers both freezing. |   | Open |   |
| CV26-1052 | 2026-01-06 16:20 | HC-106 | Phone | Daughter can barely hear resident. Every call. |   | Open |   |
| CV26-1054 | 2026-01-07 11:05 | HC-211 | Internet | Tablet keeps losing connection. Room phone still drops. |   | Open |   |

… (27 more rows in the original file)

**Sheet: Units**

| Unit list, Beaverdam Ridge. Last full audit 08/2022. Device and MAC columns refresh nightly from billing. |   |   |   |   |   |
|---|---|---|---|---|---|
| Unit | Tap | Drop ft (RG-6) | Device | CM MAC | Remarks |
| D-01 | A1-T1 | 75 | CM | a0:b4:39:ed:b6:bf |   |
| D-02 | A1-T1 | 71 | eMTA | 3c:7a:8a:b4:dd:17 |   |
| D-03 | A1-T1 | 141 | eMTA | 3c:7a:8a:f9:9b:5e |   |
| D-04 | A1-T1 | 144 | eMTA | 00:15:d1:c6:e1:93 |   |
| D-05 | A1-T1 | 102 | CM | 3c:7a:8a:d3:19:58 |   |
| D-06 | A1-T1 | 101 | eMTA | a0:b4:39:ca:68:12 |   |
| D-07 | A1-T1 | 83 | CM | 3c:7a:8a:53:ff:7e |   |
| D-08 | A1-T2 | 105 | eMTA | 3c:7a:8a:1c:e7:a6 |   |
| D-09 | A1-T2 | 111 | eMTA | 00:15:d1:b2:87:ec |   |
| D-10 | A1-T2 | 94 | CM | 3c:7a:8a:d4:33:1c |   |
| D-11 | A1-T2 | 129 | CM | a0:b4:39:77:75:b8 |   |
| D-12 | A1-T2 | 100 | eMTA | a0:b4:39:88:68:d9 |   |
| D-13 | A1-T2 | 100 | CM | a0:b4:39:8e:d4:bc |   |
| D-14 | A1-T2 | 127 | eMTA | 3c:7a:8a:75:3d:01 |   |
| D-15 | A1-T3 | 81 | CM | a0:b4:39:6d:d8:84 |   |
| D-16 | A1-T3 | 70 | eMTA | 00:15:d1:ba:05:49 |   |
| D-17 | A1-T3 | 96 | CM | 3c:7a:8a:93:e4:9c |   |
| D-18 | A1-T3 | 77 | eMTA | a0:b4:39:00:b7:5d |   |
| D-19 | A1-T3 | 112 |   |   | No service |
| D-20 | A1-T3 | 113 | CM | 00:15:d1:fb:c5:8d |   |
| D-21 | A1-T4 | 101 | CM | a0:b4:39:0b:93:2c |   |
| D-22 | A1-T4 | 128 | CM | a0:b4:39:29:0a:11 |   |
| D-23 | A1-T4 | 70 | CM | a0:b4:39:9f:77:8d |   |
| D-24 | A1-T4 | 76 | eMTA | a0:b4:39:04:09:11 |   |
| D-25 | A1-T4 | 120 | eMTA | a0:b4:39:00:e1:96 |   |
| D-26 | A1-T4 | 115 | CM | 00:15:d1:74:83:c8 |   |
| D-27 | A1-T5 | 85 | eMTA | 00:15:d1:5c:f7:a4 |   |
| D-28 | A1-T5 | 90 | CM | 00:15:d1:39:53:52 |   |
| D-29 | A1-T5 | 85 | CM | 00:15:d1:b6:27:6a |   |
| D-30 | A1-T5 | 98 |   |   | No service |
| D-31 | A1-T5 | 99 | eMTA | a0:b4:39:9a:b7:f8 |   |
| D-32 | A1-T5 | 84 | eMTA | 3c:7a:8a:46:b2:9f |   |
| L-01 | A2-T1 | 119 | eMTA | 00:15:d1:1a:98:32 |   |
| L-02 | A2-T1 | 132 | eMTA | 3c:7a:8a:e3:dd:6b |   |
| L-03 | A2-T1 | 118 | CM | 00:15:d1:e2:a0:fc |   |
| L-04 | A2-T1 | 142 | eMTA | 3c:7a:8a:5e:3c:d5 |   |
| L-05 | A2-T1 | 109 | CM | 00:15:d1:76:01:b8 |   |
| L-06 | A2-T1 | 145 | CM | 3c:7a:8a:17:cd:e2 |   |
| L-07 | A2-T2 | 148 | eMTA | 00:15:d1:27:1c:a5 |   |
| L-08 | A2-T2 | 102 | CM | 3c:7a:8a:79:57:8e |   |
| L-09 | A2-T2 | 132 | CM | 3c:7a:8a:0c:37:3c |   |
| L-10 | A2-T2 | 111 | CM | a0:b4:39:36:d7:cc |   |
| L-11 | A2-T2 | 112 | eMTA | a0:b4:39:d8:33:85 |   |
| L-12 | A2-T2 | 73 | eMTA | 3c:7a:8a:50:9e:15 |   |
| L-13 | A2-T3 | 77 | CM | 00:15:d1:5a:95:27 |   |
| L-14 | A2-T3 | 123 | CM | 00:15:d1:e6:de:44 |   |
| L-15 | A2-T3 | 117 | CM | 00:15:d1:e9:76:3f |   |
| L-16 | A2-T3 | 134 | eMTA | 3c:7a:8a:39:39:e1 |   |
| L-17 | A2-T3 | 142 | CM | a0:b4:39:dd:1d:52 |   |
| L-18 | A2-T3 | 89 |   |   | No service |
| L-19 | A2-T4 | 73 | CM | 3c:7a:8a:23:87:2b |   |
| L-20 | A2-T4 | 108 | eMTA | 3c:7a:8a:c0:93:7e |   |
| L-21 | A2-T4 | 138 | CM | a0:b4:39:5a:34:39 |   |
| L-22 | A2-T4 | 87 | CM | a0:b4:39:6d:92:ce |   |
| L-23 | A2-T4 | 146 | eMTA | a0:b4:39:79:1d:70 |   |
| L-24 | A2-T4 | 137 | CM | a0:b4:39:ef:e1:9d |   |
| L-25 | A2-T5 | 122 | CM | 00:15:d1:a4:10:a6 |   |
| L-26 | A2-T5 | 136 | eMTA | 00:15:d1:d4:e4:da |   |

… (131 more rows in the original file)

## Exhibit\_C\_outage\_rules.pdf

[Open the file](inputs/Exhibit_C_outage_rules.pdf) · PDF, 3 KB

```
EXHIBIT C
SCHEDULED WORK AND OUTAGES
Bulk Services Agreement between Beaverdam Ridge Retirement Community, Inc. ("Community") and
Craggy View Cable & Data, Inc. ("Provider"), dated March 1, 2023.
C-1. Independent living (Dogwood Lane, Laurel Loop, Rhododendron Way, Hawthorn Hall)
(a) Work that interrupts service to more than eight units shall be done between 9:00 a.m. and 4:00 p.m.,
Monday through Friday, or under C-2(b) hours. Notice shall reach the Director of Plant Operations by
12:00 noon on the business day before the work.
(b) Interruptions under five minutes do not need notice.
(c) Entry to a residence requires the resident or a Community escort. Entry hours are 9:00 a.m. to 5:00
p.m.
C-2. Health Center
(a) The Health Center telephone service supports nurse stations and pendant bases. Provider shall not
interrupt it for planned work except as stated here.
(b) Planned interruptions shall take place between 1:00 a.m. and 4:00 a.m., Tuesday through
Thursday, shall not exceed 60 minutes in total on any night, and require written notice at least 72 hours
before the start.
(c) Notices are received Monday through Friday, 8:00 a.m. to 4:30 p.m., except holidays observed by
the Community. A notice sent at any other time is received when the office next opens.
(d) Before service is taken down, Provider shall confirm with the night supervisor that backup radios are
in hand at each nurse station, and shall confirm restoration at each nurse station before leaving.
(e) Resident rooms may be entered 10:00 a.m. to 4:00 p.m. with a Community escort.
C-3. Emergency repair
C-1 and C-2 notice and hours do not apply to work needed to restore service that is out at the time.
C-4. Holidays observed
New Year's Day, Martin Luther King Jr. Day, Memorial Day, Independence Day, Labor Day,
Thanksgiving Day and the day after, Christmas Eve, Christmas Day.
C-5. Notices
To: Frank Stallworth, Director of Plant Operations. Notices shall state the date, start time, expected
length, the buildings or units affected, and a contact for the night of the work.
Exhibit C, page 1 of 1
```

## PS-1\_event\_log.txt

[Open the file](inputs/PS-1_event_log.txt) · text, 20 KB

```
CRAGGY VIEW CABLE & DATA  -  STANDBY POWER SUPPLY TRANSPONDER
UNIT: BDR PS-1   COMMONS BASEMENT   OUTPUT TAP 60V   RATED 15A   INVERTER 60V NOM
BATTERY: 3 x 12V 100AH AGM SERIES (36V)   INSTALLED 11/2019
EXPORT: 2026-01-13 15:02   RANGE: 2025-12-08 00:00 - 2026-01-13 14:00   6-HR STATUS + EVENTS
------------------------------------------------------------------------------------------------
2025-12-08 00:00:02  STATUS   MODE=LINE      IN=120.5  OUT=61.3V 5.90A  BATT=40.6V FLOAT  TEMP=41F
2025-12-08 03:00:05  SELFTEST START (SCHED, 14-DAY)
2025-12-08 03:00:07  XFER     MODE=INVERTER  OUT=57.2V  BATT=37.9V
2025-12-08 03:01:05  STATUS   MODE=INVERTER  IN=120.3  OUT=57.1V 6.24A  BATT=37.6V DISCH
2025-12-08 03:02:05  STATUS   MODE=INVERTER  IN=120.3  OUT=57.0V 6.35A  BATT=37.4V DISCH
2025-12-08 03:03:05  STATUS   MODE=INVERTER  IN=120.3  OUT=56.8V 6.29A  BATT=37.1V DISCH
2025-12-08 03:04:05  STATUS   MODE=INVERTER  IN=120.3  OUT=56.7V 6.14A  BATT=36.9V DISCH
2025-12-08 03:05:05  SELFTEST END  RESULT=PASS
2025-12-08 03:05:08  XFER     MODE=LINE      OUT=61.2V   NEXT SELFTEST 2025-12-22 03:00
2025-12-08 06:00:08  STATUS   MODE=LINE      IN=121.6  OUT=61.3V 5.76A  BATT=40.6V FLOAT  TEMP=35F
2025-12-08 12:00:07  STATUS   MODE=LINE      IN=121.8  OUT=61.2V 5.88A  BATT=40.8V FLOAT  TEMP=48F
2025-12-08 18:00:04  STATUS   MODE=LINE      IN=119.8  OUT=61.2V 5.82A  BATT=40.6V FLOAT  TEMP=52F
2025-12-09 00:00:07  STATUS   MODE=LINE      IN=120.4  OUT=61.2V 5.79A  BATT=40.7V FLOAT  TEMP=44F
2025-12-09 06:00:01  STATUS   MODE=LINE      IN=120.6  OUT=61.4V 5.83A  BATT=40.5V FLOAT  TEMP=39F
2025-12-09 12:00:03  STATUS   MODE=LINE      IN=119.9  OUT=61.2V 5.84A  BATT=40.5V FLOAT  TEMP=53F
2025-12-09 18:00:02  STATUS   MODE=LINE      IN=119.0  OUT=61.2V 5.81A  BATT=40.4V FLOAT  TEMP=57F
2025-12-10 00:00:02  STATUS   MODE=LINE      IN=121.4  OUT=61.2V 5.82A  BATT=40.6V FLOAT  TEMP=49F
2025-12-10 06:00:01  STATUS   MODE=LINE      IN=121.2  OUT=61.1V 5.80A  BATT=40.7V FLOAT  TEMP=44F
2025-12-10 12:00:06  STATUS   MODE=LINE      IN=120.4  OUT=61.0V 5.79A  BATT=40.5V FLOAT  TEMP=56F
2025-12-10 18:00:02  STATUS   MODE=LINE      IN=119.2  OUT=61.3V 5.84A  BATT=40.6V FLOAT  TEMP=59F
2025-12-11 00:00:06  STATUS   MODE=LINE      IN=119.9  OUT=61.3V 5.83A  BATT=40.5V FLOAT  TEMP=49F
2025-12-11 06:00:05  STATUS   MODE=LINE      IN=120.1  OUT=61.3V 5.78A  BATT=40.5V FLOAT  TEMP=42F
2025-12-11 12:00:07  STATUS   MODE=LINE      IN=119.4  OUT=61.4V 5.87A  BATT=40.6V FLOAT  TEMP=51F
2025-12-11 18:00:03  STATUS   MODE=LINE      IN=120.8  OUT=61.2V 5.76A  BATT=40.6V FLOAT  TEMP=53F
2025-12-12 00:00:01  STATUS   MODE=LINE      IN=119.0  OUT=61.2V 6.02A  BATT=40.5V FLOAT  TEMP=41F
2025-12-12 06:00:03  STATUS   MODE=LINE      IN=121.1  OUT=61.3V 6.01A  BATT=40.7V FLOAT  TEMP=33F
2025-12-12 12:00:05  STATUS   MODE=LINE      IN=121.1  OUT=61.2V 5.97A  BATT=40.8V FLOAT  TEMP=45F
2025-12-12 18:00:06  STATUS   MODE=LINE      IN=120.9  OUT=61.1V 6.06A  BATT=40.6V FLOAT  TEMP=48F
2025-12-13 00:00:06  STATUS   MODE=LINE      IN=119.8  OUT=61.3V 6.04A  BATT=40.7V FLOAT  TEMP=37F
2025-12-13 06:00:02  STATUS   MODE=LINE      IN=121.3  OUT=61.3V 6.07A  BATT=40.7V FLOAT  TEMP=30F
2025-12-13 12:00:01  STATUS   MODE=LINE      IN=119.7  OUT=61.1V 6.01A  BATT=40.5V FLOAT  TEMP=43F
2025-12-13 18:00:02  STATUS   MODE=LINE      IN=121.7  OUT=61.2V 6.03A  BATT=40.6V FLOAT  TEMP=47F
2025-12-14 00:00:08  STATUS   MODE=LINE      IN=121.1  OUT=61.2V 6.06A  BATT=40.6V FLOAT  TEMP=39F
2025-12-14 06:00:02  STATUS   MODE=LINE      IN=120.5  OUT=61.3V 6.09A  BATT=40.8V FLOAT  TEMP=34F
2025-12-14 12:00:01  STATUS   MODE=LINE      IN=120.6  OUT=61.2V 6.08A  BATT=40.5V FLOAT  TEMP=43F
2025-12-14 18:00:03  STATUS   MODE=LINE      IN=118.5  OUT=61.3V 6.06A  BATT=40.8V FLOAT  TEMP=45F
2025-12-15 00:00:02  STATUS   MODE=LINE      IN=120.0  OUT=61.1V 6.09A  BATT=40.7V FLOAT  TEMP=33F
2025-12-15 06:00:04  STATUS   MODE=LINE      IN=121.2  OUT=61.2V 6.10A  BATT=40.7V FLOAT  TEMP=24F
2025-12-15 12:00:01  STATUS   MODE=LINE      IN=120.1  OUT=61.2V 6.02A  BATT=40.5V FLOAT  TEMP=37F
2025-12-15 18:00:02  STATUS   MODE=LINE      IN=119.9  OUT=61.1V 6.03A  BATT=40.6V FLOAT  TEMP=40F
2025-12-16 00:00:01  STATUS   MODE=LINE      IN=121.7  OUT=61.2V 6.06A  BATT=40.6V FLOAT  TEMP=31F
2025-12-16 06:00:08  STATUS   MODE=LINE      IN=119.8  OUT=61.1V 6.01A  BATT=40.6V FLOAT  TEMP=25F
2025-12-16 12:00:08  STATUS   MODE=LINE      IN=121.2  OUT=61.2V 6.10A  BATT=40.6V FLOAT  TEMP=39F
2025-12-16 18:00:07  STATUS   MODE=LINE      IN=118.4  OUT=61.2V 6.05A  BATT=40.7V FLOAT  TEMP=44F
2025-12-17 00:00:08  STATUS   MODE=LINE      IN=121.6  OUT=61.2V 6.02A  BATT=40.8V FLOAT  TEMP=37F
2025-12-17 06:00:03  STATUS   MODE=LINE      IN=120.7  OUT=61.1V 6.07A  BATT=40.7V FLOAT  TEMP=33F
2025-12-17 12:00:06  STATUS   MODE=LINE      IN=119.4  OUT=61.2V 5.98A  BATT=40.7V FLOAT  TEMP=49F
2025-12-17 18:00:03  STATUS   MODE=LINE      IN=119.7  OUT=61.1V 6.03A  BATT=40.5V FLOAT  TEMP=54F
2025-12-18 00:00:01  STATUS   MODE=LINE      IN=121.6  OUT=61.2V 6.05A  BATT=40.7V FLOAT  TEMP=48F
2025-12-18 06:00:05  STATUS   MODE=LINE      IN=121.2  OUT=61.2V 5.98A  BATT=40.5V FLOAT  TEMP=44F
2025-12-18 12:00:04  STATUS   MODE=LINE      IN=121.7  OUT=61.2V 6.03A  BATT=40.6V FLOAT  TEMP=56F
2025-12-18 18:00:06  STATUS   MODE=LINE      IN=120.7  OUT=61.3V 6.10A  BATT=40.7V FLOAT  TEMP=59F
2025-12-19 00:00:02  STATUS   MODE=LINE      IN=121.0  OUT=61.2V 6.09A  BATT=40.6V FLOAT  TEMP=52F
2025-12-19 02:14:22  ALARM    UTILITY FAIL
2025-12-19 02:14:24  XFER     MODE=INVERTER  OUT=56.8V  BATT=37.4V
2025-12-19 02:15:22  STATUS   MODE=INVERTER  IN=  0.0  OUT=56.7V 5.10A  BATT=37.1V DISCH
2025-12-19 02:16:22  STATUS   MODE=INVERTER  IN=  0.0  OUT=56.6V 5.07A  BATT=36.8V DISCH
2025-12-19 02:17:22  STATUS   MODE=INVERTER  IN=  0.0  OUT=56.5V 5.04A  BATT=36.5V DISCH
2025-12-19 02:18:22  STATUS   MODE=INVERTER  IN=  0.0  OUT=56.5V 5.15A  BATT=36.2V DISCH
2025-12-19 02:19:22  STATUS   MODE=INVERTER  IN=  0.0  OUT=56.4V 7.04A  BATT=35.9V DISCH
2025-12-19 02:20:22  STATUS   MODE=INVERTER  IN=  0.0  OUT=56.3V 6.95A  BATT=35.6V DISCH
2025-12-19 02:20:34  UTILITY RESTORED  IN=120.1
2025-12-19 02:20:48  XFER     MODE=LINE      OUT=61.2V
2025-12-19 06:00:02  STATUS   MODE=LINE      IN=121.1  OUT=61.2V 6.05A  BATT=40.6V FLOAT  TEMP=47F
2025-12-19 12:00:04  STATUS   MODE=LINE      IN=120.8  OUT=61.1V 6.07A  BATT=40.6V FLOAT  TEMP=58F
2025-12-19 18:00:01  STATUS   MODE=LINE      IN=121.3  OUT=61.3V 6.07A  BATT=40.5V FLOAT  TEMP=60F
2025-12-20 00:00:05  STATUS   MODE=LINE      IN=121.4  OUT=61.1V 5.97A  BATT=40.6V FLOAT  TEMP=48F
2025-12-20 06:00:02  STATUS   MODE=LINE      IN=119.1  OUT=61.2V 6.02A  BATT=40.8V FLOAT  TEMP=39F
2025-12-20 12:00:03  STATUS   MODE=LINE      IN=120.7  OUT=61.2V 6.08A  BATT=40.5V FLOAT  TEMP=48F
2025-12-20 18:00:08  STATUS   MODE=LINE      IN=119.9  OUT=61.3V 6.09A  BATT=40.6V FLOAT  TEMP=50F
2025-12-21 00:00:01  STATUS   MODE=LINE      IN=121.0  OUT=61.3V 6.08A  BATT=40.5V FLOAT  TEMP=39F
2025-12-21 06:00:08  STATUS   MODE=LINE      IN=121.3  OUT=61.3V 6.06A  BATT=40.8V FLOAT  TEMP=32F
2025-12-21 12:00:05  STATUS   MODE=LINE      IN=121.2  OUT=61.3V 5.99A  BATT=40.6V FLOAT  TEMP=46F
2025-12-21 18:00:03  STATUS   MODE=LINE      IN=120.4  OUT=61.2V 6.07A  BATT=40.5V FLOAT  TEMP=50F
2025-12-22 00:00:08  STATUS   MODE=LINE      IN=121.7  OUT=61.3V 6.08A  BATT=40.6V FLOAT  TEMP=41F
2025-12-22 03:00:04  SELFTEST START (SCHED, 14-DAY)
2025-12-22 03:00:06  XFER     MODE=INVERTER  OUT=56.8V  BATT=37.2V
2025-12-22 03:01:04  STATUS   MODE=INVERTER  IN=120.3  OUT=56.7V 6.92A  BATT=36.8V DISCH
2025-12-22 03:02:04  STATUS   MODE=INVERTER  IN=120.3  OUT=56.6V 6.98A  BATT=36.5V DISCH
2025-12-22 03:03:04  STATUS   MODE=INVERTER  IN=120.3  OUT=56.6V 6.96A  BATT=36.1V DISCH
2025-12-22 03:04:04  STATUS   MODE=INVERTER  IN=120.3  OUT=56.5V 7.03A  BATT=35.8V DISCH
2025-12-22 03:05:04  SELFTEST END  RESULT=PASS  WARN BATT VOLTAGE LOW UNDER LOAD
2025-12-22 03:05:07  XFER     MODE=LINE      OUT=61.2V   NEXT SELFTEST 2026-01-05 03:00
2025-12-22 06:00:01  STATUS   MODE=LINE      IN=122.2  OUT=61.2V 6.05A  BATT=40.7V FLOAT  TEMP=35F
2025-12-22 12:00:03  STATUS   MODE=LINE      IN=121.5  OUT=61.3V 6.09A  BATT=40.7V FLOAT  TEMP=50F
2025-12-22 18:00:07  STATUS   MODE=LINE      IN=120.7  OUT=61.3V 5.99A  BATT=40.7V FLOAT  TEMP=55F
2025-12-23 00:00:06  STATUS   MODE=LINE      IN=121.7  OUT=61.2V 6.09A  BATT=40.8V FLOAT  TEMP=48F
2025-12-23 06:00:01  STATUS   MODE=LINE      IN=119.2  OUT=61.1V 6.08A  BATT=40.5V FLOAT  TEMP=43F
2025-12-23 12:00:04  STATUS   MODE=LINE      IN=119.8  OUT=61.3V 6.04A  BATT=40.6V FLOAT  TEMP=57F
2025-12-23 18:00:07  STATUS   MODE=LINE      IN=121.2  OUT=61.1V 6.06A  BATT=40.6V FLOAT  TEMP=61F
2025-12-24 00:00:06  STATUS   MODE=LINE      IN=121.7  OUT=61.1V 6.07A  BATT=40.4V FLOAT  TEMP=54F
2025-12-24 06:00:03  STATUS   MODE=LINE      IN=121.5  OUT=61.2V 6.09A  BATT=40.8V FLOAT  TEMP=49F
2025-12-24 12:00:06  STATUS   MODE=LINE      IN=118.8  OUT=61.1V 6.02A  BATT=40.7V FLOAT  TEMP=60F
2025-12-24 18:00:02  STATUS   MODE=LINE      IN=121.5  OUT=61.3V 6.05A  BATT=40.6V FLOAT  TEMP=62F
2025-12-25 00:00:02  STATUS   MODE=LINE      IN=120.8  OUT=61.2V 6.00A  BATT=40.7V FLOAT  TEMP=53F
2025-12-25 06:00:05  STATUS   MODE=LINE      IN=120.1  OUT=61.3V 6.12A  BATT=40.7V FLOAT  TEMP=46F
2025-12-25 12:00:07  STATUS   MODE=LINE      IN=121.2  OUT=61.1V 6.07A  BATT=40.7V FLOAT  TEMP=57F
2025-12-25 18:00:07  STATUS   MODE=LINE      IN=120.8  OUT=61.1V 6.05A  BATT=40.6V FLOAT  TEMP=59F
2025-12-26 00:00:02  STATUS   MODE=LINE      IN=119.0  OUT=61.3V 6.07A  BATT=40.6V FLOAT  TEMP=49F
2025-12-26 06:00:05  STATUS   MODE=LINE      IN=121.9  OUT=61.4V 6.13A  BATT=40.5V FLOAT  TEMP=42F
2025-12-26 12:00:07  STATUS   MODE=LINE      IN=121.2  OUT=61.2V 6.02A  BATT=40.6V FLOAT  TEMP=54F
2025-12-26 18:00:06  STATUS   MODE=LINE      IN=121.7  OUT=61.3V 6.07A  BATT=40.6V FLOAT  TEMP=57F
2025-12-27 00:00:01  STATUS   MODE=LINE      IN=120.4  OUT=61.3V 6.08A  BATT=40.5V FLOAT  TEMP=47F
2025-12-27 06:00:08  STATUS   MODE=LINE      IN=120.5  OUT=61.2V 6.04A  BATT=40.6V FLOAT  TEMP=40F
2025-12-27 12:00:07  STATUS   MODE=LINE      IN=119.1  OUT=61.2V 6.00A  BATT=40.7V FLOAT  TEMP=52F
2025-12-27 18:00:06  STATUS   MODE=LINE      IN=120.2  OUT=61.3V 6.02A  BATT=40.7V FLOAT  TEMP=56F
2025-12-28 00:00:04  STATUS   MODE=LINE      IN=122.1  OUT=61.3V 6.01A  BATT=40.7V FLOAT  TEMP=49F
2025-12-28 06:00:07  STATUS   MODE=LINE      IN=119.9  OUT=61.1V 5.97A  BATT=40.4V FLOAT  TEMP=45F
2025-12-28 12:00:06  STATUS   MODE=LINE      IN=119.6  OUT=61.3V 6.07A  BATT=40.5V FLOAT  TEMP=58F
2025-12-28 18:00:08  STATUS   MODE=LINE      IN=120.7  OUT=61.4V 6.11A  BATT=40.5V FLOAT  TEMP=61F
2025-12-29 00:00:07  STATUS   MODE=LINE      IN=122.1  OUT=61.1V 6.06A  BATT=40.6V FLOAT  TEMP=48F
2025-12-29 06:00:04  STATUS   MODE=LINE      IN=120.0  OUT=61.1V 6.08A  BATT=40.6V FLOAT  TEMP=39F
2025-12-29 12:00:04  STATUS   MODE=LINE      IN=120.5  OUT=61.2V 6.11A  BATT=40.7V FLOAT  TEMP=49F
2025-12-29 17:40:51  ALARM    UTILITY FAIL
2025-12-29 17:40:53  XFER     MODE=INVERTER  OUT=56.7V  BATT=37.0V
2025-12-29 17:42:51  STATUS   MODE=INVERTER  IN=  0.0  OUT=56.5V 6.85A  BATT=36.5V DISCH
2025-12-29 17:44:51  STATUS   MODE=INVERTER  IN=  0.0  OUT=56.3V 6.93A  BATT=35.9V DISCH
2025-12-29 17:46:51  STATUS   MODE=INVERTER  IN=  0.0  OUT=56.1V 6.84A  BATT=35.4V DISCH
2025-12-29 17:48:51  STATUS   MODE=INVERTER  IN=  0.0  OUT=55.9V 6.86A  BATT=34.9V DISCH
2025-12-29 17:50:51  STATUS   MODE=INVERTER  IN=  0.0  OUT=55.7V 6.92A  BATT=34.4V DISCH
2025-12-29 17:52:15  UTILITY RESTORED  IN=120.1
2025-12-29 17:52:29  XFER     MODE=LINE      OUT=61.2V
2025-12-29 18:00:07  STATUS   MODE=LINE      IN=121.6  OUT=61.0V 6.03A  BATT=40.7V FLOAT  TEMP=50F
2025-12-30 00:00:07  STATUS   MODE=LINE      IN=121.3  OUT=61.2V 6.09A  BATT=40.6V FLOAT  TEMP=34F
2025-12-30 06:00:06  STATUS   MODE=LINE      IN=120.8  OUT=61.3V 6.09A  BATT=40.7V FLOAT  TEMP=23F
2025-12-30 12:00:06  STATUS   MODE=LINE      IN=119.5  OUT=61.2V 6.09A  BATT=40.7V FLOAT  TEMP=35F
2025-12-30 18:00:08  STATUS   MODE=LINE      IN=120.2  OUT=61.1V 6.05A  BATT=40.7V FLOAT  TEMP=37F
2025-12-31 00:00:08  STATUS   MODE=LINE      IN=120.3  OUT=61.1V 5.99A  BATT=40.6V FLOAT  TEMP=28F
2025-12-31 06:00:03  STATUS   MODE=LINE      IN=119.6  OUT=61.2V 6.06A  BATT=40.6V FLOAT  TEMP=22F
2025-12-31 12:00:01  STATUS   MODE=LINE      IN=120.0  OUT=61.1V 5.96A  BATT=40.5V FLOAT  TEMP=36F
2025-12-31 18:00:04  STATUS   MODE=LINE      IN=121.5  OUT=61.2V 6.00A  BATT=40.5V FLOAT  TEMP=40F
2026-01-01 00:00:03  STATUS   MODE=LINE      IN=123.1  OUT=61.3V 6.06A  BATT=40.8V FLOAT  TEMP=31F
2026-01-01 06:00:02  STATUS   MODE=LINE      IN=120.7  OUT=61.3V 6.05A  BATT=40.6V FLOAT  TEMP=25F
2026-01-01 12:00:05  STATUS   MODE=LINE      IN=120.8  OUT=61.2V 6.04A  BATT=40.4V FLOAT  TEMP=39F
2026-01-01 18:00:04  STATUS   MODE=LINE      IN=121.5  OUT=61.1V 6.03A  BATT=40.4V FLOAT  TEMP=43F
2026-01-02 00:00:08  STATUS   MODE=LINE      IN=119.6  OUT=61.2V 6.06A  BATT=40.6V FLOAT  TEMP=36F
2026-01-02 06:00:06  STATUS   MODE=LINE      IN=122.9  OUT=61.1V 6.02A  BATT=40.6V FLOAT  TEMP=32F
2026-01-02 12:00:05  STATUS   MODE=LINE      IN=121.5  OUT=61.2V 6.02A  BATT=40.6V FLOAT  TEMP=45F
2026-01-02 18:00:01  STATUS   MODE=LINE      IN=121.1  OUT=61.1V 6.08A  BATT=40.6V FLOAT  TEMP=49F
2026-01-03 00:00:02  STATUS   MODE=LINE      IN=120.6  OUT=61.3V 6.05A  BATT=40.7V FLOAT  TEMP=40F
2026-01-03 06:00:01  STATUS   MODE=LINE      IN=119.9  OUT=61.2V 6.06A  BATT=40.5V FLOAT  TEMP=34F
2026-01-03 12:00:07  STATUS   MODE=LINE      IN=119.7  OUT=61.3V 6.08A  BATT=40.5V FLOAT  TEMP=47F
2026-01-03 18:00:01  STATUS   MODE=LINE      IN=120.4  OUT=61.3V 6.06A  BATT=40.7V FLOAT  TEMP=50F
2026-01-04 00:00:01  STATUS   MODE=LINE      IN=121.1  OUT=61.2V 6.03A  BATT=40.6V FLOAT  TEMP=39F
2026-01-04 05:22:10  ALARM    UTILITY FAIL
2026-01-04 05:22:12  XFER     MODE=INVERTER  OUT=56.6V  BATT=36.8V
2026-01-04 05:24:10  STATUS   MODE=INVERTER  IN=  0.0  OUT=56.4V 4.94A  BATT=36.3V DISCH
2026-01-04 05:26:10  STATUS   MODE=INVERTER  IN=  0.0  OUT=56.2V 5.16A  BATT=35.8V DISCH
2026-01-04 05:28:10  STATUS   MODE=INVERTER  IN=  0.0  OUT=56.0V 5.13A  BATT=35.3V DISCH
2026-01-04 05:30:10  STATUS   MODE=INVERTER  IN=  0.0  OUT=55.8V 6.83A  BATT=34.8V DISCH
2026-01-04 05:32:10  STATUS   MODE=INVERTER  IN=  0.0  OUT=55.6V 6.87A  BATT=34.3V DISCH
2026-01-04 05:34:10  STATUS   MODE=INVERTER  IN=  0.0  OUT=55.5V 5.18A  BATT=33.8V DISCH
2026-01-04 05:36:10  STATUS   MODE=INVERTER  IN=  0.0  OUT=55.3V 6.79A  BATT=33.3V DISCH
2026-01-04 05:38:10  STATUS   MODE=INVERTER  IN=  0.0  OUT=55.1V 5.18A  BATT=32.8V DISCH
2026-01-04 05:40:10  STATUS   MODE=INVERTER  IN=  0.0  OUT=54.9V 5.05A  BATT=32.3V DISCH
2026-01-04 05:42:10  STATUS   MODE=INVERTER  IN=  0.0  OUT=54.7V 6.74A  BATT=31.8V DISCH
2026-01-04 05:43:28  ALARM    LOW BATTERY CUTOFF (31.5V)  OUTPUT OFF
2026-01-04 05:52:41  UTILITY RESTORED  IN=118.9
2026-01-04 05:52:56  XFER     MODE=LINE      OUT=61.3V
2026-01-04 06:00:06  STATUS   MODE=LINE      IN=120.4  OUT=61.1V 6.08A  BATT=40.7V FLOAT  TEMP=31F
2026-01-04 12:00:07  STATUS   MODE=LINE      IN=120.3  OUT=61.1V 6.05A  BATT=40.6V FLOAT  TEMP=45F
2026-01-04 18:00:08  STATUS   MODE=LINE      IN=118.7  OUT=61.2V 6.07A  BATT=40.6V FLOAT  TEMP=49F
2026-01-05 00:00:06  STATUS   MODE=LINE      IN=121.6  OUT=61.1V 6.06A  BATT=40.7V FLOAT  TEMP=40F
2026-01-05 03:00:05  SELFTEST START (SCHED, 14-DAY)
2026-01-05 03:00:07  XFER     MODE=INVERTER  OUT=56.2V  BATT=35.9V
2026-01-05 03:01:05  STATUS   MODE=INVERTER  IN=120.3  OUT=56.0V 6.86A  BATT=35.3V DISCH
2026-01-05 03:02:05  STATUS   MODE=INVERTER  IN=120.3  OUT=55.8V 5.07A  BATT=34.7V DISCH
2026-01-05 03:03:05  STATUS   MODE=INVERTER  IN=120.3  OUT=55.7V 7.00A  BATT=34.1V DISCH
2026-01-05 03:04:05  STATUS   MODE=INVERTER  IN=120.3  OUT=55.5V 5.03A  BATT=33.5V DISCH
2026-01-05 03:05:05  SELFTEST END  RESULT=FAIL  BATT BELOW TEST LIMIT (33.0V)
2026-01-05 03:05:08  XFER     MODE=LINE      OUT=61.2V   NEXT SELFTEST 2026-01-19 03:00
2026-01-05 06:00:01  STATUS   MODE=LINE      IN=121.9  OUT=61.2V 6.05A  BATT=40.6V FLOAT  TEMP=33F
2026-01-05 12:00:02  STATUS   MODE=LINE      IN=121.1  OUT=61.2V 6.09A  BATT=40.7V FLOAT  TEMP=47F
2026-01-05 18:00:06  STATUS   MODE=LINE      IN=121.1  OUT=61.2V 6.05A  BATT=40.6V FLOAT  TEMP=52F
2026-01-06 00:00:03  STATUS   MODE=LINE      IN=121.6  OUT=61.2V 6.08A  BATT=40.6V FLOAT  TEMP=44F
2026-01-06 06:00:04  STATUS   MODE=LINE      IN=122.6  OUT=61.3V 6.01A  BATT=40.6V FLOAT  TEMP=38F
2026-01-06 12:00:04  STATUS   MODE=LINE      IN=121.3  OUT=61.2V 6.09A  BATT=40.6V FLOAT  TEMP=51F
2026-01-06 18:00:03  STATUS   MODE=LINE      IN=121.2  OUT=61.2V 6.12A  BATT=40.6V FLOAT  TEMP=54F
2026-01-07 00:00:06  STATUS   MODE=LINE      IN=122.4  OUT=61.2V 6.10A  BATT=40.6V FLOAT  TEMP=43F
2026-01-07 06:00:02  STATUS   MODE=LINE      IN=122.8  OUT=61.2V 6.02A  BATT=40.7V FLOAT  TEMP=35F
2026-01-07 12:00:05  STATUS   MODE=LINE      IN=119.4  OUT=61.2V 6.07A  BATT=40.5V FLOAT  TEMP=47F
2026-01-07 18:00:08  STATUS   MODE=LINE      IN=120.9  OUT=61.3V 6.02A  BATT=40.7V FLOAT  TEMP=49F
2026-01-08 00:00:08  STATUS   MODE=LINE      IN=119.7  OUT=61.2V 6.06A  BATT=40.8V FLOAT  TEMP=31F
2026-01-08 06:00:07  STATUS   MODE=LINE      IN=120.2  OUT=61.3V 6.06A  BATT=40.4V FLOAT  TEMP=19F
2026-01-08 12:00:05  STATUS   MODE=LINE      IN=121.2  OUT=61.2V 6.09A  BATT=40.7V FLOAT  TEMP=27F
2026-01-08 18:00:01  STATUS   MODE=LINE      IN=120.0  OUT=61.2V 6.01A  BATT=40.5V FLOAT  TEMP=29F
2026-01-09 00:00:01  STATUS   MODE=LINE      IN=120.1  OUT=61.3V 6.04A  BATT=40.6V FLOAT  TEMP=22F
2026-01-09 06:00:01  STATUS   MODE=LINE      IN=118.7  OUT=61.2V 6.01A  BATT=40.7V FLOAT  TEMP=17F
2026-01-09 12:00:04  STATUS   MODE=LINE      IN=121.0  OUT=61.4V 6.00A  BATT=40.5V FLOAT  TEMP=30F
2026-01-09 18:00:04  STATUS   MODE=LINE      IN=121.1  OUT=61.3V 6.09A  BATT=40.7V FLOAT  TEMP=34F
2026-01-10 00:00:06  STATUS   MODE=LINE      IN=120.3  OUT=61.2V 5.99A  BATT=40.6V FLOAT  TEMP=27F
2026-01-10 06:00:08  STATUS   MODE=LINE      IN=119.5  OUT=61.3V 5.99A  BATT=40.6V FLOAT  TEMP=22F
2026-01-10 12:00:01  STATUS   MODE=LINE      IN=119.7  OUT=61.2V 6.01A  BATT=40.8V FLOAT  TEMP=38F
2026-01-10 18:00:07  STATUS   MODE=LINE      IN=118.0  OUT=61.3V 6.03A  BATT=40.7V FLOAT  TEMP=43F
2026-01-10 22:05:37  ALARM    UTILITY FAIL
2026-01-10 22:05:39  XFER     MODE=INVERTER  OUT=56.5V  BATT=36.4V
2026-01-10 22:06:37  STATUS   MODE=INVERTER  IN=  0.0  OUT=56.4V 6.81A  BATT=36.0V DISCH
2026-01-10 22:07:37  STATUS   MODE=INVERTER  IN=  0.0  OUT=56.2V 6.76A  BATT=35.6V DISCH
2026-01-10 22:08:37  STATUS   MODE=INVERTER  IN=  0.0  OUT=56.1V 6.98A  BATT=35.3V DISCH
2026-01-10 22:09:37  STATUS   MODE=INVERTER  IN=  0.0  OUT=56.0V 5.12A  BATT=34.9V DISCH
2026-01-10 22:09:43  UTILITY RESTORED  IN=120.1
2026-01-10 22:09:57  XFER     MODE=LINE      OUT=61.2V
2026-01-11 00:00:02  STATUS   MODE=LINE      IN=121.4  OUT=61.1V 6.07A  BATT=40.6V FLOAT  TEMP=37F
2026-01-11 06:00:08  STATUS   MODE=LINE      IN=120.4  OUT=61.3V 6.08A  BATT=40.6V FLOAT  TEMP=33F
2026-01-11 12:00:02  STATUS   MODE=LINE      IN=121.9  OUT=61.2V 6.02A  BATT=40.7V FLOAT  TEMP=48F
2026-01-11 18:00:02  STATUS   MODE=LINE      IN=118.6  OUT=61.2V 6.05A  BATT=40.5V FLOAT  TEMP=52F
2026-01-12 00:00:06  STATUS   MODE=LINE      IN=123.3  OUT=61.4V 5.97A  BATT=40.8V FLOAT  TEMP=43F
2026-01-12 06:00:01  STATUS   MODE=LINE      IN=119.9  OUT=61.2V 6.02A  BATT=40.5V FLOAT  TEMP=37F
2026-01-12 12:00:08  STATUS   MODE=LINE      IN=119.0  OUT=61.2V 6.06A  BATT=40.5V FLOAT  TEMP=52F
2026-01-12 18:00:07  STATUS   MODE=LINE      IN=121.9  OUT=61.2V 6.03A  BATT=40.6V FLOAT  TEMP=56F
2026-01-13 00:00:04  STATUS   MODE=LINE      IN=118.5  OUT=61.1V 6.10A  BATT=40.7V FLOAT  TEMP=43F
2026-01-13 06:00:02  STATUS   MODE=LINE      IN=119.5  OUT=61.2V 6.01A  BATT=40.7V FLOAT  TEMP=34F
2026-01-13 12:00:07  STATUS   MODE=LINE      IN=120.0  OUT=61.3V 6.02A  BATT=40.5V FLOAT  TEMP=49F
```

## ccap\_cm\_offline\_log.csv

[Open the file](inputs/ccap_cm_offline_log.csv) · CSV table, 79 KB

| offline\_at | online\_at | cm\_mac | ccap\_port | reason |
|---|---|---|---|---|
| 2025-12-08 00:04:55 | 2025-12-08 00:10:17 | a0:b4:39:c8:0f:e4 | DS0/US0 | Power-on reset |
| 2025-12-08 01:47:49 | 2025-12-08 02:09:35 | a0:b4:39:80:a5:28 | DS0/US0 | Power-on reset |
| 2025-12-08 03:40:29 | 2025-12-08 03:50:19 | a0:b4:39:79:1d:70 | DS0/US0 | Admin reset |
| 2025-12-08 04:12:39 | 2025-12-08 04:24:27 | a0:b4:39:9f:77:8d | DS0/US0 | Admin reset |
| 2025-12-08 05:11:40 | 2025-12-08 05:33:39 | 00:15:d1:fc:02:64 | DS0/US0 | Power-on reset |
| 2025-12-08 06:18:55 | 2025-12-08 06:31:50 | 3c:7a:8a:a2:a1:fd | DS0/US0 | Power-on reset |
| 2025-12-08 08:10:32 | 2025-12-08 08:14:10 | a0:b4:39:e5:cb:36 | DS0/US0 | Power-on reset |
| 2025-12-08 17:27:59 | 2025-12-08 17:30:44 | 3c:7a:8a:f1:61:99 | DS0/US0 | T3 retries exhausted |
| 2025-12-08 17:51:43 | 2025-12-08 17:56:10 | 3c:7a:8a:79:57:8e | DS0/US0 | T3 retries exhausted |
| 2025-12-08 18:00:48 | 2025-12-08 18:08:57 | a0:b4:39:dd:1d:52 | DS0/US0 | T3 retries exhausted |
| 2025-12-08 19:12:55 | 2025-12-08 19:16:36 | 00:15:d1:55:cf:cd | DS0/US0 | T3 retries exhausted |
| 2025-12-08 23:53:28 | 2025-12-08 23:56:23 | a0:b4:39:e5:cb:36 | DS0/US0 | Power-on reset |
| 2025-12-09 04:34:58 | 2025-12-09 04:42:16 | 00:15:d1:58:30:3e | DS0/US0 | Power-on reset |
| 2025-12-09 06:15:15 | 2025-12-09 06:28:19 | 00:15:d1:fe:87:ef | DS0/US0 | Power-on reset |
| 2025-12-09 13:46:49 | 2025-12-09 13:58:24 | a0:b4:39:d6:25:75 | DS0/US0 | Power-on reset |
| 2025-12-09 20:06:34 | 2025-12-09 20:15:20 | a0:b4:39:d8:33:85 | DS0/US0 | T3 retries exhausted |
| 2025-12-09 20:22:09 | 2025-12-09 20:24:34 | a0:b4:39:e5:cb:36 | DS0/US0 | Power-on reset |
| 2025-12-09 20:52:52 | 2025-12-09 21:00:41 | 3c:7a:8a:6b:8e:81 | DS0/US0 | T3 retries exhausted |
| 2025-12-09 21:01:58 | 2025-12-09 21:06:37 | 00:15:d1:69:ee:62 | DS0/US0 | T3 retries exhausted |
| 2025-12-10 12:56:53 | 2025-12-10 13:08:17 | 3c:7a:8a:c0:93:7e | DS0/US0 | Power-on reset |
| 2025-12-10 14:33:54 | 2025-12-10 14:42:05 | 3c:7a:8a:d6:f0:d2 | DS0/US0 | Power-on reset |
| 2025-12-10 17:59:41 | 2025-12-10 18:02:41 | 00:15:d1:fe:87:ef | DS0/US0 | T3 retries exhausted |
| 2025-12-10 18:10:22 | 2025-12-10 18:18:45 | 00:15:d1:b9:80:f7 | DS0/US0 | T3 retries exhausted |
| 2025-12-10 19:12:05 | 2025-12-10 19:16:21 | a0:b4:39:b7:43:20 | DS0/US0 | T3 retries exhausted |
| 2025-12-10 19:16:56 | 2025-12-10 19:23:08 | 3c:7a:8a:aa:65:1e | DS0/US0 | T3 retries exhausted |
| 2025-12-10 19:26:48 | 2025-12-10 19:31:43 | 00:15:d1:9a:1b:ee | DS0/US0 | T3 retries exhausted |
| 2025-12-10 19:37:00 | 2025-12-10 19:41:14 | 3c:7a:8a:3a:29:27 | DS0/US0 | T3 retries exhausted |
| 2025-12-10 20:36:10 | 2025-12-10 20:39:16 | 00:15:d1:5a:95:27 | DS0/US0 | T3 retries exhausted |
| 2025-12-10 21:02:06 | 2025-12-10 21:04:20 | 3c:7a:8a:e9:15:a5 | DS0/US0 | T3 retries exhausted |
| 2025-12-11 02:03:12 | 2025-12-11 02:07:06 | 3c:7a:8a:1c:e7:a6 | DS0/US0 | Power-on reset |
| 2025-12-11 03:11:39 | 2025-12-11 03:14:09 | a0:b4:39:e5:cb:36 | DS0/US0 | Power-on reset |
| 2025-12-11 07:55:20 | 2025-12-11 08:19:09 | 00:15:d1:b2:87:ec | DS0/US0 | Power-on reset |
| 2025-12-11 08:00:57 | 2025-12-11 08:23:50 | 3c:7a:8a:93:e4:9c | DS0/US0 | Power-on reset |
| 2025-12-11 17:31:09 | 2025-12-11 17:39:34 | a0:b4:39:79:1d:70 | DS0/US0 | T3 retries exhausted |
| 2025-12-11 17:40:51 | 2025-12-11 17:48:00 | 00:15:d1:5c:f7:a4 | DS0/US0 | T3 retries exhausted |
| 2025-12-11 18:25:20 | 2025-12-11 18:28:04 | 3c:7a:8a:23:87:2b | DS0/US0 | T3 retries exhausted |
| 2025-12-11 18:32:03 | 2025-12-11 18:39:03 | a0:b4:39:80:a5:28 | DS0/US0 | T3 retries exhausted |
| 2025-12-11 18:53:54 | 2025-12-11 18:58:19 | a0:b4:39:c6:5c:eb | DS0/US0 | T3 retries exhausted |
| 2025-12-11 19:40:42 | 2025-12-11 19:47:00 | a0:b4:39:4b:9a:83 | DS0/US0 | T3 retries exhausted |
| 2025-12-11 20:31:01 | 2025-12-11 20:39:34 | 3c:7a:8a:94:e2:c4 | DS0/US0 | T3 retries exhausted |
| 2025-12-11 21:07:36 | 2025-12-11 21:14:48 | 3c:7a:8a:d4:33:1c | DS0/US0 | T3 retries exhausted |
| 2025-12-11 21:38:13 | 2025-12-11 21:46:40 | 00:15:d1:75:38:f6 | DS0/US0 | T3 retries exhausted |
| 2025-12-12 04:17:36 | 2025-12-12 04:21:13 | a0:b4:39:e5:cb:36 | DS0/US0 | Power-on reset |
| 2025-12-12 04:43:43 | 2025-12-12 04:59:57 | 00:15:d1:b2:de:77 | DS0/US0 | Power-on reset |
| 2025-12-12 14:37:04 | 2025-12-12 14:39:29 | a0:b4:39:e5:cb:36 | DS0/US0 | Power-on reset |
| 2025-12-12 17:30:14 | 2025-12-12 17:32:46 | a0:b4:39:9f:77:8d | DS0/US0 | T3 retries exhausted |
| 2025-12-12 17:53:01 | 2025-12-12 17:55:28 | a0:b4:39:e8:08:23 | DS0/US0 | T3 retries exhausted |
| 2025-12-12 18:22:45 | 2025-12-12 18:26:18 | a0:b4:39:8e:d4:bc | DS0/US0 | T3 retries exhausted |
| 2025-12-12 18:31:38 | 2025-12-12 18:40:58 | a0:b4:39:36:d7:cc | DS0/US0 | T3 retries exhausted |
| 2025-12-12 18:49:48 | 2025-12-12 18:54:02 | 3c:7a:8a:3f:0b:ff | DS0/US0 | T3 retries exhausted |
| 2025-12-12 18:55:37 | 2025-12-12 19:03:50 | a0:b4:39:f5:e6:e7 | DS0/US0 | T3 retries exhausted |
| 2025-12-12 19:02:56 | 2025-12-12 19:10:04 | 00:15:d1:58:30:3e | DS0/US0 | T3 retries exhausted |
| 2025-12-12 20:13:37 | 2025-12-12 20:18:19 | 00:15:d1:1a:1c:81 | DS0/US0 | T3 retries exhausted |
| 2025-12-12 21:13:56 | 2025-12-12 21:14:58 | a0:b4:39:59:68:51 | DS0/US0 | T3 retries exhausted |
| 2025-12-12 21:15:17 | 2025-12-12 21:19:07 | 3c:7a:8a:33:1b:3e | DS0/US0 | T3 retries exhausted |
| 2025-12-12 21:25:19 | 2025-12-12 21:32:15 | 00:15:d1:a4:10:a6 | DS0/US0 | T3 retries exhausted |
| 2025-12-12 21:40:40 | 2025-12-12 21:44:57 | 3c:7a:8a:bf:08:2f | DS0/US0 | T3 retries exhausted |
| 2025-12-12 21:41:49 | 2025-12-12 21:45:23 | 3c:7a:8a:b4:08:6b | DS0/US0 | T3 retries exhausted |
| 2025-12-12 23:12:41 | 2025-12-12 23:23:42 | 00:15:d1:27:d0:ce | DS0/US0 | Admin reset |

… (915 more rows in the original file)

## ccap\_modem\_poll\_20251215-20260113.csv

[Open the file](inputs/ccap_modem_poll_20251215-20260113.csv) · CSV table, 1.6 MB

| poll\_time | cm\_mac | state | ds\_dbmv\_261 | ds\_dbmv\_405 | ds\_dbmv\_597 | ds\_dbmv\_741 | ds\_dbmv\_849 | mer\_db\_261 | mer\_db\_405 | mer\_db\_597 | mer\_db\_741 | mer\_db\_849 | us\_tx\_17.8 | us\_tx\_24.2 | us\_tx\_30.6 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2025-12-15 06:00 | a0:b4:39:ed:b6:bf | online | 5.7 | 6.4 | 8.2 | 9.2 | 9.9 | 38.7 | 38.4 | 38.3 | 38.7 | 39.3 | 43.50 | 43.75 | 43.75 |
| 2025-12-15 06:00 | 3c:7a:8a:b4:dd:17 | online | 9.9 | 10.7 | 12.4 | 13.4 | 14.6 | 39.3 | 39.8 | 39.4 | 38.8 | 39.2 | 39.75 | 39.75 | 40.00 |
| 2025-12-15 06:00 | 3c:7a:8a:f9:9b:5e | online | 5.1 | 5.1 | 6.0 | 7.1 | 7.8 | 38.4 | 39.1 | 38.8 | 39.1 | 39.0 | 43.50 | 43.75 | 44.00 |
| 2025-12-15 06:00 | 00:15:d1:c6:e1:93 | online | 4.3 | 4.3 | 5.5 | 5.7 | 6.5 | 38.3 | 38.1 | 39.0 | 38.8 | 39.1 | 44.25 | 44.00 | 44.50 |
| 2025-12-15 06:00 | 3c:7a:8a:d3:19:58 | online | 8.5 | 8.9 | 9.8 | 11.2 | 11.7 | 38.8 | 39.3 | 39.1 | 27.9 | 39.5 | 40.25 | 40.50 | 40.25 |
| 2025-12-15 06:00 | a0:b4:39:ca:68:12 | online | 7.0 | 7.3 | 8.9 | 9.6 | 10.5 | 39.1 | 39.2 | 39.2 | 39.2 | 39.3 | 43.50 | 43.50 | 43.75 |
| 2025-12-15 06:00 | 3c:7a:8a:53:ff:7e | online | 4.9 | 6.2 | 7.3 | 8.3 | 9.2 | 38.3 | 39.1 | 39.0 | 38.9 | 38.9 | 43.50 | 43.75 | 44.25 |
| 2025-12-15 06:00 | 3c:7a:8a:1c:e7:a6 | online | 6.7 | 6.7 | 6.9 | 7.3 | 7.3 | 38.7 | 39.1 | 39.0 | 39.5 | 38.8 | 41.75 | 42.25 | 42.25 |
| 2025-12-15 06:00 | 00:15:d1:b2:87:ec | online | 8.9 | 9.1 | 9.5 | 9.9 | 10.7 | 38.9 | 38.9 | 39.1 | 39.2 | 39.5 | 38.50 | 38.75 | 39.50 |
| 2025-12-15 06:00 | 3c:7a:8a:d4:33:1c | online | 5.9 | 6.5 | 6.8 | 7.4 | 8.3 | 38.1 | 38.5 | 39.1 | 38.7 | 38.5 | 40.75 | 41.00 | 41.50 |
| 2025-12-15 06:00 | a0:b4:39:77:75:b8 | online | 8.5 | 8.4 | 8.7 | 9.2 | 9.5 | 39.4 | 39.0 | 39.0 | 39.0 | 38.8 | 37.75 | 38.50 | 38.75 |
| 2025-12-15 06:00 | a0:b4:39:88:68:d9 | online | 6.1 | 6.3 | 6.8 | 8.0 | 8.0 | 38.9 | 38.8 | 38.2 | 38.8 | 38.9 | 42.00 | 42.00 | 42.25 |
| 2025-12-15 06:00 | a0:b4:39:8e:d4:bc | online | 6.9 | 6.8 | 7.5 | 8.0 | 8.3 | 38.9 | 38.9 | 38.6 | 39.5 | 39.3 | 40.75 | 41.25 | 41.50 |
| 2025-12-15 06:00 | 3c:7a:8a:75:3d:01 | online | 6.5 | 6.1 | 6.5 | 7.5 | 7.5 | 38.8 | 38.6 | 38.7 | 38.8 | 39.3 | 42.00 | 41.75 | 42.50 |
| 2025-12-15 06:00 | a0:b4:39:6d:d8:84 | online | 9.4 | 9.8 | 9.4 | 9.9 | 10.4 | 39.1 | 38.9 | 39.1 | 38.6 | 39.1 | 38.25 | 38.50 | 38.50 |
| 2025-12-15 06:00 | 00:15:d1:ba:05:49 | online | 11.0 | 11.1 | 11.1 | 11.6 | 12.1 | 39.1 | 38.9 | 38.8 | 38.7 | 39.4 | 36.25 | 36.50 | 36.75 |
| 2025-12-15 06:00 | 3c:7a:8a:93:e4:9c | online | 10.5 | 9.9 | 10.3 | 10.0 | 10.5 | 38.8 | 39.1 | 39.1 | 39.1 | 39.3 | 36.25 | 36.50 | 36.75 |
| 2025-12-15 06:00 | a0:b4:39:00:b7:5d | online | 9.2 | 9.1 | 9.4 | 9.7 | 9.9 | 38.8 | 39.0 | 39.0 | 39.2 | 38.3 | 39.50 | 39.25 | 39.75 |
| 2025-12-15 06:00 | 00:15:d1:fb:c5:8d | online | 10.8 | 10.2 | 10.2 | 10.0 | 10.6 | 38.9 | 38.9 | 38.8 | 39.2 | 38.8 | 36.00 | 36.50 | 37.00 |
| 2025-12-15 06:00 | a0:b4:39:0b:93:2c | online | 3.6 | 2.9 | 2.2 | 2.0 | 1.8 | 38.7 | 38.8 | 38.2 | 38.7 | 38.5 | 40.50 | 41.25 | 41.50 |
| 2025-12-15 06:00 | a0:b4:39:29:0a:11 | online | 3.4 | 2.2 | 1.6 | 1.1 | 0.9 | 38.4 | 38.3 | 38.2 | 38.3 | 37.9 | 41.25 | 42.25 | 42.75 |
| 2025-12-15 06:00 | a0:b4:39:9f:77:8d | online | 8.8 | 8.7 | 8.1 | 7.8 | 8.0 | 38.8 | 39.3 | 38.6 | 38.9 | 38.1 | 37.00 | 37.25 | 37.50 |
| 2025-12-15 06:00 | a0:b4:39:04:09:11 | online | 9.5 | 8.2 | 8.1 | 7.4 | 7.5 | 39.2 | 38.7 | 38.7 | 38.7 | 38.8 | 37.50 | 38.00 | 38.25 |
| 2025-12-15 06:00 | a0:b4:39:00:e1:96 | online | 10.6 | 9.2 | 8.6 | 8.2 | 8.2 | 39.2 | 39.5 | 39.2 | 38.8 | 38.5 | 34.25 | 35.00 | 35.50 |
| 2025-12-15 06:00 | 00:15:d1:74:83:c8 | online | 4.1 | 3.0 | 2.5 | 2.0 | 1.7 | 38.6 | 37.8 | 38.0 | 38.4 | 38.1 | 41.00 | 41.50 | 41.50 |
| 2025-12-15 06:00 | 00:15:d1:5c:f7:a4 | online | 11.9 | 10.5 | 9.9 | 8.9 | 8.6 | 38.7 | 38.7 | 39.5 | 39.0 | 39.0 | 32.25 | 33.00 | 33.25 |
| 2025-12-15 06:00 | 00:15:d1:39:53:52 | online | 9.1 | 8.0 | 6.7 | 6.1 | 6.1 | 39.0 | 39.1 | 38.9 | 38.9 | 38.4 | 36.00 | 36.50 | 37.00 |
| 2025-12-15 06:00 | 00:15:d1:b6:27:6a | online | 8.4 | 7.1 | 6.1 | 5.6 | 5.7 | 39.1 | 38.9 | 39.2 | 38.5 | 39.1 | 36.25 | 37.00 | 37.25 |
| 2025-12-15 06:00 | a0:b4:39:9a:b7:f8 | online | 7.9 | 6.4 | 5.3 | 4.7 | 4.1 | 39.1 | 38.9 | 38.5 | 38.4 | 38.5 | 36.50 | 36.50 | 37.00 |
| 2025-12-15 06:00 | 3c:7a:8a:46:b2:9f | online | 8.1 | 6.7 | 5.9 | 5.2 | 5.0 | 39.0 | 38.9 | 39.0 | 38.5 | 38.4 | 36.00 | 36.75 | 36.75 |
| 2025-12-15 06:00 | 00:15:d1:1a:98:32 | online | 6.6 | 7.2 | 8.3 | 8.9 | 9.7 | 39.1 | 38.5 | 39.0 | 38.9 | 38.8 | 43.00 | 43.25 | 43.00 |
| 2025-12-15 06:00 | 3c:7a:8a:e3:dd:6b | online | 6.8 | 7.4 | 7.9 | 8.6 | 10.0 | 38.6 | 38.8 | 39.0 | 38.6 | 39.1 | 43.00 | 43.00 | 43.25 |
| 2025-12-15 06:00 | 00:15:d1:e2:a0:fc | online | 9.5 | 10.3 | 11.2 | 12.1 | 12.4 | 38.9 | 39.0 | 39.3 | 39.1 | 39.3 | 40.25 | 40.25 | 40.50 |
| 2025-12-15 06:00 | 3c:7a:8a:5e:3c:d5 | online | 5.8 | 6.6 | 7.2 | 7.9 | 8.8 | 39.1 | 39.3 | 38.9 | 38.4 | 39.2 | 41.75 | 42.50 | 43.00 |
| 2025-12-15 06:00 | 00:15:d1:76:01:b8 | online | 7.2 | 7.8 | 9.2 | 9.7 | 10.6 | 38.9 | 39.0 | 38.7 | 38.9 | 39.2 | 42.25 | 42.25 | 42.25 |
| 2025-12-15 06:00 | 3c:7a:8a:17:cd:e2 | online | 4.8 | 5.2 | 6.4 | 6.9 | 7.2 | 38.8 | 38.8 | 39.1 | 39.0 | 38.5 | 42.50 | 42.25 | 42.50 |
| 2025-12-15 06:00 | 00:15:d1:27:1c:a5 | online | 7.4 | 6.4 | 6.6 | 7.0 | 7.7 | 38.8 | 38.5 | 38.9 | 38.4 | 38.8 | 39.75 | 40.25 | 40.75 |
| 2025-12-15 06:00 | 3c:7a:8a:79:57:8e | online | 7.2 | 7.5 | 8.5 | 9.0 | 9.6 | 39.0 | 38.8 | 38.8 | 38.9 | 39.5 | 41.00 | 41.00 | 41.00 |
| 2025-12-15 06:00 | 3c:7a:8a:0c:37:3c | online | 6.8 | 7.1 | 7.1 | 7.7 | 7.7 | 38.4 | 38.6 | 38.9 | 39.0 | 38.7 | 41.50 | 41.75 | 42.00 |
| 2025-12-15 06:00 | a0:b4:39:36:d7:cc | online | 8.0 | 8.3 | 9.2 | 10.0 | 10.0 | 38.9 | 38.9 | 38.6 | 39.1 | 39.1 | 39.50 | 39.75 | 40.25 |
| 2025-12-15 06:00 | a0:b4:39:d8:33:85 | online | 11.4 | 11.4 | 12.0 | 12.4 | 12.9 | 39.0 | 39.0 | 39.0 | 39.4 | 38.7 | 37.00 | 37.25 | 37.50 |
| 2025-12-15 06:00 | 3c:7a:8a:50:9e:15 | online | 9.8 | 10.2 | 11.1 | 11.8 | 12.5 | 39.3 | 39.3 | 38.9 | 39.5 | 39.2 | 40.00 | 40.50 | 40.25 |
| 2025-12-15 06:00 | 00:15:d1:5a:95:27 | online | 9.5 | 9.5 | 10.1 | 10.9 | 11.2 | 38.9 | 38.9 | 39.3 | 39.2 | 39.1 | 37.25 | 37.25 | 37.75 |
| 2025-12-15 06:00 | 00:15:d1:e6:de:44 | online | 8.1 | 7.4 | 8.0 | 7.9 | 7.9 | 39.4 | 38.5 | 39.4 | 26.3 | 38.8 | 38.50 | 38.50 | 39.25 |
| 2025-12-15 06:00 | 00:15:d1:e9:76:3f | online | 8.8 | 8.7 | 8.8 | 8.7 | 9.0 | 38.8 | 39.0 | 39.0 | 38.8 | 38.7 | 38.00 | 38.25 | 38.75 |
| 2025-12-15 06:00 | 3c:7a:8a:39:39:e1 | online | 8.8 | 8.6 | 8.9 | 8.7 | 8.9 | 39.2 | 38.8 | 38.9 | 39.0 | 39.2 | 38.25 | 39.00 | 39.25 |
| 2025-12-15 06:00 | a0:b4:39:dd:1d:52 | online | 8.5 | 7.6 | 7.4 | 7.7 | 7.6 | 39.2 | 39.0 | 38.9 | 38.6 | 38.2 | 38.75 | 39.25 | 39.25 |
| 2025-12-15 06:00 | 3c:7a:8a:23:87:2b | online | 10.1 | 9.6 | 10.2 | 9.6 | 10.2 | 39.1 | 39.0 | 39.1 | 39.2 | 39.2 | 35.75 | 36.25 | 36.25 |
| 2025-12-15 06:00 | 3c:7a:8a:c0:93:7e | online | 11.6 | 11.0 | 10.8 | 10.9 | 10.6 | 38.7 | 38.6 | 39.2 | 39.0 | 39.4 | 34.00 | 34.50 | 35.00 |
| 2025-12-15 06:00 | a0:b4:39:5a:34:39 | online | 6.0 | 4.6 | 4.2 | 3.7 | 3.5 | 38.8 | 38.5 | 38.7 | 37.6 | 38.3 | 40.25 | 40.75 | 41.25 |
| 2025-12-15 06:00 | a0:b4:39:6d:92:ce | online | 6.7 | 6.1 | 6.3 | 5.6 | 6.3 | 39.1 | 39.0 | 38.4 | 38.6 | 39.3 | 39.50 | 39.75 | 40.25 |
| 2025-12-15 06:00 | a0:b4:39:79:1d:70 | online | 8.4 | 7.1 | 6.0 | 6.0 | 6.0 | 39.0 | 38.8 | 38.5 | 38.7 | 38.4 | 37.50 | 38.00 | 38.25 |
| 2025-12-15 06:00 | a0:b4:39:ef:e1:9d | online | 12.3 | 11.4 | 10.8 | 9.9 | 10.0 | 39.0 | 38.7 | 39.1 | 39.0 | 38.7 | 33.75 | 34.00 | 34.75 |
| 2025-12-15 06:00 | 00:15:d1:a4:10:a6 | online | 12.0 | 10.5 | 9.5 | 8.6 | 8.5 | 39.1 | 38.9 | 38.8 | 39.4 | 38.8 | 31.50 | 31.75 | 32.25 |
| 2025-12-15 06:00 | 00:15:d1:d4:e4:da | online | 6.4 | 4.8 | 3.7 | 2.7 | 2.7 | 38.5 | 38.7 | 38.8 | 38.0 | 38.1 | 38.25 | 38.50 | 39.25 |
| 2025-12-15 06:00 | a0:b4:39:a9:d8:fa | online | 9.8 | 8.6 | 6.9 | 6.1 | 6.0 | 38.7 | 39.0 | 38.8 | 39.2 | 39.1 | 35.50 | 35.75 | 36.25 |
| 2025-12-15 06:00 | a0:b4:39:ca:f9:68 | online | 12.8 | 12.0 | 10.7 | 10.5 | 10.9 | 39.5 | 38.8 | 39.0 | 39.2 | 39.0 | 32.00 | 32.25 | 32.50 |
| 2025-12-15 06:00 | 3c:7a:8a:d9:fe:8d | online | 14.9 | 13.8 | 12.8 | 12.5 | 12.2 | 38.8 | 39.1 | 39.3 | 38.9 | 39.0 | 32.25 | 32.50 | 32.50 |
| 2025-12-15 06:00 | 00:15:d1:59:84:a4 | online | 6.9 | 5.2 | 4.0 | 3.1 | 3.0 | 38.9 | 39.0 | 38.6 | 38.4 | 38.7 | 38.75 | 39.25 | 39.50 |

… (10,861 more rows and more columns in the original file)

## headend\_hourly\_snr\_and\_temp.csv

[Open the file](inputs/headend_hourly_snr_and_temp.csv) · CSV table, 42 KB

| hour\_beginning | us\_port | avg\_snr\_db\_17.8 | avg\_snr\_db\_24.2 | avg\_snr\_db\_30.6 | avg\_snr\_db\_37.0 | outside\_temp\_f | cms\_online |
|---|---|---|---|---|---|---|---|
| 2025-12-08 00:00 | US0 | 36.5 | 36.8 | 36.5 | 36.1 | 34 | 182 |
| 2025-12-08 01:00 | US0 | 36.3 | 36.2 | 36.7 | 36.8 | 33 | 182 |
| 2025-12-08 02:00 | US0 | 36.4 | 36.4 | 36.6 | 36.6 | 31 | 182 |
| 2025-12-08 03:00 | US0 | 36.0 | 36.5 | 36.3 | 36.7 | 30 | 182 |
| 2025-12-08 04:00 | US0 | 36.6 | 36.3 | 36.5 | 36.6 | 30 | 182 |
| 2025-12-08 05:00 | US0 | 36.1 | 36.5 | 36.6 | 36.2 | 29 | 181 |
| 2025-12-08 06:00 | US0 | 36.3 | 36.2 | 36.5 | 36.6 | 29 | 181 |
| 2025-12-08 07:00 | US0 | 36.2 | 36.8 | 36.5 | 36.7 | 30 | 182 |
| 2025-12-08 08:00 | US0 | 36.6 | 36.6 | 36.6 | 36.5 | 31 | 182 |
| 2025-12-08 09:00 | US0 | 36.3 | 36.6 | 36.4 | 36.5 | 34 | 182 |
| 2025-12-08 10:00 | US0 | 36.6 | 36.5 | 36.5 | 36.6 | 37 | 182 |
| 2025-12-08 11:00 | US0 | 36.4 | 36.2 | 36.8 | 36.3 | 40 | 182 |
| 2025-12-08 12:00 | US0 | 36.1 | 36.6 | 36.3 | 36.3 | 43 | 182 |
| 2025-12-08 13:00 | US0 | 36.4 | 36.3 | 36.7 | 36.6 | 46 | 182 |
| 2025-12-08 14:00 | US0 | 36.3 | 36.2 | 36.6 | 36.4 | 47 | 182 |
| 2025-12-08 15:00 | US0 | 36.4 | 36.5 | 36.1 | 36.4 | 47 | 182 |
| 2025-12-08 16:00 | US0 | 36.5 | 36.6 | 36.4 | 36.7 | 47 | 182 |
| 2025-12-08 17:00 | US0 | 21.5 | 24.2 | 23.7 | 28.5 | 46 | 181 |
| 2025-12-08 18:00 | US0 | 20.2 | 22.2 | 25.1 | 28.6 | 45 | 182 |
| 2025-12-08 19:00 | US0 | 21.2 | 23.3 | 23.1 | 27.9 | 44 | 182 |
| 2025-12-08 20:00 | US0 | 21.1 | 24.3 | 23.9 | 27.9 | 43 | 182 |
| 2025-12-08 21:00 | US0 | 21.9 | 23.1 | 24.6 | 27.7 | 42 | 182 |
| 2025-12-08 22:00 | US0 | 36.3 | 36.6 | 36.6 | 36.6 | 40 | 182 |
| 2025-12-08 23:00 | US0 | 36.2 | 36.7 | 36.5 | 36.3 | 39 | 182 |
| 2025-12-09 00:00 | US0 | 36.0 | 36.1 | 36.3 | 36.7 | 38 | 182 |
| 2025-12-09 01:00 | US0 | 36.6 | 36.5 | 36.8 | 36.8 | 36 | 182 |
| 2025-12-09 02:00 | US0 | 36.3 | 36.3 | 36.6 | 36.3 | 35 | 182 |
| 2025-12-09 03:00 | US0 | 36.2 | 36.4 | 36.6 | 36.7 | 34 | 182 |
| 2025-12-09 04:00 | US0 | 36.3 | 36.4 | 36.5 | 36.3 | 34 | 182 |
| 2025-12-09 05:00 | US0 | 36.3 | 36.3 | 36.6 | 36.4 | 33 | 182 |
| 2025-12-09 06:00 | US0 | 36.2 | 36.4 | 36.3 | 36.8 | 33 | 182 |
| 2025-12-09 07:00 | US0 | 36.6 | 36.5 | 36.3 | 36.6 | 34 | 182 |
| 2025-12-09 08:00 | US0 | 36.5 | 36.5 | 36.4 | 36.7 | 35 | 182 |
| 2025-12-09 09:00 | US0 | 36.2 | 36.5 | 36.8 | 36.8 | 38 | 182 |
| 2025-12-09 10:00 | US0 | 36.3 | 36.5 | 36.3 | 36.5 | 42 | 182 |
| 2025-12-09 11:00 | US0 | 36.3 | 36.7 | 36.6 | 36.5 | 45 | 182 |
| 2025-12-09 12:00 | US0 | 36.5 | 36.5 | 36.6 | 36.3 | 48 | 182 |
| 2025-12-09 13:00 | US0 | 36.3 | 36.4 | 36.4 | 36.5 | 51 | 182 |
| 2025-12-09 14:00 | US0 | 36.2 | 36.6 | 36.3 | 36.3 | 52 | 182 |
| 2025-12-09 15:00 | US0 | 36.3 | 36.8 | 36.8 | 36.9 | 52 | 182 |
| 2025-12-09 16:00 | US0 | 36.2 | 36.5 | 36.5 | 36.3 | 52 | 182 |
| 2025-12-09 17:00 | US0 | 21.4 | 24.6 | 24.4 | 27.2 | 51 | 182 |
| 2025-12-09 18:00 | US0 | 20.7 | 23.9 | 25.0 | 26.8 | 50 | 182 |
| 2025-12-09 19:00 | US0 | 21.0 | 24.1 | 24.2 | 28.1 | 49 | 182 |
| 2025-12-09 20:00 | US0 | 22.5 | 23.0 | 24.4 | 27.8 | 48 | 182 |
| 2025-12-09 21:00 | US0 | 21.8 | 23.4 | 24.4 | 27.9 | 47 | 182 |
| 2025-12-09 22:00 | US0 | 36.1 | 36.5 | 36.7 | 36.5 | 45 | 182 |
| 2025-12-09 23:00 | US0 | 36.4 | 36.3 | 36.4 | 36.5 | 44 | 182 |
| 2025-12-10 00:00 | US0 | 36.8 | 36.4 | 36.7 | 36.4 | 43 | 182 |
| 2025-12-10 01:00 | US0 | 36.0 | 36.6 | 36.4 | 36.6 | 41 | 182 |
| 2025-12-10 02:00 | US0 | 36.4 | 36.2 | 36.4 | 36.3 | 40 | 182 |
| 2025-12-10 03:00 | US0 | 36.2 | 36.5 | 36.4 | 36.8 | 39 | 182 |
| 2025-12-10 04:00 | US0 | 36.4 | 36.4 | 36.6 | 36.4 | 39 | 182 |
| 2025-12-10 05:00 | US0 | 36.1 | 36.4 | 36.8 | 36.6 | 38 | 182 |
| 2025-12-10 06:00 | US0 | 36.1 | 36.6 | 36.5 | 36.5 | 38 | 182 |
| 2025-12-10 07:00 | US0 | 36.8 | 36.4 | 36.5 | 36.3 | 39 | 182 |
| 2025-12-10 08:00 | US0 | 36.0 | 36.2 | 36.5 | 36.5 | 40 | 182 |
| 2025-12-10 09:00 | US0 | 36.1 | 36.6 | 36.4 | 36.7 | 43 | 182 |
| 2025-12-10 10:00 | US0 | 36.4 | 36.8 | 36.7 | 36.5 | 46 | 182 |

… (820 more rows in the original file)

## preeq\_us3\_30p6MHz\_two\_snapshots.csv

[Open the file](inputs/preeq_us3_30p6MHz_two_snapshots.csv) · CSV table, 65 KB

| snapshot | cm\_mac | ch\_center\_mhz | ch\_width\_mhz | msym\_per\_s | main\_tap | t1\_re | t1\_im | t2\_re | t2\_im | t3\_re | t3\_im | t4\_re | t4\_im | t5\_re | t5\_im |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-01-08 06:10 | a0:b4:39:ed:b6:bf | 30.6 | 6.4 | 5.12 | 8 | 2 | 6 | -1 | 9 | -6 | -9 | 3 | -9 | -10 | -4 |
| 2026-01-08 06:10 | 3c:7a:8a:b4:dd:17 | 30.6 | 6.4 | 5.12 | 8 | -6 | 3 | 10 | -3 | -8 | 6 | -6 | 8 | 7 | 5 |
| 2026-01-08 06:10 | 3c:7a:8a:f9:9b:5e | 30.6 | 6.4 | 5.12 | 8 | -4 | 6 | -4 | -10 | 8 | 8 | -9 | 0 | -4 | -11 |
| 2026-01-08 06:10 | 00:15:d1:c6:e1:93 | 30.6 | 6.4 | 5.12 | 8 | 8 | 2 | 4 | 7 | 1 | 10 | -10 | -6 | 11 | -7 |
| 2026-01-08 06:10 | 3c:7a:8a:d3:19:58 | 30.6 | 6.4 | 5.12 | 8 | -7 | 2 | -13 | -3 | -13 | 0 | 8 | -9 | -4 | -8 |
| 2026-01-08 06:10 | a0:b4:39:ca:68:12 | 30.6 | 6.4 | 5.12 | 8 | 5 | 1 | -7 | 4 | -13 | 1 | 13 | -4 | 1 | -11 |
| 2026-01-08 06:10 | 3c:7a:8a:53:ff:7e | 30.6 | 6.4 | 5.12 | 8 | 6 | -3 | 9 | 8 | 5 | -9 | -1 | -11 | 12 | 4 |
| 2026-01-08 06:10 | 3c:7a:8a:1c:e7:a6 | 30.6 | 6.4 | 5.12 | 8 | -7 | 0 | -6 | 9 | -9 | -10 | 7 | -4 | -7 | -9 |
| 2026-01-08 06:10 | 00:15:d1:b2:87:ec | 30.6 | 6.4 | 5.12 | 8 | -2 | 7 | 11 | -6 | -5 | 9 | 12 | -7 | -8 | 8 |
| 2026-01-08 06:10 | 3c:7a:8a:d4:33:1c | 30.6 | 6.4 | 5.12 | 8 | 5 | -7 | 2 | 8 | -1 | -13 | -12 | 3 | -1 | 9 |
| 2026-01-08 06:10 | a0:b4:39:77:75:b8 | 30.6 | 6.4 | 5.12 | 8 | -3 | 6 | -9 | 5 | 9 | -6 | -8 | -1 | 10 | -9 |
| 2026-01-08 06:10 | a0:b4:39:88:68:d9 | 30.6 | 6.4 | 5.12 | 8 | 2 | -6 | -2 | -12 | -1 | 8 | 10 | -7 | -8 | -2 |
| 2026-01-08 06:10 | a0:b4:39:8e:d4:bc | 30.6 | 6.4 | 5.12 | 8 | -3 | 4 | 12 | 0 | -7 | -6 | 10 | -6 | 12 | -2 |
| 2026-01-08 06:10 | 3c:7a:8a:75:3d:01 | 30.6 | 6.4 | 5.12 | 8 | -5 | 0 | -13 | -2 | -8 | 7 | -10 | -7 | 1 | -9 |
| 2026-01-08 06:10 | a0:b4:39:6d:d8:84 | 30.6 | 6.4 | 5.12 | 8 | -5 | -2 | -7 | 11 | 9 | 6 | -6 | 10 | 1 | 11 |
| 2026-01-08 06:10 | 00:15:d1:ba:05:49 | 30.6 | 6.4 | 5.12 | 8 | 7 | -1 | -11 | 4 | 4 | -10 | 8 | -1 | 8 | -9 |
| 2026-01-08 06:10 | 3c:7a:8a:93:e4:9c | 30.6 | 6.4 | 5.12 | 8 | 2 | 5 | -7 | 6 | -11 | -8 | -5 | -7 | -1 | 11 |
| 2026-01-08 06:10 | a0:b4:39:00:b7:5d | 30.6 | 6.4 | 5.12 | 8 | 4 | 4 | -8 | -1 | -13 | 2 | -5 | 8 | 8 | -11 |
| 2026-01-08 06:10 | 00:15:d1:fb:c5:8d | 30.6 | 6.4 | 5.12 | 8 | 4 | -5 | 10 | 6 | -2 | -11 | 7 | -5 | -6 | 7 |
| 2026-01-08 06:10 | a0:b4:39:0b:93:2c | 30.6 | 6.4 | 5.12 | 8 | -4 | -4 | 6 | -5 | -10 | -9 | 7 | 3 | -8 | 4 |
| 2026-01-08 06:10 | a0:b4:39:29:0a:11 | 30.6 | 6.4 | 5.12 | 8 | 4 | 7 | 3 | 10 | -10 | -9 | 7 | -9 | 5 | -11 |
| 2026-01-08 06:10 | a0:b4:39:9f:77:8d | 30.6 | 6.4 | 5.12 | 8 | 4 | -7 | -10 | -4 | 3 | 13 | -9 | 4 | 4 | 8 |
| 2026-01-08 06:10 | a0:b4:39:04:09:11 | 30.6 | 6.4 | 5.12 | 8 | -6 | -2 | 9 | -5 | 2 | 8 | -11 | -2 | 10 | -6 |
| 2026-01-08 06:10 | a0:b4:39:00:e1:96 | 30.6 | 6.4 | 5.12 | 8 | 6 | 6 | 0 | 12 | 6 | 8 | 6 | -7 | 0 | 10 |
| 2026-01-08 06:10 | 00:15:d1:74:83:c8 | 30.6 | 6.4 | 5.12 | 8 | -7 | -3 | -3 | -8 | 9 | 2 | 10 | -1 | -9 | -8 |
| 2026-01-08 06:10 | 00:15:d1:5c:f7:a4 | 30.6 | 6.4 | 5.12 | 8 | -1 | -5 | -10 | -1 | 2 | 11 | -4 | 10 | 3 | 11 |
| 2026-01-08 06:10 | 00:15:d1:39:53:52 | 30.6 | 6.4 | 5.12 | 8 | -5 | -3 | -10 | -8 | 3 | 12 | -9 | 2 | 5 | -6 |
| 2026-01-08 06:10 | 00:15:d1:b6:27:6a | 30.6 | 6.4 | 5.12 | 8 | 5 | -2 | 2 | -9 | -8 | -3 | -9 | -6 | 9 | 6 |
| 2026-01-08 06:10 | a0:b4:39:9a:b7:f8 | 30.6 | 6.4 | 5.12 | 8 | -5 | -1 | -13 | 4 | 5 | 10 | -7 | 7 | 12 | -2 |
| 2026-01-08 06:10 | 3c:7a:8a:46:b2:9f | 30.6 | 6.4 | 5.12 | 8 | 5 | 0 | 8 | 2 | -7 | -4 | 7 | 11 | -10 | 0 |
| 2026-01-08 06:10 | 00:15:d1:1a:98:32 | 30.6 | 6.4 | 5.12 | 8 | 5 | -5 | 6 | -11 | 1 | 8 | 10 | -5 | 6 | -9 |
| 2026-01-08 06:10 | 3c:7a:8a:e3:dd:6b | 30.6 | 6.4 | 5.12 | 8 | 5 | -5 | -8 | -11 | -5 | -8 | 4 | 12 | 8 | 3 |
| 2026-01-08 06:10 | 00:15:d1:e2:a0:fc | 30.6 | 6.4 | 5.12 | 8 | 4 | 6 | 2 | 11 | -6 | 8 | 8 | -4 | 8 | 10 |
| 2026-01-08 06:10 | 3c:7a:8a:5e:3c:d5 | 30.6 | 6.4 | 5.12 | 8 | -7 | 3 | -12 | 5 | -9 | -2 | 5 | -6 | 2 | -10 |
| 2026-01-08 06:10 | 00:15:d1:76:01:b8 | 30.6 | 6.4 | 5.12 | 8 | 2 | -7 | 7 | -8 | -4 | -11 | 9 | 3 | 1 | -11 |
| 2026-01-08 06:10 | 3c:7a:8a:17:cd:e2 | 30.6 | 6.4 | 5.12 | 8 | 2 | 5 | 11 | 7 | 7 | 4 | 11 | 4 | 5 | -11 |
| 2026-01-08 06:10 | 00:15:d1:27:1c:a5 | 30.6 | 6.4 | 5.12 | 8 | 2 | 8 | 8 | 5 | 0 | 13 | -7 | -9 | -6 | -12 |
| 2026-01-08 06:10 | 3c:7a:8a:79:57:8e | 30.6 | 6.4 | 5.12 | 8 | 1 | 8 | -1 | -14 | 7 | 3 | 5 | -6 | 4 | -9 |
| 2026-01-08 06:10 | 3c:7a:8a:0c:37:3c | 30.6 | 6.4 | 5.12 | 8 | -3 | -7 | -11 | 7 | 4 | 8 | -3 | 8 | 2 | -9 |
| 2026-01-08 06:10 | a0:b4:39:36:d7:cc | 30.6 | 6.4 | 5.12 | 8 | -2 | 5 | -1 | 13 | 0 | 8 | 4 | 9 | 9 | -2 |
| 2026-01-08 06:10 | a0:b4:39:d8:33:85 | 30.6 | 6.4 | 5.12 | 8 | 6 | 4 | -1 | -8 | -5 | -10 | 3 | -13 | 8 | -10 |
| 2026-01-08 06:10 | 3c:7a:8a:50:9e:15 | 30.6 | 6.4 | 5.12 | 8 | 2 | 5 | -6 | -6 | 6 | 7 | -11 | 0 | 11 | -7 |
| 2026-01-08 06:10 | 00:15:d1:5a:95:27 | 30.6 | 6.4 | 5.12 | 8 | 6 | 2 | 5 | -10 | 13 | 3 | -10 | 7 | 12 | -1 |
| 2026-01-08 06:10 | 00:15:d1:e6:de:44 | 30.6 | 6.4 | 5.12 | 8 | -3 | -4 | -6 | 6 | 6 | -6 | -9 | -1 | 8 | 11 |
| 2026-01-08 06:10 | 00:15:d1:e9:76:3f | 30.6 | 6.4 | 5.12 | 8 | 6 | -2 | -6 | -12 | -5 | -12 | 3 | -9 | 1 | 9 |
| 2026-01-08 06:10 | 3c:7a:8a:39:39:e1 | 30.6 | 6.4 | 5.12 | 8 | -5 | 4 | 4 | -9 | -11 | 1 | 2 | -11 | -7 | 9 |
| 2026-01-08 06:10 | a0:b4:39:dd:1d:52 | 30.6 | 6.4 | 5.12 | 8 | -4 | -7 | -3 | 8 | 11 | -3 | -11 | 4 | 11 | 0 |
| 2026-01-08 06:10 | 3c:7a:8a:23:87:2b | 30.6 | 6.4 | 5.12 | 8 | -2 | 5 | 11 | -3 | -8 | 7 | -5 | 7 | 1 | 11 |
| 2026-01-08 06:10 | 3c:7a:8a:c0:93:7e | 30.6 | 6.4 | 5.12 | 8 | 4 | -6 | -13 | 0 | -6 | 8 | -5 | 8 | 1 | 8 |
| 2026-01-08 06:10 | a0:b4:39:5a:34:39 | 30.6 | 6.4 | 5.12 | 8 | 4 | -5 | 6 | 7 | 9 | -1 | 3 | -9 | 6 | -12 |
| 2026-01-08 06:10 | a0:b4:39:6d:92:ce | 30.6 | 6.4 | 5.12 | 8 | 4 | 5 | 8 | 6 | 5 | 10 | 7 | -8 | -13 | -2 |
| 2026-01-08 06:10 | a0:b4:39:79:1d:70 | 30.6 | 6.4 | 5.12 | 8 | 7 | -2 | -8 | -1 | 8 | -4 | -10 | -8 | 10 | -4 |
| 2026-01-08 06:10 | a0:b4:39:ef:e1:9d | 30.6 | 6.4 | 5.12 | 8 | -5 | 2 | -3 | -11 | -6 | -10 | -7 | 11 | -7 | -6 |
| 2026-01-08 06:10 | 00:15:d1:a4:10:a6 | 30.6 | 6.4 | 5.12 | 8 | -6 | 1 | -8 | -2 | -5 | -13 | 10 | -7 | 5 | 11 |
| 2026-01-08 06:10 | 00:15:d1:d4:e4:da | 30.6 | 6.4 | 5.12 | 8 | -4 | 4 | 5 | -11 | 5 | 12 | 4 | 13 | -9 | -1 |
| 2026-01-08 06:10 | a0:b4:39:a9:d8:fa | 30.6 | 6.4 | 5.12 | 8 | -2 | -6 | -7 | -10 | 11 | -5 | -8 | -7 | -5 | 7 |
| 2026-01-08 06:10 | a0:b4:39:ca:f9:68 | 30.6 | 6.4 | 5.12 | 8 | -1 | -8 | -9 | 1 | -12 | 6 | 11 | -4 | 8 | 2 |
| 2026-01-08 06:10 | 3c:7a:8a:d9:fe:8d | 30.6 | 6.4 | 5.12 | 8 | 0 | 7 | 3 | 9 | -12 | -5 | 6 | -8 | -12 | 3 |
| 2026-01-08 06:10 | 00:15:d1:59:84:a4 | 30.6 | 6.4 | 5.12 | 8 | -1 | -8 | 8 | 7 | -6 | -10 | -3 | 13 | 10 | -2 |

… (303 more rows and more columns in the original file)

## shop\_stock\_times\_requests.xlsx

[Open the file](inputs/shop_stock_times_requests.xlsx) · Excel workbook, 9 KB

**Sheet: Stock**

| Asheville shop stock, counted by D. Stone 2026-01-12 |   |   |   |
|---|---|---|---|
| Part | Description | On hand | Where / note |
| HC-2204 | Amp module, 1 GHz, 2-output, 42/54 split | 1 | Shelf C2 |
| HC-2211 | DC pack for above, 38-90 VAC in | 0 | See requests |
| PA-0075 | Plug-in pads, 0 to 12 dB, 1 dB steps | 64 | Bin 4 |
| DC-1508 | DC-8, hardline, 1 GHz, 15 A power-passing | 1 | Shelf C3 |
| DC-1512 | DC-12, hardline, 1 GHz, 15 A power-passing | 2 | Shelf C3 |
| DC-0208 | DC-8, indoor, F ports, no power passing | 4 | Bin 9 |
| SP-0500 | Splice, pin type, .500 JCASS | 3 | Bin 11 |
| CN-0500 | Connector, pin type, .500 JCASS | 9 | Bin 11 |
| CN-0625 | Connector, pin type, .625 JCASS | 4 | Bin 11 |
| HS-0014 | Heat shrink, hardline, 14 in | 12 | Bin 12 |
| CB-1103 | RG-11 direct burial, flooded, PE jacket, ft | 640 | Cage |
| CB-1107 | RG-11 tri-shield, PVC jacket, marked CATV, ft | 300 | Cage |
| CB-1109 | RG-11 tri-shield, marked CATVR, ft | 165 | Cage, end of reel |
| CB-0612 | RG-6 tri-shield, marked CATVR, ft | 820 | Cage |
| CN-0011 | F connector, compression, RG-11 | 22 | Bin 7 |
| CN-0006 | F connector, compression, RG-6 | 140 | Bin 7 |
| SL-0002 | Splitter, 2-way, 1 GHz | 31 | Bin 8 |
| SL-0004 | Splitter, 4-way, 1 GHz | 12 | Bin 8 |
| TM-0075 | 75 ohm terminator, F | 60 | Bin 8 |
| FL-0042 | High-pass filter, 54 MHz | 6 | Bin 8 |
| CM-3010 | eMTA, DOCSIS 3.0, 2 line | 4 | Shelf A1 |
| BT-1200 | Battery, 12 V 100 AH AGM, date code 03/2023, returned from another site | 1 | Floor, on charger |
| GN-0020 | Portable generator, 2 kW, with PS cord | 1 | Cage, run monthly |

**Sheet: Shop times**

| Standard times. Clock hours for the number of techs shown. |   |   |   |   |
|---|---|---|---|---|
| Job | Techs | Hours | Service down, minutes | Who loses service |
| Replace hardline splice in a vault, pins both sides | 2 | 2.5 | 60 | Everything past the splice |
| Replace hardline in-line passive, pins both sides | 2 | 1.5 | 50 | Everything past the passive |
| Replace in-building riser section up to 150 ft | 2 | 3 | 45 | Everything past the section |
| Change pad or EQ, rebalance amp, record levels | 1 | 0.75 | 5 | That amp and past it |
| Replace amp module | 2 | 1.5 | 40 | That amp and past it |
| Replace amp DC pack | 1 | 0.75 | 15 | That amp and past it |
| Replace standby battery string | 1 | 1 | 0 | None on utility power |
| Premises RF call: drop, fittings, splitters, level check | 1 | 1.25 | 0 | That unit |
| Replace modem or eMTA | 1 | 0.5 | 0 | That unit |
| Travel, shop to Beaverdam Ridge | 2 | 0.25 | 0 | Each way, inside the shift |

**Sheet: Purchase requests**

| Open purchase requests for Beaverdam Ridge, awaiting J. Meyer |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Request | Date | By | Item | Qty | Total \$ | Reason given | Status |
| PR-1186 | 2026-01-07 | J. Washington | DC pack for A3, HC-2211 | 1 | 385 | HC keeps dropping | Pending |
| PR-1187 | 2026-01-12 | J. Washington | Amp module for B2, HC-2204, plus overnight freight | 1 | 1640 | B2 MER down. Will use the one on the shelf, this replaces it | Pending |
| PR-1189 | 2026-01-08 | R. Chapman | Battery, 12 V 100 AH AGM, for PS-1 position 3 | 1 | 268 | Dead battery. 4 business days from release | Pending |
| PR-1190 | 2026-01-12 | R. Chapman | eMTA, DOCSIS 3.0 | 20 | 1980 | Swap out Rhododendron Way and first floor HC | Pending |
