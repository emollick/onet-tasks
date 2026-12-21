# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Field\_level\_card\_rev7.pdf

[Open the file](inputs/Field_level_card_rev7.pdf) · PDF, 3 KB

```
Field level card
Fallen Timbers Broadband   FO-12 rev 7   February 2026   MDU coax, 5-42 / 54-1002 MHz
Limits
Where
Item
Limit
Gateway or set-top port
Downstream level, any channel
-8 to +10 dBmV
Gateway or set-top port
Downstream MER / SNR, 256-QAM
35 dB or better
Gateway
Upstream transmit
36 to 49 dBmV (max 51)
CMTS
Upstream SNR
30 dB or better
Amp
Output against print
within 1.5 dB
Amp
B+ / ripple
24.0 +/- 0.5 VDC / 20 mVpp max
Amp
Hum
3 % max
Building MDF
Return noise peak, 5-42 MHz
-30 dBmV max
Anywhere
Leakage at 3 m
20 uV/m max
Any cable run
Loss against table below
within 2 dB
Cable loss, dB per 100 ft at 68 F
30 MHz
111 MHz
303 MHz
555 MHz
747 MHz
855 MHz
RG-6
1.2
2.2
3.6
4.9
5.6
6.1
RG-11
0.7
1.4
2.3
3.1
3.6
4.0
Passive loss, dB
30 MHz
111 MHz
303 MHz
555 MHz
747 MHz
855 MHz
2-way
3.4
3.5
3.6
3.8
4.0
4.2
3-way balanced
5.4
5.5
5.7
6.0
6.3
6.6
4-way
6.9
7.0
7.2
7.4
7.7
8.0
8-way
10.6
10.8
11.0
11.4
12.0
12.6
8-port tap
value +/- 1
value +/- 1
value +/- 1
value +/- 1
value +/- 1
value +/- 1
-  Leakage over the limit goes first on the next repair day.
-  Riser and home run cable inside a building is CMR or better. Firestop every sleeve you open.
-  No splices inside finished walls.
-  Write down before and after levels on every repair.
```

## SCL\_coax\_as-built.pdf

[Open the file](inputs/SCL_coax_as-built.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
FALLEN TIMBERS BROADBAND   Toledo, OH
Swan Creek Landing (SCL)  -  Coax riser diagram
Dwg SCL-COAX-01   Sheet 1 of 2
Rev C  As-built  2023-08-14
COAX RISER DIAGRAM
Not to scale. Lengths are cable footage.
BUILDING A
From node
TL-417
AMP-A  MB-36
3-WAY
BAL
MDF, 1st floor
8T  23 dB
thru term.
Leg 1  RG-11 CMR
40 ft
IDF 1
P1  A-101
P2  A-102
P3  A-103
P4  A-104
P5  A-105
P6  A-106
P7  A-107
P8  A-108
8T  23 dB
thru term.
Leg 2  RG-11 CMR
55 ft
IDF 2
P1  A-201
P2  A-202
P3  A-203
P4  A-204
P5  A-205
P6  A-206
P7  A-207
P8  A-208
8T  23 dB
thru term.
Leg 3  RG-11 CMR
70 ft
IDF 3
P1  A-301
P2  A-302
P3  A-303
P4  A-304
P5  A-305
P6  A-306
P7  A-307
P8  A-308
BUILDING B
From node
TL-417
AMP-B  MB-36
3-WAY
BAL
MDF, 1st floor
8T  23 dB
thru term.
Leg 1  RG-11 CMR
40 ft
IDF 1
P1  B-101
P2  B-102
P3  B-103
P4  B-104
P5  B-105
P6  B-106
P7  B-107
P8  B-108
8T  23 dB
thru term.
Leg 2  RG-11 CMR
55 ft
IDF 2
P1  B-201
P2  B-202
P3  B-203
P4  B-204
P5  B-205
P6  B-206
P7  B-207
P8  B-208
8T  23 dB
thru term.
Leg 3  RG-11 CMR
70 ft
IDF 3
P1  B-301
P2  B-302
P3  B-303
P4  B-304
P5  B-305
P6  B-306
P7  B-307
P8  B-308
BUILDING C
From node
TL-417
AMP-C  MB-36
3-WAY
BAL
MDF, 1st floor
8T  23 dB
thru term.
Leg 1  RG-11 CMR
40 ft
IDF 1
P1  C-101
P2  C-102
P3  C-103
P4  C-104
P5  C-105
P6  C-106
P7  C-107
P8  C-108
8T  23 dB
thru term.
Leg 2  RG-11 CMR
55 ft
IDF 2
P1  C-201
P2  C-202
P3  C-203
P4  C-204
P5  C-205
P6  C-206
P7  C-207
P8  C-208
8T  23 dB
thru term.
Leg 3  RG-11 CMR
70 ft
IDF 3
P1  C-301
P2  C-302
P3  C-303
P4  C-304
P5  C-305
P6  C-306
P7  C-307
P8  C-308
Design levels (dBmV)
111 MHz
303 MHz
555 MHz
747 MHz
855 MHz
Amp input
+15.0
+14.2
+13.2
+12.4
+12.0
Amp output
+36.0
+38.1
+40.8
+42.8
+44.0
Same design all three buildings. Forward pad 3, EQ 8. Return pad 2. Return gain at 30 MHz: 18 dB.
Port number = last digit of unit number. Each home run ends at the living room wall plate, then a 2-way in the unit:
one leg to the gateway, one leg to TV / bedroom 2. Home run lengths on sheet 2.
Floor sleeves
All risers pass through rated sleeves, firestopped
at each floor. Risers are strapped, not in conduit.
Unit home runs: open stud walls behind drywall,
no conduit. Attic / corridor ceiling access at IDFs.

--- page 2 of 2 ---
FALLEN TIMBERS BROADBAND   Toledo, OH
Swan Creek Landing (SCL)  -  Home run schedule
Dwg SCL-COAX-01   Sheet 2 of 2
Rev C  As-built  2023-08-14
HOME RUN SCHEDULE
RG-6 tri-shield CMR, IDF tap port to living room wall plate. Feet.
Unit
IDF
Port
Feet
A-101
1
1
68
A-102
1
2
77
A-103
1
3
84
A-104
1
4
87
A-105
1
5
128
A-106
1
6
105
A-107
1
7
118
A-108
1
8
134
A-201
2
1
67
A-202
2
2
68
A-203
2
3
88
A-204
2
4
93
A-205
2
5
103
A-206
2
6
109
A-207
2
7
115
A-208
2
8
104
A-301
3
1
66
A-302
3
2
71
A-303
3
3
73
A-304
3
4
110
A-305
3
5
98
A-306
3
6
102
A-307
3
7
120
A-308
3
8
127
Unit
IDF
Port
Feet
B-101
1
1
68
B-102
1
2
73
B-103
1
3
80
B-104
1
4
85
B-105
1
5
98
B-106
1
6
111
B-107
1
7
124
B-108
1
8
134
B-201
2
1
69
B-202
2
2
72
B-203
2
3
76
B-204
2
4
85
B-205
2
5
96
B-206
2
6
105
B-207
2
7
114
B-208
2
8
130
B-301
3
1
69
B-302
3
2
112
B-303
3
3
82
B-304
3
4
85
B-305
3
5
93
B-306
3
6
101
B-307
3
7
121
B-308
3
8
127
Unit
IDF
Port
Feet
C-101
1
1
65
C-102
1
2
78
C-103
1
3
76
C-104
1
4
94
C-105
1
5
100
C-106
1
6
110
C-107
1
7
122
C-108
1
8
127
C-201
2
1
64
C-202
2
2
67
C-203
2
3
76
C-204
2
4
92
C-205
2
5
94
C-206
2
6
97
C-207
2
7
116
C-208
2
8
124
C-301
3
1
65
C-302
3
2
68
C-303
3
3
82
C-304
3
4
118
C-305
3
5
126
C-306
3
6
108
C-307
3
7
113
C-308
3
8
125
```

## SCL\_meter\_log\_Apr16-17.xlsx

[Open the file](inputs/SCL_meter_log_Apr16-17.xlsx) · Excel workbook, 12 KB

**Sheet: RF levels**

| Meter log - Swan Creek Landing (SCL) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| L. Martinez   4/16 and 4/17/2026   Levels in dBmV, digital ch power. 20 dB test points already added back in. MER = worst of the five, dB. |   |   |   |   |   |   |   |   |   |   |   |   |
| # | Date | Time | Bldg | Where | Test point | 111 MHz<br>(ch 98) | 303 MHz<br>(ch 37) | 555 MHz<br>(ch 79) | 747 MHz<br>(ch 116) | 855 MHz<br>(ch 134) | MER | Notes |
| 1 | 4/16 | 08:40 | A | MDF | Amp input | 14.9 | 14 | 13.2 | 12.3 | 11.9 | 40.5 |   |
| 2 | 4/16 | 08:47 | A | MDF | Amp output | 35.9 | 38.2 | 40.6 | 42.7 | 44.1 | 39.7 |   |
| 3 | 4/16 | 08:53 | A | MDF | 3-way out, leg 1 | 30.7 | 32.4 | 34.8 | 36.5 | 37.5 | 39.5 |   |
| 4 | 4/16 | 09:00 | A | MDF | 3-way out, leg 2 | 30.5 | 32.4 | 34.7 | 36.5 | 37.4 | 39.6 |   |
| 5 | 4/16 | 09:09 | A | MDF | 3-way out, leg 3 | 30.6 | 32.5 | 34.9 | 36.4 | 37.2 | 39.5 |   |
| 6 | 4/16 | 09:13 | A | IDF 1 | Tap input | 29.9 | 31.5 | 33.4 | 34.9 | 35.7 | 39.6 |   |
| 7 | 4/16 | 09:19 | A | IDF 2 | Tap input | 29.6 | 31.1 | 33.1 | 34.3 | 35 | 39.4 |   |
| 8 | 4/16 | 09:26 | A | IDF 3 | Tap input | 26.4 | 24.5 | 22.1 | 20.1 | 18.2 | 39 | Checked twice. Both connectors look good. TDR screen 1 |
| 9 | 4/16 | 09:32 | A | IDF 3 | Tap port 4 | 3.6 | 1.3 | -0.8 | -2.9 | -5 | 36.6 |   |
| 10 | 4/16 | 09:41 | A | A-304 | Wall plate | 1.1 | -2.7 | -6.2 | -9.4 | -11.8 | 34.2 |   |
| 11 | 4/16 | 09:46 | A | A-304 | Gateway port | -2.3 | -6.4 | -10 | -13 | -15.8 | 31.7 |   |
| 12 | 4/16 | 09:54 | A | IDF 3 | Tap port 8 | 3.6 | 1.4 | -0.7 | -2.9 | -4.9 | 36.9 |   |
| 13 | 4/16 | 09:59 | A | A-308 | Gateway port | -2.7 | -7.1 | -11.1 | -14.2 | -16.8 | 31.3 |   |
| 14 | 4/16 | 10:40 | A | A-105 | Tap port 5 (IDF 1) | 7.1 | 8.5 | 10.5 | 12 | 12.7 | 39.2 |   |
| 15 | 4/16 | 10:49 | A | A-105 | Wall plate | 4.2 | 3.7 | 4.4 | 4.7 | 4.9 | 39.3 |   |
| 16 | 4/16 | 10:58 | A | A-105 | 2-way splitter out | 0.7 | 0.2 | 0.5 | 1.1 | 0.8 | 39.2 |   |
| 17 | 4/16 | 11:04 | A | A-105 | Gateway port | -10.3 | -10.9 | -11 | -11.2 | -11.9 | 34.2 | 8-way from hardware store (5-900 MHz) between the 2-way and the gateway. Nothing else on it |
| 18 | 4/16 | 11:10 | A | A-203 | Gateway port | 1.1 | 1.3 | 2.1 | 2.6 | 2.6 | 39.1 | Gateway rebooted twice while I was there. See Other readings |
| 19 | 4/16 | 11:16 | A | A-204 | Gateway port | 1.2 | 1 | 1.9 | 2.3 | 2.4 | 39.3 | See Other readings |
| 20 | 4/16 | 11:25 | A | A-208 | Tap port 8 (IDF 2) | 6.8 | 8 | 10.1 | 11.4 | 12.2 | 39.3 |   |
| 21 | 4/16 | 11:34 | A | A-208 | Wall plate | -5.7 | -1 | 2.5 | 4.6 | 5 | 35.6 | 111 jumps around when the cable is moved at the tap. TDR screen 2 |
| 22 | 4/16 | 11:39 | A | A-208 | Gateway port | -9.1 | -4.8 | -1.2 | 0.6 | 0.8 | 34 |   |
| 23 | 4/16 | 13:05 | B | MDF | Amp input | 14.9 | 14 | 13 | 12.2 | 12.1 | 40.3 |   |
| 24 | 4/16 | 13:13 | B | MDF | Amp output | 27.2 | 29 | 31.7 | 33.7 | 35 | 30.5 | Pads and EQ match the print. See Other readings |
| 25 | 4/16 | 13:18 | B | MDF | 3-way out, leg 1 | 21.3 | 23.5 | 25.9 | 27.5 | 28.6 | 30.7 |   |
| 26 | 4/16 | 13:24 | B | MDF | 3-way out, leg 2 | 21.7 | 23.2 | 25.7 | 27.3 | 28.2 | 30.8 |   |
| 27 | 4/16 | 13:32 | B | MDF | 3-way out, leg 3 | 21.6 | 23.6 | 26 | 27.4 | 28.5 | 30.6 |   |
| 28 | 4/16 | 13:39 | B | IDF 1 | Tap input | 20.9 | 22.3 | 24.4 | 26.2 | 26.9 | 30.8 |   |
| 29 | 4/16 | 13:47 | B | IDF 2 | Tap input | 20.6 | 22.2 | 24.1 | 25.4 | 26.1 | 30.6 |   |
| 30 | 4/16 | 13:56 | B | IDF 3 | Tap input | 20.5 | 21.6 | 23.5 | 25 | 25.5 | 31 |   |
| 31 | 4/16 | 14:03 | B | B-102 | Gateway port | -7.3 | -6.7 | -5.8 | -5 | -4.7 | 30.6 |   |
| 32 | 4/16 | 14:07 | B | B-203 | Gateway port | -7.5 | -7.1 | -6.4 | -5.7 | -5.5 | 30.9 |   |
| 33 | 4/16 | 14:13 | B | B-207 | Gateway port | -8.1 | -8.7 | -8.2 | -7.9 | -7.8 | 30.4 |   |
| 34 | 4/16 | 14:19 | B | B-306 | Gateway port | -8.3 | -8.4 | -7.9 | -7.8 | -7.9 | 30.9 |   |
| 35 | 4/16 | 14:24 | B | B-104 | Tap port 4 (IDF 1) | -2.3 | -0.5 | 1.6 | 3.1 | 3.9 | 30.9 |   |
| 36 | 4/16 | 14:33 | B | B-104 | Wall plate | -3.9 | -3.5 | -2.5 | -1.8 | -1.2 | 30.3 |   |
| 37 | 4/16 | 14:38 | B | B-104 | 2-way splitter out 1 (gateway) | -20 | -20.1 | -19.5 | -19.3 | -19.4 | 25.2 | Green on the splitter ports |
| 38 | 4/16 | 14:46 | B | B-104 | 2-way splitter out 2 (TV) | -19.7 | -19.5 | -19.1 | -18.6 | -18.8 | 25.5 |   |
| 39 | 4/16 | 14:52 | B | B-302 | Tap port 2 (IDF 3) | -2.4 | -1.3 | 0.7 | 1.9 | 2.5 | 30.4 |   |
| 40 | 4/16 | 15:01 | B | B-302 | Wall plate | NO SIG | NO SIG | NO SIG | NO SIG | NO SIG | - | Cabinets on the wall the cable runs in. TDR screen 3 |
| 41 | 4/17 | 08:35 | C | MDF | Amp input | 15 | 14.3 | 13.2 | 12.3 | 12.1 | 40.3 |   |
| 42 | 4/17 | 08:40 | C | MDF | Amp output | 36.1 | 38.3 | 40.9 | 42.8 | 43.9 | 39.7 | Return noise on Other readings, spectrum screens 4 and 5 |
| 43 | 4/17 | 08:44 | C | IDF 1 | Tap input | 29.8 | 31.3 | 33.7 | 34.9 | 35.7 | 39.5 |   |
| 44 | 4/17 | 08:52 | C | IDF 2 | Tap input | 29.8 | 31.1 | 33.1 | 34.5 | 35.4 | 39.5 |   |
| 45 | 4/17 | 09:00 | C | IDF 3 | Tap input | 29.6 | 30.8 | 32.6 | 33.8 | 34.4 | 39.6 |   |
| 46 | 4/17 | 09:07 | C | C-102 | Gateway port | 1.8 | 2.1 | 2.8 | 3.7 | 4 | 39.3 |   |
| 47 | 4/17 | 09:15 | C | C-207 | Gateway port | 0.7 | 0.3 | 0.5 | 1 | 0.9 | 38.8 |   |
| 48 | 4/17 | 09:22 | C | C-307 | Gateway port | 0.4 | 0.2 | 0.3 | 0.8 | 0.4 | 38.8 |   |
| 49 | 4/17 | 09:26 | C | C-103 | Wall plate | 5.4 | 5.8 | 6.7 | 7.8 | 8 | 39.1 | No ticket. Manager let me in to chase the noise |
| 50 | 4/17 | 09:32 | C | C-103 | Gateway port | 1.8 | 2.3 | 2.9 | 3.7 | 4.1 | 38.9 |   |
| 51 | 4/17 | 09:36 | C | IDF 2 | Tap port 5 | 6.7 | 8 | 10 | 11.5 | 12.2 | 38.9 |   |
| 52 | 4/17 | 09:44 | C | IDF 2 | Tap port 6 | -11.6 | -10.9 | -9.2 | -8.5 | -8.1 | 33.9 | Swapped jumper and connector, same |
| 53 | 4/17 | 09:52 | C | IDF 2 | Tap port 7 | 6.8 | 8.1 | 10.1 | 11.5 | 12.2 | 39.1 |   |
| 54 | 4/17 | 09:56 | C | IDF 2 | Tap port 8 | 6.9 | 8.1 | 10 | 11.5 | 12.3 | 39.4 |   |
| 55 | 4/17 | 10:05 | C | C-206 | Wall plate | -13.7 | -14.4 | -14.2 | -13.9 | -14.3 | 30.8 |   |
| 56 | 4/17 | 10:11 | C | C-304 | Tap port 4 (IDF 3) | 6.5 | 8 | 9.7 | 10.8 | 11.7 | 39.2 |   |
| 57 | 4/17 | 10:20 | C | C-304 | 2-way splitter out | 0.3 | -0.2 | 0.1 | 0.4 | 0.1 | 39.1 |   |

… (5 more rows in the original file)

**Sheet: Other readings**

| Other readings - SCL 4/16-4/17/2026  L. Martinez |   |   |   |   |   |
|---|---|---|---|---|---|
| Date | Where | What | Reading | Unit | Notes |
| 4/16 | A-203 | Gateway adapter, unplugged from gateway | 11.9 | VDC | Label 12 V 3 A |
| 4/16 | A-203 | Gateway adapter, gateway running | 9.4 | VDC | Drops to 8 and change right before it reboots |
| 4/16 | A-203 | Outlet | 119 | VAC |   |
| 4/16 | A-204 | Wired speed test at gateway | 512 / 21 | Mbps | On the 500/20 plan |
| 4/16 | A-204 | Wi-Fi 5 GHz, living room | -47 | dBm | Gateway is in the hall linen closet, next to the breaker panel |
| 4/16 | A-204 | Wi-Fi 5 GHz, back bedroom | -83 | dBm | 2.4 GHz was -74 there |
| 4/16 | B MDF | Amp AC supply | 118 | VAC |   |
| 4/16 | B MDF | Amp B+ test point | 18.6 | VDC | A and C both read 24.0 |
| 4/16 | B MDF | Amp B+ ripple | 610 | mVpp | A 8, C 9 |
| 4/16 | B MDF | Hum, amp input | 0.6 | % |   |
| 4/16 | B MDF | Hum, amp output | 6.8 | % |   |
| 4/16 | B MDF | Return amp gain at 30 MHz | 14 | dB | A was 18.1 |
| 4/17 | C MDF | Return noise peak 5-42 MHz, all legs on | -11 | dBmV | Screen 4. Same test on A: -40 |
| 4/17 | C MDF | Return noise, leg 1 only | -11 | dBmV |   |
| 4/17 | C MDF | Return noise, leg 2 only | -41 | dBmV |   |
| 4/17 | C MDF | Return noise, leg 3 only | -40 | dBmV |   |
| 4/17 | C IDF 1 | Return noise, port 3 pulled, other 7 on | -40 | dBmV | Screen 5. Pulled the others one at a time, no change |
| 4/17 | C-103 | Return noise at MDF, home run on, wall plate jumper off | -40 | dBmV |   |
| 4/17 | C-103 | Return noise at MDF, 2-way on, bedroom 2 leg off | -39 | dBmV |   |
| 4/17 | C-103 | Return noise at MDF, bedroom 2 leg back on | -11 | dBmV | Old RG-59, push-on end behind the dresser, nothing plugged in |
| 4/17 | C-103 | Leakage at 3 m, bedroom 2 jack | 48 | uV/m | Put it back the way it was. Resident not home, did not want to change her wiring |
| 4/17 | C-304 | 30 MHz loss gateway end to 2-way, through customer amp | 27 | dB |   |
| 4/17 | C-206 | Gateway on bench jumper from port 5, 5 min | online |   | Put C-205 back after |

## SCL\_meter\_screens\_Apr16-17.pdf

[Open the file](inputs/SCL_meter_screens_Apr16-17.pdf) · PDF, 61 KB

```
--- page 1 of 2 ---
0
10
20
30
40
50
60
70
80
Distance (ft)
−20
−10
0
10
20
30
40
50
Reflection (%)
M1 46 ft
Screen 1   4/16 09:22   VOP 84%
Event at 46 ft, negative. Cable length 70 ft
TDR  Bldg A riser leg 3, from MDF 3-way. Far end terminated
0
20
40
60
80
100
120
Distance (ft)
−20
−10
0
10
20
30
40
50
Reflection (%)
M1 103 ft
Screen 2   4/16 11:31   VOP 85%
Event at 103 ft, positive. Unstable
TDR  A-208 home run, from wall plate. Tap end connected
0
20
40
60
80
100
120
Distance (ft)
−20
−10
0
10
20
30
40
50
Reflection (%)
M1 71 ft
Screen 3   4/16 15:04   VOP 85%
Event at 71 ft, positive, open
TDR  B-302 home run, from IDF 3, off the tap

--- page 2 of 2 ---
5
10
15
20
25
30
35
40
MHz
−60
−50
−40
−30
−20
−10
0
10
dBmV
limit -30
Screen 4   4/17 08:43   max hold, upstream carriers muted
Peak -11 dBmV @ 9.6 MHz
Return spectrum  Bldg C MDF, all legs connected
5
10
15
20
25
30
35
40
MHz
−60
−50
−40
−30
−20
−10
0
10
dBmV
limit -30
Screen 5   4/17 09:11   max hold, upstream carriers muted
Peak -40 dBmV @ 9.6 MHz
Return spectrum  Bldg C MDF, IDF 1 tap port 3 pulled
```

## SCL\_modem\_poll\_2026-04-20.txt

[Open the file](inputs/SCL_modem_poll_2026-04-20.txt) · text, 9 KB

```
FALLEN TIMBERS BROADBAND - CMTS MODEM POLL            cmts: tol-he1-cmts2
property: SCL  Swan Creek Landing     node: TL-417    run: Mon 2026-04-20 05:40 EDT  by: mhawkins
counters (FEC, FLAP, T3, T4) = last 24 h

DSLO  = DS power at 555 MHz, dBmV (lowest bonded ch)    DSHI = DS power at 741 MHz, dBmV (highest bonded ch)
DSSNR = worst bonded DS channel, dB     DFEC/UFEC = uncorrectable codewords, pct
USTX  = modem transmit, dBmV per ch     USRX = receive at CMTS, dBmV (target 0)     USSNR = dB
*     = at max transmit

--- BLDG A -------------------------------------------------------------------------------------------------------
UNIT  MAC             STATE          DSLO   DSHI  DSSNR   DFEC   USTX   USRX  USSNR   UFEC  FLAP   T3   T4  UPTIME
A-101 90aa.c3a6.6506  online          3.3    4.4   39.0   0.00   40.9    0.0   36.4   0.00     0    0    0  82d06h
A-102 a456.ccc6.5da1  online          2.9    3.5   39.2   0.00   40.9    0.0   36.0   0.00     0    2    0  87d03h
A-103 a456.cc6c.a862  online          2.9    3.1   39.2   0.00   40.8    0.2   36.3   0.00     0    0    0  63d17h
A-104 a456.ccce.7ee0  online          2.3    3.1   39.3   0.00   41.3   -0.1   36.8   0.00     0    0    0  64d14h
A-105 a456.cc83.fa4d  online(pt)    -11.2  -11.1   34.9   0.10   51.0*  -1.0   34.6   0.01    11   55    0  0d01h
A-106 5c22.da04.7ad4  online          1.4    2.4   39.0   0.00   41.3    0.0   36.8   0.00     0    0    0  30d06h
A-107 a456.cc4c.0cd9  online          0.7    1.7   39.3   0.01   41.7    0.3   36.4   0.02     0    1    0  32d16h
A-108 5c22.dad4.970f  online          0.2    0.4   39.4   0.00   41.4    0.0   35.7   0.00     0    0    0  84d07h
A-201 5c22.da2a.d9af  online          2.8    4.0   39.1   0.00   41.0    0.0   36.5   0.01     0    1    0  55d03h
A-202 5c22.daa5.a149  online          3.2    3.9   39.5   0.01   41.2    0.3   36.3   0.02     1    2    0  51d13h
A-203 5c22.da9e.2864  online          1.8    2.3   39.0   0.00   41.5    0.1   36.0   0.02    34    3    1  0d00h
A-204 5c22.da41.8ab8  online          1.9    2.4   39.1   0.00   41.4    0.1   36.4   0.01     0    0    0  65d15h
A-205 -               vacant - no CM provisioned
A-206 5c22.da02.1825  online          0.9    1.6   39.2   0.00   41.7    0.0   36.7   0.01     0    0    0  67d05h
A-207 a456.cc85.829c  online          0.7    1.3   39.2   0.00   41.7   -0.3   36.4   0.01     0    2    0  45d18h
A-208 5c22.daa5.a639  online(pt)     -1.3    0.2   39.2   0.00   51.0*  -2.7   33.3   0.02    11   44    0  1d11h
A-301 5c22.dadb.61f4  online         -7.9  -10.7   35.1   0.00   42.1    0.2   36.8   0.00     3    5    1  56d23h
A-302 a456.ccf5.22cc  online         -8.3  -11.1   34.5   0.11   42.2    0.0   36.3   0.02     3    3    3  75d13h
A-303 a456.ccc5.c6cc  online         -8.0  -11.1   35.0   0.05   42.1    0.1   36.8   0.01     4    2    2  28d22h
A-304 90aa.c338.b34e  online        -10.1  -13.3   33.5   0.44   42.6   -0.3   36.4   0.00     2    3    3  36d23h
A-305 a456.ccf2.33a0  online         -9.5  -12.5   33.8   0.31   42.7   -0.3   36.8   0.01     1    0    2  30d16h
A-306 90aa.c38e.cfc0  online         -9.6  -12.4   34.0   0.29   42.7    0.1   36.7   0.00     3    2    2  41d10h
A-307 -               vacant - no CM provisioned
A-308 a456.cc2c.6089  online        -11.0  -14.1   33.1   0.71   43.3   -0.2   36.3   0.01     4    3    0  31d21h

--- BLDG B -------------------------------------------------------------------------------------------------------
UNIT  MAC             STATE          DSLO   DSHI  DSSNR   DFEC   USTX   USRX  USSNR   UFEC  FLAP   T3   T4  UPTIME
B-101 90aa.c377.915a  online         -5.4   -4.8   30.8   2.22   44.8    0.3   36.1   0.00     6    5    5  0d14h
B-102 a456.cc69.da25  online         -6.0   -5.1   31.1   2.03   44.8   -0.2   36.6   0.00     5   11    4  1d06h
B-103 a456.cc12.198a  online         -6.4   -5.2   31.2   1.92   45.0    0.0   36.3   0.00     3    4    3  3d06h
B-104 a456.cc53.89e4  online(pt)    -19.5  -19.0   25.5   8.06   51.0*  -3.2   32.5   0.00    15   33    3  1d22h
B-105 -               vacant - no CM provisioned
B-106 a456.cc10.0f75  online         -7.5   -7.1   31.0   2.11   45.2   -0.1   35.8   0.00     6   10    2  4d09h
B-107 5c22.dac9.358b  online         -8.5   -7.7   30.4   2.53   45.6   -0.2   36.2   0.01     3    9    1  2d20h
B-108 5c22.da73.dd10  online         -8.9   -8.3   30.8   2.20   45.5   -0.3   35.9   0.01     7    7    5  4d19h
B-201 5c22.da4e.54c3  online         -5.8   -5.4   30.7   2.32   44.8   -0.3   35.7   0.00     2    8    4  3d13h
B-202 90aa.c3b8.14b9  online         -5.9   -5.8   30.8   2.21   45.1    0.2   36.9   0.00     4    3    1  2d14h
B-203 90aa.c394.9867  online         -6.7   -5.6   30.8   2.26   44.8   -0.2   36.8   0.00     5    2    5  3d10h
B-204 a456.cc52.7085  online         -7.2   -6.0   30.9   2.17   45.2    0.1   36.8   0.00     2    5    4  4d10h
B-205 a456.cc7f.c8e2  online         -7.5   -6.8   31.1   2.00   45.2    0.1   36.6   0.02     3    4    5  0d04h
B-206 a456.ccf2.96d4  online         -8.0   -7.5   30.7   2.29   45.5   -0.2   36.9   0.02     6    4    4  3d13h
B-207 a456.cc14.3232  online         -8.1   -7.7   30.9   2.20   45.7   -0.2   36.6   0.00     2    4    5  0d23h
B-208 -               vacant - no CM provisioned
B-301 90aa.c363.78e1  online         -6.6   -5.8   31.2   1.95   45.2    0.2   36.3   0.01     2    8    2  3d09h
B-302 a456.cc1e.323e  offline          --     --     --     --     --     --     --     --     0    0    0  --
B-303 5c22.da58.f451  online         -6.9   -6.9   30.8   2.22   45.0   -0.1   35.7   0.02     4    3    3  2d14h
B-304 90aa.c3a2.9e6d  online         -7.2   -6.7   31.0   2.10   45.3    0.0   36.5   0.00     2    7    4  3d03h
B-305 5c22.dae7.798b  online         -7.7   -7.4   31.0   2.09   45.4   -0.1   36.3   0.00     3    9    5  1d19h
B-306 a456.cc50.b2fc  online         -8.3   -7.8   30.8   2.17   45.2   -0.3   36.1   0.00     5    8    2  2d03h
B-307 90aa.c3a4.1c8b  online         -9.4   -8.6   30.0   2.92   45.5    0.2   35.8   0.01     2    7    4  0d09h
B-308 90aa.c34c.1374  online         -9.2   -9.2   30.5   2.46   45.6   -0.2   35.8   0.01     4    8    2  4d15h

--- BLDG C -------------------------------------------------------------------------------------------------------
UNIT  MAC             STATE          DSLO   DSHI  DSSNR   DFEC   USTX   USRX  USSNR   UFEC  FLAP   T3   T4  UPTIME
C-101 90aa.c3fc.e1cc  online          3.7    4.6   39.2   0.01   40.9   -0.2   23.8   6.09     1   23    0  54d16h
C-102 5c22.daa2.0bc7  online          2.7    3.7   39.2   0.00   40.9   -0.2   23.0   5.41     1   19    0  21d15h
C-103 90aa.c3c6.a96b  online          2.8    3.7   39.3   0.00   40.8    0.1   23.0   5.85     3   19    0  56d08h
C-104 90aa.c3da.22e9  online          1.9    3.0   39.1   0.00   41.0   -0.2   23.7   7.08     0   15    0  77d14h
C-105 5c22.da28.d5ca  online          1.6    2.5   39.5   0.00   41.4   -0.2   23.9   4.07     3   27    0  74d03h
C-106 90aa.c3d6.2ac1  online          1.6    2.1   39.1   0.00   41.4    0.0   24.0   7.23     4   10    0  45d14h
C-107 5c22.da96.e504  online          0.8    1.0   39.4   0.00   41.4    0.2   21.8   3.99     4   22    0  33d22h
C-108 90aa.c372.d012  online          0.8    0.7   39.3   0.00   41.5   -0.1   21.2   4.70     1   18    0  44d03h
C-201 5c22.da52.2dcd  online          3.2    4.0   39.1   0.00   41.2   -0.1   21.2   4.48     1   30    0  47d23h
C-202 a456.cc09.59a2  online          2.9    3.8   39.1   0.00   41.1    0.2   22.8   6.96     0   29    0  56d04h
C-203 90aa.c3e1.04f4  online          2.4    3.4   39.1   0.00   41.4    0.0   21.2   5.53     0    9    0  78d04h
C-204 a456.ccf1.174f  online          1.6    2.2   38.9   0.00   41.0   -0.2   22.4   6.29     2   19    0  28d21h
C-205 a456.cc42.0b50  online          1.4    2.1   38.9   0.00   41.3    0.3   23.6   6.82     1   11    0  35d13h
C-206 5c22.da8a.90dc  init(r1)         --     --     --     --     --     --     --     --     0 1290    0  --
C-207 90aa.c3e8.d197  online          0.6    1.1   39.3   0.00   41.3    0.3   21.3   4.29     2   29    0  66d19h
C-208 5c22.da8d.a30e  online          0.2    0.4   39.2   0.00   41.4    0.1   22.4   6.74     3   11    0  23d13h
C-301 -               vacant - no CM provisioned
C-302 a456.cc05.9499  online          2.6    3.0   39.1   0.00   41.4    0.2   24.1   3.98     2   10    0  39d12h
C-303 90aa.c34c.cdde  online          1.8    2.1   39.4   0.01   41.2   -0.1   23.7   7.21     0   27    0  38d19h
C-304 5c22.da89.b85d  init(r1)         --     --     --     --     --     --     --     --     0 1377    0  --
C-305 90aa.c396.114c  online(pt)    -11.7  -11.5   34.3   0.22   51.0*  -2.1   23.1   6.30     7   68    0  0d21h
C-306 5c22.daff.0e60  online          0.6    1.1   39.3   0.00   41.7    0.0   22.4   4.12     1   22    0  45d03h
C-307 a456.cc73.d252  online          0.5    0.5   39.0   0.00   41.6    0.2   22.6   5.50     4   19    0  52d19h
C-308 90aa.c367.7d54  online         -0.3   -0.3   39.1   0.00   42.1    0.3   21.1   7.11     0   10    0  45d16h

72 units / 67 provisioned / 64 online / 3 not online      (pt) = partial US service
end of poll
```

## SCL\_tickets\_2026-04-21.csv

[Open the file](inputs/SCL_tickets_2026-04-21.csv) · CSV table, 3 KB

| Ticket | Opened | Property | Unit | Service | Customer\_Report | CSR\_Notes | Status | Close\_Code | Access |
|---|---|---|---|---|---|---|---|---|---|
| 41877 | 2026-03-30 18:12 | SCL | A-306 | INTERNET | Slow internet, speed test 60 on a 500 plan | Rebooted gateway, cust says better | CLOSED | Reset - OK |   |
| 41902 | 2026-04-02 20:40 | SCL | A-301 | VIDEO | Upper HD channels say "one moment please" | Refresh sent to box | CLOSED | Refresh - OK |   |
| 41926 | 2026-04-06 09:05 | SCL | B-106 | VOICE | No dial tone | Phone was plugged in wrong jack | CLOSED | Cust ed |   |
| 41958 | 2026-04-08 19:31 | SCL | A-304 | INTERNET | Internet slow nights and days. Missing most HD channels above the 600s | Reset gateway, no change | OPEN |   | Anytime |
| 41963 | 2026-04-09 08:47 | SCL | A-308 | VIDEO | Lots of channels gone, the ones left are fine. Internet crawling | 2 boxes both the same | OPEN |   | Anytime after 10 |
| 41971 | 2026-04-10 17:20 | SCL | A-301 | VIDEO | HD channels missing again, see 41902 | Refresh x2, no help | OPEN |   | Call first |
| 41974 | 2026-04-11 11:02 | SCL | C-207 | INTERNET | Uploads fail, video calls freeze on the other end. Downloads OK | Reset, no change | OPEN |   | Works from home, M-F |
| 41980 | 2026-04-12 13:38 | SCL | A-105 | INTERNET | Internet drops a few times a day since they moved the TV. TV OK most of the time | Cust added "a splitter" when moving furniture | OPEN |   | Mornings |
| 41982 | 2026-04-13 07:55 | SCL | B-203 | VIDEO | All channels tiling, every box | Started overnight | OPEN |   | Anytime |
| 41983 | 2026-04-13 08:20 | SCL | B-306 | VIDEO | Picture breaking up all channels, internet slow | Says neighbor has it too | OPEN |   | Anytime |
| 41985 | 2026-04-13 10:44 | SCL | B-102 | INTERNET | Slow and dropping. TV tiling |   | OPEN |   | After 1 pm |
| 41986 | 2026-04-13 12:15 | SCL | C-102 | VOICE | Callers say she cuts in and out, she hears them fine |   | OPEN |   | Anytime |
| 41988 | 2026-04-13 16:09 | SCL | B-304 | VIDEO | Tiling on everything |   | OPEN |   | Anytime |
| 41990 | 2026-04-13 18:51 | SCL | B-104 | INTERNET | Gateway will not stay online. TV had trouble before this week too, now no picture | First call was a chat 4/3, no ticket made | OPEN |   | Anytime |
| 41991 | 2026-04-14 08:03 | SCL | B-203 | INTERNET | Calling back, now internet dropping as well. See 41982 | Dup unit | OPEN |   | Anytime |
| 41993 | 2026-04-14 09:26 | SCL | C-206 | ALL SERVICES | No internet, no TV | Gateway light blinking. Box says no signal | OPEN |   | Anytime |
| 41995 | 2026-04-14 11:40 | SCL | A-208 | VIDEO | Some channels tile bad, others perfect. Internet drops some | Worse some days than others | OPEN |   | After 9 |
| 41996 | 2026-04-14 14:18 | SCL | B-302 | ALL SERVICES | Nothing works. Went out Friday 4/10, was away for weekend | Apt maint hung kitchen cabinets 4/10 | OPEN |   | Works nights - not before 10 am |
| 41999 | 2026-04-14 17:33 | SCL | C-307 | INTERNET | Work VPN drops, camera uploads stuck | Reset x2 | OPEN |   | Anytime |
| 42001 | 2026-04-15 08:12 | SCL | C-304 | INTERNET | No internet since Monday. TV is great | Put in something from the store to boost the TV | OPEN |   | Anytime |
| 42004 | 2026-04-15 12:50 | SCL | A-203 | INTERNET | Gateway restarts by itself all day, all lights go out and come back | TV OK | OPEN |   | Home until noon |
| 42006 | 2026-04-15 15:27 | SCL | A-204 | INTERNET | Wi-Fi bad in back bedroom. OK in living room | Wants a tech | OPEN |   | Dog - call 30 min ahead |
| 42007 | 2026-04-15 16:02 | SCL | B-207 | VIDEO | Tiling all channels |   | OPEN |   | Anytime |
| 42010 | 2026-04-15 19:14 | SCL | A-306 | INTERNET | Slow again, and losing HD channels. See 41877 |   | OPEN |   | Evenings OK too |
| 42013 | 2026-04-16 07:49 | SCL | C-107 | VOICE | Voice breaks up for people she calls. Uploads slow |   | OPEN |   | Anytime |

## Stock\_and\_job\_codes.xlsx

[Open the file](inputs/Stock_and_job_codes.xlsx) · Excel workbook, 8 KB

**Sheet: Warehouse stock**

| Warehouse stock - inside plant and customer premises     count 4/20/2026  D. Warren |   |   |   |   |
|---|---|---|---|---|
| Part no. | Description | Unit | On hand | Bin |
| CBL-0611R | RG-6 tri-shield, CMR riser rated, 1000 ft box | box | 11 | A1 |
| CBL-0621F | RG-6 tri-shield, flooded, direct burial, 1000 ft reel | reel | 3 | A1 |
| CBL-1111R | RG-11 tri-shield, CMR riser rated, cut to length | ft | 640 | A2 |
| CBL-1121F | RG-11 tri-shield, flooded, direct burial, cut to length | ft | 1150 | A2 |
| CON-06C | F connector, compression, RG-6 tri-shield | ea | 420 | B1 |
| CON-11C | F connector, compression, RG-11 | ea | 36 | B1 |
| CON-F81 | F-81 barrel, 3 GHz | ea | 85 | B2 |
| CON-T75 | 75 ohm terminator, F male | ea | 140 | B2 |
| CON-GBL | Ground block, single, 3 GHz | ea | 40 | B2 |
| WPL-1F | Wall plate, single F, with 3 GHz F-81, white | ea | 32 | B3 |
| JMP-06-03 | Jumper, RG-6, 3 ft | ea | 60 | B3 |
| JMP-06-06 | Jumper, RG-6, 6 ft | ea | 48 | B3 |
| SPL-2 | Splitter, 2-way, 5-1002 MHz | ea | 44 | C1 |
| SPL-3B | Splitter, 3-way balanced, 5-1002 MHz | ea | 12 | C1 |
| SPL-4 | Splitter, 4-way, 5-1002 MHz | ea | 19 | C1 |
| TAP-8-20 | MDU tap, 8-port, 20 dB, 5-1002 MHz | ea | 3 | C2 |
| TAP-8-23 | MDU tap, 8-port, 23 dB, 5-1002 MHz | ea | 4 | C2 |
| TAP-8-26 | MDU tap, 8-port, 26 dB, 5-1002 MHz | ea | 2 | C2 |
| AMP-MB36 | MDU amp MB-36, complete, 42/54 split | ea | 1 | D1 |
| AMP-MB36-PS | Power supply module for MB-36, 24 VDC | ea | 2 | D1 |
| AMP-PAD-K | Pad and EQ kit for MB-36 | kit | 2 | D1 |
| GWY-31 | Gateway, DOCSIS 3.1, with adapter | ea | 17 | E1 |
| GWY-31-PA | Adapter for GWY-31, 12 VDC 3 A | ea | 9 | E1 |
| WFX-6 | Wi-Fi extender, pairs with GWY-31 | ea | 14 | E1 |
| STB-HD4 | Set-top box, HD | ea | 22 | E2 |
| FS-PUT | Firestop putty, intumescent, 1 lb stick | ea | 10 | F1 |
| LBL-CBL | Cable labels, wrap, sheet of 48 | sheet | 25 | F1 |
| MSC-CLP | Cable clips, RG-6, bag of 100 | bag | 13 | F1 |

**Sheet: Job codes**

| Job codes - MDU and premises     rev. Jan 2026 |   |   |   |   |
|---|---|---|---|---|
| Code | Job | Techs | Minutes | Includes |
| GEN-01 | Property check-in and setup | 2 | 30 | Once per property per day, all techs |
| PRM-10 | Replace F connector, one end | 1 | 20 | Level check after |
| PRM-12 | Replace wall plate or barrel | 1 | 20 | Level check after |
| PRM-14 | Replace splitter or remove customer device | 1 | 25 | New jumpers, level check, modem back online |
| PRM-16 | Disconnect and terminate unused outlet leg | 1 | 20 | Leakage recheck |
| PRM-20 | Replace gateway or adapter | 1 | 25 | Modem back online |
| PRM-24 | Wi-Fi: move gateway or add extender | 1 | 40 | Signal check each room |
| PRM-30 | Replace home run, to 150 ft | 2 | 120 | Cable, both connectors, wall plate, label |
| MDU-40 | Replace MDU tap | 1 | 45 | All ports moved and level checked |
| MDU-44 | Replace riser, one leg | 2 | 90 | Cable, both connectors, firestop at floor sleeves |
| MDU-50 | Replace amp power supply or amp | 1 | 45 | B+ and ripple check |
| MDU-52 | Balance amp, forward and return | 1 | 45 | To print levels |
| MDU-60 | Closeout, per building | 1 | 20 | Repoll modems, spot check, pick up |
