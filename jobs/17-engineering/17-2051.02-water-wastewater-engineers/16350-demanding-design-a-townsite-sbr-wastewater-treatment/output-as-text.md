# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-0417\_Basis\_of\_Design\_Memo\_RevA.docx

[Open the file](output/26-0417_Basis_of_Design_Memo_RevA.docx) · Word document, 125 KB

**Basis of design: Cobre Wells townsite wastewater plant**

**To:** Evelyn Jenkins **From:** Steven Watkins **Date:** 24 July 2026 **Project:** 26-0417

**The new plant fits in the tanks we already have, and it is sized to meet the new permit through 2046.** It is not quite the arrangement we pictured: the third basin has to treat sewage, both clarifiers have to hold treated water, and we cannot run without any chemicals or send sludge to the tailings in winter.

(picture)

| **What we pictured**                               | **What the design does**                                                        | **Why**                                                                                                                                                              |
|----------------------------------------------------|---------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Basins A and B treat**                           | **Changed.** A, B and C all treat                                               | With two, the sludge would stand 11 ft deep in 16 ft of water, and with one shut down the other could not keep up.                                                   |
| **C and D digest sludge**                          | **Changed.** D only, with a thickening machine ahead of it                      | C is needed above. Thickening cuts the volume by three quarters, so D alone gives about 60 days.                                                                     |
| **Clarifier 1 holds decant, Clarifier 2 thickens** | **Changed.** Both hold decant                                                   | One batch can be 84,400 gallons. One clarifier holds 48,400.                                                                                                         |
| **Cell 2 catches storms**                          | **Kept**                                                                        | The 10-year storm needs 282,000 gallons. Cell 2 holds 301,000.                                                                                                       |
| **Sludge goes on the tailings**                    | **Partly.** June to October only. The rest goes to Rio Seco landfill            | Sludge has to digest warm to be safe to spread. Basin D averages 9 °C in January.                                                                                    |
| **No chemicals**                                   | **Not possible.** One is fed every day: about 32 gallons of magnesium hydroxide | Treatment uses up the natural alkalinity in the sewage. Without it, the water turns acidic and treatment stalls. The chlorine gas and the hand-fed soda ash both go. |

**Running it.** The same three operators can run it if it is automated. Every key unit has a spare, or the plant still meets its permit with one out. The exception to watch is a basin shut down in January, which needs a temporary extra feed (section 4).

**Keeping the old plant going.** We convert one basin at a time, starting in April 2027, and prove each new stage before the next old tank comes out. The new basins take all the flow by mid-September 2027, before the camp opens in October.

**Needed now.** (1) Lower Basin D to elevation 4624.0 this week. It is recorded at 4626.5, above the limit Arjun set for the weak joint in its east wall. (2) Tell Liam not to plan on winter sludge. (3) Get the permit amendment moving: if it is not issued by June 2027, nothing new can start.

#### 1. What the plant is designed for

Flows and loads are from TM-01 Rev 1, for 2046. Operating conditions are from Roger’s log, July 2024 to June 2026. Company standard GCC-STD-WW-07 Rev 4 sets the design rules. No departure from it is requested.

| **Item**                      | **Winter max. month** | **Monsoon max. month** | **Source**                                            |
|-------------------------------|-----------------------|------------------------|-------------------------------------------------------|
| **Flow, MGD**                 | 0.42                  | 0.46                   | TM-01. Average 0.39, maximum day 0.90, peak hour 1.56 |
| **BOD5 / TSS / TKN, mg/L**    | 270 / 270 / 56        | 248 / 250 / 51.5       | TM-01. Maximum-day loads are 1.4 times these          |
| **Basin temperature, °C**     | 12.0                  | 26.1                   | Log. Mixed liquor, lowest monthly mean (January 2026) |
| **Alkalinity, mg/L as CaCO3** | 191                   | 190                    | Log, at MH-1 ahead of the soda ash                    |
| **Sludge volume index, mL/g** | 176                   | 176                    | Log, 90th percentile of December to February          |

Design temperature is the basin, not the sewer. Sewage reaches MH-1 at 17.5 °C in January, but the basins run at 12.0 °C. Using 17.5 would have undersized the treatment.

**Effluent.** Class A+ reclaimed water for the ballfields, park and haul road, with the recharge trench as wet-weather outlet. Limits are total nitrogen 10 mg/L, BOD5 and TSS 30 mg/L, pH 6.5 to 9.0. The design holds nitrogen to 9.0 mg/L and ammonia to 1.0 mg/L.

#### 2. Treatment: three SBRs

**How long the sludge must stay.** At 12.0 °C and 2.0 mg/L oxygen, the nitrifying bacteria need at least 7.1 days under air to reach 1.0 mg/L ammonia. The standard’s safety factor of 1.5 makes that 10.7. Each cycle has air on for 165 of 360 minutes, so the total sludge age is 23.5 days. Constants are from Metcalf & Eddy, 5th edition (growth 0.90/d, decay 0.17/d, half-saturation 0.50 mg/L for both ammonia and oxygen).

**How much sludge that makes.** 750 lb/d in winter, including mineral solids. The three basins carry 18,300 lb, or 2,721 mg/L when full. It settles to 7.7 ft. The decanter stops 3.2 ft above it; the standard asks for 3.0. That leaves Roger a ceiling of 2,805 mg/L at design load, so January wasting needs attention.

**Why not A and B alone.** The same sludge in two basins would be 4,100 mg/L and 11.4 ft deep, leaving only 1.3 ft clear after an ordinary winter decant with both running. With one of the two out, the other would have to drop 10 ft each cycle. Three basins at three cycles a day also fails, at 2.3 ft of clearance. Four cycles passes and fits a six-hour clock.

**The cycle.** Fill takes 2 hours, and one basin is always filling. Air goes off, on, off, on: the off periods remove nitrate using the sewage as food. Then 60 minutes settle and 45 minutes decant. Basins are 2 hours apart, so no two decant together and no more than two are on air. Drawing P-03 shows it. Low water is 4624.5 normally and 4622.9 in a storm or with a basin out.

##### Performance at each condition

|                                     | **Winter**  | **Monsoon** | **One basin out, winter** | **One basin out, monsoon** | **Storm day** |
|-------------------------------------|-------------|-------------|---------------------------|----------------------------|---------------|
| **Flow, MGD**                       | 0.42        | 0.46        | 0.42                      | 0.46                       | 0.90          |
| **Sludge age, d (under air)**       | 23.5 (10.8) | 23.5 (10.8) | 14.5 (6.6)                | 14.5 (6.6)                 | 23.5 (10.8)   |
| **Ammonia-N, mg/L (limit 1.0)**     | \<0.1       | \<0.1       | 0.9                       | \<0.1                      | \<0.1         |
| **Nitrate-N, mg/L**                 | 5.3         | 3.8         | 5.5                       | 5.0                        | 5.8           |
| **Total N, mg/L (ceiling 9.0)**     | 8.1         | 6.5         | 8.3                       | 7.8                        | 8.5           |
| **Blanket clearance, ft (3.0 min)** | 4.8         | 4.8         | 3.3                       | 3.2\*                      | 3.2           |

Total N counts ammonia at 1.0 even where the calculation shows less. \*At the firm capacity test of 0.675 MGD with winter sludge. Nitrogen figures come from a step-by-step simulation of each cycle and take no credit for nitrate removed while the air is on, which the existing plant clearly does.

**Firm capacity is 0.675 MGD**, 75 percent of maximum day, through two basins at the normal cycle time. Each would decant 5.01 ft, 84,375 gallons.

#### 3. Air

Maximum-day oxygen demand is 2,700 lb/d in monsoon. Each basin on air needs 1,100 scfm, and two can overlap, so 2,200 scfm must be available with one blower out. Three blowers at 1,150 scfm (1,500 icfm at 112 °F and site pressure, 7.8 psig, 75 hp) give 2,300. Two 5 hp mixers per basin work without the air. Basin D has its own pair of 810 scfm blowers, one a standby.

#### 4. Chemicals: what is truly needed

Turning ammonia to nitrate uses 342 mg/L of alkalinity in winter. The sewage brings 191 and nitrate removal gives back 152. **What is left is about 1 mg/L, against 100 needed** to hold pH near 6.8 and keep the bacteria working. The same sum reproduces Roger’s log: it predicts 57 mg/L in winter and the lab measured 63. That plant sits at pH 6.3 to 6.6 even with soda ash, and leaves 11 mg/L of ammonia in winter.

| **Chemical**                   | **Use**                  | **Amount**                                                | **When**                                                                                            |
|--------------------------------|--------------------------|-----------------------------------------------------------|-----------------------------------------------------------------------------------------------------|
| **Magnesium hydroxide slurry** | Alkalinity               | 32 gal/d winter, 25 monsoon. 1,000 gal tank holds 32 days | Every day. Replaces hand-fed soda ash                                                               |
| **Polymer**                    | Thickener                | Tote                                                      | When the thickener runs. The rental press brings its own                                            |
| **Coagulant**                  | Ahead of filters         | Small feed skid                                           | Standby. The Class A+ rule requires the feed equipment, but lets it sit idle while turbidity is met |
| **Glycerin**                   | Food for nitrate removal | 18 gal/d                                                  | Only with a basin out in winter                                                                     |

Magnesium hydroxide is the safest choice for a three-person crew. It is not corrosive, and an overfeed cannot push pH far. Storage is covered, with containment for 110 percent, duty and standby pumps, and an emergency shower. Coagulant, an acid, is kept in a different building.

**One basin out in January is the weak spot.** Sludge age under air falls below the minimum, so ammonia lands at 0.95 mg/L, with almost no margin. Without glycerin, total nitrogen would be about 15 mg/L. With it, 8.3. Plan basin outages for April to November, and keep one tote on site from December to March.

#### 5. Equalization, filters and UV

**Equalization.** Both clarifiers together hold 96,800 gallons between 4615.25 and 4620.4, the highest level the decant can reach by gravity. The largest batch, 84,375 gallons, fills them to 4619.74 with the filters stopped. One tank can be cleaned in ordinary weather, when batches are 36,800 to 40,200 gallons. Three 315 gpm pumps, one a standby, then feed the filters at a steady rate.

**Filters.** Two cloth units of 140 sq ft. With one out, maximum day is 4.5 gpm/sq ft against a limit of 5.0.

**UV.** Two trains, each able to treat the full 625 gpm maximum day, so one is always spare. Dose is 100 mJ/cm² at 55 percent transmittance, the NWRI guideline for filtered reuse water. Class A+ also needs turbidity of 2 NTU or less as a daily average and never above 5, and no detectable fecal coliform in four of the last seven daily samples, with no sample above 23 per 100 mL. Anything off-specification diverts automatically to Cell 2.

**Reclaimed water.** The contact tank becomes the pump wet well and stays at its present level, 4624.0. It overflows to the recharge trench by gravity.

#### 6. Headworks and storms

**Headworks.** One 6 mm fine screen and grit removal, each rated for the 1.56 MGD peak hour, with a hand-cleaned bypass of the same capacity. Washed screenings and grit go to covered bins. The influent channel is at 4630.5, which is 3.5 ft below what the existing pumps can reach.

**Storm.** Flow above 0.675 MGD spills over a fixed weir, after screening, and runs by gravity to Cell 2. Over Wei’s 96-hour storm that is 258,000 gallons, plus 24,000 for rain on the basin. Cell 2 holds 301,000 with 2 ft of freeboard, so it ends 94 percent full. It empties in 47 hours against 72 allowed. Eight hours of maximum-month flow, the standard’s other test, is only 153,000. With all three basins working, the plant can pass 0.90 MGD and the spill drops to about 134,000.

If only A and B were SBRs, one basin out would send about 1.0 million gallons to Cell 2, over three times what it holds.

#### 7. Sludge: where it goes and when

**Digestion.** The SBRs waste about 12,000 gal/d at 0.8 percent solids. A rotary drum thickener takes that to 3,000 gal/d at 3.0 percent. Basin D holds 202,000 gallons at 4624.0, the most its east wall can safely carry, which gives 59 to 70 days. Without the thickener it would be 17. D cannot become an SBR, because that wall cannot take daily filling and drawing. If the thickener fails, sludge goes straight to D, which can be decanted; if D is down, thickened sludge goes to the press.

**Class B.** The federal rule for aerobic digestion is 40 days at 20 °C, rising to 60 days at 15 °C. Below 15 °C it cannot be used at all. Basin D was below 15 °C from November to March in both years, and sludge leaving in April and May has been through that cold. So only **June to October** qualifies. Adding Basin C would not change this, because the problem is temperature, not time.

**What Liam needs to know.** Each load will leave with a Class B certificate and an oxygen uptake test (1.5 mg/h per gram at most) to show it will not attract flies. If a load has no uptake result, he must disc it in within **6 hours**. Discing “later in the same week” does not count. He also keeps the public off for 30 days after spreading, or a year if the land is likely to see much public use, and records date, place and amount. Expect about 5 truckloads every two weeks in season, roughly 38 dry tons a year against the 144 his 48 acres can take.

**Second outlet.** From November to May, and for any load that fails, sludge goes through the rental press to Rio Seco, about 11 wet tons a week. That needs only the paint filter test. The contract ends in 2031 and will need renewing. Nothing has been filed for land application, so Anthony would have to start that now for a June 2028 season.

#### 8. Site and support buildings

Drawing P-02 shows the layout. Nothing new goes in the floodplain or the power line easement, and trucks have 12 ft clear around each building they serve.

- **Setbacks.** The plant is under 500,000 gpd, so the distance is 100 ft with full noise, odor and aesthetic controls. The headworks is 110 ft from the school boundary and Basin A is 179 ft. Full controls are included: covered headworks with odor treatment, indoor blowers, enclosed generator, shielded lights, screening.

- **Growth.** At 500,000 gpd the setback becomes 250 ft and Basin A no longer complies. Design monsoon flow is 460,000. That is the real ceiling on this site, whatever tanks are added.

- **Buildings.** Headworks 36 x 30 ft with a 14 x 20 ft chemical room. Filters and UV 42 x 28 ft. Blowers, electrical and thickener 46 x 38 ft, in separate rooms, with the electrical room cooled for 112 °F. Load-out and press pad 54 x 22 ft where the blower shed stands. The control building stays.

- **Standby power.** A 200 kW generator carries about 154 kW: screen, one SBR blower (half of aeration), decanters, pumps, filters, one UV train and controls. It starts within 15 seconds.

- **Decanters** are motor-driven and can be reached from a walkway across all three basins, as Roger asked.

#### 9. Keeping the old plant running

The old plant has always run on three aeration basins, so two is untested. The volume is enough: April to June load on two basins is 9 lb BOD5 per 1,000 cu ft per day with 42 hours’ detention. Oxygen is the problem. With three basins the log already shows only 1.7 mg/L. If the aerators have nothing in reserve, two basins would be about 18 percent short, even letting oxygen fall to 0.5 mg/L. **So temporary aeration goes in before Basin C comes out.**

| **When**                      | **What happens**                                                                                                              | **What treats the sewage**                                    | **Do not proceed until**                                        |
|-------------------------------|-------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------|-----------------------------------------------------------------|
| **Now to fall 2026**          | Lower D to 4624.0. Read motor amps. In September or October, run two weeks on A and B with C standing by full                 | Old plant, all units                                          | Two-basin trial holds ammonia and DO                            |
| **Winter 2026-27**            | Build headworks, filter/UV, blower building, chemical room, generator beside the old plant. No tank is touched. Cell 1 closes | Old plant, all units                                          | New equipment is tested; D is on new blowers                    |
| **April to mid-June 2027**    | Convert Basin C and Clarifier 2                                                                                               | A and B with temporary air, Clarifier 1                       | SBR C is ready and the APP amendment is in force                |
| **Mid-June to mid-September** | Start SBR C, seeded with old sludge, through EQ 2, filters and UV. After three weeks in compliance, convert B                 | SBR C (up to 0.31 MGD), Basin A with Clarifier 1 for the rest | SBR B passes its tests                                          |
| **Mid-September**             | All flow to B and C. Old plant off. **Camp opens in October**                                                                 | SBRs B and C, 0.61 MGD until EQ 1 joins                       | UV is accepted; then chlorine gas goes                          |
| **October to early December** | Convert A and Clarifier 1. Demolish chlorine building                                                                         | SBRs B and C, EQ 2                                            | Finish before mid-December; no winter run on two basins by plan |

- **Cell 2 stays in service throughout.** A repeat of 21 August 2025, the biggest day on record, while SBR C and Basin A are sharing the work would send about 188,000 gallons there, 62 percent of its volume.

- **Chlorination and the contact tank keep running** until UV is accepted. The new effluent enters the same tank at the same level. Roger keeps feeding soda ash until the old plant is off.

- **Basin A must be back before the first camp winter.** One equalization tank serves two SBRs at full standard only up to 0.39 MGD, and winter flow with the camp reaches 0.42.

- **No tank is emptied in winter**, which Roger says is the hard season. If spring slips, the conversion waits for the next safe window rather than running into December.

#### 10. Assumptions and open items

The calculation workbook lists every assumption. These matter most:

| **Item**                                                                                                        | **Effect**                                                     | **Who**          |
|-----------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------|------------------|
| Existing permit limits are not in the folder. I used the plant’s recent performance as the yardstick            | Sets the pass mark for every construction stage                | Anthony          |
| Class A+ and Part 503 wording, and the textbook constants, were entered without the documents to hand           | Check before any of this goes to ADEQ                          | Anthony; checker |
| Rain on Cell 2 is taken as 3.0 in. Each inch is about 7,900 gallons, and there are 19,000 to spare              | More than about 5.4 in would exceed the freeboard              | Wei              |
| Share of sewage that is readily biodegradable (20 percent) and UV transmittance (55 percent) are typical values | Nitrate removal in winter; UV size. Start sampling this winter | Wei; Roger       |
| Basin D may drop 2.5 ft on haul days, and the clarifiers may be joined by a core just above 4615                | Otherwise haul weekly, and split the decant with valves        | Arjun            |
| Recharge trench position, reclaimed storage and pipework are not on the site base                               | Reclaimed pump pressure and route are not set                  | Katherine        |
| Groundwater level is unknown                                                                                    | Empty tanks may need relief against uplift                     | Arjun            |

#### 11. Equipment sizes

| **Unit**                          | **Size and number**                    | **With the largest out**     |
|-----------------------------------|----------------------------------------|------------------------------|
| **Screen; grit**                  | 1.56 MGD each; 6 mm openings           | Bypass channel, 1.56 MGD     |
| **SBRs A, B, C**                  | 75 x 30 x 16 ft deep, 269,000 gal each | 0.675 MGD firm               |
| **SBR blowers; mixers**           | 3 at 1,150 scfm, 75 hp; 6 at 5 hp      | 2,300 scfm                   |
| **Equalization; pumps**           | 2 at 48,400 gal; 3 at 315 gpm          | Normal batches; 630 gpm      |
| **Cloth filters; UV**             | 2 at 140 sq ft; 2 at 625 gpm           | 4.5 gpm/sq ft; 625 gpm       |
| **Reclaimed pumps; surge return** | 2 at 625 gpm; 2 at 150 gpm             | 625 gpm; 150 gpm             |
| **Thickener; waste pumps**        | 1 at 75 gpm; 1 per SBR, 75 gpm         | Straight to D; shared spare  |
| **Digester D; blowers**           | 202,000 gal; 2 at 810 scfm             | Press and landfill; 810 scfm |

**Attached:** process calculations (Excel) and drawings P-01 to P-04 (PDF), all Rev A, 24 July 2026.

## 26-0417\_Drawings\_P-01\_to\_P-04\_RevA.pdf

[Open the file](output/26-0417_Drawings_P-01_to_P-04_RevA.pdf) · PDF, 34 KB

```
--- page 1 of 4 ---
GALIURO COPPER CORPORATION
COBRE WELLS TOWNSITE WWTP REPLACEMENT
PRELIMINARY - NOT FOR CONSTRUCTION
SHEET TITLE
PROCESS FLOW DIAGRAM
Flow, solids and nitrogen balance at winter maximum month
PROJECT NO.
26-0417
DATE
24 JUL 2026
REV
A
DRAWN BY
S. WATKINS
CHECKED BY
SCALE
NONE
SHEET
P-01
PROCESS FLOW DIAGRAM
Balance at winter maximum month, 0.42 MGD, 12.0 C. Existing tanks shaded; everything else is new equipment or new building.
PUMP STATION
Existing
To el 4634
HEADWORKS
1 fine screen, 6 mm
1 bypass channel
Grit removal
Each 1.56 MGD
SBR A
Was Basin A
269,000 gal at el 4628.0
SBR B
Was Basin B
269,000 gal at el 4628.0
SBR C
Was Basin C
269,000 gal at el 4628.0
EQ 1
Was Clar. 1
48,400 gal
EQ 2
Was Clar. 2
48,400 gal
EQ PUMPS
3 x 315 gpm
CLOTH FILTERS
2 units
140 sq ft each
1 duty, 1 standby
UV
2 trains, 625 gpm
100 mJ/sq cm
at 55% UVT
WET WELL
Was contact tank
Reclaimed pumps
2 x 625 gpm
SURGE BASIN
Was Lagoon Cell 2
301,100 gal
Return pumps 2 x 150 gpm
THICKENER
Rotary drum, 75 gpm
0.8 to 3.0 percent
Bypass to Basin D
DIGESTER
Was and is Basin D
Water el 4624.0 at most
202,000 gal
Air 2 x 810 scfm
RENTAL PRESS
Existing contract
On load-out pad
RIO SECO LANDFILL
November to May, and any
load that fails Class B
TAILINGS DAM 3
Liquid, June to October
Only with Class B and
vector paperwork
MAGNESIUM HYDROXIDE
32 gal/d slurry, always on
COAGULANT
Standby, normally idle
POLYMER
Thickener only
GLYCERIN TOTE
Only with a basin out, winter
REUSE, CLASS A+
School ballfields
Townsite park
Haul road dust
RECHARGE TRENCH
Wet weather, gravity
6
Passive weir: above
0.675 MGD
Surge return
Off-specification effluent, automatic valve
8,000 gal water truck
In-plant recycle: off-peak, on a timer. No recycle during storms.
1
2
3
4
5
7
8
9
10
11
12
13
Screenings and grit go to
covered bins at headworks.
SBR air: 3 blowers, 1,150 scfm
each, 2 duty, 1 standby.
Any basin runs on any blower.
Water
Sludge
Recycle
Chemical feed
Storm or off-spec
Existing tank, reused
STREAM
1
Raw
sewage
2
In-plant
recycle
3
SBR
feed
4
Waste
sludge
5
Decant
to EQ
6
Nitrogen
gas
7
Final
effluent
8
Filter
reject
9
Thickened
sludge
10
Thickener
filtrate
11
Digested
sludge
12
Press
cake
13
Press
filtrate
Flow, gpd
420,000
21,000
441,000
12,033
428,967
-
419,618
9,349
3,048
8,984
3,048
382
2,666
Flow, gpm (24-h mean)
291.7
14.6
306.2
8.4
297.9
-
291.4
6.5
2.1
6.2
2.1
0.3
1.9
TSS, mg/L
270
608
286
8,000
15
-
5
464
30,000
536
23,700
180,000
1,400
TSS, lb/d
946
106
1,052
803
54
-
17
36
763
40
604
573
30
Total N, lb/d
196.2
23.2
219.4
39.8
30.7
148.9
28.3
2.4
37.3
2.5
37.3
19.0
18.3
Closure: water in 420,000 gpd = effluent 419,618 + cake 382. Solids made in the SBRs 750 lb/d = waste + decant - recycle. Nitrogen in 196 lb/d = gas 149 + effluent 28 + cake 19.
Final effluent: total N 8.1 mg/L by design (ammonia 1.0, nitrate 5.3, organic 1.5, particulate 0.2; design ceiling 9.0, limit 10). Stream 1 nitrogen is TKN. Sludge shown going to the press, as it will from November to May. Source: Balance sheet, process calculations Rev A.

--- page 2 of 4 ---
GALIURO COPPER CORPORATION
COBRE WELLS TOWNSITE WWTP REPLACEMENT
PRELIMINARY - NOT FOR CONSTRUCTION
SHEET TITLE
SITE PLAN
New and reused structures, setbacks, floodplain and easement
PROJECT NO.
26-0417
DATE
24 JUL 2026
REV
A
DRAWN BY
S. WATKINS
CHECKED BY
SCALE
1 IN = 50 FT
AT 11 X 17
SHEET
P-02
50 FT POWER LINE EASEMENT, 69 KV: NO STRUCTURES
100-YEAR FLOODPLAIN, SOUTH OF THIS LINE: NO NEW STRUCTURES
PROPERTY LINE, SCHOOL DISTRICT PARCEL TO WEST
100 FT SETBACK, FULL CONTROLS
500 FT
GRAVEL ACCESS ROAD, 20 FT
GRAVEL ACCESS ROAD, 20 FT
NEW DRIVE, 20 FT
FENCE
SURGE BASIN
(LAGOON CELL 2, HDPE LINED)
301,100 gal at el 4619.0
Bottom 4613.0, berm 4621.0
LAGOON CELL 1
Closed winter 2026-27
SBR A
Basin A
WL 4628.0
SBR B
Basin B
WL 4628.0
SBR C
Basin C
WL 4628.0
DIGESTER
Basin D
WL 4624.0
EQ 1
Clarifier 1
48,400 gal
EQ 2
Clarifier 2
48,400 gal
WET WELL
HEADWORKS
36 x 30 ft
FF 4621
MAG.
HYDR.
FILTERS, UV
42 x 28 ft
FF 4619
THICKENER
BLOWERS
ELECTRICAL
GEN.
CHLORINE BLDG
(demolish last)
LOAD-OUT, PRESS PAD
(after blower shed goes)
ODOR
PUMP
STA.
CONTROL
BLDG
HEADBOX
(remove last)
To recharge trench (existing outlet;
trench is not on the site base)
110 ft
179 ft to Basin A
4619.6
4620.1
4617.0
4619.2
4614.6
4617.8
SITE PLAN
N
0
25
50
75
100 FT
LEGEND
Existing tank reused for sewage or effluent
Existing tank reused for sludge
New building or slab
Walkway along decanters (SBRs A, B, C)
Demolish
Sewage
Surge, 12 in, and surge return, 4 in
Decant and effluent
Sludge
Air
Setback line
SETBACKS (PERMIT MEMO, 6 JULY 2026)
Under 500,000 gpd: 100 ft with full noise, odor and aesthetic controls; 500 ft with
none. Most of the plant is inside 500 ft, so full controls are in the design: covered
headworks and bins, odor scrubber, blowers and generator indoors or enclosed,
shielded lights, screening along the west fence.
At 500,000 gpd the distance becomes 250 ft. Basin A is 179 ft from the line, so
this site cannot grow past that flow.
NOTES
1.
Base: Katherine Fowler survey, April 2026. Site grid in US survey feet.
Elevations on site datum.
2.
All sewage, sludge and effluent is held in existing tanks. New work is
buildings, slabs, pipes and equipment.
3.
Every new structure is north of the floodplain line and south of the easement.
4.
12 ft or more is kept clear for vehicles around the headworks, filter building,
blower building and generator.
5.
Decant lines leave each SBR through two 16 in cores above el 4616, at least
3 ft from corners. Clarifier cores are above el 4615.
6.
The generator pad, filter building and blower building clear the chlorine
building and blower shed, which must run until the new plant is accepted.
7.
Buried pipe routes are schematic. Pothole before detail design.
NEW STRUCTURES
Structure
Size, ft
Holds
Headworks
36 x 30
Screen, bypass, grit, covered bins
Chemical room
14 x 20
1,000 gal slurry tank, contained
Odor unit
14 x 10
Carbon or biofilter, headworks air
Filter and UV building
42 x 28
Filters, UV, EQ pumps, coagulant
Blower, electrical,
46 x 38
3 + 2 blowers; separate cooled
  thickener building
  electrical room; thickener
Generator
14 x 14
200 kW, sound enclosure
Load-out and press pad
54 x 22
Truck fill, rental press

--- page 3 of 4 ---
GALIURO COPPER CORPORATION
COBRE WELLS TOWNSITE WWTP REPLACEMENT
PRELIMINARY - NOT FOR CONSTRUCTION
SHEET TITLE
SBR SECTION AND CYCLE CHART
Basin A with Clarifier 1; Basins B and C similar
PROJECT NO.
26-0417
DATE
24 JUL 2026
REV
A
DRAWN BY
S. WATKINS
CHECKED BY
SCALE
H 1 IN = 10 FT
V 1 IN = 5 FT
SHEET
P-03
SECTION 1: SBR A AND EQ 1 (CLARIFIER 1), LOOKING EAST
Horizontal 1 in = 10 ft, vertical 1 in = 5 ft (heights drawn at twice the horizontal scale). Elevations in feet, site datum.
4610
4612
4614
4616
4618
4620
4622
4624
4626
4628
4630
4632
GRADE 4619
HIGH WATER 4628.00 (wall limit, 2.0 ft freeboard)
Winter maximum month, end of fill 4626.68
NORMAL LOW WATER 4624.50
DESIGN LOW WATER 4622.90 (storm, or a basin out)
SETTLED SLUDGE 4619.66 at 2,721 mg/L and SVI 176
BASIN A, 75.0 x 30.0 FT, USED AS SBR
TOP 4630.00
FLOOR 4612.00
5.1 ft decant
3.2 ft clear (3.0 min)
7.7 ft sludge
Fine-bubble diffusers, 4613.0
Mixer, 2 x 5 hp
WALKWAY
Motor-driven decanter,
weir 8 in below surface
Two 12 in decant lines
per basin, each through
a 16 in core above 4616.
1,875 gpm in 45 min,
loss 0.8 ft
Gap shortened;
actual 35 ft
12 in inlet, runs along the wall to the north end
Highest level gravity allows 4620.40
EQ HIGH WATER 4619.74
EQ LOW WATER 4615.25 (pumps stop)
CLARIFIER 1, 40.0 FT DIA, USED AS EQ 1
Trough and center column removed
Both tanks hold one full design batch,
84,375 gal, with pumps stopped
4627.50
4613.25
3.2 ft
0
5
10
15
20 FT HORIZ.
0
2.5
5
7.5
10
FT VERT.
CYCLE CHART: THREE BASINS, FOUR 6-HOUR CYCLES A DAY, 2-HOUR STAGGER
MIX
AIR
MIX
AIR
SETTLE
DECANT
FILL
MIX
AIR
MIX
AIR
SETTLE
DECANT
FILL
SBR A
SETTLE
DECANT
MIX
AIR
MIX
AIR
SETTLE
DECANT
FILL
MIX
AIR
MIX
AIR
FILL
SBR B
AIR
SETTLE
DECANT
MIX
AIR
MIX
AIR
SETTLE
DECANT
FILL
MIX
AIR
MIX
FILL
SBR C
Basins on air
2
1
2
1
2
1
2
1
2
1
2
1
2
1
2
1
2
1
2
1
2
1
2
1
0
1
2
3
4
5
6
7
8
9
10
11
12
HOURS. The pattern repeats every 6 hours. One basin always fills; no two decant together; never more than two on air.
Mix, air off
Air on
Settle
Decant
Fill
Waste sludge, last 24 min
ONE BASIN OUT (C shown out)
MIX
AIR
MIX
AIR
SETTLE
FILL
A
AIR
SETTLE
MIX
AIR
MIX
AIR
FILL
B
0
1
2
3
4
5
6
Same 6-hour cycle, 3-hour stagger, fill 3 h.
Decanters go to 4622.9.
Passes 0.675 MGD, 75 percent of maximum day.
In winter a glycerin feed holds total N
under 9 mg/L during the outage.
ONE CYCLE, HOURS FROM START OF FILL
Fill
0.00 - 2.00
All plant flow enters here
Mix, air off
0.00 - 0.75
Removes nitrate
Air
0.75 - 1.25
Turns ammonia to nitrate
Mix, air off
1.25 - 2.00
Removes nitrate
Air
2.00 - 4.25
Finishes ammonia
Settle
4.25 - 5.25
60 min
Decant
5.25 - 6.00
45 min; waste in last 24 min
LEVELS BY CONDITION
Batch, gal
Low
High
Clear, ft
Winter max month
36,750
4624.50
4626.68
4.8
Monsoon max month
40,250
4624.50
4626.89
4.8
Maximum day
75,000
4622.90
4627.36
3.2
One basin out, 75%
84,375
4622.90
4627.91
3.2
Clear = low water to settled sludge at the winter
sludge inventory. 3.0 ft is the least allowed.

--- page 4 of 4 ---
GALIURO COPPER CORPORATION
COBRE WELLS TOWNSITE WWTP REPLACEMENT
PRELIMINARY - NOT FOR CONSTRUCTION
SHEET TITLE
HYDRAULIC PROFILE
Water surfaces at maximum day, 0.90 MGD
PROJECT NO.
26-0417
DATE
24 JUL 2026
REV
A
DRAWN BY
S. WATKINS
CHECKED BY
SCALE
V 1 IN = 5 FT
HORIZ. NONE
SHEET
P-04
HYDRAULIC PROFILE AT MAXIMUM DAY, 0.90 MGD
Drops are the minimums in GCC-STD-WW-07 Table 13.1 or more. Levels from the Profile sheet, process calculations Rev A.
4606
4608
4610
4612
4614
4616
4618
4620
4622
4624
4626
4628
4630
4632
4634
4636
ELEVATION, FT, SITE DATUM
Highest level the influent pumps can reach, 4634.00
INFLUENT
Channel
4630.50
SCREEN, GRIT
4629.00
Outlet channel
SBRs A, B, C
Existing basins
Floor 4612.00
High 4628.00
Normal low 4624.50
Low 4622.90
Settled sludge
top 4619.66
EQ 1 AND EQ 2
Existing clarifiers
Floor 4613.25
High 4619.74
Low 4615.25
gravity limit 4620.40
EQ pumps
315 gpm each
Static lift 13.2 ft
FILTER
inlet
4628.50
FILTER
outlet
4626.00
UV
outlet
4624.50
Filter and UV building floor 4619.0
WET WELL
Existing contact tank
Floor 4616.00
4624.00
RECHARGE
TRENCH
Floor 4609.00
4612.00
4619.00
SURGE BASIN
Cell 2, storm only
Floor 4613.00
Gravity overflow
Storm flow above 0.675 MGD spills over the passive weir, crest 4629.20, and runs by gravity to Cell 2
Off-specification effluent
1.5
1.0
3.2
2.5
1.5
0.5
DROPS BETWEEN WATER SURFACES
From
To
From el
To el
Drop, ft
Standard, ft
Influent channel ahead of screen
Headworks outlet channel
4630.50
4629.00
1.50
1.5
Headworks outlet channel
SBR high water
4629.00
4628.00
1.00
1.0
SBR low water
Decant equalization high water
4622.90
4619.74
3.16
2.5
EQ low water
Filter inlet
4615.25
4628.50
lift 13.25
pumped
Filter inlet
Filter outlet
4628.50
4626.00
2.50
2.5
Filter outlet
UV outlet
4626.00
4624.50
1.50
1.5
UV outlet
Reclaimed water wet well
4624.50
4624.00
0.50
0.5
Wet well
Recharge trench
4624.00
4612.00
12.00
none set
NOTES
1. SBR levels are the design decant, 4628.00 to 4622.90. With all three basins in service a 0.90 MGD batch fills to 4627.36.
2. EQ high water is one full design batch (84,375 gal, one SBR out) held in both tanks with the filters stopped. After a 0.90 MGD batch with three basins
it is 4619.24.
3. If every SBR valve is shut at the 1.56 MGD peak hour, all flow goes over the weir and the influent channel rises to 4631.02, still 3.0 ft under the pump
limit.
4. The wet well stays at its present level, 4624.0 (limit 4624.5), so old and new plants can share it during the changeover.
5. Basin D, the digester, is off this line. Its water must not rise above 4624.00; the record level was 4626.50.
6. Cell 2 has 2.0 ft of freeboard at 4619.00.
7. Losses are the standard's allowances. Replace with calculated losses in detail design.
0
1
2
3
4
FT VERT.
```

## 26-0417\_Process\_Calculations\_RevA.xlsx

[Open the file](output/26-0417_Process_Calculations_RevA.xlsx) · Excel workbook, 1.2 MB

**Sheet: Summary**

| Cobre Wells WWTP: results and checks |   |   |   |   |   |
|---|---|---|---|---|---|
| Every value on this sheet is a live link. Blue on cream = input; black = formula. Change inputs on the Inputs sheet only. |   |   |   |   |   |
| Check | Result | Limit | Unit | Pass | Where it comes from |
| Winter maximum month |   |   |   |   |   |
| Aerobic SRT over minimum | 1.5077 | 1.5 | x | OK | Process; Std 5.1 |
| Effluent ammonia-N | 0.0412 | 1 | mg/L | OK | Sim\_winter; Std 2.4 |
| Effluent total N | 8.0854 | 9 | mg/L | OK | Process; Std 2.4 |
| Blanket clearance at design low water | 3.2374 | 3 | ft | OK | Process; Std 6.3 |
| Effluent TSS (assumed filter performance) | 5 | 27 | mg/L | OK | Inputs |
| Monsoon maximum month |   |   |   |   |   |
| Aerobic SRT over minimum | 5.7211 | 1.5 | x | OK | Process |
| Effluent ammonia-N | 0 | 1 | mg/L | OK | Sim\_monsoon |
| Effluent total N | 6.5282 | 9 | mg/L | OK | Process |
| Blanket clearance at design low water | 4.2472 | 3 | ft | OK | Process |
| One basin out |   |   |   |   |   |
| Clearance at 0.675 MGD through two basins | 3.2374 | 3 | ft | OK | SBR\_hydraulics; Std 6.5 |
| High water at 0.675 MGD | 4627.91 | 4628 | ft | OK | SBR\_hydraulics |
| Winter: ammonia-N | 0.9458 | 1 | mg/L | OK | Sim\_1out\_W. Thin margin |
| Winter: total N, with supplemental carbon | 8.2825 | 9 | mg/L | OK | Sim\_1out\_W; carbon on Inputs |
| Monsoon: ammonia-N | 0 | 1 | mg/L | OK | Sim\_1out\_M |
| Monsoon: total N, no carbon | 7.7707 | 9 | mg/L | OK | Sim\_1out\_M |
| Storm |   |   |   |   |   |
| Clearance on maximum day, three basins | 3.2374 | 3 | ft | OK | SBR\_hydraulics; Std 6.4 |
| Surge volume needed against Cell 2 | 281814 | 301076 | gal | OK | Storm; Std 9.4 |
| Hours to empty Cell 2 | 47 | 72 | h | OK | Storm |
| Storm day ammonia-N | 0 | 1 | mg/L | OK | Sim\_storm |
| Storm day total N | 8.4994 | 9 | mg/L | OK | Sim\_storm |
| Downstream units |   |   |   |   |   |
| EQ volume against one full batch | 96823.1 | 84375 | gal | OK | EQ\_filter\_UV; Std 9.2 |
| Drop, SBR low water to EQ high water | 3.1621 | 2.5 | ft | OK | EQ\_filter\_UV; Std 13.1 |
| Filter loading, one unit out, maximum day | 4.4643 | 5 | gpm/sq ft | OK | EQ\_filter\_UV; Std 10.1 |
| EQ pumps, two running, against maximum day | 630 | 625 | gpm | OK | EQ\_filter\_UV |
| Firm blower air, worst season | 2300 | 2194.53 | scfm | OK | Aeration; Std 7.3 |
| Alkalinity storage | 1000 | 474.254 | gal | OK | Alkalinity; Std 8.1 |
| Thickened feed solids | 3 | 3.5 | percent | OK | Inputs; Std 12.1 |
| Influent channel against pump reach | 4631.02 | 4634 | ft | OK | Profile, peak hour with basins shut |
| Wet well level against wall limit | 4624 | 4624.5 | ft | OK | Profile; S-01 |
| Nitrogen balance closes | 0 | 0.01 |   | OK | Balance |
| Solids balance closes | 0 | 0.01 |   | OK | Balance |
| Cycle simulations settled (largest drift) | 0 | 0.1 | mg/L | OK | Sim sheets |
| Not met by design, and reported as such |   |   |   |   |   |
| Aerobic SRT factor with one basin out in winter falls below 1.0, so ammonia stays under 1.0 mg/L only because each batch is aerated to completion. Plan basin outages between April and November. |   |   |   |   |   |
| Class B by time and temperature is available in five months of twelve (Sludge sheet). Winter sludge goes to landfill. |   |   |   |   |   |

**Sheet: Inputs**

| Inputs, each with its source |   |   |   |
|---|---|---|---|
| Types: Given = project file; Std = GCC-STD-WW-07 Rev 4; Text = textbook constant; Assumed = designer choice, to be confirmed or revisited in detail design. |   |   |   |
| Input | Value | Unit | Source |
| Flows (TM-01 Rev 1, section 4) |   |   |   |
| Annual average flow | 0.39 | MGD | Given: TM-01 s.4 |
| Winter maximum month flow | 0.42 | MGD | Given: TM-01 s.4 |
| Monsoon maximum month flow | 0.46 | MGD | Given: TM-01 s.4 |
| Maximum day flow (10-year storm) | 0.9 | MGD | Given: TM-01 s.4 |
| Peak hour flow | 1.56 | MGD | Given: TM-01 s.4 (1.564 in the storm file) |
| In-plant recycle | 0.05 | fraction | Std 2.3. Applied at maximum month only |
| Share of maximum day to pass with one basin out | 0.75 | fraction | Std 6.5 |
| Maximum-day load factor on BOD5 and TKN | 1.4 | x | Given: TM-01 s.5 |
| Raw sewage, winter maximum month (TM-01 s.5) |   |   |   |
| BOD5, winter | 270 | mg/L | Given: TM-01 s.5 |
| Biodegradable COD, winter | 432 | mg/L | Given: TM-01 s.5 |
| TSS, winter | 270 | mg/L | Given: TM-01 s.5 |
| VSS, winter | 220 | mg/L | Given: TM-01 s.5 |
| Nonbiodegradable VSS, winter | 62 | mg/L | Given: TM-01 s.5 |
| Inert (mineral) TSS, winter | 50 | mg/L | Given: TM-01 s.5 |
| TKN as N, winter | 56 | mg/L | Given: TM-01 s.5 |
| Soluble nonbiodegradable organic N, winter | 1.5 | mg/L | Given: TM-01 s.5 |
| Raw sewage, monsoon maximum month (TM-01 s.5) |   |   |   |
| BOD5, monsoon | 248 | mg/L | Given: TM-01 s.5 |
| Biodegradable COD, monsoon | 397 | mg/L | Given: TM-01 s.5 |
| TSS, monsoon | 250 | mg/L | Given: TM-01 s.5 |
| VSS, monsoon | 204 | mg/L | Given: TM-01 s.5 |
| Nonbiodegradable VSS, monsoon | 57 | mg/L | Given: TM-01 s.5 |
| Inert (mineral) TSS, monsoon | 46 | mg/L | Given: TM-01 s.5 |
| TKN as N, monsoon | 51.5 | mg/L | Given: TM-01 s.5 |
| Soluble nonbiodegradable organic N, monsoon | 1.5 | mg/L | Given: TM-01 s.5 |
| Effluent targets |   |   |   |
| Total nitrogen permit limit | 10 | mg/L | Given: permit memo 6 July 2026, five-sample rolling geometric mean |
| BOD5 and TSS permit limit (monthly) | 30 | mg/L | Given: permit memo |
| Design share of limit | 0.9 | fraction | Std 2.4 |
| Design effluent ammonia-N | 1 | mg/L | Std 2.4 |
| SBR decant TSS | 15 | mg/L | Assumed: typical SBR decant with 3 ft clearance |
| Filtered effluent TSS | 5 | mg/L | Assumed: cloth media; Class A+ turbidity (2 NTU average) will normally need less |
| Filtered effluent BOD5 | 5 | mg/L | Assumed: typical for nitrifying SBR plus filter |
| Existing structures (record drawings RD-1, RD-2 and memo S-01) |   |   |   |
| Basin length | 75 | ft | Given: RD-1 |
| Basin width | 30 | ft | Given: RD-1 |
| Basin floor elevation | 4612 | ft | Given: RD-1 |
| Basins A, B, C highest water | 4628 | ft | Given: S-01 |
| Basin top of wall | 4630 | ft | Given: RD-1 |
| Basin D highest water | 4624 | ft | Given: S-01. Cold joint at 4624.5; steady level only. Record operating level was 4626.5 |
| Clarifier diameter | 40 | ft | Given: RD-1 |
| Clarifier floor elevation | 4613.25 | ft | Given: RD-1 |
| Clarifier highest water | 4626 | ft | Given: S-01 |
| Contact tank plan area (40 x 10) | 400 | sq ft | Given: RD-1 |
| Contact tank floor | 4616 | ft | Given: RD-1 |
| Contact tank highest water | 4624.5 | ft | Given: S-01 |
| Cell 2 berm top | 4621 | ft | Given: RD-1 |
| Cell 2 floor | 4613 | ft | Given: RD-1 |
| Cell 2 length at berm top | 140 | ft | Given: RD-1 |
| Cell 2 width at berm top | 90 | ft | Given: RD-1 |
| Cell 2 side slope, H:1V | 3 |   | Given: RD-1 |
| Cell 2 freeboard | 2 | ft | Std 9.4 and S-01 |
| Highest water the influent pumps can reach | 4634 | ft | Given: kickoff notes |
| SBR cycle, normal operation |   |   |   |
| SBR basins in service | 3 | basins | Design: A, B and C |

… (109 more rows in the original file)

**Sheet: Log\_stats**

| What the operating log says |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Monthly means from Log\_data and Lab\_data. Design temperature, SVI and alkalinity come from here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Flow MGD | Raw sewage C | Mixed liquor C | DO mg/L | MLSS mg/L | SVI mL/g | Basin D C | WAS gal/d | Inf alk mg/L | Eff NH3-N | Eff NO3-N | Eff alk mg/L | Eff pH | Inf TKN mg/L | Inf BOD5 mg/L |
| 2024-07-01 | 0.3604 | 26.8323 | 26.2032 | 1.429 | 2788.57 | 107.429 | 25.7968 | 4416.13 | 189.6 | 1.3 | 18.12 | 17.2 | 6.3 | 49.2 | 251.2 |
| 2024-08-01 | 0.3907 | 26.2613 | 25.9226 | 1.5194 | 2819.23 | 113.615 | 25.5484 | 4345.16 | 189.5 | 1.025 | 17.25 | 17.5 | 6.275 | 48.75 | 249.25 |
| 2024-09-01 | 0.3296 | 24.55 | 23.31 | 1.65 | 2927.69 | 117.231 | 22.3333 | 4483.33 | 184.5 | 1.6 | 16.325 | 27 | 6.375 | 47.2 | 254.25 |
| 2024-10-01 | 0.3131 | 22.2613 | 19.4516 | 1.8194 | 3040 | 137.385 | 17.5387 | 4938.71 | 193.6 | 5.38 | 13.98 | 42 | 6.46 | 51.32 | 254 |
| 2024-11-01 | 0.3154 | 20.2 | 15.8333 | 2.1333 | 3166.15 | 155.769 | 13.0633 | 4973.33 | 193 | 8.275 | 12.175 | 54.5 | 6.55 | 51.35 | 271 |
| 2024-12-01 | 0.348 | 18.4645 | 12.9968 | 2.3194 | 3256.15 | 158.615 | 9.5323 | 5367.74 | 191 | 9.7 | 10.7 | 65.5 | 6.65 | 52.175 | 274.75 |
| 2025-01-01 | 0.3675 | 17.7935 | 12.5065 | 2.4161 | 3318.57 | 165.429 | 8.7774 | 5690.32 | 190.4 | 11.24 | 10.48 | 64.4 | 6.62 | 53.4 | 279.2 |
| 2025-02-01 | 0.3491 | 18.3571 | 13.4071 | 2.3821 | 3276.67 | 162.333 | 8.8571 | 5385.71 | 191 | 11.325 | 10.925 | 72 | 6.625 | 51.825 | 263.5 |
| 2025-03-01 | 0.3201 | 19.8548 | 15.5581 | 2.1581 | 3224.62 | 153.692 | 12.7323 | 4812.9 | 188.5 | 8.725 | 11.675 | 44 | 6.5 | 53.925 | 274.75 |
| 2025-04-01 | 0.3112 | 21.96 | 18.99 | 1.94 | 3046.15 | 148.231 | 16.95 | 5030 | 190.4 | 4.56 | 14.36 | 36 | 6.46 | 50.7 | 251.6 |
| 2025-05-01 | 0.305 | 24.3613 | 22.5419 | 1.6516 | 2916.92 | 123 | 21.3323 | 4454.84 | 186.5 | 1.7 | 15.325 | 20 | 6.3 | 49.175 | 248.75 |
| 2025-06-01 | 0.3132 | 26.0633 | 25.04 | 1.49 | 2813.08 | 117.615 | 24.38 | 4116.67 | 187.5 | 1.175 | 17.5 | 26.5 | 6.35 | 46.75 | 235.5 |
| 2025-07-01 | 0.3585 | 26.9032 | 26.129 | 1.3581 | 2853.85 | 105 | 25.7032 | 4377.42 | 188.4 | 1.16 | 18.36 | 18.8 | 6.28 | 48.44 | 243.8 |
| 2025-08-01 | 0.41 | 26.3226 | 26.071 | 1.5871 | 2816.92 | 111.231 | 25.7452 | 4190.32 | 192.5 | 1.3 | 17.325 | 24.5 | 6.35 | 48.575 | 241.5 |
| 2025-09-01 | 0.3281 | 24.5667 | 23.2 | 1.7033 | 2926.92 | 122.692 | 22.1533 | 4626.67 | 187.5 | 1.65 | 15.725 | 21.5 | 6.35 | 49.225 | 246.25 |
| 2025-10-01 | 0.31 | 22.4742 | 19.9032 | 1.9935 | 3106.43 | 136.857 | 18.1226 | 5064.52 | 188.4 | 4.72 | 14.8 | 31.2 | 6.44 | 51.54 | 255 |
| 2025-11-01 | 0.3156 | 20.2233 | 15.7933 | 2.0567 | 3160.83 | 150.167 | 12.9933 | 4913.33 | 187.5 | 8.425 | 12.9 | 43 | 6.525 | 52.55 | 260 |
| 2025-12-01 | 0.3544 | 18.4581 | 13.2065 | 2.4097 | 3232.14 | 157.929 | 10.2065 | 5658.06 | 190 | 9.88 | 12.72 | 50 | 6.56 | 54.04 | 270.2 |
| 2026-01-01 | 0.37 | 17.5097 | 12.0032 | 2.3323 | 3253.08 | 166.077 | 8.7129 | 5354.84 | 188 | 11.375 | 11.15 | 58.5 | 6.55 | 53.875 | 266.5 |
| 2026-02-01 | 0.3562 | 18.3393 | 12.9036 | 2.1286 | 3327.5 | 158.833 | 10.1464 | 5517.86 | 196.5 | 11.25 | 11.275 | 67.5 | 6.6 | 54.275 | 270.75 |
| 2026-03-01 | 0.3245 | 19.7258 | 15.5226 | 2.1097 | 3163.08 | 152.462 | 12.6581 | 5090.32 | 191 | 9 | 11.075 | 55.5 | 6.575 | 52.25 | 261 |
| 2026-04-01 | 0.3113 | 22.1567 | 19.34 | 1.91 | 3028.46 | 142.231 | 17.44 | 5116.67 | 193.2 | 4.94 | 13.92 | 41.2 | 6.52 | 50.82 | 253.4 |
| 2026-05-01 | 0.3049 | 24.3516 | 22.8548 | 1.629 | 2950 | 122.154 | 21.7452 | 4345.16 | 187 | 2.45 | 16.175 | 24 | 6.3 | 50.85 | 258.75 |
| 2026-06-01 | 0.3128 | 26.1033 | 24.81 | 1.4833 | 2860.77 | 111.769 | 24.0667 | 4446.67 | 191 | 1.525 | 17.475 | 27.5 | 6.35 | 49.275 | 253.25 |
| Design values taken from the log |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Winter design temperature | 12 | C | Lowest monthly mean mixed liquor temperature (January 2026), Std 2.2. Raw sewage that month was 17.5 C; the basins lose the difference. |   |   |   |   |   |   |   |   |   |   |   |   |
| Monsoon design temperature | 26.1 | C | Mean of July and August, both years |   |   |   |   |   |   |   |   |   |   |   |   |
| SVI, 90th percentile Dec to Feb | 176 | mL/g | 78 readings over two winters, rounded up |   |   |   |   |   |   |   |   |   |   |   |   |
| Design SVI | 176 | mL/g | Larger of the log value and 150, Std 5.3 |   |   |   |   |   |   |   |   |   |   |   |   |
| Raw alkalinity, winter | 191.15 | mg/L | MH-1, upstream of the soda ash. Dec to Feb |   |   |   |   |   |   |   |   |   |   |   |   |
| Raw alkalinity, monsoon | 190 | mg/L | Jul and Aug |   |   |   |   |   |   |   |   |   |   |   |   |
| Effluent ammonia-N, winter today | 10.795 | mg/L | Existing plant does not finish nitrifying in winter |   |   |   |   |   |   |   |   |   |   |   |   |
| Effluent nitrate-N, winter today | 11.2083 | mg/L |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Effluent alkalinity, winter today | 62.9833 | mg/L |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Effluent ammonia-N, monsoon today | 1.1963 | mg/L |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Effluent nitrate-N, monsoon today | 17.7638 | mg/L |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Effluent alkalinity, monsoon today | 19.5 | mg/L |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Process**

| Biological process: winter, monsoon, one basin out, storm day |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Mass balances in lb/d use 8.34 x MGD x mg/L. Columns are conditions; all rows are live. |   |   |   |   |   |   |   |
| Item | Winter max month | Monsoon max month | One basin out, winter | One basin out, monsoon | Storm day, 3 basins | Unit | Basis |
| Condition |   |   |   |   |   |   |   |
| Raw flow | 0.42 | 0.46 | 0.42 | 0.46 | 0.9 | MGD | TM-01 |
| Basins in service | 3 | 3 | 2 | 2 | 3 |   |   |
| Biodegradable COD | 432 | 397 | 432 | 397 |   | mg/L | TM-01 |
| Nonbiodegradable VSS | 62 | 57 | 62 | 57 |   | mg/L | TM-01 |
| Inert TSS | 50 | 46 | 50 | 46 |   | mg/L | TM-01 |
| TKN | 56 | 51.5 | 56 | 51.5 | 36.8511 | mg/L | TM-01. Storm day: 1.4 x monsoon load spread through 0.90 MGD |
| BOD5 | 270 | 248 | 270 | 248 | 177.458 | mg/L | as above |
| Mixed liquor temperature | 12 | 26.1 | 12 | 26.1 | 26.1 | C | Log\_stats: mixed liquor, not raw sewage |
| Sludge being pressed and filtrate returned? (1 = yes) | 1 | 0 | 0 | 0 |   |   | Winter sludge goes to the press. Pressing pauses while a basin is out; warm-month sludge leaves as liquid |
| Nitrification SRT (Std 5.1) |   |   |   |   |   |   |   |
| AOB growth rate at temperature | 0.516 | 1.3754 | 0.516 | 1.3754 | 1.3754 | 1/d |   |
| AOB decay at temperature | 0.1352 | 0.2024 | 0.1352 | 0.2024 | 0.2024 | 1/d |   |
| Net growth at 1.0 mg/L ammonia and DO 2.0 | 0.14 | 0.5312 | 0.14 | 0.5312 |   | 1/d | Monod, M&amp;E 5th ed. |
| Minimum aerobic SRT | 7.1441 | 1.8827 | 7.1441 | 1.8827 |   | d |   |
| Aerated share of cycle | 0.4583 | 0.4583 | 0.4583 | 0.4583 | 0.4583 |   | 165 min of each 360 |
| Total SRT | 23.5 | 23.5 | 14.5 | 14.5 | 23.5 | d | Inputs |
| Aerobic SRT provided | 10.7708 | 10.7708 | 6.6458 | 6.6458 |   | d |   |
| Safety factor on minimum aerobic SRT | 1.5077 | 5.7211 | 0.9303 | 3.53 |   | x | 1.5 needed with all basins in service. With one out the factor is spent, and the cycle simulation shows ammonia directly |
| Sludge production (Std 5.2), per unit of raw flow |   |   |   |   |   |   |   |
| Heterotroph decay at temperature | 0.0877 | 0.1524 | 0.0877 | 0.1524 |   | 1/d |   |
| Heterotrophs | 63.5181 | 38.9876 | 85.5859 | 55.6489 |   | mg/L VSS | Y S/(1+b SRT); all biodegradable COD taken as used |
| Cell debris | 19.6323 | 20.9494 | 16.3221 | 18.4502 |   | mg/L VSS |   |
| Nitrifiers (first pass) | 3.6471 | 2.5913 | 4.7187 | 3.5138 |   | mg/L VSS | Nitrified N taken as 0.8 TKN for this small term |
| Net production, volatile | 521.208 | 458.558 | 590.666 | 516.429 |   | lb VSS/d |   |
| Net production, total solids | 750.001 | 677.365 | 831.716 | 745.448 |   | lb TSS/d | Includes mineral solids |
| Check: yield | 0.793 | 0.7119 | 0.8794 | 0.7835 |   | lb TSS/lb BOD5 | Net-yield charts without primary settling: about 0.7 to 0.9 |
| Press capture in effect | 0.95 | 1 | 1 | 1 |   |   |   |
| Volatile solids destroyed in digestion | 0.3 | 0.35 | 0.3 | 0.35 |   | fraction |   |
| Effluent solids | 17.514 | 19.182 | 17.514 | 19.182 |   | lb/d |   |
| Waste sludge pumped from SBRs | 802.811 | 692.824 | 857.055 | 764.49 |   | lb TSS/d | Solved with thickener and press returns included |
| Volatile solids destroyed | 159.004 | 155.95 | 173.468 | 176.099 |   | lb/d |   |
| Solids returned in press filtrate | 30.1833 | 0 | 0 | 0 |   | lb/d |   |
| Digested sludge | 603.667 | 502.233 | 640.734 | 550.167 |   | lb TSS/d |   |
| Inventory and blanket (Std 6.3) |   |   |   |   |   |   |   |
| Sludge held in the SBRs | 18334.3 | 15918.1 | 12059.9 | 10809 |   | lb TSS |   |
| MLSS at high water 4628.0 | 2721.09 | 2362.49 | 2684.81 | 2406.33 |   | mg/L |   |
| Share that is volatile | 0.6949 | 0.677 | 0.7102 | 0.6928 |   |   |   |
| Settled blanket depth | 7.6626 | 6.6528 | 7.5604 | 6.7762 |   | ft | 16 ft x MLSS x SVI x 10^-6. Depends on sludge mass only, so it is the same at any fill level |
| Clearance to low water 4622.9 | 3.2374 | 4.2472 | 3.3396 | 4.1238 |   | ft | 3.0 ft needed |
| Highest MLSS that keeps 3.0 ft | 2805.4 | 2805.4 | 2805.4 | 2805.4 |   | mg/L | Operating ceiling at high water |
| Nitrogen |   |   |   |   |   |   |   |
| Nitrogen taken into sludge | 36.4841 | 28.786 | 44.8191 | 35.7305 |   | lb N/d | No credit for N held in inert VSS |
| Nitrogen released in digestion and returned by the press | 16.6892 | 0 | 0 | 0 |   | lb N/d | Soluble share that leaves in filtrate, not in cake water |
| Nitrogen nitrified | 167.605 | 159.198 | 142.581 | 152.253 | 217.539 | lb N/d |   |
| Flow through the SBRs | 0.441 | 0.483 | 0.441 | 0.483 | 0.9 | MGD | Recycle at maximum month only |
| Nitrifiable N in SBR feed | 45.5703 | 39.5206 | 38.7665 | 37.7966 | 28.982 | mg/L |   |
| AOB held, each basin | 59.3626 | 41.8661 | 63.8106 | 52.734 | 41.8661 | lb VSS | Half-rate decay when unaerated. Storm day keeps the monsoon inventory |
| Heterotrophs held, each basin | 1742.85 | 1171.65 | 2173.48 | 1547.81 | 1171.65 | lb VSS |   |
| Fill time | 2 | 2 | 3 | 3 | 2 | h | One basin is always filling |
| F/M during fill | 0.5427 | 0.812 | 0.4351 | 0.6147 | 1.1369 | lb BOD5/lb.d | All flow enters one basin |
| Specific denitrification rate in fill | 0.1147 | 0.2204 | 0.085 | 0.1819 | 0.2668 | g N/g.d | M&amp;E 5th ed. |
| Endogenous rate after fill | 0.0326 | 0.0468 | 0.0326 | 0.0468 | 0.0468 | g N/g.d |   |
| Effluent ammonia-N, end of cycle | 0.0412 | 0 | 0.9458 | 0 | 0 | mg/L | Cycle simulation sheets |
| Effluent nitrate-N, end of cycle | 5.3422 | 3.8157 | 5.5131 | 5.031 | 5.7869 | mg/L | Cycle simulation sheets |
| Particulate N in filtered effluent | 0.2432 | 0.2125 | 0.2694 | 0.2397 | 0.2125 | mg/L |   |
| Effluent total N, carrying ammonia at 1.0 | 8.0854 | 6.5282 | 8.2825 | 7.7707 | 8.4994 | mg/L | Design ceiling 9.0 (Std 2.4) |

**Sheet: SBR\_hydraulics**

| SBR volumes, levels and firm capacity |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Batch = flow / (basins x cycles). Design batch is the largest of maximum month, maximum day and the Std 6.5 case. |   |   |   |   |   |   |   |   |   |   |   |
| Item | Winter max month | Monsoon max month | Max day, 3 basins (6.4) | 75% max day, 2 basins (6.5) | Winter max month, 2 basins | Unit | Basis |   |   |   |   |
| Batch and levels |   |   |   |   |   |   |   |   |   |   |   |
| Flow to basins | 0.441 | 0.483 | 0.9 | 0.675 | 0.441 | MGD | Recycle added at maximum month only (Std 2.3) |   |   |   |   |
| Basins in service | 3 | 3 | 3 | 2 | 2 |   |   |   |   |   |   |
| Batch | 36750 | 40250 | 75000 | 84375 | 55125 | gal |   |   |   |   |   |
| Depth of fill and decant | 2.1834 | 2.3914 | 4.456 | 5.013 | 3.2752 | ft | Area 2,250 sq ft |   |   |   |   |
| Low water level used | 4624.5 | 4624.5 | 4622.9 | 4622.9 | 4622.9 | ft | Decanter stop: normal 4624.5, storm or basin out 4622.9 |   |   |   |   |
| High water level reached | 4626.68 | 4626.89 | 4627.36 | 4627.91 | 4626.18 | ft | Limit 4628.0 (S-01 and 2.0 ft freeboard) |   |   |   |   |
| Freeboard | 3.3166 | 3.1086 | 2.644 | 2.087 | 3.8248 | ft | 2.0 ft needed (Std 6.6) |   |   |   |   |
| Settled blanket depth, winter MLSS | 7.6626 | 7.6626 | 7.6626 | 7.6626 | 7.5604 | ft | Winter inventory used in every case |   |   |   |   |
| Clearance at end of decant | 4.8374 | 4.8374 | 3.2374 | 3.2374 | 3.3396 | ft | 3.0 ft needed (Std 6.3) |   |   |   |   |
| Pass | OK | OK | OK | OK | OK |   |   |   |   |   |   |
| Fill time | 2 | 2 | 2 | 3 | 3 | h |   |   |   |   |   |
| Decant rate | 816.667 | 894.444 | 1666.67 | 1875 | 1225 | gpm | Batch in 45 min |   |   |   |   |
| Firm capacity and decant piping |   |   |   |   |   |   |   |   |   |   |   |
| Firm hydraulic capacity, two basins | 0.675 | MGD | Std 6.5. Used for the surge calculation |   |   |   |   |   |   |   |   |
| Most two basins could pass at 3.0 ft clearance | 0.7187 | MGD | Ceiling set by the blanket. Shows margin over 6.5 |   |   |   |   |   |   |   |   |
| Largest rate three basins accept, normal low water | 0.7069 | MGD | Above this the fill valve closes at 4628.0 and the weir spills until the decanter moves to 4622.9 |   |   |   |   |   |   |   |   |
| Design batch (largest case) | 84375 | gal | Governs equalization (Std 9.2) |   |   |   |   |   |   |   |   |
| Flow per decant pipe | 937.5 | gpm | Two 12 in pipes per basin, each through a 16 in core |   |   |   |   |   |   |   |   |
| Velocity | 2.6595 | ft/s |   |   |   |   |   |   |   |   |   |
| Friction and minor loss | 0.8306 | ft | Less than the 2.5 ft drop allowed by Std 13.1 |   |   |   |   |   |   |   |   |
| Which basins and how many cycles? Screening at winter maximum month |   |   |   |   |   |   |   |   |   |   |   |
| Option | Basins | Cycles/d | Aerated share | Total SRT, d | MLSS at 4628.0 | Blanket, ft | One out: decant depth ft / clearance ft / result | Decant ft | Clearance ft | All in: max month + recycle, decant ft | All in: clearance ft |
| A + B only (as pictured) | 2 | 4 | 0.4583 | 23.3807 | 4064.9 | 11.4467 | 10.0 / -5.5 / FAIL | 10.026 | -5.4728 | 3.2752 | 1.2781 |
| A + B only | 2 | 3 | 0.5055 | 21.1985 | 3756.02 | 10.577 | 13.4 / -7.9 / FAIL | 13.3681 | -7.945 | 4.3669 | 1.0561 |
| A + B only | 2 | 6 | 0.364 | 29.4424 | 4901.6 | 13.8029 | 6.7 / -4.5 / FAIL | 6.684 | -4.4869 | 2.1834 | 0.0136 |
| A + B + C | 3 | 3 | 0.5055 | 21.1985 | 2504.02 | 7.0513 | 6.7 / 2.3 / FAIL | 6.684 | 2.2647 | 2.9113 | 6.0374 |
| A + B + C (selected) | 3 | 4 | 0.4583 | 23.5 | 2721.09 | 7.6626 | 5.0 / 3.3 / OK | 5.013 | 3.3244 | 2.1834 | 6.154 |
| A + B + C | 3 | 5 | 0.4112 | 26.0638 | 2959.07 | 8.3327 | 4.0 / 3.7 / OK | 4.0104 | 3.6569 | 1.7468 | 5.9205 |
| A + B + C | 3 | 6 | 0.364 | 29.4424 | 3267.73 | 9.2019 | 3.3 / 3.5 / OK | 3.342 | 3.456 | 1.4556 | 5.3424 |
| Reading the table: negative clearance means the settled sludge would stand above the decanter. Two basins fail before any storm: sludge alone fills most of the depth. Three cycles a day makes each decant too deep. Five and six cycles pass on depth but spend more of the day settling, which raises … |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Alkalinity**

| Is alkalinity needed? Yes. |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Balance on raw flow. Checked first against two years of the existing plant. |   |   |   |   |   |   |
| Item | Winter max month | Monsoon max month | Check: log, winter | Check: log, monsoon | Unit | Basis |
| Balance |   |   |   |   |   |   |
| Raw alkalinity | 191.15 | 190 | 191.15 | 190 | mg/L CaCO3 | Log, MH-1. TM-01 left this to us |
| Nitrogen nitrified | 47.8488 | 41.4966 | 34.97 | 40.045 | mg/L N | New plant: Process sheet. Log check: TKN less ammonia, 1.5 soluble organic and about 6 into sludge |
| Effluent nitrate-N | 5.3422 | 3.8157 | 11.2083 | 17.7638 | mg/L N |   |
| Used by nitrification | 341.641 | 296.286 | 249.686 | 285.921 | mg/L CaCO3 | 7.14 per mg N |
| Returned by denitrification | 151.749 | 134.521 | 84.8291 | 79.5441 | mg/L CaCO3 | 3.57 per mg N |
| Soda ash added today | 0 | 0 | 30.5593 | 27.5758 | mg/L CaCO3 | Log: 2 bags a day. 50 lb bags assumed |
| Left over before any new chemical | 1.258 | 28.2349 | 56.8527 | 11.1985 | mg/L CaCO3 |   |
| Measured in effluent |   |   | 62.9833 | 19.5 | mg/L CaCO3 | The balance reproduces the log within about 10 mg/L, so the method is sound here |
| Dose |   |   |   |   |   |   |
| Residual to hold | 100 | 100 |   |   | mg/L CaCO3 |   |
| Alkalinity to add | 98.742 | 71.7651 |   |   | mg/L CaCO3 |   |
| Alkalinity to add | 345.873 | 275.32 |   |   | lb CaCO3/d |   |
| Magnesium hydroxide, dry | 237.127 | 188.756 |   |   | lb/d |   |
| Slurry | 31.6169 | 25.1675 |   |   | gal/d |   |
| 15-day storage | 474.254 | 377.512 |   |   | gal | Std 8.1 |
| Days held in selected tank | 31.6286 | 39.7338 |   |   | d | 1,000 gal tank, containment for 1,100 gal |
| For comparison: soda ash | 7.3356 | 5.8392 |   |   | 50 lb bags/d | The hand-feeding Roger wants to stop |
| For comparison: 25 percent caustic soda | 104.022 | 82.8029 |   |   | gal/d | Corrosive; storage over 3 times larger |
| Why magnesium hydroxide: it is not corrosive, cannot overshoot pH 9 by much if overfed, needs one small tank, and is fed by a pump on a timer. Caustic soda would do the same job but is the more dangerous product for a three-person crew. Slurry tank needs a mixer and frost protection. |   |   |   |   |   |   |

**Sheet: Aeration**

| Oxygen demand, air and blowers |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Std 7.3: firm capacity meets maximum-day oxygen demand with the greatest number of basins aerating at once. |   |   |   |   |   |   |   |   |   |
| Item | Winter | Monsoon | Unit | Basis | Hour | Basin A | Basin B | Basin C | At once |
|   |   |   |   |   | 0 | 0 | 1 | 1 | 2 |
| Oxygen demand |   |   |   |   | 0.0833 | 0 | 1 | 1 | 2 |
| Carbon demand | 1081.48 | 1182.42 | lb O2/d | bCOD less COD of sludge made | 0.1667 | 0 | 1 | 1 | 2 |
| Nitrification demand | 765.954 | 727.533 | lb O2/d |   | 0.25 | 0 | 0 | 1 | 1 |
| Credit for denitrification, maximum month | 425.832 | 413.438 | lb O2/d | Not credited on the maximum day | 0.3333 | 0 | 0 | 1 | 1 |
| Maximum month demand, net | 1421.6 | 1496.51 | lb O2/d |   | 0.4167 | 0 | 0 | 1 | 1 |
| Maximum day demand | 2586.41 | 2673.93 | lb O2/d | 1.4 x loads, no denitrification credit | 0.5 | 0 | 0 | 1 | 1 |
|   |   |   |   |   | 0.5833 | 0 | 0 | 1 | 1 |
| Air per aerating basin |   |   |   |   | 0.6667 | 0 | 0 | 1 | 1 |
| Aerated basin-hours per day, three basins | 33 | 33 | h/d |   | 0.75 | 1 | 0 | 1 | 2 |
| Field demand while aerating, each basin | 78.376 | 81.0281 | lb O2/h |   | 0.8333 | 1 | 0 | 1 | 2 |
| Average submergence | 12.45 | 12.45 | ft | Midway between 4622.9 and 4628.0 | 0.9167 | 1 | 0 | 1 | 2 |
| Clean-water transfer efficiency | 0.249 | 0.249 |   | 2 percent per ft | 1 | 1 | 0 | 1 | 2 |
| Site pressure | 12.4351 | 12.4351 | psia |   | 1.0833 | 1 | 0 | 1 | 2 |
| Pressure at diffuser over site pressure | 1.434 | 1.434 |   |   | 1.1667 | 1 | 0 | 1 | 2 |
| Oxygen left in off-gas | 16.6412 | 16.6412 | percent |   | 1.25 | 0 | 0 | 1 | 1 |
| Average saturation in tank | 10.1544 | 7.6393 | mg/L | M&amp;E 5th ed. mid-depth correction | 1.3333 | 0 | 0 | 1 | 1 |
| Field to standard ratio | 0.2957 | 0.2841 |   | alpha 0.50, F 0.85, beta 0.95, DO 2.0 | 1.4167 | 0 | 0 | 1 | 1 |
| Standard oxygen rate, each aerating basin | 265.024 | 285.241 | lb O2/h |   | 1.5 | 0 | 0 | 1 | 1 |
| Standard air, each aerating basin | 1019.5 | 1097.27 | scfm | Air 0.075 lb/cu ft, 23.2 percent oxygen | 1.5833 | 0 | 0 | 1 | 1 |
|   |   |   |   |   | 1.6667 | 0 | 0 | 1 | 1 |
| Basins aerating at once (5-minute steps through a 2-hour repeat) |   |   |   |   | 1.75 | 0 | 0 | 1 | 1 |
| Greatest number aerating together | 2 | 2 | basins | Grid at right; basins staggered 2 h | 1.8333 | 0 | 0 | 1 | 1 |
|   |   |   |   |   | 1.9167 | 0 | 0 | 1 | 1 |
| SBR blowers |   |   |   |   | 2 | 1 | 0 | 1 | 2 |
| Firm air needed | 2038.99 | 2194.53 | scfm |   | 2.0833 | 1 | 0 | 1 | 2 |
| Firm air provided | 2300 | 2300 | scfm | Two of three blowers running | 2.1667 | 1 | 0 | 1 | 2 |
| Inlet volume per blower at 112 F | 1508.81 | 1508.81 | icfm | Site pressure less 0.3 psi filter loss; dry air | 2.25 | 1 | 0 | 0 | 1 |
| Discharge pressure at high water | 7.8025 | 7.8025 | psig |   | 2.3333 | 1 | 0 | 0 | 1 |
| Motor power drawn, each | 70.6852 | 70.6852 | hp | Adiabatic compression. Motor selected: 75 hp | 2.4167 | 1 | 0 | 0 | 1 |
| Average air, maximum month | 770.495 | 844.394 | scfm | Averaged over the day | 2.5 | 1 | 0 | 0 | 1 |
|   |   |   |   |   | 2.5833 | 1 | 0 | 0 | 1 |
| One basin out, maximum month |   |   |   |   | 2.6667 | 1 | 0 | 0 | 1 |
| Air per aerating basin | 840.539 | 921.157 | scfm | One blower per aerating basin covers it | 2.75 | 1 | 1 | 0 | 2 |
|   |   |   |   |   | 2.8333 | 1 | 1 | 0 | 2 |
| Mixing (Std 7.4) |   |   |   |   | 2.9167 | 1 | 1 | 0 | 2 |
| Mixer power per basin, 0.2 hp/1,000 cu ft | 7.2 | 7.2 | hp | Two 5 hp submersible mixers per basin selected | 3 | 1 | 1 | 0 | 2 |
|   |   |   |   |   | 3.0833 | 1 | 1 | 0 | 2 |
|   |   |   |   |   | 3.1667 | 1 | 1 | 0 | 2 |
|   |   |   |   |   | 3.25 | 1 | 0 | 0 | 1 |
|   |   |   |   |   | 3.3333 | 1 | 0 | 0 | 1 |
|   |   |   |   |   | 3.4167 | 1 | 0 | 0 | 1 |
|   |   |   |   |   | 3.5 | 1 | 0 | 0 | 1 |
|   |   |   |   |   | 3.5833 | 1 | 0 | 0 | 1 |
|   |   |   |   |   | 3.6667 | 1 | 0 | 0 | 1 |
|   |   |   |   |   | 3.75 | 1 | 0 | 0 | 1 |
|   |   |   |   |   | 3.8333 | 1 | 0 | 0 | 1 |
|   |   |   |   |   | 3.9167 | 1 | 0 | 0 | 1 |
|   |   |   |   |   | 4 | 1 | 1 | 0 | 2 |
|   |   |   |   |   | 4.0833 | 1 | 1 | 0 | 2 |
|   |   |   |   |   | 4.1667 | 1 | 1 | 0 | 2 |
|   |   |   |   |   | 4.25 | 0 | 1 | 0 | 1 |
|   |   |   |   |   | 4.3333 | 0 | 1 | 0 | 1 |
|   |   |   |   |   | 4.4167 | 0 | 1 | 0 | 1 |
|   |   |   |   |   | 4.5 | 0 | 1 | 0 | 1 |
|   |   |   |   |   | 4.5833 | 0 | 1 | 0 | 1 |
|   |   |   |   |   | 4.6667 | 0 | 1 | 0 | 1 |

… (15 more rows in the original file)

**Sheet: EQ\_filter\_UV**

| Decant equalization, filters, UV, pumps |   |   |   |
|---|---|---|---|
| Item | Value | Unit | Basis |
| Decant equalization (Std 9.2, 9.3) |   |   |   |
| Volume required: one full design batch, no pump-out credit | 84375 | gal | Largest of maximum month, maximum day and 6.5 |
| Area of one clarifier | 1256.64 | sq ft |   |
| Bottom working level | 4615.25 | ft | 2.0 ft above floor |
| Highest level the decant can reach by gravity | 4620.4 | ft | Low water 4622.9 less 2.5 ft |
| Usable volume, one clarifier | 48411.5 | gal | Not enough alone: this is why Clarifier 2 cannot be the thickener |
| Usable volume provided, both clarifiers | 96823.1 | gal | Clarifiers joined by a pipe at low level |
| Level at the end of the design batch | 4619.74 | ft | EQ high water, used on the hydraulic profile |
| Actual drop, SBR low water to EQ high water | 3.1621 | ft | 2.5 ft needed |
| Level after a maximum-day batch | 4619.24 | ft |   |
| One clarifier out: largest max-month batch as share of its volume | 0.8314 |   | One tank can be cleaned in ordinary weather |
| Filters (Std 10.1) |   |   |   |
| Maximum-day flow | 625 | gpm | Steady rate from EQ |
| Loading with one unit out | 4.4643 | gpm/sq ft | 5.0 at most |
| Loading, monsoon maximum month, both units | 1.1979 | gpm/sq ft |   |
| Ultraviolet light (Std 11.1) |   |   |   |
| Trains | 2 |   | One duty, one standby |
| Flow per train | 625 | gpm | Each train carries the full maximum day at design dose with the other off |
| Dose | 100 | mJ/sq cm | End-of-lamp-life, fouled, validated |
| Transmittance | 55 | percent | Collect site data before detail design |
| Pumps |   |   |   |
| EQ transfer pumps, two of three running | 630 | gpm | Carries maximum day |
| Static lift | 13.25 | ft | EQ bottom 4615.25 to filter inlet 4628.50 |
| One pump at winter maximum month: share used | 0.9259 |   | One pump runs in ordinary weather |
| Reclaimed water wet well, working volume | 17953.2 | gal | Contact tank, 4618.0 to 4624.0 |
| Standby power (Std 3.2), running load |   |   |   |
| Screen, grit and washers | 8 | kW | Assumed |
| One SBR blower (half of aeration) | 52.7311 | kW | Aeration sheet |
| Decanters and fill valves | 5 | kW | Assumed |
| EQ transfer pumps, two | 8 | kW | Assumed |
| Filters | 5 | kW | Assumed |
| UV, one train | 25 | kW | Assumed |
| Reclaimed pumps, one | 20 | kW | Assumed |
| Surge return pump, one | 5 | kW | Assumed |
| Controls, lighting, cooling | 25 | kW | Assumed |
| Total | 153.731 | kW | Generator selected: 200 kW, starts within 15 s |

**Sheet: Storm**

| Ten-year storm: surge volume and emptying |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Hourly inflow from CW\_design\_storm\_hydrograph.csv. Hours 97 to 168 repeat day 4 to show the basin emptying. |   |   |   |   |   |   |   |   |
| Item | Value | Unit | Basis |   |   |   |   |   |
| Rate treated before the weir spills (firm capacity) | 0.675 | MGD | Std 6.5 and 9.4(a): two basins |   |   |   |   |   |
| Highest 24 hours of the storm | 0.9 | MGD | TM-01 gives 0.90 |   |   |   |   |   |
| Storm flow above firm capacity | 258250 | gal | Std 9.4(a), no credit for return pumping |   |   |   |   |   |
| 8 hours of maximum-month flow | 153333 | gal | Std 9.4(b) |   |   |   |   |   |
| Rain falling on Cell 2 | 23563.6 | gal | Allowance |   |   |   |   |   |
| Required volume | 281814 | gal |   |   |   |   |   |   |
| Cell 2 highest water | 4619 | ft | 2.0 ft freeboard |   |   |   |   |   |
| Cell 2 bottom length / width below, ft | 92 | ft | length |   |   |   |   |   |
| Bottom width | 42 | ft |   |   |   |   |   |   |
| Cell 2 volume to highest water | 301076 | gal | Prismoidal formula, 3:1 slopes |   |   |   |   |   |
| Spare | 19262.3 | gal |   |   |   |   |   |   |
| Share of Cell 2 used | 0.936 |   |   |   |   |   |   |   |
| Largest volume in Cell 2 hour by hour (with return pumping) | 247917 | gal |   |   |   |   |   |   |
| Last hour with spill in the main storm | 58 | hour |   |   |   |   |   |   |
| Hour Cell 2 is empty | 105 | hour | Return only when inflow leaves room under firm capacity |   |   |   |   |   |
| Hours to empty after the storm | 47 | h | 72 allowed |   |   |   |   |   |
| With all three basins in service: volume above 0.90 MGD | 133917 | gal | Information only: fill valves opened to 0.90 MGD, decanters at 4622.9 |   |   |   |   |   |
| If only A and B were SBRs: volume above what one basin could pass | 1,025,395.83 | gal | One basin, 4 cycles, decant to 5.0 ft: 0.3375 MGD, even ignoring the blanket. Will not fit in Cell 2 |   |   |   |   |   |
| Hour ending | Day | Inflow, MGD | Over weir, gal | Return, gal | In Cell 2, gal | Above 0.90 MGD, gal | Above 1-basin 0.3375, gal | 24-h mean, MGD |
| 1 | 1 | 0.286 | 0 | 0 | 0 | 0 | 0 |   |
| 2 | 1 | 0.225 | 0 | 0 | 0 | 0 | 0 |   |
| 3 | 1 | 0.187 | 0 | 0 | 0 | 0 | 0 |   |
| 4 | 1 | 0.179 | 0 | 0 | 0 | 0 | 0 |   |
| 5 | 1 | 0.212 | 0 | 0 | 0 | 0 | 0 |   |
| 6 | 1 | 0.388 | 0 | 0 | 0 | 0 | 2104.17 |   |
| 7 | 1 | 0.632 | 0 | 0 | 0 | 0 | 12270.8 |   |
| 8 | 1 | 0.682 | 291.667 | 0 | 291.667 | 0 | 14354.2 |   |
| 9 | 1 | 0.625 | 0 | 291.667 | 0 | 0 | 11979.2 |   |
| 10 | 1 | 0.543 | 0 | 0 | 0 | 0 | 8562.5 |   |
| 11 | 1 | 0.5 | 0 | 0 | 0 | 0 | 6770.83 |   |
| 12 | 1 | 0.493 | 0 | 0 | 0 | 0 | 6479.17 |   |
| 13 | 1 | 0.482 | 0 | 0 | 0 | 0 | 6020.83 |   |
| 14 | 1 | 0.455 | 0 | 0 | 0 | 0 | 4895.83 |   |
| 15 | 1 | 0.436 | 0 | 0 | 0 | 0 | 4104.17 |   |
| 16 | 1 | 0.459 | 0 | 0 | 0 | 0 | 5062.5 |   |
| 17 | 1 | 0.496 | 0 | 0 | 0 | 0 | 6604.17 |   |
| 18 | 1 | 0.565 | 0 | 0 | 0 | 0 | 9479.17 |   |
| 19 | 1 | 0.635 | 0 | 0 | 0 | 0 | 12395.8 |   |
| 20 | 1 | 0.642 | 0 | 0 | 0 | 0 | 12687.5 |   |
| 21 | 1 | 0.599 | 0 | 0 | 0 | 0 | 10895.8 |   |
| 22 | 1 | 0.52 | 0 | 0 | 0 | 0 | 7604.17 |   |
| 23 | 1 | 0.429 | 0 | 0 | 0 | 0 | 3812.5 |   |
| 24 | 1 | 0.357 | 0 | 0 | 0 | 0 | 812.5 | 0.4595 |
| 25 | 2 | 0.292 | 0 | 0 | 0 | 0 | 0 | 0.4597 |
| 26 | 2 | 0.226 | 0 | 0 | 0 | 0 | 0 | 0.4597 |
| 27 | 2 | 0.186 | 0 | 0 | 0 | 0 | 0 | 0.4597 |
| 28 | 2 | 0.177 | 0 | 0 | 0 | 0 | 0 | 0.4596 |
| 29 | 2 | 0.22 | 0 | 0 | 0 | 0 | 0 | 0.46 |
| 30 | 2 | 0.382 | 0 | 0 | 0 | 0 | 1854.17 | 0.4597 |
| 31 | 2 | 0.631 | 0 | 0 | 0 | 0 | 12229.2 | 0.4597 |
| 32 | 2 | 0.695 | 833.333 | 0 | 833.333 | 0 | 14895.8 | 0.4602 |
| 33 | 2 | 0.631 | 0 | 833.333 | 0 | 0 | 12229.2 | 0.4605 |
| 34 | 2 | 0.549 | 0 | 0 | 0 | 0 | 8812.5 | 0.4607 |
| 35 | 2 | 0.515 | 0 | 0 | 0 | 0 | 7395.83 | 0.4613 |
| 36 | 2 | 0.494 | 0 | 0 | 0 | 0 | 6520.83 | 0.4614 |
| 37 | 2 | 0.47 | 0 | 0 | 0 | 0 | 5520.83 | 0.4609 |
| 38 | 2 | 0.458 | 0 | 0 | 0 | 0 | 5020.83 | 0.461 |

… (130 more rows in the original file)

(1 chart on this sheet)

**Sheet: Sludge**

| Thickening, digestion, Class B and outlets |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Item | Winter | Monsoon | Unit | Basis |   |   |
| Wasting and thickening |   |   |   |   |   |   |
| Waste sludge | 802.811 | 692.824 | lb/d |   |   |   |
| Waste sludge volume at 0.8 percent | 12032.5 | 10384.1 | gal/d | Std 6.7 |   |   |
| Per cycle | 1002.71 | 865.338 | gal | 12 wastings a day |   |   |
| Thickened sludge at 3.0 percent | 3048.24 | 2630.63 | gal/d | Rotary drum thickener, 75 gpm |   |   |
| Thickener filtrate | 8984.29 | 7753.43 | gal/d | Returned off-peak on a timer |   |   |
| Digestion in Basin D (Std 12.3: only the depth the wall can hold) |   |   |   |   |   |   |
| Volume at 4624.0 | 201974 | 201974 | gal | At the old 4626.5 it was 244,000 |   |   |
| Drop between hauls | 2.5355 | 2.1881 | ft | Two weeks of feed, drawn down slowly |   |   |
| Average volume held | 180636 | 183560 | gal |   |   |   |
| Days of digestion, full | 66.2592 | 76.7779 | d |   |   |   |
| Days of digestion, average level | 59.2592 | 69.7779 | d | Used for Class B |   |   |
| Without the thickener: days at 0.8 percent | 16.7857 | 19.4504 | d | Why thickening is needed |   |   |
| Mixing air | 810 | 810 | scfm | Two digester blowers, one duty, one standby |   |   |
| Oxygen needed | 365.709 | 358.686 | lb O2/d |   |   |   |
| Oxygen supplied by mixing air at 8 percent field transfer | 1623.63 | 1623.63 | lb O2/d | Mixing governs |   |   |
| Digested sludge | 603.667 | 502.233 | lb/d |   |   |   |
| Digested solids concentration | 2.3746 | 2.2892 | percent |   |   |   |
| Digested sludge, dry tons/yr if every month were like this | 110.169 | 91.6575 | tons |   |   |   |
| 8,000 gal truck loads every two weeks | 5.3344 | 4.6036 | loads | If hauled as liquid |   |   |
| Cake at 18 percent | 11.1511 | 9.2774 | wet ton/week | If pressed |   |   |
| Check on winter volatile destruction | 0.3148 |   | fraction | Active biomass decay at 8.7 C; supports the 30 percent input (winter column) |   |   |
| Can Basin D make Class B by time and temperature? (40 CFR 503 App. B: 40 d at 20 C to 60 d at 15 C) |   |   |   |   |   |   |
| Month | Basin D mean temperature, C | Coldest of this and prior two months, C | Mean of those three months, C | Days needed / days held / result | Days needed | OK = 1 |
| July | 25.75 | 21.5387 | 23.8373 | 40 / 70 / Class B possible | 40 | 1 |
| August | 25.6468 | 24.2233 | 25.2067 | 40 / 70 / Class B possible | 40 | 1 |
| September | 22.2433 | 22.2433 | 24.5467 | 40 / 70 / Class B possible | 40 | 1 |
| October | 17.8306 | 17.8306 | 21.9069 | 40 / 70 / Class B possible | 40 | 1 |
| November | 13.0283 | 13.0283 | 17.7008 | Below 15 C inside the last 70 days: not available | 0 | 0 |
| December | 9.8694 | 9.8694 | 13.5761 | Below 15 C inside the last 70 days: not available | 0 | 0 |
| January | 8.7452 | 8.7452 | 10.5476 | Below 15 C inside the last 70 days: not available | 0 | 0 |
| February | 9.5018 | 8.7452 | 9.3721 | Below 15 C inside the last 70 days: not available | 0 | 0 |
| March | 12.6952 | 8.7452 | 10.314 | Below 15 C inside the last 70 days: not available | 0 | 0 |
| April | 17.195 | 9.5018 | 13.1306 | Below 15 C inside the last 70 days: not available | 0 | 0 |
| May | 21.5387 | 12.6952 | 17.143 | Below 15 C inside the last 70 days: not available | 0 | 0 |
| June | 24.2233 | 17.195 | 20.9857 | 40 / 70 / Class B possible | 40 | 1 |
| Months a year that can qualify | 5 |   | months | June to October |   |   |
| Dry tons a year to the tailings | 38.1906 |   | tons |   |   |   |
| Liam can take | 144 |   | tons | 3 dry ton/acre x 48 acres |   |   |
| Giving Basin C to digestion as well would not fix this. The rule needs at least 15 C, and Basin D averages 9 C in January however long the sludge stays. Sludge loads that cannot show Class B and vector attraction reduction go to the press and Rio Seco landfill (contract to 2031), which needs only … |   |   |   |   |   |   |
| Vector attraction: the plant will test oxygen uptake (SOUR, 1.5 mg O2/h per g total solids at 20 C or less, 503.33(b)(4)). Discing "later in the same week" does not count; the rule for incorporation is within 6 hours of spreading (503.33(b)(10)). The SOUR method is for sludge at about 2 percent … |   |   |   |   |   |   |

**Sheet: Balance**

| Flow, solids and nitrogen balance at winter maximum month |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Feeds drawing P-01. Sludge to the press and landfill. 365-day average of batch streams. |   |   |   |   |   |   |   |
| No. | Stream | Flow, gpd | Flow, gpm (avg) | TSS, mg/L | TSS, lb/d | Total N, lb/d | Basis |
| 1 | Raw sewage | 420000 | 291.667 | 270 | 945.756 | 196.157 | TM-01. TKN |
| 2 | In-plant recycle, total | 21000 | 14.5833 | 608.026 | 106.49 | 23.2429 | 5 percent of raw flow (Std 2.3); streams 8, 10 and 13 |
| 3 | SBR feed | 441000 | 306.25 | 286.096 | 1052.25 | 219.4 | After screening and grit; screenings and grit solids not deducted |
| 4 | Waste sludge, 0.8 percent | 12032.5 | 8.3559 | 8000 | 802.811 | 39.84 |   |
| 5 | Decant to EQ | 428967 | 297.894 | 15 | 53.6638 | 30.6666 | Decant TSS 15 mg/L |
| 6 | Nitrogen gas from SBRs |   |   |   |   | 148.892 | Nitrified less nitrate leaving |
| 7 | Filtered, disinfected effluent | 419618 | 291.401 | 5 | 17.4981 | 28.2959 | To reuse or recharge trench |
| 8 | Filter reject | 9349.48 | 6.4927 | 463.814 | 36.1658 | 2.3708 | Takes up the rest of the 5 percent allowance |
| 9 | Thickened sludge, 3.0 percent | 3048.24 | 2.1168 | 30000 | 762.67 | 37.2998 | To Basin D |
| 10 | Thickener filtrate | 8984.29 | 6.2391 | 535.714 | 40.1405 | 2.5403 |   |
| 11 | Digested sludge | 3048.24 | 2.1168 | 23745.5 | 603.667 | 37.2998 | 30 percent of volatile solids destroyed |
| 12 | Cake to Rio Seco landfill | 382.017 | 0.2653 | 180000 | 573.483 | 18.9679 | 18 percent solids |
| 13 | Press filtrate | 2666.23 | 1.8515 | 1357.39 | 30.1833 | 18.3319 | Carries nitrogen released in digestion |
| Closure |   |   |   |   |   |   |   |
|   | Water: raw in less effluent and cake, gpd | -0 |   |   |   |   |   |
|   | Solids: made in SBRs (Process), lb/d | 750.001 |   |   |   |   |   |
|   | Solids: waste + decant less recycle, lb/d | 749.985 |   |   |   |   |   |
|   | Nitrogen in, lb/d | 196.157 |   |   |   |   |   |
|   | Nitrogen out: effluent + gas + cake, lb/d | 196.156 |   |   |   |   |   |
|   | Nitrogen closure error | -0 |   |   |   |   |   |
|   | Solids closure error | -0 |   |   |   |   |   |

**Sheet: Profile**

| Hydraulic profile at maximum day, 0.90 MGD |   |   |   |
|---|---|---|---|
| Feeds drawing P-04. Drops are the minimums in Std 13.1. |   |   |   |
| Water surface | Elevation | Unit | Basis |
| Gravity, pump station to SBRs |   |   |   |
| SBR high water | 4628 | ft | S-01 limit |
| Headworks outlet channel | 4629 | ft | +1.0 |
| Influent channel ahead of screen | 4630.5 | ft | +1.5, screen and grit |
| Influent pump reach | 4634 | ft | Kickoff notes |
| Margin | 3.5 | ft |   |
| Surge weir crest | 4629.2 | ft | 0.2 ft above the outlet level at 0.90 MGD, so it stays dry until the basins stop taking flow |
| Head over 4.0 ft weir, 10-year peak less firm flow | 0.2194 | ft |   |
| Head over weir if every basin valve is shut at peak hour | 0.3202 | ft |   |
| Influent channel at that point | 4631.02 | ft | Still below 4634 |
| Gravity, SBRs to equalization |   |   |   |
| SBR low water | 4622.9 | ft |   |
| EQ high water, after the design batch | 4619.74 | ft | One basin out, 84,375 gal |
| EQ high water allowed | 4620.4 | ft |   |
| EQ low water | 4615.25 | ft |   |
| Pumped, equalization to filters; then gravity |   |   |   |
| Filter inlet | 4628.5 | ft | Filter outlet + 2.5 |
| Filter outlet | 4626 | ft |   |
| UV outlet | 4624.5 | ft |   |
| Reclaimed water wet well (contact tank) | 4624 | ft | Existing operating level; S-01 limit 4624.5 |
| Recharge trench | 4612 | ft | RD-3 |
| Cell 2 highest water | 4619 | ft | Takes the surge weir and off-specification effluent by gravity |
| Basin D |   |   |   |
| Digester high water | 4624 | ft | S-01 |

… (9 more sheets in the original file: Construction, Assumptions, Sim\_winter, Sim\_monsoon, Sim\_1out\_W, Sim\_1out\_M, Sim\_storm, Log\_data, Lab\_data)
