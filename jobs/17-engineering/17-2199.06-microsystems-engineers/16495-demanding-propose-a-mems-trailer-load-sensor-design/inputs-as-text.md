# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-09-02\_Petrov\_pilot\_results\_and\_0.25pct.eml

[Open the file](inputs/2026-09-02_Petrov_pilot_results_and_0.25pct.eml) · email, 2 KB

```
From: Nathan Schultz <nathan.schultz@arroyonorteride.com>
To: Dakota Weber <dakota.weber@arroyonorteride.com>
Cc: Charlotte Brooks <charlotte.brooks@arroyonorteride.com>
Date: Wed, 02 Sep 2026 16:42:10 -0500
Subject: FW: Pilot results and the accuracy class

Dakota,

See below. They want a quarter percent and they have put money behind it:
$2.40 a unit over the $19.20, every year, if we sign up to R-08 as written.
On their volumes that is real. I would like the proposal to say yes.
I have told Vernon he gets our answer by the end of September.

Nathan

-----Original Message-----
From: Vernon Petrov <v.petrov@sandhilltrailer.com>
Sent: Wednesday, September 2, 2026 2:05 PM
To: Nathan Schultz
Subject: Pilot results and the accuracy class

Nathan,

You have the full log (Sandhill_pilot_weighings_2026.xlsx). Short version for
your people:

- 192 weighings, five trailers, ten scales, March to July.
- 95 % of indicated loads are within about 1,700 lb of the ticket. We need 510.
- The poor readings are mostly low: the trailer says it is lighter than it is.
  That is the direction that gets a driver fined.
- The Texas scales are tolerable. It falls apart on the long Mexican runs.
- I looked for a cause. The best match I can find is ambient temperature. The
  correlation with error is about 0.6, leaving out the two tickets with a
  suspension fault, and the cool mornings up on the plateau are the worst of
  all. The PT-160A is a quarter-percent part at room temperature but its
  maker says little about the rest of the range.

So our conclusion is that we need the quarter percent held across the full
temperature range, over 0-150 psig, for life. That is R-08 in rev C. I know
it is tight. I would rather pay for it once than explain another pilot.

R-09 also matters to our sales side. The number has to be there at the dock,
before the driver pulls out. A reading he only gets down the road is too late
to move a pallet.

If any clause gives you trouble, tell me which one, and what we would get
instead. I can carry a good argument to our chief engineer. I can't carry
"we'll do our best".

Vernon Petrov
Chassis Systems Engineering
Sandhill Trailer Company
```

## Customer\_interviews\_May-Aug\_2026.docx

[Open the file](inputs/Customer_interviews_May-Aug_2026.docx) · Word document, 39 KB

#### Customer interviews, trailer load sensing

Arroyo Norte Ride Systems, Inc. Sales & Applications. Compiled by Nathan Schultz, 24 August 2026. Calls and visits between May and August 2026; Dakota Weber sat in where marked (DW). Notes are close to verbatim where in quotation marks, otherwise my summary.

##### 1. Sandhill Trailer Company, Vernon Petrov, Chassis Systems Engineering. Plant visit, 11 June 2026 (DW)

Builds about 56,000 dry vans and reefers a year, roughly 80 % on our AR-230 slider. Wants a factory-fit tandem load sensor as a standard line item from model year 2028. ES-4471 is the document that counts; rev C came out 20 July.

What the fleets do with it: the driver loads, checks the number, slides the tandems if needed, and goes. The US side is 34,000 lb on the tandem. "If I can give him a number he trusts to about five hundred pounds he'll stop leaving a thousand on the dock, and he'll stop paying overweight fines." On the Mexican side the permits their cross-border fleets run are higher, see Cadereyta.

Gateway is the Loadline GW-5 or a competitor's, always in the nose box on the front wall with the battery. Sensor is back on the slider. One three-wire run down the trailer. Their electrical group had ground bounce trouble on the ABS lamp circuit in 2024 and is touchy about it.

They wash out reefers with hot high-pressure water, and the wand goes everywhere, including underneath. Connector failures are their top electrical warranty item.

Air quality: "It's whatever the tractor makes." He showed us a manifold off a three-year-old trailer with a brown film of compressor oil in it and about a spoonful of water. Fleets that run to Amarillo or Denver in January pour methanol line antifreeze into the gladhand.

He believes the pilot shows they need a much better transducer than the trade normally sells. Asked twice whether we could hold a quarter of a percent. I said we'd come back in September.

Wants one part number across all van models.

##### 2. Loadline Fleet Data, Russell Meyer, VP Hardware. Video call, 18 June 2026 (DW)

Retrofits gateways and sensors to trailers already on the road. Installed base 310,000 trailers. Wants a load kit: sensor, T-fitting, harness, sold through his installers.

GW-5 gateway has two LIN masters, one CAN port (J1939 at 250k) and two 0–5 V analog inputs. No SENT receiver and no plan for one. "LIN is fine. CAN is fine. Don't make me respin the board." Gateway is in the nose on vans; on flatbeds they hang it on the front crossmember.

About 30 % of his fleets run Monterrey and further south every week.

Accuracy: plus or minus 2 % of the tandem load would already be better than what he sells today. "Nobody has ever sent one back over half a percent. They send it back because it said 33,600 and the scale said 35,100."

About a third of his fleets have automatic dump on the suspension. The driver opens the doors and the bags go flat, so the trailer does not creep away from the dock. When the doors close they fill again.

He would take a plain message that says the number is not ready yet. His drivers already wait for tire pressure to report.

Price: pays \$22.40 today for an analog unit. Will not go over \$19 on volume. Installer time is his biggest cost, so no second fitting and nothing that has to point a certain way unless it is obvious which way.

##### 3. Kestrel Undercarriage, Kwame Peterson, Program Manager. Lunch, Pharr, 2 July 2026

Assembles sliders: buys our suspension, adds axles, hubs and brakes, ships the rolling assembly. Two lines in Reynosa. Has asked us for a quote on a load sensor fitted and leak-tested at his plant, with numbers through FY32.

The numbers are his planning figures for the van sliders he builds for Sandhill, less the ones that go out as service parts without a sensor. He doesn't put sensors on anything for anyone else and doesn't expect to. Sandhill tells him what part to fit and he gets it on their price.

He needs the sensor to go on with one wrench, 1/4 NPT, and survive a 150 psi leak test with the rest of the manifold. Torque will not be gentle.

He asked whether the part could arrive in returnable totes. I said yes.

##### 4. Remolques Cadereyta, S.A. de C.V., purchasing manager. Plant visit, Cadereyta Jiménez, NL, 9 July 2026 (DW)

Vans and curtain-siders for Mexican domestic and cross-border fleets, about 14,000 units a year, 70 % air ride. All of it on our AR-230 or the heavier AR-260.

Customers load the tandem to 19,000 kg where the route permit allows. He wants the reading good to that weight. The AR-260 has the same bag and about the same lb-per-psi as the AR-230.

Trailers are built near 400 m and work anywhere between Veracruz and Toluca. "Our people will not recalibrate. If it needs a technician, it is a decoration."

Uses Loadline gateways on everything. LIN or CAN.

Accuracy target 2 %. Very firm on price: wanted \$17.50, settled near \$18.

##### 5. Brazos Bend Aggregates, fleet operations manager. Call, 15 July 2026

Runs 640 end dumps hauling crushed stone and caliche and speaks for a buying group of nine quarry haulers. Air-ride tandems. The group would fit the whole fleet and then every new trailer.

Wants to close two of his five scale houses. The load number would go from the trailer straight to the delivery ticket: so many tons, so many dollars. "My customer sees the same number I see and we're done." Has a \$34 budget per sensor because it replaces a scale and an operator.

Would accept 1 % if it is repeatable. Asked how soon we could have a hundred. Keen, pays on time, knows our suspensions well.

Not interested in axle weights for the highway; they stay on private haul roads and short county routes.

##### 6. Halvorsen Brake Electronics, sourcing lead. Call, 22 July 2026

Trailer ABS/EBS controllers. Wants a second source for the application pressure sensor: 0–150 psig, ratiometric 0.5–4.5 V, short pigtail, 1.2 m to the controller, ±1.5 % of full scale.

Buys 220,000 a year in total and pays \$7.85 now. Would give us 30,000 in the first year at \$7.60 and grow it.

Said the volumes would "pay for the rest of your program". I tend to agree that a big number up front would help us with the foundry.

##### 7. Lone Prairie Flatbed, owner. Trade show, 29 July 2026

Three models, about 15,000 trailers a year. Every one on a four-spring tandem with equalizers, no options. Liked the demo unit, liked the price, wants to be first in the flatbed market with a load readout.

Has a Loadline gateway on order for the 2028 models.

##### 8. Coastal Bend Livestock Trailers, engineering lead. Call, 5 August 2026

Pot-belly cattle trailers, all air ride, 1,200 a year. Will take whatever Sandhill takes as long as it has LIN. Cattle move about, so he knows the number needs a few seconds of averaging. Washes out with caustic.

## ES-4471\_rev\_C\_tandem\_load\_sensor.pdf

[Open the file](inputs/ES-4471_rev_C_tandem_load_sensor.pdf) · PDF, 86 KB

```
--- page 1 of 2 ---
Sandhill Trailer Company   ES-4471 rev C   20 July 2026
Page 1
ES-4471 Tandem load sensor, air-ride van and reefer trailers
Sandhill Trailer Company, Engineering Standards. Revision C, 20 July 2026. Prepared: V. Petrov. Supersedes
revision B of 2 March 2026.
1 Background
Sandhill will fit a tandem load indication to van and reefer trailers from model year 2028. The load on a
tandem with air springs follows the air-spring pressure. A sensor reads that pressure and the trailer reports a
load.
Revision C tightens R-08 from ±1.0 % to ±0.25 % of full scale and adds R-09, following the pilot of March to
July 2026.
2 Requirements
Clause
Subject
Requirement
R-01
Application
One sensor per tandem group, fitted in the air-spring manifold on the slider. One part
number for all van and reefer models.
R-02
Use
Indicates the tandem group load so the driver and fleet can stay within legal axle loads. It
is not a scale for buying or selling goods.
R-03
Medium
Tractor-supplied compressed air with condensate, compressor oil, desiccant dust and
methanol line antifreeze.
R-04
Working pressure
10 to 95 psig in service. Supply pressure of up to 150 psig if the height control valve
sticks.
R-05
Measuring range
0 to 150 psig.
R-06
Overpressure
Proof 300 psi for 5 minutes with no lasting change. Burst 450 psi minimum with no
release of air. Both across the operating temperature range.
R-07
System accuracy
Indicated tandem load within ±510 lb (1.5 % of 34,000 lb) of a certified scale for 95 % of
weighings, between 30,000 and 36,000 lb, under R-09, R-10 and R-11.
R-08
Sensor accuracy
Total error band ±0.25 % of full scale from –40 to +85 °C, including linearity, pressure
and temperature hysteresis, repeatability and drift for life.
R-09
Availability
Load reading that meets R-07 within 60 seconds of the last change in load, at the dock
and before the trailer is moved.
R-10
Temperature
Operating –40 to +85 °C. Storage to +105 °C.
R-11
Elevation
Sea level to 2,600 m, with no driver action and no recalibration.
R-12
Self-contained
The sensor output shall be complete in itself. It shall not depend on data from the tractor,
the gateway or satellite position. Trailers change tractors daily and gateways come from
several makers.
R-13
Sealing
IP67 and IP69K with connector mated. Hot wash 80 °C at 100 bar, sensor at road
temperature, 20 cycles.
R-14
Vibration and shock
SAE J1455 chassis-mounted profile. Gravel and salt per the same document.
R-15
Supply
Trailer 12 V system, 9 to 16 V. Load dump 40 V, reverse battery, 24 V jump start.
R-16
Output
Digital, to a gateway in the nose box over harness H-88213 (Figure 1). SAE J1939 at 250
kbit/s, LIN 2.x or SENT. Supplier to recommend.
R-17
Ground shift
Up to ±0.5 V between sensor ground and gateway ground with lamps and ABS active. No
effect on accuracy.
R-18
Field calibration
One, at commissioning on a certified scale. None after that for the life of the trailer.
R-19
Mounting
1/4 NPT. Any orientation.
R-20
Diagnostics
Report open, short, supply and out-of-range faults. Report any condition in which the load
reading should not be trusted.
R-21
Life
10 years, 1,000,000 miles, 2,000,000 pressure cycles of 10 to 90 psig.

--- page 2 of 2 ---
Sandhill Trailer Company   ES-4471 rev C   20 July 2026
Page 2
Clause
Subject
Requirement
R-22
Price
Target $19.20 at 30,000 a year, FOB McAllen.
R-23
Delivery
Parts may be called off by Sandhill or delivered on Sandhill's price to the slider
assembler.
R-24
Approval
PPAP level 3. Production-intent samples March 2027, start of production 1 October 2027.
3 Response
The supplier shall answer each clause from R-01 to R-24. Where a clause is not accepted, the supplier shall
state what is offered in its place and the evidence for it.
Figure 1. Harness H-88213, 53 ft van
4 Revision record
Rev
Date
Change
A
2025-11-14
First issue
B
2026-03-02
R-13 hot wash added. R-17 ground shift added after ABS lamp circuit findings.
C
2026-07-20
R-08 from ±1.0 % to ±0.25 % FS. R-09 added. R-23 reworded.
```

## Fifth\_Wheel\_Data\_market\_brief\_26-14.pdf

[Open the file](inputs/Fifth_Wheel_Data_market_brief_26-14.pdf) · PDF, 144 KB

```
--- page 1 of 2 ---
Fifth Wheel Data Partners   Brief 26-14   June 2026
Page 1
On-board load indication for trailers, North America
Fifth Wheel Data Partners. Market brief 26-14, June 2026. Licensed to Arroyo Norte Ride Systems, Inc.
1 Trailer production
2024 and 2025 are estimates from builder returns. 2026 onward is our central forecast. Our low case is 15 %
below it from 2028 on. United States, Canada and Mexico, thousand units, trailers with a gross rating over
26,000 lb.
2 Share of new vans and reefers with factory load indication
Year
2024
2025
2026
2027
2028
2029
2030
2031
2032
Share, %
4
5
7
10
15
21
28
34
38
About 74 % of new vans and reefers have air suspension, up from 61 % in 2018. The share for platform
trailers is 48 %. Load indication is sold almost entirely on air suspension. The three largest builders are
expected to make it standard, which accounts for most of the rise after 2028. Four-in-five of those units will
report through a telematics gateway.
Retrofit: 38,000 units in 2025. We expect 60,000 to 95,000 a year by 2030. Retrofit suppliers' own plans have
added up to about 1.7 times what was sold in each of the last four years.
3 What fleets say
Survey of 212 fleets that have used on-board load indication, spring 2026. Reasons given for not relying on
the reading, more than one answer allowed.
Asked what accuracy would change how they load, 61 % said 500 lb on a tandem, 22 % said 1,000 lb and 11
% said 250 lb. The median price they expect to pay is $190 installed. Sensor cost to the kit maker is typically
9 to 12 % of that.

--- page 2 of 2 ---
Fifth Wheel Data Partners   Brief 26-14   June 2026
Page 2
Fines for overweight axles were reported by 58 % of fleets in the past year. Of these fleets, seven in ten had
a load indication on the trailer.
4 Products on the market
Product
Sensor
Accuracy
claimed
Output
Kit price
installed
Agreement with the
scale, fleet score of
5
Halden LoadEye 3
0–160 psia electronic
±0.5 % FS
0–5 V
$185
2.6
Medina OBW Pro
0–200 psia electronic
±0.25 % FS
J1939
$265
2.7
Corvane
AxleSense
0–150 psig electronic,
vented plug
±1.0 % FS
LIN
$210
3.5
Truline bar-end
dial
0–100 psig mechanical
gauge
±2 % FS
none, read at
the trailer
$62
3.4
Pallas SmartLoad
0–150 psia electronic
±0.5 % FS
LIN
$198
2.5
Scores are means of at least 25 fleets each. Corvane's score for reliability is 2.4, the lowest in the group.
Fleets named water inside the plug as the main cause. No product on the market tells the driver whether the
reading has settled.
5 Price trend
Sensor prices to kit makers and builders fell 2 to 3 % a year from 2020 to 2025. We expect the same to 2030.
```

## Opportunity\_pipeline\_2026-08-21.xlsx

[Open the file](inputs/Opportunity_pipeline_2026-08-21.xlsx) · Excel workbook, 8 KB

**Sheet: Pipeline**

| Trailer pressure / load sensor opportunities, FY28–FY32 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sales forecast of 21 August 2026. Units are sensors. One sensor per trailer unless noted. Price is the quoted or target price for FY28, US\$ each. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Customer | Application | FY28 | FY29 | FY30 | FY31 | FY32 | Price, \$ | Win probability | Range asked | Accuracy asked | Output asked | Contact | Stage | Sales note |
| OP-118 | Sandhill Trailer Company | Factory-fit tandem load, vans and reefers | 14000 | 30000 | 42000 | 44000 | 44000 | 19.2 | 0.7 | 0–150 psig | ±510 lb system, ±0.25 % FS sensor | J1939, LIN or SENT | V. Petrov | Spec issued (ES-4471 C) | Price good for our standard accuracy class. +\$2.40 if R-08 accepted as written. |
| OP-121 | Kestrel Undercarriage | Load sensor fitted to slider assembly | 11500 | 25500 | 36000 | 38000 | 38000 | 19.2 | 0.65 | 0–150 psig | Per drawing | Per drawing | K. Peterson | Quote requested | Ready buyer, ships from Reynosa. See interview. |
| OP-122 | Loadline Fleet Data | Retrofit load kit | 14000 | 32000 | 46000 | 52000 | 55000 | 18.9 | 0.6 | 0–100 psig | ±2 % of load | LIN or J1939 | R. Meyer | Samples requested | Aftermarket, orders monthly. |
| OP-126 | Remolques Cadereyta | Factory-fit tandem load | 3000 | 8000 | 12000 | 13000 | 13000 | 17.95 | 0.5 | up to 19,000 kg tandem | ±2 % of load | LIN or J1939 | Purchasing | Verbal interest | Price is the issue. |
| OP-127 | Brazos Bend Aggregates + group | End-dump payload | 8000 | 18000 | 26000 | 28000 | 28000 | 34 | 0.5 | 0–100 psig | ±1 % of load | J1939 or LIN | Fleet ops | Budget approved | Best price on the list. Wants to start now. |
| OP-129 | Halvorsen Brake Electronics | Brake application pressure, EBS | 30000 | 60000 | 85000 | 90000 | 90000 | 7.6 | 0.4 | 0–150 psig | ±1.5 % FS | 0.5–4.5 V ratiometric | Sourcing | RFQ received | Second source. Volume anchor. |
| OP-130 | Tidewater Tank Trailers | Payload on fuel tankers | 500 | 1500 | 2500 | 2500 | 2500 | 36 | 0.35 | 0–100 psig | ±1 % of load | 4–20 mA | Engineering | First call | Needs hazardous-location approval. Lab quoted \$220k and 11 months, not in our cost sheet. |
| OP-131 | Lone Prairie Flatbed | Factory-fit tandem load | 4000 | 9000 | 14000 | 15000 | 15000 | 18.5 | 0.5 | not stated | ±2 % of load | LIN | Owner | Trade show lead | Warm. Likes the price. |
| OP-133 | Coastal Bend Livestock Trailers | Factory-fit tandem load | 600 | 1200 | 1200 | 1200 | 1200 | 21 | 0.4 | same as Sandhill | same as Sandhill | LIN | Engineering | Verbal interest | Small but easy. |
|   | All lines, unweighted |   | 85600 | 185200 | 264700 | 283700 | 286700 |   |   |   |   |   |   |   |   |

**Sheet: Closed or parked**

| Closed or parked, for reference |   |   |   |   |
|---|---|---|---|---|
| Ref | Customer | Application | Reason | Date |
| OP-104 | Metro coach builder, San Antonio | Kneeling control pressure | Lost on price (\$6.90) | 2026-02-17 |
| OP-109 | Grain cart maker, Nebraska | Implement load | Hydraulic, 3,000 psi. Not our range. | 2026-03-30 |
| OP-115 | Trailer leasing company, Laredo | Retrofit load | Will buy through Loadline. Included in OP-122. | 2026-05-12 |

## PG-07\_design\_proposal\_rules\_issue\_6.docx

[Open the file](inputs/PG-07_design_proposal_rules_issue_6.docx) · Word document, 37 KB

#### PG-07 Product Review Board: what a design proposal must settle

Arroyo Norte Ride Systems, Inc., McAllen, TX. Issue 6, effective 1 February 2026. Owner: Charlotte Brooks, VP Product. Finance contact: Paul Schmidt.

##### What the board decides

- One recommended design, for named programs, with a spend request. The board approves, sends back or stops. It does not choose between options on the day.

- Alternatives considered belong in the body, with the reason each lost.

- If the design does not meet a customer requirement as written, say so against the clause number and say what the customer gets instead.

- State what would make you withdraw the recommendation.

##### Money

- Fiscal year runs 1 October to 30 September. FY28 starts 1 October 2027. Count payback in months from SOP. Take contribution evenly through each year.

- Volumes: unit forecast times win probability for revenue, contribution and payback. Show capacity at both the weighted and the full forecast.

- Quoted price holds for the first fiscal year, then falls 2 % a year, compounding. Take 1.5 % off the price as warranty reserve to get net price.

- Unit cost stays flat over the five years. No general overhead or cost of capital.

- Contribution margin is (net price – unit cost) / net price. Floor: 35 % in the third fiscal year, for every program taken. No averaging across programs.

- One-time spend is NRE, tooling and capital together. Payback on all of it in 36 months or less from SOP.

##### Engineering

- Use released design values from suppliers and from the line. Say where a value is your own estimate.

- Error statements: 95 % of readings. Combine independent terms by root-sum-square and show each term.

- Hand calculation is enough at this gate. Simulation and layout come after approval.

- Anything the case depends on that has not been shown on hardware goes in a list, with the test and the pass value.

##### Form

- Ten pages at most including figures. The first page carries the recommendation and the request, and has to stand alone.

- Workbook with live formulas, so Finance can change a volume or a price and see the result.

## Sandhill\_pilot\_weighings\_2026.xlsx

[Open the file](inputs/Sandhill_pilot_weighings_2026.xlsx) · Excel workbook, 23 KB

**Sheet: Readme**

- Sandhill Trailer Company – tandem load indication pilot, March to July 2026
- Owner: Vernon Petrov, Chassis Systems Engineering. Issued 28 July 2026.
- Five trailers on regular customer freight. One transducer per trailer, teed into the air-spring manifold on the slider.
- Transducer: Halden PT-160A, 0–160 psia, ±0.25 % FS (maker's certificates on file). All five rechecked after the pilot, all inside certificate.
- Logger: 10 Hz, 5 s mean. Reported pressure = transducer reading less 14.70 psi.
- Indicated tandem load = Zero + Slope × reported pressure. Zero and Slope were set once per trailer at the Pharr scale, empty and loaded, after rolling. See sheet Trailers.
- Scale weight is the tandem group weight from the certified ticket, in the unit printed on the ticket.
- Rolled = brakes released and trailer moved at least 50 ft since the last change in load.
- Event: After loading / After part unload / In transit.
- Nothing has been removed from the log. Driver and technician remarks are in the last column.

**Sheet: Weighings**

| No. | Date | Time | Trailer | Scale | Event | Rolled | Ambient °C | Reported pressure, psig | Indicated tandem, lb | Scale tandem | Scale unit | Ticket | Remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-03-09 | 08:05 | SHT-P2 | S04 | After loading | N | 22 | 67.89 | 32540 | 32780 | lb | 04-60597 |   |
| 2 | 2026-03-09 | 08:35 | SHT-P2 | S04 | After loading | Y | 33 | 67.94 | 32560 | 32780 | lb | 04-14128 |   |
| 3 | 2026-03-09 | 09:22 | SHT-P1 | S01 | After loading | N | 27 | 72.92 | 34960 | 35200 | lb | 01-42228 |   |
| 4 | 2026-03-09 | 09:47 | SHT-P1 | S01 | After loading | Y | 25 | 73.8 | 35340 | 35200 | lb | 01-21931 |   |
| 5 | 2026-03-09 | 14:21 | SHT-P2 | S03 | In transit | Y | 22 | 68.13 | 32650 | 32740 | lb | 03-82577 |   |
| 6 | 2026-03-09 | 16:12 | SHT-P1 | S05 | After loading | N | 41 | 73.88 | 35380 | 16330 | kg | 05-16259 |   |
| 7 | 2026-03-10 | 08:56 | SHT-P2 | S02 | In transit | Y | 32 | 67.25 | 32270 | 32680 | lb | 02-88169 |   |
| 8 | 2026-03-10 | 09:09 | SHT-P1 | S06 | In transit | Y | 26 | 73.2 | 35080 | 16300 | kg | 06-80927 |   |
| 9 | 2026-03-10 | 09:11 | SHT-P2 | S02 | After loading | N | 27 | 71.72 | 34180 | 34420 | lb | 02-97233 |   |
| 10 | 2026-03-10 | 13:03 | SHT-P2 | S01 | In transit | Y | 36 | 73.42 | 34910 | 34400 | lb | 01-59584 |   |
| 11 | 2026-03-10 | 15:02 | SHT-P1 | S09 | In transit | Y | 13 | 72.02 | 34580 | 16270 | kg | 09-49512 |   |
| 12 | 2026-03-10 | 15:17 | SHT-P1 | S09 | After part unload | N | 27 | 45.88 | 23320 | 10990 | kg | 09-85437 |   |
| 13 | 2026-03-18 | 07:54 | SHT-P3 | S01 | After loading | N | 36 | 62.6 | 30680 | 30960 | lb | 01-44352 |   |
| 14 | 2026-03-18 | 08:44 | SHT-P4 | S01 | After loading | N | 35 | 73.56 | 34680 | 34720 | lb | 01-21549 |   |
| 15 | 2026-03-18 | 18:44 | SHT-P4 | S06 | In transit | Y | 33 | 71.49 | 33800 | 15740 | kg | 06-26763 |   |
| 16 | 2026-03-19 | 08:30 | SHT-P3 | S03 | In transit | Y | 28 | 62.24 | 30530 | 30900 | lb | 03-29794 |   |
| 17 | 2026-03-19 | 08:36 | SHT-P4 | S09 | In transit | Y | 16 | 69.34 | 32900 | 15700 | kg | 09-45713 |   |
| 18 | 2026-03-19 | 09:00 | SHT-P3 | S03 | After loading | N | 34 | 66.48 | 32370 | 33160 | lb | 03-41368 |   |
| 19 | 2026-03-19 | 14:07 | SHT-P3 | S04 | In transit | Y | 35 | 67.63 | 32870 | 33140 | lb | 04-97079 | raining |
| 20 | 2026-03-19 | 14:32 | SHT-P3 | S04 | After part unload | N | 36 | 40.43 | 21040 | 20880 | lb | 04-28311 |   |
| 21 | 2026-03-22 | 07:01 | SHT-P5 | S01 | After loading | N | 25 | 63.85 | 31160 | 31680 | lb | 01-15582 |   |
| 22 | 2026-03-22 | 07:28 | SHT-P5 | S01 | After loading | Y | 41 | 65.78 | 32000 | 31680 | lb | 01-51858 |   |
| 23 | 2026-03-22 | 07:33 | SHT-P1 | S01 | After loading | N | 40 | 62.15 | 30320 | 30920 | lb | 01-56160 |   |
| 24 | 2026-03-22 | 07:54 | SHT-P1 | S01 | After loading | Y | 27 | 63.38 | 30850 | 30920 | lb | 01-44315 |   |
| 25 | 2026-03-22 | 11:34 | SHT-P5 | S05 | In transit | Y | 29 | 64.14 | 31290 | 14340 | kg | 05-81029 |   |
| 26 | 2026-03-22 | 12:30 | SHT-P1 | S02 | In transit | Y | 42 | 63.85 | 31060 | 30840 | lb | 02-58276 |   |
| 27 | 2026-03-22 | 18:45 | SHT-P1 | S03 | In transit | Y | 44 | 62.41 | 30440 | 30800 | lb | 03-31606 |   |
| 28 | 2026-03-22 | 19:00 | SHT-P1 | S03 | After loading | N | 37 | 67.26 | 32530 | 32720 | lb | 03-80308 |   |
| 29 | 2026-03-23 | 08:06 | SHT-P5 | S08 | In transit | Y | 25 | 62.05 | 30380 | 14320 | kg | 08-94277 |   |
| 30 | 2026-03-23 | 08:24 | SHT-P1 | S04 | In transit | Y | 26 | 67.93 | 32810 | 32720 | lb | 04-80082 |   |
| 31 | 2026-03-23 | 08:38 | SHT-P5 | S08 | After part unload | N | 16 | 47.88 | 24250 | 11340 | kg | 08-26894 |   |
| 32 | 2026-03-23 | 08:52 | SHT-P1 | S04 | After part unload | N | 29 | 65.99 | 31980 | 31420 | lb | 04-80179 |   |
| 33 | 2026-03-23 | 09:23 | SHT-P1 | S04 | After part unload | Y | 30 | 64 | 31120 | 31420 | lb | 04-12221 |   |
| 34 | 2026-03-31 | 08:01 | SHT-P2 | S02 | After loading | N | 32 | 68.45 | 32780 | 33400 | lb | 02-71716 |   |
| 35 | 2026-03-31 | 09:34 | SHT-P3 | S02 | After loading | N | 32 | 61.38 | 30150 | 30520 | lb | 02-73832 |   |
| 36 | 2026-03-31 | 09:55 | SHT-P3 | S02 | After loading | Y | 24 | 62.07 | 30450 | 30520 | lb | 02-74629 |   |
| 37 | 2026-03-31 | 11:37 | SHT-P2 | S05 | In transit | Y | 36 | 68.83 | 32950 | 15110 | kg | 05-66977 |   |
| 38 | 2026-03-31 | 15:07 | SHT-P3 | S05 | In transit | Y | 40 | 61.43 | 30170 | 13830 | kg | 05-47677 |   |
| 39 | 2026-03-31 | 15:26 | SHT-P3 | S05 | After loading | N | 39 | 66.3 | 32290 | 14910 | kg | 05-65728 |   |
| 40 | 2026-04-01 | 07:31 | SHT-P2 | S07 | In transit | Y | 19 | 66.41 | 31910 | 15080 | kg | 07-64471 |   |
| 41 | 2026-04-01 | 08:00 | SHT-P3 | S06 | In transit | Y | 26 | 64.84 | 31660 | 14880 | kg | 06-33699 |   |
| 42 | 2026-04-01 | 12:06 | SHT-P2 | S09 | In transit | Y | 22 | 66.24 | 31840 | 15060 | kg | 09-83914 |   |
| 43 | 2026-04-01 | 13:58 | SHT-P3 | S07 | In transit | Y | 18 | 64.45 | 31490 | 14860 | kg | 07-28582 |   |
| 44 | 2026-04-01 | 17:10 | SHT-P2 | S10 | In transit | Y | 21 | 65.07 | 31340 | 15020 | kg | 10-96373 |   |
| 45 | 2026-04-01 | 17:35 | SHT-P2 | S10 | After part unload | N | 18 | 45.58 | 23000 | 11100 | kg | 10-65302 |   |
| 46 | 2026-04-02 | 09:30 | SHT-P3 | S09 | In transit | Y | 12 | 63.68 | 31150 | 14830 | kg | 09-17207 |   |
| 47 | 2026-04-02 | 12:54 | SHT-P3 | S10 | In transit | Y | 17 | 63.28 | 30980 | 14800 | kg | 10-81380 |   |
| 48 | 2026-04-02 | 13:21 | SHT-P3 | S10 | After part unload | N | 13 | 35.89 | 19060 | 9240 | kg | 10-30420 |   |
| 49 | 2026-04-05 | 07:08 | SHT-P5 | S02 | After loading | N | 32 | 62.32 | 30500 | 30920 | lb | 02-23765 |   |
| 50 | 2026-04-05 | 08:07 | SHT-P4 | S02 | After loading | N | 26 | 64.84 | 30990 | 31640 | lb | 02-62462 |   |
| 51 | 2026-04-05 | 08:36 | SHT-P4 | S02 | After loading | Y | 35 | 65.97 | 31470 | 31640 | lb | 02-75636 |   |
| 52 | 2026-04-05 | 10:40 | SHT-P5 | S05 | In transit | Y | 29 | 63.18 | 30870 | 14010 | kg | 05-83474 |   |
| 53 | 2026-04-05 | 16:39 | SHT-P4 | S06 | In transit | Y | 29 | 64.13 | 30700 | 14320 | kg | 06-33593 |   |
| 54 | 2026-04-05 | 16:44 | SHT-P5 | S06 | In transit | Y | 29 | 60.63 | 29770 | 13980 | kg | 06-58907 |   |
| 55 | 2026-04-05 | 17:05 | SHT-P4 | S06 | After loading | N | 33 | 64.59 | 30890 | 14620 | kg | 06-30637 |   |
| 56 | 2026-04-06 | 07:31 | SHT-P5 | S07 | In transit | Y | 25 | 60.12 | 29550 | 13980 | kg | 07-86004 |   |
| 57 | 2026-04-06 | 12:47 | SHT-P5 | S09 | In transit | Y | 11 | 58.86 | 29000 | 13950 | kg | 09-24334 |   |
| 58 | 2026-04-06 | 13:42 | SHT-P4 | S09 | In transit | Y | 15 | 32.72 | 17430 | 14600 | kg | 09-33135 | Driver had dump valve open, bags part down |
| 59 | 2026-04-06 | 16:50 | SHT-P5 | S10 | In transit | Y | 22 | 59.11 | 29110 | 13920 | kg | 10-49069 |   |

… (133 more rows in the original file)

**Sheet: Scales**

| Scale | Description | Lat | Long | Elevation, m | Unit | Increment |
|---|---|---|---|---|---|---|
| S01 | Certified truck scale, Pharr, TX | 26.18 | -98.19 | 35 | lb | 20 |
| S02 | Certified truck scale, Laredo, TX | 27.56 | -99.5 | 134 | lb | 20 |
| S03 | Certified truck scale, San Antonio, TX | 29.38 | -98.4 | 205 | lb | 20 |
| S04 | Certified truck scale, Wilmer, TX | 32.6 | -96.68 | 143 | lb | 20 |
| S05 | Báscula pública, Apodaca, NL | 25.78 | -100.19 | 405 | kg | 10 |
| S06 | Báscula pública, Ramos Arizpe, COAH | 25.56 | -100.95 | 1390 | kg | 20 |
| S07 | Báscula pública, San Luis Potosí, SLP | 22.1 | -100.93 | 1864 | kg | 20 |
| S08 | Báscula pública, El Marqués, QRO | 20.58 | -100.28 | 1905 | kg | 20 |
| S09 | Báscula pública, Cuautitlán Izcalli, MEX | 19.65 | -99.22 | 2252 | kg | 10 |
| S10 | Báscula pública, Lerma, MEX | 19.29 | -99.51 | 2575 | kg | 20 |

**Sheet: Trailers**

| Trailer | Type | VIN (masked) | Model year | Slope, lb/psi | Zero, lb | Commissioned | Suspension |
|---|---|---|---|---|---|---|---|
| SHT-P1 | 53 ft dry van | 1S13-…-0417 | 2025 | 430.8 | 3550 | 2026-03-02 | Arroyo Norte AR-230 slider, 2 × 17k axles |
| SHT-P2 | 53 ft dry van | 1S13-…-0422 | 2025 | 427.8 | 3500 | 2026-03-03 | Arroyo Norte AR-230 slider, 2 × 17k axles |
| SHT-P3 | 53 ft reefer | 1S14-…-0098 | 2024 | 435 | 3452 | 2026-03-04 | Arroyo Norte AR-230 slider, 2 × 17k axles |
| SHT-P4 | 53 ft reefer | 1S14-…-0103 | 2024 | 422.3 | 3613 | 2026-03-05 | Arroyo Norte AR-230 slider, 2 × 17k axles |
| SHT-P5 | 48 ft dry van | 1S12-…-0551 | 2025 | 433.1 | 3511 | 2026-03-06 | Arroyo Norte AR-230 slider, 2 × 17k axles |

## Sensor\_line\_capability\_and\_cost\_2026-08.xlsx

[Open the file](inputs/Sensor_line_capability_and_cost_2026-08.xlsx) · Excel workbook, 11 KB

**Sheet: Read first**

- McAllen sensor line: capability and standard cost for new pressure parts
- Bradley Rojas, Sensor Manufacturing Engineering. Released 31 August 2026, cost base FY27. Reviewed P. Schmidt.
- Error figures are 95 % values measured on current production (temperature range –40 to +85 °C), for a die mounted as described. Offset drift figures are in microvolts per volt of bridge supply and do not scale with span.
- Unit cost = (materials + assembly labor + calibration) / final yield + freight. Die cost comes from the foundry quotation.
- One-time costs are on their own sheet. Add only the rows the design needs.

**Sheet: Packages**

| Die mounting and media entry options |   |   |   |   |   |
|---|---|---|---|---|---|
| Code | Description | How the air reaches the die | Cost, \$ each | Offset drift incl. life and thermal hysteresis, µV/V | Line status |
| A | Die on glass pedestal in cup, covered with dimethyl silicone gel | Through the port and the gel, onto the circuit face. Pedestal bore opens to the other side. | 0.14 | 90 | Running, two products (cabin air, seat bladder) |
| B | Die on glass pedestal in cup, covered with fluorosilicone gel | Through the port and the gel, onto the circuit face. Pedestal bore opens to the other side. | 0.46 | 150 | Running, one product (EGR differential) |
| C | Die on bored glass pedestal, soldered to the port | Up the port and the pedestal bore, into the etched cavity. Circuit face sits in the housing volume under a thin gel. | 0.58 | 100 | Qualified 2025, first product starts November |
| D | Oil-filled header with welded stainless diaphragm | Onto the stainless diaphragm, through the oil, onto the circuit face | 5.8 | 60 | Bought-in header, one product (hydraulic) |
|   | Barometric companion die: second absolute die on the same board, reading the housing volume. Adds \$0.71 installed. Its error is ±0.15 psi over temperature and life. LIN and J1939 sets have a spare bridge input for it; ANA and SENT do not. |   |   |   |   |

**Sheet: Electronics**

| Signal conditioning and output sets |   |   |   |   |   |
|---|---|---|---|---|---|
| Die supply and compensation included in each. All sets need at least 12 mV/V bridge span at the calibrated full scale to hold the drift figure, over temperature and die tolerance. Maximum 45 mV/V. |   |   |   |   |   |
| Code | Output | Supply | Processing | Electronic drift, µV/V | Cost, \$ each |
| ANA | 0.5–4.5 V ratiometric | 5 V regulated from the receiver | Fixed-function | 30 | 0.92 |
| SENT | SAE J2716, 3 µs tick | 5 V regulated from the receiver | Fixed-function | 30 | 1.04 |
| LIN | LIN 2.2A, 19.2 kbit/s | 8–18 V direct, 40 V load dump, reverse protected | Embedded 16-bit core, 32 kB flash, our firmware | 30 | 1.71 |
| J1939 | CAN 250 kbit/s, SAE J1939 | 8–18 V direct, 40 V load dump, reverse protected | Separate microcontroller, 128 kB, our firmware | 30 | 3.37 |

**Sheet: Calibration**

| Calibration recipes on chamber CAL-3 |   |   |   |   |
|---|---|---|---|---|
| Residual is a percentage of the calibrated span, over –40 to +85 °C, and applies to the span the part is calibrated over. |   |   |   |   |
| Recipe | Temperatures, °C | Residual, % of calibrated span | Throughput, units per running hour | Note |
| 1T | 25 | 1.6 | 90 |   |
| 2T | –20, 85 | 0.6 | 44 |   |
| 3T | –40, 25, 85 | 0.25 | 26 | Chamber reaches –20 today. Needs the cold stage. |
| Chamber and operator rate, \$/running hour |   | 74 |   |   |
| Hours free for new parts, per year |   | 1900 |   |   |
| Uptime on those hours |   | 0.85 |   |   |
| Reference pressure error, % of calibrated span |   | 0.05 |   |   |

**Sheet: Common cost**

| Materials and labor common to every variant |   |   |
|---|---|---|
| Item | \$ each | Note |
| Glass pedestal and die attach | 0.31 |   |
| Circuit board, passives, solder | 0.88 |   |
| Port and housing, nickel-plated brass, 1/4 NPT | 1.28 |   |
| Connector and overmold, 3-way sealed | 1.22 |   |
| Vent membrane, ePTFE, with cap | 0.34 | Standard in the housing. Adds ±0.05 psi (lag and splash). |
| Seals | 0.22 |   |
| Label and pack | 0.18 |   |
| Assembly labor, minutes | 2.8 |   |
| Labor rate, \$/minute | 0.55 |   |
| Final yield | 0.95 |   |
| Freight, \$ each | 0.3 |   |

**Sheet: One-time cost**

| NRE, tooling and capital |   |   |
|---|---|---|
| Item | \$ | When needed |
| Foundry masks and two engineering lots, TG-150 | 265000 | New gauge die |
| Foundry masks and two engineering lots, TA-150 | 190000 | New absolute die |
| Package A product qualification | 20000 |   |
| Package B product qualification | 35000 |   |
| Package C product qualification | 60000 |   |
| Package D header tooling and weld qualification | 240000 |   |
| Electronics set ANA | 40000 |   |
| Electronics set SENT | 45000 |   |
| Electronics set LIN incl. application firmware | 95000 |   |
| Electronics set J1939 incl. stack and application firmware | 205000 |   |
| Port, housing and overmold tooling | 210000 | Every design |
| Design validation and PPAP, one variant | 185000 | Every design |
| Validation, each further electrical variant | 90000 |   |
| Further calibration range on the same part | 25000 |   |
| Cold stage for CAL-3 | 150000 | Recipe 3T |
| Second calibration chamber | 640000 | Above CAL-3 capacity, 10 months lead |

## TLS-1\_concept\_A\_sketch.png

[Open the file](inputs/TLS-1_concept_A_sketch.png) · picture, 73 KB

Picture, 848 x 626 pixels (73 KB).

## Tessarine\_TQ-26-0819\_quote\_and\_design\_values.pdf

[Open the file](inputs/Tessarine_TQ-26-0819_quote_and_design_values.pdf) · PDF, 90 KB

```
--- page 1 of 2 ---
Tessarine Microfabrication   TQ-26-0819   Confidential to addressee
Page 1
Tessarine Microfabrication: quotation and design values
Quotation TQ-26-0819, 19 August 2026, valid to 31 March 2027. To: Arroyo Norte Ride Systems, Inc., McAllen,
TX, attn. Dakota Weber. From: Ngozi Alexander, Foundry Applications. Device values are extracts from
process design kits TG-150 rev 4.1 and TA-150 rev 3.0.
1 Processes offered
Both are bulk silicon piezoresistive pressure processes on 150 mm (100) SOI wafers with four diffused p-type
resistors on <110> in a full bridge, one at the center of each membrane edge. The membrane is square and
fully clamped.
Figure 1. Section, not to scale.
2 Design values
Parameter
TG-150 gauge
TA-150 absolute
Device layer (membrane) thickness, choose one
15, 20, 25 or 30 µm, each ±1 µm
15 or 20 µm, each ±1 µm
Membrane side as drawn
300 to 900 µm in 10 µm steps
300 to 600 µm in 10 µm
steps
Membrane side as finished
Drawn +10 µm, ±20 µm (deep etch
through 400 µm handle)
Drawn, ±5 µm (cavity
defined before bonding)
Young's modulus / Poisson's ratio for plate work
169 GPa / 0.3 (equivalent isotropic)
Same
Effective piezoresistive coefficient π44 at 25 °C, as
doped
1.00 × 10-9 per Pa
Same
Temperature coefficient of π44
–0.19 % per °C from 25 °C
Same
Net stress at the resistor (longitudinal less
transverse, averaged over its area)
0.66 × peak edge stress
Same
Allowable peak edge stress at rated burst, pressure
on the circuit face
450 MPa
450 MPa
Allowable peak edge stress at rated burst, pressure
in the etched cavity
300 MPa
Not possible
Die side, minimum
Finished membrane + 840 µm
Finished membrane + 620
µm
Dicing street
80 µm
80 µm
Usable wafer diameter
142 mm
142 mm
Probe yield, typical
86 %
91 %

--- page 2 of 2 ---
Tessarine Microfabrication   TQ-26-0819   Confidential to addressee
Page 2
The allowable for cavity-side pressure is lower because that load puts the etched inner corner in tension.
Values come from 1,140 burst tests. Bridge output is half of π44 times the net stress, per volt of supply. The
absolute process measures against its sealed vacuum cavity.
3 Prices
Item
TG-150
TA-150
Wafer, probed, lots of 25
$1,150
$760
Masks and two engineering lots
$265,000
$190,000
Minimum order per release
25 wafers
25 wafers
Lead time, engineering lot
11 weeks
9 weeks
4 Notes
We can build the die you draw within the table above. We do not review package, gel or port choices. Bridge
offset as delivered is within ±8 mV/V and is removed at your calibration.
Other customers run membranes between 14 and 22 times as wide as they are thick for this pressure class.
Please send your membrane side, thickness and loading side with the purchase order so that we can check
them against the kit.
Ngozi Alexander, Foundry Applications, n.alexander@tessarinemicro.com
```
