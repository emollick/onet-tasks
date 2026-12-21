# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BF-2604\_design\_calculations.xlsx

[Open the file](output/BF-2604_design_calculations.xlsx) · Excel workbook, 175 KB

**Sheet: Summary**

| BF-4 bottom frame: design calculations for drawing BF-2604 Rev A |   |   |   |   |
|---|---|---|---|---|
| Design basis DB-2604 Rev A. Inches, pounds, seconds unless noted. Every result below is a live formula. |   |   |   |   |
| Result | Value | Limit | Unit | Comment |
| Complete frame, air | 414.466 |   | lb | Items 1 to 44. Same figure as the drawing |
| Complete frame, water | 304.649 |   | lb | Items 1 to 44. Same figure as the drawing |
| Bridle, air | 4.75 |   | lb | Items 45 to 49 |
| A. Hoisted load | 481.216 | 500 | lb | CLOSE. Needs the 6 ft davit rating. Nothing heavy can be added |
| B. Sliding factor | 1.5266 | 1.5 min |   | CLOSE. Tightest of the strength and stability cases. It sets the nine bricks |
| C. Tipping factor, current | 4.8852 | 2.0 min |   |   |
| D. Tipping factor, snag | 2.1261 | 1.5 min |   |   |
| E. Bearing, worst foot | 76.0317 | 85 max | lb/ft2 |   |
| F. Lift eye factor on yield | 2.3474 | 2.0 min |   | Set by side bending when the frame hangs from two eyes |
| F. Eye weld shear | 2614.14 | 5,000 max | psi |   |
| F. Leg factor on yield | 2.1334 | 2.0 min |   | Worst place on any leg, whole frame acting |
| CG offset in air | 0.7115 | 1.0 max | in | Toward the battery side |
| ADCP face height | 24.5 | 24 to 30 | in | CLOSE to the low end on purpose; 24.25 at the bottom of tolerance |
| Compass to battery | 14.2506 | 12 min | in |   |
| CTD intake to structure | 5.7633 | 4 min | in |   |
| Beacon top 3 in. to metal | 3.25 | 3 min | in |   |
| Width through the gate | 55 | 66 max | in |   |
| Hook height needed | 105.319 | 118 max | in |   |
| Requirements not met | 0 |   |   | Count from the Requirements sheet |
| Position checks not met | 0 |   |   | Count from Clearances, including data sheet and VO-12 rules |
| Weight check, Parts against CG | 0 |   |   | Must be 0 |
| Force balance, frame model | 0 |   | lb | Must be 0 |
| Assumptions that matter. Each is also written next to the number it affects. |   |   |   |   |
| -  Weld metal 1.0 lb; straps and loose fasteners 25 in2 of drag area; ADCP cable 0.4 in. diameter. These feed Cases A and B, which are the close ones. |   |   |   |   |
| -  Instrument CG at mid-length. If the battery CG is 1 in. off its middle, the frame CG moves 0.13 in. |   |   |   |   |
| -  Bridle legs 60 in. so that each 3/8 HMPE leg can take two full splice buries (72 diameters each). Caleb to confirm his splice. |   |   |   |   |
| -  Shackle inside length 1-7/16 in. and anode hole spacing of at least 2-3/4 in.; neither is on the stock list. Check the parts before drilling. |   |   |   |   |
| -  Weld filler is a shop consumable. It is not on the stock list. |   |   |   |   |
| -  Densities of G-10, neoprene, HMPE and polyester are typical values; together they affect the water weight by less than 0.2 lb. |   |   |   |   |
| -  Case F: mud and bridle are spread over the frame in proportion to weight. Rails count as rigidly welded to the legs. E and G are handbook values. |   |   |   |   |
| -  Settlement into the mud is ignored, as DB-2604 section 2 says. |   |   |   |   |
| Sheets |   |   |   |   |
| Requirements | DB-2604 line by line, then Leilani's six points |   |   |   |
| Parts | Parts list and fastener schedule; item numbers are the balloons |   |   |   |
| CG | Where every weight sits |   |   |   |
| Inputs | Every typed number, with its source |   |   |   |
| Clearances | Positions, data sheet rules, davit and gate |   |   |   |
| Drag | Projected areas at 72 headings |   |   |   |
| Cases A-E / Case F / F frame | Load cases |   |   |   |
| Stock | Used against available |   |   |   |

**Sheet: Requirements**

| DB-2604 requirements, one by one |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Value obtained, limit, and where it is shown. "Close" = within 5% of the limit. |   |   |   |   |   |   |   |
| No. | Requirement | What the design does | Value | Limit | Margin | Result | Where it is shown |
| DB-2604 section 2. Instruments |   |   |   |   |   |   |   |
| 2.1 | Carry ADCP, CTD, battery and beacon | Items 16 to 19, with the ADCP cable, item 20 | 4 | 4 instruments |   | Meets | Sheets 1 and 2; Parts |
| 2.2 | ADCP axis vertical, looking up, on plan center of the feet | Ring plate is level and on center | 0 | 0 off center |   | Meets | Sheet 1; sheet 3 detail A |
| 2.2 | Transducer face 24 to 30 in. high | Low in the range, to help Case D | 24.5 | 24 to 30, so +/- 1/4 stays inside | 0.5 | Meets, close | Sheet 2; Clearances |
| 2.2 | Beam 3 mark in line with Foot 1 | Note and mark on plan | In line | In line |   | Meets | Sheet 1 |
| 2.3 | ADCP clear zone, 35 deg cone from the rim of the 9.0 dia. face, nothing in it including slack bridle | Everything is below the face. Highest item is the lift eye tip; bridle is lashed below that | 0.9705 | 0 or more below the face | 0.9705 | Meets | Sheets 1 and 2 (cone in red); Clearances |
| 2.4 | CTD axis horizontal, intake 18 +/- 1 in. high | On the upper rail, Foot 1 - Foot 3 side | 18 | 17 to 19 | 1 | Meets | Sheets 2 and 3; Clearances |
| 2.4 | No structure within 4 in. of the intake apart from its guard | Nearest is Leg 1 | 5.7633 | 4 or more | 1.7633 | Meets | Sheet 3 view E; Clearances |
| 2.5 | Battery no closer than 12 in. to the ADCP compass, to nearest surface | On the opposite side from Foot 1, low | 14.2506 | 12 or more | 2.2506 | Meets | Sheet 2 right side view; Clearances |
| 2.5 | Battery comes off and goes back on deck without disturbing the ADCP | Undo 4 locknuts, unplug, lift straight up. No ADCP part is touched | 4 | 4 nuts, one wrench |   | Meets | Sheet 3 detail B; Clearances |
| 2.6 | Beacon vertical, transducer up, no metal within 3 in. of its upper 3 in. | Bracket and straps stop at 9.75 in. | 3.25 | 3 or more | 0.25 | Meets | Sheet 3 detail D; Clearances |
| 2.7 | Every instrument inside the plan outline of the feet | Least inside is the CTD broadside edge | 3.45 | 0 or more inside |   | Meets | Sheet 1 (outline shown); Clearances |
| 2.7 | No instrument lower than 4 in. | Beacon is lowest | 5 | 4 or more | 1 | Meets | Sheet 2; Clearances |
| DB-2604 section 3. Frame |   |   |   |   |   |   |   |
| 3.1 | Three feet, equally spaced | 120 deg apart on a 26 in. radius | 3 | 3 feet |   | Meets | Sheet 1 |
| 3.1 | Welded 6061-T6 from shop stock; bought items marked BUY | All lines within Available after reservations. Nothing to buy; weld filler assumed on hand | 0 | 0 lines overdrawn |   | Meets | Sheet 5; Stock |
| 3.2 | Ballast is the 26 lb coated bricks, bolted on and removable | Nine bricks, three to a foot. 12 are free | 9 | 12 or fewer | 3 | Meets | Sheet 4 detail G; Parts |
| 3.3 | All pipe drilled to flood and drain, no credit for trapped air | 3/8 holes at both ends of every pipe. Water weights use solid metal only | 3/8 dia. | No credit taken |   | Meets | Sheet 1 note 3; Parts |
| 3.4 | No carbon steel on frame or bridle | All hardware 316; rope bridle | 0 | 0 steel lines |   | Meets | Sheet 5; Stock |
| 3.5 | Instruments, stainless and lead isolated from the aluminum | HDPE saddles and liners, G-10 seat and eye bushings, neoprene pads, sleeves and washers on every bolt | All joints | All joints |   | Meets | Sheet 3; sheet 4 detail J |
| 3.5 | At least two zinc anodes, bolted to bare metal | One on each side near Foot 1 | 2 | 2 or more | 0 | Meets | Sheet 1; sheet 4 detail H |
| 3.6 | Bridle legs 60 deg or more from horizontal when loaded | 60 in. legs | 77.8899 | 60 or more | 17.8899 | Meets | Sheet 5 hoisting arrangement; Clearances |
| 3.6 | Bridle stays on the frame for the whole deployment | Shackled to the eyes, lashed to five lugs | Stays on | Stays on |   | Meets | Sheets 1 and 2; sheet 1 note 9 |
| 3.7 | CG in air within 1.0 in. of the plan center of the lift eyes | Trimmed by which side of each foot has the two-brick stack | 0.7115 | 1.0 or less | 0.2885 | Meets | Sheet 1; CG |
| 3.8 | Passes the rail gate | One side of the triangle turned parallel to the rail | 55 | 66 (72 less 3 each side) | 11 | Meets | Sheet 1; Clearances |
| 3.8 | Hangs from the davit within VO-12 hook height | 6 ft row of the table | 105.319 | 118 | 12.6807 | Meets | Sheet 5 hoisting arrangement; Clearances |
| DB-2604 section 4. Load cases |   |   |   |   |   |   |   |
| A | Hoisting: load within the davit rating at the working radius (lb) | Radius works out between 5 and 6 ft, so the 6 ft rating applies | 481.216 | 500 | 18.7844 | Meets, close | Sheet 5; Cases A-E |
| B | Sliding at 2.5 ft/s, friction 0.35 | Worst of 72 headings | 1.5266 | 1.5 or better | 0.0266 | Meets, close | Cases A-E; Drag |
| C | Tipping in current | Worst edge and worst drag moment together | 4.8852 | 2.0 or better | 2.8852 | Meets | Cases A-E; Drag |
| D | Snagged line, 75 lb at the highest point | At the ADCP face | 2.1261 | 1.5 or better | 0.6261 | Meets | Cases A-E |
| E | Bearing on the most heavily loaded foot (lb/ft2) | 16 in. dia. feet, hole area taken out | 76.0317 | 85 or less | 8.9683 | Meets | Cases A-E |
| F | Lift eye, factor on as-welded yield | 3/8 plate, any two eyes | 2.3474 | 2.0 or better | 0.3474 | Meets | Sheet 4 detail F; Case F |
| F | Lift eye weld, shear on the throat (psi) | Four 3/16 fillets, 1-3/4 long | 2614.14 | 5,000 or less | 2385.86 | Meets | Sheet 4 detail F; Case F |
| F | Member the eye is welded to (leg), factor on as-welded yield | 1-1/2 sch 40 pipe, worst point on any leg | 2.1334 | 2.0 or better | 0.1334 | Meets | Case F; F frame |
| DB-2604 section 6. Drawing |   |   |   |   |   |   |   |
| 6 | BF-2604 Rev A on the Institute 17 x 11 border, inches, third angle, +/- 1/4 unless tighter | Five sheets | Rev A | As stated |   | Meets | BF-2604 sheets 1 to 5 |
| Leilani Graham, 24 February 2026: things to fix after BF-3 |   |   |   |   |   |   |   |
| 1 | Somewhere to lash each bridle leg down, lower than the ADCP face | Five lash lugs under the upper rails, about 6 in. below the face. Every leg passes at least two | Done | Asked for |   | Meets | Sheets 1 and 2; sheet 1 note 9 |
| 2 | 1 in. holes through each foot; round feet | Four 1 in. holes in each 16 in. round foot | Done | Asked for |   | Meets | Sheet 1; sheet 4 detail G |
| 3 | Everything undone on deck 3/8-16 with locknuts, one wrench | Every fastener on the frame is 3/8-16 with a 9/16 locknut | Done | Asked for |   | Meets | Sheet 5 parts list |
| 4 | Proper saddles and straps for the battery; lift it out without taking anything else off | Two HDPE saddles, two 316 straps, straight lift clear of the leg and rail | Done | Asked for |   | Meets | Sheet 3 detail B; Clearances |
| 5 | A tag-line tie point low down at each foot | Lug with 1 in. hole on the outside of each foot, hole 1-3/4 in. up | Done | Asked for |   | Meets | Sheets 1 and 2; sheet 4 detail G |
| 6 | Anodes on bare metal and where they can be seen on the drawing | Two anodes on bare pads, on top of the side rails, masked if the frame is ever painted | Done | Asked for |   | Meets | Sheet 1; sheet 4 detail H |

**Sheet: Parts**

| Parts list with weight in air and in water |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Item numbers are the balloon numbers on BF-2604. Weights are built from the stock list unit weights; water weight = air weight x (1 - 63.1 / density). |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Qty | Description | Material | Stock no. | Net size each | Unit of size | Stock lb per unit | Weight each, air (lb) | Weight, air (lb) | Weight, water (lb) | Stock drawn | How weighed / assumption |
| Welded frame |   |   |   |   |   |   |   |   |   |   |   |   |
| 1 | 3 | Foot, 1/4 plate, 16 dia., four 1 dia. holes | 6061-T6 | AL-250 | 197.92 | in2 | 56.4 | 4.8449 | 14.5348 | 9.1189 | 1 | Area / plate area x plate weight. All 1/4 plate parts nest on one plate |
| 2 | 3 | Leg, pipe 1-1/2 sch 40 | 6061-T6 | AP-150 | 24.3624 | in | 0.94 | 1.9084 | 5.7252 | 3.5919 | 6.0906 | Centerline length, copes not deducted |
| 3 | 1 | Lower rail, battery side, pipe 1-1/4 sch 40 | 6061-T6 | AP-125 | 38.4326 | in | 0.79 | 2.5301 | 2.5301 | 1.5874 | 3.2027 | Cut length between legs |
| 4 | 2 | Lower rail, sides, pipe 1 sch 40 | 6061-T6 | AP-100 | 38.4326 | in | 0.58 | 1.8576 | 3.7151 | 2.3308 | 6.4054 | Cut length between legs |
| 5 | 3 | Upper rail, pipe 1-1/4 sch 40 | 6061-T6 | AP-125 | 22.0548 | in | 0.79 | 1.4519 | 4.3558 | 2.7328 | 5.5137 | Cut length between legs |
| 6 | 1 | ADCP ring plate, 1/4, 15 OD x 7-3/8 ID | 6061-T6 | AL-250 | 133.996 | in2 | 56.4 | 3.2801 | 3.2801 | 2.0579 | 0 | On the same plate as item 1 |
| 7 | 3 | Lift eye, 3/8 x 3 x 4-3/8, 3/4 hole | 6061-T6 | AF-383 | 4.375 | in | 1.32 | 0.4813 | 1.4438 | 0.9058 | 1.0938 | Rectangle; hole and taper not deducted |
| 8 | 3 | Tag-line lug, 3/8 x 2 x 2-1/2, 1 dia. hole | 6061-T6 | AF-382 | 2.5 | in | 0.88 | 0.1833 | 0.55 | 0.3451 | 0.625 | Rectangle |
| 9 | 12 | Ballast clip, L 1-1/2 x 1-1/2 x 1/4 x 1-1/2 long, upright cut to 1-1/8 | 6061-T6 | AA-154 | 1.5 | in | 0.81 | 0.1013 | 1.215 | 0.7623 | 1.5 | Full angle section, cut-down not deducted |
| 10 | 2 | Battery cross bar, 3/8 x 2 x 10-1/2 | 6061-T6 | AF-382 | 10.5 | in | 0.88 | 0.77 | 1.54 | 0.9662 | 1.75 | Rectangle |
| 11 | 2 | CTD bracket, 1/4 x 2 x 7-1/4 | 6061-T6 | AF-142 | 7.25 | in | 0.59 | 0.3565 | 0.7129 | 0.4473 | 1.2083 | Rectangle |
| 12 | 1 | Beacon bracket, 1/4 x 5-1/2 x 6 | 6061-T6 | AL-250 | 33 | in2 | 56.4 | 0.8078 | 0.8078 | 0.5068 | 0 | On the same plate as item 1 |
| 13 | 2 | Anode pad, 3/8 x 3 x 8, bare metal | 6061-T6 | AF-383 | 8 | in | 1.32 | 0.88 | 1.76 | 1.1042 | 1.3333 | Rectangle |
| 14 | 5 | Bridle lash lug, 1/4 x 2 x 1-1/2, 3/4 hole | 6061-T6 | AF-142 | 2 | in | 0.59 | 0.0983 | 0.4917 | 0.3085 | 0.8333 | ASSUMED 2 in. of bar each |
| 15 | 1 | Weld metal | ER5356 |   |   |   |   | 1 | 1 | 0.6274 |   | ASSUMED allowance. Filler is not on the stock list; taken as a shop consumable |
| Instruments |   |   |   |   |   |   |   |   |   |   |   |   |
| 16 | 1 | ADCP, 600 kHz, S/N 2287 | Supplied |   |   |   |   | 29 | 29 | 12.9 |   | IP-041, weighed |
| 17 | 1 | CTD with oxygen and turbidity, S/N 0915 | Supplied |   |   |   |   | 24.5 | 24.5 | 10.8 |   | IP-057, weighed |
| 18 | 1 | Battery housing, S/N B-12 | Supplied |   |   |   |   | 55 | 55 | 22.6 |   | IP-063, weighed, with cells |
| 19 | 1 | Locator beacon, 27 kHz, S/N 118 | Supplied |   |   |   |   | 4.5 | 4.5 | 2.5 |   | IP-070, weighed |
| 20 | 1 | ADCP to battery cable, 60 in. | Supplied |   |   |   |   | 1.2 | 1.2 | 0.5 |   | IP-041 |
| Instrument mounts |   |   |   |   |   |   |   |   |   |   |   |   |
| 21 | 1 | ADCP seat ring, 1/8 G-10, 9 OD x 7-1/8 ID | G-10 | PG-125 | 2.9683 | in3 | 1.2 | 0.1929 | 0.1929 | 0.0845 | 1 | Volume x ASSUMED density. Sheet also yields item 31 |
| 22 | 1 | ADCP split clamp, 1 thick, 11-1/2 OD x 7 bore | HDPE | PH-100 | 65.3844 | in3 | 39.7 | 2.2533 | 2.2533 | -0.1317 | 0.25 | Volume / sheet volume x sheet weight |
| 23 | 2 | Battery saddle, 2 x 5 x 1-3/4 | HDPE | PH-200 | 11.1 | in3 | 19.9 | 0.3835 | 0.767 | -0.0448 | 1 | Block less the cradle. One block makes items 23, 25, 27, 29 |
| 24 | 2 | Battery strap, 1/8 x 2 x 22 | 316 | XF-182 | 22 | in | 0.87 | 1.595 | 3.19 | 2.7883 | 3.6667 | Developed length |
| 25 | 2 | CTD saddle, 2 x 4 x 2-11/16 | HDPE | PH-200 | 16.44 | in3 | 19.9 | 0.568 | 1.136 | -0.0664 | 0 | Block less the cradle |
| 26 | 2 | CTD strap, 1/8 x 2 x 17 | 316 | XF-182 | 17 | in | 0.87 | 1.2325 | 2.465 | 2.1546 | 2.8333 | Developed length |
| 27 | 2 | Beacon saddle, 2 x 3 x 1-1/8 | HDPE | PH-200 | 4.95 | in3 | 19.9 | 0.171 | 0.342 | -0.02 | 0 | Block less the cradle |
| 28 | 2 | Beacon strap, 1/8 x 2 x 10-1/2 | 316 | XF-182 | 10.5 | in | 0.87 | 0.7612 | 1.5225 | 1.3308 | 1.75 | Developed length |
| 29 | 1 | Strap liner, 1/8 x 2 HDPE, 61 in. total | HDPE | PH-200 | 15.25 | in3 | 19.9 | 0.5269 | 0.5269 | -0.0308 | 0 | Two each 16, 9 and 5-1/2 in., sliced from the 2 in. block |
| 30 | 12 | Pad under bricks, 1/16 x 2 x 2 | Neoprene | PN-062 | 2 | in | 0.06 | 0.01 | 0.12 | 0.0226 | 2 |   |
| 31 | 3 | Lift eye isolator: 3 bushing rings + 2 washers, 1/8 G-10 | G-10 | PG-125 | 0.4285 | in3 | 1.2 | 0.0278 | 0.0835 | 0.0366 | 0 | 3/8 thick bushing in the eye, 1/8 washer each side: 5/8 total in an 11/16 shackle |
| Ballast and anodes |   |   |   |   |   |   |   |   |   |   |   |   |
| 32 | 9 | Lead brick, 2 x 4 x 8, coated | Lead | BL-026 |   | ea | 26 | 26 | 234 | 213.159 | 9 | Stock list weight |
| 33 | 6 | Ballast rod, 3/8-16 x 5-3/4 | 316 | HR-3836 | 5.75 | in | 0.95 | 0.1517 | 0.9104 | 0.7958 | 2 | Two-brick stacks |
| 34 | 6 | Ballast rod, 3/8-16 x 3-3/4 | 316 | HR-3836 | 3.75 | in | 0.95 | 0.099 | 0.5938 | 0.519 | 0 | Single bricks. From the same two rods |
| 35 | 2 | Zinc anode, 1/2 x 3 x 6 | Zinc | BA-Z23 |   | ea | 2.3 | 2.3 | 4.6 | 3.9489 | 2 | ASSUMED hole spacing at least 2-3/4 in.; pad drilled to match the anode |
| Fasteners (quantities from the schedule below) |   |   |   |   |   |   |   |   |   |   |   |   |
| 36 | 8 | Hex bolt, 3/8-16 x 1-1/2 | 316 | HB-3815 |   | ea | 0.07 | 0.07 | 0.56 | 0.4895 | 8 |   |
| 37 | 12 | Hex bolt, 3/8-16 x 2 | 316 | HB-3820 |   | ea | 0.08 | 0.08 | 0.96 | 0.8391 | 12 |   |
| 38 | 2 | Hex bolt, 3/8-16 x 5 | 316 | HB-3850 |   | ea | 0.17 | 0.17 | 0.34 | 0.2972 | 2 |   |
| 39 | 46 | Locknut, 3/8-16, nylon insert | 316 | HN-38L |   | ea | 0.02 | 0.02 | 0.92 | 0.8042 | 46 |   |
| 40 | 4 | Hex nut, 3/8-16 | 316 | HN-38 |   | ea | 0.02 | 0.02 | 0.08 | 0.0699 | 4 |   |
| 41 | 56 | Flat washer, 3/8 | 316 | HW-38F |   | ea | 0.01 | 0.01 | 0.56 | 0.4895 | 56 |   |
| 42 | 16 | Fender washer, 3/8 x 1-1/2 | 316 | HW-38D |   | ea | 0.03 | 0.03 | 0.48 | 0.4196 | 16 |   |
| 43 | 32 | Isolating sleeve, 3/8 bolt, trimmed | Acetal | HI-38S |   | ea | 0 | 0 | 0 | 0 | 32 | Stock list gives weight as negligible |
| 44 | 44 | Isolating washer, 3/8 G-10 | G-10 | HI-38W |   | ea | 0 | 0 | 0 | 0 | 44 | Stock list gives weight as negligible |
| Bridle (stays on the frame) |   |   |   |   |   |   |   |   |   |   |   |   |
| 45 | 3 | Bridle leg, 3/8 HMPE, 60 in. eye hole to link | HMPE | RH-038 | 10 | ft | 0.04 | 0.4 | 1.2 | -0.052 | 30 | ASSUMED 10 ft of rope for each leg |
| 46 | 6 | Thimble, 3/8 rope | 316 | RT-38X |   | ea | 0.1 | 0.1 | 0.6 | 0.5244 | 6 |   |
| 47 | 3 | Bow shackle, 3/8, WLL 2,000 lb | 316 | RS-38X |   | ea | 0.35 | 0.35 | 1.05 | 0.9178 | 3 |   |
| 48 | 1 | Pear link, 5/8, WLL 4,000 lb | 316 | RL-58X |   | ea | 1.5 | 1.5 | 1.5 | 1.3111 | 1 |   |
| 49 | 1 | Lashing cord, 1/4 polyester | Polyester | RP-025 | 20 | ft | 0.02 | 0.4 | 0.4 | 0.1079 | 20 | ASSUMED 20 ft |
|   |   | Complete frame (items 1 to 44) |   |   |   |   |   |   | 414.466 | 304.649 |   |   |
|   |   | Bridle (items 45 to 49) |   |   |   |   |   |   | 4.75 | 2.8092 |   |   |

… (11 more rows in the original file)

**Sheet: CG**

| Center of gravity, in air and in water |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Origin: plan center of the three feet, at the underside of the feet. +Y toward Foot 1, +X toward the Foot 3 side, +Z up. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | What and where | Qty | Weight each, air | Weight, air (lb) | Weight, water (lb) | X (in) | Y (in) | Z (in) | Air W x X | Air W x Y | Air W x Z | Water W x X | Water W x Y | Water W x Z |
| 1 | Foot 1 | 1 | 4.8449 | 4.8449 | 3.0396 | 0 | 26 | 0.125 | 0 | 125.968 | 0.6056 | 0 | 79.0305 | 0.38 |
| 1 | Foot 2 | 1 | 4.8449 | 4.8449 | 3.0396 | -22.5167 | -13 | 0.125 | -109.091 | -62.984 | 0.6056 | -68.4425 | -39.5153 | 0.38 |
| 1 | Foot 3 | 1 | 4.8449 | 4.8449 | 3.0396 | 22.5167 | -13 | 0.125 | 109.091 | -62.984 | 0.6056 | 68.4425 | -39.5153 | 0.38 |
| 2 | Leg 1 | 1 | 1.9084 | 1.9084 | 1.1973 | 0 | 19.7432 | 10.7015 | 0 | 37.6777 | 20.4226 | 0 | 23.6384 | 12.8129 |
| 2 | Leg 2 | 1 | 1.9084 | 1.9084 | 1.1973 | -17.0981 | -9.8716 | 10.7015 | -32.6298 | -18.8388 | 20.4226 | -20.4715 | -11.8192 | 12.8129 |
| 2 | Leg 3 | 1 | 1.9084 | 1.9084 | 1.1973 | 17.0981 | -9.8716 | 10.7015 | 32.6298 | -18.8388 | 20.4226 | 20.4715 | -11.8192 | 12.8129 |
| 3 | Lower rail, battery side | 1 | 2.5301 | 2.5301 | 1.5874 | 0 | -11.7279 | 4.5 | 0 | -29.6732 | 11.3857 | 0 | -18.6165 | 7.1432 |
| 4 | Lower rail, Foot 1 - Foot 3 | 1 | 1.8576 | 1.8576 | 1.1654 | 10.1566 | 5.8639 | 4.5 | 18.8667 | 10.8927 | 8.3591 | 11.8367 | 6.8339 | 5.2444 |
| 4 | Lower rail, Foot 1 - Foot 2 | 1 | 1.8576 | 1.8576 | 1.1654 | -10.1566 | 5.8639 | 4.5 | -18.8667 | 10.8927 | 8.3591 | -11.8367 | 6.8339 | 5.2444 |
| 5 | Upper rail, Foot 2 - Foot 3 | 1 | 1.4519 | 1.4519 | 0.9109 | 0 | -7 | 20.295 | 0 | -10.1636 | 29.4671 | 0 | -6.3765 | 18.4872 |
| 5 | Upper rail, Foot 1 - Foot 3 | 1 | 1.4519 | 1.4519 | 0.9109 | 6.0622 | 3.5 | 20.295 | 8.8019 | 5.0818 | 29.4671 | 5.5222 | 3.1882 | 18.4872 |
| 5 | Upper rail, Foot 1 - Foot 2 | 1 | 1.4519 | 1.4519 | 0.9109 | -6.0622 | 3.5 | 20.295 | -8.8019 | 5.0818 | 29.4671 | -5.5222 | 3.1882 | 18.4872 |
| 6 | ADCP ring plate | 1 | 3.2801 | 3.2801 | 2.0579 | 0 | 0 | 21.25 | 0 | 0 | 69.7025 | 0 | 0 | 43.7303 |
| 7 | Lift eye 1 | 1 | 0.4813 | 0.4813 | 0.3019 | 0 | 13.2604 | 21.5305 | 0 | 6.3815 | 10.3616 | 0 | 4.0037 | 6.5007 |
| 7 | Lift eye 2 | 1 | 0.4813 | 0.4813 | 0.3019 | -11.4838 | -6.6302 | 21.5305 | -5.5266 | -3.1908 | 10.3616 | -3.4673 | -2.0018 | 6.5007 |
| 7 | Lift eye 3 | 1 | 0.4813 | 0.4813 | 0.3019 | 11.4838 | -6.6302 | 21.5305 | 5.5266 | -3.1908 | 10.3616 | 3.4673 | -2.0018 | 6.5007 |
| 8 | Tag-line lug 1 | 1 | 0.1833 | 0.1833 | 0.115 | 0 | 32.4 | 1.5 | 0 | 5.94 | 0.275 | 0 | 3.7267 | 0.1725 |
| 8 | Tag-line lug 2 | 1 | 0.1833 | 0.1833 | 0.115 | -28.0592 | -16.2 | 1.5 | -5.1442 | -2.97 | 0.275 | -3.2274 | -1.8633 | 0.1725 |
| 8 | Tag-line lug 3 | 1 | 0.1833 | 0.1833 | 0.115 | 28.0592 | -16.2 | 1.5 | 5.1442 | -2.97 | 0.275 | 3.2274 | -1.8633 | 0.1725 |
| 9 | Ballast clips, Foot 1 | 4 | 0.1013 | 0.405 | 0.2541 | 0 | 27.5 | 0.975 | 0 | 11.1375 | 0.3949 | 0 | 6.9875 | 0.2477 |
| 9 | Ballast clips, Foot 2 | 4 | 0.1013 | 0.405 | 0.2541 | -23.8157 | -13.75 | 0.975 | -9.6454 | -5.5687 | 0.3949 | -6.0514 | -3.4938 | 0.2477 |
| 9 | Ballast clips, Foot 3 | 4 | 0.1013 | 0.405 | 0.2541 | 23.8157 | -13.75 | 0.975 | 9.6454 | -5.5687 | 0.3949 | 6.0514 | -3.4938 | 0.2477 |
| 10 | Battery cross bar, Foot 2 end | 1 | 0.77 | 0.77 | 0.4831 | -8.5 | -14.25 | 5.5175 | -6.545 | -10.9725 | 4.2485 | -4.1062 | -6.884 | 2.6654 |
| 10 | Battery cross bar, Foot 3 end | 1 | 0.77 | 0.77 | 0.4831 | 4.5 | -14.25 | 5.5175 | 3.465 | -10.9725 | 4.2485 | 2.1739 | -6.884 | 2.6654 |
| 11 | CTD bracket 1 | 1 | 0.3565 | 0.3565 | 0.2236 | 2.1392 | 12.2047 | 18 | 0.7625 | 4.3505 | 6.4162 | 0.4784 | 2.7294 | 4.0255 |
| 11 | CTD bracket 2 | 1 | 0.3565 | 0.3565 | 0.2236 | 8.8892 | 0.5134 | 18 | 3.1686 | 0.183 | 6.4162 | 1.988 | 0.1148 | 4.0255 |
| 12 | Beacon bracket | 1 | 0.8078 | 0.8078 | 0.5068 | -9.8343 | 7.9872 | 6.75 | -7.9443 | 6.4522 | 5.4527 | -4.9841 | 4.048 | 3.421 |
| 13 | Anode pad, Foot 1 - Foot 3 side | 1 | 0.88 | 0.88 | 0.5521 | 6.1566 | 12.7921 | 5.345 | 5.4178 | 11.2571 | 4.7036 | 3.3991 | 7.0625 | 2.951 |
| 13 | Anode pad, Foot 1 - Foot 2 side | 1 | 0.88 | 0.88 | 0.5521 | -5.1566 | 14.5242 | 5.345 | -4.5378 | 12.7813 | 4.7036 | -2.847 | 8.0188 | 2.951 |
| 14 | Lash lugs, Foot 1 - Foot 2 side | 3 | 0.0983 | 0.295 | 0.1851 | -6.0622 | 3.5 | 18.795 | -1.7883 | 1.0325 | 5.5445 | -1.122 | 0.6478 | 3.4786 |
| 14 | Lash lugs, Foot 2 - Foot 3 side | 2 | 0.0983 | 0.1967 | 0.1234 | 0 | -7 | 18.795 | 0 | -1.3767 | 3.6963 | 0 | -0.8637 | 2.319 |
| 15 | Weld metal | 1 | 1 | 1 | 0.6274 | 0 | 0 | 8 | 0 | 0 | 8 | 0 | 0 | 5.0191 |
| 16 | ADCP | 1 | 29 | 29 | 12.9 | 0 | 0 | 19.75 | 0 | 0 | 572.75 | 0 | 0 | 254.775 |
| 17 | CTD | 1 | 24.5 | 24.5 | 10.8 | 7.6758 | 10.2051 | 18 | 188.057 | 250.026 | 441 | 82.8986 | 110.215 | 194.4 |
| 18 | Battery | 1 | 55 | 55 | 22.6 | -2 | -14.25 | 9.755 | -110 | -783.75 | 536.525 | -45.2 | -322.05 | 220.463 |
| 19 | Beacon | 1 | 4.5 | 4.5 | 2.5 | -11.4581 | 8.9247 | 10.5 | -51.5614 | 40.1613 | 47.25 | -28.6452 | 22.3118 | 26.25 |
| 20 | Cable (ASSUMED middle of its run) | 1 | 1.2 | 1.2 | 0.5 | 8 | -9 | 8 | 9.6 | -10.8 | 9.6 | 4 | -4.5 | 4 |
| 21 | ADCP seat ring | 1 | 0.1929 | 0.1929 | 0.0845 | 0 | 0 | 21.4375 | 0 | 0 | 4.1361 | 0 | 0 | 1.8125 |
| 22 | ADCP split clamp | 1 | 2.2533 | 2.2533 | -0.1317 | 0 | 0 | 20.625 | 0 | 0 | 46.4736 | 0 | 0 | -2.7159 |
| 23 | Battery saddle -X | 1 | 0.3835 | 0.3835 | -0.0224 | -8.5 | -14.25 | 6.455 | -3.2597 | -5.4647 | 2.4754 | 0.1905 | 0.3194 | -0.1447 |
| 23 | Battery saddle +X | 1 | 0.3835 | 0.3835 | -0.0224 | 4.5 | -14.25 | 6.455 | 1.7257 | -5.4647 | 2.4754 | -0.1009 | 0.3194 | -0.1447 |
| 24 | Battery strap -X | 1 | 1.595 | 1.595 | 1.3942 | -8.5 | -14.25 | 10.255 | -13.5575 | -22.7288 | 16.3567 | -11.8504 | -19.8668 | 14.2971 |
| 24 | Battery strap +X | 1 | 1.595 | 1.595 | 1.3942 | 4.5 | -14.25 | 10.255 | 7.1775 | -22.7288 | 16.3567 | 6.2737 | -19.8668 | 14.2971 |
| 25 | CTD saddle 1 | 1 | 0.568 | 0.568 | -0.0332 | 3.4339 | 12.9522 | 18 | 1.9504 | 7.3566 | 10.2236 | -0.114 | -0.4299 | -0.5975 |
| 25 | CTD saddle 2 | 1 | 0.568 | 0.568 | -0.0332 | 10.1839 | 1.2609 | 18 | 5.7843 | 0.7162 | 10.2236 | -0.338 | -0.0419 | -0.5975 |
| 26 | CTD strap 1 | 1 | 1.2325 | 1.2325 | 1.0773 | 5.166 | 13.9522 | 18 | 6.3671 | 17.1961 | 22.185 | 5.5654 | 15.0308 | 19.3915 |
| 26 | CTD strap 2 | 1 | 1.2325 | 1.2325 | 1.0773 | 11.916 | 2.2609 | 18 | 14.6865 | 2.7866 | 22.185 | 12.8372 | 2.4357 | 19.3915 |
| 27 | Beacon saddles | 2 | 0.171 | 0.342 | -0.02 | -10.4189 | 8.3247 | 7.4 | -3.5636 | 2.8473 | 2.531 | 0.2083 | -0.1664 | -0.1479 |
| 28 | Beacon straps | 2 | 0.7612 | 1.5225 | 1.3308 | -11.2849 | 8.8247 | 7.4 | -17.1812 | 13.4357 | 11.2665 | -15.0178 | 11.7439 | 9.8478 |
| 29 | Liner, battery straps | 0.5246 | 0.5269 | 0.2764 | -0.0162 | -2 | -14.25 | 10.755 | -0.5528 | -3.9385 | 2.9726 | 0.0323 | 0.2302 | -0.1737 |
| 29 | Liner, CTD straps | 0.2951 | 0.5269 | 0.1555 | -0.0091 | 9.4936 | 8.6566 | 18 | 1.476 | 1.3458 | 2.7984 | -0.0863 | -0.0787 | -0.1635 |
| 29 | Liner, beacon straps | 0.1803 | 0.5269 | 0.095 | -0.0056 | -11.4581 | 8.9247 | 7.4 | -1.0886 | 0.8479 | 0.7031 | 0.0636 | -0.0496 | -0.0411 |
| 30 | Pads under bricks | 12 | 0.01 | 0.12 | 0.0226 | 0 | 0 | 1.4375 | 0 | 0 | 0.1725 | 0 | 0 | 0.0325 |
| 31 | Lift eye isolators | 3 | 0.0278 | 0.0835 | 0.0366 | 0 | 0 | 22.6545 | 0 | 0 | 1.8928 | 0 | 0 | 0.8294 |
| 32 | Foot 1, two-brick stack | 2 | 26 | 52 | 47.3687 | -3.5 | 27.5 | 3.4375 | -182 | 1430 | 178.75 | -165.79 | 1302.64 | 162.83 |
| 33 | Foot 1, rods for the stack | 2 | 0.1517 | 0.3035 | 0.2653 | -3.5 | 27.5 | 3.4375 | -1.0622 | 8.3455 | 1.0432 | -0.9284 | 7.2946 | 0.9118 |
| 32 | Foot 1, single brick | 1 | 26 | 26 | 23.6843 | 3.5 | 27.5 | 2.4375 | 91 | 715 | 63.375 | 82.8952 | 651.319 | 57.7306 |

… (28 more rows in the original file)

**Sheet: Inputs**

| Inputs, geometry and assumptions |   |   |   |   |
|---|---|---|---|---|
| Blue on yellow = typed input. Black = formula. Change an input here and everything else follows. |   |   |   |   |
| Name | Value | Unit | What it is | Source, or the assumption made |
| Densities and constants |   |   |   |   |
| gamma\_w | 63.1 | lb/ft3 | Water at CB-7 | DB-2604 section 5 |
| rho\_AL | 0.098 | lb/in3 | 6061 aluminum | DB-2604 section 5 |
| rho\_SS | 0.29 | lb/in3 | 316 stainless | DB-2604 section 5 |
| rho\_PB | 0.41 | lb/in3 | Coated lead brick | DB-2604 section 5 |
| rho\_ZN | 0.258 | lb/in3 | Zinc | DB-2604 section 5 |
| rho\_PE | 0.0345 | lb/in3 | HDPE | DB-2604 section 5 |
| rho\_G10 | 0.065 | lb/in3 | G-10 sheet | ASSUMED: typical value, not in DB-2604. Total G-10 on the frame is under 0.3 lb |
| rho\_NEO | 0.045 | lb/in3 | Neoprene strip | ASSUMED: typical value. Total is under 0.2 lb |
| rho\_HM | 0.035 | lb/in3 | HMPE rope | ASSUMED: typical value (floats, so water weight is slightly negative) |
| rho\_PET | 0.05 | lb/in3 | Polyester cord | ASSUMED: typical value |
| g\_acc | 32.174 | ft/s2 | Gravity, to turn lb/ft3 into slug/ft3 | Standard |
| COS30 | 0.866 |   | cos 30 deg, used throughout for three-fold symmetry |   |
| Frame geometry chosen |   |   |   |   |
| R\_foot | 26 | in | Plan radius, frame center to foot center | Design choice. Smaller cuts drag; larger helps tipping. 26 leaves the outside at 34.0 in., within the 42 in. that the 6 ft radius allows |
| r\_plate | 8 | in | Foot radius (16 in. dia.) | Design choice, set by bearing pressure (Case E) |
| t\_plate | 0.25 | in | Foot thickness | AL-250 |
| d\_hole | 1 | in | Suction-relief hole diameter | Leilani point 2 |
| n\_hole | 4 | ea | Holes in each foot | Leilani point 2 |
| R\_node | 14 | in | Plan radius, leg centerline to upper rail centerline crossing | Design choice. Clears the ADCP clamp inside and the battery lift-out path outside |
| z\_low | 4.5 | in | Height of lower rail centerline | Design choice. Keeps the rails off the mud |
| od\_leg | 1.9 | in | Leg pipe OD, 1-1/2 sch 40 | Stock list AP-150 |
| od\_rail | 1.66 | in | Upper rails and battery-side lower rail OD, 1-1/4 sch 40 | Stock list AP-125 |
| od\_side | 1.315 | in | Lower side rails OD, 1 in. sch 40 | Stock list AP-100. Smaller pipe where the load is light, to cut drag |
| L\_top | 1 | in | Leg runs past the upper rail crossing by | Design choice, room for the lift eye weld |
| L\_hole | 2.75 | in | Lift eye hole past the upper rail crossing, along the leg | Design choice |
| e\_edge | 0.875 | in | Lift eye: hole center to rounded tip | Design choice. ASSUMED 1-7/16 in. inside length on the 3/8 shackle, so thimble and eye both fit; check on the shackle |
| Instrument positions chosen |   |   |   |   |
| z\_face | 24.5 | in | ADCP transducer face height | DB 2.2 allows 24 to 30. Kept low for Case D; 24.5 still clears 24 with the 1/4 in. tolerance used up |
| n\_ctd | 11.75 | in | CTD axis, distance out from frame center | Design choice. CTD runs parallel to the Foot 1 - Foot 3 side |
| s\_int | 20 | in | CTD intake, along that side from its middle, toward Foot 1 | Design choice, 4 in. from structure (DB 2.4) |
| z\_ctd | 18 | in | CTD axis and intake height | DB 2.4 |
| s\_c1 | 9.5 | in | CTD clamp 1, along the side | 10.5 from the intake. IP-057 zone is 8 to 12 |
| s\_c2 | -4 | in | CTD clamp 2, along the side | 24.0 from the intake. IP-057 zone is 20 to 26 |
| n\_bat | 14.25 | in | Battery axis, distance out from frame center | Design choice. Gives a straight lift past the legs and upper rail |
| x\_bat | -2 | in | Battery middle, along the Foot 2 - Foot 3 side | Shifted toward Foot 2 so the connector end has its 5 in. clear of Leg 3 |
| s\_bs | 6.5 | in | Battery saddles, each side of the middle | 6.5 from each end. IP-063 zone is 5 to 8 |
| t\_bsad | 0.75 | in | HDPE under the battery | Design choice |
| s\_bea | 2 | in | Beacon, along the Foot 1 - Foot 2 side from its middle, toward Foot 1 | Design choice, helps the CG |
| z\_bea | 5 | in | Underside of beacon | DB 2.7 asks for 4 or more |
| s\_anA | 8 | in | Anode on the Foot 1 - Foot 3 side, from its middle | Design choice |
| s\_anB | 10 | in | Anode on the Foot 1 - Foot 2 side, from its middle | Design choice, clear of the beacon |
| b\_rad | 1.5 | in | Bricks: middle of brick outboard of foot center | Design choice |
| b\_tan | 3.5 | in | Bricks: middle of brick either side of the leg | Design choice |
| h\_clip | 1.125 | in | Ballast clip height (angle leg cut down from 1-1/2) | Leaves 7/8 in. under the flange for a washer and locknut |
| t\_pad | 0.0625 | in | Neoprene pad under bricks | PN-062 |
| Instrument data |   |   |   |   |
| w\_adcp | 29 | lb | ADCP weight in air | IP-041 |
| ww\_adcp | 12.9 | lb | ADCP weight in water | IP-041 |
| w\_ctd | 24.5 | lb | CTD weight in air | IP-057 |
| ww\_ctd | 10.8 | lb | CTD weight in water | IP-057 |
| w\_bat | 55 | lb | Battery weight in air, with cells | IP-063 |
| ww\_bat | 22.6 | lb | Battery weight in water | IP-063 |
| w\_bea | 4.5 | lb | Beacon weight in air | IP-070 |
| ww\_bea | 2.5 | lb | Beacon weight in water | IP-070 |
| w\_cab | 1.2 | lb | ADCP cable weight in air | IP-041 |
| ww\_cab | 0.5 | lb | ADCP cable weight in water | IP-041 |

… (53 more rows in the original file)

**Sheet: Clearances**

| Position, clearance and davit checks |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| All measured from the geometry on Inputs. |   |   |   |   |   |   |
| Check | Value | Limit |   | Margin | Result | Note / source |
| ADCP (DB 2.2, 2.3, 2.5; IP-041) |   |   |   |   |   |   |
| Transducer face height, at the low end of tolerance | 24.25 | 24 | or more | 0.25 | Meets | DB 2.2. Nominal less 1/4 in. |
| Transducer face height, nominal | 24.5 | 30 | or less | 5.5 | Meets | DB 2.2 |
| Highest metal, rope or shackle below the face: lift eye tip | 0.9705 | 0 | or more | 0.9705 | Meets | DB 2.3. The 35 deg cone starts at the rim and only goes up, so anything below the face is outside it |
| Open space inside the cone even if a shackle stands up on its eye: cone height over the eye less shackle top | 11.3956 | 0 | or more | 11.3956 | Meets | Shackle taken as 2 in. above the hole, ASSUMED |
| Stowed bridle below the face (lash lug holes) | 6.205 | 0 | or more | 6.205 | Meets | DB 2.3, Leilani 1 |
| Split clamp, bottom edge above the bottom of the housing | 5.125 | 1.5 | or more | 3.625 | Meets | IP-041: stay off the end cap |
| Clear below the bottom cap (down to the mud, nothing in between) | 15 | 6 | or more | 9 | Meets | IP-041 |
| Compass to nearest surface of battery housing | 14.2506 | 12 | or more | 2.2506 | Meets | DB 2.5. Shortest line from compass to the housing axis, less its radius |
| CTD (DB 2.4; IP-057) |   |   |   |   |   |   |
| Intake height, low end of tolerance | 17.75 | 17 | or more | 0.75 | Meets | DB 2.4: 18 +/- 1 |
| Intake height, high end of tolerance | 18.25 | 19 | or less | 0.75 | Meets | DB 2.4 |
| Intake X | 0.1758 |   |   |   |   |   |
| Intake Y | 23.1955 |   |   |   |   |   |
| Distance along Leg 1 to the point nearest the intake | 16.6701 |   |   |   |   |   |
| Intake to Leg 1, surface | 5.7633 |   |   |   |   |   |
| Intake to near edge of CTD clamp 1 | 9.5 |   |   |   |   |   |
| Intake to lift eye 1 and shackle | 9.5856 |   |   |   |   | 2 in. allowed for the shackle, ASSUMED |
| Intake to bricks and rods at Foot 1 | 11.8625 |   |   |   |   | Vertical only, rod tops |
| Intake to upper rail end | 8.6492 |   |   |   |   |   |
| Intake to nearest structure, other than its own guard | 5.7633 | 4 | or more | 1.7633 | Meets | DB 2.4. Leg 1 is nearest |
| Clamp 1, near edge from the intake | 9.5 | 8 | or more | 1.5 | Meets | IP-057 zone 8 to 12 |
| Clamp 1, far edge | 11.5 | 12 | or less | 0.5 | Meets | IP-057 |
| Clamp 2, near edge from the intake | 23 | 20 | or more | 3 | Meets | IP-057 zone 20 to 26 |
| Clamp 2, far edge | 25 | 26 | or less | 1 | Meets | IP-057 |
| CTD body to Leg 1, surface to surface | 0.9424 | 0.5 | or more | 0.4424 | Meets | ASSUMED 1/2 in. working clearance. End view distance between the two axes |
| Battery (DB 2.5; IP-063) |   |   |   |   |   |   |
| Saddle, near edge from the end cap | 5.5 | 5 | or more | 0.5 | Meets | IP-063 zone 5 to 8 |
| Saddle, far edge from the end cap | 7.5 | 8 | or less | 0.5 | Meets | IP-063 |
| Straight lift-out: battery end to leg, in plan | 1.033 | 0.5 | or more | 0.533 | Meets | Leilani 4. ASSUMED 1/2 in. minimum to lift by hand |
| Straight lift-out: battery to upper rail, in plan | 3.12 | 0.5 | or more | 2.62 | Meets | Leilani 4 |
| End of the 5 in. connector space: distance along Leg 3 nearest to it | 10.7331 |   |   |   |   |   |
| That point on Leg 3 in X (beyond the space if larger than its end) | 17.7423 |   |   |   |   |   |
| 5 in. space beyond the connector cap, full housing diameter, to Leg 3 | 0.1289 | 0 | or more | 0.1289 | Meets | IP-063. Nearest approach is past the end of the space, so the end governs |
| Cable run: cap, down 5 in., to the lower rail, along it, up to the connector (in) | 33.8927 |   |   |   |   | ASSUMED route |
| Cable needed against cable supplied | 33.8927 | 60 | or less | 26.1073 | Meets | IP-041. The slack is coiled and lashed to the lower rail |
| Beacon (DB 2.6; IP-070) |   |   |   |   |   |   |
| Top strap and bracket, below the upper 3 in. of the beacon | 3.25 | 3 | or more | 0.25 | Meets | DB 2.6. Bracket top is at 9.75 |
| Upper 3 in. of beacon to nearest frame pipe (upper rail) | 6.4635 | 3 | or more | 3.4635 | Meets | DB 2.6 |
| Plan outline and height (DB 2.7) |   |   |   |   |   |   |
| Straight edge of the outline, distance out from center | 21 |   |   |   |   |   |
| ADCP | 16.5 | 0 | or more | 16.5 | Meets | Inside the line around the feet |
| CTD, broadside edge | 7.25 | 0 | or more | 7.25 | Meets |   |
| CTD, intake end toward Foot 1 - Foot 2 edge | 7.8224 | 0 | or more | 7.8224 | Meets |   |
| CTD, far end toward Foot 2 - Foot 3 edge | 17.2147 | 0 | or more | 17.2147 | Meets |   |
| CTD, furthest reach toward Foot 1 stays inboard of the foot center | 1.8045 | 0 | or more | 1.8045 | Meets | So the straight edges govern, not the foot curve |
| Battery, broadside edge | 3.45 | 0 | or more | 3.45 | Meets |   |
| Battery, ends toward the other two edges | 13.4846 | 0 | or more | 13.4846 | Meets |   |
| Beacon | 5.3646 | 0 | or more | 5.3646 | Meets |   |
| Lowest instrument surface (beacon) | 5 | 4 | or more | 1 | Meets | DB 2.7 |
| Davit and rail gate (VO-12 Rev C) |   |   |   |   |   |   |
| Greatest horizontal distance, hook to load | 34.7115 |   |   |   |   | Outside of a foot, plus the CG offset |
| Working radius needed (ft) | 5.3926 |   |   |   |   | Rule 1 and 2: 18 in. inboard + 12 in. clear + load |
| Radius to use in the table (ft) | 6 |   |   |   |   | Rule 3: next longer radius |
| Rated load there (lb) | 500 |   |   |   |   | VO-12 table |
| Highest hook there (in) | 118 |   |   |   |   | VO-12 table |
| Width through the gate, frame turned square to one side | 55 | 66 | or less | 11 | Meets | Rule 5: 72 in. less 3 in. each side |

… (6 more rows in the original file)

**Sheet: Drag**

| Projected area at every heading |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every member and instrument, no shielding. Cylinder: L D sqrt(1-c^2) + (pi/4) D^2 c, with c = cos(elev) \|cos(heading - azimuth)\|. Box: H (W \|cos\| + L \|sin\|). Heading measured from +X; 180 to 355 repeats 0 to 175. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   | Projected area (in2) with the current from each heading (deg) |   |   |   |   |   |   |   |
| Member or instrument | Qty | Length L (in) | Width or dia. (in) | Height H (in) | Azimuth (deg) | Elev. (deg) | Centroid Z (in) | 0 | 5 | 10 | 15 | 20 | 25 | 30 | 35 |
| ADCP head | 1 | 3 | 9 |   | 0 | 90 | 23 | 27 | 27 | 27 | 27 | 27 | 27 | 27 | 27 |
| ADCP body | 1 | 6.5 | 7 |   | 0 | 90 | 18.25 | 45.5 | 45.5 | 45.5 | 45.5 | 45.5 | 45.5 | 45.5 | 45.5 |
| CTD | 1 | 30 | 4 |   | 120 | 0 | 18 | 110.206 | 114.068 | 117.061 | 119.163 | 120.359 | 120.639 | 120 | 120.639 |
| Battery | 1 | 26 | 6.6 |   | 0 | 0 | 9.755 | 34.2119 | 49.0377 | 63.4902 | 77.4595 | 90.8394 | 103.528 | 115.428 | 126.451 |
| Beacon | 1 | 11 | 2.5 |   | 0 | 90 | 10.5 | 27.5 | 27.5 | 27.5 | 27.5 | 27.5 | 27.5 | 27.5 | 27.5 |
| Cable (full broadside) | 1 | 60 | 0.4 |   |   |   | 8 | 24 | 24 | 24 | 24 | 24 | 24 | 24 | 24 |
| Leg 1 | 1 | 24.3624 | 1.9 |   | 90 | 59.093 | 10.7015 | 46.2886 | 46.3691 | 46.357 | 46.2546 | 46.0668 | 45.8003 | 45.4641 | 45.0694 |
| Leg 2 | 1 | 24.3624 | 1.9 |   | 210 | 59.093 | 10.7015 | 42.718 | 42.287 | 41.9082 | 41.5963 | 41.3639 | 41.2205 | 41.172 | 41.2205 |
| Leg 3 | 1 | 24.3624 | 1.9 |   | 330 | 59.093 | 10.7015 | 42.718 | 43.1848 | 43.6703 | 44.1573 | 44.629 | 45.0694 | 45.4641 | 45.8003 |
| Lower rail 2-3 | 1 | 38.4326 | 1.66 |   | 0 | 0 | 4.5 | 2.1642 | 7.7164 | 13.2098 | 18.6027 | 23.854 | 28.9237 | 33.7733 | 38.3659 |
| Lower rail 1-3 | 1 | 38.4326 | 1.315 |   | 120 | 0 | 4.5 | 44.447 | 46.3777 | 47.9555 | 49.1683 | 50.0069 | 50.4649 | 50.5388 | 50.4649 |
| Lower rail 1-2 | 1 | 38.4326 | 1.315 |   | 60 | 0 | 4.5 | 44.447 | 42.178 | 39.588 | 36.6967 | 33.5261 | 30.1004 | 26.4456 | 22.5895 |
| Upper rail 2-3 | 1 | 22.0548 | 1.66 |   | 0 | 0 | 20.295 | 2.1642 | 5.3469 | 8.4888 | 11.5661 | 14.5554 | 17.4339 | 20.1798 | 22.772 |
| Upper rail 1-3 | 1 | 22.0548 | 1.66 |   | 120 | 0 | 20.295 | 32.7881 | 34.0954 | 35.1432 | 35.9236 | 36.4305 | 36.6602 | 36.6109 | 36.6602 |
| Upper rail 1-2 | 1 | 22.0548 | 1.66 |   | 60 | 0 | 20.295 | 32.7881 | 31.2313 | 29.4368 | 27.4182 | 25.191 | 22.772 | 20.1798 | 17.4339 |
| Feet (edge) | 3 | 16 | 0.25 |   |   |   | 0.125 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 |
| ADCP ring plate (edge) | 1 | 15 | 0.25 |   |   |   | 21.25 | 3.75 | 3.75 | 3.75 | 3.75 | 3.75 | 3.75 | 3.75 | 3.75 |
| ADCP split clamp | 1 | 11.5 | 1 |   |   |   | 20.625 | 11.5 | 11.5 | 11.5 | 11.5 | 11.5 | 11.5 | 11.5 | 11.5 |
| Lift eye 1 | 1 | 3 | 0.375 | 2.6 | 90 |   | 22.095 | 7.8 | 7.8553 | 7.8508 | 7.7866 | 7.6631 | 7.4813 | 7.2425 | 6.9486 |
| Tag-line lug 1 | 1 | 2 | 0.375 | 2.5 | 90 |   | 1.5 | 5 | 5.0627 | 5.0868 | 5.0723 | 5.0191 | 4.9277 | 4.7989 | 4.6335 |
| Ballast clips, Foot 1 | 4 | 1.5 | 1.5 | 1.125 | 90 |   | 0.8125 | 6.75 | 7.3126 | 7.8196 | 8.267 | 8.6516 | 8.9703 | 9.2207 | 9.4009 |
| Bricks, Foot 1, stack | 1 | 8 | 4 | 4 | 90 |   | 3.4375 | 32 | 33.2727 | 34.2922 | 35.0507 | 35.5425 | 35.7637 | 35.7128 | 35.3901 |
| Brick, Foot 1, single | 1 | 8 | 4 | 2 | 90 |   | 2.4375 | 16 | 16.6364 | 17.1461 | 17.5254 | 17.7712 | 17.8819 | 17.8564 | 17.695 |
| Lift eye 2 | 1 | 3 | 0.375 | 2.6 | 210 |   | 22.095 | 4.7444 | 4.1801 | 3.584 | 2.9606 | 2.3146 | 1.6511 | 0.975 | 1.6511 |
| Tag-line lug 2 | 1 | 2 | 0.375 | 2.5 | 210 |   | 1.5 | 3.3119 | 2.9628 | 2.5911 | 2.1997 | 1.7915 | 1.3697 | 0.9375 | 1.3697 |
| Ballast clips, Foot 2 | 4 | 1.5 | 1.5 | 1.125 | 210 |   | 0.8125 | 9.2207 | 8.9703 | 8.6516 | 8.267 | 7.8196 | 7.3126 | 6.75 | 7.3126 |
| Bricks, Foot 2, stack | 1 | 8 | 4 | 4 | 210 |   | 3.4375 | 29.8564 | 28.0247 | 25.9797 | 23.737 | 21.3137 | 18.7281 | 16 | 18.7281 |
| Brick, Foot 2, single | 1 | 8 | 4 | 2 | 210 |   | 2.4375 | 14.9282 | 14.0124 | 12.9899 | 11.8685 | 10.6568 | 9.364 | 8 | 9.364 |
| Lift eye 3 | 1 | 3 | 0.375 | 2.6 | 330 |   | 22.095 | 4.7444 | 5.2726 | 5.7606 | 6.2049 | 6.6019 | 6.9486 | 7.2425 | 7.4813 |
| Tag-line lug 3 | 1 | 2 | 0.375 | 2.5 | 330 |   | 1.5 | 3.3119 | 3.6358 | 3.9321 | 4.1984 | 4.4328 | 4.6335 | 4.7989 | 4.9277 |
| Ballast clips, Foot 3 | 4 | 1.5 | 1.5 | 1.125 | 330 |   | 0.8125 | 9.2207 | 9.4009 | 9.5096 | 9.5459 | 9.5096 | 9.4009 | 9.2207 | 8.9703 |
| Bricks, Foot 3, stack | 1 | 8 | 4 | 4 | 330 |   | 3.4375 | 29.8564 | 31.4609 | 32.8259 | 33.9411 | 34.798 | 35.3901 | 35.7128 | 35.7637 |
| Brick, Foot 3, single | 1 | 8 | 4 | 2 | 330 |   | 2.4375 | 14.9282 | 15.7304 | 16.413 | 16.9706 | 17.399 | 17.695 | 17.8564 | 17.8819 |
| Battery cross bars | 2 | 10.5 | 2 | 0.375 | 90 |   | 5.515 | 7.875 | 7.9758 | 8.0158 | 7.9949 | 7.9131 | 7.7711 | 7.57 | 7.3112 |
| Battery saddles | 2 | 5 | 2 | 1.75 | 90 |   | 6.605 | 17.5 | 18.0435 | 18.4497 | 18.7154 | 18.8388 | 18.8187 | 18.6554 | 18.3502 |
| CTD brackets | 2 | 2 | 0.25 | 7.25 | 120 |   | 18 | 26.9272 | 27.8149 | 28.4909 | 28.9501 | 29.1889 | 29.2056 | 29 | 29.2056 |
| CTD saddles | 2 | 2.67 | 2 | 4 | 30 |   | 18 | 24.5364 | 23.5281 | 22.3406 | 20.9832 | 19.466 | 17.8008 | 16 | 17.8008 |
| Beacon bracket | 1 | 5.5 | 0.25 | 6 | 60 |   | 6.75 | 29.3288 | 27.8924 | 26.2436 | 24.3952 | 22.3611 | 20.1568 | 17.799 | 15.3059 |
| Beacon saddles | 2 | 3 | 1.125 | 2 | 60 |   | 7.4 | 12.6423 | 12.4109 | 12.0851 | 11.6673 | 11.1607 | 10.5691 | 9.8971 | 9.1498 |
| Anode pad 1-3 | 1 | 8 | 3 | 0.375 | 30 |   | 5.3475 | 2.4743 | 2.2875 | 2.0832 | 1.8631 | 1.6289 | 1.3822 | 1.125 | 1.3822 |
| Anode 1-3 | 1 | 6 | 3 | 0.5 | 30 |   | 5.7875 | 2.799 | 2.6273 | 2.4356 | 2.2253 | 1.9982 | 1.7558 | 1.5 | 1.7558 |
| Anode pad 1-2 | 1 | 8 | 3 | 0.375 | 150 |   | 5.3475 | 2.4743 | 2.6423 | 2.7902 | 2.9168 | 3.0213 | 3.1027 | 3.1606 | 3.1944 |
| Anode 1-2 | 1 | 6 | 3 | 0.5 | 150 |   | 5.7875 | 2.799 | 2.9495 | 3.0774 | 3.182 | 3.2623 | 3.3178 | 3.3481 | 3.3529 |
| Lash lugs | 5 | 2 | 1.5 |   |   |   | 18.795 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 |
| Bridle rope, stowed on side 1-2 | 1 | 154 | 0.375 |   | 60 | 0 | 19.295 | 50.0682 | 47.3694 | 44.3101 | 40.9135 | 37.2056 | 33.2145 | 28.9706 | 24.5063 |
| Bridle rope, stowed on side 2-3 | 1 | 26 | 0.375 |   | 0 | 0 | 19.295 | 0.1104 | 0.9598 | 1.8018 | 2.6302 | 3.4385 | 4.2206 | 4.9706 | 5.6828 |
| Shackles and link, stowed | 1 | 6 | 2 |   |   |   | 19.795 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 |
| Straps and fasteners (allowance) | 1 | 25 | 1 |   |   |   | 9 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 |
| Total area (in2) |   |   |   |   |   |   |   | 1009.4 | 1035.43 | 1056.12 | 1071.29 | 1080.84 | 1084.7 | 1082.83 | 1095.23 |
| Total area (ft2) |   |   |   |   |   |   |   | 7.0097 | 7.1905 | 7.3341 | 7.4395 | 7.5058 | 7.5326 | 7.5196 | 7.6058 |
| Centroid height (in) |   |   |   |   |   |   |   | 11.648 | 11.6051 | 11.5678 | 11.5355 | 11.5078 | 11.4842 | 11.4647 | 11.4142 |
| Drag (lb) |   |   |   |   |   |   |   | 64.4416 | 66.1036 | 67.424 | 68.3927 | 69.0025 | 69.2486 | 69.1294 | 69.9213 |
| Drag moment at mudline (lb-in) |   |   |   |   |   |   |   | 750.616 | 767.137 | 779.944 | 788.943 | 794.063 | 795.269 | 792.549 | 798.097 |
| Largest area (ft2) |   | 7.6678 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| at heading (deg) |   | 75 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Centroid height there (in) |   | 11.1604 |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (3 more rows and more columns in the original file)

**Sheet: Cases A-E**

| Load cases A to E |   |   |   |
|---|---|---|---|
| Limits from DB-2604 section 4 and VO-12 Rev C. |   |   |   |
| Case A. Hoisting |   |   |   |
| Complete frame in air | 414.466 | lb | Parts |
| Bridle | 4.75 | lb | Parts |
| Hook block | 12 | lb | VO-12 rule 4 |
| Mud and growth | 50 | lb | DB-2604 |
| Hoisted load | 481.216 | lb |   |
| Davit rating at this radius | 500 | lb | Clearances: 6 ft row |
| Margin | 18.7844 | lb | All of the growth and weighing error has to fit in this. Weigh the finished frame before it goes to the boat |
| Heaviest the bare frame may weigh on the shop scale (no bridle) | 433.25 | lb | Above this, stop and tell engineering: Case B cannot spare a brick |
| Case B. Sliding |   |   |   |
| Largest projected area, any heading | 7.6678 | ft2 | Drag |
| Heading of that area | 75 | deg | From +X |
| Drag at 2.5 ft/s with 25% growth | 70.4914 | lb | 0.5 x (63.1/32.174) x 1.2 x A x 2.5^2 x 1.25 |
| Submerged weight, bridle lashed on | 307.458 | lb | Parts |
| Holding force on mud | 107.61 | lb | Friction 0.35 |
| Factor against sliding | 1.5266 |   | Limit 1.5 or better |
| Submerged weight spare before the factor reaches 1.5 | 5.352 | lb |   |
| Case C. Tipping in current |   |   |   |
| CG to the Foot 1 - Foot 3 line, submerged | 13.2557 | in | Line joins foot centers |
| CG to the Foot 1 - Foot 2 line, submerged | 12.7063 | in |   |
| CG to the Foot 2 - Foot 3 line, submerged | 13.038 | in |   |
| Worst edge | 12.7063 | in |   |
| Righting moment | 3906.66 | lb-in |   |
| Largest drag moment, any heading | 799.699 | lb-in | Drag acting at the centroid of area, taken as square to the worst edge |
| Factor against tipping | 4.8852 |   | Limit 2.0 or better |
| Case D. Snagged line |   |   |   |
| Highest point of frame or instruments | 24.5 | in | ADCP face |
| Overturning moment | 1837.5 | lb-in | 75 lb, no current |
| Factor against tipping | 2.1261 |   | Limit 1.5 or better. Weight is submerged, same worst edge as Case C |
| Case E. Bearing |   |   |   |
| Load on Foot 1 | 102.785 | lb | From the submerged CG |
| Load on Foot 2 | 104.501 | lb |   |
| Load on Foot 3 | 100.171 | lb |   |
| Net area of one foot | 1.3744 | ft2 | 16 dia. less four 1 dia. holes |
| Pressure on the most heavily loaded foot | 76.0317 | lb/ft2 | Limit 85 or less |

**Sheet: Case F**

| Load case F: lift strength on any two eyes |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Each pair of eyes taken in turn. The frame tips until its CG hangs under the hook, so the pull on each eye has a sideways part; that is included. |   |   |   |   |   |   |   |
|   | Eyes 1 and 2 |   | Eyes 2 and 3 |   | Eyes 1 and 3 |   | Note |
| Load |   |   |   |   |   |   |   |
| Case A load less the hook block (lb) | 469.216 |   |   |   |   |   |   |
| Times 2.0 (lb) | 938.431 |   |   |   |   |   | Includes 50 lb mud and the bridle |
| Pull on each eye |   |   |   |   |   |   |   |
| Eye hole X (in) | 0 | -10.9011 | -10.9011 | 10.9011 | 0 | 10.9011 |   |
| Eye hole Y (in) | 12.5875 | -6.2937 | -6.2937 | -6.2937 | 12.5875 | -6.2937 |   |
| Midpoint X / Y | -5.4505 | 3.1469 | 0 | -6.2937 | 5.4505 | 3.1469 |   |
| Half the distance between the eyes | 10.9011 |   | 10.9011 |   | 10.9011 |   |   |
| Direction eye to eye, X / Y | -0.5 | -0.866 | 1 | 0 | 0.5 | -0.866 |   |
| CG to midpoint, along the eye line | -0.6786 |   | 0.1541 |   | -0.5245 |   |   |
| CG to eye line, square to it, X / Y | -5.6357 | 3.2538 | 0 | -5.5991 | 5.8669 | 3.3873 |   |
| CG to eye line, length | 16.9197 |   | 16.5914 |   | 17.0241 |   |   |
| Link above eye line | 59.0014 |   | 59.0014 |   | 59.0014 |   | 60 in. legs |
| Link X / Y, frame axes | -25.1032 | 14.4934 | 0 | -26.2049 | 25.7838 | 14.8863 |   |
| Link Z, frame axes | 77.1173 |   | 78.1947 |   | 76.7832 |   |   |
| CG to link, length | 75.9241 |   | 75.593 |   | 76.0273 |   |   |
| Up direction, X / Y | -0.3286 | 0.2 | 0.002 | -0.3375 | 0.3412 | 0.2049 | Along the line CG to link |
| Up direction, Z | 0.923 |   | 0.9413 |   | 0.9174 |   |   |
| Frame tips by (deg) | 22.6255 |   | 19.7231 |   | 23.4524 |   |   |
| Bridle leg direction, X | -0.4184 | -0.2367 | 0.1817 | -0.1817 | 0.4297 | 0.248 |   |
| Bridle leg direction, Y | 0.0318 | 0.3465 | -0.3319 | -0.3319 | 0.0383 | 0.353 |   |
| Bridle leg direction, Z | 0.9077 | 0.9077 | 0.9257 | 0.9257 | 0.9021 | 0.9021 |   |
| Cosine between the two legs | 0.934 |   | 0.934 |   | 0.934 |   |   |
| Load along each leg direction (lb) | 921.252 | 924.3 | 923.158 | 922.463 | 921.614 | 923.967 |   |
| Pull in each bridle leg (lb) | 454.054 | 500.222 | 482.421 | 471.891 | 459.328 | 494.963 | Two legs in balance with the load |
| Pull resolved at each eye |   |   |   |   |   |   |   |
| Along the leg (lb) | 346.218 | 381.421 | 381.025 | 372.708 | 346.5 | 373.382 | Tension in the eye and leg end |
| Across the leg, in the plane of the eye (lb) | 224.074 | 246.858 | 232.927 | 227.843 | 227.944 | 245.628 |   |
| Sideways, out of the plane of the eye (lb) | 189.97 | 209.286 | 182.468 | 178.486 | 197.387 | 212.701 | From the two-eye tip and spread |
| Lift eye, 3/8 x 3 plate (allowable = yield / 2.0) |   |   |   |   |   |   |   |
| Allowable stress (psi) | 7500 |   |   |   |   |   |   |
| Net section at the hole, 1-3/4 wide less 3/4 (psi) | 1210.81 | 1333.92 | 1286.46 | 1258.38 | 1224.87 | 1319.9 | Whole pull taken as tension |
| Tear-out past the hole, two planes (psi, shear) | 1210.81 | 1333.92 | 1286.46 | 1258.38 | 1224.87 | 1319.9 | Compare with 0.577 x allowable |
| Bearing on the G-10 bushing seat (psi) | 1614.41 | 1778.57 | 1715.27 | 1677.83 | 1633.17 | 1759.87 |   |
| Plate where it leaves the leg: tension + both bendings (psi) | 5733.02 | 6315.95 | 5604.78 | 5482.45 | 5929.9 | 6389.95 | Sections 3 x 3/8; arm from hole to leg end |
| Eye-to-leg weld: four 3/16 fillets, 1-3/4 long |   |   |   |   |   |   |   |
| Weld length each (in) | 1.75 |   |   |   |   |   |   |
| Throat (in) | 0.1326 |   |   |   |   |   |   |
| Polar constant of the four lines, in plane (in3) | 8.104 |   |   |   |   |   |   |
| In-plane shear from direct pull and moment (lb/in) | 152.658 | 168.18 | 161.244 | 157.725 | 154.612 | 166.607 | Added without regard to direction, safe side |
| Sideways load and moment (lb/in) | 271.386 | 298.981 | 260.669 | 254.979 | 281.981 | 303.858 |   |
| Shear on the throat (psi) | 2348.9 | 2587.73 | 2312.19 | 2261.72 | 2425.93 | 2614.14 | Limit 5,000 or less |
| Leg (the member the eyes are welded to), 1-1/2 sch 40 |   |   |   |   |   |   |   |
| At the upper rail crossing, whole pull in the leg alone (psi) | 2909.88 | 3205.75 | 2971.34 | 2906.48 | 2975.68 | 3206.54 | Area 0.799 in2, section modulus 0.3262 in3 |
| Below that, worst of the three legs, whole frame acting (psi) | 6834.24 |   | 6850.36 |   | 7030.98 |   | From F frame: tension, bending and torsion combined. Worst is the leg left hanging by the third eye |
| Upper and lower rails, worst (psi) | 6614.91 |   | 6616.07 |   | 6877.15 |   | Not asked for by DB-2604; checked because the rails carry the third corner |
| Upper rail to leg weld, 1/4 fillet all round, throat (psi) | 4078.26 |   | 4076.34 |   | 4237.43 |   | Not asked for; the reason these welds are 1/4 and not 3/16 |
| Result |   |   |   |   |   |   |   |
| Lift eye: factor on yield | 2.3474 | 2 | or more | Meets |   |   | Governed by bending where the plate leaves the leg |
| Eye weld: shear on throat (psi) | 2614.14 | 5000 | or less | Meets |   |   |   |
| Leg: factor on yield | 2.1334 | 2 | or more | Meets |   |   | Worst place on any leg |
| Rails: factor on yield | 2.1811 | 2 | or more | Meets |   |   | Extra check, same limit applied |
| Upper rail weld: shear on throat (psi) | 4237.43 | 5000 | or less | Meets |   |   | Extra check, same limit applied |
| Pull in one bridle leg against the 2,000 lb shackle: factor | 3.9982 | 1 | or more | Meets |   |   | WLL already has its own factor; rope is 3,500 lb, pear link 4,000 lb |

**Sheet: F frame**

| Case F backup: the frame between the eyes, as a live 10-node space frame |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Used for the stress in the legs and rails below the lift eyes. Pipe members only plus the ADCP ring plate as three flat ties. 60 x 60 stiffness matrix solved on this sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Nodes (in) and loads hung on them (lb, lb-in, frame weight only) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Node | X | Y | Z | Sum W | Sum W x rx | Sum W x ry | Sum W x rz | Where |   |   |   |   |   |   |   |
| L1 | 0 | 23.4557 | 4.5 | 94.7134 | -91.3694 | 333.086 | -132.78 | Lower rail at leg |   |   |   |   |   |   |   |
| L2 | -20.3133 | -11.7279 | 4.5 | 93.3397 | -334.146 | -87.4146 | -132.78 | Lower rail at leg |   |   |   |   |   |   |   |
| L3 | 20.3133 | -11.7279 | 4.5 | 89.486 | 334.146 | -87.4146 | -132.78 | Lower rail at leg |   |   |   |   |   |   |   |
| U1 | 0 | 14 | 20.295 | 2.9152 | 0 | -0.356 | 0.5946 | Upper rail at leg |   |   |   |   |   |   |   |
| U2 | -12.1244 | -7 | 20.295 | 2.9152 | 0.3083 | 0.178 | 0.5946 | Upper rail at leg |   |   |   |   |   |   |   |
| U3 | 12.1244 | -7 | 20.295 | 2.9152 | -0.3083 | 0.178 | 0.5946 | Upper rail at leg |   |   |   |   |   |   |   |
| MA | 6.0622 | 3.5 | 20.295 | 41.3114 | 46.394 | 183.826 | -67.4944 | Middle of upper rail |   |   |   |   |   |   |   |
| MB | -6.0622 | 3.5 | 20.295 | 12.1971 | 0 | 0 | -0.4425 | Middle of upper rail |   |   |   |   |   |   |   |
| MC | 0 | -7 | 20.295 | 12.0988 | 0 | 0 | -0.295 | Middle of upper rail |   |   |   |   |   |   |   |
| MD | 0 | -11.7279 | 4.5 | 62.5734 | -113.147 | -151.519 | 317.102 | Middle of battery-side lower rail |   |   |   |   |   |   |   |
| 2. Members. E = 10.0e6 psi, G = 3.8e6 psi (handbook values for 6061) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Member | End a | End b | Area in2 | I in4 | S in3 | Length | cx | cy | cz | kA=EA/L | kB=12EI/L3 | kC=6EI/L2 | kD=4EI/L | kE=2EI/L | kG=GJ/L |
| Leg 1 | L1 | U1 | 0.799 | 0.3099 | 0.3262 | 18.409 | 0 | -0.5136 | 0.858 | 434026 | 5960.87 | 54866.9 | 673365 | 336682 | 127939 |
| Leg 2 | L2 | U2 | 0.799 | 0.3099 | 0.3262 | 18.409 | 0.4448 | 0.2568 | 0.858 | 434026 | 5960.87 | 54866.9 | 673365 | 336682 | 127939 |
| Leg 3 | L3 | U3 | 0.799 | 0.3099 | 0.3262 | 18.409 | -0.4448 | 0.2568 | 0.858 | 434026 | 5960.87 | 54866.9 | 673365 | 336682 | 127939 |
| Lower 1-3 | L3 | L1 | 0.494 | 0.0873 | 0.1328 | 40.6265 | -0.5 | 0.866 | 0 | 121595 | 156.231 | 3173.56 | 85953.7 | 42976.9 | 16331.2 |
| Lower 1-2 | L2 | L1 | 0.494 | 0.0873 | 0.1328 | 40.6265 | 0.5 | 0.866 | 0 | 121595 | 156.231 | 3173.56 | 85953.7 | 42976.9 | 16331.2 |
| Lower 2-3 a | L2 | MD | 0.669 | 0.1947 | 0.2346 | 20.3133 | 1 | 0 | 0 | 329342 | 2787.46 | 28311.2 | 383395 | 191698 | 72845.1 |
| Lower 2-3 b | MD | L3 | 0.669 | 0.1947 | 0.2346 | 20.3133 | 1 | 0 | 0 | 329342 | 2787.46 | 28311.2 | 383395 | 191698 | 72845.1 |
| Upper 1-3 a | U3 | MA | 0.669 | 0.1947 | 0.2346 | 12.1244 | -0.5 | 0.866 | 0 | 551782 | 13109 | 79469.4 | 642343 | 321172 | 122045 |
| Upper 1-3 b | MA | U1 | 0.669 | 0.1947 | 0.2346 | 12.1244 | -0.5 | 0.866 | 0 | 551782 | 13109 | 79469.4 | 642343 | 321172 | 122045 |
| Upper 1-2 a | U2 | MB | 0.669 | 0.1947 | 0.2346 | 12.1244 | 0.5 | 0.866 | 0 | 551782 | 13109 | 79469.4 | 642343 | 321172 | 122045 |
| Upper 1-2 b | MB | U1 | 0.669 | 0.1947 | 0.2346 | 12.1244 | 0.5 | 0.866 | 0 | 551782 | 13109 | 79469.4 | 642343 | 321172 | 122045 |
| Upper 2-3 a | U2 | MC | 0.669 | 0.1947 | 0.2346 | 12.1244 | 1 | 0 | 0 | 551782 | 13109 | 79469.4 | 642343 | 321172 | 122045 |
| Upper 2-3 b | MC | U3 | 0.669 | 0.1947 | 0.2346 | 12.1244 | 1 | 0 | 0 | 551782 | 13109 | 79469.4 | 642343 | 321172 | 122045 |
| Ring tie 1 | MA | MB | 0.953 | 0.005 | 0.0397 | 12.1244 | -1 | 0 | 0 | 786021 | 333.954 | 2024.49 | 16363.8 | 8181.88 | 3109.11 |
| Ring tie 2 | MB | MC | 0.953 | 0.005 | 0.0397 | 12.1244 | 0.5 | -0.866 | 0 | 786021 | 333.954 | 2024.49 | 16363.8 | 8181.88 | 3109.11 |
| Ring tie 3 | MC | MA | 0.953 | 0.005 | 0.0397 | 12.1244 | 0.5 | 0.866 | 0 | 786021 | 333.954 | 2024.49 | 16363.8 | 8181.88 | 3109.11 |
| Rail stresses are taken at the face of the leg (last two columns), not at the crossing of centerlines. Ring plate ties use a 3.81 x 1/4 strip. A support spring of 0.1 lb/in. on every freedom stops rigid-body drift; the loads already balance, so it carries nothing. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. Nodal loads for each pair of eyes, and resulting movement |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Freedom | Load 1-2 | Load 2-3 | Load 1-3 | Move 1-2 | Move 2-3 | Move 1-3 |   | Load scale | 2.2642 | Spreads mud, bridle and the factor of 2.0 in proportion to frame weight |   |   |   |   |   |
| L1 Fx | 70.4695 | -0.4372 | -73.1629 | -4.8362 | -0.7701 | 4.4043 |   | Member | End | Pair | Axial lb | Torque | Mx | My | Mz |
| L1 Fy | -42.8989 | 72.3699 | -43.949 | 7.1929 | 8.8553 | 7.1315 |   | Leg 1 | L1 | 1-2 | 245.399 | 19.5525 | -289.352 | -58.7725 | -35.1843 |
| L1 Fz | -197.946 | -201.869 | -196.734 | 18.7378 | 22.9288 | 18.58 |   | Leg 1 | U1 | 1-2 | 245.399 | 19.5525 | 677.011 | 540.057 | 323.307 |
| L1 Mx | -756.27 | -608.472 | -753.483 | 0.7577 | 0.934 | 0.7513 |   | Leg 1 | L1 | 2-3 | 300.652 | 32.6881 | -1271.79 | -116.678 | -69.85 |
| L1 My | -289.749 | -194.129 | -87.2204 | -0.0446 | 0.0476 | 0.1378 |   | Leg 1 | U1 | 2-3 | 300.652 | 32.6881 | -2097.95 | 206.157 | 123.417 |
| L1 Mz | -206.441 | -68.2773 | 299.695 | 0.2122 | 0.0125 | -0.2306 |   | Leg 1 | L1 | 1-3 | 243.657 | 154.068 | -273.111 | -149.732 | -89.6374 |
| L2 Fx | 69.4474 | -0.4308 | -72.1017 | 2.6763 | -0.3231 | -3.7688 |   | Leg 1 | U1 | 1-3 | 243.657 | 154.068 | 698.449 | -268.828 | -160.935 |
| L2 Fy | -42.2767 | 71.3202 | -43.3116 | 2.8559 | 8.5986 | 11.8515 |   | Leg 2 | L2 | 1-2 | 308.151 | 97.8722 | 248.287 | 589.466 | -305.167 |
| L2 Fz | -195.075 | -198.941 | -193.881 | -8.8696 | -8.8425 | -5.1999 |   | Leg 2 | U2 | 1-2 | 308.151 | 97.8722 | 20.865 | 936.16 | -291.035 |
| L2 Mx | 122.551 | 287.769 | 119.961 | 0.7602 | 0.9352 | 0.7531 |   | Leg 2 | L2 | 2-3 | 308.414 | 76.5928 | -123.912 | 199.05 | 4.6611 |
| L2 My | -797.136 | -711.573 | -591.503 | -0.0439 | 0.0482 | 0.1391 |   | Leg 2 | U2 | 2-3 | 308.414 | 76.5928 | -804.329 | 448.917 | 282.631 |
| L2 Mz | 216.385 | -255.722 | 87.5257 | 0.2147 | 0.0123 | -0.2322 |   | Leg 2 | L2 | 1-3 | 356.422 | 37.8063 | 674.096 | -912.714 | -76.2848 |
| L3 Fx | 66.5802 | -0.4131 | -69.1249 | 2.6755 | -0.3233 | -3.7695 |   | Leg 2 | U2 | 1-3 | 356.422 | 37.8063 | 1050.99 | -1872.98 | 15.7471 |
| L3 Fy | -40.5313 | 68.3757 | -41.5234 | 11.531 | 9.1146 | 2.4126 |   | Leg 3 | L3 | 1-2 | 329.527 | -73.6661 | 671.802 | 980.329 | 54.8564 |
| L3 Fz | -187.021 | -190.727 | -185.876 | -7.185 | -10.8057 | -10.7195 |   | Leg 3 | U3 | 1-2 | 329.527 | -73.6661 | 931.752 | 1873.54 | -77.7334 |
| L3 Mx | 122.551 | 287.769 | 119.961 | 0.7596 | 0.9349 | 0.7538 |   | Leg 3 | L3 | 2-3 | 282.108 | -117.138 | -58.3487 | -130.473 | 8.8031 |
| L3 My | 599.552 | 712.799 | 796.639 | -0.0445 | 0.0486 | 0.1385 |   | Leg 3 | U3 | 2-3 | 282.108 | -117.138 | -791.393 | -414.93 | -286.097 |
| L3 Mz | -86.3069 | 254.915 | -222.575 | 0.2134 | 0.0134 | -0.2335 |   | Leg 3 | L3 | 1-3 | 279.068 | -132.059 | 257.229 | -510.598 | 286.196 |
| U1 Fx | -187.801 | -0.0135 | 195.135 | -3.5212 | 0.1087 | 4.4019 |   | Leg 3 | U3 | 1-3 | 279.068 | -132.059 | -73.8728 | -883.749 | 226.23 |
| U1 Fy | 13.1025 | 2.2275 | 16.2457 | -4.7956 | -5.9042 | -4.7547 |   | Lower 1-3 | L3 | 1-2 | -131.427 | -13.3971 | -336.962 | -194.545 | -64.1803 |
| U1 Fz | 406.058 | -6.2134 | 408.325 | 11.5615 | 14.0938 | 11.465 |   | Lower 1-3 | L1 | 1-2 | -131.427 | -13.3971 | -401.289 | -231.684 | -119.975 |
| U1 Mx | -615.191 | 0.3043 | -625.831 | 0.7606 | 0.9315 | 0.7542 |   | Lower 1-3 | L3 | 2-3 | -134.045 | 7.8409 | 351.429 | 202.898 | 45.8234 |
| U1 My | -447.794 | -0.0027 | 465.277 | -0.0428 | 0.0487 | 0.1381 |   | Lower 1-3 | L1 | 2-3 | -134.045 | 7.8409 | 302.711 | 174.77 | 8.6443 |
| U1 Mz | -268.073 | -0.0016 | 278.539 | 0.2131 | 0.0128 | -0.2318 |   | Lower 1-3 | L3 | 1-3 | -31.5902 | -11.333 | 3.9607 | 2.2867 | -22.7495 |
| U2 Fx | -116.235 | 87.635 | -2.2519 | 0.9623 | 0.3807 | -0.4754 |   | Lower 1-3 | L1 | 1-3 | -31.5902 | -11.333 | -90.5041 | -52.2526 | 102.122 |

… (262 more rows and more columns in the original file)

**Sheet: Stock**

| Stock check against the shop list of 5 March 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Columns A to F and H are copied from Caleb's list. Available = On hand less Reserved. "Used" is drawn from the Parts sheet. |   |   |   |   |   |   |   |   |   |
| Item | Description | Unit | On hand | Reserved | Available | Used on BF-4 | Weight per unit (lb) | Left after BF-4 | Reserved for / cutting note |
| Metal |   |   |   |   |   |   |   |   |   |
| AP-100 | Pipe, 1 in. sch 40 (1.315 OD x .133), 6061-T6 | ft | 34 | 0 | 34 | 6.4054 | 0.58 | 27.5946 | Two 38-7/16: 6.4 ft from the 14 ft length |
| AP-125 | Pipe, 1-1/4 in. sch 40 (1.660 OD x .140), 6061-T6 | ft | 26 | 0 | 26 | 8.7164 | 0.79 | 17.2836 | One 38-7/16 and three 22-1/16: 8.7 ft from the 20 ft length |
| AP-150 | Pipe, 1-1/2 in. sch 40 (1.900 OD x .145), 6061-T6 | ft | 60 | 20 | 40 | 6.0906 | 0.94 | 33.9094 | Reserved: Pier ladder, FAC-112; Three legs, 24-3/8 each = 6.1 ft from one 20 ft length. Ladder length left alone |
| AP-200 | Pipe, 2 in. sch 40 (2.375 OD x .154), 6061-T6 | ft | 9 | 0 | 9 | 0 | 1.26 | 9 |   |
| AT-202 | Sq tube, 2 x 2 x 1/8, 6061-T6 | ft | 48 | 48 | 0 | 0 | 1.1 | 0 | Reserved: Dock cart, FAC-109 |
| AA-154 | Angle, 1-1/2 x 1-1/2 x 1/4, 6061-T6 | ft | 20 | 0 | 20 | 1.5 | 0.81 | 18.5 |   |
| AA-204 | Angle, 2 x 2 x 1/4, 6061-T6 | ft | 40 | 0 | 40 | 0 | 1.11 | 40 |   |
| AA-304 | Angle, 3 x 3 x 1/4, 6061-T6 | ft | 12 | 0 | 12 | 0 | 1.69 | 12 |   |
| AF-142 | Flat bar, 1/4 x 2, 6061-T6 | ft | 24 | 0 | 24 | 2.0417 | 0.59 | 21.9583 |   |
| AF-382 | Flat bar, 3/8 x 2, 6061-T6 | ft | 24 | 0 | 24 | 2.375 | 0.88 | 21.625 |   |
| AF-383 | Flat bar, 3/8 x 3, 6061-T6 | ft | 12 | 0 | 12 | 2.4271 | 1.32 | 9.5729 | Eyes, anode pads |
| AF-124 | Flat bar, 1/2 x 4, 6061-T6 | ft | 6 | 0 | 6 | 0 | 2.35 | 6 |   |
| AS-125 | Sheet, 1/8 x 48 x 96, 5052-H32 | sheet | 2 | 1 | 1 | 0 | 55.9 | 1 | Reserved: Wet lab splash guards |
| AL-250 | Plate, 1/4 x 48 x 48, 6061-T6 | plate | 2 | 0 | 2 | 1 | 56.4 | 1 | One plate: three 16 dia., one 15 dia., one 5-1/2 x 6. Counted as whole plates |
| AL-375 | Plate, 3/8 x 24 x 48, 6061-T6 | plate | 1 | 0 | 1 | 0 | 42.3 | 1 |   |
| AL-500 | Plate, 1/2 x 12 x 24, 6061-T6 | plate | 1 | 0 | 1 | 0 | 14.1 | 1 |   |
| SA-204 | Angle, 2 x 2 x 1/4, A36 steel | ft | 60 | 0 | 60 | 0 | 3.19 | 60 |   |
| SL-250 | Plate, 1/4 x 48 x 48, A36 steel | plate | 1 | 1 | 0 | 0 | 163.3 | 0 | Reserved: Cradle, R/V Ellen Harwood |
| SP-150 | Pipe, 1-1/2 in. sch 40, galvanized steel | ft | 42 | 0 | 42 | 0 | 2.81 | 42 |   |
| XF-182 | Flat bar, 1/8 x 2, 316 SS | ft | 20 | 0 | 20 | 8.25 | 0.87 | 11.75 | Six straps |
| XF-142 | Flat bar, 1/4 x 2, 316 SS | ft | 8 | 0 | 8 | 0 | 1.74 | 8 |   |
| XR-375 | Round bar, 3/8 dia., 316 SS | ft | 24 | 0 | 24 | 0 | 0.38 | 24 |   |
| Plastics and rubber |   |   |   |   |   |   |   |   |   |
| PH-050 | HDPE sheet, 1/2 x 24 x 48, black | sheet | 2 | 0 | 2 | 0 | 19.9 | 2 |   |
| PH-100 | HDPE sheet, 1 x 24 x 48, black | sheet | 1 | 0 | 1 | 0.25 | 39.7 | 0.75 | ADCP clamp, two halves from a 12 x 12 piece |
| PH-200 | HDPE block, 2 x 12 x 24, black | block | 2 | 0 | 2 | 1 | 19.9 | 1 | Saddles and strap liners from one block |
| PG-125 | G-10 sheet, 1/8 x 12 x 12 | sheet | 3 | 1 | 2 | 1 | 1.2 | 1 | Reserved: Lab, K. Williamson; One sheet: 9 dia. ring, then bushings and washers from the drop and center |
| PN-062 | Neoprene strip, 1/16 x 2, 60 duro | ft | 50 | 0 | 50 | 2 | 0.06 | 48 |   |
| Fasteners |   |   |   |   |   |   |   |   |   |
| HB-3810 | Hex bolt, 3/8-16 x 1, 316 SS | ea | 88 | 0 | 88 | 0 | 0.05 | 88 |   |
| HB-3815 | Hex bolt, 3/8-16 x 1-1/2, 316 SS | ea | 112 | 40 | 72 | 8 | 0.07 | 64 | Reserved: Pier ladder, FAC-112 |
| HB-3820 | Hex bolt, 3/8-16 x 2, 316 SS | ea | 64 | 0 | 64 | 12 | 0.08 | 52 |   |
| HB-3830 | Hex bolt, 3/8-16 x 3, 316 SS | ea | 36 | 0 | 36 | 0 | 0.11 | 36 |   |
| HB-3850 | Hex bolt, 3/8-16 x 5, 316 SS | ea | 18 | 0 | 18 | 2 | 0.17 | 16 |   |
| HB-1415 | Hex bolt, 1/4-20 x 1-1/2, 316 SS | ea | 140 | 0 | 140 | 0 | 0.03 | 140 |   |
| HB-5620 | Hex bolt, 5/16-18 x 2, 316 SS | ea | 45 | 0 | 45 | 0 | 0.06 | 45 |   |
| HB-3820G | Hex bolt, 3/8-16 x 2, zinc-plated Gr 5 | ea | 150 | 0 | 150 | 0 | 0.08 | 150 |   |
| HR-3836 | Threaded rod, 3/8-16 x 36, 316 SS | ea | 6 | 0 | 6 | 2 | 0.95 | 4 | Six 5-3/4 and six 3-3/4 = 57 in. plus saw cuts, two rods |
| HN-38L | Locknut, 3/8-16, nylon insert, 316 SS | ea | 210 | 0 | 210 | 46 | 0.02 | 164 |   |
| HN-38 | Hex nut, 3/8-16, 316 SS | ea | 160 | 0 | 160 | 4 | 0.02 | 156 |   |
| HW-38F | Flat washer, 3/8, 316 SS | ea | 400 | 0 | 400 | 56 | 0.01 | 344 |   |
| HW-38D | Fender washer, 3/8 x 1-1/2, 316 SS | ea | 90 | 0 | 90 | 16 | 0.03 | 74 |   |
| HI-38S | Isolating sleeve, 3/8 bolt, acetal, 1/2 OD x 1 long | ea | 75 | 0 | 75 | 32 | 0 | 43 |   |
| HI-38W | Isolating washer, 3/8, G-10 | ea | 180 | 0 | 180 | 44 | 0 | 136 |   |
| HU-150 | U-bolt, 1-1/2 in. pipe, 3/8-16, 316 SS, with nuts | ea | 16 | 0 | 16 | 0 | 0.4 | 16 |   |
| HU-125 | U-bolt, 1-1/4 in. pipe, 3/8-16, 316 SS, with nuts | ea | 6 | 0 | 6 | 0 | 0.37 | 6 |   |
| HC-700 | Hose clamp, worm drive, 6 to 7 in., 300-series SS | ea | 9 | 0 | 9 | 0 | 0.1 | 9 |   |
| Ballast, anodes and rigging |   |   |   |   |   |   |   |   |   |
| BL-026 | Lead brick, 2 x 4 x 8, epoxy coated | ea | 14 | 2 | 12 | 9 | 26 | 3 | Reserved: CTD rosette, D. Elliott |
| BA-Z23 | Zinc anode, 1/2 x 3 x 6, two 7/16 holes | ea | 7 | 2 | 5 | 2 | 2.3 | 3 | Reserved: R/V Ellen Harwood |
| RS-38X | Bow shackle, 3/8, 316 SS, WLL 2,000 lb | ea | 8 | 0 | 8 | 3 | 0.35 | 5 |   |
| RS-38G | Bow shackle, 3/8, galvanized, WLL 2,000 lb | ea | 14 | 0 | 14 | 0 | 0.33 | 14 |   |
| RL-58X | Pear link, 5/8, 316 SS, WLL 4,000 lb | ea | 2 | 0 | 2 | 1 | 1.5 | 1 |   |
| RT-38X | Thimble, 3/8 rope, 316 SS | ea | 15 | 0 | 15 | 6 | 0.1 | 9 |   |
| RH-038 | HMPE rope, 3/8, 12-strand, WLL 3,500 lb spliced | ft | 120 | 0 | 120 | 30 | 0.04 | 90 |   |
| RP-025 | Polyester cord, 1/4, braided | ft | 240 | 0 | 240 | 20 | 0.02 | 220 |   |

… (3 more rows in the original file)

## BF-2604\_RevA.dxf

[Open the file](output/BF-2604_RevA.dxf) · CAD drawing (DXF), 1.1 MB

```
Drawing with 4,929 objects on the layers 0, Defpoints, BORDER, TITLE, OBJECT, HIDDEN, CENTER, DIM, TEXT, INSTRUMENT, CLEARZONE
Text in the drawing:
4
4
3
3
2
2
1
1
B
B
A
A
PATAPSCO ESTUARINE RESEARCH INSTITUTE
MARINE ENGINEERING GROUP, BALTIMORE, MD
NAME
DATE
DRAWN
CHECKED
APPROVED
PROJECT
THIRD-ANGLE PROJECTION
TITLE
SIZE
B
DRAWING NO.
REV
SCALE
SHEET        OF
UNLESS OTHERWISE NOTED:
DIMENSIONS ARE IN INCHES
OVERALL AND LOCATING DIMENSIONS ±1/4
WELDS PER AWS D1.2
BREAK SHARP EDGES
REVISIONS
REV
DESCRIPTION
DATE
BY
BOTTOM FRAME BF-4, STATION CB-7
GENERAL ARRANGEMENT: PLAN
BF-2604
A
1:8
1
5
D. FRANKLIN
9 MAR 2026
P-318
A
FIRST ISSUE, FOR DESIGN REVIEW
9 MAR 2026
DF
55 IS THE WIDTH PRESENTED TO THE RAIL GATE (66 MAX)
FOOT 1
FOOT 2
FOOT 3
BEAM 3 MARK IN LINE
WITH FOOT 1
CG IN AIR, 0.71 IN. FROM CENTER
OF LIFT EYES (1.0 MAX, SMALL CIRCLE)
LIFT EYE HOLES ON A 12.6 RADIUS
35%%d CLEAR ZONE (DB 2.3): 9.0 DIA. AT THE FACE,
SHOWN HERE 6 IN. ABOVE IT AT 17.4 DIA.
PLAN OUTLINE OF FEET (DB 2.7)
4 HOLES 1 DIA. THRU,
EACH FOOT
BRIDLE STOWED: LASHED
UNDER THE UPPER RAILS,
BELOW THE ADCP FACE
PLUG SPACE, 5 IN. CLEAR (IP-063)
48
35
19
45
49
4
6
8
32
1
13
26
17
5
7
2
10
18
24
20
3
PLAN
SCALE 1:8. FEET 120%%d APART
NOTES
1.
FRAME IS WELDED 6061-T6. ITEM NUMBERS ARE ON THE PARTS LIST, SHEET 5. HEIGHTS ARE FROM
THE UNDERSIDE OF THE FEET.
2.
WELDS: 3/16 FILLET ALL ROUND AT EVERY JOINT, EXCEPT 1/4 FILLET ALL ROUND WHERE RAILS MEET
LEGS. FILLER ER5356.
3.
DRILL EVERY PIPE 3/8 DIA. AT BOTH ENDS, TOP AND BOTTOM, TO FLOOD AND DRAIN. LEG TOPS STAY
OPEN.
4.
NO CARBON OR GALVANIZED STEEL ANYWHERE. ALL HARDWARE 316.
5.
EVERY BOLT THROUGH ALUMINUM: 1/2 HOLE, SLEEVE ITEM 43, WASHER ITEM 44 EACH SIDE OF THE
ALUMINUM WHERE METAL WOULD TOUCH. SEE SHEET 4, DETAIL J.
6.
ALL FASTENERS 3/8-16 WITH 9/16 LOCKNUTS: ONE WRENCH SIZE ON DECK.
7.
LEAVE THE FRAME UNPAINTED. IF IT IS EVER PAINTED, MASK THE TWO ANODE PADS TO BARE METAL
FIRST.
8.
TWO-BRICK STACKS GO WHERE SHOWN: FOOT 1 TOWARD THE BEACON, FEET 2 AND 3 ON THE SIDE
AWAY FROM THE BATTERY. THIS TRIMS THE CG.
9.
AFTER UNHOOKING, LASH EACH BRIDLE LEG TO AT LEAST TWO LUGS, ITEM 14, WITH ITEM 49. LASH
THE LINK BESIDE EYE 1.
10.
WEIGH THE FINISHED FRAME WITHOUT BRIDLE. IF IT IS OVER 433 LB, CASE A NO LONGER FITS THE
DAVIT RATING: STOP AND TELL ENGINEERING.
11.
CABLE, ITEM 20: DOWN 5 IN. FROM THE ADCP, OUT TO THE LOWER RAIL, ALONG IT TO THE PLUG. COIL
THE SLACK AND LASH IT TO THE RAIL.
WEIGHTS AND LIMITS
COMPLETE FRAME, AIR / WATER
414.47 / 304.65 LB

BRIDLE, AIR
4.75 LB

HOISTED LOAD, CASE A
481.2 LB
500 MAX AT 6 FT
SLIDING FACTOR, CASE B
1.53
1.5 MIN
CG OFFSET IN AIR
0.71 IN.
1.0 MAX
FOOT PRESSURE, CASE E
76.0 LB/FT2
85 MAX
KEY POSITIONS FROM FRAME CENTER
+X TO THE RIGHT OF THE PLAN, +Y TOWARD FOOT 1, Z UP FROM UNDER THE FEET
X
Y
Z
ADCP AXIS AND FACE
0.00
0.00
24.5
CTD INTAKE
0.18
23.20
18
CTD FAR END
15.18
-2.79
18
BATTERY, MIDDLE OF AXIS
-2.00
-14.25
9.76
BEACON AXIS, UNDERSIDE
-11.46
8.92
5
ANODE, BEACON SIDE
-5.16
14.52
5.53
ANODE, CTD SIDE
6.16
12.79
5.53
CG, COMPLETE FRAME IN AIR
-0.15
-0.69
7.04
CG, ON THE BOTTOM, BRIDLE STOWED
-0.32
0.04
5.74
4
4
3
3
2
2
1
1
B
B
A
A
PATAPSCO ESTUARINE RESEARCH INSTITUTE
MARINE ENGINEERING GROUP, BALTIMORE, MD
NAME
DATE
DRAWN
CHECKED
APPROVED
PROJECT
THIRD-ANGLE PROJECTION
TITLE
SIZE
B
DRAWING NO.
REV
SCALE
SHEET        OF
UNLESS OTHERWISE NOTED:
DIMENSIONS ARE IN INCHES
OVERALL AND LOCATING DIMENSIONS ±1/4
WELDS PER AWS D1.2
BREAK SHARP EDGES
REVISIONS
REV
DESCRIPTION
DATE
BY
BOTTOM FRAME BF-4, STATION CB-7
GENERAL ARRANGEMENT: ELEVATIONS
BF-2604
A
1:10
2
5
D. FRANKLIN
9 MAR 2026
P-318
A
FIRST ISSUE, FOR DESIGN REVIEW
9 MAR 2026
DF
35%%d
CLEAR ZONE (DB 2.3): NOTHING ABOVE THIS
LINE ON THE BOTTOM, SLACK BRIDLE INCLUDED
CLEAR ZONE, 35%%d
FROM RIM OF FACE
BEACON (4 MIN)
COMPASS TO BATTERY HOUSING
14.25 (12 MIN, DB 2.5)
CG IN AIR, 7.0 HIGH
19
2
18
16
45
5
7
14
17
20
8
10
23
3
24
1
32
4
12
35
9
11
26
33
FRONT ELEVATION
LOOKING TOWARD FOOT 1. SCALE 1:10
RIGHT SIDE ELEVATION
FOOT 1 TO THE RIGHT. SCALE 1:10
STOWED BRIDLE, ITEM 45: UNDER THE UPPER RAILS, TOP OF ROPE 19.8 HIGH, 4.7 BELOW THE ADCP FACE.
BEACON: NO METAL WITHIN 3 IN. OF ITS UPPER 3 IN. SEE SHEET 3, DETAIL D.
CTD INTAKE: NO STRUCTURE WITHIN 4 IN. SEE SHEET 3, VIEW E.
4
4
3
3
2
2
1
1
B
B
A
A
PATAPSCO ESTUARINE RESEARCH INSTITUTE
MARINE ENGINEERING GROUP, BALTIMORE, MD
NAME
DATE
DRAWN
CHECKED
APPROVED
PROJECT
THIRD-ANGLE PROJECTION
TITLE
SIZE
B
DRAWING NO.
REV
SCALE
SHEET        OF
UNLESS OTHERWISE NOTED:
DIMENSIONS ARE IN INCHES
OVERALL AND LOCATING DIMENSIONS ±1/4
WELDS PER AWS D1.2
BREAK SHARP EDGES
REVISIONS
REV
DESCRIPTION
DATE
BY
BOTTOM FRAME BF-4, STATION CB-7
HOW EACH INSTRUMENT IS HELD
BF-2604
A
AS NOTED
3
5
D. FRANKLIN
9 MAR 2026
P-318
A
FIRST ISSUE, FOR DESIGN REVIEW
9 MAR 2026
DF
COMPASS,
20.0 HIGH
16
21
6
5
22
37
38
3/16
3 PL
DETAIL A: ADCP
SECTION ON CENTERLINE. SCALE 1:4
6.6 DIA.
LIFT STRAIGHT UP AFTER
4 LOCKNUTS AND THE PLUG
14.25 TO FRAME CENTER
18
24
29
23
39
10
3
40
3/16
DETAIL B: BATTERY
SECTION AT A SADDLE, 2 PLACES. SCALE 1:4
11.75 TO
FRAME CENTER
18 HIGH
17
26
25
11
5
36
3/16
DETAIL C: CTD
SECTION AT A CLAMP, 2 PLACES. SCALE 1:4
UNDERSIDE 5.0 HIGH,
AXIS 14.39 TO FRAME CENTER
NO METAL
IN HERE
19
12
27
4
28
36
3/16
DETAIL D: BEACON
SECTION ACROSS LOWER RAIL. SCALE 1:4
4 IN. ALL ROUND THE INTAKE:
NEAREST STRUCTURE IS LEG 1, 5.76
INTAKE
17
26
VIEW E: CTD, SQUARE TO ITS AXIS
FROM OUTSIDE THE FOOT 1 - FOOT 3 SIDE. SCALE 1:8. BRIDLE NOT SHOWN
-
CTD CLAMPS ARE 10.5 AND 24 FROM THE INTAKE FACE (IP-057 ZONES 8 TO 12 AND 20 TO 26).
-
BATTERY SADDLES ARE 6.5 FROM EACH END (IP-063 ZONES 5 TO 8).
-
STRAPS ARE 1/8 x 2, 316, LINED WITH 1/8 HDPE (ITEM 29). NO METAL TOUCHES A HOUSING.
-
ADCP SHOULDER RESTS ON THE G-10 RING, ITEM 21, 7-1/8 HOLE. THE ALUMINUM HOLE IS 7-3/8 SO THE
TITANIUM CANNOT TOUCH IT.
-
THE SPLIT CLAMP, ITEM 22, CLOSES ON THE BODY WITH TWO 3/8 x 5 BOLTS AND HANGS FROM THE
RING PLATE ON FOUR. NOTHING ENTERS THE HOUSING.
-
BATTERY STUDS: BOLT ITEM 37 UP THROUGH THE BAR, FIXED WITH NUT ITEM 40. ON DECK ONLY THE
TOP LOCKNUT, ITEM 39, IS TURNED.
4
4
3
3
2
2
1
1
B
B
A
A
PATAPSCO ESTUARINE RESEARCH INSTITUTE
MARINE ENGINEERING GROUP, BALTIMORE, MD
NAME
DATE
DRAWN
CHECKED
APPROVED
PROJECT
THIRD-ANGLE PROJECTION
TITLE
SIZE
B
DRAWING NO.
REV
SCALE
SHEET        OF
UNLESS OTHERWISE NOTED:
DIMENSIONS ARE IN INCHES
OVERALL AND LOCATING DIMENSIONS ±1/4
WELDS PER AWS D1.2
BREAK SHARP EDGES
REVISIONS
REV
DESCRIPTION
DATE
BY
BOTTOM FRAME BF-4, STATION CB-7
LIFT EYE, FOOT AND BALLAST, ANODE, BOLTS
BF-2604
A
AS NOTED
4
5
D. FRANKLIN
9 MAR 2026
P-318
A
FIRST ISSUE, FOR DESIGN REVIEW
9 MAR 2026
DF
UPPER RAILS LAND HERE,
EACH SIDE OF THE LEG
BRIDLE PULL, 77.9%%d FROM
HORIZONTAL (60 MIN)
3/4 HOLE FOR ITEM 31
R 7/8
3 WIDE x 3/8, 4-3/8 LONG
3/16
1-3/4
3/16
1-3/4
TOP AND BOTTOM OF PIPE
1/4
RAILS TO LEG, 12 PLACES, UPPER AND LOWER
7
2
LEG 59.1%%d FROM HORIZONTAL
DETAIL F: LIFT EYE
3 PLACES, IN THE PLANE OF THE LEG. SCALE 1:2
47
31
7
7/16 PIN
SECTION AT EYE HOLE
SHACKLE ISOLATED BY G-10. FULL SIZE
FOOT 16 DIA. x 1/4,
4 HOLES 1 DIA.
TWO BRICKS THIS SIDE AT FOOT 1.
SEE NOTE 8, SHEET 1
1
32
8
2
DETAIL G: FOOT AND BALLAST
PLAN AND ELEVATION, FOOT 1. SCALE 1:4
9
30
34
33
42
39
TAG LINE, 1 DIA. HOLE 1-3/4 UP
3/16
LEG, LUG AND CLIPS TO FOOT
BARE METAL HERE: NO PAINT, SLEEVE
OR WASHER BETWEEN ZINC AND PAD
35
13
37
4
3/16
DETAIL H: ANODE
2 PLACES. DRILL PAD TO MATCH ANODE. SCALE 1:2
BOLT HEAD OR NUT
FLAT WASHER, ITEM 41
G-10 WASHER, ITEM 44
SLEEVE, ITEM 43, IN 1/2 HOLE
LOCKNUT, ITEM 39
DETAIL J: ISOLATED BOLT
TYPICAL THROUGH ALUMINUM. FULL SIZE
4
4
3
3
2
2
1
1
B
B
A
A
PATAPSCO ESTUARINE RESEARCH INSTITUTE
MARINE ENGINEERING GROUP, BALTIMORE, MD
NAME
DATE
DRAWN
CHECKED
APPROVED
PROJECT
THIRD-ANGLE PROJECTION
TITLE
SIZE
B
DRAWING NO.
REV
SCALE
SHEET        OF
UNLESS OTHERWISE NOTED:
DIMENSIONS ARE IN INCHES
OVERALL AND LOCATING DIMENSIONS ±1/4
WELDS PER AWS D1.2
BREAK SHARP EDGES
REVISIONS
REV
DESCRIPTION
DATE
BY
BOTTOM FRAME BF-4, STATION CB-7
PARTS LIST AND HOISTING ARRANGEMENT
BF-2604
A
1:24
5
5
D. FRANKLIN
9 MAR 2026
P-318
A
FIRST ISSUE, FOR DESIGN REVIEW
9 MAR 2026
DF
ITEM
QTY
DESCRIPTION
MATERIAL
STOCK NO.
AIR, LB
WATER, LB
WELDED FRAME
1
3
FOOT, 1/4 PLATE, 16 DIA., FOUR 1 DIA. HOLES
6061-T6
AL-250
14.53
9.12
2
3
LEG, PIPE 1-1/2 SCH 40
6061-T6
AP-150
5.73
3.59
3
1
LOWER RAIL, BATTERY SIDE, PIPE 1-1/4 SCH 40
6061-T6
AP-125
2.53
1.59
4
2
LOWER RAIL, SIDES, PIPE 1 SCH 40
6061-T6
AP-100
3.72
2.33
5
3
UPPER RAIL, PIPE 1-1/4 SCH 40
6061-T6
AP-125
4.36
2.73
6
1
ADCP RING PLATE, 1/4, 15 OD X 7-3/8 ID
6061-T6
AL-250
3.28
2.06
7
3
LIFT EYE, 3/8 X 3 X 4-3/8, 3/4 HOLE
6061-T6
AF-383
1.44
0.91
8
3
TAG-LINE LUG, 3/8 X 2 X 2-1/2, 1 DIA. HOLE
6061-T6
AF-382
0.55
0.35
9
12
BALLAST CLIP, L 1-1/2 X 1-1/2 X 1/4 X 1-1/2 LONG, UPRIGHT CUT TO 1-1/8
6061-T6
AA-154
1.22
0.76
10
2
BATTERY CROSS BAR, 3/8 X 2 X 10-1/2
6061-T6
AF-382
1.54
0.97
11
2
CTD BRACKET, 1/4 X 2 X 7-1/4
6061-T6
AF-142
0.71
0.45
12
1
BEACON BRACKET, 1/4 X 5-1/2 X 6
6061-T6
AL-250
0.81
0.51
13
2
ANODE PAD, 3/8 X 3 X 8, BARE METAL
6061-T6
AF-383
1.76
1.10
14
5
BRIDLE LASH LUG, 1/4 X 2 X 1-1/2, 3/4 HOLE
6061-T6
AF-142
0.49
0.31
15
1
WELD METAL
ER5356

1.00
0.63
INSTRUMENTS
16
1
ADCP, 600 KHZ, S/N 2287
SUPPLIED

29.00
12.90
17
1
CTD WITH OXYGEN AND TURBIDITY, S/N 0915
SUPPLIED

24.50
10.80
18
1
BATTERY HOUSING, S/N B-12
SUPPLIED

55.00
22.60
19
1
LOCATOR BEACON, 27 KHZ, S/N 118
SUPPLIED

4.50
2.50
20
1
ADCP TO BATTERY CABLE, 60 IN.
SUPPLIED

1.20
0.50
INSTRUMENT MOUNTS
21
1
ADCP SEAT RING, 1/8 G-10, 9 OD X 7-1/8 ID
G-10
PG-125
0.19
0.08
22
1
ADCP SPLIT CLAMP, 1 THICK, 11-1/2 OD X 7 BORE
HDPE
PH-100
2.25
-0.13
23
2
BATTERY SADDLE, 2 X 5 X 1-3/4
HDPE
PH-200
0.77
-0.04
24
2
BATTERY STRAP, 1/8 X 2 X 22
316
XF-182
3.19
2.79
25
2
CTD SADDLE, 2 X 4 X 2-11/16
HDPE
PH-200
1.14
-0.07
26
2
CTD STRAP, 1/8 X 2 X 17
316
XF-182
2.47
2.15
27
2
BEACON SADDLE, 2 X 3 X 1-1/8
HDPE
PH-200
0.34
-0.02
28
2
BEACON STRAP, 1/8 X 2 X 10-1/2
316
XF-182
1.52
1.33
29
1
STRAP LINER, 1/8 X 2 HDPE, 61 IN. TOTAL
HDPE
PH-200
0.53
-0.03
30
12
PAD UNDER BRICKS, 1/16 X 2 X 2
NEOPRENE
PN-062
0.12
0.02
31
3
LIFT EYE ISOLATOR: 3 BUSHING RINGS + 2 WASHERS, 1/8 G-10
G-10
PG-125
0.08
0.04
BALLAST AND ANODES
32
9
LEAD BRICK, 2 X 4 X 8, COATED
LEAD
BL-026
234.00
213.16
33
6
BALLAST ROD, 3/8-16 X 5-3/4
316
HR-3836
0.91
0.80
34
6
BALLAST ROD, 3/8-16 X 3-3/4
316
HR-3836
0.59
0.52
35
2
ZINC ANODE, 1/2 X 3 X 6
ZINC
BA-Z23
4.60
3.95
FASTENERS
36
8
HEX BOLT, 3/8-16 X 1-1/2
316
HB-3815
0.56
0.49
37
12
HEX BOLT, 3/8-16 X 2
316
HB-3820
0.96
0.84
38
2
HEX BOLT, 3/8-16 X 5
316
HB-3850
0.34
0.30
39
46
LOCKNUT, 3/8-16, NYLON INSERT
316
HN-38L
0.92
0.80
40
4
HEX NUT, 3/8-16
316
HN-38
0.08
0.07
41
56
FLAT WASHER, 3/8
316
HW-38F
0.56
0.49
42
16
FENDER WASHER, 3/8 X 1-1/2
316
HW-38D
0.48
0.42
43
32
ISOLATING SLEEVE, 3/8 BOLT, TRIMMED
ACETAL
HI-38S
0.00
0.00
44
44
ISOLATING WASHER, 3/8 G-10
G-10
HI-38W
0.00
0.00
BRIDLE
45
3
BRIDLE LEG, 3/8 HMPE, 60 IN. EYE HOLE TO LINK
HMPE
RH-038
1.20
-0.05
46
6
THIMBLE, 3/8 ROPE
316
RT-38X
0.60
0.52
47
3
BOW SHACKLE, 3/8, WLL 2,000 LB
316
RS-38X
1.05
0.92
48
1
PEAR LINK, 5/8, WLL 4,000 LB
316
RL-58X
1.50
1.31
49
1
LASHING CORD, 1/4 POLYESTER
POLYESTER
RP-025
0.40
0.11
COMPLETE FRAME, ITEMS 1 TO 44
414.47
304.65
BRIDLE, ITEMS 45 TO 49
4.75
2.81
FRAME WITH BRIDLE
419.22
307.46
NO BUY ITEMS. EVERY LINE IS WITHIN THE AVAILABLE COLUMN OF THE STOCK LIST OF 5 MARCH 2026.
ITEM 15 IS AN ALLOWANCE; FILLER TAKEN AS A SHOP CONSUMABLE. WEIGHTS MATCH THE PARTS SHEET OF THE CALCULATION WORKBOOK.
TOTALS ARE OF UNROUNDED WEIGHTS. ADDING LINES 1 TO 44 AS PRINTED GIVES 414.47 AND 304.67.
3 LEGS, 60 EYE HOLE TO LINK,
77.9%%d FROM HORIZONTAL (60 MIN)
45
48
47
46
DECK
SILL, 6 HIGH
HOISTING ARRANGEMENT
LOOKING FORWARD, FRAME CLEARING THE SILL. SCALE 1:24



RADIUS NEEDED: 18 + 12 + 34.7
= 64.7 IN. = 5.39 FT
HOOK: 6 + 12 + 22.7 + 58.7 + 6
= 105.3 IN. (118 MAX)
```

## BF-2604\_RevA.pdf

[Open the file](output/BF-2604_RevA.pdf) · PDF, 2.0 MB

5 drawn or scanned pages (2,051 KB).
