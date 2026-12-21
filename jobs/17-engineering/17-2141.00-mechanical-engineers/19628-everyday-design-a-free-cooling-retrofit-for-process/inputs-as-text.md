# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CT-1\_tower\_performance\_tables.pdf

[Open the file](inputs/CT-1_tower_performance_tables.pdf) · PDF, 107 KB

```
--- page 1 of 2 ---
Meridian Tower Company
Thermal performance, leaving water temperature
Job
Tierra Blanca Pipe & Irrigation, Hereford, Texas
Order
MT-20-41873
Model
XF-2412-2, two cells, crossflow, induced draft
Tag
CT-1A, CT-1B
Rated
1,200 gpm, 86 °F in, 76 °F out, 68 °F wet-bulb
Elevation
3,800 ft
Fans
2 x 15 hp, VFD
Issued
February 4, 2020
Tables are for 1,200 gpm total, divided evenly over two cells, both fans at the speed shown, corrected for elevation.
Interpolate between columns and rows. Do not operate below 375 gpm or above 900 gpm per cell. Leaving water
below 42 °F risks ice on the fill.
Leaving water temperature, °F, at 100% fan speed
Wet-bulb, °F
4 °F range
6 °F range
8 °F range
10 °F range
20
31.9
37.0
41.3
45.1
25
36.1
40.7
44.7
48.1
30
40.2
44.4
48.0
51.2
35
44.3
48.1
51.4
54.3
40
48.3
51.7
54.7
57.3
45
52.4
55.4
58.1
60.4
50
56.5
59.2
61.5
63.6
55
60.7
63.0
65.1
66.9
60
64.9
66.9
68.7
70.3
65
69.2
70.9
72.4
73.8
70
73.5
75.0
76.3
77.5
75
77.9
79.1
80.2
81.2

--- page 2 of 2 ---
Leaving water temperature, °F, at 75% fan speed
Wet-bulb, °F
4 °F range
6 °F range
8 °F range
10 °F range
20
35.3
41.4
46.6
51.0
25
39.2
44.8
49.6
53.6
30
43.1
48.3
52.6
56.3
35
47.0
51.6
55.6
59.0
40
50.8
55.0
58.6
61.7
45
54.7
58.4
61.7
64.5
50
58.6
61.9
64.9
67.4
55
62.5
65.5
68.1
70.4
60
66.5
69.2
71.5
73.5
65
70.6
72.9
74.9
76.7
70
74.8
76.8
78.5
80.0
75
79.0
80.7
82.2
83.5
Leaving water temperature, °F, at 50% fan speed
Wet-bulb, °F
4 °F range
6 °F range
8 °F range
10 °F range
20
41.4
49.1
55.4
60.5
25
44.9
52.0
57.8
62.6
30
48.4
55.0
60.3
64.8
35
51.8
57.9
62.8
67.0
40
55.3
60.8
65.4
69.2
45
58.8
63.8
68.0
71.5
50
62.3
66.9
70.7
73.9
55
65.9
70.0
73.5
76.4
60
69.6
73.3
76.4
79.1
65
73.4
76.7
79.4
81.8
70
77.3
80.1
82.6
84.7
75
81.2
83.7
85.9
87.7
```

## CUP\_equipment\_data.xlsx

[Open the file](inputs/CUP_equipment_data.xlsx) · Excel workbook, 11 KB

**Sheet: Chillers**

| CH-1 and CH-2, data from submittal and IOM |   |   |   |   |   |
|---|---|---|---|---|---|
| Nameplate and limits (each unit) |   |   |   |   |   |
| Item | Value | Note |   |   |   |
| Make / model | Kestrel RSW-400 | Serials K20-1187, K20-1188. Installed 2020 |   |   |   |
| Type | Water-cooled screw, R-134a, VFD |   |   |   |   |
| Capacity, tons | 400 | 55 °F leaving, 960 gpm, 80 °F entering condenser |   |   |   |
| Evaporator flow, gpm (min / design / max) | 430 / 960 / 1,150 |   |   |   |   |
| Evaporator pressure drop, ft at 960 gpm | 19 |   |   |   |   |
| Condenser flow, gpm (min / design / max) | 550 / 1,200 / 1,450 |   |   |   |   |
| Condenser pressure drop, ft at 1,200 gpm | 18 |   |   |   |   |
| Minimum entering condenser water, °F | 60 | Continuous running. Panel trips on low lift below this |   |   |   |
| Minimum stable load, tons | 80 | Hot gas bypass below 80 tons; input power stays at the 80-ton value |   |   |   |
| Restart | 20 min start-to-start, 5 min stop-to-start | Panel timers |   |   |   |
| Head pressure output | 0-10 VDC, terminal AO-3 | Both panels. Not in use today |   |   |   |
| Remote enable | Dry contact, terminals 41-42 | Wired to plant PLC |   |   |   |
| Input power, kW per ton, at 55 °F leaving chilled water |   |   |   |   |   |
| Load, % of 400 tons | 60 °F entering condenser | 65 °F entering condenser | 70 °F entering condenser | 75 °F entering condenser | 80 °F entering condenser |
| 25 | 0.452 | 0.489 | 0.53 | 0.575 | 0.624 |
| 50 | 0.352 | 0.385 | 0.421 | 0.461 | 0.505 |
| 75 | 0.336 | 0.367 | 0.401 | 0.438 | 0.479 |
| 100 | 0.358 | 0.389 | 0.423 | 0.46 | 0.501 |

**Sheet: Pumps**

| Condenser and chilled water pumps |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Schedule |   |   |   |   |   |   |
| Tag | Duty | Rated gpm | Motor hp | Motor eff. | Speed control | Operating point today |
| CWP-1 | Lead / standby | 1200 | 40 | 0.93 | VFD, fixed at 51.8 Hz | 1,200 gpm at 70 ft |
| CWP-2 | Lead / standby | 1200 | 40 | 0.93 | VFD, fixed at 51.8 Hz | 1,200 gpm at 70 ft |
| CHWP-1 | Lead / standby | 960 | 50 | 0.93 | VFD on PDT-101 | 960 gpm at 112 ft, design day |
| CHWP-2 | Lead / standby | 960 | 50 | 0.93 | VFD on PDT-101 | 960 gpm at 112 ft, design day |
| CWP-1, CWP-2 curve at 60 Hz (installed impeller) |   |   |   |   |   |   |
| gpm | Head, ft | Pump eff., % |   |   |   |   |
| 0 | 126 |   |   |   |   |   |
| 300 | 124.5 | 34 |   |   |   |   |
| 600 | 120 | 58 |   |   |   |   |
| 900 | 112.5 | 74 |   |   |   |   |
| 1050 | 107.6 | 79 |   |   |   |   |
| 1200 | 102 | 81 |   |   |   |   |
| 1350 | 95.6 | 81 |   |   |   |   |
| 1500 | 88.5 | 79 |   |   |   |   |
| CHWP-1, CHWP-2 curve at 60 Hz (installed impeller) |   |   |   |   |   |   |
| gpm | Head, ft | Pump eff., % |   |   |   |   |
| 0 | 160 |   |   |   |   |   |
| 240 | 158.4 | 33 |   |   |   |   |
| 480 | 153.8 | 58 |   |   |   |   |
| 720 | 145.9 | 73 |   |   |   |   |
| 864 | 139.8 | 78 |   |   |   |   |
| 960 | 135 | 79 |   |   |   |   |
| 1080 | 128.4 | 79 |   |   |   |   |
| Existing condenser water head at 1,200 gpm, ft |   |   |   |   |   |   |
| Part | ft |   |   |   |   |   |
| Tower static lift | 11 |   |   |   |   |   |
| Tower distribution nozzles | 6 |   |   |   |   |   |
| Suction strainer | 8 |   |   |   |   |   |
| Piping, valves and fittings | 27 |   |   |   |   |   |
| Condenser | 18 |   |   |   |   |   |
| Total | 70 |   |   |   |   |   |
| Existing chilled water head at 960 gpm, ft |   |   |   |   |   |   |
| Part | ft |   |   |   |   |   |
| Held at PDT-101 (19.5 psi) | 45 |   |   |   |   |   |
| Distribution piping | 36 |   |   |   |   |   |
| Pump suction strainer | 5 |   |   |   |   |   |
| Valves and fittings | 7 |   |   |   |   |   |
| Evaporator | 19 |   |   |   |   |   |
| Total | 112 |   |   |   |   |   |

**Sheet: Tower**

| CT-1A and CT-1B |   |   |
|---|---|---|
| Data |   |   |
| Item | Value | Note |
| Make / model | Meridian XF-2412-2 | See performance tables PDF |
| Design | 1,200 gpm, 86/76/68 °F | 600 gpm per cell |
| Fan motors | 2 x 15 hp, VFD, run in parallel | 20% minimum speed |
| Fan input at full speed, both cells, kW | 23.8 | At 60 Hz, measured 2025. Cube of speed below that |
| Tower panel load, kW | 0.6 | In CTF\_KW all the time |
| Basin heaters | 2 x 9 kW | Thermostat 40 °F. Fed from a separate panel, not in the trend |
| Outdoor piping | Heat traced and insulated |   |
| Cold basin volume, gal | 1,150 per cell |   |

**Sheet: Valves and I-O**

| Existing control valves, instruments and spare I/O |   |   |   |   |   |
|---|---|---|---|---|---|
| Control valves |   |   |   |   |   |
| Tag | Service | Size, in. | Action | Power | Fail |
| CV-101 | CH-1 condenser outlet | 8 | Open / closed | 24 VAC | Last |
| CV-102 | CH-2 condenser outlet | 8 | Open / closed | 24 VAC | Last |
| CV-103 | CH-1 evaporator outlet | 8 | Open / closed | 24 VAC | Last |
| CV-104 | CH-2 evaporator outlet | 8 | Open / closed | 24 VAC | Last |
| CV-105 | Tower bypass to basin header | 8 | Open / closed | 24 VAC | Last |
| Instruments |   |   |   |   |   |
| Tag | Measures | Range | Signal |   |   |
| TT-101 | Chilled water supply | 20-120 °F | 4-20 mA |   |   |
| TT-102 | Chilled water return | 20-120 °F | 4-20 mA |   |   |
| TT-103 | Tower water supply, after CWPs | 20-120 °F | 4-20 mA |   |   |
| TT-104 | Condenser water return | 20-120 °F | 4-20 mA |   |   |
| TT-105 | Outdoor dry-bulb | -20-120 °F | 4-20 mA |   |   |
| MT-105 | Outdoor relative humidity | 0-100% | 4-20 mA |   |   |
| FT-101 | Chilled water flow | 0-1,200 gpm | 4-20 mA |   |   |
| PDT-101 | Process header differential | 0-30 psi | 4-20 mA |   |   |
| Spare I/O in plant PLC cabinet CUP-PLC-1 (B. Scott, 8/13/26) |   |   |   |   |   |
| Type | Spare | Note |   |   |   |
| DI | 16 | 24 VDC |   |   |   |
| DO | 12 | Relay, 2 A |   |   |   |
| AI | 8 | 4-20 mA |   |   |   |
| AO | 6 | 4-20 mA or 0-10 VDC |   |   |   |
| Expansion slots | 1 | Takes one 8-point card of any type |   |   |   |

**Sheet: Trend columns**

| Column key for the hourly trend export |   |
|---|---|
| CUP\_hourly\_trend\_Aug2025-Jul2026.csv, hourly averages, hour beginning, Central Standard Time all year |   |
| Column | Meaning |
| OADB\_F / OAWB\_F | Outdoor dry-bulb / wet-bulb at plant station |
| LINES\_RUN | Extrusion lines running |
| CHW\_TONS | Process load from FT-101, TT-101, TT-102 |
| CHW\_GPM | Chilled water flow |
| CHWS\_F / CHWR\_F | Chilled water supply / return |
| LEAD\_CH | Chiller running |
| CH\_KW | Chiller input |
| CWS\_F / CWR\_F | Tower water supply / condenser water return |
| CTF\_KW | Tower fans and tower panel |
| CWP\_KW / CHWP\_KW | Condenser water pump / chilled water pump input |
| STATUS | BAS DOWN = server patch on 3/10/26, 09:00 to 13:00, no data for those five hours |

## CUP\_hourly\_trend\_Aug2025-Jul2026.csv

[Open the file](inputs/CUP_hourly_trend_Aug2025-Jul2026.csv) · CSV table, 725 KB

| TIMESTAMP\_CST | OADB\_F | OAWB\_F | LINES\_RUN | CHW\_TONS | CHW\_GPM | CHWS\_F | CHWR\_F | LEAD\_CH | CH\_KW | CWS\_F | CWR\_F | CTF\_KW | CWP\_KW | CHWP\_KW | STATUS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2025-08-01 00:00 | 71.5 | 62.2 | 5 | 299 | 721 | 54.9 | 64.8 | CH-2 | 122.7 | 72.2 | 78.9 | 9.4 | 21.5 | 15.3 | OK |
| 2025-08-01 01:00 | 70.7 | 62.0 | 5 | 296 | 706 | 54.8 | 64.8 | CH-2 | 123.2 | 72.1 | 78.7 | 8.8 | 21.6 | 14.7 | OK |
| 2025-08-01 02:00 | 69.6 | 61.4 | 5 | 290 | 704 | 55.0 | 64.9 | CH-2 | 122.0 | 71.7 | 78.2 | 7.5 | 21.6 | 14.8 | OK |
| 2025-08-01 03:00 | 68.8 | 60.9 | 5 | 285 | 695 | 55.3 | 65.1 | CH-2 | 117.7 | 71.7 | 78.1 | 6.5 | 21.4 | 14.4 | OK |
| 2025-08-01 04:00 | 68.2 | 60.0 | 5 | 283 | 688 | 55.3 | 65.1 | CH-2 | 122.1 | 72.1 | 78.5 | 5.4 | 21.4 | 14.0 | OK |
| 2025-08-01 05:00 | 69.3 | 60.6 | 5 | 278 | 695 | 55.1 | 64.7 | CH-2 | 119.4 | 72.6 | 78.9 | 5.8 | 21.4 | 14.2 | OK |
| 2025-08-01 06:00 | 70.7 | 60.9 | 5 | 280 | 704 | 55.2 | 64.8 | CH-2 | 119.7 | 72.7 | 79.0 | 6.3 | 21.2 | 14.5 | OK |
| 2025-08-01 07:00 | 72.9 | 61.7 | 5 | 284 | 697 | 55.1 | 64.9 | CH-2 | 120.6 | 72.6 | 79.0 | 7.6 | 21.3 | 14.5 | OK |
| 2025-08-01 08:00 | 75.7 | 63.3 | 5 | 289 | 732 | 54.9 | 64.4 | CH-2 | 122.2 | 72.2 | 78.6 | 11.3 | 21.2 | 15.8 | OK |
| 2025-08-01 09:00 | 80.9 | 64.9 | 2 | 155 | 480 | 54.7 | 62.5 | CH-2 | 76.9 | 72.4 | 75.9 | 4.1 | 21.4 | 7.5 | OK |
| 2025-08-01 10:00 | 81.3 | 63.7 | 2 | 160 | 480 | 54.5 | 62.5 | CH-2 | 77.9 | 72.4 | 76.0 | 3.2 | 21.5 | 7.5 | OK |
| 2025-08-01 11:00 | 85.5 | 65.3 | 2 | 155 | 480 | 54.9 | 62.7 | CH-2 | 74.8 | 72.3 | 75.8 | 4.7 | 21.3 | 7.6 | OK |
| 2025-08-01 12:00 | 86.9 | 65.7 | 2 | 173 | 480 | 55.0 | 63.6 | CH-2 | 80.2 | 72.2 | 76.1 | 6.9 | 21.6 | 7.5 | OK |
| 2025-08-01 13:00 | 89.2 | 66.6 | 2 | 174 | 480 | 54.7 | 63.5 | CH-2 | 80.1 | 71.8 | 75.7 | 9.9 | 21.4 | 7.5 | OK |
| 2025-08-01 14:00 | 90.7 | 66.9 | 2 | 173 | 480 | 55.2 | 63.8 | CH-2 | 79.9 | 71.6 | 75.5 | 11.0 | 21.4 | 7.6 | OK |
| 2025-08-01 15:00 | 91.8 | 67.4 | 2 | 173 | 480 | 55.4 | 64.0 | CH-2 | 80.5 | 71.7 | 75.6 | 13.9 | 21.6 | 7.7 | OK |
| 2025-08-01 16:00 | 91.0 | 67.5 | 2 | 172 | 480 | 55.2 | 63.8 | CH-2 | 80.6 | 71.9 | 75.7 | 14.4 | 21.5 | 7.6 | OK |
| 2025-08-01 17:00 | 89.1 | 65.7 | 2 | 174 | 480 | 55.3 | 64.0 | CH-2 | 78.4 | 71.6 | 75.5 | 7.1 | 21.4 | 7.6 | OK |
| 2025-08-01 18:00 | 88.4 | 66.4 | 2 | 168 | 480 | 55.0 | 63.4 | CH-2 | 81.1 | 72.3 | 76.1 | 8.4 | 21.5 | 7.4 | OK |
| 2025-08-01 19:00 | 86.0 | 66.5 | 2 | 169 | 480 | 55.3 | 63.7 | CH-2 | 79.9 | 71.4 | 75.2 | 8.9 | 21.4 | 7.7 | OK |
| 2025-08-01 20:00 | 82.2 | 65.3 | 2 | 164 | 480 | 55.1 | 63.3 | CH-2 | 77.3 | 72.1 | 75.8 | 5.3 | 21.6 | 7.5 | OK |
| 2025-08-01 21:00 | 81.0 | 65.2 | 2 | 170 | 480 | 55.0 | 63.5 | CH-2 | 80.6 | 72.4 | 76.3 | 5.6 | 21.5 | 7.6 | OK |
| 2025-08-01 22:00 | 78.7 | 65.0 | 2 | 168 | 480 | 54.8 | 63.2 | CH-2 | 82.2 | 72.1 | 75.9 | 5.1 | 21.4 | 7.6 | OK |
| 2025-08-01 23:00 | 77.3 | 64.3 | 2 | 166 | 480 | 54.8 | 63.1 | CH-2 | 79.4 | 72.2 | 76.0 | 4.0 | 21.3 | 7.3 | OK |
| 2025-08-02 00:00 | 74.6 | 62.9 | 2 | 166 | 480 | 55.1 | 63.4 | CH-2 | 77.8 | 72.1 | 75.8 | 2.9 | 21.2 | 7.5 | OK |
| 2025-08-02 01:00 | 74.1 | 62.7 | 2 | 164 | 480 | 55.1 | 63.3 | CH-2 | 77.5 | 71.7 | 75.4 | 2.7 | 21.6 | 7.5 | OK |
| 2025-08-02 02:00 | 72.3 | 62.1 | 2 | 157 | 480 | 55.0 | 62.9 | CH-2 | 74.0 | 72.0 | 75.6 | 2.2 | 21.4 | 7.7 | OK |
| 2025-08-02 03:00 | 73.9 | 63.5 | 2 | 156 | 480 | 55.4 | 63.2 | CH-2 | 75.4 | 72.0 | 75.5 | 2.9 | 21.3 | 7.4 | OK |
| 2025-08-02 04:00 | 75.7 | 64.4 | 2 | 158 | 480 | 55.4 | 63.2 | CH-2 | 75.2 | 71.6 | 75.2 | 3.8 | 21.5 | 7.6 | OK |
| 2025-08-02 05:00 | 76.3 | 64.3 | 2 | 165 | 480 | 55.3 | 63.5 | CH-2 | 78.9 | 72.5 | 76.2 | 4.0 | 21.2 | 7.5 | OK |
| 2025-08-02 06:00 | 76.8 | 64.2 | 2 | 157 | 480 | 55.1 | 63.0 | CH-2 | 76.1 | 72.2 | 75.8 | 3.5 | 21.5 | 7.7 | OK |
| 2025-08-02 07:00 | 76.9 | 64.2 | 2 | 161 | 480 | 55.1 | 63.1 | CH-2 | 77.5 | 72.0 | 75.6 | 3.7 | 21.3 | 7.6 | OK |
| 2025-08-02 08:00 | 79.3 | 65.3 | 2 | 160 | 480 | 54.7 | 62.7 | CH-2 | 75.6 | 71.9 | 75.5 | 5.0 | 21.3 | 7.5 | OK |
| 2025-08-02 09:00 | 80.4 | 65.6 | 2 | 161 | 480 | 54.9 | 62.9 | CH-2 | 77.7 | 72.3 | 76.0 | 5.6 | 21.6 | 7.7 | OK |
| 2025-08-02 10:00 | 81.3 | 65.8 | 2 | 165 | 480 | 55.0 | 63.2 | CH-2 | 79.2 | 72.4 | 76.1 | 6.3 | 21.3 | 7.5 | OK |
| 2025-08-02 11:00 | 83.3 | 65.8 | 2 | 169 | 480 | 54.9 | 63.4 | CH-2 | 79.9 | 71.6 | 75.5 | 6.8 | 21.7 | 7.4 | OK |
| 2025-08-02 12:00 | 86.4 | 66.9 | 2 | 173 | 480 | 54.9 | 63.5 | CH-2 | 79.9 | 72.3 | 76.2 | 11.2 | 21.4 | 7.5 | OK |
| 2025-08-02 13:00 | 88.6 | 68.1 | 2 | 170 | 480 | 55.2 | 63.6 | CH-2 | 81.1 | 72.1 | 75.9 | 19.9 | 21.3 | 7.6 | OK |
| 2025-08-02 14:00 | 89.1 | 67.7 | 2 | 170 | 480 | 54.8 | 63.3 | CH-2 | 80.5 | 72.2 | 76.1 | 15.5 | 21.4 | 7.8 | OK |
| 2025-08-02 15:00 | 90.6 | 68.4 | 2 | 171 | 480 | 55.2 | 63.8 | CH-2 | 81.6 | 72.2 | 76.1 | 23.4 | 21.3 | 7.5 | OK |
| 2025-08-02 16:00 | 91.1 | 68.1 | 2 | 172 | 480 | 54.9 | 63.5 | CH-2 | 82.2 | 72.4 | 76.3 | 19.6 | 21.4 | 7.4 | OK |
| 2025-08-02 17:00 | 90.5 | 67.8 | 2 | 165 | 480 | 54.9 | 63.1 | CH-2 | 79.3 | 71.9 | 75.7 | 15.7 | 21.6 | 7.6 | OK |
| 2025-08-02 18:00 | 89.0 | 67.5 | 2 | 171 | 480 | 54.9 | 63.5 | CH-2 | 79.2 | 72.0 | 75.8 | 14.5 | 21.4 | 7.6 | OK |
| 2025-08-02 19:00 | 88.9 | 67.8 | 2 | 170 | 480 | 54.9 | 63.4 | CH-2 | 79.0 | 71.5 | 75.4 | 16.8 | 21.3 | 7.6 | OK |
| 2025-08-02 20:00 | 85.5 | 66.8 | 3 | 210 | 508 | 55.1 | 65.0 | CH-2 | 91.1 | 72.1 | 76.8 | 16.9 | 21.5 | 8.3 | OK |
| 2025-08-02 21:00 | 80.2 | 64.7 | 3 | 206 | 486 | 54.7 | 64.8 | CH-2 | 89.1 | 72.8 | 77.4 | 7.5 | 21.6 | 7.7 | OK |
| 2025-08-02 22:00 | 78.3 | 64.4 | 3 | 204 | 491 | 54.9 | 64.9 | CH-2 | 87.7 | 72.0 | 76.5 | 6.7 | 21.4 | 8.0 | OK |
| 2025-08-02 23:00 | 76.1 | 63.7 | 3 | 209 | 501 | 54.8 | 64.8 | CH-2 | 92.1 | 72.2 | 76.9 | 5.8 | 21.5 | 8.2 | OK |
| 2025-08-03 00:00 | 70.1 | 61.8 | 3 | 201 | 485 | 55.1 | 65.0 | CH-2 | 88.6 | 71.6 | 76.2 | 3.5 | 21.4 | 7.7 | OK |
| 2025-08-03 01:00 | 68.2 | 61.1 | 3 | 207 | 485 | 54.7 | 64.9 | CH-2 | 87.8 | 71.8 | 76.4 | 3.3 | 21.4 | 7.5 | OK |
| 2025-08-03 02:00 | 64.9 | 59.7 | 3 | 202 | 480 | 54.9 | 65.0 | CH-2 | 88.2 | 71.4 | 76.0 | 2.5 | 21.4 | 7.6 | OK |
| 2025-08-03 03:00 | 65.4 | 60.6 | 3 | 196 | 480 | 55.0 | 64.8 | CH-2 | 86.0 | 72.1 | 76.5 | 2.7 | 21.4 | 7.6 | OK |
| 2025-08-03 04:00 | 64.1 | 60.3 | 3 | 194 | 480 | 55.1 | 64.8 | CH-2 | 87.6 | 72.4 | 76.8 | 2.5 | 21.4 | 7.6 | OK |
| 2025-08-03 05:00 | 69.2 | 62.5 | 3 | 196 | 480 | 54.6 | 64.4 | CH-2 | 84.5 | 71.9 | 76.3 | 3.8 | 21.7 | 7.7 | OK |
| 2025-08-03 06:00 | 70.5 | 62.8 | 3 | 197 | 480 | 55.0 | 64.8 | CH-2 | 84.2 | 72.0 | 76.4 | 4.1 | 21.4 | 7.6 | OK |
| 2025-08-03 07:00 | 74.3 | 64.5 | 3 | 197 | 480 | 54.8 | 64.7 | CH-2 | 86.8 | 72.3 | 76.7 | 6.4 | 21.5 | 7.4 | OK |
| 2025-08-03 08:00 | 76.0 | 64.7 | 3 | 199 | 480 | 54.6 | 64.5 | CH-2 | 88.4 | 72.3 | 76.8 | 6.9 | 21.4 | 7.4 | OK |
| 2025-08-03 09:00 | 81.7 | 66.5 | 3 | 197 | 480 | 55.1 | 65.0 | CH-2 | 87.3 | 72.2 | 76.6 | 12.5 | 21.3 | 7.4 | OK |
| 2025-08-03 10:00 | 86.5 | 68.4 | 3 | 203 | 485 | 54.8 | 64.8 | CH-2 | 88.9 | 72.5 | 77.0 | 24.4 | 21.4 | 7.7 | OK |

… (8,701 more rows in the original file)

## ES-M-07\_process\_cooling\_water.docx

[Open the file](inputs/ES-M-07_process_cooling_water.docx) · Word document, 38 KB

#### ES-M-07 Process Cooling Water Systems

Owner: Plant Engineering (G. Moore). Applies to new work and changes to chilled water and tower water systems at the Hereford plant.

##### 1. Process conditions

1.1 Chilled water leaves the central plant at 55 °F. Extrusion accepts plus or minus 2 °F for up to 10 minutes during equipment changes and plus or minus 1 °F otherwise.

1.2 Chilled water carries PVC fines. Tower water is open and treated. The two streams shall not mix.

1.3 Loss of control power or of any control signal shall leave the plant able to cool with a chiller.

##### 2. Piping

2.1 Carbon steel, Schedule 40, for 2-1/2 in. and up. Grooved or flanged.

2.2 For 8 in. and larger: water velocity no more than 8 ft/s and friction no more than 4 ft per 100 ft at design flow.

2.3 Insulate chilled water piping, and tower water piping that can run below 60 °F, with 1-1/2 in. closed-cell.

##### 3. Pumps

3.1 With any new equipment in circuit, total head shall be at least 5% below the 60 Hz curve of the installed pump at the design flow.

3.2 Brake horsepower shall not exceed motor nameplate at the design point.

3.3 One pump of each service shall remain as standby.

##### 4. Heat exchangers

4.1 Plate exchangers: 316 stainless plates, 150 psig, on a 4 in. housekeeping pad.

4.2 Provide a strainer ahead of each inlet. Allow 5 ft of head for each strainer in dirty condition.

4.3 Provide manual isolation, thermometer and pressure gauge at each of the four connections, a vent, a drain, and a differential pressure transmitter across the tower water side.

4.4 Clear space: 3 ft on one side for plate removal, 2 ft on the other side and 2 ft at the movable end. The connection end needs 3 ft.

##### 5. Control valves and instruments

5.1 Butterfly valves, 24 VAC actuators, position feedback at both ends of travel. Modulating duty uses 0-10 VDC.

5.2 New tags continue the existing number series for each letter code. Exchangers are HX-101 and up.

5.3 Valves that put new equipment in circuit fail to the position that restores chiller cooling.

5.4 No more than six changes of operating mode in 24 hours. Minimum 30 minutes in a mode, except on high supply temperature or equipment failure.

5.5 Tower water supply setpoint shall not go below 42 °F.

##### 6. Drawings and calculations

6.1 Sheets are 11 x 17 in. with the plant title block. Show revision, date and status. Design review issues are marked NOT FOR CONSTRUCTION.

6.2 Diagrams show pipe size, flow direction, valve and instrument tags. New work is drawn heavier than existing work.

6.3 Control sheets carry the sequence of operation, setpoints, alarms, and a points list with I/O type.

6.4 Energy calculations use the last 12 months of plant trend as the baseline. Count added fan and pump energy against the savings. Use the current energy charge with no demand credit: \$0.0516 per kWh for 2026.

## M-601\_CHW\_flow\_diagram\_existing.dxf

[Open the file](inputs/M-601_CHW_flow_diagram_existing.dxf) · CAD drawing (DXF), 101 KB

```
Drawing with 264 objects on the layers 0, Defpoints, M-EQPM, M-CWS, M-CWR, M-CHWS, M-CHWR, M-VALV, M-INST, M-TEXT, M-TIE, G-TTLB, G-THIN
Text in the drawing:
CT-1A
600 GPM, 15 HP
VFD FAN
CT-1B
600 GPM, 15 HP
VFD FAN
10" CWR
10" CWS
CWP-1
1200 GPM, 40 HP, VFD
CWP-2
1200 GPM, 40 HP, VFD (STBY)
10" CWS
M
CV-101
CH-1
CONDENSER
EVAPORATOR
1200 GPM, 18 FT
960 GPM, 19 FT
400 TON SCREW, R-134A
M
CV-103
M
CV-102
CH-2
CONDENSER
EVAPORATOR
1200 GPM, 18 FT
960 GPM, 19 FT
400 TON SCREW, R-134A
M
CV-104
8" CHWS 55%%dF
PROCESS LOADS
EXTRUSION LINES 1-8: VACUUM / SPRAY
TANKS, GEARBOX AND BARREL COOLERS
INJECTION MOLDING (FITTINGS), 6 PRESSES
RESIN BLENDER COOLERS, AIR COMP.
AFTERCOOLERS
DP SETPOINT 19.5 PSI AT PDT-101
8" CHWR 65%%dF
8" CHWR
CHWP-1
960 GPM, 50 HP, VFD
CHWP-2
960 GPM, 50 HP, VFD (STBY)
ET-101
M
CV-105
8" TOWER BYPASS
TT
103
TT
104
TT
101
TT
102
FT
101
PDT
101
TT
105
MT
105
OUTDOOR AIR STATION, NORTH WALL (DB / RH, WB CALCULATED IN BAS)
TP-3
TP-4
TP-1
TP-2
LEGEND
CONDENSER WATER SUPPLY (CWS)
CONDENSER WATER RETURN (CWR)
CHILLED WATER SUPPLY (CHWS)
CHILLED WATER RETURN (CHWR)
M
MOTORIZED BUTTERFLY VALVE, 2-POSITION, 24 VAC
MANUAL BUTTERFLY VALVE (NORMALLY OPEN)
TIE-IN LOCATION, SEE 8/13/26 WALKDOWN
LINES CROSSING WITHOUT A DOT OR TIE-IN DO NOT CONNECT
NOTES
1. ONE CHILLER, ONE CWP AND ONE CHWP RUN; SECOND UNIT OF EACH IS STANDBY. LEAD ROTATES EVERY TWO WEEKS.
2. CONDENSER WATER FLOW IS CONSTANT AT 1200 GPM OVER BOTH TOWER CELLS WHENEVER A CHILLER RUNS.
3. TOWER FANS MODULATE IN PARALLEL TO HOLD 72%%dF AT TT-103. CV-105 OPENS ON COLD START ONLY.
4. CHILLED WATER FLOW VARIES, 480 GPM MINIMUM, ON PDT-101.
5. CV-101 THRU CV-104 OPEN WITH THE RESPECTIVE CHILLER. ALL CONTROL VALVES FAIL IN LAST POSITION.
6. DIAGRAM ONLY. NOT TO SCALE.
TIERRA BLANCA PIPE & IRRIGATION CO.
PLANT ENGINEERING   HEREFORD, TEXAS
CENTRAL UTILITY PLANT, PROCESS CHILLED WATER
FLOW DIAGRAM, EXISTING CONDITIONS
DRAWN: N. PRUITT
CHECKED: G. MOORE
DATE: 03/12/2024
SCALE: NONE
REV 2  FIELD VERIFIED 08/14/2026, TIE-INS ADDED
M-601
```

## M-601\_CHW\_flow\_diagram\_existing.pdf

[Open the file](inputs/M-601_CHW_flow_diagram_existing.pdf) · PDF, 275 KB

1 drawn or scanned page (275 KB).

## OTE\_quote\_26-0817\_plate\_exchanger\_selections.pdf

[Open the file](inputs/OTE_quote_26-0817_plate_exchanger_selections.pdf) · PDF, 4 KB

```
Ogallala Thermal Equipment
Manufacturers' representatives  |  2210 Avenue Q, Lubbock, Texas  |  806-555-0142
Quotation 26-0817   August 12, 2026   Valid 60 days
To: Tierra Blanca Pipe & Irrigation Co., Hereford, Texas. Attn: Brandon Ortega, Utilities
Re: Gasketed plate heat exchanger, tower water to process chilled water
Three selections at the conditions you gave me. All are single pass, counterflow, with all four connections on the
fixed frame. Dimensions are the overall frame, carrying bar included.
Selection A
Selection B
Selection C
Model
GX-85-97
GX-85-143
GX-85H-205
Duty, MBH (tons)
4,320 (360)
4,320 (360)
4,320 (360)
Hot side: process chilled water, gpm
864
864
864
Hot side in / out, °F
65.0 / 55.0
65.0 / 55.0
65.0 / 55.0
Cold side: tower water, gpm
1,200
1,200
1,200
Cold side in / out, °F
50.0 / 57.2
52.0 / 59.2
53.0 / 60.2
LMTD, °F
6.30
4.25
3.20
UA in service, Btu/h-°F
686,000
1,017,000
1,351,000
Pressure drop, hot side, psi
1.9
2.9
5.0
Pressure drop, cold side, psi
3.4
5.2
9.1
Plates / effective area, sq ft
97 / 840
143 / 1,247
205 / 1,795
Plate material / gasket
316 SS / NBR
316 SS / NBR
316 SS / NBR
Design pressure / temperature
150 psig / 200 °F
150 psig / 200 °F
150 psig / 200 °F
Connections
8 in. 150# studded port
8 in. 150# studded port
8 in. 150# studded port
Length x width x height, in.
68 x 30 x 82
88 x 30 x 82
118 x 30 x 82
Weight dry / flooded, lb
3,650 / 4,480
4,420 / 5,640
5,510 / 7,250
Net price, FOB jobsite
$31,400
$41,900
$58,700
Lead time after release, weeks
10
10
14
Notes
1. Ratings are guaranteed at the conditions shown and include 10% excess surface over clean.
2. UA may be held constant for estimating at flows between 50% and 100% of those shown. For pressure drop at
other flows use the 1.8 power of the flow ratio.
3. Minimum flow 300 gpm per side.
4. Strain both streams to 1/16 in. or finer. Strainers, isolation valves and insulation are by others.
5. Frames accept added plates: A to 120, B to 170, C is full. Ratings with added plates on request.
6. Freight included. Taxes and setting are not.
Michael Gutierrez
Ogallala Thermal Equipment
```

## walkdown\_notes\_2026-08-13.txt

[Open the file](inputs/walkdown_notes_2026-08-13.txt) · text, 2 KB

```
CUP WALKDOWN - ECONOMIZER EXCHANGER
Thu 8/13/26   B. Ortega, B. Scott, N. Pruitt

LOCATION
- Open floor between CHWP-2 and the east wall, where the old air dryer sat.
- Clear floor 14'-0" N-S x 7'-6" E-W. Flat slab, 8" thick, no trench.
- Underside of cable tray 9'-0" above floor.
- East wall side is the 2 ft side. Frame runs N-S.

TIE-INS (marked on M-601)
TP-1, TP-2  8" CHWR, between the CHWP discharge header and the chiller
            branches. 5 ft of straight pipe between them, so there's room
            for a valve in the main.
TP-3, TP-4  10" CWS, between TT-103 and the chiller branches.
            6 ft straight between them.
All four can be cut in during the Thanksgiving shutdown,
Wed evening 11/25 to Fri morning 11/27.

ROUTE (measured, total supply plus return)
Process side: 74 ft of new pipe. 8 long-radius 90s. 2 tees at the main,
              branch flow.
Tower side:   92 ft of new pipe. 8 long-radius 90s. 2 tees at the main,
              branch flow.
Count isolation and control valves from your diagram.
Either 8" or 10" will fit the hanger route.

CONDENSERS
- 8" stubs with blind flanges already on the CWS and CWR headers, 4 ft
  apart, north of CH-1. Good spot for a bypass around both condensers if
  you need one.

ELECTRICAL / CONTROLS
- MCC-4 has no open buckets. Nothing new at 480 V.
- 24 VAC valve power: 500 VA spare in CUP-PLC-1.
- Spare I/O is listed in the equipment data workbook.
- Chiller panel analog outputs (AO-3) land about 20 ft from the PLC.

OTHER
- 6 lines up is the most we run at one time, resin system limit. 352 tons
  was the highest cold-weather hour in the trend.
- Holiday shutdowns drop load to 60-90 tons. One chiller carries it on
  hot gas at the low end. Free cooling would suit those days fine.
```
