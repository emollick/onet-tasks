# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BW1-P1\_revC\_flow\_diagram.pdf

[Open the file](output/BW1-P1_revC_flow_diagram.pdf) · PDF, 29 KB

```
COLD SUPPLY 3/4 in
V-1
T2
HOT SUPPLY 3/4 in
V-2
TMV
1.0 to 6.0 gpm
V-3
V-4
FI-2
1.5 gpm
WASH FEED
WATER JACKET TROUGH, 304 SS, 42 gal WITH TANKS IN PLACE
SPARGER 3/4 NPT
T-1
DEVELOPER
18 gal
T-2
STOP
9 gal
T-3
FIX A
9 gal
T-4
FIX B
9 gal
T-5
HYPO CLR
9 gal
T4
T3
T-6
WASH 1
9 gal
T-7
WASH 2
9 gal
T-8
FINAL RINSE
9 gal
CASCADE
FILM PATH
STANDPIPE 1-1/2 in
WASH OVERFLOW
FD-1
V-5
P-1
F-1
LEGEND
Cold supply
Hot supply
Tempered water
Overflow and drain
Developer recirculation
MESQUITE STREET FILM LAB
LAS CRUCES, NM
BW-1 (DD-6) PLUMBING FLOW DIAGRAM
AFTER CHANGE ECR-26-04
DWG NO.
BW1-P1
REV
C
SCALE
NONE
DRAWN
E. DUBOIS
DATE
2026-08-20
SHEET
1 OF 1
REV
DESCRIPTION
DATE
A
FIRST ISSUE
2021-03-09
B
TRACED AND CORRECTED, FI-2 ADDED
2024-05-21
N.C.
OUTLET CAPPED
FEED PIPE + FI-1
REMOVED, STORED
C
SHUT WHILE T2 IS OVER 75 °F
H-1
T5
LSL-1
SHUT NIGHTLY
DRAIN PORT 3/4 NPT
V-6
SHUT NIGHTLY
JACKET RETURN
6.2 TO 7.5 gpm
C
SLEEVE 3 in
UTILITY ALCOVE (BEHIND LINE) 38 x 30 x 60 in. LOUVERED DOORS OPEN WHILE CH-1 IS ON
R-14
120 V 20 A GFCI, BKR #14
TIC-1
HEAT / COOL
CH-1
CHILLER
1/2 hp
V-7
THROTTLE
P-2
YS-1
FI-3
6.2 TO 7.5 gpm
FD-2
V-8 N.C.
DRAIN-DOWN
C
DEV RECIRC
Treated jacket loop, closed
Power and control leads
NOTES
1. Diagrammatic. Not to scale.
2. Trough is open to atmosphere.
3. Jacket is a closed loop: V-5, YS-1, P-2, V-7, CH-1,
    FI-3, V-6. No city water enters it. Standpipe to FD-1
    is overflow only.
4. T2, T3, T4: logger probes on cold riser, jacket,
    developer. T1 is room air. T5 is the TIC-1 probe.
5. Line supply: breaker #11, 120 V 20 A.
    Loop supply: R-14, breaker #14, nothing on #11.
6. V-1, V-2 have integral checks.
7. Jacket fill: RO water with CI-1 treatment. No glycol.
8. LSL-1 low level: P-2, H-1 and CH-1 all stop.
9. TIC-1 run setting 74.6 °F at T5 holds T-1 at 75.0 °F.
10. P-2 stands below the drain port: flooded suction.
11. 17:45 every process day: TIC-1 unplugged at R-14,
    V-5 and V-6 shut. Loop stays off 18:00 to 06:00
    and on days closed.
ADDED BY ECR-26-04. PARTS PER CHAMIZAL Q-26-1183
TAG
ITEM
PART
TAG
ITEM
PART
P-2
Circulation pump, mag drive
MP-40
YS-1
Y-strainer, 3/4 in, 40 mesh
YS-75
CH-1
Chiller, 1/2 hp, 115 V
CW-50
FI-3
Flow meter, 2 to 10 gpm
FM-10
TIC-1
Controller, two stage, with T5
TC-2P
V-6, 7, 8
Ball valve, 3/4 in, union
BV-75
H-1
Immersion heater, 1.5 kW, 120 V
IH-15
HOSE
3/4 in EPDM, all loop runs
HK-75
LSL-1
Float switch, low level
FS-1
FILL
Inhibitor and biocide, 1 qt
CI-1
C
JACKET LOOP CLOSED, CHILLED, HEATED. ECR-26-04
2026-08-20
```

## ECR-26-04\_BW-1\_jacket\_loop.docx

[Open the file](output/ECR-26-04_BW-1_jacket_loop.docx) · Word document, 49 KB

**Equipment Change Recommendation**

| **ECR no.**     | ECR-26-04                                             | **Ticket**           | EQ-0417                |
|-----------------|-------------------------------------------------------|----------------------|------------------------|
| **Machine**     | BW-1, Calder-Voss DD-6 black-and-white film processor | **Serial**           | 6-0293                 |
| **Prepared by** | E. Dubois, Equipment Technician                       | **Date**             | August 20, 2026        |
| **Title**       | Closed, chilled and heated jacket loop for BW-1       | **Drawing affected** | BW1-P1, rev B to rev C |

#### 1. Recommendation

*What to change, what it costs in total, what it fixes. Five lines at most.*

Close the water jacket into a loop: pump the trough water through a 1/2 hp chiller (CW-50) in the utility alcove, with a 1.5 kW heater in the trough and one two-stage controller. **Total \$4,707.35**, under the \$5,000.00 limit. It ends the ice and holds developer at 75.0 ± 0.5 °F from 08:30 to 17:30, summer and winter, with nothing running from 18:00 to 06:00. Net saving **\$4,137.60 a year**, payback **13.7 months**. Fitted over Labor Day weekend, no process hours lost, if ordered by August 26.

#### 2. Problem and cause

*Last 12 months. How often, how far out, in which months, what it cost. Then why.*

Source names used on this form: **Logger** = BW1_temp_log CSV. **Records** = BW1_line_records.xlsx, with the sheet name. **DD-6** = Pub. 6-TD. **Chamizal** = quote Q-26-1183. **Calder-Voss** = quote SP-40772.

From August 15, 2025 to August 14, 2026 the developer was outside 74.5 to 75.5 °F on **108 of 251 process days**, in 1,285 of 4,769 half-hour readings (26.9%). The lowest was 71.4 °F (2026-07-27 11:30) and the highest 77.6 °F (first on 2025-10-03 17:30). (Logger CH4, 08:30 to 17:30; limits from Records, Limits & rates.)

| **Month**            | **Process days** | **Days out** | **Readings out**   | **Lowest °F** | **Highest °F** | **Ice, bags** |
|----------------------|------------------|--------------|--------------------|---------------|----------------|---------------|
| Aug 15 to 29, 2025   | 11               | 11           | 118 of 209         | 72.0          | 76.5           | 93            |
| Sep 2025             | 21               | 21           | 235 of 399         | 71.5          | 77.3           | 146           |
| Oct 2025             | 23               | 13           | 180 of 437         | 72.2          | 77.6           | 34            |
| Nov 2025 to Apr 2026 | 122              | 1            | 1 of 2,318         | 74.4          | 75.5           | 0             |
| May 2026             | 20               | 8            | 137 of 380         | 72.1          | 77.1           | 13            |
| Jun 2026             | 22               | 22           | 253 of 418         | 72.4          | 77.0           | 170           |
| Jul 2026             | 22               | 22           | 238 of 418         | 71.4          | 77.6           | 201           |
| Aug 3 to 14, 2026    | 10               | 10           | 123 of 190         | 72.8          | 77.5           | 87            |
| **Total**            | **251**          | **108**      | **1,285 of 4,769** | **71.4**      | **77.6**       | **744**       |

**What it cost.** Ice, 744 bags: \$2,075.76. Temperature credits (code TMP), 17 orders: \$1,173.00. Each of the 17 falls on a day the logger shows the developer out. The other 22 credits, \$621.50, are scratches, dust, clips and a late order; this change would not have prevented them, so they are not counted. (Records, Daily line record and B&W credits.) Control strips passed the action or stop limit 32 times out of 502, all between May and October. (Records, Control strips.)

**Why.** The mixing valve (TMV) can only blend. It cannot deliver water cooler than the cold supply (DD-6 p.2, sec. 4). The supply was warmer than 75 °F on 101 process days and peaked at 83.6 °F (Logger CH2). The valve is not at fault: a new cartridge on June 18 changed nothing (Records, Service log). On ice the jacket has no control, so the developer runs cold after icing and warm later: 1,088 of 1,824 readings were out on the 96 ice days. With nothing running overnight, the tanks also drift to room temperature, up to 84.1 °F at 06:00 (Logger, 2026-07-27).

#### 3. Change to the machine

*What is added, removed, left alone. How it runs through a working day, summer and winter. Settings.*

Tags are as on BW1-P1 rev C.

- **Added.** In the alcove: pump P-2, chiller CH-1, strainer YS-1, flow meter FI-3, throttle valve V-7, drain-down valve V-8, controller TIC-1 plugged into R-14. At the trough: heater H-1, probe T5 and low-level switch LSL-1 at the developer end, and hand valve V-6. Both hoses and the leads use the empty 3 in sleeve.

- **Removed.** The jacket feed pipe and FI-1, below V-3. V-3 is shut and its outlet capped, so treated jacket water can never reach the city supply or the wash. Keep the parts, tagged.

- **Left alone.** Tanks, lift, P-1, dryer, standpipe, logger, TMV and wash feed. V-5, the unused drain valve, becomes the pump suction.

- **Path.** Trough, V-5, YS-1, P-2, V-7, CH-1, FI-3, V-6, sparger. The same 43 gallons go round; the standpipe is overflow only.

**A working day**

| **Time**                                             | **What the operator does**                                                                                                                                                          |
|------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 06:00                                                | Open V-5 and V-6. Hook the alcove doors open. Plug in TIC-1. FI-3 should read 6.2 to 7.5 gpm. Read T-1 on the lab glass.                                                            |
| 06:00, start-up setting                              | T-1 above 75.5: set TIC-1 to **71.0**, and the chiller runs flat out. T-1 below 74.5: set it to **78.0**, and the heater runs flat out. In between: go straight to the run setting. |
| When T-1 reaches 75.5 coming down, or 74.5 coming up | Set TIC-1 to **74.6**, the run setting. It then needs no attention. On the hottest mornings this comes about 08:10, on the coldest about 08:20 (section 4).                         |
| 08:30                                                | T-1 on the glass, 74.5 to 75.5. Strip as now.                                                                                                                                       |
| 17:30 to 17:45                                       | Last film out. Unplug TIC-1 at R-14. Shut V-5 and V-6. Initial the daily line record. Nothing in the loop can then run or drain overnight.                                          |

**Summer.** The chiller does the work. Shut V-2 while T2 reads over 75 °F, so no hot water bleeds into the wash. **Winter.** The heater warms the trough, then both stages idle most of the day. V-2 open. The same loop runs all year, so there is no changeover.

**Settings.** TIC-1: run 74.6 °F at T5, differential 0.5 °F on each stage (cool on 75.1, off 74.6; heat on 74.1, off 74.6), compressor delay 5 min, alarms 73.0 and 76.5 °F (they will sound during start-up). The jacket is set 0.4 °F low because T-1 sits about 0.4 °F above it (Logger, December, CH4 less CH3). Trim the probe offset until T-1 reads 75.0 on the glass. CH-1 own thermostat: 60 °F, out of the way. V-7: open. LSL-1: trips 2 in below standpipe level.

#### 4. Sizing and fit

*Show the working. Required against available for each line. Add lines as needed.*

- **Heat held.** 42 gal jacket + 54 gal solutions = 96 gal x 8.34 = 800.6 BTU per °F. (DD-6 p.1 and p.2)

- **Room gain.** The soak test rose 0.975 °F in its first hour, 781 BTU/h. Fitted over all six hours: 67.7 BTU/h for each °F the room is above the water, plus 247 BTU/h from P-1. P-2 adds at most 549 BTU/h (1.4 A x 115 V). (Records, Site check A; Chamizal p.1)

- **Hottest morning,** 2026-07-27: T-1 at 84.1 °F at 06:00. 800.6 x 9.1 °F = 7,286 BTU, over 2.5 h = 2,914 BTU/h. Plus room 343, P-1 247, P-2 549 = **4,053 BTU/h**. (Logger)

- **Hottest afternoon,** same day, room 88.5 °F: 67.7 x 13.5 = 914, plus 247 and 549 = **1,710 BTU/h**. (Logger)

- **Coldest morning,** 2026-01-19: jacket 61.6, T-1 60.8, weighted 61.15 °F at 06:00. 800.6 x 13.85 °F = 11,089 BTU, over 2.5 h = 4,436 BTU/h. Plus loss to the room 294 = **4,730 BTU/h**. (Logger)

- **Pump head at 7 gpm.** Hose 30 ft 4.5 + chiller 3.1 + strainer 1.2 + FI-3 0.5 + 18 valves and fittings 4.5 = 13.8 ft. No lift: water returns to the level it left. The MP-40 curve meets this loop at 6.7 gpm. (Chamizal p.1 and p.2)

- **Developer lag.** DD-6 p.2 gives 20 to 30 min; the logger shows nearer 40 min (2026-01-05), so I used 40. Stepped through from the logged 06:00 temperatures, all 251 process mornings are in limits by 08:20 or earlier.

| **Check**                    | **Required**                                                                           | **Available**                                                                                         | **Margin**                              | **Source**                                                |
|------------------------------|----------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------|-----------------------------------------|-----------------------------------------------------------|
| **Cooling, pull-down**       | 4,053 BTU/h average, 06:00 to 08:30                                                    | CW-50: 4,930 BTU/h at 95 °F air, 70 °F water leaving                                                  | +877 BTU/h, 22%                         | Working above. Chamizal p.2, midway between 90 and 100 °F |
| **Cooling, afternoon**       | 1,710 BTU/h                                                                            | 5,040 BTU/h at 100 °F air, 75 °F water                                                                | +3,330 BTU/h                            | Working above. Chamizal p.2                               |
| **Heating**                  | 4,730 BTU/h average, 06:00 to 08:30                                                    | IH-15: 1.5 x 3,412 = 5,118 BTU/h                                                                      | +388 BTU/h, 8%. With pump heat, 25%     | Working above. Chamizal p.1. DD-6 p.2, sec. 6             |
| **Jacket flow**              | 6.0 gpm or more for CW-50. 8.0 gpm or less for the sparger                             | 6.7 gpm with V-7 open                                                                                 | 0.7 above minimum, 1.3 below maximum    | Chamizal p.2. DD-6 p.1, sec. 3                            |
| **Pump head**                | 10.4 ft at the 6.0 gpm minimum                                                         | MP-40: 13.7 ft at 6.0 gpm                                                                             | 3.3 ft, for a dirty strainer            | Chamizal p.1, read between table points                   |
| **Electrical**               | Heating 12.5 + 1.4 = 13.9 A. Cooling 8.4 + 1.4 = 9.8 A. Never both                     | R-14, breaker \#14, 20 A: 16.0 A continuous. TC-2P: 16 A                                              | +2.1 A                                  | Records, Site check B. Chamizal p.1, p.2                  |
| **Electrical, line circuit** | Nothing added. 11.2 + 9.8 = 21.0 A would overload it                                   | Breaker \#11, 20 A                                                                                    | Not used                                | Records, Site check B                                     |
| **Space and air**            | Width 12 + 15 + 6 = 33 in. Depth 19 in. Height 18 in. Intake air no hotter than 100 °F | 38 x 30 x 60 in. 91 °F measured at 15:30, doors shut                                                  | 5 in wide, 11 in deep, 42 in high. 9 °F | Chamizal p.2. Records, Site check B                       |
| **Materials**                | Safe with 304 and 316 stainless. No glycol. Treats 43 gal                              | Titanium, PVC, polypropylene, EPDM, 316 probe, 316L heater. CI-1 rated for 304 and 316, treats 50 gal | Suitable. 7 gal                         | Chamizal p.1, p.2. DD-6 p.1, sec. 3                       |
| **Wash supply**              | 66 to 84 °F. TMV flow 1.0 gpm or more                                                  | Supply peaks at 83.6 °F. 1.5 gpm                                                                      | 0.4 °F. 0.5 gpm                         | Logger CH2, 2026-07-30. Records, Limits & rates. DD-6 p.2 |

**Two thin margins.** Heating: on the coldest Monday the developer comes in about 10 minutes before 08:30, so that start cannot be late. Wash: no worse than today, but on June 18 the valve outlet read 0.4 °F above the supply (Records, Service log). With V-2 open the wash could touch 84.0 °F, hence the rule to shut V-2.

**Air.** The chiller gives off up to 6,600 BTU/h (1.25 x 5,250) into the shipping room, through the open doors. Shut doors would feed it its own hot air (Chamizal p.2).

#### 5. Alternatives not recommended

*Each one in a line or two, with the figure that rules it out.*

| **Alternative**                                         | **Cost**                                                       | **Why not**                                                                                                                                                       |
|---------------------------------------------------------|----------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Calder-Voss Tropical Kit 6-T                            | \$9,327.47: quote \$8,325.00, tax \$698.47, 8 h labor \$304.00 | Needs a 230 V two-pole circuit; the panel is full. Skid is 34 in wide plus 18 in at the intake; the alcove is 38 in. Delivery 10 to 12 weeks.                     |
| Same loop with CW-25, 1/4 hp                            | \$3,872.74                                                     | 2,590 BTU/h at 90 °F air against 4,053 needed. Developer not in limits until about 10:45 on the hottest morning. It would need to run overnight, which is barred. |
| Same loop with CW-100, 1 hp, and MP-70                  | \$7,025.81, before wiring                                      | Needs 208-230 V two-pole; none spare. Minimum flow 10 gpm against the sparger maximum of 8.0. Needs 56 in of width; there are 38.                                 |
| Chill the city feed, once through                       | \$2,850.66 for CW-50 with freight and tax alone                | Cooling 2.0 gpm from 83.6 to 74.6 °F takes 9,000 BTU/h. CW-50 gives 5,460 at best at 90 °F air.                                                                   |
| Chiller in summer only, city feed in winter (no heater) | \$4,445.04                                                     | Saves \$262.31 once, then spends \$1,365.98 a year on jacket water. Two changeovers a year.                                                                       |
| Cheaper parts: IH-10, MP-20, TC-1                       | \$47.69, \$124.65, \$127.90 less                               | IH-10: 3,412 BTU/h against 4,730. MP-20: 4.9 gpm against 6.0. TC-1: fixed 2 °F swing against a 1.0 °F band, and no compressor delay.                              |
| New mixing valve                                        | Not priced                                                     | Replaced 2026-06-18 with no change. It cannot go below an 83.6 °F supply.                                                                                         |
| Stay on ice                                             | \$2,075.76 a year                                              | 1,088 of 1,824 readings out on ice days, 59.6%.                                                                                                                   |

Totals include freight, tax and 14 h labor unless stated. Sources: Chamizal p.1 and p.2; Calder-Voss p.1; Records, Site check B; DD-6 p.1; Logger.

#### 6. Cost

*Quoted parts by line, freight, tax, in-house labor at the posted rate.*

| **Item**                                                | **Part no.** | **Qty** | **Unit \$** | **Amount \$** |
|---------------------------------------------------------|--------------|---------|-------------|---------------|
| Chiller, 1/2 hp                                         | CW-50        | 1       | 2,465.00    | 2,465.00      |
| Pump, 130 W                                             | MP-40        | 1       | 329.00      | 329.00        |
| Controller, two stage                                   | TC-2P        | 1       | 236.00      | 236.00        |
| Immersion heater, 1.5 kW                                | IH-15        | 1       | 242.00      | 242.00        |
| Float switch                                            | FS-1         | 1       | 46.50       | 46.50         |
| Y-strainer                                              | YS-75        | 1       | 31.20       | 31.20         |
| Ball valve (V-6, V-7, V-8)                              | BV-75        | 3       | 18.40       | 55.20         |
| Flow meter                                              | FM-10        | 1       | 62.00       | 62.00         |
| Hose, ft: 25 surveyed run, 5 in alcove, 15 RO fill line | HK-75        | 45      | 2.85        | 128.25        |
| Fitting kit                                             | FK-75        | 1       | 54.00       | 54.00         |
| Loop treatment, 1 qt                                    | CI-1         | 1       | 38.00       | 38.00         |
| Parts subtotal                                          |              |         |             | 3,687.15      |
| Freight, flat with a CW-50                              |              | 1       | 165.00      | 165.00        |
| Tax, 8.39% on goods and freight, \$3,852.15             |              |         |             | 323.20        |
| In-house labor, hours                                   |              | 14      | 38.00       | 532.00        |
| **Total**                                               |              |         |             | **4,707.35**  |

Prices, freight and tax: Chamizal p.1, valid to September 12, 2026. Labor rate: Records, Limits & rates. Hours: my estimate, section 8. **The total is \$292.65 under \$5,000.00.** The part that could move is labor: 7 more hours still fit, 8 do not. I used the posted rate for the holiday weekend. If those 11 hours are paid at time and a half the total is \$4,916.35. At double time it is \$5,125.35, and Christine must sign.

#### 7. Yearly saving and payback

*Last 12 months’ actual quantities at current rates, less new running cost. Simple payback in months.*

| **Line**                            | **Last 12 months’ quantity and current rate**                                                  | **\$ a year** |
|-------------------------------------|------------------------------------------------------------------------------------------------|---------------|
| Ice no longer bought                | 744 bags x \$2.79                                                                              | 2,075.76      |
| Jacket water no longer run to drain | 155 feed-open days x 12 h x 2.0 gpm = 223,200 gal x (\$3.18 + \$2.94) per 1,000 gal            | 1,365.98      |
| Temperature credits avoided         | 17 orders, code TMP only                                                                       | 1,173.00      |
| Gross saving                        |                                                                                                | 4,614.74      |
| Less electricity                    | Chiller 612 h x 0.966 kW, heater 138 h x 1.5 kW, pump 2,949 h x 0.161 kW = 1,273 kWh x \$0.131 | -166.76       |
| Less loop treatment                 | 2 bottles CI-1 x \$38.00, plus tax. Freight on a later single bottle is not quoted             | -82.38        |
| Less added care                     | 6 h x \$38.00                                                                                  | -228.00       |
| **Net saving**                      | ** **                                                                                          | **4,137.60**  |

**Simple payback: \$4,707.35 / \$4,137.60 x 12 = 13.7 months.** No water saving is claimed for the 96 days the feed was already shut. Hot water is in the rent, so none is claimed. The time spent icing is not recorded, so it is left out. Sources: Records, Daily line record, B&W credits, Limits & rates. Chiller and heater hours are worked from the logger year with the section 4 figures.

#### 8. Installation

*Steps, hours, dates. State the hours the line is down.*

| **Date, 2026**            | **Work**                                                                                                                                                                                                                                                                                                                                              | **Hours** | **Line** |
|---------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|----------|
| Thu Aug 20 or Fri Aug 21  | Sign and order. CW-50 takes 7 business days: ordered August 21, it arrives September 1. **Last order date for Labor Day: Wed August 26,** arriving Fri September 4. Before ordering, have Chamizal confirm that the IH-15 cord and FS-1 lead reach 20 ft, that the MP-40 fits the 11 in strip in front of the chiller, and that FK-75 is all plastic. | 0         | Running  |
| Thu Sep 3                 | Set chiller, pump, strainer, FI-3 and TIC-1 in the alcove: intake left, pump on the floor. Pass hoses and leads through the sleeve. Nothing on the line is touched.                                                                                                                                                                                   | 3         | Running  |
| Sat Sep 5, 07:00 to 14:00 | Shut V-3. Lift the standpipe, drain and wipe the trough; tanks stay in, lids on. Take out the jacket feed and FI-1, cap V-3. Connect V-5 and V-6. Hang H-1, T5 and LSL-1, with T5 clear of the heater. Fill with RO water, about 55 min at 0.8 gpm. Dose CI-1. Leak, flow, trip and current tests. Unplug, shut V-5 and V-6.                          | 7         | Down     |
| Mon Sep 7, 06:00 to 10:00 | Labor Day. Timed heating and pull-down tests, trim to T-1, show the opener the routine. Post rev C at the machine.                                                                                                                                                                                                                                    | 4         | Down     |
| Tue Sep 8, 06:00          | Normal opening.                                                                                                                                                                                                                                                                                                                                       | 0         | Running  |

**Line down: 11 hours of work, all on closed days. Process hours lost: none.** If delivery slips past September 4, the same work goes into Saturday and Sunday, September 12 and 13. I am in the building whenever the loop runs on those days, as for the soak test.

#### 9. Acceptance test

*What is measured, when, with what, and the pass figure. What happens if it fails.*

| **Measured**       | **When**                                                       | **With**                                          | **Pass**                                                                                               |
|--------------------|----------------------------------------------------------------|---------------------------------------------------|--------------------------------------------------------------------------------------------------------|
| Flow, leaks, level | Sat Sep 5                                                      | FI-3, eye                                         | 6.2 to 8.0 gpm. No drips in 30 min. Level at the standpipe                                             |
| Low-level trip     | Sat Sep 5                                                      | Lower LSL-1 by hand                               | Pump, heater and chiller outlets all go dead                                                           |
| Current at R-14    | Sat Sep 5                                                      | Clamp meter                                       | 16.0 A or less heating, and cooling                                                                    |
| Heating rate       | Mon Sep 7, 06:00, until T-1 is at 84.1 °F or more              | Lab glass in jacket and T-1 to T-5, watch         | Average rises 5.9 °F per hour or more. That is 4,730 / 800.6, the coldest-morning need. Expect about 7 |
| Pull-down          | Mon Sep 7, straight after, from 84.1 °F or more                | Lab glass in T-1 and at the chiller intake, watch | T-1 at 75.5 °F or less within 2 h 30 min. Intake air 100 °F or less                                    |
| Production week    | Tue Sep 8 to Mon Sep 14                                        | Logger CH4                                        | All 19 readings a day 74.5 to 75.5 °F, 08:30 to 17:30, including Monday after the weekend              |
| Other tanks, wash  | Same days, 08:30 and 15:30                                     | Lab glass                                         | T-2 to T-5 72 to 78 °F. T-7 66 to 84 °F                                                                |
| Strips             | Same days, 08:30 and 14:00                                     | Densitometer                                      | LD and HD-LD within ± 0.06, D-min within + 0.03                                                        |
| Coldest start      | First opening after New Year, Mon Jan 4, 2027                  | Logger CH4, lab glass                             | T-1 74.5 °F or more by 08:30                                                                           |
| Hottest start      | First Monday in summer 2027 with T-1 at 84 °F or more at 06:00 | Logger CH4, lab glass                             | T-1 75.5 °F or less by 08:30                                                                           |

**If it fails.** If Monday’s tests fail and cannot be put right by 10:00, I put the old feed back that day and Tuesday runs on ice as now. Faulty parts go back under warranty: chiller 24 months, pump and controls 12 months (Chamizal p.1). Once used, parts cannot be returned for credit. If a later test fails, film is held until T-1 is in limits and the ticket is reopened.

#### 10. Care, risk and way back

*New maintenance. What can go wrong and what catches it. How to return to the present setup.*

**New maintenance.** Daily: read FI-3. Monthly, 30 min: clean YS-1, brush the chiller intake, test the treatment, top up with RO water. Every six months: drain, wipe, refill with RO water and one CI-1; do it at the year-end strip-down and in late June. (DD-6 p.2, sec. 7.) Read the CI-1 safety sheet and check with the city before the first drain-down to sewer.

| **What can go wrong**                | **What catches it**                                                                                          |
|--------------------------------------|--------------------------------------------------------------------------------------------------------------|
| Hose or pump leaks while we are open | LSL-1 stops pump, heater and chiller. Shut V-5. Alcove water goes to FD-2.                                   |
| Leak while the building is empty     | TIC-1 unplugged, V-5 and V-6 shut, initialled every evening. The trough is cut off from the alcove.          |
| Loop left running at 18:00           | Nothing automatic: the quoted controller has no clock. The plug and the initialled record are the safeguard. |
| Strainer blocks or pump stops        | FI-3 below 6.2 gpm. TIC-1 alarm at 73.0 or 76.5 °F.                                                          |
| Breaker or GFCI trips                | TIC-1 goes dark, with no alarm. The 08:30 glass reading, the 14:00 strip and the logger show it.             |
| Treated water gets into a tank       | Overfilling needs over 8.0 gpm (DD-6 p.1). P-2 gives about 6.7 wide open. Keep the standpipe clear.          |
| Late start on the coldest Monday     | 08:30 glass reading. Hold film until T-1 is at 74.5 °F.                                                      |

**Way back, about 1.5 hours, no new parts.** Unplug TIC-1. Shut V-5, drain and rinse the trough, take the hose off V-6. Lift out H-1 and LSL-1. Refit the stored feed pipe and FI-1 to V-3 and the sparger, plug V-5, open V-3 at 2.0 gpm. The line is then as on rev B, with ice in summer.

#### 11. Approval

*Total in section 6 up to \$5,000.00: K. Alvarez. Above that: K. Alvarez and C. Hamilton.*

| **Name**    | **Role**           | **Signature**                   | **Date** |
|-------------|--------------------|---------------------------------|----------|
| S. Banks    | Lab manager        |                                 |          |
| K. Alvarez  | Owner              |                                 |          |
| C. Hamilton | Partner, if needed | Not needed. Total is \$4,707.35 |          |
