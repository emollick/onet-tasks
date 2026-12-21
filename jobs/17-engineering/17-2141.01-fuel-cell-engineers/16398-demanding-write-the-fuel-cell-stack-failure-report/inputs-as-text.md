# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CB\_working\_notes\_stack\_investigation.docx

[Open the file](inputs/CB_working_notes_stack_investigation.docx) · Word document, 37 KB

#### DC7 stack investigation, working notes (CB)

Last touched 10 Dec. For ER-2026-041. These are mine, not for circulation as they stand.

##### Timeline

| When                      | What                                                                                      |
|---------------------------|-------------------------------------------------------------------------------------------|
| Mar-Apr 2024              | Batch A stacks commissioned, 54 trucks                                                    |
| Nov-Dec 2024              | Batch B, 64 trucks                                                                        |
| 29 Dec 2025 to 6 Feb 2026 | 4 freezer trucks will not start, stacks pulled, spares fitted                             |
| 16 Feb                    | Corvane issue SB-0042 (v4.2)                                                              |
| 9 Mar on                  | v4.2 into freezer trucks                                                                  |
| 6 Apr on                  | v4.2 into 16 of the cooler trucks                                                         |
| 13-15 Apr                 | Idle timer 10 to 3 min, 82 trucks (freezer, cooler, 18 dry). Our idea, to get H2 use down |
| 4-8 May                   | v4.2 into 12 dock trucks. Rollout stopped after that, laptop licence                      |
| 15-27 Jun                 | Tri-Rivers deliver from their alternate fill point                                        |
| 17-27 Jun                 | Trucks sluggish all over the building. 4 stacks pulled                                    |
| 18 Jun                    | H2 sample, dispenser 2                                                                    |
| 9 Jul                     | Sample result back: CO 0.92, O2 314, N2 1,209                                             |
| 11 Aug                    | Ammonia alarm FZ-2                                                                        |
| 27 Aug to 30 Nov          | 15 more stacks pulled, 9 of them in November                                              |
| 6 Oct                     | DR-403 wrecked. Stack was fine, sent to KEL as a comparison. Not one of the 23            |
| 20 Nov / 25 Nov           | Corvane RGA, KEL report                                                                   |

##### Where I had got to

- My money is on the hydrogen. The June sample is bad on CO, oxygen, nitrogen and water, the trucks went weak the same week, and most of the stacks have gone since. If oxygen gets in the anode that cannot be good for the catalyst either.

- Sophia thinks it is batch B. 16 of the 23 are B. Corvane say build records are clean, but they would.

- Julia wants to know if the August ammonia leak had anything to do with it. Freezer has 14 of the 23.

- Corvane say it is our idle timer. Awkward, because it was our idea, and the starts did go up a lot.

- Cooler trucks on v4.1 are still going fine, must ask Corvane why we were told to load v4.2 everywhere.

##### Ideas for recommendations

- Claim all 23 stacks, from Corvane or from Tri-Rivers.

- Put every timer back to 10 min?

- Or put every truck back on v4.1? Easy, half an hour each with the laptop. Licence was renewed 2 Dec so we can do it ourselves, about 10 trucks a day.

- In-line CO monitor at the dispenser? Price one.

##### Draft opening (not finished)

"Since June 2026 the DC7 fleet has suffered a series of fuel cell stack failures following delivery of contaminated hydrogen. Twenty-three stacks have failed to date..."

## Corvane\_FCM-310\_manual\_extract.pdf

[Open the file](inputs/Corvane_FCM-310_manual_extract.pdf) · PDF, 35 KB

```
Corvane Power Systems, Inc.
310-OSM rev F
Page 1
FCM-310 Operator and Service Manual
Extract: sections 5.4, 7.2 to 7.4, 9.1 and 9.2. Document 310-OSM rev F, November 2025.
5.4 Use and parking below 32 °F (0 °C)
The unit may be operated continuously at down to -20 °F (-29 °C). The stack keeps itself warm while running.
Do not leave the unit shut down below 32 °F for more than 30 minutes. Water in the stack can freeze. Park in an
area above 40 °F, or leave the unit running. If a unit has been left shut down below 32 °F for longer, move it to an
area above 40 °F for at least 4 h before starting it. Do not make repeated start attempts.
Where a later firmware release gives different parking limits, the service bulletin for that release applies.
7.2 Normal shutdown
Turn the key to OFF. Leave the unit until the display goes dark. Do not disconnect the battery module during
shutdown.
7.3 Idle shutdown timer
The unit shuts itself down when there has been no lift, travel or steering input for the time set. Range 2 to 30
minutes, factory setting 10 minutes. The site may change the setting in the supervisor menu. Shorter settings use
less hydrogen and give more start/stop cycles.
Setting (min)
Typical starts per 8 h shift, multi-shift grocery
3
4 to 8
10
1 to 3
20
1 to 2
30
about 1
7.4 Idle hydrogen use
At idle the unit runs the fuel cell at low power to hold the battery module at charge and drive the blower and
pump. Typical idle use 1.1 kg per hour for ten units.
9.1 Design life
Item
Design value
Stack operating life
10,000 h
Stack start/stop cycles
20,000
End of stack life
Average cell voltage below 0.585 V at 1.0 A/cm², 62 °C
Hydrogen fuel
SAE J2719
Blower
15,000 h
Battery module
8 years
9.2 E-44 Low stack voltage
Set when average cell voltage at 1.0 A/cm² equivalent is below 0.585 V for 60 s. Lift speed is limited. Check inlet
filter, coolant flow and fuel before replacing the stack. Contact Corvane if E-44 returns after these checks.
```

## Corvane\_RGA-26-0093.pdf

[Open the file](inputs/Corvane_RGA-26-0093.pdf) · PDF, 38 KB

```
--- page 1 of 2 ---
Corvane Power Systems, Inc.
RGA-26-0093, issued 20-Nov-2026
Page 1
Corvane Power Systems, Inc.
14 Parkford Drive, Halfmoon, NY
20 November 2026
Cheyenne Bowman
MHE & Energy Engineering, Stonemill Wholesale Grocers, Allentown, PA
Returned Goods Analysis RGA-26-0093, three CV310 stacks from DC7
Cheyenne,
Please find our analysis attached. In short, we found no manufacturing nonconformance in any of the three
stacks. Two show heavy start/stop wear, which we put down to the idle shutdown setting your site adopted in
April, and the third shows freeze damage. We also note the June fuel sample, with CO more than four times the
SAE J2719 limit and oxygen more than sixty times the limit, which by itself takes these units outside Schedule C.
On that basis we are not able to accept the return under warranty. We would like to help get the fleet back to
health, and can quote replacement stacks at fleet pricing.
You asked whether the v4.2 firmware might be involved. v4.2 did not change the start sequence. It was released
to improve freezer starting and, as your own records show, it has done that. Firmware v4.3 is in validation now
and includes further changes to shutdown. Release is planned for the third quarter of 2027.
We would be glad to see your own report when it is ready.
Ruth White
Warranty and Field Reliability Engineer

--- page 2 of 2 ---
Corvane Power Systems, Inc.
RGA-26-0093, issued 20-Nov-2026
Page 2
RGA-26-0093 Analysis summary
1. Stacks received
S/N
Unit
Hours
Starts
Pulled
Build date
CV310-B-0240
FZ-119
3,994
2,172
29-Dec-2025
Aug-2024
CV310-B-0227
CL-225
6,545
8,084
26-Oct-2026
Jul-2024
CV310-B-0204
FZ-108
6,348
8,066
27-Oct-2026
Jul-2024
2. Incoming test
S/N
Cell avg at 1.0 A/cm² (V)
Best / worst cell (V)
External leak
Crossover leak
CV310-B-0240
Not run, cell 60 reversed
-
Pass
Fail, cells 59 and 60
CV310-B-0227
0.583
0.593 / 0.571
Pass
Pass
CV310-B-0204
0.582
0.592 / 0.569
Pass
Pass
3. Teardown
CV310-B-0227 and CV310-B-0204. Cathode catalyst layer thinned along the cell, from about 9 µm at the anode
inlet to 4 to 5 µm at the anode outlet (build 11 µm). Pattern is the same in cells 5, 30 and 55. Anode, membrane,
seals and plates normal. Assessment: carbon support corrosion from start/stop cycling.
CV310-B-0240. Cells 59 and 60 have anode catalyst loss and pinholes at the anode outlet. Water staining in the
anode outlet port. Remaining 58 cells normal. Assessment: ice blockage of the anode outlet at restart, local fuel
starvation and cell reversal. Service data shows a shutdown of 111 h in the freezer before the failed start.
4. Build record review
Item
Limit
0240
0227
0204
Cathode Pt loading (mg/cm²)
0.30 ± 0.03
0.30
0.31
0.29
Anode PtRu loading (mg/cm²)
0.05 ± 0.01
0.05
0.05
0.05
Cathode layer (µm)
11.0 ± 0.8
11.1
11.2
10.8
Carbon support lot
-
GC-4471
GC-4471
GC-4468
End of line voltage, 1.0 A/cm² (V)
≥ 0.658
0.665
0.664
0.666
All build data within limits. Batches A and B use the same membrane electrode assembly part number,
MEA-310-07.
5. Conclusion
Start/stop wear at 0227 and 0204 follows from the rate of cycling since April 2026, 2 to 3 times the rate before.
The units were also exposed to off-specification fuel. 0240 was left shut down in a sub-zero area. No
manufacturing cause found.
```

## Corvane\_SB-0042\_firmware\_v4.2.pdf

[Open the file](inputs/Corvane_SB-0042_firmware_v4.2.pdf) · PDF, 35 KB

```
Corvane Power Systems, Inc.
SB-0042 rev A, 16-Feb-2026
Page 1
Service Bulletin SB-0042
Product
FCM-310 power unit, controller rev C only
Subject
FCM firmware v4.2
Issued
16 February 2026
Category
Recommended. Priority for units working or parked below 32 °F
Time
0.5 h per unit with service laptop
1. Reason for release
Some units parked shut down in freezers have been slow to restart (E-12) or have failed to restart with low
end-cell voltage (E-31). The cause is water left in the anode outlet and cathode channels freezing after shutdown.
v4.2 dries the stack at every shutdown.
2. Shutdown sequence
Step
v4.1 and earlier
v4.2
1
Open load contactor. Blower off.
Open load contactor.
2
Cathode inlet and exhaust valves close. Hydrogen held
on the anode at 5 kPag. Bleed resistor across stack
until average cell voltage is below 0.05 V (about 75 s).
Hydrogen supply valve closes. Anode vented.
3
Hydrogen supply valve closes. Anode left sealed under
hydrogen.
Blower purge, cathode and anode, 25 s at 60 % speed.
Crossover valve V7 opens to feed air to the anode.
4
Controller sleeps. Anode pressure topped up every 20
min for up to 12 h.
All valves close. Controller sleeps. No top-up.
Total time
About 95 s
About 30 s
3. Start sequence
No change. Hydrogen valve and anode purge valve open, anode fills for 8 s at low flow, blower starts, load
contactor closes when average cell voltage is above 0.85 V.
4. Other changes in v4.2
Item
Change
Low-temperature parking
With v4.2 a unit may be left shut down at down to -20 °F for up to 72 h. Beyond 72 h, move
to above 40 °F for 4 h before starting.
Shutdown time
Shorter, so less waiting when a truck idles out and the operator returns
Display
Hydrogen level bar now rounds down
E-26
Three retries on fill communications before fault
Idle shutdown timer
No change. Adjustable range as Operator and Service Manual 7.3
5. Returning to v4.1
A unit may be returned to v4.1 with the service laptop, 0.5 h. v4.1 remains a supported version until 31 December
2027. The sub-zero parking limits in section 5.4 of the manual then apply again. Units cannot run a mix of v4.1 and
v4.2 sequences.
6. Parts
None for rev C. Units with controller rev B need kit K-310-C (controller, V7 valve, harness), 1.5 h.
```

## DC7\_FC\_fleet\_register\_30Nov2026.xlsx

[Open the file](inputs/DC7_FC_fleet_register_30Nov2026.xlsx) · Excel workbook, 97 KB

**Sheet: Fleet**

| DC7 Perishables - fuel cell truck fleet, as at 30-Nov-2026 (Corvane FCM-310 power units) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Unit | Truck type | Zone | Controller rev | Stack S/N | Stack batch | Stack commissioned | Cell avg V at commissioning (1.0 A/cm²) | FCM firmware now | v4.2 loaded | Idle shutdown timer now (min) | Timer changed 10 to 3 min | Status | Remarks |
| FZ-101 | Reach, Class II | Freezer | C | CV310-A-0155 | A | 2024-03-18 | 0.663 | v4.2 | 2026-03-19 | 3 | 2026-04-15 | Running | Controller swapped rev B to rev C, Mar-2026 |
| FZ-102 | Reach, Class II | Freezer | C | CV310-B-0211 | B | 2024-12-05 | 0.666 | v4.2 | 2026-03-16 | 3 | 2026-04-14 | Parked, stack out |   |
| FZ-103 | Reach, Class II | Freezer | C | CV310-B-0248 | B | 2024-11-04 | 0.667 | v4.2 | 2026-03-12 | 3 | 2026-04-13 | Running |   |
| FZ-104 | Reach, Class II | Freezer | C | CV310-B-0286 | B | 2026-01-19 | 0.664 | v4.2 | 2026-03-17 | 3 | 2026-04-14 | Running | 2nd stack. Original CV310-B-0253 (commissioned 10-Dec-2024, 0.667 V) removed 12-Jan-2026 |
| FZ-105 | Reach, Class II | Freezer | C | CV310-A-0113 | A | 2024-03-05 | 0.665 | v4.2 | 2026-03-11 | 3 | 2026-04-15 | Parked, stack out | Controller swapped rev B to rev C, Mar-2026 |
| FZ-106 | Reach, Class II | Freezer | C | CV310-B-0265 | B | 2024-11-20 | 0.663 | v4.2 | 2026-03-16 | 3 | 2026-04-13 | Running |   |
| FZ-107 | Reach, Class II | Freezer | C | CV310-B-0266 | B | 2024-11-19 | 0.666 | v4.2 | 2026-03-18 | 3 | 2026-04-15 | Running |   |
| FZ-108 | Reach, Class II | Freezer | C | CV310-B-0204 | B | 2024-11-11 | 0.663 | v4.2 | 2026-03-16 | 3 | 2026-04-14 | Parked, stack out |   |
| FZ-109 | Reach, Class II | Freezer | C | CV310-B-0241 | B | 2024-12-05 | 0.667 | v4.2 | 2026-03-19 | 3 | 2026-04-15 | Running |   |
| FZ-110 | Reach, Class II | Freezer | C | CV310-B-0231 | B | 2024-11-22 | 0.668 | v4.2 | 2026-03-12 | 3 | 2026-04-15 | Running |   |
| FZ-111 | Reach, Class II | Freezer | C | CV310-B-0242 | B | 2024-11-18 | 0.666 | v4.2 | 2026-03-17 | 3 | 2026-04-13 | Running |   |
| FZ-112 | Reach, Class II | Freezer | C | CV310-B-0235 | B | 2024-11-13 | 0.664 | v4.2 | 2026-03-19 | 3 | 2026-04-14 | Running |   |
| FZ-113 | Reach, Class II | Freezer | C | CV310-B-0217 | B | 2024-12-02 | 0.664 | v4.2 | 2026-03-12 | 3 | 2026-04-13 | Running |   |
| FZ-114 | Reach, Class II | Freezer | C | CV310-A-0117 | A | 2024-03-25 | 0.664 | v4.2 | 2026-03-09 | 3 | 2026-04-14 | Parked, stack out | Controller swapped rev B to rev C, Mar-2026 |
| FZ-115 | Reach, Class II | Freezer | C | CV310-B-0239 | B | 2024-12-12 | 0.665 | v4.2 | 2026-03-18 | 3 | 2026-04-13 | Parked, stack out |   |
| FZ-116 | Reach, Class II | Freezer | C | CV310-B-0233 | B | 2024-12-10 | 0.664 | v4.2 | 2026-03-19 | 3 | 2026-04-14 | Running |   |
| FZ-117 | Reach, Class II | Freezer | C | CV310-B-0289 | B | 2026-02-13 | 0.666 | v4.2 | 2026-03-10 | 3 | 2026-04-14 | Running | 2nd stack. Original CV310-B-0243 (commissioned 18-Nov-2024, 0.665 V) removed 06-Feb-2026 |
| FZ-118 | Reach, Class II | Freezer | C | CV310-B-0229 | B | 2024-11-25 | 0.664 | v4.2 | 2026-03-09 | 3 | 2026-04-14 | Parked, stack out |   |
| FZ-119 | Reach, Class II | Freezer | C | CV310-B-0284 | B | 2026-01-05 | 0.664 | v4.2 | 2026-03-11 | 3 | 2026-04-13 | Running | 2nd stack. Original CV310-B-0240 (commissioned 08-Nov-2024, 0.661 V) removed 29-Dec-2025 |
| FZ-120 | Reach, Class II | Freezer | C | CV310-B-0281 | B | 2026-01-08 | 0.662 | v4.2 | 2026-03-16 | 3 | 2026-04-13 | Running | 2nd stack. Original CV310-B-0247 (commissioned 13-Dec-2024, 0.667 V) removed 29-Dec-2025 |
| FZ-121 | Reach, Class II | Freezer | C | CV310-B-0236 | B | 2024-11-25 | 0.666 | v4.2 | 2026-03-16 | 3 | 2026-04-14 | Parked, stack out |   |
| FZ-122 | Reach, Class II | Freezer | C | CV310-B-0249 | B | 2024-11-06 | 0.663 | v4.2 | 2026-03-16 | 3 | 2026-04-15 | Parked, stack out |   |
| FZ-123 | Reach, Class II | Freezer | C | CV310-B-0261 | B | 2024-11-08 | 0.664 | v4.2 | 2026-03-18 | 3 | 2026-04-13 | Running |   |
| FZ-124 | Reach, Class II | Freezer | C | CV310-B-0208 | B | 2024-12-04 | 0.666 | v4.2 | 2026-03-17 | 3 | 2026-04-14 | Running |   |
| FZ-125 | Reach, Class II | Freezer | C | CV310-A-0146 | A | 2024-03-13 | 0.664 | v4.2 | 2026-03-12 | 3 | 2026-04-14 | Running | Controller swapped rev B to rev C, Mar-2026 |
| FZ-126 | Reach, Class II | Freezer | C | CV310-B-0256 | B | 2024-12-11 | 0.664 | v4.2 | 2026-03-16 | 3 | 2026-04-15 | Running |   |
| FZ-127 | Reach, Class II | Freezer | C | CV310-B-0262 | B | 2024-11-22 | 0.669 | v4.2 | 2026-03-16 | 3 | 2026-04-15 | Running |   |
| FZ-128 | Reach, Class II | Freezer | C | CV310-B-0224 | B | 2024-11-05 | 0.668 | v4.2 | 2026-03-17 | 3 | 2026-04-14 | Running |   |
| FZ-129 | Reach, Class II | Freezer | C | CV310-B-0207 | B | 2024-11-06 | 0.668 | v4.2 | 2026-03-16 | 3 | 2026-04-15 | Parked, stack out |   |
| FZ-130 | Reach, Class II | Freezer | C | CV310-B-0220 | B | 2024-12-12 | 0.666 | v4.2 | 2026-03-11 | 3 | 2026-04-13 | Running |   |
| FZ-131 | Reach, Class II | Freezer | C | CV310-B-0257 | B | 2024-11-12 | 0.668 | v4.2 | 2026-03-10 | 3 | 2026-04-13 | Running |   |
| FZ-132 | Reach, Class II | Freezer | C | CV310-B-0263 | B | 2024-12-02 | 0.665 | v4.2 | 2026-03-16 | 3 | 2026-04-13 | Parked, stack out |   |
| FZ-133 | Reach, Class II | Freezer | C | CV310-B-0216 | B | 2024-11-27 | 0.663 | v4.2 | 2026-03-09 | 3 | 2026-04-14 | Running |   |
| FZ-134 | Reach, Class II | Freezer | C | CV310-B-0205 | B | 2024-12-02 | 0.665 | v4.2 | 2026-03-09 | 3 | 2026-04-13 | Running |   |
| CL-201 | Reach, Class II | Cooler | C | CV310-B-0264 | B | 2024-11-25 | 0.664 | v4.1 |   | 3 | 2026-04-14 | Running | Rev C controller, v4.2 not loaded (rollout paused May-2026, waiting on laptop licence) |
| CL-202 | Reach, Class II | Cooler | C | CV310-B-0206 | B | 2024-11-08 | 0.664 | v4.2 | 2026-04-08 | 3 | 2026-04-14 | Running |   |
| CL-203 | Reach, Class II | Cooler | B | CV310-A-0112 | A | 2024-03-21 | 0.664 | v4.1 |   | 3 | 2026-04-15 | Parked, stack out |   |
| CL-204 | Reach, Class II | Cooler | C | CV310-B-0234 | B | 2024-12-02 | 0.669 | v4.2 | 2026-04-08 | 3 | 2026-04-15 | Running |   |
| CL-205 | Reach, Class II | Cooler | C | CV310-B-0258 | B | 2024-12-09 | 0.664 | v4.2 | 2026-04-09 | 3 | 2026-04-14 | Running |   |
| CL-206 | Reach, Class II | Cooler | C | CV310-B-0244 | B | 2024-11-14 | 0.663 | v4.2 | 2026-04-13 | 3 | 2026-04-15 | Running |   |
| CL-207 | Reach, Class II | Cooler | B | CV310-A-0160 | A | 2024-03-11 | 0.667 | v4.1 |   | 3 | 2026-04-15 | Running |   |
| CL-208 | Reach, Class II | Cooler | C | CV310-A-0140 | A | 2024-03-22 | 0.664 | v4.2 | 2026-04-16 | 3 | 2026-04-15 | Parked, stack out | Controller swapped rev B to rev C, Apr-2026 |
| CL-209 | Reach, Class II | Cooler | B | CV310-A-0142 | A | 2024-04-08 | 0.669 | v4.1 |   | 3 | 2026-04-14 | Running |   |
| CL-210 | Reach, Class II | Cooler | C | CV310-B-0246 | B | 2024-11-18 | 0.663 | v4.1 |   | 3 | 2026-04-13 | Running | Rev C controller, v4.2 not loaded (rollout paused May-2026, waiting on laptop licence) |
| CL-211 | Reach, Class II | Cooler | B | CV310-A-0135 | A | 2024-04-01 | 0.667 | v4.1 |   | 3 | 2026-04-13 | Running |   |
| CL-212 | Reach, Class II | Cooler | C | CV310-B-0232 | B | 2024-12-09 | 0.669 | v4.2 | 2026-04-08 | 3 | 2026-04-15 | Running |   |
| CL-213 | Reach, Class II | Cooler | C | CV310-A-0164 | A | 2024-03-04 | 0.664 | v4.2 | 2026-04-13 | 3 | 2026-04-15 | Parked, stack out | Controller swapped rev B to rev C, Apr-2026 |
| CL-214 | Reach, Class II | Cooler | B | CV310-A-0144 | A | 2024-04-02 | 0.661 | v4.1 |   | 3 | 2026-04-13 | Running |   |
| CL-215 | Reach, Class II | Cooler | C | CV310-B-0209 | B | 2024-12-04 | 0.662 | v4.2 | 2026-04-08 | 3 | 2026-04-13 | Running |   |
| CL-216 | Reach, Class II | Cooler | B | CV310-A-0127 | A | 2024-04-01 | 0.664 | v4.1 |   | 3 | 2026-04-15 | Running |   |
| CL-217 | Reach, Class II | Cooler | C | CV310-B-0213 | B | 2024-11-29 | 0.667 | v4.2 | 2026-04-09 | 3 | 2026-04-15 | Running |   |
| CL-218 | Reach, Class II | Cooler | C | CV310-B-0252 | B | 2024-11-18 | 0.662 | v4.2 | 2026-04-15 | 3 | 2026-04-14 | Running |   |
| CL-219 | Reach, Class II | Cooler | B | CV310-A-0159 | A | 2024-04-03 | 0.665 | v4.1 |   | 3 | 2026-04-13 | Running |   |
| CL-220 | Reach, Class II | Cooler | B | CV310-A-0148 | A | 2024-04-08 | 0.666 | v4.1 |   | 3 | 2026-04-13 | Running |   |
| CL-221 | Reach, Class II | Cooler | B | CV310-A-0163 | A | 2024-03-29 | 0.664 | v4.1 |   | 3 | 2026-04-13 | Running |   |
| CL-222 | Reach, Class II | Cooler | B | CV310-A-0139 | A | 2024-03-18 | 0.667 | v4.1 |   | 3 | 2026-04-13 | Running |   |
| CL-223 | Reach, Class II | Cooler | C | CV310-B-0251 | B | 2024-12-02 | 0.667 | v4.2 | 2026-04-13 | 3 | 2026-04-14 | Running |   |
| CL-224 | Reach, Class II | Cooler | C | CV310-B-0260 | B | 2024-12-05 | 0.663 | v4.2 | 2026-04-09 | 3 | 2026-04-15 | Running |   |

… (60 more rows in the original file)

**Sheet: PM voltage checks**

| 4-weekly PM load check, 10 min hold at 1.0 A/cm², stack 62 °C, values corrected to reference inlet conditions by the service tool |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Date | Unit | Stack S/N | Stack hours | Stack start count | Cell avg V | Lowest cell V | HFR (mΩ·cm²) |
| 2025-09-15 | CL-214 | CV310-A-0144 | 4857 | 2738 | 0.636 | 0.623 | 68.5 |
| 2025-09-15 | DK-304 | CV310-B-0238 | 2979 | 1292 | 0.65 | 0.636 | 68.9 |
| 2025-09-15 | DK-305 | CV310-B-0214 | 3014 | 1576 | 0.653 | 0.637 | 67 |
| 2025-09-15 | DK-312 | CV310-A-0125 | 4890 | 3208 | 0.642 | 0.629 | 66.9 |
| 2025-09-15 | DK-322 | CV310-B-0222 | 2954 | 2123 | 0.65 | 0.636 | 68.1 |
| 2025-09-15 | DR-411 | CV310-A-0132 | 5129 | 2847 | 0.64 | 0.622 | 67.1 |
| 2025-09-15 | DR-422 | CV310-A-0136 | 5315 | 3458 | 0.64 | 0.622 | 68.3 |
| 2025-09-15 | DR-428 | CV310-A-0143 | 5103 | 4032 | 0.639 | 0.625 | 66.9 |
| 2025-09-15 | DR-430 | CV310-A-0147 | 5196 | 3738 | 0.639 | 0.622 | 68.1 |
| 2025-09-15 | FZ-103 | CV310-B-0248 | 2954 | 1467 | 0.652 | 0.637 | 67.3 |
| 2025-09-15 | FZ-108 | CV310-B-0204 | 2828 | 2168 | 0.65 | 0.638 | 66.8 |
| 2025-09-15 | FZ-110 | CV310-B-0231 | 2757 | 1482 | 0.655 | 0.639 | 66.2 |
| 2025-09-15 | FZ-129 | CV310-B-0207 | 2863 | 1955 | 0.655 | 0.638 | 66.5 |
| 2025-09-15 | FZ-132 | CV310-B-0263 | 2845 | 2112 | 0.652 | 0.639 | 69.6 |
| 2025-09-16 | CL-205 | CV310-B-0258 | 2638 | 1574 | 0.652 | 0.638 | 65.8 |
| 2025-09-16 | CL-207 | CV310-A-0160 | 5564 | 3791 | 0.637 | 0.622 | 67.7 |
| 2025-09-16 | CL-215 | CV310-B-0209 | 2624 | 1394 | 0.649 | 0.636 | 64.9 |
| 2025-09-16 | CL-227 | CV310-A-0122 | 5495 | 2288 | 0.641 | 0.626 | 70 |
| 2025-09-16 | DK-315 | CV310-A-0126 | 5402 | 3974 | 0.638 | 0.624 | 67.3 |
| 2025-09-16 | DK-319 | CV310-B-0210 | 2858 | 1333 | 0.651 | 0.639 | 67.4 |
| 2025-09-16 | DR-402 | CV310-A-0115 | 5144 | 2946 | 0.636 | 0.621 | 68.1 |
| 2025-09-16 | DR-406 | CV310-A-0116 | 4776 | 2372 | 0.64 | 0.626 | 67.4 |
| 2025-09-16 | DR-409 | CV310-A-0134 | 5340 | 2099 | 0.644 | 0.63 | 67.2 |
| 2025-09-16 | DR-413 | CV310-B-0225 | 2843 | 1955 | 0.654 | 0.64 | 66.5 |
| 2025-09-16 | DR-414 | CV310-A-0131 | 5417 | 3154 | 0.639 | 0.62 | 67.8 |
| 2025-09-16 | DR-415 | CV310-A-0151 | 5380 | 2408 | 0.642 | 0.626 | 67.9 |
| 2025-09-16 | DR-416 | CV310-A-0156 | 5064 | 2879 | 0.646 | 0.629 | 66.8 |
| 2025-09-16 | DR-420 | CV310-A-0150 | 5309 | 2734 | 0.645 | 0.627 | 66.8 |
| 2025-09-16 | DR-421 | CV310-A-0120 | 5332 | 3157 | 0.644 | 0.626 | 69.6 |
| 2025-09-16 | DR-431 | CV310-A-0145 | 5136 | 3933 | 0.643 | 0.629 | 67.1 |
| 2025-09-16 | FZ-109 | CV310-B-0241 | 2587 | 1274 | 0.655 | 0.642 | 67.6 |
| 2025-09-16 | FZ-111 | CV310-B-0242 | 2854 | 1330 | 0.654 | 0.64 | 66.9 |
| 2025-09-16 | FZ-116 | CV310-B-0233 | 2520 | 1489 | 0.654 | 0.64 | 65.9 |
| 2025-09-16 | FZ-118 | CV310-B-0229 | 2634 | 2126 | 0.648 | 0.631 | 66.8 |
| 2025-09-16 | FZ-121 | CV310-B-0236 | 2736 | 1930 | 0.653 | 0.636 | 69.4 |
| 2025-09-16 | FZ-127 | CV310-B-0262 | 3051 | 1450 | 0.658 | 0.642 | 67.1 |
| 2025-09-16 | FZ-133 | CV310-B-0216 | 2893 | 1416 | 0.651 | 0.638 | 68.1 |
| 2025-09-17 | CL-210 | CV310-B-0246 | 2739 | 1586 | 0.648 | 0.633 | 67.8 |
| 2025-09-17 | CL-217 | CV310-B-0213 | 2800 | 1674 | 0.655 | 0.636 | 66.1 |
| 2025-09-17 | CL-219 | CV310-A-0159 | 5389 | 3200 | 0.638 | 0.624 | 70.4 |
| 2025-09-17 | CL-220 | CV310-A-0148 | 5197 | 2680 | 0.645 | 0.627 | 67.9 |
| 2025-09-17 | CL-221 | CV310-A-0163 | 4913 | 2318 | 0.641 | 0.625 | 65.8 |
| 2025-09-17 | CL-230 | CV310-B-0254 | 2792 | 1425 | 0.649 | 0.63 | 67.6 |
| 2025-09-17 | DK-311 | CV310-A-0114 | 5125 | 3269 | 0.636 | 0.624 | 68.6 |
| 2025-09-17 | DK-313 | CV310-B-0215 | 2845 | 1952 | 0.651 | 0.634 | 68.5 |
| 2025-09-17 | DK-318 | CV310-B-0218 | 2825 | 1248 | 0.652 | 0.637 | 67.8 |
| 2025-09-17 | DR-401 | CV310-A-0157 | 5328 | 3663 | 0.638 | 0.625 | 69.2 |
| 2025-09-17 | DR-405 | CV310-A-0154 | 4959 | 2609 | 0.645 | 0.628 | 69.1 |
| 2025-09-17 | DR-407 | CV310-A-0123 | 5102 | 2326 | 0.642 | 0.629 | 65.8 |
| 2025-09-17 | DR-423 | CV310-A-0149 | 5054 | 3352 | 0.641 | 0.628 | 67.8 |
| 2025-09-17 | DR-427 | CV310-A-0124 | 4989 | 2947 | 0.641 | 0.627 | 67.8 |
| 2025-09-17 | DR-429 | CV310-A-0137 | 4802 | 3967 | 0.639 | 0.626 | 68.3 |
| 2025-09-17 | FZ-104 | CV310-B-0253 | 2742 | 1184 | 0.653 | 0.636 | 66.7 |
| 2025-09-17 | FZ-105 | CV310-A-0113 | 5019 | 3741 | 0.639 | 0.618 | 66.9 |
| 2025-09-17 | FZ-106 | CV310-B-0265 | 2875 | 2202 | 0.648 | 0.632 | 67.2 |
| 2025-09-17 | FZ-107 | CV310-B-0266 | 2864 | 1279 | 0.653 | 0.637 | 67 |
| 2025-09-17 | FZ-122 | CV310-B-0249 | 2825 | 2136 | 0.648 | 0.627 | 64.9 |
| 2025-09-17 | FZ-125 | CV310-A-0146 | 5461 | 2570 | 0.641 | 0.622 | 67.5 |

… (1,753 more rows in the original file)

**Sheet: Stack removals**

| Stack removal log, Nov-2025 to Nov-2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Ref | Date pulled | Unit | Stack S/N | Stack hours | Stack start count | Reason written on tag | Cell avg V, last good reading at 1.0 A/cm² | Lowest cell V at pull | Lowest cell position (1-60) | Where the stack is now | Truck |
| SR-001 | 2025-12-29 | FZ-119 | CV310-B-0240 | 3994 | 2172 | Will not start / E-31 low cell | 0.641 | -0.14 | 60 | Corvane (RGA-26-0093) | Replaced 05-Jan-2026 with CV310-B-0284 |
| SR-002 | 2025-12-29 | FZ-120 | CV310-B-0247 | 3570 | 1857 | Will not start / E-31 low cell | 0.649 | 0.02 | 1 | Scrap cage, DC7 | Replaced 08-Jan-2026 with CV310-B-0281 |
| SR-003 | 2026-01-12 | FZ-104 | CV310-B-0253 | 3883 | 1678 | Will not start / E-31 low cell | 0.649 | 0.07 | 1 | Scrap cage, DC7 | Replaced 19-Jan-2026 with CV310-B-0286 |
| SR-004 | 2026-02-06 | FZ-117 | CV310-B-0243 | 4502 | 2820 | Will not start / E-31 low cell | 0.643 | -0.11 | 60 | KEL (KEL-26-118) | Replaced 13-Feb-2026 with CV310-B-0289 |
| SR-005 | 2026-06-18 | DR-426 | CV310-A-0129 | 8097 | 5973 | Low power E-44 | 0.568 | 0.551 | 6 | KEL bench test, returned to stack cage DC7 23-Nov | Truck parked, no stack |
| SR-006 | 2026-06-19 | FZ-118 | CV310-B-0229 | 5028 | 4674 | Low power E-44 | 0.582 | 0.565 | 34 | KEL bench test, returned to stack cage DC7 23-Nov | Truck parked, no stack |
| SR-007 | 2026-06-23 | DK-315 | CV310-A-0126 | 8251 | 6070 | Low power E-44 | 0.573 | 0.556 | 33 | KEL bench test, returned to stack cage DC7 23-Nov | Truck parked, no stack |
| SR-008 | 2026-06-25 | CL-203 | CV310-A-0112 | 8144 | 6200 | Low power E-44 | 0.568 | 0.551 | 51 | KEL bench test, returned to stack cage DC7 23-Nov | Truck parked, no stack |
| SR-009 | 2026-08-27 | CL-208 | CV310-A-0140 | 8463 | 8570 | Operator complaint, slow lift; E-44 | 0.584 | 0.567 | 30 | KEL (KEL-26-118) | Truck parked, no stack |
| SR-010 | 2026-10-06 | DR-403 | CV310-A-0138 | 9134 | 7487 | Truck written off, rack collision aisle 44. Stack running OK when pulled | 0.624 | 0.609 | 33 | KEL (KEL-26-118) | Truck disposed |
| SR-011 | 2026-10-16 | CL-226 | CV310-B-0230 | 5842 | 7189 | Low power E-44 | 0.584 | 0.564 | 54 | KEL (KEL-26-118) | Truck parked, no stack |
| SR-012 | 2026-10-20 | FZ-114 | CV310-A-0117 | 8952 | 7079 | Operator complaint, slow lift; E-44 | 0.584 | 0.569 | 24 | KEL (KEL-26-118) | Truck parked, no stack |
| SR-013 | 2026-10-22 | FZ-132 | CV310-B-0263 | 6602 | 7301 | Operator complaint, slow lift; E-44 | 0.581 | 0.561 | 11 | KEL (KEL-26-118) | Truck parked, no stack |
| SR-014 | 2026-10-26 | CL-225 | CV310-B-0227 | 6545 | 8084 | E-44 at PM | 0.583 | 0.569 | 15 | Corvane (RGA-26-0093) | Truck parked, no stack |
| SR-015 | 2026-10-27 | FZ-108 | CV310-B-0204 | 6348 | 8066 | E-44 at PM | 0.583 | 0.568 | 54 | Corvane (RGA-26-0093) | Truck parked, no stack |
| SR-016 | 2026-11-11 | FZ-115 | CV310-B-0239 | 6289 | 6602 | E-44 at PM | 0.582 | 0.567 | 27 | Stack cage, DC7 | Truck parked, no stack |
| SR-017 | 2026-11-16 | CL-213 | CV310-A-0164 | 9328 | 7747 | Low power E-44 | 0.583 | 0.566 | 51 | Stack cage, DC7 | Truck parked, no stack |
| SR-018 | 2026-11-16 | CL-228 | CV310-B-0267 | 6461 | 7517 | Low power E-44 | 0.584 | 0.567 | 26 | Stack cage, DC7 | Truck parked, no stack |
| SR-019 | 2026-11-16 | FZ-121 | CV310-B-0236 | 6447 | 7770 | E-44 at PM | 0.583 | 0.568 | 27 | Stack cage, DC7 | Truck parked, no stack |
| SR-020 | 2026-11-16 | FZ-122 | CV310-B-0249 | 6404 | 7424 | Low power E-44 | 0.584 | 0.565 | 12 | Stack cage, DC7 | Truck parked, no stack |
| SR-021 | 2026-11-16 | FZ-129 | CV310-B-0207 | 6533 | 7405 | Low power E-44 | 0.584 | 0.565 | 18 | Stack cage, DC7 | Truck parked, no stack |
| SR-022 | 2026-11-25 | FZ-105 | CV310-A-0113 | 8661 | 8409 | E-44 at PM | 0.584 | 0.567 | 34 | Stack cage, DC7 | Truck parked, no stack |
| SR-023 | 2026-11-27 | CL-229 | CV310-B-0219 | 6393 | 7217 | Low power E-44 | 0.583 | 0.561 | 23 | Stack cage, DC7 | Truck parked, no stack |
| SR-024 | 2026-11-30 | FZ-102 | CV310-B-0211 | 6985 | 7601 | Operator complaint, slow lift; E-44 | 0.583 | 0.567 | 42 | Stack cage, DC7 | Truck parked, no stack |

**Sheet: Zones**

| DC7 truck zones |   |   |   |   |   |
|---|---|---|---|---|---|
| Zone | Set point | Trucks | Shifts | Where trucks are left between shifts | Notes |
| Freezer | -10 °F (-23 °C) | 34 | 3 shifts, 6 days | In the freezer aisles. Vestibule (40 °F) has floor marks for 10 trucks | FZ-1 and FZ-2, ammonia/CO2 cascade plant |
| Cooler | 34 °F (1 °C) | 30 | 3 shifts, 6 days | In aisle | Dairy, meat, produce |
| Dock | 45 °F (7 °C) min, heated | 22 | 3 shifts, 6 days | Dock office line | Supervisors asked to stay at 10 min timer in April, operators were fed up with restarts |
| Dry | 60 °F (16 °C) | 32 | 3 shifts, 6 days | Aisle ends | 18 of the 32 went to 3 min in April, the rest are on the old aisle plan |

## DC7\_FC\_work\_orders\_Oct25-Nov26.csv

[Open the file](inputs/DC7_FC_work_orders_Oct25-Nov26.csv) · CSV table, 30 KB

| WO | Date | Unit | Zone | Type | Fault code | Work done | Downtime h | Tech ID |
|---|---|---|---|---|---|---|---|---|
| 731210 | 2025-10-01 | DR-420 | Dry | CM | - | Water drain line blocked, cleared | 4.5 | 3982 |
| 731228 | 2025-10-03 | DR-411 | Dry | CM | - | Display dim, replaced module | 4.9 | 3982 |
| 731246 | 2025-10-04 | FZ-110 | Freezer | CM | E-07 | Blower inlet filter restricted, replaced element | 1.0 | 2871 |
| 731263 | 2025-10-06 | DK-318 | Dock | CM | - | Counterweight bolts re-torqued | 4.9 | 5120 |
| 731273 | 2025-10-08 | CL-201 | Cooler | CM | - | Water drain line blocked, cleared | 3.3 | 4417 |
| 731283 | 2025-10-11 | DR-410 | Dry | CM | E-17 | Hybrid battery module low, balanced | 1.4 | 4406 |
| 731296 | 2025-10-11 | FZ-129 | Freezer | CM | - | Receptacle dust cap missing, replaced | 3.6 | 3982 |
| 731319 | 2025-10-13 | CL-225 | Cooler | CM | E-11 | Purge valve stuck, cleaned, retest OK | 3.4 | 4406 |
| 731331 | 2025-10-17 | DK-308 | Dock | CM | - | Water drain line blocked, cleared | 2.1 | 4417 |
| 731344 | 2025-10-18 | CL-202 | Cooler | CM | - | Display dim, replaced module | 2.6 | 2871 |
| 731378 | 2025-10-20 | DR-402 | Dry | CM | E-19 | Coolant conductivity high, DI cartridge replaced | 1.2 | 4406 |
| 731412 | 2025-10-21 | CL-204 | Cooler | CM | - | Counterweight bolts re-torqued | 0.6 | 2871 |
| 731434 | 2025-10-23 | DR-417 | Dry | CM | E-19 | Coolant conductivity high, DI cartridge replaced | 3.5 | 4417 |
| 731444 | 2025-10-24 | DR-406 | Dry | CM | E-17 | Hybrid battery module low, balanced | 1.7 | 4417 |
| 731459 | 2025-10-25 | DK-315 | Dock | CM | - | Display dim, replaced module | 3.8 | 4406 |
| 731484 | 2025-10-27 | FZ-117 | Freezer | CM | E-26 | Nozzle IR comms fault on fill, cleaned receiver | 3.0 | 4417 |
| 731498 | 2025-10-30 | CL-225 | Cooler | CM | - | Receptacle dust cap missing, replaced | 4.4 | 2871 |
| 731502 | 2025-11-01 | CL-219 | Cooler | CM | E-19 | Coolant conductivity high, DI cartridge replaced | 4.7 | 2871 |
| 731517 | 2025-11-05 | DK-306 | Dock | CM | E-26 | Nozzle IR comms fault on fill, cleaned receiver | 1.1 | 5120 |
| 731521 | 2025-11-06 | FZ-123 | Freezer | CM | E-15 | DC/DC over-temp, cleaned heat sink | 2.6 | 4417 |
| 731538 | 2025-11-12 | FZ-114 | Freezer | CM | - | Display dim, replaced module | 3.7 | 2871 |
| 731569 | 2025-11-12 | FZ-129 | Freezer | CM | E-09 | Coolant pump noisy, replaced | 2.4 | 4406 |
| 731590 | 2025-11-13 | FZ-101 | Freezer | CM | E-17 | Hybrid battery module low, balanced | 4.9 | 4417 |
| 731598 | 2025-11-13 | FZ-118 | Freezer | CM | E-07 | Blower inlet filter restricted, replaced element | 0.7 | 4417 |
| 731633 | 2025-11-15 | DK-312 | Dock | CM | - | Water drain line blocked, cleared | 3.0 | 4417 |
| 731662 | 2025-11-18 | FZ-112 | Freezer | CM | E-12 | E-12 cold start timeout, towed to vestibule, started after 2 h | 3.3 | 4406 |
| 731685 | 2025-11-20 | FZ-129 | Freezer | CM | - | Receptacle dust cap missing, replaced | 3.6 | 4406 |
| 731722 | 2025-11-22 | CL-211 | Cooler | CM | E-15 | DC/DC over-temp, cleaned heat sink | 2.8 | 3982 |
| 731729 | 2025-11-28 | FZ-104 | Freezer | CM | - | Water drain line blocked, cleared | 4.4 | 3982 |
| 731743 | 2025-11-29 | DR-402 | Dry | CM | E-15 | DC/DC over-temp, cleaned heat sink | 2.8 | 4417 |
| 731764 | 2025-12-03 | FZ-127 | Freezer | CM | E-12 | E-12, warmed in vestibule, OK | 3.3 | 4417 |
| 731801 | 2025-12-05 | DK-313 | Dock | CM | - | Receptacle dust cap missing, replaced | 4.8 | 5120 |
| 731826 | 2025-12-09 | DK-311 | Dock | CM | - | Display dim, replaced module | 2.0 | 5120 |
| 731843 | 2025-12-10 | DR-404 | Dry | CM | - | Receptacle dust cap missing, replaced | 2.0 | 2871 |
| 731849 | 2025-12-11 | FZ-109 | Freezer | CM | E-12 | E-12, warmed in vestibule, OK | 1.9 | 2871 |
| 731857 | 2025-12-12 | CL-223 | Cooler | CM | E-17 | Hybrid battery module low, balanced | 4.9 | 5120 |
| 731863 | 2025-12-16 | FZ-131 | Freezer | CM | E-12 | E-12 x2, warmed, OK | 4.2 | 5120 |
| 731867 | 2025-12-17 | FZ-107 | Freezer | CM | - | Display dim, replaced module | 3.4 | 4406 |
| 731907 | 2025-12-20 | CL-223 | Cooler | CM | E-09 | Coolant pump noisy, replaced | 2.7 | 2871 |
| 731926 | 2025-12-20 | DR-419 | Dry | CM | E-19 | Coolant conductivity high, DI cartridge replaced | 4.8 | 4417 |
| 731935 | 2025-12-22 | FZ-121 | Freezer | CM | E-11 | Purge valve stuck, cleaned, retest OK | 3.2 | 4417 |
| 731951 | 2025-12-24 | DR-422 | Dry | CM | - | Counterweight bolts re-torqued | 3.7 | 5120 |
| 731955 | 2025-12-27 | DR-422 | Dry | CM | E-07 | Blower inlet filter restricted, replaced element | 1.8 | 5120 |
| 731986 | 2025-12-27 | FZ-134 | Freezer | CM | E-26 | Nozzle IR comms fault on fill, cleaned receiver | 0.8 | 3982 |
| 732014 | 2025-12-29 | FZ-110 | Freezer | CM | E-12 | No start after shutdown, warmed 4 h, started, cells level | 2.8 | 3982 |
| 732049 | 2025-12-29 | FZ-119 | Freezer | CM | E-12 | Left in FZ-2 over Christmas shutdown 24-28 Dec. No start Mon 0500. Tried 6 restarts, E-12 then E-31 cell 60. Stack pulled | 240 | 4406 |
| 732064 | 2025-12-29 | FZ-120 | Freezer | CM | E-12 | Left in FZ-2 over Christmas shutdown with FZ-119. No start, 4 restarts, E-31 cell 1. Stack pulled | 235 | 5120 |
| 732069 | 2025-12-29 | FZ-129 | Freezer | CM | E-17 | Hybrid battery module low, balanced | 0.5 | 3982 |
| 732072 | 2025-12-31 | CL-201 | Cooler | CM | E-11 | Purge valve stuck, cleaned, retest OK | 0.8 | 4406 |
| 732107 | 2026-01-02 | FZ-128 | Freezer | CM | E-26 | Nozzle IR comms fault on fill, cleaned receiver | 2.2 | 3982 |
| 732138 | 2026-01-03 | DR-403 | Dry | CM | - | Display dim, replaced module | 3.2 | 4417 |
| 732145 | 2026-01-07 | CL-204 | Cooler | CM | - | Water drain line blocked, cleared | 4.8 | 2871 |
| 732172 | 2026-01-07 | FZ-103 | Freezer | CM | E-12 | E-12, warmed in vestibule, OK | 3.2 | 4417 |
| 732183 | 2026-01-07 | FZ-106 | Freezer | CM | E-19 | Coolant conductivity high, DI cartridge replaced | 1.4 | 3982 |
| 732208 | 2026-01-07 | FZ-113 | Freezer | CM | E-26 | Nozzle IR comms fault on fill, cleaned receiver | 2.3 | 4417 |
| 732245 | 2026-01-12 | CL-211 | Cooler | CM | E-22 | H2 leak detector fault, sensor swapped, tested OK | 2.6 | 5120 |
| 732263 | 2026-01-12 | FZ-104 | Freezer | CM | E-31 | Parked FZ-1 Sat 1400 to Mon 0500, shut off. E-12 x3, then E-31 cells 1 and 2. Ice at anode drain. Stack pulled | 160 | 4417 |
| 732286 | 2026-01-13 | CL-214 | Cooler | CM | E-15 | DC/DC over-temp, cleaned heat sink | 0.8 | 5120 |
| 732292 | 2026-01-13 | FZ-107 | Freezer | CM | E-09 | Coolant pump noisy, replaced | 0.8 | 4406 |

… (286 more rows in the original file)

## ES-014\_Engineering\_investigation\_reports.docx

[Open the file](inputs/ES-014_Engineering_investigation_reports.docx) · Word document, 37 KB

#### ES-014 Engineering investigation reports

Stonemill Wholesale Grocers, MHE & Energy Engineering. Issue 3, March 2025. Owner: S. Salazar.

##### 1. Use

- For any equipment investigation that will be read outside the department.

##### 2. Front matter

- Title, report number, revision, date, author, reviewer, site and distribution list. Leave the reviewer and approval lines open for signature.

- A summary of no more than one page. It has to make sense to a reader who stops there.

##### 3. Body

- Suggested order: background, what was examined, findings, discussion, conclusions, recommendations, references. Change it if the subject needs it.

- Number sections, figures and tables. Every figure and table is mentioned in the text.

- Cite source documents by their own number, for example WO 731204 or KEL-26-118.

- State how each calculated figure was reached, or point to the appendix or workbook that shows it.

##### 4. Units

- SI first. Temperatures in both °C and °F. Cell voltage in V or mV, current density in A/cm², loss rates in µV/h.

##### 5. Recommendations

- Each has an owner and a date. Say what happens if it is not done.

##### 6. Files

- Report as .docx. Calculations as .xlsx with the same report number in the file name.

## H2\_sample\_certificates\_2025-2026.pdf

[Open the file](inputs/H2_sample_certificates_2025-2026.pdf) · PDF, 50 KB

```
--- page 1 of 5 ---
Nockamixon Analytical Services
Form QA-17 rev 6
Page 1
Nockamixon Analytical Services, LLC
Specialty gas laboratory, 2210 Easton Road, Bethlehem, PA
Certificate of Analysis N25-3316
Client
Stonemill Wholesale Grocers, DC7 Perishables, Allentown, PA
Client contact
C. Bowman, MHE & Energy Engineering
Sample point
Dispenser 1 nozzle
Sampled / received / reported
23-Sep-2025 / 25-Sep-2025 / 02-Oct-2025
Container
1 L passivated stainless cylinder, 2 ends, received at 1,480 psig
Sampled by
Client
Panel
HP-2 hydrogen, standard
Constituent
Method
Reporting limit
(µmol/mol)
Result (µmol/mol)
Nitrogen
GC-PDHID
2
41
Oxygen
GC-PDHID
1
<1
Argon
GC-PDHID
1
<1
Water
Laser hygrometer
0.5
1.2
Carbon dioxide
GC-methanizer-FID
0.1
<0.1
Carbon monoxide
GC-methanizer-FID
0.05
<0.05
Methane
GC-FID
0.1
0.7
Total hydrocarbons, ex. methane (as C1)
GC-FID
0.1
<0.1
Helium
GC-TCD
25
<25
Ammonia
FTIR, 10 m cell
0.05
<0.05
Total sulfur
GC-FPD
0.05
<0.05
Hydrogen by difference: 99.996 % (mol, dry basis rounded)
Results relate only to the sample as received and are reported without an assessment of conformity to any fuel standard. Panel HP-2
does not include formaldehyde, formic acid, halogenated compounds or particulate. Analyst: 07. Reviewed: 02.

--- page 2 of 5 ---
Nockamixon Analytical Services
Form QA-17 rev 6
Page 2
Nockamixon Analytical Services, LLC
Specialty gas laboratory, 2210 Easton Road, Bethlehem, PA
Certificate of Analysis N26-0871
Client
Stonemill Wholesale Grocers, DC7 Perishables, Allentown, PA
Client contact
C. Bowman, MHE & Energy Engineering
Sample point
Dispenser 2 nozzle
Sampled / received / reported
24-Mar-2026 / 25-Mar-2026 / 03-Apr-2026
Container
1 L passivated stainless cylinder, 2 ends, received at 1,510 psig
Sampled by
Client
Panel
HP-2 hydrogen, standard
Constituent
Method
Reporting limit
(µmol/mol)
Result (µmol/mol)
Nitrogen
GC-PDHID
2
36
Oxygen
GC-PDHID
1
<1
Argon
GC-PDHID
1
<1
Water
Laser hygrometer
0.5
1.4
Carbon dioxide
GC-methanizer-FID
0.1
<0.1
Carbon monoxide
GC-methanizer-FID
0.05
<0.05
Methane
GC-FID
0.1
0.9
Total hydrocarbons, ex. methane (as C1)
GC-FID
0.1
<0.1
Helium
GC-TCD
25
<25
Ammonia
FTIR, 10 m cell
0.05
<0.05
Total sulfur
GC-FPD
0.05
<0.05
Hydrogen by difference: 99.996 % (mol, dry basis rounded)
Results relate only to the sample as received and are reported without an assessment of conformity to any fuel standard. Panel HP-2
does not include formaldehyde, formic acid, halogenated compounds or particulate. Analyst: 07. Reviewed: 02.

--- page 3 of 5 ---
Nockamixon Analytical Services
Form QA-17 rev 6
Page 3
Nockamixon Analytical Services, LLC
Specialty gas laboratory, 2210 Easton Road, Bethlehem, PA
Certificate of Analysis N26-1904
Client
Stonemill Wholesale Grocers, DC7 Perishables, Allentown, PA
Client contact
C. Bowman, MHE & Energy Engineering
Sample point
Dispenser 2 nozzle
Sampled / received / reported
18-Jun-2026 / 22-Jun-2026 / 09-Jul-2026
Container
1 L passivated stainless cylinder, 2 ends, received at 1,365 psig
Sampled by
Client
Panel
HP-2 hydrogen, standard
Constituent
Method
Reporting limit
(µmol/mol)
Result (µmol/mol)
Nitrogen
GC-PDHID
2
1,209
Oxygen
GC-PDHID
1
314
Argon
GC-PDHID
1
14
Water
Laser hygrometer
0.5
11
Carbon dioxide
GC-methanizer-FID
0.1
0.7
Carbon monoxide
GC-methanizer-FID
0.05
0.92
Methane
GC-FID
0.1
1.1
Total hydrocarbons, ex. methane (as C1)
GC-FID
0.1
<0.1
Helium
GC-TCD
25
<25
Ammonia
FTIR, 10 m cell
0.05
<0.05
Total sulfur
GC-FPD
0.05
<0.05
Hydrogen by difference: 99.845 % (mol, dry basis rounded)
Results relate only to the sample as received and are reported without an assessment of conformity to any fuel standard. Panel HP-2
does not include formaldehyde, formic acid, halogenated compounds or particulate. Analyst: 07. Reviewed: 02.
Laboratory remark: duplicate injection on 24-Jun-2026 gave CO 0.90, O2 311, N2 1,202. Report delayed by
instrument queue.

--- page 4 of 5 ---
Nockamixon Analytical Services
Form QA-17 rev 6
Page 4
Nockamixon Analytical Services, LLC
Specialty gas laboratory, 2210 Easton Road, Bethlehem, PA
Certificate of Analysis N26-2077
Client
Stonemill Wholesale Grocers, DC7 Perishables, Allentown, PA
Client contact
C. Bowman, MHE & Energy Engineering
Sample point
Dispenser 2 nozzle
Sampled / received / reported
08-Jul-2026 / 09-Jul-2026 / 17-Jul-2026
Container
1 L passivated stainless cylinder, 2 ends, received at 1,495 psig
Sampled by
Client
Panel
HP-2 hydrogen, standard
Constituent
Method
Reporting limit
(µmol/mol)
Result (µmol/mol)
Nitrogen
GC-PDHID
2
39
Oxygen
GC-PDHID
1
<1
Argon
GC-PDHID
1
<1
Water
Laser hygrometer
0.5
1.3
Carbon dioxide
GC-methanizer-FID
0.1
<0.1
Carbon monoxide
GC-methanizer-FID
0.05
0.06
Methane
GC-FID
0.1
0.8
Total hydrocarbons, ex. methane (as C1)
GC-FID
0.1
<0.1
Helium
GC-TCD
25
<25
Ammonia
FTIR, 10 m cell
0.05
<0.05
Total sulfur
GC-FPD
0.05
<0.05
Hydrogen by difference: 99.996 % (mol, dry basis rounded)
Results relate only to the sample as received and are reported without an assessment of conformity to any fuel standard. Panel HP-2
does not include formaldehyde, formic acid, halogenated compounds or particulate. Analyst: 07. Reviewed: 02.

--- page 5 of 5 ---
Nockamixon Analytical Services
Form QA-17 rev 6
Page 5
Nockamixon Analytical Services, LLC
Specialty gas laboratory, 2210 Easton Road, Bethlehem, PA
Certificate of Analysis N26-3140
Client
Stonemill Wholesale Grocers, DC7 Perishables, Allentown, PA
Client contact
C. Bowman, MHE & Energy Engineering
Sample point
Dispenser 1 nozzle
Sampled / received / reported
14-Oct-2026 / 15-Oct-2026 / 23-Oct-2026
Container
1 L passivated stainless cylinder, 2 ends, received at 1,502 psig
Sampled by
Client
Panel
HP-2 hydrogen, standard
Constituent
Method
Reporting limit
(µmol/mol)
Result (µmol/mol)
Nitrogen
GC-PDHID
2
44
Oxygen
GC-PDHID
1
<1
Argon
GC-PDHID
1
<1
Water
Laser hygrometer
0.5
1.1
Carbon dioxide
GC-methanizer-FID
0.1
<0.1
Carbon monoxide
GC-methanizer-FID
0.05
<0.05
Methane
GC-FID
0.1
0.8
Total hydrocarbons, ex. methane (as C1)
GC-FID
0.1
<0.1
Helium
GC-TCD
25
<25
Ammonia
FTIR, 10 m cell
0.05
<0.05
Total sulfur
GC-FPD
0.05
<0.05
Hydrogen by difference: 99.995 % (mol, dry basis rounded)
Results relate only to the sample as received and are reported without an assessment of conformity to any fuel standard. Panel HP-2
does not include formaldehyde, formic acid, halogenated compounds or particulate. Analyst: 07. Reviewed: 02.
```

## KEL-26-118\_stack\_examination.pdf

[Open the file](inputs/KEL-26-118_stack_examination.pdf) · PDF, 183 KB

```
--- page 1 of 3 ---
Kittatinny Electrochemical Laboratories
KEL-26-118
Page 1
Post-test Examination of Ten CV310 Fuel Cell Stacks
Report KEL-26-118, 25 November 2026
Prepared for Stonemill Wholesale Grocers, Allentown, PA. Prepared by Melissa Banks, Principal Scientist,
Kittatinny Electrochemical Laboratories, Stroudsburg, PA.
1. Scope
Stonemill sent ten stacks for examination. Six (S1 to S6) were load tested, sampled and sectioned. Four (S7 to S10)
were bench tested only, at the client's request, and returned intact. KEL was asked to report condition. It was not
asked for, and does not give, an opinion on the cause or on responsibility.
ID
Stack S/N
Unit
Hours
Starts
Received
Work
S1
CV310-A-0140
CL-208
8,463
8,570
28-Oct
Full
S2
CV310-A-0117
FZ-114
8,952
7,079
28-Oct
Full
S3
CV310-B-0263
FZ-132
6,602
7,301
28-Oct
Full
S4
CV310-B-0230
CL-226
5,842
7,189
28-Oct
Full
S5
CV310-B-0243
FZ-117
4,502
2,820
28-Oct
Full
S6
CV310-A-0138
DR-403
9,134
7,487
28-Oct
Full
S7
CV310-A-0129
DR-426
8,097
5,973
28-Oct
Bench only
S8
CV310-B-0229
FZ-118
5,028
4,674
28-Oct
Bench only
S9
CV310-A-0126
DK-315
8,251
6,070
28-Oct
Bench only
S10
CV310-A-0112
CL-203
8,144
6,200
28-Oct
Bench only
2. Method
Bench conditions: 62 °C, H2 (99.9999 %)/air, stoichiometry 1.5/2.0, 80 % RH both sides, 20 kPag. Conditioned 4 h
before each curve. ECSA by CO stripping on cut-outs; hydrogen crossover by linear sweep at 0.4 V; catalyst layer
thickness by SEM on ion-milled sections, mean of 12 readings, cell 30 unless stated, standard deviation 0.3 µm.
Beginning-of-life values are from the manufacturer's build records and one unused CV310 cell supplied by the
manufacturer.
3. Load tests, S1 to S6
Cell avg (V) at A/cm²
0.1
0.2
0.4
0.6
0.8
1.0
1.2
Build record
0.832
0.798
0.756
0.724
0.695
0.665
0.633
S1
0.799
0.760
0.707
0.666
0.627
0.583
0.526
S2
0.799
0.760
0.707
0.667
0.628
0.584
0.527
S3
0.799
0.760
0.707
0.665
0.626
0.582
0.525
S4
0.799
0.760
0.708
0.667
0.629
0.585
0.528
S6
0.809
0.773
0.727
0.692
0.658
0.623
0.584
S5 could not be held above 0.4 A/cm². Cell 60 went negative within 40 s (Figure 2). In S1 to S4 and S6 the spread
between best and worst cell at 1.0 A/cm² was 14 to 23 mV, with no pattern by position.

--- page 2 of 3 ---
Kittatinny Electrochemical Laboratories
KEL-26-118
Page 2
Figure 1. Left, polarisation curves. Right, cathode catalyst layer thickness by position along the anode flow path.
Figure 2. S5 cell voltages at 0.4 A/cm², 40 s after loading.
4. Condition of S1 to S6
New
S1
S2
S3
S4
S6
S5 cell 30
S5 cell 60
ECSA, cathode (m²/g)
61
23
24
22
25
31
41
38
Cathode layer, anode inlet (µm)
11.0
8.8
9.0
8.7
9.1
10.3
10.5
10.4
Cathode layer, middle (µm)
11.0
7.1
7.4
7.0
7.3
10.1
10.4
10.2
Cathode layer, anode outlet (µm)
11.0
4.5
4.8
4.3
4.7
9.7
10.3
9.9
Anode layer, mean (µm)
4.0
3.9
4.0
3.9
3.9
4.0
3.9
1.5
Anode Ru:Pt (EDS, atomic)
0.98
0.95
0.96
0.95
0.97
0.95
0.96
0.31
H2 crossover (mA/cm²)
1.2
1.7
1.8
1.6
1.6
1.7
1.5
26
HFR (mΩ·cm²)
66
70
70
69
68
70
68
n/a
Ammonium in membrane leachate
(µg/cm²)
<0.2
<0.2
<0.2
<0.2
<0.2
<0.2
<0.2
<0.2
Cell 60 of S5 has pinholes over about 3 cm² near the anode outlet, with the anode microporous layer pitted. Cell 59
shows the same to a lesser degree. Gas diffusion layers, seals and plates of all six stacks are unremarkable. Sulfur
on the electrodes could not be distinguished from the sulfonic acid groups of the ionomer.

--- page 3 of 3 ---
Kittatinny Electrochemical Laboratories
KEL-26-118
Page 3
5. Voltage loss at 1.0 A/cm²
mV below build record
S1
S2
S3
S4
S6
Kinetic, from ECSA (70 mV/decade)
30
28
31
27
21
Ohmic, from HFR
4
4
3
2
4
Remainder, oxygen transport
48
49
49
51
17
Total
82
81
83
80
42
6. Bench tests, S7 to S10
Each stack was run on neat hydrogen at 0.6 A/cm² for 6 h with three short excursions to 0.2 V per cell, then
measured at 1.0 A/cm². Air-side and fuel-side leak checks passed on all four.
Tag reading at
removal (V)
As received, first
hour (V)
After 6 h protocol
(V)
Crossover
(mA/cm²)
HFR (mΩ·cm²)
S7
0.568
0.609
0.621
1.6
69
S8
0.582
0.612
0.621
1.5
68
S9
0.573
0.611
0.623
1.6
69
S10
0.568
0.608
0.621
1.7
70
At the client's request S7 was then fed hydrogen with 1.0 ppm CO, no air bleed. Cell average at 1.0 A/cm² fell from
0.621 V to 0.588 V over 3 h and levelled off. On neat hydrogen it was back to 0.620 V after 2 h.
7. Retained material
Sections and micrographs are held at KEL until 30 November 2028. S7 to S10 were returned to DC7 on 23
November 2026.
Melissa Banks
```

## RE\_DC7\_trucks\_bits\_for\_the\_report.eml

[Open the file](inputs/RE_DC7_trucks_bits_for_the_report.eml) · email, 3 KB

```
From: Sophia Butler <sophia.butler@stonemillgrocers.com>
To: Cheyenne Bowman <cheyenne.bowman@stonemillgrocers.com>
Cc: Julia Evans <julia.evans@stonemillgrocers.com>, Frances Stewart <frances.stewart@stonemillgrocers.com>
Date: Wed, 09 Dec 2026 16:58:00 -0500
Subject: RE: RE: DC7 trucks, bits for the report

Cheyenne, answers below.

Timers. I can change any of them from the supervisor menu in a minute, but I
can't just put everybody back to 10. Before April, with every truck on the
floor, we were using 177 kg a day and running short by Thursday night. The
compressor and storage top out at 170. With the 82 trucks on 3 minutes we
were at 167. It is lower than that right now with so many parked, but Jean
wants every truck back on the floor for Easter, and I have to be able to
fuel them. One truck is much like another on this.

Dock won't thank you for 3 minutes. The dry aisle people don't care either
way.

Freezer parking. The vestibule takes 10 trucks, no more, and fire lane rules
mean that isn't changing. The rest live in the freezer between shifts.

Christmas. We shut at 1400 Thursday 24 December and start again 0500 Monday
28 December. Freezer trucks stay where they are, same as last year. No one
on site except security and refrigeration.

Rentals. I have 12 battery trucks on hire until the end of March.

Sophia Butler
Maintenance Manager, DC7

From: Frances Stewart
Sent: Wednesday, December 9, 2026 11:20 AM
To: Cheyenne Bowman
Cc: Sophia Butler; Julia Evans
Subject: RE: DC7 trucks, bits for the report

Cheyenne,

Replacement stacks from Corvane are 16 weeks from order, sold in lots of 5.
Their price holds for orders placed by 29 January. I need one number that
gets us to the end of June, with the reasoning, because I only want to go to
Jean once. We have no new spares left.

Just for us: Jean would take half credit on all 23 and call it done if
Corvane offered it. Please keep that inside the building.

Frances Stewart
Category Manager, Equipment

From: Julia Evans
Sent: Tuesday, December 8, 2026 2:05 PM
To: Cheyenne Bowman
Cc: Sophia Butler
Subject: RE: DC7 trucks, bits for the report

Hi Cheyenne,

Incident 26-0811: packing leak at the FZ-2 valve station on 11 August. Peak
reading 14 ppm, alarm at 0910, all clear at 1225. Trucks were driven out to
the dock during the alarm. The room was ventilated before they went back.
The detectors in FZ-1, the cooler and the dock did not move. I would like
the report to say one way or the other whether it hurt the fuel cells,
because it is on my open actions list.

Julia Evans
Refrigeration and Process Safety Manager
```

## RE\_June\_hydrogen\_sample\_N26-1904.eml

[Open the file](inputs/RE_June_hydrogen_sample_N26-1904.eml) · email, 2 KB

```
From: Leticia Mason <leticia.mason@tririversgas.com>
To: Cheyenne Bowman <cheyenne.bowman@stonemillgrocers.com>
Date: Wed, 22 Jul 2026 15:41:00 -0400
Subject: RE: June hydrogen sample N26-1904

Hi Cheyenne,

Thanks for sending the certificate. We have been through it with our plant
people.

We do not accept the result. Nitrogen, oxygen and argon are there in the
proportions you get from air, so air got into the cylinder when it was
filled or connected. Once a sample is compromised like that, nothing on the
certificate can be relied on, the CO included. Our own certificate for both
loads shows CO below 1 ppm, which is in specification.

For your records, the two loads from the alternate fill point in South
Jersey were:

  Trailer TT-118, on site 15 Jun, changed out 22 Jun
  Trailer TT-121, on site 22 Jun, changed out 27 Jun

Our main plant was down for a PSA bed change. Product from 27 June onward is
from the main plant, same as before 15 June.

The supply agreement, TRG-2231, calls for hydrogen to SAE J2719 at the
dispenser inlet, and that is what we ship to.

Happy to talk.

Leticia Mason
Quality Manager
Tri-Rivers Gas Products, Conshohocken, PA

-----Original Message-----
From: Cheyenne Bowman
Sent: Friday, July 10, 2026 9:12 AM
To: Leticia Mason
Subject: June hydrogen sample N26-1904

Leticia,

Attached is the lab certificate for the 18 June sample at DC7. CO is 0.92
ppm and oxygen 314 ppm. We had sluggish trucks all over the building from
about the 17th. They mostly came good again after the weekend of the 27th.
Can you tell me what was different about the loads that fortnight?

We took another sample on 8 July and I will send it when I have it.

Thanks,
Cheyenne
```

## SW-2023-1187\_Schedule\_C\_stack\_warranty.docx

[Open the file](inputs/SW-2023-1187_Schedule_C_stack_warranty.docx) · Word document, 37 KB

#### Supply and Support Agreement SW-2023-1187

between Corvane Power Systems, Inc. ("Seller") and Stonemill Wholesale Grocers, Inc. ("Buyer"), dated 9 October 2023. Extract held by MHE & Energy Engineering: Schedule C only.

##### Schedule C. Fuel cell stack warranty

C.1 Seller warrants each CV310 stack for 10,000 operating hours or 48 months from commissioning, whichever comes first, against (a) defects in material and workmanship, (b) defects in design, including the design of firmware issued by Seller, and (c) loss of performance to an average cell voltage below 0.585 V at 1.0 A/cm² under the conditions of Manual section 9.1.

C.2 Remedy is repair or replacement of the stack, or credit for the unexpired share of the 10,000 hours, at Seller's choice.

C.3 The warranty does not cover loss of performance to the extent it is caused by: (a) hydrogen that does not meet SAE J2719; (b) use or parking outside the limits in the Operator and Service Manual or a current service bulletin; (c) firmware not supported by Seller at the time; (d) collision, fire or flood.

C.4 Where more than one cause is present, the parties will rely on engineering evidence to decide the extent to which each contributed.

C.5 Buyer will give Seller reasonable access to failed stacks and service data. Each party will share its technical findings with the other.

C.6 Settings changed by Buyer within the ranges given in the Manual are use within limits.
