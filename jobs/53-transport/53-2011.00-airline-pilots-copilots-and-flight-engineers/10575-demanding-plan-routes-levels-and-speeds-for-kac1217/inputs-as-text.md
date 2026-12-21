# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## B734SF\_Cruise\_Planning\_Tables\_Rev11.xlsx

[Open the file](inputs/B734SF_Cruise_Planning_Tables_Rev11.xlsx) · Excel workbook, 15 KB

**Sheet: Notes**

| B737-400SF Cruise Planning Tables |   |
|---|---|
| KAC PT-734 Rev 11, effective 01 OCT 2026. Planning data for trip studies. Not a substitute for the AFM or the dispatch release. |   |
| 1 | Cruise sheet: total fuel flow in lb/hr, both engines, ISA, air conditioning normal, anti-ice off. LRC Mach varies with weight and level and is shown alongside. |
| 2 | Interpolate linearly between weights. Use the aircraft weight at the start of each segment. |
| 3 | Temperature: increase fuel flow 0.2% for each degree C above ISA; decrease 0.2% for each degree below. Mach is unchanged. |
| 4 | TAS (kt) = 38.97 x Mach x square root of (OAT in C + 273.15). |
| 5 | ISA temperature (C) = 15 - 1.98 x FL/10 up to FL360; -56.5 at and above FL361. |
| 6 | A dash means the schedule would exceed VMO (340 KIAS, with planning margin) at that level. |
| 7 | Max Level sheet: highest cruise level by weight, for the buffet margin shown and for thrust. Use the 1.3 g columns on segments with planned EDR up to 0.14. Use the 1.5 g columns on any segment with planned EDR of 0.15 or more. Interpolate. ISA+10 column applies at ISA+10 and colder. |
| 8 | Climb-Descent sheet: time and fuel to ADD to a trip computed as if the whole route were flown at the initial cruise level. No wind correction is needed. |
| 9 | Planned climb between cruise levels: add 100 lb for each 2,000 ft. Planned descent between cruise levels: no correction. No time correction for either. |
| 10 | Turbulent air penetration: 280 KIAS / M.73, whichever is lower. MMO .82. |
| 11 | Maximum certified operating altitude FL370. |

**Sheet: Cruise**

| Cruise fuel flow, lb/hr total |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| FL | Weight lb | LRC Mach | LRC | M.70 | M.74 | M.76 | M.78 |
| 200 | 80000 | 0.518 | 3580 | 5950 | - | - | - |
| 200 | 90000 | 0.534 | 3940 | 6080 | - | - | - |
| 200 | 100000 | 0.56 | 4400 | 6220 | - | - | - |
| 200 | 110000 | 0.586 | 4890 | 6380 | - | - | - |
| 200 | 120000 | 0.61 | 5370 | 6550 | - | - | - |
| 200 | 130000 | 0.634 | 5860 | 6730 | - | - | - |
| 200 | 140000 | 0.656 | 6350 | 6930 | - | - | - |
| 200 | 150000 | 0.678 | 6850 | 7140 | - | - | - |
| 210 | 80000 | 0.522 | 3520 | 5720 | - | - | - |
| 210 | 90000 | 0.544 | 3930 | 5850 | - | - | - |
| 210 | 100000 | 0.572 | 4410 | 6000 | - | - | - |
| 210 | 110000 | 0.598 | 4890 | 6160 | - | - | - |
| 210 | 120000 | 0.622 | 5360 | 6340 | - | - | - |
| 210 | 130000 | 0.646 | 5850 | 6530 | - | - | - |
| 210 | 140000 | 0.67 | 6360 | 6740 | - | - | - |
| 210 | 150000 | 0.692 | 6860 | 6960 | - | - | - |
| 220 | 80000 | 0.526 | 3470 | 5500 | 6180 | - | - |
| 220 | 90000 | 0.554 | 3920 | 5640 | 6300 | - | - |
| 220 | 100000 | 0.582 | 4390 | 5790 | 6440 | - | - |
| 220 | 110000 | 0.61 | 4890 | 5960 | 6600 | - | - |
| 220 | 120000 | 0.636 | 5380 | 6150 | 6760 | - | - |
| 220 | 130000 | 0.66 | 5860 | 6350 | 6950 | - | - |
| 220 | 140000 | 0.682 | 6340 | 6560 | 7140 | - | - |
| 220 | 150000 | 0.704 | 6840 | 6790 | 7350 | - | - |
| 230 | 80000 | 0.536 | 3460 | 5300 | 5940 | 6320 | - |
| 230 | 90000 | 0.566 | 3920 | 5440 | 6070 | 6440 | - |
| 230 | 100000 | 0.594 | 4390 | 5600 | 6210 | 6580 | - |
| 230 | 110000 | 0.622 | 4880 | 5770 | 6370 | 6730 | - |
| 230 | 120000 | 0.648 | 5370 | 5960 | 6540 | 6900 | - |
| 230 | 130000 | 0.672 | 5850 | 6170 | 6730 | 7080 | - |
| 230 | 140000 | 0.696 | 6350 | 6390 | 6940 | 7270 | - |
| 230 | 150000 | 0.716 | 6820 | 6630 | 7150 | 7480 | - |
| 240 | 80000 | 0.546 | 3450 | 5100 | 5710 | 6070 | - |
| 240 | 90000 | 0.578 | 3930 | 5250 | 5840 | 6200 | - |
| 240 | 100000 | 0.608 | 4410 | 5410 | 5990 | 6340 | - |
| 240 | 110000 | 0.636 | 4890 | 5590 | 6150 | 6500 | - |
| 240 | 120000 | 0.662 | 5370 | 5790 | 6340 | 6670 | - |
| 240 | 130000 | 0.686 | 5850 | 6000 | 6530 | 6860 | - |
| 240 | 140000 | 0.71 | 6350 | 6230 | 6740 | 7060 | - |
| 240 | 150000 | 0.726 | 6780 | 6480 | 6970 | 7280 | - |
| 250 | 80000 | 0.558 | 3450 | 4910 | 5480 | 5830 | 6210 |
| 250 | 90000 | 0.59 | 3920 | 5060 | 5620 | 5960 | 6340 |
| 250 | 100000 | 0.62 | 4400 | 5230 | 5780 | 6110 | 6490 |
| 250 | 110000 | 0.648 | 4880 | 5420 | 5950 | 6270 | 6650 |
| 250 | 120000 | 0.674 | 5360 | 5630 | 6140 | 6450 | 6830 |
| 250 | 130000 | 0.7 | 5850 | 5850 | 6340 | 6650 | 7040 |
| 250 | 140000 | 0.72 | 6310 | 6090 | 6560 | 6860 | 7260 |
| 250 | 150000 | 0.734 | 6720 | 6350 | 6800 | 7090 | 7510 |
| 260 | 80000 | 0.57 | 3450 | 4730 | 5270 | 5600 | 5970 |
| 260 | 90000 | 0.602 | 3920 | 4890 | 5420 | 5740 | 6100 |
| 260 | 100000 | 0.632 | 4390 | 5070 | 5580 | 5890 | 6250 |
| 260 | 110000 | 0.662 | 4880 | 5260 | 5760 | 6060 | 6420 |
| 260 | 120000 | 0.688 | 5360 | 5480 | 5950 | 6250 | 6620 |
| 260 | 130000 | 0.712 | 5830 | 5710 | 6160 | 6450 | 6830 |
| 260 | 140000 | 0.73 | 6270 | 5960 | 6390 | 6680 | 7070 |
| 260 | 150000 | 0.74 | 6640 | 6220 | 6640 | 6920 | 7330 |
| 270 | 80000 | 0.582 | 3450 | 4560 | 5070 | 5380 | 5730 |
| 270 | 90000 | 0.614 | 3910 | 4730 | 5220 | 5520 | 5870 |

… (86 more rows in the original file)

**Sheet: Max Level**

| Maximum cruise level (hundreds of feet) |   |   |   |   |
|---|---|---|---|---|
| Weight lb | 1.3 g  ISA+10 and colder | 1.3 g  ISA+15 | 1.5 g  ISA+10 and colder | 1.5 g  ISA+15 |
| 100000 | 370 | 370 | 370 | 370 |
| 105000 | 370 | 370 | 370 | 370 |
| 110000 | 370 | 370 | 370 | 370 |
| 115000 | 370 | 370 | 370 | 370 |
| 120000 | 370 | 363 | 364 | 363 |
| 125000 | 362 | 354 | 355 | 354 |
| 130000 | 354 | 346 | 347 | 346 |
| 135000 | 346 | 338 | 339 | 338 |
| 140000 | 339 | 330 | 331 | 330 |
| 145000 | 331 | 323 | 324 | 323 |
| 150000 | 324 | 315 | 316 | 315 |

**Sheet: Climb-Descent**

| Climb and descent additions, by initial cruise level and takeoff weight |   |   |   |   |   |
|---|---|---|---|---|---|
| FL | Time min | Fuel lb at 90,000 | Fuel lb at 110,000 | Fuel lb at 130,000 | Fuel lb at 150,000 |
| 200 | 5.5 | 650 | 800 | 950 | 1100 |
| 210 | 6 | 700 | 850 | 1000 | 1200 |
| 220 | 6 | 750 | 900 | 1050 | 1250 |
| 230 | 6 | 750 | 950 | 1100 | 1300 |
| 240 | 6.5 | 800 | 1000 | 1150 | 1350 |
| 250 | 6.5 | 850 | 1050 | 1200 | 1400 |
| 260 | 6.5 | 850 | 1050 | 1250 | 1450 |
| 270 | 7 | 900 | 1100 | 1300 | 1500 |
| 280 | 7 | 950 | 1150 | 1350 | 1550 |
| 290 | 7 | 1000 | 1200 | 1400 | 1650 |
| 300 | 7.5 | 1000 | 1250 | 1450 | 1700 |
| 310 | 7.5 | 1050 | 1250 | 1500 | 1750 |
| 320 | 8 | 1100 | 1300 | 1550 | 1800 |
| 330 | 8 | 1100 | 1350 | 1600 | 1850 |
| 340 | 8 | 1150 | 1400 | 1650 | 1900 |
| 350 | 8.5 | 1200 | 1450 | 1700 | 1950 |
| 360 | 8.5 | 1200 | 1500 | 1750 | 2000 |
| 370 | 8.5 | 1250 | 1500 | 1800 | 2050 |

## Email\_Contreras\_alert\_controller\_15DEC.eml

[Open the file](inputs/Email_Contreras_alert_controller_15DEC.eml) · email, 1 KB

```
From: Scott Contreras <scontreras@kearsleyaircargo.com>
To: Hassan Graham <hgraham@kearsleyaircargo.com>
Cc: Lawrence Fields <lfields@kearsleyaircargo.com>, Doris Weaver <dweaver@kearsleyaircargo.com>
Date: Tue, 15 Dec 2026 11:42:00 -0500
Subject: N738KA alert controller, 34-16-1

Hassan,

The replacement altitude alert controller is on its way to Laredo. Rio Bravo Aircraft Services signs for it Thursday morning and will have a mechanic on the ramp when KAC1217 comes in.

They need 75 minutes from chocks to sign-off, including the ops check. It is a plug-in unit and the ops check is done on the ground. I have no mechanic at Stewart or Ocala who can do it, so Laredo is the first chance.

If the new unit fails its check we carry the deferral home. It runs to midnight Thursday local and the aircraft goes into the hangar at Flint either way. Rio Bravo will text the crew the result as soon as they have it.

Scott Contreras
Director of Maintenance
Kearsley Air Cargo
```

## Email\_Tidwell\_Carman\_delivery\_terms\_14DEC.eml

[Open the file](inputs/Email_Tidwell_Carman_delivery_terms_14DEC.eml) · email, 2 KB

```
From: Lisa Tidwell <ltidwell@kearsleyaircargo.com>
To: Hassan Graham <hgraham@kearsleyaircargo.com>, Lawrence Fields <lfields@kearsleyaircargo.com>
Cc: Doris Weaver <dweaver@kearsleyaircargo.com>
Date: Mon, 14 Dec 2026 16:05:00 -0500
Subject: FW: KAC1217 Laredo harness racks, delivery terms

Gentlemen,

Carman's terms for the Laredo leg are below. I have accepted them. These are charter penalties, so they come straight off the trip.

Lisa Tidwell
Commercial Manager

-----Original Message-----
From: Jessica Marshall <jmarshall@carmanassembly.com>
Sent: Monday, December 14, 2026 3:31 PM
To: Lisa Tidwell
Subject: Laredo harness racks, delivery terms

Lisa,

Confirming what we agreed by phone. Ten racks of harness, Laredo to Flint, Thursday night.

Third shift runs out of harness shortly after eleven. My truck will be at your door 4. The first rack has to be on that truck by 10:30 p.m. Thursday, Flint time. If it is not, the charge is $6,500, plus $2,500 for each further ten minutes begun. No bonus for early. The other racks can follow at your normal pace.

The broker in Laredo has the release set for 5:30 p.m. their time. Customs will not bring it forward.

If you can see before departure that it will be late, please call me. With two hours' notice I can re-sequence the line and I would waive half the charge.

Jessica Marshall
Inbound Logistics, Carman Assembly
Flint, Michigan
```

## Email\_Wagner\_horses\_15DEC.eml

[Open the file](inputs/Email_Wagner_horses_15DEC.eml) · email, 1 KB

```
From: Kimberly Wagner <kwagner@kearsleyaircargo.com>
To: Lawrence Fields <lfields@kearsleyaircargo.com>
Cc: Hassan Graham <hgraham@kearsleyaircargo.com>
Date: Tue, 15 Dec 2026 09:18:00 -0500
Subject: KAC1217 horses, Stewart to Ocala

Captain Fields,

Fourteen horses on Thursday, all for Fatima Vasquez at Wallkill Valley Equine Transport. Two are mares in foal. One is the gray gelding that got upset in the bumps on the October trip and kicked a stall panel through. He will be in the front stall with me.

USDA releases them at 10:00 a.m. Thursday. The vans are ready and we need the full 75 minutes to load.

At Ocala the vans are booked for 2:00 p.m. local and Ms. Vasquez's vet will be on the ramp. The 40 minutes for unloading is tight with fourteen, and Hassan wants the pumps loaded behind us in the same window, so please do not be late in.

I will have two attendants with me. If you can tell me the night before what sort of ride to expect and when you plan to start down, I can settle them accordingly.

Kimberly Wagner
Animal Transport Coordinator
```

## GOM\_Chapter6\_Extract\_Rev23.docx

[Open the file](inputs/GOM_Chapter6_Extract_Rev23.docx) · Word document, 38 KB

#### Chapter 6: Route, Level and Speed Planning (extract)

##### 6.1 Scope

This chapter sets company method for trip studies and for the plan a captain agrees with Dispatch. Federal regulations, operations specifications, MEL provisos and the AIM apply in full and are not repeated here.

##### 6.2 Order of decision

When aims conflict, they are ranked as follows.

1.  Legality and aircraft limits.

2.  Avoidance of hazardous weather.

3.  Welfare of live animals aboard.

4.  Contract times.

5.  Lowest direct operating cost.

Two plans within \$50 of each other are treated as equal in cost, and the captain chooses.

##### 6.3 Direct operating cost

Winter 2026/27 factors: fuel \$0.43 per lb (\$2.88 per gallon at 6.7 lb per gallon), all stations. Time \$1,480 per flight hour, takeoff to landing, covering engine and airframe reserves, crew and lease. Contract penalties are added where they apply.

##### 6.4 Routes

Day-before plans use one library route from end to end. Routes are not spliced. Tactical changes in flight remain with the captain and ATC.

##### 6.5 Cruise levels

A plan may hold one cruise level or include one planned change of level, up or down, at a library fix. No level change is planned in cruise with live animals aboard. Maximum level comes from the planning tables at the weight and temperature for each segment.

##### 6.6 Speed

Planning uses one published schedule for the whole leg: LRC, M.70, M.74, M.76 or M.78. There is no company default.

##### 6.7 Calculation

Work each leg segment by segment, in order.

- Interpolate the forecast in time at each fix, for the time of passage. Interpolate wind as components. Do not interpolate between levels; every level is in the grid.

- Segment wind and temperature are the mean of the values at its two ends.

- Segment EDR is the higher of the values at its two ends, rounded to two decimals.

- Find TAS and fuel flow from the planning tables, using the weight at the start of the segment. Apply the temperature correction.

- Groundspeed is worked from TAS, true course and segment wind. Fix times run from planned takeoff.

- Add the climb and descent time and fuel at the end of the calculation. The additions are for cruise level at the top of the first climb.

##### 6.8 Turbulence

| **EDR**        | **Planning term (medium weight class)** | **Planning rule**                  |
|----------------|-----------------------------------------|------------------------------------|
| below 0.12     | Smooth                                  | No limit                           |
| 0.12 to 0.19   | Light                                   | Acceptable for freight             |
| 0.20 to 0.33   | Moderate                                | No cruise segment is planned in it |
| 0.34 and above | Severe                                  | Prohibited                         |

The rule covers cruise. Climb and descent through a turbulent layer is briefed and flown at turbulence penetration speed.

##### 6.9 Live animals

With horses aboard, no cruise segment is planned with EDR above 0.12. Attendants are told the expected ride before departure. Descents are planned early and shallow, with cabin deck angle kept under 5 degrees where ATC allows. Main deck temperature is held at 50 to 60 F. Cruise speed is not restricted by the animals.

##### 6.10 Records

The plan is kept with the trip file for 90 days. Dispatch builds the release from it and the captain confirms it on the day.

## HAW\_Route\_Weather\_Outlook\_KAC1217.pdf

[Open the file](inputs/HAW_Route_Weather_Outlook_KAC1217.pdf) · PDF, 229 KB

```
--- page 1 of 3 ---
Huron Aviation Weather, Bay City, MI   |   Product RWO-26-3491
Page 1
Route Weather Outlook: KAC1217, 17-18 December 2026
Prepared for Kearsley Air Cargo, Flint. Forecaster: Bruce Jimenez. Issued 15 DEC 2026 1745Z from the 15 DEC
1200Z model run. Next issue 16 DEC 1745Z, then 17 DEC 1045Z.
1. Synopsis
A deep trough crosses the Plains on Thursday with a surface low lifting from Arkansas into the lower Ohio Valley.
The cold front clears Laredo before dawn and reaches the lower Mississippi Valley by early afternoon. Southwest
flow covers the whole area aloft. The polar jet runs from west Texas to Lake Ontario and moves east at about 25
kt. Peak winds in the core are 155 to 170 kt near FL330 to FL350.
Figure 1. Jet axis and storm line positions.
2. Turbulence
Expect clear-air turbulence on the northwest side of the jet, mostly FL270 to FL330, and a thinner layer close to
the tropopause above the core. Three local areas stand out. Western New York has a shear layer centered near
FL285 on Thursday morning. Flow over the Blue Ridge gives lee-side chop over the Virginia and North Carolina
Piedmont from about FL220 to FL290. After 0000Z a moderate area near the bootheel of Missouri moves toward
the Memphis area, centered near FL310, with a narrower extension up to about FL350 over southeast Missouri
and northern Arkansas. The grid carries all of these.

--- page 2 of 3 ---
Huron Aviation Weather, Bay City, MI   |   Product RWO-26-3491
Page 2
Figure 2. EDR shading: yellow 0.12, orange 0.20, red 0.34 and above.
3. Convection
A solid squall line forms along and ahead of the front over southern Mississippi and southeast Louisiana and
extends into the Gulf. Severe criteria are expected, with large hail and damaging wind. The line is about 30 NM
wide, centered on the line joining the two end points below. No usable gaps are expected between the end points.
The north end is building.
Valid (UTC)
North end
South end
Coverage
Tops
17/1900
N31.0 W90.7
N28.9 W91.9
Solid
FL400
17/2100
N31.7 W89.3
N29.0 W90.6
Solid
FL430
17/2300
N32.5 W87.9
N29.1 W89.2
Solid
FL450
18/0100
N33.0 W86.6
N29.2 W87.8
Solid
FL450
Stratiform rain and light icing north of the line stay below FL190.
4. Confidence
Confidence is high on the pattern and on the depth of the trough. Confidence is low on timing. The ensemble puts
the trough, the jet and the storm line anywhere from two hours slower to two hours faster than the grid. Four of the
five Gulf lows since 1 October ran ahead of this model, by one to two hours. We have not shifted the grid or the
table above. A faster or slower case can be read by entering both at a later or earlier valid time. Wind speed error
at 48 hours has averaged 11 kt in this model since October.
5. Terminal outlook
Station
Period
Outlook
KFNT
17/1200-1500
24010KT P6SM SCT040 BKN080
KFNT
18/0200-0500
28014G22KT 5SM -SN BKN025 OVC045
KSWF
17/1400-1700
22009KT P6SM FEW050 SCT250
KOCF
17/1800-2100
18011G18KT P6SM SCT030 BKN070. Storms not expected before 18/0500
KLRD
17/2200-18/0200
33012KT P6SM SKC

--- page 3 of 3 ---
Huron Aviation Weather, Bay City, MI   |   Product RWO-26-3491
Page 3
6. Grid file notes
File WX_GRID_KAC1217_run15DEC12Z.csv covers every fix in the company winter route library, FL200 to
FL390, every three hours from 17/1200Z to 18/0600Z. Wind direction is true. Temperature is in degrees C. EDR is
eddy dissipation rate, the forecast median for the hour, independent of aircraft type.
```

## N738KA\_Status\_and\_Equipment\_15DEC26.pdf

[Open the file](inputs/N738KA_Status_and_Equipment_15DEC26.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Kearsley Air Cargo Maintenance Control   |   Form MC-12 Rev 7   |   Printed 15 DEC 2026 1322 EST
Page 1
Aircraft Status and Equipment: N738KA
B737-400SF, MSN 26318. Total time 61,944.2 hr, 43,107 cycles. Located KFNT, Hangar 3. Status: serviceable,
dispatchable with deferred items listed.
1. Open deferred items
MEL
item
Deferred
Cat / expires
Description
Provisos
25-31-2
02 DEC 26
D / 01 APR 27
Aft galley water heater inoperative.
Circuit breaker pulled and collared.
33-42-1
11 DEC 26
C / 21 DEC 26
Left wing illumination light inoperative.
Ground deicing procedures do not
require its use.
34-16-1
14 DEC 26
B / 17 DEC 26
2359 local
Altitude alerting system inoperative, aural
and visual. Fault traced to alert controller.
Part ordered, see Maintenance Control.
(O) May be inoperative provided: a)
autopilot with altitude hold operates
normally, and b) enroute operations do
not require its use.
38-10-4
09 DEC 26
C / 19 DEC 26
Forward lavatory hot water inoperative.
None.
23-31-3
13 DEC 26
C / 23 DEC 26
Cargo compartment interphone jack,
position 7, inoperative.
Alternate procedure established.
2. Installed equipment
System
Fit
Remarks
Autopilot / flight director
A and B
Both channels normal. Altitude hold checked 14 DEC.
Air data / altimetry
Two independent
Last height-monitoring check 22 AUG 2026, satisfactory.
Transponder / TCAS
Two Mode S ES / TCAS II 7.1
Normal.
Navigation
Dual FMC, dual GPS
RNAV 1, RNAV 2, RNP 4 capable.
Communication
Three VHF, ACARS
No HF fitted. No SATCOM.
Weather radar
One
Normal.
EGPWS
One
Terrain database current to 24 DEC 2026.
Life vests
10
Crew and supernumerary seats.
Life rafts
None
Removed under EO 26-118, MAR 2026. Overhead
stowages placarded empty.
Emergency locator transmitter
One fixed, 406 MHz
Battery due SEP 2028.
Supernumerary seats
5
Oxygen at each seat.
Air conditioning
Two packs
Normal. Main deck zone control normal.

--- page 2 of 2 ---
Kearsley Air Cargo Maintenance Control   |   Form MC-12 Rev 7   |   Printed 15 DEC 2026 1322 EST
Page 2
3. Operations specifications in force for this aircraft
Paragraph
Subject
Status
A003
Aircraft authorization, B737-400SF, all-cargo
Issued
A013
Operations without certain emergency equipment
Not issued
B031
Areas of en route operation, IFR
Issued
B034
Class I navigation, RNAV
Issued
B036
Class II navigation, oceanic
Not issued
B046
Operations in RVSM airspace
Issued, N731KA, N734KA,
N738KA
B050
Authorized areas: 48 contiguous states and District of Columbia; Canada south of
60N; Mexico; Gulf and western Atlantic within VHF coverage
Issued
C055
Alternate airport IFR minimums
Issued
C070
Regular, provisional, refueling and alternate airports, includes KSWF, KOCF, KLRD
Issued
4. Crew write-ups, last 30 days
Date
Write-up
Action
19 NOV 26
Captain side windshield wiper slow.
Motor replaced.
27 NOV 26
Main deck zone 2 ran 4 C warm in climb.
Trim valve replaced. Checked normal on next two
flights.
06 DEC 26
Number 2 engine N1 vibration 2.1 units in cruise.
Fan blades relubricated. 0.8 units on return to
service.
14 DEC 26
No altitude alert on climb through FL290 for FL300. Autopilot
captured normally.
Deferred 34-16-1.
5. Scheduled maintenance
Next A check due 22 DEC 2026 or 61,990 hr. No other limits before 20 DEC. Fuel flow trend within 0.3% of book,
both engines.
```

## NOTAM\_Brief\_KAC1217.txt

[Open the file](inputs/NOTAM_Brief_KAC1217.txt) · text, 3 KB

```
KEARSLEY AIR CARGO DISPATCH - NOTAM BRIEF
TRIP KAC1217   17-18 DEC 2026   RETRIEVED 15 DEC 2026 1855Z
TIMES UTC YYMMDDHHMM

--- KFNT BISHOP INTL ---
FNT 12/031  TWY B3 CLSD 2612141200-2612182200
FNT 12/036  RWY 18/36 CLSD 2612171300-2612172130
FNT 12/038  APRON CARGO RAMP N 150FT WIP SN REMOVAL EQPT 2612152300-2612181200
FNT 12/040  OBST TOWER LGT (ASR 1012877) 425759N0834012W (4.1NM E FNT) 1182FT (398FT AGL) OUT OF SERVICE 2612110000-2612262359

--- KSWF NEW YORK STEWART INTL ---
SWF 12/017  TWY L BTN TWY C AND TWY H CLSD 2612150400-2612192200
SWF 12/019  RWY 16/34 CLSD 2612170300-2612170900
SWF 12/022  APRON QUARANTINE RAMP PPR 30MIN LIVESTOCK ACFT 2612010000-2612312359

--- KOCF OCALA INTL-JIM TAYLOR FLD ---
OCF 12/008  RWY 08/26 CLSD 2612141300-2612182200
OCF 12/011  TWR HR OF OPS 1200-0300 DLY 2612010000-2612312359
OCF 12/014  NAV ILS RWY 36 GP U/S 2612161400-2612161900

--- KLRD LAREDO INTL ---
LRD 12/025  RWY 14/32 CLSD 2612100000-2612312359
LRD 12/027  TWY A BTN TWY C AND TWY D CLSD 2612170400-2612171300
LRD 12/030  APRON CUSTOMS RAMP ACFT WINGSPAN MORE THAN 118FT PPR 2612010000-2612312359

--- NAVAIDS ---
CLT 12/088  NAV VOR U/S 2612151200-2612182100
MLU 12/009  NAV VOR U/S 2612010000-2612312359
CRG 12/044  NAV VOR AZM 210-240 UNUSABLE BLW 4000FT 2612090000-2701092359
BNA 12/061  NAV VORTAC DME U/S 2612170900-2612171500
ERI 12/006  NAV VOR/DME U/S 2612140000-2612202359

--- SPECIAL USE AIRSPACE / WARNING AREAS (SCHEDULE AS FILED) ---
SUAW W-107A ACT SFC-FL500 2612171300-2612171600
SUAW W-386A/B ACT SFC-FL500 2612171200-2612171500
SUAW W-72A ACT SFC-UNL 2612171200-2612171500
SUAW W-122 (ALL) ACT SFC-UNL 2612171200-2612171530
SUAW W-134 NOT SKED
SUAW W-157A NOT SKED
SUAW W-158A/B ACT SFC-FL430 2612172200-2612180200
SUAC W-151A/B/C/D ACT SFC-UNL 2612171300-2612171900
SUAC W-155A ACT SFC-FL600 2612171300-2612171930
SUAC W-470A ACT SFC-UNL 2612171300-2612171900
SUAC W-92 NOT SKED
SUAC W-147A/B ACT SFC-FL500 2612171400-2612171800
SUAE R-5311A/B/C ACT SFC-FL290 2612171300-2612171600
SUAE COLUMBUS 1 MOA ACT 8000-17999FT 2612171400-2612172300
SUAE CAMDEN RIDGE MOA ACT 500-17999FT 2612171400-2612172200

--- FDC / ENROUTE ---
FDC 6/4417  ZNY NY..ROUTE ZNY. J174 SIE TO ORF NA EXC RNAV EQPT ACFT 2612010000-2703012359
FDC 6/4502  ZHU TX..AIRSPACE TETHERED BALLOON 2.5NM RADIUS 262642N0982944W SFC-15000FT 2612010000-2612312359
FDC 6/4519  ZME TN..SPECIAL NOTICE. CPDLC LOGON KUSA AVBL ALL SECTORS ABV FL240
FDC 6/4533  ZJX FL..AIRSPACE SPACE OPS AREA E OF LINE 2930N08000W-2800N08000W SFC-UNL 2612172100-2612180030
FDC 6/4540  ZID IN..SPECIAL NOTICE. NO ENROUTE METERING PLANNED TO DTW/FNT 2612180100-2612180500

END OF BRIEF
```

## Route\_Library\_Winter26\_Issue2.xlsx

[Open the file](inputs/Route_Library_Winter26_Issue2.xlsx) · Excel workbook, 16 KB

**Sheet: Summary**

| Company Route Library - Winter 2026/27, Issue 2 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Issued 02 NOV 2026, Dispatch. Great-circle segment distances, NM. Shoreline distances measured from the mainland or nearest island coast. |   |   |   |   |   |   |
| City pair | Route ID | Fixes | Total NM | Greatest distance from nearest shoreline, NM | Special-use airspace crossed or abeam | Remarks |
| FNT-SWF | 1A | FNT ECK YXU BUF BGM HNK SWF | 449 | 12 | None | Canadian overflight authorized. No Canadian landing. |
| FNT-SWF | 1B | FNT DXO ERI JHW SLT LVZ SWF | 481 | 20 | None | US airspace only. Crosses western and central Lake Erie. |
| FNT-SWF | 1C | FNT DXO DJB PSB LVZ SWF | 491 | 0 | None | South of Lake Erie. |
| SWF-OCF | 2A | SWF ETX CSN LYH GSO CLT CAE SAV CRG OCF | 873 | 0 | None below FL230 | Appalachian side. |
| SWF-OCF | 2B | SWF ETX EMI RIC RDU FLO SAV CRG OCF | 861 | 0 | R-5311 abeam (below FL290) | Piedmont. Most used in summer. |
| SWF-OCF | 2C | SWF JFK SIE SBY ORF ISO ILM CHS CRG OCF | 872 | 17 | W-122 abeam; W-157A abeam | Coastal. New York arrival and departure flows first 60 NM. |
| SWF-OCF | 2D | SWF JFK 39N073 36N074 33N077 31N080 CRG OCF | 937 | 101 | W-107, W-386, W-72, W-122, W-134, W-158 | Offshore. VHF coverage confirmed at and above FL240. |
| OCF-LRD | 3A | OCF 28N085 28N088 28N091 28N094 CRP LRD | 917 | 109 | W-470, W-151, W-92, W-147 | Central Gulf. VHF coverage confirmed at and above FL240. |
| OCF-LRD | 3B | OCF CTY 29N087 LEV 29N093 PSX LRD | 930 | 45 | W-151, W-155, W-92 | Gulf shoreline. |
| OCF-LRD | 3C | OCF SZW CEW SJI MCB LCH IAH LRD | 991 | 0 | Eglin complex north edge | Interstate 10 corridor. |
| OCF-LRD | 3D | OCF SZW MGM JAN MLU LFK CLL COT LRD | 1073 | 0 | None | Via Jackson. |
| OCF-LRD | 3E | OCF SZW MGM IGB MLU LFK CLL COT LRD | 1103 | 0 | Columbus 1 MOA (below FL180) | Via Bigbee. |
| LRD-FNT | 4A | LRD SAT TTT TUL SGF STL BDF GRR FNT | 1281 | 0 | None | West of the Ozarks. |
| LRD-FNT | 4B | LRD CLL TXK LIT FAM TTH FWA FNT | 1219 | 0 | None | Via Little Rock. |
| LRD-FNT | 4C | LRD CLL LFK ELD MEM PXV ROD FNT | 1261 | 0 | None | Via Memphis. |
| LRD-FNT | 4D | LRD IAH LCH MCB MEI BNA IIU CVG ROD FNT | 1328 | 0 | Camden Ridge abeam | Via Lake Charles and Nashville. |

**Sheet: Segments**

| Route ID | Seq | From | To | Dist NM | True course | Mag course |
|---|---|---|---|---|---|---|
| 1A | 1 | FNT | ECK | 48 | 069 | 077 |
| 1A | 2 | ECK | YXU | 70 | 101 | 110 |
| 1A | 3 | YXU | BUF | 110 | 093 | 103 |
| 1A | 4 | BUF | BGM | 120 | 113 | 124 |
| 1A | 5 | BGM | HNK | 37 | 099 | 111 |
| 1A | 6 | HNK | SWF | 64 | 122 | 134 |
| 1B | 1 | FNT | DXO | 48 | 160 | 168 |
| 1B | 2 | DXO | ERI | 137 | 095 | 104 |
| 1B | 3 | ERI | JHW | 53 | 079 | 089 |
| 1B | 4 | JHW | SLT | 66 | 128 | 139 |
| 1B | 5 | SLT | LVZ | 104 | 098 | 110 |
| 1B | 6 | LVZ | SWF | 73 | 079 | 091 |
| 1C | 1 | FNT | DXO | 48 | 160 | 168 |
| 1C | 2 | DXO | DJB | 74 | 134 | 142 |
| 1C | 3 | DJB | PSB | 190 | 098 | 108 |
| 1C | 4 | PSB | LVZ | 106 | 078 | 090 |
| 1C | 5 | LVZ | SWF | 73 | 079 | 091 |
| 2A | 1 | SWF | ETX | 90 | 232 | 244 |
| 2A | 2 | ETX | CSN | 154 | 221 | 232 |
| 2A | 3 | CSN | LYH | 106 | 218 | 228 |
| 2A | 4 | LYH | GSO | 81 | 206 | 215 |
| 2A | 5 | GSO | CLT | 70 | 223 | 231 |
| 2A | 6 | CLT | CAE | 80 | 184 | 192 |
| 2A | 7 | CAE | SAV | 102 | 182 | 189 |
| 2A | 8 | SAV | CRG | 111 | 191 | 198 |
| 2A | 9 | CRG | OCF | 79 | 208 | 214 |
| 2B | 1 | SWF | ETX | 90 | 232 | 244 |
| 2B | 2 | ETX | EMI | 88 | 222 | 233 |
| 2B | 3 | EMI | RIC | 121 | 188 | 199 |
| 2B | 4 | RIC | RDU | 121 | 216 | 226 |
| 2B | 5 | RDU | FLO | 107 | 204 | 213 |
| 2B | 6 | FLO | SAV | 144 | 210 | 218 |
| 2B | 7 | SAV | CRG | 111 | 191 | 198 |
| 2B | 8 | CRG | OCF | 79 | 208 | 214 |
| 2C | 1 | SWF | JFK | 54 | 164 | 177 |
| 2C | 2 | JFK | SIE | 104 | 207 | 219 |
| 2C | 3 | SIE | SBY | 56 | 216 | 228 |
| 2C | 4 | SBY | ORF | 93 | 201 | 212 |
| 2C | 5 | ORF | ISO | 113 | 216 | 226 |
| 2C | 6 | ISO | ILM | 63 | 194 | 204 |
| 2C | 7 | ILM | CHS | 139 | 231 | 240 |
| 2C | 8 | CHS | CRG | 171 | 206 | 213 |
| 2C | 9 | CRG | OCF | 79 | 208 | 214 |
| 2D | 1 | SWF | JFK | 54 | 164 | 177 |
| 2D | 2 | JFK | 39N073 | 104 | 160 | 173 |
| 2D | 3 | 39N073 | 36N074 | 186 | 195 | 207 |
| 2D | 4 | 36N074 | 33N077 | 233 | 220 | 231 |
| 2D | 5 | 33N077 | 31N080 | 194 | 232 | 240 |
| 2D | 6 | 31N080 | CRG | 87 | 243 | 250 |
| 2D | 7 | CRG | OCF | 79 | 208 | 214 |
| 3A | 1 | OCF | 28N085 | 148 | 260 | 265 |
| 3A | 2 | 28N085 | 28N088 | 159 | 263 | 266 |
| 3A | 3 | 28N088 | 28N091 | 159 | 266 | 268 |
| 3A | 4 | 28N091 | 28N094 | 159 | 268 | 268 |
| 3A | 5 | 28N094 | CRP | 183 | 265 | 263 |
| 3A | 6 | CRP | LRD | 109 | 259 | 256 |
| 3B | 1 | OCF | CTY | 50 | 301 | 307 |
| 3B | 2 | CTY | 29N087 | 206 | 271 | 275 |
| 3B | 3 | 29N087 | LEV | 165 | 260 | 262 |

… (57 more rows in the original file)

**Sheet: Fixes**

| Ident | Name | Lat (deg N) | Lon (deg W) | Mag var (deg, W+ / E-) |
|---|---|---|---|---|
| 28N085 | N28 45 W085 00 | 28.75 | 85 | 4.2 |
| 28N088 | N28 25 W088 00 | 28.417 | 88 | 2.4 |
| 28N091 | N28 15 W091 00 | 28.25 | 91 | 0.6 |
| 28N094 | N28 10 W094 00 | 28.167 | 94 | -1.2 |
| 29N087 | N29 40 W087 00 | 29.667 | 87 | 3 |
| 29N093 | N29 05 W093 00 | 29.083 | 93 | -0.6 |
| 31N080 | N31 00 W080 00 | 31 | 80 | 7.4 |
| 33N077 | N33 00 W077 00 | 33 | 77 | 9.6 |
| 36N074 | N36 00 W074 00 | 36 | 74 | 11.8 |
| 39N073 | N39 00 W073 00 | 39 | 73 | 12.9 |
| BDF | Bradford IL | 41.16 | 89.588 | 2.3 |
| BGM | Binghamton | 42.157 | 76.136 | 12 |
| BNA | Nashville | 36.137 | 86.685 | 3.7 |
| BUF | Buffalo | 42.929 | 78.646 | 11 |
| CAE | Columbia SC | 33.857 | 81.054 | 7.4 |
| CEW | Crestview | 30.826 | 86.679 | 3.3 |
| CHS | Charleston SC | 32.894 | 80.038 | 7.8 |
| CLL | College Station | 30.605 | 96.421 | -2.5 |
| CLT | Charlotte | 35.19 | 80.952 | 7.8 |
| COT | Cotulla | 28.462 | 99.118 | -3.6 |
| CRG | Craig | 30.339 | 81.51 | 6.5 |
| CRP | Corpus Christi | 27.904 | 97.445 | -3 |
| CSN | Casanova | 38.641 | 77.866 | 10.4 |
| CTY | Cross City | 29.599 | 83.049 | 5.4 |
| CVG | Cincinnati | 39.016 | 84.703 | 5.3 |
| DJB | Dryer | 41.358 | 82.162 | 8.3 |
| DXO | Detroit | 42.213 | 83.367 | 7.6 |
| ECK | Peck | 43.256 | 82.718 | 8 |
| ELD | El Dorado | 33.256 | 92.744 | -0.2 |
| EMI | Westminster | 39.495 | 76.979 | 10.9 |
| ERI | Erie | 42.017 | 80.297 | 9.7 |
| ETX | East Texas PA | 40.581 | 75.684 | 11.9 |
| FAM | Farmington | 37.673 | 90.234 | 1.5 |
| FLO | Florence SC | 34.233 | 79.657 | 8.3 |
| FNT | Flint Bishop | 42.966 | 83.744 | 7.4 |
| FWA | Fort Wayne | 40.979 | 85.188 | 5.2 |
| GRR | Grand Rapids | 42.787 | 85.497 | 6 |
| GSO | Greensboro | 36.046 | 79.976 | 8.6 |
| HNK | Hancock | 42.063 | 75.316 | 12.2 |
| IAH | Humble | 29.957 | 95.346 | -1.9 |
| IGB | Bigbee | 33.485 | 88.515 | 2.2 |
| IIU | Louisville | 38.103 | 85.577 | 4.6 |
| ILM | Wilmington NC | 34.352 | 77.874 | 9.5 |
| ISO | Kinston | 35.371 | 77.558 | 9.9 |
| JAN | Jackson MS | 32.507 | 90.168 | 1.1 |
| JFK | Kennedy | 40.633 | 73.771 | 12.8 |
| JHW | Jamestown | 42.189 | 79.121 | 10.6 |
| LCH | Lake Charles | 30.141 | 93.106 | -0.6 |
| LEV | Leeville | 29.175 | 90.104 | 1.1 |
| LFK | Lufkin | 31.162 | 94.717 | -1.6 |
| LIT | Little Rock | 34.678 | 92.181 | 0.2 |
| LRD | Laredo | 27.544 | 99.461 | -3.6 |
| LVZ | Wilkes-Barre | 41.273 | 75.689 | 12 |
| LYH | Lynchburg | 37.255 | 79.236 | 9.2 |
| MCB | McComb | 31.304 | 90.258 | 1.1 |
| MEI | Meridian | 32.378 | 88.804 | 2 |
| MEM | Memphis | 35.015 | 89.983 | 1.4 |
| MGM | Montgomery | 32.222 | 86.32 | 3.5 |
| MLU | Monroe LA | 32.517 | 92.036 | 0 |

… (23 more rows in the original file)

## Trip\_KAC1217\_RevC.xlsx

[Open the file](inputs/Trip_KAC1217_RevC.xlsx) · Excel workbook, 6 KB

**Sheet: Trip 1217**

| Trip KAC1217 - Rev C |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Prepared by H. Graham, Dispatch, 15 DEC 2026 1410 EST.  Aircraft N738KA (B737-400SF).  Operated under Part 121 Subpart S (supplemental, all-cargo).  All times UTC, Thursday 17 DEC 2026 unless dated. |   |   |   |   |   |   |   |   |   |
| Leg | From | To | Off blocks | Planned takeoff | Load | Takeoff weight lb | Trip fuel ceiling lb (taxi, alternate and reserves already taken out) | Crew | Ground plan at destination |
| 1 | FNT | SWF | 1300 | 1310 | Empty horse stalls and ramps, 6,600 lb | 98000 | 8000 | A | Horses released by USDA quarantine 1500Z, not before. Load 75 min. Off blocks 1630Z. |
| 2 | SWF | OCF | 1630 | 1640 | 14 horses in 5 stalls, 3 attendants, 24,000 lb | 121000 | 16500 | A | Taxi in 5. Offload horses and load freight 40 min, done together. Off blocks 1945Z. Crew change. |
| 3 | OCF | LRD | 1945 | 1955 | Fire-pump assemblies for export, 3 pallets, 9,100 lb | 108000 | 19400 | B | Taxi in 5. Contract maintenance 75 min from chocks. Northbound freight released by CBP 5:30 p.m. local, then 60 min to load; both jobs can run together. |
| 4 | LRD | FNT | 0030 (18 DEC) | 0040 (18 DEC) | Wiring harness racks, 10 positions, 39,800 lb | 137000 | 16200 | B | Taxi in 7. Cargo door open and first rack on the customer truck 15 min after chocks. |
| Payload, fuel uplift, alternates and off-blocks times are set. Taxi-out is 10 min at every station. |   |   |   |   |   |   |   |   |   |
| Trip fuel ceiling is the most the leg may burn from takeoff to landing with the fuel already ordered. |   |   |   |   |   |   |   |   |   |
| Crew A: FNT-SWF-OCF. Crew B positions to OCF on 16 DEC and operates OCF-LRD-FNT. Both crews within limits with two hours to spare. |   |   |   |   |   |   |   |   |   |
| Rev C: leg 3 freight reduced from 5 pallets to 3. Rev B: SWF release time corrected to 1500Z. |   |   |   |   |   |   |   |   |   |

## WX\_GRID\_KAC1217\_run15DEC12Z.csv

[Open the file](inputs/WX_GRID_KAC1217_run15DEC12Z.csv) · CSV table, 490 KB

| FIX | VALID\_UTC | FL | WDIR\_TRUE | WSPD\_KT | OAT\_C | EDR |
|---|---|---|---|---|---|---|
| 28N085 | 2026-12-17T12:00Z | 200 | 235 | 39 | -14 | 0.05 |
| 28N085 | 2026-12-17T12:00Z | 210 | 230 | 39 | -16 | 0.05 |
| 28N085 | 2026-12-17T12:00Z | 220 | 230 | 42 | -18 | 0.05 |
| 28N085 | 2026-12-17T12:00Z | 230 | 230 | 42 | -20 | 0.06 |
| 28N085 | 2026-12-17T12:00Z | 240 | 230 | 42 | -22 | 0.05 |
| 28N085 | 2026-12-17T12:00Z | 250 | 230 | 43 | -25 | 0.05 |
| 28N085 | 2026-12-17T12:00Z | 260 | 230 | 43 | -27 | 0.05 |
| 28N085 | 2026-12-17T12:00Z | 270 | 230 | 44 | -29 | 0.06 |
| 28N085 | 2026-12-17T12:00Z | 280 | 230 | 45 | -31 | 0.06 |
| 28N085 | 2026-12-17T12:00Z | 290 | 230 | 45 | -33 | 0.06 |
| 28N085 | 2026-12-17T12:00Z | 300 | 230 | 47 | -35 | 0.06 |
| 28N085 | 2026-12-17T12:00Z | 310 | 230 | 47 | -38 | 0.05 |
| 28N085 | 2026-12-17T12:00Z | 320 | 230 | 48 | -40 | 0.06 |
| 28N085 | 2026-12-17T12:00Z | 330 | 230 | 48 | -42 | 0.05 |
| 28N085 | 2026-12-17T12:00Z | 340 | 230 | 49 | -44 | 0.06 |
| 28N085 | 2026-12-17T12:00Z | 350 | 230 | 49 | -46 | 0.06 |
| 28N085 | 2026-12-17T12:00Z | 360 | 230 | 49 | -49 | 0.05 |
| 28N085 | 2026-12-17T12:00Z | 370 | 230 | 48 | -49 | 0.06 |
| 28N085 | 2026-12-17T12:00Z | 380 | 230 | 49 | -49 | 0.06 |
| 28N085 | 2026-12-17T12:00Z | 390 | 230 | 48 | -49 | 0.06 |
| 28N085 | 2026-12-17T15:00Z | 200 | 230 | 41 | -14 | 0.05 |
| 28N085 | 2026-12-17T15:00Z | 210 | 235 | 41 | -16 | 0.05 |
| 28N085 | 2026-12-17T15:00Z | 220 | 230 | 42 | -18 | 0.05 |
| 28N085 | 2026-12-17T15:00Z | 230 | 235 | 43 | -20 | 0.06 |
| 28N085 | 2026-12-17T15:00Z | 240 | 230 | 44 | -22 | 0.06 |
| 28N085 | 2026-12-17T15:00Z | 250 | 230 | 45 | -25 | 0.06 |
| 28N085 | 2026-12-17T15:00Z | 260 | 230 | 46 | -27 | 0.05 |
| 28N085 | 2026-12-17T15:00Z | 270 | 230 | 46 | -29 | 0.06 |
| 28N085 | 2026-12-17T15:00Z | 280 | 230 | 46 | -31 | 0.05 |
| 28N085 | 2026-12-17T15:00Z | 290 | 230 | 47 | -33 | 0.05 |
| 28N085 | 2026-12-17T15:00Z | 300 | 230 | 48 | -36 | 0.06 |
| 28N085 | 2026-12-17T15:00Z | 310 | 235 | 49 | -38 | 0.06 |
| 28N085 | 2026-12-17T15:00Z | 320 | 230 | 49 | -40 | 0.05 |
| 28N085 | 2026-12-17T15:00Z | 330 | 230 | 50 | -42 | 0.06 |
| 28N085 | 2026-12-17T15:00Z | 340 | 230 | 51 | -44 | 0.05 |
| 28N085 | 2026-12-17T15:00Z | 350 | 230 | 50 | -46 | 0.06 |
| 28N085 | 2026-12-17T15:00Z | 360 | 230 | 51 | -49 | 0.05 |
| 28N085 | 2026-12-17T15:00Z | 370 | 230 | 49 | -49 | 0.05 |
| 28N085 | 2026-12-17T15:00Z | 380 | 230 | 50 | -49 | 0.06 |
| 28N085 | 2026-12-17T15:00Z | 390 | 230 | 50 | -49 | 0.05 |
| 28N085 | 2026-12-17T18:00Z | 200 | 230 | 43 | -14 | 0.06 |
| 28N085 | 2026-12-17T18:00Z | 210 | 230 | 43 | -16 | 0.05 |
| 28N085 | 2026-12-17T18:00Z | 220 | 230 | 45 | -18 | 0.05 |
| 28N085 | 2026-12-17T18:00Z | 230 | 235 | 45 | -20 | 0.06 |
| 28N085 | 2026-12-17T18:00Z | 240 | 230 | 45 | -22 | 0.05 |
| 28N085 | 2026-12-17T18:00Z | 250 | 230 | 47 | -25 | 0.05 |
| 28N085 | 2026-12-17T18:00Z | 260 | 230 | 48 | -27 | 0.06 |
| 28N085 | 2026-12-17T18:00Z | 270 | 230 | 48 | -29 | 0.05 |
| 28N085 | 2026-12-17T18:00Z | 280 | 230 | 49 | -31 | 0.05 |
| 28N085 | 2026-12-17T18:00Z | 290 | 230 | 50 | -33 | 0.06 |
| 28N085 | 2026-12-17T18:00Z | 300 | 230 | 52 | -36 | 0.05 |
| 28N085 | 2026-12-17T18:00Z | 310 | 230 | 52 | -38 | 0.05 |
| 28N085 | 2026-12-17T18:00Z | 320 | 230 | 53 | -40 | 0.06 |
| 28N085 | 2026-12-17T18:00Z | 330 | 230 | 55 | -42 | 0.05 |
| 28N085 | 2026-12-17T18:00Z | 340 | 230 | 54 | -44 | 0.06 |
| 28N085 | 2026-12-17T18:00Z | 350 | 230 | 53 | -46 | 0.06 |
| 28N085 | 2026-12-17T18:00Z | 360 | 230 | 52 | -49 | 0.05 |
| 28N085 | 2026-12-17T18:00Z | 370 | 230 | 53 | -49 | 0.05 |
| 28N085 | 2026-12-17T18:00Z | 380 | 230 | 52 | -49 | 0.05 |

… (11,421 more rows in the original file)
