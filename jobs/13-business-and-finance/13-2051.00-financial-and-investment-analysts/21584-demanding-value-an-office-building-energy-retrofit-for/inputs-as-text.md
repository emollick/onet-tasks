# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HBP\_Model\_Output.xlsx

[Open the file](inputs/HBP_Model_Output.xlsx) · Excel workbook, 23 KB

**Sheet: Read me**

- Hiwassee Building Performance, Inc.
- Middlebrook Exchange - parametric model output
- Job 25-118   \|   export of April 14, 2026   \|   D. Hudson
- Hourly model calibrated to metered use, September 2023 through August 2025, normalized to typical-year Knoxville weather.
- Run 00 is the building as it stands, with the 1994 chiller. Runs 01 to 32 cover every combination of the five building measures.
- In runs 01 to 32 the 1994 chiller is gone: it is replaced either by a new code-minimum machine or by the high-efficiency machine (EM-4).
- Interactions between measures are inside each run. Do not add runs together.
- Design cooling load includes a 10% margin. It is the number to size the chiller frame from.
- Peak kW is the highest 30-minute demand in the month. Electricity and gas are at the utility meters, whole building.
- Rooftop solar (EM-6) is on its own tab. It does not change building loads. All output is used in the building; no export in any month.
- The model shows no dependable reduction in billed peak from solar, so none should be taken.
- Gross floor area in the model: 131,000 sq ft.

**Sheet: Run key**

| Run | EM-1 LED lighting and controls | EM-2 Controls and ventilation reset | EM-3 Interior window inserts | Chiller | EM-5 Heat-recovery chiller | Design cooling load (tons) |
|---|---|---|---|---|---|---|
| 00 | No | No | No | Existing (1994) | No | 336 |
| 01 | No | No | No | Code-minimum | No | 336 |
| 02 | Yes | No | No | Code-minimum | No | 314 |
| 03 | No | Yes | No | Code-minimum | No | 318 |
| 04 | Yes | Yes | No | Code-minimum | No | 297 |
| 05 | No | No | Yes | Code-minimum | No | 308 |
| 06 | Yes | No | Yes | Code-minimum | No | 288 |
| 07 | No | Yes | Yes | Code-minimum | No | 292 |
| 08 | Yes | Yes | Yes | Code-minimum | No | 273 |
| 09 | No | No | No | Code-minimum | Yes | 336 |
| 10 | Yes | No | No | Code-minimum | Yes | 314 |
| 11 | No | Yes | No | Code-minimum | Yes | 318 |
| 12 | Yes | Yes | No | Code-minimum | Yes | 297 |
| 13 | No | No | Yes | Code-minimum | Yes | 308 |
| 14 | Yes | No | Yes | Code-minimum | Yes | 288 |
| 15 | No | Yes | Yes | Code-minimum | Yes | 292 |
| 16 | Yes | Yes | Yes | Code-minimum | Yes | 273 |
| 17 | No | No | No | High-efficiency (EM-4) | No | 336 |
| 18 | Yes | No | No | High-efficiency (EM-4) | No | 314 |
| 19 | No | Yes | No | High-efficiency (EM-4) | No | 318 |
| 20 | Yes | Yes | No | High-efficiency (EM-4) | No | 297 |
| 21 | No | No | Yes | High-efficiency (EM-4) | No | 308 |
| 22 | Yes | No | Yes | High-efficiency (EM-4) | No | 288 |
| 23 | No | Yes | Yes | High-efficiency (EM-4) | No | 292 |
| 24 | Yes | Yes | Yes | High-efficiency (EM-4) | No | 273 |
| 25 | No | No | No | High-efficiency (EM-4) | Yes | 336 |
| 26 | Yes | No | No | High-efficiency (EM-4) | Yes | 314 |
| 27 | No | Yes | No | High-efficiency (EM-4) | Yes | 318 |
| 28 | Yes | Yes | No | High-efficiency (EM-4) | Yes | 297 |
| 29 | No | No | Yes | High-efficiency (EM-4) | Yes | 308 |
| 30 | Yes | No | Yes | High-efficiency (EM-4) | Yes | 288 |
| 31 | No | Yes | Yes | High-efficiency (EM-4) | Yes | 292 |
| 32 | Yes | Yes | Yes | High-efficiency (EM-4) | Yes | 273 |

**Sheet: Monthly output**

| Run | Month | Electricity (kWh) | Peak demand (kW) | Natural gas (therms) |
|---|---|---|---|---|
| 00 | Jan | 116100 | 322 | 8486 |
| 00 | Feb | 106800 | 325 | 7085 |
| 00 | Mar | 125120 | 349 | 5081 |
| 00 | Apr | 134880 | 392 | 2777 |
| 00 | May | 160960 | 445 | 1487 |
| 00 | Jun | 175020 | 488 | 1194 |
| 00 | Jul | 188060 | 507 | 1102 |
| 00 | Aug | 185610 | 504 | 1105 |
| 00 | Sep | 168020 | 478 | 1286 |
| 00 | Oct | 151900 | 419 | 2553 |
| 00 | Nov | 125930 | 360 | 4491 |
| 00 | Dec | 123700 | 333 | 5964 |
| 01 | Jan | 114890 | 319 | 8486 |
| 01 | Feb | 105360 | 321 | 7085 |
| 01 | Mar | 122280 | 341 | 5081 |
| 01 | Apr | 129650 | 376 | 2777 |
| 01 | May | 152470 | 420 | 1487 |
| 01 | Jun | 163330 | 455 | 1194 |
| 01 | Jul | 174690 | 471 | 1102 |
| 01 | Aug | 172680 | 469 | 1105 |
| 01 | Sep | 157600 | 447 | 1286 |
| 01 | Oct | 145040 | 398 | 2553 |
| 01 | Nov | 122310 | 350 | 4491 |
| 01 | Dec | 121120 | 328 | 5964 |
| 02 | Jan | 95270 | 264 | 8953 |
| 02 | Feb | 87760 | 266 | 7475 |
| 02 | Mar | 102170 | 285 | 5361 |
| 02 | Apr | 109660 | 318 | 2930 |
| 02 | May | 130820 | 359 | 1568 |
| 02 | Jun | 141480 | 392 | 1260 |
| 02 | Jul | 151620 | 407 | 1163 |
| 02 | Aug | 149790 | 405 | 1166 |
| 02 | Sep | 136200 | 384 | 1356 |
| 02 | Oct | 123890 | 339 | 2694 |
| 02 | Nov | 102790 | 293 | 4738 |
| 02 | Dec | 101200 | 272 | 6292 |
| 03 | Jan | 108220 | 304 | 7001 |
| 03 | Feb | 99170 | 306 | 5845 |
| 03 | Mar | 114840 | 323 | 4192 |
| 03 | Apr | 121260 | 355 | 2291 |
| 03 | May | 141410 | 394 | 1226 |
| 03 | Jun | 150980 | 426 | 985 |
| 03 | Jul | 161300 | 440 | 909 |
| 03 | Aug | 159500 | 438 | 912 |
| 03 | Sep | 145850 | 418 | 1061 |
| 03 | Oct | 134760 | 375 | 2107 |
| 03 | Nov | 114690 | 331 | 3705 |
| 03 | Dec | 113800 | 311 | 4920 |
| 04 | Jan | 88640 | 249 | 7386 |
| 04 | Feb | 81610 | 250 | 6167 |
| 04 | Mar | 94810 | 267 | 4423 |
| 04 | Apr | 101420 | 297 | 2417 |
| 04 | May | 120010 | 334 | 1294 |
| 04 | Jun | 129470 | 364 | 1039 |
| 04 | Jul | 138630 | 377 | 959 |
| 04 | Aug | 137000 | 375 | 962 |
| 04 | Sep | 124750 | 356 | 1119 |
| 04 | Oct | 113820 | 315 | 2222 |
| 04 | Nov | 95280 | 275 | 3909 |

… (337 more rows in the original file)

**Sheet: Solar**

| Month | AC output (kWh) |   |
|---|---|---|
| Jan | 6900 | 120 kW DC / 96 kW AC, 10 degree tilt, ballasted |
| Feb | 8100 |   |
| Mar | 10900 |   |
| Apr | 12700 |   |
| May | 13900 |   |
| Jun | 14200 |   |
| Jul | 14300 |   |
| Aug | 13500 |   |
| Sep | 11300 |   |
| Oct | 9900 |   |
| Nov | 7300 |   |
| Dec | 6000 |   |
| Year | 129000 |   |

## HBP\_Retrofit\_Study\_Rev2.pdf

[Open the file](inputs/HBP_Retrofit_Study_Rev2.pdf) · PDF, 40 KB

```
--- page 1 of 5 ---
Hiwassee Building Performance, Inc.  |  Middlebrook Exchange  |  Job 25-118 Rev 2
Page 1
Middlebrook Exchange
Energy Retrofit Study, Revision 2
Prepared for Middlebrook Exchange Associates, L.P.
Attention: Olga Russell, Managing Partner
Prepared by Dwight Hudson, P.E.
Hiwassee Building Performance, Inc., Knoxville, Tennessee
Job 25-118  |  April 17, 2026
Summary
We recommend Package 2: LED lighting, new controls, a high-efficiency chiller and a rooftop solar array. It
costs $1,419,768 with fees, or $1,023,818 after incentives. It saves $89,000 in the first year, pays back in 11.5
years and has a 20-year net present value of $385,931. The projected ENERGY STAR score is 76, against 40
today.
Package 1 has a slightly higher net present value but does not reach 75. Package 3 reaches a higher score at
a cost we do not think the building supports.

--- page 2 of 5 ---
Hiwassee Building Performance, Inc.  |  Middlebrook Exchange  |  Job 25-118 Rev 2
Page 2
1. The building as it stands
Four stories, built 1987. Gross floor area is 131,000 square feet and rentable area is 124,600. Curtain wall with
single-glazed bronze units on the north and west faces and early double-glazed units elsewhere. Typical hours
are 7 a.m. to 6 p.m. on weekdays, with Suite 100 also open Saturday mornings.
One 1994 water-cooled centrifugal chiller serves four variable-air-volume air handlers. Two gas boilers,
re-tubed in 2021, serve hot-water reheat coils at the terminal boxes. Reheat runs all year: the air handlers hold
a fixed 55 F supply temperature, so in mild weather the boxes cool the air and then warm it again. Lighting is
T8 fluorescent with some older T12 in back-of-house areas.
The building has one electric meter and one gas meter. Baseline use is from the calibrated model, which is
within 1 percent of metered electricity and 1 percent of metered gas over the two years ending August 2025.
Baseline electricity by end use
Baseline, typical year
Amount
Electricity
1,762,100 kWh
Highest monthly demand
507 kW
Natural gas
42,611 therms
Electricity at average cost
$0.112 per kWh
Gas at average cost
$1.02 per therm
ENERGY STAR score
40
2. Measures considered
EM-1 LED lighting and controls
Replace 2,140 fixtures with LED, add occupancy and daylight controls. Less heat from lights also means less
cooling, and a little more heating. Installed cost $352,000. Saves about $9,500 a year in lamps, ballasts and lift
rental (2026 dollars).
EM-2 Controls and ventilation reset
New direct digital controls on the air handlers and 168 terminal boxes, supply-temperature and static-pressure
reset, carbon-dioxide-based ventilation. Cuts fan energy, cooling and reheat. Installed cost $188,000. Adds a
software and service agreement of $3,200 a year.
EM-3 Interior window inserts
Low-emissivity acrylic inserts on 17,900 square feet of glass. Reduces heating and cooling load and allows a
smaller chiller. Installed cost $611,000. No change in maintenance.

--- page 3 of 5 ---
Hiwassee Building Performance, Inc.  |  Middlebrook Exchange  |  Job 25-118 Rev 2
Page 3
EM-4 High-efficiency chiller
Replace the 1994 chiller with a variable-speed magnetic-bearing machine. Priced here at $462,600 from
Tri-Ridge Mechanical. The frame is held at 340 tons in every package, pending final selection. Cooling loads by
package are in the model output. Maintenance is the same as for a standard new machine.
EM-5 Heat-recovery chiller for reheat
A modular 60-ton heat-recovery chiller that moves heat from the chilled-water return into the reheat loop. It
displaces most of the reheat gas and uses more electricity. The existing boilers stay for cold mornings.
Installed cost $318,000, plus $4,600 a year in maintenance. The condenser-water tie-in is made during the
main chiller changeover. Energy payback is over 20 years, so we have not carried it into a package.
EM-6 Rooftop solar
A 120 kW DC (96 kW AC) ballasted array on the main roof, 129,000 kWh a year, all used in the building.
Installed cost $312,000 on the roof as it stands. Cleaning and inverter reserve $2,400 a year. The roof
membrane dates from 2009.
3. Savings by measure
Each line is the measure on its own against the building as it stands, priced at average utility cost.
Measure
Installed cost
kWh saved
Therms saved
First-year savings
Simple payback
EM-1 LED lighting
$352,000
253,790
-2,345
$35,500
9.9 years
EM-2 Controls
$188,000
124,110
7,457
$21,500
8.7 years
EM-3 Window inserts
$611,000
51,260
3,623
$9,400
65.0 years
EM-4 Chiller
$462,600
156,860
0
$17,600
26.3 years
EM-5 Heat recovery
$318,000
-149,920
31,341
$15,200
20.9 years
EM-6 Solar
$312,000
129,000
0
$14,400
21.7 years
First-year savings for EM-1 include $9,500 of lighting maintenance.
4. Packages
Package 1
Package 2 (recommended)
Package 3
Measures
EM-1, 2, 4
EM-1, 2, 4, 6
EM-1, 2, 3, 4, 6
Installed cost
$1,002,600
$1,314,600
$1,925,600
Design and management, 8%
$80,208
$105,168
$154,048
Section 179D deduction
($242,350)
($242,350)
($242,350)
Solar tax credit, 30%
-
($93,600)
($93,600)
Utility rebate
($60,000)
($60,000)
($60,000)
Net cost
$780,458
$1,023,818
$1,683,698
First-year savings
$74,600
$89,000
$98,400
Simple payback
10.5 years
11.5 years
17.1 years
20-year net present value
$401,196
$385,931
($125,055)
Projected ENERGY STAR score
69
76
79
First-year savings are the sum of the measure savings in section 3. Net present value is at 6 percent over 20 years with savings rising 4
percent a year, first savings one year after the outlay. The 179D figure is $5.00 per gross square foot at a 37 percent rate. Rebate is
taken at the program maximum. No contingency is included.

--- page 4 of 5 ---
Hiwassee Building Performance, Inc.  |  Middlebrook Exchange  |  Job 25-118 Rev 2
Page 4
5. ENERGY STAR score
The table gives the score for this building at its present hours, worker density, computers and typical weather.
Read between lines by straight-line interpolation. Package scores use whole-building output from the model.
Solar output is taken as a reduction in purchased electricity.
Source EUI (kBtu per gross sq ft a year)
ENERGY STAR score
183
30
172.5
35
163.5
40
155
45
147.5
50
140.5
55
134
60
127.5
65
120.5
70
114
75
106.5
80
97.5
85
86.5
90
71
95
6. How the model has held up
First full year after completion, whole-building metered savings as a share of modeled savings, both measured
against use before the project. All seven are office projects we modeled with the same software.
Project
Gross sq ft
Finished
Metered / modeled
Maryville civic offices
58,000
2019
101%
Cedar Bluff office park, Bldg C
74,000
2020
94%
Oak Ridge engineering center
142,000
2021
85%
Papermill Drive medical offices
66,000
2022
96%
Alcoa administration building
91,000
2022
93%
Downtown bank tower, floors 2-11
188,000
2023
98%
Turkey Creek corporate offices
117,000
2024
92%
The Oak Ridge shortfall was traced to a control sequence left in override for most of the year.
7. Schedule
Durations below hold for any combination of measures. Work can run side by side unless noted.
Step
Duration
Note
Design, permits, submittals
8 weeks
From owner authorization. All measures. No equipment
is ordered until this is done.
EM-1 lighting
3 weeks supply, 14 weeks install
Nights and weekends
EM-2 controls
18 weeks
Includes EM-5 points if selected
EM-3 window inserts
10 weeks supply, 20 weeks install
Suite by suite
EM-4 chiller, either efficiency
26 weeks factory, 3 weeks changeover
Building has no central cooling during changeover

--- page 5 of 5 ---
Hiwassee Building Performance, Inc.  |  Middlebrook Exchange  |  Job 25-118 Rev 2
Page 5
Step
Duration
Note
EM-5 heat recovery
24 weeks factory, 6 weeks install
Last week overlaps chiller start-up
EM-6 solar
Interconnection study 24 weeks,
supply and install 20 weeks, utility
witness test 6 weeks
Utility will not start its study until permit drawings are
filed
Commissioning
4 weeks
After the last mechanical item
Our Package 2 schedule assumes owner authorization in October 2026:
Milestone
Date
Design complete, equipment ordered
Early December 2026
Lighting and controls complete
June 2027
Chiller changeover, held for the low-load season so no temporary cooling is needed
December 2027 to January 2028
Solar installed, after crane work for the chiller is finished
February 2028
Solar utility witness test and start of operation
March 2028
Project close-out
April 2028
8. Other prices obtained
Item
Price
Note
Temporary chiller, six weeks with hookup
$46,000
Needed if the changeover falls between April
15 and October 31
Licensed-professional site visit and verification for ENERGY
STAR certification
$6,500
Per application
First-year metering, monthly tracking and fault reports
$9,500
Recommended if a score is the goal
9. Limits of this study
We have not reviewed the leases, the mortgage or the partnership's tax position. Costs are contractor budget
prices good to plus or minus 10 percent, except the chiller, which is quoted. Savings are estimates and are not
guaranteed.
```

## HVUB\_Rates\_and\_Rebate.pdf

[Open the file](inputs/HVUB_Rates_and_Rebate.pdf) · PDF, 4 KB

```
--- page 1 of 2 ---
Holston Valley Utilities Board  |  Commercial rate and program sheets
Page 1
Holston Valley Utilities Board
Rate and program sheets for commercial customers
Excerpt supplied for account 4471-20093, Middlebrook Exchange. Rates took effect October 1, 2025 and
remain in force.
Schedule GS-2, General Service, demand over 50 kW
Charge
Rate
Customer charge
$215.00 a month
Demand, first 50 kW of billing demand
No charge
Demand over 50 kW, June through September
$16.38 per kW
Demand over 50 kW, December through March
$15.60 per kW
Demand over 50 kW, April, May, October and November
$15.12 per kW
Energy, first 15,000 kWh in the month
$0.1094 per kWh
Energy, all additional kWh
$0.0657 per kWh
Billing demand is the highest 30-minute demand in the month, but not less than 75 percent of the highest
30-minute demand recorded in the preceding eleven months.
Energy charges include the fuel cost adjustment. State sales tax is not shown because building service at this
account is billed under an exemption certificate.
Schedule G-2, Commercial Gas
Charge
Rate
Customer charge
$62.00 a month
First 300 therms in the month
$1.214 per therm
All additional therms
$0.986 per therm
Customer-owned generation
Output used on the premises reduces metered energy. Output sent to the grid is credited at the avoided-cost
rate, $0.0291 per kWh. An interconnection study is required above 50 kW.

--- page 2 of 2 ---
Holston Valley Utilities Board  |  Commercial rate and program sheets
Page 2
Business Efficiency Rebate, program year 2026-27
What it pays. $0.08 for each kWh of first-year electric savings from the whole project, measured against the
building's use before the project. Measures that raise electric use are netted against the rest.
Limits. No more than $60,000 for each account in a program year. Customer-owned generation is not eligible.
Gas savings are not eligible.
How to apply. Submit the engineer's savings calculation and contractor quotes. HVUB answers within 20
business days. Equipment ordered before HVUB issues a reservation letter is not eligible. Reservations last 18
months.
Payment. By check about 90 days after the final inspection and invoices are accepted.
```

## Lease\_Abstracts.docx

[Open the file](inputs/Lease_Abstracts.docx) · Word document, 39 KB

Prepared by Emma Jordan, Third Creek Realty Counsel, LLC. August 21, 2026. Taken from the signed leases and amendments in our file. Rents are on the rent roll. The wording of the two standard forms is at the back.

#### Tenant by tenant

##### Suite 100. Smoky Vista Orthopaedic Associates, P.C.

| **Rentable area** | 22,400 square feet                                                                                                    |
|-------------------|-----------------------------------------------------------------------------------------------------------------------|
| **Form**          | Form A, net version, signed November 2011                                                                             |
| **Term**          | January 1, 2012 to December 31, 2036                                                                                  |
| **Expenses**      | Pays its share of all Operating Expenses each year, from the first dollar. Monthly estimates with a year-end true-up. |
| **Capital items** | Form A section 6.2 unchanged                                                                                          |
| **Options**       | One five-year extension at market rent                                                                                |
| **Other**         | Landlord must keep exam rooms between 68 F and 74 F during clinic hours. Two-day notice for any cooling outage.       |

##### Suite 120. Norris Basin Title Co.

| **Rentable area** | 6,400 square feet                                               |
|-------------------|-----------------------------------------------------------------|
| **Form**          | Form A, gross version, signed October 2012                      |
| **Term**          | January 1, 2013 to December 31, 2027                            |
| **Expenses**      | Pays its share of Operating Expenses above the Base Year amount |
| **Base Year**     | 2013                                                            |
| **Capital items** | Form A section 6.2 unchanged                                    |
| **Options**       | None. Tenant has asked for a proposal on the current form.      |

##### Suite 130. Ridgeline Staffing, Inc.

| **Rentable area** | 3,100 square feet                                                  |
|-------------------|--------------------------------------------------------------------|
| **Form**          | Two-page short form                                                |
| **Term**          | January 1, 2023 to December 31, 2027                               |
| **Expenses**      | Rent is flat and all-inclusive. No expense provisions of any kind. |
| **Options**       | None                                                               |

##### Suite 200. Pruett, Lindsey & Cate, PLLC

| **Rentable area** | 14,700 square feet                                                                                                               |
|-------------------|----------------------------------------------------------------------------------------------------------------------------------|
| **Form**          | Form A, gross version, signed August 2013                                                                                        |
| **Term**          | January 1, 2014 to December 31, 2029                                                                                             |
| **Expenses**      | Pays its share of Operating Expenses above the Base Year amount                                                                  |
| **Base Year**     | 2014                                                                                                                             |
| **Capital items** | Form A section 6.2 unchanged. Tenant is a law firm and audited the 2022 reconciliation. It recovered \$2,118 for a capital item. |
| **Options**       | One five-year extension at market rent on the then-current form                                                                  |

##### Suite 220. Surety Ridge Underwriters, Inc.

| **Rentable area** | 11,900 square feet                                              |
|-------------------|-----------------------------------------------------------------|
| **Form**          | Form A, gross version, signed September 2017                    |
| **Term**          | January 1, 2018 to December 31, 2031                            |
| **Expenses**      | Pays its share of Operating Expenses above the Base Year amount |
| **Base Year**     | 2018                                                            |
| **Capital items** | Form A section 6.2 unchanged                                    |
| **Options**       | None                                                            |

##### Suite 240. Loudon Telecom Services, LLC

| **Rentable area** | 5,000 square feet                                                         |
|-------------------|---------------------------------------------------------------------------|
| **Form**          | Form B, net version, signed October 2020                                  |
| **Term**          | January 1, 2021 to December 31, 2030                                      |
| **Expenses**      | Pays its share of all Operating Expenses each year, from the first dollar |
| **Capital items** | Form B section 6.3(k) applies                                             |
| **Options**       | None                                                                      |

##### Suite 300. Keystone Ferry Payroll Services, Inc.

| **Rentable area** | 8,300 square feet                                                |
|-------------------|------------------------------------------------------------------|
| **Form**          | Form B, gross version, signed November 2020                      |
| **Term**          | January 1, 2021 to December 31, 2028                             |
| **Expenses**      | Pays its share of Operating Expenses above the Base Year amount  |
| **Base Year**     | 2021                                                             |
| **Capital items** | Form B section 6.3(k) applies                                    |
| **Options**       | One three-year extension at market rent on the then-current form |

##### Suite 320. Hardin Creek Behavioral Health, Inc.

| **Rentable area** | 7,100 square feet                                                                                        |
|-------------------|----------------------------------------------------------------------------------------------------------|
| **Form**          | Form A, gross version, signed December 2014. First amendment 2019. Second amendment signed October 2024. |
| **Term**          | January 1, 2015, extended by the second amendment to December 31, 2032                                   |
| **Expenses**      | Pays its share of Operating Expenses above the Base Year amount                                          |
| **Base Year**     | 2025\. The second amendment moved it from 2015.                                                          |
| **Capital items** | The second amendment says "except as amended here, the Lease continues on its existing terms."           |
| **Options**       | None                                                                                                     |

##### Suite 340. Tellico Actuarial Group, Inc.

| **Rentable area** | 5,200 square feet                                               |
|-------------------|-----------------------------------------------------------------|
| **Form**          | Form B, gross version, signed November 2021                     |
| **Term**          | January 1, 2022 to December 31, 2029                            |
| **Expenses**      | Pays its share of Operating Expenses above the Base Year amount |
| **Base Year**     | 2022                                                            |
| **Capital items** | Form B section 6.3(k) applies                                   |
| **Options**       | None                                                            |

##### Suite 400. Obed River Environmental, LLC

| **Rentable area**    | 31,200 square feet                                                                                                                                                                                                                                                        |
|----------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Form**             | Negotiated lease on the tenant's paper, signed July 2018                                                                                                                                                                                                                  |
| **Term**             | January 1, 2019 to December 31, 2028                                                                                                                                                                                                                                      |
| **Rent**             | One all-in figure. It contains an operating component, \$10.10 per square foot in 2026, which rises 3.0 percent every January 1.                                                                                                                                          |
| **Expenses**         | No reconciliation to actual cost in either direction. Landlord furnishes all services and utilities.                                                                                                                                                                      |
| **Option**           | Section 31. One extension of eight years, to December 31, 2036. Written notice by September 30, 2028. All-in rent is \$24.60 per square foot in 2029 and rises 2.5 percent a year. The operating component stays inside that figure and there is still no reconciliation. |
| **Option allowance** | Landlord pays a \$10.00 per square foot refresh allowance and a commission of \$4.00 per square foot on the extension                                                                                                                                                     |
| **Other**            | If the option is not exercised, tenant has no holdover right beyond 60 days                                                                                                                                                                                               |

Suite 310, 9,300 square feet, is vacant.

#### Standard form wording

##### Both forms, sections 5 and 6.1

Tenant's Share is the rentable area of the Premises divided by 124,600, whether or not the Building is fully leased. Operating Expenses are not adjusted for vacancy.

In the gross version, Tenant pays Tenant's Share of the amount by which Operating Expenses for a calendar year exceed Operating Expenses for the Base Year. If they are less than the Base Year amount, nothing is due and no credit is given.

Operating Expenses means all costs of operating, maintaining and repairing the Building, in one pool, including taxes, insurance, utilities, services and management. Operating Expenses for the Base Year are determined on the same definitions as later years.

##### Form A (used until 2019), section 6.2

Operating Expenses shall not include capital expenditures of any kind, depreciation, amortization, or interest.

##### Form B (current form, used from 2020), section 6.3(k)

Operating Expenses include the cost of capital improvements made after the Commencement Date that reduce Operating Expenses. The cost is charged in level annual payments over fifteen years with interest at eight percent. It is taken net of rebates and tax credits received by Landlord, and it excludes what Landlord would have spent to replace worn-out equipment with equipment of the same capacity and ordinary efficiency. The amount charged in any year may not exceed the reduction in Operating Expenses that the improvements produce in that year, as certified by a licensed engineer. A charge for an improvement in service during the Base Year is included in Operating Expenses for the Base Year.

## Lender\_Reserve\_Letter\_2026-09-08.pdf

[Open the file](inputs/Lender_Reserve_Letter_2026-09-08.pdf) · PDF, 3 KB

```
Cumberland Plateau Savings Bank  |  Loan 70-11846
Page 1
Cumberland Plateau Savings Bank
Commercial Loan Servicing
September 8, 2026
Middlebrook Exchange Associates, L.P.
Attention: Olga Russell
Loan 70-11846. Replacement reserve and request for consent.
Dear Ms. Russell,
You asked three things. Our answers follow.
1. What is in the reserve. The replacement reserve stood at $431,000.00 on August 31, 2026. The loan
agreement requires at least $50,000 to stay in the account at all times. The rest may be drawn for Scheduled
Replacements, at actual cost, on paid invoices. A higher-efficiency version of a scheduled item counts as that
item. Your monthly deposit of $6,500 continues and is committed to later items on the schedule.
Scheduled Replacement
Year
Budget
Main chiller
2027
$445,000
Cooling tower fill and fans
2029
$38,000
Roof membrane, main roof
2030
$465,000
Elevator controls, two cars
2032
$310,000
2. Clean-energy assessment financing. The bank does not consent to a C-PACE assessment on the
property. The assessment would rank ahead of our lien. This was decided in credit committee on September
2 and is final.
3. Further advance. We are not able to increase the loan before maturity in January 2035. Other borrowing
secured by the property or by partnership interests is prohibited by section 6.4.
Projects paid from the reserve and from partner contributions do not need our consent if they do not reduce
leased area. Please send plans before work starts.
Yours truly,
Yolanda Abebe
Vice President, Commercial Loan Servicing
```

## Obed\_River\_Letter\_2026-08-27.pdf

[Open the file](inputs/Obed_River_Letter_2026-08-27.pdf) · PDF, 3 KB

```
Obed River Environmental, LLC
Page 1
Obed River Environmental, LLC
Corporate Real Estate
Suite 400, Middlebrook Exchange, Knoxville, Tennessee
August 27, 2026
Olga Russell, Managing Partner
Middlebrook Exchange Associates, L.P.
Suite 400, 31,200 rentable square feet. Renewal option under section 31 of our lease.
Dear Ms. Russell,
You asked where we stand on the renewal. Our current term ends December 31, 2028. The option to
extend for eight years, through December 31, 2036, requires our written notice no later than September 30,
2028.
In May our parent company adopted a leased-space policy that applies to every lease or renewal over
20,000 square feet. We may not exercise a renewal unless the building holds a current ENERGY STAR
certification, listed in the EPA's public registry, on the day notice is given. A projected score, an
application in progress or a different green rating does not meet the policy. I have asked whether
exceptions are possible and was told no.
We like the building and our staff do not want to move. If the certification is in place, we expect to
exercise the option on the terms already in the lease. I should be clear that this letter describes our policy
and present intentions. It does not amend the lease or commit us to renew.
If ownership would like to discuss the lease itself ahead of the notice date, I am authorized to have that
conversation.
Sincerely,
Terry Estrada
Director of Corporate Real Estate
```

## Operating\_Expense\_History.xlsx

[Open the file](inputs/Operating_Expense_History.xlsx) · Excel workbook, 10 KB

**Sheet: Operating expenses**

| Middlebrook Exchange - Operating Expenses as defined in the leases, calendar years |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: year-end tenant reconciliations. Landlord-only costs (leasing, debt service, capital) are excluded. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 budget |
| Real estate taxes | 179239 | 187862 | 189147 | 195712 | 205131 | 221103 | 229737 | 213099 | 226323 | 240102 | 255086 | 253551 | 264353 | 274100 |
| Insurance | 45712 | 47340 | 48763 | 52007 | 55929 | 52054 | 55459 | 58219 | 61708 | 61307 | 66152 | 62195 | 71057 | 70100 |
| Janitorial and waste | 154890 | 147747 | 158187 | 170799 | 164695 | 170413 | 181841 | 179964 | 176822 | 200478 | 201209 | 213684 | 208178 | 225000 |
| Repairs and maintenance | 103311 | 101233 | 111910 | 106879 | 119110 | 121300 | 118545 | 123543 | 130363 | 134511 | 143798 | 152202 | 154316 | 153800 |
| Elevators and life safety | 30263 | 33647 | 32268 | 36584 | 35318 | 39283 | 37639 | 38175 | 40052 | 41928 | 45378 | 47016 | 44237 | 48100 |
| Grounds and snow | 34385 | 32991 | 32851 | 37090 | 38614 | 39036 | 39382 | 36947 | 42144 | 43289 | 44815 | 47202 | 48483 | 49200 |
| Security | 27357 | 30056 | 31364 | 31320 | 32800 | 32706 | 35206 | 31805 | 34997 | 38296 | 39337 | 39542 | 41691 | 42900 |
| Water and sewer | 28852 | 30664 | 32553 | 32139 | 33164 | 36995 | 34988 | 33284 | 39768 | 37578 | 40072 | 43219 | 42406 | 45000 |
| Management and administration | 94201 | 95067 | 93364 | 94864 | 100326 | 104309 | 110515 | 113786 | 109307 | 120053 | 126011 | 130287 | 137733 | 138100 |
| Electricity | 154228 | 157120 | 158084 | 162903 | 161939 | 168687 | 171579 | 154228 | 164831 | 184110 | 186616 | 188929 | 192785 | 199000 |
| Natural gas | 34662 | 39673 | 33409 | 30903 | 32574 | 35914 | 33409 | 29650 | 37585 | 50948 | 40926 | 39673 | 41761 | 44000 |
| Total | 887100 | 903400 | 921900 | 951200 | 979600 | 1021800 | 1048300 | 1012700 | 1063900 | 1152600 | 1189400 | 1217500 | 1247000 | 1289300 |
| Per rentable sq ft (124,600) | 7.1196 | 7.2504 | 7.3989 | 7.634 | 7.862 | 8.2006 | 8.4133 | 8.1276 | 8.5385 | 9.2504 | 9.5457 | 9.7713 | 10.008 | 10.3475 |

**Sheet: Manager notes**

- Notes from Amber Gutierrez, property manager, September 3, 2026
- Main chiller. 1994 machine, refrigerant no longer made. Second compressor rebuild in June cost \$31,400. Tri-Ridge will not warrant another. I need it out of here after the 2027 cooling season whatever the partners decide about the rest.
- Boilers. Re-tubed in 2021 and fine. Nothing planned for them before 2036. If the heat-recovery unit goes in they stay as backup.
- Meters. One electric meter and one gas meter for the whole building. No tenant submeters.
- 2020 and 2021. Building was half empty for months. Cleaning and utilities were low and nobody grossed them up.
- Suite 310. Vacant since November 2023. We heat, cool and light it at the same setpoints as everyone else because it shares air handlers.
- Lighting. We spent about \$9,500 last year on lamps, ballasts and the lift. That is the figure Dwight used.
- Window inserts. Tenants on 2 and 3 asked what happens to their blinds. No answer yet.
- Budget for 2026 assumes the old chiller and current utility rates.

## Project\_Evaluation\_Standards.docx

[Open the file](inputs/Project_Evaluation_Standards.docx) · Word document, 37 KB

Middlebrook Exchange Associates, L.P. Adopted by the partners March 2019. Revised January 22, 2026. Kept by Katherine Begay, CPA.

##### What these are for

Any project over \$100,000 that comes to a partner vote is measured the same way, so that partners can compare one with another.

##### Timing

All project spending is dated December 31 of the year the work is done. The first year of benefits is the next calendar year. Benefits that arrive during the construction year are ignored.

Annual amounts are dated December 31. Rebates are dated December 31 of the first benefit year.

##### Rates

Discount rate: 9.5 percent.

Utility prices: up 2.5 percent a year from the rate sheets in force in 2026.

All other operating costs, including maintenance: up 3.0 percent a year from 2026.

##### Holding period and sale

The partners expect to sell on December 31, 2034. Sale value is 2034 net operating income divided by 8.25 percent, less 3 percent selling cost. Count a project's effect on sale value the same way.

##### Project cost

Add 8 percent for design and management and 7 percent for contingency to every installed price, including ordinary replacements. Do not add them to rentals, fees or testing.

##### Leases

Assume every lease that expires during the holding period is renewed on the current standard form, gross version, at market rent, with the first calendar year of the new term as its Base Year. A lease that has its own option terms follows those terms. Assume vacant space stays vacant. Market gross rent does not change with what the building costs to run.

##### Tax

Results are before the partners' own income taxes. A federal credit or deduction the project qualifies for may be counted, deductions at a combined 37 percent rate.

##### Reporting

Show net present value to the partnership. Show partner money required. State what would change the answer.

## Rent\_Roll\_Sept\_2026.xlsx

[Open the file](inputs/Rent_Roll_Sept_2026.xlsx) · Excel workbook, 8 KB

**Sheet: Rent roll**

| Middlebrook Exchange, Middlebrook Pike, Knoxville, TN - rent roll as of September 1, 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Suite | Tenant | Rentable sq ft | Share of building | Lease form | Current term began | Expires | 2026 rent per sq ft | 2026 annual rent | Rent steps |
| 100 | Smoky Vista Orthopaedic Associates, P.C. | 22400 | 0.1798 | Form A, net | 2012-01-01 | 2036-12-31 | 17.85 | 399840 | 2.0% a year |
| 120 | Norris Basin Title Co. | 6400 | 0.0514 | Form A, gross | 2013-01-01 | 2027-12-31 | 22.1 | 141440 | \$0.40 a year |
| 130 | Ridgeline Staffing, Inc. | 3100 | 0.0249 | Short form, flat | 2023-01-01 | 2027-12-31 | 23.75 | 73625 | None |
| 200 | Pruett, Lindsey &amp; Cate, PLLC | 14700 | 0.118 | Form A, gross | 2014-01-01 | 2029-12-31 | 22.4 | 329280 | \$0.45 a year |
| 220 | Surety Ridge Underwriters, Inc. | 11900 | 0.0955 | Form A, gross | 2018-01-01 | 2031-12-31 | 22.75 | 270725 | \$0.45 a year |
| 240 | Loudon Telecom Services, LLC | 5000 | 0.0401 | Form B, net | 2021-01-01 | 2030-12-31 | 15.6 | 78000 | 2.0% a year |
| 300 | Keystone Ferry Payroll Services, Inc. | 8300 | 0.0666 | Form B, gross | 2021-01-01 | 2028-12-31 | 23.2 | 192560 | \$0.50 a year |
| 310 | VACANT | 9300 | 0.0746 |   |   |   |   | 0 |   |
| 320 | Hardin Creek Behavioral Health, Inc. | 7100 | 0.057 | Form A, gross (2nd amendment) | 2015-01-01 | 2032-12-31 | 23.6 | 167560 | \$0.50 a year |
| 340 | Tellico Actuarial Group, Inc. | 5200 | 0.0417 | Form B, gross | 2022-01-01 | 2029-12-31 | 23.45 | 121940 | \$0.50 a year |
| 400 | Obed River Environmental, LLC | 31200 | 0.2504 | Negotiated, gross | 2019-01-01 | 2028-12-31 | 23.1 | 720720 | See abstract |
|   | Total | 124600 | 1 |   |   |   |   | 2495690 |   |
| Share of building uses a fixed denominator of 124,600 rentable sq ft in every lease. There is no gross-up for vacancy. |   |   |   |   |   |   |   |   |   |
| All terms were aligned to December 31 expirations in the 2017 refinancing. |   |   |   |   |   |   |   |   |   |

## Reynolds\_Leasing\_Opinion\_2026-09-10.docx

[Open the file](inputs/Reynolds_Leasing_Opinion_2026-09-10.docx) · Word document, 37 KB

#### Reynolds & Tate Commercial

September 10, 2026

Olga Russell  
Middlebrook Exchange Associates, L.P.

Re: leasing opinion, Middlebrook Exchange

Olga,

Here is what I would count on for leasing.

If Obed River leaves. Plan on Suite 400 being empty for all of 2029. A full floor does not come along often out here and it may have to be split. A new tenant would want about \$26.00 a foot in improvements, and commissions would run \$8.00 a foot. While it is dark you would save about \$2.10 a foot on cleaning, supplies and utilities. Once it is leased again, I would expect the new tenant to pay about what Obed River would have paid under its option, all in, so I would not model a lasting rent difference. Improvements and commissions for either case fall in 2029.

How likely are they to stay? Terry tells me the staff like it and I believe him. I also know they toured two buildings in Hardin Valley in July, and one of those is already certified. I would not put a number on it.

Everyone else. Small tenants in this building renew. Assume they stay at market on your current form. Suite 310 has been shown nine times this year without an offer.

The green premium. You asked what certification does for value. A national study I have on file puts it at 5.9 percent more rent and a capitalization rate 0.40 points lower for certified offices. On your rent roll that is real money, and I think the partners should see it. Here are the local deals I could pull, all signed in the last 18 months.

| **Building (name withheld)** | **Built** | **Certified** | **Sq ft leased** | **Starting rent, gross** |
|------------------------------|-----------|---------------|------------------|--------------------------|
| Hardin Valley 1              | 2016      | Yes           | 18,400           | \$26.40                  |
| Hardin Valley 2              | 2012      | No            | 12,900           | \$26.15                  |
| Cedar Bluff 1                | 1989      | Yes           | 9,700            | \$23.20                  |
| Cedar Bluff 2                | 1991      | No            | 11,300           | \$23.45                  |
| Weisgarber 1                 | 1986      | No            | 7,800            | \$22.90                  |
| Weisgarber 2                 | 2009      | Yes           | 15,100           | \$25.60                  |
| Turkey Creek 1               | 2018      | Yes           | 21,000           | \$26.75                  |
| Papermill 1                  | 1984      | No            | 6,200            | \$22.60                  |
| Middlebrook 1                | 1988      | No            | 8,900            | \$23.10                  |

Call me after Wednesday. I am in closings until then.

Wanda Reynolds

## TriRidge\_Chiller\_Quote\_Q-26-0871.pdf

[Open the file](inputs/TriRidge_Chiller_Quote_Q-26-0871.pdf) · PDF, 3 KB

```
Tri-Ridge Mechanical Contractors, Inc.  |  Q-26-0871
Page 1
Tri-Ridge Mechanical Contractors, Inc.
Quotation Q-26-0871, revised September 2, 2026  |  Good through November 30, 2026
To: Amber Gutierrez, Middlebrook Exchange, Knoxville, TN
Re: Main chiller replacement
Installed prices. Each price includes removal and refrigerant recovery of the 1994 machine, rigging, piping and
electrical within 10 feet, start-up, one-year parts and labor, and sales tax.
Frame size (tons)
Code-minimum machine
High-efficiency machine, variable speed
280
$338,000
$401,500
300
$352,400
$419,800
320
$369,900
$441,200
340
$386,700
$462,600
Selection. Choose the smallest frame at or above the engineer's design cooling load. Frames come only in the
sizes shown. The present load of 336 tons takes a 340. We have not priced a smaller frame against any
particular package because we do not know what is going ahead.
Delivery. 26 weeks from release to the factory, either type. Changeover takes three weeks.
Change of size. Frame size can be changed without charge until release. After release the factory charges 35
percent of the machine price.
Temporary cooling is not included. See the price we gave Hiwassee for a rental unit.
Condition of the present machine. Both compressors have been rebuilt, the second in June. The tubes are
at 22 percent plugged. We would not plan on it past the 2027 cooling season.
Payment 40 percent at release, 50 percent at delivery, 10 percent at start-up.
```

## Utility\_Bills\_Sep2024-Aug2026.csv

[Open the file](inputs/Utility_Bills_Sep2024-Aug2026.csv) · CSV table, 1 KB

| billing\_month | kwh | metered\_kw | billed\_kw | electric\_charge\_usd | therms | gas\_charge\_usd |
|---|---|---|---|---|---|---|
| 2024-09 | 163560 | 482 | 482 | 18068.30 | 1321 | 1385.89 |
| 2024-10 | 147480 | 425 | 425 | 15691.73 | 2719 | 2716.79 |
| 2024-11 | 126960 | 360 | 374 | 13643.60 | 4276 | 4199.05 |
| 2024-12 | 119880 | 332 | 374 | 13343.06 | 5596 | 5455.69 |
| 2025-01 | 113760 | 317 | 374 | 12954.44 | 7928 | 7675.76 |
| 2025-02 | 106440 | 323 | 374 | 12489.62 | 7425 | 7196.90 |
| 2025-03 | 125160 | 349 | 374 | 13678.34 | 5081 | 4965.41 |
| 2025-04 | 136080 | 389 | 389 | 14441.87 | 2691 | 2690.13 |
| 2025-05 | 165720 | 452 | 452 | 17244.44 | 1558 | 1611.52 |
| 2025-06 | 177120 | 482 | 482 | 18929.36 | 1149 | 1222.15 |
| 2025-07 | 185400 | 496 | 496 | 19676.62 | 1143 | 1216.44 |
| 2025-08 | 184320 | 508 | 508 | 19797.88 | 1087 | 1163.12 |
| 2025-09 | 172680 | 482 | 482 | 18647.42 | 1196 | 1266.89 |
| 2025-10 | 149040 | 424 | 424 | 16317.31 | 2542 | 2636.81 |
| 2025-11 | 129600 | 357 | 381 | 14389.94 | 4223 | 4294.28 |
| 2025-12 | 124560 | 335 | 381 | 14217.69 | 5772 | 5821.59 |
| 2026-01 | 113040 | 318 | 381 | 13460.83 | 9037 | 9040.88 |
| 2026-02 | 108360 | 318 | 381 | 13153.35 | 6833 | 6867.74 |
| 2026-03 | 121920 | 341 | 381 | 14044.24 | 5292 | 5348.31 |
| 2026-04 | 132000 | 391 | 391 | 14698.82 | 2757 | 2848.80 |
| 2026-05 | 157680 | 447 | 447 | 17232.72 | 1410 | 1520.66 |
| 2026-06 | 176400 | 478 | 478 | 19470.62 | 1181 | 1294.87 |
| 2026-07 | 184560 | 500 | 500 | 20367.09 | 1175 | 1288.95 |
| 2026-08 | 188880 | 498 | 498 | 20618.16 | 1165 | 1279.09 |
