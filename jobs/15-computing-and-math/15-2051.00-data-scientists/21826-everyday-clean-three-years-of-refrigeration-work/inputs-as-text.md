# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RE\_work\_order\_exports.eml

[Open the file](inputs/RE_work_order_exports.eml) · email, 2 KB

```
From: Tyler Pruitt <tyler.pruitt@brannockmarkets.com>
To: Thuy Moreno <thuy.moreno@brannockmarkets.com>
Cc: Sergio Jenkins <sergio.jenkins@brannockmarkets.com>
Date: Thu, 08 Jan 2026 15:47:00 -0500
Subject: RE: work order exports for Pittsburgh South

Hi Thuy,

Both exports are on the share, pulled this morning, all 42 Pittsburgh South stores. A few things that'll save somebody some head scratching:

MaintLog (the old system, through May 31, 2025)
- One row per work order. Times are store local time. The date format changes partway through, that was the July 2024 upgrade.
- 1/1/1900 is what it writes when a date was never filled in.
- It timed out on the full range so I ran it in two pieces and stuck them together. March 25-31, 2024 is in there twice.
- I can't filter it by trade, so you get HVAC and a bit of plumbing too.
- Equipment tag, vendor and refrigerant are free text. Refrigerant with no unit is pounds. If it's blank, nobody filled it in.
- File is Windows-1252, not UTF-8.

StoreServe (live June 1, 2025)
- One row per visit, so a work order with three trips is three rows. The ticket-level columns just repeat. No visit yet = one row with the visit columns empty.
- All times are UTC.
- Tickets still open at cutover were loaded over with the old number in Legacy Ref. Earlier visits and their costs came across with them. The created date did not: they all show the load time on June 1, so use the MaintLog one.
- Refrigerant only gets written when a tech logs some. Blank on a visit means none was added.
- Costs show up once the invoice posts, so a lot of December is still blank.

Connellsville and Uniontown got new store numbers on Feb 5, 2024. Old tickets and tags have the old number, the asset register has the new one. Both are in the store list.

The asset register is Aisha's, as of January 5, refrigeration only.

Tyler

Tyler Pruitt
Facilities Systems
Brannock Markets, Inc.

> On Jan 6, 2026, at 10:12 AM, Thuy Moreno wrote:
>
> Hey Tyler, could you pull refrigeration work orders for Pittsburgh South,
> 2023 through 2025, old system and new? Sergio wants to get going on the
> repeat failure model in February.
>
> Thanks!
> Thuy
```

## maintlog\_wo\_export.csv

[Open the file](inputs/maintlog_wo_export.csv) · CSV table, 1.2 MB

| WO\_NUM | STORE | TRADE | WO\_TYPE | PRI | PROB\_CD | EQUIP\_TAG | DESCR | STATUS | VENDOR | OPENED | ARRIVED | COMPLETED | TRIPS | LABOR\_HRS | LABOR\_AMT |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 388215 | 0330 | REFR | DEM | C | 99 | 0330\_RF\_04 | Move shelf standards on frozen pizza door case per reset | COMP | Monongahela Refrigeration Services, Inc. | 12/26/2022 05:38 AM | 12/27/2022 04:08 PM | 12/27/2022 05:50 PM | 1 | 1.5 | 281.00 |
| 388219 | 104 | REFR | PM | D | PM | 0104-RK-03 | Quarterly PM - compressor rack | CLSD | Chartiers Valley Ref &amp; Ice | 12/26/2022 06:00 AM | 01/01/2023 11:34 AM | 01/01/2023 01:26 PM | 1 | 1.75 | 306.00 |
| 388223 | 0224 | REFR | PM | D | PM | 0224-WC-01 | Semi-annual PM - walk-in cooler | CLSD | BELTZ | 12/26/2022 06:00 AM | 12/31/2022 02:47 PM | 12/31/2022 06:02 AM | 1 | 3.25 | \$482.25 |
| 388228 | 278 | REFR | PM | D | PM | 0278-WC-03 | Semi-annual PM - walk-in cooler | CLSD | Chartiers Valley Ref &amp; Ice | 12/26/2022 06:00 AM | 12/29/2022 11:12 AM | 12/29/2022 01:30 PM | 1 | 2.25 | 368.00 |
| 388237 | 366 | REFR | PM | D | PM | 0366-WC-03 | Semi-annual PM - walk-in cooler | CLSD | Chartiers Refrigeration | 12/26/2022 06:00 AM | 12/30/2022 03:21 PM | 12/30/2022 05:13 PM | 1 | 1.75 | 306.00 |
| 388242 | 0048 | REFR | DEM | C | LT | 0048MD06 | LED strip flickering, lunchmeat multideck | CLSD | CHARTIERS VLY REFRIGERATION | 12/26/2022 10:01 AM | 12/28/2022 01:47 PM | 12/28/2022 04:47 PM | 1 | 3 | 461.00 |
| 388251 | 0081 | REFR | DEM | B | HT | 0081DC02 | SERVICE CASE NOT HOLDING TEMP, READING 50�F | CLSD | Chartiers Refrigeration | 12/26/2022 11:14 AM | 12/27/2022 02:15 PM | 01/09/2022 12:03 PM | 2 | 2.25 | \$457.00 |
| 388259 | 48 | HVAC | DEM | B | HV | RTU-4 | Water dripping from ceiling vent, pharmacy | CLSD | STEELTON HTG &amp; AIR | 12/26/2022 04:14 PM | 12/27/2022 07:43 AM | 12/27/2022 09:58 AM | 1 | 2.25 | 341.00 |
| 388261 | 321 | REFR | DEM | D | FN | 0321-MD-08 | Juice case fan blade hitting shroud | CLSD | LAUREL RDG COOLING CO | 12/27/2022 05:31 AM | 01/02/2023 08:08 AM | 01/02/2023 12:35 PM | 1 | 4:15 | 594.75 |
| 388262 | 85 | REFR | PM | D | PM | 0085RK01 | Quarterly PM - compressor rack | CLSD | TRI-BOROUGH MECH | 12/27/2022 06:00 AM | 12/29/2022 01:15 PM | 12/29/2022 04:00 PM | 1 | 2.75 | 405.25 |
| 388271 | 438 | REFR | PM | D | PM | 0438-WF-02 | Semi-annual PM - walk-in freezer | CLSD | CV REFRIG &amp; ICE | 12/27/2022 06:00 AM | 01/01/2023 11:44 AM | 01/01/2023 01:17 PM | 1 | 1.5 | \$275.00 |
| 388280 | 0197 | HVAC | DEM | D | HV | RTU-4 | Thermostat blank in office | CLSD | Steelton Heating | 12/27/2022 06:35 AM | 12/31/2022 10:57 AM | 01/23/2023 01:46 PM | 3 | 5.5 | \$883.00 |
| 388288 | 0224 | HVAC | DEM | C | HV | RTU-4 | Exhaust fan out, office | CLSD | Tri-Borough Mechanical LLC | 12/27/2022 06:55 AM | 12/29/2022 07:50 AM | 12/29/2022 10:35 AM | 1 | 2.75 | \$405.25 |
| 388294 | 153 | REFR | DEM | C | DEF | 0153-RF-03 | Frozen veg door case not defrosting, heater may be out | COMP | Belts Refrigeration | 12/27/2022 07:03 AM | 12/28/2022 02:52 PM | 12/28/2022 05:22 PM | 1 | 2.5 | 391.50 |
| 388298 | 0278 | REFR | DEM | C | DRN | 0278-WC-05 | DRAIN LINE BACKED UP AT FLORAL COOLER | CLSD | Chartiers Refrigeration | 12/27/2022 07:48 AM | 12/28/2022 01:46 PM | 12/28/2022 04:23 PM | 1 | 2:30 | \$399.00 |
| 388300 | 252 | REFR | DEM | C | ALM | 0252-RK-02 | Controller offline motor room rack | CLSD | TRI BORO MECH | 12/27/2022 04:33 PM | 12/31/2022 02:16 PM | 12/31/2022 04:58 PM | 1 | 2.5 |   |
| 388306 | 0308 | REFR | DEM | C | DEF | 0308-WC-04 | Deli cooler iced up | CLSD | LAUREL RDG COOLING CO | 12/27/2022 07:28 PM | 12/30/2022 12:22 PM | 12/30/2022 03:04 PM | 1 | 2:30 | 386.50 |
| 388310 | 224 | REFR | PM | D | PM | 0224-RK-03 | Quarterly PM - compressor rack | CLSD | Beltz Commercial Refrig | 12/28/2022 06:00 AM | 01/05/2023 08:52 AM | 01/05/2023 11:19 AM | 1 | 2.25 |   |
| 388319 | 231 | REFR | PM | D | PM | 0231-WF-02 | Semi-annual PM - walk-in freezer | CLSD | MONONGAHELA REFRIGERATION | 12/28/2022 06:00 AM | 01/03/2023 11:18 AM | 01/03/2023 01:00 PM | 1 | 1.5 | \$281.00 |
| 388322 | 330 | REFR | PM | D | PM | 0330-WF-01 | Semi-annual PM - walk-in freezer | CLSD | MONONGAHELA REFRIGERATION | 12/28/2022 06:00 AM | 01/02/2023 04:42 PM | 01/02/2023 05:49 PM | 1 | 1 | \$217.00 |
| 388327 | 427 | REFR | PM | D | PM | 0427-WF-01 | Semi-annual PM - walk-in freezer | CLSD | Chartiers Valley Ref &amp; Ice | 12/28/2022 06:00 AM | 01/04/2023 08:41 AM | 01/04/2022 10:11 AM | 1 | 1:30 | 275.00 |
| 388336 | 0224 | HVAC | DEM | B | HV |   | Exhaust fan out, deli prep | CLSD | Tri-Borough Mechanical LLC | 12/28/2022 06:44 AM | 01/01/1900 12:00 AM | 02/18/2023 05:33 PM | 3 | 5:15 | 870.75 |
| 388340 | 0902 | REFR | DEM | B | CP |   | #RK-02 (motor room rack) compressor tripped on oil failure; parts on order per last visit | CANC |   | 12/28/2022 07:25 AM | 01/01/1900 12:00 AM | 01/01/1900 12:00 AM | 0 |   |   |
| 388346 | 0335 | REFR | DEM | D | FN | 0335-MD-06 | Lunchmeat case fan not spinning | COMP | BRANNOCK MAINT | 12/28/2022 08:43 AM | 01/11/2023 12:07 PM | 01/11/2023 02:19 PM | 1 | 2 | 0.00 |
| 388352 | 190 | REFR | DEM | A | CP | 0190RK01 | MOTOR ROOM RACK COMPRESSOR NOT RUNNING | CLSD | Beltz Commercial Refrigeration | 12/28/2022 12:56 PM | 12/28/2022 03:06 PM | 02/27/2023 11:41 AM | 3 | 10.5 | 1,537.50 |
| 388360 | 210 | REFR | PM | D | PM | 0210-RK-01 | Quarterly PM - compressor rack | CLSD | CHARTIERS VALLEY REFRIG | 12/29/2022 06:00 AM | 01/02/2023 07:08 AM | 01/02/2023 10:56 AM | 1 | 3.75 | \$554.00 |
| 388364 | 0438 | REFR | PM | D | PM | 0438-WC-06 | Semi-annual PM - walk-in cooler | CLSD | Chartiers Valley Ref &amp; Ice | 12/29/2022 06:00 AM | 01/01/2023 12:42 PM | 01/01/2023 02:09 PM | 1 | 1.25 |   |
| 388368 | 321 | REFR | DEM | D | gsk | 0321-RF-01 | FROZEN DINNERS REACH-IN DOOR WON'T CLOSE | CLSD | LAUREL RDG COOLING CO | 12/29/2022 09:32 AM | 01/02/2023 01:05 PM | 01/02/2023 02:20 PM | 1 | 1.25 | 237.75 |
| 388372 | 0270 | REFR | DEM | A | CP | 0270-RK-01 | Compressor rack comp short cycling. OK to come after 6am | COMP | Tri Borough Mechanical | 12/29/2022 10:08 AM | 12/29/2022 05:20 PM | 12/29/2022 07:35 PM | 1 | 2.25 | 347.75 |
| 388376 | 427 | REFR | DEM | B | GSK | 0427-WC-02 | Produce cooler door closer bad, staying open | CLSD | CHARTIERS VLY REFRIGERATION | 12/29/2022 11:27 AM | 12/29/2022 06:57 PM | 12/29/2022 08:09 PM | 1 | 1 | \$213.00 |
| 388382 | 48 | REFR | DEM | D | FN | 0048-DC-02 | CASE FAN NOT SPINNING | CLSD | CHARTIERS VLY REFRIGERATION | 12/29/2022 02:23 PM | 01/02/2023 01:26 PM | 01/02/2023 02:38 PM | 1 | 1:00 | \$213.00 |
| 388388 | 48 | HVAC | DEM | C | HV | RTU-3 | RTU 4 filter change and belt | COMP | Steelton Heating | 12/29/2022 03:32 PM | 12/31/2022 02:47 PM | 04/01/2023 12:25 PM | 3 | 5.25 | 855.00 |
| 388391 | 321 | REFR | DEM | C | LT | 0321-md-07 | Lights out cheese multideck | CLSD | LAUREL RIDGE COOLING | 12/30/2022 06:09 AM | 01/01/2023 11:31 AM | 01/01/2023 01:53 PM | 1 | 2.25 | 356.75 |
| 388399 | 0234 | REFR | DEM | C | H2O | 0234\_WC\_04 | DELI COOLER LEAKING WATER INTO AISLE, SLIP HAZARD | CLSD | MON REFRIG | 12/30/2022 06:22 AM | 01/02/2023 02:20 PM | 01/02/2023 04:20 PM | 1 | 2 | \$345.00 |
| 388401 | 0060 | REFR | DEM | B | HT | 0060-WF-02 | Bakery freezer warm since open, 33� | COMP | Tri Borough Mechanical | 12/30/2022 07:21 AM | 12/30/2022 01:24 PM | 12/30/2022 03:09 PM | 1 | 1.75 | \$290.25 |
| 388404 | 0427 | REFR | DEM | B | HT | 0427-WC-02 | WC-2 not holding temp, reading 57�F | CLSD | CHARTIERS VLY REFRIGERATION | 12/30/2022 08:38 AM | 12/30/2022 05:55 PM | 12/30/2022 07:13 PM | 1 | 1.25 | 244.00 |
| 388410 | 104 | REFR | DEM | C | LK | RK-03 | Oil around fittings at compressor rack, likely leak<br>Store mgr on site until 4 | CLSD | Beltz Commercial Refrigeration | 12/30/2022 10:34 AM | 12/31/2022 11:16 AM | 12/31/2022 12:46 PM | 1 | 1.5 | \$270.50 |
| 388419 | 166 | REFR | DEM | A | ICE |   | GROCERY FREEZER STUCK IN DEFROST | CLSD | IN HOUSE | 12/30/2022 02:05 PM | 12/30/2022 08:24 PM | 12/30/2022 09:39 PM | 1 | 1.25 | \$0.00 |
| 388428 | 0376 | REFR | DEM | E | LKR | 0376-RK-01 | Leak detector going off, rack, customer complaint | CLSD | TRI-BOROUGH MECH | 12/30/2022 04:49 PM | 12/30/2022 06:06 PM | 12/30/2022 11:39 PM | 1 | 5.5 | 721.50 |
| 388434 | 48 | REFR | DEM | B | CP | 0048-RK-01 | Rack RK-1 comp short cycling | CLSD | CHARTIERS VLY REFRIGERATION | 12/30/2022 04:55 PM | 12/31/2022 07:13 AM | 12/31/2022 09:31 AM | 1 | 2.25 | \$368.00 |
| 388435 | 197 | REFR | DEM | B | CP | 0197-WC-03 | MEAT COOLER COMP SHORT CYCLING | COMP | BRANNOCK MAINT | 12/31/2022 02:17 AM | 12/31/2022 09:34 AM | 12/31/2022 11:31 AM | 1 | 1.75 | \$0.00 |
| 388441 | 0069 | REFR | PM | D | PM | 0069-WC-03 | Semi-annual PM - walk-in cooler | CLSD | MONONGAHELA REFRIGERATION | 12/31/2022 06:00 AM | 01/07/2023 10:01 AM | 01/07/2023 11:49 AM | 1 | 1.75 | \$313.00 |
| 388449 | 188 | REFR | PM | D | PM | 0188-WC-04 | Semi-annual PM - walk-in cooler | CLSD | Laurel Ridge Cooling Co. | 12/31/2022 06:00 AM | 01/02/2023 10:48 AM | 01/02/2023 01:33 PM | 1 | 2.75 | 416.25 |
| 388451 | 381 | REFR | PM | D | PM | 0381-WC-04 | Semi-annual PM - walk-in cooler | CLSD | Beltz Commercial Refrigeration | 12/31/2022 06:00 AM | 01/02/2023 12:57 PM | 01/02/2023 02:54 PM | 1 | 1.75 | \$300.75 |
| 388456 | 252 | REFR | DEM | B | HT | 0252-PC-3 | SMALL CASE WON'T COME DOWN BELOW 50 | CLSD | TRIBORO MECHANICAL | 12/31/2022 06:21 AM | 12/31/2022 02:38 PM | 01/01/2023 04:47 PM | 2 | 2.75 | \$494.25 |
| 388458 | 902 | REFR | DEM | A | OTH | 0902-RK-02 | RACK NOT WORKING | VOID | Monongahela Refrigeration Services, Inc. | 12/31/2022 06:34 AM | 01/01/1900 12:00 AM | 01/01/1900 12:00 AM | 0 |   |   |
| 388462 | 174 | REFR | DEM | C | ICE | 0174-RF-01 | ICE BUILD UP ON FLOOR AND COIL, FROZEN DINNERS DOOR CASE. TECH WAS HERE LAST WEEK FOR SAME THING | CLSD | MON REFRIG | 12/31/2022 08:39 AM | 01/04/2023 12:37 PM | 01/04/2023 05:14 PM | 1 | 4.5 | 665.00 |
| 388463 | 188 | REFR | DEM | C | ICE | 188-DC-3 | Seafood service case stuck in defrost | CLSD | INHOUSE | 12/31/2022 08:42 AM | 01/03/2023 12:27 PM | 01/03/2023 01:45 PM | 1 | 1.25 | 0.00 |
| 388470 | 0319 | REFR | DEM | B | WARM | 0319-MD-06 | LUNCHMEAT MULTIDECK RUNNING WARM - 44 DEG, PRODUCT PULLED. OK TO COME AFTER 6AM | COMP | BELTZ | 12/31/2022 11:15 AM | 12/31/2022 05:34 PM | 01/02/2022 08:33 AM | 2 | 5.25 | 813.25 |
| 388474 | 0166 | HVAC | DEM | D | HV |   | RTU 6 filter change and belt | CLSD | Yough Mechanical | 12/31/2022 07:52 PM | 01/02/2023 04:37 PM | 01/02/2023 07:07 PM | 1 | 2.5 | \$379.00 |
| 388478 | 252 | HVAC | DEM | C | HV | RTU-2 | Water dripping from ceiling vent, break room | COMP | Tri Borough Mechanical | 12/31/2022 10:47 PM | 01/03/2023 01:31 PM | 02/16/2023 12:37 PM | 2 | 3.5 | 580.50 |
| 388485 | 60 | REFR | PM | D | PM | 0060-WC-03 | Semi-annual PM - walk-in cooler | COMP | Tri Borough Mechanical | 01/01/2023 06:00 AM | 01/05/2023 03:03 PM | 01/05/2023 06:03 PM | 1 | 3 | 434.00 |
| 388490 | 0190 | REFR | PM | D | PM | O190-RK-02 | Quarterly PM - compressor rack | CLSD | Beltz Commercial Refrigeration | 01/01/2023 06:00 AM | 01/08/2023 08:31 AM | 01/08/2023 10:46 AM | 1 | 2.25 | 361.25 |
| 388494 | 234 | REFR | PM | D | PM | 0234-RK-02 | Quarterly PM - compressor rack | CANC |   | 01/01/2023 06:00 AM | 01/01/1900 12:00 AM | 01/01/1900 12:00 AM | 0 |   |   |
| 388498 | 0278 | REFR | PM | D | PM | 0278-WC-04 | Semi-annual PM - walk-in cooler | CLSD | CV REFRIG &amp; ICE | 01/01/2023 06:00 AM | 01/07/2023 01:08 PM | 01/07/2023 01:38 PM | 1 | 0.5 | 151.00 |
| 388501 | 0329 | REFR | PM | D | PM | 0329-RK-03 | Quarterly PM - compressor rack | CLSD | MON REFRIG | 01/01/2023 06:00 AM | 01/06/2022 09:30 AM | 01/06/2022 12:30 PM | 1 | 3 | 473.00 |
| 388503 | 0902 | REFR | PM | D | PM | 0902 WC 01 | Semi-annual PM - walk-in cooler | COMP | MONONGAHELA REFRIDGERATION | 01/01/2023 06:00 AM | 01/08/2023 10:17 AM | 01/08/2023 11:54 AM | 1 | 1.5 | 281.00 |
| 388506 | 174 | REFR | DEM | D | fn | 0174-DC-03 | SEAFOOD SERVICE CASE FAN BLADE HITTING SHROUD | CLSD | In-House | 01/01/2023 07:33 AM | 01/05/2023 07:28 AM | 01/06/2023 11:12 AM | 2 | 4:15 | 0.00 |
| 388515 | 60 | REFR | DEM | C | H2O | 0060-WC-01 | Drain line backed up at dairy cooler | CLSD | TRIBORO MECHANICAL | 01/01/2023 09:03 AM | 01/07/2023 01:06 PM | 01/07/2023 03:03 PM | 1 | 1.75 | 290.25 |

… (6,965 more rows and more columns in the original file)

## refrig\_asset\_register.xlsx

[Open the file](inputs/refrig_asset_register.xlsx) · Excel workbook, 89 KB

**Sheet: Assets**

| asset\_id | store\_no | type\_code | asset\_type | location | manufacturer | serial\_no | install\_date | refrigerant | charge\_lb | rack\_id | status | retired\_date |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0048-RK-01 | 0048 | RK | Compressor rack | Rack A - low temp | Hillphoenix | HI07566379 | 2007-10-26 | R-22 | 725 |   | Active |   |
| 0048-RK-02 | 0048 | RK | Compressor rack | Rack B - medium temp | Hussmann | HU11983686 | 2011-10-13 | R-404A | 1275 |   | Active |   |
| 0048-RK-03 | 0048 | RK | Compressor rack | Rack C - medium temp | Hillphoenix | HI06996998 | 2006-02-27 | R-404A | 1650 |   | Active |   |
| 0048-WC-01 | 0048 | WC | Walk-in cooler | Dairy cooler | Kolpak | KO22302048 | 2022-01-04 | R-448A | 21 |   | Active |   |
| 0048-WC-02 | 0048 | WC | Walk-in cooler | Produce cooler | Bally | BA04463781 | 2004-07-27 | R-449A | 14 |   | Active |   |
| 0048-WC-03 | 0048 | WC | Walk-in cooler | Meat cooler | Kolpak | KO10869742 | 2010-06-23 | R-449A | 19 |   | Active |   |
| 0048-WC-04 | 0048 | WC | Walk-in cooler | Deli cooler | Kolpak | KO20278215 | 2020-10-04 | R-448A | 24 |   | Active |   |
| 0048-WF-01 | 0048 | WF | Walk-in freezer | Grocery freezer | Kolpak | KO18743604 | 2018-10-28 | R-448A | 30.5 |   | Active |   |
| 0048-WF-02 | 0048 | WF | Walk-in freezer | Bakery freezer | Heatcraft | HE14135116 | 2014-11-06 | R-449A | 26 |   | Active |   |
| 0048-WF-03 | 0048 | WF | Walk-in freezer | Meat freezer | Kolpak | KO15117785 | 2015-09-07 | R-448A | 24.5 |   | Active |   |
| 0048-MD-01 | 0048 | MD | Multideck case | Dairy | Hillphoenix | HI22525981 | 2022-05-01 | R-404A |   | 0048-RK-02 | Active |   |
| 0048-MD-02 | 0048 | MD | Multideck case | Dairy | Hillphoenix | HI04821271 | 2004-08-06 | R-404A |   | 0048-RK-02 | Active |   |
| 0048-MD-03 | 0048 | MD | Multideck case | Packaged meat | Hillphoenix | HI11238718 | 2011-07-15 | R-404A |   | 0048-RK-02 | Active |   |
| 0048-MD-04 | 0048 | MD | Multideck case | Produce wet rack | Hussmann | HU18595781 | 2018-03-22 | R-404A |   | 0048-RK-02 | Active |   |
| 0048-MD-05 | 0048 | MD | Multideck case | Beverage | Hussmann | HU22254837 | 2022-06-09 | R-404A |   | 0048-RK-02 | Active |   |
| 0048-MD-06 | 0048 | MD | Multideck case | Lunchmeat | Kysor Warren | KY12601349 | 2012-02-15 | R-404A |   | 0048-RK-02 | Active |   |
| 0048-MD-07 | 0048 | MD | Multideck case | Cheese | Hillphoenix | HI04433840 | 2004-05-13 | R-404A |   | 0048-RK-02 | Active |   |
| 0048-MD-08 | 0048 | MD | Multideck case | Juice | Hillphoenix | HI20878911 | 2020-03-04 | R-404A |   | 0048-RK-02 | Active |   |
| 0048-MD-09 | 0048 | MD | Multideck case | Yogurt | Hillphoenix | HI06610516 | 2006-08-09 | R-404A |   | 0048-RK-02 | Active |   |
| 0048-MD-10 | 0048 | MD | Multideck case | Packaged salad | Hussmann | HU19141810 | 2019-04-22 | R-404A |   | 0048-RK-02 | Active |   |
| 0048-RF-01 | 0048 | RF | Reach-in freezer doors | Frozen dinners | Anthony | AN05223010 | 2005-06-07 | R-22 |   | 0048-RK-01 | Active |   |
| 0048-RF-02 | 0048 | RF | Reach-in freezer doors | Ice cream | Hussmann | HU15621823 | 2015-09-23 | R-22 |   | 0048-RK-01 | Active |   |
| 0048-RF-03 | 0048 | RF | Reach-in freezer doors | Frozen veg | Anthony | AN19785795 | 2019-04-24 | R-22 |   | 0048-RK-01 | Active |   |
| 0048-RF-04 | 0048 | RF | Reach-in freezer doors | Frozen pizza | Hussmann | HU23987534 | 2023-01-09 | R-22 |   | 0048-RK-01 | Active |   |
| 0048-RF-05 | 0048 | RF | Reach-in freezer doors | Frozen breakfast | Hussmann | HU20170706 | 2020-04-23 | R-22 |   | 0048-RK-01 | Active |   |
| 0048-RF-06 | 0048 | RF | Reach-in freezer doors | Ice cream novelties | Hussmann | HU06966678 | 2006-04-05 | R-22 |   | 0048-RK-01 | Active |   |
| 0048-IC-01 | 0048 | IC | Island case | Frozen seafood | Hussmann | HU22128386 | 2022-12-28 | R-22 |   | 0048-RK-01 | Active |   |
| 0048-IC-02 | 0048 | IC | Island case | Holiday turkey | Hillphoenix | HI14582796 | 2014-03-14 | R-22 |   | 0048-RK-01 | Retired | 2025-11-01 |
| 0048-DC-01 | 0048 | DC | Service deli case | Deli meats | Hussmann | HU02444156 | 2002-04-25 | R-404A |   | 0048-RK-02 | Active |   |
| 0048-DC-02 | 0048 | DC | Service deli case | Prepared foods | Structural Concepts | ST07236253 | 2007-07-07 | R-404A |   | 0048-RK-02 | Active |   |
| 0048-DC-03 | 0048 | DC | Service deli case | Seafood | Hussmann | HU25215426 | 2025-12-16 | R-404A |   | 0048-RK-02 | Active |   |
| 0048-PC-01 | 0048 | PC | Self-contained case | Front-end beverage | Beverage-Air | BE16173185 | 2016-12-23 | R-134a | 2.41 |   | Active |   |
| 0048-PC-02 | 0048 | PC | Self-contained case | Grab and go | True | TR09814938 | 2009-01-11 | R-404A | 1.55 |   | Active |   |
| 0048-PC-03 | 0048 | PC | Self-contained case | Sushi | Beverage-Air | BE19784537 | 2019-01-04 | R-134a | 3.43 |   | Active |   |
| 0048-IM-01 | 0048 | IM | Ice machine | Seafood ice | Scotsman | SC11430562 | 2011-05-10 | R-404A | 3.04 |   | Active |   |
| 0048-IM-02 | 0048 | IM | Ice machine | Deli ice | Hoshizaki | HO14553499 | 2014-10-26 | R-404A | 3.83 |   | Active |   |
| 0060-RK-01 | 0060 | RK | Compressor rack | Rack A - low temp | Kysor Warren | KY18499073 | 2018-12-09 | R-407A | 1275 |   | Active |   |
| 0060-RK-02 | 0060 | RK | Compressor rack | Rack B - medium temp | Kysor Warren | KY20465551 | 2020-11-13 | R-449A | 1475 |   | Active |   |
| 0060-WC-01 | 0060 | WC | Walk-in cooler | Dairy cooler | Heatcraft | HE12500469 | 2012-10-12 | R-449A | 18 |   | Active |   |
| 0060-WC-02 | 0060 | WC | Walk-in cooler | Produce cooler | Kolpak | KO25450777 | 2025-05-18 | R-448A | 16.5 |   | Active |   |
| 0060-WC-03 | 0060 | WC | Walk-in cooler | Meat cooler | Heatcraft | HE17997740 | 2017-07-07 | R-449A | 23.5 |   | Active |   |
| 0060-WF-01 | 0060 | WF | Walk-in freezer | Grocery freezer | Heatcraft | HE03733940 | 2003-05-21 | R-449A | 29.5 |   | Active |   |
| 0060-WF-02 | 0060 | WF | Walk-in freezer | Bakery freezer | Bally | BA06475785 | 2006-01-19 | R-449A | 22.5 |   | Active |   |
| 0060-WF-03 | 0060 | WF | Walk-in freezer | Meat freezer | Bally | BA14289808 | 2014-12-08 | R-449A | 18.5 |   | Active |   |
| 0060-MD-01 | 0060 | MD | Multideck case | Dairy | Hillphoenix | HI17917398 | 2017-11-26 | R-449A |   | 0060-RK-02 | Active |   |
| 0060-MD-02 | 0060 | MD | Multideck case | Dairy | Hillphoenix | HI02740230 | 2002-11-09 | R-449A |   | 0060-RK-02 | Active |   |
| 0060-MD-03 | 0060 | MD | Multideck case | Packaged meat | Hussmann | HU21146079 | 2021-05-11 | R-449A |   | 0060-RK-02 | Active |   |
| 0060-MD-04 | 0060 | MD | Multideck case | Produce wet rack | Kysor Warren | KY23941389 | 2023-04-26 | R-449A |   | 0060-RK-02 | Active |   |
| 0060-MD-05 | 0060 | MD | Multideck case | Beverage | Hussmann | HU05547320 | 2005-12-09 | R-449A |   | 0060-RK-02 | Active |   |
| 0060-MD-06 | 0060 | MD | Multideck case | Lunchmeat | Hussmann | HU05766941 | 2005-04-23 | R-449A |   | 0060-RK-02 | Active |   |
| 0060-RF-01 | 0060 | RF | Reach-in freezer doors | Frozen dinners | Anthony | AN10691855 | 2010-05-05 | R-407A |   | 0060-RK-01 | Active |   |
| 0060-RF-02 | 0060 | RF | Reach-in freezer doors | Ice cream | Hillphoenix | HI10192534 | 2010-06-17 | R-407A |   | 0060-RK-01 | Active |   |
| 0060-RF-03 | 0060 | RF | Reach-in freezer doors | Frozen veg | Anthony | AN22979274 | 2022-05-10 | R-407A |   | 0060-RK-01 | Active |   |
| 0060-RF-04 | 0060 | RF | Reach-in freezer doors | Frozen pizza | Anthony | AN04860708 | 2004-05-23 | R-407A |   | 0060-RK-01 | Active |   |
| 0060-RF-05 | 0060 | RF | Reach-in freezer doors | Frozen breakfast | Hussmann | HU14642894 | 2014-01-24 | R-407A |   | 0060-RK-01 | Active |   |
| 0060-IC-01 | 0060 | IC | Island case | Frozen seafood | Hussmann | HU16710754 | 2016-05-10 | R-407A |   | 0060-RK-01 | Active |   |
| 0060-IC-02 | 0060 | IC | Island case | Holiday turkey | Hillphoenix | HI18801215 | 2018-02-08 | R-407A |   | 0060-RK-01 | Active |   |
| 0060-DC-01 | 0060 | DC | Service deli case | Deli meats | Structural Concepts | ST09824656 | 2009-03-05 | R-449A |   | 0060-RK-02 | Active |   |
| 0060-DC-02 | 0060 | DC | Service deli case | Prepared foods | Structural Concepts | ST08148401 | 2008-04-24 | R-449A |   | 0060-RK-02 | Active |   |

… (1,263 more rows in the original file)

## store\_list.csv

[Open the file](inputs/store_list.csv) · CSV table, 3 KB

| store\_no | store\_name | county | state | region | open\_date | sales\_sqft | former\_store\_no | renumber\_date |
|---|---|---|---|---|---|---|---|---|
| 0048 | Monroeville | Allegheny | PA | Pittsburgh South | 1972-11-11 | 62300 |   |   |
| 0060 | Lawrenceville | Allegheny | PA | Pittsburgh South | 1972-08-24 | 33700 |   |   |
| 0069 | North Versailles | Allegheny | PA | Pittsburgh South | 1985-04-02 | 73000 |   |   |
| 0079 | Charleroi | Washington | PA | Pittsburgh South | 2014-09-23 | 37600 |   |   |
| 0081 | South Side | Allegheny | PA | Pittsburgh South | 1999-04-08 | 86500 |   |   |
| 0085 | North Huntingdon | Westmoreland | PA | Pittsburgh South | 2011-04-12 | 47300 |   |   |
| 0102 | Peters Twp | Washington | PA | Pittsburgh South | 1981-04-13 | 76500 |   |   |
| 0104 | Whitehall | Allegheny | PA | Pittsburgh South | 2015-12-06 | 36400 |   |   |
| 0126 | Crafton | Allegheny | PA | Pittsburgh South | 1977-08-17 | 61300 |   |   |
| 0153 | Squirrel Hill | Allegheny | PA | Pittsburgh South | 2000-09-15 | 84900 |   |   |
| 0156 | Brentwood | Allegheny | PA | Pittsburgh South | 2018-04-25 | 51800 |   |   |
| 0166 | Robinson Twp | Allegheny | PA | Pittsburgh South | 1990-03-02 | 78900 |   |   |
| 0174 | Bridgeville | Allegheny | PA | Pittsburgh South | 1988-04-09 | 86000 |   |   |
| 0188 | Greensburg | Westmoreland | PA | Pittsburgh South | 1977-02-16 | 82800 |   |   |
| 0190 | Canonsburg | Washington | PA | Pittsburgh South | 2009-08-04 | 53100 |   |   |
| 0197 | West Mifflin | Allegheny | PA | Pittsburgh South | 1974-01-28 | 72500 |   |   |
| 0210 | Coraopolis | Allegheny | PA | Pittsburgh South | 1973-10-06 | 82800 |   |   |
| 0224 | Carnegie | Allegheny | PA | Pittsburgh South | 1991-06-20 | 35600 |   |   |
| 0231 | Jeannette | Westmoreland | PA | Pittsburgh South | 1998-01-28 | 75400 |   |   |
| 0234 | Upper St. Clair | Allegheny | PA | Pittsburgh South | 1998-09-17 | 39700 |   |   |
| 0252 | Latrobe | Westmoreland | PA | Pittsburgh South | 2017-05-26 | 38500 |   |   |
| 0270 | McMurray | Washington | PA | Pittsburgh South | 1998-11-17 | 49800 |   |   |
| 0278 | Mt. Lebanon | Allegheny | PA | Pittsburgh South | 1998-10-05 | 56000 |   |   |
| 0296 | Penn Hills | Allegheny | PA | Pittsburgh South | 1981-04-21 | 42700 |   |   |
| 0298 | Waynesburg | Greene | PA | Pittsburgh South | 1999-05-14 | 48900 |   |   |
| 0307 | White Oak | Allegheny | PA | Pittsburgh South | 1969-10-20 | 73000 |   |   |
| 0308 | Moon Twp | Allegheny | PA | Pittsburgh South | 1971-10-15 | 72000 |   |   |
| 0319 | McKeesport | Allegheny | PA | Pittsburgh South | 1977-06-26 | 33300 |   |   |
| 0321 | Munhall | Allegheny | PA | Pittsburgh South | 2014-10-07 | 43000 |   |   |
| 0329 | Murrysville | Westmoreland | PA | Pittsburgh South | 1990-05-16 | 39600 |   |   |
| 0330 | Washington | Washington | PA | Pittsburgh South | 1972-09-10 | 65200 |   |   |
| 0335 | East Liberty | Allegheny | PA | Pittsburgh South | 1993-05-14 | 46800 |   |   |
| 0345 | Monongahela | Washington | PA | Pittsburgh South | 2013-07-21 | 71800 |   |   |
| 0351 | Plum | Allegheny | PA | Pittsburgh South | 1970-12-28 | 72000 |   |   |
| 0366 | Bethel Park | Allegheny | PA | Pittsburgh South | 1990-12-27 | 67600 |   |   |
| 0376 | Belle Vernon | Westmoreland | PA | Pittsburgh South | 1970-01-19 | 34000 |   |   |
| 0381 | Pleasant Hills | Allegheny | PA | Pittsburgh South | 1992-07-23 | 38400 |   |   |
| 0427 | Dormont | Allegheny | PA | Pittsburgh South | 1985-03-09 | 83700 |   |   |
| 0438 | Green Tree | Allegheny | PA | Pittsburgh South | 1974-04-09 | 49500 |   |   |
| 0439 | Irwin | Westmoreland | PA | Pittsburgh South | 2005-06-11 | 47000 |   |   |
| 0461 | Connellsville | Fayette | PA | Pittsburgh South | 1994-05-11 | 41200 | 0902 | 2024-02-05 |
| 0466 | Uniontown | Fayette | PA | Pittsburgh South | 2001-09-19 | 47800 | 0905 | 2024-02-05 |

## storeserve\_visit\_export.csv

[Open the file](inputs/storeserve_visit_export.csv) · CSV table, 517 KB

| Work Order # | Legacy Ref | Store | Trade | Type | Priority | Category | Asset Tag | Description | Status | Created (UTC) | Completed (UTC) | Provider ID | Visit # | Check In (UTC) | Check Out (UTC) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1000001 | 418232 | 0366 | HVAC | Reactive | P4 - Scheduled | HVAC |   | Thermostat blank in deli prep | Invoiced | 2025-06-01T06:00:00Z | 2025-06-04T13:42:59Z | V-137 | 1 | 2025-02-06T15:59:03Z | 2025-02-06T17:47:00Z |
| 1000001 | 418232 | 0366 | HVAC | Reactive | P4 - Scheduled | HVAC |   | Thermostat blank in deli prep | Invoiced | 2025-06-01T06:00:00Z | 2025-06-04T13:42:59Z | V-137 | 2 | 2025-04-01T15:32:44Z | 2025-04-01T18:32:00Z |
| 1000001 | 418232 | 0366 | HVAC | Reactive | P4 - Scheduled | HVAC |   | Thermostat blank in deli prep | Invoiced | 2025-06-01T06:00:00Z | 2025-06-04T13:42:59Z | V-137 | 3 | 2025-04-06T16:58:55Z | 2025-04-06T19:25:00Z |
| 1000001 | 418232 | 0366 | HVAC | Reactive | P4 - Scheduled | HVAC |   | Thermostat blank in deli prep | Invoiced | 2025-06-01T06:00:00Z | 2025-06-04T13:42:59Z | V-137 | 4 | 2025-06-04T11:12:57Z | 2025-06-04T13:42:00Z |
| 1000002 | 419977 | 0081 | Refrigeration | Reactive | P4 - Scheduled | Icing / Defrost | 0081-WF-01 | GROCERY FREEZER STUCK IN DEFROST | Invoiced | 2025-06-01T06:00:00Z | 2025-06-07T17:03:59Z | V-118 | 1 | 2025-03-26T15:48:32Z | 2025-03-26T17:03:00Z |
| 1000002 | 419977 | 0081 | Refrigeration | Reactive | P4 - Scheduled | Icing / Defrost | 0081-WF-01 | GROCERY FREEZER STUCK IN DEFROST | Invoiced | 2025-06-01T06:00:00Z | 2025-06-07T17:03:59Z | V-118 | 2 | 2025-03-29T12:50:11Z | 2025-03-29T14:23:00Z |
| 1000002 | 419977 | 0081 | Refrigeration | Reactive | P4 - Scheduled | Icing / Defrost | 0081-WF-01 | GROCERY FREEZER STUCK IN DEFROST | Invoiced | 2025-06-01T06:00:00Z | 2025-06-07T17:03:59Z | V-118 | 3 | 2025-03-30T11:27:56Z | 2025-03-30T15:24:00Z |
| 1000002 | 419977 | 0081 | Refrigeration | Reactive | P4 - Scheduled | Icing / Defrost | 0081-WF-01 | GROCERY FREEZER STUCK IN DEFROST | Invoiced | 2025-06-01T06:00:00Z | 2025-06-07T17:03:59Z | V-118 | 4 | 2025-06-07T14:11:10Z | 2025-06-07T17:03:00Z |
| 1000003 | 420357 | 0166 | Refrigeration | Reactive | P3 - Routine | Compressor | 0166-PC-03 | SUSHI SMALL CASE DOWN ON HIGH HEAD PRESSURE. TECH WAS HERE LAST WEEK FOR SAME THING | Invoiced | 2025-06-01T06:00:00Z | 2025-06-03T16:39:59Z | V-131 | 1 | 2025-03-31T14:35:05Z | 2025-03-31T15:53:00Z |
| 1000003 | 420357 | 0166 | Refrigeration | Reactive | P3 - Routine | Compressor | 0166-PC-03 | SUSHI SMALL CASE DOWN ON HIGH HEAD PRESSURE. TECH WAS HERE LAST WEEK FOR SAME THING | Invoiced | 2025-06-01T06:00:00Z | 2025-06-03T16:39:59Z | V-131 | 2 | 2025-04-02T12:42:53Z | 2025-04-02T13:45:00Z |
| 1000003 | 420357 | 0166 | Refrigeration | Reactive | P3 - Routine | Compressor | 0166-PC-03 | SUSHI SMALL CASE DOWN ON HIGH HEAD PRESSURE. TECH WAS HERE LAST WEEK FOR SAME THING | Invoiced | 2025-06-01T06:00:00Z | 2025-06-03T16:39:59Z | V-131 | 3 | 2025-06-03T15:47:22Z | 2025-06-03T16:39:00Z |
| 1000004 | 420797 | 0345 | HVAC | Reactive | P3 - Routine | HVAC |   | Thermostat blank in deli prep | Invoiced | 2025-06-01T06:00:00Z | 2025-06-04T15:03:59Z | V-137 | 1 | 2025-04-09T13:50:08Z | 2025-04-09T16:20:00Z |
| 1000004 | 420797 | 0345 | HVAC | Reactive | P3 - Routine | HVAC |   | Thermostat blank in deli prep | Invoiced | 2025-06-01T06:00:00Z | 2025-06-04T15:03:59Z | V-137 | 2 | 2025-05-24T14:45:25Z | 2025-05-24T16:48:00Z |
| 1000004 | 420797 | 0345 | HVAC | Reactive | P3 - Routine | HVAC |   | Thermostat blank in deli prep | Invoiced | 2025-06-01T06:00:00Z | 2025-06-04T15:03:59Z | V-137 | 3 | 2025-06-04T13:30:58Z | 2025-06-04T15:03:00Z |
| 1000005 | 420852 | 0381 | Refrigeration | Reactive | P4 - Scheduled | Controls / Alarm | 0381-RK-03 | MOTOR ROOM RACK ALARMING, NO ONE CAN CLEAR IT | Invoiced | 2025-06-01T06:00:00Z | 2025-07-06T18:39:59Z | V-118 | 1 | 2025-04-12T11:47:52Z | 2025-04-12T14:02:00Z |
| 1000005 | 420852 | 0381 | Refrigeration | Reactive | P4 - Scheduled | Controls / Alarm | 0381-RK-03 | MOTOR ROOM RACK ALARMING, NO ONE CAN CLEAR IT | Invoiced | 2025-06-01T06:00:00Z | 2025-07-06T18:39:59Z | V-118 | 2 | 2025-06-06T16:37:27Z | 2025-06-06T18:10:00Z |
| 1000005 | 420852 | 0381 | Refrigeration | Reactive | P4 - Scheduled | Controls / Alarm | 0381-RK-03 | MOTOR ROOM RACK ALARMING, NO ONE CAN CLEAR IT | Invoiced | 2025-06-01T06:00:00Z | 2025-07-06T18:39:59Z | V-118 | 3 | 2025-07-06T17:02:34Z | 2025-07-06T18:39:00Z |
| 1000006 | 421117 | 0166 | Refrigeration | Reactive | P3 - Routine | Other | 0166-IM-01 | ICE MAKER IM-01 NOT WORKING | Invoiced | 2025-06-01T06:00:00Z | 2025-06-17T17:26:59Z | V-131 | 1 | 2025-04-18T17:54:53Z | 2025-04-18T19:42:00Z |
| 1000006 | 421117 | 0166 | Refrigeration | Reactive | P3 - Routine | Other | 0166-IM-01 | ICE MAKER IM-01 NOT WORKING | Invoiced | 2025-06-01T06:00:00Z | 2025-06-17T17:26:59Z | V-131 | 2 | 2025-06-17T16:26:57Z | 2025-06-17T17:26:00Z |
| 1000007 | 421179 | 0234 | Refrigeration | Reactive | P4 - Scheduled | Case Lighting |   | Frozen breakfast door case half the lights are out | Invoiced | 2025-06-01T06:00:00Z | 2025-06-18T16:45:59Z | V-112 | 1 | 2025-04-24T18:16:43Z | 2025-04-24T19:34:00Z |
| 1000007 | 421179 | 0234 | Refrigeration | Reactive | P4 - Scheduled | Case Lighting |   | Frozen breakfast door case half the lights are out | Invoiced | 2025-06-01T06:00:00Z | 2025-06-18T16:45:59Z | V-112 | 2 | 2025-04-27T18:13:59Z | 2025-04-27T20:55:00Z |
| 1000007 | 421179 | 0234 | Refrigeration | Reactive | P4 - Scheduled | Case Lighting |   | Frozen breakfast door case half the lights are out | Invoiced | 2025-06-01T06:00:00Z | 2025-06-18T16:45:59Z | V-112 | 3 | 2025-06-14T12:22:07Z | 2025-06-14T14:14:00Z |
| 1000007 | 421179 | 0234 | Refrigeration | Reactive | P4 - Scheduled | Case Lighting |   | Frozen breakfast door case half the lights are out | Invoiced | 2025-06-01T06:00:00Z | 2025-06-18T16:45:59Z | V-112 | 4 | 2025-06-18T15:45:34Z | 2025-06-18T16:45:00Z |
| 1000008 | 421678 | 0197 | Refrigeration | Reactive | P3 - Routine | Not Holding Temp | 0197-RF-01 | Frozen dinners door case at 20F and climbing | Invoiced | 2025-06-01T06:00:00Z | 2025-06-09T17:42:59Z | V-100 | 1 | 2025-05-04T16:44:41Z | 2025-05-04T17:44:00Z |
| 1000008 | 421678 | 0197 | Refrigeration | Reactive | P3 - Routine | Not Holding Temp | 0197-RF-01 | Frozen dinners door case at 20F and climbing | Invoiced | 2025-06-01T06:00:00Z | 2025-06-09T17:42:59Z | V-100 | 2 | 2025-06-09T16:12:13Z | 2025-06-09T17:42:00Z |
| 1000009 | 421798 | 0335 | Refrigeration | Reactive | P1 - Emergency | Not Holding Temp | 0335-MD-10 | Packaged salad case at 48F and climbing | Invoiced | 2025-06-01T06:00:00Z | 2025-06-28T20:11:59Z | V-112 | 1 | 2025-05-06T13:18:22Z | 2025-05-06T15:03:00Z |
| 1000009 | 421798 | 0335 | Refrigeration | Reactive | P1 - Emergency | Not Holding Temp | 0335-MD-10 | Packaged salad case at 48F and climbing | Invoiced | 2025-06-01T06:00:00Z | 2025-06-28T20:11:59Z | V-112 | 2 | 2025-06-28T19:41:52Z | 2025-06-28T20:11:00Z |
| 1000010 | 421823 | 0252 | Refrigeration | Reactive | P3 - Routine | Other | 0252-RK-02 | Move shelf standards on rack RK02 per reset. Tech was here last week for same thing | Invoiced | 2025-06-01T06:00:00Z | 2025-06-01T21:13:59Z | V-123 | 1 | 2025-05-10T14:23:56Z | 2025-05-10T18:41:00Z |
| 1000010 | 421823 | 0252 | Refrigeration | Reactive | P3 - Routine | Other | 0252-RK-02 | Move shelf standards on rack RK02 per reset. Tech was here last week for same thing | Invoiced | 2025-06-01T06:00:00Z | 2025-06-01T21:13:59Z | V-123 | 2 | 2025-06-01T16:51:37Z | 2025-06-01T21:13:00Z |
| 1000011 | 421867 | 0224 | Refrigeration | Reactive | P2 - Same Day | Not Holding Temp | 0224-WC-05 | COOLER AT 53F AND CLIMBING | Cancelled | 2025-06-01T06:00:00Z |   | V-123 | 1 | 2025-05-08T18:33:53Z | 2025-05-08T20:36:00Z |
| 1000012 | 421890 | 0234 | HVAC | Reactive | P2 - Same Day | HVAC |   | RTU 2 not cooling | Invoiced | 2025-06-01T06:00:00Z | 2025-06-26T14:00:59Z | V-137 | 1 | 2025-05-09T10:55:24Z | 2025-05-09T11:58:00Z |
| 1000012 | 421890 | 0234 | HVAC | Reactive | P2 - Same Day | HVAC |   | RTU 2 not cooling | Invoiced | 2025-06-01T06:00:00Z | 2025-06-26T14:00:59Z | V-137 | 2 | 2025-05-12T15:26:08Z | 2025-05-12T17:08:00Z |
| 1000012 | 421890 | 0234 | HVAC | Reactive | P2 - Same Day | HVAC |   | RTU 2 not cooling | Invoiced | 2025-06-01T06:00:00Z | 2025-06-26T14:00:59Z | V-137 | 3 | 2025-06-16T16:07:52Z | 2025-06-16T17:55:00Z |
| 1000012 | 421890 | 0234 | HVAC | Reactive | P2 - Same Day | HVAC |   | RTU 2 not cooling | Invoiced | 2025-06-01T06:00:00Z | 2025-06-26T14:00:59Z | V-137 | 4 | 2025-06-26T13:15:35Z | 2025-06-26T14:00:00Z |
| 1000013 | 421911 | 0188 | Refrigeration | Reactive | P3 - Routine | Fan / Motor | 0188-WC-01 | Dairy cooler fan not spinning | Invoiced | 2025-06-01T06:00:00Z | 2025-07-20T15:07:59Z | V-131 | 1 | 2025-05-10T12:05:36Z | 2025-05-10T13:47:00Z |
| 1000013 | 421911 | 0188 | Refrigeration | Reactive | P3 - Routine | Fan / Motor | 0188-WC-01 | Dairy cooler fan not spinning | Invoiced | 2025-06-01T06:00:00Z | 2025-07-20T15:07:59Z | V-131 | 2 | 2025-06-06T13:22:05Z | 2025-06-06T13:52:00Z |
| 1000013 | 421911 | 0188 | Refrigeration | Reactive | P3 - Routine | Fan / Motor | 0188-WC-01 | Dairy cooler fan not spinning | Invoiced | 2025-06-01T06:00:00Z | 2025-07-20T15:07:59Z | V-131 | 3 | 2025-07-20T13:37:06Z | 2025-07-20T15:07:00Z |
| 1000014 | 421912 | 0081 | Refrigeration | Reactive | P1 - Emergency | Compressor | 0081-WC-02 | PRODUCE COOLER DOWN ON HIGH HEAD PRESSURE | Invoiced | 2025-06-01T06:00:00Z | 2025-06-28T17:58:59Z | V-140 | 1 | 2025-05-09T15:44:25Z | 2025-05-09T19:14:00Z |
| 1000014 | 421912 | 0081 | Refrigeration | Reactive | P1 - Emergency | Compressor | 0081-WC-02 | PRODUCE COOLER DOWN ON HIGH HEAD PRESSURE | Invoiced | 2025-06-01T06:00:00Z | 2025-06-28T17:58:59Z | V-140 | 2 | 2025-06-28T16:40:27Z | 2025-06-28T17:58:00Z |
| 1000015 | 422036 | 0351 | Refrigeration | Reactive | P2 - Same Day | Refrigerant Leak |   | Leak detector going off, RK01 | Invoiced | 2025-06-01T06:00:00Z | 2025-08-16T16:50:59Z | V-118 | 1 | 2025-05-13T20:49:24Z | 2025-05-13T22:34:00Z |
| 1000015 | 422036 | 0351 | Refrigeration | Reactive | P2 - Same Day | Refrigerant Leak |   | Leak detector going off, RK01 | Invoiced | 2025-06-01T06:00:00Z | 2025-08-16T16:50:59Z | V-118 | 2 | 2025-08-16T12:20:13Z | 2025-08-16T16:50:00Z |
| 1000016 | 422073 | 0376 | Refrigeration | Reactive | P4 - Scheduled | Other | 0376-MD-06 | Wall case bumper came off | Invoiced | 2025-06-01T06:00:00Z | 2025-07-08T14:33:59Z | V-123 | 1 | 2025-05-18T12:14:42Z | 2025-05-18T13:17:00Z |
| 1000016 | 422073 | 0376 | Refrigeration | Reactive | P4 - Scheduled | Other | 0376-MD-06 | Wall case bumper came off | Invoiced | 2025-06-01T06:00:00Z | 2025-07-08T14:33:59Z | V-123 | 2 | 2025-07-08T11:48:31Z | 2025-07-08T14:33:00Z |
| 1000017 | 422277 | 0427 | Refrigeration | Reactive | P3 - Routine | Fan / Motor | 0427-RF-01 | 2 fans out, frozen dinners door case | Invoiced | 2025-06-01T06:00:00Z | 2025-06-05T16:25:59Z | V-140 | 1 | 2025-05-20T12:17:24Z | 2025-05-20T14:47:00Z |
| 1000017 | 422277 | 0427 | Refrigeration | Reactive | P3 - Routine | Fan / Motor | 0427-RF-01 | 2 fans out, frozen dinners door case | Invoiced | 2025-06-01T06:00:00Z | 2025-06-05T16:25:59Z | V-140 | 2 | 2025-06-05T15:03:32Z | 2025-06-05T16:25:00Z |
| 1000018 | 422375 | 0461 | HVAC | Reactive | P3 - Routine | HVAC |   | RTU 3 not cooling | Invoiced | 2025-06-01T06:00:00Z | 2025-06-28T19:12:59Z | V-123 | 1 | 2025-05-23T18:09:02Z | 2025-05-23T20:39:00Z |
| 1000018 | 422375 | 0461 | HVAC | Reactive | P3 - Routine | HVAC |   | RTU 3 not cooling | Invoiced | 2025-06-01T06:00:00Z | 2025-06-28T19:12:59Z | V-123 | 2 | 2025-06-28T15:42:18Z | 2025-06-28T19:12:00Z |
| 1000019 | 422427 | 0296 | HVAC | Reactive | P4 - Scheduled | HVAC |   | Thermostat blank in bakery | Invoiced | 2025-06-01T06:00:00Z | 2025-07-26T21:37:59Z | V-152 | 1 | 2025-05-30T16:13:44Z | 2025-05-30T19:28:00Z |
| 1000019 | 422427 | 0296 | HVAC | Reactive | P4 - Scheduled | HVAC |   | Thermostat blank in bakery | Invoiced | 2025-06-01T06:00:00Z | 2025-07-26T21:37:59Z | V-152 | 2 | 2025-07-22T16:23:41Z | 2025-07-22T17:53:00Z |
| 1000019 | 422427 | 0296 | HVAC | Reactive | P4 - Scheduled | HVAC |   | Thermostat blank in bakery | Invoiced | 2025-06-01T06:00:00Z | 2025-07-26T21:37:59Z | V-152 | 3 | 2025-07-26T17:22:08Z | 2025-07-26T21:37:00Z |
| 1000020 | 422437 | 0210 | Refrigeration | Reactive | P4 - Scheduled | Door / Gasket / Hardware | 0210-WF-01 | Hinge broke, grocery freezer | Invoiced | 2025-06-01T06:00:00Z | 2025-07-11T18:07:59Z | V-140 | 1 | 2025-05-23T18:43:04Z | 2025-05-23T19:25:00Z |
| 1000020 | 422437 | 0210 | Refrigeration | Reactive | P4 - Scheduled | Door / Gasket / Hardware | 0210-WF-01 | Hinge broke, grocery freezer | Invoiced | 2025-06-01T06:00:00Z | 2025-07-11T18:07:59Z | V-140 | 2 | 2025-05-28T12:34:44Z | 2025-05-28T14:34:00Z |
| 1000020 | 422437 | 0210 | Refrigeration | Reactive | P4 - Scheduled | Door / Gasket / Hardware | 0210-WF-01 | Hinge broke, grocery freezer | Invoiced | 2025-06-01T06:00:00Z | 2025-07-11T18:07:59Z | V-140 | 3 | 2025-07-11T16:52:03Z | 2025-07-11T18:07:00Z |
| 1000021 | 422488 | 0104 | Refrigeration | Reactive | P2 - Same Day | Compressor | 0104-IM-01 | 0104-IM-01 down on high head pressure | Invoiced | 2025-06-01T06:00:00Z | 2025-07-24T17:50:59Z | V-140 | 1 | 2025-05-23T21:02:30Z | 2025-05-24T00:02:00Z |
| 1000021 | 422488 | 0104 | Refrigeration | Reactive | P2 - Same Day | Compressor | 0104-IM-01 | 0104-IM-01 down on high head pressure | Invoiced | 2025-06-01T06:00:00Z | 2025-07-24T17:50:59Z | V-140 | 2 | 2025-05-27T16:04:22Z | 2025-05-27T17:04:00Z |
| 1000021 | 422488 | 0104 | Refrigeration | Reactive | P2 - Same Day | Compressor | 0104-IM-01 | 0104-IM-01 down on high head pressure | Invoiced | 2025-06-01T06:00:00Z | 2025-07-24T17:50:59Z | V-140 | 3 | 2025-07-24T14:50:21Z | 2025-07-24T17:50:00Z |
| 1000022 | 422493 | 0296 | Refrigeration | Reactive | P2 - Same Day | Door / Gasket / Hardware | 0296-RF-03 | Frozen veg door case door handle broken off | Invoiced | 2025-06-01T06:00:00Z | 2025-09-16T16:24:59Z | V-112 | 1 | 2025-05-23T16:08:41Z | 2025-05-23T17:26:00Z |
| 1000022 | 422493 | 0296 | Refrigeration | Reactive | P2 - Same Day | Door / Gasket / Hardware | 0296-RF-03 | Frozen veg door case door handle broken off | Invoiced | 2025-06-01T06:00:00Z | 2025-09-16T16:24:59Z | V-112 | 2 | 2025-07-27T16:47:21Z | 2025-07-27T18:17:00Z |
| 1000022 | 422493 | 0296 | Refrigeration | Reactive | P2 - Same Day | Door / Gasket / Hardware | 0296-RF-03 | Frozen veg door case door handle broken off | Invoiced | 2025-06-01T06:00:00Z | 2025-09-16T16:24:59Z | V-112 | 3 | 2025-09-13T18:38:30Z | 2025-09-13T19:23:00Z |

… (2,222 more rows and more columns in the original file)

## wo\_table\_layout.xlsx

[Open the file](inputs/wo_table_layout.xlsx) · Excel workbook, 11 KB

**Sheet: Layout**

| # | Column | Type | What goes in it |
|---|---|---|---|
| 1 | wo\_id | text | ML- plus the MaintLog number, or SS- plus the StoreServe number |
| 2 | source\_system | text | MAINTLOG or STORESERVE |
| 3 | legacy\_wo\_no | text | MaintLog number for tickets carried over to StoreServe. Blank otherwise |
| 4 | store\_no | text | Current store number, 4 digits with leading zeros |
| 5 | asset\_id | text | As written in the asset register. If the tag field is no help, look in the description, stores often put it there. If it isn't in the register, leave blank and flag |
| 6 | asset\_type | text | type\_code from the register |
| 7 | asset\_tag\_raw | text | Tag field exactly as exported |
| 8 | status | text | COMPLETE or OPEN, see Codes |
| 9 | priority | integer | 1 to 4, see Codes |
| 10 | problem\_code | text | See Codes. Leave OTHER as OTHER, I'll work on those from the text later |
| 11 | vendor\_id | text | From the Vendors sheet. Blank if no vendor was entered |
| 12 | opened\_at | timestamp | Eastern time, ISO 8601 with offset, e.g. 2024-07-03T14:22:00-04:00. Same for the next two |
| 13 | arrived\_at | timestamp | First arrival on site |
| 14 | completed\_at | timestamp | Blank if open or not recorded |
| 15 | hours\_to\_arrive | decimal (2) | Elapsed hours, opened to arrived. 0 for PHONE\_IN |
| 16 | hours\_to\_complete | decimal (2) | Elapsed hours, opened to completed |
| 17 | visits | integer | Number of trips. 0 if nobody has been out yet |
| 18 | labor\_hours | decimal (2) | All visits. Blank if not recorded |
| 19 | labor\_cost | decimal (2) | All visits, dollars. Credits are negative. Blank means not recorded, 0 means 0. If any visit's cost is missing the total is missing, no partial sums |
| 20 | parts\_cost | decimal (2) | Same as labor\_cost |
| 21 | total\_cost | decimal (2) | Labor plus parts. Blank if either one is blank |
| 22 | refrigerant\_added\_lb | decimal (2) | Pounds, all visits. 0 = none added, blank = not recorded (or no visit yet) |
| 23 | description | text | As entered, line breaks and extra spaces collapsed to single spaces |
| 24 | dq\_flags | text | Flags from the Flags sheet, separated by semicolons. Blank if none |
|   | One row per work order. CSV, UTF-8, header row, blanks for missing, sorted by opened\_at then wo\_id. |   |   |
|   | S. Jenkins, 9 Jan 2026 |   |   |

**Sheet: Rows to drop**

| Order | Drop | How to spot it |
|---|---|---|
| 1 | Repeated rows | Same MaintLog row exported twice |
| 2 | Training tickets | Store 9999 |
| 3 | Other trades | Anything that isn't REFR / Refrigeration |
| 4 | Planned maintenance | WO\_TYPE PM / Type Planned. Reactive only for this table |
| 5 | Never real work | Voided, cancelled or duplicate status |
| 6 | Carried-over originals | MaintLog XFER rows. The StoreServe ticket is the one we keep |
| 7 | Outside the window | Opened before 1 Jan 2023 or after 31 Dec 2025, Eastern |
|   | For the log, count a row once, under the first reason that fits. Count MaintLog in rows and StoreServe in work orders. |   |

**Sheet: Flags**

| Flag | When | What to do |
|---|---|---|
| ASSET\_FROM\_TEXT | Tag came from the description | Fill asset\_id |
| ASSET\_UNKNOWN | A readable tag that isn't in the register | Leave asset\_id blank |
| ASSET\_MISSING | No tag in the field or the description | Leave asset\_id blank |
| PHONE\_IN | Arrived up to 24 hours before opened. Store phoned it in and wrote the ticket afterwards | Keep all the times |
| TIME\_CONFLICT | Arrived more than 24 hours before opened, or completed before opened or before arrived | Blank the arrival in the first case, the completion in the second. Don't guess a fix |
| HOURS\_BAD | Labor hours over 24 per visit | Blank labor\_hours |
| REFRIG\_OVER\_CHARGE | More refrigerant added than the asset's charge\_lb in the register (only where it has one) | Keep the number |

**Sheet: Codes**

| Field | MaintLog | StoreServe | Clean value |
|---|---|---|---|
| priority | E, A | P1 - Emergency | 1 |
| priority | B | P2 - Same Day | 2 |
| priority | C | P3 - Routine | 3 |
| priority | D | P4 - Scheduled | 4 |
| status | CLSD, COMP | Completed, Invoiced | COMPLETE |
| status |   | Open, In Progress, On Hold | OPEN |
| status | VOID, CANC, DUP | Cancelled | (drop) |
| status | XFER |   | (drop, see StoreServe ticket) |
| problem\_code | HT, WARM | Not Holding Temp | TEMP\_HIGH |
| problem\_code | LK, LKR | Refrigerant Leak | LEAK\_REFRIG |
| problem\_code | CP | Compressor | COMPRESSOR |
| problem\_code | FN | Fan / Motor | FAN\_MOTOR |
| problem\_code | ICE, DEF | Icing / Defrost | ICING\_DEFROST |
| problem\_code | DRN, H2O | Water / Drain | DRAIN\_WATER |
| problem\_code | DR, GSK | Door / Gasket / Hardware | DOOR\_GASKET |
| problem\_code | LT | Case Lighting | LIGHTING |
| problem\_code | CTL, ALM | Controls / Alarm | CONTROLS\_ALARM |
| problem\_code | NOI | Noise | NOISE |
| problem\_code | OTH, 99, (blank) | Other | OTHER |

**Sheet: Vendors**

| vendor\_id | vendor\_name | kind | trades |
|---|---|---|---|
| V-100 | Brannock In-House Maintenance | In-house | All |
| V-112 | Monongahela Refrigeration Services, Inc. | Contract | Refrigeration |
| V-118 | Beltz Commercial Refrigeration | Contract | Refrigeration |
| V-123 | Tri-Borough Mechanical, LLC | Contract | Refrigeration / HVAC |
| V-131 | Laurel Ridge Cooling Co. | Contract | Refrigeration |
| V-137 | Steelton Heating &amp; Air | Contract | HVAC |
| V-140 | Chartiers Valley Refrigeration &amp; Ice | Contract | Refrigeration |
| V-152 | Yough Mechanical Contractors | Contract | HVAC / Plumbing |
