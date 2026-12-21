# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2514\_Hydraulic\_Profile\_Calc.xlsx

[Open the file](output/2514_Hydraulic_Profile_Calc.xlsx) · Excel workbook, 45 KB

**Sheet: Summary**

| Alder Prairie WWTP Replacement   \|   WWC Job 2514   \|   60% design |   |   |   |   |   |
|---|---|---|---|---|---|
| Hydraulic profile, Sugar Run to headworks influent box |   |   |   |   |   |
| Results. Every number on this page is pulled from the calculation. |   |   |   |   |   |
| IB level at peak hour (Case 2) |   | 612.712 | El. |   |   |
| Room under El. 613.50 |   | 0.7876 | ft |   |   |
| Checks |   | ALL OK |   |   |   |
| Tag | Water surface, El. | Case 1<br>Design avg | Case 2<br>Peak hour | Case 3<br>Units out | How to follow it |
| IB | Influent box | 611.295 | 612.712 | 612.712 | Inputs: every typed number, with its source. |
| SCR-1 | Upstream of screen | 611.283 | 612.693 | 612.693 |   |
| FM-1 | Upstream of flume (downstream of screen) | 611.199 | 612.093 | 612.093 | Vendor data: manufacturer headloss tables. |
| GR-1 | Grit unit | 610.878 | 611.19 | 611.42 |   |
| HSB | Inlet side | 610.869 | 611.09 | 611.32 | Profile calc: seven reaches, creek to IB. Equation, result and governing rule on each line. |
| HSB | Outlet chamber | 609.471 | 609.837 | 610.659 |   |
| AB-1, 2 | Anoxic zone | 609.452 | 609.624 | 609.845 | Elevations: crests, floors and tops of wall, with the rule behind each. |
| AB-1, 2 | Aerobic zone | 609.44 | 609.591 | 609.762 |   |
| MLB | Effluent box | 608.638 | 609.004 | 609.275 | Checks: numbered freeboard, submergence, flume and equipment checks. |
| MLSB | Inlet side | 608.622 | 608.862 | 609.133 |   |
| MLSB | Outlet chamber | 607.488 | 607.719 | 608.341 | Notes: assumptions, sensitivity and items for other disciplines. |
| CL-1, 2 | Clarifier | 607.469 | 607.514 | 607.55 |   |
| CL-1, 2 | Launder, highest | 606.239 | 606.616 | 607.018 |   |
| DB-1, 2 | Drop box | 605.058 | 605.845 | 606.601 |   |
| UVB | Influent box | 605.034 | 605.572 | 605.572 |   |
| UV-A, B | Channel at weir | 605 | 605.131 | 605.131 |   |
| EW | Effluent well | 600.519 | 603.692 | 604.852 |   |
| Creek | Sugar Run at headwall | 598.3 | 603.1 | 604.26 |   |
|   | Creek condition | Normal | 25-year | 100-year |   |
| Tag | Structure | Crest or invert | Floor | Top of wall |   |
| IB | Headworks influent box | - | 607.5 | 614 |   |
| SCR-1 | Screen channel | - | 610.5 | 614 |   |
| FM-1 | Parshall flume, 1 ft | 610.5 | 610.5 | 614 |   |
| GR-1 | Vortex grit unit | - | 607.5 | 614 |   |
| HSB | Headworks split box | 610.7 | 604.7 | 612.5 |   |
| AB-1, 2 | Aeration basins | 609.3 | 593.3 | 612 |   |
| MLB | Mixed liquor effluent box | - | 601.3 | 612 |   |
| MLSB | Mixed liquor split box | 608.4 | 600.4 | 611 |   |
| CL-1, 2 | Secondary clarifiers | 607.4 | 593.4 | 609.5 |   |
| DB-1, 2 | Clarifier drop boxes | - | 602.4 | 609.5 |   |
| UVB | UV influent box | - | 596.9 | 607.5 |   |
| UV-A, B | UV channels | 604.9 | 600.9 | 607.5 |   |
| EW | Effluent well | - | 598.7 | 606.5 |   |
| CL-1, 2 | Launder floor | 605.9 | - | - |   |

**Sheet: Inputs**

| Alder Prairie WWTP Replacement   \|   WWC Job 2514   \|   60% design |   |   |   |   |   |
|---|---|---|---|---|---|
| Inputs |   |   |   |   |   |
| Blue = typed from the source named in the last column. Everything else in this workbook is a formula. |   |   |   |   |   |
| Item | Unit | Case 1<br>Design average | Case 2<br>Peak hour | Case 3<br>Peak hour, units out | Source |
| Flow cases |   |   |   |   |   |
| Forward flow, Q | MGD | 1.5 | 5.25 | 5.25 | Hydraulic basis rev C, Flows |
| Return activated sludge, RAS | MGD | 0.75 | 1.5 | 1.5 | Hydraulic basis rev C, Flows. Enters the anoxic zone, not HSB |
| Internal recycle, IR | MGD | 4.5 | 4.5 | 2.25 | Hydraulic basis rev C, Flows. Stays inside each basin (baffle opening only) |
| Aeration basins in service | no. | 2 | 2 | 1 | Hydraulic basis rev C, Flows |
| Secondary clarifiers in service | no. | 2 | 2 | 1 | Hydraulic basis rev C, Flows |
| UV channels in service | no. | 1 | 1 | 1 | Hydraulic basis rev C, Flows |
| Screen condition |   | Clean | 30% blinded | 30% blinded | Hydraulic basis rev C, Flows. Text must match a row of the screen table on Vendor data |
| Creek level at headwall | El. | 598.3 | 603.1 | 604.26 | Creek memo 1/7/26, section 4+60: normal, 25-year, 100-year |
| Constants and coefficients |   |   |   |   |   |
| cfs per MGD | cfs/MGD | 1.5472 |   |   | Unit conversion |
| Gravity, g | ft/s2 | 32.2 |   |   |   |
| Hazen-Williams C, DIP |   | 120 |   |   | EDS-04 s.2 |
| Manning n, RCP outfall |   | 0.013 |   |   | EDS-04 s.2 |
| Sharp crested weir coefficient |   | 3.33 |   |   | EDS-04 s.2 |
| V-notch coefficient |   | 2.49 |   |   | EDS-04 s.2 |
| V-notch exponent |   | 2.48 |   |   | EDS-04 s.2 |
| Orifice Cd |   | 0.6 |   |   | EDS-04 s.2 |
| Launder friction allowance | ft | 0.05 |   |   | EDS-04 s.2 |
| K, wall entrance |   | 0.5 |   |   | EDS-04 s.3 |
| K, exit to box or basin |   | 1 |   |   | EDS-04 s.3 |
| K, exit of CI lines into center column |   | 1 |   |   | Basis, Yard pipe note 1: every line has a submerged exit. See Notes, A1 |
| K, 90 degree bend |   | 0.3 |   |   | EDS-04 s.3 |
| K, manhole straight through, full |   | 0.15 |   |   | EDS-04 s.3 |
| K, open slide gate, box to channel |   | 0.7 |   |   | EDS-04 s.3 |
| Rules for setting elevations |   |   |   |   |   |
| Weir crest above downstream level, Case 2 | ft | 0.25 |   |   | EDS-04 s.4 |
| Weir crest above downstream level, Case 3 | ft | 0 |   |   | EDS-04 s.4. Downstream level must not rise above the crest |
| Parshall flume, largest Hb/Ha |   | 0.65 |   |   | EDS-04 s.4 |
| Freeboard, aeration basins and MLB | ft | 2 |   |   | EDS-04 s.5, one common top |
| Freeboard, clarifiers, yard split boxes, UV structure, EW | ft | 1.5 |   |   | EDS-04 s.5 |
| Freeboard, headworks IB through GR-1, and HSB | ft | 1 |   |   | EDS-04 s.5 |
| Top of wall above finish grade, least | ft | 0.5 |   |   | EDS-04 s.5 |
| Existing raw sewage pumps, highest IB level at peak hour | El. | 613.5 |   |   | Coordination notes 1/13/26 (N. Santiago) |
| Structures (dimensions fixed) |   |   |   |   |   |
| IB floor below flume crest | ft | 3 |   |   | Hydraulic basis rev C, Units |
| Screen and flume approach channel width | ft | 2.75 |   |   | Hydraulic basis rev C, Units |
| FM-1 throat width, W | ft | 1 |   |   | Hydraulic basis rev C, Units |
| GR-1 upper chamber floor below flume crest | ft | 3 |   |   | Hydraulic basis rev C, Units |
| GR-1 hopper bottom below flume crest | ft | 9 |   |   | Hydraulic basis rev C, Units |
| HSB weir length, each (one per basin) | ft | 5 |   |   | Hydraulic basis rev C, Units |
| HSB floor below weir crest | ft | 6 |   |   | Hydraulic basis rev C, Units |
| AB effluent weir length, each basin | ft | 10 |   |   | Hydraulic basis rev C, Units |
| AB floor below weir crest | ft | 16 |   |   | Hydraulic basis rev C, Units |
| Baffle opening width, one per basin | ft | 5 |   |   | Hydraulic basis rev C, Units |
| Baffle opening height | ft | 2 |   |   | Hydraulic basis rev C, Units |
| MLB floor below AB weir crest | ft | 8 |   |   | Hydraulic basis rev C, Units |
| MLSB weir length, each (one per clarifier) | ft | 5 |   |   | Hydraulic basis rev C, Units |
| MLSB floor below weir crest | ft | 8 |   |   | Hydraulic basis rev C, Units |
| V-notches per clarifier | no. | 358 |   |   | Clarifier GA 25-4471 rev 1 |
| V-notch depth | in | 3 |   |   | Clarifier GA, Detail B |
| Launder clear width | ft | 1.5 |   |   | Clarifier GA |
| Notch invert above launder floor | ft | 1.5 |   |   | Clarifier GA, Detail A (fixed by manufacturer) |
| Clarifier floor at wall below notch invert | ft | 14 |   |   | Hydraulic basis rev C, Units and Clarifier GA |
| Clarifier radius | ft | 30 |   |   | Hydraulic basis rev C, Units |
| Clarifier floor slope, vertical per horizontal | ft/ft | 0.0833 |   |   | Hydraulic basis rev C, Units, 1:12 to center |

… (40 more rows in the original file)

**Sheet: Vendor data**

| Alder Prairie WWTP Replacement   \|   WWC Job 2514   \|   60% design |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Vendor data |   |   |   |   |   |   |   |
| Manufacturer headloss tables. The calculation looks up the listed flow exactly; an unlisted flow returns #N/A on purpose. |   |   |   |   |   |   |   |
| SCR-1 perforated plate screen PS-30, headloss, in |   |   |   |   |   |   |   |
| Flow, MGD | 1.5 | 2.25 | 3 | 3.75 | 4.5 | 5.25 | Hanley HFS-11862, 12/2/25, table A |
| Clean | 1 | 1.7 | 2.4 | 3 | 3.6 | 4.2 |   |
| 30% blinded | 1.9 | 3.1 | 4.2 | 5.3 | 6.3 | 7.2 |   |
| 50% blinded | 3.6 | 5.9 | 8 | 10 | 12 | 13.8 |   |
| GR-1 vortex grit unit VG-8, headloss inlet to outlet channel, in |   |   |   |   |   |   |   |
| Flow, MGD | 1.5 | 2.25 | 3 | 3.75 | 4.5 | 5.25 | Hanley HFS-11862, table B |
| VG-8 | 0.1 | 0.2 | 0.4 | 0.6 | 0.9 | 1.2 |   |
| UV channel BW-L3, clean water headloss, in |   |   |   |   |   |   |   |
| Flow, MGD | 1.5 | 2.25 | 3 | 3.75 | 4.5 | 5.25 | Brightwell Q-25-3307 rev 1, 11/20/25 |
| Per lamp bank | 0.1 | 0.2 | 0.4 | 0.7 | 1 | 1.3 |   |
| Inlet gate and stilling plate | 0.1 | 0.3 | 0.5 | 0.7 | 1 | 1.4 |   |
| Clarifier center column and feedwell loss, ft (flow = Q + RAS per clarifier) |   |   |   |   |   |   |   |
| Flow, MGD | 1.125 | 2.25 | 3.375 | 6.75 |   |   | Lindqvist-Faber 25-4471-GA rev 1, 12/11/25 |
| LFC-60 | 0 | 0.02 | 0.04 | 0.16 |   |   |   |

**Sheet: Profile calc**

| Alder Prairie WWTP Replacement   \|   WWC Job 2514   \|   60% design |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Profile calculation, creek to headworks influent box |   |   |   |   |   |   |   |   |
| Read top to bottom, downstream to upstream. Each free weir or flume closes a reach. Yellow = elevation set here and carried upstream. Full precision is carried; only the yellow elevations are rounded. |   |   |   |   |   |   |   |   |
| Line | Item | Symbol | Unit | Case 1<br>Design avg | Case 2<br>Peak hour | Case 3<br>Units out | Equation | Rule or source |
| REACH 1.  Sugar Run to UV finger weir (outfall OF, effluent well EW) |   |   |   |   |   |   |   |   |
| 1.01 | Plant flow in outfall | Q | cfs | 2.3208 | 8.1228 | 8.1228 | Q, MGD x 1.5472 | Forward flow only, RAS stays in the plant |
| 1.02 | Creek level at headwall |   | El. | 598.3 | 603.1 | 604.26 | Input | Creek memo 1/7/26 |
| 1.03 | Outfall crown at headwall |   | El. | 600.74 | 600.74 | 600.74 | Invert 598.74 + 2.00 ft |   |
| 1.04 | Creek submerges the pipe? (1 = yes, flowing full) |   |   | 0 | 1 | 1 | Creek level &gt;= crown | EDS-04 s.2 picks the branch |
|   | Branch A, flowing full |   |   |   |   |   |   |   |
| 1.05 | Velocity, pipe full | V | ft/s | 0.7387 | 2.5856 | 2.5856 | Q / area |   |
| 1.06 | Manning friction | hf | ft | 0.0343 | 0.4203 | 0.4203 | L (n Q / (1.486 A R^2/3))^2,  R = D/4 | n = 0.013 |
| 1.07 | Entrance, MH-1, exit | hm | ft | 0.014 | 0.1713 | 0.1713 | (0.5 + 0.15 + 1.0) V^2/2g | EDS-04 s.3 |
| 1.08 | EW level, pipe full |   | El. | 598.348 | 603.692 | 604.852 | Creek + hf + hm |   |
|   | Branch B, not submerged: normal depth at the upstream end |   |   |   |   |   |   |   |
| 1.09 | Outfall slope | S | ft/ft | 0.003 | 0.003 | 0.003 | (599.72 - 598.74) / 326 |   |
| 1.10 | Section factor term | c |   | 1.102 | 2.3367 | 2.3367 | From A^(5/3)/P^(2/3) = Q n/(1.486 S^0.5), with A = D^2(t - sin t)/8 and P = D t/2.  Solve t - sin t = c t^0.4 |   |
| 1.11 | Angle t, Newton pass 1 | t | rad | 2.348 | 3.5094 | 3.5094 | t - f(t)/f'(t) | Start at t = 3 |
| 1.12 | Angle t, Newton pass 2 | t | rad | 2.289 | 3.5041 | 3.5041 | t - f(t)/f'(t) |   |
| 1.13 | Angle t, Newton pass 3 | t | rad | 2.2881 | 3.5041 | 3.5041 | t - f(t)/f'(t) |   |
| 1.14 | Angle t, Newton pass 4 | t | rad | 2.2881 | 3.5041 | 3.5041 | t - f(t)/f'(t) |   |
| 1.15 | Angle t, Newton pass 5 | t | rad | 2.2881 | 3.5041 | 3.5041 | t - f(t)/f'(t) |   |
| 1.16 | Angle t, Newton pass 6 | t | rad | 2.2881 | 3.5041 | 3.5041 | t - f(t)/f'(t) |   |
| 1.17 | Normal depth at EW | yn | ft | 0.5861 | 1.1802 | 1.1802 | D/2 (1 - cos(t/2)) |   |
| 1.18 | Velocity at normal depth | Vn | ft/s | 3.0249 | 4.2102 | 4.2102 | Q / A |   |
| 1.19 | Manning flow at yn, less Q (should be 0) |   | cfs | 0 | 0 | 0 | Residual |   |
| 1.20 | EW level, free outfall |   | El. | 600.519 | 601.313 | 601.313 | Invert + yn + entrance 0.5 V^2/2g + velocity head | EDS-04 s.2 |
|   | Result |   |   |   |   |   |   |   |
| 1.21 | EW water level |   | El. | 600.519 | 603.692 | 604.852 | Branch A if submerged, else Branch B |   |
| 1.22 | Least UV crest by rule |   | El. | - | 603.942 | 604.852 | Case 2: level + 0.25.   Case 3: level + 0.00 | EDS-04 s.4 |
| 1.23 | UV finger weir crest, UV-A and UV-B |   | El. | 604.9 | 604.9 | 604.9 | Larger of the two, rounded up to 0.10 ft | EDS-04 s.4 |
|   | Governed by |   |   | Case 3: downstream level not above crest |   |   |   |   |
| REACH 2.  UV finger weir to clarifier V-notch (UV channels, UVB, CE lines, drop box, launder) |   |   |   |   |   |   |   |   |
| 2.01 | Flow per UV channel | Q | cfs | 2.3208 | 8.1228 | 8.1228 | Q / 1 channel in service | Duty / standby |
| 2.02 | Head on finger weir | H | ft | 0.1001 | 0.2308 | 0.2308 | (Q / (3.33 x 22.0))^(2/3) | EDS-04 s.2 |
| 2.03 | UV channel level at weir |   | El. | 605 | 605.131 | 605.131 | Crest + H |   |
| 2.04 | Lamp banks, 3 in series |   | ft | 0.025 | 0.325 | 0.325 | 3 x loss per bank, in / 12 | UV data sheet. All three banks count |
| 2.05 | Inlet gate and stilling plate |   | ft | 0.0083 | 0.1167 | 0.1167 | Table value, in / 12 | UV data sheet |
| 2.06 | UVB water level |   | El. | 605.034 | 605.572 | 605.572 | Channel level at weir + banks + gate | Same in Cases 2 and 3: weir is a free break |
| 2.07 | Effluent flow per clarifier | Q | cfs | 1.1604 | 4.0614 | 8.1228 | Q / clarifiers in service | Q only, RAS leaves by the hopper |
| 2.08 | CE-1: velocity | V | ft/s | 0.5319 | 1.8616 | 3.7232 | Q / area, nominal diameter |   |
| 2.09 | CE-1: friction | hf | ft | 0.0157 | 0.1596 | 0.5761 | 4.727 L (Q/C)^1.852 / D^4.871 | Hazen-Williams, C = 120 |
| 2.10 | CE-1: minor losses | hm | ft | 0.0092 | 0.113 | 0.452 | (entrance 0.5 + 2 x 0.30 + exit 1.0) V^2/2g | EDS-04 s.3 |
| 2.11 | CE-1: total loss | h | ft | 0.0249 | 0.2726 | 1.0282 | hf + hm |   |
| 2.12 | CE-2: velocity | V | ft/s | 0.5319 | 1.8616 | 3.7232 | Q / area, nominal diameter |   |
| 2.13 | CE-2: friction | hf | ft | 0.0082 | 0.0831 | 0.3001 | 4.727 L (Q/C)^1.852 / D^4.871 | Hazen-Williams, C = 120 |
| 2.14 | CE-2: minor losses | hm | ft | 0.0092 | 0.113 | 0.452 | (entrance 0.5 + 2 x 0.30 + exit 1.0) V^2/2g | EDS-04 s.3 |
| 2.15 | CE-2: total loss | h | ft | 0.0174 | 0.1961 | 0.7522 | hf + hm |   |
| 2.16 | Larger of CE-1 and CE-2 | h | ft | 0.0249 | 0.2726 | 1.0282 | Sets the level for both | EDS-04 s.1. Case 3: either unit can be out |
| 2.17 | Drop box level |   | El. | 605.058 | 605.845 | 606.601 | UVB + larger CE loss |   |
| 2.18 | Launder floor |   | El. | 605.9 | 605.9 | 605.9 | Case 2 drop box level, rounded up to 0.10 ft | EDS-04 s.4: drop box not above launder floor, Case 2 |
| 2.19 | V-notch invert |   | El. | 607.4 | 607.4 | 607.4 | Launder floor + 1.50 ft | EDS-04 s.4: manufacturer fixes the height, so round the floor and add |
| 2.20 | Flow in each half of launder | q | cfs | 0.5802 | 2.0307 | 4.0614 | Flow splits both ways |   |
| 2.21 | Critical depth at outlet | yc | ft | 0.1669 | 0.3847 | 0.6106 | ((q/b)^2 / g)^(1/3) |   |
| 2.22 | Depth at launder outlet | yd | ft | 0.1669 | 0.3847 | 0.7006 | Larger of yc and drop box depth above launder floor | EDS-04 s.2 |
| 2.23 | Depth at far side of launder |   | ft | 0.339 | 0.7163 | 1.1181 | sqrt(yd^2 + 2q^2/(g b^2 yd)) + 0.05 | EDS-04 s.2 |
| 2.24 | Highest launder level |   | El. | 606.239 | 606.616 | 607.018 | Launder floor + depth |   |
| 2.25 | Notch clearance above launder, less rule |   | ft | - | 0.5337 | 0.3819 | Case 2: notch - launder - 0.25.   Case 3: notch - launder.  Must be &gt;= 0 | EDS-04 s.4. If negative, raise the launder floor |
| REACH 3.  Clarifier V-notch to MLSB weirs (clarifier, center column, CI lines) |   |   |   |   |   |   |   |   |
| 3.01 | Head on V-notch | H | ft | 0.0686 | 0.1137 | 0.1504 | (Q per notch / 2.49)^(1/2.48), 358 notches | EDS-04 s.2 |

… (74 more rows in the original file)

**Sheet: Elevations**

| Alder Prairie WWTP Replacement   \|   WWC Job 2514   \|   60% design |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Controlling elevations |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| All NAVD 88. Same values as the table on sheet G-07. Yellow columns are what the concrete sheets need. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Structure | Control | Crest or invert | Launder floor | Floor | Finish grade | Highest level, all cases | Freeboard required | Level + freeboard | Grade + 0.5 | Top of wall | Freeboard provided | Wall height, floor to top | Rule for crest and floor | Rule for top of wall |
| IB | Headworks influent box | None | - | - | 607.5 | 607.5 | 612.712 | 1 | 613.712 | 608 | 614 | 1.2876 | 6.5 | Floor 3.0 ft below flume crest | IB through GR-1, one common top. Largest of freeboard and grade, up to 0.5 ft |
| SCR-1 | Screen channel | Perforated plate | - | - | 610.5 | 607.5 | 612.693 | 1 | 613.693 | 608 | 614 | 1.3073 | 3.5 | Floor level with flume crest | IB through GR-1, one common top. Largest of freeboard and grade, up to 0.5 ft |
| FM-1 | Parshall flume, 1 ft | Flume crest | 610.5 | - | 610.5 | 607.5 | 612.093 | 1 | 613.093 | 608 | 614 | 1.9073 | 3.5 | Hb/Ha &lt;= 0.65 in every case, governing case on Profile calc | IB through GR-1, one common top. Largest of freeboard and grade, up to 0.5 ft |
| GR-1 | Vortex grit unit | None (HSB weirs) | - | - | 607.5 | 607.5 | 611.42 | 1 | 612.42 | 608 | 614 | 2.5803 | 6.5 | Upper chamber floor 3.0 ft below flume crest. Hopper bottom below | IB through GR-1, one common top. Largest of freeboard and grade, up to 0.5 ft |
| HSB | Headworks split box | 2 weirs, 5.0 ft | 610.7 | - | 604.7 | 607.5 | 611.32 | 1 | 612.32 | 608 | 612.5 | 1.1803 | 7.8 | Weir rule, EDS-04 s.4. Floor 6.0 ft below crest, both sides | Own top. Largest of freeboard and grade, up to 0.5 ft |
| AB-1, 2 | Aeration basins | Weir, 10.0 ft | 609.3 | - | 593.3 | 607 | 609.845 | 2 | 611.845 | 607.5 | 612 | 2.1548 | 18.7 | Weir rule, EDS-04 s.4. Floor 16.0 ft below crest | Basins and MLB, one common top. Largest of freeboard and grade, up to 0.5 ft |
| MLB | Mixed liquor effluent box | None | - | - | 601.3 | 607 | 609.275 | 2 | 611.275 | 607.5 | 612 | 2.7251 | 10.7 | Floor 8.0 ft below AB crest | Basins and MLB, one common top. Largest of freeboard and grade, up to 0.5 ft |
| MLSB | Mixed liquor split box | 2 weirs, 5.0 ft | 608.4 | - | 600.4 | 606.5 | 609.133 | 1.5 | 610.633 | 607 | 611 | 1.8672 | 10.6 | Weir rule, EDS-04 s.4. Floor 8.0 ft below crest, both sides | Own top. Largest of freeboard and grade, up to 0.5 ft |
| CL-1, 2 | Secondary clarifiers | V-notch invert | 607.4 | 605.9 | 593.4 | 606.5 | 607.55 | 1.5 | 609.05 | 607 | 609.5 | 1.9496 | 16.1 | Launder floor from Case 2 drop box level; notch + 1.5 ft; floor at wall 14.0 ft below notch | Clarifier wall; drop box built on it takes the same top (Notes, A2). Largest of freeboard and grade, up to 0.5 ft |
| DB-1, 2 | Clarifier drop boxes | None | - | - | 602.4 | 606.5 | 606.601 | 1.5 | 608.101 | 607 | 609.5 | 2.8994 | 7.1 | Floor 3.5 ft below launder floor | Clarifier wall; drop box built on it takes the same top (Notes, A2). Largest of freeboard and grade, up to 0.5 ft |
| UVB | UV influent box | None | - | - | 596.9 | 606 | 605.572 | 1.5 | 607.072 | 606.5 | 607.5 | 1.9275 | 10.6 | Floor 8.0 ft below UV crest | UVB and channels, one common top. Largest of freeboard and grade, up to 0.5 ft |
| UV-A, B | UV channels | Finger weir, 22.0 ft | 604.9 | - | 600.9 | 606 | 605.131 | 1.5 | 606.631 | 606.5 | 607.5 | 2.3692 | 6.6 | Weir rule, EDS-04 s.4. Floor 4.0 ft below crest (manufacturer) | UVB and channels, one common top. Largest of freeboard and grade, up to 0.5 ft |
| EW | Effluent well | None | - | - | 598.7 | 605.5 | 604.852 | 1.5 | 606.352 | 606 | 606.5 | 1.6484 | 7.8 | Floor fixed by existing outfall | Own top. Largest of freeboard and grade, up to 0.5 ft |
| Other elevations |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | GR-1 hopper bottom |   |   |   | 601.5 |   |   |   |   |   |   |   |   | 9.0 ft below flume crest |   |
|   | Clarifier floor projected to tank center |   |   |   | 590.9 |   |   |   |   |   |   |   |   | 1:12 slope over the 30 ft radius. Flat center and hopper are not dimensioned on the GA |   |
|   | Existing outfall invert at EW |   |   |   | 599.72 |   |   |   |   |   |   |   |   | Survey 11/18/25 |   |
|   | Existing outfall invert at headwall |   |   |   | 598.74 |   |   |   |   |   |   |   |   | Survey 11/18/25 |   |

**Sheet: Checks**

| Alder Prairie WWTP Replacement   \|   WWC Job 2514   \|   60% design |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Checks |   |   |   |   |   |   |   |   |
| Numbered checks per EDS-04 s.7. Status cells are live. |   |   |   |   |   |   | ALL OK |   |
| No. | Check | Case | Actual |   | Limit | Unit | Status | Basis |
| Freeboard, highest level of all cases (EDS-04 s.5) |   |   |   |   |   |   |   |   |
| F-1 | IB, headworks influent box | Highest | 1.2876 | &gt;= | 1 | ft | OK | Top of wall less highest level |
| F-2 | SCR-1, screen channel | Highest | 1.3073 | &gt;= | 1 | ft | OK | Top of wall less highest level |
| F-3 | FM-1, parshall flume, 1 ft | Highest | 1.9073 | &gt;= | 1 | ft | OK | Top of wall less highest level |
| F-4 | GR-1, vortex grit unit | Highest | 2.5803 | &gt;= | 1 | ft | OK | Top of wall less highest level |
| F-5 | HSB, headworks split box | Highest | 1.1803 | &gt;= | 1 | ft | OK | Top of wall less highest level |
| F-6 | AB-1, 2, aeration basins | Highest | 2.1548 | &gt;= | 2 | ft | OK | Top of wall less highest level |
| F-7 | MLB, mixed liquor effluent box | Highest | 2.7251 | &gt;= | 2 | ft | OK | Top of wall less highest level |
| F-8 | MLSB, mixed liquor split box | Highest | 1.8672 | &gt;= | 1.5 | ft | OK | Top of wall less highest level |
| F-9 | CL-1, 2, secondary clarifiers | Highest | 1.9496 | &gt;= | 1.5 | ft | OK | Top of wall less highest level |
| F-10 | DB-1, 2, clarifier drop boxes | Highest | 2.8994 | &gt;= | 1.5 | ft | OK | Top of wall less highest level |
| F-11 | UVB, UV influent box | Highest | 1.9275 | &gt;= | 1.5 | ft | OK | Top of wall less highest level |
| F-12 | UV-A, B, UV channels | Highest | 2.3692 | &gt;= | 1.5 | ft | OK | Top of wall less highest level |
| F-13 | EW, effluent well | Highest | 1.6484 | &gt;= | 1.5 | ft | OK | Top of wall less highest level |
| Top of wall above finish grade (EDS-04 s.5) |   |   |   |   |   |   |   |   |
| G-1 | IB | - | 6.5 | &gt;= | 0.5 | ft | OK | Top of wall less finish grade |
| G-2 | SCR-1 | - | 6.5 | &gt;= | 0.5 | ft | OK | Top of wall less finish grade |
| G-3 | FM-1 | - | 6.5 | &gt;= | 0.5 | ft | OK | Top of wall less finish grade |
| G-4 | GR-1 | - | 6.5 | &gt;= | 0.5 | ft | OK | Top of wall less finish grade |
| G-5 | HSB | - | 5 | &gt;= | 0.5 | ft | OK | Top of wall less finish grade |
| G-6 | AB-1, 2 | - | 5 | &gt;= | 0.5 | ft | OK | Top of wall less finish grade |
| G-7 | MLB | - | 5 | &gt;= | 0.5 | ft | OK | Top of wall less finish grade |
| G-8 | MLSB | - | 4.5 | &gt;= | 0.5 | ft | OK | Top of wall less finish grade |
| G-9 | CL-1, 2 | - | 3 | &gt;= | 0.5 | ft | OK | Top of wall less finish grade |
| G-10 | DB-1, 2 | - | 3 | &gt;= | 0.5 | ft | OK | Top of wall less finish grade |
| G-11 | UVB | - | 1.5 | &gt;= | 0.5 | ft | OK | Top of wall less finish grade |
| G-12 | UV-A, B | - | 1.5 | &gt;= | 0.5 | ft | OK | Top of wall less finish grade |
| G-13 | EW | - | 1 | &gt;= | 0.5 | ft | OK | Top of wall less finish grade |
| Weir submergence (EDS-04 s.4). Crest less downstream level |   |   |   |   |   |   |   |   |
| W-1 | UV finger weir over EW | Case 2, 25-year creek | 1.2084 | &gt;= | 0.25 | ft | OK | At least 0.25 ft |
| W-2 | UV finger weir over EW | Case 3, 100-year creek | 0.0484 | &gt;= | 0 | ft | OK | Downstream level not above crest |
| W-3 | V-notch invert over highest launder level | Case 2, 25-year creek | 0.7837 | &gt;= | 0.25 | ft | OK | At least 0.25 ft |
| W-4 | V-notch invert over highest launder level | Case 3, 100-year creek | 0.3819 | &gt;= | 0 | ft | OK | Downstream level not above crest |
| W-5 | MLSB weirs over outlet chambers | Case 2, 25-year creek | 0.6813 | &gt;= | 0.25 | ft | OK | At least 0.25 ft |
| W-6 | MLSB weirs over outlet chambers | Case 3, 100-year creek | 0.0588 | &gt;= | 0 | ft | OK | Downstream level not above crest |
| W-7 | AB effluent weirs over MLB | Case 2, 25-year creek | 0.2962 | &gt;= | 0.25 | ft | OK | At least 0.25 ft |
| W-8 | AB effluent weirs over MLB | Case 3, 100-year creek | 0.0251 | &gt;= | 0 | ft | OK | Downstream level not above crest |
| W-9 | HSB weirs over outlet chambers | Case 2, 25-year creek | 0.8633 | &gt;= | 0.25 | ft | OK | At least 0.25 ft |
| W-10 | HSB weirs over outlet chambers | Case 3, 100-year creek | 0.041 | &gt;= | 0 | ft | OK | Downstream level not above crest |
| W-11 | Launder floor over drop box level | Case 2, 25-year creek | 0.0549 | &gt;= | 0 | ft | OK | Drop box not above launder floor with all units in |
| Flume submergence (EDS-04 s.4) |   |   |   |   |   |   |   |   |
| S-1 | FM-1, Hb/Ha | Case 1 | 0.5401 | &lt;= | 0.65 | - | OK | Free flow in every case |
| S-2 | FM-1, Hb/Ha | Case 2 | 0.4335 | &lt;= | 0.65 | - | OK | Free flow in every case |
| S-3 | FM-1, Hb/Ha | Case 3 | 0.5775 | &lt;= | 0.65 | - | OK | Free flow in every case |
| Equipment limits |   |   |   |   |   |   |   |   |
| E-1 | UV rise above crest at peak | Case 2 | 2.7695 | &lt;= | 3 | in | OK | UV data sheet |
| E-2 | V-notch head inside notch | Case 3 | 1.8049 | &lt;= | 3 | in | OK | Clarifier GA, 3 in notch |
| E-3 | Depth downstream of screen | Case 1 | 0.6993 | &gt;= | 0.6 | ft | OK | Hanley table A holds for 0.6 ft and more |
| E-4 | Screen channel depth, floor to top of wall | - | 3.5 | &lt;= | 6 | ft | OK | Hanley: maximum channel depth 6 ft 0 in |
| E-5 | Existing raw sewage pumps, IB level | Case 2 | 612.712 | &lt;= | 613.5 | El. | OK | Coordination notes 1/13/26 |
| E-6 | Lowest top of wall against 100-year creek | Case 3 | 606.5 | &gt;= | 604.26 | El. | OK | Creek memo |

**Sheet: Notes**

| Alder Prairie WWTP Replacement   \|   WWC Job 2514   \|   60% design |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Notes, assumptions and sensitivity |   |   |   |   |   |   |   |   |
| Assumptions to confirm |   |   |   |   |   |   |   |   |
| A1 | CI lines carry an exit loss (K = 1.0) into the center column, because the basis says every line has a submerged exit. The clarifier maker's column loss, measured from the 24 in inlet to the clarifier surface, may already include that velocity head. If it does, set "K, exit of CI lines" on Inputs to … |   |   |   |   |   |   |   |
| A2 | Drop box top of wall. EDS-04 does not list the drop box by itself. It is built on the clarifier wall, so it takes the clarifier freeboard and the clarifier top. On its own level the box would need a top 1.0 ft lower. |   |   |   |   |   |   |   |
| A3 | Case 3 uses the longer line of each pair (AI-2, CI-2, CE-1), since either unit can be the one out. |   |   |   |   |   |   |   |
| A4 | Flume tailwater Hb uses the level on the inlet side of GR-1, so it includes the grit unit loss. |   |   |   |   |   |   |   |
| A5 | UV headloss uses the full table value for all three banks, lit or not, as the manufacturer states. |   |   |   |   |   |   |   |
| A6 | Peak hour for the pump limit is Case 2. Case 3 gives the same IB level, because the flume breaks the profile and Q is the same. |   |   |   |   |   |   |   |
| For other disciplines |   |   |   |   |   |   |   |   |
| B1 | Screen at the 50% blinded alarm is not a basis case. At 5.25 MGD it raises IB by about 0.55 ft; see the end of Reach 7. It stays under El. 613.50 and under the top of wall. |   |   |   |   |   |   |   |
| B2 | HSB floor is only 2.8 ft below grade and the drop box floor 4.1 ft, so a 20 in pipe leaving at floor level has only about 1.1 ft and 2.4 ft of cover at those walls. Civil to set the drop when the vertical alignment is done. Extra bends would add loss to AI-1, AI-2, CE-1 and CE-2. |   |   |   |   |   |   |   |
| B3 | Clarifier floor at center is the 1:12 slope projected to the centerline. The flat center and sludge hopper need dimensions from the manufacturer. The GA is marked preliminary. |   |   |   |   |   |   |   |
| Sensitivity. Typed results of re-running this workbook with one input changed; they do not update |   |   |   |   |   |   |   |   |
|   | Run | UV crest | Launder floor | MLSB crest | AB crest | HSB crest | Flume crest | IB peak hr |
|   | As calculated | 604.9 | 605.9 | 608.4 | 609.3 | 610.7 | 610.5 | 612.71 |
|   | CI lines without the exit loss (K = 0), see A1 | 604.9 | 605.9 | 608.2 | 609.1 | 610.5 | 610.3 | 612.51 |
|   | Conversion constants 1.54723 cfs per MGD, g = 32.174 | 604.9 | 605.9 | 608.4 | 609.3 | 610.7 | 610.5 | 612.71 |
|   | All creek levels 0.05 ft higher (tolerance quoted in the creek memo for the 100-year level) | 605 | 606 | 608.5 | 609.4 | 610.8 | 610.6 | 612.81 |

## G-07\_Hydraulic\_Profile.dxf

[Open the file](output/G-07_Hydraulic_Profile.dxf) · CAD drawing (DXF), 218 KB

```
Drawing with 1,040 objects on the layers 0, Defpoints, G-BORDER, G-TITLE, HP-STRUCT, HP-WEIR, HP-PIPE, HP-GRADE, HP-WS1-AVG, HP-WS2-PEAK, HP-WS3-OUT, HP-CREEK, HP-DIM, HP-TEXT, HP-TABLE
Text in the drawing:
WOLCOTT WATER
CONSTRUCTORS, INC.
CHICAGO, ILLINOIS
OWNER
VILLAGE OF
ALDER PRAIRIE
PROJECT
WASTEWATER TREATMENT
PLANT REPLACEMENT
JOB NO. 2514
SEAL
STATUS
60% DESIGN
NOT FOR CONSTRUCTION
JANUARY 2026
REVISIONS
NO.
DATE
DESCRIPTION
BY
DESIGNED
DRAWN
CHECKED
APPROVED
O. PAYNE
T. RUSSELL
SCALE
VERT. 1" = 2'   HORIZ. NTS
DATUM
NAVD 88
SHEET TITLE
HYDRAULIC PROFILE
SHEET
G-07
588
588
590
590
592
592
594
594
596
596
598
598
600
600
602
602
604
604
606
606
608
608
610
610
612
612
614
614
616
616
ELEVATION, FEET, NAVD 88
FG 607.50
FG 607.50
FG 607.50
FG 607.00
FG 607.00
FG 606.50
FG 606.50
FG 606.50
FG 606.00
SG-1
SCREEN
BANK 1
BANK 2
BANK 3
FG 605.50
EXIST. MH-1
C3 612.71
C2 612.71
C1 611.30
FG 607.50
T/W 614.00
INFLUENT BOX
IB
C3 612.69
C2 612.69
C1 611.28
UPSTREAM
C3 612.09
C2 612.09
C1 611.20
DOWNSTR.
FG 607.50
T/W 614.00
SCREEN CHANNEL
SCR-1
C3 612.09
C2 612.09
C1 611.20
AT Ha
FG 607.50
T/W 614.00
PARSHALL FLUME
FM-1
C3 611.42
C2 611.19
C1 610.88
FG 607.50
T/W 614.00
VORTEX GRIT UNIT
GR-1
C3 611.32
C2 611.09
C1 610.87
INLET
C3 610.66
C2 609.84
C1 609.47
CHAMBER
FG 607.50
T/W 612.50
HEADWORKS SPLIT BOX
HSB
C3 609.85
C2 609.62
C1 609.45
ANOXIC ZONE
C3 609.76
C2 609.59
C1 609.44
AEROBIC ZONE
FG 607.00
T/W 612.00
AERATION BASIN
AB-1   (AB-2 SIMILAR)
C3 609.27
C2 609.00
C1 608.64
FG 607.00
T/W 612.00
EFFL. BOX
MIXED LIQUOR
MLB
C3 609.13
C2 608.86
C1 608.62
INLET
C3 608.34
C2 607.72
C1 607.49
CHAMBER
FG 606.50
T/W 611.00
MIXED LIQUOR SPLIT BOX
MLSB
C3 607.02
C2 606.62
C1 606.24
LAUNDER, HIGH SIDE
C3 607.55
C2 607.51
C1 607.47
CLARIFIER
FG 606.50
T/W 609.50
SECONDARY CLARIFIER, 60 FT DIA.
CL-1   (CL-2 SIMILAR)
C3 606.60
C2 605.85
C1 605.06
FG 606.50
T/W 609.50
(DB-2 SIM.)
DROP BOX
DB-1
C3 605.57
C2 605.57
C1 605.03
FG 606.00
T/W 607.50
UV INFL. BOX
UVB
C3 605.13
C2 605.13
C1 605.00
AT WEIR
FG 606.00
T/W 607.50
(UV-B STANDBY, SIMILAR)
UV CHANNEL
UV-A
C3 604.85
C2 603.69
C1 600.52
FG 605.50
T/W 606.50
WELL
EFFLUENT
EW
C3 604.26
C2 603.10
C1 598.30
AT HEADWALL
SUGAR RUN
FL 607.50
FL 610.50
FLUME CREST
610.50
FL 607.50
HOPPER BOTTOM
601.50
FL
604.70
CREST
610.70
FL 593.30
CREST 609.30
5.0 FT x 2.0 FT
SUBMERGED OPENING
IN BAFFLE (HEIGHT
SHOWN SCHEMATIC)
FL 601.30
FL 600.40
CREST
608.40
V-NOTCH
INVERT
607.40
LAUNDER
FLOOR
605.90
FL AT WALL 593.40
FL AT CENTER
590.90
(1:12 PROJ.)
CENTER COLUMN
FEEDWELL
FL 602.40
FL
596.90
FL 600.90
WEIR CREST
604.90
FL 598.70
INV. 599.72
INV. 598.74
BED 596.90
AI-1 20" DIP
115 LF
AI-2 20" DIP
135 LF
ML 30" DIP
62 LF
CI-1 24" DIP
124 LF
CI-2 24" DIP
154 LF
CE-1 20" DIP
215 LF
CE-2 20" DIP
112 LF
OF EXIST.
24" RCP
326 LF
16" FM,
EXIST.
RAW PS
CONTROLLING ELEVATIONS
TAG
IB
SCR-1
FM-1
GR-1
HSB
AB-1, 2
MLB
MLSB
CL-1, 2
DB-1, 2
UVB
UV-A, B
EW
STRUCTURE
HEADWORKS INFLUENT BOX
SCREEN CHANNEL
PARSHALL FLUME
VORTEX GRIT UNIT
HEADWORKS SPLIT BOX
AERATION BASINS
MIXED LIQUOR EFFLUENT BOX
MIXED LIQUOR SPLIT BOX
SECONDARY CLARIFIERS
CLARIFIER DROP BOXES
UV INFLUENT BOX
UV CHANNELS
EFFLUENT WELL
HYDRAULIC CONTROL
NONE
PERFORATED PLATE
FLUME CREST, W = 1.0 FT
NONE
2 WEIRS, 5.0 FT EACH
WEIR, 10.0 FT EACH BASIN
NONE
2 WEIRS, 5.0 FT EACH
V-NOTCH INVERT
NONE
NONE
FINGER WEIR, 22.0 FT EACH
NONE
CREST OR
INVERT
-
-
610.50
-
610.70
609.30
-
608.40
607.40
-
-
604.90
-
LAUNDER
FLOOR
-
-
-
-
-
-
-
-
605.90
-
-
-
-
FLOOR
607.50
610.50
610.50
607.50
604.70
593.30
601.30
600.40
593.40
602.40
596.90
600.90
598.70
TOP OF
WALL
614.00
614.00
614.00
614.00
612.50
612.00
612.00
611.00
609.50
609.50
607.50
607.50
606.50
FINISH
GRADE
607.50
607.50
607.50
607.50
607.50
607.00
607.00
606.50
606.50
606.50
606.00
606.00
605.50
HIGHEST
W.S.
612.71
612.69
612.09
611.42
611.32
609.85
609.27
609.13
607.55
606.60
605.57
605.13
604.85
FREEBOARD
(FT)
1.29
1.31
1.91
2.58
1.18
2.15
2.73
1.87
1.95
2.90
1.93
2.37
1.65
REMARKS
COMMON TOP, IB THROUGH GR-1
LEVEL FLOOR, 24 FT LONG
APPROACH FLOOR AT CREST
HOPPER BOTTOM 601.50
FLOOR SAME BOTH SIDES OF WEIRS
COMMON TOP WITH MLB
COMMON TOP WITH BASINS
FLOOR SAME BOTH SIDES OF WEIRS
FLOOR AT WALL. CENTER 590.90
COMMON TOP WITH CLARIFIER
COMMON TOP WITH CHANNELS
LEVEL FLOOR, 40 FT LONG
FLOOR FIXED. OUTFALL INV. 599.72
WATER SURFACE ELEVATIONS
LOCATION
IB
SCR-1, UPSTREAM
FM-1, UPSTREAM (Ha)
GR-1
HSB INLET
HSB OUTLET CHAMBER
AB ANOXIC ZONE
AB AEROBIC ZONE
MLB
MLSB INLET
MLSB OUTLET CHAMBER
CLARIFIER
LAUNDER, HIGH SIDE
DROP BOX
UVB
UV CHANNEL AT WEIR
EW
SUGAR RUN AT HEADWALL
CASE 1
611.30
611.28
611.20
610.88
610.87
609.47
609.45
609.44
608.64
608.62
607.49
607.47
606.24
605.06
605.03
605.00
600.52
598.30
CASE 2
612.71
612.69
612.09
611.19
611.09
609.84
609.62
609.59
609.00
608.86
607.72
607.51
606.62
605.85
605.57
605.13
603.69
603.10
CASE 3
612.71
612.69
612.09
611.42
611.32
610.66
609.85
609.76
609.27
609.13
608.34
607.55
607.02
606.60
605.57
605.13
604.85
604.26
FLOW CASES
ITEM
FORWARD FLOW Q, MGD
RETURN SLUDGE RAS, MGD
INTERNAL RECYCLE IR, MGD
AERATION BASINS IN SERVICE
CLARIFIERS IN SERVICE
UV CHANNELS IN SERVICE
SCREENS IN SERVICE
SCREEN CONDITION
SUGAR RUN CONDITION
SUGAR RUN LEVEL AT HEADWALL
CASE 1
DESIGN AVERAGE
1.50
0.75
4.50
2
2
1
1
CLEAN
NORMAL
598.30
CASE 2
PEAK HOUR
5.25
1.50
4.50
2
2
1
1
30% BLINDED
25-YEAR
603.10
CASE 3
PEAK HOUR, UNITS OUT
5.25
1.50
2.25
1
1
1
1
30% BLINDED
100-YEAR
604.26
HYDRAULIC PROFILE
SCALE: VERT. 1" = 2'-0"    HORIZ. NOT TO SCALE
0
1
2
3
4
VERTICAL SCALE, FEET
LEGEND
C1  DESIGN AVERAGE
C2  PEAK HOUR
C3  PEAK HOUR, UNITS OUT
WEIR OR FLUME CREST
FINISH GRADE
GRAVITY LINE
SUGAR RUN LEVEL
FG
FINISH GRADE
FL
FLOOR
INV.
INVERT
T/W
TOP OF WALL
W.S.
WATER SURFACE
LF
LINEAR FEET
Ha
FLUME HEAD
NOTES
1.  DATUM IS NAVD 88. ELEVATIONS ARE IN FEET.
2.  ONE TRAIN SHOWN. AB-2, CL-2, DB-2 AND UV-B ARE SET AT THE SAME ELEVATIONS AS AB-1, CL-1, DB-1 AND UV-A.
3.  CASE 3 HAS ONE AERATION BASIN AND ONE CLARIFIER OUT OF SERVICE. EITHER UNIT CAN BE THE ONE THAT IS OUT.
4.  WHERE TWO LINES SHARE A BOX, THE LEVEL SHOWN IS FOR THE LINE WITH THE LARGER LOSS: AI-2, CI-2 AND CE-1.
5.  BURIED PIPING IS SCHEMATIC BETWEEN BOX FLOORS AND GRADE. SEE C-03 FOR ROUTES.
     LINES SHOWN ACROSS BURIED RUNS ARE THE HYDRAULIC GRADE LINE.
6.  CASES 2 AND 3 COINCIDE FROM THE FLUME APPROACH TO IB AND FROM THE UV WEIR TO UVB.
     A FREE WEIR OR FLUME SETS BOTH, AT THE SAME FLOW.
7.  OUTFALL FLOWS PART FULL IN CASE 1 AND FULL IN CASES 2 AND 3.
8.  SLABS, WALL THICKNESS AND EQUIPMENT ARE SHOWN FOR ILLUSTRATION ONLY.
9.  CLARIFIER CENTER FLOOR IS THE 1:12 SLOPE PROJECTED TO THE TANK CENTERLINE.
     FLAT CENTER AND SLUDGE HOPPER PER MANUFACTURER.
10. EW FLOOR, MH-1, THE 24" OUTFALL AND THE HEADWALL ELEVATIONS ARE FIXED BY EXISTING CONSTRUCTION.
11. SUGAR RUN LEVELS: TALLGRASS HYDROLOGY MEMO, JANUARY 7, 2026, SECTION 4+60.
12. DESIGN BASIS: HYDRAULIC BASIS REV C (1/9/26) AND EDS-04 REV 6.
```

## G-07\_Hydraulic\_Profile.pdf

[Open the file](output/G-07_Hydraulic_Profile.pdf) · PDF, 1.3 MB

```
WOLCOTT WATER
CONSTRUCTORS, INC.
CHICAGO, ILLINOIS
OWNER
VILLAGE OF
ALDER PRAIRIE
PROJECT
WASTEWATER TREATMENT
PLANT REPLACEMENT
JOB NO. 2514
SEAL
STATUS
60% DESIGN
NOT FOR CONSTRUCTION
JANUARY 2026
REVISIONS
NO.
DATE
DESCRIPTION
BY
DESIGNED
DRAWN
CHECKED
APPROVED
O. PAYNE
T. RUSSELL
SCALE
VERT. 1" = 2'   HORIZ. NTS
DATUM
NAVD 88
SHEET TITLE
HYDRAULIC PROFILE
SHEET
G-07
588
588
590
590
592
592
594
594
596
596
598
598
600
600
602
602
604
604
606
606
608
608
610
610
612
612
614
614
616
616
FG 607.50
FG 607.50
FG 607.50
FG 607.00
FG 607.00
FG 606.50
FG 606.50
FG 606.50
FG 606.00
SG-1
SCREEN
FG 605.50
EXIST. MH-1
C3 612.71
C2 612.71
C1 611.30
FG 607.50
T/W 614.00
INFLUENT BOX
IB
C3 612.69
C2 612.69
C1 611.28
UPSTREAM
C3 612.09
C2 612.09
C1 611.20
DOWNSTR.
FG 607.50
T/W 614.00
SCREEN CHANNEL
SCR-1
C3 612.09
C2 612.09
C1 611.20
AT Ha
FG 607.50
T/W 614.00
PARSHALL FLUME
FM-1
C3 611.42
C2 611.19
C1 610.88
FG 607.50
T/W 614.00
VORTEX GRIT UNIT
GR-1
C3 611.32
C2 611.09
C1 610.87
INLET
C3 610.66
C2 609.84
C1 609.47
CHAMBER
FG 607.50
T/W 612.50
HEADWORKS SPLIT BOX
HSB
C3 609.85
C2 609.62
C1 609.45
ANOXIC ZONE
C3 609.76
C2 609.59
C1 609.44
AEROBIC ZONE
FG 607.00
T/W 612.00
AERATION BASIN
AB-1   (AB-2 SIMILAR)
C3 609.27
C2 609.00
C1 608.64
FG 607.00
T/W 612.00
EFFL. BOX
MIXED LIQUOR
MLB
C3 609.13
C2 608.86
C1 608.62
INLET
C3 608.34
C2 607.72
C1 607.49
CHAMBER
FG 606.50
T/W 611.00
MIXED LIQUOR SPLIT BOX
MLSB
C3 607.02
C2 606.62
C1 606.24
LAUNDER, HIGH SIDE
C3 607.55
C2 607.51
C1 607.47
CLARIFIER
FG 606.50
T/W 609.50
SECONDARY CLARIFIER, 60 FT DIA.
CL-1   (CL-2 SIMILAR)
C3 606.60
C2 605.85
C1 605.06
FG 606.50
T/W 609.50
(DB-2 SIM.)
DROP BOX
DB-1
C3 605.57
C2 605.57
C1 605.03
FG 606.00
T/W 607.50
UV INFL. BOX
UVB
C3 605.13
C2 605.13
C1 605.00
AT WEIR
FG 606.00
T/W 607.50
(UV-B STANDBY, SIMILAR)
UV CHANNEL
UV-A
C3 604.85
C2 603.69
C1 600.52
FG 605.50
T/W 606.50
WELL
EFFLUENT
EW
C3 604.26
C2 603.10
C1 598.30
AT HEADWALL
SUGAR RUN
FL 607.50
FL 610.50
FLUME CREST
610.50
FL 607.50
HOPPER BOTTOM
601.50
FL
604.70
CREST
610.70
FL 593.30
CREST 609.30
5.0 FT x 2.0 FT
SUBMERGED OPENING
IN BAFFLE (HEIGHT
SHOWN SCHEMATIC)
FL 601.30
FL 600.40
CREST
608.40
V-NOTCH
INVERT
607.40
LAUNDER
FLOOR
605.90
FL AT WALL 593.40
FL AT CENTER
590.90
(1:12 PROJ.)
FEEDWELL
FL 602.40
FL
596.90
FL 600.90
WEIR CREST
604.90
FL 598.70
INV. 599.72
INV. 598.74
BED 596.90
AI-1 20" DIP
115 LF
AI-2 20" DIP
135 LF
ML 30" DIP
62 LF
CI-1 24" DIP
124 LF
CI-2 24" DIP
154 LF
CE-1 20" DIP
215 LF
CE-2 20" DIP
112 LF
OF EXIST.
24" RCP
326 LF
16" FM,
EXIST.
RAW PS
CONTROLLING ELEVATIONS
TAG
IB
SCR-1
FM-1
GR-1
HSB
AB-1, 2
MLB
MLSB
CL-1, 2
DB-1, 2
UVB
UV-A, B
EW
STRUCTURE
HEADWORKS INFLUENT BOX
SCREEN CHANNEL
PARSHALL FLUME
VORTEX GRIT UNIT
HEADWORKS SPLIT BOX
AERATION BASINS
MIXED LIQUOR EFFLUENT BOX
MIXED LIQUOR SPLIT BOX
SECONDARY CLARIFIERS
CLARIFIER DROP BOXES
UV INFLUENT BOX
UV CHANNELS
EFFLUENT WELL
HYDRAULIC CONTROL
NONE
PERFORATED PLATE
FLUME CREST, W = 1.0 FT
NONE
2 WEIRS, 5.0 FT EACH
WEIR, 10.0 FT EACH BASIN
NONE
2 WEIRS, 5.0 FT EACH
V-NOTCH INVERT
NONE
NONE
FINGER WEIR, 22.0 FT EACH
NONE
CREST OR
INVERT
-
-
610.50
-
610.70
609.30
-
608.40
607.40
-
-
604.90
-
LAUNDER
FLOOR
-
-
-
-
-
-
-
-
605.90
-
-
-
-
FLOOR
607.50
610.50
610.50
607.50
604.70
593.30
601.30
600.40
593.40
602.40
596.90
600.90
598.70
TOP OF
WALL
614.00
614.00
614.00
614.00
612.50
612.00
612.00
611.00
609.50
609.50
607.50
607.50
606.50
FINISH
GRADE
607.50
607.50
607.50
607.50
607.50
607.00
607.00
606.50
606.50
606.50
606.00
606.00
605.50
HIGHEST
W.S.
612.71
612.69
612.09
611.42
611.32
609.85
609.27
609.13
607.55
606.60
605.57
605.13
604.85
FREEBOARD
(FT)
1.29
1.31
1.91
2.58
1.18
2.15
2.73
1.87
1.95
2.90
1.93
2.37
1.65
REMARKS
COMMON TOP, IB THROUGH GR-1
LEVEL FLOOR, 24 FT LONG
APPROACH FLOOR AT CREST
HOPPER BOTTOM 601.50
FLOOR SAME BOTH SIDES OF WEIRS
COMMON TOP WITH MLB
COMMON TOP WITH BASINS
FLOOR SAME BOTH SIDES OF WEIRS
FLOOR AT WALL. CENTER 590.90
COMMON TOP WITH CLARIFIER
COMMON TOP WITH CHANNELS
LEVEL FLOOR, 40 FT LONG
FLOOR FIXED. OUTFALL INV. 599.72
WATER SURFACE ELEVATIONS
LOCATION
IB
SCR-1, UPSTREAM
FM-1, UPSTREAM (Ha)
GR-1
HSB INLET
HSB OUTLET CHAMBER
AB ANOXIC ZONE
AB AEROBIC ZONE
MLB
MLSB INLET
MLSB OUTLET CHAMBER
CLARIFIER
LAUNDER, HIGH SIDE
DROP BOX
UVB
UV CHANNEL AT WEIR
EW
SUGAR RUN AT HEADWALL
CASE 1
611.30
611.28
611.20
610.88
610.87
609.47
609.45
609.44
608.64
608.62
607.49
607.47
606.24
605.06
605.03
605.00
600.52
598.30
CASE 2
612.71
612.69
612.09
611.19
611.09
609.84
609.62
609.59
609.00
608.86
607.72
607.51
606.62
605.85
605.57
605.13
603.69
603.10
CASE 3
612.71
612.69
612.09
611.42
611.32
610.66
609.85
609.76
609.27
609.13
608.34
607.55
607.02
606.60
605.57
605.13
604.85
604.26
FLOW CASES
ITEM
FORWARD FLOW Q, MGD
RETURN SLUDGE RAS, MGD
INTERNAL RECYCLE IR, MGD
AERATION BASINS IN SERVICE
CLARIFIERS IN SERVICE
UV CHANNELS IN SERVICE
SCREENS IN SERVICE
SCREEN CONDITION
SUGAR RUN CONDITION
SUGAR RUN LEVEL AT HEADWALL
CASE 1
DESIGN AVERAGE
1.50
0.75
4.50
2
2
1
1
CLEAN
NORMAL
598.30
CASE 2
PEAK HOUR
5.25
1.50
4.50
2
2
1
1
30% BLINDED
25-YEAR
603.10
CASE 3
PEAK HOUR, UNITS OUT
5.25
1.50
2.25
1
1
1
1
30% BLINDED
100-YEAR
604.26
HYDRAULIC PROFILE
SCALE: VERT. 1" = 2'-0"    HORIZ. NOT TO SCALE
0
1
2
3
4
VERTICAL SCALE, FEET
LEGEND
C1  DESIGN AVERAGE
C2  PEAK HOUR
C3  PEAK HOUR, UNITS OUT
WEIR OR FLUME CREST
FINISH GRADE
GRAVITY LINE
SUGAR RUN LEVEL
FG
FINISH GRADE
FL
FLOOR
INV.
INVERT
T/W
TOP OF WALL
W.S.
WATER SURFACE
LF
LINEAR FEET
Ha
FLUME HEAD
NOTES
1.  DATUM IS NAVD 88. ELEVATIONS ARE IN FEET.
2.  ONE TRAIN SHOWN. AB-2, CL-2, DB-2 AND UV-B ARE SET AT THE SAME ELEVATIONS AS AB-1, CL-1, DB-1 AND UV-A.
3.  CASE 3 HAS ONE AERATION BASIN AND ONE CLARIFIER OUT OF SERVICE. EITHER UNIT CAN BE THE ONE THAT IS OUT.
4.  WHERE TWO LINES SHARE A BOX, THE LEVEL SHOWN IS FOR THE LINE WITH THE LARGER LOSS: AI-2, CI-2 AND CE-1.
5.  BURIED PIPING IS SCHEMATIC BETWEEN BOX FLOORS AND GRADE. SEE C-03 FOR ROUTES.
     LINES SHOWN ACROSS BURIED RUNS ARE THE HYDRAULIC GRADE LINE.
6.  CASES 2 AND 3 COINCIDE FROM THE FLUME APPROACH TO IB AND FROM THE UV WEIR TO UVB.
     A FREE WEIR OR FLUME SETS BOTH, AT THE SAME FLOW.
7.  OUTFALL FLOWS PART FULL IN CASE 1 AND FULL IN CASES 2 AND 3.
8.  SLABS, WALL THICKNESS AND EQUIPMENT ARE SHOWN FOR ILLUSTRATION ONLY.
9.  CLARIFIER CENTER FLOOR IS THE 1:12 SLOPE PROJECTED TO THE TANK CENTERLINE.
     FLAT CENTER AND SLUDGE HOPPER PER MANUFACTURER.
10. EW FLOOR, MH-1, THE 24" OUTFALL AND THE HEADWALL ELEVATIONS ARE FIXED BY EXISTING CONSTRUCTION.
11. SUGAR RUN LEVELS: TALLGRASS HYDROLOGY MEMO, JANUARY 7, 2026, SECTION 4+60.
12. DESIGN BASIS: HYDRAULIC BASIS REV C (1/9/26) AND EDS-04 REV 6.
```
