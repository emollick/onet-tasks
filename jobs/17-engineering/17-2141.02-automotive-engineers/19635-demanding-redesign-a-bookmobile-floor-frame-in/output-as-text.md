# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2611\_memo.docx

[Open the file](output/2611_memo.docx) · Word document, 39 KB

**Job 2611: aluminum floor subframe**

To: Elizabeth Nguyen Date: April 14, 2026 Prepared by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

The floor works in aluminum, all from Omar's stock, and it meets both of Linh's limits. It takes out **333 lb, not 450**. Full of books and fuel with two crew, the rear axle has **51 lb in hand, not 150**. Leaving one large print shelf out of bay C3 brings that to 180. Judith cannot use the 450 lb, the 10 percent or the 150 gallons. New wording is below.

**Unit 1 needs a call this week.** From its own scale ticket, 2407 with two crew and half a tank is about 36 lb over a 9,600 lb rear axle rating, and 233 lb over with a full tank. I assumed its door label matches 2611.

#### What I need from you

| **What**                                                                                                                                                                                                          | **Who**      | **By**                  |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------|-------------------------|
| Send Judith the new paragraph.                                                                                                                                                                                    | You          | Fri Apr 17              |
| Release the stock to Omar. His list holds 10 working days. Have him cut the 19 crossmembers; 20 cuts are free.                                                                                                    | You          | Fri Apr 24              |
| Have Samir check the design and fill in CHKD before metal is cut. I replaced the steel limits in DB-02 with Aluminum Design Manual values and did not have the book to check them against.                        | Samir        | Before cutting          |
| Ask Judith to give up one large print shelf in C3 (110 lb, 1 shelf of 36). She signed layout L3, so it is her decision.                                                                                           | You / Tamika | Before shelving         |
| Unit 1: read the door label and weigh it loaded. Until then keep the tank low. If it has the same shelves as 2611, taking the three large print shelves out of C3 leaves about 154 lb in hand with a full tank.   | You / Judith | This week               |
| Send Linh the deflection sheet. Ask her two things: does her base track fit an edge angle with the flat leg on top, and what does the bonded kit weigh? Every 10 lb of extra wall costs 9 lb of rear axle margin. | You / Linh   | Before welding the edge |

#### What I picked and why

**Crossmembers.** Same 14 stations. Single 4 in. channels at CM-1 to 4 and CM-14, single 4 in. I-beams at CM-5, 6, 11 and 13, and a pair of 4 in. channels at CM-12 under the generator. CM-7 to CM-10 are pairs of 3 in. I-beams on 1 in. spacers, because nothing deeper clears the canister and the tires at full travel. The worst edge drop is 0.118 in. against 0.125. The worst step between posts is 0.026 against 0.030.

**Sills and mounts.** 3 x 2 x 1/4 tube on the same ten body mounts, with plastic pads and liners between the aluminum and the steel rail. A 3 in. channel would save another 34 lb, but it would not reach 150 either, and it is poor against side load and twist.

**Bolted, not welded all round.** This goes against what Marvin asked for. Welding cuts the fatigue limit to 1.8 ksi, and 13 of the 14 crossmembers would be over it at the sill. Bolts go through the bottom flange, which is in compression. Albert still welds the edge angles and the mount brackets, where the stress is low.

**Deck.** Marvin's treated ply stays, but its copper attacks aluminum. It needs epoxy primer, a full bed of sealant and stainless screws, plus a 3/16 in. rabbet along both edges. Nobody may put a hole in a top flange within 24 in. of center. That goes for the ramp, desk, wiring and generator as well.

#### Weight

| **Full of books and fuel, two crew** | **2407 steel** | **2611 aluminum** | **2611, one shelf out** | **Rating**     |
|--------------------------------------|----------------|-------------------|-------------------------|----------------|
| Subframe, lb                         | 840            | 507               | 507                     |                |
| Front axle, lb                       | 4,207          | 4,159             | 4,178                   | 5,000          |
| Rear axle, lb                        | 9,833          | 9,549             | 9,420                   | 9,600          |
| **Rear in hand, lb**                 | **-233**       | **51**            | **180**                 | **150 wanted** |
| Gross, lb                            | 14,041         | 13,708            | 13,598                  | 14,500         |

450 lb cannot be reached. It would leave 390 lb for the whole frame, and the crossmembers, sills and edge angles alone weigh 424. The kit sets how stiff the floor must be, and aluminum is a third as stiff as steel. If Judith will not give up a shelf, filling to 41 gal instead of 55 gives 152 lb, but only if every driver holds to it. The other options are on the Axle weights tab. These figures start from the 2407 scale ticket and assume everything but the subframe weighs the same, so weigh 2611 loaded before delivery.

#### What Judith can say

> "The new bookmobile will be built on an aluminum floor frame that is more than 300 pounds lighter than the steel frame in our current bookmobile. The lower weight is expected to save a small amount of gasoline, likely less than 20 gallons a year when the new bookmobile runs all of our current routes."

The log shows 1,673 gallons. The generator burned about 393 of them, and weight does not change that. Taking 333 lb off a 13,870 lb vehicle should save about 1 percent of the driving fuel, or 9 to 18 gallons a year. In the first year unit 2 runs alternate weeks, so expect half. That is too small to show in pump records, so she should report on the frame weight. Marvin should weigh the finished frame before it goes on, to back up the 300.

#### Still open

**2407 welds.** Run through the same sums, 10 of 14 steel crossmembers are past DB-02's own fatigue limit at the sill weld. Samir's 2407 calculation is not in the folder, so this may have an explanation. Have the sill welds on unit 1 looked at when it is in for weighing.

**Mount bracket hole.** The folder does not show where the bracket bolts to the chassis. Marvin should make one MB-2, mark the hole off the unit and try it before making the other nine.

## 2611\_subframe\_calcs.xlsx

[Open the file](output/2611_subframe_calcs.xlsx) · Excel workbook, 72 KB

**Sheet: Summary**

| Job 2611 - aluminum floor subframe - results |   |   |   |   |
|---|---|---|---|---|
| Every figure on this page is pulled from the other tabs. |   |   |   |   |
| Question | Result | Limit or target | Status | Where |
| Worst edge drop at a post, in | 0.1182 | 0.125 | OK | Deflection sheet |
| Worst difference between neighbor posts, in | 0.0258 | 0.03 | OK | Deflection sheet |
| Crossmembers, worst 3x static, ksi | 9.2215 | 17.5 | OK | CM calc |
| Crossmembers, worst fatigue range, plain, ksi | 3.0738 | 10.2 | OK | CM calc |
| Crossmembers, worst fatigue range at a deck screw, ksi | 2.1913 | 2.5 | OK | CM calc. No top flange holes inboard of Y = 24 |
| Same crossmembers if welded all round at the sill, ksi | 3.0738 | 1.8 | NO - so bolted | CM calc column Q |
| Sills, worst 3x static, ksi | 11.6149 | 17.5 | OK | Sills |
| Sills, worst fatigue range, plain, ksi | 3.8716 | 10.2 | OK | Sills |
| Subframe weight, lb | 507.354 |   |   | Weight vs 2407 |
| Weight out against 2407, lb | 332.666 | 450 | SHORT of 450 | Weight vs 2407 |
| In hand, gross, lb | 792.166 | 150 | OK | Axle weights |
| In hand, front axle, lb | 840.887 | 150 | OK | Axle weights |
| In hand, rear axle, lb | 51.2789 | 150 | SHORT | Axle weights |
| In hand, rear axle, one large print shelf out of C3, lb | 180.263 | 150 | OK | Axle weights |
| Driving fuel saved, all four routes, gal a year, low to high | 9 to 18 | 150 | NO | Fuel |
| Stock on hand covers the cut list | 11 | 11 | OK | Cut list, lines OK |
| This is a working design by DB-02 rev C with the steel limits replaced by aluminum ones. It has not been checked by a second person. Have Samir check it and fill in the CHKD block before metal is cut. |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Blue = typed in from the job folder or a handbook. Black = formula. |   |   |   |   |   |   |   |   |   |
| Constants |   |   |   |   |   |   |   |   |   |
| Item | Value | Unit | Source |   |   |   |   |   |   |
| E, 6061-T6 | 10000 | ksi | Handbook 10,000 to 10,100. Low end used. |   |   |   |   |   |   |
| Sill centerline Y | 15.5 | in | DB-02 sect. 2 |   |   |   |   |   |   |
| Wall post line Y | 47 | in | Blue Mound 04/01/2026 |   |   |   |   |   |   |
| Crossmember half length | 47.5 | in | As SF-2407 |   |   |   |   |   |   |
| Body length | 192 | in | Loads workbook |   |   |   |   |   |   |
| Side wall plus half the roof | 4.6 | lb/in per side | Loads workbook |   |   |   |   |   |   |
| Deck, vinyl, subframe allowance | 6 | lb/sq ft | Loads workbook |   |   |   |   |   |   |
| Front bulkhead, CM-1 | 64 | lb total | Loads workbook |   |   |   |   |   |   |
| Rear wall and door, CM-14 | 118 | lb total | Loads workbook |   |   |   |   |   |   |
| Front AC, CM-5 | 110 | lb total | Loads workbook |   |   |   |   |   |   |
| Rear AC, CM-12 | 110 | lb total | Loads workbook |   |   |   |   |   |   |
| Desk, street, CM-2/3/4, Y 36 | 174 | lb total | Loads workbook |   |   |   |   |   |   |
| Ramp and door, curb, CM-2/3/4, Y 42 | 165 | lb total | Loads workbook |   |   |   |   |   |   |
| Generator, street, CM-12/13, Y 38 | 300 | lb total | Loads workbook |   |   |   |   |   |   |
| Return cabinet, curb, CM-13/14, Y 36 | 140 | lb total | Loads workbook |   |   |   |   |   |   |
| Shelf bay center Y | 40 | in | Loads workbook |   |   |   |   |   |   |
| Nearest top flange hole to center, Y | 24 | in | This design, SF-2611 note 4 |   |   |   |   |   |   |
| Allowable stress, 6061-T6 (replaces the A36 table in DB-02 sect. 4 for this job) |   |   |   |   |   |   |   |   |   |
| Case | ksi |   | Where it comes from |   |   |   |   |   |   |
| B, road shock, 3.0 x static, away from welds | 17.5 |   | Half of 35 ksi minimum yield |   |   |   |   |   |   |
| B, road shock, within 1 in. of a weld | 7.5 |   | Half of 15 ksi, the welded yield of 6061-T6, 5356 filler |   |   |   |   |   |   |
| C, fatigue range, welded attachment | 1.8 |   | Aluminum Design Manual Category E, unlimited life. Steel was 4.5 |   |   |   |   |   |   |
| C, fatigue range, open or bolted hole, net section | 2.5 |   | ADM Category D, unlimited life, min/max stress ratio 0.33 |   |   |   |   |   |   |
| C, fatigue range, plain extruded member | 10.2 |   | ADM Category A, unlimited life |   |   |   |   |   |   |
| A, edge drop at each post | 0.125 |   | Blue Mound 04/01/2026 (in.) |   |   |   |   |   |   |
| A, difference between neighbor posts | 0.03 |   | Blue Mound 04/01/2026 (in.) |   |   |   |   |   |   |
| Shelf bays (signed layout 2611-L3) |   |   |   |   |   |   |   |   |   |
| Bay | From X | To X | Adult | Picture | Large print | DVD / audio | Empty bay lb | Bay total lb | Side |
| S1 | 58 | 94 | 6 | 0 | 0 | 0 | 62 | 601.4 | S |
| S2 | 94 | 130 | 2 | 4 | 0 | 0 | 62 | 520.2 | S |
| S3 | 130 | 166 | 0 | 2 | 0 | 4 | 60 | 396.4 | S |
| C1 | 58 | 94 | 6 | 0 | 0 | 0 | 62 | 601.4 | C |
| C2 | 94 | 130 | 4 | 0 | 2 | 0 | 62 | 642 | C |
| C3 | 130 | 166 | 3 | 0 | 3 | 0 | 62 | 662.3 | C |
| lb per ft of full shelf (2.9 ft per shelf) |   |   | 31 | 24 | 38 | 17 |   | 3423.7 | All bays, lb |
| Sections used (Barren River list 04/10/2026) |   |   |   |   |   |   |   |   |   |
| Item | Depth in | Flange width in | Flange t in | Area sq in | Ix in4 | Sx in3 | lb/ft | Net Sx, one 1/4 hole in top flange | Use |
| CC4x1.74 | 4 | 2 | 0.23 | 1.478 | 3.91 | 1.95 | 1.738 | 1.7808 | Light crossmembers |
| IB4x2.31 | 4 | 3 | 0.23 | 1.965 | 5.62 | 2.81 | 2.311 | 2.63 | 4 in. crossmembers |
| IB3x2.03 | 3 | 2.5 | 0.26 | 1.726 | 2.71 | 1.81 | 2.03 | 1.6627 | Crossmembers over canister and tires |
| RT3225 | 3 | 2 | 0.25 | 2.25 | 2.55 | 1.7 | 2.65 |   | Sills |
| LA3319 | 3 | 3 | 0.1875 | 1.09 | 0.96 | 0.44 | 1.28 |   | Edge angle |
| LA3325 | 3 | 3 | 0.25 | 1.44 | 1.24 | 0.58 | 1.68 |   | Clips |
| The three fatigue figures and the welded yield are Aluminum Design Manual values quoted without the book at hand. Check them against the shop copy before the drawing is released. |   |   |   |   |   |   |   |   |   |

**Sheet: CM loads**

| Crossmember loads, lb static |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DB-02 sect. 2: each crossmember carries halfway to its neighbors. First and last carry to the ends of the body. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CM | Sta X | From X | To X | Trib in | Floor lb/in of Y | Street Y 47 wall etc | Street Y 40 shelves | Street Y 36 desk | Street Y 38 generator | Curb Y 47 wall etc | Curb Y 40 shelves | Curb Y 42 ramp | Curb Y 36 cabinet |
| Y, in |   |   |   |   |   | 47 | 40 | 36 | 38 | 47 | 40 | 42 | 36 |
| CM-1 | 1.5 | 0 | 8.25 | 8.25 | 0.3438 | 69.95 | 0 | 0 | 0 | 69.95 | 0 | 0 | 0 |
| CM-2 | 15 | 8.25 | 22 | 13.75 | 0.5729 | 63.25 | 0 | 58 | 0 | 63.25 | 0 | 55 | 0 |
| CM-3 | 29 | 22 | 36 | 14 | 0.5833 | 64.4 | 0 | 58 | 0 | 64.4 | 0 | 55 | 0 |
| CM-4 | 43 | 36 | 50 | 14 | 0.5833 | 64.4 | 0 | 58 | 0 | 64.4 | 0 | 55 | 0 |
| CM-5 | 57 | 50 | 64 | 14 | 0.5833 | 119.4 | 100.233 | 0 | 0 | 119.4 | 100.233 | 0 | 0 |
| CM-6 | 71 | 64 | 78 | 14 | 0.5833 | 64.4 | 233.878 | 0 | 0 | 64.4 | 233.878 | 0 | 0 |
| CM-7 | 85 | 78 | 92 | 14 | 0.5833 | 64.4 | 233.878 | 0 | 0 | 64.4 | 233.878 | 0 | 0 |
| CM-8 | 99 | 92 | 106 | 14 | 0.5833 | 64.4 | 206.811 | 0 | 0 | 64.4 | 247.411 | 0 | 0 |
| CM-9 | 113 | 106 | 120 | 14 | 0.5833 | 64.4 | 202.3 | 0 | 0 | 64.4 | 249.667 | 0 | 0 |
| CM-10 | 127 | 120 | 134 | 14 | 0.5833 | 64.4 | 188.544 | 0 | 0 | 64.4 | 251.922 | 0 | 0 |
| CM-11 | 141 | 134 | 148 | 14 | 0.5833 | 64.4 | 154.156 | 0 | 0 | 64.4 | 257.561 | 0 | 0 |
| CM-12 | 155 | 148 | 162 | 14 | 0.5833 | 119.4 | 154.156 | 0 | 150 | 119.4 | 257.561 | 0 | 0 |
| CM-13 | 169 | 162 | 179.75 | 17.75 | 0.7396 | 81.65 | 44.0444 | 0 | 150 | 81.65 | 73.5889 | 0 | 70 |
| CM-14 | 190.5 | 179.75 | 192 | 12.25 | 0.5104 | 115.35 | 0 | 0 | 0 | 115.35 | 0 | 0 | 70 |
| Total |   |   |   | 192 | 760 | 1084.2 | 1518 | 174 | 300 | 1084.2 | 1905.7 | 165 | 140 |
| Total on the crossmembers, lb |   |   |   |   | 7131.1 |   |   |   |   |   |   |   |   |
| The F20 total is the floor load in lb (lb per in. x 95 in.). Check: shelves 3,424 + walls and roof 1,766 + floor 760 + equipment 1,181 = 7,131 lb. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: CM calc**

| Crossmember by crossmember |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Simple beam on the sills, Y = +/-15.5, both ends overhanging, street and curb loads together. Two members side by side share equally. Deck and edge angle not counted. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CM | Section | No. of | Ix total in4 | Sx total in3 | Sill load street lb | Sill load curb lb | Moment at street sill in-lb | Moment at curb sill in-lb | A: drop street in | A: drop curb in | Static stress = fatigue range ksi | B: 3x static ksi | B: limit ksi | C: range at nearest deck screw, net ksi | C: limit at hole ksi |
| CM-1 | CC4x1.74 | 1 | 3.91 | 1.95 | 86.2781 | 86.2781 | 2379.43 | 2379.43 | 0.0491 | 0.0491 | 1.2202 | 3.6607 | 17.5 | 0.9568 | 2.5 |
| CM-2 | CC4x1.74 | 1 | 3.91 | 1.95 | 139.802 | 154.125 | 3474.71 | 3743.21 | 0.0704 | 0.075 | 1.9196 | 5.7588 | 17.5 | 1.4617 | 2.5 |
| CM-3 | CC4x1.74 | 1 | 3.91 | 1.95 | 141.447 | 155.77 | 3516.27 | 3784.77 | 0.0712 | 0.0758 | 1.9409 | 5.8227 | 17.5 | 1.4782 | 2.5 |
| CM-4 | CC4x1.74 | 1 | 3.91 | 1.95 | 141.447 | 155.77 | 3516.27 | 3784.77 | 0.0712 | 0.0758 | 1.9409 | 5.8227 | 17.5 | 1.4782 | 2.5 |
| CM-5 | IB4x2.31 | 1 | 5.62 | 2.81 | 247.342 | 247.342 | 6515.48 | 6515.48 | 0.0922 | 0.0922 | 2.3187 | 6.956 | 17.5 | 1.7152 | 2.5 |
| CM-6 | IB4x2.31 | 1 | 5.62 | 2.81 | 325.986 | 325.986 | 8057.27 | 8057.27 | 0.112 | 0.112 | 2.8674 | 8.6021 | 17.5 | 2.0472 | 2.5 |
| CM-7 | IB3x2.03 | 2 | 5.42 | 3.62 | 325.986 | 325.986 | 8057.27 | 8057.27 | 0.1161 | 0.1161 | 2.2258 | 6.6773 | 17.5 | 1.6191 | 2.5 |
| CM-8 | IB3x2.03 | 2 | 5.42 | 3.62 | 266.832 | 371.606 | 7394.14 | 8388.84 | 0.1097 | 0.1179 | 2.3174 | 6.9521 | 17.5 | 1.6842 | 2.5 |
| CM-9 | IB3x2.03 | 2 | 5.42 | 3.62 | 256.973 | 379.21 | 7283.62 | 8444.1 | 0.1086 | 0.1182 | 2.3326 | 6.9979 | 17.5 | 1.6951 | 2.5 |
| CM-10 | IB3x2.03 | 2 | 5.42 | 3.62 | 230.564 | 394.119 | 6946.61 | 8499.36 | 0.1049 | 0.1178 | 2.3479 | 7.0437 | 17.5 | 1.7059 | 2.5 |
| CM-11 | IB4x2.31 | 1 | 5.62 | 2.81 | 164.54 | 431.393 | 6104.08 | 8637.51 | 0.0924 | 0.1127 | 3.0738 | 9.2215 | 17.5 | 2.1913 | 2.5 |
| CM-12 | CC4x1.74 | 2 | 7.82 | 3.9 | 478.411 | 377.522 | 11211.6 | 10370 | 0.1103 | 0.1061 | 2.8748 | 8.6243 | 17.5 | 2.0985 | 2.5 |
| CM-13 | IB4x2.31 | 1 | 5.62 | 2.81 | 350.056 | 221.138 | 7404.73 | 6188.57 | 0.0988 | 0.0892 | 2.6351 | 7.9054 | 17.5 | 1.8581 | 2.5 |
| CM-14 | CC4x1.74 | 1 | 3.91 | 1.95 | 93.3045 | 255.885 | 3894.86 | 5329.86 | 0.0865 | 0.1018 | 2.7333 | 8.1998 | 17.5 | 2.0407 | 2.5 |
| Worst |   |   |   |   | 478.411 | 431.393 | 11211.6 | 10370 | 0.1161 | 0.1182 | 3.0738 | 9.2215 |   | 2.1913 |   |
| The moment is largest at a sill and puts the top flange in tension there and all the way across between the sills. The bottom flange is in compression everywhere. That is why the sill clips bolt to the bottom flange, and why no hole or weld is allowed in the top flange inboard of Y = 24. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Plain member limit for the fatigue range is 10.2 ksi (column L passes easily). A ratio above 1.00 in column Q means the 2407 joint, welded all round at the sill, would crack in time on that crossmember. Within 1 in. of a weld the 3x limit also falls from 17.5 to 7.5 ksi. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Side sway of the bottom flange: longest unbraced length is 31.5 in., L/ry = 50 on CC4x1.74. The Aluminum Design Manual formula 23.9 - 0.124 L/ry gives 17.7 ksi, above the 17.5 ksi used. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Deflection sheet**

| Floor edge deflection at the wall post line, Y = 47 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| For Blue Mound Panel Systems, order BM-60418, bonded wall kit, 10 year seam warranty. Caney Creek Coach Works job 2611. |   |   |   |   |   |   |   |   |
| Condition | Unit parked, fully stocked, nobody aboard. 1.0 x static. |   |   |   |   |   |   |   |
| Measured | Drop at Y = 47 from the unloaded position, relative to the sills. |   |   |   |   |   |   |   |
| Structure | Bare crossmembers only. Deck and edge angle carry nothing. |   |   |   |   |   |   |   |
| Material | 6061-T6, E = 10,000 ksi. Simple beam on sills at Y = +/-15.5, both ends overhanging. |   |   |   |   |   |   |   |
| Post / CM | Station X (in) | Crossmember | Street drop (in) | Curb drop (in) | Limit 1 (in) | Street, change from post ahead (in) | Curb, change from post ahead (in) | Result |
| 1 | 1.5 | CC4x1.74 | 0.0491 | 0.0491 | 0.125 |   |   | OK |
| 2 | 15 | CC4x1.74 | 0.0704 | 0.075 | 0.125 | 0.0212 | 0.0258 | OK |
| 3 | 29 | CC4x1.74 | 0.0712 | 0.0758 | 0.125 | 0.0008 | 0.0008 | OK |
| 4 | 43 | CC4x1.74 | 0.0712 | 0.0758 | 0.125 | 0 | 0 | OK |
| 5 | 57 | IB4x2.31 | 0.0922 | 0.0922 | 0.125 | 0.0209 | 0.0163 | OK |
| 6 | 71 | IB4x2.31 | 0.112 | 0.112 | 0.125 | 0.0199 | 0.0199 | OK |
| 7 | 85 | 2 x IB3x2.03 | 0.1161 | 0.1161 | 0.125 | 0.0041 | 0.0041 | OK |
| 8 | 99 | 2 x IB3x2.03 | 0.1097 | 0.1179 | 0.125 | 0.0065 | 0.0017 | OK |
| 9 | 113 | 2 x IB3x2.03 | 0.1086 | 0.1182 | 0.125 | 0.0011 | 0.0003 | OK |
| 10 | 127 | 2 x IB3x2.03 | 0.1049 | 0.1178 | 0.125 | 0.0036 | 0.0004 | OK |
| 11 | 141 | IB4x2.31 | 0.0924 | 0.1127 | 0.125 | 0.0125 | 0.0051 | OK |
| 12 | 155 | 2 x CC4x1.74 | 0.1103 | 0.1061 | 0.125 | 0.0178 | 0.0065 | OK |
| 13 | 169 | IB4x2.31 | 0.0988 | 0.0892 | 0.125 | 0.0115 | 0.0169 | OK |
| 14 | 190.5 | CC4x1.74 | 0.0865 | 0.1018 | 0.125 | 0.0123 | 0.0125 | OK |
| Worst |   |   | 0.1161 | 0.1182 | 0.125 | 0.0212 | 0.0258 | OK |
| Limit |   |   | 0.125 | 0.125 |   | 0.03 | 0.03 |   |
| Posts land on the crossmember at the same 14 stations as 2407. At the five doubled stations the two members sit 1/4 in. either side of the station, inside the 1/2 in. landing limit. Loads are from layout 2611-L3 signed 03/27/2026, weighed books, all shelves full, and wall plus half roof at 4.6 lb … |   |   |   |   |   |   |   |   |
| Prepared by |   |   |   |   |   |   |   |   |
| Checked by |   |   |   |   |   |   |   |   |
| Date |   |   |   |   |   |   |   |   |

**Sheet: Sills**

| Sills - RT3225, 3 x 2 x 1/4 tube, 6061-T6 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Continuous beam on the five body mounts, loaded by the crossmember reactions. Three-moment equation, DB-02 sect. 2. |   |   |   |   |   |   |   |
| Mounts |   |   |   |   |   |   | Bolt holes in the sill are in the side walls, 1/4 in. above mid-height, where bending stress is low. No holes or welds in the top or bottom wall. |
| Mount | 1 | 2 | 3 | 4 | 5 |   |   |
| X, in | 8 | 44 | 82 | 142 | 184 |   |   |
| Span to next mount, in | 36 | 38 | 60 | 42 |   |   |   |
| Street sill |   |   |   |   |   |   |   |
| Step | Mount 1 | Mount 2 | Mount 3 | Mount 4 | Mount 5 |   |   |
| Load term, left end | 114209 | 273496 | 950837 | 469099 |   |   |   |
| Load term, right end | 119450 | 258116 | 990630 | 497302 |   |   |   |
| Right side |   | -352135 | -1,264,125.83 | -1,422,666.57 |   |   |   |
| Pivot |   | 148 | 186.243 | 184.67 |   |   |   |
| Reduced right side |   | -352135 | -1,173,712.72 | -1,044,544.06 |   |   |   |
| Moment at mount, in-lb | -560.808 | -1229.07 | -4479.82 | -5656.26 | -606.479 |   |   |
| Mount load, lb static | 243.199 | 437.318 | 1067.68 | 1154.58 | 346.187 |   |   |
| Check: mounts less crossmembers, lb | 0 |   |   |   |   |   |   |
| At crossmember | X | Load lb | Moment in-lb |   | Worst moment, in-lb | 5656.26 |   |
| CM-1 | 1.5 | 86.2781 | 0 |   | Static stress = fatigue range, ksi | 3.3272 |   |
| CM-2 | 15 | 139.802 | 537.64 |   | Limit, plain member, ksi | 10.2 |   |
| CM-3 | 29 | 141.447 | 777.303 |   | 3x static, ksi | 9.9816 |   |
| CM-4 | 43 | 141.447 | -963.292 |   | Limit, ksi | 17.5 |   |
| CM-5 | 57 | 247.342 | 1000.99 |   | Range at edge of 9/16 bolt hole, ksi | 1.1784 |   |
| CM-6 | 71 | 325.986 | -60.1914 |   | Limit at a hole, ksi | 2.5 |   |
| CM-7 | 85 | 325.986 | -2482.14 |   | If a clip were welded: range / 1.8 | 1.8485 |   |
| CM-8 | 99 | 266.832 | 2276.61 |   | Sag at X = 113 between mounts, static, in | -0.0293 |   |
| CM-9 | 113 | 256.973 | 3299.7 |   | 3x sag, in (1/4 in. air under sill) | 0.088 |   |
| CM-10 | 127 | 230.564 | 725.168 |   | Result | OK |   |
| CM-11 | 141 | 164.54 | -5077.26 |   |   |   |   |
| CM-12 | 155 | 478.411 | 1826.34 |   |   |   |   |
| CM-13 | 169 | 350.056 | 3186.76 |   |   |   |   |
| CM-14 | 190.5 | 93.3045 | 0 |   |   |   |   |
| Curb sill |   |   |   |   |   |   |   |
| Step | Mount 1 | Mount 2 | Mount 3 | Mount 4 | Mount 5 |   |   |
| Load term, left end | 125814 | 273496 | 1,440,221.32 | 333515 |   |   |   |
| Load term, right end | 131607 | 258116 | 1,439,120.39 | 362145 |   |   |   |
| Right side |   | -363740 | -1,712,616.44 | -1,732,510.17 |   |   |   |
| Pivot |   | 148 | 186.243 | 184.67 |   |   |   |
| Reduced right side |   | -363740 | -1,619,223.70 | -1,210,862.13 |   |   |   |
| Moment at mount, in-lb | -560.808 | -767.789 | -6581.77 | -6556.88 | -1663.25 |   |   |
| Mount load, lb static | 273.916 | 382.116 | 1334.66 | 1493.05 | 398.382 |   |   |
| Check: mounts less crossmembers, lb | 0 |   |   |   |   |   |   |
| At crossmember | X | Load lb | Moment in-lb |   | Worst moment, in-lb | 6581.77 |   |
| CM-1 | 1.5 | 86.2781 | 0 |   | Static stress = fatigue range, ksi | 3.8716 |   |
| CM-2 | 15 | 154.125 | 752.655 |   | Limit, plain member, ksi | 10.2 |   |
| CM-3 | 29 | 155.77 | 1221.83 |   | 3x static, ksi | 11.6149 |   |
| CM-4 | 43 | 155.77 | -489.762 |   | Limit, ksi | 17.5 |   |
| CM-5 | 57 | 247.342 | 585.376 |   | Range at edge of 9/16 bolt hole, ksi | 1.3712 |   |
| CM-6 | 71 | 325.986 | -1420.15 |   | Limit at a hole, ksi | 2.5 |   |
| CM-7 | 85 | 325.986 | -3985.5 |   | If a clip were welded: range / 1.8 | 2.1509 |   |
| CM-8 | 99 | 371.606 | 3566.63 |   | Sag at X = 113 between mounts, static, in | -0.0608 |   |
| CM-9 | 113 | 379.21 | 5916.28 |   | 3x sag, in (1/4 in. air under sill) | 0.1824 |   |
| CM-10 | 127 | 394.119 | 2956.98 |   | Result | OK |   |
| CM-11 | 141 | 431.393 | -5519.99 |   |   |   |   |
| CM-12 | 155 | 377.522 | -626.763 |   |   |   |   |
| CM-13 | 169 | 221.138 | 474.207 |   |   |   |   |
| CM-14 | 190.5 | 255.885 | 0 |   |   |   |   |

**Sheet: Joints and mounts**

| Joints and mounts |   |   |   |   |
|---|---|---|---|---|
| DB-02 sect. 3: joints and mount bolts hold 0.8 x the load they carry, sideways or fore and aft. |   |   |   |   |
| Crossmember to sill clip |   |   |   |   |
| Item | Value | Unit | Limit | Note |
| Largest load per crossmember member at a sill, static | 431.393 | lb |   | CM-11 curb governs the single members |
| 0.8 x that, sideways or fore and aft | 345.115 | lb |   |   |
| Shear in one 5/16 bolt, 2 per member, root area 0.052 sq in | 3.3184 | ksi | 20 | 18-8 stainless, conservative limit |
| Bearing in the 0.23 flange | 2.4008 | ksi | 17.5 |   |
| Tipping fore and aft: pull on one bolt of a 3 in. wide flange | 325.942 | lb |   | Force at the top of the 4 in. member, less its own weight |
| Clip leg bending from that pull, LA3325 x 4 in., lever 1.25 in. | 9.7782 | ksi | 17.5 | 3/16 angle would be 22 ksi, so clips are 1/4 |
| High clip: sideways load on CM-7 to CM-10 joint | 315.296 | lb |   | Pair of members on one clip |
| High clip: vertical leg bending at the sill bolts, 6 in. long | 11.3506 | ksi | 17.5 |   |
| High clip: pull on each of two 3/8 sill bolts | 630.591 | lb | 1500 | Clip prying about its bottom edge |
| Single channel, worst is CM-14 curb: pull on its two bolts together | 592.327 | lb |   | Tipping toward the web. Bolts 1.35 in. from the back of the web |
| Clip leg bending there, 5 in. clip, lever 1.25 in. | 14.2158 | ksi | 17.5 | A 4 in. clip would be just over, so CM-14 gets a 5 in. clip |
| CM-12 pair tied as one, street: pull on the clip bolts | 126.247 | lb |   | Needs the four TS-1 tie blocks |
| Sill to MB-2 mount bracket |   |   |   |   |
| Item | Value | Unit | Limit | Note |
| Worst mount, curb, static | 1493.05 | lb |   | Mount at X = 142 |
| Worst mount, street, static | 1154.58 | lb |   | Same mount |
| Fore and aft, 0.8 x curb, per 1/2 bolt (2) | 597.222 | lb | 2500 |   |
| Sideways, 0.8 x both sides of the mount pair | 2118.11 | lb |   | Taken by one bracket bearing on the rail side. The other is not counted. |
| Bracket bending at rail top, plate 5 x 1/4 with two 1/4 ribs | 7.084 | ksi | 7.5 | Section modulus 0.598 in3. Limit is for welded metal. |
| Bearing on UHMW pad at road shock, 2 x 5 in. | 447.916 | psi | 1000 |   |
| Edge angle to crossmember end (the welded joint) |   |   |   |   |
| Item | Value | Unit | Limit | Note |
| Bending in the crossmember at the weld, Y = 47.5 | 0 | in-lb |   | Free end. Nothing outboard of it. |
| Largest post load, static | 119.4 | lb |   | Stands on the angle over the crossmember, not on the weld |
| 0.8 x that on 4 in. of 3/16 fillet | 0.1801 | ksi | 1.8 | Below the welded fatigue limit even as a range |

**Sheet: Clearance**

| Clearance under the crossmembers |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Heights are above the chassis rail top. Crossmember top is 7.25 in. at every station. |   |   |   |   |   |   |   |   |
| Tires |   |   |   |   |   |   |   |   |
| Ground to rail top, rear axle at 9,600 | 30.1 |   |   |   |   |   |   |   |
| Ground to top of tire | 29 |   |   |   |   |   |   |   |
| Travel to the stop | 4.2 |   |   |   |   |   |   |   |
| Air to leave, chains included | 1 |   |   |   |   |   |   |   |
| Lowest anything may hang, X 98-138, Y 26-48 | 4.1 |   |   |   |   |   |   |   |
| Deepest crossmember there, in | 3.15 |   |   |   |   |   |   |   |
| Obstruction | X | Y | Height | Needs (+1/4) | What passes over | Its underside | Result | Note |
| Tires, at the stop | 98 to 138 | 26 to 48 |   | 4.1 | CM-8, 9, 10: IB3 | 4.25 | OK | Edge angle underside is 4.44 |
| Evap canister | 76 to 90 | 4 to 12 curb | 3.6 | 3.85 | CM-7: IB3 | 4.25 | OK | High clip leg underside is 4.00, also clear |
| Fuel filler neck | 150 to 156 | 20 to 30 street | 2.9 | 3.15 | CM-12: CC4 | 3.25 | OK | A 5 in. member would hit |
| Exhaust hanger | 158 to 161 | 8 to 12 curb | 2.2 | 2.45 | Clip on CM-12 | 3 | OK | Crossmember ends at X 157.25 |
| Brake and wire loom | full length | 6 to 9 street | 1.4 | 1.65 | 4 in. CMs | 3.25 | OK | Clips stop at Y 11.5 |
| Shock crossmember | 106 to 110 | 0 to 14 both | 2 | 2.25 | No CM there | 4.25 | OK | CM-9 starts at X 110.25; its clip at Y 14.25 |
| Stack: 1/4 pad + 3 in. sill + 4 in. crossmember = 7.25. At CM-7 to CM-10: 1/4 pad + 3 in. sill + 1 in. spacer + 3 in. crossmember = 7.25. |   |   |   |   |   |   |   |   |

**Sheet: Weight vs 2407**

| Subframe weight against 2407 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Same scope as the SF-2407 bill of material. Deck and deck screws are in neither. |   |   |   |   |   |   |
| 2611, aluminum |   |   |   |   |   |   |
| Item | Description | Qty | lb each | lb | Center X | Basis |
| 1A | CC4x1.74 x 95.0 crossmember (CM-1, 2, 3, 4, 14, two at CM-12) | 7 | 13.7592 | 96.3142 | 84.1429 | Stock list lb/ft |
| 1B | IB4x2.31 x 95.0 crossmember (CM-5, 6, 11, 13) | 4 | 18.2954 | 73.1817 | 109.5 | Stock list lb/ft |
| 1C | IB3x2.03 x 95.0 crossmember (two each at CM-7, 8, 9, 10) | 8 | 16.0708 | 128.567 | 106 | Stock list lb/ft |
| 2 | RT3225 x 192.0 sill | 2 | 42.4 | 84.8 | 96 | Stock list lb/ft |
| 3 | LA3319 x 192.0 edge angle | 2 | 20.48 | 40.96 | 96 | Stock list lb/ft |
| 4 | Clips K1 to K4, LA3325, 138 in. in all | 1 | 19.32 | 19.32 | 102.5 | 12 at 4 in., 6 at 5, 10 at 6 |
| 5 | Spacer block SP-1, 1 x 3 x 2 | 16 | 0.588 | 9.408 | 106 | 0.098 lb/cu in |
| 6 | Mount bracket MB-2, 1/4 plate | 10 | 1.3277 | 13.2766 | 92 | 54 sq in of plate |
| 7 | Filler FL-1, 1/2 + 1/4 bar x 4.5 | 10 | 0.99 | 9.9 | 92 | Stock list lb/ft |
| 8 | UHMW pads and rail liners | 1 | 2.6667 | 2.6667 | 92 | 100 in. of strip |
| 9 | Tie block TS-1, 1/2 x 3 x 3, at CM-12 | 4 | 0.44 | 1.76 | 155 | Stock list lb/ft |
| 10 | Stainless bolts, nuts, washers | 1 | 21.2 | 21.2 | 94 | Estimate from bolt count |
| 11 | Weld metal, barrier coat, bedding sealant | 1 | 6 | 6 | 96 | Estimate |
|   | 2611 subframe total |   |   | 507.354 | 98.5807 |   |
| 2407, steel (bill of material on SF-2407 rev 2) |   |   |   |   |   |   |
| Item | Description | Qty | lb each | lb | Center X | Basis |
| 1 | C3x4.1 x 95.0 crossmember | 15 | 32.46 | 486.9 | 96.7333 | CM-12 doubled |
| 2 | C4x5.4 x 192.0 sill | 2 | 86.4 | 172.8 | 96 |   |
| 3 | L3x3x3/16 x 192.0 edge angle | 2 | 59.35 | 118.7 | 96 |   |
| 4 | Gusset 3/16 x 3 x 3 | 28 | 0.24 | 6.72 | 94 |   |
| 5 | MB-1 mount bracket 1/4 PL | 10 | 3.4 | 34 | 92 |   |
| 6 | Weld metal, coating, pads, bolts | 1 | 20.9 | 20.9 | 94 |   |
|   | 2407 subframe total |   |   | 840.02 | 96.1974 |   |
|   | Weight out |   |   | 332.666 |   |   |
|   | Share of the steel subframe |   |   | 0.396 |   |   |
|   | Promised to the library |   |   | 450 |   |   |
|   | Short of the promise |   |   | 117.334 |   |   |
|   | Most the new frame could weigh and still save 450 |   |   | 390.02 |   |   |
|   | Crossmembers, sills and edge angles alone |   |   | 423.822 |   |   |
| 450 lb out is not reachable with stock on hand. The bonded kit sets stiffness, aluminum is one third as stiff as steel, and nothing over 3 in. deep fits over the tires and the canister. The long members alone weigh more than the 390 lb that would be left. |   |   |   |   |   |   |

**Sheet: Axle weights**

| Axle weights and weight in hand |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Starts from the 2407 scale ticket 41877, 05/29/2024: shelves full, half tank, nobody aboard. 2407 readings are to 20 lb. |   |   |   |   |   |   |
| Item | lb | X, in | Front lb | Rear lb | Gross lb | Note |
| Axle X |   |   | -58 | 118 |   | 176 in. wheelbase |
| 2407 on the scale |   |   | 3940 | 9580 | 13520 | Ticket 41877 |
| Other half of the fuel, 27.5 gal | 170.5 | 146 | -27.125 | 197.625 | 170.5 | 55 gal tank, 6.2 lb/gal |
| Two crew | 350 | -30 | 294.318 | 55.6818 | 350 |   |
| 2407 full of books and fuel, two crew |   |   | 4207.19 | 9833.31 | 14040.5 | Steel floor |
| Take out the steel subframe | -840.02 | 96.1974 | -104.06 | -735.96 | -840.02 |   |
| Put in the aluminum subframe | 507.354 | 98.5807 | 55.9798 | 451.374 | 507.354 |   |
| 2611 full of books and fuel, two crew |   |   | 4159.11 | 9548.72 | 13707.8 |   |
| Rating on the door label |   |   | 5000 | 9600 | 14500 | Measure sheet 04/09/2026 |
| 2611 in hand |   |   | 840.887 | 51.2789 | 792.166 | DB-02 sect. 5 asks for 150 on each |
| Against 150 lb |   |   | OK | SHORT by 99 | OK |   |
| 2407 in hand, full, two crew |   |   | 792.807 | -233.307 | 459.5 | Minus = over the rating, if unit 1 has the same label |
| 2407 in hand, half tank, two crew |   |   | 765.682 | -35.6818 | 630 | The way it goes out on a normal day |
| What gets the rear axle to 150 |   |   |   |   |   |   |
| Change | lb moved or removed | From X | To X (blank = off the unit) | Rear axle relief lb | Rear in hand after, lb | Remarks |
| Leave one large print shelf out of bay C3   &lt;&lt; RECOMMENDED | 110.2 | 148 |   | 128.984 | 180.263 | One shelf of 36. Cap the opening so it stays empty. Judith signed L3, so she has to agree. |
| Leave one adult shelf out of bay C3 | 89.9 | 148 |   | 105.224 | 156.503 | Works, with almost nothing spare. |
| Same books, heaviest shelves to the front bays, lightest to the rear bays |   |   |   | 49.8273 | 101.106 | Not enough alone. Net of all shelf swaps. |
| Fill to 41 gal instead of 55 | 86.8 | 146 |   | 100.609 | 151.888 | Works only if drivers hold to it. Does not meet DB-02, which says full fuel. |
| Move the generator forward to X = 50 | 300 | 162 | 50 | 190.909 | 242.188 | Works, but reopens CM-3, 4, 5, the skirt and the exhaust. Space not checked. |
| CC3x1.60 channel sills instead of tube | 33.696 | 96 |   | 29.484 | 80.7629 | Not enough alone. Uses 87 percent of the road shock limit and resists sideways load and twist poorly. |
| Not in these figures: any difference between the bonded wall kit and the riveted kit that was on 2407 at the scale. Every 10 lb of added wall takes 9 lb off the rear axle margin. Weigh 2611 full, with crew, before delivery. |   |   |   |   |   |   |

**Sheet: Route log**

| Unit 1 route log, April 2025 to March 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Copied from the library file. Miles = odometer in less out. |   |   |   |   |   |   |   |   |
| Date | Route | Odo out | Odo in | Stops | Drive h | Generator h | Gal added | Miles |
| 04/01/2025 | R2 Caneyville-Millwood | 8412 | 8460 | 7 | 1.5 | 5.9 |   | 48 |
| 04/02/2025 | R3 Brownsville-Bee Spring | 8460 | 8519 | 5 | 2.2 | 4.7 |   | 59 |
| 04/03/2025 | R4 Munfordville-Cub Run | 8519 | 8582 | 7 | 2 | 6.4 |   | 63 |
| 04/07/2025 | R1 Leitchfield-Clarkson | 8582 | 8623 | 6 | 1.5 | 5.5 | 35.3 | 41 |
| 04/08/2025 | R2 Caneyville-Millwood | 8623 | 8668 | 6 | 1.6 | 5.4 |   | 45 |
| 04/09/2025 | R3 Brownsville-Bee Spring | 8668 | 8731 | 5 | 2 | 4.2 |   | 63 |
| 04/10/2025 | R4 Munfordville-Cub Run | 8731 | 8799 | 6 | 2.4 | 5.4 |   | 68 |
| 04/14/2025 | R1 Leitchfield-Clarkson | 8799 | 8841 | 4 | 1.5 | 3.7 | 34.6 | 42 |
| 04/15/2025 | R2 Caneyville-Millwood | 8842 | 8895 | 7 | 1.8 | 5.8 |   | 53 |
| 04/16/2025 | R3 Brownsville-Bee Spring | 8896 | 8953 | 5 | 1.8 | 4.2 |   | 57 |
| 04/17/2025 | R4 Munfordville-Cub Run | 8953 | 9018 | 6 | 2 | 5.1 | 28.1 | 65 |
| 04/21/2025 | R1 Leitchfield-Clarkson | 9018 | 9058 | 5 | 1.5 | 3.9 |   | 40 |
| 04/22/2025 | R2 Caneyville-Millwood | 9058 | 9105 | 7 | 1.6 | 5.8 |   | 47 |
| 04/23/2025 | R3 Brownsville-Bee Spring | 9105 | 9170 | 5 | 2 | 4.2 |   | 65 |
| 04/28/2025 | R1 Leitchfield-Clarkson | 9171 | 9214 | 5 | 1.4 | 4.2 | 31.7 | 43 |
| 04/29/2025 | R2 Caneyville-Millwood | 9214 | 9263 | 5 | 1.5 | 3.9 |   | 49 |
| 04/30/2025 | R3 Brownsville-Bee Spring | 9263 | 9323 | 5 | 2 | 4.4 |   | 60 |
| 05/01/2025 | R4 Munfordville-Cub Run | 9323 | 9392 | 6 | 2.3 | 5.3 |   | 69 |
| 05/05/2025 | R1 Leitchfield-Clarkson | 9392 | 9433 | 4 | 1.5 | 3.8 | 34.4 | 41 |
| 05/06/2025 | R2 Caneyville-Millwood | 9433 | 9481 | 6 | 1.5 | 5.5 |   | 48 |
| 05/07/2025 | R3 Brownsville-Bee Spring | 9482 | 9538 | 5 | 1.9 | 3.9 |   | 56 |
| 05/08/2025 | R4 Munfordville-Cub Run | 9539 | 9606 | 5 | 2.3 | 4.3 |   | 67 |
| 05/12/2025 | R1 Leitchfield-Clarkson | 9606 | 9646 | 4 | 1.5 | 3 |   | 40 |
| 05/13/2025 | R2 Caneyville-Millwood | 9646 | 9693 | 5 | 1.5 | 4.5 | 40.6 | 47 |
| 05/14/2025 | R3 Brownsville-Bee Spring | 9693 | 9752 | 6 | 2 | 5.4 |   | 59 |
| 05/15/2025 | R4 Munfordville-Cub Run | 9753 | 9822 | 6 | 2.2 | 4.8 |   | 69 |
| 05/19/2025 | R1 Leitchfield-Clarkson | 9822 | 9868 | 5 | 1.7 | 3.9 |   | 46 |
| 05/20/2025 | R2 Caneyville-Millwood | 9868 | 9920 | 6 | 1.8 | 4.9 | 36.3 | 52 |
| 05/21/2025 | R3 Brownsville-Bee Spring | 9920 | 9979 | 5 | 2 | 4.2 |   | 59 |
| 05/22/2025 | R4 Munfordville-Cub Run | 9979 | 10044 | 6 | 2.3 | 5.3 |   | 65 |
| 05/27/2025 | R2 Caneyville-Millwood | 10044 | 10094 | 7 | 1.7 | 6 |   | 50 |
| 05/28/2025 | R3 Brownsville-Bee Spring | 10094 | 10149 | 5 | 2 | 4.4 | 36.2 | 55 |
| 05/29/2025 | R4 Munfordville-Cub Run | 10149 | 10211 | 6 | 1.9 | 5.5 |   | 62 |
| 06/02/2025 | R1 Leitchfield-Clarkson | 10211 | 10255 | 5 | 1.7 | 4.7 |   | 44 |
| 06/03/2025 | R2 Caneyville-Millwood | 10255 | 10305 | 5 | 1.5 | 4.7 |   | 50 |
| 06/04/2025 | R3 Brownsville-Bee Spring | 10305 | 10361 | 5 | 1.9 | 4.7 | 34.7 | 56 |
| 06/05/2025 | R4 Munfordville-Cub Run | 10361 | 10422 | 7 | 1.9 | 5.8 |   | 61 |
| 06/09/2025 | R1 Leitchfield-Clarkson | 10422 | 10462 | 4 | 1.4 | 3.2 |   | 40 |
| 06/10/2025 | R2 Caneyville-Millwood | 10462 | 10515 | 6 | 1.8 | 5.5 |   | 53 |
| 06/11/2025 | R3 Brownsville-Bee Spring | 10515 | 10573 | 5 | 2 | 4 | 34.4 | 58 |
| 06/12/2025 | R4 Munfordville-Cub Run | 10573 | 10634 | 5 | 2.2 | 4 |   | 61 |
| 06/16/2025 | R1 Leitchfield-Clarkson | 10634 | 10679 | 5 | 1.5 | 4.5 |   | 45 |
| 06/17/2025 | R2 Caneyville-Millwood | 10679 | 10728 | 6 | 1.5 | 5 |   | 49 |
| 06/18/2025 | R3 Brownsville-Bee Spring | 10728 | 10783 | 5 | 1.8 | 4.5 |   | 55 |
| 06/19/2025 | R4 Munfordville-Cub Run | 10783 | 10853 | 6 | 2.4 | 5.1 | 44.3 | 70 |
| 06/23/2025 | R1 Leitchfield-Clarkson | 10854 | 10901 | 5 | 1.4 | 4.1 |   | 47 |
| 06/24/2025 | R2 Caneyville-Millwood | 10901 | 10949 | 6 | 1.5 | 4.7 |   | 48 |
| 06/25/2025 | R3 Brownsville-Bee Spring | 10950 | 11009 | 4 | 2.1 | 3.2 |   | 59 |
| 06/26/2025 | R4 Munfordville-Cub Run | 11009 | 11073 | 6 | 2 | 5.4 |   | 64 |
| 06/30/2025 | R1 Leitchfield-Clarkson | 11074 | 11113 | 5 | 1.3 | 4.1 | 40.6 | 39 |
| 07/01/2025 | R2 Caneyville-Millwood | 11113 | 11163 | 7 | 1.7 | 5.9 |   | 50 |
| 07/02/2025 | R3 Brownsville-Bee Spring | 11163 | 11221 | 4 | 1.9 | 3.6 |   | 58 |
| 07/07/2025 | R1 Leitchfield-Clarkson | 11221 | 11269 | 4 | 1.5 | 3.8 |   | 48 |
| 07/08/2025 | R2 Caneyville-Millwood | 11269 | 11323 | 6 | 1.7 | 5 |   | 54 |
| 07/09/2025 | R3 Brownsville-Bee Spring | 11323 | 11379 | 6 | 1.9 | 5.2 | 42.9 | 56 |
| 07/10/2025 | R4 Munfordville-Cub Run | 11379 | 11440 | 6 | 2 | 4.8 |   | 61 |
| 07/14/2025 | R1 Leitchfield-Clarkson | 11440 | 11487 | 4 | 1.4 | 3.4 |   | 47 |

… (136 more rows in the original file)

**Sheet: Fuel**

| What the weight does for fuel |   |   |   |
|---|---|---|---|
| From the library route log, 193 service days. |   |   |   |
| Item | Value | Unit | Note |
| Gasoline pumped | 1672.7 | gal | County pump |
| Generator hours | 914.5 | h |   |
| Generator burn | 0.43 | gal/h | Loads workbook |
| Generator fuel | 393.235 | gal | Same tank. Weight does not change it. |
| Generator share of all fuel | 0.2351 |   |   |
| Fuel used driving | 1279.46 | gal |   |
| Miles | 10455 | mi | First odometer out to last in |
| Driving fuel economy | 8.1714 | mpg |   |
| Average running weight, unit 1, half tank, two crew | 13870 | lb |   |
| Weight out | 332.666 | lb | Weight vs 2407 tab |
| Weight out, share of vehicle | 0.024 |   |   |
| Fuel change per 1% of weight, low | 0.3 | % | Judgment. Usual range for a truck with the same engine and axle; air drag does not change. |
| Fuel change per 1% of weight, high | 0.6 | % | Upper end, stop and go |
| Driving fuel saved, low | 0.0072 |   |   |
| Driving fuel saved, high | 0.0144 |   |   |
| Gallons a year, all four routes, low | 9.2062 | gal |   |
| Gallons a year, all four routes, high | 18.4125 | gal |   |
| Gallons a year on alternate weeks, low | 4.6031 | gal | First year, if unit 2 runs half the weeks |
| Gallons a year on alternate weeks, high | 9.2062 | gal |   |
| Claim in the draft | 150 | gal |   |
| Gallons if driving mpg really rose 10% | 116.315 | gal | The draft took 10% of the generator fuel as well |
| Weight that 10% would need to come out, at the high factor | 2101.52 | lb |   |
| Cross-check from physics |   |   |   |
| Item | Value | Unit | Note |
| Rolling drag saved, 0.009 x weight out | 2.994 | lb |   |
| Energy over the year, rolling | 165.276 | M ft-lb |   |
| Stops or slowdowns from 40 mph per mile | 1 |   | Assumed |
| Energy over the year, stops | 186.09 | M ft-lb |   |
| Gasoline at 25% engine efficiency | 15.8451 | gal | 88.7 M ft-lb in a gallon. Falls inside the range above. |

… (2 more sheets in the original file: Cut list, 2407 check)

## SF-2611\_rev0\_plot.pdf

[Open the file](output/SF-2611_rev0_plot.pdf) · PDF, 2.0 MB

4 drawn or scanned pages (2,041 KB).

## SF-2611\_rev0\_sheet1.dxf

[Open the file](output/SF-2611_rev0_sheet1.dxf) · CAD drawing (DXF), 124 KB

```
Drawing with 388 objects on the layers 0, Defpoints, OBJECT, HIDDEN, CENTER, DIM, TEXT, BORDER, CHASSIS, WELD, ZONE, THIN
Text in the drawing:
CANEY CREEK COACH WORKS
CANEYVILLE, KENTUCKY
FLOOR SUBFRAME, ALUMINUM, 16 FT BOOKMOBILE BODY
JOB 2611  -  NOLIN-BARREN REGIONAL LIBRARY, UNIT 2
PLAN, MEMBER SCHEDULE, NOTES
DWG SF-2611      REV 0      SHEET 1 OF 4
DRAWN ____________  04/14/2026     CHKD ____________
REPLACES SF-2407 REV 2 FOR JOB 2611. NOT RELEASED UNTIL CHECKED.
SCALE AS NOTED (D SIZE)   DIMENSIONS IN INCHES   TOL +/- 1/16
STA X (IN. AFT OF BODY FRONT DATUM)
CM-1
1.5
CM-2
15
CM-3
29
CM-4
43
CM-5
57
CM-6
71
CM-7
85
CM-8
99
CM-9
113
CM-10
127
CM-11
141
CM-12
155
CM-13
169
CM-14
190.5
MT 8
MT 44
MT 82
MT 142
MT 184
REAR AXLE CL  X=118
TIRE BOX, 3 IN. CM ONLY
TIRE BOX, 3 IN. CM ONLY
CANISTER
FILLER NECK
EXH. HANGER
SHOCK XMBR
BRAKE / WIRE LOOM
CURB SIDE (C)
STREET SIDE (S)
FWD  <---
A
A
B
B
PLAN - SUBFRAME 2611   SCALE 1:10      (A-A AND B-B ON SHEET 2)
MEMBER
CM-1
CM-2
CM-3
CM-4
CM-5
CM-6
CM-7
CM-8
CM-9
CM-10
CM-11
CM-12
CM-13
CM-14
SECTION
CC4x1.74
CC4x1.74
CC4x1.74
CC4x1.74
IB4x2.31
IB4x2.31
IB3x2.03
IB3x2.03
IB3x2.03
IB3x2.03
IB4x2.31
CC4x1.74
IB4x2.31
CC4x1.74
NO. OF
1
1
1
1
1
1
2
2
2
2
1
2
1
1
SITS ON
SILL
SILL
SILL
SILL
SILL
SILL
SP-1
SP-1
SP-1
SP-1
SILL
SILL
SILL
SILL
CLIP
K1
K1
K1
K2
K1
K1
K3
K3
K3
K3
K2
K4
K1
K2
TO CLIP
2 BOLT
2 BOLT
2 BOLT
2 BOLT
2 BOLT
2 BOLT
2 + 2
2 + 2
2 + 2
2 + 2
2 BOLT
2 + 2
2 BOLT
2 BOLT
CHAN. WEB
FWD
FWD
FWD
FWD
-
-
-
-
-
-
-
BACKS
-
AFT
NO HOLES, NO WELDS IN THE TOP FLANGE FROM Y = -24 TO Y = +24. ALL TRADES.
TOP FLANGE IS IN TENSION HERE. DECK IS BEDDED IN SEALANT ONLY.
#14 SS DECK SCREWS
#14 SS DECK SCREWS
DECK SCREWS AND NO-HOLE ZONE, EVERY CROSSMEMBER, LOOKING FWD   SCALE 1:5
DRIVE SCREWS BEHIND Y = 25. OFFSET THEM 3/4 FROM THE WEB LINE. SAME PATTERN ON BOTH MEMBERS OF A PAIR.
NOTES
1. EXTRUSIONS 6061-T6. PLATE AND BAR 6061-T6 / T6511. ALL FROM THE BARREN
    RIVER LIST OF 04/10/2026.
2. CROSSMEMBERS ARE BOLTED TO THE SILLS. DO NOT WELD THEM LIKE 2407.
    WELDED ALL ROUND, 13 OF 14 CROSSMEMBERS ARE OVER THE FATIGUE LIMIT.
3. WELD ONLY TWO THINGS: EDGE ANGLE TO CROSSMEMBER ENDS, AND THE MB-2
    BRACKETS ON THE BENCH. 5356 WIRE. NO OTHER WELD, TACK OR ARC STRIKE.
4. NO HOLE, NOTCH OR WELD IN ANY TOP FLANGE BETWEEN Y = -24 AND Y = +24.
    NONE IN THE TOP OR BOTTOM WALL OF A SILL. HANG THE GENERATOR, WIRING AND
    TANKS FROM CROSSMEMBER WEBS OR BOTTOM FLANGES, NOT FROM THE TOP.
5. CROSSMEMBER TOPS FLUSH WITHIN 1/16 OVER THE FULL LENGTH, 7.25 ABOVE RAIL.
6. STATIONS ARE FIXED BY THE WALL KIT. A POST MUST LAND WITHIN 1/2 IN. OF A
    CROSSMEMBER. PAIRS STRADDLE THE STATION WITH A 1/2 IN. GAP.
7. X 98 TO 138, Y 26 TO 48: NOTHING LOWER THAN 4.10 ABOVE THE RAIL TOP.
8. EDGE ANGLE GOES FLAT LEG ON TOP OF THE CROSSMEMBERS, OTHER LEG DOWN.
    A LEG UNDER THE CROSSMEMBERS WOULD BE INTO THE TIRE AIR.
9. DECK 3/4 PT PLY. CUT A RABBET 3/16 DEEP x 3-1/4 WIDE IN THE UNDERSIDE AT
    EACH LONG EDGE SO IT LIES FLAT OVER THE EDGE ANGLE.
10. TREATED PLY (COPPER) EATS BARE ALUMINUM. TWO COATS OF EPOXY PRIMER ON
    EVERY SURFACE UNDER THE DECK, THEN A FULL BED OF POLYURETHANE SEALANT.
11. SCREWS #14 x 1-1/2, 18-8 STAINLESS. NO ZINC SCREWS. EDGE ANGLE AT 8 IN.
12. BOLTS 18-8 STAINLESS, WASHER EACH SIDE, NYLON LOCK NUT, ANTI-SEIZE.
    TORQUE 5/16: 8 FT-LB.  3/8: 15.  1/2: 32.
13. SUBFRAME SITS ON THE 10 BODY MOUNTS ONLY. UHMW PAD AT EACH. NO DRILLING
    OR WELDING ON THE CHASSIS RAILS. NO ALUMINUM AGAINST STEEL.
14. MB-2: THE CHASSIS BOLT HOLE IS NOT DIMENSIONED IN THE JOB FOLDER. MAKE
    ONE, MARK THE HOLE OFF THE CHASSIS, TRY THE FIT, THEN MAKE THE OTHER 9.
ORDER OF WORK
A. DRILL SILLS TO THE HOLE TABLE, SHEET 4. SAME FOR BOTH SIDES.
B. BOLT CLIPS AND FL-1 / MB-2 TO THE SILLS. SNUG ONLY.
C. SET SILLS ON PADS AT 31.00 CENTERS, SQUARE AND LEVEL.
D. LAY OUT CROSSMEMBERS UPSIDE DOWN ON THE BENCH. DRILL THE
    BOTTOM FLANGES TO SHEET 4. BOLT SP-1 TO CM-7 THROUGH CM-10.
E. SET CROSSMEMBERS ON STATION. MATCH DRILL THE CLIPS THROUGH THE
    FLANGE HOLES. BOLT UP. CHECK FLUSH, THEN TORQUE EVERYTHING.
F. FIT EDGE ANGLES, CLAMP STRAIGHT, WELD PER DETAIL 4 ON SHEET 3.
    SKIP AROUND TO HOLD DISTORTION. KEEP ARC GROUND ON THE EDGE ANGLE.
G. PRIME, BED AND SCREW DOWN THE DECK.
LINE KEY
ALUMINUM SUBFRAME
HIDDEN EDGE / WEB
CHASSIS AND THINGS ABOVE THE RAIL
CENTERLINE
```

## SF-2611\_rev0\_sheet2.dxf

[Open the file](output/SF-2611_rev0_sheet2.dxf) · CAD drawing (DXF), 134 KB

```
Drawing with 339 objects on the layers 0, Defpoints, OBJECT, HIDDEN, CENTER, DIM, TEXT, BORDER, CHASSIS, WELD, ZONE, THIN
Text in the drawing:
CANEY CREEK COACH WORKS
CANEYVILLE, KENTUCKY
FLOOR SUBFRAME, ALUMINUM, 16 FT BOOKMOBILE BODY
JOB 2611  -  NOLIN-BARREN REGIONAL LIBRARY, UNIT 2
SILL ELEVATION, SECTIONS, CLEARANCE
DWG SF-2611      REV 0      SHEET 2 OF 4
DRAWN ____________  04/14/2026     CHKD ____________
REPLACES SF-2407 REV 2 FOR JOB 2611. NOT RELEASED UNTIL CHECKED.
SCALE AS NOTED (D SIZE)   DIMENSIONS IN INCHES   TOL +/- 1/16
CM-1
1.5
CM-2
15
CM-3
29
CM-4
43
CM-5
57
CM-6
71
CM-7
85
CM-8
99
CM-9
113
CM-10
127
CM-11
141
CM-12
155
CM-13
169
CM-14
190.5
MB-2  X=8
MB-2  X=44
MB-2  X=82
MB-2  X=142
MB-2  X=184
TIRE LIMIT 4.10, X 98 TO 138
EVAP CANISTER 3.6 (CURB)
SHOCK CROSSMEMBER 2.0
FUEL FILLER NECK 2.9 (STREET)
EXHAUST HANGER 2.2 (CURB)
BRAKE AND WIRE LOOM 1.4
FWD  <---
STREET SILL FROM OUTSIDE, LOOKING INBOARD   SCALE 1:6     EDGE ANGLE SHOWN DASHED. CURB SILL HAS THE SAME HOLES AND STATIONS.
POST
POST
3/4 PT PLY DECK
SECTION A-A   4 IN. CROSSMEMBER (CM-6), LOOKING FWD   SCALE 1:6.5
POST
POST
3/4 PT PLY DECK
TIRES, LOADED
TIRES, LOADED
TIRE AT THE STOP, 3.10
LOWEST ALLOWED, 4.10
3.00
SECTION B-B   3 IN. PAIR OVER THE TIRES (CM-9), LOOKING FWD   SCALE 1:6.5
CLEARANCE, HEIGHTS ABOVE THE RAIL TOP
OBSTRUCTION
X
Y
MIN. HEIGHT *
WHAT IS OVER IT
UNDERSIDE
TIRES AT THE STOP
98 - 138
26 - 48 BOTH
4.10
CM-8, 9, 10  IB3
4.25
EVAP CANISTER
76 - 90
4 - 12 CURB
3.85
CM-7  IB3 / K3 CLIP
4.25 / 4.00
FUEL FILLER NECK
150 - 156
20 - 30 STREET
3.15
CM-12  CC4
3.25
EXHAUST HANGER
158 - 161
8 - 12 CURB
2.45
K4 CLIP AT CM-12
3.00
SHOCK CROSSMEMBER
106 - 110
0 - 14 BOTH
2.25
NOTHING
-
BRAKE AND WIRE LOOM
FULL LENGTH
6 - 9 STREET
1.65
4 IN. CROSSMEMBERS
3.25
* INCLUDES 1/4 AIR, OR 1.0 OVER THE TIRES. TIRE LIMIT = 29.0 + 4.2 + 1.0 - 30.1 = 4.10.
STACK
WHERE
PAD
SILL
SPACER SP-1
CROSSMEMBER
TOTAL
CM-1 TO 6, 11 TO 14
0.25
3.00
-
4.00
7.25
CM-7, 8, 9, 10
0.25
3.00
1.00
3.00
7.25
```

## SF-2611\_rev0\_sheet3.dxf

[Open the file](output/SF-2611_rev0_sheet3.dxf) · CAD drawing (DXF), 173 KB

```
Drawing with 385 objects on the layers 0, Defpoints, OBJECT, HIDDEN, CENTER, DIM, TEXT, BORDER, CHASSIS, WELD, ZONE, THIN
Text in the drawing:
CANEY CREEK COACH WORKS
CANEYVILLE, KENTUCKY
FLOOR SUBFRAME, ALUMINUM, 16 FT BOOKMOBILE BODY
JOB 2611  -  NOLIN-BARREN REGIONAL LIBRARY, UNIT 2
JOINT DETAILS
DWG SF-2611      REV 0      SHEET 3 OF 4
DRAWN ____________  04/14/2026     CHKD ____________
REPLACES SF-2407 REV 2 FOR JOB 2611. NOT RELEASED UNTIL CHECKED.
SCALE AS NOTED (D SIZE)   DIMENSIONS IN INCHES   TOL +/- 1/16
LOOKING FWD, CURB SIDE
FROM CENTERLINE, LOOKING OUT
CLIP K1
INBOARD
3/8 BOLT, 2 PER CLIP,
THROUGH BOTH WALLS
5/16 BOLT, 2 PER CROSSMEMBER. BOTTOM FLANGE ONLY.
UHMW PAD AT MOUNTS
DETAIL 1   4 IN. CROSSMEMBER ON SILL
SCALE 1:2   CM-5, 6, 13.  CM-1, 2, 3 SAME WITH THE CHANNEL BOLT PATTERN
LOOKING FWD, CURB SIDE
0.50
FROM CENTERLINE, LOOKING OUT
CLIP K3
INBOARD
5/16 x 1 CAP SCREW INTO TAPPED SP-1, 1 PER BLOCK
SP-1
DETAIL 2   3 IN. PAIR ON SPACERS
SCALE 1:2   CM-7, 8, 9, 10
FL-1
1/2 + 1/4
LINER 1/4
UHMW 2 x 5
MB-2
PAD 1/4
UHMW 3 x 5
LOOKING FWD, CURB SIDE
CHASSIS HOLE: MARK OFF THE UNIT
RIBS 1/4, 2 PER BRACKET, 3/16 FILLET BOTH SIDES
FROM OUTSIDE, LOOKING IN
DETAIL 3   SILL ON BODY MOUNT, BRACKET MB-2
SCALE 1:2   10 PLACES. 1/2 BOLTS, 2 PER BRACKET, SILL WALLS ONLY
AT MT 44, 82, 142 THE SAME BOLTS ALSO HOLD THE CLIP (SEE BELOW)
WALL POST, Y = 47
3/16 FILLET, 5356, BOTH SIDES
OF THE WEB, 2 IN. LONG.
STOP SHORT OF THE TOP FLANGE.
NO WELD ON THE FLANGES.
LA3319, FLAT LEG UP TOP
RABBET IN DECK 3/16 x 3-1/4
EASE CM TOP CORNER 1/4
DETAIL 4   EDGE ANGLE ON CROSSMEMBER END
SCALE 1:2   LOOKING FWD, CURB SIDE. ALL MEMBERS, BOTH ENDS
0.50
TS-1, 4 PLACES:
Y = +/-15.5 AND +/-44
3/8 x 1-1/2 BOLT AT
MID-HEIGHT OF THE WEB
DETAIL 5   CM-12 PAIR
SCALE 1:2   SECTION AT A TIE, LOOKING OUT
WHAT CARRIES WHAT
CROSSMEMBER LOAD GOES DOWN BY BEARING ON THE SILL.
BOLTS ONLY STOP IT SLIDING AND TIPPING.
CLIPS ARE CUT FROM LA3325, 1/4 IN. THICK. DO NOT
USE THE 3/16 ANGLE DROPS FOR CLIPS.
SILL HOLES SIT NEAR MID-HEIGHT, WHERE BENDING IS LOW.
KEEP THEM AT 1.75 FROM THE SILL BOTTOM.
UHMW PADS AND LINERS KEEP ALUMINUM OFF THE STEEL RAIL.
SF-2407 DETAIL B SHOWS THE BRACKET PASSING THROUGH THE
RAIL FLANGE. MB-2 IS MOVED OUT 3/4 TO CLEAR IT.
CLIP BOLT PATTERNS, PLAN VIEW, CURB SIDE, CROSSMEMBER OVER THE CLIP   SCALE 1:3.85     FWD <---     OUTBOARD IS UP
CM-1, 2, 3   K1
1.25
CM-5, 6, 13   K1
CM-4   K2
0.75
CM-11   K2
CM-14   K2
0.75
CM-7 TO 10   K3
1.40
CM-12   K4
SMALL CIRCLES 5/16 BOLTS. CENTERLINES ARE SILL BOLTS. CM-1: CLIP RUNS X 0 TO 4, BOLTS AT X 1.85. CHANNEL BOLTS 1.35 FROM BACK OF WEB, Y 12.5 AND 13.5. I-BEAM BOLTS 0.75 EACH
SIDE OF THE WEB, Y 13.0. DASHED CIRCLE: SP-1 SCREW, Y 15.5. STREET SIDE IS THE MIRROR IMAGE.
```

## SF-2611\_rev0\_sheet4.dxf

[Open the file](output/SF-2611_rev0_sheet4.dxf) · CAD drawing (DXF), 213 KB

```
Drawing with 599 objects on the layers 0, Defpoints, OBJECT, HIDDEN, CENTER, DIM, TEXT, BORDER, CHASSIS, WELD, ZONE, THIN
Text in the drawing:
CANEY CREEK COACH WORKS
CANEYVILLE, KENTUCKY
FLOOR SUBFRAME, ALUMINUM, 16 FT BOOKMOBILE BODY
JOB 2611  -  NOLIN-BARREN REGIONAL LIBRARY, UNIT 2
PARTS, HOLE TABLE, MATERIAL, CUT LIST
DWG SF-2611      REV 0      SHEET 4 OF 4
DRAWN ____________  04/14/2026     CHKD ____________
REPLACES SF-2407 REV 2 FOR JOB 2611. NOT RELEASED UNTIL CHECKED.
SCALE AS NOTED (D SIZE)   DIMENSIONS IN INCHES   TOL +/- 1/16
PARTS   SCALE 1:3
0.75
1.25
K1  12 REQD
LA3325 x 4.0
1.00
1.25
K2  6 REQD
LA3325 x 5.0  **
K3  8 REQD
LA3325 x 6.0  (HIGH)  **
1.25
K4  2 REQD
LA3325 x 6.0
CLIPS: VERTICAL LEG SHOWN, HEEL AT TOP. HOLES 13/32. FLAT LEG HOLES 11/32, MATCH DRILLED FROM THE CROSSMEMBER.
** DRILL 17/32 WHERE THE BOLT IS SHARED WITH MB-2: BOTH HOLES OF K2 AT CM-4 AND CM-11, FORWARD HOLE OF K3 AT CM-7.
0.75
1.00
SP-1  16 REQD
FB0310, 1 THK. TAP 5/16-18
0.75
FL-1  10 REQD
1/2 + 1/4 x 3 BAR
TS-1  4 REQD
FB0305, 1/2 THK
PAD  10 REQD
1/4 UHMW
LINER  10 REQD
1/4 UHMW
1.00
MB-2 PLATE  10 REQD
1/4 PL, 5 x 4-3/4
MB-2 FOOT  10 REQD
1/4 PL. HOLE: MARK OFF CHASSIS
0.50
MB-2 RIB  20 REQD
1/4 PL
MB-2 WELDED ON THE BENCH.
3/16 FILLET, 5356, BOTH SIDES
OF EVERY JOINT. PLATE STANDS
ON THE FOOT, FLUSH AT THE BACK.
RIBS FLUSH WITH THE PLATE ENDS.
ALL TEN FIT EITHER SIDE.
CROSSMEMBER HOLES   ALL 95.0 LONG, SQUARE ENDS. BOTTOM FLANGE AND WEB ONLY. SAME AT BOTH ENDS.
MEMBER
SECTION
HOLES
WHERE
CM-1 TO 4, 14
CC4x1.74
4 x 11/32
Y = 12.5 AND 13.5, 1.35 FROM THE BACK OF THE WEB
CM-12 A, B
CC4x1.74
4 x 11/32
SAME. PLUS 13/32 IN THE WEB AT MID-HEIGHT, Y = 15.5 AND 44, BOTH SIDES
CM-5, 6, 11, 13
IB4x2.31
4 x 11/32
Y = 13.0, 0.75 EACH SIDE OF THE WEB
CM-7 TO 10, A, B
IB3x2.03
6 x 11/32
SAME. PLUS ONE AT Y = 15.5, 0.75 FROM THE WEB, SIDE AWAY FROM THE GAP
SILL HOLES   THROUGH BOTH SIDE WALLS, 1.75 UP FROM THE BOTTOM. X FROM THE FRONT END. STREET AND CURB ALIKE.
NO.
X
DRILL
FOR
1
0.75
13/32
CM-1
2
3.25
13/32
CM-1
3
6.50
17/32
MB-2
4
9.50
17/32
MB-2
5
13.75
13/32
CM-2
6
16.25
13/32
CM-2
7
27.75
13/32
CM-3
8
30.25
13/32
CM-3
9
42.50
17/32
CM-4 + MB-2
10
45.50
17/32
CM-4 + MB-2
11
55.75
13/32
CM-5
NO.
X
DRILL
FOR
12
58.25
13/32
CM-5
13
69.75
13/32
CM-6
14
72.25
13/32
CM-6
15
80.50
17/32
MB-2
16
83.50
17/32
CM-7 + MB-2
17
86.50
13/32
CM-7
18
97.50
13/32
CM-8
19
100.50
13/32
CM-8
20
111.50
13/32
CM-9
21
114.50
13/32
CM-9
22
125.50
13/32
CM-10
NO.
X
DRILL
FOR
23
128.50
13/32
CM-10
24
140.50
17/32
CM-11 + MB-2
25
143.50
17/32
CM-11 + MB-2
26
153.50
13/32
CM-12
27
156.50
13/32
CM-12
28
167.75
13/32
CM-13
29
170.25
13/32
CM-13
30
182.50
17/32
MB-2
31
185.50
17/32
MB-2
32
188.00
13/32
CM-14
33
191.00
13/32
CM-14
BILL OF MATERIAL
ITEM
DESCRIPTION
QTY
LB EA
LB
1A
CC4x1.74 x 95.0 CROSSMEMBER
7
13.76
96.3
1B
IB4x2.31 x 95.0 CROSSMEMBER
4
18.30
73.2
1C
IB3x2.03 x 95.0 CROSSMEMBER
8
16.07
128.6
2
RT3225 x 192.0 SILL, 3 x 2 x 1/4 TUBE
2
42.40
84.8
3
LA3319 x 192.0 EDGE ANGLE, 3 x 3 x 3/16
2
20.48
41.0
4
CLIPS K1 TO K4, LA3325, 3 x 3 x 1/4
28

19.3
5
SPACER SP-1, 1 x 3 x 2
16
0.59
9.4
6
MOUNT BRACKET MB-2, 1/4 PLATE
10
1.33
13.3
7
FILLER FL-1, 1/2 + 1/4 BAR
10
0.99
9.9
8
UHMW PADS AND LINERS
20

2.7
9
TIE BLOCK TS-1
4
0.44
1.8
10
STAINLESS BOLTS, NUTS, WASHERS
LOT

21.2
11
WELD METAL, PRIMER, SEALANT
LOT

6.0

SUBFRAME TOTAL  (SF-2407 STEEL WAS 840.0)


507.4
CUT LIST   ALL FROM BARREN RIVER STOCK, 1/8 KERF
STOCK
LENGTH
STICKS
CUTS
CC4x1.74
25 FT
3 OF 4
(1) CM-1, 2, 3   (2) CM-4, 12A, 12B   (3) CM-14
IB4x2.31
25 FT
2 OF 3
(1) CM-5, 6, 11   (2) CM-13
IB3x2.03
25 FT
3 OF 5
(1) CM-7A, 7B, 8A   (2) CM-8B, 9A, 9B   (3) CM-10A, 10B
RT3225
25 FT
2 OF 4
ONE SILL FROM EACH
LA3319
25 FT
2 OF 4
ONE EDGE ANGLE FROM EACH
LA3325
25 FT
1 OF 6
12 K1, 6 K2, 8 K3, 2 K4 = 142 IN. WITH KERF
FB0310
12 FT
1 OF 2
16 SP-1 AT 2.0
FB0305
12 FT
1 OF 3
10 FL-1 AT 4.5, 4 TS-1 AT 3.0
FB0325
12 FT
1 OF 7
10 FL-1 AT 4.5
SH0250
4 x 8
1 OF 3
10 MB-2 PLATES, 10 FEET, 20 RIBS
UH0250
10 FT
1 OF 8
10 PADS 3 x 5, 10 LINERS 2 x 5
BOLTS AND SCREWS, 18-8 STAINLESS
QTY
SIZE
WHERE
46
3/8-16 x 3
CLIP TO SILL
10
1/2-13 x 4
MB-2 TO SILL
10
1/2-13 x 4-1/2
MB-2 AND CLIP TO SILL, CM-4, CM-7, CM-11
4
3/8-16 x 1-1/2
TS-1 TIES AT CM-12
76
5/16-18 x 1-1/4
CROSSMEMBER BOTTOM FLANGE TO CLIP
16
5/16-18 x 1 CAP SCREW
CROSSMEMBER TO TAPPED SP-1
210
#14 x 1-1/2 SELF-DRILLING
DECK TO CROSSMEMBERS AND EDGE ANGLE
MB-2 TO CHASSIS: REUSE THE 2407 BOLT SIZE.
CHECK AT THE UNIT.
```
