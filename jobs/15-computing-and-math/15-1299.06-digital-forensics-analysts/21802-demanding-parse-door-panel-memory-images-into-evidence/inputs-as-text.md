# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## APX-8\_Event\_Memory\_Reference\_40-0881-03\_RevC.pdf

[Open the file](inputs/APX-8_Event_Memory_Reference_40-0881-03_RevC.pdf) · PDF, 9 KB

```
--- page 1 of 3 ---
Ardmere Controls 40-0881-03 Rev C
Page 1
APX-8 Door Controller
Event Memory Technical Reference
Document 40-0881-03, Revision C. Applies to firmware 4.0 to 4.2. Ardmere Controls, Inc. For trained service
personnel.
1. Scope
This reference describes how the APX-8 holds events on board, how an event memory image is read over the
service port, and how each record is laid out. Programming of access rights, schedules and holidays is covered in
40-0880. Records written by later firmware are described in the release bulletin for that firmware.
2. Event memory
Event memory is a ring of 20,480 slots of 32 bytes in non-volatile memory. Each new event goes into the slot at the
write index, and the index then moves on by one. When the last slot has been used the index returns to 0, the
wrapped flag is set, and the oldest events are overwritten.
Every event takes the next sequence number, a 16-bit count that runs from 0 to 65535 and then starts again from
0. The count is kept through loss of power and through a firmware load.
Clearing. The CLEAR EVENTS command sets the write index to 0 and resets the wrapped flag, then writes an
EVENT MEMORY CLEARED event as the first new record. It does not erase the slots. Earlier contents stay in
place until they are overwritten.
3. Reading an image
The service tool reads the 512-byte header, then slots 0 to 20479 in order. At 115,200 baud the slots take about 64
seconds (320 slots per second). The controller stays in service and goes on recording while it is read. The image
file is the header followed by the slots exactly as held in memory. Header numbers are most significant byte first.
Offset
Length
Content
0
8
"APX8EVT" and a zero byte
8
2
Image format, 1
10
16
Controller serial number, ASCII, zero filled
26
8
Firmware running when the image was read, ASCII, zero filled
34
4
Number of slots
38
2
Record length in bytes
40
4
Write index: the next slot to be written when the header was read
44
1
Wrapped flag, 1 if the ring has wrapped since it was last cleared
45
1
Not used
46
7
Controller clock when the header was read, BCD YYYYMMDDhhmmss
53
457
Not used, zero
510
2
Check value over bytes 0 to 509

--- page 2 of 3 ---
Ardmere Controls 40-0881-03 Rev C
Page 2
4. Record layout, firmware 4.x
Numbers are most significant byte first.
Offset
Length
Field
Content
0
1
Mark
A4 hex
1
1
Event code
See section 5
2
2
Sequence
Sequence number
4
7
Time
Controller clock when the event was recorded, BCD YYYYMMDDhhmmss
11
1
Reader
Reader port 0 to 7. Port 0 is terminal block RDR 1. FF hex if no reader is involved
12
1
Door
Door 0 to 7. Door 0 is relay K1. FF hex if no door is involved
13
1
Bit count
Number of bits received from the reader
14
8
Card data
Bits as received, right-justified, zero filled on the left. The first bit received is the
most significant
22
7
Auxiliary
TIME SET: the clock reading just before it was set, BCD. Other events: first byte as
shown in section 5, rest zero
29
1
Not used
Zero
30
2
Check value
CRC-16, CCITT polynomial 1021 hex, over bytes 0 to 29
Card data is never interpreted in event memory. Facility codes and card numbers are worked out by the host from
the card format.
Example 1, an access event:
A4 20 07 26 20 21 09 14 16 05 42 02 01 1A 00 00
00 00 02 18 22 77 00 00 00 00 00 00 00 00 CB 94
Example 2, a clock setting:
A4 05 07 6E 20 21 09 15 01 00 00 FF FF 00 00 00
00 00 00 00 00 00 20 21 09 15 00 59 58 00 F6 EC
5. Event codes
Code (hex)
Event
Notes
01
CONTROLLER START
First record after a start. Auxiliary 1: restart by command.
Auxiliary 2: supply restored
02
DOOR STATUS AT START
One per configured door, straight after CONTROLLER START.
Auxiliary 0: door contact closed. Auxiliary 1: open
05
TIME SET
Recorded after the clock has been set, so the record time is the
new setting
07 / 08
HOST LINK LOST / HOST LINK
RESTORED
0A / 0B
AC FAIL / AC RESTORE
Within one second of the change in supply
0C
STANDBY BATTERY LOW
From the fortnightly load test
0E
CLOCK CELL LOW
0F
EVENT MEMORY CLEARED
10
FIRMWARE LOADED
20
ACCESS GRANTED
The controller accepted the badge and released the lock.
Recorded at the decision
21
DENIED, BADGE NOT ON FILE
22
DENIED, NOT VALID FOR THIS DOOR

--- page 3 of 3 ---
Ardmere Controls 40-0881-03 Rev C
Page 3
Code (hex)
Event
Notes
23
DENIED, OUTSIDE SCHEDULE
24
DENIED, CARD FORMAT
Bit count not enrolled, or parity incorrect for the enrolled format
30
DOOR OPENED
Door contact changed to open
31
DOOR CLOSED
Door contact changed to closed
33
DOOR HELD OPEN
Open longer than 30 seconds
38
REQUEST TO EXIT
Push-button or motion sensor on the inside. No badge is involved
The lock is released for 5 seconds after ACCESS GRANTED. If the door is not opened in that time it locks again
and no further event is written.
6. Clock
The controller keeps time from a 32.768 kHz crystal without temperature compensation. It holds no time zone and
no daylight saving rule. It carries whatever time the host gives it.
The host sends its own local time to each controller every night at 01:00 by the host clock, and again whenever a
lost link is restored. Every setting is recorded as TIME SET. Between settings the controller runs on its own crystal.
A CR2032 cell keeps the clock running when the controller has no supply. If the cell is exhausted, the clock begins
again at 2000-01-01 00:00:00 at the moment the supply returns and counts on from there until it is next set.
7. Supply and standby
On AC failure the controller runs from a 12 V 7 Ah standby battery, for about 6 hours if the battery is in good order.
With no usable battery the controller stops when the AC supply fails. When the supply returns it starts in about 10
seconds and then writes CONTROLLER START. Locks, readers and contacts are not monitored while the
controller is stopped.
8. Reader terminals
Terminal
Reader lead
Signal
1
Red
+12 V DC
2
Black
0 V
3
Green
Data 0
4
White
Data 1
5
Brown
LED
6
Yellow
Beeper
```

## APX\_Firmware\_5.1\_Release\_Bulletin.txt

[Open the file](inputs/APX_Firmware_5.1_Release_Bulletin.txt) · text, 2 KB

```
ARDMERE CONTROLS, INC.                         RELEASE BULLETIN RB-5.1
APX-8 door controller                          Firmware 5.1.3
Hardware 10 only. Hardware 09 controllers stay on 4.2.7.
----------------------------------------------------------------------

HOW TO LOAD
  Load from the service port or from the host. The controller restarts
  when the load is complete and is off line for under a minute. Event
  memory is kept. Records already in memory are not converted.

WHAT IS NEW
  SR-1102  Web service page removed.
  SR-1139  Anti-passback reset by schedule.
  SR-1151  Lock output can be set from 1 to 60 seconds (default still 5).
  SR-1184  Reader and door numbers in event records now match the
           numbers printed on the board (RDR 1 to 8, K1 to K8). 0 means
           none.
  SR-1190  Event records moved to the 5.x layout below.
  SR-1207  Fortnightly battery test no longer sounds the beeper.

5.x EVENT RECORD (32 bytes, numbers least significant byte first)
  Offset  Length  Field
  0       1       Mark, A5 hex
  1       1       Event code, unchanged from 40-0881-03
  2       2       Sequence
  4       4       Time: controller clock as whole seconds counted from
                  1970-01-01 00:00:00 on that clock
  8       1       Reader
  9       1       Door
  10      1       Bit count
  11      8       Card data as received. First bit received is the top
                  bit of byte 11. Zero filled after the last bit
  19      4       Auxiliary. TIME SET: clock reading before the setting,
                  as for Time. Other events: value as in 40-0881-03
  23      7       Not used
  30      2       Check value, same calculation as before

  The image header is unchanged.

FIXED
  SR-1166  Door held open could be reported twice on K7 and K8.
  SR-1173  Host link LED stayed on after link lost.

KNOWN LIMITS
  SR-1211  Service page text not translated (French, Spanish).
```

## Badge\_Register\_2026-07-06.csv

[Open the file](inputs/Badge_Register_2026-07-06.csv) · CSV table, 35 KB

| register\_no | card\_format | facility\_or\_company | card\_no | holder\_ref | holder\_type | issued | returned | entered\_by | remarks |
|---|---|---|---|---|---|---|---|---|---|
| 3000 | Corporate 1000 35-bit | 2214 | 20142 | RV-0296 | Contractor | 2022-03-03 08:50 |   | T. Wheeler |   |
| 3001 | H10301 26-bit | 47 | 20078 | RC-1690 | Employee | 2022-03-03 10:40 | 2026-01-08 12:55 | T. Wheeler |   |
| 3002 | H10301 26-bit | 112 | 20083 | RD-0434 | Driver | 2022-03-08 13:55 |   | T. Wheeler |   |
| 3003 | H10301 26-bit | 47 | 20167 | RC-1274 | Employee | 2022-03-14 15:10 |   | T. Wheeler |   |
| 3004 | H10301 26-bit | 47 | 20146 | RC-1440 | Employee | 2022-03-21 11:45 |   | T. Wheeler |   |
| 3005 | H10301 26-bit | 47 | 20281 | RC-1056 | Employee | 2022-04-12 10:05 |   | T. Wheeler |   |
| 3006 | H10301 26-bit | 47 | 20025 | RC-1473 | Employee | 2022-04-14 15:05 |   | T. Wheeler |   |
| 3007 | Corporate 1000 35-bit | 2214 | 20112 | RV-0265 | Contractor | 2022-04-15 16:00 | 2026-01-12 10:20 | T. Wheeler |   |
| 3008 | H10301 26-bit | 47 | 20134 | RC-1062 | Employee | 2022-04-20 10:25 |   | T. Wheeler |   |
| 3009 | H10301 26-bit | 47 | 20336 | RC-1597 | Employee | 2022-04-21 08:10 |   | T. Wheeler |   |
| 3010 | H10301 26-bit | 47 | 20347 | RC-1812 | Employee | 2022-04-25 11:50 |   | T. Wheeler |   |
| 3011 | H10301 26-bit | 47 | 20132 | RC-1425 | Employee | 2022-04-26 10:55 |   | T. Wheeler |   |
| 3012 | H10301 26-bit | 47 | 20031 | RC-1283 | Employee | 2022-05-03 11:15 |   | T. Wheeler |   |
| 3013 | H10301 26-bit | 112 | 20125 | RD-0474 | Driver | 2022-05-04 11:55 |   | T. Wheeler |   |
| 3014 | H10301 26-bit | 47 | 20127 | RC-1835 | Employee | 2022-05-04 13:40 |   | T. Wheeler |   |
| 3015 | H10301 26-bit | 47 | 20129 | RC-1509 | Employee | 2022-05-04 13:40 |   | T. Wheeler |   |
| 3016 | H10301 26-bit | 47 | 20352 | RC-1252 | Employee | 2022-05-05 15:40 |   | T. Wheeler |   |
| 3017 | Corporate 1000 35-bit | 2214 | 20166 | RV-0343 | Contractor | 2022-05-09 15:25 |   | T. Wheeler |   |
| 3018 | H10301 26-bit | 47 | 20277 | RC-1559 | Employee | 2022-05-16 08:05 |   | T. Wheeler |   |
| 3019 | H10301 26-bit | 112 | 20043 | RD-0465 | Driver | 2022-05-16 09:40 |   | T. Wheeler |   |
| 3020 | H10301 26-bit | 47 | 20290 | RC-1764 | Employee | 2022-05-16 12:20 |   | T. Wheeler |   |
| 3021 | H10301 26-bit | 47 | 20299 | RC-1510 | Employee | 2022-05-18 14:05 |   | T. Wheeler |   |
| 3022 | H10301 26-bit | 47 | 20009 | RC-1669 | Employee | 2022-05-23 11:05 | 2026-05-14 11:05 | T. Wheeler |   |
| 3023 | H10301 26-bit | 47 | 20208 | RC-1974 | Employee | 2022-05-23 13:00 |   | T. Wheeler |   |
| 3024 | H10301 26-bit | 47 | 20288 | RC-1735 | Employee | 2022-05-23 13:50 |   | T. Wheeler |   |
| 3025 | H10301 26-bit | 47 | 20358 | RC-1075 | Employee | 2022-05-30 10:55 |   | T. Wheeler |   |
| 3026 | H10301 26-bit | 47 | 20151 | RC-1065 | Employee | 2022-05-31 14:15 |   | T. Wheeler |   |
| 3027 | H10301 26-bit | 47 | 20185 | RC-1679 | Employee | 2022-06-02 11:50 |   | T. Wheeler |   |
| 3028 | H10301 26-bit | 47 | 20207 | RC-1328 | Employee | 2022-06-03 14:20 | 2026-04-14 13:20 | T. Wheeler |   |
| 3029 | H10301 26-bit | 47 | 20265 | RC-1752 | Employee | 2022-06-10 08:50 |   | T. Wheeler |   |
| 3030 | H10301 26-bit | 112 | 20064 | RD-0638 | Driver | 2022-06-10 16:10 |   | T. Wheeler |   |
| 3031 | H10301 26-bit | 112 | 20061 | RD-0481 | Driver | 2022-06-13 11:55 | 2025-12-19 12:50 | T. Wheeler |   |
| 3032 | H10301 26-bit | 47 | 20334 | RC-1677 | Employee | 2022-06-13 12:10 |   | T. Wheeler |   |
| 3033 | H10301 26-bit | 47 | 20135 | RC-1660 | Employee | 2022-06-17 09:00 |   | T. Wheeler |   |
| 3034 | H10301 26-bit | 47 | 20032 | RC-1791 | Employee | 2022-06-20 15:20 |   | T. Wheeler |   |
| 3035 | H10301 26-bit | 47 | 20196 | RC-1763 | Employee | 2022-06-21 09:40 |   | T. Wheeler |   |
| 3036 | H10301 26-bit | 47 | 20361 | RC-1262 | Employee | 2022-06-27 12:15 |   | T. Wheeler |   |
| 3037 | H10301 26-bit | 47 | 20332 | RC-1209 | Employee | 2022-06-27 14:50 |   | T. Wheeler |   |
| 3038 | H10301 26-bit | 112 | 20053 | RD-0549 | Driver | 2022-07-06 16:25 | 2026-02-23 15:00 | T. Wheeler |   |
| 3039 | H10301 26-bit | 47 | 20195 | RC-1736 | Employee | 2022-07-11 15:25 |   | T. Wheeler |   |
| 3040 | H10301 26-bit | 47 | 20162 | RC-1030 | Employee | 2022-07-18 14:30 |   | T. Wheeler |   |
| 3041 | Corporate 1000 35-bit | 2214 | 20171 | RV-0344 | Contractor | 2022-07-25 09:30 |   | T. Wheeler |   |
| 3042 | H10301 26-bit | 112 | 20063 | RD-0572 | Driver | 2022-07-25 16:55 |   | T. Wheeler |   |
| 3043 | H10301 26-bit | 47 | 20139 | RC-1837 | Employee | 2022-07-27 14:45 |   | T. Wheeler |   |
| 3044 | H10301 26-bit | 112 | 20122 | RD-0605 | Driver | 2022-07-29 12:55 |   | T. Wheeler |   |
| 3045 | H10301 26-bit | 47 | 20022 | RC-1501 | Employee | 2022-08-01 09:45 | 2026-01-28 09:30 | T. Wheeler |   |
| 3046 | Corporate 1000 35-bit | 2214 | 20119 | RV-0310 | Contractor | 2022-08-01 10:35 |   | T. Wheeler |   |
| 3047 | H10301 26-bit | 112 | 20065 | RD-0641 | Driver | 2022-08-01 11:20 |   | T. Wheeler |   |
| 3048 | H10301 26-bit | 47 | 20183 | RC-1810 | Employee | 2022-08-01 16:40 |   | T. Wheeler |   |
| 3049 | H10301 26-bit | 112 | 20148 | RD-0614 | Driver | 2022-08-10 16:40 |   | T. Wheeler |   |
| 3050 | Corporate 1000 35-bit | 2214 | 20120 | RV-0288 | Contractor | 2022-08-11 09:40 |   | T. Wheeler |   |
| 3051 | H10301 26-bit | 47 | 20084 | RC-1181 | Employee | 2022-08-12 10:35 |   | T. Wheeler |   |
| 3052 | Corporate 1000 35-bit | 2214 | 20131 | RV-0346 | Contractor | 2022-08-18 09:10 |   | T. Wheeler |   |
| 3053 | H10301 26-bit | 47 | 20165 | RC-1446 | Employee | 2022-08-18 10:50 |   | T. Wheeler |   |
| 3054 | H10301 26-bit | 47 | 20045 | RC-1887 | Employee | 2022-08-22 15:20 |   | T. Wheeler |   |
| 3055 | H10301 26-bit | 47 | 20247 | RC-1469 | Employee | 2022-08-22 15:45 |   | T. Wheeler |   |
| 3056 | H10301 26-bit | 47 | 20221 | RC-1532 | Employee | 2022-08-29 16:50 | 2026-01-26 09:00 | T. Wheeler |   |
| 3057 | H10301 26-bit | 47 | 20294 | RC-1769 | Employee | 2022-08-31 13:30 |   | T. Wheeler |   |
| 3058 | H10301 26-bit | 47 | 20120 | RC-1489 | Employee | 2022-09-01 11:05 |   | T. Wheeler |   |

… (377 more rows in the original file)

## Daily\_Access\_Summary\_2026-06-16.pdf

[Open the file](inputs/Daily_Access_Summary_2026-06-16.pdf) · PDF, 4 KB

```
RCCS-ACS01 scheduled report DAS-01
Page 1
Daily Access Summary
Reserved Channel Cold Storage, Drydock Avenue terminal
Day reported: Tuesday 16 June 2026, 00:00:00 to 23:59:59
Printed by RCCS-ACS01, 17 June 2026 02:00. Sent to: L. Howell, T. Wheeler
Badge reads by reader
Panel
Reader
Granted
Denied, not on
file
Denied, not
valid
Denied,
schedule
Denied,
format
Badge
reads
P01
G-1 IN
37
0
0
0
2
39
P01
G-1 OUT
38
0
1
0
1
40
P01
G-2 IN
47
0
0
0
0
47
P01
G-2 OUT
45
1
0
0
2
48
P01
L-1 IN
23
0
0
0
0
23
P01
L-2 IN
11
0
1
0
0
12
P02
D-01 IN
61
1
0
0
1
63
P02
D-02 IN
73
0
2
0
1
76
P02
D-03 IN
58
0
0
0
1
59
P02
D-04 IN
33
0
1
0
2
36
P02
D-05 IN
34
1
0
0
0
35
P02
D-06 IN
33
1
2
0
0
36
P02
T-1 IN
80
0
0
0
2
82
P02
T-1 OUT
79
0
2
0
3
84
P03
C-1 IN
3
0
0
0
1
4
P03
C-1 OUT
9
0
0
0
1
10
P03
C-2 IN
3
0
0
0
0
3
P03
C-2 OUT
8
0
0
0
0
8
P03
F-1 IN
2
0
0
0
0
2
P03
F-2 IN
4
0
0
0
0
4
P04
O-1 IN
44
0
1
0
2
47
P04
O-2 IN
12
0
0
0
1
13
P04
O-3 IN
9
1
1
0
0
11
P04
M-1 IN
5
0
0
0
1
6
P04
M-2 IN
6
0
0
0
0
6
All
757
5
11
0
21
794
Other events by panel
Panel
Door opened
Request to exit
Held open
All events
Different badges granted
P01
181
2
0
574
139
P02
425
5
3
1330
177
P03
29
0
0
90
24
P04
71
2
1
229
56
```

## Door\_Panel\_and\_Service\_Schedule.xlsx

[Open the file](inputs/Door_Panel_and_Service_Schedule.xlsx) · Excel workbook, 9 KB

**Sheet: Panels**

| Panel | Serial no. | Hardware | Firmware | Cabinet location | Supply | Standby battery fitted | Doors |
|---|---|---|---|---|---|---|---|
| P01 | APX8-10-04417 | 10 | 5.1.3 | Gatehouse, rear wall | Board SB-E, breaker 14 | 2024-03 | G-1, G-2, L-1, L-2 |
| P02 | APX8-10-04418 | 10 | 5.1.3 | Dock office, above lane 3 | Board SB-W, breaker 7 | 2024-03 | D-01 to D-06, T-1 |
| P03 | APX8-09-01263 | 09 | 4.2.7 | Cold store lobby, level 1 | Board SB-E, breaker 14 | Came with unit, not dated | C-1, C-2, F-1, F-2 |
| P04 | APX8-10-04420 | 10 | 5.1.3 | Office building, IT room | Board SB-W, breaker 9 | 2024-04 | O-1, O-2, O-3, M-1, M-2 |

**Sheet: Readers**

| Panel | Terminal | Relay | Door | Description | Reader side |
|---|---|---|---|---|---|
| P01 | RDR 1 | K1 | G-1 | Vehicle gate | IN |
| P01 | RDR 2 | K1 | G-1 | Vehicle gate | OUT |
| P01 | RDR 3 | K2 | G-2 | Pedestrian turnstile | IN |
| P01 | RDR 4 | K2 | G-2 | Pedestrian turnstile | OUT |
| P01 | RDR 5 | K3 | L-1 | Main lobby | IN |
| P01 | RDR 6 | K4 | L-2 | Side entrance | IN |
| P02 | RDR 1 | K1 | D-01 | Dock lane 1 door | IN |
| P02 | RDR 2 | K2 | D-02 | Dock lane 2 door | IN |
| P02 | RDR 3 | K3 | D-03 | Dock lane 3 door | IN |
| P02 | RDR 4 | K4 | D-04 | Dock lane 4 door | IN |
| P02 | RDR 5 | K5 | D-05 | Dock lane 5 door | IN |
| P02 | RDR 6 | K6 | D-06 | Dock lane 6 door | IN |
| P02 | RDR 7 | K7 | T-1 | Dock corridor | IN |
| P02 | RDR 8 | K7 | T-1 | Dock corridor | OUT |
| P03 | RDR 1 | K1 | C-1 | Bonded cage, personnel door | IN |
| P03 | RDR 2 | K1 | C-1 | Bonded cage, personnel door | OUT |
| P03 | RDR 3 | K2 | C-2 | Bonded cage, roller door | IN |
| P03 | RDR 4 | K2 | C-2 | Bonded cage, roller door | OUT |
| P03 | RDR 5 | K3 | F-1 | Freezer 1 | IN |
| P03 | RDR 6 | K4 | F-2 | Freezer 2 | IN |
| P04 | RDR 1 | K1 | O-1 | Office stair | IN |
| P04 | RDR 2 | K2 | O-2 | Finance | IN |
| P04 | RDR 3 | K3 | O-3 | IT room | IN |
| P04 | RDR 4 | K4 | M-1 | Plant room | IN |
| P04 | RDR 5 | K5 | M-2 | Ammonia compressor room | IN |

**Sheet: Service history**

| Service history, October 2025 to June 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Times are from the dispatch app on the engineer's phone. |   |   |   |   |   |
| Ticket | Date | Time | Panel | Attended | Work done |
| S-24118 | 2025-10-20 | 11:20 | P03 | B. Powell | P03 failed, cabinet water damage. Fitted reconditioned unit from Ardmere exchange stock, hardware 09. Loaded configuration, cleared event memory 11:20. Unit connected to host. |
| S-24377 | 2025-12-04 | 14:05 | P02 | B. Powell | Lane 5 door contact loose. Refitted magnet. |
| S-24602 | 2026-01-22 | 08:50 | P04 | B. Powell | M-2 reader heater replaced. |
| S-24855 | 2026-03-11 | 09:41 | P03 | B. Powell | P03 off line since weekend. Switch port dead in cold store lobby, moved patch lead to port 11. Back on line 09:41. |
| S-25019 | 2026-04-29 | 13:30 | P01, P02 | B. Powell | Firmware 5.1.3 loaded on both. P04 postponed, finance month end. |
| S-25164 | 2026-05-26 | 10:31 | P04 | B. Powell | Firmware 5.1.3 loaded from service port. Panel restarted 10:31. All doors tested from host. |
| S-25233 | 2026-06-11 | 07:40 | All | B. Powell | Called after short power cut overnight. All panels on line at host. P03 battery weak, quote sent for battery and clock cell. |
| E-0417 | 2026-06-23 | 14:40 | P03 | Site electrician | C-2 outside reader broken by forklift. New reader head fitted from stores, lead remade at panel. Light comes on and beeps at badge. Could not test at host, server down. |

## Event\_Table\_Layout\_v2.docx

[Open the file](inputs/Event_Table_Layout_v2.docx) · Word document, 37 KB

#### Panel event table: file layout

Version 2, 6 July 2026. Prepared by Debra Coleman, Halyard Claims Forensics, for the insurers of Reserved Channel Cold Storage. Agreed with Reserved Channel.

##### General

- CSV files are UTF-8 with a header row, comma separated, columns in the order shown.

- events.csv holds one row for each event the panels recorded at this terminal, over the whole period held in their memories, for all doors. An event found in more than one image is listed once.

- Records that cannot be relied on because the check value fails go in exceptions.csv and not in events.csv.

- events.csv is sorted by panel and then in the order the panel recorded the events.

##### events.csv

| Column      | Content                                                                                                               |
|-------------|-----------------------------------------------------------------------------------------------------------------------|
| panel       | P01 to P04                                                                                                            |
| image_file  | Image the row was read from                                                                                           |
| slot        | Slot number in that image, from 0                                                                                     |
| seq         | Sequence number as recorded                                                                                           |
| panel_clock | Time as recorded by the panel, unaltered, YYYY-MM-DD hh:mm:ss                                                         |
| time_utc    | True time, YYYY-MM-DDThh:mm:ssZ. Blank if none can be supported                                                       |
| time_boston | The same time as local time in Boston, YYYY-MM-DD hh:mm:ss                                                            |
| time_basis  | Short code for how time_utc was arrived at. Codes to be explained in the note                                         |
| tolerance_s | How far time_utc could be from true time, in seconds, plus or minus                                                   |
| event_code  | Two hex digits                                                                                                        |
| event       | Event name                                                                                                            |
| door        | Door as in the schedule, for example F-1                                                                              |
| side        | IN or OUT, for badge reads                                                                                            |
| card_bits   | Number of bits received                                                                                               |
| card_hex    | Card data as recorded, hex, as a number                                                                               |
| badge       | Facility or company code, hyphen, card number, for example 47-20218. Blank if no badge can be read from the card data |
| holder_ref  | Holder of that badge at the time of the event. Blank if none                                                          |
| remarks     | Anything a reader of the row needs to know                                                                            |

##### exceptions.csv

| Column                  | Content                                        |
|-------------------------|------------------------------------------------|
| panel, image_file, slot | As above                                       |
| record_hex              | The 32 bytes as found                          |
| reason                  | Why it is here                                 |
| readable_elsewhere      | Image and slot of a good copy, if there is one |

##### cage_schedule.xlsx

One sheet. One row for each badge read at C-1 or C-2 in the period asked for, in time order: time_boston, time_utc, tolerance_s, door, side, badge, holder_ref, panel decision, whether the door opened on that read, panel sequence number, remarks.

## P01\_APX8-10-04417\_20260701.bin

[Open the file](inputs/P01_APX8-10-04417_20260701.bin) · BIN file, 640 KB

BIN file (640 KB).

## P02\_APX8-10-04418\_20260701.bin

[Open the file](inputs/P02_APX8-10-04418_20260701.bin) · BIN file, 640 KB

BIN file (640 KB).

## P02\_APX8-10-04418\_20260708.bin

[Open the file](inputs/P02_APX8-10-04418_20260708.bin) · BIN file, 640 KB

BIN file (640 KB).

## P03\_APX8-09-01263\_20260701.bin

[Open the file](inputs/P03_APX8-09-01263_20260701.bin) · BIN file, 640 KB

BIN file (640 KB).

## P04\_APX8-10-04420\_20260701.bin

[Open the file](inputs/P04_APX8-10-04420_20260701.bin) · BIN file, 640 KB

BIN file (640 KB).

## Panel\_Image\_Collection\_Record.xlsx

[Open the file](inputs/Panel_Image_Collection_Record.xlsx) · Excel workbook, 6 KB

**Sheet: Images**

| Panel image collection record |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Job CPS-26-03318. Reserved Channel Cold Storage, Drydock Avenue terminal, South Boston |   |   |   |   |   |   |   |   |   |   |
| Read over the service port with Ardmere Service Tool 6.4, read-only profile. Reference clock: collection laptop, set by NTP before and after each visit, within 0.1 s. |   |   |   |   |   |   |   |   |   |   |
| Host server RCCS-ACS01 not available at either visit. Encrypted 19 June 2026, database and backups lost. |   |   |   |   |   |   |   |   |   |   |
| Item | Image file | Panel | Serial no. | Collected by | Witness | Reference clock at header read (EDT) | Panel clock at header read | Image bytes | SHA-256 of image file | Remarks |
| 1 | P01\_APX8-10-04417\_20260701.bin | P01 | APX8-10-04417 | P. McDonald | T. Wheeler | 2026-07-01 09:12:40 | 2026-07-01 09:17:29 | 655872 | 1c98385c4640a3d710bc79a450246efb83171a83de045a790507bd7192a81da5 | Cabinet locked on arrival. AC and battery lights green. |
| 2 | P02\_APX8-10-04418\_20260701.bin | P02 | APX8-10-04418 | P. McDonald | T. Wheeler | 2026-07-01 09:41:18 | 2026-07-01 09:44:47 | 655872 | bd90cda1de27340f11484b8948a86bc77b0230dffb92a8785a03f471896351dc | Cabinet locked. Lanes 2 and 4 working during read. |
| 3 | P02\_APX8-10-04418\_20260708.bin | P02 | APX8-10-04418 | P. McDonald | T. Wheeler | 2026-07-08 14:20:05 | 2026-07-08 14:23:12 | 655872 | f3a87ba0ddc522be6002faaf50bcf29ca40ecf2dcde98a46765561be6a420344 | Second read at request of R. Aguilar (terminal operations). Dock working during read. |
| 4 | P03\_APX8-09-01263\_20260701.bin | P03 | APX8-09-01263 | P. McDonald | T. Wheeler | 2026-07-01 10:26:40 | 2000-01-03 05:55:21 | 655872 | c82eb4c1a9437cce3cbb6b9bb3b41ca13a8795ac1c133cef8d0ef104c1b42595 | Cabinet locked. Keypad display shows January 2000. Battery light off, AC light green. Battery and clock cell left in place. |
| 5 | P04\_APX8-10-04420\_20260701.bin | P04 | APX8-10-04420 | P. McDonald | T. Wheeler | 2026-07-01 11:03:15 | 2026-07-01 11:07:32 | 655872 | 8d2966ec4ba127fcbe01b9425f968ce7c49d7875d98c85d5b9f071ca00fe172d | Cabinet in IT room. No key needed for room, cabinet locked. |
