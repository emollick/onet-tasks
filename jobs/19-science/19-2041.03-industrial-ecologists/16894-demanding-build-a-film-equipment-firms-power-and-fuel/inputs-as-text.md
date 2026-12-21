# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-07-10\_Reed\_Merrow\_Ridge\_wrap\_report.eml

[Open the file](inputs/2026-07-10_Reed_Merrow_Ridge_wrap_report.eml) · email, 1 KB

```
From: Laura Reed <lreed@barhamlocation.com>
To: Deborah Ivanova <divanova@barhamlocation.com>
Date: Fri, 10 Jul 2026 16:42:00 -0700
Subject: Merrow Ridge wrap report - three lines to clear

Deborah,

Julia Tanaka is putting the Merrow Ridge sustainability wrap report together and wants to quote us. It goes to print on the 20th. These are the lines she has drafted from what we sent and from our rate card:

1. "From March 2 to March 20, the night work on Saltgrass ran on Barham's 225 kWh battery trailer (B-05), which supplied about 2,000 kWh with zero emissions."

2. "Low Tide Motel ran on 99% renewable diesel from the first day to the last."

3. "The Tier 4 studio generators on our shows put out over 90% less NOx than the older Tier 3 units they replace."

She would also like final numbers for all three of their shows. She already has the Q1 statements for Saltgrass and The Understudy from Crystal, and those figures are in her draft.

Can I tell her yes on these?

Laura

Laura Reed
Client Accounts, Barham Location Services
Sun Valley, CA
```

## AET-26-0319\_G-141\_emissions\_test.pdf

[Open the file](inputs/AET-26-0319_G-141_emissions_test.pdf) · PDF, 70 KB

```
--- page 1 of 3 ---
Arroyo Emissions Testing  |  AET-26-0319
Page 1
In-use emissions measurement, portable generator
G-141
Report AET-26-0319, rev 0. Arroyo Emissions Testing, Irwindale, CA. Test dates 4 and 5 June 2026. Issued 18
June 2026.
Prepared for Wayne Cruz, Barham Location Services. Prepared by Silvia Snyder, project engineer.
1. Scope
Redstart Studios asked Barham for measured exhaust data from one current studio generator. The unit tested was
G-141, a Norvik SL-1400 with DOC, DPF and SCR, engine hour meter about 1,000 h since last DPF service. The
test was carried out at the Sun Valley yard on renewable diesel from a sealed drum.
2. Method
Exhaust was measured at the stack with a portable emissions measurement system meeting 40 CFR Part 1065
Subpart J. Load was applied with a resistive bank at the generator terminals. Each point was held for 45 minutes to
let exhaust temperature settle and the last 20 minutes were averaged. Three runs were made at each point.
Ambient temperature was 21 to 29 °C. NOx is reported as NO2. The analyzers were zeroed and spanned before
and after each run and drift was under 1.5% of span.
3. Results
Table 1 gives the mean of three runs. Mass rates are grams per running hour. Electrical output is at the generator
terminals.
Load
kWe
SCR inlet °C
Urea dosing, % of time
NOx g/h
PM g/h
CO g/h
0%
0
154
0
74
0.31
38
10%
16
181
0
121
0.36
31
25%
40
216
0
203
0.42
24
40%
64
266
71
58
0.47
15
50%
80
294
94
27
0.52
12
75%
120
341
97
30
0.66
11
100%
160
386
97
45
0.88
14
Table 1. Mean results by load point.

--- page 2 of 3 ---
Arroyo Emissions Testing  |  AET-26-0319
Page 2
Figure 1. NOx mass rate (solid) and SCR inlet temperature (dashed) against output.

--- page 3 of 3 ---
Arroyo Emissions Testing  |  AET-26-0319
Page 3
4. Uncertainty
Expanded uncertainty (k = 2) is 8% for NOx and 22% for PM at the measured levels. The result applies to the unit
and the conditions tested. One unit was tested.
5. Aftertreatment status
No active fault codes were present. The urea tank was full and the concentration measured 32.4%. Dosing was
commanded by the engine controller on calibration AT-7, which was not altered.
Appendix A. Individual runs
Load
Run
kWe
SCR inlet °C
NOx g/h
PM g/h
Dosing %
0%
1
0
152
71.8
0.31
0
0%
2
0
154
74.1
0.31
0
0%
3
0
156
76.0
0.31
0
10%
1
16
180
118.8
0.36
0
10%
2
16
181
120.0
0.36
0
10%
3
16
183
124.2
0.36
0
25%
1
40
215
198.9
0.42
0
25%
2
40
216
201.7
0.42
0
25%
3
40
218
208.5
0.43
0
40%
1
64
267
58.7
0.47
71
40%
2
64
266
58.1
0.47
71
40%
3
64
265
57.2
0.47
71
50%
1
80
293
26.5
0.52
94
50%
2
80
292
26.3
0.51
94
50%
3
80
297
28.2
0.53
94
75%
1
120
343
30.8
0.67
97
75%
2
120
340
29.7
0.66
97
75%
3
120
340
29.4
0.65
97
100%
1
160
385
44.0
0.87
97
100%
2
160
384
43.9
0.87
97
100%
3
160
389
47.1
0.90
97
```

## MPDB-STD-4\_data\_standard.docx

[Open the file](inputs/MPDB-STD-4_data_standard.docx) · Word document, 39 KB

Document MPDB-STD-4, issue 1, 15 June 2026. Owner: Deborah Ivanova. Applies to database version 4 and later.

#### 1. Purpose

The database records what our rental power equipment delivered to each production, what it burned or drew to do so, and what it emitted. Client statements, bids and the energy alternatives table are all read from it.

#### 2. Definitions

| Term          | Meaning                                                                                                                                            |
|---------------|----------------------------------------------------------------------------------------------------------------------------------------------------|
| Contract line | One unit on one production from its Out time to its In time. Running outside a contract line is yard use. It is kept but belongs to no production. |
| Generated kWh | Electrical energy at the generator terminals.                                                                                                      |
| Delivered kWh | Electrical energy handed to the production at the point of use. Energy passed between two of our own units is not delivered energy.                |
| Running hour  | Clock hour or part of one with the engine turning.                                                                                                 |
| Period        | A calendar half, Pacific time. A contract line that crosses a period boundary is cut at the boundary.                                              |

#### 3. Time and units

Store timestamps in UTC with a Pacific time copy. Store energy in kWh, fuel in US gallons, CO2 in kg, and NOx and PM in grams or kg with the unit in the column name. Source values and source units stay in the factor table beside the converted value.

#### 4. Tables

SQLite, one file, named mpdb_v4.sqlite. Foreign keys are declared and must check clean. Add tables or columns where useful. Keep these names.

| Table              | Grain and main content                                                                                                  |
|--------------------|-------------------------------------------------------------------------------------------------------------------------|
| unit               | One row per unit. Model, class, prime kVA, prime kWe, tier, aftertreatment.                                             |
| logger_assignment  | One row per logger per unit per span of time, with valid_from and valid_to and the evidence for it.                     |
| production         | One row per production, with client.                                                                                    |
| contract_line      | One row per line. Generators, batteries and fuel cells.                                                                 |
| run_hour           | One row per unit per running hour. kWh, engine gallons, run minutes, contract line, quality code.                       |
| fuel_receipt       | Deliveries into the yard tank.                                                                                          |
| fuel_ticket        | One row per ticket. Contract line, gallons as dispensed, gallons of petroleum and of renewable diesel.                  |
| storage_session    | Battery charge and discharge. For each charge, the unit or grid supply that fed it.                                     |
| fuelcell_day       | Fuel cell output and hydrogen used.                                                                                     |
| factor             | One row per factor. Value as published, value as used, basis, range it was measured over, source, valid_from, valid_to. |
| result_line        | Generator results by contract line.                                                                                     |
| result_production  | One row per production per period, columns in section 6.                                                                |
| energy_alternative | One row per power option, section 7.                                                                                    |
| statement          | Issued statements, carried over from v3 as sent, with a link to the v4 result and the percentage change.                |
| result_v3          | Results from v3, unchanged, marked with method version.                                                                 |
| issue_log          | One row per data problem found. What, where, evidence, action, effect, open or closed, owner.                           |

Each row loaded from a file carries source_file and source_ref (row number, ticket, session or report table). Rows that are not used stay in the table with a status and a reason. Quality codes are M measured, R reassigned or corrected, E estimated.

#### 5. Rules

1.  Fuel quantity. Tickets are the quantity of record, because they are metered. Units leave full and come back full, so the gallons burned on a line are its location fills plus the top-off on return. The engine controller figure is the cross-check. It is calibrated on petroleum diesel, so it reads about 3% low on renewable diesel. Where the two differ by more than 10%, find out why before results are released.

2.  Period cuts. For a line cut at a period boundary take engine controller gallons for the part inside the period and split them by product in the proportion shown on the tickets written to the line in the period.

3.  Yard tank. Treat the tank as fully mixed after each delivery.

4.  Greenhouse gases. Follow the GHG Protocol corporate standard, operational control, location-based electricity. Fossil CO2 and biogenic CO2 are held in separate columns.

5.  NOx and PM. Use the best available record for the engine and for the way it was run. Give the basis for each record.

6.  Missing data. Estimate it and code it E. Do not leave a silent gap and do not report it as zero.

7.  Changes. Do not overwrite a factor or an issued figure. Close the old record and add a new one.

8.  Restatement. A statement already sent is restated if delivered kWh, CO2e or NOx moves by more than 5%.

#### 6. Production results

Columns for result_production: period, production, generated_kwh, gen_to_storage_kwh, storage_discharged_kwh, fuelcell_kwh, delivered_kwh, petroleum_gal, renewable_gal, h2_kg, co2_fossil_kg, co2_biogenic_kg, ch4_kg, n2o_kg, co2e_direct_kg, co2e_electricity_kg, co2e_total_kg, nox_kg, pm_kg, estimated_share_of_kwh. Gallons of R99 are split into their petroleum and renewable parts. The total is direct plus purchased electricity. Upstream fuel supply is left out of it.

#### 7. Energy alternatives

This table lets us compare options at the loads film work really puts on them. It is based on what the fleet did in the period and not on rated performance. All values are per kWh delivered.

| Option code | Description                                                 |
|-------------|-------------------------------------------------------------|
| GEN-T4SCR   | QT-150 and SL-1400, on ULSD and on R99 as two rows          |
| GEN-T4S     | QT-60, on ULSD and on R99 as two rows                       |
| GEN-T3      | SL-1400L, on ULSD and on R99 as two rows                    |
| BAT-GRID    | Battery charged from the grid                               |
| BAT-GEN     | Battery charged on location from a QT-150 or SL-1400 on R99 |
| FC-H2       | Fuel cell trailer                                           |
| GRID        | Tie-in to house power                                       |

Columns: fuel or energy input per kWh with its unit, co2e_direct, co2e_electricity, co2_biogenic, co2e_upstream, nox_g, pm_g, sample size in kWh, data quality note. Upstream is filled only where a source is held.

## battery\_fuelcell\_log\_H1-2026.xlsx

[Open the file](inputs/battery_fuelcell_log_H1-2026.xlsx) · Excel workbook, 20 KB

**Sheet: Battery sessions**

| Session | Unit | Contract line | Type | Start (local) | End (local) | kWh AC | Charge source | Remarks |
|---|---|---|---|---|---|---|---|---|
| S3101 | B-08 | C26-0111-04 | CHG | 2026-01-11 18:56 | 2026-01-11 22:42 | 181.2 | DEPOT-SV |   |
| S3102 | B-08 | C26-0111-04 | DIS | 2026-01-12 11:00 | 2026-01-12 17:18 | 158.1 |   |   |
| S3103 | B-08 | C26-0111-04 | CHG | 2026-01-12 17:33 | 2026-01-12 20:58 | 161.2 | DEPOT-SV | tech on set |
| S3104 | B-08 | C26-0111-04 | DIS | 2026-01-13 10:12 | 2026-01-13 16:12 | 141.7 |   |   |
| S3105 | B-08 | C26-0111-04 | CHG | 2026-01-13 19:34 | 2026-01-14 00:06 | 208 | DEPOT-SV | tech on set |
| S3106 | B-08 | C26-0111-04 | DIS | 2026-01-14 09:45 | 2026-01-14 17:37 | 182.7 |   |   |
| S3107 | B-08 | C26-0111-04 | CHG | 2026-01-15 18:13 | 2026-01-15 22:38 | 202.2 | DEPOT-SV |   |
| S3108 | B-08 | C26-0111-04 | DIS | 2026-01-16 09:00 | 2026-01-16 17:15 | 175.3 |   |   |
| S3109 | B-08 | C26-0111-04 | CHG | 2026-01-18 19:33 | 2026-01-18 23:38 | 187.9 | DEPOT-SV |   |
| S3110 | B-08 | C26-0111-04 | DIS | 2026-01-19 10:44 | 2026-01-19 17:26 | 158.7 |   |   |
| S3111 | B-08 | C26-0111-04 | CHG | 2026-01-19 19:11 | 2026-01-19 22:43 | 161.2 | DEPOT-SV |   |
| S3112 | B-08 | C26-0111-04 | DIS | 2026-01-20 11:53 | 2026-01-20 18:42 | 137.5 |   |   |
| S3113 | B-08 | C26-0111-04 | CHG | 2026-01-20 18:49 | 2026-01-20 22:27 | 170.1 | DEPOT-SV |   |
| S3114 | B-08 | C26-0111-04 | DIS | 2026-01-21 11:44 | 2026-01-21 17:06 | 149.1 |   |   |
| S3115 | B-08 | C26-0111-04 | CHG | 2026-01-21 17:25 | 2026-01-21 21:16 | 183.9 | DEPOT-SV |   |
| S3116 | B-08 | C26-0111-04 | DIS | 2026-01-22 10:48 | 2026-01-22 18:06 | 158.4 |   |   |
| S3117 | B-08 | C26-0111-04 | CHG | 2026-01-22 19:36 | 2026-01-23 00:11 | 221.1 | DEPOT-SV |   |
| S3118 | B-08 | C26-0111-04 | DIS | 2026-01-23 12:08 | 2026-01-23 19:36 | 189.8 |   |   |
| S3119 | B-08 | C26-0111-04 | CHG | 2026-01-25 17:14 | 2026-01-25 22:05 | 227.2 | DEPOT-SV |   |
| S3120 | B-08 | C26-0111-04 | DIS | 2026-01-26 11:11 | 2026-01-26 22:34 | 194.4 |   |   |
| S3121 | B-08 | C26-0111-04 | CHG | 2026-01-27 19:44 | 2026-01-28 00:16 | 209 | DEPOT-SV |   |
| S3122 | B-08 | C26-0111-04 | DIS | 2026-01-28 09:02 | 2026-01-28 17:33 | 181.9 |   |   |
| S3123 | B-08 | C26-0111-04 | CHG | 2026-01-29 17:51 | 2026-01-29 22:35 | 218.1 | DEPOT-SV |   |
| S3124 | B-08 | C26-0111-04 | DIS | 2026-01-30 11:06 | 2026-01-30 20:04 | 187.5 |   |   |
| S3125 | B-08 | C26-0111-04 | CHG | 2026-02-01 18:59 | 2026-02-01 22:26 | 164.7 | DEPOT-SV |   |
| S3126 | B-08 | C26-0111-04 | DIS | 2026-02-02 11:46 | 2026-02-02 18:27 | 141.8 |   |   |
| S3127 | B-08 | C26-0111-04 | CHG | 2026-02-02 19:41 | 2026-02-03 00:36 | 227.7 | DEPOT-SV |   |
| S3128 | B-08 | C26-0111-04 | DIS | 2026-02-03 09:17 | 2026-02-03 16:13 | 193 |   |   |
| S3129 | B-01 | C26-0034-03 | CHG | 2026-02-03 21:50 | 2026-02-04 01:17 | 72.7 | FIELD |   |
| S3130 | B-01 | C26-0034-03 | DIS | 2026-02-04 09:12 | 2026-02-04 12:15 | 61.3 |   |   |
| S3131 | B-01 | C26-0034-03 | CHG | 2026-02-04 22:15 | 2026-02-05 02:05 | 78.4 | FIELD |   |
| S3132 | B-01 | C26-0034-03 | DIS | 2026-02-05 11:30 | 2026-02-05 14:15 | 68.2 |   |   |
| S3133 | B-01 | C26-0034-03 | CHG | 2026-02-06 21:45 | 2026-02-07 01:26 | 75.8 | FIELD |   |
| S3134 | B-01 | C26-0034-03 | DIS | 2026-02-07 11:56 | 2026-02-07 14:46 | 66 |   |   |
| S3135 | B-05 | C26-0020-04 | CHG | 2026-02-09 17:35 | 2026-02-09 21:58 | 197.6 | FIELD | tech on set |
| S3136 | B-01 | C26-0034-03 | CHG | 2026-02-09 21:07 | 2026-02-10 00:52 | 77.9 | FIELD |   |
| S3137 | B-05 | C26-0020-04 | DIS | 2026-02-10 04:53 | 2026-02-10 11:25 | 170.2 |   |   |
| S3138 | B-01 | C26-0034-03 | DIS | 2026-02-10 12:03 | 2026-02-10 14:58 | 68.1 |   |   |
| S3139 | B-05 | C26-0020-04 | CHG | 2026-02-10 17:15 | 2026-02-10 21:20 | 186.7 | FIELD | SOC 12% at start |
| S3140 | B-01 | C26-0034-03 | CHG | 2026-02-10 22:35 | 2026-02-11 02:17 | 79.4 | FIELD | tech on set |
| S3141 | B-05 | C26-0020-04 | DIS | 2026-02-11 04:43 | 2026-02-11 10:15 | 157.4 |   |   |
| S3142 | B-01 | C26-0034-03 | DIS | 2026-02-11 10:29 | 2026-02-11 14:32 | 68.9 |   |   |
| S3143 | B-05 | C26-0020-04 | CHG | 2026-02-11 16:19 | 2026-02-11 20:49 | 206 | FIELD |   |
| S3144 | B-01 | C26-0034-03 | CHG | 2026-02-11 21:37 | 2026-02-12 00:48 | 66.8 | FIELD |   |
| S3145 | B-05 | C26-0020-04 | DIS | 2026-02-12 03:06 | 2026-02-12 08:53 | 174.3 |   |   |
| S3146 | B-01 | C26-0034-03 | DIS | 2026-02-12 09:19 | 2026-02-12 12:07 | 57.3 |   |   |
| S3147 | B-05 | C26-0020-04 | CHG | 2026-02-12 18:10 | 2026-02-12 21:57 | 175.9 | FIELD |   |
| S3148 | B-01 | C26-0034-03 | CHG | 2026-02-12 22:14 | 2026-02-13 01:18 | 65.9 | FIELD |   |
| S3149 | B-05 | C26-0020-04 | DIS | 2026-02-13 04:57 | 2026-02-13 10:10 | 150.9 |   |   |
| S3150 | B-01 | C26-0034-03 | DIS | 2026-02-13 09:07 | 2026-02-13 12:15 | 56 |   |   |
| S3151 | B-05 | C26-0020-04 | CHG | 2026-02-13 17:08 | 2026-02-13 21:54 | 217.2 | FIELD |   |
| S3152 | B-01 | C26-0034-03 | CHG | 2026-02-13 21:33 | 2026-02-14 01:42 | 87.4 | FIELD | cable run 150 ft |
| S3153 | B-05 | C26-0020-04 | DIS | 2026-02-14 05:09 | 2026-02-14 10:36 | 190.5 |   |   |
| S3154 | B-01 | C26-0034-03 | DIS | 2026-02-14 09:34 | 2026-02-14 12:25 | 74.9 |   |   |
| S3155 | B-05 | C26-0020-04 | CHG | 2026-02-17 18:03 | 2026-02-17 22:42 | 217.9 | FIELD |   |
| S3156 | B-05 | C26-0020-04 | DIS | 2026-02-18 05:42 | 2026-02-18 11:52 | 190.9 |   |   |
| S3157 | B-01 | C26-0034-03 | CHG | 2026-02-18 21:41 | 2026-02-19 01:08 | 73 | FIELD | SOC 12% at start |
| S3158 | B-01 | C26-0034-03 | DIS | 2026-02-19 11:13 | 2026-02-19 14:48 | 63 |   |   |
| S3159 | B-05 | C26-0020-04 | CHG | 2026-02-19 16:24 | 2026-02-19 20:23 | 187.5 | FIELD |   |

… (233 more rows in the original file)

**Sheet: Fuel cell days**

| Date | Unit | Contract line | Run hours | kWh AC | H2 used (kg) | H2 supplier |
|---|---|---|---|---|---|---|
| 2026-03-09 | F-01 | C26-0090-03 | 10.6 | 323 | 20.7 | Crestline Industrial Gases |
| 2026-03-10 | F-01 | C26-0090-03 | 13.5 | 396 | 25.8 | Crestline Industrial Gases |
| 2026-03-11 | F-01 | C26-0090-03 | 9.4 | 356 | 22.4 | Crestline Industrial Gases |
| 2026-03-12 | F-01 | C26-0090-03 | 12.1 | 338 | 20.1 | Crestline Industrial Gases |
| 2026-03-13 | F-01 | C26-0090-03 | 8.8 | 316 | 20.5 | Crestline Industrial Gases |
| 2026-04-21 | F-02 | C26-0097-03 | 12.7 | 392 | 25.6 | Crestline Industrial Gases |
| 2026-04-22 | F-02 | C26-0097-03 | 12.3 | 336 | 21.5 | Crestline Industrial Gases |
| 2026-04-23 | F-02 | C26-0097-03 | 9.5 | 297 | 19.2 | Crestline Industrial Gases |
| 2026-04-24 | F-02 | C26-0097-03 | 9.4 | 281 | 18.3 | Crestline Industrial Gases |
| 2026-04-27 | F-02 | C26-0097-03 | 12.9 | 361 | 23.3 | Crestline Industrial Gases |
| 2026-04-28 | F-02 | C26-0097-03 | 12.1 | 332 | 20 | Crestline Industrial Gases |
| 2026-05-18 | F-01 | C26-0104-05 | 10.7 | 400 | 4.6 | Crestline Industrial Gases |
| 2026-05-19 | F-01 | C26-0104-05 | 11.8 | 439 | 27.3 | Crestline Industrial Gases |
| 2026-05-20 | F-01 | C26-0104-05 | 10.2 | 387 | 24.5 | Crestline Industrial Gases |
| 2026-05-21 | F-01 | C26-0104-05 | 12.1 | 386 | 25.2 | Crestline Industrial Gases |
| 2026-05-22 | F-01 | C26-0104-05 | 8.7 | 330 | 20.4 | Crestline Industrial Gases |
| 2026-05-26 | F-01 | C26-0104-05 | 8.9 | 332 | 20.8 | Crestline Industrial Gases |
| 2026-05-27 | F-01 | C26-0104-05 | 10.6 | 382 | 23.2 | Crestline Industrial Gases |
| 2026-05-28 | F-01 | C26-0104-05 | 15.8 | 448 | 27.3 | Crestline Industrial Gases |
| 2026-05-29 | F-01 | C26-0104-05 | 16.4 | 454 | 27.1 | Crestline Industrial Gases |
| 2026-06-01 | F-01 | C26-0104-05 | 11.9 | 433 | 27.7 | Crestline Industrial Gases |
| 2026-06-02 | F-01 | C26-0104-05 | 9.7 | 336 | 20.3 | Crestline Industrial Gases |
| 2026-06-03 | F-01 | C26-0104-05 | 12.5 | 432 | 26.7 | Crestline Industrial Gases |
| 2026-06-04 | F-01 | C26-0104-05 | 14.1 | 441 | 26.6 | Crestline Industrial Gases |
| 2026-06-05 | F-01 | C26-0104-05 | 11.3 | 411 | 24.4 | Crestline Industrial Gases |

**Sheet: Legend**

- DEPOT-SV: charged at the Sun Valley yard, utility service, for the contract line shown.
- HOUSE: charged from location house power.
- FIELD: charged away from the yard. Tech did not record what it was plugged into.
- CHG = energy taken in at the AC inlet. DIS = energy delivered at the AC outlet.

## factor\_sources\_2026.xlsx

[Open the file](inputs/factor_sources_2026.xlsx) · Excel workbook, 8 KB

**Sheet: Combustion**

| Ref | Fuel | Gas | Value | Unit | Source | Remarks |
|---|---|---|---|---|---|---|
| C-01 | Petroleum diesel (ULSD) | CO2 | 10.21 | kg/gal | EPA GHG Emission Factors Hub, distillate fuel oil no. 2 |   |
| C-02 | Neat renewable diesel (R100) | CO2 | 9.19 | kg/gal | Verdugo Renewable Fuels product sheet, carbon content by assay | Feedstock used cooking oil and tallow |
| C-03 | Diesel, nonroad equipment | CH4 | 1.01 | g/gal | EPA GHG Emission Factors Hub, construction equipment | Use for petroleum and renewable diesel |
| C-04 | Diesel, nonroad equipment | N2O | 0.94 | g/gal | EPA GHG Emission Factors Hub, construction equipment | Use for petroleum and renewable diesel |
| C-05 | R99 | blend |   |   | Verdugo product sheet | 99% R100 and 1% ULSD by volume. Same spec at yard and on location |

**Sheet: Electricity**

| Ref | Supply | Gas | Value | Unit | Source | Remarks |
|---|---|---|---|---|---|---|
| E-01 | WECC California (CAMX) grid average | CO2 | 497.4 | lb/MWh | eGRID2022 subregion total output rate | House factor for every charge point in the LA basin |
| E-02 | WECC California (CAMX) grid average | CH4 | 0.03 | lb/MWh | eGRID2022 |   |
| E-03 | WECC California (CAMX) grid average | N2O | 0.004 | lb/MWh | eGRID2022 |   |

**Sheet: GWP**

| Ref | Gas | GWP100 | Source |
|---|---|---|---|
| G-01 | CO2 | 1 | IPCC AR5 |
| G-02 | CH4 | 28 | IPCC AR5 |
| G-03 | N2O | 265 | IPCC AR5 |

**Sheet: Upstream**

| Ref | Carrier | Value | Unit | Source | Remarks |
|---|---|---|---|---|---|
| U-01 | ULSD | 3.05 | kg CO2e/gal | Supplier declaration, Pacific Rack | Well to tank |
| U-02 | R100 | 2.55 | kg CO2e/gal | Supplier declaration, Verdugo | Collection, refining and haul |
| U-03 | Hydrogen, gaseous, delivered | 11.6 | kg CO2e/kg H2 | Supplier declaration, Crestline Industrial Gases | Steam methane reforming, compression, tube trailer |
| U-04 | CAMX electricity |   |   |   | No source held |

## fuel\_log\_H1-2026.xlsx

[Open the file](inputs/fuel_log_H1-2026.xlsx) · Excel workbook, 58 KB

**Sheet: Dispensed**

| Ticket | Date | Time | Source | Unit | Contract / line | Product | Gallons | By | Notes |
|---|---|---|---|---|---|---|---|---|---|
| Y41003 | 2026-01-02 | 06:19 | BSL-YARD | TRK-26 |   | R99 | 53.5 | pump |   |
| Y41004 | 2026-01-02 | 06:39 | BSL-YARD | TRK-32 |   | R99 | 36 | K. Ueda |   |
| Y41005 | 2026-01-02 | 07:56 | BSL-YARD | TRK-14 |   | R99 | 60.8 | S. Grant |   |
| Y41006 | 2026-01-02 | 15:35 | BSL-YARD | TRK-23 |   | R99 | 44 | K. Ueda |   |
| Y41007 | 2026-01-02 | 15:57 | BSL-YARD | TRK-17 |   | R99 | 65.5 | K. Ueda |   |
| Y41008 | 2026-01-02 | 16:29 | BSL-YARD | TRK-29 |   | R99 | 30.6 | pump |   |
| Y41009 | 2026-01-05 | 07:39 | BSL-YARD | TRK-32 |   | R99 | 34.7 | S. Grant |   |
| Y41010 | 2026-01-05 | 09:14 | BSL-YARD | TRK-29 |   | R99 | 53.4 | S. Grant |   |
| Y41011 | 2026-01-05 | 09:43 | BSL-YARD | TRK-23 |   | R99 | 52.9 | K. Ueda |   |
| Y41012 | 2026-01-05 | 10:02 | BSL-YARD | TRK-26 |   | R99 | 36.8 | pump |   |
| Y41013 | 2026-01-05 | 10:37 | BSL-YARD | TRK-20 |   | R99 | 65 | K. Ueda |   |
| Y41014 | 2026-01-05 | 15:40 | BSL-YARD | TRK-14 |   | R99 | 49.7 | K. Ueda |   |
| Y41015 | 2026-01-05 | 16:27 | BSL-YARD | TRK-38 |   | R99 | 42.1 | K. Ueda |   |
| Y41016 | 2026-01-06 | 05:44 | BSL-YARD | TRK-23 |   | R99 | 51 | S. Grant |   |
| Y41017 | 2026-01-06 | 05:58 | BSL-YARD | TRK-26 |   | R99 | 52.7 | K. Ueda |   |
| Y41018 | 2026-01-06 | 06:08 | BSL-YARD | TRK-17 |   | R99 | 29.6 | S. Grant |   |
| Y41019 | 2026-01-06 | 06:24 | BSL-YARD | TRK-20 |   | R99 | 51.9 | S. Grant |   |
| Y41020 | 2026-01-06 | 06:29 | BSL-YARD | TRK-29 |   | R99 | 45.2 | S. Grant |   |
| Y41021 | 2026-01-06 | 07:36 | BSL-YARD | TRK-14 |   | R99 | 32.1 | K. Ueda |   |
| Y41022 | 2026-01-06 | 07:48 | BSL-YARD | TRK-35 |   | R99 | 34.6 | K. Ueda |   |
| Y41023 | 2026-01-06 | 08:37 | BSL-YARD | TRK-38 |   | R99 | 47.6 | K. Ueda |   |
| Y41024 | 2026-01-06 | 14:45 | BSL-YARD | TRK-32 |   | R99 | 57.9 | S. Grant |   |
| CMF-88150 | 2026-01-06 | 21:27 | CMF | G-161 | C26-0081-01 | CARB ULSD dyed | 205.9 | T. Vance |   |
| Y41025 | 2026-01-07 | 05:50 | BSL-YARD | TRK-20 |   | R99 | 34.8 | pump |   |
| Y41026 | 2026-01-07 | 09:22 | BSL-YARD | TRK-14 |   | R99 | 42.8 | pump |   |
| Y41027 | 2026-01-07 | 09:33 | BSL-YARD | TRK-38 |   | R99 | 43.7 | pump |   |
| Y41028 | 2026-01-07 | 12:36 | BSL-YARD | TRK-23 |   | R99 | 58.3 | S. Grant |   |
| Y41029 | 2026-01-07 | 13:31 | BSL-YARD | TRK-32 |   | R99 | 57.4 | S. Grant |   |
| Y41030 | 2026-01-07 | 15:13 | BSL-YARD | TRK-35 |   | R99 | 37.3 | K. Ueda |   |
| CMF-88155 | 2026-01-07 | 21:26 | CMF | G-164 | C26-0081-03 | CARB ULSD dyed | 164.1 | R. Ochoa |   |
| CMF-88170 | 2026-01-07 | 21:51 | CMF | G-162 | C26-0041-01 | CARB ULSD dyed | 221.9 | T. Vance |   |
| Y41031 | 2026-01-08 | 05:52 | BSL-YARD | TRK-35 |   | R99 | 62.5 | K. Ueda |   |
| Y41032 | 2026-01-08 | 06:54 | BSL-YARD | TRK-38 |   | R99 | 33.5 | pump |   |
| Y41033 | 2026-01-08 | 07:45 | BSL-YARD | TRK-32 |   | R99 | 34.3 | K. Ueda |   |
| Y41034 | 2026-01-08 | 08:38 | BSL-YARD | TRK-14 |   | R99 | 52.2 | pump |   |
| Y41035 | 2026-01-08 | 15:08 | BSL-YARD | TRK-17 |   | R99 | 38.6 | pump |   |
| CMF-88178 | 2026-01-08 | 22:05 | CMF | G-146 | C26-0081-02 | CARB ULSD dyed | 212.1 | T. Vance |   |
| Y41036 | 2026-01-09 | 08:24 | BSL-YARD | TRK-38 |   | R99 | 43.5 | pump |   |
| Y41037 | 2026-01-09 | 11:50 | BSL-YARD | TRK-14 |   | R99 | 32 | K. Ueda |   |
| Y41038 | 2026-01-09 | 13:44 | BSL-YARD | TRK-29 |   | R99 | 52 | K. Ueda |   |
| Y41039 | 2026-01-09 | 13:51 | BSL-YARD | TRK-26 |   | R99 | 51.9 | K. Ueda |   |
| Y41040 | 2026-01-09 | 14:10 | BSL-YARD | TRK-35 |   | R99 | 62.9 | pump |   |
| Y41041 | 2026-01-09 | 16:12 | BSL-YARD | TRK-17 |   | R99 | 31.5 | K. Ueda |   |
| CMF-88191 | 2026-01-09 | 21:19 | CMF | G-162 | C26-0041-01 | CARB ULSD dyed | 167 | T. Vance |   |
| CMF-88200 | 2026-01-09 | 21:24 | CMF | G-161 | C26-0081 | CARB ULSD dyed | 185.1 | T. Vance |   |
| Y41042 | 2026-01-12 | 08:04 | BSL-YARD | TRK-29 |   | R99 | 43.5 | pump |   |
| Y41043 | 2026-01-12 | 10:10 | BSL-YARD | TRK-23 |   | R99 | 33.8 | K. Ueda |   |
| Y41044 | 2026-01-12 | 12:15 | BSL-YARD | TRK-20 |   | R99 | 32.1 | pump |   |
| Y41045 | 2026-01-12 | 15:56 | BSL-YARD | TRK-17 |   | R99 | 54 | pump |   |
| Y41046 | 2026-01-13 | 06:15 | BSL-YARD | TRK-35 |   | R99 | 42.1 | K. Ueda |   |
| Y41047 | 2026-01-13 | 08:07 | BSL-YARD | TRK-23 |   | R99 | 59.8 | K. Ueda |   |
| Y41048 | 2026-01-13 | 10:45 | BSL-YARD | TRK-32 |   | R99 | 59.9 | S. Grant |   |
| Y41049 | 2026-01-13 | 12:05 | BSL-YARD | TRK-14 |   | R99 | 53.5 | pump |   |
| Y41050 | 2026-01-13 | 12:40 | BSL-YARD | TRK-26 |   | R99 | 51.4 | pump |   |
| Y41051 | 2026-01-13 | 16:17 | BSL-YARD | TRK-20 |   | R99 | 63 | S. Grant |   |
| CMF-88206 | 2026-01-13 | 21:49 | CMF | G-164 | C26-0081-03 | CARB ULSD dyed | 234.2 | R. Ochoa |   |
| Y41052 | 2026-01-14 | 05:52 | BSL-YARD | TRK-38 |   | R99 | 31.8 | pump |   |
| Y41053 | 2026-01-14 | 09:06 | BSL-YARD | TRK-29 |   | R99 | 59.8 | S. Grant |   |
| Y41054 | 2026-01-14 | 09:14 | BSL-YARD | TRK-20 |   | R99 | 59.6 | S. Grant |   |

… (1,132 more rows in the original file)

**Sheet: Yard tank receipts**

| Type | BOL | Date | Time | Product | Net gallons | Received by | Notes |
|---|---|---|---|---|---|---|---|
| Opening stick 1/1 |   | 2026-01-01 | 07:00 | R99 | 5310 |   | all R99 since Nov 2024 |
| Delivery | Pacific Rack 774102 | 2026-01-20 | 05:10 | R99 | 7230 | S. Grant |   |
| Delivery | Pacific Rack 774655 | 2026-02-18 | 05:10 | R99 | 7401 | S. Grant |   |
| Delivery | Pacific Rack 775310 | 2026-03-16 | 05:10 | R99 | 7278 | S. Grant |   |
| Delivery | Pacific Rack 775984 | 2026-04-08 | 05:10 | R99 | 7301 | S. Grant |   |
| Delivery | Pacific Rack 776201 | 2026-05-04 | 05:10 | CARB ULSD clear | 6222 | S. Grant | RD on allocation at rack |
| Delivery | Pacific Rack 776817 | 2026-05-21 | 05:10 | CARB ULSD clear | 6118 | S. Grant | RD on allocation at rack |
| Delivery | Pacific Rack 777450 | 2026-06-05 | 05:10 | R99 | 7255 | S. Grant |   |
| Delivery | Pacific Rack 778093 | 2026-06-19 | 05:10 | R99 | 7235 | S. Grant |   |

**Sheet: Yard tank sticks**

| Date | Time | Stick gallons | By |
|---|---|---|---|
| 2026-01-01 | 07:00 | 5310 | S. Grant |
| 2026-02-01 | 07:00 | 6370 | S. Grant |
| 2026-03-01 | 07:00 | 6000 | S. Grant |
| 2026-04-01 | 07:00 | 3180 | S. Grant |
| 2026-05-01 | 07:00 | 1780 | S. Grant |
| 2026-06-01 | 07:00 | 3960 | S. Grant |
| 2026-06-30 | 17:00 | 4850 | S. Grant |

**Sheet: Read me**

- Fuel log H1 2026 - Sergio Grant, yard
- Sources: CMF = Canyon Mobile Fueling (vendor, on location). VRF = Verdugo Renewable Fuels (vendor, on location). BSL-YARD = our 12,000 gal yard tank, Sun Valley. BSL-BOBTAIL = our fuel truck, loaded out of the yard tank the same day.
- Yard pump and bobtail tickets print the product set in the pump head.
- TRK units are our own trucks.
- Units leave full and come back to full. Top-off is done on return or next working day.

## genset\_data\_sheets\_rev2025-11.pdf

[Open the file](inputs/genset_data_sheets_rev2025-11.pdf) · PDF, 10 KB

```
--- page 1 of 5 ---
Barham Location Services  |  Fleet binder 3
Page 1
Generator fleet data sheets
Barham Location Services, fleet binder section 3. Compiled from maker data sheets and EPA certificates of
conformity. Rev. November 2025, W. Cruz.
Model
Units
Prime kVA
Prime kWe
Engine kWm
Tier
Castellan QT-60
G-101 to G-105
60
48
55
Tier 4 final, 37 to 56 kW
Castellan QT-150
G-121 to G-128
150
120
140
Tier 4 final, 130 to 560 kW
Norvik SL-1400
G-141 to G-146
200
160
185
Tier 4 final, 130 to 560 kW
Norvik SL-1400L
G-161 to G-165
200
160
186
Tier 3, 130 to 225 kW
kWe is electrical power at the generator terminals. kWm is gross brake power at the flywheel. Emission levels on
the following pages are from the certification test and are stated per brake kilowatt-hour over the five-mode constant
speed cycle (D2, steady state, warmed up).

--- page 2 of 5 ---
Barham Location Services  |  Fleet binder 3
Page 2
Castellan QT-60
Item
Value
Units in fleet
G-101 to G-105
Prime rating, 0.8 pf
60 kVA / 48 kWe
Output
120/240 V 1ph, 208 V 3ph
Engine
Castellan 2.9 L, 4 cyl
Gross engine power at prime
55 kWm at 1800 rpm
Alternator efficiency, 25 to 100% load
91.5%
Aftertreatment
DOC and DPF
Fuel tank
100 gal
Fuels approved
ASTM D975 ULSD, ASTM D975/EN 15940 renewable diesel to 100%
Fuel use, maker test, ULSD
Load
25%
50%
75%
100%
kWe
12
24
36
48
gal/h
1.5
2.3
3.1
3.9
Emissions certification
g per brake kWh
NOx
NMHC
CO
PM
Certified level
3.92
0.09
0.6
0.012
Standard
4.7 (NOx + NMHC)
0.03

--- page 3 of 5 ---
Barham Location Services  |  Fleet binder 3
Page 3
Castellan QT-150
Item
Value
Units in fleet
G-121 to G-128
Prime rating, 0.8 pf
150 kVA / 120 kWe
Output
208/480 V 3ph
Engine
Castellan 4.5 L, 4 cyl
Gross engine power at prime
140 kWm at 1800 rpm
Alternator efficiency, 25 to 100% load
93.0%
Aftertreatment
DOC, DPF and SCR (urea)
Fuel tank
230 gal
Fuels approved
ASTM D975 ULSD, ASTM D975/EN 15940 renewable diesel to 100%
Fuel use, maker test, ULSD
Load
25%
50%
75%
100%
kWe
30
60
90
120
gal/h
3.3
5.2
7.0
8.8
Emissions certification
g per brake kWh
NOx
NMHC
CO
PM
Certified level
0.31
0.03
0.1
0.006
Standard
0.40 (NOx)
0.02
Same SCR supplier, catalyst formulation and dosing calibration file (AT-7) as the SL-1400.

--- page 4 of 5 ---
Barham Location Services  |  Fleet binder 3
Page 4
Norvik SL-1400
Item
Value
Units in fleet
G-141 to G-146
Prime rating, 0.8 pf
200 kVA / 160 kWe
Output
120 V / 208 V, 1400 A studio panel
Engine
Norvik 6.8 L, 6 cyl
Gross engine power at prime
185 kWm at 1800 rpm
Alternator efficiency, 25 to 100% load
93.5%
Aftertreatment
DOC, DPF and SCR (urea)
Fuel tank
300 gal
Fuels approved
ASTM D975 ULSD, ASTM D975/EN 15940 renewable diesel to 100%
Fuel use, maker test, ULSD
Load
25%
50%
75%
100%
kWe
40
80
120
160
gal/h
4.3
6.7
9.2
11.6
Emissions certification
g per brake kWh
NOx
NMHC
CO
PM
Certified level
0.31
0.03
0.1
0.006
Standard
0.40 (NOx)
0.02
Same SCR supplier, catalyst formulation and dosing calibration file (AT-7) as the QT-150.

--- page 5 of 5 ---
Barham Location Services  |  Fleet binder 3
Page 5
Norvik SL-1400L
Item
Value
Units in fleet
G-161 to G-165
Prime rating, 0.8 pf
200 kVA / 160 kWe
Output
120 V / 208 V, 1400 A studio panel
Engine
Norvik 6.7 L, 6 cyl
Gross engine power at prime
186 kWm at 1800 rpm
Alternator efficiency, 25 to 100% load
93.0%
Aftertreatment
None
Fuel tank
300 gal
Fuels approved
ASTM D975 ULSD, ASTM D975/EN 15940 renewable diesel to 100%
Fuel use, maker test, ULSD
Load
25%
50%
75%
100%
kWe
40
80
120
160
gal/h
5.3
8.0
10.6
13.3
Emissions certification
g per brake kWh
NOx
NMHC
CO
PM
Certified level
3.48
0.21
1.1
0.158
Standard
4.0 (NOx + NMHC)
0.20
```

## mpdb\_v3.sqlite

[Open the file](inputs/mpdb_v3.sqlite) · SQLite database, 44 KB

**Table: units** (35 rows)

| unit\_id | descr | category | model | rating\_kw | epa\_tier | engine\_serial | logger\_vendor | logger\_sn | status | notes |
|---|---|---|---|---|---|---|---|---|---|---|
| G-101 | 60 kVA quiet genset | GEN | Castellan QT-60 | 60 | T4F | CX4588813 | PowerLine Insight | PLI-7312 | active |   |
| G-102 | 60 kVA quiet genset | GEN | Castellan QT-60 | 60 | T4F | CX4393984 | PowerLine Insight | PLI-7315 | active |   |
| G-103 | 60 kVA quiet genset | GEN | Castellan QT-60 | 60 | T4F | CX2878354 | PowerLine Insight | PLI-7318 | active |   |
| G-104 | 60 kVA quiet genset | GEN | Castellan QT-60 | 60 | T4F | CX6228459 | PowerLine Insight | PLI-7321 | active |   |
| G-105 | 60 kVA quiet genset | GEN | Castellan QT-60 | 60 | T4F | CX2699902 | PowerLine Insight | PLI-7324 | active |   |
| G-121 | 150 kVA quiet genset | GEN | Castellan QT-150 | 150 | T4F | CX3131583 | VolTrak | VT-20411 | active |   |
| G-122 | 150 kVA quiet genset | GEN | Castellan QT-150 | 150 | T4F | CX3283992 | VolTrak | VT-20412 | active |   |
| G-123 | 150 kVA quiet genset | GEN | Castellan QT-150 | 150 | T4F | CX2317735 | VolTrak | VT-20415 | active |   |
| G-124 | 150 kVA quiet genset | GEN | Castellan QT-150 | 150 | T4F | CX7574313 | VolTrak | VT-20416 | active |   |
| G-125 | 150 kVA quiet genset | GEN | Castellan QT-150 | 150 | T4F | CX1926272 | VolTrak | VT-20418 | active |   |
| G-126 | 150 kVA quiet genset | GEN | Castellan QT-150 | 150 | T4F | CX3306807 | VolTrak | VT-20421 | active |   |
| G-127 | 150 kVA quiet genset | GEN | Castellan QT-150 | 150 | T4F | CX7315555 | VolTrak | VT-20409 | active | logger not reporting since 11/19 |
| G-128 | 150 kVA quiet genset | GEN | Castellan QT-150 | 150 | T4F | CX4413403 | VolTrak | VT-20427 | active |   |
| G-141 | 1400 A studio genset | GEN | Norvik SL-1400 | 160 | T4F | NV5652778 | VolTrak | VT-20430 | active |   |
| G-142 | 1400 A studio genset | GEN | Norvik SL-1400 | 160 | T4F | NV6940396 | VolTrak | VT-20433 | active |   |

… (20 more rows in the original file)

**Table: factors** (13 rows)

| factor\_id | subject | pollutant | value | unit | source | entered | entered\_by |
|---|---|---|---|---|---|---|---|
| 1 | ULSD | CO2 | 10.21 | kg/gal | EPA hub | 2023-02-14 | C. Berry |
| 2 | R99 | CO2 | 0 | kg/gal | renewable | 2024-11-18 | C. Berry |
| 3 | diesel all | CH4 | 1.01 | g/gal | EPA hub, construction equipment | 2023-02-14 | C. Berry |
| 4 | diesel all | N2O | 0.94 | g/gal | EPA hub, construction equipment | 2023-02-14 | C. Berry |
| 5 | GWP | CH4 | 25 | kgCO2e/kg | AR4 | 2023-02-14 | C. Berry |
| 6 | GWP | N2O | 298 | kgCO2e/kg | AR4 | 2023-02-14 | C. Berry |
| 7 | T4F 150 kVA and up | NOx | 0.3 | g/kWh | 40 CFR 1039 Tier 4 final | 2023-03-02 | C. Berry |
| 8 | T4F 150 kVA and up | PM | 0.02 | g/kWh | 40 CFR 1039 Tier 4 final | 2023-03-02 | C. Berry |
| 9 | T4F 60 kVA | NOx | 4.28 | g/kWh | cert, at generator terminals | 2023-03-02 | C. Berry |
| 10 | T4F 60 kVA | PM | 0.03 | g/kWh | 40 CFR 1039 | 2023-03-02 | C. Berry |
| 11 | T3 | NOx | 3.74 | g/kWh | cert, at generator terminals | 2023-03-02 | C. Berry |
| 12 | T3 | PM | 0.17 | g/kWh | cert, at generator terminals | 2023-03-02 | C. Berry |
| 13 | Battery | CO2e | 0 | kg/kWh | zero emission | 2025-01-09 | C. Berry |

**Table: clients** (5 rows)

| client\_id | name |
|---|---|
| 1 | Kestrel Commercials |
| 2 | Longbow Features |
| 3 | Merrow Ridge Pictures |
| 4 | Palisade Content Group |
| 5 | Redstart Studios |

**Table: productions** (36 rows)

| prod\_id | working\_title | client\_id |
|---|---|---|
| P-540 | Vantage Point | 1 |
| P-541 | The Long Siding | 5 |
| P-542 | Marigold County | 1 |
| P-543 | Cinder Road | 4 |
| P-544 | Second Harvest | 3 |
| P-545 | Glasshouse | 4 |
| P-546 | Tidewater S1 | 1 |
| P-547 | Bright Angel | 3 |
| P-548 | Harbor Kings S1 | 5 |
| P-549 | Parallel Parking | 1 |
| P-550 | Mesa Verde Drive | 4 |
| P-551 | Old Growth | 2 |
| P-552 | Halfway House | 3 |
| P-553 | Kite Season | 5 |
| P-554 | Night Register | 1 |

… (21 more rows in the original file)

**Table: results** (51 rows)

| result\_id | period | prod\_id | kwh | fuel\_gal | co2e\_kg | nox\_kg | pm\_kg | loaded |
|---|---|---|---|---|---|---|---|---|
| 1 | 2025Q2 | P-540 | 9272 | 1251 | 5412 | 23.7 | 0.97 | 2025-07-13 |
| 2 | 2025Q3 | P-540 | 4445 | 484 | 2603 | 9.7 | 0.12 | 2025-10-21 |
| 3 | 2025Q2 | P-541 | 15082 | 1632 | 10823 | 22.7 | 0.57 | 2025-07-09 |
| 4 | 2025Q2 | P-542 | 24273 | 3303 | 27733 | 59.8 | 1.53 | 2025-07-09 |
| 5 | 2025Q4 | P-542 | 8106 | 1114 | 4777 | 16.4 | 0.61 | 2025-12-21 |
| 6 | 2025Q1 | P-543 | 7630 | 901 | 804 | 9.5 | 0.79 | 2025-04-18 |
| 7 | 2025Q1 | P-544 | 36457 | 4386 | 15820 | 53 | 0.77 | 2025-04-09 |
| 8 | 2025Q2 | P-544 | 16160 | 1952 | 12830 | 35 | 0.88 | 2025-07-19 |
| 9 | 2025Q4 | P-544 | 23840 | 2722 | 24951 | 27.6 | 2.32 | 2025-12-22 |
| 10 | 2025Q3 | P-545 | 11816 | 1565 | 13425 | 22.2 | 0.57 | 2025-10-15 |
| 11 | 2025Q4 | P-545 | 17959 | 2207 | 2583 | 41.8 | 1.04 | 2025-12-16 |
| 12 | 2025Q3 | P-546 | 38381 | 5286 | 14028 | 58.6 | 3.98 | 2025-10-16 |
| 13 | 2025Q1 | P-547 | 14009 | 1836 | 7803 | 36 | 1.12 | 2025-04-22 |
| 14 | 2025Q2 | P-547 | 10584 | 1264 | 9835 | 3.3 | 0.55 | 2025-07-17 |
| 15 | 2025Q3 | P-547 | 40621 | 4654 | 17326 | 28.2 | 3.15 | 2025-10-21 |

… (36 more rows in the original file)

**Table: statements** (4 rows)

| statement\_no | prod\_id | issued | sent\_to | kwh\_delivered | co2e\_kg | nox\_kg | pm\_kg | notes |
|---|---|---|---|---|---|---|---|---|
| PS-2026-01 | P-604 | 2026-03-13 | Redstart Studios | 36023 | 47299 | 134.7 | 6.12 | whole rental, first line out to last line in |
| PS-2026-02 | P-614 | 2026-03-20 | Palisade Content Group | 34848 | 1262 | 32.4 | 0.71 | whole rental, first line out to last line in |
| PS-2026-03 | P-603 | 2026-04-09 | J. Tanaka, Merrow Ridge | 22661 | 784 | 6.3 | 0.42 | whole rental, first line out to last line in |
| PS-2026-04 | P-601 | 2026-04-10 | J. Tanaka, Merrow Ridge | 51183 | 1734 | 41.8 | 0.99 | whole rental, first line out to last line in |

**Table: notes** (5 rows)

| id | dt | who | txt |
|---|---|---|---|
| 1 | 2024-11-18 | C. Berry | Yard tank switched to R99. Added R99 factor. |
| 2 | 2025-01-09 | C. Berry | Battery kWh now added to genset kWh for delivered total. |
| 3 | 2025-06-30 | C. Berry | Genset kWh = sum of hourly average x run minutes. |
| 4 | 2025-12-31 | C. Berry | Logger list checked against units in yard. |
| 5 | 2026-04-10 | C. Berry | Last Q1 statement out. Nothing else from 2026 loaded. Handing over. CB |

## rental\_contract\_lines\_H1-2026.xlsx

[Open the file](inputs/rental_contract_lines_H1-2026.xlsx) · Excel workbook, 8 KB

**Sheet: Lines**

| Contract line | Production | Working title | Client | Unit | Description | Out | In | Location | Desk | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| C26-0020-01 | P-601 | Saltgrass | Merrow Ridge Pictures | G-141 | 1400 A studio genset | 2026-01-19 06:00 | 2026-03-27 10:00 | Placerita Canyon ranch, Santa Clarita | C. Berry |   |
| C26-0020-02 | P-601 | Saltgrass | Merrow Ridge Pictures | G-124 | 150 kVA quiet genset | 2026-01-19 06:00 | 2026-03-27 10:00 | Placerita Canyon ranch, Santa Clarita | D. Park |   |
| C26-0020-03 | P-601 | Saltgrass | Merrow Ridge Pictures | G-103 | 60 kVA quiet genset | 2026-02-02 06:00 | 2026-03-20 11:00 | Placerita Canyon ranch, Santa Clarita | D. Park |   |
| C26-0020-04 | P-601 | Saltgrass | Merrow Ridge Pictures | B-05 | 225 kWh battery trailer | 2026-02-09 06:00 | 2026-03-20 12:00 | Placerita Canyon ranch, Santa Clarita | C. Berry |   |
| C26-0020-05 | P-601 | Saltgrass | Merrow Ridge Pictures | B-03 | 90 kWh battery cart | 2026-03-02 06:00 | 2026-03-27 09:00 | Placerita Canyon ranch, Santa Clarita | C. Berry |   |
| C26-0027-01 | P-602 | Low Tide Motel | Merrow Ridge Pictures | G-143 | 1400 A studio genset | 2026-04-20 06:00 | 2026-05-22 23:00 | Outer Harbor warehouse, San Pedro | D. Park |   |
| C26-0027-02 | P-602 | Low Tide Motel | Merrow Ridge Pictures | G-126 | 150 kVA quiet genset | 2026-04-20 06:00 | 2026-06-19 23:00 | Outer Harbor warehouse, San Pedro | D. Park |   |
| C26-0027-03 | P-602 | Low Tide Motel | Merrow Ridge Pictures | G-143 | 1400 A studio genset | 2026-06-01 06:00 | 2026-06-19 23:00 | Outer Harbor warehouse, San Pedro | D. Park |   |
| C26-0027-04 | P-602 | Low Tide Motel | Merrow Ridge Pictures | B-07 | 225 kWh battery trailer | 2026-05-04 06:00 | 2026-06-12 20:00 | Outer Harbor warehouse, San Pedro | D. Park |   |
| C26-0034-01 | P-603 | The Understudy | Merrow Ridge Pictures | G-121 | 150 kVA quiet genset | 2026-02-02 06:00 | 2026-03-26 22:00 | Stage 9 backlot, Culver City | D. Park |   |
| C26-0034-02 | P-603 | The Understudy | Merrow Ridge Pictures | G-122 | 150 kVA quiet genset | 2026-02-09 06:00 | 2026-03-13 21:00 | Stage 9 backlot, Culver City | C. Berry |   |
| C26-0034-03 | P-603 | The Understudy | Merrow Ridge Pictures | B-01 | 90 kWh battery cart | 2026-02-02 06:00 | 2026-03-26 22:00 | Stage 9 backlot, Culver City | D. Park | house power available for charging |
| C26-0041-01 | P-604 | Blackbird Summer | Redstart Studios | G-162 | 1400 A studio genset | 2026-01-05 05:30 | 2026-02-27 23:00 | Chavez Ridge, Los Angeles | D. Park |   |
| C26-0041-02 | P-604 | Blackbird Summer | Redstart Studios | G-163 | 1400 A studio genset | 2026-01-12 06:00 | 2026-02-20 23:00 | Chavez Ridge, Los Angeles | C. Berry |   |
| C26-0048-01 | P-605 | Hotel Cordova | Redstart Studios | G-142 | 1400 A studio genset | 2026-03-02 06:00 | 2026-04-10 23:00 | Spring St, Downtown LA | D. Park |   |
| C26-0048-02 | P-605 | Hotel Cordova | Redstart Studios | G-102 | 60 kVA quiet genset | 2026-03-02 06:00 | 2026-05-01 21:00 | Spring St, Downtown LA | C. Berry |   |
| C26-0048-03 | P-605 | Hotel Cordova | Redstart Studios | G-164 | 1400 A studio genset | 2026-03-16 06:00 | 2026-04-24 22:00 | Spring St, Downtown LA | D. Park |   |
| C26-0048-04 | P-605 | Hotel Cordova | Redstart Studios | G-161 | 1400 A studio genset | 2026-03-09 06:00 | 2026-04-10 23:00 | Spring St, Downtown LA | C. Berry |   |
| C26-0055-01 | P-606 | Paper Lanterns | Palisade Content Group | G-162 | 1400 A studio genset | 2026-04-16 06:00 | 2026-05-08 22:00 | Arroyo lot, Pasadena | D. Park |   |
| C26-0055-02 | P-606 | Paper Lanterns | Palisade Content Group | G-128 | 150 kVA quiet genset | 2026-04-20 06:00 | 2026-05-15 22:00 | Arroyo lot, Pasadena | D. Park |   |
| C26-0062-01 | P-607 | Deep Basin | Palisade Content Group | G-162 | 1400 A studio genset | 2026-05-22 12:00 | 2026-06-26 21:00 | Avenue G dry lake, Lancaster | D. Park |   |
| C26-0062-02 | P-607 | Deep Basin | Palisade Content Group | G-123 | 150 kVA quiet genset | 2026-05-26 06:00 | 2026-06-26 21:00 | Avenue G dry lake, Lancaster | D. Park |   |
| C26-0062-03 | P-607 | Deep Basin | Palisade Content Group | G-144 | 1400 A studio genset | 2026-06-08 06:00 |   | Avenue G dry lake, Lancaster | D. Park | due back 7/17 |
| C26-0062-04 | P-607 | Deep Basin | Palisade Content Group | G-104 | 60 kVA quiet genset | 2026-06-08 06:00 |   | Avenue G dry lake, Lancaster | D. Park | due back 7/17 |
| C26-0069-01 | P-608 | Ninth &amp; Alameda | Longbow Features | G-165 | 1400 A studio genset | 2026-01-12 06:00 | 2026-03-20 21:00 | Arts District, Los Angeles | D. Park |   |
| C26-0069-02 | P-608 | Ninth &amp; Alameda | Longbow Features | G-125 | 150 kVA quiet genset | 2026-01-19 06:00 | 2026-02-13 22:00 | Arts District, Los Angeles | C. Berry | alternator fault 2/13, replaced by G-127 |
| C26-0069-03 | P-608 | Ninth &amp; Alameda | Longbow Features | G-143 | 1400 A studio genset | 2026-01-26 06:00 | 2026-03-20 22:00 | Arts District, Los Angeles | C. Berry |   |
| C26-0069-04 | P-608 | Ninth &amp; Alameda | Longbow Features | G-127 | 150 kVA quiet genset | 2026-02-20 12:00 | 2026-03-20 22:00 | Arts District, Los Angeles | D. Park | replaces G-125, alternator |
| C26-0076-01 | P-609 | Copperline | Longbow Features | G-144 | 1400 A studio genset | 2026-04-06 06:00 | 2026-05-22 23:00 | Soledad Canyon, Acton | D. Park |   |
| C26-0076-02 | P-609 | Copperline | Longbow Features | G-145 | 1400 A studio genset | 2026-04-13 06:00 | 2026-05-29 22:00 | Soledad Canyon, Acton | D. Park |   |
| C26-0076-03 | P-609 | Copperline | Longbow Features | G-101 | 60 kVA quiet genset | 2026-04-06 06:00 | 2026-05-22 22:00 | Soledad Canyon, Acton | D. Park |   |
| C26-0076-04 | P-609 | Copperline | Longbow Features | B-06 | 225 kWh battery trailer | 2026-04-13 06:00 | 2026-05-20 23:00 | Soledad Canyon, Acton | D. Park |   |
| C26-0081-01 | P-610 | Harbor Kings S2 | Longbow Features | G-161 | 1400 A studio genset | 2025-12-18 07:30 | 2026-01-16 11:00 | Berth 46, San Pedro | C. Berry |   |
| C26-0081-02 | P-610 | Harbor Kings S2 | Longbow Features | G-146 | 1400 A studio genset | 2026-01-05 06:00 | 2026-02-13 22:30 | Berth 46, San Pedro | C. Berry |   |
| C26-0081-03 | P-610 | Harbor Kings S2 | Longbow Features | G-164 | 1400 A studio genset | 2026-01-05 06:00 | 2026-02-13 10:00 | Berth 46, San Pedro | C. Berry |   |
| C26-0090-01 | P-611 | Vela EV spot | Kestrel Commercials | G-105 | 60 kVA quiet genset | 2026-03-09 06:00 | 2026-03-13 22:00 | Mulholland overlook, Los Angeles | C. Berry |   |
| C26-0090-02 | P-611 | Vela EV spot | Kestrel Commercials | B-02 | 90 kWh battery cart | 2026-03-09 06:00 | 2026-03-13 22:00 | Mulholland overlook, Los Angeles | D. Park |   |
| C26-0090-03 | P-611 | Vela EV spot | Kestrel Commercials | F-01 | 75 kW fuel cell trailer | 2026-03-09 06:00 | 2026-03-13 22:00 | Mulholland overlook, Los Angeles | C. Berry |   |
| C26-0097-01 | P-612 | Norte Sportswear spot | Kestrel Commercials | G-105 | 60 kVA quiet genset | 2026-04-21 06:00 | 2026-04-28 22:00 | El Segundo | D. Park |   |
| C26-0097-02 | P-612 | Norte Sportswear spot | Kestrel Commercials | B-04 | 90 kWh battery cart | 2026-04-21 06:00 | 2026-04-28 22:00 | El Segundo | D. Park |   |
| C26-0097-03 | P-612 | Norte Sportswear spot | Kestrel Commercials | F-02 | 75 kW fuel cell trailer | 2026-04-21 06:00 | 2026-04-28 22:00 | El Segundo | D. Park |   |
| C26-0104-01 | P-613 | Quiet Hours | Redstart Studios | G-146 | 1400 A studio genset | 2026-05-04 06:00 | 2026-06-19 12:00 | Sunland ranch road, Los Angeles | D. Park |   |
| C26-0104-02 | P-613 | Quiet Hours | Redstart Studios | G-161 | 1400 A studio genset | 2026-05-11 06:00 | 2026-06-12 12:00 | Sunland ranch road, Los Angeles | D. Park |   |
| C26-0104-03 | P-613 | Quiet Hours | Redstart Studios | B-05 | 225 kWh battery trailer | 2026-05-18 06:00 | 2026-06-12 12:00 | Sunland ranch road, Los Angeles | D. Park |   |
| C26-0104-04 | P-613 | Quiet Hours | Redstart Studios | B-08 | 225 kWh battery trailer | 2026-05-18 06:00 | 2026-06-12 12:00 | Sunland ranch road, Los Angeles | D. Park |   |
| C26-0104-05 | P-613 | Quiet Hours | Redstart Studios | F-01 | 75 kW fuel cell trailer | 2026-05-18 06:00 | 2026-06-05 12:00 | Sunland ranch road, Los Angeles | D. Park |   |
| C26-0111-01 | P-614 | Sundown League | Palisade Content Group | G-144 | 1400 A studio genset | 2026-01-12 06:00 | 2026-03-06 23:00 | Ballfield, Altadena | C. Berry |   |
| C26-0111-02 | P-614 | Sundown League | Palisade Content Group | G-123 | 150 kVA quiet genset | 2026-01-12 06:00 | 2026-03-06 23:00 | Ballfield, Altadena | C. Berry |   |
| C26-0111-03 | P-614 | Sundown League | Palisade Content Group | G-105 | 60 kVA quiet genset | 2026-01-12 06:00 | 2026-02-20 21:00 | Ballfield, Altadena | D. Park |   |
| C26-0111-04 | P-614 | Sundown League | Palisade Content Group | B-08 | 225 kWh battery trailer | 2026-01-12 06:00 | 2026-03-06 20:00 | Ballfield, Altadena | D. Park |   |

## shop\_service\_log\_H1-2026.xlsx

[Open the file](inputs/shop_service_log_H1-2026.xlsx) · Excel workbook, 9 KB

**Sheet: Shop log**

| Date | Unit | Job | Engine hour meter | Tech | Remarks |
|---|---|---|---|---|---|
| 2026-01-02 | G-101 | Meter read | 5927.3 | W. Cruz | start of year |
| 2026-01-02 | G-102 | Meter read | 7289.2 | P. Doan | start of year |
| 2026-01-02 | G-103 | Meter read | 8490 | W. Cruz | start of year |
| 2026-01-02 | G-104 | Meter read | 9454.9 | P. Doan | start of year |
| 2026-01-02 | G-105 | Meter read | 1702.8 | W. Cruz | start of year |
| 2026-01-02 | G-121 | Meter read | 6487.7 | M. Iglesias | start of year |
| 2026-01-02 | G-122 | Meter read | 6221.2 | P. Doan | start of year |
| 2026-01-02 | G-123 | Meter read | 4478.3 | W. Cruz | start of year |
| 2026-01-02 | G-124 | Meter read | 3537.9 | M. Iglesias | start of year |
| 2026-01-02 | G-125 | Meter read | 2245 | W. Cruz | start of year |
| 2026-01-02 | G-126 | Meter read | 7560.3 | M. Iglesias | start of year |
| 2026-01-02 | G-127 | Meter read | 9710.5 | M. Iglesias | start of year |
| 2026-01-02 | G-128 | Meter read | 8037.7 | P. Doan | start of year |
| 2026-01-02 | G-141 | Meter read | 7871.6 | W. Cruz | start of year |
| 2026-01-02 | G-142 | Meter read | 4117.1 | W. Cruz | start of year |
| 2026-01-02 | G-143 | Meter read | 8107.4 | P. Doan | start of year |
| 2026-01-02 | G-144 | Meter read | 1820.3 | P. Doan | start of year |
| 2026-01-02 | G-145 | Meter read | 9728.3 | M. Iglesias | start of year |
| 2026-01-02 | G-146 | Meter read | 7083.7 | W. Cruz | start of year |
| 2026-01-02 | G-161 | Meter read | 4037.9 | P. Doan | start of year |
| 2026-01-02 | G-162 | Meter read | 1985.3 | P. Doan | start of year |
| 2026-01-02 | G-163 | Meter read | 4280.4 | P. Doan | start of year |
| 2026-01-02 | G-164 | Meter read | 9299.4 | W. Cruz | start of year |
| 2026-01-02 | G-165 | Meter read | 4226.9 | P. Doan | start of year |
| 2026-01-16 | G-161 | Return check | 4148.7 | W. Cruz | ok |
| 2026-01-21 | G-142 | Annual load bank | 4119.1 | W. Cruz | 2 h at 75%, ok |
| 2026-02-10 | G-128 | Annual load bank | 8039.7 | W. Cruz | 2 h at 75%, ok |
| 2026-02-13 | G-164 | Return check | 9641.1 | M. Iglesias | ok, washed |
| 2026-02-14 | G-146 | Return check | 7458.7 | P. Doan | door seal worn |
| 2026-02-14 | G-125 | Return check | 2458.9 | W. Cruz | ok |
| 2026-02-16 | G-125 | Repair | 2458.9 | P. Doan | alternator to Valley Rewind. Logger pulled |
| 2026-02-17 | G-127 | Telematics | 9710.5 | W. Cruz | own logger dead since Nov, scrapped. Fitted the one out of 125 |
| 2026-02-18 | G-126 | Annual load bank | 7562.3 | W. Cruz | 2 h at 75%, ok |
| 2026-02-21 | G-105 | Return check | 2051.3 | W. Cruz | door seal worn |
| 2026-02-28 | G-162 | Return check | 2498.6 | W. Cruz | ok |
| 2026-03-04 | G-163 | Annual load bank | 4663.7 | W. Cruz | 2 h at 75%, ok |
| 2026-03-07 | G-144 | Return check | 2321.1 | P. Doan | door seal worn |
| 2026-03-07 | G-123 | Return check | 4952.3 | M. Iglesias | ok, washed |
| 2026-03-11 | G-125 | Repair | 2458.9 | M. Iglesias | back from rewind, megger ok. New logger VT-20463 fitted |
| 2026-03-11 | G-125 | Annual load bank | 2460.9 | P. Doan | 2 h at 75%, ok |
| 2026-03-14 | G-122 | Return check | 6509.2 | W. Cruz | door seal worn |
| 2026-03-14 | G-105 | Return check | 2116.4 | W. Cruz | ok |
| 2026-03-18 | G-144 | Annual load bank | 2323.1 | W. Cruz | 2 h at 75%, ok |
| 2026-03-20 | G-103 | Return check | 8932.4 | M. Iglesias | ok, washed |
| 2026-03-21 | G-165 | Return check | 4767.7 | P. Doan | door seal worn |
| 2026-03-21 | G-143 | Return check | 8582.8 | P. Doan | ok |
| 2026-03-21 | G-127 | Return check | 9950.7 | P. Doan | ok |
| 2026-03-24 | G-103 | PM 250 h | 8932.4 | P. Doan | oil, filters, DPF ash 11% |
| 2026-03-27 | G-121 | Return check | 6949.2 | P. Doan | ok |
| 2026-04-01 | G-123 | Annual load bank | 4954.3 | P. Doan | 2 h at 75%, ok |
| 2026-04-02 | G-121 | Annual load bank | 6951.2 | W. Cruz | 2 h at 75%, ok |
| 2026-04-02 | G-146 | PM 250 h | 7458.7 | P. Doan | oil, filters. DEF quality low, drained |
| 2026-04-03 | G-101 | PM 250 h | 5927.3 | P. Doan | oil, filters |
| 2026-04-07 | G-141 | Annual load bank | 8518.2 | M. Iglesias | 2 h at 75%, ok |
| 2026-04-09 | G-124 | Annual load bank | 4260.7 | M. Iglesias | 2 h at 75%, ok |
| 2026-04-10 | G-145 | Meter read | 9728.3 | P. Doan | before job |
| 2026-04-11 | G-142 | Return check | 4495.9 | W. Cruz | ok |
| 2026-04-11 | G-161 | Return check | 4465.3 | W. Cruz | ok |
| 2026-04-13 | G-122 | Telematics | 6509.2 | M. Iglesias | FW 5.2 on bench, registers zero |

… (38 more rows in the original file)

## telematics\_powerline\_insight\_H1-2026.csv

[Open the file](inputs/telematics_powerline_insight_H1-2026.csv) · CSV table, 155 KB

| # PowerLine Insight - Hourly Report |   |   |   |   |   |
|---|---|---|---|---|---|
| # Account: BARHAM LOCATION SVCS (00418)  Generated 07/02/2026 09:14 |   |   |   |   |   |
| # Times: site local (America/Los\_Angeles). Averages are over running minutes in the hour. Hours with engine off are not listed. |   |   |   |   |   |
| Logger | Hour Start | Run (min) | Avg S (kVA) | Avg PF | Avg Fuel (L/h) |
| PLI-7312 | 04/07/2026 07:00 | 15 | 11.3 | 0.82 | 5.08 |
| PLI-7312 | 04/07/2026 08:00 | 60 | 12.5 | 0.81 | 5.32 |
| PLI-7312 | 04/07/2026 09:00 | 60 | 23.7 | 0.86 | 7.74 |
| PLI-7312 | 04/07/2026 10:00 | 60 | 22.9 | 0.9 | 8.01 |
| PLI-7312 | 04/07/2026 11:00 | 60 | 26.1 | 0.8 | 7.9 |
| PLI-7312 | 04/07/2026 12:00 | 60 | 21.1 | 0.89 | 7.4 |
| PLI-7312 | 04/07/2026 13:00 | 60 | 21.3 | 0.9 | 7.58 |
| PLI-7312 | 04/07/2026 14:00 | 60 | 12.4 | 0.86 | 5.47 |
| PLI-7312 | 04/07/2026 15:00 | 60 | 21.3 | 0.9 | 7.59 |
| PLI-7312 | 04/07/2026 16:00 | 60 | 23.8 | 0.87 | 7.86 |
| PLI-7312 | 04/07/2026 17:00 | 60 | 22.4 | 0.86 | 7.6 |
| PLI-7312 | 04/07/2026 18:00 | 60 | 24.0 | 0.84 | 7.91 |
| PLI-7312 | 04/07/2026 19:00 | 60 | 22.7 | 0.91 | 7.95 |
| PLI-7312 | 04/07/2026 20:00 | 17 | 15.2 | 0.85 | 6.05 |
| PLI-7312 | 04/08/2026 08:00 | 23 | 12.5 | 0.82 | 5.37 |
| PLI-7312 | 04/08/2026 09:00 | 60 | 12.4 | 0.87 | 5.37 |
| PLI-7312 | 04/08/2026 10:00 | 60 | 25.9 | 0.84 | 8.29 |
| PLI-7312 | 04/08/2026 11:00 | 60 | 22.2 | 0.9 | 7.74 |
| PLI-7312 | 04/08/2026 12:00 | 60 | 24.2 | 0.8 | 7.69 |
| PLI-7312 | 04/08/2026 13:00 | 60 | 23.8 | 0.81 | 7.6 |
| PLI-7312 | 04/08/2026 14:00 | 60 | 23.4 | 0.88 | 7.8 |
| PLI-7312 | 04/08/2026 15:00 | 60 | 13.1 | 0.88 | 5.68 |
| PLI-7312 | 04/08/2026 16:00 | 60 | 24.1 | 0.87 | 8.03 |
| PLI-7312 | 04/08/2026 17:00 | 60 | 24.6 | 0.89 | 8.3 |
| PLI-7312 | 04/08/2026 18:00 | 60 | 28.2 | 0.79 | 8.26 |
| PLI-7312 | 04/08/2026 19:00 | 60 | 25.2 | 0.83 | 8.06 |
| PLI-7312 | 04/08/2026 20:00 | 60 | 26.9 | 0.84 | 8.52 |
| PLI-7312 | 04/08/2026 21:00 | 18 | 15.8 | 0.79 | 5.95 |
| PLI-7312 | 04/09/2026 08:00 | 50 | 9.9 | 0.9 | 5.0 |
| PLI-7312 | 04/09/2026 09:00 | 60 | 11.1 | 0.82 | 5.01 |
| PLI-7312 | 04/09/2026 10:00 | 60 | 22.4 | 0.9 | 7.68 |
| PLI-7312 | 04/09/2026 11:00 | 60 | 21.6 | 0.9 | 7.62 |
| PLI-7312 | 04/09/2026 12:00 | 60 | 22.8 | 0.84 | 7.5 |
| PLI-7312 | 04/09/2026 13:00 | 60 | 20.8 | 0.9 | 7.35 |
| PLI-7312 | 04/09/2026 14:00 | 60 | 22.0 | 0.82 | 7.25 |
| PLI-7312 | 04/09/2026 15:00 | 60 | 10.9 | 0.9 | 5.16 |
| PLI-7312 | 04/09/2026 16:00 | 60 | 24.5 | 0.85 | 8.08 |
| PLI-7312 | 04/09/2026 17:00 | 60 | 24.6 | 0.82 | 7.72 |
| PLI-7312 | 04/09/2026 18:00 | 60 | 23.5 | 0.81 | 7.49 |
| PLI-7312 | 04/09/2026 19:00 | 60 | 22.4 | 0.86 | 7.58 |
| PLI-7312 | 04/09/2026 20:00 | 60 | 22.1 | 0.91 | 7.89 |
| PLI-7312 | 04/09/2026 21:00 | 46 | 15.0 | 0.8 | 5.65 |
| PLI-7312 | 04/10/2026 07:00 | 50 | 12.5 | 0.8 | 5.18 |
| PLI-7312 | 04/10/2026 08:00 | 60 | 10.8 | 0.9 | 5.11 |
| PLI-7312 | 04/10/2026 09:00 | 60 | 23.8 | 0.84 | 7.75 |
| PLI-7312 | 04/10/2026 10:00 | 60 | 24.7 | 0.85 | 7.94 |
| PLI-7312 | 04/10/2026 11:00 | 60 | 23.6 | 0.88 | 8.02 |
| PLI-7312 | 04/10/2026 12:00 | 60 | 25.6 | 0.84 | 8.04 |
| PLI-7312 | 04/10/2026 13:00 | 60 | 25.0 | 0.8 | 7.73 |
| PLI-7312 | 04/10/2026 14:00 | 60 | 13.2 | 0.84 | 5.55 |
| PLI-7312 | 04/10/2026 15:00 | 60 | 23.7 | 0.91 | 8.14 |
| PLI-7312 | 04/10/2026 16:00 | 60 | 26.2 | 0.81 | 8.13 |
| PLI-7312 | 04/10/2026 17:00 | 60 | 26.1 | 0.85 | 8.35 |
| PLI-7312 | 04/10/2026 18:00 | 60 | 23.3 | 0.88 | 7.88 |
| PLI-7312 | 04/10/2026 19:00 | 60 | 14.6 | 0.84 | 5.86 |
| PLI-7312 | 04/10/2026 20:00 | 13 | 14.4 | 0.84 | 5.75 |

… (3,470 more rows in the original file)

## telematics\_voltrak\_export\_H1-2026.csv

[Open the file](inputs/telematics_voltrak_export_H1-2026.csv) · CSV table, 839 KB

| device\_sn | ts\_hour\_utc | received\_utc | run\_min | kw\_avg\_running | kwh\_reg | fuel\_gal\_reg | run\_h\_reg |
|---|---|---|---|---|---|---|---|
| VT-20441 | 2026-01-05T14:00Z | 2026-01-05T15:00:25Z | 24 | 20.4 | 85353.5 | 7231.89 | 3843.31 |
| VT-20447 | 2026-01-05T14:00Z | 2026-01-05T15:00:35Z | 36 | 28.8 | 15461.5 | 3415.01 | 326.09 |
| VT-20442 | 2026-01-05T14:00Z | 2026-01-05T15:02:13Z | 10 | 22.4 | 32452.3 | 8037.12 | 2013.27 |
| VT-20441 | 2026-01-05T15:00Z | 2026-01-05T16:02:02Z | 60 | 20.9 | 85374.4 | 7235.91 | 3844.31 |
| VT-20442 | 2026-01-05T15:00Z | 2026-01-05T16:02:15Z | 60 | 20.1 | 32472.4 | 8041.03 | 2014.27 |
| VT-20447 | 2026-01-05T15:00Z | 2026-01-05T16:02:50Z | 60 | 28.9 | 15490.4 | 3419.56 | 327.09 |
| VT-20441 | 2026-01-05T16:00Z | 2026-01-05T17:00:43Z | 60 | 42.3 | 85416.7 | 7241.43 | 3845.31 |
| VT-20447 | 2026-01-05T16:00Z | 2026-01-05T17:01:48Z | 60 | 64.3 | 15554.7 | 3426.39 | 328.09 |
| VT-20442 | 2026-01-05T16:00Z | 2026-01-05T17:02:05Z | 60 | 45.2 | 32517.6 | 8046.6 | 2015.27 |
| VT-20447 | 2026-01-05T17:00Z | 2026-01-05T18:01:46Z | 60 | 58.0 | 15612.7 | 3432.91 | 329.09 |
| VT-20441 | 2026-01-05T17:00Z | 2026-01-05T18:02:29Z | 60 | 41.0 | 85457.7 | 7246.85 | 3846.31 |
| VT-20442 | 2026-01-05T17:00Z | 2026-01-05T18:02:49Z | 60 | 42.1 | 32559.7 | 8051.99 | 2016.27 |
| VT-20441 | 2026-01-05T18:00Z | 2026-01-05T19:00:55Z | 60 | 45.7 | 85503.4 | 7252.58 | 3847.31 |
| VT-20442 | 2026-01-05T18:00Z | 2026-01-05T19:01:04Z | 60 | 44.6 | 32604.3 | 8057.53 | 2017.27 |
| VT-20447 | 2026-01-05T18:00Z | 2026-01-05T19:02:48Z | 60 | 60.5 | 15673.2 | 3439.63 | 330.09 |
| VT-20441 | 2026-01-05T19:00Z | 2026-01-05T20:00:46Z | 60 | 45.3 | 85548.7 | 7258.16 | 3848.31 |
| VT-20442 | 2026-01-05T19:00Z | 2026-01-05T20:01:22Z | 60 | 42.6 | 32646.8 | 8062.92 | 2018.27 |
| VT-20447 | 2026-01-05T19:00Z | 2026-01-05T20:02:22Z | 60 | 61.2 | 15734.4 | 3446.34 | 331.09 |
| VT-20441 | 2026-01-05T20:00Z | 2026-01-05T21:01:08Z | 60 | 23.3 | 85572.0 | 7262.32 | 3849.31 |
| VT-20447 | 2026-01-05T20:00Z | 2026-01-05T21:01:14Z | 60 | 63.0 | 15797.3 | 3453.22 | 332.09 |
| VT-20442 | 2026-01-05T20:00Z | 2026-01-05T21:01:24Z | 60 | 44.5 | 32691.3 | 8068.5 | 2019.27 |
| VT-20447 | 2026-01-05T21:00Z | 2026-01-05T22:00:27Z | 60 | 32.7 | 15830.1 | 3458.09 | 333.09 |
| VT-20441 | 2026-01-05T21:00Z | 2026-01-05T22:01:31Z | 60 | 43.6 | 85615.6 | 7267.88 | 3850.31 |
| VT-20442 | 2026-01-05T21:00Z | 2026-01-05T22:01:54Z | 60 | 23.3 | 32714.6 | 8072.7 | 2020.27 |
| VT-20441 | 2026-01-05T22:00Z | 2026-01-05T23:00:58Z | 60 | 43.7 | 85659.3 | 7273.45 | 3851.31 |
| VT-20442 | 2026-01-05T22:00Z | 2026-01-05T23:01:23Z | 60 | 22.4 | 32737.0 | 8076.76 | 2021.27 |
| VT-20447 | 2026-01-05T22:00Z | 2026-01-05T23:02:13Z | 60 | 66.9 | 15896.9 | 3465.24 | 334.09 |
| VT-20441 | 2026-01-05T23:00Z | 2026-01-06T00:00:58Z | 60 | 46.5 | 85705.8 | 7279.24 | 3852.31 |
| VT-20447 | 2026-01-05T23:00Z | 2026-01-06T00:02:01Z | 60 | 63.0 | 15959.9 | 3472.06 | 335.09 |
| VT-20442 | 2026-01-05T23:00Z | 2026-01-06T00:02:50Z | 60 | 47.1 | 32784.1 | 8082.61 | 2022.27 |
| VT-20441 | 2026-01-06T00:00Z | 2026-01-06T01:01:25Z | 60 | 43.9 | 85749.7 | 7284.87 | 3853.31 |
| VT-20447 | 2026-01-06T00:00Z | 2026-01-06T01:01:27Z | 60 | 62.1 | 16022.0 | 3478.9 | 336.09 |
| VT-20442 | 2026-01-06T00:00Z | 2026-01-06T01:01:51Z | 60 | 44.2 | 32828.3 | 8088.25 | 2023.27 |
| VT-20442 | 2026-01-06T01:00Z | 2026-01-06T02:00:50Z | 60 | 44.8 | 32873.2 | 8093.91 | 2024.27 |
| VT-20441 | 2026-01-06T01:00Z | 2026-01-06T02:02:24Z | 60 | 28.2 | 85777.8 | 7289.35 | 3854.31 |
| VT-20447 | 2026-01-06T01:00Z | 2026-01-06T02:02:38Z | 60 | 65.4 | 16087.3 | 3485.89 | 337.09 |
| VT-20442 | 2026-01-06T02:00Z | 2026-01-06T03:00:26Z | 60 | 42.2 | 32915.3 | 8099.29 | 2025.27 |
| VT-20447 | 2026-01-06T02:00Z | 2026-01-06T03:01:33Z | 60 | 40.0 | 16127.3 | 3491.18 | 338.09 |
| VT-20441 | 2026-01-06T02:00Z | 2026-01-06T03:02:46Z | 9 | 25.6 | 85781.7 | 7290.0 | 3854.46 |
| VT-20447 | 2026-01-06T03:00Z | 2026-01-06T04:01:48Z | 7 | 37.7 | 16131.7 | 3491.78 | 338.21 |
| VT-20442 | 2026-01-06T03:00Z | 2026-01-06T04:02:08Z | 60 | 25.5 | 32940.9 | 8103.65 | 2026.27 |
| VT-20442 | 2026-01-06T04:00Z | 2026-01-06T05:02:32Z | 19 | 28.6 | 32949.9 | 8105.09 | 2026.59 |
| VT-20442 | 2026-01-06T14:00Z | 2026-01-06T15:01:22Z | 36 | 22.9 | 32963.7 | 8107.57 | 2027.19 |
| VT-20441 | 2026-01-06T15:00Z | 2026-01-06T16:01:09Z | 35 | 29.5 | 85798.9 | 7292.69 | 3855.04 |
| VT-20442 | 2026-01-06T15:00Z | 2026-01-06T16:01:57Z | 60 | 22.1 | 32985.8 | 8111.72 | 2028.19 |
| VT-20442 | 2026-01-06T16:00Z | 2026-01-06T17:00:16Z | 60 | 45.3 | 33031.1 | 8117.32 | 2029.19 |
| VT-20441 | 2026-01-06T16:00Z | 2026-01-06T17:00:57Z | 60 | 27.2 | 85826.1 | 7297.09 | 3856.04 |
| VT-20442 | 2026-01-06T17:00Z | 2026-01-06T18:01:08Z | 60 | 46.2 | 33077.3 | 8123.04 | 2030.19 |
| VT-20441 | 2026-01-06T17:00Z | 2026-01-06T18:01:45Z | 60 | 56.6 | 85882.6 | 7303.58 | 3857.04 |
| VT-20442 | 2026-01-05T14:00Z | 2026-01-06T18:10:13Z | 10 | 22.4 | 32452.3 | 8037.12 | 2013.27 |
| VT-20442 | 2026-01-06T18:00Z | 2026-01-06T19:00:55Z | 60 | 45.9 | 33123.2 | 8128.71 | 2031.19 |
| VT-20441 | 2026-01-06T18:00Z | 2026-01-06T19:02:44Z | 60 | 54.5 | 85937.1 | 7309.77 | 3858.04 |
| VT-20442 | 2026-01-06T19:00Z | 2026-01-06T20:00:25Z | 60 | 48.5 | 33171.6 | 8134.64 | 2032.19 |
| VT-20441 | 2026-01-06T19:00Z | 2026-01-06T20:02:46Z | 60 | 53.3 | 85990.5 | 7316.01 | 3859.04 |
| VT-20441 | 2026-01-06T20:00Z | 2026-01-06T21:00:16Z | 60 | 55.5 | 86045.9 | 7322.38 | 3860.04 |
| VT-20442 | 2026-01-06T20:00Z | 2026-01-06T21:01:50Z | 60 | 47.4 | 33219.1 | 8140.41 | 2033.19 |
| VT-20441 | 2026-01-06T21:00Z | 2026-01-06T22:00:55Z | 60 | 30.2 | 86076.2 | 7327.05 | 3861.04 |
| VT-20442 | 2026-01-06T21:00Z | 2026-01-06T22:00:56Z | 60 | 23.4 | 33242.5 | 8144.66 | 2034.19 |
| VT-20441 | 2026-01-06T22:00Z | 2026-01-06T23:00:22Z | 60 | 29.9 | 86106.0 | 7331.6 | 3862.04 |

… (10,610 more rows in the original file)
