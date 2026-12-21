# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CT-185\_26-14\_outturn\_calculations.xlsx

[Open the file](output/CT-185_26-14_outturn_calculations.xlsx) · Excel workbook, 135 KB

**Sheet: Result**

| Result: quantities to invoice |   |   |   |   |
|---|---|---|---|---|
| Job 26-1041. ATB Manatee Trader / barge CT-185, voyage 26-14, Pendola Point Fuel Terminal, Tampa, October 13 to 14, 2026 |   |   |   |   |
| Barrels at 60 °F | CBOB 87 | ULSD No. 2 | Total | How it was found |
| INVOICE QUANTITY, bbl | 95875 | 61840 | 157715 | CBOB at outturn, ULSD at bill of lading. PSA 7.7, each grade on its own |
| Invoice quantity, gallons | 4026750 | 2597280 | 6624030 | 42 gallons to the barrel |
| Bill of lading | 96412 | 61840 | 158252 | BC-61077-A and BC-61077-B |
| Outturn | 95875 | 61718 | 157593 | CBOB: barge arrival less ROB, divided by factor (7.6). ULSD: shore tanks, rack, dock line and half the transmix (7.3 to 7.5) |
| Outturn less bill of lading | -537 | -122 | -659 |   |
| Percent of bill of lading | -0.0056 | -0.002 |   |   |
| Tolerance, bbl either way | 289.236 | 185.52 |   | 0.30 percent of bill of lading |
| Within tolerance? | No | Yes |   | Within: invoice bill of lading. Outside: invoice outturn |
| Guide to the sheets |   |   |   |   |
| Comparison | Bill of lading, sailing, arrival and outturn side by side, and where the difference arose |   |   |   |
| Outturn | The outturn and settlement test for each grade |   |   |   |
| Shore | Eight shore gauges worked from the tape reading to barrels at 60 °F |   |   |   |
| Rack | Every diesel ticket, with the reason it is counted or not |   |   |   |
| Line | Dock line contents and transmix cut |   |   |   |
| Barge | Sailing and arrival ullages, all twelve tanks |   |   |   |
| ROB | Liquid left on board, worked as a wedge |   |   |   |
| VEF | Barge experience factor, from the owner's voyage record |   |   |   |
| Emails | The two sides' figures reconciled to ours |   |   |   |
| Checks | How far the answer could move |   |   |   |
| Notes | Method, assumptions and limits |   |   |   |
| Inputs | Gravities, bills of lading, constants, line and barge particulars |   |   |   |
| Table\_ sheets | Tank, ullage, trim and volume correction tables as supplied |   |   |   |
| Blue: entered from the papers. Black: formula. Green: carried from another sheet. Yellow: a result. |   |   |   |   |

**Sheet: Comparison**

| Bill of lading, barge on sailing, barge on arrival, outturn |   |   |   |   |
|---|---|---|---|---|
| Job 26-1041. ATB Manatee Trader / barge CT-185, voyage 26-14, Pendola Point Fuel Terminal, Tampa, October 13 to 14, 2026 |   |   |   |   |
| Barrels at 60 °F | CBOB | ULSD | Total | Basis |
| A. The four quantities |   |   |   |   |
| 1. Bill of lading | 96412 | 61840 | 158252 | Shore tanks at Pascagoula |
| 2. Barge on sailing, by her own tables | 96277 | 61911 | 158188 | Trim corrected, no experience factor |
| 3. Barge on arrival, by her own tables | 96230 | 61897 | 158127 | Trim corrected, no experience factor |
| Remaining on board after discharge | 86 | 14 | 100 | Four tanks: 3P, 5P, 5S and 6S |
| 4. Outturn | 95875 | 61718 | 157593 | CBOB by barge and factor (PSA 7.6). ULSD by shore tanks (PSA 7.3) |
| B. The barge corrected by her experience factor, so it can be set against shore figures |   |   |   |   |
| Barge on sailing / load factor | 96046.1 | 61762.4 | 157808 | Load factor 1.0024, sheet VEF |
| Barge on arrival / discharge factor | 95961.4 | 61724.1 | 157685 | Discharge factor 1.0028, sheet VEF |
| Arrival less remaining on board / discharge factor | 95875.4 | 61710.4 | 157586 | For ULSD this is a cross-check on the shore outturn |
| C. Differences, bbl and percent of bill of lading |   |   |   |   |
| Barge on sailing (own tables) less bill of lading | -135 | 71 | -64 | Load report shows -136 and +71 |
| percent of bill of lading | -0.0014 | 0.0011 | -0.0004 |   |
| Barge on sailing (load factor) less bill of lading | -365.93 | -77.6019 | -443.532 | The fair comparison with the Pascagoula shore figure |
| percent of bill of lading | -0.0038 | -0.0013 | -0.0028 |   |
| Barge on arrival less barge on sailing (own tables) | -47 | -14 | -61 | Same barge, same tables. The measure of loss on passage |
| percent of bill of lading | -0.0005 | -0.0002 | -0.0004 |   |
| Outturn less bill of lading | -537 | -122 | -659 | PSA 7.7 test: 0.30 percent |
| percent of bill of lading | -0.0056 | -0.002 | -0.0042 |   |
| ULSD: shore outturn less barge route | n/a | 7.6207 |   | Two independent measures of the same diesel |
| percent of bill of lading | n/a | 0.0001 |   |   |
| D. Where the difference from the bill of lading arose |   |   |   |   |
| Present when she sailed (load factor) | -365.93 | -77.6019 | -443.532 | Bill of lading against corrected barge figure at Pascagoula |
| On passage, by the barge's own ullages | -46.5355 | -13.6879 | -60.2234 | Within what ullages can resolve |
| Change from load factor to discharge factor | -38.1812 | -24.5978 | -62.779 | Arithmetic, not product. On her past voyages the two factors differ by this much |
| Left on board | -85.9408 | -13.7332 | -99.6739 | Corrected by the discharge factor |
| Shore outturn against barge route | -0.4124 | 7.6207 | 7.2083 | CBOB: rounding only, as the outturn is the barge route |
| Outturn less bill of lading | -537 | -122 | -659 |   |
| Check against section C | 0 | 0 |   |   |
| Present when she sailed, if the discharge factor is used at both ends | -404.241 | -102.238 |   | Same finding: most of the CBOB difference was there when she sailed |

**Sheet: Outturn**

| Outturn quantity and settlement for each grade |   |   |
|---|---|---|
| Job 26-1041. ATB Manatee Trader / barge CT-185, voyage 26-14, Pendola Point Fuel Terminal, Tampa, October 13 to 14, 2026 |   |   |
| CBOB: barge route, PSA 7.6 |   |   |
| T-12 opening gauge fit for custody transfer? | NO | In the roof's critical zone, legs pinned high. PSA 7.6 then puts the whole grade on barge figures |
| Barge on arrival, bbl at 60 °F | 96230 | Sheet Barge |
| Less remaining on board | -86.1814 | Sheet ROB |
| Discharged by barge measure | 96143.9 |   |
| Barge discharge experience factor | 1.0028 | Sheet VEF, nine voyages on the present tables |
| Corrected quantity | 95875.4 | The barge reads high, so divide |
| CBOB OUTTURN, whole barrels | 95875 | PSA 7.1 |
| Bill of lading | 96412 | PSA 7.2 |
| Outturn less bill of lading, bbl | -537 |   |
| Percent of bill of lading | -0.0056 |   |
| Tolerance, bbl either way | 289.236 | 0.30 percent, PSA 7.7 |
| Within tolerance? | No |   |
| CBOB TO INVOICE, bbl | 95875 | Within: bill of lading. Outside: outturn. PSA 7.7 |
| ULSD: shore route, PSA 7.3 to 7.5 |   |   |
| T-21 closing | 37775.6 | Sheet Shore |
| T-21 opening | -4390 |   |
| T-23 closing | 42523.9 |   |
| T-23 opening | -19615.2 |   |
| Diesel drawn at the rack from T-23 | 4194.64 | Sheet Rack, 29 tickets, B100 and the returned load left out. PSA 7.4 |
| Diesel left in the dock line | 1157.67 | Sheet Line. Held CBOB before, ULSD after. Discharged from the barge, PSA 7.3 |
| Half of the transmix cut | 71 | PSA 7.5 |
| Total, bbl at 60 °F | 61717.6 |   |
| ULSD OUTTURN, whole barrels | 61718 | PSA 7.1 |
| Bill of lading | 61840 | PSA 7.2 |
| Outturn less bill of lading, bbl | -122 |   |
| Percent of bill of lading | -0.002 |   |
| Tolerance, bbl either way | 185.52 | 0.30 percent, PSA 7.7 |
| Within tolerance? | Yes |   |
| ULSD TO INVOICE, bbl | 61840 | Within: bill of lading. Outside: outturn. PSA 7.7 |

**Sheet: Shore**

| Shore tank gauges, from the reading to barrels at 60 °F |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Job 26-1041. ATB Manatee Trader / barge CT-185, voyage 26-14, Pendola Point Fuel Terminal, Tampa, October 13 to 14, 2026 |   |   |   |   |   |   |   |   |
| Tank | T-12 | T-14 | T-21 | T-23 | T-12 | T-14 | T-21 | T-23 |
| Grade | CBOB | CBOB | ULSD | ULSD | CBOB | CBOB | ULSD | ULSD |
| Gauge | OPENING | OPENING | OPENING | OPENING | CLOSING | CLOSING | CLOSING | CLOSING |
| Ticket | SCG-26-4471 | SCG-26-4472 | SCG-26-4473 | SCG-26-4474 | SCG-26-4475 | SCG-26-4476 | SCG-26-4477 | SCG-26-4478 |
| Date and time | 2026-10-13 12:10 | 2026-10-13 12:32 | 2026-10-13 12:54 | 2026-10-13 13:12 | 2026-10-14 14:08 | 2026-10-14 14:29 | 2026-10-14 14:42 | 2026-10-14 14:56 |
| Reading |   |   |   |   |   |   |   |   |
| Method | INNAGE | INNAGE | INNAGE | INNAGE | INNAGE | INNAGE | OUTAGE | INNAGE |
| Gauge used, ft | 6 | 9 | 4 | 14 | 29 | 40 | 14 | 30 |
| Gauge used, in | 7.25 | 2.5 | 1.375 | 3.75 | 2.125 | 9 | 8.5 | 10.375 |
| Reference height, ft | 48 | 48 | 48 | 49 | 48 | 48 | 48 | 49 |
| Reference height, in | 11.375 | 10.5 | 7.25 | 1.625 | 11.375 | 10.5 | 7.25 | 1.625 |
| Innage, in (outage taken from reference height) | 79.25 | 110.5 | 49.375 | 171.75 | 350.125 | 489 | 406.75 | 370.375 |
| Water cut, in | 0 | 0.5 | 2.375 | 1.5 | 0 | 0.5 | 2.5 | 1.5 |
| Table volume |   |   |   |   |   |   |   |   |
| Table at whole inch below, bbl | 12795.7 | 15139.8 | 4721.6 | 20057.9 | 58294 | 68596.2 | 38429.6 | 43249 |
| Table at whole inch above, bbl | 12963.5 | 15280.9 | 4815.9 | 20174.4 | 58461.8 | 68737.3 | 38524 | 43365.5 |
| Total observed volume, bbl | 12837.6 | 15210.4 | 4756.96 | 20145.3 | 58315 | 68596.2 | 38500.4 | 43292.7 |
| Free water from table, bbl | 0 | 272.25 | 320.5 | 306.7 | 0 | 272.25 | 332.3 | 306.7 |
| Shell correction |   |   |   |   |   |   |   |   |
| Upper temp, °F | 83.8 | 84 | n/r | 84.6 | 83 | 82.9 | 82.8 | 83.4 |
| Middle temp, °F | n/r | n/r | 83.1 | 84.2 | 82.6 | 82.7 | 82.5 | 82.9 |
| Lower temp, °F | 83.2 | 83.7 | n/r | 83.7 | 82.5 | 82.4 | 82.5 | 82.6 |
| Average liquid temp, °F (to 0.1) | 83.5 | 83.9 | 83.1 | 84.2 | 82.7 | 82.7 | 82.6 | 83 |
| Air temp, °F | 87 | 87 | 88 | 88 | 84 | 84 | 85 | 85 |
| Shell temp, °F = (7 × liquid + air) / 8 | 83.9375 | 84.2875 | 83.7125 | 84.675 | 82.8625 | 82.8625 | 82.9 | 83.25 |
| Shell temp the table is built on, °F | 60 | 60 | 60 | 85 | 60 | 60 | 60 | 85 |
| Shell factor CTSh | 1.0003 | 1.0003 | 1.0003 | 1 | 1.0003 | 1.0003 | 1.0003 | 1 |
| Floating roof |   |   |   |   |   |   |   |   |
| Observed °API at tank temperature | 63.8 | 64.6 | 37.4 | 37.3 | 64.2 | 64.3 | 37.7 | 37.5 |
| Roof change per 1.0 °API from 60.0, bbl | 3.8 | 3.06 | no roof | no roof | 3.8 | 3.06 | no roof | no roof |
| Roof gravity adjustment, bbl (728 / 586 already in table) | -14.44 | -14.076 | 0 | 0 | -15.96 | -13.158 | 0 | 0 |
| To 60 °F |   |   |   |   |   |   |   |   |
| Gross observed volume, bbl | 12827.1 | 14928.5 | 4437.75 | 19838.6 | 58315.3 | 68329.9 | 38178.8 | 42985.1 |
| °API at 60 °F (lab) | 60.6 | 61.4 | 35.6 | 35.4 | 61.1 | 61.2 | 35.9 | 35.7 |
| Factor at table temp below | 0.9838 | 0.9837 | 0.9893 | 0.9888 | 0.9844 | 0.9844 | 0.9895 | 0.9893 |
| Factor at table temp above | 0.9834 | 0.9833 | 0.989 | 0.9886 | 0.9841 | 0.9841 | 0.9893 | 0.989 |
| Volume factor to 60 °F | 0.9838 | 0.9834 | 0.9892 | 0.9887 | 0.9843 | 0.9843 | 0.9894 | 0.9893 |
| Gross standard volume, bbl at 60 °F | 12619.1 | 14680.7 | 4390 | 19615.2 | 57398.6 | 67254.4 | 37775.6 | 42523.9 |
| Fit to gauge for custody transfer? |   |   |   |   |   |   |   |   |
| Roof legs | Pinned HIGH | Low | no roof | no roof | Pinned HIGH | Low | no roof | no roof |
| Critical zone from, in | 74 | 37 | n/a | n/a | 74 | 37 | n/a | n/a |
| Critical zone to, in | 88 | 51 | n/a | n/a | 88 | 51 | n/a | n/a |
| Result | NO | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| T-12 opening: innage 6'-7 1/4" is between 6'-2" and 7'-4", the zone in which the roof is partly on its legs when they are pinned high. The terminal log shows the legs pinned high at the start of the job. The roof allowance is not known in that zone, so the opening volume is not a custody figure. It … |   |   |   |   |   |   |   |   |
| Order of working: (table volume less free water) × shell factor, then the roof adjustment, then the factor to 60 °F. T-23's table is built on an 85 °F shell, the others on 60 °F. Observed °API is used only for the roof. Lab °API is used for the volume factor. n/r = not recorded on the ticket. |   |   |   |   |   |   |   |   |

**Sheet: Rack**

| Diesel drawn at the truck rack from T-23 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Job 26-1041. ATB Manatee Trader / barge CT-185, voyage 26-14, Pendola Point Fuel Terminal, Tampa, October 13 to 14, 2026 |   |   |   |   |   |   |   |   |   |   |   |
| Every diesel-group ticket in the file (10/12 to 10/15), status worked by formula. E10 tickets are left out: they draw on T-16 and the ethanol and premium tanks, not on a receiving tank. |   |   |   |   |   |   |   |   |   |   |   |
| Meters |   |   |   |   |   |   |   |   |   |   |   |
| Meter | Last proved | Days before | OK? |   |   |   |   |   |   |   |   |
| M4 | 2026-08-19 | 55 | Yes |   |   |   |   |   |   |   |   |
| M5 | 2026-08-19 | 55 | Yes |   |   |   |   |   |   |   |   |
| M6 | 2026-08-20 | 54 | Yes |   |   |   |   |   |   |   |   |
| Summary |   |   |   |   |   |   |   |   |   |   |   |
| Product | Tickets counted | Net gal | Share | Diesel, bbl at 60 °F |   |   |   |   |   |   |   |
| ULSD | 10 | 62635 | 1 | 1491.31 |   | Check: sum by product less sum by ticket, bbl |   |   |   |   | 0 |
| ULSD-DYED | 10 | 62742 | 1 | 1493.86 |   | B100 in the counted blends, from T-31, bbl |   |   |   |   | 191.119 |
| B10 | 6 | 37380 | 0.9 | 801 |   | Ticket 418379, loaded and pumped back, bbl |   |   |   |   | 169.619 |
| B20 | 3 | 21445 | 0.8 | 408.476 |   | All finished product, returned load included, bbl |   |   |   |   | 4555.38 |
| Total | 29 | 184202 |   | 4194.64 |   |   |   |   |   |   |   |
| Ticket | Load start | Load end | Meter | Carrier | Truck | Product | Gross gal | Net gal at 60 °F | Ticket status | Counted? | Diesel gal counted |
| 418208 | 2026-10-12 00:19 | 2026-10-12 00:39 | M6 | Suncoast Petroleum Transport | 132 | ULSD-DYED | 7291 | 7210 | COMPLETE | No, before opening gauge | 0 |
| 418210 | 2026-10-12 01:21 | 2026-10-12 01:44 | M6 | Polk County Co-op | 161 | ULSD | 7001 | 6924 | COMPLETE | No, before opening gauge | 0 |
| 418212 | 2026-10-12 02:19 | 2026-10-12 02:36 | M4 | Polk County Co-op | 104 | ULSD | 3793 | 3753 | COMPLETE | No, before opening gauge | 0 |
| 418213 | 2026-10-12 02:44 | 2026-10-12 03:01 | M4 | Suncoast Petroleum Transport | 162 | B10 | 6997 | 6923 | COMPLETE | No, before opening gauge | 0 |
| 418216 | 2026-10-12 03:33 | 2026-10-12 03:53 | M4 | Bay Area Tank Lines | 182 | ULSD | 3793 | 3753 | COMPLETE | No, before opening gauge | 0 |
| 418218 | 2026-10-12 04:12 | 2026-10-12 04:32 | M6 | Gasparilla Fuel Dist. | 185 | ULSD-DYED | 7502 | 7420 | COMPLETE | No, before opening gauge | 0 |
| 418221 | 2026-10-12 04:43 | 2026-10-12 05:01 | M4 | Hillsborough Oil | 146 | B10 | 7455 | 7375 | COMPLETE | No, before opening gauge | 0 |
| 418224 | 2026-10-12 05:16 | 2026-10-12 05:43 | M6 | Nature Coast Carriers | 172 | B10 | 7347 | 7267 | COMPLETE | No, before opening gauge | 0 |
| 418226 | 2026-10-12 05:37 | 2026-10-12 06:02 | M4 | Suncoast Petroleum Transport | 179 | ULSD | 7498 | 7414 | COMPLETE | No, before opening gauge | 0 |
| 418227 | 2026-10-12 05:50 | 2026-10-12 06:13 | M6 | Hillsborough Oil | 166 | ULSD-DYED | 4199 | 4152 | COMPLETE | No, before opening gauge | 0 |
| 418228 | 2026-10-12 05:56 | 2026-10-12 06:20 | M5 | Gasparilla Fuel Dist. | 105 | ULSD | 7349 | 7266 | COMPLETE | No, before opening gauge | 0 |
| 418229 | 2026-10-12 06:04 | 2026-10-12 06:28 | M5 | Gasparilla Fuel Dist. | 110 | ULSD | 7446 | 7359 | COMPLETE | No, before opening gauge | 0 |
| 418235 | 2026-10-12 07:22 | 2026-10-12 07:49 | M5 | Nature Coast Carriers | 129 | ULSD | 7001 | 6927 | COMPLETE | No, before opening gauge | 0 |
| 418237 | 2026-10-12 07:49 | 2026-10-12 08:16 | M6 | Bay Area Tank Lines | 157 | ULSD-DYED | 6994 | 6919 | COMPLETE | No, before opening gauge | 0 |
| 418238 | 2026-10-12 07:54 | 2026-10-12 08:11 | M5 | Polk County Co-op | 181 | ULSD | 4191 | 4146 | COMPLETE | No, before opening gauge | 0 |
| 418240 | 2026-10-12 08:14 | 2026-10-12 08:33 | M6 | Suncoast Petroleum Transport | 120 | ULSD | 6998 | 6921 | COMPLETE | No, before opening gauge | 0 |
| 418243 | 2026-10-12 08:50 | 2026-10-12 09:14 | M6 | Suncoast Petroleum Transport | 111 | ULSD | 6996 | 6921 | COMPLETE | No, before opening gauge | 0 |
| 418249 | 2026-10-12 10:11 | 2026-10-12 10:38 | M4 | Gasparilla Fuel Dist. | 124 | ULSD | 6997 | 6920 | COMPLETE | No, before opening gauge | 0 |
| 418252 | 2026-10-12 10:44 | 2026-10-12 11:11 | M6 | Bay Area Tank Lines | 148 | ULSD | 3798 | 3756 | COMPLETE | No, before opening gauge | 0 |
| 418262 | 2026-10-12 12:27 | 2026-10-12 12:51 | M4 | Gasparilla Fuel Dist. | 188 | ULSD | 7358 | 7277 | COMPLETE | No, before opening gauge | 0 |
| 418264 | 2026-10-12 12:56 | 2026-10-12 13:23 | M6 | Bay Area Tank Lines | 119 | B20 | 4193 | 4146 | COMPLETE | No, before opening gauge | 0 |
| 418265 | 2026-10-12 13:04 | 2026-10-12 13:26 | M5 | Polk County Co-op | 134 | ULSD | 7351 | 7270 | COMPLETE | No, before opening gauge | 0 |
| 418266 | 2026-10-12 13:17 | 2026-10-12 13:41 | M6 | Nature Coast Carriers | 149 | B20 | 7391 | 7309 | COMPLETE | No, before opening gauge | 0 |
| 418267 | 2026-10-12 13:34 | 2026-10-12 14:00 | M5 | Nature Coast Carriers | 188 | B10 | 3795 | 3752 | COMPLETE | No, before opening gauge | 0 |
| 418269 | 2026-10-12 14:05 | 2026-10-12 14:26 | M4 | Hillsborough Oil | 137 | ULSD | 7352 | 7272 | COMPLETE | No, before opening gauge | 0 |
| 418272 | 2026-10-12 14:27 | 2026-10-12 14:50 | M5 | Nature Coast Carriers | 108 | ULSD-DYED | 7395 | 7315 | COMPLETE | No, before opening gauge | 0 |
| 418273 | 2026-10-12 14:33 | 2026-10-12 14:51 | M5 | Hillsborough Oil | 116 | ULSD | 7346 | 7263 | COMPLETE | No, before opening gauge | 0 |
| 418274 | 2026-10-12 14:43 | 2026-10-12 15:05 | M4 | Suncoast Petroleum Transport | 164 | ULSD | 3793 | 3751 | COMPLETE | No, before opening gauge | 0 |
| 418276 | 2026-10-12 15:02 | 2026-10-12 15:28 | M5 | Nature Coast Carriers | 160 | ULSD | 7344 | 7260 | COMPLETE | No, before opening gauge | 0 |
| 418279 | 2026-10-12 15:38 | 2026-10-12 16:00 | M6 | Suncoast Petroleum Transport | 154 | ULSD | 7300 | 7222 | COMPLETE | No, before opening gauge | 0 |
| 418280 | 2026-10-12 15:50 | 2026-10-12 16:11 | M5 | Hillsborough Oil | 176 | ULSD | 7409 | 7329 | COMPLETE | No, before opening gauge | 0 |
| 418282 | 2026-10-12 16:10 | 2026-10-12 16:34 | M4 | Gasparilla Fuel Dist. | 106 | B10 | 6993 | 6916 | COMPLETE | No, before opening gauge | 0 |
| 418285 | 2026-10-12 16:50 | 2026-10-12 17:15 | M5 | Polk County Co-op | 158 | ULSD | 7294 | 7212 | COMPLETE | No, before opening gauge | 0 |
| 418288 | 2026-10-12 17:36 | 2026-10-12 18:01 | M6 | Polk County Co-op | 125 | ULSD | 7402 | 7323 | COMPLETE | No, before opening gauge | 0 |
| 418289 | 2026-10-12 17:44 | 2026-10-12 18:05 | M5 | Polk County Co-op | 158 | ULSD | 7395 | 7315 | COMPLETE | No, before opening gauge | 0 |
| 418292 | 2026-10-12 18:18 | 2026-10-12 18:40 | M4 | Gasparilla Fuel Dist. | 149 | ULSD-DYED | 3795 | 3753 | COMPLETE | No, before opening gauge | 0 |
| 418294 | 2026-10-12 18:58 | 2026-10-12 19:15 | M5 | Nature Coast Carriers | 159 | ULSD | 7456 | 7373 | COMPLETE | No, before opening gauge | 0 |
| 418296 | 2026-10-12 19:47 | 2026-10-12 20:14 | M5 | Hillsborough Oil | 111 | B20 | 7353 | 7270 | COMPLETE | No, before opening gauge | 0 |
| 418299 | 2026-10-12 21:01 | 2026-10-12 21:21 | M5 | Gasparilla Fuel Dist. | 150 | B10 | 7499 | 7419 | COMPLETE | No, before opening gauge | 0 |
| 418300 | 2026-10-12 21:14 | 2026-10-12 21:37 | M5 | Gasparilla Fuel Dist. | 136 | ULSD-DYED | 7296 | 7216 | COMPLETE | No, before opening gauge | 0 |
| 418301 | 2026-10-12 21:41 | 2026-10-12 22:07 | M4 | Polk County Co-op | 143 | B10 | 7293 | 7214 | COMPLETE | No, before opening gauge | 0 |
| 418303 | 2026-10-12 22:24 | 2026-10-12 22:49 | M6 | Gasparilla Fuel Dist. | 104 | ULSD | 7344 | 7262 | COMPLETE | No, before opening gauge | 0 |
| 418306 | 2026-10-12 23:42 | 2026-10-13 00:01 | M5 | Bay Area Tank Lines | 125 | B10 | 3800 | 3758 | COMPLETE | No, before opening gauge | 0 |
| 418307 | 2026-10-13 00:05 | 2026-10-13 00:32 | M5 | Bay Area Tank Lines | 137 | ULSD | 7353 | 7273 | COMPLETE | No, before opening gauge | 0 |

… (67 more rows in the original file)

**Sheet: Line**

| Dock line contents and transmix cut |   |   |   |
|---|---|---|---|
| Job 26-1041. ATB Manatee Trader / barge CT-185, voyage 26-14, Pendola Point Fuel Terminal, Tampa, October 13 to 14, 2026 |   |   |   |
| Step | ULSD, end of job | CBOB, start of job | Basis |
| Inside diameter, in | 15.25 | 15.25 | 16 in line, 0.375 in wall |
| Line volume, bbl at line temperature | 1170.25 | 1170.25 | 5,180 ft, dock manifold to tank manifold. No correction for pipe pressure or temperature (under 1 bbl) |
| Line temperature, °F | 83 | 82.5 | Terminal log |
| °API at 60 °F | 36 | 60.9 | SCG-891 and SCG-890, which also prove the product in the line |
| Factor at table temp below | 0.9892 | 0.9844 |   |
| Factor at table temp above | 0.989 | 0.9841 |   |
| Volume factor to 60 °F | 0.9892 | 0.9844 |   |
| Line contents, bbl at 60 °F | 1157.67 | 1152.04 | ULSD: left the barge and is in the line, not in a tank, so it is added. CBOB: was the terminal's own before the job and was pushed to T-14, so it comes off the CBOB tank rise |
| Transmix cut to T-5 |   |   |   |
| Cut, bbl net at 60 °F | 142 |   | Log, 10/14 03:16 |
| Half to each grade, bbl | 71 |   | PSA 7.5 |
| Does the pumping time agree with the line volume? |   |   |   |
| ULSD start to clear diesel at tank manifold, minutes | 21 |   | Log, 02:55 to 03:16 |
| Logged rate, bbl/hr | 3500 |   | Log, 02:55 |
| Pumped in that time, bbl | 1225 |   | Line volume plus most of the cut. The calculated line volume is of the right size. |

**Sheet: Barge**

| Barge ullages, from the reading to barrels at 60 °F |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Job 26-1041. ATB Manatee Trader / barge CT-185, voyage 26-14, Pendola Point Fuel Terminal, Tampa, October 13 to 14, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| On sailing, Pascagoula, 10/11/26 16:40 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Draft fwd, ft |   |   | 24.5833 |   | Trim by stern, ft |   | 2 |   |   |   |   |   |   |   |   |
| Draft aft, ft |   |   | 26.5833 |   | Trim correction to add, in |   | 1.42 |   |   |   |   |   |   |   |   |
| Tank | Grade | Ullage ft | Ullage in | Observed, in | Trim corr., in | Corrected, in | Table at inch above, bbl | Table at inch below, bbl | Observed volume, bbl | Temp °F | °API at 60 | Factor, temp below | Factor, temp above | Volume factor | bbl at 60 °F |
| 1P | CBOB | 12 | 3.375 | 147.375 | 1.42 | 148.795 | 11583.3 | 11549.6 | 11556.5 | 84.5 | 61.3 | 0.983 | 0.9826 | 0.983 | 11360 |
| 1S | CBOB | 12 | 4.375 | 148.375 | 1.42 | 149.795 | 11558.5 | 11524.8 | 11531.7 | 83.8 | 61.3 | 0.9837 | 0.9833 | 0.9835 | 11341.2 |
| 2P | CBOB | 12 | 3.5 | 147.5 | 1.42 | 148.92 | 12386.8 | 12350.8 | 12353.7 | 83.8 | 61.3 | 0.9837 | 0.9833 | 0.9835 | 12149.6 |
| 2S | CBOB | 12 | 2.125 | 146.125 | 1.42 | 147.545 | 12435 | 12399 | 12415.4 | 84.2 | 61.3 | 0.9833 | 0.983 | 0.9832 | 12206.9 |
| 3P | CBOB | 11 | 11 | 143 | 1.42 | 144.42 | 12558.6 | 12522.6 | 12543.5 | 84.1 | 61.3 | 0.9833 | 0.983 | 0.9833 | 12333.6 |
| 3S | CBOB | 12 | 0.875 | 144.875 | 1.42 | 146.295 | 12501.3 | 12465.2 | 12490.6 | 84.7 | 61.3 | 0.983 | 0.9826 | 0.9829 | 12276.6 |
| 4P | ULSD | 4 | 6.875 | 54.875 | 1.42 | 56.295 | 15737.7 | 15701.6 | 15727 | 84.1 | 36.1 | 0.9888 | 0.9885 | 0.9887 | 15549.6 |
| 4S | ULSD | 4 | 7.75 | 55.75 | 1.42 | 57.17 | 15713.7 | 15677.6 | 15707.6 | 84.3 | 36.1 | 0.9888 | 0.9885 | 0.9886 | 15529 |
| 5P | CBOB | 11 | 11.125 | 143.125 | 1.42 | 144.545 | 12543.4 | 12507.4 | 12523.8 | 84 | 61.3 | 0.9833 | 0.983 | 0.9833 | 12315.1 |
| 5S | CBOB | 12 | 0.125 | 144.125 | 1.42 | 145.545 | 12519.6 | 12483.6 | 12500 | 83.8 | 61.3 | 0.9837 | 0.9833 | 0.9835 | 12293.5 |
| 6P | ULSD | 3 | 11.125 | 47.125 | 1.42 | 48.545 | 15605.7 | 15570.5 | 15586.5 | 84.2 | 36.1 | 0.9888 | 0.9885 | 0.9887 | 15410.1 |
| 6S | ULSD | 3 | 11.375 | 47.375 | 1.42 | 48.795 | 15624.2 | 15589.1 | 15596.3 | 83.9 | 36.1 | 0.989 | 0.9888 | 0.9888 | 15421.9 |
| Total | CBOB |   |   |   |   |   |   |   | 97915.2 |   |   |   |   |   | 96276.6 |
| Total | ULSD |   |   |   |   |   |   |   | 62617.4 |   |   |   |   |   | 61910.6 |
| On arrival, Pendola Point, 10/13/26 11:25 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Draft fwd, ft |   |   | 24.0833 |   | Trim by stern, ft |   | 3 |   |   |   |   |   |   |   |   |
| Draft aft, ft |   |   | 27.0833 |   | Trim correction to add, in |   | 2.14 |   |   |   |   |   |   |   |   |
| Tank | Grade | Ullage ft | Ullage in | Observed, in | Trim corr., in | Corrected, in | Table at inch above, bbl | Table at inch below, bbl | Observed volume, bbl | Temp °F | °API at 60 | Factor, temp below | Factor, temp above | Volume factor | bbl at 60 °F |
| 1P | CBOB | 12 | 3.375 | 147.375 | 2.14 | 149.515 | 11549.6 | 11516 | 11532.3 | 82.2 | 61.2 | 0.9847 | 0.9844 | 0.9846 | 11354.8 |
| 1S | CBOB | 12 | 4.125 | 148.125 | 2.14 | 150.265 | 11524.8 | 11491.1 | 11515.9 | 82.3 | 61.2 | 0.9847 | 0.9844 | 0.9845 | 11337.8 |
| 2P | CBOB | 12 | 3.375 | 147.375 | 2.14 | 149.515 | 12350.8 | 12314.8 | 12332.3 | 82.2 | 61.2 | 0.9847 | 0.9844 | 0.9846 | 12142.5 |
| 2S | CBOB | 12 | 1.875 | 145.875 | 2.14 | 148.015 | 12399 | 12362.9 | 12398.5 | 82.7 | 61.2 | 0.9844 | 0.9841 | 0.9843 | 12203.3 |
| 3P | CBOB | 11 | 10.875 | 142.875 | 2.14 | 145.015 | 12522.6 | 12486.5 | 12522.1 | 82.4 | 61.2 | 0.9847 | 0.9844 | 0.9845 | 12327.6 |
| 3S | CBOB | 12 | 0.875 | 144.875 | 2.14 | 147.015 | 12465.2 | 12429.1 | 12464.7 | 82.6 | 61.2 | 0.9844 | 0.9841 | 0.9843 | 12269.3 |
| 4P | ULSD | 4 | 6.5 | 54.5 | 2.14 | 56.64 | 15737.7 | 15701.6 | 15714.6 | 82.4 | 36 | 0.9897 | 0.9895 | 0.9895 | 15550.1 |
| 4S | ULSD | 4 | 7.625 | 55.625 | 2.14 | 57.765 | 15713.7 | 15677.6 | 15686.1 | 82 | 36 | 0.9897 | 0.9895 | 0.9897 | 15524.8 |
| 5P | CBOB | 11 | 11.125 | 143.125 | 2.14 | 145.265 | 12507.4 | 12471.3 | 12497.8 | 82.2 | 61.2 | 0.9847 | 0.9844 | 0.9846 | 12305.5 |
| 5S | CBOB | 11 | 11.875 | 143.875 | 2.14 | 146.015 | 12483.6 | 12447.5 | 12483.1 | 82.4 | 61.2 | 0.9847 | 0.9844 | 0.9845 | 12289.2 |
| 6P | ULSD | 3 | 10.875 | 46.875 | 2.14 | 49.015 | 15570.5 | 15535.4 | 15570 | 82.5 | 36 | 0.9895 | 0.9892 | 0.9895 | 15406.2 |
| 6S | ULSD | 3 | 11.125 | 47.125 | 2.14 | 49.265 | 15589.1 | 15553.9 | 15579.8 | 82.5 | 36 | 0.9895 | 0.9892 | 0.9895 | 15415.9 |
| Total | CBOB |   |   |   |   |   |   |   | 97746.5 |   |   |   |   |   | 96230 |
| Total | ULSD |   |   |   |   |   |   |   | 62550.4 |   |   |   |   |   | 61896.9 |
| No free water found in any tank. Larger ullage means less cargo, so the trim correction lowers the volume. Ullage tables are set CT185-UT-02, in force since 6 March 2026. The load report prints 96,276 bbl for CBOB on sailing. Our working rounds to 96,277. The one barrel is rounding. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: ROB**

| Quantity remaining on board (wedge) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Job 26-1041. ATB Manatee Trader / barge CT-185, voyage 26-14, Pendola Point Fuel Terminal, Tampa, October 13 to 14, 2026 |   |   |   |   |   |   |   |   |   |   |   |
| Draft fwd, ft |   |   | 8.1667 |   | Slope of liquid surface, ft per ft |   |   |   | 0.0104 |   |   |
| Draft aft, ft |   |   | 13.1667 |   |   |   |   |   |   |   |   |
| Trim by stern, ft |   |   | 5 |   |   |   |   |   |   |   |   |
| Tank | Grade | Sounding, in | Temp °F | Wedge length, ft | Depth at after bulkhead, ft | Shorter than tank? | Volume, cu ft | Volume, bbl | °API at 60 | Volume factor | bbl at 60 °F |
| 1P | CBOB | Dry |   |   |   |   |   |   |   |   | 0 |
| 1S | CBOB | Dry |   |   |   |   |   |   |   |   | 0 |
| 2P | CBOB | Dry |   |   |   |   |   |   |   |   | 0 |
| 2S | CBOB | Dry |   |   |   |   |   |   |   |   | 0 |
| 3P | CBOB | 1.25 | 82.4 | 14 | 0.1458 | Yes, wedge | 38.2812 | 6.8182 | 61.2 | 0.9845 | 6.7123 |
| 3S | CBOB | Dry |   |   |   |   |   |   |   |   | 0 |
| 4P | ULSD | Dry |   |   |   |   |   |   |   |   | 0 |
| 4S | ULSD | Dry |   |   |   |   |   |   |   |   | 0 |
| 5P | CBOB | 3.5 | 81.7 | 32 | 0.3333 | Yes, wedge | 200 | 35.6215 | 61.2 | 0.985 | 35.0858 |
| 5S | CBOB | 4 | 82.4 | 36 | 0.375 | Yes, wedge | 253.125 | 45.0835 | 61.2 | 0.9845 | 44.3833 |
| 6P | ULSD | Dry |   |   |   |   |   |   |   |   | 0 |
| 6S | ULSD | 2 | 82 | 20 | 0.2083 | Yes, wedge | 78.125 | 13.9147 | 36 | 0.9897 | 13.7716 |
| Total | CBOB |   |   |   |   |   |   | 87.5232 |   |   | 86.1814 |
| Total | ULSD |   |   |   |   |   |   | 13.9147 |   |   | 13.7716 |
| Free-flowing liquid lay at the after end and none was found at the forward stripping hatch, so it is a wedge and the main ullage table does not apply. No wedge table was issued with the set, so the volume is worked from the trim and the tank dimensions. Wedge length = sounding / slope + 4 ft, … |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: VEF**

| Barge experience factor |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Job 26-1041. ATB Manatee Trader / barge CT-185, voyage 26-14, Pendola Point Fuel Terminal, Tampa, October 13 to 14, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| New tables in force from |   |   | 2026-03-06 |   |   |   |   |   |   |   |   |   |   |   |   |
| Gross error limit, ratio from 1 |   |   | 0.02 |   |   |   |   |   |   |   |   |   |   |   |   |
| Limit from mean |   |   | 0.003 |   |   |   |   |   |   |   |   |   |   |   |   |
| Voyage | Load port | Load completed | Load: shore | Load: barge | Disch.: barge | Disch.: shore | On new tables? | First voyage after yard? | Disch. ratio | Disch.: shore figure independent? | Disch.: passes first tests | Disch.: from mean | Disch.: USED | Load ratio | Load: shore figure independent? |
| 25-07 | Lake Charles, LA | 2025-06-12 | 152222 | 151704 | 151601 | 152057 | No | No | 0.997 | Yes | No |   | Out | 0.9966 | Yes |
| 25-08 | Mobile, AL | 2025-06-25 | 154965 | 154516 | 154434 | 154821 | No | No | 0.9975 | Yes | No |   | Out | 0.9971 | Yes |
| 25-09 | Pascagoula, MS | 2025-07-11 | 158405 | 157819 | 157767 | 158273 | No | No | 0.9968 | Yes | No |   | Out | 0.9963 | Yes |
| 25-10 | Mobile, AL | 2025-07-24 | 145630 | 145164 | 145084 | 145579 | No | No | 0.9966 | Yes | No |   | Out | 0.9968 | Yes |
| 25-11 | Pascagoula, MS | 2025-08-06 | 145488 | 145124 | 145078 | 145383 | No | No | 0.9979 | Yes | No |   | Out | 0.9975 | Yes |
| 25-12 | Pascagoula, MS | 2025-08-19 | 151216 | 150626 | 150547 | 151015 | No | No | 0.9969 | Yes | No |   | Out | 0.9961 | Yes |
| 25-13 | Pascagoula, MS | 2025-09-03 | 137385 | 136973 | 136902 | 137273 | No | No | 0.9973 | Yes | No |   | Out | 0.997 | Yes |
| 25-14 | Garyville, LA | 2025-09-19 | 165846 | 165299 | 165221 | 165702 | No | No | 0.9971 | Yes | No |   | Out | 0.9967 | Yes |
| 25-15 | Pascagoula, MS | 2025-10-04 | 150645 | 150223 | 150163 | 150494 | No | No | 0.9978 | Yes | No |   | Out | 0.9972 | Yes |
| 25-16 | Garyville, LA | 2025-10-19 | 165419 | 164741 | 164659 | 165237 | No | No | 0.9965 | Yes | No |   | Out | 0.9959 | Yes |
| 25-17 | Pascagoula, MS | 2025-11-01 | 138737 | 138307 | 138237 | 138597 | No | No | 0.9974 | Yes | No |   | Out | 0.9969 | Yes |
| 25-18 | Pascagoula, MS | 2025-11-17 | 133569 | 133115 | 133024 | 133424 | No | No | 0.997 | Yes | No |   | Out | 0.9966 | Yes |
| 26-01 | Mobile, AL | 2026-03-17 | 153949 | 154318 | 154235 | 153804 | Yes | Yes | 1.0028 | Yes | No |   | Out | 1.0024 | Yes |
| 26-02 | Pascagoula, MS | 2026-04-01 | 162070 | 162362 | 162268 | 161912 | Yes | No | 1.0022 | Yes | Yes | -0.001 | USED | 1.0018 | Yes |
| 26-03 | Garyville, LA | 2026-04-16 | 156283 | 156752 | 156649 | 156118 | Yes | No | 1.0034 | Yes | Yes | 0.0002 | USED | 1.003 | Yes |
| 26-04 | Pascagoula, MS | 2026-04-30 | 138673 | 139047 | 138978 | 138978 | Yes | No | 1 | No | No |   | Out | 1.0027 | Yes |
| 26-05 | Lake Charles, LA | 2026-05-16 | 156621 | 156950 | 156845 | 156438 | Yes | No | 1.0026 | Yes | Yes | -0.0006 | USED | 1.0021 | Yes |
| 26-06 | Lake Charles, LA | 2026-06-01 | 149208 | 149208 | 149111 | 148650 | Yes | No | 1.0031 | Yes | Yes | -0.0001 | USED | 1 | No |
| 26-07 | Pascagoula, MS | 2026-06-16 | 155932 | 156322 | 156215 | 152613 | Yes | No | 1.0236 | Yes | No |   | Out | 1.0025 | Yes |
| 26-08 | Mobile, AL | 2026-06-30 | 146291 | 146701 | 146656 | 146378 | Yes | No | 1.0019 | Yes | Yes | -0.0013 | USED | 1.0028 | Yes |
| 26-09 | Garyville, LA | 2026-07-13 | 140547 | 140828 | 140762 | 140341 | Yes | No | 1.003 | Yes | Yes | -0.0002 | USED | 1.002 | Yes |
| 26-10 | Pascagoula, MS | 2026-07-27 | 164783 | 165162 | 165050 | 163886 | Yes | No | 1.0071 | Yes | Yes | 0.0039 | Out | 1.0023 | Yes |
| 26-11 | Lake Charles, LA | 2026-08-12 | 157147 | 156958 | 156886 | 156339 | Yes | No | 1.0035 | Yes | Yes | 0.0003 | USED | 0.9988 | Yes |
| 26-12 | Lake Charles, LA | 2026-08-26 | 135413 | 135752 | 135658 | 135320 | Yes | No | 1.0025 | Yes | Yes | -0.0007 | USED | 1.0025 | Yes |
| 26-13 | Pascagoula, MS | 2026-09-08 | 137709 | 138026 | 137985 | 137572 | Yes | No | 1.003 | Yes | Yes | -0.0002 | USED | 1.0023 | Yes |
| Mean ratio of voyages passing the first tests |   |   |   |   |   |   |   |   | 1.0032 |   |   |   |   | 1.0021 |   |
| Voyages used |   |   |   |   |   |   |   |   | 9 |   |   |   |   | 10 |   |
| Sum of barge / sum of shore, voyages used |   |   |   |   |   |   |   |   | 1.0028 |   |   |   |   | 1.0024 |   |
| EXPERIENCE FACTOR (4 places) |   |   |   |   |   |   |   |   | 1.0028 |   |   |   |   | 1.0024 |   |
| Why voyages are out. 25-07 to 25-18: before the yard period, on the superseded tables. The ratios move from about 0.997 to about 1.003, which is the new tables, not the cargo. 26-01: first voyage after the yard. 26-04 discharge: outturn was itself a barge figure. 26-06 load: bill of lading was … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Use. Factor = barge / shore, so a barge quantity is divided by it. The discharge factor is the one PSA 7.6 calls for. The load factor is used only to compare the barge on sailing with the bill of lading. The record gives all grades together, so one factor serves both grades. At least five … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Emails**

| How the figures in the two emails compare with ours |   |   |   |
|---|---|---|---|
| Job 26-1041. ATB Manatee Trader / barge CT-185, voyage 26-14, Pendola Point Fuel Terminal, Tampa, October 13 to 14, 2026 |   |   |   |
| Terminal email, October 14 | bbl |   | Remarks |
| ULSD as emailed (T-21, T-23 and rack) | 60841 |   |   |
| Add: diesel left in the dock line | 1157.67 |   | Discharged from the barge, not in any tank she counted |
| Add: half of the transmix cut | 71 |   | PSA 7.5 |
| Less: B100 in the B10 and B20 tickets | -191.119 |   | Came from T-31, not T-23 |
| Less: ticket 418379, loaded and pumped back | -169.619 |   | Already back in T-23 at the closing gauge. Adding the ticket counts it twice |
| Add: tank shell temperature correction | 8.451 |   | T-21 table is at 60 °F, T-23 at 85 °F |
| Rounding | 0.6156 |   | The five items account for the whole difference |
| ULSD outturn | 61718 |   |   |
| CBOB as emailed (T-12 and T-14) | 97326 |   |   |
| Less: CBOB already in the dock line, pushed to T-14 | -1152.04 |   | Terminal's own product from voyage 26-13 |
| Add: half of the transmix cut | 71 |   | PSA 7.5 |
| Add: tank shell temperature correction | 26.7052 |   |   |
| Shore figure for CBOB, if T-12 had been fit to gauge | 96271.7 |   | Not the outturn |
| Lowest it could be, if T-12 roof was wholly on its legs | 95555.5 |   | A roof on its legs displaces nothing, so the opening volume would be up to 728 bbl higher and the receipt lower |
| CBOB outturn under PSA 7.6 | 95875 |   | Falls between the two |
| CBOB as emailed, percent over bill of lading | 0.0095 |   | Outside 0.30 percent, so even her own figure would not give an invoice at bill of lading |
| Seller email, October 15 | CBOB | ULSD | Remarks |
| Arrival quantity as emailed | 96230 | 61897 |   |
| Our working of the same ullages | 96230 | 61897 | We agree the arrival figures |
| Less: left on board | -86.1814 | -13.7716 | The ROB survey was signed by the mate. Four tanks held liquid |
| Less: effect of the discharge experience factor | -268.451 | -172.789 | Required for CBOB by PSA 7.6 |
| Discharged, barge route | 95875.4 | 61710.4 | ULSD is settled on shore gauges. The barge route is shown as a cross-check |
| Outturn | 95875 | 61718 |   |

**Sheet: Checks**

| Would the invoice quantity change on a different view? |   |   |   |   |   |
|---|---|---|---|---|---|
| Job 26-1041. ATB Manatee Trader / barge CT-185, voyage 26-14, Pendola Point Fuel Terminal, Tampa, October 13 to 14, 2026 |   |   |   |   |   |
| CBOB: what if | Factor | Outturn | Percent of B/L | Invoice basis | Remarks |
| As reported | 1.0028 | 95875.4 | -0.0056 | Outturn | Nine voyages |
| Voyage 26-10 left in | 1.0033 | 95827.6 | -0.0061 | Outturn | Ratio 1.0071, the one voyage taken out on the 0.30 percent screen |
| Voyage 26-01, first after the yard, left in | 1.0028 | 95875.4 | -0.0056 | Outturn | Makes no difference |
| Lowest single voyage used (26-08) | 1.0019 | 95961.5 | -0.0047 | Outturn |   |
| Highest single voyage used (26-11) | 1.0035 | 95808.5 | -0.0063 | Outturn |   |
| No factor | 1 | 96143.9 | -0.0028 | Bill of lading | Not allowed by PSA 7.6. Shown because it is the seller's position once ROB is taken off |
| Voyages on the old tables only | 0.9971 | 96423.5 | 0.0001 | Bill of lading | Wrong tables. Shown because it would bring the grade within tolerance |
| Factor below which CBOB would go back to bill of lading | 1.0002 |   |   |   | Every voyage used is well above this |
| ULSD: what if | Quantity, bbl | Outturn | Percent of B/L | Invoice basis | Remarks |
| As reported | 61717.6 | 61717.6 | -0.002 | Bill of lading |   |
| Barge route instead of shore gauges | 61710.4 | 61710.4 | -0.0021 | Bill of lading | Independent of the shore tanks, the rack and the line |
| Dock line contents not counted | 60560 | 60560 | -0.0207 | Outturn | Wrong, since the line held CBOB before and ULSD after. This one item is the apparent diesel shortage |
| Returned load counted as drawn | 61887.3 | 61887.3 | 0.0008 | Bill of lading |   |
| B100 counted as diesel | 61908.8 | 61908.8 | 0.0011 | Bill of lading |   |
| Room left before ULSD would fall outside tolerance, bbl | 63.52 |   |   |   | About 5 percent of the line contents. The line being full at the end rests on the terminal log |

**Sheet: Notes**

| Method, assumptions and limits |   |
|---|---|
| Job 26-1041. ATB Manatee Trader / barge CT-185, voyage 26-14, Pendola Point Fuel Terminal, Tampa, October 13 to 14, 2026 |   |
| Method |   |
| 1 | Quantities are gross standard volume in barrels of 42 gallons at 60 °F (PSA 7.1). Final quantities are rounded to the whole barrel. Temperatures are averaged to 0.1 °F, shell and volume factors carried to five places and the experience factor to four. |
| 2 | Tank, ullage and volume correction tables are read by straight-line interpolation, as each table directs. |
| 3 | T-21 was closed by outage. Innage = reference height 48'-7 1/4" less outage 14'-8 1/2" = 33'-10 3/4". |
| 4 | The table for T-23 is built on an 85 °F shell. The other three are on 60 °F. The shell correction is worked from each table's own base. |
| Judgments made |   |
| 5 | CBOB is settled under PSA 7.6. T-12 was opened at 6'-7 1/4" with the roof legs pinned high, inside the critical zone of 6'-2" to 7'-4" printed on its gauge table. A tank gauged in that zone is not fit for custody transfer. PSA 7.6 applies to the whole grade, so T-14's good gauges do not save the … |
| 6 | Transmix is not added to the CBOB outturn. The barge route already measures all the CBOB that left the barge. |
| 7 | The dock line held the terminal's CBOB at the start and cargo ULSD at the end. PSA 7.3 asks for the quantity discharged from the barge, so the ULSD in the line is counted. |
| 8 | B10 and B20 are counted at 90 and 80 percent diesel, taking the product names as the blend by volume. Dye is ignored. |
| 9 | The experience factor uses voyages on table set CT185-UT-02 only. The screens on sheet VEF (first voyage after the yard, no independent shore figure, 2 percent gross error, 0.30 percent from the mean, five-voyage minimum) and the factor on barge over shore totals are our application of MPMS Chapter … |
| Limits |   |
| 10 | The T-12 opening gauge cannot be taken again. No CBOB shore outturn fit for custody transfer can be given for this voyage. |
| 11 | TK-204 at Pascagoula was closed on the terminal's automatic tank gauge, not by hand, and the Pascagoula shore lines were not proved by a line press (load report notes 1 and 2). |
| 12 | The voyage record is the barge owner's. We have not seen the reports behind it. |
| 13 | The dock line was pressed before discharge. The log records it as left full and blocked in at the end but records no press. Line contents are worked from the pipe size and length in the log. |
| 14 | Night entries in the terminal log were made by a relief operator and signed by G. Perez on 10/15. |
| 15 | Rack meter M1 was last proved 07/02/26, more than 90 days before. It carries E10 only and has no bearing here. M4, M5 and M6 are in date. |
| 16 | We have Articles 6 to 8 of the agreement. We have not seen the charter party or any letter of protest for this voyage. |

… (9 more sheets in the original file: Inputs, Table\_T-12, Table\_T-14, Table\_T-21, Table\_T-23, Table\_ullage, Table\_trim, Table\_VCF\_gasoline, Table\_VCF\_diesel)

## CT-185\_26-14\_outturn\_letter.docx

[Open the file](output/CT-185_26-14_outturn_letter.docx) · Word document, 40 KB

**Sparkman Channel Gaugers, Inc.**

Tampa, Florida

October 19, 2026

[TABLE]

**Barge CT-185, voyage 26-14, Pendola Point, October 13 to 14, 2026: outturn and invoice quantities**  
Product Supply Agreement PSA-2025-118. Our job 26-1041.

Dear Janet and Ronald,

Invoice the CBOB at our outturn, **95,875 barrels**, and the ULSD at the bill of lading, **61,840 barrels**. Our figures do not support a shortage claim against the barge.

| **Barrels at 60 °F**        | **Bill of lading** | **Outturn** | **Difference** | **Percent** | **INVOICE, bbl** | **Invoice, gallons** |
|-----------------------------|--------------------|-------------|----------------|-------------|------------------|----------------------|
| CBOB 87 (B/L BC-61077-A)    | 96,412             | 95,875      | -537           | -0.56%      | **95,875**       | 4,026,750            |
| ULSD No. 2 (B/L BC-61077-B) | 61,840             | 61,718      | -122           | -0.20%      | **61,840**       | 2,597,280            |

Article 7.7 settles each grade on its own. Within 0.30 percent of the bill of lading, the bill of lading is invoiced. Beyond it, the outturn is invoiced. The limit is 289 barrels for CBOB and 185 for ULSD.

##### How we found the outturn

**CBOB.** Our opening gauge of T-12 cannot be used. The level was 6'-7 1/4" and the terminal log shows the roof legs pinned high. Between 6'-2" and 7'-4" the roof then rests partly on its legs, and the product it displaces is not known. Article 7.6 in that case puts the whole grade on the barge's figures: 96,230 barrels on arrival, less 86 remaining on board, divided by her discharge experience factor of 1.0028. That gives 95,875.

The factor decides this result. Without it the CBOB would be 0.28 percent under, inside the limit. It comes from nine voyages since her tanks were re-measured and new tables issued in March 2026. Each of the nine, taken alone, would still put the CBOB outside the limit.

**ULSD.** Both shore tanks were fit to gauge, so Articles 7.3 to 7.5 apply. T-21 and T-23 rose 56,294 barrels. The rack drew 4,195 barrels of diesel from T-23. The dock line was left holding 1,158 barrels of the cargo. Half the transmix cut is 71. The total is 61,718. The barge's own figures, less remaining on board and corrected by the same factor, give 61,710.

##### Where the difference from the bill of lading arose

| **Barrels at 60 °F**                                                | **CBOB**   | **ULSD**   |
|---------------------------------------------------------------------|------------|------------|
| **Bill of lading**                                                  | **96,412** | **61,840** |
| Barge on sailing, by her own tables (load report: 96,276, rounding) | 96,277     | 61,911     |
| Barge on sailing, corrected by her load factor (1.0024)             | 96,046     | 61,762     |
| Barge on arrival, by her own tables                                 | 96,230     | 61,897     |
| Remaining on board after discharge                                  | 86         | 14         |
| **Outturn**                                                         | **95,875** | **61,718** |

**Most of the CBOB difference was there when she sailed.** Corrected by her load factor, the barge left Pascagoula 366 barrels under the bill of lading. Her ullages then fell by 47 barrels on passage, and 86 stayed on board. The other 38 is the gap between her load and discharge factors, not product.

The CBOB bill of lading rests on an automatic gauge reading for the closing of TK-204. The tank tops were shut for lightning and the figure was never checked by hand. That is the weakest point in the load figures, but the papers do not prove it wrong, and under Article 7.2 the bill of lading stands as issued. The ULSD tank was hand gauged before and after loading, and the corrected barge figure is within 78 barrels of it.

##### Claim against the barge

Our figures do not support one. Between sailing and arrival the barge's own ullages fell by 47 barrels of CBOB and 14 of ULSD, or 0.05 and 0.02 percent. That is within what ullages can measure and does not show a loss. The only cargo the papers place with the barge is the 100 barrels left on board: 86 of CBOB in 3P, 5P and 5S, and 14 of ULSD in 6S. Whether that can be claimed depends on the charter party, which we have not seen.

##### Janet, your figures

Your email does not break your 60,841 down, but the items below take it to our figure. Your tank figures agree with ours. The difference is almost all in what is added to them:

| **ULSD at 60 °F**                                                   | **Barrels** |
|---------------------------------------------------------------------|-------------|
| Your figure                                                         | 60,841      |
| Add: ULSD left in the dock line, discharged but not in a tank       | +1,158      |
| Add: half the transmix cut (Article 7.5)                            | +71         |
| Less: B100 in the B10 and B20 tickets, which came from T-31         | -191        |
| Less: ticket 418379, truck 118, loaded and then pumped back to T-23 | -170        |
| Add: tank shell temperature correction, with rounding               | +9          |
| **Our outturn**                                                     | **61,718**  |

The dock line held 1,152 barrels of your own CBOB when the job began and ULSD when it ended. That is most of why your CBOB looked over and your ULSD short. Your 97,326 for CBOB counts those barrels as cargo and also rests on the T-12 opening gauge. It could not have led to the bill of lading in any case: 914 over is 0.95 percent, outside the limit.

##### Ronald, your figures

We agree your arrival quantities, 96,230 and 61,897. They are not the outturn. They leave out what remained on board, and for CBOB they leave out the experience factor that Article 7.6 requires. The barge reported dry at 11:34, but the survey at 12:05, which the mate signed, found liquid in four tanks. You are right that the ULSD is invoiced at bill of lading, but on the shore outturn, not on arrival ullages. The diesel that seemed to be missing ashore was mostly in the dock line.

##### What limits these findings

- The T-12 opening gauge cannot be taken again, so there is no shore outturn for CBOB. The shore tanks can only place it between about 95,555 and 96,272 barrels. Our figure lies in that range.

- The terminal log says the dock line was left full. It records no pressure check at the end, and we worked the contents from the pipe size and length. If the line was more than about 60 barrels short, the ULSD would fall outside the limit and be invoiced at outturn. The barge figure of 61,710 supports a full line.

- The experience factors come from the barge owner's voyage record. We have not seen the reports behind it.

Every step is in the enclosed workbook, with formulas. Article 7.8 makes our finding binding except for fraud or plain error. If either of you sees an error, please write to me and copy the other.

Sincerely,

Yolanda Williams  
Operations Manager, Sparkman Channel Gaugers, Inc.

Enclosure: CT-185_26-14_outturn_calculations.xlsx
