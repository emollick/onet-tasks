# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## S4417\_5310\_Workbook.xlsx

[Open the file](output/S4417_5310_Workbook.xlsx) · Excel workbook, 1.3 MB

**Sheet: Read me**

| S. 4417 and Section 5310: working model |   |
|---|---|
| Workbook behind the July 30, 2026 board memo |   |
| What this does | Runs Section 5310 money through the bill and then through Program Management Plan Part 4 (Revision 7), for 17 scenarios. Scenario 1 rebuilds the FY2026 operating awards to the dollar, which shows the rules are coded correctly. Its vehicle lines use the FY2027 request list, so compare operating only. |
| To change an assumption | Edit a yellow cell. The yellow tabs are Inputs, Match sources, Vehicle requests, Trip data and Scenarios. Blue tabs are results. Grey tabs (S01 to S17) are the award runs, one per scenario. |
| To test an idea | Use scenario 17 (last column of Scenarios). It starts as a copy of scenario 3. Read the result on tab S17. |
| Common changes | Part of the \$200 million is appropriated: Scenarios row 8, for example 50%. A different year: Scenarios row 6 (2027 to 2031). Congress renews the \$50 million advance appropriation: Inputs C7 to C11. A match source is ruled in or out: Match sources column G. New member money: Match sources rows 35 … |
| To load a new quarter of trips | Total the log by member, age and certification (a pivot table does it) and paste over Trip data from row 5. Every formula reads down to row 1500. Update the trip purpose table on Trips by member, the log counts in column C of Checks, and Quarters per year if the period is not one quarter. |
| Baseline | "No bill" means Congress extends current law at the FY2026 trust fund level of \$428 million, each year through FY2031. The extra \$50 million in FY2026 came from the last year of IIJA advance appropriations, so it is not assumed to continue. If nothing is extended, there is no new money at all after … |
| S. 4417, trust fund only | The main case. Trust fund money is contract authority (p.216 l.15-18). The \$200 million is only authorized and depends on an appropriations act each year (p.216 l.9-13 and l.18-21). |
| Pilot | 12 percent is taken from all money made available, before the formula (p.213 l.18-24). No pilot grant to the Alliance is assumed. |
| Covered share | Completed trips by riders 70 or over, or with a disability certification on file, divided by all completed trips, April to June 2026. Cancelled trips and no-shows are left out. Staff will have to use a later period when awards are made in 2027. |
| Minimum | The \$100,000 test counts operating and vehicles together. The smallest award is withdrawn and the run repeats (Plan 4.7). |
| Vehicles | Whole vehicles in rank order. Match goes to operating first. A request with no match is passed over. The run stops at the first request larger than the money left (Plan 4.6). |
| Budgets and match | Budgets, fares, pledged match and vehicle prices are held at the figures in the folder. |
| Joint application | A test of one award shared by the four smallest members. They pool costs and match. FTA would need to agree that this is one subaward. |
| Contracted trips | A test of paying purchased transportation as capital from the traditional share at 80 percent federal. Current law (49 U.S.C. 5310(b)(4)) is understood to allow this. The Code text was not in the folder, so confirm it with FTA. |
| Rounding | The model does not round inside the runs. Displayed dollars may differ by \$1 from their total. |
| All checks | OK |

**Sheet: Summary**

| Summary: the figures used in the memo |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Everything here is a formula. Change an assumption on a yellow sheet and it updates. |   |   |   |   |   |   |   |   |   |
| 1. Money to the Alliance |   |   |   |   |   |   |   |   |   |
|   | FY2027 | FY2028 | FY2029 | FY2030 | FY2031 | Five years |   |   |   |
| No bill | 2054400 | 2054400 | 2054400 | 2054400 | 2054400 | 10272000 |   |   |   |
| S. 4417, trust fund only | 1,594,467.84 | 1,626,643.20 | 1,658,818.56 | 1,690,993.92 | 1,726,744.32 | 8,297,667.84 |   |   |   |
| Change | -0.2239 | -0.2082 | -0.1926 | -0.1769 | -0.1595 | -0.1922 |   |   |   |
| S. 4417, all \$200 million | 2,309,475.84 | 2,341,651.20 | 2,373,826.56 | 2,406,001.92 | 2,441,752.32 | 11,872,707.84 |   |   |   |
| Change | 0.1242 | 0.1398 | 0.1555 | 0.1711 | 0.1885 | 0.1558 |   |   |   |
| 2. Members, FY2027 apportionment (calendar year 2028) |   |   |   |   |   |   |   |   |   |
|   | No bill: operating | No bill: vehicles | No bill: total | S. 4417: operating | S. 4417: vehicles | S. 4417: total | Change | S. 4417, all \$200 million: total | Trips lost per year |
| Eastside Senior Wheels | 130749 | 236800 | 367549 | 70976 | 236800 | 307776 | -59773.2 | 329249 | 2211.47 |
| Marlow Park Dial-a-Ride | 92862.6 | 118400 | 211263 | 50187.6 | 176000 | 226188 | 14925 | 241371 | 1724.68 |
| Downriver Friendship Vans | 77224.3 | 118400 | 195624 | 40301.1 | 176000 | 216301 | 20676.8 | 170894 | 1350.63 |
| Harper Corners Senior Center | 33050 | 0 | 33050 | 0 | 0 | 0 | -33050 | 0 | 1251.58 |
| St. Casimir Adult Day Transport | 57394.2 | 57600 | 114994 | 0 | 0 | 0 | -114994 | 104125 | 2430.55 |
| Northwest Access Ride | 113499 | 176000 | 289499 | 64534.3 | 176000 | 240534 | -48964.4 | 260058 | 1742.89 |
| Brownell Township Senior Transit | 44496.6 | 57600 | 102097 | 0 | 0 | 0 | -102097 | 0 | 1567.89 |
| Bridgeway Disability Transit | 142357 | 236800 | 379157 | 92894.6 | 294400 | 387295 | 8137.59 | 415398 | 1570.77 |
| Rosedale Community Rides | 27407.4 | 118400 | 145807 | 0 | 0 | 0 | -145807 | 0 | 1030.27 |
| Total | 719040 | 1120000 | 1839040 | 318894 | 1059200 | 1,378,093.57 | -460946 | 1,521,095.17 | 14880.7 |
| 3. Choices |   |   |   |   |   |   |   |   |   |
|   | Alliance share | Operating support | Vehicle awards | Members with no award |   |   |   |   |   |
| No bill | 2054400 | 719040 | 1120000 | 0 |   |   |   |   |   |
| S. 4417 as reported | 1,594,467.84 | 318894 | 1059200 | 4 |   |   |   |   |   |
| Amendments 1 to 4 | 1,811,895.27 | 724758 | 886400 | 0 |   |   |   |   |   |
| Amendments 1 to 6 | 1,941,896.73 | 679664 | 1062400 | 0 |   |   |   |   |   |
| No amendments, both Alliance steps | 1,594,467.84 | 605294 | 886400 | 0 |   |   |   |   |   |
| All checks | OK |   |   |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Yellow cells are assumptions or source figures. Change them here only. |   |   |   |   |   |   |   |
| A. National Section 5310 funding by fiscal year (\$) |   |   |   |   |   |   |   |
| Fiscal year | No bill: trust fund | No bill: advance appropriation | S. 4417: trust fund (p.215 l.22) | S. 4417: general fund authorized (p.216 l.13) | Amendment 5: trust fund | Source / note |   |
| 2026 | 428000000 | 50000000 | 0 | 0 | 0 | Apportionment file. Division J money is the last of the five IIJA years. |   |
| 2027 | 428000000 | 0 | 446000000 | 200000000 | 478000000 | No bill = Congress extends current law at the FY2026 trust fund level. Nothing extends Division J. |   |
| 2028 | 428000000 | 0 | 455000000 | 200000000 | 488000000 | Amendment 5 grows at the rate in the bill, rounded to \$1 million. |   |
| 2029 | 428000000 | 0 | 464000000 | 200000000 | 497000000 |   |   |
| 2030 | 428000000 | 0 | 473000000 | 200000000 | 507000000 |   |   |
| 2031 | 428000000 | 0 | 483000000 | 200000000 | 518000000 |   |   |
| B. Formula |   |   |   |   |   |   |   |
| Area | People 65+ plus under-65 with a disability | Of those, 65-69 with no disability | Covered riders (70+ or disability) | Share, current count | Share, covered riders |   |   |
| Detroit, MI | 970000 | 187960 | 782040 | 0.02 | 0.0203 |   |   |
| Grand Rapids, MI | 148600 | 27300 | 121300 | 0.0031 | 0.0032 |   |   |
| Flint, MI | 88700 | 16300 | 72400 | 0.0018 | 0.0019 |   |   |
| Lansing, MI | 76900 | 14500 | 62400 | 0.0016 | 0.0016 |   |   |
| Ann Arbor, MI | 62400 | 12900 | 49500 | 0.0013 | 0.0013 |   |   |
| Kalamazoo, MI | 50200 | 9300 | 40900 | 0.001 | 0.0011 |   |   |
| All large urbanized areas, United States | 48500000 | 10000000 | 38500000 | 1 | 1 |   |   |
| Alliance share of the Detroit apportionment (Plan 4.1) | 0.4 |   |   |   |   |   |   |
| C. Members: operating budgets (held flat) and FY2026 awards |   |   |   |   |   |   |   |
| Subrecipient | Code | Total operating expense | Fares and donations | Purchased transportation | FY2026 operating award | FY2026 vehicle award | In the joint application test? (1 = yes) |
| Eastside Senior Wheels | ESW | 842000 | 31000 | 0 | 146024 | 236800 | 0 |
| Marlow Park Dial-a-Ride | MPD | 618000 | 42000 | 96000 | 103711 | 118400 | 0 |
| Downriver Friendship Vans | DFV | 497000 | 18000 | 138000 | 86246 | 118400 | 0 |
| Harper Corners Senior Center | HCS | 214000 | 9000 | 0 | 36911 | 118400 | 1 |
| St. Casimir Adult Day Transport | SCA | 356000 | 0 | 0 | 64099 | 57600 | 1 |
| Northwest Access Ride | NAR | 731000 | 27000 | 124000 | 126758 | 236800 | 0 |
| Brownell Township Senior Transit | BTS | 288000 | 12000 | 0 | 49695 | 118400 | 1 |
| Bridgeway Disability Transit | BDT | 905000 | 22000 | 0 | 158988 | 176000 | 0 |
| Rosedale Community Rides | RCR | 176000 | 6000 | 0 | 30609 | 57600 | 1 |
| Total |   | 4627000 | 167000 | 358000 | 803041 | 1238400 |   |
| D. Trips |   |   |   |   |   |   |   |
| Age at which a rider is "covered" (p.212 l.15) | 70 | Try 65 to see the effect on the operating test. |   |   |   |   |   |
| Quarters per year | 4 | Trip log readme: multiply by four for a year. |   |   |   |   |   |
| Cost per trip basis: 1 = total operating expense, 2 = net of fares | 1 | Basis 1 gives the lower trip loss. |   |   |   |   |   |
| E. Alliance office, calendar year 2027 budget |   |   |   |   |   |   |   |
| Compliance and grants staff charged to 5310 (\$) | 214800 |   |   |   |   |   |   |
| Full-time equivalents | 2.4 |   |   |   |   |   |   |
| Single audit and software (\$) | 14640 |   |   |   |   |   |   |
| Unawarded FY2026 vehicle money carried into FY2027 (\$) | 0 | \$23,520 of the FY2026 traditional share was not awarded and carries over under Plan 4.6. Left at 0 to show FY2027 money only. Entering 23520 changes no award for FY2027 in scenarios 2, 3 or 4. |   |   |   |   |   |

**Sheet: Match sources**

| Match pledged by members, and whether it counts |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| The last three columns are judgments. Change Y or N and the awards rerun. |   |   |   |   |   |   |   |
| Subrecipient | Code | Source as listed | Amount (\$) | Where the money comes from | Counts today? | Counts under S. 4417? | Counts if service agreements are ruled out? |
| Eastside Senior Wheels | ESW | County senior millage allocation | 120000 | Local tax | Y | Y | Y |
| Eastside Senior Wheels | ESW | AAA 1-B Title III-B supportive services | 96000 | Federal: Older Americans Act | Y | N | N |
| Eastside Senior Wheels | ESW | CDBG public services, program year 2026 | 110000 | Federal: HUD block grant | Y | N | N |
| Eastside Senior Wheels | ESW | MDOT Specialized Services | 74000 | State (taken as state money) | Y | Y | Y |
| Eastside Senior Wheels | ESW | Donations and fundraising | 28000 | Private | Y | Y | Y |
| Marlow Park Dial-a-Ride | MPD | City general fund | 265000 | Local tax | Y | Y | Y |
| Marlow Park Dial-a-Ride | MPD | MDOT Specialized Services | 61000 | State (taken as state money) | Y | Y | Y |
| Marlow Park Dial-a-Ride | MPD | CDBG public services, program year 2026 | 40000 | Federal: HUD block grant | Y | N | N |
| Downriver Friendship Vans | DFV | AAA 1-B Title III-B supportive services | 88000 | Federal: Older Americans Act | Y | N | N |
| Downriver Friendship Vans | DFV | CDBG public services, program year 2026 | 84000 | Federal: HUD block grant | Y | N | N |
| Downriver Friendship Vans | DFV | Service agreement, Lakeshore Dialysis | 52000 | Service agreement | Y | Y | N |
| Downriver Friendship Vans | DFV | Donations and fundraising | 24000 | Private | Y | Y | Y |
| Harper Corners Senior Center | HCS | City general fund | 92000 | Local tax | Y | Y | Y |
| Harper Corners Senior Center | HCS | MDOT Specialized Services | 22000 | State (taken as state money) | Y | Y | Y |
| St. Casimir Adult Day Transport | SCA | AAA 1-B Title III-B supportive services | 52000 | Federal: Older Americans Act | Y | N | N |
| St. Casimir Adult Day Transport | SCA | Service agreement, county adult day program | 118000 | Service agreement | Y | Y | N |
| St. Casimir Adult Day Transport | SCA | Foundation grant (Kestrel Fund) | 61000 | Private | Y | Y | Y |
| Northwest Access Ride | NAR | County senior millage allocation | 140000 | Local tax | Y | Y | Y |
| Northwest Access Ride | NAR | MDOT Specialized Services | 88000 | State (taken as state money) | Y | Y | Y |
| Northwest Access Ride | NAR | CDBG public services, program year 2026 | 95000 | Federal: HUD block grant | Y | N | N |
| Northwest Access Ride | NAR | United Way allocation | 35000 | Private | Y | Y | Y |
| Brownell Township Senior Transit | BTS | Township senior millage | 171000 | Local tax | Y | Y | Y |
| Bridgeway Disability Transit | BDT | Service agreement, community mental health | 240000 | Service agreement | Y | Y | N |
| Bridgeway Disability Transit | BDT | MDOT Specialized Services | 96000 | State (taken as state money) | Y | Y | Y |
| Bridgeway Disability Transit | BDT | Foundation grant (Kestrel Fund) | 55000 | Private | Y | Y | Y |
| Bridgeway Disability Transit | BDT | Donations and fundraising | 44000 | Private | Y | Y | Y |
| Rosedale Community Rides | RCR | CDBG public services, program year 2026 | 58000 | Federal: HUD block grant | Y | N | N |
| Rosedale Community Rides | RCR | AAA 1-B Title III-B supportive services | 34000 | Federal: Older Americans Act | Y | N | N |
| Rosedale Community Rides | RCR | City ARPA recovery fund (SLFRF) award | 22000 | Federal: Treasury recovery fund | Y | N | N |
| Rosedale Community Rides | RCR | Donations and fundraising | 4000 | Private | Y | Y | Y |
| Rows 35-40 are spare, for replacement match. Enter the member code, amount and Y/N flags. |   |   |   |   |   |   |   |
| Rule applied: proposed 5310(d)(3)(B), page 214 lines 15-18. It bars match "derived from amounts appropriated or otherwise made available" to a federal agency, including money passed through a state, local government or nonprofit. |   |   |   |   |   |   |   |
| Service agreements are counted because the bill does not amend 5310(d)(3)(A). If the mental health, adult day or dialysis payments trace back to Medicaid or Medicare, they could be barred. Column H tests that. |   |   |   |   |   |   |   |
| Rosedale's ARPA money is one-time and is unlikely to exist in 2028 with or without the bill. Rosedale has enough other match today, so this does not change its no-bill award. |   |   |   |   |   |   |   |
| Subrecipient | Code |   | Pledged (\$) | Barred by S. 4417 (\$) | Barred share | Left under S. 4417 (\$) |   |
| Eastside Senior Wheels | ESW |   | 428000 | 206000 | 0.4813 | 222000 |   |
| Marlow Park Dial-a-Ride | MPD |   | 366000 | 40000 | 0.1093 | 326000 |   |
| Downriver Friendship Vans | DFV |   | 248000 | 172000 | 0.6935 | 76000 |   |
| Harper Corners Senior Center | HCS |   | 114000 | 0 | 0 | 114000 |   |
| St. Casimir Adult Day Transport | SCA |   | 231000 | 52000 | 0.2251 | 179000 |   |
| Northwest Access Ride | NAR |   | 358000 | 95000 | 0.2654 | 263000 |   |
| Brownell Township Senior Transit | BTS |   | 171000 | 0 | 0 | 171000 |   |
| Bridgeway Disability Transit | BDT |   | 435000 | 0 | 0 | 435000 |   |
| Rosedale Community Rides | RCR |   | 118000 | 114000 | 0.9661 | 4000 |   |
| Total |   |   | 2469000 | 679000 | 0.275 | 1790000 |   |

**Sheet: Vehicle requests**

| Vehicle requests for the FY2027 apportionment, in rank order |   |   |   |   |   |
|---|---|---|---|---|---|
| Scored by the review panel May 12, 2026. Up to 20 rows; blank rows are ignored. |   |   |   |   |   |
| Rank | Code | Subrecipient | Request | Score | Price (\$) |
| 1 | BDT | Bridgeway Disability Transit | Cutaway bus with lift, replacement | 94 | 148000 |
| 2 | ESW | Eastside Senior Wheels | Cutaway bus with lift, replacement | 91 | 148000 |
| 3 | NAR | Northwest Access Ride | Cutaway bus with lift, replacement | 89 | 148000 |
| 4 | DFV | Downriver Friendship Vans | Cutaway bus with lift, replacement | 86 | 148000 |
| 5 | RCR | Rosedale Community Rides | Cutaway bus with lift, replacement | 84 | 148000 |
| 6 | MPD | Marlow Park Dial-a-Ride | Cutaway bus with lift, replacement | 82 | 148000 |
| 7 | SCA | St. Casimir Adult Day Transport | Accessible minivan, replacement | 79 | 72000 |
| 8 | BDT | Bridgeway Disability Transit | Cutaway bus with lift, replacement | 77 | 148000 |
| 9 | ESW | Eastside Senior Wheels | Cutaway bus with lift, replacement | 75 | 148000 |
| 10 | BTS | Brownell Township Senior Transit | Accessible minivan, replacement | 72 | 72000 |
| 11 | NAR | Northwest Access Ride | Accessible minivan, replacement | 70 | 72000 |
| 12 | MPD | Marlow Park Dial-a-Ride | Accessible minivan, replacement | 68 | 72000 |
| 13 | HCS | Harper Corners Senior Center | Accessible minivan, replacement | 66 | 72000 |
| 14 | DFV | Downriver Friendship Vans | Accessible minivan, replacement | 63 | 72000 |
| 15 | BDT | Bridgeway Disability Transit | Accessible minivan, replacement | 60 | 72000 |

**Sheet: Trip data**

| Trip log, April to June 2026, totalled by member, age and certification |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Summary of the 47,762-row log. No rider numbers are carried here. Every rider has one age and one certification status all quarter, so riders are counted once. |   |   |   |   |   |   |   |
| Code | Age | Disability certification | Booked | Completed | Cancelled | No-show | Riders with a completed trip |
| BDT | 19 | Y | 187 | 166 | 16 | 5 | 10 |
| BDT | 20 | Y | 124 | 107 | 14 | 3 | 9 |
| BDT | 21 | Y | 141 | 128 | 10 | 3 | 7 |
| BDT | 22 | Y | 272 | 242 | 19 | 11 | 12 |
| BDT | 23 | Y | 63 | 53 | 8 | 2 | 4 |
| BDT | 24 | N | 36 | 28 | 6 | 2 | 1 |
| BDT | 24 | Y | 160 | 135 | 20 | 5 | 10 |
| BDT | 25 | Y | 64 | 54 | 8 | 2 | 6 |
| BDT | 26 | Y | 105 | 89 | 13 | 3 | 6 |
| BDT | 27 | Y | 77 | 70 | 7 | 0 | 7 |
| BDT | 28 | Y | 243 | 218 | 19 | 6 | 10 |
| BDT | 29 | Y | 51 | 42 | 7 | 2 | 4 |
| BDT | 30 | N | 4 | 4 | 0 | 0 | 1 |
| BDT | 30 | Y | 55 | 49 | 3 | 3 | 8 |
| BDT | 31 | Y | 72 | 65 | 6 | 1 | 5 |
| BDT | 32 | Y | 95 | 82 | 10 | 3 | 7 |
| BDT | 33 | Y | 97 | 84 | 11 | 2 | 8 |
| BDT | 34 | Y | 156 | 138 | 12 | 6 | 10 |
| BDT | 35 | Y | 200 | 181 | 15 | 4 | 9 |
| BDT | 36 | Y | 31 | 30 | 1 | 0 | 4 |
| BDT | 37 | Y | 76 | 67 | 6 | 3 | 5 |
| BDT | 38 | Y | 28 | 28 | 0 | 0 | 2 |
| BDT | 39 | Y | 93 | 85 | 7 | 1 | 8 |
| BDT | 40 | N | 9 | 8 | 1 | 0 | 1 |
| BDT | 40 | Y | 131 | 113 | 15 | 3 | 7 |
| BDT | 41 | Y | 64 | 58 | 5 | 1 | 4 |
| BDT | 42 | Y | 95 | 77 | 12 | 6 | 6 |
| BDT | 43 | Y | 64 | 57 | 6 | 1 | 7 |
| BDT | 44 | Y | 57 | 53 | 3 | 1 | 4 |
| BDT | 45 | Y | 209 | 177 | 25 | 7 | 10 |
| BDT | 46 | N | 3 | 3 | 0 | 0 | 1 |
| BDT | 46 | Y | 215 | 196 | 16 | 3 | 13 |
| BDT | 47 | Y | 141 | 118 | 19 | 4 | 9 |
| BDT | 48 | Y | 108 | 96 | 10 | 2 | 11 |
| BDT | 49 | Y | 90 | 80 | 8 | 2 | 6 |
| BDT | 50 | Y | 107 | 98 | 7 | 2 | 8 |
| BDT | 51 | Y | 150 | 133 | 13 | 4 | 9 |
| BDT | 52 | Y | 74 | 66 | 7 | 1 | 6 |
| BDT | 53 | Y | 163 | 143 | 17 | 3 | 9 |
| BDT | 54 | Y | 136 | 114 | 18 | 4 | 5 |
| BDT | 55 | Y | 32 | 29 | 2 | 1 | 5 |
| BDT | 56 | Y | 142 | 119 | 17 | 6 | 10 |
| BDT | 57 | Y | 35 | 26 | 8 | 1 | 3 |
| BDT | 58 | N | 32 | 30 | 2 | 0 | 1 |
| BDT | 58 | Y | 169 | 142 | 21 | 6 | 8 |
| BDT | 59 | Y | 138 | 120 | 13 | 5 | 9 |
| BDT | 60 | Y | 129 | 117 | 8 | 4 | 7 |
| BDT | 61 | Y | 52 | 42 | 7 | 3 | 3 |
| BDT | 62 | Y | 71 | 62 | 4 | 5 | 6 |
| BDT | 63 | Y | 72 | 67 | 4 | 1 | 7 |
| BDT | 64 | Y | 107 | 95 | 8 | 4 | 10 |
| BDT | 65 | N | 13 | 11 | 2 | 0 | 2 |
| BDT | 65 | Y | 108 | 99 | 7 | 2 | 10 |
| BDT | 66 | N | 35 | 30 | 5 | 0 | 4 |
| BDT | 66 | Y | 96 | 88 | 7 | 1 | 8 |
| BDT | 67 | N | 30 | 29 | 1 | 0 | 2 |
| BDT | 67 | Y | 103 | 93 | 5 | 5 | 7 |

… (747 more rows in the original file)

**Sheet: Trips by member**

| Completed trips and covered riders, April to June 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bill test: share of completed trips taken by covered riders over at least 90 days (p.212 l.22 to p.213 l.3). The log covers 91 days. |   |   |   |   |   |   |   |   |   |   |   |   |
| Subrecipient | Code | Completed trips | Covered trips | Covered share | Not covered: 65-69, no certification | Not covered: under 65, no certification | Riders | Riders 65-69, no certification | Trips per year | Trips per rider per year | Cost per trip (\$) | Share of operating cost from FY2026 award |
| Eastside Senior Wheels | ESW | 7788 | 6274 | 0.8056 | 1358 | 156 | 584 | 84 | 31152 | 53.3425 | 27.0288 | 0.1734 |
| Marlow Park Dial-a-Ride | MPD | 6244 | 5008 | 0.802 | 924 | 312 | 463 | 77 | 24976 | 53.9438 | 24.7438 | 0.1678 |
| Downriver Friendship Vans | DFV | 4545 | 3520 | 0.7745 | 887 | 138 | 340 | 63 | 18180 | 53.4706 | 27.3377 | 0.1735 |
| Harper Corners Senior Center | HCS | 2026 | 1566 | 0.773 | 424 | 36 | 154 | 31 | 8104 | 52.6234 | 26.4067 | 0.1725 |
| St. Casimir Adult Day Transport | SCA | 3769 | 3481 | 0.9236 | 288 | 0 | 277 | 23 | 15076 | 54.426 | 23.6137 | 0.1801 |
| Northwest Access Ride | NAR | 6505 | 5489 | 0.8438 | 836 | 180 | 483 | 63 | 26020 | 53.8716 | 28.0938 | 0.1734 |
| Brownell Township Senior Transit | BTS | 2537 | 1911 | 0.7533 | 575 | 51 | 192 | 39 | 10148 | 52.8542 | 28.38 | 0.1726 |
| Bridgeway Disability Transit | BDT | 7185 | 6958 | 0.9684 | 154 | 73 | 533 | 14 | 28740 | 53.9212 | 31.4892 | 0.1757 |
| Rosedale Community Rides | RCR | 1654 | 1297 | 0.7842 | 259 | 98 | 125 | 16 | 6616 | 52.928 | 26.6022 | 0.1739 |
| Total |   | 42253 | 35504 | 0.8403 | 5705 | 1044 | 3151 | 410 | 169012 | 53.6376 | 27.3768 | 0.1736 |
| Completed trips by purpose (from the log) |   |   |   |   |   |   |   |   |   |   |   |   |
| Subrecipient | Code | Medical | Dialysis | Adult Day Program | Senior Center/Nutrition | Shopping/Grocery | Social/Other | Work | Total |   |   |   |
| Eastside Senior Wheels | ESW | 2265 | 1116 | 622 | 1083 | 1391 | 957 | 354 | 7788 |   |   |   |
| Marlow Park Dial-a-Ride | MPD | 1737 | 888 | 448 | 946 | 1206 | 717 | 302 | 6244 |   |   |   |
| Downriver Friendship Vans | DFV | 1236 | 629 | 370 | 658 | 963 | 523 | 166 | 4545 |   |   |   |
| Harper Corners Senior Center | HCS | 581 | 310 | 198 | 265 | 365 | 227 | 80 | 2026 |   |   |   |
| St. Casimir Adult Day Transport | SCA | 243 | 126 | 3040 | 100 | 143 | 76 | 41 | 3769 |   |   |   |
| Northwest Access Ride | NAR | 1733 | 1054 | 461 | 943 | 1210 | 797 | 307 | 6505 |   |   |   |
| Brownell Township Senior Transit | BTS | 691 | 358 | 179 | 437 | 509 | 248 | 115 | 2537 |   |   |   |
| Bridgeway Disability Transit | BDT | 1998 | 1059 | 564 | 1007 | 1375 | 813 | 369 | 7185 |   |   |   |
| Rosedale Community Rides | RCR | 438 | 241 | 120 | 271 | 349 | 157 | 78 | 1654 |   |   |   |
| Total |   | 10922 | 5781 | 6002 | 5710 | 7511 | 4515 | 1812 | 42253 |   |   |   |
| Share of trips |   | 0.2585 | 0.1368 | 0.142 | 0.1351 | 0.1778 | 0.1069 | 0.0429 | 1 |   |   |   |
| Rider numbers are unique only within a member, so a person who rides with two members is counted twice. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Scenarios**

| Scenarios |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each column is one full run of the award rules. Edit any yellow cell. Column R is spare for your own test. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Scenario | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
| Name | FY2026 as awarded (check on the rules) | No bill: current law extended | S. 4417, trust fund money only | S. 4417, all \$200 million appropriated | S. 4417, trust fund only, service agreements ruled out as match | Amendment 1 alone: match | Amendment 2 alone: no minimum | Amendment 3 alone: 55 percent | Amendment 4 alone: pilot | Amendment 5 alone: trust fund \$478 million | Amendment 6 alone: administration | Amendments 1 to 4 | Amendments 1 to 6 | S. 4417 + contracted trips from traditional share | S. 4417 + joint application |
| Fiscal year of the money | 2026 | 2027 | 2027 | 2027 | 2027 | 2027 | 2027 | 2027 | 2027 | 2027 | 2027 | 2027 | 2027 | 2027 | 2027 |
| Funding line (1 = no bill, 2 = S. 4417, 3 = amendment 5) | 1 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 2 | 2 | 3 | 2 | 2 |
| Share of general fund money actually appropriated | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Pilot set-aside from trust fund money | 0 | 0 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 | 0 | 0.12 | 0.12 | 0 | 0 | 0.12 | 0.12 |
| Pilot set-aside from general fund money | 0 | 0 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 |
| Share for large urbanized areas | 0.6 | 0.6 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 |
| Formula count (65 = current, 70 = covered riders) | 65 | 65 | 70 | 70 | 70 | 70 | 70 | 70 | 70 | 70 | 70 | 70 | 70 | 70 | 70 |
| Alliance administration | 0.1 | 0.1 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.1 | 0.05 | 0.1 | 0.05 | 0.05 |
| Traditional (vehicle) share | 0.55 | 0.55 | 0.75 | 0.75 | 0.75 | 0.75 | 0.75 | 0.55 | 0.75 | 0.75 | 0.75 | 0.55 | 0.55 | 0.75 | 0.75 |
| Federal share, operating | 0.5 | 0.5 | 0.6 | 0.6 | 0.6 | 0.6 | 0.6 | 0.6 | 0.6 | 0.6 | 0.6 | 0.6 | 0.6 | 0.6 | 0.6 |
| Federal share, vehicles | 0.8 | 0.8 | 0.8 | 0.8 | 0.8 | 0.8 | 0.8 | 0.8 | 0.8 | 0.8 | 0.8 | 0.8 | 0.8 | 0.8 | 0.8 |
| Operating aid limited to covered riders? (1 = yes) | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Match rule (1 = today, 2 = S. 4417, 3 = S. 4417, service agreements ruled out) | 1 | 1 | 2 | 2 | 3 | 1 | 2 | 2 | 2 | 2 | 2 | 1 | 1 | 2 | 2 |
| Minimum award per member (\$) | 0 | 0 | 100000 | 100000 | 100000 | 100000 | 0 | 100000 | 100000 | 100000 | 100000 | 0 | 0 | 100000 | 100000 |
| Contracted trips paid from traditional share? (1 = yes) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| Joint application? (1 = yes) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| Results (formulas) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Alliance share | 2294400 | 2054400 | 1,594,467.84 | 2,309,475.84 | 1,594,467.84 | 1,594,467.84 | 1,594,467.84 | 1,594,467.84 | 1,811,895.27 | 1,708,869.12 | 1,594,467.84 | 1,811,895.27 | 1,941,896.73 | 1,594,467.84 | 1,594,467.84 |
| Operating awards | 803040 | 719040 | 318894 | 461895 | 318894 | 318894 | 318894 | 637787 | 362379 | 341774 | 239170 | 724758 | 679664 | 318894 | 318894 |
| Contracted trips paid from traditional share | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 286400 | 0 |
| Vehicle awards | 1235200 | 1120000 | 1059200 | 1059200 | 883200 | 1177600 | 1174400 | 825600 | 1059200 | 1059200 | 1059200 | 886400 | 1062400 | 883200 | 1177600 |
| Vehicles funded | 13 | 11 | 11 | 11 | 9 | 12 | 13 | 8 | 11 | 11 | 11 | 8 | 10 | 9 | 12 |
| Members with no award | 0 | 0 | 4 | 3 | 5 | 3 | 0 | 4 | 4 | 4 | 4 | 0 | 0 | 4 | 0 |
| Traditional money left unspent | 26720 | 9920 | 136651 | 672907 | 312651 | 18250.9 | 21450.9 | 51357.3 | 299721 | 222452 | 136651 | 110142 | 5643.2 | 26250.9 | 18250.9 |
| Administration | 229440 | 205440 | 79723.4 | 115474 | 79723.4 | 79723.4 | 79723.4 | 79723.4 | 90594.8 | 85443.5 | 159447 | 90594.8 | 194190 | 79723.4 | 79723.4 |

… (more columns in the original file)

**Sheet: Alliance FY27-31**

| What would come to the Alliance, FY2027 to FY2031 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Alliance share of Section 5310 (\$) | FY2027 | FY2028 | FY2029 | FY2030 | FY2031 | Five years |
| A. No bill: current law extended at the FY2026 trust fund level | 2054400 | 2054400 | 2054400 | 2054400 | 2054400 | 10272000 |
| B. S. 4417, trust fund money only | 1,594,467.84 | 1,626,643.20 | 1,658,818.56 | 1,690,993.92 | 1,726,744.32 | 8,297,667.84 |
| Change from A (\$) | -459932 | -427757 | -395581 | -363406 | -327656 | -1,974,332.16 |
| Change from A (%) | -0.2239 | -0.2082 | -0.1926 | -0.1769 | -0.1595 | -0.1922 |
| C. S. 4417, all \$200 million a year appropriated | 2,309,475.84 | 2,341,651.20 | 2,373,826.56 | 2,406,001.92 | 2,441,752.32 | 11,872,707.84 |
| Change from A (\$) | 255076 | 287251 | 319427 | 351602 | 387352 | 1,600,707.84 |
| Change from A (%) | 0.1242 | 0.1398 | 0.1555 | 0.1711 | 0.1885 | 0.1558 |
| D. Amendments 1 to 4, trust fund money only | 1,811,895.27 | 1,848,458.18 | 1,885,021.09 | 1921584 | 1,962,209.45 | 9429168 |
| E. Amendments 1 to 6, trust fund money only | 1,941,896.73 | 1,982,522.18 | 2,019,085.09 | 2,059,710.55 | 2,104,398.55 | 10,107,613.09 |
| For reference: FY2026 as apportioned | 2294400 |   |   |   |   |   |
| How the share would divide |   |   |   |   |   |   |
|   | FY2027 | FY2028 | FY2029 | FY2030 | FY2031 | Five years |
| No bill: administration | 205440 | 205440 | 205440 | 205440 | 205440 | 1027200 |
| No bill: traditional (vehicles) | 1129920 | 1129920 | 1129920 | 1129920 | 1129920 | 5649600 |
| No bill: operating pool | 719040 | 719040 | 719040 | 719040 | 719040 | 3595200 |
| S. 4417 trust fund only: administration | 79723.4 | 81332.2 | 82940.9 | 84549.7 | 86337.2 | 414883 |
| S. 4417 trust fund only: traditional (vehicles) | 1,195,850.88 | 1,219,982.40 | 1,244,113.92 | 1,268,245.44 | 1,295,058.24 | 6,223,250.88 |
| S. 4417 trust fund only: operating pool | 318894 | 325329 | 331764 | 338199 | 345349 | 1,659,533.57 |
| S. 4417 all appropriated: administration | 115474 | 117083 | 118691 | 120300 | 122088 | 593635 |
| S. 4417 all appropriated: traditional (vehicles) | 1,732,106.88 | 1,756,238.40 | 1,780,369.92 | 1,804,501.44 | 1,831,314.24 | 8,904,530.88 |
| S. 4417 all appropriated: operating pool | 461895 | 468330 | 474765 | 481200 | 488350 | 2,374,541.57 |
| Why the Alliance share falls in FY2027: no bill to S. 4417, trust fund money only, one change at a time |   |   |   |   |   |   |
| Step | Alliance share after this step | Change |   |   |   |   |
| No bill | 2054400 |   |   |   |   |   |
| Trust fund money rises to \$446 million | 2140800 | 86400 |   |   |   |   |
| 12 percent pilot comes off the top | 1883904 | -256896 |   |   |   |   |
| Large urbanized areas get 50 percent, not 60 | 1569920 | -313984 |   |   |   |   |
| Count covers 70 and over, not 65 and over | 1,594,467.84 | 24547.8 |   |   |   |   |
| End point matches line B? | OK |   |   |   |   |   |
| How much of the \$200 million would have to be appropriated? |   |   |   |   |   |   |
| For FY2027 | General fund money needed | Share of the \$200 million |   |   |   |   |
| Alliance share equals no bill | 128,650,913.00 | 0.6433 |   |   |   |   |
| Alliance share equals FY2026 | 195,783,029.00 | 0.9789 |   |   |   |   |
| Operating pool equals no bill | 559,639,097.74 | 2.7982 |   |   |   |   |
| Alliance office: administration allowance |   |   |   |   |   |   |
|   | Allowance (\$) | Change from no bill |   |   |   |   |
| FY2026 award (calendar 2027) | 229440 | 24000 |   |   |   |   |
| No bill, FY2027 (calendar 2028) | 205440 | 0 |   |   |   |   |
| S. 4417, trust fund only (calendar 2028) | 79723.4 | -125717 |   |   |   |   |
| S. 4417, all appropriated (calendar 2028) | 115474 | -89966.2 |   |   |   |   |
| Cost charged to the allowance today | 229440 |   |   |   |   |   |
| Shortfall under S. 4417, trust fund only | 149717 |   |   |   |   |   |
| Staff the smaller allowance covers after audit and software (FTE) | 0.7272 |   |   |   |   |   |

**Sheet: Member awards**

| Awards to each member from the FY2027 apportionment (for calendar year 2028) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Run through Program Management Plan Part 4, sections 4.3 to 4.7 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | FY2026 award (calendar 2027) |   | No bill |   |   | S. 4417, trust fund money only |   |   | Change from no bill |   |   | S. 4417, all \$200 million |   |   |
| Subrecipient | Operating | Vehicles | Operating | Vehicles | Total | Operating | Vehicles | Total | Operating | Vehicles | Total | Operating | Vehicles | Total |
| Eastside Senior Wheels | 146024 | 236800 | 130749 | 236800 | 367549 | 70976 | 236800 | 307776 | -59773.2 | 0 | -59773.2 | 92448.7 | 236800 | 329249 |
| Marlow Park Dial-a-Ride | 103711 | 118400 | 92862.6 | 118400 | 211263 | 50187.6 | 176000 | 226188 | -42675 | 57600 | 14925 | 65371 | 176000 | 241371 |
| Downriver Friendship Vans | 86246 | 118400 | 77224.3 | 118400 | 195624 | 40301.1 | 176000 | 216301 | -36923.2 | 57600 | 20676.8 | 52493.5 | 118400 | 170894 |
| Harper Corners Senior Center | 36911 | 118400 | 33050 | 0 | 33050 | 0 | 0 | 0 | -33050 | 0 | -33050 | 0 | 0 | 0 |
| St. Casimir Adult Day Transport | 64099 | 57600 | 57394.2 | 57600 | 114994 | 0 | 0 | 0 | -57394.2 | -57600 | -114994 | 46525.3 | 57600 | 104125 |
| Northwest Access Ride | 126758 | 236800 | 113499 | 176000 | 289499 | 64534.3 | 176000 | 240534 | -48964.4 | 0 | -48964.4 | 84058.2 | 176000 | 260058 |
| Brownell Township Senior Transit | 49695 | 118400 | 44496.6 | 57600 | 102097 | 0 | 0 | 0 | -44496.6 | -57600 | -102097 | 0 | 0 | 0 |
| Bridgeway Disability Transit | 158988 | 176000 | 142357 | 236800 | 379157 | 92894.6 | 294400 | 387295 | -49462.4 | 57600 | 8137.59 | 120998 | 294400 | 415398 |
| Rosedale Community Rides | 30609 | 57600 | 27407.4 | 118400 | 145807 | 0 | 0 | 0 | -27407.4 | -118400 | -145807 | 0 | 0 | 0 |
| Total | 803041 | 1238400 | 719040 | 1120000 | 1839040 | 318894 | 1059200 | 1,378,093.57 | -400146 | -60800 | -460946 | 461895 | 1059200 | 1,521,095.17 |
| Vehicles funded (number) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Subrecipient | No bill | S. 4417 trust fund only | S. 4417 all appropriated |   |   |   |   |   |   |   |   |   |   |   |
| Eastside Senior Wheels | 2 | 2 | 2 |   |   |   |   |   |   |   |   |   |   |   |
| Marlow Park Dial-a-Ride | 1 | 2 | 2 |   |   |   |   |   |   |   |   |   |   |   |
| Downriver Friendship Vans | 1 | 2 | 1 |   |   |   |   |   |   |   |   |   |   |   |
| Harper Corners Senior Center | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| St. Casimir Adult Day Transport | 1 | 0 | 1 |   |   |   |   |   |   |   |   |   |   |   |
| Northwest Access Ride | 2 | 2 | 2 |   |   |   |   |   |   |   |   |   |   |   |
| Brownell Township Senior Transit | 1 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| Bridgeway Disability Transit | 2 | 3 | 3 |   |   |   |   |   |   |   |   |   |   |   |
| Rosedale Community Rides | 1 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| Total | 11 | 11 | 11 |   |   |   |   |   |   |   |   |   |   |   |
| Order in which the \$100,000 minimum removes members (S. 4417, trust fund only) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Member | Pass | Award when withdrawn |   |   |   |   |   |   |   |   |   |   |   |   |
| Rosedale Community Rides | 1 | 6000 |   |   |   |   |   |   |   |   |   |   |   |   |
| Harper Corners Senior Center | 2 | 71517.9 |   |   |   |   |   |   |   |   |   |   |   |   |
| Brownell Township Senior Transit | 3 | 76694.1 |   |   |   |   |   |   |   |   |   |   |   |   |
| St. Casimir Adult Day Transport | 4 | 89721.2 |   |   |   |   |   |   |   |   |   |   |   |   |
| If service agreements are ruled out as match (scenario 5, trust fund only) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Subrecipient | Operating | Vehicles | Total |   |   |   |   |   |   |   |   |   |   |   |
| Eastside Senior Wheels | 81243.4 | 236800 | 318043 |   |   |   |   |   |   |   |   |   |   |   |
| Marlow Park Dial-a-Ride | 57447.7 | 176000 | 233448 |   |   |   |   |   |   |   |   |   |   |   |
| Downriver Friendship Vans | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| Harper Corners Senior Center | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| St. Casimir Adult Day Transport | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| Northwest Access Ride | 73869.8 | 176000 | 249870 |   |   |   |   |   |   |   |   |   |   |   |
| Brownell Township Senior Transit | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| Bridgeway Disability Transit | 106333 | 294400 | 400733 |   |   |   |   |   |   |   |   |   |   |   |
| Rosedale Community Rides | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |   |   |
| Total | 318894 | 883200 | 1,202,093.57 |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Trip effect**

| What the operating change means in trips and riders |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Trips = change in federal operating money / cost per trip. Assumes the member does not replace the money and cuts service at average cost. Vehicle changes are not counted as trips. |   |   |   |   |   |   |   |   |   |   |   |   |
| Subrecipient | Trips per year now | Riders (quarter) | Cost per trip (\$) | Operating change from no bill (\$) | Trips lost per year | Share of trips | Riders' worth of trips | Operating change from FY2026 award (\$) | Trips lost from today's award | Trips lost, all \$200 million appropriated | Trips lost with both Alliance steps (minus = gain) | Loses whole award? |
| Eastside Senior Wheels | 31152 | 584 | 27.0288 | -59773.2 | 2211.47 | 0.071 | 41.4579 | -75048 | 2776.6 | 1417.03 | 2619.44 | 0 |
| Marlow Park Dial-a-Ride | 24976 | 463 | 24.7438 | -42675 | 1724.68 | 0.0691 | 31.9717 | -53523.4 | 2163.11 | 1111.05 | -778.485 | 0 |
| Downriver Friendship Vans | 18180 | 340 | 27.3377 | -36923.2 | 1350.63 | 0.0743 | 25.2593 | -45944.9 | 1680.64 | 904.637 | -2099.98 | 0 |
| Harper Corners Senior Center | 8104 | 154 | 26.4067 | -33050 | 1251.58 | 0.1544 | 23.7837 | -36911 | 1397.79 | 1251.58 | 700.98 | 1 |
| St. Casimir Adult Day Transport | 15076 | 277 | 23.6137 | -57394.2 | 2430.55 | 0.1612 | 44.6579 | -64099 | 2714.48 | 460.28 | 1152.92 | 1 |
| Northwest Access Ride | 26020 | 483 | 28.0938 | -48964.4 | 1742.89 | 0.067 | 32.3527 | -62223.7 | 2214.86 | 1047.94 | -1089.51 | 0 |
| Brownell Township Senior Transit | 10148 | 192 | 28.38 | -44496.6 | 1567.89 | 0.1545 | 29.6644 | -49695 | 1751.06 | 1567.89 | 895.719 | 1 |
| Bridgeway Disability Transit | 28740 | 533 | 31.4892 | -49462.4 | 1570.77 | 0.0547 | 29.1309 | -66093.4 | 2098.92 | 678.283 | 2029.1 | 0 |
| Rosedale Community Rides | 6616 | 125 | 26.6022 | -27407.4 | 1030.27 | 0.1557 | 19.4655 | -30609 | 1150.62 | 1030.27 | 570.458 | 1 |
| Total | 169012 | 3151 | 27.3768 | -400146 | 14880.7 | 0.088 | 277.744 | -484147 | 17948.1 | 9468.95 | 4000.64 | 4 |
| Members that would lose the whole award |   |   |   |   |   |   |   |   |   |   |   |   |
| Riders in the quarter | 748 |   |   |   |   |   |   |   |   |   |   |   |
| Trips per year (all funding sources) | 39944 |   |   |   |   |   |   |   |   |   |   |   |
| Share of all trips | 0.2363 |   |   |   |   |   |   |   |   |   |   |   |
| Riders 65-69 with no certification, all members | 410 |   |   |   |   |   |   |   |   |   |   |   |
| Their share of completed trips | 0.135 |   |   |   |   |   |   |   |   |   |   |   |
| Medical, dialysis and adult day share of all trips | 0.5374 |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Amendments**

| What each amendment does, FY2027, trust fund money only |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Scenario | Alliance share | Operating awards | Contracted trips | Vehicle awards | Vehicles (no.) | Members with no award | Administration | Change in operating support from no bill |
| No bill | 2054400 | 719040 | 0 | 1120000 | 11 | 0 | 205440 | 0 |
| S. 4417 as reported | 1,594,467.84 | 318894 | 0 | 1059200 | 11 | 4 | 79723.4 | -400146 |
| 1. Keep match that counts today | 1,594,467.84 | 318894 | 0 | 1177600 | 12 | 3 | 79723.4 | -400146 |
| 2. Remove the \$100,000 minimum | 1,594,467.84 | 318894 | 0 | 1174400 | 13 | 0 | 79723.4 | -400146 |
| 3. Keep 55 percent for vehicles | 1,594,467.84 | 637787 | 0 | 825600 | 8 | 4 | 79723.4 | -81252.9 |
| 4. Pilot from general fund money only | 1,811,895.27 | 362379 | 0 | 1059200 | 11 | 4 | 90594.8 | -356661 |
| 5. Trust fund at \$478 million | 1,708,869.12 | 341774 | 0 | 1059200 | 11 | 4 | 85443.5 | -377266 |
| 6. Administration at 10 percent | 1,594,467.84 | 239170 | 0 | 1059200 | 11 | 4 | 159447 | -479870 |
| Amendments 1 to 4 together | 1,811,895.27 | 724758 | 0 | 886400 | 8 | 0 | 90594.8 | 5718.11 |
| Amendments 1 to 6 together | 1,941,896.73 | 679664 | 0 | 1062400 | 10 | 0 | 194190 | -39376.1 |
| Awards by member with the amendments |   |   |   |   |   |   |   |   |
| Subrecipient | No bill: operating | No bill: vehicles | 1 to 4: operating | 1 to 4: vehicles | 1 to 6: operating | 1 to 6: vehicles |   |   |
| Eastside Senior Wheels | 130749 | 236800 | 125804 | 118400 | 117977 | 236800 |   |   |
| Marlow Park Dial-a-Ride | 92862.6 | 118400 | 88956.8 | 118400 | 83421.9 | 118400 |   |   |
| Downriver Friendship Vans | 77224.3 | 118400 | 71433.1 | 118400 | 66988.5 | 118400 |   |   |
| Harper Corners Senior Center | 33050 | 0 | 30511.3 | 0 | 28612.9 | 0 |   |   |
| St. Casimir Adult Day Transport | 57394.2 | 57600 | 63311.6 | 57600 | 59372.3 | 57600 |   |   |
| Northwest Access Ride | 113499 | 176000 | 114386 | 118400 | 107269 | 118400 |   |   |
| Brownell Township Senior Transit | 44496.6 | 57600 | 40031.7 | 0 | 37541 | 57600 |   |   |
| Bridgeway Disability Transit | 142357 | 236800 | 164654 | 236800 | 154410 | 236800 |   |   |
| Rosedale Community Rides | 27407.4 | 118400 | 25669 | 118400 | 24071.9 | 118400 |   |   |
| Total | 719040 | 1120000 | 724758 | 886400 | 679664 | 1062400 |   |   |
| Changes we looked at and did not recommend |   |   |   |   |   |   |   |   |
| FY2027, trust fund only | Effect on the Alliance share (\$) |   |   |   |   |   |   |   |
| Large urbanized area share back to 60 percent (p.214 l.1-5), bill otherwise unchanged | 318894 |   |   |   |   |   |   |   |
| Formula count back to 65 and over, bill otherwise unchanged | -24547.8 |   |   |   |   |   |   |   |
| Small urbanized areas nationally: change in formula money | 12520000 | 0.1463 |   |   |   |   |   |   |
| Pilot money taken from the trust fund nationally, FY2027 | 53520000 |   |   |   |   |   |   |   |
| Cost of amendment 5 over five years | 167000000 |   |   |   |   |   |   |   |

… (20 more sheets in the original file: Self-help, Fact sheet check, Checks, S01, S02, S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S14, S15, S16, S17)

## S4417\_Board\_Memo.docx

[Open the file](output/S4417_Board_Memo.docx) · Word document, 96 KB

**To:** Board of Directors

**Through:** Judy Rahman, Executive Director

**From:** Dakota Hamilton, Senior Transportation Planner

**Date:** July 23, 2026, for the July 30 board meeting

**Subject:** What S. 4417 would do to our Section 5310 money, and what to say about it

#### The short answer

**Tell both senators that the Alliance cannot support the transit title as reported, and would support it with four changes:** keep the local match members use today, drop the \$100,000 minimum award, leave the vehicle share at 55 percent, and stop funding a new pilot out of formula money.

Section 5310 is the federal money we pass to nine members for senior and disability rides. If the bill passes as written:

- **We would get less.** Our fiscal year 2027 share would be \$1.59 million. If Congress simply extended current law it would be \$2.05 million. That is \$460,000 less (22 percent). Through 2031 we would be \$1.97 million behind.

- **Every member would lose operating money, and four would lose their whole award:** Rosedale, Harper Corners, Brownell Township and St. Casimir. Operating awards in total would fall 56 percent, from \$719,000 to \$319,000.

- **About 14,900 rides a year would be at risk,** 9 percent of the total, if members could not replace the money.

- **Nothing changes in calendar year 2027.** The cut lands in calendar year 2028.

- **We can soften it ourselves.** Two changes to our own rules would keep all nine members in and bring back \$286,000 a year for service, but would fund three fewer vehicles.

#### 1. How much would come to the Alliance

The bill has two kinds of money. Trust fund money (\$446 million in 2027) is guaranteed once the bill is law. Another \$200 million a year is only permission: Congress would have to vote it separately each year (page 216, lines 9–21). We should plan on the first kind only. “No bill” below means Congress extends current law at this year’s \$428 million trust fund level.

| **Alliance share, by fiscal year**                    | **2027**    | **2028**    | **2029**    | **2030**    | **2031**    | **Five years** |
|-------------------------------------------------------|-------------|-------------|-------------|-------------|-------------|----------------|
| **No bill**                                           | **\$2.05M** | **\$2.05M** | **\$2.05M** | **\$2.05M** | **\$2.05M** | **\$10.27M**   |
| **S. 4417, guaranteed money only**                    | **\$1.59M** | **\$1.63M** | **\$1.66M** | **\$1.69M** | **\$1.73M** | **\$8.30M**    |
| Compared with no bill                                 | −22%        | −21%        | −19%        | −18%        | −16%        | −19%           |
| S. 4417, if all \$200 million is also voted each year | \$2.31M     | \$2.34M     | \$2.37M     | \$2.41M     | \$2.44M     | \$11.87M       |
| Compared with no bill                                 | +12%        | +14%        | +16%        | +17%        | +19%        | +16%           |

Our FY2026 share was \$2.29 million. About \$240,000 of that came from the last year of a 2021 infrastructure law, so we would lose it with or without this bill. The bill’s own effect is the further \$460,000. The trust fund total goes up (+\$86,000 to us), but a new pilot takes 12 percent off the top (−\$257,000) and large urban areas get 50 percent of the rest instead of 60 (−\$314,000). Counting people from age 70 instead of 65 helps Detroit slightly (+\$25,000).

The bill also changes how we may divide the money. The vehicle share rises from 55 to 75 percent and our office’s share is cut from 10 to 5 percent. That leaves 20 percent for operating, not 35. **Operating money falls 36 percent even if every dollar of the \$200 million is voted.**

(picture: Bar chart of the Alliance FY2027 share split into operating, vehicles and administration for no bill, S. 4417 guaranteed money, and S. 4417 with all appropriations.)

How our FY2027 share would divide, in thousands of dollars.

#### 2. What each member would get

This is the FY2027 money, run through Part 4 of our Program Management Plan as it stands. S. 4417 columns count guaranteed money only, except the last. The change is from no bill. The number of vehicles is in parentheses.

| **Member**                       | **FY2026: operating** | **No bill: operating** | **No bill: vehicles** | **S. 4417: operating** | **S. 4417: vehicles** | **Change in total award** | **S. 4417 total, all \$200M** |
|----------------------------------|-----------------------|------------------------|-----------------------|------------------------|-----------------------|---------------------------|-------------------------------|
| Eastside Senior Wheels           | \$146,024             | \$130,749              | \$236,800 (2)         | \$70,976               | \$236,800 (2)         | −\$59,773                 | \$329,249                     |
| Marlow Park Dial-a-Ride          | \$103,711             | \$92,863               | \$118,400 (1)         | \$50,188               | \$176,000 (2)         | +\$14,925                 | \$241,371                     |
| Downriver Friendship Vans        | \$86,246              | \$77,224               | \$118,400 (1)         | \$40,301               | \$176,000 (2)         | +\$20,677                 | \$170,894                     |
| Harper Corners Senior Center     | \$36,911              | \$33,050               | \$0                   | \$0                    | \$0                   | −\$33,050                 | \$0                           |
| St. Casimir Adult Day Transport  | \$64,099              | \$57,394               | \$57,600 (1)          | \$0                    | \$0                   | −\$114,994                | \$104,125                     |
| Northwest Access Ride            | \$126,758             | \$113,499              | \$176,000 (2)         | \$64,534               | \$176,000 (2)         | −\$48,964                 | \$260,058                     |
| Brownell Township Senior Transit | \$49,695              | \$44,497               | \$57,600 (1)          | \$0                    | \$0                   | −\$102,097                | \$0                           |
| Bridgeway Disability Transit     | \$158,988             | \$142,357              | \$236,800 (2)         | \$92,895               | \$294,400 (3)         | +\$8,138                  | \$415,398                     |
| Rosedale Community Rides         | \$30,609              | \$27,407               | \$118,400 (1)         | \$0                    | \$0                   | −\$145,807                | \$0                           |
| **Total**                        | **\$803,041**         | **\$719,040**          | **\$1,120,000 (11)**  | **\$318,894**          | **\$1,059,200 (11)**  | **−\$460,946**            | **\$1,521,095**               |

**Why four members drop out.** The bill bars any award under \$100,000 a year (page 213, lines 4–7). Under our rules the smallest award below the line is withdrawn and the rest are run again. Rosedale goes first, at \$6,000: \$114,000 of its \$118,000 match is federal grant money the bill would no longer accept (page 214, lines 13–18). Harper Corners (\$71,518), Brownell (\$76,694) and St. Casimir (\$89,721) follow. Even with all \$200 million, only St. Casimir gets back in.

**Three members gain in total dollars,** each because it gets one more minivan. All three still lose operating money. Both cases fund 11 vehicles, and the bill leaves \$137,000 of the vehicle share unspent because our list runs out.

**What members told us.** Six of nine replied, and they split. Eastside, St. Casimir and Northwest did not reply. St. Casimir may not know its award is at risk, so staff should call it before July 30.

- **Rosedale** supports the bill for its 60 percent federal share. That share is real, but the same section bars nearly all of Rosedale’s match, and it would get nothing.

- **Marlow Park** expects more vehicle money. It is right: a bus and a minivan instead of one bus. It would also lose \$42,700 in operating money.

- **Downriver** would gain a minivan but parked a bus in May for want of a driver. **Harper Corners** would choose driver hours over a van. Under the bill it would get neither.

- **Bridgeway** is right that the age rule barely touches it: 97 percent of its trips still count. It asked us to speak for everyone. **Brownell** asked which year a cut would land (section 4).

#### 3. What it means for trips and riders

Members gave 42,253 completed rides from April to June, or about 169,000 a year, to some 3,150 riders. At each member’s average cost per ride (\$27 overall), \$400,000 less in operating money equals about 14,900 fewer rides a year. That is a year of rides for about 280 people. More than half of all rides are to medical care, dialysis or adult day programs. If all \$200 million is voted, the loss is about 9,500 rides.

| **Member**                       | **Riders, April–June** | **Rides a year** | **Rides at risk a year** | **Share of its rides** |
|----------------------------------|------------------------|------------------|--------------------------|------------------------|
| Eastside Senior Wheels           | 584                    | 31,152           | 2,211                    | 7%                     |
| Marlow Park Dial-a-Ride          | 463                    | 24,976           | 1,725                    | 7%                     |
| Downriver Friendship Vans        | 340                    | 18,180           | 1,351                    | 7%                     |
| Harper Corners Senior Center     | 154                    | 8,104            | 1,252                    | 15%                    |
| St. Casimir Adult Day Transport  | 277                    | 15,076           | 2,431                    | 16%                    |
| Northwest Access Ride            | 483                    | 26,020           | 1,743                    | 7%                     |
| Brownell Township Senior Transit | 192                    | 10,148           | 1,568                    | 15%                    |
| Bridgeway Disability Transit     | 533                    | 28,740           | 1,571                    | 5%                     |
| Rosedale Community Rides         | 125                    | 6,616            | 1,030                    | 16%                    |
| **Total**                        | **3,151**              | **169,012**      | **14,881**               | **9%**                 |

The four members that would lose their awards carry 748 riders and nearly 40,000 rides a year. Those rides would not all stop: Section 5310 pays about 17 percent of their operating costs. But they would also lose three replacement vehicles they would get without the bill.

The bill does not stop anyone from riding. It does stop counting riders aged 65 to 69 with no disability certification when operating aid is set. That is 410 riders and 14 percent of rides. It moves money between members but does not change our total.

#### 4. When members would feel it

| **Member budget year** | **Paid from**                                                          | **Effect of S. 4417**                                                                                                              |
|------------------------|------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------|
| Calendar 2026 and 2027 | FY2025 and FY2026 money, already awarded                               | None. The bill applies only to FY2027 money and later (page 214, lines 19–21). Match already pledged to these awards still counts. |
| Calendar 2028          | FY2027 money, which the board would award in June 2027 at the earliest | **First year of the cut.** The first member budgets to show it are those set in fall 2027.                                         |

Members setting 2027 budgets this fall, including Brownell in November, should use the award the board made on June 25.

#### 5. Why our numbers differ from the fact sheet

The fact sheet’s arithmetic is right; we rebuilt its table for all six Michigan areas. The gap comes from what it assumes and leaves out.

| **The fact sheet says**                                         | **What we find**                                                                                                                                                                                            |
|-----------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| “A 35 percent increase,” to \$646 million                       | \$200 million of that is not guaranteed. Guaranteed money is \$446 million: 4 percent above this year’s trust fund money, and 7 percent below this year’s total of \$478 million.                           |
| Detroit gets \$5.77 million, up 0.7 percent                     | Only if all \$200 million is voted. Guaranteed: \$3.99 million, down 31 percent from FY2026 and down 22 percent from no bill. It would take about \$129 million of the \$200 million just to match no bill. |
| Small providers “need less local money to run the same service” | The federal share rises to 60 percent, but of a pool less than half the size. It does not mention that \$679,000 of the \$2.47 million members pledge as match, at six of the nine, would stop counting.    |
| “More vehicles on the road”                                     | Our vehicle share rises 6 percent over no bill, but we would fund the same 11 vehicles.                                                                                                                     |
| Not mentioned                                                   | The \$100,000 minimum, the cut in administration, and that the pilot is paid for out of formula money.                                                                                                      |

#### 6. Recommended position and changes

“Support if amended” is better than plain opposition. Current programs expire September 30, the bill gives five years of guaranteed money, and its 60 percent share is useful if the match rule is fixed. The separate document has wording for six changes, in priority order.

| **Change**                                        | **What it fixes**                                                                                                                                                  |
|---------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1\. Keep today’s match rule                       | Restores \$679,000 in pledged match. Brings Rosedale back. Protects Bridgeway’s mental health agreement and others like it.                                        |
| 2\. Remove the \$100,000 minimum                  | Keeps the small members in. Done alone, all nine get an award, though Rosedale’s is only \$6,000.                                                                  |
| 3\. Keep the vehicle share at 55 percent          | Doubles the operating pool, from \$319,000 to \$638,000.                                                                                                           |
| 4\. Pay for the pilot from the \$200 million only | Adds \$217,000 a year to our share.                                                                                                                                |
| **Changes 1 to 4 together**                       | **Operating money returns to the no-bill level (\$725,000). All nine members are funded. Vehicles drop from 11 to 8, because our share is still \$243,000 short.** |
| 5\. Guarantee \$478 million, this year’s total    | Costs the trust fund \$167 million over five years, so staff will ask how to pay for it. With 1 to 4, brings our share to \$1.94 million.                          |
| 6\. Keep administration at 10 percent             | Helps our office, not members. See below.                                                                                                                          |

**Change 6 needs a board decision.** At 5 percent we would have about \$80,000 for work that costs \$229,440 a year. After the audit and software, that covers 0.7 of our 2.4 compliance and grants staff. But every dollar restored comes out of the operating pool. With all six changes, operating is \$680,000, vehicles rise to 10, and all nine members are funded.

**What I left out.** Restoring the 60 percent share for large urban areas would be worth \$319,000 a year to us. But that money goes to small cities and rural areas, which our senators also represent and which would gain about 15 percent in guaranteed money. If the board wants to ask, the wording is: on page 214, strike lines 1 through 5, and on line 6 strike “(C)” and insert “(A)”. I also left out the age-70 rule, because it divides members and does not cut our total.

#### 7. What we can do ourselves

- **Pay for contracted rides from the vehicle share.** Marlow Park, Downriver and Northwest buy \$358,000 of rides from cab and livery firms. I understand federal law treats bought rides as a capital cost, payable at 80 percent from that share. Using it for vehicles only is our own practice (Plan 4.4). This would add \$286,400 for service.

- **Let the four smallest members apply together.** One joint award clears \$100,000, and their pooled match covers Rosedale’s. This needs new language in Plan 4.5 to 4.7 and FTA’s agreement.

- **Start on match now.** To qualify alone, Rosedale needs about \$35,000 a year in new non-federal match. Every member should tell us where each match dollar starts.

- **Plan for a smaller office allowance in 2028,** and ask the transit operators, who manage the other 60 percent of Detroit’s money, whether the 75 percent vehicle test can be met jointly.

With the first two steps and no amendments, all nine stay in and money for service is \$605,000, against \$719,000 with no bill. Vehicles fall from 11 to 8. Most of the gain goes to the three members with contracts; Eastside and Bridgeway would each get one vehicle fewer than under the bill alone.

#### 8. What could change these numbers

- **Congress.** The House has not acted on its transit provisions. If nothing is extended by September 30, there is no new money at all. Any part of the \$200 million that is voted raises our figures.

- **Service agreements.** I counted these as good match. If the mental health, adult day and dialysis payments are ruled to be federal money, Downriver would become the fifth member to lose its award. Bridgeway would keep its own.

- **Budgets, match, prices and trips** are held at today’s levels. Trips are one quarter times four. I assumed no pilot grant.

- **To confirm with FTA before the board changes any rule:** contracted rides as a capital cost, and the joint award. I did not have the current U.S. Code text or FTA guidance in the file.

#### Decisions for July 30

> 1\. Adopt “support if amended,” with changes 1 to 4 as conditions and change 5 as a further request.
>
> 2\. Decide whether to ask for change 6, knowing members bear the cost.
>
> 3\. Direct staff to bring back draft Plan changes for contracted rides and joint applications.

## S4417\_Requested\_Amendments.docx

[Open the file](output/S4417_Requested_Amendments.docx) · Word document, 39 KB

Page and line numbers refer to S. 4417 as reported in the Senate (Calendar No. 388). The Southeast Michigan Community Ride Alliance passes Section 5310 money to nine nonprofit and local providers in the Detroit urbanized area. They give about 169,000 rides a year. We would support the transit title with amendments 1 through 4. The amendments do not overlap, so any of them can be adopted without the others. Dollar effects are for fiscal year 2027, counting trust fund money only.

##### 1. Keep the local match that providers use today (section 3006(d))

> On page 214, strike lines 9 through 18 and insert the following:
>
> \(d\) GOVERNMENT SHARE.—Section 5310(d)(2) of title 49, United States Code, is amended by striking “50 percent” and inserting “60 percent”.

**Why:** The bill raises the federal share for operating to 60 percent but bars any match that began as federal money. Community development block grants and Older Americans Act funds have long served as match. The bar would disqualify \$679,000 of the \$2.47 million our providers pledge. This keeps the 60 percent share and leaves current match law alone.

##### 2. Remove the \$100,000 minimum award (section 3006(b))

> On page 213, strike lines 4 through 7.
>
> On page 213, line 8, strike “(7)” and insert “(6)”.

**Why:** Five of our nine current operating awards are under \$100,000. A small provider that does not need a vehicle in a given year would fail the test however well it runs. With the other changes in the bill, the minimum would end awards to four of our nine providers, which carried 748 riders last quarter.

##### 3. Keep the traditional-project share at 55 percent (section 3006(b))

> On page 212, strike lines 17 through 21 and insert the following:
>
> \(b\) ELIGIBLE PROJECTS.—Section 5310(b) of title 49, United States Code, is amended by adding at the end the following:

**Why:** Raising the share to 75 percent cuts the money available for drivers and fuel from 35 percent of our funds to 20 percent. One of our providers parked a bus in May because it could not staff it. States and recipients can still spend more than 55 percent on vehicles if they need to.

##### 4. Fund the coordinated access pilot from the general fund amounts (section 3006(c))

> On page 213, lines 20 and 21, strike “amounts made available to carry out this section” and insert “amounts appropriated under section 5338(b)(1)”.

**Why:** As written, the pilot takes \$53.5 million of guaranteed formula money in fiscal year 2027 before any area gets its share. This keeps the pilot, at up to \$24 million a year, and pays for it from the new \$200 million authorization. It restores \$217,000 to our share and also helps small cities and rural areas.

##### 5. Guarantee the fiscal year 2026 funding level (section 3020)

> On page 215, strike lines 22 through 25 and insert the following:
>
> “(2) to carry out section 5310, \$478,000,000 for fiscal year 2027; \$488,000,000 for fiscal year 2028; \$497,000,000 for fiscal year 2029; \$507,000,000 for fiscal year 2030; and \$518,000,000 for fiscal year 2031;

**Why:** Section 5310 received \$478 million in fiscal year 2026. The bill guarantees \$446 million. The other \$200 million depends on yearly appropriations. These figures start at the 2026 total and grow at the bill’s own rate. They add \$167 million to the trust fund amounts over five years. We have not proposed an offset.

##### 6. Keep the administration limit at 10 percent (section 3006(b))

> On page 213, line 9, strike “5 percent” and insert “10 percent”.

**Why:** The limit pays for grant compliance, audit and oversight of nine providers. At 5 percent we would have about \$80,000 for work that costs \$229,440 a year, while the bill adds new match, trip-share and minimum-award tests to check.

##### What the amendments would do for our providers, fiscal year 2027

|                        | **Our share** | **Operating** | **Vehicles**     | **Providers left out** |
|------------------------|---------------|---------------|------------------|------------------------|
| Current law extended   | \$2,054,400   | \$719,040     | \$1,120,000 (11) | 0                      |
| S. 4417 as reported    | \$1,594,468   | \$318,894     | \$1,059,200 (11) | 4                      |
| With amendments 1 to 4 | \$1,811,895   | \$724,758     | \$886,400 (8)    | 0                      |
| With amendments 1 to 6 | \$1,941,897   | \$679,664     | \$1,062,400 (10) | 0                      |

The number of vehicles funded is in parentheses. “Current law extended” assumes the fiscal year 2026 trust fund level of \$428 million. Amendment 6 moves money from operating to administration, which is why operating is lower with all six.

Contact: Judy Rahman, Executive Director, jrahman@semirides.org
