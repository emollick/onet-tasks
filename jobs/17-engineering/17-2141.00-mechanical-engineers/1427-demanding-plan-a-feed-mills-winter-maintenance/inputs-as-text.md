# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## asset\_register.xlsx

[Open the file](inputs/asset_register.xlsx) · Excel workbook, 9 KB

**Sheet: Register**

| Asset register |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Updated 28 Sep 2026. Maintained by engineering. |   |   |   |   |   |   |   |   |   |
| Tag | Description | Location | Fed from | hp | rpm | Uses plant air | Steam | Can be taken out while the mill runs? | Notes |
| TD-1 | Truck dump and receiving pit | Receiving | MCC-1 | 30 | 1750 |   |   | No |   |
| LEG-1 | Bucket elevator, corn, 4,500 bu/h | Receiving | MCC-1 | 40 | 1750 |   |   | No | Only path for corn to the grind bay. Boot pit opens to the reclaim tunnel |
| LEG-2 | Bucket elevator, meal | Receiving | MCC-1 | 30 | 1750 |   |   | No |   |
| RC-1 | Reclaim drag conveyor, bins 1-4 | Reclaim tunnel | MCC-1 | 20 | 1750 |   |   | No |   |
| BN-1 | Corn bin 1, 28,000 bu | Receiving |   |   |   |   |   | No |   |
| BN-2 | Corn bin 2, 28,000 bu | Receiving |   |   |   |   |   | No |   |
| BN-3 | Corn bin 3, 28,000 bu | Receiving |   |   |   |   |   | No |   |
| BN-4 | Corn bin 4, 28,000 bu | Receiving |   |   |   |   |   | No |   |
| BN-5 | Soft stock bin 5 | Receiving |   |   |   |   |   | Yes | Empty until Feb |
| BN-6 | Soft stock bin 6 | Receiving |   |   |   |   |   | Yes | Empty until Feb |
| AF-1 | Aeration fan, bin 1 | Receiving | MCC-1 | 10 | 3500 |   |   | Yes |   |
| AF-2 | Aeration fan, bin 2 | Receiving | MCC-1 | 10 | 3500 |   |   | Yes |   |
| AF-3 | Aeration fan, bin 3 | Receiving | MCC-1 | 10 | 3500 |   |   | Yes |   |
| AF-4 | Aeration fan, bin 4 | Receiving | MCC-1 | 10 | 3500 |   |   | Yes |   |
| HM-1 | Hammermill, 4 rows, direct coupled | Mill, grind bay | MCC-2 | 250 | 1780 |   |   | No | Down weekends while we run five days |
| FN-1 | Hammermill air assist fan | Mill, grind bay | MCC-2 | 25 | 1760 |   |   | No |   |
| BH-1 | Baghouse, grind | Mill, roof | MCC-2 | 5 | 1750 | Yes, pulse |   | No |   |
| BH-2 | Baghouse, mix and extrusion | Mill, roof | MCC-2 | 5 | 1750 | Yes, pulse |   | No |   |
| MX-1 | Paddle mixer, 3 ton | Mill, mix floor | MCC-2 | 60 | 1770 | Yes, gates |   | No |   |
| SC-1 | Micro ingredient scales | Mill, mix floor | LP-2 |   |   | Yes, gates |   | No |   |
| SB-1 | Surge bin under mixer | Mill, mix floor |   |   |   | Yes, gate |   | No |   |
| SB-2 | Surge bin above extruder | Mill, extruder bay |   |   |   | Yes, gate |   | No |   |
| PC-1 | Preconditioner | Mill, extruder bay | MCC-2 | 20 | 1750 |   | Yes, 3,400 lb/h | No | Steam only from header branch ST-5 |
| EX-1 | Extruder, single screw | Mill, extruder bay | MCC-2 | 400 | 1785 | Yes, knife |   | No |   |
| GB-1 | Extruder main gearbox, 7.4:1 | Mill, extruder bay |   |   | 1785 |   |   | No | 18,340 h at 12 Oct 2026, about 4,600 h a year. Oil last changed Jan 2026 at 14,720 h |
| DR-1 | Dryer, two pass, gas fired | Mill, dryer bay | MCC-2 | 40 | 1750 |   |   | No | Interlocked to FN-2 airflow |
| FN-2 | Dryer circulating fan | Mill, dryer bay | MCC-2 | 75 | 1180 |   |   | No | Bearings: 22220 series, C3 clearance, in SAF 520 split pillow blocks on SNW-20 adapter sleeves, 3-7/16 in. shaft |
| FN-3 | Dryer exhaust fan | Mill, dryer bay | MCC-2 | 50 | 1180 |   |   | No | Bearings: UCP 215 both ends. MCC-2 bucket 14. B phase lug burned off 11 Mar 2026, remade |
| CL-1 | Cooler, counterflow | Mill, cooler bay | MCC-2 | 5 | 1750 | Yes, discharge |   | No |   |
| FN-4 | Cooler fan | Mill, cooler bay | MCC-2 | 40 | 1480 |   |   | No | Direct coupled |
| FC-1 | Fat coater drum | Mill, cooler bay | MCC-2 | 15 | 1750 |   |   | No |   |
| LEG-3 | Bucket elevator, finished feed | Mill, cooler bay | MCC-2 | 30 | 1750 |   |   | No | Runs whenever the loadout runs |
| LO-1 | Loadout bins and spouts, 4 | Loadout | MCC-2 | 15 | 1750 | Yes, slide gates |   | Yes | Only used Tuesdays from November to March |
| B-1 | Firetube boiler, 300 hp, 150 psi, gas | Boiler house | BH panel (MCC-3); burner controls LP-2 ckt 14 |   |   |   | Makes 10,350 lb/h | No | Built 2004. Runs at 125 psi |
| B-2 | Standby firetube boiler, 40 hp, 150 psi, gas | Boiler house | BH panel (MCC-3); burner controls LP-2 ckt 16 |   |   |   | Makes 1,380 lb/h | Yes | Installed Aug 2022. Carries fat tank and heating when B-1 is down. Cannot carry PC-1 |
| FWT-1 | Feedwater tank | Boiler house |   |   |   |   | Yes | No | Serves both boilers |
| P-1 | Feedwater pump, B-1 | Boiler house | BH panel (MCC-3) | 15 | 3500 |   |   | No | Disconnect DS-P1 |
| P-2 | Feedwater pump, B-2 | Boiler house | BH panel (MCC-3) | 5 | 3500 |   |   | Yes | Disconnect DS-P2 |
| CP-1 | Chemical feed pump | Boiler house | LP-2 ckt 11 | 0.25 |   |   |   | Yes | Disconnect DS-CP1. Feeds both boilers |
| BS-1 | Blowdown separator | Boiler house |   |   |   |   |   | No | Serves both boilers |
| FT-1 | Poultry fat tank, 8,000 gal | Boiler house lean-to |   |   |   |   | Yes, coil | No |   |
| FP-1 | Fat pump | Boiler house lean-to | MCC-1 | 7.5 | 1750 |   |   | Yes |   |
| AC-1 | Air compressor, 75 hp screw | Utility room | MCC-3 | 75 | 1780 | Makes all plant air |   | No | No receiver backup beyond 10 minutes |
| CR-1 | Bridge crane, 3 ton | Mill, grind and extruder bays | MCC-3 | 7.5 |   |   |   | Yes | One hook |
| WR-1 | Welding receptacles | Mill | MCC-3 |   |   |   |   | Yes | Raul uses the engine-drive machine on the truck |
| LP-2 | Lighting and control panel 120 V | Utility room | MCC-1 |   |   |   |   | No | Mill lights, controls, outlets for portable blowers |
| MCC-1 | Motor control center, receiving | Receiving electrical room | Utility transformer T-1 |   |   |   |   | No |   |
| MCC-2 | Motor control center, mill | Mill electrical room | Utility transformer T-2 |   |   |   |   | No |   |
| MCC-3 | Motor control center, utilities | Utility room | Utility transformer T-1 |   |   |   |   | No |   |

## boiler\_house\_flow\_diagram\_M-102.pdf

[Open the file](inputs/boiler_house_flow_diagram_M-102.pdf) · PDF, 45 KB

```
--- page 1 of 2 ---
filled = N.C.
Lines join only at dots.
B-1
firetube, 300 hp
125 psi
B-2
standby, 40 hp
125 psi
STEAM HEADER H-1, 6 in.
MS-1
stop-check
MS-1D
3/4 drain
MS-2 gate, 6 in.
MS-3
stop-check
MS-3D
MS-4 gate, 3 in.
AV-1
vent
SV-1, SV-2
to roof
MS-5
MS-5D
MS-7
ST-5, 4 in., to preconditioner PC-1
MS-6
to fat tank FT-1 coil, FWT-1, heating
FWT-1
feedwater tank
P-1
FW-3
FW-2
check
FW-1D drain
FW-1
P-2
FW-6
FW-5
check
FW-4
FW-7 cross-tie (N.C.)
CP-1
chem feed
CF-1
CF-2
BD-1 quick-opening
BD-2 slow-opening
BF-1, 1-1/2 in.
300# flanges
SB-1 surface
blowdown
SF-1, 1 in.
300# flanges
BD-3
BD-4
COMMON BLOWDOWN HEADER, 2 in.
BS-1
blowdown
separator
vent to roof
GAS, 5 psi
GV-1
SSOV-1
NV-1 vent (N.O.)
SSOV-2
GU-1
GV-2
SSOV-3/4
GAS
STACK S-1
DM-1 damper
DM-2 damper
breeching 20 in.
breeching 10 in.
Quiver Bend Feed Cooperative   Boiler house flow diagram
M-102   Rev 4, 30 Aug 2022   Not to scale
steam
feedwater
blowdown
gas
chemical
flue gas

--- page 2 of 2 ---
Tag
Service
Size
Operator / source
MS-1
Main steam stop-check, B-1
6 in.
Handwheel
MS-1D
Drain between MS-1 and MS-2, to floor drain
3/4 in.
Ball, N.C.
MS-2
Main steam gate, B-1 to header
6 in.
Handwheel
MS-3, MS-3D, MS-4
Same arrangement, B-2
3 in.
Handwheel
MS-5, MS-5D, MS-7
Branch ST-5 to preconditioner, two gates with drain between
4 in.
Handwheel
MS-6
Branch to fat tank, feedwater tank, heating
2 in.
Handwheel
FW-1
Feedwater stop at B-1
2 in.
Handwheel
FW-1D
Drain between FW-1 and FW-2
3/4 in.
Ball, N.C.
FW-2
Feedwater check, B-1
2 in.
None
FW-3
P-1 discharge stop
2 in.
Handwheel
FW-4, FW-5, FW-6
Same arrangement, B-2
1-1/4 in.
Handwheel
FW-7
Cross-tie, P-2 discharge to B-1 feed line. Ties in between FW-3 and FW-2
1-1/4 in.
Ball, N.C.
BD-1, BD-2
Bottom blowdown, B-1: quick-opening then slow-opening
1-1/2 in.
Lever, handwheel
BF-1
Flange pair, B-1 bottom blowdown at common header
1-1/2 in. 300#
SB-1, SF-1
Surface blowdown, B-1: valve and flange pair at common header
1 in. 300#
Handwheel
BD-3, BD-4
Bottom blowdown, B-2
1-1/4 in.
Lever, handwheel
CF-1, CF-2
Chemical feed to B-1 and to B-2, from CP-1
1/2 in.
Ball
GV-1
Gas cock, B-1
2 in.
Plug, lockable
SSOV-1, SSOV-2, NV-1
Burner safety shutoff valves and vent valve, B-1
2 in., 3/4 in.
Powered from LP-2 ckt 14
GU-1
Flanged union at burner, B-1
2 in.
DM-1, DM-2
Breeching dampers, B-1 and B-2, to stack S-1
20 in., 10 in.
Quadrant handle, not gas-tight
AV-1
Top vent, B-1
3/4 in.
Ball, N.C.
DS-B1
Disconnect, B-1 burner motor and fan
480 V
BH panel (MCC-3)
LP-2 ckt 14
B-1 burner controls and gas valves
120 V
Breaker, LP-2 in utility room
DS-P1, DS-P2
Feedwater pumps P-1, P-2
480 V
BH panel (MCC-3)
DS-CP1
Chemical feed pump
120 V
LP-2 ckt 11
M-102 sheet 2: valve and disconnect list
```

## closeout\_notes\_2025-26.docx

[Open the file](inputs/closeout_notes_2025-26.docx) · Word document, 37 KB

#### Winter shutdown 2025-26: close-out notes

Michael Harrison, 9 January 2026

Ran Saturday Dec 20 to Saturday Jan 3. First feed Monday Jan 5 at 7:40. Nineteen cards out of 26 finished. These are the things I want us to remember.

##### Boiler

Secured B-1 Friday the 19th at 6:00 in the evening. We opened it Sunday after dinner to get a jump on it and that was a mistake. Rear tubesheet was still 190 degrees, what mud was in there baked on when we drained it, and we found four tube ends weeping when we filled it. Three days to roll them. Shell was not down to where you could put your hand on it until Monday at 6:00 in the morning, sixty hours after we shut the fire off. Leave it full and leave it alone until then.

M&G's inspector had one day open and we were rolling tubes on it. She passed the boiler on the fill test and wrote that the rear door refractory would not go another winter.

Standby boiler carried the fat tank and the heat the whole time with no trouble.

##### Electrical

Infrared scan was done Tuesday Dec 30 with the mill down. Every bucket on MCC-1 and MCC-2 looked cold, no findings.

Level probes in bins 1 to 4 done. No trouble.

##### Mill

Two big crane jobs in one shutdown is one too many. They sat and waited on each other.

Dryer took three half shifts of work with two men inside. Raul stood attendant when the operators were tied up with trucks. He can do that any day he is not welding.

Dryer burner tests done and the record sent to M&G.

Cooler grates did not get done. They looked all right.

Turned the hammers Saturday Dec 27.

##### Receiving

Leg 1 slipped twice in the fall. Retensioned. It will need a belt before long.

Nobody could get in the tunnel for the first four days because of the gas. Plan on it.

##### Gearbox GB-1

Oil changed Jan 6, after start-up, 48 gallons. End play on the input shaft 0.005, same as last year.

##### People

Nobody worked Christmas Eve or Christmas. Keep it that way.

## condition\_readings\_2026.xlsx

[Open the file](inputs/condition_readings_2026.xlsx) · Excel workbook, 13 KB

**Sheet: Vibration overall**

| Route 1: overall velocity 2026, in/s peak |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Alarm 0.30. Readings taken first week of the month, machine loaded. |   |   |   |   |   |   |   |   |   |   |
| Point | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct |
| HM-1 inboard | 0.15 | 0.19 | 0.24 | 0.31 | 0.16 | 0.21 | 0.28 | 0.35 | 0.4 | 0.43 |
| HM-1 outboard | 0.14 | 0.17 | 0.22 | 0.28 | 0.15 | 0.19 | 0.26 | 0.32 | 0.37 | 0.4 |
| FN-1 drive end | 0.1 | 0.1 | 0.11 | 0.1 | 0.11 | 0.11 | 0.1 | 0.12 | 0.11 | 0.11 |
| GB-1 input | 0.1 | 0.11 | 0.11 | 0.1 | 0.11 | 0.11 | 0.1 | 0.11 | 0.11 | 0.11 |
| GB-1 output | 0.07 | 0.07 | 0.08 | 0.07 | 0.07 | 0.08 | 0.08 | 0.07 | 0.08 | 0.08 |
| EX-1 motor | 0.08 | 0.08 | 0.09 | 0.08 | 0.09 | 0.08 | 0.09 | 0.09 | 0.08 | 0.09 |
| FN-2 drive end | 0.12 | 0.12 | 0.12 | 0.13 | 0.12 | 0.13 | 0.13 | 0.14 | 0.15 | 0.17 |
| FN-2 outboard | 0.11 | 0.11 | 0.1 | 0.11 | 0.11 | 0.11 | 0.12 | 0.11 | 0.12 | 0.12 |
| FN-3 drive end | 0.14 | 0.15 | 0.14 | 0.15 | 0.15 | 0.16 | 0.15 | 0.16 | 0.16 | 0.16 |
| FN-4 drive end | 0.18 | 0.18 | 0.19 | 0.19 | 0.18 | 0.19 | 0.2 | 0.19 | 0.2 | 0.2 |
| MX-1 gearbox | 0.09 | 0.09 | 0.1 | 0.09 | 0.09 | 0.1 | 0.1 | 0.09 | 0.1 | 0.1 |
| LEG-1 head | 0.13 | 0.13 | 0.14 | 0.14 | 0.15 | 0.14 | 0.16 | 0.16 | 0.18 | 0.18 |
| AC-1 motor | 0.1 | 0.1 | 0.1 | 0.11 | 0.1 | 0.11 | 0.11 | 0.1 | 0.11 | 0.11 |
| P-1 pump | 0.12 | 0.12 | 0.11 | 0.12 | 0.12 | 0.13 | 0.12 | 0.13 | 0.12 | 0.13 |

**Sheet: Enveloped accel**

| Route 1: enveloped acceleration 2026, gE |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| No plant alarm set for this one. The collector takes it, so we keep it. |   |   |   |   |   |   |   |   |   |   |
| Point | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct |
| HM-1 inboard | 0.5 | 0.5 | 0.6 | 0.5 | 0.5 | 0.6 | 0.5 | 0.6 | 0.6 | 0.6 |
| GB-1 input | 0.4 | 0.4 | 0.5 | 0.4 | 0.4 | 0.4 | 0.5 | 0.4 | 0.5 | 0.4 |
| GB-1 output | 0.2 | 0.3 | 0.2 | 0.2 | 0.3 | 0.2 | 0.3 | 0.2 | 0.2 | 0.3 |
| FN-2 drive end | 0.4 | 0.4 | 0.4 | 0.4 | 0.5 | 0.4 | 0.5 | 0.9 | 1.8 | 3.1 |
| FN-2 outboard | 0.4 | 0.4 | 0.3 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.5 | 0.5 |
| FN-3 drive end | 0.5 | 0.5 | 0.6 | 0.5 | 0.5 | 0.6 | 0.6 | 0.5 | 0.6 | 0.6 |
| FN-4 drive end | 0.4 | 0.4 | 0.4 | 0.4 | 0.3 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 |

**Sheet: Oct peaks**

| Largest velocity peaks, 5 and 6 October 2026 (frequency in Hz, amplitude in in/s) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Copied off the collector. Not reviewed. |   |   |   |   |   |   |   |   |   |   |
| Point | Hz 1 | in/s 1 | Hz 2 | in/s 2 | Hz 3 | in/s 3 | Hz 4 | in/s 4 | Hz 5 | in/s 5 |
| HM-1 inboard | 29.7 | 0.42 | 59.3 | 0.04 | 89 | 0.02 | 118.7 | 0.01 |   |   |
| GB-1 input | 29.8 | 0.07 | 59.5 | 0.03 | 684 | 0.05 | 1368 | 0.02 |   |   |
| FN-2 drive end | 19.7 | 0.1 | 193.4 | 0.06 | 173.8 | 0.03 | 213.1 | 0.03 | 386.9 | 0.02 |
| FN-2 outboard | 19.7 | 0.1 | 39.3 | 0.03 | 59 | 0.01 |   |   |   |   |
| FN-3 drive end | 19.7 | 0.14 | 39.3 | 0.04 | 59 | 0.02 |   |   |   |   |
| FN-4 drive end | 24.7 | 0.1 | 49.3 | 0.15 | 74 | 0.05 |   |   |   |   |
| LEG-1 head | 1.2 | 0.14 | 29.2 | 0.05 | 58.3 | 0.03 |   |   |   |   |

**Sheet: Bearing data**

| Bearing dimensions for the collector |   |   |   |   |   |
|---|---|---|---|---|---|
| Machine | Bearing | Rolling elements per row | Element dia (mm) | Pitch dia (mm) | Contact angle (deg) |
| HM-1 | 22318 | 16 | 39 | 145 | 12 |
| FN-2 | 22220 | 17 | 22.5 | 141 | 10 |
| FN-3 | UCP 215 | 11 | 17.5 | 102.5 | 0 |
| FN-4 | 6316 | 8 | 28.6 | 125 | 0 |

**Sheet: Gearbox oil**

| GB-1 oil samples, ISO 320 EP (lab: Tri-State Lubricant Labs) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Sampled | Gearbox hours | Hours on oil | Iron ppm | Copper ppm | Silicon ppm | Water % | Viscosity cSt at 40 C | PQ index | Lab comment |
| 2025-03-11 | 11300 | 1250 | 38 | 6 | 9 | 0.02 | 318 | 14 | Normal |
| 2025-08-19 | 13050 | 1750 | 53 | 7 | 10 | 0.03 | 316 | 15 | Normal |
| 2026-01-06 | 14720 | 1670 | 51 | 7 | 9 | 0.02 | 319 | 13 | Normal |
| 2026-06-16 | 16500 | 1780 | 54 | 8 | 10 | 0.03 | 317 | 15 | Normal |
| 2026-10-12 | 18340 | 3620 | 107 | 11 | 12 | 0.03 | 311 | 17 | CAUTION: iron above 100 ppm. Consider internal inspection at next opportunity. |

**Sheet: Steam branch thickness**

| ST-5 extruder steam branch, 4 in. Sch 40: ultrasonic thickness, inches |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Nominal 0.237. Retire at 0.110 (agreed with M&amp;G Mutual, 2016). |   |   |   |   |   |   |   |   |
| Point | 12 Sep 2016 | 14 Nov 2019 | 9 Nov 2022 | 17 Dec 2024 | 29 Dec 2025 | 8 Oct 2026 | Average rate since 2016 (in/yr) | Years left to 0.110 at average rate |
| TML-05 straight, upstream | 0.235 | 0.232 | 0.229 | 0.224 | 0.22 | 0.217 | 0.0018 | 59.4 |
| TML-06 straight, 2 ft before elbow | 0.234 | 0.231 | 0.226 | 0.219 | 0.213 | 0.208 | 0.0026 | 37.7 |
| TML-07 elbow, outside radius | 0.231 | 0.224 | 0.214 | 0.187 | 0.162 | 0.138 | 0.0092 | 3 |
| TML-08 straight, downstream | 0.233 | 0.23 | 0.226 | 0.217 | 0.209 | 0.202 | 0.0031 | 29.7 |
| TML-09 reducer | 0.236 | 0.234 | 0.232 | 0.228 | 0.225 | 0.223 | 0.0013 | 86.9 |

**Sheet: Other measurements**

| Other inspections and measurements |   |   |   |   |   |
|---|---|---|---|---|---|
| Item | What | Found | Limit | When | Notes |
| RC-1 chain | Elongation over 10 links | 2.9% | 2.5% | 6 Oct 2026 |   |
| MX-1 | Mix uniformity, CV | 11.8% | 10% max for medicated feed | 22 Sep 2026 | Was 7.6% in 2024. Medicated orders start March |
| EX-1 screw | Flight to liner clearance, section 7 | 0.105 in | 0.090 in | 12 Aug 2026 | Rate down 12% since spring |
| BH-2 | Differential pressure | 7.8 in. w.c. | 6.0 in. w.c. | 12 Oct 2026 | Bags 4 years old |
| SB-2 | Hopper cone | Holed, 2 places | No holes | 1 Oct 2026 | Dust on the extruder deck |
| LEG-1 belt | Splice | 9 of 24 bolts pulling, cover cracked | Any pulling | 2 Oct 2026 | 3 slip alarms in September |
| DR-1 bed | Cracked plates | 22 |   | 3 Oct 2026 |   |
| B-1 rear door | Skin temperature | 640 F | 350 F | 9 Sep 2026 |   |
| CL-1 grates | Bar thickness | 0.142 in | 0.090 in | 3 Oct 2026 | 0.157 in Oct 2025 |
| LEG-2 lagging | Rubber left | 3/16 in | 1/8 in | 2 Oct 2026 | 7/32 in Oct 2025, no slip alarms |
| GB-1 | Input shaft end play | 0.005 in | 0.008 in | 6 Jan 2026 | 0.005 in Jan 2025 |
| FP-1 | Seal | Weeping | No leak | 12 Oct 2026 |   |

## email\_nelson\_production\_needs.eml

[Open the file](inputs/email_nelson_production_needs.eml) · email, 2 KB

```
From: Joseph Nelson <jnelson@quiverbendfeed.com>
To: Alexis Thomas <athomas@quiverbendfeed.com>
Cc: Regina Boyd <rboyd@quiverbendfeed.com>, Michael Harrison <mharrison@quiverbendfeed.com>
Date: Thu, 15 Oct 2026 14:22:08 -0500
Subject: What production needs around the shutdown

Alexis,

Here is where production stands so you can plan around it.

Last extrusion run ends Friday December 18 at 6:00 pm. We start back Monday January 4 at 5:00 am and I have 310 tons promised that week, so please do not be late on me. We are on five days with the weekends down from now until then.

Growers still feed some in the cold. Loadout runs on Tuesday December 22 and Tuesday December 29, from 6:00 until the last truck clears, usually around 4:00. I will need two of the three operators both days. The loadout needs leg 3 and it needs air for the slide gates. No trucks any other day.

The fat tank has to stay above 120 degrees or it sets up and we lose the pump and the lines. With the steam off it from 150 it is good for about 14 hours this time of year. After that it is trouble.

What I would put at the top of the list:

1. The hammermill. It is shaking the whole grind floor and it has been over alarm since August. I want the new rotor in it. I cannot have it go down in April.
2. The extruder gearbox. It will hit 20,000 hours in February and Harwell says that is overhaul time. If that box fails we are down eight weeks, at the worst time of the year.
3. The cooler grates. I have asked two years in a row.

The rest I leave to you and Michael. Medicated feed orders start in March, so the mixer does need to be right by then.

Joseph Nelson
Production Manager
Quiver Bend Feed Cooperative
```

## job\_cards\_winter\_shutdown.xlsx

[Open the file](inputs/job_cards_winter_shutdown.xlsx) · Excel workbook, 14 KB

**Sheet: Cards**

| Winter shutdown 2026-27: job cards |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Printed from the maintenance system 16 Oct 2026. Hours were corrected this month to what the same jobs really took last time. |   |   |   |   |   |   |   |   |   |   |   |
| Crew is hands on the tools. A half shift is 5 hours, a day is two. Priority is as entered by whoever raised the card. |   |   |   |   |   |   |   |   |   |   |   |
| Card | Asset | Location | Job | Work | Priority (1 high) | Raised by | Millwrights | Welder | Electrician | Elapsed hours | Notes |
| WS-01 | B-1 | Boiler house | B-1 firetube boiler: open, wash, clean | Drain. Pull manway and all handhole plates. Open rear door and knock out the old refractory. Wash down waterside, rake mud ring, punch and brush tubes, vacuum furnace and rear turnaround. Open both low-water cutoffs. Leave dry for inspector. | 1 | Boiler log | 2 |   |   | 10 | Goes in through the top manway and the furnace. |
| WS-02 | B-1 | Boiler house | B-1 internal inspection | Insurer's inspector goes through fireside and waterside. One millwright with her throughout. | 1 | M&amp;G Mutual | 1 |   |   | 5 | See her letter for dates. |
| WS-03 | B-1 | Boiler house | B-1 rear door and turnaround refractory | Three Rivers Refractory (two men) chip out and recast rear door and lower turnaround, working from inside the turnaround. One of ours to help with the door davit and material. | 1 | K. Hall, hot spot on rear door 640 F | 1 |   |   | 10 | They chip out the old on the same visit unless we have it out already. Rear tubesheet and tube ends have to be seen by the inspector before new goes back in front of them. |
| WS-04 | B-1 | Boiler house | B-1 close up and swap safety valves | New manway and handhole gaskets, swap both safety valves for certified exchange units, hang rear door, fill with treated water, leak check at line pressure. | 1 | M. Harrison | 3 |   |   | 5 |   |
| WS-05 | B-1 | Boiler house | B-1 refractory dry-out, steam up, function tests | (a) Dry-out firing per Three Rivers' terms. (b) Then bring to working pressure and do function tests: low-water cutoffs, flame failure, high limit, safety valve lift, follow-up on gaskets. 5 h for (b). | 1 | M. Harrison | 1 |   | K. Hall | 5 | Crew and hours shown are for (b) only. Dry-out needs one operator on the boiler the whole time it is firing. Nights are covered by the night boiler operator; days come out of our three. |
| WS-06 | ST-5 | Mill building, extruder bay | Replace 4 in. elbow at TML-07, extruder steam branch | Cut out elbow and 3 ft of pipe, weld in new Sch 80 elbow and spool, hydro, re-insulate. | 3 | Thickness survey | 1 | R. Hamilton |   | 10 | Thickness sheet shows 3 years left at the average rate. Monitor? Do if time allows. |
| WS-07 | MCC-3 | Utility room | MCC-3 main breaker replacement and bus service | Replace main breaker (failed to trip on test in March), clean and torque bus, test feeder breakers. Yazoo Power Testing with Kayla. | 2 | K. Hall |   |   | K. Hall | 10 | Everything fed from MCC-3 is dead from 06:00 until Yazoo re-energizes, about 16:30. |
| WS-08 | EX-1/GB-1 | Mill building, extruder bay | Extruder main gearbox GB-1: 20,000 hour overhaul | Pull gearbox with bridge crane, strip, new bearings, seals and input pinion set, refill with ISO 320, laser align. Harwell field tech on site. | 1 | Harwell letter; J. Nelson | 3 |   |   | 30 | Crane tied up throughout. Extruder cannot be touched otherwise. |
| WS-09 | EX-1 | Mill building, extruder bay | Extruder screw sections and barrel liners | Pull screw with bridge crane, replace worn flight sections 4 to 9 and liners, reset clearances. | 2 | J. Nelson: rate down 12% | 2 |   |   | 15 | Crane needed throughout. |
| WS-10 | HM-1 | Mill building, grind bay | Hammermill HM-1: replace rotor assembly and bearings | Shaking badly. Highest reading in the plant and over alarm since August. Change out complete rotor assembly, new bearings, new coupling element. | 1 | J. Nelson | 3 |   |   | 20 | Crane needed throughout. |
| WS-11 | DR-1 | Mill building, dryer bay | Dryer DR-1: interior clean and bed plates | Clean fines from plenums, ducts and burner chamber, replace 22 cracked bed plates, check bed chain. Two men inside. | 1 | Annual | 2 |   |   | 15 |   |
| WS-12 | DR-1/FN-2 | Mill building, dryer bay | Dryer circulating fan FN-2: change both shaft bearings | Rig with chain falls, pull sheave and wheel, change both pillow block bearings, realign belts. | 3 | Vibration route: "keep an eye on" | 2 |   |   | 10 | Overall vibration is under alarm. Bearings already on the shelf. Do if time allows. |
| WS-13 | DR-1 | Mill building, dryer bay | Dryer burner annual safety tests and tune | Leak test gas safety shutoff valves, prove airflow switch, high limit and flame failure, light off and tune. M&amp;G Mutual want the record each year. | 1 | Annual |   |   | K. Hall | 5 |   |
| WS-14 | MX-1 | Mill building, mix floor | Mixer MX-1: paddles and end seals | Change 16 paddles and both end seals, reset shell clearance. | 2 | Quality: mix uniformity | 2 |   |   | 10 |   |
| WS-15 | SB-2 | Mill building, above extruder | Surge bin SB-2 hopper: cut out and weld in new cone section | Worn through in two places, presently taped. Fit and weld from inside. | 2 | Housekeeping audit |   | R. Hamilton |   | 10 |   |
| WS-16 | BH-2 | Mill building roof | Baghouse BH-2: change bags | Change 96 bags and bad cages, pulse test each row. | 2 | Differential pressure | 1 |   |   | 10 | Plus two operators for the full job. |
| WS-17 | LEG-1 | Receiving | Leg 1: new belt and buckets | Replace 210 ft belt complete with buckets, check head and boot pulleys, splice, tension, track empty. | 2 | M. Harrison | 3 |   |   | 20 | Two at the head, one in the boot pit all the way through. Impact guns on splice and bucket bolts. |
| WS-18 | LEG-1 | Receiving | Leg 1 belt alignment, speed and bearing temperature sensors | Replace and function test, prove shutdown of leg and feed conveyor. | 2 | K. Hall |   |   | K. Hall | 5 |   |
| WS-19 | RC-1 | Reclaim tunnel | Reclaim drag RC-1: replace chain | New chain, 240 ft, both strands, check sprockets and take-up, change reducer oil. | 2 | Chain measurement | 2 |   |   | 15 |   |
| WS-20 | CL-1 | Mill building, cooler bay | Cooler CL-1: replace discharge grates | Replace discharge grates and actuator bushings. | 2 | J. Nelson | 2 |   |   | 15 | Joseph has asked for this two years running. |
| WS-21 | LEG-2 | Receiving | Leg 2 head pulley lagging | Strip and relag head pulley in place. | 2 | M. Harrison | 2 |   |   | 10 |   |
| WS-22 | AC-1 | Utility room | Air compressor AC-1: 8,000 hour service | Mid-Delta Air does the work, includes their kit. Full day, unit has to be live for their run test. | 2 | Hours |   |   |   | 10 | No crew from us. |
| WS-23 | FP-1 | Boiler house lean-to | Fat pump FP-1: seal and strainer | Replace seal cartridge, clean strainer. | 3 | Leak | 1 |   |   | 5 |   |
| WS-24 | LO-1 | Loadout | Loadout spouts: weld in wear liners | Four spouts. Two a day. | 2 | J. Nelson |   | R. Hamilton |   | 20 | Same card as last year, not reached. |
| WS-25 | Site | Boiler house, outside | Catwalk and handrail repairs | Replace 3 grating panels and 20 ft of handrail on outside stair. | 2 | Safety walk | 1 | R. Hamilton |   | 10 |   |
| WS-26 | BN-5/6 | Receiving | Bins 5 and 6: level probes | Replace two probes from the roof hatch. No entry. | 3 | J. Nelson |   |   | K. Hall | 10 | Bins 5 and 6 are empty until February. |
| WS-27 | MCC-1/2 | Electrical rooms | Infrared scan of MCC-1 and MCC-2 | Camera scan of all buckets and bus, fix what it finds. Put down for Thu Dec 31. | 2 | Annual |   |   | K. Hall | 5 | Camera is ours. |
| WS-28 | BN-1 to 4 | Receiving | Fumigate corn | Sandoval Grain Protection. No crew from us. | 1 | Weevils found 6 Oct |   |   |   |   | See letter for dates. |
| WS-29 | Line | All | Full line test run on steam | Run every machine empty, then 20 tons of feed through the line. | 1 | J. Nelson | All | All | All | 10 | Sat Jan 2. Everything has to be back together by close of Thu Dec 31. |

**Sheet: Standing PMs**

| Standing preventive maintenance (not shutdown cards) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| PM | Asset | Task | Interval | Crew | Hours | Notes |
| PM-GB-01 | GB-1 | Extruder gearbox: oil and filter change, oil sample, input shaft end play check | 2,500 h or as directed | 1 | 5 | 48 gal ISO 320 EP (OIL-320D), filter FLT-118 |
| PM-HM-02 | HM-1 | Hammermill: turn hammers or fit new set, balance opposing rows to 1 oz, check pins and screens | About every 4 months, or when vibration says so | 2 | 5 | Last done 2 May 2026 (turned to fourth and last corner). 8 Aug change skipped for orders. New set is HMR-060 |
| PM-B2-01 | B-2 | Standby boiler: low-water cutoff test, bottom blowdown | Daily when firing | Operator | 0.25 | Blow down at shift start and shift end |
| PM-LG-03 | LEG-1,2,3 | Legs: check tracking, tension, boot cleanout | Weekly | 1 | 1.5 |   |
| PM-VB-01 | Route 1 | Vibration route, 14 points | Monthly | 1 | 3 | Collector can be taken out any time |
| PM-DR-04 | DR-1 | Dryer: sweep fines from access doors, check sparks detector | Weekly, Sunday | 1 | 2 |   |
| PM-AC-02 | AC-1 | Compressor: drain separator, check belts and filters | Weekly | 1 | 0.5 |   |
| PM-ST-01 | Steam traps | Trap survey | Quarterly | 1 | 4 | Trap at the extruder branch drip leg found failed shut Nov 2024, replaced Mar 2026 |
| PM-FN-01 | FN-1 to FN-6 | Fans: grease bearings, check belts | Monthly | 1 | 3 | FN-2 takes 2 shots per bearing |
| PM-BH-01 | BH-1, BH-2 | Baghouse: log differential, check pulse valves | Weekly | Operator | 0.5 |   |

**Sheet: Materials**

| Materials called for by each card |   |   |   |   |
|---|---|---|---|---|
| Outside firms bring their own materials (refractory, compressor kit, fumigant). |   |   |   |   |
| Card | Item no. | Description | Qty needed | Remark |
| WS-04 | GSK-012 | Handhole gaskets | 14 |   |
| WS-04 | GSK-014 | Manway gasket 12 x 16 | 1 |   |
| WS-04 | VLV-310 | Safety valve 2 in. 150 psi, certified exchange | 2 | Old pair go back for core credit |
| WS-04 | CHM-041 | Boiler treatment, sulfite | 1 |   |
| WS-06 | PIP-044 | Elbow 4 in. LR Sch 80 | 1 |   |
| WS-06 | PIP-046 | Pipe 4 in. Sch 80 | 4 | ft |
| WS-06 | INS-020 | Pipe insulation 4 in. x 2 in. | 6 | ft |
| WS-07 | ELC-801 | Main breaker 800 A, MCC-3 | 1 |   |
| WS-08 | GBX-KIT | GB-1 overhaul kit: bearings, seals, pinion set | 1 |   |
| WS-08 | OIL-320D | Gear oil ISO 320 EP | 48 | gal |
| WS-08 | FLT-118 | Gearbox oil filter | 2 |   |
| WS-09 | EXT-SCL | Screw sections 4-9 and barrel liner set | 1 |   |
| WS-09 | CHM-015 | Anti-seize, high temperature | 3 | cans |
| WS-10 | HMR-ASM | HM-1 rotor assembly complete with bearings | 1 |   |
| WS-10 | CPL-220 | Coupling element | 1 |   |
| WS-11 | DRY-031 | Dryer bed plate | 22 |   |
| WS-11 | DRY-033 | Bed plate clip | 88 |   |
| WS-12 | BRG-2220 | Shaft bearing for FN-2 | 2 | In stock, bin C-14 |
| WS-12 | BLT-5V9 | V-belt 5V900 | 3 |   |
| WS-12 | GRS-002 | Grease, lithium complex EP2 | 2 | tubes |
| WS-14 | MIX-016 | Mixer paddle set (16) with bolts | 1 |   |
| WS-14 | MIX-020 | End seal kit | 2 |   |
| WS-15 | STL-110 | Cone section, 10 ga, rolled | 1 | Cut in our shop |
| WS-16 | BAG-096 | Filter bag, BH-2 | 96 |   |
| WS-16 | BAG-097 | Cage, BH-2 | 12 |   |
| WS-17 | LEG-BLT | Leg 1 belt with buckets and splice, 210 ft | 1 |   |
| WS-17 | OIL-320D | Gear oil ISO 320 EP, head reducer | 9 | gal |
| WS-18 | SEN-201 | Belt alignment sensor | 4 |   |
| WS-18 | SEN-204 | Speed switch | 1 |   |
| WS-18 | SEN-206 | Bearing temperature probe | 4 |   |
| WS-19 | CHN-078 | Drag chain, ft | 240 |   |
| WS-19 | CHN-079 | Connecting link | 6 |   |
| WS-19 | OIL-320D | Gear oil ISO 320 EP, drive reducer | 5 | gal |
| WS-20 | CLR-050 | Cooler grate set with bushings | 1 |   |
| WS-21 | LAG-010 | Lagging kit, 24 in. pulley | 1 |   |
| WS-23 | PMP-118 | Seal cartridge FP-1 | 1 |   |
| WS-24 | LIN-040 | Wear liner, loadout spout | 4 |   |
| WS-25 | GRT-003 | Grating panel 24 x 36 | 3 |   |
| WS-25 | PIP-015 | Handrail pipe 1-1/2 in. | 20 | ft |
| WS-26 | SEN-230 | Bin level probe | 2 |   |

## letter\_boiler\_insurer\_inspection.pdf

[Open the file](inputs/letter_boiler_insurer_inspection.pdf) · PDF, 3 KB

```
Magnolia & Gulf Mutual Insurance Company
Boiler and Machinery Inspection | Jackson, Mississippi
October 6, 2026
Ms. Alexis Thomas
Quiver Bend Feed Cooperative
1180 Levee Road, Holly Brake, Mississippi
Re: Boiler B-1, 300 hp firetube, certificate of operation expiring January 14, 2027. Policy
BM-40718.
Dear Ms. Thomas,
The internal inspection of the above boiler is due before its certificate expires. I have two days open in
your area: Tuesday, December 22 and Tuesday, December 29, 2026. I would arrive at 8:00 a.m. and
expect to be finished by 11:00. I have nothing further until the week of January 18. Please let me know
your choice by October 30.
The boiler is to be ready when I arrive: cold, drained, washed on the waterside and cleaned on the
fireside; manway and all handhole plates off; low-water cutoffs opened; and isolated so that I may go
inside. The old refractory at the rear door and turnaround is to be out and the door open, so that I can see
the rear tubesheet and the tube ends. I cannot pass what I cannot see.
If I find tubes or ligaments that need repair, the work must be done by a holder of an R stamp and I must
see the paperwork. Last winter your re-rolling took three working days, and you should allow about as
much again if it is needed.
Both safety valves were last certified in November 2021 and are to be replaced with certified units this
shutdown. After the boiler is back in service please send me the record of low-water cutoff, flame failure,
high limit and safety valve tests, and the annual safety test of the dryer burner.
The certificate will be issued on a satisfactory inspection. The boiler may not be fired after January 14,
2027 without it.
Sincerely,
Crystal Peterson
Authorized Inspector
cpeterson@magnoliagulfmutual.com
```

## letter\_fumigation\_corn\_bins.pdf

[Open the file](inputs/letter_fumigation_corn_bins.pdf) · PDF, 3 KB

```
Sandoval Grain Protection, LLC
Licensed commercial applicator | Moorhead Road, Holly Brake, Mississippi
October 13, 2026
Ms. Alexis Thomas
Quiver Bend Feed Cooperative
1180 Levee Road, Holly Brake, Mississippi
Re: Phosphine fumigation, corn bins 1 through 4
Dear Alexis,
Thank you for the walk around last week. The weevil count in bins 2 and 3 is well over what I like to see
and I would not carry that corn past New Year without treating it. All four bins should be done together,
since they share the reclaim tunnel and the gas will find its way through.
I can place the fumigant on either of two days. The time below includes exposure and airing out at the
corn temperatures we measured (61 to 64 degrees).
Placed
Closed to everyone from
Cleared, if my readings are under 0.3
ppm
Saturday, December 19
7:00 a.m. Saturday, December 19
Noon, Wednesday, December 23
Monday, December 28
7:00 a.m. Monday, December 28
Noon, Friday, January 1
The closed area is bins 1 to 4, the reclaim tunnel, and leg 1 with its boot pit, because the pit opens to the
tunnel. I will placard and tape it. Nothing in the closed area may be run or opened. The rest of the mill
may work as usual. My man will need the aeration fans, AF-1 through AF-4, from Monday evening,
December 21 on (Wednesday evening, December 30, if you take the later date).
I will take the clearance readings myself and leave you a signed sheet. The price is $5,600 for the four
bins.
Yours truly,
Cheryl Sandoval
csandoval@sandovalgrain.com
```

## letter\_gearbox\_overhaul\_harwell.pdf

[Open the file](inputs/letter_gearbox_overhaul_harwell.pdf) · PDF, 3 KB

```
Harwell Gear & Extruder Service
Presidents Island, Memphis, Tennessee
October 8, 2026
Ms. Alexis Thomas
Quiver Bend Feed Cooperative
1180 Levee Road, Holly Brake, Mississippi
Re: Extruder main gearbox, serial HX-7730, 20,000 hour overhaul. Quotation Q-26-3318.
Dear Ms. Thomas,
Our records show the above unit will reach 20,000 hours early in 2027. The service manual calls for
overhaul at that point: all bearings and seals and the input pinion set. We strongly recommend that it be
done in your coming winter shutdown. An unplanned failure would mean about eight weeks for a
replacement set of gears.
Overhaul kit GBX-KIT: $46,800, seven weeks from order. Field technician, three days on site: $9,600.
Alignment included. These prices hold through November 30, 2026.
We are sometimes asked about running past the interval. Section 9.4 of the manual allows the overhaul to
be put off 2,500 hours at a time, to no more than 25,000 hours in all, provided the following are found
satisfactory before each extension and are kept on record:
(a) casing vibration at the input shaft below 0.20 in/s and not rising;
(b) wear metal in the oil not being produced any faster than in earlier samples;
(c) water in the oil below 0.10 percent, and viscosity within 10 percent of grade;
(d) input shaft end play below 0.008 in., measured within the last twelve months.
We note that the sample taken this month came back with a caution from the laboratory for iron at 107
ppm, the highest yet on this unit. In our opinion that is one more reason to open it up.
Please let us know by the end of the month so that we can hold the dates.
Very truly yours,
Service Department
service@harwellgear.com
```

## safety\_manual\_sections\_4-6.docx

[Open the file](inputs/safety_manual_sections_4-6.docx) · Word document, 39 KB

#### Safety Manual, Sections 4 to 6

##### 4 Lockout and equipment isolation

4.1 Nobody works on, in or under a machine that could start, move, or let go of pressure, heat or material until it is isolated and locked out.

4.2 Each machine with more than one energy source has its own sheet (ECP) at the machine and in the maintenance office. The sheet names the machine, the energy sources, where each is isolated, the order of work, and how it is returned to service.

4.3 Engineering writes and signs ECP sheets. The lead millwright checks them at the machine before first use.

4.4 ECP sheets are reviewed every year and whenever a machine is changed.

4.5 Locks, hasps, tags, valve covers and line blinds are in the safety cage. Amber Little keeps the count.

##### 5 Permit spaces

5.1 The spaces in Table 5 may be entered only on a permit signed by the lead millwright or engineering.

5.2 Each space being entered has one trained attendant outside it for as long as anyone is inside. The attendant is in addition to the crew on the job card, watches one space only, and does no other work.

5.3 This applies to contractors and visitors working in our spaces as well as our own people. We supply the attendant.

5.4 Test the air before entry and keep the monitor running inside: oxygen 19.5 to 23.5 percent, flammables under 10 percent LEL, CO under 35 ppm, H2S under 10 ppm. Corn bins, tunnel and leg 1 boot pit: phosphine under 0.3 ppm after any fumigation.

5.5 Rescue is by retrieval line where the space allows it. Holly Brake Volunteer Fire Department must be told the day before any boiler or bin entry.

| Space                                          | Where                 | Main hazards                        |
|------------------------------------------------|-----------------------|-------------------------------------|
| B-1 and B-2, furnace, turnaround and waterside | Boiler house          | Steam, hot water, gas, low oxygen   |
| Bins 1 to 6                                    | Receiving             | Engulfment, fumigant                |
| Reclaim tunnel                                 | Receiving             | Low oxygen, fumigant, conveyor      |
| Boot pits, legs 1, 2 and 3                     | Receiving, cooler bay | Moving belt, dust, fumigant (leg 1) |
| Mixer MX-1                                     | Mix floor             | Paddles, gates                      |
| Surge bins SB-1, SB-2                          | Mill                  | Engulfment, gates                   |
| Dryer DR-1, plenums and bed                    | Dryer bay             | Gas, heat, bed drive, fan           |
| Fat tank FT-1                                  | Boiler house lean-to  | Heat, drowning                      |

##### 6 Hot work

6.1 Welding, cutting and grinding outside the weld shop need a hot work permit for the day.

6.2 Sweep and wet down or cover everything within 35 feet. No conveying, grinding, mixing or elevating equipment may run anywhere in the same building while hot work is going on.

6.3 A trained fire watch stays for the whole job and for 60 minutes after the last arc. The fire watch is in addition to the crew on the job card.

6.4 Hot work inside a permit space needs both an attendant and a fire watch. One person may not do both.

6.5 Attendant and fire watch training is good for two years. Current list is on the shutdown roster.

#### ECP-07 Main boiler B-1

Rev 1 14 March 2017 Written by: Engineering Posted: boiler house door

Use for: waterside wash, tube work, internal inspection.

| Energy                   | Isolate at | How                         |
|--------------------------|------------|-----------------------------|
| Electric, burner and fan | DS-B1      | Disconnect off, lock        |
| Steam                    | MS-1       | Close, lock                 |
| Feedwater                | FW-1       | Close, lock                 |
| Blowdown                 | BD-1       | Close, lock, after draining |
| Gas                      | GV-1       | Close, lock                 |

1\. Tell the shift the boiler is coming down.

2\. Shut the burner down at the panel.

3\. Close MS-1, FW-1 and GV-1. Open DS-B1.

4\. When the gauge reads zero, open the vent AV-1.

5\. Drain through BD-1 and BD-2, then close BD-1.

6\. Put a maintenance department lock on each of the five points. Lead millwright keeps the key.

7\. Open the manway and handholes and begin work.

8\. To return to service, take the locks off and reverse the steps.

## shutdown\_roster\_and\_services.xlsx

[Open the file](inputs/shutdown_roster_and_services.xlsx) · Excel workbook, 8 KB

**Sheet: Roster**

| Shutdown roster, Dec 19 2026 to Jan 2 2027 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| On = 06:00 to 16:30 with a half hour for lunch. Morning half 06:00-11:00, afternoon half 11:30-16:30. |   |   |   |   |   |   |   |   |   |   |   |
| Mill closed Sundays, Dec 24, 25, 26 and Jan 1. Loadout = on the loadout all day, not available. |   |   |   |   |   |   |   |   |   |   |   |
| Contract millwrights are as many as Leflore can give us and only for those four days. PO already placed. |   |   |   |   |   |   |   |   |   |   |   |
| Name | Trade | Attendant / fire watch trained | Sat Dec 19 | Mon Dec 21 | Tue Dec 22 | Wed Dec 23 | Mon Dec 28 | Tue Dec 29 | Wed Dec 30 | Thu Dec 31 | Sat Jan 2 |
| Michael Harrison | Lead millwright | Yes | On | On | On | On | On | On | On | On | On |
| Millwright, badge 117 | Millwright | No | On | On | On | On | On | On | On | On | On |
| Millwright, badge 122 | Millwright | No | On | On | On | Leave | On | On | On | On | On |
| Raul Hamilton | Welder | Yes | On | On | On | On | On | On | On | On | On |
| Kayla Hall | Electrician | No | On | On | Leave | Leave | On | On | On | On | On |
| Operator A, badge 131 | Operator / helper | Yes | On | On | On | On | On | On | On | On | On |
| Operator B, badge 134 | Operator / helper | Yes | On | On | Loadout | On | On | Loadout | On | On | On |
| Operator C, badge 140 | Operator / helper | Yes | On | On | Loadout | On | On | Loadout | On | On | On |
| Contract millwrights (2), Leflore Industrial | Millwright | No |   |   |   |   | On x2 | On x2 | On x2 | On x2 |   |
| Night boiler operator | Boiler, 16:30 to 06:00 and days the mill is closed | Yes | Nights | Nights | Nights | Nights | Nights | Nights | Nights | Nights | Nights |

**Sheet: Outside services**

| Outside firms: dates offered and price |   |   |   |   |
|---|---|---|---|---|
| Firm | For | Dates offered | Price (\$) | Notes |
| Leflore Industrial | 2 contract millwrights | Mon Dec 28 to Thu Dec 31 | 5440 | Already on PO 26-0911. |
| Three Rivers Refractory | WS-03 | Wed Dec 23 or Mon Dec 28, one full day | 7850 | Terms: cast refractory must air cure 24 hours after they finish, door closed up no sooner. Then dry-out: boiler filled, low fire, 26 hours continuous from light-off before any pressure above 15 psi. If the fire goes out for more than 30 minutes the dry-out starts over. Failure to follow voids the … |
| Yazoo Power Testing | WS-07 | Sat Dec 19, Mon Dec 21 or Wed Dec 30, one full day | 4200 | Breaker supplied by us. |
| Mid-Delta Air | WS-22 | Any weekday the mill crew is in, one full day | 3960 | Price includes 8,000 h kit and oil. |
| Sandoval Grain Protection | WS-28 | Sat Dec 19 or Mon Dec 28, see letter | 5600 |   |
| Magnolia &amp; Gulf Mutual | WS-02 | Tue Dec 22 or Tue Dec 29, 08:00, see letter | 0 | In the premium. |
| Harwell Gear &amp; Extruder | WS-08 field tech | Mon Dec 21 to 23 or Mon Dec 28 to 30 | 9600 | Only if WS-08 goes ahead. |

## storeroom\_stock\_and\_prices.csv

[Open the file](inputs/storeroom_stock_and_prices.csv) · CSV table, 10 KB

| item\_no | description | on\_hand | min | unit | unit\_cost | vendor | lead\_time\_weeks | bin |
|---|---|---|---|---|---|---|---|---|
| BAG-096 | Filter bag, BH-2, 5-7/8 x 120, antistatic | 10 | 0 | ea | 24.5 | Southern Filter | 4 | G-02 |
| BAG-097 | Cage, BH-2 | 12 | 6 | ea | 31 | Southern Filter | 4 | G-02 |
| BLR-001 | Gauge glass, 5/8 x 12 | 8 | 4 | ea | 12 | Delta Boiler Supply | 2 | B-01 |
| BLR-002 | Gauge glass washer set | 5 | 1 | ea | 3.5 | Delta Boiler Supply | 2 | B-02 |
| BLR-003 | Flame scanner, UV | 6 | 2 | ea | 380 | Delta Boiler Supply | 2 | B-03 |
| BLR-004 | Ignition electrode | 3 | 2 | ea | 44 | Delta Boiler Supply | 2 | B-04 |
| BLR-005 | Steam trap, F&amp;T, 3/4 in. | 6 | 4 | ea | 196 | Delta Boiler Supply | 2 | B-05 |
| BLR-006 | Steam trap, bucket, 3/4 in. | 5 | 4 | ea | 148 | Delta Boiler Supply | 2 | B-06 |
| BLR-007 | Trap strainer, 3/4 in. | 2 | 0 | ea | 38 | Delta Boiler Supply | 2 | B-01 |
| BLR-008 | Blowdown valve repair kit | 1 | 1 | ea | 165 | Delta Boiler Supply | 2 | B-02 |
| BLR-009 | Low-water cutoff gasket | 1 | 2 | ea | 11 | Delta Boiler Supply | 2 | B-03 |
| BLT-020 | V-belt, B52 | 1 | 1 | ea | 14 | Leflore Industrial | 1 | A-01 |
| BLT-021 | V-belt, B68 | 6 | 2 | ea | 16.5 | Leflore Industrial | 1 | A-02 |
| BLT-022 | V-belt, B75 | 0 | 0 | ea | 17.2 | Leflore Industrial | 1 | A-03 |
| BLT-023 | V-belt, B90 | 1 | 2 | ea | 19 | Leflore Industrial | 1 | A-04 |
| BLT-024 | V-belt, C96 | 4 | 1 | ea | 31 | Leflore Industrial | 1 | A-01 |
| BLT-025 | V-belt, C112 | 3 | 0 | ea | 36 | Leflore Industrial | 1 | A-02 |
| BLT-026 | V-belt, 5V710 | 0 | 1 | ea | 44 | Leflore Industrial | 1 | A-03 |
| BLT-027 | V-belt, 5V1060 | 2 | 0 | ea | 66 | Leflore Industrial | 1 | A-04 |
| BLT-028 | V-belt, 3V560 | 1 | 2 | ea | 18 | Leflore Industrial | 1 | A-01 |
| BLT-5V9 | V-belt, 5V900, matched | 6 | 3 | ea | 58 | Leflore Industrial | 1 | A-04 |
| BRG-1001 | Bearing, UCP 207 | 3 | 0 | ea | 29 | Leflore Industrial | 1 | C-01 |
| BRG-1006 | Bearing, UCP 208 | 3 | 0 | ea | 33 | Leflore Industrial | 3 | C-02 |
| BRG-1011 | Bearing, UCP 210 | 5 | 1 | ea | 41 | Leflore Industrial | 1 | C-03 |
| BRG-1016 | Bearing, UCP 215 | 5 | 2 | ea | 88 | Leflore Industrial | 1 | C-04 |
| BRG-1021 | Bearing, UCF 208 | 0 | 0 | ea | 35 | Leflore Industrial | 3 | C-05 |
| BRG-1026 | Bearing, UCF 210 | 2 | 2 | ea | 44 | Leflore Industrial | 1 | C-06 |
| BRG-1031 | Bearing, 6205-2RS/C3 | 2 | 2 | ea | 9 | Leflore Industrial | 2 | C-07 |
| BRG-1036 | Bearing, 6208-2RS/C3 | 3 | 2 | ea | 14 | Leflore Industrial | 1 | C-08 |
| BRG-1041 | Bearing, 6309-2Z/C3 | 3 | 0 | ea | 27 | Leflore Industrial | 1 | C-09 |
| BRG-1046 | Bearing, 6316/C3 | 0 | 1 | ea | 96 | Leflore Industrial | 1 | C-10 |
| BRG-1051 | Bearing, 22216 E | 1 | 2 | ea | 268 | Leflore Industrial | 1 | C-11 |
| BRG-1056 | Bearing, 22312 E/C3 | 6 | 2 | ea | 612 | Leflore Industrial | 1 | C-12 |
| BRG-2220 | Bearing, spherical roller, 22220 E/C3 | 2 | 2 | ea | 486 | Leflore Industrial | 2 | C-14 |
| BRG-2224 | Bearing, spherical roller, 22220 EK/C3 | 0 | 0 | ea | 612 | Leflore Industrial | 5 | - |
| BRG-2230 | Adapter sleeve assembly, SNW-20, 3-7/16 in. | 1 | 0 | ea | 118 | Leflore Industrial | 2 | C-14 |
| BRG-2232 | Seal set, SAF 520, 3-7/16 in. | 2 | 1 | set | 64 | Leflore Industrial | 2 | C-14 |
| CHM-015 | Anti-seize, high temperature, 1 lb | 6 | 3 | can | 22 | Leflore Industrial | 1 | A-11 |
| CHM-041 | Boiler treatment, sulfite, 5 gal | 3 | 2 | pail | 96 | Pinnacle Water | 1 | Boiler house |
| CHN-001 | Roller chain, RC60 10 ft | 4 | 2 | ea | 38 | Leflore Industrial | 1 | C-11 |
| CHN-002 | Roller chain, RC80 10 ft | 3 | 1 | ea | 61 | Leflore Industrial | 1 | C-11 |
| CHN-003 | Roller chain, RC100 10 ft | 4 | 2 | ea | 92 | Leflore Industrial | 1 | C-11 |
| CHN-004 | Roller chain, RC60 link | 2 | 1 | ea | 2.1 | Leflore Industrial | 1 | C-11 |
| CHN-005 | Roller chain, RC80 link | 1 | 1 | ea | 3.4 | Leflore Industrial | 1 | C-11 |
| CHN-078 | Drag chain, RC-1 | 160 | 0 | ft | 38 | Prairie Mill Equipment | 4 | Yard |
| CHN-079 | Connecting link, RC-1 | 8 | 4 | ea | 19 | Prairie Mill Equipment | 4 | C-11 |
| CLR-050 | Cooler grate set with bushings, CL-1 | 0 | 0 | set | 6750 | Harwell Gear &amp; Extruder | 6 | - |
| CPL-220 | Coupling element, HM-1 | 1 | 1 | ea | 340 | Leflore Industrial | 2 | C-09 |
| DRY-031 | Dryer bed plate, perforated | 14 | 10 | ea | 86 | Harwell Gear &amp; Extruder | 5 | F-04 |
| DRY-033 | Bed plate clip | 120 | 50 | ea | 1.1 | Harwell Gear &amp; Extruder | 5 | F-04 |
| ELC-101 | Fuse, FRN-R-30 | 6 | 4 | ea | 11 | Capitol Switchgear | 1 | E-01 |
| ELC-102 | Fuse, FRN-R-60 | 4 | 1 | ea | 19 | Capitol Switchgear | 1 | E-01 |
| ELC-103 | Fuse, FRS-R-100 | 0 | 0 | ea | 41 | Capitol Switchgear | 1 | E-01 |
| ELC-104 | Fuse, FRS-R-200 | 4 | 2 | ea | 88 | Capitol Switchgear | 1 | E-01 |
| ELC-105 | Fuse, KTK-5 | 2 | 1 | ea | 9 | Capitol Switchgear | 1 | E-01 |
| ELC-106 | Fuse, MDL-3 | 3 | 1 | ea | 2.5 | Capitol Switchgear | 1 | E-01 |
| ELC-201 | Starter, size 1, 120 V coil | 1 | 2 | ea | 185 | Capitol Switchgear | 2 | E-02 |
| ELC-202 | Starter, size 2, 120 V coil | 3 | 4 | ea | 265 | Capitol Switchgear | 2 | E-02 |
| ELC-203 | Starter, size 3, 120 V coil | 5 | 2 | ea | 410 | Capitol Switchgear | 2 | E-02 |

… (84 more rows in the original file)
