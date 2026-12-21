# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Control\_System\_Export\_2026-09-01.xlsx

[Open the file](inputs/Control_System_Export_2026-09-01.xlsx) · Excel workbook, 11 KB

**Sheet: Set points**

| Jackson Plant control system - set point listing |   |   |   |   |   |
|---|---|---|---|---|---|
| Printed 09/01/2026 07:12 by K. Green |   |   |   |   |   |
| Point | Description | Value | Units | Last changed | Comment |
| LTS-PRESS-SP | Low temp suction pressure, set point | 2.7 | psig | 11/2019 | Equals -22°F |
| LTS-PRESS-AH | Low temp suction pressure, high alarm | 5 | psig | 11/2019 |   |
| LTS-PRESS-AL | Low temp suction pressure, low alarm | 0.5 | psig | 11/2019 |   |
| HTS-PRESS-SP | High temp suction pressure, set point | 31.5 | psig | 03/2022 | Equals 18°F. Lowered when cooler and dock coils were fouled |
| HTS-PRESS-AH | High temp suction pressure, high alarm | 36 | psig | 03/2022 |   |
| HTS-PRESS-AL | High temp suction pressure, low alarm | 27 | psig | 03/2022 |   |
| CND-PRESS-SP | Discharge pressure, condenser fan set point (fixed) | 150 | psig | 05/2016 | Equals 84°F. Four fans stage on and off to hold it. Program accepts 145 or higher |
| CND-PRESS-AH | Discharge pressure, high alarm | 185 | psig | 05/2016 |   |
| CND-PRESS-AL | Discharge pressure, low alarm | 130 | psig | 05/2016 |   |
| FRA-TEMP-SP | Freezer A room temperature | -10 | °F | 11/2019 |   |
| FRA-TEMP-AH | Freezer A high temperature alarm | -5 | °F | 11/2019 |   |
| FRB-TEMP-SP | Freezer B room temperature | -10 | °F | 11/2019 |   |
| FRB-TEMP-AH | Freezer B high temperature alarm | -5 | °F | 11/2019 |   |
| CLC-TEMP-SP | Cooler C room temperature | 35 | °F | 08/2024 |   |
| CLC-TEMP-AH | Cooler C high temperature alarm | 37 | °F | 08/2024 |   |
| CLC-TEMP-AL | Cooler C low temperature alarm | 32.5 | °F | 08/2024 |   |
| DCK-TEMP-SP | Dock temperature | 40 | °F | 08/2024 |   |
| DCK-TEMP-AH | Dock high temperature alarm | 42 | °F | 08/2024 |   |
| DFR-FRZ-INT | Freezer units, time between defrosts | 6 | hours | 11/2019 | All 18 units, staggered |
| DFR-FRZ-HG | Freezer units, hot gas time | 30 | minutes | 11/2019 | Timer only, no temperature termination |
| DFR-FRZ-DRP | Freezer units, drip and refreeze time, fans off | 5 | minutes | 11/2019 |   |
| DFR-HT-INT | Cooler and dock units, time between defrosts | 12 | hours | 06/2025 | Checked after coil cleaning |
| DFR-HT-HG | Cooler and dock units, hot gas time | 12 | minutes | 06/2025 | Checked after coil cleaning |
| FAN-FRZ-MODE | Freezer evaporator fans | ON | - | 11/2019 | Full speed except during defrost |
| FAN-HT-MODE | Cooler and dock evaporator fans | ON | - | 11/2019 | Full speed except during defrost |
| Safety cutouts are hardwired and are not part of this listing. |   |   |   |   |   |

**Sheet: Operation by wet bulb**

| Plant operation by outdoor wet bulb, hourly averages |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| September 1, 2025 through August 31, 2026. Wet bulb from the roof weather station. Load is calculated by the control system from liquid flow. |   |   |   |   |   |   |   |   |
| Wet bulb, °F | Hours | Average wet bulb, °F | Discharge pressure, psig | Low temp suction, psig | Low temp load, TR | High temp suction, psig | High temp load, TR | Condenser fans, share of full power |
| Below 25 | 90 | 22 | 150.5 | 2.7 | 206 | 31.3 | 96 | 0.26 |
| 25-29 | 170 | 27 | 149.8 | 2.7 | 208 | 31.4 | 99 | 0.28 |
| 30-34 | 380 | 32 | 150.3 | 2.7 | 211 | 31.6 | 103 | 0.3 |
| 35-39 | 560 | 37 | 149.6 | 2.7 | 215 | 31.4 | 108 | 0.32 |
| 40-44 | 650 | 42 | 149.8 | 2.7 | 219 | 31.3 | 114 | 0.35 |
| 45-49 | 720 | 47 | 150 | 2.7 | 224 | 31.4 | 120 | 0.39 |
| 50-54 | 790 | 52 | 150 | 2.8 | 229 | 31.4 | 127 | 0.44 |
| 55-59 | 860 | 57 | 150.5 | 2.7 | 235 | 31.6 | 134 | 0.51 |
| 60-64 | 1010 | 62 | 149.5 | 2.8 | 242 | 31.5 | 143 | 0.61 |
| 65-69 | 1240 | 67 | 150.6 | 2.7 | 251 | 31.5 | 155 | 0.76 |
| 70-74 | 1480 | 72 | 152.2 | 2.7 | 264 | 31.4 | 171 | 1 |
| 75 and above | 810 | 76 | 163.2 | 2.8 | 279 | 31.4 | 188 | 1 |
| Total hours | 8760 |   |   |   |   |   |   |   |

**Sheet: Freezer evaporators**

| Freezer evaporators, run data |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| September 1, 2025 through August 31, 2026. Fan kW is a clamp reading from 08/2026, all four fans at full speed. |   |   |   |   |   |   |
| Unit | Room | Fan run hours | Liquid valve open, share of fan run hours | Defrosts | Hot gas minutes per defrost | Fan input, kW |
| FA-01 | Freezer A | 7920 | 0.64 | 1460 | 30 | 6 |
| FA-02 | Freezer A | 7895 | 0.63 | 1460 | 30 | 6.3 |
| FA-03 | Freezer A | 7919 | 0.62 | 1458 | 30 | 6 |
| FA-04 | Freezer A | 7903 | 0.61 | 1460 | 30 | 6.3 |
| FA-05 | Freezer A | 7912 | 0.68 | 1460 | 30 | 6 |
| FA-06 | Freezer A | 7899 | 0.64 | 1459 | 30 | 6.2 |
| FA-07 | Freezer A | 7917 | 0.64 | 1460 | 30 | 6.1 |
| FA-08 | Freezer A | 7893 | 0.65 | 1460 | 30 | 6.1 |
| FA-09 | Freezer A | 7908 | 0.68 | 1458 | 30 | 6.4 |
| FA-10 | Freezer A | 7898 | 0.56 | 1458 | 30 | 6.4 |
| FB-01 | Freezer B | 7903 | 0.63 | 1460 | 30 | 6.1 |
| FB-02 | Freezer B | 7902 | 0.65 | 1459 | 30 | 6.4 |
| FB-03 | Freezer B | 7910 | 0.59 | 1459 | 30 | 6.1 |
| FB-04 | Freezer B | 7915 | 0.61 | 1458 | 30 | 6.1 |
| FB-05 | Freezer B | 7902 | 0.57 | 1458 | 30 | 6.4 |
| FB-06 | Freezer B | 7910 | 0.58 | 1460 | 30 | 6.3 |
| FB-07 | Freezer B | 7902 | 0.61 | 1460 | 30 | 6 |
| FB-08 | Freezer B | 7900 | 0.57 | 1459 | 30 | 6.4 |

**Sheet: Submeters**

| Submeter totals by month, kWh |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Other = freezer lighting, battery charging, offices, shop and dock equipment |   |   |   |   |   |   |   |   |
| Month | Compressors, low temp | Compressors, high temp | Condenser fans and pumps | Freezer evaporator fans | Cooler and dock evaporator fans | Cooler and dock lighting | Other | Plant total |
| Sep 2025 | 318220 | 102000 | 43970 | 72380 | 26060 | 44840 | 86310 | 693780 |
| Oct 2025 | 296220 | 88260 | 38340 | 75190 | 26280 | 45320 | 86580 | 656190 |
| Nov 2025 | 266420 | 71920 | 33000 | 72400 | 25760 | 43950 | 82140 | 595590 |
| Dec 2025 | 260580 | 67550 | 32570 | 74490 | 26270 | 45590 | 82990 | 590040 |
| Jan 2026 | 253630 | 63810 | 31380 | 74060 | 26920 | 45860 | 83210 | 578870 |
| Feb 2026 | 232940 | 59090 | 28110 | 67730 | 24390 | 40700 | 74550 | 527510 |
| Mar 2026 | 271770 | 75340 | 34030 | 75130 | 26280 | 45960 | 84490 | 613000 |
| Apr 2026 | 284690 | 83160 | 35760 | 73740 | 26110 | 44190 | 83150 | 630800 |
| May 2026 | 320750 | 101560 | 41970 | 74560 | 26870 | 45690 | 88020 | 699420 |
| Jun 2026 | 335730 | 112370 | 44820 | 71870 | 25520 | 43690 | 86270 | 720270 |
| Jul 2026 | 363030 | 128530 | 47940 | 75020 | 26490 | 45910 | 89250 | 776170 |
| Aug 2026 | 357470 | 125890 | 47550 | 75730 | 26970 | 45750 | 88050 | 767410 |
| 12 months | 3561450 | 1079480 | 459440 | 882300 | 313920 | 537450 | 1015010 | 7849050 |

## Customer\_Temperature\_Requirements.xlsx

[Open the file](inputs/Customer_Temperature_Requirements.xlsx) · Excel workbook, 6 KB

**Sheet: Requirements**

| Storage temperature requirements by customer, Jackson Plant |   |   |   |   |   |
|---|---|---|---|---|---|
| Customer Accounts (M. Kealoha), updated 08/21/2026. Air temperature in the room, from the storage agreements. |   |   |   |   |   |
| Agreement | Customer | Room | Product | Minimum, °F | Maximum, °F |
| OT-2214 | Pinehaven Poultry | Freezer A | Frozen poultry, export and domestic |   | 0 |
| OT-2231 | Gulf Breeze Seafood | Freezer A | Frozen shrimp and fillets |   | 0 |
| OT-2262 | Deep South Vending | Freezer A | Frozen meals |   | 0 |
| OT-2270 | Tri-County School Food Cooperative | Freezer A | USDA foods, mixed frozen |   | 0 |
| OT-2209 | Pinehaven Poultry | Freezer B | Frozen poultry, retail pack |   | 0 |
| OT-2245 | Delta Row Vegetables | Freezer B | Frozen okra, peas, corn |   | 0 |
| OT-2258 | Canton Road Bakery Supply | Freezer B | Frozen dough and bread |   | 5 |
| OT-2273 | Homestead Biscuit | Freezer B | Frozen biscuits |   | 5 |
| OT-2219 | Pinehaven Poultry | Cooler C | Fresh poultry, ice pack | 32 | 38 |
| OT-2240 | Sweetwater Produce | Cooler C | Leafy greens, sweet potatoes | 33 | 40 |
| OT-2266 | Leake County Dairy | Cooler C | Fluid milk, cheese | 33 | 40 |
| All | All customers | Dock | Product in transit, 60 minutes or less |   | 43 |
| Closed account: OT-2188, Brandon Creamery ice cream, Freezers A and B, maximum -7°F. Agreement ended March 31, 2026; last pallets out April 9, 2026. |   |   |   |   |   |
| Site standard WH-07: each room is set 3°F below the lowest maximum in force for that room. High temperature alarm is set 1°F below that maximum or lower. |   |   |   |   |   |
| No agreement now in discussion for Jackson calls for a room colder than 0°F. |   |   |   |   |   |

## Jackson\_Equipment\_List\_Rev9.xlsx

[Open the file](inputs/Jackson_Equipment_List_Rev9.xlsx) · Excel workbook, 11 KB

**Sheet: Compressors**

| Old Trace Cold Storage, Inc. - Jackson Plant: Refrigeration and Electrical Equipment List |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Rev 9, 08/14/2026. Kept by Plant Engineering (C. Walker). Ammonia, two suction levels, single stage. |   |   |   |   |   |   |   |   |
| Tag | Suction level | Type | Rated TR at plant design | Motor hp | Motor eff. | Control | Year | Remarks |
| C-1 | Low temp | Screw, economized | 205 | 500 | 95.0% | Slide valve | 1998 | Base machine. Overhauled 2021 |
| C-2 | Low temp | Screw, economized | 205 | 500 | 95.0% | Slide valve | 1998 | Standby / summer peak |
| C-3 | Low temp | Screw, economized | 165 | 400 | 95.0% | VFD | 2023 | Trim machine |
| C-4 | High temp | Screw, economized | 190 | 250 | 95.0% | Slide valve | 2006 | Base machine |
| C-5 | High temp | Screw, economized | 150 | 200 | 95.0% | VFD | 2023 | Trim machine |
| Sequencing since 2023: base machines run loaded and the VFD machine on each level trims, so the full-load ratings are a fair guide to running power. |   |   |   |   |   |   |   |   |
| All oil coolers are thermosiphon (liquid injection removed in 2023). |   |   |   |   |   |   |   |   |

**Sheet: Condensers**

| Evaporative condensers |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Tag | Fans | Fan motor hp, each | Fan control | Pump hp | Pump motor eff. | Pump input kW (measured) | Pump hours/yr | Remarks |
| EC-1 | 2, axial | 20 | On/off, staged by discharge pressure | 10 | 89.5% | 8.1 | 8760 | Nozzles and strainer cleaned 07/2026 |
| EC-2 | 2, axial | 20 | On/off, staged by discharge pressure | 10 | 89.5% | 8.1 | 8760 | Nozzles and strainer cleaned 07/2026 |
| All four fans running draw 58 kW together (clamp meter, 08/27/2026). |   |   |   |   |   |   |   |   |

**Sheet: Evaporators**

| Evaporators |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| TR is rated at 10°F TD (room temperature less coil refrigerant temperature). Capacity is proportional to TD. |   |   |   |   |   |   |   |
| Tag | Room | Rated TR at 10°F TD | Fans | Fan motor hp, each | Defrost | Suction level | Remarks |
| FA-01 | Freezer A | 21 | 4 | 2 | Hot gas | Low temp |   |
| FA-02 | Freezer A | 21 | 4 | 2 | Hot gas | Low temp |   |
| FA-03 | Freezer A | 21 | 4 | 2 | Hot gas | Low temp |   |
| FA-04 | Freezer A | 21 | 4 | 2 | Hot gas | Low temp | Fan 2 motor replaced 02/2026 |
| FA-05 | Freezer A | 21 | 4 | 2 | Hot gas | Low temp |   |
| FA-06 | Freezer A | 21 | 4 | 2 | Hot gas | Low temp |   |
| FA-07 | Freezer A | 21 | 4 | 2 | Hot gas | Low temp |   |
| FA-08 | Freezer A | 21 | 4 | 2 | Hot gas | Low temp |   |
| FA-09 | Freezer A | 21 | 4 | 2 | Hot gas | Low temp |   |
| FA-10 | Freezer A | 21 | 4 | 2 | Hot gas | Low temp |   |
| FB-01 | Freezer B | 21 | 4 | 2 | Hot gas | Low temp |   |
| FB-02 | Freezer B | 21 | 4 | 2 | Hot gas | Low temp |   |
| FB-03 | Freezer B | 21 | 4 | 2 | Hot gas | Low temp |   |
| FB-04 | Freezer B | 21 | 4 | 2 | Hot gas | Low temp |   |
| FB-05 | Freezer B | 21 | 4 | 2 | Hot gas | Low temp | New drain pan heater 2024 |
| FB-06 | Freezer B | 21 | 4 | 2 | Hot gas | Low temp |   |
| FB-07 | Freezer B | 21 | 4 | 2 | Hot gas | Low temp |   |
| FB-08 | Freezer B | 21 | 4 | 2 | Hot gas | Low temp |   |
| CL-01 | Cooler C | 16 | 3 | 1.5 | Hot gas | High temp | Cleaned and rebalanced 06/2025 |
| CL-02 | Cooler C | 16 | 3 | 1.5 | Hot gas | High temp | Cleaned and rebalanced 06/2025 |
| CL-03 | Cooler C | 16 | 3 | 1.5 | Hot gas | High temp | Cleaned and rebalanced 06/2025 |
| CL-04 | Cooler C | 16 | 3 | 1.5 | Hot gas | High temp | Cleaned and rebalanced 06/2025 |
| CL-05 | Cooler C | 16 | 3 | 1.5 | Hot gas | High temp | Cleaned and rebalanced 06/2025 |
| CL-06 | Cooler C | 16 | 3 | 1.5 | Hot gas | High temp | Cleaned and rebalanced 06/2025 |
| DK-01 | Dock | 12 | 2 | 1 | Hot gas | High temp | Cleaned and rebalanced 06/2025 |
| DK-02 | Dock | 12 | 2 | 1 | Hot gas | High temp | Cleaned and rebalanced 06/2025 |
| DK-03 | Dock | 12 | 2 | 1 | Hot gas | High temp | Cleaned and rebalanced 06/2025 |
| DK-04 | Dock | 12 | 2 | 1 | Hot gas | High temp | Cleaned and rebalanced 06/2025 |
| DK-05 | Dock | 12 | 2 | 1 | Hot gas | High temp | Cleaned and rebalanced 06/2025 |
| DK-06 | Dock | 12 | 2 | 1 | Hot gas | High temp | Cleaned and rebalanced 06/2025 |
| DK-07 | Dock | 12 | 2 | 1 | Hot gas | High temp | Cleaned and rebalanced 06/2025 |
| DK-08 | Dock | 12 | 2 | 1 | Hot gas | High temp | Cleaned and rebalanced 06/2025 |
| DK-09 | Dock | 12 | 2 | 1 | Hot gas | High temp | Cleaned and rebalanced 06/2025 |
| DK-10 | Dock | 12 | 2 | 1 | Hot gas | High temp | Cleaned and rebalanced 06/2025 |

**Sheet: Rooms**

| Refrigerated rooms |   |   |   |   |
|---|---|---|---|---|
| Room | Floor area, sq ft | Clear height, ft | Suction level | Use |
| Freezer A | 74000 | 34 | Low temp | Palletized frozen storage |
| Freezer B | 58000 | 34 | Low temp | Palletized frozen storage |
| Cooler C | 38000 | 30 | High temp | Produce, dairy, fresh poultry |
| Dock | 34000 | 24 | High temp | 22 truck doors; all product passes through |
| Suction line loss from coil to compressor is taken as 2°F on both levels (plant design basis, confirmed by gauge 06/2025). |   |   |   |   |

**Sheet: Lighting**

| High-bay lighting |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Area | Fixture | Quantity | Input watts, each | Control | Hours/yr | Remarks |
| Dock | 400 W metal halide | 72 | 458 | None, on at all times | 8760 | Original 1998 |
| Cooler C | 400 W metal halide | 64 | 458 | None, on at all times | 8760 | Original 1998 |
| Freezer A | LED high bay | 118 | 165 | Occupancy sensor, off when vacant |   | Changed 2021 |
| Freezer B | LED high bay | 92 | 165 | Occupancy sensor, off when vacant |   | Changed 2021 |

## Lighting\_Quotation\_L-5519.pdf

[Open the file](inputs/Lighting_Quotation_L-5519.pdf) · PDF, 3 KB

```
Pascagoula Street Lighting & Electric Supply, Quotation L-5519
Page 1
Pascagoula Street Lighting & Electric Supply
1122 South Gallatin Street, Jackson, MS 39201
QUOTATION L-5519
Date: August 28, 2026. Valid through March 31, 2027.
Customer: Old Trace Cold Storage, Inc., Jackson Plant. Attention: Jin Oliver
Project: Dock and Cooler C high-bay replacement, one for one
Line
Description
Qty
Unit
Extended
1
LED high bay, 150 W input, 21,000 lumens, wet location, rated to
-40°F, with integral occupancy sensor and dimming driver
136
$412.00
$56,032.00
2
Removal and installation, including lift
136
$98.00
$13,328.00
3
Lamp and ballast disposal, with certificate
136
$10.00
$1,360.00
Total, Mississippi taxes included
$70,720.00
Quantities: 72 dock, 64 Cooler C.
Sensor setting: full output when a zone is occupied, 20% output (30 W input) when vacant. Time delay adjustable, 5
minutes as shipped.
Light level: our layout gives 22 footcandles average on the dock and 20 in the cooler aisles at full output. Existing
readings on August 28 averaged 17 and 15.
Delivery: four weeks from order. Installation takes eight nights, working one zone at a time. Five-year warranty on
fixtures and sensors.
Ruth Lynch
Lighting Specialist
```

## Maldonado\_Rate\_and\_Payback\_Rules.eml

[Open the file](inputs/Maldonado_Rate_and_Payback_Rules.eml) · email, 2 KB

```
From: Janet Maldonado <jmaldonado@oldtracecold.com>
To: Jin Oliver <joliver@oldtracecold.com>
Cc: Bonnie Hollis <bhollis@oldtracecold.com>
Date: Wed, 02 Sep 2026 14:18:07 -0500
Subject: Electric rate and payback rules for the Jackson energy list

Jin,

Here are the figures to use for the Jackson Plant energy list.

Electric rate. Please value savings at $0.0712 per kWh. That is the energy
charge with all riders, averaged over the twelve months ending August
2026. Jackson used 7.85 million kWh in that period. Do not put a dollar
value on demand savings. Our billed demand is set on a few hot afternoons
and we have been disappointed before when we counted on it. You are
welcome to mention it.

Payback. Capital items must pay back in 3.0 years or less, simple payback,
after the utility incentive. Changes made by our own operators carry no
cost.

Utility incentive. The utility's custom incentive pays $0.05 for each kWh
saved in the first year, refrigeration savings included, up to 50% of the
project cost. It applies to purchased items only, not to set point
changes. The application must be approved before we issue a purchase
order, so nothing should be ordered ahead of it. Approval has been taking
about six weeks.

Budget. Jackson has $105,000 for energy projects in fiscal 2027, which
begins January 1. This is measured net of incentives.

Regards,

Janet Maldonado
Controller
Old Trace Cold Storage, Inc.
```

## Rankin\_Proposal\_26-Q-0734.pdf

[Open the file](inputs/Rankin_Proposal_26-Q-0734.pdf) · PDF, 4 KB

```
Rankin Industrial Refrigeration, LLC, Proposal 26-Q-0734
Page 1
Rankin Industrial Refrigeration, LLC
418 Old Brandon Road, Pearl, MS 39208
PROPOSAL
Proposal 26-Q-0734, dated August 31, 2026. Prices firm through March 31, 2027.
To: Jin Oliver, Energy Engineer, Old Trace Cold Storage, Inc.
Site: Jackson Plant, Jackson, MS
Three separate items, as requested. Each may be ordered alone.
Item A. Condenser fan control by wet bulb
Replace the fixed discharge pressure set point with one that follows outdoor wet bulb, with an adjustable minimum
and an adjustable offset above wet bulb. Uses the existing roof weather station and fan starters. Includes
programming, screen changes, two site visits for tuning and operator training. The present fan program does not
accept a set point below 145 psig, so this item is needed for any lower discharge pressure.
Item
Description
Qty
Price
A
Programming, tuning, training
1 lot
$8,900
Item B. Variable speed evaporator fans, Freezers A and B
One drive for each of the 18 freezer units, serving its four 2 hp fans. Existing motors are suitable. Control: full speed
while the liquid valve is open, 60% speed while it is closed. Fans off during defrost, as now. Drive efficiency 97%.
Drives mounted in heated panels on the dock side.
Item
Description
Qty
Price
B1
7.5 hp drive, panel, wiring, installed, $3,250 each
18
$58,500
B2
Control programming and start-up
1 lot
$7,200
Item B total
$65,700
Item C. Condenser pump motors
Replace the two 10 hp pump motors on EC-1 and EC-2 with premium efficiency motors, 91.7% at full load (existing:
89.5%). Same frame and speed.
Item
Description
Qty
Price
C
Motor, coupling, alignment, installed, $2,140 each
2
$4,280
Lead time: Item A two weeks, Item B seven weeks, Item C three weeks from order. Prices include Mississippi taxes.
Work is done in normal hours; Item B takes one freezer unit out of service at a time, about one day each.
Jacqueline Smith
Service Sales Manager
```

## Rankin\_Ratings\_and\_Limits\_RIR-26-118.pdf

[Open the file](inputs/Rankin_Ratings_and_Limits_RIR-26-118.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
RIR 26-118, Old Trace Cold Storage, Jackson Plant
Page 1
Rankin Industrial Refrigeration, LLC
418 Old Brandon Road, Pearl, MS 39208
July 22, 2026
Mr. Kwame Green, Refrigeration Manager
Old Trace Cold Storage, Inc., Jackson, MS
Reference: RIR 26-118, Jackson Plant ratings and pressure limits
Mr. Green:
The ratings you asked for are attached: compressor power on both suction levels (Table 1 and Table 2), condenser
capacity (Table 3) and ammonia saturation pressures (Table 4).
You also asked how low the plant may run its discharge pressure. We checked the oil separators, the thermosiphon
oil coolers, the hot gas main regulator (set at 95 psig) and liquid feed to the farthest units. The plant may run at any
discharge pressure down to 115 psig. Please do not go below that figure without changing the hot gas regulator
and the liquid feed valves. Low suction may run anywhere from -25°F to -10°F and high suction from 10°F to 30°F
without any change to the machines.
During our June 2025 visit we measured the return from freezer units in defrost. While its hot gas valve is open, each
freezer unit puts about 18 TR back on the low suction. Once the coil is clear, all of that is wasted: part warms the
room and the rest passes through to the compressors as vapor.
Both condensers were in good order at our July visit, and Table 3 may be used without a fouling allowance.
Respectfully,
Bruce Bryant
Applications Engineer

--- page 2 of 3 ---
RIR 26-118, Old Trace Cold Storage, Jackson Plant
Page 2
Table 1. Low temp compressors C-1, C-2, C-3: BHP per TR at full load
Suction, °F
65°F cond.
70°F cond.
75°F cond.
80°F cond.
85°F cond.
90°F cond.
95°F cond.
-25
1.71
1.83
1.95
2.08
2.21
2.34
2.48
-20
1.58
1.70
1.81
1.93
2.06
2.18
2.31
-15
1.45
1.56
1.68
1.79
1.91
2.03
2.16
-10
1.33
1.44
1.55
1.66
1.77
1.89
2.01
Table 2. High temp compressors C-4, C-5: BHP per TR at full load
Suction, °F
65°F cond.
70°F cond.
75°F cond.
80°F cond.
85°F cond.
90°F cond.
95°F cond.
10
0.89
0.98
1.08
1.17
1.27
1.38
1.48
15
0.79
0.88
0.97
1.07
1.16
1.26
1.36
20
0.70
0.78
0.87
0.96
1.05
1.15
1.25
25
0.61
0.69
0.78
0.86
0.95
1.04
1.14
30
0.52
0.60
0.68
0.77
0.85
0.94
1.03
Saturated suction at the compressor and saturated condensing temperature. Shaft power; divide by motor efficiency for electrical input.
Interpolate between values.
Table 3. EC-1 and EC-2 together: heat rejection in thousand Btu/h (MBH), all four fans and both
pumps running
Wet bulb, °F
65°F cond.
70°F cond.
75°F cond.
80°F cond.
85°F cond.
90°F cond.
95°F cond.
20
11,400
13,180
15,150
17,330
19,760
22,470
25,510
25
10,580
12,370
14,350
16,550
18,990
21,710
24,760
30
9,680
11,490
13,490
15,690
18,150
20,890
23,950
35
8,720
10,550
12,560
14,790
17,260
20,010
23,090
40
7,690
9,540
11,580
13,820
16,310
19,070
22,170
45
6,550
8,430
10,490
12,760
15,260
18,050
21,160
50
5,280
7,200
9,290
11,580
14,110
16,920
20,050
55
3,830
5,810
7,940
10,270
12,830
15,670
18,820
60
2,150
4,220
6,420
8,800
11,400
14,260
17,450
65
-
2,380
4,680
7,120
9,770
12,690
15,910
70
-
-
2,640
5,200
7,930
10,890
14,160
75
-
-
-
2,930
5,790
8,850
12,180
80
-
-
-
-
3,270
6,470
9,900
Heat to be rejected is evaporator load plus compressor shaft power (2,545 Btu/h per BHP; 12,000 Btu/h per TR). With fans staged, capacity
and fan power both follow the share of fans running, closely enough for yearly estimates.

--- page 3 of 3 ---
RIR 26-118, Old Trace Cold Storage, Jackson Plant
Page 3
Table 4. Ammonia saturation
Temperature, °F
Pressure, psig
-25
1.3
-20
3.6
-15
6.2
-10
9.0
-5
12.2
0
15.7
5
19.6
10
23.8
15
28.4
20
33.5
25
39.0
30
45.0
35
51.6
40
58.6
50
74.5
60
92.9
65
103.1
70
114.1
75
125.8
80
138.3
85
151.7
90
165.9
95
181.1
100
197.2
```

## Walkthrough\_Notes\_2026-08-27.docx

[Open the file](inputs/Walkthrough_Notes_2026-08-27.docx) · Word document, 38 KB

#### Jackson Plant energy walk-through: notes

Date: Thursday, August 27, 2026, 6:30 a.m. to 11:15 a.m.  
Present: Jin Oliver (Energy Engineer), Kwame Green (Refrigeration Manager), Cheryl Walker (Maintenance Planner)  
Notes by: Cheryl Walker. Outdoor wet bulb 74°F at 10:00 a.m.

##### Engine room

- C-1 and C-3 running on the low side, C-4 and C-5 on the high side. C-2 off. Low suction 2.7 psig, high suction 31.4 psig, discharge 158 psig with all four condenser fans on.

- Kwame: the condenser fan set point stays at 150 psig all year. In winter one or two fans hold it. The 150 was set when C-3 and C-5 were the old machines with liquid injection; both were replaced in 2023. The fan program will not take a set point below 145 psig; Rankin would have to change the program.

- Low suction is held at -22°F because both freezers are at -10°F. Coils were selected at 10°F TD and there is 2°F of line loss.

- High suction was lowered to 18°F in March 2022 when the cooler and dock coils were fouled. The coils were cleaned and the air rebalanced in June 2025. The set point was not put back.

- Suction and discharge piping insulation is in good condition. No leaks on the walk.

##### Condensers (roof)

- EC-1 and EC-2 clean, good spray pattern, no scale. Belts and fans in order. All four fans together: 58 kW. Pumps: 8.1 kW each.

- Pump motors are the original standard-efficiency units. Both run quietly and megger results in July were good.

##### Freezers A and B

- Rooms at -10.2°F and -9.8°F. Both were taken down to -10°F in 2019 for the Brandon Creamery ice cream, which left this spring. See the customer sheet for what is stored now.

- Temperature survey with handheld probe, 12 points in each room, top and bottom of racks: warmest point 1.4°F above set point in A, 1.1°F above in B.

- All 18 units run their fans at full speed whether or not the liquid valve is open. Nothing slows or stops them outside defrost.

- Watched six defrosts (FA-02, FA-06, FA-09, FB-01, FB-04, FB-07). Coil was clear of frost at 9, 10, 11, 12, 10 and 11 minutes. Hot gas stayed on to 30 minutes each time, with steam coming off the coil and into the room. Frost is heaviest at this time of year.

- Kwame is content with a shorter hot gas time so long as it runs at least 3 minutes past the slowest coil. He would like to leave the 6-hour interval as it is for now.

- Strip curtain missing two strips at the Freezer B door. Work order 26-0871 is open and the strips are in stock.

- Lighting is LED on sensors and working.

##### Cooler C and dock

- Cooler at 35°F, dock at 40°F. Product temperatures in order.

- Metal halide lights on in every aisle at 6:30 a.m. with nobody in the cooler. They take about 12 minutes to restrike, so staff never turn them off.

- Occupancy loggers were in place August 10 to 24. Zones were vacant 38% of the time on the dock and 42% of the time in the cooler, averaged over all zones and all hours.

- Cooler and dock coils clean. Defrost times on these units were set in June 2025 and look right.

##### After the walk

Any change to a suction, discharge, room temperature or defrost set point needs a Management of Change form (RM-14) signed by Kwame before it is entered. Kwame prefers no more than 2°F of suction or room temperature change, or 10 psig of discharge pressure, in one step, with at least two days between steps.

Apart from the condenser fan program, set point changes are done by our own operators at no outside cost.
