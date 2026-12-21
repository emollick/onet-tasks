# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HR-3\_calculations.xlsx

[Open the file](output/HR-3_calculations.xlsx) · Excel workbook, 102 KB

**Sheet: Summary**

| HR-3 bottom frame: summary of checks |   |   |   |   |   |
|---|---|---|---|---|---|
| Every figure on this page is a live link to the sheet named beside it. Yellow cells with blue text are typed inputs; everything else in the book is a formula. Drawing set HR3-01 to HR3-08 carries the same dimensions. |   |   |   |   |   |
| Ref | Requirement or rule | HR-3 | Limit | Result | Where, and what it rests on |
| R1 | Factor against sliding, 1.30 m/s, full growth, any heading | 1.5414 | 1.5 | OK | Stability B. Friction from HR-2 itself, half its growth assumed on in April |
| R1 | Same, on the least favorable reading of HR-2 | 1.3384 | above 1 | OK, holds | Stability E. Holds, but below 1.5. This is the honest lower end |
| R1 | Factor against tipping | 6.4467 | 1.5 | OK | Stability C. Weight governs, width does not |
| R2 | Profiler head above bed, as built / settled, mm | 550 / 500 | 400 to 600 | OK | Geometry |
| R2 | Keep-clear cone, smallest margin, mm | 43.678 | above 0 | OK | Geometry C, growth on |
| R3 | CTD intake above bed, as built / settled, mm | 1050 / 1000 | 900 to 1,100 | OK | Geometry |
| R4 | Compass to nearest point of battery, mm | 447.481 | at least 400 | OK | Geometry D. No iron on the frame. Final proof is the calibration on the finished frame |
| R5 | Anode fitted against need for six months, lb | 8.0 / 1.3 | twice the need | OK | Corrosion and compass. About \$250 of consumables per turn-round, listed on Materials and cost |
| R6 | Pull to break out on the pop-up line, lb | 815.362 | 1500 | OK | Lifting F. No divers, no dragging |
| R6 | Tilt on line or hook, worst of four conditions, deg | 0.4992 | 2 (own target) | OK | Lifting G |
| R7, R8 | Expendable weights; lead | none | none | OK | No lead in the design. The pop-up float stays on its line |
| R9 | Materials, \$ | 4848.3 | 6000 | OK | Materials and cost. Includes a \$250 allowance for rope and trip hook not on the price list |
| KD-4 | Weight coming out of the water, lb | 1005.28 | 1015 | OK | Lifting C. All growth and mud on, and the pop-up canister counted although it comes aboard first |
| KD-4 | Hook radius to set, ft | 7.5 | rating 1,365 lb | OK | Lifting B. Furthest point of the frame, all the way round |
| KD-4 | Bridle leg angle, deg | 61.0757 | at least 45 | OK | Lifting D |
| KD-4 | Height, hook seat to underside, ft | 5.8059 | 7 | OK | Lifting E |
| SL-2609 | Bearing under heaviest foot, kPa | 13.8308 | 15 | OK | Stability D |
| P1 | Feet on centers, m | 1.38 | 2.4 wished | Not met | Options A. At 2.4 m the davit may lift 796 lb and the frame would come out at about 1,060 lb. 1.38 m is the widest that works, with a little left for building tolerance |
| P2 | Concrete ballast | no | wished | Not met | Options B. Loses over 40% of its weight in water; too heavy coming out |
| P3 | Re-use of HR-2 plates | no | wished | Not met | Galvanized steel. They pull the compass |
| Assumptions to confirm |   |   |   |   |   |
| • | Growth on HR-2 in April was about half of what came up in June (Inputs). Everything about sliding rests on this and on Dana's traced area. |   |   |   |   |
| • | Profiler clamp bands are taken 100 and 300 mm above the base of the housing; the guide does not say. Clamp tabs are slotted ±20 mm. Measure s/n 2217 before cutting. |   |   |   |   |
| • | Pop-up line leaves the canister through a closed 40 mm eye, so a pull on it would come on the canister. The canister therefore sits in a cradle and lifts out; see HR3-04. Check on the real PR-30. |   |   |   |   |
| • | Kestrel has, or can borrow, about 25 m of lowering line and a trip hook rated 1,500 lb. KD-4 does not say how much wire the davit carries. |   |   |   |   |
| • | Davit certificate runs out 12 March 2027. December is covered; the June 2027 recovery is not until it is renewed. |   |   |   |   |

**Sheet: Inputs**

| Inputs and where each one comes from |   |   |   |   |
|---|---|---|---|---|
| Change a yellow cell and the whole book follows. Short names in the last column are the names used in formulas. Coordinates: origin at the center of the triangle, x along rail B-C toward C, y toward foot A, z up from the underside of the feet. |   |   |   |   |
| Site and design conditions |   |   |   |   |
| Input | Value | Unit | Source | Name |
| Seawater density | 1025 | kg/m³ | Requirements MRI-HEP-26-114 v2, section 2; SL-2609 section 5 says it is on the safe side | rho |
| Design current, averaged over the depth | 1.3 | m/s | Requirements section 2. Can come at any point in a deployment | U\_des |
| Depth used for the velocity profile | 14 | m | Requirements section 2, MLLW. Low water gives the faster water near the bed | h\_water |
| Growth thickness at end of deployment | 15 | mm | Requirements section 2 | t\_gr |
| Growth wet density | 1200 | kg/m³ | Requirements section 2 | rho\_gr |
| Required factor of safety, sliding and tipping | 1.5 |   | Requirements R1 | FS\_req |
| Drag coefficient, used for HR-2 and HR-3 alike | 1.2 |   | Usual value for rough pipe and cylinders. It cancels: friction is worked back from HR-2 with the same value (see Stability, last table) | Cdrag |
| Gravity | 9.81 | m/s² | Standard | grav |
| Pounds per kilogram | 2.2046 | lb/kg | Standard | lbkg |
| HR-2 as recovered |   |   |   |   |
| Solid area broadside, growth on | 0.55 | m² | Trip report 26-031 page 2, traced off the recovery photos | A\_hr2 |
| Height of the middle of that area | 0.4 | m | Trip report 26-031 page 2 | z\_hr2 |
| Weight in water, going out (clean) | 164 | lb | Trip report 26-031, weights table | W2\_out |
| Weight in water, coming in (growth on) | 176 | lb | Trip report 26-031, weights table | W2\_in |
| Weight in air, going out | 220 | lb | Trip report 26-031, weights table | W2a\_out |
| Weight in air, coming in (growth and mud) | 306 | lb | Trip report 26-031, weights table | W2a\_in |
| Feet on centers | 1250 | mm | Trip report 26-031, sketch | S\_hr2 |
| Share of the growth present when it moved (17 to 19 April) | 0.5 |   | JUDGEMENT. Trip report says only that the frame was "somewhere in between". Both area and weight are taken at this share | g\_share |
| Bed |   |   |   |   |
| Friction, rusted steel on washed and recompacted SAND | 0.445 |   | SL-2609 section 3. Not used for design: it was run on the sand below, and the feet stand in the 60 to 80 mm of silt on top, which was too soft to test | mu\_sand |
| Allowable bearing pressure | 15 | kPa | SL-2609 section 4 | q\_allow |
| Settlement at that pressure, up to | 50 | mm | SL-2609 section 4 | settle |
| Pull-out suction over solid pad area | 4 | kPa | SL-2609 section 4 | q\_suct |
| Boat |   |   |   |   |
| Fender outside face from davit pedestal | 3.5 | ft | KD-4 rule 3c | r\_fender |
| Clearance, load to fender | 9 | in | KD-4 rule 3c | c\_fender |
| Hook block and pennant | 35 | lb | KD-4 rule 3a | W\_hook |
| Water-surface factor on weight in air | 1.3 |   | KD-4 rule 3b | k\_dyn |
| Hook above rail cap, maximum | 8 | ft | KD-4 rule 3d | h\_hook |
| Underside of load above rail cap, minimum | 1 | ft | KD-4 rule 3d | h\_rail |
| Flattest bridle leg allowed | 45 | deg | KD-4 rule 3e | ang\_min |
| Capstan limit | 1500 | lb | M. Schultz, 8 October 2026 | cap\_lim |
| Pop-up line breaking strength, 10 mm | 5200 | lb | Instrument schedule rev C, I-4 | P\_line |
| Deck load limit | 150 | lb/ft² | KD-4 section 4 | q\_deck |
| Mud that comes up with the frame | 10 | lb | ASSUMED. HR-2 came in about 4 lb heavier in air than its growth explains (see HR-2 evidence); rounded up | W\_mud |
| Material densities |   |   |   |   |
| 316L stainless steel | 8000 | kg/m³ | Standard | d\_ss |
| Acetal | 1410 | kg/m³ | Standard | d\_ac |
| UHMW polyethylene | 940 | kg/m³ | Standard | d\_pe |
| Neoprene | 1250 | kg/m³ | Standard | d\_ne |
| Aluminum anode alloy | 2750 | kg/m³ | Standard | d\_al |
| Concrete, cured | 2350 | kg/m³ | Price list, B-251 | d\_con |
| Lead | 11340 | kg/m³ | Standard | d\_pb |
| Frame sizes (drawings HR3-01 and HR3-02) |   |   |   |   |
| Feet on centers | 1380 | mm | DESIGN CHOICE. Widest triangle that stays inside the 7.5 ft hook radius; see Options | S\_ft |
| Foot disc diameter (12 in) | 304.8 | mm | B-211 and B-212 | D\_ft |
| Foot stack: two 2 in discs and one 1 in disc | 127 | mm | 2 + 2 + 1 in | H\_ft |
| Rail pipe outside diameter (1-1/2 in) | 48.3 | mm | P-103, 1.900 in | OD\_r |
| Upright pipe outside diameter (1 in) | 33.4 | mm | P-101, 1.315 in | OD\_u |
| Rail length, square cut | 1280 | mm | Stops 50 mm short of each foot center so the two pipes clear | L\_rail |
| Profiler head above underside of feet | 550 | mm | R2 is 500 ± 100. Set high so it ends at 500 after 50 mm of settlement | z\_head |
| CTD intake above underside of feet | 1050 | mm | R3 is 1,000 ± 100. Same reasoning | z\_ctd |

**Sheet: HR-2 evidence**

| What HR-2 tells us: it slid, it did not tip, and that gives us the friction of the real river bed |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| HR-2 was a full-scale friction test. It held at one current and moved at a slightly higher one; the drag at that moment divided by its weight in water is the friction it had. Source rows are on sheets HR-2 log and Transect. |   |   |   |   |   |   |
| A. When it moved |   |   |   |   |   |   |
| Event | Time, UTC | Depth-mean current, m/s | Heading, deg | Tilt, deg | Heading change, deg | Reading |
| Fastest water before any movement (full file) | 2025-11-15 18:00 | 1.15 | 212.2 | 3 |   | No movement. Value typed from the full file; frame clean, four days in |
| Fastest slack-to-slack ebb the day before | 2026-04-16 04:30 | 1.136 | 212.5 | 3 | 0.2 | No movement |
| FIRST MOVEMENT | 2026-04-17 05:00 | 1.171 | 223.4 | 3.7202 | 11 | Heading jumps, tilt changes less than 1 deg |
| Same ebb, half an hour later | 2026-04-17 05:30 | 1.179 | 227.9 | 3.7202 | 4.5 | Still turning |
| Second movement | 2026-04-18 06:00 | 1.211 | 237.1 | 4.1037 | 9 | Turns again |
| Same ebb, half an hour later | 2026-04-18 06:30 | 1.187 | 240.5 | 3.9205 | 3.4 | Still turning |
| Third movement | 2026-04-19 07:00 | 1.206 | 248 | 4.046 | 7.6 | Last turn. Nothing moves after this, no ebb reaches 1.17 m/s again |
| Day after | 2026-04-20 12:00 | 0.432 | 248.8 | 4.5343 | 0.8 | Upright and steady |
| Current that moved it |   | 1.171 |   |   |   | Used below. It held at 1.150 in November, at 1.148 on 18 April and at 1.167 on 19 April, so the threshold is tight |
| Largest tilt, 11 Nov to 5 June 13:30 UTC (full file) |   |   |   | 4.7 |   | Typed from the full file. It sat within 5 deg of level for the whole deployment |
| Tilt at 5 June 14:00 UTC (10:00 local) |   |   |   | 83.3694 |   | First record on its side. The grapple took hold at 09:52 local. Dragging tipped it, the river did not |
| Distance and bearing moved, November to June | 19 m | 204° true |   |   |   | Trip report 26-031. The ebb runs to 206° true |
| B. Velocity profile near the bed, from the ship transect |   |   |   |   |   |   |
| Height above bed, m | Mean speed, m/s | ln(height) | Fit, m/s | Difference, m/s |   | Reading |
| 1.5 | 0.8407 | 0.4055 | 0.8436 | -0.0029 |   | Speed grows with the logarithm of height, as it should over a flat bed |
| 2 | 0.8765 | 0.6931 | 0.8769 | -0.0004 |   | The bed friction layer means the frame sees much less than the depth average |
| 2.5 | 0.9034 | 0.9163 | 0.9027 | 0.0007 |   |   |
| 3 | 0.924 | 1.0986 | 0.9238 | 0.0002 |   |   |
| 3.5 | 0.9442 | 1.2528 | 0.9417 | 0.0025 |   |   |
| 4 | 0.9585 | 1.3863 | 0.9571 | 0.0014 |   |   |
| 4.5 | 0.9712 | 1.5041 | 0.9708 | 0.0004 |   |   |
| 5 | 0.984 | 1.6094 | 0.983 | 0.001 |   |   |
| 5.5 | 0.9942 | 1.7047 | 0.994 | 0.0002 |   |   |
| 6 | 1.012 | 1.7918 | 1.0041 | 0.0079 |   |   |
| 6.5 | 1.014 | 1.8718 | 1.0133 | 0.0007 |   |   |
| 7 | 1.017 | 1.9459 | 1.0219 | -0.0049 |   |   |
| 7.5 | 1.0195 | 2.0149 | 1.0299 | -0.0104 |   |   |
| 8 | 1.0434 | 2.0794 | 1.0374 | 0.006 |   |   |
| 8.5 | 1.0446 | 2.1401 | 1.0444 | 0.0002 |   |   |
| 9 | 1.054 | 2.1972 | 1.051 | 0.003 |   |   |
| 9.5 | 1.0491 | 2.2513 | 1.0573 | -0.0082 |   |   |
| 10 | 1.0658 | 2.3026 | 1.0632 | 0.0026 |   |   |
| 10.5 | 1.0651 | 2.3514 | 1.0688 | -0.0038 |   |   |
| 11 | 1.0693 | 2.3979 | 1.0742 | -0.005 |   |   |
| 11.5 | 1.087 | 2.4423 | 1.0794 | 0.0076 |   |   |
| 12 | 1.083 | 2.4849 | 1.0843 | -0.0013 |   |   |
| 12.5 | 1.0906 | 2.5257 | 1.089 | 0.0016 |   |   |
| 13 | 1.0945 | 2.5649 | 1.0936 | 0.0009 |   |   |
| Slope of speed on ln(height) | 0.1157 |   |   |   |   |   |
| Intercept | 0.7967 |   |   |   |   |   |
| Roughness height z0, m | 0.001 |   |   |   |   | Speed at height z / depth mean = ln(z/z0) / (ln(h/z0) - 1) |
| Check: predicted ratio at 1.62 m (HR-2 first bin) | 0.8643 | 0.864 |   |   |   | Column C is the mean ratio measured by HR-2 itself over the full file. The two agree |
| Ratio at 0.40 m (middle of HR-2) | 0.7001 |   |   |   |   |   |
| C. HR-2 solid area rebuilt from its sizes, to test the counting method |   |   |   |   |   |   |
| Part | Width clean, m | Height clean, m | Clean, m² | Half growth, m² | Full growth, m² | Basis |
| Three feet side by side | 0.54 | 0.06 | 0.0324 | 0.0351 | 0.0378 | Plates about 180 mm dia x 60 mm, scaled from the sketch (25 lb each checks) |
| Base rails, counted once | 1.25 | 0.0483 | 0.0604 | 0.0791 | 0.0979 | 1-1/2 in pipe, far rails hidden |
| Three legs | 0.0483 | 3.065 | 0.148 | 0.194 | 0.24 | 1-1/2 in pipe, 0.86 m rise, leaning |
| Profiler | 0.19 | 0.4 | 0.076 | 0.0835 | 0.0913 | Instrument schedule |
| CTD | 0.1 | 0.55 | 0.055 | 0.065 | 0.0754 | Instrument schedule |
| Cables | 0.02 | 1 | 0.02 | 0.02 | 0.02 | Instrument schedule, I-6 |
| Total |   |   | 0.3918 | 0.4768 | 0.5624 | Full growth agrees with the 0.55 m² Dana traced, so the same counting is used for HR-3 |
| D. Friction HR-2 had when it let go |   |   |   |   |   |   |
| Reading of the growth in April | Area, m² | Weight in water, lb | Drag at slip, N | Friction = drag / weight |   | Comment |
| All of it there | 0.55 | 176 | 227.365 | 0.2903 |   | June area and June weight |
| Share set on Inputs (half) | 0.4666 | 170 | 192.888 | 0.255 |   | Reading taken for design |

… (14 more rows in the original file)

**Sheet: Geometry**

| Geometry and clearances |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Positions are typed on this sheet (yellow) and drawn on HR3-01. Distances are computed. |   |   |   |   |   |   |
| A. Frame |   |   |   |   |   |   |
| Center of triangle to foot center | 796.743 | mm |   |   |   | Equilateral triangle |
| Center of triangle to side (tipping arm) | 398.372 | mm |   |   |   |   |
| Rail centerline above underside of feet | 151.15 | mm |   |   |   | Pipe sits on top of the 1 in disc |
| Underside of rails above bed, settled and grown | 62 | mm |   |   |   | Rails stay clear of the bed. HR-2 was polished along its rails, so it had sunk onto them |
| Cross rail position y | -100 | mm |   |   |   | Carries profiler upright U1 and the canister cradle |
| Cross rail center to center | 1035.47 | mm |   |   |   | Between rails A-B and A-C |
| B. Positions, mm |   |   |   |   |   |   |
| Item | x | y | z bottom | z top | Diameter | Note |
| I-1 profiler | 0 | -249.186 | 150 | 550 | 190 | Midway between its two uprights |
| I-2 battery canister (axis along rail A-C) | 345 | 199.186 | 198 | 398 | 200 | Over the middle of rail A-C, on the saddles. Axis at z 298 |
| I-3 CTD | -630 | -398.372 | 500 | 1050 | 100 | Over foot B |
| I-4 pop-up canister | -153 | 135 | 89 | 669 | 310 | Near the center, open sky above |
| I-5 pinger, lying along rail B-C | -300 | -340.722 | 123.65 | 178.65 | 55 | At rail height, inside of the rail, nothing over it |
| CTD post, 1 in pipe | -525 | -398.372 | 175.3 | 850 | 33.4 | On rail B-C |
| Profiler upright U1 | 0 | -100 | 175.3 | 490 | 33.4 | On the cross rail |
| Profiler upright U2 | 0 | -398.372 | 175.3 | 490 | 33.4 | On rail B-C |
| C. Keep-clear cone (guide 4.2): 40 deg from the edge of the 200 mm head |   |   |   |   |   |   |
| Item that stands above the head | Top, mm | Cone radius there | Distance to near face | Less growth | Margin, mm | Result |
| CTD | 1050 | 519.55 | 597.423 | 582.423 | 62.8731 | OK, outside the cone |
| CTD post | 850 | 351.73 | 529.085 | 514.085 | 162.355 | OK, outside the cone |
| Pop-up canister | 669 | 199.853 | 258.531 | 243.531 | 43.678 | OK, outside the cone |
| Everything else (uprights, saddles, battery, stowed bridle) tops out below the head | 490 |   |   |   |   | OK, below the head |
| Smallest cone margin | 43.678 |   |   |   |   |   |
| D. Compass and intake |   |   |   |   |   |   |
| Compass height (90 mm below head) | 460 |   |   |   |   |   |
| Compass to battery axis, across | 522.965 |   |   |   |   | Square to rail A-C; the nearest point falls within the length of the canister |
| Compass to nearest point of battery canister | 447.481 | mm |   |   |   | OK, guide 5.3 asks for 400 |
| Compass to nearest point of pop-up canister | 258.531 |   |   |   |   | No rule in the guide for this one. To be checked with a hand compass when it arrives |
| CTD intake to nearest solid (top of post) | 218.625 |   |   |   |   | OK, schedule asks for 100 all round |
| Profiler plug: underside of right-angle plug above bed, settled | 40 |   |   |   |   | Right-angle plug needs 60 mm (guide section 6) |
| E. Lift points |   |   |   |   |   |   |
| Pad eyes from foot center | 115 | mm |   |   |   | On the 1 in top disc |
| Bridle eye angle off the outward line | 118 | deg |   |   |   | Same turn at every corner, so all three legs are equal |
| Deployment eye angle off the outward line | 85 | deg |   |   |   |   |
| Bridle eye from center of triangle | 749.663 | mm |   |   |   | Cosine rule |
| Deployment eye from center of triangle | 814.86 | mm |   |   |   |   |
| Eye hole above underside of feet | 159 | mm |   |   |   | H-513 hole center taken 32 mm above the disc |
| Leg, pin to pin: 1,450 mm sling and two shackles at 50 mm | 1550 | mm |   |   |   | Sling length is within the 6 ft in the price list |
| Height of bridle apex above underside of feet | 1515.65 | mm |   |   |   |   |
| Hook seat in upper ring above underside of feet | 1769.65 | mm |   |   |   | 4 in ring, shackle, 4 in ring |
| Closest approach of any taut leg to an instrument | 124 | mm |   |   |   | CTD to deployment leg B, from a 3-D check of all six legs against all instruments (typed) |

**Sheet: Weights**

| Weights, center of gravity and growth |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One line per item. Weight in water = weight in air x (1 - seawater density / material density); pipes are drilled and flood. Growth is the volume of a 15 mm layer on the outside wetted surface. Weights in lb because the boat works in lb. x, y, z in mm. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Description | Code | Quantity | Unit | lb per unit | In air, lb | Material density, kg/m³ | In water, lb | x | y | z | Growth volume, m³ | Growth in air, lb | Growth in water, lb | Basis of quantity and growth surface |
| Frame and ballast |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1 | Foot discs, 12 x 2 in | B-212 | 6 | each | 66 | 396 | 8000 | 345.262 | 0 | 0 | 50.8 | 0.0046 | 12.152 | 1.7722 | Two per foot. Growth on the rim |
| 2 | Top disc, 12 x 1 in | B-211 | 3 | each | 33 | 99 | 8000 | 86.3156 | 0 | 0 | 114.3 | 0.0044 | 11.7246 | 1.7098 | One per foot, part of the weldment. Growth on rim and top |
| 3 | Base rails, 1-1/2 in pipe | P-103 | 12.5984 | ft | 2.75 | 34.6457 | 8000 | 30.2067 | 0 | 0 | 151.15 | 0.0115 | 30.3034 | 4.4192 | Three at 1,280 mm |
| 4 | Cross rail, 1-1/2 in pipe | P-103 | 3.2387 | ft | 2.75 | 8.9066 | 8000 | 7.7654 | 0 | -100 | 151.15 | 0.0029 | 7.7903 | 1.1361 | 1,065 mm blank; mean length after coping about 987 mm |
| 5 | CTD post, 1 in pipe | P-101 | 2.2146 | ft | 1.7 | 3.7648 | 8000 | 3.2824 | -525 | -398.372 | 512 | 0.0015 | 4.0729 | 0.594 | 675 mm |
| 6 | Profiler uprights, 1 in pipe | P-101 | 2.0669 | ft | 1.7 | 3.5138 | 8000 | 3.0636 | 0 | -249.186 | 332 | 0.0014 | 3.8014 | 0.5544 | Two at 315 mm |
| 7 | Profiler clamp tabs, 1/4 in plate | B-201 | 0.1279 | sq ft | 10.5 | 1.3427 | 8000 | 1.1707 | 0 | -249.186 | 350 | 0.0004 | 0.9429 | 0.1375 | Four at 33 x 90 mm |
| 8 | Profiler clamps, acetal | D-301 | 1 | sq ft | 3.7 | 3.7 | 1410 | 1.0103 | 0 | -249.186 | 350 | 0.0009 | 2.381 | 0.3472 | Net of bore, two sets, two layers |
| 9 | Battery saddle plates, 1/4 in | B-201 | 0.3875 | sq ft | 10.5 | 4.0688 | 8000 | 3.5475 | 345 | 199.186 | 178 | 0.0011 | 2.8572 | 0.4167 | Two at 300 x 60 mm |
| 10 | Battery saddles, acetal | D-301 | 1.4 | sq ft | 3.7 | 5.18 | 1410 | 1.4144 | 345 | 199.186 | 298 | 0.0012 | 3.1747 | 0.463 | Net of bore, two sets, two layers |
| 11 | CTD and pinger clamps, acetal | D-301 | 0.7 | sq ft | 3.7 | 2.59 | 1410 | 0.7072 | -550 | -398.372 | 560 | 0.0006 | 1.5873 | 0.2315 | Two CTD sets, two pinger sets |
| 13 | Canister guide plate, 1/4 in | B-201 | 0.6 | sq ft | 10.5 | 6.3 | 8000 | 5.4928 | -153 | 135 | 178 | 0.0016 | 4.3651 | 0.6366 | Ring 340 bore with lugs to rail A-B and the cross rail |
| 14 | Canister brackets, three, 1/4 in | B-201 | 0.22 | sq ft | 10.5 | 2.31 | 8000 | 2.014 | -153 | 135 | 110 | 0.0006 | 1.5873 | 0.2315 | Three at 40 x 165 mm, bent to a J |
| 15 | Canister seat and rub blocks, UHMW | D-302 | 0.4 | sq ft | 2.5 | 1 | 940 | -0.0904 | -153 | 135 | 100 | 0.0001 | 0.3968 | 0.0579 | Three seat pads and three rub blocks |
| 16 | Canister hold-down collar, acetal | D-301 | 0.55 | sq ft | 3.7 | 2.035 | 1410 | 0.5557 | -153 | 135 | 412 | 0.0006 | 1.5873 | 0.2315 | Split ring 317 x 365 mm, two layers |
| 19 | Anodes, Al-Zn-In | A-402 | 4 | each | 2 | 8 | 2750 | 5.0182 | 0 | 0 | 151.15 | 0.0024 | 6.3493 | 0.9259 | One near each foot, one on the cross rail |
| 20 | Foot bolts, 1/2-13 x 5 in | H-501 | 9 | set | 0.4 | 3.6 | 8000 | 3.1387 | 0 | 0 | 76 | 0.0001 | 0.1587 | 0.0231 | Three per foot |
| 21 | Clamp bolts, 3/8-16 x 3 in | H-502 | 38 | set | 0.16 | 6.08 | 8000 | 5.301 | 0 | -50 | 300 | 0.0003 | 0.7937 | 0.1157 | Count on Materials and cost |
| 25 | End caps, neoprene, shock cord, hooks, weld |   | 1 | lot | 6 | 6 | 8000 | 5.2313 | 0 | 0 | 200 | 0.0008 | 1.9842 | 0.2894 | Estimate |
| Bridle that stays on the frame |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 17 | Pad eyes, 316L | H-513 | 6 | each | 0.9 | 5.4 | 8000 | 4.7081 | 0 | 0 | 145 | 0.0009 | 2.381 | 0.3472 | Two per foot: one for the bridle, one for the deployment sling |
| 22 | Bridle legs, 316 wire rope | H-522 | 3 | each | 1.4 | 4.2 | 8000 | 3.6619 | 0 | 150 | 200 | 0.0047 | 12.4731 | 1.819 | Stowed position used for z |
| 23 | Shackles, 1/2 in 316 | H-511 | 11 | each | 0.8 | 8.8 | 8000 | 7.6725 | 0 | 300 | 170 | 0.0014 | 3.5715 | 0.5208 | Eight in the bridle, three for the deployment sling to run through |
| 24 | Master rings | H-523 | 2 | each | 1.1 | 2.2 | 8000 | 1.9181 | 0 | 740 | 145 | 0.0006 | 1.5873 | 0.2315 | Bridle ring and pick-up ring, stowed on foot A |
| Instruments (weights from schedule rev C, both columns typed in kg) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   | In air, lb | In air, kg | In water, lb | x | y | z | Growth volume, m³ | Growth in air, lb | Growth in water, lb | In water, kg, and growth surface |
| I-1 | Meridian 600 profiler |   | 3.4 | kg wet |   | 33.0693 | 15 | 7.4957 | 0 | -249.186 | 350 | 0.0043 | 11.3479 | 1.6549 | Weight in water typed in column D. Side and bottom; faces kept clean |
| I-2 | Battery canister BC-12 |   | 9.5 | kg wet |   | 65.0363 | 29.5 | 20.9439 | 345 | 199.186 | 298 | 0.0072 | 19.1117 | 2.7871 | Side and both ends |
| I-3 | CTD with turbidity |   | 1.3 | kg wet |   | 11.464 | 5.2 | 2.866 | -630 | -398.372 | 775 | 0.0032 | 8.5086 | 1.2408 | Side and both ends |
| I-4 | Pop-up canister PR-30, float in |   | -3.5 | kg wet |   | 59.5247 | 27 | -7.7162 | -153 | 135 | 379 | 0.0111 | 29.4903 | 4.3007 | Side and both ends. Floats until released |
| I-5 | Locator pinger |   | 0.6 | kg wet |   | 3.0865 | 1.4 | 1.3228 | -300 | -340.722 | 151 | 0.0008 | 2.0212 | 0.2948 | Side and both ends |
| I-6 | Cables and clamps |   | 1.5 | kg wet |   | 6.6139 | 3 | 3.3069 | 0 | -100 | 200 | 0.0035 | 9.3501 | 1.3636 | Taken as 3 m of 10 mm cable not already lying under growth |
| Totals by condition |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Condition |   |   |   |   | Weight, lb | Weight, N |   | CG x | CG y | CG z | CG off center |   |   | What is in it |
|   | Empty canister in water after the float has left |   |   |   |   | 15.4323 |   |   |   |   |   |   |   |   | Instrument schedule note: 7 kg |
|   | 1. Going out, in air, clean |   |   |   |   | 797.432 | 3548.37 |   | 4.0005 | 11.1906 | 151.787 | 11.8841 |   |   | Frame, ballast, stowed bridle, instruments. Deployment sling is added on Lifting |
|   | 2. On the bottom, in water, clean |   |   |   |   | 556.587 | 2476.67 |   | 8.2353 | 3.1196 | 99.0457 | 8.8064 |   |   | Used for sliding and tipping. Growth weight is left out, which is on the safe side |
|   | 3. On the bottom, in water, growth on |   |   |   |   | 585.441 | 2605.06 |   | 6.3274 | 3.3364 | 106.896 | 7.1532 |   |   | Used for bearing |
|   | 4. On the pop-up line, in water, growth on, float gone |   |   |   |   | 618.589 | 2752.57 |   | 0.2629 | 8.2095 | 115.351 | 8.2137 |   |   | Mud counted at its weight in air |
|   | 5. Coming out of the water, in air, growth and mud on |   |   |   |   | 1005.28 | 4473.26 |   | -2.8249 | 10.3568 | 171.247 | 10.7351 |   |   | Pop-up canister counted full although its float and 45 m of line are already aboard |
|   | Growth in air, total |   |   |   |   | 197.853 |   |   |   |   |   |   |   |   |   |
|   | 316L in discs, total |   |   |   |   | 495 |   |   |   |   |   |   |   |   |   |

**Sheet: Stability**

| Drag, sliding, tipping and bearing |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Solid area is counted the way Dana traced HR-2: rails once (the far ones sit behind the near one), everything above the rails at its full broadside with no credit for one part hiding another. That makes one figure that covers every heading. |   |   |   |   |   |   |   |   |   |
| A. Solid area and drag at the design current (worst case over all headings) |   |   |   |   |   |   |   |   |   |
| Part | Width, clean, m | Height, clean, m | Width, grown, m | Height, grown, m | Mid-height, m | Speed there, m/s | Drag, grown, N | Moment about bed, N·m | How it is counted |
| Three feet side by side | 0.9144 | 0.127 | 1.0044 | 0.127 | 0.0635 | 0.6294 | 31.0801 | 1.9736 | Turned so none hides another |
| Base rails and cross rail, once | 1.38 | 0.0483 | 1.38 | 0.0783 | 0.1512 | 0.7617 | 38.5579 | 5.828 | Far rails sit behind the near one |
| Profiler above the rails | 0.19 | 0.3747 | 0.22 | 0.3747 | 0.3626 | 0.8952 | 40.6305 | 14.7346 | Faces kept clean |
| Battery canister, broadside | 0.62 | 0.2 | 0.65 | 0.23 | 0.298 | 0.8653 | 68.8381 | 20.5138 | Full length, whatever the heading |
| CTD | 0.1 | 0.55 | 0.13 | 0.58 | 0.775 | 1.0111 | 47.4043 | 36.7384 |   |
| CTD post | 0.0334 | 0.6747 | 0.0634 | 0.6747 | 0.5127 | 0.948 | 23.6443 | 12.1212 |   |
| Pop-up canister above the rails | 0.31 | 0.4937 | 0.34 | 0.5087 | 0.4222 | 0.9184 | 89.7193 | 37.875 |   |
| Pop-up canister and brackets below the rails | 0.33 | 0.05 | 0.36 | 0.05 | 0.1 | 0.6987 | 5.4043 | 0.5404 | The part seen between bed and rail |
| Two profiler uprights | 0.0668 | 0.3147 | 0.1268 | 0.3147 | 0.3327 | 0.8821 | 19.0935 | 6.3515 |   |
| Profiler clamps beyond housing and uprights | 0.11 | 0.051 | 0.11 | 0.111 | 0.35 | 0.8898 | 5.9455 | 2.0809 | Two levels |
| Battery saddles above and below canister | 0.051 | 0.1 | 0.111 | 0.115 | 0.36 | 0.8941 | 6.276 | 2.2593 | Two, 25 mm wide |
| Canister hold-down collar beyond shell | 0.07 | 0.025 | 0.07 | 0.055 | 0.412 | 0.9147 | 1.981 | 0.8162 |   |
| Cables | 0.02 | 1 | 0.02 | 1 | 0.3 | 0.8663 | 9.2308 | 2.7693 | 0.02 m² from the schedule |
| Bridle leg C where it crosses the battery | 0.5 | 0.008 | 0.5 | 0.038 | 0.43 | 0.9212 | 9.9164 | 4.264 | 0.5 m of wire on the saddle caps. The rest of the bridle, pinger and anodes lie at rail height, inside the rail band |
| Pad eyes, shackles, edges | 0.01 | 1 | 0.01 | 1 | 0.2 | 0.8044 | 3.9799 | 0.796 | Allowance |
| Total | 0.6925 | m² clean | 0.8944 | m² grown | 0.3726 | m, height of push | 401.702 | 149.662 | An independent silhouette model turned through 24 headings gives less than this at every heading (see section E) |
| Drag with the frame clean, N |   |   |   |   |   |   | 307.143 |   |   |
| B. Sliding (R1) |   |   |   |   |   |   |   |   |   |
| Weight in water, clean | 2476.67 | N | Weights, condition 2 |   |   |   |   |   |   |
| Friction used | 0.25 |   | HR-2 evidence, section D |   |   |   |   |   |   |
| Resistance | 619.168 | N | Friction x weight. Width of base does not appear in it |   |   |   |   |   |   |
| FACTOR AGAINST SLIDING | 1.5414 |   | Grown drag, clean weight |   |   |   |   |   |   |
| Result | OK |   | R1 asks for 1.5 |   |   |   |   |   |   |
| Depth-mean current at which it would start to move | 1.614 | m/s | Drag goes as the square of the speed |   |   |   |   |   |   |
| C. Tipping (R1) |   |   |   |   |   |   |   |   |   |
| Arm from center of gravity to nearest side | 0.3896 | m | Center to side, less the full offset of the center of gravity. Taken to the line of foot centers, not their outer edge |   |   |   |   |   |   |
| Holding moment | 964.825 | N·m |   |   |   |   |   |   |   |
| FACTOR AGAINST TIPPING | 6.4467 |   | Flow square to a side, the worst heading |   |   |   |   |   |   |
| Result | OK |   | R1 asks for 1.5 |   |   |   |   |   |   |
| Friction that would be needed before it could tip | 1.0456 |   | More than any river bed gives. It will always slide first, so weight governs, not width |   |   |   |   |   |   |
| D. Bearing and settlement |   |   |   |   |   |   |   |   |   |
| Area of three feet | 0.2189 | m² | Solid 12 in discs |   |   |   |   |   |   |
| Heaviest foot | 1009.17 | N | A third of the grown weight, adjusted for the offset of the center of gravity, plus the overturning share with the flow toward that foot |   |   |   |   |   |   |
| Pressure under it | 13.8308 | kPa |   |   |   |   |   |   |   |
| Result | OK |   | Laboratory limit 15 kPa including overturning. Settlement up to 50 mm, allowed for in the heights |   |   |   |   |   |   |
| E. How far the answer depends on what we assumed |   |   |   |   |   |   |   |   |   |
| Case | Friction | Drag, N | Weight in water, N | Factor on sliding | What it shows |   |   |   |   |
| Design case | 0.25 | 401.702 | 2476.67 | 1.5414 | Grown drag, clean weight |   |   |   |   |
| Design friction, weight of the growth counted too | 0.25 | 401.702 | 2605.06 | 1.6213 |   |   |   |   |   |
| HR-2 had no growth when it slid (least favorable) | 0.2171 | 401.702 | 2476.67 | 1.3384 | Still holds, with less in hand than R1 asks |   |   |   |   |
| HR-2 had all its growth when it slid | 0.2903 | 401.702 | 2476.67 | 1.79 |   |   |   |   |   |
| Design friction, frame clean | 0.25 | 307.143 | 2476.67 | 2.0159 | First weeks of a deployment |   |   |   |   |
| Laboratory friction on sand | 0.445 | 401.702 | 2476.67 | 2.7436 | Not relied on |   |   |   |   |
| Silhouette model, worst of 24 headings (drag typed in) | 0.25 | 314 | 2476.67 | 1.9719 | Cross-check, computed outside this book by turning a solid outline through 24 headings. The same model gives HR-2 0.45 to 0.48 m² where Dana traced 0.55, so it reads low and the table above is used |   |   |   |   |
| Drag coefficient: with 1.0 or 1.4 in place of 1.2 the friction worked back from HR-2 moves in the same proportion and the factor on sliding stays the same, apart from the rounding of the design friction. Try it on Inputs. |   |   |   |   |   |   |   |   |   |

**Sheet: Lifting**

| Davit, bridle, pop-up line and the way it hangs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| KD-4 rev 6 rules applied line by line, plus the three points in Marvin Schultz's message of 8 October. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Davit rating table (KD-4 section 2) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hook radius, ft |   |   |   |   | Table runs to the right, columns H to P | 6 | 6.5 | 7 | 7.5 | 8 | 8.5 | 9 | 9.5 | 10 |
| Rated load, lb |   |   |   |   | Between radii the next longer radius is used, no interpolation | 1700 | 1570 | 1460 | 1365 | 1280 | 1205 | 1140 | 1080 | 1025 |
| What may come out of the water: rated / 1.3 - 35, lb |   |   |   |   |   | 1272.69 | 1172.69 | 1088.08 | 1015 | 949.615 | 891.923 | 841.923 | 795.769 | 753.462 |
| B. Hook radius needed |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hook line to outer edge of a foot | 964.143 | mm |   |   | Furthest point all the way round, growth on, because it will turn (M. Schultz, point 1) |   |   |   |   |   |   |   |   |   |
| Shift of the feet as the center of gravity swings under the hook | 13.2067 | mm |   |   | Apex height x tangent of the tilt in section G, larger of the two lifts in air |   |   |   |   |   |   |   |   |   |
| Furthest point from the hook | 977.35 | mm |   |   |   |   |   |   |   |   |   |   |   |   |
| Hook radius needed | 7.4565 | ft |   |   | 3.5 ft fender + 9 in clear + reach |   |   |   |   |   |   |   |   |   |
| Hook radius to set (next in table) | 7.5 | ft |   |   |   |   |   |   |   |   |   |   |   |   |
| Rated load there | 1365 | lb |   |   |   |   |   |   |   |   |   |   |   |   |
| May weigh as it comes out of the water | 1015 | lb |   |   | KD-4 rule 3b |   |   |   |   |   |   |   |   |   |
| C. Davit load against that limit |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Deployment sling and trip hook | 12 | lb |   |   | Ring, trip hook, three rope legs, shackle. Estimate |   |   |   |   |   |   |   |   |   |
| Going out: frame clean, with sling | 809.432 | lb |   |   | Weights, condition 1 |   |   |   |   |   |   |   |   |   |
| Coming in: growth and mud on, bridle on | 1005.28 | lb |   |   | Weights, condition 5 |   |   |   |   |   |   |   |   |   |
| Margin, coming in | 9.7154 | lb |   |   |   |   |   |   |   |   |   |   |   |   |
| Result | OK |   |   |   | Both lifts on the davit at the radius above |   |   |   |   |   |   |   |   |   |
| Margin as a share of the limit | 0.0096 |   |   |   | Thin, so see the next line |   |   |   |   |   |   |   |   |   |
| Margin with the pop-up canister aboard first, as planned | 98.7304 | lb |   |   | The canister comes up the line ahead of the frame and is handed aboard (HR3-07). The check above counts it anyway |   |   |   |   |   |   |   |   |   |
| D. Bridle |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Leg angle above horizontal | 61.0757 | deg |   |   | Equal legs from three equal eyes |   |   |   |   |   |   |   |   |   |
| Result | OK |   |   |   | KD-4 rule 3e: not flatter than 45 |   |   |   |   |   |   |   |   |   |
| Load per leg, three legs sharing, with 1.3 | 497.707 | lb |   |   |   |   |   |   |   |   |   |   |   |   |
| Load per leg if only two carry | 746.561 | lb |   |   |   |   |   |   |   |   |   |   |   |   |
| Leg rating, 5/16 in 316 wire rope | 1500 | lb |   |   | H-522. Shackles 2,200 lb, pad eyes 2,000 lb, rings 3,300 lb are all higher than this |   |   |   |   |   |   |   |   |   |
| Result | OK |   |   |   | Good even on two legs |   |   |   |   |   |   |   |   |   |
| Both rings: load with 1.3 | 1306.87 | lb |   |   | Ring rating 3,300 lb; ring to ring shackle 2,200 lb |   |   |   |   |   |   |   |   |   |
| Deployment leg angle | 59.0093 | deg |   |   | Same apex height as the bridle |   |   |   |   |   |   |   |   |   |
| Deployment rope, load per part, with 1.3 | 204.581 | lb |   |   | Six parts of 10 mm rope (three doubled legs) |   |   |   |   |   |   |   |   |   |
| Factor on 10 mm rope at 5,200 lb | 25.4179 |   |   |   | Rope of the same size and strength as the pop-up line |   |   |   |   |   |   |   |   |   |
| E. Height under the hook |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hook seat to underside of feet | 5.8059 | ft |   |   | Geometry, section E |   |   |   |   |   |   |   |   |   |
| Room there is | 7 | ft |   |   | KD-4 rule 3d: 8 ft less 1 ft |   |   |   |   |   |   |   |   |   |
| Result | OK |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pick-up ring above top of CTD when hanging | 0.7197 | m |   |   | With the whole frame still under water the ring is this far out, within reach of a pole (M. Schultz, point 2) |   |   |   |   |   |   |   |   |   |
| F. Breaking it out on the pop-up line |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Suction on the feet after months | 196.773 | lb |   |   | 4 kPa over three solid feet |   |   |   |   |   |   |   |   |   |
| Weight in water, growth on, float gone | 618.589 | lb |   |   | Weights, condition 4 |   |   |   |   |   |   |   |   |   |
| Pull to break out | 815.362 | lb |   |   |   |   |   |   |   |   |   |   |   |   |
| Result | OK |   |   |   | Capstan limit 1,500 lb |   |   |   |   |   |   |   |   |   |
| Factor on the line at that pull | 6.3775 |   |   |   | Line breaks at 5,200 lb |   |   |   |   |   |   |   |   |   |
| Factor on the line at the full capstan pull | 3.4667 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| G. Does it hang level? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Condition | CG off center, mm | Apex above CG, mm | Tilt, deg | Result | Comment |   |   |   |   |   |   |   |   |   |
| Going out, in air | 11.8841 | 1363.87 | 0.4992 | OK | On deployment sling, same apex |   |   |   |   |   |   |   |   |   |
| Going down, in water, clean | 8.8064 | 1416.61 | 0.3562 | OK | Own target: within 2 deg |   |   |   |   |   |   |   |   |   |
| On the pop-up line, in water, growth on | 8.2137 | 1400.3 | 0.3361 | OK | Load comes up the line into the same bridle ring |   |   |   |   |   |   |   |   |   |
| On the hook, in air, growth on | 10.7351 | 1344.41 | 0.4575 | OK | Own target: within 2 deg |   |   |   |   |   |   |   |   |   |
| Largest tilt |   |   | 0.4992 |   |   |   |   |   |   |   |   |   |   |   |
| H. Stress in the frame and foot bolts during the lift |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| One foot: discs, growth share and suction, with 1.3 | 1715.4 | N |   |   | Suction and the 1.3 do not really come together; added to be safe |   |   |   |   |   |   |   |   |   |
| Bending at the corner: foot load x eye offset | 197.271 | N·m |   |   | Pad eye sits 115 mm from the foot center |   |   |   |   |   |   |   |   |   |
| Section modulus, 1-1/2 in sch 40 | 5340 | mm³ |   |   | 0.326 in³ |   |   |   |   |   |   |   |   |   |
| Bending stress, two rails sharing | 18.471 | MPa |   |   |   |   |   |   |   |   |   |   |   |   |
| Rail A-C: battery, saddles and half its growth at mid-span, with 1.3 | 178.273 | N·m |   |   | Simple span, on the safe side |   |   |   |   |   |   |   |   |   |
| Bending stress in rail A-C | 33.3844 | MPa |   |   |   |   |   |   |   |   |   |   |   |   |
| Allowable, 0.6 x yield of 316L (170 MPa) | 102 | MPa |   |   | Welded condition |   |   |   |   |   |   |   |   |   |

… (9 more rows in the original file)

**Sheet: Options**

| What was considered and turned down |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Each row re-solves the ballast so the frame just meets the sliding factor, then weighs it coming out of the water and compares that with what the davit may lift at the reach that frame needs. |   |   |   |   |   |   |   |   |   |   |
| A. How wide? Feet on centers against hook reach (P1) |   |   |   |   |   |   |   |   |   |   |
| Feet on centers, m | Furthest point, mm | Hook radius, ft | May come out of water, lb | Drag, grown, N | Weight in water needed, lb | Comes out of water at, lb | Margin, lb | Factor on tipping | Fits 8 x 7 ft deck | Result |
| 1 | 757.957 | 7 | 1088.08 | 391.085 | 527.335 | 959.739 | 128.338 | 4.2581 | yes | OK to lift, but no room inside |
| 1.25 | 902.295 | 7.5 | 1015 | 398.07 | 536.754 | 978.433 | 36.567 | 5.4595 | yes | OK to lift, but no room inside |
| 1.38 | 977.35 | 7.5 | 1015 | 401.702 | 541.652 | 988.154 | 26.8459 | 6.0934 | yes | OK |
| 1.5 | 1046.63 | 8 | 949.615 | 405.055 | 546.173 | 997.127 | -47.5119 | 6.6842 | yes | NO, too heavy |
| 1.65 | 1133.23 | 8 | 949.615 | 409.246 | 551.824 | 1008.34 | -58.7285 | 7.43 | yes | NO, too heavy |
| 1.8 | 1219.84 | 8.5 | 891.923 | 413.437 | 557.475 | 1019.56 | -127.637 | 8.184 | yes | NO, too heavy |
| 2 | 1335.31 | 9 | 841.923 | 419.025 | 565.01 | 1034.52 | -192.593 | 9.2018 | yes | NO, too heavy |
| 2.4 | 1566.25 | 9.5 | 795.769 | 430.201 | 580.08 | 1064.43 | -268.658 | 11.2794 | no | NO, too heavy and off the deck |
| Added pipe per meter of width, in air with growth, lb |   |   |   |   |   | 67.6553 |   |   |   |   |
| Added pipe per meter of width, in water, lb |   |   |   |   |   | 31.4653 |   |   |   |   |
| Four meters of pipe per meter of width: three rails and the cross rail. A wider base gives nothing against sliding, needs a longer hook reach, and adds pipe that catches current and growth. The limit drops from 1,015 lb to 796 lb while the need goes up. |   |   |   |   |   |   |   |   |   |   |
| B. What to make the ballast of (P2, P3, R8) |   |   |   |   |   |   |   |   |   |   |
| Ballast, same pull in water as the discs | Density, kg/m³ | Weight in water needed, lb | Weight in air, lb | Volume, liters | Frame out of water, lb | Against davit limit, lb | Material cost, \$ |   |   | Result |
| Stainless 316L discs (chosen) | 8000 | 431.578 | 495 | 28.0661 | 1005.28 | 9.7154 | 2172 |   |   | OK. Not magnetic, no coating to fail, nothing to leak |
| Concrete, cast with FRP bar | 2350 | 431.578 | 765.44 | 147.744 | 1275.73 | -260.725 | 142 |   |   | NO, far over the davit limit |
| Lead bricks welded shut in PE shells, epoxy filled | 11340 | 431.578 | 474.464 | 18.9783 | 984.749 | 30.2514 | 1840 |   |   | Would lift, and costs less, but every knock on deck is a test of the seal (R8). Not needed within the budget |
| Galvanized steel discs, or the HR-2 plates | 7850 | 431.578 | 496.394 | 28.6829 | 1006.68 | 8.3215 | 752 |   |   | NO, magnetic: this is what spoiled the HR-2 directions (R4) |
| Concrete is worse than shown: it is also five times the volume, so it catches more current and more growth, and then needs more weight again. No width of base rescues it: the most the davit may take at any radius is 1,273 lb, at 6 ft, and only a frame under 0.7 m wide could be lifted there. |   |   |   |   |   |   |   |   |   |   |
| C. Other choices |   |   |   |   |   |   |   |   |   |   |
| Aluminum pipe frame with stainless ballast | Lighter in water, so it needs more ballast, and aluminum bolted to stainless in salt water is what ate the HR-2 clamp bolts. |   |   |   |   |   |   |   |   |   |
| FRP tube frame | Not magnetic, but 20 ft on hand, floats off most of its own weight, and bolted FRP joints do not like deck handling. |   |   |   |   |   |   |   |   |   |
| HMPE rope bridle | Stronger and cheaper, but it floats. The HR-1 sling did that in 2023 and wrapped the profiler. Wire rope stays down even if a tie fails. |   |   |   |   |   |   |   |   |   |
| Legs and an upper ring, as HR-2 | More pipe higher up, where the water is faster. The low frame has the same job done with less drag. |   |   |   |   |   |   |   |   |   |
| Spikes or cleats to reach the sand | Might well help, but we cannot show how much without a test on this bed, and they add to the break-out pull. No credit taken. |   |   |   |   |   |   |   |   |   |
| Zinc or magnesium anodes | Zinc goes passive in water as fresh as the April freshet (4 PSU); magnesium burns off in weeks. Aluminum-zinc-indium works across the range. |   |   |   |   |   |   |   |   |   |

**Sheet: Corrosion and compass**

| Anodes, isolation and magnetic checks |   |   |   |
|---|---|---|---|
| Short checks that support the material choice. |   |   |   |
| A. Anodes |   |   |   |
| Pipe, outside | 0.8694 | m² | Lengths on Weights |
| Feet, outside | 0.8026 | m² | Rims, tops and undersides |
| Plate, bolts, rigging | 0.5 | m² | Allowance |
| Bare stainless in the water | 2.172 | m² |   |
| Mean protection current | 0.1 | A/m² | Usual design figure for bare steel in temperate water; stainless in this water should need less |
| Hours in six months | 4383 | h |   |
| Anode capacity | 2000 | A·h/kg | Usual figure for Al-Zn-In |
| Share of anode that can be used | 0.8 |   |   |
| Anode needed for six months | 1.3117 | lb |   |
| Fitted | 8 | lb | Four A-402 |
| Result | OK, over twice the need |   | Renew at each turn-round when half gone |
| B. Keeping unlike metals apart |   |   |   |
| Battery canister (anodized aluminum) | Touches only acetal and neoprene. No bolt passes through or against it. The one bridle leg that crosses it rides on the saddle caps, 25 mm clear of the aluminum. Check with a meter: more than 1 megohm, canister to frame, dry. |   |   |
| CTD (titanium) | Acetal clamps with neoprene. |   |   |
| Profiler (acetal) | Acetal clamps with 1/8 in (3.2 mm) neoprene; guide asks for at least 3 mm. |   |   |
| All bolts, shackles, pad eyes, wire | 316 or 316L, same family as the frame, covered by the anodes. No zinc-plated or galvanized part anywhere. |   |   |
| Inside of pipes | Capped ends with one 3/8 in drain hole low at each end, so they flood going down and drain coming up. Flush with fresh water at each turn-round. |   |   |
| C. Compass (R4) |   |   |   |
| Compass to battery canister | 447.481 | mm | Guide 5.3 asks for 400 mm. The 144 cells inside are steel-cased |
| Iron or carbon steel on the frame | 0 | lb | 316L and 316 only. Discs are bought annealed and saw cut, which keeps them non-magnetic |
| On receipt: try every disc, pipe, bolt and shackle with a hand magnet on a thread. Anything that pulls goes back. Cold-worked 316 bolts are the likeliest to fail; pick the eight nearest the profiler by hand. |   |   |   |
| After welding: repeat along the welds at uprights U1 and U2 (316L filler, small weld metal next to the compass). |   |   |   |
| Before shipping: calibrate on the finished frame with every battery and instrument fitted, outdoors, away from vehicles. The routine must report 5 deg or less. Then swing through eight headings against a sighting compass: residual 2 deg or less (R4). If it fails, the cause is moved, not corrected. |   |   |   |

**Sheet: Materials and cost**

| Materials list and cost |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Quantities are what to buy or draw from stock, including offcuts. Prices and stock come from the Prices sheet by code. Item numbers match the balloons on the drawings. |   |   |   |   |   |   |   |   |   |
| Item | Description and use | Code | Quantity | Unit | Unit price, \$ | Cost, \$ | On hand | To order | Size, cutting, notes |
| 1 | Foot discs, 12 in dia x 2 in, 316L | B-212 | 6 | each | 288 | 1728 | 4 | 2 | Two per foot. Three 9/16 in holes; lowest disc counterbored 1-1/4 in dia x 1 in deep from below |
| 2 | Top discs, 12 in dia x 1 in, 316L | B-211 | 3 | each | 148 | 444 | 10 | 0 | One per foot, welded to the rails |
| 3, 4 | Base rails and cross rail: pipe 1-1/2 in sch 40, 316L | P-103 | 17 | ft | 22.4 | 380.8 | 63 | 0 | From one 21 ft length: 3 x 1,280 and 1 x 1,065 mm = 16.1 ft, plus kerf |
| 5, 6 | CTD post and profiler uprights: pipe 1 in sch 40, 316L | P-101 | 5 | ft | 14.2 | 71 | 44 | 0 | 1 x 683 and 2 x 323 mm, coped to the rail |
| 7, 9, 13, 14, 12 | Tabs, saddle plates, canister guide and brackets, end caps, anode tabs: plate 1/4 in, 316L | B-201 | 4 | sq ft | 52 | 208 | 30 | 0 | Nest from one piece, small parts from inside the guide ring |
| 8, 10, 11, 16 | Clamps, saddles and collar: acetal sheet 1/2 in | D-301 | 10 | sq ft | 46 | 460 | 16 | 0 | Each clamp is two layers, 1 in thick. Cut the profiler halves from inside the collar ring |
| 15 | Canister seat pads and rub blocks: UHMW 1/2 in | D-302 | 1 | sq ft | 19 | 19 | 32 | 0 |   |
| 8-11 | Neoprene 1/8 in under every clamp | D-306 | 3 | sq ft | 7.5 | 22.5 | 20 | 0 |   |
| 17 | Pad eyes for the recovery bridle, 316L | H-513 | 3 | each | 19 | 57 | 12 | 0 | Weld to top disc |
| 18 | Pad eyes for the deployment sling, 316L | H-513 | 3 | each | 19 | 57 | 12 | 0 | Weld to top disc |
| 19 | Anodes, Al-Zn-In, 2 lb | A-402 | 4 | each | 24 | 96 | 18 | 0 | On 1/4 in tabs welded to the rails |
| 20 | Foot bolts, 1/2-13 x 5 in, 316 | H-501 | 9 | set | 7.8 | 70.2 | 90 | 0 | Three per foot |
| 21 | Clamp bolts, 3/8-16 x 3 in, 316 | H-502 | 38 | set | 3.9 | 148.2 | 150 | 0 | Profiler 4, saddles 8, CTD 6, pinger 4, collar 2, anodes 8, seat pads and rub blocks 6 |
| 22 | Bridle legs, 5/16 in 316 wire rope, 1,450 mm eye to eye | H-522 | 3 | each | 54 | 162 | 6 | 0 | Cut and swaged to match within 3 mm |
| 23 | Shackles, 1/2 in bow, safety pin, 316 | H-511 | 12 | each | 24 | 288 | 14 | 0 | Bridle 6, ring to ring 1, pop-up line 1, deployment sling 3, trip hook 1 |
| 24, 26 | Master rings, 316, 4 in | H-523 | 3 | each | 46 | 138 | 5 | 0 | Bridle ring, pick-up ring, deployment ring |
| 25 | Shock cord 1/4 in for stowing | H-531 | 30 | ft | 0.6 | 18 | 300 | 0 | Bridle ties and canister hold-down |
| 25 | Plastic snap hooks | H-532 | 14 | each | 1.4 | 19.6 | 60 | 0 | Let go when the pop-up line comes tight |
| - | Weld wire and gas, 316L | F-601 | 4 | lb | 31 | 124 | 20 | 0 |   |
| - | Passivation paste | F-602 | 1 | lot | 65 | 65 | 2 | 0 | After welding, whole frame |
| - | Anti-seize, nickel-free | F-603 | 1 | each | 22 | 22 | 5 | 0 | All threads |
| 26 | Deployment sling: three 10 mm rope legs, 4.0 m each with eyes, and a quick-release (trip) hook, 1,500 lb or better | none | 1 | lot | 250 | 250 | n/a | see note | NOT ON THE PRICE LIST. Allowance; quote needed. Nothing to pay if Kestrel already carries a trip hook |
|   | TOTAL MATERIALS |   |   |   |   | 4848.3 |   |   |   |
|   | Budget, R9 |   |   |   |   | 6000 |   |   |   |
|   | Left over |   |   |   |   | 1151.7 |   |   | OK, within R9 |
| For the purchase order on 19 October |   |   |   |   |   |   |   |   |   |
|   | Only two 2 in discs are short (four on hand, six needed; 3 to 4 days). Everything else on the list is in stock. The rope and trip hook need a quote, or a word from Marvin Schultz that he has them. |   |   |   |   |   |   |   |   |
| Each turn-round (R5), so it can be budgeted |   |   |   |   |   |   |   |   |   |
|   | Consumable | Code | Quantity | Unit | Unit price, \$ | Cost, \$ |   |   | When |
|   | Anodes | A-402 | 4 | each | 24 | 96 |   |   | If half gone, otherwise leave |
|   | Shock cord | H-531 | 30 | ft | 0.6 | 18 |   |   | Every time |
|   | Snap hooks | H-532 | 14 | each | 1.4 | 19.6 |   |   | Every time |
|   | Neoprene | D-306 | 1 | sq ft | 7.5 | 7.5 |   |   | As needed |
|   | Bridle legs, wire rope | H-522 | 1.5 | each | 54 | 81 |   |   | New set once a year; half a set per turn-round |
|   | Clamp bolts | H-502 | 6 | set | 3.9 | 23.4 |   |   | Any that gall |
|   | Per turn-round |   |   |   |   | 245.5 |   |   |   |

**Sheet: Prices**

| Shop price list, October 2026 (copied as received) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Copied from Shop\_stock\_and\_price\_list\_2026-10.xlsx, kept by Tyrone Burke. No prices changed. |   |   |   |   |   |   |
| Code | Description | Unit | Weight, lb per unit | Price, \$ per unit | On hand | Notes |
| PIPE AND TUBE |   |   |   |   |   |   |
| P-101 | Pipe, 316L stainless, 1 in sch 40 (1.315 OD) | ft | 1.7 | 14.2 | 44 |   |
| P-102 | Pipe, 316L stainless, 1-1/4 in sch 40 (1.660 OD) | ft | 2.3 | 18.6 | 20 | 20 ft lengths |
| P-103 | Pipe, 316L stainless, 1-1/2 in sch 40 (1.900 OD) | ft | 2.75 | 22.4 | 63 | 21 ft lengths |
| P-104 | Pipe, 316L stainless, 2 in sch 40 (2.375 OD) | ft | 3.7 | 30.1 | 0 | 2 weeks |
| P-111 | Pipe, 6061-T6 aluminum, 1-1/2 in sch 40 (1.900 OD) | ft | 0.94 | 6.9 | 80 |   |
| P-112 | Pipe, 6061-T6 aluminum, 1-1/2 in sch 80 (1.900 OD) | ft | 1.26 | 9.3 | 40 |   |
| P-113 | Pipe, 6061-T6 aluminum, 2 in sch 40 (2.375 OD) | ft | 1.26 | 9.2 | 42 |   |
| P-121 | Pipe, A53 steel galvanized, 1-1/2 in sch 40 (1.900 OD) | ft | 2.72 | 5.4 | 126 |   |
| P-131 | Tube, pultruded FRP, 2 in round x 1/4 wall | ft | 1.1 | 13.5 | 20 | Vinyl ester |
| PLATE, BAR AND BALLAST |   |   |   |   |   |   |
| B-201 | Plate, 316L stainless, 1/4 in | sq ft | 10.5 | 52 | 30 |   |
| B-202 | Plate, 316L stainless, 1/2 in | sq ft | 21 | 101 | 12 |   |
| B-203 | Plate, 316L stainless, 1 in | sq ft | 42 | 192 | 9 | Waterjet cutting in shop, no charge |
| B-211 | Disc, 316L stainless, 12 in dia x 1 in | each | 33 | 148 | 10 | Annealed, saw cut. 3-4 day delivery for more |
| B-212 | Disc, 316L stainless, 12 in dia x 2 in | each | 66 | 288 | 4 | Annealed, saw cut. 3-4 day delivery for more |
| B-213 | Disc, 316L stainless, 14 in dia x 1 in | each | 45 | 206 | 0 | 1 week |
| B-221 | Lead brick, 2 x 4 x 8 in | each | 26 | 52 | 40 |   |
| B-222 | Lead sheet, 1/4 in | sq ft | 14.8 | 34 | 24 |   |
| B-231 | Plate, A36 steel, 1 in | sq ft | 40.8 | 38 | 32 |   |
| B-232 | Disc, A36 steel hot-dip galvanized, 12 in dia x 2 in | each | 64 | 94 | 6 |   |
| B-241 | Plate, silicon bronze C655, 1/2 in | sq ft | 22.8 | 318 | 0 | 3 weeks |
| B-251 | Concrete mix, 5,000 psi, 80 lb bag | bag | 80 | 7.8 | 50 | Cured density about 2,350 kg/m³ |
| B-252 | FRP reinforcing bar, #4 | ft | 0.17 | 1.6 | 100 |   |
| B-261 | Epoxy casting resin, 2 gal kit | kit | 19 | 168 | 3 |   |
| B-262 | Polyethylene shell, rotomolded, 12 in dia x 6 in, with lid | each | 4 | 58 | 6 | Can be plastic-welded shut |
| PLASTICS AND ISOLATION |   |   |   |   |   |   |
| D-301 | Acetal sheet, black, 1/2 in | sq ft | 3.7 | 46 | 16 |   |
| D-302 | UHMW polyethylene sheet, 1/2 in | sq ft | 2.5 | 19 | 32 |   |
| D-303 | G-10 sheet, 1/4 in | sq ft | 2.4 | 38 | 8 |   |
| D-304 | Shoulder bushing, acetal, for 1/2 in bolt | each | 0.02 | 1.9 | 200 |   |
| D-305 | Shoulder bushing, acetal, for 3/8 in bolt | each | 0.01 | 1.6 | 200 |   |
| D-306 | Neoprene sheet, 1/8 in | sq ft | 0.9 | 7.5 | 20 |   |
| ANODES |   |   |   |   |   |   |
| A-401 | Anode, zinc, bolt-on, 2.5 lb | each | 2.5 | 16 | 24 | MIL-A-18001 |
| A-402 | Anode, aluminum-zinc-indium, bolt-on, 2 lb | each | 2 | 24 | 18 | MIL-A-24779 |
| A-403 | Anode, magnesium, bolt-on, 1.5 lb | each | 1.5 | 21 | 12 |   |
| HARDWARE AND RIGGING |   |   |   |   |   |   |
| H-501 | Bolt set, 316, 1/2-13 x 5 in, nyloc and two washers | set | 0.4 | 7.8 | 90 |   |
| H-502 | Bolt set, 316, 3/8-16 x 3 in, nyloc and two washers | set | 0.16 | 3.9 | 150 |   |
| H-503 | Bolt set, zinc-plated steel grade 5, 1/2-13 x 5 in | set | 0.4 | 1.9 | 200 |   |
| H-504 | Pipe saddle clamp, acetal, for 1.900 OD | each | 0.35 | 17.5 | 30 |   |
| H-505 | U-bolt, 316, for 1.900 OD | each | 0.3 | 8.2 | 40 |   |
| H-511 | Shackle, 316, 1/2 in bow, safety pin, WLL 2,200 lb | each | 0.8 | 24 | 14 |   |
| H-512 | Shackle, galvanized, 1/2 in bow, safety pin, WLL 4,000 lb | each | 0.8 | 9.5 | 30 |   |
| H-513 | Pad eye, 316L, weld-on, 3/8 plate, WLL 2,000 lb | each | 0.9 | 19 | 12 |   |
| H-521 | Sling leg, 12-strand HMPE 3/8 in, spliced eyes and thimbles, to 6 ft, WLL 3,000 lb | each | 0.5 | 62 | 8 | Floats |
| H-522 | Sling leg, 316 wire rope 5/16 in, to 6 ft, WLL 1,500 lb | each | 1.4 | 54 | 6 |   |
| H-523 | Master ring, 316, 1/2 in x 4 in, WLL 3,300 lb | each | 1.1 | 46 | 5 |   |
| H-531 | Shock cord, 1/4 in | ft | 0.02 | 0.6 | 300 |   |
| H-532 | Plastic hook, snap, for shock cord | each | 0.02 | 1.4 | 60 |   |
| FINISHING |   |   |   |   |   |   |
| F-601 | Weld wire and gas, 316L, per lb deposited | lb | 1 | 31 | 20 |   |
| F-602 | Passivation paste, per frame | lot | 0 | 65 | 2 |   |
| F-603 | Anti-seize, nickel-free, 8 oz | each | 0.6 | 22 | 5 |   |
| F-604 | Antifouling coating, quart | quart | 3 | 74 | 4 | Not on transducers or pads |

**Sheet: HR-2 log**

| HR-2 profiler record, 14 to 21 April 2026 (extract) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Rows copied unchanged from HR-2\_profiler\_log\_2025-11\_to\_2026-06.csv. Times UTC. Columns H and I are formulas. The full file has 9,892 rows; statistics quoted for the full file are marked as such where used. |   |   |   |   |   |   |   |   |
| time\_utc | heading\_deg | pitch\_deg | roll\_deg | bin1\_spd\_mps | dmean\_spd\_mps | dmean\_dir\_degT | Tilt, deg | Heading change from row above, deg |
| 2026-04-14 | 212.3 | 1.7 | -2.2 | 0.183 | 0.227 | 178 | 2.7803 |   |
| 2026-04-14 00:30 | 212.2 | 1.8 | -2.5 | 0.373 | 0.432 | 187 | 3.0806 | -0.1 |
| 2026-04-14 01:00 | 212.8 | 1.7 | -2.5 | 0.523 | 0.603 | 188 | 3.0232 | 0.6 |
| 2026-04-14 01:30 | 212.3 | 1.8 | -2.4 | 0.646 | 0.754 | 190 | 3 | -0.5 |
| 2026-04-14 02:00 | 212.3 | 1.7 | -2.2 | 0.746 | 0.858 | 187 | 2.7803 | 0 |
| 2026-04-14 02:30 | 212.3 | 1.7 | -2.6 | 0.792 | 0.914 | 187 | 3.1064 | 0 |
| 2026-04-14 03:00 | 212.6 | 2 | -2.4 | 0.803 | 0.914 | 188 | 3.1241 | 0.3 |
| 2026-04-14 03:30 | 212.5 | 1.7 | -2.2 | 0.763 | 0.881 | 188 | 2.7803 | -0.1 |
| 2026-04-14 04:00 | 212.3 | 1.7 | -2.5 | 0.675 | 0.775 | 189 | 3.0232 | -0.2 |
| 2026-04-14 04:30 | 212.7 | 1.8 | -2.4 | 0.553 | 0.631 | 190 | 3 | 0.4 |
| 2026-04-14 05:00 | 212.5 | 1.6 | -2.4 | 0.414 | 0.475 | 187 | 2.8844 | -0.2 |
| 2026-04-14 05:30 | 212.6 | 1.8 | -2.3 | 0.241 | 0.277 | 188 | 2.9206 | 0.1 |
| 2026-04-14 06:00 | 212 | 1.8 | -2.3 | 0.058 | 0.064 | 183 | 2.9206 | -0.6 |
| 2026-04-14 06:30 | 212.8 | 1.8 | -2.7 | 0.136 | 0.14 | 357 | 3.245 | 0.8 |
| 2026-04-14 07:00 | 212.5 | 1.9 | -2.2 | 0.288 | 0.329 | 9 | 2.9069 | -0.3 |
| 2026-04-14 07:30 | 212.5 | 1.8 | -2.6 | 0.438 | 0.501 | 8 | 3.1623 | 0 |
| 2026-04-14 08:00 | 212.5 | 1.9 | -2.5 | 0.543 | 0.626 | 8 | 3.1401 | 0 |
| 2026-04-14 08:30 | 211.9 | 1.9 | -2.3 | 0.616 | 0.719 | 9 | 2.9833 | -0.6 |
| 2026-04-14 09:00 | 212.4 | 2 | -2.6 | 0.637 | 0.734 | 9 | 3.2802 | 0.5 |
| 2026-04-14 09:30 | 212.4 | 1.7 | -2.4 | 0.611 | 0.705 | 8 | 2.9411 | 0 |
| 2026-04-14 10:00 | 212.4 | 1.7 | -2.5 | 0.555 | 0.618 | 6 | 3.0232 | 0 |
| 2026-04-14 10:30 | 212.7 | 1.8 | -2.4 | 0.429 | 0.512 | 9 | 3 | 0.3 |
| 2026-04-14 11:00 | 212.4 | 1.8 | -2.2 | 0.295 | 0.362 | 9 | 2.8425 | -0.3 |
| 2026-04-14 11:30 | 212.8 | 1.8 | -2.4 | 0.142 | 0.174 | 9 | 3 | 0.4 |
| 2026-04-14 12:00 | 212 | 1.6 | -2.7 | 0.05 | 0.034 | 204 | 3.1385 | -0.8 |
| 2026-04-14 12:30 | 212.4 | 1.8 | -2.5 | 0.226 | 0.247 | 184 | 3.0806 | 0.4 |
| 2026-04-14 13:00 | 212.6 | 1.9 | -2.4 | 0.396 | 0.452 | 189 | 3.061 | 0.2 |
| 2026-04-14 13:30 | 212.2 | 1.9 | -2.5 | 0.562 | 0.638 | 188 | 3.1401 | -0.4 |
| 2026-04-14 14:00 | 212.6 | 1.7 | -2.6 | 0.664 | 0.783 | 193 | 3.1064 | 0.4 |
| 2026-04-14 14:30 | 212.8 | 1.8 | -2.3 | 0.76 | 0.886 | 188 | 2.9206 | 0.2 |
| 2026-04-14 15:00 | 212.7 | 1.9 | -2.7 | 0.816 | 0.928 | 189 | 3.3015 | -0.1 |
| 2026-04-14 15:30 | 212.1 | 2 | -2.4 | 0.79 | 0.915 | 188 | 3.1241 | -0.6 |
| 2026-04-14 16:00 | 212.3 | 1.8 | -2.3 | 0.744 | 0.86 | 187 | 2.9206 | 0.2 |
| 2026-04-14 16:30 | 212 | 1.7 | -2.3 | 0.652 | 0.753 | 186 | 2.8601 | -0.3 |
| 2026-04-14 17:00 | 212.5 | 1.8 | -2.4 | 0.509 | 0.596 | 190 | 3 | 0.5 |
| 2026-04-14 17:30 | 212.4 | 1.9 | -2.3 | 0.356 | 0.408 | 184 | 2.9833 | -0.1 |
| 2026-04-14 18:00 | 212.3 | 1.8 | -2.6 | 0.174 | 0.203 | 188 | 3.1623 | -0.1 |
| 2026-04-14 18:30 | 212.4 | 1.8 | -2.3 | 0.023 | 0.023 | 352 | 2.9206 | 0.1 |
| 2026-04-14 19:00 | 212.5 | 1.7 | -2.5 | 0.214 | 0.252 | 2 | 3.0232 | 0.1 |
| 2026-04-14 19:30 | 212.2 | 1.8 | -2.3 | 0.386 | 0.441 | 11 | 2.9206 | -0.3 |
| 2026-04-14 20:00 | 212.2 | 1.6 | -2.4 | 0.539 | 0.612 | 9 | 2.8844 | 0 |
| 2026-04-14 20:30 | 212.4 | 1.6 | -2.4 | 0.634 | 0.729 | 6 | 2.8844 | 0.2 |
| 2026-04-14 21:00 | 212.5 | 1.6 | -2.4 | 0.724 | 0.814 | 10 | 2.8844 | 0.1 |
| 2026-04-14 21:30 | 212.5 | 1.6 | -2.3 | 0.724 | 0.837 | 9 | 2.8018 | 0 |
| 2026-04-14 22:00 | 212.5 | 1.9 | -2.5 | 0.679 | 0.792 | 8 | 3.1401 | 0 |
| 2026-04-14 22:30 | 212.1 | 1.8 | -2.3 | 0.606 | 0.714 | 7 | 2.9206 | -0.4 |
| 2026-04-14 23:00 | 212.7 | 1.9 | -2.4 | 0.487 | 0.572 | 8 | 3.061 | 0.6 |
| 2026-04-14 23:30 | 212.1 | 2.1 | -2.5 | 0.338 | 0.364 | 12 | 3.265 | -0.6 |
| 2026-04-15 | 212.6 | 1.8 | -2.4 | 0.135 | 0.151 | 14 | 3 | 0.5 |
| 2026-04-15 00:30 | 212.2 | 1.8 | -2.4 | 0.062 | 0.055 | 185 | 3 | -0.4 |
| 2026-04-15 01:00 | 212.5 | 1.8 | -2.4 | 0.255 | 0.297 | 187 | 3 | 0.3 |
| 2026-04-15 01:30 | 212.6 | 1.6 | -2.3 | 0.438 | 0.519 | 187 | 2.8018 | 0.1 |
| 2026-04-15 02:00 | 212.3 | 1.7 | -2.7 | 0.615 | 0.705 | 188 | 3.1906 | -0.3 |
| 2026-04-15 02:30 | 212.5 | 1.9 | -2.4 | 0.754 | 0.861 | 189 | 3.061 | 0.2 |
| 2026-04-15 03:00 | 212.7 | 1.8 | -2.3 | 0.838 | 0.99 | 188 | 2.9206 | 0.2 |
| 2026-04-15 03:30 | 212.3 | 1.7 | -2.4 | 0.889 | 1.021 | 188 | 2.9411 | -0.4 |
| 2026-04-15 04:00 | 212.8 | 1.7 | -2.4 | 0.874 | 1.034 | 188 | 2.9411 | 0.5 |

… (279 more rows in the original file)

… (1 more sheets in the original file: Transect)

## HR-3\_design\_note.docx

[Open the file](output/HR-3_design_note.docx) · Word document, 285 KB

To: Dr. Samuel Thibodeaux, Morningside River Institute From: Erie Basin Ocean Instruments, Inc.  
16 October 2026 Your reference MRI-HEP-26-114, version 2 With drawings HR3-01 to HR3-08 and the calculation workbook

#### The short answer

HR-3 is a low stainless steel triangle with its feet on 1.38 m centers and 495 lb of solid stainless in the feet. It weighs 557 lb in the water; HR-2 weighed about 164. It meets all nine of your requirements on paper, for \$4,848 of materials against your \$6,000. Two of these need a word: the sliding factor rests on one assumption about HR-2, explained below, and the compass still has to be proved by a calibration on the finished frame. The first sheet of the workbook goes through the requirements one by one.

It is not the wide frame your group asked for. The HR-2 record shows that **HR-2 did not tip over in the river. It slid, upright, and it was pulled over during recovery.** Width does not stop sliding. Weight does, and the boat can only lift so much of it.

#### What happened to HR-2

(picture: Three stacked plots, 15 to 20 April 2026: current, frame heading and tilt. Heading jumps on three ebbs while tilt stays under 5 degrees.)

HR-2’s own profiler, 15 to 20 April 2026, UTC. On three spring ebbs the heading jumps and then holds. The tilt barely changes.

The frame sat still all winter in up to 1.15 m/s (averaged over the depth). It first moved on 17 April at 1.17 m/s, and again on the next two days, ending 19 m away toward 204°. Your ebb runs toward 206°. Until 09:30 local time on 5 June it was never more than 4.7° from level. The grapple took hold at 09:52, and the 10:00 record is the first one on its side. The polished undersides Dana found fit a frame that slid.

**About the friction number.** Heather’s 0.445 is sound, but it belongs to the sand. Her sample was washed and repacked; the feet stand in 60 to 80 mm of soft silt on top, which she could not test. With 0.445, HR-2 would not have moved below about 1.5 m/s, and it never saw more than 1.21. So we took HR-2 itself as the friction test: its weight, its area and the current that moved it give **0.25**, a little over half the lab figure.

One thing we had to assume. The answer depends on how much was growing on HR-2 in April, and nobody saw it. We took half of what came up in June. The range is 0.22 (nothing growing) to 0.29 (all of it).

#### What we propose

[TABLE]

| **In the design current, 1.30 m/s, with full growth** | **HR-3** | **Asked**               |
|-------------------------------------------------------|----------|-------------------------|
| Safety factor against sliding                         | 1.54     | 1.5                     |
| The same, if nothing was growing on HR-2 in April     | 1.34     | holds, but short of 1.5 |
| Safety factor against tipping                         | 6.4      | 1.5                     |
| Coming out of the water, all growth and mud on        | 1,005 lb | 1,015 lb, davit limit   |
| Pull to free it from the bed, on the pop-up line      | 815 lb   | 1,500 lb, capstan limit |

The two ends are close together: 1.54 is just above what you asked, and 1,005 lb is just below what the davit may lift. More weight to hold the frame would make it too heavy to bring home. This is the balance point, and the reason we cannot simply add ballast “to be safe.” By our figures HR-3, fully grown, would start to move at about 1.6 m/s averaged over the depth; at about 1.5 if HR-2 was clean in April.

**Going in and coming back.** The davit puts the frame in the water; a line from the capstan lowers it, and a trip hook lets go on the bottom. To recover, the float comes up with its line, the capstan breaks the frame out and raises it to just under the surface, and the davit hook takes over there. It hangs within 1° of level throughout. No divers, no dragging, nothing left in the river. Sheets 6 and 7 show it step by step.

#### The wishes we have to say no to

[TABLE]

**Concrete ballast.** Concrete loses over 40% of its weight in seawater; stainless loses 13%. To press on the bed as hard, the concrete would weigh 765 lb in air instead of 495, and the frame would come out about 260 lb over the davit limit.

**The HR-2 plates.** They are galvanized steel, so they are magnetic, and we believe the steel in HR-2 is what spoiled your directions (below). We also looked at sealed lead. It would work and cost less, but one hard knock could open the seal, and we do not need it.

#### Why the HR-2 directions were wrong

On 15 April the ship had the ebb at 206° and HR-2 had it at 188°, 18° low. After the frame slid round to a new heading, the same instrument read the same ebb at 196°, 10° low. An error in the ship or in the map correction would not change when the frame turns. Magnetic material on the frame would. The maker’s calibration can only remove about 5° of that, so the cure is to have none on board.

Your HR-2 directions can probably be rescued: add about 18° before 17 April and about 10° after 19 April. Please treat this as provisional. It rests on one transect and on the ebb direction staying at 206°, and the days between are uncertain.

#### What we need from you

1.  **Your agreement to 1.38 m** and to building the instruments 50 mm high, by Monday 19 October, when the metal is ordered.

2.  **Anything that shows HR-2 in April:** a photo, a camera drop, growth on a nearby mooring. If it was clean then, the true factor is nearer 1.34: the frame still holds in your design current, but with less in hand than you asked for. Heather keeps her cores until December; a friction test on the silt itself would be worth asking her about.

3.  **The profiler (s/n 2217) and the pop-up canister as early as you can,** for measuring before we cut their clamps. The maker’s guide does not give the height of the profiler’s clamping bands, and we need to see how the line leaves the canister.

4.  **All instruments and the battery in our shop before shipping,** for the compass calibration on the finished frame. We pass it at 2° on eight headings. If it fails, we find the cause before it goes out.

#### What you should know

- **You can watch it yourself.** A jump in heading in the profiler record means the frame has moved, even if the tilt looks fine.

- **Growth matters twice.** It adds drag on the bottom and weight on the hook. If the load cell reads over 1,015 lb, the crew lowers the frame back to the surface and scrapes it before lifting on. Allow time for that in June.

- **The davit certificate runs out on 12 March 2027.** December is covered. The June recovery is not until Kestrel renews it.

- **Each turn-round** needs about \$245 of anodes, cord and small parts.

## HR-3\_drawing\_set.pdf

[Open the file](output/HR-3_drawing_set.pdf) · PDF, 430 KB

```
--- page 1 of 8 ---
No.
Part
Size and material
Qty
1
Foot discs (ballast)
12 in dia x 2 in, 316L
6
2
Top disc, welded to rails
12 in dia x 1 in, 316L
3
3
Base rail
1-1/2 in sch 40 pipe, 316L, 1,280 long
3
4
Cross rail
1-1/2 in sch 40 pipe, 316L, 1,065 coped
1
5
CTD post
1 in sch 40 pipe, 316L, 675 long
1
6
Profiler uprights
1 in sch 40 pipe, 316L, 315 long
2
7
Clamp tabs
1/4 in plate, 316L
4
8
Profiler clamps
acetal, 1 in thick, rubber lined
2 sets
9
Battery saddle plates
1/4 in plate, 316L, 300 x 60
2
10
Battery saddles
acetal, 1 in thick, rubber lined
2 sets
11
CTD and pinger clamps
acetal, 1 in thick, rubber lined
2 + 2
12
End caps, anode tabs
1/4 in plate, 316L
9 + 4
13
Canister guide plate
1/4 in plate, 316L
1
14
Canister brackets
1/4 in plate, 316L, welded L
3
15
Seat pads, rub blocks
UHMW, 1/2 in
3 + 3
16
Hold-down collar and lashings
acetal; 1/4 in shock cord
1 set
17
Pad eye, recovery bridle
316L weld-on, WLL 2,000 lb
3
18
Pad eye, deployment sling
316L weld-on, WLL 2,000 lb
3
19
Anode
Al-Zn-In, 2 lb
4
20
Foot bolt
1/2-13 x 5 in, 316
9
21
Clamp bolt
3/8-16 x 3 in, 316
38
22
Bridle leg
5/16 in 316 wire rope, 1,450 long
3
23
Shackle
1/2 in bow, 316, WLL 2,200 lb
12
24
Bridle ring, pick-up ring
316, 1/2 x 4 in, WLL 3,300 lb
2
25
Stowing ties
shock cord, plastic snap hooks
14
26
Deployment sling
10 mm rope, ring, trip hook (HR3-05)
1 set
No.
Instrument
kg wet
I-1
Meridian 600
3.4
I-2
Battery BC-12
9.5
I-3
CTD, turbidity
1.3
I-4
Pop-up PR-30
-3.5
I-5
Locator pinger
0.6
I-6
Cables
1.5
Weights
lb
Going out, in air
797
On the bottom, in water
557
Coming out, growth on
1,005
Davit may lift
1,015
ERIE BASIN OCEAN INSTRUMENTS, INC.
Van Dyke Street, Brooklyn, New York    Client: Morningside River Institute
HR-3 BOTTOM FRAME, STATION HR
General arrangement
DRAWING
HR3-01
SHEET / REV
1 of 8 / 0
SCALE, 11 x 17
1:12
DATE
16 Oct 2026
Dimensions in mm, inches in [ ].  Third-angle projection.  Drawn:              Checked:            
PLAN
Bridle stowed as it goes
into the water
FRONT ELEVATION
seen from side B-C
bed
SIDE ELEVATION
seen from foot C, A to the right
PICTORIAL
not to scale, from outside rail B-C
PARTS CALLED OUT (full list with cut sizes on HR3-08)
NOTES
Heights are from the
underside of the feet as
built. Expect up to 50 mm
of settlement, which puts
the head at 500 and the
CTD intake at 1,000.
Everything metal is 316L
or 316, except anodes
and instruments.
Nothing on this frame may
be carbon or galvanized
steel: the compass is in
the profiler.
1,380 [54.33]
overall 1,685 [66.33]
overall 1,500 [59.05]
1,195 [47.05]
1,050 [41.34]  CTD intake
127 [5.00]
550 [21.65]  profiler head
669 [26.34]  canister
2
3
4
5
8
10
13
16
19
17
18
22
24
I-1
I-2
I-3
I-4
I-5
1
2
6
5
11
I-3
I-4
I-1
I-2
I-2
10
I-4
I-1
8
I-3
22
hook line, over the
middle of the triangle
pop-up line tail, canister
to bridle ring (green)
FOOT A
FOOT B
FOOT C

--- page 2 of 8 ---
No.
Piece
Cut size, mm [in]
Qty
1
Disc 12 x 2 in: 3 drilled, 3 drilled
and counterbored
304.8 dia x 50.8
6
2
Disc 12 x 1 in, drilled
304.8 dia x 25.4
3
3
Pipe 1-1/2 in sch 40, square
1,280 [50.39]
3
4
Pipe 1-1/2 in sch 40, cope both
ends at 60°
1,065 [41.93] blank, fit to
1,035 [40.77] rail to rail centers
1
5
Pipe 1 in sch 40, cope one end
683 [26.89] blank
1
6
Pipe 1 in sch 40, cope one end
323 [12.72] blank
2
9
Plate 1/4 in, 2 holes 10.5 dia
at ±125 (see HR3-08)
300 x 60
2
12
Cap discs 1/4 in: 6 off 48 dia, 3 off 33 dia
as listed
9
12
Anode tabs 1/4 in, 2 holes to suit
150 x 40
4
13
Guide plate 1/4 in
440 x 440 blank
1
Point
x
y
z
Foot A
0
797
0
Foot B
-690
-398
0
Foot C
690
-398
0
CTD post (5), axis
-525
-398
850
Upright U1 (6)
0
-100
490
Upright U2 (6)
0
-398
490
Profiler axis
0
-249
550
Canister axis
-153
135
669
Battery axis at mid-rail A-C
345
199
298
Bridle eye A
102
743
159
Bridle eye B
-694
-283
159
Bridle eye C
592
-459
159
Deployment eye A
115
807
159
Deployment eye B
-756
-304
159
Deployment eye C
641
-503
159
ERIE BASIN OCEAN INSTRUMENTS, INC.
Van Dyke Street, Brooklyn, New York    Client: Morningside River Institute
HR-3 BOTTOM FRAME, STATION HR
Frame weldment and ballast feet
DRAWING
HR3-02
SHEET / REV
2 of 8 / 0
SCALE, 11 x 17
1:12 and 1:4
DATE
16 Oct 2026
Dimensions in mm, inches in [ ].  Third-angle projection.  Drawn:              Checked:            
FRAME WELDMENT, PLAN
1:12, instruments and bridle left off
FOOT A
FOOT B
FOOT C
FOOT PLAN, 1:4
foot A shown; B and C are the same, turned 120° and 240°
outward line
FOOT, SECTION THROUGH A BOLT, 1:4
rail shown turned into the section
1 in
2 in
2 in
CUT LIST, FRAME
WELD AND ASSEMBLY NOTES
1. Fit up on a flat table. Undersides of the three feet in one plane within 2 mm,
    top discs level within 1° (R2 asks 5° at the profiler).
2. Foot centers 1,380 ± 3. Do not go over: the hook reach is worked to this size.
3. All welds TIG, 316L filler. Passivate after welding.
4. Pad eyes: full weld both sides, pull-test each to 2,000 lb.
5. Foot discs come saw cut and annealed. Break the edges, no grinding with wheels
    that have been used on carbon steel.
6. Foot bolts 1/2-13: snug, then 35 ft-lb, nickel-free anti-seize.
7. Try every piece with a hand magnet before and after welding. Reject what pulls.
WELDMENT, FRONT ELEVATION, 1:12
SETTING-OUT POINTS, mm
From the middle of the triangle: x toward foot C, y toward foot A,
z up from the underside of the feet (top or axis height given).
1,380 [54.33]
rail 1,280 [50.39], three off, square cut
1,195 [47.05]
298 [11.75]
797 [31.37]
525 [20.67]  CTD post
350 [13.78] anode
50 [1.97]
127 [5.00]
151 [5.95]  rail center
304.8 [12.00]
850 [33.46]
490 [19.29]
guide plate (13), center
153 [6.02] left of and
135 [5.31] above the
middle of the triangle
saddle plates (9), 1/4 in,
300 x 60 [11.81 x 2.36],
200 [7.87] each side of
mid-rail, level within 1
anode (19) on 1/4 in tab,
330 [12.99] from foot A
anode 225
[8.86] from A
anode 300
[11.81] from
middle
upright U1
upright U2
cross rail (4), 100 [3.94]
below the middle, coped
both ends to the rails
see FOOT PLAN
for eyes and bolts
deployment eye (18)
85° clockwise from
the outward line
bridle eye (17)
118° clockwise from
the outward line
3 bolts (20) on 230 [9.06]
bolt circle, 60°, 180°
and 300° from the
outward line
eyes point at the
hook line
holes 14.3 [9/16] dia
counterbore 32 [1-1/4]
x 25.4 [1.00] deep
end cap (12),
1/4 in, all round
drain hole 10 [3/8], lowest
point, both ends of each rail
5 mm [3/16] fillet both
sides, all along the disc
nyloc on top,
where it can
be seen
clamp tabs (7): middles 250 [9.84] and
450 [17.72] above underside of feet
three brackets (14), see HR3-04

--- page 3 of 8 ---
Above the head
Top
Cone radius
there
Near face,
grown
Clear by
CTD
1,050
520
582
63
CTD post
850
352
514
162
Pop-up canister
669
200
244
44
ERIE BASIN OCEAN INSTRUMENTS, INC.
Van Dyke Street, Brooklyn, New York    Client: Morningside River Institute
HR-3 BOTTOM FRAME, STATION HR
Profiler and battery mounting, keep-clear cone
DRAWING
HR3-03
SHEET / REV
3 of 8 / 0
SCALE, 11 x 17
1:5, 1:4, 1:15
DATE
16 Oct 2026
Dimensions in mm, inches in [ ].  Third-angle projection.  Drawn:              Checked:            
PROFILER MOUNT, 1:5
seen from side C, foot A to the right
PROFILER CLAMP (8), PLAN, 1:4
two sets, each two layers of 1/2 in acetal
KEEP-CLEAR CONE, 1:15 (front view)
40° from the edge of the 200 mm head; beams at 25°
beam 25°
cone 40°
CTD
I-4
mm, measured across from the profiler axis, 15 mm growth on. The canister looks inside the cone
in this view only because it stands behind it. Nothing else reaches the height of the head, and the
bridle is tied down below it.
BATTERY SADDLE (9, 10), 1:4
two sets, 400 [15.75] apart, seen along rail A-C
BATTERY CANISTER (I-2)
Canister touches acetal and rubber only. No
bolt passes through it or rests on it. With the
cable off, a meter from canister to frame must
read more than 1 megohm, dry.
Plug end toward foot C. Cable runs inside the
triangle, tied to the cross rail, to the profiler.
Nearest point of canister to compass: 447 mm.
Maker asks for 400. Keep the saddles on their
marks: 200 each side of mid-rail A-C, canister
centered.
PROFILER (I-1)
Set-up order
1. Measure the CLAMP bands on s/n 2217 first. The
    guide does not give their height. 100 and 300 above
    the base of the housing are assumed here; the slots
    give 20 either way.
2. Fit rubber to the halves, close them on the tabs.
3. Head face 550 [21.65] above the underside of the
    feet, ± 5. Level within 1° across the head.
4. Beam 3 mark toward foot A. Write down the offset
    between beam 3 and a sighted line B to C.
5. Zinc oxide paste on the faces only, under 1 mm.
COMPASS CHECK BEFORE IT LEAVES THE SHOP
Calibrate on the finished frame with every battery
and instrument fitted, outdoors, well away from
vehicles, buildings and the boat.
Pass: routine reports 5° or less, then eight headings
against a sighting compass agree within 2° (R4).
If it fails, find what pulls the needle and move or
replace it. It cannot be calibrated away (guide 5.2).
Likeliest culprits: cold-worked bolts near the
profiler, weld metal at U1 and U2, and whatever is
inside the pop-up canister, 259 [10.2] from the compass.
550 [21.65]  head
250 [9.84]
200 [7.87]
490 [19.29]
298 [11.75]
R130 [5.12]
300 [11.81]
250 [9.84] bolts
123 [4.83]
40
28
28
right-angle plug, 60 [2.36] below
compass, 460 [18.11]
up, 90 below the head
bolt (21) in a slot 10.5 x 50
[0.41 x 1.97]: ±20 up or down
to meet the maker's CLAMP bands
upright (6)
neoprene 1/8 in
(3.2; guide asks
for 3 or more)
tab (7), 33 x 90 x 1/4 in,
welded to the upright
3/8-16 x 3 in (21),
lands 25 [1.00] deep
each side of the tab
bore 195.7 [7.70] with rubber in:
halves stop on the tab, rubber is
squeezed 0.35, about 0.4 MPa.
Guide limit 0.5 MPa. Do not
open up or shim.
bridle leg C rides on the caps,
31 [1.2] clear of the aluminum, in a
shock-cord tie at each cap
saddle plate (9), 1/4 in,
welded along the rail
neoprene 1/8 in;
bore 205.7 [8.10]
acetal, two layers 1/2 in;
cap radius 125 [4.92]

--- page 4 of 8 ---
ERIE BASIN OCEAN INSTRUMENTS, INC.
Van Dyke Street, Brooklyn, New York    Client: Morningside River Institute
HR-3 BOTTOM FRAME, STATION HR
Pop-up canister cradle, CTD and pinger mounting
DRAWING
HR3-04
SHEET / REV
4 of 8 / 0
SCALE, 11 x 17
1:6, 1:4, 1:8
DATE
16 Oct 2026
Dimensions in mm, inches in [ ].  Third-angle projection.  Drawn:              Checked:            
float
release and
45 m of line
POP-UP CANISTER IN ITS CRADLE, 1:6
GUIDE PLATE (13), PLAN, 1:6
1/4 in plate, 316L, sits on the rails
CTD CLAMP (11), PLAN, 1:4
two sets, at 560 [22.05] and 790 [31.10] above the feet
CTD ON ITS POST, 1:8
seen from side B-C, over foot B
PINGER CLAMP (11), SECTION, 1:4
two sets, 120 [4.72] apart, on rail B-C
WHY THE CANISTER LIFTS OUT
The line runs out of a closed 40 mm eye in the base. Once the float is up, any pull on
the line comes onto that eye. If the canister were bolted down, the frame would be lifted by
one side of the canister and would come up tilted.
So the canister is not bolted. It stands in the cradle and is held down by three shock-cord
lashings. When the capstan takes the strain the lashings let go, the canister rides up on
the line, and the pull goes straight into the bridle ring. The frame hangs level and the
canister comes aboard ahead of it.
Hold-down, all three lashings together:
   set to 60 lb ± 10 with a hand scale. The canister pushes up with 8 lb in still water.
   must let go below 200 lb. Try it on deck before every deployment.
Before cutting metal: check the eye on the real PR-30. If the line can be led out of it,
the cradle still works and nothing changes.
Nothing may cross above the canister. The float leaves straight up.
NOTES
All clamps: two layers of 1/2 in acetal, pinned by the clamp bolts. Break all edges.
All rubber: neoprene 1/8 in, bonded to the acetal, not to the instrument.
Bolts 3/8-16 x 3 in, 316, nyloc, nickel-free anti-seize. Close the halves and stop.
Pads and rub blocks: one bolt each, heads sunk below the face.
CTD turned so that its turbidity window looks away from the post.
Cables: along the rails, tied every 200, slack loop at the profiler plug only.
Nothing is welded within 300 of a fitted instrument.
580 [22.83]
89
669 [26.34]
310 [12.20]
R170 [6.69]
235 [9.25]
105 [4.13]
228 [8.98]
132 [5.20]
1,050 [41.34]  intake
850 [33.46]
clamp zone 350
57.7 [2.27]
138 [5.42]
80 [3.15]
rail A-B
line tail, 1.0 m, to the
bridle ring at foot A
three shock-
cord lashings
collar (16)
rub block
(15), UHMW
bracket (14)
seat pad (15)
40 eye in the
base (maker)
outside R200 [7.87]
three brackets (14) at 30°,
150°, 270°: 1/4 in flats 40
wide, 105 down, 64 in, WELDED
to an L, not bent
three rub blocks at 90°, 210°,
330°: 60 x 38 x 1/2 in, 3 mm
clear of the canister
two lugs 60 [2.36] wide,
welded to the cross rail
post (5), bore 33.0
[1.30], no rubber
bore 105.7 [4.16],
neoprene 1/8 in
3 bolts (21), lands 28
[1.10] each side
100 [3.94] clear all round
the intake
rail B-C
pinger (I-5), middle
300 [11.81] from mid-rail
toward foot B

--- page 5 of 8 ---
Piece
Size
Carries, lb
Rated, lb
Bridle leg (22), three sharing
5/16 wire
498
1,500
Bridle leg, if only two share
5/16 wire
747
1,500
Shackles (23)
1/2 in
747
2,200
Pad eyes (17, 18)
3/8 plate
747
2,000
Rings (24), ring-to-ring shackle
1/2 x 4 in
1,307
3,300 / 2,200
Pop-up line at break-out
10 mm
815
5,200 breaks
Deployment rope, each part
10 mm
205
5,200 breaks
Trip hook (three free ends)
to suit
526
1,500 or better
ERIE BASIN OCEAN INSTRUMENTS, INC.
Van Dyke Street, Brooklyn, New York    Client: Morningside River Institute
HR-3 BOTTOM FRAME, STATION HR
Bridle, deployment sling and stowing
DRAWING
HR3-05
SHEET / REV
5 of 8 / 0
SCALE, 11 x 17
1:20, 1:16, 1:4
DATE
16 Oct 2026
Dimensions in mm, inches in [ ].  Third-angle projection.  Drawn:              Checked:            
ON THE RECOVERY BRIDLE, 1:20
front view
ON THE RECOVERY BRIDLE, 1:20
side view
ON THE DEPLOYMENT SLING, 1:20
recovery bridle already tied down underneath
BRIDLE TIED DOWN, 1:16
as it goes over the side
T1
T2
T3
T4
T5
T6
T7
T8
T9
T10
STOWING TIES
T1, T2    leg B along the outside of rail A-B
T3, T4    leg C on the two battery saddle caps
T5, T6    leg A, doubled back on itself
T7, T8    both rings, flat on foot A
T9, T10   pop-up line tail, no slack loops
Each tie: 300 of 1/4 in shock cord round the rail or cap,
closed with a plastic snap hook (25). Ten here, three on the
canister, one spare.
They hold the gear down for six months and let go when
the pop-up line comes tight. If a tie should fail early the
wire rope sinks and lies on the frame: the lowest edge of
the keep-clear cone is at 550 and no leg is tied higher than
430. The pop-up line tail may float, so it is kept short and
tied twice.
Photograph the ties from above before it goes over.
In air, growth on, with the 1.3 from KD-4; pop-up line is the static pull. See calculations, sheet Lifting.
RIGGING NOTES
Bridle legs 1,450 [57.1] eye to eye, the three alike within 3 [1/8]. Swaged thimbles, 316.
Pin to pin with a shackle at each end: 1,550 [61.0].
Deployment legs: 10 mm rope, 4.0 m [13 ft] each, spliced eyes both ends, made up
to the same apex height. They go home with the boat.
All shackle pins moused with 316 or plastic tie, never plain steel wire.
RINGS, 1:4
made up for recovery
1,516 [59.67]  apex
1,770 [69.7]  hook seat
pick-up ring (24):
davit hook goes here
bridle ring (24): three
legs and the pop-up line
all three legs
stand 61°
above level
legs (22)
center of gravity stays within 12 [0.5]
of this line in every condition,
so it hangs within 1° of level
deployment ring
trip hook holds
the three free ends
trip line to deck
each leg is one rope
down and back
through a shackle
pick-up ring,
free for the
davit hook
shackle (23)
bridle ring
pop-up line
tail, spliced
eye and
shackle
legs A, B, C,
a shackle each

--- page 6 of 8 ---
Davit check, lb
Going out
Coming in
Weight in air at the surface
809
1,005
Davit may take at 7.5 ft: 1,365 / 1.3 - 35
1,015
1,015
In hand
206
10
In hand with canister aboard first
99
In water, on the lowering or pop-up line
569
619
ERIE BASIN OCEAN INSTRUMENTS, INC.
Van Dyke Street, Brooklyn, New York    Client: Morningside River Institute
HR-3 BOTTOM FRAME, STATION HR
Going in: davit reach and deployment
DRAWING
HR3-06
SHEET / REV
6 of 8 / 0
SCALE, 11 x 17
1:30
DATE
16 Oct 2026
Dimensions in mm, inches in [ ].  Third-angle projection.  Drawn:              Checked:            
rail cap
DAVIT AND FRAME, 1:30
hook at its highest; boat outline is a sketch, KD-4 gives the figures
9 in clear line
deck
REACH AS IT TURNS, 1:30
looking down; M. Schultz, point 1
LOADS
At 8 ft the davit may take only 950 lb. If the hook has to
go out past 7.5 ft for any reason, stop and come back in.
Deck: one 24 x 24 in plywood pad under each foot. Bare
feet would load the deck to about 430 lb per sq ft against
a limit of 150; on pads it is under 90.
ON DECK
Four people with the captain. Two tag lines, on feet B and C,
to slow the turning, not to hold it square.
Slack water only: 25 minutes either side.
Davit certificate runs to 12 March 2027.
NEEDED FROM THE BOAT
Trip hook, 1,500 lb or better, and its trip line.
Lowering line, 25 m, for the capstan. KD-4 does not say
whether the davit wire reaches 16 m, so this plan does not
count on it.
Captain to confirm both before 19 October.
ON DECK
Pads under the feet. Bridle tied down and photographed from
above. Canister hold-down tried with a hand scale. Nothing over
the canister, nothing over the profiler. Sling on, trip hook locked.
OVER THE SIDE
Davit hook in the deployment ring. Hook radius set to 7.5 ft and left
there. Lift 1 ft over the rail, swing, lower. Let it turn.
809 lb on the hook in air.
JUST UNDER THE SURFACE
Lowering line, already made fast to the deployment ring, takes the
weight on the capstan (569 lb in water). Davit hook taken off with
the pole. Same change-over as recovery, the other way round.
ON THE BOTTOM, LET GO
Line goes slack. Wait a minute, take the fix, pull the trip line. The
three ropes run out of their shackles and come up with the ring.
The recovery bridle has not moved. Ping the release once.
14 to 15.5 m of water
(depth not to scale)
hook radius 7.5 ft [2,286]
3.5 ft
9 in
977 [38.5] reach
8 ft max
2.2 ft (1 ft min)
furthest point of the frame
sweeps this circle as it turns,
growth and 12 mm of swing in
bridle tied,
photo taken
tag lines
on B and C
lowering line,
over the capstan
sling comes
home empty
1
2
3
4

--- page 7 of 8 ---
Design current, 1.30 m/s, full growth
Newtons
Pounds
Push of the water on the frame
402
90
Weight in water, growth not counted
2,477
557
Grip: weight x 0.25
619
139
Grip / push (R1 asks 1.5)
1.54
Against tipping (R1 asks 1.5)
6.4
Pressure under heaviest foot, kPa (15 allowed)
13.8
ERIE BASIN OCEAN INSTRUMENTS, INC.
Van Dyke Street, Brooklyn, New York    Client: Morningside River Institute
HR-3 BOTTOM FRAME, STATION HR
On the bottom, and coming back
DRAWING
HR3-07
SHEET / REV
7 of 8 / 0
SCALE, 11 x 17
1:12
DATE
16 Oct 2026
Dimensions in mm, inches in [ ].  Third-angle projection.  Drawn:              Checked:            
keep-clear cone
ON THE BOTTOM AFTER SETTLING, 1:12
feet 50 mm down, bridle tied, six months of listening
firm fine sand
soft silt
0.80
0.94
1.02
1.06
m/s in the
design flow
The frame may land facing any way. The factors
are for the worst heading.
Bridle: every leg at or below 430 above the feet,
none over the canister or the profiler.
Heading, pitch and roll in the profiler record
will show it at once if the frame ever moves.
LIMITS FOR THE CAPTAIN
Pop-up line takes weight in water with growth, 619 lb, plus suction on the feet, 197 lb: 815 lb.
Capstan limit 1,500 lb. Line breaks at 5,200 lb. If it has not moved at 1,200 lb, hold the strain and wait;
suction lets go with time. Do not snatch, do not tow (KD-4 rule f).
Load cell on the hook. If it reads more than 1,015 lb as the frame clears the water, set it back to the surface
and scrape or hose before going on. Expected with everything on: 1,005 lb; with the canister aboard first: 916 lb.
Swap to the davit hook happens with the whole frame under water, so nothing is lifted twice in air.
CALL IT UP
At slack. Release fires, float comes straight up with the line.
Take the float aboard, put the line on the capstan.
(depth not
to scale)
BREAK IT OUT
Haul slowly. Canister hold-down lets go first, ties next, then the bridle
comes tight and the feet break out, about 815 lb. The frame hangs level.
CHANGE OVER UNDER THE SURFACE
Stop with the frame still under. Reach the pick-up ring with the pole, put
the davit hook in. Take the weight on the davit, slack the line, hand the
empty canister aboard.
ABOARD
Hook at 7.5 ft. Lift clear of the water slowly and let it drain. 1 ft over
the rail, in, and down on the three plywood pads. Nothing is left in
the river (R7).
1,000 [39.4]
500 [19.7]
77
float, 12 kg
of lift
canister has let go,
rides on the line
bridle has
pulled out
pick-up ring, 0.7 m
out of the water
tag lines
5
6
7
8

--- page 8 of 8 ---
Item
Description
Stock code
Draw or buy
Size, cutting, notes
1
Foot discs, 12 in dia x 2 in, 316L
B-212
6 each
Two per foot. Three 9/16 in holes; lowest disc counterbored 1-1/4 in dia x
1 in deep from below
2
Top discs, 12 in dia x 1 in, 316L
B-211
3 each
One per foot, welded to the rails
3, 4
Base rails and cross rail: pipe 1-1/2 in sch 40, 316L
P-103
17 ft
From one 21 ft length: 3 x 1,280 and 1 x 1,065 mm = 16.1 ft, plus kerf
5, 6
CTD post and profiler uprights: pipe 1 in sch 40, 316L
P-101
5 ft
1 x 683 and 2 x 323 mm, coped to the rail
7, 9, 13, 14, 12
Tabs, saddle plates, canister guide and brackets, end caps, anode
tabs: plate 1/4 in, 316L
B-201
4 sq ft
Nest from one piece, small parts from inside the guide ring
8, 10, 11, 16
Clamps, saddles and collar: acetal sheet 1/2 in
D-301
10 sq ft
Each clamp is two layers, 1 in thick. Cut the profiler halves from inside
the collar ring
15
Canister seat pads and rub blocks: UHMW 1/2 in
D-302
1 sq ft
8-11
Neoprene 1/8 in under every clamp
D-306
3 sq ft
17
Pad eyes for the recovery bridle, 316L
H-513
3 each
Weld to top disc
18
Pad eyes for the deployment sling, 316L
H-513
3 each
Weld to top disc
19
Anodes, Al-Zn-In, 2 lb
A-402
4 each
On 1/4 in tabs welded to the rails
20
Foot bolts, 1/2-13 x 5 in, 316
H-501
9 set
Three per foot
21
Clamp bolts, 3/8-16 x 3 in, 316
H-502
38 set
Profiler 4, saddles 8, CTD 6, pinger 4, collar 2, anodes 8, seat pads and
rub blocks 6
22
Bridle legs, 5/16 in 316 wire rope, 1,450 mm eye to eye
H-522
3 each
Cut and swaged to match within 3 mm
23
Shackles, 1/2 in bow, safety pin, 316
H-511
12 each
Bridle 6, ring to ring 1, pop-up line 1, deployment sling 3, trip hook 1
24, 26
Master rings, 316, 4 in
H-523
3 each
Bridle ring, pick-up ring, deployment ring
25
Shock cord 1/4 in for stowing
H-531
30 ft
Bridle ties and canister hold-down
25
Plastic snap hooks
H-532
14 each
Let go when the pop-up line comes tight
-
Weld wire and gas, 316L
F-601
4 lb
-
Passivation paste
F-602
1 lot
After welding, whole frame
-
Anti-seize, nickel-free
F-603
1 each
All threads
26
Deployment sling: three 10 mm rope legs, 4.0 m each with eyes, and a
quick-release (trip) hook, 1,500 lb or better
none
1 lot
NOT ON THE PRICE LIST. Allowance; quote needed. Nothing to pay if Kestrel
already carries a trip hook
Stock
Material standard to ask for
Pipe
ASTM A312 TP316L, seamless or welded and annealed, sch 40
Plate, discs
ASTM A240 / A479 316L, annealed. Discs saw cut, not sheared
Bolts, nuts
316, A4-70 or ASTM F593 group 2, nylon insert nuts
Filler
ER316L, low ferrite
Wire rope
316, 7 x 19, swaged 316 thimbles
Acetal
black copolymer sheet, 1/2 in
Neoprene
60 durometer, 1/8 in
ERIE BASIN OCEAN INSTRUMENTS, INC.
Van Dyke Street, Brooklyn, New York    Client: Morningside River Institute
HR-3 BOTTOM FRAME, STATION HR
Parts and materials list, finish, checks
DRAWING
HR3-08
SHEET / REV
8 of 8 / 0
SCALE, 11 x 17
none
DATE
16 Oct 2026
Dimensions in mm, inches in [ ].  Third-angle projection.  Drawn:              Checked:            
PARTS AND MATERIALS (prices and stock are in the calculations, sheet Materials and cost: total 4,848 dollars against 6,000)
MATERIALS
FINISH AND TOLERANCE
Weld, pickle and passivate. No paint: there is nothing to hide rust and
nothing to flake. Anodes and their tabs stay bare.
Zinc oxide paste on the profiler faces only.
General tolerance ± 3 mm on the weldment, ± 1 mm on drilled parts,
± 0.3 mm on clamp bores.
NOT ON THIS FRAME
No carbon steel, galvanized or zinc-plated part anywhere, shop shackles
and lifting gear included, once the compass is calibrated.
No aluminum touching stainless. No bare lead. No rope that floats.
CHECKS IN THE SHOP, IN THIS ORDER
1. Measure CLAMP bands on profiler s/n 2217 and the base eye, shell diameter
    and weight of the PR-30 before cutting clamps and cradle.
2. Hand magnet on every disc, pipe, bolt, shackle and weld.
3. Weigh the bare frame in air, then complete: expected 797 lb ± 15.
    Over 815 lb, tell engineering before the boat is loaded.
4. Weigh it complete in the test tank or off the dock: expected 557 lb.
    Under 542 lb the sliding factor falls below 1.5; tell engineering.
5. Hang from the bridle, then from the deployment sling: level within 2°.
6. Load test on the bridle: 1,310 lb, ten minutes.
7. Pull the pop-up line tail straight up by hand winch with the frame
    chained down: ties and canister let go below 200 lb, bridle runs free.
8. Trip the deployment sling ten times with the weight off. No snags.
9. Meter: canister and CTD to frame, more than 1 megohm, dry.
10. Compass calibration and swing, HR3-03.
SMALL PARTS, 1:4 (two layers of 1/2 in where acetal; 1/4 in plate where 316L)
7  CLAMP TAB
4 off; slot 10.5 wide,
17.5 from welded edge
9  SADDLE PLATE
2 off; two holes 10.5 dia; weld to rail over the middle
14  BRACKET, SIDE
3 off; both flats 40 wide; fillet inside and out
16  HOLD-DOWN COLLAR, 1:6
one set, two halves, rubber lined, middle 412 above the feet
12  ANODE TAB
4 off; match holes to the anode strap
15  RUB BLOCK
3 off; UHMW 1/2 in; one bolt through a 10.5 hole in the guide plate edge
33
90
50
300 [11.81]
250 [9.84]
60
105
64
R157.9 [6.22]
150 [5.91]
40
60
38
seat pad (15)
56 x 36 x 1/2 in
outside R182.5 [7.19]
3 holes 11 dia for
the lashings
bolt lugs 36 x 56,
lands 28 each side
slot 6.8 wide x 6 deep in the
back face, sits on the guide plate edge
```
