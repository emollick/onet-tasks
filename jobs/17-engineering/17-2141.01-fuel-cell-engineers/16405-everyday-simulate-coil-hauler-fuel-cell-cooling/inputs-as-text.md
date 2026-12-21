# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SPM-80-ICD-004\_RevC.pdf

[Open the file](inputs/SPM-80-ICD-004_RevC.pdf) · PDF, 49 KB

```
--- page 1 of 3 ---
SPM-80-ICD-004 Rev C   Stanwix Power Modules, Inc., Pittsburgh, PA   Released to: Turtle Creek Tractor Co.
Page 1 of 3
Stanwix Power Modules, Inc.
SPM-80 Fuel Cell Power Module
Interface Control Document: Thermal and Electrical
Document
Revision
Date
Prepared
Approved
SPM-80-ICD-004
C
14 May 2026
Mei Day, Systems
Roy Lee, Chief Engineer
Rev
Date
Change
A
03 Sep 2025
First issue
B
22 Jan 2026
EOL column added to Table 2
C
14 May 2026
Derate start moved from 82 °C to 80 °C. Pump map updated for the 24 V pump
1. Ratings
Table 1. Module ratings.
Item
Value
Rated net power, BOL and EOL
80 kW at the DC/DC output terminals
Minimum running net power
8 kW
Net power ramp
up to 10 kW/s up, 25 kW/s down
Stack
400 cells in series, 280 cm² active area, PEM
Heat to HT coolant at 80 kW net
82 kW BOL, 99 kW EOL
Intake air for rated performance
−10 to 45 °C, up to 600 m elevation
EOL
20,000 operating hours on the Stanwix standard durability cycle
2. High-temperature (HT) coolant circuit
The HT pump, stack and charge air cooler sit inside the module. The installer supplies the thermostat valve,
core, fans and hoses. The DC/DC converter, compressor motor and other auxiliaries are on the separate
low-temperature (LT) circuit and put no heat into the HT coolant.
Item
Value
Coolant
50/50 ethylene glycol/water by volume, under 5 µS/cm
Properties to use, 60 to 85 °C
density 1.04 kg/L, specific heat 3.53 kJ/(kg·K)
Pump flow
set by stack current, Table 2. Holds for external pressure drop up to 45 kPa at
200 L/min
Normal stack outlet temperature
65 to 80 °C
Rise across the stack
10 °C maximum
Coolant inside the module
4.0 L
Stack and charge air cooler thermal mass,
dry
78 kJ/K
The stack and the coolant inside it run within 1 °C of the stack outlet temperature and may be taken as one
mass for system work.

--- page 2 of 3 ---
SPM-80-ICD-004 Rev C   Stanwix Power Modules, Inc., Pittsburgh, PA   Released to: Turtle Creek Tractor Co.
Page 2 of 3
3. Stack and auxiliary performance
Table 2. Values at normal operating temperature. Interpolate linearly on current.
Stack current,
A
Mean cell voltage
BOL, mV
Mean cell voltage
EOL, mV
Compressor
power, kW
Other
auxiliaries, kW
HT pump flow,
L/min
0
935
915
0.4
0.6
60
20
816
805
0.4
0.6
60
40
791
778
0.5
0.6
60
80
762
746
0.8
0.7
75
120
741
721
1.3
0.7
90
160
723
701
2.0
0.8
105
200
707
681
2.8
0.8
120
240
691
663
3.8
0.9
135
280
676
645
4.9
1.0
150
320
662
628
6.2
1.1
165
360
647
610
7.7
1.2
180
400
632
592
9.4
1.3
190
440
617
574
11.3
1.4
200
480
601
554
13.4
1.5
200
Auxiliaries are fed from the stack bus. The DC/DC converter is 97.5 % efficient at all loads:
P_net = 0.975 × (P_stack − P_compressor − P_other)
4. Heat to the HT coolant
Stack heat is on the lower heating value basis, 1.253 V per cell. The HT coolant takes 93 % of it. The rest leaves
with the exhaust and from the case. The charge air cooler adds 65 % of compressor power.
Q_HT = 0.93 × I × 400 × (1.253 − V_cell) / 1000 + 0.65 × P_compressor [kW, A, V]

--- page 3 of 3 ---
SPM-80-ICD-004 Rev C   Stanwix Power Modules, Inc., Pittsburgh, PA   Released to: Turtle Creek Tractor Co.
Page 3 of 3
5. Over-temperature derate
The module controller limits net power on stack outlet coolant temperature, after a first-order filter with a 5 s
time constant.
Filtered stack outlet temperature
Net power limit
80 °C and below
80 kW (100 %)
80 to 86 °C
linear from 100 % to 40 % of rated (80 to 32 kW)
86 to 90 °C
32 kW
90 °C
shutdown, manual reset
The limit moves back up the same line as the stack cools. There is no hysteresis and no hold time. Delivered
power is the lower of the request and the limit.
6. Thermal signals on module CAN (J1939, 250 kbit/s)
Signal
Unit
Rate
Note
Stack outlet coolant temperature
°C
10 Hz
unfiltered
Stack inlet coolant temperature
°C
10 Hz
Stack current
A
10 Hz
Stack voltage
V
10 Hz
whole stack
Net power
kW
10 Hz
DC/DC output
Net power limit
kW
10 Hz
section 5
HT pump flow
L/min
1 Hz
from pump speed and current, not metered
7. Installation check
Stanwix asks for a thermal check of each new vehicle installation over the customer duty cycle, at the hottest
service ambient, with both the BOL and EOL columns of Table 2, before the cooling package is released.
```

## TC85-003\_loadbank\_2026-11-05.csv

[Open the file](inputs/TC85-003_loadbank_2026-11-05.csv) · CSV table, 265 KB

| # TC85 unit 003 | SPM-80 s/n 0117 (38 h on stack). Load bank | shop bay 2 | 05-Nov-2026. Core fitted: RC-2204. R. Freeman |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| # Fans on auto except 70 pct manual where fan\_mode = MAN. Load bank breaker tripped at 14:15 | reset and went back to 80 kW |   |   |   |   |   |   |   |   |   |   |   |   |
| # CAN logger dropped 6 rows at 13:58:43. T\_air\_core = average of 4 thermocouples on the core face |   |   |   |   |   |   |   |   |   |   |   |   |   |
| time\_s | clock | mode | net\_kW | stack\_A | stack\_V | pump\_Lpm | fan\_mode | fan\_pct | T\_stk\_out\_C | T\_stk\_in\_C | T\_core\_out\_C | T\_air\_core\_C | T\_bay\_C |
| 0 | 13:40:00 | RUN | 11.9 | 43.1 | 316.4 | 61 | AUTO | 0 | 22.1 | 21.5 | 21.9 | 21.9 | 21.9 |
| 1 | 13:40:01 | RUN | 16.4 | 57.6 | 311.1 | 66 | AUTO | 0 | 21.9 | 21.6 | 21.8 | 21.9 | 22.4 |
| 2 | 13:40:02 | RUN | 20.0 | 72.1 | 307.7 | 72 | AUTO | 0 | 22.1 | 21.8 | 21.8 | 22.0 | 21.9 |
| 3 | 13:40:03 | RUN | 19.9 | 71.2 | 306.7 | 72 | AUTO | 0 | 22.1 | 21.9 | 21.8 | 22.2 | 22.0 |
| 4 | 13:40:04 | RUN | 20.0 | 71.9 | 307.0 | 72 | AUTO | 0 | 22.3 | 22.0 | 21.9 | 22.1 | 22.0 |
| 5 | 13:40:05 | RUN | 19.9 | 71.6 | 308.2 | 72 | AUTO | 0 | 22.5 | 22.1 | 21.8 | 22.2 | 22.1 |
| 6 | 13:40:06 | RUN | 19.8 | 71.6 | 307.6 | 72 | AUTO | 0 | 22.5 | 21.8 | 21.9 | 22.4 | 22.0 |
| 7 | 13:40:07 | RUN | 19.8 | 71.8 | 306.8 | 72 | AUTO | 0 | 22.8 | 21.6 | 21.9 | 22.2 | 21.8 |
| 8 | 13:40:08 | RUN | 20.2 | 71.6 | 306.7 | 72 | AUTO | 0 | 22.9 | 22.1 | 21.7 | 22.3 | 22.0 |
| 9 | 13:40:09 | RUN | 20.1 | 70.5 | 307.3 | 72 | AUTO | 0 | 23.0 | 22.2 | 21.9 | 22.5 | 22.2 |
| 10 | 13:40:10 | RUN | 20.0 | 70.3 | 307.5 | 72 | AUTO | 0 | 23.1 | 22.0 | 21.9 | 22.6 | 22.0 |
| 11 | 13:40:11 | RUN | 19.9 | 71.5 | 307.6 | 72 | AUTO | 0 | 23.2 | 22.2 | 21.5 | 22.6 | 22.1 |
| 12 | 13:40:12 | RUN | 20.3 | 71.4 | 307.2 | 72 | AUTO | 0 | 23.2 | 22.3 | 21.7 | 22.7 | 21.8 |
| 13 | 13:40:13 | RUN | 20.0 | 72.0 | 306.9 | 72 | AUTO | 0 | 23.4 | 22.4 | 21.9 | 22.4 | 22.0 |
| 14 | 13:40:14 | RUN | 20.0 | 72.3 | 307.3 | 72 | AUTO | 0 | 23.7 | 22.4 | 22.0 | 22.6 | 22.1 |
| 15 | 13:40:15 | RUN | 20.0 | 71.3 | 307.6 | 72 | AUTO | 0 | 23.7 | 22.7 | 21.8 | 22.7 | 21.8 |
| 16 | 13:40:16 | RUN | 20.0 | 71.5 | 306.9 | 72 | AUTO | 0 | 24.1 | 22.7 | 21.9 | 22.9 | 22.1 |
| 17 | 13:40:17 | RUN | 19.9 | 72.3 | 308.0 | 72 | AUTO | 0 | 23.9 | 22.7 | 21.7 | 23.0 | 21.9 |
| 18 | 13:40:18 | RUN | 19.7 | 71.1 | 307.0 | 72 | AUTO | 0 | 24.0 | 22.8 | 21.8 | 23.0 | 21.9 |
| 19 | 13:40:19 | RUN | 19.7 | 72.5 | 307.3 | 72 | AUTO | 0 | 24.0 | 23.0 | 21.9 | 23.0 | 22.1 |
| 20 | 13:40:20 | RUN | 20.1 | 71.8 | 307.7 | 72 | AUTO | 0 | 24.3 | 23.1 | 21.8 | 23.1 | 22.0 |
| 21 | 13:40:21 | RUN | 20.0 | 71.7 | 307.5 | 72 | AUTO | 0 | 24.4 | 23.2 | 21.9 | 23.1 | 22.4 |
| 22 | 13:40:22 | RUN | 20.0 | 72.0 | 307.5 | 72 | AUTO | 0 | 24.7 | 23.5 | 21.6 | 23.1 | 22.0 |
| 23 | 13:40:23 | RUN | 20.1 | 71.5 | 307.8 | 72 | AUTO | 0 | 24.6 | 23.2 | 21.9 | 23.3 | 21.9 |
| 24 | 13:40:24 | RUN | 19.9 | 72.3 | 307.1 | 72 | AUTO | 0 | 24.5 | 23.4 | 21.8 | 23.3 | 22.3 |
| 25 | 13:40:25 | RUN | 19.9 | 71.4 | 307.5 | 72 | AUTO | 0 | 24.7 | 23.7 | 21.8 | 23.4 | 22.2 |
| 26 | 13:40:26 | RUN | 20.2 | 71.9 | 306.6 | 72 | AUTO | 0 | 25.0 | 23.6 | 21.8 | 23.2 | 22.2 |
| 27 | 13:40:27 | RUN | 20.0 | 71.3 | 307.0 | 72 | AUTO | 0 | 25.0 | 23.8 | 21.7 | 23.4 | 22.0 |
| 28 | 13:40:28 | RUN | 20.0 | 72.2 | 306.8 | 72 | AUTO | 0 | 24.9 | 24.0 | 22.1 | 23.3 | 22.0 |
| 29 | 13:40:29 | RUN | 20.2 | 71.1 | 307.0 | 72 | AUTO | 0 | 24.9 | 23.9 | 21.9 | 23.5 | 22.1 |
| 30 | 13:40:30 | RUN | 20.0 | 72.3 | 307.4 | 72 | AUTO | 0 | 25.2 | 24.2 | 21.8 | 23.3 | 22.0 |
| 31 | 13:40:31 | RUN | 19.8 | 72.1 | 306.9 | 72 | AUTO | 0 | 25.3 | 24.2 | 21.7 | 23.4 | 22.0 |
| 32 | 13:40:32 | RUN | 20.1 | 71.8 | 306.8 | 72 | AUTO | 0 | 25.4 | 24.3 | 21.8 | 23.6 | 22.2 |
| 33 | 13:40:33 | RUN | 20.0 | 72.1 | 307.7 | 72 | AUTO | 0 | 25.6 | 24.2 | 21.9 | 23.5 | 22.1 |
| 34 | 13:40:34 | RUN | 19.7 | 72.2 | 307.0 | 72 | AUTO | 0 | 25.6 | 24.7 | 21.9 | 23.6 | 22.3 |
| 35 | 13:40:35 | RUN | 19.9 | 71.4 | 307.6 | 72 | AUTO | 0 | 25.6 | 24.6 | 21.9 | 23.6 | 22.3 |
| 36 | 13:40:36 | RUN | 19.9 | 71.6 | 307.3 | 72 | AUTO | 0 | 25.8 | 25.0 | 21.8 | 23.7 | 22.1 |
| 37 | 13:40:37 | RUN | 19.9 | 71.9 | 307.6 | 72 | AUTO | 0 | 25.9 | 24.7 | 21.8 | 23.7 | 22.3 |
| 38 | 13:40:38 | RUN | 20.1 | 71.5 | 306.9 | 72 | AUTO | 0 | 25.8 | 25.0 | 21.7 | 23.7 | 22.0 |
| 39 | 13:40:39 | RUN | 20.1 | 70.4 | 307.6 | 72 | AUTO | 0 | 25.9 | 25.0 | 21.9 | 23.8 | 22.2 |
| 40 | 13:40:40 | RUN | 20.0 | 70.8 | 307.2 | 72 | AUTO | 0 | 26.3 | 25.1 | 21.8 | 23.8 | 21.9 |
| 41 | 13:40:41 | RUN | 20.3 | 72.3 | 307.7 | 72 | AUTO | 0 | 26.3 | 25.0 | 21.9 | 23.9 | 22.2 |
| 42 | 13:40:42 | RUN | 19.9 | 71.8 | 307.6 | 72 | AUTO | 0 | 26.3 | 25.2 | 21.8 | 23.9 | 22.1 |
| 43 | 13:40:43 | RUN | 20.0 | 72.0 | 307.2 | 72 | AUTO | 0 | 26.4 | 25.3 | 21.8 | 23.9 | 22.1 |
| 44 | 13:40:44 | RUN | 20.1 | 70.7 | 307.0 | 72 | AUTO | 0 | 26.2 | 25.4 | 21.7 | 24.1 | 22.3 |
| 45 | 13:40:45 | RUN | 20.2 | 71.4 | 307.8 | 72 | AUTO | 0 | 26.4 | 25.6 | 21.8 | 23.9 | 22.2 |
| 46 | 13:40:46 | RUN | 20.1 | 71.8 | 307.0 | 72 | AUTO | 0 | 26.6 | 25.4 | 21.8 | 24.1 | 22.1 |
| 47 | 13:40:47 | RUN | 20.1 | 71.9 | 307.4 | 72 | AUTO | 0 | 26.6 | 25.8 | 21.9 | 24.0 | 22.0 |
| 48 | 13:40:48 | RUN | 19.9 | 71.9 | 307.9 | 72 | AUTO | 0 | 26.9 | 25.8 | 22.0 | 24.2 | 22.0 |
| 49 | 13:40:49 | RUN | 19.9 | 71.8 | 307.1 | 72 | AUTO | 0 | 26.9 | 25.9 | 22.1 | 24.2 | 22.1 |
| 50 | 13:40:50 | RUN | 20.0 | 71.5 | 307.5 | 72 | AUTO | 0 | 27.1 | 26.0 | 22.1 | 24.2 | 22.2 |
| 51 | 13:40:51 | RUN | 20.1 | 71.8 | 307.2 | 72 | AUTO | 0 | 27.2 | 26.2 | 21.7 | 24.5 | 22.1 |
| 52 | 13:40:52 | RUN | 20.1 | 71.6 | 307.0 | 72 | AUTO | 0 | 27.3 | 26.1 | 21.7 | 24.4 | 22.3 |
| 53 | 13:40:53 | RUN | 19.8 | 71.2 | 306.4 | 72 | AUTO | 0 | 27.5 | 26.5 | 21.9 | 24.3 | 22.2 |
| 54 | 13:40:54 | RUN | 20.1 | 72.2 | 307.3 | 72 | AUTO | 0 | 27.5 | 26.4 | 21.9 | 24.5 | 22.2 |
| 55 | 13:40:55 | RUN | 20.0 | 71.1 | 307.2 | 72 | AUTO | 0 | 27.5 | 26.6 | 22.0 | 24.4 | 22.1 |

… (3,724 more rows in the original file)

## TC85-5510\_HT\_loop\_RevB.pdf

[Open the file](inputs/TC85-5510_HT_loop_RevB.pdf) · PDF, 32 KB

```
SPM-80 module (Stanwix)
Stack
Charge air
cooler
P
HT pump
Hot leg, 5.5 L
Thermostat valve
62 to 72 °C
Core RC-2204 (opt. RC-2206)
LT cooler
Ambient air
Cold leg, 7.5 L
Bypass
Sensors and log names
T1
T_stk_out_C
Stack outlet coolant (module CAN)
T2
T_stk_in_C
Module inlet coolant (module CAN)
T3
T_core_out_C
Core outlet coolant
T4
T_air_core_C
Air on core face, 4-point average
Expansion tank and deaeration line not shown. Volumes as in the cooling package workbook.
TURTLE CREEK TRACTOR CO.
TC85 HT coolant loop schematic
DWG TC85-5510   REV B   SHEET 1 OF 1
DRAWN R. TORRES   12-OCT-2026   NTS
TV
FAN
FAN
T1
T2
T3
T4
```

## TC85\_cooling\_package\_rev3.xlsx

[Open the file](inputs/TC85_cooling_package_rev3.xlsx) · Excel workbook, 11 KB

**Sheet: Loop**

| TC85 high-temperature coolant loop |   |   |   |
|---|---|---|---|
| Turtle Creek Tractor Co.   Prepared: R. Torres   Rev 3, 06-Nov-2026   Goes with drawing TC85-5510 |   |   |   |
| Item | Value | Unit | Note |
| Coolant in hot leg, module outlet to thermostat valve and core | 5.5 | L | hoses, deaeration branch |
| Coolant in cold leg, valve return and core outlet to module inlet | 7.5 | L | hoses, swirl pot, filter |
| Coolant in core RC-2204 | 6.2 | L | incl. tanks |
| Coolant in core RC-2206 | 9 | L | incl. tanks |
| Dry mass core RC-2204 | 15.5 | kg | all aluminum |
| Dry mass core RC-2206 | 22 | kg | all aluminum |
| Thermostat valve, start to open | 62 | °C | 3-way mixing valve, linear with temperature |
| Thermostat valve, full open | 72 | °C |   |
| Flow through core at full open | 97 | % | 3 % still leaks through the bypass |
| Thermostat wax lag | 12 | s | first order, element sits in the hot leg flow at the valve |
| External loop pressure drop with RC-2204, 200 L/min | 31 | kPa | measured, valve full open |
| External loop pressure drop with RC-2206, 200 L/min | 36 | kPa | from the core maker |
| Air temperature rise ahead of the core | 5 | °C | LT cooler in front plus recirculation. Use ambient + 5 at all fan speeds |
| Coolant | 50/50 | EG/water | low-conductivity, same as the ICD |
| No ram air. The truck runs under 12 mph and the cooler faces sideways behind the cab. |   |   |   |
| Fans run off truck 24 V and are already inside the module request. Nothing to add for them. |   |   |   |
| Hose and tank metal is small, leave it out. |   |   |   |

**Sheet: RC-2204**

| Core RC-2204 heat rejection, kW |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| 4-row, fitted to units 001 to 004 |   |   |   |   |   |   |   |
| Core maker wind tunnel data at 35 °C inlet temperature difference (coolant in minus air in), 50/50 EG/water. Clean core, uniform air, no shroud. |   |   |   |   |   |   |   |
| Heat rejection is proportional to inlet temperature difference. Air is mass flow. |   |   |   |   |   |   |   |
| Coolant L/min \\ Air kg/s | 0.2 | 0.6 | 1.2 | 2 | 2.8 | 3.6 | 4.4 |
| 20 | 6.8 | 15.6 | 21.5 | 25.7 | 27.9 | 29.4 | 30.4 |
| 50 | 7 | 18.6 | 30 | 39.1 | 44.6 | 49 | 52.4 |
| 100 | 7 | 19.6 | 34.2 | 48 | 57.8 | 65.2 | 70.9 |
| 150 | 7 | 20 | 35.9 | 51.9 | 64.1 | 73.8 | 81.6 |
| 200 | 7 | 20.2 | 36.7 | 54.1 | 67.8 | 79 | 88.3 |

**Sheet: RC-2206**

| Core RC-2206 heat rejection, kW |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| 6-row, optional, same frame and hose connections |   |   |   |   |   |   |   |
| Core maker wind tunnel data at 35 °C inlet temperature difference (coolant in minus air in), 50/50 EG/water. Clean core, uniform air, no shroud. |   |   |   |   |   |   |   |
| Heat rejection is proportional to inlet temperature difference. Air is mass flow. |   |   |   |   |   |   |   |
| Coolant L/min \\ Air kg/s | 0.2 | 0.6 | 1.2 | 2 | 2.8 | 3.6 | 4.4 |
| 20 | 7 | 17.9 | 26 | 31.3 | 33.9 | 35.4 | 36.4 |
| 50 | 7 | 20.3 | 35.5 | 48.4 | 56.4 | 62.3 | 66.9 |
| 100 | 7 | 20.8 | 39.1 | 58.1 | 72.3 | 83.2 | 91.6 |
| 150 | 7 | 20.9 | 40.1 | 61.7 | 79.1 | 93.2 | 104.9 |
| 200 | 7 | 21 | 40.6 | 63.5 | 82.7 | 98.9 | 112.7 |

**Sheet: Fans**

| Fans and fan control |   |   |
|---|---|---|
| 2 x 24 V brushless axial, one command. Air flow measured on the truck with each core and the LT cooler in place, straight-line between points. |   |   |
| Fan command, % | Air flow with RC-2204, kg/s | Air flow with RC-2206, kg/s |
| 0 | 0.2 | 0.2 |
| 25 | 0.9 | 0.84 |
| 40 | 1.49 | 1.4 |
| 60 | 2.31 | 2.17 |
| 80 | 3.12 | 2.92 |
| 100 | 3.9 | 3.65 |
| Control (truck VCU) | Setting |   |
| Signal | Stack outlet coolant temperature from module CAN |   |
| Fans switch on | above 69 °C, at 25 % |   |
| Ramp | linear, 25 % at 69 °C to 100 % at 77 °C |   |
| Fans switch off | below 66 °C. Holds 25 % between 66 and 69 °C on the way down |   |
| Slew limit | 5 % per second, up and down |   |
| Treat the kg/s figures as good for any air temperature from 20 to 50 °C. |   |   |

**Sheet: Cases**

| Hot-day cases |   |   |   |
|---|---|---|---|
| All on TC85\_duty\_cycle\_NuecesBend.csv, full 7200 s, module derate active |   |   |   |
| Case | Core | Module condition (ICD section 3) | Ambient, °C |
| 1 | RC-2204 | BOL | 35 |
| 2 | RC-2204 | BOL | 43 |
| 3 | RC-2204 | EOL | 35 |
| 4 | RC-2204 | EOL | 43 |
| 5 | RC-2206 | BOL | 35 |
| 6 | RC-2206 | BOL | 43 |
| 7 | RC-2206 | EOL | 35 |
| 8 | RC-2206 | EOL | 43 |
| Start: truck soaked, stack, coolant and core all at ambient. Fans off. |   |   |   |
| If the module derates, the battery covers the gap. Do not add the shortfall back to the request later in the cycle. |   |   |   |
| For each case: peak stack outlet temperature and when, time with delivered power below request, energy requested and delivered (kWh and %), lowest power limit, share of time with fans at 100 %. |   |   |   |
| Pass mark: at least 98 % of requested energy delivered at 43 °C ambient, EOL module. |   |   |   |
| Ambient limit: highest ambient where stack outlet stays at or under 80 °C for the whole cycle, EOL module, each core. Nearest 0.5 °C. |   |   |   |

## TC85\_duty\_cycle\_NuecesBend.csv

[Open the file](inputs/TC85_duty_cycle_NuecesBend.csv) · CSV table, 265 KB

| # TC85 duty cycle | Nueces Bend coil yard. Logged on diesel unit 71 | 18-Aug-2026 | A shift. 1 Hz | 7200 rows |   |
|---|---|---|---|---|---|
| # module\_req\_kW = net power asked of the SPM-80 by our hybrid controller | worked from traction\_kW. Capped at 78 kW | idle 8 kW |   |   |   |
| time\_s | clock | op\_state | speed\_mph | traction\_kW | module\_req\_kW |
| 0 | 06:12:00 | LOAD WAIT | 0.0 | 3.8 | 8.0 |
| 1 | 06:12:01 | LOAD WAIT | 0.0 | 3.8 | 8.0 |
| 2 | 06:12:02 | LOAD WAIT | 0.0 | 3.8 | 8.0 |
| 3 | 06:12:03 | LOAD WAIT | 0.0 | 3.8 | 8.5 |
| 4 | 06:12:04 | LOAD WAIT | 0.0 | 3.8 | 8.5 |
| 5 | 06:12:05 | LOAD WAIT | 0.0 | 3.8 | 8.5 |
| 6 | 06:12:06 | LOAD WAIT | 0.0 | 3.8 | 8.5 |
| 7 | 06:12:07 | LOAD WAIT | 0.0 | 3.8 | 8.5 |
| 8 | 06:12:08 | LOAD WAIT | 0.0 | 3.8 | 8.5 |
| 9 | 06:12:09 | LOAD WAIT | 0.0 | 3.8 | 8.5 |
| 10 | 06:12:10 | LOAD WAIT | 0.0 | 3.8 | 8.5 |
| 11 | 06:12:11 | LOAD WAIT | 0.0 | 3.8 | 8.5 |
| 12 | 06:12:12 | LOAD WAIT | 0.0 | 3.8 | 8.5 |
| 13 | 06:12:13 | LOAD WAIT | 0.0 | 3.8 | 8.5 |
| 14 | 06:12:14 | LOAD WAIT | 0.0 | 3.8 | 8.5 |
| 15 | 06:12:15 | LOAD WAIT | 0.0 | 3.8 | 8.5 |
| 16 | 06:12:16 | LOAD WAIT | 0.0 | 3.8 | 8.5 |
| 17 | 06:12:17 | LOAD WAIT | 0.0 | 3.8 | 8.5 |
| 18 | 06:12:18 | LOAD WAIT | 0.0 | 3.8 | 8.5 |
| 19 | 06:12:19 | LOAD WAIT | 0.0 | 3.8 | 8.5 |
| 20 | 06:12:20 | LOAD WAIT | 0.0 | 3.8 | 8.5 |
| 21 | 06:12:21 | LOAD WAIT | 0.0 | 3.8 | 8.5 |
| 22 | 06:12:22 | LOAD WAIT | 0.0 | 3.8 | 9.0 |
| 23 | 06:12:23 | LOAD WAIT | 0.0 | 3.8 | 9.0 |
| 24 | 06:12:24 | LOAD WAIT | 0.0 | 3.8 | 9.0 |
| 25 | 06:12:25 | LOAD WAIT | 0.0 | 3.8 | 9.0 |
| 26 | 06:12:26 | LOAD WAIT | 0.0 | 3.8 | 9.0 |
| 27 | 06:12:27 | LOAD WAIT | 0.0 | 3.8 | 9.0 |
| 28 | 06:12:28 | LOAD WAIT | 0.0 | 3.8 | 9.0 |
| 29 | 06:12:29 | LOAD WAIT | 0.0 | 3.8 | 9.0 |
| 30 | 06:12:30 | LOAD WAIT | 0.0 | 3.8 | 9.0 |
| 31 | 06:12:31 | LOAD WAIT | 0.0 | 3.8 | 9.0 |
| 32 | 06:12:32 | LOAD WAIT | 0.0 | 3.8 | 9.0 |
| 33 | 06:12:33 | LOAD WAIT | 0.0 | 3.8 | 9.0 |
| 34 | 06:12:34 | LOAD WAIT | 0.0 | 3.8 | 9.0 |
| 35 | 06:12:35 | LOAD WAIT | 0.0 | 3.8 | 9.0 |
| 36 | 06:12:36 | LOAD WAIT | 0.0 | 3.8 | 9.0 |
| 37 | 06:12:37 | LOAD WAIT | 0.0 | 3.8 | 9.0 |
| 38 | 06:12:38 | LOAD WAIT | 0.0 | 3.8 | 9.0 |
| 39 | 06:12:39 | LOAD WAIT | 0.0 | 3.8 | 9.0 |
| 40 | 06:12:40 | LOAD WAIT | 0.0 | 3.8 | 9.0 |
| 41 | 06:12:41 | LOAD WAIT | 0.0 | 3.8 | 9.0 |
| 42 | 06:12:42 | LOAD WAIT | 0.0 | 3.8 | 9.0 |
| 43 | 06:12:43 | LOAD WAIT | 0.0 | 3.8 | 9.0 |
| 44 | 06:12:44 | LOAD WAIT | 0.0 | 3.8 | 9.0 |
| 45 | 06:12:45 | LOAD WAIT | 0.0 | 3.8 | 9.0 |
| 46 | 06:12:46 | LOAD WAIT | 0.0 | 3.8 | 9.0 |
| 47 | 06:12:47 | LOAD WAIT | 0.0 | 3.8 | 9.0 |
| 48 | 06:12:48 | LOAD WAIT | 0.0 | 3.8 | 9.0 |
| 49 | 06:12:49 | LOAD WAIT | 0.0 | 3.8 | 9.0 |
| 50 | 06:12:50 | LOAD WAIT | 0.0 | 3.8 | 9.0 |
| 51 | 06:12:51 | LOAD WAIT | 0.0 | 3.8 | 9.0 |
| 52 | 06:12:52 | LOAD WAIT | 0.0 | 3.8 | 9.0 |
| 53 | 06:12:53 | LOAD WAIT | 0.0 | 3.8 | 9.0 |
| 54 | 06:12:54 | LOAD WAIT | 0.0 | 3.8 | 9.0 |
| 55 | 06:12:55 | LOAD WAIT | 0.0 | 3.8 | 9.0 |
| 56 | 06:12:56 | LOAD WAIT | 0.0 | 3.8 | 9.0 |

… (7,143 more rows in the original file)
