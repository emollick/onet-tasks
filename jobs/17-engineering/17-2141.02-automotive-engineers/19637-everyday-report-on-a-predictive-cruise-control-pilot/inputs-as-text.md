# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Halvorsen\_Gradeline\_bulletin\_and\_quote\_Q-26-3381.pdf

[Open the file](inputs/Halvorsen_Gradeline_bulletin_and_quote_Q-26-3381.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Halvorsen Powertrain Controls, Columbus, Indiana
Page 1
Gradeline Predictive Cruise
Technical bulletin TB-1174, revision 3
Gradeline adds road-grade preview to the standard cruise control on 2022 and newer tractors with our automated
transmission controller. The driver sets cruise speed as usual. Gradeline compares the truck's GPS position with a
stored grade map and plans speed and gear for the next 1.5 miles.
How it acts
Road ahead
Gradeline action
Approaching a climb
Builds up to 2 mph above set speed before the grade starts. Avoids a downshift where the climb
can be finished in the present gear.
Near the crest
Lets speed fall up to 4 mph below set speed, then uses the descent to recover it.
Descent
Cuts fueling early. Engine brake comes in at set speed plus 4 mph.
Dip between hills
Carries speed through the bottom to start the next climb.
Level road
Works as standard cruise control.
Operating conditions
Item
Value
Minimum speed
40 mph
Map coverage
All US Interstates and divided US highways. Map refresh monthly over the cellular
gateway.
Behind slower traffic
Adaptive cruise takes priority. Gradeline resumes when the lane ahead is clear.
Driver override
Brake, accelerator or cruise switch at any time
Loss of GPS or map
Returns to standard cruise control with a dash message
Status on the data link
On/off setting and active state sent once a second in a proprietary J1939 message
Grades over 5 percent
Speed band narrows to plus or minus 2 mph
Fuel savings reported by customers
Customers have reported savings of 2 to 5 percent against standard cruise control in rolling and mountain country.
Results depend on terrain, traffic, weight and how much of the trip is driven in cruise. These are customer figures.
Halvorsen does not guarantee a saving.

--- page 2 of 2 ---
Halvorsen Powertrain Controls, Columbus, Indiana
Page 2
Quotation Q-26-3381
Date
September 3, 2026
To
Wabash Erie Freight System, Fort Wayne, Indiana. Attention: Kathleen Berry
From
Mei Dubois, Application Engineering, Halvorsen Powertrain Controls
Valid through
December 31, 2026
Item
Description
Unit
Price
1
Gradeline activation. Software licence for the life of the tractor,
loading at your terminal, road check
per tractor, one time
$1,240.00
2
Map and connectivity service, billed yearly
per tractor, per month
$15.50
Prices are the same for any quantity from 1 to 300 tractors.
The licences on your nine pilot tractors are on loan through December 31, 2026. To keep Gradeline on any of them
after that date, items 1 and 2 apply as for any other tractor.
Allow about 45 minutes per tractor for loading and the road check. No parts are needed on tractors that already have
a telematics gateway.
Either side may end the map service with 60 days' notice. Without it the tractor returns to standard cruise control.
Sales tax is not included. Terms: net 45 days.
Mei Dubois
Application Engineering
mei.dubois@halvorsenpowertrain.com
```

## VTR-2026-014\_PCC\_pilot\_plan\_RevB.docx

[Open the file](inputs/VTR-2026-014_PCC_pilot_plan_RevB.docx) · Word document, 40 KB

| **Plan no.** | **Revision**    | **Prepared by** | **Approved by** |
|--------------|-----------------|-----------------|-----------------|
| VTR-2026-014 | B, May 20, 2026 | Samir Cole      | Kathleen Berry  |

#### 1. Purpose

Our linehaul tractors hold a fixed cruise speed. Predictive cruise control uses GPS position and stored road grade to adjust that speed and the gear ahead of each hill. The supplier quotes fuel savings from other fleets on other roads. This pilot measures what the feature does on our lanes, with our drivers and our doubles.

The Equipment Council will use the result to decide which linehaul lanes get the feature in fiscal 2027.

#### 2. Questions

1.  How much fuel does predictive cruise save, and how does that depend on terrain?

2.  Does it lengthen running time?

3.  How much do drivers use it, and does it change how often they brake?

4.  Which linehaul lanes would meet the Council's tests in section 7?

#### 3. Lanes and tractors

Nine tractors, three on each of three lanes. Each makes one round trip a night, Monday through Friday, with its bid driver. All nine have the same engine, transmission and axle ratio.

| **Lane** | **Terminals**                  | **One-way miles** | **Terrain**                              | **Tractors (group)**            |
|----------|--------------------------------|-------------------|------------------------------------------|---------------------------------|
| FTW-RIC  | Fort Wayne IN to Richfield OH  | 213.3             | Flat, rolling at the east end            | 61402 (A), 61407 (B), 61409 (A) |
| FTW-LOU  | Fort Wayne IN to Louisville KY | 221.2             | Flat, rolling in southern Indiana        | 61415 (B), 61418 (A), 61421 (B) |
| CIN-KNX  | Sharonville OH to Knoxville TN | 261.0             | Rolling to London KY area, then mountain | 61427 (A), 61430 (B), 61434 (A) |

#### 4. Schedule

Twelve weeks, June 1 to August 21, 2026. Predictive cruise is switched on or off by tractor for a full week at a time, so every tractor and driver is compared with itself and both groups see the same weather. With the feature off, the driver has standard cruise control.

| **Week** | **Starts** | **Group A** | **Group B** | **Week** | **Starts** | **Group A** | **Group B** |
|----------|------------|-------------|-------------|----------|------------|-------------|-------------|
| 1        | Jun 1      | On          | Off         | 7        | Jul 13     | On          | Off         |
| 2        | Jun 8      | Off         | On          | 8        | Jul 20     | Off         | On          |
| 3        | Jun 15     | On          | Off         | 9        | Jul 27     | On          | Off         |
| 4        | Jun 22     | Off         | On          | 10       | Aug 3      | Off         | On          |
| 5        | Jun 29     | On          | Off         | 11       | Aug 10     | On          | Off         |
| 6        | Jul 6      | Off         | On          | 12       | Aug 17     | Off         | On          |

The controller broadcasts whether the feature is on. Where the logged setting differs from this schedule, use the logged setting.

#### 5. Data

The telematics gateway records the J1939 bus at 1 Hz. Fuel comes from the engine's high-resolution fuel counter. Each lane is divided into geofenced segments, classed flat, rolling or mountain from map grade data. The export gives one file by leg and one by segment.

A leg is left out of the analysis if any of these apply:

- the tractor is not one of the nine pilot tractors

- the feature was not in one setting for the whole leg

- data coverage is under 95 percent

- leg distance is more than 3 percent above or below the one-way miles in section 3

- an active DPF regeneration took place

#### 6. Analysis

Compare fuel in gallons per 100 miles, on against off, for each terrain class and for each lane. Loads and weather will not split evenly between on and off weeks, so check the result with gross weight and ambient temperature accounted for. The analyst chooses the method. Give a 95 percent confidence interval with every fuel saving. Legs run by the same tractor in the same week are not independent of each other, and the interval should allow for that.

Report savings as driven, with the share of time drivers actually used the feature. Do not scale them up to full use.

#### 7. Council tests for a lane

Agreed with the Equipment Council on May 13, 2026. A lane gets the feature if it meets all three.

> **Test 1. Fuel.** Savings are credited only on terrain classes where the pilot shows a saving at 95 percent confidence. Other terrain is credited at zero.
>
> **Test 2. Running time.** Average running time over the lane is no more than 1.0 percent longer with the feature on.
>
> **Test 3. Payback.** Simple payback is 18 months or less per tractor: activation price divided by yearly fuel saving less yearly service charge.

For lanes outside the pilot, apply the pilot results by terrain class to the lane's miles in each class.

#### 8. Reporting

A report to the Equipment Council, with the analysis workbook behind it, by the end of September 2026.

## driver\_comments.eml

[Open the file](inputs/driver_comments.eml) · email, 2 KB

```
From: Angela Mendez <angela.mendez@wabasheriefreight.com>
To: Adaeze Turner <adaeze.turner@wabasheriefreight.com>
Cc: Kathleen Berry <kathleen.berry@wabasheriefreight.com>
Date: Wed, 02 Sep 2026 15:42:10 -0400
Subject: Driver comments on predictive cruise

Hi Adaeze,

Here is what the drivers told me. I rode along or caught each of them at
the window the week after the pilot ended, and I wrote it down as close
to their words as I could. They were good sports about the weekly
switching.

FTW-RIC
D-2207 (61402): Couldn't tell you most nights whether it was on. East
  of Sandusky you notice it a bit.
D-1964 (61407): Fine. It quit on me once in July and came back when I
  cycled the key. No complaints.
D-3015 (61409): I run cruise all night anyway, so no difference to me.
  Wouldn't miss it, wouldn't mind it.

FTW-LOU
D-2581 (61415): Likes it below Scottsburg. Takes the hills the way I
  would with my foot.
D-2740 (61418): Good on the rollers. On 465 it doesn't matter, you're
  in traffic.
D-1733 (61421): When it lets the speed drop over the top of a hill, cars
  dive in front of me. I take it off when there's traffic around.

CIN-KNX
D-2866 (61427): Best thing on the truck. Shifts less, and I'm not on the
  brakes as much coming down into Tennessee.
D-1882 (61430): It lets the truck run out further on the downhills than
  I'm comfortable with, with two trailers behind me. I shut it off
  south of London and drive it myself.
D-3102 (61434): Took a week to trust it on Jellico. Now I leave it on.
  Lost the map once in August.
D-3291 (relief): Nobody showed me how it worked the first night. Once
  somebody did, it was fine.

A couple of them asked when they'll hear what happens next, so I told
them after the Council meets.

Thanks for taking this on,
Angela

Angela Mendez
Linehaul Operations Manager
Wabash Erie Freight System
```

## fy27\_linehaul\_lanes.xlsx

[Open the file](inputs/fy27_linehaul_lanes.xlsx) · Excel workbook, 8 KB

**Sheet: Lanes**

| Linehaul lanes with predictive-capable tractors, FY27 plan |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Terrain miles use the same map data and class limits as the pilot segments. S. Andrews, Linehaul Planning, 09/09/2026 |   |   |   |   |   |   |   |   |
| Lane | Terminals | One-way miles, Flat | One-way miles, Rolling | One-way miles, Mountain | One-way miles, total | Round trips per week | Tractors assigned | Of those, predictive-capable |
| FTW-RIC | Fort Wayne IN - Richfield OH | 158 | 55 | 0 | 213 | 45 | 9 | 9 |
| FTW-LOU | Fort Wayne IN - Louisville KY | 148 | 73 | 0 | 221 | 40 | 8 | 8 |
| CIN-KNX | Sharonville OH - Knoxville TN | 0 | 135 | 126 | 261 | 60 | 12 | 12 |
| FTW-CHH | Fort Wayne IN - Chicago Heights IL | 146 | 0 | 0 | 146 | 90 | 12 | 9 |
| FTW-ROM | Fort Wayne IN - Romulus MI | 138 | 17 | 0 | 155 | 50 | 7 | 7 |
| FTW-GRR | Fort Wayne IN - Grand Rapids MI | 118 | 54 | 0 | 172 | 35 | 6 | 4 |
| FTW-CIN | Fort Wayne IN - Sharonville OH | 121 | 42 | 0 | 163 | 70 | 10 | 10 |
| IND-PNB | Indianapolis IN - Pontoon Beach IL | 187 | 48 | 0 | 235 | 55 | 11 | 8 |
| IND-NSH | Indianapolis IN - Nashville TN | 78 | 174 | 36 | 288 | 50 | 10 | 10 |
| CMH-CRW | Columbus OH - Charleston WV | 58 | 66 | 38 | 162 | 40 | 5 | 5 |
| CRW-CLT | Charleston WV - Charlotte NC | 14 | 92 | 157 | 263 | 30 | 6 | 6 |
| KNX-ATL | Knoxville TN - Atlanta GA | 12 | 148 | 54 | 214 | 45 | 9 | 6 |
| RIC-CAR | Richfield OH - Carlisle PA | 8 | 142 | 143 | 293 | 75 | 15 | 15 |
| RIC-NST | Richfield OH - New Stanton PA | 21 | 83 | 24 | 128 | 50 | 5 | 5 |
| RIC-BUF | Richfield OH - Buffalo NY | 139 | 74 | 0 | 213 | 40 | 8 | 5 |
| CAR-SBR | Carlisle PA - South Brunswick NJ | 41 | 112 | 14 | 167 | 80 | 10 | 10 |
| PNB-KCY | Pontoon Beach IL - Kansas City MO | 44 | 207 | 0 | 251 | 50 | 10 | 7 |
| CHH-OAK | Chicago Heights IL - Oak Creek WI | 93 | 11 | 0 | 104 | 60 | 6 | 3 |
| Total |   |   |   |   |   | 965 | 159 | 139 |

**Sheet: Planning values**

| Planning values |   |   |   |
|---|---|---|---|
| Item | Value | Unit | Note |
| Diesel price, FY27 budget | 3.92 | \$/gal | Net of fuel tax credits. J. Sanders, Finance, 09/02/2026 |
| Operating weeks per year | 51 | weeks | Allows for holidays |
| Round trips | Spread evenly |   | Every tractor assigned to a lane takes an equal share of its round trips, capable or not |
| Predictive-capable | 2022 or newer | model year | Automated transmission and telematics gateway fitted. Older tractors cannot take the software |
| Fleet changes in FY27 | None planned |   | Assignments hold for the year |

## pcc\_pilot\_legs.csv

[Open the file](inputs/pcc_pilot_legs.csv) · CSV table, 94 KB

| leg\_id | depart\_local | tractor | driver\_id | lane | direction | gcw\_kg | amb\_temp\_c | distance\_km | fuel\_l | run\_time\_s | pcc\_mode | regen\_active\_s | data\_coverage\_pct |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LH418201 | 2026-06-01 20:55 | 61402 | D-2207 | FTW-RIC | OUT | 27010 | 17.7 | 343.18 | 104.85 | 12268 | ON | 0 | 99.7 |
| LH418208 | 2026-06-02 01:26 | 61402 | D-2207 | FTW-RIC | IN | 23580 | 14.6 | 342.86 | 99.92 | 12154 | ON | 0 | 99.4 |
| LH418214 | 2026-06-01 21:03 | 61407 | D-1964 | FTW-RIC | OUT | 30480 | 17 | 342.69 | 119.1 | 12113 | OFF | 0 | 99.3 |
| LH418216 | 2026-06-02 01:54 | 61407 | D-1964 | FTW-RIC | IN | 26590 | 14.6 | 343.44 | 104.23 | 12103 | OFF | 0 | 99.6 |
| LH418224 | 2026-06-01 20:18 | 61409 | D-3015 | FTW-RIC | OUT | 28600 | 18.3 | 343.11 | 111.28 | 12200 | ON | 0 | 99.2 |
| LH418225 | 2026-06-02 01:07 | 61409 | D-3015 | FTW-RIC | IN | 27680 | 14.7 | 343.16 | 104.02 | 12266 | ON | 0 | 99.6 |
| LH418227 | 2026-06-01 20:54 | 61415 | D-2581 | FTW-LOU | OUT | 27990 | 17.7 | 355.94 | 119.73 | 12783 | OFF | 0 | 99.7 |
| LH418234 | 2026-06-02 01:32 | 61415 | D-2581 | FTW-LOU | IN | 30660 | 13.8 | 355.73 | 120.06 | 12761 | OFF | 0 | 99.3 |
| LH418242 | 2026-06-01 21:21 | 61418 | D-2740 | FTW-LOU | OUT | 29680 | 16.9 | 356.17 | 119.05 | 12938 | ON | 0 | 99.2 |
| LH418246 | 2026-06-02 02:19 | 61418 | D-2740 | FTW-LOU | IN | 26890 | 14.5 | 355.89 | 113.03 | 12933 | ON | 0 | 99.8 |
| LH418251 | 2026-06-01 21:15 | 61421 | D-1733 | FTW-LOU | OUT | 30060 | 17.2 | 356.14 | 123.92 | 13419 | OFF | 0 | 99.2 |
| LH418258 | 2026-06-02 01:53 | 61421 | D-1733 | FTW-LOU | IN | 26910 | 14.2 | 356.42 | 111.41 | 12822 | OFF | 0 | 99.7 |
| LH418260 | 2026-06-01 21:15 | 61427 | D-2866 | CIN-KNX | OUT | 34140 | 18.2 | 420.14 | 176.07 | 15747 | ON | 0 | 99.3 |
| LH418267 | 2026-06-02 02:34 | 61427 | D-2866 | CIN-KNX | IN | 27880 | 15.2 | 419.97 | 146.64 | 15720 | ON | 0 | 99.5 |
| LH418270 | 2026-06-01 21:23 | 61430 | D-1882 | CIN-KNX | OUT | 29830 | 18.3 | 419.67 | 164.75 | 15904 | OFF | 0 | 99.1 |
| LH418273 | 2026-06-02 03:11 | 61430 | D-1882 | CIN-KNX | IN | 29490 | 14.6 | 420.04 | 164.85 | 15927 | OFF | 0 | 99.1 |
| LH418278 | 2026-06-01 21:25 | 61434 | D-3102 | CIN-KNX | OUT | 32020 | 18.3 | 419.45 | 162.38 | 15713 | ON | 0 | 98.8 |
| LH418281 | 2026-06-02 02:49 | 61434 | D-3102 | CIN-KNX | IN | 24180 | 14.6 | 419.89 | 132.49 | 16904 | ON | 0 | 99.9 |
| LH418283 | 2026-06-02 20:44 | 61402 | D-2207 | FTW-RIC | OUT | 29760 | 21.2 | 343.18 | 110.54 | 12120 | ON | 0 | 99.8 |
| LH418284 | 2026-06-03 00:53 | 61402 | D-2207 | FTW-RIC | IN | 27380 | 17.6 | 344.04 | 108.44 | 12207 | ON | 0 | 99.9 |
| LH418290 | 2026-06-02 20:19 | 61407 | D-1964 | FTW-RIC | OUT | 30750 | 20.9 | 343.21 | 108.32 | 12173 | OFF | 0 | 99.9 |
| LH418292 | 2026-06-03 00:46 | 61407 | D-1964 | FTW-RIC | IN | 26270 | 17.4 | 244.05 | 81.06 | 8624 | OFF | 0 | 84.8 |
| LH418295 | 2026-06-02 21:02 | 61409 | D-3015 | FTW-RIC | OUT | 32300 | 23.4 | 343.27 | 117.04 | 12268 | ON | 0 | 99.8 |
| LH418301 | 2026-06-03 01:57 | 61409 | D-3015 | FTW-RIC | IN | 26590 | 19 | 343.82 | 107.43 | 12301 | ON | 0 | 99.1 |
| LH418306 | 2026-06-02 21:18 | 61415 | D-2581 | FTW-LOU | OUT | 32000 | 21.5 | 355.78 | 120.34 | 12990 | OFF | 0 | 99.7 |
| LH418311 | 2026-06-03 01:50 | 61415 | D-2581 | FTW-LOU | IN | 26250 | 16.1 | 356.67 | 113.94 | 12792 | OFF | 0 | 99.7 |
| LH418315 | 2026-06-02 21:04 | 61418 | D-2740 | FTW-LOU | OUT | 29770 | 21.6 | 355.95 | 111.37 | 12774 | ON | 0 | 99.7 |
| LH418319 | 2026-06-03 01:28 | 61418 | D-2740 | FTW-LOU | IN | 24900 | 18 | 355.95 | 105.85 | 12966 | ON | 0 | 99.5 |
| LH418320 | 2026-06-02 20:16 | 61421 | D-1733 | FTW-LOU | OUT | 28910 | 21.1 | 356.09 | 115.45 | 12778 | OFF | 0 | 99.6 |
| LH418324 | 2026-06-03 00:35 | 61421 | D-1733 | FTW-LOU | IN | 23690 | 17.3 | 356.45 | 103.39 | 12821 | OFF | 0 | 99.5 |
| LH418326 | 2026-06-02 20:54 | 61427 | D-2866 | CIN-KNX | OUT | 31980 | 22.3 | 420.17 | 160.39 | 15752 | ON | 0 | 99.9 |
| LH418329 | 2026-06-03 02:48 | 61427 | D-2866 | CIN-KNX | IN | 28180 | 18.6 | 420.06 | 150.67 | 15694 | ON | 0 | 99.8 |
| LH418331 | 2026-06-02 20:42 | 61430 | D-1882 | CIN-KNX | OUT | 33270 | 21.7 | 420.18 | 179.71 | 15684 | OFF | 0 | 99.8 |
| LH418336 | 2026-06-03 02:28 | 61430 | D-1882 | CIN-KNX | IN | 27730 | 19.7 | 420.24 | 156.06 | 15588 | OFF | 0 | 99.4 |
| LH418340 | 2026-06-02 21:08 | 61434 | D-3102 | CIN-KNX | OUT | 35610 | 21.6 | 420.18 | 168.14 | 15683 | ON | 0 | 99.6 |
| LH418348 | 2026-06-03 02:24 | 61434 | D-3102 | CIN-KNX | IN | 24390 | 19.3 | 419.86 | 143.97 | 15696 | ON | 0 | 99.9 |
| LH418352 | 2026-06-03 20:23 | 61407 | D-1964 | FTW-RIC | OUT | 25410 | 13.2 | 342.99 | 108.97 | 12201 | OFF | 0 | 99.8 |
| LH418354 | 2026-06-04 01:10 | 61407 | D-1964 | FTW-RIC | IN | 25580 | 11.2 | 343.28 | 107.85 | 12118 | OFF | 0 | 99.3 |
| LH418358 | 2026-06-03 20:29 | 61409 | D-3015 | FTW-RIC | OUT | 29060 | 13.4 | 344.32 | 115.93 | 12257 | ON | 0 | 99.8 |
| LH418359 | 2026-06-04 01:06 | 61409 | D-3015 | FTW-RIC | IN | 26150 | 11.2 | 343.41 | 104.84 | 12160 | ON | 0 | 99.9 |
| LH418362 | 2026-06-03 20:20 | 61415 | D-2581 | FTW-LOU | OUT | 30660 | 14.4 | 356.24 | 125.25 | 12785 | OFF | 0 | 99.6 |
| LH418367 | 2026-06-04 01:11 | 61415 | D-2581 | FTW-LOU | IN | 22500 | 11.5 | 355.92 | 109.3 | 12815 | OFF | 0 | 99.6 |
| LH418372 | 2026-06-03 21:18 | 61418 | D-2740 | FTW-LOU | OUT | 32180 | 15.1 | 355.86 | 121.6 | 13307 | ON | 0 | 99.5 |
| LH418379 | 2026-06-04 01:53 | 61418 | D-2740 | FTW-LOU | IN | 25760 | 11.4 | 356.31 | 109.63 | 12945 | ON | 0 | 99.6 |
| LH418386 | 2026-06-03 20:59 | 61421 | D-1733 | FTW-LOU | OUT | 23140 | 13.5 | 356.01 | 103.16 | 12945 | OFF | 0 | 99.2 |
| LH418387 | 2026-06-04 01:46 | 61421 | D-1733 | FTW-LOU | IN | 26190 | 9.9 | 356.72 | 108.71 | 13255 | OFF | 0 | 99.4 |
| LH418393 | 2026-06-03 20:59 | 61427 | D-2866 | CIN-KNX | OUT | 28640 | 14.5 | 419.87 | 158.37 | 15669 | ON | 0 | 99.3 |
| LH418398 | 2026-06-04 02:17 | 61427 | D-2866 | CIN-KNX | IN | 26680 | 11 | 420.03 | 151.42 | 15633 | ON | 0 | 99.8 |
| LH418402 | 2026-06-03 20:31 | 61430 | D-1882 | CIN-KNX | OUT | 30360 | 15.1 | 419.93 | 166.28 | 15626 | OFF | 0 | 99.5 |
| LH418405 | 2026-06-04 02:18 | 61430 | D-1882 | CIN-KNX | IN | 27230 | 11.2 | 420.41 | 164.03 | 16264 | OFF | 0 | 99.8 |
| LH418410 | 2026-06-03 20:44 | 61434 | D-3102 | CIN-KNX | OUT | 34540 | 13.9 | 420.65 | 164.03 | 15667 | ON | 0 | 99.2 |
| LH418414 | 2026-06-04 02:38 | 61434 | D-3102 | CIN-KNX | IN | 27180 | 10.7 | 420.45 | 156.65 | 15695 | ON | 0 | 99.8 |
| LH418420 | 2026-06-04 20:51 | 61402 | D-2207 | FTW-RIC | OUT | 31700 | 20.5 | 343.2 | 110.7 | 12198 | ON | 0 | 99.2 |
| LH418427 | 2026-06-05 01:06 | 61402 | D-2207 | FTW-RIC | IN | 30180 | 18 | 343.28 | 114.67 | 12211 | ON | 0 | 99.3 |
| LH418431 | 2026-06-04 21:20 | 61407 | D-1964 | FTW-RIC | OUT | 31020 | 20.8 | 342.7 | 114.05 | 12255 | OFF | 0 | 99.7 |
| LH418439 | 2026-06-05 01:45 | 61407 | D-1964 | FTW-RIC | IN | 26450 | 19.1 | 343.17 | 99.81 | 12112 | OFF | 0 | 99.4 |
| LH418447 | 2026-06-04 21:20 | 61409 | D-3015 | FTW-RIC | OUT | 29300 | 20.2 | 343.47 | 112.92 | 12155 | ON | 0 | 99.1 |
| LH418449 | 2026-06-05 01:48 | 61409 | D-3015 | FTW-RIC | IN | 28070 | 18.9 | 343.86 | 108.28 | 12168 | ON | 0 | 93.9 |
| LH418456 | 2026-06-04 20:48 | 61415 | D-2581 | FTW-LOU | OUT | 29440 | 21.5 | 356.58 | 122.35 | 12816 | OFF | 1504 | 99.8 |

… (981 more rows in the original file)

## pcc\_pilot\_reference.xlsx

[Open the file](inputs/pcc_pilot_reference.xlsx) · Excel workbook, 11 KB

**Sheet: Fields**

| Field definitions: pcc\_pilot\_legs.csv and pcc\_pilot\_segments.csv |   |   |   |   |
|---|---|---|---|---|
| Export pulled 08/31/2026, D. Begay. Terminal yard moves are outside the geofences and are not in either file. |   |   |   |   |
| File | Field | Meaning | Unit | Source |
| legs | leg\_id | Linehaul dispatch leg number |   | Dispatch |
| legs | depart\_local | Gate-out time at the departing terminal, local | yyyy-mm-dd hh:mm | Gateway GPS |
| legs | tractor | Unit number |   | Dispatch |
| legs | driver\_id | Driver on the leg |   | Dispatch |
| legs | lane | Lane code. See Segments tab |   | Dispatch |
| legs | direction | OUT = away from the tractor's home terminal, IN = back to it |   | Dispatch |
| legs | gcw\_kg | Gross combination weight, average of the estimate broadcast while rolling | kg | J1939 SPN 1760 |
| legs | amb\_temp\_c | Ambient air temperature, leg average | deg C | J1939 SPN 171 |
| legs | distance\_km | Sum of the segments received | km | J1939 SPN 917 |
| legs | fuel\_l | Sum of the segments received | L | J1939 SPN 5054 |
| legs | run\_time\_s | Sum of the segments received | s | Gateway clock |
| legs | pcc\_mode | ON or OFF as broadcast by the engine controller through the leg. MIXED = changed during the leg |   | Supplier proprietary message |
| legs | regen\_active\_s | Time with an active DPF regeneration under way | s | J1939 SPN 3700 |
| legs | data\_coverage\_pct | Share of expected 1 Hz records received | % | Gateway |
| segments | leg\_id | Matches the legs file |   |   |
| segments | seg\_id | Geofenced segment. Same ID in both directions. See Segments tab |   | Gateway GPS |
| segments | distance\_km | Hi-res vehicle distance, exit minus entry | km | J1939 SPN 917 |
| segments | fuel\_l | Hi-res total fuel used, exit minus entry. Includes fuel used for an active regeneration | L | J1939 SPN 5054 |
| segments | run\_time\_s | Segment entry to segment exit | s | Gateway clock |
| segments | cruise\_active\_s | Time with cruise control active, predictive or standard | s | J1939 SPN 595 |
| segments | pcc\_active\_s | Time with predictive cruise holding or adjusting the set speed. Part of cruise\_active\_s | s | Supplier proprietary message |
| segments | brake\_apps | Service brake applications | count | J1939 SPN 597 |

**Sheet: Segments**

| Geofenced segments, in outbound order |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Class from map grade data: Flat under 10% of miles at 1.5% or steeper, Rolling 10% to 35%, Mountain over 35%. |   |   |   |   |   |   |
| Segment | Lane | Description | Miles | Terrain class | % of miles at 1.5% grade or steeper | Steepest grade, % |
| R1 | FTW-RIC | US-24, Fort Wayne (I-469) to Napoleon OH | 61.8 | Flat | 1.9 | 1.6 |
| R2 | FTW-RIC | US-24, Napoleon OH to Maumee OH (I-80/90) | 37.4 | Flat | 2.6 | 1.9 |
| R3 | FTW-RIC | I-80/90, Exit 59 Maumee to Exit 118 Sandusky | 58.9 | Flat | 3.1 | 2 |
| R4 | FTW-RIC | I-80/90, Exit 118 Sandusky to Exit 173 Richfield | 55.2 | Rolling | 16.8 | 2.8 |
| L1 | FTW-LOU | I-69, Fort Wayne (I-469) to Exit 234 Daleville | 61.5 | Flat | 2.4 | 1.8 |
| L2 | FTW-LOU | I-69 / I-465, Exit 234 Daleville to I-65 Southport | 48.7 | Flat | 4 | 2.1 |
| L3 | FTW-LOU | I-65, Southport to Exit 68 Columbus IN | 37.6 | Flat | 3.3 | 2 |
| L4 | FTW-LOU | I-65, Exit 68 Columbus IN to Exit 29 Scottsburg | 39.1 | Rolling | 14.2 | 2.7 |
| L5 | FTW-LOU | I-65, Exit 29 Scottsburg to Louisville terminal | 34.3 | Rolling | 22.5 | 3.2 |
| K1 | CIN-KNX | I-75, Sharonville OH to Exit 171 Walton KY | 36.2 | Rolling | 24.9 | 4 |
| K2 | CIN-KNX | I-75, Exit 171 Walton to Exit 126 Georgetown | 45.1 | Rolling | 29.7 | 3.4 |
| K3 | CIN-KNX | I-75, Exit 126 Georgetown to Exit 87 Richmond | 39 | Rolling | 26.3 | 3.3 |
| K4 | CIN-KNX | I-75, Exit 87 Richmond to Exit 41 London | 46 | Mountain | 41.6 | 4.6 |
| K5 | CIN-KNX | I-75, Exit 41 London to TN state line | 41.2 | Mountain | 44.8 | 4.9 |
| K6 | CIN-KNX | I-75, TN state line to Exit 122 Norris | 38.9 | Mountain | 58.3 | 5.4 |
| K7 | CIN-KNX | I-75, Exit 122 Norris to Knoxville terminal | 14.6 | Rolling | 27.1 | 3.5 |

**Sheet: Tractors**

| Pilot tractors |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Tractor | Home terminal | Lane | Group | Bid driver | Model year | Configuration | Engine / transmission | Odometer 05/29/2026, mi |
| 61402 | Fort Wayne IN | FTW-RIC | A | D-2207 | 2024 | 6x2 day cab, doubles | 12.8 L, 430 hp / 12-speed AMT, 2.47 axle | 241870 |
| 61407 | Fort Wayne IN | FTW-RIC | B | D-1964 | 2024 | 6x2 day cab, doubles | 12.8 L, 430 hp / 12-speed AMT, 2.47 axle | 236415 |
| 61409 | Fort Wayne IN | FTW-RIC | A | D-3015 | 2025 | 6x2 day cab, doubles | 12.8 L, 430 hp / 12-speed AMT, 2.47 axle | 118902 |
| 61415 | Fort Wayne IN | FTW-LOU | B | D-2581 | 2024 | 6x2 day cab, doubles | 12.8 L, 430 hp / 12-speed AMT, 2.47 axle | 251334 |
| 61418 | Fort Wayne IN | FTW-LOU | A | D-2740 | 2025 | 6x2 day cab, doubles | 12.8 L, 430 hp / 12-speed AMT, 2.47 axle | 122768 |
| 61421 | Fort Wayne IN | FTW-LOU | B | D-1733 | 2024 | 6x2 day cab, doubles | 12.8 L, 430 hp / 12-speed AMT, 2.47 axle | 247019 |
| 61427 | Sharonville OH | CIN-KNX | A | D-2866 | 2025 | 6x2 day cab, doubles | 12.8 L, 430 hp / 12-speed AMT, 2.47 axle | 131556 |
| 61430 | Sharonville OH | CIN-KNX | B | D-1882 | 2024 | 6x2 day cab, doubles | 12.8 L, 430 hp / 12-speed AMT, 2.47 axle | 262480 |
| 61434 | Sharonville OH | CIN-KNX | A | D-3102 | 2025 | 6x2 day cab, doubles | 12.8 L, 430 hp / 12-speed AMT, 2.47 axle | 127093 |

**Sheet: Pilot log**

| Pilot log |   |   |   |
|---|---|---|---|
| Date | Unit / lane | Entry | By |
| 2026-05-28 | All | Predictive cruise software loaded and checked on all nine pilot tractors at Fort Wayne and Sharonville. Road speed limits left at 65 pedal / 67 cruise. | S. Cole |
| 2026-06-01 | All | Pilot start. Group A on, Group B off. | S. Cole |
| 2026-06-17 | 61418 | Found still switched off from the week before. Switched on Wednesday before dispatch. Monday and Tuesday ran off. | S. Cole |
| 2026-07-03 | All | No linehaul, holiday. | A. Mendez |
| 2026-07-07 | Various | Gateway firmware pushed overnight. Several units dropped records while it loaded. | D. Begay |
| 2026-07-13 | 61427 | In shop all week for EGR cooler. Substitute 61390 covered the run. 61390 is a 2021 tractor without predictive cruise. | A. Mendez |
| 2026-07-22 | 61407 | Driver reports predictive cruise dropped out on the return leg. Came back after key cycle. | S. Cole |
| 2026-07-25 | 61409 | Steer tires replaced, same make and model. | Shop |
| 2026-08-04 | CIN-KNX | I-75 closed in Rockcastle County. Detour on the 4th both ways and outbound on the 5th. | A. Mendez |
| 2026-08-11 | 61434 | Map service lost contact outbound, predictive cruise off for the rest of the leg. Supplier reset it from their end. | S. Cole |
| 2026-08-21 | All | Last night of the pilot. | S. Cole |
| 2026-08-31 |   | Export pulled for the full pilot. | D. Begay |

## pcc\_pilot\_segments.csv

[Open the file](inputs/pcc_pilot_segments.csv) · CSV table, 217 KB

| leg\_id | seg\_id | distance\_km | fuel\_l | run\_time\_s | cruise\_active\_s | pcc\_active\_s | brake\_apps |
|---|---|---|---|---|---|---|---|
| LH418201 | R1 | 99.6 | 30.1 | 3542 | 2901 | 2806 | 4 |
| LH418201 | R2 | 60.02 | 18.16 | 2180 | 1459 | 1404 | 3 |
| LH418201 | R3 | 94.71 | 28.6 | 3394 | 3074 | 2995 | 2 |
| LH418201 | R4 | 88.85 | 27.99 | 3152 | 2346 | 2270 | 11 |
| LH418208 | R4 | 88.61 | 26.25 | 3143 | 2217 | 2203 | 4 |
| LH418208 | R3 | 94.76 | 27.58 | 3290 | 2918 | 2801 | 7 |
| LH418208 | R2 | 60.21 | 17.52 | 2219 | 1790 | 1731 | 5 |
| LH418208 | R1 | 99.28 | 28.57 | 3502 | 2943 | 2825 | 5 |
| LH418214 | R1 | 99.51 | 34.01 | 3535 | 2712 | 0 | 1 |
| LH418214 | R2 | 60.09 | 20.41 | 2178 | 1966 | 0 | 3 |
| LH418214 | R3 | 94.66 | 32.37 | 3320 | 2761 | 0 | 4 |
| LH418214 | R4 | 88.43 | 32.31 | 3080 | 2393 | 0 | 16 |
| LH418216 | R4 | 88.7 | 28.96 | 3101 | 2555 | 0 | 7 |
| LH418216 | R3 | 94.94 | 29.14 | 3302 | 2280 | 0 | 5 |
| LH418216 | R2 | 60.35 | 18.37 | 2182 | 1760 | 0 | 1 |
| LH418216 | R1 | 99.45 | 27.76 | 3518 | 3412 | 0 | 4 |
| LH418224 | R1 | 99.43 | 31.64 | 3519 | 2631 | 2558 | 3 |
| LH418224 | R2 | 60.18 | 19.35 | 2192 | 1702 | 1690 | 2 |
| LH418224 | R3 | 94.88 | 29.44 | 3369 | 2556 | 2480 | 6 |
| LH418224 | R4 | 88.62 | 30.85 | 3120 | 2086 | 2054 | 6 |
| LH418225 | R4 | 88.84 | 26.2 | 3159 | 2551 | 2527 | 8 |
| LH418225 | R3 | 94.54 | 28.33 | 3280 | 2454 | 2354 | 5 |
| LH418225 | R2 | 60.09 | 18.79 | 2243 | 1724 | 1686 | 1 |
| LH418225 | R1 | 99.69 | 30.7 | 3584 | 3046 | 2951 | 7 |
| LH418227 | L1 | 98.65 | 32.51 | 3420 | 2540 | 0 | 2 |
| LH418227 | L2 | 78.38 | 26.55 | 2981 | 2232 | 0 | 2 |
| LH418227 | L3 | 60.48 | 19.89 | 2100 | 1568 | 0 | 2 |
| LH418227 | L4 | 63.04 | 21.15 | 2195 | 1464 | 0 | 2 |
| LH418227 | L5 | 55.39 | 19.63 | 2087 | 1324 | 0 | 3 |
| LH418234 | L5 | 55.32 | 19.42 | 2021 | 1214 | 0 | 4 |
| LH418234 | L4 | 62.82 | 21.62 | 2195 | 1558 | 0 | 8 |
| LH418234 | L3 | 60.71 | 19.95 | 2105 | 1328 | 0 | 5 |
| LH418234 | L2 | 78.23 | 26.72 | 3023 | 2336 | 0 | 5 |
| LH418234 | L1 | 98.65 | 32.35 | 3417 | 2858 | 0 | 8 |
| LH418242 | L1 | 99.05 | 32.74 | 3440 | 2689 | 2633 | 3 |
| LH418242 | L2 | 78.04 | 26.41 | 3072 | 2511 | 2432 | 5 |
| LH418242 | L3 | 60.57 | 19.24 | 2105 | 1584 | 1565 | 3 |
| LH418242 | L4 | 63.09 | 21.16 | 2256 | 1820 | 1769 | 7 |
| LH418242 | L5 | 55.42 | 19.5 | 2065 | 1362 | 1319 | 6 |
| LH418246 | L5 | 55.08 | 18.49 | 2053 | 1648 | 1629 | 4 |
| LH418246 | L4 | 63.11 | 19.98 | 2267 | 1756 | 1723 | 6 |
| LH418246 | L3 | 60.5 | 18.2 | 2125 | 1927 | 1850 | 5 |
| LH418246 | L2 | 78.4 | 25.72 | 2979 | 2112 | 2059 | 1 |
| LH418246 | L1 | 98.8 | 30.64 | 3509 | 2721 | 2625 | 6 |
| LH418251 | L1 | 99.01 | 34.47 | 3879 | 2477 | 0 | 5 |
| LH418251 | L2 | 78.35 | 26.64 | 3039 | 2039 | 0 | 7 |
| LH418251 | L3 | 60.33 | 20.03 | 2094 | 1457 | 0 | 3 |
| LH418251 | L4 | 63.04 | 22.42 | 2213 | 1195 | 0 | 7 |
| LH418251 | L5 | 55.41 | 20.36 | 2194 | 1246 | 0 | 6 |
| LH418258 | L5 | 54.94 | 18.14 | 2038 | 1210 | 0 | 3 |
| LH418258 | L4 | 63.39 | 20.7 | 2212 | 1390 | 0 | 6 |
| LH418258 | L3 | 60.57 | 18.1 | 2103 | 1406 | 0 | 0 |
| LH418258 | L2 | 78.39 | 24.09 | 2978 | 1988 | 0 | 3 |
| LH418258 | L1 | 99.13 | 30.38 | 3491 | 2568 | 0 | 4 |
| LH418260 | K1 | 58.3 | 23.58 | 2245 | 1403 | 1353 | 5 |
| LH418260 | K2 | 72.75 | 28.45 | 2649 | 2082 | 1991 | 7 |
| LH418260 | K3 | 62.85 | 24.22 | 2269 | 1503 | 1487 | 2 |
| LH418260 | K4 | 73.77 | 31.79 | 2712 | 1584 | 1540 | 11 |
| LH418260 | K5 | 66.27 | 28.79 | 2494 | 1623 | 1586 | 11 |

… (5,470 more rows in the original file)
