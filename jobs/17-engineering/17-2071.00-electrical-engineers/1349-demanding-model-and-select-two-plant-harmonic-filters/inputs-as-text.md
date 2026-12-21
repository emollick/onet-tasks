# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_one-line\_E-101\_rev7.pdf

[Open the file](inputs/01_one-line_E-101_rev7.pdf) · PDF, 4 KB

```
WMT&L 69 kV LINE FROM LEVEE SUBSTATION
REVENUE METERING 69KV-1187  (POINT OF DELIVERY)
CT 300:5  PT 40250:115
52-69
69 kV BUS, 1200 A
89/F-T1
T1   69 - 12.47Y/7.2 kV
DELTA - WYE GROUNDED
15/20/25 MVA  ONAN/ONAF/ONAF
Z = 8.04 % ON 15 MVA BASE
NLTC ON 69 kV TAP (NOMINAL)
S/N K-40117, 2004
52-1A
1200 A, PQ RECORDER + CT 1200:5
89/F-T2
T2   69 - 12.47Y/7.2 kV
DELTA - WYE GROUNDED
15/20/25 MVA  ONAN/ONAF/ONAF
Z = 7.91 % ON 15 MVA BASE
NLTC ON 69 kV TAP (NOMINAL)
S/N K-40118, 2004
52-2B
1200 A, PQ RECORDER + CT 1200:5
12.47 kV BUS A, 1200 A, 500 MVA CLASS
12.47 kV BUS B, 1200 A, 500 MVA CLASS
52-T  TIE
NORMALLY OPEN
CLOSED ONLY WITH T1 OR T2 OUT
52-A1
MILL 1 DRIVES
DR-101 TO 104
6-PULSE DC
52-A2
MILL 1 REELS
DR-105, 106
6-PULSE DC
52-A3
MOTORS
MT-11 TO 19
480 V / 4.16 kV
52-B1
TUBE MILLS 5-8
DR-201 TO 205
6-PULSE DC
52-B2
HF WELDERS
WR-211, 212
6-PULSE
52-B3
MOTORS
MT-21 TO 27
52-CA
BANK A
3600 kvar, 12.47 kV
12 x 300 kvar, 7.2 kV
GROUNDED WYE
52-CB
SPARE CUBICLE AND PAD
FOR FUTURE BANK B
(NOTHING CONNECTED)
NOTES
1. DFR-2 RECORDS BUS A VOLTAGE AND 52-CA FEEDER CURRENT.
2. T1 AND T2 ARE NOT OPERATED IN PARALLEL. KEY INTERLOCK 52-1A / 52-2B / 52-T.
3. LOAD DETAIL: SCHEDULE LS-12.  PAD LAYOUT: C-210.
4. ALL 12.47 kV FEEDERS SHORTER THAN 600 m.
5. 52-CA AND 52-CB: 1200 A VACUUM, CAPACITOR SWITCHING RATED.
HARLEM BEND STRIP & TUBE LLC, KANSAS CITY, MO
MAIN SUBSTATION ONE-LINE DIAGRAM
69 kV / 12.47 kV
DWG E-101   REV 7
SHEET 1 OF 1
DRAWN D. GUTIERREZ  11 MAR 2026
CHECKED W. YAZZIE  13 MAR 2026
```

## 02\_utility\_service\_data\_TP-26-0931.pdf

[Open the file](inputs/02_utility_service_data_TP-26-0931.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
WESTERN MISSOURI TRANSMISSION & LIGHT CO.
Transmission Planning and Large Customer Service, Kansas City, Missouri
18 September 2026
Our reference: TP-26-0931
Harlem Bend Strip & Tube LLC
Attention: Julie Hanson, Plant Electrical Superintendent
Service data for power factor and harmonic study, account 69-0418-22
You asked for system data at your 69 kV point of delivery. The figures below are for study use.
1. Short-circuit levels at the point of delivery (three-phase, 69 kV)
Condition
Fault MVA
X/R
Equipment duty: all sources in, Randolph loop switch closed, Grand River
peaking units on line
1,240
10
Minimum: Levee to Birmingham Road line out of service, no peaking units
410
10
The equipment duty figure is the maximum available for rating switchgear. The minimum can occur for up
to several weeks a year during line maintenance, including winter. We do not publish a system-normal
figure because it moves with dispatch.
2. Delivery voltage
Scheduled 72.0 kV, normal range 71.2 to 72.5 kV at the point of delivery.
3. Ambient distortion
Measured at Levee Substation 69 kV bus, 24 to 31 August 2026, with your line open. Line-to-line, weekly
95th percentile, percent of 69 kV.
Order
3
5
7
11
13
17 and above
Percent
0.4
1.3
0.7
0.3
0.2
less than 0.05
4. Harmonic requirement
The customer shall meet IEEE Std 519-2022 at the point of delivery. The point of delivery is the 69 kV
revenue metering structure; it is the point of common coupling for this account.

--- page 2 of 2 ---
TP-26-0931, page 2
5. Extract from Schedule LPS-69 (effective 1 June 2025)
5.1 Billing demand is the highest 30-minute average kW in the month. The demand charge is $11.85 per
kW.
5.2 Power factor is taken from the kW and kvar recorded at the point of delivery in the same 30-minute
interval as the billing demand. If it is below 0.95 lagging, the demand charge for the month is multiplied by
0.95 divided by the recorded power factor (power factor taken to three decimals). There is no credit for
power factor above 0.95.
5.3 The customer shall not deliver more than 1,500 kvar to the Company's system at any time. Repeated
breaches may lead to the Company requiring capacitor equipment to be switched off.
6. Switching
Notify System Dispatch before first energization of any capacitor or filter bank over 1,000 kvar.
This data is valid for 12 months or until you are told otherwise.
Hassan Munoz, P.E.
Senior Engineer, Transmission Planning
```

## 03\_load\_schedule\_LS-12\_revD.xlsx

[Open the file](inputs/03_load_schedule_LS-12_revD.xlsx) · Excel workbook, 9 KB

**Sheet: Bus A**

| Harlem Bend Strip &amp; Tube LLC - 12.47 kV Bus A, Mill 1 (4-stand cold reduction) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Load schedule LS-12 rev D, updated 25 Sep 2026, W. Yazzie |   |   |   |   |   |   |   |
| Six-pulse thyristor DC drives |   |   |   |   |   |   |   |
| Tag | Description | Rating | Rectifier transformer | Coincident max kW (30 min, EMS) | Displacement PF at that load | Running kVA | Remarks |
| DR-101 | Stand 1 main drive | 2,500 hp DC | 2,750 kVA D-d0 | 1310 | 0.71 | 1845 |   |
| DR-102 | Stand 2 main drive | 2,500 hp DC | 2,750 kVA D-d0 | 1385 | 0.7 | 1979 |   |
| DR-103 | Stand 3 main drive | 2,500 hp DC | 2,750 kVA D-d0 | 1420 | 0.7 | 2029 |   |
| DR-104 | Stand 4 main drive | 2,000 hp DC | 2,250 kVA D-d0 | 1065 | 0.69 | 1543 |   |
| DR-105 | Tension reel | 1,000 hp DC | 1,200 kVA D-d0 | 435 | 0.685 | 635 |   |
| DR-106 | Payoff reel (regenerates at times) | 600 hp DC | 750 kVA D-d0 | 185 | 0.68 | 272 |   |
|   | Drives, coincident |   |   | 5800 | 0.7 | 8286 | Coincident total from EMS, not the sum of nameplates |
| Induction motors (direct-on-line and soft-start, all via 12.47 kV/480 V and 12.47/4.16 kV units) |   |   |   |   |   |   |   |
| Tag | Description | Rating | Rectifier transformer | Coincident max kW (30 min, EMS) | Displacement PF at that load | Running kVA | Remarks |
| MT-11 | Roll coolant pumps 4 x 250 hp | 3 run, 1 standby |   | 540 | 0.87 | 621 |   |
| MT-12 | Mill hydraulics 6 x 150 hp | 5 run |   | 485 | 0.85 | 571 |   |
| MT-14 | Pickle line fans and pumps | 38 motors |   | 610 | 0.86 | 709 |   |
| MT-16 | Cooling tower and process water |   |   | 395 | 0.87 | 454 |   |
| MT-19 | Cranes, conveyors, misc. | intermittent |   | 206 | 0.845 | 244 |   |
|   | Motors, coincident |   |   | 2236 | 0.86 | 2600 | About one fifth of this runs when the mill is down |

**Sheet: Bus B**

| Harlem Bend Strip &amp; Tube LLC - 12.47 kV Bus B, Mill 2 (tube mills 5-8) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Load schedule LS-12 rev D, updated 25 Sep 2026, W. Yazzie |   |   |   |   |   |   |   |
| Six-pulse drives and welder rectifiers |   |   |   |   |   |   |   |
| Tag | Description | Rating | Rectifier transformer | Coincident max kW (30 min, EMS) | Displacement PF at that load | Running kVA | Remarks |
| DR-201 | Tube mill 5 forming/sizing | 1,750 hp DC | 2,000 kVA D-yn11 | 905 | 0.7 | 1293 |   |
| DR-202 | Tube mill 6 forming/sizing | 1,750 hp DC | 2,000 kVA D-yn11 | 930 | 0.7 | 1329 |   |
| DR-203 | Tube mill 7 forming/sizing | 2,000 hp DC | 2,250 kVA D-yn11 | 1080 | 0.705 | 1532 |   |
| DR-204 | Tube mill 8 forming/sizing | 2,000 hp DC | 2,250 kVA D-yn11 | 1045 | 0.7 | 1493 |   |
| DR-205 | Draw bench | 1,500 hp DC | 1,750 kVA D-yn11 | 540 | 0.69 | 783 |   |
| WR-211 | HF induction welder, mills 5/6 | 600 kW SCR | 750 kVA D-yn11 | 360 | 0.8 | 450 |   |
| WR-212 | HF induction welder, mills 7/8 | 600 kW SCR | 750 kVA D-yn11 | 340 | 0.8 | 425 |   |
|   | Drives and welders, coincident |   |   | 5200 | 0.715 | 7273 | Coincident total from EMS |
| Induction motors |   |   |   |   |   |   |   |
| Tag | Description | Rating | Rectifier transformer | Coincident max kW (30 min, EMS) | Displacement PF at that load | Running kVA | Remarks |
| MT-21 | Compressors 3 x 700 hp | 2 run |   | 985 | 0.88 | 1119 |   |
| MT-22 | Tube mill hydraulics and coolant |   |   | 780 | 0.85 | 918 |   |
| MT-24 | Cut-off, end finishing, conveyors | 62 motors |   | 540 | 0.84 | 643 |   |
| MT-27 | HVAC, dust collection |   |   | 619 | 0.86 | 720 |   |
|   | Motors, coincident |   |   | 2924 | 0.86 | 3400 | Compressors stay on at weekends |

**Sheet: Drive builder data**

| From drive builder manual IM-7714, section 3 (site conditions) and appendix B |   |
|---|---|
| Applies to all DR- and WR- tags |   |
| Item | Value |
| Line voltage at 12.47 kV terminals, continuous | 95 % to 105 % of 12.47 kV |
| Line voltage distortion at 12.47 kV terminals, continuous | THD not above 8 %; no single harmonic order above 3.5 % |
| Basis of the percentages | 12.47 kV nominal |
| Consequence of exceeding | Firing-circuit mis-synchronisation, line-fuse operation; warranty excluded |
| Pulse number | 6 |
| Appendix B: typical line current spectrum, % of drive fundamental, ideal balanced line, rated load |   |
| Order | Typical % |
| 5 | 17.5 |
| 7 | 11 |
| 11 | 4.5 |
| 13 | 2.9 |
| 17 | 1.5 |
| 19 | 1 |
| 23 | 0.9 |
| 25 | 0.8 |

## 04\_PQ\_main\_52-1A\_10min\_2026-09-13\_to\_09-26.csv

[Open the file](inputs/04_PQ_main_52-1A_10min_2026-09-13_to_09-26.csv) · CSV table, 272 KB

| interval\_start\_CDT | V\_LL\_kV | I\_rms\_A | P\_kW | Q\_kvar | DPF | VTHD\_pct | V3\_pct | V5\_pct | V7\_pct | V11\_pct | V13\_pct | V17\_pct | V19\_pct | V23\_pct | V25\_pct |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-09-13 00:00 | 13.238 | 20.8 | 412 | 241 | 0.863 | 1.3 | 0.32 | 1.08 | 0.58 | 0.25 | 0.17 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 00:10 | 13.193 | 19.8 | 390 | 231 | 0.861 | 1.32 | 0.34 | 1.09 | 0.59 | 0.25 | 0.17 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 00:20 | 13.217 | 20.9 | 411 | 246 | 0.858 | 1.39 | 0.36 | 1.14 | 0.63 | 0.27 | 0.18 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 00:30 | 13.226 | 21.8 | 431 | 252 | 0.863 | 1.38 | 0.35 | 1.14 | 0.62 | 0.27 | 0.18 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 00:40 | 13.222 | 20.9 | 413 | 243 | 0.862 | 1.35 | 0.35 | 1.11 | 0.6 | 0.26 | 0.17 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 00:50 | 13.244 | 19.8 | 388 | 234 | 0.856 | 1.4 | 0.36 | 1.16 | 0.63 | 0.27 | 0.18 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 01:00 | 13.237 | 21.8 | 429 | 257 | 0.858 | 1.35 | 0.34 | 1.12 | 0.61 | 0.26 | 0.17 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 01:10 | 13.226 | 24.1 | 476 | 279 | 0.863 | 1.46 | 0.37 | 1.2 | 0.66 | 0.27 | 0.19 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 01:20 | 13.22 | 20.3 | 398 | 242 | 0.854 | 1.49 | 0.39 | 1.23 | 0.66 | 0.28 | 0.19 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 01:30 | 13.231 | 23.0 | 453 | 269 | 0.86 | 1.4 | 0.36 | 1.16 | 0.62 | 0.27 | 0.18 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 01:40 | 13.234 | 24.2 | 475 | 286 | 0.857 | 1.35 | 0.34 | 1.12 | 0.6 | 0.26 | 0.17 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 01:50 | 13.251 | 22.3 | 439 | 261 | 0.86 | 1.44 | 0.36 | 1.19 | 0.64 | 0.28 | 0.18 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 02:00 | 13.231 | 20.4 | 400 | 243 | 0.855 | 1.31 | 0.33 | 1.09 | 0.58 | 0.24 | 0.16 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 02:10 | 13.242 | 22.6 | 446 | 264 | 0.861 | 1.28 | 0.32 | 1.05 | 0.57 | 0.24 | 0.16 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 02:20 | 13.247 | 21.5 | 425 | 251 | 0.861 | 1.38 | 0.35 | 1.14 | 0.61 | 0.26 | 0.18 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 02:30 | 13.247 | 24.8 | 488 | 291 | 0.859 | 1.41 | 0.36 | 1.16 | 0.64 | 0.27 | 0.18 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 02:40 | 13.226 | 20.7 | 408 | 243 | 0.859 | 1.41 | 0.36 | 1.16 | 0.64 | 0.27 | 0.18 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 02:50 | 13.243 | 20.4 | 401 | 242 | 0.856 | 1.41 | 0.36 | 1.17 | 0.63 | 0.27 | 0.18 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 03:00 | 13.23 | 23.9 | 471 | 278 | 0.861 | 1.39 | 0.36 | 1.15 | 0.62 | 0.27 | 0.18 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 03:10 | 13.209 | 22.9 | 449 | 270 | 0.857 | 1.37 | 0.35 | 1.14 | 0.61 | 0.27 | 0.17 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 03:20 | 13.232 | 21.1 | 414 | 248 | 0.858 | 1.3 | 0.33 | 1.08 | 0.57 | 0.25 | 0.17 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 03:30 | 13.21 | 23.0 | 453 | 270 | 0.859 | 1.37 | 0.34 | 1.14 | 0.61 | 0.27 | 0.17 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 03:40 | 13.24 | 22.3 | 440 | 262 | 0.86 | 1.44 | 0.37 | 1.18 | 0.64 | 0.28 | 0.19 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 03:50 | 13.237 | 20.3 | 401 | 238 | 0.86 | 1.34 | 0.34 | 1.1 | 0.6 | 0.26 | 0.17 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 04:00 | 13.229 | 24.1 | 478 | 278 | 0.864 | 1.32 | 0.33 | 1.09 | 0.59 | 0.25 | 0.17 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 04:10 | 13.249 | 19.3 | 381 | 226 | 0.86 | 1.47 | 0.37 | 1.21 | 0.66 | 0.27 | 0.19 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 04:20 | 13.227 | 20.2 | 397 | 237 | 0.859 | 1.4 | 0.36 | 1.16 | 0.62 | 0.27 | 0.18 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 04:30 | 13.271 | 20.5 | 404 | 244 | 0.856 | 1.4 | 0.35 | 1.16 | 0.62 | 0.27 | 0.17 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 04:40 | 13.269 | 21.0 | 415 | 244 | 0.862 | 1.33 | 0.34 | 1.1 | 0.6 | 0.26 | 0.17 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 04:50 | 13.232 | 23.8 | 469 | 278 | 0.86 | 1.3 | 0.33 | 1.07 | 0.58 | 0.25 | 0.17 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 05:00 | 13.225 | 19.5 | 385 | 228 | 0.86 | 1.34 | 0.34 | 1.11 | 0.59 | 0.25 | 0.17 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 05:10 | 13.242 | 19.6 | 385 | 231 | 0.858 | 1.34 | 0.34 | 1.12 | 0.59 | 0.26 | 0.17 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 05:20 | 13.202 | 24.4 | 479 | 284 | 0.86 | 1.28 | 0.32 | 1.06 | 0.56 | 0.24 | 0.16 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 05:30 | 13.224 | 19.8 | 388 | 234 | 0.856 | 1.28 | 0.33 | 1.06 | 0.58 | 0.24 | 0.16 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 05:40 | 13.204 | 19.4 | 380 | 229 | 0.857 | 1.25 | 0.32 | 1.03 | 0.56 | 0.24 | 0.16 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 05:50 | 13.241 | 21.6 | 425 | 255 | 0.857 | 1.29 | 0.33 | 1.07 | 0.57 | 0.25 | 0.16 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 06:00 | 13.229 | 22.0 | 433 | 257 | 0.861 | 1.34 | 0.34 | 1.1 | 0.6 | 0.25 | 0.17 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 06:10 | 13.218 | 24.9 | 492 | 289 | 0.862 | 1.3 | 0.34 | 1.08 | 0.57 | 0.25 | 0.16 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 06:20 | 13.597 | 180.2 | 459 | -4138 | 0.11 | 3.4 | 0.4 | 2.8 | 1.89 | 0.1 | 0.04 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 06:30 | 13.584 | 180.6 | 429 | -4142 | 0.103 | 3.45 | 0.41 | 2.84 | 1.92 | 0.11 | 0.04 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 06:40 | 13.584 | 180.1 | 465 | -4127 | 0.112 | 3.42 | 0.4 | 2.81 | 1.9 | 0.11 | 0.04 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 06:50 | 13.571 | 179.8 | 470 | -4109 | 0.114 | 3.54 | 0.41 | 2.91 | 1.98 | 0.11 | 0.05 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 07:00 | 13.59 | 181.2 | 397 | -4169 | 0.095 | 3.38 | 0.39 | 2.81 | 1.84 | 0.1 | 0.04 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 07:10 | 13.555 | 178.9 | 489 | -4099 | 0.118 | 3.18 | 0.37 | 2.62 | 1.76 | 0.1 | 0.04 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 07:20 | 13.582 | 181.3 | 390 | -4164 | 0.093 | 3.37 | 0.4 | 2.8 | 1.83 | 0.11 | 0.05 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 07:30 | 13.561 | 180.0 | 423 | -4131 | 0.102 | 3.24 | 0.37 | 2.67 | 1.79 | 0.1 | 0.04 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 07:40 | 13.582 | 179.2 | 471 | -4114 | 0.114 | 3.25 | 0.38 | 2.69 | 1.8 | 0.1 | 0.04 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 07:50 | 13.567 | 180.6 | 434 | -4135 | 0.104 | 3.5 | 0.4 | 2.88 | 1.95 | 0.1 | 0.05 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 08:00 | 13.599 | 180.7 | 427 | -4152 | 0.102 | 3.4 | 0.39 | 2.82 | 1.85 | 0.11 | 0.04 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 08:10 | 13.555 | 180.5 | 398 | -4143 | 0.096 | 3.29 | 0.38 | 2.72 | 1.81 | 0.1 | 0.04 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 08:20 | 13.566 | 179.8 | 445 | -4129 | 0.107 | 3.18 | 0.37 | 2.64 | 1.74 | 0.1 | 0.04 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 08:30 | 13.559 | 179.5 | 453 | -4109 | 0.11 | 3.33 | 0.39 | 2.75 | 1.83 | 0.1 | 0.04 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 08:40 | 13.599 | 181.3 | 382 | -4182 | 0.091 | 3.17 | 0.37 | 2.62 | 1.75 | 0.1 | 0.04 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 08:50 | 13.579 | 179.6 | 432 | -4137 | 0.104 | 3.04 | 0.36 | 2.52 | 1.65 | 0.09 | 0.04 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 09:00 | 13.552 | 178.5 | 461 | -4102 | 0.112 | 2.96 | 0.34 | 2.44 | 1.63 | 0.09 | 0.04 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 09:10 | 13.534 | 180.7 | 394 | -4137 | 0.095 | 3.36 | 0.39 | 2.8 | 1.81 | 0.11 | 0.04 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 09:20 | 13.554 | 179.7 | 425 | -4129 | 0.102 | 3.05 | 0.36 | 2.51 | 1.7 | 0.09 | 0.04 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 09:30 | 13.529 | 178.3 | 464 | -4088 | 0.113 | 3.03 | 0.35 | 2.51 | 1.67 | 0.09 | 0.04 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 09:40 | 13.539 | 178.4 | 467 | -4092 | 0.113 | 3.02 | 0.36 | 2.5 | 1.66 | 0.09 | 0.04 | 0.0 | 0.0 | 0.0 | 0.0 |

… (1,957 more rows and more columns in the original file)

## 05\_PQ\_main\_52-2B\_10min\_2026-09-13\_to\_09-26.csv

[Open the file](inputs/05_PQ_main_52-2B_10min_2026-09-13_to_09-26.csv) · CSV table, 270 KB

| interval\_start\_CDT | V\_LL\_kV | I\_rms\_A | P\_kW | Q\_kvar | DPF | VTHD\_pct | V3\_pct | V5\_pct | V7\_pct | V11\_pct | V13\_pct | V17\_pct | V19\_pct | V23\_pct | V25\_pct |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-09-13 00:00 | 13.225 | 36.1 | 707 | 431 | 0.854 | 1.29 | 0.33 | 1.07 | 0.58 | 0.25 | 0.16 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 00:10 | 13.179 | 38.4 | 751 | 452 | 0.856 | 1.3 | 0.33 | 1.07 | 0.58 | 0.25 | 0.17 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 00:20 | 13.204 | 37.5 | 735 | 442 | 0.857 | 1.36 | 0.35 | 1.12 | 0.61 | 0.26 | 0.17 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 00:30 | 13.219 | 30.8 | 603 | 367 | 0.854 | 1.38 | 0.35 | 1.15 | 0.6 | 0.26 | 0.18 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 00:40 | 13.216 | 30.0 | 592 | 346 | 0.864 | 1.35 | 0.34 | 1.12 | 0.61 | 0.26 | 0.17 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 00:50 | 13.235 | 31.4 | 621 | 364 | 0.863 | 1.4 | 0.35 | 1.17 | 0.61 | 0.27 | 0.18 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 01:00 | 13.228 | 34.7 | 687 | 398 | 0.866 | 1.35 | 0.35 | 1.13 | 0.59 | 0.26 | 0.17 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 01:10 | 13.219 | 32.6 | 643 | 378 | 0.862 | 1.44 | 0.37 | 1.19 | 0.64 | 0.28 | 0.18 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 01:20 | 13.21 | 33.9 | 668 | 397 | 0.86 | 1.49 | 0.38 | 1.23 | 0.66 | 0.28 | 0.19 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 01:30 | 13.221 | 35.8 | 704 | 418 | 0.86 | 1.38 | 0.35 | 1.14 | 0.61 | 0.27 | 0.18 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 01:40 | 13.227 | 34.4 | 681 | 398 | 0.863 | 1.33 | 0.34 | 1.09 | 0.6 | 0.26 | 0.17 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 01:50 | 13.243 | 32.7 | 644 | 383 | 0.86 | 1.43 | 0.36 | 1.18 | 0.63 | 0.27 | 0.18 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 02:00 | 13.217 | 37.3 | 730 | 444 | 0.854 | 1.28 | 0.33 | 1.06 | 0.58 | 0.24 | 0.16 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 02:10 | 13.231 | 36.4 | 720 | 422 | 0.863 | 1.28 | 0.32 | 1.06 | 0.57 | 0.24 | 0.16 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 02:20 | 13.239 | 32.8 | 645 | 386 | 0.858 | 1.37 | 0.35 | 1.13 | 0.61 | 0.26 | 0.18 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 02:30 | 13.239 | 35.4 | 697 | 416 | 0.859 | 1.39 | 0.35 | 1.14 | 0.64 | 0.26 | 0.18 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 02:40 | 13.217 | 33.2 | 651 | 392 | 0.857 | 1.41 | 0.36 | 1.16 | 0.63 | 0.27 | 0.18 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 02:50 | 13.229 | 38.2 | 754 | 446 | 0.861 | 1.4 | 0.35 | 1.16 | 0.62 | 0.27 | 0.18 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 03:00 | 13.226 | 30.1 | 592 | 352 | 0.86 | 1.4 | 0.35 | 1.16 | 0.62 | 0.26 | 0.18 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 03:10 | 13.202 | 32.5 | 637 | 381 | 0.858 | 1.37 | 0.34 | 1.14 | 0.61 | 0.26 | 0.17 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 03:20 | 13.224 | 32.2 | 635 | 373 | 0.862 | 1.29 | 0.33 | 1.07 | 0.57 | 0.24 | 0.16 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 03:30 | 13.204 | 31.6 | 625 | 364 | 0.864 | 1.35 | 0.35 | 1.11 | 0.6 | 0.26 | 0.17 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 03:40 | 13.233 | 31.6 | 625 | 365 | 0.863 | 1.43 | 0.37 | 1.18 | 0.64 | 0.28 | 0.18 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 03:50 | 13.227 | 32.8 | 646 | 382 | 0.861 | 1.33 | 0.33 | 1.1 | 0.59 | 0.25 | 0.17 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 04:00 | 13.221 | 34.7 | 688 | 395 | 0.867 | 1.32 | 0.34 | 1.09 | 0.58 | 0.25 | 0.17 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 04:10 | 13.237 | 35.1 | 696 | 402 | 0.866 | 1.44 | 0.37 | 1.19 | 0.63 | 0.28 | 0.18 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 04:20 | 13.214 | 36.3 | 714 | 426 | 0.859 | 1.4 | 0.35 | 1.16 | 0.63 | 0.27 | 0.18 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 04:30 | 13.261 | 33.7 | 667 | 390 | 0.863 | 1.37 | 0.35 | 1.13 | 0.61 | 0.27 | 0.18 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 04:40 | 13.258 | 34.9 | 691 | 406 | 0.862 | 1.35 | 0.33 | 1.13 | 0.59 | 0.25 | 0.17 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 04:50 | 13.227 | 31.3 | 618 | 364 | 0.862 | 1.3 | 0.32 | 1.08 | 0.58 | 0.24 | 0.17 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 05:00 | 13.212 | 36.1 | 708 | 424 | 0.858 | 1.31 | 0.34 | 1.08 | 0.59 | 0.25 | 0.17 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 05:10 | 13.233 | 31.3 | 616 | 366 | 0.86 | 1.33 | 0.34 | 1.09 | 0.6 | 0.26 | 0.17 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 05:20 | 13.192 | 38.4 | 755 | 446 | 0.861 | 1.24 | 0.32 | 1.02 | 0.55 | 0.24 | 0.16 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 05:30 | 13.214 | 32.7 | 642 | 383 | 0.858 | 1.29 | 0.33 | 1.07 | 0.56 | 0.24 | 0.16 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 05:40 | 13.196 | 30.2 | 594 | 353 | 0.86 | 1.24 | 0.32 | 1.03 | 0.55 | 0.23 | 0.16 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 05:50 | 13.229 | 37.7 | 740 | 447 | 0.856 | 1.27 | 0.32 | 1.05 | 0.57 | 0.25 | 0.16 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 06:00 | 13.22 | 33.5 | 655 | 396 | 0.856 | 1.33 | 0.34 | 1.1 | 0.6 | 0.26 | 0.17 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 06:10 | 13.214 | 30.6 | 606 | 350 | 0.866 | 1.3 | 0.33 | 1.08 | 0.57 | 0.25 | 0.17 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 06:20 | 13.322 | 30.7 | 613 | 353 | 0.867 | 1.5 | 0.33 | 1.45 | 0.12 | 0.14 | 0.1 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 06:30 | 13.301 | 38.0 | 751 | 451 | 0.858 | 1.52 | 0.33 | 1.47 | 0.13 | 0.15 | 0.11 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 06:40 | 13.307 | 31.9 | 631 | 379 | 0.857 | 1.54 | 0.34 | 1.49 | 0.12 | 0.15 | 0.11 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 06:50 | 13.293 | 34.2 | 676 | 404 | 0.858 | 1.56 | 0.34 | 1.51 | 0.13 | 0.15 | 0.11 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 07:00 | 13.309 | 34.2 | 677 | 405 | 0.858 | 1.49 | 0.33 | 1.44 | 0.12 | 0.14 | 0.1 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 07:10 | 13.281 | 30.1 | 595 | 355 | 0.859 | 1.43 | 0.31 | 1.38 | 0.12 | 0.14 | 0.1 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 07:20 | 13.303 | 32.0 | 637 | 373 | 0.863 | 1.53 | 0.33 | 1.47 | 0.12 | 0.15 | 0.1 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 07:30 | 13.28 | 36.7 | 730 | 426 | 0.864 | 1.44 | 0.31 | 1.39 | 0.12 | 0.14 | 0.1 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 07:40 | 13.301 | 37.6 | 741 | 446 | 0.857 | 1.44 | 0.32 | 1.39 | 0.12 | 0.14 | 0.1 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 07:50 | 13.287 | 34.3 | 678 | 406 | 0.858 | 1.56 | 0.34 | 1.51 | 0.12 | 0.15 | 0.11 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 08:00 | 13.318 | 34.7 | 688 | 411 | 0.858 | 1.53 | 0.34 | 1.47 | 0.12 | 0.15 | 0.1 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 08:10 | 13.274 | 36.1 | 716 | 420 | 0.862 | 1.44 | 0.32 | 1.39 | 0.11 | 0.14 | 0.1 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 08:20 | 13.284 | 37.9 | 749 | 445 | 0.86 | 1.42 | 0.31 | 1.37 | 0.11 | 0.14 | 0.1 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 08:30 | 13.279 | 36.5 | 718 | 432 | 0.857 | 1.49 | 0.33 | 1.44 | 0.12 | 0.14 | 0.1 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 08:40 | 13.32 | 30.7 | 605 | 366 | 0.855 | 1.41 | 0.31 | 1.36 | 0.11 | 0.14 | 0.1 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 08:50 | 13.301 | 32.2 | 635 | 382 | 0.857 | 1.34 | 0.3 | 1.29 | 0.11 | 0.13 | 0.09 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 09:00 | 13.278 | 30.4 | 597 | 361 | 0.856 | 1.33 | 0.29 | 1.28 | 0.11 | 0.13 | 0.09 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 09:10 | 13.256 | 32.0 | 632 | 376 | 0.859 | 1.51 | 0.33 | 1.46 | 0.12 | 0.14 | 0.1 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 09:20 | 13.278 | 30.1 | 595 | 353 | 0.86 | 1.38 | 0.31 | 1.33 | 0.11 | 0.13 | 0.1 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 09:30 | 13.251 | 35.7 | 705 | 418 | 0.86 | 1.36 | 0.3 | 1.31 | 0.11 | 0.13 | 0.09 | 0.0 | 0.0 | 0.0 | 0.0 |
| 2026-09-13 09:40 | 13.262 | 34.6 | 685 | 402 | 0.862 | 1.34 | 0.3 | 1.29 | 0.11 | 0.13 | 0.09 | 0.0 | 0.0 | 0.0 | 0.0 |

… (1,957 more rows and more columns in the original file)

## 06\_52-CA\_close\_capture\_2026-09-13\_0612.csv

[Open the file](inputs/06_52-CA_close_capture_2026-09-13_0612.csv) · CSV table, 155 KB

| # Station: HARLEM BEND 12.47 kV BUS A / DFR-2 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| # Trigger: 52-CA CLOSE  2026-09-13 06:12:07.418 CDT |   |   |   |   |   |   |
| # Rate: 15360 S/s (256 samples/cycle)  Nominal 60 Hz |   |   |   |   |   |   |
| # Channels: va vb vc = bus A line-to-ground | kV (instantaneous); ia ib ic = capacitor bank feeder | A (instantaneous) |   |   |   |   |
| # VT 7200:120  CT 400:5  t=0 at trigger |   |   |   |   |   |   |
| t\_ms | va\_kV | vb\_kV | vc\_kV | ia\_A | ib\_A | ic\_A |
| -66.6667 | 3.63 | -10.47 | 6.84 | -1.5 | 1.5 | -0.5 |
| -66.6016 | 3.87 | -10.53 | 6.645 | 0.0 | 0.5 | -0.5 |
| -66.5365 | 4.1 | -10.56 | 6.455 | -0.0 | -0.0 | -0.0 |
| -66.4714 | 4.34 | -10.595 | 6.255 | -0.5 | -0.5 | 0.0 |
| -66.4062 | 4.565 | -10.62 | 6.035 | -1.0 | 0.0 | 0.0 |
| -66.3411 | 4.8 | -10.625 | 5.84 | -0.5 | -1.0 | -0.0 |
| -66.276 | 5.025 | -10.66 | 5.615 | -0.5 | 1.5 | -0.5 |
| -66.2109 | 5.24 | -10.64 | 5.4 | -0.5 | 1.0 | 0.0 |
| -66.1458 | 5.475 | -10.65 | 5.175 | -0.5 | 1.5 | 1.0 |
| -66.0807 | 5.675 | -10.63 | 4.96 | -1.5 | 0.5 | 0.5 |
| -66.0156 | 5.89 | -10.615 | 4.715 | -0.0 | 1.5 | -0.5 |
| -65.9505 | 6.105 | -10.59 | 4.475 | 0.5 | -0.5 | 0.5 |
| -65.8854 | 6.315 | -10.55 | 4.22 | -0.5 | -0.5 | -0.5 |
| -65.8203 | 6.53 | -10.51 | 3.985 | -0.0 | 0.5 | 0.5 |
| -65.7552 | 6.74 | -10.455 | 3.735 | 1.0 | 1.0 | 0.5 |
| -65.6901 | 6.925 | -10.4 | 3.475 | 1.0 | -0.0 | 1.0 |
| -65.625 | 7.125 | -10.355 | 3.21 | 0.5 | 1.5 | 0.5 |
| -65.5599 | 7.32 | -10.275 | 2.96 | -0.0 | 2.5 | 0.5 |
| -65.4948 | 7.505 | -10.2 | 2.7 | 0.5 | -1.0 | -1.0 |
| -65.4297 | 7.685 | -10.105 | 2.44 | 1.5 | 1.0 | 0.5 |
| -65.3646 | 7.87 | -10.025 | 2.16 | 2.0 | -1.5 | -0.5 |
| -65.2995 | 8.035 | -9.935 | 1.9 | 0.0 | 0.5 | -0.5 |
| -65.2344 | 8.205 | -9.83 | 1.625 | 0.5 | -1.5 | 0.5 |
| -65.1693 | 8.365 | -9.735 | 1.37 | 0.0 | -0.5 | -1.0 |
| -65.1042 | 8.53 | -9.63 | 1.095 | -0.0 | 1.0 | 1.5 |
| -65.0391 | 8.67 | -9.505 | 0.825 | -1.0 | -1.5 | 0.0 |
| -64.974 | 8.82 | -9.385 | 0.56 | -0.5 | 1.0 | -0.0 |
| -64.9089 | 8.96 | -9.275 | 0.285 | -1.0 | 1.5 | 0.5 |
| -64.8438 | 9.1 | -9.135 | 0.035 | 0.0 | 0.0 | 0.5 |
| -64.7786 | 9.235 | -9.01 | -0.225 | -0.5 | -1.0 | 0.5 |
| -64.7135 | 9.365 | -8.875 | -0.5 | -0.0 | 1.5 | -1.5 |
| -64.6484 | 9.475 | -8.725 | -0.745 | -1.0 | 0.5 | 1.0 |
| -64.5833 | 9.605 | -8.575 | -1.025 | 0.5 | 1.5 | 1.0 |
| -64.5182 | 9.705 | -8.435 | -1.26 | -0.0 | -0.5 | 0.5 |
| -64.4531 | 9.815 | -8.285 | -1.515 | -0.5 | -0.0 | -0.5 |
| -64.388 | 9.92 | -8.14 | -1.77 | 0.0 | -1.0 | -1.0 |
| -64.3229 | 10.0 | -7.985 | -2.025 | -0.0 | 0.5 | 0.5 |
| -64.2578 | 10.1 | -7.82 | -2.26 | -1.5 | -1.0 | -1.5 |
| -64.1927 | 10.17 | -7.665 | -2.515 | -0.5 | -2.5 | 0.0 |
| -64.1276 | 10.245 | -7.48 | -2.76 | -0.5 | -2.0 | -1.5 |
| -64.0625 | 10.315 | -7.325 | -3.005 | 0.5 | 1.5 | 0.0 |
| -63.9974 | 10.38 | -7.145 | -3.24 | -0.0 | -1.5 | 0.0 |
| -63.9323 | 10.435 | -6.97 | -3.485 | 0.0 | 0.5 | -0.5 |
| -63.8672 | 10.495 | -6.77 | -3.71 | 1.0 | 2.5 | 1.0 |
| -63.8021 | 10.535 | -6.59 | -3.95 | 0.5 | -0.0 | -0.0 |
| -63.737 | 10.575 | -6.38 | -4.17 | -0.0 | -2.0 | -1.0 |
| -63.6719 | 10.595 | -6.18 | -4.415 | -0.0 | 0.5 | -1.0 |
| -63.6068 | 10.615 | -5.985 | -4.65 | -0.5 | -2.0 | -1.0 |
| -63.5417 | 10.64 | -5.77 | -4.865 | 0.5 | 0.0 | 0.5 |
| -63.4766 | 10.64 | -5.55 | -5.115 | -0.0 | 1.5 | 1.0 |
| -63.4115 | 10.645 | -5.33 | -5.32 | -0.5 | -0.0 | 1.0 |
| -63.3464 | 10.645 | -5.095 | -5.555 | 1.0 | 0.0 | 0.5 |
| -63.2812 | 10.63 | -4.88 | -5.755 | 1.5 | 0.5 | -1.0 |
| -63.2161 | 10.6 | -4.64 | -5.975 | -0.0 | 0.5 | 0.5 |

… (3,530 more rows in the original file)

## 07\_switching\_log\_Sep-2026.txt

[Open the file](inputs/07_switching_log_Sep-2026.txt) · text, 2 KB

```
HARLEM BEND STRIP & TUBE LLC - MAIN SUBSTATION SWITCHING LOG
Extract 13 Sep 2026 00:00 to 26 Sep 2026 24:00    Kept by: W. Yazzie / D. Gutierrez
All times CDT. PQ recorders at 52-1A and 52-2B checked against the DFR clock 12 Sep, within 1 s.
--------------------------------------------------------------------------------
Sun 13 Sep  00:00  Both mills down (weekend). T1 on bus A, T2 on bus B, tie 52-T open. 52-CA open.
Sun 13 Sep  06:12  52-CA closed. Cap bank back after fuse work, 12 of 12 units in. Mills down, only
                   coolant and house motors on bus A. DFR-2 triggered, file saved. (DG)
Sun 13 Sep  22:00  Mill 1 and Mill 2 started.
Mon 14 Sep  --     Mill 1 held to about 60 % of drive load, standing rule whenever 52-CA is closed
                   (in force since 1 Aug, drives trip above that).
Tue 15 Sep  14:20  52-CA tripped. Fuse blown, phase B unit 2. Bank left open. Mill 1 released to full load.
Wed 16 Sep  06:00  Mill 1 roll change and maintenance, 4 h.
Thu 17 Sep  06:00  Mill 2 maintenance, 3 h.
Fri 18 Sep  09:40  52-CA closed, unit and fuse replaced. Mill 1 held to 60 %.
Sat 19 Sep  06:00  Mills down for weekend. 52-CA left closed.
Sun 20 Sep  05:00  52-T closed, then 52-2B opened. T2 off for oil sample. Both buses on T1. (WY)
Sun 20 Sep  17:00  52-2B closed, 52-T opened. Normal.
Sun 20 Sep  22:00  Mills started.
Tue 22 Sep  03:10  52-CA tripped. Fuses blown, phase A unit 4 and phase C unit 1. Bank left open and
                   tagged out pending the filter decision. Mill 1 released to full load.
Wed 23 Sep  06:00  Mill 1 maintenance, 4 h.
Thu 24 Sep  06:00  Mill 2 maintenance, 3 h.
Thu 24 Sep  14:30  Both mills flat out, highest half hour of the month at the 69 kV meter.
Sat 26 Sep  06:00  Mills down for weekend.
--------------------------------------------------------------------------------
Utility dispatch confirmed no 69 kV line outages at Levee Substation between 13 and 26 Sep.
END OF EXTRACT
```

## 08\_billing\_history\_LPS-69\_Oct25-Sep26.xlsx

[Open the file](inputs/08_billing_history_LPS-69_Oct25-Sep26.xlsx) · Excel workbook, 6 KB

**Sheet: LPS-69 history**

| Western Missouri Transmission &amp; Light - account 69-0418-22, Harlem Bend Strip &amp; Tube LLC |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| 12-month interval history, Schedule LPS-69, meter 69KV-1187 (point of delivery). Export 2 Oct 2026 |   |   |   |   |   |   |   |
| Billing month | Max 30-min demand interval start | Demand kW | kvar in same interval (lagging +) | PF used for billing | Energy kWh | Demand charge \$ | PF adjustment \$ |
| 2025-10 | 2025-10-21 10:30 | 15144 | 13344 | 0.75 | 6760800 | 179456 | 47855 |
| 2025-11 | 2025-11-12 14:00 | 14832 | 8832 | 0.859 | 6856800 | 175759 | 18619.4 |
| 2025-12 | 2025-12-09 09:30 | 14232 | 8196 | 0.867 | 6834000 | 168649 | 16145.2 |
| 2026-01 | 2026-01-20 11:00 | 14544 | 12708 | 0.753 | 6568800 | 172346 | 45089.3 |
| 2026-02 | 2026-02-11 13:30 | 14952 | 13008 | 0.754 | 5648400 | 177181 | 46057.7 |
| 2026-03 | 2026-03-18 10:00 | 15240 | 9288 | 0.854 | 6259200 | 180594 | 20301 |
| 2026-04 | 2026-04-22 15:00 | 15396 | 9468 | 0.852 | 6496800 | 182443 | 20985.2 |
| 2026-05 | 2026-05-27 14:30 | 15552 | 13752 | 0.749 | 7322400 | 184291 | 49456 |
| 2026-06 | 2026-06-24 15:00 | 16008 | 15240 | 0.724 | 7485600 | 189695 | 59214.1 |
| 2026-07 | 2026-07-15 14:30 | 16248 | 11472 | 0.817 | 7502400 | 192539 | 31343.5 |
| 2026-08 | 2026-08-19 15:30 | 16164 | 15636 | 0.719 | 6888000 | 191543 | 61539 |
| 2026-09 | 2026-09-24 14:30 | 16224 | 15276 | 0.728 | 6424800 | 192254 | 58627 |
| 12 months |   |   |   |   |   | 2,186,751.60 | 475232 |

## 09\_cap\_bank\_A\_history\_EM-CAP-A.docx

[Open the file](inputs/09_cap_bank_A_history_EM-CAP-A.docx) · Word document, 37 KB

#### Capacitor bank A (52-CA): nameplate and service history

Harlem Bend Strip & Tube LLC, Electrical Maintenance. Record EM-CAP-A, last entry 29 Sep 2026.

##### Nameplate

| Item           | Data                                                                           |
|----------------|--------------------------------------------------------------------------------|
| Arrangement    | 12 units, 4 per phase, single wye, grounded; rack has 6 positions per phase    |
| Units          | 300 kvar, 7,200 V, 1 phase, 60 Hz, 95 kV BIL (Pruett-Lathrop PL-720-300, 2011) |
| Bank rating    | 3,600 kvar at 12.47 kV                                                         |
| Fusing         | Expulsion fuse per unit, 65K link                                              |
| Series reactor | None                                                                           |
| Switching      | 52-CA vacuum breaker, manual                                                   |

##### In and out of service

| Out of service   | Back in service  | Reason                                                                       |
|------------------|------------------|------------------------------------------------------------------------------|
| 2025-09-04       | 2025-10-28       | Two units failed, phase C. Units replaced                                    |
| 2026-01-07       | 2026-02-27       | Fuses, phase A units 1 and 3. Waited for fuse links                          |
| 2026-05-08       | 2026-07-06       | One unit bulged, phase B. Replaced. Three fuses                              |
| 2026-08-03       | 2026-09-13 06:12 | Fuses, phases A and B. Drives DR-102 and DR-103 tripped with bank in, 31 Jul |
| 2026-09-15 14:20 | 2026-09-18 09:40 | Fuse and unit, phase B unit 2                                                |
| 2026-09-22 03:10 | Still out        | Fuses, phase A unit 4 and phase C unit 1                                     |

##### Notes

12 Sep 2026: all 12 units bridge-tested before return to service. Phase averages +2.8 %, +3.1 % and +3.2 % above nameplate microfarads. No unit outside the maker's tolerance.

Units bought since 2020 are in good condition. We would like to re-use them if a filter is built on this rack. (W. Yazzie)

## 10\_filter\_stock\_list\_SL-26-10.xlsx

[Open the file](inputs/10_filter_stock_list_SL-26-10.xlsx) · Excel workbook, 8 KB

**Sheet: Capacitor units**

| Pruett-Lathrop Electric Apparatus Co. - Kansas City works - medium-voltage capacitor units, stock for December 2026 shipment |   |   |   |   |   |
|---|---|---|---|---|---|
| Stock list SL-26-10, 2 Oct 2026, L. Morrison, Product Management |   |   |   |   |   |
| Part no. | Rated voltage kV rms | Rated kvar at rated voltage, 60 Hz | Rated current A | BIL kV | Units free to allocate |
| PL-720-200 | 7.2 | 200 | 27.8 | 95 | 64 |
| PL-720-300 | 7.2 | 300 | 41.7 | 95 | 90 |
| PL-762-200 | 7.62 | 200 | 26.2 | 95 | 12 |
| PL-796-200 | 7.96 | 200 | 25.1 | 95 | 48 |
| PL-796-300 | 7.96 | 300 | 37.7 | 95 | 72 |
| PL-796-400 | 7.96 | 400 | 50.3 | 95 | 60 |
| PL-832-200 | 8.32 | 200 | 24 | 95 | 30 |
| PL-832-300 | 8.32 | 300 | 36.1 | 95 | 84 |
| PL-832-400 | 8.32 | 400 | 48.1 | 95 | 78 |
| PL-954-200 | 9.54 | 200 | 21 | 125 | 24 |
| PL-954-300 | 9.54 | 300 | 31.4 | 125 | 66 |
| PL-954-400 | 9.54 | 400 | 41.9 | 125 | 72 |
| PL-996-200 | 9.96 | 200 | 20.1 | 125 | 8 |
| All units: single phase, two bushing, all-film, internal discharge resistor, rated and tested to IEEE Std 18. |   |   |   |   |   |
| Capacitance tolerance as built, bank average: 0 / +5 % of rated. |   |   |   |   |   |
| Units are individually fused (expulsion). One failed unit clears its own fuse; the rest of the group stays connected. |   |   |   |   |   |
| Units outside this list: 22 weeks. |   |   |   |   |   |

**Sheet: Filter reactors**

| Pruett-Lathrop Electric Apparatus Co. - Kansas City works - 12.47 kV class filter reactors, stock for December 2026 shipment |   |   |   |   |   |
|---|---|---|---|---|---|
| Stock list SL-26-10, 2 Oct 2026. Dry type, air core, single phase; sold in sets of three |   |   |   |   |   |
| Part no. | Inductance mH per phase | Max continuous 60 Hz current A | Max continuous 5th harmonic current A (300 Hz) | Max continuous total rms current A | Three-phase sets free |
| FR-345 | 3.45 | 310 | 75 | 320 | 4 |
| FR-380 | 3.8 | 310 | 75 | 320 | 3 |
| FR-415 | 4.15 | 280 | 75 | 290 | 4 |
| FR-455 | 4.55 | 260 | 75 | 270 | 6 |
| FR-544 | 5.44 | 240 | 90 | 260 | 4 |
| FR-660 | 6.6 | 240 | 70 | 255 | 3 |
| Inductance tolerance as built: +/-3 %. |   |   |   |   |   |
| X/R = 45 at every order from 60 Hz to 1,500 Hz. |   |   |   |   |   |
| All three current limits apply together. The 5th harmonic limit is set by winding eddy loss in the FR frame and cannot be traded against the 60 Hz limit. |   |   |   |   |   |
| Other harmonic orders up to 80 A combined rms are covered by the total rms limit. |   |   |   |   |   |
| Wound-to-order values: 26 weeks. |   |   |   |   |   |

**Sheet: Filter frame F6**

| Pruett-Lathrop Electric Apparatus Co. - Kansas City works - open-rack filter frame F6 |   |
|---|---|
| Stock list SL-26-10, 2 Oct 2026 |   |
| Item | Data |
| Arrangement | Single-tuned shunt filter: reactor in series with each phase, capacitors in single wye, neutral ungrounded |
| Unit positions | 1 to 6 capacitor units per phase, one series group; equal number in every phase |
| Fits existing pads | Yes - bank A pad and the prepared bank B pad (drawing C-210). No larger frame fits either pad |
| Switching | One vacuum breaker per frame (customer 52-CA / 52-CB) |
| Neutral voltage transformer and relay | Device 59N fitted as standard; setting to be supplied with the release |
| Stock | 3 frames |

## 11\_AE-07\_harmonic\_study\_practice.docx

[Open the file](inputs/11_AE-07_harmonic_study_practice.docx) · Word document, 37 KB

#### AE-07 Harmonic and filter studies: modelling practice

Pruett-Lathrop Electric Apparatus Co., Application Engineering. Issue 5, 14 Jan 2025. Approved: A. Johnston.

This practice fixes the modelling conventions so that two engineers get the same numbers from the same system. It does not replace engineering judgment on which cases to run or what to recommend.

##### 1 Network

- Balanced, positive-sequence nodal model. Percent quantities on 12.47 kV (or 69 kV) nominal.

- Utility: Thevenin source from three-phase fault MVA. X proportional to order h, R proportional to the square root of h.

- Transformers: series R and X from nameplate impedance on the self-cooled (lowest) MVA base. X and R both proportional to h. Use X/R = 20 at 60 Hz for 10 to 25 MVA units.

- Running induction motors: shunt branch to neutral, X = 0.17 per unit on running kVA at 60 Hz, X proportional to h; X/R = 8 at 60 Hz, R proportional to the square root of h. Non-motor load is left out of the harmonic network.

- Cable capacitance may be left out for plant feeders under 2 km.

##### 2 Sources

- Drives and rectifiers: current sources at the 12.47 kV bus. Site measurements are preferred to typical data.

- Utility ambient distortion: voltage source behind the utility impedance.

- Contributions from independent sources are added arithmetically, order by order, unless phase angles were measured together.

##### 3 Duty and tolerance

- Component duty is calculated with the 12.47 kV bus at 105 % of nominal at 60 Hz.

- Manufacturing tolerances in the stock list apply to each filter separately.

- Standards: IEEE Std 18, IEEE Std 519-2022, IEEE Std 1531, IEEE Std C57.16, and the ratings in the current stock list.

##### 4 Records

- The case workbook must let a checker trace every reported number to an input and a case.

- The model file must run as delivered, with software name and version stated.

- The report leads with the release: part numbers, quantity per phase, settings and operating limits.
