# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## M-4110\_Bay4\_pallet\_patterns\_and\_sizing.xlsx

[Open the file](output/M-4110_Bay4_pallet_patterns_and_sizing.xlsx) · Excel workbook, 269 KB

**Sheet: Summary**

| Bay 4 palletizer cell: patterns and sizing |   |   |   |   |
|---|---|---|---|---|
| Project 26-041. Goes with drawing M-4110 Rev A. Checked against ENG-STD-014 Rev C. Inches and pounds unless shown. |   |   |   |   |
| Result | C24, Line 1 | Q12, Line 2 | G4, Line 2 | Note |
| Cases per pallet | 80 | 64 | 45 | Weight limits Q12 and G4, height limits C24 |
| Layers x cases per layer | 4 x 20 | 8 x 8 | 5 x 9 | C24 and Q12 interlocked, G4 column stacked |
| Product weight, lb (max 2,500) | 2432 | 2252.8 | 2137.5 |   |
| Loaded height, in. (max 60) | 50.5 | 49.5 | 46.75 |   |
| Cases per pick | 2 | 1 | 1 |   |
| Picks per pallet | 40 | 64 | 45 |   |
| Carried mass, kg (max 110) | 70.6697 | 59.0577 | 64.6369 | Case load and gripper |
| Average robot cycle, s | 4.3181 | 4.1568 | 4.1855 | Over a full pallet |
| Least reach margin, mm | 27.2271 | 222.04 | 236.67 | To max or min radius |
| Robot utilization with C24 running (max 80%) |   | 0.5256 | 0.5278 | At 1.15 x rated rate |
| Buffer needed / on layout, in. | 193.1 / 198 | 219.0 / 222 | 171.0 / 222 | 15, 12 and 12 cases |
| Light curtain distance, in. | needs 28.5 | layout 33.0 | OK | Both stations |
| Standard clearances met | 21 of 21 |   | OK | Layout check sheet |
| For Thursday |   |   |   |   |
| Point | Detail |   |   | Who |
| Floor between the two lines | The buffers run from the wall to the fence, so the 74 in. strip between them has no way in except over a conveyor or through the cell. Drive cards and power are called for on the outside frames. Is a crossover needed for anything else? |   |   | Gerald |
| Way to the gate, HMI and panels | They are reached from the aisle past the south pallet stack. The path is 36 in. wide between the stack and the fence. Confirm it is wide enough with people working in the south corner. |   |   | Raymond, Gerald |
| North pallet stack | It stands 48 in. in from the aisle so the request station beside it stays in view. The lift drives in straight and stays off the walkway by 8 in. |   |   | Oscar |
| One lift for both lines | See Buffer. The lift is at the cell 22 to 27 min each hour, and each buffer covers one change only. If both pallets finish together the second line can stop. |   |   | Oscar |
| Two C24 cases in the gripper | The gripper photo-eye is at the center of the face, over the joint between the two cases. Plan to confirm the pick with the zone vacuum switches. Check with Tevlin. |   |   | Controls design |
| Models still to pick | Request/reset station, pallet-present sensor, side guides. |   |   | Controls design |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue = value taken from a source document or set by the layout. Black = calculated. Case sizes feed the place positions, but the arrangement and cases per layer are not re-solved. |   |   |   |   |   |   |   |   |   |   |   |
| Cases (Case\_and\_line\_data\_Bay4.xlsx) |   |   |   |   |   |   |   |   |   |   |   |
| Case code | Line | Length L | Width W | Height H | Max lb | Units / min | Units / case | Cases / pick | Layers | Station X | Station Y |
| C24 | 1 | 11.875 | 7.875 | 11.25 | 30.4 | 120 | 24 | 2 | 4 | 314 | 250 |
| Q12 | 2 | 17.25 | 13.125 | 5.5 | 35.2 | 48 | 12 | 1 | 8 | 314 | 130 |
| G4 | 2 | 13.25 | 13.25 | 8.25 | 47.5 | 16 | 4 | 1 | 5 | 314 | 130 |
| Pallet and warehouse |   |   |   |   |   | Robot Table 1, flange radius limits |   |   |   |   |   |
| Item | Value | Source |   |   |   | Flange height mm | Min radius mm | Max radius mm |   |   |   |
| Pallet length, east-west | 48 | Pallet limits |   |   |   | 400 | 1120 | 1950 |   |   |   |
| Pallet width, north-south | 40 | Pallet limits |   |   |   | 600 | 1000 | 2150 |   |   |   |
| Pallet height | 5.5 | Pallet limits |   |   |   | 800 | 900 | 2290 |   |   |   |
| Max loaded height, incl. pallet | 60 | Pallet limits |   |   |   | 1000 | 830 | 2370 |   |   |   |
| Max product weight, lb | 2500 | Pallet limits |   |   |   | 1200 | 790 | 2400 |   |   |   |
| Pallet change, min | 3 | Pallet change times |   |   |   | 1400 | 770 | 2390 |   |   |   |
|   |   |   |   |   |   | 1600 | 780 | 2330 |   |   |   |
| Gripper VG-2414-2Z |   |   |   |   |   | 1800 | 830 | 2220 |   |   |   |
| Item | Value | Source |   |   |   | 2000 | 920 | 2050 |   |   |   |
| Weight with plate and hoses, lb | 95 | Data sheet |   |   |   | 2200 | 1060 | 1800 |   |   |   |
| Flange face to case top | 14 | Data sheet |   |   |   |   |   |   |   |   |   |
| Pick dwell, s | 0.5 | Data sheet |   |   |   |   |   |   |   |   |   |
| Release dwell, s | 0.4 | Data sheet |   |   |   | Robot stop time |   |   |   |   |   |
| Rated load per zone, lb | 75 | Data sheet |   |   |   | Carried kg, up to | Stop time s |   |   |   |   |
| Rated load, both zones, lb | 140 | Data sheet |   |   |   | 40 | 0.29 |   |   |   |   |
| Height clearance under a carried case | 4 | Data sheet |   |   |   | 75 | 0.34 |   |   |   |   |
|   |   |   |   |   |   | 110 | 0.41 |   |   |   |   |
| Robot RP-110/2.4 |   |   |   |   |   |   |   |   |   |   |   |
| Item | Value | Source |   |   |   |   |   |   |   |   |   |
| Rated payload at flange, kg | 110 | Data sheet |   |   |   |   |   |   |   |   |   |
| Allowable inertia at axis 4, kg·m² | 55 | Data sheet |   |   |   |   |   |   |   |   |   |
| Rear swing radius, mm | 900 | Data sheet |   |   |   |   |   |   |   |   |   |
| Base plate, mm | 1000 | Data sheet |   |   |   |   |   |   |   |   |   |
| Highest point of arm, mm | 2950 | Data sheet |   |   |   |   |   |   |   |   |   |
| Cycle formula valid to, kg | 85 | Data sheet, section 4 |   |   |   |   |   |   |   |   |   |
| Layout (M-4110 Rev A) |   |   |   |   |   |   |   |   |   |   |   |
| Item | Value | Source |   |   |   |   |   |   |   |   |   |
| Robot axis X | 306 | Layout |   |   |   |   |   |   |   |   |   |
| Robot axis Y | 190 | Layout |   |   |   |   |   |   |   |   |   |
| Top of roller | 30 | M-4102 |   |   |   |   |   |   |   |   |   |
| Pick conveyor end stop X | 282 | Layout |   |   |   |   |   |   |   |   |   |
| Line 1 centerline Y | 246 | M-4102 |   |   |   |   |   |   |   |   |   |
| Line 2 centerline Y | 150 | M-4102 |   |   |   |   |   |   |   |   |   |
| End stop height above rollers, max | 4 | Assumed, give to conveyor vendor |   |   |   |   |   |   |   |   |   |
| Standard (ENG-STD-014 Rev C) |   |   |   |   |   |   |   |   |   |   |   |
| Item | Value | Source |   |   |   |   |   |   |   |   |   |
| Design rate factor | 1.15 | 2.1 |   |   |   |   |   |   |   |   |   |
| Max robot utilization | 0.8 | 2.2 |   |   |   |   |   |   |   |   |   |
| Approach speed K, in/s | 63 | 5.2 |   |   |   |   |   |   |   |   |   |
| Safety PLC and output response Tc, s | 0.045 | 5.2 |   |   |   |   |   |   |   |   |   |
| Light curtain response Tr, s | 0.018 | Appendix A |   |   |   |   |   |   |   |   |   |
| Light curtain sensitivity | 1.18 | Appendix A |   |   |   |   |   |   |   |   |   |
| mm per inch | 25.4 |   |   |   |   |   |   |   |   |   |   |
| kg per lb | 0.4536 |   |   |   |   |   |   |   |   |   |   |

**Sheet: C24**

| C24 pallet pattern, Line 1, station 1 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Place position = gripper center at the robot flange axis. Numbers in the pictures are the placing order within the layer. Red box = one pick of two cases. |   |   |   |   |   |   |   |   |   |   |   |   |
| Check |   |   | Value | Limit | Result |   |   |   |   |   |   |   |
| Cases per layer |   |   | 20 |   |   |   | 20 per layer is the most that fits without overhang. A fifth layer would be 61.75 in. and over the 60 in. limit. Pattern B is pattern A turned 180°, so the long rows cross the joints below. |   |   |   |   |   |
| Layers |   |   | 4 |   |   |   |   |   |   |   |   |   |
| Cases per pallet |   |   | 80 |   |   |   |   |   |   |   |   |   |
| Picks per pallet |   |   | 40 |   |   |   |   |   |   |   |   |   |
| Product weight, lb |   |   | 2432 | 2500 | OK |   |   |   |   |   |   |   |
| Loaded height, in. |   |   | 50.5 | 60 | OK |   |   |   |   |   |   |   |
| Weight with one more layer, lb |   |   | 3040 | 2500 | over |   |   |   |   |   |   |   |
| Height with one more layer, in. |   |   | 61.75 | 60 | over |   |   |   |   |   |   |   |
| Place positions |   |   |   |   |   |   |   |   |   |   |   |   |
| Pick | Layer | Pattern | Pick in layer | Cases | X on pallet, in. | Y on pallet, in. | Gripper angle ° | Case top above floor, in. | Flange above floor, in. | Robot X, mm | Robot Y, mm | Robot Z, mm |
| 1 | 1 | A | 1 | 2 | 43.6875 | 27.875 | 90 | 16.75 | 30.75 | 703.263 | 1724.03 | 781.05 |
| 2 | 1 | A | 2 | 2 | 35.8125 | 27.875 | 90 | 16.75 | 30.75 | 503.238 | 1724.03 | 781.05 |
| 3 | 1 | A | 3 | 2 | 27.9375 | 27.875 | 90 | 16.75 | 30.75 | 303.212 | 1724.03 | 781.05 |
| 4 | 1 | A | 4 | 2 | 20.0625 | 27.875 | 90 | 16.75 | 30.75 | 103.188 | 1724.03 | 781.05 |
| 5 | 1 | A | 5 | 2 | 12.1875 | 27.875 | 90 | 16.75 | 30.75 | -96.8375 | 1724.03 | 781.05 |
| 6 | 1 | A | 6 | 2 | 4.3125 | 27.875 | 90 | 16.75 | 30.75 | -296.863 | 1724.03 | 781.05 |
| 7 | 1 | A | 7 | 2 | 35.875 | 12.0625 | 0 | 16.75 | 30.75 | 504.825 | 1322.39 | 781.05 |
| 8 | 1 | A | 8 | 2 | 12.125 | 12.0625 | 0 | 16.75 | 30.75 | -98.425 | 1322.39 | 781.05 |
| 9 | 1 | A | 9 | 2 | 35.875 | 4.1875 | 0 | 16.75 | 30.75 | 504.825 | 1122.36 | 781.05 |
| 10 | 1 | A | 10 | 2 | 12.125 | 4.1875 | 0 | 16.75 | 30.75 | -98.425 | 1122.36 | 781.05 |
| 11 | 2 | B | 1 | 2 | 35.875 | 35.8125 | 0 | 28 | 42 | 504.825 | 1925.64 | 1066.8 |
| 12 | 2 | B | 2 | 2 | 12.125 | 35.8125 | 0 | 28 | 42 | -98.425 | 1925.64 | 1066.8 |
| 13 | 2 | B | 3 | 2 | 35.875 | 27.9375 | 0 | 28 | 42 | 504.825 | 1725.61 | 1066.8 |
| 14 | 2 | B | 4 | 2 | 12.125 | 27.9375 | 0 | 28 | 42 | -98.425 | 1725.61 | 1066.8 |
| 15 | 2 | B | 5 | 2 | 43.6875 | 12.125 | 90 | 28 | 42 | 703.263 | 1323.97 | 1066.8 |
| 16 | 2 | B | 6 | 2 | 35.8125 | 12.125 | 90 | 28 | 42 | 503.238 | 1323.97 | 1066.8 |
| 17 | 2 | B | 7 | 2 | 27.9375 | 12.125 | 90 | 28 | 42 | 303.212 | 1323.97 | 1066.8 |
| 18 | 2 | B | 8 | 2 | 20.0625 | 12.125 | 90 | 28 | 42 | 103.188 | 1323.97 | 1066.8 |
| 19 | 2 | B | 9 | 2 | 12.1875 | 12.125 | 90 | 28 | 42 | -96.8375 | 1323.97 | 1066.8 |
| 20 | 2 | B | 10 | 2 | 4.3125 | 12.125 | 90 | 28 | 42 | -296.863 | 1323.97 | 1066.8 |
| 21 | 3 | A | 1 | 2 | 43.6875 | 27.875 | 90 | 39.25 | 53.25 | 703.263 | 1724.03 | 1352.55 |
| 22 | 3 | A | 2 | 2 | 35.8125 | 27.875 | 90 | 39.25 | 53.25 | 503.238 | 1724.03 | 1352.55 |
| 23 | 3 | A | 3 | 2 | 27.9375 | 27.875 | 90 | 39.25 | 53.25 | 303.212 | 1724.03 | 1352.55 |
| 24 | 3 | A | 4 | 2 | 20.0625 | 27.875 | 90 | 39.25 | 53.25 | 103.188 | 1724.03 | 1352.55 |
| 25 | 3 | A | 5 | 2 | 12.1875 | 27.875 | 90 | 39.25 | 53.25 | -96.8375 | 1724.03 | 1352.55 |
| 26 | 3 | A | 6 | 2 | 4.3125 | 27.875 | 90 | 39.25 | 53.25 | -296.863 | 1724.03 | 1352.55 |
| 27 | 3 | A | 7 | 2 | 35.875 | 12.0625 | 0 | 39.25 | 53.25 | 504.825 | 1322.39 | 1352.55 |
| 28 | 3 | A | 8 | 2 | 12.125 | 12.0625 | 0 | 39.25 | 53.25 | -98.425 | 1322.39 | 1352.55 |
| 29 | 3 | A | 9 | 2 | 35.875 | 4.1875 | 0 | 39.25 | 53.25 | 504.825 | 1122.36 | 1352.55 |
| 30 | 3 | A | 10 | 2 | 12.125 | 4.1875 | 0 | 39.25 | 53.25 | -98.425 | 1122.36 | 1352.55 |
| 31 | 4 | B | 1 | 2 | 35.875 | 35.8125 | 0 | 50.5 | 64.5 | 504.825 | 1925.64 | 1638.3 |
| 32 | 4 | B | 2 | 2 | 12.125 | 35.8125 | 0 | 50.5 | 64.5 | -98.425 | 1925.64 | 1638.3 |
| 33 | 4 | B | 3 | 2 | 35.875 | 27.9375 | 0 | 50.5 | 64.5 | 504.825 | 1725.61 | 1638.3 |
| 34 | 4 | B | 4 | 2 | 12.125 | 27.9375 | 0 | 50.5 | 64.5 | -98.425 | 1725.61 | 1638.3 |
| 35 | 4 | B | 5 | 2 | 43.6875 | 12.125 | 90 | 50.5 | 64.5 | 703.263 | 1323.97 | 1638.3 |
| 36 | 4 | B | 6 | 2 | 35.8125 | 12.125 | 90 | 50.5 | 64.5 | 503.238 | 1323.97 | 1638.3 |
| 37 | 4 | B | 7 | 2 | 27.9375 | 12.125 | 90 | 50.5 | 64.5 | 303.212 | 1323.97 | 1638.3 |
| 38 | 4 | B | 8 | 2 | 20.0625 | 12.125 | 90 | 50.5 | 64.5 | 103.188 | 1323.97 | 1638.3 |
| 39 | 4 | B | 9 | 2 | 12.1875 | 12.125 | 90 | 50.5 | 64.5 | -96.8375 | 1323.97 | 1638.3 |
| 40 | 4 | B | 10 | 2 | 4.3125 | 12.125 | 90 | 50.5 | 64.5 | -296.863 | 1323.97 | 1638.3 |
| X and Y are from the southwest corner of the pallet: X along the 48 in. side (east), Y along the 40 in. side (north). |   |   |   |   |   |   |   |   |   |   |   |   |
| Gripper angle: 0 = the 24 in. side of the gripper runs along the 48 in. side of the pallet, same as at the pick. |   |   |   |   |   |   |   |   |   |   |   |   |
| Robot X, Y, Z: from axis 1 at floor level, X east (robot front), Y north. Nominal, to be taught and corrected at commissioning. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Q12**

| Q12 pallet pattern, Line 2, station 2 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Place position = gripper center at the robot flange axis. Numbers in the pictures are the placing order within the layer. |   |   |   |   |   |   |   |   |   |   |   |   |
| Check |   |   | Value | Limit | Result |   |   |   |   |   |   |   |
| Cases per layer |   |   | 8 |   |   |   | 8 per layer is the most that fits without overhang. Weight sets the count: nine layers pass on height (55 in.) but weigh 2,534 lb, 34 lb over the rack limit. A part ninth layer is not used. Pattern B is pattern A turned 180°. |   |   |   |   |   |
| Layers |   |   | 8 |   |   |   |   |   |   |   |   |   |
| Cases per pallet |   |   | 64 |   |   |   |   |   |   |   |   |   |
| Picks per pallet |   |   | 64 |   |   |   |   |   |   |   |   |   |
| Product weight, lb |   |   | 2252.8 | 2500 | OK |   |   |   |   |   |   |   |
| Loaded height, in. |   |   | 49.5 | 60 | OK |   |   |   |   |   |   |   |
| Weight with one more layer, lb |   |   | 2534.4 | 2500 | over |   |   |   |   |   |   |   |
| Height with one more layer, in. |   |   | 55 | 60 | fits |   |   |   |   |   |   |   |
| Place positions |   |   |   |   |   |   |   |   |   |   |   |   |
| Pick | Layer | Pattern | Pick in layer | Cases | X on pallet, in. | Y on pallet, in. | Gripper angle ° | Case top above floor, in. | Flange above floor, in. | Robot X, mm | Robot Y, mm | Robot Z, mm |
| 1 | 1 | A | 1 | 1 | 41.25 | 11.375 | 90 | 11 | 25 | 641.35 | -1743.08 | 635 |
| 2 | 1 | A | 2 | 1 | 41.25 | 28.625 | 90 | 11 | 25 | 641.35 | -1304.92 | 635 |
| 3 | 1 | A | 3 | 1 | 26.0625 | 6.875 | 0 | 11 | 25 | 255.588 | -1857.38 | 635 |
| 4 | 1 | A | 4 | 1 | 8.8125 | 6.875 | 0 | 11 | 25 | -182.562 | -1857.38 | 635 |
| 5 | 1 | A | 5 | 1 | 26.0625 | 20 | 0 | 11 | 25 | 255.588 | -1524 | 635 |
| 6 | 1 | A | 6 | 1 | 8.8125 | 20 | 0 | 11 | 25 | -182.562 | -1524 | 635 |
| 7 | 1 | A | 7 | 1 | 26.0625 | 33.125 | 0 | 11 | 25 | 255.588 | -1190.62 | 635 |
| 8 | 1 | A | 8 | 1 | 8.8125 | 33.125 | 0 | 11 | 25 | -182.562 | -1190.62 | 635 |
| 9 | 2 | B | 1 | 1 | 39.1875 | 6.875 | 0 | 16.5 | 30.5 | 588.962 | -1857.38 | 774.7 |
| 10 | 2 | B | 2 | 1 | 21.9375 | 6.875 | 0 | 16.5 | 30.5 | 150.812 | -1857.38 | 774.7 |
| 11 | 2 | B | 3 | 1 | 39.1875 | 20 | 0 | 16.5 | 30.5 | 588.962 | -1524 | 774.7 |
| 12 | 2 | B | 4 | 1 | 21.9375 | 20 | 0 | 16.5 | 30.5 | 150.812 | -1524 | 774.7 |
| 13 | 2 | B | 5 | 1 | 39.1875 | 33.125 | 0 | 16.5 | 30.5 | 588.962 | -1190.62 | 774.7 |
| 14 | 2 | B | 6 | 1 | 21.9375 | 33.125 | 0 | 16.5 | 30.5 | 150.812 | -1190.62 | 774.7 |
| 15 | 2 | B | 7 | 1 | 6.75 | 11.375 | 90 | 16.5 | 30.5 | -234.95 | -1743.08 | 774.7 |
| 16 | 2 | B | 8 | 1 | 6.75 | 28.625 | 90 | 16.5 | 30.5 | -234.95 | -1304.92 | 774.7 |
| 17 | 3 | A | 1 | 1 | 41.25 | 11.375 | 90 | 22 | 36 | 641.35 | -1743.08 | 914.4 |
| 18 | 3 | A | 2 | 1 | 41.25 | 28.625 | 90 | 22 | 36 | 641.35 | -1304.92 | 914.4 |
| 19 | 3 | A | 3 | 1 | 26.0625 | 6.875 | 0 | 22 | 36 | 255.588 | -1857.38 | 914.4 |
| 20 | 3 | A | 4 | 1 | 8.8125 | 6.875 | 0 | 22 | 36 | -182.562 | -1857.38 | 914.4 |
| 21 | 3 | A | 5 | 1 | 26.0625 | 20 | 0 | 22 | 36 | 255.588 | -1524 | 914.4 |
| 22 | 3 | A | 6 | 1 | 8.8125 | 20 | 0 | 22 | 36 | -182.562 | -1524 | 914.4 |
| 23 | 3 | A | 7 | 1 | 26.0625 | 33.125 | 0 | 22 | 36 | 255.588 | -1190.62 | 914.4 |
| 24 | 3 | A | 8 | 1 | 8.8125 | 33.125 | 0 | 22 | 36 | -182.562 | -1190.62 | 914.4 |
| 25 | 4 | B | 1 | 1 | 39.1875 | 6.875 | 0 | 27.5 | 41.5 | 588.962 | -1857.38 | 1054.1 |
| 26 | 4 | B | 2 | 1 | 21.9375 | 6.875 | 0 | 27.5 | 41.5 | 150.812 | -1857.38 | 1054.1 |
| 27 | 4 | B | 3 | 1 | 39.1875 | 20 | 0 | 27.5 | 41.5 | 588.962 | -1524 | 1054.1 |
| 28 | 4 | B | 4 | 1 | 21.9375 | 20 | 0 | 27.5 | 41.5 | 150.812 | -1524 | 1054.1 |
| 29 | 4 | B | 5 | 1 | 39.1875 | 33.125 | 0 | 27.5 | 41.5 | 588.962 | -1190.62 | 1054.1 |
| 30 | 4 | B | 6 | 1 | 21.9375 | 33.125 | 0 | 27.5 | 41.5 | 150.812 | -1190.62 | 1054.1 |
| 31 | 4 | B | 7 | 1 | 6.75 | 11.375 | 90 | 27.5 | 41.5 | -234.95 | -1743.08 | 1054.1 |
| 32 | 4 | B | 8 | 1 | 6.75 | 28.625 | 90 | 27.5 | 41.5 | -234.95 | -1304.92 | 1054.1 |
| 33 | 5 | A | 1 | 1 | 41.25 | 11.375 | 90 | 33 | 47 | 641.35 | -1743.08 | 1193.8 |
| 34 | 5 | A | 2 | 1 | 41.25 | 28.625 | 90 | 33 | 47 | 641.35 | -1304.92 | 1193.8 |
| 35 | 5 | A | 3 | 1 | 26.0625 | 6.875 | 0 | 33 | 47 | 255.588 | -1857.38 | 1193.8 |
| 36 | 5 | A | 4 | 1 | 8.8125 | 6.875 | 0 | 33 | 47 | -182.562 | -1857.38 | 1193.8 |
| 37 | 5 | A | 5 | 1 | 26.0625 | 20 | 0 | 33 | 47 | 255.588 | -1524 | 1193.8 |
| 38 | 5 | A | 6 | 1 | 8.8125 | 20 | 0 | 33 | 47 | -182.562 | -1524 | 1193.8 |
| 39 | 5 | A | 7 | 1 | 26.0625 | 33.125 | 0 | 33 | 47 | 255.588 | -1190.62 | 1193.8 |
| 40 | 5 | A | 8 | 1 | 8.8125 | 33.125 | 0 | 33 | 47 | -182.562 | -1190.62 | 1193.8 |
| 41 | 6 | B | 1 | 1 | 39.1875 | 6.875 | 0 | 38.5 | 52.5 | 588.962 | -1857.38 | 1333.5 |
| 42 | 6 | B | 2 | 1 | 21.9375 | 6.875 | 0 | 38.5 | 52.5 | 150.812 | -1857.38 | 1333.5 |
| 43 | 6 | B | 3 | 1 | 39.1875 | 20 | 0 | 38.5 | 52.5 | 588.962 | -1524 | 1333.5 |
| 44 | 6 | B | 4 | 1 | 21.9375 | 20 | 0 | 38.5 | 52.5 | 150.812 | -1524 | 1333.5 |
| 45 | 6 | B | 5 | 1 | 39.1875 | 33.125 | 0 | 38.5 | 52.5 | 588.962 | -1190.62 | 1333.5 |
| 46 | 6 | B | 6 | 1 | 21.9375 | 33.125 | 0 | 38.5 | 52.5 | 150.812 | -1190.62 | 1333.5 |
| 47 | 6 | B | 7 | 1 | 6.75 | 11.375 | 90 | 38.5 | 52.5 | -234.95 | -1743.08 | 1333.5 |

… (20 more rows in the original file)

**Sheet: G4**

| G4 pallet pattern, Line 2, station 2 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Place position = gripper center at the robot flange axis. Numbers in the pictures are the placing order within the layer. |   |   |   |   |   |   |   |   |   |   |   |   |
| Check |   |   | Value | Limit | Result |   |   |   |   |   |   |   |
| Cases per layer |   |   | 9 |   |   |   | 9 per layer is the most that fits without overhang. Weight sets the count: six layers pass on height (55 in.) but weigh 2,565 lb, 65 lb over the rack limit. A part sixth layer is not used. Square case, so layers are column stacked. |   |   |   |   |   |
| Layers |   |   | 5 |   |   |   |   |   |   |   |   |   |
| Cases per pallet |   |   | 45 |   |   |   |   |   |   |   |   |   |
| Picks per pallet |   |   | 45 |   |   |   |   |   |   |   |   |   |
| Product weight, lb |   |   | 2137.5 | 2500 | OK |   |   |   |   |   |   |   |
| Loaded height, in. |   |   | 46.75 | 60 | OK |   |   |   |   |   |   |   |
| Weight with one more layer, lb |   |   | 2565 | 2500 | over |   |   |   |   |   |   |   |
| Height with one more layer, in. |   |   | 55 | 60 | fits |   |   |   |   |   |   |   |
| Place positions |   |   |   |   |   |   |   |   |   |   |   |   |
| Pick | Layer | Pattern | Pick in layer | Cases | X on pallet, in. | Y on pallet, in. | Gripper angle ° | Case top above floor, in. | Flange above floor, in. | Robot X, mm | Robot Y, mm | Robot Z, mm |
| 1 | 1 | A | 1 | 1 | 37.25 | 6.75 | 0 | 13.75 | 27.75 | 539.75 | -1860.55 | 704.85 |
| 2 | 1 | A | 2 | 1 | 24 | 6.75 | 0 | 13.75 | 27.75 | 203.2 | -1860.55 | 704.85 |
| 3 | 1 | A | 3 | 1 | 10.75 | 6.75 | 0 | 13.75 | 27.75 | -133.35 | -1860.55 | 704.85 |
| 4 | 1 | A | 4 | 1 | 37.25 | 20 | 0 | 13.75 | 27.75 | 539.75 | -1524 | 704.85 |
| 5 | 1 | A | 5 | 1 | 24 | 20 | 0 | 13.75 | 27.75 | 203.2 | -1524 | 704.85 |
| 6 | 1 | A | 6 | 1 | 10.75 | 20 | 0 | 13.75 | 27.75 | -133.35 | -1524 | 704.85 |
| 7 | 1 | A | 7 | 1 | 37.25 | 33.25 | 0 | 13.75 | 27.75 | 539.75 | -1187.45 | 704.85 |
| 8 | 1 | A | 8 | 1 | 24 | 33.25 | 0 | 13.75 | 27.75 | 203.2 | -1187.45 | 704.85 |
| 9 | 1 | A | 9 | 1 | 10.75 | 33.25 | 0 | 13.75 | 27.75 | -133.35 | -1187.45 | 704.85 |
| 10 | 2 | A | 1 | 1 | 37.25 | 6.75 | 0 | 22 | 36 | 539.75 | -1860.55 | 914.4 |
| 11 | 2 | A | 2 | 1 | 24 | 6.75 | 0 | 22 | 36 | 203.2 | -1860.55 | 914.4 |
| 12 | 2 | A | 3 | 1 | 10.75 | 6.75 | 0 | 22 | 36 | -133.35 | -1860.55 | 914.4 |
| 13 | 2 | A | 4 | 1 | 37.25 | 20 | 0 | 22 | 36 | 539.75 | -1524 | 914.4 |
| 14 | 2 | A | 5 | 1 | 24 | 20 | 0 | 22 | 36 | 203.2 | -1524 | 914.4 |
| 15 | 2 | A | 6 | 1 | 10.75 | 20 | 0 | 22 | 36 | -133.35 | -1524 | 914.4 |
| 16 | 2 | A | 7 | 1 | 37.25 | 33.25 | 0 | 22 | 36 | 539.75 | -1187.45 | 914.4 |
| 17 | 2 | A | 8 | 1 | 24 | 33.25 | 0 | 22 | 36 | 203.2 | -1187.45 | 914.4 |
| 18 | 2 | A | 9 | 1 | 10.75 | 33.25 | 0 | 22 | 36 | -133.35 | -1187.45 | 914.4 |
| 19 | 3 | A | 1 | 1 | 37.25 | 6.75 | 0 | 30.25 | 44.25 | 539.75 | -1860.55 | 1123.95 |
| 20 | 3 | A | 2 | 1 | 24 | 6.75 | 0 | 30.25 | 44.25 | 203.2 | -1860.55 | 1123.95 |
| 21 | 3 | A | 3 | 1 | 10.75 | 6.75 | 0 | 30.25 | 44.25 | -133.35 | -1860.55 | 1123.95 |
| 22 | 3 | A | 4 | 1 | 37.25 | 20 | 0 | 30.25 | 44.25 | 539.75 | -1524 | 1123.95 |
| 23 | 3 | A | 5 | 1 | 24 | 20 | 0 | 30.25 | 44.25 | 203.2 | -1524 | 1123.95 |
| 24 | 3 | A | 6 | 1 | 10.75 | 20 | 0 | 30.25 | 44.25 | -133.35 | -1524 | 1123.95 |
| 25 | 3 | A | 7 | 1 | 37.25 | 33.25 | 0 | 30.25 | 44.25 | 539.75 | -1187.45 | 1123.95 |
| 26 | 3 | A | 8 | 1 | 24 | 33.25 | 0 | 30.25 | 44.25 | 203.2 | -1187.45 | 1123.95 |
| 27 | 3 | A | 9 | 1 | 10.75 | 33.25 | 0 | 30.25 | 44.25 | -133.35 | -1187.45 | 1123.95 |
| 28 | 4 | A | 1 | 1 | 37.25 | 6.75 | 0 | 38.5 | 52.5 | 539.75 | -1860.55 | 1333.5 |
| 29 | 4 | A | 2 | 1 | 24 | 6.75 | 0 | 38.5 | 52.5 | 203.2 | -1860.55 | 1333.5 |
| 30 | 4 | A | 3 | 1 | 10.75 | 6.75 | 0 | 38.5 | 52.5 | -133.35 | -1860.55 | 1333.5 |
| 31 | 4 | A | 4 | 1 | 37.25 | 20 | 0 | 38.5 | 52.5 | 539.75 | -1524 | 1333.5 |
| 32 | 4 | A | 5 | 1 | 24 | 20 | 0 | 38.5 | 52.5 | 203.2 | -1524 | 1333.5 |
| 33 | 4 | A | 6 | 1 | 10.75 | 20 | 0 | 38.5 | 52.5 | -133.35 | -1524 | 1333.5 |
| 34 | 4 | A | 7 | 1 | 37.25 | 33.25 | 0 | 38.5 | 52.5 | 539.75 | -1187.45 | 1333.5 |
| 35 | 4 | A | 8 | 1 | 24 | 33.25 | 0 | 38.5 | 52.5 | 203.2 | -1187.45 | 1333.5 |
| 36 | 4 | A | 9 | 1 | 10.75 | 33.25 | 0 | 38.5 | 52.5 | -133.35 | -1187.45 | 1333.5 |
| 37 | 5 | A | 1 | 1 | 37.25 | 6.75 | 0 | 46.75 | 60.75 | 539.75 | -1860.55 | 1543.05 |
| 38 | 5 | A | 2 | 1 | 24 | 6.75 | 0 | 46.75 | 60.75 | 203.2 | -1860.55 | 1543.05 |
| 39 | 5 | A | 3 | 1 | 10.75 | 6.75 | 0 | 46.75 | 60.75 | -133.35 | -1860.55 | 1543.05 |
| 40 | 5 | A | 4 | 1 | 37.25 | 20 | 0 | 46.75 | 60.75 | 539.75 | -1524 | 1543.05 |
| 41 | 5 | A | 5 | 1 | 24 | 20 | 0 | 46.75 | 60.75 | 203.2 | -1524 | 1543.05 |
| 42 | 5 | A | 6 | 1 | 10.75 | 20 | 0 | 46.75 | 60.75 | -133.35 | -1524 | 1543.05 |
| 43 | 5 | A | 7 | 1 | 37.25 | 33.25 | 0 | 46.75 | 60.75 | 539.75 | -1187.45 | 1543.05 |
| 44 | 5 | A | 8 | 1 | 24 | 33.25 | 0 | 46.75 | 60.75 | 203.2 | -1187.45 | 1543.05 |
| 45 | 5 | A | 9 | 1 | 10.75 | 33.25 | 0 | 46.75 | 60.75 | -133.35 | -1187.45 | 1543.05 |
| X and Y are from the southwest corner of the pallet: X along the 48 in. side (east), Y along the 40 in. side (north). |   |   |   |   |   |   |   |   |   |   |   |   |
| Gripper angle: 0 = the 24 in. side of the gripper runs along the 48 in. side of the pallet, same as at the pick. |   |   |   |   |   |   |   |   |   |   |   |   |

… (1 more rows in the original file)

**Sheet: Pick calc**

| Reach and cycle time for every pick |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Vendor radius limits, interpolated by flange height, and the vendor cycle formula (data sheet sections 2 and 4). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Travel height: the bottom of a carried case is kept 4 in. above the top of the layer being built, or above the pick end stop if that is higher. The empty return move uses the same height. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case code | Pick | Place radius, mm | Flange Z at place, mm | Min radius, mm | Max radius, mm | Flange Z in travel, mm | Min radius, mm | Max radius, mm | Margin to max reach, mm | Margin to min reach, mm | H one way, mm | V one way, mm | One move, s | Full cycle, s | In reach |
| C24 | 1 | 1861.95 | 781.05 | 909.475 | 2276.74 | 1606.55 | 781.638 | 2326.4 | 414.79 | 952.47 | 1642.42 | 1028.7 | 2.057 | 5.014 | OK |
| C24 | 2 | 1795.97 | 781.05 | 909.475 | 2276.74 | 1606.55 | 781.638 | 2326.4 | 480.764 | 886.495 | 1446.26 | 1028.7 | 1.9589 | 4.8179 | OK |
| C24 | 3 | 1750.49 | 781.05 | 909.475 | 2276.74 | 1606.55 | 781.638 | 2326.4 | 526.249 | 841.011 | 1251.33 | 1028.7 | 1.8615 | 4.6229 | OK |
| C24 | 4 | 1727.11 | 781.05 | 909.475 | 2276.74 | 1606.55 | 781.638 | 2326.4 | 549.625 | 817.635 | 1058.31 | 1028.7 | 1.765 | 4.4299 | OK |
| C24 | 5 | 1726.74 | 781.05 | 909.475 | 2276.74 | 1606.55 | 781.638 | 2326.4 | 549.992 | 817.268 | 868.45 | 1028.7 | 1.67 | 4.24 | OK |
| C24 | 6 | 1749.4 | 781.05 | 909.475 | 2276.74 | 1606.55 | 781.638 | 2326.4 | 527.338 | 839.922 | 684.411 | 1028.7 | 1.578 | 4.056 | OK |
| C24 | 7 | 1415.47 | 781.05 | 909.475 | 2276.74 | 1606.55 | 781.638 | 2326.4 | 861.264 | 505.996 | 1419.58 | 1028.7 | 1.9456 | 4.7912 | OK |
| C24 | 8 | 1326.05 | 781.05 | 909.475 | 2276.74 | 1606.55 | 781.638 | 2326.4 | 950.69 | 416.57 | 818.93 | 1028.7 | 1.6453 | 4.1905 | OK |
| C24 | 9 | 1230.67 | 781.05 | 909.475 | 2276.74 | 1606.55 | 781.638 | 2326.4 | 1046.07 | 321.194 | 1447.49 | 1028.7 | 1.9595 | 4.8191 | OK |
| C24 | 10 | 1126.67 | 781.05 | 909.475 | 2276.74 | 1606.55 | 781.638 | 2326.4 | 1150.07 | 217.195 | 866.41 | 1028.7 | 1.669 | 4.238 | OK |
| C24 | 11 | 1990.71 | 1066.8 | 816.64 | 2380.02 | 1606.55 | 781.638 | 2326.4 | 335.687 | 1174.07 | 1502.81 | 742.95 | 1.7967 | 4.4934 | OK |
| C24 | 12 | 1928.15 | 1066.8 | 816.64 | 2380.02 | 1606.55 | 781.638 | 2326.4 | 398.246 | 1111.51 | 955.977 | 742.95 | 1.5233 | 3.9466 | OK |
| C24 | 13 | 1797.94 | 1066.8 | 816.64 | 2380.02 | 1606.55 | 781.638 | 2326.4 | 528.458 | 981.3 | 1448.15 | 742.95 | 1.7694 | 4.4387 | OK |
| C24 | 14 | 1728.42 | 1066.8 | 816.64 | 2380.02 | 1606.55 | 781.638 | 2326.4 | 597.98 | 911.777 | 867.515 | 742.95 | 1.4791 | 3.8581 | OK |
| C24 | 15 | 1499.16 | 1066.8 | 816.64 | 2380.02 | 1606.55 | 781.638 | 2326.4 | 827.235 | 682.522 | 1617.48 | 742.95 | 1.854 | 4.6081 | OK |
| C24 | 16 | 1416.39 | 1066.8 | 816.64 | 2380.02 | 1606.55 | 781.638 | 2326.4 | 910.009 | 599.749 | 1417.88 | 742.95 | 1.7542 | 4.4085 | OK |
| C24 | 17 | 1358.25 | 1066.8 | 816.64 | 2380.02 | 1606.55 | 781.638 | 2326.4 | 968.146 | 541.612 | 1218.42 | 742.95 | 1.6545 | 4.209 | OK |
| C24 | 18 | 1327.99 | 1066.8 | 816.64 | 2380.02 | 1606.55 | 781.638 | 2326.4 | 998.408 | 511.35 | 1019.18 | 742.95 | 1.5549 | 4.0098 | OK |
| C24 | 19 | 1327.51 | 1066.8 | 816.64 | 2380.02 | 1606.55 | 781.638 | 2326.4 | 998.886 | 510.872 | 820.314 | 742.95 | 1.4555 | 3.8109 | OK |
| C24 | 20 | 1356.85 | 1066.8 | 816.64 | 2380.02 | 1606.55 | 781.638 | 2326.4 | 969.549 | 540.208 | 622.197 | 742.95 | 1.3564 | 3.6128 | OK |
| C24 | 21 | 1861.95 | 1352.55 | 774.745 | 2392.37 | 1739.9 | 814.975 | 2253.05 | 391.11 | 1046.97 | 1642.42 | 723.9 | 1.8538 | 4.6076 | OK |
| C24 | 22 | 1795.97 | 1352.55 | 774.745 | 2392.37 | 1739.9 | 814.975 | 2253.05 | 457.084 | 980.995 | 1446.26 | 723.9 | 1.7557 | 4.4115 | OK |
| C24 | 23 | 1750.49 | 1352.55 | 774.745 | 2392.37 | 1739.9 | 814.975 | 2253.05 | 502.569 | 935.511 | 1251.33 | 723.9 | 1.6583 | 4.2165 | OK |
| C24 | 24 | 1727.11 | 1352.55 | 774.745 | 2392.37 | 1739.9 | 814.975 | 2253.05 | 525.945 | 912.135 | 1058.31 | 723.9 | 1.5618 | 4.0235 | OK |
| C24 | 25 | 1726.74 | 1352.55 | 774.745 | 2392.37 | 1739.9 | 814.975 | 2253.05 | 526.312 | 911.768 | 868.45 | 723.9 | 1.4668 | 3.8336 | OK |
| C24 | 26 | 1749.4 | 1352.55 | 774.745 | 2392.37 | 1739.9 | 814.975 | 2253.05 | 503.658 | 934.422 | 684.411 | 723.9 | 1.3748 | 3.6496 | OK |
| C24 | 27 | 1415.47 | 1352.55 | 774.745 | 2392.37 | 1739.9 | 814.975 | 2253.05 | 837.584 | 600.496 | 1419.58 | 723.9 | 1.7424 | 4.3848 | OK |
| C24 | 28 | 1326.05 | 1352.55 | 774.745 | 2392.37 | 1739.9 | 814.975 | 2253.05 | 927.01 | 511.07 | 818.93 | 723.9 | 1.4421 | 3.7841 | OK |
| C24 | 29 | 1230.67 | 1352.55 | 774.745 | 2392.37 | 1739.9 | 814.975 | 2253.05 | 1022.39 | 415.694 | 1447.49 | 723.9 | 1.7563 | 4.4127 | OK |
| C24 | 30 | 1126.67 | 1352.55 | 774.745 | 2392.37 | 1739.9 | 814.975 | 2253.05 | 1126.39 | 311.695 | 866.41 | 723.9 | 1.4658 | 3.8316 | OK |
| C24 | 31 | 1990.71 | 1638.3 | 789.575 | 2308.93 | 2025.65 | 937.955 | 2017.94 | 27.2271 | 1052.76 | 1502.81 | 1009.65 | 1.9745 | 4.849 | OK |
| C24 | 32 | 1928.15 | 1638.3 | 789.575 | 2308.93 | 2025.65 | 937.955 | 2017.94 | 89.7862 | 990.196 | 955.977 | 1009.65 | 1.7011 | 4.3022 | OK |
| C24 | 33 | 1797.94 | 1638.3 | 789.575 | 2308.93 | 2025.65 | 937.955 | 2017.94 | 219.998 | 859.985 | 1448.15 | 1009.65 | 1.9472 | 4.7943 | OK |
| C24 | 34 | 1728.42 | 1638.3 | 789.575 | 2308.93 | 2025.65 | 937.955 | 2017.94 | 289.52 | 790.462 | 867.515 | 1009.65 | 1.6569 | 4.2137 | OK |
| C24 | 35 | 1499.16 | 1638.3 | 789.575 | 2308.93 | 2025.65 | 937.955 | 2017.94 | 518.775 | 561.207 | 1617.48 | 1009.65 | 2.0318 | 4.9637 | OK |
| C24 | 36 | 1416.39 | 1638.3 | 789.575 | 2308.93 | 2025.65 | 937.955 | 2017.94 | 601.548 | 478.434 | 1417.88 | 1009.65 | 1.932 | 4.7641 | OK |
| C24 | 37 | 1358.25 | 1638.3 | 789.575 | 2308.93 | 2025.65 | 937.955 | 2017.94 | 659.686 | 420.297 | 1218.42 | 1009.65 | 1.8323 | 4.5646 | OK |
| C24 | 38 | 1327.99 | 1638.3 | 789.575 | 2308.93 | 2025.65 | 937.955 | 2017.94 | 689.947 | 390.035 | 1019.18 | 1009.65 | 1.7327 | 4.3654 | OK |
| C24 | 39 | 1327.51 | 1638.3 | 789.575 | 2308.93 | 2025.65 | 937.955 | 2017.94 | 690.426 | 389.557 | 820.314 | 1009.65 | 1.6333 | 4.1665 | OK |
| C24 | 40 | 1356.85 | 1638.3 | 789.575 | 2308.93 | 2025.65 | 937.955 | 2017.94 | 661.089 | 418.893 | 622.197 | 1009.65 | 1.5342 | 3.9684 | OK |
| Q12 | 1 | 1857.32 | 635 | 982.5 | 2174.5 | 1460.5 | 773.025 | 2371.85 | 317.179 | 874.821 | 1640 | 1028.7 | 2.0558 | 5.0116 | OK |
| Q12 | 2 | 1454.01 | 635 | 982.5 | 2174.5 | 1460.5 | 773.025 | 2371.85 | 720.485 | 471.515 | 1498.15 | 1028.7 | 1.9849 | 4.8697 | OK |
| Q12 | 3 | 1874.88 | 635 | 982.5 | 2174.5 | 1460.5 | 773.025 | 2371.85 | 299.622 | 892.378 | 1372.42 | 1028.7 | 1.922 | 4.744 | OK |
| Q12 | 4 | 1866.33 | 635 | 982.5 | 2174.5 | 1460.5 | 773.025 | 2371.85 | 308.175 | 883.826 | 1060.84 | 1028.7 | 1.7662 | 4.4324 | OK |
| Q12 | 5 | 1545.28 | 635 | 982.5 | 2174.5 | 1460.5 | 773.025 | 2371.85 | 629.216 | 562.784 | 1197.37 | 1028.7 | 1.8345 | 4.569 | OK |
| Q12 | 6 | 1534.9 | 635 | 982.5 | 2174.5 | 1460.5 | 773.025 | 2371.85 | 639.604 | 552.396 | 821.904 | 1028.7 | 1.6468 | 4.1935 | OK |
| Q12 | 7 | 1217.75 | 635 | 982.5 | 2174.5 | 1460.5 | 773.025 | 2371.85 | 956.751 | 235.249 | 1098.23 | 1028.7 | 1.7849 | 4.4698 | OK |
| Q12 | 8 | 1204.54 | 635 | 982.5 | 2174.5 | 1460.5 | 773.025 | 2371.85 | 969.96 | 222.04 | 669.295 | 1028.7 | 1.5704 | 4.0409 | OK |
| Q12 | 9 | 1948.52 | 774.7 | 912.65 | 2272.29 | 1460.5 | 773.025 | 2371.85 | 323.773 | 1035.87 | 1648.52 | 889 | 1.9669 | 4.8339 | OK |
| Q12 | 10 | 1863.49 | 774.7 | 912.65 | 2272.29 | 1460.5 | 773.025 | 2371.85 | 408.802 | 950.838 | 1291.24 | 889 | 1.7883 | 4.4766 | OK |
| Q12 | 11 | 1633.85 | 774.7 | 912.65 | 2272.29 | 1460.5 | 773.025 | 2371.85 | 638.444 | 721.196 | 1505.91 | 889 | 1.8956 | 4.6912 | OK |
| Q12 | 12 | 1531.44 | 774.7 | 912.65 | 2272.29 | 1460.5 | 773.025 | 2371.85 | 740.846 | 618.794 | 1103.39 | 889 | 1.6944 | 4.2887 | OK |
| Q12 | 13 | 1328.33 | 774.7 | 912.65 | 2272.29 | 1460.5 | 773.025 | 2371.85 | 943.958 | 415.682 | 1428.35 | 889 | 1.8568 | 4.6137 | OK |
| Q12 | 14 | 1200.14 | 774.7 | 912.65 | 2272.29 | 1460.5 | 773.025 | 2371.85 | 1072.15 | 287.488 | 994.932 | 889 | 1.6401 | 4.1803 | OK |
| Q12 | 15 | 1758.84 | 774.7 | 912.65 | 2272.29 | 1460.5 | 773.025 | 2371.85 | 513.452 | 846.188 | 938.694 | 889 | 1.612 | 4.124 | OK |
| Q12 | 16 | 1325.91 | 774.7 | 912.65 | 2272.29 | 1460.5 | 773.025 | 2371.85 | 946.383 | 413.257 | 660.293 | 889 | 1.4728 | 3.8456 | OK |

… (93 more rows in the original file)

**Sheet: Payload**

| Payload, gripper load and inertia |   |   |   |   |   |
|---|---|---|---|---|---|
| Max filled case weight for each code, with the gripper. |   |   |   |   |   |
| Item | C24 | Q12 | G4 | Limit | Basis |
| Cases per pick | 2 | 1 | 1 |   | C24 in pairs, Line 2 one at a time. See Robot time. |
| Case weight, lb | 30.4 | 35.2 | 47.5 |   | Max filled case for the code |
| Load, lb | 60.8 | 35.2 | 47.5 | 140 | Gripper, both zones |
| Load per zone, lb | 30.4 | 17.6 | 23.75 | 75 | Pair: one case per zone. Single: one case across both zones. |
| Carried mass with gripper, lb | 155.8 | 130.2 | 142.5 |   | Gripper 95 lb |
| Carried mass with gripper, kg | 70.6697 | 59.0577 | 64.6369 | 110 | Robot rated payload |
| Mass against cycle formula limit, kg | 70.6697 | 59.0577 | 64.6369 | 85 | Vendor cycle formula is for up to 85 kg |
| Share of rated payload | 0.6425 | 0.5369 | 0.5876 | 1 |   |
| Stop time to use, s | 0.34 | 0.34 | 0.34 |   | Row at or above the carried mass |
| Inertia at axis 4, kg·m² | 2.7196 | 2.1946 | 2.198 | 55 | Load as a solid block, gripper as a 24 x 14 plate, both centered on the flange |
| All within limits | OK | OK | OK |   |   |

**Sheet: Reach**

| Robot reach |   |   |   |   |   |
|---|---|---|---|---|---|
| Robot axis at X 306, Y 190 on M-4110. Every pick is checked on the Pick calc sheet, at the place height and at travel height. |   |   |   |   |   |
| Item | C24 | Q12 | G4 | Limit | Basis |
| Pick point X on floor plan, in. | 270.125 | 273.375 | 275.375 |   | Cases closed up on the end stop |
| Pick point Y on floor plan, in. | 246 | 150 | 150 |   | Conveyor centerline |
| Pick radius, mm | 1689.25 | 1311.09 | 1279.59 |   |   |
| Flange height at pick, mm | 1403.35 | 1257.3 | 1327.15 |   | T.O.R. + case height + 14 in. |
| Min radius at that height, mm | 770.168 | 784.27 | 777.285 |   | Robot Table 1 |
| Max radius at that height, mm | 2388.99 | 2397.14 | 2393.64 |   | Robot Table 1 |
| Pick in reach | OK | OK | OK |   |   |
| Axis 1 angle at pick, degrees from front | 122.645 | -129.202 | -127.439 | ±170 | Front faces east, cable entry west |
| Farthest place radius, mm | 1990.71 | 1948.52 | 1937.26 |   |   |
| Least margin to max reach, mm | 27.2271 | 225.413 | 236.67 | 0 | Worst pick, placing or traveling |
| Least margin to min reach, mm | 217.195 | 222.04 | 247.339 | 0 | Worst pick, placing or traveling |
| All places in reach | OK | OK | OK |   |   |
| The tightest pick is C24 on the top layer, in the row next to the fence. Its margin is measured at the travel height with a 4 in. gap over the finished layer. The row is placed first, so the real travel height there can be one layer lower. |   |   |   |   |   |
| Overhead: highest point of the arm is 2950 mm (116 in.). Sprinkler heads are at 188 in. and joists at 196 in. |   |   |   |   |   |

**Sheet: Robot time**

| Robot cycle and utilization |   |   |   |   |   |
|---|---|---|---|---|---|
| Standard 2.1 to 2.3: design rate is 1.15 x rated, vendor cycle estimate averaged over a full pallet, dwell included, 80% or less. |   |   |   |   |   |
| Item | C24 | Q12 | G4 |   | Basis |
| Rated rate, cases/min | 5 | 4 | 4 |   | Filler speed / units per case |
| Design rate, cases/min | 5.75 | 4.6 | 4.6 |   | Standard 2.1 |
| Cases per pick | 2 | 1 | 1 |   |   |
| Picks per min at design rate | 2.875 | 4.6 | 4.6 |   |   |
| Average cycle over a pallet, s | 4.3181 | 4.1568 | 4.1855 |   | Pick calc, out and back, with 0.9 s dwell |
| Longest cycle, s | 5.014 | 5.0116 | 4.9367 |   |   |
| Working time, s per min | 12.4145 | 19.1211 | 19.2533 |   |   |
| Lines running together | Utilization | Limit | Result | With +7% cycle | Note |
| C24 on Line 1 and Q12 on Line 2 | 0.5256 | 0.8 | OK | 0.5545 | +7% is the vendor's stated typical error, on the moves |
| C24 on Line 1 and G4 on Line 2 | 0.5278 | 0.8 | OK | 0.5569 | +7% is the vendor's stated typical error, on the moves |
| Why pairs on Line 1 and single cases on Line 2 |   |   |   |   |   |
| Option | Carried mass, kg | Pick conveyor, in. | Curtain distance, in. | Utilization | Finding |
| C24 pairs, Line 2 singles (used) | 70.6697 | 24 and 24 | 28.4626 | 0.5278 | Fits, and leaves robot time to catch up after a pallet change. |
| C24 singles, Line 2 singles | 64.6369 | 24 and 24 | 28.4626 | 0.7216 | Passes 80% but with little time to catch up. Far corner of the top C24 layer is 16 mm out of reach at travel height. |
| Q12 pairs | 75.0242 | 36 on Line 2 | 32.8726 | 0.3735 | Does not fit. 75.02 kg is just over the 75 kg stop time row. The 36 in. conveyor ends at X 294, and with the longer curtain distance the pallet can start no farther east than X 291.6. |
| G4 pairs (4 pairs + 1 single per layer) | 86.1826 | 30 on Line 2 | 32.8726 | n/a | Over the 85 kg limit of the vendor cycle formula, so not sized. Nine per layer leaves a single anyway. |
| The table above is worked out the same way as the Pick calc sheet but is typed in, not linked. |   |   |   |   |   |

**Sheet: Buffer**

| Buffer conveyor |   |   |   |   |
|---|---|---|---|---|
| Standard 2.4: buffer cases = rated rate x pallet change time, rounded up. Length = cases x (case length + 1 in.). |   |   |   |   |
| Item | Line 1, C24 | Line 2, Q12 | Line 2, G4 | Basis |
| Rated rate, cases/min | 5 | 4 | 4 |   |
| Pallet change, min | 3 | 3 | 3 | O. Perkins, slowest 2:50 |
| Buffer cases needed | 15 | 12 | 12 |   |
| Case length + 1 in. gap | 12.875 | 18.25 | 14.25 | Cases run length leading |
| Buffer length needed, in. | 193.125 | 219 | 171 |   |
| Buffer length on layout, in. | 198 | 222 | 222 | Line 1: 120 + 78. Line 2: 120 + 102. 6 in. steps. |
| Result | OK | OK | OK | Q12 sets the Line 2 length |
| Buffer starts at X | 60 | 36 | 36 | End of CV-118 and CV-124 |
| Buffer ends, pick conveyor starts at X | 258 | 258 | 258 |   |
| Pick position length, in. | 23.75 | 17.25 | 13.25 | Not counted as buffer |
| Pick conveyor length, in. | 24 | 24 | 24 | MDR-18P, shortest size |
| Pick conveyor ends at X | 282 | 282 | 282 | End stop |
| Section load, closed-up cases, lb/ft | 30.72 | 24.487 | 43.0189 | MDR-18 is rated up to 60 lb/ft |
| After a pallet change, at rated speed |   |   |   |   |
| Item | Line 1, C24 | Line 2, Q12 | Line 2, G4 | Basis |
| Robot time per case, s | 2.159 | 4.1568 | 4.1855 |   |
| Robot free time with both lines at rated rate, s/min | 32.4628 | 32.5778 | 32.4628 |   |
| Time to clear a full buffer, min | 0.9976 | 1.5311 | 1.5472 | Full buffer from one 3.0 min change |
| Minutes between pallet changes | 16 | 16 | 11.25 |   |
| Pallet changes per hour | 3.75 | 3.75 | 5.3333 |   |
| Lift time at the cell with Line 1 running, min/hour |   | 22.5 | 27.25 | Both lines, 3.0 min per change |
| Each buffer covers one pallet change that starts on time. If both pallets finish within 3 minutes of each other and one lift does both, the second line will fill its buffer and stop. |   |   |   |   |

**Sheet: Light curtain**

| Light curtain distance |   |   |   |
|---|---|---|---|
| Standard 5.2: Ds = K x (Ts + Tc + Tr) + Dpf, curtain to hazard line. |   |   |   |
| Item | Heaviest load used | 110 kg row, for reference | Basis |
| Heaviest carried mass, kg | 70.6697 | 110 | Pair of C24 with gripper |
| Robot stop time Ts, s | 0.34 | 0.41 | Vendor table, row at or above the mass |
| Safety PLC and output Tc, s | 0.045 | 0.045 | Standard 5.2 |
| Light curtain Tr, s | 0.018 | 0.018 | SLC-30 |
| Depth factor Dpf, in. | 3.0736 | 3.0736 | 1.18 in. sensitivity |
| Ds needed, in. | 28.4626 | 32.8726 |   |
| Curtain to pallet hazard line on layout, in. | 33 | 33 | Pallet edge + 4 in., station 1 and 2 the same |
| Curtain to robot rear swing on layout, in. | 33.5669 | 33.5669 | Rear swing is also a hazard line, standard 4.2 |
| Result | OK | OK | The layout also holds for the 110 kg stop time |

**Sheet: Layout check**

| Clearances against ENG-STD-014 Rev C |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Worked from the layout coordinates at the bottom of this sheet, which match M-4110 Rev A. |   |   |   |   |   |   |
| Standard | Clearance, in. | Required | Layout | Spare | Result | Measured |
| 3.1 | Forklift aisle | 144 | 144.5 | 0.5 | OK | Fence post foot to guard rail |
| 3.2 | North stack to walkway edge Y 360 | 0 | 8 | 8 | OK | Nothing new stands or swings in the walkway |
| 3.3 | In front of cell control panel | 42 | 42 | 0 | OK | 42 x 48 space kept open |
| 3.3 | In front of robot controller | 42 | 42 | 0 | OK | 42 x 31.5 space kept open |
| 3.4 | North fence to air drop | 24 | 25 | 1 | OK | Post face to pipe |
| 3.4 | North fence to column B2 | 24 | 33 | 9 | OK |   |
| 3.4 | West fence to robot controller | 24 | 26 | 2 | OK |   |
| 3.4 | South fence to HMI | 24 | 28 | 4 | OK |   |
| 3.4 | North fence to pallet stack | 6 | 14 | 8 | OK |   |
| 3.4 | South fence to pallet stack | 6 | 36 | 30 | OK |   |
| 3.6 | Robot base to slab joint X 262 | 12 | 24.315 | 12.315 | OK | Joint Y 334 is 124 in. away |
| 4.3 | Pallet 1 hazard line to north fence | 20 | 22 | 2 | OK |   |
| 4.3 | Pallet 2 hazard line to south fence | 20 | 22 | 2 | OK |   |
| 4.3 | Rear swing to east fence | 20 | 32.5669 | 12.5669 | OK |   |
| 4.3 | Rear swing to west fence | 20 | 56.5669 | 36.5669 | OK |   |
| 4.4 | Pick position near end, inside the fence | 40 | 44 | 4 | OK | Start of pick conveyor |
| 5.1 | Opening beyond pallet, least side | 12 | 17 | 5 | OK | Openings are 80 in., SLC-30 max 120 |
| 5.2 | Light curtain to pallet hazard line | 28.4626 | 33 | 4.5374 | OK |   |
| 5.2 | Light curtain to rear swing | 28.4626 | 33.5669 | 5.1043 | OK |   |
| 5.3 | Rear swing to open station hazard line | 0 | 0.5669 | 0.5669 | OK | Keeps the rear swing out of the open station |
| n/a | Rear swing to Line 2 pick conveyor | 0 | 2.21 | 2.21 | OK | Conveyor frame corner |
| Gate: 36 in. clear, hinged on the southwest corner post, opens south, clear of the aisle and walkway. Conveyor openings: 11.875 W x 13.25 H (Line 1) and 17.25 W x 10.25 H (Line 2) above the rollers, 2 in. around the largest case. |   |   |   |   |   |   |
| Layout coordinates, from inside face of west and south walls |   |   |   |   |   |   |
|   | Item | Value |   |   |   |   |
|   | West fence centerline X | 213 |   |   |   |   |
|   | East fence and light curtain plane X | 375 |   |   |   |   |
|   | South fence centerline Y | 83 |   |   |   |   |
|   | North fence centerline Y | 297 |   |   |   |   |
|   | Pallet 1 center X | 314 |   |   |   |   |
|   | Pallet 1 center Y | 250 |   |   |   |   |
|   | Pallet 2 center X | 314 |   |   |   |   |
|   | Pallet 2 center Y | 130 |   |   |   |   |
|   | Opening 1 south edge Y | 213 |   |   |   |   |
|   | Opening 1 north edge Y | 293 |   |   |   |   |
|   | Opening 2 south edge Y | 87 |   |   |   |   |
|   | Opening 2 north edge Y | 167 |   |   |   |   |
|   | Guard rail face X | 522 |   |   |   |   |
|   | Slab joint X | 262 |   |   |   |   |
|   | Air drop south side Y | 323 |   |   |   |   |
|   | Column B2 south face Y | 331 |   |   |   |   |
|   | Robot controller east side X | 186 |   |   |   |   |
|   | HMI north side Y | 54 |   |   |   |   |
|   | North stack south side Y | 312 |   |   |   |   |
|   | North stack north side Y | 352 |   |   |   |   |
|   | South stack north side Y | 46 |   |   |   |   |
|   | Pick conveyor start X | 258 |   |   |   |   |

## M-4110\_RevA\_Bay4\_palletizer\_cell.dxf

[Open the file](output/M-4110_RevA_Bay4_palletizer_cell.dxf) · CAD drawing (DXF), 403 KB

```
Drawing with 599 objects on the layers 0, Defpoints, A-GRID, A-WALL, A-DOOR, A-COLS, A-SLAB-JOINT, A-RAIL, X-WALKWAY, E-POWR, E-CLEARANCE, P-AIR, M-EXIST, M-DEMO, A-ANNO, A-DIMS, A-TTLB, M-NEW-ROBOT, M-NEW-SWING, M-NEW-REACH, M-NEW-HAZARD, M-NEW-PALLET, M-NEW-CASES, M-NEW-CONV, M-NEW-PICKPOS, M-NEW-FENCE, M-NEW-GATE, M-NEW-CURTAIN, M-NEW-SCANNER, M-NEW-SCANFIELD, M-NEW-ZONE, M-NEW-CTRL, M-NEW-ESTOP, M-NEW-SENSOR, M-NEW-CLEAR, M-NEW-STACK, M-NEW-TAG, M-NEW-TEXT, M-NEW-DIM-CLEARANCE, M-NEW-DIM-SETOUT, M-NEW-SHEET, M-NEW-SHEET-HVY, M-NEW-VPORT, M-NEW-EXIST-NOTES
Text in the drawing:
OH DOOR D-12, 10'-0" W  TO BAY 5 (STRETCH WRAP / SHIPPING)
EXIT D-14
36" DOOR
A
B
C
2
1
COL B2, W10
SLAB CONTROL JOINT (TYP)
6" SLAB ON GRADE, 4000 PSI
MARKED WALKWAY 48" - EGRESS TO D-14, KEEP CLEAR
WALKWAY OPENING
GUARD RAIL, FACE 6" OFF WALL
FORKLIFT ROUTE
N-S ALONG COL LINE C
PP-4
42" ELEC.
CLEARANCE
480V 3PH, 200A, (2) SPARE 60A 3P
1" AIR DROP, 95 PSI
LINE 1 DISCHARGE CONV CV-118
T.O.R. 30", END AT 60" FROM WALL
LINE 2 DISCHARGE CONV CV-124
T.O.R. 30", END AT 36" FROM WALL
CASE SEALER CS-1 (BAY 3)
CASE SEALER CS-2 (BAY 3)
ROLLER TABLE - REMOVE
ROLLER TABLE - REMOVE
HAND STACK
PALLET - REMOVE
HAND STACK
PALLET - REMOVE
BAY 4 - EXISTING CONDITIONS
PLAN, UNITS INCHES. ORIGIN = INSIDE FACE OF SOUTH AND WEST WALLS.
CLEAR HEIGHT TO UNDERSIDE OF JOISTS 16'-4". SPRINKLER HEADS AT 15'-8".
N
HOLABIRD SEALANT PRODUCTS, INC. - BALTIMORE, MD
BAY 4 EXISTING CONDITIONS, AFTER CASE SEALER MOVE
FIELD MEASURED G. GREENE 8/11/2026   DRAWN N. EDWARDS 8/12/2026
DWG M-4102
REV 1
SCALE 3/8" = 1'-0" ON D
REAR SWING
R35.4 (900 mm)
HAZARD LINE
FRONT (0°) EAST
R94.5 (2400 mm) MAX REACH
STATION 1
LINE 1: C24
PALLET 48 x 40
STATION 2
LINE 2: Q12 OR G4
PALLET 48 x 40
ZONE 1
ZONE 2
LINE 1 BUFFER, 198
120 + 78, HOLDS 15 C24
LINE 2 BUFFER, 222 (120 + 102)
36 CLEAR
SWINGS OUT
RC-6
42 CLEAR
CELL CONTROL
PANEL
42 CLEAR
HMI
EMPTY PALLETS
UP TO 15, 82 HIGH
EMPTY PALLETS
UP TO 15, 82 HIGH
LIFT ACCESS
KEEP CLEAR
AISLE LIMIT, 144 FROM GUARD RAIL
1
2
3
4
5
6
7
8
9
10
11
12
12
13
13
14
14
15
15
16
16
17
17
17
17
18
18
19
19
NEW WORK: DWG M-4110 REV A, PROJECT 26-041. TITLE BLOCK AND LISTS ARE ON LAYOUT TABS SH1 AND SH2.
```

## M-4110\_RevA\_Bay4\_palletizer\_cell.pdf

[Open the file](output/M-4110_RevA_Bay4_palletizer_cell.pdf) · PDF, 1.6 MB

2 drawn or scanned pages (1,613 KB).
