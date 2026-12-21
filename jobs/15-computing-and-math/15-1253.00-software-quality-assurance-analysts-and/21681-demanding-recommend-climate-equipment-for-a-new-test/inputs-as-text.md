# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Cedar\_Air\_Balance\_leak\_test\_5207.pdf

[Open the file](inputs/Cedar_Air_Balance_leak_test_5207.pdf) · PDF, 4 KB

```
Cedar Air Balance   Report 5207
Page 1
Cedar Air Balance
Testing and balancing, St. Paul, Minnesota
Report 5207 Room 114 air leakage test, Harness Works Building Tested Thursday 14 May 2026, 1:30 to 4:00 pm
What was done
Calibrated fan set in door 114A, blowing into the room. Flow read at steady room pressure measured against Bay 118.
Portable AC was switched off and its hose panel in window W2 taped. Building HVAC in normal operation. Outdoor 71 F,
wind under 5 mph.
Flow needed to hold the room above Bay 118
Condition
2.5 Pa
5 Pa
10 Pa
15 Pa
A. As found, grille TG-1 open
272 CFM
395 CFM
574 CFM
714 CFM
B. TG-1 covered and the gap along the partition head taped
89 CFM
135 CFM
205 CFM
261 CFM
C. As B, with all three window sashes taped as well
69 CFM
104 CFM
158 CFM
201 CFM
Fan was in the doorway, so leakage of the door itself is not in these numbers. With a working sweep and gasket allow
about 10 CFM at 5 Pa. Without them the door alone took 60 to 80 CFM on a separate check.
Smoke pencil
With the portable AC running, smoke at TG-1 and along the partition head moved from Bay 118 into Room 114, briskly.
With it off there was a slow drift the same way. Dust streaks on the Room 114 side of TG-1 and on the plaster below the
beam pockets agree with that.
Spot particle counts, 0.5 micron and larger, per cubic foot
Place
Time
Count
Room 112 open office, near north partition
1:40 pm
14,200
Corridor C1, at door 114A
1:50 pm
37,600
Bay 118, router running
2:05 pm
638,000
Outdoors, Equipment Yard
2:20 pm
51,900
Temperature and humidity at time of test
Room 112: 73 F, 44 %. Corridor C1: 74 F, 45 %. Bay 118: 76 F, 43 %.
Pressures read with a digital manometer, last calibrated 9 January 2026. Flows plus or minus 5 percent. Tape removed at end of test.
```

## Equipment\_environment\_extracts.pdf

[Open the file](inputs/Equipment_environment_extracts.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Loftblock Stage Systems   Fly Rack binder, section 4
Page 1
Fly Rack equipment: environment pages
Copied out of the installation manuals by H. Wheeler, 29 May 2026. One section per item, wording as the maker has it.
Temperatures are at the air inlet of the item, not somewhere else in the room.
A1 Ronnel T240 server (tags A1, A2 same family)
Parameter
Operating
Recommended
Inlet temperature
10 to 35 C
18 to 27 C
Relative humidity
8 to 80 %, non-condensing
not stated
Maximum rate of change
20 C per hour
5 C per hour where tape is in the same
room
Airborne particulate
ISO 14644-1 Class 8 or cleaner
Room supply air filtered to MERV 11 or
better
Contaminants
No conductive, corrosive or hygroscopic residue-forming dust.
Mineral residue from humidification counts as contamination
and is not covered by warranty.
The server throttles at 35 C inlet and shuts itself off at 42 C. A shutdown of this kind does not flush the write cache.
A4 Kestrel LT-16 tape autoloader
Parameter
Drive operating
Cartridges held in magazine
Temperature
10 to 35 C
16 to 25 C
Relative humidity
20 to 80 %, non-condensing
20 to 60 %
Wet bulb, maximum
26 C
26 C
Rate of change
5 C per hour, 10 % RH per hour
same
A6 Ferrand OL-5 online UPS
Parameter
Value
Ambient
0 to 40 C
Battery
Sealed lead-acid. Five-year design life at 25 C average. Life falls by about half for each 10 C above that.
Humidity
5 to 95 %, non-condensing
Remote shutdown
Two dry contact inputs. Closing input 1 starts the ordered shutdown script on attached hosts, about 6
minutes to all hosts off.
B1, B5 Sennet RT-8 motion simulator and B2, B6 I/O chassis
Parameter
Value
Ambient
5 to 40 C
Humidity
10 to 85 %, non-condensing
Filters
Foam inlet filter, wash monthly in dusty rooms

--- page 2 of 2 ---
Loftblock Stage Systems   Fly Rack binder, section 4
Page 2
B3 Tarn 8-channel load-cell conditioner
Parameter
Value
Rated accuracy 0.02 % of full scale
23 C plus or minus 3 C, 30 to 70 % RH, after 60 min warm-up
Operating, accuracy not rated
0 to 50 C, 10 to 90 % RH
Temperature effect on zero outside the rated band
0.005 % of full scale per C
Certificates of calibration are valid only for readings taken inside the rated band.
C2 Optiq 600 encoder bench (open glass scale)
Parameter
Value
Ambient during measurement
18 to 28 C
Humidity
30 to 60 %, non-condensing. Any condensation on the scale requires factory cleaning.
Air cleanliness with the cover open
ISO 14644-1 Class 8
D1 to D4 Holm AX-10 axis drive cabinet, 10 hp
Parameter
Value
Ambient at cabinet inlet
0 to 40 C
Humidity
5 to 85 %, non-condensing, pollution degree 2
Enclosure
IP20, fan cooled through the front door
Heat given off by the cabinet, for sizing room ventilation:
Load, % of rated
0
25
50
75
100
Power section loss, W
40
120
190
270
360
Add 40 W for the control section at any load. These figures leave out the braking resistor. Average resistor power depends
on the duty and is given off as heat wherever the resistor is mounted. Motor losses and shaft work are given off at the
motor and the load.
```

## FlyRack\_equipment\_schedule\_r4.xlsx

[Open the file](inputs/FlyRack_equipment_schedule_r4.xlsx) · Excel workbook, 36 KB

**Sheet: Phase 1**

| FLY RACK  Phase 1  (rolls in Mon 17 Aug 2026) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Measured = clamp or PDU reading, average over a full soak run. All per unit, watts. |   |   |   |   |   |   |   |
| Tag | Item | Qty | Location | Fed from | Nameplate W (each) | Measured W (each) | Notes |
| A1 | Build / test server, 2U | 3 | Rm 114 Rack A | UPS | 800 | 210 | Ronnel T240. Runs nightly suites and the cue replay hosts. |
| A2 | Previz render host | 1 | Rm 114 Rack A | UPS | 1000 | 340 | One GPU. Only loaded during render compare. |
| A3 | NAS, 12 bay | 1 | Rm 114 Rack A | UPS | 400 | 120 | Soak captures and video |
| A4 | LTO tape autoloader | 1 | Rm 114 Rack A | UPS | 130 | 35 | Archive sets live in the magazine, about 16 tapes at a time |
| A5 | 48-port switch | 2 | Rm 114 Rack A | UPS | 370 | 75 |   |
| A6 | UPS, 5 kVA online | 1 | Rm 114 Rack A | PP-2 ckt 4 | 4500 | 1990 | Measured at the input plug with all of Rack A and Rack B running. Has network card and dry contact inputs. |
| B1 | Real-time motion simulator | 2 | Rm 114 Rack B | UPS | 450 | 160 | Stands in for the theater hoists |
| B2 | I/O chassis | 4 | Rm 114 Rack B | UPS | 150 | 45 |   |
| B3 | Load-cell conditioner, 8 ch | 1 | Rm 114 Rack B | UPS | 60 | 25 | Reference channel for every load test. Cal due March. |
| B4 | Safety PLC | 2 | Rm 114 Rack B | UPS | 40 | 15 |   |
| C1 | Workstation with two monitors | 2 | Rm 114 bench | PP-2 ckt 6 | 400 | 110 |   |
| C2 | Encoder bench, optical | 1 | Rm 114 bench | PP-2 ckt 6 | 120 | 40 | Open glass scale |
| D1-D2 | Axis drive cabinet, 10 hp | 2 | Rm 114 N wall | PP-2 ckt 8/10/12, 14/16/18 | 7500 | 1900 | Input reading. Soak profile averages 25% of rated load. Braking resistor sits on the cabinet roof and took 340 W average over the same run. |
| W1-W2 | Winch, 10 hp motor and gearbox | 2 | Winch Bay 120 | D1-D2 |   |   | Motors and loads are in Bay 120, cable through the corridor sleeve |
| E1 | Load-test camera set | 4 | Winch Bay 120 | Switch | 15 | 9 |   |

**Sheet: Phase 2**

| FLY RACK  Phase 2  (January 2027, cabinets bought, PO 26-031) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Measured = clamp or PDU reading, average over a full soak run. All per unit, watts. |   |   |   |   |   |   |   |
| Tag | Item | Qty | Location | Fed from | Nameplate W (each) | Measured W (each) | Notes |
| D3-D4 | Axis drive cabinet, 10 hp | 2 | Rm 114 N wall | PP-2 spares | 7500 | 1900 | Same model, same soak profile and resistor as D1-D2. Reading taken from D1-D2. |
| W3-W4 | Winch, 10 hp motor and gearbox | 2 | Winch Bay 120 | D3-D4 |   |   |   |
| B5 | Real-time motion simulator | 1 | Rm 114 Rack B | UPS | 450 | 160 | Same as B1 |
| B6 | I/O chassis | 2 | Rm 114 Rack B | UPS | 150 | 45 | Same as B2 |

**Sheet: Wish list**

| Wish list  (no budget, no date) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Measured = clamp or PDU reading, average over a full soak run. All per unit, watts. |   |   |   |   |   |   |   |
| Tag | Item | Qty | Location | Fed from | Nameplate W (each) | Measured W (each) | Notes |
| X1 | Second previz render host | 1 | Rm 114 Rack A | UPS | 1000 | 340 | Mark would like one |
| X2 | 10-axis drive cabinet | 1 | TBD | TBD | 22000 |   | Not before a new lease |

**Sheet: Revisions**

| Rev | Date | By | Change |
|---|---|---|---|
| r1 | 2026-01-20 | H. Wheeler | First list |
| r2 | 2026-03-12 | H. Wheeler | Added encoder bench. Winches moved out of 114 to Bay 120. |
| r3 | 2026-05-01 | H. Wheeler | Phase 2 cabinets bought. Split into its own tab. |
| r4 | 2026-06-04 | H. Wheeler | Measured column filled in from the May soak run in Bay 120. Trial rig in 114 is a separate 2.2 kW setup and gets taken apart in July. |

## Fwd\_Room\_114\_climate.eml

[Open the file](inputs/Fwd_Room_114_climate.eml) · email, 4 KB

```
From: Olga Williamson <olga.williamson@loftblockstage.com>
To: Janet Martinez <janet.martinez@loftblockstage.com>
Cc: Hassan Wheeler <hassan.wheeler@loftblockstage.com>, Gregory Scott <gregory.scott@loftblockstage.com>
Date: Tue, 09 Jun 2026 08:41:00 -0500
Subject: Fwd: Room 114 climate, what everyone said

Janet, here is the whole thread so you have it in one place. I asked everybody to say their piece once and then leave you alone.

Olga


---------- Forwarded messages ----------

From: Crystal Whitfield
Date: Mon, 8 Jun 2026 16:52
Subject: Re: Room 114 climate

The number is $21,500, all in, with labor, freight and tax. It came out of the Phase 2 money and Alexander signed it last week. There isn't a second pot this year. If it comes in under I'll be happy, but I don't need it to.

Please use the FN-07 form so I'm not retyping quotes.

Crystal

-----

From: Mark Taylor
Date: Mon, 8 Jun 2026 15:30
Subject: Re: Room 114 climate

My wants, in order.

1. 50 percent humidity, all year. Every machine room I ever worked in ran 45 to 55, and we lost two I/O cards in January right after somebody walked across that carpet.
2. The 5-ton. I'd rather have too much cooling than too little, and I do want that second render host some day.
3. A backup for the cooling, so we don't come in on a Monday to a cooked rack. Two units would be ideal.

From the day the rack goes in, the soak runs go round the clock, weekends too. The drives will be working whenever the hosts are.

Mark

-----

From: Melissa Ellis
Date: Mon, 8 Jun 2026 14:05
Subject: Re: Room 114 climate

From my side: there are never more than two of us in there, and from about 6 pm to 8 am and all weekend there's nobody. If something goes wrong we find out from the test results the next morning. We take load-cell readings at any hour, so they have to be good at 3 am as well as at noon.

Melissa

-----

From: Gregory Scott
Date: Mon, 8 Jun 2026 11:47
Subject: Re: Room 114 climate

Prairie Flats cut weekdays 8 to 4:30. They also ran late, to 10 pm, Tuesday 26 through Friday 29 May for a load-in, and they were closed Memorial Day. They've been good neighbors and I don't want to pick a fight about dust. Most of what's on that rack is MDF, you can tell by the color.

I'd think a couple of those HEPA room purifiers would take care of it, they're $449 each. I had Twin Lakes put everything I could think of on one quote.

Kessel Brothers say they can work around us any week in July or August. Nothing has gone to the landlord yet. I'll send the package in whenever you tell me what's in it.

Gregory

-----

From: Hassan Wheeler
Date: Mon, 8 Jun 2026 10:20
Subject: Re: Room 114 climate

Both logger files are in the folder, January and May into June. The trial rig was in there the whole time.

Two things you won't see in the columns. I've cleaned the server fans three times since the portable went in at the start of May, and it was once all winter. And on Saturday 30 May the portable tripped its breaker a little after 1 in the afternoon. I happened to be in the building and reset it about quarter to four.

The winter fin-tube heaters under the windows were on in January with the valves where they always are. They can be shut off if you'd rather.

Hassan

-----

From: Alexander Kaplan
Date: Mon, 8 Jun 2026 09:15
Subject: Room 114 climate

The rack moves on Monday 17 August. Bay 120 is promised to the Duluth job from the 18th, so there's no leaving it where it is. I want the room steady for at least three full days before we roll anything in.

Otherwise I'll go with what Janet recommends.

Alexander
```

## Kessel\_Brothers\_quote\_26-0417.pdf

[Open the file](inputs/Kessel_Brothers_quote_26-0417.pdf) · PDF, 8 KB

```
--- page 1 of 2 ---
Kessel Brothers Mechanical   Quote 26-0417
Page 1
Kessel Brothers Mechanical
Heating, cooling and refrigeration. Minneapolis, Minnesota
Quote
Date
Good through
For
Site
26-0417
Tue 2 June 2026
Thu 2 July 2026
Loftblock Stage Systems
Harness Works Building, Rm 114
What we recommend
Option A, a 5-ton split system. We went off the nameplates on your list for Rack A, Rack B, the UPS and the bench, 11.7
kW or 40,000 BTU/h, and added 15,500 for the west glass. That comes to 55,500 BTU/h. We left the drive cabinets out
since we did not have heat figures for them, and the 5-ton gives you some room for that.
If you want to spend less, Option C is on our shelf and could be in within a week. We have a good many of them in offices
around town and people are happy with them. Your own logger has the room sitting at 68 in January, so we would not
worry much about winter.
Options, installed
Each price covers equipment, pad or wall stand in the Equipment Yard, refrigerant lines up to 40 ft, wall sleeve, new
breaker and wiring from LP-1B, permit, start-up, labor and tax. One-year labor warranty.
Option
Equipment
Installed
Delivery after order
A
KB 60 split: outdoor unit and ducted air handler, single stage, nominal 5 ton
$14,950
In stock
B
Vintera VXR-24 ductless, one wall head, nominal 2 ton
$6,980
In stock
C
Vintera VXR-36 ductless, one wall head, nominal 3 ton
$9,340
In stock
D
Vintera VXR-36L ductless, one wall head, nominal 3 ton, cold-climate cooling
model
$11,780
4 weeks
E
Two Vintera VXR-18L ductless, one wall head each, nominal 1.5 ton each,
cold-climate cooling model
$14,900 for the pair
4 weeks
F
Arden CR-3 computer-room unit, floor standing, 3 ton, with steam humidifier and
MERV 11 filters
$28,600
14 weeks
Installation takes three working days for any of A to E, all inside and outside work included. Room must be clear along the
west wall.
Add-ons, installed, tax included
Item
What it is
Price
WB-18 / WB-36
Wind baffle and head-pressure kit for L models, per outdoor unit
$690
CP-1
Condensate pump with line to the floor sink in Janitor 116, one per indoor head
$385
SL-1
Sheet metal cover and sealant at grille TG-1, seal the partition head gap full length, both
reversible
$640
FF-1
Mount an owner-supplied fan filter unit on the Room 112 partition, cut and trim the opening, cord
and plug connection
$475
HW-1
Water line and drain line for an owner-supplied humidifier, from Janitor 116
$310
DM-1
Take out and dispose of the portable AC panel, restore the W2 sash
no charge with any
option
Without CP-1 the condensate line runs through the wall to grade.
Terms
Price holds if the order is placed on or before the good-through date. 20 percent deposit with order. An order may be
cancelled for a full refund through the end of the tenth business day after it is placed. After that the equipment is released
from the factory and 25 percent of the option price is kept. Landlord approval is by the owner. We do not set equipment until
we have it in writing.

--- page 2 of 2 ---
Kessel Brothers Mechanical   Quote 26-0417
Page 2
Performance and electrical data
Cooling capacity at full speed, BTU/h. Indoor 72 F dry bulb, 59 F wet bulb, outdoor as shown. Total is sensible plus
moisture removal.
Option
Nominal
Total at 95 F
Sensible at 95 F
Total at 85 F
Sensible at 85 F
Lowest speed,
total
A
60,000
55,200
44,700
57,600
45,900
single stage
B
24,000
22,100
18,800
23,000
19,200
7,000
C
36,000
33,300
28,700
34,700
29,300
9,600
D
36,000
33,600
28,900
35,000
29,500
9,800
E, each
18,000
16,800
14,600
17,500
14,900
5,600
F
36,000
36,500
34,800
37,600
35,700
two stage
Outdoor temperature range for cooling:
Option
Range as shipped
With factory kit
A
45 F to 115 F
none offered
B, C
14 F to 115 F. Unit locks out below 14 F and restarts on its own
above 18 F.
None offered. Running below the range by any added
control ends the compressor warranty.
D, E
14 F to 115 F
Down to -30 F with WB kit
F
-30 F to 105 F with remote condenser supplied
included
Electrical, at 208 V from LP-1B. MCA is minimum circuit ampacity, MOCP is largest breaker:
Option
Phase
MCA
MOCP
Breaker poles
Notes
A
1
35 outdoor, 8 air handler
60, 15
2 + 2
Two circuits
B
1
17
25
2
Indoor head fed from outdoor unit
C
1
24
40
2
same
D
1
26
40
2
same
E, each
1
14
20
2
One circuit per outdoor unit
F
3
31
45
3
Humidifier included in MCA
Outdoor unit, sound pressure at 1 meter, cooling at full speed, and wall sleeve:
Option
dBA at 1 m
Weight, lb
Wall sleeve
A
71
238
one, 3 in.
B
50
108
one, 3 in.
C
56
172
one, 3 in.
D
54
181
one, 3 in.
E, each
51
104
one each, 3 in.
F
66
210 condenser, 520 indoor
two, 3 in.
Wall heads have washable mesh filters only. They are not made to take pleated or higher-grade filters, and they bring in no outside or
make-up air.
```

## Lease\_extracts\_Rm114.docx

[Open the file](inputs/Lease_extracts_Rm114.docx) · Word document, 38 KB

#### Lease extracts: Suite 110 to 120, Harness Works Building

Landlord: Quarry Row Properties LLC. Tenant: Loftblock Stage Systems, Inc. Pages copied for the Room 114 file by G. Scott, 1 June 2026. The sections not shown do not deal with building work or equipment.

##### Article 1. Definitions (part)

1.4 "Business Day" means any day other than a Saturday, a Sunday, or a legal holiday on which federal government offices in Minneapolis are closed.

1.9 "Historic Elements" means the exterior masonry, the steel window sash and glass, the freight doors and the painted wall sign, which are subject to the preservation covenant recorded against the Building.

##### Article 7. Utilities and Waste Water (part)

7.2 Tenant shall not place on any panel a load greater than the panel can carry under the electrical code in force. Panels serving the Premises may not be replaced or enlarged without a separate agreement.

7.5 Condensate, humidifier drainage and all other water from Tenant's equipment shall go to the sanitary drains of the Building. Nothing shall be discharged to grade, to the alley or to the Equipment Yard. Landlord has had ice claims at the yard gate and will enforce this section.

##### Article 9. Alterations

9.1 Interior work that is not structural, does not touch the Historic Elements and costs less than \$10,000 in any one project area may be done on five days' notice to Landlord, without consent.

9.2 Any equipment outside the Premises, and any opening through an exterior wall, requires Landlord's prior written consent. Tenant shall submit a description, the manufacturer's data sheet showing size, weight and sound level, a sketch of the location, and the route and size of any opening.

9.3 Landlord shall answer a complete submission within fifteen (15) Business Days after the day it is received. Silence is not consent. An incomplete submission does not start the period.

9.4 Historic Elements. Tenant shall not remove, alter, cut, film, paint or bond anything to the sash or glass, and shall not run any duct, hose or equipment through a window opening. Storm panels inside the sash are allowed without consent if they can be lifted out, leave no mark and are clear, white or neutral grey as seen from the street.

9.5 Walls. Openings in the exterior masonry shall be made in mortar joints where possible. Tenant is limited to one opening of not more than three (3) inches in diameter for Room 114.

9.6 At the end of the Term Tenant shall remove equipment placed under 9.2 and make good.

##### Article 12. Conduct between Tenants (part)

12.3 Tenants acknowledge that the Building is a working building. The sawing and routing done in Bay 118 is a permitted use. Nothing in this Lease obliges the tenant of Bay 118 to change its hours or its dust collection.

##### Exhibit C. Equipment Yard

| Item            | Rule                                                                                         |
|-----------------|----------------------------------------------------------------------------------------------|
| Location        | West side at grade, inside the fence. No equipment on the roof or on brackets on the wall.   |
| Loftblock share | One pad area, 5 ft by 9 ft                                                                   |
| Sound           | No outdoor unit louder than 60 dBA at 1 meter at full load, by the manufacturer's data sheet |
| Support         | Pad or stand, 18 in. clear of the ground for snow                                            |
| Access          | Weekdays 7 am to 5 pm, two days' notice                                                      |

## Panel\_LP-1B\_schedule.xlsx

[Open the file](inputs/Panel_LP-1B_schedule.xlsx) · Excel workbook, 37 KB

**Sheet: LP-1B**

| PANEL LP-1B |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Harness Works Building, Corridor C1 outside Rm 114. Serves Loftblock suite only. |   |   |   |   |   |   |   |   |
| 120/208 V, 3 phase, 4 wire. Main breaker 100 A. 42 spaces. Bolt-on breakers, full size only, tandems not accepted. |   |   |   |   |   |   |   |   |
| Fly Rack circuits are on PP-2, not on this panel. |   |   |   |   |   |   |   |   |
| Ckt | Breaker A | Poles | Load | Phase | Load | Poles | Breaker A | Ckt |
| 1 | 20 | 1 | Rm 112 receptacles N | A | Suite heat pump HP-1 | 3 | 40 | 2 |
| 3 | 20 | 1 | Rm 112 receptacles S | B | (2) |   |   | 4 |
| 5 | 20 | 1 | Rm 112 lighting | C | (2) |   |   | 6 |
| 7 | 20 | 1 | Rm 110 lighting | A | Bench welder, Bay 120 | 2 | 30 | 8 |
| 9 | 20 | 1 | Rm 110 receptacles | B | (8) |   |   | 10 |
| 11 | 20 | 1 | Kitchenette counter | C | Copier | 1 | 20 | 12 |
| 13 | 20 | 1 | Refrigerator | A | Conference room | 1 | 20 | 14 |
| 15 | 20 | 1 | Dishwasher | B | Reception | 1 | 20 | 16 |
| 17 | 20 | 1 | Rm 114 receptacles W (portable AC) | C | Restroom hand dryers | 1 | 20 | 18 |
| 19 | 20 | 1 | Rm 114 receptacles E and N | A | Restroom lighting and fan | 1 | 20 | 20 |
| 21 | 20 | 1 | Rm 114 lighting | B | Air compressor | 3 | 30 | 22 |
| 23 | 30 | 2 | Water heater | C | (22) |   |   | 24 |
| 25 |   |   | (23) | A | (22) |   |   | 26 |
| 27 | 30 | 3 | Bay 120 hoist | B | Bay 120 door operator | 1 | 20 | 28 |
| 29 |   |   | (27) | C | Exterior lighting W | 1 | 20 | 30 |
| 31 |   |   | (27) | A | Shop bench receptacles | 1 | 20 | 32 |
| 33 | 20 | 1 | Bay 120 receptacles | B | Shop bench receptacles | 1 | 20 | 34 |
| 35 | 20 | 1 | Bay 120 lighting | C | Ice maker | 1 | 20 | 36 |
| 37 | 20 | 1 | Corridor sign and door access | A | SPACE |   |   | 38 |
| 39 | 20 | 1 | Fire alarm interface | B | SPACE |   |   | 40 |
| 41 | 20 | 1 | Network closet | C | SPACE |   |   | 42 |

**Sheet: 30-day reading**

| Demand recording, LP-1B main, 10 May to 8 June 2026 |   |   |   |   |
|---|---|---|---|---|
| Recorder on the main lugs for 30 days, 15-minute demand. Electrician: Volk Electric, work order 5520. |   |   |   |   |
| Date | Max A, phase A | Max A, phase B | Max A, phase C | Time of max |
| 2026-05-10 | 23 | 24 | 27 | 13:45 |
| 2026-05-11 | 36 | 45 | 31 | 14:00 |
| 2026-05-12 | 38 | 42 | 34 | 16:00 |
| 2026-05-13 | 42 | 38 | 31 | 14:45 |
| 2026-05-14 | 37 | 37 | 37 | 14:00 |
| 2026-05-15 | 35 | 44 | 40 | 16:15 |
| 2026-05-16 | 21 | 19 | 19 | 14:15 |
| 2026-05-17 | 21 | 21 | 23 | 15:15 |
| 2026-05-18 | 41 | 45 | 41 | 14:15 |
| 2026-05-19 | 44 | 38 | 37 | 15:00 |
| 2026-05-20 | 38 | 41 | 33 | 14:30 |
| 2026-05-21 | 34 | 40 | 35 | 13:30 |
| 2026-05-22 | 34 | 39 | 36 | 15:45 |
| 2026-05-23 | 24 | 21 | 26 | 16:15 |
| 2026-05-24 | 19 | 23 | 19 | 15:45 |
| 2026-05-25 | 19 | 27 | 25 | 15:45 |
| 2026-05-26 | 42 | 35 | 38 | 13:15 |
| 2026-05-27 | 42 | 38 | 32 | 14:45 |
| 2026-05-28 | 38 | 43 | 36 | 15:45 |
| 2026-05-29 | 34 | 44 | 42 | 15:30 |
| 2026-05-30 | 19 | 25 | 20 | 14:30 |
| 2026-05-31 | 27 | 24 | 21 | 15:30 |
| 2026-06-01 | 44 | 43 | 32 | 15:30 |
| 2026-06-02 | 37 | 37 | 32 | 14:30 |
| 2026-06-03 | 46 | 49 | 44 | 13:00 |
| 2026-06-04 | 42 | 43 | 37 | 13:15 |
| 2026-06-05 | 44 | 44 | 36 | 15:45 |
| 2026-06-06 | 25 | 21 | 19 | 13:45 |
| 2026-06-07 | 24 | 22 | 21 | 14:45 |
| 2026-06-08 | 34 | 37 | 37 | 15:15 |
| Highest | 46 | 49 | 44 |   |

## Purchase\_request\_FN-07.xlsx

[Open the file](inputs/Purchase_request_FN-07.xlsx) · Excel workbook, 35 KB

**Sheet: Purchase request**

| Loftblock Stage Systems |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| PURCHASE REQUEST   Form FN-07   rev. Feb 2026 |   |   |   |   |   |   |   |   |   |   |
| PR number (Finance fills in) |   |   |   |   |   |   |   |   |   |   |
| Requested by |   |   |   |   |   |   |   |   |   |   |
| Date |   |   |   |   |   |   |   |   |   |   |
| Project / room |   |   |   |   |   |   |   |   |   |   |
| Budget line |   |   |   |   |   |   |   |   |   |   |
| Budget approved (\$) |   |   |   |   |   |   |   |   |   |   |
| Need-by date on site |   |   |   |   |   |   |   |   |   |   |
| Line | Vendor | Quote no. and item | Description / model | Qty | Unit price (\$) | Extended (\$) | Taxed on this PR? (Y/N) | Order-by date | Expected on site | Why we need it (one line) |
| 1 |   |   |   |   |   |   |   |   |   |   |
| 2 |   |   |   |   |   |   |   |   |   |   |
| 3 |   |   |   |   |   |   |   |   |   |   |
| 4 |   |   |   |   |   |   |   |   |   |   |
| 5 |   |   |   |   |   |   |   |   |   |   |
| 6 |   |   |   |   |   |   |   |   |   |   |
| 7 |   |   |   |   |   |   |   |   |   |   |
| 8 |   |   |   |   |   |   |   |   |   |   |
| 9 |   |   |   |   |   |   |   |   |   |   |
| 10 |   |   |   |   |   |   |   |   |   |   |
| 11 |   |   |   |   |   |   |   |   |   |   |
| 12 |   |   |   |   |   |   |   |   |   |   |
| 13 |   |   |   |   |   |   |   |   |   |   |
| 14 |   |   |   |   |   |   |   |   |   |   |
| 15 |   |   |   |   |   |   |   |   |   |   |
| 16 |   |   |   |   |   |   |   |   |   |   |
| 17 |   |   |   |   |   |   |   |   |   |   |
| 18 |   |   |   |   |   |   |   |   |   |   |
| 19 |   |   |   |   |   |   |   |   |   |   |
| 20 |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   | Subtotal |   |   |   |   |   |
|   |   |   |   |   | Freight |   |   |   |   |   |
|   |   |   |   |   | Sales tax not already in a price |   |   |   |   |   |
|   |   |   |   |   | TOTAL |   |   |   |   |   |
|   |   |   |   |   | Left in budget |   |   |   |   |   |
| Other options priced and why not (two or three lines) |   |   |   |   |   |   |   |   |   |   |
| Conditions before the order is released |   |   |   |   |   |   |   |   |   |   |
| Approval |   | Name | Signature |   | Date |   |   |   |   |   |
| Operations |   | Olga Williamson |   |   |   |   |   |   |   |   |
| Finance |   | Crystal Whitfield |   |   |   |   |   |   |   |   |
| President (over \$10,000) |   | Alexander Kaplan |   |   |   |   |   |   |   |   |

**Sheet: How to fill in**

- 1. One PR per project. Several vendors on one PR is fine, one line per item, grouped by vendor.
- 2. Copy prices from the quote. Installed prices that already include tax go in as they are with N in the tax column.
- 3. Budget is the all-in number: goods, labor, freight and tax.
- 4. Anything over \$10,000 needs the president. Leave the signature block blank, Finance routes it.
- 5. Order-by date is the last day we can place the order and still make the need-by date, or the day the quote runs out if that is sooner.
- 6. If an order depends on somebody else saying yes first, say so in the conditions box.

## Rm114\_logger\_2026-01.csv

[Open the file](inputs/Rm114_logger_2026-01.csv) · CSV table, 170 KB

| # Logger LSS-ENV-02 / Rm 114 / set by H. Wheeler 2026-01-05 00:00 / 15 min / outdoor = roof sensor | glass = puck taped to center of middle window | inside face |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| # Trial rig in room throughout | 2.2 kW steady. Portable AC not in use this period. |   |   |   |   |   |   |   |   |   |
| # 2026-01-16 10:15-14:45 no data | logger down for battery change |   |   |   |   |   |   |   |   |   |
| timestamp | room\_F | room\_RH | glass\_F | office112\_F | office112\_RH | outdoor\_F | dP\_room\_minus\_shop\_Pa | count\_0p5um\_ft3 | count\_5um\_ft3 | portable\_AC\_amps |
| 2026-01-05 00:00 | 72.7 | 11.2 | 32.4 | 69.7 | 16.3 | 14.7 | -0.8 | 3900 | 20 | 0.0 |
| 2026-01-05 00:15 | 72.3 | 11.4 | 31.3 | 69.6 | 16.3 | 14.4 | -1.0 | 8700 | 60 | 0.0 |
| 2026-01-05 00:30 | 71.9 | 11.6 | 31.1 | 69.6 | 16.1 | 13.9 | -1.1 | 6900 | 70 | 0.0 |
| 2026-01-05 00:45 | 71.7 | 11.9 | 31.1 | 69.5 | 16.1 | 13.8 | -0.9 | 7300 | 30 | 0.0 |
| 2026-01-05 01:00 | 71.4 | 12.1 | 31.9 | 69.6 | 16.0 | 13.7 | -0.7 | 8100 | 30 | 0.0 |
| 2026-01-05 01:15 | 71.2 | 12.3 | 30.3 | 69.7 | 15.8 | 13.5 | 0.5 | 5900 | 30 | 0.0 |
| 2026-01-05 01:30 | 70.7 | 12.5 | 30.8 | 69.8 | 15.7 | 13.1 | -0.9 | 9800 | 40 | 0.0 |
| 2026-01-05 01:45 | 70.7 | 12.6 | 29.2 | 69.8 | 15.6 | 12.9 | -0.9 | 9400 | 40 | 0.0 |
| 2026-01-05 02:00 | 70.2 | 12.8 | 31.1 | 69.6 | 15.6 | 12.6 | -0.3 | 8000 | 40 | 0.0 |
| 2026-01-05 02:15 | 69.9 | 13.0 | 29.6 | 69.7 | 15.4 | 12.2 | -0.8 | 8500 | 50 | 0.0 |
| 2026-01-05 02:30 | 69.8 | 13.2 | 28.7 | 69.6 | 15.3 | 12.0 | -0.7 | 9800 | 50 | 0.0 |
| 2026-01-05 02:45 | 69.7 | 13.4 | 28.4 | 69.4 | 15.4 | 11.8 | -0.2 | 8200 | 40 | 0.0 |
| 2026-01-05 03:00 | 69.3 | 13.5 | 29.4 | 69.5 | 15.4 | 11.9 | -0.8 | 8800 | 50 | 0.0 |
| 2026-01-05 03:15 | 69.0 | 13.7 | 28.9 | 69.7 | 15.3 | 11.9 | -1.2 | 6900 | 40 | 0.0 |
| 2026-01-05 03:30 | 68.8 | 13.9 | 28.9 | 69.6 | 15.2 | 11.6 | -0.4 | 10700 | 50 | 0.0 |
| 2026-01-05 03:45 | 68.6 | 14.0 | 28.3 | 69.7 | 15.0 | 11.2 | -0.7 | 11300 | 50 | 0.0 |
| 2026-01-05 04:00 | 68.4 | 14.2 | 28.0 | 69.6 | 14.9 | 10.9 | -0.9 | 9800 | 50 | 0.0 |
| 2026-01-05 04:15 | 68.4 | 14.2 | 28.1 | 69.7 | 14.9 | 10.8 | -1.4 | 8800 | 30 | 0.0 |
| 2026-01-05 04:30 | 68.2 | 14.3 | 27.7 | 69.7 | 15.0 | 11.1 | -0.9 | 8500 | 40 | 0.0 |
| 2026-01-05 04:45 | 68.1 | 14.3 | 28.6 | 69.6 | 15.0 | 11.1 | -0.6 | 10600 | 50 | 0.0 |
| 2026-01-05 05:00 | 68.1 | 14.3 | 28.1 | 69.5 | 15.0 | 10.8 | -0.8 | 7600 | 40 | 0.0 |
| 2026-01-05 05:15 | 68.1 | 14.4 | 28.6 | 69.4 | 15.2 | 11.3 | -0.6 | 6000 | 30 | 0.0 |
| 2026-01-05 05:30 | 68.2 | 14.4 | 28.6 | 69.6 | 15.2 | 11.7 | -1.0 | 9300 | 30 | 0.0 |
| 2026-01-05 05:45 | 68.1 | 14.4 | 30.3 | 69.6 | 15.3 | 11.9 | -0.9 | 12700 | 70 | 0.0 |
| 2026-01-05 06:00 | 68.1 | 14.5 | 28.9 | 69.7 | 15.2 | 11.8 | -1.6 | 8300 | 40 | 0.0 |
| 2026-01-05 06:15 | 68.1 | 14.5 | 28.2 | 69.9 | 15.2 | 11.9 | -0.9 | 10000 | 40 | 0.0 |
| 2026-01-05 06:30 | 68.2 | 14.5 | 29.1 | 69.7 | 15.4 | 12.2 | 0.2 | 9600 | 30 | 0.0 |
| 2026-01-05 06:45 | 68.1 | 14.6 | 29.2 | 69.9 | 15.4 | 12.6 | -0.6 | 10000 | 60 | 0.0 |
| 2026-01-05 07:00 | 68.4 | 14.6 | 29.6 | 70.1 | 15.3 | 12.7 | -0.5 | 9800 | 50 | 0.0 |
| 2026-01-05 07:15 | 68.1 | 14.7 | 30.7 | 70.1 | 15.4 | 12.8 | -1.0 | 11000 | 50 | 0.0 |
| 2026-01-05 07:30 | 68.4 | 15.2 | 29.9 | 70.4 | 17.3 | 13.6 | -0.6 | 9800 | 40 | 0.0 |
| 2026-01-05 07:45 | 68.4 | 15.7 | 29.3 | 70.3 | 17.4 | 13.5 | -0.0 | 6600 | 40 | 0.0 |
| 2026-01-05 08:00 | 68.5 | 16.3 | 31.4 | 70.4 | 17.6 | 14.3 | -0.8 | 66700 | 520 | 0.0 |
| 2026-01-05 08:15 | 68.2 | 16.8 | 30.7 | 70.4 | 17.7 | 14.4 | -1.1 | 97900 | 900 | 0.0 |
| 2026-01-05 08:30 | 68.5 | 17.4 | 31.5 | 70.5 | 17.9 | 15.1 | -0.2 | 87800 | 710 | 0.0 |
| 2026-01-05 08:45 | 68.4 | 17.9 | 31.2 | 70.6 | 18.1 | 15.7 | -0.4 | 76800 | 560 | 0.0 |
| 2026-01-05 09:00 | 68.4 | 18.4 | 32.1 | 70.5 | 18.4 | 16.2 | 0.0 | 99900 | 1220 | 0.0 |
| 2026-01-05 09:15 | 68.4 | 18.9 | 31.7 | 70.4 | 18.6 | 16.7 | -0.9 | 111700 | 1100 | 0.0 |
| 2026-01-05 09:30 | 68.6 | 19.4 | 32.8 | 70.5 | 18.9 | 17.5 | -1.0 | 81900 | 490 | 0.0 |
| 2026-01-05 09:45 | 68.6 | 19.9 | 33.3 | 70.4 | 19.2 | 18.0 | -0.7 | 84800 | 430 | 0.0 |
| 2026-01-05 10:00 | 68.4 | 20.3 | 33.9 | 70.6 | 19.2 | 18.4 | -0.5 | 108400 | 1210 | 0.0 |
| 2026-01-05 10:15 | 68.6 | 20.8 | 33.4 | 70.7 | 19.3 | 18.5 | -0.2 | 120500 | 810 | 0.0 |
| 2026-01-05 10:30 | 68.5 | 21.3 | 35.1 | 70.6 | 19.5 | 19.0 | -1.1 | 128700 | 1020 | 0.0 |
| 2026-01-05 10:45 | 68.8 | 21.7 | 34.2 | 70.5 | 19.8 | 19.5 | -0.2 | 110300 | 770 | 0.0 |
| 2026-01-05 11:00 | 68.7 | 22.1 | 35.1 | 70.6 | 19.9 | 19.8 | -0.8 | 79200 | 580 | 0.0 |
| 2026-01-05 11:15 | 68.5 | 22.5 | 35.1 | 70.6 | 20.0 | 20.0 | -1.3 | 107700 | 640 | 0.0 |
| 2026-01-05 11:30 | 68.6 | 22.9 | 34.4 | 70.4 | 20.3 | 20.4 | -1.1 | 114000 | 880 | 0.0 |
| 2026-01-05 11:45 | 68.8 | 23.3 | 35.3 | 70.5 | 20.5 | 20.9 | -0.6 | 123500 | 800 | 0.0 |
| 2026-01-05 12:00 | 68.9 | 23.7 | 34.7 | 70.6 | 20.6 | 21.2 | -0.4 | 100700 | 860 | 0.0 |
| 2026-01-05 12:15 | 68.8 | 24.0 | 36.4 | 70.6 | 21.0 | 22.0 | -0.4 | 97400 | 770 | 0.0 |
| 2026-01-05 12:30 | 69.0 | 24.3 | 36.2 | 70.7 | 21.2 | 22.5 | -0.5 | 93100 | 990 | 0.0 |
| 2026-01-05 12:45 | 69.1 | 24.6 | 35.5 | 70.6 | 21.2 | 22.5 | -1.5 | 216000 | 1540 | 0.0 |
| 2026-01-05 13:00 | 69.4 | 24.9 | 36.5 | 70.6 | 21.3 | 22.6 | -0.7 | 104600 | 810 | 0.0 |
| 2026-01-05 13:15 | 69.3 | 25.2 | 36.7 | 70.5 | 21.8 | 23.5 | -0.6 | 85800 | 830 | 0.0 |
| 2026-01-05 13:30 | 69.4 | 25.4 | 37.6 | 70.5 | 22.1 | 23.9 | -0.7 | 156100 | 1300 | 0.0 |
| 2026-01-05 13:45 | 69.3 | 25.7 | 38.6 | 70.3 | 22.4 | 24.3 | -1.2 | 130200 | 1260 | 0.0 |

… (2,613 more rows in the original file)

## Rm114\_logger\_2026-05.csv

[Open the file](inputs/Rm114_logger_2026-05.csv) · CSV table, 132 KB

| # Logger LSS-ENV-02 / Rm 114 / set by H. Wheeler 2026-05-18 00:00 / 15 min / outdoor = roof sensor | glass = puck taped to center of middle window | inside face |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| # Trial rig in room throughout | 2.2 kW steady. Portable AC amps taken at the receptacle. |   |   |   |   |   |   |   |   |   |
| timestamp | room\_F | room\_RH | glass\_F | office112\_F | office112\_RH | outdoor\_F | dP\_room\_minus\_shop\_Pa | count\_0p5um\_ft3 | count\_5um\_ft3 | portable\_AC\_amps |
| 2026-05-18 00:00 | 73.9 | 53.9 | 59.5 | 73.5 | 46.0 | 53.2 | -6.4 | 13600 | 80 | 11.4 |
| 2026-05-18 00:15 | 73.4 | 51.1 | 58.1 | 73.1 | 46.4 | 52.7 | -6.8 | 14200 | 80 | 11.3 |
| 2026-05-18 00:30 | 72.8 | 49.2 | 58.2 | 73.1 | 46.3 | 52.2 | -7.1 | 22000 | 70 | 11.3 |
| 2026-05-18 00:45 | 72.8 | 48.7 | 58.8 | 72.9 | 46.4 | 51.8 | -0.3 | 7800 | 30 | 0.4 |
| 2026-05-18 01:00 | 73.2 | 48.2 | 58.2 | 73.0 | 46.2 | 51.4 | -0.5 | 7800 | 40 | 0.4 |
| 2026-05-18 01:15 | 73.4 | 47.8 | 58.2 | 73.2 | 45.7 | 50.9 | -0.5 | 7400 | 40 | 0.4 |
| 2026-05-18 01:30 | 73.8 | 47.4 | 57.7 | 73.2 | 45.5 | 50.6 | -1.4 | 7500 | 40 | 0.4 |
| 2026-05-18 01:45 | 74.0 | 47.0 | 57.7 | 72.9 | 45.8 | 50.4 | -0.8 | 10800 | 60 | 0.4 |
| 2026-05-18 02:00 | 73.8 | 46.6 | 58.2 | 73.1 | 45.7 | 50.5 | -1.0 | 11900 | 70 | 0.4 |
| 2026-05-18 02:15 | 74.5 | 46.2 | 57.5 | 73.3 | 45.2 | 50.2 | -0.5 | 11800 | 80 | 0.4 |
| 2026-05-18 02:30 | 74.4 | 45.8 | 58.5 | 73.4 | 45.0 | 49.8 | -0.8 | 9900 | 50 | 0.4 |
| 2026-05-18 02:45 | 73.7 | 46.9 | 57.5 | 73.3 | 45.0 | 49.6 | -7.0 | 18500 | 90 | 11.4 |
| 2026-05-18 03:00 | 73.0 | 48.1 | 56.6 | 73.3 | 45.1 | 49.8 | -5.8 | 22800 | 120 | 11.4 |
| 2026-05-18 03:15 | 72.0 | 49.2 | 57.0 | 73.2 | 45.1 | 49.3 | -6.3 | 26100 | 100 | 11.5 |
| 2026-05-18 03:30 | 72.4 | 48.8 | 56.3 | 73.1 | 45.2 | 49.3 | -0.4 | 7800 | 30 | 0.4 |
| 2026-05-18 03:45 | 72.5 | 48.4 | 55.8 | 73.2 | 45.1 | 49.4 | -1.0 | 12200 | 40 | 0.4 |
| 2026-05-18 04:00 | 72.9 | 47.9 | 56.4 | 73.2 | 45.3 | 49.8 | -0.8 | 6500 | 30 | 0.4 |
| 2026-05-18 04:15 | 73.3 | 47.5 | 56.8 | 73.4 | 44.9 | 49.8 | -0.7 | 10000 | 70 | 0.4 |
| 2026-05-18 04:30 | 73.4 | 47.1 | 56.8 | 73.4 | 44.9 | 49.7 | -0.8 | 7200 | 50 | 0.4 |
| 2026-05-18 04:45 | 73.3 | 46.7 | 56.7 | 73.4 | 44.8 | 49.6 | -1.1 | 7000 | 60 | 0.4 |
| 2026-05-18 05:00 | 73.8 | 46.4 | 56.8 | 73.5 | 44.6 | 49.4 | -1.0 | 7000 | 30 | 0.4 |
| 2026-05-18 05:15 | 74.0 | 46.0 | 56.7 | 73.7 | 44.3 | 49.3 | -0.8 | 6600 | 30 | 0.4 |
| 2026-05-18 05:30 | 74.2 | 45.7 | 57.0 | 73.8 | 44.2 | 49.7 | -0.9 | 8700 | 50 | 0.4 |
| 2026-05-18 05:45 | 74.3 | 45.3 | 57.7 | 73.9 | 44.2 | 49.9 | -1.0 | 9900 | 40 | 0.4 |
| 2026-05-18 06:00 | 73.7 | 46.6 | 57.6 | 73.6 | 44.8 | 50.2 | -6.0 | 18500 | 120 | 11.3 |
| 2026-05-18 06:15 | 72.6 | 47.9 | 58.1 | 73.6 | 45.0 | 50.7 | -7.8 | 22700 | 110 | 11.2 |
| 2026-05-18 06:30 | 72.1 | 49.3 | 56.5 | 73.7 | 44.9 | 51.1 | -6.7 | 31600 | 160 | 11.2 |
| 2026-05-18 06:45 | 72.5 | 48.8 | 57.6 | 73.8 | 45.0 | 51.8 | -0.4 | 8100 | 40 | 0.4 |
| 2026-05-18 07:00 | 72.8 | 48.3 | 58.8 | 74.1 | 44.9 | 52.6 | 0.1 | 7500 | 50 | 0.4 |
| 2026-05-18 07:15 | 73.0 | 47.9 | 58.7 | 74.1 | 45.0 | 52.9 | -0.5 | 9600 | 40 | 0.4 |
| 2026-05-18 07:30 | 73.4 | 47.7 | 58.9 | 74.1 | 45.1 | 53.2 | -0.4 | 11700 | 50 | 0.4 |
| 2026-05-18 07:45 | 73.5 | 47.6 | 59.8 | 74.0 | 45.5 | 53.8 | -1.0 | 8900 | 60 | 0.4 |
| 2026-05-18 08:00 | 74.2 | 47.4 | 59.5 | 74.1 | 45.6 | 54.4 | -1.0 | 63900 | 510 | 0.4 |
| 2026-05-18 08:15 | 74.3 | 47.2 | 61.5 | 73.9 | 46.0 | 54.8 | -0.7 | 101500 | 970 | 0.4 |
| 2026-05-18 08:30 | 74.9 | 47.0 | 61.3 | 73.8 | 46.5 | 55.6 | -0.4 | 54100 | 380 | 0.4 |
| 2026-05-18 08:45 | 74.1 | 46.4 | 61.3 | 73.7 | 46.9 | 56.2 | -6.9 | 365100 | 4110 | 11.4 |
| 2026-05-18 09:00 | 73.5 | 48.4 | 61.8 | 73.7 | 47.1 | 56.7 | -7.1 | 315700 | 3610 | 11.4 |
| 2026-05-18 09:15 | 72.8 | 50.3 | 62.3 | 73.5 | 47.8 | 57.5 | -7.0 | 290500 | 1950 | 11.2 |
| 2026-05-18 09:30 | 73.3 | 50.0 | 63.6 | 73.5 | 48.2 | 58.3 | -0.4 | 121800 | 890 | 0.4 |
| 2026-05-18 09:45 | 73.6 | 49.7 | 63.9 | 73.8 | 47.9 | 59.0 | -1.3 | 61400 | 740 | 0.4 |
| 2026-05-18 10:00 | 74.1 | 49.4 | 64.5 | 73.8 | 48.3 | 59.5 | -0.2 | 112100 | 870 | 0.4 |
| 2026-05-18 10:15 | 74.5 | 49.1 | 64.7 | 73.4 | 49.1 | 60.0 | -0.5 | 107900 | 1300 | 0.4 |
| 2026-05-18 10:30 | 74.8 | 48.8 | 64.6 | 73.5 | 49.2 | 60.5 | -0.6 | 123200 | 1260 | 0.4 |
| 2026-05-18 10:45 | 74.2 | 48.2 | 64.3 | 73.3 | 49.8 | 61.1 | -6.1 | 483500 | 4350 | 11.3 |
| 2026-05-18 11:00 | 73.6 | 48.0 | 65.2 | 73.3 | 50.1 | 61.6 | -7.0 | 250800 | 2230 | 11.3 |
| 2026-05-18 11:15 | 73.0 | 50.4 | 65.0 | 73.3 | 50.5 | 62.3 | -7.0 | 377400 | 3250 | 11.2 |
| 2026-05-18 11:30 | 72.5 | 50.2 | 65.7 | 73.2 | 50.8 | 62.8 | -6.9 | 238000 | 1880 | 11.2 |
| 2026-05-18 11:45 | 72.7 | 50.0 | 66.0 | 73.1 | 51.3 | 63.3 | -0.0 | 128300 | 910 | 0.4 |
| 2026-05-18 12:00 | 73.5 | 49.6 | 65.9 | 74.8 | 48.7 | 63.7 | -0.3 | 109300 | 850 | 0.4 |
| 2026-05-18 12:15 | 74.0 | 49.3 | 66.6 | 74.7 | 49.0 | 63.9 | -0.5 | 105200 | 600 | 0.4 |
| 2026-05-18 12:30 | 74.4 | 49.0 | 67.7 | 74.6 | 49.4 | 64.6 | -0.6 | 91200 | 570 | 0.4 |
| 2026-05-18 12:45 | 75.0 | 48.6 | 67.4 | 74.8 | 49.3 | 64.9 | -1.0 | 119000 | 1500 | 0.4 |
| 2026-05-18 13:00 | 74.4 | 48.3 | 68.2 | 75.1 | 49.0 | 65.2 | -6.3 | 374000 | 2610 | 11.3 |
| 2026-05-18 13:15 | 74.3 | 48.2 | 69.6 | 74.9 | 49.8 | 66.2 | -6.8 | 225100 | 1600 | 11.4 |
| 2026-05-18 13:30 | 73.8 | 48.2 | 68.7 | 74.9 | 50.0 | 66.3 | -6.4 | 274700 | 2670 | 11.4 |
| 2026-05-18 13:45 | 73.7 | 50.5 | 68.2 | 74.9 | 49.9 | 66.2 | -6.6 | 231000 | 2030 | 11.6 |
| 2026-05-18 14:00 | 73.3 | 50.0 | 68.3 | 74.7 | 50.2 | 66.3 | -5.9 | 393300 | 2780 | 11.1 |

… (1,959 more rows in the original file)

## Rm114\_plan\_A-114.pdf

[Open the file](inputs/Rm114_plan_A-114.pdf) · PDF, 5 KB

```
W1
W2
W3
114A  3-0 x 7-0
RACK A
RACK B
D1
Ph 1
D2
Ph 1
D3
Ph 2
D4
Ph 2
BENCH
C1 C2
ROOM 114
TEST LAB
ceiling 11-6, hard plaster
6 LED strips, 38 W each, on ceiling
carpet tile on slab (2019)
BAY 118   PRAIRIE FLATS SCENIC (other tenant)
CNC router and panel saw. Bag collector returns air to the bay.
No cooling, to 88 F in July. Heated to 60 F in winter.
TG-1  24 x 12 transfer grille, 7-0 AFF
ROOM 112   LOFTBLOCK OPEN OFFICE
heated and cooled by HP-1, carpeted, 9 desks
CORRIDOR C1
LP-1B
PP-2 adj.
JANITOR 116
floor sink, sanitary
about 24 ft from Rm 114 west
wall by way of ceiling
WINCH BAY 120
W1 to W4, load stands
EQUIPMENT YARD
fenced, at grade
see Lease Exhibit C
open to NW wind
18'-0"
26'-0"
N
NOTES
1. Windows W1 to W3: steel sash, single glazed, about 5-0 wide
 x 7-0 high, original 1911. U 1.04. Openings vary, verify in field.
2. West wall: 16 in. brick, plaster direct, U 0.24.
3. South partition: steel stud, no insulation, U 0.32. Open gap
 along the head where it meets the old beam pockets.
4. TG-1 is left over from the photo studio. Not part of any
  required return path or fire separation.
5. Fin-tube under each window, building hot water loop, valve
 on each set near 68 F. Can be shut off in the room.
6. Keep 6 in. clear in front of the fin-tube covers.
7. Floor above (tenant) and slab: treat as 72 F.
8. Dashed = Fly Rack layout, not yet in place.
9. Portable AC now vents through a panel in the W2 sash.
OPENINGS
Mark
Size
Faces
Type
W1
5-0 x 7-0
West
single glazed steel sash
W2
5-0 x 7-0
West
same, AC vent panel in lower vent
W3
5-0 x 7-0
West
same
114A
3-0 x 7-0
Corridor
hollow metal, no sweep, worn gasket
TG-1
24 x 12
Bay 118
stamped steel grille, open
LOFTBLOCK STAGE SYSTEMS
Harness Works Building, Northeast Minneapolis
ROOM 114 TEST LAB, EXISTING WITH FLY RACK LAYOUT
Scale 1/4 in = 1 ft on 11 x 17
Drawn: G. Scott     Date: 2026-05-12     Rev B 2026-06-02
A-114
0
4'
8'
```

## Twin\_Lakes\_quote\_SQ-88316.pdf

[Open the file](inputs/Twin_Lakes_quote_SQ-88316.pdf) · PDF, 8 KB

```
--- page 1 of 2 ---
Twin Lakes Controlled Environments   Quote SQ-88316
Page 1
Twin Lakes Controlled Environments
Lab, print and archive room supply. Bloomington, Minnesota
Quote
Date
Good through
For
SQ-88316
Thu 4 June 2026
Fri 31 July 2026
Loftblock Stage Systems, G. Scott
Priced as asked, one of everything that could apply. Order only what you need. Prices are before tax. Minnesota and local
sales tax 9.025 percent is added to goods and freight. Freight is a flat $260 for any order on this quote.
Item
Description
Each
Delivery
101
Single-hose portable AC, 14,000 BTU/h (ASHRAE), 115 V
$729
stock
110
Dehumidifier, 70 pint per day, 115 V, 6.8 A, pump out
$1,140
stock
201
HUM-U ultrasonic humidifier, 115 V
$585
stock
202
HUM-E9 evaporative humidifier, 115 V, 0.9 A
$640
stock
203
HUM-E18 evaporative humidifier, 115 V, 1.4 A, plumbed fill, built-in humidistat
$1,190
1 week
204
HUM-S10 electrode steam humidifier, 208 V, 1 phase, 16.4 A
$2,340
3 weeks
205
DI cartridge for HUM-U
$58
stock
206
Wick and pad set for HUM-E18
$96
stock
301
Room air purifier, HEPA, recirculating, 300 CFM, 115 V, 0.9 A
$449
stock
302
FFU-22 fan filter unit, 2 x 2 ft, HEPA, 115 V, 1.1 A
$1,265
2 weeks
303
FFU-24 fan filter unit, 2 x 4 ft, HEPA, 115 V, 2.6 A
$1,690
2 weeks
304
Pre-filters for FFU, MERV 11, pack of 12
$72
stock
305
Electronic air cleaner, ionizing plate, 400 CFM, 115 V
$780
stock
306
Vacuum, HEPA, static-safe
$540
stock
307
Door sweep and gasket set, 3-0 x 7-0
$118
stock
401
Interior window insert, clear acrylic, up to 5 x 7 ft
$540
3 weeks from sizes
402
Interior window insert, double wall, solar-control grey, up to 5 x 7 ft
$795
3 weeks from sizes
403
Solar film, adhesive, silver 35, three windows, applied
$620
2 weeks
501
Wi-Fi thermometer with phone app
$89
stock
502
RoomWatch 4 monitor: 2 temperature/RH probes, leak rope, dry contact output, email and
text alerts, logs to CSV
$495
stock
503
Pressure transmitter, 0 to 30 Pa, reads into 502
$165
stock
601
Static mat kit: floor mat, bench mat, wrist straps, ground cord
$169
stock

--- page 2 of 2 ---
Twin Lakes Controlled Environments   Quote SQ-88316
Page 2
Humidifiers
Item
Catalog rating
Output at 72 F, 35 %
RH
Water and upkeep
201 HUM-U
8 gal per day
2.8 lb/h
Needs demineralized water, 20 microsiemens/cm or less. One DI
cartridge treats about 45 gallons of city water. On untreated water
the minerals leave with the mist.
202 HUM-E9
9 gal per day, at 80 F and
10 % RH
1.7 lb/h
Tap water. Hand fill, 4 gal tank. Wick monthly in season.
203 HUM-E18
18 gal per day, at 80 F and
10 % RH
3.4 lb/h
Tap water, plumbed, drains on a timer. Pad every three months in
season.
204 HUM-S10
10 lb/h steam
10 lb/h
Tap water. Drain water to 140 F. Cylinder once or twice a season.
Fan filter units
Item
Filter
Airflow with clean filters
Control
Sound at 1 m
302 FFU-22
HEPA 99.97 % at 0.3 micron, MERV 11
pre-filter slot
100 to 330 CFM at up to 60 Pa
speed dial
47 dBA
303 FFU-24
same
480 to 820 CFM at up to 60 Pa
speed dial
56 dBA
Both can stand upright on a wall opening and draw from the next room. Input at 150 CFM for FFU-22 is about 95 W. A
pre-filter lasts about two months in an office.
Window inserts and film
Peak cooling load through the glass on a July design day in Minneapolis, sun and conduction together, heavy masonry
building, BTU/h for each square foot of window:
Window
U
North
East
South
West
Single glazed, bare
1.04
42
138
92
148
Single glazed with film 403
1.02
29
84
57
88
With insert 401
0.52
33
110
72
118
With insert 402
0.45
19
58
40
62
Temperature of the surface facing the room, room at 70 F, still air. The coldest spot is along the bottom edge:
Window
Outdoor 20 F
Outdoor 0 F
Outdoor -10 F
Outdoor -20 F
Bare, or with film 403
35
21
14
7
With insert 401, center / bottom edge
52 / 50
45 / 42
41 / 38
38 / 34
With insert 402, center / bottom edge
55 / 53
48 / 46
45 / 43
42 / 39
Inserts press into the opening against a soft tube on all four sides. No screws, no adhesive, lift out by hand. Made to size:
send width and height at three points for each opening. Made-to-size goods cannot be returned. Film 403 bonds to the
glass and is permanent.
Monitor 502
Any reading can close the dry contact on a limit you set. Runs four hours on its own battery. Keeps logging if the network
drops.
```
