# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-0147\_Array\_Layout.png

[Open the file](inputs/26-0147_Array_Layout.png) · picture, 166 KB

Picture, 2210 x 1564 pixels (166 KB).

## 26-0147\_Bill\_Savings\_Run3.xlsx

[Open the file](inputs/26-0147_Bill_Savings_Run3.xlsx) · Excel workbook, 16 KB

**Sheet: Summary**

| Bill savings run, Encanto Linen &amp; Uniform Service |   |   |
|---|---|---|
| Job 26-0147   Marvin Aguilar, utility analysis   2/16/26   Run 3 (640-module layout) |   |   |
| Year 1 result | Value | Unit |
| Plant use | 1261398 | kWh |
| Solar production | 614302 | kWh |
| Solar as a share of plant use | 0.487 |   |
| Solar used on site | 529674 | kWh |
| Solar exported | 84628 | kWh |
| Share of solar used on site | 0.8622 |   |
| APS bill without solar | 173675 | \$ |
| APS bill with solar | 117555 | \$ |
| Year 1 bill savings | 56120.6 | \$ |
| Bill reduction | 0.3231 |   |
| Savings per kWh of solar | 0.0914 | \$/kWh |

**Sheet: Rates**

| Rate inputs, APS E-32 M |   |   |   |
|---|---|---|---|
| Component | Value | Unit | Note |
| Basic service charge | 64.5 | \$/month |   |
| Energy, summer (May to Oct) | 0.0912 | \$/kWh | Base energy plus adjustors, blended |
| Energy, winter (Nov to Apr) | 0.0793 | \$/kWh | Base energy plus adjustors, blended |
| Demand | 13.85 | \$/kW | On monthly 15-minute peak, blended tiers |
| Export credit | 0.0617 | \$/kWh | APS RCP rate, held for 10 years from interconnection |
| Taxes and assessments | 0.0912 | of charges | Not applied to export credit |

**Sheet: Monthly**

| Month by month, Encanto Linen &amp; Uniform Service, one APS meter |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 2025 interval data against the 371.20 kWdc production model. All dollars at APS rates in effect January 2026. |   |   |   |   |   |   |   |   |   |   |
| Month | Plant use, kWh | Solar production, kWh | Solar used on site, kWh | Solar exported, kWh | Bought from APS with solar, kWh | Peak demand today, kW | Peak demand with solar, kW | Bill without solar | Bill with solar | Savings |
| Jan | 97365 | 34508 | 30333 | 4175 | 67032 | 271 | 269 | 12591.2 | 9678.64 | 2912.6 |
| Feb | 91126 | 39416 | 34793 | 4623 | 56333 | 282 | 278 | 12217.6 | 8861.21 | 3356.4 |
| Mar | 102144 | 53843 | 45507 | 8336 | 56637 | 285 | 278 | 13216.4 | 8658.42 | 4557.94 |
| Apr | 104135 | 61349 | 52506 | 8843 | 51629 | 300 | 291 | 13615.3 | 8390.26 | 5225.08 |
| May | 108180 | 67679 | 57051 | 10628 | 51129 | 311 | 303 | 15536.4 | 9082.14 | 6454.22 |
| Jun | 110666 | 66141 | 56319 | 9822 | 54347 | 320 | 315 | 15919.8 | 9633.47 | 6286.31 |
| Jul | 118597 | 64494 | 56123 | 8371 | 62474 | 339 | 333 | 16996.2 | 10803.8 | 6192.39 |
| Aug | 119164 | 58833 | 51012 | 7821 | 68152 | 335 | 335 | 16992.2 | 11433 | 5559.14 |
| Sep | 109448 | 52640 | 45291 | 7349 | 64157 | 319 | 299 | 15783.5 | 10520.5 | 5262.94 |
| Oct | 109579 | 46551 | 41643 | 4908 | 67936 | 300 | 300 | 15509.3 | 11062.3 | 4447.03 |
| Nov | 92727 | 36069 | 30396 | 5673 | 62331 | 285 | 284 | 12401.5 | 9406.12 | 2995.37 |
| Dec | 98267 | 32779 | 28700 | 4079 | 69567 | 286 | 277 | 12896 | 10024.8 | 2871.16 |
| Year | 1261398 | 614302 | 529674 | 84628 | 731724 |   |   | 173675 | 117555 | 56120.6 |

(1 chart on this sheet)

**Sheet: Notes**

- Notes
- Usage is 12 full calendar months, January to December 2025, hourly from the APS interval download Scott Robertson authorized.
- The account is one meter on E-32 M. Monthly peaks run from 271 to 339 kW, inside the 101 to 400 kW band, so the plan does not change with solar.
- Most savings are energy charges. Demand moves very little: the plant peaks on hot afternoons and one passing cloud sets the month. I would not sell this as a demand play.
- Exports are mostly Sundays, when the plant is closed, and spring middays.
- Runs 1 and 2 were for the 616-module layout and the canopy. Both are superseded.
- Production by month comes from Arjun's report dated 2/13/26 and matches it.

## 26-0147\_Design\_Report.pdf

[Open the file](inputs/26-0147_Design_Report.pdf) · PDF, 492 KB

```
--- page 1 of 3 ---
Tolliver Hayes Roofing & Solar   Job 26-0147   Preliminary, not for construction
Page 1
Preliminary design report
Job 26-0147, Encanto Linen & Uniform Service, 3940 W. Catalina Industrial Dr., Phoenix, AZ 85019
Arjun Foster, PV design. February 13, 2026. Replaces the 616-module layout of January 30.
System
Item
Value
DC size
371.20 kWdc (640 modules x 580 W)
AC size
300 kWac (5 inverters x 60 kW)
DC/AC ratio
1.24
Strings
40 strings of 16 modules, 8 strings per inverter
Tilt and azimuth
10 degrees, 180 degrees (due south)
Year 1 production
614,302 kWh
Specific yield
1,655 kWh per kWdc
Degradation
0.5% per year after year 1
Connection
Supply side, 480 V three phase, at existing 1,200 A main gear, 500 A fused service-rated
disconnect
Equipment
Qty
Item
Key data
Manufacturer warranty
640
Module, Meridian Solar
MS-580-144T
580 W, 22.5% efficient, 144 half-cell TOPCon,
89.7 x 44.6 in., 62 lb. Assembled in Texas
12 years product. 30 years
output, at least 87.4% at
year 30
5
Inverter, Corvane CT-60-480
60 kWac, 480 V, 98.2% CEC, UL 1741-SB,
rapid shutdown with a receiver at each
module
10 years
1 lot
Racking, Flatline FR-10
Ballasted, 10 degree, aluminum and
galvanized steel, TPO slip sheets
20 years
1
Monitoring gateway,
revenue-grade meter, weather
station
Cell modem, customer web login
5 years hardware, 10 years
data plan

--- page 2 of 3 ---
Tolliver Hayes Roofing & Solar   Job 26-0147   Preliminary, not for construction
Page 2
Production by month
Month
kWh
Month
kWh
January
34,508
July
64,494
February
39,416
August
58,833
March
53,843
September
52,640
April
61,349
October
46,551
May
67,679
November
36,069
June
66,141
December
32,779
Year
614,302
Jan
Feb
Mar
Apr
May
Jun
Jul
Aug
Sep
Oct
Nov
Dec
0
20000
40000
60000
Loss assumptions
Loss
Value
Soiling (two washes a year; lint from the dryer exhausts included)
4.0%
Shading: RTUs, exhaust curbs, row to row
1.8%
Mismatch and module quality
1.5%
DC and AC wiring
2.0%
Inverter efficiency and clipping
2.3%
Availability
1.5%
Temperature losses are modelled hour by hour with TMY weather for Phoenix Sky Harbor. The figure is a typical-year
estimate. A cloudy or dusty year can run about 5% below it.
Roof and structure
The array sits on Section B only, the south 37,200 sf. Section A is left alone. Average array load is 5.7 psf including
ballast. Our structural engineer reviewed the 1998 joist drawings and the roof with a new recover on it, and found 7.5
psf of reserve capacity in Section B. No reinforcement is needed. A stamped letter comes with the permit set.
There are no racking penetrations through the membrane. Six feet is kept clear at roof edges, and 4 ft aisles split the
array for Phoenix Fire access. All 14 skylights have clear space on every side.
Electrical
The bus rule does not leave room for a load-side breaker on the existing gear, so we connect on the supply side, ahead
of the main. That needs APS to open the service for part of one day. Inverters stop within seconds when APS power is
lost, as the code requires. The system has no battery and will not run the plant in an outage.

--- page 3 of 3 ---
Tolliver Hayes Roofing & Solar   Job 26-0147   Preliminary, not for construction
Page 3
Array layout, sheet PV-1
Full-size image: 26-0147_Array_Layout.png
```

## 26-0147\_Estimate\_Rev2.xlsx

[Open the file](inputs/26-0147_Estimate_Rev2.xlsx) · Excel workbook, 17 KB

**Sheet: Recap**

| Estimate recap |   |   |   |   |
|---|---|---|---|---|
| Job 26-0147  \|  Encanto Linen &amp; Uniform Service, 3940 W. Catalina Industrial Dr., Phoenix 85019 |   |   |   |   |
| Estimator: Hiroshi Vandenberg   Rev 2, 2/17/26   For: Minh Stephens / Samantha Herrera |   |   |   |   |
| Item | Description | Sell price | Status | Note |
| S | Solar base bid: 371.20 kWdc rooftop PV, complete and commissioned | 748500 | In price | All solar lines. Same amount for the tax calcs |
| R | Roof base bid: TPO recover of Section B, 37,200 sf, 20-yr NDL | 245100 | In price | Includes 1,200 sf wet insulation allowance |
| R-1 | Skylight fall-protection screens, 14 ea | 8960 | In price | Alternate accepted by Scott R. at the 2/4 walk. Carry with the roof |
| S-1 | Lobby production display, 43 in., installed | 4250 | Option | Duane asked. Price it as an option, not in the total |
| S-2 | Employee parking shade canopy, 62 kWdc | not priced | Dropped | Duane said 2/4: not this year, maybe 2027 |
| Recurring and future items for the customer model |   |   |   |   |
| Item | Description | Amount | When | Note |
| OM | Operation and maintenance plan, per year | 5600 | Year 1 on | 2 washes, annual inspection with IR scan, monitoring response. Up 3% a year. 5-yr agreement, renewable |
| INV | Inverter replacement budget, all 5 units | 42000 | Year 15 | Future-dollar figure, do not escalate |
| Unit price: wet insulation found beyond the 1,200 sf allowance, \$5.85 per sf, removed and replaced, approved by customer before work. |   |   |   |   |
| Prices include sales and use taxes, permits, and the APS application fee. Vendor quotes hold to 3/31/26. |   |   |   |   |

**Sheet: Solar cost**

| Solar estimate - INTERNAL |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Job 26-0147  \|  Encanto Linen &amp; Uniform Service, 3940 W. Catalina Industrial Dr., Phoenix 85019  \|  371.20 kWdc / 300 kWac  \|  H. Vandenberg 2/17/26 |   |   |   |   |   |   |
| Code | Description | Qty | Unit | Unit cost | Extended | Basis / vendor quote |
| 26-01 | PV module, Meridian MS-580-144T, 580 W | 640 | ea | 214.6 | 137344 | Quote MS-11873, holds to 3/31/26 |
| 26-02 | String inverter, Corvane CT-60-480, 60 kW | 5 | ea | 7450 | 37250 | Quote 4-20991, holds to 3/31/26. 10-wk lead |
| 26-03 | Ballasted racking, Flatline FR-10, 10 deg | 640 | ea | 58.25 | 37280 | Includes wind deflectors, slip sheets |
| 26-04 | Ballast block, 4x8x16 solid cap | 2760 | ea | 3.15 | 8694 |   |
| 26-05 | DC wire, connectors, module rapid-shutdown receivers | 371.2 | kW | 105 | 38976 |   |
| 26-06 | AC panelboard and feeder, 480 V, to main gear | 1 | ls | 31840 | 31840 | 500 A feeder, 90 ft, down west wall in RMC |
| 26-07 | 500 A fused service-rated disconnect + supply-side tap | 1 | ls | 28650 | 28650 | Includes tap kit for existing gear |
| 26-08 | Monitoring, revenue-grade meter, weather station | 1 | ls | 6900 | 6900 | Cell modem, 10-yr data plan |
| 26-09 | Field labor, mechanical and electrical | 1980 | hr | 68.4 | 135432 | Crew of 7, burdened |
| 26-10 | Sunday shutdown crew, 10 hr OT | 60 | hr | 102.6 | 6156 | One shutdown |
| 26-11 | Crane and rooftop stocking | 2 | day | 4150 | 8300 | South lot, Saturday after 2 PM |
| 26-12 | Engineering, electrical + structural stamps | 1 | ls | 18600 | 18600 |   |
| 26-13 | City of Phoenix permit and inspections | 1 | ls | 8740 | 8740 |   |
| 26-14 | APS interconnection application, meter work | 1 | ls | 3250 | 3250 |   |
| 26-15 | Safety: perimeter warning line, harness, monitor | 1 | ls | 7300 | 7300 |   |
| 26-16 | Project management, submittals, closeout | 1 | ls | 26400 | 26400 | R. Tanaka |
| 26-17 | Commissioning and startup testing | 1 | ls | 5300 | 5300 |   |
| 26-18 | Freight and receiving | 1 | ls | 9450 | 9450 |   |
|   | Direct cost |   |   |   | 555862 |   |
|   | Contingency |   |   | 0.03 | 16675.9 |   |
|   | Total cost |   |   |   | 572538 |   |
|   | Gross margin |   |   | 0.235 | 175878 |   |
|   | SELL (rounded up to \$100) |   |   |   | 748500 |   |

**Sheet: Roof cost**

| Roof estimate - INTERNAL |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Job 26-0147  \|  Encanto Linen &amp; Uniform Service, 3940 W. Catalina Industrial Dr., Phoenix 85019  \|  Section B, 37,200 sf (372 sq)  \|  H. Vandenberg 2/17/26 |   |   |   |   |   |   |
| Code | Description | Qty | Unit | Unit cost | Extended | Basis |
| 07-01 | TPO membrane, 60 mil white, induction welded | 37200 | sf | 1.12 | 41664 | Incl. 7% waste |
| 07-02 | Cover board, 1/2 in. HD polyiso | 37200 | sf | 0.71 | 26412 |   |
| 07-03 | Plates, fasteners, adhesive, sealants | 37200 | sf | 0.34 | 12648 |   |
| 07-04 | Wet insulation removal and replacement allowance | 1200 | sf | 4.1 | 4920 | IR scan 2/4/26 found about 1,150 sf |
| 07-05 | Flashing: 14 skylights, 5 RTU curbs, 6 exhaust curbs | 25 | ea | 285 | 7125 |   |
| 07-06 | Parapet wall and edge metal | 820 | lf | 12.6 | 10332 |   |
| 07-07 | Base flashing at Section A wall | 310 | lf | 9.8 | 3038 |   |
| 07-08 | Walkway pads, 30 in. | 540 | lf | 11.4 | 6156 | Hatch to inverters and RTUs |
| 07-09 | Field labor, roofing | 930 | hr | 56.2 | 52266 | Crew of 8 |
| 07-10 | Dump, hoisting, protection | 1 | ls | 5900 | 5900 |   |
| 07-11 | City of Phoenix reroof permit | 1 | ls | 1480 | 1480 |   |
| 07-12 | Manufacturer inspection, 20-yr NDL warranty fee | 37200 | sf | 0.11 | 4092 |   |
|   | Direct cost |   |   |   | 176033 |   |
|   | Contingency |   |   | 0.03 | 5280.99 |   |
|   | Total cost |   |   |   | 181314 |   |
|   | Gross margin |   |   | 0.26 | 63704.9 |   |
|   | SELL (rounded up to \$100) |   |   |   | 245100 |   |

**Sheet: Scope notes**

| Scope notes for the proposal |   |   |
|---|---|---|
| Job 26-0147  \|  Encanto Linen &amp; Uniform Service, 3940 W. Catalina Industrial Dr., Phoenix 85019 |   |   |
| Trade | In / Out | Item |
| Solar | In | Modules, inverters, ballasted racking, DC and AC wiring, 500 A disconnect, supply-side connection at the existing main gear |
| Solar | In | Electrical and structural engineering, stamped drawings, City permit, APS application through permission to operate |
| Solar | In | One Sunday shutdown of up to 8 hours for the tie-in, 6 AM to 2 PM |
| Solar | In | Monitoring with a 10-year data plan, customer login, staff walkthrough at closeout |
| Solar | Out | Upgrades to the APS transformer or service if APS requires them after its review |
| Solar | Out | Repairs or code corrections to existing electrical gear, beyond our connection |
| Solar | Out | Batteries or backup power |
| Solar | Out | Generator for the plant during the shutdown |
| Roof | In | Recover of Section B over the existing modified bitumen, cover board, 60 mil TPO, all flashings and walkway pads |
| Roof | In | Removal and replacement of up to 1,200 sf of wet insulation |
| Roof | In | Screens on all 14 Section B skylights |
| Roof | Out | Any work on Section A (2019 TPO, still under warranty with another roofer) |
| Roof | Out | Roof deck repair or replacement |
| Roof | Out | Asbestos survey or abatement. Customer has the 2016 survey showing none in Section B |
| Both | In | Crane, hoisting, dumpsters, daily cleanup, safety for both crews |
| Both | Out | Work at night, and Sundays other than the one shutdown |
| Both | Out | Structural reinforcement. Our engineer checked the Section B joists and none is needed |
| Both | Out | Payment and performance bonds |

**Sheet: Schedule**

| Durations, checked with Ryan Tanaka 2/17 |   |   |   |   |   |
|---|---|---|---|---|---|
| Job 26-0147  \|  Encanto Linen &amp; Uniform Service, 3940 W. Catalina Industrial Dr., Phoenix 85019 |   |   |   |   |   |
| Week 1 starts Monday 3/30/26. Needs a signed contract by Friday 3/27/26. |   |   |   |   |   |
| Activity | First week | Last week | Starts | Ends | Note |
| Engineering and stamped drawings | 1 | 4 | 2026-03-30 | 2026-04-24 |   |
| City of Phoenix solar permit | 5 | 9 | 2026-04-27 | 2026-05-29 |   |
| APS interconnection application and approval | 3 | 10 | 2026-04-13 | 2026-06-05 |   |
| Buy and receive modules, racking, inverters | 3 | 12 | 2026-04-13 | 2026-06-19 | Inverters drive this |
| Roof recover, Section B, and skylight screens | 7 | 9 | 2026-05-11 | 2026-05-29 | Dry-in before monsoon season. Reroof permit is over the counter |
| Set racking and modules | 13 | 15 | 2026-06-22 | 2026-07-10 |   |
| Inverters, wiring, AC feeder | 14 | 17 | 2026-06-29 | 2026-07-24 |   |
| Tie-in shutdown | 17 | 17 | 2026-07-26 | 2026-07-26 | One day: Sunday 7/26/26, 6 AM to 2 PM |
| City inspection and commissioning | 18 | 18 | 2026-07-27 | 2026-07-31 |   |
| APS meter work and permission to operate | 19 | 22 | 2026-08-03 | 2026-08-28 | APS timing, not ours |
| Closeout, training, warranty package | 23 | 23 | 2026-08-31 | 2026-09-04 |   |

## Commercial\_Proposal\_Standards\_Jan2026.docx

[Open the file](inputs/Commercial_Proposal_Standards_Jan2026.docx) · Word document, 70 KB

Commercial Solar, Phoenix. January 2026 edition. Owner: Samantha Herrera. Use for every rooftop and canopy proposal over 50 kWdc.

#### 1. What goes in, in this order

1.  Cover: customer, site, date, proposal number, who prepared it

2.  Summary, one page. Price, first-year savings, payback and what we need from them. It has to make sense to someone who reads nothing else

3.  Your building and your electric use

4.  The system: size, equipment, layout drawing, production

5.  Roof work, if any

6.  Price and payment schedule

7.  Savings and cash flow, with the assumptions on the same page or the next

8.  Tax benefits

9.  Schedule

10. Warranties and service

11. What is included and what is not

12. About us and references

13. Acceptance page

#### 2. House rules

- Write to the customer, in plain words. Explain a trade term the first time, or leave it out.

- Customers never see our cost, margin, contingency, labor hours or vendor quotes. Prices go in at the level of the estimate recap.

- Show solar on its own first, with its own payback. If there is roof work, then show the two together. Never blend the roof into a solar payback without saying so.

- Production and savings are estimates. Say so next to the first number and again with the assumptions. We do not guarantee savings.

- If a number is bad news, put it in. Customers find it anyway.

- Proposal number is the job number with a P. A price is good for 30 days from the proposal date.

- Colors: navy 1F3A4D, amber E39A2D. Font: Calibri.

#### 3. Cash flow model

Same rules on every job, so that two of our proposals can be compared.

| **Item**             | **Rule**                                                                                                                                                                                                       |
|----------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Term                 | 25 years. Year 0 is the purchase. Year 1 is the first full year of operation                                                                                                                                   |
| Bill savings         | Year 1 from the utility analysis. After that, output falls 0.5% a year and APS rates rise 2.5% a year, compounded from year 1                                                                                  |
| O&M plan             | Recap price in year 1, up 3% a year, through year 25                                                                                                                                                           |
| Inverter replacement | Recap amount, in the recap year, as is                                                                                                                                                                         |
| Federal tax credit   | 30% of the solar price, in year 1                                                                                                                                                                              |
| Federal depreciation | 100% bonus, in year 1. Solar price x 85% x the customer's federal tax rate                                                                                                                                     |
| Roof                 | Added to year 0 in the combined view. No credit, no depreciation and no savings shown for it                                                                                                                   |
| Leave out            | State tax effects, resale value, tax on the bill savings, deduction of O&M or loan interest. List these as left out                                                                                            |
| Payback              | When running cash flow first turns positive for good. Straight line within the year, one decimal                                                                                                               |
| IRR and NPV          | Annual cash flows, years 0 to 25, year 0 not discounted. Use the customer's discount rate if they gave one, otherwise 8%. IRR is for the cash view only, since a loan leaves almost nothing invested in year 0 |
| Loan view            | Level monthly payments, twelve per year from year 1. Fees in year 0. Tax benefits stay with the customer                                                                                                       |
| Rounding             | Whole dollars on the page. Do not round inside the workbook                                                                                                                                                    |

#### 4. Payment schedules

| **Solar milestone**                        | **Share of solar price** |
|--------------------------------------------|--------------------------|
| Contract signing                           | 10%                      |
| Modules and inverters delivered            | 35%                      |
| Racking and modules set                    | 30%                      |
| Tie-in complete and City inspection passed | 20%                      |
| APS permission to operate                  | 5%                       |

| **Roof milestone**                               | **Share of roof price, screens included** |
|--------------------------------------------------|-------------------------------------------|
| Contract signing                                 | 10%                                       |
| Roof crew starts                                 | 40%                                       |
| Roof complete and manufacturer inspection passed | 50%                                       |

Invoices are due in 15 days.

#### 5. Standard wording

Use as written, or close to it. Legal and our outside CPA reviewed the tax wording on January 9, 2026.

##### Tax benefits

The federal investment tax credit under Section 48E is worth 30% of the solar price for a business-owned system under 1 MW AC. A project that begins construction by July 4, 2026 has the usual time to finish. One that begins later must be in service by the end of 2027.

Projects that begin construction in 2026 must also show that enough of their equipment value comes from outside certain foreign-controlled suppliers. We chose equipment that meets the test and will give you the manufacturers' certifications at closeout for your tax file.

A business can also take 100% bonus depreciation on the solar price, less half the tax credit, in the year the system goes into service. Roof work does not count toward the solar credit, and we have not included any tax treatment of it here.

These figures assume you owe enough federal tax to use the benefits. We are contractors, not tax advisers. Please confirm them with your CPA before you sign.

##### Roof and solar from one contractor

If the new roof leaks during the warranty, you make one call, to us. We installed the roof and the array, so there is no second contractor to argue with. If modules have to be moved to reach a leak that is covered, we move them and put them back at our cost.

##### Performance

Production and savings are estimates based on typical weather, your past electric use and current APS rates. Actual results will vary. They are not guaranteed.

##### Acceptance

By signing, you authorize Tolliver Hayes to prepare a contract on the scope and price in this proposal. This page is not a contract, and no payment is due until a contract is signed.

Signature lines: customer name, title, date. For us: Samantha Herrera, Director, Commercial Solar.

#### 6. Warranties we give

| **Coverage**                                                 | **Term**                          | **Who stands behind it**   |
|--------------------------------------------------------------|-----------------------------------|----------------------------|
| Solar workmanship                                            | 10 years                          | Tolliver Hayes             |
| Roof workmanship                                             | 5 years                           | Tolliver Hayes             |
| Roof system, 60 mil TPO, no dollar limit, labor and material | 20 years                          | Castleford Roofing Systems |
| Solar equipment                                              | See the design report for the job | Each manufacturer          |

Castleford accepts ballasted arrays over its roof when we set them on slip sheets and file the overburden form. Both are in our standard scope. The O&M plan is optional, but the production estimate assumes the array gets its two washes a year.

#### 7. About us

Tolliver Hayes Roofing & Solar, Inc., 2210 S. 27th Drive, Phoenix, AZ 85009. (602) 555-0148. Founded in Phoenix in 1974 as a roofing contractor, with solar since 2009. 860 employees in Phoenix, Tucson and Las Vegas. We have put 38 MW of solar on 212 commercial roofs. Arizona licenses: ROC 318842 (CR-42 Roofing), ROC 318843 (CR-11 Electrical). Experience modification rate 0.71.

| **Reference job**                     | **Work**                              | **Year** | **Contact**                         |
|---------------------------------------|---------------------------------------|----------|-------------------------------------|
| Ironwood Cold Storage, Tolleson       | Roof recover, 88,000 sf, and 612 kWdc | 2024     | Plant manager, (623) 555-0119       |
| Sun Valley Commercial Bakery, Phoenix | 284 kWdc on existing roof             | 2023     | Controller, (602) 555-0176          |
| Palo Brea Distribution, Chandler      | Roof recover, 51,000 sf, and 430 kWdc | 2025     | Facilities director, (480) 555-0132 |

## Email\_Marilyn\_Rivera\_2026-02-12.eml

[Open the file](inputs/Email_Marilyn_Rivera_2026-02-12.eml) · email, 2 KB

```
From: Marilyn Rivera <mrivera@encantolinen.com>
To: Minh Stephens <minh.stephens@tolliverhayes.com>
Cc: Duane Collins <dcollins@encantolinen.com>, Scott Robertson <srobertson@encantolinen.com>
Date: Thu, 12 Feb 2026 10:42:17 -0700
Subject: RE: Solar and roof proposal - what we need to see

Hi Minh,

Good talking yesterday. Duane's questions are below mine. The four owners meet Thursday, February 26 at 2:00 and will decide there, so please have the proposal answer these. Two of them have not been part of any of this.

From me:

1. Show the solar by itself, then solar and roof together. The roof has to be done either way, so I don't want it hidden in the payback, and I don't want it left out of the total.

2. Show it two ways: we pay cash, or we borrow for the solar. Copper Basin Bank has given us a written indication: 100% of the solar price, 10 years, 7.25% fixed, level monthly payments, $1,950 in fees at closing. The roof would come out of cash in either case.

3. I'd like to see every year, not just a payback number. Please send the spreadsheet too, with the formulas in it. I'll want to change the APS increase and see what moves. We use 7% as our discount rate.

4. For taxes, we are a C corporation on a calendar year and pay the 21% federal rate. Our CPA says we owe enough for 2026 to use the credit and the depreciation in full, if it is running this year.

5. When is each payment due? We'd want to hold back the last 5% of the solar until APS lets us turn it on.

Thanks,
Marilyn

Marilyn Rivera
Controller, Encanto Linen & Uniform Service, Inc.
3940 W. Catalina Industrial Dr., Phoenix, AZ 85019


-----Original Message-----
From: Duane Collins
Sent: Wednesday, February 11, 2026 5:55 PM
To: Marilyn Rivera
Subject: solar

Marilyn, ask him these.

- How long are we down? I can't lose a wash day.
- If the roof leaks in year 6, who do I call, and who pays to move the panels?
- If APS goes out in August do we keep running?
- What do we have to do to it every year? You've seen the lint up there.
- What does our power bill look like after? Not a percentage, a bill.
- When would it be done?

Keep it short enough that I'll read it.
D
```

## Site\_Walk\_Notes\_2026-02-04.docx

[Open the file](inputs/Site_Walk_Notes_2026-02-04.docx) · Word document, 37 KB

#### Site walk notes, Encanto Linen & Uniform

Wed 2/4/26, 1:00 to 3:15 PM. Me, Arjun, Hiroshi. For them: Scott Robertson (facilities mgr), Duane Collins (owner, president) joined for the last half hour. Job 26-0147.

##### Company

- Commercial laundry. Hotel and restaurant linen, uniforms, now some hospital. Family owned, Duane is second generation. In this bldg since it was built, 1998. They own it, no mortgage.

- About 140 people. Runs Mon to Fri 5 AM to 6 PM, Sat 5 AM to 2 PM. Closed Sun and major holidays.

- APS, one meter. Dryers and ironers are gas. Electric is washers, compressors, conveyors, RTUs, lights.

##### Roof

- Two sections. A = north 80 ft, over offices and soil sort, higher by about 6 ft. TPO from 2019, another roofer, still under warranty. Looks fine. Stay off.

- B = south 120 ft x 310, over the wash floor. Mod bit, 2004, one layer over insulation on metal deck. Alligatoring, 3 patched leaks near the skylights, one bucket on the floor below. It is due. Nobody should put solar on it as is.

- IR scan same day: about 1,150 sf wet, mostly around SK-3 and SK-4. One layer so a recover is allowed.

- 14 skylights, plastic domes, no screens. Scott wants screens no matter what. Told him we would carry them.

- Lint on everything within 40 ft of the dryer exhausts. Scott hoses off RTU coils every quarter. Array will need washing.

- No shade from neighbors.

##### Electrical

- Main gear in the room on the west wall, 1,200 A, 480 V, 1998, clean. Space beside it for the disconnect.

- Shutdown: Sunday only. Scott needs two weeks notice to drain the compressors.

##### Access

- Crane in the south employee lot, Saturday after 2. Do not block the north docks.

- Hospital account goes live Mon 5/4. Scott asked for no work on site that week. Ryan is fine with that.

- Roof hatch at the east end. Badge in at the front desk.

##### What they care about

- Duane: leaks, downtime, and not being sold to. He had a bad solar pitch in 2021, "free electricity" and forty slides.

- Roof was already in their 2026 budget at \$250,000. He was told the two jobs should be done together, roof first.

- Asked about a shade canopy for the employee lot, then said not this year, maybe 2027.

- Asked what a screen in the lobby would cost. Hotel customers tour the plant and ask about sustainability.

## Tolliver\_Hayes\_Logo.png

[Open the file](inputs/Tolliver_Hayes_Logo.png) · picture, 32 KB

Picture, 1600 x 375 pixels (32 KB).
