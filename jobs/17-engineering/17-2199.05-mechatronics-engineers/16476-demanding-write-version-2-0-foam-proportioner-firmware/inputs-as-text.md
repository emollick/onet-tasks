# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CD2\_link.pdf

[Open the file](inputs/CD2_link.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Boxelder Skid & Pump, Inc.   LNK-CD2 rev 1
page 1
CD-2 cab display link
Boxelder Skid & Pump, Inc. LNK-CD2 rev 1 2026-01-14 E. Gibson
Line
RS-485, two wire, half duplex, 19200 baud, 8 data bits, no parity, 1 stop. The proportioner is the master. The display
only speaks when spoken to. It starts its reply 3 ms after the last byte of a good status frame, so the proportioner has
to be off the line and listening by then.
Frame
Byte
Content
0
0xA5
1
N, payload length
2
Type
3 to N+2
Payload, multi-byte values low byte first
N+3, N+4
CRC-16 over bytes 0 to N+2. Polynomial 0xA001 reflected, start value 0xFFFF, low byte first (same as
Modbus)
A gap over 3 ms inside a frame ends it. The display throws away a frame that fails in any way and does not answer.
Type 0x10, status, proportioner to display, N = 24
Offset
Size
Field
Units
0
2
Water flow
0.1 gpm
2
1
Set ratio
0.1 percent
3
1
Delivered ratio
0.01 percent, 255 = 2.55 or more
4
4
Trip water
0.1 gal
8
4
Trip concentrate
mL
12
4
Life water
0.1 gal
16
4
Life concentrate
mL
20
2
Flags
below
22
1
Battery
0.1 V
23
1
Sequence
counts up, rolls over
Flag bit
Name
What the cab sees
0
FOAM_ON
Green lamp
1
LOW_FOAM
Amber lamp, buzzer
2
PUMP_FAULT
Red lamp, buzzer
3
AT_CAPACITY
MAX beside the ratio
4
CYCLING
Pump symbol blinks
5
MEM_DEFAULT
SETUP
6
TOTALS_CHECK
Star beside the life totals
7 to 15
Send as 0
Type 0x20, reply, display to proportioner, N = 3
Offset
Size
Field
0
1
Last key pressed: 0x01 FOAM, 0x02 UP, 0x04 DOWN, 0x08 TRIP RESET
1
1
Key counter, goes up by one on each press, rolls over
2
1
Sequence copied from the status frame

--- page 2 of 2 ---
Boxelder Skid & Pump, Inc.   LNK-CD2 rev 1
page 2
Every reply carries the last key and its counter, again and again, until another key is pressed. Act on a key once, when
the counter changes. The display keeps its counter when the proportioner restarts, so the first reply after a restart is
history and not a key press.
Examples
status A5 18 10 A9 01 05 31 1D 10 00 00 2E 18 00 00 48 95 1C 00 30 56 2B 00 01 00 89 07 20 34
reply A5 03 20 02 09 07 B1 7C
```

## FP6\_service\_log.xlsx

[Open the file](inputs/FP6_service_log.xlsx) · Excel workbook, 13 KB

**Sheet: Service log**

| SR | Date | Unit | Customer | Tag | Complaint | Found / done | Status |
|---|---|---|---|---|---|---|---|
| SR-2382 | 2025-03-08 | 070 | Elk Prairie VFD | HW | Concentrate leaking at pump head | Seal kit 1140-21 fitted. BP | Closed |
| SR-2383 | 2025-03-13 | 102 | White Butte Rural Fire | USER | Foam too dry for mop-up | Wrong nozzle. BP | Closed |
| SR-2384 | 2025-03-23 | 091 | Wall Creek Rural Fire | HW | No flow reading | Grass wound round the paddlewheel. BP | Closed |
| SR-2387 | 2025-03-30 | 096 | Elk Prairie VFD | HW | Display dead | Blown 3 A fuse on the ignition feed. BP | Closed |
| SR-2391 | 2025-04-08 | 055 | Antelope Flat Ranch Co-op | HW | Suction hose collapsed | Replaced with wire-wound. BP | Closed |
| SR-2392 | 2025-04-13 | 084 | Wall Creek Rural Fire | HW | Low foam light stays on | Float arm bent, straightened. BP | Closed |
| SR-2396 | 2025-04-25 | 036 | Antelope Flat Ranch Co-op | HW | Controller lid cracked, water in the box | New lid and gasket. Board dried out, works. BP | Closed |
| SR-2400 | 2025-04-30 | 121 | Bear Lodge Contract Fire | HW | Pump noisy | Brushes at 8 mm, replaced. BP | Closed |
| SR-2401 | 2025-05-07 | 126 | Harney View VFD | HW | Buttons stick on CD-1 | Membrane replaced. BP | Closed |
| SR-2402 | 2025-05-17 | 061 | White Butte Rural Fire | HW | Foam comes on weak at first | Air in suction. Moved the pickup off the tank outlet. BP | Closed |
| SR-2403 | 2025-05-25 | 096 | Elk Prairie VFD | HW | Corroded connector J1 | Cut back, new pins, grease. BP | Closed |
| SR-2405 | 2025-06-01 | 133 | Elk Prairie VFD | INST | Paddlewheel in backwards | Turned it round. BP | Closed |
| SR-2406 | 2025-06-03 | 012 | Rimrock Wildland Services | FW | Life water stopped. Reads 524288.0 and has for weeks. Trip water still counts. | Swapped flow sensor, no change. Trip and flow both right. BP | Open |
| SR-2408 | 2025-06-10 | 073 | Sawbuck Fuels Crew | HW | Injection check valve weeping back into tank | Replaced check valve. BP | Closed |
| SR-2411 | 2025-06-17 | 023 | Sawbuck Fuels Crew | FW | Totals are different every morning. Not by a lot, then one day by thousands. | Harness good, battery good. Samuel has the board readback. BP | Open |
| SR-2415 | 2025-06-17 | 015 | Three Forks Fire Contracting | HW | Pump slow in the cold | Concentrate like syrup at 20 degF. Told them to drain it. BP | Closed |
| SR-2417 | 2025-06-24 | 115 | Wall Creek Rural Fire | INST | Tee right behind an elbow, flow jumps about | Moved to straight pipe. BP | Closed |
| SR-2419 | 2025-07-01 | 118 | Rimrock Wildland Services | FW | Cold morning starts: display blanks, foam is off when it comes back. Twice the life total came back as a crazy number. | Cannot make it happen on the shop charger. BP | Open |
| SR-2421 | 2025-07-02 | 015 | Three Forks Fire Contracting | HW | Breaker trips on start | Pinched motor lead on frame. BP | Closed |
| SR-2425 | 2025-07-08 | 107 | Cold Spring Fire Protection District | HW | Tank vent plugged | Cleaned. BP | Closed |
| SR-2427 | 2025-07-09 | 102 | White Butte Rural Fire | FW | At 1.0 percent foam quits dead when the second line opens. Around 85 or 90 gpm. Drop it to 0.5 and foam comes back. | Confirmed on the hydrant: fine at 80, nothing at 95. Pump turns fine by hand switch. BP | Open |
| SR-2428 | 2025-07-16 | 096 | Elk Prairie VFD | FW | Life water reads "ovf" since Tuesday. Was fine when they started the engine, then not. | Cleared with the laptop, lost their count. BP | Open |
| SR-2430 | 2025-07-17 | 042 | Wall Creek Rural Fire | HW | Concentrate leaking at pump head | Seal kit 1140-21 fitted. BP | Closed |
| SR-2431 | 2025-07-22 | 077 | Cold Spring Fire Protection District | FW | Foam is thin doing mop-up with one nozzle. | Jug test at 0.5 set. 3 gpm: 37 % light. 5 gpm: 22 % light. 10 gpm: 9 % light. 30 gpm: 3 % light. New valves in pump, same. BP | Open |
| SR-2432 | 2025-07-27 | 121 | Bear Lodge Contract Fire | HW | Pump will not prime | Dried concentrate in check valves. Soaked and flushed. BP | Closed |
| SR-2436 | 2025-07-29 | 091 | Wall Creek Rural Fire | HW | Pump quit, came back by itself after supper | Motor cut-out opened. Crew was flipping foam on and off every few seconds to stretch a jug. Told them not to. BP | Closed |
| SR-2437 | 2025-08-05 | 055 | Antelope Flat Ranch Co-op | FW | Pump breaker popped. Pushed it back in about four minutes later and the pump ran flat out with one little nozzle open. Foam to the knees. | Ran flat out 15 to 20 s then settled. Did it again in the yard the same way. BP | Open |
| SR-2440 | 2025-08-05 | 112 | Cold Spring Fire Protection District | HW | No flow reading | Grass wound round the paddlewheel. BP | Closed |
| SR-2441 | 2025-08-09 | 069 | Harney View VFD | HW | Display dead | Blown 3 A fuse on the ignition feed. BP | Closed |
| SR-2442 | 2025-08-12 | 031 | Rimrock Wildland Services | FW | Life gal stuck, 524288.0. | Same as 012. BP | Open |
| SR-2446 | 2025-08-17 | 070 | Elk Prairie VFD | HW | Suction hose collapsed | Replaced with wire-wound. BP | Closed |
| SR-2448 | 2025-08-20 | 064 | Harney View VFD | FW | Ran the foam tank dry, never got the low foam light. Display just says NO LINK. | Link is fine all day, drops out when the tank gets low. New cable, no change. New float, no change. BP | Open |
| SR-2449 | 2025-08-26 | 112 | Cold Spring Fire Protection District | HW | Low foam light stays on | Float arm bent, straightened. BP | Closed |
| SR-2453 | 2025-08-27 | 051 | Elk Prairie VFD | HW | Motor burnt | Commutator black, brushes gone. 40-odd starts a minute from a home-made thumb switch. Roger will not cover it. New motor. | Closed |
| SR-2454 | 2025-09-04 | 109 | Cold Spring Fire Protection District | FW | Faint whine from the pump with foam OFF. Smell of warm paint at the controller after a day. | U6 is at 140 degF with foam off. Unplug the pump and whine stops. 102 and 118 do it too if you put your ear to it. BP | Open |
| SR-2457 | 2025-09-05 | 133 | Elk Prairie VFD | HW | Controller lid cracked, water in the box | New lid and gasket. Board dried out, works. BP | Closed |
| SR-2461 | 2025-09-14 | 042 | Wall Creek Rural Fire | INST | Paddlewheel in backwards | Turned it round. BP | Closed |
| SR-2465 | 2025-09-18 | 070 | Elk Prairie VFD | FW | Flow reads high when the engine is revved, up to a third over. Foam goes with it. | Pickup cable is tied to the coil lead. Scope shows a second edge 0.5 to 1.4 ms behind every few real ones. Moved the cable, better not gone. BP | Open |
| SR-2468 | 2025-09-19 | 080 | Sawbuck Fuels Crew | HW | Buttons stick on CD-1 | Membrane replaced. BP | Closed |
| SR-2471 | 2025-09-29 | 119 | Rimrock Wildland Services | HW | Foam comes on weak at first | Air in suction. Moved the pickup off the tank outlet. BP | Closed |
| SR-2472 | 2025-09-30 | 044 | Rimrock Wildland Services | FW | Life water running away. Fill meter says we took on 5,180 gal Tuesday to Friday, FP-6 says 9,390. Trip was right on. | Nothing wrong that I can find. BP | Open |
| SR-2474 | 2025-10-03 | 091 | Wall Creek Rural Fire | HW | Corroded connector J1 | Cut back, new pins, grease. BP | Closed |
| SR-2477 | 2025-10-16 | 128 | Elk Prairie VFD | HW | Mount bolts loose | Thread lock. BP | Closed |
| SR-2479 | 2025-10-20 | 066 | Sawbuck Fuels Crew | HW | Injection check valve weeping back into tank | Replaced check valve. BP | Closed |
| SR-2482 | 2025-10-31 | 036 | Antelope Flat Ranch Co-op | HW | Pump slow in the cold | Concentrate like syrup at 20 degF. Told them to drain it. BP | Closed |
| SR-2484 | 2025-11-08 | 008 | Sawbuck Fuels Crew | HW | Flow reads zero | Sensor plug pulled out by brush. BP | Closed |
| SR-2487 | 2025-11-14 | 133 | Elk Prairie VFD | USER | Foam too dry for mop-up | Wrong nozzle. BP | Closed |
| SR-2488 | 2025-11-23 | 139 | Dry Fork Grazing Assoc. | HW | Tank vent plugged | Cleaned. BP | Closed |
| SR-2490 | 2025-12-02 | 096 | Elk Prairie VFD | HW | Concentrate leaking at pump head | Seal kit 1140-21 fitted. BP | Closed |
| SR-2493 | 2025-12-08 | 055 | Antelope Flat Ranch Co-op | HW | Pump will not prime | Dried concentrate in check valves. Soaked and flushed. BP | Closed |
| SR-2496 | 2025-12-09 | 087 | Three Forks Fire Contracting | HW | Pump seized, water left in it over the first freeze | Rebuilt. Seals 1140-21, crank disc 1140-07 B, brushes. Out of A, Roger sent what he had. RR | Closed |
| SR-2498 | 2025-12-15 | 027 | Elk Prairie VFD | HW | No flow reading | Grass wound round the paddlewheel. BP | Closed |
| SR-2500 | 2025-12-23 | 128 | Elk Prairie VFD | USER | Foam too dry for mop-up | Wrong nozzle. BP | Closed |
| SR-2503 | 2025-12-31 | 112 | Cold Spring Fire Protection District | HW | Suction hose collapsed | Replaced with wire-wound. BP | Closed |
| SR-2507 | 2026-01-08 | 112 | Cold Spring Fire Protection District | HW | Low foam light stays on | Float arm bent, straightened. BP | Closed |
| SR-2511 | 2026-01-08 | 131 | Three Forks Fire Contracting | HW | Crank disc cracked | Fitted 1140-07 B, same box as the last one. Runs. Not jug tested, no water in January. RR | Closed |
| SR-2513 | 2026-01-15 | 087 | Three Forks Fire Contracting | FW | Rich since the pump was rebuilt. Burning through concentrate. | Jug test at 0.5 set. 20 gpm: 33 % rich. 50: 34 % rich. 100: 33 % rich. Display foam total matches the set ratio, jug does not. BP | Open |
| SR-2515 | 2026-01-19 | 115 | Wall Creek Rural Fire | HW | Controller lid cracked, water in the box | New lid and gasket. Board dried out, works. BP | Closed |
| SR-2516 | 2026-01-20 | 118 | Rimrock Wildland Services | HW | Alternator replaced by owner, wants voltage checked | 13.7 V running. Took the crank capture while it was here. SM | Closed |

… (3 more rows in the original file)

**Sheet: Units**

| Unit | Owner | In service | PCB rev | FW | Pump hours | Life water gal, as displayed | Life foam mL, as displayed | Read on |
|---|---|---|---|---|---|---|---|---|
| 008 | Sawbuck Fuels Crew | 2021-09-10 | B | 1.8 | 44.3 | 27934.9 | 528668 | 2025-12-25 |
| 012 | Rimrock Wildland Services | 2021-10-27 | B | 1.8 | 512.6 | 524288 | 4865999 | 2025-09-12 |
| 015 | Three Forks Fire Contracting | 2021-12-11 | B | 1.8 | 131.3 | 79216.3 | 636041 | 2025-10-01 |
| 019 | Antelope Flat Ranch Co-op | 2022-01-10 | B | 1.8 | 66 | 36356 | 556049 | 2025-09-05 |
| 023 | Sawbuck Fuels Crew | 2022-02-21 | B | 1.8 | 431.7 | changes every time | 4833516 | 2025-10-01 |
| 027 | Elk Prairie VFD | 2022-04-06 | B | 1.8 | 37.7 | 21507.9 | 244223 | 2025-11-11 |
| 031 | Rimrock Wildland Services | 2022-06-03 | B | 1.8 | 604 | 524288 | 13511087 | 2025-10-06 |
| 036 | Antelope Flat Ranch Co-op | 2022-07-06 | B | 1.8 | 145.3 | 115706 | 1411262 | 2025-11-14 |
| 039 | Harney View VFD | 2022-08-16 | B | 1.8 | 140.9 | 78511.8 | 945234 | 2025-09-20 |
| 042 | Wall Creek Rural Fire | 2022-09-23 | C | 1.8 | 17.4 | 10948.9 | 124325 | 2025-11-06 |
| 044 | Rimrock Wildland Services | 2022-09-30 | C | 1.8 | 291.2 | 428029 | 4285322 | 2025-11-01 |
| 048 | Wall Creek Rural Fire | 2022-11-22 | C | 1.8 | 128 | 59632.3 | 944907 | 2025-12-19 |
| 051 | Elk Prairie VFD | 2022-12-19 | C | 1.8 | 72.3 | 53999.4 | 1063505 | 2025-09-25 |
| 055 | Antelope Flat Ranch Co-op | 2023-02-05 | C | 1.8 | 49.5 | 28876.1 | 437185 | 2025-11-17 |
| 058 | Cold Spring Fire Protection District | 2023-03-07 | C | 1.8 | 118.1 | 59302.7 | 704551 | 2025-09-14 |
| 061 | White Butte Rural Fire | 2023-04-03 | C | 1.8 | 37.6 | 26147.4 | 296904 | 2025-11-09 |
| 064 | Harney View VFD | 2023-05-03 | C | 1.8 | 61 | 51065.1 | 1002229 | 2025-11-22 |
| 066 | Sawbuck Fuels Crew | 2023-06-16 | C | 1.8 | 246.8 | 307630 | 3531042 | 2025-09-21 |
| 069 | Harney View VFD | 2023-06-28 | C | 1.8 | 110.4 | 64093.2 | 1019434 | 2025-09-03 |
| 070 | Elk Prairie VFD | 2023-07-16 | C | 1.8 | 58.4 | 50408.8 | 988524 | 2025-09-08 |
| 073 | Sawbuck Fuels Crew | 2023-08-09 | C | 1.8 | 56.8 | 33189.4 | 503147 | 2025-09-21 |
| 077 | Cold Spring Fire Protection District | 2023-09-27 | C | 1.8 | 133 | 62583.5 | 994211 | 2025-10-05 |
| 080 | Sawbuck Fuels Crew | 2023-10-22 | C | 1.8 | 142.9 | 99521.7 | 1611309 | 2025-10-14 |
| 084 | Wall Creek Rural Fire | 2023-12-05 | C | 1.8 | 29.2 | 24375.8 | 276787 | 2025-12-20 |
| 087 | Three Forks Fire Contracting | 2024-01-16 | C | 1.8 | 202.5 | 156848 | 3211271 | 2025-12-23 |
| 091 | Wall Creek Rural Fire | 2024-02-18 | C | 1.8 | 76 | 44550.6 | 692949 | 2025-09-13 |
| 096 | Elk Prairie VFD | 2024-04-12 | C | 1.8 | 174.6 | 133654 | 2726921 | 2025-12-28 |
| 099 | Wall Creek Rural Fire | 2024-06-03 | C | 1.8 | 33.6 | 23069.2 | 436584 | 2025-11-03 |
| 102 | White Butte Rural Fire | 2024-07-02 | C | 1.8 | 88.8 | 68267.2 | 816873 | 2025-09-25 |
| 104 | Cold Spring Fire Protection District | 2024-07-16 | C | 1.8 | 59.6 | 44979.1 | 525081 | 2025-11-25 |
| 107 | Cold Spring Fire Protection District | 2024-08-21 | C | 1.8 | 143.9 | 84295 | 1017696 | 2025-09-16 |
| 109 | Cold Spring Fire Protection District | 2024-09-03 | C | 1.8 | 112.2 | 75238.9 | 904226 | 2025-11-15 |
| 112 | Cold Spring Fire Protection District | 2024-10-06 | C | 1.8 | 124 | 87569.4 | 1058723 | 2025-11-21 |
| 115 | Wall Creek Rural Fire | 2024-11-01 | C | 1.8 | 112.8 | 87697.9 | 1060333 | 2025-12-12 |
| 118 | Rimrock Wildland Services | 2024-12-02 | C | 1.8 | 140.9 | 115662 | 2351180 | 2025-10-07 |
| 119 | Rimrock Wildland Services | 2024-12-18 | C | 1.8 | 96.3 | 75628.1 | 1212138 | 2025-09-24 |
| 121 | Bear Lodge Contract Fire | 2025-01-15 | C | 1.8 | 32.4 | 26171.3 | 495292 | 2025-12-10 |
| 124 | Sawbuck Fuels Crew | 2025-02-23 | C | 1.8 | 86.6 | 69325.4 | 830132 | 2025-09-07 |
| 126 | Harney View VFD | 2025-03-01 | C | 1.8 | 91.3 | 64474.7 | 769354 | 2025-10-21 |
| 128 | Elk Prairie VFD | 2025-03-16 | C | 1.8 | 148.1 | 122725 | 1499212 | 2025-10-04 |
| 131 | Three Forks Fire Contracting | 2025-05-01 | C | 1.8 | 77.1 | 45923.5 | 536915 | 2025-10-18 |
| 133 | Elk Prairie VFD | 2025-05-09 | C | 1.8 | 67 | 41170.7 | 795606 | 2025-10-08 |
| 136 | Wall Creek Rural Fire | 2025-06-21 | C | 1.8 | 8.1 | 5267.1 | 59808 | 2025-09-23 |
| 139 | Dry Fork Grazing Assoc. | 2025-07-20 | C | 1.8 | 61.1 | 30253.4 | 572546 | 2025-09-10 |

## Halvorsen\_PD-1140.pdf

[Open the file](inputs/Halvorsen_PD-1140.pdf) · PDF, 4 KB

```
Halvorsen Metering Pump Co.   PD-1140 issue 9
page 1
Halvorsen Metering Pump Co.
PD-1140 12 V duplex plunger concentrate pump Data sheet, issue 9, August 2025 Sales contact for Boxelder:
Roger Black
Description
Two-plunger positive displacement pump on a permanent magnet brush gearmotor, for Class A foam concentrate and
similar liquids to 1,500 cP. Magnets in the crank disc give an electrical count of crank position for the customer's own
controller.
Displacement
Measured with Class A concentrate at 70 degF against 150 psi.
Crank speed, rpm
60
100
200
400
600
mL per revolution
8.6
9.1
9.5
9.6
9.3
Speed range 60 to 600 rpm. Below 60 rpm the check valves do not seat dependably and delivery cannot be predicted.
Stopped is allowed. Do not exceed 600 rpm.
Motor
Speed constant
56 rpm (crank) per volt
Voltage taken by friction and load at 150 psi
1.6 V typical
Voltage to break away from rest
3.0 V
Winding resistance
0.35 ohm
Continuous current
18 A
Thermal cut-out
automatic, about 40 minutes to reset
Starting
The motor is rated for 6 starts a minute when switched on at full voltage. Where the drive is ramped from zero to
running speed over 0.4 s or longer, 12 starts a minute are allowed. Both are counted over any 60 seconds. More
frequent starting overheats the commutator, opens the thermal cut-out and voids the warranty.
Crank discs
Part number
Magnets
Use
1140-07 A
4, at 90 degrees
Standard. FP-6, FP-12 and most OEM controllers.
1140-07 B
3, at 120 degrees
Controllers with three-phase style inputs
1140-07 D
none
Pumps without feedback
A and B discs are the same size and fit the same shaft. The letter is stamped on the hub side.
Service
Interval
Work
Daily
Flush with clean water after use. Dried concentrate will hold the check valves open.
250 h
Inspect plunger seals and brushes. Minimum brush length 9 mm.
500 h
Replace plunger seal kit 1140-21.
Cold weather
Drain. Concentrate thickens below 35 degF and the motor load goes up.
```

## PCB-0417C\_firmware\_notes.pdf

[Open the file](inputs/PCB-0417C_firmware_notes.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Boxelder Skid & Pump, Inc.   PCB-0417-FN rev 3
page 1
PCB-0417 rev C firmware notes
S. Martinez 2026-01-23 For whoever writes 2.0. Schematic is 0417-C sheet 1 and 2; this is the part you need.
1 Processor and pins
ATmega328P-AU, 16.000 MHz crystal, 5.0 V from U4. AVCC is the ADC reference.
Pin
Function
Net
Notes
PB0
ICP1
FLOW
Paddlewheel through a Schmitt inverter. Count the rising edge.
PB3
OC2A
PUMP_PWM
To U6 motor driver input, active high. Only PWM pin routed to the
driver.
PB3, PB4, PB5
ISP
J4
Shared with PUMP_PWM. Pull the pump plug before programming.
PD0 / PD1
RXD / TXD
to U5
RS-485 transceiver
PD2
INT0
HALL
Crank magnet sensor, open collector, R12 4k7 pull-up. Falling edge.
PD3
INT1
PFAIL#
From U1. Low when the battery input is under 7.9 V, high again above
8.3 V.
PD4
output
RS485_DE
DE and RE# tied together. High = drive, low = listen.
PD5
output
SENS_EN
High = 5 V on for flow sensor and Hall.
PD6
output
LED
High = on.
PC0
ADC0
VBAT
30k / 10k divider, 100 nF
PC1
ADC1
IMOT
0.1 V per amp
PC2
input
TANK#
Float switch to ground when low. Use the internal pull-up.
PB1, PB2, PD7, PC3
to PC5
spare
Not connected. PB1 pad is under the heatsink, do not plan on a wire.
2 Motor driver U6
Half bridge to the pump motor, freewheels through the low side. Input PWM up to 20 kHz. It follows any input pulse
longer than 0.3 us. INH is strapped high on rev C (R41), so the input is the only way to stop the motor. Motor current
comes straight off J1 and does not load the hold-up capacitor.
3 Supply and hold-up
J1 VBAT
D3
U4 5.0 V
MCU, U5, SENS, LED
C14 470 uF
U1 7.9 V
PFAIL#
U1 looks at the battery side of D3. D3 drops 0.4 V. U4 needs 0.35 V over its output to stay in regulation. C14 is 470
uF, 25 V aluminum electrolytic, 20 percent tolerance; the maker gives 65 percent of room-temperature capacitance at
-20 degF. On a dead battery the input sags over seconds and C14 goes down with it, so it can be sitting at 7.5 V when
PFAIL# falls.
Load on the 5 V rail
mA
Processor, U1, U4 and U5 listening
14
Sensor rail (flow sensor and Hall), SENS_EN high
18
Board LED
9
U5 driving the display line, DE high
36
The display line has 120 ohms at each end.

--- page 2 of 2 ---
Boxelder Skid & Pump, Inc.   PCB-0417-FN rev 3
page 2
4 Clock, fuses, programming
Fuse
As shipped 1.8
Note
low
0xFF
external crystal
high
0xD9
SPI programming on, no boot loader
extended
0xFC
brown-out 4.3 V nominal
Production and service both program over J4 with this batch file, which Billy has on the service laptop:
avrdude -c usbasp -p m328p -e -U flash:w:%1:i
There is no boot loader on these and no serial update. Same fuses are planned for 2.0 unless firmware needs
otherwise.
5 Seen on the bench
Crank capture from unit 118 is in crank_unit118.csv. All three starts that morning looked alike: the inrush, a short
recovery, then the first compression stroke.
Units with 1.8 read back over J4 in January: 012, 023, 031 and 118. The EEPROM in 023 does not hold what is
written at 0x04, 0x05, 0x0C, 0x0D and 0x14. The rest of the chip is fine.
```

## RE\_what\_the\_crews\_need.eml

[Open the file](inputs/RE_what_the_crews_need.eml) · email, 2 KB

```
From: Nicole Schultz <nicole@rimrockwildland.com>
To: Keoni Reyes <keoni@boxelderskidpump.com>
Cc: Glenda Tidwell <glenda@boxelderskidpump.com>
Date: Tue, 03 Feb 2026 19:42:11 -0700
Subject: RE: what do the crews actually need from the new FP-6

Keoni,

Got the trucks put away so here's the answer to your list.

Hose. One inch forestry line for anything up to about 40 gallons a minute,
100 or 200 ft off the reel. Once we go over 50 or 60 we're on inch and a half,
never less than 200 ft of it and more often 300. Nobody flows big water
through the little stuff, you can't hold it and you lose all your pressure.

Percent. 0.1 or 0.2 for mop-up, which is most of our hours. 0.3 to 0.5 on
the line. One percent for wrapping a cabin, and then it's both lines open.

What hurts us. Pump quitting. When that motor cooks itself in August we are
done with foam for the best part of an hour and I've got twelve people
standing there. Stripes in the foam are annoying. I can live with annoying.

Trip totals. I bill off that screen. The Forest Service contracting officer
asked me in October why truck 1 hadn't pumped a gallon of life water since
spring, so please get that right before we're back on contract. If some of the
old numbers are junk just tell me which ones. I'd rather hear it from you.

Engine. Yes we shut down between lays, it's 40 to 60 minutes at a stretch to
talk and move hose. The guys also restart with a nozzle open, they're being
fed off the tender's pump and the water never stops.

Billy said he can do ours on March 2. All five trucks, in our yard.

Nicole Schultz
Rimrock Wildland Services
Box Elder, SD

> -----Original Message-----
> From: Keoni Reyes
> Sent: Monday, February 2, 2026 4:15 PM
> To: Nicole Schultz
> Subject: what do the crews actually need from the new FP-6
>
> Nicole, quick one before we freeze the spec. What hose and flows do you
> really run, what percent, and what bugs you most about the box as it is?
> Also what day can Billy have the trucks?
>
> Keoni
```

## SRS-FP6-20\_revC.docx

[Open the file](inputs/SRS-FP6-20_revC.docx) · Word document, 39 KB

Software requirements SRS-FP6-20 rev C 2026-02-06  
Boxelder Skid & Pump, Inc., Rapid City, SD  
Owner: G. Tidwell Hardware: S. Martinez Field: B. Papadakis

| Rev | Date       | Change                                                                                       |
|-----|------------|----------------------------------------------------------------------------------------------|
| A   | 2025-12-11 | First draft from kickoff                                                                     |
| B   | 2026-01-16 | Duty numbers from Rimrock logger added (MEM-2). Display moved to CD-2 link.                  |
| C   | 2026-02-06 | MET-4 added after the Custer demo. Pump hours dropped. Upgrade of field units added (MEM-3). |

#### 1 Scope

Firmware for the FP-6 electronic foam proportioner on controller PCB-0417 rev C. The FP-6 reads water flow from a paddlewheel in the 1-1/2 inch discharge tee and drives a 12 V concentrate pump so that Class A foam concentrate goes in at the percentage set on the cab display. Version 2.0 replaces 1.8 on new builds and on the units already in the field. One binary serves both. The 2 inch tee belongs to the FP-12 and is out of scope.

#### 2 General

**GEN-1** C99. The application builds without change against hostsim.c on a PC and against hal_avr.c on the ATmega328P. hal.h and hostsim.c are not to be changed.

**GEN-2** hal_avr.c holds main(), the vectors and all register access. Nothing outside it touches a register.

**GEN-3** No heap. Static RAM 1,400 bytes or less. Flash 28 KB or less.

**GEN-4** Watchdog on at all times, 250 ms.

**GEN-5** Motor PWM at 5 kHz or higher. *(Below that it can be heard in the cab. Four customers asked.)*

**GEN-6** app_loop() returns within 5 ms, start-up excepted.

#### 3 Metering

**MET-1** Ratio 0.1 to 1.0 percent by volume in steps of 0.1. Factory default 0.5.

**MET-2** Water flow 3 to 150 gpm.

**MET-3** At steady flow anywhere in MET-2, battery 12 V or better, concentrate delivered is within 10 percent of the set ratio, taken over any 50 gallons.

**MET-4** Where demand is below what the pump can do running steadily, it may be cycled on and off. When cycling, no more than 5 gallons of water passes from one dose to the next. *(About what 100 ft of 1 inch forestry hose holds, with the reel. Custer demo: bare water, then suds, then bare water.)*

**MET-5** The pump is run within the limits in Halvorsen PD-1140.

**MET-6** Concentrate stops within 5 s of the water stopping. No concentrate without flow.

**MET-7** When demand is more than the pump can deliver, run at the pump maximum and set AT_CAPACITY on the display.

**MET-8** Foam is OFF after power-up. The set ratio is kept.

**MET-9** Water volume and flow use the bench calibration for the 1-1/2 inch tee (flow_bench.xlsx), not a single K-factor.

#### 4 Totals and memory

**MEM-1** Life and trip totals for water and concentrate survive loss of power at any moment, anywhere in ENV-1 and ENV-2. After power returns they are within 0.5 gal and 5 mL of where they stood. *(Rimrock invoices the Forest Service from the trip screen.)*

**MEM-2** Design life 12 years. 210 duty days a year, 25 engine starts a day, 4 hours of water a day. The ignition is switched off at the end of each engine run. EEPROM stays inside its rated endurance for the whole of it.

**MEM-3** A unit upgraded from 1.8 keeps its ratio, life totals and trip totals. If there is reason to doubt a total that has been carried over, keep it and set TOTALS_CHECK.

**MEM-4** Life water counts to 20,000,000 gal and life concentrate to 500,000 L without rolling over.

**MEM-5** An engine start does not change the foam on/off state, the ratio or any total. Metering picks up again within 10 s of the end of cranking.

**MEM-6** Stored data that fails its check is never shown. Use defaults and set MEM_DEFAULT.

**MEM-7** Pump hours are dropped. The skid engine has its own meter.

#### 5 Display

**DSP-1** CD-2 link per CD2_link.pdf. Status frame every 200 ms, plus or minus 20.

**DSP-2** If the display goes quiet for 2 s, carry on metering at the last settings and flash the board LED. A dead display never stops foam.

#### 6 Faults

**FLT-1** Stall: motor driven and no Hall edge for 1.5 s. Motor off, try again after 5 s. After the third failed retry set PUMP_FAULT and stay off until the FOAM key is pressed.

**FLT-2** Tank float low for 3 s without a break sets LOW_FOAM. Pump a further 300 mL, then stop until the FOAM key is pressed. *(The float bounces on washboard road.)*

**FLT-3** Electrical noise on the flow line does not add water.

**FLT-4** No fault in the FP-6 affects the water side.

#### 7 Environment

**ENV-1** Controller temperature -20 to 140 degF.

**ENV-2** Battery 9 to 16 V in service. It may collapse, sag slowly or be pulled.

#### 8 Release

**REL-1** Every open item tagged FW in the service log is closed out against 2.0 with its cause.

## crank\_unit118.csv

[Open the file](inputs/crank_unit118.csv) · CSV table, 36 KB

| Boxelder Skid &amp; Pump  scope export  DS1054  S. Martinez 2026-01-22 |   |   |
|---|---|---|
| Unit 118  Nicole's truck 4  engine start at 11 degF  1 ms/sample  CH1=VBAT at J1  CH2=PFAIL# at U1 pin 1  typical of three starts |   |   |
| time\_ms | vbat\_V | pfail\_n |
| 0 | 12.42 | 1 |
| 1 | 12.41 | 1 |
| 2 | 12.43 | 1 |
| 3 | 12.43 | 1 |
| 4 | 12.42 | 1 |
| 5 | 12.41 | 1 |
| 6 | 12.43 | 1 |
| 7 | 12.41 | 1 |
| 8 | 12.40 | 1 |
| 9 | 12.42 | 1 |
| 10 | 12.41 | 1 |
| 11 | 12.41 | 1 |
| 12 | 12.43 | 1 |
| 13 | 12.40 | 1 |
| 14 | 12.42 | 1 |
| 15 | 12.42 | 1 |
| 16 | 12.42 | 1 |
| 17 | 12.43 | 1 |
| 18 | 12.44 | 1 |
| 19 | 12.40 | 1 |
| 20 | 12.41 | 1 |
| 21 | 12.43 | 1 |
| 22 | 12.44 | 1 |
| 23 | 12.43 | 1 |
| 24 | 12.44 | 1 |
| 25 | 12.43 | 1 |
| 26 | 12.40 | 1 |
| 27 | 12.40 | 1 |
| 28 | 12.42 | 1 |
| 29 | 12.41 | 1 |
| 30 | 12.43 | 1 |
| 31 | 12.42 | 1 |
| 32 | 12.43 | 1 |
| 33 | 12.41 | 1 |
| 34 | 12.44 | 1 |
| 35 | 12.42 | 1 |
| 36 | 12.42 | 1 |
| 37 | 12.42 | 1 |
| 38 | 12.44 | 1 |
| 39 | 12.40 | 1 |
| 40 | 12.41 | 1 |
| 41 | 12.44 | 1 |
| 42 | 12.42 | 1 |
| 43 | 12.43 | 1 |
| 44 | 12.42 | 1 |
| 45 | 12.41 | 1 |
| 46 | 12.44 | 1 |
| 47 | 12.43 | 1 |
| 48 | 12.40 | 1 |
| 49 | 12.42 | 1 |
| 50 | 12.43 | 1 |
| 51 | 12.41 | 1 |
| 52 | 12.43 | 1 |
| 53 | 12.43 | 1 |
| 54 | 12.43 | 1 |
| 55 | 12.41 | 1 |
| 56 | 12.43 | 1 |

… (2,943 more rows in the original file)

## flow\_bench.xlsx

[Open the file](inputs/flow_bench.xlsx) · Excel workbook, 8 KB

**Sheet: 1.5 in tee**

| Flow bench, weigh tank |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Paddlewheel 9931-15 in 1-1/2 in tee (FP-6)   water 61 degF, 8.337 lb/gal   run by R. Ray 2025-11-18   10 diameters straight pipe upstream |   |   |   |   |   |   |
| Run | Target gpm | Tank start lb | Tank end lb | Time s | Pulses | Remarks |
| 1 | 2.5 | 212.4 | 420.3 | 593 | 829 |   |
| 2 | 2.5 | 208.9 | 418 | 602.3 | 825 |   |
| 3 | 2.5 | 213 | 426.3 | 614 | 847 |   |
| 4 | 3 | 209.4 | 462 | 600.3 | 1141 |   |
| 5 | 3 | 210.6 | 462.2 | 611.1 | 1122 |   |
| 6 | 3 | 209.5 | 451.5 | 588 | 1081 |   |
| 7 | 5 | 213.6 | 634.5 | 613.6 | 2356 |   |
| 8 | 5 | 213.9 | 623.7 | 583.8 | 2304 |   |
| 9 | 5 | 214.3 | 620.7 | 584.3 | 2290 |   |
| 10 | 8 | 212.4 | 891 | 617.5 | 4237 |   |
| 11 | 8 | 215.8 | 907.8 | 617.8 | 4321 |   |
| 12 | 8 | 211.8 | 895.5 | 610.7 | 4288 |   |
| 13 | 12 | 208.3 | 1177.9 | 581.6 | 6415 |   |
| 14 | 12 | 208.9 | 1251.3 | 616.2 | 6864 |   |
| 15 | 12 | 211.8 | 1190.8 | 583.8 | 6445 |   |
| 16 | 20 | 214.7 | 1950.6 | 616.9 | 11876 |   |
| 17 | 20 | 208.5 | 1903.9 | 610.4 | 11558 |   |
| 18 | 20 | 208.1 | 1901.5 | 617 | 11558 |   |
| 19 | 40 | 211.8 | 884 | 119.6 | 4693 |   |
| 20 | 40 | 208.7 | 889.6 | 123.7 | 3931 | air in the line, cracked union. Void, see next run |
| 21 | 40 | 212 | 889.1 | 122.3 | 4721 |   |
| 22 | 80 | 211.9 | 886.5 | 61.1 | 4735 |   |
| 23 | 80 | 210.2 | 858 | 58.4 | 4540 |   |
| 24 | 80 | 209.1 | 883.2 | 61.4 | 4745 |   |
| 25 | 150 | 209.3 | 1486.1 | 60.4 | 8939 |   |
| 26 | 150 | 214.1 | 1437.8 | 59.3 | 8577 |   |
| 27 | 150 | 215 | 1518.6 | 61.9 | 9141 |   |
| Below the lowest flow on this sheet the wheel sticks and starts. Nothing under 2.2 gpm on the 1-1/2. |   |   |   |   |   |   |

**Sheet: 2 in tee**

| Flow bench, weigh tank |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Paddlewheel 9931-20 in 2 in tee (FP-12)   water 61 degF, 8.337 lb/gal   run by R. Ray 2025-11-19   10 diameters straight pipe upstream |   |   |   |   |   |   |
| Run | Target gpm | Tank start lb | Tank end lb | Time s | Pulses | Remarks |
| 1 | 5 | 212.4 | 634.9 | 599.1 | 731 |   |
| 2 | 5 | 212.2 | 626.3 | 596 | 705 |   |
| 3 | 5 | 214 | 637.4 | 608.3 | 721 |   |
| 4 | 8 | 213.4 | 867.1 | 594.4 | 1749 |   |
| 5 | 8 | 215.3 | 886.8 | 602.4 | 1817 |   |
| 6 | 8 | 208.2 | 883.4 | 603.5 | 1839 |   |
| 7 | 12 | 210.2 | 1231.4 | 618.8 | 3303 |   |
| 8 | 12 | 213 | 1199.2 | 583.5 | 3205 |   |
| 9 | 12 | 211.6 | 1239 | 614 | 3347 |   |
| 10 | 20 | 209.2 | 1925.2 | 619.2 | 6216 |   |
| 11 | 20 | 208 | 1882.7 | 611.2 | 6074 |   |
| 12 | 20 | 214.5 | 1946.8 | 617.5 | 6311 |   |
| 13 | 40 | 212.3 | 889.9 | 121.3 | 2601 |   |
| 14 | 40 | 211.1 | 887.3 | 120.9 | 2148 | air in the line, cracked union. Void, see next run |
| 15 | 40 | 214.2 | 872.8 | 119.1 | 2520 |   |
| 16 | 80 | 215.5 | 868.9 | 59 | 2542 |   |
| 17 | 80 | 209.7 | 893.9 | 61.3 | 2657 |   |
| 18 | 80 | 213.2 | 863.7 | 59.1 | 2525 |   |
| 19 | 150 | 209.8 | 1460.6 | 60.6 | 4889 |   |
| 20 | 150 | 210.4 | 1480.3 | 61.4 | 4959 |   |
| 21 | 150 | 209.4 | 1454 | 60.6 | 4869 |   |
| 22 | 250 | 213.5 | 2392.4 | 62 | 8496 |   |
| 23 | 250 | 211.8 | 2404.2 | 62.3 | 8543 |   |
| 24 | 250 | 214 | 2275.1 | 60.2 | 8054 |   |
| Wheel stops at 4 gpm. |   |   |   |   |   |   |

## fp6\_v18.ino

[Open the file](inputs/fp6_v18.ino) · INO file, 4 KB

```
// FP-6 foam proportioner   v1.8   2021-08-06  (summer build, shipped)
// Uno core, 16 MHz, PCB-0417 rev B/C
// 1.8  alarm text on display, quieter pump
// 1.7  save every 10 s not every minute, Keoni wants totals right
// 1.6  foam total

#include <EEPROM.h>

#define PIN_HALL   2
#define PIN_DE     4
#define PIN_SENS   5
#define PIN_LED    6
#define PIN_FLOW   8      // ICP1
#define PIN_PUMP   11     // OC2A
#define PIN_TANK   A2

#define KFACTOR        58.0      // pulses per gal, 1.5 tee
#define GAL_PER_PULSE  (1.0 / KFACTOR)
#define ML_PER_EDGE    2.375     // 9.5 mL/rev, 4 magnets

// eeprom map
#define EE_RATIO   0x00   // byte, tenths of a percent
#define EE_GAL     0x04   // life gal
#define EE_ML      0x08   // life foam mL
#define EE_TGAL    0x0C   // trip gal
#define EE_TML     0x10   // trip foam mL
#define EE_HRS     0x14   // pump hours
#define EE_MAGIC   0x1F   // 0x5A when set up

volatile double totalGal, totalMl, tripGal, tripMl;
double hours;
volatile int flowPulses, hallEdges;

int  ratio = 5;           // tenths of a percent
bool foamOn = false, lowFoam = false;
int  gpm;
long errI = 0;
unsigned long tCtl, tSave, tDisp, tLow;

ISR(TIMER1_CAPT_vect) {
  flowPulses++;
  totalGal += GAL_PER_PULSE;
  tripGal  += GAL_PER_PULSE;
}

void hallISR() {
  hallEdges++;
  totalMl += ML_PER_EDGE;
  tripMl  += ML_PER_EDGE;
}

void pump(byte duty) {
  OCR2A = duty;
}

void setup() {
  pinMode(PIN_DE, OUTPUT);
  pinMode(PIN_SENS, OUTPUT);
  pinMode(PIN_LED, OUTPUT);
  pinMode(PIN_PUMP, OUTPUT);
  pinMode(PIN_TANK, INPUT_PULLUP);
  digitalWrite(PIN_SENS, HIGH);
  digitalWrite(PIN_LED, HIGH);

  TCCR1A = 0;
  TCCR1B = _BV(ICNC1) | _BV(ICES1) | _BV(CS11) | _BV(CS10);
  TIMSK1 = _BV(ICIE1);

  TCCR2A = _BV(COM2A1) | _BV(WGM21) | _BV(WGM20);   // quieter
  TCCR2B = _BV(CS21);
  pump(0);

  attachInterrupt(digitalPinToInterrupt(PIN_HALL), hallISR, FALLING);
  Serial.begin(19200);

  if (EEPROM.read(EE_MAGIC) == 0x5A) {
    ratio = EEPROM.read(EE_RATIO);
    EEPROM.get(EE_GAL,  totalGal);
    EEPROM.get(EE_ML,   totalMl);
    EEPROM.get(EE_TGAL, tripGal);
    EEPROM.get(EE_TML,  tripMl);
    EEPROM.get(EE_HRS,  hours);
  } else {
    EEPROM.write(EE_RATIO, 5);
    totalGal = totalMl = tripGal = tripMl = hours = 0;
    save();
    EEPROM.write(EE_MAGIC, 0x5A);
  }
}

void save() {
  EEPROM.put(EE_GAL,  totalGal);
  EEPROM.put(EE_ML,   totalMl);
  EEPROM.put(EE_TGAL, tripGal);
  EEPROM.put(EE_TML,  tripMl);
  EEPROM.put(EE_HRS,  hours);
}

void control() {                       // every 500 ms
  int n = flowPulses; flowPulses = 0;
  int h = hallEdges;  hallEdges  = 0;
  gpm = n * 120 / 58;

  if (!foamOn || gpm == 0) { pump(0); return; }

  int need = gpm * ratio * 38;         // mL/min x 10
  long got = h * 2850L;                // same units
  if (need < 0) need = 0;
  long err = (long)need - got;
  errI += err;
  long d = need / 250 + errI / 4000;
  if (need == 0) d = 0;
  pump(constrain(d, 0, 255));
}

void show() {                          // every 250 ms
  byte b[40];
  int n = 22;
  b[0] = 0xA5; b[1] = 0x01;
  memcpy(b + 2,  (void *)&tripGal, 4);
  memcpy(b + 6,  (void *)&tripMl, 4);
  memcpy(b + 10, (void *)&totalGal, 4);
  memcpy(b + 14, (void *)&gpm, 2);
  b[16] = ratio; b[17] = foamOn; b[18] = lowFoam; b[19] = 0;
  if (lowFoam) {
    memcpy(b + 20, "LOW FOAM", 8);
    n = 30;
  }
  byte s = 0, i;
  for (i = 0; i < n - 2; i++) s += b[i];
  b[n - 2] = s; b[n - 1] = 0x0D;

  digitalWrite(PIN_DE, HIGH);
  Serial.write(b, n);
  delay(12);                           // let it go out
  digitalWrite(PIN_DE, LOW);
}

void keys() {
  while (Serial.available()) {
    char c = Serial.read();
    if (c == 'F') { foamOn = !foamOn; }
    if (c == 'U' && ratio < 10) { ratio++; EEPROM.update(EE_RATIO, ratio); }
    if (c == 'D' && ratio > 1)  { ratio--; EEPROM.update(EE_RATIO, ratio); }
    if (c == 'T') { tripGal = 0; tripMl = 0; }
  }
}

void loop() {
  if (digitalRead(PIN_TANK) == LOW) { if (millis() - tLow > 3000) lowFoam = true; }
  else { tLow = millis(); lowFoam = false; }

  if (millis() - tCtl  >= 500)   { tCtl = millis(); control(); if (gpm) hours += 0.5 / 3600.0; }
  if (millis() - tDisp >= 250)   { tDisp = millis(); show(); }
  if (millis() - tSave >= 10000) { tSave = millis(); save(); }
  keys();
}
```

## hal.h

[Open the file](inputs/hal.h) · H file, 3 KB

```
/* ------------------------------------------------------------------------
 * hal.h  -  FP-6 proportioner, controller PCB-0417 rev C
 * Boxelder Skid & Pump, Inc.                        E. Gibson   2026-01-29
 *
 * One application, two HALs:
 *   hostsim.c   plant model for the PC (done, see below)
 *   hal_avr.c   the real board (NOT WRITTEN YET)
 *
 * Application code only talks to hardware through this file.
 *
 *   gcc -std=c99 -O2 -Wall -o fp6sim hostsim.c <your .c files> -lm
 *   ./fp6sim scenarios.txt bench_sweep bench_sweep.csv
 * --------------------------------------------------------------------- */
#ifndef HAL_H
#define HAL_H
#include <stdint.h>
#include <stdbool.h>

/* ---- supplied by the application ------------------------------------ */
void app_init(void);             /* once after reset, interrupts are off   */
void app_loop(void);             /* called forever from main()             */

/* interrupt hooks, called from the vectors. Keep them short.             */
void app_isr_hall(void);         /* INT0         pump magnet edge          */
void app_isr_pfail(void);        /* INT1         PFAIL# went low           */
void app_isr_flow(uint16_t icr); /* TIMER1_CAPT  flow edge, icr = ICR1     */
void app_isr_t1_ovf(void);       /* TIMER1_OVF                             */
void app_isr_tick(void);         /* TIMER0_COMPA 1 ms                      */
void app_isr_rx(uint8_t b);      /* USART_RX                               */
void app_isr_dre(void);          /* USART_UDRE   only while enabled        */
void app_isr_txc(void);          /* USART_TX                               */

/* ---- supplied by the HAL -------------------------------------------- */
#define RST_POWER 0x01
#define RST_BOD   0x04
#define RST_WDT   0x08
uint8_t  hal_reset_cause(void);

void     hal_irq_enable(void);
uint8_t  hal_irq_save(void);         /* returns old state, interrupts off  */
void     hal_irq_restore(uint8_t s);

void     hal_wdt_start(void);        /* 250 ms                             */
void     hal_wdt_kick(void);

/* Timer1 free runs at 4 us per count                                      */
uint16_t hal_t1_now(void);
bool     hal_t1_ovf_pending(void);   /* TOV1                               */

void     hal_motor_duty(uint8_t d);  /* 0 = motor off, 255 = full on       */
void     hal_sensor_rail(bool on);   /* flow sensor and Hall supply        */
void     hal_led(bool on);
bool     hal_pfail(void);            /* true while PFAIL# is low           */
bool     hal_low_foam(void);         /* tank float, raw                    */
uint16_t hal_adc_vbat(void);         /* 19.53 mV per count, takes 104 us   */
uint16_t hal_adc_motor(void);        /* 48.8 mA per count, takes 104 us    */

/* EEPROM, 1024 bytes, one byte at a time                                  */
#define EE_ERASE_WRITE 0
#define EE_ERASE_ONLY  1
#define EE_WRITE_ONLY  2
bool     hal_ee_busy(void);
uint8_t  hal_ee_read(uint16_t addr);                 /* not while busy     */
void     hal_ee_start(uint16_t addr, uint8_t data, uint8_t mode);

/* RS-485 to the CD-2 display, 19200 8N1, half duplex                      */
void     hal_rs485_de(bool on);      /* driver enable, receiver off        */
void     hal_uart_put(uint8_t b);    /* write UDR                          */
void     hal_uart_dre_irq(bool on);
#endif
```

## hostsim.c

[Open the file](inputs/hostsim.c) · C file, 17 KB

```
/* ------------------------------------------------------------------------
 * hostsim.c  -  FP-6 plant model for the PC
 * Boxelder Skid & Pump, Inc.                        E. Gibson   2026-01-29
 *
 * Stands in for hal_avr.c. Water, flow sensor, pump, battery, hold-up cap,
 * EEPROM and a CD-2 display. Time moves when the application calls a hal_
 * function or returns from app_loop(), and that is when interrupts get in.
 * It is a plant model, not an AVR emulator. Typical values throughout.
 *
 *   ./fp6sim scenarios.txt <scenario> <trace.csv>
 *
 * A trace row every 0.5 s. A summary goes to the screen at the end.
 * If the board browns out the program saves itself to a .state file and
 * runs itself again, so your static variables really do come back as reset.
 * --------------------------------------------------------------------- */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <setjmp.h>
#include "hal.h"

#define T1_TICK_US   4
#define T1_WRAP_US   (65536LL * T1_TICK_US)
#define BYTE_US      521          /* 10 bits at 19200                      */
#define NEVER        (1LL << 62)

enum { V_HALL, V_PFAIL, V_CAPT, V_OVF, V_TICK, V_RX, V_DRE, V_TXC, NVEC };
enum { R_RUN, R_BOD, R_WDT };

typedef struct {
    long long t, t_end, t_boot;
    int    ev, boot, reset_bits;
    unsigned rng;
    /* plant */
    double vbat, vramp_from, vramp_to; long long vramp_t0, vramp_len;
    int    vfile_on; long long vfile_t0; char vfile[200];
    double vcap, cap_uF;
    double flow_set, flow, water_gal, fph;
    double rpm, amps, hph, foam_ml, pk_amps;
    int    chatter, stall, lowfoam, link, pulse_n;
    long long t_flow, t_flow2, t_hall;
    /* outputs */
    int    duty, rail, led, de;
    int    pf, ie, inisr, wdt_on; long long wdt_t;
    unsigned char pend[NVEC];
    uint16_t icr; long long t1_base, t_ovf;
    /* uart */
    int    ub_full, sh_busy, sh_bad, dre_en; uint8_t ub, sh; long long t_sh;
    uint8_t rxd; uint8_t dbuf[80]; int dn; long long dlast;
    uint8_t reply[16]; int rn, ri; long long t_reply;
    uint8_t kbits, kcount;
    int    fok, fbad;
    long   d_flow, d_set, d_del, d_tw, d_tf, d_lw, d_lf, d_flags;
    /* eeprom */
    uint8_t ee[1024]; unsigned wear[1024];
    long long t_ee; int ee_a, ee_m; uint8_t ee_d; int ee_clash;
    /* counting */
    int    running, starts; long long st_t[4096];
    long long t_plant, t_trace;
} sim_t;

static sim_t S;
static jmp_buf out;
static FILE *tr;

typedef struct { long long t; char cmd[20]; char a[160]; double x, y; } ev_t;
static ev_t E[400]; static int nE;
static double vf_t[6000], vf_v[6000]; static int nvf;

static const double KF[][2] = {{2.2,28.0},{3,37.6},{5,46.9},{8,52.1},{12,55.0},
    {20,57.0},{40,58.1},{80,58.6},{150,58.3},{250,58.0}};
static const double PV[][2] = {{25,0},{60,8.6},{100,9.1},{200,9.5},{400,9.6},
    {600,9.3},{700,9.0}};

static double lut(const double t[][2], int n, double x) {
    int i;
    if (x <= t[0][0]) return t[0][1];
    for (i = 1; i < n; i++)
        if (x <= t[i][0])
            return t[i-1][1] + (t[i][1]-t[i-1][1])*(x-t[i-1][0])/(t[i][0]-t[i-1][0]);
    return t[n-1][1];
}

/* ---- display ---------------------------------------------------------- */
static uint16_t crc16(const uint8_t *p, int n) {
    uint16_t c = 0xFFFF; int i;
    while (n--) { c ^= *p++; for (i = 0; i < 8; i++) c = (c & 1) ? (c >> 1) ^ 0xA001 : c >> 1; }
    return c;
}
static long le(const uint8_t *p, int n) { unsigned long v = 0; while (n--) v = (v << 8) | p[n]; return (long)v; }

static void disp_byte(uint8_t b, int bad) {
    if (S.dn && S.t - S.dlast > 3000) { S.fbad++; S.dn = 0; }
    S.dlast = S.t;
    if (bad) b ^= 0x5A;
    if (S.dn == 0 && b != 0xA5) return;
    S.dbuf[S.dn++] = b;
    if (S.dn >= 2 && (S.dbuf[1] > 64)) { S.fbad++; S.dn = 0; return; }
    if (S.dn >= 2 && S.dn == S.dbuf[1] + 5) {
        uint16_t c = crc16(S.dbuf, S.dn - 2);
        if (S.dbuf[S.dn-2] == (c & 255) && S.dbuf[S.dn-1] == (c >> 8) &&
            S.dbuf[2] == 0x10 && S.dbuf[1] == 24) {
            const uint8_t *p = S.dbuf + 3;
            S.fok++;
            S.d_flow = le(p,2); S.d_set = p[2]; S.d_del = p[3];
            S.d_tw = le(p+4,4); S.d_tf = le(p+8,4); S.d_lw = le(p+12,4);
            S.d_lf = le(p+16,4); S.d_flags = le(p+20,2);
            S.reply[0] = 0xA5; S.reply[1] = 3; S.reply[2] = 0x20;
            S.reply[3] = S.kbits; S.reply[4] = S.kcount; S.reply[5] = p[23];
            c = crc16(S.reply, 6); S.reply[6] = c & 255; S.reply[7] = c >> 8;
            S.rn = 8; S.ri = 0; S.t_reply = S.t + 3000 + BYTE_US;
        } else S.fbad++;
        S.dn = 0;
    }
}

/* ---- plant, 1 ms step ------------------------------------------------- */
static void plant(void) {
    double vin, i, va, per; int was;
    while (S.ev < nE && E[S.ev].t <= S.t) {
        ev_t *e = &E[S.ev++];
        if (!strcmp(e->cmd,"vbat"))        { S.vbat = e->x; S.vramp_len = 0; S.vfile_on = 0; }
        else if (!strcmp(e->cmd,"vramp"))  { S.vramp_from = S.vbat; S.vramp_to = e->x; S.vramp_t0 = S.t; S.vramp_len = (long long)(e->y*1000)+1; }
        else if (!strcmp(e->cmd,"vfile"))  { S.vfile_on = 1; S.vfile_t0 = S.t; }
        else if (!strcmp(e->cmd,"flow"))   S.flow_set = e->x;
        else if (!strcmp(e->cmd,"chatter"))S.chatter = (int)e->x;
        else if (!strcmp(e->cmd,"stall"))  S.stall = (int)e->x;
        else if (!strcmp(e->cmd,"lowfoam"))S.lowfoam = (int)e->x;
        else if (!strcmp(e->cmd,"link"))   S.link = (int)e->x;
        else if (!strcmp(e->cmd,"key")) {
            S.kbits = !strncmp(e->a,"FOAM",4) ? 1 : !strncmp(e->a,"UP",2) ? 2 : !strncmp(e->a,"DOWN",4) ? 4 : 8;
            S.kcount++;
        }
    }
    if (S.vfile_on && nvf) {
        double tm = (S.t - S.vfile_t0) / 1000.0; int k = (int)tm;
        if (k >= nvf) { S.vfile_on = 0; S.vbat = vf_v[nvf-1]; } else S.vbat = vf_v[k];
    } else if (S.vramp_len) {
        double f = (double)(S.t - S.vramp_t0) / S.vramp_len;
        if (f >= 1) { S.vbat = S.vramp_to; S.vramp_len = 0; } else S.vbat = S.vramp_from + f*(S.vramp_to-S.vramp_from);
    }
    /* hold-up cap behind D3 */
    vin = S.vbat - 0.4;
    i = S.boot ? 14 + 18*S.rail + 9*S.led + 36*S.de : 1;
    S.vcap -= i * 1e-3 * 1e-3 / (S.cap_uF * 1e-6);
    if (S.vcap < 0) S.vcap = 0;
    if (vin > S.vcap) S.vcap = vin;
    was = S.pf;
    if (S.vbat < 7.9) S.pf = 1; else if (S.vbat > 8.3) S.pf = 0;
    if (S.pf && !was) S.pend[V_PFAIL] = 1;
    /* water */
    S.flow += (S.flow_set - S.flow) * 0.0025;
    if (fabs(S.flow - S.flow_set) < 0.01) S.flow = S.flow_set;
    S.water_gal += S.flow / 60000.0;
    S.t_flow2 = S.t_flow2 > S.t ? S.t_flow2 : NEVER;
    if (S.flow >= 2.2) {
        per = S.flow * lut(KF,10,S.flow) / 60000.0;
        if (S.fph + per >= 1) {
            S.t_flow = S.t + (long long)(1000.0*(1-S.fph)/per) + 1; S.fph += per - 1;
            if (S.chatter && (++S.pulse_n % 3) == 0) {
                S.rng = S.rng*1103515245u + 12345u;
                S.t_flow2 = S.t_flow + 500 + (S.rng >> 16) % 900;
            }
        } else S.fph += per;
    }
    /* pump: 56 rpm per volt, 1.6 V of load, 3.0 V to break away */
    va = S.duty / 255.0 * S.vbat;
    if (S.stall) S.rpm = 0;
    else {
        double tgt = 56.0 * (va - 1.6);
        if (S.rpm < 1 && va < 3.0) tgt = 0;
        if (tgt < 0) tgt = 0;
        S.rpm += (tgt - S.rpm) / 120.0;
        if (S.rpm < 1 && tgt == 0) S.rpm = 0;
    }
    S.amps = S.duty ? (va - S.rpm/56.0) / 0.35 : 0;
    if (S.amps < 0) S.amps = 0;
    if (S.amps > S.pk_amps) S.pk_amps = S.amps;
    if (S.duty && !S.running) { S.running = 1; S.st_t[S.starts++ & 4095] = S.t; }
    if (!S.duty && S.rpm < 10) S.running = 0;
    S.foam_ml += S.rpm / 60000.0 * lut(PV,7,S.rpm);
    per = S.rpm * 4 / 60000.0;
    if (per > 0) {
        if (S.hph + per >= 1) { S.t_hall = S.t + (long long)(1000.0*(1-S.hph)/per) + 1; S.hph += per - 1; }
        else S.hph += per;
    }
}

static int starts60(void) {
    int n = 0, k;
    for (k = S.starts-1; k >= 0 && k > S.starts-4000 && S.st_t[k & 4095] > S.t - 60000000LL; k--) n++;
    return n;
}
static unsigned maxwear(void) { unsigned m = 0; int i; for (i = 0; i < 1024; i++) if (S.wear[i] > m) m = S.wear[i]; return m; }

static void trace(void) {
    fprintf(tr, "%.1f,%d,%.2f,%.2f,%d,%.1f,%.3f,%.2f,%.0f,%d,%d,%d,%.1f,%.1f,%.2f,%.1f,%ld,%.1f,%ld,0x%04lX,%d,%d,%u\n",
        S.t/1e6, S.boot, S.vbat, S.vcap, S.pf, S.flow, S.water_gal, S.foam_ml, S.rpm, S.duty,
        S.starts, starts60(), S.d_flow/10.0, S.d_set/10.0, S.d_del/100.0, S.d_tw/10.0, S.d_tf,
        S.d_lw/10.0, S.d_lf, S.d_flags, S.fok, S.fbad, maxwear());
}

/* ---- time ------------------------------------------------------------- */
static void dispatch(void) {
    int v, again = 1;
    while (again && S.ie && !S.inisr) {
        again = 0;
        if (S.dre_en && !S.ub_full) S.pend[V_DRE] = 1; else S.pend[V_DRE] = 0;
        for (v = 0; v < NVEC; v++) if (S.pend[v]) {
            S.pend[v] = 0; S.inisr = 1; S.ie = 0;
            switch (v) {
            case V_HALL:  app_isr_hall(); break;
            case V_PFAIL: app_isr_pfail(); break;
            case V_CAPT:  app_isr_flow(S.icr); break;
            case V_OVF:   app_isr_t1_ovf(); break;
            case V_TICK:  app_isr_tick(); break;
            case V_RX:    app_isr_rx(S.rxd); break;
            case V_DRE:   app_isr_dre(); break;
            case V_TXC:   app_isr_txc(); break;
            }
            S.inisr = 0; S.ie = 1; S.t += 3; again = 1; break;
        }
    }
}

static void advance(int us) {
    long long lim = S.t + us, n; int live = S.boot && S.t >= S.t_boot;
    for (;;) {
        n = S.t_plant;
        if (S.t_flow < n) n = S.t_flow;
        if (S.t_flow2 < n) n = S.t_flow2;
        if (S.t_hall < n) n = S.t_hall;
        if (S.t_ovf < n) n = S.t_ovf;
        if (S.t_sh < n) n = S.t_sh;
        if (S.t_reply < n) n = S.t_reply;
        if (S.t_ee < n) n = S.t_ee;
        if (n > lim) break;
        if (n > S.t) S.t = n;
        if (S.t_flow <= S.t)  { S.t_flow = NEVER;  if (live && S.rail) { S.icr = (uint16_t)((S.t - S.t1_base)/T1_TICK_US); S.pend[V_CAPT] = 1; } }
        if (S.t_flow2 <= S.t) { S.t_flow2 = NEVER; if (live && S.rail) { S.icr = (uint16_t)((S.t - S.t1_base)/T1_TICK_US); S.pend[V_CAPT] = 1; } }
        if (S.t_hall <= S.t)  { S.t_hall = NEVER;  if (live && S.rail) S.pend[V_HALL] = 1; }
        if (S.t_ovf <= S.t)   { S.t_ovf += T1_WRAP_US; S.pend[V_OVF] = 1; }
        if (S.t_ee <= S.t) {
            uint8_t *c = &S.ee[S.ee_a];
            *c = S.ee_m == EE_ERASE_ONLY ? 0xFF : S.ee_m == EE_WRITE_ONLY ? (*c & S.ee_d) : S.ee_d;
            S.t_ee = NEVER;
        }
        if (S.t_sh <= S.t) {
            if (!S.de) S.sh_bad = 1;
            if (S.link) disp_byte(S.sh, S.sh_bad);
            if (S.ub_full) { S.sh = S.ub; S.ub_full = 0; S.sh_bad = !S.de; S.t_sh = S.t + BYTE_US; }
            else { S.sh_busy = 0; S.t_sh = NEVER; S.pend[V_TXC] = 1; }
        }
        if (S.t_reply <= S.t) {
            S.rxd = S.reply[S.ri++];
            if (live && !S.de && S.link) S.pend[V_RX] = 1;
            S.t_reply = S.ri < S.rn ? S.t + BYTE_US : NEVER;
        }
        if (S.t_plant <= S.t) {
            plant();
            S.t_plant += 1000;
            if (live) S.pend[V_TICK] = 1;
            if (S.t >= S.t_trace) { trace(); S.t_trace += 500000; }
            if (S.t >= S.t_end) longjmp(out, 1 + R_RUN);
            if (S.boot && S.vcap - 0.35 < 4.3) {
                if (S.t_ee != NEVER) { S.ee[S.ee_a] ^= (uint8_t)(0x40 | S.ee_d); S.t_ee = NEVER; }
                longjmp(out, 1 + R_BOD);
            }
            if (S.boot && S.wdt_on && S.t - S.wdt_t > 250000) longjmp(out, 1 + R_WDT);
        }
        if (live) dispatch();
        if (S.t > lim) lim = S.t;
    }
    S.t = lim;
    if (live) dispatch();
}

/* ---- hal -------------------------------------------------------------- */
uint8_t hal_reset_cause(void) { return (uint8_t)S.reset_bits; }
void hal_irq_enable(void) { if (!S.inisr) S.ie = 1; advance(1); }
uint8_t hal_irq_save(void) { uint8_t r = (uint8_t)S.ie; S.ie = 0; return r; }
void hal_irq_restore(uint8_t s) { if (!S.inisr) S.ie = s; advance(1); }
void hal_wdt_start(void) { S.wdt_on = 1; S.wdt_t = S.t; }
void hal_wdt_kick(void) { S.wdt_t = S.t; }
uint16_t hal_t1_now(void) { if (!S.inisr) advance(1); return (uint16_t)((S.t - S.t1_base)/T1_TICK_US); }
bool hal_t1_ovf_pending(void) { return S.pend[V_OVF]; }
void hal_motor_duty(uint8_t d) { S.duty = d; }
void hal_sensor_rail(bool on) { S.rail = on; }
void hal_led(bool on) { S.led = on; }
bool hal_pfail(void) { if (!S.inisr) advance(1); return S.pf; }
bool hal_low_foam(void) { return S.lowfoam; }
uint16_t hal_adc_vbat(void) { double v; if (!S.inisr) advance(104); v = S.vbat/0.01953; return (uint16_t)(v > 1023 ? 1023 : v); }
uint16_t hal_adc_motor(void) { double v; if (!S.inisr) advance(104); v = S.amps/0.0488; return (uint16_t)(v > 1023 ? 1023 : v); }
bool hal_ee_busy(void) { if (!S.inisr) advance(1); return S.t_ee != NEVER; }
uint8_t hal_ee_read(uint16_t a) { if (S.t_ee != NEVER) S.ee_clash++; if (!S.inisr) advance(1); return S.ee[a & 1023]; }
void hal_ee_start(uint16_t a, uint8_t d, uint8_t m) {
    if (S.t_ee != NEVER) { S.ee_clash++; return; }
    S.ee_a = a & 1023; S.ee_d = d; S.ee_m = m; S.wear[S.ee_a]++;
    S.t_ee = S.t + (m == EE_ERASE_WRITE ? 3400 : 1800);
    if (!S.inisr) advance(1);
}
void hal_rs485_de(bool on) { if (S.sh_busy && !on) S.sh_bad = 1; S.de = on; }
void hal_uart_put(uint8_t b) {
    if (!S.sh_busy) { S.sh = b; S.sh_busy = 1; S.sh_bad = !S.de; S.t_sh = S.t + BYTE_US; }
    else { S.ub = b; S.ub_full = 1; }
}
void hal_uart_dre_irq(bool on) { S.dre_en = on; if (!S.inisr) advance(1); }

/* ---- scenarios -------------------------------------------------------- */
static void seed_f(int a, double v) { float f = (float)v; memcpy(&S.ee[a], &f, 4); }

static void load(const char *file, const char *name) {
    FILE *f = fopen(file, "r"); char ln[300], w[40], c[20], a[160] = ""; int in = 0; double t; ev_t *e;
    if (!f) { printf("cannot open %s\n", file); exit(2); }
    while (fgets(ln, sizeof ln, f)) {
        char *h = strchr(ln, '#'); if (h) *h = 0;
        if (sscanf(ln, "scenario %39s", w) == 1) { in = !strcmp(w, name); continue; }
        if (!in) continue;
        if (sscanf(ln, " duration %lf", &t) == 1) S.t_end = (long long)(t*1e6);
        else if (sscanf(ln, " cap %lf", &t) == 1) S.cap_uF = t;
        else if (sscanf(ln, " eeprom %19s", c) == 1) {
            if (!strcmp(c, "v18")) {
                double q[6] = {5,0,0,0,0,0};
                sscanf(ln, " eeprom v18 %lf %lf %lf %lf %lf %lf", q,q+1,q+2,q+3,q+4,q+5);
                S.ee[0] = (uint8_t)q[0]; seed_f(4,q[1]); seed_f(8,q[2]); seed_f(12,q[3]); seed_f(16,q[4]); seed_f(20,q[5]);
                S.ee[0x1F] = 0x5A;
            }
        } else if (sscanf(ln, " at %lf %19s %159[^\n]", &t, c, a) >= 2 && nE < 400) {
            e = &E[nE++]; memset(e, 0, sizeof *e); e->t = (long long)(t*1e6); strcpy(e->cmd, c);
            strcpy(e->a, a); sscanf(a, "%lf %lf", &e->x, &e->y);
            if (!strcmp(c, "vfile")) {
                char p[160]; FILE *g; double x, v; sscanf(a, "%159s", p); g = fopen(p, "r");
                if (!g) { printf("cannot open %s\n", p); exit(2); }
                nvf = 0; while (fgets(ln, sizeof ln, g) && nvf < 6000) if (sscanf(ln, "%lf,%lf", &x, &v) == 2) { vf_t[nvf] = x; vf_v[nvf++] = v; }
                fclose(g);
            }
        }
    }
    fclose(f);
    if (!S.t_end) { printf("no scenario %s\n", name); exit(2); }
}

int main(int argc, char **argv) {
    char st[260], cmd[900]; int r, resume = argc > 4;
    FILE *f;
    if (argc < 4) { printf("usage: %s scenarios.txt scenario trace.csv\n", argv[0]); return 2; }
    memset(&S, 0, sizeof S); memset(S.ee, 0xFF, 1024);
    S.cap_uF = 470; S.link = 1; S.t_flow = S.t_flow2 = S.t_hall = S.t_ee = S.t_sh = S.t_reply = NEVER;
    S.reset_bits = RST_POWER; S.rng = 417;
    load(argv[1], argv[2]);
    sprintf(st, "%.250s.state", argv[3]);
    if (resume) {
        f = fopen(st, "rb"); if (!f || fread(&S, sizeof S, 1, f) != 1) return 3; fclose(f);
        tr = fopen(argv[3], "a");
    } else {
        tr = fopen(argv[3], "w");
        fprintf(tr, "t_s,mcu_on,vbat,vcap,pfail,flow_gpm,water_gal,foam_ml,pump_rpm,duty,starts,starts_60s,"
            "disp_flow,disp_set_pct,disp_del_pct,disp_trip_gal,disp_trip_ml,disp_life_gal,disp_life_ml,disp_flags,frames_ok,frames_bad,ee_max_writes\n");
    }
    r = setjmp(out);
    if (r == 0) {
        S.boot = 0; S.t_ovf = NEVER; S.t_boot = NEVER;
        while (S.vcap - 0.35 < 4.45) advance(1000);
        advance(65000);
        S.boot = 1; S.t_boot = S.t; S.t1_base = S.t; S.t_ovf = S.t + T1_WRAP_US;
        app_init();
        for (;;) { advance(100); app_loop(); }
    }
    r--;
    fclose(tr);
    if (r == R_RUN) {
        printf("%-12s water %.1f gal  foam %.0f mL  starts %d  peak %.0f A  frames ok %d bad %d  ee max writes/cell %u  ee clashes %d\n",
            argv[2], S.water_gal, S.foam_ml, S.starts, S.pk_amps, S.fok, S.fbad, maxwear(), S.ee_clash);
        remove(st);
        return 0;
    }
    printf("  %.3f s  %s reset\n", S.t/1e6, r == R_BOD ? "brown-out" : "WATCHDOG");
    S.reset_bits = r == R_BOD ? RST_BOD : RST_WDT;
    S.duty = S.rail = S.led = S.de = S.ie = S.inisr = S.wdt_on = S.dre_en = S.ub_full = S.sh_busy = 0;
    S.t_sh = S.t_flow = S.t_flow2 = S.t_hall = NEVER; memset(S.pend, 0, NVEC);
    S.boot = 0;
    f = fopen(st, "wb"); fwrite(&S, sizeof S, 1, f); fclose(f);
    sprintf(cmd, "\"%s\" \"%s\" \"%s\" \"%s\" resume", argv[0], argv[1], argv[2], argv[3]);
    fflush(stdout);
    return system(cmd) ? 1 : 0;
}
```

## scenarios.txt

[Open the file](inputs/scenarios.txt) · text, 2 KB

```
# FP-6 hostsim scenarios                       E. Gibson 2026-01-29
#
# duration s
# cap uF                         hold-up cap C14, 470 if left out
# eeprom blank | v18 ratio water_gal foam_ml trip_gal trip_ml hours
# at t  vbat V | vramp V ms | vfile file.csv | flow gpm | key FOAM/UP/DOWN/TRIP
#       chatter 0/1 | stall 0/1 | lowfoam 0/1 | link 0/1

scenario bench_sweep            # 0.5 % right across the range, upgraded unit
 duration 1800
 eeprom v18 5 187322.4 2840112 412.5 6190 388.2
 at 0    vbat 13.8
 at 3    flow 3
 at 4    key FOAM
 at 604  flow 5
 at 904  flow 10
 at 1104 flow 20
 at 1304 flow 50
 at 1454 flow 100
 at 1604 flow 150
 at 1754 flow 0

scenario mopup                  # 0.1 %, one or two forestry nozzles
 duration 3000
 eeprom v18 1 20410.9 291340 0 0 61.0
 at 0    vbat 13.6
 at 3    flow 3
 at 4    key FOAM
 at 1204 flow 8
 at 1804 flow 20
 at 2404 flow 40
 at 2904 flow 0

scenario two_lines              # 1.0 %, second line opens then both shut
 duration 600
 eeprom v18 10 88015.0 1650400 120.0 4500 201.4
 at 0    vbat 13.8
 at 3    flow 60
 at 4    key FOAM
 at 120  flow 170
 at 300  flow 20
 at 480  flow 0

scenario crank                  # truck restarted with water running from a second pump
 duration 240
 eeprom v18 5 115661.5 2351180 33.1 610 140.9
 at 0    vbat 12.4
 at 3    flow 25
 at 4    key FOAM
 at 60   vfile crank_unit118.csv
 at 120  vfile crank_unit118.csv
 at 180  vramp 0 40
 at 200  vbat 12.4

scenario faults
 duration 900
 eeprom v18 3 9120.4 150200 0 0 22.8
 at 0    vbat 13.8
 at 3    flow 30
 at 4    key FOAM
 at 100  chatter 1
 at 300  chatter 0
 at 330  link 0
 at 390  link 1
 at 420  stall 1
 at 470  stall 0
 at 480  key FOAM
 at 483  key FOAM
 at 600  lowfoam 1
 at 601  lowfoam 0
 at 660  lowfoam 1
```
