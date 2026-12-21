# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## OP-07\_Order\_Taking\_and\_Delivery\_RevD.docx

[Open the file](inputs/OP-07_Order_Taking_and_Delivery_RevD.docx) · Word document, 38 KB

#### OP-07 Order Taking and Cylinder Delivery

Owner: Operations Manager. Applies to customer service, dispatch, dock and drivers.

##### 1. Account types

1.1 PAR accounts. The driver tops the customer up to par on every stop day. The customer does not have to call.

1.2 CALL accounts. The truck stops only if the customer has placed an order. The customer calls or emails customer service.

##### 2. Order cutoff

2.1 Orders for the next business day's routes must be in by 12:00 noon.

2.2 An order taken after the cutoff goes on the customer's next stop day. If the customer cannot wait, dispatch sets up a special trip (section 6).

2.3 Customer service prints route tickets at 12:30 p.m. and takes them to dispatch.

##### 3. Loading

3.1 The dock stages and loads from the route tickets starting at 1:00 p.m.

3.2 The loader initials each ticket when the order is on the truck.

3.3 The driver signs the hazardous materials shipping paper before leaving.

##### 4. Credit holds

4.1 Accounting sends the hold list to customer service each morning. Tickets for held accounts are pulled. When the hold is cleared, the order goes on the next stop day.

##### 5. Cylinder pars

5.1 Par is the number of cylinders of a product at the customer when the driver leaves, counting the ones hooked up.

5.2 Par = average weekly use ÷ stops per week × 1.5, rounded up to a whole cylinder, plus the number hooked up.

5.3 Use the last 13 weeks for the average. Raise any par that is under the formula. Leave a par alone if it is over by 3 or less.

5.4 Total par for all products may not exceed the maximum cylinders on site for that account.

5.5 Customer service reviews all pars every January. A par change needs a signed OP-07B from the customer, since cylinder rent is billed on the number on site.

##### 6. Special trips

6.1 A special trip is any delivery made outside the standing route. Dispatch logs each one with a reason code.

| **Code** | **Meaning**                                | **Special delivery fee** |
|----------|--------------------------------------------|--------------------------|
| RO       | Ran out between stops                      | No                       |
| LO       | Late order, missed the cutoff or the truck | Yes                      |
| SH       | Short or wrong product on our truck        | No                       |
| EM       | Customer emergency or unplanned job        | Yes                      |
| HG       | Hard goods only, no gas                    | Yes                      |
| CR       | Credit hold cleared after the truck left   | No                       |

6.2 The fee is \$65 a trip. Customer service adds it to the invoice. It is not charged where the contract includes special delivery.

##### Revision history

| Rev. | Date       | Change                            |
|------|------------|-----------------------------------|
| B    | 06/15/2017 | Reason codes added                |
| C    | 03/04/2020 | OP-07B form added for par changes |
| D    | 02/01/2022 | Fee raised from \$50 to \$65      |

## RE\_special\_trips\_how\_the\_dock\_runs\_now.eml

[Open the file](inputs/RE_special_trips_how_the_dock_runs_now.eml) · email, 2 KB

```
From: Keith Petrov <kpetrov@jonesvalleyweldgas.com>
To: Walter Carter <wcarter@jonesvalleyweldgas.com>
Cc: Carmen Huang <chuang@jonesvalleyweldgas.com>
Date: Fri, 11 Sep 2026 15:52:00 -0500
Subject: RE: special trips - how the dock runs now

Walter,

Trip log for June through August is exported, voids and all. A few of them I never put a code on but the note says what it was. Answers to what you asked:

Dock. Loading moved to second shift in March 2025, so nobody touches route tickets until 3:30 in the afternoon. Alejandra, Malia and Sergio are back by then and the trucks are empty. Tickets still print at 12:30 because that is what OP-07 says, and they sit in my tray for three hours. If the last ticket is in my hand by 3:30 we are fine. Loading all three trucks runs about three hours. Carmen's side needs around 20 minutes to print and check a batch. Fulls are not the problem, the fill plant keeps us ahead.

Wrong gas. Argon and 75/25 are staged together at door 2. Same size bottle, same gray paint, only the shoulder label is different. The loader initials the ticket and the driver signs the shipping paper in the morning, but nobody counts the truck against the tickets before it rolls. Drivers clock in at 6:00 and leave at 6:30. A count would take them about 10 minutes a truck.

Room on the routes. Trucks hold 72. They have to be back by 3:30 so second shift can load. Carmen's file has the averages by day. We can add a stop on a day the truck is already in that area. I can't send a route truck to Cullman, Jasper, Gadsden, Talladega or Tuscaloosa a second day.

Customer cages. Edward measured everybody's storage this spring, that is the max on site column. Tarrant Plate, Bessemer Conveyor and Pelham Precision are short on cage space and not planning to build more.

Edward ran most of the trips. I took the ones he couldn't get to.

Keith

-----Original Message-----
From: Walter Carter
Sent: Friday, September 11, 2026 9:20 AM
To: Keith Petrov
Cc: Carmen Huang
Subject: special trips - how the dock runs now

Keith, send me the special trip log for the summer. Also tell me when the trucks really get loaded now, why we keep sending the wrong gas, and which route days have room. Carmen, I need the account list with pars and weekly usage.

Walter
```

## cylinder\_float\_2026-09-11.csv

[Open the file](inputs/cylinder_float_2026-09-11.csv) · CSV table, 1 KB

| product | description | owned | at\_customers | full\_on\_dock | empty\_or\_filling | out\_for\_requal\_or\_repair | dock\_minimum | available\_to\_place |
|---|---|---|---|---|---|---|---|---|
| AC4 | Acetylene, #4 | 214 | 172 | 25 | 15 | 2 | 35 | 5 |
| AR300 | Argon, size 300 | 268 | 207 | 36 | 22 | 3 | 50 | 8 |
| C25-300 | 75% argon / 25% CO2, size 300 | 623 | 520 | 61 | 38 | 4 | 90 | 9 |
| NI300 | Nitrogen, size 300 | 102 | 64 | 22 | 14 | 2 | 30 | 6 |
| OX300 | Oxygen, size 300 | 451 | 350 | 60 | 36 | 5 | 80 | 16 |

## delivery\_cost\_rates\_FY2026.pdf

[Open the file](inputs/delivery_cost_rates_FY2026.pdf) · PDF, 3 KB

```
Jones Valley Welding & Gas Supply
Delivery cost rates, FY2026
Prepared by Janet Austin, Accounting. Effective July 1, 2026. For internal costing only.
Item
Rate
Basis
Swing driver, straight time
$30.25 / hr
Wage, payroll tax, comp, benefits
Swing driver, overtime
$41.10 / hr
Time after 4:00 p.m.
Route driver, straight time
$28.40 / hr
Same basis
Vehicle running cost, any truck
$0.94 / mile
Fuel, tires, maintenance
Added stop, truck already in the area
25 min and 4 miles
2025 route time study
Special delivery fee
$65.00 / trip
OP-07 section 6
Cylinder rent billed to customer
$6.75 / cyl / month
All sizes on this sheet
New cylinder, size 300 (OX, AR, C25, NI)
$238 each
June 2026 vendor quote
New cylinder, acetylene #4
$274 each
June 2026 vendor quote
Notes
1. Cost a special trip as straight-time hours, plus overtime hours at the overtime rate, plus miles. Use
the swing driver rates no matter who drove. In the trip log, Hrs is the whole trip and includes the OT hrs.
2. Edward Fox stays at 40 hours a week either way. Fewer special trips cut overtime and vehicle cost.
The straight-time hours come back as time for other work.
3. Insurance, depreciation and truck leases do not change with the number of trips and are left out.
```

## route\_accounts\_pars\_usage.xlsx

[Open the file](inputs/route_accounts_pars_usage.xlsx) · Excel workbook, 28 KB

**Sheet: Accounts**

| Acct | Customer | City | Route | Stop days | Stops / wk | Type | Max cyls on site | Special delivery included in contract | Last par review |
|---|---|---|---|---|---|---|---|---|---|
| 1105 | Mt Olive Ornamental Iron | Gardendale | R1 | Thu | 1 | CALL |   | N |   |
| 1106 | Helena Gate &amp; Fence | Helena | R2 | Mon | 1 | CALL |   | N |   |
| 1108 | Lehigh Road Hydraulic | Leeds | R2 | Tue | 1 | CALL |   | N |   |
| 1110 | Kimberly Welding &amp; Repair | Warrior | R1 | Wed | 1 | CALL |   | N |   |
| 1122 | Titusville Vocational Center | Birmingham | R3 | Fri | 1 | CALL |   | Y |   |
| 1127 | Oak Mountain Fixture Co | Pelham | R2 | Mon/Thu | 2 | PAR | 18 | N | 2023-01-18 |
| 1134 | Tarrant Plate &amp; Rail Fabrication | Tarrant | R1 | Thu | 1 | PAR | 30 | N | 2023-01-18 |
| 1143 | Good Hope Diesel | Cullman | R1 | Wed | 1 | CALL |   | N |   |
| 1145 | Druid City Steel Erectors | Tuscaloosa | R2 | Wed | 1 | PAR | 36 | N | 2023-01-18 |
| 1149 | Deerfoot Boat Lifts | Trussville | R2 | Tue | 1 | CALL |   | N |   |
| 1173 | Sayreton Scrap &amp; Salvage | N Birmingham | R1 | Mon/Thu | 2 | PAR | 24 | N | 2023-01-18 |
| 1175 | Dora Haul Truck Service | Dora | R3 | Mon | 1 | PAR | 30 | N | 2023-01-17 |
| 1239 | Sumiton Cage &amp; Rack | Sumiton | R3 | Mon | 1 | PAR | 30 | N | 2023-01-24 |
| 1256 | Frisco Street Auto Machine | Jasper | R3 | Mon | 1 | CALL |   | N |   |
| 1262 | Noccalula Iron Arts | Gadsden | R3 | Tue | 1 | CALL |   | N |   |
| 1271 | Pelham Precision Frames | Pelham | R2 | Mon | 1 | PAR | 21 | N | 2023-01-25 |
| 1273 | Avondale Brewing Systems Fab | Birmingham | R3 | Wed/Fri | 2 | PAR | 18 | N | 2023-02-07 |
| 1283 | Valley Creek Structural | Bessemer | R1 | Tue/Fri | 2 | PAR | 36 | Y | 2023-02-07 |
| 1333 | Kauloosa Avenue Radiator | Tuscaloosa | R2 | Wed | 1 | CALL |   | N |   |
| 1351 | Finley Yard Railcar Services | N Birmingham | R1 | Mon/Thu | 2 | PAR | 30 | Y | 2023-01-17 |
| 1398 | Ketona Valve &amp; Pipe Repair | Tarrant | R1 | Mon/Thu | 2 | PAR | 24 | N | 2023-02-07 |
| 1434 | Chapel Hill Stainless | Pinson | R1 | Mon | 1 | CALL |   | N |   |
| 1439 | Alabaster Lime Works | Alabaster | R2 | Mon/Thu | 2 | PAR | 18 | Y | 2023-01-25 |
| 1469 | Pell City Dock Builders | Pell City | R2 | Fri | 1 | PAR | 18 | N | 2023-01-18 |
| 1475 | Edgewood Plumbing &amp; Gas | Homewood | R3 | Wed | 1 | CALL |   | N |   |
| 1479 | Lakeview Kitchen Hoods | Birmingham | R3 | Fri | 1 | PAR | 24 | N | 2023-01-25 |
| 1503 | Shelby West Corridor Millwrights | Alabaster | R2 | Thu | 1 | CALL |   | N |   |
| 1530 | Gadsden Tire Mold Repair | Gadsden | R3 | Tue | 1 | PAR | 24 | N | 2023-02-07 |
| 1538 | Lakeshore Trailer Hitch | Bessemer | R1 | Tue | 1 | CALL |   | N |   |
| 1541 | McCalla Steel Stairs | McCalla | R1 | Fri | 1 | PAR | 30 | N | 2023-02-07 |
| 1568 | Blount Springs Ag Repair | Oneonta | R3 | Tue | 1 | CALL |   | N |   |
| 1573 | Cahaba Valley HVAC Supply | Pelham | R2 | Thu | 1 | CALL |   | Y |   |
| 1581 | Northport Handrail | Northport | R2 | Wed | 1 | CALL |   | N |   |
| 1582 | Pinson Valley Tank | Pinson | R1 | Thu | 1 | PAR | 18 | N | 2023-01-18 |
| 1631 | Gardendale High Ag Shop | Gardendale | R1 | Mon | 1 | CALL |   | Y |   |
| 1633 | Northside Muffler &amp; Brake | Fultondale | R1 | Mon | 1 | CALL |   | N |   |
| 1669 | Five Mile Creek Ironworks | Fultondale | R1 | Mon | 1 | PAR | 24 | N | 2023-01-24 |
| 1671 | Childersburg Powder Coat &amp; Fab | Childersburg | R3 | Thu | 1 | PAR | 30 | N | 2023-01-25 |
| 1677 | Talladega Chassis Works | Talladega | R3 | Thu | 1 | PAR | 24 | N | 2023-01-18 |
| 1692 | Trussville Process Piping | Trussville | R2 | Tue | 1 | PAR | 24 | N | 2023-01-18 |
| 1693 | Roundhouse Car Restoration | Calera | R2 | Mon | 1 | CALL |   | N |   |
| 1705 | Cullman Trailer &amp; Body | Cullman | R1 | Wed | 1 | PAR | 30 | N | 2023-01-25 |
| 1720 | Southside Mechanical Contractors | Birmingham | R3 | Wed/Fri | 2 | PAR | 30 | Y | 2023-01-18 |
| 1728 | Cottondale Auto Rack Service | Cottondale | R2 | Wed | 1 | PAR | 24 | N | 2023-02-07 |
| 1735 | Turkey Creek Trailer Sales | Pinson | R1 | Thu | 1 | CALL |   | N |   |
| 1741 | Wylam Tube Bending | Fairfield | R1 | Tue | 1 | CALL |   | N |   |
| 1763 | Moody Utility Trailers | Moody | R2 | Fri | 1 | PAR | 24 | N | 2023-01-24 |
| 1833 | Comer Avenue Machine | Sylacauga | R3 | Thu | 1 | CALL |   | N |   |
| 1836 | Brompton Farm Equipment | Moody | R2 | Fri | 1 | CALL |   | N |   |
| 1850 | Attalla Pipe Supports | Attalla | R3 | Tue | 1 | PAR | 30 | N | 2023-01-17 |
| 1895 | Vanderbilt Road Truck Repair | N Birmingham | R1 | Thu | 1 | PAR | 24 | N | 2023-02-07 |
| 1905 | Duck River Poultry Equipment | Cullman | R1 | Wed | 1 | PAR | 24 | N | 2023-01-17 |
| 1933 | Concord Dock &amp; Door | Hueytown | R1 | Tue | 1 | CALL |   | N |   |
| 1968 | Oxmoor Commercial Refrigeration | Homewood | R3 | Wed | 1 | PAR | 30 | N | 2023-01-25 |
| 2003 | Horse Creek Auger &amp; Drill | Dora | R3 | Mon | 1 | CALL |   | N |   |
| 2004 | Siluria Machine &amp; Tool | Alabaster | R2 | Mon | 1 | PAR | 24 | N | 2023-01-24 |
| 2017 | Sloss District Metal Arts | Birmingham | R3 | Wed | 1 | CALL |   | N |   |
| 2092 | Oneonta Poultry House Builders | Oneonta | R3 | Tue | 1 | PAR | 18 | N | 2023-01-25 |
| 2111 | Black Warrior Barge Repair | Tuscaloosa | R2 | Wed | 1 | PAR | 42 | Y | 2023-01-17 |

… (31 more rows in the original file)

**Sheet: Pars and usage**

| Cylinders used per week, Jun 1 - Aug 28, 2026 (week ending date). Includes cylinders delivered by special trip. CALL accounts have no par. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Acct | Customer | Product | Hooked up | Current par | 2026-06-05 | 2026-06-12 | 2026-06-19 | 2026-06-26 | 2026-07-03 | 2026-07-10 | 2026-07-17 | 2026-07-24 | 2026-07-31 | 2026-08-07 | 2026-08-14 |
| 1105 | Mt Olive Ornamental Iron | AR300 | 1 |   | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 2 | 1 | 1 |
| 1105 | Mt Olive Ornamental Iron | C25-300 | 1 |   | 1 | 2 | 4 | 3 | 3 | 3 | 2 | 2 | 3 | 3 | 3 |
| 1106 | Helena Gate &amp; Fence | C25-300 | 1 |   | 3 | 1 | 2 | 3 | 2 | 2 | 1 | 2 | 2 | 2 | 2 |
| 1108 | Lehigh Road Hydraulic | C25-300 | 1 |   | 1 | 1 | 3 | 2 | 3 | 3 | 2 | 2 | 3 | 1 | 3 |
| 1108 | Lehigh Road Hydraulic | OX300 | 1 |   | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 |
| 1110 | Kimberly Welding &amp; Repair | C25-300 | 1 |   | 2 | 2 | 2 | 2 | 2 | 3 | 2 | 3 | 3 | 2 | 1 |
| 1110 | Kimberly Welding &amp; Repair | OX300 | 1 |   | 1 | 0 | 2 | 2 | 1 | 1 | 2 | 1 | 2 | 2 | 1 |
| 1122 | Titusville Vocational Center | AR300 | 1 |   | 2 | 0 | 2 | 1 | 2 | 2 | 2 | 1 | 2 | 1 | 0 |
| 1122 | Titusville Vocational Center | C25-300 | 2 |   | 4 | 5 | 4 | 4 | 1 | 4 | 4 | 5 | 3 | 3 | 3 |
| 1127 | Oak Mountain Fixture Co | AR300 | 1 | 4 | 4 | 4 | 5 | 4 | 2 | 5 | 2 | 4 | 4 | 3 | 5 |
| 1127 | Oak Mountain Fixture Co | C25-300 | 2 | 8 | 7 | 8 | 5 | 8 | 5 | 3 | 6 | 7 | 6 | 7 | 7 |
| 1134 | Tarrant Plate &amp; Rail Fabrication | AC4 | 1 | 4 | 2 | 2 | 1 | 2 | 2 | 1 | 2 | 2 | 2 | 1 | 2 |
| 1134 | Tarrant Plate &amp; Rail Fabrication | C25-300 | 3 | 17 | 14 | 17 | 13 | 16 | 18 | 12 | 15 | 17 | 14 | 13 | 18 |
| 1134 | Tarrant Plate &amp; Rail Fabrication | OX300 | 1 | 6 | 3 | 4 | 3 | 4 | 3 | 2 | 4 | 3 | 4 | 3 | 3 |
| 1143 | Good Hope Diesel | AC4 | 1 |   | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 1143 | Good Hope Diesel | OX300 | 1 |   | 1 | 2 | 2 | 1 | 1 | 2 | 1 | 2 | 2 | 2 | 0 |
| 1145 | Druid City Steel Erectors | AC4 | 1 | 7 | 2 | 2 | 2 | 2 | 3 | 3 | 1 | 2 | 3 | 3 | 1 |
| 1145 | Druid City Steel Erectors | C25-300 | 2 | 13 | 6 | 6 | 8 | 4 | 5 | 4 | 7 | 5 | 5 | 5 | 7 |
| 1145 | Druid City Steel Erectors | OX300 | 1 | 6 | 4 | 1 | 3 | 3 | 4 | 2 | 3 | 4 | 4 | 3 | 2 |
| 1149 | Deerfoot Boat Lifts | AR300 | 1 |   | 2 | 2 | 3 | 2 | 3 | 1 | 3 | 3 | 2 | 3 | 3 |
| 1173 | Sayreton Scrap &amp; Salvage | AC4 | 1 | 5 | 1 | 5 | 5 | 4 | 4 | 5 | 4 | 5 | 6 | 6 | 6 |
| 1173 | Sayreton Scrap &amp; Salvage | OX300 | 2 | 15 | 9 | 12 | 10 | 10 | 12 | 11 | 10 | 9 | 9 | 10 | 10 |
| 1175 | Dora Haul Truck Service | AC4 | 1 | 9 | 2 | 4 | 3 | 3 | 4 | 3 | 4 | 3 | 5 | 3 | 3 |
| 1175 | Dora Haul Truck Service | C25-300 | 1 | 7 | 4 | 2 | 3 | 3 | 3 | 3 | 4 | 4 | 5 | 3 | 5 |
| 1175 | Dora Haul Truck Service | OX300 | 1 | 8 | 5 | 4 | 4 | 7 | 7 | 4 | 6 | 5 | 4 | 5 | 4 |
| 1239 | Sumiton Cage &amp; Rack | C25-300 | 2 | 19 | 9 | 4 | 6 | 7 | 10 | 8 | 6 | 6 | 9 | 5 | 7 |
| 1256 | Frisco Street Auto Machine | AR300 | 1 |   | 1 | 2 | 2 | 2 | 0 | 1 | 2 | 1 | 1 | 2 | 1 |
| 1256 | Frisco Street Auto Machine | C25-300 | 1 |   | 1 | 1 | 1 | 1 | 2 | 1 | 1 | 2 | 2 | 0 | 2 |
| 1262 | Noccalula Iron Arts | C25-300 | 1 |   | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 1 | 1 | 1 | 2 |
| 1262 | Noccalula Iron Arts | OX300 | 1 |   | 1 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 |
| 1271 | Pelham Precision Frames | AR300 | 1 | 7 | 4 | 3 | 5 | 4 | 4 | 3 | 4 | 5 | 4 | 4 | 3 |
| 1271 | Pelham Precision Frames | C25-300 | 2 | 13 | 11 | 13 | 10 | 12 | 14 | 9 | 11 | 13 | 12 | 10 | 14 |
| 1273 | Avondale Brewing Systems Fab | AR300 | 2 | 6 | 9 | 12 | 10 | 8 | 13 | 9 | 10 | 11 | 12 | 9 | 8 |
| 1273 | Avondale Brewing Systems Fab | NI300 | 1 | 7 | 4 | 4 | 5 | 2 | 4 | 6 | 5 | 6 | 4 | 5 | 2 |
| 1283 | Valley Creek Structural | AC4 | 1 | 4 | 3 | 3 | 3 | 4 | 2 | 4 | 3 | 3 | 3 | 3 | 4 |
| 1283 | Valley Creek Structural | C25-300 | 3 | 12 | 9 | 11 | 7 | 13 | 14 | 12 | 3 | 9 | 13 | 9 | 9 |
| 1283 | Valley Creek Structural | OX300 | 1 | 7 | 6 | 5 | 6 | 5 | 7 | 8 | 7 | 5 | 4 | 4 | 5 |
| 1333 | Kauloosa Avenue Radiator | AR300 | 1 |   | 0 | 1 | 1 | 2 | 2 | 1 | 2 | 1 | 1 | 1 | 2 |
| 1333 | Kauloosa Avenue Radiator | OX300 | 1 |   | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 1351 | Finley Yard Railcar Services | AC4 | 1 | 6 | 4 | 4 | 1 | 4 | 3 | 4 | 3 | 5 | 5 | 4 | 4 |
| 1351 | Finley Yard Railcar Services | C25-300 | 2 | 8 | 7 | 8 | 6 | 5 | 6 | 8 | 7 | 6 | 7 | 6 | 3 |
| 1351 | Finley Yard Railcar Services | OX300 | 2 | 8 | 10 | 8 | 9 | 7 | 7 | 9 | 10 | 7 | 4 | 8 | 10 |
| 1398 | Ketona Valve &amp; Pipe Repair | AC4 | 1 | 5 | 4 | 2 | 4 | 3 | 1 | 3 | 4 | 4 | 2 | 4 | 4 |
| 1398 | Ketona Valve &amp; Pipe Repair | C25-300 | 1 | 6 | 3 | 5 | 5 | 3 | 4 | 4 | 4 | 3 | 1 | 5 | 4 |
| 1398 | Ketona Valve &amp; Pipe Repair | OX300 | 1 | 6 | 6 | 7 | 8 | 6 | 4 | 4 | 3 | 5 | 4 | 7 | 5 |
| 1434 | Chapel Hill Stainless | AR300 | 1 |   | 4 | 3 | 4 | 4 | 2 | 4 | 1 | 4 | 3 | 1 | 3 |
| 1434 | Chapel Hill Stainless | NI300 | 1 |   | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 |
| 1439 | Alabaster Lime Works | AC4 | 1 | 4 | 3 | 3 | 4 | 2 | 4 | 3 | 3 | 5 | 4 | 4 | 2 |
| 1439 | Alabaster Lime Works | OX300 | 2 | 8 | 8 | 8 | 2 | 8 | 4 | 8 | 5 | 4 | 5 | 6 | 6 |
| 1469 | Pell City Dock Builders | AR300 | 1 | 6 | 2 | 3 | 2 | 3 | 2 | 2 | 2 | 3 | 1 | 2 | 2 |
| 1469 | Pell City Dock Builders | C25-300 | 1 | 8 | 4 | 6 | 2 | 4 | 4 | 6 | 4 | 3 | 3 | 4 | 6 |
| 1475 | Edgewood Plumbing &amp; Gas | AC4 | 1 |   | 2 | 1 | 2 | 0 | 2 | 2 | 0 | 2 | 2 | 1 | 2 |
| 1475 | Edgewood Plumbing &amp; Gas | NI300 | 1 |   | 1 | 2 | 3 | 3 | 1 | 3 | 3 | 3 | 3 | 1 | 1 |
| 1475 | Edgewood Plumbing &amp; Gas | OX300 | 1 |   | 1 | 1 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 1 | 2 |
| 1479 | Lakeview Kitchen Hoods | AR300 | 2 | 18 | 3 | 7 | 7 | 5 | 7 | 7 | 7 | 6 | 4 | 5 | 8 |
| 1503 | Shelby West Corridor Millwrights | AC4 | 1 |   | 2 | 1 | 2 | 1 | 1 | 1 | 1 | 2 | 1 | 2 | 1 |
| 1503 | Shelby West Corridor Millwrights | C25-300 | 1 |   | 2 | 3 | 2 | 1 | 3 | 3 | 3 | 1 | 1 | 3 | 1 |
| 1503 | Shelby West Corridor Millwrights | OX300 | 1 |   | 3 | 2 | 2 | 2 | 2 | 3 | 2 | 3 | 2 | 2 | 2 |

… (132 more rows and more columns in the original file)

**Sheet: Route days**

| Route averages from driver manifests, Jun 1 - Aug 28, 2026. Full cylinders out, route trucks only. Jul 3 (closed) Friday stops ran Thu Jul 2 as extra stops, counted under Fri. |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Route | Driver | Truck | Day | Area | Stops | Avg fulls out | Highest week | Truck capacity (cyls) | Avg miles | Out | Avg back |
| R1 | S Robertson | T11 | Mon | N Birmingham, Tarrant, Fultondale, Gardendale, Pinson | 8 | 44 | 48 | 72 | 65 | 06:30 | 13:25 |
| R1 | S Robertson | T11 | Tue | Fairfield, Midfield, Hueytown, Bessemer | 8 | 51.8 | 56 | 72 | 69 | 06:30 | 12:45 |
| R1 | S Robertson | T11 | Wed | Warrior, Hanceville, Cullman | 8 | 48 | 53 | 72 | 132 | 06:30 | 14:40 |
| R1 | S Robertson | T11 | Thu | N Birmingham, Tarrant, Gardendale, Pinson | 9 | 62.1 | 66 | 72 | 64 | 06:30 | 13:50 |
| R1 | S Robertson | T11 | Fri | Fairfield, Hueytown, Bessemer, McCalla | 7 | 39.1 | 43 | 72 | 76 | 06:30 | 12:35 |
| R2 | M Duncan | T14 | Mon | Helena, Pelham, Alabaster, Calera | 7 | 39.8 | 47 | 72 | 103 | 06:30 | 13:20 |
| R2 | M Duncan | T14 | Tue | Irondale, Trussville, Leeds | 6 | 42.9 | 51 | 72 | 65 | 06:30 | 11:45 |
| R2 | M Duncan | T14 | Wed | Cottondale, Tuscaloosa, Northport | 6 | 46.2 | 54 | 72 | 150 | 06:30 | 14:20 |
| R2 | M Duncan | T14 | Thu | Pelham, Alabaster, Calera | 6 | 32.8 | 36 | 72 | 101 | 06:30 | 12:50 |
| R2 | M Duncan | T14 | Fri | Irondale, Leeds, Moody, Pell City | 8 | 43.7 | 51 | 72 | 109 | 06:30 | 14:00 |
| R3 | A Rios | T17 | Mon | Dora, Sumiton, Jasper | 6 | 39.2 | 44 | 72 | 109 | 06:30 | 13:05 |
| R3 | A Rios | T17 | Tue | Oneonta, Attalla, Gadsden | 6 | 38.3 | 45 | 72 | 154 | 06:30 | 14:30 |
| R3 | A Rios | T17 | Wed | Birmingham, Homewood | 6 | 37.5 | 43 | 72 | 44 | 06:30 | 11:40 |
| R3 | A Rios | T17 | Thu | Childersburg, Sylacauga, Talladega | 6 | 27.8 | 30 | 72 | 133 | 06:30 | 13:50 |
| R3 | A Rios | T17 | Fri | Birmingham | 4 | 23.8 | 27 | 72 | 28 | 06:30 | 10:05 |

## special\_trip\_log\_2026-06\_to\_08.xlsx

[Open the file](inputs/special_trip_log_2026-06_to_08.xlsx) · Excel workbook, 22 KB

**Sheet: Special trips**

| Trip # | Date | Acct | Customer | City | Order taken | Out | Back | Hrs | OT hrs | Miles | Veh | Driver | Product | Cyls | Reason |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ST-0611 | 2026-06-02 | 1741 | Wylam Tube Bending | Fairfield | 2026-06-01 14:24 | 08:00 | 09:00 | 1 | 0 | 23 | T21 | E Fox | C25-300 | 2 | LO |
| ST-0612 | 2026-06-02 | 1741 | Wylam Tube Bending | Fairfield | 2026-06-02 10:20 | 10:45 | 11:35 | 0.83 | 0 | 19 | T21 | E Fox | C25-300 | 4 | EM |
| ST-0613 | 2026-06-08 | 1631 | Gardendale High Ag Shop | Gardendale | 2026-06-05 12:52 | 08:15 | 09:10 | 0.92 | 0 | 23 | T21 | E Fox | C25-300 | 3 | LO |
| ST-0614 | 2026-06-08 | 2003 | Horse Creek Auger &amp; Drill | Dora | 2026-06-08 14:11 | 14:50 | 16:30 | 1.67 | 0.5 | 53 | T21 | E Fox | OX300 | 2 | EM |
| ST-0615 | 2026-06-09 | 1677 | Talladega Chassis Works | Talladega | 2026-06-09 08:07 | 08:40 | 12:25 | 3.75 | 0 | 109 | T21 | E Fox | AR300 | 3 | RO |
| ST-0616 | 2026-06-09 | 1273 | Avondale Brewing Systems Fab | Birmingham | 2026-06-09 11:10 | 11:30 | 12:30 | 1 | 0 | 10 | P3 | K Petrov | AR300 | 3 | RO |
| ST-0617 | 2026-06-09 | 1538 | Lakeshore Trailer Hitch | Bessemer | 2026-06-09 09:55 | 12:35 | 14:15 | 1.67 | 0 | 37 | T21 | E Fox | HARDGOODS | 0 | HG |
| ST-0618 | 2026-06-09 | 1134 | Tarrant Plate &amp; Rail Fabrication | Tarrant | 2026-06-09 10:52 | 14:35 | 15:20 | 0.75 | 0 | 14 | T21 | E Fox | C25-300 | 4 | RO |
| ST-0619 | 2026-06-09 | 1106 | Helena Gate &amp; Fence | Helena | 2026-06-09 12:19 | 15:35 | 17:20 | 1.75 | 1.33 | 42 | T21 | E Fox | C25-300 | 1 | EM |
| ST-0620 | 2026-06-10 | 2584 | Midfield Cooler &amp; Refrigeration | Midfield | 2026-06-08 12:21 | 08:00 | 09:10 | 1.17 | 0 | 29 | T21 | E Fox | NI300 | 2 | LO |
| ST-0621 | 2026-06-10 | 1735 | Turkey Creek Trailer Sales | Pinson | 2026-06-10 07:47 | 09:25 | 11:00 | 1.58 | 0 | 32 | T21 | E Fox | C25-300 | 3 | EM |
| ST-0622 | 2026-06-10 | 2702 | Walker County Mine Repair | Jasper | 2026-06-10 09:24 | 11:20 | 14:00 | 2.67 | 0 | 84 | T21 | E Fox | OX300 | 3 | RO |
| ST-0623 | 2026-06-10 | 1175 | Dora Haul Truck Service | Dora | 2026-06-10 12:42 | 14:20 | 16:20 | 2 | 0.33 | 51 | T21 | E Fox | AC4 | 3 | EM |
| ST-0624 | 2026-06-10 | 1735 | Turkey Creek Trailer Sales | Pinson | 2026-06-10 13:04 | 16:30 | 17:50 | 1.33 | 1.33 | 30 | T21 | E Fox | HARDGOODS | 0 | HG |
| ST-0625 | 2026-06-11 | 2835 | Bishop Creek Auto Collision | Pelham | 2026-06-10 13:55 | 08:00 | 09:40 | 1.67 | 0 | 46 | T21 | E Fox | C25-300 | 1 | LO |
| ST-0626 | 2026-06-11 | 1735 | Turkey Creek Trailer Sales | Pinson | 2026-06-10 14:54 | 09:50 | 10:55 | 1.08 | 0 | 27 | T21 | E Fox | C25-300 | 3 | LO |
| ST-0627 | 2026-06-11 | 2443 | Bessemer Conveyor &amp; Chute | Bessemer | 2026-06-11 10:43 | 11:15 | 12:45 | 1.5 | 0 | 35 | T21 | E Fox | C25-300 | 4 | RO |
| ST-0628 | 2026-06-11 | 2226 | Irondale Boiler &amp; Breeching | Irondale | 2026-06-11 14:24 | 15:00 | 16:00 | 1 | 0 | 18 | T21 | E Fox | OX300 | 3 | RO |
| ST-0629 | 2026-06-12 | 1573 | Cahaba Valley HVAC Supply | Pelham | 2026-06-10 15:29 | 08:20 | 09:50 | 1.5 | 0 | 41 | T21 | E Fox | NI300 | 2 | LO |
| ST-0630 | 2026-06-12 | 1271 | Pelham Precision Frames | Pelham | 2026-06-12 07:22 | 10:00 | 11:50 | 1.83 | 0 | 44 | T21 | E Fox | C25-300 | 4 | RO |
| ST-0631 | 2026-06-12 | 2407 | Coosa River Grating | Gadsden | 2026-06-12 08:34 | 12:10 | 15:45 | 3.58 | 0 | 125 | T21 | E Fox | C25-300 | 3 | RO |
| ST-0632 | 2026-06-12 | 1705 | Cullman Trailer &amp; Body | Cullman | 2026-06-12 11:46 | 12:15 | 15:30 | 3.25 | 0 | 100 | P3 | K Petrov | C25-300 | 3 | RO |
| ST-0633 | 2026-06-15 | 1439 | Alabaster Lime Works | Alabaster | 2026-06-15 10:12 | 11:00 | 12:55 | 1.92 | 0 | 54 | T21 | E Fox | OX300 | 1 | EM |
| ST-0634 | 2026-06-16 | 2555 | Calera Dump Body | Calera | 2026-06-16 07:46 | 08:10 | 10:55 | 2.75 | 0 | 75 | T21 | E Fox | C25-300 | 3 | RO |
| ST-0635 | 2026-06-17 | 2584 | Midfield Cooler &amp; Refrigeration | Midfield | 2026-06-16 07:46 | 08:10 | 09:30 | 1.33 | 0 | 26 | P3 | K Petrov | NI300 | 2 | LO |
| ST-0636 | 2026-06-17 | 1538 | Lakeshore Trailer Hitch | Bessemer | 2026-06-15 12:35 | 08:15 | 09:50 | 1.58 | 0 | 36 | T21 | E Fox | C25-300 | 1 | LO |
| ST-0637 | 2026-06-17 | 1741 | Wylam Tube Bending | Fairfield | 2026-06-15 16:03 | 10:05 | 11:10 | 1.08 | 0 | 19 | T21 | E Fox | C25-300 | 2 | LO |
| ST-0638 | 2026-06-17 | 1105 | Mt Olive Ornamental Iron | Gardendale | 2026-06-17 11:42 | 12:30 | 13:30 | 1 | 0 | 24 | T21 | E Fox | C25-300 | 7 | RO |
| ST-0639 | 2026-06-18 | 1143 | Good Hope Diesel | Cullman | 2026-06-16 09:03 | 08:10 | 11:15 | 3.08 | 0 | 98 | T21 | E Fox | OX300 | 2 | CR |
| ST-0640 | 2026-06-19 | 1735 | Turkey Creek Trailer Sales | Pinson | 2026-06-17 12:25 | 08:00 | 09:25 | 1.42 | 0 | 30 | T21 | E Fox | C25-300 | 1 | LO |
| ST-0641 | 2026-06-19 | 1122 | Titusville Vocational Center | Birmingham | 2026-06-18 13:00 | 09:45 | 10:35 | 0.83 | 0 | 13 | T21 | E Fox | C25-300 | 2 | LO |
| ST-0642 | 2026-06-23 | 1692 | Trussville Process Piping | Trussville | 2026-06-23 08:46 | 09:15 | 10:35 | 1.33 | 0 | 36 | T21 | E Fox | AR300 | 3 | SH |
| ST-0643 | 2026-06-24 | 2584 | Midfield Cooler &amp; Refrigeration | Midfield | 2026-06-22 12:29 | 08:00 | 09:15 | 1.25 | 0 | 26 | T21 | E Fox | NI300 | 2 | LO |
| ST-0644 | 2026-06-24 | 2584 | Midfield Cooler &amp; Refrigeration | Midfield | 2026-06-24 09:05 | 09:45 | 11:00 | 1.25 | 0 | 26 | T21 | E Fox | HARDGOODS | 0 | HG |
| ST-0645 | 2026-06-25 | 1833 | Comer Avenue Machine | Sylacauga | 2026-06-24 14:01 | 08:00 | 11:00 | 3 | 0 | 100 | T21 | E Fox | C25-300 | 1 | LO |
| ST-0646 | 2026-06-25 | 1127 | Oak Mountain Fixture Co | Pelham | 2026-06-25 09:38 | 09:55 | 11:45 | 1.83 | 0 | 47 | P3 | K Petrov | C25-300 | 3 | SH |
| ST-0647 | 2026-06-25 | 2702 | Walker County Mine Repair | Jasper | 2026-06-25 08:11 | 11:20 | 14:10 | 2.83 | 0 | 83 | T21 | E Fox | OX300 | 4 | RO |
| ST-0648 | 2026-06-25 | 2226 | Irondale Boiler &amp; Breeching | Irondale | 2026-06-25 14:46 | 15:20 | 16:20 | 1 | 0.33 | 18 | T21 | E Fox | OX300 + AC4 | 6 | RO |
| ST-0649 | 2026-06-26 | 1573 | Cahaba Valley HVAC Supply | Pelham | 2026-06-24 16:41 | 08:05 | 09:50 | 1.75 | 0 | 42 | T21 | E Fox | NI300 | 1 | LO |
| ST-0650 | 2026-06-26 | 1538 | Lakeshore Trailer Hitch | Bessemer | 2026-06-26 08:42 | 10:05 | 11:50 | 1.75 | 0 | 38 | T21 | E Fox | C25-300 | 2 | EM |
| ST-0651 | 2026-06-26 | 2148 | Crestwood Elevator Parts | Irondale | 2026-06-26 11:29 | 12:10 | 13:20 | 1.17 | 0 | 20 | T21 | E Fox | AR300 | 2 | SH |
| ST-0652 | 2026-06-26 | 2180 | Vinemont Metal Buildings | Cullman | 2026-06-26 13:12 | 14:00 | 17:10 | 3.17 | 1.17 | 98 | T21 | E Fox | C25-300 | 4 | RO |
| ST-0653 | 2026-06-29 | 2313 | Thomas Bend Machine Co | N Birmingham | 2026-06-29 10:12 | 10:30 | 11:20 | 0.83 | 0 | 9 | T21 | E Fox | AR300 | 2 | SH |
| ST-0654 | 2026-06-29 | 2695 | Jasper Door &amp; Frame | Jasper | 2026-06-29 15:44 | 16:20 | 19:10 | 2.83 | 2.83 | 84 | P3 | K Petrov | C25-300 | 1 | EM |
| ST-0655 | 2026-06-30 | 1134 | Tarrant Plate &amp; Rail Fabrication | Tarrant | 2026-06-30 07:16 | 08:20 | 09:20 | 1 | 0 | 13 | T21 | E Fox | C25-300 | 5 | RO |
| ST-0656 | 2026-06-30 | 1273 | Avondale Brewing Systems Fab | Birmingham | 2026-06-30 09:40 | 10:25 | 11:00 | 0.58 | 0 | 9 | T21 | E Fox | AR300 | 3 | RO |
| ST-0657 | 2026-06-30 | 1836 | Brompton Farm Equipment | Moody | 2026-06-30 10:39 | 11:15 | 12:55 | 1.67 | 0 | 49 | T21 | E Fox | HARDGOODS | 0 | HG |
| ST-0658 | 2026-06-30 | 2625 | Kymulga Equipment | Childersburg | 2026-06-30 13:36 | 14:00 | 17:00 | 3 | 1 | 81 | T21 | E Fox | AC4 | 2 | EM |
| ST-0659 | 2026-07-01 | 1705 | Cullman Trailer &amp; Body | Cullman | 2026-07-01 07:26 | 08:00 | 11:20 | 3.33 | 0 | 100 | T21 | E Fox | C25-300 | 4 | RO |
| ST-0660 | 2026-07-01 | 2555 | Calera Dump Body | Calera | 2026-07-01 07:52 | 08:25 | 10:55 | 2.5 | 0 | 71 | P3 | K Petrov | C25-300 | 4 | RO |
| ST-0661 | 2026-07-01 | 1271 | Pelham Precision Frames | Pelham | 2026-07-01 09:45 | 11:30 | 13:20 | 1.83 | 0 | 48 | T21 | E Fox | C25-300 | 5 | RO |
| ST-0662 | 2026-07-01 | 1677 | Talladega Chassis Works | Talladega | 2026-07-01 10:09 | 13:30 | 16:45 | 3.25 | 0.75 | 113 | T21 | E Fox | AR300 | 4 | RO |
| ST-0663 | 2026-07-02 | 2443 | Bessemer Conveyor &amp; Chute | Bessemer | 2026-07-02 07:09 | 08:00 | 09:15 | 1.25 | 0 | 36 | T21 | E Fox | C25-300 | 5 | RO |
| ST-0664 | 2026-07-02 | 2407 | Coosa River Grating | Gadsden | 2026-07-02 07:40 | 09:30 | 13:10 | 3.67 | 0 | 126 | T21 | E Fox | C25-300 | 4 | RO |
| ST-0665 | 2026-07-02 | 1173 | Sayreton Scrap &amp; Salvage | N Birmingham | 2026-07-02 11:11 | 13:30 | 14:10 | 0.67 | 0 | 9 | T21 | E Fox | AC4 | 2 | SH |
| ST-0666 | 2026-07-06 | 1434 | Chapel Hill Stainless | Pinson | 2026-07-06 08:58 | 09:40 | 10:55 | 1.25 | 0 | 30 | T21 | E Fox | HARDGOODS | 0 | HG |
| ST-0667 | 2026-07-07 | 1741 | Wylam Tube Bending | Fairfield | 2026-07-07 08:13 | 08:40 | 09:50 | 1.17 | 0 | 23 | T21 | E Fox | C25-300 | 1 | LO |
| ST-0668 | 2026-07-07 | 1692 | Trussville Process Piping | Trussville | 2026-07-07 13:38 | 13:55 | 15:15 | 1.33 | 0 | 32 | T21 | E Fox | AR300 | 2 | SH |
| ST-0669 | 2026-07-07 | 1434 | Chapel Hill Stainless | Pinson | 2026-07-07 14:12 | 15:25 | 16:40 | 1.25 | 0.67 | 30 | T21 | E Fox | HARDGOODS | 0 | HG |

… (84 more rows and more columns in the original file)
