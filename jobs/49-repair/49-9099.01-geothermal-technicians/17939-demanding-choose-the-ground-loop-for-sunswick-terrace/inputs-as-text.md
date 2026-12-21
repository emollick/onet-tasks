# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Corlear\_letter\_L04\_load\_basis.pdf

[Open the file](inputs/Corlear_letter_L04_load_basis.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Corlear Engineering, DPC   Job 2611   L04   August 14, 2026
Page 1
CORLEAR ENGINEERING, DPC
Mechanical / Electrical / Plumbing   |   39-20 Crescent Plaza South, Long Island City, NY 11101
August 14, 2026
Ms. Cheryl Alvarez
Tredwell Fuel & Thermal Corp.
Ground Source Division
Re: Sunswick Terrace, hourly loads for the ground loop study (rev 2)
Our job 2611, letter L04
Dear Cheryl,
The hourly file is attached (Sunswick_hourly_loads_rev2.csv, 8,760 rows). It replaces rev 1, which still had the
old windows in the residence. The windows went in last fall and the model has been trued up to the twelve
months of oil and electric bills since. I am comfortable with these loads and do not expect to issue a rev 3.
What is in it
Three buildings: the residence (84 senior apartments, seven stories, 71,400 sf), the community center (one story
and cellar, 15,200 sf) and the meal commissary (one story, 9,600 sf, leased to Borough Table Kitchens). I
carried all three so you have the whole property in one place. What gets connected is up to you and the owner.
Space heating, cooling and hot water are the loads at the building, in other words what the heat pumps have to
deliver. Hot water includes recirculation losses and is what leaves the water heaters after storage, so the swings
are already flattened. The three refrigeration racks are different. Those columns are the heat the condensers give
off, measured by BTU submeter from July 2025 through June 2026 and fitted to the weather file. Compressor
heat is already in them.
Load
CSV column
Peak, MBH
Annual, MMBtu
Residence, space heating
RES_htg_MBH
759
1,439
Residence, cooling
RES_clg_MBH
554
613
Residence, domestic hot water
RES_dhw_MBH
208
1,033
Community center, space heating
CTR_htg_MBH
283
288
Community center, cooling
CTR_clg_MBH
316
271
Commissary, space heating
KIT_htg_MBH
63
68
Commissary, cooling (kitchen rooftop units)
KIT_clg_MBH
188
247
Commissary, condensing rack A (walk-in coolers 1-4)
KIT_rackA_THR_MBH
64
404
Commissary, condensing rack B (prep, blast chiller)
KIT_rackB_THR_MBH
53
333
Commissary, condensing rack C (freezer rooms)
KIT_rackC_THR_MBH
63
387
Peaks above are each column's own highest hour.
Going from building to ground
Equipment is not selected and will not be until the loop is settled. For loop work please use the figures below for
every hour of the year. They are averages for water-to-water and water-to-air units across the loop temperatures
we would expect to see, and they include the compressor only.

--- page 2 of 2 ---
Corlear Engineering, DPC   Job 2611   L04   August 14, 2026
Page 2
Service
Use
Space heating
COP 3.5
Domestic hot water (130 F storage)
COP 2.6
Space cooling
EER 15 (COP 4.4)
Refrigeration racks, if moved to water-cooled condensers
condenser heat as listed
Loop flow
3.0 gpm per ton of block load
The racks are twelve-year-old air-cooled units on the commissary roof and the neighbors on Sunswick Court
have complained about them twice. Changing them to water-cooled condensers on a loop would be routine
work for the refrigeration contractor. The commissary's hood makeup air is gas-fired, is not in the file, and is
outside the grant scope.
Call me with any questions. I will be checking your loop numbers before they go into the design basis, so please
send the workbook as well as the memo.
Sincerely,
Roger Jordan
Roger Jordan, P.E.
Principal
```

## DEP\_WTP-Q-26-0388\_tunnel\_review.pdf

[Open the file](inputs/DEP_WTP-Q-26-0388_tunnel_review.pdf) · PDF, 4 KB

```
WTP-Q-26-0388
Page 1
CITY OF NEW YORK
DEPARTMENT OF ENVIRONMENTAL PROTECTION
Water Tunnel Protection Review  |  59-17 Junction Boulevard, Flushing, NY 11373
August 19, 2026
Mr. Kevin Young
Tredwell Fuel & Thermal Corp.
Long Island City, NY
Re: Request for review of proposed borings deeper than 100 feet
31-58 Sunswick Court, Queens, Block 517, Lot 22
Review no. WTP-Q-26-0388
Dear Mr. Young:
We have reviewed your request of July 14, 2026, together with survey 26-209 by Adam Warren. A
City water tunnel in rock passes beneath the property. The following conditions apply to every boring
on the lot, whatever its purpose.
1. The centerline of the tunnel is a straight line across the lot. It crosses the northerly lot line 20.0 feet
east of the northwest corner and the southerly lot line 94.0 feet east of the southwest corner.
2. The protection zone extends 75 feet from the centerline on each side, measured horizontally and at
right angles to it.
3. Within the protection zone no part of any boring, as drilled, may be below elevation -330.0 feet
(NAVD88).
4. Outside the protection zone this office sets no limit on depth. The condition in paragraph 3 applies
to the actual path of the hole and not to its location at grade. A boring that starts outside the zone and
drifts into it below elevation -330.0 is a violation.
5. A downhole deviation survey is required for every boring deeper than 350 feet. Results are to be
sent to this office within ten business days of completion. If a survey shows a hole heading for the
zone, drilling stops until this office has replied.
6. This office is to have 15 business days' notice before drilling starts. Grouting of every boring must
be from the bottom up.
Borings TB-1 (500 feet) and TW-2 (480 feet), as reported to us, start outside the protection zone.
Please send deviation surveys for both if they were made.
This letter concerns the water tunnel only. It is not an approval for well construction, for the use of
groundwater or for any discharge to a City sewer. It expires two years from its date. Information
about the tunnel is confidential. Do not reproduce it beyond those who need it to plan the work.
Sincerely,
Jeremy Oliver
Jeremy Oliver, P.E.
Reviewing Engineer
```

## GS-04\_loop\_screening\_standard\_rev5.docx

[Open the file](inputs/GS-04_loop_screening_standard_rev5.docx) · Word document, 37 KB

#### GS-04 Loop Screening Standard

Tredwell Fuel & Thermal Corp., Ground Source Division  
Revision 5, effective March 2, 2026. Owner: Cheryl Alvarez

##### 1. When to use it

Use this standard to decide which loop type a property should have, before design starts. It sets the limits a loop has to meet and the clearances it has to keep. It does not tell you which type to choose.

##### 2. Performance limits

| Item                                       | Limit                                                                                                                                       |
|--------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------|
| Fluid entering the heat pumps, closed loop | Never below 35 F, never above 90 F                                                                                                          |
| Period                                     | Every year of the first 25 years of operation                                                                                               |
| Load                                       | All of the heating, cooling and hot water of whatever is connected. A loop sized for less needs written approval from the division manager. |
| Closed loop fluid                          | 20 percent food-grade propylene glycol in water. Use 485 Btu/h per gpm per F.                                                               |
| Systems open to groundwater                | No antifreeze or other additive in any water that returns to the ground                                                                     |

##### 3. Clearances and depths

| Item                                        | Requirement                                   |
|---------------------------------------------|-----------------------------------------------|
| Closed loop bores, center to center         | 20 ft minimum                                 |
| Closed loop bore depth                      | 850 ft maximum, 6 in. diameter                |
| Standing column wells, center to center     | 75 ft preferred, 50 ft minimum                |
| Any bore or well to a lot line              | 10 ft                                         |
| Any bore or well to a building              | 15 ft                                         |
| Any bore or well to a utility line or sewer | 10 ft                                         |
| Trees                                       | Stay out of the root zone shown on the survey |
| Easements                                   | No bores or wells                             |

##### 4. Method

1.  Work from hourly or monthly loads and carry the loads to the ground side before sizing.

2.  Ground temperature and conductivity come from tests on the site, not from maps or past jobs.

3.  Length checks for closed loops cover the full 25 years and include the effect of the bores on each other. Any recognized method or program may be used. Name it and show the inputs.

4.  Check that the length needed can be placed on the lot with the clearances above. A count of bore positions is enough. Layout comes later and is done by the design group.

5.  Groundwater systems are checked for supply, return, water chemistry and permits.

##### 5. Results

State one recommended loop type and what it serves. Give total bore or well length, the number and depth of bores or wells, and the lowest and highest fluid temperatures expected. Give the reason each other type was passed over. List what still has to be confirmed before contracts are signed.

## Kessel\_proposal\_K-26-133.pdf

[Open the file](inputs/Kessel_proposal_K-26-133.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Kessel Brothers Well Drilling Co., Inc.   K-26-133   July 10, 2026
Page 1
KESSEL BROTHERS WELL DRILLING CO., INC.
Water wells, test wells and geothermal since 1958  |  211 Railroad Avenue, Westbury, NY
July 10, 2026     Proposal K-26-133
Cheryl Alvarez, Tredwell Fuel & Thermal Corp.
Sunswick Terrace, ground loop
Cheryl,
We have now drilled and tested all the holes you asked for and my recommendation is standing column wells.
You have hard, clean rock at 80 ft, a tight lot and a fair-sized load. That is what standing columns were made for,
and we have put in over forty of them in Manhattan and the Bronx.
1. What we recommend: four standing column wells
Four 8 in. wells to 1,500 ft, three in the parking lot and one in the courtyard, 50 ft apart. At 50 ft of water column
per ton each well is good for 30 tons, so four gives you 120 tons with room to spare. Each has its own
submersible pump and returns to the top of the same well. On the coldest and hottest days you bleed about 10
percent of the flow to the house sewer and the well pulls in fresh 57 degree water to replace it. TW-2 made 24
gpm for three days and never came close to the pump, so the rock will supply the bleed.
Water quality is fine. The sample we pulled two hours into the test had chloride at 328 and hardly any iron. That is
a little salty for drinking, but nobody is drinking it, and cupronickel exchangers do not mind it. The later samples
were still at the lab when I priced this. I do not expect surprises.
Item
Price
Four standing column wells, 8 in., 1,500 ft, cased and grouted to 100 ft
$744,000
Pumps, drop pipe, pitless units, bleed valves
$118,000
Trench and piping to building wall
$74,000
Total
$936,000
2. If you want the cheapest job: two sand wells
TW-1 ran at 90 gpm for 24 hours with about ten feet of drawdown. A production well there would make 150 gpm,
easily. One supply well and one return well, at opposite ends of the parking lot, 115 ft apart: $310,000 complete
with pumps. We did not test a return well, but the sand takes water as well as it gives it.
3. Closed loop rate card
You asked for closed loop numbers. I doubt you can fit enough of it on that lot, but here are our rates. Our T4 rig
will do 850 ft of closed loop in this rock. It needs 12 ft of gate and can reach both the lot and the courtyard.
Item
Unit
Rate
Mobilize and demobilize
once
$48,000
Overburden, grade to 80 ft, with temporary casing
per ft
$92
Rock, 80 to 500 ft
per ft
$36
Rock, 500 to 850 ft
per ft
$47
Single U-bend and thermal grout
per ft of bore
$21
Deviation survey
per bore
$2,400
Cuttings and drill water, clean
per bore
$2,900
Cuttings and drill water, contaminated
by quote
Headers, trench and manifold to building wall, up to 36 bores
lump sum
$210,000

--- page 2 of 2 ---
Kessel Brothers Well Drilling Co., Inc.   K-26-133   July 10, 2026
Page 2
4. Terms
Rates hold for 150 days. We keep rock holes within 2 percent of plumb, and that is what we will put in a contract.
Test wells can be reused as production wells or sealed for $4,500 each. Drilling hours 8 am to 5 pm on
weekdays. Parking lot will be closed for the work. Permits, paving and tank disposal are by others.
I am glad to come and talk to the owner about standing columns whenever it suits.
Pedro Jensen
Pedro Jensen, Vice President, Operations
```

## Kessel\_well\_tests\_TW-1\_TW-2.xlsx

[Open the file](inputs/Kessel_well_tests_TW-1_TW-2.xlsx) · Excel workbook, 17 KB

**Sheet: Wells**

| Kessel Brothers Well Drilling Co. - field data, Sunswick Terrace |   |   |   |
|---|---|---|---|
| Depths are feet below grade. Grade at all three wells is within 0.3 ft of El. 21.0 NAVD88. |   |   |   |
| Item | TW-1 (sand well) | OW-1 (sand observation) | TW-2 (rock well) |
| Drilled | 5/27/2026 | 5/28/2026 | 5/18 to 5/20/2026 |
| Total depth | 64 | 62 | 480 |
| Casing | 8 in. PVC, 0 to 38 | 2 in. PVC, 0 to 40 | 6-5/8 in. steel, 0 to 81, grouted |
| Intake | 8 in. wire-wrap screen, 38 to 62 | 2 in. screen, 40 to 60 | 6 in. open rock, 81 to 480 |
| Static water before test | 15.1 | 15 | 15.4 |
| Distance from TW-1 | - | 35 ft | 27 ft |
| Main water-bearing zones | 38 to 61 sand | same | 214 to 217 (about half), 302, 441 |
| Pump set at | 36 | - | 260 |
| Development | surge and airlift, 6 h | airlift, 1 h | airlift, 3 h |
| Discharge | permitted fractionation tank, hauled | - | same |

**Sheet: Driller logs**

| Driller logs |   |   |   |
|---|---|---|---|
| Well | From | To | Material |
| TW-1 | 0 | 9 | Fill, brick and ash |
| TW-1 | 9 | 61 | Sand, brown, fine to coarse, trace gravel |
| TW-1 | 61 | 64 | Till, grey |
| TW-2 | 0 | 8 | Fill |
| TW-2 | 8 | 61 | Sand, brown |
| TW-2 | 61 | 71 | Till, grey, cobbles |
| TW-2 | 71 | 80 | Weathered rock |
| TW-2 | 80 | 214 | Gneiss, grey, hard |
| TW-2 | 214 | 217 | Broken, makes water |
| TW-2 | 217 | 302 | Gneiss, hard |
| TW-2 | 302 | 303 | Seam |
| TW-2 | 303 | 441 | Granodiorite, pink, very hard |
| TW-2 | 441 | 442 | Seam |
| TW-2 | 442 | 480 | Granodiorite, very hard |

**Sheet: TW-1 step test**

| TW-1 step test, 6/8/2026 |   |   |   |
|---|---|---|---|
| Four steps of one hour |   |   |   |
| Minutes | Pumping rate, gpm | Depth to water, ft | Drawdown, ft |
| 5 | 30 | 16.77 | 1.67 |
| 10 | 30 | 16.93 | 1.83 |
| 20 | 30 | 17.08 | 1.98 |
| 30 | 30 | 17.19 | 2.09 |
| 45 | 30 | 17.25 | 2.15 |
| 60 | 30 | 17.35 | 2.25 |
| 65 | 60 | 19.64 | 4.54 |
| 70 | 60 | 19.84 | 4.74 |
| 80 | 60 | 20.03 | 4.93 |
| 90 | 60 | 20.15 | 5.05 |
| 105 | 60 | 20.27 | 5.17 |
| 120 | 60 | 20.34 | 5.24 |
| 125 | 90 | 23.25 | 8.15 |
| 130 | 90 | 23.44 | 8.34 |
| 140 | 90 | 23.6 | 8.5 |
| 150 | 90 | 23.75 | 8.65 |
| 165 | 90 | 23.89 | 8.79 |
| 180 | 90 | 24.03 | 8.93 |
| 185 | 120 | 27.45 | 12.35 |
| 190 | 120 | 27.65 | 12.55 |
| 200 | 120 | 27.87 | 12.77 |
| 210 | 120 | 28.01 | 12.91 |
| 225 | 120 | 28.14 | 13.04 |
| 240 | 120 | 28.3 | 13.2 |

**Sheet: TW-1 24-hour test**

| TW-1 constant rate test, 6/9 to 6/10/2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| 90 gpm for 24 hours, then recovery. OW-1 is 35 ft away. No return well was tested. |   |   |   |   |   |
| Minutes | Pumping rate, gpm | TW-1 depth to water, ft | TW-1 drawdown, ft | OW-1 depth to water, ft | OW-1 drawdown, ft |
| 1 | 90 | 20.87 | 5.77 | 15 | 0 |
| 2 | 90 | 21.33 | 6.23 | 15 | 0 |
| 3 | 90 | 21.57 | 6.47 | 15.01 | 0.01 |
| 4 | 90 | 21.78 | 6.68 | 14.98 | -0.02 |
| 5 | 90 | 21.94 | 6.84 | 15.01 | 0.01 |
| 7 | 90 | 22.16 | 7.06 | 15.02 | 0.02 |
| 10 | 90 | 22.44 | 7.34 | 15.01 | 0.01 |
| 15 | 90 | 22.63 | 7.53 | 15.05 | 0.05 |
| 20 | 90 | 22.89 | 7.79 | 15.1 | 0.1 |
| 30 | 90 | 23.11 | 8.01 | 15.2 | 0.2 |
| 45 | 90 | 23.41 | 8.31 | 15.36 | 0.36 |
| 60 | 90 | 23.62 | 8.52 | 15.49 | 0.49 |
| 90 | 90 | 23.85 | 8.75 | 15.67 | 0.67 |
| 120 | 90 | 24.04 | 8.94 | 15.83 | 0.83 |
| 180 | 90 | 24.31 | 9.21 | 16.05 | 1.05 |
| 240 | 90 | 24.57 | 9.47 | 16.23 | 1.23 |
| 300 | 90 | 24.69 | 9.59 | 16.38 | 1.38 |
| 360 | 90 | 24.81 | 9.71 | 16.48 | 1.48 |
| 480 | 90 | 24.99 | 9.89 | 16.65 | 1.65 |
| 600 | 90 | 25.16 | 10.06 | 16.8 | 1.8 |
| 720 | 90 | 25.29 | 10.19 | 16.92 | 1.92 |
| 840 | 90 | 25.35 | 10.25 | 17.01 | 2.01 |
| 960 | 90 | 25.46 | 10.36 | 17.11 | 2.11 |
| 1080 | 90 | 25.55 | 10.45 | 17.18 | 2.18 |
| 1200 | 90 | 25.6 | 10.5 | 17.27 | 2.27 |
| 1320 | 90 | 25.65 | 10.55 | 17.32 | 2.32 |
| 1440 | 90 | 25.75 | 10.65 | 17.37 | 2.37 |
| 1441 | 0 | 19.94 | 4.84 | 17.37 | 2.37 |
| 1442 | 0 | 19.48 | 4.38 | 17.37 | 2.37 |
| 1445 | 0 | 18.87 | 3.77 | 17.37 | 2.37 |
| 1450 | 0 | 18.41 | 3.31 | 17.35 | 2.35 |
| 1460 | 0 | 17.96 | 2.86 | 17.27 | 2.27 |
| 1470 | 0 | 17.69 | 2.59 | 17.17 | 2.17 |
| 1500 | 0 | 17.24 | 2.14 | 16.92 | 1.92 |
| 1560 | 0 | 16.81 | 1.71 | 16.59 | 1.59 |
| 1680 | 0 | 16.4 | 1.3 | 16.24 | 1.24 |
| 1920 | 0 | 16.02 | 0.92 | 15.9 | 0.9 |

**Sheet: Background levels**

| Background water levels before the rock well test, 6/12 to 6/15/2026 |   |   |
|---|---|---|
| Transducers in TW-2 and OW-1. Nothing pumping. |   |   |
| Date and time | TW-2 depth to water, ft | OW-1 depth to water, ft |
| 2026-06-12 12:00 | 15.2 | 15 |
| 2026-06-12 12:30 | 15.15 | 15.01 |
| 2026-06-12 13:00 | 15.08 | 15 |
| 2026-06-12 13:30 | 15.04 | 15 |
| 2026-06-12 14:00 | 15 | 14.99 |
| 2026-06-12 14:30 | 15.01 | 15 |
| 2026-06-12 15:00 | 15.03 | 14.99 |
| 2026-06-12 15:30 | 15.08 | 15 |
| 2026-06-12 16:00 | 15.13 | 15.01 |
| 2026-06-12 16:30 | 15.23 | 15.01 |
| 2026-06-12 17:00 | 15.31 | 15.01 |
| 2026-06-12 17:30 | 15.41 | 15.01 |
| 2026-06-12 18:00 | 15.49 | 15.02 |
| 2026-06-12 18:30 | 15.57 | 15.03 |
| 2026-06-12 19:00 | 15.63 | 15.04 |
| 2026-06-12 19:30 | 15.69 | 15.03 |
| 2026-06-12 20:00 | 15.71 | 15.04 |
| 2026-06-12 20:30 | 15.73 | 15.03 |
| 2026-06-12 21:00 | 15.72 | 15.03 |
| 2026-06-12 21:30 | 15.67 | 15.04 |
| 2026-06-12 22:00 | 15.64 | 15.03 |
| 2026-06-12 22:30 | 15.55 | 15.04 |
| 2026-06-12 23:00 | 15.46 | 15.03 |
| 2026-06-12 23:30 | 15.39 | 15.03 |
| 2026-06-13 | 15.31 | 15.01 |
| 2026-06-13 00:30 | 15.23 | 15 |
| 2026-06-13 01:00 | 15.17 | 15 |
| 2026-06-13 01:30 | 15.11 | 15 |
| 2026-06-13 02:00 | 15.09 | 15.01 |
| 2026-06-13 02:30 | 15.07 | 15.01 |
| 2026-06-13 03:00 | 15.1 | 15 |
| 2026-06-13 03:30 | 15.12 | 15.01 |
| 2026-06-13 04:00 | 15.19 | 15 |
| 2026-06-13 04:30 | 15.24 | 15.01 |
| 2026-06-13 05:00 | 15.32 | 15.01 |
| 2026-06-13 05:30 | 15.41 | 15.02 |
| 2026-06-13 06:00 | 15.52 | 15.03 |
| 2026-06-13 06:30 | 15.62 | 15.03 |
| 2026-06-13 07:00 | 15.67 | 15.05 |
| 2026-06-13 07:30 | 15.72 | 15.04 |
| 2026-06-13 08:00 | 15.76 | 15.04 |
| 2026-06-13 08:30 | 15.81 | 15.04 |
| 2026-06-13 09:00 | 15.78 | 15.05 |
| 2026-06-13 09:30 | 15.75 | 15.04 |
| 2026-06-13 10:00 | 15.71 | 15.03 |
| 2026-06-13 10:30 | 15.65 | 15.04 |
| 2026-06-13 11:00 | 15.56 | 15.03 |
| 2026-06-13 11:30 | 15.46 | 15.03 |
| 2026-06-13 12:00 | 15.33 | 15.02 |
| 2026-06-13 12:30 | 15.27 | 15 |
| 2026-06-13 13:00 | 15.19 | 15.01 |
| 2026-06-13 13:30 | 15.11 | 15.01 |
| 2026-06-13 14:00 | 15.06 | 15.01 |
| 2026-06-13 14:30 | 15 | 15 |
| 2026-06-13 15:00 | 15 | 15 |
| 2026-06-13 15:30 | 15.01 | 15.01 |
| 2026-06-13 16:00 | 15.06 | 15.01 |

… (83 more rows in the original file)

**Sheet: TW-2 72-hour test**

| TW-2 constant rate test, 6/15 to 6/18/2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| 24 gpm for 72 hours, pump at 260 ft, all water hauled (none returned to the well) |   |   |   |   |   |   |
| Date and time | Hours | Rate, gpm | Depth to water, ft | Specific conductance, uS/cm | Water temperature, F | Remarks |
| 2026-06-15 11:06 | 0.1 | 24 | 53.6 |   |   |   |
| 2026-06-15 11:15 | 0.25 | 24 | 58 |   |   |   |
| 2026-06-15 11:30 | 0.5 | 24 | 61.5 |   |   |   |
| 2026-06-15 12:00 | 1 | 24 | 64.9 |   |   |   |
| 2026-06-15 12:30 | 1.5 | 24 | 66.4 |   |   |   |
| 2026-06-15 13:00 | 2 | 24 | 67.4 | 1570 | 57.5 | SAMPLE R-1 |
| 2026-06-15 14:00 | 3 | 24 | 68.4 |   |   |   |
| 2026-06-15 15:00 | 4 | 24 | 69.1 | 1670 | 57.3 |   |
| 2026-06-15 17:00 | 6 | 24 | 70.3 |   |   |   |
| 2026-06-15 19:00 | 8 | 24 | 71.4 | 1920 | 57.5 |   |
| 2026-06-15 21:00 | 10 | 24 | 72.5 |   |   |   |
| 2026-06-15 23:00 | 12 | 24 | 73.2 | 2130 | 57.4 |   |
| 2026-06-16 01:00 | 14 | 24 | 73.5 |   |   |   |
| 2026-06-16 03:00 | 16 | 24 | 73.6 | 2380 | 57.3 |   |
| 2026-06-16 05:00 | 18 | 24 | 73.8 |   |   |   |
| 2026-06-16 07:00 | 20 | 24 | 74.3 | 2610 | 57.5 |   |
| 2026-06-16 09:00 | 22 | 24 | 74.8 |   |   |   |
| 2026-06-16 11:00 | 24 | 24 | 75.4 | 2840 | 57.3 | SAMPLE R-2 |
| 2026-06-16 13:00 | 26 | 24 | 75.4 |   |   |   |
| 2026-06-16 15:00 | 28 | 24 | 75.2 | 3090 | 57.4 |   |
| 2026-06-16 17:00 | 30 | 24 | 75.3 |   |   |   |
| 2026-06-16 19:00 | 32 | 24 | 75.6 | 3360 | 57.4 |   |
| 2026-06-16 21:00 | 34 | 24 | 76.2 |   |   |   |
| 2026-06-16 23:00 | 36 | 24 | 76.5 | 3580 | 57.3 |   |
| 2026-06-17 01:00 | 38 | 24 | 76.7 |   |   |   |
| 2026-06-17 03:00 | 40 | 24 | 76.5 | 3820 | 57.5 |   |
| 2026-06-17 05:00 | 42 | 24 | 76.4 |   |   |   |
| 2026-06-17 07:00 | 44 | 24 | 76.5 | 4160 | 57.4 |   |
| 2026-06-17 09:00 | 46 | 24 | 77.1 |   |   |   |
| 2026-06-17 11:00 | 48 | 24 | 77.4 | 4430 | 57.2 | SAMPLE R-3 |
| 2026-06-17 13:00 | 50 | 24 | 77.5 |   |   |   |
| 2026-06-17 15:00 | 52 | 24 | 77.5 | 4710 | 57.5 |   |
| 2026-06-17 17:00 | 54 | 24 | 77.2 |   |   |   |
| 2026-06-17 19:00 | 56 | 24 | 77.2 | 5000 | 57.3 |   |
| 2026-06-17 21:00 | 58 | 24 | 77.7 |   |   |   |
| 2026-06-17 23:00 | 60 | 24 | 78 | 5290 | 57.4 |   |
| 2026-06-18 01:00 | 62 | 24 | 78.3 |   |   |   |
| 2026-06-18 03:00 | 64 | 24 | 78.2 | 5560 | 57.5 |   |
| 2026-06-18 05:00 | 66 | 24 | 77.9 |   |   |   |
| 2026-06-18 07:00 | 68 | 24 | 77.9 | 5890 | 57.3 |   |
| 2026-06-18 09:00 | 70 | 24 | 78.2 |   |   |   |
| 2026-06-18 11:00 | 72 | 24 | 78.6 | 6210 | 57.4 | SAMPLE R-4, pump off |

**Sheet: TW-2 temperature log**

| TW-2 downhole temperature log, 6/12/2026, 8:40 am |   |
|---|---|
| Run before any pumping, 23 days after the well was finished. Wireline probe, logged going down. |   |
| Depth, ft | Temperature, F |
| 20 | 60.57 |
| 30 | 59.82 |
| 40 | 59.29 |
| 50 | 58.82 |
| 60 | 58.4 |
| 70 | 58.04 |
| 80 | 57.77 |
| 90 | 57.54 |
| 100 | 57.38 |
| 110 | 57.1 |
| 120 | 56.94 |
| 130 | 56.89 |
| 140 | 56.75 |
| 150 | 56.62 |
| 160 | 56.65 |
| 170 | 56.52 |
| 180 | 56.48 |
| 190 | 56.43 |
| 200 | 56.4 |
| 210 | 56.44 |
| 220 | 56.39 |
| 230 | 56.54 |
| 240 | 56.47 |
| 250 | 56.47 |
| 260 | 56.48 |
| 270 | 56.55 |
| 280 | 56.62 |
| 290 | 56.63 |
| 300 | 56.62 |
| 310 | 56.71 |
| 320 | 56.7 |
| 330 | 56.87 |
| 340 | 56.9 |
| 350 | 56.93 |
| 360 | 56.99 |
| 370 | 57.01 |
| 380 | 57.09 |
| 390 | 57.19 |
| 400 | 57.2 |
| 410 | 57.29 |
| 420 | 57.33 |
| 430 | 57.39 |
| 440 | 57.45 |
| 450 | 57.54 |
| 460 | 57.55 |
| 470 | 57.65 |
| 480 | 57.65 |

## NAL-2606-1183\_groundwater\_lab\_report.pdf

[Open the file](inputs/NAL-2606-1183_groundwater_lab_report.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
Newtown Analytical Laboratories, Inc.   NAL-2606-1183
Page 1
NEWTOWN ANALYTICAL LABORATORIES, INC.
Environmental and water testing  |  Maspeth, NY
Laboratory report NAL-2606-1183    Issued June 29, 2026
Client: Kessel Brothers Well Drilling Co., Inc.    Project: Sunswick Terrace, Long Island City
Matrix: groundwater    Samples received on ice, 2.1 to 4.0 C, custody intact
Samples
Lab ID
Client ID
Source
Collected
Received
1183-01
S-1
TW-1, end of 24-hour test
6/10/26 10:40
6/10/26 13:15
1183-02
R-1
TW-2, 2 hours
6/15/26 13:00
6/15/26 15:20
1183-03
R-2
TW-2, 24 hours
6/16/26 11:00
6/16/26 13:05
1183-04
R-3
TW-2, 48 hours
6/17/26 11:00
6/17/26 13:40
1183-05
R-4
TW-2, 72 hours
6/18/26 10:50
6/18/26 13:10
General chemistry and metals
Analyte
Units
Detection
limit
S-1
TW-1
6/10
R-1
TW-2, 2 h
6/15
R-2
TW-2, 24 h
6/16
R-3
TW-2, 48 h
6/17
R-4
TW-2, 72 h
6/18
pH (lab)
SU
-
6.6
7.4
7.4
7.3
7.3
Specific conductance
uS/cm
5
1,080
1,560
2,800
4,450
6,270
Total dissolved solids
mg/L
10
655
905
1,640
2,690
3,790
Alkalinity as CaCO3
mg/L
5
168
196
198
201
203
Hardness as CaCO3
mg/L
5
344
372
548
811
1,120
Calcium
mg/L
0.5
96
102
134
178
226
Magnesium
mg/L
0.5
25
28
52
89
135
Sodium
mg/L
0.5
88
166
362
648
952
Potassium
mg/L
0.5
7.1
8.0
14
25
36
Chloride
mg/L
2
158
328
716
1,200
1,750
Sulfate
mg/L
2
92
84
122
185
257
Sulfide
mg/L
0.05
ND
ND
0.06
0.09
0.12
Nitrate as N
mg/L
0.1
4.8
0.6
0.4
0.3
0.2
Iron, total
mg/L
0.05
4.6
0.71
0.68
0.74
0.80
Iron, dissolved
mg/L
0.05
4.1
0.52
0.55
0.58
0.61
Manganese, total
mg/L
0.01
1.3
0.22
0.24
0.27
0.31
Silica
mg/L
0.5
19
16
15
14
13
Dissolved oxygen (field)
mg/L
0.1
1.9
0.4
0.2
0.2
0.2
Total suspended solids
mg/L
2
6
9
3
ND
ND
Iron-related bacteria (BART)
days
-
day 2
day 7
not run
not run
day 6

--- page 2 of 2 ---
Newtown Analytical Laboratories, Inc.   NAL-2606-1183
Page 2
Volatile organics, EPA 8260D (detected compounds and selected others)
Analyte
Units
Detection
limit
S-1
TW-1
6/10
R-1
TW-2, 2 h
6/15
R-2
TW-2, 24 h
6/16
R-3
TW-2, 48 h
6/17
R-4
TW-2, 72 h
6/18
Tetrachloroethene
ug/L
0.5
34
ND
1.5
4.6
8.7
Trichloroethene
ug/L
0.5
6.2
ND
ND
0.9
1.8
cis-1,2-Dichloroethene
ug/L
0.5
11
ND
0.6
1.7
3.1
trans-1,2-Dichloroethene
ug/L
0.5
ND
ND
ND
ND
ND
Vinyl chloride
ug/L
0.5
ND
ND
ND
ND
ND
1,1,1-Trichloroethane
ug/L
0.5
ND
ND
ND
ND
ND
Benzene
ug/L
0.5
ND
ND
ND
ND
ND
Toluene
ug/L
0.5
ND
0.7
ND
ND
ND
Ethylbenzene
ug/L
0.5
ND
ND
ND
ND
ND
Total xylenes
ug/L
1.0
ND
ND
ND
ND
ND
MTBE
ug/L
0.5
0.9
ND
ND
ND
ND
Chloroform
ug/L
0.5
1.1
ND
ND
ND
ND
ND: not detected at the limit shown. Results are reported without comparison to any standard. BART results are days to first reaction; a
shorter time means a larger population.
Quality control
Method blanks were clean. Laboratory control recoveries were 91 to 108 percent. Matrix spike recovery for
chloride in R-4 was 84 percent against a window of 80 to 120 percent. Surrogate recoveries for 8260D were 94
to 106 percent. Sample R-1 toluene is below five times the trip blank and may be from sampling. Holding times
were met for all analytes.
Methods: SM 4500-H B, EPA 120.1, SM 2540 C, SM 2320 B, EPA 200.7, EPA 300.0, SM 4500-S2 D, SM 2540 D, EPA 8260D.
Released by the laboratory manager. This report may be copied only in full.
```

## PGT-26-0417\_TB-1\_thermal\_response\_test.pdf

[Open the file](inputs/PGT-26-0417_TB-1_thermal_response_test.pdf) · PDF, 124 KB

```
--- page 1 of 3 ---
Palisade Geothermal Testing LLC   PGT-26-0417
Page 1
PALISADE GEOTHERMAL TESTING LLC
Formation thermal conductivity testing  |  Fort Lee, NJ
Thermal response test, bore TB-1
Sunswick Terrace, 31-58 Sunswick Court, Long Island City, NY
Report PGT-26-0417    July 2, 2026
Prepared for Tredwell Fuel & Thermal Corp.
1. Results
Quantity
Value
Formation thermal conductivity
1.88 Btu/h-ft-F
Thermal diffusivity (estimated)
1.05 ft²/day
Undisturbed formation temperature
61.1 F
Borehole thermal resistance
0.16 h-ft-F/Btu
Average heat input
62.1 Btu/h-ft (18.2 W/ft)
Test length, heaters on
48.0 hours
Conductivity is for the full 500 ft of loop. It is an average over overburden and rock and should not be
assigned to any one layer.
2. Bore and loop
Item
As built
Location
Rear parking lot, TB-1 on the Warren survey
Drilling
Mud rotary 0 to 79 ft, air hammer 79 to 500 ft; Kessel Brothers, June 22, 2026
Bore diameter
6 in.
Loop
Single U-bend, 1-1/4 in. HDPE, SDR 11, set to 500 ft
Grout
Bentonite and silica sand, 1.0 Btu/h-ft-F, bottom to top, finished 5:40 pm June 22
Standing water at time of test
14 ft below grade
3. Drilling log (from the driller)
From, ft
To, ft
Material
0
8
Fill: brick, ash, sand
8
61
Sand, brown, fine to coarse, some gravel, water at 14 to 15
61
70
Till: grey silt, sand, cobbles
70
79
Weathered rock, soft
79
212
Gneiss, grey, hard, 26 to 30 ft/h
212
218
Broken zone, makes water, est. 12 gpm
218
500
Gneiss and granodiorite, grey to pink, hard; small seams at 305 and 441

--- page 2 of 3 ---
Palisade Geothermal Testing LLC   PGT-26-0417
Page 2
4. Procedure
The trailer was connected on the afternoon of June 23. The loop was purged and filled with city water and
the circulating pump was started at 3:05 pm. The pump ran overnight to purge air and prove the
connections. Heaters were energized at 11:00 am on June 24 and ran without interruption until 11:00 am
on June 26. Flow and both loop temperatures were logged at 30 seconds for the first twelve minutes of
circulation and at 5 minutes after that. Hoses above grade were insulated. The complete log is supplied as
a CSV file.
The undisturbed formation temperature is the average of the two loop temperatures over the last half hour
before the heaters were energized.
5. Power and flow quality
Standard deviation of heat input was 0.5 percent of the mean and no reading was more than 2 percent
from it. Flow held at 9.2 gpm. Loop flow was turbulent throughout (Reynolds number above 12,000).
6. Analysis
The line source method was applied to the mean loop temperature from hour 12 to hour 48. The fitted
slope is 2.63 F per unit of natural log time. Conductivity is heat input per foot divided by 4π times the slope.
Borehole resistance is taken from the intercept of the same line, using the undisturbed formation
temperature in section 1.
Figure 1. Loop temperatures and heat input

--- page 3 of 3 ---
Palisade Geothermal Testing LLC   PGT-26-0417
Page 3
Figure 2. Mean loop temperature and fitted line, hours 12 to 48
7. Selected readings
Hour
To bore, F
From bore, F
Mean, F
Input, kW
Flow, gpm
0
64.5
57.7
61.1
9.14
9.2
1
75.9
69.1
72.5
9.10
9.2
2
78.0
71.2
74.6
9.11
9.2
4
79.5
72.7
76.1
9.11
9.2
6
80.5
73.7
77.1
9.09
9.2
8
81.2
74.4
77.8
9.06
9.2
10
81.7
74.9
78.3
9.08
9.2
12
82.2
75.5
78.8
9.08
9.3
15
82.7
75.9
79.3
9.08
9.2
18
83.2
76.4
79.8
9.14
9.2
21
83.6
76.8
80.2
9.14
9.2
24
83.9
77.2
80.6
9.11
9.2
27
84.3
77.5
80.9
9.06
9.2
30
84.5
77.8
81.2
9.08
9.2
33
84.7
78.1
81.4
9.05
9.2
36
85.0
78.2
81.6
9.11
9.1
39
85.2
78.5
81.9
9.13
9.2
42
85.4
78.7
82.1
9.09
9.2
45
85.6
78.9
82.3
9.10
9.2
48
85.8
79.0
82.4
9.19
9.2
8. Use of this report
Results describe the ground at TB-1 at the time of the test. This report does not recommend a loop type, a
bore depth or a bore count. Conditions below 500 ft were not tested.
Ruben Wright
Ruben Wright, test lead
```

## Sunswick\_email\_thread\_2026-09-10.eml

[Open the file](inputs/Sunswick_email_thread_2026-09-10.eml) · email, 5 KB

```
From: Kevin Young <kyoung@tredwellthermal.com>
To: Cheryl Alvarez <calvarez@tredwellthermal.com>
Cc: Hassan Hill <hhill@sunswickterrace.org>
Date: Thu, 10 Sep 2026 16:22:08 -0400
Subject: RE: FW: Sunswick Terrace, where the board came out

Cheryl, Hassan,

Permit side, as far as I have it.

DEP: the tunnel letter came on August 19 and is in the job folder. Please do not pass it around outside the project.

State DEC, depth: closed loop bores deeper than 500 ft no longer go through the oil and gas program. The law changed in 2023. Wells that are open to the groundwater still do once they pass 500 ft. The last one I filed took about six months. I have not looked into anything else an open system would need.

Neighborhood: there is a former dry cleaner at 30-71 12th Street, two blocks up, on the State cleanup list. The public file has a solvent plume in the sand moving southwest toward the river. The last map is from 2022 and stops at 31st Drive, one block short of us. DEC has a cleanup contractor on it and monitoring wells in the street.

Noise: the usual 8 to 5 on weekdays. Hassan, we will want a notice in the lobby two weeks ahead.

Kevin
Tredwell Fuel & Thermal Corp. | Permits

-----Original Message-----
From: Hassan Hill <hhill@sunswickterrace.org>
Sent: Tuesday, September 8, 2026 9:47 AM
To: Cheryl Alvarez <calvarez@tredwellthermal.com>
Cc: Kevin Young <kyoung@tredwellthermal.com>
Subject: FW: Sunswick Terrace, where the board came out

Hi Cheryl,

Sorry this took me past Labor Day. The board met on August 25. This is what they settled, from my notes:

1. The loop is to do all the heating, cooling and hot water for the residence and the community center. The oil boiler in the residence and the gas furnaces in the center come out by December 31, 2028. The preservation grant is written so that no boiler, furnace or electric resistance plant can stay as part of the system. We asked twice. The answer was no twice.

2. The commissary stays off the loop and keeps its own equipment on its own roof. The thinking was that leaving it off gives us a smaller and cheaper loop, and the board does not want the residents' heat mixed up with a tenant.

3. $1.6 million is set aside for everything in the ground up to the building wall. That includes contingency. There is no second pot.

4. No new equipment on the residence or center roofs. They are leased to the community solar company through 2049 and the panels go right to the parapets. No equipment in the courtyard either. The residents fought for that lawn. Drilling in it is all right as long as it goes back the way it was.

5. We get all 22 parking spaces back when you finish. The ambulettes can use the street while the lot is closed.

Pedro Jensen phoned me about his standing column wells, and our treasurer likes the price. The board votes on October 6. They have not seen any numbers from you yet and they will read whatever Tredwell recommends. Most of them are retired teachers and bus drivers, so plain English please.

I also asked Stephen at the commissary for his side of things. His answer is below.

The flagpole by the curb cut can move if it is in the way. Nobody likes it.

Hassan Hill
Director of Facilities
Sunswick Terrace Housing Development Fund Corporation

-----Original Message-----
From: Stephen Mendoza <smendoza@boroughtable.org>
Sent: Wednesday, September 2, 2026 2:15 PM
To: Hassan Hill <hhill@sunswickterrace.org>
Subject: RE: questions about our equipment

Hi Hassan,

Answers in the order you asked.

Rooftop heating and cooling: all three units are new as of spring 2024 and are under warranty for ten years. We would leave them alone.

Refrigeration: three racks on the roof, all ours, all from 2014. A does the walk-in coolers, B does prep and the blast chiller, C does the freezer rooms. They run day and night all year. A and B will need replacing in the next two or three years and we have had two noise letters about them, as you know. We have no attachment to fans on a roof. If you ever wanted to hook them to something else we would talk about it.

Freezers: we are moving frozen storage to our Maspeth warehouse in March 2027. The freezer rooms here become dry storage and rack C gets shut off and scrapped. Nothing is replacing it.

Cooking: six days, 5 am to 3 pm, about 2,900 meals a day. No change planned.

Lease: it runs to June 30, 2033, with one five-year option that is ours to take. We like it here. I can't promise what a future board will do about the option.

Also, the back door lock is sticking again.

Stephen Mendoza
Operations Manager, Borough Table Kitchens, Inc.
```

## Sunswick\_hourly\_loads\_rev2.csv

[Open the file](inputs/Sunswick_hourly_loads_rev2.csv) · CSV table, 559 KB

| # Corlear Engineering DPC  job 2611  Sunswick Terrace  hourly loads  rev 2  2026-08-14 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| # typical-year weather | LaGuardia. all loads MBH (1000 Btu/h). hour beginning | standard time. see letter 2611-L04 |   |   |   |   |   |   |   |   |   |
| timestamp | OAT\_F | RES\_htg\_MBH | RES\_clg\_MBH | RES\_dhw\_MBH | CTR\_htg\_MBH | CTR\_clg\_MBH | KIT\_htg\_MBH | KIT\_clg\_MBH | KIT\_rackA\_THR\_MBH | KIT\_rackB\_THR\_MBH | KIT\_rackC\_THR\_MBH |
| 01/01 00:00 | 30.8 | 461.7 | 0.0 | 92.6 | 69.6 | 0.0 | 33.2 | 0.0 | 40.2 | 34.6 | 40.3 |
| 01/01 01:00 | 32.4 | 399.6 | 0.0 | 82.9 | 65.6 | 0.0 | 30.5 | 0.0 | 40.2 | 32.2 | 37.4 |
| 01/01 02:00 | 34.0 | 377.8 | 0.0 | 81.3 | 65.1 | 0.0 | 29.5 | 0.0 | 39.3 | 32.2 | 36.8 |
| 01/01 03:00 | 32.9 | 431.2 | 0.0 | 80.7 | 65.6 | 0.0 | 28.9 | 0.0 | 41.5 | 35.4 | 39.7 |
| 01/01 04:00 | 32.5 | 435.9 | 0.0 | 94.1 | 66.9 | 0.0 | 33.4 | 0.0 | 42.0 | 32.6 | 38.2 |
| 01/01 05:00 | 32.0 | 428.4 | 0.0 | 114.4 | 68.5 | 0.0 | 14.9 | 24.8 | 47.6 | 40.3 | 48.1 |
| 01/01 06:00 | 33.8 | 441.0 | 0.0 | 162.7 | 63.7 | 0.0 | 14.2 | 26.1 | 43.7 | 39.8 | 38.8 |
| 01/01 07:00 | 34.7 | 420.6 | 0.0 | 184.7 | 58.0 | 0.0 | 13.4 | 25.8 | 46.9 | 39.3 | 45.9 |
| 01/01 08:00 | 37.1 | 398.2 | 0.0 | 186.1 | 144.8 | 0.0 | 10.9 | 26.6 | 48.3 | 39.7 | 48.2 |
| 01/01 09:00 | 35.1 | 387.1 | 0.0 | 140.3 | 141.6 | 0.0 | 11.7 | 24.2 | 46.7 | 40.7 | 47.7 |
| 01/01 10:00 | 39.2 | 327.1 | 0.0 | 141.7 | 114.2 | 0.0 | 8.7 | 26.3 | 49.6 | 41.8 | 46.4 |
| 01/01 11:00 | 40.1 | 320.5 | 0.0 | 125.6 | 95.7 | 0.0 | 9.5 | 24.0 | 49.6 | 41.1 | 48.9 |
| 01/01 12:00 | 42.3 | 284.4 | 0.0 | 130.5 | 87.9 | 0.0 | 7.0 | 25.4 | 50.0 | 37.8 | 49.9 |
| 01/01 13:00 | 42.8 | 285.8 | 0.0 | 125.2 | 85.1 | 0.0 | 7.7 | 24.6 | 47.9 | 40.9 | 43.2 |
| 01/01 14:00 | 42.6 | 284.4 | 0.0 | 118.6 | 96.7 | 0.0 | 7.3 | 27.0 | 45.2 | 39.7 | 48.4 |
| 01/01 15:00 | 43.5 | 256.6 | 0.0 | 122.8 | 88.4 | 0.0 | 13.0 | 0.0 | 38.1 | 34.4 | 33.9 |
| 01/01 16:00 | 44.7 | 255.1 | 0.0 | 130.2 | 79.1 | 0.0 | 10.3 | 0.0 | 45.0 | 34.8 | 41.0 |
| 01/01 17:00 | 43.8 | 261.1 | 0.0 | 125.7 | 89.4 | 0.0 | 13.0 | 0.0 | 43.2 | 35.4 | 35.9 |
| 01/01 18:00 | 42.6 | 303.0 | 0.0 | 161.5 | 96.5 | 0.0 | 14.0 | 0.0 | 43.4 | 33.6 | 41.3 |
| 01/01 19:00 | 42.7 | 304.2 | 0.0 | 145.9 | 38.5 | 0.0 | 15.7 | 0.0 | 39.2 | 33.3 | 39.9 |
| 01/01 20:00 | 39.9 | 343.0 | 0.0 | 136.8 | 44.1 | 0.0 | 18.2 | 0.0 | 39.4 | 35.3 | 39.4 |
| 01/01 21:00 | 35.8 | 413.6 | 0.0 | 132.3 | 61.4 | 0.0 | 25.4 | 0.0 | 39.8 | 32.8 | 38.1 |
| 01/01 22:00 | 35.2 | 402.3 | 0.0 | 124.5 | 58.6 | 0.0 | 23.1 | 0.0 | 39.8 | 35.3 | 41.9 |
| 01/01 23:00 | 32.8 | 443.8 | 0.0 | 102.8 | 66.8 | 0.0 | 32.4 | 0.0 | 41.1 | 32.1 | 36.2 |
| 01/02 00:00 | 28.3 | 499.7 | 0.0 | 91.6 | 69.9 | 0.0 | 38.0 | 0.0 | 38.4 | 30.7 | 37.1 |
| 01/02 01:00 | 26.1 | 531.4 | 0.0 | 87.1 | 81.1 | 0.0 | 41.5 | 0.0 | 39.7 | 29.5 | 37.9 |
| 01/02 02:00 | 24.9 | 550.1 | 0.0 | 78.8 | 89.9 | 0.0 | 41.8 | 0.0 | 39.2 | 33.2 | 36.2 |
| 01/02 03:00 | 22.6 | 574.0 | 0.0 | 75.2 | 84.6 | 0.0 | 44.5 | 0.0 | 37.6 | 33.3 | 35.7 |
| 01/02 04:00 | 20.3 | 641.8 | 0.0 | 97.1 | 91.3 | 0.0 | 55.5 | 0.0 | 37.8 | 28.6 | 35.9 |
| 01/02 05:00 | 21.0 | 595.0 | 0.0 | 126.1 | 89.8 | 0.0 | 25.6 | 24.0 | 45.9 | 37.4 | 46.3 |
| 01/02 06:00 | 23.5 | 573.8 | 0.0 | 162.8 | 88.6 | 0.0 | 24.3 | 24.0 | 47.8 | 38.8 | 40.9 |
| 01/02 07:00 | 24.2 | 589.7 | 0.0 | 191.3 | 79.2 | 0.0 | 21.3 | 25.8 | 46.2 | 35.3 | 45.4 |
| 01/02 08:00 | 24.2 | 618.7 | 0.0 | 167.2 | 242.0 | 0.0 | 21.4 | 25.3 | 48.3 | 37.7 | 40.3 |
| 01/02 09:00 | 26.3 | 530.6 | 0.0 | 155.4 | 187.0 | 0.0 | 21.6 | 26.1 | 45.2 | 37.0 | 44.5 |
| 01/02 10:00 | 29.0 | 469.5 | 0.0 | 133.7 | 153.5 | 0.0 | 18.7 | 25.2 | 44.4 | 38.1 | 46.4 |
| 01/02 11:00 | 29.8 | 453.7 | 0.0 | 145.5 | 168.5 | 0.0 | 17.9 | 25.6 | 47.3 | 40.3 | 44.6 |
| 01/02 12:00 | 31.9 | 440.6 | 0.0 | 124.6 | 137.3 | 0.0 | 15.3 | 25.3 | 49.5 | 39.7 | 44.9 |
| 01/02 13:00 | 34.6 | 394.9 | 0.0 | 126.8 | 131.9 | 0.0 | 13.1 | 25.8 | 49.3 | 41.9 | 46.1 |
| 01/02 14:00 | 34.8 | 407.7 | 0.0 | 121.3 | 142.0 | 0.0 | 13.5 | 25.6 | 49.8 | 38.4 | 43.6 |
| 01/02 15:00 | 33.6 | 408.7 | 0.0 | 110.6 | 142.0 | 0.0 | 27.8 | 0.0 | 39.5 | 33.0 | 36.6 |
| 01/02 16:00 | 34.1 | 419.9 | 0.0 | 131.9 | 141.6 | 0.0 | 28.4 | 0.0 | 39.1 | 35.4 | 40.7 |
| 01/02 17:00 | 34.1 | 402.6 | 0.0 | 133.6 | 138.7 | 0.0 | 27.2 | 0.0 | 42.7 | 35.1 | 37.6 |
| 01/02 18:00 | 35.3 | 406.4 | 0.0 | 165.8 | 140.2 | 0.0 | 25.5 | 0.0 | 38.2 | 31.7 | 38.4 |
| 01/02 19:00 | 32.0 | 492.2 | 0.0 | 160.8 | 66.8 | 0.0 | 28.9 | 0.0 | 38.1 | 32.2 | 36.1 |
| 01/02 20:00 | 29.7 | 480.7 | 0.0 | 137.2 | 79.2 | 0.0 | 33.7 | 0.0 | 37.1 | 32.0 | 35.8 |
| 01/02 21:00 | 27.0 | 516.6 | 0.0 | 125.8 | 84.0 | 0.0 | 41.3 | 0.0 | 35.8 | 27.9 | 38.4 |
| 01/02 22:00 | 22.8 | 591.8 | 0.0 | 117.6 | 89.6 | 0.0 | 47.1 | 0.0 | 40.5 | 30.8 | 33.6 |
| 01/02 23:00 | 21.9 | 565.1 | 0.0 | 106.2 | 91.4 | 0.0 | 48.6 | 0.0 | 40.0 | 33.6 | 36.3 |
| 01/03 00:00 | 22.0 | 569.9 | 0.0 | 92.6 | 92.1 | 0.0 | 45.0 | 0.0 | 38.6 | 30.6 | 33.7 |
| 01/03 01:00 | 20.0 | 596.5 | 0.0 | 86.0 | 91.0 | 0.0 | 48.2 | 0.0 | 38.3 | 30.7 | 35.6 |
| 01/03 02:00 | 22.0 | 581.0 | 0.0 | 89.3 | 92.8 | 0.0 | 48.1 | 0.0 | 41.1 | 32.4 | 35.2 |
| 01/03 03:00 | 23.4 | 534.7 | 0.0 | 80.8 | 90.3 | 0.0 | 42.5 | 0.0 | 39.4 | 29.3 | 35.9 |
| 01/03 04:00 | 24.8 | 566.6 | 0.0 | 79.6 | 84.6 | 0.0 | 40.6 | 0.0 | 39.7 | 31.7 | 37.2 |
| 01/03 05:00 | 26.0 | 541.6 | 0.0 | 114.5 | 81.7 | 0.0 | 19.8 | 26.1 | 45.5 | 39.4 | 43.9 |
| 01/03 06:00 | 28.6 | 525.6 | 0.0 | 155.9 | 72.6 | 0.0 | 17.5 | 26.3 | 48.2 | 36.0 | 45.3 |
| 01/03 07:00 | 27.3 | 551.8 | 0.0 | 185.8 | 86.1 | 0.0 | 18.9 | 24.9 | 46.3 | 38.3 | 46.0 |
| 01/03 08:00 | 29.7 | 505.3 | 0.0 | 159.4 | 186.0 | 0.0 | 16.9 | 25.4 | 48.8 | 38.1 | 46.1 |

… (8,703 more rows in the original file)

## TB-1\_TRT\_log.csv

[Open the file](inputs/TB-1_TRT_log.csv) · CSV table, 49 KB

| datetime | hours\_from\_heater\_on | T\_to\_bore\_F | T\_from\_bore\_F | flow\_gpm | heater\_kW | pump\_kW | ambient\_F |
|---|---|---|---|---|---|---|---|
| 2026-06-23 15:05:00 | -19.917 | 63.34 | 62.2 | 9.13 | 0.0 | 1.487 | 85.8 |
| 2026-06-23 15:05:30 | -19.908 | 59.54 | 58.4 | 9.24 | 0.0 | 1.499 | 85.6 |
| 2026-06-23 15:06:00 | -19.9 | 58.05 | 57.01 | 9.2 | 0.0 | 1.503 | 85.9 |
| 2026-06-23 15:06:30 | -19.892 | 57.63 | 56.43 | 9.2 | 0.0 | 1.49 | 86.1 |
| 2026-06-23 15:07:00 | -19.883 | 57.57 | 56.4 | 9.22 | 0.0 | 1.499 | 86.3 |
| 2026-06-23 15:07:30 | -19.875 | 57.73 | 56.64 | 9.12 | 0.0 | 1.497 | 86.0 |
| 2026-06-23 15:08:00 | -19.867 | 58.06 | 56.95 | 9.17 | 0.0 | 1.515 | 85.8 |
| 2026-06-23 15:08:30 | -19.858 | 58.4 | 57.3 | 9.21 | 0.0 | 1.504 | 85.8 |
| 2026-06-23 15:09:00 | -19.85 | 58.77 | 57.68 | 9.3 | 0.0 | 1.485 | 86.2 |
| 2026-06-23 15:09:30 | -19.842 | 58.72 | 57.59 | 9.18 | 0.0 | 1.503 | 86.5 |
| 2026-06-23 15:10:00 | -19.833 | 58.32 | 57.25 | 9.27 | 0.0 | 1.503 | 86.1 |
| 2026-06-23 15:10:30 | -19.825 | 58.01 | 56.88 | 9.22 | 0.0 | 1.498 | 85.6 |
| 2026-06-23 15:11:00 | -19.817 | 57.69 | 56.6 | 9.23 | 0.0 | 1.497 | 85.7 |
| 2026-06-23 15:11:30 | -19.808 | 57.56 | 56.41 | 9.17 | 0.0 | 1.504 | 86.5 |
| 2026-06-23 15:12:00 | -19.8 | 57.65 | 56.54 | 9.22 | 0.0 | 1.505 | 86.0 |
| 2026-06-23 15:12:30 | -19.792 | 58.35 | 57.19 | 9.17 | 0.0 | 1.503 | 85.5 |
| 2026-06-23 15:13:00 | -19.783 | 60.06 | 58.95 | 9.16 | 0.0 | 1.492 | 86.0 |
| 2026-06-23 15:13:30 | -19.775 | 58.44 | 57.29 | 9.24 | 0.0 | 1.497 | 85.6 |
| 2026-06-23 15:14:00 | -19.767 | 58.45 | 57.34 | 9.18 | 0.0 | 1.487 | 85.8 |
| 2026-06-23 15:14:30 | -19.758 | 58.46 | 57.46 | 9.19 | 0.0 | 1.487 | 85.8 |
| 2026-06-23 15:15:00 | -19.75 | 58.56 | 57.37 | 9.22 | 0.0 | 1.495 | 85.8 |
| 2026-06-23 15:15:30 | -19.742 | 58.59 | 57.46 | 9.18 | 0.0 | 1.491 | 86.1 |
| 2026-06-23 15:16:00 | -19.733 | 58.64 | 57.44 | 9.16 | 0.0 | 1.496 | 86.0 |
| 2026-06-23 15:16:30 | -19.725 | 58.59 | 57.49 | 9.21 | 0.0 | 1.519 | 85.8 |
| 2026-06-23 15:17:00 | -19.717 | 58.67 | 57.51 | 9.21 | 0.0 | 1.503 | 86.1 |
| 2026-06-23 15:20:00 | -19.667 | 58.75 | 57.69 | 9.25 | 0.0 | 1.492 | 86.2 |
| 2026-06-23 15:25:00 | -19.583 | 59.04 | 57.89 | 9.17 | 0.0 | 1.482 | 85.5 |
| 2026-06-23 15:30:00 | -19.5 | 59.24 | 58.15 | 9.22 | 0.0 | 1.492 | 85.8 |
| 2026-06-23 15:35:00 | -19.417 | 59.41 | 58.36 | 9.22 | 0.0 | 1.488 | 85.6 |
| 2026-06-23 15:40:00 | -19.333 | 59.54 | 58.38 | 9.19 | 0.0 | 1.482 | 85.8 |
| 2026-06-23 15:45:00 | -19.25 | 59.68 | 58.55 | 9.2 | 0.0 | 1.505 | 85.4 |
| 2026-06-23 15:50:00 | -19.167 | 59.79 | 58.65 | 9.2 | 0.0 | 1.495 | 85.8 |
| 2026-06-23 15:55:00 | -19.083 | 59.85 | 58.8 | 9.17 | 0.0 | 1.503 | 85.7 |
| 2026-06-23 16:00:00 | -19.0 | 60.03 | 58.92 | 9.16 | 0.0 | 1.524 | 85.6 |
| 2026-06-23 16:05:00 | -18.917 | 60.04 | 59.01 | 9.22 | 0.0 | 1.501 | 85.3 |
| 2026-06-23 16:10:00 | -18.833 | 60.15 | 59.07 | 9.17 | 0.0 | 1.5 | 85.5 |
| 2026-06-23 16:15:00 | -18.75 | 60.21 | 59.1 | 9.17 | 0.0 | 1.502 | 85.2 |
| 2026-06-23 16:20:00 | -18.667 | 60.28 | 59.14 | 9.22 | 0.0 | 1.497 | 85.1 |
| 2026-06-23 16:25:00 | -18.583 | 60.31 | 59.24 | 9.18 | 0.0 | 1.492 | 85.5 |
| 2026-06-23 16:30:00 | -18.5 | 60.36 | 59.23 | 9.19 | 0.0 | 1.497 | 85.0 |
| 2026-06-23 16:35:00 | -18.417 | 60.41 | 59.25 | 9.16 | 0.0 | 1.508 | 85.6 |
| 2026-06-23 16:40:00 | -18.333 | 60.46 | 59.32 | 9.16 | 0.0 | 1.497 | 85.4 |
| 2026-06-23 16:45:00 | -18.25 | 60.45 | 59.32 | 9.16 | 0.0 | 1.488 | 84.5 |
| 2026-06-23 16:50:00 | -18.167 | 60.47 | 59.38 | 9.16 | 0.0 | 1.489 | 85.1 |
| 2026-06-23 16:55:00 | -18.083 | 60.52 | 59.39 | 9.24 | 0.0 | 1.491 | 84.6 |
| 2026-06-23 17:00:00 | -18.0 | 60.55 | 59.44 | 9.17 | 0.0 | 1.499 | 84.8 |
| 2026-06-23 17:05:00 | -17.917 | 60.6 | 59.48 | 9.13 | 0.0 | 1.503 | 84.7 |
| 2026-06-23 17:10:00 | -17.833 | 60.61 | 59.46 | 9.17 | 0.0 | 1.503 | 84.0 |
| 2026-06-23 17:15:00 | -17.75 | 60.62 | 59.51 | 9.22 | 0.0 | 1.509 | 84.4 |
| 2026-06-23 17:20:00 | -17.667 | 60.67 | 59.55 | 9.16 | 0.0 | 1.498 | 84.3 |
| 2026-06-23 17:25:00 | -17.583 | 60.66 | 59.51 | 9.2 | 0.0 | 1.506 | 84.5 |
| 2026-06-23 17:30:00 | -17.5 | 60.69 | 59.55 | 9.17 | 0.0 | 1.502 | 83.8 |
| 2026-06-23 17:35:00 | -17.417 | 60.68 | 59.56 | 9.15 | 0.0 | 1.505 | 84.2 |
| 2026-06-23 17:40:00 | -17.333 | 60.74 | 59.65 | 9.18 | 0.0 | 1.485 | 83.6 |
| 2026-06-23 17:45:00 | -17.25 | 60.74 | 59.58 | 9.17 | 0.0 | 1.509 | 83.7 |
| 2026-06-23 17:50:00 | -17.167 | 60.7 | 59.63 | 9.2 | 0.0 | 1.487 | 83.4 |
| 2026-06-23 17:55:00 | -17.083 | 60.71 | 59.59 | 9.22 | 0.0 | 1.491 | 83.9 |
| 2026-06-23 18:00:00 | -17.0 | 60.81 | 59.61 | 9.2 | 0.0 | 1.506 | 83.5 |
| 2026-06-23 18:05:00 | -16.917 | 60.77 | 59.68 | 9.28 | 0.0 | 1.497 | 84.0 |

… (779 more rows in the original file)

## Warren\_26-209\_site\_survey.dxf

[Open the file](inputs/Warren_26-209_site_survey.dxf) · CAD drawing (DXF), 52 KB

```
Drawing with 103 objects on the layers 0, Defpoints, LOT-LINE, BUILDING, EASEMENT, SEWER, TREE, CURB, FENCE, SPOT-ELEV, WELLS, UTILITY, TEXT, TITLE
Text in the drawing:
N 90°00'00" E   220.00'
172.00'
220.00'
172.00'
RESIDENCE
7 STORY BRICK
CELLAR SLAB EL. 10.5
COMMUNITY CENTER
1 STORY AND CELLAR
CELLAR SLAB EL. 11.8
COMMISSARY
1 STORY, NO CELLAR
FLOOR EL. 21.6
116.0'
102.0'
42.0'
60.0'
74.0'
42.0'
76.0'
42.0'
60.0'
38.0'
10.0'
10.0'
8.0'
12.0'
12.0'
12" SEWER, 20' WIDE EASEMENT TO LOT 41
30" LONDON PLANE
ROOT ZONE R=16'
34" LONDON PLANE
ROOT ZONE R=18'
14' GATE
COURTYARD
LAWN AND PAVERS
PARKING LOT, ASPHALT, 22 SPACES
24' CURB CUT
20.9
21.0
21.2
21.0
20.7
21.1
21.1
21.2
20.8
21.3
TB-1
TW-2
TW-1
OW-1
2" GAS
4" WATER
2" GAS
SUNSWICK COURT   (60 FT WIDE, OVERHEAD WIRES SOUTH SIDE)
12TH STREET   (60 FT WIDE)
LOT 41, 2 STORY BRICK DWELLINGS
NOTES
1. Coordinates in this drawing are feet from the southwest lot corner, x along Sunswick Court, y north.
2. Elevations are NAVD88.
3. Underground lines are from marks and utility plates. Verify before drilling.
4. City easements and structures deeper than 50 ft were not searched and are not shown.
5. Root zones are from the arborist letter of 6/2/2026. No excavation or drilling inside.
SITE SURVEY, SUNSWICK TERRACE
31-58 Sunswick Court, Long Island City, Queens, NY     Block 517, Lot 22
Lot area 37,840 sq ft      Scale 1" = 20' on 11 x 17
Adam Warren, Licensed Land Surveyor      Job 26-209      Surveyed July 7, 2026
N
20 ft
```

## Warren\_26-209\_site\_survey.pdf

[Open the file](inputs/Warren_26-209_site_survey.pdf) · PDF, 28 KB

```
N 90°00'00" E   220.00'
172.00'
220.00'
172.00'
RESIDENCE
7 STORY BRICK
CELLAR SLAB EL. 10.5
COMMUNITY CENTER
1 STORY AND CELLAR
CELLAR SLAB EL. 11.8
COMMISSARY
1 STORY, NO CELLAR
FLOOR EL. 21.6
116.0'
102.0'
42.0'
60.0'
74.0'
42.0'
76.0'
42.0'
60.0'
38.0'
10.0'
10.0'
8.0'
12.0'
12.0'
12" SEWER, 20' WIDE EASEMENT TO LOT 41
30" LONDON PLANE
ROOT ZONE R=16'
34" LONDON PLANE
ROOT ZONE R=18'
14' GATE
COURTYARD
LAWN AND PAVERS
PARKING LOT, ASPHALT, 22 SPACES
24' CURB CUT
20.9
21.0
21.2
21.0
20.7
21.1
21.1
21.2
20.8
21.3
TB-1
TW-2
TW-1
OW-1
2" GAS
4" WATER
2" GAS
SUNSWICK COURT   (60 FT WIDE, OVERHEAD WIRES SOUTH SIDE)
12TH STREET   (60 FT WIDE)
LOT 41, 2 STORY BRICK DWELLINGS
NOTES
1. Coordinates in this drawing are feet from the southwest lot corner, x along Sunswick Court, y north.
2. Elevations are NAVD88.
3. Underground lines are from marks and utility plates. Verify before drilling.
4. City easements and structures deeper than 50 ft were not searched and are not shown.
5. Root zones are from the arborist letter of 6/2/2026. No excavation or drilling inside.
SITE SURVEY, SUNSWICK TERRACE
31-58 Sunswick Court, Long Island City, Queens, NY     Block 517, Lot 22
Lot area 37,840 sq ft      Scale 1" = 20' on 11 x 17
Adam Warren, Licensed Land Surveyor      Job 26-209      Surveyed July 7, 2026
N
20 ft
```
