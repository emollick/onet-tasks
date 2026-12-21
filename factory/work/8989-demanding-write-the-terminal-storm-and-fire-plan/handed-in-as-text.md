# What the team of AIs handed in, as text

[Back](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Cramp\_Point\_Storm\_Plan\_Workbook.xlsx

[Open the file](output/Cramp_Point_Storm_Plan_Workbook.xlsx) · Excel workbook, 235 KB

**Sheet: Summary**

| Storm plan workbook: results and checks |   |   |   |
|---|---|---|---|
| Everything on this page is calculated. Change the yellow cells on the other sheets and this page follows. |   |   |   |
| FULL PLAN, cargo list included. Count back from the river reaching 10.0. |   |   |   |
| Cargo, declared value | Shed 1 and W2 | Bay 3D | Note |
| On site, November 13 | 32,069,507.90 | 615764 | Rest of Warehouse 3 stays where it is, dry |
| Moved to safety | 22,320,413.73 | 615764 | Warehouse 3 Bays 3A to 3C, and two vans for the ferrosilicon |
| Left, not hurt (metal, stone, or floor stays dry) | 1,386,740.80 | 0 | Aluminium, zinc, granite |
| Left and counted as lost | 8,362,353.38 | 0 | Low value for the time and floor it would take |
| Lost if nothing moves | 30,682,767.10 | 615764 | Cargo water can hurt, on a floor that goes under at this crest |
| Share of river building value moved | 0.696 |   |   |
| Value under the Warehouse 3 roof when the gate closes | 29,324,344.48 |   | One building, no walls between bays |
| Time and people | Result |   | Note |
| Operator hours for cargo | 438.406 |   | 17 operators, after yard jobs |
| Operator hours on the move list | 415.784 |   |   |
| Spare operator hours | 22.6214 |   | About 5%. If we run late, the last lots on the list stay. |
| Notice before the zero hour, hours | 41.7581 |   | From the watch to the gate closing, or to 30 mph wind if the street stays dry |
| Gate closes, storm hour | 58.7581 |   | River at 10.0 on the gauge |
| River crest, ft gauge | 14.5 |   |   |
| Checks | Result |   |   |
| Move list fits the hours | OK |   |   |
| Open floor in 3A, 3B, 3C | OK |   |   |
| Nothing water can hurt goes to 3D | OK |   |   |
| Every lot passes its own check | OK |   |   |
| All river building lots are on the Lot plan | OK |   |   |
| Quoted 2027 items within budget | OK |   | Quoted items only. Generators, ballast diesel, heaters and a yard tractor have no price yet and would exceed it. |
| Units: plan equals stock list | OK |   |   |
| Crew list shows every lot that moves | OK |   |   |
| Of which operator hours re-spotting pulp off the block walls | 7.4667 |   |   |
| By cargo: Shed 1 and Warehouse 2 | Moved \$ | Left \$ | Dollars per operator hour, range |
| Cocoa | 13,242,323.50 | 0 | \$91,316 to \$144,878 |
| Pharma insert | 3,881,617.85 | 0 | \$31,564 to \$52,324 |
| Coated web | 3,818,716.38 | 756577 | \$20,426 to \$31,584 |
| Linerboard | 1,307,107.80 | 3,979,375.80 | \$17,077 to \$28,974 |
| Directory | 0 | 1,149,594.23 | \$12,921 to \$22,881 |
| Tissue | 0 | 593427 | \$14,474 to \$23,157 |
| Pulp | 0 | 1,883,379.30 | \$13,142 to \$21,335 |
| Ferrosilicon | 70648.2 | 0 | \$23,549 |
| Aluminium | 0 | 869130 | \$15,451 to \$15,451 |
| Zinc | 0 | 447086 | \$36,250 |
| Granite | 0 | 70525 | \$40,300 |
| Total | 22,320,413.73 | 9,749,094.18 |   |
| Sheets |   |   |   |
| Inputs | Headcount, clock and datum. How to re-run is at the bottom. |   |   |
| Storm | Hourly water and wind |   |   |
| Timeline | Key times, counted from the zero hour |   |   |
| Elevations | What floods at each gauge reading |   |   |
| Crew | Operator hours |   |   |
| Limits | Posted storage limits, rates, open floor, bay check |   |   |
| Stock | WMS export |   |   |
| Lot plan | Every lot: move or stay, where, how high, hours, order |   |   |
| Crew list | The sheet to print and hand to the crews. Fills itself from Lot plan. |   |   |
| Notice | What we save with less notice or fewer people |   |   |
| Fire water | Which pump serves which bay |   |   |
| Wind | Roof and doors |   |   |
| W2 planks | Wall and floor check |   |   |
| Tank | Flotation |   |   |
| Budget 2027 | What we buy, when, and what depends on what |   |   |
| Assumptions | What was assumed |   |   |

**Sheet: Inputs**

| Inputs for the day |   |   |   |
|---|---|---|---|
| Yellow cells with blue type are the only cells to change. Black cells calculate. |   |   |   |
| Item | Value | Unit | Source or note |
| Operators per shift | 17 | people | T. Crawford 11/13/2026. Was 24 in Rev 3. Put in tonight's real headcount. |
| Trucks running | 21 | trucks | T. Crawford 11/13/2026. More trucks than people, so people set the limit. |
| Shift length | 12 | hours | Section 14.3, two shifts round the clock |
| Productive hours per operator per shift | 10 | hours | Section 14.3 |
| Hours from plan start to first load | 4 | hours | Section 14.3 |
| Closing time: last load to gate | 3 | hours | Section 14.3. Trucks, chargers and propane to upper yard, lock up, head count |
| Yard gang (kept off cargo until yard jobs are done) | 5 | people | Assumed. The largest yard job needs 5. Everyone else starts on cargo. |
| Wind that stops outdoor handling | 30 | mph sustained | Section 14.3 |
| Tropical storm force wind | 39 | mph sustained | National Weather Service definition |
| Watch lead time before tropical storm wind | 48 | hours | NWS standard lead time |
| Warning lead time before tropical storm wind | 36 | hours | NWS standard lead time |
| Hour the plan starts, if you want to set it |   | storm hour | Leave blank for the design storm (uses the watch). For a winter storm or any real event, enter the hour the watch, warning or flood notice was posted. |
| Clock time of storm hour 0 |   | date and time | Leave blank for the design storm. In a real event enter it, for example 1/14/2027 6:00, and the Timeline sheet shows clock times. |
| Hurricane, tropical storm or storm surge watch or warning posted? | yes | yes or no | Yes starts the full plan at any forecast crest. No means a flood or coastal flood watch only, and the crest decides. |
| City Datum to NAVD 88 | 4.63 | ft | Survey S-1 note 4 |
| NAVD 88 to Philadelphia tide gauge (MLLW) | 3.3 | ft | Survey S-1 note 5 |
| Low point of Cramp Street, City Datum | 2.07 | ft | Survey S-1, at the railroad overhead |
| Gauge reading that closes the gate | 10 | ft gauge | Water reaches the pavement under the railroad. Only way in or out. |
| Gauge reading at which PECO should have the service dead | 11 | ft gauge | Set 0.9 ft below the lowest live parts in MS-1 (11.90). PECO agreement needed. |
| Floor allowance on stack footprint | 0.1 |   | Appendix 14-A |
| Re-spot rate, same building | 30 | units/op-hr | Appendix 14-A |
| Heavyweight roll paper at or above | 97.6 | g/m2 | 20 lb per 1,000 sq ft, NFPA 13 roll paper classes |
| Mediumweight roll paper at or above | 48.8 | g/m2 | 10 lb per 1,000 sq ft. Below this is lightweight, protected as tissue. |
| Margin below the Warehouse 2 floor at which cargo starts to move | 0.5 | ft | Start the cargo list when the high-end forecast crest is 10.6 or more (Warehouse 2 floor goes under at 11.1). Judgment, not a measured forecast error. |
| Skip Shed 1 lots when the forecast crest is below | 11.3 | ft gauge | Shed 1 floor goes under at 11.8, less the same margin. Below this, Shed 1 stays dry and Warehouse 2 needs the hours. |
| Skip Bay 3D lots when the forecast crest is below | 13 | ft gauge | Bay 3D floor goes under at 13.9. Judgment. |
| Jobs the operators do besides cargo |   |   |   |
| Job | People | Hours each | Operator hours and note |
| Harbor crane: boom down, pin and chock | 4 | 3 | 12 operator hours. Section 14.4 |
| Idle pallets and dunnage into empty vans, upper yard | 3 | 4 | 12 operator hours. Section 14.4 hours. Place changed: not inside Warehouse 3. |
| Empty containers: unstack to one high in upper yard, lash | 5 | 6 | 30 operator hours. Section 14.4 |
| Leave the empty containers to last? | no | yes or no | Yes under 24 hours' notice, unless gusts over 60 mph are forecast. This storm: 42 hours' notice, peak gust 100 mph. |
| Total operator hours taken from cargo | 54 | op-hr | Taken in full off productive hours, which is the cautious way to count it. |
| How to re-run this for a real storm |   |   |   |
| 1. Stock sheet: paste the new WMS export over the old one, starting at A1. Keep the same columns and clear any old rows below it. Column S then marks every lot that is not yet on the Lot plan with ADD. |   |   |   |
| 2. Limits sheet: update the open floor in 3A, 3B and 3C after you walk it. |   |   |   |
| 3. Storm sheet: replace the hourly water level and wind with the Weather Service forecast for the Philadelphia gauge. Use the high end of the range. Read the forecast low temperature too. At 32 F or lower, call Samir and Kyle: see Freezing in Section 5 of the plan. |   |   |   |
| 4. This sheet: enter tonight's headcount, the hour of the notice, the clock time of hour 0, whether a hurricane, tropical storm or surge watch is posted, and whether the containers are left to last. |   |   |   |
| 5. Lot plan: overtype lots marked NOT IN STOCK with the ones marked ADD. A commodity we have not handled before needs a line in Limits, table A. Then for each lot choose MOVE, RESPOT or STAY, the bay, and the order. Highest dollars per operator hour first. The sheet works out stack height, floor, … |   |   |   |
| 6. Dry floors: if the forecast crest is below 11.3, set the Shed 1 lots to STAY and leave their order numbers in place. Below 13.0, do the same for the Bay 3D lots. Look again at every forecast, and set them back to MOVE if the crest rises. The Check column on the Lot plan flags both cases. If that … |   |   |   |
| 7. Summary: every check should say OK before you hand Tyrone the list. Read the red line at the top: it says which plan this forecast calls for. With short notice, LATE and LOOK AT LOT PLAN are expected if the Lot plan flags only OUT OF TIME or PART ONLY: the crews stop at the last load. |   |   |   |
| 8. Crew list: print it on letter paper and hand it to Tyrone. It fills itself from the Lot plan, in order. Print it again after every re-run. |   |   |   |

**Sheet: Lot plan**

| Lot plan: every lot in Shed 1, Warehouse 2 and Bay 3D |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sorted in the order the work is done, then the lots that stay. Yellow columns are choices; the rest calculates. To add a lot, type its number in the next empty row. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | Totals |   |   |   |   | 10676 | 19813.3 | 32,685,271.40 |   | 5572 |   |   |   |
| Order | Action | Lot | Commodity | Class | Storage group | Now in | Bay | Units | Tons | Declared \$ | Goes to | Units moving | Units left behind | 2nd bay | Units to 2nd bay |
| 1 | MOVE | CP26-2945 | Ferrosilicon 75% lump 10-50 mm, big bags on pallet | Ferrosilicon | Water-reactive | W2-17C | W2 | 36 | 39.69 | 70648.2 | VAN | 36 |   |   |   |
| 2 | MOVE | CP26-2140 | Cocoa beans, 20 jute bags on pallet | Cocoa | Cocoa, palletized | W2-08A | W2 | 108 | 154.98 | 977924 | 3C | 108 |   |   |   |
| 3 | MOVE | CP26-2753 | Cocoa beans, 20 jute bags on pallet | Cocoa | Cocoa, palletized | W2-12A | W2 | 149 | 213.815 | 1,310,685.95 | 3C | 149 |   |   |   |
| 4 | MOVE | CP26-2736 | Cocoa beans, 20 jute bags on pallet | Cocoa | Cocoa, palletized | W2-10A | W2 | 187 | 268.345 | 1,584,577.23 | 3C | 187 |   |   |   |
| 5 | MOVE | CP26-2515 | Cocoa beans, 20 jute bags on pallet | Cocoa | Cocoa, palletized | W2-22B | W2 | 122 | 175.07 | 1,032,037.65 | 3C | 122 |   |   |   |
| 6 | MOVE | CP26-2565 | Cocoa beans, 20 jute bags on pallet | Cocoa | Cocoa, palletized | W2-09B | W2 | 238 | 341.53 | 2,008,196.40 | 3C | 238 |   |   |   |
| 7 | MOVE | CP26-2641 | Cocoa beans, 20 jute bags on pallet | Cocoa | Cocoa, palletized | S1-C07 | S1 | 224 | 321.44 | 2,110,253.60 | 3C | 224 |   |   |   |
| 8 | MOVE | CP26-2820 | Cocoa beans, 20 jute bags on pallet | Cocoa | Cocoa, palletized | S1-A07 | S1 | 125 | 179.375 | 1,122,887.50 | 3B | 125 |   |   |   |
| 9 | MOVE | CP26-2739 | Cocoa beans, 20 jute bags on pallet | Cocoa | Cocoa, palletized | S1-B07 | S1 | 163 | 233.905 | 1,402,260.48 | 3B | 163 |   |   |   |
| 10 | MOVE | CP26-2486 | Cocoa beans, 20 jute bags on pallet | Cocoa | Cocoa, palletized | S1-A06 | S1 | 204 | 292.74 | 1,693,500.90 | 3B | 204 |   |   |   |
| 11 | MOVE | CP26-2749 | Pharma insert paper rolls, on end | Pharma insert | Light roll | W2-15A | W2 | 146 | 158.41 | 509288 | 3B | 146 |   |   |   |
| 12 | MOVE | CP26-2908 | Pharma insert paper rolls, on end | Pharma insert | Light roll | W2-21B | W2 | 112 | 117.6 | 375732 | 3B | 112 |   |   |   |
| 13 | MOVE | CP26-2938 | Pharma insert paper rolls, on end | Pharma insert | Light roll | W2-19A | W2 | 190 | 199.5 | 615458 | 3B | 190 |   |   |   |
| 14 | MOVE | CP26-2368 | Pharma insert paper rolls, on end | Pharma insert | Light roll | W2-04B | W2 | 122 | 129.93 | 389790 | 3B | 122 |   |   |   |
| 15 | MOVE | CP26-2714 | Pharma insert paper rolls, on end | Pharma insert | Light roll | W2-05A | W2 | 176 | 190.96 | 552829 | 3B | 176 |   |   |   |
| 16 | MOVE | CP26-2763 | Pharma insert paper rolls, on end | Pharma insert | Light roll | W2-23B | W2 | 81 | 82.62 | 251991 | 3B | 81 |   |   |   |
| 17 | MOVE | CP26-2594 | Coated web offset rolls, on end | Coated web | Medium roll | W3-D01 | 3D | 164 | 322.26 | 375433 | 3A | 164 |   |   |   |
| 18 | MOVE | CP26-2664 | Kraft linerboard rolls, on end | Linerboard | Heavy roll | W3-D02 | 3D | 118 | 329.22 | 240331 | 3A | 118 |   |   |   |
| 19 | RESPOT | CP26-2362 | Bleached softwood pulp, 8-bale units | Pulp | Baled pulp | W2-01A | W2 | 122 | 270.84 | 203130 | W2 | 122 |   |   |   |
| 20 | RESPOT | CP26-2213 | Bleached softwood pulp, 8-bale units | Pulp | Baled pulp | W2-24A | W2 | 102 | 228.48 | 180499 | W2 | 102 |   |   |   |
| 21 | MOVE | CP26-2795 | Pharma insert paper rolls, on end | Pharma insert | Light roll | S1-B04 | S1 | 98 | 102.9 | 331338 | 3B | 98 |   |   |   |
| 22 | MOVE | CP26-2265 | Pharma insert paper rolls, on end | Pharma insert | Light roll | S1-B02 | S1 | 108 | 112.32 | 362794 | 3B | 108 |   |   |   |
| 23 | MOVE | CP26-2850 | Pharma insert paper rolls, on end | Pharma insert | Light roll | S1-B05 | S1 | 156 | 162.24 | 492398 | 3B | 156 |   |   |   |
| 24 | MOVE | CP26-2133 | Coated web offset rolls, on end | Coated web | Medium roll | W2-02A | W2 | 129 | 247.68 | 291024 | 3A | 129 |   |   |   |
| 25 | MOVE | CP26-2179 | Coated web offset rolls, on end | Coated web | Medium roll | W2-06A | W2 | 183 | 356.85 | 408593 | 3A | 183 |   |   |   |
| 26 | MOVE | CP26-2608 | Coated web offset rolls, on end | Coated web | Medium roll | W2-17B | W2 | 153 | 298.35 | 340119 | 3A | 153 |   |   |   |
| 27 | MOVE | CP26-2940 | Coated web offset rolls, on end | Coated web | Medium roll | W2-06B | W2 | 261 | 508.95 | 580203 | 3A | 261 |   |   |   |
| 28 | MOVE | CP26-2106 | Coated web offset rolls, on end | Coated web | Medium roll | W2-15B | W2 | 241 | 473.565 | 532761 | 3A | 241 |   |   |   |
| 29 | MOVE | CP26-2964 | Coated web offset rolls, on end | Coated web | Medium roll | W2-18A | W2 | 204 | 397.8 | 447525 | 3A | 204 |   |   |   |
| 30 | MOVE | CP26-2253 | Kraft linerboard rolls, on end | Linerboard | Heavy roll | W2-05B | W2 | 224 | 635.04 | 463579 | 3A | 224 |   |   |   |
| 31 | MOVE | CP26-2970 | Kraft linerboard rolls, on end | Linerboard | Heavy roll | W2-22A | W2 | 265 | 739.35 | 532332 | 3A | 265 |   |   |   |
| 32 | MOVE | CP26-2541 | Kraft linerboard rolls, on end | Linerboard | Heavy roll | W2-19B | W2 | 156 | 435.24 | 311197 | 3A | 156 |   |   |   |
| 33 | MOVE | CP26-2755 | Coated web offset rolls, on end | Coated web | Medium roll | S1-B08 | S1 | 231 | 450.45 | 563062 | 3A | 231 |   |   |   |
| 34 | MOVE | CP26-2408 | Coated web offset rolls, on end | Coated web | Medium roll | S1-B10 | S1 | 166 | 322.04 | 397719 | 3A | 166 |   |   |   |
| 35 | MOVE | CP26-2809 | Coated web offset rolls, on end | Coated web | Medium roll | S1-B11 | S1 | 108 | 209.52 | 257710 | 3A | 108 |   |   |   |
|   | STAY | CP26-2971 | Kraft linerboard rolls, on end | Linerboard | Heavy roll | W2-11A | W2 | 346 | 973.99 | 662313 | W2 | 0 |   |   |   |
|   | STAY | CP26-2561 | Kraft linerboard rolls, on end | Linerboard | Heavy roll | W2-17A | W2 | 200 | 560 | 375200 | W2 | 0 |   |   |   |
|   | STAY | CP26-2855 | Tissue parent rolls, on end | Tissue | Tissue | W2-03A | W2 | 95 | 73.625 | 122218 | W2 | 0 |   |   |   |
|   | STAY | CP26-2904 | Directory/catalog paper rolls, on end | Directory | Light roll | W2-14B | W2 | 214 | 248.24 | 326436 | W2 | 0 |   |   |   |
|   | STAY | CP26-2927 | Tissue parent rolls, on end | Tissue | Tissue | W2-03B | W2 | 119 | 88.06 | 151023 | W2 | 0 |   |   |   |
|   | STAY | CP26-2105 | Bleached softwood pulp, 8-bale units | Pulp | Baled pulp | W2-09A | W2 | 142 | 311.69 | 252469 | W2 | 0 |   |   |   |
|   | STAY | CP26-2867 | Bleached softwood pulp, 8-bale units | Pulp | Baled pulp | W2-20B | W2 | 183 | 401.685 | 321348 | W2 | 0 |   |   |   |
|   | STAY | CP26-2230 | Directory/catalog paper rolls, on end | Directory | Light roll | W2-07A | W2 | 166 | 186.75 | 231570 | W2 | 0 |   |   |   |
|   | STAY | CP26-2149 | Bleached softwood pulp, 8-bale units | Pulp | Baled pulp | W2-20A | W2 | 163 | 361.86 | 280442 | W2 | 0 |   |   |   |
|   | STAY | CP26-2485 | Tissue parent rolls, on end | Tissue | Tissue | W2-16B | W2 | 74 | 52.54 | 83013.2 | W2 | 0 |   |   |   |
|   | STAY | CP26-2646 | Directory/catalog paper rolls, on end | Directory | Light roll | W2-23A | W2 | 125 | 136.875 | 166303 | W2 | 0 |   |   |   |
|   | STAY | CP26-2900 | Bleached softwood pulp, 8-bale units | Pulp | Baled pulp | W2-08B | W2 | 132 | 287.1 | 211018 | W2 | 0 |   |   |   |
|   | STAY | CP26-2279 | SHG zinc jumbo ingots | Zinc | Metal and stone | W2-11C | W2 | 148 | 163.17 | 447086 | W2 | 0 |   |   |   |
|   | STAY | CP26-2914 | Coated web offset rolls, on end | Coated web | Medium roll | S1-A08 | S1 | 142 | 276.9 | 325358 | S1 | 0 |   |   |   |
|   | STAY | CP26-2838 | Coated web offset rolls, on end | Coated web | Medium roll | S1-A04 | S1 | 190 | 373.35 | 431219 | S1 | 0 |   |   |   |
|   | STAY | CP26-2189 | Kraft linerboard rolls, on end | Linerboard | Heavy roll | S1-B15 | S1 | 251 | 706.565 | 536989 | S1 | 0 |   |   |   |
|   | STAY | CP26-2943 | Kraft linerboard rolls, on end | Linerboard | Heavy roll | S1-C05 | S1 | 360 | 1008 | 756000 | S1 | 0 |   |   |   |
|   | STAY | CP26-2977 | Kraft linerboard rolls, on end | Linerboard | Heavy roll | S1-B14 | S1 | 299 | 828.23 | 617031 | S1 | 0 |   |   |   |
|   | STAY | CP26-2469 | Kraft linerboard rolls, on end | Linerboard | Heavy roll | S1-B03 | S1 | 149 | 417.2 | 306642 | S1 | 0 |   |   |   |
|   | STAY | CP26-2162 | Kraft linerboard rolls, on end | Linerboard | Heavy roll | S1-C13 | S1 | 210 | 581.7 | 415916 | S1 | 0 |   |   |   |
|   | STAY | CP26-2629 | Kraft linerboard rolls, on end | Linerboard | Heavy roll | S1-C14 | S1 | 163 | 451.51 | 309284 | S1 | 0 |   |   |   |

… (64 more rows and more columns in the original file)

**Sheet: Crew list**

| Crew list |   |   | FERROSILICON VANS: 2 trucks only, 18 bags a van. Park them 50 ft from Warehouse 3, trucks and propane. |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Work top to bottom. Stop at the last-load hour, even if the list is not done. |   |   |   |   |   |   |   |   |   |   |   |
| Last load: storm hour 55.8     Gate closes: storm hour 58.8 |   |   |   |   |   |   |   |   |   |   |   |
| Done early? First extra: CP26-2914, 92 of 142 units, S1-A08 to 3A, 4 high. |   |   |   |   |   |   |   |   |   | Not printed |   |
| No. | Lot | Cargo | From | Units | To | High | Finish by | Note | Done | Every lot that moves is on the list | OK |
| 1 | CP26-2945 | Ferrosilicon | W2-17C | 36 | van | 1 | 36.0 h to go | 18 a van. Park 50 ft clear |   |   |   |
| 2 | CP26-2140 | Cocoa | W2-08A | 108 | 3C | 2 | 36.8 h to go |   |   |   |   |
| 3 | CP26-2753 | Cocoa | W2-12A | 149 | 3C | 2 | 35.9 h to go |   |   | First extra if crews run ahead |   |
| 4 | CP26-2736 | Cocoa | W2-10A | 187 | 3C | 2 | 34.7 h to go |   |   | Lot (from the ones that stay) | CP26-2914 |
| 5 | CP26-2515 | Cocoa | W2-22B | 122 | 3C | 2 | 33.9 h to go |   |   | Bay | 3A |
| 6 | CP26-2565 | Cocoa | W2-09B | 238 | 3C | 2 | 32.4 h to go |   |   | Units not already moving | 142 |
| 7 | CP26-2641 | Cocoa | S1-C07 | 224 | 3C | 2 | 30.4 h to go |   |   | Units that fit the spare floor and spare hours | 92 |
| 8 | CP26-2820 | Cocoa | S1-A07 | 125 | 3B | 3 | 29.3 h to go |   |   | Now in | S1-A08 |
| 9 | CP26-2739 | Cocoa | S1-B07 | 163 | 3B | 3 | 27.8 h to go |   |   | Units high | 4 |
| 10 | CP26-2486 | Cocoa | S1-A06 | 204 | 3B | 3 | 25.9 h to go |   |   | Operator hours it takes | 10.2222 |
| 11 | CP26-2749 | Pharma insert | W2-15A | 146 | 3B | 3 | 25.0 h to go |   |   | Declared value saved, \$ | 210795 |
| 12 | CP26-2908 | Pharma insert | W2-21B | 112 | 3B | 3 | 24.4 h to go |   |   |   |   |
| 13 | CP26-2938 | Pharma insert | W2-19A | 190 | 3B | 3 | 23.5 h to go |   |   |   |   |
| 14 | CP26-2368 | Pharma insert | W2-04B | 122 | 3B | 3 | 22.9 h to go |   |   |   |   |
| 15 | CP26-2714 | Pharma insert | W2-05A | 176 | 3B | 3 | 22.1 h to go |   |   |   |   |
| 16 | CP26-2763 | Pharma insert | W2-23B | 81 | 3B | 3 | 21.7 h to go |   |   |   |   |
| 17 | CP26-2594 | Coated web | W3-D01 | 164 | 3A | 4 | 21.2 h to go |   |   |   |   |
| 18 | CP26-2664 | Linerboard | W3-D02 | 118 | 3A | 4 | 20.8 h to go |   |   |   |   |
| 19 | CP26-2362 | Pulp | W2-01A | 122 | off wall |   | 20.5 h to go | Shift 24 in off wall |   |   |   |
| 20 | CP26-2213 | Pulp | W2-24A | 102 | off wall |   | 20.3 h to go | Shift 24 in off wall |   |   |   |
| 21 | CP26-2795 | Pharma insert | S1-B04 | 98 | 3B | 3 | 19.6 h to go |   |   |   |   |
| 22 | CP26-2265 | Pharma insert | S1-B02 | 108 | 3B | 3 | 18.8 h to go |   |   |   |   |
| 23 | CP26-2850 | Pharma insert | S1-B05 | 156 | 3B | 3 | 17.7 h to go |   |   |   |   |
| 24 | CP26-2133 | Coated web | W2-02A | 129 | 3A | 4 | 17.1 h to go |   |   |   |   |
| 25 | CP26-2179 | Coated web | W2-06A | 183 | 3A | 4 | 16.1 h to go |   |   |   |   |
| 26 | CP26-2608 | Coated web | W2-17B | 153 | 3A | 4 | 15.4 h to go |   |   |   |   |
| 27 | CP26-2940 | Coated web | W2-06B | 261 | 3A | 4 | 14.1 h to go |   |   |   |   |
| 28 | CP26-2106 | Coated web | W2-15B | 241 | 3A | 4 | 12.8 h to go |   |   |   |   |
| 29 | CP26-2964 | Coated web | W2-18A | 204 | 3A | 4 | 11.8 h to go |   |   |   |   |
| 30 | CP26-2253 | Linerboard | W2-05B | 224 | 3A | 4 | 10.7 h to go |   |   |   |   |
| 31 | CP26-2970 | Linerboard | W2-22A | 265 | 3A | 4 | 9.3 h to go |   |   |   |   |
| 32 | CP26-2541 | Linerboard | W2-19B | 156 | 3A | 4 | 8.6 h to go |   |   |   |   |
| 33 | CP26-2755 | Coated web | S1-B08 | 231 | 3A | 4 | 6.7 h to go |   |   |   |   |
| 34 | CP26-2408 | Coated web | S1-B10 | 166 | 3A | 4 | 5.4 h to go |   |   |   |   |
| 35 | CP26-2809 | Coated web | S1-B11 | 108 | 3A | 4 | 4.6 h to go |   |   |   |   |

**Sheet: Limits**

| Storage limits, rates and open floor |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Posted limits from Delaware Valley Sprinkler report 26-3390. Rates and stability limits from Appendix 14-A. |   |   |   |   |   |   |   |   |
| A. Cargo classes |   |   |   |   |   |   |   |   |
| First word of commodity | Class | Storage group (not rolls) | Units high, stability | Shed 1 to W3, per op-hr | W2 to W3, per op-hr | Between W3 bays, per op-hr | Hurt by water? 1 = yes | Roll paper? 1 = yes |
| Cocoa | Cocoa | Cocoa, palletized | 3 | 11 | 16 | 25 | 1 | 0 |
| Pharma | Pharma insert |   | 5 | 10 | 15 | 24 | 1 | 1 |
| Coated | Coated web |   | 5 | 9 | 14 | 22 | 1 | 1 |
| Kraft | Linerboard |   | 4 | 9 | 14 | 22 | 1 | 1 |
| Directory/catalog | Directory |   | 5 | 10 | 15 | 24 | 1 | 1 |
| Tissue | Tissue | Tissue | 3 | 12 | 18 | 26 | 1 | 1 |
| Bleached | Pulp | Baled pulp | 5 | 8 | 12 | 20 | 1 | 0 |
| Ferrosilicon | Ferrosilicon | Water-reactive | 1 | 8 | 12 | 20 | 1 | 0 |
| Aluminium | Aluminium | Metal and stone | as found | 8 | 12 | 20 | 0 | 0 |
| SHG | Zinc | Metal and stone | as found | 8 | 12 | 20 | 0 | 0 |
| Granite | Granite | Metal and stone | as found | 8 | 12 | 20 | 0 | 0 |
| B. Posted height limit by group and place, feet (0 = not allowed) |   |   |   |   |   |   |   |   |
| Storage group | S1 | W2 | 3A | 3B | 3C | 3D | VAN |   |
| Heavy roll | 15 | 15 | 20 | 15 | 0 | 15 | 0 |   |
| Medium roll | 15 | 15 | 20 | 15 | 0 | 15 | 0 |   |
| Light roll | 10 | 10 | 0 | 10 | 0 | 10 | 0 |   |
| Tissue | 10 | 10 | 0 | 10 | 0 | 10 | 0 |   |
| Cocoa, palletized | 15 | 15 | 20 | 15 | 12 | 15 | 0 |   |
| Baled pulp | 15 | 15 | 20 | 15 | 12 | 15 | 0 |   |
| Metal and stone | 15 | 15 | 20 | 15 | 12 | 15 | 0 |   |
| Water-reactive | 0 | 0 | 0 | 0 | 0 | 0 | 9 |   |
| C. Places |   |   |   |   |   |   |   |   |
| Line | S1 | W2 | 3A | 3B | 3C | 3D | VAN |   |
| Sprinkler deflector above floor, in | 230 | 246 | 350 | 342 | 156 | 352 | 108 |   |
| Clearance kept below deflector, in | 18 | 18 | 36 | 18 | 18 | 18 | 0 |   |
| Top of storage may not pass, in | 212 | 228 | 314 | 324 | 138 | 334 | 108 |   |
| Floor, ft NAVD 88 | 8.5 | 7.8 | 12 | 12 | 12 | 10.6 | 12.15 |   |
| Water over the floor at crest, ft | 2.7 | 3.4 | 0 | 0 | 0 | 0.6 | 0 |   |
| Open floor, sq ft (K. Williams 11/12/2026) | 0 | 0 | 11200 | 7900 | 8400 | 2200 | 0 |   |
| Floor used by this plan, sq ft | 0 | 0 | 10844.2 | 7538.67 | 8308.67 | 0 | 0 |   |
| Floor left, sq ft | 0 | 0 | 355.833 | 361.333 | 91.3333 | 2200 | 0 |   |
| Check | OK | OK | OK | OK | OK | OK | OK |   |
| Value in the bay before the storm, \$ |   |   | 2291466 | 1,089,715.50 | 3,077,633.95 | 615764 |   |   |
| Value moved in by this plan, \$ |   |   | 5,741,587.67 | 8,100,266.72 | 9,023,674.62 | 0 | 70648.2 |   |
| Value in the bay when the gate closes, \$ |   |   | 8,033,053.67 | 9,189,982.22 | 12,101,308.57 | 0 |   |   |
| Why cocoa is two high in 3C: three high is 141 in. The deflectors are at 156 in, so storage must stay under 138 in. The posted 12 ft would pass it; the sprinkler clearance does not. |   |   |   |   |   |   |   |   |
| ESFR clearance is 36 in and standard spray is 18 in, NFPA 13. Values are for all the stacks placed at the heights on the Lot plan. Van height is inside headroom, assumed 9 ft. |   |   |   |   |   |   |   |   |

**Sheet: Crew**

| Operator hours we really have |   |   |   |
|---|---|---|---|
| Window is from the first load to the last load in the door. Yard jobs come off the top. |   |   |   |
| Line | This plan | Section 14 Rev 3 | Note |
| Operators per shift | 17 | 24 |   |
| First load, storm hour | 21 | 21 | Four hours after the plan starts |
| Last load, storm hour | 55.7581 | 62 | Rev 3 worked to tropical storm wind. The street is under water by then. |
| Window, hours | 34.7581 | 41 |   |
| Productive operator hours per clock hour | 14.1667 | 20 |   |
| Operator hours in the window | 492.406 | 820 |   |
| Less yard jobs | 54 | 54 | Crane, pallets, containers. Containers drop out if Inputs says they are left to last. |
| Operator hours for cargo | 438.406 | 766 | Rev 3 promised about twice what we have |
| Operator hours on the move list | 415.784 |   | From the Lot plan |
| Spare operator hours | 22.6214 |   | If this goes negative, the bottom of the list does not make it |
| Spare, percent of cargo hours | 0.0516 |   |   |
| While the yard gang is out |   |   |   |
| Cargo rate with yard gang out, op-hr per clock hour | 10 |   | 12 operators on cargo |
| Clock hours until yard jobs are done | 12.96 |   | Five people, crane first |
| Cargo operator hours worked by then | 129.6 |   |   |
| Operators loading the vans, one truck to a van | 2 |   | Only one truck can work a van at a time. The rest start on cocoa. |
| Clock hours to load the vans | 1.8 |   | Loaded at a Warehouse 3 dock, then pulled clear |
| Hours people are paid for (for David Morgan; no wage rates were in the file) |   |   |   |
| Operator clock hours, first load to zero hour | 641.887 |   | One shift of 17 on at all times |
| Operator hours to bring the moved cargo back | 408.318 |   | Productive hours, once sprinklers are back |
| Operator hours paid for to bring it back | 489.981 |   | 10 productive hours in each 12 paid |
| Operator hours to clear wet cargo out of Shed 1 and Warehouse 2 | 435.15 |   | At normal rates, to the lower yard |
| Clock hours for that, at half the normal rate | 80.3354 |   | Wet rolls and bales are slow. 4 operators a shift are on fire watch. |
| Operator hours paid for to clear it | 1044.36 |   | Clock hours times operators left after fire watch |
| Van loading rate, op-hr per clock hour | 1.6667 |   | Used by the Lot plan for finish times of van lots |
| Yard jobs, containers included, op-hr | 54 |   | Used by the Notice sheet |
| Yard jobs, containers left to last, op-hr | 24 |   | Crane and pallets only |

**Sheet: Timeline**

| Key times |   |   |   |   |   |
|---|---|---|---|---|---|
| Storm hours come from the Storm sheet. Everything counts back from the zero hour. |   |   |   |   |   |
| Zero hour | 58.7581 |   |   |   | River reaches 10.0 and closes the gate |
| Event | Storm hour | Hours from gate closing | Gauge then, ft | Clock time | How it is found |
| Watch posted | 17 | -41.7581 | 0.51 |   | 48 hours before tropical storm wind |
| Plan goes into effect | 17 | -41.7581 | 0.51 |   | Watch, or the hour you entered on Inputs |
| First load of cargo | 21 | -37.7581 | 5.73 |   | 4 hours to get crews in |
| Warning posted | 29 | -29.7581 | 0.29 |   | 36 hours before tropical storm wind |
| Planned finish of the move list | 54.1613 | -4.5968 | 2.6687 |   | From the Lot plan total and the Crew sheet |
| Last load in the door, no later than | 55.7581 | -3 | 4.9539 |   | 3 hours before the zero hour, or when the wind stops lifting if sooner |
| Gate closed: Cramp Street under water | 58.7581 | 0 | 10 |   | First time the river reaches the street low point |
| Street clears for a few hours. Nobody comes back in. | 61.6548 | 2.8967 | 10 |   | First time it drops back |
| Wind stops outdoor handling | 63.6667 | 4.9086 | 7.9333 |   | 30 mph sustained. Later than the last load, so it does not govern. |
| Tropical storm wind arrives | 65 | 6.2419 | 7.06 |   | 39 mph sustained |
| Street floods for the second time | 68.2701 | 9.5121 | 10 |   | Main surge |
| PECO has the service dead | 68.8448 | 10.0868 | 11 |   | Gauge rises past the power cut level. Electric fire pump stops here. |
| River peak | 72 | 13.2419 | 14.5 |   | Highest level in the file |
| Street clears | 75.5714 | 16.8134 | 10 |   | Last time it drops below the street low point |
| Re-entry: street dry, next high tide below it, wind 39 mph or less | 81 | 22.2419 | 7.43 |   | First hour that meets all three |
| River crest, ft gauge | 14.5 |   |   |   |   |
| River crest, ft NAVD 88 | 11.2 |   |   |   |   |
| Hours site is empty | 22.2419 |   |   |   |   |
| Hours with no electric fire pump before re-entry | 12.1552 |   |   |   |   |
| Spare time between planned finish and last load, hours | 1.5968 |   |   |   |   |
| Hours with no electric pump if PECO cuts as the last car leaves | 23.2419 |   |   |   | Last car leaves 1 hour before the gate closes. This is the fallback. |
| Water reaches the lowest live parts in MS-1, storm hour | 69.3841 |   |   |   |   |
| Minutes from the power cut level to the live parts | 32.3591 |   |   |   |   |
| Fire alarm panel batteries, hours (E-1 note 5) | 24 |   |   |   |   |
| Batteries last past re-entry, hours, if PECO cuts at the power cut level | 11.8448 |   |   |   |   |
| Batteries last past re-entry, hours, if PECO cuts as the last car leaves | 0.7581 |   |   |   | The panel generator has to be running by then |
| Fuel in the new diesel pump package, hours of running (quote B) | 12 |   |   |   |   |
| Hours short before re-entry if it starts when PECO cuts as the last car leaves | 11.2419 |   |   |   | If PECO cuts at 11.0 it is 0.2. It must not start without a fire. |
| What this forecast calls for | FULL |   |   |   | FULL, NO LIST (all but the cargo list), WAIT or NONE. Plan Section 2. |
| Forecast crest at which cargo starts to move, ft gauge | 10.6 |   |   |   |   |
| The gauge column assumes one row per hour with hour 0 in the first row of the Storm sheet. |   |   |   |   |   |

**Sheet: Storm**

| Design storm DS-27B, hour by hour |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Penn Harbor file PHM\_design\_storm\_hourly.csv. For a real storm replace columns A to E (room for 200 hours). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hour | Water level, ft gauge | Wind sustained, mph | Wind gust, mph | Rain, in/hr | Water, ft NAVD 88 | Water, ft City Datum | Street floods (rising) | Street clears (falling) | Wind reaches handling stop | Wind reaches TS force | Rises past power cut level | Safe to re-enter | Wind drops to TS force |
| 0 | 4.2 | 12 | 16 | 0 | 0.9 | -3.73 |   |   |   |   |   |   |   |
| 1 | 2.65 | 12 | 16 | 0 | -0.65 | -5.28 |   |   |   |   |   |   |   |
| 2 | 1.27 | 12 | 16 | 0 | -2.03 | -6.66 |   |   |   |   |   |   |   |
| 3 | 0.39 | 12 | 16 | 0 | -2.91 | -7.54 |   |   |   |   |   |   |   |
| 4 | 0.24 | 12 | 16 | 0 | -3.06 | -7.69 |   |   |   |   |   |   |   |
| 5 | 0.86 | 12 | 16 | 0 | -2.44 | -7.07 |   |   |   |   |   |   |   |
| 6 | 2.09 | 12 | 16 | 0 | -1.21 | -5.84 |   |   |   |   |   |   |   |
| 7 | 3.62 | 12 | 16 | 0 | 0.32 | -4.31 |   |   |   |   |   |   |   |
| 8 | 5.07 | 12 | 16 | 0 | 1.77 | -2.86 |   |   |   |   |   |   |   |
| 9 | 6.08 | 12 | 16 | 0 | 2.78 | -1.85 |   |   |   |   |   |   |   |
| 10 | 6.4 | 12 | 16 | 0 | 3.1 | -1.53 |   |   |   |   |   |   |   |
| 11 | 5.93 | 12 | 16 | 0 | 2.63 | -2 |   |   |   |   |   |   |   |
| 12 | 4.81 | 12 | 16 | 0 | 1.51 | -3.12 |   |   |   |   |   |   |   |
| 13 | 3.31 | 12 | 16 | 0 | 0.01 | -4.62 |   |   |   |   |   |   |   |
| 14 | 1.8 | 12 | 16 | 0 | -1.5 | -6.13 |   |   |   |   |   |   |   |
| 15 | 0.68 | 12 | 16 | 0 | -2.62 | -7.25 |   |   |   |   |   |   |   |
| 16 | 0.2 | 12 | 16 | 0 | -3.1 | -7.73 |   |   |   |   |   |   |   |
| 17 | 0.51 | 12 | 16 | 0 | -2.79 | -7.42 |   |   |   |   |   |   |   |
| 18 | 1.51 | 12 | 16 | 0 | -1.79 | -6.42 |   |   |   |   |   |   |   |
| 19 | 2.96 | 12 | 16 | 0 | -0.34 | -4.97 |   |   |   |   |   |   |   |
| 20 | 4.5 | 12 | 16 | 0 | 1.2 | -3.43 |   |   |   |   |   |   |   |
| 21 | 5.73 | 12 | 16 | 0 | 2.43 | -2.2 |   |   |   |   |   |   |   |
| 22 | 6.36 | 12 | 16 | 0 | 3.06 | -1.57 |   |   |   |   |   |   |   |
| 23 | 6.22 | 12 | 16 | 0 | 2.92 | -1.71 |   |   |   |   |   |   |   |
| 24 | 5.35 | 12 | 16 | 0 | 2.05 | -2.58 |   |   |   |   |   |   |   |
| 25 | 3.96 | 12 | 16 | 0 | 0.66 | -3.97 |   |   |   |   |   |   |   |
| 26 | 2.41 | 12 | 16 | 0 | -0.89 | -5.52 |   |   |   |   |   |   |   |
| 27 | 1.09 | 12 | 16 | 0 | -2.21 | -6.84 |   |   |   |   |   |   |   |
| 28 | 0.31 | 12 | 16 | 0 | -2.99 | -7.62 |   |   |   |   |   |   |   |
| 29 | 0.29 | 12 | 16 | 0 | -3.01 | -7.64 |   |   |   |   |   |   |   |
| 30 | 1.02 | 12 | 16 | 0 | -2.28 | -6.91 |   |   |   |   |   |   |   |
| 31 | 2.33 | 12 | 16 | 0 | -0.97 | -5.6 |   |   |   |   |   |   |   |
| 32 | 3.88 | 12 | 16 | 0 | 0.58 | -4.05 |   |   |   |   |   |   |   |
| 33 | 5.29 | 12 | 16 | 0 | 1.99 | -2.64 |   |   |   |   |   |   |   |
| 34 | 6.21 | 12 | 16 | 0 | 2.91 | -1.72 |   |   |   |   |   |   |   |
| 35 | 6.4 | 12 | 16 | 0 | 3.1 | -1.53 |   |   |   |   |   |   |   |
| 36 | 5.83 | 12 | 16 | 0 | 2.53 | -2.1 |   |   |   |   |   |   |   |
| 37 | 4.64 | 12 | 16 | 0 | 1.34 | -3.29 |   |   |   |   |   |   |   |
| 38 | 3.13 | 12 | 16 | 0 | -0.17 | -4.8 |   |   |   |   |   |   |   |
| 39 | 1.68 | 12 | 16 | 0 | -1.62 | -6.25 |   |   |   |   |   |   |   |
| 40 | 0.67 | 12 | 16 | 0 | -2.63 | -7.26 |   |   |   |   |   |   |   |
| 41 | 0.35 | 12 | 16 | 0 | -2.95 | -7.58 |   |   |   |   |   |   |   |
| 42 | 0.82 | 12 | 16 | 0 | -2.48 | -7.11 |   |   |   |   |   |   |   |
| 43 | 1.97 | 12 | 16 | 0 | -1.33 | -5.96 |   |   |   |   |   |   |   |
| 44 | 3.53 | 12 | 16 | 0 | 0.23 | -4.4 |   |   |   |   |   |   |   |
| 45 | 5.12 | 12 | 16 | 0 | 1.82 | -2.81 |   |   |   |   |   |   |   |
| 46 | 6.38 | 12 | 16 | 0 | 3.08 | -1.55 |   |   |   |   |   |   |   |
| 47 | 7 | 12 | 16 | 0 | 3.7 | -0.93 |   |   |   |   |   |   |   |
| 48 | 6.87 | 12 | 16 | 0 | 3.57 | -1.06 |   |   |   |   |   |   |   |
| 49 | 6.06 | 12 | 16 | 0 | 2.76 | -1.87 |   |   |   |   |   |   |   |
| 50 | 4.81 | 12 | 16 | 0 | 1.51 | -3.12 |   |   |   |   |   |   |   |
| 51 | 3.48 | 12 | 16 | 0 | 0.18 | -4.45 |   |   |   |   |   |   |   |
| 52 | 2.47 | 12 | 16 | 0 | -0.83 | -5.46 |   |   |   |   |   |   |   |
| 53 | 2.08 | 12 | 16 | 0.01 | -1.22 | -5.85 |   |   |   |   |   |   |   |
| 54 | 2.48 | 12 | 16 | 0.02 | -0.82 | -5.45 |   |   |   |   |   |   |   |
| 55 | 3.65 | 12 | 16 | 0.04 | 0.35 | -4.28 |   |   |   |   |   |   |   |
| 56 | 5.37 | 12 | 16 | 0.06 | 2.07 | -2.56 |   |   |   |   |   |   |   |

… (136 more rows in the original file)

**Sheet: Elevations**

| What gets wet, and at what gauge reading |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Survey S-1 elevations are in City Datum. Gauge = City Datum + 4.63 + 3.30. |   |   |   |   |   |   |   |   |   |
| Point | City Datum | NAVD 88 | Gauge | Offset added, ft | Depth: design crest | 10% flood | 2% flood | 1% flood | 0.2% flood |
| Stillwater, ft NAVD 88 (design crest from Storm sheet; others from Penn Harbor letter) |   |   |   |   | 11.2 | 7.4 | 8.7 | 9.6 | 11.2 |
| Same, gauge |   |   |   |   | 14.5 | 10.7 | 12 | 12.9 | 14.5 |
| Cramp Street under railroad | 2.07 | 6.7 | 10 | 0 | 4.5 | 0.7 | 2 | 2.9 | 4.5 |
| Lower yard, low spot | 2.71 | 7.34 | 10.64 | 0 | 3.86 | 0.06 | 1.36 | 2.26 | 3.86 |
| Fuel tank, bottom of shell (pad + 12 in) | 2.97 | 8.6 | 11.9 | 1 | 2.6 | -1.2 | 0.1 | 1 | 2.6 |
| Warehouse 2 floor | 3.17 | 7.8 | 11.1 | 0 | 3.4 | -0.4 | 0.9 | 1.8 | 3.4 |
| Wharf deck, low spot | 3.27 | 7.9 | 11.2 | 0 | 3.3 | -0.5 | 0.8 | 1.7 | 3.3 |
| MS-1 pad | 3.47 | 8.1 | 11.4 | 0 | 3.1 | -0.7 | 0.6 | 1.5 | 3.1 |
| Shed 1 floor | 3.87 | 8.5 | 11.8 | 0 | 2.7 | -1.1 | 0.2 | 1.1 | 2.7 |
| MS-1 lowest live parts (pad + 6 in) | 3.47 | 8.6 | 11.9 | 0.5 | 2.6 | -1.2 | 0.1 | 1 | 2.6 |
| Pump house floor | 3.77 | 8.4 | 11.7 | 0 | 2.8 | -1 | 0.3 | 1.2 | 2.8 |
| Fire pump controller, bottom (floor + 12 in) | 3.77 | 9.4 | 12.7 | 1 | 1.8 | -2 | -0.7 | 0.2 | 1.8 |
| Transformer T-1 pad (MS-1 pad + 18 in) | 3.47 | 9.6 | 12.9 | 1.5 | 1.6 | -2.2 | -0.9 | 0 | 1.6 |
| Fire pump on 5 ft platform (quote F) | 3.77 | 13.4 | 16.7 | 5 | -2.2 | -6 | -4.7 | -3.8 | -2.2 |
| Warehouse 3, Bay 3D floor | 5.97 | 10.6 | 13.9 | 0 | 0.6 | -3.2 | -1.9 | -1 | 0.6 |
| Warehouse 3 south apron | 6.85 | 11.48 | 14.78 | 0 | -0.28 | -4.08 | -2.78 | -1.88 | -0.28 |
| Warehouse 3 west side, fire dept. connection | 7.18 | 11.81 | 15.11 | 0 | -0.61 | -4.41 | -3.11 | -2.21 | -0.61 |
| Warehouse 3, Bays 3A to 3C floor | 7.37 | 12 | 15.3 | 0 | -0.8 | -4.6 | -3.3 | -2.4 | -0.8 |
| Upper yard, low spot | 7.52 | 12.15 | 15.45 | 0 | -0.95 | -4.75 | -3.45 | -2.55 | -0.95 |
| Pink cells are under water by that many feet. The 2 percent flood already puts the lowest live parts in MS-1 under, and the electric fire pump with them. |   |   |   |   |   |   |   |   |   |
| Check: benchmark CP-3 is 7.91 City Datum = 12.54 NAVD 88. 7.91 + 4.63 = |   |   |   |   | 12.54 |   |   |   |   |

**Sheet: Notice**

| What we save for the notice we get |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Uses the move order on the Lot plan. Notice is the hours from the posted watch or warning to the zero hour. |   |   |   |   |   |   |
| Notice before gate closes, hours | Operator hours, all yard jobs first | Saved \$, all yard jobs first | Left \$ | Share of what the full list saves | Operator hours, containers last | Saved \$, containers last |
| 12 | 16.8333 | 2,045,514.33 | 30,639,757.07 | 0.0892 | 46.8333 | 6,117,788.42 |
| 18 | 101.833 | 11,805,562.20 | 20,879,709.20 | 0.5147 | 131.833 | 14,011,422.00 |
| 24 | 186.833 | 16,623,823.05 | 16,061,448.35 | 0.7248 | 216.833 | 17,396,051.64 |
| 30 | 271.833 | 19,119,604.47 | 13,565,666.93 | 0.8336 | 301.833 | 20,049,134.35 |
| 36 | 356.833 | 21,638,369.28 | 11,046,902.12 | 0.9434 | 386.833 | 22,312,948.19 |
| 41.7581 | 438.406 | 22,936,177.23 | 9,749,094.18 | 1 | 468.406 | 22,936,177.23 |
| 48 | 526.833 | 22,936,177.23 | 9,749,094.18 | 1 | 556.833 | 22,936,177.23 |
| The row with a black number is the storm on the Storm sheet. Left \$ includes metals and stone, which water does not hurt, and Bay 3D. |   |   |   |   |   |   |
| All yard jobs are counted as finished, with help from other operators if notice is very short. |   |   |   |   |   |   |
| Saved \$ by operators per shift and notice (hours), all yard jobs first |   |   |   |   |   |   |
| Operators per shift | 18 | 24 | 30 | 36 | 42 | 48 |
| 10 | 4,880,000.47 | 10,471,710.56 | 14,301,279.75 | 16,623,823.05 | 18,053,789.12 | 19,611,355.89 |
| 12 | 7,269,047.67 | 13,099,208.72 | 16,135,264.15 | 18,001,149.12 | 19,869,262.14 | 21,615,096.03 |
| 14 | 9,165,439.03 | 14,625,204.75 | 17,317,089.40 | 19,508,193.39 | 21,568,549.53 | 22,936,177.23 |
| 17 | 11,805,562.20 | 16,623,823.05 | 19,119,604.47 | 21,638,369.28 | 22,936,177.23 | 22,936,177.23 |
| 20 | 13,885,618.88 | 17,790,601.64 | 20,866,374.36 | 22,936,177.23 | 22,936,177.23 | 22,936,177.23 |
| 24 | 15,658,338.28 | 19,559,774.64 | 22,726,047.52 | 22,936,177.23 | 22,936,177.23 | 22,936,177.23 |
| 24 operators do not save more than the list because dry, sprinklered floor is used up. People limit a short-notice storm; floor limits a long-notice one. |   |   |   |   |   |   |
| Saved \$ by operators per shift and notice (hours), containers left to last |   |   |   |   |   |   |
| Operators per shift | 18 | 24 | 30 | 36 | 42 | 48 |
| 10 | 8,478,047.13 | 13,251,402.43 | 15,736,865.16 | 17,422,354.97 | 18,989,929.47 | 20,528,347.86 |
| 12 | 10,313,992.11 | 14,706,186.00 | 17,037,156.07 | 18,938,059.47 | 20,769,795.36 | 22,294,978.94 |
| 14 | 12,033,852.76 | 16,051,325.90 | 18,262,669.56 | 20,431,768.86 | 22,258,663.53 | 22,936,177.23 |
| 17 | 14,011,422.00 | 17,396,051.64 | 20,049,134.35 | 22,312,948.19 | 22,936,177.23 | 22,936,177.23 |
| 20 | 15,344,230.78 | 18,730,579.47 | 21,708,189.03 | 22,936,177.23 | 22,936,177.23 | 22,936,177.23 |
| 24 | 16,699,588.19 | 20,480,058.36 | 22,936,177.23 | 22,936,177.23 | 22,936,177.23 | 22,936,177.23 |
| Containers last is the rule under 24 hours' notice, unless gusts over 60 mph are forecast. From 24 hours up the gain is under \$1 million, and loose empties in the lower yard float and blow. |   |   |   |   |   |   |

**Sheet: Fire water**

| Sprinkler supply, with and without the electric pump |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Demands from report 26-3390, at the base of riser, hose allowance included. Flow curves use Q to the 1.85 power. |   |   |   |   |   |   |   |   |   |   |   |
| Supplies |   |   |   |   |   |   |   |   |   |   |   |
| City main, Cramp St: static psi | 58 |   |   |   |   |   |   |   |   |   |   |
| residual psi | 47 |   |   |   |   |   |   |   |   |   |   |
| at gpm | 1210 |   |   |   |   |   |   |   |   |   |   |
| Hydrant 6 main, upper yard: static psi | 58 |   |   |   |   |   |   |   |   |   |   |
| residual psi | 46 |   |   |   |   |   |   |   |   |   |   |
| at gpm | 1190 |   |   |   |   |   |   |   |   |   |   |
| Trailer pump (quote I): rated gpm | 1500 |   |   |   |   |   |   |   |   |   |   |
| rated psi | 100 |   |   |   |   |   |   |   |   |   |   |
| Allowance for hose and fittings, psi (assumed) | 25 |   |   |   |   |   |   |   |   |   |   |
| New diesel pump (quote B): rated gpm | 1750 |   |   |   |   |   |   |   |   |   |   |
| rated psi | 100 |   |   |   |   |   |   |   |   |   |   |
| Allowance for pipe and fittings, psi (assumed) | 10 |   |   |   |   |   |   |   |   |   |   |
| Existing electric pump, net psi at 100% flow | 89 |   |   |   |   |   |   |   |   |   |   |
| at gpm | 1500 |   |   |   |   |   |   |   |   |   |   |
| net psi at 150% flow | 61 |   |   |   |   |   |   |   |   |   |   |
| Area | Demand gpm | Demand psi | City only, psi at that flow | City only: enough? | Electric pump on, psi | Enough? | Trailer pump at Hydrant 6, psi | Enough? | New diesel pump, psi | Enough? | City only, share of demand psi |
| Shed 1 | 1745 | 76 | 36.3448 | NO | 116.198 | yes | not connected | n/a | not connected | n/a | 0.4782 |
| Warehouse 2 | 1770 | 80 | 35.7674 | NO | 114.687 | yes | not connected | n/a | not connected | n/a | 0.4471 |
| Bay 3A (ESFR) | 1440 | 92 | 42.8221 | NO | 131.822 | yes | 115.924 | yes | 130.924 | yes | 0.4655 |
| Bay 3B | 1760 | 78 | 35.9992 | NO | 115.293 | yes | 96.1142 | yes | 122.848 | yes | 0.4615 |
| Bay 3C | 640 | 41 | 54.6141 | yes | 143.614 | yes | 129.191 | yes | 144.191 | yes | 1.3321 |
| Bay 3D | 1760 | 78 | 35.9992 | NO | 115.293 | yes | 96.1142 | yes | 122.848 | yes | 0.4615 |
| Where the electric pump stops |   |   |   |   |   |   |   |   |   |   |   |
| Lowest live parts in MS-1, ft NAVD 88 | 8.6 |   |   |   |   |   |   |   |   |   |   |
| Design crest, ft NAVD 88 | 11.2 |   |   |   |   |   |   |   |   |   |   |
| Water over the live parts, ft | 2.6 |   |   |   |   |   |   |   |   |   |   |
| Pump on 5 ft platform (quote F), ft NAVD 88 | 13.4 |   |   |   |   |   |   |   |   |   |   |
| Platform above the crest, ft | 2.2 |   |   |   |   |   |   |   |   |   |   |
| Result of quote F in the design flood | Pump is dry but has no power |   |   |   |   |   |   |   |   |   |   |
| Pressure at no flow, for the purchase orders |   |   |   |   |   |   |   |   |   |   |   |
| Highest churn pressure allowed at 175 psi fittings | 117 | psi net. A 100 psi pump can reach 120 to 140 at churn, so both pumps need this written into the order, or pressure relief. |   |   |   |   |   |   |   |   |   |
| Suction left in the Hydrant 6 main at 1,760 gpm | 33.2476 | psi. Must stay at or above 20. |   |   |   |   |   |   |   |   |   |
| Pump curve above rated flow is taken as a straight line to 65 percent pressure at 150 percent flow, the least NFPA 20 allows. The trailer pump and the diesel pump share the same 8-inch main: run one, not both. |   |   |   |   |   |   |   |   |   |   |   |
| The electric pump starts when the loop falls to 80 psi. With MS-1 dead the jockey pump is dead too, and the loop settles toward city static, 58 psi. A diesel pump set to start at 80 would then start with no fire and use up its 12 hours of fuel. The contractor has to set the start pressure, or hold … |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Wind**

| Warehouse 3 roof and dock doors against wind |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| ASCE 7-16 Chapter 30, components and cladding, enclosed building, 115 mph, Exposure C, flat ground. |   |   |   |   |   |   |   |
| Basic wind speed, mph | 115 |   |   |   |   |   |   |
| Mean roof height, ft | 32 |   |   |   |   |   |   |
| Directionality Kd | 0.85 |   |   |   |   |   |   |
| Exposure C alpha | 9.5 |   |   |   |   |   |   |
| Exposure C zg, ft | 900 |   |   |   |   |   |   |
| Internal pressure, enclosed | 0.18 |   |   |   |   |   |   |
| Internal pressure, a dock door gone | 0.55 |   |   |   |   |   |   |
| Safety factor on roof uplift rating | 2 |   |   |   |   |   |   |
| Design storm gust, mph | 100 |   |   |   |   |   |   |
| Kz at roof height | 0.9957 |   |   |   |   |   |   |
| Velocity pressure qh, psf, 115 mph | 28.6536 |   |   |   |   |   |   |
| Velocity pressure, psf, design storm gust | 21.6662 |   |   |   |   |   |   |
| Zone width 0.6h, ft | 19.2 |   |   |   |   |   |   |
| Zone width 1.2h, ft (quote C stops at 38.5) | 38.4 |   |   |   |   |   |   |
| Roof uplift (10 sq ft: seam rows 10 ft apart, fasteners 12 in) |   |   |   |   |   |   |   |
| Zone | GCp | Design load, allowable, psf | Rating needed (x2), psf | Roof now, rated | Now: enough? | Quote C rating | Quote C: enough? |
| Corner (zone 3) | -3.2 | 58.1094 | 116.219 | 60 | NO | 120 | yes |
| Edge (zone 2) | -2.3 | 42.6365 | 85.273 | 60 | NO | 90 | yes |
| Next band (zone 1) | -1.7 | 32.3212 | 64.6424 | 60 | NO | 75 | yes |
| Field beyond 38.4 ft (zone 1 prime) | -0.9 | 18.5675 | 37.135 | 60 | yes | 60 | yes |
| Same roof if a river-side dock door fails (why the doors and the roof go together) |   |   |   |   |   |   |   |
| Zone | Rating needed (x2), psf | Quote C: enough? | Uplift in design storm, psf, doors hold | Uplift in design storm, psf, door gone | Rated ultimate now | Holds today? |   |
| Corner (zone 3) | 128.941 | NO | 73.2318 | 81.2483 | 60 | NO |   |
| Edge (zone 2) | 97.9952 | NO | 53.7322 | 61.7487 | 60 | NO |   |
| Next band (zone 1) | 77.3646 | NO | 40.7325 | 48.749 | 60 | yes |   |
| Field beyond 38.4 ft (zone 1 prime) | 49.8572 | yes | 23.3995 | 31.416 | 60 | yes |   |
| Dock doors, 10 x 10 ft |   |   |   |   |   |   |   |
| Door area, sq ft | 100 |   |   |   |   |   |   |
| Area step, log(A/10)/log(50) | 0.5886 |   |   |   |   |   |   |
| Wall zone | GCp | Design load, allowable, psf | River doors now | Enough? | New doors (D) | Enough? | Rail and truck doors |
| Inward, all zones | 0.8234 | 17.251 | 10 | NO | 30 | yes | 32 |
| Outward, mid-wall (zone 4) | -0.9234 | 18.9702 | 10 | NO | 30 | yes | 32 |
| Outward, near corner (zone 5) | -1.0468 | 21.0921 | 10 | NO | 30 | yes | 32 |
| Gust at which a river door reaches its 10 psf label, mph | 61.3358 | Above this, Warehouse 3 depends on doors loaded past their label. Good enough for most winter storms, not for the design storm. |   |   |   |   |   |
| Wall coefficients are not reduced by 10 percent for the flat roof, which is slightly on the safe side. Roof ratings are ultimate (tested) uplift; doors are allowable. |   |   |   |   |   |   |   |

… (5 more sheets in the original file: W2 planks, Tank, Budget 2027, Stock, Assumptions)

## Cramp\_Point\_Storm\_and\_Fire\_Plan.docx

[Open the file](output/Cramp_Point_Storm_and_Fire_Plan.docx) · Word document, 227 KB

**Storm and Fire Plan**

Penn Harbor Mutual account 40-11872, Recommendation 26-01. Flood, wind and fire in one event, for design storm DS-27B. To James Sims, Penn Harbor, and David Morgan, Chief Financial Officer. From Kyle Watson, Fire Protection Engineer.

**In the design storm we save \$22.3 million of the \$32.1 million of cargo in the two river buildings and lose about \$8.4 million. The quoted 2027 work costs \$389,600. Generators, diesel and perhaps a tractor, not yet priced, would take us over \$390,000.**

| **Cargo in Shed 1 and Warehouse 2, declared value, November 13 stock list**                     | **\$ million** |
|-------------------------------------------------------------------------------------------------|----------------|
| On site                                                                                         | 32.07          |
| **Saved:** moved to Warehouse 3, Bays 3A to 3C. Ferrosilicon goes to dry vans in the upper yard | 22.32          |
| Left in place and not hurt by water: aluminium, zinc, granite                                   | 1.39           |
| **Lost:** linerboard, pulp, directory paper, tissue and two lots of coated paper                | 8.36           |
| Lost if we moved nothing                                                                        | 30.68          |

We also move two lots, \$0.62 million, out of Bay 3D of Warehouse 3, because its floor floods too.

**Why not all of it.** The street to our gate floods about 13 hours before the river crests, so crews have to be out early. With 17 operators a shift that leaves 438 operator hours for cargo. Dry floor with the right sprinklers runs out at about the same point. We move what is worth the most per hour and per square foot.

##### What the \$389,600 buys

|                                          | **Cost**  | **Working by** | **What it does for us**                                                                  |
|------------------------------------------|-----------|----------------|------------------------------------------------------------------------------------------|
| Trailer fire pump, rented through August | \$19,800  | Dec 18, 2026   | Feeds Warehouse 3 sprinklers until the new pump is in, once someone is there to start it |
| Anchors for the diesel tank              | \$8,800   | Jan 18, 2027   | Stops the tank floating and spilling fuel                                                |
| River side dock doors, Warehouse 3       | \$39,000  | Mar 15, 2027   | Keeps the wind out of the building the cargo moves into                                  |
| Warehouse 3 roof edges and corners       | \$84,000  | May 28, 2027   | Keeps the roof on                                                                        |
| New diesel fire pump                     | \$238,000 | Jul 19, 2027   | Sprinklers work in a flood with no power and nobody on site, on 12 hours of fuel         |

When the gate closes, \$29.3 million of cargo is under the Warehouse 3 roof. That is why the money goes to its roof, doors and sprinklers, plus the fuel tank. **The saving depends on that building.** Until the doors and roof are done on May 28, it would not hold the full design wind. Until the diesel pump is in on July 19, two of its three cargo bays are short of sprinkler water while the site is empty. With no walls between bays, a fire there puts all \$29.3 million at risk.

##### What David should know before approving

- **Orders:** the trailer pump by December 11, the others on January 4. The quotes lapse about January 10.

- **There is no contingency.** Only \$400 is left. If the diesel pump is over six weeks late, the trailer costs \$2,200 a month more. We will ask the vendor to carry that.

- **Not in the \$389,600, and not yet priced:** two generators, 2,500 gallons of diesel to weigh the tank down, heaters for freezing weather, and a yard tractor or ramp if we must hire one. Each needs approval, and counting them in the \$390,000 puts us over. Prices come by December 18.

- **Also not in it:** flood damage to the main switchgear, the electric fire pump and the two river buildings; lost business; operator pay in a storm (about 640 paid hours out, 1,050 to clear wet cargo, 490 to return the rest).

- **Smaller floods matter too.** A flood with a 1 in 50 chance each year already cuts power to our only fire pump. One with a 1 in 10 chance closes the gate.

#### 1. The storm and the site

Everything here is in feet on the Philadelphia tide gauge (MLLW), because that is what crews can look up. Gauge reading = survey elevation (City Datum) + 7.93. Gauge reading = NAVD 88 + 3.30. The design crest is 14.5 on the gauge, or 11.2 NAVD 88, the 0.2 percent flood in Penn Harbor's letter.

(picture)

Figure 1. Design storm DS-27B. The tide before the main surge closes the gate, while the wind is still light.

| **Place**                               | **Goes under at, gauge** | **Depth at crest, ft** | **What it means**                                       |
|-----------------------------------------|--------------------------|------------------------|---------------------------------------------------------|
| Cramp Street under the railroad         | 10.0                     | 4.5                    | Only way in or out. Crews and fire trucks both lose it. |
| Warehouse 2 floor                       | 11.1                     | 3.4                    | Everything on the floor is wet                          |
| Shed 1 floor                            | 11.8                     | 2.7                    | Same                                                    |
| Main switchgear MS-1, lowest live parts | 11.9                     | 2.6                    | All site power fails, the electric fire pump included   |
| Diesel tank, bottom of shell            | 11.9                     | 2.6                    | Floats if it is low                                     |
| Fire pump controller                    | 12.7                     | 1.8                    | Electric pump is ruined                                 |
| Warehouse 3, Bay 3D floor               | 13.9                     | 0.6                    | Rail dock bay. No cargo that water can hurt.            |
| Warehouse 3, Bays 3A to 3C floor        | 15.3                     | dry by 0.8             | Where the cargo goes                                    |
| Upper yard                              | 15.4                     | dry by 0.9             | Vans, trucks, propane, pumps, Hydrant 6                 |

#### 2. Who does what, and when

**Who starts it.** Tyrone Crawford puts the plan into effect when the Weather Service posts any hurricane, tropical storm, storm surge, coastal flood or flood watch or warning for Philadelphia County. What we do depends on the forecast crest on the Philadelphia gauge. Use the high end of the forecast range.

| **Forecast crest**                                                                       | **Action**                                                                                                                                                                                                                                                                              |
|------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Below 10.0                                                                               | Flood or coastal flood watch only: no crews, no moves. Check again every 6 hours.                                                                                                                                                                                                       |
| 10.0 to 10.5                                                                             | Flood or coastal flood watch only: street floods, buildings stay dry. Do all of the plan below except Kelly's cargo list: call both shifts, put the ferrosilicon in the vans, clear the lower yard, top up the tank, everyone out before 10.0. Keep the list ready.                     |
| 10.6 or more. Also any hurricane, tropical storm or surge watch or warning, at any crest | Full plan below, cargo list included. If the crest is below 13.0, skip the Bay 3D lots. If it is below 11.3, skip the Shed 1 lots too: that floor stays dry to 11.8, and Warehouse 2 needs the hours. Look at both again with every forecast, and put the lots back if the crest rises. |

**Why cargo starts at 10.6.** The Warehouse 2 floor goes under at 11.1. We start half a foot sooner because a forecast can creep up and the crew hours lost while we wait do not come back. At 24 hours' notice, waiting six hours for the next forecast costs \$2.6 million of saved cargo. The flood with a 1 in 10 chance each year crests at 10.7, so this case will come up. The half foot is our judgment, and the 11.3 for Shed 1 uses the same one.

**Why a named storm starts at any crest.** Its surge forecast can still rise, and its wind alone closes the yard.

**Who is in charge.** Tyrone Crawford runs the site. Samir Greene runs power, pumps, fuel and buildings. Kelly Williams runs the lot list. Kyle Watson checks storage and fire protection. Mary Vargas speaks to Penn Harbor and customers. Kyle keeps this plan and reviews it each May, after any flood, and when crews or buildings change.

**How the clock works.** Everything counts back from the hour the river is forecast to reach 10.0. If a named storm is forecast to stay below 10.0, count back from the hour of 30 mph sustained wind instead: last load 3 hours before it, everyone out by it. If neither is forecast, do the yard jobs, hold the cargo list and check again in 6 hours. Kelly resets the clock with each new forecast. Storm hours below are from the design storm file.

| **Hours from gate closing** | **Storm hour** | **Who and what**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|-----------------------------|----------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 42 before                   | 17             | Watch posted. **Tyrone** calls both shifts and has two empty vans stood at a Warehouse 3 truck dock. **Kyle** tells the Fire Department where the ferrosilicon vans will stand and that no water goes on them, when the gate closes, when the fire pump loses power, and that the trailer pump is on the Warehouse 3 connection. **Kelly** runs the workbook on tonight's stock and headcount and prints the Crew list sheet. **Mary** tells Penn Harbor and customers. Office calls vessels and pilots.                                                                                                                                                                             |
| 42 to 38                    | 17 to 21       | **Samir:** connect the trailer pump from Hydrant 6 to the Warehouse 3 fire department connection, run it, shut it off, drain the hoses if it may freeze, and leave it ready. Start and stop the panel generator. Check there is 24 hours of fuel for both in the upper yard, and book a fuel delivery for after the storm. Top up the diesel tank. Clear roof drains. Check every sprinkler valve is open. Tell PECO the forecast times for 10.0 and 11.0.                                                                                                                                                                                                                           |
| 38 to 25                    | 21 to 34       | **Yard gang of 5:** crane down, pinned and chocked; pallets and dunnage into empty vans at the dock, vans pulled to the upper yard; empty containers to the upper yard, one high, lashed. Under 24 hours' notice, containers go last (Section 8).                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 38 to 36                    | 21 to 23       | **2 operators:** ferrosilicon into the two vans, one truck to a van, 18 bags each. About 2 hours. Wheels chocked and nose supported while loading. Then both vans are pulled to the upper yard, 50 ft or more from Warehouse 3, trucks and propane.                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| 38 to 26                    | 21 to 33       | **Other 10 operators** start on 1,520 pallets of cocoa; all 12 from storm hour 23. Warehouse 2, then Shed 1.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| 30                          | 29             | Warning posted. **Samir** gets a yes from PECO to the cut at 11.0. **Kelly** re-runs the clock and reads the forecast low temperature. At 32°F or lower she calls Samir and Kyle: see Freezing, Section 5.                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| 26 to 22                    | 33 to 37       | Pharma paper from Warehouse 2. Yard gang joins; all 17 on cargo from storm hour 34.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| 22 to 20                    | 37 to 39       | Two lots out of Bay 3D. Then shift the pulp in Rows 01 and 24 off the Warehouse 2 walls.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| 20 to 5                     | 39 to 54       | Pharma from Shed 1, coated and linerboard from Warehouse 2, coated from Shed 1. List done.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| 3                           | 55.8           | **Last load in the door.** Trucks, chargers and propane to the upper yard, 50 ft or more from the ferrosilicon vans. If the forecast crest is 10.6 or more, raise all Shed 1 and Warehouse 2 dock doors 6 inches and leave them. If not, shut them. Shut and lock all Warehouse 3 doors. Until the new doors are in, brace the six river doors if gusts over 60 mph are forecast. **Samir** opens feeders F1, F2 and F4. Main breaker, F3 and the fire pump disconnect stay closed. If it will freeze, he does what Kyle has set for each building. **If the forecast crest is 11.0 or more and PECO has not said yes by now, tell PECO to cut the service as the last car leaves.** |
| 1                           | 58             | Gauge passes 9.0. **Tyrone** counts heads, sends out the last car. **Samir** opens F5 and leaves.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| **Gate closes**             | 58.8           | **Gauge 10.0. Street is under water. Nobody in or out.**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| 3 to 10 after               | 62 to 68       | The street clears between tides. **Nobody comes back.** The larger surge is next.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 10 after                    | 69             | Street floods again at storm hour 68: **Samir** phones PECO to stand by. Gauge passes 11.0: PECO cuts the service and confirms it is dead. Water reaches live parts at 11.9, about half an hour later.                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| 13 after                    | 72             | Crest, 14.5. Wind gusts to 100 mph.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| 22 after                    | 81             | Re-entry if the gauge is below 10.0, the next high tide is forecast below 10.0, and wind is 39 mph or less. Go to Section 6.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |

**Why the doors go up 6 inches.** Warehouse 2 has hollow block walls with no steel in them. If water stands 3.4 feet deep outside and not inside, the wall can give way. The gap lets the level rise evenly on both sides.

**If we run late,** stop at the last-load hour, wherever the list is. The list is in value order, so what is left is what we can best afford to lose. The list finishes 1.6 hours early in the design storm. That is the only slack. If crews are ahead at that point, the first extra is 92 rolls of CP26-2914 (Section 4). Outdoor lifts also stop at 30 mph sustained wind, which comes 5 hours after the gate closes here but could come sooner in a winter storm. If so, that is the last load.

##### What the crews have time for

| **In the design storm (storm hours)**        | **This plan**                     | **Rev 3 as written**                            |
|----------------------------------------------|-----------------------------------|-------------------------------------------------|
| First load, four hours after the watch       | hour 21                           | hour 21                                         |
| Last load in the door                        | hour 55.8                         | hour 62, with the street under water since 58.8 |
| Operators a shift, 10 productive hours in 12 | 17                                | 24                                              |
| Operator hours in the window                 | 492                               | 820                                             |
| Less crane, pallets and containers           | 54                                | 54                                              |
| **Operator hours for cargo**                 | **438**                           | **766**                                         |
| Operator hours on the move list              | 416, leaving 22 spare (5 percent) | not worked out                                  |

More operators would not save more in this storm, because the dry floor is nearly full. In a storm with less notice, operators are what we run out of. Section 8 shows how much.

##### What changes from Section 14, Rev 3

| **Rev 3 said**                                    | **This plan says**                                                        | **Because**                                                            |
|---------------------------------------------------|---------------------------------------------------------------------------|------------------------------------------------------------------------|
| Starts only on a Hurricane Watch                  | Starts on any storm or flood watch or warning for the county              | Winter storms flood us too. Tariff Item 340 allows the move on either. |
| Finish moves by tropical storm wind               | Last load 3 hours before the gauge is at 10.0                             | Street floods 6 hours before that wind arrives                         |
| 24 operators a shift                              | 17                                                                        | October bid. Cargo hours: 438, not 766.                                |
| Use any open floor in Warehouse 3                 | Bay, height and cargo type are set lot by lot                             | Sprinklers differ by bay, and 3D floods                                |
| PECO cuts all power at the warning                | Power stays on until the gauge passes 11.0, if PECO agrees in writing     | Cutting it early kills the fire pump about 40 hours too soon           |
| Close and drain Shed 1 and Warehouse 2 sprinklers | Leave every sprinkler valve open, unless Kyle orders a drain for freezing | Both still hold cargo                                                  |
| Store idle pallets inside Warehouse 3             | Into empty dry vans in the upper yard                                     | Stacked pallets burn hotter than the sprinklers there are posted for   |

**3. STORM CARD FOR DISPATCH**

| **START WHEN the Weather Service posts a watch or warning for:**     |                                           |
|----------------------------------------------------------------------|-------------------------------------------|
| **Hurricane, tropical storm or storm surge, any crest**              | **FULL PLAN. Start now.**                 |
| **Flood or coastal flood**, high-end forecast crest **10.6 or more** | **FULL PLAN. Start now.**                 |
| **Flood or coastal flood**, high-end forecast crest **10.0 to 10.5** | **All of this card EXCEPT Kelly's list.** |
| **Flood or coastal flood**, high-end forecast crest **below 10.0**   | No crews. Check again every 6 hours.      |

| **The street floods at 10.0 on the Philadelphia tide gauge. It is the only way out.** Read it at tidesandcurrents.noaa.gov, Philadelphia, datum MLLW. **Zero hour** is when the river is forecast to hit 10.0. **Full plan but river stays below 10.0?** Zero hour is when wind hits 30 mph sustained. |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

| Zero hour: \_\_\_\_\_\_\_\_ | Last load (3 before, or 30 mph wind): \_\_\_\_\_\_\_\_ | First load (watch + 4): \_\_\_\_\_ |
|-----------------------------|--------------------------------------------------------|------------------------------------|

[TABLE]

| **NEVER**                                                                                                               |
|-------------------------------------------------------------------------------------------------------------------------|
| Never come back when the street clears between tides: the big one is next. Never put water on ferrosilicon.             |
| Never close a sprinkler valve, except if Kyle orders it for freezing. Never open the fire pump disconnect.              |
| **Bay 3C:** no paper rolls, cocoa two high only. **Bay 3A:** no tissue, pharma or directory paper. **Bay 3D:** nothing. |
| Never lift outdoors in 30 mph wind. Never leave EMPTY pallets or lift trucks in W3.                                     |

| Tyrone \_\_\_\_\_\_\_\_\_\_\_\_\_\_ | Samir \_\_\_\_\_\_\_\_\_\_\_\_\_\_  | Kelly \_\_\_\_\_\_\_\_\_\_\_\_\_\_ | Mary \_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
|-------------------------------------|-------------------------------------|------------------------------------|-----------------------------------|
| PECO \_\_\_\_\_\_\_\_\_\_\_\_\_\_   | Kyle \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ | Fire 911, office \_\_\_\_\_\_\_    | Trailer pump \_\_\_\_\_\_\_\_\_\_ |

#### 4. Which cargo moves and which stays

The appendix lists all 65 lots. The workbook adds floor, hours and finish time for each. This is the summary. Values are declared values from the November 13 list, which totals \$32.07 million in the river buildings against Penn Harbor's October estimate of about \$31 million.

| **Moves, in order**                | **Units** | **\$ million** | **To**     | **High** | **Why there**                                                                          |
|------------------------------------|-----------|----------------|------------|----------|----------------------------------------------------------------------------------------|
| Ferrosilicon                       | 36        | 0.07           | 2 dry vans | 1        | Makes flammable gas when wet. Kept 50 ft or more from Warehouse 3, trucks and propane. |
| Cocoa, W2, and lot CP26-2641       | 1,028     | 9.02           | 3C         | 2        | Sprinklers here work on city water alone                                               |
| Cocoa, rest of Shed 1              | 492       | 4.22           | 3B         | 3        | 3C is full. 11 ft 9 in, limit is 15 ft                                                 |
| Pharma paper, W2 and Shed 1        | 1,189     | 3.88           | 3B         | 3        | Lightweight paper: 9 ft 6 in, limit is 10 ft                                           |
| Bay 3D lots, coated and linerboard | 282       | 0.62           | 3A         | 4        | 3D floods                                                                              |
| Coated paper, W2                   | 1,171     | 2.60           | 3A         | 4        | 16 ft 8 in, limit is 20 ft                                                             |
| Linerboard, W2, 3 lots             | 645       | 1.31           | 3A         | 4        | 19 ft 4 in, limit is 20 ft                                                             |
| Coated paper, Shed 1, 3 lots       | 505       | 1.22           | 3A         | 4        | Last on the list                                                                       |

| **Stays**                            | **Units** | **\$ million** | **Why it is the right cargo to leave**                                                                                                         |
|--------------------------------------|-----------|----------------|------------------------------------------------------------------------------------------------------------------------------------------------|
| Linerboard, 2 lots W2, 6 lots Shed 1 | 1,978     | 3.98           | Worth less per foot of dry floor than anything we put in 3A, or less per hour. The last 356 sq ft in 3A is worth more with coated paper on it. |
| Pulp                                 | 1,098     | 1.88           | Low value for the time. Re-spot two lots at the walls.                                                                                         |
| Directory paper                      | 834       | 1.15           | Lightweight. Allowed only in 3B, which holds cocoa and pharma worth at least twice as much per foot.                                           |
| Coated paper, 2 lots Shed 1          | 332       | 0.76           | First extra if crews run ahead: 92 of the 142 rolls of CP26-2914 fit the last floor in 3A. See below.                                          |
| Tissue                               | 474       | 0.59           | Bulky. One high only, about \$45 a square foot.                                                                                                |
| Aluminium, zinc, granite             | 612       | 1.39           | Fresh water does not hurt it. Customers must dry aluminium sows before remelting.                                                              |

**Is it the right split?** Cocoa is worth \$91,000 to \$145,000 for each operator hour. What we leave that water can hurt is worth \$13,000 to \$27,000. Ferrosilicon aside, no lot left behind beats any lot we move on both value per hour and value per foot of floor. We also compared the list with a computed best answer for the same hours, floor and sprinkler limits. Ours reaches 99 percent of it without splitting a lot.

**The first extra.** Those 92 rolls would save another \$0.21 million and take 10 of our 22 spare operator hours. We keep them off the list because those hours are all the slack we have. If the list is finished with time left, they go next, 4 high. After them 3A is full.

**Storage rules that decide the bays**

- **Paper weight.** Pharma and directory paper is 36 to 45 g/m², under the 48.8 g/m² line for mediumweight, so it stores under the tissue limits. It cannot go in 3A or 3C.

- **Bay 3C height.** The posted limit is 12 ft, but the heads are at 13 ft and need 18 inches clear. Cocoa three high is 11 ft 9 in, which is too close. Two high is the limit. Cocoa already there follows the same rule.

- **Wet paper and pulp swell.** Rows 01 and 24 sit against the Warehouse 2 block walls. Keep at least 24 inches clear so swelling cargo does not push the wall out. Make this the rule every day, not only in storms.

#### 5. Keeping fire protection in service

Only one thing feeds our sprinklers at full pressure today: an electric pump fed from switchgear that goes under at 11.9. Without it, city pressure is about 36 to 43 psi in the high-demand bays, less than half of what they need. Bay 3C is the exception. It needs 41 psi and city water gives it about 55.

[TABLE]

**The gap we cannot close this winter** is the time between the power going off and re-entry. It is about 12 hours in the design storm if PECO cuts at 11.0, and about 23 if it cuts as we leave. All \$29.3 million in Warehouse 3 is at risk in those hours. There are draft curtains between the bays but no walls. A fire in 3A or 3B could outrun the sprinklers there, spread to 3C, and draw down the same city main. The highest-value cargo still goes to 3C, because a fire that starts there is the one city water can handle. We claim no credit for the trailer pump while nobody is on site. We will ask the rental company for a pump that starts on pressure drop.

**What the diesel pump must not do** is start without a fire. Its package carries 12 hours of fuel, and the site can be empty with no power for 12 to 23 hours. With the switchgear dead, the jockey pump stops too, and the pipes settle toward city pressure, 58 psi. The electric pump starts at 80. A diesel pump set the same way would start at once and could run dry before we are back. The contractor must settle this before we order (Section 9).

**PECO.** The cut at 11.0 is not agreed yet. In the design storm the river goes from 11.0 to 11.9, where it reaches live parts, in about half an hour, in 70 mph wind. Riser pole 17 is on Cramp Street, which is under water by then, so PECO has to be able to open the service from somewhere else. Until we have that in writing, or if PECO has not said yes by 3 hours before the gate closes, PECO cuts the service as the last car leaves. If the high-end forecast crest is below 11.0, the power stays on. If nobody at PECO answers, Samir opens the main breaker, leaves the fire pump on, and tells the Fire Department the switchgear is still live. On return it is treated as live until PECO says otherwise.

**Alarm.** The fire alarm panel runs 24 hours on batteries, and there is no generator on site today. If PECO cuts at 11.0, the batteries last until about 12 hours after re-entry. If PECO cuts as we leave, they run out within an hour of re-entry. So a small generator waits in the upper yard, with a connection ready at the panel, and is started in the first hour. Section 8 says who gets it and when.

**Freezing.** Every sprinkler system here is wet pipe, so once the power is off in cold weather the pipes can freeze and burst. A burst in one building also takes the city water Bay 3C relies on, because all the buildings share one loop, fed through the pump house. We do not yet know how the buildings are heated or what heat survives the power cut (Section 9), so we plan as if none does. If the forecast low is 32°F or lower at any time before heat can be back, Kelly calls Samir and Kyle. Kyle decides for each building by the last load. If he cannot be reached, Samir decides by the same rule. Kyle tells the Fire Department and Penn Harbor of any system that is drained.

- **Warehouse 3 and the pump house** are not drained before we leave. Doors stay shut and heat stays on until the power goes. In the first hour back, Samir reads the temperature at the coldest pipes. Below 40°F, temporary heat goes on, from heaters outside or vented. Any bay we cannot keep at 40°F is shut, drained and walked continuously by the fire watch.

- **Shed 1 and Warehouse 2** lose their heat first. If the forecast low is 25°F or lower, Samir shuts and drains both after the last load. From 26 to 32°F they stay charged and are checked when we are back. After that, with no heat and a freeze forecast, they are drained and the fire watch covers them. Draining leaves \$9.7 million of cargo with no sprinklers, most of it cargo the flood takes anyway, to protect the water for \$29.3 million. The 25°F is our judgment.

#### 6. After the storm

| **After re-entry**                   | **Who**       | **What**                                                                                                                                                                                                                                                                                                                                                                                                                                      |

… (the rest is in the original file)
