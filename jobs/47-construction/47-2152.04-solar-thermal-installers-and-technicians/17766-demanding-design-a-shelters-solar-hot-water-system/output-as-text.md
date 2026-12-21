# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Ewing\_House\_Calculations.xlsx

[Open the file](output/Ewing_House_Calculations.xlsx) · Excel workbook, 101 KB

**Sheet: Summary**

| Ewing House solar hot water - calculation summary |   |   |   |
|---|---|---|---|
| Job 26-0417. Everything on this sheet is a formula. Change yellow cells on Inputs, Climate, Pipe or Options and it moves. |   |   |   |
| Result | Value | Unit | Note |
| Hot water drawn now, February | 1927.84 | gal/day | Logger total less the recirculation loop |
| Hot water per person | 19.6088 | gal/day |   |
| Yearly average draw after install | 1356.5 | gal/day | Laundry gone, winter cots counted |
| Array | 512 | sq ft | 16 x HS-408S, 2 rows, 35 deg |
| Solar storage | 528 | gal | 2 x ST-264 in series |
| Solar loop flow | 12.8 | gpm |   |
| P-1 head needed | 27.2976 | ft | CP-40 makes 33.2 ft |
| Drainback volume | 33.9852 | gal | DB-60 in Closet 312 |
| Solar heat delivered | 104.007 | MMBtu/yr | f-chart, less pipe loss |
| Net gas saved | 1132.28 | Ccf/yr | After the extra standby at 140 F |
| Net share of water heater gas, method 1 | 0.1858 |   | Low side |
| Net share of water heater gas, method 2 | 0.2534 |   | High side |
| Check | Value | Limit | Result |
| Wind per standoff (lb) | 548.571 | 600 | OK |
| Gravity per joist per row (lb) | 198.791 | 300 | OK |
| Standoffs against the quote | 28 | 32 | OK |
| Rail overhang (ft) | 1.4167 | 2 | OK |
| Back standoffs south of line B (ft) | 34.5833 | 36 | OK |
| Front standoffs clear of line A wall (ft) | 10 | 6 | OK |
| Leg stretch (in) | 8.2083 | 10 | OK |
| Collectors in stock | 18 | 16 | OK |
| Roof pipe spare fall (ft) | 0.2448 | 0 | OK |
| Highest pipe stand (in) | 40.4625 | 48 | OK |
| P-1 head available against needed (ft) | 33.1733 | 27.2976 | OK |
| P-2 head available against needed (ft) | 8.9467 | 5.3638 | OK |
| Reservoir gallons, off and hot | 53.4087 | 57 | OK |
| Reservoir full, with base (lb) | 680.4 | 900 | OK |
| Solar tank shell through the door (in) | 30 | 32 | OK |
| Expansion tank acceptance (gal) | 34 | 17.9989 | OK |
| Peak cold water pressure (psi) | 105.985 | 112 | OK |
| Pipe lengths, roof points and layouts are from the drawing set, SH-1 to SH-7. |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Yellow = type here. Equipment model cells have pick lists from the Book sheet. |   |   |   |
| Item | Value | Unit | Where it comes from |
| Equipment picked (models in Hector Sanders' book) |   |   |   |
| Collector model | HS-408S |   | Book: 18 in stock |
| Rows | 2 | rows | Two rows use 28 of the 32 standoffs in the roofer's quote; three would need 42 |
| Collectors per row | 8 | each | 8 is the most allowed in one bank |
| Rack model | TR-35 |   | Tilt and weight come from the Book |
| Low leg, nominal | 36 | in | Needed so roof pipe can fall to the hood. 36 in is the limit in the structural letter |
| Solar tank model | ST-264 |   | 30 in bare shell passes the 34 in door |
| Number of solar tanks | 2 | each | Piped in series |
| Drainback reservoir | DB-60 |   | Closet 312 |
| P-1 solar pump | CP-40 |   | Water loop is sealed, so cast iron is fine |
| P-2 tank pump | CP-15SS |   | Drinking water side, so stainless |
| HX-1 heat exchanger | BP-30 |   | Single wall. Solar side is plain water, no antifreeze |
| Expansion tank added | TX-53 |   | Potable, set to 65 psi |
| Hot water use |   |   |   |
| Temperature sent to the building | 125 | F | Survey: thermostats at 125 F, strap-on 126 F. Kept the same |
| Hot supply reading | 126 | F | Survey, 3/18/2026 |
| Recirculation return reading | 117 | F | Survey, 3/18/2026 |
| Washer hot fill | 48 | gal/load | Laundry room log, from the plate |
| Washers still running after install? (1 yes, 0 no) | 0 |   | Client email 4/8: laundry room closes July 1 |
| Winter cots counted? (1 yes, 0 no) | 1 |   | Funded through winter 2028-29. Set 0 to see the house at 60 |
| Beds without cots | 60 | people | Utility sheet |
| Heater efficiency | 0.8 |   | M-1: 80% TE |
| Gas heat content | 1.03 | therm/Ccf | Utility sheet |
| New heater thermostat setting | 140 | F | Assumed: store hot, mix down to 125 F |
| Room 104 air | 75 | F | Assumed, for heater standby |
| Site limits |   |   |   |
| Wind design pressure | 30 | psf | Structural letter, item 3 |
| Wind limit per standoff | 600 | lb | Structural letter, item 3 |
| Gravity limit per joist per row | 300 | lb | Structural letter, item 4 |
| Joists under each row (J6 to J12) | 7 | each | Structural letter, item 1 |
| Joist spacing | 5 | ft | A-5 |
| Standoffs in roofer's quote | 32 | each | Richards Roofing, 4/2 |
| Closet 312 tank limit, full | 900 | lb | Structural letter, item 5 |
| Steel base under reservoir | 60 | lb | Estimated, 24 x 26 in base, 4 in high |
| Room 104 door, clear | 34 | in | M-1 |
| Room 104 clear height | 114 | in | Survey: 9 ft-6 in |
| House water pressure | 65 | psi | Survey |
| Pressure ceiling for expansion sizing | 112 | psi | 90% of the 125 psi tank rating |
| Design settings |   |   |   |
| Flow per collector | 0.8 | gpm | Book: 0.8 recommended, 0.5 to 1.2 allowed |
| Roof pipe slope | 0.25 | in/ft | Drainback practice, 1/4 in per ft minimum |
| Pipe friction coefficient C | 140 |   | Hazen-Williams, copper |
| Highest solar tank temperature | 170 | F | Controller high limit |
| Coldest city water | 52 | F | Climate sheet, January |
| Angle correction on intercept | 0.96 |   | Usual monthly value for single-glazed flat plate |
| Pump hours on an average day | 8 | h | Assumed, for the cross-check and pump power |
| Pipe heat loss | 0.25 | Btu/h-ft-F | 1-1/2 in pipe, 1-1/2 in insulation, with fittings and stands |
| Average loop temperature | 115 | F | Assumed, for pipe loss |

**Sheet: Load**

| Load: how much hot water the house uses |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| The logger sat on the line that also carries the recirculation loop, so loop flow has to come out first. |   |   |   |   |   |   |   |   |   |
| 1. From the flow log |   |   |   |   |   |   |   |   |   |
| Days logged | 14 | days |   |   |   |   |   |   |   |
| Gallons a day through the logger | 10298.6 | gal/day | Matches Otis's "bit over 10,000" |   |   |   |   |   |   |
| Flow with nobody drawing, 1 am to 4 am | 5.8131 | gpm | This is the recirculation pump, RCP-1 (6 gpm on M-1) |   |   |   |   |   |   |
| Recirculation through the logger | 8370.8 | gal/day | Goes round and round. It is not hot water used |   |   |   |   |   |   |
| Hot water actually drawn | 1927.84 | gal/day |   |   |   |   |   |   |   |
| Washer loads in the 14 days | 88 | loads |   |   |   |   |   |   |   |
| Washer hot water, average day | 301.714 | gal/day |   |   |   |   |   |   |   |
| Residents and kitchen | 1626.13 | gal/day |   |   |   |   |   |   |   |
| Average headcount, same nights | 82.9286 | people |   |   |   |   |   |   |   |
| Hot water per person at 125 F | 19.6088 | gal/day |   |   |   |   |   |   |   |
|   |   |   |   |   |   | Date | Washer loads | Headcount |   |
|   |   |   |   |   |   | 2026-02-02 | 8 | 82 |   |
| Recirculation heat loss | 25897.2 | Btu/h |   |   |   | 2026-02-03 | 9 | 80 |   |
| Recirculation heat loss, year | 226.859 | MMBtu/yr |   |   |   | 2026-02-04 | 9 | 81 |   |
|   |   |   |   |   |   | 2026-02-05 | 9 | 86 |   |
|   |   |   |   |   |   | 2026-02-06 | 8 | 81 |   |
|   |   |   |   |   |   | 2026-02-07 | 0 | 81 |   |
|   |   |   |   |   |   | 2026-02-08 | 0 | 84 |   |
|   |   |   |   |   |   | 2026-02-09 | 8 | 86 |   |
|   |   |   |   |   |   | 2026-02-10 | 9 | 85 |   |
|   |   |   |   |   |   | 2026-02-11 | 9 | 84 |   |
|   |   |   |   |   |   | 2026-02-12 | 9 | 80 |   |
|   |   |   |   |   |   | 2026-02-13 | 10 | 84 |   |
|   |   |   |   |   |   | 2026-02-14 | 0 | 85 |   |
|   |   |   |   |   |   | 2026-02-15 | 0 | 82 |   |
| 2. Month by month, checked against gas meter #2 |   |   |   |   |   |   |   |   |   |
| Month | Days | Headcount, last 12 months | Gas meter #2 (Ccf) | Heat out of heaters, metered (Btu/day) | Draw heat, today (Btu/day) | Recirc heat (Btu/day) | Left over = heater standby (Btu/day) | Draw after install (gal/day) | Draw heat after install (Btu/day) |
| Jan | 31 | 84 | 730 | 1,940,387.10 | 1,186,500.24 | 621532 | 132355 | 1647.14 | 1,002,810.55 |
| Feb | 28 | 83 | 647 | 1,904,028.57 | 1,174,562.02 | 621532 | 107935 | 1627.53 | 990872 |
| Mar | 31 | 78 | 661 | 1,756,980.65 | 1,023,237.69 | 621532 | 112211 | 1529.49 | 854646 |
| Apr | 30 | 66 | 558 | 1532640 | 798585 | 621532 | 112523 | 1294.18 | 647608 |
| May | 31 | 62 | 514 | 1,366,245.16 | 670747 | 621532 | 73966 | 1215.74 | 537383 |
| Jun | 30 | 60 | 468 | 1285440 | 567113 | 621532 | 96795.6 | 1176.53 | 451363 |
| Jul | 31 | 58 | 451 | 1,198,787.10 | 504061 | 621532 | 73193.9 | 1137.31 | 398377 |
| Aug | 31 | 58 | 445 | 1,182,838.71 | 480058 | 621532 | 81248.5 | 1137.31 | 379406 |
| Sep | 30 | 60 | 446 | 1,225,013.33 | 530127 | 621532 | 73354.5 | 1176.53 | 421926 |
| Oct | 31 | 64 | 516 | 1,371,561.29 | 662117 | 621532 | 87912.6 | 1254.96 | 533786 |
| Nov | 30 | 76 | 588 | 1615040 | 911653 | 621532 | 81855.2 | 1490.27 | 758159 |
| Dec | 31 | 82 | 700 | 1,860,645.16 | 1,098,918.38 | 621532 | 140195 | 1607.92 | 925294 |
| Year | 365 | 69.1781 | 6724 | 1,517,966.03 | 798649 | 621532 | 97785.1 | 1356.5 | 656709 |
| Log-based load plus recirc, share of metered heat | 0.9356 |   | The rest is about what two 100-gal gas heaters lose standing. The load holds up in every month. |   |   |   |   |   |   |
| Laundry gallons in the February log are spread evenly over the week. Last year's months assume the same washer use. |   |   |   |   |   |   |   |   |   |

**Sheet: Array**

| Array: what the roof will carry |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Standoffs only over J6 to J12, one front and one back per joist per row. |   |   |   |   |   |   |   |   |
| 1. Selected array |   |   |   |   |   |   |   |   |
| Collector gross area | 32 | sq ft |   |   |   |   |   |   |
| Collectors | 16 | each |   |   |   |   |   |   |
| Array gross area | 512 | sq ft |   |   |   |   |   |   |
| In stock | 18 | each |   |   |   |   |   |   |
| Standoffs | 28 | each |   |   |   |   |   |   |
| Bank length in plan (49.25 in each) | 32.8333 | ft |   |   |   |   |   |   |
| Rail overhang past J6 and J12 | 1.4167 | ft | 2 ft maximum |   |   |   |   |   |
| Wind per standoff | 548.571 | lb | 600 lb maximum |   |   |   |   |   |
| One collector, filled, with rack and rail | 163.174 | lb |   |   |   |   |   |   |
| Gravity on an inside joist, per row | 198.791 | lb | 300 lb maximum |   |   |   |   |   |
| Gravity on an end joist, per row | 155.719 | lb |   |   |   |   |   |   |
| Rack tilt | 35 | deg |   |   |   |   |   |   |
| Collector intercept | 0.72 |   |   |   |   |   |   |   |
| Collector slope | 0.8 | Btu/h-sf-F |   |   |   |   |   |   |
| 2. Every collector in the book on the same roof, two rows |   |   |   |   |   |   |   |   |
| Model | Per row (type) | Area, two rows (sq ft) | Wind per standoff (lb) | Gravity per joist (lb) | Bank length (ft) | Roof and stock result | In stock | Joists the rail lands on |
| HS-408S | 8 | 512 | 548.571 | 198.791 | 32.8333 | Fits | 18 | 7 |
| HS-410S | 8 | 643.2 | 689.143 | 233.716 | 32.8333 | Fails wind | 14 | 7 |
| HS-410S | 6 | 482.4 | 603 | 233.716 | 24.625 | Fails wind | 14 | 6 |
| HS-408P | 8 | 512 | 548.571 | 195.136 | 32.8333 | Fits, not in stock | 6 | 7 |
| VT-30 | 5 | 516 | 552.857 | 168.107 | 39.5833 | Too long | 0 | 7 |
| VT-30 also needs a pressurised antifreeze loop, which the client ruled out. HS-408P loses more heat and only 6 are in stock. |   |   |   |   |   |   |   |   |
| Six HS-410S make a 24 ft-7 in. rail. That lands on 6 joists at most, so 12 standoffs share the wind and go over 600 lb. |   |   |   |   |   |   |   |   |
| 3. Row position and leg heights |   |   |   |   |   |   |   |   |
| Item | Row 1 (south) | Row 2 (north) | Unit |   |   |   |   |   |
| Front standoffs, north of line A wall face | 10 | 28 | ft |   |   |   |   |   |
| Back standoffs (79 in rail spacing at 35 deg) | 16.5833 | 34.5833 | ft |   |   |   |   |   |
| Deck elevation at front standoffs | 33.2917 | 33.6667 | ft |   |   |   |   |   |
| Bottom header, east (low) end | 36.5417 | 36.9167 | ft |   |   |   |   |   |
| Bottom header, west (high) end | 37.2257 | 37.6007 | ft |   |   |   |   |   |
| Top header, west end = highest water | 41.8263 | 42.2013 | ft |   |   |   |   |   |
| Leg stretch needed at the west rail end | 8.2083 | 8.2083 | in | 10 in maximum |   |   |   |   |
| Clear aisle between rows | 11.4167 |   | ft |   |   |   |   |   |
| Sun angle that just clears Row 1 | 20.3106 |   | deg | Noon sun on Dec 21 is about 34 deg up |   |   |   |   |
| Front leg height, deck to bracket (in) | J6 | J7 | J8 | J9 | J10 | J11 | J12 |   |
| Both rows | 43.875 | 42.625 | 41.375 | 40.125 | 38.875 | 37.625 | 36.375 |   |

**Sheet: Storage**

| Storage and heat exchanger |   |   |   |   |   |
|---|---|---|---|---|---|
| Solar tanks sit ahead of the gas heaters. |   |   |   |   |   |
| 1. Solar tanks |   |   |   |   |   |
| Tank volume, each | 264 | gal |   |   |   |
| Total solar storage | 528 | gal |   |   |   |
| Storage per sq ft of collector | 1.0312 | gal/sf | Low side of the usual 1 to 2. Fine here because the house draws more than this every day |   |   |
| Lightest day's draw | 1137.31 | gal/day |   |   |   |
| Tank volumes used on that day | 2.154 | times | Water does not sit |   |   |
| Tank model | Bare shell (in) | Passes door? | Tip-up diagonal (in) | Stands up in room? | ASME stamp |
| ST-119 | 24 | Yes | 72.111 | Yes | No |
| ST-264 | 30 | Yes | 96.7678 | Yes | Yes |
| ST-500 | 42 | No | 104.785 | Yes | Yes |
| 2. Heat exchanger |   |   |   |   |   |
| Flow, each side | 12.8 | gpm |   |   |   |
| UA | 15500 | Btu/h-F |   |   |   |
| Flow heat capacity | 6336 | Btu/h-F |   |   |   |
| Effectiveness (equal flows) | 0.7098 |   |   |   |   |
| Collector output kept through the exchanger | 0.9743 |   |   |   |   |
| Exchanger | UA (Btu/h-F) | Effectiveness | Output kept | Drop per side (ft) | Wall |
| BP-10 | 5200 | 0.4508 | 0.927 | 5.8 | Single |
| BP-30 | 15500 | 0.7098 | 0.9743 | 3.1 | Single |
| BP-50 | 27000 | 0.8099 | 0.9851 | 1.9 | Single |
| BP-30DW | 10400 | 0.6214 | 0.9621 | 4.4 | Double |

**Sheet: Pipe**

| Pipe: lengths, fall, volume and friction |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Solar loop is one size of type L copper throughout. Lengths are scaled from sheets SH-2, SH-5 and SH-6. |   |   |   |   |   |   |   |   |   |   |
| Pipe size | 1-1/2 in copper type L |   |   |   |   |   |   |   |   |   |
| Inside diameter (in) | 1.505 |   |   |   |   |   |   |   |   |   |
| Volume (gal/ft) | 0.092 |   | Supply velocity under 5 ft/s is quiet; return over 2 ft/s carries its air down. |   |   |   |   |   |   |   |
| 1. Segments, in the order water goes round |   |   |   |   |   |   |   |   |   |   |
| Segment | Length (ft) | 90s | Tees, branch | Flow (gpm) | Velocity (ft/s) | Fittings as pipe (ft) | Loss per 100 ft | Head loss (ft) | Drains when pump stops? (1/0) | Volume that drains (gal) |
| A  Reservoir outlet down chase to P-1 | 27.0033 | 5 | 0 | 12.8 | 2.3085 | 20 | 1.698 | 0.7981 | 0 | 0 |
| B  P-1, HX-1 and up chase to running water level | 26.8333 | 6 | 0 | 12.8 | 2.3085 | 24 | 1.698 | 0.8632 | 0 | 0 |
| C  Riser, running level to hood | 13.6667 | 4 | 0 | 12.8 | 2.3085 | 16 | 1.698 | 0.5038 | 1 | 1.2573 |
| D  Roof supply, hood to Row 2 tee | 18.05 | 2 | 0 | 12.8 | 2.3085 | 8 | 1.698 | 0.4423 | 1 | 1.6606 |
| E  Roof supply, Row 2 tee to Row 1 | 20.45 | 2 | 0 | 6.4 | 1.1542 | 8 | 0.4704 | 0.1338 | 1 | 1.8814 |
| F  Row 1 return, header to Row 2 tee | 59.2273 | 4 | 0 | 6.4 | 1.1542 | 16 | 0.4704 | 0.3538 | 1 | 5.4489 |
| G  Roof return, Row 2 tee to hood | 10.75 | 2 | 0 | 12.8 | 2.3085 | 8 | 1.698 | 0.3184 | 1 | 0.989 |
| H  Hood down to reservoir top | 11.5 | 3 | 0 | 12.8 | 2.3085 | 12 | 1.698 | 0.399 | 1 | 1.058 |
| J  Row 2 supply branch | 3.2 | 3 | 1 | 6.4 | 1.1542 | 20 | 0.4704 | 0.1091 | 1 | 0.2944 |
| K  Row 2 return branch | 41.2565 | 3 | 1 | 6.4 | 1.1542 | 20 | 0.4704 | 0.2881 | 1 | 3.7956 |
| Total | 231.937 |   |   |   |   |   |   |   |   | 16.3852 |
| Longest path, through Row 1 (A to H) |   |   |   |   |   |   |   | 3.8125 |   |   |
| Row 1 own loss, with bank (ft) | 0.7877 |   |   |   |   |   |   |   |   |   |
| Row 2 own loss, with bank (ft) | 0.6973 |   |   |   |   |   |   |   |   |   |
| Flow per collector, Row 1 / Row 2 (gpm) | 0.7756 | 0.8244 | Book range is 0.5 to 1.2. The rows balance on pipe alone, so there is no balancing valve on the roof. |   |   |   |   |   |   |   |
| 2. Roof pipe fall, 1/4 in per ft back to the hood |   |   |   |   |   |   |   |   |   |   |
| Point on SH-2 | Feet of pipe from hood | East of west face (ft) | North of line A (ft) | Pipe center EL. (ft) | Deck EL. (ft) | Pipe above deck (in) | Under 48 in? |   |   |   |
| S1  Supply at hood, south face | 0 | 66.4 | 41.25 | 35.5 | 33.9427 | 18.6875 | OK |   |   |   |
| S2  Supply turns west | 2.75 | 66.4 | 38.5 | 35.5573 | 33.8854 | 20.0625 | OK |   |   |   |
| S3  Supply turns south | 7.55 | 61.6 | 38.5 | 35.6573 | 33.8854 | 21.2625 | OK |   |   |   |
| S4  Tee to Row 2 | 18.05 | 61.6 | 28 | 35.876 | 33.6667 | 26.5125 | OK |   |   |   |
| S5  Supply turns to Row 1 | 36.05 | 61.6 | 10 | 36.251 | 33.2917 | 35.5125 | OK |   |   |   |
| R1  Return at hood, south face | 0 | 65.6 | 41.25 | 35.5 | 33.9427 | 18.6875 | OK |   |   |   |
| R2  Return turns west | 1.75 | 65.6 | 39.5 | 35.5365 | 33.9062 | 19.5625 | OK |   |   |   |
| R3  Return turns south | 6.75 | 60.6 | 39.5 | 35.6406 | 33.9062 | 20.8125 | OK |   |   |   |
| R4  Tee from Row 2 | 10.75 | 60.6 | 35.5 | 35.724 | 33.8229 | 22.8125 | OK |   |   |   |
| R5  Return turns west | 28.75 | 60.6 | 17.5 | 36.099 | 33.4479 | 31.8125 | OK |   |   |   |
| R6  Row 1 return, west end | 63.35 | 26 | 17.5 | 36.8198 | 33.4479 | 40.4625 | OK |   |   |   |
| R7  Row 2 return, west end | 45.35 | 26 | 35.5 | 36.4448 | 33.8229 | 31.4625 | OK |   |   |   |
| Pipe center at hood, EL. | 35.5 | Deck there is 33.94. Survey: 18 in minimum from deck to pipe center. |   |   |   |   |   |   |   |   |
| Row 1 supply arrives at header, EL. | 36.2969 |   |   |   |   |   |   |   |   |   |
| Row 1 bottom header, low end, EL. | 36.5417 |   |   |   |   |   |   |   |   |   |
| Spare fall (must be above 0) | 0.2448 | Set the low leg on Inputs to 24 and this goes negative. That is why the legs are 36 in. |   |   |   |   |   |   |   |   |

**Sheet: Pump**

| Pumps |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P-1 has to lift water from the reservoir to the top of the collectors every minute it runs. No siphon credit is taken. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. P-1 solar loop |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Reservoir in Closet 312 (design) | Reservoir in Room 104 (turned down) | Unit |   |   |   |   |   |   |   |   |   |   |
| Top of array EL. (Row 2 top header, west end) | 42.2013 | 42.2013 | ft |   |   |   |   |   |   |   |   |   |   |
| Running water level EL. | 23.8333 | 1.3333 | ft |   |   |   |   |   |   |   |   |   |   |
| Lift | 18.3679 | 40.8679 | ft |   |   |   |   |   |   |   |   |   |   |
| Pipe and fittings | 3.8125 | 3.8125 | ft |   |   |   |   |   |   |   |   |   |   |
| Heat exchanger | 3.0053 | 3.0053 | ft |   |   |   |   |   |   |   |   |   |   |
| Collector bank | 0.3 | 0.3 | ft |   |   |   |   |   |   |   |   |   |   |
| Flow meter, valves, pump connections | 1 | 1 | ft |   |   |   |   |   |   |   |   |   |   |
| Allowance, 10% of everything but lift | 0.8118 | 0.8118 | ft |   |   |   |   |   |   |   |   |   |   |
| Head needed at design flow | 27.2976 | 49.7976 | ft |   |   |   |   |   |   |   |   |   |   |
| Design flow | 12.8 | 12.8 | gpm |   |   |   |   |   |   |   |   |   |   |
| Pump | Head at design flow (ft) | Works, Closet 312? | Works, Room 104? | Motor |   | Curve points, gpm | 0 | 5 | 8 | 10 | 13 | 15 | 20 |
| CP-15 | 8.9467 | No | No | 1/25 hp, 115 V |   |   |   |   |   |   |   |   |   |
| CP-26 | 20.16 | No | No | 1/8 hp, 115 V |   |   |   |   |   |   |   |   |   |
| CP-40 | 33.1733 | Yes | No | 1/3 hp, 115 V |   |   |   |   |   |   |   |   |   |
| CP-65 | 58.2 | Yes | Yes, but no 3-phase here | 3/4 hp, 208 V 3 ph |   |   |   |   |   |   |   |   |   |
| CP-15SS | 8.9467 | No | No | 1/25 hp, 115 V |   |   |   |   |   |   |   |   |   |
| CP-26SS | 20.16 | No | No | 1/8 hp, 115 V |   |   |   |   |   |   |   |   |   |
| P-1 head at design flow | 33.1733 | ft |   |   |   |   |   |   |   |   |   |   |   |
| Spare head | 5.8758 | ft |   |   |   |   |   |   |   |   |   |   |   |
| System against P-1, valve wide open | 0 | 5 | 8 | 10 | 13 | 15 | 20 |   |   |   |   |   |   |
| System head (ft) | 18.3679 | 19.8648 | 22.0239 | 23.9544 | 27.5645 | 30.438 | 39.2173 |   |   |   |   |   |   |
| P-1 head (ft) | 40 | 38.8 | 37 | 35.6 | 33 | 31 | 25 |   |   |   |   |   |   |
| Difference | 21.6321 | 18.9352 | 14.9761 | 11.6456 | 5.4355 | 0.562 | -14.2173 |   |   |   |   |   |   |
| Flow with the valve wide open | 15.1901 | gpm |   |   |   |   |   |   |   |   |   |   |   |
| Per collector | 0.9494 | gpm | Under the 1.2 gpm limit even unthrottled. Set to 13 gpm on FM-1 with valve SV-2. |   |   |   |   |   |   |   |   |   |   |
| 2. P-2 tank loop |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pipe, 1-1/2 in (ft) | 36 |   |   |   |   |   |   |   |   |   |   |   |   |
| Elbows and tees as pipe (ft) | 44 |   |   |   |   |   |   |   |   |   |   |   |   |
| Pipe loss | 1.3584 | ft |   |   |   |   |   |   |   |   |   |   |   |
| Heat exchanger | 3.0053 | ft |   |   |   |   |   |   |   |   |   |   |   |
| Allowance for valves and tank ports | 1 | ft |   |   |   |   |   |   |   |   |   |   |   |
| Head needed | 5.3638 | ft |   |   |   |   |   |   |   |   |   |   |   |
| P-2 head at design flow | 8.9467 | ft |   |   |   |   |   |   |   |   |   |   |   |
| 3. Power |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Both pumps | 415 | W |   |   |   |   |   |   |   |   |   |   |   |
| Electricity | 1211.8 | kWh/yr |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Tanks**

| Tanks: drainback reservoir and expansion tank |   |   |   |   |   |
|---|---|---|---|---|---|
| Reservoir has to hold everything that drains off the roof and stay within the closet floor limit. |   |   |   |   |   |
| 1. Drainback reservoir, Closet 312 |   |   |   |   |   |
| Water that drains from pipe | 16.3852 | gal |   |   |   |
| Water that drains from collectors | 17.6 | gal |   |   |   |
| Total that drains back | 33.9852 | gal |   |   |   |
| Running level above tank bottom | 12 | in | 10 in over the outlet, so the pump does not pull air |   |   |
| Gallons per inch | 1.5 | gal/in |   |   |   |
| Level with pump off, cold | 34.6568 | in |   |   |   |
| Gallons in tank with pump off | 51.9852 | gal |   |   |   |
| Growth when hot (all loop water, 70 to 170 F) | 1.4235 | gal |   |   |   |
| Tank volume | 60 | gal |   |   |   |
| Air left above water, pump off and hot | 6.5913 | gal | Must stay above 5% of the tank |   |   |
| Weight brim full | 620.4 | lb | 900 lb maximum |   |   |
| With steel base | 680.4 | lb |   |   |   |
| Tank bottom EL. (floor 22.50 plus 4 in base) | 22.8333 | ft |   |   |   |
| Running water level EL. | 23.8333 | ft |   |   |   |
| Pump-off water level EL. | 25.7214 | ft |   |   |   |
| Top of tank EL. | 26.5 | ft |   |   |   |
| Reservoir | Volume (gal) | Gallons needed, pump off and hot | Holds it? | Full weight (lb) | Under 900 lb with base? |
| DB-30 | 30 | 47.4087 | No | 314.2 | Yes |
| DB-60 | 60 | 53.4087 | Yes | 620.4 | Yes |
| DB-80 | 80 | 57.0087 | Yes | 822.2 | Yes |
| DB-120 | 120 | 66.6087 | Yes | 1240.8 | No |
| 2. Expansion tank, drinking water side |   |   |   |   |   |
| Water heated: solar tanks, two heaters, pipe | 743 | gal |   |   |   |
| Density at coldest city water | 62.4044 | lb/cu ft |   |   |   |
| Density at tank high limit | 60.7919 | lb/cu ft |   |   |   |
| Growth of the water, less growth of the steel | 17.9989 | gal | Worst case: everything starts at city temperature and goes to the high limit with no draw |   |   |
| Smallest tank that holds pressure to the ceiling | 48.5203 | gal |   |   |   |
| Expansion tank | Volume (gal) | Max acceptance (gal) | Takes the growth? | Peak pressure (psi) | Result |
| TX-5 | 4.4 | 3.2 | No | over | Too small |
| TX-14 | 14 | 11.3 | No | over | Too small |
| TX-26 | 26 | 20 | Yes | 244.288 | Too small |
| TX-53 | 53 | 34 | Yes | 105.985 | OK |
| TX-80 | 80 | 60 | Yes | 88.1368 | OK |
| ET-1 (4.4 gal) stays and is not counted. Book factory charge is 40 psi; set the new tank to 65 psi before filling. |   |   |   |   |   |

**Sheet: Yearly**

| Yearly output and gas saved |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Method 1 is the f-chart method used across the trade. Method 2 is a plain daily heat balance, kept as a cross-check. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Sun on array (Btu/sf-day) | Load, draw heat (MMBtu) | X | Y | f, share of draw heat | Solar into tanks (MMBtu) | Pipe loss (MMBtu) | Solar delivered (MMBtu) | Gas not burned (Ccf) | Gas without solar (Ccf) | Share of gas | Method 2: tank temp (F) | Method 2: delivered (MMBtu) |
| Jan | 1146.07 | 31.0871 | 1.9356 | 0.394 | 0.2497 | 7.7615 | 0.6957 | 7.0658 | 85.7505 | 647.888 | 0.1324 | 75.3405 | 9.2439 |
| Feb | 1339.57 | 27.7444 | 1.8553 | 0.4661 | 0.3142 | 8.7169 | 0.5884 | 8.1284 | 98.6457 | 581.132 | 0.1697 | 80.309 | 10.1707 |
| Mar | 1543.06 | 26.494 | 2.2106 | 0.6225 | 0.4159 | 11.0192 | 0.5632 | 10.456 | 126.894 | 592.146 | 0.2143 | 92.56 | 13.103 |
| Apr | 1636.68 | 19.4282 | 3.0619 | 0.8714 | 0.5427 | 10.5435 | 0.4595 | 10.084 | 122.378 | 497.667 | 0.2459 | 106.946 | 13.1227 |
| May | 1700.96 | 16.6589 | 3.8642 | 1.0913 | 0.6348 | 10.5756 | 0.3865 | 10.1891 | 123.655 | 472.788 | 0.2615 | 117.906 | 14.0425 |
| Jun | 1836.49 | 13.5409 | 4.8081 | 1.4028 | 0.7498 | 10.1531 | 0.2885 | 9.8646 | 119.716 | 426.218 | 0.2809 | 129.899 | 13.2524 |
| Jul | 1899.89 | 12.3497 | 5.6188 | 1.6443 | 0.8168 | 10.0867 | 0.254 | 9.8328 | 119.33 | 420.492 | 0.2838 | 136.936 | 12.0957 |
| Aug | 1821.01 | 11.7616 | 6.125 | 1.6548 | 0.7987 | 9.3944 | 0.254 | 9.1404 | 110.927 | 413.355 | 0.2684 | 136.287 | 11.5076 |
| Sep | 1636.73 | 12.6578 | 5.6909 | 1.3375 | 0.6778 | 8.5797 | 0.3313 | 8.2485 | 100.103 | 415.501 | 0.2409 | 125.884 | 12.3265 |
| Oct | 1494.83 | 16.5474 | 4.339 | 0.9655 | 0.5363 | 8.8751 | 0.4527 | 8.4223 | 102.213 | 471.434 | 0.2168 | 111.733 | 11.7902 |
| Nov | 1208.44 | 22.7448 | 2.8978 | 0.5496 | 0.3218 | 7.3199 | 0.5664 | 6.7535 | 81.9603 | 537.916 | 0.1524 | 90.2633 | 9.2263 |
| Dec | 1043.18 | 28.6841 | 2.2547 | 0.3887 | 0.2268 | 6.5062 | 0.6846 | 5.8216 | 70.65 | 618.725 | 0.1142 | 77.0869 | 8.0815 |
| Year |   | 239.699 |   |   | 0.457 | 109.532 | 5.5247 | 104.007 | 1262.22 | 6095.26 | 0.2071 |   | 137.963 |
| Gas saved, net |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Heater gas without solar, after the laundry closes |   |   |   |   | 6095.26 | Ccf/yr | Last 12 months on the meter:  6,724 Ccf with the laundry running |   |   |   |   |   |   |
| Gas not burned because of solar |   |   |   |   | 1262.22 | Ccf/yr |   |   |   |   |   |   |   |
| Extra standby gas from storing at 140 F |   |   |   |   | 129.945 | Ccf/yr | High-side figure: counts everything the meter check left over as standby |   |   |   |   |   |   |
| Net gas saved |   |   |   |   | 1132.28 | Ccf/yr |   |   |   |   |   |   |   |
| Net share of water heater gas, method 1 |   |   |   |   | 0.1858 |   |   |   |   |   |   |   |   |
| Net share, method 2 (cross-check) |   |   |   |   | 0.2534 |   |   |   |   |   |   |   |   |
| Net gas saved against the last 12 months on the meter |   |   |   |   | 0.1684 |   |   |   |   |   |   |   |   |
| Gas saved by the laundry closing, not by solar |   |   |   |   | 628.738 | Ccf/yr |   |   |   |   |   |   |   |
| Recirculation loop, share of gas without solar |   |   |   |   | 0.4517 |   | The loop alone takes more gas than the array can save |   |   |   |   |   |   |
| Gas share if solar heated every gallon drawn, all year |   |   |   |   | 0.4773 |   | Even a perfect array stops here. 70% is out of reach |   |   |   |   |   |   |
| Yearly output per sq ft of collector |   |   |   |   | 203.139 | kBtu/sf |   |   |   |   |   |   |   |
| Method 1 treats the solar tanks as fully stirred, so it runs low for two tall tanks in series. Method 2 ignores cloudy-day swings, so it runs high. The true figure should land between them. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Options**

| Options compared |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Same weather and same load, each column its own equipment. Type over any yellow cell. Structure, stock and head limits are checked on the other sheets. |   |   |   |   |   |   |   |   |   |
|   | Selected | Rack at 25 deg | Rack at 45 deg | Three ST-264 tanks | Double-wall exchanger | 12 HS-410S, 6 a row | HS-408P black paint | One row only | Dining wing roof |
| Collectors | 16 | 16 | 16 | 16 | 16 | 12 | 16 | 8 | 16 |
| Gross area each (sq ft) | 32 | 32 | 32 | 32 | 32 | 40.2 | 32 | 32 | 32 |
| Intercept | 0.72 | 0.72 | 0.72 | 0.72 | 0.72 | 0.72 | 0.68 | 0.72 | 0.72 |
| Slope | 0.8 | 0.8 | 0.8 | 0.8 | 0.8 | 0.8 | 1.25 | 0.8 | 0.8 |
| Tilt (deg) | 35 | 25 | 45 | 35 | 35 | 35 | 35 | 35 | 35 |
| Storage (gal) | 528 | 528 | 528 | 792 | 528 | 528 | 528 | 528 | 528 |
| Exchanger UA | 15500 | 15500 | 15500 | 15500 | 10400 | 15500 | 15500 | 15500 | 15500 |
| Exchanger factor | 0.9743 | 0.9743 | 0.9743 | 0.9743 | 0.9621 | 0.9757 | 0.9603 | 0.987 | 0.9743 |
| Array (sq ft) | 512 | 512 | 512 | 512 | 512 | 482.4 | 512 | 256 | 512 |
| Solar delivered (MMBtu/yr) | 104.007 | 103.411 | 101.154 | 107.881 | 103.043 | 100.14 | 75.9318 | 62.3949 | 49.6768 |
| Against selected | 0 | -0.0057 | -0.0274 | 0.0372 | -0.0093 | -0.0372 | -0.2699 | -0.4001 | -0.5224 |
| Why not | Design | Less in winter, when gas use is highest | Less in summer; taller, more pump lift | Small gain; fills the floor the pumps need | Use this one if the city wants double wall | Over the wind limit: 603 lb a standoff (Array sheet) | Only 6 in stock | Half the roof Hiroshi cleared sits empty | Tree shade, and framing nobody has checked |
| Dining wing column uses the north-half shade readings, the better half. |   |   |   |   |   |   |   |   |   |
| X by month |   |   |   |   |   |   |   |   |   |
| Jan | 1.9356 | 1.9356 | 1.9356 | 1.749 | 1.9115 | 1.7994 | 2.9812 | 0.8244 | 1.9356 |
| Feb | 1.8553 | 1.8553 | 1.8553 | 1.6764 | 1.8321 | 1.7247 | 2.8574 | 0.7902 | 1.8553 |
| Mar | 2.2106 | 2.2106 | 2.2106 | 1.9975 | 2.183 | 2.055 | 3.4047 | 0.9415 | 2.2106 |
| Apr | 3.0619 | 3.0619 | 3.0619 | 2.7667 | 3.0237 | 2.8465 | 4.7159 | 1.3041 | 3.0619 |
| May | 3.8642 | 3.8642 | 3.8642 | 3.4917 | 3.816 | 3.5923 | 5.9516 | 1.6459 | 3.8642 |
| Jun | 4.8081 | 4.8081 | 4.8081 | 4.3446 | 4.7482 | 4.4698 | 7.4054 | 2.0479 | 4.8081 |
| Jul | 5.6188 | 5.6188 | 5.6188 | 5.0771 | 5.5487 | 5.2235 | 8.654 | 2.3932 | 5.6188 |
| Aug | 6.125 | 6.125 | 6.125 | 5.5345 | 6.0486 | 5.6941 | 9.4337 | 2.6088 | 6.125 |
| Sep | 5.6909 | 5.6909 | 5.6909 | 5.1423 | 5.6199 | 5.2905 | 8.765 | 2.4239 | 5.6909 |
| Oct | 4.339 | 4.339 | 4.339 | 3.9207 | 4.2849 | 4.0338 | 6.6829 | 1.8481 | 4.339 |
| Nov | 2.8978 | 2.8978 | 2.8978 | 2.6185 | 2.8617 | 2.6939 | 4.4632 | 1.2343 | 2.8978 |
| Dec | 2.2547 | 2.2547 | 2.2547 | 2.0374 | 2.2266 | 2.0961 | 3.4727 | 0.9604 | 2.2547 |
| Y by month |   |   |   |   |   |   |   |   |   |
| Jan | 0.394 | 0.3693 | 0.4078 | 0.394 | 0.3891 | 0.3718 | 0.3668 | 0.1996 | 0.1787 |
| Feb | 0.4661 | 0.4492 | 0.4661 | 0.4661 | 0.4603 | 0.4398 | 0.4339 | 0.2361 | 0.2473 |
| Mar | 0.6225 | 0.6175 | 0.6142 | 0.6225 | 0.6147 | 0.5874 | 0.5795 | 0.3153 | 0.3961 |
| Apr | 0.8714 | 0.8891 | 0.8271 | 0.8714 | 0.8605 | 0.8222 | 0.8112 | 0.4414 | 0.5809 |
| May | 1.0913 | 1.1504 | 1.0108 | 1.0913 | 1.0777 | 1.0298 | 1.016 | 0.5528 | 0.7055 |
| Jun | 1.4028 | 1.4932 | 1.2737 | 1.4028 | 1.3853 | 1.3237 | 1.306 | 0.7106 | 0.9259 |
| Jul | 1.6443 | 1.7467 | 1.498 | 1.6443 | 1.6238 | 1.5515 | 1.5308 | 0.8329 | 1.0852 |
| Aug | 1.6548 | 1.7079 | 1.5411 | 1.6548 | 1.6342 | 1.5615 | 1.5406 | 0.8382 | 1.0698 |
| Sep | 1.3375 | 1.3442 | 1.3037 | 1.3375 | 1.3208 | 1.262 | 1.2451 | 0.6775 | 0.8241 |
| Oct | 0.9655 | 0.934 | 0.9655 | 0.9655 | 0.9535 | 0.9111 | 0.8989 | 0.4891 | 0.532 |
| Nov | 0.5496 | 0.5168 | 0.5678 | 0.5496 | 0.5427 | 0.5186 | 0.5116 | 0.2784 | 0.2606 |
| Dec | 0.3887 | 0.3623 | 0.4034 | 0.3887 | 0.3839 | 0.3668 | 0.3619 | 0.1969 | 0.166 |
| Solar delivered by month (MMBtu) |   |   |   |   |   |   |   |   |   |
| Jan | 7.0658 | 6.4118 | 7.4256 | 7.4044 | 6.9801 | 6.7246 | 4.5203 | 3.7629 | 1.0809 |
| Feb | 8.1284 | 7.7436 | 8.1284 | 8.4194 | 8.0343 | 7.7421 | 5.8234 | 4.387 | 2.8919 |
| Mar | 10.456 | 10.3568 | 10.2905 | 10.7802 | 10.3434 | 9.9887 | 7.8565 | 5.8263 | 5.6795 |
| Apr | 10.084 | 10.3069 | 9.5166 | 10.3965 | 9.9862 | 9.6809 | 7.6709 | 5.8853 | 6.0906 |
| May | 10.1891 | 10.741 | 9.4039 | 10.5103 | 10.1002 | 9.826 | 7.8098 | 6.2017 | 6.0651 |
| Jun | 9.8646 | 10.4213 | 9.0097 | 10.1692 | 9.7918 | 9.5705 | 7.7174 | 6.3414 | 6.3309 |
| Jul | 9.8328 | 10.3181 | 9.0766 | 10.1388 | 9.7702 | 9.5843 | 7.7793 | 6.5908 | 6.5044 |
| Aug | 9.1404 | 9.3823 | 8.5909 | 9.4461 | 9.0826 | 8.9142 | 7.1487 | 6.1646 | 5.8168 |
| Sep | 8.2485 | 8.2903 | 8.0368 | 8.5644 | 8.1848 | 7.9992 | 6.1428 | 5.2934 | 4.5044 |
| Oct | 8.4223 | 8.0979 | 8.4223 | 8.7693 | 8.3435 | 8.1103 | 5.9777 | 5.0606 | 3.4062 |
| Nov | 6.7535 | 6.1679 | 7.0745 | 7.1034 | 6.6768 | 6.4543 | 4.2317 | 3.7649 | 1.223 |
| Dec | 5.8216 | 5.1735 | 6.1778 | 6.1786 | 5.7494 | 5.5451 | 3.2533 | 3.1161 | 0.0831 |

**Sheet: Climate**

| Climate and site sun |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Solar and temperatures from dallas\_climate\_sheet.csv. Solar access from the site survey. |   |   |   |   |   |   |   |   |   |   |
| Month | Days | Solar, 18 deg tilt (kWh/m2-day) | Solar, 33 deg | Solar, 48 deg | Average air (F) | Daytime air (F) | City water (F) | Sun access, main roof south half | Sun access, dining wing north half | Facing and row-shade factor |
| Jan | 31 | 3.4 | 3.8 | 4 | 46 | 52 | 52 | 0.97 | 0.44 | 0.974 |
| Feb | 28 | 4.1 | 4.4 | 4.4 | 50 | 56 | 52 | 0.98 | 0.52 | 0.98 |
| Mar | 31 | 4.9 | 5 | 4.9 | 58 | 64 | 58 | 0.99 | 0.63 | 0.986 |
| Apr | 30 | 5.4 | 5.3 | 4.9 | 66 | 72 | 65 | 0.99 | 0.66 | 0.994 |
| May | 31 | 5.9 | 5.5 | 4.9 | 74 | 80 | 72 | 0.99 | 0.64 | 1 |
| Jun | 30 | 6.4 | 5.9 | 5.1 | 82 | 88 | 79 | 1 | 0.66 | 1 |
| Jul | 31 | 6.6 | 6.1 | 5.3 | 86 | 92 | 83 | 1 | 0.66 | 1 |
| Aug | 31 | 6.1 | 5.9 | 5.3 | 86 | 92 | 85 | 0.99 | 0.64 | 0.997 |
| Sep | 30 | 5.3 | 5.3 | 5.1 | 78 | 84 | 82 | 0.99 | 0.61 | 0.989 |
| Oct | 31 | 4.6 | 4.9 | 4.9 | 68 | 74 | 74 | 0.98 | 0.54 | 0.982 |
| Nov | 30 | 3.6 | 4 | 4.2 | 56 | 62 | 64 | 0.97 | 0.46 | 0.976 |
| Dec | 31 | 3.1 | 3.5 | 3.7 | 47 | 53 | 56 | 0.96 | 0.41 | 0.972 |
| Facing and row-shade factor: the racks follow the joists, so the array faces 162 deg true (18 deg east of south). That costs up to 2.3% in winter and nothing in summer. |   |   |   |   |   |   |   |   |   |   |
| It also includes shade from Row 1 on Row 2 (under 1.5% on Row 2 in December). Both were worked out from sun angles for 32.8 N. If you change the rack tilt or row spacing, treat this column as close, not exact. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Book**

| Equipment book values used |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Copied from shop\_equipment\_book\_2026-04.xlsx. Prices left out on purpose. |   |   |   |   |   |   |   |   |   |   |
| Collectors |   |   |   |   |   |   |   |   |   |   |
| Model | Type | Width x height (in) | Gross area (sq ft) | Intercept (gross) | Slope, Btu/hr-sq ft-F (gross) | Dry weight (lb) | Fluid volume (gal) | Headers | In stock |   |
| HS-408S | Flat plate, selective absorber | 48.25 x 96.25 | 32 | 0.72 | 0.8 | 104 | 1.1 | 1 in copper, 4 port | 18 |   |
| HS-410S | Flat plate, selective absorber | 48.25 x 120.25 | 40.2 | 0.72 | 0.8 | 131 | 1.3 | 1 in copper, 4 port | 14 |   |
| HS-408P | Flat plate, black paint absorber | 48.25 x 96.25 | 32 | 0.68 | 1.25 | 101 | 1.1 | 1 in copper, 4 port | 6 |   |
| VT-30 | Evacuated tube, heat pipe, 30 tube | 94 x 79 | 51.6 | 0.41 | 0.17 | 212 | 0.5 | 1 in copper manifold | 0 |   |
| Racks |   |   |   |   |   |   |   |   |   |   |
| Model | Tilt (deg) | Low leg heights (in) | Weight per collector, with rail (lb) |   | Wt, 12 in leg | Wt, 24 in leg | Wt, 36 in leg |   |   |   |
| TR-25 | 25 | 12, 24, 36 | 38 / 43 / 48 |   | 38 | 43 | 48 |   |   |   |
| TR-35 | 35 | 12, 24, 36 | 40 / 45 / 50 |   | 40 | 45 | 50 |   |   |   |
| TR-45 | 45 | 12, 24, 36 | 42 / 47 / 52 |   | 42 | 47 | 52 |   |   |   |
| Pumps |   |   |   |   |   |   |   |   |   |   |
| Model | Body | Motor | Head at 0 gpm (ft) | 5 gpm | 8 gpm | 10 gpm | 13 gpm | 15 gpm | 20 gpm | Watts at 13 gpm |
| CP-15 | Cast iron | 1/25 hp, 115 V | 15 | 13.6 | 12.2 | 11 | 8.8 | 7.2 | 2.5 | 85 |
| CP-26 | Cast iron | 1/8 hp, 115 V | 26 | 25 | 23.6 | 22.4 | 20 | 18.2 | 12.5 | 185 |
| CP-40 | Cast iron | 1/3 hp, 115 V | 40 | 38.8 | 37 | 35.6 | 33 | 31 | 25 | 330 |
| CP-65 | Cast iron | 3/4 hp, 208 V 3 ph | 65 | 64 | 62.5 | 61 | 58 | 56 | 49 | 790 |
| CP-15SS | Stainless | 1/25 hp, 115 V | 15 | 13.6 | 12.2 | 11 | 8.8 | 7.2 | 2.5 | 85 |
| CP-26SS | Stainless | 1/8 hp, 115 V | 26 | 25 | 23.6 | 22.4 | 20 | 18.2 | 12.5 | 185 |
| Storage tanks |   |   |   |   |   |   |   |   |   |   |
| Model | Volume (gal) | Shell diameter bare (in) | Diameter with field jacket (in) | Height (in) | Empty weight (lb) | ASME stamp | Working pressure (psi) |   |   |   |
| ST-119 | 119 | 24 | 28 | 68 | 310 | No | 150 |   |   |   |
| ST-264 | 264 | 30 | 36 | 92 | 690 | Yes | 125 |   |   |   |
| ST-500 | 500 | 42 | 48 | 96 | 1280 | Yes | 125 |   |   |   |
| Drainback reservoirs |   |   |   |   |   |   |   |   |   |   |
| Model | Volume (gal) | Diameter (in) | Height (in) | Empty weight (lb) | Gallons per inch of height |   |   |   |   |   |
| DB-30 | 30 | 18 | 32 | 64 | 1 |   |   |   |   |   |
| DB-60 | 60 | 22 | 44 | 120 | 1.5 |   |   |   |   |   |
| DB-80 | 80 | 24 | 50 | 155 | 1.8 |   |   |   |   |   |
| DB-120 | 120 | 28 | 52 | 240 | 2.6 |   |   |   |   |   |
| Heat exchangers |   |   |   |   |   |   |   |   |   |   |
| Model | Type | UA at 13 gpm both sides (Btu/hr-F) | Pressure drop at 13 gpm, each side (ft) |   |   |   |   |   |   |   |
| BP-10 | Brazed plate, stainless, single wall | 5200 | 5.8 |   |   |   |   |   |   |   |
| BP-30 | Brazed plate, stainless, single wall | 15500 | 3.1 |   |   |   |   |   |   |   |
| BP-50 | Brazed plate, stainless, single wall | 27000 | 1.9 |   |   |   |   |   |   |   |
| BP-30DW | Brazed plate, stainless, double wall vented | 10400 | 4.4 |   |   |   |   |   |   |   |
| Expansion tanks |   |   |   |   |   |   |   |   |   |   |
| Model | Use | Tank volume (gal) | Max acceptance (gal) |   |   |   |   |   |   |   |
| TX-5 | Potable | 4.4 | 3.2 |   |   |   |   |   |   |   |
| TX-14 | Potable | 14 | 11.3 |   |   |   |   |   |   |   |
| TX-26 | Potable | 26 | 20 |   |   |   |   |   |   |   |
| TX-53 | Potable | 53 | 34 |   |   |   |   |   |   |   |
| TX-80 | Potable | 80 | 60 |   |   |   |   |   |   |   |
| SX-15 | Solar, antifreeze rated | 15 | 11.3 |   |   |   |   |   |   |   |
| SX-30 | Solar, antifreeze rated | 30 | 18 |   |   |   |   |   |   |   |
| Pipe |   |   |   |   |   |   |   |   |   |   |
| Item | Inside diameter (in) | Volume (gal/ft) |   |   |   |   |   |   |   |   |
| 1 in copper type L | 1.025 | 0.043 |   |   |   |   |   |   |   |   |
| 1-1/4 in copper type L | 1.265 | 0.065 |   |   |   |   |   |   |   |   |
| 1-1/2 in copper type L | 1.505 | 0.092 |   |   |   |   |   |   |   |   |
| 2 in copper type L | 1.985 | 0.161 |   |   |   |   |   |   |   |   |

… (1 more sheets in the original file: Log)

## Ewing\_House\_Design\_Memo.docx

[Open the file](output/Ewing_House_Design_Memo.docx) · Word document, 39 KB

**Memo**

**To:** Natalie Payne **From:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_ **Date:** April 17, 2026  
**Re:** Ewing House solar hot water, job 26-0417

The design is a **drainback system: 16 flat plate collectors on the main roof, 528 gallons of solar storage in Room 104, and a 60 gallon drainback tank in Closet 312.** It fits inside Hiroshi's limits and everything main is in Hector's book. It should cut water heater gas by **about 20 percent, not 70**. SH-1 stands alone for Hiroshi and is ready once you have checked it. The questions at the end need answers before we order or prefab.

##### What I picked and why

| **Part**       | **Pick**                                  | **Why**                                                                                                                                                |
|----------------|-------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|
| **System**     | Drainback, plain water                    | Roof drains by gravity when the pump stops, with or without power. No antifreeze for Keith to test. -2 F and a 61 hour outage have both happened here. |
| **Collectors** | 16 HS-408S, two rows of 8, 35 deg         | Most the roof allows. 28 standoffs of Ethan's 32, 549 lb wind each (limit 600), 199 lb per joist per row (limit 300).                                  |
| **Rack legs**  | 36 in.                                    | Pipe leaves the new hood 18 in. up, so the rows must sit high to drain to it. With 24 in. legs Row 1 is 9 in. too low.                                 |
| **Reservoir**  | DB-60, Closet 312                         | Holds the 34 gallons that drain back. 680 lb brim full with its base (limit 900). Up there, a 115 V pump can do the lift.                              |
| **Pumps**      | CP-40 and CP-15SS                         | Solar loop needs 27 ft at 12.8 gpm; CP-40 makes 33. Stainless on the drinking water side.                                                              |
| **Storage**    | Two ST-264                                | 30 in. shells pass the 34 in. door. The house uses twice their volume on its lightest day.                                                             |
| **Showers**    | MX-150 mixing valve, TX-53 expansion tank | Solar can send 170 F water to the heaters and there is no mixing valve today. The small existing expansion tank cannot take the added water.           |

**Load.** Otis's logger read 10,300 gallons a day, but it sat where the recirculation loop also passes. About 8,400 of that is the loop going round. Real use in February was 1,930 gallons a day. With the laundry gone and headcount month by month, I designed to 1,140 in summer and 1,650 in January. Load plus loop accounts for 94 percent of the heat on the gas bills; the rest is about what the heaters lose standing.

**Tie-in.** The solar tanks connect at V-7 and V-8 with no outage. The mixing valve and moving the recirculation return take the one night Sophia gave us, after July 1. The return has to move, or 117 F loop water would run through the solar tanks all day. SH-7 has the hour by hour.

##### For Julie Johnston (paste into an email)

[TABLE]

Behind it: 104 MMBtu a year delivered and 1,130 Ccf a year saved, net of the extra gas to store at 140 F, against 6,100 Ccf without solar. The 25 percent is a simpler cross-check that runs high. If the winter cots end after 2028-29, the share is still about 20 percent.

##### What I turned down

- **Dining wing roof (Otis's vote).** Closer and easier, but the pecans cut the sun to 41 to 66 percent on its better half. Output falls by about half, and Hiroshi has not looked at that framing.

- **Antifreeze, and the VT-30 tubes that need it.** This is what killed the 1984 system.

- **Reservoir in Room 104.** Needs 50 ft of pump head. Only the CP-65 does that, and it wants three-phase power from the far end of the building.

- **HS-410S collectors.** Eight a row puts 689 lb of wind on each standoff. Six a row still comes to 603.

- **ST-500 tank, or a third ST-264.** The first is 42 in. wide and will not pass the door. The second adds 4 percent and takes the floor the pumps need.

##### Still needs a decision

| **Who**                       | **Question**                                                                                                                                                                                                                                                    | **What I assumed**                                                 |
|-------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------|
| **Sophia**                    | May we raise the heaters from 125 to 140 F, with the new valve sending out 125 as now? Solar-warmed water should pass through 140 F to control Legionella, and some residents are just out of hospital. Whoever advises her on resident health should see this. | Yes. Solar stays off until the valve is in and tested.             |
| **Hiroshi**                   | Rows are pitched to drain, so 36 in. legs stretch to 43 7/8 in. at J6. Is that inside his letter?                                                                                                                                                               | Yes. Noted on SH-1.                                                |
| **City, through your permit** | Will they accept a single wall heat exchanger with plain water in the loop?                                                                                                                                                                                     | Yes. If not, BP-30DW drops in and costs 1 percent of output.       |
| **Otis or Keith**             | Tape Closet 312: door, mop sink, chase. Mark V-7, V-8 and the hot main in Room 104. None of these are dimensioned in what we have.                                                                                                                              | Layout on SH-6. Order the steel base after.                        |
| **Hector**                    | Back leg spacing on the TR-35, port heights on the ST-264, size of the TX-53, relay rating on the DC-2.                                                                                                                                                         | 6 ft-7 in. back leg spacing. Must be settled before posts are set. |
| **You and Sophia**            | Do we offer to insulate the bare recirculation pipe above the second and third floor ceilings? The loop takes about 45 percent of the heater gas. Cutting its loss by 40 percent would save as much as the solar.                                               | Not in this design.                                                |

## Ewing\_House\_Drawings\_SH1-SH7.pdf

[Open the file](output/Ewing_House_Drawings_SH1-SH7.pdf) · PDF, 65 KB

```
--- page 1 of 7 ---
Blackland
Community Energy
EWING HOUSE
Solar hot water
1418 S. Ewing Ave.
Dallas, TX 75216
Job 26-0417
SHEETS
SH-1
Roof plan, standoffs
SH-2
Array and roof pipe
SH-3
Rack and hood details
SH-4
Piping schematic
SH-5
Elevation, roof to 104
SH-6
Room 104, Closet 312
SH-7
Schedule and controls
Date
April 17, 2026
Scale
1/8" = 1'-0"
Drawn by
Checked by
Revision
For review
Roof plan and standoffs
SH-1
ROOF PLAN
1/8" = 1'-0"   Base: A-5, field verified 03/18/2026
J1
J2
J3
J4
J5
J6
J7
J8
J9
J10
J11
J12
J13
J14
J15
J16
J17
J18
J19
LINE A
LINE B
LINE C
High line
EL. 34.00
Stair / elev.
10'-0" high
RTU-1
5'-0" high
RTU-2
5'-6" high
Roof hatch
4" VTR, 18" high
4" VTR
EF-1
RD
RD
33.17
33.33
33.50
33.67
33.83
33.89
33.17
33.33
33.50
33.67
33.83
34.00
33.89
1984 pipe curb, new hood by Richards.
Two side outlets, SOUTH face. CL curb 66'-0" from
west face, 42'-0" from line A wall face.
A1
A2
A3
A4
A5
A6
A7
B1
B2
B3
B4
B5
B6
B7
SC-1   ROW 1, 8 x HS-408S, 35 DEG
C1
C2
C3
C4
C5
C6
C7
D1
D2
D3
D4
D5
D6
D7
SC-2   ROW 2, 8 x HS-408S, 35 DEG
10'-0"
6'-7"
11'-5"
6'-7"
1'-5"
28'-0" to J6
5'-0"
5'-0"
5'-0"
5'-0"
5'-0"
5'-0"
96'-0"
52'-0"
No standoffs J13 to J19. Deck around RTU-2 is
soft: keep people and loads off it.
Standoffs allowed only J6 to J12, line A to line B, and 6 ft or more in from line A wall.
Roof pipe, see SH-2
PLAN N
TRUE N
Array faces
162 deg true
STANDOFF LOCATIONS  (28 total, 32 in the roofer's quote)
Standoffs
Where
North of face of line A wall
East of face of west wall
A1 to A7
Row 1, front rail
10'-0"
28, 33, 38, 43, 48, 53, 58 ft (over J6 to J12)
B1 to B7
Row 1, back rail
16'-7"
28, 33, 38, 43, 48, 53, 58 ft (over J6 to J12)
C1 to C7
Row 2, front rail
28'-0"
28, 33, 38, 43, 48, 53, 58 ft (over J6 to J12)
D1 to D7
Row 2, back rail
34'-7"
28, 33, 38, 43, 48, 53, 58 ft (over J6 to J12)
All standoffs: 6 in. pipe posts, welded boots and flashing by Richards Roofing (TPO warranty to 2039). Center each post on
the joist, measured off column lines. Attachment to the joist per the detail sealed by Alvarado Structural.
Rail spacing of 6'-7" is the 96 1/4 in. collector laid at 35 deg with the back leg at its top edge. Check it against the TR-35 rack
sheet before posts are set. If the back leg lands elsewhere, lines B and D move with it and stay over the same joists.
LOADS FOR THE ENGINEER  (service level)
Item
This layout
Letter of 3/27/2026
Wind, 30 psf on 256 sq ft per row, 14 standoffs
549 lb each, up or down
600 lb
Filled collectors, rack and rail, inside joist (J7 to J11)
199 lb per row
300 lb per row
Same, end joists J6 and J12
156 lb per row
300 lb per row
Roof pipe on stands, two pipes full, insulated
6 lb per ft
10 lb per ft
Low legs, nominal
36 in.
36 in.
Each row is pitched 1/4 in. per ft to drain, so the 36 in. legs telescope from 36 3/8 in. at J12 to 43 7/8 in. at J6.
Engineer to confirm this is within the letter. Tank in Closet 312: 620 lb brim full plus about 60 lb of steel base;
limit 900 lb.
KEY
Standoff
Collector
Solar supply (cool, up)
Solar return (hot, down)
Standoffs allowed
J13 to J17, no added load
Elevations in feet, first floor = 0.00. No new roof
openings anywhere. No wood blocks on the
membrane.

--- page 2 of 7 ---
Blackland
Community Energy
EWING HOUSE
Solar hot water
1418 S. Ewing Ave.
Dallas, TX 75216
Job 26-0417
SHEETS
SH-1
Roof plan, standoffs
SH-2
Array and roof pipe
SH-3
Rack and hood details
SH-4
Piping schematic
SH-5
Elevation, roof to 104
SH-6
Room 104, Closet 312
SH-7
Schedule and controls
Date
April 17, 2026
Scale
1/4" = 1'-0"
Drawn by
Checked by
Revision
For review
Array and roof piping
SH-2
ARRAY AND ROOF PIPING PLAN
1/4" = 1'-0"
J6
J7
J8
J9
J10
J11
J12
J13
LINE B
4" VTR, 18" high
4" VTR
1
2
3
4
5
6
7
8
SC-1: ROW 1, eight HS-408S on TR-35, 36 in. low legs. Row pitched 1/4 in. per ft, low end EAST
1
2
3
4
5
6
7
8
SC-2: ROW 2, eight HS-408S on TR-35, 36 in. low legs. Row pitched 1/4 in. per ft, low end EAST
HOOD
S1
S2
S3
S4
S5
R1
R2
R3
R4
R5
R6
R7
2'-2 1/4"
34'-7" Row 1 return, behind rack
34'-7" Row 2 return, behind rack
18'-0" supply
10'-6" supply
18'-0" return
2'-9"
4'-10"
5'-0"
Bank 32'-10"   (8 at 49 1/4 in.)
1'-5"
1'-5"
11'-5" clear aisle
6'-7"
6'-7"
Supply in: bottom header, east end
Supply in: bottom header, east end. Crosses over the
return main at EL. 36.89, about 12 in. above it
Return out: top header, west end (high point)
Return out: top header, west end (highest point in the loop)
Mains run side by side on shared stands
Work from the west
side of the pipes. Deck
is soft around RTU-2
and out to about J13.
Walk in from the west end of the aisle. Do not step over or lean on the pipe.
PIPE POINTS
Pt
East
(ft)
North
(ft)
Pipe
from
hood
Pipe
CL
EL.
Above
deck
S1
66.4
41.25
0.00
35.50
18 3/4"
S2
66.4
38.5
2.75
35.56
20"
S3
61.6
38.5
7.55
35.66
21 1/4"
S4
61.6
28.0
18.05
35.88
26 1/2"
S5
61.6
10.0
36.05
36.25
35 1/2"
R1
65.6
41.25
0.00
35.50
18 3/4"
R2
65.6
39.5
1.75
35.54
19 1/2"
R3
60.6
39.5
6.75
35.64
20 3/4"
R4
60.6
35.5
10.75
35.72
22 3/4"
R5
60.6
17.5
28.75
36.10
31 3/4"
R6
26.0
17.5
63.35
36.82
40 1/2"
R7
26.0
35.5
45.35
36.44
31 1/2"
East is from the face of the west wall, north from
the face of line A wall. Above deck is to pipe
center: set stands by it. All roof pipe falls 1/4 in.
per ft to the hood with no dip.
HEADERS
EL.
Row 1
Row 2
Deck at front rail
33.29
33.67
Bottom header,
east end
36.54
36.92
Bottom header,
west end
37.23
37.60
Top header, west
end
41.83
42.20
NOTES
1.
Pipe is 1-1/2 in. type L copper everywhere on
the roof. No reducers: rows balance on pipe
alone (0.78 and 0.82 gpm per collector).
2.
No valves, vents, check valves or low spots on
the roof. Anything that holds water will freeze
and split.
3.
Plug bottom header at west end and top header
at east end of each row. Unions between
collectors. Returns drop about 5 ft from the top
header to R6, and 5 ft-9 in. to R7.
4.
Pipe stands: adjustable, with pads, 6 ft apart at
most, about 18 shown as heavy ticks. 4 ft is the
tallest stand; tallest here is 40 1/2 in.
5.
Insulation 1-1/2 in. thick with aluminum jacket,
after the drain test. Within 10 ft of collectors use
fiberglass, not rubber.
6.
Sensor S1 sits on the Row 1 top header, west
end. Run its wire under the return jacket and
through the return outlet. No other roof opening.
7.
Let long runs slide on the stands. Offset elbows
at each end take the growth (about 3/4 in. in 35
ft).
8.
Parapet is 30 in. Tie off when working within 15
ft of the edge.

--- page 3 of 7 ---
Blackland
Community Energy
EWING HOUSE
Solar hot water
1418 S. Ewing Ave.
Dallas, TX 75216
Job 26-0417
SHEETS
SH-1
Roof plan, standoffs
SH-2
Array and roof pipe
SH-3
Rack and hood details
SH-4
Piping schematic
SH-5
Elevation, roof to 104
SH-6
Room 104, Closet 312
SH-7
Schedule and controls
Date
April 17, 2026
Scale
As noted
Drawn by
Checked by
Revision
For review
Rack, row pitch and
hood details
SH-3
1  ROW ELEVATION, LOOKING NORTH
1/4" = 1'-0"   Both rows the same
Roof deck, level
43 7/8 in
J6
42 5/8 in
J7
41 3/8 in
J8
40 1/8 in
J9
38 7/8 in
J10
37 5/8 in
J11
36 3/8 in
J12
5'-0"
5'-0"
5'-0"
5'-0"
5'-0"
5'-0"
1'-5"
1'-5"
Supply in,
low end
Return out, high end
Falls 1/4 in. per ft to the east (8 1/4 in. over the bank)
Leg heights are deck to bottom edge bracket. Nominal 36 in. leg, stretched up to 7 7/8 in. at J6 (10 in. allowed).
SETTING THE RACKS
1.
Snap lines A, B, C and D from column line A and the west face, not
from the parapet cap. Sheet SH-1 has the distances.
2.
Set J12 and J6 front legs to the heights shown. String a line
between them and set the rest to it.
3.
Back legs: same pitch. The top edge bracket sits 55 1/4 in. above
the bottom edge bracket. Deck is 1 5/8 in. higher at the back rail
than at the front.
4.
Check with a digital level on the bottom header before piping. The
header must fall east over its whole length.
5.
Rail spans 5 ft between standoffs, the most the rack allows. Ends
hang over 1 ft-5 in. (2 ft allowed).
6.
Bond racks and collector frames together and to building ground.
7.
Leave collectors covered until the loop has been filled and run. Dry
collectors get hot enough to burn.
2  RACK, LOOKING WEST
1/2" = 1'-0"   Shown at J12
Supply header CL
Return header
36 3/8 in
7'-5 7/8"
6'-7" rail spacing
96 1/4 in. collector, 35 deg
Return pipe on stand
with pad, 11 in. behind
the back rail
Standoff,
6 in. post
SOUTH
NORTH
3  CURB AND HOOD, LOOKING NORTH
3/4" = 1'-0"   Hood by Richards Roofing
RETURN
SUPPLY
18 3/4 in.
9 5/8 in.
7 1/4 in.
2'-0" curb
14 in. curb
Deck EL. 33.94
HOOD NOTES
1.
Two outlets in the SOUTH face, both with pipe center at EL.
35.50. That is 18 3/4 in. above the deck. The survey minimum is
18 in.; do not let the roofer set it higher than 35.50 without calling
the office. All pipe elevations start here.
2.
Return on the WEST side (65.6 ft from west face), supply on the
EAST side (66.4 ft). Outlets sized for 1-1/2 in. copper with 1-1/2
in. insulation, about 5 in. across.
3.
Seal insulation to the outlet collar. No pipe support off the hood.
4.
Both pipes turn down inside the hood and drop through Closet
312. See SH-5.
5.
Sensor wire S1 shares the return outlet.

--- page 4 of 7 ---
Blackland
Community Energy
EWING HOUSE
Solar hot water
1418 S. Ewing Ave.
Dallas, TX 75216
Job 26-0417
SHEETS
SH-1
Roof plan, standoffs
SH-2
Array and roof pipe
SH-3
Rack and hood details
SH-4
Piping schematic
SH-5
Elevation, roof to 104
SH-6
Room 104, Closet 312
SH-7
Schedule and controls
Date
April 17, 2026
Scale
Not to scale
Drawn by
Checked by
Revision
For review
Piping schematic and
tie-in
SH-4
PIPING SCHEMATIC
Not to scale.  Thick colored lines are new. Thin gray lines are existing.
ROOM 104  (first floor, EL. 0.00)
CLOSET 312
(third floor, EL. 22.50)
ROOF
Chase, 16 x 20 in.
SC-1  ROW 1
8 x HS-408S
SC-2  ROW 2
8 x HS-408S
Solar return, 1-1/2 in., falls 1/4 in. per ft to hood
Solar supply, 1-1/2 in., falls 1/4 in. per ft back to hood
Hood, two side outlets
S1
Pump off
Running
DB-1
RV-1
SV-1
P-1
SV-2
FM-1
DV-1 fill and drain
HX-1
BP-30
Riser
T-1
ST-264
264 gal
T&P, 125 psi
Drain
T-2
ST-264
264 gal
T&P, 125 psi
Drain
Crossover
SV-3
P-2
SV-4
2 in. CW from city meter
RPZ
PR
PRV 65
CW to building
V-1
CK-1
Old 3/4 in. HWR tee:
cut out, no stub left
V-7
BM-1
V-9  CLOSED
V-8
CK-3
BM-1
ET-2
TX-53, 65 psi
New 3/4 in. HWR tee
CK-5
SV-9
ET-1 stays
WH-1
100 gal gas
Set to 140 F
existing
T&P
WH-2
100 gal gas
Set to 140 F
existing
T&P
2 in. HW
SV-5
New 1-1/2 in. cold tee
1-1/2 in. cold water to mixing valve. Taken ahead of the solar tanks, so it is always cold
SV-6
CK-4
SV-7
MX-1
H
C
S4
125 F, 2 in. HW to
building and kitchen
3/4 in. HWR from building
V-5
RCP-1
CK-2
V-6
SV-8
CK-6
S2
S3
DC-1
Controller DC-2
S1 to S4 in
P-1 and P-2 out
120 V, LP-1
Valve
Normal running
Solar out of service
V-7, V-8
OPEN
CLOSED
V-9
CLOSED
OPEN
SV-1, SV-2
Open. SV-2 throttled to 13
gpm, tagged
Leave open. Water must be
able to drain
SV-5 to SV-9
Open
Open
Pumps
On controller
Off at DC-1
CK-3 stops loop water going backward through the solar tanks. CK-4, 5 and 6
keep each leg of the mixing valve going one way.
READ THIS FIRST
1.
No check valve anywhere in the solar loop (orange and blue, roof to HX-1). If P-1 comes with one inside, take it out.
Water has to run back through the pump when it stops.
2.
Plain water only in the solar loop. No antifreeze. HX-1 is single wall.
3.
The recirc return moves from ahead of V-7 to after V-8. Left where it is, 117 F loop water would run through the solar
tanks all day.
4.
Nobody showers on this system until MX-1 is in and proven. Solar can send 170 F water to the heaters.
FLOWS AND HEADS
Pump
gpm
ft
P-1
12.8
27.3
P-2
12.8
5.4

--- page 5 of 7 ---
Blackland
Community Energy
EWING HOUSE
Solar hot water
1418 S. Ewing Ave.
Dallas, TX 75216
Job 26-0417
SHEETS
SH-1
Roof plan, standoffs
SH-2
Array and roof pipe
SH-3
Rack and hood details
SH-4
Piping schematic
SH-5
Elevation, roof to 104
SH-6
Room 104, Closet 312
SH-7
Schedule and controls
Date
April 17, 2026
Scale
3/16" = 1'-0"
Drawn by
Checked by
Revision
For review
Elevation, collectors to
Room 104
SH-5
ELEVATION, LOOKING EAST
3/16" = 1'-0"   North on the left. Pipe at different distances is shown on one plane.
T-1
T-2
SC-1  ROW 1
SC-2  ROW 2
P-1, CL EL. 3.00
HX-1, CL EL. 4.50
P-2, CL EL. 3.00
Running water EL. 23.83
Pump-off water EL. 25.72
DB-1 (DB-60) on 4 in. steel base.
Tank bottom EL. 22.83, top EL. 26.50
Return enters top head, above the water
Outlet EL. 23.00
Supply up (blue)
Water down to P-1 (orange). Both 1-1/2 in. in chase, 16 x 20 in. clear
Hood outlets, south face,
pipe CL EL. 35.50
ROOM 104
CLOSET 312
Solar tanks 7'-8" high on the 1984 pad,
9'-6" clear overhead
Mains fall 1/4 in.
per ft to the hood
Highest water, EL. 42.20 (Row 2, west end)
Dashed blue: west (high) end of each row. Dashed orange: returns at the west end.
P-1 lift 18'-4 3/8"
1ST FLOOR  0.00
2ND FLOOR  +11.75
3RD FLOOR  +22.50
3RD FL. CLG.  +31.00
DECK, LINE A  +33.08
High line EL. 34.00
NORTH
SOUTH
LINE C
LINE B
LINE A
ELEVATIONS
Item
EL. (ft)
Row 2 top header, west
42.20
Row 1 top header, west
41.83
Row 2 bottom header, west /
east
37.60 / 36.92
Row 1 bottom header, west /
east
37.23 / 36.54
Row 1 return, west end (R6)
36.82
Supply under Row 1 (S5)
36.25
Hood outlets, both pipes
35.50
Deck at hood
33.94
DB-1 top
26.50
DB-1 water, pump off
25.72
DB-1 water, running
23.83
DB-1 outlet
23.00
DB-1 bottom / Closet 312
floor
22.83 / 22.50
Overhead pipe, Room 104
8.75
HX-1
4.50
P-1 and P-2
3.00
WHY IT DRAINS
Everything above EL. 25.72 empties into DB-1
when P-1 stops: about 34 gallons. Water runs
back down the supply, through HX-1 and P-1. Air
from the top of DB-1 goes up the return. It needs
no valve and no power.
Pipe below that level stays full. It is all inside the
heated building. In the 61 hour outage of
February 2021 the second floor hall fell to 38 F.

--- page 6 of 7 ---
Blackland
Community Energy
EWING HOUSE
Solar hot water
1418 S. Ewing Ave.
Dallas, TX 75216
Job 26-0417
SHEETS
SH-1
Roof plan, standoffs
SH-2
Array and roof pipe
SH-3
Rack and hood details
SH-4
Piping schematic
SH-5
Elevation, roof to 104
SH-6
Room 104, Closet 312
SH-7
Schedule and controls
Date
April 17, 2026
Scale
As noted
Drawn by
Checked by
Revision
For review
Room 104 and Closet
312 layouts
SH-6
1  ROOM 104 PLAN
3/8" = 1'-0"   Measure from finished walls
3'-0" door, 34 in. clear
RPZ/PRV
Elec. panel LP-1
Keep clear, 3'-0"
No pipe over LP-1
WH-1
WH-2
FD
1984 pad 4'-4" x 10'-6"
Chase up
T-1
ST-264
T-2
ST-264
P-1
HX-1
P-2
ET-2
TX-53
DC-1
MX-1 on west wall,
CL 4'-6" up
to V-7
from T-2 to V-8
T&P drains overhead, then down to 6 in. above FD
1-1/2 in. overhead, CL EL. 8.75
1-1/2 in. overhead, CL EL. 8.75
18'-0"
3'-6"
3'-6"
7'-0"
14'-0"
2'-0"
2  EAST WALL, LOOKING EAST
3/8" = 1'-0"
T-1
264 gal
36 in. over jacket
T-2
264 gal
36 in. over jacket
SV-2
P-1
P-2
HX-1
FM-1
SV-1
3'-0"
9'-6" clear
7'-8" tank
8'-9" overhead pipe
2'-9"
1'-0"
1'-0"
2'-3"
3'-6"
3'-6"
NORTH
SOUTH
ROOM 104 NOTES
1. Tanks come in bare (30 in. shell, 34 in. door), lying down,
and stand up inside: 97 in. corner to corner under 114 in.
Jackets go on in place, 36 in. finished.
2. Set T-1 and T-2 before the pump board and ET-2. Level on
the pad. Pad height is not on M-1; elevations are from the
slab, so add it.
3. Tank port heights are drawn at 10 in. and 82 in. The book
does not give them. Read them off the tank before cutting
pipe.
4. P-1, HX-1, P-2, FM-1 on one 3 ft board on the east wall,
between chase and T-1.
5. M-1 is a diagram for V-7, V-8, the 2 in. HW main and the
recirc line. Find and mark them before prefab. Keep new
pipe clear of the panel space.
6. ET-2: CL 11'-6" from west wall, 1'-5" from south wall.
Drawn 24 in. across; the book gives volume only.
7. MX-1: CL 2'-6" from south wall. DC-1: CL 12'-7" from west
wall, 5 ft up. Overhead runs: 6'-2" (to V-7) and 9'-7" (to
V-8) from north wall.
3  CLOSET 312 PLAN
3/4" = 1'-0"
DB-1
DB-60, 22 in.
Mop sink
(spot not surveyed)
down
up
Chase
1'-2"
2'-10"
3'-9"
1'-3"
4'-0"
5'-0"
N up
BEFORE THE BASE
IS ORDERED
Nobody has measured where
the door, mop sink and chase
sit inside this closet. The
chase is scaled from M-1.
Tape all three. DB-1 can
move anywhere that leaves
the door, sink and drain
usable, on the same 24 x 26
in. base.
One tank only. 900 lb limit;
this one is 680 lb with its
base, full to the brim. Base
bears on 4.3 sq ft (4 needed).
Red dashes: curb above.
Return drops from it and
offsets to the tank top. Down
pipe CL 2'-9" and up pipe CL
3'-3" from west wall, both
2'-3" from south wall.
4  CLOSET 312, LOOKING EAST
3/8" = 1'-0"
DB-1
Running: 12 in. up, EL. 23.83
Pump off: 34 5/8 in. up, EL. 25.72
Top EL. 26.50
Bottom EL. 22.83
Floor EL. 22.50
Supply up
Return
in top
NORTH
Ceiling EL. 31.00
RV-1 (30 psi) on top head,
piped to the mop sink drain.
Mark both water levels on the
sight glass with paint.
Insulate 2 in.

--- page 7 of 7 ---
Blackland
Community Energy
EWING HOUSE
Solar hot water
1418 S. Ewing Ave.
Dallas, TX 75216
Job 26-0417
SHEETS
SH-1
Roof plan, standoffs
SH-2
Array and roof pipe
SH-3
Rack and hood details
SH-4
Piping schematic
SH-5
Elevation, roof to 104
SH-6
Room 104, Closet 312
SH-7
Schedule and controls
Date
April 17, 2026
Scale
None
Drawn by
Checked by
Revision
For review
Equipment schedule
and controls
SH-7
EQUIPMENT SCHEDULE
All from the shop book, April 2026
Tag
Item
Model
Qty
What it has to do
SC-1, SC-2
Flat plate collector, selective
HS-408S
16
32 sq ft each, 512 total. 8 per row. 18 in
stock
Racks
35 deg, 36 in. low leg
TR-35
16
Legs telescope for row pitch, SH-3
DB-1
Drainback reservoir
DB-60
1
60 gal. Holds 34 gal of drain-down. Closet
312
T-1, T-2
Solar storage tank, ASME, 125 psi
ST-264
2
528 gal, in series. Field jackets
HX-1
Brazed plate exchanger, single wall
BP-30
1
12.8 gpm both sides, 3.1 ft
P-1
Solar pump, cast iron, 1/3 hp, 115 V
CP-40
1
12.8 gpm at 27.3 ft. Makes 33 ft
P-2
Tank pump, stainless, 1/25 hp, 115 V
CP-15SS
1
12.8 gpm at 5.4 ft. Makes 8.9 ft
ET-2
Potable expansion tank
TX-53
1
Set air to 65 psi. Takes 18 gal
MX-1
Mixing valve, ASSE 1017, 1-1/2 in.
MX-150
1
Set 125 F. 1 to 50 gpm
DC-1
Differential controller
DC-2
1
2 relays, 4 sensors, data card
FM-1
Sight flow meter
FM-20
1
2 to 20 gpm, solar loop
BM-1
Heat meter
BTU-1
1
Solar heat into the hot water, for the
owner's records
CK-3, CK-4
Swing check, 1-1/2 in. bronze
CK-150
2
Drinking water side only
SV-1 to SV-7
Ball valve, 1-1/2 in.
BV-150
7
SH-4
Pipe
1-1/2 in. copper type L
Book
~380 ft
Solar loop 232 ft, drinking water side
about 110 ft, plus waste
ALSO NEEDED, NOT IN THE BOOK
Item
Detail
T&P relief valves, 2
125 psi, 210 F, for T-1 and T-2. Sized to the tank tag
RV-1, 1
30 psi relief, top head of DB-1
CK-5, CK-6, SV-8, SV-9
3/4 in. spring checks and ball valves, lead free, for the recirc return
Hose valves, 3
DV-1 and one drain on each tank
Steel base, 1
24 x 26 in., 4 in. high, for DB-1. Measure Closet 312 first
Pipe stands with pads, about 18
Adjustable to 41 in. Tops wide enough for two pipes on the mains
Tees, 2 in. body
2 x 2 x 1-1/2 for MX-1 cold; 2 x 2 x 3/4 for HWR. Unions at MX-1, HX-1, pumps
Gauges
Thermometers at MX-1 outlet, HX-1 in and out; pressure gauge at DB-1 and T-1
Insulation and jacket
1-1/2 in. on all solar and hot pipe. Aluminum jacket on the roof
POWER
One of the two spare 20 A, 120 V spaces in LP-1 runs DC-1, P-1, P-2 and BM-1. Check the P-1 motor amps against the
DC-1 relay rating, which the book does not give. If the relay is short, let it pull in a contactor.
CONTROLS SEQUENCE
Setting
Value
Notes
Start
18 F
S1 (collector) above S2 (bottom of T-1)
Stop
5 F
Same pair. 5 minute minimum run
Tank high limit
170 F
S3 (top of T-2). Restart at 160 F
Pump exercise
OFF
Factory feature. Left on, it would push water onto a freezing roof at night
MX-1
125 F
S4 reads it. Data card logs all four sensors
1. Sun warms the collectors. When S1 is 18 F above S2, DC-1 starts P-1 and P-2 together. P-1 fills the rows from DB-1
in about 3 minutes.
2. When the difference drops to 5 F both pumps stop. The collectors and all roof pipe drain to DB-1 by gravity.
3. If S3 reaches 170 F both pumps stop and the collectors sit empty and hot. These collectors are rated for that.
4. Power failure: pumps stop, roof drains. Nothing has to open or close. Same on the coldest night.
5. City water passes T-1, T-2, then WH-1 and WH-2 (140 F), then MX-1 (125 F), then the building. The heaters make up
whatever the sun did not. They need no signal from DC-1.
TIE-IN NIGHT, 9 PM TO 4 AM, ONE NIGHT ONLY, ONE WEEK'S NOTICE
Before that night: pipe, fill by hose, flush and pressure test the solar tanks behind closed V-7 and V-8. No outage needed.
Build MX-1 with its valves and checks on a board. After July 1, when the laundry is out.
9:00 PM
Heaters off at the gas cock, RCP-1 off. Close V-1, V-5 and V-6. Cold water to the building stays on.
Drain the heater line and hot risers.
9:45
Cut in 2 x 2 x 1-1/2 cold tee in the 3 ft straight after CK-1. Cut out the old HWR tee.
10:45
Cut in 2 x 2 x 3/4 HWR tee in the 6 ft-4 in. straight after V-8.
11:30
Cut the 2 in. HW main leaving the heaters and set MX-1.
1:30 AM
GO / NO-GO. If MX-1 is not in by now, put a straight pipe back with unions, cap the cold leg, leave
heaters at 125 F and V-7, V-8 closed.
1:45
Fill, purge, leak check. Heaters on at 140 F (about 30 minutes to heat).
2:45
Set MX-1 to 125 F. Hold it at low flow and at full flow. Start RCP-1. Return should read 115 F or better.
3:15
Read the farthest shower on floors 2 and 3, handle full hot: 120 F or less. Set the stop if not. Back in
service by 4:00.
FIRST FILL AND TESTS
1. Fill the solar loop early in the morning with the collectors covered, through DV-1, to the pump-off mark (34 5/8 in.).
Plain city water.
2. Run P-1. Level should settle at or above 12 in. Set SV-2 for 13 gpm on FM-1. Tag it. Never close it with water on the
roof.
3. DRAIN TEST: stop P-1. The level must be back at the pump-off mark within 10 minutes. Open the union at the supply
(low) end of each row: no water. Do this three times before insulating.
4. Cut power at the panel with the sun on and repeat the drain test.
5. Check both rows with a strap-on: outlets within 5 F of each other. Open V-7 and V-8, close V-9.
WHAT KEITH HAS TO DO
Look at the sight glass when he is in the closet, pump off. If the water is more than 2 in. under the painted mark, call
Blackland. There is no antifreeze to test and no valve to change over for winter. Drain a bucket from each solar tank once
a year, as for any tank heater.
```
