# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026\_equipment\_budget.xlsx

[Open the file](inputs/2026_equipment_budget.xlsx) · Excel workbook, 8 KB

**Sheet: 2026 equipment**

| Bethany Falls Networks LLC |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026 equipment replacement budget, with actuals through 10/31/2026 |   |   |   |   |   |   |   |   |   |   |   |
| Ceiling approved 12/4/2025 |   |   | 45000 |   |   |   |   |   |   |   |   |
| Line | Park | Item | Replaces | Qty | Unit, landed | Qtr | Budget | Actual | Over / (under) | Status | Comment |
| 1 | RB | CW9162I-MR access points, R8 and R9 | Meraki MR32 x4 | 4 | 580.65 | Q1 | 2322.6 | 2322.6 | 0 | Done | Installed 2/10-2/11 |
| 2 | RB | SMT1500RM2UNC, MDF-B and R5 | SMT1500 (2014) | 2 | 1703.24 | Q1 | 3406.48 | 3406.48 | 0 | Done |   |
| 3 | RB | Core switch pair, incl. license and first-year support | WS-C3850-12XS-S x2 | 2 | 10700 | Q3 | 21400 | 0 | -21400 | Deferred | Pushed to 2027 in July to cover the portal fiber |
| 4 | RB | After-hours cutover, core pair |   | 1 | 1600 | Q3 | 1600 | 0 | -1600 | Deferred | Goes with the core pair |
| 5 | Both | C9200L-24P-4G-E for the two 2960S | WS-C2960S-24PS-L x2 | 2 | 2790 | Q3 | 5580 | 0 | -5580 | Deferred |   |
| 6 | RB | CW9162I-MR access points, first half of the MR33s | MR33 x8 | 8 | 580.65 | Q4 | 4645.2 | 0 | -4645.2 | Deferred |   |
| 7 | RB | Scissor lift, 1 week |   | 1 | 690 | Q1 | 690 | 690 | 0 | Done |   |
| 8 | Both | Recycler |   | 8 | 14 | Q4 | 112 | 98 | -14 | Done | 7 units so far |
| 9 | RB | C9200L-24P-4G-E for R5 | WS-C2960X-24PS-L |   |   | Q2 | 0 | 2794.9 | 2794.9 | Unplanned | June power event. Not insured, under the deductible. |
| 10 | RB | Portal 1 fiber repair |   |   |   | Q2 | 0 | 14850 | 14850 | Unplanned | Roof scaling crew cut the 24-strand. Landlord paid half, this is our half. |
|   |   | Subtotal |   |   |   |   | 39756.3 | 24162 | -15594.3 |   |   |
|   |   | Contingency, 7% |   |   |   |   | 2782.94 | 0 | -2782.94 |   |   |
|   |   | Total |   |   |   |   | 42539.2 | 24162 | -18377.2 |   |   |
| By quarter (budget / actual) |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Q1 |   |   |   |   | 6419.08 | 6419.08 |   |   |   |
|   |   | Q2 |   |   |   |   | 0 | 17644.9 |   |   |   |
|   |   | Q3 |   |   |   |   | 28580 | 0 |   |   |   |
|   |   | Q4 |   |   |   |   | 4757.2 | 98 |   |   |   |

## equipment\_replacement\_policy.docx

[Open the file](inputs/equipment_replacement_policy.docx) · Word document, 37 KB

#### Equipment Replacement Policy

Bethany Falls Networks LLC. Adopted January 2023, revised January 2025. Owners: Patricia Torres and Jeffrey Herrera.

##### 1. What the plan covers

Routers, switches, access points and UPS units that we own at Randolph Bluffs and Truman Ridge. The plan runs five calendar years and is redone every November.

These are paid from the operating budget and stay out of the plan: batteries, optics and patch cords, Meraki license renewals, and support renewals after the first year. The firewall is leased and is not ours to replace.

##### 2. Useful life

| Equipment             | Years from install |
|-----------------------|--------------------|
| Edge router           | 7                  |
| Core switch           | 7                  |
| Access switch         | 8                  |
| Access point, indoor  | 6                  |
| Access point, outdoor | 5                  |
| UPS                   | 8                  |

##### 3. Due year

A unit is due in the calendar year it reaches useful life (install year plus years in the table), or in the calendar year of the maker's last date of support, whichever comes first. A unit whose due year has already gone by is overdue.

##### 4. How long a unit can wait

When everything that is due will not fit under the year's ceiling, units can wait within these limits:

- Core switches and edge routers may run past useful life. They may not be in service past the maker's last date of support.

- Access switches, access points and UPS units may run up to two calendar years past their due year. Anything already beyond that goes into the next budget year.

- Access switches and access points may not run more than 12 months past the maker's last date of support. While an access switch is past that date, a working unit of the same model has to be on the shelf.

When there is room for some of the waiting units but not all of them, take the earliest due year first. Within one due year, take core and edge first, then the unit with the most tenants on it. If the next unit does not fit, go on to the one after it.

##### 5. What we replace it with

- Same port count and PoE class, current model.

- If a 48-port switch has 18 or fewer ports in use, replace it with a 24-port.

- Core stacks are replaced as a set.

- Nothing is bought for a space we are leaving. Good units from that space are reused before new ones are bought.

##### 6. Shelf spares

We keep one current-model 24-port PoE switch and one current-model indoor access point on the shelf. The spare is bought with the first batch of a new model, unless one is coming free from somewhere else that year.

##### 7. Costing

- Next year is priced from a current written quote. Include hardware, required license, first-year support where quoted, sales tax, freight, contractor, lift and recycling.

- Years after that go up 5% a year, compounded, on all costs.

- Add 7% contingency to each year's subtotal. The contingency counts against the ceiling.

## jerry\_walkdown\_nov.txt

[Open the file](inputs/jerry_walkdown_nov.txt) · text, 2 KB

```
WALKDOWN - both parks - Jerry W.
RB Tue 11/10, TR Wed 11/11 2026

Spreadsheet is right except what's below. Haven't had a chance to fix it yet.

RANDOLPH BLUFFS
- R5 switch. Sheet still shows the 2960X. That one died in the June power hit, swapped 6/18/26
  for a C9200L-24P-4G-E, ser. FOC3014L7QX, same tag RB-SW-R5-1, same 13 ports.
- R2 the 48 is way more switch than they need now. 16 ports lit and nobody coming.
- R3 UPS is the oldest thing at this park (2015). Runtime test lasted 4 min. Still holds through a blip.
- R6 UPS battery is swollen and the case won't slide out. First one I want gone.
- AP-07 (R4 west) got clipped by a forklift mast in Sept. Put the shelf MR33 up in its place,
  so there is no spare indoor AP on the shelf now.
- R8 / R9 all good, clean, no dust.
- MDF: both 3850s running, one PSU fan on CORE-02 is loud. 10G optics are fine, reuse them.

TRUMAN RIDGE
- T2: moved the 3 ports off TR-SW-T2-2 onto TR-SW-T2-1 and pulled T2-2 on 10/22. It works.
  It's on the office shelf as the spare 2960X-24. T2-1 is at 18 ports now. Don't replace T2-2.
- T3 the 2960S has a dead fan. Runs warm.
- T4 is the bay the landlord is taking back (6/30/27). When it comes out:
    * the C9200L-24P in T4 is only 2 yrs old, I want it as our shelf spare so we don't buy one
    * the T4 UPS (2022) goes to R3 and the 2015 unit gets scrapped. No new UPS for R3.
    * the two MR33s in T4 are junk by then, scrap
- T5 fine. Portal APs fine, a little corroded at the brackets.

GENERAL
- I can do switches, APs and UPSes myself during the day. Core and routers need the contractor
  after hours.
- Ceilings are 13-15 ft so every AP, inside or portal face, is a lift job.
- When a 48-LPS or a 2960X-24 comes out in working shape I keep it till the rest of that model is gone,
  then it all goes to the recycler.
```

## kaw\_point\_quote\_KPD-26-4417.pdf

[Open the file](inputs/kaw_point_quote_KPD-26-4417.pdf) · PDF, 4 KB

```
KAW POINT DATACOM
Network and power equipment, Kansas City, KS  |  913-555-0176  |  laura.jimenez@kawpointdatacom.com
Quote KPD-26-4417
Date November 12, 2026
Valid through February 12, 2027
Terms Net 30
Bethany Falls Networks LLC
Attn: Miguel Tidwell
Kansas City, MO
Rep Laura Jimenez
Unit pricing for 2027 planning. Order any quantity at these prices while the quote is valid. An order placed by February 12 can be
scheduled for delivery any time in 2027 at the quoted price.
Line
Part
Description
Unit price
Lead time
Core switching
1
C9300X-12Y-E
Catalyst 9300X 12-port SFP28, Network Essentials, dual power
supply, stack cable. Takes existing SFP-10G-LR optics.
$8,150.00
10 weeks
2
C9300X-DNA-E-12Y-3Y
3-year DNA Essentials subscription, required with line 1
$1,240.00
Electronic
3
CON-SNT-C93X12YE
SmartNet 8x5xNBD, 1 year, for line 1
$690.00
Electronic
Edge routing
4
C8355-G2
Cisco 8300 Secure Router, replaces ISR4431
$6,240.00
8 weeks
5
C8355-SUB-E-3Y
3-year Essentials subscription, required with line 4
$1,950.00
Electronic
6
CON-SNT-C8355G2
SmartNet 8x5xNBD, 1 year, for line 4
$620.00
Electronic
7
C8235-G2
Cisco 8200 Secure Router, replaces ISR4331
$3,680.00
8 weeks
8
C8235-SUB-E-3Y
3-year Essentials subscription, required with line 7
$1,080.00
Electronic
9
CON-SNT-C8235G2
SmartNet 8x5xNBD, 1 year, for line 7
$385.00
Electronic
Access switching
10
C9200L-24P-4G-E
Catalyst 9200L 24-port PoE+, 4x1G uplink, 370W PoE
$2,310.00
3 weeks
11
C9200L-DNA-E-24-3Y
3-year DNA Essentials, required with line 10
$295.00
Electronic
12
C9200L-48P-4G-E
Catalyst 9200L 48-port PoE+, 4x1G uplink, 740W PoE
$4,080.00
3 weeks
13
C9200L-DNA-E-48-3Y
3-year DNA Essentials, required with line 12
$560.00
Electronic
14
C9200CX-8P-2G-E
Catalyst 9200CX compact 8-port PoE+, 240W PoE
$1,290.00
4 weeks
15
C9200CX-DNA-E-8-3Y
3-year DNA Essentials, required with line 14
$165.00
Electronic
Wireless
16
CW9162I-MR
Catalyst Wireless 9162I indoor, Wi-Fi 6E, with ceiling bracket.
802.3at power.
$545.00
2 weeks
17
CW9163E-MR
Catalyst Wireless 9163E outdoor, Wi-Fi 6E. 802.3at power.
$1,065.00
5 weeks
18
ANT-OMNI-9163
Outdoor omni antenna set for line 17, one set per AP
$210.00
5 weeks
Power
19
SMT1500RM2UNC
APC Smart-UPS 1500VA 2U 120V with network management
card
$1,590.00
2 weeks
Notes
- Freight is 1.5% of hardware (hardware means everything except subscriptions and SmartNet). Sales tax is not included.
- DNA and router subscriptions are required at purchase. Renewal after three years is optional. The switches and routers keep running
without it.
- Your existing Meraki MR licenses are per access point, not per model. They move to the new CW access points, so no new licenses
are quoted.
- Essentials subscriptions on the switches do not include hardware support. Access switches carry the Cisco limited lifetime hardware
warranty.
- Existing 1G SFPs (GLC-LH-SMD) work in the C9200L and C9200CX uplinks.
```

## lifecycle\_report\_2026-11-09.csv

[Open the file](inputs/lifecycle_report_2026-11-09.csv) · CSV table, 2 KB

| Model | Description | Qty on file | Status | End of sale | End of SW maintenance | Last date of support | Suggested replacement | Comment |
|---|---|---|---|---|---|---|---|---|
| ISR4431/K9 | ISR 4431 router | 1 | End of sale | 2023-11-07 | 2024-11-06 | 2028-11-30 | C8355-G2 |   |
| ISR4331/K9 | ISR 4331 router | 1 | End of sale | 2023-11-07 | 2024-11-06 | 2028-11-30 | C8235-G2 |   |
| WS-C3850-12XS-S | Catalyst 3850 12-port SFP+ | 3 | End of sale | 2022-10-31 | 2023-10-31 | 2027-10-31 | C9300X-12Y-E |   |
| WS-C2960X-24PS-L | Catalyst 2960-X 24 PoE+ 370W | 10 | End of sale | 2022-10-31 | 2023-10-31 | 2027-10-31 | C9200L-24P-4G-E |   |
| WS-C2960X-48LPS-L | Catalyst 2960-X 48 PoE+ 370W | 3 | End of sale | 2022-10-31 | 2023-10-31 | 2027-10-31 | C9200L-48P-4G-E | C9200L-24P-4G-E if 24 ports is enough |
| WS-C2960X-48FPS-L | Catalyst 2960-X 48 PoE+ 740W | 1 | End of sale | 2022-10-31 | 2023-10-31 | 2027-10-31 | C9200L-48P-4G-E | C9200L-24P-4G-E if 24 ports is enough |
| WS-C2960S-24PS-L | Catalyst 2960-S 24 PoE+ 370W | 2 | Past support | 2015-11-09 | 2016-11-08 | 2020-11-30 | C9200L-24P-4G-E |   |
| WS-C2960CX-8PC-L | Catalyst 2960-CX 8 PoE+ compact | 4 | End of sale | 2023-10-31 | 2024-10-30 | 2028-10-31 | C9200CX-8P-2G-E |   |
| MR33 | Meraki MR33 indoor AP | 13 | Past support | 2022-07-14 |   | 2026-07-21 | CW9162I-MR | Stays on dashboard, no TAC or RMA after last date |
| MR42 | Meraki MR42 indoor AP | 2 | Past support | 2021-07-21 |   | 2026-07-21 | CW9162I-MR | Stays on dashboard, no TAC or RMA after last date |
| MR74 | Meraki MR74 outdoor AP | 6 | End of sale | 2022-07-21 |   | 2027-07-21 | CW9163E-MR |   |
| MR36 | Meraki MR36 indoor AP | 7 | No announcement |   |   |   |   |   |
| CW9162I-MR | Catalyst Wireless 9162I indoor AP | 7 | No announcement |   |   |   |   |   |
| C9200L-24P-4G-E | Catalyst 9200L 24 PoE+ 4x1G | 3 | No announcement |   |   |   |   |   |
| C9200L-48P-4G-E | Catalyst 9200L 48 PoE+ 4x1G | 1 | No announcement |   |   |   |   |   |
| SMT1500RM2U | Smart-UPS 1500 2U 120V | 11 | End of sale | 2022-12-31 |   |   | SMT1500RM2UNC | APC does not publish a last support date. Batteries still stocked. |
| SMT1500RM2UNC | Smart-UPS 1500 2U 120V w/ network card | 5 | No announcement |   |   |   |   |   |

## mary\_budget\_rates.eml

[Open the file](inputs/mary_budget_rates.eml) · email, 2 KB

```
From: Mary Wood <mary@bethanyfallsnet.com>
To: Miguel Tidwell <miguel@bethanyfallsnet.com>
Cc: Patricia Torres <patricia@bethanyfallsnet.com>
Date: Fri, 13 Nov 2026 15:42:10 -0600
Subject: Rates for the equipment budget

Hi Miguel,

Patricia said you'd need these for the 2027 equipment numbers.

Sales tax: use 9.1% at both parks. Hardware only. The licenses and support
contracts come electronically and we don't get taxed on them. Freight isn't taxed.

Cutover contractor (core switches and routers): $1,650 flat per night. The
Randolph Bluffs core pair is one night. Each router is its own night, and so is
the Truman Ridge core.

Scissor lift: $690 a week delivered. Jerry gets about 12 APs up in a week. It's
rented to one park at a time, so a job at each park is two rentals.

Recycler: $14 per unit we scrap.

Timing: I book gear in the quarter it's delivered, and the contractor and lift in the
quarter they work. Please keep every quarter under $30,000 before contingency. Nothing
gets cut over from October 15 to January 5, that's the tenants' shipping season, so
don't plan on Q4 for much.

Capital or expense: if the quoted hardware price is $2,500 or more each, it's
capital, and the license, tax, freight and cutover night go with it. Everything else
is expense, and that includes all first-year support. I need that split for 2027
only. Leave contingency as its own line.

Thanks,
Mary

Mary Wood
Bethany Falls Networks LLC
816-555-0142
```

## network\_inventory.xlsx

[Open the file](inputs/network_inventory.xlsx) · Excel workbook, 14 KB

**Sheet: In service**

| Bethany Falls Networks LLC - network equipment inventory |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RB = Randolph Bluffs Underground (R1-R9)     TR = Truman Ridge Underground (T1-T5)     Port counts and PoE pulled 11/9/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Park | Location | Role | Make | Model | Serial | Installed | Ports | Ports in use | PoE draw (W) | Tenants on it | Mgmt IP | Purchase cost | PO | Notes |
| RB-RTR-01 | RB | MDF | Edge router | Cisco | ISR4431/K9 | FOC2246TX53 | 2019-03-14 | 4 | 3 |   | 21 | 10.20.0.11 | 5890 | 19-126 | Upstream A + B fiber, BGP |
| TR-RTR-01 | TR | MDF | Edge router | Cisco | ISR4331/K9 | FOC2420HRD7 | 2020-08-06 | 3 | 2 |   | 13 | 10.30.0.11 | 2740 | 20-168 | Single upstream, backup path via RB |
| RB-CORE-01 | RB | MDF | Core switch | Cisco | WS-C3850-12XS-S | FCW2134U92L | 2017-10-24 | 12 | 11 |   | 21 | 10.20.0.12 | 7650 | 17-185 | Stack member 1 |
| RB-CORE-02 | RB | MDF | Core switch | Cisco | WS-C3850-12XS-S | FOC2135PEJB | 2017-10-24 | 12 | 10 |   | 21 | 10.20.0.13 | 7650 | 17-185 | Stack member 2 |
| TR-CORE-01 | TR | MDF | Core switch | Cisco | WS-C3850-12XS-S | FDO2138JP0V | 2018-01-17 | 12 | 7 |   | 13 | 10.30.0.12 | 7480 | 18-113 |   |
| RB-SW-R1-1 | RB | R1 | Access switch | Cisco | WS-C2960X-48FPS-L | FDO2126JKPP | 2017-10-24 | 48 | 37 | 251 | 4 | 10.20.0.14 | 3390 | 17-185 | Cameras + dock office |
| RB-SW-R1-2 | RB | R1 | Access switch | Cisco | WS-C2960X-24PS-L | FCW2211WELP | 2018-05-09 | 24 | 17 | 114 | 2 | 10.20.0.15 | 1870 | 18-143 |   |
| RB-SW-R2-1 | RB | R2 | Access switch | Cisco | WS-C2960X-48LPS-L | FCW220687ER | 2018-05-09 | 48 | 16 | 96 | 2 | 10.20.0.16 | 2980 | 18-143 | Was full when the record storage people were in there |
| RB-SW-R3-1 | RB | R3 | Access switch | Cisco | WS-C2960S-24PS-L | FDO1720T5R6 | 2013-08-20 | 24 | 14 | 85 | 2 | 10.20.0.17 | 1720 | 13-165 | Came over from old office |
| RB-SW-R3-2 | RB | R3 | Access switch | Cisco | WS-C2960X-24PS-L | FDO2302DRNX | 2019-03-14 | 24 | 15 | 79 | 2 | 10.20.0.18 | 1910 | 19-126 |   |
| RB-SW-R4-1 | RB | R4 | Access switch | Cisco | WS-C2960X-24PS-L | FCW22104Z3N | 2018-05-09 | 24 | 18 | 111 | 3 | 10.20.0.19 | 1870 | 18-143 |   |
| RB-SW-R5-1 | RB | R5 | Access switch | Cisco | WS-C2960X-24PS-L | FOC2211L784 | 2018-05-09 | 24 | 13 | 92 | 2 | 10.20.0.20 | 1870 | 18-143 |   |
| RB-SW-R6-1 | RB | R6 | Access switch | Cisco | WS-C2960X-48LPS-L | FDO2025R719 | 2016-09-13 | 48 | 31 | 230 | 3 | 10.20.0.21 | 2895 | 16-175 |   |
| RB-SW-R7-1 | RB | R7 | Access switch | Cisco | WS-C2960X-24PS-L | FDO2322XKVE | 2019-09-10 | 24 | 12 | 77 | 1 | 10.20.0.22 | 1910 | 19-179 |   |
| RB-SW-R8-1 | RB | R8 | Access switch | Cisco | C9200L-24P-4G-E | FOC27095NLN | 2023-04-18 | 24 | 16 | 86 | 2 | 10.20.0.23 | 2190 | 23-136 |   |
| RB-SW-R9-1 | RB | R9 | Access switch | Cisco | C9200L-24P-4G-E | FCW27018P18 | 2023-04-18 | 24 | 17 | 93 | 2 | 10.20.0.24 | 2190 | 23-136 |   |
| RB-SW-R9-2 | RB | R9 | Access switch | Cisco | C9200L-48P-4G-E | FDO28498K6H | 2025-02-11 | 48 | 33 | 177 | 1 | 10.20.0.25 | 3920 | 25-119 | Pharma distributor build-out |
| RB-SW-G1 | RB | Gate 1 booth | Access switch | Cisco | WS-C2960CX-8PC-L | FOC23084S3L | 2019-06-04 | 8 | 6 | 37 | 0 | 10.20.0.26 | 840 | 19-154 | Gate arm, LPR cam |
| RB-SW-G2 | RB | Gate 2 booth | Access switch | Cisco | WS-C2960CX-8PC-L | FOC231008R4 | 2019-06-04 | 8 | 5 | 28 | 0 | 10.20.0.27 | 840 | 19-154 |   |
| RB-SW-G3 | RB | Truck scale | Access switch | Cisco | WS-C2960CX-8PC-L | FOC2514DL60 | 2021-05-20 | 8 | 4 | 24 | 0 | 10.20.0.28 | 905 | 21-141 |   |
| OF-SW-01 | RB | Office | Access switch | Cisco | WS-C2960X-24PS-L | FOC23032R54 | 2019-03-14 | 24 | 15 | 107 | 0 | 10.20.0.29 | 1910 | 19-126 | Us |
| TR-SW-T1-1 | TR | T1 | Access switch | Cisco | WS-C2960X-48LPS-L | FOC2230FNLG | 2018-11-07 | 48 | 17 | 95 | 3 | 10.30.0.13 | 2980 | 18-192 |   |
| TR-SW-T1-2 | TR | T1 | Access switch | Cisco | WS-C2960X-24PS-L | FOC2230CVB1 | 2018-11-07 | 24 | 16 | 84 | 2 | 10.30.0.14 | 1870 | 18-192 |   |
| TR-SW-T2-1 | TR | T2 | Access switch | Cisco | WS-C2960X-24PS-L | FDO2040X12E | 2016-11-15 | 24 | 15 | 83 | 2 | 10.30.0.15 | 1815 | 16-190 |   |
| TR-SW-T2-2 | TR | T2 | Access switch | Cisco | WS-C2960X-24PS-L | FOC2036YRLV | 2016-11-15 | 24 | 3 | 17 | 1 | 10.30.0.16 | 1815 | 16-190 |   |
| TR-SW-T3-1 | TR | T3 | Access switch | Cisco | WS-C2960S-24PS-L | FCW1803DK6F | 2014-03-04 | 24 | 13 | 91 | 2 | 10.30.0.17 | 1690 | 14-125 |   |
| TR-SW-T4-1 | TR | T4 | Access switch | Cisco | C9200L-24P-4G-E | FCW2816V0BF | 2024-06-12 | 24 | 11 | 69 | 1 | 10.30.0.18 | 2240 | 24-149 |   |
| TR-SW-T5-1 | TR | T5 | Access switch | Cisco | WS-C2960X-24PS-L | FOC2349CW5X | 2020-02-19 | 24 | 14 | 102 | 2 | 10.30.0.19 | 1950 | 20-121 |   |
| TR-SW-G1 | TR | Gate booth | Access switch | Cisco | WS-C2960CX-8PC-L | FDO2347K6U8 | 2020-02-19 | 8 | 5 | 29 | 0 | 10.30.0.20 | 870 | 20-121 |   |
| RB-AP-01 | RB | R1 dock | AP indoor | Cisco Meraki | MR42 | Q2KD-4AHG-X5K6 | 2017-10-26 |   |   |   |   | 10.20.0.30 | 598 | 17-185 |   |
| RB-AP-02 | RB | R1 hall | AP indoor | Cisco Meraki | MR42 | Q2KD-HBGS-9ZTT | 2017-10-26 |   |   |   |   | 10.20.0.31 | 598 | 17-185 |   |
| RB-AP-03 | RB | R2 | AP indoor | Cisco Meraki | MR33 | Q2PD-RVE7-3305 | 2018-05-10 |   |   |   |   | 10.20.0.32 | 389 | 18-143 |   |
| RB-AP-04 | RB | R3 east | AP indoor | Cisco Meraki | MR33 | Q2PD-YRW8-NGFF | 2018-05-10 |   |   |   |   | 10.20.0.33 | 389 | 18-143 |   |
| RB-AP-05 | RB | R3 west | AP indoor | Cisco Meraki | MR33 | Q2PD-ULXV-5228 | 2018-05-10 |   |   |   |   | 10.20.0.34 | 389 | 18-143 |   |
| RB-AP-06 | RB | R4 east | AP indoor | Cisco Meraki | MR33 | Q2PD-ZN15-SY7E | 2018-05-11 |   |   |   |   | 10.20.0.35 | 389 | 18-143 |   |
| RB-AP-07 | RB | R4 west | AP indoor | Cisco Meraki | MR33 | Q2PD-F06F-CL4R | 2018-05-11 |   |   |   |   | 10.20.0.36 | 389 | 18-143 |   |
| RB-AP-08 | RB | R6 | AP indoor | Cisco Meraki | MR33 | Q2PD-HE23-10J2 | 2019-03-15 |   |   |   |   | 10.20.0.37 | 395 | 19-126 |   |
| RB-AP-09 | RB | R7 | AP indoor | Cisco Meraki | MR33 | Q2PD-5HZY-KM0H | 2019-09-10 |   |   |   |   | 10.20.0.38 | 395 | 19-179 |   |
| RB-AP-10 | RB | Office | AP indoor | Cisco Meraki | MR33 | Q2PD-NCWV-X3LP | 2019-03-15 |   |   |   |   | 10.20.0.39 | 395 | 19-126 |   |
| RB-AP-11 | RB | R5 east | AP indoor | Cisco Meraki | MR36 | Q3AJ-FE8E-U39L | 2022-08-23 |   |   |   |   | 10.20.0.40 | 448 | 22-165 |   |
| RB-AP-12 | RB | R5 west | AP indoor | Cisco Meraki | MR36 | Q3AJ-NJLJ-KUNB | 2022-08-23 |   |   |   |   | 10.20.0.41 | 448 | 22-165 |   |
| RB-AP-13 | RB | R6 mezz | AP indoor | Cisco Meraki | MR36 | Q3AJ-VYLR-5BAU | 2022-08-24 |   |   |   |   | 10.20.0.42 | 448 | 22-165 |   |
| RB-AP-14 | RB | R2 dock | AP indoor | Cisco Meraki | MR36 | Q3AJ-GBU2-TSLD | 2022-08-24 |   |   |   |   | 10.20.0.43 | 448 | 22-165 |   |
| RB-AP-15 | RB | R8 north | AP indoor | Cisco Meraki | CW9162I-MR | Q5AT-5B5L-F3HF | 2026-02-10 |   |   |   |   | 10.20.0.44 | 525 | 26-119 |   |
| RB-AP-16 | RB | R8 south | AP indoor | Cisco Meraki | CW9162I-MR | Q5AT-3ZGM-GM7R | 2026-02-10 |   |   |   |   | 10.20.0.45 | 525 | 26-119 |   |
| RB-AP-17 | RB | R9 north | AP indoor | Cisco Meraki | CW9162I-MR | Q5AT-EB17-VR4Y | 2026-02-11 |   |   |   |   | 10.20.0.46 | 525 | 26-119 |   |
| RB-AP-18 | RB | R9 south | AP indoor | Cisco Meraki | CW9162I-MR | Q5AT-SG3F-NNH3 | 2026-02-11 |   |   |   |   | 10.20.0.47 | 525 | 26-119 |   |
| RB-AP-21 | RB | Portal 1 face | AP outdoor | Cisco Meraki | MR74 | Q2XD-V49G-XX3K | 2019-06-05 |   |   |   |   | 10.20.0.48 | 812 | 19-154 |   |
| RB-AP-22 | RB | Portal 2 face | AP outdoor | Cisco Meraki | MR74 | Q2XD-UE62-613Y | 2019-06-05 |   |   |   |   | 10.20.0.49 | 812 | 19-154 |   |
| RB-AP-23 | RB | Trailer yard N | AP outdoor | Cisco Meraki | MR74 | Q2XD-XSES-5DAK | 2021-05-20 |   |   |   |   | 10.20.0.50 | 866 | 21-141 |   |
| RB-AP-24 | RB | Trailer yard S | AP outdoor | Cisco Meraki | MR74 | Q2XD-W5U6-UT3K | 2021-05-20 |   |   |   |   | 10.20.0.51 | 866 | 21-141 |   |
| TR-AP-01 | TR | T1 | AP indoor | Cisco Meraki | MR33 | Q2PD-3KY0-59FA | 2019-04-09 |   |   |   |   | 10.30.0.21 | 395 | 19-138 |   |
| TR-AP-02 | TR | T2 | AP indoor | Cisco Meraki | MR33 | Q2PD-VSUU-93BD | 2019-04-09 |   |   |   |   | 10.30.0.22 | 395 | 19-138 |   |
| TR-AP-03 | TR | T3 | AP indoor | Cisco Meraki | MR33 | Q2PD-NS4Y-VASF | 2019-04-09 |   |   |   |   | 10.30.0.23 | 395 | 19-138 |   |
| TR-AP-04 | TR | T4 north | AP indoor | Cisco Meraki | MR33 | Q2PD-70GA-D2SP | 2019-04-10 |   |   |   |   | 10.30.0.24 | 395 | 19-138 |   |
| TR-AP-05 | TR | T4 south | AP indoor | Cisco Meraki | MR33 | Q2PD-J2RY-A7CJ | 2019-04-10 |   |   |   |   | 10.30.0.25 | 395 | 19-138 |   |
| TR-AP-06 | TR | T1 dock | AP indoor | Cisco Meraki | MR36 | Q3AJ-YG88-4PCE | 2023-03-21 |   |   |   |   | 10.30.0.26 | 462 | 23-128 |   |

… (23 more rows in the original file)

**Sheet: Shelf**

| Office shelf |   |   |   |
|---|---|---|---|
| Item | Qty | Condition | Notes |
| SFP GLC-LH-SMD | 7 | Good |   |
| SFP-10G-LR | 3 | Good | For either core |
| STACK-T1-50CM stack cable | 1 | Good |   |
| Meraki MR33 | 1 | Good |   |
| APC RBC159 battery | 2 | New 8/2026 | Maintenance stock |
| AC power cords, C13 | 11 |   |   |
