# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Line2\_palletizing\_cell\_patterns\_rate\_robot\_check.xlsx

[Open the file](output/Line2_palletizing_cell_patterns_rate_robot_check.xlsx) · Excel workbook, 508 KB

**Sheet: Summary**

| Line 2 robotic palletizing cell, concept design |   |   |   |   |   |
|---|---|---|---|---|---|
| WO ENG-26-0418. Layout drawing SK-2-131 Rev A. Design standard ES-114 Rev C. |   |   |   |   |   |
| Robot | HP-160/31 + R300 |   |   |   |   |
| Price, robot and riser | 78050 |   |   |   |   |
| Price with tool TR-BC-92 | 116650 |   |   |   |   |
|   | B40 | B20 | C20 | K12 | T40 |
| Pieces per layer | 5 | 7 | 5 | 10 | 4 |
| Layers | 10 | 13 | 9 | 5 | 4 |
| Pieces per pallet | 50 | 91 | 45 | 50 | 16 |
| Pieces per pallet today | 50 | 78 | 40 | 50 | 16 |
| Load height, in (limit 60) | 55.5 | 57.5 | 59.5 | 55.5 | 53.5 |
| Gross weight, lb (limit 2,400) | 2068 | 1895.3 | 970.5 | 758 | 728 |
| Line rate, pieces/min | 12 | 20 | 14 | 15 | 5 |
| Cycle time, s | 3.485 | 3.4855 | 3.4818 | 3.1851 | 3.1837 |
| Robot utilization (limit 85%) | 0.7164 | 0.6812 | 0.6751 | 0.4224 | 0.2906 |
| Minutes per pallet (needs 3.0) | 4.1667 | 4.55 | 3.2143 | 3.3333 | 3.2 |
| C20 with single picks only |   |   | 0.8384 | See note on sheet Rate. |   |
| Sheets |   |   |   |   |   |
| Rate | Rate sheet, ES-114 5.4 |   |   |   |   |
| Robot check | Every quoted arm with every riser |   |   |   |   |
| Pattern B40 to T40 | Pattern sheets, ES-114 5.3 |   |   |   |   |
| Inputs | All inputs, with sources |   |   |   |   |
| Moves, Reach | Placement by placement calculation behind Rate and Robot check |   |   |   |   |
| Clearances | Curtain distance and layout clearances |   |   |   |   |

**Sheet: Rate**

| Rate sheet |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Arm: HP-160/31 on R300 riser. Cycle = loaded move + empty move + grip + release + handshake (ES-114 3.2), averaged over the full pallet. |   |   |   |   |   |   |
|   | B40 | B20 | C20 | K12 | T40 | C20, singles only\* |
| Line rate, pieces/min | 12 | 20 | 14 | 15 | 5 | 14 |
| Pieces per layer | 5 | 7 | 5 | 10 | 4 | 5 |
| Picks per layer | 5 | 4 | 4 | 5 | 4 | 5 |
| Layers | 10 | 13 | 9 | 5 | 4 | 9 |
| Pieces per pallet | 50 | 91 | 45 | 50 | 16 | 45 |
| Picks per pallet | 50 | 52 | 36 | 25 | 16 | 45 |
| Picks per minute at line rate | 12 | 11.4286 | 11.2 | 7.5 | 5 | 14 |
| Average loaded move, s | 1.2194 | 1.2197 | 1.2177 | 1.2195 | 1.2187 | 1.2195 |
| Average empty move, s | 1.0655 | 1.0658 | 1.0641 | 1.0656 | 1.065 | 1.0656 |
| Grip, s | 0.55 | 0.55 | 0.55 | 0.4 | 0.4 | 0.55 |
| Release, s | 0.45 | 0.45 | 0.45 | 0.3 | 0.3 | 0.45 |
| Handshake, s | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 |
| Cycle time, s | 3.485 | 3.4855 | 3.4818 | 3.1851 | 3.1837 | 3.4851 |
| Slip sheet time per pallet, s | 4.8536 | 4.8536 | 4.8536 | 4.8536 | 4.8536 | 4.8536 |
| Robot time per pallet, s | 179.102 | 186.097 | 130.198 | 84.4803 | 55.7927 | 161.685 |
| Minutes per pallet at line rate | 4.1667 | 4.55 | 3.2143 | 3.3333 | 3.2 | 3.2143 |
| Utilization, station A | 0.7164 | 0.6812 | 0.6751 | 0.4224 | 0.2906 | 0.8384 |
| Utilization, station B | 0.7146 | 0.68 | 0.6726 | 0.4201 | 0.2883 | 0.8358 |
| Utilization (higher of the two) | 0.7164 | 0.6812 | 0.6751 | 0.4224 | 0.2906 | 0.8384 |
| 85% limit | OK | OK | OK | OK | OK | OK |
| Line rate the robot could hold at 85%, pieces/min | 14.2377 | 24.9559 | 17.627 | 30.1846 | 14.6256 | 14.1943 |
| Other pallet lasts 3 min or more | OK | OK | OK | OK | OK | OK |
| Margin over 3 min, s | 70 | 93 | 12.8571 | 20 | 12 | 12.8571 |
| Today, pieces per pallet | 50 | 78 | 40 | 50 | 16 | 40 |
| \* The tool quote gives a 28 x 26 in. footprint limit but not which way the 28 in. runs. A C20 pair is 28 in. across the bags and 22 in. along them. If Tri-Rivers does not accept it, every C20 bag is a single pick and the right-hand column applies. It still passes. |   |   |   |   |   |   |
| Moves are taken per placement (sheet Moves) and weighted by how many odd and even layers each pallet has. Stations A and B mirror each other about the conveyor. The cycle time uses the slower one. |   |   |   |   |   |   |
| One slip sheet cycle per pallet is in the utilization. Pallet changes take no robot time: the robot goes straight to the other station. |   |   |   |   |   |   |

**Sheet: Robot check**

| Robot selection check |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every quoted arm with every riser, against ES-114 section 2 and the 85% rate limit, at the SK-2-131 layout. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Arm | Riser | Tool + heaviest pick, kg | 90% of rated, kg | Payload 2.1 | Smallest reach margin, mm | Positions out of reach | Reach 2.2 / 2.3 | Arm high point, in AFF | Limit under duct, in | Height 2.4 | Highest utilization | Rate 3.1 | All checks | Price with riser, \$ | Price if it passes, \$ |
| HP-100/24 | None | 111.278 | 90 | FAIL | -545.082 | 21 | FAIL | 76.7717 | 114 | OK | 0.6477 | OK | FAIL | 61400 |   |
| HP-100/24 | R300 | 111.278 | 90 | FAIL | -696.702 | 18 | FAIL | 88.5827 | 114 | OK | 0.6477 | OK | FAIL | 64550 |   |
| HP-100/24 | R600 | 111.278 | 90 | FAIL | -561.985 | 20 | FAIL | 100.394 | 114 | OK | 0.6477 | OK | FAIL | 65300 |   |
| HP-160/31 | None | 111.278 | 144 | OK | -107.4 | 8 | FAIL | 96.4567 | 114 | OK | 0.7164 | OK | FAIL | 74900 |   |
| HP-160/31 | R300 | 111.278 | 144 | OK | 35.62 | 0 | OK | 108.268 | 114 | OK | 0.7164 | OK | OK | 78050 | 78050 |
| HP-160/31 | R600 | 111.278 | 144 | OK | -12.08 | 1 | FAIL | 120.079 | 114 | FAIL | 0.7164 | OK | FAIL | 78800 |   |
| HP-300/31 | None | 111.278 | 270 | OK | -30.32 | 5 | FAIL | 100.394 | 114 | OK | 0.8498 | OK | FAIL | 96200 |   |
| HP-300/31 | R300 | 111.278 | 270 | OK | 55.62 | 0 | OK | 112.205 | 114 | OK | 0.8498 | OK | OK | 99350 | 99350 |
| HP-300/31 | R600 | 111.278 | 270 | OK | -83.6 | 5 | FAIL | 124.016 | 114 | FAIL | 0.8498 | OK | FAIL | 100100 |   |
| HX-180/27 | None | 111.278 | 162 | OK | -686.093 | 12 | FAIL | 108.268 | 114 | OK | 0.8415 | OK | FAIL | 83700 |   |
| HX-180/27 | R300 | 111.278 | 162 | OK | -498.589 | 10 | FAIL | 120.079 | 114 | FAIL | 0.8415 | OK | FAIL | 86850 |   |
| HX-180/27 | R600 | 111.278 | 162 | OK | -276.985 | 4 | FAIL | 131.89 | 114 | FAIL | 0.8415 | OK | FAIL | 87600 |   |
| Lowest price that passes (2.5) |   |   | HP-160/31 + R300 |   |   | 78050 |   |   |   |   |   |   |   |   |   |
| Arm and riser used in the layout |   |   | HP-160/31 + R300 |   |   | OK |   |   |   |   |   |   |   |   |   |
| With tool TR-BC-92 |   |   |   |   |   | 116650 |   |   |   |   |   |   |   |   |   |
| Load center of gravity below flange, arm used in the layout |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Format | Pieces | Product, kg | Product CG, mm | Combined CG, mm | Limit, mm | Result | Pick, long side in | Pick, short side in | In 28 x 26 in | Under 25 kg |   |   |   |   |   |
| B40 | 1 | 18.3251 | 495.3 | 274.067 | 400 | OK | 24 | 16 | OK | OK |   |   |   |   |   |
| B20 | 2 | 18.4159 | 508 | 276.367 | 400 | OK | 26 | 19 | OK | OK |   |   |   |   |   |
| C20 | 2 | 18.5973 | 482.6 | 272.476 | 400 | OK | 28 | 22 | OK | OK |   |   |   |   |   |
| K12 | 2 | 12.882 | 431.8 | 254.786 | 400 | OK | 24 | 16 | OK | OK |   |   |   |   |   |
| T40 | 1 | 19.2777 | 406.4 | 260.559 | 400 | OK | 24 | 20 | OK | OK |   |   |   |   |   |
| HP-100/24: the tool alone is over 90% of its payload. It also cannot reach the top layers. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| HP-160/31: needs the R300. On the floor plate the flange cannot get to the B20 and C20 top layer. On the R600 the arm comes too close to the duct. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| HP-300/31: the same reach on the R300, but costs more and is slower. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| HX-180/27: on the floor plate it cannot reach the B20 and C20 top layer. On either riser it comes too close to the duct. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Floor plate price is included in the robot price. Detail by position is on sheet Reach. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Pattern B40**

| Pattern sheet B40: 40 lb pellet bag, poly, 24 x 16 x 5 in |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Scaled plan. Same number = same pick, a and b are the two pieces of a pair. + is the flange target (x, y). |   |   |   |   |   |   |   |
| Placement list |   |   |   |   |   | Pallet |   |
| Layer | Pick | x, in | y, in | Rotation, deg | Pieces | Pieces per layer | 5 |
| Odd | 1 | 12 | 8 | 0 | 1 | Layers | 10 |
| Odd | 2 | 36 | 8 | 0 | 1 | Pieces per pallet | 50 |
| Odd | 3 | 8 | 28 | 90 | 1 | Load height, in | 55.5 |
| Odd | 4 | 24 | 28 | 90 | 1 | Gross weight, lb | 2068 |
| Odd | 5 | 40 | 28 | 90 | 1 | Picks per layer | 5 |
| Even | 1 | 36 | 32 | 0 | 1 | Today, pieces per pallet | 50 |
| Even | 2 | 12 | 32 | 0 | 1 | At or above today | OK |
| Even | 3 | 40 | 12 | 90 | 1 | Height and weight limits | OK |
| Even | 4 | 24 | 12 | 90 | 1 | Even layer pieces match | OK |
| Even | 5 | 8 | 12 | 90 | 1 |   |   |
| Origin is the south-east corner of the pallet. x runs north along the 48 in. side, y runs west along the 40 in. side. Same for stations A and B. |   |   |   |   |   |   |   |
| Rotation is the product long side from the x axis, counterclockwise. |   |   |   |   |   |   |   |
| Most per layer: 5 bags fill the 48 x 40 pallet completely (1,920 sq in). |   |   |   |   |   |   |   |
| Layer to layer: Even layer is the odd layer turned 180°. Row joint moves from y = 16 to y = 24. The two end joints at x = 16 and 32 coincide over 8 in. (y 16 to 24). This cannot be avoided: 24 x 16 bags only fill 48 x 40 this way. |   |   |   |   |   |   |   |
| Single picks. A pair is 24 x 32 in. and 80.8 lb, over the tool footprint and the 25 kg mass limit. |   |   |   |   |   |   |   |
| One slip sheet, 48 x 40 in., on the bare pallet before layer 1. Its thickness is not in the load height. |   |   |   |   |   |   |   |

**Sheet: Pattern B20**

| Pattern sheet B20: 20 lb pellet bag, poly, 19 x 13 x 4 in |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Scaled plan. Same number = same pick, a and b are the two pieces of a pair. + is the flange target (x, y). |   |   |   |   |   |   |   |
| Placement list |   |   |   |   |   | Pallet |   |
| Layer | Pick | x, in | y, in | Rotation, deg | Pieces | Pieces per layer | 7 |
| Odd | 1 | 11 | 13.5 | 0 | 2 | Layers | 13 |
| Odd | 2 | 11 | 33 | 0 | 1 | Pieces per pallet | 91 |
| Odd | 3 | 33.5 | 10.5 | 90 | 2 | Load height, in | 57.5 |
| Odd | 4 | 33.5 | 29.5 | 90 | 2 | Gross weight, lb | 1895.3 |
| Even | 1 | 37 | 26.5 | 0 | 2 | Picks per layer | 4 |
| Even | 2 | 37 | 7 | 0 | 1 | Today, pieces per pallet | 78 |
| Even | 3 | 14.5 | 29.5 | 90 | 2 | At or above today | OK |
| Even | 4 | 14.5 | 10.5 | 90 | 2 | Height and weight limits | OK |
|   |   |   |   |   |   | Even layer pieces match | OK |
| Origin is the south-east corner of the pallet. x runs north along the 48 in. side, y runs west along the 40 in. side. Same for stations A and B. |   |   |   |   |   |   |   |
| Rotation is the product long side from the x axis, counterclockwise. |   |   |   |   |   |   |   |
| Most per layer: 7 bags cover 1,729 of 1,920 sq in. An 8th needs 1,976. |   |   |   |   |   |   |   |
| Layer to layer: Even layer is the odd layer turned 180°. No joint lies over a joint. |   |   |   |   |   |   |   |
| Pairs are 19 x 26 in., 40.6 lb. The third bag of the column is a single. |   |   |   |   |   |   |   |
| One slip sheet, 48 x 40 in., on the bare pallet before layer 1. Its thickness is not in the load height. |   |   |   |   |   |   |   |

**Sheet: Pattern C20**

| Pattern sheet C20: 20 lb lump charcoal, paper, 22 x 14 x 6 in |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Scaled plan. Same number = same pick, a and b are the two pieces of a pair. + is the flange target (x, y). |   |   |   |   |   |   |   |
| Placement list |   |   |   |   |   | Pallet |   |
| Layer | Pick | x, in | y, in | Rotation, deg | Pieces | Pieces per layer | 5 |
| Odd | 1 | 16 | 13 | 90 | 2 | Layers | 9 |
| Odd | 2 | 37 | 13 | 90 | 1 | Pieces per pallet | 45 |
| Odd | 3 | 13 | 31 | 0 | 1 | Load height, in | 59.5 |
| Odd | 4 | 35 | 31 | 0 | 1 | Gross weight, lb | 970.5 |
| Even | 1 | 32 | 27 | 90 | 2 | Picks per layer | 4 |
| Even | 2 | 11 | 27 | 90 | 1 | Today, pieces per pallet | 40 |
| Even | 3 | 35 | 9 | 0 | 1 | At or above today | OK |
| Even | 4 | 13 | 9 | 0 | 1 | Height and weight limits | OK |
|   |   |   |   |   |   | Even layer pieces match | OK |
| Origin is the south-east corner of the pallet. x runs north along the 48 in. side, y runs west along the 40 in. side. Same for stations A and B. |   |   |   |   |   |   |   |
| Rotation is the product long side from the x axis, counterclockwise. |   |   |   |   |   |   |   |
| Most per layer: Any straight line across the 40 in. way crosses at most 36 in. of bag and along the 48 in. way at most 44 in., so 6 bags (1,848 sq in) cannot fit in 44 x 40 = 1,760. |   |   |   |   |   |   |   |
| Layer to layer: Even layer is the odd layer turned 180°. The three-bag row is set 1 in. off center so its joints shift 2 in. between layers. No joint lies over a joint. The pattern outline (44 x 36) is centered. |   |   |   |   |   |   |   |
| Pairs are 22 x 28 in., 41.0 lb. The 28 in. side is right at the tool limit of 28 x 26 in. The Rate sheet also shows this format with no pairs. |   |   |   |   |   |   |   |
| One slip sheet, 48 x 40 in., on the bare pallet before layer 1. Its thickness is not in the load height. |   |   |   |   |   |   |   |

**Sheet: Pattern K12**

| Pattern sheet K12: Case, 6 x 2 lb wood chunks, 16 x 12 x 10 in |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Scaled plan. Same number = same pick, a and b are the two pieces of a pair. + is the flange target (x, y). |   |   |   |   |   |   |   |
| Placement list |   |   |   |   |   | Pallet |   |
| Layer | Pick | x, in | y, in | Rotation, deg | Pieces | Pieces per layer | 10 |
| Odd | 1 | 8 | 12 | 0 | 2 | Layers | 5 |
| Odd | 2 | 24 | 12 | 0 | 2 | Pieces per pallet | 50 |
| Odd | 3 | 40 | 12 | 0 | 2 | Load height, in | 55.5 |
| Odd | 4 | 12 | 32 | 90 | 2 | Gross weight, lb | 758 |
| Odd | 5 | 36 | 32 | 90 | 2 | Picks per layer | 5 |
| Even | 1 | 40 | 28 | 0 | 2 | Today, pieces per pallet | 50 |
| Even | 2 | 24 | 28 | 0 | 2 | At or above today | OK |
| Even | 3 | 8 | 28 | 0 | 2 | Height and weight limits | OK |
| Even | 4 | 36 | 8 | 90 | 2 | Even layer pieces match | OK |
| Even | 5 | 12 | 8 | 90 | 2 |   |   |
| Origin is the south-east corner of the pallet. x runs north along the 48 in. side, y runs west along the 40 in. side. Same for stations A and B. |   |   |   |   |   |   |   |
| Rotation is the product long side from the x axis, counterclockwise. |   |   |   |   |   |   |   |
| Most per layer: 10 cases fill the 48 x 40 pallet completely (1,920 sq in). |   |   |   |   |   |   |   |
| Layer to layer: Even layer is the odd layer turned 180°. Row joints move from y = 12, 24 to y = 16, 28. End joints at x = 16 and 32 coincide over 8 in. (y 16 to 24). This cannot be avoided with five pair picks. |   |   |   |   |   |   |   |
| All picks are pairs, 16 x 24 in., 28.4 lb. |   |   |   |   |   |   |   |
| One slip sheet, 48 x 40 in., on the bare pallet before layer 1. Its thickness is not in the load height. |   |   |   |   |   |   |   |

**Sheet: Pattern T40**

| Pattern sheet T40: Club tray, 4 x 10 lb bags, open front, 24 x 20 x 12 in |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Scaled plan. Same number = same pick, a and b are the two pieces of a pair. + is the flange target (x, y). |   |   |   |   |   |   |   |
| Placement list |   |   |   |   |   | Pallet |   |
| Layer | Pick | x, in | y, in | Rotation, deg | Pieces | Pieces per layer | 4 |
| Odd | 1 | 12 | 10 | 0 | 1 | Layers | 4 |
| Odd | 2 | 36 | 10 | 0 | 1 | Pieces per pallet | 16 |
| Odd | 3 | 12 | 30 | 180 | 1 | Load height, in | 53.5 |
| Odd | 4 | 36 | 30 | 180 | 1 | Gross weight, lb | 728 |
| Even | 1 | 12 | 10 | 0 | 1 | Picks per layer | 4 |
| Even | 2 | 36 | 10 | 0 | 1 | Today, pieces per pallet | 16 |
| Even | 3 | 12 | 30 | 180 | 1 | At or above today | OK |
| Even | 4 | 36 | 30 | 180 | 1 | Height and weight limits | OK |
|   |   |   |   |   |   | Even layer pieces match | OK |
| Origin is the south-east corner of the pallet. x runs north along the 48 in. side, y runs west along the 40 in. side. Same for stations A and B. |   |   |   |   |   |   |   |
| Rotation is the product long side from the x axis, counterclockwise. 0 = printed face toward y = 0, 180 = printed face toward y = 40. Trays must arrive with the printed face leading. |   |   |   |   |   |   |   |
| Most per layer: 4 trays fill the 48 x 40 pallet completely (1,920 sq in). |   |   |   |   |   |   |   |
| Layer to layer: Column stack, every layer the same, no interlock. Printed face (red) is out on both 48 in. sides. |   |   |   |   |   |   |   |
| Single picks. A pair is 24 x 40 in. and 85 lb, over the tool footprint and the 25 kg mass limit. |   |   |   |   |   |   |   |
| One slip sheet, 48 x 40 in., on the bare pallet before layer 1. Its thickness is not in the load height. |   |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Blue cells are inputs. Everything else in the workbook calculates from them and from the placement lists on the pattern sheets. |   |   |   |   |   |   |   |   |   |   |
| Formats (Line2\_formats\_and\_rates.xlsx, D. Hanson, 11/11/2026) |   |   |   |   |   |   |   |   |   |   |
| Format | Length in | Width in | Height in | Gross wt lb | Line rate /min | Max layers (crush) | Pick mode | Today per layer | Today layers | Today per pallet |
| B40 | 24 | 16 | 5 | 40.4 | 12 | 12 | Bag | 5 | 10 | 50 |
| B20 | 19 | 13 | 4 | 20.3 | 20 | 14 | Bag | 6 | 13 | 78 |
| C20 | 22 | 14 | 6 | 20.5 | 14 | 10 | Bag | 5 | 8 | 40 |
| K12 | 16 | 12 | 10 | 14.2 | 15 | 5 | Case | 10 | 5 | 50 |
| T40 | 24 | 20 | 12 | 42.5 | 5 | 4 | Case | 4 | 4 | 16 |
| B30 is discontinued and is not included. |   |   |   |   |   |   |   |   |   |   |
| Pallet and limits (ES-114 Rev C) |   |   |   |   |   |   |   |   |   |   |
| Pallet length (along fork travel) | 48 | in | 1.1 |   |   |   |   |   |   |   |
| Pallet width | 40 | in | 1.1 |   |   |   |   |   |   |   |
| Pallet height | 5.5 | in | 1.1 |   |   |   |   |   |   |   |
| Pallet weight | 48 | lb | 1.1 |   |   |   |   |   |   |   |
| Max load height, pallet included | 60 | in | 1.3 |   |   |   |   |   |   |   |
| Max load weight, pallet included | 2400 | lb | 1.3 |   |   |   |   |   |   |   |
| Max share of rated payload | 0.9 |   | 2.1 |   |   |   |   |   |   |   |
| Max share of published radius | 0.95 |   | 2.2 |   |   |   |   |   |   |   |
| Arrival height above rest | 8 | in | 2.3 |   |   |   |   |   |   |   |
| Clearance under lowest overhead item | 6 | in | 2.4 |   |   |   |   |   |   |   |
| Max utilization | 0.85 |   | 3.1 |   |   |   |   |   |   |   |
| Handshake at pick station | 0.2 | s | 3.2 |   |   |   |   |   |   |   |
| Lowest overhead item (duct U/S) | 120 | in AFF | A-2-107 Rev D |   |   |   |   |   |   |   |
| Other pallet must last | 3 | min | Z. Sorensen, 11/13/2026, worst case |   |   |   |   |   |   |   |
| Approach speed | 1600 | mm/s | 4.4 |   |   |   |   |   |   |   |
| Curtain distance constant | 850 | mm | 4.4 |   |   |   |   |   |   |   |
| Safety controller time | 0.04 | s | 4.4 |   |   |   |   |   |   |   |
| Curtain response | 0.022 | s | Q-60412 note 5 |   |   |   |   |   |   |   |
| Tool TR-BC-92 (Tri-Rivers Q-60412 Rev 1) |   |   |   |   |   |   |   |   |   |   |
| Tool mass | 92 | kg |   |   |   |   |   |   |   |   |
| Tool CG below flange | 230 | mm |   |   |   |   |   |   |   |   |
| Flange to underside of product | 22 | in | all modes |   |   |   |   |   |   |   |
| Tool body along product length | 32 | in |   |   |   |   |   |   |   |   |
| Tool body across product | 28 | in |   |   |   |   |   |   |   |   |
| Footprint limit, long side | 28 | in |   |   |   |   |   |   |   |   |
| Footprint limit, short side | 26 | in |   |   |   |   |   |   |   |   |
| Product mass limit per pick | 25 | kg |   |   |   |   |   |   |   |   |
| Bag grip | 0.55 | s |   |   |   |   |   |   |   |   |
| Bag release | 0.45 | s |   |   |   |   |   |   |   |   |
| Case grip | 0.4 | s |   |   |   |   |   |   |   |   |
| Case release | 0.3 | s |   |   |   |   |   |   |   |   |
| Sheet grip | 1 | s |   |   |   |   |   |   |   |   |
| Sheet release | 0.5 | s |   |   |   |   |   |   |   |   |
| Tool price with stand | 38600 | \$ |   |   |   |   |   |   |   |   |
| Robot arms (Halvorsen HQ-26-1187) |   |   |   |   |   |   |   |   |   |   |
|   | HP-100/24 | HP-160/31 | HP-300/31 | HX-180/27 |   |   |   |   |   |   |
| Rated payload, kg | 100 | 160 | 300 | 180 |   |   |   |   |   |   |
| Base swing radius, mm | 620 | 800 | 950 | 760 |   |   |   |   |   |   |
| Highest point of arm above mounting plane, mm | 1950 | 2450 | 2550 | 2750 |   |   |   |   |   |   |
| Stop time, s | 0.36 | 0.48 | 0.62 | 0.52 |   |   |   |   |   |   |
| Price, \$ | 61400 | 74900 | 96200 | 83700 |   |   |   |   |   |   |
| Rated load CG limit below flange, mm | 400 | 400 | 400 | 400 |   |   |   |   |   |   |
| Risers |   |   |   |   |   |   |   |   |   |   |
| Riser | Height mm | Price \$ |   |   |   |   |   |   |   |   |
| None | 0 | 0 |   |   |   |   |   |   |   |   |
| R300 | 300 | 3150 |   |   |   |   |   |   |   |   |
| R600 | 600 | 3900 |   |   |   |   |   |   |   |   |
| Arm and riser used for the layout |   |   |   |   |   |   |   |   |   |   |
| Arm | HP-160/31 |   |   |   |   |   |   |   |   |   |

… (40 more rows in the original file)

**Sheet: Moves**

| Moves: flange radius, J1 sweep and move times for every placement |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sweep is the angle at the robot between the pick station (due north of the robot) and the placement. Loop = loaded + empty move. Times interpolate HQ-26-1187 section 4. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | STATION A |   |   |   |   |   |   |   |   |
| Format | Layer | Pick | x, in | y, in | Pieces | Layers of this kind | Plan X | Plan Y | Radius in | Sweep deg | Table row | Fraction | Loaded s | Empty s | Loop s HP-100/24 |
| B40 | Odd | 1 | 12 | 8 | 1 | 5 | 98 | 290 | 56.4624 | 67.0679 | 2 | 0.2356 | 1.2589 | 1.0971 | 2.0142 |
| B40 | Odd | 2 | 36 | 8 | 1 | 5 | 98 | 314 | 69.4262 | 48.5035 | 1 | 0.6168 | 1.1042 | 0.9734 | 1.7667 |
| B40 | Odd | 3 | 8 | 28 | 1 | 5 | 78 | 286 | 74.2159 | 75.9638 | 2 | 0.5321 | 1.333 | 1.1564 | 2.1329 |
| B40 | Odd | 4 | 24 | 28 | 1 | 5 | 78 | 302 | 79.6241 | 64.7223 | 2 | 0.1574 | 1.2394 | 1.0815 | 1.983 |
| B40 | Odd | 5 | 40 | 28 | 1 | 5 | 78 | 318 | 87.6584 | 55.2222 | 1 | 0.8407 | 1.1602 | 1.0181 | 1.8563 |
| B40 | Even | 1 | 36 | 32 | 1 | 5 | 74 | 314 | 88.8369 | 58.815 | 1 | 0.9605 | 1.1901 | 1.0421 | 1.9042 |
| B40 | Even | 2 | 12 | 32 | 1 | 5 | 74 | 290 | 79.1202 | 73.8557 | 2 | 0.4619 | 1.3155 | 1.1424 | 2.1047 |
| B40 | Even | 3 | 40 | 12 | 1 | 5 | 94 | 318 | 75.0733 | 48.2397 | 1 | 0.608 | 1.102 | 0.9716 | 1.7632 |
| B40 | Even | 4 | 24 | 12 | 1 | 5 | 94 | 302 | 65.5134 | 58.7363 | 1 | 0.9579 | 1.1895 | 1.0416 | 1.9032 |
| B40 | Even | 5 | 8 | 12 | 1 | 5 | 94 | 286 | 58.8218 | 72.1811 | 2 | 0.406 | 1.3015 | 1.1312 | 2.0824 |
| B20 | Odd | 1 | 11 | 13.5 | 2 | 7 | 92.5 | 289 | 61.2148 | 69.9369 | 2 | 0.3312 | 1.2828 | 1.1162 | 2.0525 |
| B20 | Odd | 2 | 11 | 33 | 1 | 7 | 73 | 289 | 79.8123 | 74.7449 | 2 | 0.4915 | 1.3229 | 1.1483 | 2.1166 |
| B20 | Odd | 3 | 33.5 | 10.5 | 2 | 7 | 95.5 | 311.5 | 69.7316 | 51.4044 | 1 | 0.7135 | 1.1284 | 0.9927 | 1.8054 |
| B20 | Odd | 4 | 33.5 | 29.5 | 2 | 7 | 76.5 | 311.5 | 85.4078 | 59.3814 | 1 | 0.9794 | 1.1948 | 1.0459 | 1.9118 |
| B20 | Even | 1 | 37 | 26.5 | 2 | 6 | 79.5 | 315 | 84.7305 | 56.3099 | 1 | 0.877 | 1.1692 | 1.0254 | 1.8708 |
| B20 | Even | 2 | 37 | 7 | 1 | 6 | 99 | 315 | 69.3542 | 47.3373 | 1 | 0.5779 | 1.0945 | 0.9656 | 1.7512 |
| B20 | Even | 3 | 14.5 | 29.5 | 2 | 6 | 76.5 | 292.5 | 77.4758 | 71.5651 | 2 | 0.3855 | 1.2964 | 1.1271 | 2.0742 |
| B20 | Even | 4 | 14.5 | 10.5 | 2 | 6 | 95.5 | 292.5 | 59.7537 | 65.7941 | 2 | 0.1931 | 1.2483 | 1.0886 | 1.9973 |
| C20 | Odd | 1 | 16 | 13 | 2 | 5 | 93 | 294 | 62.6498 | 65.4804 | 2 | 0.1827 | 1.2457 | 1.0865 | 1.9931 |
| C20 | Odd | 2 | 37 | 13 | 1 | 5 | 93 | 315 | 73.8783 | 50.4923 | 1 | 0.6831 | 1.1208 | 0.9866 | 1.7932 |
| C20 | Odd | 3 | 13 | 31 | 1 | 5 | 75 | 291 | 78.4474 | 72.951 | 2 | 0.4317 | 1.3079 | 1.1363 | 2.0927 |
| C20 | Odd | 4 | 35 | 31 | 1 | 5 | 75 | 313 | 87.4643 | 59.0362 | 1 | 0.9679 | 1.192 | 1.0436 | 1.9071 |
| C20 | Even | 1 | 32 | 27 | 2 | 4 | 79 | 310 | 82.4924 | 59.3936 | 1 | 0.9798 | 1.1949 | 1.046 | 1.9119 |
| C20 | Even | 2 | 11 | 27 | 1 | 4 | 79 | 289 | 74.0405 | 73.5231 | 2 | 0.4508 | 1.3127 | 1.1402 | 2.1003 |
| C20 | Even | 3 | 35 | 9 | 1 | 4 | 97 | 313 | 69.527 | 49.6669 | 1 | 0.6556 | 1.1139 | 0.9811 | 1.7822 |
| C20 | Even | 4 | 13 | 9 | 1 | 4 | 97 | 291 | 57.7754 | 66.541 | 2 | 0.218 | 1.2545 | 1.0936 | 2.0072 |
| K12 | Odd | 1 | 8 | 12 | 2 | 3 | 94 | 286 | 58.8218 | 72.1811 | 2 | 0.406 | 1.3015 | 1.1312 | 2.0824 |
| K12 | Odd | 2 | 24 | 12 | 2 | 3 | 94 | 302 | 65.5134 | 58.7363 | 1 | 0.9579 | 1.1895 | 1.0416 | 1.9032 |
| K12 | Odd | 3 | 40 | 12 | 2 | 3 | 94 | 318 | 75.0733 | 48.2397 | 1 | 0.608 | 1.102 | 0.9716 | 1.7632 |
| K12 | Odd | 4 | 12 | 32 | 2 | 3 | 74 | 290 | 79.1202 | 73.8557 | 2 | 0.4619 | 1.3155 | 1.1424 | 2.1047 |
| K12 | Odd | 5 | 36 | 32 | 2 | 3 | 74 | 314 | 88.8369 | 58.815 | 1 | 0.9605 | 1.1901 | 1.0421 | 1.9042 |
| K12 | Even | 1 | 40 | 28 | 2 | 2 | 78 | 318 | 87.6584 | 55.2222 | 1 | 0.8407 | 1.1602 | 1.0181 | 1.8563 |
| K12 | Even | 2 | 24 | 28 | 2 | 2 | 78 | 302 | 79.6241 | 64.7223 | 2 | 0.1574 | 1.2394 | 1.0815 | 1.983 |
| K12 | Even | 3 | 8 | 28 | 2 | 2 | 78 | 286 | 74.2159 | 75.9638 | 2 | 0.5321 | 1.333 | 1.1564 | 2.1329 |
| K12 | Even | 4 | 36 | 8 | 2 | 2 | 98 | 314 | 69.4262 | 48.5035 | 1 | 0.6168 | 1.1042 | 0.9734 | 1.7667 |
| K12 | Even | 5 | 12 | 8 | 2 | 2 | 98 | 290 | 56.4624 | 67.0679 | 2 | 0.2356 | 1.2589 | 1.0971 | 2.0142 |
| T40 | Odd | 1 | 12 | 10 | 1 | 2 | 96 | 290 | 58.3095 | 67.8337 | 2 | 0.2611 | 1.2653 | 1.1022 | 2.0244 |
| T40 | Odd | 2 | 36 | 10 | 1 | 2 | 96 | 314 | 70.9366 | 49.5739 | 1 | 0.6525 | 1.1131 | 0.9805 | 1.781 |
| T40 | Odd | 3 | 12 | 30 | 1 | 2 | 76 | 290 | 77.201 | 73.4429 | 2 | 0.4481 | 1.312 | 1.1396 | 2.0992 |
| T40 | Odd | 4 | 36 | 30 | 1 | 2 | 76 | 314 | 87.1321 | 58.134 | 1 | 0.9378 | 1.1845 | 1.0376 | 1.8951 |
| T40 | Even | 1 | 12 | 10 | 1 | 2 | 96 | 290 | 58.3095 | 67.8337 | 2 | 0.2611 | 1.2653 | 1.1022 | 2.0244 |
| T40 | Even | 2 | 36 | 10 | 1 | 2 | 96 | 314 | 70.9366 | 49.5739 | 1 | 0.6525 | 1.1131 | 0.9805 | 1.781 |
| T40 | Even | 3 | 12 | 30 | 1 | 2 | 76 | 290 | 77.201 | 73.4429 | 2 | 0.4481 | 1.312 | 1.1396 | 2.0992 |
| T40 | Even | 4 | 36 | 30 | 1 | 2 | 76 | 314 | 87.1321 | 58.134 | 1 | 0.9378 | 1.1845 | 1.0376 | 1.8951 |
| C20 with single picks only (check case, not the base pattern) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| C20 singles | Odd | 1 | 9 | 13 | 1 | 5 | 93 | 287 | 60.0833 | 71.5651 | 2 | 0.3855 | 1.2964 | 1.1271 | 2.0742 |
| C20 singles | Odd | 2 | 23 | 13 | 1 | 5 | 93 | 301 | 65.8635 | 59.9314 | 1 | 0.9977 | 1.1994 | 1.0495 | 1.9191 |
| C20 singles | Odd | 3 | 37 | 13 | 1 | 5 | 93 | 315 | 73.8783 | 50.4923 | 1 | 0.6831 | 1.1208 | 0.9866 | 1.7932 |
| C20 singles | Odd | 4 | 13 | 31 | 1 | 5 | 75 | 291 | 78.4474 | 72.951 | 2 | 0.4317 | 1.3079 | 1.1363 | 2.0927 |
| C20 singles | Odd | 5 | 35 | 31 | 1 | 5 | 75 | 313 | 87.4643 | 59.0362 | 1 | 0.9679 | 1.192 | 1.0436 | 1.9071 |
| C20 singles | Even | 1 | 39 | 27 | 1 | 4 | 79 | 317 | 86.267 | 55.3889 | 1 | 0.8463 | 1.1616 | 1.0193 | 1.8585 |
| C20 singles | Even | 2 | 25 | 27 | 1 | 4 | 79 | 303 | 79.1581 | 63.7587 | 2 | 0.1253 | 1.2313 | 1.0751 | 1.9701 |
| C20 singles | Even | 3 | 11 | 27 | 1 | 4 | 79 | 289 | 74.0405 | 73.5231 | 2 | 0.4508 | 1.3127 | 1.1402 | 2.1003 |
| C20 singles | Even | 4 | 35 | 9 | 1 | 4 | 97 | 313 | 69.527 | 49.6669 | 1 | 0.6556 | 1.1139 | 0.9811 | 1.7822 |
| C20 singles | Even | 5 | 13 | 9 | 1 | 4 | 97 | 291 | 57.7754 | 66.541 | 2 | 0.218 | 1.2545 | 1.0936 | 2.0072 |
| Slip sheet cycle: pick station to magazine (empty), grip, magazine to pallet (loaded), release, pallet to pick station (empty). Once per pallet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (5 more rows and more columns in the original file)

**Sheet: Reach**

| Reach check: every pick and place height |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Radii from sheet Moves and the layout positions, both stations. Limits from HQ-26-1187 section 3, interpolated. Margins in mm. Negative = outside. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. HP-160/31 on R300 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Position | Flange height AFF, in | Nearest radius, in | Farthest radius, in | Above mounting plane, mm | Nearest, mm | Farthest, mm | Published min, mm | Published max, mm | 95% of max, mm | Margin to min | Margin to 95% max | Result |   |   |   |
| B40 bottom layer, at rest | 27.5 | 56.4624 | 88.8369 | 398.5 | 1434.14 | 2256.46 | 1139.7 | 3101.88 | 2946.79 | 294.444 | 690.328 | OK |   |   |   |
| B40 bottom layer, arriving | 35.5 | 56.4624 | 88.8369 | 601.7 | 1434.14 | 2256.46 | 1147.8 | 3105.93 | 2950.64 | 286.348 | 694.177 | OK |   |   |   |
| B40 top layer, at rest | 72.5 | 56.4624 | 88.8369 | 1541.5 | 1434.14 | 2256.46 | 1256.68 | 2883.48 | 2739.31 | 177.464 | 482.848 | OK |   |   |   |
| B40 top layer, arriving | 80.5 | 56.4624 | 88.8369 | 1744.7 | 1434.14 | 2256.46 | 1240.42 | 2704.66 | 2569.43 | 193.72 | 312.973 | OK |   |   |   |
| B20 bottom layer, at rest | 27.5 | 55.1543 | 90.2109 | 398.5 | 1400.92 | 2291.36 | 1139.7 | 3101.88 | 2946.79 | 261.22 | 655.43 | OK |   |   |   |
| B20 bottom layer, arriving | 35.5 | 55.1543 | 90.2109 | 601.7 | 1400.92 | 2291.36 | 1147.8 | 3105.93 | 2950.64 | 253.124 | 659.279 | OK |   |   |   |
| B20 top layer, at rest | 75.5 | 55.1543 | 90.2109 | 1617.7 | 1400.92 | 2291.36 | 1250.58 | 2816.42 | 2675.6 | 150.336 | 384.247 | OK |   |   |   |
| B20 top layer, arriving | 83.5 | 55.1543 | 90.2109 | 1820.9 | 1400.92 | 2291.36 | 1353.44 | 2561.04 | 2432.98 | 47.48 | 141.628 | OK |   |   |   |
| C20 bottom layer, at rest | 27.5 | 57.7754 | 87.4643 | 398.5 | 1467.5 | 2221.59 | 1139.7 | 3101.88 | 2946.79 | 327.796 | 725.193 | OK |   |   |   |
| C20 bottom layer, arriving | 35.5 | 57.7754 | 87.4643 | 601.7 | 1467.5 | 2221.59 | 1147.8 | 3105.93 | 2950.64 | 319.7 | 729.043 | OK |   |   |   |
| C20 top layer, at rest | 75.5 | 57.7754 | 87.4643 | 1617.7 | 1467.5 | 2221.59 | 1250.58 | 2816.42 | 2675.6 | 216.912 | 454.01 | OK |   |   |   |
| C20 top layer, arriving | 83.5 | 57.7754 | 87.4643 | 1820.9 | 1467.5 | 2221.59 | 1353.44 | 2561.04 | 2432.98 | 114.056 | 211.392 | OK |   |   |   |
| K12 bottom layer, at rest | 27.5 | 56.4624 | 88.8369 | 398.5 | 1434.14 | 2256.46 | 1139.7 | 3101.88 | 2946.79 | 294.444 | 690.328 | OK |   |   |   |
| K12 bottom layer, arriving | 35.5 | 56.4624 | 88.8369 | 601.7 | 1434.14 | 2256.46 | 1147.8 | 3105.93 | 2950.64 | 286.348 | 694.177 | OK |   |   |   |
| K12 top layer, at rest | 67.5 | 56.4624 | 88.8369 | 1414.5 | 1434.14 | 2256.46 | 1249.74 | 2954.2 | 2806.49 | 184.404 | 550.032 | OK |   |   |   |
| K12 top layer, arriving | 75.5 | 56.4624 | 88.8369 | 1617.7 | 1434.14 | 2256.46 | 1250.58 | 2816.42 | 2675.6 | 183.56 | 419.145 | OK |   |   |   |
| T40 bottom layer, at rest | 27.5 | 58.3095 | 87.1321 | 398.5 | 1481.06 | 2213.15 | 1139.7 | 3101.88 | 2946.79 | 341.362 | 733.631 | OK |   |   |   |
| T40 bottom layer, arriving | 35.5 | 58.3095 | 87.1321 | 601.7 | 1481.06 | 2213.15 | 1147.8 | 3105.93 | 2950.64 | 333.266 | 737.481 | OK |   |   |   |
| T40 top layer, at rest | 63.5 | 58.3095 | 87.1321 | 1312.9 | 1481.06 | 2213.15 | 1237.55 | 2994.84 | 2845.1 | 243.514 | 631.943 | OK |   |   |   |
| T40 top layer, arriving | 71.5 | 58.3095 | 87.1321 | 1516.1 | 1481.06 | 2213.15 | 1258.71 | 2905.83 | 2760.54 | 222.35 | 547.385 | OK |   |   |   |
| Pick station, gripping | 52 | 49.5 | 57 | 1020.8 | 1257.3 | 1447.8 | 1156.66 | 3065.84 | 2912.55 | 100.644 | 1464.75 | OK |   |   |   |
| Pick station, lifted 8 in | 60 | 49.5 | 57 | 1224 | 1257.3 | 1447.8 | 1221.68 | 3025.2 | 2873.94 | 35.62 | 1426.14 | OK |   |   |   |
| Magazine, top sheet at 12 in | 34 | 108.674 | 108.674 | 563.6 | 2760.32 | 2760.32 | 1152.37 | 3107.46 | 2952.08 | 1607.95 | 191.768 | OK |   |   |   |
| Magazine, top sheet at 40 in | 62 | 108.674 | 108.674 | 1274.8 | 2760.32 | 2760.32 | 1232.98 | 3010.08 | 2859.58 | 1527.34 | 99.2609 | OK |   |   |   |
| Slip sheet on pallet, at rest | 27.5 | 72.4707 | 72.4707 | 398.5 | 1840.76 | 1840.76 | 1139.7 | 3101.88 | 2946.79 | 701.055 | 1106.03 | OK |   |   |   |
| Slip sheet on pallet, arriving | 35.5 | 72.4707 | 72.4707 | 601.7 | 1840.76 | 1840.76 | 1147.8 | 3105.93 | 2950.64 | 692.959 | 1109.88 | OK |   |   |   |
| B. Smallest margin for every arm and riser, mm (smaller of margin to min and margin to 95% max). "out" = the arm cannot reach that height. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Position |   |   |   | HP-100/24 None | HP-100/24 R300 | HP-100/24 R600 | HP-160/31 None | HP-160/31 R300 | HP-160/31 R600 | HP-300/31 None | HP-300/31 R300 | HP-300/31 R600 | HX-180/27 None | HX-180/27 R300 | HX-180/27 R600 |
| B40 bottom layer, at rest |   |   |   | -20.044 | -8.815 | -72.028 | 297.964 | 294.444 | 21.1444 | 300.024 | 251.664 | -50.3756 | 264.956 | 276.185 | 139.624 |
| B40 bottom layer, arriving |   |   |   | -47.0164 | -12.6872 | -12.4934 | 292.008 | 286.348 | 313.804 | 304.144 | 292.28 | 220.688 | 237.984 | 272.313 | 272.507 |
| B40 top layer, at rest |   |   |   | out | out | -162.905 | 47.7444 | 177.464 | 206.864 | 94.3444 | 195.804 | 226.864 | out | -120.231 | 158.803 |
| B40 top layer, arriving |   |   |   | out | out | -373.619 | out | 193.72 | 180.78 | out | 203.932 | 200.78 | out | -498.589 | 1.1714 |
| B20 bottom layer, at rest |   |   |   | -54.9419 | -43.7129 | -106.926 | 264.74 | 261.22 | -12.08 | 266.8 | 218.44 | -83.6 | 230.058 | 241.287 | 106.4 |
| B20 bottom layer, arriving |   |   |   | -81.9143 | -47.5851 | -47.3913 | 258.784 | 253.124 | 280.58 | 270.92 | 259.056 | 187.464 | 203.086 | 237.415 | 237.609 |
| B20 top layer, at rest |   |   |   | out | out | -273.389 | -107.4 | 150.336 | 162.796 | -30.32 | 165.628 | 182.796 | out | -297.013 | 67.6195 |
| B20 top layer, arriving |   |   |   | out | out | out | out | 47.48 | 142.592 | out | 85.84 | 161.756 | out | out | -116.772 |
| C20 bottom layer, at rest |   |   |   | 14.8213 | 26.0503 | -37.1627 | 331.316 | 327.796 | 54.4959 | 333.376 | 285.016 | -17.0241 | 299.821 | 311.05 | 172.976 |
| C20 bottom layer, arriving |   |   |   | -12.1511 | 22.1781 | 22.3719 | 325.36 | 319.7 | 347.156 | 337.496 | 325.632 | 254.04 | 272.849 | 307.178 | 307.372 |
| C20 top layer, at rest |   |   |   | out | out | -203.625 | -40.8241 | 216.912 | 229.372 | 36.2559 | 232.204 | 249.372 | out | -227.25 | 137.383 |
| C20 top layer, arriving |   |   |   | out | out | out | out | 114.056 | 209.168 | out | 152.416 | 228.332 | out | out | -47.0085 |
| K12 bottom layer, at rest |   |   |   | -20.044 | -8.815 | -72.028 | 297.964 | 294.444 | 21.1444 | 300.024 | 251.664 | -50.3756 | 264.956 | 276.185 | 139.624 |
| K12 bottom layer, arriving |   |   |   | -47.0164 | -12.6872 | -12.4934 | 292.008 | 286.348 | 313.804 | 304.144 | 292.28 | 220.688 | 237.984 | 272.313 | 272.507 |
| K12 top layer, at rest |   |   |   | out | -341.486 | -109.819 | 191.304 | 184.404 | 247.504 | 202.724 | 204.404 | 267.504 | -442.357 | 25.271 | 192.585 |
| K12 top layer, arriving |   |   |   | out | out | -238.491 | -74.1756 | 183.56 | 196.02 | 2.9044 | 198.852 | 216.02 | out | -262.115 | 102.517 |
| T40 bottom layer, at rest |   |   |   | 23.2591 | 34.4881 | -28.7249 | 344.882 | 341.362 | 68.0618 | 346.942 | 298.582 | -3.4582 | 308.259 | 319.488 | 186.542 |
| T40 bottom layer, arriving |   |   |   | -3.7133 | 30.6159 | 30.8097 | 338.926 | 333.266 | 360.722 | 351.062 | 339.198 | 267.606 | 281.287 | 315.616 | 315.81 |
| T40 top layer, at rest |   |   |   | out | -190.081 | -24.0471 | 230.094 | 243.514 | 326.934 | 245.578 | 263.514 | 346.934 | -209.875 | 149.651 | 262.914 |
| T40 top layer, arriving |   |   |   | out | out | -108.985 | 135.302 | 222.35 | 261.91 | 171.742 | 241.706 | 281.91 | out | -29.6331 | 208.863 |
| Pick station, gripping |   |   |   | 290.308 | 334.804 | 421.46 | 18.804 | 100.644 | 123.796 | 38.804 | 120.644 | 124.964 | 220.132 | 263.14 | 329.124 |
| Pick station, lifted 8 in |   |   |   | out | 310.42 | 364.66 | -0.78 | 35.62 | 113.38 | 18.26 | 55.62 | 127.3 | 189.86 | 222.5 | 288.58 |
| Magazine, top sheet at 12 in |   |   |   | -545.082 | -513.649 | -517.798 | 171.734 | 191.768 | 176.219 | 176.051 | 191.768 | 176.219 | -260.082 | -228.649 | -232.798 |
| Magazine, top sheet at 40 in |   |   |   | out | -696.702 | -561.985 | -48.8479 | 99.2609 | 159.058 | -27.0055 | 109.703 | 167.6 | -686.093 | -367.106 | -276.985 |
| Slip sheet on pallet, at rest |   |   |   | 395.659 | 406.888 | 343.675 | 704.575 | 701.055 | 427.755 | 706.635 | 658.275 | 356.235 | 680.659 | 691.888 | 546.235 |
| Slip sheet on pallet, arriving |   |   |   | 368.686 | 403.015 | 403.209 | 698.619 | 692.959 | 720.415 | 710.755 | 698.891 | 627.299 | 653.686 | 688.015 | 688.209 |

**Sheet: Clearances**

| Curtain distance and clearances, SK-2-131 Rev A |   |   |   |   |
|---|---|---|---|---|
| Curtain distance S = 1,600 x T + 850 mm (ES-114 4.4) |   |   |   |   |
|   |   | Value | Unit |   |
| Robot stop time |   | 0.48 | s |   |
| Curtain response |   | 0.022 | s |   |
| Safety controller |   | 0.04 | s |   |
| T |   | 0.542 | s |   |
| S |   | 1717.2 | mm |   |
| S |   | 67.6063 | in |   |
| Base swing radius |   | 31.4961 | in |   |
| Clearance, in | ES-114 | Required | Shown | Result |
| Curtain to station A 8 in. line | 4.4 | 67.6063 | 102 | OK |
| Curtain to station B 8 in. line | 4.4 | 67.6063 | 102 | OK |
| Curtain to base swing (not asked for in 4.4, same S applied) | - | 67.6063 | 68.5039 | OK |
| West fence to station A 8 in. line | 4.1 | 20 | 21 | OK |
| East fence to station B 8 in. line | 4.1 | 20 | 21 | OK |
| North fence to magazine 8 in. line | 4.1 | 20 | 21 | OK |
| Station A pallet to base swing | 4.2 | 4 | 13.626 | OK |
| Station B pallet to base swing | 4.2 | 4 | 13.626 | OK |
| PS-48 end stop (2 in. plate) to base swing | 4.2 | 4 | 9.5039 | OK |
| Fence and curtain posts to north aisle line | 4.3 | 12 | 23 | OK |
| Magazine to station B pallet, so the two 8 in. zones do not overlap | - | 16 | 16 | OK |
| The rest of the clearances are in the table on the drawing. |   |   |   |   |

## SK-2-131\_RevA\_Line2\_palletizing\_cell.dxf

[Open the file](output/SK-2-131_RevA_Line2_palletizing_cell.dxf) · CAD drawing (DXF), 274 KB

```
Drawing with 702 objects on the layers 0, Defpoints, E-WALL, E-COL, E-CONV, E-EQPT, E-RACK, E-AISLE, E-EGRESS, E-ELEC, E-OVHD, E-GRID, E-DIM, E-TEXT, E-TITLE, N-ROBOT, N-CONV, N-PALLET, N-GUARD, N-SAFETY, N-CTRL, N-DIM, N-TEXT
Text in the drawing:
3
4
B
A
BAGGING ROOM (NORTH OF WALL)
COL B-3, W10
COL B-4, W10
24" SQ GUARD
EX. CV-207 LINE 2
FLATTENER / TRANSFER
30" BF, 36" OA
T.O.R. 30" AFF, FLOW SOUTH
DISCHARGE END FIXED
DOOR 14 (EXIT)
44" EGRESS PATH - KEEP CLEAR
LP-2B (480V)
42" x 36" ELEC. CLR
RACK R12 - FACES WEST
STRETCH WRAPPER W-2
65" TURNTABLE
LANE 1
LANE 2
LANE 3
LANE 4
OUTBOUND STAGING
12'-0" FORK TRUCK AISLE - KEEP CLEAR (NO EQUIPMENT NORTH LINE TO SOUTH LINE)
24" DUCT OVER, U/S 10'-0" AFF (LOWEST OVERHEAD ITEM THIS BAY)
AREA AVAILABLE FOR
LINE 2 PALLETIZING CELL
(HAND STACK STATIONS H1-H3 TO BE REMOVED)
H1
H2
H3
NOTES
1. DIMENSIONS IN INCHES. MODEL SPACE 1:1.
2. ORIGIN = COLUMN LINE 3 x SOUTH EDGE OF AISLE.
3. SLAB: 8" REINFORCED, 4000 PSI. NO
    EXPANSION JOINTS BETWEEN COL LINES 3 & 4.
4. ROOM IS UNCLASSIFIED SOUTH OF THE A-LINE
    WALL PER 2025 DHA.
5. CLEAR OPENING IN A-LINE WALL FOR CV-207
    IS 48" W x 48" H.
6. RACK R12 IS LOADED FROM ITS WEST SIDE.
7. H1-H3 ARE FLOOR POSITIONS ONLY.
8. FIELD VERIFIED 11/12/26.
N
BLUE RIVER HARDWOOD PELLET CO.
KANSAS CITY, MO
FINISHED GOODS - BAY A/B-3/4
LINE 2 DISCHARGE, EXISTING CONDITIONS
DWG NO.  A-2-107        REV  D
SCALE  3/8" = 1'-0" (ANSI D)
DRAWN  D. DELGADO     11/12/26
REV D: H1-H3, DOOR 14 PATH, DUCT HT UPDATED
PALLET STATION A
PALLET STATION B
48 x 40 GMA
SM-5440
SLIP SHEET MAGAZINE
PS-48
PICK STA
NEW INFEED
CONVEYOR
T.O.R. 30"
TG-48
CP-1
ROBOT CONTROLLER
40W x 24D x 66H
42" CLEAR
AT DOORS
HMI-A
HMI-B
FLOOR LOOP A
FLOOR LOOP B
RST-1 RESET
GT-1 GATE, 40" CLR
GUARD-LOCKED
SWINGS IN
DR-1 LOADING DOOR
54" CLR, GUARD-LOCKED
LC-A CURTAIN
LC-B CURTAIN
RB-1 HP-160/31
ON R300 RISER
BASE SWING
R31.5 (800 mm)
MIN. REACH
AT TOP LAYER
R53.3
95% REACH LIMIT
AT TOP LAYER
R95.8
8" LINE
(TYP 4)
FENCE 84" H
MESH, 2" POSTS
FORK
TRUCK
FORK
TRUCK
12'-0" FORK TRUCK AISLE (A-2-107)
A
A
PLAN
SCALE 1/2" = 1'-0"
24" DUCT OVER (EXISTING), U/S 10'-0" AFF
HIGHEST POINT OF ARM IN MOTION
HP-160/31
TR-BC-92
BASE SWING
R300 RISER
FENCE
ELEVATION A-A, LOOKING NORTH
SCALE 1/2" = 1'-0". FULL PALLET AT STATION A: C20, 9 LAYERS, TALLEST LOAD. FLANGE AT 83.5":
TOP LAYER BAG ARRIVING 8" ABOVE REST. ARM OUTLINE IS SCHEMATIC.
EQUIPMENT SCHEDULE
X = FROM COL LINE 3, Y = FROM NORTH AISLE LINE, TO CENTER OF ITEM, INCHES
TAG
ITEM
SIZE / DATA
X
Y
RB-1
ROBOT, HALVORSEN HP-160/31
160 kg, SWING R31.5
150
124

RISER, HALVORSEN R300
39.4 x 39.4 x 11.8 H
150
124

TOOL, TRI-RIVERS TR-BC-92
32 x 28, 92 kg
-
-
PS-48
PICK STATION, END STOP SOUTH
36 W x 48 L, T.O.R. 30
150
191
INFEED
NEW POWERED CONVEYOR
36 W x 97 L, T.O.R. 30
150
263.5
TG-48
TUNNEL GUARD
42 W x 48 L
150
278
STA. A
PALLET STATION A
40 W x 48 (N-S)
86
158
STA. B
PALLET STATION B
40 W x 48 (N-S)
214
158
SM-5440
SLIP SHEET MAGAZINE
54 W x 46, SHEET 12-40 AFF
199
221
LC-A/B
3-BEAM LIGHT CURTAINS, MUTED
66 CLEAR OPENING
86 / 214
24
GT-1
PERSONNEL GATE, GUARD-LOCKED
40 CLEAR
36
228
DR-1
MAGAZINE DOOR, GUARD-LOCKED
54 CLEAR, 2 LEAVES
200
274
CP-1
ROBOT CONTROLLER
40 W x 24 D x 66 H
94
290
HMI-A/B
HMI + PALLET RELEASE STATIONS
8 x 14
47 / 253
51
RST-1
GATE RESET STATION
7 x 8
31.5
256
CLEARANCES
INCHES, CLEAR DIMENSION TO FACE
ITEM
ES-114
REQUIRED
SHOWN
CURTAIN TO NEAREST 8" LINE (STATION A OR B)
4.4
67.6
102
CURTAIN TO BASE SWING (SAME S APPLIED)
-
67.6
68.5
CURTAIN OPENING, CENTERED ON PALLET
4.4
64
66
8" LINES TO FENCE
4.1
20
21
BASE SWING TO FENCE
4.1
20
65.5
PALLET TO BASE SWING
4.2
4
13.6
PS-48 END STOP TO BASE SWING
4.2
4
9.5
TUNNEL OUTER END TO PS-48
4.5
48
87
FENCE AND CURTAIN POSTS TO AISLE LINE
4.3
12
23
FENCE TO COLUMN GUARD / RACK R12 / A-LINE WALL
4.3
6
39 / 47 / 85
FENCE TO DOOR 14 EGRESS PATH
4.3
CLEAR
17
CLEAR IN FRONT OF CP-1 DOORS
4.9
42
42
ARM HIGH POINT TO DUCT
2.4
6
11.7
NOTES
1. DIMENSIONS IN INCHES. MODEL SPACE 1:1. BASE PLAN IS A-2-107 REV D, ITS LAYERS UNCHANGED.
2. DESIGN TO ES-114 REV C. FENCE DIMS ARE TO POST FACES. FENCE 84" H, SWEEP GAP 6" MAX.
3. CURTAIN: T = 0.48 ROBOT + 0.022 CURTAIN + 0.040 CONTROLLER = 0.542 s.
    S = 1,600 x 0.542 + 850 = 1,717 mm = 67.6". BASE SWING GOVERNS THE LAYOUT.
4. TOP LAYER REACH: FLANGE 83.5" AFF = 1,821 mm ABOVE MOUNTING PLANE. 95% OF MAX = R95.8,
    MIN = R53.3. FARTHEST FLANGE TARGET R90.2, NEAREST R55.2 (B20, C20).
5. LOOP A OR B MUTES ITS CURTAIN FOR A TRUCK ONLY WHILE THE SAFETY ZONE HOLDS THE ROBOT
    OUT OF THAT STATION. A PERSON ON FOOT STOPS THE CELL.
6. T40 TRAYS MUST REACH PS-48 WITH THE PRINTED FACE LEADING (SOUTH), EVERY TRAY.
7. H1-H3 ARE REMOVED. CV-207, DUCT, RACK R12 AND DOOR 14 PATH ARE NOT MOVED.
8. FIELD VERIFY CV-207 DISCHARGE BEFORE FABRICATION.
BLUE RIVER HARDWOOD PELLET CO.
KANSAS CITY, MO
FINISHED GOODS, LINE 2
ROBOTIC PALLETIZING CELL, CONCEPT LAYOUT
DWG NO.  SK-2-131
REV  A
SCALE 1/2" = 1'-0"  (ANSI D)
SHEET 1 OF 1    WO ENG-26-0418
DRAWN
DATE
APPROVED  C. SULLIVAN
DATE
REV A: CONCEPT, FOR APPROVAL AND FIRM QUOTES. NOT FOR CONSTRUCTION.
NEW WORK (LAYERS N-*) IS DWG SK-2-131 REV A.
TITLE BLOCK, NOTES, ELEVATION: X = 1000.
PLOT FROM LAYOUT TAB "SK-2-131".
```

## SK-2-131\_RevA\_Line2\_palletizing\_cell.pdf

[Open the file](output/SK-2-131_RevA_Line2_palletizing_cell.pdf) · PDF, 607 KB

1 drawn or scanned page (607 KB).
