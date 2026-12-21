# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## GF-45F\_Materials\_Recommendation\_Memo.docx

[Open the file](output/GF-45F_Materials_Recommendation_Memo.docx) · Word document, 43 KB

| **To**      | Vikram Wheeler, Director of Product Engineering                                                |
|-------------|------------------------------------------------------------------------------------------------|
| **From**    | Miguel Lawrence, Materials Engineering                                                         |
| **Copy**    | Bonnie Torres, Bryan Hunt, Diana Snyder, Harold Woods, Alan Murray, Ronald Drummond            |
| **Date**    | October 23, 2026                                                                               |
| **Program** | NP-2614. Basis: PP-2614 Rev B, SK-2614 Rev A, BOM P3, MDT-07 Rev 14, price sheet of October 13 |

#### 1. Recommendation

I recommend the six materials in the table below. Each one meets every requirement in section 5 of the plan. Together they weigh **199.2 lb** against the 205 lb target and cost **\$473.59** per vehicle against \$500. That is 28.3 lb lighter than the preliminary BOM; the plan asked for 23.

All six placeholders change, because none of them meets its requirements. The bus bar has to be copper; section 2 gives the reason for Diana.

**Your signature on the last page approves** the materials and callouts for design freeze on October 29, and two long-lead orders for November 2: the leg plate (\$9,100 minimum order) and the cover sheet (\$8,200 minimum order). The leg plate is the tight one. It arrives January 4, two weeks before pilot parts are due.

| **Part (qty)**              | **Recommended**                       | **Placeholder**                | **BOM P3, lb** | **New, lb** | **BOM P3, \$** | **New, \$** |
|-----------------------------|---------------------------------------|--------------------------------|----------------|-------------|----------------|-------------|
| 2614-110 Leg side plate (4) | A572 Gr 50 with S5 CVN, 1/2 in        | A36, 5/8 in                    | 179.4          | 143.5       | 139.90         | 130.59      |
| 2614-220 Drive tread (2)    | MDI/PTMEG polyether urethane, 85A     | TDI/polyester, 95A             | 6.9            | 5.8         | 58.30          | 57.26       |
| 2614-310 Bus bar (2)        | C11000 H02 copper, 1/4 in, tin plated | 6101-T6 aluminum, 3/8 in, bare | 3.1            | 6.9         | 12.17          | 55.31       |
| 2614-325 Contact plate (2)  | C18200 TH04 chromium copper, 0.375 in | C11000 H04 copper              | 2.9            | 2.9         | 20.88          | 47.67       |
| 2614-345 Resistor board (2) | G-7 glass/silicone, 0.250 in          | G-10/FR-4                      | 0.8            | 0.7         | 10.00          | 21.37       |
| 2614-510 Cover set (1)      | PC/ABS, flame retardant, 0.187 in     | ABS, 0.187 in                  | 34.4           | 39.4        | 89.44          | 161.39      |
| **Six parts**               |                                       |                                | **227.5**      | **199.2**   | **330.68**     | **473.59**  |
| **Plan target, max**        |                                       |                                |                | **205**     |                | **500**     |

Weights and costs are per vehicle. Costs are net part weight times price, plus \$5.60 of tin plate on the bus bars, as the plan sets out. Scrap and paint are not in them. The new materials cost about \$143 more per vehicle than the placeholders, or \$21,400 a year at 150 vehicles. With the six parts updated and everything else at BOM P3, the vehicle is at 5,465 lb against 5,500.

#### 2. Part by part

##### 2614-110 Outrigger leg side plate: A572 Gr 50 with S5 CVN, 1/2 in

**Why it wins.** The weld fatigue limit and the 0.033 in deflection limit are the same for every steel, and deflection needs at least 0.469 in of plate. So 1/2 in is the thinnest stock size that works, and a stronger grade cannot go thinner. At 1/2 in the factor on yield is 2.59 (2.0 needed), the weld stress range is 12.9 ksi (14 allowed) and the wheel deflects 0.031 in. This is the cheapest plate with the 20 ft-lb at -20F that ES-114 requires.

**Second.** A656 Gr 80 with CVN, also 1/2 in. Same weight, \$24.40 more per vehicle, and a 10-week mill order.

**Placeholder.** A36 at 5/8 in is strong and stiff enough but has no guaranteed toughness. The clean crack check after 11 weeks in the trial does not change that. Plain A572 fails the same way, and A709 Gr 50T2 is tested only at +40F.

[TABLE]

##### 2614-220 Drive wheel tread: MDI/PTMEG polyether urethane, 85A

**Why it wins.** It is the only compound that meets all four requirements: 820 lb per inch of width (743 needed), stiffening at -58F (-30F), wet frost friction 0.50 (0.45) and hydrolysis rating A.

**Second.** Nothing else passes. The 75A version of the same compound is closest, but carries only 560 lb per inch. The 90A TDI polyether carries the load but has 0.41 friction and a B for hydrolysis.

**Placeholder.** The 95A polyester stiffens at -5F, has 0.36 friction and rates D in water. Alan saw all three at Zuiderveen: flat spots, skating at the freezer door, and sticky, shedding edges.

[TABLE]

##### 2614-310 Bus bar: C11000 H02 copper, 1/4 x 1-1/2 in, tin plated

**Why not aluminum.** It comes down to voltage drop in the space available. At 400 A and 70C, 6101 at the full 3/8 in tray depth drops 29.6 mV, and the limit is 26. It would need to be 0.426 in thick. The more conductive 1350 also misses, at 27.1 mV and 0.391 in. At room temperature 6101 does look fine (25.0 mV), but the bar runs hot. Tin plate would have dealt with the white powder Alan found at the joints, but not with the drop. If the tray ever grows to take a 1/2 in bar, tin-plated 6101 would work and save 2.7 lb.

**Why it wins.** Copper at 1/4 in drops 24.7 mV and is the cheapest conductor that passes. It adds 3.8 lb and \$43 per vehicle over the placeholder, and both targets still hold. The plate is there because the joints are bolted to tin-plated lugs and get wet. The callout asks for square corners because a full-round edge removes enough copper to use up the margin.

**Second.** C10200 oxygen-free copper, same size, \$11.74 more per vehicle. C11000 in H04 temper ties on cost and is an acceptable substitute.

[TABLE]

##### 2614-325 Charge contact plate: C18200 TH04 chromium copper

**Why it wins.** It is the cheapest alloy that keeps both properties: 80% IACS (75 needed) and 76 HRB after 1,000 hours at 400F (65 needed).

**Second.** C18150 chromium zirconium copper, 79 HRB after the same soak. It costs \$9.53 more per vehicle and takes 5 weeks instead of 3. C15000 conducts better (93%) but ends at 59 HRB.

**Placeholder.** C11000 H04 starts at 50 HRB and falls below 10 after the soak. That fits the dished, file-soft plates from the trial.

[TABLE]

##### 2614-345 Brake resistor mounting board: G-7 glass/silicone

**Why it wins.** Temperature index 220C (210 needed), V-0, and 12.5 ksi flexural strength at 400F. The shock load puts 2.64 ksi in the board, so the factor is 4.7 (4.0 needed). It is the cheapest board that passes.

**Second.** Silicone-bonded mica. It is stronger hot, but costs \$14.87 more per vehicle, takes 5 weeks, and delaminates at the bolts without bushings.

**Placeholder.** G-10 has a 130C index and a factor of only 3.0 at 400F, which fits the blistered boards and loose bolts. G-11 is strong enough, but its index is 180C.

[TABLE]

##### 2614-510 Cover set: flame-retardant PC/ABS, 0.187 in

**Why it wins.** It is the only sheet that meets every requirement: Izod 4.2 ft-lb/in at -20F (2.0 needed), V-0 from 0.060 in, HDT 185F (160F) and a B in FrostGuard QX. Matching the stiffness of the GF-45 cover takes 0.178 in, so 0.156 is too thin and 0.187 is the stock size. It ends up 16% stiffer than today.

**Second.** Nothing else passes. Flame-retardant polycarbonate is closest, but rates D in the floor cleaner and crazes at formed corners. Flame-retardant ABS gets only 0.9 ft-lb/in cold.

**Placeholder.** General purpose ABS gets 1.2 ft-lb/in at -20F, which fits the eight cracks in the trial, and is rated HB, not V-0.

[TABLE]

#### 3. Order and settle early

Pilot parts are due in house January 18. The first three rows can move the January 25 build; the others are smaller points to close.

| **What**                                                                           | **Who and when**                                        | **Why**                                                                                                                                                                                                                                                                                  |
|------------------------------------------------------------------------------------|---------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Order the leg plate.** A572 Gr 50 with S5, 1/2 in                                | Harold, PO by Nov 2                                     | 9-week mill order, in January 4, leaving 14 days to make the legs. The 10,000 lb minimum is 70 vehicles of legs. Combine it with the 1/2 in plate for the chassis, which is the same spec. Ask too whether tested 1/2 in plate is left from the mule: the four pilots need only 574 lb.  |
| **Hold a fallback for the plate.** A514 Gr B, 1/2 in, CVN at -20F stated on the PO | Harold and Bryan, decide by Nov 23                      | Meets every requirement and takes 6 weeks, so it can still arrive January 4. Use it only if the mill date slips: \$7,750 minimum order, preheat and heat-input control at the weld, and \$565 per vehicle for the six parts.                                                             |
| **Settle the cover color, then order the sheet**                                   | Ronald, color by Oct 29. Harold, PO by Nov 2            | The 2,000 lb minimum is per color and covers 51 vehicles. 6 weeks, in December 14, leaving five weeks to form. The plan names no color, so I used black from the BOM. A second color means a second \$8,200 order. Tell the former it is PC/ABS, so drying and mold shrinkage are right. |
| **Get eight hubs to Rollcast**                                                     | Harold, PO by Nov 2, hubs there by Dec 14 at the latest | Treads take 5 weeks and are cast onto our hub, 2614-210.                                                                                                                                                                                                                                 |
| **Fit of the bus bar in the tray**                                                 | Diana and Bryan, Oct 29                                 | A 1/4 in bar is loose in a slot sized for up to 3/8. Check how it is held, and bolt length.                                                                                                                                                                                              |
| **Meaning of the 5 g shock**                                                       | Diana, Oct 29                                           | I took 5 g as the total load. If the bank's own weight comes on top, the G-7 factor drops to 3.95 and mica becomes the choice.                                                                                                                                                           |
| **Leg weld procedure**                                                             | Bryan, before the first leg weld                        | ES-114 as quoted covers the plate. The weld metal should also be good for 20 ft-lb at -20F. The chassis procedure may already cover it.                                                                                                                                                  |
| **Supplier certification**                                                         | Harold and me, with the POs                             | Our data table gives typical values for hot hardness, hot flexural strength and cold Izod. The callouts make the plan limits minimums, so suppliers need to accept them. Also ask Lakeshore about tin plate in long cold service.                                                        |

The copper, chromium copper and G-7 take 2 to 3 weeks and only need to go out with the November 2 orders. All first orders at their minimums come to about \$20,000. Copper is priced at the October 12 metal value and will move; the \$500 target holds until bus bar copper passes about \$11/lb, against \$7.20 now. Calculations and every candidate compared are in GF-45F_Materials_Selection_Workbook.xlsx.

#### 4. Approval

Materials and callouts for the six parts, and the November 2 orders for leg plate and cover sheet:

| Vikram Wheeler \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ | Date \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
|-----------------------------------------------------------------------------|-------------------------------------------|

## GF-45F\_Materials\_Selection\_Workbook.xlsx

[Open the file](output/GF-45F_Materials_Selection_Workbook.xlsx) · Excel workbook, 60 KB

**Sheet: Summary**

| GF-45F materials selection: six parts, NP-2614 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Backs up the materials recommendation memo of October 23, 2026. Sources: PP-2614 Rev B, SK-2614 Rev A, BOM P3, MDT-07 Rev 14, price sheet of 2026-10-13. Blue = input, black = formula. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part no. | Part | Qty | Selected code | Material | Thickness, in | Unit weight, lb | Weight per vehicle, lb | Cost per vehicle, \$ | Rank on part tab | Placeholder code | Placeholder in BOM P3 | BOM P3 unit weight, lb | Placeholder weight, lb | Placeholder cost, \$ | Weight change, lb |
| 2614-110 | Outrigger leg side plate | 4 | S-04 | ASTM A572 Gr 50 with CVN (A6 Suppl. S5) | 0.5 | 35.8754 | 143.502 | 130.587 | 1 | S-01 | A36 plate, 5/8 | 44.84 | 179.36 | 139.901 | -35.8584 |
| 2614-220 | Drive wheel tread | 2 | T-04 | MDI / PTMEG polyether urethane, 85A | 0.75 | 2.9214 | 5.8428 | 57.2599 | 1 | T-01 | TDI/polyester urethane, 95A | 3.47 | 6.94 | 58.296 | -1.0972 |
| 2614-310 | Bus bar, battery to contactor | 2 | C-01 | C11000 ETP copper, H02 | 0.25 | 3.4521 | 6.9041 | 55.3097 | 1 | C-13 | 6101-T6 aluminum, 3/8 x 1-1/2, bare | 1.56 | 3.12 | 12.168 | 3.7841 |
| 2614-325 | Charge contact plate | 2 | C-06 | C18200 chromium copper, TH04 | 0.375 | 1.4445 | 2.889 | 47.6685 | 1 | C-02 | C11000 H04 copper, 3/8 | 1.45 | 2.9 | 20.88 | -0.011 |
| 2614-345 | Brake resistor mounting board | 2 | L-04 | G-7 glass/silicone | 0.25 | 0.3685 | 0.7371 | 21.3745 | 1 | L-02 | G-10/FR-4, 1/4 | 0.4 | 0.8 | 10 | -0.0629 |
| 2614-510 | Cover set | 1 | P-03 | PC/ABS, flame retardant | 0.187 | 39.3639 | 39.3639 | 161.392 | 1 | P-01 | ABS, black, 0.187 | 34.4 | 34.4 | 89.44 | 4.9639 |
| Six parts |   |   |   |   |   |   | 199.238 | 473.591 |   |   |   |   | 227.52 | 330.685 | -28.2815 |
| Against the plan |   |   | Target | Result | Margin | Status |   |   |   |   |   |   |   |   |   |
| Combined weight, lb (PP-2614 sec. 4) |   |   | 205 | 199.238 | 5.7615 | Met |   |   |   |   |   |   |   |   |   |
| Combined material cost incl. plating, \$ (PP-2614 sec. 4) |   |   | 500 | 473.591 | 26.409 | Met |   |   |   |   |   |   |   |   |   |
| Vehicle weight, lb (sec. 3), six parts updated, all else at BOM P3 |   |   | 5500 | 5464.84 | 35.1615 | Met |   |   |   |   |   |   |   |   |   |
| Runner-up for each part |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part no. | Second place |   | Code | Meets all? | Cost per vehicle, \$ | Cost + \$3/lb x weight, \$ | Selected, cost + \$3/lb, \$ | Why it lost |   |   |   |   |   |   |   |
| 2614-110 | ASTM A656 Gr 80, Type 7, with CVN |   | S-06 | YES | 154.982 | 585.487 | 561.091 | Same thickness and weight, costs more. 10-week mill order. |   |   |   |   |   |   |   |
| 2614-220 | MDI / PTMEG polyether urethane, 75A |   | T-05 | no | 55.5622 | 72.925 | 74.788 | Nearest miss. Meets the other three but carries 560 lb/in against 743 needed. |   |   |   |   |   |   |   |
| 2614-310 | C10200 OF copper, H02 |   | C-03 | YES | 67.0467 | 87.759 | 76.022 | Same 1/4 bar and drop within 1%. Costs more. C11000 H04 (C-02) ties the selection and may be substituted. |   |   |   |   |   |   |   |
| 2614-325 | C18150 chromium zirconium copper, TH04 |   | C-07 | YES | 57.2022 | 65.869 | 56.336 | Meets both limits at 79 HRB after soak. Costs more, 5 weeks instead of 3. |   |   |   |   |   |   |   |
| 2614-345 | Phlogopite mica, silicone bonded |   | L-05 | YES | 36.2456 | 39.107 | 23.586 | Stronger hot, but heavier, costs more, and needs bushings at the bolts. |   |   |   |   |   |   |   |
| 2614-510 | Polycarbonate, flame retardant |   | P-04 | no | 211.87 | 332.939 | 279.484 | Nearest miss. Rated D in FrostGuard QX; crazes at formed corners. |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: 110 Leg plate**

| 2614-110 Outrigger leg side plate, 4 per vehicle |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue = input from the plan, MDT-07 or BOM. Black = formula. Green row = lowest cost after the \$3.00/lb credit among materials that meet everything. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Requirement / input |   | Value | Unit | Source |   |   |   |   |   |   |   |   |   |   |   |
| Wheel load per plate |   | 1350 | lb | PP-2614 sec. 5 |   |   |   |   |   |   |   |   |   |   |   |
| Distance, weld to wheel |   | 24 | in | PP-2614 sec. 5, SK-2614-110 |   |   |   |   |   |   |   |   |   |   |   |
| Plate depth |   | 5.5 | in | PP-2614 sec. 5 |   |   |   |   |   |   |   |   |   |   |   |
| Blank length |   | 46 | in | SK-2614-110 note 2 |   |   |   |   |   |   |   |   |   |   |   |
| Quantity per vehicle |   | 4 |   | BOM P3 |   |   |   |   |   |   |   |   |   |   |   |
| Factor on yield |   | 2 |   | PP-2614 sec. 5 |   |   |   |   |   |   |   |   |   |   |   |
| Dynamic multiplier (static check only) |   | 1.5 |   | PP-2614 sec. 5 |   |   |   |   |   |   |   |   |   |   |   |
| Max deflection at wheel |   | 0.033 | in | PP-2614 sec. 5 |   |   |   |   |   |   |   |   |   |   |   |
| Max thickness |   | 0.625 | in | PP-2614 sec. 5, rack clearance |   |   |   |   |   |   |   |   |   |   |   |
| Guaranteed average CVN |   | 20 | ft-lb | ES-114 sec. 4.2 |   |   |   |   |   |   |   |   |   |   |   |
| At design temperature |   | -20 | F | PP-2614 sec. 2 |   |   |   |   |   |   |   |   |   |   |   |
| Moment at weld, no dynamics |   | 32.4 | kip-in | P x L |   |   |   |   |   |   |   |   |   |   |   |
| Section modulus S = T x D^2 / 6. Inertia I = T x D^3 / 12. Stress = M / S. Deflection = P x L^3 / (3 E I), cantilever from the chassis weld. Required thickness is solved for each check, then the next stock thickness up is taken. If no stock size up to 5/8 works, the row shows results at the … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Code | Grade | Density, lb/in3 | Yield for design, ksi | E, Msi | Guaranteed CVN, ft-lb | CVN test temp, F | Exempt from ES-114? | Fatigue stress range allowed, ksi | T needed, static, in | T needed, fatigue, in | T needed, deflection, in | Governing T, in | Stock T that works, in | T shown, in | Factor on yield |
| S-01 | ASTM A36 | 0.2836 | 36 | 29 | none | - | No | 14 | 0.5355 | 0.459 | 0.4688 | 0.5355 | 0.625 | 0.625 | 2.3341 |
| S-03 | ASTM A572 Gr 50 | 0.2836 | 50 | 29 | none | - | No | 14 | 0.3856 | 0.459 | 0.4688 | 0.4688 | 0.5 | 0.5 | 2.5934 |
| S-04 | ASTM A572 Gr 50 with CVN (A6 Suppl. S5) | 0.2836 | 50 | 29 | 20 | -20 | No | 14 | 0.3856 | 0.459 | 0.4688 | 0.4688 | 0.5 | 0.5 | 2.5934 |
| S-05 | ASTM A709 Gr 50T2 | 0.2836 | 50 | 29 | 15 | 40 | No | 14 | 0.3856 | 0.459 | 0.4688 | 0.4688 | 0.5 | 0.5 | 2.5934 |
| S-06 | ASTM A656 Gr 80, Type 7, with CVN | 0.2836 | 80 | 29 | 20 | -20 | No | 14 | 0.241 | 0.459 | 0.4688 | 0.4688 | 0.5 | 0.5 | 4.1495 |
| S-07 | ASTM A514 Gr B | 0.2836 | 100 | 29 | 20 | -20 | No | 14 | 0.1928 | 0.459 | 0.4688 | 0.4688 | 0.5 | 0.5 | 5.1869 |
| S-09 | ASTM A240 304L | 0.29 | 25 | 28 | none | - | Yes | 14 | 0.7712 | 0.459 | 0.4856 | 0.7712 | none | 0.625 | 1.6209 |
| S-10 | ASTM A240 316L | 0.29 | 25 | 28 | none | - | Yes | 14 | 0.7712 | 0.459 | 0.4856 | 0.7712 | none | 0.5 | 1.2967 |
| S-13 | 6061-T6 / T651 | 0.098 | 15 | 10 | none | - | Yes | 5 | 1.2853 | 1.2853 | 1.3596 | 1.3596 | none | 0.5 | 0.778 |
| Not run, not stocked as plate: S-02 A500 (tube), S-08 4140 (rounds and flats), S-11 17-4PH (bar), S-12 5052 (sheet to 0.125), S-14 A380 (die casting). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 6061 is checked at its weld-zone yield of 15 ksi (MDT-07 note). It would also fail at the full 35 ksi, because fatigue and deflection govern. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 304L and 316L at the sizes shown miss the static check; 304L needs 0.77 in and the limit is 0.625. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Why 1/2 and not 3/8: the fatigue and deflection limits do not depend on steel strength |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T, in |   | Yield needed for FS 2.0, ksi | Stress range, ksi | Limit, ksi | Deflection, in | Limit, in |   |   |   |   |   |   |   |   |   |
| 0.375 |   | 51.4116 | 17.1372 | 14 | 0.0413 | 0.033 |   |   |   |   |   |   |   |   |   |
| 0.5 |   | 38.5587 | 12.8529 | 14 | 0.0309 | 0.033 |   |   |   |   |   |   |   |   |   |
| 0.625 |   | 30.8469 | 10.2823 | 14 | 0.0248 | 0.033 |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: 220 Tread**

| 2614-220 Drive wheel tread, 2 per vehicle |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue = input from the plan, MDT-07 or BOM. Black = formula. Green row = lowest cost after the \$3.00/lb credit among materials that meet everything. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Requirement / input |   | Value | Unit | Source |   |   |   |   |   |   |   |   |   |   |   |
| Wheel load, max |   | 2600 | lb | PP-2614 sec. 5 |   |   |   |   |   |   |   |   |   |   |   |
| Tread width |   | 3.5 | in | PP-2614 sec. 5 |   |   |   |   |   |   |   |   |   |   |   |
| Outside diameter |   | 10 | in | SK-2614-220 |   |   |   |   |   |   |   |   |   |   |   |
| Inside diameter |   | 8.5 | in | SK-2614-220 |   |   |   |   |   |   |   |   |   |   |   |
| Quantity per vehicle |   | 2 |   | BOM P3 |   |   |   |   |   |   |   |   |   |   |   |
| Cold stiffening temperature, max |   | -30 | F | PP-2614 sec. 5 |   |   |   |   |   |   |   |   |   |   |   |
| Wet frost friction, min |   | 0.45 |   | PP-2614 sec. 5 |   |   |   |   |   |   |   |   |   |   |   |
| Hydrolysis rating |   | A |   | PP-2614 sec. 5 |   |   |   |   |   |   |   |   |   |   |   |
| Load per inch of width |   | 742.857 | lb/in | P / W |   |   |   |   |   |   |   |   |   |   |   |
| Volume per tread |   | 76.2818 | in3 | Full ring, SK-2614-220 note 3 |   |   |   |   |   |   |   |   |   |   |   |
| Code | Compound | Specific gravity | Load rating, lb/in | Cold stiffening temp, F | Wet frost friction | Hydrolysis rating | Load margin | Load | Cold | Friction | Hydrolysis | Meets all? | Knocked out by | Weight per vehicle, lb | Material cost per vehicle, \$ |
| T-01 | TDI / polyester urethane, 95A | 1.26 | 1150 | -5 | 0.36 | D | 0.5481 | ok | FAIL | FAIL | FAIL | no | Cold; Friction; Hydrolysis | 6.9453 | 58.3403 |
| T-02 | MDI / polyester urethane, 90A | 1.21 | 950 | -15 | 0.4 | C | 0.2788 | ok | FAIL | FAIL | FAIL | no | Cold; Friction; Hydrolysis | 6.6697 | 58.3596 |
| T-03 | TDI / PTMEG polyether urethane, 90A | 1.09 | 900 | -38 | 0.41 | B | 0.2115 | ok | ok | FAIL | FAIL | no | Friction; Hydrolysis | 6.0082 | 56.1768 |
| T-04 | MDI / PTMEG polyether urethane, 85A | 1.06 | 820 | -58 | 0.5 | A | 0.1038 | ok | ok | ok | ok | YES |   | 5.8428 | 57.2599 |
| T-05 | MDI / PTMEG polyether urethane, 75A | 1.05 | 560 | -65 | 0.55 | A | -0.2462 | FAIL | ok | ok | ok | no | Load | 5.7877 | 55.5622 |
| T-06 | NDI / polyester urethane, 93A | 1.26 | 1400 | -15 | 0.37 | C | 0.8846 | ok | FAIL | FAIL | FAIL | no | Cold; Friction; Hydrolysis | 6.9453 | 105.568 |
| T-07 | Natural rubber / SBR, 70A | 1.14 | 380 | -50 | 0.58 | A | -0.4885 | FAIL | ok | ok | ok | no | Load | 6.2838 | 25.7637 |
| T-08 | Cast nylon 6 | 1.15 | 2600 | n/a | 0.18 | B | 2.5 | ok | FAIL | FAIL | FAIL | no | Cold; Friction; Hydrolysis | 6.3389 | no quote |
| MDT-07 load ratings are for a 10 in OD wheel with 3/4 in tread, continuous duty to 4 mph. That matches this wheel (10.0 OD, 0.75 tread, 3.5 mph), so no correction is applied. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-04 is the only compound that meets all four. Closest miss on count is T-05 (75A), which fails load only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: 310 Bus bar**

| 2614-310 Bus bar, battery to contactor, 2 per vehicle |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue = input from the plan, MDT-07 or BOM. Black = formula. Green row = lowest cost after the \$3.00/lb credit among materials that meet everything. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Requirement / input |   | Value | Unit | Source |   |   |   |   |   |   |   |   |   |   |   |
| Current, continuous |   | 400 | A | PP-2614 sec. 5 |   |   |   |   |   |   |   |   |   |   |   |
| Voltage drop, max per bar |   | 26 | mV | PP-2614 sec. 5 |   |   |   |   |   |   |   |   |   |   |   |
| Bar temperature for the check |   | 70 | C | PP-2614 sec. 5 |   |   |   |   |   |   |   |   |   |   |   |
| Current path |   | 28.5 | in | SK-2614-310 note 3 |   |   |   |   |   |   |   |   |   |   |   |
| Width |   | 1.5 | in | PP-2614 sec. 5 |   |   |   |   |   |   |   |   |   |   |   |
| Max thickness |   | 0.375 | in | PP-2614 sec. 5, tray |   |   |   |   |   |   |   |   |   |   |   |
| Quantity per vehicle |   | 2 |   | BOM P3 |   |   |   |   |   |   |   |   |   |   |   |
| Copper resistivity, 100% IACS, 20C |   | 0.6788 | microhm-in | MDT-07 first tab |   |   |   |   |   |   |   |   |   |   |   |
| Tin plate, per bar |   | 2.8 | \$ | Lakeshore LP-1904 |   |   |   |   |   |   |   |   |   |   |   |
| Resistance allowed |   | 65 | microhm | V / I |   |   |   |   |   |   |   |   |   |   |   |
| Resistivity at 70C = 0.6788 / (%IACS/100) x (1 + a x (70 - 20)). Drop = I x resistivity x L / (W x T). All bars are costed with tin plate because the joint is to tin-plated lugs in wet service. Holes ignored per SK-2614-310. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Code | Alloy and temper | Density, lb/in3 | Conductivity, % IACS | Temp. coeff., per C | Resistivity at 70C, microhm-in | T needed, in | Stock T that works, in | T shown, in | Drop at 70C, mV | Drop at 20C, mV (info) | Drop within limit in tray | Meets all? | Knocked out by | Weight per vehicle, lb | Cost per vehicle incl. plate, \$ |
| C-01 | C11000 ETP copper, H02 | 0.323 | 100 | 0.0039 | 0.8122 | 0.2374 | 0.25 | 0.25 | 24.6904 | 20.6355 | ok | YES |   | 6.9041 | 55.3097 |
| C-02 | C11000 ETP copper, H04 | 0.323 | 100 | 0.0039 | 0.8122 | 0.2374 | 0.25 | 0.25 | 24.6904 | 20.6355 | ok | YES |   | 6.9041 | 55.3097 |
| C-03 | C10200 OF copper, H02 | 0.323 | 101 | 0.0039 | 0.8045 | 0.2352 | 0.25 | 0.25 | 24.4562 | 20.4312 | ok | YES |   | 6.9041 | 67.0467 |
| C-04 | C14500 tellurium copper, H02 | 0.323 | 93 | 0.0037 | 0.8631 | 0.2523 | 0.375 | 0.375 | 17.4921 | 14.7925 | ok | YES |   | 10.3562 | 95.181 |
| C-05 | C15000 zirconium copper, TH04 | 0.321 | 93 | 0.0037 | 0.8631 | 0.2523 | 0.375 | 0.375 | 17.4921 | 14.7925 | ok | YES |   | 10.2921 | 184.682 |
| C-06 | C18200 chromium copper, TH04 | 0.321 | 80 | 0.0031 | 0.9817 | 0.287 | 0.375 | 0.375 | 19.8961 | 17.1963 | ok | YES |   | 10.2921 | 175.419 |
| C-07 | C18150 chromium zirconium copper, TH04 | 0.321 | 80 | 0.0031 | 0.9817 | 0.287 | 0.375 | 0.375 | 19.8961 | 17.1963 | ok | YES |   | 10.2921 | 209.383 |
| C-08 | C17510 nickel beryllium copper, TH04 | 0.319 | 50 | 0.002 | 1.4906 | 0.4357 | none | 0.375 | 30.2104 | 27.514 | FAIL | no | Voltage drop at 3/8 max | 10.2279 | 353.35 |
| C-09 | C17200 beryllium copper, TH04 | 0.298 | 22 | 0.0009 | 3.2243 | 0.9425 | none | 0.25 | 98.0187 | 93.7978 | FAIL | no | Voltage drop at 3/8 max | 6.3697 | 250.835 |
| C-10 | C51000 phosphor bronze, H04 | 0.32 | 15 | 0.0006 | 4.6611 | 1.3625 | none | 0.25 | 141.697 | 137.57 | FAIL | no | Voltage drop at 3/8 max | 6.84 | 91.784 |
| C-11 | C26000 cartridge brass, H02 | 0.308 | 28 | 0.0011 | 2.5576 | 0.7476 | none | 0.25 | 77.7517 | 73.6983 | FAIL | no | Voltage drop at 3/8 max | 6.5835 | no quote |
| C-12 | 1350 aluminum, H12 | 0.0975 | 61 | 0.004 | 1.337 | 0.3908 | none | 0.375 | 27.0968 | 22.5525 | FAIL | no | Voltage drop at 3/8 max | 3.1261 | 16.2287 |
| C-13 | 6101 aluminum, T6 | 0.0975 | 55 | 0.0036 | 1.4582 | 0.4262 | none | 0.375 | 29.5526 | 25.0128 | FAIL | no | Voltage drop at 3/8 max | 3.1261 | 17.7918 |
| C-01 (H02) and C-02 (H04) are the same copper at the same price, so they tie. H02 is picked: MDT-07 lists it as the ASTM B187 bus bar, and a straight bar does not need the extra strength. H04 is an acceptable substitute. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| C-04 tellurium copper would need 0.252 in, so it misses at 1/4 and is only stocked from 3/8 up. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 6101 and 1350 both look acceptable at 20C in a 3/8 bar (25.0 and 22.6 mV). At the 70C the plan asks for they give 29.6 and 27.1 mV. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| What aluminum would need |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Code | Alloy | T needed, in | Tray max, in | Drop in a 3/8 bar, 70C, mV | Over the limit by, mV | Limit needed to accept 3/8, mV |   |   |   |   |   |   |   |   |   |
| C-13 | 6101 aluminum, T6 | 0.4262 | 0.375 | 29.5526 | 3.5526 | 30 |   |   |   |   |   |   |   |   |   |
| C-12 | 1350 aluminum, H12 | 0.3908 | 0.375 | 27.0968 | 1.0968 | 28 |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: 325 Contact plate**

| 2614-325 Charge contact plate, 2 per vehicle |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue = input from the plan, MDT-07 or BOM. Black = formula. Green row = lowest cost after the \$3.00/lb credit among materials that meet everything. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Requirement / input |   | Value | Unit | Source |   |   |   |   |   |   |   |   |   |   |   |
| Conductivity, min |   | 75 | % IACS | PP-2614 sec. 5 |   |   |   |   |   |   |   |   |   |   |   |
| Hardness after 1,000 h at 400F, min |   | 65 | HRB | PP-2614 sec. 5 |   |   |   |   |   |   |   |   |   |   |   |
| Length |   | 6 | in | PP-2614 sec. 5 |   |   |   |   |   |   |   |   |   |   |   |
| Width |   | 2 | in | PP-2614 sec. 5 |   |   |   |   |   |   |   |   |   |   |   |
| Thickness, fixed |   | 0.375 | in | PP-2614 sec. 5 |   |   |   |   |   |   |   |   |   |   |   |
| Quantity per vehicle |   | 2 |   | BOM P3 |   |   |   |   |   |   |   |   |   |   |   |
| Code | Alloy and temper | Density, lb/in3 | Conductivity, % IACS | Hardness as supplied | Hardness after soak, HRB | Stocked at 3/8? | Conductivity | Hot hardness | Stock | Meets all? | Knocked out by | Weight per vehicle, lb | Material cost per vehicle, \$ | Cost + \$3/lb x weight, \$ | Rank |
| C-01 | C11000 ETP copper, H02 | 0.323 | 100 | 40 | 10 | Yes | ok | FAIL | ok | no | Hot hardness | 2.907 | 20.9304 | 29.651 |   |
| C-02 | C11000 ETP copper, H04 | 0.323 | 100 | 50 | 10 | Yes | ok | FAIL | ok | no | Hot hardness | 2.907 | 20.9304 | 29.651 |   |
| C-03 | C10200 OF copper, H02 | 0.323 | 101 | 40 | 10 | Yes | ok | FAIL | ok | no | Hot hardness | 2.907 | 25.8723 | 34.593 |   |
| C-04 | C14500 tellurium copper, H02 | 0.323 | 93 | 44 | 15 | Yes | ok | FAIL | ok | no | Hot hardness | 2.907 | 25.1456 | 33.867 |   |
| C-05 | C15000 zirconium copper, TH04 | 0.321 | 93 | 62 | 59 | Yes | ok | FAIL | ok | no | Hot hardness | 2.889 | 50.2686 | 58.936 |   |
| C-06 | C18200 chromium copper, TH04 | 0.321 | 80 | 78 | 76 | Yes | ok | ok | ok | YES |   | 2.889 | 47.6685 | 56.336 | 1 |
| C-07 | C18150 chromium zirconium copper, TH04 | 0.321 | 80 | 80 | 79 | Yes | ok | ok | ok | YES |   | 2.889 | 57.2022 | 65.869 | 2 |
| C-08 | C17510 nickel beryllium copper, TH04 | 0.319 | 50 | 96 | 95 | Yes | FAIL | ok | ok | no | Conductivity | 2.871 | 97.614 | 106.227 |   |
| C-09 | C17200 beryllium copper, TH04 | 0.298 | 22 | 39 HRC | 100 | No | FAIL | ok | FAIL | no | Conductivity; Not stocked at 3/8 | 2.682 | 103.257 | 111.303 |   |
| C-10 | C51000 phosphor bronze, H04 | 0.32 | 15 | 87 | 84 | No | FAIL | ok | FAIL | no | Conductivity; Not stocked at 3/8 | 2.88 | 36.288 | 44.928 |   |
| C-11 | C26000 cartridge brass, H02 | 0.308 | 28 | 70 | 66 | No | FAIL | ok | FAIL | no | Conductivity; Not stocked at 3/8 | 2.772 | no quote | no quote |   |
| C-12 | 1350 aluminum, H12 | 0.0975 | 61 | n/a | 0 | Yes | FAIL | FAIL | ok | no | Conductivity; Hot hardness | 0.8775 | 2.9835 | 5.616 |   |
| C-13 | 6101 aluminum, T6 | 0.0975 | 55 | n/a | 0 | Yes | FAIL | FAIL | ok | no | Conductivity; Hot hardness | 0.8775 | 3.4223 | 6.055 |   |

… (more columns in the original file)

**Sheet: 345 Resistor board**

| 2614-345 Brake resistor mounting board, 2 per vehicle |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue = input from the plan, MDT-07 or BOM. Black = formula. Green row = lowest cost after the \$3.00/lb credit among materials that meet everything. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Requirement / input |   | Value | Unit | Source |   |   |   |   |   |   |   |   |   |   |   |
| Temperature index, min |   | 210 | C | PP-2614 sec. 5 |   |   |   |   |   |   |   |   |   |   |   |
| Factor on flexural strength at 400F |   | 4 |   | PP-2614 sec. 5 |   |   |   |   |   |   |   |   |   |   |   |
| Resistor bank weight |   | 22 | lb | PP-2614 sec. 5 |   |   |   |   |   |   |   |   |   |   |   |
| Shock, total |   | 5 | g | PP-2614 sec. 5 |   |   |   |   |   |   |   |   |   |   |   |
| Boards sharing the load |   | 2 |   | PP-2614 sec. 5 |   |   |   |   |   |   |   |   |   |   |   |
| Span |   | 6 | in | PP-2614 sec. 5 |   |   |   |   |   |   |   |   |   |   |   |
| Length |   | 8 | in | PP-2614 sec. 5 |   |   |   |   |   |   |   |   |   |   |   |
| Width |   | 3 | in | PP-2614 sec. 5 |   |   |   |   |   |   |   |   |   |   |   |
| Thickness, fixed |   | 0.25 | in | PP-2614 sec. 5 |   |   |   |   |   |   |   |   |   |   |   |
| Quantity per vehicle |   | 2 |   | BOM P3 |   |   |   |   |   |   |   |   |   |   |   |
| Load per board |   | 55 | lb |   |   |   |   |   |   |   |   |   |   |   |   |
| Bending stress at mid-span |   | 2.64 | ksi | (F x span / 4) / (W x T^2 / 6) |   |   |   |   |   |   |   |   |   |   |   |
| Flexural strength needed at 400F |   | 10.56 | ksi | FS x stress |   |   |   |   |   |   |   |   |   |   |   |
| Code | Material | Specific gravity | Temperature index, C | Flex strength at 400F, ksi | UL 94 | Factor at 400F | Temp. index | Strength | Flame | Meets all? | Knocked out by | Weight per vehicle, lb | Material cost per vehicle, \$ | Cost + \$3/lb x weight, \$ | Rank |
| L-01 | GPO-3 glass/polyester | 1.85 | 130 | 4 | V-0 | 1.5152 | FAIL | FAIL | ok | no | Temperature index; Strength at 400F | 0.8021 | 4.4917 | 6.898 |   |
| L-02 | G-10/FR-4 glass/epoxy | 1.85 | 130 | 8 | V-0 | 3.0303 | FAIL | FAIL | ok | no | Temperature index; Strength at 400F | 0.8021 | 10.0261 | 12.432 |   |
| L-03 | G-11 glass/epoxy, high temp | 1.84 | 180 | 14 | V-0 | 5.303 | FAIL | ok | ok | no | Temperature index | 0.7978 | 13.4022 | 15.795 |   |
| L-04 | G-7 glass/silicone | 1.7 | 220 | 12.5 | V-0 | 4.7348 | ok | ok | ok | YES |   | 0.7371 | 21.3745 | 23.586 | 1 |
| L-05 | Phlogopite mica, silicone bonded | 2.2 | 500 | 17 | V-0 | 6.4394 | ok | ok | ok | YES |   | 0.9538 | 36.2456 | 39.107 | 2 |
| L-06 | PEEK, 30% glass | 1.51 | 240 | 13 | V-0 | 4.9242 | ok | ok | ok | YES |   | 0.6547 | 51.0647 | 53.029 | 3 |
| L-07 | Canvas phenolic, grade CE | 1.36 | 115 | 3 | HB | 1.1364 | FAIL | FAIL | FAIL | no | Temperature index; Strength at 400F; Flammability | 0.5896 | no quote | no quote |   |
| L-08 | PTFE, 25% glass | 2.2 | 260 | 0.8 | V-0 | 0.303 | ok | FAIL | ok | no | Strength at 400F | 0.9538 | 22.892 | 25.753 |   |
| L-09 | Nylon 66, 33% glass | 1.38 | 130 | 9 | HB | 3.4091 | FAIL | FAIL | FAIL | no | Temperature index; Strength at 400F; Flammability | 0.5983 | no quote | no quote |   |

… (more columns in the original file)

**Sheet: 510 Cover set**

| 2614-510 Cover set, 1 per vehicle (four pieces) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue = input from the plan, MDT-07 or BOM. Black = formula. Green row = lowest cost after the \$3.00/lb credit among materials that meet everything. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Requirement / input |   | Value | Unit | Source |   |   |   |   |   |   |   |   |   |   |   |
| Developed area |   | 34 | sq ft | SK-2614-510 |   |   |   |   |   |   |   |   |   |   |   |
| GF-45 cover modulus (GP ABS) |   | 320 | ksi | MDT-07 P-01 |   |   |   |   |   |   |   |   |   |   |   |
| GF-45 cover thickness |   | 0.187 | in | PP-2614 sec. 5 |   |   |   |   |   |   |   |   |   |   |   |
| Notched Izod at -20F, min |   | 2 | ft-lb/in | PP-2614 sec. 5 |   |   |   |   |   |   |   |   |   |   |   |
| HDT at 264 psi, min |   | 160 | F | PP-2614 sec. 5 |   |   |   |   |   |   |   |   |   |   |   |
| Quantity per vehicle |   | 1 |   | BOM P3 |   |   |   |   |   |   |   |   |   |   |   |
| Stiffness needed, E x T^3 |   | 2.0925 | ksi-in3 |   |   |   |   |   |   |   |   |   |   |   |   |
| Code | Material | Specific gravity | Flex modulus, ksi | Izod at -20F, ft-lb/in | V-0 from thickness, in | HDT, F | Cleaner rating | Thermo-forms? | T needed for stiffness, in | Stock T, in | E x T^3, ksi-in3 | Stiffness | Cold impact | Flame | Heat |
| P-01 | ABS, general purpose | 1.04 | 320 | 1.2 | HB only | 190 | B | Yes | 0.187 | 0.187 | 2.0925 | ok | FAIL | FAIL | ok |
| P-02 | ABS, flame retardant | 1.18 | 330 | 0.9 | 0.118 | 180 | B | Yes | 0.1851 | 0.187 | 2.1579 | ok | FAIL | ok | ok |
| P-03 | PC/ABS, flame retardant | 1.19 | 370 | 4.2 | 0.06 | 185 | B | Yes | 0.1782 | 0.187 | 2.4195 | ok | ok | ok | ok |
| P-04 | Polycarbonate, flame retardant | 1.22 | 340 | 2.6 | 0.118 | 270 | D | Yes | 0.1833 | 0.187 | 2.2233 | ok | ok | ok | ok |
| P-05 | PVC/acrylic alloy | 1.35 | 335 | 0.9 | 0.06 | 173 | A | Yes | 0.1842 | 0.187 | 2.1906 | ok | FAIL | ok | ok |
| P-06 | HDPE | 0.95 | 150 | 1.6 | HB only | 115 | A | Yes | 0.2407 | 0.25 | 2.3438 | ok | FAIL | FAIL | FAIL |
| P-07 | TPO (reactor grade) | 0.93 | 180 | 3.5 | HB only | 120 | A | Yes | 0.2265 | 0.236 | 2.366 | ok | ok | FAIL | FAIL |
| P-08 | Acrylic, impact modified | 1.15 | 300 | 0.5 | HB only | 185 | C | Yes | 0.1911 | 0.236 | 3.9433 | ok | FAIL | FAIL | ok |
| P-09 | Glass/polyester FRP panel, FR | 1.6 | 1000 | 9 | 0.125 | 350 | B | No | 0.1279 | 0.156 | 3.7964 | ok | ok | ok | ok |
| P-10 | UHMW-PE | 0.94 | 110 | 99 | HB only | 110 | A | Yes | 0.2669 | 0.5 | 13.75 | ok | ok | FAIL | FAIL |
| P-09 FRP at 0.156 is stiff enough and passes everything except forming. P-10 UHMW Izod is "no break" in MDT-07; 99 is used. UHMW stock is listed as 0.250 to 1.0 and entered in quarter-inch steps. P-04 polycarbonate passes everything except the floor cleaner. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Orders**

| Orders for the pilot build |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pilot quantity is net part weight for 4 vehicles. No spares or scrap included. Lead times and minimums from the price sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PO date (plan, long-lead POs) |   | 2026-11-02 |   |   |   |   |   |   |   |   |   |   |   |
| Pilot parts in house (plan) |   | 2027-01-18 |   |   |   |   |   |   |   |   |   |   |   |
| Pilot vehicles |   | 4 |   |   |   |   |   |   |   |   |   |   |   |
| Vehicles per year |   | 150 |   |   |   |   |   |   |   |   |   |   |   |
| Part no. | Material | Code | Lead time, weeks | Arrives | Days left to make the part | Last PO date for arrival on parts-in-house date | Minimum order, lb | Use per vehicle, lb | Pilot need, lb | First order, lb | Vehicles covered | Months at plan rate | First order, \$ |
| 2614-110 | ASTM A572 Gr 50 with CVN (A6 Suppl. S5) | S-04 | 9 | 2027-01-04 | 14 | 2026-11-16 | 10000 | 143.502 | 574.006 | 10000 | 69.6856 | 5.5749 | 9100 |
| 2614-220 | MDI / PTMEG polyether urethane, 85A | T-04 | 5 | 2026-12-07 | 42 | 2026-12-14 | 0 | 5.8428 | 23.3714 | 23.3714 | 4 | 0.32 | 229.04 |
| 2614-310 | C11000 ETP copper, H02 | C-01 | 2 | 2026-11-16 | 63 | 2027-01-04 | 100 | 6.9041 | 27.6165 | 100 | 14.4841 | 1.1587 | 720 |
| 2614-325 | C18200 chromium copper, TH04 | C-06 | 3 | 2026-11-23 | 56 | 2026-12-28 | 100 | 2.889 | 11.556 | 100 | 34.6141 | 2.7691 | 1650 |
| 2614-345 | G-7 glass/silicone | L-04 | 2 | 2026-11-16 | 63 | 2027-01-04 | 0 | 0.7371 | 2.9482 | 2.9482 | 4 | 0.32 | 85.498 |
| 2614-510 | PC/ABS, flame retardant | P-03 | 6 | 2026-12-14 | 35 | 2026-12-07 | 2000 | 39.3639 | 157.456 | 2000 | 50.808 | 4.0646 | 8200 |
| Total, first orders at minimums |   |   |   |   |   |   |   |   |   |   |   |   | 19984.5 |
| Fallback if the A572 S5 mill order slips: A514 Gr B, 1/2 in, CVN 20 ft-lb at -20F by order |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lead time, weeks |   | 6 |   |   |   |   |   |   |   |   |   |   |   |
| Last order date to arrive with the A572 |   | 2026-11-23 |   |   |   |   |   |   |   |   |   |   |   |
| Minimum order, lb |   | 5000 |   |   |   |   |   |   |   |   |   |   |   |
| Minimum order, \$ |   | 7750 |   |   |   |   |   |   |   |   |   |   |   |
| Leg cost per vehicle, \$ |   | 222.428 |   |   |   |   |   |   |   |   |   |   |   |
| Six-part cost with A514, \$ (target 500) |   | 565.432 |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Checks**

| Margins, sensitivities and assumptions |   |   |   |   |   |
|---|---|---|---|---|---|
| Checks beyond the plan requirements. Only one could change a selection: how the 5 g resistor shock is read. |   |   |   |   |   |
| Check | Basis | Result | Limit | Unit | Comment |
| Bus bar: C11000 1/4 at 97% IACS | Same calc, conductivity 97 | 25.454 | 26 | mV | Passes. Cold-worked bar can run a little under 100% IACS |
| Bus bar: lowest conductivity that still meets 26 mV at 1/4 | 100 x drop / limit | 94.9631 |   | % IACS |   |
| Bus bar: full-round edge, 100% IACS | Area less T^2 x (1 - pi/4) | 25.6063 | 26 | mV | Passes with almost no margin |
| Bus bar: full-round edge, 97% IACS | As above | 26.3982 | 26 | mV | Fails. This is why the callout asks for square corners |
| Bus bar: heat made in each bar at 400 A, 70C | I x drop | 9.8762 |   | W per bar |   |
| Board: G-7 factor if 5 g is added to the 1 g static weight | 6 g total | 3.9457 | 4 |   | Just under 4.0. Plan is read as 5 g total. At 6 g, mica (L-05) has a factor of 5.4 and would take over |
| Board: G-7 factor on net width, two 0.31 holes at mid-span | Width 3.00 - 0.62 | 3.7563 | 4 |   | Sketch note 4 says ignore holes. Shown for information |
| Leg: 1/2 plate at 0.010 in under nominal, stress range | T = 0.490 | 13.1152 | 14 | ksi | Passes |
| Leg: 1/2 plate at 0.010 in under nominal, deflection | T = 0.490 | 0.0316 | 0.033 | in | Passes |
| Cover: thinnest formed point that still rates V-0 | MDT-07 P-03 | 0.06 |   | in | From 0.187 sheet this allows 68% thinning at corners |
| Cost: copper price that uses up the \$500 target | All of the \$ margin on the bus bars | 11.0251 |   | \$/lb | Against 7.20 today |
| Cost: extra per vehicle over the BOM P3 placeholders | Summary | 142.906 |   | \$ per vehicle |   |
| Cost: extra per year at 150 vehicles |   | 21435.9 |   | \$ per year |   |
| A572 S5 1/2 plate use per year, legs only | 150 vehicles | 21525.2 |   | lb |   |
| Vehicle weight, BOM P3 with the six parts updated |   |   |   |   |   |
| Item | Basis | lb |   |   |   |
| BOM P3 total | Sum of the BOM | 5493.12 |   |   |   |
| Less six placeholders | Summary | -227.52 |   |   |   |
| Plus six selected | Summary | 199.238 |   |   |   |
| Saved | Compare 23 lb asked for in PP-2614 sec. 4 | 28.2815 |   |   |   |
| Vehicle total before heaters, seals and drains | Target 5,500 max | 5464.84 |   |   |   |
| Assumptions |   |   |   |   |   |
| All limits, sizes and quantities are from PP-2614 Rev B and SK-2614 Rev A as issued. Weights use nominal size, holes ignored, as the sketches ask. |   |   |   |   |   |
| Costs are net part weight times price, plus tin plate on the bus bars. No scrap, paint or fabrication cost, per the plan and the price sheet. |   |   |   |   |   |
| ES-114 is applied as quoted on the first tab of MDT-07: 20 ft-lb guaranteed average at the minimum design temperature, longitudinal, by heat. |   |   |   |   |   |
| Cover color is taken as black, the color in BOM P3. The plan does not state a color. |   |   |   |   |   |
| The 5 g resistor shock is taken as the total acceleration on the 22 lb bank. |   |   |   |   |   |
| MDT-07 non-metal and conductor values are typical, not guaranteed. The callouts carry the plan limits as minimums so suppliers have to certify to them. |   |   |   |   |   |
| MDT-07 gives the tin plate no cold rating. Pure tin can slowly turn to powder in long cold exposure (tin pest). It is rare in thin plate on copper and these bars run warm, so it is treated as a question for the plater, not a limit. |   |   |   |   |   |
| Plate rolling direction, square bus bar corners, warp direction on the G-7 and minimum formed cover thickness are additions to the plan requirements. Each protects a number used in this workbook. |   |   |   |   |   |

**Sheet: Callouts**

| Drawing callouts |   |   |
|---|---|---|
| Same text as the memo, one cell per part for copying. |   |   |
| Part no. | Part | Callout |
| 2614-110 | Outrigger leg side plate | MATL: PLATE, ASTM A572 GR 50, 1/2 (0.500) THK, WITH ASTM A6 SUPPLEMENTARY REQUIREMENT S5 (CHARPY V-NOTCH): 20 FT-LB AVG MIN AT -20F, LONGITUDINAL, HEAT TESTED, PER ES-114 SEC 4.2.<br>MILL TEST REPORT WITH CVN RESULTS BY HEAT REQUIRED. PLATE ROLLING DIRECTION PARALLEL TO 46.0 DIM.<br>NO SUBSTITUTION … |
| 2614-220 | Drive wheel tread | MATL: CAST POLYURETHANE, MDI / PTMEG POLYETHER, 85 SHORE A, MDT-07 CODE T-04. CAST AND BONDED TO HUB 2614-210.<br>SIZE: 10.0 OD X 8.5 ID X 3.5 WIDE. LOAD RATING 820 LB PER IN OF WIDTH MIN.<br>NO SUBSTITUTION OF POLYESTER OR TDI-BASED URETHANE. |
| 2614-310 | Bus bar, battery to contactor | MATL: COPPER BUS BAR, UNS C11000 (ETP), TEMPER H02, ASTM B187, 1/4 (0.250) X 1-1/2 (1.50). SQUARE CORNERS, 1/32 MAX RADIUS. FULL-ROUND EDGE NOT PERMITTED.<br>FINISH: ELECTROPLATED TIN, ASTM B545, 0.0003 IN MIN THK, ALL OVER, AFTER DRILLING AND DEBURRING.<br>NO ALUMINUM SUBSTITUTION. |
| 2614-325 | Charge contact plate | MATL: CHROMIUM COPPER, UNS C18200, TEMPER TH04 (RWMA CLASS 2), 0.375 THK.<br>CONDUCTIVITY 75% IACS MIN. HARDNESS 65 HRB MIN AFTER 1,000 H AT 400F. CERT TO REPORT ALLOY, TEMPER, CONDUCTIVITY AND AS-SUPPLIED HRB.<br>FINISH: NONE. DO NOT PLATE. NO SUBSTITUTION OF C11000. |
| 2614-345 | Brake resistor mounting board | MATL: GLASS / SILICONE LAMINATE, NEMA GRADE G-7, 0.250 THK. UL 94 V-0. TEMPERATURE INDEX 210C MIN. FLEXURAL STRENGTH 10.6 KSI MIN AT 400F.<br>LENGTHWISE (WARP) DIRECTION PARALLEL TO 8.0 DIM. MACHINE WITH COOLANT.<br>NO SUBSTITUTION OF G-10/FR-4 OR G-11. |
| 2614-510 | Cover set | MATL: PC/ABS SHEET, FLAME RETARDANT, BLACK, MOLDED-IN COLOR, 0.187 THK, SAME SHEET ALL FOUR PIECES. UL 94 V-0 AT 0.060 AND UP.<br>NOTCHED IZOD 2.0 FT-LB/IN MIN AT -20F. HDT 160F MIN AT 264 PSI.<br>DRY SHEET BEFORE THERMOFORMING. INSIDE CORNER RADIUS 1.0. THICKNESS AFTER FORMING 0.060 MIN AT ANY … |

**Sheet: Prices**

| Prices used |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Copied from GF-45F\_Material\_Prices\_2026-10-13.xlsx (H. Woods). \$/lb delivered, at 150 vehicles a year. Quotes good through 2026-12-31. |   |   |   |   |   |   |   |
| Code | Material | Price, \$/lb | Supplier | Quote no. | Minimum order, lb | Lead time, weeks | Supplier note |
| S-01 | ASTM A36 | 0.78 | Vandermeer Steel Service | Q-88120 |   | 1 | Stock |
| S-02 | ASTM A500 Gr C (tube) | 0.96 | Vandermeer Steel Service | Q-88120 |   | 1 | Stock |
| S-03 | ASTM A572 Gr 50 | 0.82 | Vandermeer Steel Service | Q-88120 |   | 1 | Stock |
| S-04 | ASTM A572 Gr 50 with CVN (A6 Suppl. S5) | 0.91 | Vandermeer Steel Service | Q-88134 | 10000 | 9 | Mill order with S5 testing; one thickness per order |
| S-05 | ASTM A709 Gr 50T2 | 0.9 | Vandermeer Steel Service | Q-88134 | 10000 | 9 | Mill order |
| S-06 | ASTM A656 Gr 80, Type 7, with CVN | 1.08 | Tri-Cities Plate &amp; Coil | TC-4471 | 10000 | 10 | Mill order with CVN |
| S-07 | ASTM A514 Gr B | 1.55 | Tri-Cities Plate &amp; Coil | TC-4471 | 5000 | 6 |   |
| S-08 | AISI 4140 Q&amp;T (28-32 HRC) | 1.42 | Vandermeer Steel Service | Q-88120 |   | 2 |   |
| S-09 | ASTM A240 304L | 2.45 | Northern Stainless Supply | NS-20918 |   | 2 |   |
| S-10 | ASTM A240 316L | 3.65 | Northern Stainless Supply | NS-20918 |   | 3 |   |
| S-11 | 17-4PH H1025 | No quote |   |   |   |   |   |
| S-12 | 5052-H32 | 2.95 | Ottawa Metals | OM-6602 |   | 1 |   |
| S-13 | 6061-T6 / T651 | 3.6 | Ottawa Metals | OM-6602 |   | 2 | T651 plate |
| S-14 | A380.0-F die casting | No quote |   |   |   |   |   |
| C-01 | C11000 ETP copper, H02 | 7.2 | Keystone Conductor | KC-3390 | 100 | 2 | Metal value as of 10/12 |
| C-02 | C11000 ETP copper, H04 | 7.2 | Keystone Conductor | KC-3390 | 100 | 2 | Metal value as of 10/12 |
| C-03 | C10200 OF copper, H02 | 8.9 | Keystone Conductor | KC-3390 | 250 | 4 | Metal value as of 10/12 |
| C-04 | C14500 tellurium copper, H02 | 8.65 | Keystone Conductor | KC-3390 | 100 | 3 | Metal value as of 10/12 |
| C-05 | C15000 zirconium copper, TH04 | 17.4 | Hartwell Alloy Bronze | HAB-1127 | 100 | 6 |   |
| C-06 | C18200 chromium copper, TH04 | 16.5 | Hartwell Alloy Bronze | HAB-1127 | 100 | 3 | Stock at mill |
| C-07 | C18150 chromium zirconium copper, TH04 | 19.8 | Hartwell Alloy Bronze | HAB-1127 | 100 | 5 |   |
| C-08 | C17510 nickel beryllium copper, TH04 | 34 | Hartwell Alloy Bronze | HAB-1127 | 100 | 7 |   |
| C-09 | C17200 beryllium copper, TH04 | 38.5 | Hartwell Alloy Bronze | HAB-1127 | 50 | 6 |   |
| C-10 | C51000 phosphor bronze, H04 | 12.6 | Hartwell Alloy Bronze | HAB-1127 | 50 | 3 |   |
| C-11 | C26000 cartridge brass, H02 | No quote |   |   |   |   |   |
| C-12 | 1350 aluminum, H12 | 3.4 | Ottawa Metals | OM-6611 | 500 | 5 | Bus bar, round edge |
| C-13 | 6101 aluminum, T6 | 3.9 | Ottawa Metals | OM-6611 | 100 | 2 | Bus bar |
| P-01 | ABS, general purpose | 2.6 | Lakeland Sheet Extrusion | LSE-0714 | 500 | 3 |   |
| P-02 | ABS, flame retardant | 3.35 | Lakeland Sheet Extrusion | LSE-0714 | 1000 | 4 |   |
| P-03 | PC/ABS, flame retardant | 4.1 | Lakeland Sheet Extrusion | LSE-0722 | 2000 | 6 | MOQ is per color, per thickness |
| P-04 | Polycarbonate, flame retardant | 5.25 | Lakeland Sheet Extrusion | LSE-0722 | 1000 | 4 |   |
| P-05 | PVC/acrylic alloy | 4.4 | Lakeland Sheet Extrusion | LSE-0714 | 1000 | 4 |   |
| P-06 | HDPE | 1.75 | Lakeland Sheet Extrusion | LSE-0714 | 500 | 2 |   |
| P-07 | TPO (reactor grade) | 2.4 | Lakeland Sheet Extrusion | LSE-0714 | 2000 | 5 |   |
| P-08 | Acrylic, impact modified | No quote |   |   |   |   |   |
| P-09 | Glass/polyester FRP panel, FR | 5.2 | Peninsula Composites | PC-209 | 500 | 4 |   |
| P-10 | UHMW-PE | No quote |   |   |   |   |   |
| T-01 | TDI / polyester urethane, 95A | 8.4 | Rollcast Wheel &amp; Tread | RW-5518 |   | 4 | Cast to our hub |
| T-02 | MDI / polyester urethane, 90A | 8.75 | Rollcast Wheel &amp; Tread | RW-5518 |   | 4 | Cast to our hub |
| T-03 | TDI / PTMEG polyether urethane, 90A | 9.35 | Rollcast Wheel &amp; Tread | RW-5518 |   | 4 | Cast to our hub |
| T-04 | MDI / PTMEG polyether urethane, 85A | 9.8 | Rollcast Wheel &amp; Tread | RW-5518 |   | 5 | Cast to our hub |
| T-05 | MDI / PTMEG polyether urethane, 75A | 9.6 | Rollcast Wheel &amp; Tread | RW-5518 |   | 5 | Cast to our hub |
| T-06 | NDI / polyester urethane, 93A | 15.2 | Rollcast Wheel &amp; Tread | RW-5518 |   | 8 | Cast to our hub |
| T-07 | Natural rubber / SBR, 70A | 4.1 | Rollcast Wheel &amp; Tread | RW-5518 |   | 4 | Mold-on |
| T-08 | Cast nylon 6 | No quote |   |   |   |   |   |
| L-01 | GPO-3 glass/polyester | 5.6 | Great Western Laminates | GWL-883 |   | 1 |   |
| L-02 | G-10/FR-4 glass/epoxy | 12.5 | Great Western Laminates | GWL-883 |   | 1 |   |
| L-03 | G-11 glass/epoxy, high temp | 16.8 | Great Western Laminates | GWL-883 |   | 2 |   |
| L-04 | G-7 glass/silicone | 29 | Great Western Laminates | GWL-883 |   | 2 | 0.250 sheet in stock |
| L-05 | Phlogopite mica, silicone bonded | 38 | Great Western Laminates | GWL-883 | 50 | 5 |   |
| L-06 | PEEK, 30% glass | 78 | Great Western Laminates | GWL-891 | 25 | 4 |   |
| L-07 | Canvas phenolic, grade CE | No quote |   |   |   |   |   |
| L-08 | PTFE, 25% glass | 24 | Great Western Laminates | GWL-891 |   | 2 |   |
| L-09 | Nylon 66, 33% glass | No quote |   |   |   |   |   |
| Electro-tin plate, ASTM B545, 0.0003 in min, per bus bar, \$ each (Lakeshore Plating LP-1904) |   | 2.8 |   |   |   |   |   |
| Weight credit, \$ per lb saved (PP-2614 Rev B sec. 4) |   | 3 |   |   |   |   |   |
