# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## GF-45F\_Materials\_Recommendation\_Memo.docx

[Open the file](output/GF-45F_Materials_Recommendation_Memo.docx) · Word document, 43 KB

| **To**        | Vikram Wheeler, Director of Product Engineering                                     |
|---------------|-------------------------------------------------------------------------------------|
| **From**      | Miguel Lawrence, Materials Engineering                                              |
| **Copy**      | Bonnie Torres, Bryan Hunt, Diana Snyder, Harold Woods, Alan Murray, Ronald Drummond |
| **Date**      | October 23, 2026                                                                    |
| **Reference** | NP-2614, plan PP-2614 Rev B, sketches SK-2614 Rev A                                 |

#### Recommendation

Please approve the six materials below for the October 29 design freeze. All six placeholders have to change. The new set meets every requirement in the plan, weighs **199.2 lb against the 205 lb target** and costs **\$473.59 against \$500** per vehicle. It takes 28 lb off the preliminary BOM, which brings the vehicle to about 5,465 lb against the 5,500 lb limit. It costs about \$143 more in material than the placeholders.

**One order decides the January 25 pilot date: the 1/2 in leg plate.** It is a nine-week mill order. Placed on November 2 it arrives January 4, two weeks before pilot parts are due in house. I would like Harold to place it as soon as you sign.

| **Part**         | **Description (qty)**        | **Material**                      | **Thickness, in** | **Weight, lb** | **Cost, \$** |
|------------------|------------------------------|-----------------------------------|-------------------|----------------|--------------|
| 2614-110         | Outrigger leg side plate (4) | A572 Gr 50 with CVN at -20F       | 1/2               | 143.5          | 130.59       |
| 2614-220         | Drive wheel tread (2)        | MDI/PTMEG polyether urethane, 85A | 0.75, fixed       | 5.8            | 57.26        |
| 2614-310         | Bus bar (2)                  | C11000 copper H02, tin plated     | 1/4               | 6.9            | 55.31        |
| 2614-325         | Charge contact plate (2)     | C18200 chromium copper TH04       | 3/8, fixed        | 2.9            | 47.67        |
| 2614-345         | Brake resistor board (2)     | G-7 glass/silicone                | 1/4, fixed        | 0.7            | 21.37        |
| 2614-510         | Cover set (1)                | Flame-retardant PC/ABS            | 0.187             | 39.4           | 161.39       |
| **Total**        |                              |                                   |                   | **199.2**      | **473.59**   |
| Plan target, max |                              |                                   |                   | 205.0          | 500.00       |
| Margin           |                              |                                   |                   | 5.8            | 26.41        |

Weight and cost are per vehicle at net part size, as the plan defines them. The bus bar cost includes \$5.60 of tin plating. Where more than one material passed, I chose by lowest cost after the \$3.00 per pound credit.

#### What to order and settle early

| **Order**                                  | **Lead**                | **Arrives if ordered Nov 2** | **First buy**              | **Covers**  |
|--------------------------------------------|-------------------------|------------------------------|----------------------------|-------------|
| A572 Gr 50 + S5 plate, 1/2 in (Vandermeer) | 9 weeks                 | January 4                    | 10,000 lb minimum, \$9,100 | 69 vehicles |
| PC/ABS sheet, 0.187 in (Lakeland)          | 6 weeks                 | December 14                  | 2,000 lb minimum, \$8,200  | 50 vehicles |
| Treads cast on our hubs (Rollcast)         | 5 weeks                 | December 7                   | 8 treads, \$229            | Pilot       |
| C18200 plate, 3/8 in (Hartwell)            | 3 weeks                 | November 23                  | 100 lb minimum, \$1,650    | 34 vehicles |
| C11000 bar, 1/4 x 1-1/2 (Keystone)         | 2 weeks, then tin plate | November 16                  | 100 lb minimum, \$720      | 14 vehicles |
| G-7 sheet, 1/4 in (Great Western)          | 2 weeks, in stock       | November 16                  | 4 vehicle sets, \$85 net   | Pilot       |

The supplier minimums make the first buy about **\$20,000**, which is stock we will use up in 2027 production. To settle by November 2:

- **Leg and chassis plate together (Harold, Bryan).** The chassis calls for the same plate in 1/2 and 3/8, and the leg cap plate uses the 3/8. The mill takes one thickness per order, so combine all the 1/2 in, and check whether the 3/8 is already covered. If not, it is a second nine-week, 10,000 lb order that the pilot also depends on.

- **Fallback for the leg plate.** If Vandermeer cannot hold January 4, A514 Gr B in 1/2 in is six weeks with a 5,000 lb minimum (\$7,750). It adds \$92 a vehicle, needs preheat, and its PO must state the same CVN test. It has to be ordered by November 23 to arrive by January 4.

- **Cover color (Bryan, Ronald).** The sheet minimum is per color and per thickness, so I have called out one color, black, as on the BOM. A second color is another \$8,200.

- **Hubs (Harold).** Eight 2614-210 hubs need to be at Rollcast when casting starts.

- **Cover molds (Bryan).** Tell the former that the sheet is now PC/ABS before molds are cut, so shrinkage and drying are right.

- **Prices (Harold).** All quotes end December 31, and copper is priced at its October 12 metal value.

#### Part by part

##### 2614-110 Outrigger leg side plate: A572 Gr 50 with CVN, 1/2 in

[TABLE]

**Why it wins.** Stiffness sets the thickness: it needs 0.469 in, fatigue 0.459 in and strength 0.386 in, so 1/2 in is the stock size. At 1/2 in the plate has a 2.6 factor on yield, a 12.9 ksi fatigue range against 14, and 0.031 in deflection against 0.033. It carries the -20F guarantee ES-114 asks for and takes 36 lb off the vehicle.

**Second.** A656 Gr 80 also passes, but stiffness and weld fatigue are the same for every steel. At 3/8 in it deflects 0.041 in and runs at 17.1 ksi, so it needs 1/2 in too and costs \$24 more.

**Placeholder.** A36 has no guaranteed toughness, so it cannot be used in a welded leg below 0F. It also needs 5/8 in. The clean inspection after the trial covers 11 weeks and does not change that. Standard A572 has the same toughness gap, so the S5 wording must stay on the drawing and the PO.

##### 2614-220 Drive wheel tread: MDI/PTMEG polyether urethane, 85A

[TABLE]

**Why it wins.** It is the only compound that passes all four requirements: 820 lb/in load rating against 743 needed, stiffening at -58F, wet frost friction 0.50 and hydrolysis rating A.

**Second.** Nothing else passes. The 75A version of the same family grips better (0.55) but carries only 560 lb/in. TDI/PTMEG at 90A misses on friction (0.41) and hydrolysis (B).

**Placeholder.** The 95A polyester stiffens at -5F, has 0.36 friction and is rated D for hydrolysis. That matches the flat spots, overrun stops and sticky, shedding edges Alan saw.

##### 2614-310 Bus bar: C11000 copper H02, 1/4 in, tin plated

[TABLE]

**Why it wins.** The 1/4 in bar drops 24.7 mV at 400 A and 70C against the 26 mV limit. It is the lowest-cost metal that fits. Tin on the bar matches the tin-plated lugs in a wet joint. C11000 H04 ties on drop, weight and price, and can be used if H02 runs short. After that comes C10200 at \$12 more.

**Diana, why not aluminum.** The tray is too small for it. At the full 3/8 x 1-1/2 in, the 6101-T6 placeholder drops 29.6 mV. The best aluminum we have, 1350, drops 27.1 mV, and it is soft and relaxes under bolted joints. 6101 would need a bar 1.7 in wide at 3/8 in, and the tray cannot change. Plating would fix the white powder from the trial but not the voltage drop. Copper adds 3.8 lb a vehicle, and the six parts still come in under target.

**For the design.** The bar is now 1/8 in thinner than the tray allows. Please check its support in the slot and the bolt lengths at both ends.

##### 2614-325 Charge contact plate: C18200 chromium copper

[TABLE]

**Why it wins.** It conducts at 80% IACS and still reads 76 HRB after 1,000 hours at 400F. It is the cheapest alloy that does both, and the mill has it in stock.

**Second.** C18150 chromium zirconium copper holds 3 HRB more and costs \$10 more. C15000 conducts better (93%) but ends at 59 HRB, below the 65 limit.

**Placeholder.** Hard C11000 loses its temper above about 350F and ends below 10 HRB. That fits the dishing and softness in the trial.

##### 2614-345 Brake resistor board: G-7 glass/silicone

[TABLE]

**Why it wins.** It is rated to 220C against 210C, and keeps 12.5 ksi at 400F. The shock load puts 2.64 ksi in the board, so the factor is 4.7 against 4.0. That ignores the holes, as the sketch directs. **Diana, please confirm that basis before the freeze:** through the two bank bolt holes the factor is about 3.8. If you want 4.0 there too, bonded mica gives 5.1.

**Second.** Silicone-bonded mica is stronger hot but costs \$15 more, needs bushings to stop its edges splitting at the bolts, and takes five weeks with a 50 lb minimum (\$1,900). G-11 is strong enough but rated only to 180C.

**Placeholder.** G-10 is rated to 130C and is past its glass transition at 400F, where its factor is 3.0. That fits the brown, blistered boards and loose bolts in the trial.

##### 2614-510 Cover set: flame-retardant PC/ABS, 0.187 in

[TABLE]

**Why it wins.** It is the only sheet that passes everything: 4.2 ft-lb/in at -20F, V-0, HDT 185F and cleaner rating B. At 0.187 in it is 16% stiffer than the GF-45 cover. The next size down, 0.156 in, has only 67% of the stiffness. It weighs 5 lb more than the ABS.

**Second.** Nothing else passes. Flame-retardant polycarbonate misses only on the floor cleaner, which cracks it (rating D). FRP panel cannot be thermoformed. Flame-retardant ABS is too brittle cold (0.9).

**Placeholder.** General purpose ABS has 1.2 ft-lb/in at -20F, which fits the corner cracks in the trial, and it is HB, so it cannot sit over the power electronics.

#### What this rests on

- Except for yield and tensile, the data table gives typical values. The callouts therefore ask suppliers to meet minimums. Three of those limits are mine and not in the plan: 85 +/-3 Shore A, 70 HRB as supplied, and 10.6 ksi at 400F. Harold should have the suppliers confirm them with the orders.

- The ES-114 rule quoted to us covers plate. I suggest Bryan also specify a weld filler rated 20 ft-lb at -20F for the chassis joint.

- On the pilot trucks, please measure bus bar temperature in the tray at 400 A (the drop is figured at 70C), and bump-test formed cover corners at -20F.

The workbook, GF-45F_Materials_Selection_Workbook.xlsx, has every candidate, the calculations and the order dates.

#### Approval

| Vikram Wheeler: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ | Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
|----------------------------------------------------------|------------------------------------------------|

## GF-45F\_Materials\_Selection\_Workbook.xlsx

[Open the file](output/GF-45F_Materials_Selection_Workbook.xlsx) · Excel workbook, 55 KB

**Sheet: Summary**

| GF-45F materials selection: six open parts |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Backs the materials recommendation memo for NP-2614. Plan PP-2614 Rev B, data MDT-07 Rev 14, prices 2026-10-13. |   |   |   |   |   |   |   |   |   |   |   |
| Part | Description | Qty per vehicle | Recommended material | MDT-07 code | Thickness, in | Weight per vehicle, lb | Material cost per vehicle, \$ | Placeholder (BOM P3) | Placeholder weight, lb | Placeholder cost, \$ | Second, or nearest miss |
| 2614-110 | Outrigger leg side plate | 4 | ASTM A572 Gr 50 with CVN (A6 S5) | S-04 | 0.5 | 143.502 | 130.587 | A36, 5/8 | 179.377 | 139.914 | Second: A656 Gr 80, +\$24.40 |
| 2614-220 | Drive wheel tread | 2 | MDI/PTMEG polyether urethane, 85A | T-04 | 0.75 (fixed) | 5.8428 | 57.2599 | TDI/polyester, 95A | 6.9453 | 58.3403 | Nearest miss: same family at 75A (load) |
| 2614-310 | Bus bar, battery to contactor | 2 | C11000 copper H02, tin plated | C-01 | 0.25 | 6.9041 | 55.3097 | 6101-T6 aluminum, 3/8, bare | 3.1261 | 12.1918 | Ties with C11000 H04. Next: C10200, +\$11.74 |
| 2614-325 | Charge contact plate | 2 | C18200 chromium copper TH04 | C-06 | 0.375 | 2.889 | 47.6685 | C11000 H04, 3/8 | 2.907 | 20.9304 | Second: C18150, +\$9.53 |
| 2614-345 | Brake resistor mounting board | 2 | NEMA G-7 glass/silicone | L-04 | 0.25 | 0.7371 | 21.3745 | G-10/FR-4, 1/4 | 0.8021 | 10.0261 | Second: bonded mica, +\$15.52 after credit |
| 2614-510 | Cover set | 1 | PC/ABS, flame retardant | P-03 | 0.187 | 39.3639 | 161.392 | ABS, 0.187 | 34.402 | 89.4453 | Nearest miss: FR polycarbonate (floor cleaner) |
| Total, six parts |   |   |   |   |   | 199.238 | 473.591 |   | 227.56 | 330.848 |   |
| Target, max |   |   |   |   |   | 205 | 500 |   |   |   |   |
| Margin |   |   |   |   |   | 5.7615 | 26.409 |   |   |   |   |
| Result |   |   |   |   |   | Pass | Pass |   |   |   |   |
| Whole vehicle |   |   |   |   |   |   |   |   |   |   |   |
| BOM P3 total with placeholders, lb |   |   | 5493.12 |   |   |   |   |   |   |   |   |
| Change from these six parts, lb |   |   | -28.321 |   |   |   |   |   |   |   |   |
| Vehicle total with recommended parts, lb |   |   | 5464.8 |   |   |   |   |   |   |   |   |
| Vehicle target, lb max |   |   | 5500 |   |   |   |   |   |   |   |   |
| Bus bar cost includes tin plating at \$2.80 each. "+\$" figures are the extra cost per vehicle against the recommended material, after the \$3.00/lb credit. Blue = entered data, black = calculated. |   |   |   |   |   |   |   |   |   |   |   |
| Sheets: Requirements (all inputs), one sheet per part (every candidate in MDT-07 for that family), Orders (pilot buys and dates), Checks and notes. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Requirements**

| Requirements and fixed inputs |   |   |   |   |   |
|---|---|---|---|---|---|
| Change a blue value here and every part sheet recalculates. Source: PP-2614 Rev B sec. 4 and 5, SK-2614 Rev A, MDT-07 Rev 14. |   |   |   |   |   |
| Part | Input | Value | Unit | Name used in formulas | Source |
| Program | Weight target, six parts | 205 | lb | Tgt\_Weight | Plan sec. 4 |
| Program | Material cost target, six parts | 500 | \$ | Tgt\_Cost | Plan sec. 4 |
| Program | Credit per pound saved | 3 | \$/lb | Credit | Plan sec. 4 |
| Program | Plastic/tread/board density factor | 0.0361 | lb/in3 per SG | SGf | MDT-07 Read first |
| Program | Pilot vehicles | 4 |   | Pilot\_Qty | Plan sec. 3 |
| Program | Long-lead PO date | 2026-11-02 | date | PO\_Date | Plan sec. 6 |
| Program | Pilot parts in house | 2027-01-18 | date | InHouse | Plan sec. 6 |
| 2614-110 | Quantity per vehicle | 4 |   | Leg\_Qty | SK sheet 1 |
| 2614-110 | Wheel load per plate | 1350 | lb | Leg\_P | Plan sec. 5 |
| 2614-110 | Arm, weld to wheel pin | 24 | in | Leg\_L | SK sheet 1 |
| 2614-110 | Plate depth | 5.5 | in | Leg\_h | SK sheet 1 |
| 2614-110 | Blank length | 46 | in | Leg\_Len | SK sheet 1 |
| 2614-110 | Dynamic multiplier (static check only) | 1.5 |   | Leg\_Dyn | Plan sec. 5 |
| 2614-110 | Factor on yield | 2 |   | Leg\_FoS | Plan sec. 5 |
| 2614-110 | Max deflection at wheel | 0.033 | in | Leg\_Defl | Plan sec. 5 |
| 2614-110 | Max thickness | 0.625 | in | Leg\_Tmax | Plan sec. 5 |
| 2614-110 | CVN required | 20 | ft-lb avg | Leg\_CVN | ES-114 sec. 4.2 |
| 2614-110 | CVN test temperature | -20 | F | Leg\_CVNT | Plan sec. 2, ES-114 |
| 2614-220 | Quantity per vehicle | 2 |   | Trd\_Qty | SK sheet 2 |
| 2614-220 | Wheel load | 2600 | lb | Trd\_P | Plan sec. 5 |
| 2614-220 | Width | 3.5 | in | Trd\_W | Plan sec. 5 |
| 2614-220 | Outside diameter | 10 | in | Trd\_OD | Plan sec. 5 |
| 2614-220 | Inside diameter | 8.5 | in | Trd\_ID | Plan sec. 5 |
| 2614-220 | Cold stiffening temperature, max | -30 | F | Trd\_Cold | Plan sec. 5 |
| 2614-220 | Wet frost friction, min | 0.45 |   | Trd\_Mu | Plan sec. 5 |
| 2614-310 | Quantity per vehicle | 2 |   | Bus\_Qty | SK sheet 3 |
| 2614-310 | Current | 400 | A | Bus\_I | Plan sec. 5 |
| 2614-310 | Max voltage drop per bar | 26 | mV | Bus\_mV | Plan sec. 5 |
| 2614-310 | Length of current path | 28.5 | in | Bus\_L | Plan sec. 5 |
| 2614-310 | Width | 1.5 | in | Bus\_W | Plan sec. 5 |
| 2614-310 | Max thickness | 0.375 | in | Bus\_Tmax | Plan sec. 5 |
| 2614-310 | Bar temperature | 70 | C | Bus\_T | Plan sec. 5 |
| 2614-310 | Copper resistivity, 100% IACS at 20C | 0.6788 | microhm-in | Rho100 | MDT-07 Read first |
| 2614-310 | Tin plate, each bar | 2.8 | \$ | Bus\_Plate | Price sheet row 53, LP-1904 |
| 2614-325 | Quantity per vehicle | 2 |   | Cnt\_Qty | SK sheet 4 |
| 2614-325 | Plate volume, 6.0 x 2.0 x 0.375 | 4.5 | in3 | Cnt\_Vol | Plan sec. 5 |
| 2614-325 | Conductivity, min | 75 | % IACS | Cnt\_Cond | Plan sec. 5 |
| 2614-325 | Hardness after 1,000 h at 400F, min | 65 | HRB | Cnt\_HRB | Plan sec. 5 |
| 2614-325 | Fixed thickness | 0.375 | in | Cnt\_T | Plan sec. 5 |
| 2614-345 | Quantity per vehicle | 2 |   | Brd\_Qty | SK sheet 5 |
| 2614-345 | Resistor bank weight | 22 | lb | Brd\_Wt | Plan sec. 5 |
| 2614-345 | Shock | 5 | g | Brd\_g | Plan sec. 5 |
| 2614-345 | Span, simply supported | 6 | in | Brd\_Span | Plan sec. 5 |
| 2614-345 | Length | 8 | in | Brd\_L | Plan sec. 5 |
| 2614-345 | Width | 3 | in | Brd\_b | Plan sec. 5 |
| 2614-345 | Thickness | 0.25 | in | Brd\_t | Plan sec. 5 |
| 2614-345 | Factor on 400F flexural strength | 4 |   | Brd\_FoS | Plan sec. 5 |
| 2614-345 | Temperature index, min | 210 | C | Brd\_TI | Plan sec. 5 |
| 2614-510 | Sheet area, all four pieces | 34 | sq ft | Cov\_A | SK sheet 6 |
| 2614-510 | GF-45 cover modulus (ABS) | 320 | ksi | Cov\_E0 | MDT-07 P-01 |
| 2614-510 | GF-45 cover thickness | 0.187 | in | Cov\_T0 | Plan sec. 5 |
| 2614-510 | Notched Izod at -20F, min | 2 | ft-lb/in | Cov\_Izod | Plan sec. 5 |
| 2614-510 | HDT at 264 psi, min | 160 | F | Cov\_HDT | Plan sec. 5 |

**Sheet: 110 Leg plate**

| 2614-110 Outrigger leg side plate |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cantilever, 24 in arm, bending about the 5.5 in depth. Thickness is the smallest stock size that meets strength, fatigue and stiffness. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Moment at weld, 1,350 lb |   |   | 32400 | in-lb |   |   |   |   |   |   |   |   |   |   |   |
| Moment with 1.5 dynamic |   |   | 48600 | in-lb |   |   |   |   |   |   |   |   |   |   |   |
| Code | Material | Plate or sheet form? Y/N | Density, lb/in3 | Yield for design, ksi | Modulus, Msi | Allowable stress range, ksi | CVN avg, ft-lb (0 = none guaranteed) | CVN test temp, F | CVN exempt? Y/N | Price, \$/lb | T for strength, in | T for fatigue, in | T for stiffness, in | T needed, in | Next stock T, in |
| S-01 | ASTM A36 | Y | 0.2836 | 36 | 29 | 14 | 0 |   | N | 0.78 | 0.5355 | 0.459 | 0.4688 | 0.5355 | 0.625 |
| S-02 | ASTM A500 Gr C tube | N | 0.2836 | 50 | 29 | 14 | 0 |   | N | 0.96 | 0.3856 | 0.459 | 0.4688 | 0.4688 | none |
| S-03 | ASTM A572 Gr 50 | Y | 0.2836 | 50 | 29 | 14 | 0 |   | N | 0.82 | 0.3856 | 0.459 | 0.4688 | 0.4688 | 0.5 |
| S-04 | ASTM A572 Gr 50 with CVN (A6 S5) | Y | 0.2836 | 50 | 29 | 14 | 20 | -20 | N | 0.91 | 0.3856 | 0.459 | 0.4688 | 0.4688 | 0.5 |
| S-05 | ASTM A709 Gr 50T2 | Y | 0.2836 | 50 | 29 | 14 | 15 | 40 | N | 0.9 | 0.3856 | 0.459 | 0.4688 | 0.4688 | 0.5 |
| S-06 | ASTM A656 Gr 80 Type 7 with CVN | Y | 0.2836 | 80 | 29 | 14 | 20 | -20 | N | 1.08 | 0.241 | 0.459 | 0.4688 | 0.4688 | 0.5 |
| S-07 | ASTM A514 Gr B (CVN by order) | Y | 0.2836 | 100 | 29 | 14 | 20 | -20 | N | 1.55 | 0.1928 | 0.459 | 0.4688 | 0.4688 | 0.5 |
| S-08 | AISI 4140 Q&amp;T bar | N | 0.2836 | 95 | 29.7 | 14 | 0 |   | N | 1.42 | 0.2029 | 0.459 | 0.4578 | 0.459 | none |
| S-09 | ASTM A240 304L | Y | 0.29 | 25 | 28 | 14 |   |   | Y | 2.45 | 0.7712 | 0.459 | 0.4856 | 0.7712 | none |
| S-10 | ASTM A240 316L | Y | 0.29 | 25 | 28 | 14 |   |   | Y | 3.65 | 0.7712 | 0.459 | 0.4856 | 0.7712 | none |
| S-11 | 17-4PH H1025 bar | N | 0.282 | 145 | 28.5 | 14 | 0 |   | N |   | 0.133 | 0.459 | 0.4771 | 0.4771 | none |
| S-12 | 5052-H32 sheet | Y | 0.097 | 23 | 10.2 | 5 |   |   | Y | 2.95 | 0.8382 | 1.2853 | 1.333 | 1.333 | none |
| S-13 | 6061-T651 (15 ksi at weld) | Y | 0.098 | 15 | 10 | 5 |   |   | Y | 3.6 | 1.2853 | 1.2853 | 1.3596 | 1.3596 | 1.5 |
| S-14 | A380.0-F die casting | N | 0.098 | 23 | 10.3 | 5 |   |   | Y |   | 0.8382 | 1.2853 | 1.32 | 1.32 | none |
| Green row = recommended. Grey row = BOM P3 placeholder. Blue = data from MDT-07 Rev 14 and the 2026-10-13 price sheet; black = calculated. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 6061-T651 uses the 15 ksi yield MDT-07 gives within 1 in of a weld, because the critical section is at the chassis weld. With the 35 ksi base-metal yield it still fails on fatigue (1.29 in). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A514: MDT-07 says 20 ft-lb at -20F is available by order. ES-114 also wants longitudinal, by heat, so both would have to be written into the PO. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Results by thickness (fatigue and stiffness do not depend on steel grade) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T, in | Section modulus, in3 |   | Static stress, ksi | Factor, 36 ksi | Factor, 50 ksi | Factor, 80 ksi | Stress range, ksi (14 max) | Deflection, in (0.033 max) | With shear, in | Fatigue | Stiffness | lb per vehicle |   |   |   |
| 0.375 | 1.8906 |   | 25.7058 | 1.4005 | 1.9451 | 3.1121 | 17.1372 | 0.0413 | 0.0429 | Fail | Fail | 107.626 |   |   |   |
| 0.5 | 2.5208 |   | 19.2793 | 1.8673 | 2.5934 | 4.1495 | 12.8529 | 0.0309 | 0.0322 | Pass | Pass | 143.502 |   |   |   |
| 0.625 | 3.151 |   | 15.4235 | 2.3341 | 3.2418 | 5.1869 | 10.2823 | 0.0248 | 0.0258 | Pass | Pass | 179.377 |   |   |   |

… (more columns in the original file)

**Sheet: 220 Drive tread**

| 2614-220 Drive wheel tread |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cast ring 10.0 OD x 8.5 ID x 3.5 wide. Size is fixed, so this is a straight screen. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tread volume, each |   |   | 76.2818 | in3 |   |   |   |   |   |   |   |   |   |   |   |
| Load needed |   |   | 742.857 | lb per in of width |   |   |   |   |   |   |   |   |   |   |   |
| Code | Compound | Specific gravity | Load rating, lb/in | Cold stiffening temp, F | Hydrolysis rating | Wet frost friction | Price, \$/lb | Load margin (rating / needed) | Load | Cold | Friction | Hydrolysis | Meets all | Weight per vehicle, lb | Material cost per vehicle, \$ |
| T-01 | TDI / polyester urethane, 95A | 1.26 | 1150 | -5 | D | 0.36 | 8.4 | 1.5481 | Pass | Fail | Fail | Fail | Fail | 6.9453 | 58.3403 |
| T-02 | MDI / polyester urethane, 90A | 1.21 | 950 | -15 | C | 0.4 | 8.75 | 1.2788 | Pass | Fail | Fail | Fail | Fail | 6.6697 | 58.3596 |
| T-03 | TDI / PTMEG polyether urethane, 90A | 1.09 | 900 | -38 | B | 0.41 | 9.35 | 1.2115 | Pass | Pass | Fail | Fail | Fail | 6.0082 | 56.1768 |
| T-04 | MDI / PTMEG polyether urethane, 85A | 1.06 | 820 | -58 | A | 0.5 | 9.8 | 1.1038 | Pass | Pass | Pass | Pass | Pass | 5.8428 | 57.2599 |
| T-05 | MDI / PTMEG polyether urethane, 75A | 1.05 | 560 | -65 | A | 0.55 | 9.6 | 0.7538 | Fail | Pass | Pass | Pass | Fail | 5.7877 | 55.5622 |
| T-06 | NDI / polyester urethane, 93A | 1.26 | 1400 | -15 | C | 0.37 | 15.2 | 1.8846 | Pass | Fail | Fail | Fail | Fail | 6.9453 | 105.568 |
| T-07 | Natural rubber / SBR, 70A | 1.14 | 380 | -50 | A | 0.58 | 4.1 | 0.5115 | Fail | Pass | Pass | Pass | Fail | 6.2838 | 25.7637 |
| T-08 | Cast nylon 6 | 1.15 | 2600 |   | B | 0.18 |   | 3.5 | Pass | Fail | Fail | Fail | Fail | 6.3389 | - |
| Green row = recommended. Grey row = BOM P3 placeholder. Blue = data from MDT-07 Rev 14 and the 2026-10-13 price sheet; black = calculated. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Only T-04 passes, so there is no ranked second. The nearest are T-05 (one miss: load, 560 against 743 lb/in) and T-03 (two misses: friction 0.41 and hydrolysis B). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Load ratings are for a 10 in wheel with 3/4 in tread at up to 4 mph, which is our geometry and above our 3.5 mph, so no correction is applied. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cast nylon 6: MDT-07 gives no stiffening temperature. It fails on friction and hydrolysis regardless. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: 310 Bus bar**

| 2614-310 Bus bar, battery to contactor |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every candidate is priced with electro-tin plate (\$2.80 each) because the joints are wet and mate with tin-plated lugs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Code | Alloy and temper | Density, lb/in3 | % IACS at 20C | Temp coeff, per C | Price, \$/lb | Resistivity at 70C, microhm-in | Drop at full 3/8 in tray size, mV | T needed, in | Next stock T, in | Drop at stock T, mV | Voltage drop within tray | Meets all | Weight per vehicle, lb | Material cost per vehicle, \$ | Cost + \$3 x weight, for ranking |
| C-01 | C11000 ETP copper, H02 | 0.323 | 100 | 0.0039 | 7.2 | 0.8122 | 16.4603 | 0.2374 | 0.25 | 24.6904 | Pass | Pass | 6.9041 | 55.3097 | 76.0221 |
| C-02 | C11000 ETP copper, H04 | 0.323 | 100 | 0.0039 | 7.2 | 0.8122 | 16.4603 | 0.2374 | 0.25 | 24.6904 | Pass | Pass | 6.9041 | 55.3097 | 76.0221 |
| C-03 | C10200 OF copper, H02 | 0.323 | 101 | 0.0039 | 8.9 | 0.8045 | 16.3041 | 0.2352 | 0.25 | 24.4562 | Pass | Pass | 6.9041 | 67.0467 | 87.7591 |
| C-04 | C14500 tellurium copper, H02 | 0.323 | 93 | 0.0037 | 8.65 | 0.8631 | 17.4921 | 0.2523 | 0.375 | 17.4921 | Pass | Pass | 10.3562 | 95.181 | 126.25 |
| C-05 | C15000 zirconium copper, TH04 | 0.321 | 93 | 0.0037 | 17.4 | 0.8631 | 17.4921 | 0.2523 | 0.375 | 17.4921 | Pass | Pass | 10.2921 | 184.682 | 215.558 |
| C-06 | C18200 chromium copper, TH04 | 0.321 | 80 | 0.0031 | 16.5 | 0.9817 | 19.8961 | 0.287 | 0.375 | 19.8961 | Pass | Pass | 10.2921 | 175.419 | 206.295 |
| C-07 | C18150 Cr-Zr copper, TH04 | 0.321 | 80 | 0.0031 | 19.8 | 0.9817 | 19.8961 | 0.287 | 0.375 | 19.8961 | Pass | Pass | 10.2921 | 209.383 | 240.259 |
| C-08 | C17510 Ni-Be copper, TH04 | 0.319 | 50 | 0.002 | 34 | 1.4906 | 30.2104 | 0.4357 | 0.5 | 22.6578 | Fail | Fail | - | - | - |
| C-09 | C17200 beryllium copper, TH04 | 0.298 | 22 | 0.0009 | 38.5 | 3.2243 | 65.3458 | 0.9425 | none | - | Fail | Fail | - | - | - |
| C-10 | C51000 phosphor bronze, H04 | 0.32 | 15 | 0.0006 | 12.6 | 4.6611 | 94.4648 | 1.3625 | none | - | Fail | Fail | - | - | - |
| C-11 | C26000 cartridge brass, H02 | 0.308 | 28 | 0.0011 |   | 2.5576 | 51.8345 | 0.7476 | none | - | Fail | Fail | - | - | - |
| C-12 | 1350 aluminum, H12 | 0.0975 | 61 | 0.004 | 3.4 | 1.337 | 27.0968 | 0.3908 | 0.5 | 20.3226 | Fail | Fail | - | - | - |
| C-13 | 6101 aluminum, T6 | 0.0975 | 55 | 0.0036 | 3.9 | 1.4582 | 29.5526 | 0.4262 | 0.5 | 22.1644 | Fail | Fail | - | - | - |
| Green row = recommended. Grey row = BOM P3 placeholder. Blue = data from MDT-07 Rev 14 and the 2026-10-13 price sheet; black = calculated. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| C11000 H02 and H04 tie on every number. H02 is recommended because MDT-07 lists it as the ASTM B187 bus bar stock that plates well. H04 is an acceptable substitute in this part if H02 runs short. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1350 aluminum is the closer aluminum: 27.1 mV at the full 3/8 in tray size, 4% over the limit. MDT-07 also warns it is soft and relaxes under bolted joints. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MDT-07 lists C17200, C51000 and C26000 as strip or sheet plus 1/4 in. Only the 1/4 in is entered. All three fail by a wide margin. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Why not aluminum: what it would take |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Code | Alloy | Drop at 3/8 in, mV | Over the limit by | T needed at 1.50 wide, in | Width needed at 3/8, in | Bar temp where 3/8 just passes, C | Weight at 3/8, lb/vehicle | Cost at 3/8, tin plated, \$ |   |   |   |   |   |   |   |
| C-12 | 1350 aluminum, H12 | 27.0968 | 0.0422 | 0.3908 | 1.5633 | 57.9321 | 3.1261 | 16.2287 |   |   |   |   |   |   |   |
| C-13 | 6101 aluminum, T6 | 29.5526 | 0.1366 | 0.4262 | 1.705 | 30.8732 | 3.1261 | 17.7918 |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: 325 Contact plate**

| 2614-325 Charge contact plate |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 6.0 x 2.0 x 0.375 in, unplated. Hardness is room-temperature HRB after 1,000 h at 400F. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Code | Alloy and temper | Density, lb/in3 | % IACS | Hardness as supplied, HRB | Hardness after heat soak, HRB | Price, \$/lb | Conductivity | Hot hardness | 0.375 in stock | Meets all | Weight per vehicle, lb | Material cost per vehicle, \$ | Cost + \$3 x weight, for ranking | Rank among passes | Knocked out by |
| C-01 | C11000 ETP copper, H02 | 0.323 | 100 | 40 | 10 | 7.2 | Pass | Fail | Pass | Fail | 2.907 | 20.9304 | 29.6514 | - | softens at 400F |
| C-02 | C11000 ETP copper, H04 | 0.323 | 100 | 50 | 10 | 7.2 | Pass | Fail | Pass | Fail | 2.907 | 20.9304 | 29.6514 | - | softens at 400F |
| C-03 | C10200 OF copper, H02 | 0.323 | 101 | 40 | 10 | 8.9 | Pass | Fail | Pass | Fail | 2.907 | 25.8723 | 34.5933 | - | softens at 400F |
| C-04 | C14500 tellurium copper, H02 | 0.323 | 93 | 44 | 15 | 8.65 | Pass | Fail | Pass | Fail | 2.907 | 25.1456 | 33.8665 | - | softens at 400F |
| C-05 | C15000 zirconium copper, TH04 | 0.321 | 93 | 62 | 59 | 17.4 | Pass | Fail | Pass | Fail | 2.889 | 50.2686 | 58.9356 | - | softens at 400F |
| C-06 | C18200 chromium copper, TH04 | 0.321 | 80 | 78 | 76 | 16.5 | Pass | Pass | Pass | Pass | 2.889 | 47.6685 | 56.3355 | 1 |   |
| C-07 | C18150 Cr-Zr copper, TH04 | 0.321 | 80 | 80 | 79 | 19.8 | Pass | Pass | Pass | Pass | 2.889 | 57.2022 | 65.8692 | 2 |   |
| C-08 | C17510 Ni-Be copper, TH04 | 0.319 | 50 | 96 | 95 | 34 | Fail | Pass | Pass | Fail | 2.871 | 97.614 | 106.227 | - | conductivity |
| C-09 | C17200 beryllium copper, TH04 | 0.298 | 22 | 110 | 110 | 38.5 | Fail | Pass | Fail | Fail | 2.682 | 103.257 | 111.303 | - | conductivity; not stocked at 0.375 |
| C-10 | C51000 phosphor bronze, H04 | 0.32 | 15 | 87 | 84 | 12.6 | Fail | Pass | Fail | Fail | 2.88 | 36.288 | 44.928 | - | conductivity; not stocked at 0.375 |
| C-11 | C26000 cartridge brass, H02 | 0.308 | 28 | 70 | 66 |   | Fail | Pass | Fail | Fail | 2.772 | - | - | - | conductivity; not stocked at 0.375 |
| C-12 | 1350 aluminum, H12 | 0.0975 | 61 | 0 | 0 | 3.4 | Fail | Fail | Pass | Fail | 0.8775 | 2.9835 | 5.616 | - | conductivity; softens at 400F |
| C-13 | 6101 aluminum, T6 | 0.0975 | 55 | 0 | 0 | 3.9 | Fail | Fail | Pass | Fail | 0.8775 | 3.4223 | 6.0548 | - | conductivity; softens at 400F |
| Green row = recommended. Grey row = BOM P3 placeholder. Blue = data from MDT-07 Rev 14 and the 2026-10-13 price sheet; black = calculated. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Heat-soak entries: MDT-07 says "Soft (&lt;10)" or "Soft (&lt;15)" for the plain coppers, entered here at the top of that range. C17200 is above the B scale (39 HRC) and is entered as 110. Aluminum is n/a, entered as 0; it fails on conductivity anyway. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| C15000 zirconium copper is the close miss: 93% IACS but 59 HRB against 65. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: 345 Resistor board**

| 2614-345 Brake resistor mounting board |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 8.0 x 3.0 x 0.250 in, simply supported at 6.0 in, centre load. Holes ignored per SK-2614-345 note 4. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Shock load per board |   |   | 55 | lb |   |   |   |   |   |   |   |   |   |   |   |
| Bending moment, PL/4 |   |   | 82.5 | in-lb |   |   |   |   |   |   |   |   |   |   |   |
| Bending stress, gross section |   |   | 2.64 | ksi |   |   |   |   |   |   |   |   |   |   |   |
| Flexural strength needed at 400F |   |   | 10.56 | ksi |   |   |   |   |   |   |   |   |   |   |   |
| Code | Material | Specific gravity | Temperature index, C | Flexural strength at 400F, ksi | UL 94 | Price, \$/lb | Factor at 400F (4.0 min) | Temp index | Strength | V-0 | Meets all | Weight per vehicle, lb | Material cost per vehicle, \$ | Cost + \$3 x weight, for ranking | Rank among passes |
| L-01 | GPO-3 glass/polyester | 1.85 | 130 | 4 | V-0 | 5.6 | 1.5152 | Fail | Fail | Pass | Fail | 0.8021 | 4.4917 | 6.8979 | - |
| L-02 | G-10/FR-4 glass/epoxy | 1.85 | 130 | 8 | V-0 | 12.5 | 3.0303 | Fail | Fail | Pass | Fail | 0.8021 | 10.0261 | 12.4323 | - |
| L-03 | G-11 glass/epoxy, high temp | 1.84 | 180 | 14 | V-0 | 16.8 | 5.303 | Fail | Pass | Pass | Fail | 0.7978 | 13.4022 | 15.7955 | - |
| L-04 | G-7 glass/silicone | 1.7 | 220 | 12.5 | V-0 | 29 | 4.7348 | Pass | Pass | Pass | Pass | 0.7371 | 21.3745 | 23.5857 | 1 |
| L-05 | Phlogopite mica, silicone bonded | 2.2 | 500 | 17 | V-0 | 38 | 6.4394 | Pass | Pass | Pass | Pass | 0.9538 | 36.2456 | 39.1071 | 2 |
| L-06 | PEEK, 30% glass | 1.51 | 240 | 13 | V-0 | 78 | 4.9242 | Pass | Pass | Pass | Pass | 0.6547 | 51.0647 | 53.0287 | 3 |
| L-07 | Canvas phenolic, grade CE | 1.36 | 115 | 3 | HB |   | 1.1364 | Fail | Fail | Fail | Fail | 0.5896 | - | - | - |
| L-08 | PTFE, 25% glass | 2.2 | 260 | 0.8 | V-0 | 24 | 0.303 | Pass | Fail | Pass | Fail | 0.9538 | 22.892 | 25.7535 | - |
| L-09 | Nylon 66, 33% glass | 1.38 | 130 | 9 | HB |   | 3.4091 | Fail | Fail | Fail | Fail | 0.5983 | - | - | - |
| Green row = recommended. Grey row = BOM P3 placeholder. Blue = data from MDT-07 Rev 14 and the 2026-10-13 price sheet; black = calculated. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mica also passes, but MDT-07 warns that its edges delaminate if bolted through without bushings. Bushings are not in the cost shown. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: 510 Cover set**

| 2614-510 Cover set |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Thickness is the smallest stock sheet with modulus x T cubed at least equal to 0.187 in ABS. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Code | Material | Specific gravity | Flexural modulus, ksi | Izod at -20F, ft-lb/in | V-0 from T =, in (blank = HB) | HDT, F | Cleaner rating | Thermo-forms? Y/N | Price, \$/lb | T for stiffness, in | Next stock T, in | Stiffness vs GF-45 | Stiffness | Cold impact | V-0 |
| P-01 | ABS, general purpose | 1.04 | 320 | 1.2 |   | 190 | B | Y | 2.6 | 0.187 | 0.187 | 1 | Pass | Fail | Fail |
| P-02 | ABS, flame retardant | 1.18 | 330 | 0.9 | 0.118 | 180 | B | Y | 3.35 | 0.1851 | 0.187 | 1.0312 | Pass | Fail | Pass |
| P-03 | PC/ABS, flame retardant | 1.19 | 370 | 4.2 | 0.06 | 185 | B | Y | 4.1 | 0.1782 | 0.187 | 1.1562 | Pass | Pass | Pass |
| P-04 | Polycarbonate, flame retardant | 1.22 | 340 | 2.6 | 0.118 | 270 | D | Y | 5.25 | 0.1833 | 0.187 | 1.0625 | Pass | Pass | Pass |
| P-05 | PVC/acrylic alloy | 1.35 | 335 | 0.9 | 0.06 | 173 | A | Y | 4.4 | 0.1842 | 0.187 | 1.0469 | Pass | Fail | Pass |
| P-06 | HDPE | 0.95 | 150 | 1.6 |   | 115 | A | Y | 1.75 | 0.2407 | 0.25 | 1.12 | Pass | Fail | Fail |
| P-07 | TPO (reactor grade) | 0.93 | 180 | 3.5 |   | 120 | A | Y | 2.4 | 0.2265 | 0.236 | 1.1307 | Pass | Pass | Fail |
| P-08 | Acrylic, impact modified | 1.15 | 300 | 0.5 |   | 185 | C | Y |   | 0.1911 | 0.236 | 1.8844 | Pass | Fail | Fail |
| P-09 | Glass/polyester FRP panel, FR | 1.6 | 1000 | 9 | 0.125 | 350 | B | N | 5.2 | 0.1279 | 0.156 | 1.8143 | Pass | Pass | Pass |
| P-10 | UHMW-PE | 0.94 | 110 | 99 |   | 110 | A | Y |   | 0.2669 | 0.5 | 6.5709 | Pass | Pass | Fail |
| Green row = recommended. Grey row = BOM P3 placeholder. Blue = data from MDT-07 Rev 14 and the 2026-10-13 price sheet; black = calculated. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Only P-03 passes, so there is no ranked second. Two candidates miss on one point: P-04 flame-retardant polycarbonate (floor cleaner, rating D) and P-09 FRP panel (cannot be thermoformed). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PC/ABS at 0.156 in would give 67% of the GF-45 cover stiffness, so 0.187 is the thinnest stock sheet that works. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| UHMW-PE: Izod is "no break", entered as 99. MDT-07 gives its stock only as "0.250 to 1.0"; the sizes entered are representative. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Orders**

| First orders for the pilot build |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Order quantity is the larger of the supplier minimum and what four pilot vehicles need (net, no scrap). Dates assume POs go out on the plan date. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part | Material | Supplier | Quote no. | Lead, weeks | Minimum, lb | Price, \$/lb | lb per vehicle | Pilot need, lb | First buy, lb | First buy, \$ | Vehicles covered | Arrives if ordered on plan date | Days before parts-in-house date | Latest PO to arrive by parts-in-house date\* | Comment |
| 2614-110 | ASTM A572 Gr 50 + S5, 1/2 in plate | Vandermeer Steel Service | Q-88134 | 9 | 10000 | 0.91 | 143.502 | 574.006 | 10000 | 9100 | 69 | 2027-01-04 | 14 | 2026-11-16 | Longest lead and biggest minimum. One thickness per order. Chassis 2614-100 uses the same plate in 1/2 and 3/8, cap plate 2614-112 in 3/8. |
| 2614-220 | MDI/PTMEG polyether, 85A | Rollcast Wheel &amp; Tread | RW-5518 | 5 | none | 9.8 | 5.8428 | 23.3714 | 23.3714 | 229.04 | 4 | 2026-12-07 | 42 | 2026-12-14 | Cast on our hubs: eight 2614-210 hubs have to be at Rollcast first. |
| 2614-310 | C11000 H02, 1/4 x 1-1/2 | Keystone Conductor | KC-3390 | 2 | 100 | 7.2 | 6.9041 | 27.6165 | 100 | 720 | 14 | 2026-11-16 | 63 | 2027-01-04 | Add time for drilling and tin plate (no plating lead time quoted). \$ here excludes plating. |
| 2614-325 | C18200 TH04, 3/8 in | Hartwell Alloy Bronze | HAB-1127 | 3 | 100 | 16.5 | 2.889 | 11.556 | 100 | 1650 | 34 | 2026-11-23 | 56 | 2026-12-28 | Stock at mill. |
| 2614-345 | NEMA G-7, 1/4 in | Great Western Laminates | GWL-883 | 2 | none | 29 | 0.7371 | 2.9482 | 2.9482 | 85.498 | 4 | 2026-11-16 | 63 | 2027-01-04 | 1/4 in sheet in stock. Likely sold by the sheet, so expect to pay for more than the net weight. |
| 2614-510 | PC/ABS FR, 0.187 in, one color | Lakeland Sheet Extrusion | LSE-0722 | 6 | 2000 | 4.1 | 39.3639 | 157.456 | 2000 | 8200 | 50 | 2026-12-14 | 35 | 2026-12-07 | Minimum is per color and per thickness. Color has to be fixed before the PO. Forming time follows delivery. |
| Total |   |   |   |   |   |   |   |   |   | 19984.5 |   |   |   |   |   |
| \* Arrival only. Cutting, welding, forming, plating and paint all come after that and no durations were supplied, so treat the date as a hard stop and not as a plan. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pilot tin plating, 8 bars at \$2.80, adds \$22.40. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fallback for the leg plate: ASTM A514 Gr B, 1/2 in (Tri-Cities TC-4471): 6 weeks, 5,000 lb minimum. Passes if the PO calls for 20 ft-lb at -20F, longitudinal, by heat. Needs preheat and heat-input control. To arrive by 2027-01-04, the same date as the A572, it has to be ordered by 2026-11-23. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| All quotes run out on 2026-12-31. Copper prices use the metal value of 2026-10-12. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A514 fallback: |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| lb per vehicle |   |   | 143.502 |   |   |   |   |   |   |   |   |   |   |   |   |
| \$ per vehicle |   |   | 222.428 |   |   |   |   |   |   |   |   |   |   |   |   |
| Minimum buy, \$ |   |   | 7750 |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Checks and notes**

| Second checks and assumptions |   |   |   |   |
|---|---|---|---|---|
| Checks the plan did not ask for, to show how much room there is behind the passes. |   |   |   |   |
| Part | Check | Result | Limit | Reading |
| 2614-110 | Deflection including shear, 1/2 in plate, in | 0.0322 | 0.033 | Still inside. Chassis rotation at the weld is not included; Bryan to keep in mind for mast lean. |
| 2614-110 | Deflection with shear, plate 0.010 in under nominal, in | 0.0329 | 0.033 | At the rolling tolerance for 1/2 in plate it is right at the limit. |
| 2614-110 | Fatigue stress range, plate 0.010 in under nominal, ksi | 13.1152 | 14 | Inside. |
| 2614-310 | Drop with bar 2% thin, mV | 25.1943 | 26 | Inside. |
| 2614-310 | Drop with 6 mm bar (0.2362 in), mV | 26.1329 | 26 | Fails by a hair, so do not let 6 mm be substituted. |
| 2614-310 | Heat made in each bar at 400 A, W | 9.8762 | - | The plan sets a voltage drop and no temperature-rise limit. Measure bar temperature in the tray on the pilot; the 26 mV check assumes 70C. |
| 2614-345 | Factor at 400F on net section through two 0.31 in holes | 3.7563 | 4 | The sketch says ignore holes, and on that basis the board passes at 4.7. Through the holes it is about 3.8, just under 4.0. Diana to confirm the gross-section basis. Bonded mica would be 5.1 the same way (5 weeks, 50 lb minimum, \$14.87 more a vehicle before bushings). |
| 2614-510 | V-0 rating holds down to, in | 0.06 | - | Sheet thins at formed corners. PC/ABS keeps V-0 to 0.060 in, about a third of nominal. |
| Program | Copper bus bar price rise that would use up the cost margin | 0.5313 | - | Copper metal value is as of 2026-10-12. |
| Assumptions |   |   |   |   |
| • Selection rule: plan sec. 4. A material must meet every requirement; among passes, lowest cost after a \$3.00/lb credit wins. Ranking on cost + \$3.00 x weight gives the same order. |   |   |   |   |
| • Weights are net (blank, ring or developed sheet, holes ignored) and costs are net weight x price, per plan sec. 4. Scrap, minimum-order excess, paint, welding, forming and machining are left out. |   |   |   |   |
| • MDT-07 gives typical values for everything except yield and tensile. Where a requirement rests on a typical value (contact plate hardness, board strength at 400F, cover Izod) the callout asks for a minimum and the supplier certifies to it. |   |   |   |   |
| • Tin plate is included on the bus bar in copper as well. The plan does not say so outright, but the joints are wet and mate with tin-plated lugs. |   |   |   |   |
| • Callout limits added here that are not in the plan: tread 85 +/-3 Shore A, contact plate 70 HRB min as supplied (soak loss is about 2 points), board 10.6 ksi min at 400F (the plan's 2.64 ksi x 4.0), plate rolling direction along the 46 in length. Suppliers should confirm the first three at order. |   |   |   |   |
| • Black for the covers follows BOM P3. Nobody has confirmed it in writing. |   |   |   |   |
