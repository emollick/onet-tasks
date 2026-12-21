# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Carrier\_emission\_figures\_2026.xlsx

[Open the file](inputs/Carrier_emission_figures_2026.xlsx) · Excel workbook, 7 KB

**Sheet: Figures**

| Carrier emission figures, calendar 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Outside carriers: as reported to SmartWay, pulled 3/12/2026. Company trucks: NOx and PM2.5 from Fleet, CO2 comes from the trip log. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Code | Carrier | Mode | Figure is per | CO2 (g) | NOx (g) | PM2.5 (g) | Max wt (lb) | Max trailer space (linear ft) | Max piece (ft) | Takes PCB 50 ppm+ | Takes liquid in totes | Air-ride | Notes |
| HLNF | Hi-Line Freight | LTL | ton-mile | 189 | 0.71 | 0.014 | 20000 | 24 | 16 | N | N | N | MT, ND, northern WY, western SD. Limits are per consignment. |
| BSMX | Bison Summit Motor Express | LTL | ton-mile | 139 | 0.46 | 0.0092 | 20000 | 24 | 16 | N | N | N | MT, WY, CO, UT, AZ, ID. Limits are per consignment. |
| PLMF | Prairie Lakes Motor Freight | LTL | ton-mile | 142 | 0.33 | 0.0061 | 20000 | 24 | 16 | N | Y | Y | National. Limits are per consignment. |
| RDCT | Redcliff Transport | TL van | vehicle-mile | 1585 | 3.1 | 0.048 | 45000 | 53 | 52 | N | Y | Y | 53 ft van |
| GMTL | Gallatin Mountain Truckload | TL van | vehicle-mile | 1628 | 2.05 | 0.021 | 44500 | 53 | 52 | N | N | Y | 53 ft van |
| SWFB | Sweetgrass Flatbed | TL flatbed | vehicle-mile | 1742 | 3.35 | 0.052 | 47500 | 48 | 53 | N | N | N | 48 ft flatbed. No crane, customer unloads. |
| TSEV | Tri-State Environmental Transport | PCB / hazmat TL | vehicle-mile | 1820 | 3.6 | 0.058 | 42000 | 48 | 48 | Y | Y | Y | Tractor and 48 ft van, exclusive use |
| MSHZ | Mission Hazmat Services | PCB / hazmat straight truck | vehicle-mile | 1265 | 2.4 | 0.039 | 12000 | 22 | 20 | Y | Y | N | 24 ft box, exclusive use |
| FRDY | Front Range Drayage | Intermodal dray | vehicle-mile | 1765 | 3.95 | 0.066 | 43500 | 52 | 50 | N | Y | N | Billings to and from Denver ramp. Nearest ramp for us. |
| DDRY | Destination dray (average) | Intermodal / rail dray | vehicle-mile | 1830 | 4.2 | 0.071 | 43500 | 52 | 50 | N | Y | N | Used where the far-end drayman isn't known yet |
| YTRN | Laurel Transload | Rail transload dray | vehicle-mile | 1905 | 4.6 | 0.078 | 43500 | 50 | 48 | N | N | N | Billings to Laurel, load to boxcar. No liquids. |
| RLIM | Class I rail, intermodal | Rail | ton-mile | 22.4 | 0.33 | 0.0085 | 43500 | 52 | 50 | N | Y | N | One figure for all railroads |
| RLCL | Class I rail, carload | Rail | ton-mile | 22.4 | 0.33 | 0.0085 | 140000 | 50 | 48 | N | N | N | One figure for all railroads. 50 ft boxcar. |
| CPGD | Continental Parcel, ground | Parcel | ton-mile | 592 | 1.9 | 0.031 | 150 |   | 9 | N | N | N | Weight limit is per carton |
| CPAR | Continental Parcel, air | Parcel air | ton-mile | 1340 | 5.2 | 0.045 | 150 |   | 9 | N | N | N | Weight limit is per carton. Air legs only, ground ends are CPGD. |
| NBE-T | Our tractor + 48 ft flatbed w/ crane | Company truck | vehicle-mile | trip log | 2.6 | 0.031 | 42000 | 48 | 53 | N | N | N | Units 412, 415, 418 |
| NBE-S | Our straight truck, 26 ft box | Company truck | vehicle-mile | trip log | 1.85 | 0.024 | 15000 | 26 | 24 | N | N | N | Units 231, 236 |

## ENV-114\_Freight\_emissions\_comparison.pdf

[Open the file](inputs/ENV-114_Freight_emissions_comparison.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Northern Breaks Energy  |  ENV-114 Freight emissions comparison  |  Rev. 3, March 16, 2026
Page 1
Freight emissions comparison
ENV-114, Rev. 3, March 16, 2026. Owner: Janet Woods, Environmental Reporting. Used by Central Stores
for outbound loads.
1. What gets compared
Compare every method and route on CO2 for the whole trip, Billings to consignee, in kilograms. Add up all
the legs. Work out NOx and PM2.5 the same way, in grams, and show them alongside.
2. How each leg is figured
Kind of leg
CO2
NOx and PM2.5
LTL, rail, parcel (we share the space)
tons x miles x carrier figure per ton-mile
same
Truckload, flatbed, hazmat, dray (the
truck is ours for the trip)
miles x carrier figure per vehicle-mile,
whatever the load weighs
same
Company truck
miles ÷ mpg x 10.21 kg per gallon of
diesel
miles x figure per vehicle-mile
•
Tons are short tons (2,000 lb), on gross weight.
•
Light freight. On LTL and rail, use the actual weight or 350 lb per linear foot of trailer space, whichever is
more. For a multi-drop load sent LTL, figure each drop on its own weight and space.
•
Outside carriers' figures already include their empty miles. Don't add a return trip.
•
Use the miles in the TMS export.
3. Company trucks
•
The trip home counts. The exception is a truck bringing back freight we would have had to move anyway.
Then leave the trip home out, for NOx and PM2.5 too.
•
Get mpg from this year's trip log by route code and direction: total miles divided by total gallons. Use only
empty trips for the mpg home. Skip any line marked VOID.
4. What can be picked
•
The option has to be able to carry the load: weight, space, piece length, and whatever the load sheet says
about handling. Every carrier on the option has to qualify.
•
It has to deliver on or before the deliver-by date. Pickup day is day 0. Count business days, Monday to
Friday, less holidays.
•
Of the options left, the lowest CO2 wins. If others come within 5% of the lowest, treat them as even and
take the one with the lowest NOx.
5. Worked example
Load 26-0214 to Casper, WY: 5,000 lb, 10 linear ft, 282 miles. The light freight minimum is 350 x 10 = 3,500
lb, so the actual weight stands.
Option
Working
CO2
LTL, Bison Summit (139 g per ton-mile)
2.5 tons x 282 mi x 139 g
98.0 kg
Contract flatbed, Sweetgrass (1,742 g per
vehicle-mile)
282 mi x 1,742 g
491.2 kg
Company straight truck, 8.4 mpg out, 9.6 mpg home
empty
(282 ÷ 8.4 + 282 ÷ 9.6) x 10.21
642.7 kg

--- page 2 of 2 ---
Northern Breaks Energy  |  ENV-114 Freight emissions comparison  |  Rev. 3, March 16, 2026
Page 2
LTL is lowest and nothing else is within 5%, so it goes LTL.
6. Reporting against the routing guide
The routing guide default is how the load would have gone if nobody had looked. Report CO2, NOx and
PM2.5 for the picks and for the defaults, and the difference. Rail often cuts CO2 while raising NOx and
PM2.5, so show all three even when only CO2 decided it.
```

## Fleet\_trip\_log\_2026.csv

[Open the file](inputs/Fleet_trip_log_2026.csv) · CSV table, 6 KB

| trip\_no | date | unit | route\_code | direction | run | load\_lb | miles | gallons | remarks |
|---|---|---|---|---|---|---|---|---|---|
| T26-001 | 2026-01-12 | 418 | KAL-US2 | OUT | Billings-Kalispell | 28300 | 446 | 88.1 |   |
| T26-001 | 2026-01-13 | 418 | KAL-US2 | BACK | Kalispell-Billings | 0 | 451 | 65.5 |   |
| T26-002 | 2026-01-19 | 231 | SHR-I90 | OUT | Billings-Sheridan | 11300 | 136 | 16.1 |   |
| T26-002 | 2026-01-19 | 231 | SHR-I90 | BACK | Sheridan-Billings | 0 | 133 | 13.7 |   |
| T26-003 | 2026-01-20 | 415 | SPF-I90 | OUT | Billings-Spearfish | 19600 | 330 | 49.9 |   |
| T26-003 | 2026-01-21 | 415 | SPF-I90 | BACK | Spearfish-Billings | 0 | 330 | 42.3 |   |
| T26-004 | 2026-01-26 | 415 | BZN-I90 | OUT | Billings-Bozeman | 26700 | 146 | 24.0 |   |
| T26-004 | 2026-01-26 | 415 | BZN-I90 | BACK | Bozeman-Billings | 0 | 140 | 18.6 |   |
| T26-005 | 2026-01-27 | 415 | SPF-212 | OUT | Billings-Spearfish | 20700 | 277 | 44.6 |   |
| T26-005 | 2026-01-28 | 415 | SPF-212 | BACK | Spearfish-Billings | 0 | 281 | 38.8 |   |
| T26-006 | 2026-02-02 | 418 | NOR-LHG | OUT | Billings-Lewistown-Havre-Great Falls | 39100 | 384 | 63.0 |   |
| T26-006 | 2026-02-03 | 418 | NOR-LHG | BACK | Great Falls-Billings | 17800 | 221 | 35.1 | retired xfmrs ex Great Falls |
| T26-007 | 2026-02-03 | 236 | EAS-I94 | OUT | Billings-Miles City-Glendive-Sidney | 14300 | 273 | 32.0 |   |
| T26-007 | 2026-02-04 | 236 | EAS-I94 | BACK | Sidney-Billings | 0 | 279 | 28.7 |   |
| T26-008 | 2026-02-09 | 412 | BZN-I90 | OUT | Billings-Bozeman | 36700 | 143 | 23.0 |   |
| T26-008 | 2026-02-09 | 412 | BZN-I90 | BACK | Bozeman-Billings | 0 | 146 | 19.2 |   |
| T26-009 | 2026-02-11 | 415 | NOR-LGH | OUT | Billings-Lewistown-Great Falls-Havre | 33200 | 349 | 58.2 |   |
| T26-009 | 2026-02-12 | 415 | NOR-LGH | BACK | Havre-Billings | 0 | 246 | 32.4 |   |
| T26-010 | 2026-02-16 | 412 | NOR-LHG | OUT | Billings-Lewistown-Havre-Great Falls | 33600 | 382 | 62.5 |   |
| T26-010 | 2026-02-17 | 412 | NOR-LHG | BACK | Great Falls-Billings | 14500 | 223 | 36.1 | retired xfmrs ex Great Falls |
| T26-011 | 2026-02-19 | 236 | SHR-I90 | OUT | Billings-Sheridan | 6700 | 134 | 15.4 |   |
| T26-011 | 2026-02-19 | 236 | SHR-I90 | BACK | Sheridan-Billings | 0 | 132 | 13.4 |   |
| T26-012 | 2026-02-23 | 415 | KAL-I90 | OUT | Billings-Kalispell | 28900 | 462 | 79.6 |   |
| T26-012 | 2026-02-24 | 415 | KAL-I90 | BACK | Kalispell-Billings | 0 | 462 | 62.2 |   |
| T26-013 | 2026-02-26 | 231 | EAS-I94 | OUT | Billings-Miles City-Glendive-Sidney | 12100 | 274 | 33.5 |   |
| T26-013 | 2026-02-27 | 231 | EAS-I94 | BACK | Sidney-Billings | 0 | 272 | 28.9 |   |
| T26-014 | 2026-03-02 | 418 | SPF-I90 | OUT | Billings-Spearfish | 20100 | 329 | 50.0 |   |
| T26-014 | 2026-03-03 | 418 | SPF-I90 | BACK | Spearfish-Billings | 0 | 335 | 40.8 |   |
| T26-015 | 2026-03-05 | 231 | SHR-I90 | OUT | Billings-Sheridan | 12100 | 134 | 15.9 |   |
| T26-015 | 2026-03-05 | 231 | SHR-I90 | BACK | Sheridan-Billings | 0 | 134 | 14.2 |   |
| T26-016 | 2026-03-09 | 418 | BZN-I90 | OUT | Billings-Bozeman | 19500 | 142 | 23.7 |   |
| T26-016 | 2026-03-09 | 418 | BZN-I90 | BACK | Bozeman-Billings | 0 | 142 | 18.5 |   |
| T26-017 | 2026-03-16 | 412 | BZN-I90 | OUT | Billings-Bozeman | 33300 | 139 | 23.2 |   |
| T26-017 | 2026-03-16 | 412 | BZN-I90 | BACK | Bozeman-Billings | 0 | 141 | 18.3 |   |
| T26-018 | 2026-03-17 | 236 | EAS-200 | OUT | Billings-Miles City-Glendive-Sidney | 9400 | 275 | 33.1 |   |
| T26-018 | 2026-03-18 | 236 | EAS-200 | BACK | Sidney-Billings | 0 | 317 | 32.3 |   |
| T26-019 | 2026-03-23 | 415 | BTE-I90 | OUT | Billings-Butte | 32100 | 222 | 38.5 |   |
| T26-019 | 2026-03-23 | 415 | BTE-I90 | BACK | Butte-Billings | 0 | 228 | 30.5 |   |
| T26-020 | 2026-03-24 | 415 | BTE-I90 | OUT | Billings-Butte | 22100 | 223 | 38.7 |   |
| T26-020 | 2026-03-24 | 415 | BTE-I90 | BACK | Butte-Billings | 0 | 226 | 30.2 |   |
| T26-021 | 2026-03-30 | 418 | SPF-212 | OUT | Billings-Spearfish | 25200 | 275 | 46.3 |   |
| T26-021 | 2026-03-31 | 418 | SPF-212 | BACK | Spearfish-Billings | 0 | 283 | 38.3 |   |
| T26-022 | 2026-04-01 | 231 | EAS-200 | OUT | Billings-Miles City-Glendive-Sidney | 13100 | 273 | 32.7 |   |
| T26-022 | 2026-04-02 | 231 | EAS-200 | BACK | Sidney-Billings | 0 | 319 | 32.7 |   |
| T26-023 | 2026-04-06 | 412 | NOR-LGH | OUT | Billings-Lewistown-Great Falls-Havre | 35800 | 350 | 57.7 |   |
| T26-023 | 2026-04-07 | 412 | NOR-LGH | BACK | Havre-Billings | 0 | 253 | 33.6 |   |
| T26-024 | 2026-04-08 | 412 | BTE-I90 | OUT | Billings-Butte | 26100 | 227 | 37.9 |   |
| T26-024 | 2026-04-08 | 412 | BTE-I90 | BACK | Butte-Billings | 12100 | 224 | 34.2 | surplus poles ex Butte |
| T26-025 | 2026-04-13 | 231 | SHR-I90 | OUT | Billings-Sheridan | 8500 | 135 | 16.1 |   |
| T26-025 | 2026-04-13 | 231 | SHR-I90 | BACK | Sheridan-Billings | 0 | 133 | 13.8 |   |
| T26-026 | 2026-04-16 | 418 | SPF-I90 | OUT | Billings-Spearfish | 21300 | 328 | 51.3 |   |
| T26-026 | 2026-04-17 | 418 | SPF-I90 | BACK | Spearfish-Billings | 0 | 330 | 41.3 |   |
| T26-027 | 2026-04-20 | 415 | KAL-I90 | OUT | Billings-Kalispell | 32100 | 460 | 77.4 |   |
| T26-028 | 2026-04-20 | 412 | KAL-I90 | OUT | Billings-Kalispell | 29900 | 465 | 31.4 | VOID - second fuel receipt lost |
| T26-027 | 2026-04-21 | 415 | KAL-I90 | BACK | Kalispell-Billings | 0 | 465 | 60.5 |   |
| T26-028 | 2026-04-21 | 412 | KAL-I90 | BACK | Kalispell-Billings | 0 | 464 | 61.9 | VOID - see OUT |
| T26-029 | 2026-04-23 | 412 | KAL-I90 | OUT | Billings-Kalispell | 30900 | 463 | 77.9 |   |
| T26-029 | 2026-04-24 | 412 | KAL-I90 | BACK | Kalispell-Billings | 0 | 462 | 61.4 |   |
| T26-030 | 2026-04-27 | 236 | DEN-I25 | OUT | Billings-Denver | 7000 | 559 | 65.4 |   |

… (27 more rows in the original file)

## July\_outbound\_loads.xlsx

[Open the file](inputs/July_outbound_loads.xlsx) · Excel workbook, 9 KB

**Sheet: Loads**

| Northern Breaks Energy - Central Stores, Billings |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| July 2026 outbound loads  \|  S. Delgado  \|  as of 6/16/2026 |   |   |   |   |   |   |   |   |   |   |   |   |
| Load no. | Type | Ship to | City | Freight | Pieces | Gross wt (lb) | Trailer space (linear ft) | Longest piece (ft) | Handling | Ready | Deliver by | Notes |
| 26-0711 | STO | Kalispell District Yard | Kalispell, MT | Crossarms, pad-mount xfmrs (new), anchors, hardware | 11 plt / 6 pad-mounts | 31800 | 40 | 10 | Crane offload | 2026-07-07 | 2026-07-10 | No forklift or dock at the yard. Has to come off with the crane on our own flatbed. |
| 26-0712 | STO | Lewistown / Great Falls / Havre Yards | 3 drops, see Drops tab | Monthly line stock: wire, insulators, pole-top xfmrs (new), cutouts | 34 plt / 9 reels | 40000 | 48 | 8 | None | 2026-07-07 | 2026-07-10 | If our truck finishes at Great Falls it comes home with 19 retired pole-top xfmrs (go out on 26-0714). Great Falls can't have them ready any earlier in the run. |
| 26-0713 | STO | Miles City / Glendive / Sidney Yards | 3 drops, see Drops tab | Monthly line stock, gas fittings, meter sets | 13 plt | 12900 | 24 | 6 | None | 2026-07-08 | 2026-07-13 | Nothing to bring back this month. All three yards have forklifts. |
| 26-0714 | RPR | Four Corners Transformer Rebuild | Joplin, MO | Retired pole-top xfmrs, drained, non-PCB (&lt;1 ppm tested) | 96 ea on 24 plt | 43200 | 48 | 4 | None | 2026-07-10 | 2026-07-31 | Incl. 19 ea from Great Falls off 26-0712. Rebuild slot is first week of Aug. |
| 26-0715 | HAZ | Great Basin Environmental Services | Grantsville, UT | Retired xfmrs, PCB 50 ppm and over, UN3432/UN2315, RQ | 8 ea / 4 drip-pan plt | 6400 | 8 | 4 | PCB 50 ppm+ | 2026-07-14 | 2026-07-24 | Oldest unit out of service 7/28/2025, one-year disposal clock. Facility wants them by 7/24. |
| 26-0716 | SCR | Wasatch Metals Recovery | North Salt Lake, UT | Scrap ACSR conductor, baled | 28 bales | 42600 | 44 | 4 | None | 2026-07-13 | 2026-07-24 | Price lock on SO 88127 ends 7/24, has to be scaled in by then. |
| 26-0717 | RET | Red River Wire &amp; Cable | Bonham, TX | Empty returnable steel reels, 60 in. | 40 ea | 9800 | 50 | 5 | None | 2026-07-08 | 2026-07-24 | Deposit credit expires 7/24 (RGA 5531). |
| 26-0718 | SCR | Desert Loop Electronics Recycling | Mesa, AZ | Retired AMR meters, gaylords, no batteries | 8 gaylords | 7200 | 16 | 4 | None | 2026-07-15 | 2026-07-31 | Cert of destruction req'd. No hurry on this one. |
| 26-0719 | WTY | Palouse Relay Labs | Pullman, WA | Protective relays, warranty return | 2 ctn | 84 | 1 | 2 | None | 2026-07-02 | 2026-07-09 | RMA 20418. Always gone 2-day air because somebody once asked for it. |
| 26-0720 | WST | Calumet Oil Re-Refining | East Chicago, IN | Used mineral insulating oil, non-PCB (&lt;2 ppm), non-reg | 12 IBC totes | 27000 | 24 | 4 | Liquid in totes | 2026-07-16 | 2026-07-30 | Totes are one-way, not coming back. |
| 26-0721 | TST | Front Range Dielectric Testing | Commerce City, CO | Rubber gloves, sleeves, blankets for 6-mo. dielectric test | 14 ctn (2 plt if LTL) | 560 | 4 | 4 | None | 2026-07-09 | 2026-07-17 | Returns direct to districts from the lab. |
| 26-0722 | STO | Spearfish District Yard | Spearfish, SD | PE gas pipe, 2 in. MDPE coils | 22 coils | 11900 | 44 | 7 | None | 2026-07-20 | 2026-07-23 | Yard has a loader with forks. Truck comes back empty if it's ours. |
| 26-0723 | RPR | Lakeshore Switchgear Service | Waukesha, WI | Vacuum breakers, 15 kV, 6 ea, for overhaul | 6 crates | 19600 | 22 | 8 | Air-ride, no rail | 2026-07-21 | 2026-07-31 | Mfr handling sheet: air-ride only, no rail. Shock indicators on every crate. |
| Types: STO stock transfer, RPR repair, HAZ regulated waste, SCR scrap, RET return to vendor, WTY warranty, WST non-reg waste, TST test lab. |   |   |   |   |   |   |   |   |   |   |   |   |
| Gross weight includes pallets, reels, gaylords and crates. All loads leave from Central Stores, Billings. Pickup is on the ready date. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Drops**

| Loads with more than one drop |   |   |   |
|---|---|---|---|
| Load no. | Drop | Gross wt (lb) | Trailer space (linear ft) |
| 26-0712 | Lewistown Yard | 9500 | 12 |
| 26-0712 | Great Falls Yard | 16500 | 20 |
| 26-0712 | Havre Yard | 14000 | 16 |
| 26-0713 | Miles City Yard | 4200 | 8 |
| 26-0713 | Glendive Yard | 3100 | 6 |
| 26-0713 | Sidney Yard | 5600 | 10 |

## TMS\_options\_export\_July2026.xlsx

[Open the file](inputs/TMS_options_export_July2026.xlsx) · Excel workbook, 13 KB

**Sheet: Options**

| Load no. | Opt | Method | Via | Transit (bus. days) | Routing guide default |
|---|---|---|---|---|---|
| 26-0711 | A | Company flatbed | I-90, US-93 | 2 | Y |
| 26-0711 | B | Company flatbed | US-87, US-89, US-2 over Marias Pass | 2 |   |
| 26-0711 | C | Contract flatbed | I-90, US-93 | 2 |   |
| 26-0712 | A | Company flatbed, finish at Havre | US-87 to Lewistown, Great Falls, Havre | 2 | Y |
| 26-0712 | B | Company flatbed, finish at Great Falls | US-87 to Lewistown, MT-80 to Havre, US-87 to Great Falls | 2 |   |
| 26-0712 | C | LTL, 3 consignments | Great Falls terminal | 2 |   |
| 26-0713 | A | Company straight truck | I-94, MT-16 both ways | 2 | Y |
| 26-0713 | B | Company straight truck | I-94, MT-16 out, MT-200 and US-87 back | 2 |   |
| 26-0713 | C | LTL, 3 consignments | I-94 | 2 |   |
| 26-0714 | A | Truckload van | I-90, I-29, I-49 | 3 | Y |
| 26-0714 | B | Contract flatbed | I-90, I-29, I-49 | 3 |   |
| 26-0714 | C | Intermodal | Denver ramp, Kansas City ramp | 7 |   |
| 26-0714 | D | Rail carload | Laurel transload, Joplin team track | 14 |   |
| 26-0715 | A | PCB carrier, tractor-trailer | I-90, I-15, I-80 | 2 | Y |
| 26-0715 | B | PCB carrier, straight truck | US-310, US-20, WY-28, I-80 | 2 |   |
| 26-0715 | C | LTL | Salt Lake City terminal | 3 |   |
| 26-0716 | A | Truckload van | I-90, I-15 | 2 | Y |
| 26-0716 | B | Truckload van | US-310, US-20, WY-28, I-80 | 2 |   |
| 26-0716 | C | Intermodal | Denver ramp, Salt Lake City ramp | 6 |   |
| 26-0716 | D | Rail carload | Laurel transload, consignee siding | 13 |   |
| 26-0717 | A | Truckload van | I-90, I-25, US-287 | 3 | Y |
| 26-0717 | B | Intermodal | Denver ramp, Fort Worth ramp | 8 |   |
| 26-0717 | C | LTL | Denver and Dallas terminals | 5 |   |
| 26-0717 | D | Rail carload | Laurel transload, Bonham team track | 15 |   |
| 26-0718 | A | LTL | Denver and Albuquerque terminals | 5 | Y |
| 26-0718 | B | LTL | Salt Lake City terminal | 4 |   |
| 26-0718 | C | Truckload van | US-310, WY-28, I-80, I-15, US-93 | 3 |   |
| 26-0719 | A | Parcel, 2-day air | Louisville hub | 2 | Y |
| 26-0719 | B | Parcel, next-day air | Louisville hub | 1 |   |
| 26-0719 | C | Parcel, ground | I-90 to Spokane, US-195 | 3 |   |
| 26-0720 | A | Truckload van | I-90, I-94 | 3 | Y |
| 26-0720 | B | Intermodal | Denver ramp, Chicago ramp | 8 |   |
| 26-0720 | C | LTL | Fargo, St. Paul and Chicago terminals | 4 |   |
| 26-0720 | D | Rail carload | Laurel transload, East Chicago siding | 14 |   |
| 26-0721 | A | Parcel, ground | I-90, I-25 | 2 | Y |
| 26-0721 | B | LTL | I-90, I-25 | 2 |   |
| 26-0721 | C | LTL | I-90, I-25 | 2 |   |
| 26-0721 | D | Company straight truck | I-90, I-25 | 2 |   |
| 26-0722 | A | Company flatbed | I-90 through Gillette | 1 | Y |
| 26-0722 | B | Company flatbed | US-212 through Broadus | 1 |   |
| 26-0722 | C | Contract flatbed | I-90 through Gillette | 1 |   |
| 26-0722 | D | Contract flatbed | US-212 through Broadus | 1 |   |
| 26-0722 | E | LTL | I-90, Rapid City terminal | 3 |   |
| 26-0723 | A | Truckload van, air-ride | I-94 | 3 | Y |
| 26-0723 | B | Truckload van, air-ride | I-94 | 3 |   |
| 26-0723 | C | LTL, air-ride | Fargo and St. Paul terminals | 4 |   |
| 26-0723 | D | Intermodal | Denver ramp, Chicago ramp | 8 |   |

**Sheet: Legs**

| Load no. | Opt | Leg | Carrier code | From | To | Miles | Trip log route code | Direction | Drop |
|---|---|---|---|---|---|---|---|---|---|
| 26-0711 | A | 1 | NBE-T | Billings, MT | Kalispell, MT | 463 | KAL-I90 | OUT |   |
| 26-0711 | A | 2 | NBE-T | Kalispell, MT | Billings, MT | 463 | KAL-I90 | BACK |   |
| 26-0711 | B | 1 | NBE-T | Billings, MT | Kalispell, MT | 446 | KAL-US2 | OUT |   |
| 26-0711 | B | 2 | NBE-T | Kalispell, MT | Billings, MT | 446 | KAL-US2 | BACK |   |
| 26-0711 | C | 1 | SWFB | Billings, MT | Kalispell, MT | 463 |   |   |   |
| 26-0712 | A | 1 | NBE-T | Billings, MT | Lewistown, MT | 126 | NOR-LGH | OUT |   |
| 26-0712 | A | 2 | NBE-T | Lewistown, MT | Great Falls, MT | 105 | NOR-LGH | OUT |   |
| 26-0712 | A | 3 | NBE-T | Great Falls, MT | Havre, MT | 114 | NOR-LGH | OUT |   |
| 26-0712 | A | 4 | NBE-T | Havre, MT | Billings, MT | 248 | NOR-LGH | BACK |   |
| 26-0712 | B | 1 | NBE-T | Billings, MT | Lewistown, MT | 126 | NOR-LHG | OUT |   |
| 26-0712 | B | 2 | NBE-T | Lewistown, MT | Havre, MT | 142 | NOR-LHG | OUT |   |
| 26-0712 | B | 3 | NBE-T | Havre, MT | Great Falls, MT | 114 | NOR-LHG | OUT |   |
| 26-0712 | B | 4 | NBE-T | Great Falls, MT | Billings, MT | 219 | NOR-LHG | BACK |   |
| 26-0712 | C | 1 | HLNF | Billings, MT | Lewistown, MT | 126 |   |   | Lewistown Yard |
| 26-0712 | C | 2 | HLNF | Billings, MT | Great Falls, MT | 219 |   |   | Great Falls Yard |
| 26-0712 | C | 3 | HLNF | Billings, MT | Havre, MT | 333 |   |   | Havre Yard |
| 26-0713 | A | 1 | NBE-S | Billings, MT | Miles City, MT | 145 | EAS-I94 | OUT |   |
| 26-0713 | A | 2 | NBE-S | Miles City, MT | Glendive, MT | 77 | EAS-I94 | OUT |   |
| 26-0713 | A | 3 | NBE-S | Glendive, MT | Sidney, MT | 53 | EAS-I94 | OUT |   |
| 26-0713 | A | 4 | NBE-S | Sidney, MT | Billings, MT | 275 | EAS-I94 | BACK |   |
| 26-0713 | B | 1 | NBE-S | Billings, MT | Miles City, MT | 145 | EAS-I94 | OUT |   |
| 26-0713 | B | 2 | NBE-S | Miles City, MT | Glendive, MT | 77 | EAS-I94 | OUT |   |
| 26-0713 | B | 3 | NBE-S | Glendive, MT | Sidney, MT | 53 | EAS-I94 | OUT |   |
| 26-0713 | B | 4 | NBE-S | Sidney, MT | Billings, MT | 318 | EAS-200 | BACK |   |
| 26-0713 | C | 1 | HLNF | Billings, MT | Miles City, MT | 145 |   |   | Miles City Yard |
| 26-0713 | C | 2 | HLNF | Billings, MT | Glendive, MT | 222 |   |   | Glendive Yard |
| 26-0713 | C | 3 | HLNF | Billings, MT | Sidney, MT | 275 |   |   | Sidney Yard |
| 26-0714 | A | 1 | RDCT | Billings, MT | Joplin, MO | 1182 |   |   |   |
| 26-0714 | B | 1 | SWFB | Billings, MT | Joplin, MO | 1182 |   |   |   |
| 26-0714 | C | 1 | FRDY | Billings, MT | Denver, CO ramp | 555 |   |   |   |
| 26-0714 | C | 2 | RLIM | Denver, CO ramp | Kansas City, KS ramp | 641 |   |   |   |
| 26-0714 | C | 3 | DDRY | Kansas City, KS ramp | Joplin, MO | 161 |   |   |   |
| 26-0714 | D | 1 | YTRN | Billings, MT | Laurel, MT transload | 17 |   |   |   |
| 26-0714 | D | 2 | RLCL | Laurel, MT transload | Joplin, MO team track | 1348 |   |   |   |
| 26-0714 | D | 3 | DDRY | Joplin, MO team track | Joplin, MO | 6 |   |   |   |
| 26-0715 | A | 1 | TSEV | Billings, MT | Grantsville, UT | 683 |   |   |   |
| 26-0715 | B | 1 | MSHZ | Billings, MT | Grantsville, UT | 592 |   |   |   |
| 26-0715 | C | 1 | BSMX | Billings, MT | Salt Lake City, UT terminal | 556 |   |   |   |
| 26-0715 | C | 2 | BSMX | Salt Lake City, UT terminal | Grantsville, UT | 36 |   |   |   |
| 26-0716 | A | 1 | RDCT | Billings, MT | North Salt Lake, UT | 641 |   |   |   |
| 26-0716 | B | 1 | GMTL | Billings, MT | North Salt Lake, UT | 560 |   |   |   |
| 26-0716 | C | 1 | FRDY | Billings, MT | Denver, CO ramp | 555 |   |   |   |
| 26-0716 | C | 2 | RLIM | Denver, CO ramp | Salt Lake City, UT ramp | 570 |   |   |   |
| 26-0716 | C | 3 | DDRY | Salt Lake City, UT ramp | North Salt Lake, UT | 9 |   |   |   |
| 26-0716 | D | 1 | YTRN | Billings, MT | Laurel, MT transload | 17 |   |   |   |
| 26-0716 | D | 2 | RLCL | Laurel, MT transload | North Salt Lake, UT siding | 1192 |   |   |   |
| 26-0717 | A | 1 | RDCT | Billings, MT | Bonham, TX | 1391 |   |   |   |
| 26-0717 | B | 1 | FRDY | Billings, MT | Denver, CO ramp | 555 |   |   |   |
| 26-0717 | B | 2 | RLIM | Denver, CO ramp | Fort Worth, TX ramp | 802 |   |   |   |
| 26-0717 | B | 3 | DDRY | Fort Worth, TX ramp | Bonham, TX | 98 |   |   |   |
| 26-0717 | C | 1 | PLMF | Billings, MT | Denver, CO terminal | 555 |   |   |   |
| 26-0717 | C | 2 | PLMF | Denver, CO terminal | Dallas, TX terminal | 796 |   |   |   |
| 26-0717 | C | 3 | PLMF | Dallas, TX terminal | Bonham, TX | 74 |   |   |   |
| 26-0717 | D | 1 | YTRN | Billings, MT | Laurel, MT transload | 17 |   |   |   |
| 26-0717 | D | 2 | RLCL | Laurel, MT transload | Bonham, TX team track | 1487 |   |   |   |
| 26-0717 | D | 3 | DDRY | Bonham, TX team track | Bonham, TX | 4 |   |   |   |
| 26-0718 | A | 1 | PLMF | Billings, MT | Denver, CO terminal | 555 |   |   |   |
| 26-0718 | A | 2 | PLMF | Denver, CO terminal | Albuquerque, NM terminal | 447 |   |   |   |
| 26-0718 | A | 3 | PLMF | Albuquerque, NM terminal | Mesa, AZ | 428 |   |   |   |

… (43 more rows in the original file)
