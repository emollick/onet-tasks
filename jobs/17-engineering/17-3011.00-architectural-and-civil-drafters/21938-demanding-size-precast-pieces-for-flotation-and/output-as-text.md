# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-0417\_Memo\_Precast\_Calculations.docx

[Open the file](output/26-0417_Memo_Precast_Calculations.docx) · Word document, 42 KB

**MEMO: Precast calculations, Job 26-0417, Shantee Creek Lift Station Replacement**

**To:** Larry Peters, P.E., Engineering Manager **From:** Drafting, senior desk **Date:** June 12, 2026 **Work order:** ENG-26-1183

**Rev A cannot be issued as drawn.** S-1 and S-2 fail permanent flotation, one S-1 joint is too close to two openings, slab V-3 is over the cracking limit when it is stripped, and the anchors on W-1, W-2, V-1, V-2 and V-3 are too small. The revision below passes every check, with one condition on the contractor: **the wellpoints must run past day three**, until S-1 is partly backfilled. Concrete goes from 1,134.6 to 1,175.5 cf (42.02 to 43.54 cy), and nine pieces stay nine. The workbook has the full calculations.

##### 1. What changes on the sheets

| **Item**                    | **Rev A**                | **Revised**                                        | **Why**                                                                                                                                                                                                         |
|-----------------------------|--------------------------|----------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| S-1 barrels W-1 / W-2 / W-3 | 8 / 8 / 4 ft             | **4 / 8 / 8 ft**                                   | Rev A joint at 16'-0" is 7 in. from P2 and P3; the spec wants 12 in. Order 8 / 4 / 8 clears the openings, but W-1 would weigh 40,100 lb and the crane allows 39,155 lb. P1 moves to W-2; P2 and P3 move to W-3. |
| S-1 base lip                | 6 in.                    | **9 in.**                                          | Permanent flotation safety factor (FS) is 1.07 and must be 1.20. The lip alone gives 1.19. With W-4 it gives **1.21**.                                                                                          |
| W-4 thickness               | 10 in.                   | **12 in.**                                         | As above. Top of S-1 rises 2 in., from EL 578.43 to 578.60 (4 in. allowed).                                                                                                                                     |
| S-2 base lip                | 6 in.                    | **12 in., all four sides**                         | Permanent FS 1.01, now **1.21**. Base stays 10 in. and V-3 stays 8 in.                                                                                                                                          |
| V-3 anchors                 | 13'-0" x 7'-0", centered | **9'-0" x 7'-0", 2-3/4" west**                     | Rev A sling angle is 52 degrees (60 minimum) and stripping stress is 359 psi against 274 psi. Now 61.6 degrees and 124 psi. Needs the equalizing beam.                                                          |
| W-1, W-2, W-3 anchors       | 4 HL-8                   | **3 HL-10 at 0, 120, 240 deg**                     | Rev A safety factor is 1.8 on W-1 and 2.7 on W-2; OSHA needs 4. Three legs share the load without the beam.                                                                                                     |
| V-1 anchors                 | 4 HL-8                   | **4 HL-16, with beam**                             | Rev A safety factor is 1.4. HL-16 reaches 4 only with the beam. Locations stay; the one beside P11 is at the 6 in. minimum.                                                                                     |
| V-2 anchors                 | 4 HL-8                   | **4 HL-10**                                        | Rev A safety factor is 3.6. Locations stay.                                                                                                                                                                     |
| W-4 and M-2 anchors         | Centered on slab         | **W-4: 5'-0" x 5'-0", 3" south. M-2: 1-1/4" west** | Moved to the center of gravity so the slabs hang level. Still 4 HL-4 each.                                                                                                                                      |

M-1 does not change, and S-3 passes at 1.46 with the smallest sizes we form. **This is the least concrete that passes.** I ran all 27 S-1 and all 729 S-2 form combinations. A 12 in. S-1 lip saves 0.6 cf on S-1, but the 12 in. gap between lips then holds the S-2 north lip to 9 in., and the job needs 35.4 cf more.

##### 2. Results after the revision

| **Check**                                   | **Limit** | **Result**         | **Check**                       | **Limit**    | **Result**             |
|---------------------------------------------|-----------|--------------------|---------------------------------|--------------|------------------------|
| Permanent FS, S-1 / S-2 / S-3               | 1.20      | 1.21 / 1.21 / 1.46 | Lowest anchor safety factor     | 4.0          | 4.36 (M-1), 4.41 (V-1) |
| Construction FS, S-1 backfilled to EL 562.0 | 1.10      | 1.11               | V-3 stress at stripping         | 274 psi      | 124 psi                |
| Construction FS, S-2 / S-3, no backfill     | 1.10      | 1.25 / 2.06        | Heaviest pick, V-1 with rigging | 85% of chart | 83.8%                  |
| S-1 to S-2, clear between lips              | 12 in.    | 12 in.             | Heaviest truck, V-1             | 80,000 lb    | 74,500 lb              |

##### 3. For your decision or review before release

1\. **Weights.** Our yard log shows pieces heavier than calculated: 3.5 percent for W-1, 1.8 for risers, 2.2 for box sections and 0.6 for flat slabs. I used these for anchors, crane and trucks. Nominal weight goes on the sheets and is used for flotation. W-2 and W-3 look legal on one truck at nominal weight (79,820 lb) but are not at expected weight (80,690 lb).

2\. **Lifting rules I assumed.** A four-leg bridle without the beam is counted on two legs. "Hang level" means anchors centered within 1 in. of the center of gravity. EDS-07 states neither. If you allow three or four legs without the beam, some anchors could be smaller. No concrete dimension would change.

3\. **Groundwater.** I used EL 573.20 (04/15/2026). I left out the 03/27/2026 reading, EL 575.17, because the well cap was off and storm water was in the casing. Backfill under water is counted at 71.6 pcf.

4\. **Engineer of Record.** Halvorsen Tate must check reinforcing for the new lips and the 12 in. W-4, and should know that the top of S-1 rises 2 in. The dewatering limit in Section 6 also goes to them in writing before the first piece ships (spec 1.03 C).

##### 4. Final piece table

| **Piece** | **Dimensions**                                                       | **Volume (cf)** | **Volume (cy)** | **Nominal wt. (lb)** | **Expected wt. (lb)** | **CG, east / north (ft)** | **Anchors (E-W x N-S spacing)**                    | **Rigging**                 |
|-----------|----------------------------------------------------------------------|-----------------|-----------------|----------------------|-----------------------|---------------------------|----------------------------------------------------|-----------------------------|
| **W-1**   | Base 11'-0" dia. x 12", 9" lip. Barrel 8'-0" ID, 9" wall, 4'-0" high | 177.5           | 6.57            | 26,620               | **27,560**            | 0.00 / 0.00               | 3 HL-10, wall centerline, bearings 0, 120, 240     | Three-leg, 69 deg           |
| **W-2**   | Riser 8'-0" ID, 9" wall, 8'-0" high                                  | 162.9           | 6.03            | 24,440               | **24,870**            | 0.01 / -0.05              | 3 HL-10, same as W-1                               | Three-leg, 69 deg           |
| **W-3**   | Riser 8'-0" ID, 9" wall, 8'-0" high                                  | 163.8           | 6.07            | 24,580               | **25,020**            | 0.00 / 0.02               | 3 HL-10, same as W-1                               | Three-leg, 69 deg           |
| **W-4**   | Slab 9'-6" dia. x 12"                                                | 56.9            | 2.11            | 8,870                | **8,930**             | 0.00 / -0.25              | 4 HL-4, 5'-0" x 5'-0", group 3" south of center    | Four-leg, 73 deg            |
| **V-1**   | Base 17'-4" x 11'-4" x 10", 12" lip all sides. Walls 8", 4'-0" high  | 285.0           | 10.56           | 42,760               | **43,700**            | 0.01 / 0.00               | 4 HL-16, long walls, 8'-0" x 8'-8"                 | Four-leg **+ beam**, 61 deg |
| **V-2**   | Riser 15'-4" x 9'-4", 8" wall, 3'-3" high                            | 101.0           | 3.74            | 15,150               | **15,480**            | 0.01 / 0.00               | 4 HL-10, long walls, 8'-0" x 8'-8"                 | Four-leg, 61 deg            |
| **V-3**   | Slab 15'-4" x 9'-4" x 8"                                             | 79.4            | 2.94            | 12,380               | **12,450**            | -0.23 / 0.00              | 4 HL-4, 9'-0" x 7'-0", group 2‑3/4" west of center | Four-leg **+ beam**, 62 deg |
| **M-1**   | Base 8'-4" x 7'-4" x 8", 6" lip all sides. Walls 8", 5'-0" high      | 122.2           | 4.53            | 18,330               | **18,730**            | 0.00 / 0.00               | 4 HL-10, long walls, 5'-0" x 5'-8"                 | Four-leg, 72 deg            |
| **M-2**   | Slab 7'-4" x 6'-4" x 8"                                              | 26.8            | 0.99            | 4,200                | **4,230**             | -0.11 / 0.00              | 4 HL-4, 5'-6" x 4'-6", group 1‑1/4" west of center | Four-leg, 73 deg            |
| **Total** |                                                                      | 1,175.5         | 43.54           | 177,330              | 180,970               |                           |                                                    |                             |

Nominal weight goes on the sheets. Expected weight is for picks and trucks. Angles are slings from horizontal, with 12'-0" legs. "Beam" is the four-point equalizing beam, above the bridle. Call it out on the V-1 and V-3 sheets, for the plant as well as the site. Store and ship V-3 on dunnage under its two anchor lines.

##### 5. Load list, in set order

| **Load** | **Set day** | **Pieces** | **Load weight (lb)** | **Gross vehicle weight (lb)** | **Height on deck** | **Width** | **Permit**   |
|----------|-------------|------------|----------------------|-------------------------------|--------------------|-----------|--------------|
| 1        | 1           | W-1        | 27,560               | 58,360                        | 5'-0"              | 11'-0"    | Width permit |
| 2        | 1           | W-2        | 24,870               | 55,670                        | 8'-0"              | 9'-6"     | Width permit |
| 3        | 1           | W-3        | 25,020               | 55,820                        | 8'-0"              | 9'-6"     | Width permit |
| 4        | 2           | V-1        | 43,700               | 74,500                        | 4'-10"             | 11'-4"    | Width permit |
| 5        | 2           | V-2, V-3   | 27,930               | 58,730                        | 3'-3"              | 9'-4"     | Width permit |
| 6        | 3           | M-1, M-2   | 22,960               | 53,760                        | 5'-8"              | 7'-4"     | None         |
| 7        | Later       | W-4        | 8,930                | 39,730                        | 1'-0"              | 9'-6"     | Width permit |

All loads ride on 48 ft flatbeds. Permit loads travel in daylight only. Slabs ride beside the risers, not on them, so each piece comes off in set order. Load 7 ships about two weeks after the barrels.

##### 6. For Ama Burton, Kessler & Roe: before the first piece ships

1\. **Do not shut off the wellpoints at the end of day three.** With no backfill and the top slab off, S-1 has a flotation safety factor of 1.01. The spec requires 1.10, and no base we can form would reach it. **Keep the wellpoints running until backfill is at EL 562.0 or higher all the way round S-1.** That is 4'-5" above the top of the base lip (EL 557.60). This is based on groundwater no higher than EL 573.20. If monitoring well MW-1 reads less than 4.92 ft from the top of casing, keep pumping and call us. The S-1 top slab can then stay off as you planned. S-2 and S-3 are safe with no backfill once they are complete. Please confirm this in writing.

2\. **Use your equalizing beam on V-1 and V-3.** Have it on site when the crane mobilizes. Do not lift either piece without it. Neither the V-1 anchors nor slab V-3 is designed for a bare bridle.

3\. **V-1 is the critical pick.** With the hook block, bridle, stowed swing-away and beam it is 47,770 lb, which is 83.8 percent of chart at 45 ft. Your limit is 85 percent. Place the truck so that V-1 is never more than 45 ft from the center pin. All other picks are at or under 62 percent.

4\. **Lift W-1, W-2 and W-3 on three legs, with the fourth tied back.** The highest leg tension on the job is 12,550 lb, on V-1, before any impact allowance. Check your slings for it. You need ring clutches of three sizes: RC-4 (four), RC-10 (four) and RC-16 (four).

5\. **The bases are larger than on the first sheets.** S-1 is 11'-0" in diameter and S-2 is 17'-4" x 11'-4". Undersides stay at EL 556.60 (S-1), 567.25 (S-2) and 569.66 (S-3). The gap between the S-1 and S-2 bases is exactly 12 in., the spec minimum, so lay both out with care. The top of S-1 is now EL 578.60, which is 2 in. higher.

6\. **Question for you: how will S-2 be supported?** Its stone bed is at EL 566.75, 10'-8" above the bottom of the S-1 stone bed, and only 12 in. away in plan. Your order sets S-2 before any backfill goes in. Please send us your plan. If you backfill S-1 to EL 566.75 before you set S-2, that also meets item 1.

7\. **Seven trucks, in the order of Section 5.** W-2 and W-3 must ride separately because of weight.

## 26-0417\_Precast\_Calculations.xlsx

[Open the file](output/26-0417_Precast_Calculations.xlsx) · Excel workbook, 230 KB

**Sheet: Summary**

| Job 26-0417 Shantee Creek Lift Station: precast calculations |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Work order ENG-26-1183. Results are live formulas. Change blue cells on the Inputs, Anchors and Trucks sheets. |   |   |   |   |   |   |   |
| Check | Limit | Rev A | Governing item | Rev A check | Revised | Revised check | Comment |
| S-1 flotation, permanent | FS 1.20 at DFE 577.80 | 1.0724 | S-1 | FAIL | 1.2083 | PASS | 9 in. lip and 12 in. flat slab |
| S-2 flotation, permanent | FS 1.20 | 1.0066 | S-2 | FAIL | 1.2131 | PASS | 12 in. lip on all four sides |
| S-3 flotation, permanent | FS 1.20 | 1.4646 | S-3 | PASS | 1.4646 | PASS | No change |
| S-1 construction, wellpoints off with no backfill, W-4 off | FS 1.10 at EL 573.20 | 0.9996 | S-1 | FAIL | 1.0094 | FAIL | Not permitted. Needs the dewatering hold in the next row |
| S-1 construction, wellpoints held until backfill reaches hold elevation | FS 1.10 at EL 573.20 | 1.0661 | S-1 | FAIL | 1.111 | PASS | Hold to EL 562.0. Calculated need, revised: EL 561.52 |
| S-2 construction, no backfill | FS 1.10 | 1.2176 | S-2 | PASS | 1.2481 | PASS |   |
| S-3 construction, no backfill | FS 1.10 | 2.0577 | S-3 | PASS | 2.0577 | PASS |   |
| Joint to opening, least concrete (in) | 12 in. | 7 | P2 | FAIL | 13 | PASS | S-1 stack becomes 4 / 8 / 8 from the bottom |
| Clear between S-1 and S-2 lips (in) | 12 in. | 21 | S-1 / S-2 | PASS | 12 | PASS | At the limit: no room for a layout error |
| Top of S-1 raised (in) | 0 to 4 in. | 0 | S-1 | PASS | 2 | PASS | EL 578.60 |
| Anchor safety factor, least | 4.0 | 1.3993 | V-1 | FAIL | 4.3639 | PASS | Strip from form governs |
| Sling angle, least (deg) | 60 deg | 52.0335 | V-3 | FAIL | 60.5648 | PASS |   |
| Anchor group center to CG, most (in) | 1.0 in. (assumed) | 2.84 | W-4 | FAIL | 0.63 | PASS | Slab anchor groups shifted to the CG |
| Anchor edge distance, all pieces | HL data sheet |   |   | PASS |   | PASS | V-1 anchor at P11 is at the 6 in. minimum |
| V-3 stress at strip (psi) | 274 psi | 358.774 | V-3 | FAIL | 123.53 | PASS | Slab stays 8 in. Anchors move in. Beam required |
| Crane, highest share of chart | 85 percent | 0.8426 | W-1 | PASS | 0.8381 | PASS | Revised: V-1 governs |
| Truck loads | 80,000 lb GVW, deck, 12 ft wide, height | 6 | number of loads | PASS | 7 | PASS | W-4 is the last load in both |
| Total concrete (cf) | Least that passes | 1134.57 |   |   | 1175.55 | PASS | Adds 41.0 cf (1.52 cy) |
| Assumptions to confirm |   |   |   |   |   |   |   |
| 1. Expected weight = nominal weight x mean scale ratio for the form family. It is used for anchors, V-3 stress, crane and trucks. Set the last criterion on Inputs to 2 to test the heaviest ratio. |   |   |   |   |   |   |   |
| 2. A four-leg bridle without the beam is counted on two diagonal legs. EDS-07 does not state a rule. |   |   |   |   |   |   |   |
| 3. "Level" is taken as anchor group center within 1 in. of the CG. EDS-07 gives no number. |   |   |   |   |   |   |   |
| 4. The 03/27/2026 reading at MW-1 (EL 575.17) is not used. The cap was off and surface water was in the casing. |   |   |   |   |   |   |   |
| 5. Backfill under water counts at 134 - 62.4 = 71.6 pcf. |   |   |   |   |   |   |   |
| 6. Reinforcing is not checked. The Engineer of Record checks it for the new lips and the 12 in. W-4 slab (spec 1.02 A). |   |   |   |   |   |   |   |
| Sheets |   |   |   |   |   |   |   |
| Inputs | Criteria and all dimensions, Rev A and revised side by side |   |   |   |   |   |   |
| Openings | Opening volumes, piece assignment, joint clearance |   |   |   |   |   |   |
| Pieces | Volume, weight, CG |   |   |   |   |   |   |
| Flotation | Permanent and construction stages |   |   |   |   |   |   |
| Anchors, AnchorGeo | Anchor capacity, angle, level, edge distance |   |   |   |   |   |   |
| V3\_Stress | Handling stress in V-3 |   |   |   |   |   |   |
| Crane | Site picks and plant crane |   |   |   |   |   |   |
| Trucks | Load list and combinations tried |   |   |   |   |   |   |
| Options\_S1, Options\_S2 | Every form option and the least-concrete choice |   |   |   |   |   |   |
| Water, ScaleLog | Source data with excluded readings marked |   |   |   |   |   |   |
| PieceTable | Final table for the sheets |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs: criteria, dimensions, cast-in items |   |   |   |   |
|---|---|---|---|---|
| Blue on cream = input. Orange = changed from Rev A. Both designs run from this sheet. |   |   |   |   |
| 1. Criteria |   |   |   |   |
| Item | Unit | Value |   | Source |
| Concrete unit weight | pcf | 150 |   | EDS-07 1.1; spec 1.04 D (maximum for flotation) |
| Water unit weight | pcf | 62.4 |   | Standard value |
| Backfill, saturated | pcf | 134 |   | GT-2588 Section 5, granular structural backfill |
| Backfill, moist | pcf | 128 |   | GT-2588 Section 5. Used only above the water level |
| Backfill, submerged (saturated less water) | pcf | 71.6 |   | Buoyancy acts on the structure volume only, so soil under water counts at its submerged weight |
| Flotation FS, permanent |   | 1.2 |   | Spec 1.04 A |
| Flotation FS, construction |   | 1.1 |   | Spec 1.04 B |
| Design flood elevation | ft | 577.8 |   | Sheet PS-0, from C-3 |
| Construction groundwater | ft | 573.2 |   | Highest reliable MW-1 reading. See Water |
| Finished grade | ft | 575.5 |   | Sheet PS-0 |
| S-1 backfill level before wellpoints stop | ft | 562 |   | Set here. Required level is calculated on Flotation |
| Load factor, strip |   | 1.3 |   | EDS-07 2 |
| Load factor, yard |   | 1.2 |   | EDS-07 2 |
| Load factor, set at site |   | 1.2 |   | EDS-07 2 |
| Concrete strength, strip | psi | 3000 |   | EDS-07 2 |
| Concrete strength, yard | psi | 4000 |   | EDS-07 2 |
| Concrete strength, set at site | psi | 5000 |   | EDS-07 2 |
| Anchor safety factor |   | 4 |   | OSHA 29 CFR 1926.704(c), through EDS-07 4.1 |
| Sling leg length | ft | 12 |   | EDS-07 3.1; A. Burton 06/03/2026 |
| Minimum sling angle | deg | 60 |   | EDS-07 3.2; HL note 2 |
| Level tolerance: anchor group center to CG | in | 1 |   | Assumed. EDS-07 4.2 says "shall hang level" and gives no number |
| Cracking limit coefficient, x sqrt(f'c) |   | 5 |   | PCI Design Handbook: 7.5 / 1.5 |
| Concrete from joint to opening edge | in | 12 |   | Spec 2.02 C |
| Clear between base lips | in | 12 |   | Spec 2.02 D |
| Top of structure may rise by | in | 4 |   | Spec 2.02 B. It may not be lowered |
| Maximum load width | ft | 12 |   | Trailer data |
| Gross vehicle weight limit | lb | 80000 |   | Trailer data |
| Crane limit, share of chart |   | 0.85 |   | LP-1 rule 1 |
| Scale factor basis: 1 = family mean, 2 = family maximum |   | 1 |   | Switch to 2 to test every lifting, crane and truck check on the heaviest ratio in the log |
| 2. Dimensions |   |   |   |   |
| Item | Unit | Rev A | Revised | Source or form option |
| S-1 wet well |   |   |   |   |
| Inside diameter | in | 96 | 96 | Fixed by Engineer |
| Wall | in | 9 | 9 | Fixed by Engineer |
| Inside floor elevation | ft | 557.6 | 557.6 | Fixed by Engineer |
| Barrel height, W-1 (cast with base) | ft | 8 | 4 | 4, 6 or 8 ft; no more than two of each |
| Barrel height, W-2 | ft | 8 | 8 | 4, 6 or 8 ft |
| Barrel height, W-3 | ft | 4 | 8 | 4, 6 or 8 ft |
| Base lip, all round | in | 6 | 9 | 6, 9 or 12 in. |
| Base slab | in | 12 | 12 | 12, 14 or 16 in., goes down |
| Flat slab W-4 | in | 10 | 12 | 10, 12 or 14 in., goes up |
| S-2 valve vault |   |   |   |   |
| Inside length, E-W | ft | 14 | 14 | Fixed by Engineer |
| Inside width, N-S | ft | 8 | 8 | Fixed by Engineer |
| Wall | in | 8 | 8 | Fixed by Engineer |
| Inside floor elevation | ft | 568.08 | 568.08 | Fixed by Engineer |
| Wall height, V-1 | ft | 4 | 4 | 3, 4 or 5 ft |
| Wall height, V-2 | ft | 3.25 | 3.25 | Makes up the rest of 7'-3" |
| Base lip, north | in | 6 | 12 | 6, 9 or 12 in., each side on its own |
| Base lip, south | in | 6 | 12 |   |
| Base lip, east | in | 6 | 12 |   |
| Base lip, west | in | 6 | 12 |   |
| Base slab | in | 10 | 10 | 10, 12 or 14 in., goes down |
| Flat slab V-3 | in | 8 | 8 | 8, 10 or 12 in., goes up |
| S-3 meter vault |   |   |   |   |
| Inside length, E-W | ft | 6 | 6 | Fixed by Engineer |

… (64 more rows in the original file)

**Sheet: Openings**

| Openings, piece assignment and joint clearance |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| East and north are positive. The piece that carries each opening follows the joint heights on Inputs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Struct. | Type | Dia. (in) | CL above floor (ft) | Depth (in) | Wall | Bearing (deg) | Along wall (ft) | Volume (cf) | x east (ft) | y north (ft) | Rev A piece | Edge to joint (in) | Rev A check | Revised piece |
| P1 | S-1 | Cored | 20 | 6 | 9 |   | 335 |   | 1.6362 | -1.849 | 3.9651 | W-1 | 14 | PASS | W-2 |
| P2 | S-1 | Cored | 10 | 15 | 9 |   | 170 |   | 0.4091 | 0.7597 | -4.3085 | W-2 | 7 | FAIL | W-3 |
| P3 | S-1 | Cored | 10 | 15 | 9 |   | 190 |   | 0.4091 | -0.7597 | -4.3085 | W-2 | 7 | FAIL | W-3 |
| P4 | S-1 | Cored | 6 | 18.5 | 9 |   | 90 |   | 0.1473 | 4.375 | 0 | W-3 | 15 | PASS | W-3 |
| P5 | S-1 | Formed | 4 | 17.5 | 9 |   | 255 |   | 0.0654 | -4.2259 | -1.1323 | W-3 | 16 | PASS | W-3 |
| P6 | S-1 | Formed | 4 | 17.5 | 9 |   | 265 |   | 0.0654 | -4.3584 | -0.3813 | W-3 | 16 | PASS | W-3 |
| P7 | S-1 | Knockout | 12 | 10.25 | 6 |   | 20 |   | 0.3927 | 1.5391 | 4.2286 | W-2 | 21 | PASS | W-2 |
| P11 | S-2 | Cored | 12 | 2.25 | 8 | N |   | -3 | 0.5236 | -3 | 4.3333 | V-1 | 15 | PASS | V-1 |
| P12 | S-2 | Cored | 12 | 2.25 | 8 | N |   | -1 | 0.5236 | -1 | 4.3333 | V-1 | 15 | PASS | V-1 |
| P13 | S-2 | Cored | 16 | 2.25 | 8 | E |   | 0 | 0.9308 | 7.3333 | 0 | V-1 | 13 | PASS | V-1 |
| P14 | S-2 | Formed | 4 | 5.5 | 8 | W |   | 1 | 0.0582 | -7.3333 | 1 | V-2 | 16 | PASS | V-2 |
| P15 | S-2 | Formed | 4 | 5.5 | 8 | W |   | -1 | 0.0582 | -7.3333 | -1 | V-2 | 16 | PASS | V-2 |
| P21 | S-3 | Cored | 10 | 2 | 8 | W |   | 0 | 0.3636 | -3.3333 | 0 | M-1 | 31 | PASS | M-1 |
| P22 | S-3 | Cored | 10 | 2 | 8 | E |   | 0 | 0.3636 | 3.3333 | 0 | M-1 | 31 | PASS | M-1 |
| P23 | S-3 | Formed | 4 | 3.75 | 8 | S |   | 0 | 0.0582 | 0 | -2.8333 | M-1 | 13 | PASS | M-1 |
| P7 is a 6 in. recess from the outside face. Its centroid is taken 3 in. inside the outside face. Negative clearance means the joint cuts the opening. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cored openings are deducted as if complete. If a piece is stripped before coring, the plant lift is heavier by no more than 250 lb (W-2) or 300 lb (V-1). The anchors cover this. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Pieces**

| Piece volume, weight and center of gravity in plan |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EDS-07 Section 1: 150 pcf net concrete plus cast-in items. CG from center of structure, east and north positive. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| REV A, AS DRAWN |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Piece | Description | Gross (cf) | Openings (cf) | Hatch or sump (cf) | Net volume (cf) | Net volume (cy) | Concrete (lb) | Cast-in (lb) | Nominal weight (lb) | CG east (ft) | CG north (ft) | CG from center (ft) | Family | Scale factor | Expected weight (lb) |
| W-1 | Base slab with barrel | 251.524 | 1.6362 | 0 | 249.887 | 9.2551 | 37483.1 | 0 | 37480 | 0.0121 | -0.026 | 0.0286 | RB96 | 1.0349 | 38790 |
| W-2 | Riser | 164.934 | 1.2108 | 0 | 163.723 | 6.0638 | 24558.4 | 0 | 24560 | -0.0037 | 0.0114 | 0.012 | RR96 | 1.0179 | 25000 |
| W-3 | Riser | 82.4668 | 0.2782 | 0 | 82.1886 | 3.044 | 12328.3 | 0 | 12330 | -0.001 | 0.0012 | 0.0016 | RR96 | 1.0179 | 12550 |
| W-4 | Flat slab top | 59.0685 | 0 | 11.6667 | 47.4018 | 1.7556 | 7110.27 | 340 | 7450 | 0 | -0.2366 | 0.2366 | FS | 1.0061 | 7500 |
| V-1 | Base slab with walls | 265.093 | 1.978 | 1.125 | 261.99 | 9.7033 | 39298.4 | 0 | 39300 | 0.007 | -0.0052 | 0.0087 | BX | 1.022 | 40160 |
| V-2 | Riser | 101.111 | 0.1164 | 0 | 100.995 | 3.7405 | 15149.2 | 0 | 15150 | 0.0084 | 0 | 0.0084 | BX | 1.022 | 15480 |
| V-3 | Flat slab top | 95.4074 | 0 | 16 | 79.4074 | 2.941 | 11911.1 | 465 | 12380 | -0.2345 | 0 | 0.2345 | FS | 1.0061 | 12450 |
| M-1 | Base slab with walls | 122.963 | 0.7854 | 0 | 122.178 | 4.5251 | 18326.6 | 0 | 18330 | 0 | 0.0013 | 0.0013 | BX | 1.022 | 18730 |
| M-2 | Flat slab top | 30.963 | 0 | 4.1667 | 26.7963 | 0.9925 | 4019.44 | 180 | 4200 | -0.106 | 0 | 0.106 | FS | 1.0061 | 4230 |
| Total |   |   |   |   | 1134.57 | 42.021 |   |   | 171180 |   |   |   |   |   | 174890 |
| REVISED DESIGN |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Piece | Description | Gross (cf) | Openings (cf) | Hatch or sump (cf) | Net volume (cf) | Net volume (cy) | Concrete (lb) | Cast-in (lb) | Nominal weight (lb) | CG east (ft) | CG north (ft) | CG from center (ft) | Family | Scale factor | Expected weight (lb) |
| W-1 | Base slab with barrel | 177.5 | 0 | 0 | 177.5 | 6.5741 | 26625 | 0 | 26620 | 0 | 0 | 0 | RB96 | 1.0349 | 27560 |
| W-2 | Riser | 164.934 | 2.0289 | 0 | 162.905 | 6.0335 | 24435.7 | 0 | 24440 | 0.0149 | -0.05 | 0.0522 | RR96 | 1.0179 | 24870 |
| W-3 | Riser | 164.934 | 1.0963 | 0 | 163.837 | 6.068 | 24575.6 | 0 | 24580 | -0.0005 | 0.0221 | 0.0221 | RR96 | 1.0179 | 25020 |
| W-4 | Flat slab top | 70.8822 | 0 | 14 | 56.8822 | 2.1067 | 8532.33 | 340 | 8870 | 0 | -0.248 | 0.248 | FS | 1.0061 | 8930 |
| V-1 | Base slab with walls | 288.148 | 1.978 | 1.125 | 285.045 | 10.5572 | 42756.8 | 0 | 42760 | 0.0064 | -0.0047 | 0.008 | BX | 1.022 | 43700 |
| V-2 | Riser | 101.111 | 0.1164 | 0 | 100.995 | 3.7405 | 15149.2 | 0 | 15150 | 0.0084 | 0 | 0.0084 | BX | 1.022 | 15480 |
| V-3 | Flat slab top | 95.4074 | 0 | 16 | 79.4074 | 2.941 | 11911.1 | 465 | 12380 | -0.2345 | 0 | 0.2345 | FS | 1.0061 | 12450 |
| M-1 | Base slab with walls | 122.963 | 0.7854 | 0 | 122.178 | 4.5251 | 18326.6 | 0 | 18330 | 0 | 0.0013 | 0.0013 | BX | 1.022 | 18730 |
| M-2 | Flat slab top | 30.963 | 0 | 4.1667 | 26.7963 | 0.9925 | 4019.44 | 180 | 4200 | -0.106 | 0 | 0.106 | FS | 1.0061 | 4230 |
| Total |   |   |   |   | 1175.55 | 43.5387 |   |   | 177330 |   |   |   |   |   | 180970 |
| Added concrete, revised less Rev A |   |   |   |   | 40.9789 | 1.5177 |   |   |   |   |   |   |   |   |   |
| Expected weight = nominal x family mean of net scale weight / calculated weight (ScaleLog). Nominal weight and flotation stay at 150 pcf. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Joint profiles are ignored (EDS-07 1.1). Length is the longer plan side, or the diameter. CG signs: east and north positive. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Flotation**

| Flotation, spec 03 48 20 para. 1.04 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| FS = (precast at 150 pcf + backfill prism above lip) / buoyant force on full displaced volume. Submerged backfill is counted at saturated minus water weight. |   |   |   |   |   |   |   |   |
| Item | Unit | S-1 Rev A | S-2 Rev A | S-3 Rev A | S-1 revised | S-2 revised | S-3 revised | Note |
| Geometry |   |   |   |   |   |   |   |   |
| Outside plan area of walls | sf | 70.8822 | 143.111 | 46.4444 | 70.8822 | 143.111 | 46.4444 |   |
| Base plan area, lip included | sf | 86.5901 | 168.778 | 61.1111 | 95.0332 | 196.444 | 61.1111 |   |
| Area of backfill above lip | sf | 15.708 | 25.6667 | 14.6667 | 24.151 | 53.3333 | 14.6667 |   |
| Top of lip (inside floor elevation) | ft | 557.6 | 568.08 | 570.33 | 557.6 | 568.08 | 570.33 |   |
| Underside of base slab | ft | 556.6 | 567.247 | 569.663 | 556.6 | 567.247 | 569.663 |   |
| Top of structure | ft | 578.433 | 575.997 | 575.997 | 578.6 | 575.997 | 575.997 |   |
| Base slab volume, displaced | cf | 86.5901 | 140.648 | 40.7407 | 95.0332 | 163.704 | 40.7407 |   |
| Precast weight, complete structure | lb | 81480.1 | 66358.8 | 22346.1 | 84168.6 | 69817.1 | 22346.1 | Hatches left out (spec 1.04 E). Openings, sump and knockout deducted |
| Permanent: complete, empty, backfilled to grade, water at DFE |   |   |   |   |   |   |   |   |
| Displaced volume below DFE | cf | 1518.41 | 1273.61 | 303.926 | 1526.85 | 1296.67 | 303.926 | S-1 stands above the DFE. S-2 and S-3 are under water to the top |
| Buoyant force | lb | 94748.8 | 79473.3 | 18965 | 95275.6 | 80912 | 18965 |   |
| Backfill above lip | lb | 20132 | 13636 | 5429.19 | 30952.9 | 28334.5 | 5429.19 | All of it is below the DFE, so 134 - 62.4 = 71.6 pcf |
| FS, permanent |   | 1.0724 | 1.0066 | 1.4646 | 1.2083 | 1.2131 | 1.4646 |   |
| Not less than 1.20 |   | FAIL | FAIL | PASS | PASS | PASS | PASS |   |
| Construction 1: wellpoints off at end of day 3 as Kessler &amp; Roe plan it (no backfill, W-4 not set) |   |   |   |   |   |   |   |   |
| Precast weight in place | lb | 74369.8 | 66358.8 | 22346.1 | 75636.3 | 69817.1 | 22346.1 |   |
| Displaced volume below groundwater | cf | 1192.35 | 873.377 | 174.036 | 1200.8 | 896.433 | 174.036 | Water at EL 573.20, highest reliable MW-1 reading |
| Buoyant force | lb | 74402.8 | 54498.7 | 10859.9 | 74929.6 | 55937.4 | 10859.9 |   |
| FS with no backfill |   | 0.9996 | 1.2176 | 2.0577 | 1.0094 | 1.2481 | 2.0577 |   |
| Not less than 1.10 |   | FAIL | PASS | PASS | FAIL | PASS | PASS | S-1 fails. No form option cures it (see below), so the wellpoints must stay on |
| Construction 2: wellpoints held until S-1 is backfilled to the hold elevation (W-4 not set) |   |   |   |   |   |   |   |   |
| Backfill elevation needed for FS 1.10 | ft | 564.245 | none | none | 561.524 | none | none | Level on all sides. Holds while the result is below EL 573.20 |
| Backfill above lip at hold elevation | lb | 4948.64 | 0 | 0 | 7608.53 | 0 | 0 | Hold elevation is on Inputs. S-2 and S-3 counted with no backfill |
| FS at hold elevation |   | 1.0661 | 1.2176 | 2.0577 | 1.111 | 1.2481 | 2.0577 |   |
| Not less than 1.10 |   | FAIL | PASS | PASS | PASS | PASS | PASS |   |
| Construction 3: backfilled to grade, W-4 still not set |   |   |   |   |   |   |   |   |
| Backfill above lip to grade | lb | 22169.6 | 16965.5 | 7331.75 | 34085.7 | 35252.9 | 7331.75 | 71.6 pcf below EL 573.20, 128 pcf above |
| FS |   | 1.2975 | 1.5289 | 2.7328 | 1.4643 | 1.8783 | 2.7328 |   |
| Not less than 1.10 |   | PASS | PASS | PASS | PASS | PASS | PASS |   |
| Spacing and top of structure |   |   |   |   |   |   |   |   |
| Clear between lips of S-1 and S-2 | in | 21 | 92 |   | 12 | 86 |   | S-1 column: S-1 to S-2. S-2 column: S-2 to S-3 (larger of the E-W and N-S gaps) |
| At least 12 in. clear |   | PASS | PASS |   | PASS | PASS |   |   |
| Top raised above Rev A | in | 0 | 0 | 0 | 2 | 0 | 0 |   |
| 0 to 4 in. |   | PASS | PASS | PASS | PASS | PASS | PASS |   |
| Heaviest S-1 that Jin Black can form (12 in. lip, 16 in. base), no backfill, W-4 off: |   |   |   |   |   |   |   |   |
| FS, heaviest S-1 base, no backfill |   | 1.0581 | FAIL |   |   |   |   |   |
| FS, revised S-1, no backfill, with W-4 set (information only) |   | 1.1233 |   |   |   |   |   |   |
| Highest water for FS 1.10, revised S-2, no backfill (EL) | ft | 574.043 |   |   |   |   |   |   |
| Knockout P7 is treated as sealed and its recess as displaced volume. This is on the safe side. |   |   |   |   |   |   |   |   |

**Sheet: Anchors**

| Lifting anchors (OSHA 29 CFR 1926.704(c): 4 x maximum intended load) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Load per leg uses expected scale weight x EDS-07 load factor. Blue cells are the layout inputs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| REV A, AS DRAWN |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Piece | Expected weight (lb) | Anchor | Number | Beam? Y/N | E-W spacing (ft) | N-S spacing (ft) | Group center, east (ft) | Group center, north (ft) | Radius to hook line (ft) | Sling angle (deg) | Angle check | Group center to CG (in) | Level check | Legs that carry | Largest leg share |
| W-1 | 38790 | HL-8 | 4 | N | on wall | centerline | 0 | 0 | 4.375 | 68.6181 | PASS | 0.34 | PASS | 2 | 0.5032 |
| W-2 | 25000 | HL-8 | 4 | N | on wall | centerline | 0 | 0 | 4.375 | 68.6181 | PASS | 0.14 | PASS | 2 | 0.5013 |
| W-3 | 12550 | HL-8 | 4 | N | on wall | centerline | 0 | 0 | 4.375 | 68.6181 | PASS | 0.02 | PASS | 2 | 0.5002 |
| W-4 | 7500 | HL-4 | 4 | N | 4.9497 | 4.9497 | 0 | 0 | 3.5 | 73.0422 | PASS | 2.84 | FAIL | 2 | 0.5338 |
| V-1 | 40160 | HL-8 | 4 | N | 8 | 8.6667 | 0 | 0 | 5.8973 | 60.5648 | PASS | 0.1 | PASS | 2 | 0.5007 |
| V-2 | 15480 | HL-8 | 4 | N | 8 | 8.6667 | 0 | 0 | 5.8973 | 60.5648 | PASS | 0.1 | PASS | 2 | 0.5007 |
| V-3 | 12450 | HL-4 | 4 | N | 13 | 7 | 0 | 0 | 7.3824 | 52.0335 | FAIL | 2.81 | FAIL | 2 | 0.5159 |
| M-1 | 18730 | HL-10 | 4 | N | 5 | 5.6667 | 0 | 0 | 3.7786 | 71.6463 | PASS | 0.02 | PASS | 2 | 0.5002 |
| M-2 | 4230 | HL-4 | 4 | N | 5.5 | 4.5 | 0 | 0 | 3.5532 | 72.7767 | PASS | 1.27 | FAIL | 2 | 0.5149 |
| REVISED DESIGN |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Piece | Expected weight (lb) | Anchor | Number | Beam? Y/N | E-W spacing (ft) | N-S spacing (ft) | Group center, east (ft) | Group center, north (ft) | Radius to hook line (ft) | Sling angle (deg) | Angle check | Group center to CG (in) | Level check | Legs that carry | Largest leg share |
| W-1 | 27560 | HL-10 | 3 | N | on wall | centerline | 0 | 0 | 4.375 | 68.6181 | PASS | 0 | PASS | 3 | 0.3333 |
| W-2 | 24870 | HL-10 | 3 | N | on wall | centerline | 0 | 0 | 4.375 | 68.6181 | PASS | 0.63 | PASS | 3 | 0.3413 |
| W-3 | 25020 | HL-10 | 3 | N | on wall | centerline | 0 | 0 | 4.375 | 68.6181 | PASS | 0.27 | PASS | 3 | 0.3368 |
| W-4 | 8930 | HL-4 | 4 | N | 5 | 5 | 0 | -0.25 | 3.5355 | 72.8648 | PASS | 0.02 | PASS | 2 | 0.5002 |
| V-1 | 43700 | HL-16 | 4 | Y | 8 | 8.6667 | 0 | 0 | 5.8973 | 60.5648 | PASS | 0.1 | PASS | 4 | 0.25 |
| V-2 | 15480 | HL-10 | 4 | N | 8 | 8.6667 | 0 | 0 | 5.8973 | 60.5648 | PASS | 0.1 | PASS | 2 | 0.5007 |
| V-3 | 12450 | HL-4 | 4 | Y | 9 | 7 | -0.2292 | 0 | 5.7009 | 61.6359 | PASS | 0.06 | PASS | 4 | 0.25 |
| M-1 | 18730 | HL-10 | 4 | N | 5 | 5.6667 | 0 | 0 | 3.7786 | 71.6463 | PASS | 0.02 | PASS | 2 | 0.5002 |
| M-2 | 4230 | HL-4 | 4 | N | 5.5 | 4.5 | -0.1042 | 0 | 3.5532 | 72.7767 | PASS | 0.02 | PASS | 2 | 0.5002 |
| Legs that carry: a four-leg bridle on a stiff piece is counted on two diagonal legs (PCI practice; leg lengths never match exactly). With the equalizing beam all four legs share equally. Three legs always share. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Barrel anchors sit on the wall centerline. Rev A bearings 45, 135, 225, 315. Revised bearings 0, 120, 240 (inputs on AnchorGeo). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Leg tension in column Q is before the load factor and is the number to check slings and clutches against. SF = capacity / (load factor x leg tension). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| HL anchor capacities, TD-HL-11 (ultimate, lb, concrete at 3,000 psi) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Anchor | Steel | Wall 8 in. | Wall 9 in. | Wall 10 in. | Slab 8 in. | Slab 10 in. | Slab 12 in. | Slab 14 in. | Min. dist. wall (in) | Min. dist. slab (in) |   |   |   |   |   |
| HL-4 | 32000 | 23000 | 26000 | 29000 | 26000 | 29000 | 31000 | 32000 | 6 | 8 |   |   |   |   |   |
| HL-8 | 64000 | 42000 | 48000 | 54000 | 40000 | 46000 | 52000 | 57000 | 6 | 12 |   |   |   |   |   |
| HL-10 | 80000 | 56000 | 63000 | 70000 | 44000 | 55000 | 64000 | 71000 | 6 | 14 |   |   |   |   |   |
| HL-16 | 128000 | 72000 | 81000 | 90000 | 0 | 0 | 0 | 0 | 6 | 0 |   |   |   |   |   |
| In slabs, HL-8 and HL-10 are the short foot type. HL-16 is not made for slabs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: AnchorGeo**

| Anchor distance to edges and openings |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Supports the edge distance column on Anchors. Slab anchors: each of four. Wall anchors: nearest opening in the same piece, measured in plan. |   |   |   |   |   |   |   |   |   |   |
| Slab anchors |   |   |   |   |   |   |   |   |   |   |
| Design | Piece | Anchor | x east (ft) | y north (ft) | To slab edge (in) | To hatch edge (in) | Minimum (in) |   |   |   |
| Rev A | W-4 | NE | 2.4749 | 2.4749 | 15 | 8.6985 | 8.6985 |   |   |   |
| Rev A | W-4 | SE | 2.4749 | -2.4749 | 15 | 22.452 | 15 |   |   |   |
| Rev A | W-4 | SW | -2.4749 | -2.4749 | 15 | 22.452 | 15 |   |   |   |
| Rev A | W-4 | NW | -2.4749 | 2.4749 | 15 | 8.6985 | 8.6985 |   |   |   |
| Rev A | V-3 | NE | 6.5 | 3.5 | 14 | 30 | 14 |   |   |   |
| Rev A | V-3 | SE | 6.5 | -3.5 | 14 | 30 | 14 |   |   |   |
| Rev A | V-3 | SW | -6.5 | -3.5 | 14 | 62.6418 | 14 |   |   |   |
| Rev A | V-3 | NW | -6.5 | 3.5 | 14 | 62.6418 | 14 |   |   |   |
| Rev A | M-2 | NE | 2.75 | 2.25 | 11 | 13.4164 | 11 |   |   |   |
| Rev A | M-2 | SE | 2.75 | -2.25 | 11 | 13.4164 | 11 |   |   |   |
| Rev A | M-2 | SW | -2.75 | -2.25 | 11 | 32.311 | 11 |   |   |   |
| Rev A | M-2 | NW | -2.75 | 2.25 | 11 | 32.311 | 11 |   |   |   |
| Revised | W-4 | NE | 2.5 | 2.25 | 16.6391 | 9 | 9 |   |   |   |
| Revised | W-4 | SE | 2.5 | -2.75 | 12.4018 | 25.632 | 12.4018 |   |   |   |
| Revised | W-4 | SW | -2.5 | -2.75 | 12.4018 | 25.632 | 12.4018 |   |   |   |
| Revised | W-4 | NW | -2.5 | 2.25 | 16.6391 | 9 | 9 |   |   |   |
| Revised | V-3 | NE | 4.2708 | 3.5 | 14 | 18 | 14 |   |   |   |
| Revised | V-3 | SE | 4.2708 | -3.5 | 14 | 18 | 14 |   |   |   |
| Revised | V-3 | SW | -4.7292 | -3.5 | 14 | 42.7266 | 14 |   |   |   |
| Revised | V-3 | NW | -4.7292 | 3.5 | 14 | 42.7266 | 14 |   |   |   |
| Revised | M-2 | NE | 2.6458 | 2.25 | 11 | 12.9059 | 11 |   |   |   |
| Revised | M-2 | SE | 2.6458 | -2.25 | 11 | 12.9059 | 11 |   |   |   |
| Revised | M-2 | SW | -2.8542 | -2.25 | 9.75 | 33.4748 | 9.75 |   |   |   |
| Revised | M-2 | NW | -2.8542 | 2.25 | 9.75 | 33.4748 | 9.75 |   |   |   |
| Barrel anchors: bearings, and arc distance to the nearest opening in the piece (opening edge) |   |   |   |   |   |   |   |   |   |   |
| Design | Piece | Bearing 1 | Bearing 2 | Bearing 3 | Bearing 4 | Dist. 1 (in) | Dist. 2 (in) | Dist. 3 (in) | Dist. 4 (in) | Minimum (in) |
| Rev A | W-1 | 45 | 135 | 225 | 315 | 54.1409 | 136.608 | 90.7928 | 8.326 | 8.326 |
| Rev A | W-2 | 45 | 135 | 225 | 315 | 16.9074 | 27.0704 | 27.0704 | 53.5594 | 16.9074 |
| Rev A | W-3 | 45 | 135 | 225 | 315 | 38.2334 | 38.2334 | 25.4889 | 43.8149 | 25.4889 |
| Revised | W-1 | 0 | 120 | 240 |   | 992 | 1024.49 | 1011.74 | - | 992 |
| Revised | W-2 | 0 | 120 | 240 |   | 12.326 | 85.6298 | 77.0483 | - | 12.326 |
| Revised | W-3 | 0 | 120 | 240 |   | 79.4668 | 24.4889 | 11.7445 | - | 11.7445 |
| Vault wall anchors: distance to end of wall and to openings in the north and south walls |   |   |   |   |   |   |   |   |   |   |
| Design | Piece | To end of wall (in) | North wall opening (in) | South wall opening (in) | Minimum (in) |   |   |   |   |   |
| Rev A | V-1 | 44 | 6 | 1006 | 6 |   |   |   |   |   |
| Rev A | V-2 | 44 | 1006 | 1038 | 44 |   |   |   |   |   |
| Rev A | M-1 | 14 | 1000 | 28 | 14 |   |   |   |   |   |
| Revised | V-1 | 44 | 6 | 1006 | 6 |   |   |   |   |   |
| Revised | V-2 | 44 | 1006 | 1038 | 44 |   |   |   |   |   |
| Revised | M-1 | 14 | 1000 | 28 | 14 |   |   |   |   |   |
| V-1: the northwest anchor is exactly 6 in. from the edge of P11. This is the minimum. Hold the 8'-0" spacing. |   |   |   |   |   |   |   |   |   |   |

**Sheet: V3\_Stress**

| Slab V-3: flexural stress in handling |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Limit 5 x sqrt(f'c), the PCI no-discernible-cracking limit (7.5 sqrt(f'c) / 1.5). EDS-07 para. 5.1. Reinforcing not counted. |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Rev A |   | Revised |   | Rev A: x (ft) | M (lb-ft) | Net width (ft) | f (psi) | Revised: x (ft) | M (lb-ft) | Net width (ft) | f (psi) |
| Slab thickness t (in) | 8 |   | 8 |   | -7.6667 | 0 | 9.3333 | 0 | -7.6667 | 0 | 9.3333 | 0 |
| Length E-W (ft) | 15.3333 |   | 15.3333 |   | -7.4111 | -30.6634 | 9.3333 | -0.308 | -7.4111 | -30.6634 | 9.3333 | -0.308 |
| Width N-S (ft) | 9.3333 |   | 9.3333 |   | -7.1556 | -122.653 | 9.3333 | -1.232 | -7.1556 | -122.653 | 9.3333 | -1.232 |
| Hatch west edge x (ft) | -1.5 |   | -1.5 |   | -6.9 | -275.97 | 9.3333 | -2.772 | -6.9 | -275.97 | 9.3333 | -2.772 |
| Hatch east edge x (ft) | 4.5 |   | 4.5 |   | -6.6444 | -490.614 | 9.3333 | -4.928 | -6.6444 | -490.614 | 9.3333 | -4.928 |
| Slab weight, scale factor included (psf) | 100.61 |   | 100.61 |   | -6.3889 | -49.8672 | 9.3333 | -0.5009 | -6.3889 | -766.584 | 9.3333 | -7.7001 |
| Solid strip load (lb/ft) | 939.03 |   | 939.03 |   | -6.1333 | 1261.29 | 9.3333 | 12.6692 | -6.1333 | -1103.88 | 9.3333 | -11.0881 |
| Load across hatch, hatch weight included (lb/ft) | 614.561 |   | 614.561 |   | -5.8778 | 2511.11 | 9.3333 | 25.2232 | -5.8778 | -1502.51 | 9.3333 | -15.0921 |
| Total weight (lb) | 12451.6 |   | 12451.6 |   | -5.6222 | 3699.61 | 9.3333 | 37.1613 | -5.6222 | -1962.46 | 9.3333 | -19.7122 |
| West anchor line x (ft) | -6.5 |   | -4.7292 |   | -5.3667 | 4826.78 | 9.3333 | 48.4833 | -5.3667 | -2483.73 | 9.3333 | -24.9482 |
| East anchor line x (ft) | 6.5 |   | 4.2708 |   | -5.1111 | 5892.63 | 9.3333 | 59.1893 | -5.1111 | -3066.34 | 9.3333 | -30.8003 |
| CG x (ft) | -0.2345 |   | -0.2345 |   | -4.8556 | 6897.15 | 9.3333 | 69.2794 | -4.8556 | -3710.27 | 9.3333 | -37.2683 |
| Reaction, east anchor line (lb) | 6001.19 |   | 6218.41 |   | -4.6 | 7840.34 | 9.3333 | 78.7534 | -4.6 | -3610.4 | 9.3333 | -36.2652 |
| Reaction, west anchor line (lb) | 6450.45 |   | 6233.24 |   | -4.3444 | 8722.2 | 9.3333 | 87.6114 | -4.3444 | -2784.05 | 9.3333 | -27.9648 |
| Inward pull of slings per anchor line, E-W (lb) | 4277.58 |   | 2653.21 |   | -4.0889 | 9542.74 | 9.3333 | 95.8534 | -4.0889 | -2019.02 | 9.3333 | -20.2803 |
| Added bottom tension from that pull, net of compression (psi) | 16.7093 |   | 10.3641 |   | -3.8333 | 10302 | 9.3333 | 103.479 | -3.8333 | -1315.32 | 9.3333 | -13.2119 |
| Pull acts at the top face: M = H t/2. Bottom tension = 3H/(bt) bending less H/(bt) compression. Net section at the hatch. |   |   |   |   | -3.5778 | 10999.8 | 9.3333 | 110.489 | -3.5778 | -672.947 | 9.3333 | -6.7595 |
|   |   |   |   |   | -3.3222 | 11636.4 | 9.3333 | 116.883 | -3.3222 | -91.9002 | 9.3333 | -0.9231 |
| Bending along the 15'-4" length (section cut N-S) |   |   |   |   | -3.0667 | 12211.6 | 9.3333 | 122.661 | -3.0667 | 427.82 | 9.3333 | 4.2973 |
| Largest bottom stress, no load factor (psi) | 275.98 |   | 53.1289 |   | -2.8111 | 12725.5 | 9.3333 | 127.823 | -2.8111 | 886.212 | 9.3333 | 8.9017 |
| Largest top stress, no load factor (psi) | 6.4191 |   | 95.0234 |   | -2.5556 | 13178.1 | 9.3333 | 132.369 | -2.5556 | 1283.28 | 9.3333 | 12.8901 |
| Bending across the 9'-4" width (section cut E-W through hatch) |   |   |   |   | -2.3 | 13569.4 | 9.3333 | 136.299 | -2.3 | 1619.02 | 9.3333 | 16.2625 |
| Half weight times arm to slab centerline (lb-ft) | 15824.8 |   | 15824.8 |   | -2.0444 | 13899.3 | 9.3333 | 139.613 | -2.0444 | 1893.43 | 9.3333 | 19.0188 |
| Moment at centerline (lb-ft) | 5965.59 |   | 5965.59 |   | -1.7889 | 14167.9 | 9.3333 | 142.311 | -1.7889 | 2106.52 | 9.3333 | 21.1592 |
| Net width, half slab on hatch side (ft) | 3.1667 |   | 3.1667 |   | -1.5333 | 14375.2 | 9.3333 | 144.393 | -1.5333 | 2258.28 | 9.3333 | 22.6836 |
| Stress, half the moment on that width (psi) | 88.3064 |   | 88.3064 |   | -1.2778 | 14529.1 | 5.3333 | 255.394 | -1.2778 | 2356.72 | 5.3333 | 41.4267 |
|   |   |   |   |   | -1.0222 | 14642.7 | 5.3333 | 257.392 | -1.0222 | 2414.85 | 5.3333 | 42.4485 |
| Check by stage |   |   |   |   | -0.7667 | 14716.3 | 5.3333 | 258.684 | -0.7667 | 2432.84 | 5.3333 | 42.7647 |
| Stage and limit, 5 sqrt(f'c) | Rev A (psi) | Rev A check | Revised (psi) | Revised check | -0.5111 | 14749.6 | 5.3333 | 259.271 | -0.5111 | 2410.69 | 5.3333 | 42.3755 |
| Strip from form: limit 274 psi | 358.774 | FAIL | 123.53 | PASS | -0.2556 | 14742.8 | 5.3333 | 259.152 | -0.2556 | 2348.41 | 5.3333 | 41.2807 |
| Yard: limit 316 psi | 331.176 | FAIL | 114.028 | PASS | 0 | 14695.9 | 5.3333 | 258.327 | 0 | 2246 | 5.3333 | 39.4804 |
| Set at site: limit 354 psi | 331.176 | PASS | 114.028 | PASS | 0.2556 | 14608.9 | 5.3333 | 256.797 | 0.2556 | 2103.44 | 5.3333 | 36.9746 |
|   |   |   |   |   | 0.5111 | 14481.7 | 5.3333 | 254.561 | 0.5111 | 1920.75 | 5.3333 | 33.7632 |
| Four equal anchor loads are assumed. That is true only with the equalizing |   |   |   |   | 0.7667 | 14314.4 | 5.3333 | 251.62 | 0.7667 | 1697.93 | 5.3333 | 29.8464 |
| beam, so V-3 must be lifted with the beam in the plant and at the site. |   |   |   |   | 1.0222 | 14107 | 5.3333 | 247.974 | 1.0222 | 1434.97 | 5.3333 | 25.224 |
| Rev A is checked on the same basis, which favors it. It still fails. |   |   |   |   | 1.2778 | 13859.4 | 5.3333 | 243.622 | 1.2778 | 1131.87 | 5.3333 | 19.8961 |
| Net slab width at the hatch is 5'-4". Width 15t does not limit the section. |   |   |   |   | 1.5333 | 13571.7 | 5.3333 | 238.564 | 1.5333 | 788.634 | 5.3333 | 13.8627 |
| Store and ship V-3 on dunnage under the two anchor lines. |   |   |   |   | 1.7889 | 13243.8 | 5.3333 | 232.801 | 1.7889 | 405.263 | 5.3333 | 7.1238 |
|   |   |   |   |   | 2.0444 | 12875.8 | 5.3333 | 226.332 | 2.0444 | -18.2431 | 5.3333 | -0.3207 |
|   |   |   |   |   | 2.3 | 12467.7 | 5.3333 | 219.158 | 2.3 | -481.886 | 5.3333 | -8.4706 |
|   |   |   |   |   | 2.5556 | 12019.4 | 5.3333 | 211.279 | 2.5556 | -985.665 | 5.3333 | -17.3261 |
|   |   |   |   |   | 2.8111 | 11531 | 5.3333 | 202.693 | 2.8111 | -1529.58 | 5.3333 | -26.8871 |
|   |   |   |   |   | 3.0667 | 11002.5 | 5.3333 | 193.403 | 3.0667 | -2113.63 | 5.3333 | -37.1537 |
|   |   |   |   |   | 3.3222 | 10433.8 | 5.3333 | 183.406 | 3.3222 | -2737.82 | 5.3333 | -48.1257 |
|   |   |   |   |   | 3.5778 | 9824.97 | 5.3333 | 172.704 | 3.5778 | -3402.14 | 5.3333 | -59.8033 |
|   |   |   |   |   | 3.8333 | 9176.02 | 5.3333 | 161.297 | 3.8333 | -4106.6 | 5.3333 | -72.1863 |
|   |   |   |   |   | 4.0889 | 8486.94 | 5.3333 | 149.184 | 4.0889 | -4851.2 | 5.3333 | -85.2749 |
|   |   |   |   |   | 4.3444 | 7757.72 | 5.3333 | 136.366 | 4.3444 | -5178.19 | 5.3333 | -91.0228 |
|   |   |   |   |   | 4.6 | 6986.74 | 9.3333 | 70.1793 | 4.6 | -4415.53 | 9.3333 | -44.3524 |
|   |   |   |   |   | 4.8556 | 6158.36 | 9.3333 | 61.8585 | 4.8556 | -3710.27 | 9.3333 | -37.2683 |
|   |   |   |   |   | 5.1111 | 5268.65 | 9.3333 | 52.9217 | 5.1111 | -3066.34 | 9.3333 | -30.8003 |
|   |   |   |   |   | 5.3667 | 4317.62 | 9.3333 | 43.3689 | 5.3667 | -2483.73 | 9.3333 | -24.9482 |
|   |   |   |   |   | 5.6222 | 3305.26 | 9.3333 | 33.2001 | 5.6222 | -1962.46 | 9.3333 | -19.7122 |
|   |   |   |   |   | 5.8778 | 2231.57 | 9.3333 | 22.4153 | 5.8778 | -1502.51 | 9.3333 | -15.0921 |
|   |   |   |   |   | 6.1333 | 1096.56 | 9.3333 | 11.0145 | 6.1333 | -1103.88 | 9.3333 | -11.0881 |
|   |   |   |   |   | 6.3889 | -99.7854 | 9.3333 | -1.0023 | 6.3889 | -766.584 | 9.3333 | -7.7001 |
|   |   |   |   |   | 6.6444 | -490.614 | 9.3333 | -4.928 | 6.6444 | -490.614 | 9.3333 | -4.928 |

… (9 more rows in the original file)

**Sheet: Crane**

| Crane picks, Lift Plan LP-1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Piece plus deductions at or below 85 percent of gross chart capacity, 97 ft boom, next larger listed radius. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Chart and deductions (LP-1) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Radius (ft) | 97 ft boom (lb) |   | Item |   |   | Value |   |   |   |   |   |   |   |   |
| 25 | 104500 |   | Hook block (lb) |   |   | 1400 |   |   |   |   |   |   |   |   |
| 30 | 88000 |   | Four-leg bridle with shackles (lb) |   |   | 620 |   |   |   |   |   |   |   |   |
| 35 | 75500 |   | Swing-away, stowed (lb) |   |   | 900 |   |   |   |   |   |   |   |   |
| 40 | 65200 |   | Equalizing beam, when used (lb) |   |   | 1150 |   |   |   |   |   |   |   |   |
| 45 | 57000 |   | Radius to S-1 (ft) |   |   | 48.3 |   |   |   |   |   |   |   |   |
| 50 | 49500 |   | Radius to S-2 (ft) |   |   | 43.6 |   |   |   |   |   |   |   |   |
| 55 | 43100 |   | Radius to S-3 (ft) |   |   | 22 |   |   |   |   |   |   |   |   |
| 60 | 37700 |   | Plant bridge crane at hook (lb) |   |   | 60000 |   |   |   |   |   |   |   |   |
| 65 | 33000 |   | Equalizing beam rating (lb) |   |   | 60000 |   |   |   |   |   |   |   |   |
| REV A, AS DRAWN |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Piece | Expected weight (lb) | Radius (ft) | Chart radius (ft) | Gross capacity (lb) | 85 percent (lb) | Beam? | Deductions (lb) | Total load (lb) | Share of chart | Heaviest piece allowed (lb) | Site check | Plant hook load (lb) | Plant check | Beam rating check |
| W-1 | 38790 | 48.3 | 50 | 49500 | 42075 | N | 2920 | 41710 | 0.8426 | 39155 | PASS | 39410 | PASS | - |
| W-2 | 25000 | 48.3 | 50 | 49500 | 42075 | N | 2920 | 27920 | 0.564 | 39155 | PASS | 25620 | PASS | - |
| W-3 | 12550 | 48.3 | 50 | 49500 | 42075 | N | 2920 | 15470 | 0.3125 | 39155 | PASS | 13170 | PASS | - |
| W-4 | 7500 | 48.3 | 50 | 49500 | 42075 | N | 2920 | 10420 | 0.2105 | 39155 | PASS | 8120 | PASS | - |
| V-1 | 40160 | 43.6 | 45 | 57000 | 48450 | N | 2920 | 43080 | 0.7558 | 45530 | PASS | 40780 | PASS | - |
| V-2 | 15480 | 43.6 | 45 | 57000 | 48450 | N | 2920 | 18400 | 0.3228 | 45530 | PASS | 16100 | PASS | - |
| V-3 | 12450 | 43.6 | 45 | 57000 | 48450 | N | 2920 | 15370 | 0.2696 | 45530 | PASS | 13070 | PASS | - |
| M-1 | 18730 | 22 | 25 | 104500 | 88825 | N | 2920 | 21650 | 0.2072 | 85905 | PASS | 19350 | PASS | - |
| M-2 | 4230 | 22 | 25 | 104500 | 88825 | N | 2920 | 7150 | 0.0684 | 85905 | PASS | 4850 | PASS | - |
| REVISED DESIGN |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Piece | Expected weight (lb) | Radius (ft) | Chart radius (ft) | Gross capacity (lb) | 85 percent (lb) | Beam? | Deductions (lb) | Total load (lb) | Share of chart | Heaviest piece allowed (lb) | Site check | Plant hook load (lb) | Plant check | Beam rating check |
| W-1 | 27560 | 48.3 | 50 | 49500 | 42075 | N | 2920 | 30480 | 0.6158 | 39155 | PASS | 28180 | PASS | - |
| W-2 | 24870 | 48.3 | 50 | 49500 | 42075 | N | 2920 | 27790 | 0.5614 | 39155 | PASS | 25490 | PASS | - |
| W-3 | 25020 | 48.3 | 50 | 49500 | 42075 | N | 2920 | 27940 | 0.5644 | 39155 | PASS | 25640 | PASS | - |
| W-4 | 8930 | 48.3 | 50 | 49500 | 42075 | N | 2920 | 11850 | 0.2394 | 39155 | PASS | 9550 | PASS | - |
| V-1 | 43700 | 43.6 | 45 | 57000 | 48450 | Y | 4070 | 47770 | 0.8381 | 44380 | PASS | 45470 | PASS | PASS |
| V-2 | 15480 | 43.6 | 45 | 57000 | 48450 | N | 2920 | 18400 | 0.3228 | 45530 | PASS | 16100 | PASS | - |
| V-3 | 12450 | 43.6 | 45 | 57000 | 48450 | Y | 4070 | 16520 | 0.2898 | 44380 | PASS | 14220 | PASS | PASS |
| M-1 | 18730 | 22 | 25 | 104500 | 88825 | N | 2920 | 21650 | 0.2072 | 85905 | PASS | 19350 | PASS | - |
| M-2 | 4230 | 22 | 25 | 104500 | 88825 | N | 2920 | 7150 | 0.0684 | 85905 | PASS | 4850 | PASS | - |
| W-4 is a later pick from the same pad, about two weeks after the barrels. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V-1 is good only to the 45 ft chart row. At the 50 ft row the limit is 85 percent of 49,500 lb, so the V-1 truck must stand within 45 ft of the center pin. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Trucks**

| Truck loads |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Trailer data updated 05/11/2026. GVW at or under 80,000 lb. Pieces ride in set order and short side across the deck. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trailers |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Trailer |   | Units | Empty (lb) | Deck (ft) | Max. height (ft) | Payload (lb) |   |   |   |   |   |   |
| 1 | 48 ft flatbed |   | 6 | 30800 | 48 | 8.17 | 49200 |   |   |   |   |   |   |
| 2 | 48 ft step deck, lower |   | 2 | 32600 | 37 | 9.83 | 47400 |   |   |   |   |   |   |
| 3 | Removable gooseneck |   | 1 | 37200 | 26 | 11.17 | 42800 |   |   |   |   |   |   |
| REV A, AS DRAWN |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Piece | Load no. | Weight (lb) | Along deck (ft) | Across deck (ft) | Height (ft) | Set order check |   |   |   |   |   |   |   |
| W-1 | 1 | 38790 | 10.5 | 10.5 | 9 | PASS |   |   |   |   |   |   |   |
| W-2 | 2 | 25000 | 9.5 | 9.5 | 8 | PASS |   |   |   |   |   |   |   |
| W-3 | 2 | 12550 | 9.5 | 9.5 | 4 | PASS |   |   |   |   |   |   |   |
| V-1 | 3 | 40160 | 16.3333 | 10.3333 | 4.8333 | PASS |   |   |   |   |   |   |   |
| V-2 | 4 | 15480 | 15.3333 | 9.3333 | 3.25 | PASS |   |   |   |   |   |   |   |
| V-3 | 4 | 12450 | 15.3333 | 9.3333 | 0.6667 | PASS |   |   |   |   |   |   |   |
| M-1 | 5 | 18730 | 8.3333 | 7.3333 | 5.6667 | PASS |   |   |   |   |   |   |   |
| M-2 | 5 | 4230 | 7.3333 | 6.3333 | 0.6667 | PASS |   |   |   |   |   |   |   |
| W-4 | 6 | 7500 | 9.5 | 9.5 | 0.8333 | PASS |   |   |   |   |   |   |   |
| Load | Trailer no. | Pieces, in set order |   | Weight (lb) | GVW (lb) | GVW check | Deck used (ft) | Deck check | Widest (ft) | Width check | Permit | Tallest (ft) | Height check |
| 1 | 2 | W-1 |   | 38790 | 71390 | PASS | 10.5 | PASS | 10.5 | PASS | Width permit | 9 | PASS |
| 2 | 1 | W-2 W-3 |   | 37550 | 68350 | PASS | 19 | PASS | 9.5 | PASS | Width permit | 8 | PASS |
| 3 | 1 | V-1 |   | 40160 | 70960 | PASS | 16.3333 | PASS | 10.3333 | PASS | Width permit | 4.8333 | PASS |
| 4 | 1 | V-2 V-3 |   | 27930 | 58730 | PASS | 30.6667 | PASS | 9.3333 | PASS | Width permit | 3.25 | PASS |
| 5 | 1 | M-1 M-2 |   | 22960 | 53760 | PASS | 15.6667 | PASS | 7.3333 | PASS | None | 5.6667 | PASS |
| 6 | 1 | W-4 |   | 7500 | 38300 | PASS | 9.5 | PASS | 9.5 | PASS | Width permit | 0.8333 | PASS |
| 7 | 1 |   |   | 0 | - | - | 0 | - | 0 | - | - | 0 | - |
| REVISED DESIGN |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Piece | Load no. | Weight (lb) | Along deck (ft) | Across deck (ft) | Height (ft) | Set order check |   |   |   |   |   |   |   |
| W-1 | 1 | 27560 | 11 | 11 | 5 | PASS |   |   |   |   |   |   |   |
| W-2 | 2 | 24870 | 9.5 | 9.5 | 8 | PASS |   |   |   |   |   |   |   |
| W-3 | 3 | 25020 | 9.5 | 9.5 | 8 | PASS |   |   |   |   |   |   |   |
| V-1 | 4 | 43700 | 17.3333 | 11.3333 | 4.8333 | PASS |   |   |   |   |   |   |   |
| V-2 | 5 | 15480 | 15.3333 | 9.3333 | 3.25 | PASS |   |   |   |   |   |   |   |
| V-3 | 5 | 12450 | 15.3333 | 9.3333 | 0.6667 | PASS |   |   |   |   |   |   |   |
| M-1 | 6 | 18730 | 8.3333 | 7.3333 | 5.6667 | PASS |   |   |   |   |   |   |   |
| M-2 | 6 | 4230 | 7.3333 | 6.3333 | 0.6667 | PASS |   |   |   |   |   |   |   |
| W-4 | 7 | 8930 | 9.5 | 9.5 | 1 | PASS |   |   |   |   |   |   |   |
| Load | Trailer no. | Pieces, in set order |   | Weight (lb) | GVW (lb) | GVW check | Deck used (ft) | Deck check | Widest (ft) | Width check | Permit | Tallest (ft) | Height check |
| 1 | 1 | W-1 |   | 27560 | 58360 | PASS | 11 | PASS | 11 | PASS | Width permit | 5 | PASS |
| 2 | 1 | W-2 |   | 24870 | 55670 | PASS | 9.5 | PASS | 9.5 | PASS | Width permit | 8 | PASS |
| 3 | 1 | W-3 |   | 25020 | 55820 | PASS | 9.5 | PASS | 9.5 | PASS | Width permit | 8 | PASS |
| 4 | 1 | V-1 |   | 43700 | 74500 | PASS | 17.3333 | PASS | 11.3333 | PASS | Width permit | 4.8333 | PASS |
| 5 | 1 | V-2 V-3 |   | 27930 | 58730 | PASS | 30.6667 | PASS | 9.3333 | PASS | Width permit | 3.25 | PASS |
| 6 | 1 | M-1 M-2 |   | 22960 | 53760 | PASS | 15.6667 | PASS | 7.3333 | PASS | None | 5.6667 | PASS |
| 7 | 1 | W-4 |   | 8930 | 39730 | PASS | 9.5 | PASS | 9.5 | PASS | Width permit | 1 | PASS |
| Combinations tried on the revised design, flatbed |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Pieces |   |   | Weight (lb) | GVW (lb) | GVW check | Nominal weight (lb) | GVW at nominal (lb) |   |   |   |   |   |
|   | W-1 + W-2 |   |   | 52430 | 83230 | FAIL | 51060 | 81860 |   |   |   |   |   |
|   | W-2 + W-3 |   |   | 49890 | 80690 | FAIL | 49020 | 79820 |   |   |   |   |   |
|   | W-3 + V-1 |   |   | 68720 | 99520 | FAIL | 67340 | 98140 |   |   |   |   |   |
|   | V-1 + V-2 |   |   | 59180 | 89980 | FAIL | 57910 | 88710 |   |   |   |   |   |
|   | V-2 + V-3 + M-1 + M-2 |   |   | 50890 | 81690 | FAIL | 50060 | 80860 |   |   |   |   |   |
| W-2 and W-3 look legal together at nominal weight but are over at expected scale weight, so they ride separately. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No slab rides on a riser here. V-3 would have to come off before V-2, and there is no laydown at the site. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| These tests show that the loads before W-4 cannot be fewer than six. W-4 is a separate trip. Only two-piece neighbors and the last four pieces need testing. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Options\_S1**

| Form options: S-1 stack, S-1 base and slab, and least concrete for the job |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Covers every option in J. Black's email of 06/05/2026. Permanent flotation and the limits below decide. |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Barrel stack: every order of the 4, 6 and 8 ft forms that makes 20'-0" in three pieces |   |   |   |   |   |   |   |   |   |   |   |   |
| W-1 (ft) | W-2 (ft) | W-3 (ft) | Joint 1: edge to opening (in) | Joint 2: edge to opening (in) | Spec 2.02 C | W-1 expected weight (lb) | Crane limit, no beam (lb) | Crane check | Result |   |   |   |
| 8 | 8 | 4 | 14 | 7 | FAIL | 40100 | 39155 | FAIL | FAIL |   |   |   |
| 8 | 4 | 8 | 14 | 15 | PASS | 40100 | 39155 | FAIL | FAIL |   |   |   |
| 4 | 8 | 8 | 14 | 15 | PASS | 27560 | 39155 | PASS | PASS |   |   |   |
| 8 | 6 | 6 | 14 | 7 | FAIL | 40100 | 39155 | FAIL | FAIL |   |   |   |
| 6 | 8 | 6 | -10 | 7 | FAIL | 33960 | 39155 | PASS | FAIL |   |   |   |
| 6 | 6 | 8 | -10 | 15 | FAIL | 33960 | 39155 | PASS | FAIL |   |   |   |
| W-1 weight uses the revised S-1 lip and base slab from Inputs. Total barrel height is fixed by the inside floor and the top elevation limit. |   |   |   |   |   |   |   |   |   |   |   |   |
| B. S-2 base wall height |   |   |   |   |   |   |   |   |   |   |   |   |
| V-1 (ft) | V-2 (ft) |   | Joint: edge to opening (in) |   | Spec 2.02 C |   |   |   |   |   |   |   |
| 3 | 4.25 |   | 1 |   | FAIL |   |   |   |   |   |   |   |
| 4 | 3.25 |   | 13 |   | PASS |   |   |   |   |   |   |   |
| 5 | 2.25 |   | 4 |   | FAIL |   |   |   |   |   |   |   |
| C. S-1 lip, base slab and flat slab: all 27 combinations, 4'-0" base barrel |   |   |   |   |   |   |   |   |   |   |   |   |
| Lip (in) | Base slab (in) | Flat slab (in) | Base area (sf) | Net volume, S-1 (cf) | Buoyant force at DFE (lb) | Backfill above lip (lb) | FS, permanent | W-1 expected (lb) | W-1 crane check | Width check | Result | Volume if it passes (cf) |
| 6 | 12 | 10 | 86.5901 | 543.201 | 94748.8 | 20132 | 1.0724 | 26240 | PASS | PASS | FAIL |   |
| 6 | 12 | 12 | 86.5901 | 552.681 | 94748.8 | 20132 | 1.0874 | 26240 | PASS | PASS | FAIL |   |
| 6 | 12 | 14 | 86.5901 | 562.162 | 94748.8 | 20132 | 1.1025 | 26240 | PASS | PASS | FAIL |   |
| 6 | 14 | 10 | 86.5901 | 557.633 | 95649.3 | 20132 | 1.085 | 28480 | PASS | PASS | FAIL |   |
| 6 | 14 | 12 | 86.5901 | 567.113 | 95649.3 | 20132 | 1.0998 | 28480 | PASS | PASS | FAIL |   |
| 6 | 14 | 14 | 86.5901 | 576.593 | 95649.3 | 20132 | 1.1147 | 28480 | PASS | PASS | FAIL |   |
| 6 | 16 | 10 | 86.5901 | 572.064 | 96549.9 | 20132 | 1.0973 | 30730 | PASS | PASS | FAIL |   |
| 6 | 16 | 12 | 86.5901 | 581.544 | 96549.9 | 20132 | 1.112 | 30730 | PASS | PASS | FAIL |   |
| 6 | 16 | 14 | 86.5901 | 591.025 | 96549.9 | 20132 | 1.1267 | 30730 | PASS | PASS | FAIL |   |
| 9 | 12 | 10 | 95.0332 | 551.644 | 95275.6 | 30952.9 | 1.1934 | 27560 | PASS | PASS | FAIL |   |
| 9 | 12 | 12 | 95.0332 | 561.124 | 95275.6 | 30952.9 | 1.2083 | 27560 | PASS | PASS | PASS | 561.124 |
| 9 | 12 | 14 | 95.0332 | 570.605 | 95275.6 | 30952.9 | 1.2232 | 27560 | PASS | PASS | PASS | 570.605 |
| 9 | 14 | 10 | 95.0332 | 567.483 | 96264 | 30952.9 | 1.2058 | 30010 | PASS | PASS | PASS | 567.483 |
| 9 | 14 | 12 | 95.0332 | 576.963 | 96264 | 30952.9 | 1.2206 | 30010 | PASS | PASS | PASS | 576.963 |
| 9 | 14 | 14 | 95.0332 | 586.443 | 96264 | 30952.9 | 1.2353 | 30010 | PASS | PASS | PASS | 586.443 |
| 9 | 16 | 10 | 95.0332 | 583.322 | 97252.3 | 30952.9 | 1.218 | 32470 | PASS | PASS | PASS | 583.322 |
| 9 | 16 | 12 | 95.0332 | 592.802 | 97252.3 | 30952.9 | 1.2326 | 32470 | PASS | PASS | PASS | 592.802 |
| 9 | 16 | 14 | 95.0332 | 602.282 | 97252.3 | 30952.9 | 1.2472 | 32470 | PASS | PASS | PASS | 602.282 |
| 12 | 12 | 10 | 103.869 | 560.48 | 95827 | 42277.1 | 1.3185 | 28930 | PASS | PASS | PASS | 560.48 |
| 12 | 12 | 12 | 103.869 | 569.96 | 95827 | 42277.1 | 1.3334 | 28930 | PASS | PASS | PASS | 569.96 |
| 12 | 12 | 14 | 103.869 | 579.44 | 95827 | 42277.1 | 1.3482 | 28930 | PASS | PASS | PASS | 579.44 |
| 12 | 14 | 10 | 103.869 | 577.791 | 96907.2 | 42277.1 | 1.3306 | 31610 | PASS | PASS | PASS | 577.791 |
| 12 | 14 | 12 | 103.869 | 587.271 | 96907.2 | 42277.1 | 1.3453 | 31610 | PASS | PASS | PASS | 587.271 |
| 12 | 14 | 14 | 103.869 | 596.752 | 96907.2 | 42277.1 | 1.36 | 31610 | PASS | PASS | PASS | 596.752 |
| 12 | 16 | 10 | 103.869 | 595.102 | 97987.5 | 42277.1 | 1.3424 | 34300 | PASS | PASS | PASS | 595.102 |
| 12 | 16 | 12 | 103.869 | 604.583 | 97987.5 | 42277.1 | 1.357 | 34300 | PASS | PASS | PASS | 604.583 |
| 12 | 16 | 14 | 103.869 | 614.063 | 97987.5 | 42277.1 | 1.3715 | 34300 | PASS | PASS | PASS | 614.063 |
| D. Least concrete for S-1 and S-2 together (12 in. clear between lips ties the two) |   |   |   |   |   |   |   |   |   |   |   |   |
| S-1 lip (in) | Largest S-2 north lip (in) | Least S-1 that passes (cf) | with base slab (in) | with flat slab (in) | Least S-2 that passes (cf) | S-2 lips N / S / E / W | with base slab (in) | with flat slab (in) | S-1 + S-2 (cf) | Over the least (cf) | Choice |   |
| 6 | 12 | none | - | - | 465.447 | 12 / 12 / 12 / 12 | 10 | 8 | - | - |   |   |
| 9 | 12 | 561.124 | 12 | 12 | 465.447 | 12 / 12 / 12 / 12 | 10 | 8 | 1026.57 | 0 | LEAST |   |
| 12 | 9 | 560.48 | 12 | 10 | 501.54 | 9 / 12 / 12 / 12 | 10 | 12 | 1062.02 | 35.448 |   |   |
| Revised design on Inputs, S-1 + S-2 (cf) |   |   |   |   |   |   |   |   | 1026.57 |   | PASS |   |
| S-3 passes as drawn at the smallest lip, base slab and flat slab offered, so it cannot be lighter. V-3 at 8 in. passes its stress check with the revised anchor layout (V3\_Stress). |   |   |   |   |   |   |   |   |   |   |   |   |
| S-1 with a 12 in. lip needs slightly less S-1 concrete, but it holds the S-2 north lip to 9 in. S-2 then needs a 12 in. flat slab, because a 12 in. base would make V-1 too heavy for the crane. |   |   |   |   |   |   |   |   |   |   |   |   |
| 8 / 4 / 8 clears the openings and would also pass the crane check at nominal weight, but not at expected scale weight. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Options\_S2**

| Form options: S-2, all 729 combinations |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lips 6, 9 or 12 in. on each side; base 10, 12 or 14 in.; flat slab 8, 10 or 12 in. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| N lip (in) | S lip (in) | E lip (in) | W lip (in) | Base (in) | Flat slab (in) | Base area (sf) | Net volume, S-2 (cf) | Buoyant force at DFE (lb) | Backfill above lip (lb) | FS, perm. | Base width (ft) | V-1 expected (lb) | V-1 crane, with beam | Width check | Result |
| 6 | 6 | 6 | 6 | 10 | 8 | 168.778 | 442.392 | 79473.3 | 13636 | 1.0066 | 10.3333 | 40160 | PASS | PASS | FAIL |
| 6 | 6 | 6 | 6 | 10 | 10 | 168.778 | 462.244 | 80961.7 | 13636 | 1.0248 | 10.3333 | 40160 | PASS | PASS | FAIL |
| 6 | 6 | 6 | 6 | 10 | 12 | 168.778 | 482.095 | 82450 | 13636 | 1.0425 | 10.3333 | 40160 | PASS | PASS | FAIL |
| 6 | 6 | 6 | 6 | 12 | 8 | 168.778 | 470.521 | 81228.6 | 13636 | 1.0368 | 10.3333 | 44480 | FAIL | PASS | FAIL |
| 6 | 6 | 6 | 6 | 12 | 10 | 168.778 | 490.373 | 82717 | 13636 | 1.0541 | 10.3333 | 44480 | FAIL | PASS | FAIL |
| 6 | 6 | 6 | 6 | 12 | 12 | 168.778 | 510.225 | 84205.3 | 13636 | 1.0708 | 10.3333 | 44480 | FAIL | PASS | FAIL |
| 6 | 6 | 6 | 6 | 14 | 8 | 168.778 | 498.651 | 82983.9 | 13636 | 1.0657 | 10.3333 | 48790 | FAIL | PASS | FAIL |
| 6 | 6 | 6 | 6 | 14 | 10 | 168.778 | 518.503 | 84472.3 | 13636 | 1.0821 | 10.3333 | 48790 | FAIL | PASS | FAIL |
| 6 | 6 | 6 | 6 | 14 | 12 | 168.778 | 538.355 | 85960.6 | 13636 | 1.0981 | 10.3333 | 48790 | FAIL | PASS | FAIL |
| 6 | 6 | 6 | 9 | 10 | 8 | 171.361 | 444.545 | 79607.7 | 15008.4 | 1.0262 | 10.3333 | 40490 | PASS | PASS | FAIL |
| 6 | 6 | 6 | 9 | 10 | 10 | 171.361 | 464.396 | 81096 | 15008.4 | 1.044 | 10.3333 | 40490 | PASS | PASS | FAIL |
| 6 | 6 | 6 | 9 | 10 | 12 | 171.361 | 484.248 | 82584.4 | 15008.4 | 1.0613 | 10.3333 | 40490 | PASS | PASS | FAIL |
| 6 | 6 | 6 | 9 | 12 | 8 | 171.361 | 473.105 | 81389.8 | 15008.4 | 1.0563 | 10.3333 | 44870 | FAIL | PASS | FAIL |
| 6 | 6 | 6 | 9 | 12 | 10 | 171.361 | 492.957 | 82878.2 | 15008.4 | 1.0733 | 10.3333 | 44870 | FAIL | PASS | FAIL |
| 6 | 6 | 6 | 9 | 12 | 12 | 171.361 | 512.808 | 84366.5 | 15008.4 | 1.0896 | 10.3333 | 44870 | FAIL | PASS | FAIL |
| 6 | 6 | 6 | 9 | 14 | 8 | 171.361 | 501.665 | 83172 | 15008.4 | 1.0852 | 10.3333 | 49250 | FAIL | PASS | FAIL |
| 6 | 6 | 6 | 9 | 14 | 10 | 171.361 | 521.517 | 84660.3 | 15008.4 | 1.1013 | 10.3333 | 49250 | FAIL | PASS | FAIL |
| 6 | 6 | 6 | 9 | 14 | 12 | 171.361 | 541.369 | 86148.7 | 15008.4 | 1.1168 | 10.3333 | 49250 | FAIL | PASS | FAIL |
| 6 | 6 | 6 | 12 | 10 | 8 | 173.944 | 446.697 | 79742 | 16380.9 | 1.0457 | 10.3333 | 40820 | PASS | PASS | FAIL |
| 6 | 6 | 6 | 12 | 10 | 10 | 173.944 | 466.549 | 81230.4 | 16380.9 | 1.0632 | 10.3333 | 40820 | PASS | PASS | FAIL |
| 6 | 6 | 6 | 12 | 10 | 12 | 173.944 | 486.401 | 82718.7 | 16380.9 | 1.0801 | 10.3333 | 40820 | PASS | PASS | FAIL |
| 6 | 6 | 6 | 12 | 12 | 8 | 173.944 | 475.688 | 81551 | 16380.9 | 1.0758 | 10.3333 | 45270 | FAIL | PASS | FAIL |
| 6 | 6 | 6 | 12 | 12 | 10 | 173.944 | 495.54 | 83039.4 | 16380.9 | 1.0924 | 10.3333 | 45270 | FAIL | PASS | FAIL |
| 6 | 6 | 6 | 12 | 12 | 12 | 173.944 | 515.392 | 84527.7 | 16380.9 | 1.1084 | 10.3333 | 45270 | FAIL | PASS | FAIL |
| 6 | 6 | 6 | 12 | 14 | 8 | 173.944 | 504.679 | 83360 | 16380.9 | 1.1046 | 10.3333 | 49710 | FAIL | PASS | FAIL |
| 6 | 6 | 6 | 12 | 14 | 10 | 173.944 | 524.531 | 84848.4 | 16380.9 | 1.1204 | 10.3333 | 49710 | FAIL | PASS | FAIL |
| 6 | 6 | 6 | 12 | 14 | 12 | 173.944 | 544.383 | 86336.8 | 16380.9 | 1.1355 | 10.3333 | 49710 | FAIL | PASS | FAIL |
| 6 | 6 | 9 | 6 | 10 | 8 | 171.361 | 444.545 | 79607.7 | 15008.4 | 1.0262 | 10.3333 | 40490 | PASS | PASS | FAIL |
| 6 | 6 | 9 | 6 | 10 | 10 | 171.361 | 464.396 | 81096 | 15008.4 | 1.044 | 10.3333 | 40490 | PASS | PASS | FAIL |
| 6 | 6 | 9 | 6 | 10 | 12 | 171.361 | 484.248 | 82584.4 | 15008.4 | 1.0613 | 10.3333 | 40490 | PASS | PASS | FAIL |
| 6 | 6 | 9 | 6 | 12 | 8 | 171.361 | 473.105 | 81389.8 | 15008.4 | 1.0563 | 10.3333 | 44870 | FAIL | PASS | FAIL |
| 6 | 6 | 9 | 6 | 12 | 10 | 171.361 | 492.957 | 82878.2 | 15008.4 | 1.0733 | 10.3333 | 44870 | FAIL | PASS | FAIL |
| 6 | 6 | 9 | 6 | 12 | 12 | 171.361 | 512.808 | 84366.5 | 15008.4 | 1.0896 | 10.3333 | 44870 | FAIL | PASS | FAIL |
| 6 | 6 | 9 | 6 | 14 | 8 | 171.361 | 501.665 | 83172 | 15008.4 | 1.0852 | 10.3333 | 49250 | FAIL | PASS | FAIL |
| 6 | 6 | 9 | 6 | 14 | 10 | 171.361 | 521.517 | 84660.3 | 15008.4 | 1.1013 | 10.3333 | 49250 | FAIL | PASS | FAIL |
| 6 | 6 | 9 | 6 | 14 | 12 | 171.361 | 541.369 | 86148.7 | 15008.4 | 1.1168 | 10.3333 | 49250 | FAIL | PASS | FAIL |
| 6 | 6 | 9 | 9 | 10 | 8 | 173.944 | 446.697 | 79742 | 16380.9 | 1.0457 | 10.3333 | 40820 | PASS | PASS | FAIL |
| 6 | 6 | 9 | 9 | 10 | 10 | 173.944 | 466.549 | 81230.4 | 16380.9 | 1.0632 | 10.3333 | 40820 | PASS | PASS | FAIL |
| 6 | 6 | 9 | 9 | 10 | 12 | 173.944 | 486.401 | 82718.7 | 16380.9 | 1.0801 | 10.3333 | 40820 | PASS | PASS | FAIL |
| 6 | 6 | 9 | 9 | 12 | 8 | 173.944 | 475.688 | 81551 | 16380.9 | 1.0758 | 10.3333 | 45270 | FAIL | PASS | FAIL |
| 6 | 6 | 9 | 9 | 12 | 10 | 173.944 | 495.54 | 83039.4 | 16380.9 | 1.0924 | 10.3333 | 45270 | FAIL | PASS | FAIL |
| 6 | 6 | 9 | 9 | 12 | 12 | 173.944 | 515.392 | 84527.7 | 16380.9 | 1.1084 | 10.3333 | 45270 | FAIL | PASS | FAIL |
| 6 | 6 | 9 | 9 | 14 | 8 | 173.944 | 504.679 | 83360 | 16380.9 | 1.1046 | 10.3333 | 49710 | FAIL | PASS | FAIL |
| 6 | 6 | 9 | 9 | 14 | 10 | 173.944 | 524.531 | 84848.4 | 16380.9 | 1.1204 | 10.3333 | 49710 | FAIL | PASS | FAIL |
| 6 | 6 | 9 | 9 | 14 | 12 | 173.944 | 544.383 | 86336.8 | 16380.9 | 1.1355 | 10.3333 | 49710 | FAIL | PASS | FAIL |
| 6 | 6 | 9 | 12 | 10 | 8 | 176.528 | 448.85 | 79876.3 | 17753.3 | 1.0652 | 10.3333 | 41150 | PASS | PASS | FAIL |
| 6 | 6 | 9 | 12 | 10 | 10 | 176.528 | 468.702 | 81364.7 | 17753.3 | 1.0823 | 10.3333 | 41150 | PASS | PASS | FAIL |
| 6 | 6 | 9 | 12 | 10 | 12 | 176.528 | 488.554 | 82853 | 17753.3 | 1.0988 | 10.3333 | 41150 | PASS | PASS | FAIL |
| 6 | 6 | 9 | 12 | 12 | 8 | 176.528 | 478.271 | 81712.2 | 17753.3 | 1.0952 | 10.3333 | 45660 | FAIL | PASS | FAIL |
| 6 | 6 | 9 | 12 | 12 | 10 | 176.528 | 498.123 | 83200.6 | 17753.3 | 1.1114 | 10.3333 | 45660 | FAIL | PASS | FAIL |
| 6 | 6 | 9 | 12 | 12 | 12 | 176.528 | 517.975 | 84688.9 | 17753.3 | 1.1271 | 10.3333 | 45660 | FAIL | PASS | FAIL |
| 6 | 6 | 9 | 12 | 14 | 8 | 176.528 | 507.693 | 83548.1 | 17753.3 | 1.124 | 10.3333 | 50170 | FAIL | PASS | FAIL |
| 6 | 6 | 9 | 12 | 14 | 10 | 176.528 | 527.544 | 85036.5 | 17753.3 | 1.1393 | 10.3333 | 50170 | FAIL | PASS | FAIL |
| 6 | 6 | 9 | 12 | 14 | 12 | 176.528 | 547.396 | 86524.8 | 17753.3 | 1.1542 | 10.3333 | 50170 | FAIL | PASS | FAIL |
| 6 | 6 | 12 | 6 | 10 | 8 | 173.944 | 446.697 | 79742 | 16380.9 | 1.0457 | 10.3333 | 40820 | PASS | PASS | FAIL |
| 6 | 6 | 12 | 6 | 10 | 10 | 173.944 | 466.549 | 81230.4 | 16380.9 | 1.0632 | 10.3333 | 40820 | PASS | PASS | FAIL |
| 6 | 6 | 12 | 6 | 10 | 12 | 173.944 | 486.401 | 82718.7 | 16380.9 | 1.0801 | 10.3333 | 40820 | PASS | PASS | FAIL |

… (672 more rows and more columns in the original file)

… (3 more sheets in the original file: Water, ScaleLog, PieceTable)
