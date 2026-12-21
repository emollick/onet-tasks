# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 4417-062\_design\_review\_memo.docx

[Open the file](output/4417-062_design_review_memo.docx) · Word document, 39 KB

**Memo: 4417-062 progressive die, for design review June 18**

**To:** Peter Gutierrez, David Pierce, Carolyn Watson, Matthew Long, Russell Sandoval, Otis Wood, Cheyenne Cole  
**From:** Tool Design, for Amber Rice, Tooling Engineering  
**Date:** June 16, 2026

The die goes in **P-14 at 80 strokes a minute** and runs **1.875 wide** strip, one finished bracket per stroke. It is one tool, 10 stations, with nothing after the press but clean and passivate. It builds to Rev C with no print change. The new layout costs **\$73.90 more per thousand** than the quote, about \$103,500 a year.

##### What each person needs to do

| **Who**  | **Action**                                                                                                                                                                                                            | **By**           |
|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------|
| Russell  | Release .050 301 1/2 hard at 1.875 ±.005 on quote Q-26-0588: four releases of 21,600 lb, 86,400 lb for the year (includes 3% for setup and coil ends). Send all three 2.500 skids to Soto Street to be slit to 1.875. | June 19          |
| Cheyenne | Reissue the quote at 1.875 strip, 2.456 pitch, P-14, 80 a minute. Figures are on page 2.                                                                                                                              | After the review |
| Matt     | Hold about 35 hours a month on P-14 from October, plus tryout time in September. Tell us whether the 32 x 14 slug drop in P-14 is an open hole.                                                                       | June 18          |
| Otis     | Confirm the build hours fit the money left, about \$76,600. Order two 3.50 parallels once Matt answers. All else on the bill of material is in stock except screws and small hardware.                                | June 30          |
| Carolyn  | Agree the burr check at tryout: .004 maximum inside, none on Surface B.                                                                                                                                               | Before tryout    |

##### Why P-14 and not P-11

Two things on this print decide it.

- **The flanges have to bend across the coil.** Their inside radius is .062, or 1.24 times thickness. Half hard 301 needs 1.0 times thickness across the rolling direction and 2.0 along it. In the 2217 style layout the two side bends run along the coil. The lab bent four prototypes that way. They showed orange peel and one had a hairline crack, which note 3 rejects. The tightest bend on 2217 is .156, or 3.1 times thickness, so it can run that way. This part has to sit the other way in the strip, which makes the pitch longer and the strip narrower.

- **The legs have to form down.** Burrs come out on the die side, and note 4 wants Surface B, the outside, free of them. So Surface B faces up and the legs point down. The strip then has to lift .750 to feed, and our standard holds that to 80 strokes a minute. P-11 cannot run below 150, and its 1.00 stroke does not open far enough for that lift.

The die needs 51 tons, worked from the 166 ksi on our coil cert. The other presses drop out this way:

| **Press**        | **Result**                                                                                                   |
|------------------|--------------------------------------------------------------------------------------------------------------|
| P-14             | 51 tons against a 77 ton limit. Needs 417 hours of the 520 open. Shut height, pass line and bolster all fit. |
| P-07             | Limit is 42 tons, and the 30 inch die set is longer than the 28 inch bolster.                                |
| P-11             | Too fast and too short a stroke, as above.                                                                   |
| P-05, P-10, P-16 | P-05 is too small. P-10 is down until February. P-16 has 260 hours open and would need 741.                  |

P-14 is tight. January has 38 open hours and this job takes 35. We miss that month if speed drops below about 73 at 70% uptime, or uptime drops below about 64% at 80.

##### Strip and the stock we have

The part, trims, slot and carrier need at least 1.8475, so 1.875 is the next width Soto Street slits. The width will not change with anything decided at the review, so Russell can release on the 19th. Delivery is seven weeks, about August 7.

The 11,640 lb on hand meets the print but cannot run at 2.500 in this die. Slitting it to 1.875 gives 8,730 lb, about 132,500 parts, or five weeks of production. It costs \$1,862 plus freight and replaces \$29,900 of new strip. With the scrap credit on the drop we are about **\$29,200 ahead**. It should also be the tryout material.

##### Quote change

| **Per 1,000 pieces**        | **CE-0931** | **New**  | **Change** |
|-----------------------------|-------------|----------|------------|
| Material, at \$3.42 a pound | \$177.28    | \$225.21 | +\$47.93   |
| Press                       | \$9.14      | \$35.12  | +\$25.98   |
| Clean, passivate and pack   | \$28.30     | \$28.30  | 0          |
| Total                       | \$214.73    | \$288.63 | +\$73.90   |

The sales price is fixed through next June, so October to June is about \$77,600 we do not recover. Selling the scrap baled would give back \$15.78 per thousand. The quote never carried that, so show it as a separate line if we intend to do it.

##### Other calls in the design

- **The .125 hole is pierced after the tab is formed.** It is .043 from the bend and would pull out of round if pierced flat.

- **Flange overbend is adjustable.** Prototype flanges sprang open about 4.1°. The rotary benders we stock overbend 3° or 6°, and neither lands inside 90° ±1°. The flanges get a cam station. The stocked 6° unit works for the tab.

- **Every cutting and forming edge is a replaceable insert**, as Otis asked. Cutting edges are CPM M4, which our standard requires at this strength.

##### Still open

- **P-14 bolster.** The slug drop is 14 front to back, and so are the die set and the parallels. If it is an open hole, the parallels need a filler plate under them. Nothing else changes, but we need to know before detailing.

- **Budget.** Purchased parts, steel and spares come to about \$9,400 of the \$86,000. I had no tool room hours or rates, so I cannot say yet that the build fits.

- **Reverse load at breakthrough** is an estimate, 8 tons against the 11 ton limit, with the punches staggered. Measure it at tryout.

- **Assumptions** are listed on the last tab of the calc workbook. The main one is shear strength, 117,000 psi. Our standard only lists annealed stainless at 75,000, which would have made P-07 look big enough.

## 4417-062\_die\_calculations.xlsx

[Open the file](output/4417-062_die_calculations.xlsx) · Excel workbook, 49 KB

**Sheet: Summary**

| 4417-062 progressive die: calculation summary |   |   |   |
|---|---|---|---|
| Result | Value | Unit | Note |
| Press | P-14 |   | The only press that passes every check. See Press choice. |
| Required press force | 51.3999 | tons | Limit 77 (70% of 110) |
| Reverse load, estimated | 8.054 | tons | Limit 11 |
| Speed | 80 | spm | Held by the .750 strip lift |
| Press hours a year | 416.667 | hr | 520 open |
| Strip width | 1.875 | in | 301 1/2 hard, .050 |
| Pitch | 2.456 | in | One part per stroke, 10 stations |
| Flat blank, along coil | 2.306 | in |   |
| Flat blank, across coil | 1.329 | in |   |
| Shut height with parallels | 12.97 | in | Press 12.00 to 14.00 |
| Pass line | 8 | in | Feeder 6.00 to 8.50 |
| Load center, left-right / front-back | -0.47 / 0.12 | in | From slide center, limit 1.50 |
| Material per 1,000 | 225.212 | \$ | Quote carried 177.28 |
| Press per 1,000 | 35.119 | \$ | Quote carried 9.14 |
| Total per 1,000 | 288.631 | \$ | Quote carried 214.73 |
| Change per year | 103466 | \$ | At 1,400,000 pieces |
| Saved by reslitting the stock | 29187.3 | \$ | Once, before freight |
| Purchased items and steel, with spares | 9429.11 | \$ | Labor not estimated. Capital is 86,000. |
| Drawing: 4417-062\_die\_layout.dxf and .pdf. Standard: TDS-210 Rev G. Part: 4417-062 Rev C. |   |   |   |

**Sheet: Inputs**

| Inputs (blue on yellow = entered, all else is calculated) |   |   |   |
|---|---|---|---|
| Item | Value | Unit | Source |
| Stock thickness T | 0.05 | in | Print 4417-062 Rev C, note 1 |
| Width over flanges | 1.25 | in | Print |
| Flange height | 0.625 | in | Print |
| Flange inside radius | 0.062 | in | Print |
| Base front to back | 0.8 | in | Print |
| Overall front to back, over tab | 1 | in | Print |
| Tab height | 0.45 | in | Print |
| Tab inside radius | 0.125 | in | Print |
| Tab width | 0.5 | in | Print |
| Flange corner radius | 0.12 | in | Print |
| Flange hole height from surface B | 0.4 | in | Print, critical |
| Dia .375 hole from base edge | 0.35 | in | Print |
| Dia .125 hole from base edge | 0.72 | in | Print |
| Tensile strength for forces | 166400 | psi | Mill cert 7K4402, head end. Higher than the 150 ksi minimum, and the 1/2 hard spec has no maximum. |
| Shear strength / tensile strength | 0.7 |   | Designer set. TDS-210 Table 5-1 lists 300 series annealed only (75,000 psi). Table 5-1 values run about .65 to .8 of typical tensile. |
| Shear strength used | 117000 | psi | Rounded up to the next 1,000 |
| Density | 0.286 | lb/cu in | Soto Street data |
| Annual volume | 1400000 | pc | P. Gutierrez, 6/8/2026 |
| Uptime | 0.7 |   | TDS-210 sec. 9 |
| Speed limit with lift over .50 | 80 | spm | TDS-210 sec. 8 |

**Sheet: Flat development**

| Flat development (TDS-210 sec. 3) |   |   |   |
|---|---|---|---|
| Item | Value | Unit | Basis |
| K, flange bends (R/T = 1.24) | 0.38 |   | Table 3-1 |
| K, tab bend (R/T = 2.50) | 0.42 |   | Table 3-1 |
| Bend allowance, flange | 0.1272 | in | 1.5708 x (R + K T) |
| Bend allowance, tab | 0.2293 | in |   |
| Base flat between flange bend tangents | 1.026 | in |   |
| Flange straight above tangent | 0.513 | in |   |
| Flat length over flanges (runs along the coil) | 2.306 | in |   |
| Flat length over tab (runs across the coil) | 1.329 | in |   |
| Flange hole from part center, flat | 0.928 | in | Equals .225 in from the flat end |
| Check against the prototypes (PL-2608) |   |   |   |
| Prototype blank length, K .44 | 2.316 | in | PL-2608 |
| Average flange height measured | 0.63 | in | PL-2608, both flanges |
| K that the prototypes actually show | 0.377 |   | Taken with the base at 1.250 over the block. Agrees with the .38 in Table 3-1, not the .44 from CAD. |
| Tab height predicted from 1.331 prototype blank | 0.4517 | in | Measured average .451 |
| Holes near bends |   |   |   |
| Dia .190 hole edge to flange bend tangent | 0.193 | in | 3.9T. Pierce in the flat. |
| Dia .125 hole edge to tab bend tangent | 0.0425 | in | Under 1T. It would pull out of round if pierced flat, so it is pierced at station 9 after the tab is down. |
| Metal between dia .375 and dia .125 holes | 0.12 | in | Under the .125 die wall minimum, so these two cannot share a die section anyway. |
| Bend direction |   |   |   |
| Flange inside radius / T | 1.24 | T |   |
| Minimum with the bend line across the coil (good way) | 1 | T | Soto Street, 1/2 hard |
| Minimum with the bend line along the coil (bad way) | 2 | T | Soto Street, 1/2 hard |
| Flange bends across the coil | OK |   | Prototypes 1 to 30, bent this way, were clean at 10X |
| Flange bends along the coil | NO |   | Prototypes 31 to 34, bent this way, showed orange peel and one had a hairline. Print note 3 rejects that. |
| Tab bend, 2.5T | OK |   | Good in either direction |

**Sheet: Strip**

| Strip width and pitch (TDS-210 sec. 4) |   |   |   |
|---|---|---|---|
| Item, front edge to rear edge | Minimum | Used | Basis |
| Edge trim at the tab | 0.0625 | 0.075 | Slit edge is not a part edge. .0125 over minimum covers the +/-.005 slit tolerance. |
| Part, tab tip to base edge | 1.329 | 1.329 | Flat development |
| Slot between base and carrier | 0.15 | 0.15 | 3T punch width at 125 ksi and over |
| Carrier, with .156 pilot hole | 0.306 | 0.321 | .300 carrier, or pilot plus 1.5T each side. The pilot governs. |
| Strip width | 1.8475 | 1.875 | Next 1/16 above the minimum. Soto Street slits in 1/16 steps. |
| Next 1/16 above the minimum |   | 1.875 | Check |
| Pilot hole edge to strip edge | 0.075 | 0.0825 |   |
| Along the coil |   | Value | Basis |
| Part length |   | 2.306 |   |
| Slot between parts |   | 0.15 | 3T minimum parting punch |
| Pitch |   | 2.456 |   |
| Why the old layout does not carry over |   |   |   |
| Quote: 2.500 wide, 1.450 pitch |   | 1.479 | Part turned 90 degrees needs at least this pitch, so 1.450 does not fit the part with a 3T slot. |
| Width needed if the flanges run across the strip |   | 2.431 | Trims only. A .300 side carrier and slot would add .450 more. 2.500 does not hold a side carrier. |
| Smallest bend radius on die 2217 |   | 0.156 | 3.1T, so it can bend along the coil. This part is 1.24T and cannot. |
| Stations |   |   |   |
| Station | Position, in | Pilot | Work |
| 1 | 0 | - | Pierce pilot hole, dia .375, 2 x dia .190. Trim tab tip. |
| 2 | 2.456 | Yes | Cut rear T-slot between this part and the one behind it (boundary 2/3) |
| 3 | 4.912 | Yes | Cut front notch between tabs (boundary 3/4). Each part is then held only by its .800 bridge. |
| 4 | 7.368 | Yes | Idle. Misfeed pilot. |
| 5 | 9.824 | Yes | Form tab down, 6 degree rotary bender |
| 6 | 12.28 | Yes | Form both flanges down to 90 degrees |
| 7 | 14.736 | Yes | Idle |
| 8 | 17.192 | Yes | Overbend flanges with adjustable cams |
| 9 | 19.648 | Yes | Pierce dia .125 next to the formed tab |
| 10 | 22.104 | - | Cut the bridge slug. Chop the carrier at the end of the die. |

**Sheet: Cutting**

| Cutting length and force by punch |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Punch | Cut | Station | Length, in | How the length is made up | Force, tons | X from sta 1, in | Y from front edge, in | Stagger group |
| P1 | Pilot hole punch, dia .1560 | 1 | 0.4901 | PI x .1560 | 1.4335 | 0 | 1.714 | 3 |
| P2 | Dia .375 hole punch, .3780 point | 1 | 1.1875 | PI x .3780 | 3.4735 | 0 | 1.054 | 3 |
| P3 | Dia .190 flange hole, trailing, .1920 point | 1 | 0.6032 | PI x .1920 | 1.7643 | -0.928 | 1.004 | 3 |
| P4 | Dia .190 flange hole, leading, .1920 point | 1 | 0.6032 | PI x .1920 | 1.7643 | 0.928 | 1.004 | 3 |
| P5 | Tab tip trim | 1 | 0.69 | Tab width + .02 overlap each side, plus two .075 ends | 2.0183 | 0 | 0.067 | 1 |
| P6 | Rear T-slot (flange ends and bridge) | 2 | 4.817 | Bar top, 2 bar ends, bar bottom each side of the leg, two R.12 corners, 2 leg sides, leg end | 14.0897 | 3.684 | 1.351 | 1 |
| P7 | Front notch (tab sides, flange front edges) | 3 | 3.053 | 2 tab sides, 2 flange edges, two R.12 corners, 2 short sides up to the T-slot | 8.93 | 6.14 | 0.52 | 2 |
| P8 | Dia .125 hole, .1280 point, after tab form | 9 | 0.4021 | PI x .1280 | 1.1762 | 19.648 | 0.684 | 3 |
| P9 | Cutoff, bridge slug | 10 | 1.6 | Both sides of the .800 bridge | 4.68 | 22.104 | 1.479 | 2 |
| P10 | Carrier chop at die end | 10 | 0.321 | Carrier width | 0.9389 | 23.55 | 1.715 | 2 |
|   | Total |   | 13.7671 |   | 40.2687 |   |   |   |
| X and Y are the centroids of the metal each punch actually cuts, taken from the drawing geometry. The same model rebuilt the part from the punch outlines and it matches the flat blank. |   |   |   |   |   |   |   |   |
| Cut release and snap-through |   |   |   |   |   |   |   |   |
| Group | Punches |   | Length, in | Punch length | Force, tons |   |   |   |
| 1 | T-slot, tab tip |   | 5.507 | 3.6 | 16.1079 |   |   |   |
| 2 | Notch, cutoff, carrier chop |   | 4.974 | 3.55 | 14.5489 |   |   |   |
| 3 | Round punches |   | 3.2861 | 3.5 | 9.6119 |   |   |   |
|   | Share of the largest group that comes back as reverse load |   |   | Assumed. Not measured here. Set high on purpose, stiff straight-side press. | 0.5 |   |   |   |
|   | Reverse load, staggered |   |   | One T step between groups | 8.054 |   |   |   |
|   | Reverse load if nothing is staggered |   |   | Over the 11 ton limit on P-14, so the stagger stays in | 20.1344 |   |   |   |

**Sheet: Forces**

| Required press force and center of load (TDS-210 sec. 5) |   |   |   |
|---|---|---|---|
| Item | Value | Unit | Basis |
| Stripping, 15% of cutting | 6.0403 | tons |   |
| Tab form, one 90 degree bend | 0.1154 | tons | Rp .125, Rd .125 |
| Flange form, two bends | 0.4676 | tons | Rp .125, Rd .062 |
| Flange overbend, two sides | 0.4676 | tons | Taken equal to the first form |
| Nitrogen cylinders NG-150-100 | 10 | pc | Stripper and forming pad |
| Stripper travel, new die | 0.625 | in |   |
| Grind life | 0.25 | in | TDS-210 Class A |
| Stripper travel, end of grind life | 0.875 | in | Limit is 90% of 1.00 stroke = .900 |
| Force per cylinder at contact | 1680 | lb | DCS list |
| Force per cylinder at full stroke | 2100 | lb | DCS list |
| Cylinder force at bottom, all | 9.7125 | tons | Press has to compress this |
| Cylinder force at contact, all | 8.4 | tons | Has to beat stripping plus lifters |
| Lifters: 12 at 45 lb, 14 pins at 14 lb | 0.368 | tons | DCS list |
| Stripping check | OK |   | Contact force covers stripping and lifters |
| Spring force not already counted as stripping | 3.6722 | tons | TDS-210 sec. 5 |
| REQUIRED PRESS FORCE | 51.3999 | tons | Straight total, no credit for stagger |
| Same total if annealed shear strength (75,000) were used | 36.9444 | tons | Wrong for this stock. It would make 60 tons look like enough. |
| How far the answer moves with shear strength |   |   |   |
| Shear / tensile | At 166.4 ksi | At 175 ksi | Note |
| 0.6 | 45.4938 | 47.2698 |   |
| 0.7 | 51.2209 | 53.2929 | Design value is the 166.4 ksi column |
| 0.8 | 56.948 | 59.316 | P-14 limit is 77. P-07 limit is 42. |
| Center of load, from station 1 and the front strip edge |   |   |   |
| Load | Tons | X, in | Y, in |
| P1, cutting plus stripping | 1.6485 | 0 | 1.714 |
| P2, cutting plus stripping | 3.9945 | 0 | 1.054 |
| P3, cutting plus stripping | 2.029 | -0.928 | 1.004 |
| P4, cutting plus stripping | 2.029 | 0.928 | 1.004 |
| P5, cutting plus stripping | 2.321 | 0 | 0.067 |
| P6, cutting plus stripping | 16.2032 | 3.684 | 1.351 |
| P7, cutting plus stripping | 10.2695 | 6.14 | 0.52 |
| P8, cutting plus stripping | 1.3526 | 19.648 | 0.684 |
| P9, cutting plus stripping | 5.382 | 22.104 | 1.479 |
| P10, cutting plus stripping | 1.0798 | 23.55 | 1.715 |
| Tab form, sta 5 | 0.1154 | 9.824 | 0.5 |
| Flange form, sta 6 | 0.4676 | 12.28 | 1.004 |
| Overbend, sta 8 | 0.4676 | 17.192 | 1.004 |
| Springs above stripping | 3.6722 | 9.824 | 0.925 |
| Lifters | 0.368 | 10.231 | 1.365 |
| Center of load | 51.3999 | 6.7796 | 1.0531 |
| Placement on P-14 | Value | Unit | Basis |
| Die set center from station 1 | 10.75 | in | Drawing |
| Die set center from front strip edge | 0.9375 | in | Drawing |
| Die set moved right of slide center | 3.5 | in | Placement on the bolster |
| Load center from slide center, left-right | -0.4704 | in | Minus is left. Limit 1.50. |
| Load center from slide center, front-back | 0.1156 | in | Plus is to the rear. Limit 1.50. |
| Die set right end from slide center | 18.5 | in | Bolster half length is 21.0 |
| Last slug opening from slide center | 15.279 | in | Slug drop half length is 16.0 |

**Sheet: Press choice**

| Press choice: the six coil presses in Building 3 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Check | P-05 | P-07 | P-10 | P-11 | P-14 | P-16 | Need |
| Rated tons | 30 | 60 | 150 | 80 | 110 | 200 |   |
| Max snap-through, tons | 3 | 6 | 15 | 12 | 11 | 20 |   |
| Stroke, in | 2.5 | 3.5 | 4 | 1 | 3 | 8 |   |
| Slowest speed, spm | 60 | 50 | 35 | 150 | 40 | 20 |   |
| Fastest speed, spm | 150 | 120 | 90 | 600 | 110 | 45 |   |
| Bolster, left-right, in | 20 | 28 | 48 | 36 | 42 | 60 |   |
| Shut height to bed, in | 12.25 | 17 | 22 | 15.5 | 19 | 28 |   |
| Bolster thickness, in | 2.5 | 3.5 | 5 | 4 | 4.5 | 6 |   |
| Slide adjustment, in | 2 | 2.75 | 4 | 2 | 3 | 6 |   |
| Pass line low, in | 2.5 | 4.5 | 6.5 | 4 | 6 | 8 |   |
| Pass line high, in | 4.5 | 7.5 | 10 | 6.5 | 8.5 | 13 |   |
| Burden, \$/hr | 68 | 84 | 126 | 96 | 118 | 142 |   |
| Open hours, Oct 26 to Sep 27 | 2205 | 1150 | 505 | 1000 | 520 | 260 | Press data workbook, Open hours |
| Tightest month, hours | 160 | 88 | 0 | 75 | 38 | 18 |   |
| Status | Running | Running | Down to Feb 2027 | Running | Running | Running |   |
| 70% of rating, tons | 21 | 42 | 105 | 56 | 77 | 140 | TDS-210 sec. 5 |
| Speed this die can run, spm | 80 | 80 | 80 | 0 | 80 | 45 | 80 spm limit with .750 lift. 0 = press cannot run that slow. |
| Press hours needed a year | 416.667 | 416.667 | 416.667 | - | 416.667 | 740.741 | Volume / (spm x 60 x 70%) |
| Result | P-05 | P-07 | P-10 | P-11 | P-14 | P-16 | Rule |
| Tonnage | NO | NO | OK | OK | OK | OK | Required force within 70% of rating |
| Reverse load | NO | NO | OK | OK | OK | OK | Estimate, see Cutting tab |
| Speed range | OK | OK | OK | NO | OK | OK | Press can run at 80 spm or slower |
| Stroke opens enough to feed | OK | OK | OK | NO | OK | OK | Lift .750 + stripper .625 + pilot .250 = 1.625 |
| 30 in die set fits the bolster | NO | NO | OK | OK | OK | OK |   |
| Hours in the year | OK | OK | OK | NO | OK | NO | Open hours cover the need |
| Available October 1 | OK | OK | NO | OK | OK | OK | Press data sheet |
| ALL CHECKS | NO | NO | NO | NO | USE | NO |   |
| P-14 hours by month |   |   |   |   |   |   |   |
| Month | Oct-Dec low | Jan | 12 months |   |   |   |   |
| Open hours | 40 | 38 | 520 |   |   |   |   |
| Needed at 80 spm | 34.7222 | 34.7222 | 416.667 |   |   |   |   |
| Left over | 5.2778 | 3.2778 | 103.333 |   |   |   |   |
| Slowest speed that still fits January, spm |   | 73.0994 |   |   |   |   | Press time has to hold near 80 spm |

**Sheet: Die height and feed**

| Height stack, slide adjustment, pass line and feed timing on P-14 |   |   |   |
|---|---|---|---|
| Item | Value | Unit | Basis |
| Parallel PL-350 | 3.5 | in |   |
| Lower shoe, DS-3014 | 2 | in |   |
| Lower backing plate | 0.5 | in |   |
| Die retainer and inserts | 1.25 | in |   |
| Die face above bolster | 7.25 | in |   |
| Round punch length | 3.5 | in | DCS list |
| Round punch entry into die | 0.03 | in | Shortest group. Notch group .080, T-slot group .130. |
| Upper backing plate | 0.5 | in |   |
| Upper shoe, DS-3014 | 1.75 | in |   |
| SHUT HEIGHT, parallels included | 12.97 | in |   |
| Press opening above bolster, adjustment up | 14.5 | in | SDAU is measured to the bed, so the 4.50 bolster comes off |
| Same, adjustment down | 11.5 | in |   |
| Adjustment left upward | 1.53 | in | TDS-210 minimum .50 |
| Adjustment left downward | 1.47 | in | TDS-210 minimum .50 |
| Downward adjustment left after .250 grind top and bottom, no shims | 0.97 | in |   |
| Stripper to punch retainer, closed, new die | 1.17 | in | Has to stay over .250 for grinding |
| Lift and pass line |   |   |   |
| Leg below the strip | 0.575 | in | Formed down |
| Clearance while feeding, minimum | 0.06 | in | TDS-210 sec. 4 |
| Lift needed | 0.635 | in |   |
| Lift used, SL-62-75 | 0.75 | in | DCS list, full travel |
| Clearance while feeding | 0.175 | in |   |
| PASS LINE above bolster | 8 | in | P-14 feeder range 6.00 to 8.50 |
| Feed window |   |   |   |
| P-14 stroke | 3 | in | Press data |
| Slide height when the pilot reaches the lifted strip | 1.625 | in | Lift + stripper travel + pilot beyond the stripper |
| Feed window to set | 160 | deg | Centered on top of stroke. Controller allows 180. |
| Slide height at the end of the window | 1.7605 | in | Crank motion, connecting rod ignored |
| Feed done before the pilot enters | OK |   |   |
| Slide height at the end of a 180 degree window | 1.5 | in | Lower than the pilot contact height, so do not use the full 180 |
| Time to feed one pitch at 80 spm | 0.3333 | s |   |
| Average feed speed | 7.368 | in/s |   |
| P-11: slide height at the end of its fixed 180 degree window | 0.5 | in | Half of the 1.00 stroke. The strip is still .750 up. P-11 also cannot run below 150 spm. |

**Sheet: Clearance and sizes**

| Cutting clearance and cutting sizes (TDS-210 sec. 6) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Clearance per side, % of T | 0.1 |   |   |   |   |   |
| Clearance per side, in | 0.005 |   |   |   |   |   |
| Basis: Table 6-1 gives 8% for annealed 300 series and leaves other tempers to the designer. 1/2 hard at 35 HRC breaks earlier and is harder on edges, so 10%. Burr has to stay under .004 on the inside (note 4). Check burr at tryout and set the sharpening interval from it. |   |   |   |   |   |   |
| Every cut removes a slug and the part stays on the strip, so the punch sets the size and the clearance goes on the die. |   |   |   |   |   |   |
| Cut | Print low | Print high | Punch | Die opening | Punch in limits? | Stock item and reason |
| Dia .375 | 0.375 | 0.379 | 0.378 | 0.388 | OK | PP-500-35-PT. The .375 shank stops at .3745. Die opening in insert 15. |
| Dia .190, 2 places | 0.189 | 0.193 | 0.192 | 0.202 | OK | PP-312-35-PT, button DB-500-M4 |
| Dia .125 | 0.124 | 0.129 | 0.128 | 0.138 | OK | PP-250-35-PT, die opening in the station 9 anvil |
| Pilot hole dia .156 |   |   | 0.156 | 0.166 | - | PP-250-35-PT, die opening in insert 15. Pilot .1545. |
| T-slot and cutoff width |   |   | 0.15 | 0.16 | - | Wire cut to outline, die outline .005 larger all around |
| Front notch width |   |   | 1.956 | 1.966 | - | Sets the .500 tab width |
| Tab tip trim width |   |   | 0.54 | 0.55 | - | Laps the notch .020 each side |
| Round punches are sized near the top of the hole tolerance because they wear smaller. |   |   |   |   |   |   |
| Stress on the .128 punch, psi | 182812 |   |   |   |   |   |
| Well under the compressive strength of hardened M4. Guide this punch in the stripper. |   |   |   |   |   |   |
| Cutoff punch: set the part side .003 away from the finished base edge so it cannot undercut the T-slot edges next to it. The step stays inside the +/-.010 on the .800 dimension. |   |   |   |   |   |   |

**Sheet: Springback**

| Springback and overbend (PL-2608) |   |   |   |   |
|---|---|---|---|---|
| Bend | Opens, deg | With 3 deg unit | With 6 deg unit | Result |
| Flange left, prototype average | 4 | 91 | 88 | Print 90 +/-1. 3 degree unit leaves it open, 6 degree unit closes it too far. |
| Flange right, prototype average | 4.2 | 91.2 | 88.2 | Same |
| Tab, prototype average | 6.4 | 93.4 | 90.4 | Print 90 +/-1.5. 6 degree unit works. |
| Adjusted for the stronger production coil (springback taken in proportion to tensile) |   |   |   |   |
| Bend | At 158 ksi (lab) | At 166.4 ksi (cert) | At 175 ksi (high) | Result |
| Flange opens, average | 4.1 | 4.318 | 4.5411 | Set the station 8 cams to about 4.3 degrees at tryout. Make them adjust from 2 to 8. |
| Tab opens, average | 6.4 | 6.7403 | 7.0886 |   |
| Tab angle after the 6 degree unit | 90.4 | 90.7403 | 91.0886 | All inside 91.5 |
| Flanges are wiped to 90 at station 6 and overbent at station 8 by shim-adjusted cams against an anvil relieved 8 degrees. The stocked rotary units have a fixed overbend and neither one lands a flange inside 90 +/-1. |   |   |   |   |

**Sheet: Material and cost**

| Material, existing stock and quote change |   |   |   |   |
|---|---|---|---|---|
| Per 1,000 pieces | Quote CE-0931 | This layout | Change | Basis |
| Strip width, in | 2.5 | 1.875 | -0.625 |   |
| Pitch, in | 1.45 | 2.456 | 1.006 |   |
| Gross weight per piece, lb | 0.0518 | 0.0659 | 0.014 | Width x pitch x T x density |
| Price, \$/lb | 3.42 | 3.42 | 0 | Needs 20,000 lb per release and a blanket over 60,000 lb a year. Q-26-0588. |
| Material | 177.284 | 225.212 | 47.9279 |   |
| Speed, spm | 250 | 80 | -170 |   |
| Press rate, \$/hr | 96 | 118 | 22 | P-11 and P-14, FY26 burden |
| Pieces per hour | 10500 | 3360 | -7140 | 70% uptime |
| Press | 9.1429 | 35.119 | 25.9762 |   |
| Clean and passivate | 21.5 | 21.5 | 0 | Unchanged |
| Pack | 6.8 | 6.8 | 0 | Unchanged |
| Total per 1,000 | 214.727 | 288.631 | 73.9041 |   |
| Total per year | 300618 | 404084 | 103466 | 1,400,000 pieces |
| October 2026 to June 2027, sales price fixed |   |   | 77599.3 | Nine months at level volume |
| Scrap credit, not in the quote or in the figures above |   |   |   |   |
| Flat part area, sq in | 1.9139 |   |   | From the drawing |
| Part weight, lb | 0.0274 |   |   |   |
| Material use | 0.4156 |   |   |   |
| Credit per 1,000 at \$.41/lb baled | 15.7779 |   |   | Only if scrap is really baled and sold back. Keep it as its own line. |
| Credit per year | 22089.1 |   |   |   |
| Existing stock, tags C-23655, C-23656, C-23657 |   |   |   |   |
| Weight on hand, lb | 11640 |   |   |   |
| Strip at 1.875 after reslit, lb | 8730 |   |   |   |
| Parts from it | 132571 |   |   |   |
| Months of production | 1.1363 |   |   |   |
| Reslit charge, \$.16 per input lb | 1862.4 |   |   |   |
| New strip it replaces, at \$3.42 | 29856.6 |   |   |   |
| Credit on the .625 drop at \$.41 | 1193.1 |   |   |   |
| Cash saved against buying new and leaving it on the shelf | 29187.3 |   |   |   |
| Alternative: bale all of it | 4772.4 |   |   |   |
| Freight on the reslit is not quoted. The cert (166 ksi, 35 HRC, .0499 to .0503) meets the print. One 1.875 strip comes out of each 2.500 coil. It cannot run at 2.500 because the lifters, front notch and tab trim are placed for a 1.875 edge. |   |   |   |   |
| What Russell orders |   |   |   |   |
| Allowance for setup, coil ends and tryout | 0.03 |   |   | Assumed |
| Strip needed, first year, lb | 94957.9 |   |   |   |
| New strip after the reslit, lb | 86227.9 |   |   |   |
| Release size, four releases, lb | 21600 |   |   | Over 20,000, so each release earns \$3.42 |
| Coil weight at 1.875, lb | 609.375 |   |   | 325 lb per inch of width, Soto Street maximum |
| Pieces per coil | 9253.78 |   |   |   |
| Two parts per stroke, looked at and dropped |   |   |   |   |
| Required force, about twice, tons | 102.8 |   |   | P-14 limit is 77. P-16 would carry it but has 260 open hours against about 370 needed at 45 spm. |

**Sheet: Bill of material**

| Bill of material, 4417-062 progressive die |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Item | Description | Stock no. | Qty | Material | Cost basis qty | Basis unit | Unit cost, \$ | Cost, \$ | On hand / lead | Note |
|   | Die set and plates |   |   |   |   |   |   |   |   |   |
| 1 | DIE SET, STEEL 30 X 14, 4-POST BALL BEARING | DS-3014 | 1 | Steel | 1 | ea | 2475 | 2475 | 1 on hand | Lower shoe 2.00, upper 1.75. DS-2814 is .10 short of the plate length plus 1.25 each end. |
| 2 | PARALLEL 3.50 X 1.50 X 14 | PL-350 | 6 | Ground steel | 6 | ea | 76 | 456 | Order 2, 1 wk | Confirm P-14 bolster opening first. |
| 3 | LOWER BACKING PLATE .50 X 6 X 25.6 | TS-414-50-6 | 1 | 4140 PH | 26 | in | 1.2 | 31.2 | 72 in on hand |   |
| 4 | DIE RETAINER 1.25 X 6 X 25.6 | TS-414-125-6 | 1 | 4140 PH | 26 | in | 3 | 78 | 72 in on hand | Pocketed for inserts 8 to 12, 15, 25, 27, 29, 32. Trough .75 deep from station 6 on. |
| 5 | STRIPPER PLATE 1.25 X 6 X 25.6, GUIDED | TS-A2-125-6 | 1 | A2 58-60 HRC | 26 | in | 5.25 | 136.5 | 72 in on hand |   |
| 6 | PUNCH RETAINER 1.00 X 6 X 26 | TS-414-100-6 | 1 | 4140 PH | 26.5 | in | 2.4 | 63.6 | 72 in on hand |   |
| 7 | UPPER BACKING PLATE .50 X 6 X 26 | TS-414-50-6 | 1 | 4140 PH | 26.5 | in | 1.2 | 31.8 | 72 in on hand | Items 3 and 7 use 52.5 in of the 72 on hand. |
|   | Die inserts |   |   |   |   |   |   |   |   |   |
| 8 | DIE INSERT, REAR T-SLOT | TS-CPM-125-4 | 1 | CPM M4 62-64 HRC | 1 | in | 14.83 | 14.83 | 24 in on hand | 1.25 thick inserts are nested across the 4 in width. |
| 9 | DIE INSERT, FRONT NOTCH | TS-CPM-125-4 | 1 | CPM M4 62-64 HRC | 1.4 | in | 14.83 | 20.762 | 24 in on hand |   |
| 10 | DIE INSERT, TAB TIP TRIM | TS-CPM-125-4 | 1 | CPM M4 62-64 HRC | 0.5 | in | 14.83 | 7.415 | 24 in on hand |   |
| 11 | DIE INSERT, CUTOFF AND STA 10 SUPPORT | TS-CPM-125-4 | 1 | CPM M4 62-64 HRC | 0.6 | in | 14.83 | 8.898 | 24 in on hand |   |
| 12 | ANVIL AND DIE INSERT, STA 9 Ø.138 | TS-CPM-125-4 | 1 | CPM M4 62-64 HRC | 0.5 | in | 14.83 | 7.415 | 24 in on hand | A .500 button would stick out past the tab, so the hole is cut in the anvil. |
| 13 | LOWER BLADE, CARRIER CHOP | TS-CPM-100-4 | 1 | CPM M4 62-64 HRC | 0.8 | in | 11.87 | 9.496 | 24 in on hand |   |
| 14 | DIE BUTTON .500 OD, .2020 HOLE | DB-500-M4 | 2 | PM M4 | 2 | ea | 43 | 86 | 10 on hand |   |
| 15 | DIE INSERT, STA 1, Ø.3880 AND Ø.1660 | TS-CPM-125-4 | 1 | CPM M4 62-64 HRC | 0.5 | in | 14.83 | 7.415 | 24 in on hand | Two stock buttons here would leave only .035 between their pockets. |
|   | Punches |   |   |   |   |   |   |   |   |   |
| 16 | PUNCH, REAR T-SLOT, 3.600 LONG | TS-CPM-100-4 | 1 | CPM M4 62-64 HRC, TiCN | 1.9 | in | 11.87 | 22.553 | 24 in on hand |   |
| 17 | PUNCH, FRONT NOTCH, 3.550 LONG | TS-CPM-100-4 | 1 | CPM M4 62-64 HRC, TiCN | 2.2 | in | 11.87 | 26.114 | 24 in on hand |   |
| 18 | PUNCH, TAB TIP TRIM, HEELED, 3.600 LONG | TS-CPM-100-4 | 1 | CPM M4 62-64 HRC, TiCN | 0.8 | in | 11.87 | 9.496 | 24 in on hand |   |
| 19 | PUNCH, CUTOFF, 3.550 LONG | TS-CPM-100-4 | 1 | CPM M4 62-64 HRC, TiCN | 1.1 | in | 11.87 | 13.057 | 24 in on hand |   |
| 20 | PUNCH, CARRIER CHOP, 3.550 LONG | TS-CPM-100-4 | 1 | CPM M4 62-64 HRC, TiCN | 0.7 | in | 11.87 | 8.309 | 24 in on hand |   |
| 21 | PUNCH .1560 POINT, PILOT HOLE | PP-250-35-PT | 1 | PM M4, TiCN | 1 | ea | 50 | 50 | 10 on hand |   |
| 22 | PUNCH .3780 POINT | PP-500-35-PT | 1 | PM M4, TiCN | 1 | ea | 53 | 53 | 10 on hand | .375 shank stops at a .3745 point. |
| 23 | PUNCH .1920 POINT | PP-312-35-PT | 2 | PM M4, TiCN | 2 | ea | 50 | 100 | 10 on hand |   |
| 24 | PUNCH .1280 POINT, STA 9 | PP-250-35-PT | 1 | PM M4, TiCN | 1 | ea | 50 | 50 | 10 on hand |   |
|   | Forming details |   |   |   |   |   |   |   |   |   |
| 25 | ANVIL, TAB FORM, STA 5, R.125 | TS-CPM-125-4 | 1 | CPM M4 62-64 HRC | 0.5 | in | 14.83 | 7.415 | 24 in on hand |   |
| 26 | ROTARY BENDER, 6° OVERBEND, TAB | RB-100-6 | 1 | Purchased | 1 | ea | 465 | 465 | 2 on hand |   |
| 27 | ANVIL, FLANGE FORM, STA 6, R.062 | TS-CPM-125-4 | 1 | CPM M4 62-64 HRC | 0.5 | in | 14.83 | 7.415 | 24 in on hand |   |
| 28 | FLANGE FORM STEEL, R.125 NOSE, POLISHED | TS-CPM-100-4 | 2 | CPM M4 62-64 HRC, TiCN | 2.2 | in | 11.87 | 26.114 | 24 in on hand |   |
| 29 | ANVIL, OVERBEND, STA 8, 8° RELIEF | TS-CPM-125-4 | 1 | CPM M4 62-64 HRC | 0.5 | in | 14.83 | 7.415 | 24 in on hand |   |
| 30 | CAM SLIDE, OVERBEND, SHIM ADJUSTED | TS-D2-125-4 | 2 | D2 60-62 HRC | 2.5 | in | 4.33 | 10.825 | 72 in on hand |   |
| 31 | CAM DRIVER, OVERBEND | TS-D2-100-4 | 2 | D2 60-62 HRC | 2 | in | 3.47 | 6.94 | 72 in on hand |   |
| 32 | SUPPORT BLOCK, IDLE STA 7 | TS-D2-125-4 | 1 | D2 60-62 HRC | 1.4 | in | 4.33 | 6.062 | 72 in on hand |   |
|   | Purchased components |   |   |   |   |   |   |   |   |   |
| 33 | NITROGEN CYLINDER 1.50 DIA, 1.00 STROKE | NG-150-100 | 10 | Purchased | 10 | ea | 162 | 1620 | 12 on hand | .625 travel new, .875 after .250 grind. Limit is .900. |
| 34 | STOCK GUIDE LIFTER, HOOKED, .75 TRAVEL | SL-62-75 | 12 | Purchased | 12 | ea | 52 | 624 | 12 on hand | Uses all 12 on hand. |
| 35 | SPRING LIFTER PIN, SET TO .75 | LP-31-87 | 14 | Purchased | 14 | ea | 12 | 168 | 20 on hand |   |
| 36 | PILOT .1545, SPRING LOADED, IN STRIPPER | PT-156 | 7 | M2 | 7 | ea | 26 | 182 | 8 on hand | Stations 2, 3 and 5 to 9. |
| 37 | MISFEED PILOT SWITCH, STA 4 | SN-PM01 | 1 | Purchased | 1 | ea | 145 | 145 | 4 on hand | .187 tip ground to .150 for the .156 pilot hole. |
| 38 | INDUCTIVE PROX, STOCK END AND BUCKLE | SN-IP08 | 2 | Purchased | 2 | ea | 38 | 76 | 10 on hand |   |
| 39 | PHOTO EYE, PART OUT | SN-FB12 | 1 | Purchased | 1 | ea | 96 | 96 | 6 on hand |   |
| 40 | STRIPPER GUIDE PIN AND BUSHING SET | SB-BUSH-75 | 4 | Purchased | 4 | ea | 118 | 472 | 8 on hand |   |
| 41 | STRIPPER SHOULDER SCREW, 3.00 GRIP | SH-300 | 8 | Purchased | 8 | ea | 8 | 64 | 24 on hand |   |
| 42 | ENTRY STOCK GUIDES | TS-A2-75-4 | 2 | A2 58-60 HRC | 4 | in | 2.1 | 8.4 | 72 in on hand |   |
| 43 | CAM SLIDE RETURN SPRING | CS-500-20B | 4 | Purchased | 4 | ea | 4.1 | 16.4 | 30 on hand |   |
| 44 | SCREWS, DOWELS, AIR BLOW-OFF, CHUTES | Not a DCS item | 1 | Buy | 1 | lot | 450 | 450 | Buy | Allowance, not a quote. |
|   | Die, purchased items and steel |   |   |   |   |   |   | 8225.85 |   |   |
|   | Recommended spares |   |   |   |   |   |   |   |   |   |
| S1 | SPARE DIE INSERTS, ITEMS 8 TO 12 AND 15 | TS-CPM-125-4 | 1 |   | 4.5 | in | 14.83 | 66.735 | Stock |   |
| S2 | SPARE CUTTING PUNCHES, ITEMS 16 TO 20 | TS-CPM-100-4 | 1 |   | 6.7 | in | 11.87 | 79.529 | Stock |   |
| S3 | SPARE .250 ROUND PUNCHES, ITEMS 21 AND 24 | PP-250-35-PT | 4 |   | 4 | ea | 50 | 200 | Stock |   |
| S4 | SPARE .1920 PUNCHES | PP-312-35-PT | 4 |   | 4 | ea | 50 | 200 | Stock |   |
| S5 | SPARE .3780 PUNCHES | PP-500-35-PT | 2 |   | 2 | ea | 53 | 106 | Stock |   |
| S6 | SPARE .500 BUTTONS | DB-500-M4 | 2 |   | 2 | ea | 43 | 86 | Stock |   |
| S7 | SPARE ROTARY BENDER | RB-100-6 | 1 |   | 1 | ea | 465 | 465 | Stock |   |

… (4 more rows in the original file)

… (1 more sheets in the original file: TDS-210 check)

## 4417-062\_die\_layout.dxf

[Open the file](output/4417-062_die_layout.dxf) · CAD drawing (DXF), 2.6 MB

```
Drawing with 1,451 objects on the layers 0, Defpoints, BORDER, TEXT, DIM, CENTER, HIDDEN, PHANTOM, STRIP, STRIP_FILL, CUT, CUT_FILL, TANGENT, DIESET, PLATE, INSERT, DIE_OPENING, PUNCH, FORM, PURCHASED, HATCH_SEC, SOLID_SEC, LOAD, BALLOON, PRESS
Text in the drawing:
VERDUGO IRRIGATION PRODUCTS CO.   LOS ANGELES, CA
STRIP LAYOUT, PROGRESSIVE DIE
PART 4417-062 REV C   BRACKET, YOKE - LATCHING SOLENOID, 1" VALVE
DIE NO.
TO BE ASSIGNED
DRAWN
           06-16-26
CHECKED

SCALE / SIZE
1:1   D
SHEET
1 OF 2
FOR DESIGN REVIEW 06-18-26. NOT RELEASED. DIMENSIONS IN INCHES. PLOT AT 100%, NO FIT TO PAGE.
1
PIERCE PILOT, Ø.375,
2X Ø.190. TRIM TAB TIP
2
PILOT. CUT REAR T-SLOT
(BOUNDARY 2/3)
3
PILOT. CUT FRONT NOTCH
(BOUNDARY 3/4)
4
IDLE
MISFEED PILOT
5
PILOT. FORM TAB DOWN
ROTARY, 6° OVERBEND
6
PILOT. FORM 2 FLANGES
DOWN TO 90°
7
IDLE
PILOT
8
PILOT. OVERBEND FLANGES
ADJUSTABLE CAMS
9
PILOT. PIERCE Ø.125
BESIDE FORMED TAB
10
CUT OFF AT BRIDGE.
CHOP CARRIER
FEED
ROLLING DIRECTION
OF THE COIL
SURFACE B UP (PUNCH SIDE). BURR SIDE DOWN.
PLAN OF STRIP, VIEWED FROM ABOVE, OPERATOR AT BOTTOM OF SHEET.  SHADED RED = METAL REMOVED AT THAT STATION.  TABS AND FLANGES POINT AWAY FROM THE VIEWER AFTER STATIONS 5 AND 6.
DIE FACE
PASS LINE
ELEVATION FROM THE OPERATOR SIDE WITH THE STRIP LIFTED FOR FEEDING. LEGS HANG DOWN, SO LIFT IS .750 AND SPEED IS HELD TO 80 SPM (TDS-210 SEC. 8).
FLAT BLANK (BEFORE FORMING), SURFACE B UP
Ø.125 PIERCED AT STA 9
4X R.12
FLANGE BA = 1.5708 (.062 + .38 X .050) = .1272
TAB BA = 1.5708 (.125 + .42 X .050) = .2293
FINE LINES ARE BEND TANGENTS
CUTTING AND FORMING BY STATION
STA
WORK
CUT LENGTH, IN
FORCE, TONS
1
PIERCE 4 HOLES, TRIM TAB TIP
3.574
10.5
2
REAR T-SLOT
4.817
14.1
3
FRONT NOTCH
3.053
8.9
4
IDLE, MISFEED PILOT
-
-
5
FORM TAB
-
0.1
6
FORM FLANGES
-
0.5
7
IDLE
-
-
8
OVERBEND FLANGES
-
0.5
9
PIERCE Ø.125
0.402
1.2
10
CUT OFF, CHOP CARRIER
1.921
5.6

CUTTING AND FORMING
13.767
41.3

STRIPPING, SPRINGS, LIFTERS

10.1

REQUIRED PRESS FORCE

51.4
SHEAR STRENGTH 117,000 PSI (.70 X 166.4 KSI, HEAT 7K4402)
STRIP WIDTH BUILD-UP
ZONE, FRONT TO BACK
USED
TDS-210 MINIMUM
EDGE TRIM AT TAB
.075
.0625 (1.25T)
PART, TAB TIP TO BASE EDGE
1.329
FLAT DEVELOPMENT
SLOT TO CARRIER
.150
.150 (3T)
CARRIER
.321
.306 (PILOT + 2 X 1.5T)
STRIP WIDTH
1.875
1.8475, NEXT 1/16 UP
SLOT BETWEEN PARTS
.150
.150 (3T)
PITCH
2.456
2.306 + .150
NOTES
1. STOCK .050 ±.002 TYPE 301 1/2 HARD PER ASTM A666, 1.875 ±.005 WIDE.
2. FLANGE BENDS (R.062 = 1.24T) RUN ACROSS THE COIL. THE STEEL NEEDS 1.0T ACROSS
    THE ROLLING DIRECTION AND 2.0T ALONG IT. DO NOT TURN THE PART 90° IN THE STRIP.
3. EVERY HOLE AND EDGE IS CUT FROM SURFACE B, SO ALL BURRS ARE ON THE INSIDE
    SURFACE. THE CUTOFF REMOVES A SLUG. THE PART IS NEVER PUSHED THROUGH THE DIE.
4. THE STATION 1 PART HOLES AND THE TAB TIP ARE CUT IN THE SAME HIT AS THE PILOT HOLE.
5. Ø.125 IS .0425 FROM THE TAB BEND TANGENT, SO IT IS PIERCED AFTER THE TAB IS FORMED.
6. BOTH SLIT EDGES ARE SCRAP. NO PART EDGE IS A SLIT EDGE.
7. PILOTS Ø.1545 IN Ø.156 CARRIER HOLES, STATIONS 2 TO 9.
ONE PITCH OF FLAT STRIP, STATION 4
Ø.156 PILOT HOLE
CARRIER (REAR)
VERDUGO IRRIGATION PRODUCTS CO.   LOS ANGELES, CA
DIE LAYOUT, LOWER HALF PLAN AND SECTION A-A
PART 4417-062 REV C   BRACKET, YOKE - LATCHING SOLENOID, 1" VALVE
DIE NO.
TO BE ASSIGNED
DRAWN
           06-16-26
CHECKED

SCALE / SIZE
1:1   E
SHEET
2 OF 2
FOR DESIGN REVIEW 06-18-26. NOT RELEASED. DIMENSIONS IN INCHES. PLOT AT 100%, NO FIT TO PAGE.
SLIDE CENTER
DIE SET CENTER
CENTER OF LOAD. 0.47 LEFT AND 0.12 BACK OF
SLIDE CENTER. DASHED BOX IS THE ±1.50 LIMIT.
P-14 SLUG DROP, LISTED 32 L-R X 14 F-B. CONFIRM WHAT THE PARALLELS SIT ON HERE (NOTE 6).
P-14 BOLSTER, TOP FACE
P-14 SLIDE FACE
PLAN OF LOWER HALF, STRIP SHOWN PHANTOM
FEED
OPERATOR SIDE
SECTION A-A AT SHUT HEIGHT, STEPPED THROUGH THE PUNCH CENTERS, LOOKING TO THE REAR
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
STATION
A
A
PARALLEL
LOWER SHOE
BACKING
DIE
STRIPPER
PUNCH RETAINER
BACKING
UPPER SHOE
DIE FACE
SHUT
HEIGHT
PASS LINE
SLIDE CENTER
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
1
4
14
14
15
10
8
9
25
27
32
29
30
12
11
13
34
34
35
40
42
38
39
2
2
1
3
5
6
7
22
23
16
17
26
28
31
24
19
33
ITEMS SHOWN (BILL OF MATERIAL TAB)
ITEM
DESCRIPTION
QTY
1
DIE SET, STEEL 30 X 14, 4-POST BALL BEARING
1
2
PARALLEL 3.50 X 1.50 X 14
6
3
LOWER BACKING PLATE .50 X 6 X 25.6
1
4
DIE RETAINER 1.25 X 6 X 25.6
1
5
STRIPPER PLATE 1.25 X 6 X 25.6, GUIDED
1
6
PUNCH RETAINER 1.00 X 6 X 26
1
7
UPPER BACKING PLATE .50 X 6 X 26
1
8
DIE INSERT, REAR T-SLOT
1
9
DIE INSERT, FRONT NOTCH
1
10
DIE INSERT, TAB TIP TRIM
1
11
DIE INSERT, CUTOFF AND STA 10 SUPPORT
1
12
ANVIL AND DIE INSERT, STA 9 Ø.138
1
13
LOWER BLADE, CARRIER CHOP
1
14
DIE BUTTON .500 OD, .2020 HOLE
2
15
DIE INSERT, STA 1, Ø.3880 AND Ø.1660
1
16
PUNCH, REAR T-SLOT, 3.600 LONG
1
17
PUNCH, FRONT NOTCH, 3.550 LONG
1
18
PUNCH, TAB TIP TRIM, HEELED, 3.600 LONG
1
19
PUNCH, CUTOFF, 3.550 LONG
1
20
PUNCH, CARRIER CHOP, 3.550 LONG
1
21
PUNCH .1560 POINT, PILOT HOLE
1
22
PUNCH .3780 POINT
1
23
PUNCH .1920 POINT
2
24
PUNCH .1280 POINT, STA 9
1
25
ANVIL, TAB FORM, STA 5, R.125
1
26
ROTARY BENDER, 6° OVERBEND, TAB
1
27
ANVIL, FLANGE FORM, STA 6, R.062
1
28
FLANGE FORM STEEL, R.125 NOSE, POLISHED
2
29
ANVIL, OVERBEND, STA 8, 8° RELIEF
1
30
CAM SLIDE, OVERBEND, SHIM ADJUSTED
2
31
CAM DRIVER, OVERBEND
2
32
SUPPORT BLOCK, IDLE STA 7
1
33
NITROGEN CYLINDER 1.50 DIA, 1.00 STROKE
10
34
STOCK GUIDE LIFTER, HOOKED, .75 TRAVEL
12
35
SPRING LIFTER PIN, SET TO .75
14
36
PILOT .1545, SPRING LOADED, IN STRIPPER
7
37
MISFEED PILOT SWITCH, STA 4
1
38
INDUCTIVE PROX, STOCK END AND BUCKLE
2
39
PHOTO EYE, PART OUT
1
40
STRIPPER GUIDE PIN AND BUSHING SET
4
41
STRIPPER SHOULDER SCREW, 3.00 GRIP
8
42
ENTRY STOCK GUIDES
2
43
CAM SLIDE RETURN SPRING
4
44
SCREWS, DOWELS, AIR BLOW-OFF, CHUTES
1
PRESS FIT, P-14
CHECK
THIS DIE
PRESS OR TDS-210 LIMIT
SHUT HEIGHT, WITH PARALLELS
12.970
12.00 TO 14.00
PASS LINE ABOVE BOLSTER
8.000
6.00 TO 8.50
REQUIRED FORCE, TONS
51.4
77 (70% OF 110)
REVERSE LOAD, TONS
8.1 ESTIMATED
11
DIE SET ON BOLSTER
30 X 14
42 X 26
LAST SLUG FROM SLIDE CENTER
15.28
16.00
LOAD CENTER, L-R / F-B
0.47 / 0.12
1.50
NOTES
1. CUTTING CLEARANCE .005 PER SIDE (10% T). PUNCH SETS THE SIZE, DIE IS PUNCH + .010.
2. CUTTING DETAILS ARE CPM M4 (TDS-210 CLASS A OVER 125 KSI). EVERY CUTTING AND
    FORMING DETAIL IS A SEPARATE INSERT.
3. PUNCH STAGGER, LENGTHS: ROUND 3.500, NOTCH / CUTOFF / CHOP 3.550, T-SLOT / TIP 3.600.
4. NITROGEN CYLINDERS (33) SHOWN HIDDEN, 2 ROWS OF 5. PILOTS SHOWN HIDDEN IN STRIPPER.
5. STATION 5 TAB ANVIL AND STRIP ARE BEHIND THE CUTTING PLANE AT THE ROTARY BENDER.
6. CONFIRM THE P-14 BOLSTER OPENING BEFORE THE PARALLELS ARE FIXED. THE DIE SET IS 14
    FRONT TO BACK AND THE LISTED SLUG DROP IS 32 X 14.
7. DIE SET POST POSITIONS AND ROTARY BENDER HEIGHT ARE NOT IN THE DCS LIST. SHOWN AS
    ASSUMED. SCREWS AND DOWELS SHOWN TYPICAL.
```

## 4417-062\_die\_layout.pdf

[Open the file](output/4417-062_die_layout.pdf) · PDF, 1.2 MB

2 drawn or scanned pages (1,271 KB).
