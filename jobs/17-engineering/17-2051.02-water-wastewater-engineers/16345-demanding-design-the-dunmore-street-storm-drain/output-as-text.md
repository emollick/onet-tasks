# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Dunmore\_storm\_drain\_calcs.xlsx

[Open the file](output/Dunmore_storm_drain_calcs.xlsx) · Excel workbook, 255 KB

**Sheet: Summary**

| Dunmore Street Storm Drain, Kellam Mills NC: design calculations |   |   |   |   |
|---|---|---|---|---|
| Result |   |   |   |   |
| The existing 36-inch can stay in service but cannot carry the finished system alone. A new 30-inch beside it, in the same easement, brings the outfall within the 2024 standards. |   |   |   |   |
| Key number | Value | Limit | Unit | Where it comes from |
| 10-year peak at the outfall | 51.3711 |   | cfs | Q10: peak over all durations |
| Existing 36-inch capacity | 40.6241 | 51.3711 | cfs | Outfall: alone it fails Std 4.1 |
| 36-inch + new 30-inch capacity | 65.6064 | 51.3711 | cfs | Outfall |
| 10-year HGL at the low point, design | 640.665 | 642 | ft | HGL10-A, HGL10-B |
| 10-year HGL at the low point, 36-inch alone | 642.477 | 642 | ft | Outfall: fails Std 5.1 |
| 100-year peak at the outfall | 62.8718 |   | cfs | Q100 |
| 100-year pond at the low point, design | 643.497 | 643.7 | ft | Major |
| 100-year HGL at the low point, 36-inch alone | 645.391 | 643.7 | ft | Outfall: above the 214 Dunmore floor (644.20) |
| Standards checks not met | 0 | 0 |   | Checks |
| Sheets |   |   |   |   |
| Inputs | Standards values, rainfall, pipe properties, area splits |   |   |   |
| Areas, Tc, InletQ | Runoff at each inlet for 5, 10, 25 and 100 years and 4.0 in/hr |   |   |   |
| Spread | Inlet interception, bypass, spread, low point, why inlets were added |   |   |   |
| Pipes | Geometry, capacity, velocity |   |   |   |
| Arrival, Q10, Q5, Q25, Q100 | Peak flow in each pipe over all trial durations |   |   |   |
| Tailwater | Creek stage at the outfall and its basis |   |   |   |
| HGL10-A, HGL10-B | 10-year HGL through every structure, both creek cases |   |   |   |
| HGL100-A, HGL100-B | Same for the major storm |   |   |   |
| Outfall | Existing 36-inch tested alone, and the options for what goes in |   |   |   |
| Major | 100-year ponding at the low point |   |   |   |
| Clearance | 1929 to NAVD 88 shift, utility crossings, cover |   |   |   |
| Schedules | Structures and pipes, matching the plans |   |   |   |
| Checks | Every standard, worst value |   |   |   |
| Judgment calls to review |   |   |   |   |
| 1. Peak flow is taken over all storm durations (HEC-22 partial area), not at the longest Tc. This decides the 36-inch question. See Outfall and Q10. |   |   |   |   |
| 2. Creek and local storm are paired by the HEC-22 joint-probability table for an area ratio near 100:1. With no such credit the 10-year HGL still passes, and the 100-year water stays below the 214 Dunmore floor but inside the 0.5 ft freeboard (Outfall, stress test). |   |   |   |   |
| 3. 1987 inverts are lowered 0.82 ft to NAVD 88. The shift is from six points found in both surveys. MH-12 is left out because its rim was raised. |   |   |   |   |
| 4. DA-5S, DA-6N and DA-6S are split at the added inlets by gutter frontage. There is no finer area mapping. The Spread sheet shows the split can move a long way before anything fails. |   |   |   |   |
| 5. At JB-3 the larger flow comes from Pruitt Lane and turns 81 degrees, so K = 1.0 is used rather than 0.5 for a straight run with lateral. |   |   |   |   |
| 6. The flankers at 17+95 are there because the gutter flattens near the low point and the spread passes 8 ft without them. They also give a second way in at a low point with no overland relief. |   |   |   |   |
| 7. E-1 could not be opened. Its invert (635.00) is from the 1987 sheet, converted. The headwall invert was surveyed at 633.85 and matches its converted record value exactly. |   |   |   |   |
| Blue on yellow = input. Black = formula. Green = key result. Elevations NAVD 88. |   |   |   |   |

**Sheet: Inputs**

| Inputs and constants |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Blue on yellow = typed input with its source. Black = formula. All elevations NAVD 88, ft. |   |   |   |   |   |   |   |   |
| A. Constants |   |   |   |   |   |   |   |   |
| Manning n, concrete pipe | 0.013 | Std 4.2 |   |   |   |   |   |   |
| Manning n, gutter | 0.016 | Std 3.2 |   |   |   |   |   |   |
| Gutter cross slope (ft/ft) | 0.02 | Std 3.2 |   |   |   |   |   |   |
| Depressed gutter width W (ft) | 2 | Std 3.3 |   |   |   |   |   |   |
| Local depression a (in) | 2 | Std 3.3 |   |   |   |   |   |   |
| Curb throat height above gutter line (ft) | 0.5 | Std 3.3 |   |   |   |   |   |   |
| Spread check intensity (in/hr) | 4 | Std 3.1 |   |   |   |   |   |   |
| Spread limit (ft) | 8 | Std 3.1 |   |   |   |   |   |   |
| 2-yr, 24-hr rainfall (in) | 3.12 | Std 2.3 |   |   |   |   |   |   |
| Minimum Tc (min) | 5 | Std 2.3 |   |   |   |   |   |   |
| Gravity (ft/s2) | 32.2 |   |   |   |   |   |   |   |
| Minimum cover (ft) | 2 | Std 4.5 |   |   |   |   |   |   |
| Minimum utility clearance (ft) | 1 | Std 7.1 |   |   |   |   |   |   |
| HGL freeboard to gutter, grate or lid (ft) | 1 | Std 5.1 |   |   |   |   |   |   |
| Exit loss coefficient | 1 | Std 5.2 |   |   |   |   |   |   |
| B. Runoff coefficients (Std Table 2-1) |   |   |   |   |   |   |   |   |
| Cover | C |   |   |   |   |   |   |   |
| Pavement, concrete | 0.95 |   |   |   |   |   |   |   |
| Roof | 0.95 |   |   |   |   |   |   |   |
| Compacted gravel | 0.6 |   |   |   |   |   |   |   |
| Lawn, grass, ballfield | 0.25 |   |   |   |   |   |   |   |
| Woods | 0.15 |   |   |   |   |   |   |   |
| C. Rainfall intensity, in/hr (Std Table 2-2, linear interpolation between durations) |   |   |   |   |   |   |   |   |
| Duration (min) | 2-yr | 5-yr | 10-yr | 25-yr | 50-yr | 100-yr |   |   |
| 5 | 5.62 | 6.5 | 7.19 | 7.92 | 8.42 | 8.87 |   |   |
| 10 | 4.5 | 5.21 | 5.75 | 6.31 | 6.71 | 7.04 |   |   |
| 15 | 3.77 | 4.39 | 4.85 | 5.33 | 5.66 | 5.93 |   |   |
| 30 | 2.61 | 3.12 | 3.51 | 3.95 | 4.26 | 4.54 |   |   |
| 60 | 1.63 | 2 | 2.29 | 2.63 | 2.89 | 3.13 |   |   |
| 120 | 0.95 | 1.17 | 1.35 | 1.57 | 1.74 | 1.91 |   |   |
| D. Concrete pipe properties |   |   |   |   |   |   |   |   |
| Size key | Rise (ft) | Span (ft) | Wall (in) | Area (sf) | Hyd. radius (ft) | Conveyance Kc = 1.486/n A R^2/3 | Outside height (ft) | Source |
| 15 RCP | 1.25 | 1.25 | 2.25 | 1.2272 | 0.3125 | 64.5979 | 1.625 | ASTM C76, Wall B |
| 18 RCP | 1.5 | 1.5 | 2.5 | 1.7671 | 0.375 | 105.043 | 1.9167 | ASTM C76, Wall B |
| 24 RCP | 2 | 2 | 3 | 3.1416 | 0.5 | 226.224 | 2.5 | ASTM C76, Wall B |
| 30 RCP | 2.5 | 2.5 | 3.5 | 4.9087 | 0.625 | 410.171 | 3.0833 | ASTM C76, Wall B |
| 36 RCP | 3 | 3 | 4 | 7.0686 | 0.75 | 666.984 | 3.6667 | ASTM C76, Wall B |
| 42 RCP | 3.5 | 3.5 | 4.5 | 9.6211 | 0.875 | 1006.1 | 4.25 | ASTM C76, Wall B |
| HE29x45 | 2.4167 | 3.75 | 4.5 | 7.4 | 0.736 | 689.539 | 3.1667 | ASTM C507; area and hyd. radius from the ACPA published table |
| HE34x53 | 2.8333 | 4.4167 | 5 | 10.2 | 0.875 | 1066.63 | 3.6667 | ASTM C507; area and hyd. radius from the ACPA published table |
| E. Part-full circular pipe, constant n (used for normal depth) |   |   |   |   |   |   |   |   |
| y/D | theta (rad) | A/Afull | R/Rfull | Q/Qfull |   |   |   |   |
| 0.05 | 0.9021 | 0.0187 | 0.1302 | 0.0048 |   |   |   |   |
| 0.1 | 1.287 | 0.052 | 0.2541 | 0.0209 |   |   |   |   |
| 0.15 | 1.5908 | 0.0941 | 0.3715 | 0.0486 |   |   |   |   |
| 0.2 | 1.8546 | 0.1424 | 0.4824 | 0.0876 |   |   |   |   |
| 0.25 | 2.0944 | 0.1955 | 0.5865 | 0.137 |   |   |   |   |
| 0.3 | 2.3186 | 0.2523 | 0.6838 | 0.1958 |   |   |   |   |
| 0.35 | 2.5322 | 0.3119 | 0.774 | 0.2629 |   |   |   |   |
| 0.4 | 2.7389 | 0.3735 | 0.8569 | 0.337 |   |   |   |   |
| 0.45 | 2.9413 | 0.4364 | 0.9323 | 0.4165 |   |   |   |   |
| 0.5 | 3.1416 | 0.5 | 1 | 0.5 |   |   |   |   |
| 0.55 | 3.3419 | 0.5636 | 1.0595 | 0.5857 |   |   |   |   |
| 0.6 | 3.5443 | 0.6265 | 1.1106 | 0.6718 |   |   |   |   |
| 0.65 | 3.751 | 0.6881 | 1.1526 | 0.7564 |   |   |   |   |
| 0.7 | 3.9646 | 0.7477 | 1.1849 | 0.8372 |   |   |   |   |
| 0.75 | 4.1888 | 0.8045 | 1.2067 | 0.9119 |   |   |   |   |

… (8 more rows in the original file)

**Sheet: Areas**

| Drainage areas and weighted runoff coefficients |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Land cover is from A. Burke's area take-off of 5/29/26 (existing = proposed). C from Std Table 2-1, no frequency factor. |   |   |   |   |   |   |   |   |   |   |
| DA-5S, DA-6N and DA-6S are split at the three added inlets by the shares on Inputs F. Total area is unchanged. |   |   |   |   |   |   |   |   |   |   |
| Area | Enters at | Pavement (ac) | Roof (ac) | Gravel (ac) | Lawn (ac) | Woods (ac) | Total (ac) | Weighted C | CA (ac) | Note |
| DA-1N | CB-1N | 0.22 | 0.14 | 0 | 0.24 | 0 | 0.6 | 0.67 | 0.402 |   |
| DA-1S | CB-1S | 0.24 | 0.1 | 0 | 0.25 | 0 | 0.59 | 0.6534 | 0.3855 |   |
| DA-2N | CB-2N | 0.22 | 0.1 | 0 | 0.22 | 0 | 0.54 | 0.6648 | 0.359 |   |
| DA-2S | CB-2S | 0.27 | 0.12 | 0 | 0.21 | 0 | 0.6 | 0.705 | 0.423 |   |
| DA-7E | CB-7E | 0.17 | 0.07 | 0 | 0.3 | 0 | 0.54 | 0.5611 | 0.303 |   |
| DA-7W | CB-7W | 0.16 | 0.07 | 0 | 0.27 | 0 | 0.5 | 0.572 | 0.286 |   |
| DA-8 | DI-8 | 0.46 | 0 | 0.22 | 8.05 | 5.6 | 14.33 | 0.2388 | 3.4215 | Kellam Park: woods, ballfields |
| DA-4N | CB-4N | 0.15 | 0.06 | 0 | 0.25 | 0 | 0.46 | 0.5696 | 0.262 |   |
| DA-4S | CB-4S | 0.17 | 0.08 | 0 | 0.23 | 0 | 0.48 | 0.6146 | 0.295 |   |
| DA-C | JB-C | 0.62 | 0.19 | 0 | 0.26 | 0 | 1.07 | 0.7799 | 0.8345 | Church, piped |
| DA-5AS | CB-5AS | 0.0835 | 0.0371 | 0 | 0.0618 | 0 | 0.1824 | 0.7127 | 0.13 | Split of DA-5S at added inlet |
| DA-9E | CB-9E | 0.13 | 0.07 | 0 | 0.19 | 0 | 0.39 | 0.609 | 0.2375 |   |
| DA-9W | CB-9W | 0.12 | 0.06 | 0 | 0.15 | 0 | 0.33 | 0.6318 | 0.2085 |   |
| DA-M | JB-M | 1.42 | 1.06 | 0.18 | 0.14 | 0 | 2.8 | 0.8925 | 2.499 | Mill shops, piped |
| DA-5N | CB-5N | 0.15 | 0.08 | 0 | 0.22 | 0 | 0.45 | 0.6078 | 0.2735 |   |
| DA-5S | CB-5S | 0.1865 | 0.0829 | 0 | 0.1382 | 0 | 0.4076 | 0.7127 | 0.2905 | Split of DA-5S at added inlet |
| DA-6AN | CB-6AN | 0.0871 | 0.0305 | 0 | 0.0915 | 0 | 0.209 | 0.6438 | 0.1346 | Split of DA-6N at added inlet |
| DA-6AS | CB-6AS | 0.0915 | 0.0435 | 0 | 0.0958 | 0 | 0.2308 | 0.6594 | 0.1522 | Split of DA-6S at added inlet |
| DA-6N | CB-6N | 0.1129 | 0.0395 | 0 | 0.1185 | 0 | 0.271 | 0.6438 | 0.1744 | Split of DA-6N at added inlet |
| DA-6S | CB-6S | 0.1185 | 0.0565 | 0 | 0.1242 | 0 | 0.2992 | 0.6594 | 0.1973 | Split of DA-6S at added inlet |
| DA-10N | CB-10N | 0.13 | 0.06 | 0 | 0.26 | 0 | 0.45 | 0.5456 | 0.2455 |   |
| DA-10S | CB-10S | 0.15 | 0.07 | 0 | 0.28 | 0 | 0.5 | 0.558 | 0.279 |   |
| TOTAL |   | 5.46 | 2.62 | 0.4 | 12.15 | 5.6 | 26.23 | 0.4496 | 11.7935 | Burke total 26.23 ac |

**Sheet: Tc**

| Time of concentration |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sheet flow: Tt = 0.007 (nL)^0.8 / (P2^0.5 S^0.4) hr (TR-55). Shallow: V = 16.1345 S^0.5 unpaved, 20.3282 S^0.5 paved. Third segment velocities from A. Burke. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Split areas keep the parent Tc (slightly conservative for the flankers). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Area | Sheet L (ft) | n | S (%) | Sheet time (min) | Shallow L (ft) | S (%) | Surface | V (ft/s) | Shallow time (min) | 3rd seg. L (ft) | 3rd segment | V (ft/s) | 3rd time (min) | Sum (min) | Tc used (min) |
| DA-1N | 60 | 0.24 | 2.5 | 8.7839 | 45 | 3 | unpaved | 2.7946 | 0.2684 | 150 | curb &amp; gutter | 3.9 | 0.641 | 9.6933 | 9.6933 |
| DA-1S | 50 | 0.24 | 3 | 7.0578 | 40 | 3 | unpaved | 2.7946 | 0.2386 | 150 | curb &amp; gutter | 3.9 | 0.641 | 7.9374 | 7.9374 |
| DA-2N | 60 | 0.24 | 2.5 | 8.7839 | 55 | 2.5 | unpaved | 2.5511 | 0.3593 | 215 | curb &amp; gutter | 3.3 | 1.0859 | 10.2291 | 10.2291 |
| DA-2S | 45 | 0.24 | 2.5 | 6.9781 | 60 | 2.5 | paved | 3.2142 | 0.3111 | 215 | curb &amp; gutter | 3.3 | 1.0859 | 8.375 | 8.375 |
| DA-7E | 60 | 0.24 | 2.5 | 8.7839 | 40 | 2.5 | unpaved | 2.5511 | 0.2613 | 260 | curb &amp; gutter | 3.2 | 1.3542 | 10.3994 | 10.3994 |
| DA-7W | 60 | 0.24 | 2.5 | 8.7839 | 45 | 2.5 | unpaved | 2.5511 | 0.294 | 260 | curb &amp; gutter | 3.2 | 1.3542 | 10.432 | 10.432 |
| DA-8 | 100 | 0.4 | 2 | 21.7474 | 720 | 1.5 | unpaved | 1.9761 | 6.0727 | 540 | grass swale | 2.2 | 4.0909 | 31.911 | 31.911 |
| DA-4N | 55 | 0.24 | 2 | 8.9582 | 40 | 2 | unpaved | 2.2818 | 0.2922 | 130 | curb &amp; gutter | 2.4 | 0.9028 | 10.1531 | 10.1531 |
| DA-4S | 60 | 0.24 | 2 | 9.604 | 35 | 2 | unpaved | 2.2818 | 0.2557 | 175 | curb &amp; gutter | 2.4 | 1.2153 | 11.0749 | 11.0749 |
| DA-C | 70 | 0.24 | 2 | 10.8644 | 180 | 2 | paved | 2.8748 | 1.0435 | 120 | on-site pipe | 4 | 0.5 | 12.408 | 12.408 |
| DA-5AS | 40 | 0.24 | 2 | 6.9435 | 70 | 2 | paved | 2.8748 | 0.4058 | 105 | curb &amp; gutter | 2.4 | 0.7292 | 8.0785 | 8.0785 |
| DA-9E | 50 | 0.24 | 2 | 8.3005 | 40 | 2 | unpaved | 2.2818 | 0.2922 | 180 | curb &amp; gutter | 3.2 | 0.9375 | 9.5302 | 9.5302 |
| DA-9W | 50 | 0.24 | 2 | 8.3005 | 35 | 2 | unpaved | 2.2818 | 0.2557 | 180 | curb &amp; gutter | 3.2 | 0.9375 | 9.4937 | 9.4937 |
| DA-M | 90 | 0.011 | 1.2 | 1.3836 | 310 | 1.2 | paved | 2.2268 | 2.3202 | 240 | on-site pipe | 4.5 | 0.8889 | 4.5927 | 5 |
| DA-5N | 50 | 0.24 | 2 | 8.3005 | 45 | 2 | unpaved | 2.2818 | 0.3287 | 110 | curb &amp; gutter | 2.4 | 0.7639 | 9.3931 | 9.3931 |
| DA-5S | 40 | 0.24 | 2 | 6.9435 | 70 | 2 | paved | 2.8748 | 0.4058 | 105 | curb &amp; gutter | 2.4 | 0.7292 | 8.0785 | 8.0785 |
| DA-6AN | 55 | 0.24 | 2 | 8.9582 | 40 | 2 | unpaved | 2.2818 | 0.2922 | 190 | curb &amp; gutter | 2 | 1.5833 | 10.8337 | 10.8337 |
| DA-6AS | 60 | 0.24 | 1.5 | 10.7752 | 40 | 2 | unpaved | 2.2818 | 0.2922 | 190 | curb &amp; gutter | 2 | 1.5833 | 12.6507 | 12.6507 |
| DA-6N | 55 | 0.24 | 2 | 8.9582 | 40 | 2 | unpaved | 2.2818 | 0.2922 | 190 | curb &amp; gutter | 2 | 1.5833 | 10.8337 | 10.8337 |
| DA-6S | 60 | 0.24 | 1.5 | 10.7752 | 40 | 2 | unpaved | 2.2818 | 0.2922 | 190 | curb &amp; gutter | 2 | 1.5833 | 12.6507 | 12.6507 |
| DA-10N | 60 | 0.24 | 2 | 9.604 | 50 | 2 | unpaved | 2.2818 | 0.3652 | 200 | curb &amp; gutter | 2.6 | 1.2821 | 11.2512 | 11.2512 |
| DA-10S | 60 | 0.24 | 2 | 9.604 | 50 | 2 | unpaved | 2.2818 | 0.3652 | 200 | curb &amp; gutter | 2.6 | 1.2821 | 11.2512 | 11.2512 |

**Sheet: InletQ**

| Peak discharge at each inlet or connection, Q = C i A |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each area at its own Tc. These are local flows before any bypass (Std 2.1). |   |   |   |   |   |   |   |   |   |   |   |   |
| Area | Inlet | CA (ac) | Tc (min) | i 5-yr (in/hr) | Q5 (cfs) | i 10-yr (in/hr) | Q10 (cfs) | i 25-yr (in/hr) | Q25 (cfs) | i 100-yr (in/hr) | Q100 (cfs) | Q at 4.0 in/hr (cfs) |
| DA-1N | CB-1N | 0.402 | 9.6933 | 5.2891 | 2.1262 | 5.8383 | 2.347 | 6.4088 | 2.5763 | 7.1523 | 2.8752 | 1.608 |
| DA-1S | CB-1S | 0.3855 | 7.9374 | 5.7422 | 2.2136 | 6.344 | 2.4456 | 6.9742 | 2.6885 | 7.7949 | 3.0049 | 1.542 |
| DA-2N | CB-2N | 0.359 | 10.2291 | 5.1724 | 1.8569 | 5.7088 | 2.0494 | 6.2651 | 2.2492 | 6.9892 | 2.5091 | 1.436 |
| DA-2S | CB-2S | 0.423 | 8.375 | 5.6292 | 2.3812 | 6.218 | 2.6302 | 6.8332 | 2.8905 | 7.6347 | 3.2295 | 1.692 |
| DA-7E | CB-7E | 0.303 | 10.3994 | 5.1445 | 1.5588 | 5.6781 | 1.7205 | 6.2317 | 1.8882 | 6.9513 | 2.1063 | 1.212 |
| DA-7W | CB-7W | 0.286 | 10.432 | 5.1391 | 1.4698 | 5.6722 | 1.6223 | 6.2253 | 1.7804 | 6.9441 | 1.986 | 1.144 |
| DA-8 | DI-8 | 3.4215 | 31.911 | 3.0487 | 10.431 | 3.4323 | 11.7436 | 3.8659 | 13.2272 | 4.4502 | 15.2263 |   |
| DA-4N | CB-4N | 0.262 | 10.1531 | 5.1849 | 1.3584 | 5.7224 | 1.4993 | 6.28 | 1.6454 | 7.006 | 1.8356 | 1.048 |
| DA-4S | CB-4S | 0.295 | 11.0749 | 5.0337 | 1.4849 | 5.5565 | 1.6392 | 6.0993 | 1.7993 | 6.8014 | 2.0064 | 1.18 |
| DA-C | JB-C | 0.8345 | 12.408 | 4.8151 | 4.0182 | 5.3166 | 4.4367 | 5.838 | 4.8718 | 6.5054 | 5.4288 |   |
| DA-5AS | CB-5AS | 0.13 | 8.0785 | 5.7058 | 0.7416 | 6.3034 | 0.8193 | 6.9287 | 0.9005 | 7.7433 | 1.0064 | 0.5199 |
| DA-9E | CB-9E | 0.2375 | 9.5302 | 5.3312 | 1.2662 | 5.8853 | 1.3978 | 6.4613 | 1.5346 | 7.212 | 1.7128 | 0.95 |
| DA-9W | CB-9W | 0.2085 | 9.4937 | 5.3406 | 1.1135 | 5.8958 | 1.2293 | 6.473 | 1.3496 | 7.2253 | 1.5065 | 0.834 |
| DA-M | JB-M | 2.499 | 5 | 6.5 | 16.2435 | 7.19 | 17.9678 | 7.92 | 19.7921 | 8.87 | 22.1661 |   |
| DA-5N | CB-5N | 0.2735 | 9.3931 | 5.3666 | 1.4678 | 5.9248 | 1.6204 | 6.5054 | 1.7792 | 7.2621 | 1.9862 | 1.094 |
| DA-5S | CB-5S | 0.2905 | 8.0785 | 5.7058 | 1.6577 | 6.3034 | 1.8313 | 6.9287 | 2.013 | 7.7433 | 2.2496 | 1.1621 |
| DA-6AN | CB-6AN | 0.1346 | 10.8337 | 5.0733 | 0.6827 | 5.5999 | 0.7536 | 6.1466 | 0.8271 | 6.8549 | 0.9224 | 0.5383 |
| DA-6AS | CB-6AS | 0.1522 | 12.6507 | 4.7753 | 0.7268 | 5.2729 | 0.8025 | 5.7905 | 0.8813 | 6.4515 | 0.9819 | 0.6088 |
| DA-6N | CB-6N | 0.1744 | 10.8337 | 5.0733 | 0.885 | 5.5999 | 0.9768 | 6.1466 | 1.0722 | 6.8549 | 1.1957 | 0.6977 |
| DA-6S | CB-6S | 0.1973 | 12.6507 | 4.7753 | 0.9422 | 5.2729 | 1.0403 | 5.7905 | 1.1424 | 6.4515 | 1.2729 | 0.7892 |
| DA-10N | CB-10N | 0.2455 | 11.2512 | 5.0048 | 1.2287 | 5.5248 | 1.3563 | 6.0648 | 1.4889 | 6.7622 | 1.6601 | 0.982 |
| DA-10S | CB-10S | 0.279 | 11.2512 | 5.0048 | 1.3963 | 5.5248 | 1.5414 | 6.0648 | 1.6921 | 6.7622 | 1.8867 | 1.116 |

**Sheet: Spread**

| Inlet interception and gutter spread at 4.0 in/hr |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| On grade, HEC-22: T from Q = (0.56/n) Sx^1.67 S^0.5 T^2.67; LT = 0.6 Q^0.42 S^0.3 \[1/(n Se)\]^0.6; E = 1-(1-L/LT)^1.8.  Se = Sx + (a/12W) Eo. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gutter slopes are from the survey flowline shots (concept Street grades tab agrees). Bypass follows the gutter to the next inlet downstream. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Inlets on grade, design throats |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Inlet | Throat L (ft) | Gutter slope (%) | Local Q (cfs) | Bypass from | Bypass in (cfs) | Total Q (cfs) | Spread T (ft) | Eo | Se (ft/ft) | LT full capture (ft) | Efficiency E | Captured (cfs) | Bypass out (cfs) | T &lt;= 8.0 ft |
| CB-1N | 12 | 3 | 1.608 | none | 0 | 1.608 | 7.0445 | 0.59 | 0.0692 | 15.1884 | 0.9398 | 1.5112 | 0.0968 | OK |
| CB-1S | 12 | 3 | 1.542 | none | 0 | 1.542 | 6.9347 | 0.5969 | 0.0697 | 14.8501 | 0.9488 | 1.463 | 0.079 | OK |
| CB-2N | 12 | 2.1 | 1.436 | CB-1N | 0.0968 | 1.5328 | 7.3977 | 0.569 | 0.0674 | 13.5832 | 0.9791 | 1.5008 | 0.032 | OK |
| CB-2S | 12 | 2.1 | 1.692 | CB-1S | 0.079 | 1.771 | 7.8095 | 0.5461 | 0.0655 | 14.683 | 0.9531 | 1.6879 | 0.0831 | OK |
| CB-7E | 12 | 2 | 1.212 | none | 0 | 1.212 | 6.8364 | 0.6031 | 0.0703 | 11.8315 | 1 | 1.212 | 0 | OK |
| CB-7W | 8 | 2 | 1.144 | none | 0 | 1.144 | 6.6899 | 0.6126 | 0.0711 | 11.4705 | 0.8837 | 1.011 | 0.133 | OK |
| CB-4N | 8 | 1.1 | 1.048 | CB-2N, CB-7E, CB-7W | 0.165 | 1.213 | 7.6497 | 0.5548 | 0.0662 | 10.249 | 0.9348 | 1.1339 | 0.0791 | OK |
| CB-4S | 12 | 1.1 | 1.18 | CB-2S | 0.0831 | 1.2631 | 7.7666 | 0.5484 | 0.0657 | 10.475 | 1 | 1.2631 | 0 | OK |
| CB-5AS | 8 | 1.1 | 0.5199 | CB-4S | 0 | 0.5199 | 5.5675 | 0.6953 | 0.0779 | 6.5121 | 1 | 0.5199 | 0 | OK |
| CB-9E | 8 | 2 | 0.95 | none | 0 | 0.95 | 6.2396 | 0.6436 | 0.0736 | 10.3843 | 0.9292 | 0.8828 | 0.0672 | OK |
| CB-9W | 8 | 2 | 0.834 | none | 0 | 0.834 | 5.9422 | 0.6657 | 0.0755 | 9.6874 | 0.957 | 0.7981 | 0.0359 | OK |
| CB-5N | 8 | 1.1 | 1.094 | CB-4N | 0.0791 | 1.1731 | 7.5543 | 0.5601 | 0.0667 | 10.0659 | 0.9422 | 1.1053 | 0.0678 | OK |
| CB-5S | 12 | 1.1 | 1.1621 | CB-5AS, CB-9E, CB-9W | 0.1031 | 1.2652 | 7.7715 | 0.5482 | 0.0657 | 10.4845 | 1 | 1.2652 | 0 | OK |
| CB-6AN | 8 | 0.66 | 0.5383 | CB-5N | 0.0678 | 0.6061 | 6.4899 | 0.6261 | 0.0722 | 6.24 | 1 | 0.6061 | 0 | OK |
| CB-6AS | 8 | 0.66 | 0.6088 | CB-5S | 0 | 0.6088 | 6.5008 | 0.6253 | 0.0721 | 6.255 | 1 | 0.6088 | 0 | OK |
| CB-10N | 8 | 1.3 | 0.982 | none | 0 | 0.982 | 6.8491 | 0.6023 | 0.0702 | 9.5232 | 0.9631 | 0.9458 | 0.0362 | OK |
| CB-10S | 12 | 1.3 | 1.116 | none | 0 | 1.116 | 7.1856 | 0.5814 | 0.0685 | 10.201 | 1 | 1.116 | 0 | OK |
| B. Low point inlets (sag), HEC-22 weir: d = \[Q / (2.3 (L + 1.8 W))\]^(2/3), spread = d / Sx |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Inlet | Throat L (ft) |   | Local Q (cfs) | Bypass from | Bypass in (cfs) | Total Q (cfs) | Depth at curb (ft) | Spread T (ft) | T &lt;= 8.0 ft |   |   |   |   |   |
| CB-6N | 12 |   | 0.6977 | CB-6AN, CB-10N | 0.0362 | 0.734 | 0.0748 | 3.7399 | OK |   |   |   |   |   |
| CB-6S | 12 |   | 0.7892 | CB-6AS, CB-10S | 0 | 0.7892 | 0.0785 | 3.9252 | OK |   |   |   |   |   |
| C. Approach gutter near the low point, checked where the sag curve flattens to 0.30% (25 ft each side of 18+50; HEC-22 minimum grade in a sag) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Side | Approach | Slope (%) | Parent Q at 4.0 (cfs) | Frontage draining to the point (ft) | Bypass in (cfs) | Q at point (cfs) | Spread T (ft) | T &lt;= 8.0 ft | Note |   |   |   |   |   |
| N | West, with CB-6AN | 0.3 | 1.236 | 30 | 0 | 0.1196 | 4.0941 | OK | Design |   |   |   |   |   |
| S | West, with CB-6AS | 0.3 | 1.398 | 30 | 0 | 0.1353 | 4.2876 | OK | Design |   |   |   |   |   |
| N | East | 0.3 | 1.236 | 95 | 0.0362 | 0.415 | 6.5279 | OK | Design |   |   |   |   |   |
| S | East | 0.3 | 1.398 | 95 | 0 | 0.4284 | 6.6061 | OK | Design |   |   |   |   |   |
| N | West, NO flanker | 0.3 | 1.236 | 165 | 0.0678 | 0.7257 | 8.0497 | NG | For comparison: why CB-6AN is added |   |   |   |   |   |
| S | West, NO flanker | 0.3 | 1.398 | 165 | 0 | 0.7441 | 8.1256 | NG | For comparison: why CB-6AS is added |   |   |   |   |   |
| D. How sensitive is CB-5AS / CB-5S to the assumed split of DA-5S? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gutter flow at T = 8.0 ft on 1.1% (cfs) |   |   |   | 1.3669 |   |   |   |   |   |   |   |   |   |   |
| DA-5S total at 4.0 in/hr (cfs) |   |   |   | 1.682 |   |   |   |   |   |   |   |   |   |   |
| Lowest share to CB-5AS that still works |   |   |   | 0.2487 |   |   |   |   |   |   |   |   |   |   |
| Highest share to CB-5AS that still works |   |   |   | 0.8126 |   |   |   |   |   |   |   |   |   |   |
| Share used |   |   |   | 0.3091 |   |   |   |   |   |   |   |   |   |   |
| DA-5S alone puts more than 8.0 ft of spread at CB-5S with no bypass at all. DA-4S plus DA-5S exceeds what two inlets can accept at 8.0 ft, so moving inlets cannot fix it and one must be added. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| E. Andre's concept, all 4-ft throats, for comparison (added inlets omitted) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Inlet | Throat L (ft) | Gutter slope (%) | Local Q (cfs) | Bypass from | Bypass in (cfs) | Total Q (cfs) | Spread T (ft) | Eo | Se (ft/ft) | LT full capture (ft) | Efficiency E | Captured (cfs) | Bypass out (cfs) | T &lt;= 8.0 ft |
| CB-1N | 4 | 3 | 1.608 | none | 0 | 1.608 | 7.0445 | 0.59 | 0.0692 | 15.1884 | 0.4232 | 0.6804 | 0.9276 | OK |
| CB-1S | 4 | 3 | 1.542 | none | 0 | 1.542 | 6.9347 | 0.5969 | 0.0697 | 14.8501 | 0.4316 | 0.6655 | 0.8765 | OK |
| CB-2N | 4 | 2.1 | 1.436 | CB-1N | 0.9276 | 2.3636 | 8.7021 | 0.502 | 0.0618 | 17.1591 | 0.3798 | 0.8977 | 1.4658 | NG |
| CB-2S | 4 | 2.1 | 1.692 | CB-1S | 0.8765 | 2.5685 | 8.9778 | 0.4898 | 0.0608 | 17.9476 | 0.3648 | 0.9371 | 1.6314 | NG |
| CB-7E | 4 | 2 | 1.212 | none | 0 | 1.212 | 6.8364 | 0.6031 | 0.0703 | 11.8315 | 0.5242 | 0.6353 | 0.5767 | OK |
| CB-7W | 4 | 2 | 1.144 | none | 0 | 1.144 | 6.6899 | 0.6126 | 0.0711 | 11.4705 | 0.5379 | 0.6153 | 0.5287 | OK |
| CB-4N | 4 | 1.1 | 1.048 | CB-2N, CB-7E, CB-7W | 2.5712 | 3.6192 | 11.5259 | 0.3988 | 0.0532 | 18.4927 | 0.3551 | 1.2853 | 2.3339 | NG |
| CB-4S | 4 | 1.1 | 1.18 | CB-2S | 1.6314 | 2.8114 | 10.4843 | 0.4317 | 0.056 | 16.1378 | 0.4011 | 1.1278 | 1.6837 | NG |
| CB-9E | 4 | 2 | 0.95 | none | 0 | 0.95 | 6.2396 | 0.6436 | 0.0736 | 10.3843 | 0.5834 | 0.5542 | 0.3958 | OK |
| CB-9W | 4 | 2 | 0.834 | none | 0 | 0.834 | 5.9422 | 0.6657 | 0.0755 | 9.6874 | 0.6166 | 0.5142 | 0.3198 | OK |
| CB-5N | 4 | 1.1 | 1.094 | CB-4N | 2.3339 | 3.4279 | 11.2935 | 0.4057 | 0.0538 | 17.9593 | 0.3646 | 1.2499 | 2.178 | NG |
| CB-5S | 4 | 1.1 | 1.682 | CB-4S, CB-9E, CB-9W | 2.3992 | 4.0812 | 12.057 | 0.3839 | 0.052 | 19.7282 | 0.3349 | 1.3669 | 2.7143 | NG |
| CB-10N | 4 | 1.3 | 0.982 | none | 0 | 0.982 | 6.8491 | 0.6023 | 0.0702 | 9.5232 | 0.6249 | 0.6137 | 0.3683 | OK |
| CB-10S | 4 | 1.3 | 1.116 | none | 0 | 1.116 | 7.1856 | 0.5814 | 0.0685 | 10.201 | 0.5918 | 0.6604 | 0.4556 | OK |
| CB-6N (sag) | 4 |   | 1.236 | CB-5N, CB-10N | 2.5464 | 3.7824 | 18.0212 |   |   |   |   |   |   | NG |
| CB-6S (sag) | 4 |   | 1.398 | CB-5S, CB-10S | 3.1698 | 4.5678 | 20.4369 |   |   |   |   |   |   | NG |
| F. DI-8 grate in the park ditch (ponded, HEC-22 weir / orifice, half the grate assumed blocked) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (4 more rows in the original file)

**Sheet: Pipes**

| Pipe geometry, capacity and 10-year design flow |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Design Q10 comes from sheet Q10: the highest flow over all storm durations tested, not just the flow at the longest Tc. Full-flow capacity by Manning, n = 0.013. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lengths are centre to centre of structures (hydraulic). Lengths to order, inside face to inside face, are on the Schedules sheet and the plans. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pipe 23 is the pair between CB-6S and the headwall: existing 36-inch plus new 30-inch, taken together under Std 4.1. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | From | To | Size | Length c-c (ft) | Invert up (ft) | Invert down (ft) | Slope (%) | Area (sf) | Kc | Capacity full (cfs) | V full (ft/s) | Travel time (min) | Time to outfall from up end (min) | Sum CA (ac) | Q10 design (cfs) |
| 1 | CB-1N | CB-1S | 15 RCP | 34 | 650.65 | 650.31 | 1 | 1.2272 | 64.5979 | 6.4598 | 5.2639 | 0.1077 | 2.5875 | 0.402 | 2.347 |
| 2 | CB-1S | CB-2S | 15 RCP | 225 | 650.21 | 643.7 | 2.8933 | 1.2272 | 64.5979 | 10.988 | 8.9538 | 0.4188 | 2.4798 | 0.7875 | 4.5733 |
| 3 | CB-2N | CB-2S | 15 RCP | 34 | 644.57 | 644.23 | 1 | 1.2272 | 64.5979 | 6.4598 | 5.2639 | 0.1077 | 2.1687 | 0.359 | 2.0494 |
| 4 | CB-2S | JB-3 | 18 RCP | 35 | 643.45 | 642.95 | 1.4286 | 1.7671 | 105.043 | 12.5551 | 7.1047 | 0.0821 | 2.061 | 1.5695 | 8.9393 |
| 5 | DI-8 | CB-7E | 18 RCP | 285.25 | 648 | 641.2 | 2.3839 | 1.7671 | 105.043 | 16.2185 | 9.1778 | 0.518 | 2.6603 | 3.4215 | 11.7436 |
| 6 | CB-7W | CB-7E | 15 RCP | 26 | 644.85 | 644.59 | 1 | 1.2272 | 64.5979 | 6.4598 | 5.2639 | 0.0823 | 2.2246 | 0.286 | 1.6223 |
| 7 | CB-7E | JB-3 | 24 RCP | 77.93 | 639.7 | 638.75 | 1.219 | 3.1416 | 226.224 | 24.9775 | 7.9506 | 0.1634 | 2.1423 | 4.0105 | 13.6807 |
| 8 | JB-3 | CB-4S | 30 RCP | 140 | 638.25 | 636.85 | 1 | 4.9087 | 410.171 | 41.0171 | 8.3559 | 0.2792 | 1.9789 | 5.58 | 18.9975 |
| 9 | CB-4N | CB-4S | 15 RCP | 34 | 642.2 | 641.86 | 1 | 1.2272 | 64.5979 | 6.4598 | 5.2639 | 0.1077 | 1.8073 | 0.262 | 1.4993 |
| 10 | JB-C | CB-4S | 15 RCP | 60 | 641.6 | 639.2 | 4 | 1.2272 | 64.5979 | 12.9196 | 10.5278 | 0.095 | 1.7946 | 0.8345 | 4.4367 |
| 11 | CB-4S | CB-5AS | 30 RCP | 34 | 636.75 | 636.565 | 0.5441 | 4.9087 | 410.171 | 30.256 | 6.1637 | 0.0919 | 1.6997 | 6.9715 | 25.7098 |
| 12 | CB-5AS | CB-5S | 30 RCP | 76 | 636.565 | 636.15 | 0.5461 | 4.9087 | 410.171 | 30.3098 | 6.1747 | 0.2051 | 1.6077 | 7.1015 | 26.3474 |
| 13 | CB-9W | CB-9E | 15 RCP | 26 | 642.79 | 642.53 | 1 | 1.2272 | 64.5979 | 6.4598 | 5.2639 | 0.0823 | 1.6169 | 0.2085 | 1.2293 |
| 14 | JB-M | CB-9E | 24 RCP | 95.02 | 640.8 | 639.1 | 1.7891 | 3.1416 | 226.224 | 30.2591 | 9.6318 | 0.1644 | 1.699 | 2.499 | 17.9678 |
| 15 | CB-9E | CB-5S | 24 RCP | 72.04 | 639 | 637.85 | 1.5963 | 3.1416 | 226.224 | 28.5825 | 9.0981 | 0.132 | 1.5346 | 2.945 | 19.5719 |
| 16 | CB-5N | CB-5S | 15 RCP | 34 | 640.98 | 640.64 | 1 | 1.2272 | 64.5979 | 6.4598 | 5.2639 | 0.1077 | 1.5102 | 0.2735 | 1.6204 |
| 17 | CB-5S | CB-6AS | HE29x45 | 135 | 636.04 | 635.3 | 0.5481 | 7.4 | 689.539 | 51.0514 | 6.8988 | 0.3261 | 1.4026 | 10.6105 | 45.5991 |
| 18 | CB-6AN | CB-6AS | 15 RCP | 34 | 639.63 | 639.29 | 1 | 1.2272 | 64.5979 | 6.4598 | 5.2639 | 0.1077 | 1.1841 | 0.1346 | 0.7536 |
| 19 | CB-6AS | CB-6S | HE29x45 | 55 | 635.3 | 635 | 0.5455 | 7.4 | 689.539 | 50.9259 | 6.8819 | 0.1332 | 1.0764 | 10.8973 | 46.7531 |
| 20 | CB-6N | CB-6S | 15 RCP | 34 | 639.45 | 639.11 | 1 | 1.2272 | 64.5979 | 6.4598 | 5.2639 | 0.1077 | 1.0509 | 0.1744 | 0.9768 |
| 21 | CB-10N | CB-10S | 15 RCP | 34 | 640.25 | 639.91 | 1 | 1.2272 | 64.5979 | 6.4598 | 5.2639 | 0.1077 | 1.4308 | 0.2455 | 1.3563 |
| 22 | CB-10S | CB-6S | 15 RCP | 120 | 639.81 | 638.61 | 1 | 1.2272 | 64.5979 | 6.4598 | 5.2639 | 0.3799 | 1.3232 | 0.5245 | 2.8876 |
| 23 | CB-6S | HW | EX36+30 | 310 | 635 | 633.85 | 0.371 | 11.9773 | 1077.16 | 65.6064 | 5.4776 | 0.9432 | 0.9432 | 11.7935 | 51.3711 |
| Pipe 23 slope is 0.37%: the new 30-inch is laid beside the existing pipe at its slope, as Std 4.3 allows. New barrel alone: see Outfall. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Travel times use full-flow velocity. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Arrival**

| Arrival time of each area at the upper end of each pipe (min) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Arrival = inlet Tc + pipe travel from that inlet. A dash means the area does not drain through the pipe. Times come from Tc and Pipes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The block below is the connection matrix (1 = drains through the pipe). CA is checked against the sum of incoming pipes plus local area. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Area | Inlet | Pipe no. | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|   |   |   | CB-1N to CB-1S | CB-1S to CB-2S | CB-2N to CB-2S | CB-2S to JB-3 | DI-8 to CB-7E | CB-7W to CB-7E | CB-7E to JB-3 | JB-3 to CB-4S | CB-4N to CB-4S | JB-C to CB-4S | CB-4S to CB-5AS | CB-5AS to CB-5S | CB-9W to CB-9E |
| DA-1N | CB-1N |   | 9.6933 | 9.8009 | 999 | 10.2197 | 999 | 999 | 999 | 10.3018 | 999 | 999 | 10.5811 | 10.673 | 999 |
| DA-1S | CB-1S |   | 999 | 7.9374 | 999 | 8.3562 | 999 | 999 | 999 | 8.4383 | 999 | 999 | 8.7175 | 8.8095 | 999 |
| DA-2N | CB-2N |   | 999 | 999 | 10.2291 | 10.3367 | 999 | 999 | 999 | 10.4188 | 999 | 999 | 10.6981 | 10.79 | 999 |
| DA-2S | CB-2S |   | 999 | 999 | 999 | 8.375 | 999 | 999 | 999 | 8.4572 | 999 | 999 | 8.7364 | 8.8283 | 999 |
| DA-7E | CB-7E |   | 999 | 999 | 999 | 999 | 999 | 999 | 10.3994 | 10.5627 | 999 | 999 | 10.842 | 10.9339 | 999 |
| DA-7W | CB-7W |   | 999 | 999 | 999 | 999 | 999 | 10.432 | 10.5144 | 10.6777 | 999 | 999 | 10.957 | 11.0489 | 999 |
| DA-8 | DI-8 |   | 999 | 999 | 999 | 999 | 31.911 | 999 | 32.429 | 32.5924 | 999 | 999 | 32.8716 | 32.9636 | 999 |
| DA-4N | CB-4N |   | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 10.1531 | 999 | 10.2608 | 10.3527 | 999 |
| DA-4S | CB-4S |   | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 11.0749 | 11.1668 | 999 |
| DA-C | JB-C |   | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 12.408 | 12.503 | 12.5949 | 999 |
| DA-5AS | CB-5AS |   | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 8.0785 | 999 |
| DA-9E | CB-9E |   | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 |
| DA-9W | CB-9W |   | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 9.4937 |
| DA-M | JB-M |   | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 |
| DA-5N | CB-5N |   | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 |
| DA-5S | CB-5S |   | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 |
| DA-6AN | CB-6AN |   | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 |
| DA-6AS | CB-6AS |   | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 |
| DA-6N | CB-6N |   | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 |
| DA-6S | CB-6S |   | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 |
| DA-10N | CB-10N |   | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 |
| DA-10S | CB-10S |   | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 | 999 |
| Connection matrix |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Area | Inlet | CA (ac) | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
| DA-1N | CB-1N | 0.402 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 |
| DA-1S | CB-1S | 0.3855 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 |
| DA-2N | CB-2N | 0.359 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 |
| DA-2S | CB-2S | 0.423 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 |
| DA-7E | CB-7E | 0.303 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 1 | 1 | 0 |
| DA-7W | CB-7W | 0.286 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | 1 | 1 | 0 |
| DA-8 | DI-8 | 3.4215 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 1 | 1 | 0 |
| DA-4N | CB-4N | 0.262 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 1 | 0 |
| DA-4S | CB-4S | 0.295 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 |
| DA-C | JB-C | 0.8345 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 |
| DA-5AS | CB-5AS | 0.13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| DA-9E | CB-9E | 0.2375 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DA-9W | CB-9W | 0.2085 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| DA-M | JB-M | 2.499 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DA-5N | CB-5N | 0.2735 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DA-5S | CB-5S | 0.2905 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DA-6AN | CB-6AN | 0.1346 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DA-6AS | CB-6AS | 0.1522 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DA-6N | CB-6N | 0.1744 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DA-6S | CB-6S | 0.1973 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DA-10N | CB-10N | 0.2455 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DA-10S | CB-10S | 0.279 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sum CA |   | 11.7935 | 0.402 | 0.7875 | 0.359 | 1.5695 | 3.4215 | 0.286 | 4.0105 | 5.58 | 0.262 | 0.8345 | 6.9715 | 7.1015 | 0.2085 |
| Continuity |   |   | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |

… (more columns in the original file)

**Sheet: Q10**

| 10-year peak flow in each pipe, testing every storm duration that could govern |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HEC-22 partial-area check. The park (DA-8) takes about 32 min to arrive but the paved areas take 5 to 13 min. Using only the longest Tc lowers the intensity on everything and understates the peak. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| For each trial duration t: Q = i(t) x sum of CA x min(1, t / arrival time). That is the HEC-22 rule Ac = A (tc1/tc2) applied to each area. Trial durations are the arrival times of the contributing areas, plus 10 and 15 min. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The largest Q is the design flow. The row "longest Tc only" is shown for comparison. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trial from | Inlet | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|   |   | CB-1N to CB-1S | CB-1S to CB-2S | CB-2N to CB-2S | CB-2S to JB-3 | DI-8 to CB-7E | CB-7W to CB-7E | CB-7E to JB-3 | JB-3 to CB-4S | CB-4N to CB-4S | JB-C to CB-4S | CB-4S to CB-5AS | CB-5AS to CB-5S | CB-9W to CB-9E | JB-M to CB-9E |
| Q (cfs) at each trial duration |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| DA-1N | CB-1N | 2.347 | 4.5733 | 0 | 8.9393 | 0 | 0 | 0 | 18.3309 | 0 | 0 | 25.3416 | 26.0422 | 0 | 0 |
| DA-1S | CB-1S | 0 | 4.511 | 0 | 8.8774 | 0 | 0 | 0 | 17.2447 | 0 | 0 | 23.5382 | 24.3008 | 0 | 0 |
| DA-2N | CB-2N | 0 | 0 | 2.0494 | 8.9295 | 0 | 0 | 0 | 18.3925 | 0 | 0 | 25.4347 | 26.1307 | 0 | 0 |
| DA-2S | CB-2S | 0 | 0 | 0 | 8.8843 | 0 | 0 | 0 | 17.2628 | 0 | 0 | 23.5631 | 24.3244 | 0 | 0 |
| DA-7E | CB-7E | 0 | 0 | 0 | 0 | 0 | 0 | 9.5567 | 18.439 | 0 | 0 | 25.5202 | 26.2109 | 0 | 0 |
| DA-7W | CB-7W | 0 | 0 | 0 | 0 | 0 | 1.6223 | 9.6082 | 18.4567 | 0 | 0 | 25.5692 | 26.2559 | 0 | 0 |
| DA-8 | DI-8 | 0 | 0 | 0 | 0 | 11.7436 | 0 | 13.6807 | 18.9975 | 0 | 0 | 23.6558 | 24.0703 | 0 | 0 |
| DA-4N | CB-4N | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1.4993 | 0 | 25.0103 | 25.7243 | 0 | 0 |
| DA-4S | CB-4S | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 25.6013 | 26.284 | 0 | 0 |
| DA-C | JB-C | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4.4367 | 25.7098 | 26.3474 | 0 | 0 |
| DA-5AS | CB-5AS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 23.1223 | 0 | 0 |
| DA-9E | CB-9E | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DA-9W | CB-9W | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1.2293 | 0 |
| DA-M | JB-M | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 17.9678 |
| DA-5N | CB-5N | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DA-5S | CB-5S | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DA-6AN | CB-6AN | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DA-6AS | CB-6AS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DA-6N | CB-6N | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DA-6S | CB-6S | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DA-10N | CB-10N | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DA-10S | CB-10S | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| t = 10 |   | 2.3115 | 4.5281 | 2.018 | 8.9077 | 6.1652 | 1.5764 | 9.3061 | 18.0997 | 1.4838 | 3.8672 | 24.6934 | 25.3092 | 1.1989 | 14.3692 |
| t = 15 |   | 1.9497 | 3.8194 | 1.7411 | 7.6121 | 7.8003 | 1.3871 | 10.5323 | 18.1059 | 1.2707 | 4.0473 | 24.7898 | 25.3991 | 1.0112 | 12.1202 |
| Design Q |   | 2.347 | 4.5733 | 2.0494 | 8.9393 | 11.7436 | 1.6223 | 13.6807 | 18.9975 | 1.4993 | 4.4367 | 25.7098 | 26.3474 | 1.2293 | 17.9678 |
| Longest Tc only |   | 2.347 | 4.5733 | 2.0494 | 8.9295 | 11.7436 | 1.6223 | 13.6807 | 18.9975 | 1.4993 | 4.4367 | 23.6558 | 24.0703 | 1.2293 | 17.9678 |

… (more columns in the original file)

**Sheet: Q5**

| 5-year peak flow in each pipe, testing every storm duration that could govern |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HEC-22 partial-area check. The park (DA-8) takes about 32 min to arrive but the paved areas take 5 to 13 min. Using only the longest Tc lowers the intensity on everything and understates the peak. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| For each trial duration t: Q = i(t) x sum of CA x min(1, t / arrival time). That is the HEC-22 rule Ac = A (tc1/tc2) applied to each area. Trial durations are the arrival times of the contributing areas, plus 10 and 15 min. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The largest Q is the design flow. The row "longest Tc only" is shown for comparison. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trial from | Inlet | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|   |   | CB-1N to CB-1S | CB-1S to CB-2S | CB-2N to CB-2S | CB-2S to JB-3 | DI-8 to CB-7E | CB-7W to CB-7E | CB-7E to JB-3 | JB-3 to CB-4S | CB-4N to CB-4S | JB-C to CB-4S | CB-4S to CB-5AS | CB-5AS to CB-5S | CB-9W to CB-9E | JB-M to CB-9E |
| Q (cfs) at each trial duration |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| DA-1N | CB-1N | 2.1262 | 4.1433 | 0 | 8.0995 | 0 | 0 | 0 | 16.6085 | 0 | 0 | 22.9594 | 23.5937 | 0 | 0 |
| DA-1S | CB-1S | 0 | 4.083 | 0 | 8.0368 | 0 | 0 | 0 | 15.6124 | 0 | 0 | 21.3131 | 22.0046 | 0 | 0 |
| DA-2N | CB-2N | 0 | 0 | 1.8569 | 8.0904 | 0 | 0 | 0 | 16.664 | 0 | 0 | 23.0432 | 23.6733 | 0 | 0 |
| DA-2S | CB-2S | 0 | 0 | 0 | 8.0431 | 0 | 0 | 0 | 15.6289 | 0 | 0 | 21.3359 | 22.0262 | 0 | 0 |
| DA-7E | CB-7E | 0 | 0 | 0 | 0 | 0 | 0 | 8.6586 | 16.7056 | 0 | 0 | 23.12 | 23.7454 | 0 | 0 |
| DA-7W | CB-7W | 0 | 0 | 0 | 0 | 0 | 1.4698 | 8.7051 | 16.7213 | 0 | 0 | 23.164 | 23.7856 | 0 | 0 |
| DA-8 | DI-8 | 0 | 0 | 0 | 0 | 10.431 | 0 | 12.1491 | 16.8696 | 0 | 0 | 21.0037 | 21.3709 | 0 | 0 |
| DA-4N | CB-4N | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1.3584 | 0 | 22.6604 | 23.307 | 0 | 0 |
| DA-4S | CB-4S | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 23.1925 | 23.8106 | 0 | 0 |
| DA-C | JB-C | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4.0182 | 23.2843 | 23.8613 | 0 | 0 |
| DA-5AS | CB-5AS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.93 | 0 | 0 |
| DA-9E | CB-9E | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DA-9W | CB-9W | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1.1135 | 0 |
| DA-M | JB-M | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 16.2435 |
| DA-5N | CB-5N | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DA-5S | CB-5S | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DA-6AN | CB-6AN | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DA-6AS | CB-6AS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DA-6N | CB-6N | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DA-6S | CB-6S | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DA-10N | CB-10N | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DA-10S | CB-10S | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| t = 10 |   | 2.0944 | 4.1029 | 1.8285 | 8.0711 | 5.5862 | 1.4284 | 8.4321 | 16.3999 | 1.3444 | 3.504 | 22.3744 | 22.9323 | 1.0863 | 13.0198 |
| t = 15 |   | 1.7648 | 3.4571 | 1.576 | 6.8901 | 7.0604 | 1.2555 | 9.5334 | 16.3886 | 1.1502 | 3.6635 | 22.4386 | 22.9901 | 0.9153 | 10.9706 |
| Design Q |   | 2.1262 | 4.1433 | 1.8569 | 8.0995 | 10.431 | 1.4698 | 12.1491 | 16.8696 | 1.3584 | 4.0182 | 23.2843 | 23.8613 | 1.1135 | 16.2435 |
| Longest Tc only |   | 2.1262 | 4.1433 | 1.8569 | 8.0904 | 10.431 | 1.4698 | 12.1491 | 16.8696 | 1.3584 | 4.0182 | 21.0037 | 21.3709 | 1.1135 | 16.2435 |

… (more columns in the original file)

**Sheet: Q25**

| 25-year peak flow in each pipe, testing every storm duration that could govern |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HEC-22 partial-area check. The park (DA-8) takes about 32 min to arrive but the paved areas take 5 to 13 min. Using only the longest Tc lowers the intensity on everything and understates the peak. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| For each trial duration t: Q = i(t) x sum of CA x min(1, t / arrival time). That is the HEC-22 rule Ac = A (tc1/tc2) applied to each area. Trial durations are the arrival times of the contributing areas, plus 10 and 15 min. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The largest Q is the design flow. The row "longest Tc only" is shown for comparison. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trial from | Inlet | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|   |   | CB-1N to CB-1S | CB-1S to CB-2S | CB-2N to CB-2S | CB-2S to JB-3 | DI-8 to CB-7E | CB-7W to CB-7E | CB-7E to JB-3 | JB-3 to CB-4S | CB-4N to CB-4S | JB-C to CB-4S | CB-4S to CB-5AS | CB-5AS to CB-5S | CB-9W to CB-9E | JB-M to CB-9E |
| Q (cfs) at each trial duration |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| DA-1N | CB-1N | 2.5763 | 5.0196 | 0 | 9.8105 | 0 | 0 | 0 | 20.1176 | 0 | 0 | 27.8137 | 28.5833 | 0 | 0 |
| DA-1S | CB-1S | 0 | 4.9591 | 0 | 9.756 | 0 | 0 | 0 | 18.9501 | 0 | 0 | 25.86 | 26.6957 | 0 | 0 |
| DA-2N | CB-2N | 0 | 0 | 2.2492 | 9.8 | 0 | 0 | 0 | 20.1858 | 0 | 0 | 27.9166 | 28.6812 | 0 | 0 |
| DA-2S | CB-2S | 0 | 0 | 0 | 9.7634 | 0 | 0 | 0 | 18.9696 | 0 | 0 | 25.887 | 26.7212 | 0 | 0 |
| DA-7E | CB-7E | 0 | 0 | 0 | 0 | 0 | 0 | 10.4885 | 20.2376 | 0 | 0 | 28.0115 | 28.7703 | 0 | 0 |
| DA-7W | CB-7W | 0 | 0 | 0 | 0 | 0 | 1.7804 | 10.5453 | 20.2576 | 0 | 0 | 28.0661 | 28.8205 | 0 | 0 |
| DA-8 | DI-8 | 0 | 0 | 0 | 0 | 13.2272 | 0 | 15.4128 | 21.4045 | 0 | 0 | 26.6566 | 27.1248 | 0 | 0 |
| DA-4N | CB-4N | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1.6454 | 0 | 27.4478 | 28.2321 | 0 | 0 |
| DA-4S | CB-4S | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 28.1022 | 28.8523 | 0 | 0 |
| DA-C | JB-C | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4.8718 | 28.2323 | 28.9332 | 0 | 0 |
| DA-5AS | CB-5AS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 25.4161 | 0 | 0 |
| DA-9E | CB-9E | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DA-9W | CB-9W | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1.3496 | 0 |
| DA-M | JB-M | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 19.7921 |
| DA-5N | CB-5N | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DA-5S | CB-5S | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DA-6AN | CB-6AN | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DA-6AS | CB-6AS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DA-6N | CB-6N | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DA-6S | CB-6S | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DA-10N | CB-10N | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DA-10S | CB-10S | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| t = 10 |   | 2.5366 | 4.9691 | 2.2146 | 9.7752 | 6.7656 | 1.7299 | 10.2124 | 19.8625 | 1.6283 | 4.2438 | 27.0983 | 27.774 | 1.3156 | 15.7687 |
| t = 15 |   | 2.1427 | 4.1974 | 1.9135 | 8.3654 | 8.5722 | 1.5244 | 11.5747 | 19.8978 | 1.3965 | 4.4479 | 27.2432 | 27.9128 | 1.1113 | 13.3197 |
| Design Q |   | 2.5763 | 5.0196 | 2.2492 | 9.8105 | 13.2272 | 1.7804 | 15.4128 | 21.4045 | 1.6454 | 4.8718 | 28.2323 | 28.9332 | 1.3496 | 19.7921 |
| Longest Tc only |   | 2.5763 | 5.0196 | 2.2492 | 9.8 | 13.2272 | 1.7804 | 15.4128 | 21.4045 | 1.6454 | 4.8718 | 26.6566 | 27.1248 | 1.3496 | 19.7921 |

… (more columns in the original file)

**Sheet: Q100**

| 100-year peak flow in each pipe, testing every storm duration that could govern |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HEC-22 partial-area check. The park (DA-8) takes about 32 min to arrive but the paved areas take 5 to 13 min. Using only the longest Tc lowers the intensity on everything and understates the peak. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| For each trial duration t: Q = i(t) x sum of CA x min(1, t / arrival time). That is the HEC-22 rule Ac = A (tc1/tc2) applied to each area. Trial durations are the arrival times of the contributing areas, plus 10 and 15 min. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The largest Q is the design flow. The row "longest Tc only" is shown for comparison. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trial from | Inlet | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|   |   | CB-1N to CB-1S | CB-1S to CB-2S | CB-2N to CB-2S | CB-2S to JB-3 | DI-8 to CB-7E | CB-7W to CB-7E | CB-7E to JB-3 | JB-3 to CB-4S | CB-4N to CB-4S | JB-C to CB-4S | CB-4S to CB-5AS | CB-5AS to CB-5S | CB-9W to CB-9E | JB-M to CB-9E |
| Q (cfs) at each trial duration |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| DA-1N | CB-1N | 2.8752 | 5.6014 | 0 | 10.9443 | 0 | 0 | 0 | 22.4418 | 0 | 0 | 31.0228 | 31.8797 | 0 | 0 |
| DA-1S | CB-1S | 0 | 5.5427 | 0 | 10.9005 | 0 | 0 | 0 | 21.1717 | 0 | 0 | 28.885 | 29.8162 | 0 | 0 |
| DA-2N | CB-2N | 0 | 0 | 2.5091 | 10.932 | 0 | 0 | 0 | 22.5166 | 0 | 0 | 31.1358 | 31.9871 | 0 | 0 |
| DA-2S | CB-2S | 0 | 0 | 0 | 10.9086 | 0 | 0 | 0 | 21.1932 | 0 | 0 | 28.9147 | 29.8442 | 0 | 0 |
| DA-7E | CB-7E | 0 | 0 | 0 | 0 | 0 | 0 | 11.6997 | 22.5727 | 0 | 0 | 31.2394 | 32.0841 | 0 | 0 |
| DA-7W | CB-7W | 0 | 0 | 0 | 0 | 0 | 1.986 | 11.7624 | 22.5938 | 0 | 0 | 31.2985 | 32.1383 | 0 | 0 |
| DA-8 | DI-8 | 0 | 0 | 0 | 0 | 15.2263 | 0 | 17.7498 | 24.6533 | 0 | 0 | 30.7097 | 31.2515 | 0 | 0 |
| DA-4N | CB-4N | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1.8356 | 0 | 30.6194 | 31.4929 | 0 | 0 |
| DA-4S | CB-4S | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 31.3369 | 32.1718 | 0 | 0 |
| DA-C | JB-C | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5.4288 | 31.4581 | 32.2374 | 0 | 0 |
| DA-5AS | CB-5AS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 28.4041 | 0 | 0 |
| DA-9E | CB-9E | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DA-9W | CB-9W | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1.5065 | 0 |
| DA-M | JB-M | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 22.1661 |
| DA-5N | CB-5N | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DA-5S | CB-5S | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DA-6AN | CB-6AN | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DA-6AS | CB-6AS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DA-6N | CB-6N | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DA-6S | CB-6S | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DA-10N | CB-10N | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DA-10S | CB-10S | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| t = 10 |   | 2.8301 | 5.544 | 2.4708 | 10.9061 | 7.5483 | 1.9301 | 11.3939 | 22.1604 | 1.8167 | 4.7348 | 30.2333 | 30.9872 | 1.4678 | 17.593 |
| t = 15 |   | 2.3839 | 4.6699 | 2.1289 | 9.3071 | 9.5372 | 1.696 | 12.8776 | 22.1377 | 1.5537 | 4.9486 | 30.31 | 31.0549 | 1.2364 | 14.8191 |
| Design Q |   | 2.8752 | 5.6014 | 2.5091 | 10.9443 | 15.2263 | 1.986 | 17.7498 | 24.6533 | 1.8356 | 5.4288 | 31.4581 | 32.2374 | 1.5065 | 22.1661 |
| Longest Tc only |   | 2.8752 | 5.6014 | 2.5091 | 10.932 | 15.2263 | 1.986 | 17.7498 | 24.6533 | 1.8356 | 5.4288 | 30.7097 | 31.2515 | 1.5065 | 22.1661 |

… (more columns in the original file)

… (10 more sheets in the original file: Tailwater, HGL10-A, HGL10-B, HGL100-A, HGL100-B, Outfall, Major, Clearance, Schedules, Checks)

## Dunmore\_storm\_drain\_memo.docx

[Open the file](output/Dunmore_storm_drain_memo.docx) · Word document, 39 KB

**Memo**

**To:** Eric Jacobs, PE **From:** Design group **Date:** June 11, 2026  
**Subject:** Dunmore Street storm drain: the 36-inch outfall, design changes and open items

##### The existing 36-inch

**It cannot do the job alone. It can stay in service, but a new 30-inch concrete pipe has to go in beside it**, in the same easement, from the low point to the creek. That means a trench through the side yard at 214 Dunmore. The pipe itself is sound. It is just too small for the finished system.

| **Check at the low point**                  | **36-inch alone**   | **36-inch + new 30-inch** | **Limit**        |
|---------------------------------------------|---------------------|---------------------------|------------------|
| Full-flow capacity, 10-year storm (Std 4.1) | **40.6 cfs: fails** | 65.6 cfs                  | 51.4 cfs or more |
| 10-year HGL (Std 5.1)                       | **642.48: fails**   | 640.66                    | 642.00           |
| 100-year water level (Std 6.1)              | **over 645: fails** | 643.50                    | 643.70           |

**A quick check gives the wrong answer.** Using only the longest time of concentration (the park, over 30 minutes) gives 39.7 cfs, which looks fine for the 36-inch. But the mill, church and street peak in about 12 minutes, in much heavier rain. HEC-22 calls for checking that shorter storm, and it gives 51.4 cfs. Even with no park runoff at all the flow is 43.2 cfs.

**Why a 30-inch.** A 24-inch passes the 10-year checks, but in the 100-year case water would reach the floor at 214 (644.20). There is no overland way out of the low point: the mound behind the houses is at 644.90 or higher. A 36-inch leaves only 0.02 ft of spare cover at the headwall, and a 42-inch fails cover. The 30-inch stays 3.4 ft clear of the old pipe. Its trench stays 4 ft inside the east easement line and 13 ft from the house.

##### What changed from Andre's concept

- **Three added curb inlets.** CB-5AS (15+84, right) is needed because the area above CB-5S alone spreads water past 8 ft. CB-6AN and CB-6AS (17+95, both sides) catch flow before the gutter flattens at the low point, where spread would be 8.1 ft, and give a backup if the low point inlets clog.

- **Longer throats.** With 4-ft throats everywhere, spread reaches 12 ft on grade and more at the low point. The design uses nine 8-ft and ten 12-ft throats. Worst spread is 7.8 ft.

- **Elliptical pipe, 29x45, from CB-5S to the low point.** It has to pass under the 8-inch clay sewer and still drain at 635.00. A round 36-inch would leave under 1 ft of clearance. This one leaves 1.22 ft.

- **Two junction boxes,** at the church and mill stubs, where the pipe slope changes. Both stubs connect at their surveyed inverts. Both new pipes drop to clear the gas main.

- **A longer box at the low point** (12 ft, same location) so both outfall pipes leave square, and a short headwall extension.

##### Calls to check before you seal

- **Datum.** The 1987 sheets are on the 1929 datum. I lowered them 0.82 ft, using six points found in both surveys. I left out MH-12 because its rim has been raised. Using it would put the sewer 0.22 ft too high.

- **Creek level.** The flood study has no section at the outfall, so I interpolated. Following HEC-22 for this size of creek and site, I paired the 10-year storm with the 5-year creek (639.00) and the reverse (639.57), and took the worse result. The 10-year HGL also passes with both at 10-year.

- **The two inlets at 17+95 are the softest call.** If the Town accepts spread at the low point by the HEC-22 weir method alone, they could come out after a recheck. I recommend keeping them.

- **Area splits.** Drainage to the three added inlets is split by curb length. CB-5AS works with anywhere from 25% to 81% of its parent area. I used 31%.

##### Open items that could hold up July 20

| **Item**                                 | **Why it matters**                                                                                                                                                                                                  | **Who, by when**                                                           |
|------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------|
| **Permits at the creek**                 | The headwall work is in the mapped flood hazard area and at the floodway limit. Nothing in the file shows a floodplain permit, or a Corps or State review of the bank work. This is the most likely cause of delay. | Eric and Lisa: confirm what is needed by June 15                           |
| **Test hole on the 8-inch sewer, 17+61** | Its elevation is from records only. If its underside is below 639.28, the elliptical pipe does not clear and this run must be redesigned.                                                                           | Adam: by June 17, before ordering that pipe and boxes CB-5S, CB-6AS, CB-6S |
| **Open and clean box E-1**               | The surveyor could not open it. The 635.00 invert is from records.                                                                                                                                                  | Adam and Town: by June 17                                                  |
| **Church and mill permission**           | New boxes and pipe are on their land, outside the right of way. The file has no easement or right of entry. Old permits to connect may not cover digging.                                                           | Eric: signed by July 6                                                     |
| **Structural details**                   | CB-6S and the headwall extension are sized, not structurally designed. The Town detail for inlets (4.12) was not in the file.                                                                                       | Precaster and structural: by June 26                                       |
| **Lead times**                           | Elliptical pipe and the 12-ft box may not be stock items.                                                                                                                                                           | Adam: quotes this week                                                     |
| **214 Dunmore**                          | Ms. Cruz asked for early notice so she can move plants. The trench is up to 11 ft deep in a 20-ft easement with no extra room.                                                                                      | Eric: call before the plans circulate                                      |

Also test hole the 12-inch interceptor and the gas main at 15+50 before laying pipe there. The other pipe and boxes do not depend on these checks, and can be ordered once the set is sealed and the Town accepts it. Sheet 2 marks each item OK or HOLD.

## Dunmore\_storm\_drain\_plans.pdf

[Open the file](output/Dunmore_storm_drain_plans.pdf) · PDF, 92 KB

```
--- page 1 of 8 ---
TUCKASEEGEE SITE & UTILITY CO.
Charlotte, North Carolina
For: Town of Kellam Mills, Public Works Department, Engineering Division
Designed by: ________________
Checked by: ________________
Sealed by: ________________
DUNMORE STREET STORM DRAIN
COVER, NOTES AND LAYOUT
Kellam Mills, North Carolina
Date: June 11, 2026
Layout: 1 in = 60 ft
Vertical datum: NAVD 88
REVIEW SET
Not for construction until sealed
and accepted by the Town
SHEET
1 of 8
DUNMORE STREET STORM DRAIN
PLAN AND PROFILE SET, TOWN OF KELLAM MILLS, NORTH CAROLINA
CB-1N
CB-1S
CB-2N
CB-2S
JB-3
CB-4N
CB-4S
CB-5AS
CB-5N
CB-5S
CB-6AN
CB-6AS
CB-6N
CB-6S
CB-10N
CB-10S
CB-7E
CB-7W
DI-8
CB-9E
CB-9W
JB-C
JB-M
NEW 30" RCP BESIDE
EXISTING 36" RCP
HEADWALL EXTENSION
DUNMORE STREET
PRUITT LANE
ELLERY COURT
210
214
218
211
215
CHURCH
MILL SHOPS
COBLE BRANCH  (FLOW EAST)
11+00
12+00
13+00
14+00
15+00
16+00
17+00
18+00
19+00
20+00
21+00
22+00
SHEET 3
SHEET 4
SHEET 5
SHEET 6
SHEET 7
N
0
60
120
180
FEET
LEGEND
New storm pipe
New structure, throat in red
Existing storm pipe
Sanitary sewer, manhole
Water main
Gas main
Storm easement
Right of way
Existing grade (profile)
10-year HGL (profile)
SHEET INDEX
1
COVER, NOTES AND LAYOUT
2
STRUCTURE AND PIPE SCHEDULES
3
DUNMORE STREET TRUNK, STA 11+50 TO 15+50
4
DUNMORE STREET TRUNK, STA 15+50 TO 19+70
5
PRUITT LANE BRANCH
6
ELLERY COURT BRANCH, MILL AND CHURCH STUBS
7
OUTFALL TO COBLE BRANCH
8
DETAILS AND ORDER OF WORK
QUANTITIES
15" RCP, ASTM C76 Class III, Wall B
636 LF
18" RCP, ASTM C76 Class III, Wall B
311 LF
24" RCP, ASTM C76 Class III, Wall B
229 LF
30" RCP, ASTM C76 Class III, Wall B
542 LF
29"x45" HERCP, ASTM C507 Class HE-III
180 LF
Curb inlets, 8 ft throat
9 EA
Curb inlets, 12 ft throat
10 EA
Grate inlet DI-8, 3 ft x 3 ft
1 EA
Junction boxes (JB-3, JB-C, JB-M)
3 EA
Headwall extension
1 EA
Clean existing 36 in, grout one joint
308 LF
Pipe lengths are net, inside face to inside face. Add for joint laying lengths and waste.
GENERAL NOTES
1.
All elevations are NAVD 88. Horizontal is NC State Plane NAD 83 (2011), US survey feet. Stations and offsets are from the Dunmore Street survey
centerline; L is north, R is south.
2.
Base mapping: Long Creek Surveying, job 26-118, May 2026. Sewer lines are drawn straight between manholes from 1987 record sheets, with
record elevations lowered 0.82 ft to NAVD 88.
3.
Pipe: ASTM C76 Class III, Wall B, or ASTM C507 Class HE-III where shown. Rubber gasket joints. Lengths on profiles are inside face to inside face
of structures.
4.
Curb inlets: Town Standard Detail 4.12, throat length as scheduled, 6 in throat above gutter line, 2 in depression. Station is the box center, except
CB-6S where it is the low point.
5.
Street grades, curb lines and the gutter low point do not change. Saw cut and patch pavement, and replace curb and walk to match existing.
6.
Box sizes are minimum inside dimensions for the pipes shown. Precaster to submit shop drawings. Openings to suit the pipe outside diameter.
Shape the floor of every box to the outgoing invert.
7.
Call NC 811 before digging. House water, gas and sewer services, irrigation, and private drains from 210 and 214 Dunmore were not located by the
survey.
8.
Support the 8 in clay sewer where uncovered and call Upper Coble Sewer District before backfill (P. Luna, June 3, 2026).
9.
Grout and abandon all old storm pipe in Dunmore upstream of box E-1. Its location is not on record. Expect to meet it in the trunk trench.
10. Minimum cover is 2.0 ft to the outside top of pipe in streets and easements.
HOLD POINTS: H1 AND H2 BEFORE ORDERING "HOLD" ITEMS (SHEET 2). THE REST BEFORE LAYING THE PIPE.
H1.
Test hole the 8 in clay sewer at Dunmore 17+61, 17 R. Outside bottom must be at 639.28 or higher for 1.0 ft clear. Expected 639.50.
H2.
Open and clean box E-1. Confirm the 36 in invert at 635.00.
H3.
Test hole the 12 in interceptor at 18+57, 287 R. Outside top must be at 632.70 or lower. Expected 632.42.
H4.
Test hole the gas main at 15+50, 26 R. Outside bottom must be at 642.00 or higher. Expected 642.70.
H5.
Confirm both stub inverts and the 8 in water main at 14+16, 24 L when uncovered.
DESIGN BASIS
Town of Kellam Mills Storm Drainage Design Standards, October 2024, with HEC-22 where the Town standards are silent. No variances.
Pipes: 10-year storm, full-flow capacity, n = 0.013. Inlets: 4.0 in/hr, spread 8.0 ft maximum from face of curb.
Flow at the low point: 51.4 cfs in the 10-year storm, 62.9 cfs in the 100-year storm.
HGL shown on the profiles is the higher of two cases: 10-year storm on the 5-year creek (tailwater 639.00) and 5-year storm on the 10-year creek
(tailwater 639.57).
100-year water at the low point stays at or below 643.50. Lowest adjacent floor is 644.20 at 214 Dunmore.
Calculations: Dunmore_storm_drain_calcs.xlsx, same date.

--- page 2 of 8 ---
TUCKASEEGEE SITE & UTILITY CO.
Charlotte, North Carolina
For: Town of Kellam Mills, Public Works Department, Engineering Division
Designed by: ________________
Checked by: ________________
Sealed by: ________________
DUNMORE STREET STORM DRAIN
STRUCTURE AND PIPE SCHEDULES
Kellam Mills, North Carolina
Date: June 11, 2026
Not to scale
REVIEW SET
Not for construction until sealed
and accepted by the Town
SHEET
2 of 8
STRUCTURE SCHEDULE
ID
TYPE
DUNMORE
STATION
OFFSET
(FT)
NORTHING
EASTING
TOP ELEV.
THROAT
(FT)
THROAT
LIMITS
INSIDE, ALONG x
ACROSS ST. (FT)
INVERTS IN
INVERT
OUT
DEPTH
(FT)
ORDER
REMARKS
CB-1N
Curb inlet
11+50
17 L
563388.07
1421850.49
654.25 gutter
12
11+44 to 11+56
5 x 4
none
650.65
3.60
OK
CB-1S
Curb inlet
11+50
17 R
563354.69
1421844.00
654.24 gutter
12
11+44 to 11+56
5 x 4
650.31 15" from CB-1N
650.21
4.03
OK
CB-2N
Curb inlet
13+75
17 L
563345.14
1422071.35
648.17 gutter
12
13+64 to 13+76
5 x 4
none
644.57
3.60
OK
throat runs upstream of box, clear of Pruitt return
CB-2S
Curb inlet
13+75
17 R
563311.76
1422064.87
648.17 gutter
12
13+69 to 13+81
5 x 4
643.70 15" from CB-1S; 644.23 15" from CB-2N
643.45
4.72
OK
JB-3
Junction box
14+10
17 R
563305.08
1422099.22
648.02 lid
5 x 4
642.95 18" from CB-2S; 638.75 24" from CB-7E
638.25
9.77
OK
lid flush with walk
CB-4N
Curb inlet
15+50
17 L
563311.74
1422243.14
645.79 gutter
8
15+46 to 15+54
5 x 4
none
642.20
3.59
OK
CB-4S
Curb inlet
15+50
17 R
563278.37
1422236.65
645.79 gutter
12
15+44 to 15+56
5 x 4
636.85 30" from JB-3; 641.86 15" from CB-4N; 639.20 15" from JB-C
636.75
9.04
OK
CB-5AS
Curb inlet
15+84
17 R
563271.88
1422270.03
645.42 gutter
8
15+80 to 15+88
5 x 4
636.57 30" from CB-4S
636.57
8.85
OK
ADDED, upstream of Ellery return
CB-5N
Curb inlet
16+60
17 L
563290.76
1422351.12
644.58 gutter
8
16+56 to 16+64
5 x 4
none
640.98
3.60
OK
CB-5S
Curb inlet
16+60
17 R
563257.38
1422344.63
644.58 gutter
12
16+58 to 16+70
5 x 6
636.15 30" from CB-5AS; 637.85 24" from CB-9E; 640.64 15" from CB-5N
636.04
8.54
HOLD
throat runs downstream of Ellery return
CB-6AN
Curb inlet
17+95
17 L
563265.00
1422483.64
643.18 gutter
8
17+91 to 17+99
5 x 4
none
639.63
3.55
OK
ADDED, flanker to low point
CB-6AS
Curb inlet
17+95
17 R
563231.62
1422477.15
643.18 gutter
8
17+91 to 17+99
5 x 6
635.30 29x45 from CB-5S; 639.29 15" from CB-6AN
635.30
7.88
HOLD
ADDED, flanker to low point, on trunk
CB-6N
Curb inlet
18+50
17 L
563254.50
1422537.63
643.00 gutter
12
18+44 to 18+56
5 x 4
none
639.45
3.55
OK
low point
CB-6S
Curb inlet
18+50
17 R
563221.13
1422531.14
643.00 gutter
12
18+47 to 18+59
12 x 6
635.00 29x45 from CB-6AS; 639.11 15" from CB-6N; 638.61 15" from CB-10S
635.00
8.00
HOLD
low point, replaces ex box E-1; box runs 18+47 to 18+59
CB-10N
Curb inlet
19+70
17 L
563231.61
1422655.42
643.85 gutter
8
19+66 to 19+74
5 x 4
none
640.25
3.60
OK
CB-10S
Curb inlet
19+70
17 R
563198.23
1422648.94
643.85 gutter
12
19+64 to 19+76
5 x 4
639.91 15" from CB-10N
639.81
4.04
OK
CB-7E
Curb inlet
14+22
60 L
563378.38
1422125.70
648.45 gutter
12
centered
4 x 5
641.20 18" from DI-8; 644.59 15" from CB-7W
639.70
8.75
OK
Pruitt Ln; gutter from survey (concept showed 648.36)
CB-7W
Curb inlet
13+96
60 L
563383.34
1422100.17
648.45 gutter
8
centered
4 x 5
none
644.85
3.60
OK
Pruitt Ln; gutter from survey (concept showed 648.36)
DI-8
Grate inlet 3x3
14+34
345 L
563655.85
1422191.85
652.60 grate
3 x 3
none
648.00
4.60
OK
replaces ex 2x2; min 5.0 sf clear opening
CB-9E
Curb inlet
16+38
85.6 R
563194.24
1422309.95
646.39 gutter
8
centered
4 x 5
642.53 15" from CB-9W; 639.10 24" from JB-M
639.00
7.39
OK
Ellery Ct
CB-9W
Curb inlet
16+12
85.6 R
563199.20
1422284.42
646.38 gutter
8
centered
4 x 5
none
642.79
3.59
OK
Ellery Ct
JB-C
Junction box
15+50
77 R
563219.47
1422225.20
647.60 lid
4 x 4
641.70 ex 15" church stub
641.60
6.00
OK
ADDED at church stub, change of slope
JB-M
Junction box
17+00
157.6 R
563111.73
1422357.07
647.10 lid
4 x 4
640.90 ex 24" mill stub
640.80
6.30
OK
ADDED at mill stub, replaces cleanout box; bolt-down lid
HW
Headwall extension
18+50 / 18+56.75
327 R
562916.82
1422471.99
639.20 wall
633.85 ex 36"; 633.85 new 30"
5.35
HOLD
Coordinates are at the existing pipe. See sheet 8
PIPE SCHEDULE
NO.
FROM
TO
SIZE
CLASS
LENGTH
C-C (FT)
LENGTH TO
ORDER (FT)
INVERT
UP
INVERT
DOWN
SLOPE
(%)
Q10
(CFS)
CAPACITY
(CFS)
PROFILE
SHEET
ORDER
1
CB-1N
CB-1S
15" RCP
III
34.0
30.0
650.65
650.31
1.00
2.3
6.5
sched.
OK
2
CB-1S
CB-2S
15" RCP
III
225.0
220.0
650.21
643.70
2.89
4.6
11.0
3
OK
3
CB-2N
CB-2S
15" RCP
III
34.0
30.0
644.57
644.23
1.00
2.0
6.5
sched.
OK
4
CB-2S
JB-3
18" RCP
III
35.0
30.0
643.45
642.95
1.43
8.9
12.6
3
OK
5
DI-8
CB-7E
18" RCP
III
285.2
281.2
648.00
641.20
2.38
11.7
16.2
5
OK
6
CB-7W
CB-7E
15" RCP
III
26.0
22.0
644.85
644.59
1.00
1.6
6.5
sched.
OK
7
CB-7E
JB-3
24" RCP
III
77.9
73.4
639.70
638.75
1.22
13.7
25.0
5
OK
8
JB-3
CB-4S
30" RCP
III
140.0
135.0
638.25
636.85
1.00
19.0
41.0
3
OK
9
CB-4N
CB-4S
15" RCP
III
34.0
30.0
642.20
641.86
1.00
1.5
6.5
sched.
OK
10
JB-C
CB-4S
15" RCP
III
60.0
56.0
641.60
639.20
4.00
4.4
12.9
6
OK
11
CB-4S
CB-5AS
30" RCP
III
34.0
29.0
636.75
636.57
0.54
25.7
30.3
4
OK
12
CB-5AS
CB-5S
30" RCP
III
76.0
71.0
636.57
636.15
0.55
26.3
30.3
4
OK
13
CB-9W
CB-9E
15" RCP
III
26.0
22.0
642.79
642.53
1.00
1.2
6.5
sched.
OK
14
JB-M
CB-9E
24" RCP
III
95.0
89.3
640.80
639.10
1.79
18.0
30.3
6
OK
15
CB-9E
CB-5S
24" RCP
III
72.0
66.3
639.00
637.85
1.60
19.6
28.6
6
OK
16
CB-5N
CB-5S
15" RCP
III
34.0
29.0
640.98
640.64
1.00
1.6
6.5
sched.
OK
17
CB-5S
CB-6AS
29"x45" HERCP
HE-III
135.0
130.0
636.04
635.30
0.55
45.6
51.1
4
HOLD
18
CB-6AN
CB-6AS
15" RCP
III
34.0
29.0
639.63
639.29
1.00
0.8
6.5
sched.
OK
19
CB-6AS
CB-6S
29"x45" HERCP
HE-III
55.0
49.5
635.30
635.00
0.55
46.8
50.9
4
HOLD
20
CB-6N
CB-6S
15" RCP
III
34.0
29.0
639.45
639.11
1.00
1.0
6.5
sched.
OK
21
CB-10N
CB-10S
15" RCP
III
34.0
30.0
640.25
639.91
1.00
1.4
6.5
sched.
OK
22
CB-10S
CB-6S
15" RCP
III
120.0
108.5
639.81
638.61
1.00
2.9
6.5
4
OK
23A
CB-6S
HW
Ex 36" RCP
existing
310.0
635.00
633.85
0.37
31.8
40.6
7
23B
CB-6S
HW
30" RCP
III
310.0
307.0
635.00
633.85
0.37
19.6
25.0
7
OK
UTILITY CROSSINGS, 1.0 FT MINIMUM
LOCATION
UTILITY
OUTSIDE
STORM
OUTSIDE
CLEAR
(FT)
REMARKS
Trunk 29"x45" under 8" clay sewer, 17+61, 17 R
639.50 bottom
638.28
1.22
Record, test hole first (H1)
Ex 36" over 12" DIP interceptor, 18+50, 286 R
632.45 top
633.67
1.22
Record
New 30" over 12" DIP interceptor, 18+57, 287 R
632.42 top
633.71
1.29
Record, test hole first (H3)
Pruitt 24" under 8" DIP water, 14+16, 24 L
642.66 bottom
641.51
1.16
TH-1
Ellery 24" under 4" gas, 16+57, 26 R
641.52 bottom
640.25
1.27
TH-3
Ex 36" under 4" gas, 18+50, 26 R
639.98 bottom
638.30
1.68
TH-2
New 30" under 4" gas, 18+57, 26 R
639.98 bottom
637.76
2.22
TH-2
Church 15" under 4" gas, 15+50, 26 R
642.70 bottom
641.00
1.70
Estimated, test hole first (H4)
NOTES
ORDER column: OK = size and inverts do not depend on a field check. Order once the set is sealed and the Town accepts it. HOLD = wait for hold points H1 and H2 on sheet 1, and for the headwall
structural detail.
JB-C and JB-M may need their depth adjusted when the stubs are uncovered. Order the bases with cast-in-field openings.
Throat limits are gutter stations. CB-2N runs upstream of its box and CB-5S runs downstream, to stay clear of the curb returns at Pruitt Lane and Ellery Court.
CB-6S station is the gutter low point and the existing pipe. The box itself runs from 18+47 to 18+59 so both outfall pipes leave square.
Pipe 23A stays in service. Clean the full length and grout the joint 212.3 ft up from the headwall, from the inside.
Set curb inlet throats to existing gutter line and curb height. Set lids flush.

--- page 3 of 8 ---
TUCKASEEGEE SITE & UTILITY CO.
Charlotte, North Carolina
For: Town of Kellam Mills, Public Works Department, Engineering Division
Designed by: ________________
Checked by: ________________
Sealed by: ________________
DUNMORE STREET STORM DRAIN
DUNMORE STREET TRUNK, STA 11+50 TO 15+50
Kellam Mills, North Carolina
Date: June 11, 2026
Horizontal: 1 in = 20 ft
Vertical: 1 in = 2 ft
Full size sheet 22 x 34
REVIEW SET
Not for construction until sealed
and accepted by the Town
SHEET
3 of 8
636
636
638
638
640
640
642
642
644
644
646
646
648
648
650
650
652
652
654
654
656
656
658
658
660
660
11+50
12+00
12+50
13+00
13+50
14+00
14+50
15+00
15+50
11+50
12+00
12+50
13+00
13+50
14+00
14+50
15+00
15+50
CB-1N
11+50, 17 L
12 FT THROAT
CB-1S
11+50, 17 R
12 FT THROAT
CB-2N
13+75, 17 L
12 FT THROAT
CB-2S
13+75, 17 R
12 FT THROAT
JB-3
14+10, 17 R
CB-7E
14+22, 60 L
12 FT THROAT
CB-7W
13+96, 60 L
8 FT THROAT
CB-4N
15+50, 17 L
8 FT THROAT
CB-4S
15+50, 17 R
12 FT THROAT
PIPE 2: 15" RCP
PIPE 8: 30" RCP
DUNMORE STREET
PRUITT LN
8" DIP WATER
4" STEEL GAS
RIGHT OF WAY
PIPE 1
PIPE 3
PIPE 9
PIPE 4: 18"
PIPE 7: 24", SEE SHEET 5
N
0
20
40
60
80
FEET
CONTINUED ON SHEET 4
CB-1S  CURB INLET, 12' THROAT
STA 11+50, 17 R
GUTTER 654.24
INV IN 650.31 (15" FROM CB-1N)
INV OUT 650.21
CB-2S  CURB INLET, 12' THROAT
STA 13+75, 17 R
GUTTER 648.17
INV IN 643.70 (15" FROM CB-1S)
INV IN 644.23 (15" FROM CB-2N)
INV OUT 643.45
JB-3  JUNCTION BOX
STA 14+10, 17 R
LID 648.02
INV IN 642.95 (18" FROM CB-2S)
INV IN 638.75 (24" FROM CB-7E)
INV OUT 638.25
CB-4S  CURB INLET, 12' THROAT
STA 15+50, 17 R
GUTTER 645.79
INV IN 636.85 (30" FROM JB-3)
INV IN 641.86 (15" FROM CB-4N)
INV IN 639.20 (15" FROM JB-C)
INV OUT 636.75
PIPE 2: 220 LF 15" RCP CL III @ 2.89%
Q10 4.6 / CAP 11.0 CFS
PIPE 8: 135 LF 30" RCP CL III @ 1.00%
Q10 19.0 / CAP 41.0 CFS
PIPE 4: 30 LF
18" RCP
CL III @ 1.43%
Q10 8.9
CAP 12.6
PIPE 11, SEE SHEET 4
10-YEAR HGL
EXISTING SOUTH GUTTER
PROFILE, DUNMORE TRUNK, 17 R
NOTES, THIS SHEET
Trunk follows the concept line, 17 ft right of centerline.
Profile ground is the surveyed south gutter line. The walk above the pipe is about 0.6 ft
higher.
Small circles in boxes are lateral pipes seen end on, drawn at their inverts. Vertical scale is
10 times the horizontal, so round pipe and box shapes look narrow.
CB-1S to CB-2S drops 6.5 ft at 2.9% to follow the street. Full-flow velocity is 9.0 ft/s.
JB-3 turns the Pruitt Lane flow into the trunk. Pipe 4 enters 4.7 ft above the floor. Shape the
floor for the turn from Pruitt Lane.
CB-2N throat runs from 13+64 to 13+76, ending at the Pruitt Lane curb return.
The water main is 24 ft left and does not cross the trunk on this sheet. It crosses pipe 7: see
sheet 5.
Pipes 1, 3 and 9 are 15 in cross connections, 30 LF each at 1.00%. See the pipe schedule.

--- page 4 of 8 ---
TUCKASEEGEE SITE & UTILITY CO.
Charlotte, North Carolina
For: Town of Kellam Mills, Public Works Department, Engineering Division
Designed by: ________________
Checked by: ________________
Sealed by: ________________
DUNMORE STREET STORM DRAIN
DUNMORE STREET TRUNK, STA 15+50 TO 19+70
Kellam Mills, North Carolina
Date: June 11, 2026
Horizontal: 1 in = 20 ft
Vertical: 1 in = 2 ft
Full size sheet 22 x 34
REVIEW SET
Not for construction until sealed
and accepted by the Town
SHEET
4 of 8
634
634
636
636
638
638
640
640
642
642
644
644
646
646
648
648
650
650
652
652
15+50
16+00
16+50
17+00
17+50
18+00
18+50
19+00
19+50
20+00
15+50
16+00
16+50
17+00
17+50
18+00
18+50
19+00
19+50
20+00
CB-4N
15+50, 17 L
8 FT THROAT
CB-4S
15+50, 17 R
12 FT THROAT
CB-5AS
15+84, 17 R
8 FT THROAT
CB-5N
16+60, 17 L
8 FT THROAT
CB-5S
16+60, 17 R
12 FT THROAT
CB-6AN
17+95, 17 L
8 FT THROAT
CB-6AS
17+95, 17 R
8 FT THROAT
CB-6N
18+50, 17 L
12 FT THROAT
CB-6S
18+50, 17 R
12 FT THROAT
CB-10N
19+70, 17 L
8 FT THROAT
CB-10S
19+70, 17 R
12 FT THROAT
CB-9E
16+38, 85.6 R
8 FT THROAT
CB-9W
16+12, 85.6 R
8 FT THROAT
JB-C
15+50, 77 R
PIPE 17: 29"x45" HERCP
PIPE 22: 15" RCP
DUNMORE STREET
ELLERY CT
210 DUNMORE
214 DUNMORE
218 DUNMORE
FFE 645.6
FFE 644.2
FFE 645.9
8" CLAY SEWER CROSSING
17+61, TEST HOLE FIRST (H1)
NEW 30" RCP (PIPE 23B)
SEE SHEET 7
EX 36" RCP TO REMAIN
(PIPE 23A)
20 FT STORM EASEMENT
8" DIP WATER
4" STEEL GAS
N
0
20
40
60
80
FEET
CB-4S  CURB INLET, 12' THROAT
STA 15+50, 17 R
GUTTER 645.79
INV IN 636.85 (30" FROM JB-3)
INV IN 641.86 (15" FROM CB-4N)
INV IN 639.20 (15" FROM JB-C)
INV OUT 636.75
CB-5AS  CURB INLET, 8' THROAT
STA 15+84, 17 R
GUTTER 645.42
INV IN 636.57 (30" FROM CB-4S)
INV OUT 636.57
CB-5S  CURB INLET, 12' THROAT
STA 16+60, 17 R
GUTTER 644.58
INV IN 636.15 (30" FROM CB-5AS)
INV IN 637.85 (24" FROM CB-9E)
INV IN 640.64 (15" FROM CB-5N)
INV OUT 636.04
CB-6AS  CURB INLET, 8' THROAT
STA 17+95, 17 R
GUTTER 643.18
INV IN 635.30 (29x45" FROM CB-5S)
INV IN 639.29 (15" FROM CB-6AN)
INV OUT 635.30
CB-6S  CURB INLET, 12' THROAT
STA 18+50, 17 R
GUTTER 643.00
INV IN 635.00 (29x45" FROM CB-6AS)
INV IN 639.11 (15" FROM CB-6N)
INV IN 638.61 (15" FROM CB-10S)
INV OUT 635.00 (EX 36" AND NEW 30")
CB-10S  CURB INLET, 12' THROAT
STA 19+70, 17 R
GUTTER 643.85
INV IN 639.91 (15" FROM CB-10N)
INV OUT 639.81
PIPE 11: 29 LF
30" RCP
CL III @ 0.54%
Q10 25.7
CAP 30.3
PIPE 12: 71 LF 30" RCP CL III @ 0.55%
Q10 26.3 / CAP 30.3 CFS
PIPE 17: 130 LF 29"x45" HERCP CL HE-III @ 0.55%
Q10 45.6 / CAP 51.1 CFS
PIPE 19: 49.5 LF
29"x45" HERCP CL HE-III
@ 0.55%, Q10 46.8 / CAP 50.9
PIPE 22: 108.5 LF 15" RCP CL III @ 1.00%
Q10 2.9 / CAP 6.5 CFS
EX 8" CLAY SEWER
INV 639.57 (RECORD), BOTTOM 639.50
CLEAR 1.22 FT. HOLD POINT H1
EX 36" AND NEW 30"
OUT, INV 635.00
SEE SHEET 7
10-YEAR HGL
EXISTING SOUTH GUTTER
PROFILE, DUNMORE TRUNK, 17 R
NOTES, THIS SHEET
The 29x45 elliptical pipe is there for one reason: to fit under the 8 in clay sewer at 17+61
and still drain to the 635.00 invert at the low point. A round 36 in pipe would come within 1 ft
of the sewer.
Do not order pipes 17 and 19 or boxes CB-5S, CB-6AS and CB-6S until H1 and H2 are
done.
CB-5AS is new. Without it, spread at CB-5S is over 8 ft from its own area alone.
CB-6AN and CB-6AS are new. They catch flow before the gutter flattens at the low point,
and give a second way in if the low point inlets clog.
CB-5S throat runs from 16+58 to 16+70, starting at the Ellery Court curb return.
CB-6S replaces box E-1 at the same place. The box is 12 ft long so the existing 36 in and
the new 30 in both leave square. See sheet 8.
Keep the existing 36 in pipe working until CB-6S and the new 30 in are ready.
Gutter across Ellery Court (15+92 to 16+58) is taken as centerline less 0.30 ft.
Pipes 9, 16, 18, 20 and 21 are 15 in cross connections. See the pipe schedule.

--- page 5 of 8 ---
TUCKASEEGEE SITE & UTILITY CO.
Charlotte, North Carolina
For: Town of Kellam Mills, Public Works Department, Engineering Division
Designed by: ________________
Checked by: ________________
Sealed by: ________________
DUNMORE STREET STORM DRAIN
PRUITT LANE BRANCH
Kellam Mills, North Carolina
Date: June 11, 2026
Horizontal: 1 in = 20 ft
Vertical: 1 in = 2 ft
Full size sheet 22 x 34
REVIEW SET
Not for construction until sealed
and accepted by the Town
SHEET
5 of 8
636
636
638
638
640
640
642
642
644
644
646
646
648
648
650
650
652
652
654
654
656
656
658
658
0+00
0+50
1+00
1+50
2+00
2+50
3+00
3+50
4+00
JB-3
14+10, 17 R
CB-7E
14+22, 60 L
12 FT THROAT
CB-7W
13+96, 60 L
8 FT THROAT
DI-8
14+34, 345 L
CB-2N
13+75, 17 L
12 FT THROAT
PRUITT LANE
DUNMORE ST
PIPE 5: 18" RCP
8" DIP WATER, 14+16, 24 L
TH-1 AT 14+10
PARK DITCH
N
0
20
40
60
80
FEET
JB-3  JUNCTION BOX
STA 14+10, 17 R
LID 648.02
INV IN 642.95 (18" FROM CB-2S)
INV IN 638.75 (24" FROM CB-7E)
INV OUT 638.25
CB-7E  CURB INLET, 12' THROAT
STA 14+22, 60 L
GUTTER 648.45
INV IN 641.20 (18" FROM DI-8)
INV IN 644.59 (15" FROM CB-7W)
INV OUT 639.70
DI-8  GRATE INLET 3X3
STA 14+34, 345 L
GRATE 652.60
INV OUT 648.00
PIPE 5: 281 LF 18" RCP CL III @ 2.38%
Q10 11.7 / CAP 16.2 CFS
PIPE 7: 73 LF 24" RCP CL III @ 1.22%
Q10 13.7 / CAP 25.0 CFS
8" DIP WATER, TH-1
BOTTOM 642.66
CLEAR 1.16 FT
10-YEAR HGL
EXISTING PRUITT LANE EAST GUTTER
PROFILE, PRUITT LANE BRANCH. STATION 0+00 = JB-3 (DUNMORE 14+10, 17 R)
NOTES, THIS SHEET
DI-8 replaces the existing 2 ft x 2 ft grate and picks up all of Kellam Park, 14.3 acres. Grate must have at least 5.0 sf of clear
opening. With half of it blocked, ponding is 0.8 ft in the 10-year storm and 1.3 ft in the 100-year storm, below the Pruitt Lane
gutter (654.16).
Existing grade on the profile is the surveyed east gutter from 0+47 to 3+45, then the ditch. It is drawn between survey shots
where the line crosses Dunmore Street.
CB-7E and CB-7W gutters are 648.45 by survey. The concept layout showed 648.36.
Pipe 7 passes under the water main. TH-1 was dug at 14+10. The crossing is 6 ft east of it, so the main is taken 0.13 ft lower to
follow the street. Expose it before laying pipe 7.
Pipe 6 is a 15 in connection from CB-7W to CB-7E, 22 LF at 1.00%. See the pipe schedule.
The park above DI-8 was not surveyed.
Keep one lane open on Pruitt Lane, or confirm a closure with the Town.

--- page 6 of 8 ---
TUCKASEEGEE SITE & UTILITY CO.
Charlotte, North Carolina
For: Town of Kellam Mills, Public Works Department, Engineering Division
Designed by: ________________
Checked by: ________________
Sealed by: ________________
DUNMORE STREET STORM DRAIN
ELLERY COURT BRANCH, MILL AND CHURCH STUBS
Kellam Mills, North Carolina
Date: June 11, 2026
Horizontal: 1 in = 20 ft
Vertical: 1 in = 2 ft
Full size sheet 22 x 34
REVIEW SET
Not for construction until sealed
and accepted by the Town
SHEET
6 of 8
634
634
636
636
638
638
640
640
642
642
644
644
646
646
648
648
650
650
652
652
0+00
0+50
1+00
1+50
CB-4S
15+50, 17 R
12 FT THROAT
CB-5AS
15+84, 17 R
8 FT THROAT
CB-5S
16+60, 17 R
12 FT THROAT
JB-C
15+50, 77 R
CB-9E
16+38, 85.6 R
8 FT THROAT
CB-9W
16+12, 85.6 R
8 FT THROAT
JB-M
17+00, 157.6 R
PIPE 10: 15" RCP
PIPE 15: 24" RCP
PIPE 14: 24" RCP
ELLERY COURT
DUNMORE STREET
EX 24" MILL STUB
EX 15" CHURCH STUB
CHURCH
RIGHT OF WAY
4" STEEL GAS
N
0
20
40
60
80
FEET
CB-5S  CURB INLET, 12' THROAT
STA 16+60, 17 R
GUTTER 644.58
INV IN 636.15 (30" FROM CB-5AS)
INV IN 637.85 (24" FROM CB-9E)
INV IN 640.64 (15" FROM CB-5N)
INV OUT 636.04
CB-9E  CURB INLET, 8' THROAT
STA 16+38, 85.6 R
GUTTER 646.39
INV IN 642.53 (15" FROM CB-9W)
INV IN 639.10 (24" FROM JB-M)
INV OUT 639.00
JB-M  JUNCTION BOX
STA 17+00, 157.6 R
LID 647.10
INV IN 640.90 (EX 24" STUB)
INV OUT 640.80
PIPE 15: 66 LF 24" RCP CL III @ 1.60%
Q10 19.6 / CAP 28.6 CFS
PIPE 14: 89 LF 24" RCP CL III @ 1.79%
Q10 18.0 / CAP 30.3 CFS
4" GAS, TH-3: BOTTOM 641.53
CLEAR 1.27 FT
10-YEAR HGL
EXISTING GRADE
PROFILE, ELLERY COURT BRANCH. STATION 0+00 = CB-5S (DUNMORE 16+60, 17 R)
634
634
636
636
638
638
640
640
642
642
644
644
646
646
648
648
650
650
652
652
0+00
0+50
CB-4S  CURB INLET, 12' THROAT
STA 15+50, 17 R
GUTTER 645.79
INV IN 636.85 (30" FROM JB-3)
INV IN 641.86 (15" FROM CB-4N)
INV IN 639.20 (15" FROM JB-C)
INV OUT 636.75
JB-C  JUNCTION BOX
STA 15+50, 77 R
LID 647.60
INV IN 641.70 (EX 15" STUB)
INV OUT 641.60
PIPE 10: 56 LF 15" RCP
CL III @ 4.00%
Q10 4.4 / CAP 12.9 CFS
4" GAS, ESTIMATED
BOTTOM 642.70
CLEAR 1.70 FT (H4)
10-YEAR HGL
PROFILE, CHURCH STUB. 0+00 = CB-4S (DUNMORE 15+50)
NOTES, THIS SHEET
Both stubs are picked up at their surveyed inverts: church 641.70, mill 640.90. New junction boxes JB-C and JB-M are needed because the new pipes are steeper than the stubs (Std 4.6).
JB-M replaces the mill cleanout box. JB-M and most of pipe 14 are on mill property. JB-C and most of pipe 10 are on church property. Get written permission from both owners before work starts. No easement is shown in the survey for either.
JB-M gets a bolt-down lid. In the 100-year storm the HGL comes up to about its lid (647.10). The mill shops floor is 648.60.
The gas main was test holed at Ellery Court (TH-3) but not at 15+50. Its top there is estimated at 2.72 ft below the gutter, from TH-2 and TH-3. Test hole before laying pipe 10.
Existing grade between CB-9E and the mill stub was not shot and is drawn straight. The church line uses the back of walk and the shot over the stub.
Pipe 13 is a 15 in connection from CB-9W to CB-9E, 22 LF at 1.00%. See the pipe schedule.

--- page 7 of 8 ---
TUCKASEEGEE SITE & UTILITY CO.
Charlotte, North Carolina
For: Town of Kellam Mills, Public Works Department, Engineering Division
Designed by: ________________
Checked by: ________________
Sealed by: ________________
DUNMORE STREET STORM DRAIN
OUTFALL TO COBLE BRANCH
Kellam Mills, North Carolina
Date: June 11, 2026
Horizontal: 1 in = 20 ft
Vertical: 1 in = 2 ft
Full size sheet 22 x 34
REVIEW SET
Not for construction until sealed
and accepted by the Town
SHEET
7 of 8
630
630
632
632
634
634
636
636
638
638
640
640
642
642
644
644
646
646
648
648
650
650
652
652
0 R
50 R
100 R
150 R
200 R
250 R
300 R
350 R
210 DUNMORE
FFE 645.6
214 DUNMORE (CRUZ)
FFE 644.2
CB-6S
18+50
PIPE 23B: NEW 30" RCP CL III
18+56.75, 12.75 FT FROM WEST EASEMENT LINE
PIPE 23A: EX 36" RCP TO REMAIN, 6.0 FT FROM WEST EASEMENT LINE
CLEAN, GROUT JOINT 212.3 FT FROM HEADWALL
GROUT THIS JOINT
TRENCH EDGE, BOXED, 6.1 FT WIDE
13.2 FT FROM 214 DUNMORE WALL
20 FT STORM EASEMENT, DB 5512 PG 318
12" DIP INTERCEPTOR
MH-21 TO MH-22
EXTEND HEADWALL
TO 18+62, SHEET 8
COBLE BRANCH
TOP OF MOUND 644.90 TO 645.00
RESTORE TO EXISTING GRADE
N
0
20
40
60
80
FEET
10-YEAR CREEK 639.57
5-YEAR CREEK 639.00
100-YEAR CREEK 641.20
CB-6S  CURB INLET, 12' THROAT
STA 18+50, 17 R
GUTTER 643.00
INV IN 635.00 (29x45" FROM CB-6AS)
INV IN 639.11 (15" FROM CB-6N)
INV IN 638.61 (15" FROM CB-10S)
INV OUT 635.00 (EX 36" AND NEW 30")
PIPE 23B: 307 LF 30" RCP CL III @ 0.37%, INV 635.00 TO 633.85
PIPE 23A: EX 36" RCP, SAME INVERTS (DASHED BEHIND)
TOGETHER: Q10 51.4 / CAP 65.6 CFS
4" STEEL GAS, TH-2, BOTTOM 639.98
CLEAR 2.22 FT TO NEW 30"
EX 12" DIP INTERCEPTOR, TOP 632.42 (RECORD)
CLEAR 1.29 FT TO NEW 30", 1.22 FT TO EX 36". H3
HEADWALL
INV OUT 633.85
TOP 639.20
10-YEAR HGL
EXISTING GROUND ON THE NEW PIPE LINE
COVER ON NEW 30" AT SEWER CROSSING 2.71 FT
LEAST COVER 2.56 FT NEW 30"
2.02 FT EX 36" (AT HEADWALL)
PROFILE, OUTFALL. OFFSETS RIGHT OF DUNMORE CENTERLINE
NOTES, THIS SHEET
The existing 36 in stays in service. It carries 40.6 cfs full, against a 10-year flow of 51.4 cfs, so the new 30 in goes beside it.
New pipe matches the existing inverts and slope (Std 4.3). Clear distance between pipes is 3.38 ft (Std 7.2: 3.0 ft). Do not let the new pipe drift west.
Trench stays inside the easement, 9.7 to 15.8 ft from its west line. Trench is 6 to 11 ft deep, deepest at the mound: use a trench box the full length. No laid-back slopes:
there is no room and no extra easement.
Work from the creek end up to the street, one pipe length at a time. Haul spoil out through the easement. Do not stockpile on the neighbors' side or over the existing
pipe. Check equipment loads on the existing pipe, which has 2.0 ft of cover near the headwall.
Give Ms. Cruz (214 Dunmore) early notice so she can move her plants. Photograph the fence, AC unit, foundation and crawl space before digging. Replace the fence.
Watch for private drain lines from 210 and 214, and the capped 8 in tap on the existing pipe 61 ft up from the headwall.
Put the mound back to its existing height (644.9 or higher). No overland relief is counted over it.
Both creek banks are in the mapped flood hazard area and the floodway limit is close to the top of the north bank. Do not start work on the headwall or bank until the
permits are confirmed.
Bank protection at the new outlet: Class B riprap, 18 in thick on filter fabric, from the headwall to the toe of bank (about 5 ft), 18+53.5 to 18+64. Keep it at existing grade
and out of the channel.
WEST LINE
EAST LINE
214
FFE 644.2
EX 36"
30"
6.0'
3.38' CLEAR
12.75'
13.2' TO HOUSE
6.1' TRENCH
SECTION ACROSS THE EASEMENT AT 62 R, WEST ON THE LEFT, 1 IN = 4 FT

--- page 8 of 8 ---
TUCKASEEGEE SITE & UTILITY CO.
Charlotte, North Carolina
For: Town of Kellam Mills, Public Works Department, Engineering Division
Designed by: ________________
Checked by: ________________
Sealed by: ________________
DUNMORE STREET STORM DRAIN
DETAILS AND ORDER OF WORK
Kellam Mills, North Carolina
Date: June 11, 2026
As noted
REVIEW SET
Not for construction until sealed
and accepted by the Town
SHEET
8 of 8
CB-6S LOW POINT BOX, PLAN
1 in = 3 ft
FACE OF CURB
12 FT THROAT, 18+47 TO 18+59
EX 36" RCP
INV 635.00
NEW 30" RCP
INV 635.00
29x45
IN 635.00
15" FROM CB-10S
IN 638.61
15" FROM CB-6N, IN 639.11
12' x 6' INSIDE
4" GAS, TOP 640.35
Reference station 18+50 is the gutter low point and the existing pipe. Trim the existing 36 in pipe square at the inside face. Floor at 635.00,
shaped to both outlets. Wall thickness is shown as 8 in; precaster to confirm.
CB-6S, SECTION LOOKING SOUTH AT THE OUTLET WALL
1 in = 3 ft
EX 36"
NEW 30"
GUTTER 643.00
100-YR POND 643.50
10-YR HGL 640.66
FLOOR AND INVERTS 635.00
EAST
WEST
HEADWALL EXTENSION, LOOKING NORTH FROM THE CREEK
1 in = 3 ft. Dimensions only: structural design to follow
EX 36"
30"
EASEMENT W
EASEMENT E
EXISTING WALL
NEW WALL, 8.5 FT
TOP 639.20
INVERTS 633.85
18+53.5
18+62
18+43
Existing wall runs 18+43 to 18+57. Remove the east 3.5 ft (dashed line is the existing end) and build new wall from 18+53.5 to 18+62, doweled to the existing wall.
The west 1 ft of the existing wall is outside the recorded easement. Leave it alone.
ORDER OF WORK
1.
Get the hold points on sheet 1 done: test holes, box E-1 opened and cleaned, stub inverts checked. Report results before ordering the HOLD items.
2.
Clean and re-inspect the existing 36 in pipe. Grout the joint 212.3 ft from the headwall.
3.
With permits in hand, extend the headwall and lay pipe 23B from the headwall up to the CB-6S site. Plug its upper end.
4.
Build CB-6S around the live 36 in pipe in dry weather, with a bypass pump standing by. Connect both outfall pipes the same day the old box comes out.
5.
Lay the trunk upstream from CB-6S: pipe 19, CB-6AS, pipe 17, CB-5S, and so on. Connect laterals as each box is set.
6.
Build the Ellery Court and Pruitt Lane branches and the stub connections. Keep both stubs draining at the end of every day.
7.
Open the new inlets as each length is finished. Keep the old street drains working until the new ones downstream are open.
8.
Grout and abandon the old pipe in Dunmore. Patch pavement, curb, walk and yards.
9.
After each storm during the job, check the low point. There is no overland way out of it, and the floor at 214 Dunmore is 1.2 ft above the gutter.
TRUNK UNDER THE 8 IN CLAY SEWER, DUNMORE 17+61, 17 R
1 in = 1.5 ft, section across the trunk looking east
GUTTER 643.49
29"x45" HERCP
CLASS HE-III
EX 8" CLAY SEWER, FLOW SOUTH
1.22 FT CLEAR
SEWER OUTSIDE BOTTOM 639.50
PIPE OUTSIDE TOP 638.28
PIPE INVERT 635.49
Sewer elevation is from the 1987 record inverts at MH-12 and MH-13, on an even grade, lowered 0.82 ft to NAVD 88. The District confirmed MH-13 by measuring down in 2019. MH-12 rim was raised after
1987, so do not measure down from it.
If the test hole finds the outside bottom below 639.28, stop and call the engineer. Do not lower the trunk: it cannot go below 635.00 at CB-6S.
Hold the clay pipe from above across the full trench width. Call the Sewer District before backfill.
```
