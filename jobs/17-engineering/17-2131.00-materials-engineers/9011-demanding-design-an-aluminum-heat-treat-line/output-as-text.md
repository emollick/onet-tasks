# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Bay\_C\_heat\_treat\_design\_report.docx

[Open the file](output/Bay_C_heat_treat_design_report.docx) · Word document, 226 KB

Design report for M. Romero and the capital committee, for the July 14 meeting. From Walter Abebe, Materials Engineering, 24 June 2026.

**One line fits in Bay C, and it can treat the whole 2028 forecast except one bike frame, on two shifts and on the transformer we have.** It has no real room to grow. I recommend the committee accept this design so Baumgart can price it.

##### How it squares with what the board was told

| **The board was told**          | **What this design does**                                                                                                                                                                                                                                                      |
|---------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| All of the 2028 volume in house | **All but the new Harrier SL frame.** That is 1,150 frames, 9% of our frames and 2% of furnace time. Its tube wall is so thin that it must be in the quench within 7 seconds, and the furnace needs 7.3. It has to stay with an outside processor unless the frame is changed. |
| Two shifts                      | **Yes, and the furnace is full in March.** March needs 66.6 of the 68 furnace hours we can plan on each week. April needs 65.6 and February 64.0. From May to November it needs 43 to 53.                                                                                      |
| No new transformer              | **Yes.** The line brings transformer A to 1,424 of 1,500 kVA under the electrician's rule. This works only because the age ovens burn gas.                                                                                                                                     |

##### What we are buying

- One electric drop-bottom solution furnace, Baumgart DB-60120, riding on rails over two quench tanks (water, and polymer for tube and frames)

- Four gas-fired age ovens, a jib crane, a control house, an outdoor cooler, and racks and baskets

- A concrete pit, 26 ft 2 in by 20 ft 2 in, dug 5 ft deep. That stays above the groundwater, so no dewatering permit

- Two more frame alignment benches in Bay B, for four in all. With today's two, a full load of frames takes 139 minutes to align, and the limit is 120. With four it takes 83

##### What to know before voting

**Growth.** If every product grew 2.4%, March would be full. Adding the Harrier SL also fills March exactly, at 68.0 hours.

**Bent frames.** Every frame but the Harrier SL stays off the truck. It goes from the quench to the benches next door in 20 minutes.

| **Needed**                                                                                                                                      | **From**                | **By**                              |
|-------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------|-------------------------------------|
| Choose for the Harrier SL: make the thin section of the tube at least 0.9 mm, up from 0.7 mm, or keep it outside. I recommend the thicker tube. | Frame design, M. Romero | Before the MY28 drawing is released |
| Order two alignment benches. About 10 weeks lead.                                                                                               | M. Morales              | At least 10 weeks before start-up   |
| Confirm heat-up times at our altitude, in writing.                                                                                              | Baumgart                | With the quotation                  |
| Engage a structural engineer for the pit.                                                                                                       | G. Turner               | Before any digging                  |

#### 1. What has to be treated, and how long a load takes

I grouped the 52 SKUs by what can share a load under MPS-214 Rev F: same setpoint, quenchant, soak and quench delay limit. Cranks are kept apart because one crank in a load pushes the soak from 60 to 90 minutes. Quantities include the 2% rework. T73 forgings may ride with the first group in the furnace but not in the age ovens.

| **Load group**                          | **2028 total** | **Full load** | **Heat-up, min** | **Soak, min** | **Cycle, min** | **March loads a week** | **March hours a week** |
|-----------------------------------------|----------------|---------------|------------------|---------------|----------------|------------------------|------------------------|
| 7075 forgings to 0.500 in, T6           | 299,472 lb     | 1,200 lb      | 93.5             | 60            | 167.5          | 6.65                   | 18.6                   |
| 7075 forgings over 0.500 in (cranks)    | 94,207 lb      | 1,200 lb      | 93.5             | 90            | 197.5          | 2.07                   | 6.8                    |
| 7075 forgings, T73                      | 55,651 lb      | 1,200 lb      | 93.5             | 60            | 167.5          | 0.91                   | 2.5                    |
| 2024 plate blanks, T4                   | 29,690 lb      | 1,200 lb      | 93.5             | 50            | 157.5          | 1.00                   | 2.6                    |
| Tube to 0.75 mm wall                    | 103,020        | 480           | 52.3             | 25            | 91.3           | 5.88                   | 8.9                    |
| Tube, butted, 0.75 mm center            | 21,420         | 480           | 52.3             | 30            | 96.3           | 1.22                   | 2.0                    |
| Tube, 0.90 mm wall and up               | 87,210         | 960           | 52.3             | 30            | 96.3           | 2.49                   | 4.0                    |
| 6061 frames, all but Harrier SL         | 11,567         | 34            | 43.0             | 35            | 92.0           | 9.17                   | 14.1                   |
| Setpoint: 880 up to 985 and back, daily |                |               |                  |               | 85.0           | 5 trips                | 7.1                    |
| **Total, March**                        |                |               |                  |               |                |                        | **66.6**               |
| Harrier SL, not included above          | 1,173          | 34            | 43.0             | 35            | 92.0           | 0.93                   | 1.4                    |

**Heat-up is measured on the coldest part.** MPS-214 2.3 starts the soak when the coldest load thermocouple is within 10 °F of setpoint. In trial T-2611 that was couple 5, at the center of the load: 77.2 minutes for forgings, 43.2 for tube and 35.5 for frames. Andre's "about 50 minutes" is the control couple, which reads supply air. It does not count.

**Our air is thin.** Bay C is at 5,215 ft, where air has 0.825 of standard density. The same fans move 17% less air by weight, so I lengthened each trial time by 1/0.825, or 21%. This is on the safe side. A fit to the trial curves in which only the part lags the air gives 14 to 18%.

A cycle is heat-up and soak, plus 6 minutes to pick up and 8 to drop and release. 2024 is charged one full load a week even when there is less, because each alloy must run weekly. It had no trial run of its own; I used the forging time.

#### 2. Furnace size

Parts are released in the month they are needed and cannot be built ahead, so the busiest month sets the size. I worked each month from its own quantities and production days. The plan is 80 running hours a week at 85%, which is 68.

(picture)

| **Model**                    | **March h a week, whole forecast** | **Top of furnace, deepest pit allowed** | **Result**                              |
|------------------------------|------------------------------------|-----------------------------------------|-----------------------------------------|
| DB-4872                      | 160.4                              | 16 ft 0 in                              | Far too slow                            |
| DB-4896 (Andre's suggestion) | 100.8                              | 18 ft 2 in                              | Too slow by half                        |
| DB-6096                      | 75.0                               | 20 ft 6 in                              | Too slow, and over the 20 ft limit      |
| **DB-60120**                 | **68.0**                           | **18 ft 4 in**                          | **Fits. 66.6 h without the Harrier SL** |

Andre sized from about 9,000 lb of forgings and 250 frames in an ordinary week. March brings 11,550 lb of forgings, 790 lb of plate and 343 frames a week, and February 361 frames.

Two smaller furnaces do not solve it. Two DB-4896 units take transformer A to about 1,541 kVA. Two DB-4872 units need 80 hours each. One of each needs about six age ovens, because the racks are smaller, and the bay holds four.

**Whole loads fit too.** The workbook runs a March week load by load, with every part load rounded up: 32 loads, 72 of the 80 running hours, every day done by 22:00. That is 90%, so such a week leaves 10% for stoppages, not 15%.

**If volume grows,** the next step is 30 hp fans in place of 20 hp. Moving the same weight of air as the trial would return about 5.5 hours a week for 16 kVA. It is not in this design, because the standard fans carry 2028.

#### 3. Quench

The delay is the 3.0 s door, 0.5 s for the hoist, then travel at 18 in/s. Travel is 32 in from hearth to liquid plus the height of the load. 90 ft/min is the fastest Baumgart will warrant, so load height is the only thing we control. Limits are by the thinnest section in the load.

| **Load**                                  | **Thinnest, in** | **Height, in** | **Delay, s** | **Limit, s** | **Result**                   |
|-------------------------------------------|------------------|----------------|--------------|--------------|------------------------------|
| Baskets, 4 tiers                          | 0.092            | 48             | 7.9          | 15           | Full rack                    |
| Tube, 0.90 mm wall and up, 6 tiers        | 0.035            | 48             | 7.9          | 10           | Full rack                    |
| Tube, thinner or butted, **3 tiers only** | 0.024            | 24             | 6.6          | 7            | A fourth tier makes it 7.1 s |
| Frames, all but Harrier SL                | 0.039            | 36             | 7.3          | 10           | 34 a load                    |
| **Harrier SL frame**                      | **0.028**        | **36**         | **7.3**      | **7**        | **Not allowed**              |

**Harrier SL.** Its center section is 0.7 mm (0.028 in) in the forecast file. On this furnace a 7 s part can stand 31 in at most, and a frame on its rack stands 36. A center section of 0.9 mm (0.035 in) moves it to the 10 s limit with room for tube tolerance, and it would then run with the other frames. Whoever treats the samples now has the same 7 s limit. Chidi should ask for their quench delay.

**The limits (5, 7, 10 and 15 s, with steps at 0.016, 0.031 and 0.090 in) are from my working knowledge of AMS 2770.** The standard was not in the file. Chidi, please check them against the controlled copy before the data sheet goes out.

**Two tanks.** Forgings and 2024 need water; tube and frames need 16 to 20% PAG. Each tank is 8 by 13 ft inside with 78 in of liquid, about 5,060 gal. A full forging load warms the water 7.5 °F. At the 3,000 lb gross limit it is 9.9 °F, so from 90 °F it peaks near 100 °F against a limit of 110. The cooler is set at 350 MBH against a load of 284 with both tanks working. PAG must stay in a closed circuit and never reach the evaporative spray.

#### 4. Pit and height

High groundwater is 6.8 ft down (July 2025), not the 9.6 ft the boring met in February. Keeping the excavation 12 in above it, with 12 in of concrete and 6 in of rock, allows a pit floor at most 51.6 in (4 ft 3½ in) deep.

I set the pit floor at **3 ft 6 in**. The furnace top is then at **19 ft 2 in**, 10 in under the limit, and the excavation at 5 ft 0 in, 21 in above high water. I used spare height to buy that margin because 2025 was an ordinary year, the readings are monthly, and the piezometer is 40 ft away.

(picture)

Section through the furnace over the water tank, from sheet 2 of the drawing. Not to scale here.

The pit is 6 ft 6 in from the sanitary line: your 5 ft, 6 in for how well the line is located, and 12 in for shoring. It has to be shored, because a 1½ to 1 slope would reach the line and the aisle. It clears the nearest footing by 5 ft 10 in against 3 ft required, and holds one full tank if one leaks.

#### 5. Why the furnace is electric and the ovens are gas

**Furnace.** Direct firing puts combustion products on the parts at 880 to 985 °F. Their moisture drives hydrogen into aluminum, which shows up as blisters and high-temperature oxidation, and 7075 is the most prone. Indirect gas avoids that but adds 24 in, which puts the furnace top at 20 ft 4 in with the deepest pit allowed. Electric is the only one that works.

**Ovens.** At 250 to 350 °F that damage does not occur, so direct gas is acceptable. Four electric ovens would take transformer A to 1,778 kVA.

| **Transformer A**                                 | **kVA**   |
|---------------------------------------------------|-----------|
| Highest demand, May 2026 (742 kW at 0.91), x 1.25 | 1,019     |
| New equipment: 384.6 kW at 0.95 power factor      | 405       |
| **Total, against 1,500**                          | **1,424** |

The 384.6 kW is furnace 293.8, tanks 22.4, cooler 3.7, oven fans 44.8, controls 5.0, and an allowance of 14.9 for hoists, gantry drive, burner blowers and rinse pump. Baumgart did not state those; 76 kVA is left if they run higher. Gas is 1,600 MBH in use and at most 1,940, against 2,500. Burners also lose 17% here, so each oven needs a 485 MBH standard-air rating to deliver 400.

#### 6. Age ovens

An oven cycle is 2.4 h to heat (2.0 h corrected for altitude), the hold, and 0.5 h to turn around. Ovens hold unattended but start only on shift. At 85%, a 24 h cycle gets 4.25 starts a week per oven and the 8 h frame cycle gets 8.5. Each charge is two racks.

| **Cycle**                                 | **Peak charges a week** | **Ovens needed** | **Installed**      |
|-------------------------------------------|-------------------------|------------------|--------------------|
| 7075-T6, 250 °F, 24 h (forgings and tube) | 9.5 (April)             | 2.22             | 3, shared with T73 |
| 7075-T73, 225 then 350 °F, 18 h with ramp | 1                       | 0.24             | shared with T6     |
| 6061-T6, 350 °F, 8 h                      | 5.3 (February)          | 0.62             | 1                  |

Pooling all cycles in three ovens would need 3.05, so it is four. 2024-T4 needs no oven. It waits 96 hours on shelves by the north wall.

#### 7. Frames from quench to age

Alignment must finish within 2 hours of quench. At 20 minutes to rinse and cart, then 7 minutes a frame, 34 frames take 139 minutes on two benches, 104 on three and 83 on four. Three would pass, but at 9 minutes a frame, which a hardtail could reach, three take 128. Four also covers one bench being down. The last frame load of a day must be quenched by 20:37. No freezer is needed.

#### 8. Layout, and what could change the answer

The drawing has the setting-out dimensions. The pit is at the east end because the sanitary line crosses the middle. The frame oven sits by the Bay B door. The aisle, the MDP-2 clearance, the compressor room and the Bay B door stay clear.

- **Heat-up at altitude.** If heat-ups run more than about 4% longer than I sized for, March does not fit. Baumgart must guarantee the times, and they are tested at acceptance.

- **Furnace idling hot overnight.** I assumed it can sit empty and hot with nobody in the building. Gregory, please confirm with the insurer.

- **Light parts in baskets.** I assumed 20 lb of gates and levers fits in a 2 in layer. The trial used 20 lb a basket.

- **Items I placed or sized myself:** rail gauge, control house, cooler and its outdoor position, jib, tank plate. Gregory, please check the cooler spot is clear of Bay B, where the compressor room door opens, and that supply is 480 V.

#### Furnace and quench data sheet, for quotation

Ref. Baumgart B26-0447. Corbin & Thale Mountain Equipment, Plant 2, Bay C, Denver. Quote to these values. State any you cannot meet. Do not substitute.

| **Item**                                 | **Requirement**                                                                                                                                                                                                                                         |
|------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Site and standards**                   |                                                                                                                                                                                                                                                         |
| Site                                     | 5,215 ft elevation. Air 0.825 of standard, 0.062 lb/cu ft. Indoors. Rate every fan, burner, blower and motor for this, not for standard air                                                                                                             |
| Supply                                   | 480 V, 3 phase, 60 Hz (to be confirmed). Natural gas, 2 psi header                                                                                                                                                                                      |
| Duty                                     | 05:30 to 22:00, Monday to Friday. Unattended nights and weekends                                                                                                                                                                                        |
| Standards                                | AMS 2770; MPS-214 Rev F, which governs where tighter; AMS 2750 Furnace Class 2 (±10 °F), Instrumentation Type D, for furnace and ovens                                                                                                                  |
| **Solution furnace, quantity 1**         |                                                                                                                                                                                                                                                         |
| Type                                     | DB-60120, drop-bottom gantry on rails. Electric, 264 kW. No combustion products in the work chamber                                                                                                                                                     |
| Work zone and load                       | 60 W x 120 L x 48 H in. 3,000 lb gross                                                                                                                                                                                                                  |
| Setpoints                                | 880, 920 and 985 °F. Up 880 to 985 in 25 min; down in 60 min; both stabilized                                                                                                                                                                           |
| Recirculation                            | 2 x 20 hp, 46,000 cfm at site density, motors rated for 5,215 ft                                                                                                                                                                                        |
| Heat-up guarantee at site                | Door closed to coldest load couple within 10 °F of setpoint, as trial T-2611: forgings, 60 baskets x 20 lb at 880 °F, **94 min**; tube, 6 tiers x 160 at 880 °F, **52 min**; 34 frames at 985 °F, **43 min**                                            |
| Work cycle                               | Pick up and close 6 min. Drop, immerse and release 8 min                                                                                                                                                                                                |
| Quench delay                             | Door open 3.0 s, ramp 0.5 s, lowering 90 ft/min and no faster. From first door movement to load fully under, at most **6.6 s** at 24 in load height, **7.3 s** at 36 in, **7.9 s** at 48 in. Timer records every drop                                   |
| Envelope                                 | 11 ft 0 in in travel x 16 ft 0 in. T = 110 in. Hearth plane 6 ft 0 in above floor. **Nothing above 19 ft 2 in**, including hoist, vents and cable                                                                                                       |
| Travel                                   | Three stops at 11 ft 0¾ in: PAG tank, water tank, load station. Rails flush in slab, carried on beams over the pit                                                                                                                                      |
| Load thermocouples                       | At least 2 plug-in points that travel with the load, plus control, recording and over-temperature couples. Soak timer starts from the coldest load couple                                                                                               |
| **Quench tanks, quantity 2**             |                                                                                                                                                                                                                                                         |
| Service                                  | Tank 1: PAG, 16 to 20%. Tank 2: water                                                                                                                                                                                                                   |
| Size, each                               | Inside 96 x 156 in, 90 in deep. Liquid 78 in: 18 under the load, 48, and 12 over. Freeboard 12 in. About 5,060 gal. Stainless, 3/8 in plate                                                                                                             |
| Levels                                   | Rim 4 ft 4 in above floor. Pit floor 3 ft 6 in below. 4 in grillage, trimmed for plate thickness. 30 in clear to pit walls, 36 in between tanks                                                                                                         |
| Temperature                              | At or below 90 °F at entry, never above 110 °F. Interlock blocks the drop above 90 °F. Record before and after each quench                                                                                                                              |
| Agitation and pump                       | 2 x 5 hp propeller agitators with draft tubes and baffles, variable speed, and a 5 hp circulating pump with filter, per tank. Immersion timer, 5 min minimum                                                                                            |
| Cooler                                   | One evaporative cooler outdoors, 5 hp fan, **350 MBH** at 85 °F return and 65 °F wet bulb at site. Two separate closed circuits; PAG never in contact with spray or air. Freeze protected                                                               |
| Rinse and unloading                      | Drain and rinse stand for a 60 x 120 in rack. Jib, 2 ton, 13 ft 6 in reach, top at 14 ft 6 in, interlocked with the gantry                                                                                                                              |
| **Racks, stainless**                     |                                                                                                                                                                                                                                                         |
| Quantity                                 | 6 basket, 6 tube, 4 frame. 440 baskets, 24 x 20 in                                                                                                                                                                                                      |
| Loading                                  | Basket: 15 x 4 tiers at 12 in, 20 lb each. Tube, 46 in long: 160 x 6 tiers at 8 in; **3 tiers for walls under 0.032 in**, marked on the rack. Frame: 34, overall 36 in high                                                                             |
| **Age ovens, type AO-2, quantity 4**     |                                                                                                                                                                                                                                                         |
| Size                                     | Inside 126 x 126 x 66 in. Outside 13 ft 6 in x 13 ft 0 in x 9 ft 2 in. Two 60 x 120 in racks                                                                                                                                                            |
| Heating                                  | Direct-fired gas, **400 MBH delivered at site** (about 485 MBH standard-air rating). 15 hp fan. Vent through wall, below 20 ft                                                                                                                          |
| Cycles                                   | 250 °F for 24 h. 225 °F for 8 h, 1 h ramp, 350 °F for 9 h. 350 °F for 8 h. Load to temperature in 2.4 h at site, two full basket racks, 4,320 lb gross. Hold starts from the coldest load couple                                                        |
| Unattended                               | Completes the hold, then heat off and stays shut. No restart without an operator. Flame safeguard and over-temperature cut-out to suit                                                                                                                  |
| **Controls and records**                 |                                                                                                                                                                                                                                                         |
| Control house                            | One, 5 kW. Chart, load card, quench delay and quenchant temperatures stored per load, kept 10 years                                                                                                                                                     |
| **Acceptance at site**                   |                                                                                                                                                                                                                                                         |
| Tests                                    | Uniformity survey at 880, 920 and 985 °F, and at 225, 250 and 350 °F. Three heat-ups against the guarantee. Ten timed drops at each load height. Quenchant rise with a full forging load                                                                |
| **Baumgart to state with the quotation** |                                                                                                                                                                                                                                                         |
| Information                              | Nameplate of every motor and heater, including hoists, gantry drive and blowers (15 kW allowed in total). Wheel loads and rail gauge. Weight of hearth and lifting frame. Tank and oven weights. Burner turndown. Delivery. Any exception to this sheet |
| Not in Baumgart's scope                  | Pit, slab, power and gas to the equipment, wall openings, alignment benches, PAG concentrate                                                                                                                                                            |

## Bay\_C\_heat\_treat\_layout.pdf

[Open the file](output/Bay_C_heat_treat_layout.pdf) · PDF, 58 KB

```
--- page 1 of 2 ---
MAIN AISLE 10'-0"   KEEP CLEAR FULL LENGTH   FIRE EXIT AND FORK ROUTE TO BAY D
DOOR 6'-0" TO BAY B
(alignment benches)
OH DOOR 10'-0"
WEST YARD
OPENING 10'-0"
TO BAY D
1
2
3
4
5
6
7
A
B
6" SANITARY, INVERT 3'-8"
BELOW SLAB. DO NOT DIG
COMPRESSOR ROOM
(stays)
GAS 2 PSI
MDP-2 (stays)
KEEP CLEAR
AGE OVEN 1
7075
gas
AGE OVEN 2
7075
gas
AGE OVEN 3
7075
gas
AGE OVEN 4
6061 frames
gas
S1 STAGING
S2 STAGING
F1 FRAME
RE-RACK
      R  DRAIN
         AND RINSE
H  2024-T4 HOLD, 96 h
LANE 6'-0"
QUENCH TANK 1
PAG 16 to 20%
8'-0" x 13'-0" inside
QUENCH TANK 2
WATER
8'-0" x 13'-0" inside
L  LOAD
STATION
FURNACE, DB-60120
over Tank 2
furnace
at load
furnace
over Tank 1
B1 BUILD
B2 BUILD
J  JIB 2 TON
P PUMPS,
FILTERS,
HEAT EXCH.
C  CONTROL HOUSE
10'-0" x 6'-0"
E  EVAPORATIVE
COOLER, outdoors
guard rail along pit and gantry travel
A
A
B
B
6'-6"
2'-6"
13'-0"
5'-3"
2'-6"
11'-0¾"
11'-0¾"
3'-6"
2'-6"
13'-6"
2'-0"
40'-0"
10'-0"
1'-0"
20'-2"
8'-10"
2'-6"
13'-0"
5'-6"
13'-6"
2'-0"
13'-6"
11'-6"
13'-6"
2'-6"
26'-2"
11'-0"
5'-0"
20'-0"
20'-0"
20'-0"
20'-0"
20'-0"
20'-0"
120'-0"
PLAN, NORTH UP
N
0'
5'
10'
15'
20'
1/8" = 1'-0"
Tag
Item
Size, E-W x N-S
West face
South face
Pit, outside of walls
26'-2" x 20'-2"
77'-6"
11'-0"
Pit, inside of walls
24'-2" x 18'-2"
78'-6"
12'-0"
T1
Quench tank 1, PAG, outside
8'-0¾" x 13'-0¾"
81'-0¼"
14'-6½"
T2
Quench tank 2, water, outside
8'-0¾" x 13'-0¾"
92'-1"
14'-6½"
Furnace over Tank 2, centerlines
11'-0" x 16'-0"
CL 96'-1½"
CL 21'-1"
L
Load station, rack centerlines
5'-0" x 10'-0"
CL 107'-2"
CL 21'-1"
Gantry rails, centerlines (gauge assumed)
36'-4" long
78'-0"
13'-5" / 28'-9"
O1
Age oven 1, door east
13'-0" x 13'-6"
2'-6"
12'-6"
O2
Age oven 2, door south
13'-6" x 13'-0"
21'-0"
24'-6"
O3
Age oven 3, door south
13'-6" x 13'-0"
36'-6"
24'-6"
O4
Age oven 4, door north
13'-6" x 13'-0"
61'-6"
12'-6"
SETTING OUT. West face from grid 1, south face from grid A. Both are inside wall faces.
Tag
Item
Size, E-W x N-S
West face
South face
R
Drain and rinse stand
10'-0" x 5'-0"
74'-2"
33'-0"
J
Jib mast, 2 ton, 13'-6" reach
CL 90'-7"
CL 33'-0"
P
Pumps, filters, heat exchangers
4'-2" x 5'-0"
93'-6"
33'-8"
C
Control house (size assumed)
10'-0" x 6'-0"
98'-8"
33'-6"
E
Evaporative cooler, outdoors (size assumed)
8'-0" x 6'-0"
104'-6"
43'-0"
H
2024-T4 hold shelves, 63 baskets
15'-0" x 2'-0"
58'-10"
38'-0"
S1, S2
Rack staging ahead of the ovens
10'-0" x 5'-0"
22'-9", 38'-3"
10'-6"
F1
Frames back on the age rack
5'-0" x 10'-0"
56'-0"
14'-8"
B1, B2
Build the next loads
5'-0" x 10'-0"
114'-8"
11'-2", 21'-10"
NOTES
1. Nothing in Bay C stands above 20'-0". Furnace top is 19'-2" (sheet 2).
2. Pit outside face is 6'-6" from the sanitary line: 5'-0" required, 6 in for how well
    the line is located, 12 in for shoring. Shore the pit; do not slope it.
3. Pit clears the nearest footing edge by 5'-10" (3'-0" required).
4. Pit needs a structural engineer's design before anyone digs.
5. Oven and burner vents leave through the north or west wall, below 20'-0".
6. Jib boom parks along the north side before the gantry moves. Interlock both.
7. Existing conditions from A-203 rev 4. Field-check before marking. Confirm the
    outdoor wall at grid 6 to 7 is clear of Bay B, and where the compressor room door is.
8. Two more alignment benches go in Bay B (not shown). Rails are flush in the slab.
OWNER
CORBIN & THALE MOUNTAIN EQUIPMENT
Plant 2, Bay C, Denver
TITLE
ALUMINUM HEAT TREAT LINE
Plan and setting out
SCALE ON 11 x 17, PRINTED AT 100%
1/8" = 1'-0"
ISSUE
For review and pricing
24 June 2026
CHECKED
SHEET
1 of 2

--- page 2 of 2 ---
QUENCH TANK 1
PAG, 16 to 20%
5,060 US gal
QUENCH TANK 2, WATER, 5,060 US gal
FAN 20 hp
FAN 20 hp
LOAD HOIST
FURNACE DB-60120, ELECTRIC 264 kW
WORK ZONE 60 x 120 x 48 in
load, immersed
+21'-6"  sprinkler deflectors
+20'-0"  HEIGHT LIMIT
+19'-2"  top of furnace
+10'-0"  top of work zone
+6'-0"  hearth plane
+4'-4"  tank rim
+3'-4"  quenchant
0'-0"  floor slab
-3'-6"  pit floor
-5'-0"  bottom of excavation
-6'-9½"  high groundwater
(6.8 ft, PZ-3, July 2025)
5'-0"
1'-9½"
4'-0"
9'-2"
0'-10"
1'-8"
1'-0"
2'-8"
26'-2"
2'-6¼"
3'-0"
2'-6¼"
8'-0"
11'-0"
grating
over pit
12 in concrete on 6 in crushed rock
SECTION A-A, LOOKING NORTH.  1/4" = 1'-0"
0'
2'
4'
6'
8'
LOAD RACK
60 baskets, 4 tiers
load, immersed
FURNACE
DB-60120
JIB, boom
parked, 14'-6"
20'-0" LIMIT
AISLE
B
footing
bottom 4'-0"
20'-2"
16'-0"
5'-10"
13'-0"
2'-6½"
2'-6½"
1'-0"
rail gauge 15'-4" (assumed)
8'-10"
SECTION B-B, LOOKING EAST.  3/16" = 1'-0"
QUENCH DELAY, door starts to open until the load is under
Load
Load height
Travel
Delay
Limit
Baskets, 4 tiers
48 in
80 in
7.9 s
15 s
Tube, wall 0.90 mm and up, 6 tiers
48 in
80 in
7.9 s
10 s
Tube, thinner or butted, 3 tiers
24 in
56 in
6.6 s
7 s
Frames, except Harrier SL
36 in
68 in
7.3 s
10 s
Harrier SL frame: not allowed
36 in
68 in
7.3 s
7 s
NOTES
1. Pit floor may go no lower than 4'-3½" below the slab: 12 in above high groundwater, 12 in concrete,
    6 in rock. This pit stops at 3'-6" so the excavation stays 21½ in above it. 2025 was an ordinary year.
2. Door opens in 3.0 s, hoist ramp 0.5 s, lowering at 90 ft/min (18 in/s). Travel is 32 in plus load height.
3. Hold the hearth at 6'-0" and the furnace top at or under 19'-2". Tank plate comes out of the grillage.
4. The pit can hold one full tank (6,500 gal free, 5,060 gal in a tank).
5. Tank rim is 4'-4" above the floor and serves as the guard at the tank edge.
6. Pit walls carry fork traffic in the aisle 12 in away. Structural engineer to design.
7. Furnace outline, gantry legs and jib are schematic. Baumgart confirms on the
    approval drawing. Furnace envelope and levels are not to grow.
OWNER
CORBIN & THALE MOUNTAIN EQUIPMENT
Plant 2, Bay C, Denver
TITLE
ALUMINUM HEAT TREAT LINE
Sections through furnace and quench
SCALE ON 11 x 17, PRINTED AT 100%
A-A 1/4" = 1'-0"
B-B 3/16" = 1'-0"
ISSUE
For review and pricing
24 June 2026
CHECKED
SHEET
2 of 2
```

## Bay\_C\_sizing\_workbook.xlsx

[Open the file](output/Bay_C_sizing_workbook.xlsx) · Excel workbook, 91 KB

**Sheet: Summary**

| Bay C aluminum heat treat: sizing summary |   |   |   |
|---|---|---|---|
| Every figure on this sheet is a formula. Change the forecast on Forecast, or the growth cell on Inputs, and read the checks here. |   |   |   |
| Result | Value | Check | Note |
| Furnace |   |   |   |
| Furnace model | DB-60120 |   | One drop-bottom furnace, electric |
| Busiest month | Mar |   | Forecast by month, over the production days in that month |
| Furnace hours needed per week, busiest month | 66.5809 | OK | Every part except group RB (Harrier SL) |
| Planned hours per week | 68 |   | 80 h x 85% |
| Share of planned hours used | 0.9791 |   |   |
| Hours needed with the Harrier SL added | 68.0064 | OK | Read to 0.1 h. The SL is not in the plan until its quench delay is solved |
| Growth on every SKU that still fits | 0.0239 |   | Without the SL |
| Quench |   |   |   |
| Longest delay, forgings and blanks, s (limit 15) | 7.9444 | OK |   |
| Delay, thin tube, s (limit 7) | 6.6111 | OK | Holds only at the tier count on Loads, column K |
| Delay, heavier tube, s (limit 10) | 7.9444 | OK |   |
| Delay, frames, s (limit 10) | 7.2778 | OK |   |
| Delay, Harrier SL frame, s (limit 7) | 7.2778 | NO, late | Too slow on the standard frame rack |
| Highest quenchant temperature, °F (limit 110) | 99.9052 | OK | From 90 °F, at the gross load limit |
| Frames and ovens |   |   |   |
| Quench to last frame aligned, min (limit 120) | 83 | OK | With the benches on Inputs |
| Age ovens needed, 7075 | 2.4592 | OK | Installed: see Inputs |
| Age ovens needed, 6061 | 0.6245 | OK |   |
| Bay and services |   |   |   |
| Bottom of excavation above high groundwater, in (at least 12) | 21.6 | OK |   |
| Furnace below the 20 ft limit, in | 10 | OK |   |
| Transformer A under the electrician's rule, kVA (limit 1,500) | 1424.1 | OK |   |
| Gas, MBH (limit 2,500) | 1938.52 | OK |   |
| How to use this workbook |   |   |   |
| Change quantities on Forecast, column K, or add SKUs in the blank rows there. Loads, hours, ovens and checks follow. |   |   |   |
| To try growth across the board, type it on Inputs, first line. |   |   |   |
| A new SKU finds its own load group from its form, temper, section and wall. A wall under 0.032 in puts a frame in group RB. |   |   |   |
| The furnace model on Inputs can be changed to see the other three sizes. Pit, power, quench and oven sheets follow it. |   |   |   |
| Green is inside the limit, red is outside. |   |   |   |

(1 chart on this sheet)

**Sheet: Inputs**

| Inputs and assumptions |   |   |   |   |   |
|---|---|---|---|---|---|
| Blue on cream = typed input. Everything else in the workbook is calculated. |   |   |   |   |   |
| Forecast and calendar | Value | Unit |   |   | Source / note |
| Volume change on every SKU | 0 |   |   |   | Type 5% here to try a 5% larger forecast |
| Rework re-treated | 0.02 |   |   |   | Forecast, Planning notes |
| Running hours per week | 80 | h |   |   | G. Turner, 10 Jun 2026 (two shifts, Mon to Fri) |
| Share of running hours to plan on | 0.85 |   |   |   | G. Turner |
| Planned hours per week | 68 | h |   |   | Calculated |
| Working days per week | 5 | d |   |   |   |
| First shift starts | 5.5 | h |   |   | 05:30 |
| Second shift ends | 22 | h |   |   | 22:00. Nobody in the building after this |
| Furnace model and site air | Value | Unit |   |   | Source / note |
| Furnace model used in the design | DB-60120 |   |   |   | Pick from the list (DB-4872, DB-4896, DB-6096, DB-60120) |
| Model number in the table below | 4 |   |   |   | Calculated |
| Site elevation | 5215 | ft |   |   | Pierce letter, 27 May 2026 |
| Air density relative to standard | 0.8254 |   |   |   | Standard atmosphere pressure ratio. Baumgart rates on 0.075 lb/cu ft |
| Correct lab heat-up for altitude? (1 = yes, 0 = no) | 1 |   |   |   | Set to 0 only to see the sea-level answer |
| Heat-up multiplier | 1.2116 |   |   |   | Same fan volume moves less air mass, so time is taken in inverse proportion. Upper estimate: scaling only the part-to-air lag gives 1.14 to 1.18 |
| Furnace work cycle | Value | Unit |   |   | Source / note |
| Pick up load and close | 6 | min |   |   | Baumgart B26-0447 |
| Drop, immerse, release to hoist | 8 | min |   |   | Baumgart B26-0447. Includes the 5 min immersion of MPS-214 3.2 |
| Setpoint up, 880 to 985 in one or two steps | 25 | min |   |   | Baumgart B26-0447 |
| Setpoint down, 985 to 880 | 60 | min |   |   | Baumgart B26-0447 |
| Round trips of setpoint per week | 5 |   |   |   | Frames run every day (Planning note); 7075 runs every day too |
| Fewest 2024 loads per week | 1 |   |   |   | Planning note: each alloy at least once a week |
| Drop into the quench | Value | Unit |   |   | Source / note |
| Door open from signal | 3 | s |   |   | Baumgart B26-0447 |
| Hoist ramp | 0.5 | s |   |   | Baumgart B26-0447 |
| Lowering speed | 90 | ft/min |   |   | Baumgart B26-0447, the most they warrant |
| Hearth plane above tank rim | 20 | in |   |   | Baumgart B26-0447 |
| Liquid below tank rim | 12 | in |   |   | Baumgart B26-0447 |
| Baumgart range (B26-0447, sections 1 and 3) |   |   |   |   |   |
| Model | DB-4872 | DB-4896 | DB-6096 | DB-60120 |   |
| Work zone W, in | 48 | 48 | 60 | 60 |   |
| Work zone L, in | 72 | 96 | 96 | 120 |   |
| Work zone H, in | 36 | 48 | 60 | 48 |   |
| T, work zone roof to top of furnace, in | 106 | 108 | 112 | 110 |   |
| Gross load limit, lb | 1400 | 2000 | 3000 | 3000 |   |
| Heaters, electric, kW | 132 | 180 | 240 | 264 |   |
| Recirculation fans, total hp | 25 | 30 | 40 | 40 |   |
| Baskets per tier | 6 | 8 | 12 | 15 |   |
| Basket tiers, full rack | 3 | 4 | 5 | 4 |   |
| Tubes per tier | 96 | 128 | 128 | 160 |   |
| Tube tiers, full rack | 4 | 6 | 7 | 6 |   |
| Frames per rack | 20 | 27 | 27 | 34 |   |
| Basket rack, empty, lb | 240 | 320 | 400 | 420 |   |
| Tube rack, empty, lb | 260 | 350 | 440 | 460 |   |
| Frame rack, empty, lb | 220 | 300 | 360 | 380 |   |
| Racks and baskets | Value | Unit |   |   | Source / note |
| Parts per basket, most | 20 | lb |   |   | MPS-214 2.4. The trial ran 20 lb in every basket. Check that gates and levers also pack 20 lb in a 2 in layer |
| Basket, empty | 9 | lb |   |   | Baumgart B26-0447 |
| Basket tier pitch | 12 | in |   |   | MPS-214 2.4 |
| Tube tier pitch | 8 | in |   |   | Baumgart B26-0447 |
| Frame rack height, base plus frame | 36 | in |   |   | Baumgart B26-0447: 6 in base, frames stand 30 in |
| Soak table, MPS-214 2.3. Section over, in | Soak, min |   |   |   | Read as: section above this value and up to the next |
| 0 | 25 | min |   |   | up to 0.032 |
| 0.032 | 30 | min |   |   | 0.033 to 0.063 |
| 0.063 | 35 | min |   |   | 0.064 to 0.090 |
| 0.09 | 40 | min |   |   | 0.091 to 0.125 |
| 0.125 | 50 | min |   |   | 0.126 to 0.250 |

… (22 more rows in the original file)

**Sheet: Forecast**

| 2028 forecast by SKU, with the treatment each SKU needs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue cells are H. Olson's forecast 26-05 (29 May 2026). Change quantities in column K, or add SKUs in the blank rows. Columns M to T are formulas. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SKU | Description | Alloy | Temper | Form | Profile | Min section, in | Max section, in | Wall, mm | Weight, lb ea | 2028 qty | Note | Thinnest wall, mm | Thickest wall, mm | Thinnest, in | Thickest, in |
| CH-1010 | Vireo wiregate carabiner body | 7075 | T6 | Forging | Climbing | 0.188 | 0.375 |   | 0.071 | 412000 | Highest runner |   |   | 0.188 | 0.375 |
| CH-1012 | Vireo keylock carabiner body | 7075 | T6 | Forging | Climbing | 0.188 | 0.375 |   | 0.078 | 268000 |   |   |   | 0.188 | 0.375 |
| CH-1020 | Tarn D carabiner body | 7075 | T6 | Forging | Climbing | 0.21 | 0.394 |   | 0.092 | 305000 |   |   |   | 0.21 | 0.394 |
| CH-1022 | Tarn D bent-gate body | 7075 | T6 | Forging | Climbing | 0.21 | 0.394 |   | 0.094 | 181000 |   |   |   | 0.21 | 0.394 |
| CH-1030 | Switchback HMS locker body | 7075 | T6 | Forging | Climbing | 0.225 | 0.472 |   | 0.148 | 236000 |   |   |   | 0.225 | 0.472 |
| CH-1032 | Switchback mini locker body | 7075 | T6 | Forging | Climbing | 0.205 | 0.433 |   | 0.112 | 164000 |   |   |   | 0.205 | 0.433 |
| CH-1040 | Gate, solid, 60 mm | 7075 | T6 | Forging | Climbing | 0.125 | 0.276 |   | 0.018 | 610000 |   |   |   | 0.125 | 0.276 |
| CH-1042 | Gate, locker, threaded | 7075 | T6 | Forging | Climbing | 0.118 | 0.315 |   | 0.026 | 402000 |   |   |   | 0.118 | 0.315 |
| CH-1110 | Parley tube belay body | 7075 | T6 | Forging | Climbing | 0.14 | 0.406 |   | 0.118 | 97000 |   |   |   | 0.14 | 0.406 |
| CH-1114 | Parley Guide belay body | 7075 | T6 | Forging | Climbing | 0.14 | 0.438 |   | 0.154 | 76000 |   |   |   | 0.14 | 0.438 |
| CH-1120 | Figure-8 descender | 7075 | T6 | Forging | Climbing | 0.375 | 0.472 |   | 0.232 | 41000 |   |   |   | 0.375 | 0.472 |
| CH-1132 | Ice axe head blank, Couloir | 7075 | T6 | Forging | Climbing | 0.16 | 0.5 |   | 0.412 | 28500 |   |   |   | 0.16 | 0.5 |
| CH-1134 | Ice axe spike socket | 7075 | T6 | Forging | Climbing | 0.098 | 0.344 |   | 0.126 | 28500 |   |   |   | 0.098 | 0.344 |
| CH-1140 | Crampon heel lever | 7075 | T6 | Forging | Climbing | 0.095 | 0.25 |   | 0.061 | 88000 |   |   |   | 0.095 | 0.25 |
| CH-1150 | Pulley side plate, 2 in | 7075 | T6 | Forging | Climbing | 0.157 | 0.315 |   | 0.108 | 72000 |   |   |   | 0.157 | 0.315 |
| CH-1160 | Trekking pole flick-lever | 7075 | T6 | Forging | Climbing | 0.092 | 0.22 |   | 0.022 | 355000 |   |   |   | 0.092 | 0.22 |
| BC-2010 | Crank arm RH, Meridian | 7075 | T6 | Forging | Bike parts | 0.24 | 0.63 |   | 0.585 | 46000 |   |   |   | 0.24 | 0.63 |
| BC-2011 | Crank arm LH, Meridian | 7075 | T6 | Forging | Bike parts | 0.24 | 0.591 |   | 0.462 | 46000 |   |   |   | 0.24 | 0.591 |
| BC-2020 | Crank arm RH, OEM 170/175 | 7075 | T6 | Forging | Bike parts | 0.256 | 0.669 |   | 0.64 | 38500 | OEM contract through 2029 |   |   | 0.256 | 0.669 |
| BC-2021 | Crank arm LH, OEM 170/175 | 7075 | T6 | Forging | Bike parts | 0.256 | 0.63 |   | 0.508 | 38500 |   |   |   | 0.256 | 0.63 |
| BC-2030 | Stem body 31.8 | 7075 | T6 | Forging | Bike parts | 0.102 | 0.433 |   | 0.246 | 61000 |   |   |   | 0.102 | 0.433 |
| BC-2031 | Stem faceplate | 7075 | T6 | Forging | Bike parts | 0.118 | 0.315 |   | 0.052 | 64000 |   |   |   | 0.118 | 0.315 |
| BC-2040 | Seatpost head clamp, upper | 7075 | T6 | Forging | Bike parts | 0.126 | 0.354 |   | 0.064 | 83000 |   |   |   | 0.126 | 0.354 |
| BC-2041 | Seatpost head clamp, lower | 7075 | T6 | Forging | Bike parts | 0.126 | 0.394 |   | 0.081 | 83000 |   |   |   | 0.126 | 0.394 |
| BC-2050 | Brake lever blade | 7075 | T6 | Forging | Bike parts | 0.094 | 0.276 |   | 0.066 | 118000 |   |   |   | 0.094 | 0.276 |
| BC-2060 | Pedal body, Ledge | 7075 | T6 | Forging | Bike parts | 0.11 | 0.472 |   | 0.318 | 52000 |   |   |   | 0.11 | 0.472 |
| RG-3010 | Rescue carabiner body, 50 kN | 7075 | T73 | Forging | Rigging | 0.275 | 0.492 |   | 0.318 | 44000 | T73 per customer (marine / rescue) |   |   | 0.275 | 0.492 |
| RG-3014 | Anchor plate, 5-hole | 7075 | T73 | Forging | Rigging | 0.312 | 0.394 |   | 0.486 | 21500 |   |   |   | 0.312 | 0.394 |
| RG-3020 | Swivel body | 7075 | T73 | Forging | Rigging | 0.22 | 0.495 |   | 0.402 | 18000 |   |   |   | 0.22 | 0.495 |
| RG-3022 | Swivel eye | 7075 | T73 | Forging | Rigging | 0.236 | 0.472 |   | 0.277 | 18000 |   |   |   | 0.236 | 0.472 |
| RG-3030 | Bolt hanger, marine | 7075 | T73 | Forging | Rigging | 0.157 | 0.157 |   | 0.082 | 134000 | T73, seawater use |   |   | 0.157 | 0.157 |
| RG-3040 | Rope-grab shell | 7075 | T73 | Forging | Rigging | 0.138 | 0.315 |   | 0.294 | 23500 |   |   |   | 0.138 | 0.315 |
| CM-4010 | Cam lobe, sizes .3-.75 | 2024 | T4 | Plate blank | Climbing | 0.196 | 0.25 |   | 0.043 | 158000 | Natural age only |   |   | 0.196 | 0.25 |
| CM-4012 | Cam lobe, sizes 1-4 | 2024 | T4 | Plate blank | Climbing | 0.196 | 0.25 |   | 0.112 | 121000 | Natural age only |   |   | 0.196 | 0.25 |
| CR-4020 | Chainring 32T blank | 2024 | T4 | Plate blank | Bike parts | 0.094 | 0.157 |   | 0.124 | 39000 | Natural age only |   |   | 0.094 | 0.157 |
| CR-4024 | Chainring 36T blank | 2024 | T4 | Plate blank | Bike parts | 0.094 | 0.157 |   | 0.151 | 26000 | Natural age only |   |   | 0.094 | 0.157 |
| TP-5010 | Tent pole tube 8.5 mm UL | 7075 | T6 | Drawn tube, 46 in | Tube |   |   | 0.60 | 0.042 | 31500 |   | 0.6 | 0.6 | 0.0236 | 0.0236 |
| TP-5012 | Tent pole tube 9.0 mm | 7075 | T6 | Drawn tube, 46 in | Tube |   |   | 0.65 | 0.047 | 42000 |   | 0.65 | 0.65 | 0.0256 | 0.0256 |
| TP-5014 | Tent pole tube 9.6 mm | 7075 | T6 | Drawn tube, 46 in | Tube |   |   | 0.70 | 0.054 | 27500 |   | 0.7 | 0.7 | 0.0276 | 0.0276 |
| TP-5020 | Tent pole tube 11 mm, 4-season | 7075 | T6 | Drawn tube, 46 in | Tube |   |   | 0.90 | 0.079 | 14000 |   | 0.9 | 0.9 | 0.0354 | 0.0354 |
| TK-5110 | Trekking upper 18 mm | 7075 | T6 | Drawn tube, 46 in | Tube |   |   | 1.00 | 0.147 | 26500 |   | 1 | 1 | 0.0394 | 0.0394 |
| TK-5112 | Trekking middle 16 mm | 7075 | T6 | Drawn tube, 46 in | Tube |   |   | 1.00 | 0.13 | 26500 |   | 1 | 1 | 0.0394 | 0.0394 |
| TK-5114 | Trekking lower 14 mm, butted | 7075 | T6 | Drawn tube, 46 in | Tube |   |   | 1.05/0.75 | 0.092 | 21000 | OD ends / centre | 0.75 | 1.05 | 0.0295 | 0.0413 |
| TK-5120 | Ski pole shaft 18 mm | 7075 | T6 | Drawn tube, 46 in | Tube |   |   | 1.20 | 0.174 | 18500 |   | 1.2 | 1.2 | 0.0472 | 0.0472 |
| FR-6010 | Harrier road frame | 6061 | T6 | Welded frame | Frames |   |   | 1.8/1.1/1.8 | 3.42 | 2150 |   | 1.1 | 1.8 | 0.0433 | 0.0709 |
| FR-6012 | Harrier disc road frame | 6061 | T6 | Welded frame | Frames |   |   | 1.8/1.1/1.8 | 3.61 | 1900 |   | 1.1 | 1.8 | 0.0433 | 0.0709 |
| FR-6016 | Harrier SL frame | 6061 | T6 | Welded frame | Frames |   |   | 1.2/0.7/1.2 | 2.58 | 1150 | New for MY28. 1,150 is the marketing number | 0.7 | 1.2 | 0.0276 | 0.0472 |
| FR-6020 | Bracken gravel frame | 6061 | T6 | Welded frame | Frames |   |   | 1.9/1.2/1.9 | 3.88 | 2350 |   | 1.2 | 1.9 | 0.0472 | 0.0748 |
| FR-6030 | Outlier hardtail 29 frame | 6061 | T6 | Welded frame | Frames |   |   | 2.0/1.3/2.0 | 4.22 | 2080 |   | 1.3 | 2 | 0.0512 | 0.0787 |
| FR-6032 | Outlier hardtail 27.5 frame | 6061 | T6 | Welded frame | Frames |   |   | 2.0/1.3/2.0 | 4.11 | 820 |   | 1.3 | 2 | 0.0512 | 0.0787 |
| FR-6040 | Commons city frame | 6061 | T6 | Welded frame | Frames |   |   | 1.6/1.6/1.6 | 4.75 | 1260 | Straight gauge | 1.6 | 1.6 | 0.063 | 0.063 |
| FR-6050 | Pika 24 youth frame | 6061 | T6 | Welded frame | Frames |   |   | 1.6/1.0/1.6 | 2.94 | 780 |   | 1 | 1.6 | 0.0394 | 0.063 |
| \* Pounds for basket-loaded parts (forgings and plate blanks), pieces for tubes and frames. Includes rework and any growth. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (6 more rows and more columns in the original file)

**Sheet: Trial**

| Baumgart trial T-2611: time for the coldest load thermocouple to come within 10 °F of setpoint |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MPS-214 2.3 starts the soak from the coldest load couple, not the control couple. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Setpoint | Coldest couple in range, min (lab) | Control couple in range, min (lab) | At Bay C, min | Load |   |   |   |   |   |   |   |   |   |   |
| 1 | 880 | 77.2 | 48.125 | 93.5333 | 7075 forgings, 60 baskets x 20 lb |   |   |   |   |   |   |   |   |   |   |
| 2 | 880 | 43.2 | 20.6364 | 52.3399 | 7075 tube, 6 tiers x 160 |   |   |   |   |   |   |   |   |   |   |
| 3 | 985 | 35.4615 | 15.7391 | 42.9642 | 6061 frames, 34 |   |   |   |   |   |   |   |   |   |   |
| run | min | setpoint | CTL | TC1 | TC2 | TC3 | TC4 | TC5 | TC6 | TC7 | TC8 | TC9 | Coldest | Load crosses | Control crosses |
| 1 | 0 | 880 | 599.8 | 77.5 | 78.2 | 77.4 | 78.1 | 77.8 | 77.4 | 78 | 77.4 | 77.9 | 77.4 |   |   |
| 1 | 2 | 880 | 635.9 | 188.2 | 177.1 | 183.1 | 167.4 | 149 | 163.1 | 179.2 | 172.5 | 185.5 | 149 |   |   |
| 1 | 4 | 880 | 669 | 283.1 | 265 | 273.4 | 248.1 | 215.4 | 239.6 | 267.2 | 255.7 | 278.7 | 215.4 |   |   |
| 1 | 6 | 880 | 696.1 | 365.2 | 341.3 | 352.2 | 320.1 | 277.2 | 309.6 | 344 | 330.3 | 359.1 | 277.2 |   |   |
| 1 | 8 | 880 | 719.9 | 435.3 | 409 | 421.9 | 384.8 | 334.6 | 372.1 | 412.3 | 396.8 | 428.2 | 334.6 |   |   |
| 1 | 10 | 880 | 741.5 | 495.5 | 467.6 | 481.8 | 442.1 | 386.8 | 427.7 | 471.3 | 455.2 | 488.7 | 386.8 |   |   |
| 1 | 12 | 880 | 759.5 | 547.8 | 519.8 | 533.6 | 493.9 | 434.8 | 479.4 | 523.6 | 506.3 | 540.9 | 434.8 |   |   |
| 1 | 14 | 880 | 774.2 | 593.2 | 565.2 | 579.4 | 539.7 | 478.4 | 524 | 568.6 | 551.2 | 585.7 | 478.4 |   |   |
| 1 | 16 | 880 | 788.1 | 631.1 | 604.2 | 618.4 | 579.1 | 518.4 | 564.5 | 608.6 | 591.4 | 624.7 | 518.4 |   |   |
| 1 | 18 | 880 | 800.5 | 665.5 | 640.1 | 652.7 | 615 | 555.1 | 600.6 | 643.3 | 628 | 658.1 | 555.1 |   |   |
| 1 | 20 | 880 | 810.4 | 693.5 | 669.8 | 681.9 | 647.1 | 588 | 632.3 | 673 | 658.3 | 688 | 588 |   |   |
| 1 | 22 | 880 | 820.5 | 719 | 696.8 | 708 | 675.3 | 617.8 | 662.2 | 700 | 686.4 | 713.7 | 617.8 |   |   |
| 1 | 24 | 880 | 827.6 | 740.1 | 719.6 | 730.5 | 699.2 | 644.9 | 686.7 | 722.2 | 709.7 | 734.7 | 644.9 |   |   |
| 1 | 26 | 880 | 833.9 | 758.4 | 740 | 749.6 | 721 | 670.6 | 709.9 | 742.4 | 730.8 | 754.2 | 670.6 |   |   |
| 1 | 28 | 880 | 840.3 | 774.5 | 758.8 | 767.5 | 740.9 | 692.2 | 729.3 | 759.9 | 749.5 | 770.6 | 692.2 |   |   |
| 1 | 30 | 880 | 846.1 | 788.5 | 773.2 | 782.2 | 758 | 711.7 | 747.7 | 775.2 | 766.1 | 786 | 711.7 |   |   |
| 1 | 32 | 880 | 850.6 | 801.3 | 787.2 | 794.2 | 772.4 | 730.5 | 763.5 | 789.7 | 780.1 | 797.4 | 730.5 |   |   |
| 1 | 34 | 880 | 854.5 | 812.2 | 799.9 | 806 | 786.5 | 746.6 | 777 | 801 | 792.6 | 807.9 | 746.6 |   |   |
| 1 | 36 | 880 | 856.8 | 820.3 | 809.4 | 815.6 | 798.3 | 760.6 | 790.3 | 811.8 | 804.5 | 817.8 | 760.6 |   |   |
| 1 | 38 | 880 | 860 | 828 | 818.3 | 823.3 | 808 | 774.3 | 801 | 820 | 813.7 | 826.5 | 774.3 |   |   |
| 1 | 40 | 880 | 862.3 | 835.5 | 827.2 | 831.5 | 817.2 | 785.3 | 809.7 | 828.2 | 821.6 | 833.6 | 785.3 |   |   |
| 1 | 42 | 880 | 865.8 | 841 | 833.4 | 838.1 | 825 | 795.3 | 818.1 | 834 | 829.8 | 839.8 | 795.3 |   |   |
| 1 | 44 | 880 | 866.6 | 846.7 | 840.2 | 843.2 | 831.4 | 805.1 | 825.6 | 839.7 | 836.3 | 844.9 | 805.1 |   |   |
| 1 | 46 | 880 | 868.8 | 851.3 | 844.6 | 848.4 | 838.1 | 812.9 | 832.3 | 845.2 | 840.9 | 849.4 | 812.9 |   |   |
| 1 | 48 | 880 | 869.9 | 854.4 | 848.8 | 852.6 | 842.7 | 820.7 | 838.6 | 850.6 | 846.1 | 853.9 | 820.7 |   |   |
| 1 | 50 | 880 | 871.5 | 857.9 | 853.3 | 855 | 847.5 | 827 | 842.9 | 854.3 | 850.1 | 856.8 | 827 |   | 48.125 |
| 1 | 52 | 880 | 872.9 | 860.9 | 856.5 | 858.9 | 851.7 | 833.7 | 847.5 | 857.3 | 853.9 | 859.6 | 833.7 |   |   |
| 1 | 54 | 880 | 874 | 863.3 | 859.8 | 862 | 855.8 | 838.5 | 852.1 | 860.2 | 857.6 | 862.8 | 838.5 |   |   |
| 1 | 56 | 880 | 874.4 | 865.6 | 862.3 | 864.6 | 858.6 | 843.8 | 856.1 | 862.4 | 860.5 | 865.4 | 843.8 |   |   |
| 1 | 58 | 880 | 875.6 | 866.9 | 864.1 | 866 | 860.5 | 847.1 | 857.9 | 865.3 | 863.3 | 867.3 | 847.1 |   |   |
| 1 | 60 | 880 | 875.3 | 869.4 | 866.8 | 867.4 | 864 | 851.8 | 860.8 | 867.6 | 865 | 868.5 | 851.8 |   |   |
| 1 | 62 | 880 | 877 | 871 | 867.9 | 869.4 | 865.6 | 854.2 | 863.1 | 868.4 | 867.4 | 869.3 | 854.2 |   |   |
| 1 | 64 | 880 | 876.9 | 871.7 | 869.2 | 870.6 | 867.6 | 857.4 | 864.9 | 870.8 | 869.1 | 872 | 857.4 |   |   |
| 1 | 66 | 880 | 876.7 | 872.5 | 870.5 | 872.5 | 868.7 | 859.4 | 867.2 | 872 | 870.6 | 872.1 | 859.4 |   |   |
| 1 | 68 | 880 | 877.1 | 874.4 | 872.4 | 873.4 | 869.8 | 861.6 | 869.2 | 872.4 | 870.8 | 874.1 | 861.6 |   |   |
| 1 | 70 | 880 | 878.1 | 875 | 872.7 | 874.5 | 871 | 864.8 | 870.3 | 873.3 | 872.6 | 874.9 | 864.8 |   |   |
| 1 | 72 | 880 | 877.9 | 874.8 | 874.2 | 874.4 | 872.1 | 865.7 | 870.9 | 873.9 | 873.2 | 874.8 | 865.7 |   |   |
| 1 | 74 | 880 | 878.8 | 875.6 | 874.9 | 875 | 873.4 | 867.1 | 872.2 | 874.4 | 874.7 | 875.8 | 867.1 |   |   |
| 1 | 76 | 880 | 878.2 | 876.4 | 876.2 | 875.5 | 874.9 | 869.1 | 873.5 | 876.2 | 874.9 | 876.3 | 869.1 |   |   |
| 1 | 78 | 880 | 879.1 | 877.6 | 876 | 877 | 875.4 | 870.6 | 874.2 | 876.1 | 875.1 | 876.2 | 870.6 | 77.2 |   |
| 1 | 80 | 880 | 878.4 | 877.6 | 876.3 | 876.5 | 875.2 | 872 | 875.6 | 877 | 876 | 876.8 | 872 |   |   |
| 1 | 82 | 880 | 878.8 | 877.6 | 876.6 | 877.3 | 876 | 873.2 | 876.3 | 877.2 | 876.4 | 878.2 | 873.2 |   |   |
| 1 | 84 | 880 | 878.9 | 877.8 | 876.8 | 877.6 | 876.8 | 873.4 | 875.8 | 877.6 | 876.5 | 877.5 | 873.4 |   |   |
| 1 | 86 | 880 | 878.7 | 878.1 | 877.2 | 877.4 | 876.9 | 873.8 | 876.8 | 877.9 | 877.9 | 878.4 | 873.8 |   |   |
| 1 | 88 | 880 | 879.7 | 879 | 877.9 | 878.1 | 878.2 | 874.4 | 877.4 | 878.3 | 877.2 | 878.9 | 874.4 |   |   |
| 1 | 90 | 880 | 880 | 878.8 | 878.7 | 879 | 877.4 | 875.5 | 877.5 | 878.9 | 878.6 | 879.1 | 875.5 |   |   |
| 1 | 92 | 880 | 879.7 | 879.4 | 878.8 | 879 | 877.8 | 875.4 | 877.3 | 878.4 | 877.8 | 879.2 | 875.4 |   |   |
| 1 | 94 | 880 | 879.7 | 879.2 | 878.9 | 879.1 | 878.4 | 875.8 | 878.5 | 879.1 | 878.6 | 879 | 875.8 |   |   |
| 1 | 96 | 880 | 879.9 | 878.5 | 879.2 | 878.7 | 878 | 876.6 | 878.6 | 878.5 | 879.1 | 879.7 | 876.6 |   |   |
| 1 | 98 | 880 | 879.7 | 879.1 | 879 | 879.4 | 879.1 | 877.4 | 878.7 | 878.5 | 878.4 | 878.9 | 877.4 |   |   |
| 1 | 100 | 880 | 880.1 | 879.1 | 879.3 | 878.6 | 878.3 | 877.3 | 879 | 879.5 | 879.3 | 879 | 877.3 |   |   |
| 1 | 102 | 880 | 879.8 | 879.4 | 879.2 | 878.8 | 879.6 | 877.5 | 879.6 | 879.9 | 878.5 | 879.3 | 877.5 |   |   |
| 1 | 104 | 880 | 880.3 | 880.2 | 879.3 | 879.1 | 878.8 | 878.8 | 878.6 | 879.5 | 878.8 | 879.5 | 878.6 |   |   |

… (80 more rows in the original file)

**Sheet: Loads**

| Load groups: what a load is, how long it takes, and whether it gets under in time |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A group is a set of parts that can share a load: same setpoint, quenchant, soak and quench delay limit (MPS-214 2.2). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Group | Parts | Setpoint, °F | Quench | Thickest, in | Soak, min | Thinnest, in | Delay limit, s | Tier pitch, in | Tiers the delay allows | Tiers used | Load height, in | Quench delay, s | Margin, s | Check | Load size (units) |
| FA | 7075 forgings to 0.500 in, T6 | 880 | Water | 0.5 | 60 | 0.092 | 15 | 12 | 14 | 4 | 48 | 7.9444 | 7.0556 | OK | 1200 |
| FB | 7075 forgings over 0.500 in (cranks), T6 | 880 | Water | 0.669 | 90 | 0.24 | 15 | 12 | 14 | 4 | 48 | 7.9444 | 7.0556 | OK | 1200 |
| FC | 7075 forgings, T73 | 880 | Water | 0.495 | 60 | 0.138 | 15 | 12 | 14 | 4 | 48 | 7.9444 | 7.0556 | OK | 1200 |
| PL | 2024 plate blanks, T4 | 920 | Water | 0.25 | 50 | 0.094 | 15 | 12 | 14 | 4 | 48 | 7.9444 | 7.0556 | OK | 1200 |
| TA | Tube, wall to 0.75 mm (25 min soak) | 880 | PAG | 0.0276 | 25 | 0.0236 | 7 | 8 | 3 | 3 | 24 | 6.6111 | 0.3889 | OK | 480 |
| TB | Tube, butted, thin center (30 min soak) | 880 | PAG | 0.0413 | 30 | 0.0295 | 7 | 8 | 3 | 3 | 24 | 6.6111 | 0.3889 | OK | 480 |
| TC | Tube, wall 0.90 mm and up | 880 | PAG | 0.0472 | 30 | 0.0354 | 10 | 8 | 10 | 6 | 48 | 7.9444 | 2.0556 | OK | 960 |
| RA | 6061 frames, all models that meet the delay | 985 | PAG | 0.0787 | 35 | 0.0394 | 10 | one tier | n/a | 1 | 36 | 7.2778 | 2.7222 | OK | 34 |
| RB | 6061 frames, wall under 0.032 in (Harrier SL) | 985 | PAG | 0.0472 | 35 | 0.0276 | 7 | one tier | n/a | 1 | 36 | 7.2778 | -0.2778 | NO, late | 34 |
| Units: pounds for FA, FB, FC and PL; pieces for tubes and frames. Travel is hearth plane to liquid plus load height, at 18 in/s. FA and FC may share a solution load. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Load size for each model in the Baumgart range (units per load, with the same delay limits) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Group |   | DB-4872 | DB-4896 | DB-6096 | DB-60120 |   |   |   |   |   |   |   |   |   |   |
| FA | 7075 forgings to 0.500 in, T6 | 360 | 640 | 1200 | 1200 |   |   |   |   |   |   |   |   |   |   |
| FB | 7075 forgings over 0.500 in (cranks), T6 | 360 | 640 | 1200 | 1200 |   |   |   |   |   |   |   |   |   |   |
| FC | 7075 forgings, T73 | 360 | 640 | 1200 | 1200 |   |   |   |   |   |   |   |   |   |   |
| PL | 2024 plate blanks, T4 | 360 | 640 | 1200 | 1200 |   |   |   |   |   |   |   |   |   |   |
| TA | Tube, wall to 0.75 mm (25 min soak) | 288 | 384 | 384 | 480 |   |   |   |   |   |   |   |   |   |   |
| TB | Tube, butted, thin center (30 min soak) | 288 | 384 | 384 | 480 |   |   |   |   |   |   |   |   |   |   |
| TC | Tube, wall 0.90 mm and up | 384 | 768 | 896 | 960 |   |   |   |   |   |   |   |   |   |   |
| RA | 6061 frames, all models that meet the delay | 20 | 27 | 27 | 34 |   |   |   |   |   |   |   |   |   |   |
| RB | 6061 frames, wall under 0.032 in (Harrier SL) | 20 | 27 | 27 | 34 |   |   |   |   |   |   |   |   |   |   |
| Annual furnace units by forecast profile |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Profile |   | FA | FB | FC | PL | TA | TB | TC | RA | RB |   |   |   |   |   |
| Climbing |   | 243685 | 0 | 0 | 20752.9 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |
| Bike parts |   | 55786.9 | 94207.2 | 0 | 8937.24 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |
| Rigging |   | 0 | 0 | 55651.2 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |
| Tube |   | 0 | 0 | 0 | 0 | 103020 | 21420 | 87210 | 0 | 0 |   |   |   |   |   |
| Frames |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 11566.8 | 1173 |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Furnace**

| Furnace hours by month |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Loads are weekly averages over the month. Fractions are real: a part load rolls into the next week, except 2024, which needs its own load every week. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Share of annual quantity by month, % | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Total |
| Climbing | 8.4 | 9.8 | 12.3 | 10.6 | 9.6 | 7.4 | 5.1 | 7.6 | 7.5 | 7.7 | 7.6 | 6.4 | 100 |
| Bike parts | 10.8 | 11.2 | 12.1 | 9.1 | 7.4 | 6.2 | 4.4 | 7 | 7.4 | 8.6 | 8.6 | 7.2 | 100 |
| Rigging | 8.1 | 8 | 9 | 8.2 | 8.8 | 8.5 | 6 | 9.5 | 8.6 | 9.3 | 8.7 | 7.3 | 100 |
| Tube | 7.9 | 10.4 | 12.6 | 12.2 | 10.5 | 8.1 | 4.9 | 7.3 | 6.7 | 6.9 | 6.9 | 5.6 | 100 |
| Frames | 11.2 | 11.9 | 12.4 | 9.8 | 7.2 | 5.5 | 3.7 | 6.6 | 7.3 | 8.4 | 8.9 | 7.1 | 100 |
| Production days | 21 | 21 | 23 | 20 | 22 | 20 | 15 | 23 | 20 | 22 | 20 | 14 | 241 |
| Furnace units per week | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Peak |
| FA  7075 forgings to 0.500 in, T6 | 6308.22 | 7173.64 | 7983.37 | 7726.81 | 6255 | 5372.87 | 4960.85 | 4875.03 | 5601.15 | 5354.87 | 5829.44 | 7004.47 | 7983.37 |
| FB  7075 forgings over 0.500 in (cranks), T6 | 2422.47 | 2512.19 | 2478.06 | 2143.21 | 1584.39 | 1460.21 | 1381.71 | 1433.59 | 1742.83 | 1841.32 | 2025.45 | 2422.47 | 2512.19 |
| FC  7075 forgings, T73 | 1073.27 | 1060.02 | 1088.83 | 1140.85 | 1113.02 | 1182.59 | 1113.02 | 1149.32 | 1196.5 | 1176.26 | 1210.41 | 1450.91 | 1450.91 |
| PL  2024 plate blanks, T4 | 644.873 | 722.561 | 790.003 | 753.275 | 603.099 | 522.456 | 483.879 | 478.876 | 554.456 | 537.859 | 586.456 | 704.167 | 790.003 |
| TA  Tube, wall to 0.75 mm (25 min soak) | 1937.76 | 2550.97 | 2821.85 | 3142.11 | 2458.43 | 2086.16 | 1682.66 | 1634.88 | 1725.59 | 1615.54 | 1777.1 | 2060.4 | 3142.11 |
| TB  Tube, butted, thin center (30 min soak) | 402.9 | 530.4 | 586.722 | 653.31 | 511.159 | 433.755 | 349.86 | 339.926 | 358.785 | 335.904 | 369.495 | 428.4 | 653.31 |
| TC  Tube, wall 0.90 mm and up | 1640.38 | 2159.49 | 2388.8 | 2659.91 | 2081.15 | 1766 | 1424.43 | 1383.98 | 1460.77 | 1367.61 | 1504.37 | 1744.2 | 2659.91 |
| RA  6061 frames, all models that meet the delay | 308.448 | 327.726 | 311.801 | 283.387 | 189.275 | 159.043 | 142.657 | 165.958 | 211.094 | 220.821 | 257.361 | 293.301 | 327.726 |
| RB  6061 frames, wall under 0.032 in (Harrier SL) | 31.28 | 33.235 | 31.62 | 28.7385 | 19.1945 | 16.1288 | 14.467 | 16.83 | 21.4073 | 22.3936 | 26.0993 | 29.7439 | 33.235 |
| Loads per week in the design furnace | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Peak |
| FA  7075 forgings to 0.500 in, T6 | 5.2569 | 5.978 | 6.6528 | 6.439 | 5.2125 | 4.4774 | 4.134 | 4.0625 | 4.6676 | 4.4624 | 4.8579 | 5.8371 | 6.6528 |
| FB  7075 forgings over 0.500 in (cranks), T6 | 2.0187 | 2.0935 | 2.065 | 1.786 | 1.3203 | 1.2168 | 1.1514 | 1.1947 | 1.4524 | 1.5344 | 1.6879 | 2.0187 | 2.0935 |
| FC  7075 forgings, T73 | 0.8944 | 0.8834 | 0.9074 | 0.9507 | 0.9275 | 0.9855 | 0.9275 | 0.9578 | 0.9971 | 0.9802 | 1.0087 | 1.2091 | 1.2091 |
| PL  2024 plate blanks, T4 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| TA  Tube, wall to 0.75 mm (25 min soak) | 4.037 | 5.3145 | 5.8789 | 6.5461 | 5.1217 | 4.3462 | 3.5055 | 3.406 | 3.595 | 3.3657 | 3.7023 | 4.2925 | 6.5461 |
| TB  Tube, butted, thin center (30 min soak) | 0.8394 | 1.105 | 1.2223 | 1.3611 | 1.0649 | 0.9037 | 0.7289 | 0.7082 | 0.7475 | 0.6998 | 0.7698 | 0.8925 | 1.3611 |
| TC  Tube, wall 0.90 mm and up | 1.7087 | 2.2495 | 2.4883 | 2.7707 | 2.1679 | 1.8396 | 1.4838 | 1.4417 | 1.5216 | 1.4246 | 1.5671 | 1.8169 | 2.7707 |
| RA  6061 frames, all models that meet the delay | 9.072 | 9.639 | 9.1706 | 8.3349 | 5.5669 | 4.6777 | 4.1958 | 4.8811 | 6.2086 | 6.4947 | 7.5694 | 8.6265 | 9.639 |
| RB  6061 frames, wall under 0.032 in (Harrier SL) | 0.92 | 0.9775 | 0.93 | 0.8452 | 0.5645 | 0.4744 | 0.4255 | 0.495 | 0.6296 | 0.6586 | 0.7676 | 0.8748 | 0.9775 |
| Furnace hours per week | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Peak |
| Loads that meet MPS-214 (all but group RB) | 50.5893 | 56.927 | 59.4976 | 58.514 | 45.637 | 40.076 | 35.8697 | 36.6949 | 41.8566 | 41.3637 | 45.5534 | 53.0532 | 59.4976 |
| Setpoint changes | 7.0833 | 7.0833 | 7.0833 | 7.0833 | 7.0833 | 7.0833 | 7.0833 | 7.0833 | 7.0833 | 7.0833 | 7.0833 | 7.0833 | 7.0833 |
| Hours needed, volume we can run as designed | 57.6727 | 64.0103 | 66.5809 | 65.5973 | 52.7203 | 47.1594 | 42.9531 | 43.7782 | 48.9399 | 48.4471 | 52.6367 | 60.1365 | 66.5809 |
| Share of planned hours | 0.8481 | 0.9413 | 0.9791 | 0.9647 | 0.7753 | 0.6935 | 0.6317 | 0.6438 | 0.7197 | 0.7125 | 0.7741 | 0.8844 | 0.9791 |
| Extra hours if the Harrier SL is added | 1.4101 | 1.4983 | 1.4254 | 1.2955 | 0.8653 | 0.7271 | 0.6522 | 0.7587 | 0.965 | 1.0095 | 1.1766 | 1.3409 | 1.4983 |
| Hours needed with the SL | 59.0828 | 65.5086 | 68.0064 | 66.8929 | 53.5856 | 47.8865 | 43.6053 | 44.5369 | 49.9049 | 49.4566 | 53.8133 | 61.4774 | 68.0064 |
| Share of planned hours with the SL | 0.8689 | 0.9634 | 1.0001 | 0.9837 | 0.788 | 0.7042 | 0.6413 | 0.655 | 0.7339 | 0.7273 | 0.7914 | 0.9041 | 1.0001 |
| Planned hours | 68 | 68 | 68 | 68 | 68 | 68 | 68 | 68 | 68 | 68 | 68 | 68 | 68 |
| Busiest month for the furnace | Mar |   |   |   |   |   |   |   |   |   |   |   |   |
| Column of that month | 3 |   |   |   |   |   |   |   |   |   |   |   |   |
| Growth on every SKU that still fits, without the SL | 0.0239 |   |   |   |   |   |   |   |   |   |   |   |   |
| Forgings plus plate per week in that month, lb | 12340.3 |   |   |   |   |   |   |   |   |   |   |   |   |
| Frames per week, highest month | 360.961 |   |   |   |   |   |   |   |   |   |   |   |   |
| Hours per week by furnace model, whole forecast incl. SL | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Peak |
| DB-4872 | 136.576 | 152.323 | 160.367 | 156.25 | 123.642 | 109.347 | 99.2007 | 100.744 | 114.837 | 113.272 | 123.953 | 145.284 | 160.367 |
| DB-4896 | 86.4766 | 96.2296 | 100.782 | 98.3549 | 78.0738 | 69.5413 | 63.3473 | 64.5395 | 72.9252 | 72.1505 | 78.6687 | 91.2679 | 100.782 |
| DB-6096 | 65.1227 | 72.4515 | 75.0336 | 73.8963 | 58.6475 | 52.1616 | 47.2386 | 48.4191 | 54.4651 | 54.0244 | 59.024 | 67.4533 | 75.0336 |
| DB-60120 | 59.0828 | 65.5086 | 68.0064 | 66.8929 | 53.5856 | 47.8865 | 43.6053 | 44.5369 | 49.9049 | 49.4566 | 53.8133 | 61.4774 | 68.0064 |

**Sheet: Age ovens**

| Age ovens: charges needed against charges available |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| An oven may hold unattended and stay shut until the next staffed shift. It cannot be opened or restarted overnight or on a weekend (MPS-214 5.1). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cycle | Heat-up, h | Hold, h | Turn, h | Total, h | Starts per oven per week, 100% | Starts per oven per week, planned |   |   |   |   |   |   |   |
| 7075-T6, 250 °F | 2.4231 | 24 | 0.5 | 26.9231 | 5 | 4.25 |   |   |   |   |   |   |   |
| 7075-T73, 225 then 350 °F | 2.4231 | 18 | 0.5 | 20.9231 | 5 | 4.25 |   |   |   |   |   |   |   |
| 6061-T6, 350 °F | 2.4231 | 8 | 0.5 | 10.9231 | 10 | 8.5 |   |   |   |   |   |   |   |
| A 250 °F cycle runs past 24 h, so each restart slips later in the day; five starts still fall inside staffed hours. The 350 °F cycle fits twice a day. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Racks and charges per week | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Peak |
| 7075-T6 racks (FA, FB, TA, TB, TC) | 13.8607 | 16.7405 | 18.3074 | 18.9029 | 14.8873 | 12.7836 | 11.0037 | 10.813 | 11.9841 | 11.4869 | 12.5849 | 14.8577 | 18.9029 |
| 7075-T6 charges | 6.9303 | 8.3703 | 9.1537 | 9.4514 | 7.4437 | 6.3918 | 5.5018 | 5.4065 | 5.992 | 5.7435 | 6.2924 | 7.4288 | 9.4514 |
| 7075-T73 charges, at least one a week | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Ovens needed on 7075 | 1.866 | 2.2048 | 2.3891 | 2.4592 | 1.9867 | 1.7393 | 1.5298 | 1.5074 | 1.6452 | 1.5867 | 1.7159 | 1.9833 | 2.4592 |
| 6061 racks, with the SL | 9.992 | 10.6165 | 10.1006 | 9.1801 | 6.1315 | 5.1521 | 4.6213 | 5.3761 | 6.8383 | 7.1534 | 8.3371 | 9.5013 | 10.6165 |
| 6061 charges, at least one a day | 5 | 5.3083 | 5.0503 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5.3083 |
| Ovens needed on 6061 | 0.5882 | 0.6245 | 0.5942 | 0.5882 | 0.5882 | 0.5882 | 0.5882 | 0.5882 | 0.5882 | 0.5882 | 0.5882 | 0.5882 | 0.6245 |
| Ovens needed, whole number, 7075 | 3 | OK |   |   |   |   |   |   |   |   |   |   |   |
| Ovens needed, whole number, 6061 | 1 | OK |   |   |   |   |   |   |   |   |   |   |   |
| Ovens installed | 4 |   |   |   |   |   |   |   |   |   |   |   |   |
| All cycles pooled, ovens needed | 3.0474 |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Alignment**

| Frame alignment: last frame done within two hours of quench |   |   |   |
|---|---|---|---|
| MPS-214 4.1. No freezer is used. |   |   |   |
| Benches | 2 | 3 | 4 |
| Frames in the load | 34 | 34 | 34 |
| Rounds, frames divided by benches, rounded up | 17 | 12 | 9 |
| Minutes from quench to last frame aligned | 139 | 104 | 83 |
| Limit, min | 120 | 120 | 120 |
| Check | NO, late | OK | OK |
| Largest load that makes the limit, frames | 28 | 42 | 56 |
| Longest time per frame that still makes it, min | 5.8824 | 8.3333 | 11.1111 |
| Benches busy per load, min | 119 | 84 | 63 |
| Frame loads come out every, min | 91.9642 | 91.9642 | 91.9642 |
| Benches in the design | 4 |   |   |
| Minutes from quench to last frame aligned | 83 |   |   |
| Check | OK |   |   |
| Latest frame quench in a day, h (24 h clock) | 20.6167 |   |   |

**Sheet: Pit and height**

| Pit depth and height under the sprinklers |   |   |   |   |   |
|---|---|---|---|---|---|
| All levels in inches from the top of the Bay C slab. Plus is up. |   |   |   |   |   |
| Site limits | Value |   |   |   | Source |
| Shallowest groundwater reading, ft below slab | 6.8 |   |   |   | PZ-3, 9 July 2025, Pierce letter. Boring read 9.6 ft in February |
| Clearance, bottom of excavation to high groundwater, in | 12 |   |   |   | Pierce recommendation 1 |
| Pit floor concrete, in | 12 |   |   |   | Pierce recommendation 2 |
| Crushed rock, in | 6 |   |   |   | Pierce recommendation 2 |
| Highest anything may stand in Bay C, in | 240 |   |   |   | G. Turner: 20 ft 0 in |
| Grillage under tank, in | 4 |   |   |   | Baumgart B26-0447 |
| Liquid under load, in | 18 |   |   |   | Baumgart B26-0447 |
| Liquid over load, in | 12 |   |   |   | Baumgart B26-0447 |
| Pit depth in the design, slab to pit floor, in | 42 |   |   |   | Design. Shallower than the limit on purpose, see below |
| Deepest pit floor allowed, in | 51.6 |   |   |   |   |
| Can each model stand in Bay C? (pit at the deepest allowed) | DB-4872 | DB-4896 | DB-6096 | DB-60120 |   |
| Work zone H | 36 | 48 | 60 | 48 |   |
| Tank depth, inside | 78 | 90 | 102 | 90 |   |
| Tank rim above slab | 30.4 | 42.4 | 54.4 | 42.4 |   |
| Top of furnace, electric or direct-fired | 192.4 | 218.4 | 246.4 | 220.4 |   |
| Check, electric or direct-fired | OK | OK | NO, too tall | OK |   |
| Top of furnace, indirect gas (T + 24) | 216.4 | 242.4 | 270.4 | 244.4 |   |
| Check, indirect gas | OK | NO, too tall | NO, too tall | NO, too tall |   |
| Pit depth needed to stand under the limit, electric | 4 | 30 | 58 | 32 |   |
| Design levels | in | ft |   |   | Note |
| High groundwater | -81.6 | -6.8 |   |   |   |
| Bottom of excavation | -60 | -5 |   |   |   |
| Pit floor, top of concrete | -42 | -3.5 |   |   |   |
| Tank bottom, inside | -38 | -3.1667 |   |   | Plate thickness comes out of the grillage |
| Bottom of load, immersed | -20 | -1.6667 |   |   |   |
| Tank rim | 52 | 4.3333 |   |   | Above 42 in, so the tank wall is its own guard |
| Quenchant level | 40 | 3.3333 |   |   |   |
| Hearth plane, furnace at quench position | 72 | 6 |   |   |   |
| Top of work zone | 120 | 10 |   |   |   |
| Top of furnace | 230 | 19.1667 |   |   |   |
| Height limit | 240 | 20 |   |   |   |
| Clearance, excavation above high groundwater, in | 21.6 | OK |   |   |   |
| Clearance, furnace below the 20 ft limit, in | 10 | OK |   |   |   |
| Tank and pit plan | Travel direction | Across travel |   |   | Note |
| Tank inside, in | 96 | 156 |   |   | Work zone plus 18 in each side |
| Tank plate, each wall, in | 0.375 | 0.375 |   |   | Assumed 3/8 in |
| Tank outside, in | 96.75 | 156.75 |   |   |   |
| Least pit inside, in: 30 in round, 36 in between | 289.5 | 216.75 |   |   |   |
| Pit inside in the design, in | 290 | 218 |   |   | 24 ft 2 in x 18 ft 2 in |
| Pit outside, 12 in walls, in | 314 | 242 |   |   | 26 ft 2 in x 20 ft 2 in |
| Check | OK | OK |   |   |   |
| Quenchant per tank, US gal | 5056.83 |   |   |   |   |
| Free volume of the pit to floor level, US gal | 6505.01 | OK |   |   | Holds one full tank if it leaks |

**Sheet: Power and gas**

| Transformer A and the gas header |   |   |   |   |   |
|---|---|---|---|---|---|
| Rule (G. Turner): highest kVA in twelve months x 1.25, plus new equipment at nameplate, at or under 1,500 kVA. |   |   |   |   |   |
| Month | kWh | Peak kW | Power factor | kVA |   |
| 2025-06 | 291400 | 702 | 0.91 | 771.429 |   |
| 2025-07 | 302800 | 731 | 0.91 | 803.297 |   |
| 2025-08 | 309650 | 738 | 0.91 | 810.989 |   |
| 2025-09 | 296100 | 724 | 0.91 | 795.604 |   |
| 2025-10 | 287300 | 689 | 0.9 | 765.556 |   |
| 2025-11 | 262900 | 651 | 0.9 | 723.333 |   |
| 2025-12 | 251200 | 644 | 0.9 | 715.556 |   |
| 2026-01 | 268700 | 658 | 0.9 | 731.111 |   |
| 2026-02 | 259900 | 661 | 0.91 | 726.374 |   |
| 2026-03 | 281500 | 679 | 0.91 | 746.154 |   |
| 2026-04 | 288800 | 704 | 0.91 | 773.626 |   |
| 2026-05 | 307300 | 742 | 0.91 | 815.385 |   |
| Age ovens fired by gas? (1 = gas, 0 = electric) | 1 |   |   |   |   |
| New equipment | Number | Heat, kW each | Motors, hp each | Total, kW | Note |
| Solution furnace, electric | 1 | 264 | 40 | 293.84 | Heaters and recirculation fans |
| Quench tanks, agitators and pump | 2 | 0 | 15 | 22.38 | 2 x 5 hp agitators and a 5 hp pump each |
| Evaporative cooler, outdoors | 1 | 0 | 5 | 3.73 | One unit serves both tanks |
| Age ovens | 4 | 0 | 15 | 44.76 | Gas-fired: only the fan is electric |
| Control house | 1 | 5 | 0 | 5 |   |
| Allowance: hoists, gantry drive, burner blowers, rinse pump | 1 | 0 | 20 | 14.92 | Not stated by Baumgart. Assumed; replace with nameplates from the quotation |
| New equipment, kW | 384.63 |   |   |   |   |
| New equipment at 0.95 power factor, kVA | 404.874 |   |   |   |   |
| Highest demand in twelve months, kVA | 815.385 |   |   |   |   |
| That demand x 1.25, kVA | 1019.23 |   |   |   |   |
| Total, kVA | 1424.1 |   |   |   |   |
| Transformer A, kVA | 1500 |   |   |   |   |
| Spare, kVA | 75.8955 |   |   |   |   |
| Check | OK |   |   |   |   |
| Total if the age ovens were electric, kVA | 1777.79 | NO, over |   |   |   |
| Gas | Value | Unit |   |   | Note |
| Heat needed per oven at Bay C | 400 | MBH |   |   | Baumgart B26-0447 |
| Burner to order, standard-air rating | 484.629 | MBH |   |   | A standard-air burner and blower make about 17% less here |
| Ovens on gas | 4 |   |   |   |   |
| Demand at required heat | 1600 | MBH |   |   |   |
| Demand if every burner is opened to its standard-air rating | 1938.52 | MBH |   |   | Worst case on the header |
| Spare in the header | 2500 | MBH |   |   | G. Turner, 2 psi, northwest corner |
| Check | OK |   |   |   |   |

**Sheet: Quench heat**

| Quenchant temperature rise and cooler duty |   |   |   |   |
|---|---|---|---|---|
| MPS-214 3.2: at or below 90 °F going in, never above 110 °F. |   |   |   |   |
| Heat into the tank | Forgings (water) | Worst case, gross limit (water) | Frames (PAG) | Note |
| Aluminum, lb | 1200 | 1200 | 161.5 | Heaviest frame used for every frame |
| Stainless rack and baskets, lb | 960 | 1800 | 380 | Worst case fills the gross limit with steel, to cover the hearth grid |
| Gross load, lb | 2160 | 3000 | 541.5 |   |
| From, °F | 880 | 920 | 985 |   |
| To, °F | 100 | 100 | 100 |   |
| Mean specific heat, aluminum, BTU/lb °F | 0.235 | 0.235 | 0.235 | Handbook value |
| Mean specific heat, stainless, BTU/lb °F | 0.125 | 0.125 | 0.125 | Handbook value |
| Heat, BTU | 313560 | 415740 | 75625.5 |   |
| Quenchant, lb | 41971.7 | 41971.7 | 42983.1 | About 5,000 gal a tank |
| Specific heat of quenchant | 1 | 1 | 0.94 | Handbook value, 18% PAG |
| Rise per load, °F | 7.4707 | 9.9052 | 1.8717 |   |
| Highest bulk temperature from 90 °F | 97.4707 | 99.9052 | 91.8717 |   |
| Check against 110 °F | OK | OK | OK |   |
| Cycle, min | 167.533 | 157.533 | 91.9642 | Shortest load of each kind |
| Mean heat load, MBH | 112.298 | 158.344 | 49.3402 |   |
| Pumps and agitators, both tanks, MBH | 76.35 |   |   |   |
| Cooler duty if both tanks worked at once, MBH | 284.034 |   |   |   |
| Cooler duty to specify, MBH | 350 | OK |   | At 85 °F quenchant return, 65 °F wet bulb, 5,215 ft |

**Sheet: March week**

| One March week, load by load |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A check that whole loads fit the shifts, benches and ovens. The order of loads is typed in blue; all times are formulas. UP and DN are setpoint changes. Part loads are rounded up to whole ones, so this week is heavier than the March average. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Load | Day | Group | Start | Load under | Finish | Frames aligned by | Check | Oven | Cycle | Load no. | Load no. | Ready | Start | Cycle done | Door opens |
| 1 | Mon | TA | 05:30 | 06:53 | 07:01 |   | OK | 1 | T6 | 1 | 2 | 1900-01-02 10:18 | 1900-01-02 10:18 | 1900-01-03 13:14 | 1900-01-03 13:14 |
| 2 | Mon | FA | 07:01 | 09:40 | 09:48 |   | OK | 1 | T73 | 12 |   | 1900-01-03 20:52 | 1900-01-03 20:52 | 1900-01-04 17:48 | 1900-01-04 17:48 |
|   | Mon | UP | 09:48 |   | 10:13 |   | OK | 1 | T6 | 14 | 18 | 1900-01-04 19:01 | 1900-01-04 19:01 | 1900-01-05 21:57 | 1900-01-06 05:30 |
| 3 | Mon | RA | 10:13 | 11:37 | 11:45 | 13:00 | OK | 1 | T6 | 25 | 26 | 1900-01-05 21:13 | 1900-01-06 05:30 | 1900-01-07 08:25 | 1900-01-09 05:30 |
| 4 | Mon | RA | 11:45 | 13:09 | 13:17 | 14:32 | OK | 2 | T6 | 5 | 6 | 1900-01-02 19:11 | 1900-01-02 19:11 | 1900-01-03 22:07 | 1900-01-04 05:30 |
|   | Mon | DN | 13:17 |   | 14:17 |   | OK | 2 | T6 | 11 | 13 | 1900-01-04 07:31 | 1900-01-04 07:31 | 1900-01-05 10:26 | 1900-01-05 10:26 |
| 5 | Mon | FA | 14:17 | 16:57 | 17:05 |   | OK | 2 | T6 | 21 | 24 | 1900-01-05 18:10 | 1900-01-05 18:10 | 1900-01-06 21:05 | 1900-01-06 21:05 |
| 6 | Mon | TC | 17:05 | 18:33 | 18:41 |   | OK | 2 | T6 | 31 | 32 | 1900-01-06 19:11 | 1900-01-06 21:05 | 1900-01-08 00:01 | 1900-01-09 05:30 |
| 7 | Tue | FB | 05:30 | 08:39 | 08:47 |   | OK | 3 | T6 | 7 | 8 | 1900-01-03 10:48 | 1900-01-03 10:48 | 1900-01-04 13:44 | 1900-01-04 13:44 |
| 8 | Tue | TA | 08:47 | 10:10 | 10:18 |   | OK | 3 | T6 | 19 | 20 | 1900-01-05 09:17 | 1900-01-05 09:17 | 1900-01-06 12:12 | 1900-01-06 12:12 |
|   | Tue | UP | 10:18 |   | 10:43 |   | OK | 3 | T6 | 27 | 28 | 1900-01-06 10:18 | 1900-01-06 12:12 | 1900-01-07 15:08 | 1900-01-09 05:30 |
| 9 | Tue | RA | 10:43 | 12:07 | 12:15 | 13:30 | OK | 4 | 6061 | 3 | 4 | 1900-01-02 14:47 | 1900-01-02 14:47 | 1900-01-03 01:43 | 1900-01-03 05:30 |
| 10 | Tue | RA | 12:15 | 13:39 | 13:47 | 15:02 | OK | 4 | 6061 | 9 | 10 | 1900-01-03 15:17 | 1900-01-03 15:17 | 1900-01-04 02:13 | 1900-01-04 05:30 |
|   | Tue | DN | 13:47 |   | 14:47 |   | OK | 4 | 6061 | 16 | 17 | 1900-01-04 17:25 | 1900-01-04 17:25 | 1900-01-05 04:20 | 1900-01-05 05:30 |
| 11 | Tue | FA | 14:47 | 17:27 | 17:35 |   | OK | 4 | 6061 | 22 | 23 | 1900-01-05 15:22 | 1900-01-05 15:22 | 1900-01-06 02:18 | 1900-01-06 05:30 |
| 12 | Tue | FC | 17:35 | 20:14 | 20:22 |   | OK | 4 | 6061 | 29 | 30 | 1900-01-06 14:47 | 1900-01-06 14:47 | 1900-01-07 01:43 | 1900-01-09 05:30 |
| 13 | Wed | TA | 05:30 | 06:53 | 07:01 |   | OK | Ready = out of the tank plus 30 min to drain and move; frames, after alignment plus 15 min to re-rack. An oven that finishes when nobody is in stays shut until 05:30. |   |   |   |   |   |   |   |
| 14 | Wed | FA | 07:01 | 09:40 | 09:48 |   | OK | Longest wait for an oven, h |   |   |   |   |   |   |   |
|   | Wed | UP | 09:48 |   | 10:13 |   | OK |   |   |   |   |   |   |   |   |
| 15 | Wed | PL | 10:13 | 12:43 | 12:51 |   | OK |   |   |   |   |   |   |   |   |
| 16 | Wed | RA | 12:51 | 14:15 | 14:23 | 15:38 | OK |   |   |   |   |   |   |   |   |
| 17 | Wed | RA | 14:23 | 15:47 | 15:55 | 17:10 | OK |   |   |   |   |   |   |   |   |
|   | Wed | DN | 15:55 |   | 16:55 |   | OK |   |   |   |   |   |   |   |   |
| 18 | Wed | TB | 16:55 | 18:23 | 18:31 |   | OK |   |   |   |   |   |   |   |   |
| 19 | Wed | FA | 18:31 | 21:11 | 21:19 |   | OK |   |   |   |   |   |   |   |   |
| 20 | Thu | FB | 05:30 | 08:39 | 08:47 |   | OK |   |   |   |   |   |   |   |   |
| 21 | Thu | TC | 08:47 | 10:15 | 10:23 |   | OK |   |   |   |   |   |   |   |   |
|   | Thu | UP | 10:23 |   | 10:48 |   | OK |   |   |   |   |   |   |   |   |
| 22 | Thu | RA | 10:48 | 12:12 | 12:20 | 13:35 | OK |   |   |   |   |   |   |   |   |
| 23 | Thu | RA | 12:20 | 13:44 | 13:52 | 15:07 | OK |   |   |   |   |   |   |   |   |
|   | Thu | DN | 13:52 |   | 14:52 |   | OK |   |   |   |   |   |   |   |   |
| 24 | Thu | FA | 14:52 | 17:32 | 17:40 |   | OK |   |   |   |   |   |   |   |   |
| 25 | Thu | TA | 17:40 | 19:03 | 19:11 |   | OK |   |   |   |   |   |   |   |   |
| 26 | Thu | TA | 19:11 | 20:35 | 20:43 |   | OK |   |   |   |   |   |   |   |   |
| 27 | Fri | FA | 05:30 | 08:09 | 08:17 |   | OK |   |   |   |   |   |   |   |   |
| 28 | Fri | TA | 08:17 | 09:40 | 09:48 |   | OK |   |   |   |   |   |   |   |   |
|   | Fri | UP | 09:48 |   | 10:13 |   | OK |   |   |   |   |   |   |   |   |
| 29 | Fri | RA | 10:13 | 11:37 | 11:45 | 13:00 | OK |   |   |   |   |   |   |   |   |
| 30 | Fri | RA | 11:45 | 13:09 | 13:17 | 14:32 | OK |   |   |   |   |   |   |   |   |
|   | Fri | DN | 13:17 |   | 14:17 |   | OK |   |   |   |   |   |   |   |   |
| 31 | Fri | FA | 14:17 | 16:57 | 17:05 |   | OK |   |   |   |   |   |   |   |   |
| 32 | Fri | TC | 17:05 | 18:33 | 18:41 |   | OK |   |   |   |   |   |   |   |   |
| Furnace hours used in the week |   |   |   |   | 72.3074 | 0.9038 | of 80 h |   |   |   |   |   |   |   |   |

… (more columns in the original file)
