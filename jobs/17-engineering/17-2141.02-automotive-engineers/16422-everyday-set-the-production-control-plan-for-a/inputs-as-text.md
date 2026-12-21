# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Brandywine\_quality\_terms.eml

[Open the file](inputs/Brandywine_quality_terms.eml) · email, 2 KB

```
From: Ruth Webb <rwebb@brandywinestepvan.com>
To: Gregory Lynch <glynch@wissdriveline.com>
Cc: Chidi Gutierrez <cgutierrez@wissdriveline.com>
Date: Thu, 13 Aug 2026 10:22:41 -0400
Subject: BSV-40718 driveshaft - quality terms for release

Gregory,

PO 118204 is open for 200 shafts a week. Production starts Monday, August 31, first delivery Friday, September 4. These are our terms for BSV-40718 (your DS-6225 Rev C). They sit on top of your own procedures. Where the two differ, use the tighter one.

1. Balance. Spin every shaft after final weights. Record residual unbalance in both planes by serial number. Keep the records 7 years.

2. Circumferential welds. Cut at least one weld section per 50 shafts. Send the section results with each weekly shipment. Keep the sections 1 year.

3. Phase. Our frame leaves no room for error here, so check phase on at least 10 shafts per shift, whatever your capability number says.

4. Suspect product. If you think a bad shaft has left your building, call me within 24 hours with the serial numbers. Do not ship sorted product until I have released it.

5. Changes. No change to material source, weld settings outside the WPS range, or sequence of operations without our written approval.

6. Please send your production control plan with the chart limits before the first delivery. I need it by end of day Friday, August 21, to get it through our release.

We accept the 125-piece trial run as your capability study.

Ruth Webb
Supplier Quality
Brandywine Step Van Corp.
Downingtown, PA
```

## DS-6225\_process\_flow\_and\_PFMEA.xlsx

[Open the file](inputs/DS-6225_process_flow_and_PFMEA.xlsx) · Excel workbook, 11 KB

**Sheet: Flow**

| DS-6225 Rev C  -  Process Flow and Set-up Sheet SU-6225 |   |   |   |   |
|---|---|---|---|---|
| Rate 200 shafts/week: 5 days, one 40-piece shift per day (6:30 - 3:00). One shift = one production lot.   Rev 2, 2026-08-17 |   |   |   |   |
| Op | Operation | Machine / fixture | Set-up and material | Station owner |
| 10 | Receive and verify material | Receiving bench | Tube 40 pcs / lot (cut blanks, 54 in)<br>Weld yokes 400 / lot<br>Stub shafts 400 / lot<br>Slip yokes 400 / lot<br>U-joint kits 800 / lot<br>Wire ER70S-6 .035, 33 lb spools<br>Mill cert with each tube lot, C of C with everything else | Ruben Estrada |
| 20 | Saw tube to length, deburr ID and OD | SAW-2 cold saw, length stop | Stop set to 52.380. Deburr both ends. | Hassan Taylor |
| 30 | Press weld yoke and stub shaft into tube, phase | PR-3 press, phasing fixture PF-6225 | Press force 3,000 - 9,000 lbf (PR-3 readout, every press). Fixture locates on stub blind tooth. | Steven Tidwell |
| 40 | Tack and weld circumferential joints, 2 places | WL-1 welding lathe, WPS-114 | Volts 23.0 ±1.0<br>Wire feed 420 ±25 ipm<br>Amps 190 ±20 (monitor WM-1)<br>Travel 24 ±2 ipm<br>Gas 90/10 Ar/CO2, 40 ±5 cfh<br>4 tacks, 0.50 in overlap<br>Contact tip change every 400 welds (200 shafts)<br>WM-1 records volts and amps on every weld and locks the lathe out of range | Steven Tidwell |
| 50 | Straighten; check runout and phase | ST-1 straightening press, roller stand RS-1 | TIR over .060 as welded: scrap, do not straighten. Phase read with master slip yoke on the stub. | Hassan Taylor |
| 60 | Assemble slip yoke and U-joints, grease | Bench 4, cap press BP-1 | Select-fit snap rings (4 thicknesses). Grease NLGI 2 EP lithium. | Paul White |
| 70 | Balance, weld weights | BM-1 balancer | 3,000 rpm. Proving shaft PS-1 with 1.00 oz-in test weight must read 1.00 ±.05, each plane. | Tyrone Freeman |
| 80 | Mask, paint, cure | PB-1 booth, OV-1 oven | Viscosity 22 - 28 s, Zahn #2. Part metal 60 F min. Cure 160 F min for 20 min min. | Ruben Estrada |
| 90 | Final inspect, label, cap, pack | Pack bench | Protective caps both ends. 10 shafts / rack. | Ruben Estrada |

**Sheet: PFMEA**

| DS-6225 Rev C  -  Process FMEA  PF-6225 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Rev 2, 2026-08-17.  Team: C. Gutierrez, P. White, R. Coleman, S. Tidwell, T. Freeman.   Balloon = drawing balloon number.   Frequency and sample size are set on the control plan. |   |   |   |   |   |   |   |   |   |   |   |
| Op | Balloon | Failure mode | Effect | S | Class | Cause | O | Prevention | Detection | D | RPN |
| 10 | 18 | Wrong tube grade, OD, wall or ID | Low torsional strength; poor press fit | 8 |   | Supplier mix-up | 2 | Approved source | Mill cert review; micrometer OD and wall; bore gage ID | 4 | 64 |
| 10 | 8 | Yoke cap bore out of size (weld yoke, slip yoke) | Cap spins or cracks yoke ear | 8 | SC | Supplier broach wear | 3 | Supplier C of C | Dial bore gage | 3 | 72 |
| 10 | 19 | Pilot diameter out of size (weld yoke, stub) | Loose or split press fit, runout | 6 |   | Supplier turning variation | 3 | Supplier C of C | Micrometer | 3 | 54 |
| 10 | - | Wrong U-joint kit or rings | Will not assemble | 5 |   | Picking error | 2 | Part number on PO | Kit number against PO | 3 | 30 |
| 10 | - | Wrong weld wire or gas | Weak weld, shaft separation | 9 |   | Wrong item delivered | 2 | PO calls out AWS class / mix | Spool label and cylinder tag against WPS-114 | 3 | 54 |
| 20 | 2 | Tube long or short | Assembled length out; slip travel lost | 5 |   | Stop creeps; chips on stop | 4 | Stop clamp; air blast | Length gage | 3 | 60 |
| 20 | - | Burr or chip left in bore | Yoke does not seat | 6 |   | Deburr skipped | 3 | Deburr tool at saw | Visual and fingertip | 5 | 90 |
| 30 | 20 | Gap at yoke or stub shoulder | Weld stress raiser, shaft separation | 8 |   | Press stopped early; burr | 3 | Press to positive stop | Feeler gage, both ends | 3 | 72 |
| 30 | - | Press force low or high | Loose fit or split tube; runout | 7 |   | Tube ID / pilot at limits | 3 | Incoming checks | PR-3 force readout | 3 | 63 |
| 40 | 7 | Throat or penetration low | Shaft separation in service | 10 | CC | Volts, amps, wire feed or travel off; worn tip | 3 | WPS-114; tip change interval; WM-1 lock-out | Cut, etch and measure weld section | 4 | 120 |
| 40 | 7 | Porosity | Fatigue crack, shaft separation | 9 | CC | Gas flow low; oil on tube | 4 | Flowmeter; solvent wipe | Visual, both welds | 4 | 144 |
| 40 | 7 | Burn-through, undercut, lack of fusion, crack | Fatigue crack, shaft separation | 10 | CC | Travel slow; torch off joint | 3 | Torch fixture; WPS-114 | Visual, both welds | 4 | 120 |
| 50 | 3 | Joints out of phase | Torsional vibration, joint wear | 7 | SC | Fixture clamp loose; tube twists in weld | 3 | Fixture PF-6225, stub blind tooth | Protractor on RS-1 | 3 | 63 |
| 50 | 4 | Runout high, station A | Vibration, seal and joint wear | 7 | SC | Weld pull at yoke end | 3 | Tack sequence | Indicator on RS-1 | 3 | 63 |
| 50 | 5 | Runout high, station B | Vibration; cannot be balanced within 3 weights | 7 | SC | Tube bow; weld pull; straightening stopped at last pass | 5 | Tube straightness on PO | Indicator on RS-1 | 3 | 105 |
| 50 | 6 | Runout high, station C | Vibration, slip spline wear | 7 | SC | Weld pull at stub end | 4 | Tack sequence | Indicator on RS-1 | 3 | 84 |
| 50 | 7 | Weld cracked by straightening | Shaft separation in service | 10 | CC | Too much press correction | 2 | .060 scrap rule | Visual, both welds, after straightening | 4 | 80 |
| 60 | 10 | Snap ring not seated | Cap walks out, shaft drops | 9 |   | Cap not pressed home; debris in groove | 3 | BP-1 depth stop | Visual and tap test, all 8 | 4 | 108 |
| 60 | 9 | U-joint end play high | Vibration, clunk | 6 |   | Wrong ring thickness picked | 4 | Ring selection chart | Indicator, both crosses | 3 | 72 |
| 60 | 1 | Assembled length out | Slip bottoms or pulls out | 6 |   | Tube length; seat gap; weld shrink | 3 | Controls at 20 and 30 | Length gage, slip collapsed | 3 | 54 |
| 60 | 14 | Slip yoke tight or binds | Axial thrust on joints and bearings | 6 |   | Spatter or nick on spline | 3 | Spline sleeve at welder | Slide by hand, full travel | 3 | 54 |
| 60 | 16 | Cap not greased | Joint runs dry and seizes, shaft drops | 8 |   | Blocked passage; fitting missed | 3 | Grease gun at bench | Visual purge at all caps | 4 | 96 |
| 70 | 11 | Unbalance high, joint 1 plane | Driveline vibration | 7 | SC | Runout; weight in wrong place | 4 | Runout control at 50 | BM-1 final spin | 3 | 84 |
| 70 | 12 | Unbalance high, joint 2 plane | Driveline vibration | 7 | SC | Runout; slip yoke clearance | 4 | Runout control at 50 | BM-1 final spin | 3 | 84 |
| 70 | - | Balancer reads wrong | Bad shafts accepted | 7 |   | Drift; worn adapter | 3 | Annual service | Proving shaft PS-1 | 3 | 63 |
| 70 | 13 | Weight thrown, or too near circ weld | Vibration; struck object; weld damage | 8 |   | Weight weld cold; placed by eye | 2 | Locating gage at BM-1 | Visual, pry test, locating gage | 4 | 64 |
| 80 | 15 | Paint thin or heavy | Early rust; runs | 5 |   | Gun pressure; thinning; filter loaded | 5 | Booth checks | Dry film gage, 3 spots averaged | 3 | 75 |
| 80 | 15 | Paint on spline, seal or caps | Slip binds; seal damage | 6 |   | Mask missed or slipped | 4 | Reusable masks | Visual after unmasking | 4 | 96 |
| 80 | - | Paint under-cured | Rubs off in rack | 4 |   | Oven low; short time | 3 | Oven controller | Oven chart; thumb-twist test | 4 | 48 |
| 90 | 17 | Label missing, wrong or unreadable | Traceability lost | 6 |   | Printed out of order | 3 | Serial from traveler | Scan label to traveler | 3 | 54 |
| 90 | - | Protective cap missing | Spline damaged in transit | 4 |   | Operator miss | 3 | Cap bin at rack | Visual at rack | 4 | 48 |

## DS-6225\_rev\_C\_drawing.pdf

[Open the file](inputs/DS-6225_rev_C_drawing.pdf) · PDF, 9 KB

```
62.25 ±.06  C/L TO C/L, SLIP FULLY COLLAPSED
1
52.380 ±.030  TUBE CUT LENGTH
2
(2.500)
(7.370)
TIR
.010
X-Y
STATION A
4
SC
TIR
.015
X-Y
STATION B
5
SC
TIR
.010
X-Y
STATION C
6
SC
3.0
3.0
CIRC WELD 2 PL, SEE DETAIL W
7
CC
BALANCE WEIGHTS, NOTE 6
13
CIRC WELD
TUBE 3.500 OD x .083 WALL
18
JOINT 1
JOINT 2
X
Y
BORE 1.1870/1.1880
2 PER YOKE, 2 YOKES
8
SC
SPLINE, BLIND TOOTH.
SLIDES FREE BY HAND
THRU FULL TRAVEL
14
ASSEMBLY  (NOT TO SCALE)
VIEW X
YOKE EARS IN PHASE
JOINT 1 TO JOINT 2  0° ±1.0°
3
SC
DETAIL W  (2 PL)
YOKE / STUB
TUBE
THROAT .083 MIN
PENETRATION INTO YOKE/STUB .030 MIN
NO CRACKS, POROSITY, BURN-THRU OR
LACK OF FUSION.  UNDERCUT .010 MAX
7
CC
PILOT DIA 3.340 ±.002 (YOKE & STUB)
19
SEAT GAP BEFORE WELD .010 MAX
20
NOTES
1.  TUBE: DOM, ASTM A513 TYPE 5, GRADE 1026. ID 3.334 ±.003.
18
2.  U-JOINTS 1410 SERIES, OUTSIDE SNAP RING. END PLAY AT EACH CROSS .006 MAX.
9
3.  SNAP RINGS FULLY SEATED IN GROOVE, 8 PL.
10
4.  RESIDUAL UNBALANCE AT 3,000 RPM, JOINT 1 PLANE:  .55 OZ-IN MAX.
11
SC
5.  RESIDUAL UNBALANCE AT 3,000 RPM, JOINT 2 PLANE:  .55 OZ-IN MAX.
12
SC
6.  BALANCE WEIGHTS: 3 MAX PER PLANE, 1.00 MIN FROM CIRC WELD, WELDED BOTH ENDS.
13
7.  GREASE NLGI 2 EP LITHIUM UNTIL PURGED AT ALL 4 CAPS OF EACH JOINT.
16
8.  PAINT BLACK ENAMEL 1.5 - 3.5 MIL DFT. NO PAINT ON SPLINE, SEAL OR CAPS.
15
9.  LABEL: PART NO., SERIAL NO., DATE. LEGIBLE AFTER PAINT. 6 FROM JOINT 1 WELD.
17
10. NOTES 4 AND 5 MEET ISO 21940-11 GRADE G16 AT 3,000 RPM MAX SERVICE SPEED.
11. TIR MEASURED IN FREE STATE AFTER WELD AND STRAIGHTEN, ABOUT AXIS X-Y.
CHARACTERISTIC SYMBOLS
n
INSPECTION BALLOON
CC
CRITICAL (SAFETY)
SC
SIGNIFICANT (FIT / FUNCTION)
WISSINOMING DRIVELINE CO.
PHILADELPHIA, PA
TOLERANCES UNLESS NOTED: .XX ±.03  .XXX ±.010  ANGLES ±1°
DIMENSIONS IN INCHES.  EST. WEIGHT 36 LB
DRIVESHAFT ASSY, REAR, 1410 SERIES
CUSTOMER: BRANDYWINE STEP VAN  P/N BSV-40718
DWG NO.
DS-6225
REV
C
SHEET
1 OF 1
C
RUNOUT STATION B WAS .020. ADDED SEAT GAP (BALLOON 20)
2026-06-30
C. GUTIERREZ
B
BALANCE NOTES SPLIT BY PLANE; G16 NOTE ADDED
2026-05-12
C. GUTIERREZ
A
RELEASED FOR QUOTE
2026-03-19
C. GUTIERREZ
REV
DESCRIPTION
DATE
BY
```

## DS-6225\_trial\_run\_Aug\_2026.xlsx

[Open the file](inputs/DS-6225_trial_run_Aug_2026.xlsx) · Excel workbook, 17 KB

**Sheet: Measurements**

| DS-6225 Rev C  -  Trial run measurements |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 125 shafts, S/N T001 - T125, run at rate Aug 11 - 14, 2026.   25 subgroups of 5 in build order.   Measured by R. Coleman with CG-3, RS-1, AP-2, DI-14, CG-5, BM-1 and DFT-1. |   |   |   |   |   |   |   |   |   |   |   |   |
| S/N | Subgrp | Date | 2  Tube length (in) | 3  Phase (deg) | 4  TIR A (in) | 5  TIR B (in) | 6  TIR C (in) | 9  End play, worse cross (in) | 1  Assy length (in) | 11  Unbal jt 1 (oz-in) | 12  Unbal jt 2 (oz-in) | 15  DFT (mil) |
| T001 | 1 | 2026-08-11 | 52.385 | -0.05 | 0.004 | 0.008 | 0.0055 | 0.0015 | 62.237 | 0.36 | 0.28 | 2.24 |
| T002 | 1 | 2026-08-11 | 52.377 | 0.2 | 0.0055 | 0.007 | 0.0075 | 0.003 | 62.223 | 0.23 | 0.31 | 2.36 |
| T003 | 1 | 2026-08-11 | 52.383 | 0.3 | 0.004 | 0.007 | 0.005 | 0.003 | 62.24 | 0.37 | 0.31 | 2.33 |
| T004 | 1 | 2026-08-11 | 52.376 | 0.2 | 0.0055 | 0.0095 | 0.006 | 0.001 | 62.231 | 0.27 | 0.38 | 2.14 |
| T005 | 1 | 2026-08-11 | 52.385 | 0.25 | 0.0055 | 0.0065 | 0.0055 | 0.0025 | 62.242 | 0.21 | 0.24 | 2.7 |
| T006 | 2 | 2026-08-11 | 52.384 | -0.3 | 0.004 | 0.0055 | 0.0055 | 0.001 | 62.243 | 0.23 | 0.4 | 2.04 |
| T007 | 2 | 2026-08-11 | 52.381 | 0.2 | 0.0055 | 0.0065 | 0.0065 | 0.0025 | 62.236 | 0.16 | 0.19 | 2.15 |
| T008 | 2 | 2026-08-11 | 52.375 | -0.1 | 0.006 | 0.0125 | 0.004 | 0.003 | 62.225 | 0.23 | 0.35 | 2.06 |
| T009 | 2 | 2026-08-11 | 52.387 | 0.4 | 0.0065 | 0.0075 | 0.0055 | 0.002 | 62.254 | 0.28 | 0.23 | 2.32 |
| T010 | 2 | 2026-08-11 | 52.371 | 0.1 | 0.0035 | 0.008 | 0.006 | 0.002 | 62.221 | 0.21 | 0.27 | 1.91 |
| T011 | 3 | 2026-08-11 | 52.393 | -0.25 | 0.005 | 0.0075 | 0.006 | 0.0025 | 62.234 | 0.35 | 0.29 | 2.07 |
| T012 | 3 | 2026-08-11 | 52.383 | 0 | 0.004 | 0.007 | 0.006 | 0.003 | 62.234 | 0.31 | 0.28 | 2.34 |
| T013 | 3 | 2026-08-11 | 52.385 | 0.05 | 0.0045 | 0.0075 | 0.0055 | 0.002 | 62.247 | 0.28 | 0.29 | 2.43 |
| T014 | 3 | 2026-08-11 | 52.388 | -0.05 | 0.0055 | 0.0115 | 0.006 | 0.003 | 62.26 | 0.26 | 0.31 | 2.35 |
| T015 | 3 | 2026-08-11 | 52.379 | 0.3 | 0.0055 | 0.0075 | 0.0055 | 0.003 | 62.257 | 0.23 | 0.32 | 2.57 |
| T016 | 4 | 2026-08-11 | 52.386 | 0.1 | 0.006 | 0.0095 | 0.006 | 0.0025 | 62.237 | 0.33 | 0.3 | 2.24 |
| T017 | 4 | 2026-08-11 | 52.382 | 0.2 | 0.0045 | 0.011 | 0.005 | 0.0025 | 62.221 | 0.22 | 0.3 | 1.86 |
| T018 | 4 | 2026-08-11 | 52.385 | 0.25 | 0.003 | 0.009 | 0.0045 | 0.0035 | 62.245 | 0.26 | 0.27 | 2.1 |
| T019 | 4 | 2026-08-11 | 52.378 | 0.1 | 0.006 | 0.0095 | 0.005 | 0.001 | 62.249 | 0.21 | 0.2 | 2.01 |
| T020 | 4 | 2026-08-11 | 52.377 | 0.15 | 0.0045 | 0.011 | 0.0055 | 0.0015 | 62.225 | 0.25 | 0.25 | 1.93 |
| T021 | 5 | 2026-08-11 | 52.379 | -0.25 | 0.0045 | 0.01 | 0.0055 | 0.001 | 62.264 | 0.24 | 0.33 | 2.15 |
| T022 | 5 | 2026-08-11 | 52.379 | -0.15 | 0.0035 | 0.0085 | 0.006 | 0.003 | 62.223 | 0.23 | 0.32 | 2.06 |
| T023 | 5 | 2026-08-11 | 52.382 | 0.35 | 0.005 | 0.008 | 0.005 | 0.003 | 62.233 | 0.22 | 0.35 | 2.17 |
| T024 | 5 | 2026-08-11 | 52.385 | 0.35 | 0.006 | 0.0085 | 0.0045 | 0.0015 | 62.246 | 0.27 | 0.31 | 2.17 |
| T025 | 5 | 2026-08-11 | 52.389 | 0.2 | 0.004 | 0.0085 | 0.004 | 0.002 | 62.233 | 0.17 | 0.33 | 1.83 |
| T026 | 6 | 2026-08-11 | 52.375 | -0.05 | 0.003 | 0.008 | 0.0065 | 0.0025 | 62.226 | 0.24 | 0.25 | 2.06 |
| T027 | 6 | 2026-08-11 | 52.383 | 0.15 | 0.0045 | 0.012 | 0.0045 | 0.0015 | 62.25 | 0.25 | 0.29 | 2.23 |
| T028 | 6 | 2026-08-11 | 52.391 | 0.25 | 0.004 | 0.0075 | 0.008 | 0.003 | 62.228 | 0.24 | 0.21 | 2.04 |
| T029 | 6 | 2026-08-11 | 52.383 | 0.2 | 0.0065 | 0.0085 | 0.006 | 0.0025 | 62.237 | 0.28 | 0.32 | 1.98 |
| T030 | 6 | 2026-08-11 | 52.376 | -0.15 | 0.005 | 0.0085 | 0.005 | 0.002 | 62.234 | 0.35 | 0.3 | 2.02 |
| T031 | 7 | 2026-08-11 | 52.378 | 0.1 | 0.005 | 0.0115 | 0.004 | 0.001 | 62.23 | 0.35 | 0.26 | 2.31 |
| T032 | 7 | 2026-08-11 | 52.387 | -0.4 | 0.004 | 0.0055 | 0.0065 | 0.0035 | 62.238 | 0.36 | 0.34 | 2.44 |
| T033 | 7 | 2026-08-11 | 52.376 | -0.15 | 0.004 | 0.008 | 0.0045 | 0.0015 | 62.244 | 0.36 | 0.26 | 2.21 |
| T034 | 7 | 2026-08-11 | 52.383 | 0.15 | 0.002 | 0.0085 | 0.0035 | 0.0015 | 62.263 | 0.37 | 0.24 | 1.85 |
| T035 | 7 | 2026-08-11 | 52.375 | 0 | 0.0045 | 0.008 | 0.0045 | 0.0025 | 62.245 | 0.19 | 0.29 | 2.19 |
| T036 | 8 | 2026-08-12 | 52.376 | 0.4 | 0.006 | 0.009 | 0.0045 | 0.0025 | 62.221 | 0.22 | 0.35 | 2.23 |
| T037 | 8 | 2026-08-12 | 52.372 | 0.2 | 0.0055 | 0.0075 | 0.0055 | 0.0015 | 62.256 | 0.31 | 0.37 | 2.33 |
| T038 | 8 | 2026-08-12 | 52.382 | 0 | 0.0035 | 0.007 | 0.005 | 0.0035 | 62.24 | 0.3 | 0.33 | 1.77 |
| T039 | 8 | 2026-08-12 | 52.388 | 0.15 | 0.0045 | 0.0055 | 0.0055 | 0.002 | 62.246 | 0.18 | 0.28 | 2.04 |
| T040 | 8 | 2026-08-12 | 52.378 | 0.45 | 0.0035 | 0.0075 | 0.005 | 0.0045 | 62.241 | 0.15 | 0.19 | 1.71 |
| T041 | 9 | 2026-08-12 | 52.38 | -0.15 | 0.0045 | 0.0085 | 0.006 | 0.002 | 62.243 | 0.23 | 0.34 | 1.79 |
| T042 | 9 | 2026-08-12 | 52.387 | 0.25 | 0.0055 | 0.01 | 0.005 | 0.0015 | 62.24 | 0.2 | 0.36 | 2.25 |
| T043 | 9 | 2026-08-12 | 52.38 | 0 | 0.005 | 0.01 | 0.0055 | 0.002 | 62.231 | 0.25 | 0.32 | 1.93 |
| T044 | 9 | 2026-08-12 | 52.384 | 0.15 | 0.005 | 0.008 | 0.0075 | 0.004 | 62.244 | 0.3 | 0.4 | 2.5 |
| T045 | 9 | 2026-08-12 | 52.379 | 0 | 0.0055 | 0.0115 | 0.004 | 0.003 | 62.245 | 0.19 | 0.24 | 2.29 |
| T046 | 10 | 2026-08-12 | 52.382 | -0.15 | 0.0065 | 0.008 | 0.0035 | 0.0015 | 62.243 | 0.14 | 0.25 | 2.18 |
| T047 | 10 | 2026-08-12 | 52.372 | 0.05 | 0.0055 | 0.0075 | 0.005 | 0.003 | 62.238 | 0.19 | 0.3 | 2.32 |
| T048 | 10 | 2026-08-12 | 52.383 | -0.3 | 0.0045 | 0.009 | 0.005 | 0.001 | 62.235 | 0.22 | 0.21 | 2.29 |
| T049 | 10 | 2026-08-12 | 52.381 | 0 | 0.0065 | 0.009 | 0.0075 | 0.0025 | 62.242 | 0.27 | 0.28 | 2.29 |
| T050 | 10 | 2026-08-12 | 52.382 | 0.25 | 0.0055 | 0.008 | 0.004 | 0.0025 | 62.228 | 0.25 | 0.32 | 2.4 |
| T051 | 11 | 2026-08-12 | 52.377 | 0.35 | 0.0045 | 0.0095 | 0.0055 | 0.0025 | 62.224 | 0.21 | 0.33 | 2.43 |
| T052 | 11 | 2026-08-12 | 52.383 | -0.15 | 0.004 | 0.0085 | 0.0045 | 0.0025 | 62.231 | 0.22 | 0.23 | 2.35 |
| T053 | 11 | 2026-08-12 | 52.379 | 0.25 | 0.006 | 0.0105 | 0.005 | 0.003 | 62.236 | 0.22 | 0.25 | 2.17 |
| T054 | 11 | 2026-08-12 | 52.371 | -0.1 | 0.004 | 0.0115 | 0.007 | 0.003 | 62.228 | 0.3 | 0.24 | 2.17 |
| T055 | 11 | 2026-08-12 | 52.384 | 0.35 | 0.004 | 0.009 | 0.004 | 0.001 | 62.237 | 0.25 | 0.31 | 1.96 |
| T056 | 12 | 2026-08-12 | 52.384 | 0.3 | 0.0065 | 0.0095 | 0.005 | 0.0025 | 62.222 | 0.17 | 0.39 | 2.08 |
| T057 | 12 | 2026-08-12 | 52.376 | -0.05 | 0.004 | 0.009 | 0.007 | 0.003 | 62.216 | 0.38 | 0.3 | 2.33 |

… (68 more rows in the original file)

**Sheet: Run log**

| Trial run log |   |   |   |   |
|---|---|---|---|---|
| Notes by subgroup, as written on the floor. Subgroups with nothing noted are left out. |   |   |   |   |
| Subgrp | Date / time | Op | Note | By |
| 1 | 08/11 06:50 | 40 | WL-1 set per WPS-114, new spool, new tip. Weld section 1 OK before start. | ST |
| 3 | 08/11 09:15 | 60 | Bench 4 waited on snap rings, 20 min. No effect on parts. | PW |
| 6 | 08/11 13:10 | 40 | Porosity on T028 stub end, gas hose kinked. Ground out, rewelded, OK. Hose re-routed. | ST |
| 8 | 08/12 06:45 | 40 | Weld section 2 OK. | ST |
| 11 | 08/12 11:05 | 70 | BM-1 proving shaft read 1.02 / 0.99. Good. | TF |
| 14 | 08/12 14:20 | 20 | Length stop clamp found loose, tubes running long (in tolerance). Stop reset and torqued. T066 - T070 faced back to length before press. | HT |
| 15 | 08/13 06:45 | 40 | Weld section 3 OK. | ST |
| 17 | 08/13 09:40 | 60 | T083 snap ring not down in groove on cross 2, caught at tap test. Reseated. | PW |
| 19 | 08/13 12:30 | 80 | Booth filter loaded up, paint going on light (in tolerance). Filter changed before next rack. | RE |
| 22 | 08/14 06:50 | 40 | Contact tip changed. Weld section 4 OK. | ST |
| 23 | 08/14 09:10 | 50 | Station B taking 3 - 4 hits to bring in. Stopping as soon as it is under .015. | HT |
| 25 | 08/14 13:30 | 40 | Weld section 5 OK. Run complete. | ST |

**Sheet: Weld sections**

| Weld sections, op 40 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Coupon = 6 in tube drop with reject yoke or stub, welded at production settings. Measured on MS-1. |   |   |   |   |   |   |   |
| Section | Date / time | End | Throat, cut 1 (in) | Penetration, cut 1 (in) | Throat, cut 2 (in) | Penetration, cut 2 (in) | Result |
| 1 | 08/11 06:50 | Yoke | 0.101 | 0.044 | 0.097 | 0.041 | OK |
| 2 | 08/12 06:45 | Stub | 0.098 | 0.039 | 0.102 | 0.042 | OK |
| 3 | 08/13 06:45 | Yoke | 0.104 | 0.046 | 0.099 | 0.043 | OK |
| 4 | 08/14 06:50 | Stub | 0.107 | 0.048 | 0.103 | 0.047 | OK |
| 5 | 08/14 13:30 | Yoke | 0.1 | 0.041 | 0.096 | 0.038 | OK |

**Sheet: Attribute tally**

| Attribute checks, 125 shafts |   |   |   |   |   |
|---|---|---|---|---|---|
| Every shaft checked during the trial. |   |   |   |   |   |
| Op | Balloon | Check | Checked | Rejected | Disposition |
| 20 | - | Burr / chips in bore | 125 | 0 |   |
| 30 | 20 | Seat gap, both ends | 125 | 0 |   |
| 40 | 7 | Weld visual, both welds | 125 | 1 | T028 porosity, rewelded |
| 50 | 7 | Weld visual after straightening | 125 | 0 |   |
| 60 | 10 | Snap rings seated | 125 | 1 | T083, reseated |
| 60 | 14 | Slip yoke slides free | 125 | 0 |   |
| 60 | 16 | Grease purge, all caps | 125 | 0 |   |
| 70 | 13 | Balance weights: number, place, weld | 125 | 0 |   |
| 80 | 15 | Masked areas free of paint | 125 | 2 | T041, T102 overspray on seal, wiped |
| 90 | 17 | Label reads, matches traveler | 125 | 0 |   |

## F-09\_control\_plan\_form\_blank.xlsx

[Open the file](inputs/F-09_control_plan_form_blank.xlsx) · Excel workbook, 9 KB

**Sheet: Control Plan**

| WISSINOMING DRIVELINE CO.   CONTROL PLAN |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Control plan no.: |   |   | Stage:  \[ \] Prototype   \[ \] Pre-launch   \[ \] Production |   |   | Core team: |   |   |   | Date (orig.): |   | Date (rev.): |   |   |
| Part no. / drawing rev: |   |   | Part name: |   |   | Customer / customer part no.: |   |   |   | Prepared by: |   | Approved by / date: |   |   |
| Op | Operation | Machine, fixture, tools | Characteristic |   |   |   | Method |   |   |   |   |   | Reaction plan | Owner |
|   |   |   | Balloon | Product | Process | Class | Specification / tolerance | Shop limit | Gage / technique | Sample size | Frequency | Control method |   |   |
| OPEN ITEMS |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Characteristic |   | Action |   |   |   |   |   |   | Owner |   | Due |   |   |

**Sheet: Chart Limits**

| WISSINOMING DRIVELINE CO.   CHART LIMITS |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Control plan no.: |   |   |   | Part no. / drawing rev: |   |   |   |   | Data source: |   |   |   |   | Prepared by / date: |   |
| Op | Balloon | Characteristic | Class | Specification | Gage | Subgroups used | Subgroups left out, reason | X-double-bar | R-bar | UCL X-bar | LCL X-bar | UCL R | LCL R | Sigma (R-bar / d2) | Cpk |

… (more columns in the original file)

## QP-09\_control\_plans\_rev\_6.docx

[Open the file](inputs/QP-09_control_plans_rev_6.docx) · Word document, 39 KB

**QP-09 Control Plans and Process Control**

**1. What goes on the plan**

1.1 One plan per part number, on form F-09-1, numbered CP- plus the digits of the part number. Chart limits go on F-09-2 in the same workbook.

1.2 List every ballooned characteristic on the print. List every PFMEA cause or failure with severity 7 or more, including process settings. Lower-severity items without a balloon are listed if the station owner needs them.

1.3 Lines run in operation order. One characteristic per line. A characteristic checked at two operations has two lines.

1.4 Classes: CC is critical to safety, SC is significant to fit or function. Anything else is standard and the class is left blank.

**2. Trial run data**

2.1 Use at least 20 subgroups of 5. Estimate short-term sigma as R-bar / d2. For n = 5: A2 = 0.577, D3 = 0, D4 = 2.114, d2 = 2.326.

2.2 If a subgroup falls outside the first limits and the run log shows the cause and the fix, leave it out and recalculate once. If the log shows no cause, it stays in.

2.3 Cpk uses R-bar / d2. Ppk uses the sample standard deviation of all readings kept. For one-sided tolerances use only the side with the limit. The index for the table below is the lower of Cpk and Ppk, to two decimals.

2.4 Round control limits to one more decimal than the gage reads to. A calculated lower limit below zero on a characteristic that cannot go negative is shown as 0.

**3. Sampling of measured characteristics**

| **Index**    | **SC**                                                                    | **Standard**                                               |
|--------------|---------------------------------------------------------------------------|------------------------------------------------------------|
| 1.67 and up  | 5 in a row, once per shift. X-bar and R chart.                            | First and last piece of the shift. Log sheet, no chart.    |
| 1.33 to 1.66 | 5 in a row, every 20 pieces. X-bar and R chart.                           | 5 in a row, once per shift. X-bar and R chart.             |
| 1.00 to 1.32 | 100% against the shop limit. Chart 5 in a row every 20 pieces. Open item. | 5 in a row, every 20 pieces. X-bar and R chart. Open item. |
| Below 1.00   | Not released.                                                             | 100%. Open item.                                           |

3.1 These are minimums. Customer terms apply on top.

3.2 Shop limit. Where an SC is accepted by measuring 100%, for any reason, the operator works to a shop limit: the print limit pulled in by 3 x the gage R&R sigma, then rounded inward to what the gage reads. Parts between the shop limit and the print limit are set aside for the quality technician, not scrapped.

3.3 An open item names the action, the station owner and a due date no later than 30 days after start of production. When 25 new subgroups show an index of 1.33 or better, the plan is revised.

**4. Attribute checks**

| **Severity**          | **Frequency**                              |
|-----------------------|--------------------------------------------|
| 8 to 10, and every CC | 100%                                       |
| 5 to 7                | First piece of the shift and 1 in every 20 |
| 4 and under           | First and last piece of the shift          |

4.1 Destructive weld sections, each weld joint design: one coupon before the first production weld of the shift, one after any change of wire, gas, contact tip or fixture, and one at the end of the shift. Production is held at op 50 until the end-of-shift section passes.

**5. Process settings**

5.1 Settings whose failure carries severity 7 or more: verify at start of shift, after any change, and at mid-shift. A setting watched by a monitor that records every cycle and stops the machine counts as 100%; verify the monitor is on and its limits are right at start of shift.

5.2 Other settings: start of shift and after any change.

**6. Incoming material**

6.1 Accept on zero, reject the lot on one. Certs are reviewed for every lot.

| **Lot size**   | **SC, sample** | **All other, sample** |
|----------------|----------------|-----------------------|
| 2 to 25        | All            | 13, or all if fewer   |
| 26 to 150      | 20             | 13                    |
| 151 to 280     | 20             | 20                    |
| 281 to 500     | 47             | 29                    |
| 501 to 1,200   | 47             | 34                    |
| 1,201 to 3,200 | 53             | 42                    |

**7. Gages**

7.1 R&R up to 10% of tolerance is good. Over 10% and up to 30% may be used. Over 30% may not be used to accept product. Name the gage by its number on the plan. Gages past due or marked reference only are not used to accept product.

**8. Reaction plans**

8.1 Every line says what the operator does: stop or not, what is held and back to where (the last good check), who is told, and what must be good before restart. "Notify supervisor" alone is not enough.

8.2 Product is released from hold by the quality technician, Ravi Coleman. CC holds are released by the engineer, Chidi Gutierrez. A point outside control limits with parts in tolerance: find and fix the cause, and measure the parts back to the last good check.

8.3 The station owner on the flow sheet owns the line.

**9. Approval**

9.1 The engineer prepares the plan. The operations manager approves it. The customer gets a copy before first shipment where its terms ask for one.

## gage\_list\_2026-08-17.xlsx

[Open the file](inputs/gage_list_2026-08-17.xlsx) · Excel workbook, 7 KB

**Sheet: Gage list**

| Wissinoming Driveline Co.  -  Gage list and R&amp;R summary |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Printed 2026-08-17.   R&amp;R sigma in the units of the gage. R&amp;R study done on the feature shown; % is of that print tolerance (zero to max for one-sided). |   |   |   |   |   |   |   |   |
| Gage | Description | Range | Reads to | R&amp;R sigma | R&amp;R study feature | R&amp;R % of tolerance | Cal due | Status |
| AP-2 | Digital protractor with yoke saddle | 0-360 deg | 0.05 | 0.04 | Phase ±1.0 deg | 0.12 | 2026-11-20 | In service |
| AP-1 | Bubble protractor | 0-360 deg | 0.5 | 0.22 | Phase ±1.0 deg | 0.66 | 2027-01-15 | In service |
| BG-2 | Dial bore gage, 1.1-1.6 | 1.1-1.6 in | .0001 | 0 | Cap bore 1.1870/1.1880 | 0.15 | 2026-12-04 | In service |
| BG-5 | Dial bore gage, 2-6 | 2-6 in | .0005 | 0.0001 | Tube ID ±.003 | 0.15 | 2026-12-04 | In service |
| BM-1 | Driveshaft balancer | to 5,000 rpm | 0.01 | 0.015 | Unbalance .55 oz-in | 0.1636 | 2027-02-09 | In service |
| CG-3 | Tube length gage, bench with digital indicator | 24-84 in | .001 | 0.0015 | Tube length ±.030 | 0.15 | 2026-10-30 | In service |
| CG-5 | Center-to-center gage, pin locating, digital | 30-90 in | .001 | 0.003 | Assembled length ±.06 | 0.15 | 2026-10-30 | In service |
| DFT-1 | Dry film gage, magnetic | 0-40 mil | 0.01 | 0.04 | DFT 1.5-3.5 mil | 0.12 | 2027-03-02 | In service |
| DI-06 | Dial indicator on V-blocks (RS-2) | 0-.250 in | .001 | 0.0008 | TIR .015 | 0.32 | 2026-09-18 | In service |
| DI-11 | Digital indicator on roller stand RS-1 | 0-.500 in | .0005 | 0.0003 | TIR .010 | 0.18 | 2026-11-06 | In service |
| DI-14 | Digital indicator, magnetic base | 0-.500 in | .0005 | 0.0001 | End play .006 | 0.12 | 2026-11-06 | In service |
| DI-15 | Dial test indicator | 0-.030 in | .0005 |   |   |   | 2026-07-10 | Out for cal |
| FG-2 | Feeler gage set | .0015-.035 in | - |   | Attribute |   | 2027-01-22 | In service |
| FM-1 | Shielding gas flowmeter, WL-1 | 10-70 cfh | 1 |   |   |   | 2027-01-08 | In service |
| MC-3 | Micrometer, 0-1 ball anvil | 0-1 in | .0001 | 0.0001 | Tube wall .083 |   | 2026-12-04 | In service |
| MC-7 | Micrometer, 3-4 | 3-4 in | .0001 | 0.0001 | Pilot dia ±.002 | 0.15 | 2026-12-04 | In service |
| MS-1 | Measuring microscope, weld sections | 0-1 in | .001 |   |   |   | 2027-04-14 | In service |
| PS-1 | Balancer proving shaft, 1.00 oz-in test weight | - | - |   | Reference |   | 2027-02-09 | In service |
| SC-12 | Steel scale, 12 in | 0-12 in | 1/64 |   |   |   |   | Reference only |
| TC-2 | Surface thermometer, infrared | 0-500 F | 1 F |   |   |   | 2026-10-12 | In service |
| TM-4 | Tape measure, 25 ft | 0-25 ft | 1/32 | 0.02 | Tube length ±.030 | 2 |   | Reference only |
| TW-3 | Torque wrench, 20-150 | 20-150 lb-ft | 1 |   |   |   | 2026-09-25 | In service |
| VC-5 | Vernier caliper, 60 in | 0-60 in | .001 | 0.0034 | Tube length ±.030 | 0.34 | 2026-12-18 | In service |
| WM-1 | Weld monitor, volts and amps | - | 0.1 V / 1 A |   |   |   | 2027-01-08 | In service |
| ZC-2 | Zahn cup #2 with timer | 15-60 s | 1 s |   |   |   |   | Reference only |
