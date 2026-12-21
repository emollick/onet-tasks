# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AV40\_EOL\_R14\_program\_listing.txt

[Open the file](inputs/AV40_EOL_R14_program_listing.txt) · text, 2 KB

```
; AV40_EOL_R14   Line 6 OP80   nests 1-4 (same program in each, nests run independently)
; saved 2026-01-19  J. Reid
; listing printed 2026-11-06 14:41
; mode: SEQUENTIAL unless PAR flag set on a step
; on FAIL: stop at failing step, go to 120, operator reseats, restart from 010
; attempts: set by line controller (3)

STEP NAME     SETTINGS                                              LIMIT          FAIL  PAR    NOM s  AVG s
010  CLAMP    lift, clamp, probe head engage                                       -     0        9.0    9.0
020  SCAN     read serial, load recipe                                             -     0        3.0    3.0
030  HIPOT    VAC=1480 RAMP=3.0 DWELL=60.0 DISCH=2.0 LO=2.0mA       HI=4.5mA       E11   0       65.0   65.0
040  CONTACT  4-wire, 12 probes, then power up DUT                  <=150 mohm     E21   0        8.0    8.0
050  HOME     drive CCW stop, CW stop                                              -     0       22.0   22.0
060  RUNIN    STROKES=4 BRAKE=3.0Nm                                 0.35..0.50 A   -     0       48.0   48.0
070  CAL      zero, span against nest encoder                                      -     0       30.0   30.0
080  TORQUE   arm at 45 deg, stall 2 s, return                      >=41.0 Nm      E42   0       26.0   26.0
090  VERIFY   POINTS=10 MOVE=1.5 SETTLE=5.0 (fixed)                 +/-0.50 deg    E34   0       65.0   65.0
100  WRITE    serial + cal constants, lock memory                                  -     0        9.0    9.0
110  LABEL    send to printer, WAIT for print done                                 -     0        8.0    8.0
120  RELEASE  vent, retract, unclamp                                               -     0        7.0    7.0

TOTAL, all steps passed                                                                         300.0  300.0

; AVG = mean of the 500 passed runs before the listing was printed
; reseat by operator after a FAIL takes 14 to 28 s and is not in the total
; step 110: label data is serial, date code and part number from step 020
; step 090 order: 0 22.5 45 67.5 90 67.5 45 22.5 0 45 deg
; step 090 SETTLE accepts 0.1 to 20.0 s, same value for all points
; step order can be changed in the editor. Steps with the same PAR number run together.
; hipot channel: 0-5000 VAC, DWELL 0.1-999 s, trip 0.1-20.0 mA
; end of listing
```

## AV40\_audit\_and\_claims.xlsx

[Open the file](inputs/AV40_audit_and_claims.xlsx) · Excel workbook, 25 KB

**Sheet: Audit log**

| AV-40 outgoing audit log - Line 6 - 2026-10-26 to 2026-11-06 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Reason: SOS = first five off OP80 each shift. 2HR = two-hourly pull. RTP = passed OP80 after an earlier failed attempt (all E34 and E42, every fifth of the rest). |   |   |   |   |   |   |   |   |   |
| Bench: units stand in the audit room until the next working day, then 0/45/90° both directions, largest signed error recorded. Limits per CP-AV40: position ±1.0°, torque 40 N·m min. |   |   |   |   |   |   |   |   |   |
| Audit no. | Serial | Left OP80 | Reason | Nest | Bench test | Room temp, °C | Max position error, deg | Stall torque, N·m | Result |
| A26-2207 | 4184005 | 2026-10-26 06:05 | SOS | 1 | 2026-10-27 09:00 | 23.3 | -0.36 | 44.6 | PASS |
| A26-2208 | 4184006 | 2026-10-26 06:05 | SOS | 2 | 2026-10-27 09:00 | 22.1 | -0.29 | 44.5 | PASS |
| A26-2209 | 4184008 | 2026-10-26 06:05 | SOS | 4 | 2026-10-27 09:00 | 23.5 | -0.14 | 44.5 | PASS |
| A26-2210 | 4184011 | 2026-10-26 06:10 | SOS | 4 | 2026-10-27 09:00 | 22.9 | -0.35 | 47 | PASS |
| A26-2211 | 4184009 | 2026-10-26 06:10 | SOS | 1 | 2026-10-27 09:00 | 22.5 | 0.02 | 44.1 | PASS |
| A26-2212 | 4184015 | 2026-10-26 06:52 | 2HR | 1 | 2026-10-27 09:00 | 23 | 0.81 | 45.7 | PASS |
| A26-2213 | 4184037 | 2026-10-26 07:21 | RTP | 3 | 2026-10-27 09:00 | 23 | 0.37 | 46.3 | PASS |
| A26-2214 | 4184095 | 2026-10-26 08:36 | RTP | 3 | 2026-10-27 09:00 | 22.8 | 0.32 | 45.1 | PASS |
| A26-2215 | 4184106 | 2026-10-26 08:50 | 2HR | 2 | 2026-10-27 09:00 | 23.8 | 0.46 | 45.4 | PASS |
| A26-2216 | 4184180 | 2026-10-26 10:28 | RTP | 2 | 2026-10-27 09:00 | 23.3 | 0.36 | 46.7 | PASS |
| A26-2217 | 4184197 | 2026-10-26 10:51 | 2HR | 1 | 2026-10-27 09:00 | 22.8 | 0.48 | 40 | PASS |
| A26-2218 | 4184270 | 2026-10-26 12:32 | RTP | 1 | 2026-10-27 09:00 | 22.9 | 0.57 | 46.5 | PASS |
| A26-2219 | 4184286 | 2026-10-26 12:50 | 2HR | 4 | 2026-10-27 09:00 | 22.6 | 0.63 | 48 | PASS |
| A26-2220 | 4184295 | 2026-10-26 13:06 | RTP | 1 | 2026-10-27 09:00 | 22.8 | 0.32 | 40.9 | PASS |
| A26-2221 | 4184363 | 2026-10-26 15:05 | SOS | 2 | 2026-10-27 09:00 | 23.1 | -0.14 | 46.1 | PASS |
| A26-2222 | 4184365 | 2026-10-26 15:05 | SOS | 4 | 2026-10-27 09:00 | 23.5 | 0.41 | 44 | PASS |
| A26-2223 | 4184362 | 2026-10-26 15:05 | SOS | 1 | 2026-10-27 09:00 | 22.8 | 0.07 | 47.9 | PASS |
| A26-2224 | 4184364 | 2026-10-26 15:05 | SOS | 3 | 2026-10-27 09:00 | 22.6 | 0.13 | 45.5 | PASS |
| A26-2225 | 4184366 | 2026-10-26 15:10 | SOS | 2 | 2026-10-27 09:00 | 23 | -0.02 | 45.3 | PASS |
| A26-2226 | 4184379 | 2026-10-26 15:50 | 2HR | 1 | 2026-10-27 09:00 | 23 | 0.98 | 47.2 | PASS |
| A26-2227 | 4184378 | 2026-10-26 15:51 | RTP | 3 | 2026-10-27 09:00 | 23.7 | 0.65 | 47.1 | PASS |
| A26-2228 | 4184377 | 2026-10-26 15:52 | RTP | 4 | 2026-10-27 09:00 | 23.4 | 0.58 | 40.8 | PASS |
| A26-2229 | 4184469 | 2026-10-26 17:50 | 2HR | 3 | 2026-10-27 09:00 | 23.4 | 0.43 | 46.2 | PASS |
| A26-2230 | 4184501 | 2026-10-26 18:32 | RTP | 4 | 2026-10-27 09:00 | 23.6 | 0.59 | 46.1 | PASS |
| A26-2231 | 4184561 | 2026-10-26 19:50 | 2HR | 4 | 2026-10-27 09:00 | 22.8 | 0.65 | 43.5 | PASS |
| A26-2232 | 4184575 | 2026-10-26 20:11 | RTP | 3 | 2026-10-27 09:00 | 22.9 | 0.67 | 44.4 | PASS |
| A26-2233 | 4184574 | 2026-10-26 20:14 | RTP | 2 | 2026-10-27 09:00 | 23.2 | 0.69 | 45.8 | PASS |
| A26-2234 | 4184648 | 2026-10-26 21:50 | 2HR | 4 | 2026-10-27 09:00 | 23.2 | 0.39 | 46.8 | PASS |
| A26-2235 | 4184660 | 2026-10-26 22:07 | RTP | 4 | 2026-10-27 09:00 | 22.3 | 0.18 | 46.2 | PASS |
| A26-2236 | 4184689 | 2026-10-26 22:55 | RTP | 2 | 2026-10-27 09:00 | 23.8 | 0.17 | 40.7 | PASS |
| A26-2237 | 4184693 | 2026-10-26 23:03 | RTP | 4 | 2026-10-27 09:00 | 22.9 | -0.14 | 39.9 | FAIL |
| A26-2238 | 4184718 | 2026-10-27 06:04 | SOS | 1 | 2026-10-28 09:00 | 23.1 | -0.22 | 45.1 | PASS |
| A26-2239 | 4184719 | 2026-10-27 06:05 | SOS | 2 | 2026-10-28 09:00 | 23.1 | -0.11 | 42.8 | PASS |
| A26-2240 | 4184721 | 2026-10-27 06:05 | SOS | 4 | 2026-10-28 09:00 | 23 | 0.18 | 45.6 | PASS |
| A26-2241 | 4184722 | 2026-10-27 06:10 | SOS | 1 | 2026-10-28 09:00 | 22.4 | 0.01 | 44 | PASS |
| A26-2242 | 4184723 | 2026-10-27 06:10 | SOS | 2 | 2026-10-28 09:00 | 23.1 | 0.21 | 43.5 | PASS |
| A26-2243 | 4184720 | 2026-10-27 06:28 | RTP | 3 | 2026-10-28 09:00 | 23.5 | -0.06 | 47.2 | PASS |
| A26-2244 | 4184736 | 2026-10-27 06:50 | 2HR | 3 | 2026-10-28 09:00 | 22.8 | 1.18 | 44.5 | FAIL |
| A26-2245 | 4184765 | 2026-10-27 07:31 | RTP | 2 | 2026-10-28 09:00 | 22.5 | -0.1 | 45 | PASS |
| A26-2246 | 4184824 | 2026-10-27 08:50 | 2HR | 3 | 2026-10-28 09:00 | 23.3 | 0.61 | 46.7 | PASS |
| A26-2247 | 4184843 | 2026-10-27 09:19 | RTP | 3 | 2026-10-28 09:00 | 22.9 | 0.19 | 46.3 | PASS |
| A26-2248 | 4184898 | 2026-10-27 10:33 | RTP | 1 | 2026-10-28 09:00 | 23 | 0.75 | 40.5 | PASS |
| A26-2249 | 4184914 | 2026-10-27 10:50 | 2HR | 2 | 2026-10-28 09:00 | 22.4 | 0.8 | 44.6 | PASS |
| A26-2250 | 4184934 | 2026-10-27 11:21 | RTP | 4 | 2026-10-28 09:00 | 23 | 0.24 | 44 | PASS |
| A26-2251 | 4184980 | 2026-10-27 12:26 | RTP | 2 | 2026-10-28 09:00 | 22.1 | 0.45 | 40.5 | PASS |
| A26-2252 | 4184989 | 2026-10-27 12:36 | RTP | 3 | 2026-10-28 09:00 | 22.9 | 0.39 | 46.5 | PASS |
| A26-2253 | 4185002 | 2026-10-27 12:51 | 2HR | 3 | 2026-10-28 09:00 | 23.3 | 0.6 | 42.3 | PASS |
| A26-2254 | 4185076 | 2026-10-27 14:33 | RTP | 2 | 2026-10-28 09:00 | 22.2 | 0.33 | 46.4 | PASS |
| A26-2255 | 4185079 | 2026-10-27 15:05 | SOS | 2 | 2026-10-28 09:00 | 23.1 | 0.17 | 45.2 | PASS |
| A26-2256 | 4185080 | 2026-10-27 15:05 | SOS | 3 | 2026-10-28 09:00 | 22.4 | 0.01 | 46.3 | PASS |
| A26-2257 | 4185081 | 2026-10-27 15:05 | SOS | 4 | 2026-10-28 09:00 | 22.9 | -0.26 | 47.4 | PASS |
| A26-2258 | 4185078 | 2026-10-27 15:05 | SOS | 1 | 2026-10-28 09:00 | 22.4 | -0.01 | 46.5 | PASS |
| A26-2259 | 4185082 | 2026-10-27 15:10 | SOS | 2 | 2026-10-28 09:00 | 22.7 | 0 | 46 | PASS |
| A26-2260 | 4185095 | 2026-10-27 15:50 | 2HR | 3 | 2026-10-28 09:00 | 23 | 0.75 | 44.7 | PASS |
| A26-2261 | 4185101 | 2026-10-27 16:00 | RTP | 1 | 2026-10-28 09:00 | 22.3 | 0.68 | 45.9 | PASS |
| A26-2262 | 4185137 | 2026-10-27 16:50 | RTP | 3 | 2026-10-28 09:00 | 22.4 | 0.4 | 40.2 | PASS |

… (261 more rows in the original file)

**Sheet: Roll-up**

| Roll-up by week |   |   |   |   |   |
|---|---|---|---|---|---|
| Week | Reason | Pulled | Pass | Fail | Pass % |
| Week of 26 Oct | SOS | 50 | 50 | 0 | 1 |
| Week of 26 Oct | 2HR | 40 | 36 | 4 | 0.9 |
| Week of 26 Oct | RTP | 70 | 66 | 4 | 0.943 |
| Week of 2 Nov | SOS | 50 | 50 | 0 | 1 |
| Week of 2 Nov | 2HR | 40 | 34 | 6 | 0.85 |
| Week of 2 Nov | RTP | 67 | 60 | 7 | 0.896 |
| Both weeks | All | 317 | 296 | 21 | 0.934 |

**Sheet: Nest master checks**

| OP80 nest master check - master unit M-017, start of shift |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Reading at 45° less certified value. Master held at room temperature. Limit ±0.15°. |   |   |   |   |   |   |
| Date | Shift | Nest 1, deg | Nest 2, deg | Nest 3, deg | Nest 4, deg | By |
| 2026-10-26 | 1 | -0.01 | 0 | 0.05 | -0.03 | KA |
| 2026-10-26 | 2 | 0.03 | -0.02 | 0.04 | -0.05 | KA |
| 2026-10-27 | 1 | 0.02 | -0.02 | 0.03 | -0.01 | KA |
| 2026-10-27 | 2 | 0 | -0.04 | 0.01 | 0 | KA |
| 2026-10-28 | 1 | 0.01 | -0.02 | 0.06 | -0.02 | LC |
| 2026-10-28 | 2 | 0.07 | 0 | -0.01 | -0.05 | DM |
| 2026-10-29 | 1 | -0.02 | 0.01 | -0.01 | -0.02 | DM |
| 2026-10-29 | 2 | 0.03 | -0.01 | 0.02 | -0.04 | KA |
| 2026-10-30 | 1 | 0.07 | -0.01 | 0.02 | -0.04 | LC |
| 2026-10-30 | 2 | 0.01 | -0.01 | 0.02 | -0.02 | LC |
| 2026-11-02 | 1 | 0.03 | -0.03 | 0.08 | -0.03 | LC |
| 2026-11-02 | 2 | 0.03 | 0.05 | 0.05 | -0.01 | KA |
| 2026-11-03 | 1 | 0.01 | 0 | 0 | -0.05 | DM |
| 2026-11-03 | 2 | 0.01 | 0.01 | 0.06 | -0.02 | LC |
| 2026-11-04 | 1 | 0.05 | 0.02 | 0.06 | -0.02 | DM |
| 2026-11-04 | 2 | 0.03 | 0.02 | 0.01 | -0.01 | KA |
| 2026-11-05 | 1 | 0.02 | -0.04 | 0.01 | 0 | LC |
| 2026-11-05 | 2 | 0.07 | -0.01 | 0.06 | -0.03 | LC |
| 2026-11-06 | 1 | 0.03 | 0.01 | 0.05 | -0.05 | LC |
| 2026-11-06 | 2 | 0.03 | -0.01 | 0.03 | -0.02 | KA |

**Sheet: Claims by month**

| AV-40 warranty claims by month received |   |   |
|---|---|---|
| Source: service desk. Typical time from shipment to barn commissioning 4 to 8 weeks. |   |   |
| Month | "Inlet does not close at 0 %" / position off | All other causes |
| 2025-06 | 2 | 5 |
| 2025-07 | 3 | 4 |
| 2025-08 | 2 | 6 |
| 2025-09 | 1 | 5 |
| 2025-10 | 3 | 7 |
| 2025-11 | 4 | 8 |
| 2025-12 | 3 | 9 |
| 2026-01 | 3 | 10 |
| 2026-02 | 4 | 8 |
| 2026-03 | 2 | 7 |
| 2026-04 | 3 | 6 |
| 2026-05 | 3 | 5 |
| 2026-06 | 6 | 5 |
| 2026-07 | 9 | 6 |
| 2026-08 | 11 | 4 |
| 2026-09 | 12 | 6 |
| 2026-10 | 14 | 8 |

## CP-AV40\_revD\_control\_plan.pdf

[Open the file](inputs/CP-AV40_revD_control_plan.pdf) · PDF, 45 KB

```
CP-AV40 rev D   Page 1
Halvorsen Barn Systems, Inc.
Control plan CP-AV40, revision D, 2026-01-19
Product: AV-40 inlet actuator, 120/240 V AC, 60 Hz, 40 N·m, 0° to 90°. Line 6, Minneapolis. Phase: production. Owner: Layla Castillo, Quality.
No.
Station
Characteristic
Requirement
How checked
Sample
If out of limits
1
OP10
Housing seated, bore clean
Both dowels seated, no chips
Visual
100%
Correct before release
2
OP20
Grease mass
2.4 g ± 0.2 g
Dispenser weigh check
1 per shift
Stop, purge, recheck
3
OP20
Gears present
4 of 4
Camera
100%
OP20 spur
4
OP30
Epoxy mass
0.11 g ± 0.02 g
Bead camera, weigh check 1 per
shift
100%
Change tip, hold last good
5
OP40
Magnet bond cure
Bond line at 120 °C or above for 12 min or
more, every pallet
Oven air and dwell logged. Profile
run after any oven change
Continuous
Hold for Quality
6
OP40
Part temperature
130 °C max (magnet grade limit)
Profile run
As item 5
Hold for Quality
7
OP40
Magnet bond strength
350 N push-out min at room temperature
Destructive push-out
3 per week
Stop line, hold to last good
8
OP60
Motor and board screws
1.1 N·m ± 0.1 N·m
Driver torque and angle
100%
OP60 spur
9
OP70
Cover screws, gasket
1.4 N·m ± 0.1 N·m, gasket not pinched
Driver torque and angle, visual
100%
Rework cover
10
OP80
Dielectric withstand, line and
neutral to ground
1,480 V AC, 60 s, no breakdown. Agency
production-line test (UL 60730, file held by
Compliance)
Hipot, trip 4.5 mA
100%
Section 8 of WI-6-0412
11
OP80
Run-in
4 full strokes before calibration
Tester
100%
Retest
12
OP80
Stall torque
40 N·m min at room temperature. Test limit
41 N·m
Torque arm, repeatability 0.8 N·m
(1 sigma)
100%
Section 8 of WI-6-0412
13
OP80
Position at verify
±0.5° from command
Nest reference encoder,
repeatability 0.15° (1 sigma)
100%
Section 8 of WI-6-0412
14
Audit
Position accuracy, 0° to 90°,
both directions
±1.0° with the unit at 23 °C ± 3 °C. Drawing
requirement
Audit bench, repeatability 0.03°
Per QP-8-021
Repair, log
15
Audit
Stall torque
40 N·m min at 23 °C ± 3 °C. Drawing
requirement
Audit bench, repeatability 0.12
N·m
Per QP-8-021
Repair, log
16
OP90
Label and pack
Serial matches unit
Scanner
100%
Reprint
A change to any requirement or sample size in this plan needs approval by Quality. A change to item 10 also needs approval by Compliance.
```

## EP-238\_technical\_data\_sheet.pdf

[Open the file](inputs/EP-238_technical_data_sheet.pdf) · PDF, 45 KB

```
TDS-238 issue 6   Page 1
Corvane Adhesives
EP-238 one-part heat-cure epoxy
Technical data sheet TDS-238, issue 6, March 2025
Description
EP-238 is a grey, thixotropic, one-part epoxy for bonding ferrite and rare-earth magnets to steel, aluminum and
filled plastics. It keeps its strength through thermal cycling and has good resistance to moisture and ammonia.
Uncured properties
Property
Value
Method
Viscosity at 25 °C, 10 rpm
68,000 mPa·s
Cone and plate
Density
1.42 g/cm³
Pycnometer
Work life at 25 °C
7 days
Viscosity doubles
Storage
6 months at 2 °C to 8 °C
Minimum cure schedules
Bond line temperature
Time at temperature
Lap shear, steel, 23 °C
100 °C
60 min
24 MPa
120 °C
12 min
27 MPa
140 °C
5 min
28 MPa
Times are for the bond line at the stated temperature. They do not include the time the parts and fixture take to
heat up, which depends on oven loading, air flow and part mass. Confirm with thermocouples in the production
oven.
Cured properties (12 min at 120 °C)
Property
Value
Glass transition temperature (DSC)
128 °C
Coefficient of thermal expansion below Tg
46 × 10⁻⁶ per °C
Hardness
Shore D 84
Service range
-40 °C to 150 °C
Lap shear after 1,000 h, 85 °C, 85% RH
22 MPa
Undercured bonds
A bond that has not had a full schedule can pass a push-out test at room temperature and still lose strength in
service with heat and moisture. Judge cure by time and temperature, or by DSC, not by handling strength alone.
Directions for use
Bring cartridges to room temperature before use. Surfaces must be dry and free of oil. Apply enough to fill a gap
of 0.05 mm to 0.25 mm. Do not move the magnet until the bond has gelled. Parts may be cooled in moving air as
soon as they leave the oven.
Health and safety
May cause an allergic skin reaction. Read the safety data sheet before use.
```

## L6\_OP80\_results\_2026-10-26\_to\_11-06.csv

[Open the file](inputs/L6_OP80_results_2026-10-26_to_11-06.csv) · CSV table, 711 KB

| serial | pallet | nest | attempt | start | end | result | fail\_code | hipot\_leak\_mA | contact\_mohm | runin\_amp | cal\_zero\_deg | stall\_torque\_Nm | verify\_max\_dev\_deg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4184005 | P22 | 1 | 1 | 2026-10-26 06:00:05 | 2026-10-26 06:05:02 | PASS |   | 3.48 | 53 | 0.446 | 0.77 | 45.6 | -0.06 |
| 4184006 | P18 | 2 | 1 | 2026-10-26 06:00:05 | 2026-10-26 06:05:06 | PASS |   | 3.86 | 67 | 0.397 | -0.99 | 43.6 | -0.17 |
| 4184008 | P20 | 4 | 1 | 2026-10-26 06:00:05 | 2026-10-26 06:05:07 | PASS |   | 3.57 | 51 | 0.426 | 1.03 | 45.3 | 0.06 |
| 4184009 | P37 | 1 | 1 | 2026-10-26 06:05:08 | 2026-10-26 06:10:12 | PASS |   | 4.13 | 61 | 0.400 | 0.81 | 44.0 | -0.30 |
| 4184011 | P32 | 4 | 1 | 2026-10-26 06:05:12 | 2026-10-26 06:10:11 | PASS |   | 3.64 | 53 | 0.389 | -0.62 | 45.9 | 0.22 |
| 4184010 | P01 | 2 | 1 | 2026-10-26 06:05:12 | 2026-10-26 06:10:12 | PASS |   | 3.80 | 57 | 0.417 | -2.04 | 45.1 | 0.09 |
| 4184007 | P05 | 3 | 1 | 2026-10-26 06:06:06 | 2026-10-26 06:11:02 | PASS |   | 3.80 | 76 | 0.428 | 1.00 | 44.1 | 0.01 |
| 4184012 | P27 | 1 | 1 | 2026-10-26 06:10:17 | 2026-10-26 06:15:15 | PASS |   | 3.55 | 70 | 0.408 | 1.05 | 44.2 | 0.01 |
| 4184013 | P10 | 2 | 1 | 2026-10-26 06:10:17 | 2026-10-26 06:15:17 | PASS |   | 3.38 | 55 | 0.405 | -0.54 | 44.9 | 0.01 |
| 4184014 | P34 | 4 | 1 | 2026-10-26 06:10:17 | 2026-10-26 06:15:19 | PASS |   | 3.73 | 74 | 0.438 | -0.53 | 47.0 | 0.03 |
| 4184015 | P44 | 1 | 1 | 2026-10-26 06:47:04 | 2026-10-26 06:52:07 | PASS |   | 3.86 | 60 | 0.405 | -1.75 | 46.6 | 0.11 |
| 4184016 | P19 | 2 | 1 | 2026-10-26 06:47:54 | 2026-10-26 06:52:51 | PASS |   | 3.47 | 82 | 0.400 | -0.02 | 45.2 | 0.02 |
| 4184017 | P30 | 3 | 1 | 2026-10-26 06:48:44 | 2026-10-26 06:53:44 | PASS |   | 3.77 | 70 | 0.437 | -0.77 | 46.2 | -0.06 |
| 4184018 | P04 | 4 | 1 | 2026-10-26 06:49:35 | 2026-10-26 06:54:36 | PASS |   | 3.53 | 68 | 0.433 | 0.80 | 46.6 | -0.05 |
| 4184019 | P11 | 1 | 1 | 2026-10-26 06:52:13 | 2026-10-26 06:57:10 | PASS |   | 3.67 | 81 | 0.411 | -1.44 | 45.5 | 0.18 |
| 4184020 | P35 | 2 | 1 | 2026-10-26 06:52:57 | 2026-10-26 06:57:59 | PASS |   | 3.43 | 61 | 0.433 | 1.75 | 48.3 | 0.11 |
| 4184021 | P06 | 3 | 1 | 2026-10-26 06:53:50 | 2026-10-26 06:58:53 | PASS |   | 3.61 | 60 | 0.396 | -0.71 | 41.0 | 0.12 |
| 4184022 | P08 | 4 | 1 | 2026-10-26 06:54:42 | 2026-10-26 06:59:41 | PASS |   | 3.79 | 61 | 0.430 | -0.59 | 43.4 | 0.10 |
| 4184023 | P07 | 1 | 1 | 2026-10-26 06:57:16 | 2026-10-26 07:02:19 | PASS |   | 3.57 | 62 | 0.395 | -0.74 | 47.8 | 0.29 |
| 4184024 | P24 | 2 | 1 | 2026-10-26 06:58:04 | 2026-10-26 07:03:03 | PASS |   | 3.68 | 61 | 0.421 | 1.42 | 46.9 | -0.10 |
| 4184025 | P25 | 3 | 1 | 2026-10-26 06:58:58 | 2026-10-26 07:03:57 | PASS |   | 3.52 | 87 | 0.413 | -0.41 | 48.8 | 0.14 |
| 4184026 | P31 | 4 | 1 | 2026-10-26 06:59:46 | 2026-10-26 07:04:46 | PASS |   | 3.72 | 66 | 0.425 | -2.23 | 46.0 | 0.09 |
| 4184027 | P29 | 1 | 1 | 2026-10-26 07:02:25 | 2026-10-26 07:07:25 | PASS |   | 3.77 | 60 | 0.413 | 0.31 | 44.0 | -0.15 |
| 4184028 | P13 | 2 | 1 | 2026-10-26 07:03:09 | 2026-10-26 07:08:10 | PASS |   | 3.74 | 62 | 0.393 | 0.24 | 43.9 | 0.22 |
| 4184029 | P02 | 3 | 1 | 2026-10-26 07:04:03 | 2026-10-26 07:09:05 | PASS |   | 3.59 | 72 | 0.399 | -1.95 | 44.4 | 0.31 |
| 4184030 | P39 | 4 | 1 | 2026-10-26 07:04:51 | 2026-10-26 07:09:55 | PASS |   | 3.45 | 63 | 0.435 | -1.42 | 46.3 | 0.17 |
| 4184031 | P36 | 1 | 1 | 2026-10-26 07:07:30 | 2026-10-26 07:12:30 | PASS |   | 3.65 | 50 | 0.424 | -0.97 | 47.1 | -0.18 |
| 4184032 | P15 | 2 | 1 | 2026-10-26 07:08:16 | 2026-10-26 07:13:22 | PASS |   | 3.73 | 48 | 0.399 | -0.44 | 47.6 | 0.01 |
| 4184033 | P41 | 3 | 1 | 2026-10-26 07:09:10 | 2026-10-26 07:14:11 | PASS |   | 3.80 | 79 | 0.406 | -0.52 | 45.1 | 0.15 |
| 4184034 | P43 | 4 | 1 | 2026-10-26 07:10:00 | 2026-10-26 07:15:00 | PASS |   | 3.60 | 75 | 0.405 | -0.57 | 44.7 | -0.02 |
| 4184035 | P46 | 1 | 1 | 2026-10-26 07:12:36 | 2026-10-26 07:17:36 | PASS |   | 3.73 | 82 | 0.362 | -1.86 | 44.4 | 0.01 |
| 4184036 | P48 | 2 | 1 | 2026-10-26 07:13:27 | 2026-10-26 07:18:25 | PASS |   | 3.64 | 64 | 0.423 | 0.66 | 45.8 | 0.22 |
| 4184037 | P40 | 3 | 1 | 2026-10-26 07:14:16 | 2026-10-26 07:15:48 | FAIL | E21 | 3.91 | 665 |   |   |   |   |
| 4184038 | P12 | 4 | 1 | 2026-10-26 07:15:06 | 2026-10-26 07:20:06 | PASS |   | 4.22 | 59 | 0.441 | 0.05 | 44.2 | 0.01 |
| 4184037 | P40 | 3 | 2 | 2026-10-26 07:16:15 | 2026-10-26 07:21:13 | PASS |   | 3.88 | 74 | 0.428 | -0.03 | 46.5 | -0.05 |
| 4184039 | P16 | 1 | 1 | 2026-10-26 07:17:41 | 2026-10-26 07:22:39 | PASS |   | 3.82 | 40 | 0.396 | 0.67 | 46.4 | 0.18 |
| 4184040 | P47 | 2 | 1 | 2026-10-26 07:18:30 | 2026-10-26 07:23:30 | PASS |   | 3.42 | 74 | 0.415 | -0.61 | 47.7 | 0.05 |
| 4184041 | P23 | 4 | 1 | 2026-10-26 07:20:12 | 2026-10-26 07:25:10 | PASS |   | 3.72 | 73 | 0.407 | -0.19 | 48.2 | -0.25 |
| 4184042 | P28 | 3 | 1 | 2026-10-26 07:21:18 | 2026-10-26 07:26:22 | PASS |   | 3.48 | 82 | 0.427 | 0.47 | 44.5 | -0.12 |
| 4184043 | P22 | 1 | 1 | 2026-10-26 07:22:45 | 2026-10-26 07:27:42 | PASS |   | 3.82 | 68 | 0.402 | 1.03 | 47.0 | -0.00 |
| 4184044 | P18 | 2 | 1 | 2026-10-26 07:23:35 | 2026-10-26 07:28:36 | PASS |   | 3.97 | 64 | 0.390 | 0.48 | 45.1 | -0.03 |
| 4184045 | P20 | 4 | 1 | 2026-10-26 07:25:15 | 2026-10-26 07:30:16 | PASS |   | 3.95 | 54 | 0.426 | 1.66 | 45.5 | 0.14 |
| 4184046 | P32 | 3 | 1 | 2026-10-26 07:26:27 | 2026-10-26 07:31:26 | PASS |   | 3.58 | 78 | 0.422 | 1.74 | 46.5 | 0.18 |
| 4184047 | P37 | 1 | 1 | 2026-10-26 07:27:47 | 2026-10-26 07:32:45 | PASS |   | 3.71 | 40 | 0.404 | -0.28 | 45.2 | -0.11 |
| 4184048 | P01 | 2 | 1 | 2026-10-26 07:28:42 | 2026-10-26 07:33:45 | PASS |   | 3.64 | 61 | 0.439 | 0.72 | 45.8 | 0.00 |
| 4184049 | P05 | 4 | 1 | 2026-10-26 07:30:21 | 2026-10-26 07:35:23 | PASS |   | 3.56 | 55 | 0.404 | 0.86 | 41.6 | 0.09 |
| 4184050 | P27 | 3 | 1 | 2026-10-26 07:31:32 | 2026-10-26 07:36:32 | PASS |   | 3.73 | 61 | 0.420 | 1.14 | 44.2 | -0.30 |
| 4184051 | P10 | 1 | 1 | 2026-10-26 07:32:51 | 2026-10-26 07:37:53 | PASS |   | 3.83 | 55 | 0.414 | 0.26 | 47.0 | -0.07 |
| 4184052 | P34 | 2 | 1 | 2026-10-26 07:33:50 | 2026-10-26 07:38:47 | PASS |   | 3.64 | 72 | 0.414 | -1.16 | 44.5 | -0.05 |
| 4184053 | P44 | 4 | 1 | 2026-10-26 07:35:29 | 2026-10-26 07:40:30 | PASS |   | 3.72 | 78 | 0.377 | 0.96 | 45.1 | 0.17 |
| 4184054 | P19 | 3 | 1 | 2026-10-26 07:36:38 | 2026-10-26 07:41:39 | PASS |   | 3.64 | 73 | 0.403 | -0.92 | 45.5 | -0.16 |
| 4184055 | P30 | 1 | 1 | 2026-10-26 07:37:59 | 2026-10-26 07:43:00 | PASS |   | 3.81 | 58 | 0.394 | 0.06 | 47.0 | 0.22 |
| 4184056 | P04 | 2 | 1 | 2026-10-26 07:38:53 | 2026-10-26 07:43:53 | PASS |   | 3.64 | 62 | 0.390 | 1.21 | 44.5 | -0.25 |
| 4184057 | P11 | 4 | 1 | 2026-10-26 07:40:35 | 2026-10-26 07:45:35 | PASS |   | 3.72 | 74 | 0.399 | -0.32 | 44.1 | 0.12 |
| 4184058 | P35 | 3 | 1 | 2026-10-26 07:41:44 | 2026-10-26 07:46:45 | PASS |   | 3.73 | 83 | 0.405 | -1.08 | 43.9 | -0.02 |
| 4184059 | P06 | 1 | 1 | 2026-10-26 07:43:05 | 2026-10-26 07:48:05 | PASS |   | 3.88 | 56 | 0.381 | -0.94 | 45.9 | 0.19 |
| 4184060 | P08 | 2 | 1 | 2026-10-26 07:43:59 | 2026-10-26 07:49:00 | PASS |   | 3.78 | 59 | 0.399 | 1.50 | 42.8 | 0.44 |
| 4184061 | P07 | 4 | 1 | 2026-10-26 07:45:40 | 2026-10-26 07:50:42 | PASS |   | 3.71 | 44 | 0.431 | 0.92 | 46.6 | 0.10 |
| 4184062 | P24 | 3 | 1 | 2026-10-26 07:46:51 | 2026-10-26 07:51:51 | PASS |   | 3.49 | 77 | 0.401 | 0.29 | 43.3 | 0.39 |

… (7,865 more rows in the original file)

## L6\_ideas\_register.xlsx

[Open the file](inputs/L6_ideas_register.xlsx) · Excel workbook, 7 KB

**Sheet: Ideas**

| Line 6 ideas register - AV-40 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| No. | Date | Raised by | Idea | Claimed gain | Reason given | Decision |
| I-01 | 2026-09-14 | Lisa Richards | Add a fifth test nest at OP80. | +11 units/h | OP80 is always the station with the queue. Quote in hand: \$186,000, 22 weeks. |   |
| I-02 | 2026-09-14 | Lisa Richards | Cut oven dwell from 26 to 23 min. | +8 units/h at the oven, and pallets come back 3 min sooner | June profile shows the centre bond line above 120 °C by 10.5 min. At 23 min that is 12.5 min at temperature against 12 required. |   |
| I-03 | 2026-09-21 | Jessica Reid | Cut the settle timer in the OP80 verify step from 5.0 s to 1.0 s. | 40 s per test | Watched it on the scope and the shaft is there inside a second. Saved a trace of three units. |   |
| I-04 | 2026-09-21 | Lisa Richards | Do the hipot on one unit per shift instead of every unit. | 65 s per test | Two hipot rejects in the last two weeks, and both units passed on the next attempt. |   |
| I-05 | 2026-09-28 | Jack Hudson | Cap the queue in front of OP80 at three pallets and pull from it one at a time. | About 10 min off lead time, less WIP on the floor | Standard practice on Lines 2 and 4 since the spring. |   |
| I-06 | 2026-10-05 | Layla Castillo | No retests. Any OP80 failure goes straight to repair. | About 10% of tester time | Retests hide problems. |   |
| I-07 | 2026-10-05 | Lisa Richards | Open the OP80 verify limit from ±0.5° to ±0.8°. | Fewer E34 rejects | Drawing limit is ±1.0°, so there is room. |   |
| I-08 | 2026-10-12 | Vincent Phillips | Run the OP60 robot 20% faster. | 47 s down to 39 s, +15 units/h | Integrator says the arm is rated for it. |   |
| I-09 | 2026-10-12 | Jessica Reid | Print the label while the verify step runs. | 8 s per test | R14 waits for the printer at the end. |   |
| I-10 | 2026-10-12 | Vincent Phillips | Change the contact probe head on nest 3. | Fewer E21 rejects | Overdue on cycles. |   |
| I-11 | 2026-10-19 | Layla Castillo | Re-master all four nests every week with a spare master set. | Stops the position failures in audit | Position failures in audit came from nests 1, 3 and 4, so it is not one bad nest. It is calibration drift. Master set \$4,800, 3 h line stop each week. |   |
| I-12 | 2026-10-26 | Vincent Phillips | Buy 12 more pallets. | Not estimated | \$2,150 each, 14 weeks. |   |
| I-13 | 2026-11-02 | Layla Castillo | Drop the two-hourly audit pulls and keep the five at start of shift. | 1.5 inspector hours per day | Start-of-shift pulls have passed every time. |   |

## L6\_maintenance\_record.xlsx

[Open the file](inputs/L6_maintenance_record.xlsx) · Excel workbook, 25 KB

**Sheet: Pallet register**

| Line 6 pallet register (bushing wear limit 0.05 mm) |   |   |   |   |
|---|---|---|---|---|
| PB-06 bushing kit: one per pallet, \$140, 2.5 h bench time. New pallet: \$2,150, 14 weeks. |   |   |   |   |
| Pallet | Status | Last check / hold date | Bushing wear, mm | Note |
| P01 | In service | 2026-10-07 | 0.04 |   |
| P02 | In service | 2026-10-08 | 0.01 |   |
| P03 | HOLD | 2026-05-06 | 0.11 | Locating bushing worn. Needs kit PB-06. |
| P04 | In service | 2026-10-06 | 0.03 |   |
| P05 | In service | 2026-10-06 | 0.01 |   |
| P06 | In service | 2026-10-07 | 0.02 |   |
| P07 | In service | 2026-10-08 | 0.01 |   |
| P08 | In service | 2026-10-08 | 0.04 |   |
| P09 | HOLD | 2026-06-08 | 0.09 | Locating bushing worn. Needs kit PB-06. |
| P10 | In service | 2026-10-08 | 0.02 |   |
| P11 | In service | 2026-10-06 | 0.02 |   |
| P12 | In service | 2026-10-06 | 0.04 |   |
| P13 | In service | 2026-10-06 | 0.04 |   |
| P14 | HOLD | 2026-07-09 | 0.13 | Locating bushing worn. Needs kit PB-06. |
| P15 | In service | 2026-10-06 | 0.03 |   |
| P16 | In service | 2026-10-08 | 0.04 |   |
| P17 | HOLD | 2026-07-06 | 0.08 | Locating bushing worn. Needs kit PB-06. |
| P18 | In service | 2026-10-08 | 0.01 |   |
| P19 | In service | 2026-10-05 | 0.01 |   |
| P20 | In service | 2026-10-07 | 0.02 |   |
| P21 | HOLD | 2026-08-16 | 0.12 | Locating bushing worn. Needs kit PB-06. |
| P22 | In service | 2026-10-07 | 0.02 |   |
| P23 | In service | 2026-10-08 | 0.02 |   |
| P24 | In service | 2026-10-06 | 0.04 |   |
| P25 | In service | 2026-10-05 | 0.01 |   |
| P26 | HOLD | 2026-09-19 | 0.1 | Locating bushing worn. Needs kit PB-06. |
| P27 | In service | 2026-10-05 | 0.02 |   |
| P28 | In service | 2026-10-06 | 0.04 |   |
| P29 | In service | 2026-10-05 | 0.02 |   |
| P30 | In service | 2026-10-08 | 0.02 |   |
| P31 | In service | 2026-10-05 | 0.02 |   |
| P32 | In service | 2026-10-07 | 0.03 |   |
| P33 | HOLD | 2026-09-08 | 0.09 | Locating bushing worn. Needs kit PB-06. |
| P34 | In service | 2026-10-05 | 0.02 |   |
| P35 | In service | 2026-10-08 | 0.04 |   |
| P36 | In service | 2026-10-06 | 0.03 |   |
| P37 | In service | 2026-10-05 | 0.03 |   |
| P38 | HOLD | 2026-08-19 | 0.06 | Base plate cracked at dowel. Scrap. |
| P39 | In service | 2026-10-07 | 0.03 |   |
| P40 | In service | 2026-10-05 | 0.01 |   |
| P41 | In service | 2026-10-05 | 0.03 |   |
| P42 | HOLD | 2026-10-13 | 0.12 | Locating bushing worn. Needs kit PB-06. |
| P43 | In service | 2026-10-07 | 0.01 |   |
| P44 | In service | 2026-10-05 | 0.01 |   |
| P45 | HOLD | 2026-10-15 | 0.11 | Locating bushing worn. Needs kit PB-06. |
| P46 | In service | 2026-10-05 | 0.04 |   |
| P47 | In service | 2026-10-06 | 0.04 |   |
| P48 | In service | 2026-10-07 | 0.02 |   |

**Sheet: Stoppages**

| Line 6 stoppages 2026-10-26 to 2026-11-06 (line controller) |   |   |   |
|---|---|---|---|
| Start | Station | Minutes | Reason |
| 2026-10-26 06:00 | OP10 | 1.3 | Housing kit late to line |
| 2026-10-26 06:00 | OP80-N3 | 6 | Tester PC comms timeout |
| 2026-10-26 06:02 | OP20 | 7.3 | Grease purge |
| 2026-10-26 06:05 | OP90 | 3.6 | Carton stock change |
| 2026-10-26 06:10 | OP30 | 1.1 | Magnet pick miss |
| 2026-10-26 06:12 | OP20 | 2.5 | Grease purge |
| 2026-10-26 06:40 | OP60 | 2.7 | Screw torque-angle reject |
| 2026-10-26 06:43 | OP70 | 2.5 | Cover gasket misfeed |
| 2026-10-26 07:18 | OP70 | 1.8 | Screw feed jam |
| 2026-10-26 08:18 | OP70 | 3.8 | Cover gasket misfeed |
| 2026-10-26 08:47 | OP20 | 2.4 | Pallet not seated |
| 2026-10-26 09:06 | OP30 | 1.3 | Epoxy mix tip change |
| 2026-10-26 09:14 | OP60 | 3.4 | Screw feed jam |
| 2026-10-26 09:31 | OP30 | 3 | Magnet pick miss |
| 2026-10-26 09:44 | OP30 | 1.6 | Magnet pick miss |
| 2026-10-26 09:46 | OP20 | 3.7 | Gear feeder jam |
| 2026-10-26 09:47 | OP60 | 3 | Screw feed jam |
| 2026-10-26 10:29 | OP80-N3 | 9.9 | Connector probe head reseat |
| 2026-10-26 10:56 | OP70 | 2 | Screw feed jam |
| 2026-10-26 10:59 | OP90 | 1.9 | Carton stock change |
| 2026-10-26 11:14 | OP30 | 3.5 | Epoxy mix tip change |
| 2026-10-26 11:56 | OP20 | 4.6 | Grease purge |
| 2026-10-26 11:58 | OP70 | 1.4 | Cover gasket misfeed |
| 2026-10-26 12:05 | OP90 | 0.8 | Carton stock change |
| 2026-10-26 12:06 | OP60 | 3.5 | Screw feed jam |
| 2026-10-26 12:19 | OP70 | 2 | Screw feed jam |
| 2026-10-26 12:31 | OP70 | 2.3 | Cover gasket misfeed |
| 2026-10-26 12:44 | OP70 | 2.5 | Screw feed jam |
| 2026-10-26 12:56 | OP20 | 1.2 | Gear feeder jam |
| 2026-10-26 13:13 | OP70 | 1.5 | Cover gasket misfeed |
| 2026-10-26 15:01 | OP30 | 2.3 | Epoxy mix tip change |
| 2026-10-26 15:05 | OP90 | 1.4 | Packer away |
| 2026-10-26 15:10 | OP10 | 2.4 | Housing kit late to line |
| 2026-10-26 15:32 | OP60 | 1.4 | Screw feed jam |
| 2026-10-26 15:35 | OP80-N1 | 4.2 | HV interlock door switch |
| 2026-10-26 15:36 | OP80-N2 | 4 | Connector probe head reseat |
| 2026-10-26 15:43 | OP90 | 1.7 | Packer away |
| 2026-10-26 16:20 | OP70 | 1.8 | Cover gasket misfeed |
| 2026-10-26 16:29 | OP20 | 2.5 | Pallet not seated |
| 2026-10-26 16:38 | OP60 | 6.1 | Screw feed jam |
| 2026-10-26 16:47 | OP10 | 3.5 | Housing kit late to line |
| 2026-10-26 16:53 | OP60 | 2.4 | Screw feed jam |
| 2026-10-26 16:54 | OP90 | 0.9 | Carton stock change |
| 2026-10-26 16:54 | OP30 | 1.8 | Magnet pick miss |
| 2026-10-26 17:00 | OP30 | 1.8 | Magnet pick miss |
| 2026-10-26 17:01 | OP60 | 3.3 | Screw feed jam |
| 2026-10-26 17:03 | OP80-N3 | 4.1 | Tester PC comms timeout |
| 2026-10-26 17:15 | OP60 | 2.8 | Screw feed jam |
| 2026-10-26 18:22 | OP70 | 4.7 | Cover gasket misfeed |
| 2026-10-26 18:27 | OP20 | 3.5 | Grease purge |
| 2026-10-26 18:45 | OP60 | 2.7 | Screw feed jam |
| 2026-10-26 18:53 | OP30 | 2.4 | Epoxy mix tip change |
| 2026-10-26 18:56 | OP90 | 3.9 | Carton stock change |
| 2026-10-26 19:16 | OP90 | 4.6 | Carton stock change |
| 2026-10-26 19:21 | OP90 | 2 | Carton stock change |
| 2026-10-26 19:28 | OP10 | 0.8 | Housing kit late to line |
| 2026-10-26 19:46 | OP80-N1 | 7.8 | Connector probe head reseat |
| 2026-10-26 20:04 | OP60 | 0.8 | Screw feed jam |

… (500 more rows in the original file)

**Sheet: PM record**

| Line 6 preventive maintenance record, 2026 |   |   |   |   |
|---|---|---|---|---|
| Date | Equipment | Work | Result | By |
| 2026-02-14 | OP80 nest 3 | Contact probe head changed | OK. Counter reset. | VP |
| 2026-03-09 | OP40 oven | Annual burner and thermocouple check | Air within ±2 °C of set | VP |
| 2026-04-20 | OP50 tunnel | FN-1, FN-2 switched off at disconnect per WI rev G | Left in place | VP |
| 2026-05-12 | OP50 tunnel | FN-1, FN-2 monthly run, 10 min | OK, off again | TS |
| 2026-06-09 | OP40 oven | Profile run with datalogger, 17 pallets in oven | File to engineering | TS |
| 2026-06-11 | OP50 tunnel | FN-1, FN-2 monthly run, 10 min | OK, off again | TS |
| 2026-07-14 | OP50 tunnel | FN-1, FN-2 monthly run, 10 min | OK, off again | VP |
| 2026-08-13 | OP50 tunnel | FN-1, FN-2 monthly run, 10 min | OK, off again | TS |
| 2026-08-22 | OP60 robot | Screw bit and feed tube changed | OK | TS |
| 2026-09-12 | OP80 nests 1, 2, 4 | Contact probe heads changed at 30,000 cycles | OK. Counters reset. One head short, nest 3 next time | TS |
| 2026-09-15 | OP50 tunnel | FN-1, FN-2 monthly run, 10 min | OK, off again | VP |
| 2026-10-13 | OP50 tunnel | FN-1, FN-2 monthly run, 10 min | OK, belts and guards good, off again | TS |
| 2026-10-24 | OP80 | Hipot set annual calibration | In tolerance to 5 kV, trip 0.1 to 20 mA | Outside lab |

**Sheet: Counters and spares**

| Counters and spares, read 2026-11-06 |   |   |
|---|---|---|
| Item | Count or stock | Note |
| Probe head cycles, nest 1 | 8120 | Change at 30,000 |
| Probe head cycles, nest 2 | 8064 | Change at 30,000 |
| Probe head cycles, nest 3 | 38415 | Change at 30,000 |
| Probe head cycles, nest 4 | 8093 | Change at 30,000 |
| Probe head, OP80 | 2 on hand | \$310 each, 1 h to change and re-master |
| Bushing kit PB-06 | 6 on hand | 6 more due 2026-12-03 |
| Static mixer tips, OP30 | 240 on hand |   |

## L6\_oven\_and\_tunnel\_profiles.xlsx

[Open the file](inputs/L6_oven_and_tunnel_profiles.xlsx) · Excel workbook, 13 KB

**Sheet: Notes**

- Line 6 oven and cooling tunnel profiles, AV-40
- Datalogger DL-4, type K thermocouples, 30 s interval. Time zero = pallet enters oven. Dwell 26 min both runs, air set 125 °C.
- Ch 1 oven or tunnel air at pallet. Ch 2 magnet bond line, edge pallet. Ch 3 magnet bond line, centre pallet. Ch 4 output-side housing, centre pallet.
- Run 2024-03-12: line commissioning, 28 pallets in oven. After exit, pallet held in the OP50 tunnel 15 min, FN-1 and FN-2 running.
- Run 2026-06-09: after WI rev G, 17 pallets in oven. After exit, pallet held on the conveyor 30 min, fans off.

**Sheet: Run 2024-03-12**

| Run 2024-03-12 |   |   |   |   |   |
|---|---|---|---|---|---|
| Minutes | Zone | Ch 1 air, °C | Ch 2 bond edge, °C | Ch 3 bond centre, °C | Ch 4 housing, °C |
| 0 | oven | 118.4 | 22.9 | 22.8 | 23.1 |
| 0.5 | oven | 118.4 | 36.2 | 34.4 | 34.8 |
| 1 | oven | 124.4 | 47.7 | 44.3 | 45.7 |
| 1.5 | oven | 124.8 | 57.7 | 53.1 | 54.7 |
| 2 | oven | 125.6 | 66.4 | 61.2 | 63.2 |
| 2.5 | oven | 124.5 | 74 | 68.4 | 70.4 |
| 3 | oven | 125 | 80.6 | 74.6 | 76.8 |
| 3.5 | oven | 125.1 | 86.6 | 80.1 | 82.5 |
| 4 | oven | 125.3 | 91.4 | 85.3 | 87.5 |
| 4.5 | oven | 124.9 | 95.7 | 89.7 | 92.1 |
| 5 | oven | 124.7 | 99.5 | 93.6 | 95.7 |
| 5.5 | oven | 124.8 | 102.8 | 96.9 | 99.3 |
| 6 | oven | 125.9 | 105.6 | 100 | 102.3 |
| 6.5 | oven | 124.9 | 108.3 | 102.7 | 104.9 |
| 7 | oven | 125.5 | 110.3 | 105.4 | 107.3 |
| 7.5 | oven | 125.3 | 112.4 | 107.5 | 109.4 |
| 8 | oven | 124.4 | 114 | 109.4 | 111.2 |
| 8.5 | oven | 125.8 | 115.1 | 111.2 | 112.8 |
| 9 | oven | 126 | 116.7 | 112.9 | 114.3 |
| 9.5 | oven | 124.6 | 117.7 | 114.1 | 115.5 |
| 10 | oven | 125.4 | 118.7 | 115.5 | 116.7 |
| 10.5 | oven | 125 | 119.5 | 116.5 | 117.7 |
| 11 | oven | 124.3 | 120.2 | 117.2 | 118.3 |
| 11.5 | oven | 125.7 | 120.8 | 118.2 | 119.4 |
| 12 | oven | 125 | 121.4 | 118.8 | 119.9 |
| 12.5 | oven | 125.2 | 121.9 | 119.5 | 120.6 |
| 13 | oven | 124.3 | 122.2 | 120.2 | 120.9 |
| 13.5 | oven | 125.3 | 122.4 | 120.9 | 121.6 |
| 14 | oven | 125 | 122.9 | 121.1 | 122 |
| 14.5 | oven | 125.4 | 123.1 | 121.4 | 122.2 |
| 15 | oven | 125.3 | 123.2 | 121.9 | 122.6 |
| 15.5 | oven | 125.2 | 123.8 | 122.4 | 122.8 |
| 16 | oven | 124.9 | 123.7 | 122.9 | 123 |
| 16.5 | oven | 125.6 | 123.9 | 122.9 | 123.3 |
| 17 | oven | 125.8 | 124 | 123.1 | 123.6 |
| 17.5 | oven | 124.4 | 124.3 | 123.4 | 123.6 |
| 18 | oven | 125.9 | 124.3 | 123.7 | 123.9 |
| 18.5 | oven | 125.2 | 124.5 | 123.7 | 123.9 |
| 19 | oven | 125.4 | 124.6 | 123.8 | 123.9 |
| 19.5 | oven | 124.6 | 124.3 | 123.7 | 124.2 |
| 20 | oven | 125.3 | 124.6 | 124 | 124.3 |
| 20.5 | oven | 124.9 | 124.5 | 124 | 124.4 |
| 21 | oven | 124.6 | 124.7 | 124.1 | 124.6 |
| 21.5 | oven | 125.3 | 124.7 | 124.5 | 124.3 |
| 22 | oven | 124.4 | 124.8 | 124.5 | 124.7 |
| 22.5 | oven | 124.3 | 124.8 | 124.7 | 124.7 |
| 23 | oven | 124.5 | 124.8 | 124.6 | 124.6 |
| 23.5 | oven | 124.2 | 124.9 | 124.7 | 124.8 |
| 24 | oven | 123.9 | 125 | 124.7 | 124.7 |
| 24.5 | oven | 124.7 | 124.9 | 124.5 | 124.9 |
| 25 | oven | 125.5 | 124.8 | 124.7 | 124.9 |
| 25.5 | oven | 124.2 | 124.8 | 124.9 | 125 |
| 26 | oven | 125.3 | 124.9 | 124.8 | 125 |
| 26.5 | cooling | 23.8 | 111.1 | 111.2 | 110.7 |
| 27 | cooling | 24 | 98.8 | 99.4 | 99.1 |
| 27.5 | cooling | 24.2 | 88.7 | 89.2 | 89 |
| 28 | cooling | 23.6 | 79.6 | 80.5 | 80.3 |
| 28.5 | cooling | 23.6 | 71.6 | 72.5 | 72.5 |

… (25 more rows in the original file)

**Sheet: Run 2026-06-09**

| Run 2026-06-09 |   |   |   |   |   |
|---|---|---|---|---|---|
| Minutes | Zone | Ch 1 air, °C | Ch 2 bond edge, °C | Ch 3 bond centre, °C | Ch 4 housing, °C |
| 0 | oven | 118.4 | 22.9 | 23.1 | 22.9 |
| 0.5 | oven | 118.4 | 38.6 | 36.7 | 38 |
| 1 | oven | 124.5 | 51.8 | 49.2 | 50.1 |
| 1.5 | oven | 125.7 | 63.2 | 59.6 | 61.1 |
| 2 | oven | 124.9 | 72.7 | 68.7 | 70.5 |
| 2.5 | oven | 125.3 | 80.7 | 76.5 | 78.2 |
| 3 | oven | 123.7 | 87.5 | 82.8 | 84.9 |
| 3.5 | oven | 124.4 | 93.1 | 89 | 90.9 |
| 4 | oven | 125 | 98.1 | 93.9 | 95.8 |
| 4.5 | oven | 124.7 | 102.3 | 98 | 100 |
| 5 | oven | 126.1 | 105.8 | 101.8 | 103.7 |
| 5.5 | oven | 124.6 | 108.6 | 105 | 106.9 |
| 6 | oven | 124.6 | 111.2 | 107.8 | 109.3 |
| 6.5 | oven | 125.4 | 113.3 | 110.2 | 111.6 |
| 7 | oven | 125 | 115 | 112.4 | 113.5 |
| 7.5 | oven | 126.4 | 116.7 | 114 | 115.2 |
| 8 | oven | 125.4 | 117.9 | 115.2 | 116.7 |
| 8.5 | oven | 125 | 119.1 | 117 | 117.8 |
| 9 | oven | 123.6 | 120 | 118 | 118.8 |
| 9.5 | oven | 125.5 | 120.8 | 118.8 | 119.8 |
| 10 | oven | 125.6 | 121.4 | 119.8 | 120.6 |
| 10.5 | oven | 124.7 | 121.8 | 120.5 | 121.3 |
| 11 | oven | 124.2 | 122.5 | 120.8 | 121.7 |
| 11.5 | oven | 125.8 | 122.7 | 121.6 | 122.2 |
| 12 | oven | 125.7 | 123 | 122 | 122.5 |
| 12.5 | oven | 124.9 | 123.6 | 122.4 | 122.9 |
| 13 | oven | 124.4 | 123.5 | 122.9 | 123.3 |
| 13.5 | oven | 126.1 | 123.8 | 123.2 | 123.5 |
| 14 | oven | 125.4 | 124.1 | 123.3 | 123.8 |
| 14.5 | oven | 125.5 | 124.3 | 123.7 | 123.9 |
| 15 | oven | 124.7 | 124.2 | 123.7 | 124 |
| 15.5 | oven | 124.7 | 124.4 | 123.9 | 124.3 |
| 16 | oven | 125.1 | 124.5 | 124.2 | 124.4 |
| 16.5 | oven | 124.4 | 124.5 | 124.3 | 124.5 |
| 17 | oven | 125 | 124.8 | 124.2 | 124.6 |
| 17.5 | oven | 125.4 | 124.7 | 124.3 | 124.5 |
| 18 | oven | 125.5 | 124.7 | 124.5 | 124.7 |
| 18.5 | oven | 125.1 | 124.8 | 124.7 | 124.7 |
| 19 | oven | 124.2 | 124.8 | 124.6 | 124.9 |
| 19.5 | oven | 125.3 | 124.9 | 124.7 | 124.7 |
| 20 | oven | 124.7 | 125 | 124.7 | 124.7 |
| 20.5 | oven | 125.3 | 125 | 124.8 | 124.7 |
| 21 | oven | 125.6 | 125 | 124.6 | 124.8 |
| 21.5 | oven | 126 | 124.8 | 124.7 | 124.9 |
| 22 | oven | 124.9 | 125 | 124.7 | 125 |
| 22.5 | oven | 125.3 | 124.9 | 124.8 | 125 |
| 23 | oven | 124.7 | 125 | 124.8 | 125 |
| 23.5 | oven | 124.2 | 124.9 | 124.7 | 124.9 |
| 24 | oven | 124.7 | 124.9 | 124.9 | 124.7 |
| 24.5 | oven | 125 | 125 | 124.8 | 124.9 |
| 25 | oven | 123.8 | 124.9 | 124.8 | 124.8 |
| 25.5 | oven | 125.6 | 125 | 125 | 124.9 |
| 26 | oven | 125.7 | 125.1 | 125 | 124.9 |
| 26.5 | cooling | 25.4 | 118.9 | 119.1 | 118.4 |
| 27 | cooling | 25.5 | 113.4 | 113.7 | 112.9 |
| 27.5 | cooling | 25.5 | 107.9 | 108.3 | 108.3 |
| 28 | cooling | 25.3 | 102.9 | 103.3 | 103.1 |
| 28.5 | cooling | 25.3 | 98 | 98.7 | 98.7 |

… (55 more rows in the original file)

## L6\_pallet\_tracking\_2026-10-26\_to\_11-06.csv

[Open the file](inputs/L6_pallet_tracking_2026-10-26_to_11-06.csv) · CSV table, 2.3 MB

| serial | pallet | op10\_start | op10\_end | op20\_start | op20\_end | op30\_start | op30\_end | oven\_in | oven\_out | tunnel\_out | op60\_start | op60\_end | op70\_start | op70\_end | op80\_start |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4184005 | P22 | 2026-10-23 22:46:52 | 2026-10-23 22:47:45 | 2026-10-23 22:47:53 | 2026-10-23 22:48:42 | 2026-10-23 22:48:50 | 2026-10-23 22:49:35 | 2026-10-23 22:49:51 | 2026-10-23 23:15:51 | 2026-10-23 23:16:52 | 2026-10-23 23:17:03 | 2026-10-23 23:17:50 | 2026-10-23 23:17:58 | 2026-10-23 23:18:38 | 2026-10-26 06:00:05 |
| 4184006 | P18 | 2026-10-23 22:47:45 | 2026-10-23 22:48:36 | 2026-10-23 22:48:50 | 2026-10-23 22:49:38 | 2026-10-23 22:49:46 | 2026-10-23 22:50:33 | 2026-10-23 22:50:47 | 2026-10-23 23:16:47 | 2026-10-23 23:17:48 | 2026-10-23 23:17:58 | 2026-10-23 23:18:43 | 2026-10-23 23:18:51 | 2026-10-23 23:19:34 | 2026-10-26 06:00:05 |
| 4184007 | P05 | 2026-10-23 22:50:11 | 2026-10-23 22:50:54 | 2026-10-23 22:51:02 | 2026-10-23 22:51:49 | 2026-10-23 22:51:57 | 2026-10-23 22:52:41 | 2026-10-23 22:53:34 | 2026-10-23 23:19:34 | 2026-10-23 23:20:35 | 2026-10-23 23:20:43 | 2026-10-23 23:21:30 | 2026-10-23 23:21:38 | 2026-10-23 23:22:21 | 2026-10-26 06:06:06 |
| 4184008 | P20 | 2026-10-23 22:50:54 | 2026-10-23 22:51:33 | 2026-10-23 22:51:57 | 2026-10-23 22:52:45 | 2026-10-23 22:52:53 | 2026-10-23 22:53:39 | 2026-10-23 22:54:30 | 2026-10-23 23:20:30 | 2026-10-23 23:21:31 | 2026-10-23 23:21:39 | 2026-10-23 23:22:24 | 2026-10-23 23:22:32 | 2026-10-23 23:23:15 | 2026-10-26 06:00:05 |
| 4184009 | P37 | 2026-10-23 22:52:03 | 2026-10-23 22:52:50 | 2026-10-23 22:52:58 | 2026-10-23 22:53:46 | 2026-10-23 22:53:54 | 2026-10-23 22:54:38 | 2026-10-23 22:55:26 | 2026-10-23 23:21:26 | 2026-10-23 23:22:26 | 2026-10-23 23:22:34 | 2026-10-23 23:23:20 | 2026-10-23 23:23:28 | 2026-10-23 23:24:12 | 2026-10-26 06:05:08 |
| 4184010 | P01 | 2026-10-23 22:52:50 | 2026-10-23 22:53:38 | 2026-10-23 22:53:54 | 2026-10-23 22:54:41 | 2026-10-23 22:54:49 | 2026-10-23 22:55:35 | 2026-10-23 22:56:21 | 2026-10-23 23:22:21 | 2026-10-23 23:23:22 | 2026-10-23 23:23:30 | 2026-10-23 23:24:15 | 2026-10-23 23:24:23 | 2026-10-23 23:25:06 | 2026-10-26 06:05:12 |
| 4184011 | P32 | 2026-10-23 22:55:11 | 2026-10-23 22:55:58 | 2026-10-23 22:56:06 | 2026-10-23 22:56:53 | 2026-10-23 22:57:01 | 2026-10-23 22:57:48 | 2026-10-23 22:58:13 | 2026-10-23 23:24:13 | 2026-10-23 23:25:13 | 2026-10-23 23:25:21 | 2026-10-23 23:26:08 | 2026-10-23 23:26:16 | 2026-10-23 23:26:59 | 2026-10-26 06:05:12 |
| 4184012 | P27 | 2026-10-23 22:56:01 | 2026-10-23 22:56:48 | 2026-10-23 22:57:01 | 2026-10-23 22:57:50 | 2026-10-23 22:57:58 | 2026-10-23 22:58:45 | 2026-10-23 22:59:09 | 2026-10-23 23:25:09 | 2026-10-23 23:26:09 | 2026-10-23 23:26:17 | 2026-10-23 23:27:02 | 2026-10-23 23:27:10 | 2026-10-23 23:27:51 | 2026-10-26 06:10:17 |
| 4184013 | P10 | 2026-10-23 22:57:08 | 2026-10-23 22:57:55 | 2026-10-23 22:58:03 | 2026-10-23 22:58:52 | 2026-10-23 22:59:00 | 2026-10-23 22:59:47 | 2026-10-23 23:00:04 | 2026-10-23 23:26:04 | 2026-10-23 23:27:05 | 2026-10-23 23:27:13 | 2026-10-23 23:28:00 | 2026-10-23 23:28:08 | 2026-10-23 23:28:52 | 2026-10-26 06:10:17 |
| 4184014 | P34 | 2026-10-23 22:57:55 | 2026-10-23 22:58:38 | 2026-10-23 22:59:00 | 2026-10-23 22:59:47 | 2026-10-23 22:59:55 | 2026-10-23 23:00:41 | 2026-10-23 23:01:00 | 2026-10-23 23:27:00 | 2026-10-23 23:28:01 | 2026-10-23 23:28:09 | 2026-10-23 23:28:56 | 2026-10-23 23:29:04 | 2026-10-23 23:29:44 | 2026-10-26 06:10:17 |
| 4184015 | P44 | 2026-10-26 06:01:16 | 2026-10-26 06:01:58 | 2026-10-26 06:09:21 | 2026-10-26 06:10:08 | 2026-10-26 06:11:23 | 2026-10-26 06:12:09 | 2026-10-26 06:13:00 | 2026-10-26 06:39:00 | 2026-10-26 06:40:01 | 2026-10-26 06:42:52 | 2026-10-26 06:43:40 | 2026-10-26 06:46:17 | 2026-10-26 06:46:58 | 2026-10-26 06:47:04 |
| 4184016 | P19 | 2026-10-26 06:01:58 | 2026-10-26 06:02:41 | 2026-10-26 06:10:16 | 2026-10-26 06:11:04 | 2026-10-26 06:12:17 | 2026-10-26 06:13:02 | 2026-10-26 06:13:56 | 2026-10-26 06:39:56 | 2026-10-26 06:40:56 | 2026-10-26 06:43:48 | 2026-10-26 06:44:34 | 2026-10-26 06:47:06 | 2026-10-26 06:47:49 | 2026-10-26 06:47:54 |
| 4184017 | P30 | 2026-10-26 06:02:41 | 2026-10-26 06:03:27 | 2026-10-26 06:11:12 | 2026-10-26 06:12:00 | 2026-10-26 06:13:10 | 2026-10-26 06:13:55 | 2026-10-26 06:14:51 | 2026-10-26 06:40:51 | 2026-10-26 06:41:52 | 2026-10-26 06:44:42 | 2026-10-26 06:45:28 | 2026-10-26 06:47:57 | 2026-10-26 06:48:38 | 2026-10-26 06:48:44 |
| 4184018 | P04 | 2026-10-26 06:03:27 | 2026-10-26 06:04:12 | 2026-10-26 06:14:38 | 2026-10-26 06:15:25 | 2026-10-26 06:15:33 | 2026-10-26 06:16:20 | 2026-10-26 06:16:43 | 2026-10-26 06:42:43 | 2026-10-26 06:43:43 | 2026-10-26 06:47:06 | 2026-10-26 06:47:53 | 2026-10-26 06:48:46 | 2026-10-26 06:49:29 | 2026-10-26 06:49:35 |
| 4184019 | P11 | 2026-10-26 06:10:08 | 2026-10-26 06:11:05 | 2026-10-26 06:15:33 | 2026-10-26 06:16:23 | 2026-10-26 06:16:31 | 2026-10-26 06:17:16 | 2026-10-26 06:17:39 | 2026-10-26 06:43:39 | 2026-10-26 06:44:39 | 2026-10-26 06:48:01 | 2026-10-26 06:48:50 | 2026-10-26 06:49:37 | 2026-10-26 06:50:19 | 2026-10-26 06:52:13 |
| 4184020 | P35 | 2026-10-26 06:11:05 | 2026-10-26 06:11:53 | 2026-10-26 06:16:31 | 2026-10-26 06:17:18 | 2026-10-26 06:17:26 | 2026-10-26 06:18:12 | 2026-10-26 06:18:34 | 2026-10-26 06:44:34 | 2026-10-26 06:46:59 | 2026-10-26 06:48:58 | 2026-10-26 06:49:45 | 2026-10-26 06:50:27 | 2026-10-26 06:51:08 | 2026-10-26 06:52:57 |
| 4184021 | P06 | 2026-10-26 06:12:00 | 2026-10-26 06:12:42 | 2026-10-26 06:17:26 | 2026-10-26 06:18:13 | 2026-10-26 06:18:21 | 2026-10-26 06:19:08 | 2026-10-26 06:19:30 | 2026-10-26 06:45:30 | 2026-10-26 06:47:53 | 2026-10-26 06:49:53 | 2026-10-26 06:50:38 | 2026-10-26 06:51:16 | 2026-10-26 06:51:57 | 2026-10-26 06:53:50 |
| 4184022 | P08 | 2026-10-26 06:15:25 | 2026-10-26 06:16:10 | 2026-10-26 06:18:21 | 2026-10-26 06:19:09 | 2026-10-26 06:19:17 | 2026-10-26 06:20:03 | 2026-10-26 06:20:26 | 2026-10-26 06:46:26 | 2026-10-26 06:48:51 | 2026-10-26 06:50:46 | 2026-10-26 06:51:31 | 2026-10-26 06:52:05 | 2026-10-26 06:52:49 | 2026-10-26 06:54:42 |
| 4184023 | P07 | 2026-10-26 06:16:23 | 2026-10-26 06:17:03 | 2026-10-26 06:19:17 | 2026-10-26 06:20:06 | 2026-10-26 06:20:14 | 2026-10-26 06:21:00 | 2026-10-26 06:21:21 | 2026-10-26 06:47:21 | 2026-10-26 06:49:45 | 2026-10-26 06:51:39 | 2026-10-26 06:52:26 | 2026-10-26 06:52:57 | 2026-10-26 06:53:39 | 2026-10-26 06:57:16 |
| 4184024 | P24 | 2026-10-26 06:17:18 | 2026-10-26 06:18:08 | 2026-10-26 06:20:14 | 2026-10-26 06:21:04 | 2026-10-26 06:21:12 | 2026-10-26 06:21:57 | 2026-10-26 06:22:17 | 2026-10-26 06:48:17 | 2026-10-26 06:50:39 | 2026-10-26 06:52:34 | 2026-10-26 06:53:22 | 2026-10-26 06:53:47 | 2026-10-26 06:54:28 | 2026-10-26 06:58:04 |
| 4184025 | P25 | 2026-10-26 06:18:13 | 2026-10-26 06:19:01 | 2026-10-26 06:21:12 | 2026-10-26 06:21:59 | 2026-10-26 06:22:07 | 2026-10-26 06:22:52 | 2026-10-26 06:23:13 | 2026-10-26 06:49:13 | 2026-10-26 06:51:31 | 2026-10-26 06:53:30 | 2026-10-26 06:54:18 | 2026-10-26 06:54:36 | 2026-10-26 06:55:19 | 2026-10-26 06:58:58 |
| 4184026 | P31 | 2026-10-26 06:19:09 | 2026-10-26 06:19:53 | 2026-10-26 06:22:07 | 2026-10-26 06:22:54 | 2026-10-26 06:23:02 | 2026-10-26 06:23:47 | 2026-10-26 06:24:09 | 2026-10-26 06:50:09 | 2026-10-26 06:52:27 | 2026-10-26 06:54:26 | 2026-10-26 06:55:14 | 2026-10-26 06:55:27 | 2026-10-26 06:56:11 | 2026-10-26 06:59:46 |
| 4184027 | P29 | 2026-10-26 06:20:06 | 2026-10-26 06:20:53 | 2026-10-26 06:23:02 | 2026-10-26 06:23:49 | 2026-10-26 06:23:57 | 2026-10-26 06:24:44 | 2026-10-26 06:25:04 | 2026-10-26 06:51:04 | 2026-10-26 06:53:22 | 2026-10-26 06:55:22 | 2026-10-26 06:56:10 | 2026-10-26 06:56:19 | 2026-10-26 06:57:01 | 2026-10-26 07:02:25 |
| 4184028 | P13 | 2026-10-26 06:21:04 | 2026-10-26 06:21:43 | 2026-10-26 06:23:57 | 2026-10-26 06:24:45 | 2026-10-26 06:24:53 | 2026-10-26 06:25:39 | 2026-10-26 06:26:00 | 2026-10-26 06:52:00 | 2026-10-26 06:54:19 | 2026-10-26 06:56:18 | 2026-10-26 06:57:04 | 2026-10-26 06:57:12 | 2026-10-26 06:57:54 | 2026-10-26 07:03:09 |
| 4184029 | P02 | 2026-10-26 06:21:59 | 2026-10-26 06:22:38 | 2026-10-26 06:24:53 | 2026-10-26 06:25:40 | 2026-10-26 06:25:48 | 2026-10-26 06:26:33 | 2026-10-26 06:26:56 | 2026-10-26 06:52:56 | 2026-10-26 06:55:15 | 2026-10-26 06:57:12 | 2026-10-26 06:58:00 | 2026-10-26 06:58:08 | 2026-10-26 06:58:50 | 2026-10-26 07:04:03 |
| 4184030 | P39 | 2026-10-26 06:22:54 | 2026-10-26 06:23:40 | 2026-10-26 06:25:48 | 2026-10-26 06:26:35 | 2026-10-26 06:26:43 | 2026-10-26 06:27:29 | 2026-10-26 06:27:51 | 2026-10-26 06:53:51 | 2026-10-26 06:56:10 | 2026-10-26 06:58:08 | 2026-10-26 06:58:57 | 2026-10-26 06:59:05 | 2026-10-26 06:59:47 | 2026-10-26 07:04:51 |
| 4184031 | P36 | 2026-10-26 06:23:49 | 2026-10-26 06:24:33 | 2026-10-26 06:26:43 | 2026-10-26 06:27:32 | 2026-10-26 06:27:40 | 2026-10-26 06:28:23 | 2026-10-26 06:28:47 | 2026-10-26 06:54:47 | 2026-10-26 06:57:04 | 2026-10-26 06:59:05 | 2026-10-26 06:59:53 | 2026-10-26 07:00:01 | 2026-10-26 07:00:43 | 2026-10-26 07:07:30 |
| 4184032 | P15 | 2026-10-26 06:24:45 | 2026-10-26 06:25:28 | 2026-10-26 06:27:40 | 2026-10-26 06:28:29 | 2026-10-26 06:28:37 | 2026-10-26 06:29:23 | 2026-10-26 06:29:43 | 2026-10-26 06:55:43 | 2026-10-26 06:58:01 | 2026-10-26 07:00:01 | 2026-10-26 07:00:49 | 2026-10-26 07:00:57 | 2026-10-26 07:01:39 | 2026-10-26 07:08:16 |
| 4184033 | P41 | 2026-10-26 06:25:40 | 2026-10-26 06:26:23 | 2026-10-26 06:28:37 | 2026-10-26 06:29:26 | 2026-10-26 06:29:34 | 2026-10-26 06:30:17 | 2026-10-26 06:30:39 | 2026-10-26 06:56:39 | 2026-10-26 06:58:58 | 2026-10-26 07:00:57 | 2026-10-26 07:01:44 | 2026-10-26 07:01:52 | 2026-10-26 07:02:33 | 2026-10-26 07:09:10 |
| 4184034 | P43 | 2026-10-26 06:26:35 | 2026-10-26 06:27:20 | 2026-10-26 06:29:34 | 2026-10-26 06:30:22 | 2026-10-26 06:30:30 | 2026-10-26 06:31:16 | 2026-10-26 06:31:34 | 2026-10-26 06:57:34 | 2026-10-26 06:59:53 | 2026-10-26 07:01:52 | 2026-10-26 07:02:39 | 2026-10-26 07:02:47 | 2026-10-26 07:03:28 | 2026-10-26 07:10:00 |
| 4184035 | P46 | 2026-10-26 06:27:32 | 2026-10-26 06:28:13 | 2026-10-26 06:30:30 | 2026-10-26 06:31:19 | 2026-10-26 06:31:27 | 2026-10-26 06:32:13 | 2026-10-26 06:32:30 | 2026-10-26 06:58:30 | 2026-10-26 07:00:49 | 2026-10-26 07:02:47 | 2026-10-26 07:03:33 | 2026-10-26 07:03:41 | 2026-10-26 07:04:23 | 2026-10-26 07:12:36 |
| 4184036 | P48 | 2026-10-26 06:28:29 | 2026-10-26 06:29:17 | 2026-10-26 06:31:27 | 2026-10-26 06:32:15 | 2026-10-26 06:32:23 | 2026-10-26 06:33:10 | 2026-10-26 06:33:26 | 2026-10-26 06:59:26 | 2026-10-26 07:01:44 | 2026-10-26 07:03:41 | 2026-10-26 07:04:29 | 2026-10-26 07:04:37 | 2026-10-26 07:05:18 | 2026-10-26 07:13:27 |
| 4184037 | P40 | 2026-10-26 06:29:26 | 2026-10-26 06:30:08 | 2026-10-26 06:32:23 | 2026-10-26 06:33:12 | 2026-10-26 06:33:20 | 2026-10-26 06:34:08 | 2026-10-26 06:34:21 | 2026-10-26 07:00:21 | 2026-10-26 07:02:39 | 2026-10-26 07:04:37 | 2026-10-26 07:05:25 | 2026-10-26 07:05:33 | 2026-10-26 07:06:14 | 2026-10-26 07:14:16 |
| 4184038 | P12 | 2026-10-26 06:30:22 | 2026-10-26 06:31:13 | 2026-10-26 06:33:20 | 2026-10-26 06:34:10 | 2026-10-26 06:34:18 | 2026-10-26 06:35:03 | 2026-10-26 06:35:17 | 2026-10-26 07:01:17 | 2026-10-26 07:03:34 | 2026-10-26 07:05:33 | 2026-10-26 07:06:18 | 2026-10-26 07:06:26 | 2026-10-26 07:07:08 | 2026-10-26 07:15:06 |
| 4184039 | P16 | 2026-10-26 06:31:19 | 2026-10-26 06:32:03 | 2026-10-26 06:34:18 | 2026-10-26 06:35:06 | 2026-10-26 06:35:14 | 2026-10-26 06:36:01 | 2026-10-26 06:36:13 | 2026-10-26 07:02:13 | 2026-10-26 07:04:30 | 2026-10-26 07:06:26 | 2026-10-26 07:07:17 | 2026-10-26 07:07:25 | 2026-10-26 07:08:07 | 2026-10-26 07:17:41 |
| 4184040 | P47 | 2026-10-26 06:32:15 | 2026-10-26 06:33:02 | 2026-10-26 06:35:14 | 2026-10-26 06:36:03 | 2026-10-26 06:36:11 | 2026-10-26 06:36:54 | 2026-10-26 06:37:09 | 2026-10-26 07:03:09 | 2026-10-26 07:05:25 | 2026-10-26 07:07:25 | 2026-10-26 07:08:11 | 2026-10-26 07:08:19 | 2026-10-26 07:09:02 | 2026-10-26 07:18:30 |
| 4184041 | P23 | 2026-10-26 06:33:12 | 2026-10-26 06:34:03 | 2026-10-26 06:36:11 | 2026-10-26 06:36:58 | 2026-10-26 06:37:06 | 2026-10-26 06:37:52 | 2026-10-26 06:38:04 | 2026-10-26 07:04:04 | 2026-10-26 07:06:19 | 2026-10-26 07:08:19 | 2026-10-26 07:09:06 | 2026-10-26 07:09:14 | 2026-10-26 07:09:55 | 2026-10-26 07:20:12 |
| 4184042 | P28 | 2026-10-26 06:34:10 | 2026-10-26 06:34:54 | 2026-10-26 06:37:06 | 2026-10-26 06:37:55 | 2026-10-26 06:38:03 | 2026-10-26 06:38:49 | 2026-10-26 06:39:00 | 2026-10-26 07:05:00 | 2026-10-26 07:07:18 | 2026-10-26 07:09:14 | 2026-10-26 07:10:02 | 2026-10-26 07:10:10 | 2026-10-26 07:10:53 | 2026-10-26 07:21:18 |
| 4184043 | P22 | 2026-10-26 06:35:06 | 2026-10-26 06:35:55 | 2026-10-26 06:38:03 | 2026-10-26 06:38:52 | 2026-10-26 06:39:00 | 2026-10-26 06:39:45 | 2026-10-26 06:39:56 | 2026-10-26 07:05:56 | 2026-10-26 07:08:12 | 2026-10-26 07:10:10 | 2026-10-26 07:10:58 | 2026-10-26 07:11:06 | 2026-10-26 07:11:48 | 2026-10-26 07:22:45 |
| 4184044 | P18 | 2026-10-26 06:36:03 | 2026-10-26 06:36:45 | 2026-10-26 06:39:00 | 2026-10-26 06:39:47 | 2026-10-26 06:39:55 | 2026-10-26 06:40:42 | 2026-10-26 06:40:51 | 2026-10-26 07:06:51 | 2026-10-26 07:09:06 | 2026-10-26 07:11:06 | 2026-10-26 07:11:52 | 2026-10-26 07:12:00 | 2026-10-26 07:12:43 | 2026-10-26 07:23:35 |
| 4184045 | P20 | 2026-10-26 06:36:58 | 2026-10-26 06:37:38 | 2026-10-26 06:39:55 | 2026-10-26 06:40:44 | 2026-10-26 06:40:52 | 2026-10-26 06:41:38 | 2026-10-26 06:41:47 | 2026-10-26 07:07:47 | 2026-10-26 07:10:03 | 2026-10-26 07:12:00 | 2026-10-26 07:12:47 | 2026-10-26 07:12:55 | 2026-10-26 07:13:36 | 2026-10-26 07:25:15 |
| 4184046 | P32 | 2026-10-26 06:37:55 | 2026-10-26 06:38:41 | 2026-10-26 06:40:52 | 2026-10-26 06:41:40 | 2026-10-26 06:41:48 | 2026-10-26 06:42:34 | 2026-10-26 06:42:43 | 2026-10-26 07:08:43 | 2026-10-26 07:10:58 | 2026-10-26 07:12:55 | 2026-10-26 07:13:40 | 2026-10-26 07:13:48 | 2026-10-26 07:14:30 | 2026-10-26 07:26:27 |
| 4184047 | P37 | 2026-10-26 06:38:52 | 2026-10-26 06:39:35 | 2026-10-26 06:41:48 | 2026-10-26 06:42:36 | 2026-10-26 06:42:44 | 2026-10-26 06:43:32 | 2026-10-26 06:43:39 | 2026-10-26 07:09:39 | 2026-10-26 07:11:53 | 2026-10-26 07:13:48 | 2026-10-26 07:14:36 | 2026-10-26 07:14:44 | 2026-10-26 07:15:26 | 2026-10-26 07:27:47 |
| 4184048 | P01 | 2026-10-26 06:39:47 | 2026-10-26 06:40:35 | 2026-10-26 06:42:44 | 2026-10-26 06:43:32 | 2026-10-26 06:43:40 | 2026-10-26 06:44:27 | 2026-10-26 06:44:34 | 2026-10-26 07:10:34 | 2026-10-26 07:12:47 | 2026-10-26 07:14:44 | 2026-10-26 07:15:32 | 2026-10-26 07:15:40 | 2026-10-26 07:16:23 | 2026-10-26 07:28:42 |
| 4184049 | P05 | 2026-10-26 06:40:44 | 2026-10-26 06:41:26 | 2026-10-26 06:43:40 | 2026-10-26 06:44:28 | 2026-10-26 06:44:36 | 2026-10-26 06:45:22 | 2026-10-26 06:45:30 | 2026-10-26 07:11:30 | 2026-10-26 07:13:41 | 2026-10-26 07:15:40 | 2026-10-26 07:16:30 | 2026-10-26 07:16:38 | 2026-10-26 07:17:21 | 2026-10-26 07:30:21 |
| 4184050 | P27 | 2026-10-26 06:41:40 | 2026-10-26 06:42:24 | 2026-10-26 06:44:36 | 2026-10-26 06:45:24 | 2026-10-26 06:45:32 | 2026-10-26 06:46:18 | 2026-10-26 06:46:26 | 2026-10-26 07:12:26 | 2026-10-26 07:14:37 | 2026-10-26 07:16:38 | 2026-10-26 07:17:25 | 2026-10-26 07:17:33 | 2026-10-26 07:18:14 | 2026-10-26 07:31:32 |
| 4184051 | P10 | 2026-10-26 06:42:36 | 2026-10-26 06:43:26 | 2026-10-26 06:45:32 | 2026-10-26 06:46:18 | 2026-10-26 06:46:26 | 2026-10-26 06:47:12 | 2026-10-26 06:47:21 | 2026-10-26 07:13:21 | 2026-10-26 07:15:33 | 2026-10-26 07:17:33 | 2026-10-26 07:18:17 | 2026-10-26 07:20:11 | 2026-10-26 07:20:52 | 2026-10-26 07:32:51 |
| 4184052 | P34 | 2026-10-26 06:43:32 | 2026-10-26 06:44:25 | 2026-10-26 06:46:26 | 2026-10-26 06:47:16 | 2026-10-26 06:47:24 | 2026-10-26 06:48:10 | 2026-10-26 06:48:17 | 2026-10-26 07:14:17 | 2026-10-26 07:16:30 | 2026-10-26 07:18:25 | 2026-10-26 07:19:11 | 2026-10-26 07:21:00 | 2026-10-26 07:21:42 | 2026-10-26 07:33:50 |
| 4184053 | P44 | 2026-10-26 06:55:28 | 2026-10-26 06:56:17 | 2026-10-26 06:56:25 | 2026-10-26 06:57:14 | 2026-10-26 06:57:22 | 2026-10-26 06:58:06 | 2026-10-26 06:58:30 | 2026-10-26 07:24:30 | 2026-10-26 07:25:31 | 2026-10-26 07:25:39 | 2026-10-26 07:26:26 | 2026-10-26 07:26:34 | 2026-10-26 07:27:16 | 2026-10-26 07:35:29 |
| 4184054 | P19 | 2026-10-26 06:56:17 | 2026-10-26 06:57:01 | 2026-10-26 06:57:22 | 2026-10-26 06:58:10 | 2026-10-26 06:58:18 | 2026-10-26 06:59:04 | 2026-10-26 06:59:26 | 2026-10-26 07:25:26 | 2026-10-26 07:26:26 | 2026-10-26 07:26:34 | 2026-10-26 07:27:21 | 2026-10-26 07:27:29 | 2026-10-26 07:28:12 | 2026-10-26 07:36:38 |
| 4184055 | P30 | 2026-10-26 06:57:09 | 2026-10-26 06:57:54 | 2026-10-26 06:58:18 | 2026-10-26 06:59:05 | 2026-10-26 06:59:13 | 2026-10-26 06:59:59 | 2026-10-26 07:00:21 | 2026-10-26 07:26:21 | 2026-10-26 07:27:22 | 2026-10-26 07:27:30 | 2026-10-26 07:28:17 | 2026-10-26 07:28:25 | 2026-10-26 07:29:09 | 2026-10-26 07:37:59 |
| 4184056 | P04 | 2026-10-26 06:57:54 | 2026-10-26 06:58:38 | 2026-10-26 06:59:13 | 2026-10-26 07:00:02 | 2026-10-26 07:00:10 | 2026-10-26 07:00:56 | 2026-10-26 07:01:17 | 2026-10-26 07:27:17 | 2026-10-26 07:28:18 | 2026-10-26 07:28:26 | 2026-10-26 07:29:13 | 2026-10-26 07:29:21 | 2026-10-26 07:30:04 | 2026-10-26 07:38:53 |
| 4184057 | P11 | 2026-10-26 07:00:26 | 2026-10-26 07:01:17 | 2026-10-26 07:01:25 | 2026-10-26 07:02:13 | 2026-10-26 07:02:21 | 2026-10-26 07:03:07 | 2026-10-26 07:03:09 | 2026-10-26 07:29:09 | 2026-10-26 07:30:09 | 2026-10-26 07:30:17 | 2026-10-26 07:31:04 | 2026-10-26 07:31:12 | 2026-10-26 07:31:53 | 2026-10-26 07:40:35 |
| 4184058 | P35 | 2026-10-26 07:01:19 | 2026-10-26 07:02:06 | 2026-10-26 07:02:21 | 2026-10-26 07:03:10 | 2026-10-26 07:03:18 | 2026-10-26 07:04:03 | 2026-10-26 07:04:04 | 2026-10-26 07:30:04 | 2026-10-26 07:31:05 | 2026-10-26 07:31:13 | 2026-10-26 07:32:00 | 2026-10-26 07:32:08 | 2026-10-26 07:32:52 | 2026-10-26 07:41:44 |
| 4184059 | P06 | 2026-10-26 07:02:11 | 2026-10-26 07:02:53 | 2026-10-26 07:03:18 | 2026-10-26 07:04:06 | 2026-10-26 07:04:14 | 2026-10-26 07:05:00 | 2026-10-26 07:05:56 | 2026-10-26 07:31:56 | 2026-10-26 07:32:56 | 2026-10-26 07:33:04 | 2026-10-26 07:33:50 | 2026-10-26 07:33:58 | 2026-10-26 07:34:39 | 2026-10-26 07:43:05 |
| 4184060 | P08 | 2026-10-26 07:02:53 | 2026-10-26 07:03:45 | 2026-10-26 07:04:14 | 2026-10-26 07:05:01 | 2026-10-26 07:05:09 | 2026-10-26 07:05:56 | 2026-10-26 07:06:51 | 2026-10-26 07:32:51 | 2026-10-26 07:33:52 | 2026-10-26 07:34:00 | 2026-10-26 07:34:49 | 2026-10-26 07:34:57 | 2026-10-26 07:35:39 | 2026-10-26 07:43:59 |
| 4184061 | P07 | 2026-10-26 07:05:35 | 2026-10-26 07:06:17 | 2026-10-26 07:06:25 | 2026-10-26 07:07:13 | 2026-10-26 07:07:21 | 2026-10-26 07:08:06 | 2026-10-26 07:08:43 | 2026-10-26 07:34:43 | 2026-10-26 07:35:43 | 2026-10-26 07:35:51 | 2026-10-26 07:36:37 | 2026-10-26 07:36:45 | 2026-10-26 07:37:27 | 2026-10-26 07:45:40 |
| 4184062 | P24 | 2026-10-26 07:06:20 | 2026-10-26 07:07:08 | 2026-10-26 07:07:21 | 2026-10-26 07:08:08 | 2026-10-26 07:08:16 | 2026-10-26 07:09:03 | 2026-10-26 07:09:39 | 2026-10-26 07:35:39 | 2026-10-26 07:36:39 | 2026-10-26 07:36:47 | 2026-10-26 07:37:35 | 2026-10-26 07:37:43 | 2026-10-26 07:38:25 | 2026-10-26 07:46:51 |
| 4184063 | P25 | 2026-10-26 07:07:16 | 2026-10-26 07:07:57 | 2026-10-26 07:08:16 | 2026-10-26 07:09:05 | 2026-10-26 07:09:13 | 2026-10-26 07:09:58 | 2026-10-26 07:10:34 | 2026-10-26 07:36:34 | 2026-10-26 07:37:35 | 2026-10-26 07:37:43 | 2026-10-26 07:38:30 | 2026-10-26 07:38:38 | 2026-10-26 07:39:18 | 2026-10-26 07:48:10 |

… (7,027 more rows and more columns in the original file)

## OP80\_verify\_trace\_3\_units.csv

[Open the file](inputs/OP80_verify_trace_3_units.csv) · CSV table, 105 KB

| serial | t\_s | point | command\_deg | position\_deg |
|---|---|---|---|---|
| 4187412 | 0.00 | 1 | 0.0 | 0.02 |
| 4187412 | 0.05 | 1 | 0.0 | 0.00 |
| 4187412 | 0.10 | 1 | 0.0 | -0.01 |
| 4187412 | 0.15 | 1 | 0.0 | 0.01 |
| 4187412 | 0.20 | 1 | 0.0 | 0.01 |
| 4187412 | 0.25 | 1 | 0.0 | -0.00 |
| 4187412 | 0.30 | 1 | 0.0 | 0.02 |
| 4187412 | 0.35 | 1 | 0.0 | 0.00 |
| 4187412 | 0.40 | 1 | 0.0 | 0.01 |
| 4187412 | 0.45 | 1 | 0.0 | 0.00 |
| 4187412 | 0.50 | 1 | 0.0 | -0.00 |
| 4187412 | 0.55 | 1 | 0.0 | -0.00 |
| 4187412 | 0.60 | 1 | 0.0 | -0.00 |
| 4187412 | 0.65 | 1 | 0.0 | 0.00 |
| 4187412 | 0.70 | 1 | 0.0 | 0.00 |
| 4187412 | 0.75 | 1 | 0.0 | 0.02 |
| 4187412 | 0.80 | 1 | 0.0 | -0.00 |
| 4187412 | 0.85 | 1 | 0.0 | -0.00 |
| 4187412 | 0.90 | 1 | 0.0 | -0.01 |
| 4187412 | 0.95 | 1 | 0.0 | -0.01 |
| 4187412 | 1.00 | 1 | 0.0 | -0.01 |
| 4187412 | 1.05 | 1 | 0.0 | -0.01 |
| 4187412 | 1.10 | 1 | 0.0 | 0.01 |
| 4187412 | 1.15 | 1 | 0.0 | 0.00 |
| 4187412 | 1.20 | 1 | 0.0 | -0.00 |
| 4187412 | 1.25 | 1 | 0.0 | 0.00 |
| 4187412 | 1.30 | 1 | 0.0 | 0.01 |
| 4187412 | 1.35 | 1 | 0.0 | 0.00 |
| 4187412 | 1.40 | 1 | 0.0 | 0.01 |
| 4187412 | 1.45 | 1 | 0.0 | -0.00 |
| 4187412 | 1.50 | 1 | 0.0 | 0.09 |
| 4187412 | 1.55 | 1 | 0.0 | 0.09 |
| 4187412 | 1.60 | 1 | 0.0 | 0.09 |
| 4187412 | 1.65 | 1 | 0.0 | 0.09 |
| 4187412 | 1.70 | 1 | 0.0 | 0.09 |
| 4187412 | 1.75 | 1 | 0.0 | 0.09 |
| 4187412 | 1.80 | 1 | 0.0 | 0.09 |
| 4187412 | 1.85 | 1 | 0.0 | 0.09 |
| 4187412 | 1.90 | 1 | 0.0 | 0.09 |
| 4187412 | 1.95 | 1 | 0.0 | 0.10 |
| 4187412 | 2.00 | 1 | 0.0 | 0.09 |
| 4187412 | 2.05 | 1 | 0.0 | 0.08 |
| 4187412 | 2.10 | 1 | 0.0 | 0.09 |
| 4187412 | 2.15 | 1 | 0.0 | 0.08 |
| 4187412 | 2.20 | 1 | 0.0 | 0.08 |
| 4187412 | 2.25 | 1 | 0.0 | 0.09 |
| 4187412 | 2.30 | 1 | 0.0 | 0.08 |
| 4187412 | 2.35 | 1 | 0.0 | 0.07 |
| 4187412 | 2.40 | 1 | 0.0 | 0.09 |
| 4187412 | 2.45 | 1 | 0.0 | 0.10 |
| 4187412 | 2.50 | 1 | 0.0 | 0.08 |
| 4187412 | 2.55 | 1 | 0.0 | 0.08 |
| 4187412 | 2.60 | 1 | 0.0 | 0.10 |
| 4187412 | 2.65 | 1 | 0.0 | 0.08 |
| 4187412 | 2.70 | 1 | 0.0 | 0.09 |
| 4187412 | 2.75 | 1 | 0.0 | 0.08 |
| 4187412 | 2.80 | 1 | 0.0 | 0.09 |
| 4187412 | 2.85 | 1 | 0.0 | 0.08 |
| 4187412 | 2.90 | 1 | 0.0 | 0.10 |

… (3,841 more rows in the original file)

## RE\_AV-40\_rate\_for\_January.eml

[Open the file](inputs/RE_AV-40_rate_for_January.eml) · email, 4 KB

```
From: Natalie Crawford <ncrawford@halvorsenbarn.com>
To: Bradley Johnston <bjohnston@halvorsenbarn.com>
Cc: Lisa Richards <lrichards@halvorsenbarn.com>, Layla Castillo <lcastillo@halvorsenbarn.com>, Vincent Phillips <vphillips@halvorsenbarn.com>, Jessica Reid <jreid@halvorsenbarn.com>, Aaron Rodriguez <arodriguez@halvorsenbarn.com>, Emma Ross <eross@halvorsenbarn.com>, Jack Hudson <jhudson@halvorsenbarn.com>
Date: Thu, 12 Nov 2026 16:22:08 -0600
Subject: RE: AV-40 rate for January

Bradley,

Thanks all. Please fold this into the procedure review before you hand it over. Limits for the review:

- No capital. The next capital round is April. We can spend up to $15,000 from the Line 6 expense budget.
- Two shifts, Monday to Friday, same hours as now. Saturdays are for maintenance only.
- Physical work on the line goes in on Saturdays or in the shutdown, December 24 to January 3.
- The AV-40 design does not change. This is about how we build and test it.

I want the review and the draft rev K in time to read before the line review on Tuesday, November 24.

Natalie

-----Original Message-----
From: Aaron Rodriguez
Sent: Thursday, November 12, 2026 2:47 PM
Subject: RE: AV-40 rate for January

Any change to the hipot step or where it sits in the program comes to me before release. I need two weeks to check it against the UL file and clear it. Everything else at OP80 is outside the file.

Aaron

-----Original Message-----
From: Jessica Reid
Sent: Thursday, November 12, 2026 11:05 AM
Subject: RE: AV-40 rate for January

I can have an R15 program ready one week after someone gives me the step table. Settings, limits and step order are all easy to change. Then I want one Saturday to try it on all four nests.

The T50 timer and the retest count are in the line controller. Those are five-minute changes.

Jessica

-----Original Message-----
From: Vincent Phillips
Sent: Wednesday, November 11, 2026 3:31 PM
Subject: RE: AV-40 rate for January

Pallets on hold are in the register. I have six bushing kits and six more coming December 3. We have not had bench time to fit them because Line 4 has been taking my second tech. I can give you two techs on Saturdays from November 28.

Vincent

-----Original Message-----
From: Layla Castillo
Sent: Wednesday, November 11, 2026 10:12 AM
Subject: RE: AV-40 rate for January

Two-week audit numbers are in the workbook. Start of shift was 100 for 100, so outgoing quality looks stable. The position failures are in the two-hourly pulls and I have put weekly re-mastering in the ideas register. The service desk also tells me the "does not close at 0" claims are up again. They think it is installers not setting the linkage.

Layla

-----Original Message-----
From: Lisa Richards
Sent: Tuesday, November 10, 2026 4:40 PM
Subject: RE: AV-40 rate for January

We are making about 690 good units a day. OP80 is the problem. There are pallets sitting in front of it all day. Every other station keeps up. If test was faster we would make the number tomorrow.

Lisa

-----Original Message-----
From: Emma Ross
Sent: Tuesday, November 10, 2026 9:18 AM
Subject: RE: AV-40 rate for January

The spring barn orders are in. From Monday, January 11 through March 12 we need 860 good AV-40 a day from Line 6. A good unit is one that passes OP80 and ships. Repaired units do not count because the bench is booked with field returns. There is no finished stock to lean on beyond about six days of shipments.

Emma
```

## WI-6-0412\_revJ\_Line6\_AV-40.docx

[Open the file](inputs/WI-6-0412_revJ_Line6_AV-40.docx) · Word document, 43 KB

**Line 6: AV-40 inlet actuator. Assembly, magnet cure and end-of-line test**

| **Owner**                              | **Approved**                                                         | **Plant**           | **Supersedes**         |
|----------------------------------------|----------------------------------------------------------------------|---------------------|------------------------|
| Manufacturing Engineering, N. Crawford | Production L. Richards, Quality L. Castillo, Compliance A. Rodriguez | Minneapolis, Line 6 | Revision H, 2026-06-29 |

#### 1. Purpose and scope

This instruction covers every operation on Line 6 from loading the housing on the pallet to packing the tested actuator. It applies to all AV-40 part numbers (AV-40-120 and AV-40-240). Both are built and tested to the 240 V rating.

The AV-40 turns the air inlet baffle in livestock and poultry barns. It is a line-voltage actuator with a brushless motor, a four-stage steel gear train and a magnet on the output shaft that a sensor on the circuit board reads for position. The output shaft is captive in the housing from OP20 onward. The magnet carrier is larger than the bearing bore, so the magnet is bonded after the shaft is in place.

#### 2. References

| **Document**  | **Title**                                                 |
|---------------|-----------------------------------------------------------|
| CP-AV40 rev D | Control plan, AV-40                                       |
| EP-238 TDS    | Corvane EP-238 magnet bonding epoxy, technical data sheet |
| AV40_EOL_R14  | OP80 tester program                                       |
| QP-8-021      | Outgoing audit                                            |
| ML-06         | Line 6 maintenance list                                   |

#### 3. Equipment

| **Station** | **Equipment**                                                                                                         | **Set-up data**                                         |
|-------------|-----------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------|
| OP10        | Manual load bench, scanner                                                                                            | Standard time 46 s                                      |
| OP20        | Gear train placement and grease dispense                                                                              | Standard time 48 s. Grease 2.4 g ± 0.2 g                |
| OP30        | Epoxy dispense and magnet placement                                                                                   | Standard time 46 s. EP-238 0.11 g ± 0.02 g              |
| OP40        | Indexing tunnel oven, 28 pallet positions in single file                                                              | Air 125 °C ± 3 °C. Dwell 26 min. One index every 55.7 s |
| OP50        | Cooling tunnel, 10 pallet positions, fans FN-1 and FN-2, release timer T50 (0 to 20 min per pallet)                   | Fans OFF. T50 = 1 min                                   |
| OP60        | Robot: circuit board, motor and 6 screws                                                                              | Standard time 47 s                                      |
| OP70        | Cover, gasket and 4 screws                                                                                            | Standard time 42 s                                      |
| OP80        | End-of-line tester, 4 nests fed from one queue. Each nest has its own hipot channel (0 to 5 kV AC, trip 0.1 to 20 mA) | Program AV40_EOL_R14. Queue holds 14 pallets            |
| OP90        | Manual unload and pack                                                                                                | Standard time 36 s                                      |
| Conveyor    | Pallet loop with RFID reader at each station                                                                          | OP90 to OP10 return, 150 s                              |

Pallets travel in a closed loop. The pallet carries one actuator from OP10 to OP90 and then returns empty to OP10. The line is set up for 48 pallets.

#### 4. Safety

> 1\. Oven exit parts are above 120 °C. Wear gloves rated for heat when handling any pallet between OP40 and OP60.
>
> 2\. OP80 applies high voltage. The nest hood interlock must be closed. Do not defeat it. Only trained testers may reset an E11 failure.
>
> 3\. Follow the lockout sheet at each station before reaching into the guard.
>
> 4\. Uncured EP-238 can irritate skin. Wear nitrile gloves at OP30.

#### 5. Start and end of shift

##### 5.1 Hours

Line 6 runs two shifts, 06:00 to 14:30 and 15:00 to 23:30, Monday to Friday. Relief operators cover breaks and lunch, so the line does not stop for them.

##### 5.2 Start of shift

> 1\. Confirm oven air reads 125 °C ± 3 °C at all three zones.
>
> 2\. At each OP80 nest, plug in challenge box HV-2. Run the hipot step at 1,480 V AC for 60 s. The box must trip the tester at the 4.5 mA setting. Record the result. Do not run a nest that fails the challenge.
>
> 3\. Run master unit M-017 in each nest. The reading must be within ±0.15° of the certified value.
>
> 4\. Test the units left in the OP80 queue first, then release new units in the order they arrive.
>
> 5\. Quality pulls the first five good units off OP80 for audit (section 9).

##### 5.3 End of shift

> 1\. Stop loading at OP10 30 min before the end of the shift so that the oven runs empty.
>
> 2\. Leave pallets that have passed the oven where they are. The next shift finishes them.
>
> 3\. Do not leave any pallet in the oven between shifts.

#### 6. Pallets

> 1\. Check locating bushings every month. Put a pallet on hold when bushing wear is above 0.05 mm.
>
> 2\. Enter held pallets in the pallet register.
>
> 3\. Let pallets queue in front of OP80. Keep them in order of arrival.

#### 7. Operations

##### 7.1 OP10 Load housing

> 1\. Scan the traveller. The controller links the serial number to the pallet.
>
> 2\. Place the housing on the pallet with the connector toward the operator. Push down until both dowels seat.
>
> 3\. Check the bearing bore for chips. Press the two green buttons to release.

##### 7.2 OP20 Gear train and grease

> 1\. The station places the output shaft and gears in order 1 to 4 and dispenses grease at three points.
>
> 2\. The camera checks for all gears and grease. On a miss, remove the pallet at the OP20 spur and correct by hand.
>
> 3\. Purge the grease nozzle when the station asks.

##### 7.3 OP30 Magnet bond

> 1\. The station dispenses 0.11 g of EP-238 into the carrier and places the magnet to the pallet datum.
>
> 2\. Change the mixer tip every 4 h or when the bead camera rejects two parts in a row.
>
> 3\. Send the pallet to the oven within 20 min of dispensing.

##### 7.4 OP40 Cure

> 1\. The oven takes one pallet at each index. If no pallet is waiting, the position stays empty.
>
> 2\. Dwell is 26 min at 125 °C air. The magnet bond line must be at 120 °C or above for at least 12 min.
>
> 3\. No part may go above 130 °C (magnet grade limit).
>
> 4\. If the oven stops for more than 10 min with parts inside, hold those serial numbers for Quality.

##### 7.5 OP50 Cool

> 1\. Pallets pass through the cooling tunnel with FN-1 and FN-2 switched off.
>
> 2\. T50 releases each pallet to OP60 after 1 min.

##### 7.6 OP60 Circuit board and motor

> 1\. The robot places the board and motor and drives six screws to 1.1 N·m ± 0.1 N·m.
>
> 2\. On a screw torque-angle reject, remove the pallet at the OP60 spur. Use a new screw. Do not drive the same hole more than twice.

##### 7.7 OP70 Cover

> 1\. The station places the gasket and cover and drives four screws to 1.4 N·m ± 0.1 N·m.
>
> 2\. Check that the gasket is not pinched at the cable gland.

##### 7.8 OP80 End-of-line test

The free nest takes the next pallet in the queue. The program runs the steps below in order. Nominal time is 300 s.

| **Step**       | **What happens**                                                                  | **Limit**      | **Fail code** |
|----------------|-----------------------------------------------------------------------------------|----------------|---------------|
| 1 Clamp        | Nest lifts and clamps the pallet. Probe head engages.                             |                |               |
| 2 Scan         | Reads serial number and loads the recipe.                                         |                |               |
| 3 Hipot        | 1,480 V AC, line and neutral tied, to ground. Ramp 3 s, hold 60 s, discharge 2 s. | Trip 4.5 mA    | E11           |
| 4 Contact      | Contact resistance on all signal probes, then power-up.                           | 150 mΩ max     | E21           |
| 5 Home         | Drives to both end stops.                                                         |                |               |
| 6 Run-in       | Four full strokes against a light brake.                                          | 0.35 to 0.50 A |               |
| 7 Calibrate    | Writes zero and span for the position sensor.                                     |                |               |
| 8 Stall torque | Against the torque arm at 45°.                                                    | 41 N·m min     | E42           |
| 9 Verify       | Ten positions, up then down. Waits 5.0 s at each before reading.                  | ±0.5°          | E34           |
| 10 Write       | Stores serial number and calibration. Locks the memory.                           |                |               |
| 11 Label       | Prints the label and waits for it.                                                |                |               |
| 12 Release     | Probe head retracts. Pallet goes to OP90.                                         |                |               |

##### 7.9 OP90 Unload and pack

> 1\. For a good unit, apply the label, fit the cable bag and pack.
>
> 2\. For a rejected unit, apply the red tag with the fail code and place it on the repair cart.
>
> 3\. Press release to send the empty pallet back to OP10.

#### 8. OP80 failures

> 1\. When a unit fails, open the hood and reseat the unit on the pallet and the connector in the probe head.
>
> 2\. Run the full program again in the same nest.
>
> 3\. A unit may have three attempts in total. A unit that passes on any attempt is a good unit.
>
> 4\. After three failures, release the pallet to OP90 as a reject.

| **Code** | **Meaning**                            | **Usual finding at repair bench** |
|----------|----------------------------------------|-----------------------------------|
| E11      | Hipot current above trip, or breakdown | Pinched lead, debris on board     |
| E21      | Contact resistance high or no power-up | None found, or bent connector pin |
| E34      | Verify position outside limit          | None found, or damaged magnet     |
| E42      | Stall torque low                       | Weak motor, gear train friction   |

#### 9. Outgoing audit

> 1\. Quality pulls the first five good units off OP80 at the start of each shift (code SOS).
>
> 2\. Quality also pulls one unit every two hours, at 50 min, 2 h 50 min, 4 h 50 min and 6 h 50 min into the shift (code 2HR).
>
> 3\. Quality pulls units that passed after a failed attempt (code RTP): all E34 and E42, every fifth of the rest.
>
> 4\. Units stand in the audit room until the next working day and are then tested per QP-8-021. Position must be within ±1.0° and stall torque 40 N·m or more.
>
> 5\. Any audit failure goes to repair. Quality enters the result in the audit log.

#### 10. Records

Pallet tracking and OP80 results are kept on the line server for seven years. Challenge box and master unit checks are kept with the shift sheet. The audit log is kept by Quality.

#### Appendix A. Parameter table

| **Parameter**          | **Set value**              | **Set at**       |
|------------------------|----------------------------|------------------|
| Oven air               | 125 °C ± 3 °C              | OP40 panel       |
| Oven dwell             | 26 min (index 55.7 s)      | OP40 panel       |
| Tunnel fans FN-1, FN-2 | OFF                        | Disconnect DS-50 |
| T50 tunnel release     | 1 min                      | Line controller  |
| Hipot voltage          | 1,480 V AC, 60 Hz          | R14 step 3       |
| Hipot hold             | 60 s                       | R14 step 3       |
| Hipot trip             | 4.5 mA                     | R14 step 3       |
| Contact limit          | 150 mΩ                     | R14 step 4       |
| Run-in                 | 4 strokes                  | R14 step 6       |
| Stall torque limit     | 41 N·m                     | R14 step 8       |
| Verify settle          | 5.0 s per position         | R14 step 9       |
| Verify limit           | ±0.5°                      | R14 step 9       |
| Attempts at OP80       | 3                          | Line controller  |
| Pallets in loop        | 48                         | Pallet register  |
| Loading stop           | 30 min before end of shift | OP10             |

#### Appendix B. Revision history

| **Rev** | **Date**   | **Change**                                                                                             | **By**      |
|---------|------------|--------------------------------------------------------------------------------------------------------|-------------|
| E       | 2025-10-06 | Nest 4 added at OP80. Program R13.                                                                     | B. Johnston |
| F       | 2026-01-19 | Stall torque limit raised from 40 to 41 N·m. Program R14.                                              | J. Reid     |
| G       | 2026-04-20 | OP50 fans FN-1 and FN-2 switched off (energy project E-118). Units cool on the conveyor ahead of OP80. | B. Johnston |
| H       | 2026-06-29 | Loading stop added to 5.3 so that the oven runs empty at shift end.                                    | L. Richards |
| J       | 2026-08-24 | Pallet hold rule and bushing wear limit added to section 6.                                            | V. Phillips |
