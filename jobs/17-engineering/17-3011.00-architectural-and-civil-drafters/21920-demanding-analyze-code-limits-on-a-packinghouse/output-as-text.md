# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-147\_calculations.xlsx

[Open the file](output/26-147_calculations.xlsx) · Excel workbook, 39 KB

**Sheet: Summary**

| Job 26-147  Algoso Citrus cold storage: results |   |   |   |   |   |
|---|---|---|---|---|---|
| Every figure here is linked to the sheets that follow. Change an input on the Inputs sheet and the result moves. |   |   |   |   |   |
| Test | A as drawn | B as drawn | C as drawn | B revised | Limit and source |
| Can it be built? | NO | NO | NO | YES |   |
| Sum of area ratios | 2.1581 | 1.1709 | 2.0025 | 0.9945 | 1.00 maximum, CBC 508.4.2 with CN-5 values |
| Lot coverage | 0.3743 | 0.3743 | 0.3459 | 0.3467 | 35 percent, PD 2.2 |
| Into the pipeline setback, ft | 30 | 30 | 15 | 0 | 0 ft, title item 14(b) |
| North yard, ft | 28 | 28 | 28 | 30 | 60 ft for unlimited area (A); 30 ft for full frontage credit (B revised) |
| Openings to packinghouse, ft | 54 | 54 | 54 | 42 | 49.5 ft in a 198 ft fire wall, 50 ft in B as drawn; 40 ft connector in C |
| Footprint, sf | 90000 | 90000 | 75000 | 79200 |   |
| New roofed area, sf | 92808 | 92808 | 80208 | 80604 | 82,045 sf left on the lot, PD 2.2 |
| Cooler 3, sf | 51800 | 51800 | 36800 | 41000 |   |
| Pallet positions | 3984 | 3984 | 2830 | 3153 | 3,150 minimum, owner's program, sheet Contract |
| Scheme carried forward |   |   |   |   |   |
| Length, ft | 400 |   |   |   |   |
| Bays | 16 |   |   |   |   |
| Depth, ft | 198 |   |   |   |   |
| Existing building, sum of area ratios with Cooler 2 sprinklered | 0.9872 |   |   |   |   |
| Existing building today, sum of area ratios | 2.804 |   |   |   |   |
| Parking required, stalls | 97 |   |   |   |   |
| Cooler area above the contract minimum, sf | 50 |   |   |   |   |
| Short of 4,000 positions by | 847 |   |   |   |   |
| Above the FAA notice surface, ft | 11 |   |   |   |   |

**Sheet: Inputs**

| Inputs, each with its source |   |   |   |   |
|---|---|---|---|---|
| Yellow cells are typed values. Everything else in this workbook is a formula. The name in column A is the name used in the formulas. |   |   |   |   |
| Name | Item | Value | Unit | Source |
| Survey (local grid: x = Easting - 10000, y = Northing - 5000; feet) |   |   |   |   |
| Lot\_E | East lot line, x | 950 | ft | 24-118\_topo\_points\_2026-12-07.csv, pts 101, 102 |
| Lot\_N | North lot line, y (present line) | 466 | ft | 24-118\_topo\_points\_2026-12-07.csv, pts 102, 103; surveyor's report sec. 2; title report Sch. B item 11 |
| Lot\_N\_old | North lot line, y (1997 parcel map, superseded) | 498 | ft | Record sheet G-1; concept K-1 note 7; pts 104, 105 are the old monuments |
| X\_W | Existing building west face, x | 60 | ft | 24-118\_topo\_points\_2026-12-07.csv, pts 126, 131 |
| X\_PW | Packinghouse west face, x | 150 | ft | 24-118\_topo\_points\_2026-12-07.csv, pts 127, 130 |
| X\_PE | Packinghouse east face, x | 390 | ft | 24-118\_topo\_points\_2026-12-07.csv, pts 128, 129 |
| Y\_S | Existing building south face, y | 238 | ft | 24-118\_topo\_points\_2026-12-07.csv, pts 129 to 131 |
| Y\_N | Existing building north face, y | 438 | ft | 24-118\_topo\_points\_2026-12-07.csv, pts 126 to 128 |
| Can\_L | Existing canopy, length at drip line | 230 | ft | 24-118\_topo\_points\_2026-12-07.csv, pts 132, 133 |
| Can\_D | Existing canopy, depth at drip line | 30 | ft | 24-118\_topo\_points\_2026-12-07.csv, pts 133, 134 |
| Lane\_N | North edge of existing 20 ft south lane, y | 108 | ft | 24-118\_topo\_points\_2026-12-07.csv, pts 210 to 224 (even) |
| Pipe\_X | Crude line centerline, x | 860 | ft | 24-118\_topo\_points\_2026-12-07.csv, pts 252 to 259 |
| Well\_X | Well casing center, x | 712 | ft | 24-118\_topo\_points\_2026-12-07.csv, pt 249 |
| Well\_Y | Well casing center, y | 206 | ft | 24-118\_topo\_points\_2026-12-07.csv, pt 249 |
| Stalls | Parking stalls counted | 104 | ea | 24-118\_topo\_points\_2026-12-07.csv, pts 226, 228 |
| FF | Finished floor elevation | 381 | ft | 24-118\_topo\_points\_2026-12-07.csv, pts 126 to 131 (grade at building); record sheet G-1; concept K-1 note 4 |
| Rwy\_D | Nearest runway point to nearest corner of addition area | 3640 | ft | Surveyor's report sec. 6 |
| Rwy\_El | Runway elevation at that point | 372.1 | ft | Surveyor's report sec. 6 |
| Title |   |   |   |   |
| Strip\_half | Widened pipeline strip, half width | 25 | ft | Title report Sch. B item 14(a) |
| Strip\_set | No-build setback from edge of strip (building, foundation, eave, canopy) | 25 | ft | Title report Sch. B item 14(b) |
| PD-98-014 Exhibit B |   |   |   |   |
| PD\_Cov | Maximum lot coverage | 0.35 | ratio | PD 2.2; roofed area to drip line, PD 1.5; net lot area, PD 1.4 |
| PD\_Ht | Maximum height, finished floor to highest point | 40 | ft | PD 2.3 |
| PD\_Front | Front setback | 75 | ft | PD 2.1 |
| PD\_Side | Side and rear setback | 25 | ft | PD 2.1 |
| PD\_Court | Truck court depth | 130 | ft | PD 3.1 |
| PD\_Can | Minimum dock canopy projection | 6 | ft | PD 3.2 |
| PD\_Well | No-build and no-standing-trailer radius at well | 25 | ft | PD 4.2 |
| PD\_Pk1 | Parking: packing, production, office, mezzanine; sf per stall | 1000 | sf | PD 3.3 |
| PD\_Pk2 | Parking: storage and shipping; sf per stall | 3000 | sf | PD 3.3 |
| Owner's program, November 24, 2026 |   |   |   |   |
| A\_Rep | Repack | 16000 | sf | Sheet Rooms, row 5 |
| A\_Mez | Carton-forming mezzanine | 5000 | sf | Sheet Rooms, row 6 |
| A\_Dock | Shipping dock and staging | 14000 | sf | Sheet Rooms, row 7 |
| A\_Cart | Carton and materials storage | 5500 | sf | Sheet Rooms, row 8 |
| A\_Sup | Support | 2700 | sf | Sheet Rooms, row 9 |
| SF\_Pos | Cooler sf per pallet position, R1 selective 4-high | 13 | sf | Sheet Rack options, row 5; concept K-1 note 7 |
| Ht\_R1 | Highest point of building, R1 | 38.5 | ft | Sheet Rack options, row 5 (38'-6") |
| SF\_R2 | Cooler sf per position, R2 selective 5-high | 10.6 | sf | Sheet Rack options, row 6 |
| Ht\_R2 | Highest point of building, R2 | 45.5 | ft | Sheet Rack options, row 6 (45'-6") |
| Pos\_Min | Contract minimum positions | 3150 | ea | Sheet Contract, row 5 |
| Pos\_Tgt | Target positions | 4000 | ea | Sheet Contract, row 6 |
| Dr\_N | Dock doors | 18 | ea | Sheet Doors, row 7 |
| Dr\_OC | Dock door spacing | 13 | ft | Sheet Doors, row 7; concept K-1 note 8 |
| FL\_N | Forklift openings requested | 4 | ea | Sheet Doors, row 5 |
| FL\_W | Forklift opening width | 12 | ft | Sheet Doors, row 5 |
| FL\_H | Forklift opening height | 10 | ft | Sheet Doors, row 5 |
| FL\_Min | Forklift openings the owner can work with | 3 | ea | Sheet Doors, row 5 comment |
| CV\_W | Conveyor opening width | 6 | ft | Sheet Doors, row 6 |
| CV\_H | Conveyor opening height | 8 | ft | Sheet Doors, row 6 |
| Permit record and building system |   |   |   |   |
| A\_Pack | Packinghouse | 48000 | sf | Permit 98-2204; agrees with pts 127 to 130 |
| A\_C2 | Cooler 2 | 18000 | sf | Permit 07-1182; agrees with pts 126 to 131 |
| Bay | Bay | 25 | ft | Concept K-1 note 2: whole bays only; frame depth to the nearest foot |
| N\_Bays | Number of bays, revised scheme | 16 | ea | RESULT chosen on sheet Sizing |

… (14 more rows in the original file)

**Sheet: CN-5 tables**

| Values used from card CN-5 Rev. A (2025 CBC) |   |   |   |   |   |
|---|---|---|---|---|---|
| Typed from CN-5\_2025\_CBC\_number\_card.pdf |   |   |   |   |   |
| Table 506.2, Type II-B | NS, sf | S1, sf |   |   | Source |
| F-1 II-B | 15500 | 62000 |   |   | CN-5, Table 506.2 |
| S-1 II-B | 17500 | 70000 |   |   | CN-5, Table 506.2 |
| S-2 II-B | 26000 | 104000 |   |   | CN-5, Table 506.2 |
| F-1 II-A (fallback only) | 25000 | 100000 |   |   | CN-5, Table 506.2 |
| S-1 II-A (fallback only) | 26000 | 104000 |   |   | CN-5, Table 506.2 |
| Table 506.3.3, frontage factor If | 0 to &lt;20 ft | 20 to &lt;25 ft | 25 to &lt;30 ft | 30 ft or more | Source |
| Lower bound of yard, ft | 0 | 20 | 25 | 30 |   |
| 0 | 0 | 0 | 0 | 0 | CN-5, Table 506.3.3. No interpolation. Column A is the lower bound of the open share of perimeter. |
| 0.25 | 0 | 0.17 | 0.21 | 0.25 | CN-5, Table 506.3.3. No interpolation. Column A is the lower bound of the open share of perimeter. |
| 0.5 | 0 | 0.33 | 0.42 | 0.5 | CN-5, Table 506.3.3. No interpolation. Column A is the lower bound of the open share of perimeter. |
| 0.75 | 0 | 0.5 | 0.63 | 0.75 | CN-5, Table 506.3.3. No interpolation. Column A is the lower bound of the open share of perimeter. |
| Table 705.5: F-1 and S-1, fire separation 10 ft or more: 0 hours. 5 to under 10 ft: 1 hour. Under 5 ft: 2 hours. |   |   |   |   |   |
| Table 705.9: sprinklered building, 20 ft or more: no limit on unprotected openings. |   |   |   |   |   |

**Sheet: Site**

| Site limits from the survey, the title report and the PD |   |   |   |
|---|---|---|---|
| Item | Value | Unit | How |
| Net lot area | 442700 | sf | 950.00 x 466.00. Agrees with surveyor's report sec. 2 (442,700 sf) |
| Lot area the concept used | 473100 | sf | 950 x 498. Superseded by LLA 11-0062 |
| Coverage limit | 154945 | sf | PD 2.2 |
| Existing canopy | 6900 | sf | Counts: open roofed area is coverage (PD 1.5) and building area (CBC 202, building area) |
| Existing roofed area | 72900 | sf | Packinghouse + Cooler 2 + receiving canopy |
| Roofed area left for all new work | 82045 | sf |   |
| Existing north yard, today | 28 | ft | Face of wall to present lot line |
| Existing north yard, 1998 to 2011 | 60 | ft | Before LLA 11-0062 |
| Existing west yard | 60 | ft |   |
| Existing south yard to lot line | 238 | ft |   |
| Pipeline strip, west edge, x | 835 | ft | Title item 14(a) |
| Pipeline strip, east edge, x | 885 | ft | Title item 14(a) |
| East limit for any building, eave, canopy or footing, x | 810 | ft | Title item 14(b) |
| Ground available, packinghouse east face to that limit | 420 | ft |   |
| Whole bays that fit on the ground | 16 | ea | Width only. Area limits are on sheet Sizing |
| Southernmost dock wall, y | 238 | ft | PD 3.1: 130 ft clear from dock wall face to lane edge |
| Shift available at dock wall against existing south face | 0 | ft | Zero: the dock wall cannot move south at all |
| Northernmost wall for a 30 ft yard, y | 436 | ft | CN-5 Table 506.3.3, 30 ft column |
| Depth between those two lines | 198 | ft | This is the frame depth carried forward |

**Sheet: Existing**

| Existing building: what it is allowed today and after the work |   |   |   |   |   |
|---|---|---|---|---|---|
| Separated occupancies, CBC 508.4.2: sum of (actual area / allowable area) may not exceed 1.00. F-1 and S-1 need no rated separation from each other (Table 508.4). Not in folder. |   |   |   |   |   |
| Item | 1998, as approved | Today | With Scheme B revised, Cooler 2 not sprinklered | With Scheme B revised, Cooler 2 sprinklered | Note |
| Sprinklered throughout? (1 = yes) | 1 | 0 | 0 | 1 | Permit FP-07-0417 expired 03-02-2009; ITM report GF-26-2207: Cooler 2 "No piping. Not in inspection scope" |
| North yard, ft | 60 | 28 | 28 | 28 | 507.4 needs 60 ft on all sides. Reduced-yard rule 507.2.1 still needs 40 ft (not in folder) |
| Unlimited area, CBC 507.4? | Yes | No | No | No | Both tests must pass |
| F-1 area: packinghouse + receiving canopy | 48000 | 54900 | 54900 | 54900 | Canopy taken as part of packing (F-1), the harder case |
| S-1 area: Cooler 2, fruit in HDPE field bins | 0 | 18000 | 18000 | 18000 | Owner's program, sheet Packaging row 8 |
| Building area | 48000 | 72900 | 72900 | 72900 |   |
| Perimeter, ft | 880 | 1060 | 1060 | 1060 |   |
| Perimeter facing 20 ft or more of open space, ft | 880 | 1060 | 860 | 860 | The east wall is against the new fire wall in the last two columns |
| Share open | 1 | 1 | 0.8113 | 0.8113 |   |
| Smallest yard that counts, ft | 60 | 28 | 28 | 28 | CBC 506.3.2: smallest yard of 20 ft or more sets the factor (rule not in folder) |
| Frontage factor If | 0.75 | 0.63 | 0.63 | 0.63 | CN-5 Table 506.3.3 |
| Allowable area, F-1 | 73625 | 25265 | 25265 | 71765 | CN-5: Aa = At + (NS x If) |
| Allowable area, S-1 | 83125 | 28525 | 28525 | 81025 |   |
| Sum of ratios | 0.652 | 2.804 | 2.804 | 0.9872 | CBC 508.4.2. Limit 1.00 |
| Area check | OK, unlimited | FAIL | FAIL | OK |   |
| Nonseparated check: total / F-1 allowable | 0.652 | 2.8854 | 2.8854 | 1.0158 | CBC 508.3: over 1.00 in the last column, so the code data table must use 508.4 ratios |
| Largest S-1 addition with no fire wall, sf |   |   |   | 1041.13 | What Graciela would get if there is to be no wall |

**Sheet: Schemes**

| Schemes A, B and C as drawn, and Scheme B revised |   |   |   |   |   |
|---|---|---|---|---|---|
| A and C are tested as one building with the existing: A has no wall, and C's connector has none. Best case for both: Cooler 2 is assumed sprinklered. |   |   |   |   |   |
| Item | A as drawn | B as drawn | C as drawn | B revised | Note |
| West face of new work, x, ft | 390 | 390 | 450 | 390 | Concept DXF, layer A-ADDN; K-2 to K-4 |
| Bays | 18 | 18 | 15 | 16 | K-2 to K-4 |
| Length, ft | 450 | 450 | 375 | 400 |   |
| Depth, ft | 200 | 200 | 200 | 198 | K-2 to K-4 |
| Footprint, sf | 90000 | 90000 | 75000 | 79200 |   |
| Connector, sf | 0 | 0 | 2400 | 0 | K-4 |
| New dock canopy projection, ft | 12 | 12 | 12 | 6 | K-2 to K-4: 12 ft. PD 3.2 minimum: 6 ft |
| New dock canopy, sf | 2808 | 2808 | 2808 | 1404 | Counts as roofed area (PD 1.5) and as building area (CBC 202) |
| New roofed area, sf | 92808 | 92808 | 80208 | 80604 |   |
| East face, x, ft | 840 | 840 | 825 | 790 |   |
| Into the pipeline no-build setback, ft | 30 | 30 | 15 | 0 | Title item 14(b) |
| Lot coverage | 0.3743 | 0.3743 | 0.3459 | 0.3467 | PD 2.2 |
| One building with the existing? (1 = yes) | 1 | 0 | 1 | 0 | No fire wall to CBC 706 in A or C. A 40 ft forklift connector is not a pedestrian walkway under CBC 3104 (30 ft maximum width; not in folder) |
| North yard to the present lot line, ft | 28 | 28 | 28 | 30 | 507.4 in Scheme A needs 60 |
| Perimeter of the building tested, ft | 1960 | 1300 | 2250 | 1196 |   |
| Share facing 20 ft or more of open space | 1 | 0.8462 | 1 | 0.8344 | West side on the fire wall has no frontage |
| Frontage factor If | 0.63 | 0.63 | 0.63 | 0.75 | CN-5 Table 506.3.3 |
| F-1 area in the building tested, sf | 70900 | 16000 | 70900 | 16000 | Mezzanine is not building area, CBC 505.2 (not in folder) |
| S-1 area in the building tested, sf | 94808 | 76808 | 82208 | 64604 | Fruit in plastic crates, cartons, dock. S-1, not S-2 |
| Allowable area, F-1, sf | 71765 | 71765 | 71765 | 73625 | CN-5 |
| Allowable area, S-1, sf | 81025 | 81025 | 81025 | 83125 | CN-5 |
| Sum of ratios (limit 1.00) | 2.1581 | 1.1709 | 2.0025 | 0.9945 | CBC 508.4.2 |
| Largest area allowed at this use mix, all new work, sf |   | 78960.5 |   | 81060.5 | Repack held at program size |
| Cooler 3, sf | 51800 | 51800 | 36800 | 41000 | Cooler 3 takes what is left |
| Pallet positions | 3984 | 3984 | 2830 | 3153 |   |
| Openings to packinghouse, aggregate width, ft | 54 | 54 | 54 | 42 |   |
| Width available, ft |   | 50 | 40 | 49.5 | B: 25 percent of fire wall length. C: connector width |
| Checks |   |   |   |   |   |
| Unlimited area, CBC 507.4 (A only) | FAIL: 28 ft | n/a | n/a | n/a |   |
| Allowable area | FAIL | FAIL | FAIL | OK |   |
| Coverage | FAIL | FAIL | OK | OK |   |
| Pipeline setback | FAIL: 30 ft | FAIL: 30 ft | FAIL: 15 ft | OK |   |
| Openings fit | n/a | FAIL | FAIL | OK |   |
| Contract minimum | OK | OK | FAIL: 2830 | OK |   |
| Can it be built as drawn? | NO | NO | NO | YES |   |
| Scheme C if the gap were kept but the building were made legal |   |   |   |   |   |
| Whole bays between 60 ft gap and the pipeline limit |   |   | 14 |   |   |
| Cooler 3 at 198 ft depth, sf |   |   | 31100 |   |   |
| Pallet positions |   |   | 2392 |   | Below the contract minimum with or without the connector |

**Sheet: Sizing**

| Why 16 bays by 198 ft: every other size fails |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| South wall fixed at y = 238 by the 130 ft truck court. 18 doors with a 6 ft canopy. S-1 = footprint - Repack + canopy. |   |   |   |   |   |   |   |   |   |   |   |
| Bays | Depth, ft | North yard, ft | If | Share open | Sum of ratios | Coverage | East face x, ft | Cooler 3, sf | Positions | Result | First failure |
| 16 | 195 | 33 | 0.75 | 0.8361 | 0.9801 | 0.344 | 790 | 39800 | 3061 | FAIL | Contract minimum |
| 16 | 196 | 32 | 0.75 | 0.8356 | 0.9849 | 0.3449 | 790 | 40200 | 3092 | FAIL | Contract minimum |
| 16 | 197 | 31 | 0.75 | 0.835 | 0.9897 | 0.3458 | 790 | 40600 | 3123 | FAIL | Contract minimum |
| 16 | 198 | 30 | 0.75 | 0.8344 | 0.9945 | 0.3467 | 790 | 41000 | 3153 | OK | none |
| 16 | 199 | 29 | 0.63 | 0.8339 | 1.0252 | 0.3476 | 790 | 41400 | 3184 | FAIL | Allowable area (CBC 508.4.2) |
| 16 | 200 | 28 | 0.63 | 0.8333 | 1.0302 | 0.3486 | 790 | 41800 | 3215 | FAIL | Allowable area (CBC 508.4.2) |
| 14 | 198 | 30 | 0.75 | 0.8193 | 0.8754 | 0.3244 | 740 | 31100 | 2392 | FAIL | Contract minimum |
| 15 | 198 | 30 | 0.75 | 0.8272 | 0.935 | 0.3356 | 765 | 36050 | 2773 | FAIL | Contract minimum |
| 17 | 198 | 30 | 0.75 | 0.8411 | 1.0541 | 0.3579 | 815 | 45950 | 3534 | FAIL | Allowable area (CBC 508.4.2) |
| 18 | 198 | 30 | 0.75 | 0.8472 | 1.1136 | 0.3691 | 840 | 50900 | 3915 | FAIL | Allowable area (CBC 508.4.2) |
| 15 | 200 | 28 | 0.63 | 0.8261 | 0.9684 | 0.3373 | 765 | 36800 | 2830 | FAIL | Contract minimum |
| 17 | 200 | 28 | 0.63 | 0.84 | 1.0919 | 0.3598 | 815 | 46800 | 3600 | FAIL | Allowable area (CBC 508.4.2) |
| 18 | 200 | 28 | 0.63 | 0.8462 | 1.1536 | 0.3711 | 840 | 51800 | 3984 | FAIL | Allowable area (CBC 508.4.2) |
| Slack in the size carried forward |   |   |   |   |   |   |   |   |   |   |   |
| Roofed area that could still be added before the allowable-area ratio reaches 1.00, sf |   |   |   |   |   |   |   | 456.484 |   |   |   |
| Roofed area that could still be added before coverage reaches 35 percent, sf |   |   |   |   |   |   |   | 1441 |   |   |   |
| Cooler area above the contract minimum, sf |   |   |   |   |   |   |   | 50 |   |   |   |
| Positions above the contract minimum |   |   |   |   |   |   |   | 3 |   |   |   |
| Largest canopy projection the area ratio allows, ft |   |   |   |   |   |   |   | 7.9508 |   |   |   |
| Ratio if Support (2,700 sf) is called F-1 instead of S-1 |   |   |   |   |   |   |   | 0.9987 |   |   |   |
| Ratio at 16 bays x 200 ft if open canopy were not counted as building area |   |   |   |   |   |   |   | 1.0128 | Still over 1.00, so 198 ft does not depend on the canopy |   |   |
| Ratio at 16 bays x 198 ft with the concept's 12 ft canopy |   |   |   |   |   |   |   | 1.0114 | Over 1.00, so the canopy has to shrink too |   |   |
| Ground left between the east wall and the pipeline limit, ft |   |   |   |   |   |   |   | 20 |   |   |   |

**Sheet: 4000 positions**

| Can the site hold 4,000 positions? |   |   |   |
|---|---|---|---|
| Item | R1, 4-high | R2, 5-high | Note |
| Cooler sf per position | 13 | 10.6 | Owner's program, sheet Rack options |
| Cooler needed for 4,000, sf | 52000 | 42400 |   |
| Footprint needed with the other rooms, sf | 90200 | 80600 |   |
| Coverage with a 6 ft canopy | 0.3716 | 0.3499 | PD 2.2 limit 35 percent |
| Coverage check | FAIL | OK |   |
| Highest point, ft | 38.5 | 45.5 |   |
| Height check, PD 2.3 | OK | FAIL | 45'-6" against 40'-0". No exception for racking |
| Positions in the cooler carried forward | 3153 | 3867 | R2 falls short of 4,000 even if the height were allowed |
| Short of 4,000 by | 847 | 133 |   |
| The only reserve on this lot: Type II-A frame, 16 bays x 200 ft (30 ft yard not needed) |   |   |   |
| Frontage factor at 28 ft | 0.63 |   | CN-5 |
| Ratio | 0.6815 |   | CN-5, Table 506.2, Type II-A |
| Coverage | 0.3486 |   |   |
| Positions | 3215 |   | Needs 1-hour rated structure (CBC Table 601, not in folder). Not our standard frame |

**Sheet: Other checks**

| Parking, height, FAA, well, fire wall openings, mezzanine, fire access, fire flow |   |   |   |   |
|---|---|---|---|---|
| Item | Value | Unit | Result | Source or note |
| Parking, PD 3.3 |   |   |   |   |
| Packinghouse, all at 1 per 1,000 | 48 | stalls |   | Degreening and carton rooms inside it are taken at the higher rate |
| Cooler 2 at 1 per 3,000 | 6 | stalls |   |   |
| Repack and mezzanine at 1 per 1,000 | 21 | stalls |   |   |
| Dock, cartons, support, Cooler 3 at 1 per 3,000 | 21.0667 | stalls |   | Canopies generate none |
| Stalls required | 97 | stalls | OK | 104 counted by the surveyor |
| Height |   |   |   |   |
| Highest point above finished floor | 38.5 | ft | OK | PD 2.3 |
| Left for roof equipment and its screen | 1.5 | ft |   | PD 2.3 counts equipment screens; PD 5.4 requires them |
| Top of a 30 in. fire-wall parapet above the new roof | 41 | ft | FAIL | Not allowed. Step the wall at the lower roof instead, CBC 706.6.1 |
| Elevation of highest point | 419.5 | ft |   | NAVD 88 |
| FAA notice surface at the nearest corner | 408.5 | ft |   | 14 CFR 77.9(b)(1), 100:1 |
| Building above the notice surface | 11 | ft | FILE 7460-1 | Notice, not a prohibition |
| Well, PD 4.2 |   |   |   |   |
| Dock wall to center of well | 32 | ft | OK |   |
| 6 ft canopy edge to center of well | 26 | ft | OK |   |
| 12 ft canopy edge to center of well (concept) | 20 | ft | FAIL | Where it passes the well |
| West of the well: last door centerline, x | 682.75 | ft |   | No standing trailer inside 25 ft |
| East of the well: first door centerline, x | 741.25 | ft |   |   |
| Repack east partition, x | 470.808 | ft |   | Doors start east of Repack |
| Doors that fit west of the well | 16 | doors |   |   |
| Doors that fit east of the well | 4 | doors |   |   |
| Doors that fit in two banks | 20 | doors | OK | 18 needed. Plan shows 15 + 3 |
| Openings in the fire wall, CBC 706.8 |   |   |   |   |
| Width with four forklift doors and the conveyor | 54 | ft | FAIL |   |
| Width with three forklift doors and the conveyor | 42 | ft | OK |   |
| Limit, 25 percent of 198 ft | 49.5 | ft |   |   |
| Largest opening | 120 | sf | OK |   |
| Mezzanine, CBC 505.2 |   |   |   |   |
| Share of Repack | 0.3125 | ratio | OK | One third maximum. If open to Repack it is neither a story nor building area |
| Fire access, CFC D105 (building over 30 ft) |   |   |   |   |
| Ground needed beside the building | 41 | ft |   |   |
| Ground on the north side | 30 | ft | FAIL | Cannot be the aerial side |
| Dock wall to the existing south lane | 130 | ft | FAIL | Too far away, and trailers stand between |
| Ground on the east side, wall to lot line | 160 | ft | OK | Title item 14(c) allows fire lanes in the strip and setback |
| East road, west edge, x | 805 | ft |   |   |
| East road, east edge, x | 831 | ft | OK, off strip |   |
| Fire flow, CFC Appendix B (values not in folder) |   |   |   |   |
| Floor area on the site, sf | 158504 | sf |   | A fire wall with openings does not split the fire-flow area (CFC B104.2) |
| Flow with both buildings sprinklered throughout | 2000 | gpm | OK | 2,860 gpm available at 20 psi |
| Flow if Cooler 2 stays unsprinklered | 8000 | gpm | FAIL | No sprinkler credit |
| Site Plan Review, PD 1.2 |   |   |   |   |
| Increase in roofed area | 1.1057 | ratio | SPR needed | Administrative, Director level |
| Breaks needed in the south wall panels (length / 100 ft, less one) | 3 | ea |   | PD 2.5 |
| Occupant load (factors from CBC Table 1004.5; not in folder) |   |   |   |   |
| New: Repack and mezzanine at 100 gross | 210 | persons |   |   |
| New: storage, dock, support at 500 gross | 127 | persons |   |   |
| New building total | 337 | persons |   |   |
| Existing: packinghouse at 100, Cooler 2 and canopy at 500 | 530 | persons |   | Over 500: three exits minimum (CBC 1006.3) |

## 26-147\_layout\_report.pdf

[Open the file](output/26-147_layout_report.pdf) · PDF, 74 KB

```
--- page 1 of 8 ---
Poso Creek Builders, Inc.  Job 26-147, Algoso Citrus. Not for construction.
Page 1 of 8
Algoso Citrus Packers cold storage addition: which layout
Job 26-147. 4150 Caliche Road, Bakersfield. Review of concept package Rev. 2 (12-04-2026)
To
Diane Montgomery, Director of Design
For issue
Thursday, December 17, 2026
First reader
Ingrid McCoy, architect of record
Prepared by
________________________
Calculations
26-147_calculations.xlsx
Status
For architect's review before it goes to the
owner
1. Answer
None of the three schemes can be built as drawn. Carry forward Scheme B, cut to 16 bays: 400 ft by 198 ft, with
Cooler 3 holding 3,153 pallets. It meets the Ridgeline minimum of 3,150 by three positions. It cannot hold 4,000; it is 847
short. It needs one 3-hour fire wall, on the line between the existing building and the new one.
The existing building no longer meets the terms of its own approval. Its 1998 unlimited-area approval depended on 60
ft yards and sprinklers throughout. The north yard has been 28 ft since 2011, and Cooler 2 has had no sprinklers since it was
built in 2007. By today's numbers it is 2.80 times the allowable area. Cooler 2 must be sprinklered before the new building
opens. Section 6 has the details.
Scheme
Build as
drawn?
Reason that governs
It also fails on
A
Attached, no fire
wall
No
Unlimited area is lost. CBC 507.4 needs 60 ft yards
on all sides (K-2 relies on it). The north yard is 28 ft:
wall at N 5438, lot line at N 5466 (survey pts 126 to
128, 102, 103; title item 11). Without it, A is one
building at 2.16 times the allowable area.
Pipeline setback by 30 ft (title item 14b).
Coverage 37.4% against 35% (PD 2.2).
Cooler 2 not sprinklered (GF-26-2207).
B
Attached, fire
wall
No
Too large for its type and use. New building area is
92,808 sf; 78,960 sf is the most allowed (CN-5 Tables
506.2 and 506.3.3; CBC 508.4†). Fruit in plastic
crates is S-1, not the S-2 shown.
Pipeline setback by 30 ft. Coverage 37.4%.
Wall rated 2 hours; 3 needed (CBC 706.4†).
Openings total 54 ft; 50 ft allowed (CBC
706.8†).
C
Detached,
connector
No
The connector makes it one building. It has no fire
wall, and a 40 ft forklift link is not a pedestrian
walkway (CBC 3104†, 30 ft maximum). Old and new
together are 2.00 times the allowable area.
2,830 positions; 3,150 needed. Pipeline
setback by 15 ft. Connector 40 ft; the
openings need 54. Made legal, C holds
2,392.
† Rule taken from outside the job folder. All such rules are listed in section 8. The area ratios for A and C assume Cooler 2 has been sprinklered;
today they would be worse.
Scheme carried forward: Scheme B revised
Item
Value
Item
Value
Overall size
400'-0" x 198'-0"
Cooler 3
41,000 sf at 34 F
Bays
16 at 25'-0"
Pallet positions, 4-high
selective
3,153
Footprint
79,200 sf
Highest point
38'-6"; PD limit 40'-0"
New dock canopy
6 ft x 234 ft in two banks, 1,404 sf
Dock doors
18 at 13 ft on center
New roofed area
80,604 sf; 82,045 sf available
Lot coverage
34.7%; limit 35%
Area ratio, new building
0.995; limit 1.00
Openings to packinghouse
Three 12 ft forklift, one 6 ft
conveyor
Other rooms, as
program
Repack 16,000; dock 14,000; cartons
5,500; support 2,700 sf
Mezzanine
5,000 sf over Repack, as
program

--- page 2 of 8 ---
Poso Creek Builders, Inc.  Job 26-147, Algoso Citrus. Not for construction.
Page 2 of 8
2. What Graciela asked for and what she gets
Request
Answer
The number
No wall in the way
No
One 3-hour wall between old and new. With no wall the existing building leaves room for
about 1,040 sf of addition. There are no rated or masonry walls inside the new work, so
owner's rule 2 is met.
3,150 positions
Yes
3,153. The cooler is only 50 sf over the minimum. This rests on the planning factor of 13.0 sf
per position (program, Rack options, R1), not on a rack layout. Valley Rack should lay it out
before she relies on it.
4,000 positions
No
Short by 847. At 4-high it needs a 90,200 sf footprint, which is 37.2% coverage; PD 2.2
allows 35%. Five-high racks need 45'-6" (program, R2); PD 2.3 allows 40'-0" with no
exception for racking, and they would still give only 3,867. A PD amendment takes five to
seven months to reach a hearing (PD 1.3). She has ruled out drive-in and push-back racks.
Four forklift doors
Three
Four plus the conveyor is 54 ft of opening. The limit is 25% of a 198 ft wall, 49.5 ft (CBC
706.8†). Three plus the conveyor is 42 ft. Her program calls three workable.
18 dock doors
Yes
Two banks, 15 and 3, at 13 ft on center. No trailer may stand within 25 ft of the old well (PD
4.2), so the banks sit either side of it.
Loading by October
15
Not
confirmed
The folder gives no review times for Site Plan Review, the permit or CalGEM, so I cannot
show that the date holds. Section 7 lists the fixed dates. The off-site leases for 2,280
positions end September 30 and cannot be extended (program, Contract), which leaves 15
days without those positions even if the job is on time.
Parking stays; no
land encumbered
Yes
97 stalls required, 104 exist (PD 3.3). The scheme needs no covenant, easement or
conveyance.
3. Why it is this size and no other
The depth is fixed at both ends and there is no slack in it. The south wall cannot move south, because the 130 ft truck court
already ends at the retained lane. The north wall stops at 30 ft from the lot line, because that yard earns the full frontage
factor.
Limit
What it sets
Source
Truck court, 130 ft clear to the retained lane
South wall at N 5238, in line with the existing south
wall
PD 3.1; survey pts 210 to 224
30 ft north yard gives If = 0.75; 28 or 29 ft
gives 0.63
North wall at N 5436. Depth 198 ft. At 200 ft the
16-bay area ratio is 1.030, and at 199 ft it is 1.025;
both fail
CN-5 Table 506.3.3; survey
pts 102, 103
Allowable area at that yard
81,060 sf maximum; 80,604 used
CN-5 Table 506.2; CBC
508.4†
No building, footing, eave or canopy within
50 ft of the crude line
East limit E 10810. 420 ft available; 16 bays use
400, 17 would need 425
Title item 14(a), (b); pts 252 to
259
Coverage, 35% of 442,700 sf = 154,945 sf
82,045 sf left for new roof; 80,604 used
PD 1.4, 1.5, 2.2; survey sec. 2
3,150 positions at 13.0 sf
40,950 sf of cooler; 41,000 provided. A depth of 197
ft gives 3,123 and fails
Program, Contract and Rack
options
Whole bays only
15 bays give 2,773 positions. 17 bays fail on area,
coverage and pipeline
Concept K-1 note 2
What this means for the drawings. Dimensions are to the outside face of panel. There is no tolerance north to south. Hold
eaves and gutters inside the wall line: the area ratio has room for only 456 sf more roof of any kind. Joshua's 12 ft canopy
would put the ratio at 1.011, so the canopy drops to the 6 ft that PD 3.2 requires.
Reserve, if the rack layout falls short. A Type II-A frame (1-hour structure, CBC Table 601†) would allow 16 bays by 200 ft
and 3,215 positions at 34.9% coverage. It is not our standard frame and I have not priced it.

--- page 3 of 8 ---
CANAL DISTRICT LAND. 32 FT DEEDED 2011 (DOC. 211104418). NO YARD RIGHTS
1997 parcel line (superseded)
ARROYO SECO CANAL
12 IN. CRUDE LINE, E 10860
AERIAL ROAD 26 FT
NORTH LANE EXTENDED, 20 FT
EXIST. NORTH LANE, 20 FT
EXIST. SOUTH LANE, 20 FT, RETAINED (PD 3.1)
EXISTING PARKING, 104 STALLS. NO CHANGE
25 FT LANDSCAPE STRIP, RETAINED
CALICHE ROAD (90 FT R/W)
DRIVE
DRIVE
DRIVE
EXISTING PACKINGHOUSE
48,000 SF. F-1, II-B
27 FT HIGH. F.F. 381.00
COOLER 2
18,000 SF, S-1
NO SPRINKLERS
ADD THEM
OPEN CANOPY 30 x 230, 6,900 SF. COUNTS
LOUVERS
SCHEME B REVISED
400'-0" x 198'-0"   79,200 SF
16 BAYS AT 25 FT. II-B, F-1 / S-1
38'-6" HIGH. COOLER 3: 3,153 POSITIONS
3-HOUR FIRE WALL
8 IN. MAIN AND FH-3: RELOCATE
FH-1
FH-2
15 DOORS
3 DOORS
WELL RIG ROUTE, 20 FT CLEAR
P&A WELL
25 FT CLEAR
E 10712, N 5206
WEST LOT LINE 466.00'
EAST LOT LINE 466.00'
SOUTH LOT LINE 950.00'. NORTH LOT LINE 950.00' AT N 5466.00
28'-0"
30'-0"
16 BAYS AT 25'-0" = 400'-0"
198'-0"
130'-0"
20'-0"
50'
25'
25'
15'
160'-0" TO LOT LINE
60'-0"
238'-0"
32'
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
13
14
15
N 5238.00
E 10390.00
E 10790.00
E 10790.00
N 5436.00
E 10390.00
Controlling dimension
Source
1
New north yard 30'-0". Full frontage
factor
CN-5 506.3.3; pts 102, 103
2
Existing north yard 28'-0"; 60 ft in 1998.
Unlimited area lost
Pts 126-128; title 11
3
Length 400'-0", 16 whole bays
K-1 note 2; section 3
4
Depth 198'-0". No tolerance
Items 1 and 5
5
Truck court 130'-0" to lane edge
PD 3.1; pts 210-224
6
20'-0" from east wall to no-build line
Title 14(b)
7
Strip 50 ft, plus 25 ft no-build each side.
Lanes allowed
Title 14(a)-(c)
8
Well: wall 32 ft, canopy 26 ft, trailers
over 25 ft
PD 4.2; pt 249
9
Aerial road 26 ft wide, 15 ft off east wall
CFC D105†; BFD 4
10
North lane 20 ft, extended around east
end
BFD 3
11
Fire main and FH-3 at E 10428 moved
before framing
BFD 2; pts 238-246
12
18 doors at 13 ft; canopy 6 ft deep
Program; PD 3.2
13
Rig route 20 ft, well to street
PD 4.3
14
3-hour fire wall. Openings 42 ft; 49.5 ft
allowed
CBC 706†
15
32 ft strip is not yard or open space
Title 11, 12
Grid: survey 24-118, feet, point file 12-07-2026. Walls are to outside face of
panel.
Interior partitions and rooms are not shown. Trailers are 8.5 ft wide, drawn to
show the well clearance.
† From outside the job folder. See section 8.
N
0
40
80
160
FEET. 1" = 80' when printed at 11 x 17
SITE CONSTRAINTS PLAN: SCHEME B REVISED
Poso Creek Builders, Inc.  Job 26-147, Algoso Citrus Packers, 4150 Caliche Road, Bakersfield.  For architect's review. Not for construction.
Page 3 of 8

--- page 4 of 8 ---
Poso Creek Builders, Inc.  Job 26-147, Algoso Citrus. Not for construction.
Page 4 of 8
4. Code data table for sheet G-001
For transfer to G-001 after the architect's review. It describes both buildings as they will be when this project is complete. The existing column is
true only once Cooler 2 is sprinklered.
Item
Existing building
New building
Reference
Project
Algoso Citrus Packers, Inc., 4150 Caliche Road, Bakersfield, CA 93307. APN 173-280-41.
Parcel 2 of Parcel Map 10244 as modified by LLA 11-0062. Net lot area 442,700 sf (10.163
acres)
Title report Sch. A; survey
sec. 2
Codes
2025 California Building Standards Code (CBC, CFC, CEBC). PD-98-014 as amended by
Res. 19-077
PD 7.1
Description
Packinghouse (1998), Cooler 2 (2007), open
receiving canopy (2015)
Cold storage and shipping addition. Separate
building by fire wall
CBC 503.1, 706.1
Occupancy
F-1 packing, with accessory offices. S-1
Cooler 2 (fruit in plastic bins)
F-1 Repack and mezzanine. S-1 Cooler 3,
dock, carton storage, support
CBC 306.2, 311.2
Mixed occupancy
Separated. No rated separation required
between F-1 and S-1
Same
CBC 508.4, Table 508.4
Construction type
II-B (permitted as II-N)
II-B
CBC Table 601; permit
98-2204
Sprinklers
NFPA 13 throughout, including new system
in Cooler 2
NFPA 13 throughout
CBC 903.3.1.1
Stories and height
1 story, 27'-0"
1 story and mezzanine, 38'-6"
75 ft, 3 stories: CBC
504.3, 504.4. 40 ft: PD 2.3
Building area, F-1
Packinghouse 48,000 + canopy 6,900 =
54,900 sf
Repack 16,000 sf
CBC 202, building area
Building area, S-1
Cooler 2 18,000 sf
Cooler 3 41,000 + dock 14,000 + cartons
5,500 + support 2,700 + canopy 1,404 =
64,604 sf
CBC 202, building area
Building area,
total
72,900 sf
80,604 sf
Mezzanine
None
5,000 sf, 31.3% of Repack (33.3%
maximum). Not in building area
CBC 505.2, 505.2.1
Open space
N 28 ft; W 60 ft; S 238 ft to lot line, plus
street; E none (fire wall)
N 30 ft; E 160 ft; S 238 ft to lot line, plus
street; W none (fire wall)
CBC 506.3
Frontage factor
860 of 1,060 ft = 81.1%; 28 ft; If = 0.63
998 of 1,196 ft = 83.4%; 30 ft; If = 0.75
CBC Table 506.3.3
Allowable area, F-1
62,000 + 15,500 x 0.63 = 71,765 sf
62,000 + 15,500 x 0.75 = 73,625 sf
CBC Table 506.2
Allowable area, S-1
70,000 + 17,500 x 0.63 = 81,025 sf
70,000 + 17,500 x 0.75 = 83,125 sf
CBC Table 506.2
Sum of area ratios
54,900/71,765 + 18,000/81,025 = 0.987.
Complies
16,000/73,625 + 64,604/83,125 = 0.995.
Complies
CBC 508.4.2: 1.00
maximum
Unlimited area
Not used. 1998 approval under 1995 CBC
505.2 is superseded
Not used
CBC 507.4: 60 ft yards not
available
Fire wall
3-hour, between the two buildings, structurally independent. Ends 30 in. above the existing
(lower) roof; new building wall above it 1-hour to 15 ft above that roof, or to the new roof if
lower
CBC Table 706.4, 706.2,
706.6.1
Fire wall openings
Three 12'-0" x 10'-0" and one 6'-0" x 8'-0": 42 ft total; 49.5 ft allowed (25% of 198 ft). Largest
120 sf; 156 sf allowed. 3-hour protectives
CBC 706.8, Table
716.1(2)
Exterior walls
0 hours. Least fire separation 28 ft (N)
0 hours. Least fire separation 30 ft (N)
CBC Table 705.5
Exterior openings
No limit
No limit
CBC Table 705.9, 20 ft or
more
Occupant load
530. Three exits minimum. East wall exits not
counted
337 (Repack 160, mezzanine 50, other 127).
Two exits minimum, more for travel distance
CBC Table 1004.5, 1006.3
Exit travel distance
250 ft
250 ft. The 400 ft allowance is not used
CBC 1017.2
High-piled storage
Cooler 2: stack height to be stated by owner
Cooler 3: racks 4-high, Group A plastic
crates on wood pallets. Permit required
CFC 105, ch. 32; BFD
item 7
Fire flow
2,000 gpm required for the site; 2,860 gpm available at 20 psi (test 10-06-2026)
CFC App. B; BFD item 2
Aerial fire access
Not required, under 30 ft
East side, 26 ft wide, 15 ft from wall, full 198
ft
CFC D105; BFD item 4
Lot coverage
(72,900 + 80,604) / 442,700 = 34.7%; 35% maximum
PD 2.2
Setbacks, new
work
Front 232 ft to canopy (75); east side 160 ft (25); rear 30 ft (25)
PD 2.1
Parking
97 stalls required: 48 packinghouse, 6 Cooler 2, 21 Repack and mezzanine, 21.07 storage
and shipping. 104 provided
PD 3.3

--- page 5 of 8 ---
Poso Creek Builders, Inc.  Job 26-147, Algoso Citrus. Not for construction.
Page 5 of 8
5. Every change to the concept
Concept Rev. 2
Change to
Source
North line
498 ft deep lot, 473,100 sf
466 ft, 442,700 sf. The north 32 ft was deeded to the
canal district in 2011, with no yard or open-space rights
kept
Survey sec. 2; title items 11,
12; PD 1.4
Code edition
2022 CBC
2025 CBC
PD 7.1; CN-5; BFD item 1
Basis of area
Unlimited (A); existing "as
1998"
506 and 508.4 ratios for both buildings
CBC 507.4; CN-5
Occupancy
S-2 for cooler, dock,
cartons, Cooler 2
S-1. 74% of Cooler 3 pallets are HDPE/PP crates and
Cooler 2 holds HDPE bins; S-2 covers fruit in nonplastic
containers only. Cartons in storage are S-1
Program, Packaging; CBC
311†
Length
18 bays, 450 ft
16 bays, 400 ft
Section 3
Depth
200 ft, flush with existing
north wall
198 ft. North wall steps in 2 ft
CN-5 Table 506.3.3
Cooler 3
51,800 sf, 3,984 positions
41,000 sf, 3,153 positions
Program; K-1 note 7
Fire wall
2 hours, on the existing wall
line
3 hours for F-1 and S-1. New independent wall; the
existing wall is unrated metal panel and cannot serve
CBC 706.2, 706.4†; G-1
Top of fire wall
Not shown
Step at the existing roof. A 30 in. parapet over the new
roof would reach 41'-0" and break the 40 ft limit
CBC 706.6.1†; PD 2.3
Openings
Four at 12 ft + one at 6 ft
Three at 12 ft + one at 6 ft
CBC 706.8†; program,
Doors
Dock canopy
12 ft x 234 ft, not counted
6 ft x 234 ft, counted in coverage and building area. The
existing 6,900 sf canopy is counted too
PD 1.5, 2.2, 3.2; CBC 202†
Mezzanine
Added to building area
Not building area, if it stays open to Repack. Still counts
for parking and fire flow
CBC 505.2†; PD 3.3
Crude line
20 ft strip (1961 deed)
50 ft strip plus 25 ft no-build each side
Title item 14 (2019)
Well
E 10768, N 5141 (county
map)
E 10712, N 5206, as found: 56 ft west and 65 ft north
Survey pt 249; PD 4.1
Dock doors
One bank of 18
15 + 3, clear of the well. A 20 ft rig route runs from the
well to Caliche Road
PD 4.2, 4.3; program, Doors
Travel distance
400 ft
250 ft. 400 ft needs 24 ft clear throughout, and Support
is 10 ft
CBC 1017.2†; program,
Rooms
Fire lanes
Not shown
Extend the 20 ft north lane around the east end. Aerial
road on the east side. North has 30 ft where 41 is
needed; south has trailers and a lane 130 ft off
BFD items 3 to 5; CFC
D105†; title 14(c)
Fire main, FH-3
Not shown
The 8 in. main and FH-3 (E 10428) are under the
footprint. Relocate, in service before framing
BFD item 2; survey pts 238
to 246
Parking
100 needed
97 needed, 104 exist. No new stalls
PD 3.3
South elevation
Not shown
At least three panel breaks in 400 ft
PD 2.5
Roof equipment
Not shown
1'-6" at most above the high point, screen included
PD 2.3, 5.4
Room boxes
Dock drawn 50 ft x 370 ft =
18,500 sf
Hold 14,000 sf. At the drawn depth and full length the
dock would take the cooler below 3,150
DXF layer A-ROOM;
program, Rooms
Existing building
"No change"
Section 6
Not changed: Type II-B frame, 25 ft bays, 38'-6" height, finished floor 381.00, 0-hour exterior walls, south wall line, mezzanine and program room
sizes.

--- page 6 of 8 ---
Poso Creek Builders, Inc.  Job 26-147, Algoso Citrus. Not for construction.
Page 6 of 8
6. What has to happen to the existing building
In 1998 the packinghouse was approved as unlimited area because it was fully sprinklered and had 60 ft yards (G-1; permit
98-2204). Both conditions have gone:
Sprinklers. Cooler 2 was added in 2007 with sprinklers deferred. The permit (FP-07-0417) expired on March 2, 2009 with
comments unanswered, and the building permit was finaled anyway. The August 2026 inspection says of Cooler 2: "No
piping. Not in inspection scope." The PASS tag does not cover it (GF-26-2207, note 4).
Yard. The 2011 deed moved the north line to 28 ft from the wall. Even the reduced-yard rule needs 40 ft (CBC 507.2.1†).
The district will not grant yard rights (title item 12), so the yard cannot be recovered.
Today the building has 2.80 times the area its type allows. Sprinklering Cooler 2 brings it to 0.987 and it then complies
without the 1998 approval. A fire wall around Cooler 2 in place of sprinklers does not work: 18,000 sf of S-1 is over the
12,000 sf at which sprinklers are required (CBC 903.2.9†).
Work
When
Source
1
Sprinkler Cooler 2, 18,000 sf, under a new permit, with Cooler 2 shown
as S-1. Must be finaled before the new building is occupied. It also cuts
the site fire flow from 8,000 to 2,000 gpm; 2,860 is available.
June 15 to Sept. 30,
2027, when it is empty.
Miss it and the next
window is June 2028
FP-07-0417; program,
Operations 4; CFC App.
B†
2
Build the 3-hour wall against, and independent of, the east wall. The
new footings must clear the existing ones.
Outside: once item 4 is
settled. Inside: June 1
to Oct. 20
CBC 706.2†; Operations 3
3
Cut four openings in the existing east wall and fit 3-hour fire doors,
including a listed closure for the conveyor.
June 1 to Oct. 20, 2027
Program, Doors; CBC
716†
4
Replace the exits lost on the east side. The survey found four man
doors or knockouts there, and the new building covers all four. Cooler 2
already covers the west wall, and the survey shows only one man door on
the north. At 530 occupants the building needs three exits. South wall
doors were not surveyed. A fire wall door can be a horizontal exit for at
most half of them.
Exit plan with first
submittal. The wall may
not block the east
doors until new exits
are in use
Survey pts 150 to 155;
CBC 1006.3, 1026†
5
Order the 5-year internal pipe assessment. It was due November 2026.
BFD wants the inspection report with the first submittal and will see both
this and Cooler 2.
Now
GF-26-2207 checklist;
BFD item 9
6
Check the 1998 and 2015 sprinkler designs (0.20 gpm/sf) against what
is stored: plastic bins under the receiving canopy, and cartons in the
north-east bay, where stacks were found too high.
With first submittal
GF-26-2207 systems
table, note 3; program,
Packaging
7
Leave the machinery room louvers alone. At 28 ft the north wall needs
no rating and its openings have no limit, so no shutter or damper is
required. None is permitted either.
No work
CN-5 Tables 705.5, 705.9;
BFD item 10
8
Replace the G-1 code data. The unlimited-area note must not be carried
to G-001.
First submittal
Section 4

--- page 7 of 8 ---
Poso Creek Builders, Inc.  Job 26-147, Algoso Citrus. Not for construction.
Page 7 of 8
7. Dates and open items
Fixed order. FAA notice at least 45 days before the permit application or construction, whichever is first (14 CFR 77.7†).
Filed December 21, it would allow a permit application on February 4, 2027. Site Plan Review comes before the permit
application (PD 1.2); roofed area rises 111%, and the review is administrative. The well leak test and CalGEM determination
come before grading (PD 4.4). The fire main comes before framing (BFD item 2).
Open item
Who settles it
Needed by
1
Agree S-1, the 508.4 ratios, the 3-hour wall and its step, and the existing
building's status. If Support is called F-1 the ratio is 0.999, still under
1.00; if the dock is, the scheme fails.
Ingrid McCoy
Before Friday, Dec.
18
2
Rack layout showing at least 3,150 positions in 41,000 sf, with flue
spaces and any in-rack sprinklers. Three positions of slack is not a
margin.
Valley Rack (VR-8841), with
the sprinkler designer
Before the contract
count is confirmed to
Ridgeline
3
Accept three forklift doors, 3,153 positions and no 4,000. Cover the
15-day storage gap. State bin stack heights in Cooler 2 and under the
canopy.
Graciela Cook
Board, Dec. 18
4
Sprinkler design for plastic crates on racks. Cooler 3 at 34 F and the dock
at 38 F are too cold for wet pipe (40 F minimum, NFPA 13†). Riser and
FDC location. Pressure is 64 static, 51 residual.
Sprinkler designer; Keith
Okafor, BFD
First submittal
5
Accept the east side for aerial access, and the new hydrant positions.
Keith Okafor, BFD
First submittal
6
Leak test; whether the 1958 plug must be redone. No gas test has been
made. Re-abandonment could move the truck court schedule.
CalGEM, on Algoso's
application
Before grading
7
File Form 7460-1. The roof is at elevation 419.5; the notice surface is
408.5, so it is 11.0 ft over. Cranes need notice too. This is a notice, not a
prohibition.
Poso Creek files; FAA
determines
45 days before permit
application
8
Site Plan Review. Adding a condenser platform also needs a noise study.
Planning Director;
refrigeration engineer sizes
the load
Before permit
application
9
Fire wall structure, frame at the wall, and footings. Doors at 13 ft do not
fall evenly in 25 ft bays, so some frame columns will need headers or a
shifted door.
Structural engineer
Before footprint is
frozen
10
Dock height. Paving at the dock is about 379.2, only 1.8 ft below the floor.
A 4 ft dock† means cutting about 2 ft near a well plate that is 1.4 ft down.
Civil engineer, with CalGEM
Site Plan Review
11
Stake and certify N 5466.00 and the lane edge N 5108.00. The 30 ft and
130 ft dimensions have no tolerance.
Park Land Surveying
Before foundations
12
CalARP update for added ammonia. 10-day notice to the pipeline
company before paving in its strip or setback.
Kern County Environmental
Health; Poso Creek
Before charging;
before paving

--- page 8 of 8 ---
Poso Creek Builders, Inc.  Job 26-147, Algoso Citrus. Not for construction.
Page 8 of 8
8. What I relied on that is not in the folder
CN-5 gives numbers and says that definitions and exceptions are in the code. The rules below come from knowledge of the
published codes, not from a copy in the folder. Ingrid should check each one against the 2025 edition before she
stamps. The right-hand column says what depends on it.
Rule used
Section
What depends on it
Building area includes roofed areas without walls
CBC 202, building area
Canopies count. If they did not, 200 ft depth
would still fail (1.013) and 198 ft would still be
the answer
Fresh fruit in nonplastic containers is S-2. Fruit in plastic,
and cartons in storage, are S-1
CBC 311.2, 311.3
The size of the new building; Scheme B as
drawn
F-1 and S-1 need no rated separation; the sum of area
ratios may not exceed 1.00
CBC 508.4, Table 508.4
Both buildings comply only this way. Under
508.3 (all F-1) the existing building is at
1.016 and the new one is over
The smallest yard of 20 ft or more sets the frontage factor
for the building
CBC 506.3.2
The 30 ft north yard and the 198 ft depth
Unlimited-area yards may be reduced, but not below 40 ft
CBC 507.2.1
The existing building cannot get its 1998
basis back
A mezzanine up to one third of its room is not a story or
building area
CBC 505.2
One-story area values apply
Fire wall: 3 hours for F-1 and S-1. The 2-hour allowance for
Type II and V is for the Group A, B and E row
CBC Table 706.4, note a
Wall rating
Fire wall: independent structure; stepped roofs; openings
25% of length and 156 sf each; 3-hour protectives
CBC 706.2, 706.6.1, 706.8,
Table 716.1(2)
Three forklift doors, not four; no parapet
above the new roof
A pedestrian walkway between buildings is 30 ft wide at
most
CBC 3104
Scheme C is one building
S-1 over 12,000 sf needs sprinklers
CBC 903.2.9
Cooler 2 cannot be left dry behind a wall
Occupant load factors 100 and 500; exits by load; 250 ft
travel; horizontal exits
CBC Table 1004.5, 1006.3,
1017.2, 1026
Exit lines in section 4; item 4 in section 6
1-hour frame in Type II-A
CBC Table 601
The reserve in section 3
Fire flow for Type II-B over 138,300 sf is 8,000 gpm; 25% of
that when sprinklered throughout. A fire wall with openings
does not split the area
CFC App. B, B104.2, Tables
B105.1(2), B105.2
2,000 gpm required. Local amendments
could change it
Aerial road for buildings over 30 ft: 26 ft wide, near edge 15
to 30 ft from the wall, along one full side
CFC D105
East side road
Wet pipe only where it stays at 40 F or warmer
NFPA 13
Dry or preaction in Cooler 3 and the dock
FAA notice: 100 to 1 slope for a runway over 3,200 ft; 45
days
14 CFR 77.7, 77.9
Form 7460-1
Trailer 8.5 ft wide; dock 4 ft high
Trade practice
Door positions at the well; dock grading
Judgment calls. The receiving canopy is taken as F-1, the harder case. All of the packinghouse is taken at the packing rate
for parking. Support is taken as S-1. Where the concept, the 1998 sheet and the 2026 survey disagree, the survey governs.
Where the 1961 deed and the 2019 amendment disagree, the amendment governs.
```
