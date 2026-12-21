# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ETB-S-2604\_Rev0\_calculations.xlsx

[Open the file](output/ETB-S-2604_Rev0_calculations.xlsx) · Excel workbook, 147 KB

**Sheet: Summary**

| ETB-S-2604 Rev 0: calculations |   |   |   |   |   |
|---|---|---|---|---|---|
| Job 26-0318, Tiber Street Lighting &amp; Signal, units 51 to 53. Halstead E620 / Redfern TL40i / Kinsley eWP |   |   |   |   |   |
| Type only in the blue-on-cream cells: Weights (Donna), 12 V loads, Inputs and Duty test. This page updates itself. |   |   |   |   |   |
| Check | Result | Limit | Margin | Pass? | Where it comes from |
| GVWR, lb | 25950 | 26001 | 51 | OK | Item 1, no CDL |
| Loaded weight, lb | 22937 | 24950 | 2013 | OK | Weights. Limit is GVWR less 1,000 lb |
| Front axle, loaded, lb | 8454.96 | 9500 | 1045.04 | OK | Weights. Limit is rating less 5% |
| Rear axle, loaded, lb | 14482 | 16625 | 2142.96 | OK | Weights. Limit is rating less 5% |
| Front axle, empty, for boom stability, lb | 8000.24 | 6000 | 2000.24 | OK | Redfern minimum |
| Rear axle, empty, for boom stability, lb | 11876.8 | 9500 | 2376.76 | OK | Redfern minimum |
| Frame strength, in-lb per rail | 1524000 | 1100000 | 424000 | OK | Redfern minimum |
| Shifts covered on one charge, end of warranty | 0.9792 | 0.95 | 0.0292 | OK | Energy. Item 3 |
| AC charge from 15% to full, h | 10.6488 | 13 | 2.3512 | OK | Charging. Item 8 |
| Turning radius, ft | 25.5 | 27 | 1.5 | OK | Halstead 2. Item 6 |
| Length, boom stowed, in. | 296 | 300 | 4 | OK | Dimensions. Item 7 |
| Height, boom stowed, unladen, in. | 137 | 138 | 1 | OK | Dimensions. Item 7 |
| Axle torque to pull away on 20%, lb-ft | 6691.24 | 11200 | 4508.76 | OK | Grade &amp; speed. Item 4. 30 s rating |
| Power at 55 mph, hp | 119.408 | 160 | 40.5921 | OK | Grade &amp; speed. Item 4 |
| PTO flow at 2,500 psi, gpm | 8.5 | 6 | 2.5 | OK | Hydraulics &amp; HV |
| PTO flow at 2,000 psi, tools, gpm | 9 | 5 | 4 | OK | Hydraulics &amp; HV |
| PTO largest current, A | 36 | 60 | 24 | OK | Hydraulics &amp; HV |
| Power unit noise at 25 ft, dBA | 47.5836 | 65 | 17.4164 | OK | Hydraulics &amp; HV. Item 9 |
| 12 V load, everything on, A | 136.515 | 160 | 23.4847 | OK | 12 V loads, inverter at full output |
| Codes work together | WB159 BP3 |   |   | OK | Battery allowed on wheelbase; FA12 and RA19 need TR11; body fits |
| Overall |   |   |   | ALL OK |   |
| Figures quoted in the spec | Value | Unit |   | Spec | Meaning |
| Usable battery, new / end of warranty | 170 / 136 | kWh |   | 5.1 |   |
| Working shifts covered | 282 of 288 |   |   | 5.2 | Shop moves left out, storm callouts counted as misses |
| Battery health where item 3 is no longer met | 0.6808 |   |   | 5.2 | Warranty stops at 80% |
| Wall power on 208 V | 16.64 | kW |   | 5.3 |   |
| Charge time at constant rate | 9.6488 | h |   | 5.3 | Plus 1 h allowance in the check above |
| Average PTO-on time, working shifts | 2.7483 | h |   | 1.2 |   |
| Grade at continuous torque | 0.1645 |   |   | 4.4 | Above this, 30 s rating |
| Climb in 30 s on 20% | 683.785 | ft |   | 4.4 | Estimate |
| Duty test limit, dash points | 0.3872 |   |   | T13 |   |
| Gain in 2 h on AC, dash points | 0.1762 |   |   | T14 | At 208 V |
| If a figure here changes, change the spec to match and raise the revision. |   |   |   |   |   |

**Sheet: Inputs**

| Inputs: selections, customer limits and assumptions |   |   |   |
|---|---|---|---|
| Blue on cream = type here. Everything else in the workbook is a formula or maker's data. |   |   |   |
| A. Chassis and PTO selections (Halstead order codes) |   |   |   |
| Item | Value | Unit | Source or reason |
| Wheelbase | WB159 | code | Only wheelbase that meets 27 ft turning and puts the axle under the body wheel opening. See Options |
| Battery | BP3 | code | Largest pack allowed on WB159; BP2 does not cover the log. See Options |
| Front axle | FA10 | code | See Weights |
| Rear axle | RA17 | code | See Weights |
| Tires | TR25 | code | TR11 adds 2 in. of height and uses up the height limit. See Dimensions |
| 12 V body supply | EL2 | code | Body load is over the 60 A of EL1. See 12 V loads |
| On-board AC charger | CHA | code | Needed for J1772 yard charging. Type NONE to remove |
| Body HV connection | HV1 | code | Needed for the electric PTO. Type NONE to remove |
| Electric PTO | eWP-12 | model | eWP-7 gives 5.0 gpm at 2,500 psi; the boom needs 6.0. See Hydraulics &amp; HV |
| B. Customer and house limits |   |   |   |
| Item | Value | Unit | Source or reason |
| GVWR must stay under | 26001 | lb | FR-26-03 item 1 |
| Share of working shifts to cover | 0.95 |   | FR-26-03 item 3 |
| Dash charge on return, minimum | 0.15 |   | FR-26-03 item 3 |
| Battery health at end of warranty | 0.8 |   | Halstead section 4: 8 years or 175,000 miles, to 80% of usable when new |
| Grade | 0.2 |   | FR-26-03 item 4 |
| Highway speed | 55 | mph | FR-26-03 item 4 |
| Curb-to-curb turning radius, maximum | 27 | ft | FR-26-03 item 6 |
| Overall length, maximum | 300 | in. | FR-26-03 item 7: 25 ft 0 in. stalls |
| Overall height, maximum | 138 | in. | FR-26-03 item 7: 11 ft 6 in. |
| Charging window | 13 | h | FR-26-03 item 8: in by 06:00, out from 19:00 |
| Yard supply voltage | 208 | V | FR-26-03 item 8: 208 V three-phase, one J1772 box across two phases |
| Wall box current | 80 | A | FR-26-03 item 8 |
| Noise at 25 ft, boom moving, maximum | 65 | dBA | FR-26-03 item 9 |
| Margin under each axle rating, minimum | 0.05 |   | House load rule 1 |
| Margin under GVWR, minimum | 1000 | lb | House load rule 1 |
| C. Assumptions (not in the maker's data or customer sheet) |   |   |   |
| Item | Value | Unit | Source or reason |
| DC-to-DC converter efficiency, HV bus to 12 V | 0.9 |   | Assumed. Halstead gives the 12 V supply but not its efficiency |
| Beacons: share of key-on time outside PTO time | 1 |   | Assumed worst case. Take-off says beacons also run while driving in a work zone |
| Charging allowance: pack warming, taper, cab pre-heat | 1 | h | Assumed. Added to the constant-rate time |
| Isolator thickness, frame to subframe, maximum | 1 | in. | Assumed limit, set in spec 8.7. Maker's height stack does not include it |
| Rolling resistance on grade and at speed | 0.01 |   | Assumed, truck tires on city asphalt |
| Drag area, CdA | 65 | sq ft | Assumed, Cd 0.8 on about 80 sq ft with boom stowed |
| Motor shaft to wheel efficiency | 0.9 |   | Assumed; applied to the 240/160 hp ratings |
| Branch circuit factor for continuous load | 1.25 |   | NEC Article 625: charging is a continuous load |
| Duty test tolerance over calculated energy | 0.1 |   | Assumed, for test T13 |

**Sheet: Weights**

| Axle loads, per truck |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Donna: type new weights and CGs in the blue cells. CG in the take-off is from back of cab; the sheet adds the 75 in. to the front axle. |   |   |   |   |   |   |
| Item | Weight, lb | CG aft of back of cab, in. | CG aft of front axle, in. | Front, lb | Rear, lb | Source |
| Cab and chassis, less packs | 9030 |   |   | 5330 | 3700 | Halstead 3, by wheelbase code |
| Chassis options: axles, tires, CHA, HV1, 12 V supply | 147 |   |   | 92 | 55 | Halstead 3, 6 and 7, by code |
| Battery packs | 3210 | 5 | 80 | 1594.91 | 1615.09 | Halstead 4, by battery code |
| Line body with tailshelf and rear bumper | 2950 | 72 | 147 | 222.642 | 2727.36 | Donna, line 2: raised-bottom version, quote drawing A |
| Subframe with isolator and shear plates | 620 | 69 | 144 | 58.4906 | 561.509 | Donna, line 3: weighed, unit 44 |
| Aerial device with oil | 3420 | 53 | 128 | 666.793 | 2753.21 | Redfern; pedestal 18 in. aft of back of cab, CG 35 in. behind it |
| Electric PTO | 310 | 45 | 120 | 76.0377 | 233.962 | Kinsley weight; Donna, line 5 position |
| Installed sundries | 190 | 118 | 193 | -40.6289 | 230.629 | Donna, line 6: arrow board, cone rack, reel, chocks, flaps, inverter, wiring |
| Complete truck, empty | 19877 |   |   | 8000.24 | 11876.8 | Compare with the scale ticket (test T2) |
| Crew, 2 at 250 lb with PPE | 500 | -35 | 40 | 374.214 | 125.786 | Donna, line 7: house allowance |
| Tools and material | 2400 | 75 | 150 | 135.849 | 2264.15 | FR-26-03 item 5; Donna, line 8 position |
| Work-zone kit: cones, signs, stands | 160 | 139 | 214 | -55.3459 | 215.346 | Donna, line 9: weighed, unit 42 |
| Total, loaded | 22937 |   |   | 8454.96 | 14482 |   |
| Rating (lowest of axle, suspension and tires) | 25950 |   |   | 10000 | 17500 | House load rule 2 |
| Margin, lb | 3013 |   |   | 1545.04 | 3017.96 | GVWR: 1,000 lb minimum (house rule 1) |
| Margin, share of rating | 0.1161 |   |   | 0.1545 | 0.1725 | Axles: 5% minimum (house rule 1) |
| Share of loaded weight on each axle |   |   |   | 0.3686 | 0.6314 |   |
| Pedestal centerline aft of back of cab, in. | 18 |   |   |   |   | Donna, line 4; spec 7.1 |
| Body, aerial, crew and load: weight, lb | 10550 |   |   |   |   | Everything above the chassis and packs; used by Options |
| Same items: moment about front axle, in-lb | 1448800 |   |   |   |   | Used by Options |
| Scale tickets (test T2): type the weights of each finished truck, empty |   |   |   |   |   |   |
| Unit | Front, lb | Rear, lb | Total, lb | Front vs calc. | Rear vs calc. | Result |
| TSL-51 |   |   |   |   |   | Not weighed yet |
| TSL-52 |   |   |   |   |   | Not weighed yet |
| TSL-53 |   |   |   |   |   | Not weighed yet |

**Sheet: Options**

| Wheelbase and battery choices |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every combination the Halstead book allows, with the axles, tires and PTO on the Inputs sheet. |   |   |   |   |   |   |   |   |   |   |   |   |
| Wheelbase | Battery | Turning radius, ft | CA, in. | Loaded, lb | Front, lb | Rear, lb | Front margin | Rear margin | Shifts covered, warranty end | Dash on 1-in-20 night | AC charge 15-100%, h | Rejected for |
| WB141 | BP2 | 23 | 66 | 21767 | 6855.83 | 14911.2 | 0.3144 | 0.1479 | 0.5799 | -0.0327 | 7.4136 | axle not under wheel opening; range; |
| WB159 | BP2 | 25.5 | 84 | 21867 | 8165.58 | 13701.4 | 0.1834 | 0.2171 | 0.5799 | -0.0351 | 7.4136 | range; |
| WB159 | BP3 | 25.5 | 84 | 22937 | 8454.96 | 14482 | 0.1545 | 0.1725 | 0.9792 | 0.2948 | 10.6488 |   |
| WB177 | BP2 | 28 | 102 | 21967 | 9217.08 | 12749.9 | 0.0783 | 0.2714 | 0.5729 | -0.0375 | 7.4136 | turning radius; axle not under wheel opening; range; |
| WB177 | BP3 | 28 | 102 | 23037 | 9585.84 | 13451.2 | 0.0414 | 0.2314 | 0.9792 | 0.2932 | 10.6488 | turning radius; axle not under wheel opening; axle margin; |
| WB177 | BP4 | 28 | 102 | 24107 | 9736.97 | 14370 | 0.0263 | 0.1789 | 1 | 0.4579 | 13.8839 | turning radius; axle not under wheel opening; charging time; axle margin; |
| WB195 | BP2 | 30.5 | 120 | 22067 | 10081.8 | 11985.2 | -0.0082 | 0.3151 | 0.5694 | -0.0399 | 7.4136 | turning radius; axle not under wheel opening; range; axle margin; |
| WB195 | BP3 | 30.5 | 120 | 23137 | 10515.3 | 12621.7 | -0.0515 | 0.2788 | 0.9792 | 0.2916 | 10.6488 | turning radius; axle not under wheel opening; axle margin; |
| WB195 | BP4 | 30.5 | 120 | 24207 | 10751.3 | 13455.7 | -0.0751 | 0.2311 | 1 | 0.4567 | 13.8839 | turning radius; axle not under wheel opening; charging time; axle margin; |
| Green row = meets every limit. |   |   |   |   |   |   |   |   |   |   |   |   |
| CA that puts the rear axle under the 11 ft body's wheel opening, in. |   |   |   |   |   |   | 84 | 3 in. gap + 30 in. bay + 30 in. front compartment + half of 42 in. |   |   |   |   |

**Sheet: Energy**

| Energy for a night's work, against the log |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| End of warranty = battery at 80% of usable when new. All shifts at full load and at the coldest reading of the night. |   |   |   |   |   |   |
| A. Rates used |   |   |   |   |   |   |
| Item | Value | Unit |   |   |   |   |
| Usable energy when new | 170 | kWh |   |   |   |   |
| Usable energy at end of warranty | 136 | kWh |   |   |   |   |
| Driving at loaded weight, interpolated | 1.4171 | kWh/mile |   |   |   |   |
| Electric PTO, average over PTO-on time | 2.4 | kW |   |   |   |   |
| 12 V body loads while PTO is on | 0.9491 | kW |   |   |   |   |
| 12 V beacons at other key-on time | 0.184 | kW |   |   |   |   |
| B. Coverage of the log |   |   |   |   |   |   |
|   | Working shifts | Regular | Storm callouts |   |   |   |
| Shifts (shop moves left out) | 288 | 282 | 6 |   |   |   |
| Covered with 15% left, end of warranty | 282 | 282 | 0 |   |   |   |
| Share covered, end of warranty | 0.9792 | 1 | 0 |   |   |   |
| Share covered, new battery | 1 | 1 | 1 |   |   |   |
| Shifts that must pass to make the customer's share | 274 |   |   |   |   |   |
| Usable energy that just covers that many shifts, kWh | 115.744 |   |   |   |   |   |
| Same, as battery health (share of new) | 0.6808 | Below this health the truck no longer meets item 3. Warranty covers it to 80%. |   |   |   |   |
| C. Typical and worst nights |   |   |   |   |   |   |
| Regular shifts unless noted | Miles | PTO on, h | Energy used, kWh | Dash on return, new | Dash on return, warranty end | Basis |
| Median night | 33.9 | 2.4 | 73.4759 | 0.5572 | 0.4465 | Night with the middle dash reading |
| 1-in-20 hard night | 45.1 | 2.4 | 92.7377 | 0.4359 | 0.2948 | 5th percentile of dash reading, nearest night |
| Hardest regular night | 47.6 | 3 | 101.578 | 0.3643 | 0.2054 | Lowest dash reading, no callout |
| Hardest storm callout | 62.4 | 4 | 128.752 | 0.1994 | -0.0007 | Lowest dash reading of all |
| Energy short of 15% on that callout, warranty end, kWh |   |   | 19.3947 |   |   | Make-up needed at a fast charger |
| D. What if |   |   |   |   |   |   |
| Case, all at end of warranty unless noted | Shifts covered | Share covered | Meets item 3? |   |   |   |
| Base case (same as B) | 282 | 0.9792 | Yes |   |   |   |
| The 15% is read as 15% of the new battery, not the aged one | 282 | 0.9792 | Yes |   |   |   |
| Cab heat stays on from yard out to yard in, breaks included | 282 | 0.9792 | Yes |   |   |   |
| Every night at 10 F | 279 | 0.9688 | Yes |   |   |   |
| Driving uses 10% more than the Halstead figure | 282 | 0.9792 | Yes |   |   |   |
| Truck at full GVWR on every mile | 282 | 0.9792 | Yes |   |   |   |
| All four of the above, less GVWR: new-battery 15%, heat on breaks, 10 F, driving +10% | 213 | 0.7396 | NO |   |   |   |
| E. Dash reading on return, end of warranty |   |   |   |   |   |   |
| Dash reading | Regular | Storm callouts |   |   |   |   |
| Below 0% | 0 | 1 |   |   |   |   |
| 0 to 15% | 0 | 5 |   |   |   |   |
| 15 to 25% | 2 | 0 |   |   |   |   |
| 25 to 35% | 44 | 0 |   |   |   |   |
| 35 to 45% | 98 | 0 |   |   |   |   |
| 45 to 55% | 105 | 0 |   |   |   |   |
| 55 to 65% | 33 | 0 |   |   |   |   |
| 65% and up | 0 | 0 |   |   |   |   |

(1 chart on this sheet)

**Sheet: Shift log**

| Energy for each logged shift |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to N are the customer's telematics log, unchanged. Columns O on are calculated for the electric truck, loaded to the Weights total on every mile. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Unit | Yard out | Yard in | Odo start | Odo end | Miles | Key-on, h | Idle, h | PTO on, h | PTO uses | Coldest, F | Fuel, gal | Note | Counts? (1 = working shift) | Storm? |
| 2025-11-03 | TSL-42 | 20:35 | 04:52 | 58910 | 58938.3 | 28.3 | 7.7 | 6.2 | 2.9 | 14 | 36 | 9.8 |   | 1 | 0 |
| 2025-11-03 | TSL-43 | 20:49 | 04:57 | 64077 | 64113.1 | 36.1 | 7 | 5.1 | 2.8 | 15 | 36 | 10 |   | 1 | 0 |
| 2025-11-03 | TSL-44 | 20:36 | 05:10 | 49655 | 49692.1 | 37.1 | 8 | 5.9 | 3.3 | 13 | 36 | 11 |   | 1 | 0 |
| 2025-11-04 | TSL-41 | 20:41 | 04:36 | 61284 | 61311 | 27 | 6.9 | 5.5 | 2.6 | 13 | 35 | 9 |   | 1 | 0 |
| 2025-11-04 | TSL-42 | 20:43 | 04:33 | 58938.3 | 58967.2 | 28.9 | 6.6 | 5.2 | 2.2 | 10 | 35 | 8.9 |   | 1 | 0 |
| 2025-11-04 | TSL-43 | 20:25 | 04:45 | 64113.1 | 64141.5 | 28.4 | 7 | 5.5 | 2.6 | 10 | 35 | 9.2 |   | 1 | 0 |
| 2025-11-04 | TSL-44 | 20:51 | 05:04 | 49692.1 | 49714.8 | 22.7 | 7.4 | 6.1 | 2.4 | 10 | 35 | 8.7 |   | 1 | 0 |
| 2025-11-05 | TSL-41 | 20:41 | 04:45 | 61311 | 61337 | 26 | 7 | 5.6 | 2.8 | 11 | 33 | 9 |   | 1 | 0 |
| 2025-11-05 | TSL-42 | 20:45 | 05:06 | 58967.2 | 58997.7 | 30.5 | 7.5 | 5.9 | 2.3 | 9 | 33 | 9.6 |   | 1 | 0 |
| 2025-11-05 | TSL-43 | 20:46 | 05:34 | 64141.5 | 64177.8 | 36.3 | 8 | 6.1 | 3.1 | 13 | 33 | 10.9 |   | 1 | 0 |
| 2025-11-05 | TSL-44 | 20:40 | 05:08 | 49714.8 | 49758.4 | 43.6 | 7.9 | 5.8 | 3.2 | 16 | 33 | 11.8 |   | 1 | 0 |
| 2025-11-06 | TSL-41 | 20:24 | 04:13 | 61337 | 61367 | 30 | 6.9 | 5.4 | 2.5 | 13 | 37 | 9.3 |   | 1 | 0 |
| 2025-11-06 | TSL-42 | 20:31 | 05:23 | 58997.7 | 59028.5 | 30.8 | 8 | 6.5 | 2 | 10 | 37 | 10 |   | 1 | 0 |
| 2025-11-06 | TSL-43 | 20:24 | 05:28 | 64177.8 | 64202.7 | 24.9 | 8.4 | 7.1 | 3.1 | 13 | 37 | 10.1 |   | 1 | 0 |
| 2025-11-06 | TSL-44 | 20:27 | 04:58 | 49758.4 | 49797.1 | 38.7 | 7.7 | 5.5 | 2.8 | 13 | 37 | 10.7 |   | 1 | 0 |
| 2025-11-07 | TSL-41 | 20:24 | 04:12 | 61367 | 61393.8 | 26.8 | 7.1 | 5.8 | 1.8 | 8 | 33 | 8.8 |   | 1 | 0 |
| 2025-11-07 | TSL-42 | 20:50 | 05:39 | 59028.5 | 59056.5 | 28 | 7.8 | 6 | 2 | 9 | 33 | 9.2 |   | 1 | 0 |
| 2025-11-07 | TSL-43 | 20:36 | 05:20 | 64202.7 | 64231 | 28.3 | 8.1 | 6.6 | 2.4 | 12 | 33 | 9.9 |   | 1 | 0 |
| 2025-11-07 | TSL-44 | 20:30 | 05:02 | 49797.1 | 49814 | 16.9 | 7.9 | 6.9 | 3.4 | 15 | 33 | 8.9 |   | 1 | 0 |
| 2025-11-10 | TSL-41 | 20:48 | 04:18 | 61393.8 | 61420.7 | 26.9 | 6.3 | 4.9 | 3.3 | 17 | 40 | 8.8 |   | 1 | 0 |
| 2025-11-10 | TSL-42 | 20:41 | 04:26 | 59056.5 | 59091 | 34.5 | 7 | 5.1 | 2.9 | 15 | 40 | 9.8 |   | 1 | 0 |
| 2025-11-10 | TSL-43 | 20:20 | 04:53 | 64231 | 64267.2 | 36.2 | 7.4 | 5.5 | 2 | 8 | 40 | 10 |   | 1 | 0 |
| 2025-11-10 | TSL-44 | 20:40 | 05:19 | 49814 | 49849.3 | 35.3 | 7.4 | 5.5 | 2.2 | 10 | 40 | 10 |   | 1 | 0 |
| 2025-11-12 | TSL-41 | 20:35 | 05:26 | 61420.7 | 61446.7 | 26 | 7.7 | 6.2 | 2.4 | 12 | 34 | 9.3 |   | 1 | 0 |
| 2025-11-12 | TSL-42 | 20:41 | 05:04 | 59091 | 59121.8 | 30.8 | 7.1 | 5.5 | 2.2 | 11 | 34 | 9.3 |   | 1 | 0 |
| 2025-11-12 | TSL-43 | 20:41 | 04:26 | 64267.2 | 64300.8 | 33.6 | 7.1 | 5.2 | 3.2 | 16 | 34 | 9.9 |   | 1 | 0 |
| 2025-11-12 | TSL-44 | 20:27 | 04:42 | 49849.3 | 49876.3 | 27 | 7.5 | 6.2 | 2.4 | 10 | 34 | 9.4 |   | 1 | 0 |
| 2025-11-13 | TSL-41 | 20:22 | 04:50 | 61446.7 | 61478.9 | 32.2 | 7.5 | 5.7 | 2.9 | 14 | 36 | 10 |   | 1 | 0 |
| 2025-11-13 | TSL-42 | 20:43 | 05:20 | 59121.8 | 59163.2 | 41.4 | 7.9 | 5.7 | 2.2 | 10 | 36 | 11 |   | 1 | 0 |
| 2025-11-13 | TSL-43 | 20:32 | 04:50 | 64300.8 | 64329.7 | 28.9 | 7.4 | 6 | 3.3 | 16 | 36 | 9.9 |   | 1 | 0 |
| 2025-11-13 | TSL-44 | 20:22 | 05:08 | 49876.3 | 49908.9 | 32.6 | 7.6 | 5.7 | 2.2 | 11 | 36 | 9.7 |   | 1 | 0 |
| 2025-11-14 | TSL-41 | 20:28 | 05:06 | 61478.9 | 61516.1 | 37.2 | 7.4 | 5.7 | 2.9 | 12 | 42 | 10.7 |   | 1 | 0 |
| 2025-11-14 | TSL-42 | 20:35 | 05:10 | 59163.2 | 59209.9 | 46.7 | 7.9 | 5.1 | 1.8 | 7 | 42 | 11.1 |   | 1 | 0 |
| 2025-11-14 | TSL-43 | 20:38 | 04:52 | 64329.7 | 64358.7 | 29 | 7.6 | 6 | 3.1 | 16 | 42 | 9.8 |   | 1 | 0 |
| 2025-11-14 | TSL-44 | 20:46 | 05:00 | 49908.9 | 49938.2 | 29.3 | 7.5 | 6 | 2.8 | 14 | 42 | 9.7 |   | 1 | 0 |
| 2025-11-17 | TSL-41 | 20:41 | 05:07 | 61516.1 | 61540.4 | 24.3 | 7.3 | 6 | 2.4 | 11 | 32 | 8.9 |   | 1 | 0 |
| 2025-11-17 | TSL-42 | 20:49 | 05:20 | 59209.9 | 59242.5 | 32.6 | 7.8 | 5.9 | 3.2 | 16 | 32 | 10.3 |   | 1 | 0 |
| 2025-11-17 | TSL-43 | 14:10 | 14:40 | 64358.7 | 64362 | 3.3 | 0.4 | 0.2 | 0 | 0 | 41 | 0.5 | to shop | 0 | 0 |
| 2025-11-17 | TSL-44 | 20:41 | 04:57 | 49938.2 | 49971 | 32.8 | 7.3 | 5.5 | 2.9 | 13 | 32 | 9.9 |   | 1 | 0 |
| 2025-11-18 | TSL-41 | 20:24 | 04:56 | 61540.4 | 61574 | 33.6 | 7.8 | 6 | 1.8 | 9 | 32 | 10 |   | 1 | 0 |
| 2025-11-18 | TSL-42 | 20:50 | 05:32 | 59242.5 | 59285 | 42.5 | 8.1 | 5.5 | 3.2 | 15 | 32 | 11.4 |   | 1 | 0 |
| 2025-11-18 | TSL-44 | 20:22 | 04:50 | 49971 | 50004.9 | 33.9 | 7.3 | 5.6 | 2.4 | 11 | 32 | 9.9 |   | 1 | 0 |
| 2025-11-19 | TSL-41 | 20:50 | 05:13 | 61574 | 61599.6 | 25.6 | 7.3 | 6 | 2.8 | 12 | 33 | 9.2 |   | 1 | 0 |
| 2025-11-19 | TSL-42 | 20:34 | 04:32 | 59285 | 59312.6 | 27.6 | 6.7 | 5.4 | 2.5 | 12 | 33 | 8.9 |   | 1 | 0 |
| 2025-11-19 | TSL-44 | 20:21 | 04:41 | 50004.9 | 50030.2 | 25.3 | 7.6 | 6.2 | 2.3 | 11 | 33 | 9.1 |   | 1 | 0 |
| 2025-11-20 | TSL-41 | 20:21 | 04:50 | 61599.6 | 61623.5 | 23.9 | 7.5 | 6.3 | 3.1 | 14 | 30 | 9.3 |   | 1 | 0 |
| 2025-11-20 | TSL-42 | 20:24 | 04:16 | 59312.6 | 59343.8 | 31.2 | 7.1 | 5.2 | 2.8 | 11 | 30 | 9.4 |   | 1 | 0 |
| 2025-11-20 | TSL-44 | 20:29 | 05:10 | 50030.2 | 50063.5 | 33.3 | 7.8 | 5.9 | 2.6 | 10 | 30 | 10.2 |   | 1 | 0 |
| 2025-11-21 | TSL-41 | 20:23 | 05:15 | 61623.5 | 61659.5 | 36 | 8.2 | 6.3 | 2.5 | 9 | 29 | 10.8 |   | 1 | 0 |
| 2025-11-21 | TSL-42 | 20:37 | 04:47 | 59343.8 | 59367.5 | 23.7 | 6.9 | 5.7 | 3.6 | 16 | 29 | 9.1 |   | 1 | 0 |
| 2025-11-21 | TSL-43 | 13:30 | 13:55 | 64362 | 64365.2 | 3.2 | 0.4 | 0.2 | 0 | 0 | 38 | 0.5 | from shop | 0 | 0 |
| 2025-11-21 | TSL-43 | 20:18 | 04:52 | 64365.2 | 64403.2 | 38 | 7.9 | 5.8 | 2.9 | 11 | 29 | 10.9 |   | 1 | 0 |
| 2025-11-21 | TSL-44 | 20:22 | 04:01 | 50063.5 | 50090.5 | 27 | 6.5 | 5 | 2.2 | 11 | 29 | 8.4 |   | 1 | 0 |
| 2025-11-24 | TSL-41 | 20:38 | 05:05 | 61659.5 | 61688.9 | 29.4 | 7.5 | 5.9 | 2.2 | 8 | 37 | 9.4 |   | 1 | 0 |
| 2025-11-24 | TSL-42 | 20:32 | 05:34 | 59367.5 | 59398.2 | 30.7 | 8.4 | 6.5 | 1.7 | 8 | 37 | 9.9 |   | 1 | 0 |
| 2025-11-24 | TSL-44 | 20:42 | 04:44 | 50090.5 | 50109.4 | 18.9 | 7.1 | 6.2 | 2.2 | 10 | 37 | 8.2 |   | 1 | 0 |
| 2025-11-25 | TSL-41 | 20:23 | 05:17 | 61688.9 | 61713.7 | 24.8 | 8.1 | 6.8 | 3.3 | 16 | 42 | 9.9 |   | 1 | 0 |

… (237 more rows and more columns in the original file)

**Sheet: Charging**

| Charging |   |   |   |
|---|---|---|---|
| Item | Value | Unit | How |
| AC, at the yard |   |   |   |
| Current used (lower of wall box and truck charger) | 80 | A | Halstead 6: 80 A maximum |
| Power from the wall | 16.64 | kW | At 240 V this would be 19.2 kW |
| Power into the battery | 14.976 | kW | 90% wall to battery |
| Energy to fill from 15%, new battery | 144.5 | kWh | New battery is the longest charge |
| Time at constant rate | 9.6488 | h |   |
| Allowance for warming, taper and pre-heat | 1 | h | Inputs, section C |
| Planned charging time | 10.6488 | h |   |
| Window | 13 | h | 06:00 to 19:00 |
| Spare | 2.3512 | h |   |
| Finish time if plugged in at 06:00 | 16:38 |   |   |
| Same from an empty battery (after a storm callout) | 12.3515 | h | Still inside the window if 13.0 or less |
| Same from 15% if the yard voltage sags 5% | 11.1566 | h |   |
| Gain in 2 hours, dash points | 0.1762 |   | For test T14. In proportion to line voltage |
| Yard circuit for each wall box | 100 | A | Customer's electrician to confirm |
| Yard load with three trucks charging | 49.92 | kW | One box across each pair of phases balances it |
| DC, away from the yard |   |   |   |
| 10 to 80%, new battery | 75 | min | Halstead 4 |
| Average power into the battery | 95.2 | kW |   |
| Make-up stop on the hardest storm callout, end of warranty | 12.2235 | min | Charging time only; allow about 15 to 20 min at the station |

**Sheet: Hydraulics &amp; HV**

| Hydraulics, electric PTO and high voltage |   |   |   |   |
|---|---|---|---|---|
| Hydraulic demand | Boom circuit | Tool circuit |   | Source |
| Flow, gpm | 6 | 5 |   | Redfern. Boom circuit is idle while tools run, so they do not add |
| Pressure, psi | 2500 | 2000 |   | Redfern |
| Hydraulic power, kW | 6.526 | 4.3506 |   | gpm x psi / 1714 = hp |
| Electrical input at full flow, kW | 8.3666 | 5.5777 |   | 78% overall, Kinsley |
| Unit | eWP-7 | eWP-12 | Needed | Check |
| Continuous flow at 2,500 psi, gpm | 5 | 8.5 | 6 | Rated flow must be at least the boom circuit |
| Continuous flow at 2,000 psi, gpm | 6.2 | 9 | 5 | Rated flow must be at least the tool circuit |
| Continuous electrical input, kW | 7 | 12 | 8.3666 | Rated input must be at least the demand |
| Largest current at 500 VDC, A | 20 | 36 | 60 | Must not be over the HV1 circuit |
| Fuse at source, A | 40 | 60 | 60 | HV1 has one 60 A fused circuit |
| Meets every line? | NO | Yes |   |   |
| Selected unit | Value | Unit |   | How |
| Continuous flow at 2,500 psi | 8.5 | gpm |   | Flow is set down to 6.0 boom / 5.0 tool |
| Continuous flow at 2,000 psi | 9 | gpm |   |   |
| Input used at full boom flow, share of rating | 0.6972 |   |   |   |
| Current at full boom flow, 500 VDC | 16.7332 | A |   |   |
| Largest current | 36 | A |   | Against the 60 A HV1 fuse |
| HV cable | 6 | AWG min. |   | Kinsley minimum; sized for the 60 A fuse (Halstead 8) |
| Isolation, whole HV1 circuit to chassis, minimum | 375 | kilohm |   | 500 ohm per volt at 750 VDC. Unit alone: over 1 megohm when new |
| Sound at 3 ft | 66 | dBA |   | Kinsley |
| Sound at 25 ft, power unit only | 47.5836 | dBA |   | Open-air spreading, no credit for the compartment. Boom and valves add to it; test T16 decides |
| PTO-on hours a year, 250 nights | 687.066 | h |   | Demand hours will be well under this; Kinsley warranty is 3 years or 3,000 demand hours |

**Sheet: 12 V loads**

| 12 V body loads |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Donna's list. On-time is the share of PTO-on time each load runs. |   |   |   |   |   |   |
| Load | Qty | Amps each | Amps total | On-time | Average amps | Remarks |
| Amber LED beacons, 2 cab roof, 2 rear | 4 | 3 | 12 | 1 | 12 | Also on while driving in a work zone |
| LED arrow board, 48 in., 15 lamp | 1 | 9 | 9 | 1 | 9 |   |
| LED scene floods, 2 each side | 4 | 6 | 24 | 0.7 | 16.8 |   |
| Compartment strip lights | 1 | 8 | 8 | 0.5 | 4 | Door switched |
| Platform task light and USB outlet | 1 | 3 | 3 | 0.7 | 2.1 | Isolated battery type, charged from the cab |
| Inverter, 120 V, for battery tool chargers | 1 | 30 | 30 | 0.6 | 18 | 1,000 W unit, held to about 400 W by the charger shelf |
| Total |   |   | 86 |   | 61.9 |   |
| Check |   |   | Value | Limit | Result | How |
| Everything on at once, A |   |   | 86 | 160 | OK | Connected load against the selected supply |
| Same with the inverter at its full 1,000 W, A |   |   | 136.515 | 160 | OK | In case someone plugs in more than the charger shelf. Inverter at 90%, assumed |
| Emergency lowering pump alone, A |   |   | 150 | 160 | OK | Run from the second AGM battery. Body loads shed in this state |
| Battery draw while PTO is on, kW |   |   | 0.9491 |   |   | Average amps x 13.8 V, through the DC-to-DC converter |
| Battery draw at other key-on time, kW |   |   | 0.184 |   |   | Beacons only |

**Sheet: Grade &amp; speed**

| Grade, traction and highway speed |   |   |   |
|---|---|---|---|
| Item | Value | Unit | How |
| Grade, at full load |   |   |   |
| Pull needed on the grade | 4723.23 | lb | Weight along the slope plus rolling resistance |
| Axle torque needed | 6691.24 | lb-ft | At the loaded tire radius |
| Peak axle torque, 30 s | 11200 | lb-ft | Halstead 1 |
| Peak over needed | 1.6738 | x | Pulls away if over 1 |
| Continuous axle torque | 5600 | lb-ft | Halstead 1 |
| Steepest grade at continuous torque | 0.1645 |   | Approximate. Above this grade the truck runs on its 30 s peak rating |
| Top speed on the grade at peak power | 17.1493 | mph |   |
| Distance climbed in 30 s from a stop | 683.785 | ft | Even acceleration to that speed, then steady. Estimate only |
| Acceleration from a stop on the grade | 4.4679 | ft/s2 |   |
| Torque needed at full GVWR, for information | 7570.21 | lb-ft | Still under peak |
| Tire grip needed, rear axle, no weight shift | 0.3326 |   | Fine on dry or wet pavement, not on ice |
| Highway |   |   |   |
| Road load at highway speed, level | 732.73 | lb | Rolling plus air drag |
| Power needed at the motor | 119.408 | hp | Must be under 160 hp continuous |
| Share of continuous power | 0.7463 |   |   |

**Sheet: Dimensions**

| Dimensions |   |   |   |
|---|---|---|---|
| Item | Value | Unit | How |
| Length, boom stowed |   |   |   |
| Front bumper to front axle | 37 | in. | Halstead 2 |
| Front axle to pedestal | 93 | in. | 75 + 18 |
| Pedestal to rear of platform | 166 | in. | Redfern |
| Overall length | 296 | in. | Body and tailshelf end 39 in. ahead of the platform |
| Spare in a 25 ft stall | 4 | in. |   |
| Height, boom stowed, unladen |   |   |   |
| Top of frame | 38 | in. | Halstead 2, 3 |
| Isolator, at its maximum | 1 | in. | Inputs, section C |
| Subframe | 4 | in. | Donna, line 3; Redfern minimum |
| Stowed boom above subframe | 94 | in. | Redfern |
| Overall height, worst case | 137 | in. | Suspension settles under the body, so the real truck is lower |
| Spare under the limit | 1 | in. |   |
| Positions, from the front axle |   |   |   |
| Body front | 78 | in. | 3 in. behind cab |
| Pedestal bay ends, front compartment starts | 108 | in. |   |
| Front compartment ends, wheel compartment starts | 138 | in. |   |
| Wheel compartment ends, rear compartment starts | 180 | in. | Wheelbase falls in the middle |
| Body rear, before tailshelf | 210 | in. |   |
| Tailshelf rear | 220 | in. |   |
| Battery zone starts | 30 | in. | Halstead 8 |
| Battery zone ends | 134 | in. | Front compartments and pedestal bay are inside it |
| Frame rear as delivered | 222 | in. | Cut back to suit body |

**Sheet: Duty test**

| Limit for the loaded duty test (T13) |   |   |   |
|---|---|---|---|
| A short version of a night's work on the first truck, with a new battery. |   |   |   |
| Item | Value | Unit | How |
| City miles, loaded | 30 | miles | Set for the test |
| Key-on time, driving and boom work | 5 | h | Set for the test |
| PTO-on time, boom cycling, all lights on | 2.5 | h | Set for the test |
| Coldest outside temperature allowed | 40 | F | First truck tests in early October |
| Driving | 42.5118 | kWh |   |
| Cab climate | 8.5 | kWh |   |
| Electric PTO | 6 | kWh |   |
| 12 V loads | 2.8328 | kWh |   |
| Calculated energy | 59.8446 | kWh |   |
| Calculated drop on the dash | 0.352 |   |   |
| Largest drop accepted | 0.3872 |   | Calculated plus tolerance |

… (1 more sheets in the original file: Maker data)

## ETB-S-2604\_Rev0\_electric\_bucket\_truck\_units51-53.docx

[Open the file](output/ETB-S-2604_Rev0_electric_bucket_truck_units51-53.docx) · Word document, 210 KB

**Eckington Truck Body & Equipment Co.**

Engineering Department, Washington, DC

**VEHICLE SPECIFICATION**

**Battery-electric 40 ft aerial bucket truck for street-light maintenance**

| **Item**           | **Detail**                                          |
|--------------------|-----------------------------------------------------|
| Specification no.  | ETB-S-2604                                          |
| Revision           | 0                                                   |
| Date               | 12 March 2026                                       |
| Job no.            | 26-0318                                             |
| Customer           | Tiber Street Lighting & Signal, LLC                 |
| Customer reference | FR-26-03, 4 March 2026                              |
| Quantity and units | 3 trucks, units 51 to 53                            |
| Chassis            | Halstead E620 4x2, battery-electric, 25,950 lb GVWR |
| Prepared by        | Deepa Ray                                           |
| Checked by         | To be named                                         |
| Approved by        | Terry Snyder, by signature in Section 14            |

| **Rev** | **Date**    | **Change**                 |
|---------|-------------|----------------------------|
| 0       | 12 Mar 2026 | Issued for customer review |

#### Assumptions and points to confirm

These are the points where the requirements sheet, the shift log or a maker’s data left a choice. Signing Section 14 accepts the assumptions marked Tiber, unless they are marked up first.

| **No.** | **Point**                                           | **What this specification assumes**                                                                                                                                                                                                                                                                                                                                                | **Who**                   |
|---------|-----------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------|
| A1      | Shifts counted                                      | The log holds 288 working shifts once the 6 shop moves are left out. The truck covers all 282 regular shifts. The 6 storm callouts are counted, as misses. With the battery at the end of its warranty, a callout as hard as last winter’s needs a truck swap or a fast-charge stop of about 20 minutes. The stop has to come before the dash reads 10%, when boom power cuts off. | Tiber                     |
| A2      | Battery age                                         | The last day of warranty (8 years or 175,000 miles) is taken as 80% of the new usable energy. The truck still covers 95% of shifts down to about 68%. Years 9 and 10 of the service life fall outside the battery warranty.                                                                                                                                                        | Tiber                     |
| A3      | Energy figures                                      | Maker’s planning figures, with every mile driven at full load, cab heat on all the time the truck is keyed on, and each night at its coldest reading. Not in any maker’s data, so assumed: 12 V converter 90% efficient, and beacons on whenever the truck is keyed on. If every night were as cold as 10 F, the truck would still cover 97% of shifts.                            | Tiber                     |
| A4      | Yard charging                                       | Each wall box delivers its full 80 A at 208 V (16.6 kW) on its own 100 A circuit, and all three can run at once (50 kW). Each cable reaches the left front fender of a parked truck. One hour is added to the calculated time for pack warming and slow charging near full.                                                                                                        | Tiber and its electrician |
| A5      | Quiet at the curb                                   | “Nothing running” means no engine, PTO or hydraulic pump. The pump stops about 4 seconds after the boom control is let go. The chassis maker’s battery cooling fans and brake compressor may still cut in briefly.                                                                                                                                                                 | Tiber                     |
| A6      | Long steep grades                                   | A 20% grade uses the drive’s 30-second peak rating. That is enough to stop, hold, pull away and climb an estimated 600 ft or more from a standstill at full load. Continuous rating holds about 16%.                                                                                                                                                                               | Tiber                     |
| A7      | Differences from units 41 to 44 that crews will see | The battery packs sit under the front of the body. So: both front compartments stop at top of frame and lose their bottom 14 in.; the steps to the pedestal bay fold up; and the wheel chocks move to the tailshelf. The electric PTO takes the streetside front compartment, so its four shelves move to curbside rear, under the new charger shelf.                              | Tiber                     |
| A8      | Front body mounts                                   | Halstead’s book puts spring-loaded mounts ahead of the battery zone, but that zone starts under the cab and the subframe starts behind it. The front mounts and the pedestal ties to the frame therefore fall inside the zone. Halstead’s written agreement is needed before the frame is drilled (8.7).                                                                           | Eckington                 |
| A9      | PTO fit and settings                                | The take-off puts the PTO in a 30 in. wide compartment but gives no inside depth. Body drawing A must show the unit fits with its cooling clearance (6.7). Kinsley must also confirm how the two flows in 6.1 are set, as its data sheet does not say.                                                                                                                             | Eckington                 |
| A10     | Cab equipment                                       | Halstead’s book lists no order codes for the items in 4.7. The dealer must confirm each in writing with the order.                                                                                                                                                                                                                                                                 | Eckington and dealer      |
| A11     | Delivery dates                                      | The dates in 13.7 are the ones Tiber asked for. They depend on chassis arrival, and the dealer’s lead time is not yet confirmed.                                                                                                                                                                                                                                                   | Eckington                 |

#### 1. Scope

**1.1** This specification covers the chassis, body, aerial device and equipment for three battery-electric bucket trucks used for street-light maintenance in the District of Columbia.

**1.2** Service is five nights a week, two-person crew, 8 to 9 hour shifts, 8 to 17 stops a shift, stop-and-go city streets with grades to 20%, year round, parked outside, on salted streets in winter. Last winter’s shifts averaged 32 miles and 2.7 hours with the PTO switched on, with lows to 11 F.

**1.3** "Shall" marks a requirement. Where documents disagree, the order is: federal regulation, this specification, the aerial and chassis manufacturers’ data, shop drawings.

**1.4** The shop shall not substitute parts or change dimensions without a written change from Engineering.

**1.5** Positions given "from the front axle" are in inches, positive to the rear. Streetside is the driver’s side.

#### 2. Standards

The completed truck shall meet the edition in force on the date of manufacture.

| **Standard**                                                  | **Applies to**                                                                                          |
|---------------------------------------------------------------|---------------------------------------------------------------------------------------------------------|
| 49 CFR 567 and 568                                            | Final-stage certification and incomplete vehicle document                                               |
| 49 CFR 571: FMVSS 108, 111, 120, 121, 124, 207, 208, 210, 302 | Lighting, mirrors, tires and rims, air brakes, accelerator control, seats, belts, interior flammability |
| FMVSS 305a, as applied by the chassis maker                   | Electric powertrain integrity and shock protection. Body work shall not alter it                        |
| 49 CFR 393                                                    | Parts and accessories for safe operation, including rear-end protection                                 |
| 40 CFR 1037, where required                                   | Vehicle emissions certification, by chassis maker                                                       |
| ANSI/SAIA A92.2                                               | Aerial device, installation, stability and dielectric tests                                             |
| 29 CFR 1910.67 and 1910.269                                   | Vehicle-mounted platforms and work near energized lines                                                 |
| SAE J1128, J560, J1292                                        | Low-tension cable, connectors and harness practice                                                      |
| SAE J1654, J1673                                              | High-voltage cable and high-voltage harness assembly                                                    |
| SAE J1772                                                     | AC and DC (CCS1) charging connectors                                                                    |
| SAE J2910                                                     | Electrical safety design and test for electric trucks                                                   |
| NFPA 70E                                                      | Safe work practice on high-voltage equipment                                                            |
| AWS D1.1 and D1.3                                             | Structural and sheet steel welds                                                                        |
| MUTCD Part 6                                                  | Arrow board and work-zone conspicuity                                                                   |

#### 3. Vehicle summary

| **Characteristic**                    | **Requirement**                                                                                                         |
|---------------------------------------|-------------------------------------------------------------------------------------------------------------------------|
| GVWR                                  | 25,950 lb (non-CDL)                                                                                                     |
| Wheelbase / CA                        | 159 in. / 84 in.                                                                                                        |
| Turning radius, curb to curb          | 27 ft maximum (chassis 25.5 ft)                                                                                         |
| Overall length, boom stowed           | 25 ft 0 in. maximum                                                                                                     |
| Overall height, boom stowed, any load | 11 ft 6 in. maximum                                                                                                     |
| Battery                               | 189 kWh gross, 170 kWh usable when new                                                                                  |
| Range                                 | At least 95% of the logged working shifts on one charge, returning with 15% or more, to the end of the battery warranty |
| Charging                              | J1772 AC, 80 A at 208 V, 15% to full within 13 hours; CCS1 DC to 120 kW                                                 |
| Aerial device                         | 40 ft platform height, insulated, Category C                                                                            |
| Boom power                            | Electric PTO, runs only while the boom or tools are in use                                                              |
| Crew                                  | 2 in cab, 1 in platform                                                                                                 |
| Tools and material                    | 2,400 lb, plus 160 lb work-zone kit                                                                                     |
| Grade                                 | Start, stop and hold loaded on 20%, up or down                                                                          |
| Road speed                            | 55 mph loaded on the level; governed at 65 mph                                                                          |
| Noise at 25 ft                        | 65 dBA maximum with the boom moving                                                                                     |
| Service life                          | 10 years, 90,000 miles                                                                                                  |

#### 4. Chassis

**4.1** Halstead E620 conventional day cab, 4x2, battery-electric with rear e-axle, 112 in. BBC, 34 in. frame. Three chassis, all identical.

**4.2** Chassis shall be ordered to these codes:

| **Group**          | **Order code** | **Description**                                                   |
|--------------------|----------------|-------------------------------------------------------------------|
| Wheelbase          | WB159          | 159 in., 84 in. CA, 63 in. AF                                     |
| Battery            | BP3            | 189 kWh gross, 170 kWh usable, LFP                                |
| Front axle         | FA10           | 10,000 lb                                                         |
| Rear axle          | RA17           | 17,500 lb e-axle suspension                                       |
| Tires              | TR25           | 255/70R22.5 LR H, 120 psi                                         |
| 12 V body supply   | EL2            | 160 A continuous, with second AGM battery                         |
| AC charger         | CHA            | On-board charger with J1772 inlet, 80 A                           |
| DC charging        | CHD            | CCS1 inlet, left front fender, to 120 kW. Always fitted           |
| Body HV connection | HV1            | 60 A fused junction box, right rail behind cab, with jobsite mode |
| Paint              | W1             | White                                                             |

**4.3** Frame: 10.25 x 3.5 x 0.31 in., 120 ksi, RBM 1,524,000 in-lb per rail.

**4.4** Drive: single rear e-axle, 2-speed, 240 hp peak and 160 hp continuous; 11,200 lb-ft peak (30 seconds) and 5,600 lb-ft continuous at the wheels. The loaded truck needs 6,700 lb-ft to pull away on 20%, and about 120 hp to hold 55 mph on the level.

**4.5** Brakes: air disc, ABS on all wheels, electronic stability control, electric compressor, automatic park brake. Regenerative braking with 3 driver-selected levels, blended with the air brakes, stop lamps lit above 0.13 g.

**4.6** Cab: driver air seat and one passenger bucket seat with belts. The cab and pack shall be warmed from the wall by the departure timer; no block heater is fitted.

**4.7** The chassis shall also have: vinyl trim, washable floor, air conditioning, heated mirrors, backup camera with 7 in. screen, AM/FM with Bluetooth, air dryer, front tow hooks, steer rib front tires and traction rear tires. These have no order code. The dealer shall confirm each in writing with the order. No trailer plug is required.

**4.8** Frame holes shall be drilled in the web only, and only where the chassis frame drawing shows open space. No holes in the flanges. No welding or torch cutting on the frame rails at any point. The after-frame shall be saw cut behind the rear axle to suit the body.

#### 5. Battery, charging and high voltage

**5.1** Battery: LFP packs, liquid cooled and heated, 170 kWh usable when new and 136 kWh at the warranty limit of 80%. The dash reads charge as a percentage of usable energy.

**5.2** The truck shall complete at least 95% of the working shifts in the customer’s log for units 41 to 44 (November 2025 to February 2026) without plugging in, and return with at least 15% on the dash, with the battery at 80% of its new usable energy. This is shown by calculation and by test T13. The calculation covers 282 of 288 shifts, 97.9%:

| **Night from the log** | **Miles** | **PTO on, h** | **Energy, kWh** | **Dash on return, new** | **Dash on return, end of warranty** |
|------------------------|-----------|---------------|-----------------|-------------------------|-------------------------------------|
| Middle regular night   | 33.9      | 2.4           | 73              | 56%                     | 45%                                 |
| 1-in-20 hard night     | 45.1      | 2.4           | 93              | 44%                     | 29%                                 |
| Hardest regular night  | 47.6      | 3.0           | 102             | 36%                     | 21%                                 |
| Hardest storm callout  | 62.4      | 4.0           | 129             | 20%                     | 0%                                  |

**5.3** Energy basis, per truck at 22,937 lb: driving 1.417 kWh per mile; electric PTO 2.4 kW average while switched on; 12 V body loads 0.95 kW while the PTO is switched on and 0.18 kW at other times; cab heat 3.8 kW at 10 F falling to 1.7 kW at 40 F. Energy available falls to 94% at 20 F and 90% at 10 F.

**5.4** AC charging: J1772 inlet at left front fender, 80 A, single phase from two legs of the yard’s 208 V three-phase service, 16.6 kW from the wall and 15.0 kW into the battery. A truck returning with 15% shall be full within 13 hours. Calculated time is 9.6 hours, plus 1 hour allowed for pack warming and slow charging near full.

**5.5** DC charging: CCS1 inlet beside the J1772 inlet, up to 120 kW, 10 to 80% in 75 minutes on a new battery. The truck shall not shift out of park with either connector latched.

**5.6** Jobsite mode shall keep cab climate, HV1 and the 12 V body supply live with the key removed, the park brake set and the selector in park. HV1 shall drop out if the park brake is released, the high-voltage interlock loop (HVIL) opens, an isolation fault is found, or charge falls to 10%.

**5.7** Battery zone: 30 to 134 in. from the front axle, out to 46 in. each side of centerline. Nothing on the body shall hang below top of frame in this zone, and each pack shall be removable from the side.

**5.8** HV cable from HV1 to the PTO shall be one run, orange, 2-conductor, shielded, 6 AWG minimum, rated for the 60 A fuse, 20 ft maximum, with no splices. It shall run inside the frame or in orange conduit, clipped at 18 in. maximum, and kept 4 in. clear of moving parts and 2 in. clear of brake lines and 12 V harness.

**5.9** HV connectors shall be touch-safe (IP2X) and wired in series on the HVIL loop. The HV1 circuit with the PTO connected shall hold at least 375 kilohms to chassis at 750 VDC (500 ohms per volt). The PTO case shall be bonded to the frame at under 0.1 ohm.

**5.10** The manual service disconnect (left rail, behind cab), the first-responder cut loop (under hood) and their labels shall not be covered or moved. Both shall be reachable with the body doors closed and the steps folded or down.

**5.11** Before any welding on the body with the chassis under it, the shop shall open the manual service disconnect, wait 10 minutes, verify zero energy, unplug the 12 V batteries and the body connector, and ground the welder within 24 in. of the weld. Only HV-trained staff shall open the disconnect or work on orange cable.

**5.12** The truck shall not be towed with its drive wheels on the ground. Pressure washing at the packs shall not exceed 1,200 psi or come closer than 24 in.

#### 6. Electric PTO and hydraulics

**6.1** Kinsley eWP-12 electric power unit: motor, inverter and gear pump, 12 kW continuous, fed from HV1. It shall be set to deliver 6.0 gpm at 2,500 psi to the boom, rotation and winch circuit, and 5.0 gpm at 2,000 psi to the platform tool circuit. The two circuits do not run together.

**6.2** The pump shall start on the aerial device’s 12 V demand signal and stop when the signal drops, 4 seconds after the control is released. It shall not run while the boom and tools are idle.

**6.3** PTO switch in cab with indicator light, fault light and hour meter reading demand hours. The pump shall run only with all of these present: park brake set, selector in park, HV1 permit, PTO switch on, and aerial demand signal. It shall stop if any one is lost.

**6.4** Relief valve set at 2,750 psi. 10 micron return filter with gauge, 100 mesh suction strainer, shut-off valve at reservoir.

**6.5** Pressure hose SAE 100R2, return hose SAE 100R1, clamped every 18 in. and sleeved where they cross the frame. Non-conductive hose above the chassis insert.

**6.6** Hydraulic oil ISO 22, low-temperature grade, good to -20 F. Reservoir 22 gal, in pedestal. Below 20 F the pump runs at half flow for up to 60 seconds while the oil warms.

**6.7** The PTO shall mount in the streetside front vertical compartment, centered 45 in. behind the cab, with a louvered door, cooling air of 500 cfm, and 6 in. clear at the grille. The unit is 26 x 16 x 18 in. The compartment shall be sealed from its neighbors and shielded from wheel spray, with service access through its own door.

**6.8** Hydraulic tool outlet at platform, 5.0 gpm at 2,000 psi, quick couplers with caps.

**6.9** Emergency lowering: 12 V DC pump, 150 A, with controls at platform and ground, run from the second AGM battery. It shall work with the high voltage off.

#### 7. Aerial device

**7.1** Redfern TL40i, pedestal mount, centerline 18 in. behind the cab (93 in. from the front axle), boom stowed to the rear over the body.

**7.2** Platform height 40 ft, working height 45 ft, side reach 29 ft 6 in. One-person fiberglass platform, 24 x 30 x 42 in., 400 lb with 46 kV liner and cover. Jib with 500 lb winch. No outriggers.

**7.3** Insulated to ANSI/SAIA A92.2 Category C, 46 kV and below, with 12 in. chassis insert. No wiring shall cross the insulated sections; the platform task light and USB outlet shall be self-contained battery units, charged from the cab.

**7.4** Controls: full-pressure single-stick at platform, override at pedestal. Continuous rotation.

**7.5** Pedestal shall be bolted to the subframe with Grade 8 hardware, torqued and paint-marked, and tied to both frame rails (see 8.7).

**7.6** Boom-not-stowed light and alarm in cab. No boom power unless the park brake is set. Boom rest with strap at rear of body.

**7.7** White booms, black pedestal.

#### 8. Body and subframe

**8.1** Line body, 132 in. long x 94 in. wide, 14 ga galvanneal shell, 12 ga treadplate floor. Front of body 3 in. behind cab.

**8.2** 30 in. clear pedestal bay at front. Two steps and grab handles each side for access to the bay. The steps are in the battery zone, so they shall fold and latch at or above top of frame for travel, and unbolt for pack removal. They shall not block the manual service disconnect.

**8.3** Compartments each side: one 30 in. front vertical, one 42 in. horizontal over the wheels, one 30 in. rear vertical. Front verticals stop flush with top of frame. Rear verticals drop 18 in. below it.

**8.4** Compartments shall be fitted as follows:

| **Compartment** | **Streetside**                          | **Curbside**                                                     |
|-----------------|-----------------------------------------|------------------------------------------------------------------|
| Front vertical  | Electric PTO, louvered door. No storage | Hooks for harness and lanyards, 8                                |
| Horizontal      | Open storage                            | Divided bins for photocells and lamps                            |
| Rear vertical   | Wire-reel bar for three 12 in. reels    | Charger shelf with inverter at top; adjustable shelves, 4, below |

**8.5** Doors: double panel, stainless hinges, keyed-alike slam latches, gas props on horizontal doors, automotive bulb seals. Drains in every compartment.

**8.6** Luminaire rack in the load bay for six fixtures, padded, with straps. Arm rack on streetside top for two 8 ft arms.

**8.7** Subframe: 4 in. tube, full length, on a hardwood or polymer isolator no more than 1 in. thick. Bolted shear plates aft of 134 in. from the front axle; spring-loaded mounts at the front end; Grade 8 flange bolts through the web only. No U-bolts. Front mounts and pedestal ties shall be placed where the chassis frame drawing shows open web, and clear of the packs. Engineering shall have Halstead’s written agreement to their position before any frame hole is drilled. Galvanized or zinc primed.

**8.8** Tailshelf 10 in. deep full width, treadplate, cone rack for 12 cones on curbside. Rear bumper with slip-resistant step, underside no more than 30 in. above ground with the truck empty. Mud flaps behind the rear tires.

**8.9** Wheel chocks, 2, in holder on streetside of tailshelf. Triangle kit and 10 lb ABC extinguisher in cab or curbside front compartment. First-aid kit.

**8.10** Grounding reel, 50 ft of 1/0 copper with clamp, at rear curbside, bonded to frame and subframe.

#### 9. Electrical and lighting

**9.1** FMVSS 108 lamps, LED, sealed, in grommets. Harness in loom, soldered or heat-shrink crimp joints, 18 in. maximum clip spacing, grommets at every panel.

**9.2** Amber beacons, LED: two on cab roof bar, two at rear corners, switched from cab.

**9.3** Scene floods: two each side, LED, switched from cab and from rear.

**9.4** Arrow board: 48 in., 15 lamp, LED, folding mount at rear of pedestal bay, controls in cab. It shall fold below the height of the stowed boom.

**9.5** Strip lights in each compartment, door switched.

**9.6** Inverter: 1,000 W, 120 V, with two GFCI outlets at the battery tool charger shelf, curbside rear vertical. Chargers on the shelf shall draw no more than 400 W together.

**9.7** Body loads shall run from the EL2 supply through a fused distribution panel with spare positions, at least 4. Connected load is 86 A with everything on, or 137 A with the inverter at full output, against 160 A. 12 V battery disconnect at battery box.

**9.8** Back-up alarm, 97 dBA, SAE J994 Type C.

#### 10. Paint, markings and decals

**10.1** Cab and body white. Body stripped, zinc primed, two coats polyurethane. Underside and wheel wells coated. HV cable, connectors and labels shall not be painted or coated.

**10.2** Two-tone chevrons, red and fluorescent yellow-green, 6 in. at 45 degrees, across rear. DOT-C2 tape along both sides.

**10.3** Customer logo on both doors and unit number on doors, hood and rear, from customer artwork. Minimum 3 in. numerals.

**10.4** Decals: overall height in cab, platform capacity, electrical hazard, "keep clear" at rear, lug torque, tire pressure.

**10.5** High-voltage decals: electric vehicle identification at front, rear and both sides; high-voltage warning on the PTO door; arrows to the manual service disconnect and cut loop; "do not tow on drive wheels"; pressure washing limit at the packs; and at the cab PTO switch and pedestal controls, "Boom power stops at 10% charge. Stow by 15%."

#### 11. Weights and dimensions

Calculated loads per truck. Positions are from the front axle, positive to the rear.

| **Item**                                 | **Weight, lb** | **CG, in.** | **Front, lb** | **Rear, lb** |
|------------------------------------------|----------------|-------------|---------------|--------------|
| Cab and chassis with options, less packs | 9,177          |             | 5,422         | 3,755        |
| Battery packs, BP3                       | 3,210          | 80          | 1,595         | 1,615        |
| Line body                                | 2,950          | 147         | 223           | 2,727        |
| Subframe                                 | 620            | 144         | 58            | 562          |
| Aerial device with oil                   | 3,420          | 128         | 667           | 2,753        |
| Electric PTO                             | 310            | 120         | 76            | 234          |
| Installed sundries                       | 190            | 193         | -41           | 231          |
| **Complete truck, empty**                | **19,877**     |             | **8,000**     | **11,877**   |
| Crew, 2                                  | 500            | 40          | 374           | 126          |
| Tools and material                       | 2,400          | 150         | 136           | 2,264        |
| Work-zone kit                            | 160            | 214         | -55           | 215          |
| **Total, loaded**                        | **22,937**     |             | **8,455**     | **14,482**   |
| Rating                                   | 25,950         |             | 10,000        | 17,500       |
| Margin                                   | 3,013 lb       |             | 15%           | 17%          |

**11.1** Overall length, boom stowed: front bumper to front axle 37 in., axle to pedestal 93 in., pedestal to rear of platform 166 in.; 296 in. (24 ft 8 in.).

**11.2** Overall height, boom stowed, unladen: top of frame 38 in., isolator 1 in. maximum, subframe 4 in., stowed boom 94 in.; 137 in. (11 ft 5 in.) maximum.

**11.3** Loaded, each axle shall be at least 5% under its rating and the truck at least 1,000 lb under GVWR. Empty, the front axle shall carry at least 6,000 lb and the rear at least 9,500 lb, the aerial maker’s minimum for use without outriggers.

**11.4** Each truck shall be weighed complete, front and rear axle, before certification. Weights shall be within 3% of the "complete truck, empty" line above.

(picture: Streetside view of the truck with lengths from the front axle: wheelbase 159, pedestal 93, body front 78, battery zone 30 to 134, overall length 296, maximum height 137 in.)

*Figure 1. Streetside layout, inches. Lengths are to scale; cab, boom and body heights are sketched.*

#### 12. Inspection and tests

Engineering or Quality shall witness the tests marked W. Records go in the vehicle file. The HV1-off part of T17 shall be passed before HV1 is first switched on.

| **No.** | **Test**                                | **Accept when**                                                                                                                                                                       | **Trucks** |
|---------|-----------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|
| T1      | Frame, subframe and weld inspection (W) | AWS D1.1 visual, all bolts torqued and marked, nothing below top of frame in the battery zone                                                                                         | All        |
| T2      | Axle weights                            | Within ratings and the margins in 11.3, and 3% of 8,000 lb front and 11,877 lb rear, empty                                                                                            | All        |
| T3      | Stability, A92.2 (W)                    | 1.5 x rated load level, 1.33 x on 5 degrees, no overturning                                                                                                                           | First      |
| T4      | Dielectric, A92.2 (W)                   | 69 kV AC, 1 minute, per aerial maker’s limits                                                                                                                                         | All        |
| T5      | Hydraulic system                        | 6.0 gpm at 2,500 psi and 5.0 gpm at 2,000 psi at platform outlet; no leaks, PTO fault or derate after 30 min at operating temperature                                                 | All        |
| T6      | PTO and boom interlocks                 | Every combination in 6.3 and 7.6; pump stops within 5 seconds of control release                                                                                                      | All        |
| T7      | Emergency lowering                      | Full stow from maximum side reach, high voltage off                                                                                                                                   | All        |
| T8      | Grade start and park brake (W)          | 20% grade, loaded to 22,937 lb: stop, hold on park brake, pull away, up and down                                                                                                      | First      |
| T9      | Road test                               | 25 miles including 55 mph, no warning lamps, leaks, pull or rattles                                                                                                                   | All        |
| T10     | Lights, alarm, arrow board, inverter    | All functions, FMVSS 108 layout check, all 12 V loads on together for 30 min with no low-voltage warning                                                                              | All        |
| T11     | Dimensions                              | Length, height and turning radius within Section 3                                                                                                                                    | First      |
| T12     | Water test                              | 10 min hose, compartments dry. PTO compartment: drains clear, no standing water                                                                                                       | All        |
| T13     | Duty test (W)                           | Loaded, 40 F or warmer: 30 city miles, 5 h keyed on, 2.5 h PTO on with boom cycling, cab climate and all lights on. Dash drops no more than 39 points (calculated 35)                 | First      |
| T14     | AC charging                             | First truck: 15% to full within 13 h at 80 A, 208 V. Others: dash gains at least 16 points in 2 h at 208 V, starting below 70%; pro rata for other voltages                           | All        |
| T15     | DC fast charging                        | Public CCS1 charger, starting below 60%: connects, charges 15 min, stops and releases with no fault                                                                                   | First      |
| T16     | Noise                                   | At 25 ft, each side and rear: 65 dBA or less with the boom moving; pump off with the boom still                                                                                       | First      |
| T17     | High-voltage safety (W)                 | With HV1 off: PTO circuit 375 kilohms or more to chassis at 750 VDC; bond under 0.1 ohm. With HV1 on: permit drops when each HVIL connector on the body is opened; no isolation fault | All        |

#### 13. Certification, documents, training and warranty

**13.1** Eckington is the final-stage manufacturer and shall fit the 49 CFR 567 label on completion, with GVWR and GAWR not above those of the chassis maker. The body shall be built within the limits of the incomplete vehicle document.

**13.2** With each truck: operator and parts manuals for chassis and aerial (aerial: two operator, one service), PTO manual, as-built wiring, high-voltage and hydraulic diagrams, weight slips, A92.2 test certificates, A92.2 responsibilities manual, high-voltage test record, chassis maker’s emergency response guide, keys (3).

**13.3** With the order: one set of service manuals and one copy of this specification, as built.

**13.4** Crew training: two 2-hour sessions at the customer’s yard, covering boom, jobsite mode, charging, range and cold-weather use, low-charge boom cut-off, emergency lowering, and what not to touch around high-voltage parts.

**13.5** Mechanic training: one 4-hour session for two mechanics, covering the manual service disconnect, lockout, zero-energy check, orange cable, PTO service, and limits on welding, towing and washing. One walk-round for DC Fire and EMS shall be offered, covering the cut loop, disconnect and pack location.

**13.6** Warranty: body and installation 2 years; chassis, battery, PTO and aerial by their makers, passed through. Battery 8 years or 175,000 miles, to 80% of usable energy when new. PTO 3 years or 3,000 demand hours. Body perforation from corrosion 5 years.

**13.7** Delivery to Okie Street yard: first truck by 16 October 2026, the other two by 13 November 2026. Washed, charged to at least 90%, and with pre-delivery inspection sheet signed.

#### 14. Acceptance

| **For**                        | **Name**     | **Signature** | **Date** |
|--------------------------------|--------------|---------------|----------|
| Eckington Engineering          | Terry Snyder |               |          |
| Eckington Quality              |              |               |          |
| Tiber Street Lighting & Signal | Omar Carroll |               |          |
