# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Bayline\_Quote\_Q-26-0718.pdf

[Open the file](inputs/Bayline_Quote_Q-26-0718.pdf) · PDF, 4 KB

```
Bayline Metering & Controls, Inc.  Q-26-0718
Page 1
Bayline Metering & Controls, Inc.
4417 Causeway Industrial Drive, Tampa, FL 33619
Quotation
Date
For
Prepared by
Q-26-0718
6 July 2026
Clyde Wallace, Conway Linen Service, Inc.
Andrew Myers, Senior Applications
Engineer
Seven metering packages, as walked with your plant engineers 22 to 25 June. Prices are installed and
commissioned, tax included. Packages can be ordered singly. There is no discount for more than one.
Pkg
Plant
What it is and what it reads
Accuracy
Lead time from
order
Price
A
ORL
Heat meter on the wastewater heat recovery loop. Magnetic
flow meter, matched temperature pair and calculator. Reads
the heat delivered into the incoming cold water. Fits existing
flanges with a 6-hour stop.
±3% of
reading
10 weeks
$13,800
B
ORL
Gas submeter on the boiler header. Splits boilers from dryers.
Survey estimate: boilers 60% of plant gas, direct-fired dryers
40%.
±1%
8 weeks
$16,900
C
DAB
Gas submeter on the dryer header, all seven dryers. Survey
estimate: dryers 40% of plant gas. Comparable dryer banks we
log hold within 3% week to week after allowing for pounds.
±1%
8 weeks
$18,500
D
JAX
Power loggers on six exhaust and combustion-air fans. Fans
use about 4,600 kWh a week in total.
±1%
4 weeks
$6,400
E
TPA
Clamp-on water meter, press-water return line.
±2%
6 weeks
$7,900
F
JAX
Power meters on two lighting panels and the two air
compressors.
±1%
5 weeks
$9,200
G
FTM
Power meters on office and finishing-area air handlers, three
circuits.
±1%
6 weeks
$11,000
Conditions
1. Quotation valid to 31 August 2026.
2. Lead time runs from receipt of purchase order to readings on your network. Parts for package A come
from one maker and the 10 weeks cannot be shortened.
3. Meters read from the day they are commissioned. Readings every 15 minutes, weekly file by email.
4. Annual calibration check $300 per package from year 2, not included.
```

## Data\_Notes.txt

[Open the file](inputs/Data_Notes.txt) · text, 2 KB

```
CONWAY LINEN SERVICE, INC.
UTILITIES DATA NOTES                                 Willie Jensen, Plant Engineering
Rev 7, 2 July 2026

PLANT_WEEKLY_UTILITIES.CSV   one row per plant per week, 2 Jan 2023 to week of 22 Jun 2026
  week_start       Monday
  plant            ORL Orlando, KIS Kissimmee, TPA Tampa, DAB Daytona Beach, JAX Jacksonville, FTM Fort Myers
  wash_lb_hosp     hospitality pounds over the wash load scales. Every load into a tunnel or
                   washer-extractor is weighed, whatever line it came from
  wash_lb_hc       same, healthcare
  gas_therms       plant gas meter. One meter per plant, feeds boilers and direct-fired dryers
  gas_read         A actual, E estimated. An E week is corrected in the following week's reading
  water_kgal       city meter
  elec_kwh         utility meter
  avg_oat_f        outdoor air, weekly mean, nearest airport
  avg_inlet_f      city water temperature at the plant inlet, weekly mean

REWASH_LOG_WEEKLY.XLSX       kept by Textile Quality, same weeks, same plant codes
  rewash_lb_hosp   hospitality pounds sent back to wash
  rewash_lb_hc     healthcare pounds sent back to wash

HOTEL_POUNDS_MONTHLY.CSV     Jul 2023 to Jun 2026, from billing
  210 hotel accounts that report occupied rooms. Other hospitality accounts are not in this file,
  so it does not add up to the plant hospitality pounds.
  occupied_rooms   room-nights sold in the month
  clean_lb         clean pounds delivered and billed

Known gaps: none. Storm weeks are in the files as read.
Utility meters are read Sunday night. Load scales are calibrated each January and July.
```

## Email\_2025-01-10\_Second\_Night\_calls.eml

[Open the file](inputs/Email_2025-01-10_Second_Night_calls.eml) · email, 1 KB

```
From: Mark Ward <mward@conwaylinenservice.com>
To: Account Managers <accountmanagers@conwaylinenservice.com>
Cc: Beverly Mendoza <bmendoza@conwaylinenservice.com>
Date: Fri, 10 Jan 2025 14:22:07 -0500
Subject: Second Night: who to call first

Team,

Second Night goes live 1 February. Call list is attached.

I took the October to December pounds per occupied room for each account, divided it by the figure for its segment and sorted high to low. Work down from the top. Those hotels have the most to cut, and the GMs already know their linen bill went up last quarter, so it is an easy conversation.

We stop at 70 signed. I expect that takes 90 to 100 calls.

Please log withdrawals with a date. I will leave them out of the results, since they did not do the program.

Mark

Mark Ward
Director, Customer Programs
Conway Linen Service, Inc., Orlando
```

## Email\_2026-07-08\_RE\_Scorecard\_replacement.eml

[Open the file](inputs/Email_2026-07-08_RE_Scorecard_replacement.eml) · email, 2 KB

```
From: Clyde Wallace <cwallace@conwaylinenservice.com>
To: Willie Jensen <wjensen@conwaylinenservice.com>, Leticia Montgomery <lmontgomery@conwaylinenservice.com>, Mark Ward <mward@conwaylinenservice.com>
Cc: Chief Sustainability Officer <cso@conwaylinenservice.com>
Date: Wed, 08 Jul 2026 07:51:40 -0400
Subject: RE: Scorecard replacement, points from each department

All,

Mine, for the file:

1. KIS ozone. Leave out the three weeks from 17 November. Generator 2 was down, the plant was on hot formulas, and those weeks say nothing about ozone.
2. JAX lighting and air. The scorecard says we used more power after the job. We fixed 61 leaks and changed 480 fixtures. I have asked Bayline to price meters on both circuits so we can settle it.
3. DAB. I would like ozone and the dryer controls in before the spring peak. Dryer controls can wait a few weeks if it helps.
4. ORL water heaters. My crew is booked for 5 October. I can live with a later date inside the Register window.

Clyde

Clyde Wallace
Vice President, Plant Engineering

-----Original Message-----
From: Mark Ward
Sent: Tuesday, July 7, 2026 4:36 PM
To: Clyde Wallace; Willie Jensen; Leticia Montgomery
Subject: RE: Scorecard replacement, points from each department

Second Night beat its target and I do not want to reopen it. For phase 2 I will pull the April to June figures and work from the top again, 40 hotels for October and 40 for January.

Beverly's scorecard line for the plants has ORL therms per pound up about 1% in the year after Second Night started, and ORL has the most hotels in it. People ask me about that. I do not have a good answer.

Mark

-----Original Message-----
From: Leticia Montgomery
Sent: Tuesday, July 7, 2026 11:08 AM
To: Clyde Wallace; Willie Jensen; Mark Ward
Subject: RE: Scorecard replacement, points from each department

The rewash log is current through June and is in the shared folder. Ozone formulas for healthcare linen are still not validated for barrier work, which is why the Osceola linen went to Tampa. That will not change before 2028.

Leticia
```

## Hotel\_Pounds\_Monthly.csv

[Open the file](inputs/Hotel_Pounds_Monthly.csv) · CSV table, 544 KB

| account\_no | property | segment | plant | month | occupied\_rooms | clean\_lb |
|---|---|---|---|---|---|---|
| 10115 | Live Oak Villas &amp; Resort Winter Park | Resort | ORL | 2023-07 | 1640 | 24449 |
| 10115 | Live Oak Villas &amp; Resort Winter Park | Resort | ORL | 2023-08 | 1565 | 19749 |
| 10115 | Live Oak Villas &amp; Resort Winter Park | Resort | ORL | 2023-09 | 1376 | 18250 |
| 10115 | Live Oak Villas &amp; Resort Winter Park | Resort | ORL | 2023-10 | 1648 | 22458 |
| 10115 | Live Oak Villas &amp; Resort Winter Park | Resort | ORL | 2023-11 | 1694 | 20941 |
| 10115 | Live Oak Villas &amp; Resort Winter Park | Resort | ORL | 2023-12 | 1893 | 21716 |
| 10115 | Live Oak Villas &amp; Resort Winter Park | Resort | ORL | 2024-01 | 1922 | 22950 |
| 10115 | Live Oak Villas &amp; Resort Winter Park | Resort | ORL | 2024-02 | 1955 | 25308 |
| 10115 | Live Oak Villas &amp; Resort Winter Park | Resort | ORL | 2024-03 | 2139 | 31139 |
| 10115 | Live Oak Villas &amp; Resort Winter Park | Resort | ORL | 2024-04 | 1910 | 27781 |
| 10115 | Live Oak Villas &amp; Resort Winter Park | Resort | ORL | 2024-05 | 1910 | 29269 |
| 10115 | Live Oak Villas &amp; Resort Winter Park | Resort | ORL | 2024-06 | 1714 | 23806 |
| 10115 | Live Oak Villas &amp; Resort Winter Park | Resort | ORL | 2024-07 | 1658 | 21119 |
| 10115 | Live Oak Villas &amp; Resort Winter Park | Resort | ORL | 2024-08 | 1607 | 18267 |
| 10115 | Live Oak Villas &amp; Resort Winter Park | Resort | ORL | 2024-09 | 1283 | 13950 |
| 10115 | Live Oak Villas &amp; Resort Winter Park | Resort | ORL | 2024-10 | 1491 | 16327 |
| 10115 | Live Oak Villas &amp; Resort Winter Park | Resort | ORL | 2024-11 | 1598 | 17958 |
| 10115 | Live Oak Villas &amp; Resort Winter Park | Resort | ORL | 2024-12 | 1507 | 15603 |
| 10115 | Live Oak Villas &amp; Resort Winter Park | Resort | ORL | 2025-01 | 1683 | 19163 |
| 10115 | Live Oak Villas &amp; Resort Winter Park | Resort | ORL | 2025-02 | 1861 | 21343 |
| 10115 | Live Oak Villas &amp; Resort Winter Park | Resort | ORL | 2025-03 | 1830 | 20739 |
| 10115 | Live Oak Villas &amp; Resort Winter Park | Resort | ORL | 2025-04 | 1799 | 20430 |
| 10115 | Live Oak Villas &amp; Resort Winter Park | Resort | ORL | 2025-05 | 1861 | 25349 |
| 10115 | Live Oak Villas &amp; Resort Winter Park | Resort | ORL | 2025-06 | 1613 | 21557 |
| 10115 | Live Oak Villas &amp; Resort Winter Park | Resort | ORL | 2025-07 | 1519 | 18649 |
| 10115 | Live Oak Villas &amp; Resort Winter Park | Resort | ORL | 2025-08 | 1472 | 16945 |
| 10115 | Live Oak Villas &amp; Resort Winter Park | Resort | ORL | 2025-09 | 1405 | 18201 |
| 10115 | Live Oak Villas &amp; Resort Winter Park | Resort | ORL | 2025-10 | 1466 | 17089 |
| 10115 | Live Oak Villas &amp; Resort Winter Park | Resort | ORL | 2025-11 | 1569 | 19070 |
| 10115 | Live Oak Villas &amp; Resort Winter Park | Resort | ORL | 2025-12 | 1871 | 23511 |
| 10115 | Live Oak Villas &amp; Resort Winter Park | Resort | ORL | 2026-01 | 1859 | 19005 |
| 10115 | Live Oak Villas &amp; Resort Winter Park | Resort | ORL | 2026-02 | 1864 | 21766 |
| 10115 | Live Oak Villas &amp; Resort Winter Park | Resort | ORL | 2026-03 | 2007 | 23221 |
| 10115 | Live Oak Villas &amp; Resort Winter Park | Resort | ORL | 2026-04 | 1922 | 21304 |
| 10115 | Live Oak Villas &amp; Resort Winter Park | Resort | ORL | 2026-05 | 1881 | 21280 |
| 10115 | Live Oak Villas &amp; Resort Winter Park | Resort | ORL | 2026-06 | 1630 | 19953 |
| 10123 | Beacon Inn Altamonte Springs | Select service | ORL | 2023-07 | 1577 | 13195 |
| 10123 | Beacon Inn Altamonte Springs | Select service | ORL | 2023-08 | 1388 | 11650 |
| 10123 | Beacon Inn Altamonte Springs | Select service | ORL | 2023-09 | 1350 | 11137 |
| 10123 | Beacon Inn Altamonte Springs | Select service | ORL | 2023-10 | 1283 | 9854 |
| 10123 | Beacon Inn Altamonte Springs | Select service | ORL | 2023-11 | 1379 | 8947 |
| 10123 | Beacon Inn Altamonte Springs | Select service | ORL | 2023-12 | 1532 | 11696 |
| 10123 | Beacon Inn Altamonte Springs | Select service | ORL | 2024-01 | 1624 | 12285 |
| 10123 | Beacon Inn Altamonte Springs | Select service | ORL | 2024-02 | 1653 | 10961 |
| 10123 | Beacon Inn Altamonte Springs | Select service | ORL | 2024-03 | 1901 | 14054 |
| 10123 | Beacon Inn Altamonte Springs | Select service | ORL | 2024-04 | 1715 | 12385 |
| 10123 | Beacon Inn Altamonte Springs | Select service | ORL | 2024-05 | 1609 | 12518 |
| 10123 | Beacon Inn Altamonte Springs | Select service | ORL | 2024-06 | 1596 | 12285 |
| 10123 | Beacon Inn Altamonte Springs | Select service | ORL | 2024-07 | 1538 | 12662 |
| 10123 | Beacon Inn Altamonte Springs | Select service | ORL | 2024-08 | 1315 | 10552 |
| 10123 | Beacon Inn Altamonte Springs | Select service | ORL | 2024-09 | 1385 | 10932 |
| 10123 | Beacon Inn Altamonte Springs | Select service | ORL | 2024-10 | 1346 | 10392 |
| 10123 | Beacon Inn Altamonte Springs | Select service | ORL | 2024-11 | 1416 | 11504 |
| 10123 | Beacon Inn Altamonte Springs | Select service | ORL | 2024-12 | 1558 | 11109 |
| 10123 | Beacon Inn Altamonte Springs | Select service | ORL | 2025-01 | 1808 | 14035 |
| 10123 | Beacon Inn Altamonte Springs | Select service | ORL | 2025-02 | 1564 | 12346 |
| 10123 | Beacon Inn Altamonte Springs | Select service | ORL | 2025-03 | 1806 | 13368 |
| 10123 | Beacon Inn Altamonte Springs | Select service | ORL | 2025-04 | 1766 | 13118 |
| 10123 | Beacon Inn Altamonte Springs | Select service | ORL | 2025-05 | 1828 | 13255 |

… (7,501 more rows in the original file)

## IA-26-014\_Sustainability\_Benefits\_Audit.pdf

[Open the file](inputs/IA-26-014_Sustainability_Benefits_Audit.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Conway Linen Service, Inc.  Internal Audit  IA-26-014
Page 1
Internal Audit Report IA-26-014
Measurement of sustainability benefits
Issued
To
From
Period reviewed
19 June 2026
Astrid Gonzalez, Chief Financial Officer
Vernon Arnold, Director, Internal Audit
January 2023 to May
2026
Conclusion
Unsatisfactory. Conway has spent $3.87 million on five closed initiatives. The Sustainability Scorecard
(v2.1) says three met their target and two did not. We could not rely on any of the five results.
What we did
We gave the Scorecard procedure, the Initiative Register and the plant data to two audit staff who had not
worked with them. Each worked alone. We also read the capital requests behind the five initiatives and 11
board slides that quote Scorecard results.
Findings
No.
Finding
Rating
1
The two staff reached different answers on three of five initiatives. The procedure does not say which weeks
to leave out, so each made their own choice after seeing the numbers.
High
2
Results are given as one number with no statement of how far off it could be.
High
3
Twelve weeks before is compared with twelve weeks after, whatever else changed at the plant in between.
High
4
Each initiative is judged on one utility. Effects on the other utilities are not reported.
Medium
5
Scorecard percentages were added together on two board slides and described as the total reduction.
Medium
6
No capital request since 2023 says how the saving will be measured. In one case the question came up
after the old equipment had been scrapped.
Medium

--- page 2 of 2 ---
Conway Linen Service, Inc.  Internal Audit  IA-26-014
Page 2
Requirements for the replacement method
R1. Same data, same answer. Two people working apart, from the source files and the written method
only, must reach the same verdict. They will have Excel. They will not have statistical software, add-ins or
macros.
R2. Verdicts. The line is 80% of the approved saving in the Register. State the saving with its two-sided
90% confidence interval. If the whole interval is at or above the line, the initiative is successful. If the whole
interval is below the line, it is unsuccessful. If the interval crosses the line there is no verdict, and the
method must say what would produce one, or that nothing practical will.
R3. Exclusions. The rule for leaving data out must be written down before results are run, and must apply
to every initiative. List each week or account left out, with the reason.
R4. Before money is spent. Each new capital request must state whether the planned measurement can
reach a verdict in the time allowed.
R5. Units. Report results in the units metered, in dollars at current rates, and in t CO2e. No saving may be
counted twice.
Management response
Accepted. The Scorecard is withdrawn for new decisions from 19 June 2026. The Chief Sustainability
Officer will issue a replacement method and rerun the five closed initiatives for the Capital Review
Committee meeting of 28 July 2026. A. Gonzalez, 26 June 2026.
Follow-up
Internal Audit will repeat the two-person test on the replacement in August 2026. We will choose one
closed initiative without notice.
```

## Initiative\_Register.xlsx

[Open the file](inputs/Initiative_Register.xlsx) · Excel workbook, 9 KB

**Sheet: Closed**

| Initiative Register, Conway Linen Service, Inc.   Status at 10 July 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Approved saving % is the share of what the site, or the account group, would have used without the initiative. |   |   |   |   |   |   |   |   |   |   |   |
| ID | Site | Initiative | Measure | Approved saving % | Approved saving per year | Capital, \$ | Work started | Accepted | Commissioning complete | Spending waiting on the verdict | Notes |
| C-1 | KIS | Ozone low-temperature wash, all four tunnels and washer-extractors | Gas | 14 | 101,000 therms | 612000 | 2025-02-10 | 2025-03-03 | 2025-03-31 | None. Template for P-02. | Vendor claim at acceptance 18%. |
| C-2 | ORL | Wastewater heat recovery, pit to incoming cold water | Gas | 12 | 111,000 therms | 1280000 | 2026-02-16 | 2026-03-09 | 2026-03-09 | \$2,100,000 (KIS, TPA, JAX) in the FY2028 plan, held for a verdict | Closed for accounting 30 April 2026. |
| C-3 | TPA | Wash-water recycling, ceramic membrane skid | Water | 25 | 8,600 kgal | 1740000 | 2025-03-03 | 2025-03-24 | 2025-04-07 | None. ORL study deferred after the scorecard result. | Request covered water and sewer only. |
| C-4 | JAX | LED relamp and compressed-air leak repair | Electricity | 4 | 93,000 kWh | 88000 | 2025-05-12 | 2025-06-09 | 2025-06-09 | None. Same work already done at other plants in 2022 and 2023. | No circuit readings were taken before the work. |
| C-5 | ORL, KIS, DAB, FTM | Second Night linen reuse, hotel accounts | Pounds per occupied room | 8 | 1,506,000 lb; 47,400 therms at 0.0315 therms/lb | 146000 | 2025-01-13 | 2025-02-01 | 2025-02-01 | Phase 2 is P-07. | Run by Customer Programs. Hotels pay by the clean pound. |

**Sheet: Pipeline**

| Pipeline, FY2027 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Planned start can slip, not move forward, up to the latest start. Later than that needs a new capital request. |   |   |   |   |   |   |   |   |   |   |   |
| ID | Site | Initiative | Measure | Requested saving % | Requested saving per year | Capital, \$ | Planned start of work | Latest start of work | Weeks from start to steady running | Spending waiting on the verdict | Notes |
| P-01 | ORL | Direct-contact water heaters replacing steam heating of wash water | Gas | 14 | 124,000 therms | 1050000 | 2026-10-05 | 2026-11-30 | 4 | None. ORL is the last plant on steam-heated water. |   |
| P-02 | DAB | Ozone low-temperature wash | Gas | 14 | 61,500 therms | 540000 | 2026-11-02 | 2026-12-28 | 4 | \$1,550,000 (ORL, TPA, FTM) | Saving taken from the C-1 request. |
| P-03 | DAB | Infrared moisture control on dryers | Gas | 5 | 22,000 therms | 118000 | 2026-12-07 | 2027-02-01 | 2 | \$640,000 (five plants) |   |
| P-04 | JAX | Variable-speed drives, boiler and dryer exhaust fans | Electricity | 3 | 69,800 kWh | 41000 | 2026-10-19 | 2026-12-14 | 1 | \$230,000 (five plants) | Fans run at fixed speed today. |
| P-05 | FTM | Rooftop solar, 380 kW, 12-year equipment lease | Electricity | 31 | 560,000 kWh | 0 | 2026-11-16 | 2027-01-11 | 2 | None | Lease \$31,000 a year. Inverter output meter (revenue grade) included. Lessor keeps the renewable energy certificates. |
| P-06 | TPA | Press-water return to pre-wash | Water | 2.5 | 810 kgal | 36000 | 2027-01-11 | 2027-03-08 | 1 | None. Needs the recycling skid, which only TPA has. |   |
| P-07 | ORL, KIS, DAB, FTM | Second Night phase 2, 80 more hotels | Pounds per occupied room | 8 | To be set from the hotels signed | 96000 | 2026-10-01 | 2026-12-01 | 0 | None | Customer Programs can sign up to 40 hotels a quarter. |
| P-08 | FTM | Thermostat setback, offices and finishing area | Electricity | 1.5 | 26,800 kWh | 9500 | 2026-09-21 | 2026-11-16 | 0 | None |   |

**Sheet: Rates and factors**

| Rates and emission factors |   |   |   |   |   |
|---|---|---|---|---|---|
| Item | Unit | 2023 | 2024 | 2025 | Source |
| Natural gas, delivered | \$ per therm | 1.12 | 1.02 | 1.06 | A/P, weighted average of six plants |
| Electricity | \$ per kWh | 0.101 | 0.103 | 0.104 | A/P, weighted average of six plants |
| Water and sewer | \$ per kgal | 10.95 | 11.4 | 11.85 | A/P, weighted average of six plants |
| Natural gas | t CO2e per therm | 0.0053 | 0.0053 | 0.0053 | Company GHG inventory |
| Electricity, location-based | t CO2e per kWh | 0.0004 | 0.0004 | 0.0004 | Company GHG inventory |
| Electricity, market-based | t CO2e per kWh | 0.0004 | 0.0004 | 0.0004 | Company GHG inventory. No certificates or green tariff held. |

## Plant\_Change\_Log.xlsx

[Open the file](inputs/Plant_Change_Log.xlsx) · Excel workbook, 8 KB

**Sheet: Change log**

| Entry | Date | Plant | Item | What was done | By |
|---|---|---|---|---|---|
| CL-301 | 2023-01-16 | TPA | Ironer 2 | Roll pads replaced, like for like | R. Pike |
| CL-302 | 2023-02-06 | ORL | Tunnel 1 | Transfer pump seal | Contractor |
| CL-303 | 2023-02-27 | JAX | Soil sort | Conveyor belt 3 replaced | In house |
| CL-304 | 2023-03-20 | FTM | Boiler 1 | Annual inspection passed, no adjustments | State inspector |
| CL-305 | 2023-04-10 | KIS | Folder 4 | Photo-eye kit fitted | In house |
| CL-306 | 2023-05-15 | DAB | Washer-extractor 6 | Bearing set replaced | Contractor |
| CL-307 | 2023-06-05 | ORL | Office | Carpet and paint, front office | Contractor |
| CL-308 | 2023-07-10 | TPA | Boiler 2 | Annual inspection passed, no adjustments | State inspector |
| CL-309 | 2023-08-14 | KIS | Production | Osceola hospital contract starts, about 65,000 clean lb a week of healthcare linen | Operations |
| CL-310 | 2023-09-11 | JAX | Dryer 5 | Drive motor replaced, same rating | In house |
| CL-311 | 2023-10-30 | TPA | Production | Hillsborough surgical-center contract ends, about 65,000 clean lb a week of healthcare linen | Operations |
| CL-312 | 2023-12-04 | FTM | Dock | Dock leveller 2 repaired | Contractor |
| CL-313 | 2024-01-22 | ORL | Ironer 5 | Vacuum motor replaced, same rating | In house |
| CL-314 | 2024-02-12 | DAB | Water softener | Resin changed | Contractor |
| CL-315 | 2024-03-04 | KIS | Boiler 1 | Annual inspection passed, no adjustments | State inspector |
| CL-316 | 2024-03-25 | TPA | Press 1 | Membrane replaced | In house |
| CL-317 | 2024-04-15 | JAX | Meters | Gas company changed the meter index, same multiplier. Check reading agreed | Utility |
| CL-318 | 2024-05-20 | FTM | Folder 1 | Belt and bearing kit | In house |
| CL-319 | 2024-06-17 | ORL | Tunnel 2 | Compartment seals 4 to 8 replaced | Contractor |
| CL-320 | 2024-07-15 | KIS | Dryer 3 | Burner nozzle cleaned, output unchanged | In house |
| CL-321 | 2024-08-05 | DAB | Roof | Leak repair over soil dock | Contractor |
| CL-322 | 2024-09-26 | TPA | Site | Hurricane Helene. Two shifts lost. Week of 23 Sep | Operations |
| CL-323 | 2024-10-09 | ALL | Site | Hurricane Milton. TPA down 5 days, FTM 4, DAB 3, ORL and KIS 2. Linen moved between plants. Boilers held on standby. Week of 7 Oct | Operations |
| CL-324 | 2024-10-14 | TPA | Site | Restart after storm, reduced volume to 20 Oct. FTM back to near normal 15 Oct | Operations |
| CL-325 | 2024-11-11 | JAX | Ironer 1 | Roll pads replaced, like for like | R. Pike |
| CL-326 | 2024-12-02 | ORL | Boilers 1 and 2 | Annual inspection passed. O2 trim on boiler 2 noted as sticking | State inspector |
| CL-327 | 2025-01-13 | FTM | Dryer 2 | Door seal | In house |
| CL-328 | 2025-02-10 | KIS | C-1 | Ozone installation starts. Tunnels down in turn to 2 Mar | Contractor |
| CL-329 | 2025-03-03 | KIS | C-1 | Accepted. Formulas moved to low temperature one tunnel at a time, finished 30 Mar | Chemical vendor |
| CL-330 | 2025-03-03 | TPA | C-3 | Membrane skid installation starts. Extra rinse water to drain until 23 Mar | Contractor |
| CL-331 | 2025-03-24 | TPA | C-3 | Accepted. Ran at part flow until 6 Apr | Contractor |
| CL-332 | 2025-03-31 | KIS, TPA | Production | Osceola hospital linen moved from KIS to TPA | Operations |
| CL-333 | 2025-05-12 | JAX | C-4 | Relamp and leak repair starts. Finished 8 Jun | Contractor |
| CL-334 | 2025-06-23 | DAB | Ironer 3 | Guide tapes replaced | In house |
| CL-335 | 2025-07-21 | ORL | Dock | Trailer restraint, door 9 | Contractor |
| CL-336 | 2025-08-11 | FTM | Boiler 1 | Annual inspection passed, no adjustments | State inspector |
| CL-337 | 2025-09-08 | KIS | Folder 2 | Control board replaced | In house |
| CL-338 | 2025-10-06 | TPA | C-3 | Membranes cleaned in place, 6 hours | In house |
| CL-339 | 2025-11-17 | KIS | C-1 | Ozone generator 2 failed. Formulas returned to hot wash. Back in service 8 Dec | Chemical vendor |
| CL-340 | 2025-12-15 | JAX | Dryer 1 | Lint screen replaced | In house |
| CL-341 | 2026-01-12 | DAB | Press 1 | Hydraulic hose set | Contractor |
| CL-342 | 2026-02-16 | ORL | C-2 | Heat recovery installation starts. Pit and tie-ins, finished 8 Mar | Contractor |
| CL-343 | 2026-02-24 | ORL | Boilers 1 and 2 | Burners re-tuned and O2 trim repaired while down for C-2. Stack test 78.9% before, 81.2% after. Report B-2217 | Boiler contractor |
| CL-344 | 2026-03-09 | ORL | C-2 | Accepted. Full flow from first day | Contractor |
| CL-345 | 2026-04-20 | FTM | Ironer 2 | Chest descaled | In house |
| CL-346 | 2026-05-18 | KIS | Roof | Exhaust curb flashing | Contractor |
| CL-347 | 2026-06-08 | TPA | C-3 | Membranes cleaned in place, 5 hours | In house |

## Plant\_Weekly\_Utilities.csv

[Open the file](inputs/Plant_Weekly_Utilities.csv) · CSV table, 62 KB

| week\_start | plant | wash\_lb\_hosp | wash\_lb\_hc | gas\_therms | gas\_read | water\_kgal | elec\_kwh | avg\_oat\_f | avg\_inlet\_f |
|---|---|---|---|---|---|---|---|---|---|
| 2023-01-02 | DAB | 276110 | 25510 | 9461 | A | 424.3 | 31210 | 56.0 | 71.9 |
| 2023-01-02 | FTM | 321840 | 20450 | 10797 | A | 513.0 | 34540 | 62.3 | 71.6 |
| 2023-01-02 | JAX | 242160 | 148820 | 12947 | A | 751.5 | 42030 | 55.1 | 69.5 |
| 2023-01-02 | KIS | 296490 | 49910 | 11152 | A | 548.6 | 38320 | 63.5 | 71.0 |
| 2023-01-02 | ORL | 592610 | 40990 | 18469 | A | 909.5 | 67600 | 67.1 | 70.4 |
| 2023-01-02 | TPA | 374080 | 135150 | 14726 | A | 806.9 | 52050 | 63.2 | 71.1 |
| 2023-01-09 | DAB | 274710 | 28190 | 9266 | A | 454.6 | 32030 | 58.0 | 70.7 |
| 2023-01-09 | FTM | 297710 | 21490 | 9532 | A | 465.5 | 32840 | 64.9 | 71.6 |
| 2023-01-09 | JAX | 230500 | 160780 | 12823 | A | 728.9 | 41760 | 51.8 | 69.0 |
| 2023-01-09 | KIS | 276010 | 51190 | 10576 | A | 547.8 | 36760 | 65.3 | 70.9 |
| 2023-01-09 | ORL | 594590 | 40890 | 17984 | A | 903.7 | 62160 | 61.5 | 70.1 |
| 2023-01-09 | TPA | 416880 | 132030 | 15896 | A | 885.5 | 53830 | 59.1 | 69.7 |
| 2023-01-16 | DAB | 265850 | 27150 | 9214 | A | 480.1 | 30660 | 60.0 | 69.6 |
| 2023-01-16 | FTM | 320110 | 20150 | 9963 | A | 497.5 | 33270 | 64.9 | 70.0 |
| 2023-01-16 | JAX | 269130 | 160030 | 13973 | A | 775.9 | 44660 | 55.7 | 68.1 |
| 2023-01-16 | KIS | 261820 | 51350 | 10995 | A | 511.6 | 33880 | 62.1 | 67.9 |
| 2023-01-16 | ORL | 591520 | 41900 | 18289 | A | 919.1 | 61940 | 63.8 | 70.3 |
| 2023-01-16 | TPA | 377720 | 135580 | 16001 | A | 870.4 | 51940 | 66.6 | 69.6 |
| 2023-01-23 | DAB | 264570 | 27100 | 9353 | A | 435.6 | 30850 | 58.1 | 70.8 |
| 2023-01-23 | FTM | 280770 | 20190 | 9089 | A | 433.5 | 28920 | 61.7 | 70.4 |
| 2023-01-23 | JAX | 248200 | 146770 | 13181 | A | 690.9 | 41070 | 53.1 | 67.8 |
| 2023-01-23 | KIS | 292140 | 46950 | 10741 | A | 574.1 | 35730 | 57.5 | 70.5 |
| 2023-01-23 | ORL | 516460 | 41210 | 16945 | A | 791.1 | 59360 | 65.1 | 70.3 |
| 2023-01-23 | TPA | 421210 | 126300 | 17283 | A | 892.6 | 50560 | 58.9 | 70.4 |
| 2023-01-30 | DAB | 295600 | 27360 | 9615 | A | 493.1 | 33340 | 59.3 | 69.6 |
| 2023-01-30 | FTM | 333400 | 19630 | 9913 | A | 493.1 | 34760 | 66.3 | 70.5 |
| 2023-01-30 | JAX | 256280 | 154810 | 13403 | A | 736.9 | 42090 | 55.9 | 68.3 |
| 2023-01-30 | KIS | 321840 | 50050 | 11406 | A | 590.8 | 37300 | 61.8 | 70.6 |
| 2023-01-30 | ORL | 505710 | 38520 | 16629 | A | 788.8 | 57500 | 63.6 | 70.4 |
| 2023-01-30 | TPA | 401120 | 123420 | 16708 | A | 867.3 | 50270 | 64.0 | 68.3 |
| 2023-02-06 | DAB | 279440 | 28310 | 9187 | A | 481.2 | 31500 | 58.4 | 69.8 |
| 2023-02-06 | FTM | 313470 | 19000 | 10232 | A | 469.5 | 34880 | 64.5 | 70.7 |
| 2023-02-06 | JAX | 258270 | 158770 | 12681 | A | 763.1 | 45250 | 59.3 | 68.3 |
| 2023-02-06 | KIS | 342360 | 48040 | 12006 | A | 610.5 | 37700 | 62.1 | 69.8 |
| 2023-02-06 | ORL | 505830 | 39040 | 16730 | A | 783.1 | 55200 | 60.9 | 67.9 |
| 2023-02-06 | TPA | 422050 | 119630 | 16517 | A | 892.9 | 51520 | 59.1 | 69.1 |
| 2023-02-13 | DAB | 281420 | 25770 | 8986 | A | 476.8 | 32570 | 61.9 | 70.0 |
| 2023-02-13 | FTM | 327790 | 20160 | 9841 | A | 495.7 | 34630 | 66.5 | 71.0 |
| 2023-02-13 | JAX | 222440 | 158510 | 12912 | A | 723.7 | 41950 | 56.2 | 67.4 |
| 2023-02-13 | KIS | 319890 | 48670 | 12002 | A | 569.8 | 36870 | 60.7 | 71.5 |
| 2023-02-13 | ORL | 550390 | 40000 | 17493 | A | 843.2 | 57810 | 62.8 | 70.3 |
| 2023-02-13 | TPA | 410300 | 118890 | 16331 | A | 897.8 | 52150 | 58.7 | 69.5 |
| 2023-02-20 | DAB | 297240 | 26840 | 10284 | A | 486.3 | 33720 | 64.8 | 69.7 |
| 2023-02-20 | FTM | 329040 | 18990 | 10221 | A | 512.7 | 34920 | 66.0 | 70.3 |
| 2023-02-20 | JAX | 225920 | 163900 | 13077 | A | 700.5 | 41090 | 52.2 | 67.8 |
| 2023-02-20 | KIS | 355430 | 51120 | 12830 | A | 622.9 | 40800 | 58.6 | 69.0 |
| 2023-02-20 | ORL | 556290 | 42150 | 17620 | A | 834.4 | 58520 | 59.5 | 69.3 |
| 2023-02-20 | TPA | 448440 | 123790 | 16683 | A | 964.5 | 56850 | 61.8 | 70.1 |
| 2023-02-27 | DAB | 266570 | 27690 | 9270 | A | 457.9 | 28390 | 59.4 | 70.4 |
| 2023-02-27 | FTM | 339880 | 20340 | 10926 | A | 530.3 | 37030 | 73.1 | 71.0 |
| 2023-02-27 | JAX | 242020 | 162270 | 14928 | A | 758.1 | 42900 | 56.1 | 69.3 |
| 2023-02-27 | KIS | 315180 | 48800 | 11525 | A | 535.6 | 39150 | 63.4 | 68.9 |
| 2023-02-27 | ORL | 570830 | 41430 | 17125 | A | 883.8 | 60450 | 62.1 | 71.0 |
| 2023-02-27 | TPA | 440330 | 123360 | 16021 | A | 894.6 | 54570 | 61.9 | 70.6 |
| 2023-03-06 | DAB | 246030 | 26510 | 9087 | A | 423.1 | 28070 | 60.4 | 71.7 |
| 2023-03-06 | FTM | 301100 | 21450 | 10388 | A | 477.6 | 33690 | 65.6 | 71.9 |
| 2023-03-06 | JAX | 245940 | 156720 | 14604 | A | 753.0 | 40540 | 55.6 | 69.9 |
| 2023-03-06 | KIS | 352790 | 50560 | 12428 | A | 638.2 | 42030 | 59.5 | 69.9 |
| 2023-03-06 | ORL | 590430 | 43330 | 16736 | A | 921.9 | 62850 | 68.3 | 71.2 |

… (1,033 more rows in the original file)

## Rewash\_Log\_Weekly.xlsx

[Open the file](inputs/Rewash_Log_Weekly.xlsx) · Excel workbook, 30 KB

**Sheet: Read me**

- Conway Linen Service, Inc.  \|  Textile Quality
- Rewash log, weekly, all plants
- Owner: Leticia Montgomery
- Source: finishing-line reject scale, by plant. Extracted 2 July 2026.
- Pounds are soil-sort weight of linen rejected at ironer, folder or final inspection and sent back to wash.
- Reject codes 01 to 14 combined. Textiles ragged out at inspection are not in this log.

**Sheet: ORL**

| week\_start | rewash\_lb\_hosp | rewash\_lb\_hc |
|---|---|---|
| 2023-01-02 | 19850 | 1950 |
| 2023-01-09 | 15480 | 1910 |
| 2023-01-16 | 22080 | 1640 |
| 2023-01-23 | 18820 | 1610 |
| 2023-01-30 | 18270 | 1970 |
| 2023-02-06 | 19910 | 1760 |
| 2023-02-13 | 20690 | 1670 |
| 2023-02-20 | 20690 | 1310 |
| 2023-02-27 | 16900 | 2010 |
| 2023-03-06 | 19660 | 1720 |
| 2023-03-13 | 20350 | 2050 |
| 2023-03-20 | 25800 | 2210 |
| 2023-03-27 | 24120 | 1810 |
| 2023-04-03 | 23530 | 1930 |
| 2023-04-10 | 22010 | 2140 |
| 2023-04-17 | 14250 | 1920 |
| 2023-04-24 | 15090 | 2200 |
| 2023-05-01 | 19780 | 2000 |
| 2023-05-08 | 18790 | 2240 |
| 2023-05-15 | 17650 | 1350 |
| 2023-05-22 | 13840 | 1610 |
| 2023-05-29 | 16510 | 2030 |
| 2023-06-05 | 18620 | 2100 |
| 2023-06-12 | 17620 | 2180 |
| 2023-06-19 | 19210 | 2080 |
| 2023-06-26 | 15880 | 1500 |
| 2023-07-03 | 21000 | 1960 |
| 2023-07-10 | 16980 | 1950 |
| 2023-07-17 | 17460 | 1360 |
| 2023-07-24 | 16580 | 1830 |
| 2023-07-31 | 19690 | 1880 |
| 2023-08-07 | 20610 | 1920 |
| 2023-08-14 | 18460 | 2270 |
| 2023-08-21 | 21160 | 1700 |
| 2023-08-28 | 16150 | 1770 |
| 2023-09-04 | 19550 | 1940 |
| 2023-09-11 | 19110 | 1760 |
| 2023-09-18 | 17190 | 2030 |
| 2023-09-25 | 17350 | 1620 |
| 2023-10-02 | 16200 | 1870 |
| 2023-10-09 | 20650 | 1660 |
| 2023-10-16 | 17570 | 1950 |
| 2023-10-23 | 16340 | 2100 |
| 2023-10-30 | 19060 | 1780 |
| 2023-11-06 | 20220 | 1780 |
| 2023-11-13 | 19170 | 1620 |
| 2023-11-20 | 19290 | 1540 |
| 2023-11-27 | 17950 | 1590 |
| 2023-12-04 | 17240 | 1540 |
| 2023-12-11 | 14810 | 1730 |
| 2023-12-18 | 21870 | 2010 |
| 2023-12-25 | 17730 | 1740 |
| 2024-01-01 | 20480 | 1910 |
| 2024-01-08 | 16040 | 1990 |
| 2024-01-15 | 19020 | 2000 |
| 2024-01-22 | 18070 | 2010 |
| 2024-01-29 | 21560 | 1660 |
| 2024-02-05 | 24850 | 1960 |
| 2024-02-12 | 22890 | 1410 |

… (123 more rows in the original file)

**Sheet: KIS**

| week\_start | rewash\_lb\_hosp | rewash\_lb\_hc |
|---|---|---|
| 2023-01-02 | 9680 | 2080 |
| 2023-01-09 | 10770 | 2490 |
| 2023-01-16 | 7990 | 2000 |
| 2023-01-23 | 10550 | 1940 |
| 2023-01-30 | 12720 | 2140 |
| 2023-02-06 | 13090 | 2100 |
| 2023-02-13 | 11030 | 1730 |
| 2023-02-20 | 12600 | 2710 |
| 2023-02-27 | 11140 | 1850 |
| 2023-03-06 | 12700 | 2140 |
| 2023-03-13 | 9100 | 2150 |
| 2023-03-20 | 11160 | 2080 |
| 2023-03-27 | 9150 | 2240 |
| 2023-04-03 | 11940 | 2150 |
| 2023-04-10 | 11710 | 2270 |
| 2023-04-17 | 13650 | 1930 |
| 2023-04-24 | 12060 | 2180 |
| 2023-05-01 | 10820 | 2050 |
| 2023-05-08 | 14320 | 2390 |
| 2023-05-15 | 9770 | 2170 |
| 2023-05-22 | 10770 | 2280 |
| 2023-05-29 | 15520 | 2440 |
| 2023-06-05 | 11020 | 1750 |
| 2023-06-12 | 12720 | 2520 |
| 2023-06-19 | 12040 | 2520 |
| 2023-06-26 | 13230 | 2320 |
| 2023-07-03 | 11430 | 2100 |
| 2023-07-10 | 9630 | 1890 |
| 2023-07-17 | 12290 | 2190 |
| 2023-07-24 | 9730 | 1910 |
| 2023-07-31 | 9930 | 1990 |
| 2023-08-07 | 10470 | 2300 |
| 2023-08-14 | 12210 | 5470 |
| 2023-08-21 | 8530 | 6620 |
| 2023-08-28 | 8610 | 4870 |
| 2023-09-04 | 9330 | 4370 |
| 2023-09-11 | 12420 | 5280 |
| 2023-09-18 | 10740 | 4480 |
| 2023-09-25 | 9130 | 4230 |
| 2023-10-02 | 9950 | 3410 |
| 2023-10-09 | 10390 | 5030 |
| 2023-10-16 | 12020 | 4250 |
| 2023-10-23 | 10160 | 4630 |
| 2023-10-30 | 9410 | 4040 |
| 2023-11-06 | 12240 | 3390 |
| 2023-11-13 | 12080 | 5310 |
| 2023-11-20 | 10890 | 4750 |
| 2023-11-27 | 8540 | 4680 |
| 2023-12-04 | 11950 | 3860 |
| 2023-12-11 | 10230 | 5360 |
| 2023-12-18 | 13750 | 5210 |
| 2023-12-25 | 14940 | 5250 |
| 2024-01-01 | 12330 | 5060 |
| 2024-01-08 | 12120 | 4500 |
| 2024-01-15 | 12210 | 4890 |
| 2024-01-22 | 12360 | 4910 |
| 2024-01-29 | 15430 | 5130 |
| 2024-02-05 | 13300 | 5530 |
| 2024-02-12 | 13260 | 4300 |

… (123 more rows in the original file)

**Sheet: TPA**

| week\_start | rewash\_lb\_hosp | rewash\_lb\_hc |
|---|---|---|
| 2023-01-02 | 12590 | 6730 |
| 2023-01-09 | 14380 | 7120 |
| 2023-01-16 | 16660 | 6410 |
| 2023-01-23 | 18080 | 6390 |
| 2023-01-30 | 14610 | 5710 |
| 2023-02-06 | 15980 | 5790 |
| 2023-02-13 | 13650 | 5150 |
| 2023-02-20 | 14520 | 5010 |
| 2023-02-27 | 14840 | 5410 |
| 2023-03-06 | 14270 | 5790 |
| 2023-03-13 | 11870 | 4990 |
| 2023-03-20 | 10590 | 5920 |
| 2023-03-27 | 11010 | 5710 |
| 2023-04-03 | 11370 | 6110 |
| 2023-04-10 | 14500 | 6030 |
| 2023-04-17 | 11110 | 5990 |
| 2023-04-24 | 15380 | 7100 |
| 2023-05-01 | 15050 | 5740 |
| 2023-05-08 | 15420 | 5920 |
| 2023-05-15 | 16380 | 5300 |
| 2023-05-22 | 15270 | 5320 |
| 2023-05-29 | 16720 | 4680 |
| 2023-06-05 | 12260 | 6510 |
| 2023-06-12 | 13750 | 6220 |
| 2023-06-19 | 13790 | 6370 |
| 2023-06-26 | 13360 | 5260 |
| 2023-07-03 | 12570 | 5220 |
| 2023-07-10 | 14200 | 6120 |
| 2023-07-17 | 12590 | 5490 |
| 2023-07-24 | 12440 | 4490 |
| 2023-07-31 | 9630 | 6610 |
| 2023-08-07 | 13480 | 4610 |
| 2023-08-14 | 13180 | 4760 |
| 2023-08-21 | 11690 | 5000 |
| 2023-08-28 | 12030 | 6160 |
| 2023-09-04 | 11860 | 4600 |
| 2023-09-11 | 10440 | 5010 |
| 2023-09-18 | 11620 | 5330 |
| 2023-09-25 | 12350 | 6220 |
| 2023-10-02 | 10420 | 5920 |
| 2023-10-09 | 12230 | 5670 |
| 2023-10-16 | 11510 | 5820 |
| 2023-10-23 | 12670 | 4650 |
| 2023-10-30 | 10840 | 2680 |
| 2023-11-06 | 9010 | 3000 |
| 2023-11-13 | 11820 | 2500 |
| 2023-11-20 | 12910 | 2250 |
| 2023-11-27 | 13670 | 2490 |
| 2023-12-04 | 11960 | 2610 |
| 2023-12-11 | 12790 | 2490 |
| 2023-12-18 | 16670 | 2930 |
| 2023-12-25 | 14200 | 2710 |
| 2024-01-01 | 14480 | 3090 |
| 2024-01-08 | 13420 | 2740 |
| 2024-01-15 | 14810 | 3140 |
| 2024-01-22 | 11480 | 2590 |
| 2024-01-29 | 12400 | 2820 |
| 2024-02-05 | 14370 | 2640 |
| 2024-02-12 | 16960 | 2380 |

… (123 more rows in the original file)

**Sheet: DAB**

| week\_start | rewash\_lb\_hosp | rewash\_lb\_hc |
|---|---|---|
| 2023-01-02 | 10390 | 1210 |
| 2023-01-09 | 11150 | 1210 |
| 2023-01-16 | 9780 | 1110 |
| 2023-01-23 | 9620 | 970 |
| 2023-01-30 | 12660 | 1170 |
| 2023-02-06 | 9740 | 1300 |
| 2023-02-13 | 11460 | 1340 |
| 2023-02-20 | 9840 | 1260 |
| 2023-02-27 | 10340 | 1420 |
| 2023-03-06 | 9930 | 1110 |
| 2023-03-13 | 8600 | 1230 |
| 2023-03-20 | 9760 | 880 |
| 2023-03-27 | 8090 | 1250 |
| 2023-04-03 | 9210 | 1000 |
| 2023-04-10 | 9030 | 1360 |
| 2023-04-17 | 8050 | 820 |
| 2023-04-24 | 11070 | 950 |
| 2023-05-01 | 9750 | 1010 |
| 2023-05-08 | 9160 | 1180 |
| 2023-05-15 | 7540 | 1090 |
| 2023-05-22 | 8110 | 1040 |
| 2023-05-29 | 11060 | 1090 |
| 2023-06-05 | 10270 | 1370 |
| 2023-06-12 | 7930 | 1300 |
| 2023-06-19 | 7190 | 1260 |
| 2023-06-26 | 8920 | 1170 |
| 2023-07-03 | 9990 | 1070 |
| 2023-07-10 | 9910 | 820 |
| 2023-07-17 | 9450 | 830 |
| 2023-07-24 | 8450 | 840 |
| 2023-07-31 | 7790 | 1190 |
| 2023-08-07 | 8300 | 1050 |
| 2023-08-14 | 9350 | 970 |
| 2023-08-21 | 10490 | 1080 |
| 2023-08-28 | 8400 | 1130 |
| 2023-09-04 | 9100 | 1180 |
| 2023-09-11 | 9990 | 1070 |
| 2023-09-18 | 7530 | 1130 |
| 2023-09-25 | 9960 | 1020 |
| 2023-10-02 | 8670 | 1210 |
| 2023-10-09 | 8200 | 1290 |
| 2023-10-16 | 6480 | 1130 |
| 2023-10-23 | 8000 | 1340 |
| 2023-10-30 | 5700 | 990 |
| 2023-11-06 | 7610 | 1200 |
| 2023-11-13 | 8580 | 1240 |
| 2023-11-20 | 9440 | 1350 |
| 2023-11-27 | 9710 | 910 |
| 2023-12-04 | 11670 | 1100 |
| 2023-12-11 | 9310 | 1090 |
| 2023-12-18 | 8500 | 1280 |
| 2023-12-25 | 9240 | 1170 |
| 2024-01-01 | 9590 | 900 |
| 2024-01-08 | 10130 | 930 |
| 2024-01-15 | 10140 | 1040 |
| 2024-01-22 | 10910 | 1230 |
| 2024-01-29 | 12460 | 1130 |
| 2024-02-05 | 10430 | 1150 |
| 2024-02-12 | 8860 | 1070 |

… (123 more rows in the original file)

**Sheet: JAX**

| week\_start | rewash\_lb\_hosp | rewash\_lb\_hc |
|---|---|---|
| 2023-01-02 | 8910 | 6260 |
| 2023-01-09 | 8980 | 7310 |
| 2023-01-16 | 9530 | 5730 |
| 2023-01-23 | 9000 | 7200 |
| 2023-01-30 | 9420 | 6400 |
| 2023-02-06 | 8550 | 7160 |
| 2023-02-13 | 7660 | 6180 |
| 2023-02-20 | 9110 | 7920 |
| 2023-02-27 | 9280 | 6890 |
| 2023-03-06 | 8240 | 5840 |
| 2023-03-13 | 8410 | 7140 |
| 2023-03-20 | 9590 | 8100 |
| 2023-03-27 | 7920 | 7930 |
| 2023-04-03 | 9290 | 7660 |
| 2023-04-10 | 7150 | 7620 |
| 2023-04-17 | 7300 | 8210 |
| 2023-04-24 | 7860 | 6370 |
| 2023-05-01 | 9610 | 6800 |
| 2023-05-08 | 9030 | 6170 |
| 2023-05-15 | 10820 | 7120 |
| 2023-05-22 | 8660 | 7730 |
| 2023-05-29 | 7940 | 6880 |
| 2023-06-05 | 7270 | 8510 |
| 2023-06-12 | 7630 | 7990 |
| 2023-06-19 | 7860 | 6340 |
| 2023-06-26 | 8620 | 7230 |
| 2023-07-03 | 8800 | 7050 |
| 2023-07-10 | 5880 | 7100 |
| 2023-07-17 | 8180 | 7660 |
| 2023-07-24 | 8780 | 7840 |
| 2023-07-31 | 7950 | 6540 |
| 2023-08-07 | 8870 | 7150 |
| 2023-08-14 | 7100 | 5090 |
| 2023-08-21 | 9890 | 6860 |
| 2023-08-28 | 7340 | 6730 |
| 2023-09-04 | 8880 | 6450 |
| 2023-09-11 | 7300 | 7140 |
| 2023-09-18 | 6200 | 7750 |
| 2023-09-25 | 7120 | 7240 |
| 2023-10-02 | 6110 | 7940 |
| 2023-10-09 | 4660 | 6430 |
| 2023-10-16 | 7570 | 7880 |
| 2023-10-23 | 7510 | 7360 |
| 2023-10-30 | 7460 | 7820 |
| 2023-11-06 | 8480 | 7200 |
| 2023-11-13 | 7900 | 5320 |
| 2023-11-20 | 8460 | 5280 |
| 2023-11-27 | 8270 | 7650 |
| 2023-12-04 | 8860 | 7320 |
| 2023-12-11 | 7290 | 5880 |
| 2023-12-18 | 9670 | 6710 |
| 2023-12-25 | 8810 | 6390 |
| 2024-01-01 | 8830 | 7710 |
| 2024-01-08 | 9130 | 5830 |
| 2024-01-15 | 8310 | 5360 |
| 2024-01-22 | 8680 | 9070 |
| 2024-01-29 | 9830 | 6450 |
| 2024-02-05 | 11420 | 8120 |
| 2024-02-12 | 9700 | 6740 |

… (123 more rows in the original file)

**Sheet: FTM**

| week\_start | rewash\_lb\_hosp | rewash\_lb\_hc |
|---|---|---|
| 2023-01-02 | 13320 | 890 |
| 2023-01-09 | 12550 | 870 |
| 2023-01-16 | 11940 | 930 |
| 2023-01-23 | 9700 | 860 |
| 2023-01-30 | 10660 | 910 |
| 2023-02-06 | 11740 | 690 |
| 2023-02-13 | 12830 | 830 |
| 2023-02-20 | 11550 | 850 |
| 2023-02-27 | 10810 | 790 |
| 2023-03-06 | 12240 | 860 |
| 2023-03-13 | 11900 | 1100 |
| 2023-03-20 | 10500 | 850 |
| 2023-03-27 | 11810 | 820 |
| 2023-04-03 | 11900 | 870 |
| 2023-04-10 | 10080 | 950 |
| 2023-04-17 | 11780 | 800 |
| 2023-04-24 | 10600 | 940 |
| 2023-05-01 | 12660 | 970 |
| 2023-05-08 | 11910 | 1150 |
| 2023-05-15 | 13860 | 1020 |
| 2023-05-22 | 12110 | 910 |
| 2023-05-29 | 10770 | 1000 |
| 2023-06-05 | 11980 | 890 |
| 2023-06-12 | 10080 | 1020 |
| 2023-06-19 | 9600 | 930 |
| 2023-06-26 | 9970 | 930 |
| 2023-07-03 | 11480 | 980 |
| 2023-07-10 | 9740 | 830 |
| 2023-07-17 | 12070 | 840 |
| 2023-07-24 | 11530 | 990 |
| 2023-07-31 | 10410 | 850 |
| 2023-08-07 | 12050 | 970 |
| 2023-08-14 | 10750 | 990 |
| 2023-08-21 | 8450 | 1050 |
| 2023-08-28 | 10280 | 880 |
| 2023-09-04 | 7640 | 1000 |
| 2023-09-11 | 7660 | 1010 |
| 2023-09-18 | 8650 | 750 |
| 2023-09-25 | 8770 | 960 |
| 2023-10-02 | 7480 | 1090 |
| 2023-10-09 | 9490 | 920 |
| 2023-10-16 | 9310 | 1190 |
| 2023-10-23 | 9760 | 870 |
| 2023-10-30 | 8900 | 1020 |
| 2023-11-06 | 10260 | 1010 |
| 2023-11-13 | 10910 | 1090 |
| 2023-11-20 | 10520 | 990 |
| 2023-11-27 | 9960 | 870 |
| 2023-12-04 | 9290 | 900 |
| 2023-12-11 | 11730 | 840 |
| 2023-12-18 | 12390 | 650 |
| 2023-12-25 | 10960 | 940 |
| 2024-01-01 | 12130 | 870 |
| 2024-01-08 | 8990 | 880 |
| 2024-01-15 | 11070 | 860 |
| 2024-01-22 | 10870 | 830 |
| 2024-01-29 | 11950 | 970 |
| 2024-02-05 | 9480 | 960 |
| 2024-02-12 | 12220 | 1000 |

… (123 more rows in the original file)

## Scorecard\_Procedure\_v2.1.docx

[Open the file](inputs/Scorecard_Procedure_v2.1.docx) · Word document, 37 KB

#### Sustainability Scorecard procedure

Version 2.1, effective 1 February 2023. Owner: Alan Jordan, Manager, Capital Planning. Withdrawn for new decisions 19 June 2026, see IA-26-014.

##### Purpose

To show in one table whether each closed sustainability initiative met its target.

##### Procedure

1.  Take the utility named in the Initiative Register for the plant where the work was done.

2.  Add up that utility for the 12 full weeks before work started. Divide by the pounds over the wash scales in the same weeks.

3.  Do the same for the 12 weeks from the week of acceptance.

4.  The saving is the percentage drop between the two.

5.  If the saving is 80% or more of the approved saving, enter Met. Otherwise enter Not met.

6.  For hotel programs use pounds per occupied room, three months before and three months after the start, for hotels still in the program.

7.  Leave out any week that is clearly not normal.

##### Results to date

| ID  | Site               | Measure                  | Approved | Scorecard        | Result  | Entered        |
|-----|--------------------|--------------------------|----------|------------------|---------|----------------|
| C-1 | KIS                | Gas per lb               | 14%      | 13.0%            | Met     | June 2025      |
| C-2 | ORL                | Gas per lb               | 12%      | 17.7%            | Met     | June 2026      |
| C-3 | TPA                | Water per lb             | 25%      | 16.2%            | Not met | June 2025      |
| C-4 | JAX                | Electricity per lb       | 4%       | -2.4% (increase) | Not met | September 2025 |
| C-5 | ORL, KIS, DAB, FTM | Pounds per occupied room | 8%       | 8.2%             | Met     | May 2025       |

##### Notes

C-2 entered 8 June 2026 from the first 12 weeks after acceptance. No weeks were left out of any result above.

Results feed the board pack, the capital plan and the annual bonus measure for plant managers.

## Second\_Night\_Enrollment.xlsx

[Open the file](inputs/Second_Night_Enrollment.xlsx) · Excel workbook, 12 KB

**Sheet: Enrollment**

| Call order | Account | Property | Segment | Plant | Q4 2024 lb per occupied room | Q4 2024 segment figure | Ratio to segment | Signed | Start date | Withdrew | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 11785 | Blue Heron Villas &amp; Resort Ormond Beach | Resort | DAB | 14.86 | 12.22 | 1.216 | Y | 2025-02-01 |   |   |
| 2 | 10395 | Banyan Resort Altamonte Springs | Resort | ORL | 14.69 | 12.22 | 1.203 | Y | 2025-02-01 |   |   |
| 3 | 11215 | Kingfisher Hotel &amp; Conference Center St. Cloud | Full service | KIS | 12.13 | 10.12 | 1.199 | Y | 2025-02-01 | 2025-06-22 | General manager change, housekeeping reverted |
| 4 | 11743 | Lantern Hotel Ormond Beach | Full service | DAB | 12.03 | 10.12 | 1.189 | Y | 2025-02-01 |   |   |
| 5 | 11456 | Dunes Plaza Hotel Palm Coast | Full service | DAB | 11.93 | 10.12 | 1.179 | Y | 2025-02-01 |   |   |
| 6 | 10837 | Osprey Suites Altamonte Springs | Extended stay | ORL | 6.2 | 5.27 | 1.178 | Y | 2025-02-01 |   |   |
| 7 | 10468 | Lakefront Plaza Hotel Orlando | Full service | ORL | 11.79 | 10.12 | 1.165 | Y | 2025-02-01 |   |   |
| 8 | 10866 | Causeway Express Inn Altamonte Springs | Select service | ORL | 9.18 | 7.98 | 1.151 | Y | 2025-02-01 |   |   |
| 9 | 10183 | Silver Lake Hotel &amp; Conference Center Lake Buena Vista | Full service | ORL | 11.64 | 10.12 | 1.15 | Y | 2025-02-01 |   |   |
| 10 | 10702 | Coral Gate Plaza Hotel Winter Park | Full service | ORL | 11.61 | 10.12 | 1.148 | Y | 2025-02-01 |   |   |
| 11 | 11929 | Seabreeze Express Inn Sanibel | Select service | FTM | 9.13 | 7.98 | 1.145 | Y | 2025-02-01 |   |   |
| 12 | 10971 | Tarpon Express Inn St. Cloud | Select service | KIS | 9.1 | 7.98 | 1.142 | Y | 2025-02-01 |   |   |
| 13 | 11182 | Silver Lake Beach Resort St. Cloud | Resort | KIS | 13.83 | 12.22 | 1.132 | Y | 2025-02-01 |   |   |
| 14 | 10430 | Lantern Lodge Winter Park | Select service | ORL | 9.01 | 7.98 | 1.13 | N |   |   | Declined |
| 15 | 10958 | Citrus Park Beach Resort St. Cloud | Resort | KIS | 13.62 | 12.22 | 1.115 | Y | 2025-02-01 |   |   |
| 16 | 10543 | Cypress Walk Extended Suites Sanford | Extended stay | ORL | 5.87 | 5.27 | 1.114 | Y | 2025-02-01 | 2025-05-18 | Guest complaints |
| 17 | 11026 | Ponce Express Inn Kissimmee | Select service | KIS | 8.86 | 7.98 | 1.111 | Y | 2025-02-01 |   |   |
| 18 | 12139 | Driftwood Inn &amp; Suites Fort Myers | Select service | FTM | 8.83 | 7.98 | 1.108 | N |   |   | No reply after 2 calls |
| 19 | 11590 | Kingfisher Golf Resort Daytona Beach | Resort | DAB | 13.53 | 12.22 | 1.107 | N |   |   | No reply after 2 calls |
| 20 | 10681 | Egret Villas &amp; Resort Winter Park | Resort | ORL | 13.5 | 12.22 | 1.105 | N |   |   | Declined |
| 21 | 11703 | Heritage Grand Hotel Daytona Beach | Full service | DAB | 11.14 | 10.12 | 1.101 | Y | 2025-02-01 |   |   |
| 22 | 12282 | Palm Court Golf Resort Fort Myers | Resort | FTM | 13.42 | 12.22 | 1.099 | N |   |   | No decision |
| 23 | 11154 | Pelican Beach Resort Davenport | Resort | KIS | 13.39 | 12.22 | 1.096 | Y | 2025-02-01 |   |   |
| 24 | 11203 | Banyan Grand Hotel Davenport | Full service | KIS | 11.07 | 10.12 | 1.094 | Y | 2025-02-01 |   |   |
| 25 | 12185 | Egret Grand Hotel Fort Myers | Full service | FTM | 11.07 | 10.12 | 1.094 | Y | 2025-02-01 |   |   |
| 26 | 12254 | Tarpon Villas &amp; Resort Naples | Resort | FTM | 13.36 | 12.22 | 1.094 | N |   |   | No reply after 2 calls |
| 27 | 11881 | Dunes Inn &amp; Suites Bonita Springs | Select service | FTM | 8.72 | 7.98 | 1.094 | Y | 2025-02-01 |   |   |
| 28 | 12087 | Cypress Walk Villas &amp; Resort Bonita Springs | Resort | FTM | 13.36 | 12.22 | 1.094 | Y | 2025-02-01 |   |   |
| 29 | 12207 | Tarpon Inn &amp; Suites Cape Coral | Select service | FTM | 8.72 | 7.98 | 1.093 | Y | 2025-02-01 |   |   |
| 30 | 11890 | Driftwood Beach Resort Fort Myers | Resort | FTM | 13.34 | 12.22 | 1.092 | N |   |   | Declined, brand standard |
| 31 | 11009 | Osprey Golf Resort Davenport | Resort | KIS | 13.31 | 12.22 | 1.09 | Y | 2025-02-01 |   |   |
| 32 | 11200 | Seabreeze Lodge St. Cloud | Select service | KIS | 8.69 | 7.98 | 1.089 | N |   |   | No reply after 2 calls |
| 33 | 11536 | Coral Gate Lodge Palm Coast | Select service | DAB | 8.69 | 7.98 | 1.089 | Y | 2025-02-01 |   |   |
| 34 | 10581 | Lakefront Hotel Altamonte Springs | Full service | ORL | 11.01 | 10.12 | 1.088 | Y | 2025-02-01 |   |   |
| 35 | 11564 | Kingfisher Grand Hotel New Smyrna Beach | Full service | DAB | 10.98 | 10.12 | 1.085 | N |   |   | Declined |
| 36 | 10490 | Live Oak Express Inn Lake Buena Vista | Select service | ORL | 8.61 | 7.98 | 1.079 | Y | 2025-02-01 | 2025-04-28 | Brand inspection issue |
| 37 | 12262 | Azalea Beach Resort Cape Coral | Resort | FTM | 13.17 | 12.22 | 1.078 | Y | 2025-02-01 |   |   |
| 38 | 10303 | Seabreeze Inn Sanford | Select service | ORL | 8.59 | 7.98 | 1.077 | Y | 2025-02-01 |   |   |
| 39 | 11613 | Harbor Point Hotel Ormond Beach | Full service | DAB | 10.85 | 10.12 | 1.073 | Y | 2025-02-01 |   |   |
| 40 | 10174 | Banyan Hotel Sanford | Full service | ORL | 10.84 | 10.12 | 1.071 | Y | 2025-02-01 | 2025-04-26 | Owner asked to leave |
| 41 | 11847 | Live Oak Lodge Cape Coral | Select service | FTM | 8.53 | 7.98 | 1.07 | Y | 2025-02-01 |   |   |
| 42 | 10663 | Dunes Beach Resort Sanford | Resort | ORL | 13.07 | 12.22 | 1.069 | N |   |   | No reply after 2 calls |
| 43 | 10421 | Orange Grove Suites Lake Buena Vista | Extended stay | ORL | 5.63 | 5.27 | 1.068 | Y | 2025-02-01 |   |   |
| 44 | 11171 | Gulfwind Lodge St. Cloud | Select service | KIS | 8.48 | 7.98 | 1.063 | Y | 2025-02-01 |   |   |
| 45 | 10136 | Azalea Suites Orlando | Extended stay | ORL | 5.6 | 5.27 | 1.062 | Y | 2025-02-01 |   |   |
| 46 | 11809 | Tarpon Golf Resort Cape Coral | Resort | FTM | 12.94 | 12.22 | 1.059 | Y | 2025-02-01 | 2025-06-01 | Union housekeeping agreement |
| 47 | 10558 | Magnolia Villas &amp; Resort Winter Park | Resort | ORL | 12.94 | 12.22 | 1.059 | Y | 2025-02-01 |   |   |
| 48 | 11120 | Sandhill Resort Davenport | Resort | KIS | 12.91 | 12.22 | 1.057 | N |   |   | Declined |
| 49 | 10931 | Egret Beach Resort Celebration | Resort | KIS | 12.89 | 12.22 | 1.055 | Y | 2025-02-01 |   |   |
| 50 | 10477 | Orange Grove Express Inn Sanford | Select service | ORL | 8.39 | 7.98 | 1.052 | Y | 2025-02-01 |   |   |
| 51 | 11652 | Beacon Grand Hotel Daytona Beach | Full service | DAB | 10.6 | 10.12 | 1.047 | Y | 2025-02-01 | 2025-04-27 | General manager change, housekeeping reverted |
| 52 | 10268 | Ponce Grand Hotel Altamonte Springs | Full service | ORL | 10.58 | 10.12 | 1.046 | Y | 2025-02-01 |   |   |
| 53 | 11309 | Egret Hotel &amp; Conference Center Celebration | Full service | KIS | 10.58 | 10.12 | 1.045 | Y | 2025-02-01 |   |   |
| 54 | 11814 | Sandhill Inn Naples | Select service | FTM | 8.3 | 7.98 | 1.041 | N |   |   | Declined, brand standard |
| 55 | 11366 | Mariner Extended Suites Kissimmee | Extended stay | KIS | 5.48 | 5.27 | 1.041 | Y | 2025-02-01 |   |   |
| 56 | 12051 | Seabreeze Golf Resort Naples | Resort | FTM | 12.71 | 12.22 | 1.04 | N |   |   | No decision |
| 57 | 12306 | Lakefront Resort Sanibel | Resort | FTM | 12.7 | 12.22 | 1.04 | Y | 2025-02-01 |   |   |
| 58 | 10495 | Citrus Park Express Inn Sanford | Select service | ORL | 8.29 | 7.98 | 1.04 | Y | 2025-02-01 |   |   |
| 59 | 11734 | Osprey Extended Suites New Smyrna Beach | Extended stay | DAB | 5.47 | 5.27 | 1.039 | Y | 2025-02-01 |   |   |

… (35 more rows in the original file)
