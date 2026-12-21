# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## duty\_assignments.csv

[Open the file](inputs/duty_assignments.csv) · CSV table, 109 KB

| unit\_no | effective\_date | duty\_code | domicile |
|---|---|---|---|
| 3101 | 2013-09-10 | LOC | DAL |
| 3103 | 2013-09-19 | REG | NSH |
| 3104 | 2013-10-01 | REG | DAL |
| 3105 | 2013-10-05 | REG | ATL |
| 3106 | 2013-10-05 | OTR | ATL |
| 3107 | 2013-10-07 | REG | DAL |
| 3108 | 2013-10-08 | REG | DAL |
| 3109 | 2013-10-08 | LOC | DAL |
| 3110 | 2013-10-10 | REG | ATL |
| 3111 | 2013-11-10 | OTR | NSH |
| 3112 | 2013-11-11 | OTR | ATL |
| 3113 | 2013-11-12 | OTR | DAL |
| 3115 | 2013-11-15 | LOC | NSH |
| 3116 | 2013-11-20 | OTR | NSH |
| 3117 | 2014-01-28 | REG | NSH |
| 3118 | 2014-01-28 | OTR | NSH |
| 3119 | 2014-01-29 | OTR | DAL |
| 3120 | 2014-02-01 | OTR | NSH |
| 3121 | 2014-02-03 | LOC | DAL |
| 3122 | 2014-02-05 | LOC | ATL |
| 3123 | 2014-05-25 | REG | DAL |
| 3125 | 2014-05-25 | REG | NSH |
| 3126 | 2014-05-26 | LOC | ATL |
| 3127 | 2014-05-27 | LOC | NSH |
| 3128 | 2014-05-28 | REG | DAL |
| 3129 | 2014-05-28 | REG | NSH |
| 3130 | 2014-05-29 | LOC | DAL |
| 3131 | 2014-05-29 | OTR | ATL |
| 3132 | 2014-05-30 | REG | NSH |
| 3133 | 2014-05-30 | OTR | NSH |
| 3135 | 2014-05-31 | REG | DAL |
| 3136 | 2014-05-31 | OTR | NSH |
| 3137 | 2014-05-31 | REG | DAL |
| 3138 | 2014-06-01 | OTR | ATL |
| 3139 | 2014-06-01 | LOC | ATL |
| 3140 | 2014-06-01 | REG | ATL |
| 3141 | 2014-06-01 | OTR | ATL |
| 3142 | 2014-06-02 | OTR | NSH |
| 3144 | 2014-06-02 | OTR | ATL |
| 3145 | 2014-06-02 | OTR | NSH |
| 3146 | 2014-06-04 | LOC | DAL |
| 3148 | 2014-06-05 | OTR | DAL |
| 3149 | 2014-06-05 | REG | NSH |
| 3150 | 2014-06-05 | REG | NSH |
| 3151 | 2014-09-07 | OTR | DAL |
| 3152 | 2014-09-09 | LOC | ATL |
| 3153 | 2014-09-10 | OTR | DAL |
| 3154 | 2014-09-11 | OTR | NSH |
| 3155 | 2014-09-11 | OTR | DAL |
| 3156 | 2014-09-15 | REG | NSH |
| 3157 | 2014-09-16 | LOC | NSH |
| 3158 | 2014-09-18 | REG | NSH |
| 3160 | 2014-09-18 | LOC | DAL |
| 3161 | 2014-09-19 | REG | NSH |
| 3163 | 2014-09-19 | OTR | NSH |
| 3164 | 2014-09-21 | REG | ATL |
| 3165 | 2014-09-21 | LOC | DAL |
| 3166 | 2014-09-21 | REG | NSH |
| 3167 | 2014-09-22 | LOC | NSH |

… (4,599 more rows in the original file)

## maintenance\_data\_guide\_MD-07.docx

[Open the file](inputs/maintenance_data_guide_MD-07.docx) · Word document, 38 KB

Harpeth Valley Freight Lines, Inc. MD-07, rev. 6, 11/14/2025 Owner: Michelle Patel, Maintenance Systems

#### 1. The system

The current maintenance system went live on July 1, 2020. The opening load brought over each tractor's unit number, in-service date and odometer. Work orders before that date stayed in the old system, which was shut down in 2021. No backup of it can be read.

Unit numbers belong to the truck slot, not the truck. After a tractor is disposed of, its number can go to a new one. The VIN is the permanent identifier. The telematics, duty and work order files carry the unit number only.

#### 2. Work order lines

| Field       | Meaning                                                                                                                                                                                     |
|-------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| wo_no       | Work order. W = our shop, R = outside vendor (road service or dealer).                                                                                                                      |
| line_no     | Line within the work order.                                                                                                                                                                 |
| opened      | Date the unit went down or came in.                                                                                                                                                         |
| completed   | Date released.                                                                                                                                                                              |
| posted      | Date the work order hit the ledger. Our shops post at close-out. Vendor work orders post when Accounts Payable matches the invoice. The extract holds everything posted through 03/06/2026. |
| shop        | NSH Nashville, ATL Atlanta, DAL Dallas, VEND outside vendor.                                                                                                                                |
| odometer    | Keyed by hand from the dash at write-up.                                                                                                                                                    |
| reason      | See section 3.                                                                                                                                                                              |
| assy_code   | System and assembly. 042-WP is the coolant (water) pump; -GEN is the rest of that system.                                                                                                   |
| part_no     | Parts catalog number. Blank on labor, tow and fluid lines from vendors.                                                                                                                     |
| qty, amount | Price corrections are entered as a reversal and a repost on the same work order.                                                                                                            |
| line_desc   | Free text by the writer or the vendor.                                                                                                                                                      |

#### 3. Reason codes

| Code | Use                                                                                   |
|------|---------------------------------------------------------------------------------------|
| PM   | Scheduled PM service lines.                                                           |
| BD   | Breakdown on the road. Used on the vendor work order.                                 |
| PF   | Defect found and written up at a PM or yard inspection.                               |
| UR   | Unscheduled repair in our shop, for any reason the unit came in, including on a hook. |
| CM   | Manufacturer or fleet campaign. Part replaced by population, whatever its condition.  |
| WA   | While apart. Part was good and was changed because another job had it exposed.        |

One reason code applies to the whole work order. If a vendor only tows or diagnoses and our shop makes the repair, there will be two work orders, and they are not cross-referenced.

Campaign 23-118 (October to December 2023) changed the coolant pump on E13 engines placed in service February through August 2022.

#### 4. Coolant pumps

All tractors are delivered with a new OEM pump. Our shops began stocking reman (exchange) pumps in June 2022 and fit them for most repairs when on the shelf. Vendors supply new OEM pumps. Campaign work used new OEM. Part numbers are in the parts catalog.

#### 5. Odometer file

telematics_odometer_monthly has an opening reading (OPEN) for each tractor and then one reading near each month end (TEL). The reading is what the engine control module reports. Some months are missing where a unit did not report. When an engine control module is replaced, the new one starts from zero unless the shop programs the old mileage into it. Disposal odometer in the unit master is life-to-date miles taken from the title paperwork.

#### 6. Duty codes

| Code | Meaning                                                              |
|------|----------------------------------------------------------------------|
| OTR  | Over the road, sleeper, national network.                            |
| REG  | Regional, home weekly.                                               |
| LOC  | Local and dedicated shuttle, day cab work, high idle and stop-start. |

duty_assignments has one row each time a tractor is placed in service or moved to a different duty. The unit master shows only where the tractor is today.

## memo\_trade\_cycle\_2026.pdf

[Open the file](inputs/memo_trade_cycle_2026.pdf) · PDF, 3 KB

```
Harpeth Valley Freight Lines, Inc.
Memorandum FIN-2025-41
To: Crystal Stallworth, Maintenance; Logan Lockhart, Shop Operations; Emily Arnold, Equipment Sales
From: Andrew Goldberg, Chief Financial Officer
Date: December 11, 2025
Re: Tractor trade cycle
New tractor pricing and the used market have both moved against us. From January 1, 2026 we will run
tractors to 600,000 miles before trade. The current trade point is 500,000 miles. The change applies to
every tractor in the fleet on that date and to every tractor bought after it, in all duty types.
Units already scheduled for sale in December 2025 will go as planned. No trades are booked for
January through March 2026.
Please plan on 600,000 miles in maintenance budgets and component programs. Mileage is the only
trigger. There is no age limit. The Equipment Committee looks at the cycle again in December 2028.
Trade point
Through 12/31/2025
From 01/01/2026
All duty types
500,000 mi
600,000 mi
A. Goldberg
```

## parts\_catalog.csv

[Open the file](inputs/parts_catalog.csv) · CSV table, 3 KB

| part\_no | description | system | supply\_type | core\_charge | superseded\_by |
|---|---|---|---|---|---|
| 001330-PW3 | A/C COMPRESSOR | 001 | AFTERMARKET | 0 |   |
| 001414-DN4 | HVAC BLOWER MOTOR | 001 | AFTERMARKET | 0 |   |
| 002600-KM1 | MIRROR ASSY RH | 002 | AFTERMARKET | 0 |   |
| 002651-SA2 | WINDSHIELD | 002 | OEM NEW | 0 |   |
| 013228-DW4 | BRAKE PAD SET, AIR DISC | 013 | OEM NEW | 0 |   |
| 013297-NE7 | SLACK ADJUSTER | 013 | OEM NEW | 0 |   |
| 013710-EG4 | AIR DRYER CARTRIDGE | 013 | AFTERMARKET | 0 |   |
| 013890-PH5 | ROTOR, AIR DISC | 013 | AFTERMARKET | 0 |   |
| 015119-HG5 | KING PIN KIT | 015 | OEM NEW | 0 |   |
| 015379-PA2 | TIE ROD END | 015 | OEM NEW | 0 |   |
| 016805-TW3 | AIR SPRING | 016 | AFTERMARKET | 0 |   |
| 016808-WA4 | SHOCK ABSORBER | 016 | OEM NEW | 0 |   |
| 017277-MM6 | TIRE REPAIR | 017 | OEM NEW | 0 |   |
| 017782-GD1 | TIRE, DRIVE 295/75R22.5 | 017 | OEM NEW | 0 |   |
| 017834-KE8 | TIRE, STEER 295/75R22.5 | 017 | AFTERMARKET | 0 |   |
| 018423-BF7 | HUB BEARING SET | 018 | OEM NEW | 0 |   |
| 018586-FF6 | WHEEL SEAL | 018 | OEM NEW | 0 |   |
| 023195-ML5 | CLUTCH ACTUATOR | 023 | AFTERMARKET | 0 |   |
| 031613-KT2 | ALTERNATOR 240A | 031 | AFTERMARKET | 0 |   |
| 032501-DT2 | BATTERY GRP31 AGM | 032 | OEM NEW | 0 |   |
| 032883-EL8 | STARTER 39MT | 032 | AFTERMARKET | 0 |   |
| 034159-DT3 | PIGTAIL 7-WAY | 034 | OEM NEW | 0 |   |
| 034252-HK1 | MARKER LAMP LED | 034 | OEM NEW | 0 |   |
| 034472-SC2 | HEADLAMP ASSY LH | 034 | AFTERMARKET | 0 |   |
| 042284-ML2 | RADIATOR ASSY | 042 | OEM NEW | 0 |   |
| 042295-MD5 | SURGE TANK | 042 | OEM NEW | 0 |   |
| 042310-LF4 | COOLANT, ELC 50/50 GAL | 042 | AFTERMARKET | 0 |   |
| 042343-RR6 | BELT, FAN DRIVE | 042 | OEM NEW | 0 |   |
| 042450-BB3 | HOSE, LOWER RADIATOR | 042 | AFTERMARKET | 0 |   |
| 042475-PP7 | HOSE, UPPER RADIATOR | 042 | OEM NEW | 0 |   |
| 042802-KN8 | THERMOSTAT KIT | 042 | OEM NEW | 0 |   |
| 042978-AB1 | FAN CLUTCH | 042 | AFTERMARKET | 0 |   |
| 043257-RP5 | DEF DOSER | 043 | OEM NEW | 0 |   |
| 043425-LL2 | CLAMP, V-BAND | 043 | AFTERMARKET | 0 |   |
| 043772-BL5 | NOX SENSOR OUTLET | 043 | OEM NEW | 0 |   |
| 043824-SC7 | DPF FILTER, EXCHANGE | 043 | REMAN | 0 |   |
| 044370-FT7 | FUEL LINE ASSY | 044 | AFTERMARKET | 0 |   |
| 044656-CC5 | FUEL PUMP, LOW PRESS | 044 | AFTERMARKET | 0 |   |
| 045349-AD8 | INJECTOR, EXCHANGE | 045 | REMAN | 0 |   |
| 045442-CM8 | VALVE COVER GASKET | 045 | AFTERMARKET | 0 |   |
| 045759-SL7 | TURBOCHARGER, EXCHANGE | 045 | REMAN | 0 |   |
| 045849-HB4 | EGR COOLER | 045 | OEM NEW | 0 |   |
| 045ECM-13 | ENGINE CONTROL MODULE, E13 | 045 | OEM NEW | 350 |   |
| 045ECM-15 | ENGINE CONTROL MODULE, E15 | 045 | OEM NEW | 350 |   |
| 421310-WP | PUMP ASSY, ENGINE COOLANT, E13 | 042 | OEM NEW | 95 | 421310-WPA |
| 421310-WPA | PUMP ASSY, ENGINE COOLANT, E13 | 042 | OEM NEW | 95 |   |
| 421316-SK | SEAL &amp; GASKET KIT, COOLANT PUMP, E13 | 042 | OEM NEW | 0 |   |
| 421510-WP | PUMP ASSY, ENGINE COOLANT, E15 | 042 | OEM NEW | 110 |   |
| 421516-SK | SEAL &amp; GASKET KIT, COOLANT PUMP, E15 | 042 | OEM NEW | 0 |   |
| 427702-BP | PUMP, AUX COOLANT BOOSTER, SLEEPER HEAT | 042 | AFTERMARKET | 0 |   |
| CORE-WP | CORE CHARGE, COOLANT PUMP | 042 | CORE | 0 |   |
| OIL-1030 | OIL, 10W-30 BULK GAL | 000 | HOUSE | 0 |   |
| PMK-A | FILTER KIT, PM-A | 000 | HOUSE | 0 |   |
| PMK-B | FILTER KIT, PM-B | 000 | HOUSE | 0 |   |
| PMK-C | FILTER KIT, PM-C | 000 | HOUSE | 0 |   |
| RX-42131 | PUMP ASSY, ENGINE COOLANT, E13, EXCHANGE | 042 | REMAN | 60 |   |
| RX-42151 | PUMP ASSY, ENGINE COOLANT, E15, EXCHANGE | 042 | REMAN | 60 |   |
| V-WTRPMP13 | WATER PUMP E13, DEALER SUPPLIED | 042 | OEM NEW | 0 |   |
| V-WTRPMP15 | WATER PUMP E15, DEALER SUPPLIED | 042 | OEM NEW | 0 |   |

## pump\_event\_cost\_FY27.xlsx

[Open the file](inputs/pump_event_cost_FY27.xlsx) · Excel workbook, 7 KB

**Sheet: Pump event cost**

| Coolant pump replacement - standard cost per event, FY2027 rates |   |   |   |   |
|---|---|---|---|---|
| Maintenance Finance, B. Sullivan, rev. 02/20/2026. New OEM pump in every column unless noted. Core returned. |   |   |   |   |
| Rates |   |   |   |   |
| Shop labor, \$/hr | 124 |   |   |   |
| Outside vendor labor, \$/hr | 189 |   |   |   |
| Tractor out of service, \$/day (contribution lost, Council std. 2025-09) | 780 |   |   |   |
| Driver layover, \$/day | 150 |   |   |   |
| Line | Planned, during a C service | Planned, stand-alone visit | Unplanned, caught in our shop (PM write-up or driver write-up) | Unplanned, road breakdown |
| Pump, new OEM, net of core | 612 | 612 | 612 | 745 |
| Gaskets and coolant | 74 | 96 | 118 | 142 |
| Labor hours | 2.4 | 3.6 | 4.2 | 5.1 |
| Labor \$ | 297.6 | 446.4 | 520.8 | 963.9 |
| Tow / service call | 0 | 0 | 0 | 1240 |
| Days out of service | 0 | 0.8 | 0.6 | 1.9 |
| Out of service \$ | 0 | 624 | 468 | 1482 |
| Driver layover | 0 | 0 | 0 | 285 |
| Late load / repower | 0 | 0 | 0 | 310 |
| Total per event, fully loaded | 983.6 | 1778.4 | 1718.8 | 5167.9 |
| Reman (exchange) pump is \$338 net of core, so take \$274 off any in-house column if a reman goes in. |   |   |   |   |
| A road breakdown that gets towed to one of our terminals and finished there costs about the same as one finished by the vendor. Use column E for both. |   |   |   |   |
| C service is every 50,000 odometer miles, all duty types. The C-service column only holds if the unit is already in the bay for the C. |   |   |   |   |
| Fiscal year 2027 is April 1, 2026 through March 31, 2027. |   |   |   |   |

## telematics\_odometer\_monthly.csv.gz

[Open the file](inputs/telematics_odometer_monthly.csv.gz) · GZ file, 604 KB

GZ file (604 KB).

## unit\_master\_20260306.xlsx

[Open the file](inputs/unit_master_20260306.xlsx) · Excel workbook, 163 KB

**Sheet: Active**

| Harpeth Valley Freight Lines, Inc. - Tractor unit master (active) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Extract 03/06/2026 06:10 CT, equipment system report EQ-114. Disposed sheet covers units retired on or after 07/01/2020. |   |   |   |   |   |   |   |   |   |   |
| Unit No | VIN | Engine | Model Year | In-Service | Status | Duty (current) | Domicile | Disposal Date | Disposal Reason | Disposal Odometer |
| 3105 | 1H9ABEK7NPN593536 | E13 | 2023 | 2023-08-18 | ACTIVE | REG | ATL |   |   |   |
| 3112 | 1H9AB4FB7MN571854 | E13 | 2021 | 2021-05-12 | ACTIVE | REG | ATL |   |   |   |
| 3125 | 1H9CBKF1DMN574888 | E15 | 2021 | 2021-07-19 | ACTIVE | REG | NSH |   |   |   |
| 3127 | 1H9AB1FWDMN576368 | E13 | 2021 | 2021-08-20 | ACTIVE | REG | NSH |   |   |   |
| 3129 | 1H9CBEYR8NN583953 | E15 | 2022 | 2022-06-21 | ACTIVE | LOC | ATL |   |   |   |
| 3131 | 1H9CBWCLLMN575924 | E15 | 2021 | 2021-08-16 | ACTIVE | LOC | NSH |   |   |   |
| 3138 | 1H9ABTRAFMN578588 | E13 | 2021 | 2021-10-05 | ACTIVE | LOC | ATL |   |   |   |
| 3141 | 1H9ABUDBYNN582991 | E13 | 2022 | 2022-05-14 | ACTIVE | OTR | NSH |   |   |   |
| 3144 | 1H9ABV8H4NN585359 | E13 | 2022 | 2022-06-30 | ACTIVE | REG | NSH |   |   |   |
| 3155 | 1H9AB3W4ZRN601158 | E13 | 2024 | 2024-04-27 | ACTIVE | OTR | NSH |   |   |   |
| 3156 | 1H9CBNN0MMN574481 | E15 | 2021 | 2021-07-15 | ACTIVE | REG | ATL |   |   |   |
| 3158 | 1H9CBUJX5NN587542 | E15 | 2022 | 2022-09-06 | ACTIVE | REG | DAL |   |   |   |
| 3191 | 1H9AB7PAMPN597828 | E13 | 2023 | 2023-11-18 | ACTIVE | OTR | DAL |   |   |   |
| 3194 | 1H9CB0TWNPN596718 | E15 | 2023 | 2023-10-04 | ACTIVE | OTR | ATL |   |   |   |
| 3200 | 1H9ABRE7RNN584952 | E13 | 2022 | 2022-06-28 | ACTIVE | LOC | ATL |   |   |   |
| 3204 | 1H9CBJJN9SN617327 | E15 | 2025 | 2025-10-29 | ACTIVE | LOC | ATL |   |   |   |
| 3211 | 1H9AB6CLKMN578329 | E13 | 2021 | 2021-10-03 | ACTIVE | REG | DAL |   |   |   |
| 3214 | 1H9ABGTKDMN575887 | E13 | 2021 | 2021-08-15 | ACTIVE | REG | DAL |   |   |   |
| 3224 | 1H9AB2N5TMN571780 | E13 | 2021 | 2021-05-10 | ACTIVE | LOC | NSH |   |   |   |
| 3231 | 1H9ABDE0RPN595608 | E13 | 2023 | 2023-09-22 | ACTIVE | LOC | DAL |   |   |   |
| 3242 | 1H9CBUSD0MN574851 | E15 | 2021 | 2021-07-19 | ACTIVE | REG | NSH |   |   |   |
| 3243 | 1H9CBVDH5TN618437 | E15 | 2026 | 2026-01-20 | ACTIVE | LOC | ATL |   |   |   |
| 3250 | 1H9CB29Z2NN582584 | E15 | 2022 | 2022-05-08 | ACTIVE | REG | NSH |   |   |   |
| 3252 | 1H9ABC45MRN603452 | E13 | 2024 | 2024-05-30 | ACTIVE | OTR | NSH |   |   |   |
| 3253 | 1H9CB1KYWPN590058 | E15 | 2023 | 2023-01-26 | ACTIVE | OTR | NSH |   |   |   |
| 3256 | 1H9CBWZ4VMN573445 | E15 | 2021 | 2021-06-12 | ACTIVE | REG | NSH |   |   |   |
| 3257 | 1H9ABKL1PMN580697 | E13 | 2021 | 2021-12-07 | ACTIVE | OTR | DAL |   |   |   |
| 3265 | 1H9CB4N2VTN619029 | E15 | 2026 | 2026-01-26 | ACTIVE | OTR | NSH |   |   |   |
| 3274 | 1H9ABLS69NN584434 | E13 | 2022 | 2022-06-24 | ACTIVE | OTR | ATL |   |   |   |
| 3277 | 1H9ABU19NPN594387 | E13 | 2023 | 2023-08-30 | ACTIVE | LOC | ATL |   |   |   |
| 3291 | 1H9ABCABBRN600788 | E13 | 2024 | 2024-04-25 | ACTIVE | OTR | NSH |   |   |   |
| 3293 | 1H9ABVH9XPN597791 | E13 | 2023 | 2023-11-18 | ACTIVE | REG | DAL |   |   |   |
| 3304 | 1H9AB1FP8PN592278 | E13 | 2023 | 2023-04-01 | ACTIVE | REG | NSH |   |   |   |
| 3306 | 1H9CB9G6FRN599974 | E15 | 2024 | 2024-04-18 | ACTIVE | REG | NSH |   |   |   |
| 3312 | 1H9CB2XXVFN519758 | E15 | 2015 | 2015-09-15 | ACTIVE | LOC | DAL |   |   |   |
| 3332 | 1H9CB0238MN575406 | E15 | 2021 | 2021-08-11 | ACTIVE | REG | ATL |   |   |   |
| 3351 | 1H9CB892VMN576886 | E15 | 2021 | 2021-09-17 | ACTIVE | REG | DAL |   |   |   |
| 3363 | 1H9CBJFJ2NN584656 | E15 | 2022 | 2022-06-26 | ACTIVE | OTR | DAL |   |   |   |
| 3365 | 1H9ABRF0MPN594165 | E13 | 2023 | 2023-08-29 | ACTIVE | LOC | DAL |   |   |   |
| 3373 | 1H9CBNMBYSN611111 | E15 | 2025 | 2025-06-01 | ACTIVE | OTR | NSH |   |   |   |
| 3401 | 1H9CBE1LLMN575961 | E15 | 2021 | 2021-08-16 | ACTIVE | REG | DAL |   |   |   |
| 3413 | 1H9ABWFDXMN580179 | E13 | 2021 | 2021-12-03 | ACTIVE | LOC | NSH |   |   |   |
| 3419 | 1H9ABL6NPNN581622 | E13 | 2022 | 2022-04-10 | ACTIVE | REG | NSH |   |   |   |
| 3431 | 1H9CBHBH1NN583509 | E15 | 2022 | 2022-06-16 | ACTIVE | LOC | ATL |   |   |   |
| 3435 | 1H9AB9UW5GN524938 | E13 | 2016 | 2016-02-18 | ACTIVE | LOC | NSH |   |   |   |
| 3440 | 1H9CBSYZKRN599493 | E15 | 2024 | 2024-03-11 | ACTIVE | REG | NSH |   |   |   |
| 3447 | 1H9ABLF1ANN581511 | E13 | 2022 | 2022-04-08 | ACTIVE | LOC | DAL |   |   |   |
| 3456 | 1H9CBE1C6PN592315 | E15 | 2023 | 2023-04-02 | ACTIVE | OTR | NSH |   |   |   |
| 3464 | 1H9CBFDH9GN526122 | E15 | 2016 | 2016-02-25 | ACTIVE | LOC | ATL |   |   |   |
| 3484 | 1H9ABFATXPN595534 | E13 | 2023 | 2023-09-21 | ACTIVE | OTR | ATL |   |   |   |
| 3512 | 1H9AB54N7MN574000 | E13 | 2021 | 2021-07-11 | ACTIVE | LOC | DAL |   |   |   |
| 3525 | 1H9CBHKS8NN585248 | E15 | 2022 | 2022-06-29 | ACTIVE | OTR | ATL |   |   |   |
| 3531 | 1H9CB4E0HSN612369 | E15 | 2025 | 2025-06-17 | ACTIVE | OTR | NSH |   |   |   |
| 3532 | 1H9ABCVZHSN614774 | E13 | 2025 | 2025-09-09 | ACTIVE | REG | NSH |   |   |   |
| 3539 | 1H9CB27G8PN593351 | E15 | 2023 | 2023-08-17 | ACTIVE | OTR | NSH |   |   |   |
| 3547 | 1H9CBYYMZPN590391 | E15 | 2023 | 2023-01-29 | ACTIVE | OTR | DAL |   |   |   |
| 3563 | 1H9CBBR5GNN581696 | E15 | 2022 | 2022-04-12 | ACTIVE | REG | NSH |   |   |   |

… (1,374 more rows in the original file)

**Sheet: Disposed**

| Harpeth Valley Freight Lines, Inc. - Tractor unit master (disposed) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Extract 03/06/2026 06:10 CT, equipment system report EQ-114. Disposed sheet covers units retired on or after 07/01/2020. |   |   |   |   |   |   |   |   |   |   |
| Unit No | VIN | Engine | Model Year | In-Service | Status | Duty (current) | Domicile | Disposal Date | Disposal Reason | Disposal Odometer |
| 3101 | 1H9CB9RHUDN500111 | E15 | 2013 | 2013-09-10 | DISPOSED | LOC | DAL | 2022-12-09 | TRADE | 486199 |
| 3103 | 1H9AB7FVZDN501073 | E13 | 2013 | 2013-09-19 | DISPOSED | LOC | NSH | 2020-07-09 | TRADE | 508355 |
| 3104 | 1H9CBLVLDDN501961 | E15 | 2013 | 2013-10-01 | DISPOSED | LOC | DAL | 2020-11-14 | TRADE | 515452 |
| 3105 | 1H9ABGG7SDN502553 | E13 | 2013 | 2013-10-05 | DISPOSED | LOC | ATL | 2021-01-07 | TRADE | 484402 |
| 3106 | 1H9CB302SDN502590 | E15 | 2013 | 2013-10-05 | DISPOSED | LOC | ATL | 2021-02-17 | TRADE | 494591 |
| 3107 | 1H9CBYHLGDN502775 | E15 | 2013 | 2013-10-07 | DISPOSED | LOC | DAL | 2021-09-20 | TRADE | 511422 |
| 3108 | 1H9CBAT6HDN502923 | E15 | 2013 | 2013-10-08 | DISPOSED | LOC | DAL | 2021-01-03 | TRADE | 513117 |
| 3109 | 1H9AB7JFXDN502960 | E13 | 2013 | 2013-10-08 | DISPOSED | LOC | DAL | 2022-07-16 | TRADE | 491618 |
| 3110 | 1H9CBHKZ8DN503182 | E15 | 2013 | 2013-10-10 | DISPOSED | LOC | ATL | 2021-05-09 | TRADE | 510082 |
| 3111 | 1H9CBM4MHDN503589 | E15 | 2013 | 2013-11-10 | DISPOSED | LOC | NSH | 2020-09-28 | TRADE | 514071 |
| 3112 | 1H9CBT68KDN503663 | E15 | 2013 | 2013-11-11 | DISPOSED | LOC | ATL | 2020-08-27 | TRADE | 515731 |
| 3113 | 1H9ABTLJHDN503848 | E13 | 2013 | 2013-11-12 | DISPOSED | LOC | DAL | 2021-03-14 | TRADE | 510345 |
| 3115 | 1H9AB2TAJDN504292 | E13 | 2013 | 2013-11-15 | DISPOSED | LOC | NSH | 2022-08-25 | TRADE | 517907 |
| 3116 | 1H9ABFC7CDN504773 | E13 | 2013 | 2013-11-20 | DISPOSED | LOC | NSH | 2021-08-16 | TRADE | 510030 |
| 3117 | 1H9AB9DFWEN504847 | E13 | 2014 | 2014-01-28 | DISPOSED | LOC | NSH | 2021-07-29 | TRADE | 496189 |
| 3118 | 1H9ABFRKPEN504921 | E13 | 2014 | 2014-01-28 | DISPOSED | LOC | NSH | 2020-12-25 | TRADE | 501099 |
| 3119 | 1H9CBT5H4EN504995 | E15 | 2014 | 2014-01-29 | DISPOSED | LOC | DAL | 2021-08-01 | TRADE | 518499 |
| 3120 | 1H9ABK7HKEN505365 | E13 | 2014 | 2014-02-01 | DISPOSED | LOC | NSH | 2021-04-09 | TRADE | 500871 |
| 3121 | 1H9CB64UCEN505624 | E15 | 2014 | 2014-02-03 | DISPOSED | LOC | DAL | 2023-09-12 | TRADE | 493173 |
| 3122 | 1H9AB2FRGEN505735 | E13 | 2014 | 2014-02-05 | DISPOSED | REG | ATL | 2020-08-24 | TRADE | 514165 |
| 3123 | 1H9ABC9FZEN506031 | E13 | 2014 | 2014-05-25 | DISPOSED | LOC | DAL | 2022-01-06 | TRADE | 505442 |
| 3125 | 1H9ABB2SWEN506068 | E13 | 2014 | 2014-05-25 | DISPOSED | LOC | NSH | 2021-01-01 | TRADE | 472446 |
| 3126 | 1H9CB6EW3EN506179 | E15 | 2014 | 2014-05-26 | DISPOSED | REG | ATL | 2021-12-07 | TRADE | 497316 |
| 3127 | 1H9CBVVDCEN506401 | E15 | 2014 | 2014-05-27 | DISPOSED | REG | NSH | 2021-05-11 | TRADE | 484525 |
| 3128 | 1H9AB0C9MEN506549 | E13 | 2014 | 2014-05-28 | DISPOSED | REG | DAL | 2020-09-22 | TRADE | 490748 |
| 3129 | 1H9ABYWCCEN506697 | E13 | 2014 | 2014-05-28 | DISPOSED | LOC | NSH | 2021-01-20 | TRADE | 493759 |
| 3130 | 1H9CBX7RHEN506919 | E15 | 2014 | 2014-05-29 | DISPOSED | LOC | DAL | 2024-06-28 | TRADE | 499427 |
| 3131 | 1H9CBGBESEN506993 | E15 | 2014 | 2014-05-29 | DISPOSED | LOC | ATL | 2020-12-04 | TRADE | 503921 |
| 3132 | 1H9CBJ3SLEN507104 | E15 | 2014 | 2014-05-30 | DISPOSED | LOC | NSH | 2022-05-13 | TRADE | 495861 |
| 3133 | 1H9ABTHTGEN507215 | E13 | 2014 | 2014-05-30 | DISPOSED | LOC | NSH | 2020-12-24 | TRADE | 473702 |
| 3135 | 1H9ABJ4C1EN507289 | E13 | 2014 | 2014-05-31 | DISPOSED | LOC | DAL | 2022-04-12 | TRADE | 497054 |
| 3136 | 1H9CBY191EN507326 | E15 | 2014 | 2014-05-31 | DISPOSED | LOC | NSH | 2021-05-17 | TRADE | 485081 |
| 3137 | 1H9CB0WWKEN507400 | E15 | 2014 | 2014-05-31 | DISPOSED | LOC | DAL | 2021-03-06 | TRADE | 504334 |
| 3138 | 1H9AB24B9EN507474 | E13 | 2014 | 2014-06-01 | DISPOSED | LOC | ATL | 2021-02-12 | TRADE | 496273 |
| 3139 | 1H9ABHECJEN507511 | E13 | 2014 | 2014-06-01 | DISPOSED | REG | ATL | 2020-11-27 | TRADE | 491122 |
| 3140 | 1H9CBNT31EN507585 | E15 | 2014 | 2014-06-01 | DISPOSED | REG | ATL | 2021-05-26 | TRADE | 517514 |
| 3141 | 1H9CBVVP2EN507622 | E15 | 2014 | 2014-06-01 | DISPOSED | LOC | ATL | 2020-10-21 | TRADE | 496427 |
| 3142 | 1H9ABB5YGEN507733 | E13 | 2014 | 2014-06-02 | DISPOSED | LOC | NSH | 2021-06-22 | TRADE | 496211 |
| 3144 | 1H9ABAN8SEN507807 | E13 | 2014 | 2014-06-02 | DISPOSED | LOC | ATL | 2020-09-21 | TRADE | 511168 |
| 3145 | 1H9ABRWX6EN507844 | E13 | 2014 | 2014-06-02 | DISPOSED | LOC | NSH | 2021-03-21 | TRADE | 522330 |
| 3146 | 1H9ABHLT8EN508362 | E13 | 2014 | 2014-06-04 | DISPOSED | LOC | DAL | 2024-06-23 | TRADE | 501653 |
| 3148 | 1H9AB750VEN508510 | E13 | 2014 | 2014-06-05 | DISPOSED | REG | DAL | 2020-11-14 | TRADE | 512634 |
| 3149 | 1H9ABCFL2EN508621 | E13 | 2014 | 2014-06-05 | DISPOSED | LOC | NSH | 2022-01-26 | TRADE | 488385 |
| 3150 | 1H9AB8535EN508658 | E13 | 2014 | 2014-06-05 | DISPOSED | LOC | NSH | 2021-03-27 | TRADE | 485514 |
| 3151 | 1H9CBUC2REN508843 | E15 | 2014 | 2014-09-07 | DISPOSED | LOC | DAL | 2021-09-05 | TRADE | 504281 |
| 3152 | 1H9AB7UPVEN508917 | E13 | 2014 | 2014-09-09 | DISPOSED | LOC | ATL | 2023-02-11 | TRADE | 494457 |
| 3153 | 1H9ABARLLEN508954 | E13 | 2014 | 2014-09-10 | DISPOSED | LOC | DAL | 2021-02-20 | TRADE | 505560 |
| 3154 | 1H9ABBKMVEN509028 | E13 | 2014 | 2014-09-11 | DISPOSED | LOC | NSH | 2020-08-19 | TRADE | 527252 |
| 3155 | 1H9CBK2P4EN509065 | E15 | 2014 | 2014-09-11 | DISPOSED | LOC | DAL | 2020-10-29 | TRADE | 489690 |
| 3156 | 1H9CBM6TREN509176 | E15 | 2014 | 2014-09-15 | DISPOSED | REG | NSH | 2021-03-24 | TRADE | 518464 |
| 3157 | 1H9ABX3SSEN509213 | E13 | 2014 | 2014-09-16 | DISPOSED | LOC | NSH | 2024-08-13 | TRADE | 485392 |
| 3158 | 1H9ABZN2YEN509287 | E13 | 2014 | 2014-09-18 | DISPOSED | REG | NSH | 2020-08-26 | TRADE | 499356 |
| 3160 | 1H9AB6MXKEN509324 | E13 | 2014 | 2014-09-18 | DISPOSED | LOC | DAL | 2024-01-26 | TRADE | 509810 |
| 3161 | 1H9AB8LHWEN509398 | E13 | 2014 | 2014-09-19 | DISPOSED | LOC | NSH | 2022-06-12 | TRADE | 513512 |
| 3163 | 1H9ABSJHTEN509435 | E13 | 2014 | 2014-09-19 | DISPOSED | LOC | NSH | 2021-12-23 | TRADE | 492371 |
| 3164 | 1H9ABM6W9EN509546 | E13 | 2014 | 2014-09-21 | DISPOSED | REG | ATL | 2020-07-05 | TRADE | 497802 |
| 3165 | 1H9ABS799EN509657 | E13 | 2014 | 2014-09-21 | DISPOSED | LOC | DAL | 2024-08-04 | TRADE | 516216 |

… (1,317 more rows in the original file)

## wo\_lines\_20200701\_20260306.csv.gz

[Open the file](inputs/wo_lines_20200701_20260306.csv.gz) · GZ file, 1.0 MB

GZ file (1,062 KB).
