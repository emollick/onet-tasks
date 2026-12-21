# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ECP-0147\_RevA.pdf

[Open the file](inputs/ECP-0147_RevA.pdf) · PDF, 10 KB

```
--- page 1 of 3 ---
ECP-0147 Rev A   FW-200 battery and charge controller replacement   06/05/2026
Page 1
Comite Telemetry & Controls, LLC
Engineering Change Proposal ECP-0147
Title
FW-200 battery and charge controller replacement
Product
FW-200 roadside flood warning station, config S (solar). Config AC stations are not affected.
Originator
Kenneth Boudreaux, Engineering
Date / revision
June 5, 2026 / Rev A, for review
Class
Class I (form, fit or function; affects fielded units)
Change board
Thursday, June 18, 2026. Chair: Betty Okafor
Customer approval
Not needed. Customer notice only (J. Cruz).
1. Why we are changing
Two problems landed at once. First, battery sets are lasting about 24 months in our heat against a 48-month design
life. Enclosure temperatures at mid-afternoon run 120 to 130 F, and the current controller has no temperature
compensation, so it overcharges a hot battery from May through September. Field Service is changing a set on
nearly every station every two years.
Second, Solvane is ending production of the PWM-10 controller (our 10-4410). Last order date is June 30, 2026.
The replacement is their MPX-15 (our 10-4460), which handles AGM and lithium and has a temperature input. It
has a different terminal block and needs a fourth lead on the harness.
2. Alternatives
Alternative 1, lithium. One 12.8 V 50 Ah lithium iron phosphate pack (10-3340) replaces the two AGM batteries.
New controller 10-4460, new bracket 20-1240 with a built-in latch, new keyed harness 30-2260. The tray, straps
and lead-acid label come off.
Alternative 2, high-temperature AGM. Two 12 V 38 Ah pure-lead AGM batteries (10-3352) in the same case size
and on the same tray as today. New controller 10-4460. Harness 30-2207 is reworked to 30-2208 by adding the
temperature lead, about 0.3 hour on the bench.
CURRENT
Controller
10-4410
30-2207
10-3305
35 Ah
10-3305
35 Ah
20-1182
ALTERNATIVE 1
Controller
10-4460
30-2260
10-3340
12.8 V 50 Ah
20-1240
ALTERNATIVE 2
Controller
10-4460
30-2208
10-3352
38 Ah
10-3352
38 Ah
20-1182
Power tray inside 20-1204 enclosure, front view, not to scale. Enclosure, solar panel and fuses do not change.

--- page 2 of 3 ---
ECP-0147 Rev A   FW-200 battery and charge controller replacement   06/05/2026
Page 2
3. Parts list changes, per station
Part no
Description
Current
Alt 1
Alt 2
10-3305
Battery AGM 12 V 35 Ah
2
0
0
10-3340
Battery LiFePO4 12.8 V 50 Ah (new)
1
0
10-3352
Battery AGM pure lead 12 V 38 Ah (new)
0
2
10-4410
Charge controller 10 A PWM
1
0
0
10-4460
Charge controller 15 A MPPT, with temperature probe (new)
1
1
20-1182
Tray, battery, 2 x 35 Ah
1
0
1
20-1240
Bracket, single pack, latching (new)
1
0
20-1190
Strap, hold-down
2
0
2
30-2207
Harness, battery to controller
1
0
0
30-2208
Harness, reworked from 30-2207 (new)
0
1
30-2260
Harness, keyed, 4-lead (new)
1
0
40-0071
Label, lead-acid battery
1
0
1
40-0088
Label, lithium battery (new)
1
0
40-0075
Label, FW-200 wiring diagram
Rev C
Rev D
Rev D
4. Performance
Current
Alt 1
Alt 2
Expected battery life in our heat
24 months
96 months or more
48 months
Run time, no sun, beacons flashing
31 hours
44 hours
35 hours
Battery weight per station
47 lb (two)
13.2 lb (one)
63 lb (two)
Low temperature
No limit here
Pack blocks charging
below 32 F
No limit here
Tech time on site: routine battery change
0.75 hour
0.5 hour
0.75 hour
Tech time on site: conversion of a fielded
station
n/a
1.5 hours
1.25 hours
5. Interchangeability
Alt 1. Not interchangeable in either direction. 10-3340 must never go in a station that still has the 10-4410
controller, and 10-3305 must never go in a converted station. The keyed harness prevents both.
Alt 2. 10-3352 can go in an unconverted station with the 10-4410 controller, always as a pair. It will not reach full life
there. 10-3305 should not go in a converted station except in an emergency.
Controller, both alternatives. 10-4460 cannot be dropped into an unconverted station because of the terminal
block and harness. After cut-in, a fielded station with a failed 10-4410 gets the full conversion instead of a
like-for-like controller.
6. Fielded stations
We do not want a recall. A config S station is converted when its battery set comes due at 24 months, starting on
the first day of the cut-in month. Sets that come due before cut-in get 10-3305 one more time and convert at the
next change.
First wave: every station whose set comes due from cut-in through May 31, 2027, so those are behind us when the
2027 season opens June 1. I have not counted them. My guess is around 80. After that the rest of the fleet converts
as it comes due. A few 10-3305 will still be needed for theft and lightning losses on unconverted stations until the
fleet is done.

--- page 3 of 3 ---
ECP-0147 Rev A   FW-200 battery and charge controller replacement   06/05/2026
Page 3
A conversion kit is the same list as section 3: battery, controller, harness and label, plus the bracket for Alt 1. For Alt
2 the tray and straps stay in the station.
7. Schedule
Step
Alt 1
Alt 2
New parts ordered
Monday after approval
Monday after approval
10-3340 / 10-3352 and 10-4460
See vendor quotes
See vendor quotes
Bracket 20-1240 (Plank Road Fabricators)
5 weeks, $36.00 ea
Harness
30-2260, 6 weeks, $34.00 ea
30-2208, rework, 2 weeks
Drawings and document changes
8 weeks from approval
8 weeks from approval
First article build and test, once all parts are through
receiving
10 working days (includes hot box
and cutoff test)
5 working days
Engineering target for cut-in
September build
September build
8. Engineering position
Engineering leans toward Alternative 1 for life and run time. Alternative 2 also meets the requirement. The board will
pick one on June 18 after the reviews are in.
9. Reviews for the board
Area
Reviewer
Form
Status
Engineering
Kenneth Boudreaux
This ECP
Complete
Quality
Gloria Robertson
F-QA-09
In work
Production
Kyle Riley
F-PR-05
In work
Field Service
Cheyenne Phillips
F-FS-03
In work
Purchasing
Wanda Reed
Vendor quotes
Complete
Logistics
F-LOG-12
Open
Documents
Ashley Russell
Document index
Complete
```

## F-LOG-12\_Logistics\_Impact\_Assessment.docx

[Open the file](inputs/F-LOG-12_Logistics_Impact_Assessment.docx) · Word document, 40 KB

| ECP no. and revision |     | Product           |     |
|----------------------|-----|-------------------|-----|
| Title                |     | Change board date |     |
| Prepared by          |     | Date              |     |

#### 1. Logistics position

*Support, support with conditions, or do not support. Give the conditions. Then say which alternative Logistics prefers and why.*

| **Alternative** | **Position** | **Conditions and main reasons** |
|-----------------|--------------|---------------------------------|
| 1               |              |                                 |
| 2               |              |                                 |
| Preferred       |              |                                 |

#### 2. Where used and interchangeability

| **Part affected** | **Used on (products and kits)** | **Alt 1 effect** | **Alt 2 effect** |
|-------------------|---------------------------------|------------------|------------------|
|                   |                                 |                  |                  |
|                   |                                 |                  |                  |
|                   |                                 |                  |                  |
|                   |                                 |                  |                  |
|                   |                                 |                  |                  |
|                   |                                 |                  |                  |

#### 3. Cut-in

|                                                  | **Alternative 1** | **Alternative 2** |
|--------------------------------------------------|-------------------|-------------------|
| **Pacing part and dock date**                    |                   |                   |
| **Through receiving and first article**          |                   |                   |
| **Earliest supportable build and kit pull date** |                   |                   |
| **First serial number**                          |                   |                   |
| **Against Engineering target**                   |                   |                   |

#### 4. Stock and open orders

*One line per affected part per alternative. Codes are on the last page.*

| **Alt** | **Part no** | **Available** | **On order** | **Needed to cut-in** | **Left over (short)** | **Code** | **Value \$** | **Action and last date to act** |
|---------|-------------|---------------|--------------|----------------------|-----------------------|----------|--------------|---------------------------------|
|         |             |               |              |                      |                       |          |              |                                 |
|         |             |               |              |                      |                       |          |              |                                 |
|         |             |               |              |                      |                       |          |              |                                 |
|         |             |               |              |                      |                       |          |              |                                 |
|         |             |               |              |                      |                       |          |              |                                 |
|         |             |               |              |                      |                       |          |              |                                 |
|         |             |               |              |                      |                       |          |              |                                 |
|         |             |               |              |                      |                       |          |              |                                 |
|         |             |               |              |                      |                       |          |              |                                 |
|         |             |               |              |                      |                       |          |              |                                 |
|         |             |               |              |                      |                       |          |              |                                 |
|         |             |               |              |                      |                       |          |              |                                 |

#### 5. Fielded stations

|                                                                           | **Alternative 1** | **Alternative 2** |
|---------------------------------------------------------------------------|-------------------|-------------------|
| **First wave, stations**                                                  |                   |                   |
| **of those, serviced by CTC**                                             |                   |                   |
| **of those, serviced by customer crews**                                  |                   |                   |
| **Stations still to convert after first wave**                            |                   |                   |
| **CTC tech hours for first wave, and hours above a plain battery change** |                   |                   |
| **Effect on field service and customer crews**                            |                   |                   |

#### 6. Spares and first buy

|                                                       | **Alternative 1** | **Alternative 2** |
|-------------------------------------------------------|-------------------|-------------------|
| **Customer spares kits: what changes**                |                   |                   |
| **Support of unconverted stations during changeover** |                   |                   |
| **First buy, batteries (qty and \$)**                 |                   |                   |
| **First buy, controllers (qty and \$)**               |                   |                   |
| **First buy, other new parts**                        |                   |                   |

#### 7. Packaging, handling, storage and shipping

|                                         | **Alternative 1** | **Alternative 2** |
|-----------------------------------------|-------------------|-------------------|
| **Transport class and how we may ship** |                   |                   |
| **Emergency shipments**                 |                   |                   |
| **Carrier accounts and papers**         |                   |                   |
| **Storage in our warehouse**            |                   |                   |
| **Handling**                            |                   |                   |

#### 8. Documents

| **Doc no** | **Title** | **Alt 1 (Y/N)** | **Alt 2 (Y/N)** | **Pages** | **What changes** |
|------------|-----------|-----------------|-----------------|-----------|------------------|
|            |           |                 |                 |           |                  |
|            |           |                 |                 |           |                  |
|            |           |                 |                 |           |                  |
|            |           |                 |                 |           |                  |
|            |           |                 |                 |           |                  |
|            |           |                 |                 |           |                  |
|            |           |                 |                 |           |                  |
|            |           |                 |                 |           |                  |
|            |           |                 |                 |           |                  |
|            |           |                 |                 |           |                  |
|            |           |                 |                 |           |                  |
|            |           |                 |                 |           |                  |
|            |           |                 |                 |           |                  |
|            |           |                 |                 |           |                  |
|            |           |                 |                 |           |                  |
|            |           |                 |                 |           |                  |

#### 9. Training, tools and test equipment

| **Item** | **Alternative 1** | **Alternative 2** |
|----------|-------------------|-------------------|
|          |                   |                   |
|          |                   |                   |
|          |                   |                   |
|          |                   |                   |
|          |                   |                   |

#### 10. Disposal of removed and leftover parts

| **Item** | **Alternative 1** | **Alternative 2** |
|----------|-------------------|-------------------|
|          |                   |                   |
|          |                   |                   |
|          |                   |                   |

#### 11. Actions

| **No.** | **Action** | **Applies to (Alt 1, Alt 2, both)** | **Owner** | **Due** |
|---------|------------|-------------------------------------|-----------|---------|
|         |            |                                     |           |         |
|         |            |                                     |           |         |
|         |            |                                     |           |         |
|         |            |                                     |           |         |
|         |            |                                     |           |         |
|         |            |                                     |           |         |
|         |            |                                     |           |         |
|         |            |                                     |           |         |
|         |            |                                     |           |         |
|         |            |                                     |           |         |

#### Filling in this form

1.  One form covers every alternative in the ECP.

2.  Available stock is on hand in MAIN and VAN, less allocated. MRB stock does not count.

3.  Needed to cut-in covers every product that uses the part: builds whose kit pull comes before the cut-in kit pull, plus service issues at the 12-month average, counted from the first of next month up to the cut-in month. Round up to whole parts. Do not break up finished kits to get parts.

4.  Dates: new parts are ordered the Monday after the board. Add the quoted lead time, 5 working days for receiving inspection, then the first article time in the ECP. Cut-in is the first build with a kit pull after that. Builds are not split between configurations.

5.  First buy covers builds on the published schedule from cut-in on, the first wave, and one station set for each spares kit customers hold. Round up to the vendor quantity. Purchasing sets safety stock later.

6.  Value at the unit cost on the stock report.

| **Code** | **Meaning**                          |
|----------|--------------------------------------|
| U        | Use up (builds, service or spares)   |
| R        | Rework to the new part               |
| V        | Cancel, cut back or return to vendor |
| S        | Scrap or recycle                     |
| H        | Hold for another product             |
| N        | No effect                            |

## FW200\_installed\_base.xlsx

[Open the file](inputs/FW200_installed_base.xlsx) · Excel workbook, 22 KB

**Sheet: Register**

| Serial no | Customer | Site | Config | Status | Commissioned | Battery set date | Serviced by | Notes |
|---|---|---|---|---|---|---|---|---|
| FW200-0001 | Livingston Parish OHSEP | LA 16 @ Hornsby Creek | S | Active | 2019-03-05 | 2025-09-03 | CTC |   |
| FW200-0002 | Jones County, MS EMA | MS 28 @ Leaf River | S | Retired | 2019-03-20 | 2024-02-04 | OWN | Customer moved to USGS gauge |
| FW200-0003 | Lafayette Consolidated Govt | Landry Rd @ Vermilion River | S | Active | 2019-03-21 | 2024-12-09 | OWN |   |
| FW200-0004 | Livingston Parish OHSEP | LA 16 @ Grays Creek | S | Active | 2019-04-15 | 2026-05-07 | CTC |   |
| FW200-0005 | Vermilion Parish Police Jury | LA 335 @ Vermilion River | S | Active | 2019-04-24 | 2025-08-28 | CTC |   |
| FW200-0006 | Ouachita Parish Police Jury | LA 34 @ Cheniere Creek | S | Active | 2019-04-30 | 2026-03-17 | OWN |   |
| FW200-0007 | Tangipahoa Parish Govt | Wardline Rd @ Tangipahoa River | S | Active | 2019-05-10 | 2026-01-14 | CTC |   |
| FW200-0008 | St. Tammany Parish DPW | Penn Mill Rd @ Bayou Liberty | S | Active | 2019-05-29 | 2025-09-12 | OWN |   |
| FW200-0009 | City of Baton Rouge / EBR Parish | Greenwell Springs Rd @ Beaver Bayou | S | Active | 2019-06-14 | 2026-03-20 | CTC |   |
| FW200-0010 | Pike County, MS EMA | MS 48 @ Bogue Chitto | S | Active | 2019-06-27 | 2024-08-14 | OWN |   |
| FW200-0011 | Orange County, TX OEM | FM 408 @ Tiger Creek | S | Active | 2019-06-28 | 2026-03-16 | OWN |   |
| FW200-0012 | Livingston Parish OHSEP | Cane Market Rd @ West Colyell | S | Active | 2019-07-11 | 2024-08-14 | CTC | Bucket truck needed for beacon |
| FW200-0013 | Livingston Parish OHSEP | LA 447 @ Hornsby Creek | S | Active | 2019-07-12 | 2024-09-12 | CTC |   |
| FW200-0014 | West Feliciana Parish Govt | Solitude Rd @ Alexander Creek | S | Active | 2019-07-24 | 2024-07-20 | CTC |   |
| FW200-0015 | Lafayette Consolidated Govt | Duhon Rd @ Isaac Verot Coulee | S | Active | 2019-08-19 | 2026-04-01 | OWN |   |
| FW200-0016 | Calcasieu Parish Police Jury | Corbina Rd @ Bayou Contraband | S | Active | 2019-08-21 | 2025-08-20 | OWN |   |
| FW200-0017 | Ascension Parish DPW | LA 431 @ Muddy Creek | S | Active | 2019-09-07 | 2025-03-21 | CTC |   |
| FW200-0018 | Livingston Parish OHSEP | LA 447 @ Dumplin Creek | S | Active | 2019-09-25 | 2026-01-02 | CTC |   |
| FW200-0019 | Lafayette Consolidated Govt | Verot School Rd @ Coulee Ile des Cannes | S | Retired | 2019-09-25 | 2023-02-18 | OWN | Scrapped, flood damage |
| FW200-0020 | Ascension Parish DPW | LA 42 @ Henderson Bayou | S | Active | 2019-10-15 | 2025-06-20 | CTC |   |
| FW200-0021 | St. Tammany Parish DPW | LA 1081 @ Bayou Liberty | S | Active | 2019-10-30 | 2025-04-23 | OWN |   |
| FW200-0022 | St. Tammany Parish DPW | Brewster Rd @ Tchefuncte River | S | Active | 2019-11-05 | 2025-09-09 | OWN |   |
| FW200-0023 | St. Tammany Parish DPW | LA 1077 @ Little Bogue Falaya | S | Active | 2019-11-17 | 2026-02-06 | OWN |   |
| FW200-0024 | Rapides Parish Police Jury | LA 121 @ Flagon Bayou | S | Active | 2019-11-25 | 2025-10-31 | OWN |   |
| FW200-0025 | Rapides Parish Police Jury | LA 488 @ Calcasieu River | S | Active | 2019-12-02 | 2024-07-24 | OWN | Wasps |
| FW200-0026 | Pointe Coupee Parish Govt | LA 78 @ Bayou Grosse Tete | S | Active | 2019-12-06 | 2025-10-07 | CTC |   |
| FW200-0027 | St. Tammany Parish DPW | LA 36 @ Bogue Falaya | S | Active | 2019-12-10 | 2025-05-22 | OWN |   |
| FW200-0028 | Lafayette Consolidated Govt | W Broussard Rd @ Isaac Verot Coulee | S | Active | 2020-01-09 | 2025-07-01 | OWN |   |
| FW200-0029 | Pike County, MS EMA | Leatherwood Rd @ Tangipahoa River | S | Active | 2020-01-27 | 2026-05-19 | OWN |   |
| FW200-0030 | Tangipahoa Parish Govt | Wardline Rd @ Ponchatoula Creek | S | Active | 2020-02-13 | 2025-07-30 | CTC |   |
| FW200-0031 | St. Tammany Parish DPW | Brewster Rd @ Little Bogue Falaya | S | Active | 2020-02-25 | 2026-05-06 | OWN |   |
| FW200-0032 | Ouachita Parish Police Jury | Prairie Rd @ Bayou DeSiard | S | Active | 2020-02-26 | 2024-08-19 | OWN |   |
| FW200-0033 | City of Baton Rouge / EBR Parish | Blackwater Rd @ Ward Creek | S | Active | 2020-03-16 | 2026-02-03 | CTC |   |
| FW200-0034 | East Feliciana Parish Police Jury | LA 19 @ Sandy Creek | S | Active | 2020-03-23 | 2026-04-05 | CTC |   |
| FW200-0035 | Ouachita Parish Police Jury | LA 34 @ Youngs Bayou | S | Active | 2020-03-24 | 2025-07-31 | OWN |   |
| FW200-0036 | City of Baton Rouge / EBR Parish | Hooper Rd @ Bayou Manchac | S | Active | 2020-04-07 | 2026-01-16 | CTC |   |
| FW200-0037 | Orange County, TX OEM | FM 1130 @ Adams Bayou | S | Active | 2020-04-24 | 2025-07-25 | OWN |   |
| FW200-0038 | Jones County, MS EMA | MS 15 @ Bogue Homa | S | Active | 2020-05-13 | 2024-10-31 | OWN |   |
| FW200-0039 | Calcasieu Parish Police Jury | Gulf Hwy @ Houston River | S | Active | 2020-05-26 | 2026-05-27 | OWN |   |
| FW200-0040 | Lafayette Consolidated Govt | Vincent Rd @ Isaac Verot Coulee | S | Active | 2020-05-27 | 2025-10-14 | OWN |   |
| FW200-0041 | Orange County, TX OEM | FM 105 @ Tiger Creek | S | Active | 2020-06-19 | 2025-01-07 | OWN |   |
| FW200-0042 | Ascension Parish DPW | LA 42 @ Muddy Creek | S | Retired | 2020-06-30 | 2024-04-19 | CTC | Removed, bridge replaced |
| FW200-0043 | City of Baton Rouge / EBR Parish | Denham Rd @ Bayou Manchac | S | Active | 2020-07-02 | 2025-11-05 | CTC |   |
| FW200-0044 | St. Tammany Parish DPW | Brewster Rd @ Bogue Falaya | S | Active | 2020-07-08 | 2025-08-06 | OWN |   |
| FW200-0045 | Calcasieu Parish Police Jury | Corbina Rd @ English Bayou | S | Active | 2020-07-24 | 2025-06-10 | OWN | Panel shaded, trim yearly |
| FW200-0046 | Rapides Parish Police Jury | LA 121 @ Bayou Rapides | S | Active | 2020-08-12 | 2025-06-07 | OWN |   |
| FW200-0047 | City of Baton Rouge / EBR Parish | Pecue Ln @ Bayou Manchac | S | Active | 2020-08-24 | 2025-08-20 | CTC |   |
| FW200-0048 | St. Tammany Parish DPW | LA 36 @ Bayou Liberty | S | Retired | 2020-08-27 | 2024-04-23 | OWN | Removed, bridge replaced |
| FW200-0049 | East Feliciana Parish Police Jury | LA 19 @ Redwood Creek | S | Retired | 2020-09-17 | 2024-03-10 | CTC | Hit by truck, not rebuilt |
| FW200-0050 | Jones County, MS EMA | Lower Myrick Rd @ Bogue Homa | S | Stored | 2020-09-18 |   | OWN | In customer barn, batteries removed |
| FW200-0051 | Ascension Parish DPW | Parker Rd @ Henderson Bayou | S | Active | 2020-10-01 | 2025-02-20 | CTC |   |
| FW200-0052 | Tangipahoa Parish Govt | LA 1054 @ Ponchatoula Creek | S | Active | 2020-10-13 | 2026-03-03 | CTC |   |
| FW200-0053 | Pike County, MS EMA | MS 570 @ Bogue Chitto | S | Active | 2020-10-15 | 2025-01-13 | OWN |   |
| FW200-0054 | City of Baton Rouge / EBR Parish | Blackwater Rd @ Comite River | S | Stored | 2020-11-02 |   | CTC | Pulled for bridge work, batteries removed |
| FW200-0055 | St. Helena Parish Police Jury | LA 1042 @ Tickfaw River | S | Active | 2020-11-18 | 2025-07-14 | CTC |   |
| FW200-0056 | St. Tammany Parish DPW | Brewster Rd @ Bayou Liberty | S | Retired | 2020-11-24 | 2025-03-17 | OWN | Customer moved to USGS gauge |
| FW200-0057 | St. Tammany Parish DPW | LA 36 @ Abita River | S | Active | 2020-12-10 | 2024-08-28 | OWN |   |
| FW200-0058 | St. Tammany Parish DPW | LA 1077 @ Tchefuncte River | S | Active | 2020-12-23 | 2026-02-11 | OWN |   |
| FW200-0059 | City of Baton Rouge / EBR Parish | Elliott Rd @ Comite River | S | Active | 2021-01-08 | 2026-02-03 | CTC |   |

… (241 more rows in the original file)

**Sheet: Codes**

| FW-200 installed base, through May 2026 shipments. Updated 06/05/2026 (C. Phillips) |   |   |
|---|---|---|
| Field | Code | Meaning |
| Config | S | Standard: solar panel, charge controller, two 12 V 35 Ah batteries |
| Config | AC | Line powered, one 7 Ah backup battery (10-3120), no charge controller |
| Status | Active | In the field and working, or due for service |
| Status | Yard | Built and accepted, still in our yard. Battery set date is the build date |
| Status | Stored | Pulled by the customer, batteries removed. Gets a battery set when it goes back up |
| Status | Retired | Gone for good. Record kept for history, set date is the last one we had |
| Serviced by | CTC | Our field techs do the battery changes from the vans |
| Serviced by | OWN | Customer crew does the work, we ship them the parts |
| Battery set date |   | Date the current pair went in. Both batteries always change together |

## FW200\_support\_data.xlsx

[Open the file](inputs/FW200_support_data.xlsx) · Excel workbook, 12 KB

**Sheet: Where used**

| Part no | Description | Used on | Qty per |
|---|---|---|---|
| 10-3305 | BATTERY AGM 12V 35AH M6 | FW-200 (S) | 2 |
| 10-3305 | BATTERY AGM 12V 35AH M6 | SK-200 | 2 |
| 10-4410 | CHG CTRLR 10A PWM | FW-200 (S) | 1 |
| 10-4410 | CHG CTRLR 10A PWM | RG-50 | 1 |
| 10-4410 | CHG CTRLR 10A PWM | SK-200 | 1 |
| 20-1182 | TRAY BATTERY 2X35AH ALUM | FW-200 (S) | 1 |
| 20-1190 | STRAP HOLD-DOWN BATTERY | FW-200 (S) | 2 |
| 20-1190 | STRAP HOLD-DOWN BATTERY | FW-100 | 2 |
| 20-1190 | STRAP HOLD-DOWN BATTERY | RG-50 | 1 |
| 30-2207 | HARNESS BATT TO CTRLR FW-200 | FW-200 (S) | 1 |
| 40-0071 | LABEL LEAD-ACID BATTERY | FW-200 (S) | 1 |
| 40-0071 | LABEL LEAD-ACID BATTERY | FW-100 | 1 |
| 40-0071 | LABEL LEAD-ACID BATTERY | RG-50 | 1 |
| 40-0075 | LABEL FW-200 WIRING DIAGRAM | FW-200 (S) | 1 |
| 10-3120 | BATTERY AGM 12V 7AH | FW-200 (AC) | 1 |
| 10-3120 | BATTERY AGM 12V 7AH | RG-50 | 1 |
| 10-4415 | FUSE ATO 15A | FW-200 (S) | 2 |
| 10-4415 | FUSE ATO 15A | SK-200 | 4 |

**Sheet: Customer spares kits**

| Site spares kits held by customers (kept at their barns, used by their crews) |   |   |
|---|---|---|
| Customer | Kit | Kits held |
| St. Tammany Parish DPW | SK-200 | 2 |
| Lafayette Consolidated Govt | SK-200 | 2 |
| Calcasieu Parish Police Jury | SK-200 | 2 |
| Rapides Parish Police Jury | SK-200 | 1 |
| Ouachita Parish Police Jury | SK-200 | 1 |
| Pike County, MS EMA | SK-200 | 1 |
| Jones County, MS EMA | SK-200 | 1 |
| Orange County, TX OEM | SK-200 | 1 |

**Sheet: Documents**

| Document index, power-related and neighbors (A. Russell) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Doc no | Title | Rev | Rev date | Pages | Parts and topics called out | Pages that call them out |
| IM-200 | FW-200 Installation Manual | G | 2024-08-12 | 64 | 10-3305, 10-4410, 20-1182, 30-2207; power wiring diagram | 9 |
| OM-200 | FW-200 Operation &amp; Maintenance Manual | F | 2024-09-03 | 88 | 10-3305 care and replacement, 10-4410 lamp codes | 11 |
| IPC-200 | FW-200 Illustrated Parts Catalog | H | 2025-02-20 | 42 | 10-3305, 10-4410, 20-1182, 20-1190, 30-2207 | 4 |
| FSI-031 | Field Service: Battery Set Replacement | D | 2023-11-06 | 6 | 10-3305, 20-1182, 20-1190 | 6 |
| FSI-038 | Field Service: Radar Sensor Alignment | B | 2022-05-16 | 8 | 10-5230 | 5 |
| FSI-044 | Field Service: Charge Controller Setup | B | 2022-10-10 | 4 | 10-4410 jumper settings, FW-200 | 4 |
| WI-P-210 | Assembly: FW-200 Power Tray | E | 2025-01-13 | 12 | 10-3305, 10-4410, 20-1182, 20-1190, 30-2207 | 12 |
| WI-P-233 | Assembly: Mast and Base | C | 2023-03-27 | 10 | 20-1311, 20-1318 | 6 |
| WI-S-015 | Packing and Shipping Batteries | B | 2023-06-05 | 5 | Any nonspillable lead-acid battery | 5 |
| WI-S-022 | Battery Storage and Top-Charge | C | 2024-04-15 | 3 | 10-3305, 10-3120; 90-day charge cycle | 3 |
| QI-107 | Receiving Inspection: Batteries | B | 2023-02-14 | 3 | 10-3305 and 10-3120 open-circuit voltage limits | 2 |
| QI-112 | Final Test: FW-200 | F | 2025-05-19 | 14 | 10-3305 conductance test, 10-4410 set points | 3 |
| SDS-01 | Safety Data Sheet Binder, Shop and Vans | - | 2026-01-09 | 96 | Sheet for 10-3305 / 10-3120 by maker | 8 |
| QC-200 | Customer Quick Card (inside enclosure door) | C | 2023-08-21 | 2 | Photo of two batteries on 20-1182 tray | 1 |
| TD-05 | Field Tech Class: Power System | C | 2024-10-28 | 38 | 10-3305, 10-4410, conductance tester | 22 |
| PL-SK200 | SK-200 Packing List | C | 2023-09-18 | 1 | 10-3305, 10-4410, 10-4415 | 1 |
| SPL-26 | Spare Parts Price List 2026 | - | 2026-01-02 | 6 | 10-3305, 10-4410, 20-1182, 30-2207, SK-200 | 2 |
| IM-RG50 | RG-50 Rain Gauge Manual | D | 2024-03-11 | 36 | 10-4410, 10-3120 | 3 |
| OM-BCN | Beacon Head Service Sheet | A | 2021-07-19 | 4 | 10-6110 | 4 |

**Sheet: Tools and people**

| Type | Item | Qty | Note |
|---|---|---|---|
| Tool | Conductance battery tester, 12 V lead-acid | 3 | One per van |
| Tool | Bench charger, 4-bank, AGM profile only | 2 | Battery rack, warehouse |
| Tool | Torque driver, M6 terminal | 4 | Vans and bench |
| Tool | DC load bank, 12 V 20 A, with timer | 1 | Test bench. Works with any chemistry |
| People | Field techs | 5 | Last power system class (TD-05) Nov 2024 |
| People | Shipping and receiving | 2 | DOT hazmat training: general awareness plus nonspillable batteries only, May 2024 |
| People | Assembly, power tray station | 3 |   |
| Place | Warehouse battery rack B-01 / B-02 | 1 | 96 positions, 12 V group U1 size. Building is not air conditioned; 94-98 F on summer afternoons |
| Account | Parcel carrier, ground and overnight air | 1 | No hazardous materials agreement on file |
| Account | LTL carrier | 1 | Takes placarded and Class 9 freight with proper papers |
| Account | Gulf States Battery Supply core pickup | 1 | Monthly, lead-acid only |

**Sheet: Battery shipments 12 mo**

| Batteries shipped to customers that do their own service, June 2025 to May 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Shipment | Date | Ship to | Part no | Qty | Mode | Reason |
| SH-2511 | 2025-06-19 | Calcasieu Parish Police Jury | 10-3305 | 2 | Parcel ground | Theft or damage |
| SH-2518 | 2025-06-20 | Pike County, MS EMA | 10-3305 | 10 | LTL | Scheduled change |
| SH-2525 | 2025-06-30 | Ouachita Parish Police Jury | 10-3305 | 4 | Parcel ground | Scheduled change |
| SH-2532 | 2025-07-02 | Lafayette Consolidated Govt | 10-3305 | 2 | Parcel ground | Scheduled change |
| SH-2539 | 2025-07-23 | Pike County, MS EMA | 10-3305 | 8 | LTL | Scheduled change |
| SH-2546 | 2025-07-28 | Pike County, MS EMA | 10-3305 | 8 | LTL | Scheduled change |
| SH-2553 | 2025-08-14 | Orange County, TX OEM | 10-3305 | 2 | Parcel ground | Theft or damage |
| SH-2560 | 2025-08-14 | Calcasieu Parish Police Jury | 10-3305 | 2 | Parcel ground | Theft or damage |
| SH-2567 | 2025-08-20 | Pike County, MS EMA | 10-3305 | 4 | Parcel ground | Scheduled change |
| SH-2574 | 2025-09-16 | Lafayette Consolidated Govt | 10-3305 | 2 | Parcel ground | Scheduled change |
| SH-2581 | 2025-09-25 | St. Tammany Parish DPW | 10-3305 | 4 | Parcel ground | Scheduled change |
| SH-2588 | 2025-09-29 | St. Tammany Parish DPW | 10-3305 | 2 | Overnight air | Station down |
| SH-2595 | 2025-10-02 | Lafayette Consolidated Govt | 10-3305 | 2 | Parcel ground | Scheduled change |
| SH-2602 | 2025-10-27 | Jones County, MS EMA | 10-3305 | 2 | Overnight air | Station down |
| SH-2609 | 2025-11-04 | Rapides Parish Police Jury | 10-3305 | 2 | Parcel ground | Scheduled change |
| SH-2616 | 2025-11-24 | St. Tammany Parish DPW | 10-3305 | 2 | Overnight air | Station down |
| SH-2623 | 2025-12-02 | Jones County, MS EMA | 10-3305 | 10 | LTL | Scheduled change |
| SH-2630 | 2025-12-23 | Lafayette Consolidated Govt | 10-3305 | 2 | Parcel ground | Theft or damage |
| SH-2637 | 2026-01-06 | Lafayette Consolidated Govt | 10-3305 | 2 | Parcel ground | Theft or damage |
| SH-2644 | 2026-01-23 | Rapides Parish Police Jury | 10-3305 | 4 | Parcel ground | Scheduled change |
| SH-2651 | 2026-02-03 | Pike County, MS EMA | 10-3305 | 2 | Overnight air | Station down |
| SH-2658 | 2026-02-06 | Orange County, TX OEM | 10-3305 | 2 | Overnight air | Station down |
| SH-2665 | 2026-03-05 | Orange County, TX OEM | 10-3305 | 2 | Overnight air | Station down |
| SH-2672 | 2026-03-17 | Pike County, MS EMA | 10-3305 | 2 | Overnight air | Station down |
| SH-2679 | 2026-04-10 | Orange County, TX OEM | 10-3305 | 2 | Parcel ground | Scheduled change |
| SH-2686 | 2026-04-29 | St. Tammany Parish DPW | 10-3305 | 4 | Parcel ground | Scheduled change |
| SH-2693 | 2026-05-27 | Lafayette Consolidated Govt | 10-3305 | 4 | Parcel ground | Scheduled change |
| SH-2700 | 2026-05-27 | Orange County, TX OEM | 10-3305 | 2 | Parcel ground | Scheduled change |

## Stock\_and\_orders\_2026-06-08.xlsx

[Open the file](inputs/Stock_and_orders_2026-06-08.xlsx) · Excel workbook, 12 KB

**Sheet: Stock**

| Stock status as of close 06/08/2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Allocated = June service orders and shipments not yet pulled. June build kits are already out of these numbers. MRB = failed returns held for disposition, not usable. |   |   |   |   |   |   |   |
| Part no | Description | Loc type | Bin | On hand | Allocated | Unit cost | Primary source |
| 10-3120 | BATTERY AGM 12V 7AH | MAIN | B-02-1 | 34 | 6 | 18.9 | Gulf States Battery Supply |
| 10-3305 | BATTERY AGM 12V 35AH M6 | MAIN | B-01-1 | 74 | 14 | 92.4 | Gulf States Battery Supply |
| 10-3305 | BATTERY AGM 12V 35AH M6 | VAN | VAN 1-3 | 12 | 0 | 92.4 | Gulf States Battery Supply |
| 10-3305 | BATTERY AGM 12V 35AH M6 | MRB | CAGE | 9 | 0 | 0 | Gulf States Battery Supply |
| 10-4410 | CHG CTRLR 10A PWM | MAIN | C-04-3 | 26 | 3 | 78.5 | Solvane Controls |
| 10-4410 | CHG CTRLR 10A PWM | VAN | VAN 1-3 | 4 | 0 | 78.5 | Solvane Controls |
| 10-4410 | CHG CTRLR 10A PWM | MRB | CAGE | 5 | 0 | 0 | Solvane Controls |
| 10-4415 | FUSE ATO 15A | MAIN | C-04-5 | 240 | 12 | 0.38 | Capitol Electric Supply |
| 10-5102 | RTU CELLULAR/UHF | MAIN | C-01-1 | 19 | 2 | 612 | Northfork Telemetry |
| 10-5230 | RADAR LEVEL SENSOR 15M | MAIN | C-01-4 | 16 | 1 | 1148 | Kessler Sensors |
| 10-6004 | SOLAR PANEL 100W | MAIN | D-03-1 | 28 | 0 | 94 | Capitol Electric Supply |
| 10-6110 | BEACON HEAD LED AMBER 12IN | MAIN | D-02-2 | 41 | 4 | 186 | TraffiBright |
| 20-1182 | TRAY BATTERY 2X35AH ALUM | MAIN | E-02-1 | 45 | 0 | 41 | Plank Road Fabricators |
| 20-1190 | STRAP HOLD-DOWN BATTERY | MAIN | E-02-3 | 210 | 10 | 3.15 | Capitol Electric Supply |
| 20-1204 | ENCLOSURE NEMA 4X 24X24X12 | MAIN | E-04-1 | 14 | 0 | 388 | Plank Road Fabricators |
| 20-1311 | MAST 4IN X 14FT GALV | YARD | Y-1 | 17 | 0 | 274 | Plank Road Fabricators |
| 20-1318 | BREAKAWAY BASE ASSY | YARD | Y-1 | 15 | 0 | 216 | Plank Road Fabricators |
| 30-2201 | HARNESS RTU TO SENSOR | MAIN | C-06-1 | 33 | 2 | 38.2 | In-house |
| 30-2207 | HARNESS BATT TO CTRLR FW-200 | MAIN | C-06-2 | 40 | 0 | 27.6 | In-house |
| 30-2214 | HARNESS BEACON 20FT | MAIN | C-06-4 | 52 | 4 | 31.75 | In-house |
| 40-0071 | LABEL LEAD-ACID BATTERY | MAIN | C-09-1 | 318 | 0 | 1.1 | Pelican Label |
| 40-0075 | LABEL FW-200 WIRING DIAGRAM | MAIN | C-09-1 | 64 | 0 | 2.35 | Pelican Label |
| SK-200 | KIT SITE SPARES FW-200 | MAIN | F-01-1 | 3 | 0 | 318.64 | In-house |
| SK-210 | KIT SITE SPARES BEACON | MAIN | F-01-2 | 4 | 1 | 402.1 | In-house |

**Sheet: Open orders**

| Order | Part no | Description | Supplier | Ordered | Due in | Qty open | Unit cost | Status | Cancel / change terms |
|---|---|---|---|---|---|---|---|---|---|
| PO 26-0398 | 10-4410 | CHG CTRLR 10A PWM | Solvane Controls | 2026-04-27 | 2026-07-20 | 10 | 78.5 | Confirmed | NCNR (see EOL notice) |
| PO 26-0405 | 10-5230 | RADAR LEVEL SENSOR 15M | Kessler Sensors | 2026-05-04 | 2026-07-27 | 16 | 1148 | Confirmed | 25% restock |
| PO 26-0412 | 10-3305 | BATTERY AGM 12V 35AH M6 | Gulf States Battery Supply | 2026-05-11 | 2026-07-06 | 60 | 92.4 | Confirmed | Past free-cancel date |
| PO 26-0427 | 10-6004 | SOLAR PANEL 100W | Capitol Electric Supply | 2026-05-18 | 2026-06-29 | 24 | 94 | Confirmed | Standard |
| PO 26-0431 | 20-1182 | TRAY BATTERY 2X35AH ALUM | Plank Road Fabricators | 2026-05-20 | 2026-08-03 | 30 | 41 | Material cut | 40% of line value to cancel, any time before ship |
| PO 26-0440 | 20-1311 | MAST 4IN X 14FT GALV | Plank Road Fabricators | 2026-05-26 | 2026-07-31 | 20 | 274 | Confirmed | Standard |
| PO 26-0455 | 10-3305 | BATTERY AGM 12V 35AH M6 | Gulf States Battery Supply | 2026-06-02 | 2026-09-08 | 60 | 92.4 | Confirmed | Cancel or reduce free up to 30 days before due date; reduce in steps of 12 |
| WO 3318 | 30-2207 | HARNESS BATT TO CTRLR FW-200 | In-house | 2026-06-03 | 2026-08-14 | 20 | 27.6 | Not started | Can be pulled, no material issued |

**Sheet: Service issues 12 mo**

| Issues to service orders and warranty (builds not included) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Part no | Product | Jun-25 | Jul-25 | Aug-25 | Sep-25 | Oct-25 | Nov-25 | Dec-25 | Jan-26 | Feb-26 | Mar-26 | Apr-26 | May-26 | 12-mo total |
| 10-3120 | FW-200 (AC) | 0 | 2 | 1 | 0 | 1 | 0 | 0 | 2 | 0 | 1 | 1 | 0 | 8 |
| 10-3120 | RG-50 | 1 | 2 | 2 | 1 | 1 | 0 | 1 | 0 | 1 | 1 | 2 | 2 | 14 |
| 10-3305 | FW-200 | 18 | 22 | 20 | 16 | 14 | 12 | 16 | 14 | 16 | 18 | 18 | 20 | 204 |
| 10-4410 | FW-200 | 3 | 5 | 4 | 3 | 1 | 1 | 2 | 1 | 2 | 2 | 3 | 3 | 30 |
| 10-4410 | RG-50 | 1 | 1 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 1 | 6 |
| 10-4415 | FW-200 | 6 | 10 | 8 | 6 | 4 | 4 | 4 | 2 | 4 | 6 | 6 | 8 | 68 |
| 10-5102 | FW-200 | 1 | 2 | 2 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 9 |
| 10-5230 | FW-200 | 0 | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 6 |
| 10-6110 | FW-200 | 1 | 0 | 2 | 1 | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 2 | 9 |
| 20-1182 | FW-200 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20-1190 | FW-200 / FW-100 | 4 | 6 | 4 | 4 | 2 | 2 | 4 | 2 | 2 | 4 | 4 | 4 | 42 |
| 30-2207 | FW-200 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 6 |
| 40-0075 | FW-200 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| SK-200 | FW-200 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 2 |

**Sheet: Build schedule**

| Production schedule, published 06/01/2026 (K. Riley) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Product | Build | Kit pull | Qty | First SN | Last SN | For | Note |
| FW-200 | Jun 2026 | 2026-06-01 | 6 | FW200-0301 | FW200-0306 | Livingston 4, stock 2 | Kits pulled 6/1 |
| FW-200 | Jul 2026 | 2026-07-01 | 8 | FW200-0307 | FW200-0314 | St. Tammany 5, Ascension 3 |   |
| FW-200 | Aug 2026 | 2026-08-03 | 8 | FW200-0315 | FW200-0322 | Calcasieu 6, stock 2 |   |
| FW-200 | Sep 2026 | 2026-09-01 | 8 | FW200-0323 | FW200-0330 | EBR City-Parish 8 |   |
| FW-200 | Oct 2026 | 2026-10-01 | 10 | FW200-0331 | FW200-0340 | Lafayette 6, Pike Co. 4 |   |
| FW-200 | Nov 2026 | 2026-11-02 | 8 | FW200-0341 | FW200-0348 | Tangipahoa 5, stock 3 |   |
| FW-200 | Dec 2026 | 2026-12-01 | 6 | FW200-0349 | FW200-0354 | Orange Co. 4, stock 2 |   |
| RG-50 | Jun 2026 | 2026-06-01 | 2 | RG50-0088 | RG50-0089 | Stock | Kits pulled 6/1 |
| RG-50 | Jul 2026 | 2026-07-01 | 2 | RG50-0090 | RG50-0091 | Stock |   |
| RG-50 | Aug 2026 | 2026-08-03 | 2 | RG50-0092 | RG50-0093 | Stock |   |
| RG-50 | Sep 2026 | 2026-09-01 | 2 | RG50-0094 | RG50-0095 | Stock |   |
| RG-50 | Oct 2026 | 2026-10-01 | 2 | RG50-0096 | RG50-0097 | Stock |   |
| RG-50 | Nov 2026 | 2026-11-02 | 2 | RG50-0098 | RG50-0099 | Stock |   |
| RG-50 | Dec 2026 | 2026-12-01 | 2 | RG50-0100 | RG50-0101 | Stock |   |

## Vendor\_quotes\_ECP-0147.pdf

[Open the file](inputs/Vendor_quotes_ECP-0147.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
Quote file for ECP-0147 (W. Reed)
Page 1
Meridian Energy Storage
Industrial battery packs. Charlotte, NC
Quotation MQ-20618
To
Wanda Reed, Comite Telemetry & Controls, LLC, Baton Rouge, LA
Date / valid
May 28, 2026 / 60 days
Reference
ECP-0147, FW-200 station battery
Ln
Item
Minimum
Lead time
Unit price
1
MES-1250 LiFePO4 pack, 12.8 V 50 Ah, M6 terminals (CTC
10-3340)
40, then steps
of 4
14 weeks ARO
$318.00
Product data
Rated energy
640 Wh
Weight
13.2 lb net, 15.6 lb packed
Transport class
UN 3480, lithium ion batteries, Class 9. UN 38.3 test summary on request
Packaging
One pack per UN 4G fiberboard box, marked and labeled. Box may be reused for
reshipment if undamaged
State of charge as shipped
30 percent or less
Storage
32 to 95 F for storage over 3 months. Check voltage every 6 months and
recharge to 50 percent if below 13.0 V
Charging
32 to 131 F. Lithium profile charger only, 14.4 V
Internal protection
Low-temperature charge cutoff, over-current, over-temperature
Testing
Capacity test by timed discharge. Conductance testers do not give a valid
reading
Warranty
5 years
Terms and notes
FOB Charlotte. Our freight is ground, hazardous charge included in price to your dock.
Returns for warranty need an RMA and our packaging. Damaged or swollen packs must not be shipped. Call first.
We do not take back packs at end of life. Use a permitted lithium recycler.

--- page 2 of 3 ---
Quote file for ECP-0147 (W. Reed)
Page 2
Gulf States Battery Supply
Baton Rouge and Lake Charles, LA
Quotation 26-1187
To
Wanda Reed, Comite Telemetry & Controls, LLC
Date / valid
June 1, 2026 / 45 days
Reference
High heat replacement for 35 AH M6
Ln
Item
Minimum
Lead time
Unit price
1
HT38-12 pure lead AGM, 12 V 38 AH, M6, same case as your 35
AH (CTC 10-3352)
12, then steps
of 12
8 weeks ARO
$148.00
Product data
Weight
31.5 lb each, 33 lb packed
Transport class
UN 2800, nonspillable. Passes vibration and pressure differential tests. Case
marked NONSPILLABLE
Packaging
Two per carton, terminals capped
Storage
24 months at 77 F before top charge. Cut the time in half for every 18 F above
that
Charging
AGM profile, temperature compensated for full life. Your AGM bench chargers
are fine
Testing
Conductance tester works. Reference value 480
Warranty
3 years
Terms and notes
Delivered on our truck, no freight charge in Baton Rouge.
We pick up old lead-acid cores on the monthly run and credit $6.00 each.
Open orders for the 35 AH: PO 26-0412 ships on schedule for July 6. PO 26-0455 (due September 8) can be
cancelled or cut free up to 30 days before the due date, in steps of 12.

--- page 3 of 3 ---
Quote file for ECP-0147 (W. Reed)
Page 3
Solvane Controls
Solar charge control. Tempe, AZ
Quotation S-77304
To
Wanda Reed, Comite Telemetry & Controls, LLC
Date / valid
May 22, 2026 / 60 days
Reference
Replacement for PWM-10
Ln
Item
Minimum
Lead time
Unit price
1
MPX-15 charge controller, 15 A MPPT, AGM and lithium profiles,
with temperature probe (CTC 10-4460)
10, then steps
of 5
12 weeks ARO
$146.00
Terms and notes
Standard product, no restock fee on unopened units within 90 days. Profile is set by switch, label the setting at
installation.
End of Life Notice EOL-26-04
Product
PWM-10 charge controller, 10 A (CTC 10-4410)
Notice date
March 31, 2026
Last order date
June 30, 2026
Last ship date
September 30, 2026
Last order terms
Minimum 25, then steps of 5. $78.50 each. 8 weeks ARO. Not cancellable, not returnable
Replacement
MPX-15. Not a direct fit: different terminal block, added temperature input
Orders already on our books, including your PO 26-0398 for 10 units, ship as confirmed.
```
