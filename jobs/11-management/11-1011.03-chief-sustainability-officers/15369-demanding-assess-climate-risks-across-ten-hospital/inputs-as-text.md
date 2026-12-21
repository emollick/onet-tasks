# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_ERM-014\_Risk\_Assessment\_Standard.docx

[Open the file](inputs/01_ERM-014_Risk_Assessment_Standard.docx) · Word document, 39 KB

**Owyhee Health System**

**ERM-014 Risk Assessment Standard**

| **Owner**  | **G. Wang, Director, Enterprise Risk Management**                                                   |
|------------|-----------------------------------------------------------------------------------------------------|
| Revision   | 5, effective 1 October 2025                                                                         |
| Approved   | Board Finance & Risk Committee, 18 September 2025                                                   |
| Applies to | All enterprise-level assessments reported to the Board, including climate and environmental hazards |

#### 1 Purpose

This standard sets one set of scales and costing rules so that risks from different departments can be compared. It does not tell an assessor how a hazard works. That is the assessor's job.

#### 2 Unit of assessment and horizon

Assess each facility against each peril. For climate and environmental hazards the perils are: utility power outage, flood (including mud and debris flow), wildfire smoke, and extreme heat. Record one line per facility and peril, including lines where the risk is negligible.

The horizon is five years from the date of assessment. For seasonal hazards assessed in spring 2026 this means the 2026 to 2030 seasons.

Where a peril can play out in more than one way at a facility, score each scenario and carry the highest rating to the register. Expected annual loss is the sum over scenarios.

#### 3 Likelihood

Likelihood is the chance that the scenario happens at least once within the horizon.

| **Score** | **Label**      | **Chance of at least one occurrence in five years** |
|-----------|----------------|-----------------------------------------------------|
| 1         | Rare           | Below 5%                                            |
| 2         | Unlikely       | 5% to below 20%                                     |
| 3         | Possible       | 20% to below 50%                                    |
| 4         | Likely         | 50% to below 80%                                    |
| 5         | Almost certain | 80% or more                                         |

Use present-day frequencies: site history over the last ten years (five for smoke), or the figure published by whoever runs or studies the hazard. Long-range climate scenarios may be discussed but do not set the score.

Between published flood return periods, interpolate the logarithm of annual probability against elevation.

#### 4 Impact

Score a single occurrence on both scales below. The impact score is the higher of the two.

| **Score** | **Patient care**                                                                                                             | **Financial, net of insurance, per event** |
|-----------|------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------|
| 1         | Isolated delays or cancellations                                                                                             | Below \$0.25M                              |
| 2         | Most scheduled care at a facility postponed. Inpatients and emergency care unaffected                                        | \$0.25M to below \$1M                      |
| 3         | Emergency department on diversion, or part of the inpatient census moved                                                     | \$1M to below \$3M                         |
| 4         | All inpatients at a facility relocated in a planned, supported move; or urgent surgery unavailable at more than one hospital | \$3M to below \$10M                        |
| 5         | Inpatients relocated at short notice or without confirmed beds at the receiving end; or failure of life support              | \$10M or more                              |

#### 5 Rating and response

Rating = likelihood × impact.

| **Rating** | **Band** | **Required response**                                                  |
|------------|----------|------------------------------------------------------------------------|
| 15 to 25   | Extreme  | Treat. Funded ahead of risks in lower bands. Only the Board may accept |
| 10 to 14   | High     | Treat, or accept by the CEO with a dated plan                          |
| 5 to 9     | Medium   | Managed by the facility. Accept by the responsible executive           |
| 1 to 4     | Low      | Monitor                                                                |

#### 6 Controls

Rate the risk as it stands today, with controls that exist today. Controls are credited on evidence of how they perform in the event being rated. Projects that are proposed, or approved but not in service, are not credited. Show the expected rating after treatment separately.

#### 7 Loss conventions

All figures are in FY26 dollars, undiscounted. Contribution margin is taken from the current System Data Book and prorated by the hour.

- Hospital on emergency power: 35% of contribution margin is lost.

- Hospital that has relocated its inpatients: 100% of contribution margin is lost from the start of relocation until 48 hours after power returns. Add \$18,500 per inpatient (average daily census) for transport and receiving charges.

- Eagle Surgery & Cancer Center closes when utility power is lost. 100% of contribution margin is lost for the outage and the restart time in the campus notes.

- Integrated Service Center: the loss is the surgery and procedure margin of the sites it supplies, for the days that sterile supply is interrupted beyond par held on site. Count restart time. Assume the two-shift schedule has no spare capacity to catch up, and do not adjust for par levels at the moment of failure.

- Relocation is taken to start when Nursing's trigger is reached or essential power is lost, whichever comes first. For June to September use the hours in the 2024 thermal study as they stand.

- Site history: replay each unplanned site interruption of eight hours or more from the last ten years against today's configuration, add up the losses and divide by ten. Where two feeders serve a site, the site is interrupted only when both are out; that counts as one event.

- Flood: repair cost and closure days are in the campus notes. Closure days include restart. Add relocation cost.

- Smoke: on a day when outdoor PM2.5 is in the EPA AQI category Unhealthy or worse, hospitals lose 3% of contribution margin and Eagle loses 8%. A smoke event is a run of three or more such days; assess its impact per event.

- Heat: use the ten-year event list in the Data Book.

- Report expected annual loss gross and net of insurance. Net means after what the policy in force would pay for that event, after deductibles and sublimits.

#### 8 Reporting

The Board register shows, for each line: scenario, five-year likelihood, likelihood score, impact score, rating and band, expected annual loss gross and net, and the basis for each. The workings must be open to inspection by ERM and Internal Audit.

| **Rev.** | **Date**   | **Change**                                                                             |
|----------|------------|----------------------------------------------------------------------------------------|
| 3        | 2022-10-01 | Five-year horizon adopted for all risk types                                           |
| 4        | 2024-03-11 | Financial impact scale restated net of insurance                                       |
| 5        | 2025-10-01 | Smoke loss rates added, from FY21 to FY25 cancellations. Debris flow moved under flood |

## 02\_FY26\_System\_Data\_Book.xlsx

[Open the file](inputs/02_FY26_System_Data_Book.xlsx) · Excel workbook, 50 KB

**Sheet: Sites**

| FY26 System Data Book – facilities in scope |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Planning &amp; Analysis, issued 20 April 2026. Census and finance figures are FY25 actuals unless noted. Clinics and leased offices (71 locations) are not in this book. |   |   |   |   |   |   |   |   |   |   |   |
| Code | Facility | Town | Type | Elevation (ft) | Licensed beds | Staffed beds | Average daily census | Insured value (\$M) | Tenure | Employees (FTE) | Electric service |
| BOI | Owyhee Medical Center – Boise | Boise | Acute, Level II trauma | 2742 | 398 | 352 | 312 | 812.4 | Owned | 3920 | GV-22 (Grove Sub) / CL-09 (Cole Road Sub) |
| NAM | Owyhee Hospital – Nampa | Nampa | Acute | 2519 | 164 | 140 | 121 | 296.1 | Owned | 1240 | KR-11 (Karcher Sub) / KR-12 (Karcher Sub) |
| CAL | Owyhee Hospital – Caldwell | Caldwell | Acute | 2366 | 96 | 78 | 64 | 158.7 | Owned | 655 | CW-31 (Caldwell West Sub) |
| MTH | Owyhee Hospital – Mountain Home | Mountain Home | Acute | 3146 | 36 | 24 | 19 | 61.3 | Owned | 214 | MH-04 (Mountain Home Sub) |
| EMM | Owyhee Hospital – Emmett | Emmett | Critical access (CAH) | 2371 | 25 | 25 | 12 | 44.9 | Owned | 168 | EM-15 (Emmett Sub) |
| WEI | Owyhee Hospital – Weiser | Weiser | Critical access (CAH) | 2116 | 25 | 25 | 16 | 33.2 | Owned | 141 | WS-02 (Weiser Sub) |
| MCC | Owyhee Hospital – McCall | McCall | Critical access (CAH) | 5028 | 15 | 15 | 8 | 47.5 | Owned | 177 | LV-07 (Long Valley Sub) |
| WDR | Owyhee Hospital – Wood River | Hailey | Critical access (CAH) | 5321 | 25 | 25 | 14 | 72.8 | Owned | 239 | HL-18 (Hailey Sub) |
| EAG | Eagle Surgery &amp; Cancer Center | Eagle | Ambulatory, no inpatients | 2688 |   |   |   | 68.6 | Owned | 196 | HG-06 (Hill Road Sub) |
| ISC | Integrated Service Center | Meridian | Support, no patients | 2604 |   |   |   | 21.7 | Leased to 2034 | 312 | LG-14 (Locust Grove Sub) |

**Sheet: Finance**

| Contribution margin by site |   |   |   |   |
|---|---|---|---|---|
| Daily averages over seven-day weeks. Integrated Service Center is a cost center and carries no margin of its own. |   |   |   |   |
| Code | Facility | Contribution margin, all services (\$000/day) | of which surgery &amp; procedures (\$000/day) | Net patient revenue FY25 (\$M) |
| BOI | Owyhee Medical Center – Boise | 1035 | 520 | 803.8 |
| NAM | Owyhee Hospital – Nampa | 392 | 165 | 304.4 |
| CAL | Owyhee Hospital – Caldwell | 205 | 78 | 159.2 |
| MTH | Owyhee Hospital – Mountain Home | 74 | 14 | 57.5 |
| EMM | Owyhee Hospital – Emmett | 52 | 9 | 40.4 |
| WEI | Owyhee Hospital – Weiser | 41 | 7 | 31.8 |
| MCC | Owyhee Hospital – McCall | 63 | 21 | 48.9 |
| WDR | Owyhee Hospital – Wood River | 96 | 38 | 74.6 |
| EAG | Eagle Surgery &amp; Cancer Center | 118 | 96 | 91.6 |
| ISC | Integrated Service Center |   |   |   |
| Total |   | 2076 | 948 | 1612.2 |

**Sheet: Transfer plan**

| Inpatient relocation plan – Nursing Administration, rev. 6 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Owner: M. Carlson, Chief Nursing Officer |   |   |   |   |   |   |
| Sending site | Inpatients to place (ADC) | Primary receiving site | Receiving site plan capacity | Transport | Agreement | Last exercised |
| BOI | 312 | NAM, CAL, non-system hospitals | By regional coordination | Ground / air | MOU 2022-07 | 2023-10 (tabletop) |
| NAM | 121 | BOI, CAL | By regional coordination | Ground | TA-014 | 2023-10 (tabletop) |
| CAL | 64 | NAM, BOI | NAM 19, BOI 40, balance by regional coordination | Ground | TA-015 | 2024-04 (tabletop) |
| MTH | 19 | BOI | BOI 40 | Ground | TA-018 | 2021-08 (actual) |
| EMM | 12 | WEI | WEI 35 (25 + 10 surge) | Ground | TA-021 | 2024-04 (tabletop) |
| WEI | 16 | CAL | CAL 14 staffed, 18 surge | Ground | TA-022 | Not exercised |
| MCC | 8 | EMM | EMM 25 | Ground via SH-55 | TA-024 | 2022-05 (tabletop) |
| WDR | 14 | BOI | BOI 40 | Ground, fixed wing if SUN open | TA-027 | 2023-05 (tabletop) |

**Sheet: ISC profile**

| Integrated Service Center – operating profile |   |
|---|---|
| Supply Chain, March 2026 |   |
| Item | Detail |
| Address | 2150 E. Commerce Loop, Meridian. 148,000 sq ft, single storey, leased |
| Functions | Central sterile processing (all hospitals and EAG), sterile compounding pharmacy, linen, med/surg distribution |
| Sterile processing | On-site sterile processing at the hospitals closed in stages, FY21 to FY24. Two flash units remain in BOI main OR for dropped instruments |
| Volume | 612 instrument trays/day processed, two shifts, seven days |
| Restart after loss of power | 18 hours: boilers, washer and sterilizer requalification, biological indicator read-out, first trays out |
| Electrical demand | 1,180 kW with both shifts running |
| Electric service | LG-14 from Locust Grove Substation. Longest interruption since opening in 2021: 3.1 hours |
| On-site generator | 200 kW. Egress lighting, fire alarm, pharmacy refrigerators, IT closet |
| Alternate processor | None under contract. Two outside processors approached in 2024 declined for volume |
| Manager | W. Aguilar, Director, Supply Chain &amp; Service Center |

**Sheet: Sterile par levels**

| Sterile par levels held at the sites |   |   |   |
|---|---|---|---|
| Days of average use at each site before surgery stops for want of trays |   |   |   |
| Site | Sterile trays held on site (days of normal surgery) | Delivery | Compounded sterile products held (days) |
| BOI | 1.25 | Twice daily | 1 |
| NAM | 1.25 | Twice daily | 1 |
| CAL | 1 | Daily | 1 |
| MTH | 1.5 | Daily | 2 |
| EMM | 2 | Daily | 2 |
| WEI | 2 | Daily | 2 |
| MCC | 2 | Daily | 2 |
| WDR | 1.75 | Daily | 2 |
| EAG | 1 | Twice daily | 0.5 |

**Sheet: PM2.5 daily**

| Outdoor PM2.5 at site monitors, 24-hour average, µg/m³, 1 June to 31 October |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Facilities environmental monitoring. ISC uses the EAG monitor. Blank = monitor down. |   |   |   |   |   |   |   |   |   |
| Date | BOI | NAM | CAL | MTH | EMM | WEI | MCC | WDR | EAG |
| 2021-06-01 | 3.4 | 3.5 | 4 | 3.9 | 5 | 2.8 | 3.8 | 5.6 | 5.5 |
| 2021-06-02 | 7.6 | 7.7 | 5.6 | 4.8 | 6 | 8.4 | 6.6 | 7.9 | 7.2 |
| 2021-06-03 | 4.7 | 5.4 | 4.9 | 5.9 | 7.6 | 5.2 | 7.7 | 5.3 | 7.1 |
| 2021-06-04 | 5.4 | 4.7 | 4.5 | 3.3 | 4.9 | 4.7 | 6.6 | 5 | 5.8 |
| 2021-06-05 | 5.9 | 3.2 | 3.7 | 4.6 | 4.2 | 6.7 | 4 | 6.3 | 4.9 |
| 2021-06-06 | 6.9 | 5.5 | 6.3 | 6.6 | 5.1 | 6.4 | 6.1 | 6.6 | 5.1 |
| 2021-06-07 | 6.1 | 8.8 | 5.8 | 6 | 8.7 | 7.6 | 7.1 | 8.6 | 6.4 |
| 2021-06-08 | 5.6 | 6.8 | 5.7 | 8.6 | 6.5 | 5.1 | 7.8 | 6.4 | 6.3 |
| 2021-06-09 | 3.3 | 4.2 | 5 | 3.6 | 4.6 | 2.8 | 4.8 | 4 | 4.5 |
| 2021-06-10 | 12.2 | 7.5 | 10.3 | 7.9 | 5.6 | 8.1 | 6.3 | 7.5 | 7.1 |
| 2021-06-11 | 5.6 | 5.2 | 3.9 | 4.6 | 4.9 | 5 | 6.5 | 7 | 6 |
| 2021-06-12 | 8 | 5.5 | 8.3 | 7.9 | 6.4 | 7.7 | 11.3 | 6.8 | 7.4 |
| 2021-06-13 | 5.2 | 6.2 | 4.6 | 5.2 | 3.5 | 4.2 | 4.1 | 4.9 | 4.3 |
| 2021-06-14 | 7.7 | 9.9 | 9.2 | 7.2 | 6.4 | 12.3 | 6 | 10.4 | 8.7 |
| 2021-06-15 | 6.8 | 4.6 | 4.8 | 7 | 4.9 | 4.5 | 5.8 | 5.2 | 6.2 |
| 2021-06-16 | 9.7 | 8.2 | 7.2 | 10.1 | 9.9 | 10.7 | 10 | 7.7 | 10.6 |
| 2021-06-17 | 3.9 | 4.5 | 7 | 5.1 | 5.8 | 3.7 | 4.8 | 4.1 | 4.8 |
| 2021-06-18 | 5.3 | 4.2 | 4.3 | 5.2 | 5.1 | 3.9 | 5 | 4.6 | 6.6 |
| 2021-06-19 | 8.8 | 7.7 | 6.1 | 7.1 | 9.2 | 9 | 6.7 | 7.2 | 10 |
| 2021-06-20 | 6.7 | 6.7 | 6.3 | 6.6 | 7 | 5.4 | 6.3 | 5.1 | 9.7 |
| 2021-06-21 | 7 | 8.6 | 8.3 | 7.4 | 8.2 | 6.2 | 6.1 | 6.9 | 10 |
| 2021-06-22 | 10.9 | 11.8 | 12.9 | 8.4 | 11.2 | 9.8 | 10.8 | 9.7 | 11.7 |
| 2021-06-23 | 6.2 | 6.5 | 6.4 | 4.2 | 6.2 | 6.8 | 6.7 | 7.4 | 5.1 |
| 2021-06-24 | 6.4 | 4.6 | 4.4 | 4.3 | 5.8 | 5.9 | 4.8 | 4.4 | 4.4 |
| 2021-06-25 | 9.1 | 9.5 | 8.5 | 8.7 | 9.1 | 7.6 | 6.3 | 7 | 5.7 |
| 2021-06-26 | 7.4 | 7.2 | 7.3 | 8.6 | 9.5 | 9.2 | 8.8 | 5.3 | 6.4 |
| 2021-06-27 | 8.2 | 9.1 | 10.3 | 11.3 | 10.5 | 12.5 | 8.7 | 13.8 | 10.4 |
| 2021-06-28 | 13.8 | 11 | 9 | 9.5 | 14.6 | 12.6 | 13.4 | 15.5 | 11.5 |
| 2021-06-29 | 4.4 | 4.5 | 4.6 | 3.6 | 6.5 | 5.4 | 4.8 | 5.3 | 4 |
| 2021-06-30 | 6.3 | 5.5 | 6.1 | 5.2 | 5.3 | 7.6 | 4.3 | 4.6 | 4.6 |
| 2021-07-01 | 7.8 | 8.3 | 8.6 | 6.7 | 9.4 | 7.4 | 10.1 | 8.6 | 9 |
| 2021-07-02 | 7.5 | 5.1 | 5.9 | 9 | 7.4 | 5.9 | 6.7 | 8.8 | 5.6 |
| 2021-07-03 | 6.6 | 7.8 | 7.2 | 7.1 | 6.8 | 6.6 | 7.6 | 4.7 | 8.6 |
| 2021-07-04 | 5.4 | 6.5 | 7.1 | 6.8 | 5.7 | 5.1 | 4.7 | 7.6 | 5.3 |
| 2021-07-05 | 9 | 7.5 | 9.6 | 7.3 | 7.2 | 7 | 4.4 | 9.6 | 6.1 |
| 2021-07-06 | 9.9 | 8.2 | 7.4 | 10.8 | 9 | 12.9 | 7.9 | 6.3 | 12.6 |
| 2021-07-07 | 8.2 | 8.8 | 9 | 6.9 | 8.3 | 9.2 | 9.5 | 7.9 | 10.2 |
| 2021-07-08 | 7.2 | 7.7 | 8.8 | 6.8 | 9.3 | 9.5 | 7.3 | 7.7 | 7.4 |
| 2021-07-09 | 6.1 | 5.5 | 7.8 | 7 | 6.4 | 5 | 6.3 | 4.2 | 5.2 |
| 2021-07-10 | 8.4 | 8.1 | 8 | 6.3 | 7.4 | 10.2 | 9.1 | 8.3 | 6.2 |
| 2021-07-11 | 6.2 | 6.8 | 7.1 | 4.8 | 5.2 |   | 5.7 | 6.1 | 7.6 |
| 2021-07-12 | 7.1 | 7.8 | 5.8 | 9.4 | 7.6 |   | 10.2 | 6.3 | 7.6 |
| 2021-07-13 | 35.8 | 28.2 | 40.5 | 23.6 | 39.2 | 37.9 | 35.1 | 40.2 | 28.5 |
| 2021-07-14 | 95.1 | 73.6 | 74.5 | 76.5 | 93.1 | 66.1 | 107.3 | 82.6 | 80.4 |
| 2021-07-15 | 56.6 | 86.1 | 71.9 | 55.9 | 89.1 | 65.6 | 83.1 | 84.8 | 52.7 |
| 2021-07-16 | 79 | 65.7 | 79.8 | 42.8 | 77.6 | 32.4 | 97.9 | 91.9 | 80.4 |
| 2021-07-17 | 91.4 | 94.7 | 69.6 | 69 | 92.9 | 50 | 103.7 | 67.2 | 77.3 |
| 2021-07-18 | 101.7 | 111.3 | 67.7 | 79.5 | 77.4 | 85.6 | 78.5 | 88.1 | 81.6 |
| 2021-07-19 | 49.1 | 81.7 | 56.1 | 35.2 | 91.3 | 45.4 | 66.8 | 76.6 | 75.8 |
| 2021-07-20 | 86.9 | 47.6 | 68.1 | 51.5 | 69.3 | 60.5 | 72.3 | 95.6 | 57.7 |
| 2021-07-21 | 41.6 | 23.7 | 29 | 33.5 | 35.8 | 40.3 | 34.3 | 23.3 | 44.9 |
| 2021-07-22 | 5.8 | 5.2 | 5.4 | 5.2 | 6.3 | 6.4 | 7.1 | 6.8 | 6 |
| 2021-07-23 | 5.4 | 3.6 | 6.5 | 5.4 | 6.1 | 5.2 | 5.1 | 6.1 | 6.1 |
| 2021-07-24 | 7.4 | 6.7 | 6 | 8.5 | 6.5 | 4.7 | 7.6 | 6.9 | 5.9 |
| 2021-07-25 | 6.4 | 7.3 | 8.9 | 8.7 | 9.7 | 8.9 | 6.6 | 6.3 | 6.6 |
| 2021-07-26 | 8 | 11.1 | 6.7 | 7 | 9 | 9.6 | 10.9 | 6.3 | 6.9 |
| 2021-07-27 | 9.1 | 8.6 | 7.9 | 10.9 | 7.4 | 6.5 | 7 | 11.1 | 7.3 |

… (708 more rows in the original file)

**Sheet: Heat events**

| Heat-related service interruptions, 2016 to 2025 (ten years) |   |   |   |   |
|---|---|---|---|---|
| Utility outages are in the outage log and are not repeated here. |   |   |   |   |
| Site | Date | Event | Gross loss (\$000) | Insurance recovered (\$000) |
| NAM | 2016-07-29 | CH-2 high-head trip at 103 °F, main OR closed 1 day | 142 | 0 |
| NAM | 2018-07-16 | CH-1 trip, OR and endoscopy closed 1 day | 188 | 0 |
| BOI | 2018-08-09 | CH-1 condenser fouling, 2 ORs closed 1 day | 118 | 0 |
| NAM | 2021-06-29 | CH-1 and CH-2 unable to hold setpoint, elective list moved | 205 | 0 |
| CAL | 2021-06-30 | Tower fan failure at 106 °F, OR humidity out of range | 71 | 0 |
| MTH | 2022-07-31 | CH-1 trip, procedures moved to Boise | 22 | 0 |
| BOI | 2022-08-31 | CH-2 VFD fault, 3 ORs closed half a day | 94 | 0 |
| NAM | 2024-07-10 | CH-2 trip at 105 °F, OR closed half a day | 96 | 0 |

**Sheet: Committed projects**

| Committed capital projects |   |   |   |   |
|---|---|---|---|---|
| For information. Funded outside the resilience pool. |   |   |   |   |
| Project | Site | Status | Dates | Budget (\$M) |
| BOI tower 3 fit-out, levels 6-7 | BOI | In construction | Opens Feb 2027 | 88 |
| Weiser replacement hospital, Indianhead Rd (site 118 ft above river terrace) | WEI | GMP signed Jan 2026 | Opens Nov 2028. Existing building to be sold | 74.5 |
| EAG linear accelerator 3 | EAG | Ordered | Oct 2026 | 6.2 |
| NAM emergency department expansion | NAM | Design | FY28 start | 31 |
| Electronic health record data center exit | System | Complete | Dec 2025 | 12.4 |

## 03\_Critical\_Equipment\_Register.xlsx

[Open the file](inputs/03_Critical_Equipment_Register.xlsx) · Excel workbook, 24 KB

**Sheet: Register**

| Critical equipment register – ten facilities |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Facilities Engineering CMMS extract, 13 April 2026. Elevation is bottom of equipment, from the building as-builts. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Asset tag | Site | Level / area | Description | Category | Maker | Capacity | Unit | Electrical load (kW) | Power branch | Elevation as drawn (ft) | Installed | Filter | Remarks |
| BOI-GEN-1 | BOI | Energy plant | Standby generator, diesel | Emergency power | Verdane | 2000 | kW |   | – | 2742 | 2008 |   | Stationary emergency engine, registered for emergency use |
| BOI-GEN-2 | BOI | Energy plant | Standby generator, diesel | Emergency power | Verdane | 2000 | kW |   | – | 2742 | 2012 |   | Stationary emergency engine, registered for emergency use |
| BOI-GEN-3 | BOI | Energy plant | Standby generator, diesel | Emergency power | Cullerton | 2000 | kW |   | – | 2742 | 2004 |   | Stationary emergency engine, registered for emergency use |
| BOI-GEN-4 | BOI | Energy plant | Standby generator, diesel | Emergency power | Cullerton | 2000 | kW |   | – | 2742 | 2012 |   | Stationary emergency engine, registered for emergency use |
| BOI-FOT-1 | BOI | Energy plant | Fuel oil storage tank, gross capacity | Emergency power | Cullerton | 15000 | gal |   | – | 2742 | 2004 |   | Suction stub leaves bottom 5% unusable |
| BOI-FOT-2 | BOI | Energy plant | Fuel oil storage tank, gross capacity | Emergency power | Verdane | 15000 | gal |   | – | 2742 | 2004 |   | Suction stub leaves bottom 5% unusable |
| BOI-ATS-LS | BOI | Level 1 | Automatic transfer switch, life safety branch | Emergency power | Verdane | 400 | A |   | LS | 2742.5 | 2004 |   |   |
| BOI-ATS-CR | BOI | Level 1 | Automatic transfer switch, critical branch | Emergency power | Brandt-Lowe | 800 | A |   | CR | 2742.5 | 2006 |   |   |
| BOI-ATS-EQ | BOI | Level 1 | Automatic transfer switch, equipment branch | Emergency power | Brandt-Lowe | 1200 | A |   | EQ | 2742.5 | 2004 |   |   |
| BOI-MSB-1 | BOI | Level 1 | Main normal switchboard | Normal power | Harwick | 4000 | A |   | NORM | 2742.5 | 2004 |   |   |
| BOI-CH-1 | BOI | Energy plant | Water-cooled chiller | Cooling | Brandt-Lowe | 800 | tons | 560 | NORM | 2742 | 2015 |   |   |
| BOI-CH-2 | BOI | Energy plant | Water-cooled chiller | Cooling | Brandt-Lowe | 800 | tons | 560 | NORM | 2742 | 2015 |   |   |
| BOI-CH-3 | BOI | Energy plant | Water-cooled chiller | Cooling | Verdane | 650 | tons | 455 | EQ | 2742 | 2015 |   |   |
| BOI-CWP-1 | BOI | Roof | Condenser and chilled water pumps, tower fan (set) | Cooling | Verdane |   |   | 95 | EQ |   | 2004 |   |   |
| BOI-CWP-2 | BOI | Roof | Condenser and chilled water pumps, tower fan (set) | Cooling | Cullerton |   |   | 95 | NORM |   | 2004 |   |   |
| BOI-BLR-1 | BOI | Level 1 | Gas-fired heating boiler (burner, pumps) | Heating | Harwick |   |   | 34 | EQ | 2742.5 | 2004 |   | Firm gas |
| BOI-BLR-2 | BOI | Level 1 | Gas-fired heating boiler (burner, pumps) | Heating | Harwick |   |   | 34 | EQ | 2742.5 | 2019 |   | Firm gas |
| BOI-AHU-1 | BOI | Mech. level | Air handling unit, surgery | Ventilation | Brandt-Lowe | 22000 | cfm | 34 | CR |   | 2004 | MERV 14 |   |
| BOI-AHU-2 | BOI | Mech. level | Air handling unit, inpatient | Ventilation | Cullerton | 36000 | cfm | 32 | NORM |   | 2010 | MERV 14 |   |
| BOI-AHU-3 | BOI | Mech. level | Air handling unit, emergency | Ventilation | Verdane | 17000 | cfm | 20 | EQ |   | 2018 | MERV 8 |   |
| BOI-AHU-4 | BOI | Mech. level | Air handling unit, inpatient | Ventilation | Brandt-Lowe | 24000 | cfm | 30 | EQ |   | 2004 | MERV 14 |   |
| BOI-AHU-5 | BOI | Mech. level | Air handling unit, clinics | Ventilation | Cullerton | 15000 | cfm | 30 | EQ |   | 2018 | MERV 13 |   |
| BOI-AHU-6 | BOI | Mech. level | Air handling unit, imaging | Ventilation | Cullerton | 16000 | cfm | 38 | EQ |   | 2010 | MERV 8 |   |
| BOI-AHU-7 | BOI | Mech. level | Air handling unit, public areas | Ventilation | Verdane | 30000 | cfm | 36 | EQ |   | 2004 | MERV 8 |   |
| BOI-AHU-8 | BOI | Mech. level | Air handling unit, inpatient | Ventilation | Harwick | 41000 | cfm | 33 | EQ |   | 2010 | MERV 14 |   |
| BOI-AHU-9 | BOI | Mech. level | Air handling unit, surgery | Ventilation | Verdane | 22000 | cfm | 25 | CR |   | 2010 | MERV 14 |   |
| BOI-AHU-10 | BOI | Mech. level | Air handling unit, inpatient | Ventilation | Verdane | 41000 | cfm | 34 | NORM |   | 2018 | MERV 14 |   |
| BOI-AHU-11 | BOI | Mech. level | Air handling unit, emergency | Ventilation | Harwick | 22000 | cfm | 35 | EQ |   | 2018 | MERV 8 |   |
| BOI-AHU-12 | BOI | Mech. level | Air handling unit, inpatient | Ventilation | Cullerton | 37000 | cfm | 20 | NORM |   | 2004 | MERV 14 |   |
| BOI-AHU-13 | BOI | Mech. level | Air handling unit, clinics | Ventilation | Harwick | 23000 | cfm | 14 | NORM |   | 2010 | MERV 11 |   |
| BOI-AHU-14 | BOI | Mech. level | Air handling unit, imaging | Ventilation | Cullerton | 11000 | cfm | 10 | NORM |   | 2010 | MERV 8 |   |
| BOI-AHU-15 | BOI | Mech. level | Air handling unit, public areas | Ventilation | Harwick | 32000 | cfm | 28 | EQ |   | 2004 | MERV 13 |   |
| BOI-AHU-16 | BOI | Mech. level | Air handling unit, inpatient | Ventilation | Harwick | 10000 | cfm | 11 | NORM |   | 2018 | MERV 14 |   |
| BOI-MGV-1 | BOI | Level 1 | Medical air and vacuum plant | Medical gas | Cullerton |   |   | 22 | EQ | 2742.5 | 2010 |   |   |
| BOI-LOX-1 | BOI | Yard | Bulk oxygen tank | Medical gas | Verdane | 1500 | gal |   | – | 2742 | 2010 |   |   |
| BOI-DWB-1 | BOI | Level 1 | Domestic water booster set | Water | Harwick |   |   | 11 | EQ | 2742.5 | 2007 |   |   |
| BOI-SMP-1 | BOI | Level 1 | Sump pump, duplex | Water | Cullerton | 80 | gpm | 3.7 | NORM | 2742.5 | 2004 |   |   |
| NAM-GEN-1 | NAM | Energy plant | Standby generator, diesel | Emergency power | Verdane | 1500 | kW |   | – | 2519.5 | 2013 |   | Stationary emergency engine, registered for emergency use |
| NAM-GEN-2 | NAM | Energy plant | Standby generator, diesel | Emergency power | Brandt-Lowe | 1500 | kW |   | – | 2519.5 | 2009 |   | Stationary emergency engine, registered for emergency use |
| NAM-FOT-1 | NAM | Energy plant | Fuel oil storage tank, gross capacity | Emergency power | Cullerton | 12000 | gal |   | – | 2519.5 | 2009 |   | Suction stub leaves bottom 5% unusable |
| NAM-ATS-LS | NAM | Level 1 | Automatic transfer switch, life safety branch | Emergency power | Brandt-Lowe | 400 | A |   | LS | 2520 | 2018 |   |   |
| NAM-ATS-CR | NAM | Level 1 | Automatic transfer switch, critical branch | Emergency power | Cullerton | 800 | A |   | CR | 2520 | 2011 |   |   |
| NAM-ATS-EQ | NAM | Level 1 | Automatic transfer switch, equipment branch | Emergency power | Cullerton | 1200 | A |   | EQ | 2520 | 2009 |   |   |
| NAM-MSB-1 | NAM | Level 1 | Main normal switchboard | Normal power | Brandt-Lowe | 4000 | A |   | NORM | 2520 | 2009 |   |   |
| NAM-CH-1 | NAM | Energy plant | Water-cooled chiller | Cooling | Harwick | 450 | tons | 315 | NORM | 2519.5 | 2009 |   |   |
| NAM-CH-2 | NAM | Energy plant | Water-cooled chiller | Cooling | Harwick | 450 | tons | 315 | NORM | 2519.5 | 2020 |   |   |
| NAM-CWP-1 | NAM | Roof | Condenser and chilled water pumps, tower fan (set) | Cooling | Cullerton |   |   | 48 | NORM |   | 2009 |   |   |
| NAM-CWP-2 | NAM | Roof | Condenser and chilled water pumps, tower fan (set) | Cooling | Harwick |   |   | 48 | NORM |   | 2009 |   |   |
| NAM-BLR-1 | NAM | Level 1 | Gas-fired heating boiler (burner, pumps) | Heating | Brandt-Lowe |   |   | 9 | EQ | 2520 | 2009 |   | Firm gas |
| NAM-BLR-2 | NAM | Level 1 | Gas-fired heating boiler (burner, pumps) | Heating | Harwick |   |   | 9 | EQ | 2520 | 2009 |   | Firm gas |
| NAM-AHU-1 | NAM | Mech. level | Air handling unit, surgery | Ventilation | Cullerton | 33000 | cfm | 17 | CR |   | 2015 | MERV 14 |   |
| NAM-AHU-2 | NAM | Mech. level | Air handling unit, inpatient | Ventilation | Harwick | 34000 | cfm | 26 | EQ |   | 2009 | MERV 14 |   |
| NAM-AHU-3 | NAM | Mech. level | Air handling unit, emergency | Ventilation | Harwick | 33000 | cfm | 23 | EQ |   | 2009 | MERV 11 |   |
| NAM-AHU-4 | NAM | Mech. level | Air handling unit, inpatient | Ventilation | Brandt-Lowe | 39000 | cfm | 20 | NORM |   | 2015 | MERV 14 |   |
| NAM-AHU-5 | NAM | Mech. level | Air handling unit, clinics | Ventilation | Brandt-Lowe | 14000 | cfm | 24 | EQ |   | 2015 | MERV 13 |   |
| NAM-AHU-6 | NAM | Mech. level | Air handling unit, imaging | Ventilation | Verdane | 41000 | cfm | 22 | NORM |   | 2023 | MERV 8 |   |
| NAM-AHU-7 | NAM | Mech. level | Air handling unit, public areas | Ventilation | Harwick | 22000 | cfm | 29 | NORM |   | 2015 | MERV 11 |   |

… (171 more rows in the original file)

**Sheet: Branch codes**

| Code | Meaning |
|---|---|
| LS | Essential system, life safety branch |
| CR | Essential system, critical branch |
| EQ | Essential system, equipment branch |
| NORM | Normal bus, utility service |
| – | Not an electrical load |

**Sheet: Thermal study 2024**

| Building thermal study, March 2024 |   |   |   |
|---|---|---|---|
| Modelled temperature rise with mechanical cooling off, June to September, windows closed, ventilation running. 85 °F is Nursing's trigger to start moving inpatients. |   |   |   |
| Site | Outdoor design temperature (°F) | Hours until inpatient rooms pass 85 °F | Hours until ORs pass 75 °F |
| BOI | 98 | 8 | 3 |
| NAM | 99 | 12 | 4 |
| CAL | 99 | 10 | 3.5 |
| MTH | 100 | 11 | 3.5 |
| EMM | 98 | 10 | 3 |
| WEI | 100 | 13 | 4 |
| MCC | 86 | 14 | 6 |
| WDR | 90 | 9 | 3 |

**Sheet: Campus notes**

| Campus notes – Facilities Engineering |   |
|---|---|
| B. Martin, VP Facilities. Updated as things come up. |   |
| Site | Notes |
| BOI | As-builts 2004, NAVD88. Campus on the bench, no mapped flood hazard. 4 generators in energy plant. Chiller 3 alone holds inpatient floors, ED and 12 of 22 ORs. |
| NAM | As-builts 2009, NAVD88. No mapped flood hazard. Chilled water at 97% of peak load on a 102 °F day, no standby machine. Both feeders enter from Karcher. |
| CAL | As-builts 1981 (Sheets S-101 to S-114, vertical control U.S.C.&amp;G.S. mean sea level datum of 1929). Generators and day tank were moved to the penthouse in 2005. Transfer switches, main switchboard, bulk fuel tank and fuel transfer pumps remain in the lower level, floor El. 2,352.0. Walls below … |
| MTH | As-builts 1994, NAVD88. No mapped flood hazard. Single chiller. In August 2021 rooms on 2 West read 86 °F at hour 11 of the outage and patients were moved to Boise. |
| EMM | As-builts 1998, NAVD88. Lowest entry is the ambulance bay sill, El. 2,368.0. If level 1 floods: \$2.8M repair, closed 30 days. Two generators run in parallel. |
| WEI | As-builts 1976, re-leveled to NAVD88 in the 2012 addition survey. Generator pad and level 1 sill both at El. 2,114.2. If level 1 floods: \$3.1M repair, closed 30 days. |
| MCC | As-builts 2002, NAVD88. No mapped flood hazard. Generator and 1,500-gallon tank in south yard. Only plowed access is SH-55. |
| WDR | As-builts 2000 (NGVD29). Generator, tank, bulk oxygen and the ambulance entrance are at the northeast service yard, El. 5,318.6, below the mouth of Chokecherry Gulch. If mud or water gets into the yard and ambulance entrance: \$2.6M repair, closed 21 days (estimate March 2026). |
| EAG | As-builts 2015, NAVD88. No mapped flood hazard. Generator covers egress, recovery bays and the pharmacy only. Surgery and treatment stop when utility power stops. 12 hours from power return to first case. |
| ISC | Tenant drawings 2020, NAVD88. No mapped flood hazard. |

## 04\_Generator\_Run\_Log.csv

[Open the file](inputs/04_Generator_Run_Log.csv) · CSV table, 30 KB

| date\_time | site | unit | run\_type | run\_hours | avg\_load\_kw | fuel\_used\_gal | tank\_pct\_at\_start |
|---|---|---|---|---|---|---|---|
| 2023-05-09 06:00 | MTH | GEN-1 | TEST | 0.5 | 235 | 9.0 | 94 |
| 2023-05-12 09:00 | WEI | GEN-1 | TEST | 0.5 | 166 | 6.5 | 83 |
| 2023-05-13 09:00 | WDR | GEN-1 | TEST | 0.5 | 300 | 11.1 | 92 |
| 2023-05-15 06:00 | BOI | GEN-1 | TEST | 0.5 | 651 | 24.6 | 82 |
| 2023-05-15 06:00 | BOI | GEN-2 | TEST | 0.5 | 678 | 25.9 | 82 |
| 2023-05-15 06:00 | BOI | GEN-3 | TEST | 0.5 | 605 | 23.1 | 82 |
| 2023-05-15 06:00 | BOI | GEN-4 | TEST | 0.5 | 638 | 24.2 | 82 |
| 2023-05-17 06:00 | CAL | GEN-1 | TEST | 0.5 | 309 | 11.8 | 83 |
| 2023-05-17 06:00 | CAL | GEN-2 | TEST | 0.5 | 332 | 12.9 | 83 |
| 2023-05-20 09:00 | NAM | GEN-1 | TEST | 0.5 | 496 | 18.8 | 84 |
| 2023-05-20 09:00 | NAM | GEN-2 | TEST | 0.5 | 456 | 17.3 | 84 |
| 2023-05-22 09:00 | MCC | GEN-1 | TEST | 0.5 | 189 | 7.2 | 79 |
| 2023-05-23 06:00 | EMM | GEN-1 | TEST | 0.5 | 161 | 6.3 | 65 |
| 2023-05-23 06:00 | EMM | GEN-2 | TEST | 0.5 | 162 | 6.4 | 65 |
| 2023-05-23 07:00 | ISC | GEN-1 | TEST | 0.5 | 63 | 2.5 | 92 |
| 2023-05-23 09:00 | EAG | GEN-1 | TEST | 0.5 | 85 | 3.4 | 82 |
| 2023-06-09 07:00 | WEI | GEN-1 | TEST | 0.5 | 166 | 6.4 | 82 |
| 2023-06-13 07:00 | EMM | GEN-1 | TEST | 0.5 | 167 | 6.6 | 65 |
| 2023-06-13 07:00 | EMM | GEN-2 | TEST | 0.5 | 159 | 6.3 | 65 |
| 2023-06-14 06:00 | MCC | GEN-1 | TEST | 0.5 | 187 | 7.2 | 78 |
| 2023-06-15 07:00 | MTH | GEN-1 | TEST | 0.5 | 248 | 9.5 | 93 |
| 2023-06-15 09:00 | CAL | GEN-1 | TEST | 0.5 | 314 | 12.1 | 83 |
| 2023-06-15 09:00 | CAL | GEN-2 | TEST | 0.5 | 317 | 12.2 | 83 |
| 2023-06-15 09:00 | EAG | GEN-1 | TEST | 0.5 | 83 | 3.3 | 81 |
| 2023-06-15 09:00 | ISC | GEN-1 | TEST | 0.5 | 67 | 2.6 | 91 |
| 2023-06-17 07:00 | BOI | GEN-1 | TEST | 0.5 | 638 | 24.4 | 82 |
| 2023-06-17 07:00 | BOI | GEN-2 | TEST | 0.5 | 655 | 25.1 | 82 |
| 2023-06-17 07:00 | BOI | GEN-3 | TEST | 0.5 | 651 | 25.0 | 82 |
| 2023-06-17 07:00 | BOI | GEN-4 | TEST | 0.5 | 636 | 24.3 | 82 |
| 2023-06-18 06:00 | NAM | GEN-1 | TEST | 0.5 | 475 | 17.9 | 83 |
| 2023-06-18 06:00 | NAM | GEN-2 | TEST | 0.5 | 449 | 16.9 | 83 |
| 2023-06-19 09:00 | WDR | GEN-1 | TEST | 0.5 | 313 | 11.8 | 92 |
| 2023-07-07 06:00 | CAL | GEN-1 | TEST | 0.5 | 318 | 12.2 | 83 |
| 2023-07-07 06:00 | CAL | GEN-2 | TEST | 0.5 | 314 | 12.0 | 83 |
| 2023-07-07 07:00 | EMM | GEN-1 | TEST | 0.5 | 162 | 6.5 | 64 |
| 2023-07-07 07:00 | EMM | GEN-2 | TEST | 0.5 | 157 | 6.3 | 64 |
| 2023-07-10 06:00 | WDR | GEN-1 | TEST | 0.5 | 290 | 10.8 | 91 |
| 2023-07-11 06:00 | EAG | GEN-1 | TEST | 0.5 | 82 | 3.2 | 80 |
| 2023-07-13 07:00 | MCC | GEN-1 | TEST | 0.5 | 189 | 7.3 | 77 |
| 2023-07-15 07:00 | ISC | GEN-1 | TEST | 0.5 | 67 | 2.6 | 90 |
| 2023-07-16 07:00 | WEI | GEN-1 | TEST | 0.5 | 166 | 6.5 | 81 |
| 2023-07-20 07:00 | NAM | GEN-1 | TEST | 0.5 | 458 | 17.2 | 82 |
| 2023-07-20 07:00 | NAM | GEN-2 | TEST | 0.5 | 488 | 18.5 | 82 |
| 2023-07-21 06:00 | BOI | GEN-1 | TEST | 0.5 | 653 | 24.9 | 81 |
| 2023-07-21 06:00 | BOI | GEN-2 | TEST | 0.5 | 645 | 24.6 | 81 |
| 2023-07-21 06:00 | BOI | GEN-3 | TEST | 0.5 | 688 | 26.4 | 81 |
| 2023-07-21 06:00 | BOI | GEN-4 | TEST | 0.5 | 615 | 23.5 | 81 |
| 2023-07-22 06:00 | MTH | GEN-1 | TEST | 0.5 | 234 | 8.9 | 93 |
| 2023-08-07 07:00 | MTH | GEN-1 | TEST | 0.5 | 229 | 8.7 | 92 |
| 2023-08-08 07:00 | CAL | GEN-1 | TEST | 0.5 | 327 | 12.3 | 82 |
| 2023-08-08 07:00 | CAL | GEN-2 | TEST | 0.5 | 313 | 12.2 | 82 |
| 2023-08-10 07:00 | ISC | GEN-1 | TEST | 0.5 | 64 | 2.5 | 89 |
| 2023-08-10 09:00 | WEI | GEN-1 | TEST | 0.5 | 152 | 5.9 | 80 |
| 2023-08-12 09:00 | EAG | GEN-1 | TEST | 0.5 | 82 | 3.3 | 80 |
| 2023-08-14 09:00 | EMM | GEN-1 | TEST | 0.5 | 153 | 6.1 | 63 |
| 2023-08-14 09:00 | EMM | GEN-2 | TEST | 0.5 | 155 | 6.2 | 63 |
| 2023-08-16 07:00 | WDR | GEN-1 | TEST | 0.5 | 320 | 11.9 | 91 |
| 2023-08-16 09:00 | MCC | GEN-1 | TEST | 0.5 | 192 | 7.4 | 77 |
| 2023-08-19 07:00 | BOI | GEN-1 | TEST | 0.5 | 636 | 24.3 | 80 |

… (577 more rows in the original file)

## 05\_Utility\_Outage\_Log\_2016-2025.csv

[Open the file](inputs/05_Utility_Outage_Log_2016-2025.csv) · CSV table, 23 KB

| ref | site | feeder | substation | off | on | hours | class | cause | note |
|---|---|---|---|---|---|---|---|---|---|
| IPP-2016-1000 | EAG | HG-06 | Hill Road | 2016-01-05 00:20 | 2016-01-05 07:08 | 6.8 | Unplanned | Animal |   |
| IPP-2016-1007 | EMM | EM-15 | Emmett | 2016-01-12 07:02 | 2016-01-12 09:08 | 2.1 | Unplanned | Equipment failure |   |
| IPP-2016-1014 | MTH | MH-04 | Mountain Home | 2016-01-28 15:04 | 2016-01-28 16:58 | 1.9 | Unplanned | Lightning |   |
| IPP-2016-1021 | MCC | LV-07 | Long Valley | 2016-03-02 20:05 | 2016-03-02 21:29 | 1.4 | Unplanned | Animal |   |
| IPP-2016-1028 | MCC | LV-07 | Long Valley | 2016-03-05 09:34 | 2016-03-05 09:37 | 0.05 | Momentary | Unknown |   |
| IPP-2016-1035 | EAG | HG-06 | Hill Road | 2016-03-07 00:36 | 2016-03-07 00:54 | 0.3 | Unplanned | Vehicle / pole |   |
| IPP-2016-1042 | MCC | LV-07 | Long Valley | 2016-03-16 16:54 | 2016-03-16 16:55 | 0.02 | Momentary | Recloser operation |   |
| IPP-2016-1049 | MTH | MH-04 | Mountain Home | 2016-04-28 20:37 | 2016-04-28 21:13 | 0.6 | Unplanned | Wind |   |
| IPP-2016-1056 | EAG | HG-06 | Hill Road | 2016-06-15 18:41 | 2016-06-15 20:35 | 1.9 | Unplanned | Tree contact |   |
| IPP-2016-1063 | EMM | EM-15 | Emmett | 2016-06-16 20:34 | 2016-06-16 20:38 | 0.08 | Momentary | Recloser operation |   |
| IPP-2016-1070 | MTH | MH-04 | Mountain Home | 2016-06-27 14:24 | 2016-06-27 20:12 | 5.8 | Unplanned | Tree contact |   |
| IPP-2016-1077 | MTH | MH-04 | Mountain Home | 2016-07-25 03:21 | 2016-07-25 03:57 | 0.6 | Unplanned | Tree contact |   |
| IPP-2016-1084 | MTH | MH-04 | Mountain Home | 2016-08-19 03:14 | 2016-08-19 09:20 | 6.1 | Unplanned | Wind |   |
| IPP-2016-1091 | MTH | MH-04 | Mountain Home | 2016-09-06 09:38 | 2016-09-06 09:41 | 0.06 | Momentary | Recloser operation |   |
| IPP-2016-1098 | WEI | WS-02 | Weiser | 2016-09-10 01:09 | 2016-09-10 02:33 | 1.4 | Unplanned | Equipment failure |   |
| IPP-2016-1105 | WDR | HL-18 | Hailey | 2016-09-18 15:05 | 2016-09-18 17:47 | 2.7 | Unplanned | Animal |   |
| IPP-2016-1112 | MCC | LV-07 | Long Valley | 2016-10-16 17:55 | 2016-10-16 20:31 | 2.6 | Unplanned | Animal |   |
| IPP-2016-1119 | NAM | KR-12 | Karcher | 2016-11-15 19:44 | 2016-11-15 23:20 | 3.6 | Unplanned | Equipment failure | One feed only |
| IPP-2016-1126 | MCC | LV-07 | Long Valley | 2016-11-25 19:31 | 2016-11-25 20:07 | 0.6 | Unplanned | Equipment failure |   |
| IPP-2016-1133 | NAM | KR-12 | Karcher | 2016-12-03 15:01 | 2016-12-03 15:05 | 0.08 | Momentary | Recloser operation |   |
| IPP-2016-1140 | WEI | WS-02 | Weiser | 2016-12-05 02:43 | 2016-12-05 02:47 | 0.07 | Momentary | Unknown |   |
| IPP-2016-1147 | MTH | MH-04 | Mountain Home | 2016-12-14 22:30 | 2016-12-15 11:30 | 13.0 | Unplanned | Ice / snow load |   |
| IPP-2016-1154 | MCC | LV-07 | Long Valley | 2016-12-23 16:10 | 2016-12-24 10:10 | 18.0 | Unplanned | Ice / snow load |   |
| IPP-2016-1161 | EMM | EM-15 | Emmett | 2016-12-28 23:09 | 2016-12-28 23:45 | 0.6 | Unplanned | Equipment failure |   |
| IPP-2017-1168 | EMM | EM-15 | Emmett | 2017-01-10 01:20 | 2017-01-10 17:50 | 16.5 | Unplanned | Ice / snow load |   |
| IPP-2017-1175 | WEI | WS-02 | Weiser | 2017-01-11 04:05 | 2017-01-12 02:05 | 22.0 | Unplanned | Ice / snow load | Roof collapses in area, access delayed |
| IPP-2017-1182 | BOI | GV-22 | Grove | 2017-01-19 03:40 | 2017-01-19 12:10 | 8.5 | Unplanned | Ice / snow load | Both feeds. 138 kV bus icing |
| IPP-2017-1189 | BOI | CL-09 | Cole Road | 2017-01-19 03:43 | 2017-01-19 12:37 | 8.9 | Unplanned | Ice / snow load | Both feeds. 138 kV bus icing |
| IPP-2017-1196 | MTH | MH-04 | Mountain Home | 2017-02-01 05:20 | 2017-02-01 06:44 | 1.4 | Unplanned | Lightning |   |
| IPP-2017-1203 | WDR | HL-18 | Hailey | 2017-02-08 23:50 | 2017-02-09 15:20 | 15.5 | Unplanned | Avalanche |   |
| IPP-2017-1210 | MCC | LV-07 | Long Valley | 2017-02-20 07:48 | 2017-02-20 07:49 | 0.02 | Momentary | Lightning |   |
| IPP-2017-1217 | EMM | EM-15 | Emmett | 2017-02-27 16:39 | 2017-02-27 18:03 | 1.4 | Unplanned | Vehicle / pole |   |
| IPP-2017-1224 | WEI | WS-02 | Weiser | 2017-04-27 12:57 | 2017-04-27 13:21 | 0.4 | Unplanned | Tree contact |   |
| IPP-2017-1231 | MCC | LV-07 | Long Valley | 2017-05-28 17:24 | 2017-05-28 17:26 | 0.04 | Momentary | Unknown |   |
| IPP-2017-1238 | EMM | EM-15 | Emmett | 2017-06-10 09:47 | 2017-06-10 09:48 | 0.02 | Momentary | Recloser operation |   |
| IPP-2017-1245 | WDR | HL-18 | Hailey | 2017-07-18 20:26 | 2017-07-18 21:44 | 1.3 | Unplanned | Tree contact |   |
| IPP-2017-1252 | WDR | HL-18 | Hailey | 2017-07-25 00:22 | 2017-07-25 02:52 | 2.5 | Unplanned | Equipment failure |   |
| IPP-2017-1259 | MCC | LV-07 | Long Valley | 2017-08-11 17:10 | 2017-08-11 17:46 | 0.6 | Unplanned | Tree contact |   |
| IPP-2017-1266 | EMM | EM-15 | Emmett | 2017-09-02 02:51 | 2017-09-02 03:45 | 0.9 | Unplanned | Vehicle / pole |   |
| IPP-2017-1273 | EAG | HG-06 | Hill Road | 2017-09-03 06:27 | 2017-09-03 09:03 | 2.6 | Unplanned | Vehicle / pole |   |
| IPP-2017-1280 | MCC | LV-07 | Long Valley | 2017-09-20 08:35 | 2017-09-20 08:36 | 0.02 | Momentary | Lightning |   |
| IPP-2017-1287 | EAG | HG-06 | Hill Road | 2017-09-27 04:29 | 2017-09-27 05:17 | 0.8 | Unplanned | Wind |   |
| IPP-2017-1294 | MTH | MH-04 | Mountain Home | 2017-11-14 09:12 | 2017-11-14 09:42 | 0.5 | Unplanned | Equipment failure |   |
| IPP-2017-1301 | WDR | HL-18 | Hailey | 2017-11-20 00:24 | 2017-11-20 00:25 | 0.02 | Momentary | Lightning |   |
| IPP-2017-1308 | CAL | CW-31 | Caldwell West | 2017-12-11 00:08 | 2017-12-11 00:12 | 0.08 | Momentary | Unknown |   |
| IPP-2017-1315 | WEI | WS-02 | Weiser | 2017-12-15 05:18 | 2017-12-15 06:18 | 1.0 | Unplanned | Lightning |   |
| IPP-2017-1322 | WDR | HL-18 | Hailey | 2017-12-18 15:30 | 2017-12-18 15:33 | 0.05 | Momentary | Unknown |   |
| IPP-2017-1329 | EMM | EM-15 | Emmett | 2017-12-20 03:43 | 2017-12-20 03:46 | 0.05 | Momentary | Lightning |   |
| IPP-2018-1336 | EAG | HG-06 | Hill Road | 2018-01-10 05:17 | 2018-01-10 05:20 | 0.05 | Momentary | Lightning |   |
| IPP-2018-1343 | WEI | WS-02 | Weiser | 2018-02-05 02:44 | 2018-02-05 02:48 | 0.07 | Momentary | Unknown |   |
| IPP-2018-1350 | WDR | HL-18 | Hailey | 2018-02-13 15:34 | 2018-02-13 15:46 | 0.2 | Unplanned | Equipment failure |   |
| IPP-2018-1357 | EAG | HG-06 | Hill Road | 2018-03-24 16:11 | 2018-03-24 16:12 | 0.03 | Momentary | Unknown |   |
| IPP-2018-1364 | BOI | CL-09 | Cole Road | 2018-04-16 01:45 | 2018-04-16 01:46 | 0.03 | Momentary | Lightning |   |
| IPP-2018-1371 | MCC | LV-07 | Long Valley | 2018-04-25 02:20 | 2018-04-25 02:24 | 0.08 | Momentary | Recloser operation |   |
| IPP-2018-1378 | WDR | HL-18 | Hailey | 2018-04-28 23:48 | 2018-04-29 00:00 | 0.2 | Unplanned | Equipment failure |   |
| IPP-2018-1385 | CAL | CW-31 | Caldwell West | 2018-05-07 08:11 | 2018-05-07 08:12 | 0.02 | Momentary | Recloser operation |   |
| IPP-2018-1392 | EMM | EM-15 | Emmett | 2018-06-25 23:56 | 2018-06-25 23:57 | 0.03 | Momentary | Lightning |   |
| IPP-2018-1399 | MCC | LV-07 | Long Valley | 2018-07-01 16:25 | 2018-07-01 17:49 | 1.4 | Unplanned | Animal |   |
| IPP-2018-1406 | WDR | HL-18 | Hailey | 2018-07-11 22:13 | 2018-07-11 22:49 | 0.6 | Unplanned | Vehicle / pole |   |

… (174 more rows in the original file)

## 06\_Idaho\_Plains\_Power\_PSPS\_Letter.pdf

[Open the file](inputs/06_Idaho_Plains_Power_PSPS_Letter.pdf) · PDF, 4 KB

```
Idaho Plains Power Company  |  Key Accounts  |  Ref. KA-2026-0318
Page 1
Idaho Plains Power Company
Key Accounts, 1400 W. Front Street, Boise, ID 83702
17 March 2026
Bryan Martin, Vice President, Facilities
Owyhee Health System, Boise, ID
2026 Public Safety Power Shutoff (PSPS) planning information, Owyhee Health System accounts
Dear Bryan,
You asked for planning figures for your hospital accounts ahead of the 2026 fire season. Our PSPS
program covers 15 June to 30 September. We turn circuits off when forecast wind, humidity and fuel
conditions in a zone pass the thresholds in our Wildfire Mitigation Plan. We then patrol every span in
daylight before turning power back on, so the outage always runs well past the end of the wind.
Table 1. Your accounts on circuits inside a PSPS zone
Account
Circuit
PSPS zone
Expected
events per
year
Typical
weather
window (h)
Typical patrol,
repair and
restoration (h)
McCall hospital
LV-07
2 Long Valley
0.40
30
42
Emmett hospital
EM-15
3 Lower Payette foothills
0.20
18
18
Eagle surgery center
HG-06
4 Boise Front
0.25
16
14
Wood River hospital
HL-18
6 Upper Wood River
0.50
26
34
Expected events come from replaying 1994 to 2025 weather against the thresholds now in force. They
are the right figures for planning through 2030. In about two out of three of the replayed events, zones 2,
3 and 6 were shut off under the same wind event. A weather window and a patrol can each run longer
than shown.
Transmission
PSPS applies to transmission as well as distribution. Line 433 (138 kV, Horseshoe Bend to Locust Grove)
crosses zone 3 for 11 miles and is shut off whenever zone 3 is called. Locust Grove Substation has no
second source until the Ten Mile tie is built, now scheduled for 2031. Customers on Locust Grove circuits
are not in a zone and will not appear on our zone maps, but they lose supply for as long as Line 433 is off.
Because of terrain, patrol and restoration of Line 433 is planned at 30 hours after an 18-hour window.
Notice
We aim to send a first notice 48 hours ahead and a confirmation 12 hours ahead. Forecasts change, and
about one in four first notices is cancelled. We cannot exempt hospitals on a circuit that has been called,
and we do not supply generators during a PSPS.
Other matters
A PSPS is a deliberate operating decision. No utility equipment has failed or been damaged when we turn
a line off, and our tariff (Rule K-9) excludes claims for loss of business during one. Storm and equipment
outages are separate. You have those in the 2016 to 2025 log we sent in January.
I will be at the April resilience meeting if your team has questions.
Sincerely,
Jorge Ray
Senior Account Executive, Healthcare and Education
```

## 07\_Flood\_Elevation\_Compilation\_2024.pdf

[Open the file](inputs/07_Flood_Elevation_Compilation_2024.pdf) · PDF, 4 KB

```
Kestrel Ridge Engineering, Boise  |  Job 24-0617  |  Final, 9 August 2024
Page 1
Flood elevation compilation
Prepared for Owyhee Health System, Facilities Engineering. Job 24-0617, final, 9 August 2024.
1. What this is
We pulled the published river flood profiles for each hospital campus from the county Flood Insurance
Studies and read them at the upstream face of the main building. We have not surveyed the buildings or
compared these elevations with the buildings. Facilities Engineering holds the as-builts.
2. Mapped flood zones
Campus
River
Mapped zone at building
County study
date
Boise, Nampa, Eagle, Meridian ISC,
Mountain Home, McCall
None within 1,500 ft
X, outside 0.2%
Various
Caldwell
Boise River
X (shaded), between 1% and
0.2%
2019
Emmett
Payette River
X, outside 0.2%
2011
Weiser
Weiser River
AE
2012
Wood River (Hailey)
Big Wood River
X, outside 0.2%
2010
3. Flood elevations at the building (feet, NAVD88)
Campus
10% annual
chance
4%
2%
1%
0.2%
Caldwell
2,361.2
2,362.5
2,363.6
2,364.4
2,366.3
Emmett
2,362.0
2,363.1
2,363.9
2,364.6
2,366.1
Weiser
2,112.1
2,113.4
2,114.3
2,115.2
2,117.3
Wood River (Big Wood River)
5,304.9
5,306.2
5,307.1
5,307.9
5,309.8
4. Vertical datum
The county studies use the North American Vertical Datum of 1988. Average conversion, to be added to
an NGVD29 elevation to get NAVD88:
County
Add (ft)
Canyon (Caldwell)
+3.3
Gem (Emmett)
+3.4
Washington (Weiser)
+3.3
Blaine (Hailey)
+3.9
5. Limits
Profiles are for rivers with detailed studies. Tributary gulches, storm drains and irrigation canals have no
published elevations and are not covered. Published profiles describe watershed conditions at the date of
each study.
```

## 08\_Chokecherry\_Gulch\_Post-Fire\_Memo.pdf

[Open the file](inputs/08_Chokecherry_Gulch_Post-Fire_Memo.pdf) · PDF, 80 KB

```
--- page 1 of 2 ---
Upper Wood River Post-Fire Working Group  |  Memo 7  |  12 February 2026
Page 1
Chokecherry Gulch: post-fire runoff at the mouth
To: City of Hailey, Blaine County Emergency Management, landowners on the fan
From: Upper Wood River Post-Fire Working Group, hydrology subgroup
Date: 12 February 2026
Memo: 7 of 11
The Chokecherry Fire burned 9,340 acres between 22 August and 14 September 2025. It took in 81% of
the 2.6-square-mile Chokecherry Gulch watershed, 57% of it at moderate or high soil burn severity. Field
crews measured strong water repellency on north and east aspects in October.
What changes
Culvert C-3 at Gulch Road carries 380 cubic feet per second. Above that, flow leaves the channel and
spreads across the fan to the southwest. The table gives the return period of the storm that brings C-3 to
capacity, from the burned-area rainfall-runoff model with sediment bulking. Recovery assumes normal
regrowth.
Condition
Return period of flow that overtops C-3
Before the fire
90 years
Summer 2026
5 years
Summer 2027
7 years
Summer 2028
12 years
Summer 2029
25 years
Summer 2030
50 years
The storms that matter are short, intense thunderstorms. In this valley they come mostly from early July to
mid September. Time from the start of heavy rain to arrival at C-3 is 15 to 25 minutes. The flow will carry
mud, cobbles and burned timber.
Figure 1. Fan area, flow path above C-3 capacity

--- page 2 of 2 ---
Upper Wood River Post-Fire Working Group  |  Memo 7  |  12 February 2026
Page 2
Structures on the flow path
Eleven structures are on the path: eight houses, a church, a storage business and the hospital's
northeast service yard. Depths in the yard are 1 to 3 feet. The west side of the hospital property is clear of
the path in all runs.
Suggested measures
Deflection barrier (K-rail or filled geotextile cells) along the north edge of the fan properties, rated for the
25-year post-fire flow; rain gauge at the ridge with an alert at 0.25 inch in 15 minutes; debris clearing at
C-3 after each storm. Barriers need a City right-of-way permit, which is taking about two weeks. The
county is applying for a permanent basin. Construction would not start before 2028.
This memo does not change the flood insurance rate map. The map covers the Big Wood River and does
not study this gulch.
```

## 09\_Property\_Policy\_Extract\_FY26.pdf

[Open the file](inputs/09_Property_Policy_Extract_FY26.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Alder Ridge Mutual Insurance Company  |  Policy ARP-7740-26  |  Extract for insured's use
Page 1
Property policy extract
Named insured: Owyhee Health System and subsidiaries
Policy: ARP-7740-26. Term: 1 October 2025 to 1 October 2026
Extract prepared for J. Reed, Director, Treasury & Insurance, 2 February 2026
Declarations
Item
Amount
Limit per occurrence
$500,000,000
Flood, per occurrence and annual aggregate, all coverages combined
$10,000,000
Service Interruption
$5,000,000
Equipment Breakdown
$50,000,000
Deductible, all perils not listed
$250,000 per occurrence, all coverages
combined
Deductible, Flood, any location wholly or partly in a Special Flood Hazard Area
(zone prefix A or V)
$1,000,000 per occurrence, all
coverages combined
Deductible, Flood, all other locations
$250,000 per occurrence, all coverages
combined
Section A. Insuring agreement
A.1 This policy insures Covered Property at scheduled locations against all risks of direct physical loss or
damage, except as excluded.
A.2 Covered Property includes buildings, equipment, stock and supplies. All ten facilities in the Statement
of Values dated 1 August 2025 are scheduled.
Section C. Time Element
C.1 Business Interruption. The Company will pay the actual loss of contribution margin during the Period
of Restoration resulting from direct physical loss or damage of the type insured to Covered Property at a
scheduled location.
C.2 Extra Expense. The Company will pay reasonable extra cost to continue operations following loss
insured under C.1, including relocation of patients.
C.4 Service Interruption. Coverage under C.1 and C.2 extends to loss resulting from interruption of
incoming electricity, gas, water or telecommunications at a scheduled location, when the interruption is
caused by direct physical loss or damage of the type insured to property of the supplier. Overhead
transmission and distribution lines, poles and towers more than 1,000 feet from the scheduled location
are not property of the supplier for the purpose of this clause. A waiting period of 24 hours applies.
C.6 Civil Authority. Coverage under C.1 extends for up to 30 days when an order of civil authority
prohibits access to a scheduled location because of direct physical damage of the type insured within five
miles.
C.7 Interdependency. Loss at one scheduled location that results from insured physical loss or damage at
another scheduled location is covered.
Section D. Definitions
D.5 Flood means rising or overflowing water from any natural or man-made body of water, surface water,
and mudflow or debris flow carried by water, whether or not driven by wind.

--- page 2 of 2 ---
Alder Ridge Mutual Insurance Company  |  Policy ARP-7740-26  |  Extract for insured's use
Page 2
D.8 Equipment Breakdown means sudden and accidental direct physical damage to Covered Property
arising from its own mechanical or electrical failure.
Section E. Exclusions
E.2 Loss of market, cancellation of appointments, or loss of use not resulting from insured direct physical
loss or damage at the location.
E.6 Deterioration of air quality, odor, or contamination by particulates, unless resulting from fire at the
scheduled location.
E.9 Changes in temperature or humidity, except as a direct result of Equipment Breakdown.
Sections B and F to K are not reproduced. Terms not shown do not alter the clauses above.
```

## 10\_Fuel\_and\_Rental\_Power\_Agreements.pdf

[Open the file](inputs/10_Fuel_and_Rental_Power_Agreements.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
OHS Supply Chain contract file SC-2231 / SC-2309  |  Scanned set
Page 1
Contract file: emergency fuel and rental power
SC-2231 Emergency diesel supply (in force). SC-2309 Rental power quotation (open to 31 July 2026).
SC-2231 Emergency diesel supply, summary of terms
Supplier: Gem Valley Petroleum LLC, Caldwell. Term: 1 January 2025 to 31 December 2027.
Clause
Terms
2 Scope
Routine and emergency delivery of dyed ultra-low sulfur diesel to all ten OHS facilities.
3 Routine visits
Supplier tops tanks to 95% when the remote gauge reads 60% (McCall 50%, Boise 70%).
4 Emergency service
Supplier's 12-Hour Emergency Response applies to each OHS facility.
7 Allocation
In an area-wide emergency the supplier delivers first to Schedule B public safety accounts, then to
other emergency accounts in the order calls are received. Response times in clause 4 are targets
when clause 7 is in effect.
9 Force majeure
Includes road closure by any public authority.
Schedule A, equipment suitable for hospital tank fill
Unit
Type
Capacity
Limits
14
Tank wagon, pump and 120 ft hose reel
2,800 gal
None
22
Tank wagon, pump and hose reel
2,800 gal
Not permitted on SH-55 north of Banks or
SH-75 (length and grade). Ada, Canyon,
Gem and Elmore only
31, 33
Transport tractor-trailers
9,000 gal
Gravity drop to underground tanks. Boise
and Nampa only
One driver is on call for each unit. Normal one-way drive times from the Caldwell rack: Emmett 40 min,
Mountain Home 1 h 10 min, Weiser 1 h 15 min, McCall 2 h 45 min, Hailey 3 h. Allow 1 h 15 min per stop
for loading, hookup and fill.
Schedule B, public safety accounts (first call)
Ada, Canyon and Gem county dispatch; Boise, Nampa, Caldwell and Emmett water; Caldwell and Star
wastewater; Idaho State Police Region 3; Payette County jail. Eleven accounts in all.

--- page 2 of 2 ---
OHS Supply Chain contract file SC-2231 / SC-2309  |  Scanned set
Page 2
SC-2309 Rental power quotation
Canyon Power Rentals, Nampa. Quotation 26-0442, 8 April 2026. Attention: W. Aguilar.
Item
Detail
Price
A
Docking station at Meridian service center: tap box, 2,000 A manual transfer, cam-lock
panel, pad
$270,000 installed
B
Guaranteed retainer, one 1,500 kW trailer-mounted generator with operator and fuel for
72 h, on site within 24 h of call, 15 June to 30 September, five seasons
$50,000 per season
C
Trailer chiller, 200 to 400 tons, with 500 kW generator
$9,800 per week plus
haul. No retainer
offered
Conditions
1. Item B is guaranteed within Ada and Canyon counties only. We hold one unit of this size for retainer
customers and will not sell a second retainer on it. 2. Item C and all other equipment are first come, first
served at the time of call. In the September 2024 wind event our fleet was fully committed within nine
hours of the first utility notice. 3. We do not send equipment past a road closure.
```

## 11\_FY27-28\_Resilience\_Capital\_Requests.xlsx

[Open the file](inputs/11_FY27-28_Resilience_Capital_Requests.xlsx) · Excel workbook, 8 KB

**Sheet: Requests**

| FY27–FY28 resilience capital requests |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Collected by Facilities and Supply Chain, closed 24 April 2026. Costs are all-in. Requests cannot be part-funded. |   |   |   |   |   |   |
| No. | Site | Request | Cost (\$M) | Sponsor | Weeks from funding to in service | Sponsor's case |
| R01 | CAL | Relocate transfer switches, main switchboard and fuel transfer pumps from lower level to level 1 | 3.4 | B. Martin | 74 | Lower level entry is at 2,361.4 ft and the 10-year flood is at 2,361.2 ft, so we are one bad spring from losing the building. Top item in the FY25 consultant register. Phase 1 of 2; phase 2 (bulk tank) \$2.8M in FY29. |
| R02 | CAL | Dock ramp flood gate to El. 2,364.5 (as-built), seal wall penetrations, put sump pumps on emergency power | 0.42 | B. Martin | 22 | Stopgap if R01 is not funded. |
| R03 | MCC | Solar and battery microgrid: 1.1 MW PV, 500 kW / 2,000 kWh battery, controls tied to existing generator | 4.6 | B. Martin | 80 | Covers the 72-hour shutoff with the generator. \$340,000 per year revenue by enrolling the existing 600 kW generator in the utility's demand response program, 120 hours per summer. Payback includes this revenue. |
| R04 | MCC | Second fuel tank, 4,000 gal, with automatic transfer to existing tank | 0.68 | B. Martin | 26 | Total on site becomes 5,500 gal. Gauge and 50% refill point unchanged. |
| R05 | WDR | Connect existing chiller and pumps to existing generator (equipment bus) | 0.55 | B. Martin | 20 | Generator is 1,000 kW and highest outage load so far is under 700 kW. Fast and cheap. |
| R06 | WDR | Second generator, 800 kW (site rating 710 kW), paralleling gear, chiller and pumps connected | 1.95 | B. Martin | 62 | Full cooling on emergency power. New unit goes beside the existing one in the northeast service yard. No fuel storage in this price. |
| R07 | WDR | Additional fuel tank, 5,000 gal | 0.46 | B. Martin | 26 | Brings site storage to 9,000 gal. |
| R08 | EMM | Connect chiller and pumps to existing generators (equipment bus), with load-shed on loss of one unit | 0.48 | B. Martin | 30 | Existing 2 × 500 kW units run lightly loaded. |
| R09 | ISC | Permanent 1,500 kW generator, switchgear and tank | 3.1 | W. Aguilar | 70 | Full plant backup for any outage. |
| R10 | ISC | Docking station and five-season rental generator retainer (quotation SC-2309 items A and B) | 0.52 | W. Aguilar | 12 | Covers the plant when we have warning. Pays for all five seasons up front. |
| R11 | WEI | Permanent flood wall, 640 ft, with two gates | 2.2 | B. Martin | 88 | Takes the campus out of the 0.2% flood. |
| R12 | WEI | Deployable flood barrier at generator and level 1 doors, 4 ft, with drill and storage | 0.16 | B. Martin | 10 | River forecast gives two days to put it up. Can be sold or moved. |
| R13 | NAM | Third chiller, 450 tons, and tower cell | 2.6 | B. Martin | 56 | Standby capacity on hot days. |
| R14 | MTH | Connect chiller and pumps to existing generator (equipment bus), soft starters | 0.74 | B. Martin | 38 | 750 kW generator, site load 420 kW. 2 West had to be moved in 2021. |
| R15 | BOI / NAM / EAG | Smoke package: carbon and MERV 13 filter sets, portable HEPA units, clinic entry vestibules | 0.46 | H. Sanchez | 16 | NAM pilot in 2025 cut smoke-day losses by 35% against BOI and EAG. |
| R16 | WDR | Temporary debris barrier along north property line, rain gauge alert | 0.24 | B. Martin | 5 | Suggested in the February post-fire memo. Design life five years. |
| R17 | EAG | 1,000 kW generator for surgery and linear accelerators | 2.4 | B. Martin | 66 | Keeps cases running in shutoffs. |
| R18 | MCC / WDR | Second emergency fuel supplier on seasonal standby, Cascade and Bellevue depots, summers 2026 and 2027 | 0.11 | W. Aguilar | 4 | Operating cost, both seasons. First-call status for OHS. Subject to road closures. |
| Total |   |   | 25.07 |   |   |   |

**Sheet: Funding**

| Funding sources |   |   |   |
|---|---|---|---|
| Finance, 24 April 2026. No other source has been identified for FY27 or FY28. |   |   |   |
| Source | Amount (\$M) | Available | Terms |
| FY27–FY28 resilience pool | 5 | 1 October 2026 | Board-approved ceiling for both years. Capital only |
| FY26 operating contingency | 0.41 | Now | CFO approval. Must be committed by 30 September 2026. Capital or operating |

## 12\_FY25\_Climate\_Risk\_Register\_Halden\_Frey.xlsx

[Open the file](inputs/12_FY25_Climate_Risk_Register_Halden_Frey.xlsx) · Excel workbook, 8 KB

**Sheet: Register FY25**

| Climate risk register FY25 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Halden Frey Climate Advisory, final, 30 May 2025. Scores 1 to 5, consultant's scales. |   |   |   |   |   |   |   |   |
| Rank | Site | Peril | Likelihood | Impact | Score | Band | Basis | Insurance |
| 1 | CAL | Flood | 5 | 5 | 25 | Extreme | Lower level floods in about a 12-year event; transfer switches and fuel pumps lost | Property policy, 80% recovery assumed |
| 2 | BOI | Wildfire smoke | 5 | 4 | 20 | Extreme | 2050 hazard percentile, SSP5-8.5 | Property policy, 80% recovery assumed |
| 3 | BOI | Extreme heat | 5 | 4 | 20 | Extreme | 2050 hazard percentile, SSP5-8.5 | Property policy, 80% recovery assumed |
| 4 | NAM | Wildfire smoke | 5 | 4 | 20 | Extreme | 2050 hazard percentile, SSP5-8.5 | Property policy, 80% recovery assumed |
| 5 | NAM | Extreme heat | 5 | 4 | 20 | Extreme | 2050 hazard percentile, SSP5-8.5 | Property policy, 80% recovery assumed |
| 6 | MTH | Extreme heat | 5 | 4 | 20 | Extreme | 2050 hazard percentile, SSP5-8.5 | Property policy, 80% recovery assumed |
| 7 | WEI | Flood | 4 | 4 | 16 | Extreme | Zone AE | Property policy, 80% recovery assumed |
| 8 | CAL | Wildfire smoke | 5 | 3 | 15 | Extreme | 2050 hazard percentile, SSP5-8.5 | Property policy, 80% recovery assumed |
| 9 | CAL | Extreme heat | 5 | 3 | 15 | Extreme | 2050 hazard percentile, SSP5-8.5 | Property policy, 80% recovery assumed |
| 10 | EMM | Extreme heat | 5 | 3 | 15 | Extreme | 2050 hazard percentile, SSP5-8.5 | Property policy, 80% recovery assumed |
| 11 | WEI | Extreme heat | 5 | 3 | 15 | Extreme | 2050 hazard percentile, SSP5-8.5 | Property policy, 80% recovery assumed |
| 12 | MCC | Wildfire smoke | 5 | 3 | 15 | Extreme | 2050 hazard percentile, SSP5-8.5 | Property policy, 80% recovery assumed |
| 13 | WDR | Wildfire smoke | 5 | 3 | 15 | Extreme | 2050 hazard percentile, SSP5-8.5 | Property policy, 80% recovery assumed |
| 14 | EAG | Wildfire smoke | 5 | 3 | 15 | Extreme | 2050 hazard percentile, SSP5-8.5 | Property policy, 80% recovery assumed |
| 15 | EAG | Extreme heat | 5 | 3 | 15 | Extreme | 2050 hazard percentile, SSP5-8.5 | Property policy, 80% recovery assumed |
| 16 | MTH | Power outage | 3 | 3 | 9 | Medium | Generator, 96+ hours fuel. One relocation in 2021 | Property policy, 80% recovery assumed |
| 17 | MTH | Wildfire smoke | 4 | 2 | 8 | Medium | 2050 hazard percentile, SSP5-8.5 | Property policy, 80% recovery assumed |
| 18 | EMM | Wildfire smoke | 4 | 2 | 8 | Medium | 2050 hazard percentile, SSP5-8.5 | Property policy, 80% recovery assumed |
| 19 | WEI | Wildfire smoke | 4 | 2 | 8 | Medium | 2050 hazard percentile, SSP5-8.5 | Property policy, 80% recovery assumed |
| 20 | MCC | Power outage | 4 | 2 | 8 | Medium | Generator, 96+ hours fuel. PSPS zone. 12-hour fuel contract | Property policy, 80% recovery assumed |
| 21 | WDR | Power outage | 4 | 2 | 8 | Medium | Generator, 96+ hours fuel. PSPS zone. 12-hour fuel contract | Property policy, 80% recovery assumed |
| 22 | EAG | Power outage | 4 | 2 | 8 | Medium | No surgery backup. PSPS zone | Property policy, 80% recovery assumed |
| 23 | NAM | Power outage | 3 | 2 | 6 | Medium | Two feeds. Generators, 96+ hours fuel | Property policy, 80% recovery assumed |
| 24 | CAL | Power outage | 3 | 2 | 6 | Medium | Generators, 96+ hours fuel | Property policy, 80% recovery assumed |
| 25 | EMM | Power outage | 3 | 2 | 6 | Medium | Generators, 96+ hours fuel. PSPS zone | Property policy, 80% recovery assumed |
| 26 | WEI | Power outage | 3 | 2 | 6 | Medium | Generator, 96+ hours fuel | Property policy, 80% recovery assumed |
| 27 | ISC | Extreme heat | 3 | 2 | 6 | Medium | 2050 hazard percentile, SSP5-8.5 | Property policy, 80% recovery assumed |
| 28 | BOI | Power outage | 2 | 2 | 4 | Low | Two independent feeds. Generators, 96+ hours fuel | Property policy, 80% recovery assumed |
| 29 | ISC | Wildfire smoke | 4 | 1 | 4 | Low | 2050 hazard percentile, SSP5-8.5 | Property policy, 80% recovery assumed |
| 30 | EMM | Flood | 1 | 3 | 3 | Low | Outside 0.2% | Property policy, 80% recovery assumed |
| 31 | MCC | Extreme heat | 3 | 1 | 3 | Low | 2050 hazard percentile, SSP5-8.5 | Property policy, 80% recovery assumed |
| 32 | WDR | Flood | 1 | 3 | 3 | Low | Outside mapped 0.2% floodplain | Property policy, 80% recovery assumed |
| 33 | WDR | Extreme heat | 3 | 1 | 3 | Low | 2050 hazard percentile, SSP5-8.5 | Property policy, 80% recovery assumed |
| 34 | BOI | Flood | 1 | 1 | 1 | Low | No mapped hazard | Property policy, 80% recovery assumed |
| 35 | NAM | Flood | 1 | 1 | 1 | Low | No mapped hazard | Property policy, 80% recovery assumed |
| 36 | MTH | Flood | 1 | 1 | 1 | Low | No mapped hazard | Property policy, 80% recovery assumed |
| 37 | MCC | Flood | 1 | 1 | 1 | Low | No mapped hazard | Property policy, 80% recovery assumed |
| 38 | EAG | Flood | 1 | 1 | 1 | Low | No mapped hazard | Property policy, 80% recovery assumed |
| 39 | ISC | Power outage | 1 | 1 | 1 | Low | No PSPS zone. No outage over 4 hours since opening | Property policy, 80% recovery assumed |
| 40 | ISC | Flood | 1 | 1 | 1 | Low | No mapped hazard | Property policy, 80% recovery assumed |

**Sheet: Hazard percentiles**

| Hazard percentiles, 2050, SSP5-8.5 |   |   |   |   |
|---|---|---|---|---|
| National percentile of modelled hazard at the site address, 100 = highest. Does not consider buildings or equipment. |   |   |   |   |
| Site | River flood | Extreme heat | Smoke | Wildfire |
| BOI | 41 | 78 | 81 | 58 |
| NAM | 38 | 82 | 80 | 61 |
| CAL | 88 | 84 | 80 | 62 |
| MTH | 22 | 89 | 74 | 66 |
| EMM | 47 | 81 | 83 | 63 |
| WEI | 91 | 85 | 77 | 64 |
| MCC | 18 | 34 | 94 | 97 |
| WDR | 29 | 31 | 92 | 95 |
| EAG | 24 | 79 | 82 | 74 |
| ISC | 27 | 80 | 80 | 33 |
