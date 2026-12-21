# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## July2026\_receipts\_deliveries\_statement.pdf

[Open the file](inputs/July2026_receipts_deliveries_statement.pdf) · PDF, 4 KB

```
Cathedral Reach Marine Fuel LLC
MONTHLY RECEIPTS AND DELIVERIES STATEMENT: JULY 2026
A. Stock by tank
Gallons net @ 60 F
TK-1
TK-2
Dyed ULSD
TK-3 (R99)
Opening stock 06/30, gauged
115,933
124,783
240,716
23,841
Receipts, booked
121,644
10,038
131,682
24,546
Tank transfers in / (out)
(24,118)
24,118
0
0
Deliveries, metered
(118,642)
(83,517)
(202,159)
(26,384)
Book stock
94,817
75,422
170,239
22,003
Closing stock 07/31, gauged
94,653
75,493
170,146
21,945
Gain / (loss)
(164)
71
(93)
(58)
Gain / (loss), % of deliveries
-0.14%
0.09%
-0.05%
-0.22%
B. Receipts
Date
Document
Type
Tank
BOL net
Our gauge net
Diff
Diff %
Booked
07/02
EB-60288
Truck
TK-3
7,448
7,431
(17)
-0.23%
7,448
07/09
SK-L-22705
Barge
TK-1
121,930
121,644
(286)
-0.23%
121,644
07/14
EB-60331
Truck
TK-3
9,702
9,715
13
0.13%
9,702
07/21
SK-R-117260
Truck
TK-2
10,038
10,009
(29)
-0.29%
10,038
07/24
EB-60379
Truck
TK-3
7,396
7,370
(26)
-0.35%
7,396
Total dyed ULSD
131,968
131,653
(315)
-0.24%
131,682
Total R99
24,546
24,516
(30)
-0.12%
24,546
C. Deliveries by customer
Product
Customer
Tickets
Gross gal (after meter factor)
Net gal @ 60 F
Dyed ULSD
Multnomah Channel Towing Co.
9
71,819
71,422
Dyed ULSD
Kelley Point Towboat Co.
6
70,294
69,905
Dyed ULSD
Swan Basin Marine Constr.
4
17,426
17,330
Dyed ULSD
Bybee Dredge & Dock
5
43,744
43,502
Dyed ULSD total
24
203,283
202,159
R99
Rose City River Cruises
8
20,874
20,710
R99
Columbia Slough Launch Svc
3
3,411
3,384
R99
Pier Park Stevedoring
2
2,308
2,290
R99 total
13
26,593
26,384
D. Notes
Barge SK-L-22705 short 286 gal on BOL, 0.23%, inside tolerance. Booked at our gauge.
Transfer T-26-08 TK-1 to TK-2 07/17, booked 24,118 gal at TK-2.
All tanks inside tolerance.
Prepared 08/03/2026, C. Young.   Copies: J. Graham, J. Murray
```

## OP-07\_stock\_measurement\_procedure.docx

[Open the file](inputs/OP-07_stock_measurement_procedure.docx) · Word document, 37 KB

#### Stock measurement: how we figure receipts and deliveries

Cathedral Reach Marine Fuel LLC. Procedure OP-07, rev. 5, January 2026. Owner: Cheyenne Young

##### Units and rounding

- Everything is booked in net US gallons at 60 F.

- Round each calculated volume to the whole gallon, half up. CTSh and VCF to five decimals. Shell temperature to 0.1 F.

##### Tank gauges

- Read total observed volume (TOV) and free water (FW) from the strapping table, straight line between inches.

- Shell temperature = (7 x product temp + ambient) / 8. CTSh = 1 + 0.0000124 x (shell temp - 60).

- Gross observed volume (GOV) = (TOV - FW) x CTSh. No roof correction, none of our tanks has a floating roof or pan. Do not round GOV before the next step.

- Net = GOV x VCF, Table 6B, at tank temperature and API at 60. R99 uses 6B as well. S&W on our products is taken as nil.

##### Receipts

- Gauge before and after every receipt. Received = net after - net before, plus anything metered out of that tank between the two gauges.

- Barges are booked at our shore tank net. Compare with BOL net. Tolerance is 0.50% of BOL. Outside that, we claim the full difference from the supplier in writing.

- Trucks are booked at BOL net. The tank gauge is a check on the load, tolerance 1.00% of BOL.

##### Deliveries

- Dock meters do not temperature compensate and do not carry the meter factor.

- Gross = (register close - register open) x meter factor, rounded. Net = gross x VCF at average meter temperature and API at 60. Delivery pressure is under 50 psi, so CPL is taken as 1.

- Use the factor in force when the ticket was run. A new factor starts with the first ticket after the proving and we do not go back and re-figure earlier tickets.

- Product run through the meter for proving goes back to the tank and is not a delivery.

##### Transfers

- Book both sides at the receiving tank's net.

##### Month end

- Book stock = opening gauged stock + receipts booked + transfers in - transfers out - deliveries.

- Gain or loss = closing gauged stock - book stock, shown in gallons and as a percent of the month's deliveries from that tank. Tolerance is 0.50% per tank.

- Anything outside a tolerance goes in the notes on the statement with the gallons.

## dock\_meter\_tickets\_Aug2026.csv

[Open the file](inputs/dock_meter_tickets_Aug2026.csv) · CSV table, 5 KB

| ticket\_no | date | start | stop | meter | tank | product | customer | vessel\_unit | reg\_open | reg\_close | avg\_meter\_temp\_F | api\_60 | operator | status | remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4401 | 08/01/2026 | 08:10 | 08:55 | M-1 | TK-1 | ULSD-D | Multnomah Channel Towing Co. | Nettie B. | 4618230 | 4626633 | 70.7 | 36.1 | SC | OK |   |
| 4402 | 08/01/2026 | 13:20 | 13:41 | M-2 | TK-3 | R99-D | Rose City River Cruises | Rose Queen | 873415 | 875565 | 72.6 | 49.4 | AR | OK |   |
| 4403 | 08/03/2026 | 09:05 | 10:17 | M-1 | TK-2 | ULSD-D | Kelley Point Towboat Co. | Warrior Rock | 4626633 | 4637824 | 71.5 | 36.3 | SC | OK |   |
| 4404 | 08/04/2026 | 07:20 | 08:14 | M-1 | TK-1 | ULSD-D | Bybee Dredge &amp; Dock | Dredge Bybee | 4637824 | 4647433 | 70.4 | 36.1 | AR | OK |   |
| 4405 | 08/04/2026 | 14:15 | 14:27 | M-2 | TK-3 | R99-D | Columbia Slough Launch Svc | Launch 7 | 875565 | 876802 | 73.1 | 49.5 | SC | OK |   |
| 4406 | 08/05/2026 | 06:55 | 07:17 | M-1 | TK-2 | ULSD-D | Swan Basin Marine Constr. | Little Mac | 4647433 | 4651277 | 72.3 | 36.3 | AR | OK |   |
| 4407 | 08/05/2026 | 15:30 | 16:51 | M-1 | TK-1 | ULSD-D | Kelley Point Towboat Co. | Reeder | 4651277 | 4663918 | 71.2 | 36.1 | SC | OK |   |
| 4408 | 08/06/2026 | 09:35 | 10:16 | M-1 | TK-1 | ULSD-D | Multnomah Channel Towing Co. | Coon Island | 4663918 | 4670213 | 71.5 | 35.8 | SC | OK | TK-1, barge still discharging |
| 4409 | 08/06/2026 | 16:05 | 16:15 | M-2 | TK-3 | R99-D | Pier Park Stevedoring | Yard truck 12 | 876802 | 877780 | 72.9 | 49.5 | SC | OK |   |
| 4410 | 08/07/2026 | 08:25 | 09:20 | M-1 | TK-2 | ULSD-D | Kelley Point Towboat Co. | Warrior Rock | 4670213 | 4680112 | 71.9 | 36.3 | SC | OK |   |
| 4411 | 08/08/2026 | 07:45 | 08:44 | M-1 | TK-1 | ULSD-D | Multnomah Channel Towing Co. | Nettie B. | 4680112 | 4690505 | 72.8 | 35.6 | AR | OK |   |
| 4412 | 08/08/2026 | 12:40 | 13:02 | M-2 | TK-3 | R99-D | Rose City River Cruises | Rose Queen | 877780 | 880095 | 74.2 | 49.5 | AR | OK |   |
| 4413 | 08/10/2026 | 09:50 | 10:23 | M-1 | TK-1 | ULSD-D | Swan Basin Marine Constr. | DB Albina | 4690505 | 4695699 | 73.3 | 35.6 | SC | OK |   |
| 4414 | 08/11/2026 | 07:10 | 07:46 | M-2 | TK-3 | R99-D | Rose City River Cruises | Willamette Belle | 880095 | 883579 | 74.1 | 49.5 | AR | OK |   |
| 4415 | 08/11/2026 | 13:30 | 14:23 | M-1 | TK-1 | ULSD-D | Bybee Dredge &amp; Dock | Dredge Bybee | 4695699 | 4705397 | 72.3 | 35.6 | SC | OK |   |
| 4416 | 08/12/2026 | 11:15 | 12:30 | M-1 | TK-2 | ULSD-D | Kelley Point Towboat Co. | Reeder | 4705397 | 4718497 | 73.4 | 36.2 | SC | OK |   |
| 4417 | 08/13/2026 | 08:00 |   | M-1 | TK-1 | ULSD-D | Multnomah Channel Towing Co. | Coon Island | 4718497 | 4718497 |   | 35.6 | AR | VOID | printer jam, reissued next no. |
| 4418 | 08/13/2026 | 08:00 | 08:51 | M-1 | TK-1 | ULSD-D | Multnomah Channel Towing Co. | Coon Island | 4718497 | 4726392 | 72.4 | 35.6 | AR | OK |   |
| 4419 | 08/14/2026 | 13:40 | 13:53 | M-2 | TK-3 | R99-D | Columbia Slough Launch Svc | Launch 4 | 883579 | 884994 | 75.3 | 49.6 | SC | OK |   |
| 4420 | 08/15/2026 | 09:20 | 09:44 | M-2 | TK-3 | R99-D | Rose City River Cruises | Rose Queen | 884994 | 887253 | 75.7 | 49.6 | AR | OK |   |
| 4421 | 08/15/2026 | 10:30 | 11:29 | M-1 | TK-1 | ULSD-D | Kelley Point Towboat Co. | Warrior Rock | 4726392 | 4737199 | 72.5 | 35.6 | AR | OK |   |
| PROVE | 08/17/2026 | 08:30 | 08:37 | M-1 | TK-1 | ULSD-D | Meter proving | Cert 26-0817 | 4737199 | 4738402 | 71.8 | 35.6 | SC | PROVE | prover runs, all returned to TK-1 |
| 4422 | 08/17/2026 | 14:10 | 14:36 | M-1 | TK-2 | ULSD-D | Swan Basin Marine Constr. | Little Mac | 4738402 | 4742502 | 72.6 | 36.0 | SC | OK |   |
| 4423 | 08/18/2026 | 07:35 | 08:35 | M-1 | TK-2 | ULSD-D | Bybee Dredge &amp; Dock | Dredge Bybee | 4742502 | 4752301 | 73.1 | 36.0 | SC | OK |   |
| 4424 | 08/18/2026 | 13:05 | 13:58 | M-1 | TK-1 | ULSD-D | Multnomah Channel Towing Co. | Nettie B. | 4752301 | 4761395 | 72.5 | 35.6 | AR | OK |   |
| 4425 | 08/19/2026 | 12:20 | 12:30 | M-2 | TK-3 | R99-D | Pier Park Stevedoring | Yard truck 12 | 887253 | 888296 | 75.0 | 49.6 | SC | OK |   |
| 4426 | 08/20/2026 | 15:45 | 16:58 | M-1 | TK-2 | ULSD-D | Kelley Point Towboat Co. | Reeder | 4761395 | 4774303 | 71.8 | 35.9 | SC | OK |   |
| 4427 | 08/21/2026 | 08:15 | 08:48 | M-2 | TK-3 | R99-D | Rose City River Cruises | Willamette Belle | 888296 | 891688 | 75.5 | 49.6 | AR | OK |   |
| 4428 | 08/22/2026 | 07:40 | 08:27 | M-1 | TK-1 | ULSD-D | Multnomah Channel Towing Co. | Coon Island | 4774303 | 4782506 | 71.6 | 35.7 | AR | OK |   |
| 4429 | 08/22/2026 | 12:55 | 13:17 | M-2 | TK-3 | R99-D | Rose City River Cruises | Rose Queen | 891688 | 893977 | 75.7 | 49.6 | AR | OK |   |
| 4430 | 08/24/2026 | 10:20 | 10:49 | M-1 | TK-1 | ULSD-D | Swan Basin Marine Constr. | DB Albina | 4782506 | 4787398 | 72.2 | 35.7 | SC | OK |   |
| 4431 | 08/25/2026 | 07:25 | 08:26 | M-1 | TK-2 | ULSD-D | Bybee Dredge &amp; Dock | Dredge Bybee | 4787398 | 4796890 | 71.8 | 35.9 | SC | OK |   |
| 4432 | 08/25/2026 | 14:00 | 15:12 | M-1 | TK-1 | ULSD-D | Kelley Point Towboat Co. | Warrior Rock | 4796890 | 4808495 | 71.5 | 35.7 | AR | OK |   |
| 4433 | 08/26/2026 | 11:30 | 11:42 | M-2 | TK-3 | R99-D | Columbia Slough Launch Svc | Launch 7 | 893977 | 895308 | 76.3 | 49.6 | SC | OK |   |
| 4434 | 08/27/2026 | 08:05 | 09:05 | M-1 | TK-1 | ULSD-D | Multnomah Channel Towing Co. | Nettie B. | 4808495 | 4817797 | 72.0 | 35.7 | AR | OK |   |
| 4435 | 08/28/2026 | 10:50 | 12:07 | M-1 | TK-2 | ULSD-D | Kelley Point Towboat Co. | Reeder | 4817797 | 4830190 | 73.4 | 35.9 | SC | OK |   |
| 4436 | 08/29/2026 | 08:20 | 08:43 | M-2 | TK-3 | R99-D | Rose City River Cruises | Rose Queen | 895308 | 897685 | 75.5 | 49.6 | AR | OK |   |
| 4437 | 08/29/2026 | 10:15 | 10:56 | M-1 | TK-1 | ULSD-D | Multnomah Channel Towing Co. | Coon Island | 4830190 | 4837781 | 73.0 | 35.7 | AR | OK |   |
| 4438 | 08/31/2026 | 07:15 | 07:45 | M-2 | TK-3 | R99-D | Rose City River Cruises | Willamette Belle | 897685 | 900997 | 76.8 | 49.6 | AR | OK |   |
| 4439 | 08/31/2026 | 09:40 | 10:03 | M-1 | TK-1 | ULSD-D | Swan Basin Marine Constr. | Little Mac | 4837781 | 4841484 | 72.4 | 35.7 | SC | OK |   |
| 4440 | 08/31/2026 | 13:30 | 13:39 | M-2 | TK-3 | R99-D | Pier Park Stevedoring | Yard truck 9 | 900997 | 901883 | 76.7 | 49.6 | SC | OK |   |
| 4441 | 08/31/2026 | 15:10 | 16:08 | M-1 | TK-2 | ULSD-D | Bybee Dredge &amp; Dock | Dredge Bybee | 4841484 | 4850881 | 73.7 | 35.9 | SC | OK |   |

## meter\_proving\_reports\_2026.pdf

[Open the file](inputs/meter_proving_reports_2026.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
LOWER COLUMBIA METER SERVICE
Field calibration and proving, Vancouver, WA
METER PROVING REPORT   26-0311
Customer
Cathedral Reach Marine Fuel LLC, dock
Meter
M-2, 2 in. PD meter, R99 dock header
Date
03/11/2026
Product
R99 renewable diesel, dyed, API 49.5 at 60 F
Avg temp, meter / prover
54.6 F / 54.6 F
Flow rate
105 gal/min
Prover
200 gal open neck volumetric, trailer mounted, S/N LC-200-07
Meter register
Start 767,310, finish 768,514. All product returned to TK-3.
Run
Prover net gal @ 60 F
Meter net gal @ 60 F
Meter factor
1
200.658
200.859
0.9990
2
200.558
200.719
0.9992
3
200.638
200.819
0.9991
4
200.668
200.809
0.9993
5
200.588
200.809
0.9989
Average meter factor
0.9991
Previous meter factor
0.9996
Repeatability, 5 runs
0.04%
Effective
From first ticket after proving, 03/11/2026
Register is not temperature compensated. Factor is not set in the register; apply it on the ticket calculation.
Proved by: Michelle Hudson      Witness: Samir Cox

--- page 2 of 2 ---
LOWER COLUMBIA METER SERVICE
Field calibration and proving, Vancouver, WA
METER PROVING REPORT   26-0817
Customer
Cathedral Reach Marine Fuel LLC, dock
Meter
M-1, 3 in. PD meter, dyed ULSD dock header
Date
08/17/2026
Product
Dyed ULSD, API 35.6 at 60 F
Avg temp, meter / prover
71.8 F / 71.8 F
Flow rate
165 gal/min
Prover
200 gal open neck volumetric, trailer mounted, S/N LC-200-07
Meter register
Start 4,737,199, finish 4,738,402. All product returned to TK-1.
Run
Prover net gal @ 60 F
Meter net gal @ 60 F
Meter factor
1
198.942
198.485
1.0023
2
198.842
198.326
1.0026
3
198.922
198.446
1.0024
4
198.952
198.515
1.0022
5
198.872
198.376
1.0025
Average meter factor
1.0024
Previous meter factor
1.0008 (report 26-0218, 02/18/2026)
Repeatability, 5 runs
0.04%
Effective
From first ticket after proving, 08/17/2026
One wetting run plus five prover runs. Register is not temperature compensated. Factor is not set in the register; apply it on the
ticket calculation.
Proved by: Michelle Hudson      Witness: Samir Cox
```

## receipt\_paperwork\_Aug2026.pdf

[Open the file](inputs/receipt_paperwork_Aug2026.pdf) · PDF, 19 KB

```
--- page 1 of 10 ---
EVERGREEN BASIN RENEWABLES LLC
Rivergate rack, 11920 N Lombard St, Portland, OR 97203
STRAIGHT BILL OF LADING   EB-60417
Load date / time
08/04/2026  09:05
Consignee
Cathedral Reach Marine Fuel LLC, 6635 N Bradford St, Portland, OR 97203
Carrier
Tualatin Tank Lines Inc., truck and trailer
Unit
T-31 / TR-31B
Product
RENEWABLE DIESEL R99, DYED
UN / class
NA1993, Combustible liquid, PG III
Compartment
Gross gal
Truck
3,380
Trailer
4,130
Total gross
7,510
Rack temp F
API @ 60
VCF (6B)
Gross gal
NET GAL @ 60 F
76.4
49.6
0.99053
7,510
7,439
Dropped into TK-3. Hoses drained, compartments sighted empty. Received by: Aisha Rivera 08/04/26
Invoice basis: net gallons at 60 F.

--- page 2 of 10 ---
SKYLINE PETROLEUM SUPPLY CO.
Linnton Terminal, 10480 NW St Helens Rd, Portland, OR 97231
MARINE BILL OF LADING   SK-L-22816
Barge
ALDER BAR 24 (tug Nehalem Star)
Consignee
Cathedral Reach Marine Fuel LLC, 6635 N Bradford St, Portland, OR 97203
Loaded
08/05/2026  19:20 to 22:05
Departed
08/06/2026  05:10
Product
ULTRA LOW SULFUR DIESEL, DYED, 15 ppm max. NA1993, Combustible liquid, PG III
Dye
Solvent Red 164, dyed at load arm
Quantity loaded (terminal meters)
US gallons
Barrels
Gross at observed temp
127,680
3,040.00
Net at 60 F
126,813
3,019.36
Loading temperature
74.6 F
API gravity at 60 F
35.4
VCF, Table 6B
0.99321
Free water / S&W
Nil / Nil
Invoice basis
Bill of lading net gallons, subject to consignee outturn
Shipper: Deborah Miller, Skyline Petroleum Supply      Received on board: Ann McDonald, tankerman
Received in apparent good order. Quantity claims to be made in writing within 30 days of discharge.

--- page 3 of 10 ---
BARGE ULLAGE REPORT: ARRIVAL AND AFTER DISCHARGE
ALDER BAR 24 (tug Nehalem Star)  |  BOL SK-L-22816  |  Cathedral Reach dock, berth 1
Arrival
Tank
Ullage
Gross gal
Temp F
API @ 60
VCF
Net gal @ 60
2P
3'-4 1/4"
33,251
73.3
35.4
0.99382
33,046
2S
3'-4 1/2"
33,126
73.4
35.4
0.99377
32,920
3P
4'-1"
30,329
73.1
35.4
0.99391
30,144
3S
4'-1 1/4"
30,204
73.2
35.4
0.99387
30,019
Total
126,910
126,129
After discharge
All four cargo tanks stripped and inspected. ROB nil. No free water found on paste, arrival or after.
Times
All fast
08/06/2026  06:25
Arrival ullages
06:40 to 07:05
Hose on / start discharge
07:30 / 07:48
Finish discharge / hose off
12:08 / 12:25
Shore tank
TK-1
Arrival net on board: 126,129 gal (3,003.07 bbl). BOL net: 126,813 gal.
Ann McDonald, tankerman      David Smith, for Cathedral Reach

--- page 4 of 10 ---
EVERGREEN BASIN RENEWABLES LLC
Rivergate rack, 11920 N Lombard St, Portland, OR 97203
STRAIGHT BILL OF LADING   EB-60455
Load date / time
08/11/2026  07:55
Consignee
Cathedral Reach Marine Fuel LLC, 6635 N Bradford St, Portland, OR 97203
Carrier
Tualatin Tank Lines Inc., truck and trailer
Unit
T-34 / TR-34B
Product
RENEWABLE DIESEL R99, DYED
UN / class
NA1993, Combustible liquid, PG III
Compartment
Gross gal
Truck
4,120
Trailer
5,700
Total gross
9,820
Rack temp F
API @ 60
VCF (6B)
Gross gal
NET GAL @ 60 F
77.8
49.8
0.98963
9,820
9,718
Dropped into TK-3. Hoses drained, compartments sighted empty. Received by: Samir Cox 08/11/26
Invoice basis: net gallons at 60 F.

--- page 5 of 10 ---
SKYLINE PETROLEUM SUPPLY CO.
Linnton Terminal truck rack, 10480 NW St Helens Rd, Portland, OR 97231
STRAIGHT BILL OF LADING   SK-R-118304
Load date / time
08/12/2026  06:30
Consignee
Cathedral Reach Marine Fuel LLC, 6635 N Bradford St, Portland, OR 97203
Carrier
Tualatin Tank Lines Inc., truck and trailer
Unit
T-37 / TR-37B
Product
ULTRA LOW SULFUR DIESEL, DYED, 15 ppm max
UN / class
NA1993, Combustible liquid, PG III
Compartment
Gross gal
Truck
4,570
Trailer
5,580
Total gross
10,150
Rack temp F
API @ 60
VCF (6B)
Gross gal
NET GAL @ 60 F
78.2
35.8
0.99151
10,150
10,064
Dropped into TK-2. Hoses drained, compartments sighted empty. Received by: Samir Cox 08/12/26
Invoice basis: net gallons at 60 F.

--- page 6 of 10 ---
EVERGREEN BASIN RENEWABLES LLC
Rivergate rack, 11920 N Lombard St, Portland, OR 97203
STRAIGHT BILL OF LADING   EB-60502
Load date / time
08/19/2026  07:40
Consignee
Cathedral Reach Marine Fuel LLC, 6635 N Bradford St, Portland, OR 97203
Carrier
Tualatin Tank Lines Inc., truck and trailer
Unit
T-40 / TR-40B
Product
RENEWABLE DIESEL R99, DYED
UN / class
NA1993, Combustible liquid, PG III
Compartment
Gross gal
Truck
3,140
Trailer
4,340
Total gross
7,480
Rack temp F
API @ 60
VCF (6B)
Gross gal
NET GAL @ 60 F
75.1
49.5
0.99133
7,480
7,415
Dropped into TK-3. Hoses drained, compartments sighted empty. Received by: Aisha Rivera 08/19/26
Invoice basis: net gallons at 60 F.

--- page 7 of 10 ---
SKYLINE PETROLEUM SUPPLY CO.
Linnton Terminal, 10480 NW St Helens Rd, Portland, OR 97231
MARINE BILL OF LADING   SK-L-22871
Barge
ALDER BAR 24 (tug Nehalem Star)
Consignee
Cathedral Reach Marine Fuel LLC, 6635 N Bradford St, Portland, OR 97203
Loaded
08/19/2026  18:45 to 21:15
Departed
08/20/2026  04:50
Product
ULTRA LOW SULFUR DIESEL, DYED, 15 ppm max. NA1993, Combustible liquid, PG III
Dye
Solvent Red 164, dyed at load arm
Quantity loaded (terminal meters)
US gallons
Barrels
Gross at observed temp
110,460
2,630.00
Net at 60 F
109,796
2,614.19
Loading temperature
72.9 F
API gravity at 60 F
35.7
VCF, Table 6B
0.99399
Free water / S&W
Nil / Nil
Invoice basis
Bill of lading net gallons, subject to consignee outturn
Shipper: Deborah Miller, Skyline Petroleum Supply      Received on board: Ann McDonald, tankerman
Received in apparent good order. Quantity claims to be made in writing within 30 days of discharge.

--- page 8 of 10 ---
BARGE ULLAGE REPORT: ARRIVAL AND AFTER DISCHARGE
ALDER BAR 24 (tug Nehalem Star)  |  BOL SK-L-22871  |  Cathedral Reach dock, berth 1
Arrival
Tank
Ullage
Gross gal
Temp F
API @ 60
VCF
Net gal @ 60
2P
4'-10"
28,250
72.3
35.7
0.99427
28,088
2S
4'-9 3/4"
28,359
72.2
35.7
0.99432
28,198
3P
5'-5 1/2"
26,813
72.1
35.7
0.99437
26,662
3S
5'-5 1/4"
26,923
72.1
35.7
0.99437
26,771
Total
110,345
109,719
After discharge
All four cargo tanks stripped and inspected. ROB nil. No free water found on paste, arrival or after.
Times
All fast
08/20/2026  06:05
Arrival ullages
06:20 to 06:45
Hose on / start discharge
07:10 / 07:22
Swung TK-2 to TK-1
09:25
Finish discharge / hose off
11:34 / 11:50
Shore tanks
TK-2, then TK-1
Arrival net on board: 109,719 gal (2,612.36 bbl). BOL net: 109,796 gal.
Ann McDonald, tankerman      David Smith, for Cathedral Reach

--- page 9 of 10 ---
EVERGREEN BASIN RENEWABLES LLC
Rivergate rack, 11920 N Lombard St, Portland, OR 97203
STRAIGHT BILL OF LADING   EB-60538
Load date / time
08/26/2026  07:15
Consignee
Cathedral Reach Marine Fuel LLC, 6635 N Bradford St, Portland, OR 97203
Carrier
Tualatin Tank Lines Inc., truck and trailer
Unit
T-43 / TR-43B
Product
RENEWABLE DIESEL R99, DYED
UN / class
NA1993, Combustible liquid, PG III
Compartment
Gross gal
Truck
4,390
Trailer
5,370
Total gross
9,760
Rack temp F
API @ 60
VCF (6B)
Gross gal
NET GAL @ 60 F
76.9
49.7
0.99020
9,760
9,664
Dropped into TK-3. Hoses drained, compartments sighted empty. Received by: Samir Cox 08/26/26
Invoice basis: net gallons at 60 F.

--- page 10 of 10 ---
SKYLINE PETROLEUM SUPPLY CO.
Linnton Terminal truck rack, 10480 NW St Helens Rd, Portland, OR 97231
STRAIGHT BILL OF LADING   SK-R-118977
Load date / time
08/28/2026  06:15
Consignee
Cathedral Reach Marine Fuel LLC, 6635 N Bradford St, Portland, OR 97203
Carrier
Tualatin Tank Lines Inc., truck and trailer
Unit
T-46 / TR-46B
Product
ULTRA LOW SULFUR DIESEL, DYED, 15 ppm max
UN / class
NA1993, Combustible liquid, PG III
Compartment
Gross gal
Truck
4,230
Trailer
5,850
Total gross
10,080
Rack temp F
API @ 60
VCF (6B)
Gross gal
NET GAL @ 60 F
76.6
36.0
0.99225
10,080
10,002
Dropped into TK-2. Hoses drained, compartments sighted empty. Received by: Samir Cox 08/28/26
Invoice basis: net gallons at 60 F.
```

## tank\_gauge\_log\_Aug2026.xlsx

[Open the file](inputs/tank_gauge_log_Aug2026.xlsx) · Excel workbook, 8 KB

**Sheet: Aug 2026**

| Cathedral Reach Marine Fuel LLC - TANK GAUGE LOG |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| August 2026. Innage gauges off the datum plate, best two of three. Temps are upper/middle/lower average, deg F. API is at 60 F off the tank sample. |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Date | Time | Tank | Purpose | Ref | Product gauge | Water gauge | Avg product temp F | Ambient temp F | API @ 60 | Gauger | Remarks |
| 1 | 2026-07-31 | 24:00 | TK-1 | MO OPEN |   | 10'-2 5/8" | 0'-1" | 70.8 | 67 | 36.1 | DS | same gauge as July close |
| 2 | 2026-07-31 | 24:00 | TK-2 | MO OPEN |   | 14'-5 1/4" | 0'-0 3/4" | 71.4 | 67 | 36.3 | DS | same gauge as July close |
| 3 | 2026-07-31 | 24:00 | TK-3 | MO OPEN |   | 9'-5 1/8" | 0 | 72.3 | 67 | 49.4 | DS | same gauge as July close |
| 4 | 2026-08-03 | 06:30 | TK-1 | WEEKLY |   | 9'-3 7/8" | 0'-1" | 71 | 62 | 36.1 | DS |   |
| 5 | 2026-08-03 | 06:30 | TK-2 | WEEKLY |   | 14'-5 1/4" | 0'-0 3/4" | 71.4 | 62 | 36.3 | DS |   |
| 6 | 2026-08-03 | 06:30 | TK-3 | WEEKLY |   | 8'-6 1/8" | 0 | 72.5 | 62 | 49.4 | DS |   |
| 7 | 2026-08-04 | 10:40 | TK-3 | RCPT OPEN | EB-60417 | 8'-6 1/8" | 0 | 72.5 | 76 | 49.4 | AR |   |
| 8 | 2026-08-04 | 12:05 | TK-3 | RCPT CLOSE | EB-60417 | 11'-8 3/8" | 0 | 73.6 | 83 | 49.5 | AR |   |
| 9 | 2026-08-06 | 07:15 | TK-1 | RCPT OPEN | SK-L-22816 | 6'-11 1/2" | 0'-1" | 71 | 63 | 36.1 | DS | dock line full |
| 10 | 2026-08-06 | 13:10 | TK-1 | RCPT CLOSE | SK-L-22816 | 19'-9 3/8" | 0'-1 1/4" | 72.3 | 81 | 35.6 | DS | dock line full. TK-1 was on M-1 for tkt 4408 during discharge |
| 11 | 2026-08-10 | 06:30 | TK-1 | WEEKLY |   | 18'-8 1/8" | 0'-1 1/4" | 72.5 | 62 | 35.6 | AR |   |
| 12 | 2026-08-10 | 06:30 | TK-2 | WEEKLY |   | 9'-8 5/8" | 0'-0 3/4" | 71.6 | 62 | 36.3 | AR |   |
| 13 | 2026-08-10 | 06:30 | TK-3 | WEEKLY |   | 9'-9 1/4" | 0 | 73.5 | 62 | 49.5 | AR |   |
| 14 | 2026-08-11 | 09:30 | TK-3 | RCPT OPEN | EB-60455 | 8'-3 1/2" | 0 | 73.6 | 73 | 49.5 | SC |   |
| 15 | 2026-08-11 | 10:55 | TK-3 | RCPT CLOSE | EB-60455 | 12'-5 1/2" | 0 | 75 | 76 | 49.6 | SC |   |
| 16 | 2026-08-12 | 08:05 | TK-2 | RCPT OPEN | SK-R-118304 | 9'-8 5/8" | 0'-0 3/4" | 71.8 | 64 | 36.3 | SC |   |
| 17 | 2026-08-12 | 09:40 | TK-2 | RCPT CLOSE | SK-R-118304 | 11'-7 5/8" | 0'-0 3/4" | 72.9 | 67 | 36.2 | SC |   |
| 18 | 2026-08-14 | 07:00 | TK-1 | XFER OPEN | T-26-09 | 16'-3" | 0'-1 1/4" | 72.3 | 63 | 35.6 | SC | to TK-2 |
| 19 | 2026-08-14 | 07:10 | TK-2 | XFER OPEN | T-26-09 | 9'-1 7/8" | 0'-0 3/4" | 72.8 | 63 | 36.2 | SC | from TK-1 |
| 20 | 2026-08-14 | 10:45 | TK-1 | XFER CLOSE | T-26-09 | 13'-3 3/4" | 0'-1 1/4" | 72.3 | 72 | 35.6 | SC |   |
| 21 | 2026-08-14 | 10:55 | TK-2 | XFER CLOSE | T-26-09 | 14'-4 3/8" | 0'-0 3/4" | 72.6 | 72 | 36 | SC |   |
| 22 | 2026-08-17 | 06:30 | TK-1 | WEEKLY |   | 12'-2" | 0'-1 1/4" | 72.3 | 62 | 35.6 | DS |   |
| 23 | 2026-08-17 | 06:30 | TK-2 | WEEKLY |   | 14'-4 3/8" | 0'-0 3/4" | 72.8 | 62 | 36 | DS |   |
| 24 | 2026-08-17 | 06:30 | TK-3 | WEEKLY |   | 10'-10 7/8" | 0 | 75.3 | 62 | 49.6 | DS |   |
| 25 | 2026-08-19 | 09:15 | TK-3 | RCPT OPEN | EB-60502 | 10'-10 7/8" | 0 | 75.3 | 67 | 49.6 | AR |   |
| 26 | 2026-08-19 | 10:35 | TK-3 | RCPT CLOSE | EB-60502 | 14'-0 7/8" | 0 | 75.2 | 70 | 49.6 | AR |   |
| 27 | 2026-08-20 | 06:50 | TK-2 | RCPT OPEN | SK-L-22871 | 11'-8 3/4" | 0'-0 3/4" | 72.6 | 61 | 36 | DS | dock line full |
| 28 | 2026-08-20 | 07:00 | TK-1 | RCPT OPEN | SK-L-22871 | 11'-2 3/8" | 0'-1 1/4" | 72.3 | 63 | 35.6 | DS | dock line full |
| 29 | 2026-08-20 | 12:30 | TK-2 | RCPT CLOSE | SK-L-22871 | 22'-0 5/8" | 0'-0 3/4" | 72.3 | 79 | 35.9 | DS | swung to TK-1 at 0925 |
| 30 | 2026-08-20 | 12:40 | TK-1 | RCPT CLOSE | SK-L-22871 | 17'-1 1/4" | 0'-1 1/4" | 72.2 | 79 | 35.7 | DS | dock line full |
| 31 | 2026-08-24 | 06:30 | TK-1 | WEEKLY |   | 16'-1 7/8" | 0'-0 1/4" | 72 | 62 | 35.7 | DS | drew bottom water to slop before gauging, no product |
| 32 | 2026-08-24 | 06:30 | TK-2 | WEEKLY |   | 19'-7 1/4" | 0'-0 3/4" | 72.2 | 62 | 35.9 | DS |   |
| 33 | 2026-08-24 | 06:30 | TK-3 | WEEKLY |   | 11'-2 1/2" | 0 | 75.4 | 62 | 49.6 | DS |   |
| 34 | 2026-08-26 | 08:50 | TK-3 | RCPT OPEN | EB-60538 | 11'-2 5/8" | 0 | 75.5 | 64 | 49.6 | SC |   |
| 35 | 2026-08-26 | 10:15 | TK-3 | RCPT CLOSE | EB-60538 | 15'-4 1/4" | 0 | 75.9 | 70 | 49.6 | SC |   |
| 36 | 2026-08-28 | 07:50 | TK-2 | RCPT OPEN | SK-R-118977 | 17'-9 5/8" | 0'-0 3/4" | 72.3 | 63 | 35.9 | SC |   |
| 37 | 2026-08-28 | 09:20 | TK-2 | RCPT CLOSE | SK-R-118977 | 19'-8 1/2" | 0'-0 3/4" | 72.8 | 69 | 35.9 | SC |   |
| 38 | 2026-08-31 | 18:00 | TK-1 | MO CLOSE |   | 12'-2 1/2" | 0'-0 1/4" | 72.3 | 79 | 35.7 | DS |   |
| 39 | 2026-08-31 | 18:00 | TK-2 | MO CLOSE |   | 15'-7" | 0'-0 3/4" | 73.2 | 79 | 35.9 | DS |   |
| 40 | 2026-08-31 | 18:00 | TK-3 | MO CLOSE |   | 12'-0" | 0 | 76 | 79 | 49.6 | DS |   |

## tank\_strapping\_and\_VCF\_tables.xlsx

[Open the file](inputs/tank_strapping_and_VCF_tables.xlsx) · Excel workbook, 82 KB

**Sheet: TK-1 strapping**

| Cathedral Reach Marine Fuel LLC - TK-1 (Dyed ULSD) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Strapped | 05/14/2019, report SC-1907-1 |   |   |   |   |   |   |   |   |   |   |   |
| Nominal size | 40'-0" dia x 30'-0" shell, fixed cone roof, bare carbon steel, no floating pan |   |   |   |   |   |   |   |   |   |   |   |
| Reference gauge height | 31'-4 5/8" |   |   |   |   |   |   |   |   |   |   |   |
| Safe fill | 27'-6" |   |   |   |   |   |   |   |   |   |   |   |
| Basis | US gallons, shell at 60 F, adjusted for liquid head. Innage from datum plate. Straight line between inches. |   |   |   |   |   |   |   |   |   |   |   |
| Feet | 0 in | 1 in | 2 in | 3 in | 4 in | 5 in | 6 in | 7 in | 8 in | 9 in | 10 in | 11 in |
| 0 | 212 | 904 | 1613 | 2341 | 3087 | 3851 | 4632 | 5416 | 6200 | 6984 | 7768 | 8552 |
| 1 | 9335 | 10119 | 10903 | 11686 | 12469 | 13252 | 14035 | 14818 | 15601 | 16384 | 17167 | 17949 |
| 2 | 18732 | 19515 | 20298 | 21081 | 21864 | 22647 | 23430 | 24213 | 24996 | 25779 | 26562 | 27345 |
| 3 | 28128 | 28910 | 29693 | 30476 | 31259 | 32042 | 32825 | 33608 | 34391 | 35174 | 35957 | 36740 |
| 4 | 37523 | 38306 | 39089 | 39871 | 40654 | 41437 | 42220 | 43003 | 43786 | 44569 | 45352 | 46135 |
| 5 | 46919 | 47703 | 48486 | 49270 | 50054 | 50838 | 51622 | 52406 | 53189 | 53973 | 54757 | 55541 |
| 6 | 56325 | 57109 | 57893 | 58677 | 59461 | 60246 | 61030 | 61814 | 62598 | 63382 | 64166 | 64951 |
| 7 | 65735 | 66519 | 67303 | 68087 | 68872 | 69656 | 70440 | 71224 | 72008 | 72792 | 73577 | 74361 |
| 8 | 75145 | 75929 | 76713 | 77498 | 78282 | 79066 | 79850 | 80634 | 81418 | 82203 | 82987 | 83771 |
| 9 | 84555 | 85339 | 86124 | 86908 | 87692 | 88476 | 89260 | 90044 | 90829 | 91613 | 92397 | 93181 |
| 10 | 93965 | 94750 | 95534 | 96318 | 97102 | 97886 | 98670 | 99455 | 100239 | 101023 | 101807 | 102591 |
| 11 | 103376 | 104160 | 104944 | 105728 | 106512 | 107296 | 108081 | 108865 | 109649 | 110433 | 111217 | 112001 |
| 12 | 112786 | 113569 | 114353 | 115137 | 115921 | 116704 | 117488 | 118272 | 119055 | 119839 | 120623 | 121406 |
| 13 | 122190 | 122974 | 123758 | 124541 | 125325 | 126109 | 126892 | 127676 | 128460 | 129244 | 130027 | 130811 |
| 14 | 131595 | 132378 | 133162 | 133946 | 134730 | 135513 | 136297 | 137081 | 137864 | 138648 | 139432 | 140216 |
| 15 | 140999 | 141783 | 142567 | 143350 | 144134 | 144918 | 145702 | 146485 | 147269 | 148053 | 148836 | 149620 |
| 16 | 150404 | 151187 | 151971 | 152755 | 153539 | 154322 | 155106 | 155890 | 156673 | 157457 | 158241 | 159025 |
| 17 | 159808 | 160592 | 161376 | 162159 | 162943 | 163727 | 164511 | 165294 | 166078 | 166862 | 167645 | 168429 |
| 18 | 169213 | 169996 | 170779 | 171563 | 172346 | 173129 | 173913 | 174696 | 175479 | 176262 | 177046 | 177829 |
| 19 | 178612 | 179395 | 180179 | 180962 | 181745 | 182529 | 183312 | 184095 | 184878 | 185662 | 186445 | 187228 |
| 20 | 188012 | 188795 | 189578 | 190361 | 191145 | 191928 | 192711 | 193495 | 194278 | 195061 | 195844 | 196628 |
| 21 | 197411 | 198194 | 198977 | 199761 | 200544 | 201327 | 202111 | 202894 | 203677 | 204460 | 205244 | 206027 |
| 22 | 206810 | 207594 | 208377 | 209160 | 209943 | 210727 | 211510 | 212293 | 213077 | 213860 | 214643 | 215426 |
| 23 | 216210 | 216993 | 217776 | 218559 | 219343 | 220126 | 220909 | 221693 | 222476 | 223259 | 224042 | 224826 |
| 24 | 225609 | 226392 | 227175 | 227958 | 228741 | 229524 | 230307 | 231090 | 231873 | 232656 | 233439 | 234222 |
| 25 | 235005 | 235788 | 236571 | 237354 | 238137 | 238920 | 239703 | 240486 | 241269 | 242052 | 242835 | 243618 |
| 26 | 244401 | 245184 | 245967 | 246750 | 247533 | 248316 | 249099 | 249882 | 250665 | 251448 | 252231 | 253014 |
| 27 | 253797 | 254580 | 255363 | 256146 | 256929 | 257712 | 258495 | 259278 | 260061 | 260844 | 261627 | 262410 |
| 28 | 263193 | 263976 | 264759 | 265542 | 266325 | 267108 | 267891 | 268674 | 269457 | 270240 | 271023 | 271806 |
| 29 | 272589 | 273372 | 274155 | 274938 | 275721 | 276504 | 277287 | 278070 | 278853 | 279636 | 280419 | 281202 |
| 30 | 281985 |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: TK-2 strapping**

| Cathedral Reach Marine Fuel LLC - TK-2 (Dyed ULSD) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Strapped | 05/15/2019, report SC-1907-2 |   |   |   |   |   |   |   |   |   |   |   |
| Nominal size | 30'-0" dia x 30'-0" shell, fixed cone roof, bare carbon steel, no floating pan |   |   |   |   |   |   |   |   |   |   |   |
| Reference gauge height | 31'-2 1/4" |   |   |   |   |   |   |   |   |   |   |   |
| Safe fill | 27'-6" |   |   |   |   |   |   |   |   |   |   |   |
| Basis | US gallons, shell at 60 F, adjusted for liquid head. Innage from datum plate. Straight line between inches. |   |   |   |   |   |   |   |   |   |   |   |
| Feet | 0 in | 1 in | 2 in | 3 in | 4 in | 5 in | 6 in | 7 in | 8 in | 9 in | 10 in | 11 in |
| 0 | 96 | 485 | 884 | 1294 | 1713 | 2143 | 2583 | 3023 | 3464 | 3905 | 4346 | 4787 |
| 1 | 5227 | 5668 | 6109 | 6549 | 6989 | 7429 | 7869 | 8309 | 8749 | 9188 | 9628 | 10068 |
| 2 | 10508 | 10948 | 11388 | 11828 | 12268 | 12708 | 13148 | 13588 | 14028 | 14467 | 14907 | 15347 |
| 3 | 15787 | 16227 | 16667 | 17107 | 17547 | 17987 | 18427 | 18867 | 19307 | 19746 | 20186 | 20626 |
| 4 | 21066 | 21506 | 21946 | 22386 | 22826 | 23266 | 23706 | 24146 | 24585 | 25025 | 25465 | 25905 |
| 5 | 26346 | 26787 | 27228 | 27668 | 28109 | 28550 | 28991 | 29432 | 29873 | 30313 | 30754 | 31195 |
| 6 | 31636 | 32077 | 32518 | 32959 | 33400 | 33841 | 34282 | 34723 | 35164 | 35604 | 36045 | 36486 |
| 7 | 36927 | 37368 | 37809 | 38250 | 38691 | 39132 | 39573 | 40014 | 40455 | 40896 | 41337 | 41778 |
| 8 | 42219 | 42660 | 43101 | 43542 | 43983 | 44424 | 44865 | 45306 | 45747 | 46188 | 46629 | 47070 |
| 9 | 47510 | 47951 | 48392 | 48833 | 49274 | 49715 | 50156 | 50597 | 51038 | 51479 | 51920 | 52361 |
| 10 | 52802 | 53243 | 53684 | 54125 | 54566 | 55007 | 55448 | 55889 | 56330 | 56771 | 57212 | 57653 |
| 11 | 58094 | 58535 | 58975 | 59416 | 59857 | 60298 | 60739 | 61180 | 61621 | 62062 | 62503 | 62944 |
| 12 | 63385 | 63826 | 64266 | 64707 | 65148 | 65589 | 66029 | 66470 | 66911 | 67351 | 67792 | 68233 |
| 13 | 68673 | 69114 | 69555 | 69996 | 70436 | 70877 | 71318 | 71758 | 72199 | 72640 | 73080 | 73521 |
| 14 | 73962 | 74403 | 74843 | 75284 | 75725 | 76165 | 76606 | 77047 | 77487 | 77928 | 78369 | 78810 |
| 15 | 79250 | 79691 | 80132 | 80572 | 81013 | 81454 | 81894 | 82335 | 82776 | 83216 | 83657 | 84098 |
| 16 | 84539 | 84979 | 85420 | 85861 | 86301 | 86742 | 87183 | 87623 | 88064 | 88505 | 88946 | 89386 |
| 17 | 89827 | 90268 | 90708 | 91149 | 91590 | 92030 | 92471 | 92912 | 93353 | 93793 | 94234 | 94675 |
| 18 | 95115 | 95556 | 95996 | 96437 | 96877 | 97318 | 97758 | 98199 | 98639 | 99080 | 99520 | 99960 |
| 19 | 100401 | 100841 | 101282 | 101722 | 102163 | 102603 | 103044 | 103484 | 103925 | 104365 | 104806 | 105246 |
| 20 | 105686 | 106127 | 106567 | 107008 | 107448 | 107889 | 108329 | 108770 | 109210 | 109651 | 110091 | 110532 |
| 21 | 110972 | 111412 | 111853 | 112293 | 112734 | 113174 | 113615 | 114055 | 114496 | 114936 | 115377 | 115817 |
| 22 | 116258 | 116698 | 117138 | 117579 | 118019 | 118460 | 118900 | 119341 | 119781 | 120222 | 120662 | 121103 |
| 23 | 121543 | 121984 | 122424 | 122864 | 123305 | 123745 | 124186 | 124626 | 125067 | 125507 | 125948 | 126388 |
| 24 | 126829 | 127269 | 127709 | 128150 | 128590 | 129030 | 129471 | 129911 | 130351 | 130792 | 131232 | 131672 |
| 25 | 132113 | 132553 | 132993 | 133434 | 133874 | 134315 | 134755 | 135195 | 135636 | 136076 | 136516 | 136957 |
| 26 | 137397 | 137837 | 138278 | 138718 | 139158 | 139599 | 140039 | 140479 | 140920 | 141360 | 141800 | 142241 |
| 27 | 142681 | 143121 | 143562 | 144002 | 144442 | 144883 | 145323 | 145763 | 146204 | 146644 | 147085 | 147525 |
| 28 | 147965 | 148406 | 148846 | 149286 | 149727 | 150167 | 150607 | 151048 | 151488 | 151928 | 152369 | 152809 |
| 29 | 153249 | 153690 | 154130 | 154570 | 155011 | 155451 | 155891 | 156332 | 156772 | 157212 | 157653 | 158093 |
| 30 | 158534 |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: TK-3 strapping**

| Cathedral Reach Marine Fuel LLC - TK-3 (R99 dyed) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Strapped | 06/02/2021, report SC-2112-1 |   |   |   |   |   |   |   |   |   |   |   |
| Nominal size | 20'-0" dia x 24'-0" shell, fixed cone roof, bare carbon steel, no floating pan |   |   |   |   |   |   |   |   |   |   |   |
| Reference gauge height | 25'-3 1/2" |   |   |   |   |   |   |   |   |   |   |   |
| Safe fill | 22'-0" |   |   |   |   |   |   |   |   |   |   |   |
| Basis | US gallons, shell at 60 F, adjusted for liquid head. Innage from datum plate. Straight line between inches. |   |   |   |   |   |   |   |   |   |   |   |
| Feet | 0 in | 1 in | 2 in | 3 in | 4 in | 5 in | 6 in | 7 in | 8 in | 9 in | 10 in | 11 in |
| 0 | 41 | 214 | 391 | 573 | 760 | 951 | 1146 | 1342 | 1538 | 1734 | 1930 | 2126 |
| 1 | 2322 | 2518 | 2713 | 2908 | 3104 | 3299 | 3494 | 3689 | 3884 | 4079 | 4274 | 4469 |
| 2 | 4664 | 4859 | 5054 | 5249 | 5444 | 5639 | 5834 | 6029 | 6224 | 6419 | 6614 | 6809 |
| 3 | 7004 | 7199 | 7394 | 7589 | 7784 | 7979 | 8174 | 8369 | 8564 | 8759 | 8954 | 9149 |
| 4 | 9344 | 9539 | 9734 | 9929 | 10124 | 10319 | 10514 | 10709 | 10904 | 11099 | 11294 | 11489 |
| 5 | 11685 | 11881 | 12077 | 12273 | 12469 | 12665 | 12861 | 13057 | 13253 | 13448 | 13644 | 13840 |
| 6 | 14036 | 14232 | 14428 | 14624 | 14820 | 15016 | 15212 | 15408 | 15604 | 15800 | 15996 | 16192 |
| 7 | 16388 | 16584 | 16780 | 16976 | 17172 | 17368 | 17564 | 17760 | 17956 | 18152 | 18348 | 18544 |
| 8 | 18740 | 18936 | 19132 | 19328 | 19524 | 19720 | 19916 | 20112 | 20308 | 20504 | 20700 | 20896 |
| 9 | 21092 | 21288 | 21484 | 21680 | 21876 | 22072 | 22268 | 22464 | 22660 | 22856 | 23052 | 23248 |
| 10 | 23444 | 23640 | 23836 | 24032 | 24228 | 24424 | 24620 | 24816 | 25012 | 25208 | 25404 | 25600 |
| 11 | 25796 | 25992 | 26188 | 26384 | 26580 | 26776 | 26972 | 27168 | 27364 | 27560 | 27756 | 27952 |
| 12 | 28148 | 28344 | 28540 | 28735 | 28931 | 29127 | 29323 | 29519 | 29714 | 29910 | 30106 | 30302 |
| 13 | 30498 | 30693 | 30889 | 31085 | 31281 | 31477 | 31672 | 31868 | 32064 | 32260 | 32456 | 32651 |
| 14 | 32847 | 33043 | 33239 | 33435 | 33630 | 33826 | 34022 | 34218 | 34414 | 34609 | 34805 | 35001 |
| 15 | 35197 | 35393 | 35588 | 35784 | 35980 | 36176 | 36372 | 36567 | 36763 | 36959 | 37155 | 37351 |
| 16 | 37546 | 37742 | 37938 | 38134 | 38330 | 38525 | 38721 | 38917 | 39113 | 39309 | 39504 | 39700 |
| 17 | 39896 | 40092 | 40288 | 40483 | 40679 | 40875 | 41071 | 41267 | 41462 | 41658 | 41854 | 42050 |
| 18 | 42246 | 42441 | 42637 | 42833 | 43029 | 43224 | 43420 | 43616 | 43812 | 44007 | 44203 | 44399 |
| 19 | 44595 | 44790 | 44986 | 45182 | 45378 | 45573 | 45769 | 45965 | 46161 | 46357 | 46552 | 46748 |
| 20 | 46944 | 47140 | 47335 | 47531 | 47727 | 47923 | 48118 | 48314 | 48510 | 48706 | 48901 | 49097 |
| 21 | 49293 | 49489 | 49684 | 49880 | 50076 | 50272 | 50468 | 50663 | 50859 | 51055 | 51251 | 51446 |
| 22 | 51642 | 51838 | 52034 | 52229 | 52425 | 52621 | 52817 | 53012 | 53208 | 53404 | 53600 | 53795 |
| 23 | 53991 | 54187 | 54383 | 54579 | 54774 | 54970 | 55166 | 55362 | 55557 | 55753 | 55949 | 56145 |
| 24 | 56340 |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: VCF ULSD**

| Volume correction factor to 60 F (CTL) - Dyed ULSD |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| API MPMS Ch. 11.1, Table 6B, refined products. Across: API gravity at 60 F. Down: observed temperature, deg F. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Temp F | 34 | 34.1 | 34.2 | 34.3 | 34.4 | 34.5 | 34.6 | 34.7 | 34.8 | 34.9 | 35 | 35.1 | 35.2 | 35.3 | 35.4 |
| 60 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 60.1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 60.2 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 |
| 60.3 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 |
| 60.4 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 |
| 60.5 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 |
| 60.6 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 |
| 60.7 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 |
| 60.8 | 0.9996 | 0.9996 | 0.9996 | 0.9996 | 0.9996 | 0.9996 | 0.9996 | 0.9996 | 0.9996 | 0.9996 | 0.9996 | 0.9996 | 0.9996 | 0.9996 | 0.9996 |
| 60.9 | 0.9996 | 0.9996 | 0.9996 | 0.9996 | 0.9996 | 0.9996 | 0.9996 | 0.9996 | 0.9996 | 0.9996 | 0.9996 | 0.9996 | 0.9996 | 0.9996 | 0.9996 |
| 61 | 0.9995 | 0.9995 | 0.9995 | 0.9995 | 0.9995 | 0.9995 | 0.9995 | 0.9995 | 0.9995 | 0.9995 | 0.9995 | 0.9995 | 0.9995 | 0.9995 | 0.9995 |
| 61.1 | 0.9995 | 0.9995 | 0.9995 | 0.9995 | 0.9995 | 0.9995 | 0.9995 | 0.9995 | 0.9995 | 0.9995 | 0.9995 | 0.9995 | 0.9995 | 0.9995 | 0.9995 |
| 61.2 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 |
| 61.3 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 |
| 61.4 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 |
| 61.5 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 |
| 61.6 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 |
| 61.7 | 0.9992 | 0.9992 | 0.9992 | 0.9992 | 0.9992 | 0.9992 | 0.9992 | 0.9992 | 0.9992 | 0.9992 | 0.9992 | 0.9992 | 0.9992 | 0.9992 | 0.9992 |
| 61.8 | 0.9992 | 0.9992 | 0.9992 | 0.9992 | 0.9992 | 0.9992 | 0.9992 | 0.9992 | 0.9992 | 0.9992 | 0.9992 | 0.9992 | 0.9992 | 0.9992 | 0.9992 |
| 61.9 | 0.9991 | 0.9991 | 0.9991 | 0.9991 | 0.9991 | 0.9991 | 0.9991 | 0.9991 | 0.9991 | 0.9991 | 0.9991 | 0.9991 | 0.9991 | 0.9991 | 0.9991 |
| 62 | 0.9991 | 0.9991 | 0.9991 | 0.9991 | 0.9991 | 0.9991 | 0.9991 | 0.9991 | 0.9991 | 0.9991 | 0.9991 | 0.9991 | 0.9991 | 0.9991 | 0.9991 |
| 62.1 | 0.999 | 0.999 | 0.999 | 0.999 | 0.999 | 0.999 | 0.999 | 0.999 | 0.999 | 0.999 | 0.999 | 0.999 | 0.999 | 0.999 | 0.999 |
| 62.2 | 0.999 | 0.999 | 0.999 | 0.999 | 0.999 | 0.999 | 0.999 | 0.999 | 0.999 | 0.999 | 0.999 | 0.999 | 0.999 | 0.999 | 0.999 |
| 62.3 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 |
| 62.4 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 |
| 62.5 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9988 | 0.9988 | 0.9988 | 0.9988 | 0.9988 | 0.9988 |
| 62.6 | 0.9988 | 0.9988 | 0.9988 | 0.9988 | 0.9988 | 0.9988 | 0.9988 | 0.9988 | 0.9988 | 0.9988 | 0.9988 | 0.9988 | 0.9988 | 0.9988 | 0.9988 |
| 62.7 | 0.9988 | 0.9988 | 0.9988 | 0.9988 | 0.9988 | 0.9988 | 0.9988 | 0.9988 | 0.9988 | 0.9988 | 0.9988 | 0.9988 | 0.9988 | 0.9988 | 0.9988 |
| 62.8 | 0.9987 | 0.9987 | 0.9987 | 0.9987 | 0.9987 | 0.9987 | 0.9987 | 0.9987 | 0.9987 | 0.9987 | 0.9987 | 0.9987 | 0.9987 | 0.9987 | 0.9987 |
| 62.9 | 0.9987 | 0.9987 | 0.9987 | 0.9987 | 0.9987 | 0.9987 | 0.9987 | 0.9987 | 0.9987 | 0.9987 | 0.9987 | 0.9987 | 0.9987 | 0.9987 | 0.9987 |
| 63 | 0.9986 | 0.9986 | 0.9986 | 0.9986 | 0.9986 | 0.9986 | 0.9986 | 0.9986 | 0.9986 | 0.9986 | 0.9986 | 0.9986 | 0.9986 | 0.9986 | 0.9986 |
| 63.1 | 0.9986 | 0.9986 | 0.9986 | 0.9986 | 0.9986 | 0.9986 | 0.9986 | 0.9986 | 0.9986 | 0.9986 | 0.9986 | 0.9986 | 0.9986 | 0.9986 | 0.9986 |
| 63.2 | 0.9985 | 0.9985 | 0.9985 | 0.9985 | 0.9985 | 0.9985 | 0.9985 | 0.9985 | 0.9985 | 0.9985 | 0.9985 | 0.9985 | 0.9985 | 0.9985 | 0.9985 |
| 63.3 | 0.9985 | 0.9985 | 0.9985 | 0.9985 | 0.9985 | 0.9985 | 0.9985 | 0.9985 | 0.9985 | 0.9985 | 0.9985 | 0.9985 | 0.9985 | 0.9985 | 0.9985 |
| 63.4 | 0.9984 | 0.9984 | 0.9984 | 0.9984 | 0.9984 | 0.9984 | 0.9984 | 0.9984 | 0.9984 | 0.9984 | 0.9984 | 0.9984 | 0.9984 | 0.9984 | 0.9984 |
| 63.5 | 0.9984 | 0.9984 | 0.9984 | 0.9984 | 0.9984 | 0.9984 | 0.9984 | 0.9984 | 0.9984 | 0.9984 | 0.9984 | 0.9984 | 0.9984 | 0.9984 | 0.9984 |
| 63.6 | 0.9983 | 0.9983 | 0.9983 | 0.9983 | 0.9983 | 0.9983 | 0.9983 | 0.9983 | 0.9983 | 0.9983 | 0.9983 | 0.9983 | 0.9983 | 0.9983 | 0.9983 |
| 63.7 | 0.9983 | 0.9983 | 0.9983 | 0.9983 | 0.9983 | 0.9983 | 0.9983 | 0.9983 | 0.9983 | 0.9983 | 0.9983 | 0.9983 | 0.9983 | 0.9983 | 0.9983 |
| 63.8 | 0.9983 | 0.9982 | 0.9982 | 0.9982 | 0.9982 | 0.9982 | 0.9982 | 0.9982 | 0.9982 | 0.9982 | 0.9982 | 0.9982 | 0.9982 | 0.9982 | 0.9982 |
| 63.9 | 0.9982 | 0.9982 | 0.9982 | 0.9982 | 0.9982 | 0.9982 | 0.9982 | 0.9982 | 0.9982 | 0.9982 | 0.9982 | 0.9982 | 0.9982 | 0.9982 | 0.9982 |
| 64 | 0.9982 | 0.9982 | 0.9982 | 0.9982 | 0.9982 | 0.9982 | 0.9982 | 0.9981 | 0.9981 | 0.9981 | 0.9981 | 0.9981 | 0.9981 | 0.9981 | 0.9981 |
| 64.1 | 0.9981 | 0.9981 | 0.9981 | 0.9981 | 0.9981 | 0.9981 | 0.9981 | 0.9981 | 0.9981 | 0.9981 | 0.9981 | 0.9981 | 0.9981 | 0.9981 | 0.9981 |
| 64.2 | 0.9981 | 0.9981 | 0.9981 | 0.9981 | 0.9981 | 0.9981 | 0.9981 | 0.9981 | 0.9981 | 0.9981 | 0.9981 | 0.9981 | 0.998 | 0.998 | 0.998 |
| 64.3 | 0.998 | 0.998 | 0.998 | 0.998 | 0.998 | 0.998 | 0.998 | 0.998 | 0.998 | 0.998 | 0.998 | 0.998 | 0.998 | 0.998 | 0.998 |
| 64.4 | 0.998 | 0.998 | 0.998 | 0.998 | 0.998 | 0.998 | 0.998 | 0.998 | 0.998 | 0.998 | 0.998 | 0.998 | 0.998 | 0.998 | 0.998 |
| 64.5 | 0.9979 | 0.9979 | 0.9979 | 0.9979 | 0.9979 | 0.9979 | 0.9979 | 0.9979 | 0.9979 | 0.9979 | 0.9979 | 0.9979 | 0.9979 | 0.9979 | 0.9979 |
| 64.6 | 0.9979 | 0.9979 | 0.9979 | 0.9979 | 0.9979 | 0.9979 | 0.9979 | 0.9979 | 0.9979 | 0.9979 | 0.9979 | 0.9979 | 0.9979 | 0.9979 | 0.9979 |
| 64.7 | 0.9978 | 0.9978 | 0.9978 | 0.9978 | 0.9978 | 0.9978 | 0.9978 | 0.9978 | 0.9978 | 0.9978 | 0.9978 | 0.9978 | 0.9978 | 0.9978 | 0.9978 |
| 64.8 | 0.9978 | 0.9978 | 0.9978 | 0.9978 | 0.9978 | 0.9978 | 0.9978 | 0.9978 | 0.9978 | 0.9978 | 0.9978 | 0.9978 | 0.9978 | 0.9978 | 0.9978 |
| 64.9 | 0.9978 | 0.9978 | 0.9978 | 0.9978 | 0.9977 | 0.9977 | 0.9977 | 0.9977 | 0.9977 | 0.9977 | 0.9977 | 0.9977 | 0.9977 | 0.9977 | 0.9977 |
| 65 | 0.9977 | 0.9977 | 0.9977 | 0.9977 | 0.9977 | 0.9977 | 0.9977 | 0.9977 | 0.9977 | 0.9977 | 0.9977 | 0.9977 | 0.9977 | 0.9977 | 0.9977 |
| 65.1 | 0.9977 | 0.9977 | 0.9977 | 0.9977 | 0.9977 | 0.9977 | 0.9977 | 0.9977 | 0.9976 | 0.9976 | 0.9976 | 0.9976 | 0.9976 | 0.9976 | 0.9976 |
| 65.2 | 0.9976 | 0.9976 | 0.9976 | 0.9976 | 0.9976 | 0.9976 | 0.9976 | 0.9976 | 0.9976 | 0.9976 | 0.9976 | 0.9976 | 0.9976 | 0.9976 | 0.9976 |
| 65.3 | 0.9976 | 0.9976 | 0.9976 | 0.9976 | 0.9976 | 0.9976 | 0.9976 | 0.9976 | 0.9976 | 0.9976 | 0.9976 | 0.9976 | 0.9975 | 0.9975 | 0.9975 |
| 65.4 | 0.9975 | 0.9975 | 0.9975 | 0.9975 | 0.9975 | 0.9975 | 0.9975 | 0.9975 | 0.9975 | 0.9975 | 0.9975 | 0.9975 | 0.9975 | 0.9975 | 0.9975 |
| 65.5 | 0.9975 | 0.9975 | 0.9975 | 0.9975 | 0.9975 | 0.9975 | 0.9975 | 0.9975 | 0.9975 | 0.9975 | 0.9975 | 0.9974 | 0.9974 | 0.9974 | 0.9974 |
| 65.6 | 0.9974 | 0.9974 | 0.9974 | 0.9974 | 0.9974 | 0.9974 | 0.9974 | 0.9974 | 0.9974 | 0.9974 | 0.9974 | 0.9974 | 0.9974 | 0.9974 | 0.9974 |

… (194 more rows and more columns in the original file)

**Sheet: VCF R99**

| Volume correction factor to 60 F (CTL) - R99 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| API MPMS Ch. 11.1, Table 6B, refined products. Across: API gravity at 60 F. Down: observed temperature, deg F. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Temp F | 48.5 | 48.6 | 48.7 | 48.8 | 48.9 | 49 | 49.1 | 49.2 | 49.3 | 49.4 | 49.5 | 49.6 | 49.7 | 49.8 | 49.9 |
| 60 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 60.1 | 1 | 1 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 |
| 60.2 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 | 0.9999 |
| 60.3 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 |
| 60.4 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 | 0.9998 |
| 60.5 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 |
| 60.6 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 | 0.9997 |
| 60.7 | 0.9996 | 0.9996 | 0.9996 | 0.9996 | 0.9996 | 0.9996 | 0.9996 | 0.9996 | 0.9996 | 0.9996 | 0.9996 | 0.9996 | 0.9996 | 0.9996 | 0.9996 |
| 60.8 | 0.9996 | 0.9996 | 0.9996 | 0.9996 | 0.9996 | 0.9996 | 0.9996 | 0.9996 | 0.9996 | 0.9995 | 0.9995 | 0.9995 | 0.9995 | 0.9995 | 0.9995 |
| 60.9 | 0.9995 | 0.9995 | 0.9995 | 0.9995 | 0.9995 | 0.9995 | 0.9995 | 0.9995 | 0.9995 | 0.9995 | 0.9995 | 0.9995 | 0.9995 | 0.9995 | 0.9995 |
| 61 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 |
| 61.1 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 | 0.9994 |
| 61.2 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 |
| 61.3 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9993 | 0.9992 | 0.9992 | 0.9992 | 0.9992 | 0.9992 |
| 61.4 | 0.9992 | 0.9992 | 0.9992 | 0.9992 | 0.9992 | 0.9992 | 0.9992 | 0.9992 | 0.9992 | 0.9992 | 0.9992 | 0.9992 | 0.9992 | 0.9992 | 0.9992 |
| 61.5 | 0.9992 | 0.9992 | 0.9992 | 0.9992 | 0.9992 | 0.9992 | 0.9992 | 0.9991 | 0.9991 | 0.9991 | 0.9991 | 0.9991 | 0.9991 | 0.9991 | 0.9991 |
| 61.6 | 0.9991 | 0.9991 | 0.9991 | 0.9991 | 0.9991 | 0.9991 | 0.9991 | 0.9991 | 0.9991 | 0.9991 | 0.9991 | 0.9991 | 0.9991 | 0.9991 | 0.9991 |
| 61.7 | 0.9991 | 0.9991 | 0.9991 | 0.9991 | 0.999 | 0.999 | 0.999 | 0.999 | 0.999 | 0.999 | 0.999 | 0.999 | 0.999 | 0.999 | 0.999 |
| 61.8 | 0.999 | 0.999 | 0.999 | 0.999 | 0.999 | 0.999 | 0.999 | 0.999 | 0.999 | 0.999 | 0.999 | 0.999 | 0.999 | 0.999 | 0.999 |
| 61.9 | 0.999 | 0.999 | 0.999 | 0.999 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 |
| 62 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9989 | 0.9988 | 0.9988 | 0.9988 |
| 62.1 | 0.9989 | 0.9989 | 0.9988 | 0.9988 | 0.9988 | 0.9988 | 0.9988 | 0.9988 | 0.9988 | 0.9988 | 0.9988 | 0.9988 | 0.9988 | 0.9988 | 0.9988 |
| 62.2 | 0.9988 | 0.9988 | 0.9988 | 0.9988 | 0.9988 | 0.9988 | 0.9988 | 0.9988 | 0.9988 | 0.9987 | 0.9987 | 0.9987 | 0.9987 | 0.9987 | 0.9987 |
| 62.3 | 0.9987 | 0.9987 | 0.9987 | 0.9987 | 0.9987 | 0.9987 | 0.9987 | 0.9987 | 0.9987 | 0.9987 | 0.9987 | 0.9987 | 0.9987 | 0.9987 | 0.9987 |
| 62.4 | 0.9987 | 0.9987 | 0.9987 | 0.9987 | 0.9987 | 0.9987 | 0.9987 | 0.9986 | 0.9986 | 0.9986 | 0.9986 | 0.9986 | 0.9986 | 0.9986 | 0.9986 |
| 62.5 | 0.9986 | 0.9986 | 0.9986 | 0.9986 | 0.9986 | 0.9986 | 0.9986 | 0.9986 | 0.9986 | 0.9986 | 0.9986 | 0.9986 | 0.9986 | 0.9986 | 0.9985 |
| 62.6 | 0.9986 | 0.9986 | 0.9986 | 0.9986 | 0.9986 | 0.9985 | 0.9985 | 0.9985 | 0.9985 | 0.9985 | 0.9985 | 0.9985 | 0.9985 | 0.9985 | 0.9985 |
| 62.7 | 0.9985 | 0.9985 | 0.9985 | 0.9985 | 0.9985 | 0.9985 | 0.9985 | 0.9985 | 0.9985 | 0.9985 | 0.9984 | 0.9984 | 0.9984 | 0.9984 | 0.9984 |
| 62.8 | 0.9985 | 0.9985 | 0.9985 | 0.9984 | 0.9984 | 0.9984 | 0.9984 | 0.9984 | 0.9984 | 0.9984 | 0.9984 | 0.9984 | 0.9984 | 0.9984 | 0.9984 |
| 62.9 | 0.9984 | 0.9984 | 0.9984 | 0.9984 | 0.9984 | 0.9984 | 0.9984 | 0.9984 | 0.9983 | 0.9983 | 0.9983 | 0.9983 | 0.9983 | 0.9983 | 0.9983 |
| 63 | 0.9984 | 0.9983 | 0.9983 | 0.9983 | 0.9983 | 0.9983 | 0.9983 | 0.9983 | 0.9983 | 0.9983 | 0.9983 | 0.9983 | 0.9983 | 0.9983 | 0.9982 |
| 63.1 | 0.9983 | 0.9983 | 0.9983 | 0.9983 | 0.9983 | 0.9983 | 0.9983 | 0.9982 | 0.9982 | 0.9982 | 0.9982 | 0.9982 | 0.9982 | 0.9982 | 0.9982 |
| 63.2 | 0.9982 | 0.9982 | 0.9982 | 0.9982 | 0.9982 | 0.9982 | 0.9982 | 0.9982 | 0.9982 | 0.9982 | 0.9982 | 0.9982 | 0.9981 | 0.9981 | 0.9981 |
| 63.3 | 0.9982 | 0.9982 | 0.9982 | 0.9982 | 0.9982 | 0.9981 | 0.9981 | 0.9981 | 0.9981 | 0.9981 | 0.9981 | 0.9981 | 0.9981 | 0.9981 | 0.9981 |
| 63.4 | 0.9981 | 0.9981 | 0.9981 | 0.9981 | 0.9981 | 0.9981 | 0.9981 | 0.9981 | 0.9981 | 0.9981 | 0.998 | 0.998 | 0.998 | 0.998 | 0.998 |
| 63.5 | 0.9981 | 0.9981 | 0.9981 | 0.9981 | 0.998 | 0.998 | 0.998 | 0.998 | 0.998 | 0.998 | 0.998 | 0.998 | 0.998 | 0.998 | 0.998 |
| 63.6 | 0.998 | 0.998 | 0.998 | 0.998 | 0.998 | 0.998 | 0.998 | 0.998 | 0.998 | 0.998 | 0.9979 | 0.9979 | 0.9979 | 0.9979 | 0.9979 |
| 63.7 | 0.998 | 0.998 | 0.998 | 0.998 | 0.9979 | 0.9979 | 0.9979 | 0.9979 | 0.9979 | 0.9979 | 0.9979 | 0.9979 | 0.9979 | 0.9979 | 0.9978 |
| 63.8 | 0.9979 | 0.9979 | 0.9979 | 0.9979 | 0.9979 | 0.9979 | 0.9979 | 0.9979 | 0.9978 | 0.9978 | 0.9978 | 0.9978 | 0.9978 | 0.9978 | 0.9978 |
| 63.9 | 0.9979 | 0.9979 | 0.9979 | 0.9978 | 0.9978 | 0.9978 | 0.9978 | 0.9978 | 0.9978 | 0.9978 | 0.9978 | 0.9978 | 0.9977 | 0.9977 | 0.9977 |
| 64 | 0.9978 | 0.9978 | 0.9978 | 0.9978 | 0.9978 | 0.9978 | 0.9978 | 0.9977 | 0.9977 | 0.9977 | 0.9977 | 0.9977 | 0.9977 | 0.9977 | 0.9977 |
| 64.1 | 0.9978 | 0.9978 | 0.9977 | 0.9977 | 0.9977 | 0.9977 | 0.9977 | 0.9977 | 0.9977 | 0.9977 | 0.9977 | 0.9976 | 0.9976 | 0.9976 | 0.9976 |
| 64.2 | 0.9977 | 0.9977 | 0.9977 | 0.9977 | 0.9977 | 0.9977 | 0.9976 | 0.9976 | 0.9976 | 0.9976 | 0.9976 | 0.9976 | 0.9976 | 0.9976 | 0.9976 |
| 64.3 | 0.9977 | 0.9976 | 0.9976 | 0.9976 | 0.9976 | 0.9976 | 0.9976 | 0.9976 | 0.9976 | 0.9976 | 0.9975 | 0.9975 | 0.9975 | 0.9975 | 0.9975 |
| 64.4 | 0.9976 | 0.9976 | 0.9976 | 0.9976 | 0.9976 | 0.9975 | 0.9975 | 0.9975 | 0.9975 | 0.9975 | 0.9975 | 0.9975 | 0.9974 | 0.9974 | 0.9974 |
| 64.5 | 0.9975 | 0.9975 | 0.9975 | 0.9975 | 0.9975 | 0.9975 | 0.9975 | 0.9975 | 0.9974 | 0.9974 | 0.9974 | 0.9974 | 0.9974 | 0.9974 | 0.9974 |
| 64.6 | 0.9975 | 0.9975 | 0.9975 | 0.9974 | 0.9974 | 0.9974 | 0.9974 | 0.9974 | 0.9974 | 0.9974 | 0.9974 | 0.9973 | 0.9973 | 0.9973 | 0.9973 |
| 64.7 | 0.9974 | 0.9974 | 0.9974 | 0.9974 | 0.9974 | 0.9974 | 0.9974 | 0.9973 | 0.9973 | 0.9973 | 0.9973 | 0.9973 | 0.9973 | 0.9973 | 0.9972 |
| 64.8 | 0.9974 | 0.9974 | 0.9973 | 0.9973 | 0.9973 | 0.9973 | 0.9973 | 0.9973 | 0.9973 | 0.9973 | 0.9972 | 0.9972 | 0.9972 | 0.9972 | 0.9972 |
| 64.9 | 0.9973 | 0.9973 | 0.9973 | 0.9973 | 0.9973 | 0.9973 | 0.9972 | 0.9972 | 0.9972 | 0.9972 | 0.9972 | 0.9972 | 0.9972 | 0.9971 | 0.9971 |
| 65 | 0.9973 | 0.9972 | 0.9972 | 0.9972 | 0.9972 | 0.9972 | 0.9972 | 0.9972 | 0.9972 | 0.9971 | 0.9971 | 0.9971 | 0.9971 | 0.9971 | 0.9971 |
| 65.1 | 0.9972 | 0.9972 | 0.9972 | 0.9972 | 0.9972 | 0.9971 | 0.9971 | 0.9971 | 0.9971 | 0.9971 | 0.9971 | 0.9971 | 0.997 | 0.997 | 0.997 |
| 65.2 | 0.9972 | 0.9971 | 0.9971 | 0.9971 | 0.9971 | 0.9971 | 0.9971 | 0.9971 | 0.997 | 0.997 | 0.997 | 0.997 | 0.997 | 0.997 | 0.997 |
| 65.3 | 0.9971 | 0.9971 | 0.9971 | 0.9971 | 0.997 | 0.997 | 0.997 | 0.997 | 0.997 | 0.997 | 0.997 | 0.997 | 0.9969 | 0.9969 | 0.9969 |
| 65.4 | 0.997 | 0.997 | 0.997 | 0.997 | 0.997 | 0.997 | 0.997 | 0.997 | 0.9969 | 0.9969 | 0.9969 | 0.9969 | 0.9969 | 0.9969 | 0.9968 |
| 65.5 | 0.997 | 0.997 | 0.997 | 0.997 | 0.9969 | 0.9969 | 0.9969 | 0.9969 | 0.9969 | 0.9969 | 0.9969 | 0.9968 | 0.9968 | 0.9968 | 0.9968 |
| 65.6 | 0.9969 | 0.9969 | 0.9969 | 0.9969 | 0.9969 | 0.9969 | 0.9969 | 0.9968 | 0.9968 | 0.9968 | 0.9968 | 0.9968 | 0.9968 | 0.9967 | 0.9967 |

… (194 more rows and more columns in the original file)
