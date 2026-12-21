# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Corriden\_CTX-5\_manual\_extract\_900-0418.pdf

[Open the file](inputs/Corriden_CTX-5_manual_extract_900-0418.pdf) · PDF, 44 KB

```
--- page 1 of 2 ---
Corriden Power Systems 900-0418 Rev F (extract)
Page 1
Corriden Power Systems
CTX-5 Backup Fuel Cell
Installation and Service Manual
Document 900-0418, Rev F, March 2025. Extract: sections 1.3, 3.4, 6.2, 7.3, 7.6 and 9.2.
1.3 Ratings
Item
Value
Net output
5.0 kW continuous at 54.0 V DC (-48 V nominal plant, positive ground)
Stack
80 cells, 200 cm² active area, reinforced PFSA membrane, Pt/C electrodes
Stack current
110 A at rated output
Parasitic load
approx. 0.36 kW (blower, pump, fan, controls)
Cooling
Liquid, deionized water and glycol, coolant outlet 60 to 68 °C
Cathode air
Filtered ambient air by blower, stoichiometry 2.1
Hydrogen
99.95 % or better, dead-ended with timed purge
Ambient
-40 to 50 °C
3.4 Intake air quality and filter selection
The stack uses outdoor air. Airborne contaminants reach the cathode and reduce stack voltage, and the loss can be
permanent. Air at the stack inlet must stay within Table 3-1 whenever the unit runs.
Table 3-1. Limits at stack inlet
Contaminant
Continuous limit
Ammonia and amines, total
0.1 ppm
Sulfur dioxide and hydrogen sulfide, total
0.02 ppm
Nitrogen oxides, total
0.1 ppm
Particulate
1 µm and larger, 99 % removed
Table 3-2. Filter selection by nearest source. Measure from the cabinet or compound fence to the nearest edge
of the source.
Source
Fit 4410-C if within
Confined livestock feeding, manure storage, livestock runoff pond
1.0 mile
Anhydrous ammonia or other nitrogen fertilizer storage or loading
0.5 mile
Municipal or industrial wastewater plant or lagoon
0.5 mile
Continuous diesel exhaust (rail yard, truck stop, generator plant)
0.1 mile
None of the above within the distance shown
4410-P is sufficient
4410-P removes particulate only. 4410-C adds a two-layer chemical bed, acid-treated for ammonia and amines and
alkaline for acid gases. Both fit the same housing. After fitting 4410-C, set parameter P-31 to 2 so the blower allows
for the extra pressure drop.
Change interval. 4410-P: 12 months. 4410-C: 12 months or 250 run hours, whichever is first. Where the source is
within 0.25 mile, change 4410-C every 6 months.
Repeat the source survey whenever land use near the site changes, and at least every 24 months.

--- page 2 of 2 ---
Corriden Power Systems 900-0418 Rev F (extract)
Page 2
6.2 Codes (extract)
Code
Meaning
Trigger
Controller action
W-20
Stack performance low
Stack below 50.0 V for 5 min on load
Warning only
E-17
Cell group imbalance
Any cell group more than 0.60 V below the mean
for 10 s
Stop
E-21
Low stack voltage
Stack below 46.0 V for 60 s
Stop, transfer to battery, up to
3 restarts
E-24
Low H2 pressure
Manifold below 150 psig
Stop
E-31
High coolant temperature
Outlet above 72 °C
Stop
E-33
Low air flow
More than 10 % below setpoint for 30 s
Stop
E-40
Restart lockout
Third failed restart
Manual reset
7.3 Stack performance
Compare stacks at 65 A with coolant outlet at 60 to 68 °C. A new stack gives 57.0 to 58.5 V. Expected loss in
backup duty is 0.2 to 0.4 V per year. Replace the stack when it is below 53.0 V at 65 A.
7.6 Conditioning after suspected contamination
Run the stack on a bench at 65 A for at least 48 hours with hydrogen and air that meet Table 3-1 and normal
humidification. Record voltage and resistance each hour. Compare polarization curves before and after. The stack
may be returned to service if it holds 53.0 V or more at 65 A. Repeated exposure reduces how much voltage comes
back.
9.2 Stack warranty
Five years or 5,000 run hours from commissioning. The warranty does not cover loss of performance from air or fuel
outside Table 3-1 or section 1.3, or from a filter that does not meet Table 3-2 for the conditions at the site.
```

## FSR-26-1142\_NE-147\_field\_service\_report.pdf

[Open the file](inputs/FSR-26-1142_NE-147_field_service_report.pdf) · PDF, 97 KB

```
--- page 1 of 2 ---
Lodgepole Communications, Field Power. FSR-26-1142
Page 1
Lodgepole Communications
Field Service Report FSR-26-1142
Site
NE-147 Rush Creek, Morrill County
Unit
Corriden CTX-5, S/N CTX5-24-0318
Ticket
INC-60482, site off air 17 Nov 2026 11:19 to 14:52
Technician
Luis Clark, Field Power
On site
Thu 19 Nov 2026, 09:20 to 15:30. Follow-up Tue 1 Dec 2026, 11:10 to 11:50
Last PM before failure
26 Aug 2026 (PM-12), L. Clark
As found
Unit locked out on E-40. Site on utility. No visible damage, no ice in the intake or exhaust, cabinet dry. H2 packs
had plenty left (1,400 psig). Batteries back on float.
Checks before the stack came out
Item
Reading
Limit (manual)
Intake filter, 4410-P, pressure drop at 200 slpm
0.4 kPa
1.5 kPa max
Cathode blower, flow at 200 slpm command
198 slpm
±5 %
Coolant level / conductivity
Full / 1.8 µS/cm
5 µS/cm max
Coolant pump, fan
Both run, no noise
H2 supply after regulator
6.2 psig
5 to 8 psig
Anode purge valve
Opens and closes every cycle, 10 of
10
H2 leak check, all fittings
None found
none
DC/DC converter output, on test load
54.0 V, 94 % efficient
53.5 to 54.5 V
Cell voltage harness
All 8 groups reading, plugs tight
Tried one manual start at 10:05 on its own air. Took the load at 47.5 V and was dropping, so I stopped it at 12
minutes and went ahead with the swap. Drained the condensate trap into lab bottles first.
Work done
Stack 80K-11762 out, new stack 80K-13409 in. New intake filter fitted, 4410-P, because that is the only type Sidney
stocks. 4410-C ordered through Alice Cooper, two pieces, due 14 December. Both H2 packs swapped. One hour
on load, 57.5 V (V65) at the end. Unit back in AUTO 15:05. Old stack and old filter to the Power Shop.
Air readings
There was a strong ammonia smell at the gate. There are cattle pens NW of us that were not stocked the last time I
was here. I ran detector tubes (T-0253, 0.25 to 3 ppm, ±15 %).
Point
Where
19 Nov, NW 6 mph
1 Dec, NW 9 mph
R1
At the fuel cell intake louver
2.5 ppm
1.8 ppm
R2
Pen fence, side nearest us
over 3 ppm (off scale)
not taken
R3
Far side of the pens, upwind
under 0.25 ppm
not taken

--- page 2 of 2 ---
Lodgepole Communications, Field Power. FSR-26-1142
Page 2
Site sketch
Other notes
Pens. Yard manager at Tri-Butte Feeders says the first cattle went in on 14 September 2026 and they are at about
4,000 head now. They plan to stay full year-round. The pens were being built when I did the August PM. There is no
line on the PM form for neighbors, so I did not write it up.
Siting survey. The site file has the survey from 22 January 2024. Nearest feedlot then was 2.3 miles. Filter 4410-P
was picked from that. Nobody has redone it since.
Weather on the two long runs (Alliance airport observations). 20 to 21 October: clear, wind N to NW 3 to 8 mph.
16 to 17 November: freezing drizzle and fog, wind NW 4 to 7 mph, 27 to 31 °F.
H2 packs at NE-147. Swapped 12 October (lot H2-26-0931), 26 October (lot H2-26-1007), 19 November (lot
H2-26-1088).
Lab samples. 147-W1 from the condensate trap here, 19 November. 112-W1 from the condensate trap at NE-112
Sand Draw, 20 November, for comparison. Field blank 147-FB. Dropped at Platte Analytical the same day as the
NE-112 stop.
Signed: L. Clark, 2 December 2026
```

## Fuel\_cell\_site\_list\_2026-12.xlsx

[Open the file](inputs/Fuel_cell_site_list_2026-12.xlsx) · Excel workbook, 10 KB

**Sheet: Fuel cell sites**

| Fuel cell site list, Corriden CTX-5 units |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Maintained by J. Banks, Site Records. Distances re-measured from October 2026 aerial imagery and county permit maps, compound fence to nearest edge of source, 4 Dec 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Name | County | Commissioned | Intake filter fitted | Nearest air-quality source | Distance (mi) | Stack hours | V65 at commissioning | V65, exercise of 9 Dec 2026 | Storm run 16-17 Nov (h) | V65 at 30 min | V65 at end | Last PM | Remarks |
| NE-101 | Potter North | Cheyenne | 2022-06 | 4410-P | Feedlot | 3.4 | 175 | 57.7 | 56.4 |   |   |   | 2026-09 |   |
| NE-102 | Dix | Kimball | 2022-06 | 4410-P | Grain elevator | 0.8 | 154 | 57.4 | 56.2 |   |   |   | 2026-10 |   |
| NE-104 | Bushnell | Kimball | 2022-07 | 4410-P | None within 5 mi |   | 169 | 57.3 | 56.2 |   |   |   | 2026-08 | Gate code changed, see Banks |
| NE-105 | Harrisburg | Banner | 2022-07 | 4410-P | Feedlot | 2.2 | 157 | 57.9 | 56.8 |   |   |   | 2026-09 |   |
| NE-107 | Flowerfield | Banner | 2022-08 | 4410-P | None within 5 mi |   | 167 | 57.5 | 56.3 |   |   |   | 2026-10 |   |
| NE-108 | Minatare South | Scotts Bluff | 2022-08 | 4410-C | Feedlot | 0.3 | 162 | 57.5 | 56.4 | 12.4 | 56.5 | 56.4 | 2026-08 | Chemical filter since commissioning |
| NE-109 | Lake Alice | Scotts Bluff | 2022-09 | 4410-C | Feedlot | 0.7 | 124 | 57.6 | 56.5 |   |   |   | 2026-09 |   |
| NE-110 | Stegall | Scotts Bluff | 2022-09 | 4410-P | Feedlot | 1.6 | 141 | 57.7 | 56.6 |   |   |   | 2026-10 |   |
| NE-111 | Gurley | Cheyenne | 2022-10 | 4410-P | Anhydrous ammonia storage | 0.7 | 148 | 57.5 | 56.5 |   |   |   | 2026-08 |   |
| NE-112 | Sand Draw | Cheyenne | 2024-02 | 4410-P | Feedlot | 4.8 | 178 | 57.6 | 56.9 | 17.6 | 56.9 | 56.9 | 2026-09 |   |
| NE-113 | Dalton | Cheyenne | 2022-10 | 4410-P | Grain elevator | 0.4 | 173 | 57.4 | 56.3 | 3.9 | 56.4 | 56.3 | 2026-10 |   |
| NE-115 | Lodgepole East | Cheyenne | 2022-11 | 4410-P | Feedlot | 2.9 | 136 | 57.6 | 56.6 |   |   |   | 2026-08 |   |
| NE-116 | Chappell | Deuel | 2022-11 | 4410-C | Feedlot | 0.5 | 132 | 57.2 | 56.2 |   |   |   | 2026-09 |   |
| NE-118 | Big Springs | Deuel | 2023-04 | 4410-P | Feedlot | 0.6 | 146 | 57.3 | 56.4 |   |   |   | 2026-10 |   |
| NE-119 | Julesburg Road | Deuel | 2023-04 | 4410-P | Interstate truck stop | 0.6 | 151 | 57.4 | 56.4 |   |   |   | 2026-08 |   |
| NE-120 | Oshkosh | Garden | 2023-04 | 4410-P | Municipal wastewater lagoon | 1.2 | 156 | 57.5 | 56.7 |   |   |   | 2026-09 |   |
| NE-121 | Lewellen | Garden | 2023-05 | 4410-P | Feedlot | 1.8 | 115 | 57.5 | 56.7 |   |   |   | 2026-10 |   |
| NE-122 | Ash Hollow | Garden | 2023-05 | 4410-P | None within 5 mi |   | 155 | 57.4 | 56.5 |   |   |   | 2026-08 |   |
| NE-124 | Lisco | Garden | 2023-05 | 4410-P | Feedlot | 2.4 | 129 | 57.5 | 56.5 |   |   |   | 2026-09 |   |
| NE-125 | Broadwater | Morrill | 2023-06 | 4410-P | Feedlot | 1.3 | 114 | 57.2 | 56.4 | 8.8 | 56.5 | 56.4 | 2026-10 |   |
| NE-126 | Bridgeport West | Morrill | 2023-06 | 4410-P | Feedlot | 0.22 | 136 | 57.3 | 54.3 | 6.1 | 54.9 | 54.4 | 2026-08 | Feedlot added east pens 2025. Filter is as commissioned |
| NE-127 | Bayard | Morrill | 2023-06 | 4410-C | Beet pile and lime pond | 0.4 | 151 | 57.6 | 56.6 |   |   |   | 2026-09 | C fitted 2024 after odor complaint |
| NE-129 | Angora Hill | Morrill | 2023-07 | 4410-P | None within 5 mi |   | 137 | 57.6 | 56.8 | 7.3 | 56.9 | 56.8 | 2026-10 |   |
| NE-130 | Alliance South | Box Butte | 2023-07 | 4410-P | Rail yard | 0.9 | 146 | 57.4 | 56.4 |   |   |   | 2026-08 |   |
| NE-131 | Hemingford | Box Butte | 2023-08 | 4410-C | Anhydrous ammonia storage | 0.3 | 120 | 57.5 | 56.6 |   |   |   | 2026-09 |   |
| NE-132 | Berea | Box Butte | 2023-08 | 4410-P | Feedlot | 2.7 | 112 | 57.4 | 56.6 |   |   |   | 2026-10 |   |
| NE-133 | Letan | Box Butte | 2023-08 | 4410-P | Anhydrous ammonia storage | 0.4 | 116 | 57.7 | 55.6 |   |   |   | 2026-08 | Co-op tank yard opened spring 2025 |
| NE-134 | Marsland | Dawes | 2023-09 | 4410-P | None within 5 mi |   | 151 | 57.3 | 56.6 |   |   |   | 2026-09 |   |
| NE-136 | Chadron Table | Dawes | 2023-09 | 4410-P | Municipal wastewater lagoon | 2 | 128 | 57.6 | 56.8 |   |   |   | 2026-10 |   |
| NE-137 | Dunlap | Dawes | 2023-10 | 4410-P | None within 5 mi |   | 133 | 57.4 | 56.5 |   |   |   | 2026-08 |   |
| NE-138 | Hay Springs | Sheridan | 2023-10 | 4410-P | Anhydrous ammonia storage | 1.1 | 133 | 57.7 | 56.8 |   |   |   | 2026-09 |   |
| NE-139 | Rushville | Sheridan | 2023-10 | 4410-P | Livestock runoff holding pond | 0.8 | 126 | 57.5 | 56.7 |   |   |   | 2026-10 | Pond is across county road |
| NE-141 | Antioch | Sheridan | 2023-11 | 4410-P | None within 5 mi |   | 101 | 57.4 | 56.5 |   |   |   | 2026-08 | 4WD only Nov to Apr |
| NE-142 | Lakeside | Sheridan | 2023-11 | 4410-P | Feedlot | 5 | 136 | 57.6 | 56.9 |   |   |   | 2026-09 |   |
| NE-144 | Agate | Sioux | 2024-01 | 4410-P | None within 5 mi |   | 118 | 57.5 | 56.8 |   |   |   | 2026-10 |   |
| NE-145 | Mitchell North | Scotts Bluff | 2024-01 | 4410-P | Feedlot | 1.4 | 111 | 57.6 | 56.8 |   |   |   | 2026-08 |   |
| NE-147 | Rush Creek | Morrill | 2024-03 | 4410-P | Feedlot | 0.16 | 2.5 | 57.6 | 57.2 | 14.6 | 52 | 47.5 | 2026-08 | Stack replaced 19 Nov 2026 (was 80K-11762). V65 and hours are the new stack. INC-60482 |
| NE-148 | Courthouse Rock | Morrill | 2024-04 | 4410-P | Feedlot | 2.1 | 109 | 57.8 | 57.2 | 11 | 57.3 | 57.2 | 2026-10 |   |
| NE-150 | Sunol | Cheyenne | 2024-05 | 4410-P | Grain elevator | 0.5 | 131 | 57.3 | 56.6 | 5.2 | 56.7 | 56.6 | 2026-08 |   |
| NE-152 | Gering East | Scotts Bluff | 2024-06 | 4410-P | Municipal wastewater lagoon | 0.3 | 131 | 57.6 | 56.8 |   |   |   | 2026-09 |   |
| NE-154 | Lorenzo | Cheyenne | 2024-08 | 4410-P | None within 5 mi |   | 119 | 57.6 | 56.9 |   |   |   | 2026-10 |   |
| NE-155 | Paxton Road | Keith | 2024-09 | 4410-P | Feedlot | 0.9 | 98 | 57.4 | 56.8 |   |   |   | 2026-08 | Permit maps show pens built 2025 |

**Sheet: Parts and rates**

| Item | Part no. | Unit | Price (USD) | Note |
|---|---|---|---|---|
| Intake filter, particulate | 4410-P | each | 58 | 14 in stock, Sidney |
| Intake filter, chemical + particulate | 4410-C | each | 412 | 0 in stock. 2 on PO 88213 for NE-147, due 14 Dec. Supplier lead time 10 working days |
| Filter change, field labor and mileage |   | per change | 285 | Flat internal rate. Use for every filter change, first fit or repeat |
| Stack, CTX-5, 80 cell, new | 80K | each | 9850 | 1 in stock after the NE-147 change |
| Stack change, field labor and mileage |   | per change | 760 | Flat internal rate |
| Ammonia detector tubes, 0.25 to 3 ppm | T-0253 | box of 10 | 79 | 1 box in stock, 6 tubes left |
| Bench conditioning, 48 h |   | per stack | 540 | Power Shop charge |
| Prices from A. Cooper, Supply Chain, 8 Dec 2026 |   |   |   |   |

## Hydrogen\_certificates\_Oct-Nov\_2026.pdf

[Open the file](inputs/Hydrogen_certificates_Oct-Nov_2026.pdf) · PDF, 41 KB

```
Wildcat Hills Gas & Welding Supply. PO 87940
Page 1
Wildcat Hills Gas & Welding Supply
Gering, Nebraska
Hydrogen Certificate of Conformance, packs delivered to Lodgepole Communications
Product
Hydrogen, compressed, Grade 4.5 (99.995 % min), 8-pack, 49 L cylinders
Customer PO
87940 (standing order)
Issued
7 December 2026, at request of A. Cooper
Constituent
Spec (ppm mol)
Lot H2-26-0931
filled 5 Oct 2026
Lot H2-26-1007
filled 21 Oct 2026
Lot H2-26-1088
filled 12 Nov 2026
Hydrogen purity
99.995 % min
99.998 %
99.998 %
99.998 %
Water
5 max
1.4
1.1
1.6
Oxygen + argon
5 max
1.0
1.2
1.5
Nitrogen
20 max
9
8
11
Total hydrocarbons (as CH4)
1 max
0.2
0.2
0.3
Carbon monoxide
0.2 max
<0.05
<0.05
<0.05
Carbon dioxide
1 max
0.1
0.1
0.1
Total sulfur
0.004 max
<0.001
<0.001
<0.001
Ammonia
0.1 max
<0.02
<0.02
<0.02
Deliveries
Date
Site
Lot
Packs
12 Oct 2026
NE-147 Rush Creek
H2-26-0931
2
26 Oct 2026
NE-147 Rush Creek
H2-26-1007
2
27 Oct 2026
NE-112 Sand Draw
H2-26-1007
2
19 Nov 2026
NE-147 Rush Creek
H2-26-1088
2
23 Nov 2026
NE-112 Sand Draw
H2-26-1088
2
One cylinder per lot sampled after fill. Trace sulfur and ammonia by gas chromatography and cavity ring-down at
the fill plant.
Quality desk, Wildcat Hills Gas & Welding Supply
```

## NE147\_PowerWatch\_export.xlsx

[Open the file](inputs/NE147_PowerWatch_export.xlsx) · Excel workbook, 68 KB

**Sheet: Site**

| Export | PowerWatch site export, NE-147 Rush Creek |
|---|---|
| Exported | 2026-12-10 14:22 by A. Edwards (NOC) |
| County | Morrill, NE |
| Unit | Corriden CTX-5 backup fuel cell, S/N CTX5-24-0318 |
| Stack (to 2026-11-19) | S/N 80K-11762, 80 cells, installed at commissioning 2024-03-14 |
| Stack (from 2026-11-19) | S/N 80K-13409, 80 cells, new |
| Fuel storage | 16 x 49 L cylinders (two 8-packs), common manifold |
| Batteries | 2 strings x 190 Ah VRLA (8 h rate), 48 V nominal, low-voltage disconnect 43.2 V |
| Site load | approx. 3.1 kW DC, 3-sector macro site with microwave backhaul |
| Intake filter on file | 4410-P |
| Times | Local time (Mountain). Run logs are 5-minute instantaneous samples; 15-minute after fuel cell shutdown. |
| V65 | Stack voltage corrected by PowerWatch to 65 A: V65 = V + 0.11 x (I - 65) |
| Cell groups | CG1 to CG8 are 10 cells each, CG1 at the gas inlet end |
| Weekly exercise | Wednesday 10:00, 30 min at site load. Reading taken at minute 25. PASS = stack at or above 50.0 V and no E-code. |

**Sheet: Event log**

| Time | Code | Text | NOC note |
|---|---|---|---|
| 2026-10-12 13:25 | F-03 | H2 manifold isolated / repressurized | Pack swap ahead of planned outage, L. Clark |
| 2026-10-20 07:57 | U-01 | Utility AC lost | Planned, High Butte PPD notice 26-118 |
| 2026-10-20 07:58 | S-10 | Fuel cell on load |   |
| 2026-10-21 15:10 | U-02 | Utility AC restored |   |
| 2026-10-21 15:11 | S-12 | Fuel cell normal stop |   |
| 2026-10-26 11:40 | F-03 | H2 manifold isolated / repressurized | Pack swap, L. Clark |
| 2026-11-16 16:24 | U-01 | Utility AC lost | Area outage, ice on lines. 9 fuel cell sites on load by 17:30 |
| 2026-11-16 16:25 | S-10 | Fuel cell on load |   |
| 2026-11-16 20:35 | W-20 | Stack performance low (below 50.0 V for 5 min) | Minor alarm. Acknowledged, logged to watch list. No call-out, W-20 is not a call-out alarm |
| 2026-11-17 07:02 | E-21 | Low stack voltage (below 46.0 V for 60 s). Load transferred to battery | Major alarm. L. Clark called 07:09. Highway 385 closed for ice |
| 2026-11-17 07:12 | S-11 | Auto restart 1 of 3 |   |
| 2026-11-17 07:16 | E-21 | Low stack voltage |   |
| 2026-11-17 07:26 | S-11 | Auto restart 2 of 3 |   |
| 2026-11-17 07:28 | E-21 | Low stack voltage |   |
| 2026-11-17 07:38 | S-11 | Auto restart 3 of 3 |   |
| 2026-11-17 07:40 | E-21 | Low stack voltage |   |
| 2026-11-17 07:41 | E-40 | Restart lockout. Manual reset required |   |
| 2026-11-17 11:19 | B-05 | Battery low-voltage disconnect, 43.2 V. Site load dropped | Site off air, all 3 sectors and backhaul. Ticket INC-60482 |
| 2026-11-17 14:46 | U-02 | Utility AC restored | Site back on air 14:52 |
| 2026-11-19 09:31 | M-01 | Manual mode | L. Clark on site |
| 2026-11-19 10:05 | S-10 | Fuel cell on load, manual test |   |
| 2026-11-19 10:17 | S-12 | Fuel cell manual stop | Stack voltage falling, stopped by L. Clark |
| 2026-11-19 13:20 | M-02 | Stack S/N changed to 80K-13409 |   |
| 2026-11-19 13:48 | S-10 | Fuel cell on load, manual test 60 min | V65 57.5 at end of test |
| 2026-11-19 14:55 | F-03 | H2 manifold isolated / repressurized | Pack swap, L. Clark |
| 2026-11-19 15:05 | M-03 | Auto mode restored |   |

**Sheet: Extended runs**

| Start | Duration (h) | Reason | V65 after 30 min | V65 at end | Ended by |
|---|---|---|---|---|---|
| 2024-07-09 18:42 | 4.2 | Utility outage, thunderstorm | 57.5 | 57.4 | Utility restored |
| 2025-01-18 02:10 | 9.6 | Utility outage, wind | 57.3 | 57.3 | Utility restored |
| 2025-06-21 21:05 | 6.8 | Utility outage, hail | 57.2 | 57.2 | Utility restored |
| 2026-04-03 23:31 | 11.3 | Utility outage, spring blizzard | 57 | 57 | Utility restored |
| 2026-10-20 07:58 | 31.2 | High Butte PPD planned outage, line rebuild | 56.4 | 51.3 | Utility restored |
| 2026-11-16 16:25 | 14.6 | Utility outage, freezing drizzle and ice | 52 | 47.5 | E-21 low stack voltage |

**Sheet: Exercise history**

| Date | Stack S/N | Stack V | Stack A | V65 | Coolant out (°C) | H2 manifold (psig) | Stack hours (h) | Result | Remark |
|---|---|---|---|---|---|---|---|---|---|
| 2024-03-20 | 80K-11762 | 58.05 | 61.5 | 57.66 | 61.1 | 2270 | 6.5 | PASS |   |
| 2024-03-27 | 80K-11762 | 57.86 | 62.5 | 57.59 | 61.3 | 2240 | 7 | PASS |   |
| 2024-04-03 | 80K-11762 | 57.72 | 63.6 | 57.57 | 60.7 | 2220 | 7.5 | PASS |   |
| 2024-04-10 | 80K-11762 | 58.13 | 60.7 | 57.66 | 62.8 | 2200 | 8 | PASS |   |
| 2024-04-17 | 80K-11762 | 57.72 | 63 | 57.5 | 60.3 | 2180 | 8.5 | PASS |   |
| 2024-04-24 | 80K-11762 | 57.91 | 62.4 | 57.62 | 61.5 | 2150 | 9 | PASS |   |
| 2024-05-01 | 80K-11762 | 57.9 | 62.4 | 57.61 | 59.3 | 2130 | 9.5 | PASS |   |
| 2024-05-08 | 80K-11762 | 58 | 61.9 | 57.66 | 60.6 | 2110 | 10 | PASS |   |
| 2024-05-15 | 80K-11762 | 57.78 | 62.7 | 57.53 | 61.1 | 2080 | 10.5 | PASS |   |
| 2024-05-22 | 80K-11762 | 57.77 | 63.2 | 57.57 | 60.7 | 2060 | 11 | PASS |   |
| 2024-05-29 | 80K-11762 | 57.76 | 63.3 | 57.57 | 61.3 | 2040 | 11.5 | PASS |   |
| 2024-06-05 | 80K-11762 | 58.01 | 61.1 | 57.58 | 60.4 | 2010 | 12 | PASS |   |
| 2024-06-12 | 80K-11762 | 57.77 | 63.3 | 57.58 | 60.8 | 1990 | 12.5 | PASS |   |
| 2024-06-19 | 80K-11762 | 57.49 | 64.8 | 57.47 | 59.2 | 1970 | 13 | PASS |   |
| 2024-06-26 | 80K-11762 | 57.69 | 63.1 | 57.48 | 60.7 | 1940 | 13.5 | PASS |   |
| 2024-07-03 | 80K-11762 | 57.86 | 62.2 | 57.55 | 60.8 | 1920 | 14 | PASS |   |
| 2024-07-10 | 80K-11762 | 57.59 | 63.4 | 57.41 | 60.6 | 1690 | 18.7 | PASS |   |
| 2024-07-17 | 80K-11762 | 57.58 | 63.5 | 57.41 | 62.1 | 1670 | 19.2 | PASS |   |
| 2024-07-24 | 80K-11762 | 57.7 | 62.6 | 57.44 | 62.7 | 1640 | 19.7 | PASS |   |
| 2024-07-31 | 80K-11762 | 57.7 | 64 | 57.59 | 61.1 | 1620 | 20.2 | PASS |   |
| 2024-08-07 | 80K-11762 | 57.58 | 64.1 | 57.48 | 60.5 | 1600 | 20.7 | PASS |   |
| 2024-08-14 | 80K-11762 | 57.71 | 63.3 | 57.52 | 61.4 | 1570 | 21.2 | PASS |   |
| 2024-08-21 | 80K-11762 | 57.63 | 63.6 | 57.48 | 59.7 | 1550 | 21.7 | PASS |   |
| 2024-08-28 | 80K-11762 | 57.62 | 64.2 | 57.53 | 60.9 | 1530 | 22.2 | PASS | PM-6 done 8/27 |
| 2024-09-04 | 80K-11762 | 57.8 | 62.2 | 57.49 | 60.7 | 1500 | 22.7 | PASS |   |
| 2024-09-11 | 80K-11762 | 57.72 | 63.3 | 57.53 | 62 | 1480 | 23.2 | PASS |   |
| 2024-09-18 | 80K-11762 | 57.54 | 64.1 | 57.44 | 60.3 | 1460 | 23.7 | PASS |   |
| 2024-09-25 | 80K-11762 | 57.91 | 60.6 | 57.43 | 60 | 1440 | 24.2 | PASS |   |
| 2024-10-02 | 80K-11762 | 57.68 | 62.6 | 57.42 | 59.8 | 1410 | 24.7 | PASS |   |
| 2024-10-09 | 80K-11762 | 57.64 | 63.3 | 57.45 | 62.2 | 1390 | 25.2 | PASS |   |
| 2024-10-16 | 80K-11762 | 57.41 | 64.6 | 57.37 | 60.6 | 1370 | 25.7 | PASS |   |
| 2024-10-23 | 80K-11762 | 57.6 | 64 | 57.49 | 61.3 | 1340 | 26.2 | PASS |   |
| 2024-10-30 | 80K-11762 | 57.64 | 63.6 | 57.49 | 61.6 | 1320 | 26.7 | PASS |   |
| 2024-11-06 | 80K-11762 | 57.57 | 64.4 | 57.5 | 60.9 | 1300 | 27.2 | PASS |   |
| 2024-11-13 | 80K-11762 | 57.52 | 63.4 | 57.34 | 60.8 | 1280 | 27.7 | PASS |   |
| 2024-11-20 | 80K-11762 | 57.77 | 61.9 | 57.43 | 62 | 1250 | 28.2 | PASS |   |
| 2024-11-27 | 80K-11762 | 57.48 | 63.8 | 57.35 | 61.4 | 1230 | 28.7 | PASS |   |
| 2024-12-04 | 80K-11762 | 57.63 | 62.9 | 57.4 | 62.3 | 1210 | 29.2 | PASS |   |
| 2024-12-11 | 80K-11762 | 57.97 | 61.2 | 57.55 | 60.6 | 1180 | 29.7 | PASS |   |
| 2024-12-18 | 80K-11762 | 57.51 | 63.4 | 57.33 | 61.1 | 1160 | 30.2 | PASS |   |
| 2024-12-25 | 80K-11762 | 57.6 | 62.7 | 57.35 | 61 | 1140 | 30.7 | PASS |   |
| 2025-01-01 | 80K-11762 | 57.55 | 63.4 | 57.37 | 61.6 | 1110 | 31.2 | PASS |   |
| 2025-01-08 | 80K-11762 | 57.79 | 60.7 | 57.32 | 59.7 | 1090 | 31.7 | PASS |   |
| 2025-01-15 | 80K-11762 | 57.46 | 64 | 57.35 | 60.6 | 1070 | 32.2 | PASS |   |
| 2025-01-22 | 80K-11762 | 57.52 | 64.3 | 57.44 | 61.2 | 2260 | 42.3 | PASS | H2 packs swapped 1/21 |
| 2025-01-29 | 80K-11762 | 57.64 | 62.3 | 57.34 | 60.5 | 2230 | 42.8 | PASS |   |
| 2025-02-05 | 80K-11762 | 57.39 | 64.1 | 57.29 | 61 | 2210 | 43.3 | PASS |   |
| 2025-02-12 | 80K-11762 | 57.42 | 63.9 | 57.3 | 60.2 | 2190 | 43.8 | PASS |   |
| 2025-02-19 | 80K-11762 | 57.69 | 61.4 | 57.29 | 59.7 | 2170 | 44.3 | PASS |   |
| 2025-02-26 | 80K-11762 | 57.61 | 62.8 | 57.37 | 60.8 | 2140 | 44.8 | PASS |   |
| 2025-03-05 | 80K-11762 | 57.78 | 61.9 | 57.44 | 60.6 | 2120 | 45.3 | PASS |   |
| 2025-03-12 | 80K-11762 | 57.55 | 62.6 | 57.29 | 60.6 | 2100 | 45.8 | PASS | PM-6 done 3/11 |
| 2025-03-19 | 80K-11762 | 57.57 | 63 | 57.35 | 60.2 | 2070 | 46.3 | PASS |   |
| 2025-03-26 | 80K-11762 | 57.79 | 61.7 | 57.43 | 60.6 | 2050 | 46.8 | PASS |   |
| 2025-04-02 | 80K-11762 | 57.38 | 64.2 | 57.29 | 61.6 | 2030 | 47.3 | PASS |   |
| 2025-04-09 | 80K-11762 | 57.44 | 63.1 | 57.23 | 60.1 | 2000 | 47.8 | PASS |   |
| 2025-04-16 | 80K-11762 | 57.52 | 64.2 | 57.43 | 61 | 1980 | 48.3 | PASS |   |
| 2025-04-23 | 80K-11762 | 57.74 | 61.8 | 57.39 | 60.8 | 1960 | 48.8 | PASS |   |
| 2025-04-30 | 80K-11762 | 57.35 | 64.6 | 57.31 | 61.6 | 1940 | 49.3 | PASS |   |

… (84 more rows in the original file)

**Sheet: Run 2026-10-20**

| Time | State | Stack V | Stack A | Stack gross kW | DC bus V | DC load kW | Coolant out (°C) | Cathode air (slpm) | Intake air (°C) | H2 manifold (psig) | CG1 V | CG2 V | CG3 V | CG4 V | CG5 V |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-10-20 07:58 | RUN | 55.33 | 65.3 | 3.62 | 54 | 3.06 | 30.1 | 181 | 6.6 | 2310 | 6.94 | 6.88 | 6.93 | 6.96 | 6.9 |
| 2026-10-20 08:03 | RUN | 56.02 | 64.2 | 3.59 | 54 | 3.04 | 46.1 | 179 | 6.5 | 2310 | 7.02 | 6.97 | 7.01 | 7.06 | 6.99 |
| 2026-10-20 08:08 | RUN | 56.26 | 64.3 | 3.62 | 54 | 3.06 | 55.3 | 178 | 6.7 | 2300 | 7.07 | 7.01 | 7.05 | 7.07 | 7 |
| 2026-10-20 08:13 | RUN | 56.39 | 63.9 | 3.6 | 54 | 3.05 | 59 | 179 | 6.9 | 2300 | 7.06 | 7.02 | 7.07 | 7.09 | 7.02 |
| 2026-10-20 08:18 | RUN | 56.4 | 64.3 | 3.63 | 54 | 3.07 | 60.9 | 179 | 7 | 2290 | 7.08 | 7.01 | 7.06 | 7.1 | 7.03 |
| 2026-10-20 08:23 | RUN | 56.42 | 64.3 | 3.63 | 54 | 3.07 | 62.3 | 181 | 7.2 | 2290 | 7.08 | 7.02 | 7.05 | 7.1 | 7.03 |
| 2026-10-20 08:28 | RUN | 56.45 | 64.2 | 3.63 | 54 | 3.07 | 63 | 179 | 7.3 | 2290 | 7.08 | 7.03 | 7.07 | 7.1 | 7.03 |
| 2026-10-20 08:33 | RUN | 56.53 | 63.6 | 3.59 | 54 | 3.04 | 63.4 | 179 | 7.4 | 2280 | 7.09 | 7.04 | 7.08 | 7.1 | 7.03 |
| 2026-10-20 08:38 | RUN | 56.48 | 64 | 3.62 | 54 | 3.06 | 63.8 | 179 | 7.4 | 2280 | 7.08 | 7.02 | 7.08 | 7.11 | 7.03 |
| 2026-10-20 08:43 | RUN | 56.53 | 63.6 | 3.59 | 54 | 3.04 | 63.6 | 177 | 7.6 | 2270 | 7.09 | 7.03 | 7.08 | 7.11 | 7.04 |
| 2026-10-20 08:48 | RUN | 56.51 | 63.8 | 3.6 | 54 | 3.05 | 63.9 | 178 | 7.9 | 2270 | 7.08 | 7.03 | 7.08 | 7.11 | 7.04 |
| 2026-10-20 08:53 | RUN | 56.5 | 64 | 3.62 | 54 | 3.06 | 63.6 | 179 | 7.6 | 2270 | 7.08 | 7.03 | 7.07 | 7.1 | 7.04 |
| 2026-10-20 08:58 | RUN | 56.45 | 64 | 3.62 | 54 | 3.06 | 64 | 179 | 8.1 | 2260 | 7.08 | 7.01 | 7.07 | 7.09 | 7.03 |
| 2026-10-20 09:03 | RUN | 56.52 | 63.8 | 3.6 | 53.9 | 3.05 | 64.3 | 176 | 8.1 | 2260 | 7.09 | 7.02 | 7.08 | 7.11 | 7.06 |
| 2026-10-20 09:08 | RUN | 56.39 | 64.5 | 3.64 | 54 | 3.08 | 64.2 | 179 | 8.7 | 2250 | 7.09 | 7.01 | 7.06 | 7.09 | 7.03 |
| 2026-10-20 09:13 | RUN | 56.33 | 64.6 | 3.64 | 54 | 3.08 | 63.9 | 180 | 8.5 | 2250 | 7.05 | 7.01 | 7.05 | 7.08 | 7.02 |
| 2026-10-20 09:18 | RUN | 56.33 | 64.2 | 3.62 | 54 | 3.06 | 63.6 | 180 | 8.5 | 2240 | 7.06 | 7.02 | 7.06 | 7.08 | 7.01 |
| 2026-10-20 09:23 | RUN | 56.28 | 64.2 | 3.62 | 54 | 3.06 | 64 | 179 | 8.8 | 2240 | 7.04 | 7.02 | 7.04 | 7.07 | 7.02 |
| 2026-10-20 09:28 | RUN | 56.19 | 64.7 | 3.64 | 53.9 | 3.08 | 64.2 | 180 | 8.8 | 2240 | 7.05 | 7 | 7.04 | 7.06 | 7.01 |
| 2026-10-20 09:33 | RUN | 56.21 | 64.5 | 3.63 | 54 | 3.07 | 64.3 | 179 | 9 | 2230 | 7.05 | 6.98 | 7.06 | 7.07 | 7 |
| 2026-10-20 09:38 | RUN | 56.13 | 65 | 3.65 | 54 | 3.09 | 63.9 | 182 | 9.1 | 2230 | 7.04 | 6.99 | 7.02 | 7.05 | 6.99 |
| 2026-10-20 09:43 | RUN | 56.16 | 64.8 | 3.64 | 54 | 3.08 | 63.7 | 182 | 9.6 | 2220 | 7.04 | 6.98 | 7.03 | 7.06 | 6.99 |
| 2026-10-20 09:48 | RUN | 56.18 | 64.7 | 3.64 | 54 | 3.08 | 63.9 | 183 | 9.4 | 2220 | 7.04 | 6.99 | 7.04 | 7.06 | 7 |
| 2026-10-20 09:53 | RUN | 56.17 | 64.6 | 3.63 | 54 | 3.07 | 63.9 | 179 | 9.5 | 2210 | 7.04 | 6.98 | 7.04 | 7.07 | 7 |
| 2026-10-20 09:58 | RUN | 56.15 | 65 | 3.65 | 54 | 3.09 | 63.2 | 182 | 9.6 | 2210 | 7.05 | 6.98 | 7.03 | 7.07 | 7 |
| 2026-10-20 10:03 | RUN | 56.09 | 64.8 | 3.64 | 54 | 3.08 | 64.3 | 182 | 10.1 | 2210 | 7.03 | 6.99 | 7.01 | 7.06 | 6.99 |
| 2026-10-20 10:08 | RUN | 56.12 | 64.8 | 3.64 | 54 | 3.08 | 64.2 | 179 | 10.1 | 2200 | 7.04 | 7 | 7.01 | 7.05 | 7 |
| 2026-10-20 10:13 | RUN | 56.11 | 64.8 | 3.64 | 54 | 3.08 | 64 | 183 | 10.2 | 2200 | 7.04 | 6.97 | 7.02 | 7.06 | 7 |
| 2026-10-20 10:18 | RUN | 56.05 | 65.1 | 3.65 | 54 | 3.09 | 63.9 | 179 | 10.4 | 2190 | 7.03 | 6.97 | 7.02 | 7.04 | 6.98 |
| 2026-10-20 10:23 | RUN | 56.01 | 65.3 | 3.66 | 54 | 3.1 | 64.4 | 181 | 10.1 | 2190 | 7.03 | 6.96 | 7.01 | 7.04 | 6.99 |
| 2026-10-20 10:28 | RUN | 56.02 | 65.1 | 3.65 | 54 | 3.09 | 63.9 | 183 | 10.7 | 2180 | 7.02 | 6.97 | 7 | 7.04 | 6.98 |
| 2026-10-20 10:33 | RUN | 55.98 | 65.2 | 3.65 | 54 | 3.09 | 64.2 | 182 | 10.6 | 2180 | 7.01 | 6.96 | 7 | 7.05 | 6.99 |
| 2026-10-20 10:38 | RUN | 55.97 | 65.5 | 3.67 | 54 | 3.11 | 64.3 | 183 | 10.9 | 2180 | 7.01 | 6.95 | 7 | 7.04 | 6.99 |
| 2026-10-20 10:43 | RUN | 55.93 | 65.8 | 3.68 | 54 | 3.12 | 63.9 | 184 | 11 | 2170 | 7.01 | 6.96 | 7.01 | 7.04 | 6.96 |
| 2026-10-20 10:48 | RUN | 55.96 | 65.4 | 3.66 | 54 | 3.1 | 64.2 | 182 | 11.1 | 2170 | 7.01 | 6.96 | 7 | 7.05 | 6.97 |
| 2026-10-20 10:53 | RUN | 55.99 | 65 | 3.64 | 54 | 3.08 | 64.4 | 182 | 11.3 | 2160 | 7.02 | 6.97 | 6.99 | 7.05 | 6.98 |
| 2026-10-20 10:58 | RUN | 55.99 | 64.9 | 3.64 | 54 | 3.08 | 63.7 | 182 | 11.5 | 2160 | 7.02 | 6.96 | 7.01 | 7.06 | 6.97 |
| 2026-10-20 11:03 | RUN | 55.84 | 65.7 | 3.67 | 54 | 3.11 | 64.3 | 184 | 11.3 | 2150 | 7.02 | 6.97 | 6.99 | 7.03 | 6.97 |
| 2026-10-20 11:08 | RUN | 55.9 | 65.2 | 3.65 | 54 | 3.09 | 64.1 | 180 | 11.8 | 2150 | 7.02 | 6.96 | 7 | 7.03 | 6.97 |
| 2026-10-20 11:13 | RUN | 55.79 | 65.8 | 3.67 | 54 | 3.11 | 64 | 186 | 11.7 | 2150 | 6.99 | 6.93 | 6.97 | 7.03 | 6.96 |
| 2026-10-20 11:18 | RUN | 55.86 | 65.3 | 3.65 | 54 | 3.09 | 64.4 | 184 | 11.9 | 2140 | 7 | 6.94 | 7 | 7.03 | 6.94 |
| 2026-10-20 11:23 | RUN | 55.72 | 65.8 | 3.67 | 53.9 | 3.11 | 63.4 | 182 | 12.1 | 2140 | 6.99 | 6.94 | 6.97 | 7.02 | 6.94 |
| 2026-10-20 11:28 | RUN | 55.78 | 65.4 | 3.65 | 54 | 3.09 | 62.9 | 182 | 12.2 | 2130 | 6.99 | 6.93 | 6.98 | 7.02 | 6.96 |
| 2026-10-20 11:33 | RUN | 55.65 | 66.5 | 3.7 | 54 | 3.14 | 64.1 | 189 | 12.3 | 2130 | 6.98 | 6.91 | 6.97 | 7.02 | 6.92 |
| 2026-10-20 11:38 | RUN | 55.74 | 65.8 | 3.67 | 54 | 3.11 | 64.3 | 185 | 12.7 | 2120 | 6.99 | 6.93 | 6.97 | 7 | 6.95 |
| 2026-10-20 11:43 | RUN | 55.77 | 65.8 | 3.67 | 54 | 3.11 | 63.3 | 183 | 12.7 | 2120 | 6.99 | 6.93 | 6.98 | 7.02 | 6.95 |
| 2026-10-20 11:48 | RUN | 55.72 | 65.6 | 3.66 | 54 | 3.1 | 63.4 | 181 | 12.6 | 2120 | 7 | 6.94 | 6.98 | 7 | 6.94 |
| 2026-10-20 11:53 | RUN | 55.56 | 66.4 | 3.69 | 54 | 3.13 | 63.9 | 182 | 12.8 | 2110 | 6.96 | 6.9 | 6.96 | 7.01 | 6.92 |
| 2026-10-20 11:58 | RUN | 55.57 | 66 | 3.67 | 54.1 | 3.11 | 64.3 | 185 | 12.8 | 2110 | 6.98 | 6.91 | 6.96 | 6.98 | 6.93 |
| 2026-10-20 12:03 | RUN | 55.57 | 66 | 3.67 | 54 | 3.11 | 64.3 | 180 | 12.9 | 2100 | 6.98 | 6.92 | 6.97 | 6.99 | 6.93 |
| 2026-10-20 12:08 | RUN | 55.56 | 66 | 3.67 | 54 | 3.11 | 62.8 | 182 | 13.1 | 2100 | 6.97 | 6.91 | 6.95 | 6.97 | 6.94 |
| 2026-10-20 12:13 | RUN | 55.57 | 66 | 3.67 | 54 | 3.11 | 63.6 | 185 | 13.2 | 2090 | 6.97 | 6.92 | 6.97 | 6.99 | 6.93 |
| 2026-10-20 12:18 | RUN | 55.52 | 66.7 | 3.7 | 54 | 3.14 | 64.4 | 186 | 13.4 | 2090 | 6.96 | 6.9 | 6.96 | 6.99 | 6.91 |
| 2026-10-20 12:23 | RUN | 55.53 | 66.3 | 3.68 | 54 | 3.12 | 64.3 | 186 | 13.6 | 2090 | 6.97 | 6.9 | 6.95 | 6.98 | 6.92 |
| 2026-10-20 12:28 | RUN | 55.45 | 66.5 | 3.69 | 53.9 | 3.13 | 64 | 186 | 13.5 | 2080 | 6.95 | 6.9 | 6.94 | 6.97 | 6.92 |
| 2026-10-20 12:33 | RUN | 55.46 | 66.7 | 3.7 | 54 | 3.14 | 63.7 | 184 | 13.6 | 2080 | 6.95 | 6.9 | 6.93 | 6.98 | 6.9 |
| 2026-10-20 12:38 | RUN | 55.48 | 66.3 | 3.68 | 53.9 | 3.12 | 63.5 | 187 | 13.7 | 2070 | 6.97 | 6.89 | 6.94 | 6.98 | 6.92 |
| 2026-10-20 12:43 | RUN | 55.39 | 67 | 3.71 | 54 | 3.15 | 63.8 | 187 | 13.5 | 2070 | 6.93 | 6.9 | 6.94 | 6.97 | 6.89 |
| 2026-10-20 12:48 | RUN | 55.48 | 66.3 | 3.68 | 54 | 3.12 | 64 | 185 | 13.8 | 2060 | 6.96 | 6.9 | 6.94 | 6.98 | 6.92 |

… (316 more rows and more columns in the original file)

**Sheet: Run 2026-11-16**

| Time | State | Stack V | Stack A | Stack gross kW | DC bus V | DC load kW | Coolant out (°C) | Cathode air (slpm) | Intake air (°C) | H2 manifold (psig) | CG1 V | CG2 V | CG3 V | CG4 V | CG5 V |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-16 16:25 | RUN | 49.88 | 74.6 | 3.72 | 54.1 | 3.16 | 29.9 | 209 | -0.8 | 2230 | 6.27 | 6.19 | 6.24 | 6.3 | 6.22 |
| 2026-11-16 16:30 | RUN | 50.42 | 74 | 3.73 | 54 | 3.17 | 46.1 | 205 | -1.1 | 2230 | 6.33 | 6.25 | 6.32 | 6.36 | 6.27 |
| 2026-11-16 16:35 | RUN | 50.82 | 73 | 3.71 | 54 | 3.15 | 54.1 | 204 | -1 | 2220 | 6.38 | 6.3 | 6.37 | 6.41 | 6.32 |
| 2026-11-16 16:40 | RUN | 51.03 | 72.5 | 3.7 | 54 | 3.14 | 58.6 | 203 | -1 | 2220 | 6.4 | 6.33 | 6.4 | 6.45 | 6.34 |
| 2026-11-16 16:45 | RUN | 50.92 | 73.7 | 3.75 | 54 | 3.19 | 62.2 | 207 | -0.9 | 2210 | 6.4 | 6.31 | 6.38 | 6.44 | 6.33 |
| 2026-11-16 16:50 | RUN | 51.03 | 73.1 | 3.73 | 54 | 3.17 | 62.7 | 203 | -0.9 | 2210 | 6.4 | 6.33 | 6.39 | 6.45 | 6.35 |
| 2026-11-16 16:55 | RUN | 51.13 | 72.6 | 3.71 | 54 | 3.15 | 62.9 | 202 | -1.1 | 2210 | 6.42 | 6.35 | 6.42 | 6.45 | 6.35 |
| 2026-11-16 17:00 | RUN | 51.06 | 72.9 | 3.72 | 54 | 3.16 | 63.4 | 203 | -1.1 | 2200 | 6.41 | 6.34 | 6.41 | 6.44 | 6.34 |
| 2026-11-16 17:05 | RUN | 50.98 | 73.2 | 3.73 | 54 | 3.17 | 63.6 | 203 | -1.1 | 2200 | 6.41 | 6.32 | 6.39 | 6.45 | 6.33 |
| 2026-11-16 17:10 | RUN | 50.98 | 73.2 | 3.73 | 54 | 3.17 | 63.7 | 205 | -1 | 2190 | 6.4 | 6.33 | 6.39 | 6.43 | 6.35 |
| 2026-11-16 17:15 | RUN | 51.02 | 72.9 | 3.72 | 54 | 3.16 | 64.2 | 206 | -1.1 | 2190 | 6.4 | 6.35 | 6.4 | 6.43 | 6.36 |
| 2026-11-16 17:20 | RUN | 50.85 | 73.8 | 3.75 | 54 | 3.19 | 63.9 | 206 | -1.2 | 2180 | 6.38 | 6.31 | 6.38 | 6.42 | 6.32 |
| 2026-11-16 17:25 | RUN | 51.08 | 72.4 | 3.7 | 54.1 | 3.14 | 64.3 | 201 | -1 | 2180 | 6.43 | 6.32 | 6.4 | 6.45 | 6.36 |
| 2026-11-16 17:30 | RUN | 50.79 | 74.1 | 3.76 | 54.1 | 3.2 | 63.7 | 211 | -1.3 | 2170 | 6.37 | 6.3 | 6.37 | 6.42 | 6.32 |
| 2026-11-16 17:35 | RUN | 50.84 | 73.4 | 3.73 | 54 | 3.17 | 63.6 | 207 | -1.2 | 2170 | 6.37 | 6.31 | 6.37 | 6.43 | 6.32 |
| 2026-11-16 17:40 | RUN | 50.75 | 74.2 | 3.76 | 54.1 | 3.2 | 64.3 | 208 | -1 | 2160 | 6.37 | 6.29 | 6.35 | 6.4 | 6.31 |
| 2026-11-16 17:45 | RUN | 50.88 | 73.4 | 3.73 | 54 | 3.17 | 63.2 | 205 | -1.1 | 2160 | 6.38 | 6.31 | 6.39 | 6.42 | 6.32 |
| 2026-11-16 17:50 | RUN | 50.85 | 73.2 | 3.72 | 54 | 3.16 | 64 | 206 | -1.2 | 2150 | 6.4 | 6.31 | 6.36 | 6.42 | 6.33 |
| 2026-11-16 17:55 | RUN | 50.81 | 73.2 | 3.72 | 54 | 3.16 | 63.9 | 205 | -1.2 | 2150 | 6.39 | 6.31 | 6.37 | 6.42 | 6.31 |
| 2026-11-16 18:00 | RUN | 50.68 | 73.9 | 3.74 | 54 | 3.18 | 63.4 | 208 | -1.2 | 2140 | 6.37 | 6.28 | 6.36 | 6.4 | 6.3 |
| 2026-11-16 18:05 | RUN | 50.82 | 73 | 3.71 | 54 | 3.15 | 64 | 204 | -1.2 | 2140 | 6.37 | 6.31 | 6.37 | 6.42 | 6.33 |
| 2026-11-16 18:10 | RUN | 50.79 | 73.1 | 3.71 | 54 | 3.15 | 64.3 | 203 | -1.5 | 2130 | 6.39 | 6.29 | 6.37 | 6.41 | 6.31 |
| 2026-11-16 18:15 | RUN | 50.7 | 73.8 | 3.74 | 54 | 3.18 | 63.9 | 205 | -1.4 | 2130 | 6.36 | 6.29 | 6.35 | 6.39 | 6.32 |
| 2026-11-16 18:20 | RUN | 50.71 | 73.6 | 3.73 | 53.9 | 3.17 | 64.6 | 206 | -1.3 | 2120 | 6.36 | 6.29 | 6.35 | 6.4 | 6.3 |
| 2026-11-16 18:25 | RUN | 50.76 | 73.3 | 3.72 | 53.9 | 3.16 | 64 | 207 | -1.1 | 2120 | 6.39 | 6.31 | 6.35 | 6.41 | 6.31 |
| 2026-11-16 18:30 | RUN | 50.66 | 73.7 | 3.73 | 54 | 3.17 | 63.8 | 204 | -1.4 | 2110 | 6.36 | 6.28 | 6.35 | 6.39 | 6.3 |
| 2026-11-16 18:35 | RUN | 50.6 | 73.8 | 3.73 | 54 | 3.17 | 64 | 202 | -1.7 | 2110 | 6.36 | 6.28 | 6.35 | 6.39 | 6.29 |
| 2026-11-16 18:40 | RUN | 50.57 | 73.8 | 3.73 | 54 | 3.17 | 64.1 | 208 | -1.4 | 2100 | 6.35 | 6.26 | 6.33 | 6.39 | 6.28 |
| 2026-11-16 18:45 | RUN | 50.62 | 73.3 | 3.71 | 54 | 3.15 | 64.6 | 204 | -1.3 | 2100 | 6.35 | 6.28 | 6.33 | 6.4 | 6.29 |
| 2026-11-16 18:50 | RUN | 50.49 | 73.9 | 3.73 | 54 | 3.17 | 63.9 | 208 | -1.2 | 2090 | 6.35 | 6.26 | 6.32 | 6.37 | 6.29 |
| 2026-11-16 18:55 | RUN | 50.48 | 73.9 | 3.73 | 53.9 | 3.17 | 63.5 | 206 | -1.4 | 2090 | 6.34 | 6.25 | 6.34 | 6.37 | 6.28 |
| 2026-11-16 19:00 | RUN | 50.47 | 74 | 3.73 | 54 | 3.17 | 63.8 | 208 | -1.4 | 2080 | 6.35 | 6.26 | 6.32 | 6.38 | 6.28 |
| 2026-11-16 19:05 | RUN | 50.42 | 74 | 3.73 | 54 | 3.17 | 64.3 | 205 | -1.4 | 2080 | 6.33 | 6.26 | 6.32 | 6.36 | 6.27 |
| 2026-11-16 19:10 | RUN | 50.52 | 73.5 | 3.71 | 54 | 3.15 | 64.1 | 205 | -1.3 | 2080 | 6.36 | 6.27 | 6.33 | 6.38 | 6.27 |
| 2026-11-16 19:15 | RUN | 50.37 | 74.1 | 3.73 | 53.9 | 3.17 | 64.1 | 206 | -1.4 | 2070 | 6.32 | 6.25 | 6.31 | 6.36 | 6.27 |
| 2026-11-16 19:20 | RUN | 50.52 | 73 | 3.69 | 53.9 | 3.13 | 64.3 | 207 | -1.3 | 2070 | 6.35 | 6.26 | 6.34 | 6.38 | 6.28 |
| 2026-11-16 19:25 | RUN | 50.36 | 73.9 | 3.72 | 53.9 | 3.16 | 63.9 | 207 | -1.4 | 2060 | 6.32 | 6.25 | 6.31 | 6.35 | 6.27 |
| 2026-11-16 19:30 | RUN | 50.19 | 74.8 | 3.75 | 54 | 3.19 | 64 | 208 | -1.6 | 2060 | 6.29 | 6.23 | 6.3 | 6.33 | 6.24 |
| 2026-11-16 19:35 | RUN | 50.23 | 74.5 | 3.74 | 54 | 3.18 | 64.5 | 206 | -1.5 | 2050 | 6.32 | 6.23 | 6.3 | 6.33 | 6.23 |
| 2026-11-16 19:40 | RUN | 50.41 | 73.2 | 3.69 | 53.9 | 3.13 | 64.4 | 207 | -1.5 | 2050 | 6.33 | 6.24 | 6.33 | 6.38 | 6.26 |
| 2026-11-16 19:45 | RUN | 50.3 | 73.8 | 3.71 | 54 | 3.15 | 63.5 | 205 | -2 | 2040 | 6.33 | 6.24 | 6.3 | 6.35 | 6.25 |
| 2026-11-16 19:50 | RUN | 50.3 | 73.8 | 3.71 | 54 | 3.15 | 63.5 | 207 | -1.6 | 2040 | 6.32 | 6.23 | 6.31 | 6.35 | 6.26 |
| 2026-11-16 19:55 | RUN | 50.24 | 74.1 | 3.72 | 54 | 3.16 | 63.7 | 208 | -1.5 | 2030 | 6.31 | 6.23 | 6.3 | 6.33 | 6.25 |
| 2026-11-16 20:00 | RUN | 50.21 | 73.9 | 3.71 | 54.1 | 3.15 | 63.8 | 205 | -1.6 | 2030 | 6.31 | 6.22 | 6.3 | 6.35 | 6.23 |
| 2026-11-16 20:05 | RUN | 50.09 | 74.5 | 3.73 | 54 | 3.17 | 64.1 | 205 | -1.4 | 2020 | 6.28 | 6.21 | 6.27 | 6.33 | 6.24 |
| 2026-11-16 20:10 | RUN | 50.05 | 74.4 | 3.72 | 54.1 | 3.16 | 64.7 | 207 | -1.7 | 2020 | 6.3 | 6.22 | 6.26 | 6.31 | 6.25 |
| 2026-11-16 20:15 | RUN | 50.05 | 74.4 | 3.72 | 54 | 3.16 | 64.4 | 209 | -1.6 | 2010 | 6.28 | 6.21 | 6.26 | 6.32 | 6.24 |
| 2026-11-16 20:20 | RUN | 49.97 | 74.5 | 3.72 | 54 | 3.16 | 64.1 | 211 | -1.5 | 2010 | 6.28 | 6.2 | 6.25 | 6.31 | 6.23 |
| 2026-11-16 20:25 | RUN | 50.03 | 74 | 3.7 | 54 | 3.14 | 63.7 | 208 | -1.3 | 2000 | 6.28 | 6.2 | 6.28 | 6.31 | 6.22 |
| 2026-11-16 20:30 | RUN | 49.93 | 74.3 | 3.71 | 53.9 | 3.15 | 63.4 | 205 | -1.5 | 2000 | 6.26 | 6.2 | 6.26 | 6.31 | 6.21 |
| 2026-11-16 20:35 | RUN | 49.85 | 74.7 | 3.72 | 54 | 3.16 | 64.6 | 209 | -1.7 | 1990 | 6.27 | 6.19 | 6.24 | 6.29 | 6.19 |
| 2026-11-16 20:40 | RUN | 50 | 73.8 | 3.69 | 54 | 3.13 | 64.4 | 206 | -1.8 | 1990 | 6.28 | 6.2 | 6.27 | 6.33 | 6.22 |
| 2026-11-16 20:45 | RUN | 49.89 | 74.4 | 3.71 | 54 | 3.15 | 63.7 | 208 | -1.4 | 1980 | 6.27 | 6.18 | 6.25 | 6.29 | 6.2 |
| 2026-11-16 20:50 | RUN | 49.91 | 74.1 | 3.7 | 54 | 3.14 | 63.9 | 207 | -1.6 | 1980 | 6.26 | 6.19 | 6.25 | 6.3 | 6.21 |
| 2026-11-16 20:55 | RUN | 49.91 | 73.9 | 3.69 | 54 | 3.13 | 64.3 | 206 | -1.5 | 1970 | 6.26 | 6.19 | 6.26 | 6.31 | 6.21 |
| 2026-11-16 21:00 | RUN | 49.81 | 74.5 | 3.71 | 54 | 3.15 | 64 | 209 | -1.6 | 1970 | 6.26 | 6.16 | 6.24 | 6.29 | 6.2 |
| 2026-11-16 21:05 | RUN | 49.92 | 73.9 | 3.69 | 54 | 3.13 | 63.9 | 206 | -1.5 | 1960 | 6.26 | 6.18 | 6.27 | 6.31 | 6.21 |
| 2026-11-16 21:10 | RUN | 49.92 | 73.7 | 3.68 | 54 | 3.12 | 64.1 | 205 | -1.6 | 1960 | 6.29 | 6.18 | 6.26 | 6.31 | 6.21 |
| 2026-11-16 21:15 | RUN | 49.85 | 74 | 3.69 | 54 | 3.13 | 64.4 | 208 | -1.3 | 1950 | 6.26 | 6.19 | 6.25 | 6.3 | 6.2 |

… (135 more rows and more columns in the original file)

**Sheet: NE112 2026-11-16**

| Time | Stack V | Stack A | V65 | Coolant out (°C) | H2 manifold (psig) |
|---|---|---|---|---|---|
| 2026-11-16 17:01 | 57.26 | 61.3 | 56.85 | 63.1 | 2250 |
| 2026-11-16 18:01 | 57.37 | 61.2 | 56.95 | 63.9 | 2200 |
| 2026-11-16 19:01 | 57.4 | 61.1 | 56.97 | 63.3 | 2150 |
| 2026-11-16 20:01 | 57.33 | 61.2 | 56.91 | 62.9 | 2100 |
| 2026-11-16 21:01 | 57.16 | 61.4 | 56.76 | 63.3 | 2050 |
| 2026-11-16 22:01 | 57.38 | 61.2 | 56.96 | 63.5 | 2010 |
| 2026-11-16 23:01 | 57.28 | 61.3 | 56.87 | 63.7 | 1960 |
| 2026-11-17 00:01 | 57.4 | 61.1 | 56.97 | 63.1 | 1910 |
| 2026-11-17 01:01 | 57.34 | 61.2 | 56.92 | 62.9 | 1860 |
| 2026-11-17 02:01 | 57.38 | 61.2 | 56.96 | 63.9 | 1820 |
| 2026-11-17 03:01 | 57.45 | 61.1 | 57.02 | 63.6 | 1770 |
| 2026-11-17 04:01 | 57.48 | 61 | 57.04 | 63.1 | 1720 |
| 2026-11-17 05:01 | 57.38 | 61.2 | 56.96 | 63.6 | 1680 |
| 2026-11-17 06:01 | 57.42 | 61.1 | 56.99 | 64.1 | 1630 |
| 2026-11-17 07:01 | 57.32 | 61.2 | 56.9 | 63.5 | 1590 |
| 2026-11-17 08:01 | 57.55 | 61 | 57.11 | 63.1 | 1540 |
| 2026-11-17 09:01 | 57.15 | 61.4 | 56.75 | 63.6 | 1490 |
| 2026-11-17 10:01 | 57.4 | 61.1 | 56.97 | 63.3 | 1450 |
| NE-112 Sand Draw, Cheyenne County. Unit S/N CTX5-24-0307. Hourly samples. Utility restored 2026-11-17 10:05 (17.6 h run). |   |   |   |   |   |

## PAL-2611-0457\_condensate\_analysis.pdf

[Open the file](inputs/PAL-2611-0457_condensate_analysis.pdf) · PDF, 42 KB

```
Platte Analytical Laboratories. Results apply to the samples as received.
Page 1
Platte Analytical Laboratories
1410 East 27th Street, Scottsbluff, Nebraska
Certificate of Analysis, Report PAL-2611-0457
Client
Lodgepole Communications, Power Shop, Sidney, NE
Client reference
INC-60482
Received
20 November 2026, 15:40, 3.1 °C, bottles intact
Analyzed
23 to 30 November 2026
Reported
2 December 2026
Matrix
Fuel cell condensate (water)
Analyte
Method
Unit
RL
147-W1
19 Nov 11:05
112-W1
20 Nov 09:40
147-FB
Field blank
pH
SM 4500-H+ B
s.u.
7.8
5.7
5.6
Specific conductance
SM 2510 B
µS/cm
1
72
3
1
Alkalinity as HCO3
SM 2320 B
mg/L
2
37
<2
<2
Ammonium (NH4+)
ASTM D6919
mg/L
0.05
11.4
0.08
<0.05
Sodium
ASTM D6919
mg/L
0.05
0.11
0.09
<0.05
Potassium
ASTM D6919
mg/L
0.05
0.06
<0.05
<0.05
Calcium
ASTM D6919
mg/L
0.05
0.14
0.10
<0.05
Fluoride
EPA 300.0
mg/L
0.02
0.06
0.05
<0.02
Chloride
EPA 300.0
mg/L
0.05
0.12
0.10
<0.05
Nitrate (NO3-)
EPA 300.0
mg/L
0.05
0.21
0.12
<0.05
Sulfate
EPA 300.0
mg/L
0.05
0.16
0.14
<0.05
Iron, total
EPA 200.8
µg/L
2
6
5
<2
Copper, total
EPA 200.8
µg/L
1
2
2
<1
Platinum, total
EPA 200.8
µg/L
0.5
<0.5
<0.5
<0.5
RL is the reporting limit. Matrix spike recovery for ammonium 98 %, duplicate difference 2 %. Holding times met.
Ammonium is reported as the NH4+ ion, not as nitrogen.
Released by Marilyn Pruitt, Laboratory Manager
```

## PE-014\_Field\_Failure\_Report\_template.docx

[Open the file](inputs/PE-014_Field_Failure_Report_template.docx) · Word document, 39 KB

| **Title**                     |                                                |
|-------------------------------|------------------------------------------------|
| **Report no.**                |                                                |
| **Site and ticket**           |                                                |
| **Equipment and serial nos.** |                                                |
| **Date of failure**           |                                                |
| **Prepared by / date**        |                                                |
| **Reviewed by / date**        | A. Jackson, Manager, Network Power Engineering |
| **Approved by / date**        | R. Bowman, Vice President, Network Operations  |

*\[Length: 8 pages maximum including figures and this block. US units for distance and pressure, SI for everything electrical and thermal. Cite the source file or record for every figure quoted. Delete the bracketed notes before issue.\]*

#### 1. Summary

*\[Half a page at most. What failed, the effect on service, the cause, how sure we are, what we are asking the Board to approve. Readers on the Board may stop here.\]*

#### 2. What happened

*\[Timeline from first sign to restoration.\]*

#### 3. Site and equipment

*\[Only what the reader needs to follow the rest.\]*

#### 4. Evidence

*\[Field, log, bench and lab results. Plots where a trend matters. Keep observation apart from interpretation.\]*

#### 5. Cause

*\[Root cause and contributing causes. List the other causes considered and the evidence for ruling each out.\]*

#### 6. Confidence and open points

*\[What has not been proved, and what measurement would settle it.\]*

#### 7. Exposure at other sites

*\[Which other sites share the cause.\]*

#### 8. Actions

*\[Each action has one owner, a cost and a due date. State the total.\]*

| **No.** | **Action** | **Site(s)** | **Owner** | **Cost (USD)** | **Due** |
|---------|------------|-------------|-----------|----------------|---------|
| 1       |            |             |           |                |         |
| 2       |            |             |           |                |         |
| 3       |            |             |           |                |         |

#### 9. Source records

*\[File name, record number and date of each source used.\]*

#### Distribution

| **Name**          | **Role**                                                            |
|-------------------|---------------------------------------------------------------------|
| Richard Bowman    | Vice President, Network Operations. Chairs the Network Review Board |
| Agnieszka Jackson | Manager, Network Power Engineering                                  |
| Bruce West        | Fuel Cell Engineer                                                  |
| Amanda Edwards    | Manager, Network Operations Center. Owns PowerWatch alarms          |
| Luis Clark        | Field Power Technician. Owns PM visits and field filter changes     |
| Paul Friedman     | Power Shop Lead                                                     |
| John Banks        | Site Records. Owns siting surveys and the PM form                   |
| Alice Cooper      | Supply Chain                                                        |

## PS-26-0871\_stack\_80K-11762\_bench\_test.xlsx

[Open the file](inputs/PS-26-0871_stack_80K-11762_bench_test.xlsx) · Excel workbook, 10 KB

**Sheet: Summary**

| Stack bench test | Power Shop, Sidney |   |   |   |
|---|---|---|---|---|
| Work order | PS-26-0871 |   |   |   |
| Stack | S/N 80K-11762 (ex NE-147), 80 cells, 200 cm² active |   |   |   |
| Tested by | P. Friedman, 23 to 25 Nov 2026 |   |   |   |
| Bench | Bench 2, electronic load, humidified air and H2 |   |   |   |
| Air supply | Shop compressed air through oil, carbon and acid-media scrubbers. NH3 below 0.05 ppm at stack inlet |   |   |   |
| Fuel | H2 99.999 %, bottle 2211-07 |   |   |   |
| Conditions | Coolant out 64 °C, air stoich 2.1, air inlet dew point 50 °C, same as field settings |   |   |   |
| Resistance | Through-stack, 1 kHz AC milliohm meter at 65 A |   |   |   |
| Sequence | 1. Leak checks. 2. Warm up 30 min. 3. Polarization A (as received). 4. 48 h hold at 65 A. 5. Polarization B (after hold). 6. Leak checks repeated. |   |   |   |
| Factory column | From Corriden acceptance sheet supplied with the stack, Jan 2024 |   |   |   |
| Check | Limit | Factory | As received | After 48 h hold |
| Anode to cathode leak, N2 at 20 kPa (sccm) | 80 max | 12 | 14 | 14 |
| External leak, N2 at 50 kPa (sccm) | 20 max | 3 | 4 | 4 |
| Coolant to gas leak, 30 kPa, 10 min | no drop | pass | pass | pass |
| Isolation, stack to frame (MΩ) | 1.0 min | 8.5 | 6.9 | 7.2 |
| Open circuit voltage (V) | 72.0 min | 76.9 | 75.8 | 76.3 |
| Resistance at 65 A (mΩ) | none stated | 32.1 | 52.4 | 36.1 |
| Notes |   |   |   |   |
| End plates clean, no staining. Cathode ports clean, light tan dust on inlet manifold only. |   |   |   |   |
| Voltage came back slowly through the hold. No jumps when dew point was bumped 50 to 55 °C for 1 h (hours 20 to 21). |   |   |   |   |
| Polarization A stopped at 80 A, next step would have gone under 46 V. |   |   |   |   |
| Stack capped and bagged on shelf 3B, tagged HOLD. |   |   |   |   |

**Sheet: Polarization**

| Current (A) | Factory (V) | A as received (V) | B after 48 h hold (V) |
|---|---|---|---|
| 0 | 76.9 | 75.8 | 76.3 |
| 10 | 66.5 | 61.1 | 64.4 |
| 20 | 64 | 58 | 61.8 |
| 30 | 62.3 | 55.8 | 59.8 |
| 45 | 60.1 | 52.7 | 57.5 |
| 65 | 57.6 | 48.9 | 54.6 |
| 80 | 55.9 | 46.3 | 52.7 |
| 95 | 54.3 |   | 50.8 |
| 110 | 52.7 |   | 48.9 |

**Sheet: 48 h hold**

| Hour | Stack V at 65.0 A | Resistance (mΩ) | Coolant out (°C) | Air dew point (°C) | Lowest cell group V | Highest cell group V |
|---|---|---|---|---|---|---|
| 0 | 48.9 | 52.4 | 63.8 | 49.9 | 6.06 | 6.15 |
| 1 | 49.41 | 51.1 | 63.9 | 49.8 | 6.14 | 6.22 |
| 2 | 49.83 | 49.9 | 64.4 | 49.9 | 6.19 | 6.28 |
| 3 | 50.22 | 49 | 64 | 49.8 | 6.22 | 6.32 |
| 4 | 50.65 | 47.9 | 63.9 | 50.3 | 6.29 | 6.38 |
| 5 | 51.01 | 47.2 | 64.4 | 50.1 | 6.33 | 6.42 |
| 6 | 51.32 | 46.2 | 63.7 | 49.9 | 6.37 | 6.44 |
| 7 | 51.57 | 45.5 | 63.8 | 49.9 | 6.4 | 6.48 |
| 8 | 51.84 | 44.6 | 63.9 | 49.9 | 6.43 | 6.53 |
| 9 | 52.11 | 44.1 | 64.1 | 50.2 | 6.47 | 6.55 |
| 10 | 52.33 | 43.4 | 63.8 | 50.1 | 6.49 | 6.58 |
| 11 | 52.51 | 42.5 | 64.3 | 50 | 6.5 | 6.61 |
| 12 | 52.69 | 42.3 | 64 | 50.2 | 6.54 | 6.63 |
| 13 | 52.87 | 41.9 | 63.7 | 50.2 | 6.56 | 6.65 |
| 14 | 53.02 | 41.3 | 64 | 50.2 | 6.57 | 6.67 |
| 15 | 53.18 | 41 | 64.3 | 50 | 6.6 | 6.7 |
| 16 | 53.29 | 40.5 | 64 | 50.1 | 6.61 | 6.7 |
| 17 | 53.38 | 40.1 | 63.8 | 49.8 | 6.62 | 6.72 |
| 18 | 53.51 | 39.7 | 64 | 50 | 6.63 | 6.73 |
| 19 | 53.59 | 39.5 | 63.9 | 50.2 | 6.65 | 6.74 |
| 20 | 53.71 | 39.3 | 64.2 | 55 | 6.66 | 6.76 |
| 21 | 53.79 | 39.1 | 64.2 | 55 | 6.67 | 6.76 |
| 22 | 53.86 | 38.8 | 64.3 | 50 | 6.68 | 6.78 |
| 23 | 53.91 | 38.5 | 64 | 49.7 | 6.69 | 6.78 |
| 24 | 53.99 | 38.3 | 64 | 49.6 | 6.7 | 6.78 |
| 25 | 54.03 | 38.2 | 64.2 | 49.8 | 6.71 | 6.8 |
| 26 | 54.11 | 37.9 | 64 | 49.9 | 6.71 | 6.81 |
| 27 | 54.17 | 37.7 | 63.9 | 49.9 | 6.72 | 6.81 |
| 28 | 54.17 | 37.7 | 63.9 | 50 | 6.73 | 6.81 |
| 29 | 54.25 | 37.4 | 63.9 | 50.1 | 6.73 | 6.81 |
| 30 | 54.24 | 37.4 | 63.8 | 50.1 | 6.73 | 6.82 |
| 31 | 54.31 | 37.3 | 64 | 49.8 | 6.74 | 6.83 |
| 32 | 54.33 | 37.2 | 64.1 | 50.2 | 6.74 | 6.83 |
| 33 | 54.36 | 37.1 | 63.8 | 49.9 | 6.74 | 6.83 |
| 34 | 54.39 | 37.2 | 63.9 | 50 | 6.75 | 6.84 |
| 35 | 54.42 | 37 | 63.9 | 50.3 | 6.76 | 6.84 |
| 36 | 54.43 | 36.7 | 63.8 | 50.2 | 6.76 | 6.85 |
| 37 | 54.44 | 36.7 | 63.9 | 50.5 | 6.75 | 6.85 |
| 38 | 54.49 | 36.6 | 63.9 | 49.9 | 6.76 | 6.85 |
| 39 | 54.49 | 36.6 | 63.9 | 49.7 | 6.76 | 6.85 |
| 40 | 54.49 | 36.6 | 64 | 50 | 6.76 | 6.85 |
| 41 | 54.52 | 36.3 | 63.9 | 50.5 | 6.76 | 6.85 |
| 42 | 54.56 | 36.4 | 63.9 | 50.3 | 6.76 | 6.86 |
| 43 | 54.52 | 36.4 | 64 | 50.5 | 6.77 | 6.86 |
| 44 | 54.54 | 36.1 | 63.9 | 50.2 | 6.76 | 6.85 |
| 45 | 54.59 | 36.3 | 63.8 | 50.1 | 6.78 | 6.87 |
| 46 | 54.55 | 36.2 | 63.8 | 50.2 | 6.77 | 6.85 |
| 47 | 54.59 | 36.2 | 63.7 | 49.7 | 6.77 | 6.86 |
| 48 | 54.6 | 36.1 | 63.7 | 50 | 6.78 | 6.86 |
