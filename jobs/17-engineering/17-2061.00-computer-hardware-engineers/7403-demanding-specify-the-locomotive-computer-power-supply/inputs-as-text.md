# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-05-04\_Gilbert\_power\_states\_and\_shutdown\_runs.eml

[Open the file](inputs/2026-05-04_Gilbert_power_states_and_shutdown_runs.eml) · email, 2 KB

```
From: Kavita Gilbert <kavita@beargrassrail.com>
To: Richard Khoury <richard@beargrassrail.com>, Hardware <hardware@beargrassrail.com>
Date: Mon, 04 May 2026 16:22:10 -0400
Subject: TS-8 power states and shutdown times

Hi both,

Here is how the firmware handles losing the input, so it can go straight into the power supply work.

The supervisor watches two lines from the supply: INPUT_LOST and HU_LOW.

RIDE. On INPUT_LOST the supervisor does the following inside 200 ms: both accelerator cards gated fully off, camera heaters held off, display dimmed. Everything else stays as it is, infrared included, and all eight cameras keep recording. With no inference to feed, the CPU module settles at 44 W with eight streams (measured, synthetic streams, steady). If the input comes back we go back to RUN and nobody notices.

DOWN. On HU_LOW we give up waiting. Cameras off, 24 V off, files closed, drives flushed, power off. The whole 12 V rail averages 68 W through DOWN, measured at the 12 V input with every board fitted. The supervisor stays on its 4 W the whole time.

I have not put a timer on RIDE. The only thing that moves us from RIDE to DOWN is HU_LOW, so whoever sets that threshold sets how long we hang on. Once DOWN starts it cannot be turned around.

Low input while running: I can read input volts and amps from the supply and switch off card A, card B or both, and dim the display, on any numbers you give me. Nothing is coded for that yet.

Shutdown runs, time from HU_LOW to drives parked, eight streams:

run   start  streams   seconds
  1   cold   8     9.4
  2   warm   8    10.1
  3   warm   8     8.8
  4   cold   8    11.2
  5   warm   8     9.9
  6   warm   8    12.4
  7   cold   8     9.1
  8   warm   8    10.6
  9   warm   8    10.3
 10   cold   8     9.7
 11   warm   8    11.8
 12   warm   8    10.0
 13   cold   8     9.2
 14   warm   8    13.6
 15   warm   8    10.9
 16   cold   8     9.5
 17   warm   8    11.1
 18   warm   8    10.4
 19   cold   8     8.9
 20   warm   8    12.0
 21   warm   8    10.2
 22   cold   8     9.8
 23   warm   8    11.5
 24   warm   8    10.7

Run 14 was real, not a glitch. The drive was in the middle of housekeeping when I pulled the plug.

The switch holds all ports off until I raise PORT_EN. That happens about 9 s after the 12 V comes up, once its settings are loaded.

Thanks,
Kavita
```

## 2026-05-05\_Schmidt\_enclosure\_thermal.eml

[Open the file](inputs/2026-05-05_Schmidt_enclosure_thermal.eml) · email, 1 KB

```
From: Joe Schmidt <joe@beargrassrail.com>
To: Hardware <hardware@beargrassrail.com>
Date: Tue, 05 May 2026 11:47:32 -0400
Subject: TS-8 box: heat and room for the supply

All,

Soak test on the real casting is finished. Heater pads inside, lid on, sealed, no air movement outside, six hours per step. Temperatures are the cold wall at the supply position over the air outside the box.

  Heat inside    Rise
  120 W          13.9 C
  180 W          20.7 C
  240 W          27.6 C

Call it 0.115 C per watt. It stays straight that far and I would not expect much help from being hotter.

That is with the good thermal pad and the fins vertical. I have already taken the fins as deep as the cabinet door allows, so please treat this number as finished.

Room for power: the KR-400 takes the left half of the cold wall. Beside it there is space for HX418 modules standing on edge. Three fit. I tried hard for a fourth and it lands on the CPU module heat spreader. They bolt to the same cold wall as the supply, so give them the same temperature as the supply.

Power harness W3 from the supply to the carrier is made up already: 300 mm, four 16 AWG out and four back, 5.5 milliohm round trip measured with the contacts. The carrier has sense pins at the connector if you want them.

Connectors for cameras, display and sensors are all on the left side as drawn.

Joe
```

## 2026-05-07\_Williams\_KR-400\_supplier\_call.eml

[Open the file](inputs/2026-05-07_Williams_KR-400_supplier_call.eml) · email, 2 KB

```
From: Donna Williams <donna@beargrassrail.com>
To: Bonnie Bradley <bonnie@beargrassrail.com>, Hardware <hardware@beargrassrail.com>
Date: Thu, 07 May 2026 14:05:51 -0400
Subject: KR-400: what Harrod needs from us

Hi Bonnie, hi all,

Good call with Robert Jacobs at Harrod Power Conversion this morning. He is the applications engineer who will own our order. My notes:

- Platform is the KR-400. The KR-600 would be the next size up, but it is 60 mm longer and not released for rail until next year, so Robert would not quote it.
- They build from our specification. He wants the full order code and a value for every set-point in the table at the back of the data sheet. Anything we leave blank ships at the factory default.
- Cards and set-points are fixed before potting. A change after that is a new unit. He was very clear and very nice about it.
- HX418 hold-up modules come from them too, matched to the supply and tested with it.
- Nine supplies. Price is $1,145 each for a four-card build, HX418 modules $188 each. Any card in the list is the same price.
- Seven weeks from an approved specification. The slot he is holding for us closes on Friday 22 May. After that the next one is in August.
- He will test to whatever acceptance limits we write down, at their place, and send the data with each unit. If we do not write any he uses the data sheet.

He asked for one document he can build and test from without having to ring us.

Donna
```

## Harrod\_KR-400\_data\_sheet\_issue\_7.pdf

[Open the file](inputs/Harrod_KR-400_data_sheet_issue_7.pdf) · PDF, 88 KB

```
--- page 1 of 4 ---
HARROD POWER CONVERSION     KR-400 SERIES
KR400-DS Issue 7, February 2026. Harrod Power Conversion, Evansville, Indiana
Page 1
KR-400 Series
Configurable DC input power supply for rolling stock and heavy vehicles. Four output card slots, conduction
cooled, fully potted. 400 W. Data sheet KR400-DS Issue 7, February 2026.
The KR-400 is built to order. The customer chooses the input, the way the input relates to the case, up to four
output cards, how parallel cards share, and the hold-up modules. All set-points are loaded and locked at the factory
before potting.
1. Ratings
Item
Rating
Continuous output, all cards and 5 V auxiliary
together
400 W to 70 °C baseplate, then falling 6 W per °C to 310 W at 85 °C. 85 °C
is the limit
Continuous output at low input, 72 V version
400 W from 50 V up, falling in a straight line to 320 W at 43 V
Temperature and low input together
Use the lower of the two figures, not the product
Short time
110 percent of the continuous figure for up to 30 s
Baseplate operating range
-40 °C to +85 °C
Inrush
Limited to 15 A peak, under 8 A within 20 ms
Reverse input
Survives indefinitely
Case
210 x 150 x 48 mm, 2.3 kg
2. Input versions
Code
Continuous, at the terminals
Surge, 1 s
Transient, 50 µs
48
36 V to 75 V
100 V
2 kV, 100 ohm
72
43 V to 101 V
125 V
2 kV, 100 ohm
110
66 V to 160 V
185 V
2 kV, 100 ohm
Below the transfer voltage (VIN_XFER) the supply stops drawing from the input and runs its outputs from the
hold-up modules, if fitted. It returns to the input when the terminal voltage rises above VIN_XFER plus VIN_HYST.
Outputs are not disturbed by transfer in either direction.

--- page 2 of 4 ---
HARROD POWER CONVERSION     KR-400 SERIES
KR400-DS Issue 7, February 2026. Harrod Power Conversion, Evansville, Indiana
Page 2
3. Input common
Code
Arrangement
Input to case test
G (standard)
Input negative bonded to the case inside the supply
None, bonded
F
Both input poles float from the case. Suppression capacitors to case
are 2 x 4.7 nF
2250 V DC, one minute, each
unit
Input to output isolation is 2250 V DC on all versions.
4. Output cards
Code
Output
Trim range
Continuous
Peak, 10 ms
Output to case and to other cards
12
12 V
11.8 to 12.4 V
15 A
20 A
500 V DC
24
24 V
23 to 26 V
4 A
6 A
500 V DC
48
48 V
45.6 to 50.4 V
5 A
7 A
500 V DC
54
54 V
52 to 57 V
3.5 A
5 A
1500 V AC, one minute
00
Blank
Every unit also has a 5 V auxiliary output, 1.5 A, live whenever there is input or stored energy. It counts toward the
400 W.
All cards: set-point accuracy ±1 percent; line and load regulation together ±0.5 percent; ripple and noise ±0.5
percent; deviation ±2.5 percent for a step of up to half the installed rating, back within regulation in 250 µs. Remote
sense corrects up to 0.5 V of lead drop. Outputs survive a continuous short circuit.
5. Cards in parallel
Two cards of the same voltage in slots 1 and 2, or in slots 3 and 4, may be paralleled. The pair is rated at 28 A
continuous for 12 V cards and twice the single card for peak.
Code
Sharing
Effect on output voltage
D (standard)
Droop
Falls in a straight line with load, 3 percent at the combined nameplate
current (30 A for two 12 V cards). Remote sense is not available
A
Active share line
No droop. Remote sense available
6. Efficiency, input terminals to outputs
Input
100 W
200 W
300 W
400 W
43 V
83.5 %
87.0 %
88.0 %
87.5 %
50 V
84.5 %
88.0 %
88.8 %
88.5 %
74 V
85.0 %
89.0 %
90.2 %
90.0 %
100 V
83.5 %
88.2 %
89.6 %
89.6 %
Typical production figures with mixed cards. Hold-up charging is extra. With outputs enabled and no load the supply
draws 11 W. With the sleep option it draws 2.4 W in sleep, including up to 1 W on the 5 V auxiliary.

--- page 3 of 4 ---
HARROD POWER CONVERSION     KR-400 SERIES
KR400-DS Issue 7, February 2026. Harrod Power Conversion, Evansville, Indiana
Page 3
7. Hold-up module HX418
Each HX418 is a string of eighteen double-layer capacitor cells with balancing. Up to four connect in parallel to the
KR-400 hold-up port. The KR-400 charges them and converts from them.
Item
Value
Capacitance, new, 25 °C
4.0 F per module
Charge setting A
2.70 V per cell, 48.6 V. Module temperature up to 65 °C
Charge setting B
2.30 V per cell, 41.4 V. Module temperature up to 85 °C
Lowest working voltage
20 V
Capacitance at end of life, 10 years within the limits of the
setting
80 percent of new
Capacitance at -25 °C
95 percent of the 25 °C figure
Largest discharge
150 W per module
Hold-up port to outputs, efficiency
92 percent
Leakage
0.15 W per module, held charged
Size
180 x 62 x 70 mm, 0.85 kg
8. Signals
Signal
Meaning
INPUT_LOST
Input below VIN_XFER, outputs running from hold-up. Follows within 1 ms
INPUT_LIMIT
Input current has reached ICL. The charger is throttled back to zero first. Outputs are never cut back
by ICL, so a load above the limit keeps drawing and the flag stays up
HU_LOW
Hold-up port voltage has fallen to the HU_LOW set-point
PWR_OK
12 V in regulation, after T_POK. Falls 3 ms before 12 V leaves regulation
PMBus
Input volts and amps at the terminals, output volts and amps, baseplate temperature, hold-up
voltage. Output enable for each card
9. Set-points
Name
What it sets
Range
Factory default
VIN_XFER
Transfer to hold-up, terminal volts, falling
43.0 to 60.0 V
43.0 V
VIN_HYST
Rise above VIN_XFER needed to return to input
1.0 to 6.0 V
1.5 V
ICL
Input current limit (charger throttle and flag)
5.0 to 12.0 A
12.0 A
CHG_W
Hold-up charge power, taken at the hold-up port.
Charger efficiency 90 percent
25 to 200 W
25 W
HU_LOW
Hold-up port volts at which HU_LOW is raised
20.0 to 48.0 V
30.0 V
V12, V24, V48,
V54
Output voltage, each card or pair
Trim range of card
Nominal
T_12, T_24,
T_PoE
Delay from 5 V auxiliary valid to each output enabled.
T_PoE is the 48 V or 54 V card
0 to 5000 ms
0 ms
T_POK
Delay from 12 V in regulation to PWR_OK
20 to 500 ms
20 ms

--- page 4 of 4 ---
HARROD POWER CONVERSION     KR-400 SERIES
KR400-DS Issue 7, February 2026. Harrod Power Conversion, Evansville, Indiana
Page 4
10. Order code
KR400-[input][common]-[slot 1].[slot 2].[slot 3].[slot 4]-[share]-[HX modules][charge
setting]-[sleep]
Share is D or A. HX modules 0 to 4, charge setting A or B, 0 with no letter if none. Sleep is Z with the sleep option or
N without. Sleep turns the output cards off on command and leaves the 5 V auxiliary live. Example for a transit bus
door controller: KR400-48G-24.24.00.00-D-1A-N.
```

## RFW2043\_site\_visit\_notes\_2026-04.docx

[Open the file](inputs/RFW2043_site_visit_notes_2026-04.docx) · Word document, 38 KB

#### Site visit notes, RFW 2043, Lebanon Junction shop

Anthony Jackson, 1 and 2 April 2026. With Crystal Boyd (RFW electrical) both days. Carl Rios stopped by Thursday.

##### What we went for

Fit check for the P1 prototype, measure the cable path, log the battery voltage during engine starts, ride one trip to New Haven and back with four cameras.

##### Wednesday 1 April

- Arrived 8:40. 2043 on track 3, shut down since Tuesday night for a brake shoe change. Battery at the panel 63.4 V engine off, all 32 cells watered in March per the card on the door.

- Circuit we have been given is position 17 on the left-hand panel, marked SPARE. 10 A two-pole, existing 14 AWG pair, both ends tagged 17P and 17N. Crystal confirms nothing else is on it. Pair is in good shape, no splices I could find.

- Cable path from the breaker to our connector: down the cabinet, under the cab floor and back up. Measured with the tape on a pull string, 62 ft one way. It looks like 15 ft if you just stand there. No shorter route that Crystal would allow.

- P1 hung on the temporary bracket. Clearance to the door is 31 mm with the mating connectors on, so right-angle M12s would help at cameras 5 and 6.

- Cabinet air was 71 °F with the doors open. They tell me it is brutal in August.

- P1 powered from position 17 at 10:15. Came up fine, four cameras recording.

- Crystal did her inspection walk while we were on and called me over to the ground lamps at the top of the panel. Negative lamp was dark and the positive lamp was at full brightness. I pulled our input connector and the two lamps came back to an even dull glow. Plugged in again and they went back the same way. The machinist on shift said 2043 has had a wandering ground since winter and they have been chasing it in the sander wiring, so I wrote it down as theirs and left P1 running for the afternoon.

- Vandal shield on the long hood camera needs a longer screw, M5 x 20.

##### Thursday 2 April

- Logger clipped on at the panel lugs, position 17, with P1 disconnected so we only see the locomotive. File is RFW2043_start_log_2026-04-02.csv. First start at 6:52 after the unit sat all night, then three more through the morning with the engine warm. Cabinet 58 °F at the first start. All four caught on the first attempt.

- Rode the 9:30 to New Haven. Video is clean. Two restarts of P1, both when they shut down and restarted the engine. Expected, P1 has no stored energy.

- Running voltage steady at 73 to 74 V on the trip. Hostler says if the auxiliary generator quits they bring it home on the battery, and he has seen it under 55 by the time they get in.

- Carl asked again whether the box will nag them about the battery. Told him we have a parked limit and will meet it.

##### To do

| **Item**                            | **Who** | **Status**      |
|-------------------------------------|---------|-----------------|
| Right-angle M12 for cameras 5 and 6 | Joe     | Open            |
| Longer shield screws                | Anthony | Done 6 Apr      |
| Send start log to Richard           | Anthony | Done 3 Apr      |
| Write up engine start requirement   | Richard | Done, SRS Rev C |
| Label for breaker position 17       | Crystal | Open            |

## RFW2043\_start\_log\_2026-04-02.csv

[Open the file](inputs/RFW2043_start_log_2026-04-02.csv) · CSV table, 401 KB

| # RFW 2043 GP38-2 | battery voltage during engine start | 2 April 2026 | A. Jackson |   |
|---|---|---|---|---|
| # Measured at panel lugs position 17 | TS-8 not connected. 100 samples/s. Logger triggers 5 s before starter contact |   |   |   |
| # starter = auxiliary contact on starter contactor | 1 = engaged |   |   |   |
| start\_no | clock | t\_s | v\_panel | starter |
| 1 | 06:52 | -5.00 | 62.99 | 0 |
| 1 | 06:52 | -4.99 | 62.90 | 0 |
| 1 | 06:52 | -4.98 | 63.04 | 0 |
| 1 | 06:52 | -4.97 | 62.79 | 0 |
| 1 | 06:52 | -4.96 | 63.17 | 0 |
| 1 | 06:52 | -4.95 | 62.87 | 0 |
| 1 | 06:52 | -4.94 | 62.72 | 0 |
| 1 | 06:52 | -4.93 | 63.41 | 0 |
| 1 | 06:52 | -4.92 | 62.97 | 0 |
| 1 | 06:52 | -4.91 | 62.74 | 0 |
| 1 | 06:52 | -4.90 | 62.80 | 0 |
| 1 | 06:52 | -4.89 | 62.82 | 0 |
| 1 | 06:52 | -4.88 | 63.01 | 0 |
| 1 | 06:52 | -4.87 | 62.86 | 0 |
| 1 | 06:52 | -4.86 | 62.84 | 0 |
| 1 | 06:52 | -4.85 | 62.71 | 0 |
| 1 | 06:52 | -4.84 | 62.81 | 0 |
| 1 | 06:52 | -4.83 | 62.47 | 0 |
| 1 | 06:52 | -4.82 | 63.09 | 0 |
| 1 | 06:52 | -4.81 | 62.72 | 0 |
| 1 | 06:52 | -4.80 | 63.30 | 0 |
| 1 | 06:52 | -4.79 | 63.08 | 0 |
| 1 | 06:52 | -4.78 | 63.12 | 0 |
| 1 | 06:52 | -4.77 | 63.06 | 0 |
| 1 | 06:52 | -4.76 | 62.97 | 0 |
| 1 | 06:52 | -4.75 | 62.85 | 0 |
| 1 | 06:52 | -4.74 | 62.74 | 0 |
| 1 | 06:52 | -4.73 | 62.50 | 0 |
| 1 | 06:52 | -4.72 | 63.41 | 0 |
| 1 | 06:52 | -4.71 | 62.88 | 0 |
| 1 | 06:52 | -4.70 | 62.96 | 0 |
| 1 | 06:52 | -4.69 | 62.78 | 0 |
| 1 | 06:52 | -4.68 | 62.52 | 0 |
| 1 | 06:52 | -4.67 | 63.05 | 0 |
| 1 | 06:52 | -4.66 | 63.05 | 0 |
| 1 | 06:52 | -4.65 | 63.19 | 0 |
| 1 | 06:52 | -4.64 | 63.16 | 0 |
| 1 | 06:52 | -4.63 | 63.09 | 0 |
| 1 | 06:52 | -4.62 | 63.03 | 0 |
| 1 | 06:52 | -4.61 | 62.57 | 0 |
| 1 | 06:52 | -4.60 | 63.01 | 0 |
| 1 | 06:52 | -4.59 | 62.65 | 0 |
| 1 | 06:52 | -4.58 | 63.32 | 0 |
| 1 | 06:52 | -4.57 | 62.91 | 0 |
| 1 | 06:52 | -4.56 | 62.89 | 0 |
| 1 | 06:52 | -4.55 | 62.63 | 0 |
| 1 | 06:52 | -4.54 | 62.90 | 0 |
| 1 | 06:52 | -4.53 | 63.09 | 0 |
| 1 | 06:52 | -4.52 | 62.79 | 0 |
| 1 | 06:52 | -4.51 | 62.63 | 0 |
| 1 | 06:52 | -4.50 | 62.70 | 0 |
| 1 | 06:52 | -4.49 | 62.67 | 0 |
| 1 | 06:52 | -4.48 | 63.03 | 0 |
| 1 | 06:52 | -4.47 | 63.32 | 0 |
| 1 | 06:52 | -4.46 | 62.91 | 0 |
| 1 | 06:52 | -4.45 | 62.66 | 0 |

… (17,944 more rows in the original file)

## RFW\_M-310\_Applied\_Equipment\_Electrical\_Rules.pdf

[Open the file](inputs/RFW_M-310_Applied_Equipment_Electrical_Rules.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
ROLLING FORK & WESTERN RAILWAY     RULE M-310
Effective 1 October 2024
Page 1
Applied Equipment, Electrical Rules
Rolling Fork & Western Railway, Mechanical Department, Lebanon Junction, Kentucky
Rule M-310, effective 1 October 2024. Applies to any electrical or electronic equipment added to an RFW locomotive by the
railway or by a supplier. Issued by Carl Rios, Chief Mechanical Officer. Questions to Crystal Boyd, Electrical Supervisor.
1. General
1.1 Equipment is accepted by locomotive class. Acceptance on one GP38-2 covers units 2041 to 2047.
1.2 The supplier gives RFW a one-line wiring diagram, the worst steady current, and the weight before the first installation.
1.3 Nothing applied under this rule may stop a locomotive from starting, moving or braking.
2. Locomotive supply
2.1 The low voltage supply is a 32-cell lead-acid battery, nominally 64 V, charged by an auxiliary generator regulated at 74 V.
Condition
At the panel
Engine running, normal
72 V to 76 V
Continuous limits, any condition except engine start
50 V to 82 V
Voltage regulator fault, until it trips
up to 110 V for 1 s
Contactor and relay coil transients
1.5 kV peak, 50 µs, 100 ohm source, either polarity
Reverse connection
Equipment shall survive without damage
3. Circuits
3.1 Applied equipment is fed from the spare positions on the left-hand electrical panel. Each is a two-pole 10 A breaker with a
14 AWG pair already pulled.
3.2 Continuous current is held to 80 percent of the breaker rating at every voltage in the continuous range in 2.1 table.
Continuous means three minutes or longer.
3.3 One piece of equipment, one breaker. Positions are not combined. Breaker ratings are not changed and new cable is not
pulled, because the conduit under the cab floor is full.
3.4 Inrush when the breaker is closed: not over 20 A peak, and under 10 A within 50 ms.
4. Engine starting
4.1 GP38-2 units start electrically from the same battery that feeds applied equipment.
4.2 Crews may hold the starter for up to 15 seconds in one attempt. Two minutes are allowed between attempts. After three
attempts the crew stops and calls the shop.
4.3 In winter it is normal for a start to use the whole of the 15 seconds. Applied equipment shall not be switched off by the crew
for starting.
5. Parked drain
5.1 Applied equipment takes not more than 2 ampere-hours a day from the battery when the locomotive is laid over.
6. Wiring and terminals
6.1 Ring terminals, crimped with a calibrated tool, at every stud. No push-on terminals.
6.2 Both ends of each conductor carry the circuit tag.
6.3 Cable within 150 mm of a traction motor lead crosses it at a right angle.

--- page 2 of 2 ---
ROLLING FORK & WESTERN RAILWAY     RULE M-310
Effective 1 October 2024
Page 2
6.4 Locomotive cable to AAR practice, 600 V insulation, for any new conductor inside the cabinet.
6.5 Shield braid is landed at the equipment end with a full-circle clamp.
7. Mounting
7.1 Grade 5 or better fasteners with lock nuts or lock washers. No sheet metal screws.
7.2 Metal cases are bonded to the carbody with a braid not longer than 300 mm.
7.3 Equipment does not block access to the ground lamps, the test panel or any breaker.
8. Radio
8.1 Applied equipment shall not open squelch on the locomotive radio on any AAR channel with the antenna as installed.
9. Inspection
9.1 At each periodic inspection the electrician checks the battery ground lamps with applied equipment connected and records
the result on Form M-14. Equipment that shows a ground is cut out at its breaker and tagged until it is cleared.
9.2 Equipment is opened only by the supplier or by a person the supplier has trained.
10. Records
10.1 The supplier leaves one printed copy of the wiring diagram in the cabinet pocket and sends one to the Electrical
Supervisor.
```

## TS8-LL-004\_Rev4\_Load\_List.xlsx

[Open the file](inputs/TS8-LL-004_Rev4_Load_List.xlsx) · Excel workbook, 11 KB

**Sheet: Cover**

| TS8-LL-004  TS-8 Load List |   |   |   |
|---|---|---|---|
| Rev | Date | By | Change |
| 1 | 2026-01-14 | RK | P1, four cameras |
| 2 | 2026-02-06 | RK | Measured drive and switch figures |
| 3 | 2026-03-23 | RK | CPU and accelerator figures replaced with bench run of 19 March |
| 4 | 2026-04-27 | RK | Cameras to eight, thermal imager, crash memory and modem added. Second drive added |
| Watts are at the item. Converter losses on the carrier are not in here (see SRS SR-23). |   |   |   |
| Sustained = worst steady figure. Peak = worst short figure, all items taken at once unless someone can show otherwise. |   |   |   |
| Not rolled up by rail or by state. That belongs with the power supply specification. |   |   |   |

**Sheet: 12V**

| 12 V direct loads |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Item | Qty | Rail | Typical W each | Sustained W each | Peak W each | Peak lasts | Basis | Note |
| CPU module CHM-7, 45 W setting | 1 | 12 V | 36.5 | 43.4 |   | see extract | Bench 19 Mar, stage 5 | Short-time figures in component extracts |
| Accelerator VA-30, cards A and B | 2 | 12 V | 12 | 15.2 |   | see extract | Bench 19 Mar, stage 5 |   |
| Ethernet switch NS-8P, logic only | 1 | 12 V | 7.1 | 8.5 | 9 | 1 s | Measured | Camera power is on the other tab |
| Crash-hardened memory | 1 | 12 V | 5.2 | 7 | 10 | 50 ms | Maker |   |
| Stirrer fans, internal | 2 | 12 V | 1.9 | 2.4 | 2.4 |   | Measured | Start-up surge is over before anything else is on |

**Sheet: Carrier 3V3 5V**

| Loads on carrier converters (watts at the item) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Item | Qty | Rail | Typical W each | Sustained W each | Peak W each | Peak lasts | Basis | Note |
| Recording drive, NVMe | 2 | 3.3 V | 5 | 7.2 | 11 | 10 ms | Measured, eight-stream write | Includes power-loss capacitors |
| LTE/5G modem | 1 | 3.3 V | 3.1 | 5.5 | 10.5 | 5 ms | Maker | Peak is transmit burst |
| GNSS receiver | 1 | 3.3 V | 0.5 | 0.6 | 0.6 |   | Maker |   |
| Wi-Fi radio | 1 | 3.3 V | 1.2 | 2.5 | 4 | 5 ms | Maker | Yard offload |
| Carrier logic and clocks | 1 | 3.3 V | 3.6 | 4 | 4.5 |   | Measured |   |
| USB, audio, keypad | 1 | 5 V | 2.2 | 4.5 | 6 | 100 ms | Estimate |   |

**Sheet: 24V**

| 24 V field loads |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Item | Qty | Rail | Typical W each | Sustained W each | Peak W each | Peak lasts | Basis | Note |
| Cab display CD-10, full brightness | 1 | 24 V | 20 | 26 | 28 | 1 s | Maker | 14 W dimmed, still readable |
| Sensors: door, horn, bell, hand brake | 1 | 24 V | 4 | 6 | 6 |   | Measured on P1 |   |

**Sheet: 48V PoE**

| Cameras on 48 V PoE (watts at the camera) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Camera | Position | Model | PoE class | Base W | Infrared adds W | Heater adds W | Cable m | Card |
| 1 | Nose, left | EC-62 | 4 | 11.2 | 5.3 | 8 | 18 | A |
| 2 | Nose, right | EC-62 | 4 | 11.2 | 5.3 | 8 | 18 | A |
| 3 | Cab roof, forward | EC-62 | 4 | 11.2 | 5.3 | 8 | 14 | A |
| 4 | Nose, thermal imager | TL-9 | 4 | 17.6 | 0 | 5.4 | 17 | A |
| 5 | Cab side, left | EC-62 | 4 | 11.2 | 5.3 | 8 | 14 | B |
| 6 | Long hood, rear | EC-62 | 4 | 11.2 | 5.3 | 8 | 24 | B |
| 7 | Cab interior, control stand | IC-20 | 3 | 6.8 | 2.4 | 0 | 7 | B |
| 8 | Cab interior, helper side | IC-20 | 3 | 6.8 | 2.4 | 0 | 9 | B |
| Cable is shielded Cat 5e, 24 AWG, power on two pairs. |   |   |   |   |   |   |   |   |
| Heaters are thermostatic in the camera. The switch can also tell the camera to hold them off. |   |   |   |   |   |   |   |   |

**Sheet: 5V standby**

| 5 V standby |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Item | Qty | Rail | Typical W each | Sustained W each | Peak W each | Peak lasts | Basis | Note |
| Supervisor board, system running | 1 | 5VSB | 3.2 | 4 | 4 |   | Measured |   |
| Supervisor board, PARKED | 1 | 5VSB | 0.7 | 0.8 | 1 |   | Measured | CPU module standby draw included |

## TS8-P1-PWR\_Rev2\_block\_diagram.pdf

[Open the file](inputs/TS8-P1-PWR_Rev2_block_diagram.pdf) · PDF, 26 KB

```
RFW panel
position 17
10 A 2-pole
F1 10 A
D1 TVS
U1 buck
74 V to 24 V
non-isolated
U2 buck
24 V to 12 V
15 A
U3 boost
24 V to 48 V
3 A
24 V direct
U4 LDO
5 V standby
Carrier, CPU,
accelerators
NS-8P switch
and cameras
Display,
sensors
17P
12 V
48 V
24 V
17N
0 V
carrier standoffs to case (4 places)
TS-8 P1 prototype, power block diagram
TS8-P1-PWR sheet 1 of 1, Rev 2, 9 March 2026, R. Khoury
Notes
1. P1 only. U1 to U4 are evaluation boards. Production supply replaces everything between F1 and the loads.
2. Case is bonded to the carbody with a 10 in braid per RFW M-310 section 7.2.
3. No stored energy on P1.
```

## TS8-SRS-001\_RevC\_System\_Requirements.docx

[Open the file](inputs/TS8-SRS-001_RevC_System_Requirements.docx) · Word document, 41 KB

System Requirements Specification, TS8-SRS-001, Revision C, 24 April 2026

Prepared by Richard Khoury. Approved by Bonnie Bradley.

| **Rev** | **Date**    | **By**    | **Change**                                                                                               |
|---------|-------------|-----------|----------------------------------------------------------------------------------------------------------|
| A       | 12 Jan 2026 | R. Khoury | First issue for P1 prototype, four cameras                                                               |
| B       | 2 Mar 2026  | R. Khoury | Camera count to eight. Thermal imager added. Second accelerator card added                               |
| C       | 24 Apr 2026 | R. Khoury | Service order, engine start and shutdown requirements added after the RFW site visit. Parked drain added |

#### 1. Scope

This document sets the requirements for the TS-8, a sealed computer that records eight cameras on a road-switcher locomotive and runs track and right-of-way vision on the same streams. The first customer is the Rolling Fork & Western Railway (RFW), for seven GP38-2 locomotives, units 2041 to 2047. Build quantity is nine, including two spares.

The power supply has its own specification, TS8-PSS-001, which is called up here and is not yet issued.

#### 2. Reference documents

| **Document**         | **Title**                                                                      |
|----------------------|--------------------------------------------------------------------------------|
| RFW M-310            | Applied Equipment, Electrical Rules, locomotives                               |
| TS8-LL-004           | TS-8 load list, Rev 4                                                          |
| TS8-PSS-001          | TS-8 power supply specification (to be issued)                                 |
| TS8-ICD-002          | Camera harness and connector interface                                         |
| IEEE 802.3           | Ethernet, including power over Ethernet                                        |
| EN 50155 / IEC 60571 | Electronic equipment on rolling stock, used for guidance where M-310 is silent |

#### 3. System description

One sealed, fanless enclosure mounts in the electrical cabinet behind the cab. Two small internal fans stir the air inside the box and do not exchange it. The enclosure holds the CPU module, two accelerator cards, recording drives, crash-hardened memory, an eight-port powered Ethernet switch, the cellular and GNSS radios, a supervisor board that is always powered, and the power supply with its stored-energy modules. Eight cameras are powered over their Ethernet cables. A cab display and a small set of 24 V sensors are powered from the box over field wiring.

Accelerator card A runs the streams from cameras 1 to 4. Card B runs cameras 5 to 8. The CPU module decodes all eight, writes the recordings and hosts the operating system. It ships at the 45 W processor limit setting.

#### 4. Operating states

| **State**    | **When**                                         | **What is on**                                            |
|--------------|--------------------------------------------------|-----------------------------------------------------------|
| PARKED       | Locomotive laid over, TS-8 not recording         | Supervisor board only. Wakes on reverser, key or schedule |
| RUN          | Engine running or locomotive moving              | Everything                                                |
| ENGINE START | Starter engaged                                  | Recording on all eight cameras. See SR-31                 |
| SHUTDOWN     | Input lost and not coming back, or commanded off | Files closed, drives flushed, then off                    |

#### 5. Performance

| **ID** | **Requirement**                                                                                                                                                                                                        |
|--------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| SR-01  | Record eight cameras at 1920 x 1080, 30 frames per second, H.265, with audio from the two cab cameras.                                                                                                                 |
| SR-02  | Keep at least 14 days of recordings on the main drives and the last 12 hours in crash-hardened memory.                                                                                                                 |
| SR-03  | Run track and right-of-way inference on all eight streams at the full 30 frames per second. No frame skipping.                                                                                                         |
| SR-04  | Inference shall be available on all eight cameras whenever the locomotive is moving, over the whole continuous input range in SR-21. This includes moving on battery after a charging failure.                         |
| SR-05  | Alert latency from frame capture to cab display not more than 250 ms.                                                                                                                                                  |
| SR-06  | Full service within 3 minutes of wake from PARKED. Stored energy fully charged within 5 minutes of wake, starting from empty.                                                                                          |
| SR-07  | Order of service when not everything can be kept: (1) recording, all eight cameras; (2) crash-hardened memory; (3) cab display, which may be dimmed; (4) inference on cameras 1 to 4; (5) inference on cameras 5 to 8. |
| SR-08  | Camera window heaters run whenever the camera asks for them, generally below 5 °C. They may be interrupted for not more than 60 seconds in any 10 minutes, or the windows ice.                                         |
| SR-09  | Camera infrared illumination may be on at any temperature. Tunnels and dark cabs do not follow the season.                                                                                                             |

#### 6. Environment

| **ID** | **Requirement**                                                                                                                                    |
|--------|----------------------------------------------------------------------------------------------------------------------------------------------------|
| SR-10  | Operating: -25 °C to +55 °C air in the electrical cabinet, outside the TS-8 enclosure. The upper figure already includes sun load and engine heat. |
| SR-11  | Storage: -40 °C to +85 °C, unpowered, stored energy discharged.                                                                                    |
| SR-12  | Shock and vibration: IEC 61373 Category 1, Class B.                                                                                                |
| SR-13  | Sealing: IP65 with all connectors mated. No vents, filters or external fans. RFW will not clean filters.                                           |
| SR-14  | Altitude: to 2,000 m.                                                                                                                              |
| SR-15  | Design life: 10 years at 5,500 operating hours a year, with no scheduled internal replacement.                                                     |

#### 7. Electrical

| **ID** | **Requirement**                                                                                                                                                                                                               |
|--------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| SR-20  | Power comes from the locomotive battery and auxiliary generator circuit. Locomotive-side conditions are set by RFW M-310.                                                                                                     |
| SR-21  | Continuous input range: 50 V to 82 V DC, measured at the locomotive panel.                                                                                                                                                    |
| SR-22  | Internal and field outputs: 12 V to the carrier board, which makes its own 3.3 V and 5 V; 5 V standby to the supervisor; power for the eight-port Ethernet switch; 24 V for the display and sensors. Loads are in TS8-LL-004. |
| SR-23  | The carrier board converters run at 90 percent efficiency across their working load. Load list figures for 3.3 V and 5 V items are at the item, not at 12 V.                                                                  |
| SR-24  | Discrete inputs from locomotive control wiring are optically isolated on the I/O board and draw nothing from the power supply.                                                                                                |
| SR-25  | The supervisor reads the power supply over PMBus and can command cards, cameras and the display off or to reduced power within 200 ms.                                                                                        |
| SR-26  | Field wiring outputs shall survive a continuous short circuit without affecting recording on the remaining cameras.                                                                                                           |

#### 8. Engine start and loss of power

| **ID** | **Requirement**                                                                                                                                                                                             |
|--------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| SR-30  | Loss of input at any moment shall not corrupt or lose recorded video. The system closes its files and shuts down in order.                                                                                  |
| SR-31  | Recording on all eight cameras shall carry on without a gap through an engine start attempt made within RFW rules. Inference is not required while the starter is engaged. The display shall stay readable. |
| SR-32  | SR-30 and SR-31 apply to a TS-8 at the end of its design life and at any operating temperature.                                                                                                             |
| SR-33  | SR-31 applies to each start attempt in a permitted series, including the last.                                                                                                                              |
| SR-34  | The design time for an orderly shutdown is the longest observed run plus 25 percent.                                                                                                                        |

#### 9. Mechanical

| **ID** | **Requirement**                                                                      |
|--------|--------------------------------------------------------------------------------------|
| SR-40  | Enclosure 420 x 300 x 180 mm. Heat leaves through the rear cold wall.                |
| SR-41  | All power and field connectors on the left side. D-coded or X-coded M12 for cameras. |
| SR-42  | Finished weight not more than 17 kg.                                                 |
| SR-43  | Internal temperature of the cold wall not more than 85 °C at any time.               |

#### 10. Service

| **ID** | **Requirement**                                                                                                        |
|--------|------------------------------------------------------------------------------------------------------------------------|
| SR-50  | A trained electrician can exchange the unit in 30 minutes with hand tools.                                             |
| SR-51  | Faults reported to the supervisor: input lost, input limit reached, output fault, stored energy low, over-temperature. |
| SR-52  | Parked drain from the locomotive battery is within RFW M-310 with the TS-8 in PARKED.                                  |

## TS8\_P1\_bench\_run\_2026-03-19.csv

[Open the file](inputs/TS8_P1_bench_run_2026-03-19.csv) · CSV table, 149 KB

| # TS-8 P1 bench run | Beargrass Rail Electronics | 19 March 2026 | R. Khoury |   |   |   |
|---|---|---|---|---|---|---|
| # Supply 12.00 V bench unit. Three hall probes | 1 s averages. Room 22 C | cold wall 31 C at end of run |   |   |   |   |
| # Cameras on the bench: 4 | full 1080p30. Streams split evenly between accelerator cards A and B | inference 30 fps | CPU limit 45 W |   |   |   |
| # i\_cpu = CPU module | i\_accel = both accelerator cards together | i\_rest = everything else on 12 V as fitted to P1 (one drive | no crash memory | no modem) |   |   |
| time | stage | streams | v\_12 | i\_cpu\_A | i\_accel\_A | i\_rest\_A |
| 13:04:00 | 1 | 0 | 12.001 | 1.808 | 0.966 | 1.750 |
| 13:04:01 | 1 | 0 | 12.006 | 1.837 | 0.971 | 1.831 |
| 13:04:02 | 1 | 0 | 12.006 | 1.896 | 0.987 | 1.780 |
| 13:04:03 | 1 | 0 | 12.000 | 1.921 | 0.987 | 1.791 |
| 13:04:04 | 1 | 0 | 12.009 | 1.966 | 1.014 | 1.748 |
| 13:04:05 | 1 | 0 | 12.002 | 2.142 | 1.000 | 1.749 |
| 13:04:06 | 1 | 0 | 12.003 | 2.140 | 1.072 | 1.769 |
| 13:04:07 | 1 | 0 | 11.990 | 2.011 | 1.013 | 1.811 |
| 13:04:08 | 1 | 0 | 11.998 | 2.118 | 0.966 | 1.770 |
| 13:04:09 | 1 | 0 | 12.008 | 2.221 | 1.023 | 1.786 |
| 13:04:10 | 1 | 0 | 11.997 | 2.281 | 1.013 | 1.798 |
| 13:04:11 | 1 | 0 | 11.993 | 2.327 | 1.009 | 1.802 |
| 13:04:12 | 1 | 0 | 12.008 | 2.190 | 0.996 | 1.805 |
| 13:04:13 | 1 | 0 | 12.005 | 2.315 | 1.039 | 1.852 |
| 13:04:14 | 1 | 0 | 11.992 | 2.306 | 1.003 | 1.836 |
| 13:04:15 | 1 | 0 | 11.998 | 2.244 | 0.896 | 1.788 |
| 13:04:16 | 1 | 0 | 12.014 | 2.333 | 0.964 | 1.799 |
| 13:04:17 | 1 | 0 | 11.999 | 2.481 | 0.896 | 1.810 |
| 13:04:18 | 1 | 0 | 12.009 | 2.299 | 0.960 | 1.811 |
| 13:04:19 | 1 | 0 | 11.997 | 2.362 | 0.980 | 1.820 |
| 13:04:20 | 1 | 0 | 11.998 | 2.289 | 1.037 | 1.788 |
| 13:04:21 | 1 | 0 | 11.996 | 2.467 | 0.994 | 1.845 |
| 13:04:22 | 1 | 0 | 12.001 | 2.340 | 1.001 | 1.798 |
| 13:04:23 | 1 | 0 | 11.996 | 2.451 | 0.941 | 1.780 |
| 13:04:24 | 1 | 0 | 12.000 | 2.271 | 0.967 | 1.798 |
| 13:04:25 | 1 | 0 | 11.995 | 2.458 | 1.012 | 1.783 |
| 13:04:26 | 1 | 0 | 12.002 | 2.534 | 1.004 | 1.819 |
| 13:04:27 | 1 | 0 | 11.991 | 2.438 | 0.991 | 1.814 |
| 13:04:28 | 1 | 0 | 12.000 | 2.334 | 1.033 | 1.842 |
| 13:04:29 | 1 | 0 | 11.995 | 2.421 | 0.979 | 1.785 |
| 13:04:30 | 1 | 0 | 11.993 | 2.390 | 1.018 | 1.785 |
| 13:04:31 | 1 | 0 | 12.008 | 2.414 | 0.948 | 1.873 |
| 13:04:32 | 1 | 0 | 11.998 | 2.311 | 1.032 | 1.821 |
| 13:04:33 | 1 | 0 | 12.004 | 2.447 | 0.992 | 1.740 |
| 13:04:34 | 1 | 0 | 11.994 | 2.453 | 1.087 | 1.830 |
| 13:04:35 | 1 | 0 | 11.993 | 2.459 | 0.993 | 1.813 |
| 13:04:36 | 1 | 0 | 11.998 | 2.404 | 1.016 | 1.807 |
| 13:04:37 | 1 | 0 | 12.002 | 2.481 | 0.955 | 1.781 |
| 13:04:38 | 1 | 0 | 12.009 | 2.528 | 0.989 | 1.820 |
| 13:04:39 | 1 | 0 | 12.004 | 2.296 | 0.947 | 1.788 |
| 13:04:40 | 1 | 0 | 12.000 | 2.542 | 0.987 | 1.817 |
| 13:04:41 | 1 | 0 | 12.004 | 2.477 | 0.995 | 1.788 |
| 13:04:42 | 1 | 0 | 12.008 | 2.403 | 1.007 | 1.767 |
| 13:04:43 | 1 | 0 | 12.003 | 2.331 | 0.973 | 1.830 |
| 13:04:44 | 1 | 0 | 12.000 | 2.559 | 1.051 | 1.821 |
| 13:04:45 | 1 | 0 | 12.002 | 2.580 | 1.008 | 1.831 |
| 13:04:46 | 1 | 0 | 12.004 | 2.386 | 0.984 | 1.791 |
| 13:04:47 | 1 | 0 | 11.996 | 2.494 | 1.094 | 1.821 |
| 13:04:48 | 1 | 0 | 11.991 | 2.475 | 0.990 | 1.804 |
| 13:04:49 | 1 | 0 | 11.993 | 2.378 | 1.005 | 1.798 |
| 13:04:50 | 1 | 0 | 11.999 | 2.544 | 1.016 | 1.827 |
| 13:04:51 | 1 | 0 | 12.011 | 2.521 | 1.020 | 1.819 |
| 13:04:52 | 1 | 0 | 12.006 | 2.405 | 0.967 | 1.791 |
| 13:04:53 | 1 | 0 | 11.993 | 2.511 | 0.965 | 1.807 |
| 13:04:54 | 1 | 0 | 12.001 | 2.365 | 0.977 | 1.813 |

… (3,845 more rows in the original file)

## TS8\_component\_data\_power\_pages.pdf

[Open the file](inputs/TS8_component_data_power_pages.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
BEARGRASS RAIL ELECTRONICS     TS-8 COMPONENT DATA
Compiled 28 April 2026 for the TS-8 power supply work
Page 1
TS-8 component data, power pages only
Collected by Richard Khoury, 28 April 2026, from the makers' current manuals. Only the pages that bear on power
are copied here.
1. CPU module, Fennimore Embedded CHM-7 (manual 3.2, section 5)
Single 12 V supply plus 5 V standby. The 12 V input shall stay within 11.4 V and 12.6 V at the module connector,
with ripple, load steps and wiring drop included.
Processor limit setting
Steady, whole module
Boost, up to 28 s
Peak, up to 10 ms
28 W
43 W
66 W
112 W
45 W
62 W
88 W
138 W
60 W
79 W
108 W
164 W
Figures are the most the module will draw at its 12 V input, memory and module converters included. The limit is
enforced by the module. Below the limit, draw follows the work. Expect about 6 percent more for the same work with
the heat spreader at 80 °C than at 30 °C, up to the limit.
5 V standby shall be valid for at least 50 ms before 12 V is applied. The power good input shall rise not sooner than
100 ms after 12 V is in range, and shall fall at least 2 ms before 12 V leaves range.
2. Accelerator card, Vireo VA-30 (data brief, March 2026)
Item
Value
Supply
12 V, 11.0 V to 13.0 V
Maximum steady power
30 W per card, enforced
Peak, up to 10 ms
48 W per card
Capacity
Up to five 1080p30 detection streams per card with the TS-8 network. Draw rises evenly
with the number of streams
Temperature
About 10 percent more with the card at 80 °C than at 30 °C
Gated off
Less than 0.1 W
3. Powered Ethernet switch, Northgate NS-8P (manual 1.9)
Eight ports, each Type 1 or Type 2 under IEEE 802.3, power on two pairs. Port power comes from the PSE input,
44 V to 57 V DC, and goes straight through to the ports. See IEEE 802.3 for the port voltage each Type needs. The
module has no barrier between the PSE input and the ports. Port path resistance is 0.4 ohm.
Setting
Behaviour
Allocation: CLASS (default)
Each port that is switched on reserves the full IEEE 802.3 allowance at the port for its
class: 15.4 W for class 3, 30 W for class 4
Allocation: STATIC
Each port reserves the watts written to its own limit register and is cut off above it
Total budget
Watts written to the budget register. A port whose reservation will not fit is left off. Ports
are considered in number order
PORT_EN
All ports off while low

--- page 2 of 2 ---
BEARGRASS RAIL ELECTRONICS     TS-8 COMPONENT DATA
Compiled 28 April 2026 for the TS-8 power supply work
Page 2
4. Cameras
Model
Standard
Class
Input at the camera
Most it draws,
everything on
Sightline EC-62 exterior
802.3at Type 2
4
42.5 V to 57 V
24.5 W
Sightline IC-20 cab
802.3af Type 1
3
37 V to 57 V
9.2 W
Kestrel Optic TL-9 thermal
802.3at Type 2
4
42.5 V to 57 V
23.0 W
Camera draw split by function is in the load list. Heaters are controlled by a thermostat in the camera and come on
below 5 °C.
5. Cab display, CD-10
24 V DC, 20 V to 30 V. 26 W at full brightness, 14 W dimmed to the night setting. Case is bonded to the display
negative.
```
